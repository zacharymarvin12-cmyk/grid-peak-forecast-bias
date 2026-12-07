import sys, os, unittest, numpy as np
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(H, 'code')); sys.path.insert(0, os.path.join(os.path.dirname(H), 'code'))
from e1_lib import rel_err, trailing_offset, corrected_daily_peak_bias, shift_hours, annual_mean, permute_within_ba, plausible
from decide_e1 import decide_e1, KILL_LINE, GUARDS, WORDING_E1, ACCEPTED_BETA
from panel_lib import fe_iv_avg

G = lambda t: {k: t for k in GUARDS}
GO_T, KILL_T, BOTH_T, MID_T = (-0.30, -0.45, -0.12), (-0.02, -0.10, 0.06), (-0.10, -0.16, -0.04), (-0.15, -0.30, 0.02)

class TestNoLookahead(unittest.TestCase):
    def setUp(self):
        rng = np.random.default_rng(0); self.r = rng.normal(0, .02, (200, 24))
    def test_m_ignores_day_d_and_d_minus_1(self):
        d = 150; base = trailing_offset(self.r)
        r2 = self.r.copy(); r2[d] = 9.0; r2[d - 1] = 9.0; r2[d + 1:] = 9.0
        m2 = trailing_offset(r2)
        np.testing.assert_array_equal(base[d], m2[d])
    def test_m_uses_d_minus_2_and_d_minus_61(self):
        d = 150
        for k in (2, 61):                      # setting day d-k to NaN must change m[d] (it is inside the window)
            r2 = self.r.copy(); r2[d - k] = np.nan
            self.assertFalse(np.allclose(trailing_offset(r2)[d], trailing_offset(self.r)[d]))
    def test_m_excludes_d_minus_62(self):
        d = 150; r2 = self.r.copy(); r2[d - 62] = 9.0; r2[:d - 61] = 9.0
        np.testing.assert_array_equal(trailing_offset(self.r)[d], trailing_offset(r2)[d])
    def test_window_exact_median(self):
        d = 150; np.testing.assert_allclose(trailing_offset(self.r)[d], np.median(self.r[d - 61:d - 1], 0))
    def test_coverage_rule(self):
        r = self.r.copy(); r[150 - 61:150 - 1, 0][:31] = np.nan     # 29 valid left in column 0
        m = trailing_offset(r); self.assertTrue(np.isnan(m[150, 0])); self.assertTrue(np.isfinite(m[150, 1]))
    def test_early_days_nan(self):
        self.assertTrue(np.isnan(trailing_offset(self.r)[:61]).all()); self.assertTrue(np.isfinite(trailing_offset(self.r)[61]).all())

class TestCorrection(unittest.TestCase):
    def test_constant_offset_removed(self):
        n = 120; d = np.tile(np.linspace(100, 200, 24), (n, 1)); df = d * 1.05
        m = trailing_offset(rel_err(df, d)); pk = corrected_daily_peak_bias(df, d, m)
        self.assertTrue(np.isnan(pk[:61]).all()); np.testing.assert_allclose(pk[61:], 0, atol=1e-9)
    def test_rel_err_formula_and_plausibility(self):
        d = np.array([[100., 100, 100, 0]]); df = np.array([[110., 300, 40, 50]])
        r = rel_err(df, d); self.assertAlmostEqual(r[0, 0], 0.10); self.assertTrue(np.isnan(r[0, 1:]).all())
    def test_min_hours(self):
        n = 100; d = np.full((n, 24), 100.); df = d * 1.02; df[:, :4] = np.nan          # 20 valid hours -> kept
        m = trailing_offset(rel_err(df, d)); self.assertTrue(np.isfinite(corrected_daily_peak_bias(df, d, m)[80]))
        df[:, 4] = np.nan                                                                   # 19 valid hours -> NaN
        m = trailing_offset(rel_err(df, d)); self.assertTrue(np.isnan(corrected_daily_peak_bias(df, d, m)[80]))
    def test_shift_hours(self):
        a = np.arange(48.).reshape(2, 24); s = shift_hours(a, 1, 1)
        np.testing.assert_array_equal(s[0], a[0]); self.assertEqual(s[1, 0], 23.); self.assertEqual(s[1, 5], 28.)
        s2 = shift_hours(a, -1, 1); self.assertEqual(s2[1, 0], 25.); self.assertTrue(np.isnan(s2[1, 23]))
    def test_annual_mean_min_days(self):
        yrs = np.array([2020] * 310 + [2021] * 299); v = np.ones(609)
        np.testing.assert_array_equal(np.isnan(annual_mean(v, yrs, [2020, 2021])), [False, True])
    def test_permute_within_ba_same_perm(self):
        rng = np.random.default_rng(1); a = np.arange(12.).reshape(2, 6); b = a * 10
        pa, pb = permute_within_ba([a, b], rng)
        np.testing.assert_array_equal(pb, pa * 10)
        for i in range(2): self.assertEqual(sorted(pa[i]), sorted(a[i]))

