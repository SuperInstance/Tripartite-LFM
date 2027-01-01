"""Three minds. Each keeps private state the other two cannot read."""

from __future__ import annotations

import json
import re
import time
from pathlib import Path

from tripartite import probe
from tripartite.lock import var_lock


def contains_check(content: str, needle: str) -> bool:
    """Match a declared needle. A bare token does not match inside a longer token."""
    if re.fullmatch(r"[A-Za-z0-9_]+", needle):
        return re.search(r"(?<![A-Za-z0-9_])" + re.escape(needle) + r"(?![A-Za-z0-9_])", content) is not None
    return needle in content


class Ethos:
    """Hardware mind. Publishes feasibility. Keeps sensors and the cost model."""

    def __init__(self, cost_model, policy: dict):
        self._cost = cost_model
        self._policy = policy
        self._last_snapshot: dict | None = None

    def observe_machine(self, snapshot: dict) -> None:
        self._last_snapshot = snapshot

    def publish(
        self,
        trunk_id: str,
        max_tokens: int,
        fuel_remaining_j: float,
        rail_mw: float | None,
        device: str = "cpu",
    ) -> dict:
        snap = self._last_snapshot or {}
        admission = self._policy["admission"]
        reasons = []
        mem = snap.get("mem_available_mb")
        junction = snap.get("junction_c")
        if mem is not None and mem < admission["min_mem_available_mb"]:
            reasons.append(f"available memory {mem} MiB is under {admission['min_mem_available_mb']} MiB")
        if junction is not None and junction > admission["max_junction_c"]:
            reasons.append(f"junction {junction} C is over {admission['max_junction_c']} C")
        n = self._cost.observations(trunk_id)
        open_priors = n < admission["min_observations_before_forecast"]
        budget = min(int(max_tokens), admission["probe_max_tokens"]) if open_priors else int(max_tokens)
        contended = probe.contended_for_trunk(snap, device)
        degraded = False
        if contended and not open_priors and budget > admission["probe_max_tokens"]:
            budget = max(admission["probe_max_tokens"], budget // 2)
            degraded = budget < int(max_tokens)
        forecast = self._cost.forecast(trunk_id, budget, rail_mw)
        if forecast["energy_j"] > fuel_remaining_j:
            reasons.append("fuel ledger cannot cover the forecast")
        if reasons:
            verdict = "REFUSE"
        elif open_priors:
            verdict = "OPEN"
        else:
            verdict = "ADMIT"
        return {
            "verdict": verdict,
            "reasons": reasons,
            "token_budget": budget,
            "forecast": forecast,
            "contended": contended,
            "degraded": degraded or budget < int(max_tokens),
            "gpu_utilization_pct": probe.gpu_utilization_pct(snap),
            "device": device,
        }


class Logos:
    """Application mind. Judges the declared goal. Does not see Ethos sensors."""

    def __init__(self, path: Path):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._goal: dict = {}
        self._history: list[dict] = []
        if path.exists():
            saved = json.loads(path.read_text(encoding="utf-8"))
            self._history = saved.get("history", [])

    def set_goal(self, prompt: str, checks: dict | None) -> None:
        self._goal = {"prompt": prompt, "checks": checks or {}, "set_at": time.time()}

    def publish_brief(self) -> dict:
        checks = self._goal.get("checks") or {}
        return {
            "has_checkable_goal": bool(checks),
            "check_names": sorted(checks),
        }

    def judge(self, content: str) -> dict:
        checks = self._goal.get("checks") or {}
        if not content.strip():
            verdict = "FAIL"
            reasons = ["trunk returned empty content"]
        elif not checks:
            verdict = "OPEN"
            reasons = ["no checkable success criterion was declared"]
        else:
            reasons = []
            if "exact" in checks and content.strip() != str(checks["exact"]).strip():
                reasons.append("content does not exactly match the declared answer")
            if "must_include" in checks:
                for needle in checks["must_include"]:
                    if not contains_check(content, needle):
                        reasons.append(f"missing required text: {needle}")
            if "must_not_include" in checks:
                for needle in checks["must_not_include"]:
                    if contains_check(content, needle):
                        reasons.append(f"forbidden text present: {needle}")
            if checks.get("json"):
                try:
                    json.loads(content)
                except json.JSONDecodeError:
                    reasons.append("content is not JSON")
            verdict = "FAIL" if reasons else "PASS"
        record = {"verdict": verdict, "reasons": reasons, "at": time.time()}
        self._history.append(record)
        self._history = self._history[-200:]
        with var_lock(self.path.parent):
            self.path.write_text(json.dumps({"history": self._history}, indent=2) + "\n", encoding="utf-8")
        return {"verdict": verdict, "reasons": reasons, "content": content}


class Pathos:
    """User mind. Changes form. The content bytes stay the Logos content."""

    def __init__(self, path: Path):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            self._state = json.loads(path.read_text(encoding="utf-8"))
        else:
            self._state = {
                "audience": "unknown",
                "audience_declared": False,
                "events": [],
                "counts": {},
                "requests": {},
            }
            self._save()
        self._state.setdefault("audience_declared", self._state.get("audience") in {"human", "agent"})
        self._state.setdefault("requests", {})
        self._state.setdefault("events", [])
        self._state.setdefault("counts", {})

    def _save(self) -> None:
        with var_lock(self.path.parent):
            self.path.write_text(json.dumps(self._state, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    def observe_request(self, audience: str | None) -> None:
        if audience in {"human", "agent"}:
            self._state["audience"] = audience
            self._state["audience_declared"] = True
            self._save()

    def remember_request(self, request_id: str, audience: str | None = None) -> None:
        if not request_id:
            raise ValueError("request id is required")
        declared = audience if audience in {"human", "agent"} else None
        self._state.setdefault("requests", {})[request_id] = {
            "audience": declared or self._state.get("audience") or "unknown",
            "declared": bool(declared) or bool(self._state.get("audience_declared")),
        }
        self._save()

    def knows_request(self, request_id: str) -> bool:
        return bool(request_id) and request_id in (self._state.get("requests") or {})

    def present(self, content: str, verdict: str) -> dict:
        audience = self._state.get("audience") or "unknown"
        if audience == "agent":
            form = "structured"
            rendered = json.dumps({"verdict": verdict, "content": content}, ensure_ascii=True)
        elif audience == "human":
            form = "plain"
            rendered = content
        else:
            form = "plain"
            rendered = content
        return {
            "audience": audience,
            "form": form,
            "content": content,
            "rendered": rendered,
        }

    def consume(self, request_id: str, behaviour: str) -> dict:
        if behaviour not in {"used", "edited", "reasked", "ignored"}:
            raise ValueError("behaviour must be used, edited, reasked, or ignored")
        if not self.knows_request(request_id):
            raise ValueError("unknown request id")
        self._state["counts"][behaviour] = int(self._state["counts"].get(behaviour, 0)) + 1
        event = {"request_id": request_id, "behaviour": behaviour, "at": time.time()}
        self._state["events"].append(event)
        self._state["events"] = self._state["events"][-500:]
        recorded = (self._state.get("requests") or {}).get(request_id) or {}
        declared = bool(recorded.get("declared")) or bool(self._state.get("audience_declared"))
        # A declared audience stays. Consumption may guess only when the ask omitted one.
        if not declared:
            recent = [e["behaviour"] for e in self._state["events"][-3:]]
            if recent.count("edited") >= 1:
                self._state["audience"] = "human"
            elif recent.count("used") >= 2 and "edited" not in recent:
                self._state["audience"] = "agent"
        self._save()
        return {"audience": self._state["audience"], "counts": dict(self._state["counts"])}

    def published_counts(self) -> dict:
        return {"audience": self._state.get("audience"), "counts": dict(self._state.get("counts") or {})}
