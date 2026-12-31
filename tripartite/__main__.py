"""Command line for the Thor reference harness."""

from __future__ import annotations

import argparse
import json
import sys

from tripartite import probe
from tripartite.runtime import Runtime
from tripartite.serve import serve


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="tripartite")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("probe", help="print a machine snapshot")
    sub.add_parser("status", help="print runtime status")
    ask = sub.add_parser("ask", help="run one request")
    ask.add_argument("prompt")
    ask.add_argument("--must-include", action="append", default=[])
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
    args = parser.parse_args(argv)

    if args.cmd == "probe":
        json.dump(probe.snapshot(), sys.stdout, indent=2)
        sys.stdout.write("\n")
        return 0
    if args.cmd == "serve":
        serve(args.host, args.port)
        return 0

    runtime = Runtime()
    if args.cmd == "status":
        json.dump(runtime.status(), sys.stdout, indent=2)
    elif args.cmd == "ask":
        checks = {"must_include": args.must_include} if args.must_include else None
        json.dump(
            runtime.ask(
                args.prompt,
                checks=checks,
                audience=args.audience,
                max_tokens=args.max_tokens,
                trunk_id=args.trunk,
                allow_gpu=args.allow_gpu,
            ),
            sys.stdout,
            indent=2,
        )
    elif args.cmd == "consume":
        json.dump(runtime.consume(args.request_id, args.behaviour), sys.stdout, indent=2)
    elif args.cmd == "verify":
        json.dump(runtime.witness.verify(), sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
