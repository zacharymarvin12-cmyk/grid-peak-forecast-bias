# Errata

The public note (`paper/note.*`) is the reviewed note as frozen, with only licence, author and banner text changed. Two
Critic-cleared errata (25 November 2026) were recorded after the freeze and are shipped verbatim in `errata/` rather than
edited into the note. Neither changes a registered number or call.

- **E-1. Table 4, β_published row: confidence interval added.** The note prints β_published (same 45 BAs) = −0.321 with no CI.
  Corrected row: −0.321, 95% CI [−0.570, −0.142], 0 skipped draws, n = 45 BAs (BA-cluster percentile bootstrap, B = 5000,
  seed 20261119, the same draws as the addendum's Δβ). Descriptive only. Files: `errata/beta_published_ci.py`,
  `errata/beta_published_ci.json`; `errata/rerun_beta_published_ci.py` re-runs it against `repro-bundle/` (step 7 of
  `scripts/reproduce.sh`, identical JSON).
- **E-2. §4 Limitations, hard-coded path: reworded.** The note says a hard-coded `/workspace/lab` path "blocks clean
  replication". The run scripts still hard-code that path (hash-frozen, unchanged), but the bundle regenerates cleanly with
  that directory hidden: `repro-bundle/tools/pathshim` relocates it in memory, and the cold start of this package ran with
  `/workspace/lab` hidden and no network.

Full text: `errata/ERRATA.md` (sha256 list in `errata/ERRATA.sha256`). It names internal review files of the lab that are not
part of this package.
