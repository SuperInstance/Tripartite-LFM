"""Private-state ablation runner. Refuses to run while trained state is absent."""

from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PREREG_NAME = "prereg/private-state-ablation.md"
PLAY_TEST_KINDS = {
    "harness_play_test",
    "harness-play-test",
    "play_test",
    "play-test",
}
PLAY_TEST_LABELS = {
    "harness play-test",
    "harness play test",
    "play-test",
    "play test",
}
TRAINED_KIND = "trained_private_state"
ARM_KIND = "private_state_ablation_arm"
SKELETON_KIND = "private_state_ablation"


class AblationError(ValueError):
    """The runner refused a receipt or a missing pre-registration."""


def prereg_path(root: Path | None = None) -> Path:
    return (root or ROOT) / PREREG_NAME


def read_prereg(root: Path | None = None) -> dict:
    path = prereg_path(root)
    if not path.is_file():
        raise AblationError(f"pre-registration is missing: {path}")
    text = path.read_text(encoding="utf-8")
    sealed = "sealed, not run" in text.lower() or "**sealed, not run.**" in text.lower()
    arms = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped[:2] in {"1.", "2.", "3.", "4.", "5."} and "**" in stripped:
            arms.append(stripped)
    return {
        "path": str(path),
        "sealed_not_run": sealed,
        "status": "sealed, not run" if sealed else "unknown",
        "arms": arms,
        "min_requests_per_arm": 40,
        "text_sha256": _sha(text),
    }


def _sha(text: str) -> str:
    import hashlib

    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _load_json(path: Path) -> dict:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise AblationError(f"receipt is unreadable: {path}") from exc
    if not isinstance(payload, dict):
        raise AblationError(f"receipt is not an object: {path}")
    return payload


def is_play_test_receipt(payload: dict) -> bool:
    kind = str(payload.get("kind") or "").strip().lower()
    label = str(payload.get("label") or payload.get("score_label") or "").strip().lower()
    if kind in PLAY_TEST_KINDS or label in PLAY_TEST_LABELS:
        return True
    if payload.get("harness_play_test") is True:
        return True
    return False


def load_arm_receipt(path: Path) -> dict:
    payload = _load_json(path)
    if is_play_test_receipt(payload):
        raise AblationError("a harness play-test receipt cannot be loaded as an ablation arm")
    kind = str(payload.get("kind") or "")
    if kind != ARM_KIND:
        raise AblationError("receipt is not a private-state ablation arm")
    return payload


def trained_state_present(path: Path | None) -> bool:
    if path is None or not path.is_file():
        return False
    payload = _load_json(path)
    if is_play_test_receipt(payload):
        raise AblationError("a harness play-test receipt cannot be loaded as an ablation arm")
    if str(payload.get("kind") or "") != TRAINED_KIND:
        return False
    return bool(payload.get("trained_triad"))


def default_trained_state_path(root: Path | None = None) -> Path:
    return (root or ROOT) / "var" / "trained-state.json"


def receipt_skeleton(prereg: dict, *, trained_state: Path | None, arm_receipt: Path | None) -> dict:
    return {
        "kind": SKELETON_KIND,
        "ablation_run": False,
        "trained_triad": False,
        "prereg": prereg["path"],
        "prereg_status": prereg["status"],
        "prereg_sha256": prereg["text_sha256"],
        "arms": prereg["arms"],
        "min_requests_per_arm": prereg["min_requests_per_arm"],
        "trained_state_receipt": None if trained_state is None else str(trained_state),
        "arm_receipt": None if arm_receipt is None else str(arm_receipt),
        "verdict": None,
        "reason": "ablation was not run",
    }


def write_skeleton(path: Path, skeleton: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(skeleton, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def run(
    *,
    root: Path | None = None,
    out: Path | None = None,
    trained_state: Path | None = None,
    arm_receipt: Path | None = None,
) -> int:
    root = root or ROOT
    prereg = read_prereg(root)
    trained_path = Path(trained_state) if trained_state is not None else default_trained_state_path(root)
    arm_path = Path(arm_receipt) if arm_receipt is not None else None
    out_path = Path(out) if out is not None else (root / "prereg" / "ablation-receipt-skeleton.json")

    if arm_path is not None:
        load_arm_receipt(arm_path)

    skeleton = receipt_skeleton(prereg, trained_state=trained_path, arm_receipt=arm_path)
    write_skeleton(out_path, skeleton)

    has_trained = trained_state_present(trained_path if trained_path.is_file() else None)
    report = {
        "ablation_run": False,
        "trained_triad": False,
        "trained_state_receipt_present": has_trained,
        "prereg_status": prereg["status"],
        "receipt_skeleton": str(out_path),
        "reason": "ablation was not run",
    }
    if not has_trained:
        report["reason"] = "ablation was not run"
        report["detail"] = "trained-state receipt is absent"
        json.dump(report, sys.stdout, indent=2)
        sys.stdout.write("\n")
        return 2

    # A trained-state receipt is still not a run. This scaffold never decodes.
    report["detail"] = "trained-state receipt is present; sealed ablation was not run"
    json.dump(report, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 2
