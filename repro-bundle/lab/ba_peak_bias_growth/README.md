# ba_peak_bias_growth — does structural load growth drive BA day-ahead peak under-forecasting?

Owner: Energy Systems. Status: **official call GO** (final GO; shuffle PIVOT), Critic-cleared; addendum E1 **KILL**. Paper bundle complete at `paper/bundle/`. Number check: JSON-checked 43 / logged 15 / JSON-only 4 / MISMATCH 0.
Screen: `SCREEN.md` (§7 panel rescope = PASS). Python: `/usr/bin/python3`; `/workspace/venv` is missing on the box.

<!-- PREREG START -->
## PREREG (frozen 2026-11-19 07:26 EST)

### 1. Question and gap
Cardinal Grid Note 1 (Zenodo 10.5281/zenodo.22883589, v1.3, 2026-09-21) finds that the BA day-ahead forecast under-predicts the daily peak more and more often. It names the open mechanism: "structural load growth outpacing model updates" vs "asymmetric loss functions". We test the first against the second, using common drift as the baseline.

### 2. Data (public, sha256 in outputs/sha256_data.txt)
EIA-930 BALANCE six-month files, 2016–2026H1, from https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/.
- Columns used: BA, Data Date (local), Demand Forecast (DF), Demand (D, as reported).
- Pre-period files (2016–2018) were used only for noise calibration. 2018 also supplies P10 for the lag and smoothed exposures.

### 3. Units and panel
- **BAs:** the 46 BAs in `outputs/panel_elig.json` (sha256 below). Each has ≥80% of hours with plausible D and DF (D>0, DF>0, 0.5·D<DF<2·D) in every calendar year 2019–2025. This was frozen from counts only.
- **Years:** t = 2020..2025 (T = 6).
- **Balance:** a BA-year needs ≥300 days with ≥20 valid hours. A BA failing any year is dropped from the whole panel and the drop is reported.

### 4. Metric, exposure, estimand
- **Outcome:** Y_bt = annual mean of the daily peak-magnitude bias, 100·(max_h DF − max_h D)/max_h D, in pp. Negative means under-forecast. Comparing daily maximum with daily maximum makes the metric immune to the documented PJM and CAISO 1-hour label shifts.
- **Exposure:** X_bt = 100·ln(P10_bt/P10_b,t−1), where P10 is the 10th percentile of hourly D in year t. Units: %/yr base-load growth (ASSUMPTION: a proxy for flat large loads).
- **Primary estimand:** β = the within-BA slope of Y on X with BA and year fixed effects (balanced two-way within transform), unweighted. Units: pp of peak bias per %/yr.
  - It is identified from changes in a BA's growth rate over time. A BA's constant growth level is absorbed by its fixed effect.
- **Uncertainty:** a BA-cluster pairs bootstrap with B = 5000 and seed 20261119. Fixed effects are re-estimated in every draw, and resampled duplicate BAs are treated as distinct clusters. The CI is the 2.5/97.5 percentiles. Draws with zero within-variance of X are skipped and counted.
- **Baseline (strongest cheap):** common drift, β = 0. Year fixed effects absorb every fleet-wide change, including the "asymmetric loss / industry practice" alternative, so β measures only the part tied to each BA's own growth.

### 5. Hypothesis
H1: β ≤ −0.25. A BA whose base-load growth speeds up by 1 %/yr acquires at least 0.25 pp more negative peak bias. That equals a level-adaptation lag of about 3 months or more.

### 6. Decision rule (code/decide.py, pure, unit-tested; δ = 0.25, KILL guard = δ/2 = 0.125)
- **GO:** primary CI_hi < 0 AND β̂ ≤ −0.25, AND every guard passes.
- **KILL:** primary CI_lo > −0.125, AND every KILL guard passes. Then growth-linked peak bias is below 0.125 pp per %/yr on the observed scale.
  - The guard sits at δ/2 because year-to-year P10 growth carries weather noise. That attenuates β by λ. The outcome-blind estimate is λ ≈ 0.72 (ASSUMPTION; it comes from the within-X AR(1) of −0.14 under an MA(1) weather-noise model). A guard at δ/2 keeps KILL valid down to λ = 0.5.
- **PIVOT:** anything else.
- **NOT_EVALUABLE:** fewer than 30 BAs, or a missing primary.
- **Disclosure:** GO is conservative under attenuation. A true −0.25 may read as about −0.18 and then gives PIVOT, not GO.

