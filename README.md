# LASense 5th

**Multistatic 5G ISAC Urban Low-Altitude Airspace Surveillance (30–300 m)**

LASense 5th repurposes commercial public 5G mid-band signals (`100 MHz`) and a cluster of rooftop **RX-only** sensing nodes (zero added RF transmitters, zero gNodeB modifications, zero subscriber payload decryption) to detect unauthorized low-altitude UAVs (*Dark Drones*), fuse multistatic 3D tracks, and correlate against Remote ID / flight-permit APIs inside an **Urban UTM 3D Dashboard**.

> **Note for REV WIC 2026 Round 1 Judging:** Branch `main` remains frozen with the standalone Round 1 script [`round1/LASense_r1_sim.py`](round1/LASense_r1_sim.py). Active full-stack development happens on branch `dev`.

## Architecture Overview

1. **Core Engine (`src/lasense/`)**: 5G NR OFDM channel simulation (3GPP TR 38.901-aligned), symbol-level constellation slicing, `ECA-B` clutter cancellation, `Keystone/RFT`, `2D CA-CFAR`, multistatic 3D tracking (`IMM-Kalman` + `GNN/JPDA`), and 2-tier hybrid UAV-vs-Bird AI classifier.
2. **Urban UTM Backend (`backend/`)**: FastAPI + WebSocket service handling `< 30 m` privacy-filtered 3D tracks, Remote ID correlation, geofencing, and Human-in-the-Loop (HITL) camera cueing alerts.
3. **3D UTM Dashboard (`frontend/`)**: Interactive web map over Saigon Hi-Tech Park (SHTP) showing authorized LAE corridors, live Range–Doppler views, and *Dark Drone* alerts.

See [`docs/architecture.md`](docs/architecture.md) for the full 4-layer design, module boundaries, and JSON telemetry contract.

## Repository Layout

```text
├── round1/LASense_r1_sim.py     # Frozen Round 1 standalone reproducible simulation
├── src/lasense/                 # Core Python package (config, channel, dsp, tracking, ai)
├── backend/                     # FastAPI + WebSocket Urban UTM backend
├── frontend/                    # Web 3D Urban UTM dashboard (Vite + React/TS target)
├── configs/                     # Site & radio YAML configs (e.g., shtp_n78.yaml)
├── tests/                       # Automated unit & physics verification tests
├── docs/architecture.md         # Engineering architecture & telemetry contract
└── pyproject.toml               # Python package configuration
```

*(Large datasets `data/` and private/competition archives are excluded via `.gitignore`.)*

## Quick Start

### 1. Run Unit Tests (`lasense` core)
```bash
python -m unittest discover -s tests -v
```

### 2. Run Standalone Round 1 Simulation (`seed = 2026`)
Requires `numpy` and `matplotlib`:
```bash
python round1/LASense_r1_sim.py
```
Outputs `fig1_range_doppler_ecab.png` and `fig2_bistatic_link_budget.png` into `round1/figures/`.

## Verified Baseline Benchmarks (`Gr = 16 dBi`, `M_urban = 12 dB`)
- **Range Resolution (`B = 100 MHz`)**: `1.50–3.00 m` (`β = 0–120°`), `17.21 m` forward-scatter blind zone (`β = 170°`) → motivates 3-node multistatic geometry.
- **Stage 1 Detection Range (`EIRP_sky = 50 dBm`, body `0.01 m²`)**: `496–882 m` (`n78 3.75 GHz`), `602–1,070 m` (`n41 2.55 GHz`); blades Micro-Doppler: `436–529 m`.
- **Stage 1 R1 OFDM Sim (`n78`, `TDD 4:1`, `20 ms`)**: `SER = 0.000000`, `ECA-B = -60.6 dB`, `UAV SHTP` (`165 m, -8.1 m/s, 22.6 dB`), `Dark Drone` (`300 m, +12.5 m/s, 16.6 dB`).
