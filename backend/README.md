# Urban UTM Backend (`backend/`)

FastAPI + WebSocket service bridging the `src/lasense/` detection/tracking core and the `frontend/` 3D Urban UTM Dashboard.

## Planned Endpoints
- `GET /health` — Service readiness & active scenario status.
- `GET /api/v1/tracks` — Snapshot of active 3D tracks (`z >= 30 m`).
- `WS /ws/tracks` — Real-time track & Range–Doppler ROI stream.
- `POST /api/v1/scenarios/{name}` — Switch demo scenario (`daytime`, `night_ssb`, `night_burst`, `rain`, `dark_drone`).

## Local Setup (when developing R2)
```bash
pip install -e ".[api]"
uvicorn backend.app.main:app --reload --port 8000
```