### 7. Decisive downgrade-only checks (all evaluated and logged; any failure turns GO or KILL into PIVOT; a missing check counts as failed)
- **D1:** drop the top-3 leverage BAs (WALC, DOPD, AECI; outcome-blind, from within-X²).
- **D2:** drop 2020–2021 (COVID, Uri).
- **D3:** add the weather/peakiness covariate ln(P99_bt/P10_bt), partialled out by FWL.
- **D4:** trough mechanism check. Use the same estimand with the daily-minimum bias, 100·(min DF − min D)/min D. Flat loads predict a negative slope here too. GO requires β̂_trough < 0. This check does not block KILL.
- **D5:** smoothed exposure, the mean of the year-t and year-(t−1) growth (less weather noise).
- **D6:** drop BAs with any |X| > 15% (likely boundary or reporting changes; rule frozen on the exposure only): DOPD, SC, WALC.
- **D7:** add 2026H1 as a 7th period. Bias comes from Jan–Jun 2026; growth is P10 H1-2026 vs H1-2025. Days needed: ≥150.
- **D8:** lagged exposure X_b,t−1. It shares no year-t D measurement error with Y_bt, which controls the shared-D artifact. GO requires β̂ < 0; KILL requires CI_lo > −0.125.
- **How D1–D3 and D5–D7 are applied:** GO requires each CI_hi < 0, and KILL requires each CI_lo > −0.125.

### 8. How it could pass for the wrong reason, and the control for each
- **Shared measurement error in D:** a high-D year raises X_t and makes Y_t negative → D8.
- **BA boundary or membership changes** → D6.
- **Weather in fast-growing hot BAs** → year fixed effects + D3 + D4.
- **COVID and storm years** → D2.
- **Dominant BAs** → D1.
- **Changes in the DF definition offset:** these are noise only, because constant offsets cancel in the BA fixed effect.

### 9. Outcome-blind power (SCREEN.md §7; tools/power_screen.py, seed 20261116)
- **Exposure:** within-SD of X 3.49 %/yr; leverage top1 0.159, top10 0.665, Kish n_eff 16.3.
- **Noise:** σ = 0.784 pp from two-way FE residuals on 2016–2018 (46 BAs, T = 3); 95% upper 0.919.

| Scenario | SE(β) | MDE |
|---|---|---|
| Main (σ 0.784, iid) | 0.016 | 0.045 |
| Conservative (σ 0.919, AR(1) ρ = 0.5, heteroskedastic ∝ leverage) | 0.026 | 0.073 |
| Stress (2× conservative σ) | 0.052 | 0.145 |

- **Verdict:** PASS under every scenario. MDE ≤ 0.25, and the half-width 1.96·SE ≤ 0.10 < 0.125.
- **Operating characteristics** (`outputs/panel_oc_rule.txt`), with conservative SE:
  - P(GO | 0) = 0.000 and P(KILL | 0) = 0.998.
  - P(GO | −0.35) = 1.000.
  - P(KILL | −0.125) = 0.025.

### 10. Already seen (before this PREREG)
- **Seen:** exposure X for all BA-years; coverage counts; the 2016–2018 peak-bias residual SD (points not saved); the 2016→2018 change SD from the cross-section screen; and the published Cardinal and thetrading.tools figures.
- **Not computed:** any DF-based quantity for 2019 or later.

### 11. Run and timing plan
1. Critic plan review. Then create `CRITIC_CLEARED`.
2. Run `code/verify_prereg_hash.py`.
3. Run `nice -n 19 python3 code/run_outcomes.py --shuffle`. This is a timed null run with X permuted across BAs within each year. It must not GO; a KILL or PIVOT is expected. This also exercises every guard on real data.
4. Run `nice -n 19 python3 code/run_outcomes.py` **once** → `outputs/results.json`.
5. Write RESULTS.md, then Critic's result review.

Budget: 1 core, <1 GB RAM, cpu.lock not used. Expected about 20–60 s of reading plus 9 × 5000 bootstrap draws, so under 0.05 CPU-h in total. Any change after hashing goes in timestamped amendments below the END marker.

