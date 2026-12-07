# E1 PREREG: recency-corrected published forecast (ba_peak_bias_growth DEPTH). INTERNAL ONLY.

Outside every hashed slice in ../README.md. Responds to REVIEW_PLAN_DEPTH.md (Critic: E1 GO to PREREG, B1–B4). CRITIC_CLEARED_E1 is **not** created.

<!-- E1 PREREG START -->
## E1 PREREG (frozen 2026-11-19 10:30 EST, America/New_York)

**Status at freeze**
- The unshuffled E1 estimate has **not** been computed.
- Y_corr was built in memory only, for the B1 within-BA shuffle replicates. It was not saved, printed or summarised.
- No e1_results.json exists.

### Estimand
β_corr is the frozen primary estimator (`code/panel_lib.fe_iv_avg`: the average of the two split-half IVs) with BA + year FE.
- **Exposure:** the frozen 2-yr rolling P10 growth halves E^H1 and E^H2 (`outputs/eiv_exposures.npz`, keys `p10_roll2|h1` and `p10_roll2|h2`, %/yr).
- **Outcome:** Y_corr, the annual mean (2020–2025) daily-peak bias, in pp, of the self-corrected published forecast.
- **Units:** pp of peak bias per %/yr.

### B4: frozen correction (`depth/code/e1_lib.py`)
- **Relative error:** r = DF/D − 1 = (DF − D)/D, so + means over-forecast (same sign as the bias). It is computed only on plausible hours: D > 0, DF > 0, 0.5·D < DF < 2·D (the frozen primary rule). Otherwise r is NaN.
- **Offset m(d, h):** the median of r over days **d−61 … d−2** inclusive (60 days), at the same Hour Number h, using finite values only.
- **Coverage:** m is NaN if fewer than **30** of the 60 days are finite. Windows starting before 2019-07-01 give NaN, so 2019H2 serves only as the warm-up.
- **Corrected forecast:** DF_c = DF/(1+m). Daily peak bias = 100·(max DF_c − max D)/max D, taken over hours where DF and D are plausible and m is finite.
  - A day needs **≥ 20** such hours.
  - A BA-year needs **≥ 300** such days, otherwise Y_corr is NaN.
- **DST and hours:** the key is EIA-930 "Hour Number" 1–24 on the local "Data Date".
  - Hour Number 25 (fall-back) is dropped from both the m pool and the daily peak.
  - Spring-forward days lack Hour Number 24.
  - No other DST adjustment is made.
- **Missing hours:** NaN. They are excluded from medians and from daily maxima.
- **No-lookahead:** m(d) never uses day d or d−1. Unit tests: `TestNoLookahead` (d and d−1 ignored; d−2 and d−61 used; d−62 ignored; exact median; coverage; warm-up).
- **Sample:** BAs from the frozen 46 (`outputs/panel_elig.json`) with finite E^H1, E^H2 and Y_corr in all six years. By the coverage rule alone this gives **45 BAs (JEA drops)**. That was established while building B1 and is a coverage count, not an outcome value.

### Kill line, by meaning
−0.17 ≈ **half the accepted β_IV (−0.312)** (ratio 0.545).
- **KILL** means: on the observed scale, the 60-day self-correction leaves no within-BA slope steeper than about half of the uncorrected one. That is, it removes roughly half or more of the slope.
- With the shuffle SE below, KILL fires only when β̂_corr > about −0.14 (main) or about −0.08 (conservative). The −0.17 line is set by this meaning, not by power.

