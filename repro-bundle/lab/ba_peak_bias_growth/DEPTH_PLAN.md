# DEPTH_PLAN — ba_peak_bias_growth → internal preprint (INTERNAL ONLY; publish nothing)

Written 2026-11-19 10:23 EST. Plan only: **no outcome is computed for any extension.** The only forecast (DF) values read were for the 2016–18 pre-period (noise calibration, POWER_SCREEN.md §8). Every MDE below comes from `tools/power_screen.py` (log: `depth/outputs/power_screen_out.txt`). Each extension needs its own hashed PREREG and Critic clearance before it runs.

Base finding (RESULTS.md, Critic ACCEPT, association only): β_IV −0.312 [−0.557, −0.136]; D9 −0.220 [−0.400, −0.082]; D8 lagged −0.058 [−0.199, +0.104].

## 1. Prior art: what a top energy-forecasting venue paper needs

Sources were opened this session or saved earlier in `priorart/` and `depth/priorart/`. Where only an abstract or search snippet was seen, that is marked.

| Source | Opened? | What it implies for our paper |
|---|---|---|
| Cardinal Grid Notes No. 1, EIA-930 scorecard 2015–26, v1.3 (doi:10.5281/zenodo.22883589; `priorart/cg_note01.pdf`) | Full PDF | Names our gap: the peak under-forecast share (59%) "has risen through the period of rapid large-load growth. The mechanism is not identified … structural load growth outpacing model updates and asymmetric loss functions" (txt l.302–304). The v1.3 erratum flags PJM DF stamped 1 h early from Feb 2019 and CAISO D 1 h off from 14 Jun 2022. **Need:** a robustness check with those two BAs hour-realigned or dropped. |
| Cardinal Grid Notes No. 3, open forecaster on 43 BAs (doi:10.5281/zenodo.23327590; `depth/priorart/cg_note3_README.md`, sha256 ccaa1b22…) | Full README | Strong public baseline exists: 2.41% vs 3.16% published MAPE. **"Most of that margin is a definition"**: the published forecast corrected by its own trailing 60-day hourly median error reaches 2.19%. Diebold–Mariano per BA. **Need:** our bias–growth slope must survive this recency-corrected baseline. Otherwise a reviewer will say it is a slow offset any correction removes. → E1. |
| Xie, Giacomoni, Deng, Wu (2025), *Energy* 336, doi:10.1016/j.energy.2025.138411 (IDEAS page) | Abstract | Two-stage bias calibration "nearly eliminates forecast bias" in PJM/Dominion amid the data-center surge (single RTO, not cross-BA). **Need:** cite it as the single-system analogue, and show the cross-BA slope is not removed by simple bias calibration (E1). |
| Chęć, Uniejewski, Weron (2026), WORMS/26/01 working paper (`depth/priorart/worms_26_01.pdf`, sha256 30c84cdd…) | Full PDF | TSO day-ahead forecasts are "consistently inaccurate and systematically biased"; LEAR/LASSO post-processing cuts errors 26–58% (DE, PL and a North American market). Builds on Maciejowska et al. (2021), which we cite as "cited in", not opened. **Need:** a LEAR-type post-processed baseline as the standard in IJF-style work (E3). |
| Nikseresht (2026), arXiv:2611.19970 (IEEE-format) | Full HTML | Joint structural-break + long-memory errors on ISO-NE/PJM; a memory-blind BIC finds spurious breaks. **Need:** our inference must be robust to persistent errors. The BA-cluster bootstrap covers within-BA serial correlation, but monthly work (E2) needs a block/cluster scheme. |
| arXiv:2610.14264, data-center integration uncertainty (`priorart/arxiv_2610.14264.html`) | Full (earlier) | Planning-scale "forecast drift". Context only, no estimand overlap. |
| Cycle-Aware MoE with high-demand asymmetric loss, *IEEE TPWRS* 2026, doi:10.1109/tpwrs.2026.3703864 | **Search abstract only** | Asymmetric (under-forecast-penalising) losses are an active TPWRS line. **Need:** the asymmetric-loss alternative must be addressed (operators may bias on purpose). The BA-specific part is not tested yet; E2 partly addresses it. |
| IJF 2024–26 on cross-operator EIA-930 bias | **None found or opened** (searches 2026-11-19) | Gap, confidence MEDIUM: no IJF/Applied Energy/TPWRS 2024–26 cross-BA growth-vs-bias study surfaced. |

**Overlap risk:** Cardinal Grid lists Note 6, "Step loads: detecting data-center-scale structural breaks in ERCOT and PJM zonal load", for **November 2026** (notes README, opened). That is break detection, not our estimand, but re-check before any outside use. Confidence that the gap is still open: MEDIUM.

**Venue checklist** (derived from the sources above):
1. strong external baselines plus a DM/skill test;
2. out-of-sample replication;
3. a falsifiable mechanism test;
4. data-quality robustness (Note 1 erratum BAs);
5. serial-correlation-robust inference;
6. open code with relative paths (the hard-coded R path is a known blocker, see MANIFEST_NOTES.md).

