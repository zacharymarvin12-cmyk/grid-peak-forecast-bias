# MANIFEST

Local release candidate of the base-load growth / day-ahead peak bias note. Copyright © 2026 Zachary Marvin.
Code: MIT (`LICENSE`). Paper: CC BY 4.0 (`LICENSE-paper`). Every file's sha256 is in `SHA256SUMS`.

## Provenance

| Item | Value |
|---|---|
| Frozen bundle (source of `repro-bundle/`) | `ba_peak_bias_growth/paper/bundle/`, MANIFEST.sha256 sha256 `72e592e22c7ff7d041953f595757f8d960f2d69414cc12a0e17a06f2a00894aa` (130 files, all verified OK before copying) |
| Reviewed note PDF (frozen) | `49dddd000adb87f78da56527be350000ada6bf68b495931f6731143cb7849a8e` (5 pages) |
| Public note PDF (`paper/note.pdf`) | `cf4c5d7e7c17d76905377cef203ee6e387a68d3dafc66e9920dc476fc1f76883` (5 pages; SOURCE_DATE_EPOCH=1796662800; two builds byte-identical) |
| Public note sources | `paper/note.md` `ace356465aaaa6400871b41725f24114ae811dc04b18f3ab8378f5d09f39ac42`, `paper/note.tex` `2e0ab0c4b795bdd1e4355f743a770174552f8641ac07e28eef60f2bf7bbbe45f` |
| Errata | `errata/` copied verbatim from the project's Critic-cleared errata folder (`errata/ERRATA.sha256`) |

## Differences from the frozen bundle

1. Not shipped (7 files, listed with sha256, size, reason and source in `repro-bundle/NOT_SHIPPED.tsv`): six third-party
   prior-art documents (Cardinal Grid Notes 1 and 3 material, an arXiv page, two other saved documents) and a NOAA ISD-Lite
   download-check sample. None is read by any analysis step. The frozen bundle's `sources/` copy of Cardinal Grid Note 3
   (not in the frozen manifest) is also not shipped.
2. EIA-930 data: the 21 files of the main analysis (861 MB of CSV) are not in git; `scripts/fetch_data.sh` restores them and checks
   the frozen sha256 (`repro-bundle/RESTORED_DATA.tsv`). The 2026 H2 file (already revised upstream) is shipped as `.csv.gz`
   (`gzip -9n`, deterministic); its decompressed bytes equal the frozen hash.
3. `repro-bundle/run_all.sh`: manifest gate switched to `MANIFEST.release.sha256` (`scripts/run_all.sh.diff`).
4. Added: `repro-bundle/MANIFEST.release.sha256`, `repro-bundle/NOT_SHIPPED.tsv`.

## Public note vs reviewed note

`paper/RELEASE_EDITS.diff` lists every change: author line ("Autonomous Research Lab" -> Zachary Marvin), the
"INTERNAL ONLY" / "Not for circulation" banners removed, the internal-only sentences replaced by the licence line, and PDF
metadata (author, keywords). `scripts/check_release_paper.py` checks word by word (md, tex and PDF text) that nothing else,
and no number, changed.

## Files

The tracked file list and sha256 of every file are in `SHA256SUMS`. Largest: the shipped 2026 H2 EIA-930 `.csv.gz` (6.8 MB). No file
exceeds 50 MB. The 21 restored EIA files (861 MB) are not tracked.
