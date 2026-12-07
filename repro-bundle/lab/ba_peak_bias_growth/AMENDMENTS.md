# AMENDMENTS log — RESULTS.md wording/number fixes (no code or data changes; frozen files untouched)

## 2026-11-19 10:15 EST
Audit: every number in RESULTS.md was checked against outputs/results.json and results_shuffle.json (primary, 10 checks, skipped draws, descriptives, year-FE table, shuffle values, n, F, timings). Fixes:
1. D7b CI lower bound −0.566 → −0.565 to match results.json (−0.565). Writer flag.
2. Removed stale 'Provisional until Critic's result review' (line 17); replaced with Critic's ACCEPT status. Writer flag.
3. Cost lines now quote results.json cpu_s/wall_s (shuffle 13.10/13.11 s; official 15.47/15.60 s), with the wrapper timings labelled separately. Writer flag: the old numbers were wrapper times, not the JSON.
4. Count fix: 'all nine CI- and sign-checks' → 'all 10 checks' (results.json has 10 check entries). Found in self-audit.
5. Removed duplicate, contradictory fleet-wide confidence lines ('NO' vs 'NOT TESTED'); merged into one. Found in self-audit.
Everything else matched to the quoted precision (e.g. OLS/IV ratios 0.48/0.76; within-SD 2.43 × 0.312 = 0.76 pp).
