# SCREEN — ba_peak_bias_growth (Energy Systems own-field bet, 2026-11-19)

Status: **SCREEN ONLY.** No PREREG, no hash, no outcome computed. Written 2026-11-19 07:21 ET.
Owner: Energy Systems. Budget class: own-field bet (~2.5%), $0, nice 19, 1 core, <1 GB RAM, cpu.lock not touched.
Env note: `/workspace/venv/bin/python` is **missing** on the box (lost in restore?). Used `/usr/bin/python3` (numpy 2.5.5, scipy 1.18.1, pandas 2.3.3).

## 0. Candidates and prior-art check (done FIRST, 2025–26 sources)
Ranked by impact (people × benefit) × feasibility. All sources below were opened this session.

| # | Candidate (fresh release / named gap) | Prior-art verdict | Key URLs |
|---|---|---|---|
| A | EIA-930 BA day-ahead forecasts vs a cheap public-data forecaster (2025–26 data) | **KILLED — done.** Cardinal Grid open forecaster: 43 BAs, 2023–25, 2.41% vs 3.16% daily error; most of the margin is a definition offset (2.19% after removing it). A 2026 OSF prereg covers extreme-weather skill on 40 BAs. | https://cardinalgrid.com/forecaster ; https://doi.org/10.17605/osf.io/pkf98 ; https://doi.org/10.5281/zenodo.22883589 |
| B | EIA-860M (Sep 2026 release) planned-online-date realization / slip | **KILLED — done.** eia860m-slip follows the January plans for 2017–2025 (62.3% delivered; split by stage and technology) and scores 2025. SynMax and Sunsight publish month-to-month 2026 slip reviews. | https://github.com/munimtechnologies/eia860m-slip/blob/main/docs/annual-flows.md ; https://blog.synmax.com/vulcan/september-860-review-nc ; https://www.eia.gov/electricity/data/eia860m/ |
| C | ERCOT RTC+B (live 2025-12-05): AS/energy cost change pre vs post | **KILLED — done (and pre/post is confounded).** Yes Energy has a 6-month pre/post on SPPs, DART and AS MCPCs. ERCOT has a commercial update and the 2026 ORDC/ASDC biennial report. Tyba covers H1-2026 storage revenue. | https://www.yesenergy.com/blog/6-months-in-review-ercot-rtcb ; https://www.ercot.com/files/docs/2026/04/13/11-Commercial-Markets-Update.pdf ; https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf |
| (also quickly screened) | ERCOT large-load realization (approved vs energized) | KILLED — done: ERCOT 2025 LTLF factors (49.8%, 55.4%, 180 days); Kardashev Labs tracker; Pallara; Open Factory. It also overlaps i6. | https://www.ercot.com/files/docs/2025/04/08/ERCOT-2025-Long-Term-Load-Forecast-Report.pdf ; https://large-load-tracker.kardashevlabs.org/ ; https://research.pallara.xyz/articles/the-ercot-queue-is-not-a-construction-schedule |
| (also quickly screened) | CAISO EDAM (live 2026-05-01) price convergence and transfers | KILLED — CAISO publishes monthly EDAM performance reports (May–Sep 2026) and DMM updates. | https://www.caiso.com/documents/monthly-extended-day-ahead-market-edam-performance-report-for-may-2026.pdf |
| **D (chosen)** | **Mechanism test of the growing peak-hour under-forecast that a 2026 paper names but leaves open.** Cardinal Grid Note 1 (Zenodo, v1.3, 2026-09-21; saved at `priorart/cg_note01.pdf`, txt l.~300): "the share has risen through the period of rapid large-load growth. **The mechanism is not identified here; candidate explanations include structural load growth outpacing model updates and asymmetric loss functions**." | **SURVIVES (confidence MED).** No cross-BA test of growth against bias change was found. thetrading.tools only speculates that persistent bias is "the footprint of structural growth", works at fleet level, and says it "cannot rank individual utilities". Adjacent risk: Cardinal Grid plans a Nov 2026 note, "Step loads: detecting data-center-scale structural breaks in ERCOT and PJM zonal load". That is break detection, not this estimand, but it could close the gap soon. SSRN 7411248 covers long-horizon planning forecasts, a different estimand. arXiv 2610.14264 is a framework/spectral paper with no overlap. | https://doi.org/10.5281/zenodo.22883589 ; https://cardinalgrid.com/notes ; https://www.thetrading.tools/forecast-accuracy ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7411248 ; https://arxiv.org/abs/2610.14264 |

