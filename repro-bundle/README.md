# ba_peak_bias_growth note — self-contained source + reproduction bundle

Internal only. Licence: **TBD (pending user approval)**. Do not publish. Built by Engineer, 22 Nov 2026 (America/New_York).
Status: official call **GO** (final GO; shuffle PIVOT), Critic-cleared; addendum E1 **KILL**.

## What is here
| Path | What |
|---|---|
| `note.md`, `note.tex`, `note.pdf`, `references.bib`, `sources/` | the note (unchanged; covered by `MANIFEST.md`, incl. its self-hash) |
| `number_check.md`, `REFERENCES_CHECK.md` | hand-maintained claim check (JSON-checked 43 / logged 15 / JSON-only 4 / MISMATCH 0) and reference check — see `WRITER_FLAGS.md` |
| `lab/ba_peak_bias_growth/` | full copy of the project (code, hash registers, frozen outputs, tests) with the **21 EIA-930 CSVs copied as real files** (the project's `data/` holds 17 symlinks into `i6-flex-for-speed/data/raw/`; replaced by copies, 821 MB) + `depth/data/` (36 MB) |
| `repro/run_frozen.py` | runs a frozen script unchanged on disk, relocated and redirected to `--out-dir` (REPRO.md §3) |
| `tools/pathshim/`, `tools/compare_outputs.py` | in-memory path relocation for imports/tests; leaf-by-leaf JSON comparison |
| `run_all.sh` | one command: shuffle run → official run → E1 → tests → comparison |
| `requirements.in`, `requirements.lock` | hash-pinned env: numpy 2.5.5, pandas 2.3.3, scipy 1.18.1, pytest 8.3.4 (the versions of the system python3 that made the frozen outputs) |
| `DATA_FROM_I6.sha256` | sha256 of the 17 CSVs that were symlinks into i6-flex-for-speed, with their original link targets |
| `MANIFEST.sha256` | sha256 of every file in `lab/`, `repro/`, `tools/`, requirements (incl. each data CSV); checked by `run_all.sh` |
| `WRITER_FLAGS.md` | Writer flags (rows 51–54 etc.); all 4 resolved by Writer 22 Nov 6:34 PM ET |
| `COLDSTART_ANALYST.md`, `COLDSTART_ENGINEER.md` | cold-start reports before / after this bundle was made self-contained |

## Quick start (Linux, Python 3.13; no network after the pip install)
```bash
cd <this bundle>
python3 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements.lock
./run_all.sh --out-dir ./out_rerun          # ~2 min, 1 core, < 1 GB RAM
```
Outputs: `<out-dir>/results_shuffle.json`, `results.json`, `e1_results.json`, logs, `COMPARE.txt`. The shipped frozen outputs in
`lab/.../outputs/` and `lab/.../depth/outputs/` are never written (an out-dir under `lab/` is refused; a non-empty one needs `--force`).
Expected: shuffle PIVOT, official GO / final GO, E1 KILL; tests 54 + 32 passed; `COMPARE.txt` 3/3 JSONs identical on every
non-machine leaf (only `cpu_s` and `wall_s` differ).

## Data
EIA-930 BALANCE files 2016 H1 – 2026 H1 (`lab/ba_peak_bias_growth/data/`, public EIA downloads; per-file sha256 in
`lab/ba_peak_bias_growth/outputs/sha256_data.txt`, `MANIFEST_amendment3.txt` and the bundle `MANIFEST.sha256`); E1 also uses
`depth/data/EIA930_BALANCE_2026_Jul_Dec.csv` and `depth/data/SHA256SUMS`. All hash gates verify these copies at run time.

## PDF
`tectonic -X compile note.tex` (Tectonic 0.17.0) rebuilds `note.pdf` with identical text (only CreationDate differs). The project's
`paper/build.sh` is not needed.

## Scope and limits
- Reproduces the 3 result JSONs from raw data. `number_check.md` is hand-maintained; no script regenerates it. Since Writer's
  6:34 PM ET update: 58 MATCH = 43 JSON-checked + 15 logged (PREREG rules, seeds, prior-art PDFs, retrieval, engine), plus 4
  JSON-only S1–S4 guard rows not printed in the note, 0 MISMATCH (recounted by Engineer; see WRITER_FLAGS.md).
- Run-time fields `cpu_s`, `wall_s` are machine-dependent.

## Canonical paper copy

The **canonical** note is at the bundle root: `note.md`, `note.tex`, `note.pdf` (plus `number_check.md`, `references.bib`). The copy under `lab/ba_peak_bias_growth/paper/` is a **frozen snapshot**, hashed in `MANIFEST.sha256`; it was not deleted, so that manifest still verifies. As of 23 November 2026 the two copies are byte-identical. See `LAB_PAPER_SNAPSHOT.md`.

## Attribution

Third-party data and cited sources are listed in `NOTICE`. Code licence: **TBD (pending user approval)**. EIA-930 files are described in the note and this README as public EIA downloads from https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/; no licence text was found in project source files (terms not verified). Cardinal Grid Note 3 is recorded as CC BY 4.0 (Zenodo), as already stated in the note.
