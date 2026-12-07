import sys, unittest, numpy as np
sys.path.insert(0, '/workspace/lab/ba_peak_bias_growth/code')
from decide import decide, CI_CHECKS, SIGN_CHECKS, DELTA, KILL_GUARD
from panel_lib import fe_slope, cluster_boot_ci, twoway_demean

def allchecks(t):
    return {k: t for k in CI_CHECKS + SIGN_CHECKS}

GO_T = (-0.40, -0.50, -0.30); KILL_T = (-0.02, -0.06, 0.02)

class TestDecide(unittest.TestCase):
    def test_go(self): self.assertEqual(decide(GO_T, allchecks(GO_T), 46)[0], "GO")
    def test_kill(self): self.assertEqual(decide(KILL_T, allchecks(KILL_T), 46)[0], "KILL")
    def test_pivot_middle(self): self.assertEqual(decide((-0.15, -0.20, -0.10), {}, 46)[0], "PIVOT")
    def test_go_needs_point_below_delta(self):
        self.assertEqual(decide((-0.20, -0.24, -0.16), allchecks(GO_T), 46)[0], "PIVOT")
    def test_go_boundary_inclusive(self):
        self.assertEqual(decide((-DELTA, -0.3, -0.2), allchecks(GO_T), 46)[0], "GO")
    def test_kill_boundary_exclusive(self):
        self.assertEqual(decide((0.0, -KILL_GUARD, 0.1), allchecks(KILL_T), 46)[0], "PIVOT")
    def test_not_evaluable_small_n(self): self.assertEqual(decide(GO_T, allchecks(GO_T), 29)[0], "NOT_EVALUABLE")
    def test_not_evaluable_nan(self): self.assertEqual(decide((float('nan'), -1, 0), {}, 46)[0], "NOT_EVALUABLE")
    def test_each_ci_guard_downgrades_go(self):
        for k in CI_CHECKS:
            c = allchecks(GO_T); c[k] = (-0.3, -0.6, 0.01)
            self.assertEqual(decide(GO_T, c, 46)[0], "PIVOT", k)
    def test_each_sign_guard_downgrades_go(self):
        for k in SIGN_CHECKS:
            c = allchecks(GO_T); c[k] = (0.01, -0.1, 0.1)
            self.assertEqual(decide(GO_T, c, 46)[0], "PIVOT", k)
    def test_each_ci_guard_downgrades_kill(self):
        for k in CI_CHECKS + ("D8_lagged_exposure",):
            c = allchecks(KILL_T); c[k] = (-0.05, -0.2, 0.1)
            self.assertEqual(decide(KILL_T, c, 46)[0], "PIVOT", k)
    def test_trough_does_not_block_kill(self):
        c = allchecks(KILL_T); c["D4_trough_mechanism"] = (0.3, 0.1, 0.5)
        self.assertEqual(decide(KILL_T, c, 46)[0], "KILL")
    def test_missing_guard_downgrades(self):
        c = allchecks(GO_T); del c["D6_drop_boundary_flagged"]
        self.assertEqual(decide(GO_T, c, 46)[0], "PIVOT")
    def test_guards_never_create_go_or_kill(self):
        mid = (-0.15, -0.20, -0.10)
        for t in (GO_T, KILL_T):
            self.assertEqual(decide(mid, allchecks(t), 46)[0], "PIVOT")

class TestEstimation(unittest.TestCase):
    def test_fe_slope_recovers(self):
        r = np.random.default_rng(1); x = r.normal(0, 3, (46, 6)) + r.normal(0, 5, (46, 1))
        y = -0.5 * x + r.normal(0, 0.01, (46, 6)) + r.normal(0, 2, (46, 1)) + np.arange(6)
        self.assertAlmostEqual(fe_slope(x, y), -0.5, places=2)
    def test_fe_absorbs_unit_and_time(self):
        a = np.add.outer(np.arange(5.), np.arange(4.)); self.assertTrue(np.allclose(twoway_demean(a), 0))
    def test_covariate_partial(self):
        r = np.random.default_rng(2); z = r.normal(0, 1, (46, 6)); x = z + r.normal(0, 1, (46, 6))
        y = 2 * z + r.normal(0, 0.01, (46, 6))   # y depends on z only
        self.assertLess(abs(fe_slope(x, y, z)), 0.02); self.assertGreater(fe_slope(x, y), 0.5)