class TestDecideE1(unittest.TestCase):
    def test_go(self): self.assertEqual(decide_e1(GO_T, G(GO_T), 46, 50)[:2], ("GO", None))
    def test_kill(self): self.assertEqual(decide_e1(KILL_T, G(KILL_T), 46, 50)[:2], ("KILL", None))
    def test_both(self): self.assertEqual(decide_e1(BOTH_T, G(BOTH_T), 46, 50)[:2], ("GO", "PERSISTS_HALF_REMOVED"))
    def test_inconclusive(self): self.assertEqual(decide_e1(MID_T, G(MID_T), 46, 50)[0], "INCONCLUSIVE")
    def test_kill_line_meaning(self):
        self.assertAlmostEqual(KILL_LINE / ACCEPTED_BETA, 0.545, places=2)
    def test_kill_boundary_exclusive(self):
        self.assertEqual(decide_e1((0.0, KILL_LINE, 0.1), G(KILL_T), 46, 50)[0], "INCONCLUSIVE")
    def test_go_boundary_exclusive(self):
        self.assertEqual(decide_e1((-0.3, -0.5, 0.0), G(GO_T), 46, 50)[0], "INCONCLUSIVE")
    def test_guard_downgrades_go(self):
        g = G(GO_T); g["S4_drop_pjm_caiso"] = (-0.2, -0.4, 0.01)
        self.assertEqual(decide_e1(GO_T, g, 46, 50)[0], "INCONCLUSIVE")
    def test_guard_downgrades_kill(self):
        g = G(KILL_T); g["S1_pjm_df_lag1h"] = (-0.05, -0.2, 0.05)
        self.assertEqual(decide_e1(KILL_T, g, 46, 50)[0], "INCONCLUSIVE")
    def test_both_kill_guard_fails_gives_plain_go(self):
        g = G(BOTH_T); g["S2_caiso_d_plus1h"] = (-0.10, -0.18, -0.02)
        self.assertEqual(decide_e1(BOTH_T, g, 46, 50)[:2], ("GO", None))
    def test_both_go_guard_fails_gives_kill(self):
        g = G(BOTH_T); g["S3_caiso_d_minus1h"] = (-0.05, -0.12, 0.01)
        self.assertEqual(decide_e1(BOTH_T, g, 46, 50)[:2], ("KILL", None))
    def test_guards_never_create(self):
        self.assertEqual(decide_e1(MID_T, G(GO_T), 46, 50)[0], "INCONCLUSIVE")
        self.assertEqual(decide_e1(KILL_T, G(BOTH_T), 46, 50)[:2], ("KILL", None))
    def test_missing_guard_fails(self):
        g = G(GO_T); del g["S2_caiso_d_plus1h"]; self.assertEqual(decide_e1(GO_T, g, 46, 50)[0], "INCONCLUSIVE")
        g = G(GO_T); g["S1_pjm_df_lag1h"] = (float('nan'), -1, -0.1); self.assertEqual(decide_e1(GO_T, g, 46, 50)[0], "INCONCLUSIVE")
    def test_not_evaluable(self):
        self.assertEqual(decide_e1(GO_T, G(GO_T), 29, 50)[0], "NOT_EVALUABLE")
        self.assertEqual(decide_e1(GO_T, G(GO_T), 46, 9.9)[0], "NOT_EVALUABLE")
        self.assertEqual(decide_e1(None, G(GO_T), 46, 50)[0], "NOT_EVALUABLE")
    def test_shuffle_gate(self):
        self.assertEqual(decide_e1(GO_T, G(GO_T), 46, 50, shuffle_call="GO")[0], "NOT_EVALUABLE")
        self.assertEqual(decide_e1(GO_T, G(GO_T), 46, 50, shuffle_call="INCONCLUSIVE")[0], "GO")
    def test_wording_complete_and_safe(self):
        for c in [("GO", None), ("GO", "PERSISTS_HALF_REMOVED"), ("KILL", None), ("INCONCLUSIVE", None), ("NOT_EVALUABLE", None)]:
            self.assertIn(c, WORDING_E1)
        for w in WORDING_E1.values():
            low = w.lower()
            for bad in ("structural", "update lag", "causes", "halves"):
                if bad == "halves": self.assertNotIn("the slope halves.", low)
                else: self.assertNotIn(bad, low)

