# ERRATA — ba_peak_bias_growth (outside the frozen bundle; note.md not edited)
Lab Lead, Wed Nov 25 2026 2:12 PM ET. Source: DEPTH_GAPS #2, cleared by Critic (`/workspace/lab/CRITIC_DEPTH_GAPS_TRIAGE.md`).

## E-1. Table 4, β_published row: CI added
The frozen Table 4 prints β_published (same 45 BAs) = −0.321 with no CI ("—").
- **Corrected row:** β_published = −0.321, 95% CI [−0.570, −0.142], 0 skipped draws, n = 45 BAs.
- **Method:** BA-cluster percentile bootstrap, B = 5000, seed 20261119. The draws are the same ones run_e1 used for Δβ: the same arrays [E1, E2, Y, Yop] are passed to the same `cluster_boot`.
- **Draw-identity check:** the recomputed Δβ = +0.319 [+0.121, +0.597] is bit-identical to the frozen `depth/outputs/e1_results.json`.
- **Files:** `errata/beta_published_ci.py` and `errata/beta_published_ci.json`.
- **Scope:** descriptive only. It is not a registered test and changes no registered number or call.

## E-2. §4 Limitations, hard-coded path: reworded (not deleted)
- **Frozen text:** "A hard-coded path blocks clean replication…"
- **Replacement text:** "The run scripts still set `R` to the absolute project folder under `/workspace/lab/`, and that path is hash-frozen and unchanged. The shipped bundle nevertheless regenerates cleanly with `/workspace/lab` hidden: Critic's isolated cold start exited 0 in 92 s, with 86/86 tests and all non-machine output leaves identical (`paper/bundle/CRITIC_BUNDLE_REVIEW.md` §1)."
