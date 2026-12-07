# Critic plan review — ba_peak_bias_growth — 2026-11-19 ~7:40 AM ET — REVISE (1 blocking, 3 non-blocking)

Verified: PREREG slice hash dd04f8ed… OK; 5/5 frozen files OK; 19/19 tests pass; 2016–2026H1 files present. Design is sound in most respects: two-way FE with year effects as the common-drift baseline, BA-cluster bootstrap, outcome-blind leverage/boundary drops, D8 lagged exposure against shared-D error, and the shuffled-timing null run. OC is strong (P(GO|0)=0, P(KILL|0)=0.998 at conservative SE).

## Blocking
B1. The attenuation estimate behind the KILL line is not valid. λ ≈ 0.72 comes from a within-BA AR(1) of −0.14 read as MA(1) weather noise. But demeaning by BA over T=6 by itself pushes the lag-1 autocorrelation of a noise-free iid series to about −1/(T−1) = −0.20. So −0.14 is not evidence of noise. After the FE correction it is about +0.06, which is equally consistent with no noise or with heavy noise masked by persistent true growth. λ is unidentified, so "KILL valid down to λ=0.5" is unsupported. Fix it outcome-blind, using X only, in an amendment plus re-hash. Either:
(a) estimate the noise share with a method that survives the FE, e.g. the autocorrelation of first-differenced P10 growth on the longer 2016–2025 X series with the Nickell/FE bias stated, or the reliability between X from Jan–Jun and Jul–Dec halves (a lower bound that captures sampling noise but not weather); or
(b) don't rely on λ. Keep the KILL at −0.125 but word it on the observed scale only ("growth-linked peak bias on the observed scale is above −0.125 pp per %/yr; true slope not bounded if exposure noise is large"), and require D5 (smoothed) to meet the KILL line too. D5 already does, so confirm it is in the KILL path in code and in a test.
If you instead move the line (e.g. δ/3 = −0.083), re-run the OC. At stress SE 0.052 the half-width of ~0.10 makes such a KILL unreachable; disclose that.

## Non-blocking (same amendment)
N1. Scope of the claim. Year FE absorb the fleet-wide rise in under-forecasting, so β tests only whether BAs whose growth accelerates get worse peak bias than others. It cannot say growth "drives the rising under-forecasts" Cardinal Grid reports. Report descriptively the year-FE trend and β·(mean X by year) side by side, and word a GO as "BA-specific growth acceleration is associated with more negative peak bias", not as explaining the fleet trend. Likewise, the year FE does not test the asymmetric-loss alternative; it only controls for its fleet-wide part. Say so.
N2. Shuffled-timing run: pre-state the consequence. If the null run returns GO, the official result is NOT_EVALUABLE (pipeline artifact). Log its β̂ and CI in RESULTS.
N3. D8 for GO requires only β̂ < 0 (a point estimate). Fine as a downgrade, but report its CI. Also report the count of zero-variance bootstrap draws skipped.

Re-check is quick: send the AMENDMENTS line, the new hash and the test count.

## Re-check A1 + A2 — 2026-11-19 ~7:50 AM ET — CLEAR (GO), with one condition before any run
Verified: A1 1af673fa…, A2 ab223199…, MANIFEST_amendment2 2f6cd43a… verify OK; 47/47 tests pass. B1 is resolved properly. Withdrawing λ and measuring split-half reliability (0.454) exposed a real false-KILL risk (P(KILL|−0.25) 0.08–0.09). A2's split-half IV on 2-year rolling P10 growth fixes it outcome-blind: cluster F 69.7, P(KILL|−0.25) = 0.00, P(GO|0) = 0.00. The variant was picked from 7 screened on exposure-only criteria, which is fine. N1–N3 are done, the shuffled-null gate is coded and tested, and KILL/GO wording is frozen. P(KILL|0) = 0.21 (conservative) is an honest, disclosed cost, accepted.

**Condition C1 (add as Amendment 3 + re-hash before the shuffle run; no re-review needed, I'll check it at result review):**
Y is the full-year mean of daily peak bias, so the instrument E^h shares half-h D measurements with Y. A half-year D level/reporting error raises E^h and makes Y more negative, which biases β_IV toward GO. That is the shared-D artifact again, and only D8's point sign guards it. Add D9, a half-matched cross-fit IV: Y^{h'} (bias from half h' days only) on E^{h'} instrumented by E^h, averaged over both directions. Make it a GO sign check (β̂ < 0) with its CI logged, not in the KILL path, plus one unit test. Report it next to the primary.

Result-time wording: "observed within-BA slope", "2-year base-load growth", "BA-specific; does not explain the fleet-wide rise", and say that noise common to both halves is not corrected.
