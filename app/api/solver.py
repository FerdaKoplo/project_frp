"""Two-layer archipelagic fiscal transfer LP + facility-siting MILP solver.

Layer 1 (Transfer Formula LP):
    Implements the replicable transfer rule over published provincial indices
    using the AIMMS (1993) absolute-deviation LP linearization and Israel & Lund
    (1999) well-scaled priority weights.

Layer 2 (Service/Facility Siting MILP):
    Implements the capacitated p-median model from Bearman et al. (2023) with
    van Willigen (2023) sea-route cost synthesis (detour factor, return leg,
    fixed port cost) using PuLP + CBC.
"""

from __future__ import annotations

import hashlib
import json
import math
import time
import uuid
from pathlib import Path
from typing import Any

import numpy as np
import pulp


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Great-circle distance in kilometers between two WGS84 coordinates."""
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2.0) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2.0) ** 2
    return 2.0 * r * math.asin(math.sqrt(a))


def compute_province_indices(
    provinces: list[dict[str, Any]], cap_std: float = 1.0
) -> list[dict[str, Any]]:
    """Derive normalized need, capacity, capacity_gap, and effort from empirical data."""
    rows = []
    n_prov = max(len(provinces), 1)
    for prov in provinces:
        emp = prov["empirical"]
        water_norm = emp["water_share_pct"] / 100.0
        self_rel = emp["self_reliance_pct"]["2025"] / 100.0
        dep = emp["transfer_dependency_pct"]["2025"] / 100.0

        # Need combines archipelagic sea dispersion (Simandjuntak 2018) and
        # empirical transfer dependency (Anisyah et al. 2026).
        need = round(0.5 * water_norm + 0.5 * dep, 4)
        capacity = round(min(cap_std, self_rel), 4)
        capacity_gap = round(max(0.0, cap_std - capacity), 4)
        effort = round(self_rel, 4)

        rank = prov.get("priority_rank", n_prov)
        # Bounded priority weight in [1.0, 2.0] to preserve ranking without scaling issues (Israel & Lund 1999).
        priority_weight = round(1.0 + (n_prov - rank) / max(n_prov - 1, 1), 4)

        rows.append(
            {
                "id": prov["id"],
                "name": prov["name"],
                "need": need,
                "capacity": capacity,
                "capacity_gap": capacity_gap,
                "effort": effort,
                "priority_weight": priority_weight,
            }
        )
    return rows


def solve_layer1_lp(
    indices: list[dict[str, Any]],
    pool: float,
    alpha: float,
    effort_weight: float = 0.15,
    floor_share: float = 0.04,
    max_share: float = 0.28,
) -> tuple[list[dict[str, Any]], str]:
    """Solve the Layer 1 federal transfer allocation LP for a given alpha."""
    scores = np.array(
        [
            max(
                0.05,
                alpha * r["need"]
                + (1.0 - alpha) * r["capacity_gap"]
                - effort_weight * r["effort"],
            )
            for r in indices
        ]
    )
    targets = pool * (scores / scores.sum())

    floor_val = floor_share * pool
    cap_val = max_share * pool

    prob = pulp.LpProblem("layer1_transfer_allocation", pulp.LpMinimize)
    t_vars = {}
    d_plus = {}
    d_minus = {}

    for r in indices:
        pid = r["id"]
        t_vars[pid] = pulp.LpVariable(f"T_{pid}", lowBound=floor_val, upBound=cap_val)
        d_plus[pid] = pulp.LpVariable(f"d_plus_{pid}", lowBound=0.0)
        d_minus[pid] = pulp.LpVariable(f"d_minus_{pid}", lowBound=0.0)

    # Objective: minimize priority-weighted absolute deviation from target formula (AIMMS 1993; Israel & Lund 1999)
    prob += pulp.lpSum(
        r["priority_weight"] * d_minus[r["id"]] + d_plus[r["id"]] for r in indices
    )

    # C1: Fixed total transfer pool
    prob += pulp.lpSum(t_vars[r["id"]] for r in indices) == pool, "fixed_pool"

    # Linearized target deviations
    for r, target in zip(indices, targets):
        pid = r["id"]
        prob += t_vars[pid] - float(target) == d_plus[pid] - d_minus[pid], f"dev_{pid}"

    prob.solve(pulp.PULP_CBC_CMD(msg=False))
    status = pulp.LpStatus[prob.status].lower()

    allocations = []
    for r in indices:
        pid = r["id"]
        allocations.append(
            {
                "province": pid,
                "name": r["name"],
                "T": round(float(pulp.value(t_vars[pid])), 4),
                "need": r["need"],
                "capacity": r["capacity"],
                "effort": r["effort"],
                "capacity_gap": r["capacity_gap"],
            }
        )
    return allocations, status


def solve_layer2_milp(
    islands: list[dict[str, Any]],
    facilities: list[dict[str, Any]],
    prov_need_map: dict[str, float],
    params: dict[str, Any],
) -> tuple[list[dict[str, Any]], list[str], float, str]:
    """Solve Layer 2 capacitated p-median facility siting & island assignment MILP."""
    detour = float(params.get("detour_factor", 1.2))
    cost_per_km = float(params.get("cost_per_km", 0.35))
    fixed_port = float(params.get("fixed_port_cost", 50.0))
    return_mult = float(params.get("return_trip_multiplier", 2.0))
    p_fac = int(params.get("p_facilities", 4))
    radius_km = float(params.get("service_radius_km", 600.0))

    prob = pulp.LpProblem("layer2_p_median_archipelago", pulp.LpMinimize)

    y_vars = {
        f["id"]: pulp.LpVariable(f"Y_{f['id']}", cat=pulp.LpBinary) for f in facilities
    }
    x_vars = {
        (isl["id"], fac["id"]): pulp.LpVariable(
            f"X_{isl['id']}_{fac['id']}", cat=pulp.LpBinary
        )
        for isl in islands
        for fac in facilities
    }

    dist_cache: dict[tuple[str, str], float] = {}
    cost_cache: dict[tuple[str, str], float] = {}
    for isl in islands:
        for fac in facilities:
            d_km = haversine_km(isl["lat"], isl["lon"], fac["lat"], fac["lon"])
            trip_cost = d_km * detour * cost_per_km * return_mult + (
                0.0 if d_km < 1.0 else fixed_port
            )
            dist_cache[(isl["id"], fac["id"])] = d_km
            cost_cache[(isl["id"], fac["id"])] = trip_cost

    # (1) Minimize need-weighted transport cost across all islands
    prob += pulp.lpSum(
        prov_need_map.get(isl["province_id"], 1.0)
        * isl.get("demand", 1.0)
        * cost_cache[(isl["id"], fac["id"])]
        * x_vars[(isl["id"], fac["id"])]
        for isl in islands
        for fac in facilities
    )

    # (2) Every island assigned to exactly one facility
    for isl in islands:
        prob += (
            pulp.lpSum(x_vars[(isl["id"], fac["id"])] for fac in facilities) == 1,
            f"assign_{isl['id']}",
        )

    # (3) & (5) Capacity and open-before-assign
    for fac in facilities:
        fid = fac["id"]
        prob += (
            pulp.lpSum(x_vars[(isl["id"], fid)] for isl in islands)
            <= fac["capacity"] * y_vars[fid],
            f"cap_{fid}",
        )
        for isl in islands:
            prob += x_vars[(isl["id"], fid)] <= y_vars[fid], f"open_{isl['id']}_{fid}"

    # (4) Predefined hubs must open
    for fac in facilities:
        if fac.get("predefined", 0) == 1:
            prob += y_vars[fac["id"]] == 1, f"predef_{fac['id']}"

    # Facility budget p
    prob += pulp.lpSum(y_vars[fac["id"]] for fac in facilities) == p_fac, "p_facilities"

    prob.solve(pulp.PULP_CBC_CMD(msg=False))
    status = pulp.LpStatus[prob.status].lower()

    opened = [
        fac["id"]
        for fac in facilities
        if round(float(pulp.value(y_vars[fac["id"]]))) == 1
    ]
    assignments = []
    covered = 0
    for isl in islands:
        for fac in facilities:
            val = round(float(pulp.value(x_vars[(isl["id"], fac["id"])])))
            if val == 1:
                d_km = dist_cache[(isl["id"], fac["id"])]
                if d_km <= radius_km:
                    covered += 1
                assignments.append(
                    {
                        "facility": fac["id"],
                        "island": isl["id"],
                        "province": isl["province_id"],
                        "distance_km": round(d_km, 2),
                        "cost": round(cost_cache[(isl["id"], fac["id"])], 2),
                        "X_ij": 1,
                    }
                )
                break

    coverage = round(covered / max(len(islands), 1), 4)
    return assignments, opened, coverage, status


def compute_frontier(
    indices: list[dict[str, Any]],
    pool: float,
    effort_weight: float,
    floor_share: float,
    max_share: float,
    steps: int = 11,
) -> list[dict[str, float]]:
    """Sweep alpha in [0.0, 1.0] to expose the equity vs. efficiency frontier."""
    frontier = []
    alphas = np.linspace(0.0, 1.0, steps)
    for a in alphas:
        a_val = round(float(a), 2)
        allocs, _ = solve_layer1_lp(
            indices,
            pool=pool,
            alpha=a_val,
            effort_weight=effort_weight,
            floor_share=floor_share,
            max_share=max_share,
        )
        t_vec = np.array([row["T"] for row in allocs])
        need_vec = np.array([row["need"] for row in allocs])
        eff_vec = np.array([row["effort"] for row in allocs])

        # Equity metric: alignment with archipelagic need (1 - normalized L1 mismatch against need share)
        need_share = pool * (need_vec / need_vec.sum())
        equity = max(0.0, 1.0 - float(np.abs(t_vec - need_share).sum()) / (2.0 * pool))

        # Efficiency / fiscal-capacity metric: capacity-gap weighted capture vs effort alignment
        # Specifically: share of transfers going to provinces weighted by self-reliance effort
        efficiency = float(np.dot(t_vec, eff_vec) / pool)

        frontier.append(
            {
                "alpha": a_val,
                "equity": round(equity, 4),
                "efficiency": round(efficiency, 4),
            }
        )
    return frontier


def solve_instance(data: dict[str, Any], sweep_steps: int = 11) -> dict[str, Any]:
    """Run full Layer 1 + Layer 2 + Pareto frontier solve and return the Svelte contract JSON."""
    t0 = time.perf_counter()
    params = data.get("parameters", {})
    pool = float(params.get("pool", 100.0))
    alpha = float(params.get("alpha", 0.6))
    effort_weight = float(params.get("effort_weight", 0.15))
    cap_std = float(params.get("cap_std", 1.0))
    floor_share = float(params.get("floor_share", 0.04))
    max_share = float(params.get("max_share", 0.28))

    canonical = json.dumps(data, sort_keys=True, separators=(",", ":")).encode("utf-8")
    data_hash = hashlib.sha256(canonical).hexdigest()

    indices = compute_province_indices(data["provinces"], cap_std=cap_std)
    allocations, l1_status = solve_layer1_lp(
        indices,
        pool=pool,
        alpha=alpha,
        effort_weight=effort_weight,
        floor_share=floor_share,
        max_share=max_share,
    )

    prov_need_map = {r["id"]: r["need"] for r in indices}
    assignments, opened_facilities, coverage, l2_status = solve_layer2_milp(
        data.get("islands", []),
        data.get("facilities", []),
        prov_need_map=prov_need_map,
        params=params,
    )

    frontier = compute_frontier(
        indices,
        pool=pool,
        effort_weight=effort_weight,
        floor_share=floor_share,
        max_share=max_share,
        steps=sweep_steps,
    )

    elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
    status = (
        "optimal"
        if l1_status == "optimal" and l2_status == "optimal"
        else f"{l1_status}/{l2_status}"
    )

    return {
        "run_id": str(uuid.uuid4()),
        "dataset_id": data.get("dataset_id", "custom"),
        "solver": "PuLP/CBC",
        "province_data_hash": data_hash,
        "solve_time_ms": elapsed_ms,
        "status": status,
        "gap": 0.0 if status == "optimal" else None,
        "alpha": alpha,
        "pool": pool,
        "allocations": allocations,
        "opened_facilities": opened_facilities,
        "assignments": assignments,
        "frontier": frontier,
        "coverage": coverage,
    }


if __name__ == "__main__":
    default_path = (
        Path(__file__).resolve().parents[2] / "json_data" / "archipelago_8prov.json"
    )
    instance = json.loads(default_path.read_text(encoding="utf-8"))
    print(json.dumps(solve_instance(instance), indent=2))
