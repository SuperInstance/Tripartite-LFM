"""One frozen run of the recognition instrument battery."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PREREG = ROOT / "PRE-REGISTRATION.md"
EXPECTED = "2db01c1471c9d6862a556074ba97b12daee235f4effd4241b1996fa8720c3de5"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(cmd: list[str], cwd: Path) -> None:
    print("+", " ".join(cmd), flush=True)
    subprocess.run(cmd, cwd=cwd, check=True)


def main() -> None:
    digest = sha256_file(PREREG)
    if digest != EXPECTED:
        raise SystemExit(f"prereg hash mismatch: {digest} != {EXPECTED}")
    print(f"prereg-sha256 {digest}", flush=True)
    out = ROOT / "out"
    out.mkdir(parents=True, exist_ok=True)

    run([sys.executable, "rescore_rooms.py"], ROOT)

    track_d = ROOT / "track-d"
    run(
        [
            "cargo",
            "run",
            "--release",
            "--",
            "--prereg",
            str(PREREG),
            "--out",
            str(out / "track-d"),
        ],
        track_d,
    )
    run([sys.executable, "score_track_d.py"], ROOT)
    run([sys.executable, "run_track_l.py"], ROOT)

    summary = {
        "prereg_sha256": digest,
        "rescore": json.loads((out / "rescore-rooms.json").read_text()),
        "track_d": json.loads((out / "track-d-score.json").read_text()),
        "track_l": json.loads((out / "track-l" / "score.json").read_text()),
    }
    (out / "RUN.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print("wrote", out / "RUN.json", flush=True)


if __name__ == "__main__":
    main()