## 2. Candidate extensions (outcome-blind screens)

SE method: Monte Carlo on the **real exposure arrays** (Demand only) with 2016–18 residual SDs, scaled by k = 3.95. k is the ratio of the primary's published CI-implied SE (0.107) to the same MC's SE (0.027); POWER_SCREEN §8 allows a published CI for calibrating k. "Cons" uses the χ² upper-95% σ. Inputs: `depth/outputs/{blind_exposures,pre_calib,power_mc}.json`.

### E1 (from a): recency-corrected published forecast, the cheapest kill test
- **Estimand:** β_corr is the frozen primary (split-half IV, 2-yr rolling P10 growth, BA+year FE, 46 BAs × 2020–25, BA-cluster bootstrap B = 5000), with Y replaced by the annual mean daily-peak bias of DF/(1+m). Here m is the trailing median of the BA×hour relative error over days d−61…d−2, which is cutoff-safe and mirrors Note 3's "published, corrected".
- **H1:** β_corr < 0 (CI_hi < 0). The growth-linked peak bias is **not** a slow offset that the operator's own recent errors remove.
- **Kill:** CI_lo(β_corr) > −0.17 means "a 60-day self-correction removes the growth-linked slope". Wording: observed scale only. The paper then reports "correctable by recency correction" and the depth claim shrinks. Otherwise: PIVOT.
- **MDE:** 0.142 main / 0.169 cons. PASS at lines −0.17/−0.25. The original −0.125 line gave RESCOPE (×1.14/×1.36), so it was moved to −0.17. Critic should check.
  - Pre-period σ_corr = 0.362 vs σ_op = 0.763.
  - The difference Δβ = β_corr − β_op has MDE 0.335/0.379. KILL-UNDERPOWERED as a difference, so it is descriptive only.
- **Data:** already on box (EIA-930 2016–26H1, hashed in MANIFEST_amendment3). No download.
- **Cost:** about 0.015 CPU-h.

### E2 (c): monthly timing, same-year shock vs model lag
- **Estimand:**
  - Monthly panel: 45 BAs × 66 months (2020-07…2025-12).
  - Outcome Y_bm: monthly mean daily-peak bias.
  - Regressors: monthly YoY P10 growth at lags 0…6, each lag instrumented by the same lag built from the other day-parity (odd vs even days), averaged both ways.
  - Controls: BA + month FE; monthly ln(P99/P10) weather covariate.
  - Inference: BA-cluster bootstrap.
  - Two quantities: β₀ (contemporaneous) and L = Σβ₁…β₆.
- **Hypotheses:**
  - **H_lag** (model lag): L ≤ −0.10, i.e. bias still tracks growth from 1–6 months earlier.
  - **H_shock** (same-year shock): β₀ < 0 and L ≈ 0.
- **Kill lines:**
  - CI_lo(L) > −0.10 **kills model lag** (observed scale).
  - CI_hi(β₀) ≥ 0 **kills the monthly-timed reading** of the annual association.
- **MDE:** lag-sum L 0.093 main / 0.095 cons (PASS at 0.10); β₀ 0.048 (PASS).
  - Inputs: σ_month (2016–18) 2.015; within-SD of E 8.56 %/yr; first-stage cluster F 1951.
- **Validity caveat, confidence LOW–MEDIUM:**
  - The odd/even split reliability is 0.97 because both halves share the month's weather. The IV therefore does **not** remove weather noise common to both.
  - A temperature D-check is required: NOAA ISD-Lite HDD/CDD.
  - k was transferred from the annual panel.
- **Data:**
  - EIA-930 is on box.
  - NOAA ISD-Lite is free with no key. Verified download: `noaa-isd-pds.s3.amazonaws.com/isd-lite/data/2025/722590-03927-2025.gz`, HTTP 200, 57.9 kB, sha256 78a0565e…
  - About 650 station-years ≈ 40 MB. The station map can be reused from cardinalgrid/ba-load-forecast (Apache-2.0, repo reachable).
- **Cost:** about 0.03 CPU-h without ISD, about 0.08 CPU-h with ISD.
- **Not planned:** "BAs that disclose a model change". There is no public registry, and hunting operator notices is hand work with no screenable n.

### E3 (a): open peak forecaster, with vs without growth
- **Estimands:**
  - **a1 (skill):** Δ = 100·(1 − MAE_peak^{+growth}/MAE_peak^{base}), averaged over BAs, out of sample 2023–25 with rolling-origin monthly refits.
    - Base model: per BA×hour ridge on calendar, load at d−2/d−7, and ISD temperature (observed, so an oracle; flagged).
    - Growth-aware model adds trailing-365-day P10 growth and trailing level, cutoff-safe.
  - **a2:** β_IV of the base model's peak bias, i.e. does a growth-blind statistical model show the same slope?