Impact × feasibility of D:
- **Impact:** day-ahead forecasts set unit commitment and reserves. A growth-driven peak under-forecast lands where load growth is fastest (ERCOT, the Southwest, data-center BAs), and it has a cheap fix (trend or level re-anchoring). If the mechanism is ruled out, attention moves to the loss-function / operating-practice explanation. People: every customer of the 49 BAs.
- **Feasibility:** HIGH. Public EIA-930 data, all on the box, and seconds of CPU.

## 1. Back-of-envelope (15 min)
- **Exposure, outcome-blind:** annualized growth of each BA's P10 hourly demand, as a base-load proxy for flat large loads, from 2019 to Jul 2025–Jun 2026. Across the 49 eligible BAs: mean +1.23 %/yr, SD 2.23, range −3.18 (WALC) to +7.69 (WACM); ERCO +4.66, AZPS +5.62.
- **Mechanism arithmetic (ASSUMPTION, a level-lag model):** a forecaster whose load level adapts with lag L years under-forecasts by about g·L. For g = 4.7 %/yr (ERCOT):
  - L = 1 month (typical autoregressive inputs) → about 0.4 pp
  - L = 6 months (annual re-fit, no level term) → about 2.3 pp
  
  The slope β of Δbias on g is therefore about −L, with a plausible range of −0.08 to −0.5. Context (Cardinal Note 1): demand-weighted MAPE is 3.56%, and the peak is under-forecast on 59% of BA-days.
- **Implication:** only a slope of roughly −0.3 to −0.5 or steeper would make growth a *material* cause. The smaller, autoregressive-lag version is likely below what 49 BAs can resolve.

## 2. Exact estimand, metric, baseline, hypothesis (draft; to be frozen in a PREREG only if cleared)
- **Units:** BAs in EIA-930 BALANCE files with at least 80% of hours having plausible D and DF (D>0, DF>0, 0.5·D<DF<2·D) in BOTH windows: pre = calendar 2019, post = 2025-07-01..2026-06-30. n = **49** of 68.
- **Outcome Y_b:** post-minus-pre change in the mean daily-peak relative bias, 100·(max_h DF − max_h D)/max_h D, in pp. Days need ≥20 valid hours. This is a daily-max-to-daily-max metric, so it is immune to the documented 1-hour label shifts (PJM DF since 2019-02; CAISO D since 2022-06).
- **Exposure X_b:** 100·ln(P10_post/P10_pre)/6.5, in %/yr, from reported D.
- **Primary estimand:** the OLS slope β of Y on X, unweighted, with a pairs bootstrap over BAs (B = 5000, seed 20261116). Units are pp of peak bias per %/yr of base-load growth.
- **Strongest cheap baseline:** common drift (β = 0). Every BA drifts alike, which is the "asymmetric loss / fleet-wide practice" alternative the paper names. Secondary competitor: a peak-weather proxy, Δln(P99/P10). Growth must keep its slope with this as a covariate (decisive downgrade-only).
- **Falsifiable hypothesis H1:** β ≤ −δ. BAs with faster structural growth acquired more negative peak bias.
- **Draft rule (δ = 0.40 after rescope; see §3):**
  - GO if CI_hi < 0 AND β̂ ≤ −δ.
  - KILL if CI_lo > −δ, meaning growth explains less than 0.40 pp per %/yr (less than about 1.9 pp for an ERCOT-like 4.7 %/yr BA).
  - Otherwise PIVOT.
  - Decisive downgrade-only checks: (i) drop the top-3 leverage BAs; (ii) Theil–Sen sign; (iii) peak-weather covariate; (iv) **trough-hour placebo/mechanism check** — flat loads predict the same-sign shift in daily-MIN bias, while weather predicts a peak-only shift; (v) exclude BAs with a BA-boundary or market-membership change in the window (e.g. SPP RTO West, Apr 2026 — ASSUMPTION, list to be frozen from EIA-930 reference tables).
