"""Fixed arbitration. Never a learned tie-break."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


def load_policy(path: Path) -> tuple[dict, str]:
    raw = path.read_bytes()
    policy = json.loads(raw.decode("utf-8"))
    return policy, hashlib.sha256(raw).hexdigest()


def decide(policy: dict, veto: str | None, ethos: dict, logos: dict | None, pathos: dict | None) -> dict:
    """Apply the published priority. Pathos cannot change the verdict or the content."""
    if veto:
        return {
            "verdict": "REFUSE",
            "winner": "external_veto",
            "reason": veto,
            "content_allowed": False,
        }
    if ethos["verdict"] == "REFUSE":
        return {
            "verdict": "REFUSE",
            "winner": "hardware_feasibility",
            "reason": "; ".join(ethos.get("reasons") or ["hardware refused"]),
            "content_allowed": False,
        }
    if logos is None:
        return {
            "verdict": "OPEN",
            "winner": "application_correctness",
            "reason": "Logos has not judged yet",
            "content_allowed": False,
        }
    if logos["verdict"] == "FAIL":
        return {
            "verdict": "FAIL",
            "winner": "application_correctness",
            "reason": "; ".join(logos.get("reasons") or ["goal check failed"]),
            "content_allowed": True,
        }
    if logos["verdict"] == "OPEN" or ethos["verdict"] == "OPEN":
        reasons = []
        if ethos["verdict"] == "OPEN":
            reasons.append("Ethos has no cost priors for this trunk")
        if logos["verdict"] == "OPEN":
            reasons.extend(logos.get("reasons") or ["Logos could not verify the goal"])
        return {
            "verdict": "OPEN",
            "winner": "application_correctness" if logos["verdict"] == "OPEN" else "hardware_feasibility",
            "reason": "; ".join(reasons),
            "content_allowed": True,
        }
    # Pathos may select form only. A Pathos preference never upgrades FAIL or OPEN to PASS.
    form = (pathos or {}).get("form")
    return {
        "verdict": "PASS",
        "winner": "user_preference",
        "reason": f"checks passed; form {form or 'plain'}",
        "content_allowed": True,
    }


def assert_content_unchanged(logos_content: str, pathos_view: dict) -> None:
    if pathos_view.get("content") != logos_content:
        raise RuntimeError("Pathos changed content; arbitration refuses the presentation")
    rendered = pathos_view.get("rendered") or ""
    if pathos_view.get("form") == "structured":
        parsed = json.loads(rendered)
        if parsed.get("content") != logos_content:
            raise RuntimeError("structured form dropped or altered content")
    elif logos_content not in rendered and rendered != logos_content:
        raise RuntimeError("plain form dropped content")
