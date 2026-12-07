# COLDSTART_ENGINEER.md — ba_peak note bundle, self-contained cold start

Engineer, Sun 22 Nov 2026, 6:15–6:24 PM EST (America/New_York). Internal only, $0, no network after pip, no cpu.lock (Quantum holds it).

**Verdict: REPRODUCED from the bundle alone.** 3/3 result JSONs identical on every non-machine leaf (only `cpu_s`, `wall_s` differ):
results_shuffle.json 102 leaves, results.json 101, e1_results.json 56. Calls: shuffle PIVOT, official GO / final GO, E1 KILL.
Hash gates (PREREG, Amendments 1–3, E1_PREREG + MANIFEST_E1 incl. data) all OK on the bundle copy. Tests 54 + 32 passed.
Leak trace: **0** opens under /workspace/lab outside the bundle (hook positive control logged its test open, so the 0 is real).
Wall time (fresh copy + venv + pinned install + run_all.sh): **113.9 s** (12.7 s setup, 101.1 s run: shuffle 16 s, official 17 s, E1 64 s).

## Exact commands (final verification, followed README alone)
```
cp -a /workspace/lab/ba_peak_bias_growth/paper/bundle /workspace/scratch_coldstart/ba_peak_bundle && cd $_
python3 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements.lock
BUNDLE_TRACE=/workspace/scratch_coldstart/eng/ba_peak_bundle_trace.txt ./run_all.sh --out-dir ./out_rerun
```
Driver: `/workspace/scratch_coldstart/eng/coldstart.sh`; log `/workspace/scratch_coldstart/eng/ba_final.log`; outputs in the scratch copy's `out_rerun/`.

## Analyst's 10 points (COLDSTART_ANALYST.md) — status
1. BLOCKER no README/REPRO/run_all/code/data/JSONs → README.md, REPRO.md, run_all.sh; full project copy in `lab/` incl. frozen JSONs. FIXED.
2. BLOCKER no environment spec → `requirements.in` + hash-pinned `requirements.lock` (numpy 2.5.5, pandas 2.3.3, scipy 1.18.1 = system python3); run_all refuses other versions. FIXED.
3. BLOCKER hard-coded R, in-place writes, one-shot guards → `repro/run_frozen.py` (in-memory relocation, outputs to `--out-dir`, guards dropped; frozen files byte-identical so gates still pass); run_outcomes.py no longer refuses when results exist. FIXED.
4. MINOR data symlinks into i6-flex-for-speed → 17 CSVs copied as real files (821 MB data/); sha256 in `DATA_FROM_I6.sha256` and `MANIFEST.sha256`. FIXED.
5. MINOR build.sh not in bundle → README gives `tectonic -X compile note.tex`. FIXED (doc).
6. MINOR rows 51–54 vacuous → `WRITER_FLAGS.md` FLAG 1. FLAGGED (no value changed).
7. MINOR 27/62 rows not re-checkable → WRITER_FLAGS FLAG 2; README states 35 + 27. FLAGGED.
8. COSMETIC cpu_s/wall_s block byte diffs → `tools/compare_outputs.py` compares leaves, reports machine fields separately. FIXED.
9. COSMETIC stale project README status → bundle README states the true status; WRITER_FLAGS FLAG 4 (project README not editable here). FLAGGED.
10. COSMETIC number_check.md misdated → WRITER_FLAGS FLAG 3. FLAGGED.

## Stumbles in my own build/verify loop
1. Trial run 1: the hash-gate summary counted "files mismatched: 0" as a MISMATCH line (cosmetic). Fixed the grep; it now reports
   0 MISMATCH and 9 informational "changed since v0/A1" lines separately.
2. Trial run 1: the leak trace hook was only on PYTHONPATH for the tests, so the frozen-script runs were not traced. Fixed:
   run_all.sh exports the shim for every step; final run traced end to end (0 leaks).
3. A test failure would have aborted run_all under `set -o pipefail` before the comparison; made test lines non-fatal (results printed).
No stumble in the final cold start.

## Update 7:31 PM ET — out-dir guard fix
`run_all.sh` now resolves `--out-dir` with `realpath -m` and creates it only after every refusal check. Refused paths left nothing behind (tested lab/... and provenance/ or outputs/ targets), and a non-empty dir is still refused (rc=2). MANIFEST.sha256 is unchanged: the top-level run_all.sh is a doc-level file and has no entry, and no frozen file was touched. Fresh scratch cold start rerun: outputs identical as before (ba_peak: 102.5 s, 3/3 leaf-identical, only cpu_s/wall_s differ; tests 54 + 32; run_all.sh sha256 d1e9aa66…34e9).

## Update 22 Nov 2026, 7:42 PM ET: refresh after Writer's 6:34 PM ET number_check/README edit
- Refreshed the bundle copies: lab/ba_peak_bias_growth/README.md 96931ace… → 9948486a…3e9a; lab/ba_peak_bias_growth/paper/number_check.md
  fd0c8805… → 0f156586…9718 (top-level number_check.md was already 0f156586…, refreshed by Writer). No frozen hash register
  (MANIFEST_amendment*, MANIFEST_E1, sha256_data, SHA256SUMS) covers either file; the README's PREREG/Amendment slices still verify (dd04f8ed…, 1af673fa…).
- Counts recheck: main table 30 JSON + 11 logged, E1 table 13 + 4, JSON-only S1–S4 4, MISMATCH 0 → 43 + 15 = 58 / 4 / 0, matches Writer's statement.
- WRITER_FLAGS.md: FLAG 1–4 marked RESOLVED by Writer (6:34 PM ET). Bundle README number_check text updated. No numbers changed.
- MANIFEST.sha256 regenerated (130 lines; only the 2 refreshed entries changed): 72e592e2…94aa.
- Fresh cold start (/workspace/scratch_coldstart/ba_peak_bundle): copy+venv+install 11.9 s, run_all 88.6 s, total 100.5 s, rc=0;
  bundle MANIFEST OK; hash gates 52/52/2 OK, 0 MISMATCH; calls PIVOT / GO / E1 KILL; tests 54 + 32 passed; 3/3 JSONs leaf-identical
  (machine fields only differ); BUNDLE_TRACE: zero leaks (no trace file written).
