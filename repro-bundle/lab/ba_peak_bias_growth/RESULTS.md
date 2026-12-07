# RESULTS — ba_peak_bias_growth (official run, 2026-11-19 07:52 ET) — **INTERNAL ONLY**

> **INTERNAL ONLY. Not for outside use.** Cardinal Grid's ERCOT/PJM step-load note is due this month, so re-check prior art before any outside use, which also needs the user's approval through the Lead Innovator.

**Safe headline (Critic, REVIEW_RESULT.md, verbatim):**
> "Across 46 US balancing authorities in 2020–25, years when a BA's base-load (10th-percentile) demand grew faster than its own norm saw more negative day-ahead peak forecast bias: about −0.3 pp per %/yr of growth (split-half IV, 95% CI −0.56 to −0.14; half-matched check −0.22). It is an association that does not explain the fleet-wide rise or identify a mechanism."

**Confidence:**
- Association: **HIGH**.
- |β| ≥ 0.25: **LOW–MEDIUM**.
- Mechanism: **LOW**.

**Critic's status:** ACCEPTED GO, as an **association only**.
- **Magnitude:** quote the primary and D9 together as **about −0.2 to −0.3 pp per %/yr** of contemporaneous base-load growth. Do not quote it as "≥ 0.25".

**Pre-registered call: GO** (`decide.decide_v3` → "all guards pass"; shuffled-null gate passed: shuffle run = PIVOT; `final_call` = GO).
Critic result review: ACCEPT GO, association only (REVIEW_RESULT.md).
Source: `outputs/results.json` (official) and `outputs/results_shuffle.json` (null).

Hashes were verified by `run_outcomes.py` before each run:
- PREREG dd04f8ed…; A1 1af673fa…; A2 ab223199…; A3 53160f21…
- MANIFEST_amendment3 12954fa2…: 38 files incl. 21 data files, 0 mismatches.

File times (ET): Amendment 3 hashed 07:43:26 → shuffle run 07:43:47 → official run 07:52:03.

## Allowed wording (frozen; use only this)
> **BA-specific** acceleration of **contemporaneous** base-load growth is associated with more negative day-ahead peak bias. The **observed within-BA** slope is **about −0.2 to −0.3 pp per %/yr** of 2-year base-load growth (split-half IV −0.31 [−0.56, −0.14]; half-matched D9 −0.22 [−0.40, −0.08]). The IV corrects exposure noise that is independent between Jan–Jun and Jul–Dec; **noise common to both halves is not corrected**. Year FE absorb the fleet-wide trend: this **does not explain the fleet-wide rise** in peak under-forecasting (Cardinal Grid Note 1), and it does not test the BA-specific part of the asymmetric-loss alternative.

**Don't say:**
- "structural growth", "model-update lag", or any other mechanism
- "≥ 0.25"
- shares of the fleet trend explained
- "growth causes / drives the rising under-forecasts"
- "data centers cause forecast misses"
- "true slope = −0.31"
- anything fleet-wide

If a different call is ever reported, KILL wording would be observed-scale only (`decide.WORDING_V2`).

## Primary
- **Panel:** 46 BAs × 2020–2025, balanced, none dropped.
- **First stage:** minimum BA-cluster F 69.7 (gate ≥ 10).
- **Estimand:** β_IV = average of the two split-half IVs (Y on E^H2 instrumented by E^H1, and the reverse), with BA+year FE. Y is the annual mean daily-peak bias in pp; E is 2-year rolling P10 growth in %/yr.

| Quantity | Estimate | 95% CI (BA-cluster bootstrap, B = 5000) | Skipped draws |
|---|---|---|---|
| **β_IV (primary)** | **−0.312** | **[−0.557, −0.136]** | 0 |

- **Scale:** the within-BA SD of E is 2.43 %/yr. One within-SD of growth acceleration goes with about −0.76 pp of peak bias (point estimate).
- **Example:** ERCO's E rose from 1.6–1.8 %/yr (2020–21) to 4.7–6.4 %/yr (2022–25).

## Decisive checks (downgrade-only)

| Check | Role | Estimate | 95% CI | Skipped | Status |
|---|---|---|---|---|---|
| D1 drop top-3 leverage (WALC, AECI, SC) | GO: CI_hi < 0 | −0.432 | [−0.688, −0.190] | 0 | PASS |
| D2 drop 2020–21 | GO: CI_hi < 0 | −0.390 | [−0.776, −0.135] | 0 | PASS |
| D3 weather covariate ln(P99/P10) | GO: CI_hi < 0 | −0.348 | [−0.575, −0.167] | 0 | PASS |
| D4 trough (daily-min bias) | GO: est < 0 | −0.406 | [−0.752, −0.148] | 0 | PASS |
| D5 single-year split-half IV | GO: CI_hi < 0 | −0.326 | [−0.706, −0.140] | 0 | PASS |
| D6 drop boundary-flagged (DOPD, SC, WALC) | GO: CI_hi < 0 | −0.281 | [−0.520, −0.096] | 0 | PASS |
| D7a IV E^H2 by E^H1 | GO: CI_hi < 0 | −0.321 | [−0.582, −0.121] | 0 | PASS |
| D7b IV E^H1 by E^H2 | GO: CI_hi < 0 | −0.302 | [−0.565, −0.126] | 0 | PASS |
| **D8 lagged exposure** | GO: est < 0 | **−0.058** | **[−0.199, +0.104]** | **0** | PASS (point only; **CI includes 0**) |
| **D9 half-matched cross-fit IV** (n = 44 BAs) | GO: est < 0 | **−0.220** | **[−0.400, −0.082]** | 0 | PASS |

