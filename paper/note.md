# Contemporaneous Base-Load Growth and Day-Ahead Peak Forecast Bias at U.S. Balancing Authorities, 2020–25

**Zachary Marvin**  
19 November 2026  
**Formal call: GO (association only)**  
**Addendum E1: formal call KILL (recency correction)**  
**Code: MIT. Paper: CC BY 4.0.** Copyright © 2026 Zachary Marvin.

## Abstract

This note records a pre-registered test of whether balancing-authority (BA) day-ahead peak forecast bias moves with that BA's own contemporaneous base-load growth. The formal call is **GO**, accepted as an **association only**. The headline is:

> Across 46 US balancing authorities in 2020–25, years when a BA's base-load (10th-percentile) demand grew faster than its own norm saw more negative day-ahead peak forecast bias: about −0.3 pp per %/yr of growth (split-half IV, 95% CI −0.56 to −0.14; half-matched check −0.22). It is an association that does not explain the fleet-wide rise or identify a mechanism.

BA-specific acceleration of contemporaneous base-load growth is associated with more negative day-ahead peak bias. The observed within-BA slope is about −0.2 to −0.3 pp per %/yr of 2-year base-load growth (split-half IV −0.31 [−0.56, −0.14]; half-matched D9 −0.22 [−0.40, −0.08]). The result does not explain the fleet-wide rise in peak under-forecasting and does not identify a mechanism. An addendum (Section 5) records a pre-registered follow-up whose formal call is **KILL**: after each BA's published forecast is corrected by its own median error over the previous 60 days, no slope steeper than about −0.05 pp per %/yr remains (n=45). $0 was spent.

## 1. Introduction

Cardinal Grid Note 1 scores public Form EIA-930 day-ahead load forecasts of U.S. balancing authorities from 1 July 2015 to 10 September 2026 (Guerra Filho, 2026). Its peak-hour metric is the error at the hour of actual daily peak demand, not a comparison of the daily maximum forecast with the daily maximum demand. On that metric, the forecast was below actual peak-hour demand on 59% of eligible BA-days (42 ranking-eligible BAs), and the share has increased since 2019, exceeding 60% in every year from 2023. The note leaves the mechanism open, naming as candidates "structural load growth outpacing model updates" and "asymmetric loss functions."

This note does not claim either mechanism. It asks a narrower, pre-registered question: after year effects absorb fleet-wide drift, is a BA's own contemporaneous base-load growth—measured as growth in the 10th percentile of hourly demand (P10)—associated with more negative day-ahead peak-magnitude bias? Identification is within BA: a constant growth rate is absorbed by the BA fixed effect; only changes in a BA's growth rate relative to its own norm, and relative to the year's common shock, enter the slope.

## 2. Methods

**Data and panel.** The source files are the public EIA-930 BALANCE six-month files. The columns used are BA, Data Date (local), Demand Forecast (DF) and Demand (D, as reported). An hour is treated as plausible when D>0, DF>0 and 0.5·D < DF < 2·D. The panel is the 46 BAs that have at least 80% plausible hours in every calendar year 2019–2025, for outcome years t = 2020,…,2025. A BA-year needs at least 300 days with at least 20 valid hours; a BA failing any year is dropped from the whole panel. None were dropped: the official panel is balanced, 46×6.

**Outcome.** Y_bt is the annual mean of the daily peak-magnitude bias, 100·(max_h DF − max_h D)/max_h D, in percentage points (pp). Negative values are under-forecasts. Comparing a day's maximum forecast with that day's maximum demand, rather than the forecast at the hour of the actual peak, makes the metric immune to one-hour label shifts. It is not the Cardinal Grid peak-hour metric.

**Exposure.** The primary exposure is 2-year rolling P10 growth, measured separately in each half-year. For half h ∈ {Jan–Jun, Jul–Dec}, E^h_bt = ½[g^h_bt + g^h_b,t−1] with g^h_bt = 100·ln(P10^h_bt / P10^h_b,t−1), in %/yr. P10 is the 10th percentile of hourly demand in that half-year (or year, for the descriptive single-year OLS). It is used as a proxy for flat large loads. It has not been verified against any load registry (data-center, crypto, or industrial interconnection lists) and can also move with behind-the-meter solar, boundary changes and weather.

