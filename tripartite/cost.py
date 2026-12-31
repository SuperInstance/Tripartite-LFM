"""Ethos cost model. Forecasts are scored; they are not trusted because they were emitted."""

from __future__ import annotations

import json
import math
from pathlib import Path


def gaussian_nll(observed: float, mean: float, sigma: float) -> float:
    sigma = max(sigma, 1e-3)
    z = (observed - mean) / sigma
    return 0.5 * math.log(2 * math.pi * sigma * sigma) + 0.5 * z * z


def brier(probability: float, outcome: bool) -> float:
    p = min(1.0, max(0.0, probability))
    y = 1.0 if outcome else 0.0
    return (p - y) ** 2


class CostModel:
    """Per-trunk online model with exponential forgetting.

    Private to Ethos. Other minds see only the published forecast.
    """

    def __init__(self, path: Path, forget: float = 0.2):
        self.path = path
        self.forget = forget
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if self.path.exists():
            self.state = json.loads(self.path.read_text(encoding="utf-8"))
        else:
            self.state = {"trunks": {}, "scores": []}
            self._save()

    def _save(self) -> None:
        self.path.write_text(json.dumps(self.state, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    def _trunk(self, trunk_id: str) -> dict:
        trunks = self.state["trunks"]
        if trunk_id not in trunks:
            trunks[trunk_id] = {
                "n": 0,
                "overhead_ms": 400.0,
                "ms_per_token": 40.0,
                "resid_ms": 200.0,
                "joules_per_s": 8.0,
                "resid_j": 5.0,
                "recent_latency_ms": [],
                "recent_tokens": [],
            }
        return trunks[trunk_id]

    def observations(self, trunk_id: str) -> int:
        return int(self._trunk(trunk_id)["n"])

    def forecast(self, trunk_id: str, max_tokens: int, power_mw: float | None) -> dict:
        t = self._trunk(trunk_id)
        tokens = max(1, int(max_tokens))
        recent = t.get("recent_latency_ms") or []
        recent_tokens = t.get("recent_tokens") or []
        if len(recent) >= 3:
            ordered = sorted(recent)
            latency_ms = ordered[len(ordered) // 2]
            energy_source_latency = "median_recent_latency"
        else:
            latency_ms = t["overhead_ms"] + tokens * t["ms_per_token"]
            energy_source_latency = "ewma"
        # A residual that collapses makes the log score explode on ordinary jitter.
        # Keep at least a fifth of the forecast as the predictive spread.
        sigma_ms = max(t["resid_ms"], 0.2 * latency_ms, 1.0)
        if int(t["n"]) >= 1:
            joules = t["joules_per_s"] * (latency_ms / 1000.0)
            energy_source = "learned_rail_joules_per_s"
        elif power_mw and power_mw > 0:
            joules = (power_mw / 1000.0) * (latency_ms / 1000.0)
            energy_source = "rail_power_x_forecast_latency"
        else:
            joules = t["joules_per_s"] * (latency_ms / 1000.0)
            energy_source = "prior_joules_per_s"
        # Probability the call finishes inside 1.5x the forecast, from the residual.
        p_on_time = 0.5 * (1.0 + math.erf((0.5 * latency_ms) / (sigma_ms * math.sqrt(2))))
        return {
            "trunk_id": trunk_id,
            "max_tokens": tokens,
            "latency_ms": round(latency_ms, 1),
            "latency_sigma_ms": round(sigma_ms, 1),
            "energy_j": round(joules, 4),
            "energy_source": energy_source,
            "latency_source": energy_source_latency,
            "p_within_1_5x": round(p_on_time, 4),
            "observations": int(t["n"]),
        }

    def observe(self, trunk_id: str, forecast: dict, latency_ms: float, energy_j: float, tokens: int) -> dict:
        t = self._trunk(trunk_id)
        tokens = max(1, int(tokens))
        a = self.forget
        sample_overhead = max(1.0, latency_ms - tokens * t["ms_per_token"])
        sample_rate = max(0.1, (latency_ms - min(t["overhead_ms"], latency_ms * 0.5)) / tokens)
        t["overhead_ms"] = (1 - a) * t["overhead_ms"] + a * sample_overhead
        t["ms_per_token"] = (1 - a) * t["ms_per_token"] + a * sample_rate
        resid = abs(latency_ms - forecast["latency_ms"])
        t["resid_ms"] = (1 - a) * t["resid_ms"] + a * resid
        seconds = max(latency_ms / 1000.0, 1e-3)
        t["joules_per_s"] = (1 - a) * t["joules_per_s"] + a * (energy_j / seconds)
        t["resid_j"] = (1 - a) * t["resid_j"] + a * abs(energy_j - forecast["energy_j"])
        t["n"] = int(t["n"]) + 1
        recent = list(t.get("recent_latency_ms") or [])
        recent_tokens = list(t.get("recent_tokens") or [])
        recent.append(latency_ms)
        recent_tokens.append(tokens)
        t["recent_latency_ms"] = recent[-12:]
        t["recent_tokens"] = recent_tokens[-12:]
        nll = gaussian_nll(latency_ms, forecast["latency_ms"], forecast["latency_sigma_ms"])
        on_time = latency_ms <= 1.5 * forecast["latency_ms"]
        score = {
            "trunk_id": trunk_id,
            "latency_nll": round(nll, 4),
            "brier_on_time": round(brier(forecast["p_within_1_5x"], on_time), 4),
            "latency_ms": round(latency_ms, 1),
            "forecast_latency_ms": forecast["latency_ms"],
            "energy_j": round(energy_j, 4),
            "forecast_energy_j": forecast["energy_j"],
            "on_time": on_time,
        }
        self.state["scores"].append(score)
        self.state["scores"] = self.state["scores"][-500:]
        self._save()
        return score

    def score_summary(self) -> dict:
        scores = self.state["scores"]
        if not scores:
            return {"n": 0}
        n = len(scores)
        return {
            "n": n,
            "mean_latency_nll": round(sum(s["latency_nll"] for s in scores) / n, 4),
            "mean_brier_on_time": round(sum(s["brier_on_time"] for s in scores) / n, 4),
            "on_time_rate": round(sum(1 for s in scores if s["on_time"]) / n, 4),
        }
