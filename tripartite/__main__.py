"""Command line for the Thor reference harness."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from tripartite import ablation, doctor, probe
from tripartite.runtime import Runtime
from tripartite.serve import serve


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="tripartite")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("probe", help="print a machine snapshot")
    sub.add_parser("status", help="print runtime status")
    doctor_p = sub.add_parser("doctor", help="read-only preflight of weights, learner, witness, and ports")
    doctor_p.add_argument(
        "--idle",
        action="store_true",
        help="require the idle-and-safe state: 8791 and 8792 down, weights present, witness verifies, default choose is None",
    )
    ask = sub.add_parser("ask", help="run one request")
    ask.add_argument("prompt")
    ask.add_argument("--must-include", action="append", default=[])
    ask.add_argument("--must-not-include", action="append", default=[])
    ask.add_argument("--exact")
    ask.add_argument("--json", action="store_true", help="require the trunk content to be JSON")
    ask.add_argument("--veto", help="external veto reason; refuses before the trunk runs")
    ask.add_argument("--audience", choices=["human", "agent"])
    ask.add_argument("--max-tokens", type=int, default=96)
    ask.add_argument("--trunk")
    ask.add_argument("--allow-gpu", action="store_true")
    consume = sub.add_parser("consume", help="record consumption behaviour")
    consume.add_argument("request_id")
    consume.add_argument("behaviour", choices=["used", "edited", "reasked", "ignored"])
    sub.add_parser("verify", help="verify the witness chain")
    serve_p = sub.add_parser("serve", help="serve the local console")
    serve_p.add_argument("--host", default="127.0.0.1")
    serve_p.add_argument("--port", type=int, default=8791)
    ablate = sub.add_parser(
        "ablate",
        help="read the sealed ablation pre-registration and refuse to run it",
    )
    ablate.add_argument("--out", help="path for the receipt skeleton")
    ablate.add_argument("--trained-state", help="trained-state receipt; absent on this Thor")
    ablate.add_argument("--arm-receipt", help="candidate ablation arm receipt")
    return parser


def checks_from_ask_args(args: argparse.Namespace) -> dict | None:
    checks: dict = {}
    if args.exact is not None:
        checks["exact"] = args.exact
    if args.must_include:
        checks["must_include"] = list(args.must_include)
    if args.must_not_include:
        checks["must_not_include"] = list(args.must_not_include)
    if args.json:
        checks["json"] = True
    return checks or None


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.cmd == "probe":
        json.dump(probe.snapshot(), sys.stdout, indent=2)
        sys.stdout.write("\n")
        return 0
    if args.cmd == "serve":
        serve(args.host, args.port)
        return 0
    if args.cmd == "doctor":
        return doctor.run(idle=args.idle)
    if args.cmd == "ablate":
        try:
            return ablation.run(
                out=Path(args.out) if args.out else None,
                trained_state=Path(args.trained_state) if args.trained_state else None,
                arm_receipt=Path(args.arm_receipt) if args.arm_receipt else None,
            )
        except ablation.AblationError as exc:
            json.dump(
                {
                    "ablation_run": False,
                    "reason": "ablation was not run",
                    "error": str(exc),
                },
                sys.stdout,
                indent=2,
            )
            sys.stdout.write("\n")
            return 2

    runtime = Runtime()
    if args.cmd == "status":
        json.dump(runtime.status(), sys.stdout, indent=2)
    elif args.cmd == "ask":
        json.dump(
            runtime.ask(
                args.prompt,
                checks=checks_from_ask_args(args),
                audience=args.audience,
                max_tokens=args.max_tokens,
                trunk_id=args.trunk,
                allow_gpu=args.allow_gpu,
                veto=args.veto,
            ),
            sys.stdout,
            indent=2,
        )
    elif args.cmd == "consume":
        try:
            json.dump(runtime.consume(args.request_id, args.behaviour), sys.stdout, indent=2)
        except ValueError as exc:
            json.dump({"error": str(exc)}, sys.stdout, indent=2)
            sys.stdout.write("\n")
            return 1
    elif args.cmd == "verify":
        json.dump(runtime.witness.verify(), sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