class TestEndToEnd(unittest.TestCase):
    """Full run path (estimate -> bootstrap -> every guard -> decide) on synthetic panels:
    the best outcome must reach GO and a null must reach KILL (LESSONS 2026-11-18 rule)."""
    def _run(self, beta, seed):
        r = np.random.default_rng(seed); N, T = 46, 6
        x = r.normal(1, 3.5, (N, T)); e = r.normal(0, 0.8, (N, T)); y = beta * x + e + r.normal(0, 2, (N, 1))
        prim = cluster_boot_ci(x, y, B=400, seed=seed)[:3]
        xs = (x + np.roll(x, 1, axis=1)) / 2; z = r.normal(0, 1, (N, T))
        checks = {"D1_drop_top3_leverage": cluster_boot_ci(x[3:], y[3:], B=400)[:3],
                  "D2_drop_2020_2021": cluster_boot_ci(x[:, 2:], y[:, 2:], B=400)[:3],
                  "D3_weather_covariate": cluster_boot_ci(x, y, z, B=400)[:3],
                  "D4_trough_mechanism": cluster_boot_ci(x, beta * x + e, B=400)[:3],
                  "D5_smoothed_exposure": cluster_boot_ci(xs, y, B=400)[:3],
                  "D6_drop_boundary_flagged": cluster_boot_ci(x[:-3], y[:-3], B=400)[:3],
                  "D7_add_2026H1": cluster_boot_ci(np.c_[x, x[:, -1:]], np.c_[y, y[:, -1:]], B=400)[:3],
                  "D8_lagged_exposure": cluster_boot_ci(x, y, B=400)[:3]}
        return decide(prim, checks, N)
    def test_e2e_strong_effect_go(self): self.assertEqual(self._run(-0.5, 11)[0], "GO")
    def test_e2e_null_kill(self): self.assertEqual(self._run(0.0, 12)[0], "KILL")

# ---- Amendment 1 tests ----
from decide import final_call, WORDING
from panel_lib import year_effects

class TestAmendment1(unittest.TestCase):
    def test_D5_in_kill_path_blocks_kill(self):
        c = allchecks(KILL_T); c["D5_smoothed_exposure"] = (-0.10, -0.20, 0.00)   # lo <= -0.125
        call, why = decide(KILL_T, c, 46)
        self.assertEqual(call, "PIVOT"); self.assertTrue(any("D5_smoothed_exposure" in w for w in why))
    def test_D5_passing_allows_kill(self):
        c = allchecks(KILL_T); c["D5_smoothed_exposure"] = (-0.05, -0.10, 0.00)   # lo > -0.125
        self.assertEqual(decide(KILL_T, c, 46)[0], "KILL")
    def test_D5_missing_blocks_kill(self):
        c = allchecks(KILL_T); del c["D5_smoothed_exposure"]
        self.assertEqual(decide(KILL_T, c, 46)[0], "PIVOT")
    def test_shuffle_go_makes_not_evaluable(self):
        for off in ("GO", "KILL", "PIVOT"):
            self.assertEqual(final_call(off, "GO"), "NOT_EVALUABLE")
    def test_shuffle_missing_makes_not_evaluable(self):
        self.assertEqual(final_call("GO", None), "NOT_EVALUABLE")
    def test_shuffle_non_go_keeps_call(self):
        for s in ("KILL", "PIVOT", "NOT_EVALUABLE"):
            self.assertEqual(final_call("KILL", s), "KILL"); self.assertEqual(final_call("GO", s), "GO")
    def test_run_gate_uses_final_call(self):
        import pathlib; src = pathlib.Path('/workspace/lab/ba_peak_bias_growth/code/run_outcomes.py').read_text()
        self.assertIn("final_call(call, shuffle_call)", src); self.assertIn("results_shuffle.json'), 'Amendment 1 N2", src)
    def test_wording_observed_scale(self):
        self.assertIn("makes no claim about the true slope", WORDING["KILL"])
        self.assertIn("BA-specific", WORDING["GO"]); self.assertIn("does not explain the fleet-wide", WORDING["GO"])
    def test_year_effects_recovers_trend(self):
        r = np.random.default_rng(3); N, T = 46, 6
        x = r.normal(1, 3, (N, T)); trend = -0.3 * np.arange(T)
        y = -0.2 * x + trend + r.normal(0, 2, (N, 1)) + r.normal(0, 0.001, (N, T))
        b, tau, bx = year_effects(x, y)
        self.assertAlmostEqual(b, -0.2, places=2); self.assertTrue(np.allclose(tau, trend - trend[0], atol=0.01))
        self.assertAlmostEqual(bx[0], 0.0)

