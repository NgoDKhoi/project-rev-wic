"""Unit tests verifying LASense 5th physics benchmarks match round1/LASense_r1_sim.py."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from lasense import SHTP_N41_DEFAULT, SHTP_N78_DEFAULT, bistatic_range_res, bistatic_rmax


class TestLinkBudget(unittest.TestCase):
    def test_n78_stage1_and_stage2(self) -> None:
        cfg = SHTP_N78_DEFAULT
        self.assertEqual(round(bistatic_rmax(cfg, eirp_sky_dbm=50, rcs_m2=0.01, snr_req_db=13, t_coh_s=0.02)), 496)
        self.assertEqual(round(bistatic_rmax(cfg, eirp_sky_dbm=50, rcs_m2=0.01, snr_req_db=13, t_coh_s=0.02, n_nc=10)), 764)
        self.assertEqual(round(bistatic_rmax(cfg, eirp_sky_dbm=50, rcs_m2=0.01, snr_req_db=13, t_coh_s=0.20)), 882)
        self.assertEqual(round(bistatic_rmax(cfg, eirp_sky_dbm=50, rcs_m2=3e-4, snr_req_db=10, t_coh_s=0.20)), 436)
        self.assertEqual(round(bistatic_rmax(cfg, eirp_sky_dbm=65, rcs_m2=0.01, snr_req_db=13, t_coh_s=0.20)), 2092)
        self.assertEqual(round(bistatic_rmax(cfg, eirp_sky_dbm=65, rcs_m2=3e-4, snr_req_db=10, t_coh_s=0.20)), 1035)

    def test_n41_stage1_and_stage2(self) -> None:
        cfg = SHTP_N41_DEFAULT
        self.assertEqual(round(bistatic_rmax(cfg, eirp_sky_dbm=50, rcs_m2=0.01, snr_req_db=13, t_coh_s=0.02)), 602)
        self.assertEqual(round(bistatic_rmax(cfg, eirp_sky_dbm=50, rcs_m2=0.01, snr_req_db=13, t_coh_s=0.02, n_nc=10)), 926)
        self.assertEqual(round(bistatic_rmax(cfg, eirp_sky_dbm=50, rcs_m2=0.01, snr_req_db=13, t_coh_s=0.20)), 1070)
        self.assertEqual(round(bistatic_rmax(cfg, eirp_sky_dbm=50, rcs_m2=3e-4, snr_req_db=10, t_coh_s=0.20)), 529)
        self.assertEqual(round(bistatic_rmax(cfg, eirp_sky_dbm=65, rcs_m2=0.01, snr_req_db=13, t_coh_s=0.20)), 2537)
        self.assertEqual(round(bistatic_rmax(cfg, eirp_sky_dbm=65, rcs_m2=3e-4, snr_req_db=10, t_coh_s=0.20)), 1255)

    def test_bistatic_range_resolution(self) -> None:
        self.assertAlmostEqual(bistatic_range_res(100e6, 0.0), 1.50, places=2)
        self.assertAlmostEqual(bistatic_range_res(100e6, 60.0), 1.73, places=2)
        self.assertAlmostEqual(bistatic_range_res(100e6, 120.0), 3.00, places=2)
        self.assertAlmostEqual(bistatic_range_res(100e6, 170.0), 17.21, places=2)


if __name__ == "__main__":
    unittest.main()