### 12. Frozen code (sha256)
- code/decide.py bc109b1f06418175bf250cfa769e02361a18f8890beadd9d4d129c2132b032aa
- code/panel_lib.py 7add3ea30240c29f58e2a64f838b37834ebf5369a70f3b6585d260f1584355db
- code/run_outcomes.py 2596e31789f957bb559aa213d90998f4bafc20929ba3c5ae228f9f986b89e4ef
- outputs/panel_elig.json 7db4f0a455550c2bcb301e15a5e44577869aea33d7dade38ea999f972c1fc371
- tests/test_decide.py 91162065cb00da22d7e85a6a23456036227ac480de6900728be5bdda0f2d5aa7 (19 tests, incl. end-to-end GO and KILL)
<!-- PREREG END -->

PREREG_SHA256: dd04f8ed097b52cacfbd87e5fc5b20d6cefe9e5e035815d442933dfa1f20c738

## Amendments (append-only, timestamped ET)
<!-- AMENDMENT 1 START -->
### AMENDMENT 1 — 2026-11-19 07:31 EST (America/New_York). Responds to REVIEW_PLAN.md (Critic REVISE, B1 + N1–N3). Written before any outcome: no DF-based quantity for 2019+ has been computed.

**B1 (blocking), option (b).** PREREG §6's attenuation justification is **withdrawn**: the "λ ≈ 0.72 from within-X AR(1) −0.14" argument and the claim that KILL stays valid down to λ = 0.5. Under BA FE with T = 6, the lag-1 autocorrelation of noise-free iid data is already about −0.20, so λ is not identified.
- The KILL line is unchanged: primary CI_lo > −0.125, plus every KILL guard. That includes **D5 (smoothed exposure), which is in the KILL path**. `decide()` already blocks KILL when D5 has CI_lo ≤ −0.125 or is missing. New unit tests `test_D5_in_kill_path_blocks_kill`, `test_D5_passing_allows_kill` and `test_D5_missing_blocks_kill` confirm it.
- **KILL is worded on the observed scale only:** "The data exclude an observed within-BA slope steeper than −0.125 pp peak bias per %/yr of base-load growth; this makes no claim about the true slope (exposure noise may attenuate it)." The text is frozen in `decide.WORDING`.
- **Descriptive only, not an input to decide()** (outcome-blind, D only; `code/x_split_half.py` → `outputs/x_split_half.json`). The split-half reliability of X, using annual P10 growth from Jan–Jun vs Jul–Dec over 46 BAs × 2020–2025 after the two-way within transform:
  - r = 0.294; Spearman–Brown reliability 0.454.
  - So **at least about 55% of the within-BA variance of X is noise that differs between the halves**, from sampling and seasonal weather. Noise common to both halves is not captured.
  - **Disclosure:** if that noise is classical, the observed slope may be less than half the true slope. A true −0.25 could then read as about −0.11, which is inside the KILL region. That is why KILL is stated on the observed scale only, and why GO (observed ≤ −0.25) is very conservative. D5 partly mitigates this.

**N1 (scope).** Year FE absorb the fleet-wide trend.
- β tests only whether BAs whose growth *accelerates* get more negative peak bias than other BAs in the same year. It cannot explain the fleet-wide rise in peak under-forecasting that Cardinal Grid reports.
- The year FE also does not test the asymmetric-loss alternative; it only controls for its fleet-wide part.
- **GO is worded:** "BA-specific growth acceleration is associated with more negative day-ahead peak bias…; does not explain the fleet-wide rise" (`decide.WORDING["GO"]`).
- RESULTS will report, descriptively and side by side, the year-FE trend τ_t (relative to 2020) and β·(X̄_t − X̄_2020), via `panel_lib.year_effects()` written to `results.json` → `year_fe_vs_betaXbar`.

**N2 (shuffled-null gate, pre-stated).**
- The official run refuses to start unless `outputs/results_shuffle.json` exists.
- **If the shuffled timing run returns GO, the official result is NOT_EVALUABLE (pipeline artifact).** A missing shuffle result also gives NOT_EVALUABLE.
- Implemented as the pure `decide.final_call(official, shuffle)`, used in `run_outcomes.py`. Tests: `test_shuffle_go_makes_not_evaluable`, `test_shuffle_missing_makes_not_evaluable`, `test_shuffle_non_go_keeps_call`, `test_run_gate_uses_final_call`.
- RESULTS logs the shuffle run's β̂ and CI.