**Estimand and uncertainty.** The primary estimate is the average of the two split-half instrumental-variables (IV) slopes, with BA and year fixed effects: β_IV is one-half the sum of IV(Y on E^H2 instrumented by E^H1) and the reverse. The IV corrects exposure noise that is independent between January–June and July–December; **noise common to both halves is not corrected**. Units are pp of peak bias per %/yr of 2-year base-load growth. Confidence intervals are BA-cluster percentile bootstraps with B = 5000 and seed 20261119; fixed effects are re-estimated in every draw, and draws with non-finite estimates are skipped and counted. The first-stage minimum BA-cluster F was 69.7 (gate ≥ 10).

**Decision rule and checks.** The pre-registered rule (`decide.decide_v3`) calls GO if the primary interval's upper end is below 0, the point estimate is at most −0.25, every guard passes, the half-matched check D9 is negative, and a shuffled-null timing run is not itself GO. This note reports that call, but it does not quote the magnitude as meeting a 0.25 threshold: following the accepted wording, the observed slope is given as about −0.2 to −0.3 pp per %/yr. Ten downgrade-only checks were pre-specified (D1 drop the top-3 leverage BAs WALC, AECI and SC; D2 drop 2020–21; D3 a ln(P99/P10) weather covariate; D4 the same IV on daily-minimum bias; D5 a single-year split-half IV; D6 drop boundary-flagged BAs DOPD, SC and WALC; D7a and D7b each IV direction alone; D8 lagged exposure; D9 the half-matched cross-fit IV). D9 uses half-year outcomes Y^h so that the instrument shares no half-year demand measurement with the outcome half (n = 44 BAs with both halves in every year). The shuffled-null run permutes exposures across BAs within each year (seed 20261119).

## 3. Results

The official primary estimate is β̂_IV = −0.312 (95% CI [−0.557, −0.136]; 0 skipped draws; Table 1). BA-specific acceleration of contemporaneous base-load growth is associated with more negative day-ahead peak bias. The observed within-BA slope is about −0.2 to −0.3 pp per %/yr of 2-year base-load growth (split-half IV −0.31 [−0.56, −0.14]; half-matched D9 −0.22 [−0.40, −0.08]).

The within-BA standard deviation of the rolling exposure (average of the two half-year measures) is 2.43 %/yr. At the primary point estimate, one within-BA standard deviation of growth acceleration goes with about −0.76 pp of peak bias. As an illustration, ERCO's half-averaged rolling exposure rose from 1.6–1.8 %/yr in 2020–21 to 4.7–6.4 %/yr in 2022–25.

**Table 1.** Primary split-half IV slope of annual mean daily-peak bias (pp) on 2-year rolling P10 growth (%/yr), 46 BAs × 2020–2025, BA and year fixed effects. The 95% CI is a BA-cluster percentile bootstrap, B = 5000, seed 20261119. Source: `outputs/results.json`.

| Quantity | Estimate | 95% CI | Skipped draws |
|---|---|---|---|
| β_IV (primary) | −0.312 | [−0.557, −0.136] | 0 |

All ten decisive checks were evaluated (Table 2). D1–D7 and D9 have intervals lying below zero. D9 remains clearly negative (−0.220 [−0.400, −0.082]), so a shared-half-year demand artifact does not explain the sign; the point estimate is smaller than the primary (−0.22 vs. −0.31), so part of the magnitude may still reflect shared measurement. D8, the lagged exposure, is near null: −0.058 [−0.199, +0.104]. Last year's growth barely predicts this year's bias, so the link is with contemporaneous growth only.

**Table 2.** Decisive downgrade-only checks. Intervals are BA-cluster percentile bootstraps, B = 5000. D9 uses 44 BAs. All skipped-draw counts are 0. Source: `outputs/results.json`.

