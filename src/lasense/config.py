"""Typed configuration defaults for LASense 5th (pure stdlib, mirrors configs/shtp_n78.yaml)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RadarConfig:
    """Bistatic/Multistatic 5G ISAC radio and receiver parameters."""

    band_name: str
    fc_hz: float
    bandwidth_hz: float = 100.0e6
    eta_dl: float = 0.75
    eirp_sky_stage1_dbm: float = 50.0
    eirp_sky_stage2_dbm: float = 65.0
    gr_dbi: float = 16.0
    nf_db: float = 6.0
    l_sys_db: float = 8.0
    m_urban_clutter_db: float = 12.0
    rcs_body_m2: float = 0.01
    rcs_blades_m2: float = 3.0e-4
    snr_body_req_db: float = 13.0
    snr_blades_req_db: float = 10.0
    min_altitude_m: float = 30.0
    max_altitude_m: float = 300.0


SHTP_N78_DEFAULT = RadarConfig(band_name="n78", fc_hz=3.75e9)
SHTP_N41_DEFAULT = RadarConfig(band_name="n41", fc_hz=2.55e9)