# ---- Amendment 2 tests (split-half-IV primary) ----
from decide import decide_v2, CI_CHECKS_V2, SIGN_CHECKS_V2, WORDING_V2, MIN_F
from panel_lib import fe_iv, fe_iv_avg, first_stage_F, min_cluster_F, cluster_boot

def all2(t): return {k: t for k in CI_CHECKS_V2 + SIGN_CHECKS_V2}

def eiv_panel(beta, seed, N=46, T=6, noise=1.0):
    r = np.random.default_rng(seed)
    S = r.normal(0, 2.5, (N, T)) + r.normal(0, 3, (N, 1))
    e1, e2 = S + r.normal(0, 2.5 * noise, (N, T)), S + r.normal(0, 2.5 * noise, (N, T))
    y = beta * S + r.normal(0, 0.8, (N, T)) + r.normal(0, 2, (N, 1)) + 0.1 * np.arange(T)
    return e1, e2, y

class TestAmendment2(unittest.TestCase):
    def test_v2_go(self): self.assertEqual(decide_v2(GO_T, all2(GO_T), 46, 69.7)[0], "GO")
    def test_v2_kill(self): self.assertEqual(decide_v2(KILL_T, all2(KILL_T), 46, 69.7)[0], "KILL")
    def test_v2_weak_first_stage_not_evaluable(self):
        self.assertEqual(decide_v2(GO_T, all2(GO_T), 46, MIN_F - 0.01)[0], "NOT_EVALUABLE")
        self.assertEqual(decide_v2(GO_T, all2(GO_T), 46, float('nan'))[0], "NOT_EVALUABLE")
        self.assertEqual(decide_v2(GO_T, all2(GO_T), 46, None)[0], "NOT_EVALUABLE")
    def test_v2_F_boundary_inclusive(self): self.assertEqual(decide_v2(GO_T, all2(GO_T), 46, MIN_F)[0], "GO")
    def test_v2_small_n(self): self.assertEqual(decide_v2(GO_T, all2(GO_T), 29, 69.7)[0], "NOT_EVALUABLE")
    def test_v2_each_guard_downgrades_go(self):
        for k in CI_CHECKS_V2:
            c = all2(GO_T); c[k] = (-0.3, -0.6, 0.01); self.assertEqual(decide_v2(GO_T, c, 46, 69.7)[0], "PIVOT", k)
        for k in SIGN_CHECKS_V2:
            c = all2(GO_T); c[k] = (0.01, -0.1, 0.1); self.assertEqual(decide_v2(GO_T, c, 46, 69.7)[0], "PIVOT", k)
    def test_v2_each_guard_downgrades_kill(self):
        for k in CI_CHECKS_V2 + ("D8_lagged_exposure",):
            c = all2(KILL_T); c[k] = (-0.05, -0.2, 0.1); self.assertEqual(decide_v2(KILL_T, c, 46, 69.7)[0], "PIVOT", k)
    def test_v2_D5_single_year_iv_in_kill_path(self):
        c = all2(KILL_T); c["D5_single_year_iv"] = (-0.1, -0.13, 0.0)
        self.assertEqual(decide_v2(KILL_T, c, 46, 69.7)[0], "PIVOT")
    def test_v2_trough_not_in_kill_path(self):
        c = all2(KILL_T); c["D4_trough_mechanism"] = (0.3, 0.1, 0.5)
        self.assertEqual(decide_v2(KILL_T, c, 46, 69.7)[0], "KILL")
    def test_v2_guards_never_create(self):
        mid = (-0.15, -0.2, -0.1)
        for t in (GO_T, KILL_T): self.assertEqual(decide_v2(mid, all2(t), 46, 69.7)[0], "PIVOT")
    def test_iv_corrects_attenuation(self):
        e1, e2, y = eiv_panel(-0.25, 21, N=400)
        self.assertAlmostEqual(fe_iv_avg(e1, e2, y), -0.25, delta=0.03)
        self.assertGreater(fe_slope((e1 + e2) / 2, y), -0.20)       # OLS on noisy exposure is attenuated
    def test_iv_with_exogenous_covariate(self):
        r = np.random.default_rng(5); e1, e2, y = eiv_panel(-0.25, 22, N=400); z = r.normal(0, 1, e1.shape)
        self.assertAlmostEqual(fe_iv_avg(e1, e2, y + 3 * z, z), -0.25, delta=0.04)
    def test_first_stage_F(self):
        e1, e2, _ = eiv_panel(0, 23); self.assertGreater(min_cluster_F(e1, e2), 10)
        r = np.random.default_rng(6); a, b = r.normal(0, 1, (46, 6)), r.normal(0, 1, (46, 6))
        self.assertLess(first_stage_F(a, b)[0], 10)
    def test_cluster_boot_skips_nonfinite(self):
        e1, e2, y = eiv_panel(0, 24); calls = {'n': 0}
        def fn(a, b, c):
            calls['n'] += 1; return float('nan') if calls['n'] % 10 == 0 else fe_iv_avg(a, b, c)
        est, lo, hi, sk = cluster_boot(fn, [e1, e2, y], B=100, seed=1)
        self.assertGreater(sk, 0); self.assertTrue(lo < hi)
    def _e2e(self, beta, seed):
        e1, e2, y = eiv_panel(beta, seed); r = np.random.default_rng(seed + 100)
        bt = lambda fn, arrs: cluster_boot(fn, arrs, B=300, seed=seed)[:3]
        ivp = lambda a, b, c: fe_iv_avg(a, b, c); z = r.normal(0, 1, y.shape)
        prim = bt(ivp, [e1, e2, y])
        ch = {"D1_drop_top3_leverage": bt(ivp, [e1[3:], e2[3:], y[3:]]), "D2_drop_2020_2021": bt(ivp, [e1[:, 2:], e2[:, 2:], y[:, 2:]]),
              "D3_weather_covariate": bt(lambda a, b, c, d: fe_iv_avg(a, b, c, d), [e1, e2, y, z]),
              "D4_trough_mechanism": bt(ivp, [e1, e2, y]), "D5_single_year_iv": bt(ivp, [e1, e2, y]),
              "D6_drop_boundary_flagged": bt(ivp, [e1[:-3], e2[:-3], y[:-3]]),
              "D7a_iv_h2_by_h1": bt(lambda a, b, c: fe_iv(a, b, c), [e1, e2, y]),
              "D7b_iv_h1_by_h2": bt(lambda a, b, c: fe_iv(b, a, c), [e1, e2, y]),
              "D8_lagged_exposure": bt(ivp, [e1, e2, y])}
        return decide_v2(prim, ch, 46, min_cluster_F(e1, e2))[0]
    def test_e2e_v2_true_effect_go_under_eiv(self): self.assertEqual(self._e2e(-0.5, 31), "GO")
    def test_e2e_v2_null_kill(self): self.assertEqual(self._e2e(0.0, 32), "KILL")
    def test_e2e_v2_true_quarter_never_kill(self):
        for s in (41, 42, 43): self.assertNotEqual(self._e2e(-0.25, s), "KILL")
    def test_v2_wording(self):
        self.assertIn("split-half-IV", WORDING_V2["KILL"]); self.assertIn("noise common to both halves", WORDING_V2["KILL"])
        self.assertIn("BA-specific", WORDING_V2["GO"]); self.assertIn("first-stage F < 10", WORDING_V2["NOT_EVALUABLE"])
    def test_run_gate_v2(self):
        import pathlib; src = pathlib.Path('/workspace/lab/ba_peak_bias_growth/code/run_outcomes.py').read_text()
        # Amendment 3: the run path now calls decide_v3 (= decide_v2 + D9 GO-only check)
        for s in ("decide_v3(", "final_call(call, shuffle_call)", "verify_amendment2_hash.py", "min_cluster_F(E1, E2)",
                  "results_shuffle.json'), 'Amendment 1 N2"):
            self.assertIn(s, src)