All 10 checks were evaluated and logged.
- D9 (Critic C1) stays clearly negative when the instrument shares no half-year D measurement with the outcome half. The shared-half-D artifact therefore does not explain the sign. The point estimate is smaller (−0.22 vs −0.31), so part of the magnitude may still be shared-measurement.
- D8 is near null: last year's growth barely predicts this year's bias, so the link is with **current-year (contemporaneous)** growth.
  - A BA-specific within-year demand shock common to both half-years would produce the same pattern, and the IV does not remove it. Examples: new load, local economy, or an unusual weather year not captured by P99/P10.
  - This shock and the D8 null are why no mechanism is identified.

## Descriptive secondaries (not in the decision)

| Quantity | Estimate | 95% CI |
|---|---|---|
| OLS, single-year full-year P10 growth (v0 primary) | −0.150 | [−0.239, −0.064] |
| OLS, 2-year rolling growth (average of halves) | −0.237 | [−0.404, −0.103] |
| OLS, single-year with 2026H1 added (45 BAs) | −0.128 | [−0.217, −0.034] |

- **Consistency check (not a test):**
  - OLS/IV ratios are 0.48 (single-year) and 0.76 (rolling).
  - The outcome-blind split-half reliabilities were 0.454 and 0.764.
  - That is the attenuation pattern the EIV model predicted. Under the v0 OLS primary the official estimate (−0.150, CI lower end −0.239) would have been read as PIVOT/KILL-adjacent; the IV correction mattered.

## Year-FE trend vs β·X̄ (N1; descriptive, pp, relative to 2020)

| Year | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|
| Year FE τ_t (fleet-wide, net of growth) | 0 | −0.42 | −0.01 | −0.78 | −1.16 | −0.67 |
| β_IV·(Ē_t − Ē_2020) (growth-implied) | 0 | −0.56 | −1.08 | −0.41 | −0.32 | −0.66 |

- The two rows are shown side by side, descriptively only. **They are not a decomposition, and no share of the fleet trend "explained" may be computed or quoted from them.**
- The year effects τ for 2023–25 (−0.78, −1.16, −0.67 pp) remain after the BA-specific term. The fleet-wide rise is not explained (confidence MEDIUM).

## Shuffled-null timing run (N2)
- Exposures were permuted across BAs within each year (seed 20261119).
- β̂ = +0.002 [−0.072, +0.068]. Call PIVOT (a KILL downgraded by D8's CI_lo −0.168). Not GO, so the gate passed.
- All 10 checks under the shuffle had CIs covering 0 (D8 −0.079 [−0.168, +0.000]).

## Confidence
- **A BA-specific, within-BA negative association between contemporaneous 2-year base-load growth and day-ahead peak bias exists (sign):** HIGH (Critic; reproduced independently). The primary CI excludes 0; all 10 checks (D1–D9, with D7a/b) pass; D9 is clean of shared-half-D error; the shuffle is null.
- **|β| ≥ 0.25 pp per %/yr:** LOW–MEDIUM. Quote about −0.2 to −0.3. The point estimate is −0.31, but the CI's upper end (−0.136) is below δ in magnitude, D9 is −0.22, and noise common to both halves is not corrected.
- **Mechanism:** LOW, so no mechanism is claimed. D8 is near null (current-year link only). Not ruled out:
  - shared within-year demand shocks common to both halves;
  - the BA-specific part of asymmetric loss;
  - annual common-to-both-halves errors, such as boundary changes beyond D6.
- **Fleet-wide rise:** not explained by, and not testable with, this design. Year FE absorb it, and τ for 2023–25 remains (MEDIUM).

## Caveats on the exposure and on replication
- **P10 is an unverified proxy for base load.** The exposure is growth in each BA's 10th-percentile hourly demand, used as a proxy for flat large loads. It has **not been verified against any load registry** (data-center, crypto or industrial interconnection lists), and it can also move with BTM solar, boundary changes and weather.
- **The hard-coded path blocks clean replication.** `code/run_outcomes.py` (and the other scripts) hard-code `R = '/workspace/lab/ba_peak_bias_growth/'`, so a replication from a copy (e.g. /tmp) reads and verifies the lab paths. Making it relative is a one-line change (`R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'`). **It was not applied**, because the scripts are hash-frozen in MANIFEST_amendment3 and the brief forbids touching frozen files. Recorded in `MANIFEST_NOTES.md`. Tests re-verified: 54/54 pass; verify_amendment3 reports 0 mismatches.

## Cost
- Shuffle run: 13.10 CPU-s / 13.11 s wall (`results_shuffle.json` cpu_s / wall_s). The outer wrapper, which also runs the hash-verify subprocesses, measured 13.39 CPU-s / 14.48 s (`run_shuffle.log`).
- Official run: 15.47 CPU-s / 15.60 s wall (`results.json` cpu_s / wall_s). The outer wrapper measured 17.12 CPU-s / 33.84 s (`run_official.log`).
- Peak RSS 468 MB; nice 19; 1 core; cpu.lock not used; $0.
- Project total about 0.076 CPU-h (screen, EIV screen, OC and runs) and about 0.013 wall-h for the two runs.

## Files
- README.md (PREREG + A1–A3)
- SCREEN.md
- REVIEW_PLAN.md
- outputs/results.json, outputs/results_shuffle.json
- outputs/run_official.log, outputs/run_shuffle.log
- code/run_outcomes.py, code/decide.py, code/panel_lib.py
- tests/test_decide.py (54 tests)
