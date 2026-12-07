# Number check — ba_peak_bias_growth note

Internal note, 19 November 2026. Last updated 22 November 2026, 6:34 PM ET (America/New_York).
Authority for estimates in the results and
limitations sections is `outputs/results.json` (official) or
`outputs/results_shuffle.json` (null), unless a row says otherwise.
Addendum E1 numbers are tagged to `depth/outputs/e1_results.json`. Rounded
table claims use standard three-decimal rounding of the JSON value; the
verbatim headline and the frozen allowed wording use Critic's coarser
two-decimal forms. Year-FE cells are rounded to two decimals, matching
`RESULTS.md` and the JSON.

**Headline used verbatim** (Critic safe one-line claim, `REVIEW_RESULT.md` and
`RESULTS.md`):

> Across 46 US balancing authorities in 2020–25, years when a BA's base-load (10th-percentile) demand grew faster than its own norm saw more negative day-ahead peak forecast bias: about −0.3 pp per %/yr of growth (split-half IV, 95% CI −0.56 to −0.14; half-matched check −0.22). It is an association that does not explain the fleet-wide rise or identify a mechanism.

**Allowed wording used** (RESULTS.md, frozen): BA-specific acceleration of
contemporaneous base-load growth is associated with more negative day-ahead
peak bias; observed within-BA slope about −0.2 to −0.3 pp per %/yr of 2-year
base-load growth (split-half IV −0.31 [−0.56, −0.14]; half-matched D9 −0.22
[−0.40, −0.08]); IV corrects half-independent noise only; year FE absorb the
fleet-wide trend; the result does not explain the fleet-wide rise and does
not test the BA-specific part of the asymmetric-loss alternative.

**Don't-say list.** The body does not claim "structural growth", "model-update
lag", or any mechanism of its own; the Cardinal Grid candidates are quoted
once, attributed, and immediately followed by "This note does not claim
either mechanism." It does not quote the magnitude as "≥ 0.25" (the
LOW–MEDIUM confidence line uses Critic's required "|β| ≥ 0.25" phrasing and
then quotes about −0.2 to −0.3). It does not compute or quote shares of the
fleet trend, causal "drives" language, data-center causation, or "true slope
= −0.31."

