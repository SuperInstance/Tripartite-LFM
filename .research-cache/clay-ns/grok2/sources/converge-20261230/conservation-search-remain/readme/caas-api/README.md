# caas-api

**Conservation-as-a-Service API** — a FastAPI server exposing spectral conservation computations over HTTP and WebSockets.

## What This Gives You

- **REST endpoints** for spectral analysis, conservation scoring, and regime detection
- **WebSocket streaming** for real-time spectral monitoring
- **Docker-ready** — single `Dockerfile` for containerized deployment
- **SDK integration** — wraps `conservation-spectral` for on-demand computation

## Quick Start

```bash
# Install and run locally
pip install caas-api
uvicorn app.main:app --host 0.0.0.0 --port 8000

# Or with Docker
docker build -t caas-api .
docker run -p 8000:8000 caas-api
```

## API Reference

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Health check |
| `/analyze` | POST | Run spectral analysis on input data |
| `/conserve` | POST | Compute conservation scores |
| `/ws/stream` | WebSocket | Real-time spectral stream |

## How It Fits

`caas-api` is the HTTP face of the `conservation-spectral` SDK. It's the deployment target for `octomap-conservation-poc` and `dial-space-explorer`, and integrates with the PLATO fleet via `a2a-protocol`.

## Installation

```bash
pip install caas-api
```

Requires Python 3.10+, `fastapi`, `uvicorn`, `conservation-spectral`, `numpy`, `scipy`.

## Testing

```bash
pip install -e ".[dev]"
pytest
```

## License

MIT
