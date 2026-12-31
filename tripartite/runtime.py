"""One request through the reference harness."""

from __future__ import annotations

import time
import uuid
from pathlib import Path

from tripartite import arbitrate, learn, probe, trunk
from tripartite.cost import CostModel
from tripartite.fuel import FuelLedger
from tripartite.minds import Ethos, Logos, Pathos
from tripartite.witness import WitnessChain


ROOT = Path(__file__).resolve().parents[1]


class Runtime:
    def __init__(self, root: Path | None = None):
        self.root = root or ROOT
        self.var = self.root / "var"
        self.var.mkdir(parents=True, exist_ok=True)
        self.policy, self.policy_hash = arbitrate.load_policy(self.root / "policy" / "arbitration.json")
        self.cost = CostModel(self.var / "ethos-cost.json")
        self.fuel = FuelLedger(self.var / "fuel.json")
        self.witness = WitnessChain(self.var / "witness.jsonl")
        self.ethos = Ethos(self.cost, self.policy)
        self.logos = Logos(self.var / "logos.json")
        self.pathos = Pathos(self.var / "pathos.json")

    def _reload(self) -> None:
        """CLI and console share the files. Reload before reading or writing them."""
        self.cost = CostModel(self.var / "ethos-cost.json")
        self.fuel = FuelLedger(self.var / "fuel.json")
        self.logos = Logos(self.var / "logos.json")
        self.pathos = Pathos(self.var / "pathos.json")
        self.ethos = Ethos(self.cost, self.policy)

    def status(self) -> dict:
        self._reload()
        snap = probe.snapshot(probe_endpoints=True)
        found = trunk.discover()
        return {
            "runtime": "tripartite-lfm-harness",
            "trained_triad": False,
            "ablation_run": False,
            "policy_version": self.policy["version"],
            "policy_hash": self.policy_hash,
            "machine": {
                "hostname": snap["hostname"],
                "mem_available_mb": snap["mem_available_mb"],
                "junction_c": snap["junction_c"],
                "power_mw": snap["power_mw"],
                "contended": snap["contended"],
                "disk_free_gb": snap["disk"]["free_gb"],
                "gpu": snap["gpu"],
            },
            "trunks": found,
            "fuel": self.fuel.summary(),
            "scores": self.cost.score_summary(),
            "pathos": self.pathos.published_counts(),
            "witness": self.witness.verify(),
        }

    def ask(
        self,
        prompt: str,
        *,
        checks: dict | None = None,
        audience: str | None = None,
        max_tokens: int = 128,
        trunk_id: str | None = None,
        allow_gpu: bool = False,
        veto: str | None = None,
    ) -> dict:
        self._reload()
        request_id = uuid.uuid4().hex[:12]
        before = probe.snapshot(probe_endpoints=False)
        self.ethos.observe_machine(before)
        self.pathos.observe_request(audience)
        self.logos.set_goal(prompt, checks)

        if not prompt or not prompt.strip():
            veto = veto or "empty prompt"

        found = trunk.discover()
        chosen = trunk.choose(found, trunk_id, allow_gpu)
        if chosen is None and not veto:
            ethos_pub = {
                "verdict": "REFUSE",
                "reasons": ["no reachable trunk fits the admission policy"],
                "token_budget": 0,
                "forecast": None,
                "contended": before.get("contended"),
                "degraded": False,
            }
        else:
            tid = chosen["id"] if chosen else "none"
            device = chosen["device"] if chosen else "cpu"
            ethos_pub = self.ethos.publish(tid, max_tokens, self.fuel.remaining_j, _rail_mw(before, device))
            if ethos_pub["verdict"] != "REFUSE":
                bits = learn.observation_bits(before, prompt, checks, audience)
                choice = learn.choose(
                    self.var / "dianoia.dmnd",
                    bits,
                    int(ethos_pub["token_budget"]),
                    self.witness.verify()["count"],
                )
                ethos_pub["learner"] = choice
                if choice.get("tokens"):
                    ethos_pub["token_budget"] = int(choice["tokens"])
                    ethos_pub["forecast"] = self.cost.forecast(
                        tid,
                        ethos_pub["token_budget"],
                        _rail_mw(before, device),
                    )

        early = arbitrate.decide(self.policy, veto, ethos_pub, None, None)
        if early["verdict"] == "REFUSE":
            record = self.witness.append(
                "refuse",
                {
                    "request_id": request_id,
                    "policy_hash": self.policy_hash,
                    "decision": early,
                    "ethos": _public_ethos(ethos_pub),
                    "trunk": chosen["id"] if chosen else None,
                },
            )
            return {
                "request_id": request_id,
                "verdict": "REFUSE",
                "decision": early,
                "content": "",
                "presentation": None,
                "ethos": _public_ethos(ethos_pub),
                "witness": record["hash"],
                "trunk": chosen["id"] if chosen else None,
            }

        assert chosen is not None
        generated = trunk.generate(chosen, prompt, ethos_pub["token_budget"], self.logos.publish_brief())
        after = probe.snapshot(probe_endpoints=False)
        latency_ms = float(generated["latency_ms"])
        energy_j, energy_measured = _rail_energy(before, after, latency_ms, chosen["device"])
        system_j = _system_energy(before, after, latency_ms)
        self.fuel.debit(energy_j, request_id, energy_measured)

        if not generated["ok"]:
            logos_pub = {"verdict": "FAIL", "reasons": [generated.get("error") or "trunk error"], "content": ""}
            content = ""
        else:
            content = generated["content"]
            logos_pub = self.logos.judge(content)

        pathos_pub = self.pathos.present(logos_pub.get("content") or content, logos_pub["verdict"])
        arbitrate.assert_content_unchanged(logos_pub.get("content") or content, pathos_pub)
        decision = arbitrate.decide(self.policy, None, ethos_pub, logos_pub, pathos_pub)

        score = None
        if generated["ok"] and ethos_pub.get("forecast"):
            score = self.cost.observe(
                chosen["id"],
                ethos_pub["forecast"],
                latency_ms,
                energy_j,
                int(generated["completion_tokens"]),
            )
        learner = ethos_pub.get("learner") or {}
        learned = None
        if learner.get("action") is not None:
            on_time = None if score is None else bool(score.get("on_time"))
            learned = learn.learn(
                self.var / "dianoia.dmnd",
                learn.observation_bits(before, prompt, checks, audience),
                int(learner["action"]),
                int(learner.get("actions") or 1),
                learn.reward_for(decision["verdict"], on_time),
            )

        record = self.witness.append(
            "answer",
            {
                "request_id": request_id,
                "policy_hash": self.policy_hash,
                "trunk": chosen["id"],
                "device": chosen["device"],
                "decision": decision,
                "ethos": _public_ethos(ethos_pub),
                "logos": {"verdict": logos_pub["verdict"], "reasons": logos_pub["reasons"]},
                "pathos": {"audience": pathos_pub["audience"], "form": pathos_pub["form"]},
                "latency_ms": latency_ms,
                "energy_j": round(energy_j, 4),
                "energy_rail": "cpu_soc" if chosen["device"] == "cpu" else "gpu_plus_cpu_soc",
                "system_window_j": system_j,
                "energy_measured": energy_measured,
                "completion_tokens": generated.get("completion_tokens"),
                "content_sha256": _sha(content),
                "score": score,
                "learner": {"choice": learner, "after": learned},
            },
        )
        return {
            "request_id": request_id,
            "verdict": decision["verdict"],
            "decision": decision,
            "content": content if decision["content_allowed"] else "",
            "presentation": pathos_pub,
            "ethos": _public_ethos(ethos_pub),
            "logos": {"verdict": logos_pub["verdict"], "reasons": logos_pub["reasons"]},
            "trunk": chosen["id"],
            "latency_ms": latency_ms,
            "energy_j": round(energy_j, 4),
            "energy_rail": "cpu_soc" if chosen["device"] == "cpu" else "gpu_plus_cpu_soc",
            "system_window_j": system_j,
            "energy_measured": energy_measured,
            "score": score,
            "learner": {"choice": learner, "after": learned},
            "witness": record["hash"],
            "machine_before": {
                "mem_available_mb": before.get("mem_available_mb"),
                "junction_c": before.get("junction_c"),
                "power_mw": before.get("power_mw"),
                "contended": before.get("contended"),
            },
        }

    def consume(self, request_id: str, behaviour: str) -> dict:
        self._reload()
        result = self.pathos.consume(request_id, behaviour)
        record = self.witness.append(
            "consume",
            {"request_id": request_id, "behaviour": behaviour, "audience": result["audience"]},
        )
        result["witness"] = record["hash"]
        return result


