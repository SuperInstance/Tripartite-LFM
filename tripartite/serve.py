"""Local operator console and JSON API. Stdlib only."""

from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from tripartite.runtime import DEFAULT_MAX_TOKENS, Runtime


CONSOLE = Path(__file__).with_name("console.html")


def console_ask_body(
    prompt: str,
    *,
    exact: str | None = None,
    must_include: list[str] | None = None,
    must_not_include: list[str] | None = None,
    json_check: bool = False,
    veto: str | None = None,
    audience: str | None = "human",
    max_tokens: int = DEFAULT_MAX_TOKENS,
) -> dict:
    """Build the console /v1/ask body, including the Logos checks and veto."""
    checks: dict = {}
    if exact is not None and str(exact).strip() != "":
        checks["exact"] = str(exact)
    if must_include:
        checks["must_include"] = list(must_include)
    if must_not_include:
        checks["must_not_include"] = list(must_not_include)
    if json_check:
        checks["json"] = True
    body = {
        "prompt": prompt,
        "audience": audience,
        "max_tokens": int(max_tokens),
        "checks": checks or None,
    }
    if veto:
        body["veto"] = veto
    return body


def make_handler(runtime: Runtime):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, fmt: str, *args) -> None:
            return

        def _send(self, code: int, body: bytes, content_type: str) -> None:
            self.send_response(code)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def _json(self, code: int, payload: dict) -> None:
            self._send(code, json.dumps(payload, indent=2).encode(), "application/json")

        def _read_json(self) -> dict:
            length = int(self.headers.get("Content-Length") or 0)
            raw = self.rfile.read(length) if length else b"{}"
            if not raw:
                return {}
            return json.loads(raw.decode("utf-8"))

        def do_GET(self) -> None:
            path = urlparse(self.path).path
            if path in {"/", "/console"}:
                self._send(200, CONSOLE.read_bytes(), "text/html; charset=utf-8")
                return
            if path == "/v1/status":
                self._json(200, runtime.status())
                return
            if path == "/v1/witness":
                self._json(200, runtime.witness_report())
                return
            self._json(404, {"error": "not found"})

        def do_POST(self) -> None:
            path = urlparse(self.path).path
            try:
                payload = self._read_json()
            except json.JSONDecodeError:
                self._json(400, {"error": "invalid JSON"})
                return
            if path == "/v1/ask":
                prompt = payload.get("prompt") or ""
                result = runtime.ask(
                    prompt,
                    checks=payload.get("checks"),
                    audience=payload.get("audience"),
                    max_tokens=int(payload["max_tokens"]) if payload.get("max_tokens") is not None else DEFAULT_MAX_TOKENS,
                    trunk_id=payload.get("trunk"),
                    allow_gpu=bool(payload.get("allow_gpu")),
                    veto=payload.get("veto"),
                )
                self._json(200, result)
                return
            if path == "/v1/consume":
                try:
                    result = runtime.consume(payload.get("request_id") or "", payload.get("behaviour") or "")
                except ValueError as exc:
                    self._json(400, {"error": str(exc)})
                    return
                self._json(200, result)
                return
            self._json(404, {"error": "not found"})

    return Handler


def serve(host: str = "127.0.0.1", port: int = 8791) -> None:
    runtime = Runtime()
    httpd = ThreadingHTTPServer((host, port), make_handler(runtime))
    print(f"tripartite console http://{host}:{port}/", flush=True)
    httpd.serve_forever()
