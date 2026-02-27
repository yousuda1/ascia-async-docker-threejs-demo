# ASCIA Async + Docker + Three.js Demo

This repository demonstrates:
- **Async Python backend** (FastAPI)
- **Dockerized services** (backend + frontend)
- **Real-time telemetry streaming** over **WebSockets**
- A **Three.js viewer** rendering **live dynamic data** (not a static scene)

## Architecture
- `backend/` (FastAPI, async)
  - `/ws` WebSocket: pushes telemetry batches every tick
  - `/devices` REST: list devices
  - `/telemetry/latest` REST: current snapshot
  - `/health` for health checks
- `frontend/` (Nginx + Three.js)
  - Connects to backend WS and renders moving devices in 3D
  - Color encodes temperature, size encodes battery

## Run (one command)
```bash
docker compose up --build
