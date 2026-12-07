> **Critic-accepted safe line (REVIEW_RESULT_E1.md, 2026-11-19 10:37 EST) — INTERNAL ONLY:** Across 45 US balancing authorities in 2020–25, correcting each BA's published day-ahead forecast by its own median error over the previous 60 days left no detectable link between base-load growth and peak forecast bias (slope −0.002 pp per %/yr, 95% CI −0.05 to +0.05, against −0.32 uncorrected on the same BAs). The growth-linked bias in published forecasts is removable by a simple recency correction; no mechanism is identified.
>
> Wording bound: say 'no slope steeper than ~−0.05 remains', never 'no growth-linked bias remains'. DEPTH stopped by Lead Innovator 10:37 ET.

# E1 RESULTS: recency-corrected published forecast. **INTERNAL ONLY.**

- **Official run:** once, 2026-11-19 10:33:53 EST. Frozen `depth/code/run_e1.py`; nice 19, 1 core, `/usr/bin/python3`, no cpu.lock, $0.
- **Source:** `depth/outputs/e1_results.json` (sha256 2de77491…); log in `depth/outputs/run_e1.log`.
- **Hashes verified before the run:** E1_PREREG 8690def1… OK; MANIFEST_E1 de813448… OK, 25/25 files; parent verify_amendment3, 0 mismatches. Written 2026-11-19 10:34 EST.

## Pre-registered call: **KILL**
- `decide_e1` returns KILL with qualifier none; reason: "CI_lo > −0.17; all guards pass".
- The GO condition did **not** fire (CI_hi +0.054 ≥ 0), so the both-fire qualifier "persists, but roughly half or more removed" does not apply. There is no GO of any kind.
- Frozen wording (`WORDING_E1`, use only this):
> The trailing 60-day self-correction leaves no observed within-BA slope steeper than −0.17 pp per %/yr (95% CI lower end > −0.17), about half the accepted −0.312. On the observed scale, recency correction removes roughly half or more of the growth-linked peak bias; the CI does not exclude 0. No claim about the true slope.

## Primary
| Quantity | Estimate | 95% CI (BA-cluster bootstrap, B = 5000) | Skipped |
|---|---|---|---|
| **β_E1** (split-half IV, Y_corr, BA+year FE, n = 45) | **−0.002** | **[−0.047, +0.054]** | 0 |

- First-stage F (minimum BA-cluster): **68.1**, gate ≥ 10.
- The realized CI half-width (0.050) lies between the pre-run shuffle half-width (0.030) and the conservative half-width (0.091). The design was at least as powered as planned (realized MDE ≈ 2.8 × 0.026 = 0.072 < 0.17).

## B3 guards (Cardinal Note 1 v1.3 erratum; downgrade-only)
KILL needs every guard's CI_lo > −0.17. All four pass.

| Guard | Estimate | 95% CI | KILL guard |
|---|---|---|---|
| S1 PJM DF +1 h from 2019-02-01 | −0.001 | [−0.046, +0.055] | PASS |
| S2 CAISO D +1 h from 2022-06-14 | −0.002 | [−0.047, +0.054] | PASS |
| S3 CAISO D −1 h from 2022-06-14 | −0.002 | [−0.047, +0.054] | PASS |
| S4 drop PJM and CISO (n = 43) | −0.003 | [−0.047, +0.054] | PASS |

## Shuffle gate (exposures permuted within BA, seed 20261121)
- Gate call: **KILL**, not GO, so the gate passes.
- Shuffled β = −0.024 [−0.054, +0.011]; shuffled guards between −0.012 and +0.008, all CIs covering 0.
- The official call is therefore evaluable. A KILL under the null is the expected reading of "no slope" with this SE.

## Sample: primary n = 46 vs E1 n = 45
- E1 drops **JEA** under the frozen coverage rule: a BA-year needs ≥ 300 days with ≥ 20 corrected hours, and the 60-day offset needs ≥ 30 valid days.
- **Wherever both βs appear:** the primary β_IV −0.312 [−0.557, −0.136] is on **46** BAs. The Δβ below compares on the **same 45** BAs.

## Descriptive Δβ (not in the decision; same 45 BAs, paired BA-cluster bootstrap)
| Quantity | Estimate | 95% CI |
|---|---|---|
| Δβ = β_E1 − β_published (45 BAs) | **+0.319** | **[+0.121, +0.597]** |
| implied β_published on the same 45 BAs | −0.321 | — |

- β_published is recomputed inside `run_e1.py` with Hour Numbers 1–24. The frozen primary also used Hour Number 25, so it is −0.321 here vs −0.312 on 46.
- Per the prereg, **do not** say "the slope halves", and do not quote a share removed from Δβ.
- A RuntimeWarning (inf − inf on days with < 20 hours) is masked by `np.where` and does not affect values.

## Allowed reading and don't-says
- **Allowed:** "After each BA's published forecast is corrected by its own trailing 60-day median hourly error (days d−61…d−2), there is no observed within-BA slope of peak bias on contemporaneous base-load growth steeper than −0.17 pp per %/yr (β_E1 −0.002 [−0.047, +0.054], 45 BAs). On the observed scale, recency correction removes roughly half or more of the growth-linked peak bias."
- **Don't say:**
  - "GO" (E1 is KILL);
  - "the slope halves", or any share removed;
  - "structural", "update lag", or any mechanism;
  - "true slope = 0";
  - that the correction is something outsiders could have run at the cutoff. Cardinal Note 3 notes the EIA publishes a day's DF around 11 a.m. ET that day, so this is a self-correction the BA could apply, not an outsider's forecast.
- **The base finding stands as accepted.** The uncorrected association (RESULTS.md, Critic ACCEPT) is unchanged. E1 says it is a component that a 60-day self-correction absorbs.

## Confidence
- **E1 call (observed slope after correction is shallower than −0.17):** HIGH. CI half-width 0.05; all four erratum guards are nearly identical; gate fine; F 68.
- **"Recency correction removes roughly half or more" (observed scale):** HIGH, as worded.
- **Δβ excludes 0 (descriptive):** MEDIUM. It is not a registered test and not a share.
- **Any mechanism, e.g. a slowly moving level offset over < 60 days:** LOW. Not tested. E2 (monthly timing, under revision) is the registered route.
- **Venue implication** (the growth-linked bias is largely what a simple recency correction fixes, cf. Xie et al. 2025; Chęć, Uniejewski & Weron 2026): MEDIUM.

## Cost
- Run: **69.1 CPU-s / 69.3 s wall** (`e1_results.json`).
- Outer wrapper including the hash verify: 70.2 CPU-s / 70.4 s.
- Peak RSS 524 MB; nice 19; 1 core.