# ---- Amendment 3 tests (D9 half-matched cross-fit IV) ----
from decide import decide_v3
from panel_lib import fe_iv_crossfit

class TestAmendment3(unittest.TestCase):
    def _c(self, t, d9):
        c = all2(t); c["D9_crossfit_iv"] = d9; return c
    def test_v3_go_needs_d9_negative(self):
        self.assertEqual(decide_v3(GO_T, self._c(GO_T, (-0.2, -0.4, 0.1)), 46, 69.7)[0], "GO")
        self.assertEqual(decide_v3(GO_T, self._c(GO_T, (0.01, -0.3, 0.3)), 46, 69.7)[0], "PIVOT")
    def test_v3_missing_d9_blocks_go(self):
        self.assertEqual(decide_v3(GO_T, all2(GO_T), 46, 69.7)[0], "PIVOT")
    def test_v3_d9_not_in_kill_path(self):
        self.assertEqual(decide_v3(KILL_T, self._c(KILL_T, (0.5, 0.2, 0.9)), 46, 69.7)[0], "KILL")
        self.assertEqual(decide_v3(KILL_T, all2(KILL_T), 46, 69.7)[0], "KILL")
    def test_v3_d9_never_creates(self):
        mid = (-0.15, -0.2, -0.1)
        self.assertEqual(decide_v3(mid, self._c(mid, GO_T), 46, 69.7)[0], "PIVOT")
        self.assertEqual(decide_v3(GO_T, self._c(GO_T, GO_T), 46, 5.0)[0], "NOT_EVALUABLE")
    def test_crossfit_recovers_beta(self):
        e1, e2, y = eiv_panel(-0.25, 51, N=400)
        r = np.random.default_rng(52); y1 = y + r.normal(0, 0.5, y.shape); y2 = y + r.normal(0, 0.5, y.shape)
        self.assertAlmostEqual(fe_iv_crossfit(e1, e2, y1, y2), -0.25, delta=0.04)
    def test_crossfit_immune_to_shared_half_error(self):
        """Half-specific D error u_h raises E^h and lowers Y^h: the primary IV is pulled negative, D9 is not."""
        r = np.random.default_rng(53); N, T = 400, 6
        S = r.normal(0, 2.5, (N, T)); u1, u2 = r.normal(0, 2, (N, T)), r.normal(0, 2, (N, T))
        e1, e2 = S + r.normal(0, 1, (N, T)) + u1, S + r.normal(0, 1, (N, T)) + u2
        y1 = -0.3 * u1 + r.normal(0, 0.5, (N, T)); y2 = -0.3 * u2 + r.normal(0, 0.5, (N, T)); y = (y1 + y2) / 2
        self.assertLess(fe_iv_avg(e1, e2, y), -0.05)                       # artifact under the primary (true beta = 0)
        self.assertAlmostEqual(fe_iv_crossfit(e1, e2, y1, y2), 0.0, delta=0.03)
    def test_run_gate_v3(self):
        import pathlib; src = pathlib.Path('/workspace/lab/ba_peak_bias_growth/code/run_outcomes.py').read_text()
        for s in ("decide_v3(", "verify_amendment3_hash.py", "fe_iv_crossfit(", "D9_crossfit_iv"): self.assertIn(s, src)

if __name__ == "__main__":
    unittest.main(verbosity=1)
