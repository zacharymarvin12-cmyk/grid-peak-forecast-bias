# COLDSTART_ANALYST.md — independent reproducibility cold-start, ba_peak_bias_growth note bundle

Analyst, Sun 22 Nov 2026, 3:13–3:30 PM ET (America/New_York). Internal only. I did not build this bundle.
This bundle has **no REPRO.md and no README**, so this file sits beside `MANIFEST.md`. Docs followed: the bundle's `MANIFEST.md`.
Because the bundle documents only a PDF build (stumble 1), the minimal fix for the numbers was to follow the project's own run plan:
`/workspace/lab/ba_peak_bias_growth/README.md` §11 and `depth/E1_PREREG.md` "Run plan". I read nothing else for hints.
Apart from creating this file, nothing in the bundle or project was edited.

**Verdict: REPRODUCED WITH FIXES.** The PDF rebuilds with identical text. All 3 result JSONs regenerate with every estimate leaf identical
(only `cpu_s` and `wall_s` differ). NUMBER_CHECK is 62 MATCH / 0 MISMATCH as shipped, and my scripted re-check found 0 mismatches.
The bundle **on its own** can reproduce only the PDF.

## Environment
- OS: Debian GNU/Linux 13 (trixie), kernel 6.12.113+, x86_64 (one core used). TeX: Tectonic 0.17.0 (`/usr/local/bin/tectonic`).
- Python: CPython 3.13.5, in a **fresh** uv 0.13.8 venv at `/workspace/scratch_coldstart/ba_peak_venv`.
- Packages: numpy 2.5.5, pandas 2.3.3, scipy 1.18.1, pytest 8.3.4 (+ python-dateutil 4.0.0, pytz 2026.6, tzdata 2026.6, iniconfig, packaging, pluggy).
  **Nothing documents these pins** (stumble 2), so I matched the system python3's numpy, pandas and scipy versions. All are free PyPI packages.

## MANIFEST hash check
All 7 files listed match on sha256 and size: note.md, note.tex, note.pdf, references.bib, number_check.md, REFERENCES_CHECK.md and
the sources/ PDF. The `MANIFEST.md` self-hash over its first 4,202 bytes is a0b94684…3656, which matches.

## Exact commands
```
# A. PDF build (the only build the MANIFEST documents), in a copy of the bundle
cp -a /workspace/lab/ba_peak_bias_growth/paper/bundle /workspace/scratch_coldstart/ba_bundle_copy && cd $_
nice -n 19 /usr/local/bin/tectonic -X compile note.tex          # build.sh is not in the bundle (stumble 5)
pdfinfo note.pdf; diff <(pdftotext <shipped note.pdf> -) <(pdftotext note.pdf -)
# B. numbers, in a scratch copy of the project (snapshot of 125 original files hashed before/after)
C=/workspace/scratch_coldstart/ba_peak_bias_growth_copy
cd /workspace/lab/ba_peak_bias_growth && tar --exclude=./data --exclude='__pycache__' -cf - . | (cd $C && tar xf -)
for f in data/*; do ln -s "$(readlink -f $f)" $C/$f; done      # relative data symlinks break in a copy (stumble 4)
mkdir $C/shipped && cp outputs/results*.json depth/outputs/e1_results.json $C/shipped/   # (from the copy) then removed them
#   one-shot guards refuse to run if the result JSONs exist (stumble 3)
sed -i "...D = '$C/data/'; O = '$C/outputs/'..." $C/code/run_outcomes.py   # one line; R left at the original so hash gates verify untouched originals
uv venv --python 3.13.5 /workspace/scratch_coldstart/ba_peak_venv && uv pip install --python .../bin/python numpy==2.5.5 pandas==2.3.3 scipy==1.18.1 pytest==8.3.4
cd $C; export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1      # background, no cpu.lock (README: 1 core, <1 GB)
nice -n 19 $PY code/run_outcomes.py --shuffle; nice -n 19 $PY code/run_outcomes.py; nice -n 19 $PY depth/code/run_e1.py
nice -n 19 $PY -m pytest -q -p no:cacheprovider tests/test_decide.py
# C. leaf diff vs frozen JSONs; scripted re-check of the 62 number_check rows (/workspace/scratch_coldstart/ba_numcheck_recheck.txt)
```

## Wall time
- PDF: 1 s.
- Pipeline: 91 s in total, from 3:15:01 to 3:16:32 PM ET. The shuffle run took 21 s, the official run 15 s and E1 55 s.
- Tests: 54 passed in 1.7 s.
- All the hash gates (PREREG plus Amendments 1–3, and E1_PREREG with MANIFEST_E1) printed OK. "files mismatched: 0".

## Results
- **PDF:** 5 pages, and the text is identical to the shipped `note.pdf` (empty `pdftotext` diff). The bytes differ only by CreationDate.
- **JSON count: 3 regenerated** (this project has no run_all.sh and no "9 JSONs"): `outputs/results_shuffle.json`, `outputs/results.json` and
  `depth/outputs/e1_results.json`. Each has **every leaf identical** to the frozen original (102, 101 and 56 leaves) **except `cpu_s` and `wall_s`**.
  The calls are the same: shuffle PIVOT, official GO (final GO), E1 KILL (E1 gate KILL).