- **H:** Δ > 0, larger in the top growth tercile.
- **Kill:** CI_hi(Δ) < 1.5% means the growth feature adds no meaningful peak skill.
- **MDE (a1):** 1.23% at an **assumed** cross-BA SD of 3 pp (PASS at 1.5) and 2.07% at 5 pp (KILL-UNDERPOWERED).
  - These are assumptions (LOW confidence). They must be replaced by a 2016–17 train / 2018 eval pre-period calibration before any prereg.
  - a2 as a difference from the operator slope is underpowered (as with E1's Δβ).
- **Data:** EIA-930 is on box; ISD-Lite as in E2. The Cardinal HRRR/NBM full replication is **out of scope**: very large archives, over budget.
- **Cost:** about 0.3 CPU-h.

### E4 (b): out-of-sample replication
- **EIA-930 2026 holdout:**
  - Data: downloaded `depth/data/EIA930_BALANCE_2026_Jul_Dec.csv`, sha256 70b0bb25…, covering 2026-07-01…11-18.
  - Estimand: 45-BA first difference 2025→2026 (Jan–Jun vs Jul–Oct halves), split-half IV.
  - Kill: CI_lo > −0.125.
  - **MDE 2.07 main / 2.42 cons; first-stage F 1.75. KILL-UNDERPOWERED.** A Q1/Q2 split of 2026H1 alone also fails (F 1.73).
  - Use: a descriptive sign check only. Re-screen when 2026 is complete and again with 2027.
- **ENTSO-E:**
  - It **needs a security token**: register, then email transparency@entsoe.eu (Transparency Platform guide and helpdesk page, opened). A keyless call returned HTTP 599.
  - **Not registered.** Doing so needs the user's sign-up, so it is the user's call.
  - With a token, about 35 zones × 6 yrs might reach MDE ≈ 0.3. This is an assumption, not screened.
- **ERCOT:**
  - NP3-565-CD "Seven-Day Load Forecast by Model and Weather Zone" is public on MIS for only about 7 days.
  - History via api.ercot.com is auth-gated (HTTP 302). Not used.
- **Cost:** about 0.005 CPU-h.

## 3. Ranking by information per CPU-h (cheapest kill test first)
1. **E1**: about 0.015 CPU-h, powered, data on box. It answers the reviewer's first objection (Note 3, Xie 2025, Chęć 2026).
2. **E2**: 0.03–0.08 CPU-h, powered for L. The only falsifiable mechanism test, but weather validity needs ISD.
3. **E3**: about 0.3 CPU-h. The MDE is assumption-based, so calibrate before prereg.
4. **E4**: cheap, but EIA-930 2026 is underpowered now and ENTSO-E is token-gated. Park until 2027 or a user decision on the token.

## 4. Confidence
- Gap still open: MEDIUM.
- E1 power: MEDIUM–HIGH.
- E2 power: MEDIUM, validity LOW–MEDIUM.
- E3 power: LOW.
- E4 verdict: HIGH (underpowered).

## 5. Cost of this plan
About 0.007 CPU-h (blind_exposures 9.1 s, pre_calib 3.9 s, power_mc 5.0 s, power_screen about 3 s). Peak RSS 761 MB. nice 19, 1 core, no cpu.lock, $0.

## 6. Critic depth review (REVIEW_PLAN_DEPTH.md): status and TODO (added 2026-11-19 10:31 EST)
- **E1:** PREREG written in `depth/E1_PREREG.md` (B1–B4 in). Awaiting Critic; CRITIC_CLEARED_E1 is not created. The B1 shuffle SE (0.0155; conservative 0.0466) replaces the k = 3.95 transfer above, and the E1 MDE is now 0.043 / 0.130.
- **E2 (REVISE), TODO, not started:**
  1. Put YoY ΔHDD/ΔCDD from ISD-Lite in the primary as a control, with the station map frozen before outcomes; ln(P99/P10) becomes a sensitivity.
  2. Use BA × calendar-month FE.
  3. Report the lag-0 vs lag-1–6 exposure correlation and the MC joint (β₀, L) correlation. Restate power as P(design separates H_shock from H_lag) per scenario.
  4. Use a shuffle-null SE on the monthly panel (no k transfer), with block or BA-cluster inference.
  5. State the D8 prior (−0.058 [−0.199, +0.104]): H_lag starts disfavoured, so reconciling text is needed if L ≤ −0.10.
  6. Add the Note 1 erratum sensitivity, as in E1 B3.
- **E3 (NOT READY), TODO:**
  - Run the 2016–17 train / 2018 eval calibration and send the realized SD.
  - Label every skill number "oracle-weather".
  - Only the growth-aware vs growth-blind comparison is valid; neither model may be presented as a real-world forecaster.
  - Add a LEAR-type post-processed baseline for the venue framing.
- **E4 (PARK):** EIA-930 2026 is a descriptive sign check only, never "replication". ENTSO-E needs registration plus an email to transparency@entsoe.eu, which is outside contact: not done, and it needs the user's approval.
- **Cross-cutting:**
  - Re-check Cardinal Note 6 before any outside use.
  - Fix the hard-coded R path in the frozen primary scripts for open code. The new E1 code already uses relative paths.
