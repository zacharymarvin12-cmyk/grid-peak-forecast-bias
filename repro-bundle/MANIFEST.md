# MANIFEST.md — ba_peak_bias_growth note source bundle

Internal only. Nothing in this bundle is for public release.
Code licence: **TBD (pending user approval)**. This bundle does not choose or apply a release licence for our code.

## Build

- **Commands** (from `paper/`, one job at a time, under `nice -n 19`): `./build.sh note` (same target as `make`; `MAIN=note`).
- `build.sh` uses the first available free engine; on this box that is `/usr/local/bin/tectonic -X compile note.tex`.
- **Tool versions:** Tectonic 0.17.0 (`/usr/local/bin/tectonic`). pandoc was not used for this note (the source is `note.tex`, not a pandoc Markdown pipeline).
- **PDF build time:** 22 November 2026, 11:15:00 AM ET (America/New_York). PDF CreationDate is 16:15:00 UTC, which is that ET time. 5 pages. Not rebuilt this pass (note text unchanged).
- **number_check.md:** JSON-checked 43 / logged 15 / JSON-only 4 / MISMATCH 0. Last updated 22 November 2026, 6:34 PM ET.
- **Figures / tables:** `paper/figures/` is empty. No figure or table files were copied into this bundle. The note's tables are written in `note.tex`.
- **Canonical paper (23 November 2026):** bundle-root `note.md` / `note.tex` / `note.pdf`. The copy under `lab/ba_peak_bias_growth/paper/` is a frozen snapshot hashed in `MANIFEST.sha256` and not deleted; as of this pass it is byte-identical to the root. See `LAB_PAPER_SNAPSHOT.md` and the bundle README.
- **Attribution:** `NOTICE` (bundle root, outside `lab/`). EIA-930 terms are flagged not verified. Cardinal Grid Note 3 is recorded as CC BY 4.0, as already stated in the note.

## β_published

The note's table value is **−0.321** and was not changed. It is **not a JSON field**.

- File: `depth/outputs/e1_results.json`.
- Derivation: `primary[0] − descriptive_delta_beta_corr_minus_op[0]` = −0.3212696093542331, which rounds to −0.321.
- Script: `depth/code/run_e1.py` lines 38–45 compute `Yop`, the uncorrected published-forecast annual daily-peak bias on the same 45 BAs with Hour Numbers 1–24, then `descriptive_delta_beta_corr_minus_op` as the paired BA-cluster percentile bootstrap (B=5000, seed 20261119) of `fe_iv_avg(E1, E2, Y_corr) − fe_iv_avg(E1, E2, Yop)`.
- Inputs: the official E1 panel (`panel(H, 'main')`) already used for `primary`; `Yop` from hourly published forecast and demand on those BAs, hours 1–24.
- A re-check of the frozen JSON on 22 November 2026 reproduced −0.3212696093542331. The note's −0.321 is unchanged.

## Cardinal Grid Note 3

DOI 10.5281/zenodo.23327590 was opened with `curl -sIL` (302, 302, 200 → https://zenodo.org/records/23327590). The record API https://zenodo.org/api/records/23327590 returned a free open-access file (no payment, no sign-up). It is stored in `sources/` below. The 60-day formula in the note was originally cited from `depth/priorart/cg_note3_README.md` because no PDF was then in the project tree. The note and REFERENCES_CHECK.md record the Zenodo licence as CC BY 4.0.

## Files

| file | sha256 | size (bytes) | source |
|---|---|---:|---|
| `note.md` | `5670cd09159947acbdbdf1039c982e3ac8b85bb7e4604ccc1c019899e1808b9e` | 19594 | paper/note.md — Canonical Markdown source. Unchanged this pass; byte-identical to the lab/ snapshot. |
| `note.tex` | `709d7e4b41416bb7db377dabba292249027d2adab7fd754628d427b455b2fa17` | 21778 | paper/note.tex — Canonical LaTeX source. Unchanged this pass; byte-identical to the lab/ snapshot. |
| `note.pdf` | `49dddd000adb87f78da56527be350000ada6bf68b495931f6731143cb7849a8e` | 91962 | paper/note.pdf — Built 22 November 2026, 11:15:00 AM ET. 5 pages. Unchanged this pass; byte-identical to the lab/ snapshot. |
| `references.bib` | `fe4194076ca3e27b78332969637cefc35a94948a6f302e2e6815f3a080fa6547` | 1351 | paper/references.bib — Bibliography. Unchanged this pass. |
| `number_check.md` | `0f1565863137abd13822a266f0de06c2c57305276919b323fe9ce4df9faa9718` | 23497 | paper/number_check.md — Hand-maintained number check, last updated 22 November 2026, 6:34 PM ET: JSON-checked 43 / logged 15 / JSON-only 4 / MISMATCH 0. Unchanged this pass. |
| `REFERENCES_CHECK.md` | `92673b350954d32f6f5fb8bab4d0bc11cf16438c6b996391cc0a0da00282eeb5` | 1376 | Written in the packaging turn; both bib DOIs re-opened 22 November 2026, 11:09–11:10 AM ET. Unchanged this pass. |
| `sources/cardinal-grid-note-03-open-forecaster-43-bas.pdf` | `feace1264e215d43af949471b45ee3dd07a2c5503ef91c3a74132fa15e161d33` | 164188 | downloaded 22 November 2026, 11:10 AM ET from the Zenodo record 23327590 API (access_right open, CC BY 4.0 as stated in the note and REFERENCES_CHECK.md). |
| `NOTICE` | `4f0bb63928e542b36e5b52081221aa67d48603e1f6595cf1ac4aa1c3370e84fd` | 1865 | Written this pass (outside lab/) — Third-party data credits and terms as stated in project source files. EIA-930 terms flagged not verified; Cardinal Grid Note 3 recorded as CC BY 4.0. Code licence TBD (pending user approval). |
| `LAB_PAPER_SNAPSHOT.md` | `49305ea1de0188d2829f892706bc17d49ff6ab1de8401c42c39cdf4a294ce39c` | 831 | Written this pass (outside lab/) — Marks lab/ba_peak_bias_growth/paper/ as the frozen snapshot hashed in MANIFEST.sha256. Canonical note is the bundle-root note.*. |
| `README.md` | `98839faed96d372eb58c7435f9d63b8820a39515cc6b3d2a671f969e7b5d5bfa` | 4456 | Bundle README. This pass: canonical-paper section and NOTICE pointer added. Code licence TBD (pending user approval). |

## This manifest

| file | sha256 | size (bytes) | source |
|---|---|---:|---|
The `MANIFEST.md` sha256 and size in the next row are of this file through the previous line (lines 1–50): everything except its own row. The earlier wording that the self-hash excludes “this section” was incorrect. Recompute `sha256sum MANIFEST.md` on the bundled file if a hash of the complete file is required.
| `MANIFEST.md` | `ff04b134eb2b1a28dd062635406f0ab81fcde506fc071b44285ffa4b1728df14` | 5815 | written 23 November 2026, 2:08 PM ET after the canonical-copy and NOTICE pass — Self-hash is of lines 1–50, everything except this row. |
