# LASense 5th — System Architecture

## 1. 4-Layer Architecture

```text
[Layer 1: Field Sensors]
  Commercial 5G gNodeBs (n78 3.75 / n41 2.55 GHz, 100 MHz, TDD 4:1)
       │  (ambient DL illumination; nighttime Wake-on-SSB + Anchor-UE burst)
       ▼
  3x Rooftop RX-only Nodes (16 dBi uptilt + Reference RX, 1PPS/GPSDO)
       │  (Symbol-level OFDM slicing — NO subscriber payload decryption)
       │  (Edge-at-Node FPGA: ECA-B + 2D CA-CFAR, ~7.86 Gbps → 2–15 Mbps/node)
       ▼
[Layer 2: Transport]
  Existing 5G UL or Fiber Backhaul (2–15 Mbps/node)
       ▼
[Layer 3: Edge Server / Cloud]
  src/lasense/tracking  → Multistatic 3D fusion (IMM-Kalman, GNN/JPDA, ≥ 30 m cutoff)
  src/lasense/ai        → 2-tier Hybrid Classifier (3D Kinematics + Micro-Doppler CNN)
       │  (lightweight 3D JSON track stream)
       ▼
[Layer 4: Urban UTM Platform]
  backend/  → FastAPI + WebSocket (Remote ID correlation, geofencing, HITL cueing)
  frontend/ → Web 3D SHTP Dashboard (authorized corridors, red alerts, Range–Doppler)
```

## 2. Module Boundaries & Responsibilities

| Path | Responsibility | Primary Owner(s) |
| :--- | :--- | :--- |
| `src/lasense/config.py` | Typed radar & site configuration (`configs/shtp_n78.yaml`) | Shared |
| `src/lasense/channel/` | 5G NR OFDM waveform, TDD 4:1 mask, 3GPP TR 38.901 channel | Trọng Phú, Hiếu Nhân |
| `src/lasense/dsp/` | Link budget, Constellation Slicing, `ECA-B`, `Keystone/RFT`, `2D CA-CFAR` | Trọng Phú, Hiếu Nhân |
| `src/lasense/tracking/` | Multistatic 3D triangulation, `IMM-Kalman`, `GNN/JPDA` | Hoàng Nam |
| `src/lasense/ai/` | Hybrid Kinematics + Micro-Doppler CNN (UAV vs Bird/Clutter) | Hoàng Nam |
| `backend/` | FastAPI REST/WebSocket API, Remote ID matching, geofencing, HITL | Đình Khôi |
| `frontend/` | Interactive 3D SHTP Urban UTM Dashboard | Đình Khôi |
| `tests/` | Automated unit & physics verification tests | Trọng Phú, Hiếu Nhân |

## 3. Track Telemetry JSON Contract (`src/lasense` → `backend` → `frontend`)

```json
{
  "track_id": "TRK-001",
  "timestamp_ms": 1735629600120,
  "position_enu_m": { "x": 165.0, "y": 42.3, "z": 68.5 },
  "velocity_mps": { "vx": -8.1, "vy": 1.2, "vz": 0.0 },
  "classification": "UAV",
  "confidence": 0.91,
  "remote_id_match": false,
  "alert_level": "HIGH",
  "requires_hitl_verify": true,
  "source_nodes": ["RX-01", "RX-02", "RX-03"]
}
```

## 4. Non-Negotiable Privacy & Safety Constraints
- **Zero RF Transmission**: RX-only sensing nodes; no jamming or counter-UAS actuation.
- **Privacy-by-Design (`z >= 30 m`)**: Hard edge altitude cutoff excludes ground traffic, pedestrians, and residences (Law 91/2025/QH15).
- **Zero Subscriber Decryption**: Symbol-level OFDM constellation slicing never accesses PDCP payloads or C-RNTI keys.
- **Public 5G Only**: No reliance on carrier Network Slicing, guaranteed QoS, or Private 5G.