**N3 (reporting).** `results.json` reports D8's full CI (`D8_ci`) and the count of skipped zero-variance bootstrap draws for the primary and for every check (`skipped_draws`). D8's GO role is unchanged: point β̂ < 0 for GO, CI_lo > −0.125 for KILL.

**Unchanged:**
- δ = 0.25, the GO rule, the KILL line −0.125, and D1–D8 definitions.
- The BA list, data, bootstrap (B = 5000, seed 20261119) and outcome-blind MDE (main 0.045 / conservative 0.073 / stress 0.145).
- The operating characteristics for the primary rule.

**Files:**
- `decide.py`: `decide()` body is unchanged; it appends `final_call` and `WORDING`.
- `panel_lib.py`: appends `year_effects`.
- `run_outcomes.py`: N1–N3 and the gate.
- `verify_prereg_hash.py`: the slice check is strict; v0 file hashes are now informational.
- New: `verify_amendment1_hash.py`, `x_split_half.py`.
- Tests: 28, all passing (19 original + 9 new).
- Frozen-file hashes are in the separate manifest. **MANIFEST_amendment1.txt sha256 a7093f318e6ed8fc3b67c1a7cf6e1dd925468f67d4a654e2f009cbc4502d820d**
- `CRITIC_CLEARED` was not created.
<!-- AMENDMENT 1 END -->

AMENDMENT1_SHA256: 1af673fa2d871389fd15c478e7928a8f7be063fdb8144e5f6166f45cca3fe08f

<!-- AMENDMENT 2 START -->
### AMENDMENT 2 — 2026-11-19 07:39 EST (America/New_York). Errors-in-variables fix before clearance. Outcome-blind: no DF-based quantity for 2019 or later has been computed.

**Why.** The split-half reliability of the v0 exposure (single-year full-year P10 growth) is 0.454 (Amendment 1). In an outcome-blind simulation (S drawn from its Gaussian conditional on the real halves; Y = βS + e with the 2016–18 noise), a true β = −0.25 reads as **−0.115** under the v0 OLS primary. That falls in the KILL region for a real effect (P(KILL | −0.25) = 0.08–0.09).

**Screen of EIV-corrected options** (`code/eiv_exposures.py`, `code/eiv_screen.py` → `outputs/eiv_screen.json`; D only).
- **Columns:** within-FE split-half r; Spearman–Brown reliability; minimum first-stage F (conventional / BA-cluster) over the two IV directions; SE from the larger of the MC SD and the median bootstrap SD (150 reps × 200 boots); expected IV reading of a true −0.25.
- **Qualifying bar:** cluster F ≥ 10, conservative MDE ≤ 0.25, and a true −0.25 reading outside the KILL region.

| Exposure | r | SB | F conv / cluster | IV MDE main / cons | IV reading of −0.25 (cons) | OLS reading |
|---|---|---|---|---|---|---|
| P10 single-year (v0) | 0.294 | 0.454 | 21.2 / 10.6 | 0.116 / 0.171 | −0.251 | −0.113 |
| P25 single-year | 0.240 | 0.387 | 13.7 / 7.6 | 0.281 / 0.382 | −0.246 | −0.092 |
| Mean D single-year | 0.081 | 0.151 | 1.5 / 0.9 | 0.57 / 1.56 | — | −0.015 |
| Shoulder-month P10 (Mar–May vs Sep–Nov) | 0.195 | 0.327 | 8.9 / 3.6 | 0.47 / 0.53 | — | −0.084 |
| **P10, 2-year rolling growth** | **0.618** | **0.764** | **138.1 / 69.7** | **0.078 / 0.168** | **−0.245** | −0.184 |
| P25, 2-year rolling | 0.591 | 0.743 | 120.2 / 61.1 | 0.094 / 0.201 | −0.254 | −0.181 |
| Mean, 2-year rolling | 0.123 | 0.219 | 3.4 / 1.0 | 0.17 / 0.98 | — | −0.021 |
| Shoulder P10, 2-year rolling | 0.487 | 0.655 | 69.7 / 15.4 | 0.085 / 0.181 | −0.248 | −0.164 |

