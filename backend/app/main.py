"""FastAPI entrypoint skeleton for LASense 5th Urban UTM Backend (R2).

Install optional dependencies with:
    pip install -e ".[api]"
Run locally with:
    uvicorn backend.app.main:app --reload --port 8000
"""

from __future__ import annotations

try:
    from fastapi import FastAPI
except ImportError as exc:  # pragma: no cover
    raise RuntimeError(
        'FastAPI is not installed. Run: pip install -e ".[api]"'
    ) from exc

app = FastAPI(
    title="LASense 5th — Urban UTM API",
    version="0.2.0",
    description="Multistatic 5G ISAC low-altitude airspace monitoring API (z >= 30 m).",
)


@app.get("/health")
def health() -> dict[str, str]:
    """Readiness probe for the Urban UTM backend."""
    return {"status": "ok", "service": "lasense-utm-backend", "version": "0.2.0"}
