import json
from pathlib import Path

from fastapi.testclient import TestClient

from main import app
from solver import solve_instance

BENCHMARK_PATH = (
    Path(__file__).resolve().parents[2] / "json_data" / "archipelago_8prov.json"
)
client = TestClient(app)


def test_benchmark_dataset_optimal():
    data = json.loads(BENCHMARK_PATH.read_text(encoding="utf-8"))
    res = solve_instance(data)

    assert res["status"] == "optimal"
    assert res["gap"] == 0.0
    assert len(res["allocations"]) == 8

    pool = data["parameters"]["pool"]
    floor_val = data["parameters"]["floor_share"] * pool
    max_val = data["parameters"]["max_share"] * pool

    total_t = sum(a["T"] for a in res["allocations"])
    assert abs(total_t - pool) < 1e-3

    for a in res["allocations"]:
        assert floor_val - 1e-4 <= a["T"] <= max_val + 1e-4

    # Layer 2 checks: every island assigned once, predefined ports open, capacities respected
    assert len(res["assignments"]) == len(data["islands"])
    assert len(res["opened_facilities"]) == data["parameters"]["p_facilities"]
    assert "port-batam" in res["opened_facilities"]
    assert "port-ambon" in res["opened_facilities"]

    fac_caps = {f["id"]: f["capacity"] for f in data["facilities"]}
    counts: dict[str, int] = {}
    for row in res["assignments"]:
        assert row["facility"] in res["opened_facilities"]
        counts[row["facility"]] = counts.get(row["facility"], 0) + 1
    for fid, cnt in counts.items():
        assert cnt <= fac_caps[fid]

    # Frontier sweep covers [0.0, 1.0] and equity strictly increases with alpha
    assert len(res["frontier"]) == 11
    assert res["frontier"][0]["alpha"] == 0.0
    assert res["frontier"][-1]["alpha"] == 1.0
    assert res["frontier"][-1]["equity"] > res["frontier"][0]["equity"]


def test_api_endpoints():
    r_health = client.get("/api/health")
    assert r_health.status_code == 200
    assert r_health.json()["status"] == "healthy"

    r_bench = client.get("/api/benchmark?alpha=0.8")
    assert r_bench.status_code == 200
    body = r_bench.json()
    assert body["alpha"] == 0.8
    assert body["status"] == "optimal"

    data = json.loads(BENCHMARK_PATH.read_text(encoding="utf-8"))
    r_solve = client.post("/api/solve", json=data)
    assert r_solve.status_code == 200
    assert r_solve.json()["status"] == "optimal"