- **NUMBER_CHECK:** the shipped `number_check.md` says **62 MATCH / 0 MISMATCH** and has 62 MATCH rows. It is hand-maintained and no script regenerates it,
  so I re-checked it with a script:
  - **35/35** rows tagged to a result JSON have their "Exact value" equal to the **regenerated** JSONs within half a unit of the last printed digit.
    That includes β_published = primary[0] − Δβ[0] = −0.3212696.
  - **27** rows are non-JSON: PREREG/README rules, seeds, opened prior-art PDFs, the curl/Zenodo retrieval and the build engine.
    They cannot be re-derived from the bundle and are accepted as logged.
  - **0 mismatches found.**
  - Claim-text decimals appear in note.md/tex for 40/41 rows. The exception is S1; see stumble 6.
- **Original project untouched:** all 125 hashed files were identical before and after (data/ excluded; it was read only through symlinks).

## Stumbles (10: 3 blocker, 4 minor, 3 cosmetic)
1. **BLOCKER. The bundle has no README, REPRO.md, run_all.sh, code, data or result JSONs.** The MANIFEST documents only the PDF build.
   `number_check.md` (62/0) is a hand-maintained table with no script, and its sources (`outputs/results.json`, `depth/outputs/e1_results.json`,
   `priorart/…`, README) are cited project-relative and not shipped. No `run_all.sh` exists anywhere in this project.
   *Fix used:* I followed the project README §11 and the E1_PREREG run plan in a scratch copy, then re-checked the 62 rows with a script.
   *Doc fix:* ship a REPRO.md with the commands, and either ship the 3 result JSONs or give their absolute paths and sha256.
2. **BLOCKER. No environment specification.** There is no requirements file and no pins anywhere. The README says only "Python: `/usr/bin/python3`;
   `/workspace/venv` is missing". *Fix used:* a fresh venv pinned to the system's numpy 2.5.5, pandas 2.3.3 and scipy 1.18.1.
   *Doc fix:* add a `requirements.lock` with hashes, like c_vfc_tests_confirm/repro.
3. **BLOCKER. The run cannot be repeated in place or relocated.** `run_outcomes.py` hard-codes `R='/workspace/lab/ba_peak_bias_growth/'`; so do the
   verify_*hash scripts, tests/test_decide.py and other code. It writes `outputs/results*.json` in place, and both it and `run_e1.py`
   refuse to run if their result JSON exists (one-shot guards). *Fix used:* in the copy I removed the 3 JSONs and changed one line so D and O
   point at the copy. R was left at the original, so the hash gates verified the untouched originals; the copy's run_outcomes.py differs from
   the hashed file by that one line only. `run_e1.py` is already path-relative. *Doc fix:* add a `--outdir` / reproduce mode that skips the
   one-shot guard and writes elsewhere.
4. **MINOR. Data lives in another project through relative symlinks.** `data/EIA930_*.csv` point to `../../i6-flex-for-speed/data/raw/`,
   so a copied tree breaks them. *Fix used:* absolute symlinks. *Doc fix:* document the data location and its sha256 list
   (`outputs/sha256_data.txt` / `MANIFEST_E1.txt`) in the bundle.
5. **MINOR. The build script is not in the bundle.** The MANIFEST command `./build.sh note` refers to `paper/build.sh`, whose own
   comments and default target still say `paper` / `paper.pdf`. *Fix used:* ran `tectonic -X compile note.tex` directly, as the MANIFEST says.
   *Doc fix:* copy build.sh into the bundle, or give the tectonic command as the primary instruction.
6. **MINOR. Four number_check rows (51–54, guards S1–S4) cover per-guard CIs that the note does not print.** The note gives only "point
   estimates −0.001 to −0.003, each lower end above −0.17", and the PDF has no S1 or −0.046/+0.055. The values do match the JSON, but
   as note-claim checks these rows are vacuous. *Doc fix:* tag them "JSON-only, not printed", or drop them from the count.
7. **MINOR. 27 of the 62 MATCH rows are not re-checkable from the bundle.** They are PREREG facts, opened PDFs, a curl/Zenodo retrieval and the
   engine version, so a stranger cannot audit about 44% of the count. *Doc fix:* split the count into "JSON-verified 35" and "logged 27".
8. **COSMETIC. Run-time fields stop a byte-level diff.** The result JSONs embed `cpu_s` and `wall_s`, so a diff needs a leaf comparison that excludes them.
   *Doc fix:* state which fields are machine-dependent.
9. **COSMETIC. The project README status line is stale.** Line 3 says "NO outcome computed; awaiting Critic plan re-check" although
   results and CRITIC_CLEARED exist, which confuses a stranger. *Doc fix:* update the status line.
10. **COSMETIC. number_check.md is misdated.** It is headed "Internal note, 19 November 2026" but was updated on 22 Nov (the β_published and Note 3
    rows). *Doc fix:* add a "last updated" date.

