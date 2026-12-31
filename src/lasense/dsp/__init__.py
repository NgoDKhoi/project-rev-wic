"""DSP utilities: Bistatic link budget, range resolution, and upcoming R2 pipeline modules."""

from __future__ import annotations

import math

from lasense.config import RadarConfig

C_LIGHT = 3.0e8
K_BOLTZMANN = 1.380649e-23
T0_KELVIN = 290.0


def bistatic_rmax(
    cfg: RadarConfig,
    *,
    eirp_sky_dbm: float,
    rcs_m2: float,
    snr_req_db: float,
    t_coh_s: float,
    n_nc: int = 1,
    exp_nc: float = 0.75,
    m_urban_db: float | None = None,
) -> float:
    """Compute geometric mean bistatic detection range R_geo = sqrt(R_t * R_r) [m]."""
    lam = C_LIGHT / cfg.fc_hz
    pt_gt_w = 10.0 ** ((eirp_sky_dbm - 30.0) / 10.0)
    gr = 10.0 ** (cfg.gr_dbi / 10.0)
    nf = 10.0 ** (cfg.nf_db / 10.0)
    l_sys = 10.0 ** (cfg.l_sys_db / 10.0)
    margin_db = cfg.m_urban_clutter_db if m_urban_db is None else m_urban_db
    m_urban = 10.0 ** (margin_db / 10.0)
    snr_req = 10.0 ** (snr_req_db / 10.0)

    num = pt_gt_w * gr * (lam**2) * rcs_m2 * (cfg.eta_dl * t_coh_s) * (n_nc**exp_nc)
    den = ((4.0 * math.pi) ** 3) * K_BOLTZMANN * T0_KELVIN * nf * l_sys * m_urban * snr_req
    return (num / den) ** 0.25


def bistatic_range_res(bw_hz: float, beta_deg: float) -> float:
    """Compute bistatic range resolution ΔR_bi = c / (2 * B * cos(β / 2)) [m]."""
    beta_rad = math.radians(beta_deg)
    return C_LIGHT / (2.0 * bw_hz * math.cos(beta_rad / 2.0))


__all__ = ["C_LIGHT", "K_BOLTZMANN", "T0_KELVIN", "bistatic_rmax", "bistatic_range_res"]
