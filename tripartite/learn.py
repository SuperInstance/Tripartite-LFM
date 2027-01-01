"""A mind that keeps what this Thor teaches it.

The mind is the dianoia learner. Ethos still admits or refuses. Inside the
admitted budget, the mind chooses how many tokens to spend, then counts the
outcome. A later request reads that understanding. OPEN means the mind has
not yet earned a preference; it is not a guess dressed up as one.
"""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

from tripartite.lock import var_lock

LIVE = Path(
    os.environ.get(
        "DIANOIA_LIVE",
        "/home/caseydigennaro/groksetup/dianoia/target/release/dianoia-live",
    )
)
CENSUS = Path(
    os.environ.get(
        "DIANOIA_CENSUS",
        str(LIVE.with_name("dianoia")),
    )
)
WORLD = "thor-harness"
# Token budgets the mind may choose among. Ethos may shrink this set.
ACTIONS = (16, 32, 64, 96)
OPEN_UNTIL_ANSWERS = 3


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
        return {
            "verdict": "OPEN",
            "tokens": legal[0],
            "reason": "dianoia learner is not built",
            "step": int(step),
        }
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
        return {
            "verdict": "OPEN",
            "tokens": legal[0],
            "reason": "learner did not decide",
            "step": int(step),
        }
    action = int(parsed["action"])
    if action >= len(legal):
        action = 0
    # OPEN follows the learner-owned answered-request step, not the witness count
    # and not consume-time mind updates.
    verdict = "OPEN" if int(step) < OPEN_UNTIL_ANSWERS else "LEARNED"
    return {
        "verdict": verdict,
        "tokens": legal[action],
        "action": action,
        "actions": len(legal),
        "score": parsed.get("score"),
        "identity": parsed.get("identity"),
        "legal": legal,
        "step": int(step),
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


def state_path(mind: Path) -> Path:
    return Path(mind).with_name("learner.json")


def mind_census_steps(mind: Path) -> int | None:
    """Answered outcomes already stored in the mind. None if the mind is absent."""
    mind = Path(mind)
    if not mind.is_file():
        return None
    if not CENSUS.is_file() or not os.access(CENSUS, os.X_OK):
        raise RuntimeError("mind census is unavailable; refusing to treat that mind as step 0")
    try:
        proc = subprocess.run(
            [str(CENSUS), "census", "--mind", str(mind)],
            capture_output=True,
            text=True,
            timeout=8,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise RuntimeError("mind census failed; refusing to treat that mind as step 0") from exc
    if proc.returncode != 0:
        raise RuntimeError("mind census failed; refusing to treat that mind as step 0")
    for line in proc.stdout.splitlines():
        parts = line.split(maxsplit=1)
        if len(parts) == 2 and parts[0] == "steps":
            return int(parts[1])
    raise RuntimeError("mind census omitted steps; refusing to treat that mind as step 0")


def load_state(mind: Path) -> dict:
    path = state_path(mind)
    if path.exists():
        state = json.loads(path.read_text(encoding="utf-8"))
    else:
        state = {}
        # learner.json is the counted-answer ledger. When it is absent, seed
        # from the outcomes already stored in the mind rather than step 0.
        seeded = mind_census_steps(mind)
        if seeded is not None:
            state["steps"] = seeded
    state.setdefault("steps", 0)
    state.setdefault("requests", {})
    return state


def save_state(mind: Path, state: dict) -> None:
    path = state_path(mind)
    with var_lock(path.parent):
        path.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def counted_step(mind: Path) -> int:
    return int(load_state(mind).get("steps") or 0)


def remember_choice(mind: Path, request_id: str, bits: list[int], choice: dict) -> None:
    if not request_id or choice.get("action") is None:
        return
    state = load_state(mind)
    state["requests"][request_id] = {
        "bits": list(bits),
        "action": int(choice["action"]),
        "actions": int(choice.get("actions") or 1),
    }
    save_state(mind, state)


def record_answer(mind: Path) -> int:
    """Advance the learner-owned step after learn() counted an answered request."""
    state = load_state(mind)
    state["steps"] = counted_step(mind) + 1
    save_state(mind, state)
    return int(state["steps"])


def consumption_reward(behaviour: str) -> int | None:
    if behaviour == "used":
        return 2
    if behaviour == "ignored":
        return -2
    return None


def apply_consumption(mind: Path, request_id: str, behaviour: str) -> dict | None:
    """Apply the documented consumption reward. Does not advance the answered step."""
    reward = consumption_reward(behaviour)
    if reward is None:
        return None
    stored = (load_state(mind).get("requests") or {}).get(request_id)
    if not stored:
        return None
    return learn(
        mind,
        list(stored.get("bits") or []),
        int(stored["action"]),
        int(stored.get("actions") or 1),
        reward,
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