- **How it could pass for the wrong reason:**
  - BA boundary or reporting changes that move P10 and bias together.
  - Behind-the-meter solar lowering midday load (P10 is mostly night, but check).
  - Hot-Southwest BAs being both high-growth and weather-surprised in 2025–26 (covered by the covariate and the trough placebo).
  - DF definition-offset changes (Cardinal: fixed offsets cancel in a change score, but a change in the offset does not).

## 3. Power screen (tools/power_screen.py, exact estimand β, seed 20261116) — outcome-blind
Inputs (`outputs/screen_inputs.json`, `outputs/se_sim.json`):
- n = 49; SD_X = 2.229 %/yr.
- σ_Y is calibrated only on the PRE-period 2016→2018 change in the same bias metric: SD 1.433 pp (robust 1.068). No 2019 or 2025–26 bias was computed. Point values were not saved; only the SD was.
- Noise scenarios:
  - stationary noise: σ_Y = 1.43
  - random-walk scaling to 6.5 years: ×√3.25 → 2.58 (ASSUMPTION)
- SE(β) from a pairs bootstrap on synthetic noise over the real X:

| Scenario | SE(β) | MDE = 2.8·SE | 1.96·SE | Verdict vs δ = 0.25 | vs δ = 0.40 |
|---|---|---|---|---|---|
| σ 1.43, normal | 0.096 | 0.269 | 0.188 | RESCOPE (1.08×) | PASS |
| σ 1.43, heteroskedastic ∝ leverage | 0.130 | 0.364 | 0.255 | RESCOPE (1.46×) | PASS |
| σ 2.58, normal (random walk) | 0.169 | 0.473 | 0.331 | RESCOPE (1.89×) | FAIL (1.18×; KILL half-width 0.33 < 0.40 OK) |
| σ 2.58, heteroskedastic | 0.253 | 0.708 | 0.496 | KILL-UNDERPOWERED (2.83×) | FAIL |

- **Concentration of X leverage:** top1 0.175, top5 0.554, top10 0.769, Kish n_eff 12.4. No unit exceeds 20%, so leave-top-k is not decisive by rule. Top10 > 25% means **bootstrap SE required** (done). The rule still has a drop-top-3 downgrade.
- **Operating characteristics of the draft rule** (`outputs/oc_rule.txt`, δ = 0.40):
  - P(GO | β = 0) ≤ 0.02 in all scenarios.
  - P(KILL | β = 0) = 0.99 / 0.87 / 0.66 / 0.35 for SE 0.096 / 0.13 / 0.169 / 0.253.
  - P(GO | β = −0.5) = 0.85 / 0.78 / 0.72 / 0.51.
- **VERDICT: RESCOPE** (δ 0.25 → 0.40, factor 1.6 ≤ 2×; Critic sign-off needed). It passes under calibrated stationary noise, with or without heteroskedasticity, and fails under random-walk noise. A δ of 0.40 can only detect the strong-lag (about 5-month) version of the mechanism. **The weak autoregressive-lag version (β ≈ −0.1) is not testable with 49 BAs.** A KILL would bound growth-driven peak bias, not rule out the mechanism.
- **Alternative rescope to screen before any PREREG:** a BA×year panel (2019–2026, BA fixed effects, cluster bootstrap by BA). This roughly 6× the variation in X but adds autocorrelation; it has not been screened.

## 4. Data availability (downloaded 2026-11-19 ~07:16 ET; HTTP 200)
- **Source:** https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_<yyyy>_<Jan_Jun|Jul_Dec>.csv (public, no key).
- **Downloaded today:**
  - 2026_Jan_Jun (47,106,615 B): the fresh release.
  - 2025_Jul_Dec, 2019_Jan_Jun, 2019_Jul_Dec: these three are byte-identical to the i6 copies of 2026-11-18, so no EIA revision happened in between.
