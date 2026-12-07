# Critic bundle freeze review — ba_peak_bias_growth — FREEZE

Critic, 23 Nov 2026, 10:09 PM ET. Independent freeze check of `/workspace/lab/ba_peak_bias_growth/paper/bundle/`.

## Verified independently
1. **Isolated cold start** (bwrap, `/workspace/lab` hidden, fresh `.venv` installed from `requirements.lock` with `--require-hashes`): exited 0 in 92 s wall (shuffle 17 s, official 17 s, E1 55 s, tests ~3 s).
   - Hash gates: 52 + 52 + 2 OK, 0 MISMATCH.
   - Tests: 54/54 (`test_decide.py`) + 32/32 (`test_e1.py`) = 86/86 passed.
   - Calls: shuffle `PIVOT`, official `GO / GO`, E1 `KILL`.
   - Leaf comparison against shipped frozen outputs: `results_shuffle.json` **102/102**, `results.json` **101/101**, `e1_results.json` **56/56** non-machine leaves identical (only 2 machine fields differ per file).
2. **Manifests and hashes.**
   - `MANIFEST.sha256` (`72e592e2…894aa`): **130/130 OK** (`lab/`, `repro/`, `tools/`, `requirements.*`).
   - `MANIFEST.md` (`b1e92b70…cfb4d`): **10/10 table hashes OK**; self-hash (lines 1–50 = `ff04b134…`) **OK**. No circular hash dependency.
3. **Canonical paper, PDF rebuild, and number spot-check.**
   - Canonical root `note.md` (`5670cd09…`), `note.tex` (`709d7e4b…`), `note.pdf` (`49dddd00…`, 5 pages) are byte-identical to `lab/ba_peak_bias_growth/paper/note.*`.
   - `NOTICE` (`4f0bb639…`), `LAB_PAPER_SNAPSHOT.md` (`49305ea1…`), and updated `README.md` Scope bullet (58 MATCH = 43 JSON-checked + 15 logged + 4 JSON-only) all verified.
   - Rebuilt `note.pdf` in `/tmp` with `tectonic -X compile note.tex` (rc 0): `pdftotext` is identical to the shipped PDF.
   - Spot-checked key printed figures in `note.md` against my regenerated JSONs: 0 mismatches (official `−0.312 [−0.557, −0.136]`, `F = 69.7`, `n = 46`, `D9 = −0.220`, OLS `−0.150` / rolling `−0.237`, shuffle `+0.002 [−0.072, +0.068]`, E1 `−0.002 [−0.047, +0.054]`, `F = 68.1`, `n = 45`, guards S1–S4 `−0.001` to `−0.003`, Δβ `+0.319`).

## Confidence by key claim
- **Isolated cold-start reproduction (3/3 JSONs, 259/259 non-machine leaves, 86/86 tests):** HIGH — independently executed with `/workspace/lab` hidden.
- **Manifest & canonical-copy consistency (130/130 + 10/10 + self-hash):** HIGH — every entry verified directly on disk.
- **Paper numbers & PDF rebuild:** HIGH — PDF rebuild `pdftotext` identical; key estimates match regenerated JSONs with 0 discrepancies (note: `number_check.md` is hand-maintained rather than auto-generated, previously spot-checked 35/35 decimal rows by Analyst and key estimates verified here).

## Non-blocking nits (no action)
- `MANIFEST.md:8` still mentions `./build.sh note` from `paper/`; `README.md` already gives the working `tectonic -X compile note.tex` command.
- `run_all.sh` is outside `MANIFEST.sha256` (which hashes `lab/`, `repro/`, `tools/`, `requirements.*`); its sha256 is pinned in `FROZEN.md`.

## Verdict: FREEZE
Wrote `FROZEN.md`.

## Safe one-line claim
"From the shipped bundle alone, with /workspace/lab hidden, all three result JSONs (shuffle null, official split-half IV, and E1 recency correction) regenerate identically on every non-machine leaf (259/259, 86/86 tests), and the canonical note and 5-page PDF match the regenerated estimates with 0 mismatches."