- tools/power_screen.py at δ = 0.25 for the adopted option: SE 0.0280 → MDE 0.078, PASS; SE 0.0598 → MDE 0.167, PASS (`outputs/eiv_power_screen_out.txt`).
- Weather normalization with temperature was not attempted. No temperature data is on the box, and the shoulder-month proxy was the weather-light substitute.

**Adopted primary (replaces PREREG §4 primary; lines unchanged).**
- **Exposure:** 2-year rolling P10 growth, measured separately in each half-year. E^h_bt = ½[g^h_bt + g^h_b,t−1], where g^h_bt = 100·ln(P10^h_bt / P10^h_b,t−1) and h ∈ {Jan–Jun, Jul–Dec}. This needs P10 from 2017 onward; D only.
- **Primary estimate:** β_IV = ½[IV(Y on E² instrumented by E¹) + IV(Y on E¹ instrumented by E²)], with BA+year FE (two-way within transform) on the same 46-BA × 2020–25 balanced panel and Y unchanged.
- **CI:** BA-cluster percentile bootstrap, B = 5000, seed 20261119. Non-finite draws are skipped and counted.
- **Rule** (`decide.decide_v2`): GO if CI_hi < 0 and β̂ ≤ −0.25; KILL if CI_lo > −0.125; else PIVOT. **NOT_EVALUABLE if the minimum BA-cluster first-stage F is below 10** (outcome-blind value 69.7). The Amendment 1 shuffled-null gate (`final_call`) still applies.
- **Identifying assumption, stated:** exposure noise is independent between the two half-years. Noise common to both halves (annual weather, reporting changes) is not corrected. Persistent growth is assumed, so a 2-year rolling exposure measures the growth relevant to year-t bias.

**Guards (downgrade-only; missing counts as failed).**
- **CI checks** (GO needs CI_hi < 0; KILL needs CI_lo > −0.125):
  - D1: drop the top-3 leverage BAs of the new exposure, WALC, AECI, SC (outcome-blind leverage shares 0.175 / 0.122 / 0.103; Kish n_eff 13.4).
  - D2: drop 2020–21.
  - D3: weather covariate ln(P99/P10), partialled out by FWL inside the IV.
  - **D5 is redefined:** single-year split-half IV (the v0 exposure, F 10.6), in the KILL path.
  - D6: drop DOPD, SC, WALC.
  - **D7 is redefined:** D7a and D7b, each IV direction alone.
- **Sign checks:**
  - D4 trough (same IV on daily-minimum bias): GO needs β̂ < 0; not in the KILL path.
  - D8 lagged exposure (E lagged one year, IV): GO needs β̂ < 0; KILL needs CI_lo > −0.125.
- **2026H1 (the old D7) becomes descriptive only.** H2 2026 does not exist, so there is no split-half instrument for it.

**Descriptive secondaries (not in the decision):**
- The v0 OLS slope on single-year full-year P10 growth, with its CI.
- OLS on the rolling exposure.
- OLS with 2026H1 added.
- Year-FE trend τ_t beside β_IV·(Ē_t − Ē_2020) (N1).
- D8 CI and skipped-draw counts (N3).

**Wording (`decide.WORDING_V2`).**
- KILL: "The data exclude a split-half-IV within-BA slope steeper than −0.125 pp peak bias per %/yr of 2-year base-load growth. This corrects only exposure noise independent between half-years; it makes no claim about the true slope if noise common to both halves is large."
- GO is BA-specific, as in Amendment 1 N1.

**Operating characteristics re-run** (`code/eiv_oc.py` → `outputs/eiv_oc.json`; 120 reps × 200 boots; full decide_v2 with D1, D2, D5, D6, D7a, D7b computed; D3, D4 and D8 set neutral, so these are upper bounds):

| True β | Main: GO / KILL / PIVOT | Conservative: GO / KILL / PIVOT |
|---|---|---|
| 0 | 0.00 / 0.58 / 0.42 (primary alone KILL 0.975) | 0.00 / 0.21 / 0.79 (primary alone 0.675) |
| −0.125 | 0.00 / 0.00 / 1.00 | 0.02 / 0.00 / 0.98 |
| −0.25 | 0.52 / **0.00** / 0.48 | 0.48 / **0.00** / 0.52 |
| −0.35 | 1.00 / 0.00 / 0.00 | 0.92 / 0.00 / 0.08 |