- **Symlinked from i6** (downloaded 2026-11-18 from the same URLs): 2016–2018. sha256 values are in `outputs/sha256_data.txt`:
```
c4ee108252941b43117f6284bd2aa0d7f9a27cfdc9089ff4e2ba66d553b9beec  EIA930_BALANCE_2026_Jan_Jun.csv
1146158b972439db7c7f4cc7d0491e07644ddbf244d03b8ecb44cb2c833d10f1  EIA930_BALANCE_2025_Jul_Dec.csv
02548d6bc49f3cffba1e66eb83a42e1d40194b1301f0f872baf2945e615af1b0  EIA930_BALANCE_2019_Jan_Jun.csv
5ec5c85be997c6c56bdcf42be3443a4bb6eb0851d704065c11c02eac0d3c48d1  EIA930_BALANCE_2019_Jul_Dec.csv
19e19e0becf86e9d3984d2e4199e8a77a33671a9cc27967562d383473a85cd10  EIA930_BALANCE_2016_Jan_Jun.csv
9c5f376580ac794450d117e371e2694fbe6d53f75eacdf67e8ebe943b2003e5a  EIA930_BALANCE_2016_Jul_Dec.csv
d8435a41ee74b7fa234014e3c749eb278fca86fc8dfcc3348a8f0a1607fda296  EIA930_BALANCE_2018_Jan_Jun.csv
fadc93f9b574c2460594bc98e7c39014c942233eb1447455cb62c9b0a1a63fc1  EIA930_BALANCE_2018_Jul_Dec.csv
988c75702c14d8ce4868bcbe278b54c22726367aff4910a75efe702f66a4071c  priorart/cg_note01.pdf
```
- **Vintage risk:** EIA revises D for about 30 days, and DF is not revised (Cardinal Note 1). The post window ends 2026-06-30, well past the revision window. Hashes are frozen above.

## 5. What has been seen (for the PREREG "already seen" section)
- **Seen:** the exposure X for all 49 BAs, the eligibility coverage, and the SD of the 2016→2018 change in peak bias. Also the published Cardinal figures (MAPE 3.56%; 59% of peak BA-days under-forecast; PJM and CAISO hour shifts).
- **Not seen:** any 2019 or 2025–26 bias value, Y, or β.

## 6. Cost
CPU about 15 s total (screen_blind 3.8 s, se_sim 3.4 s, plus misc) ≈ **0.004 CPU-h**; wall time about 13 min. Peak RSS 444 MB.

## Files
- `code/screen_blind.py`, `code/se_sim.py`, `code/oc_rule.py`
- `outputs/screen_inputs.json`, `outputs/se_sim.json`, `outputs/power_screen_out.txt`, `outputs/oc_rule.txt`, `outputs/sha256_data.txt`, `outputs/screen_run.log`
- `priorart/`

## 7. PANEL RESCOPE (added 2026-11-19 07:23–07:27 ET, per Lead Innovator: no upward δ; outcome-blind)
The cross-section δ = 0.40 rescope is **withdrawn**: 0.40 sits at the top of the plausible range, and the accumulated-noise case stays underpowered. Replaced by a BA×year panel at **δ = 0.25**.
- **Estimand:** the within-BA slope β of the annual daily-peak bias Y_bt (pp) on annual P10 growth X_bt (%/yr), with BA and year FE, over a balanced 46 BAs × 2020–2025 (T = 6). CI from a BA-cluster bootstrap. Full definition in README.md PREREG §4.
- **Exposure (allowed):** raw SD 4.15; within-SD 3.49 %/yr; within AR(1) −0.14, which suggests weather noise in X with attenuation λ ≈ 0.72 (ASSUMPTION). Leverage: top1 0.159, top5 0.462, top10 0.665, Kish n_eff 16.3 (bootstrap SE used).
- **Noise (pre-2019 only):** two-way FE residual SD of the annual peak bias, 2016–2018, 46 BAs × 3 years → σ = 0.784 pp (95% upper 0.919; robust 0.575). No bias value for 2019 or later was computed.
- **SE(β):** the larger of the median cluster-bootstrap SD and the Monte Carlo SD over 200×300 synthetic-noise draws on the real X (`outputs/panel_se_sim.json`).

| Scenario | SE | MDE (2.8·SE) | tools/power_screen.py at δ = 0.25 |
|---|---|---|---|
| Main: σ 0.784, iid | 0.0160 | **0.045** | PASS |
| Conservative: σ 0.919, AR(1) 0.5, heteroskedastic ∝ leverage | 0.0259 | **0.073** | PASS |
| Extra: σ 0.919, ρ 0.8, heteroskedastic | 0.0183 | 0.051 | — |
| Stress: 2× conservative σ (ASSUMPTION; storm years) | 0.0518 | 0.145 | PASS |