### B2: decision (`depth/code/decide_e1.py`, pure)
| Case | Rule | Call | Wording (`WORDING_E1`) |
|---|---|---|---|
| GO fires | CI_hi < 0 | GO | "growth-linked peak bias is not removed by recency correction" |
| KILL fires | CI_lo > −0.17 | KILL | observed scale only; "removes roughly half or more"; no claim about the true slope |
| **Both fire** (CI ⊂ (−0.17, 0)) | | **GO, qualifier PERSISTS_HALF_REMOVED** | "persists, but recency correction removes roughly half or more of it on the observed scale". No share quoted; never "the slope halves". |
| Neither fires | | INCONCLUSIVE | no statement |
| Gate failure | n_ba < 30, primary missing, first-stage cluster F < 10, or the shuffle gate returned GO | NOT_EVALUABLE | no E1 statement |

The exact sentences are in `WORDING_E1`.

### B3: downgrade-only guards (Cardinal Note 1 v1.3 erratum)
| Guard | Change |
|---|---|
| S1 | PJM DF shifted +1 h along the (day, Hour Number) sequence from 2019-02-01 (DF_aligned[t] = DF[t−1]) |
| S2 | CAISO D shifted +1 h from 2022-06-14 |
| S3 | CAISO D shifted −1 h from 2022-06-14 (the erratum gives no direction, so both are run) |
| S4 | PJM and CISO dropped |

The m correction is recomputed inside each guard.
- A GO part needs every guard's CI_hi < 0.
- A KILL part needs every guard's CI_lo > −0.17.
- A failed GO part in the both-fire case leaves KILL; a failed KILL part leaves plain GO. Otherwise a failed guard gives INCONCLUSIVE.
- Missing or non-finite guards fail. Guards never create GO or KILL.

### Inference
- BA-cluster percentile bootstrap, B = 5000, seed 20261119, FE re-estimated per draw (`cluster_boot`), skipped draws reported.
- Descriptive only: Δβ = β_corr − β_op on the same 45 BAs (paired bootstrap), with β_op recomputed with hours 1–24. Never say "the slope halves" and never quote a share removed from Δβ.

### B1: realized SE, outcome-blind to β
- **Shuffle SE:** 2000 replicates of the frozen IV on the real Y_corr, with E^H1 and E^H2 permuted jointly across years within each BA (seed 20261119; `depth/outputs/e1_shuffle_se.json`).
  - SE_shuffle = **0.01548**.
  - Null 2.5/97.5% quantiles: −0.0306 / +0.0302.
  - 0 non-finite.
- **Cross-check:** the BA-cluster bootstrap on one shuffled replicate gives SE 0.0119.
- **Conservative SE:** the null SE understates the SE under heterogeneous slopes. For the primary, published bootstrap SE / shuffle SE = 0.1074/0.0357 = 3.01, so the conservative SE = 0.01548 × 3.01 = **0.0466**.
- **power_screen.py** (`depth/outputs/e1_power_screen.txt`):
  - MDE = **0.043 (main) / 0.130 (conservative)**, both ≤ 0.17: PASS.
  - At the conservative SE: P(GO | true −0.312) = 0.999; P(GO | true 0) = 0.000.
- **No rescope needed.**

### Run plan (`depth/code/run_e1.py`, not yet run)
1. Requires `depth/CRITIC_CLEARED_E1`, a passing `verify_e1_prereg_hash.py`, and no prior e1_results.json.
2. **Gate:** the full pipeline on a within-BA shuffle (seed 20261121). If decide_e1 returns GO, the result is **NOT_EVALUABLE** and the run stops.
3. **Official run, ONCE:** primary + S1–S4 → decide_e1(shuffle_call = gate) → wording.
4. Expected cost under 0.03 CPU-h. Limits: nice 19, 1 core, < 1 GB, no cpu.lock, $0.

### Frozen files
MANIFEST_E1.txt sha256 de813448c36edb663ec0de67a541de4121ce4cb5160a77218f46c84db8cb00d3. It lists 25 files: E1 code, tests, B1 outputs, panel_lib, elig, exposures and 13 EIA-930 files.
<!-- E1 PREREG END -->

E1_PREREG_SHA256: 8690def13f1cf6ad70b65ccd8d37de78e84d4dd8edbd4ab152d92751b235678f