| Check | Role | Estimate | 95% CI | Status |
|---|---|---|---|---|
| D1 drop WALC, AECI, SC | GO: CI hi < 0 | −0.432 | [−0.688, −0.190] | pass |
| D2 drop 2020–21 | GO: CI hi < 0 | −0.390 | [−0.776, −0.135] | pass |
| D3 weather ln(P99/P10) | GO: CI hi < 0 | −0.348 | [−0.575, −0.167] | pass |
| D4 trough (daily-min bias) | GO: est < 0 | −0.406 | [−0.752, −0.148] | pass |
| D5 single-year split-half IV | GO: CI hi < 0 | −0.326 | [−0.706, −0.140] | pass |
| D6 drop DOPD, SC, WALC | GO: CI hi < 0 | −0.281 | [−0.520, −0.096] | pass |
| D7a IV E^H2 by E^H1 | GO: CI hi < 0 | −0.321 | [−0.582, −0.121] | pass |
| D7b IV E^H1 by E^H2 | GO: CI hi < 0 | −0.302 | [−0.565, −0.126] | pass |
| D8 lagged exposure | GO: est < 0 | −0.058 | [−0.199, +0.104] | pass (CI includes 0) |
| D9 half-matched cross-fit IV | GO: est < 0 | −0.220 | [−0.400, −0.082] | pass |

Descriptive OLS slopes, which are not in the decision, are smaller: −0.150 [−0.239, −0.064] for single-year full-year P10 growth, and −0.237 [−0.404, −0.103] for 2-year rolling growth (average of halves). Adding 2026H1 as a seventh period (45 BAs) gives −0.128 [−0.217, −0.034]. The OLS/IV ratios are 0.48 (single-year) and 0.76 (rolling). Outcome-blind split-half Spearman–Brown reliabilities were 0.454 (single-year P10) and 0.764 (2-year rolling P10), which is the attenuation pattern an errors-in-variables model predicts. Under the original single-year OLS primary, the official estimate (−0.150, interval upper end −0.064, lower end −0.239) would not have met the pre-registered GO line; the IV correction mattered for the call.

Table 3 places the year fixed effects τ_t, net of the BA-specific growth term and relative to 2020, beside the descriptive product β_IV·(Ē_t − Ē_2020). The two rows are shown side by side only. They are not a decomposition, and no share of the fleet trend is computed or quoted from them. The year effects for 2023–25 (−0.78, −1.16, −0.67 pp) remain after the BA-specific term. The fleet-wide rise in peak under-forecasting documented by Cardinal Grid Note 1 is not explained.

**Table 3.** Year fixed effects versus a descriptive growth-implied series, in pp, relative to 2020. Not a decomposition. Source: `outputs/results.json`, field `year_fe_vs_betaXbar`.

| | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|
| Year FE τ_t (net of growth) | 0 | −0.42 | −0.01 | −0.78 | −1.16 | −0.67 |
| β_IV·(Ē_t − Ē_2020) | 0 | −0.56 | −1.08 | −0.41 | −0.32 | −0.66 |

