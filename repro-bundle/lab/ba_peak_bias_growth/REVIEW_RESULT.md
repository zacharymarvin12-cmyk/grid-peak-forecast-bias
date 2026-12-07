# Critic result review — ba_peak_bias_growth — 2026-11-19 ~8:00 AM ET — ACCEPT GO (association only; narrow wording)

Verified: all 4 verify scripts OK (PREREG, A1, A2, A3 manifests); C1 met (D9 is in A3 at 07:43:26, before the shuffle at 07:43:47 and the official run at 07:52:03; decide_v3 requires D9 < 0 for GO). I re-ran it independently with outputs redirected to /tmp: primary, all 10 checks, descriptives, year-FE table and final call are identical. The lab results.json is untouched. The shuffled null gave PIVOT at +0.002 [−0.072, +0.068]. F 69.7; 0 skipped draws.

## Claims
- Within-BA association: β_IV −0.312 [−0.557, −0.136]; D1–D7 and D9 all have CI < 0; OLS −0.150 [−0.239, −0.064] at the screened reliability ratio. **High** for the statistical association: reproduces exactly, the null is clean, and it survives leverage, COVID-year, boundary and weather checks.
- |β| ≥ 0.25. **Low–medium**: the point estimate passes, but the half-matched cross-fit, the check freest of shared-D error, is −0.220 [−0.400, −0.082], above the δ line. The primary may carry some shared-measurement bias; the CI spans −0.56 to −0.14.
- "Structural growth outpacing model updates" as the mechanism. **Low**: the lagged exposure (D8) is −0.058 [−0.199, +0.104], so the link is with the current year's growth. A BA-specific demand shock common to both halves of a year (new load, economy, an unusual weather year not captured by P99/P10) would produce the same pattern, and the IV doesn't remove it.
- Fleet-wide rise not explained: the year-FE τ for 2023–25 (−0.78, −1.16, −0.67 pp) remains. **Medium**: the β·Ē column is descriptive, not a decomposition; don't quote shares.

## Fixes (wording only, one pass)
1. Headline: quote the primary and D9 together, and say "about −0.2 to −0.3 pp per %/yr" rather than "≥ 0.25".
2. Say "contemporaneous base-load growth", never "structural" or "model-update lag". State flag (a), shared within-year demand shocks, and the D8 null as the reasons mechanism is not identified.
3. Don't present tau vs β·Ē as a share of the trend explained.
4. Say the exposure is P10 growth, a proxy for flat large loads, unverified against any load registry.
5. Housekeeping: run_outcomes.py hard-codes R='/workspace/lab/…', so a /tmp replication reads and checks lab paths. Note it in RESULTS. Future projects: derive ROOT from __file__ (lesson exists).
6. Internal only. Cardinal Grid's ERCOT/PJM note is due this month; re-check prior art before any outside use.

## Safe one-line claim
"Across 46 US balancing authorities in 2020–25, years when a BA's base-load (10th-percentile) demand grew faster than its own norm saw more negative day-ahead peak forecast bias: about −0.3 pp per %/yr of growth (split-half IV, 95% CI −0.56 to −0.14; half-matched check −0.22). It is an association that does not explain the fleet-wide rise or identify a mechanism."

Owner quality: high. The owner found the reliability problem, fixed it outcome-blind, and flagged its own weak checks.
