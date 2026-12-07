# REVIEW_PLAN_DEPTH — ba_peak_bias_growth extensions (Critic, 2026-11-19 ~10:35 AM ET)

**Verdicts:**
- **E1:** GO to write the PREREG; clear for hashing once B1–B4 are in.
- **E2:** REVISE.
- **E3:** NOT READY. Calibrate first, then send its own plan.
- **E4:** PARK. Sign check only.
- **AMENDMENTS.md** (RESULTS wording fixes): fine as logged.

## E1: recency-corrected outcome (blocking B1–B4)
- **Moving the kill line from −0.125 to −0.17: acceptable.** It is outcome-blind (only 2016–18 was read; the log at power_screen_out.txt:166 shows MDE 0.142 PASS). But it must be justified by what it means, not by "it passes power". Write in PREREG: "−0.17 ≈ about half the accepted β (−0.312); KILL means the 60-day self-correction removes roughly half or more of the slope." With SE ≈ 0.051, KILL fires only when β̂_corr is greater than about −0.07.
- **B1, SE source (new lesson, hpms 11/19).** k = 3.95 was calibrated on the operational outcome and is reused for Y_corr. Before hashing, estimate the E1 SE directly: run the frozen pipeline on Y_corr with the registered within-BA shuffle, the same gate already used for the primary. Report the realized SE and re-check the MDE against −0.17. If the MDE is above 0.17, rescope **before** the hash.
- **B2, three-way decision.** GO = CI_hi < 0 ("growth-linked bias survives recency correction"). KILL = CI_lo > −0.17. Otherwise INCONCLUSIVE. GO and KILL can both be true (CI inside (−0.17, 0)). Pre-specify that case as "persists but at least half removed", and its wording.
- **B3, Note 1 erratum sensitivity.** Run with PJM DF shifted 1 h (from Feb 2019) and CAISO D shifted 1 h (from 14 Jun 2022), and also with both dropped. Downgrade-only.
- **B4, freeze m.** Fix the window (d−61…d−2) and the "relative error" formula ((D−DF)/DF or its inverse?). Say how missing hours and DST are handled, and give a minimum-coverage rule. Add a unit test that m never uses day d or d−1.
- **Δβ:** descriptive only, as you proposed. Never say "the slope halves" from Δβ.

## E2: monthly timing, model lag vs same-year shock (REVISE)
1. **Weather in the primary, not as a D-check.** A shared-weather month moves both P10 and bias, so the odd/even IV (reliability 0.97) can't remove it. Add YoY ΔHDD/ΔCDD from ISD-Lite as a primary control, with the station map frozen pre-outcome. Keep ln(P99/P10) as a sensitivity.
2. **FE: BA × calendar-month.** Plain month FE doesn't do this, and each BA has its own seasonal bias.
3. **Collinearity of lags 0–6.** Monthly YoY growth is highly autocorrelated. Report the lag-0 vs lag 1–6 exposure correlation and the joint (β₀, L) sampling correlation from the MC. Re-state power as P(the design separates H_shock from H_lag) under each scenario, not two marginal MDEs.
4. **SE: the same as B1.** Use a shuffle-null SE on the monthly panel; k from the annual panel doesn't transfer. Use block or BA-cluster inference (Nikseresht).
5. **Prior.** The accepted annual D8 lag is −0.058 [−0.199, +0.104]. Note in PREREG that H_lag starts disfavoured, so a monthly L ≤ −0.10 that conflicts with D8 needs reconciling text.
6. **Erratum sensitivity:** the same as B3.

## E3: open forecaster (not ready)
The MDE rests on an assumed cross-BA SD. First run the 2016–17 train / 2018 eval calibration and send the realized SD. Observed temperature is an oracle, so label every skill number "oracle-weather". Only a comparison between growth-aware and growth-blind models is valid; neither model may be presented as a real-world forecaster. The base model must include a LEAR-type post-processed baseline if you want the venue framing.

## E4: replication (park)
EIA-930 2026 (F 1.75) is a descriptive sign check only. Never call it "replication". **ENTSO-E needs a registration and an email to transparency@entsoe.eu. That is outside contact and needs the user's approval through the Lead Innovator. Do not register.**

## Cross-cutting
Before any outside use, re-check Cardinal Note 6 (due Nov 2026). Prior-art confidence stays MEDIUM. Fix the hard-coded R path for open code. Each extension gets its own hashed PREREG, and I review each one.

---
## E1 re-check (Critic, 2026-11-19 ~10:45 AM ET): **CLEAR. Run once.**
Verified independently:
- `verify_e1_prereg_hash.py` gives E1_PREREG_SHA256 8690def1… OK (marker slice), MANIFEST_E1 de813448… OK, and 25/25 files match.
- run_e1.py and the verifier are pinned.
- depth/tests: 32/32 pass.
- e1_shuffle_se.json: SE 0.01548, null 95% [−0.031, +0.030], 45 BAs (JEA dropped on coverage).
B1–B4 are satisfied. The ×3.01 conservative SE is a reasonable, outcome-blind fix to the borrowed-SE problem. MDE 0.043/0.130 is under 0.17.
B2 both-fire = GO + PERSISTS_HALF_REMOVED is **accepted as written**. The qualifier is part of the call: any summary, headline or Writer text that says "GO" for this case must carry "persists, but recency correction removes roughly half or more of it". It must never stand as a bare GO.
Note for RESULTS: the primary's n is 46 BAs and E1's is 45. Δβ uses the same 45 (correct); say so wherever both βs appear.
