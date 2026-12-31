# Urban UTM 3D Dashboard (`frontend/`)

Interactive web frontend visualizing the SHTP low-altitude airspace (30–300 m) in 3D, consuming real-time track alerts from `backend/` (`WS /ws/tracks`).

## Planned Stack
- **Vite + React + TypeScript**
- **CesiumJS / Three.js** over OpenStreetMap SHTP 3D buildings
- **4 Quick Scenario Toggles**: *Daytime LAE*, *Night Anchor-UE OFF vs ON*, *Rain/Wind*, *Dark Drone Intrusion* + live Range–Doppler panel

## Local Setup (when initializing R2)
```bash
pnpm create vite . --template react-ts
pnpm add three lucide-react
pnpm dev
```