- **The fix:** P(KILL | true −0.25) = 0.00, down from 0.08–0.09 under v0.
- **Cost, disclosed:** KILL power at the null is low under conservative noise (0.21), mainly because D5 (single-year IV, weak F) blocks KILL. A null will often end PIVOT rather than KILL.

**Files:**
- `decide.py`: v0 `decide()` and Amendment-1 `final_call` are unchanged; appends `decide_v2`, `MIN_F`, `CI_CHECKS_V2`, `SIGN_CHECKS_V2`, `WORDING_V2`.
- `panel_lib.py`: appends `fe_iv`, `fe_iv_avg`, `first_stage_F`, `min_cluster_F`, `cluster_boot`.
- `run_outcomes.py`: rewritten for the v2 primary; the Amendment-1 version is kept at `code/superseded/run_outcomes_amend1.py`.
- `verify_amendment1_hash.py`: Amendment 1 file hashes are now informational because Amendment 2 re-freezes them.
- New: `verify_amendment2_hash.py`, `eiv_exposures.py`, `eiv_screen.py`, `eiv_oc.py`.
- Tests: 47, all passing (28 + 19 new, including IV-corrects-attenuation, the F gate, end-to-end v2 GO / KILL, and "a true −0.25 never KILLs" on 3 seeds).
- **MANIFEST_amendment2.txt sha256 2f6cd43a8dcc44354b871f1693703e52f4d45da63c5ae39194ef6e47cba44328**
- `CRITIC_CLEARED` was not created.
<!-- AMENDMENT 2 END -->

AMENDMENT2_SHA256: ab22319951457c33d754f8328b2443b32f46038d33bb820be0e74bd68fcbf952

<!-- AMENDMENT 3 START -->
### AMENDMENT 3 — 2026-11-19 07:43 EST (America/New_York). Critic condition C1 (REVIEW_PLAN.md re-check, CLEAR). Written before any run: no results*.json exists and no DF-based quantity for 2019 or later has been computed.

**Why.** Y is the full-year mean of daily peak bias, so the instrument E^h shares half-h D measurements with Y. A half-year D level or reporting error raises E^h and makes Y more negative. That biases β_IV toward GO, and until now only D8's point sign guarded against it.

**D9 (new): half-matched cross-fit IV.**
- β_D9 = ½[IV(Y^H2 on E^H2 instrumented by E^H1) + IV(Y^H1 on E^H1 instrumented by E^H2)], with BA+year FE (`panel_lib.fe_iv_crossfit`).
- Y^h is the mean daily peak bias over the half-h days of year t, using the same metric and day rules as Y and needing ≥150 valid days per half.
- The instrument never shares half-year D measurements with the outcome half.
- Sample: BAs in the primary panel with both half-year biases in every year (n reported).
- CI: BA-cluster percentile bootstrap, B = 5000, seed 20261119. CI and skipped draws are logged.

**Rule:** `decide.decide_v3` = `decide_v2` plus one more condition: **a GO also requires β̂_D9 < 0** (missing or non-finite counts as failed). **D9 is not in the KILL path** and can never create GO or KILL. All lines, other guards, the F gate and the shuffled-null gate (`final_call`) are unchanged. RESULTS will report D9 next to the primary.

**Tests:** 54, all passing (47 + 7 new):
- GO needs D9 < 0
- a missing D9 blocks GO
- D9 is not in the KILL path
- D9 never creates a call
- cross-fit recovers β
- **cross-fit is immune to a synthetic shared half-year D error that pulls the primary IV negative**
- the run path calls `decide_v3`

The Amendment-2 run-gate test now expects `decide_v3(`.

**Frozen:**
- `MANIFEST_amendment3.txt` covers code, tests, the outcome-blind inputs, and **all 21 EIA-930 data files**, re-checked against `outputs/sha256_data.txt`: 21/21 OK.
- **MANIFEST_amendment3.txt sha256 12954fa2232e2f6a80b666dc09b4b5ac54c283f8e164ad77f28f46bc846981ae**
- `verify_amendment2_hash.py` file hashes are now informational, because Amendment 3 re-freezes them strictly via `verify_amendment3_hash.py`.
- `run_outcomes.py` verifies PREREG and Amendments 1–3 before running.
<!-- AMENDMENT 3 END -->

AMENDMENT3_SHA256: 53160f21cdf82eadbccdfb064c1bd35577d70b8f80e1a7531e421ec1d2d65104