In the shuffled-null timing run, β̂ = +0.002 ([−0.072, +0.068]). The call is PIVOT (a KILL was downgraded by D8's lower end −0.168). The run is not GO, so the pre-registered shuffle gate passed. All ten shuffled checks have intervals covering 0 (D8 under the shuffle: −0.079 [−0.168, +0.000]).

The pre-registered official call is GO (`final_call`; shuffle call PIVOT; reason "all guards pass"). Confidence in a BA-specific, within-BA negative association between contemporaneous 2-year base-load growth and day-ahead peak bias (the sign) is **HIGH**. Confidence that |β| ≥ 0.25 pp per %/yr is **LOW–MEDIUM**; the quoted magnitude is about −0.2 to −0.3. Confidence in any mechanism is **LOW**.

## 4. Limitations

The result is an association. It does not identify a mechanism, and it does not explain the fleet-wide rise in peak under-forecasting.

The lagged-exposure check D8 is −0.058 [−0.199, +0.104]. The interval includes zero, and the point is close to null, so the link is with contemporaneous growth only. A BA-specific within-year demand shock common to both half-years—for example new load, the local economy, or an unusual weather year not captured by P99/P10—would produce the same pattern, and the IV does not remove it. Annual errors common to both halves, including boundary changes beyond D6, are likewise uncorrected. The year effects absorb fleet-wide drift, including the common part of an asymmetric loss or industry-practice alternative; the design does not test the BA-specific part of that alternative.

The year effects for 2023–25 (−0.78, −1.16, −0.67 pp) remain after the BA-specific term (Table 3). That table is descriptive only; it is not a decomposition, and no share of the fleet trend is quoted. The fleet-wide rise is not explained (confidence medium).

The primary point estimate is −0.31, but the interval's upper end (−0.136) is smaller than 0.25 in magnitude, D9 is −0.22, and noise common to both halves is not corrected. Confidence that |β| ≥ 0.25 is therefore LOW–MEDIUM. The magnitude is quoted as about −0.2 to −0.3 pp per %/yr of contemporaneous base-load growth, not as a threshold crossing.

P10 is an unverified proxy for base load. It has not been checked against any load registry and can move for reasons other than flat large loads.

A hard-coded path blocks clean replication. The run scripts set `R` to the absolute project folder on the lab machine, so a copy executed from another directory still reads and verifies the lab paths. A one-line relative-path change was not applied, because the scripts are hash-frozen.


## 5. Addendum: recency-corrected published forecasts

This addendum records a pre-registered follow-up (E1). The formal call is **KILL**. The uncorrected association in Sections 3–4 is unchanged. The headline is:

> Across 45 US balancing authorities in 2020–25, correcting each BA's published day-ahead forecast by its own median error over the previous 60 days left no detectable link between base-load growth and peak forecast bias (slope −0.002 pp per %/yr, 95% CI −0.05 to +0.05, against −0.32 uncorrected on the same BAs). The growth-linked bias in published forecasts is removable by a simple recency correction; no mechanism is identified.

The estimator is the same split-half IV, with BA and year fixed effects, on the same 2-year rolling P10 growth halves. The outcome is the annual mean daily peak-magnitude bias of a self-corrected published forecast. For each BA, hour and day *d*, the published forecast is divided by one plus that BA's median relative error (DF−D)/D at the same hour over days *d*−61 through *d*−2 (60 days). The median is undefined if fewer than 30 of those days are valid; a BA-year needs at least 300 days with at least 20 corrected hours. That 60-day baseline—a published forecast divided by one plus its own median error at the same hour over the previous 60 days—follows Cardinal Grid Note 3 (Cardinal Grid, 2026). E1 uses *n*=45 balancing authorities; the primary uses *n*=46, because JEA fails the coverage rule. Intervals are BA-cluster percentile bootstraps with *B*=5000 and seed 20261119.

The official estimate is β̂_E1 = −0.002 (95% CI [−0.047, +0.054]; 0 skipped draws; first-stage minimum cluster *F*=68.1; Table 4). No slope steeper than about −0.05 pp per %/yr remains. The interval does not exclude 0. On the same 45 BAs, the uncorrected slope, recomputed with Hour Numbers 1–24, is −0.321. (The frozen primary on 46 BAs, which also used Hour Number 25, is −0.312.) The pre-registered KILL line required the interval's lower end to exceed −0.17; it does, and all four label-shift guards pass (point estimates −0.001 to −0.003, each lower end above −0.17; S4 drops PJM and CISO, *n*=43). A within-BA shuffle of the exposures (seed 20261121) returned KILL, not GO, so the gate passed (shuffled β̂=−0.024 [−0.054, +0.011]).

A descriptive paired contrast on the same 45 BAs is Δβ = β_E1 − β_published = +0.319 ([+0.121, +0.597]). It is shown only as a contrast. It is not a registered test, and it is not a share of the uncorrected slope.

No mechanism is identified. A trailing 60-day self-correction removes a growth-linked offset that persists over days *d*−61 to *d*−2. That is a descriptive property of the published forecasts, not a cause. Note 3 records that EIA publishes a day's forecast around 11 a.m. Eastern of that day, so the corrected series is not an outsider's forecast at the cut-off. Confidence that no slope steeper than about −0.05 remains, on the observed scale, is **HIGH**. Confidence in any mechanism is **LOW**.

**Table 4.** E1 split-half IV of recency-corrected peak bias on 2-year rolling P10 growth, 45 BAs × 2020–2025 (JEA dropped for coverage), BA and year fixed effects. The 95% CI is a BA-cluster percentile bootstrap, *B*=5000, seed 20261119. Δβ and the 45-BA uncorrected slope are descriptive only. Source: `depth/outputs/e1_results.json`.

| Quantity | Estimate | 95% CI | Skipped |
|---|---|---|---|
| β_E1 (primary, n=45) | −0.002 | [−0.047, +0.054] | 0 |
| β_published (same 45 BAs) | −0.321 | — | — |
| Δβ = β_E1 − β_published (descriptive) | +0.319 | [+0.121, +0.597] | 0 |

## 6. Reproducibility

Code, frozen manifests, EIA-930 files, and results live in the project folder `repro-bundle/lab/ba_peak_bias_growth/` of this package (the EIA data files are restored there by `scripts/fetch_data.sh`). Authority for the estimates in Sections 3–4 is `outputs/results.json` (official) or `outputs/results_shuffle.json` (null). Authority for Section 5 is `depth/outputs/e1_results.json`. Exposure scale and reliability figures are logged in the accompanying number check. The official run used seed 20261119 and B = 5000. This note was built with tectonic 0.17.0. No paid service was used. $0 was spent. Code: MIT. Paper: CC BY 4.0. Copyright © 2026 Zachary Marvin.

β_published on the same 45 BAs (−0.321 in Table 4) is not a field in `depth/outputs/e1_results.json`. It is recovered as `primary[0] − descriptive_delta_beta_corr_minus_op[0]` = −0.3212696…, which rounds to the table value −0.321. Equivalently, it is the split-half IV slope of the uncorrected published-forecast annual daily-peak bias `Yop` computed in `depth/code/run_e1.py` lines 38–45 on those 45 BAs with Hour Numbers 1–24 (BA-cluster percentile bootstrap, B = 5000, seed 20261119). A check of that difference on the frozen JSON reproduces −0.3212696093542331 and does not change the value used in the note.

Cardinal Grid Note 3 (DOI 10.5281/zenodo.23327590) was re-opened on 22 November 2026. `curl -sIL` on the DOI returned 302, 302, 200, landing at https://zenodo.org/records/23327590. The Zenodo record API (`https://zenodo.org/api/records/23327590`) listed one free open-access PDF (access_right open, licence CC BY 4.0), which was downloaded the same day, without payment or sign-up, to `paper/bundle/sources/` (filename, size, and sha256 are in that bundle's MANIFEST). The 60-day correction formula used in this note was originally taken from the Markdown copy at `depth/priorart/cg_note3_README.md`, because no PDF was then present in the project tree.

## References

Guerra Filho, Ricardo W. C. (September 2026). *Day-Ahead Load Forecast Accuracy of U.S. Balancing Authorities, 2015–2026: A Scorecard from Public EIA-930 Data*. Cardinal Grid Notes 1. doi:10.5281/zenodo.22883589. PDF dated 21 September 2026.

Cardinal Grid (October 2026). *An Open Day-Ahead Load Forecaster on 43 U.S. Balancing Authorities: Ahead of the Published Forecasts, Not of What They Could Be*. Cardinal Grid Notes 3. doi:10.5281/zenodo.23327590. Originally opened as the Markdown copy at `depth/priorart/cg_note3_README.md`, published 12 October 2026, when no PDF was present in the project tree. The open-access PDF was later retrieved from the Zenodo record on 22 November 2026 and is stored in `paper/bundle/sources/`.
