#!/usr/bin/env python3
"""Select decorative and legible arms from the frozen ladder. No LLM calls."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

D_ORDER = [
    ("hatched-2x2", "0.30"),
    ("hatched-2x2", "0.20"),
    ("hatched-2x2", "0.15"),
    ("threshold", "0.20"),
    ("threshold", "0.15"),
    ("threshold", "0.05"),
    ("hatch3x3", "0.30"),
    ("glyph3x5", "0.30"),
]
L_ORDER = [
    ("glyph3x5", "0.05"),
    ("glyph3x5", "0.00"),
    ("hatch3x3", "0.05"),
    ("hatch3x3", "0.00"),
    ("hatched-2x2", "0.00"),
    ("hatched-2x2", "0.05"),
]


def load_ladder(path: Path) -> list[dict]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def verdict_map(rows: list[dict]) -> dict[tuple[str, str, str], dict]:
    out = {}
    for row in rows:
        key = (row["address"], row["encoding"], f"{float(row['noise']):.2f}")
        out[key] = row
    return out


def first_match(order, addresses, vmap, want: str):
    for encoding, noise in order:
        hits = []
        ok = True
        for addr in addresses:
            row = vmap.get((addr, encoding, noise))
            if row is None or row["verdict"] != want:
                ok = False
                break
            hits.append(row)
        if ok:
            return {"encoding": encoding, "noise": noise, "rows": hits}
    return None


def main() -> None:
    manifest = json.loads((ROOT / "raw" / "manifest.json").read_text(encoding="utf-8"))
    rows = load_ladder(ROOT / "raw" / "ladder.jsonl")
    vmap = verdict_map(rows)
    pairs = {}
    for item in manifest:
        pairs.setdefault(item["pair"], []).append(item["address"])

    selection = {"pairs": {}, "blocked": []}
    lines = [
        "# ARM-SELECTION",
        "",
        "Written after the perspect ladder and before any favorite call.",
        "Selection rule is PRE-REGISTRATION.md. Thresholds were not moved.",
        "",
    ]
    for pair, addresses in pairs.items():
        d = first_match(D_ORDER, addresses, vmap, "decorative")
        l = first_match(L_ORDER, addresses, vmap, "legible")
        blocked = d is None or l is None
        selection["pairs"][pair] = {
            "addresses": addresses,
            "decorative": None
            if d is None
            else {"encoding": d["encoding"], "noise": d["noise"]},
            "legible": None
            if l is None
            else {"encoding": l["encoding"], "noise": l["noise"]},
            "blocked": blocked,
        }
        lines.append(f"## Pair `{pair}`")
        lines.append("")
        if d is None:
            lines.append("Decorative arm: **blocked** — no ladder row was decorative on both writings.")
        else:
            lines.append(
                f"Decorative arm: `{d['encoding']}` @ noise `{d['noise']}` "
                f"(decorative on both writings)."
            )
            for row in d["rows"]:
                lines.append(
                    f"- `{row['address']}`: verdict `{row['verdict']}`, "
                    f"accuracy_own `{row['accuracy_own']:.6f}`, "
                    f"contrast `{row['directional_contrast']:.6f}`"
                )
        lines.append("")
        if l is None:
            lines.append("Legible arm: **blocked** — no ladder row was legible on both writings.")
        else:
            lines.append(
                f"Legible arm: `{l['encoding']}` @ noise `{l['noise']}` "
                f"(legible on both writings)."
            )
            for row in l["rows"]:
                lines.append(
                    f"- `{row['address']}`: verdict `{row['verdict']}`, "
                    f"accuracy_own `{row['accuracy_own']:.6f}`, "
                    f"contrast `{row['directional_contrast']:.6f}`"
                )
        lines.append("")
        if blocked:
            selection["blocked"].append(pair)
            lines.append("This pair is blocked. Favorite calls for D/L on this pair will not run.")
            lines.append("")

    (ROOT / "raw" / "arm-selection.json").write_text(
        json.dumps(selection, indent=2) + "\n", encoding="utf-8"
    )
    (ROOT / "ARM-SELECTION.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(selection, indent=2))


if __name__ == "__main__":
    main()