**Required limitations present:** D8 lagged-exposure null −0.058 [−0.199,
+0.104]; shared within-year demand-shock alternative; year effects 2023–25
(−0.78, −1.16, −0.67 pp) remaining, with the τ vs β·Ē table labelled
descriptive only; |β| ≥ 0.25 at LOW–MEDIUM, quoted as about −0.2 to −0.3;
P10 unverified proxy, not checked against any load registry; hard-coded path
replication caveat. The stale RESULTS.md line 17 ("Provisional until Critic's
result review") was not carried into the note.

**Citations.** Only `priorart/cg_note01.pdf` (and its text extract
`priorart/cg_note01.txt`) was cited. Title, author, "Cardinal Grid Notes,
No. 1", printed DOI 10.5281/zenodo.22883589, and the 21 September 2026 PDF
date (CreationDate and erratum date) were read from that file. The note's
version string "v1.3" appears in README/SCREEN but was **not found** in the
opened PDF, so the bibliography does not claim a version. Benchmark figures
quoted from that note are the error at the hour of actual daily peak demand
(ε_peak), 1 July 2015–10 September 2026, 42 ranking-eligible BAs — not this
study's daily-max-versus-daily-max metric. The arXiv HTML in `priorart/` was
opened and not cited (no overlap with this estimand).

## Conflicts and flags

1. **Stale RESULTS.md line 17.** "Provisional until Critic's result review" is
   obsolete (`REVIEW_RESULT.md` accepts GO as an association only;
   `CRITIC_CLEARED` is present). Not used in the note.
2. **D7b CI lower end, RESULTS vs JSON.** `RESULTS.md` table writes
   [−0.566, −0.126]. JSON `checks.D7b_iv_h1_by_h2` is
   −0.302415013513015, **−0.5654631662000986**, −0.12558748153127688.
   Three-decimal rounding of the JSON lower end is **−0.565**, not −0.566.
   The note uses −0.565. (`REVIEW_RESULT.md` does not restate this cell.)
3. **Run-time figures, RESULTS vs JSON (not in the note).** RESULTS.md lists
   official 17.1 CPU-s / 33.8 s wall and shuffle 13.4 CPU-s / 14.5 s wall.
   JSON has official `cpu_s` 15.469… / `wall_s` 15.599… and shuffle
   13.099… / 13.108…. Omitted from the note.
4. **Cardinal Grid DOI hyperlink vs printed DOI.** The visible title-page DOI
   is 10.5281/zenodo.22883589 (pdftotext of `priorart/cg_note01.pdf`). PDF
   URI annotations also contain `10.5281/zenodo.22697386`. The note cites
   the printed title-page DOI only.
5. **Headline / allowed-wording rounding** is coarser than the tables
   (e.g. −0.31 [−0.56, −0.14] vs −0.312 [−0.557, −0.136]; D9 −0.22
   [−0.40, −0.08] vs −0.220 [−0.400, −0.082]). Both are shown; both match
   JSON under their stated rounding.
6. Agent names and process narrative are omitted from the note body.

## Claim table

| Claim | Source file | Field | Exact value | Status |
|---|---|---|---|---|
| official call GO; final_call GO | `outputs/results.json` | `call`, `final_call` | `GO`, `GO` | **MATCH** |
| reason "all guards pass" | `outputs/results.json` | `reasons` | `["all guards pass"]` | **MATCH** |
| shuffle_call PIVOT | `outputs/results.json` | `shuffle_call` | `PIVOT` | **MATCH** |
| n_ba 46; dropped none | `outputs/results.json` | `n_ba`, `dropped` | `46`, `[]` | **MATCH** |
| n_ba_D9 44 | `outputs/results.json` | `n_ba_D9` | `44` | **MATCH** |
| first-stage min cluster F 69.7 (gate ≥ 10) | `outputs/results.json` / README A2 | `first_stage_F_cluster_min` | `69.7096103892976` | **MATCH** — 69.7; gate is from the pre-register, not a JSON field |
| primary −0.312 [−0.557, −0.136]; 0 skipped | `outputs/results.json` | `primary` | `-0.3116029047065561, -0.5569729352376483, -0.136257565889079, 0` | **MATCH** |
| headline about −0.3; CI −0.56 to −0.14; D9 −0.22 | `outputs/results.json` | `primary`, `checks.D9_crossfit_iv` (2-decimal) | primary `-0.3116…, -0.5570…, -0.1363…`; D9 `-0.2200…` | **MATCH** — verbatim Critic rounding |
| allowed wording −0.31 [−0.56, −0.14]; D9 −0.22 [−0.40, −0.08] | `outputs/results.json` | same, 2-decimal | D9 CI `-0.39991265, -0.08172895` → [−0.40, −0.08] | **MATCH** |
| D1 −0.432 [−0.688, −0.190] | `outputs/results.json` | `checks.D1_drop_top3_leverage` | `-0.43186122, -0.68813482, -0.19026345, 0` | **MATCH** |
| D2 −0.390 [−0.776, −0.135] | `outputs/results.json` | `checks.D2_drop_2020_2021` | `-0.39008824, -0.77606070, -0.13506077, 0` | **MATCH** |
| D3 −0.348 [−0.575, −0.167] | `outputs/results.json` | `checks.D3_weather_covariate` | `-0.34787225, -0.57492087, -0.16694051, 0` | **MATCH** |
| D4 −0.406 [−0.752, −0.148] | `outputs/results.json` | `checks.D4_trough_mechanism` | `-0.40553504, -0.75227298, -0.14824244, 0` | **MATCH** |
| D5 −0.326 [−0.706, −0.140] | `outputs/results.json` | `checks.D5_single_year_iv` | `-0.32611452, -0.70623485, -0.14036570, 0` | **MATCH** |
| D6 −0.281 [−0.520, −0.096] | `outputs/results.json` | `checks.D6_drop_boundary_flagged` | `-0.28055735, -0.51957831, -0.09641167, 0` | **MATCH** |
| D7a −0.321 [−0.582, −0.121] | `outputs/results.json` | `checks.D7a_iv_h2_by_h1` | `-0.32079080, -0.58217908, -0.12070468, 0` | **MATCH** |
| D7b −0.302 [−0.565, −0.126] | `outputs/results.json` | `checks.D7b_iv_h1_by_h2` | `-0.30241501, -0.56546317, -0.12558748, 0` | **MATCH** — note uses JSON −0.565, not RESULTS −0.566 |
| D8 −0.058 [−0.199, +0.104]; 0 skipped | `outputs/results.json` | `checks.D8_lagged_exposure` and `D8_ci` | `-0.05792222, -0.19906782, 0.10350896, 0` | **MATCH** |
| D9 −0.220 [−0.400, −0.082] | `outputs/results.json` | `checks.D9_crossfit_iv` | `-0.22001200, -0.39991265, -0.08172895, 0` | **MATCH** |
| all official skipped_draws = 0 | `outputs/results.json` | `skipped_draws` | all 11 keys 0 | **MATCH** |
| OLS single-year −0.150 [−0.239, −0.064] | `outputs/results.json` | `descriptive["ols_single_year_full_p10 (v0 primary)"]` | `-0.14952679, -0.23887258, -0.06404305, 0` | **MATCH** |
| OLS rolling −0.237 [−0.404, −0.103] | `outputs/results.json` | `descriptive.ols_roll2_avg_halves` | `-0.23733946, -0.40366354, -0.10285287, 0` | **MATCH** |
| OLS +2026H1 −0.128 [−0.217, −0.034]; 45 BAs | `outputs/results.json` | `descriptive.ols_single_year_with_2026H1`, `n_2026H1` | `-0.12791447, -0.21720931, -0.03418882, 0`; `45` | **MATCH** |
| OLS/IV ratios 0.48 and 0.76 | `outputs/results.json` (computed) | `ols_est / primary_est` | `0.47986326`, `0.76167282` | **MATCH** — derived from JSON |
| year FE τ rel. 2020: 0, −0.42, −0.01, −0.78, −1.16, −0.67 | `outputs/results.json` | `year_fe_vs_betaXbar.tau_rel_2020` | `0.0, -0.41657540, -0.00603565, -0.78080094, -1.15583125, -0.66772206` | **MATCH** |
| β_IV·(Ē_t−Ē_2020): 0, −0.56, −1.08, −0.41, −0.32, −0.66 | `outputs/results.json` | `year_fe_vs_betaXbar.beta_iv_x_mean_rel_2020` | `-0.0, -0.55700542, -1.08019382, -0.41411271, -0.32332868, -0.65674764` | **MATCH** |
| shuffle β̂ +0.002 [−0.072, +0.068]; call PIVOT | `outputs/results_shuffle.json` | `primary`, `call`, `final_call` | `0.00190272, -0.07159248, 0.06829572, 0`; `PIVOT` | **MATCH** |
| shuffle KILL downgraded by D8 CI_lo −0.168 | `outputs/results_shuffle.json` | `reasons`, `checks.D8_lagged_exposure` | reasons include `D8_lagged_exposure:ci_lo<=-0.125`; lo `-0.16750175` | **MATCH** |
| shuffle D8 −0.079 [−0.168, +0.000] | `outputs/results_shuffle.json` | `checks.D8_lagged_exposure` | `-0.07850564, -0.16750175, 0.00026839, 0` | **MATCH** |
| all 10 shuffled checks cover 0 | `outputs/results_shuffle.json` | `checks.*` | each `ci_lo ≤ 0 ≤ ci_hi` | **MATCH** |
| B = 5000, seed 20261119 | README.md (PREREG / A2) | pre-register; not a JSON field | 5000, 20261119 | **MATCH** — logged as non-JSON (PREREG) |
| eligibility 80% hours; ≥300 days, ≥20 valid hours; years 2019–2025 / 2020–2025 | README.md PREREG §§3–4 | panel rules | as written | **MATCH** — logged as non-JSON (PREREG) |
| D1 BAs WALC, AECI, SC; D6 DOPD, SC, WALC | README.md A2; `code/run_outcomes.py` | `TOP3_LEV` and D6 list | WALC, AECI, SC; DOPD, SC, WALC | **MATCH** — logged as non-JSON (PREREG/code) |
| within-BA SD of E (avg of halves) 2.43 %/yr | `outputs/eiv_exposures.npz` | `p10_roll2\|h1`, `p10_roll2\|h2` average, two-way within SD | `2.4285947779741015` | **MATCH** — logged as non-JSON (exposures file); agrees with RESULTS.md |
| one within-SD ≈ −0.76 pp | `eiv_exposures.npz` × `results.json` primary | `beta * within_sd` | `-0.7567571871719038` | **MATCH** — logged as non-JSON (computed) |
| ERCO E 1.6–1.8 %/yr (2020–21) to 4.7–6.4 %/yr (2022–25) | `outputs/eiv_exposures.npz` | ERCO row of half-averaged `p10_roll2`, years 2020–25 | `1.584, 1.797, 6.208, 6.429, 4.699, 5.863` | **MATCH** — logged as non-JSON (exposures file); range of 2022–25 is 4.7–6.4 |
| SB reliability 0.454 (single-year P10) | `outputs/x_split_half.json` (also `eiv_screen.json` `p10`) | `spearman_brown` | `0.45422962290047636` | **MATCH** — logged as non-JSON (screen/split-half files) |
| SB reliability 0.764 (2-year rolling P10) | `outputs/eiv_screen.json` | `p10_roll2.spearman_brown` | `0.7635434473575826` | **MATCH** — logged as non-JSON (screen file) |
| CG peak-hour under-forecast on 59% of eligible BA-days; 42 eligible BAs | `priorart/cg_note01.pdf` (opened) | abstract / Table I | 59%; 42 eligible for ranking; period 1 July 2015–10 September 2026 | **MATCH** — logged as non-JSON (opened CG note). **Measures** error at the hour of actual daily peak, not this study's max-vs-max bias |
| share increased since 2019 and exceeded 60% every year from 2023 | `priorart/cg_note01.pdf` §IV.C | peak-hour bias paragraph | "increased since 2019 and exceeded 60% in every year from 2023" | **MATCH** — same peak-hour metric as above |
| tectonic 0.17.0; $0 | build log / this write-up | engine version; no paid tools | tectonic 0.17.0 at `/usr/local/bin/tectonic` | **MATCH** — logged as non-JSON (build) |


## Addendum E1

**E1 headline used verbatim** (Critic safe line, `depth/REVIEW_RESULT_E1.md`):

> Across 45 US balancing authorities in 2020–25, correcting each BA's published day-ahead forecast by its own median error over the previous 60 days left no detectable link between base-load growth and peak forecast bias (slope −0.002 pp per %/yr, 95% CI −0.05 to +0.05, against −0.32 uncorrected on the same BAs). The growth-linked bias in published forecasts is removable by a simple recency correction; no mechanism is identified.

**Wording.** The addendum says "no slope steeper than about −0.05 remains" and never "no bias remains" or "no growth-linked bias remains." Δβ is labelled descriptive only and is not presented as a share. E1 is KILL, not GO. No mechanism is claimed. The frozen `WORDING_E1` sentences about "roughly half or more" / "about half the accepted −0.312" were **not** used, because Critic forbade quoting a share removed.

**Note 3 status.** The 60-day baseline was originally cited from the opened Markdown copy at `depth/priorart/cg_note3_README.md` (title *An open day-ahead load forecaster on 43 U.S. balancing authorities…*; "Cardinal Grid Notes · No. 3"; published 2026-10-12; DOI 10.5281/zenodo.23327590). That file states the correction as "the published forecast divided by one plus its own median error at the same hour over the previous 60 days," and that "the EIA publishes a day's forecast around 11 a.m. Eastern of that day." At the time of the original write-up, **no PDF of Note 3 was present** in `depth/priorart/`, the parent `priorart/`, or elsewhere in the project tree (the README's relative `paper/paper.pdf` link has no local target). On 22 November 2026 the DOI was re-opened with `curl -sIL` (HTTP 302, 302, 200, landing at https://zenodo.org/records/23327590). The Zenodo record API (`https://zenodo.org/api/records/23327590`) listed one free open-access file, `cardinal-grid-note-03-open-forecaster-43-bas.pdf` (access_right open, licence CC BY 4.0, 164,188 bytes, Zenodo md5 `3b59fa9acb69dc0f67a812cec8a609e5`). It was downloaded the same day, without payment or sign-up, to `paper/bundle/sources/` (sha256 `feace1264e215d43af949471b45ee3dd07a2c5503ef91c3a74132fa15e161d33`). No author is listed in the opened README, so the bibliography attributes it to Cardinal Grid and does not invent a personal author. The WORMS 26/01 PDF in the same folder (Chęć, Uniejewski and Weron) was identified and not cited.

### E1 conflicts and flags

1. **Note 3 PDF originally missing from the project tree**, as above. The 60-day formula in the note is still taken from the opened README. On 22 November 2026 the open-access PDF was retrieved from the Zenodo record and stored in `paper/bundle/sources/`. This is a packaging retrieval, not a change to the cited formula.
2. **β_published −0.321 is not a JSON field.** It is recovered as `primary[0] − descriptive_delta_beta_corr_minus_op[0]` = −0.3212696…, which agrees with `E1_RESULTS.md` (−0.321). The safe line's −0.32 is that value at two decimals. Equivalently, it is the split-half IV slope of `Yop` computed in `depth/code/run_e1.py` lines 38–45 (same 45 BAs, Hour Numbers 1–24, B=5000, seed 20261119). A re-check of the frozen JSON on 22 November 2026 reproduces −0.3212696093542331 and does not change the note's −0.321. Logged as derived from `e1_results.json`.
3. JSON `reasons` is `"CI_lo>-0.17; all guards pass"`; RESULTS.md writes the same with spaces. Same content.
4. S4's n=43 is not in the JSON; it is 45 minus PJM and CISO, from the PREREG/RESULTS. Logged as non-JSON.
5. Official/wrapper wall times in RESULTS.md beyond `cpu_s`/`wall_s` were not copied into the note.

### E1 claim table

| Claim | Source file | Field | Exact value | Status |
|---|---|---|---|---|
| E1 call KILL; qualifier none | `depth/outputs/e1_results.json` | `call`, `qualifier` | `KILL`, `null` | **MATCH** |
| reason CI_lo > −0.17; all guards pass | `depth/outputs/e1_results.json` | `reasons` | `["CI_lo>-0.17; all guards pass"]` | **MATCH** |
| n_ba 45; dropped JEA | `depth/outputs/e1_results.json` | `n_ba`, `dropped` | `45`, `["JEA"]` | **MATCH** |
| primary remains n=46 | `outputs/results.json` | `n_ba` | `46` | **MATCH** |
| first-stage min cluster F 68.1 | `depth/outputs/e1_results.json` | `first_stage_F_cluster_min` | `68.07454952850829` | **MATCH** |
| β_E1 −0.002 [−0.047, +0.054]; 0 skipped | `depth/outputs/e1_results.json` | `primary` | `-0.001836414460932169, -0.046854202629513064, 0.05421539051867567, 0` | **MATCH** — the printed [−0.047, +0.054] is the official E1 **primary** interval (half-up 3-decimal of `primary[1]`, `primary[2]`), not a guard CI |
| headline CI −0.05 to +0.05 | `depth/outputs/e1_results.json` | `primary` (2-decimal) | `-0.046854…, +0.054215…` | **MATCH** — verbatim Critic rounding |
| uncorrected same 45 BAs −0.321; headline −0.32 | `depth/outputs/e1_results.json` (derived) | `primary[0] − descriptive_delta_beta_corr_minus_op[0]` | `-0.32126960935423307` | **MATCH** — derived from JSON; RESULTS.md states −0.321 |
| Δβ +0.319 [+0.121, +0.597]; 0 skipped | `depth/outputs/e1_results.json` | `descriptive_delta_beta_corr_minus_op` | `0.3194331948933009, 0.12132239973211187, 0.5966077474265958, 0` | **MATCH** |
| point estimates −0.001 to −0.003, each lower end above −0.17 (note.md:101); S4 drops PJM and CISO, *n*=43 | `depth/outputs/e1_results.json`; *n*=43 is 45 minus PJM and CISO (`E1_PREREG`, not a JSON field) | `guards.S1_pjm_df_lag1h`, `guards.S2_caiso_d_plus1h`, `guards.S3_caiso_d_minus1h`, `guards.S4_drop_pjm_caiso` | S1 −0.00109672 [−0.04642313, +0.05527865]; S2 −0.00180831 [−0.04684567, +0.05412159]; S3 −0.00191967 [−0.04691646, +0.05396216]; S4 −0.00321659 [−0.04662559, +0.05350483]; half-up 3-decimal points −0.001, −0.002, −0.002, −0.003 (range −0.001 to −0.003); all four lower ends > −0.17 | **MATCH** — both halves of the note's printed claim checked against the four guard entries; *n*=43 logged as 45−2 |
| shuffle/gate call KILL | `depth/outputs/e1_results.json` | `gate.call` | `KILL` | **MATCH** |
| shuffled β −0.024 [−0.054, +0.011]; 0 skipped | `depth/outputs/e1_results.json` | `gate.primary` | `-0.02354748, -0.05415584, 0.01066802, 0` | **MATCH** |
| gate seed 20261121 | `depth/E1_PREREG.md` | run-plan gate seed | 20261121 | **MATCH** — logged as non-JSON (PREREG) |
| Note 3 60-day correction formula | `depth/priorart/cg_note3_README.md` (opened) | headline table note / body | "published forecast divided by one plus its own median error at the same hour over the previous 60 days" | **MATCH** — logged as non-JSON (opened README; PDF later retrieved 22 Nov 2026, formula unchanged) |
| β_published derivation in the reproducibility section | `depth/outputs/e1_results.json`; `depth/code/run_e1.py` lines 38–45 | `primary[0] − descriptive_delta_beta_corr_minus_op[0]` | `-0.3212696093542331` | **MATCH** — value in the note is unchanged at −0.321; script/lines documented, not a JSON field |
| Note 3 DOI re-opened 22 Nov 2026, OA PDF retrieved | `curl -sIL` https://doi.org/10.5281/zenodo.23327590; Zenodo API `https://zenodo.org/api/records/23327590` | HTTP 302, 302, 200; access_right open; one file | `cardinal-grid-note-03-open-forecaster-43-bas.pdf`; size 164188; md5 3b59fa9acb69dc0f67a812cec8a609e5; sha256 feace1264e215d43af949471b45ee3dd07a2c5503ef91c3a74132fa15e161d33 | **MATCH** — logged as non-JSON (opened this packaging turn; stored in `paper/bundle/sources/`) |
| EIA publishes a day's DF around 11 a.m. ET that day | `depth/priorart/cg_note3_README.md` (opened) | "Most of that margin is a definition…" paragraph | "the EIA publishes a day's forecast around 11 a.m. Eastern of that day" | **MATCH** — logged as non-JSON (opened README) |

## JSON-only support (not printed in the note)

These four per-guard intervals equal the frozen `depth/outputs/e1_results.json` fields named below (leaf values unchanged). The Critic-cleared note never prints a per-guard estimate or CI; the only guard sentence, at note.md:101, is the range claim checked in the E1 table above. The printed [−0.047, +0.054] in the note is the official E1 primary interval, not S2–S4. These rows are recorded as support only and are **not** in the MATCH count. The note text was not changed.

| Claim | Source file | Field | Exact value | Status |
|---|---|---|---|---|
| S1 −0.001 [−0.046, +0.055] | `depth/outputs/e1_results.json` | `guards.S1_pjm_df_lag1h` | `-0.00109672, -0.04642313, 0.05527865, 0` | **JSON-only** — not printed in the note; value equals the named JSON field |
| S2 −0.002 [−0.047, +0.054] | `depth/outputs/e1_results.json` | `guards.S2_caiso_d_plus1h` | `-0.00180831, -0.04684567, 0.05412159, 0` | **JSON-only** — not printed in the note; value equals the named JSON field |
| S3 −0.002 [−0.047, +0.054] | `depth/outputs/e1_results.json` | `guards.S3_caiso_d_minus1h` | `-0.00191967, -0.04691646, 0.05396216, 0` | **JSON-only** — not printed in the note; value equals the named JSON field |
| S4 −0.003 [−0.047, +0.054]; n=43 | `depth/outputs/e1_results.json` / E1_PREREG | `guards.S4_drop_pjm_caiso` | `-0.00321659, -0.04662559, 0.05350483, 0` | **JSON-only** — not printed in the note; CI equals the named JSON field; *n*=43 is logged (45 minus PJM and CISO, not a JSON field) |

## Counts

Recounted 22 November 2026. A row is **JSON-checked** if the value it checks is read or derived from `outputs/results.json`, `outputs/results_shuffle.json`, or `depth/outputs/e1_results.json`. A row is **logged** if it is a PREREG/README rule, a seed, an opened prior-art PDF or README, a curl/Zenodo retrieval, the build engine, or an exposure/screen file (`.npz`, `eiv_screen.json`, `x_split_half.json`). Engineer / Analyst COLDSTART had counted 35 JSON-verified + 27 logged out of 62; that 35 appears to have omitted the shuffle-null rows, the E1 gate/shuffle rows, the printed S1–S4 range claim, and the derived β_published row. Those are checked against the result JSONs, so they are in the JSON-checked count here.

- **JSON-checked:** 43 (30 in the main claim table from `results.json` / `results_shuffle.json`; 13 in the E1 table from `e1_results.json`, including the printed S1–S4 range claim and the derived β_published value)
- **Logged:** 15 (11 in the main table: B and seed, eligibility rules, D1/D6 BA lists, exposure SDs and ERCO path, Spearman–Brown reliabilities, Cardinal Grid Note 1 figures, tectonic 0.17.0 / $0; 4 in the E1 table: gate seed 20261121, Note 3 60-day formula, Note 3 OA retrieval, EIA 11 a.m. ET publication)
- **JSON-only support (not printed in the note):** 4 (S1–S4 per-guard intervals; moved out of the MATCH count)
- **MISMATCH:** 0 (in the note, relative to the stated source of each claim)
- Combined note-claim MATCH (JSON-checked + logged): 58. This is the previous 62 minus the four S1–S4 per-guard rows, plus no net new row (the printed range claim was already in the E1 table and was kept, tightened to check both halves).
- Conflicts logged above are RESULTS-vs-JSON or source-file issues, not
  mismatches in the note. The note follows the JSON (or the opened exposure
  / screen file) in every such case. The note text itself was not changed.