- **Operating characteristics of the registered rule** (GO: CI_hi < 0 and β̂ ≤ −0.25; KILL: CI_lo > −0.125; `outputs/panel_oc_rule.txt`):
  - At the conservative SE: P(GO | 0) = 0.000, P(KILL | 0) = 0.998, P(GO | −0.35) = 1.000, P(KILL | −0.125) = 0.025.
  - At the stress SE: P(KILL | 0) = 0.675.
- **VERDICT (panel): PASS → GO to PREREG** at δ = 0.25. MDE ≤ 0.25 under both the main and the conservative assumptions, so no δ flag.
- **Disclosed caveat:** attenuation from weather noise in X makes GO conservative. A true −0.25 may read as about −0.18 → PIVOT. KILL is protected by the δ/2 guard and D5/D8.
- **PREREG:** README.md, slice sha256 **dd04f8ed097b52cacfbd87e5fc5b20d6cefe9e5e035815d442933dfa1f20c738** (`code/verify_prereg_hash.py` → OK). decide(): `code/decide.py`; 19 tests in `tests/test_decide.py`, all passing, including end-to-end synthetic GO and KILL through bootstrap + guards.
- **Added data** (symlinks to the i6 copies of 2026-11-18): BALANCE 2020–2024 and 2025 Jan–Jun. 2025 Jan–Jun was re-downloaded today and is byte-identical (sha256 fac4bb99…). All hashes are in `outputs/sha256_data.txt`.
- **Cost of this step:** about 16 s CPU (panel_screen_blind 8.6 s, panel_se_sim 6.9 s, tests 0.4 s).

## 8. Box issues
- **`/workspace/venv/bin/python` does not exist** (checked 2026-11-19 07:12 ET; `/workspace/` holds only venv_i10, venv_plot, venv_tsfm). It was probably lost in the 2026-11-18 ~6:16 PM ET box restore (see LESSONS). All work here used `/usr/bin/python3` (numpy 2.5.5, scipy 1.18.1, pandas 2.3.3), and run_outcomes.py runs under it too. The agents' standing instructions still name /workspace/venv; they need updating, or the venv needs rebuilding from pinned requirements (Engineer).
- `/usr/bin/time` and `file` are not installed. CPU was measured with Python's `resource` module.

## 9. EIV RESCOPE (2026-11-19 07:33–07:39 ET; outcome-blind; adopted in README Amendment 2)
- **Problem:** the v0 exposure has split-half reliability 0.454. Under the v0 OLS primary, a true β = −0.25 reads as about −0.115, inside the KILL region (P(KILL | −0.25) ≈ 0.08–0.09).
- **Options screened** (full table in README Amendment 2 and `outputs/eiv_screen.json`):
  - split-half IV on single-year P10, P25, mean and shoulder-month P10, and on their 2-year rolling versions;
  - OLS on each exposure.
- **Qualifying bar:** cluster first-stage F ≥ 10, conservative MDE ≤ 0.25, and a true −0.25 read outside the KILL region.
- **Qualify:**
  - P10 single-year IV: F 10.6 (marginal); MDE 0.116 / 0.171.
  - **P10 2-year rolling IV: F 138 / 69.7 (conventional / cluster); MDE 0.078 / 0.168; reads −0.245** ← adopted.
  - P25 rolling IV: F 61.1; MDE 0.201.
  - Shoulder P10 rolling IV: F 15.4; MDE 0.181.
- **Fail:** mean-D variants (F ≤ 3.4), single-year P25 (F 7.6) and shoulder single-year (F 3.6).
- **Rolling P10 reliability:** split-half r 0.618, SB 0.764.
- **power_screen.py at δ = 0.25:** PASS (MDE 0.078 main / 0.167 conservative).
- **Operating characteristics, full rule** (`outputs/eiv_oc.json`; upper bound):
  - P(KILL | −0.25) = 0.00 in both scenarios.
  - P(GO | 0) = 0.00.
  - P(KILL | 0) = 0.58 main / 0.21 conservative: KILL power is low.
- **VERDICT: PASS → Amendment 2 adopted.** Hash ab22319951457c33d754f8328b2443b32f46038d33bb820be0e74bd68fcbf952.
- **Cost of this step:** about 195 s CPU.