class TestPipelineMath(unittest.TestCase):
    def test_iv_recovers_on_corrected_scale(self):
        rng = np.random.default_rng(3); N, T = 46, 6
        x = rng.normal(0, 3, (N, T)); e1 = x + rng.normal(0, 1.5, (N, T)); e2 = x + rng.normal(0, 1.5, (N, T))
        y = -0.2 * x + rng.normal(0, 0.05, (N, T)) + rng.normal(0, 1, (N, 1)) + rng.normal(0, 1, (1, T))
        self.assertAlmostEqual(fe_iv_avg(e1, e2, y), -0.2, delta=0.03)

class TestPipelineVariants(unittest.TestCase):
    def test_variants_touch_only_their_ba(self):
        import pandas as pd
        from e1_pipeline import ycorr, elig, DAY0, DAYN
        nd = (DAYN - DAY0).days + 1; rng = np.random.default_rng(5); H = {}
        for b in ('PJM', 'CISO', 'DUK'):
            d = 1000 + 100 * np.sin(np.arange(24) / 24 * 6.28)[None, :] + rng.normal(0, 5, (nd, 24))
            H[b] = (d * (1 + rng.normal(0.01, 0.02, (nd, 24))), d)
        E = elig(); ix = {b: E.index(b) for b in H}
        main = ycorr(H, 'main')
        self.assertTrue(all(np.isfinite(main[ix[b]]).all() for b in H))
        s1 = ycorr(H, 'S1_pjm_df_lag1h'); s2 = ycorr(H, 'S2_caiso_d_plus1h'); s4 = ycorr(H, 'S4_drop_pjm_caiso')
        self.assertFalse(np.allclose(s1[ix['PJM']], main[ix['PJM']])); np.testing.assert_array_equal(s1[ix['CISO']], main[ix['CISO']])
        self.assertFalse(np.allclose(s2[ix['CISO']], main[ix['CISO']])); np.testing.assert_array_equal(s2[ix['DUK']], main[ix['DUK']])
        self.assertTrue(np.isnan(s4[ix['PJM']]).all() and np.isnan(s4[ix['CISO']]).all()); np.testing.assert_array_equal(s4[ix['DUK']], main[ix['DUK']])

class TestRunGate(unittest.TestCase):
    def test_run_e1_gates(self):
        src = open(os.path.join(H, 'code', 'run_e1.py')).read()
        self.assertIn("CRITIC_CLEARED_E1", src); self.assertIn("verify_e1_prereg_hash.py", src)
        self.assertIn("shuffle_call=gate_call", src); self.assertIn("if gate_call == 'GO':", src)
        self.assertIn("assert not os.path.exists(OUTF)", src)
    def test_shuffle_se_never_unshuffled(self):
        src = open(os.path.join(H, 'code', 'e1_shuffle_se.py')).read()
        self.assertNotIn("fe_iv_avg(E1, E2, Y)", src); self.assertIn("permute_within_ba([E1, E2], rng)", src)

if __name__ == '__main__':
    unittest.main()