def _public_ethos(ethos_pub: dict) -> dict:
    return {
        "verdict": ethos_pub.get("verdict"),
        "reasons": ethos_pub.get("reasons"),
        "token_budget": ethos_pub.get("token_budget"),
        "forecast": ethos_pub.get("forecast"),
        "contended": ethos_pub.get("contended"),
        "degraded": ethos_pub.get("degraded"),
    }


def _rail_mw(snapshot: dict, device: str) -> float | None:
    tegra = snapshot.get("tegrastats") or {}
    if device == "cpu":
        value = tegra.get("cpu_soc_mw")
        return float(value) if isinstance(value, (int, float)) and value > 0 else None
    parts = [tegra.get("gpu_mw"), tegra.get("cpu_soc_mw")]
    nums = [float(v) for v in parts if isinstance(v, (int, float)) and v > 0]
    if nums:
        return sum(nums)
    value = snapshot.get("power_mw")
    return float(value) if isinstance(value, (int, float)) and value > 0 else None


def _rail_energy(before: dict, after: dict, latency_ms: float, device: str) -> tuple[float, bool]:
    samples = [v for v in (_rail_mw(before, device), _rail_mw(after, device)) if v]
    if not samples:
        return 0.0, False
    watts = (sum(samples) / len(samples)) / 1000.0
    return watts * (latency_ms / 1000.0), True


def _system_energy(before: dict, after: dict, latency_ms: float) -> float | None:
    samples = [p for p in (before.get("power_mw"), after.get("power_mw")) if isinstance(p, (int, float)) and p > 0]
    if not samples:
        return None
    watts = (sum(samples) / len(samples)) / 1000.0
    return round(watts * (latency_ms / 1000.0), 4)


def _sha(text: str) -> str:
    import hashlib

    return hashlib.sha256(text.encode()).hexdigest()
