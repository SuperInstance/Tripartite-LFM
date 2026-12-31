"""A mind that keeps what this Thor teaches it.

The mind is the dianoia learner. Ethos still admits or refuses. Inside the
admitted budget, the mind chooses how many tokens to spend, then counts the
outcome. A later request reads that understanding. OPEN means the mind has
not yet earned a preference; it is not a guess dressed up as one.
"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

LIVE = Path(
    os.environ.get(
        "DIANOIA_LIVE",
        "/home/caseydigennaro/groksetup/dianoia/target/release/dianoia-live",
    )
)
WORLD = "thor-harness"
# Token budgets the mind may choose among. Ethos may shrink this set.
ACTIONS = (16, 32, 64, 96)


def available() -> bool:
    return LIVE.is_file() and os.access(LIVE, os.X_OK)


def observation_bits(snapshot: dict, prompt: str, checks: dict | None, audience: str | None) -> list[int]:
    bits: list[int] = []
    length = len(prompt or "")
    if length < 40:
        bits.append(0)
    elif length < 160:
        bits.append(1)
    else:
        bits.append(2)
    if checks:
        bits.append(3)
    if audience == "human":
        bits.append(4)
    elif audience == "agent":
        bits.append(5)
    if snapshot.get("contended"):
        bits.append(6)
    mem = snapshot.get("mem_available_mb") or 0
    if mem < 8_000:
        bits.append(7)
    elif mem < 20_000:
        bits.append(8)
    else:
        bits.append(9)
    junction = snapshot.get("junction_c") or 0
    if junction >= 70:
        bits.append(10)
    elif junction >= 60:
        bits.append(11)
    else:
        bits.append(12)
    return bits


def choose(mind: Path, bits: list[int], budget: int, step: int) -> dict:
    """Pick a token budget the mind has earned, or report OPEN."""
    legal = [n for n in ACTIONS if n <= max(16, int(budget))]
    if not legal:
        legal = [max(16, int(budget))]
    if not available():
        return {"verdict": "OPEN", "tokens": legal[0], "reason": "dianoia learner is not built"}
    parsed = _run(
        [
            "decide",
            "--mind",
            str(mind),
            "--world",
            WORLD,
            "--bits",
            ",".join(str(b) for b in bits),
            "--actions",
            str(len(legal)),
            "--step",
            str(step),
            "--seed",
            "1",
        ]
    )
    if parsed is None or "action" not in parsed:
        return {"verdict": "OPEN", "tokens": legal[0], "reason": "learner did not decide"}
    action = int(parsed["action"])
    if action >= len(legal):
        action = 0
    observations = int(parsed.get("steps") or 0)
    # A blank mind ties every action. Until it has lived a few outcomes,
    # the choice is exploration and the verdict stays OPEN.
    verdict = "OPEN" if observations < 3 else "LEARNED"
    return {
        "verdict": verdict,
        "tokens": legal[action],
        "action": action,
        "actions": len(legal),
        "score": parsed.get("score"),
        "identity": parsed.get("identity"),
        "legal": legal,
    }


def reward_for(verdict: str, on_time: bool | None, consumed: str | None = None) -> int:
    if verdict == "PASS":
        base = 8
    elif verdict == "FAIL":
        base = -8
    elif verdict == "REFUSE":
        base = 0
    else:
        base = 1 if on_time else -2
    if consumed == "used":
        base += 2
    elif consumed == "ignored":
        base -= 2
    return max(-32, min(32, base))


def learn(mind: Path, bits: list[int], action: int, actions: int, reward: int) -> dict | None:
    if not available() or actions <= 0:
        return None
    return _run(
        [
            "learn",
            "--mind",
            str(mind),
            "--world",
            WORLD,
            "--bits",
            ",".join(str(b) for b in bits),
            "--action",
            str(action),
            "--actions",
            str(actions),
            "--reward",
            str(reward),
            "--save",
            str(mind),
            "--seed",
            "1",
        ]
    )


def _run(args: list[str]) -> dict | None:
    try:
        proc = subprocess.run(
            [str(LIVE), *args],
            capture_output=True,
            text=True,
            timeout=8,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if proc.returncode != 0:
        return None
    out: dict[str, str] = {}
    for line in proc.stdout.splitlines():
        parts = line.split(maxsplit=1)
        if len(parts) == 2:
            out[parts[0]] = parts[1]
    return out