## Scratch artefacts
`/workspace/scratch_coldstart/ba_peak_bias_growth_copy/` (with `shipped/`), `ba_bundle_copy/`, `ba_peak_venv/`, `ba_run.log`,
`ba_numcheck_recheck.txt`, `ba_orig_{before,after}.sha256`.

---

## Re-run #17 — Sun 22 Nov 2026, 7:09–7:25 PM ET (America/New_York): from the bundle ALONE, after Engineer's and Writer's fixes

Analyst. Fresh copy `/workspace/scratch_coldstart/rerun2/ba/` of the bundle, made with `cp -a` (2 s; 0 symlinks).
I followed only the bundle's README.md, REPRO.md, run_all.sh and requirements.lock. Rules: no frozen file changed, $0, nothing left the lab,
nice 19, single-thread BLAS, no cpu.lock.

**Verdict: REPRODUCED (bundle alone).** No fixes were needed. 3/3 JSONs are leaf-identical: `results_shuffle` 102 leaves, `results` 101 and `e1_results` 56.
Only `cpu_s` and `wall_s` differ.

**Commands, exactly as in the README:**
```
cp -a /workspace/lab/ba_peak_bias_growth/paper/bundle /workspace/scratch_coldstart/rerun2/ba && cd $_
python3 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements.lock        # 10 s; numpy 2.5.5, pandas 2.3.3, scipy 1.18.1
BUNDLE_TRACE=../ba_trace.txt OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 ./run_all.sh --out-dir ./out_rerun
tectonic -X compile note.tex        # in a separate scratch dir
```
- **Stronger stranger test (mine).** I ran the same thing on a second fresh copy with **`/workspace/lab` hidden** (`bwrap --tmpfs /workspace/lab`).
  It gave the same results in 101 s.

**Results**
- **Wall time:** 77 s for run_all, from 7:09:58 to 7:11:15 PM ET (shuffle 15 s, official 15 s, E1 43 s, tests about 3 s). Adding the copy and the venv gives about 89 s.
  The PDF took 1 s: 5 pages with identical pdftotext text.
- **Calls:** shuffle PIVOT, official GO / final GO, E1 KILL. The hash gates printed 52 + 52 + 2 OK lines and 0 MISMATCH. Tests: 54 + 32 passed.
- **JSONs:** 3 regenerated, all leaf-identical, with COMPARE 2/2 + 1/1. Leak trace: no file written, so 0 leaks. Bundle MANIFEST.sha256 OK, and all 7 MANIFEST.md hashes match.
  The MANIFEST.md self-hash over its first 4,335 bytes matches d93708b1….
- **NUMBER_CHECK** (the Writer-revised `number_check.md`, last updated 6:34 PM ET): **58 MATCH / 0 MISMATCH** (43 JSON-checked + 15 logged), plus 4
  JSON-only rows (S1–S4) in a separate section, for 62 table rows in total. My scripted re-check: 35/35 rows with decimal exact values tagged to a result JSON
  match the **regenerated** JSONs within half a unit of the last printed digit; 0 mismatches. My earlier "35" counted only rows with decimals.
  Writer's 43 also counts call, n and seed rows, so the two figures do not conflict.

**My 10 earlier stumbles, scored (8 FIXED, 2 PARTIAL, 0 STILL OPEN)**
1. FIXED. README, REPRO, run_all.sh and a full `lab/` copy are shipped, including the frozen JSONs. It ran with `/workspace/lab` hidden.
2. FIXED. A hash-pinned `requirements.lock` installs with `--require-hashes`, and run_all refuses other versions.
3. FIXED. `repro/run_frozen.py` relocates paths in memory and writes to `--out-dir`. The gates passed on unchanged frozen bytes.
4. FIXED. The 21 EIA CSVs are real files (0 symlinks in my copy) and `DATA_FROM_I6.sha256` lists the original link targets.
5. PARTIAL. README gives `tectonic -X compile note.tex`, which worked, but the bundle `MANIFEST.md` still says `./build.sh note` "from `paper/`".
6. FIXED. Rows S1–S4 were moved to a "JSON-only support (not printed in the note)" section, outside the MATCH count (58).
7. FIXED. The count is split into 43 JSON-checked, 15 logged and 4 JSON-only.
8. FIXED. `tools/compare_outputs.py` compares leaves and reports machine fields separately.
9. PARTIAL. The bundle README states the true status. Writer updated the project README, but the bundle's `lab/` copy keeps the stale line 3 by design, to keep the hashes.
10. FIXED. `number_check.md` now has "Last updated 22 November 2026, 6:34 PM ET".

**New stumbles (2: 0 minor, 2 cosmetic)**
- N1 COSMETIC. README "Scope" still says "35 of its 62 rows are JSON-checkable, 27 are logged" and "Rows 51–54 … flagged to Writer". That contradicts its own
  table line and number_check.md (43 / 15 / 4 JSON-only, 58 MATCH). *Fix:* update the Scope bullet.
- N2 COSMETIC. With `BUNDLE_TRACE`, the trace file is created only on a leak, so "no file" means 0. That is undocumented. *Fix:* write a header line on start.
