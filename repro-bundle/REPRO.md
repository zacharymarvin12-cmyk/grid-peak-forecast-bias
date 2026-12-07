# REPRO.md — ba_peak note bundle

Internal only. Licence TBD (pending user approval). Engineer, 22 Nov 2026 (America/New_York).
Follows the project's own run plan (project README §11, `depth/E1_PREREG.md` "Run plan"), packaged so it runs from this bundle alone.

## 1. Rerun
```bash
python3 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements.lock
./run_all.sh --out-dir ./out_rerun [--no-test] [--python PATH] [--force]
```
Cold start measured 22 Nov 2026: venv + install ~10 s; shuffle 18 s, official 17 s, E1 70 s, tests ~4 s.

## 2. Steps
1. Bundle `MANIFEST.sha256` (all code, data CSVs, frozen outputs) — abort on any change.
2. `code/run_outcomes.py --shuffle` → `<out>/results_shuffle.json` (gates: CRITIC_CLEARED + PREREG + Amendments 1–3, on the bundle copy).
3. `code/run_outcomes.py` → `<out>/results.json` (reads the shuffle call from `<out>`, as Amendment 1 N2 requires).
4. `depth/code/run_e1.py` → `<out>/e1_results.json` (gates: CRITIC_CLEARED_E1 + `verify_e1_prereg_hash.py`, which checks MANIFEST_E1 incl. the data).
5. `tests/test_decide.py` (54) and `depth/tests/test_e1.py` (32), with `pytest --assert=plain` so the path shim applies.
6. `tools/compare_outputs.py` vs `lab/.../outputs/` and `lab/.../depth/outputs/` → `<out>/COMPARE.txt`.
The verify scripts print informational "changed since v0 (see Amendment 1 manifest)" / "changed since A1" lines for files later
re-frozen by Amendments 2–3; only the strict checks decide (they print OK and "files mismatched: 0").

## 3. How the frozen scripts run without being edited
`run_outcomes.py`, the `verify_*_hash.py` gates and `tests/test_decide.py` hard-code `/workspace/lab/ba_peak_bias_growth/`;
`run_outcomes.py` and `run_e1.py` write in place and refuse to run when their JSON exists. Their bytes are registered in
`MANIFEST_amendment2/3.txt` and `depth/MANIFEST_E1.txt`, so they are not edited (in the bundle either). `repro/run_frozen.py` reads the
source, substitutes IN MEMORY (each anchor must match exactly once or it aborts): `/workspace/lab` → `<bundle>/lab`; result paths →
`$BUNDLE_OUT`; the "already done" guards dropped; `run_outcomes.py`'s gate subprocesses routed through the same runner. Estimator code,
seeds, inputs and decision rules are untouched. Imports and tests get the same relocation from `tools/pathshim/sitecustomize.py`.
Leak test: `BUNDLE_TRACE=<file>` logs every open under `/workspace/lab` outside the bundle; the cold start from
`/workspace/scratch_coldstart/ba_peak_bundle/` logged **0**.

## 4. Environment
Debian 13, x86_64, CPython 3.13.5; numpy 2.5.5, pandas 2.3.3, scipy 1.18.1, pytest 8.3.4 (+ python-dateutil 4.0.0, pytz 2026.6,
tzdata 2026.6, iniconfig 2.3.1, packaging 26.3, pluggy 1.7.0), hash-pinned in `requirements.lock`. TeX: Tectonic 0.17.0 (PDF only).
