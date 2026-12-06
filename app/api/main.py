import json
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from solver import solve_instance

app = FastAPI(title="FRP Optimization API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:8001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BENCHMARK_PATH = (
    Path(__file__).resolve().parents[2] / "json_data" / "archipelago_8prov.json"
)


class SolveRequest(BaseModel):
    dataset_id: str = "custom"
    parameters: dict[str, Any] = Field(default_factory=dict)
    provinces: list[dict[str, Any]]
    facilities: list[dict[str, Any]] = Field(default_factory=list)
    islands: list[dict[str, Any]] = Field(default_factory=list)
    sweep_steps: int = 11


@app.get("/api/health")
def health_check():
    return {"status": "healthy", "service": "FastAPI"}


@app.get("/api/benchmark")
def run_benchmark(alpha: float | None = None):
    if not BENCHMARK_PATH.exists():
        raise HTTPException(status_code=404, detail="Benchmark dataset not found")
    data = json.loads(BENCHMARK_PATH.read_text(encoding="utf-8"))
    if alpha is not None:
        if not 0.0 <= alpha <= 1.0:
            raise HTTPException(
                status_code=422, detail="alpha must be between 0.0 and 1.0"
            )
        data["parameters"]["alpha"] = alpha
    return solve_instance(data)


@app.post("/api/solve")
def solve(req: SolveRequest):
    if not req.provinces:
        raise HTTPException(status_code=422, detail="provinces list cannot be empty")
    payload = req.model_dump(exclude={"sweep_steps"})
    return solve_instance(payload, sweep_steps=req.sweep_steps)
