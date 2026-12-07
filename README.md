# Contemporaneous Base-Load Growth and Day-Ahead Peak Forecast Bias at U.S. Balancing Authorities, 2020–25

Research note, 19 November 2026 (America/New_York), with a pre-registered addendum (E1).

Public release. Copyright and authorship: Zachary Marvin. The public repository is [https://github.com/zacharymarvin12-cmyk/grid-peak-forecast-bias](https://github.com/zacharymarvin12-cmyk/grid-peak-forecast-bias).

**This is an association, not a causal estimate.** It does not explain the fleet-wide rise in peak under-forecasting and does not identify a mechanism. It is not a forecasting product.

## Licences

- **Code** (analysis, tests and reproduction scripts): MIT. See `LICENSE`.
- **Paper text** (`paper/note.md`, `paper/note.tex`, `paper/note.pdf`): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See `LICENSE-paper`.
- **Copyright holder and author:** Zachary Marvin.
- **Data:** U.S. EIA Form EIA-930 BALANCE six-month files, public domain (source: U.S. Energy Information Administration). The 21 files of the main analysis are not shipped (to keep the repository small): `scripts/fetch_data.sh` downloads them and checks each sha256. The one file EIA has already revised since the analysis (2026 H2, used by addendum E1) is shipped unmodified, gzip-compressed. Cited prior art (Cardinal Grid Notes 1 and 3, CC BY 4.0) is credited in `NOTICE` and not redistributed.

## Headline result

Formal call **GO**, accepted as an association only (the pre-registered shuffled-null run is PIVOT, not GO, so the shuffle gate passed):

> Across 46 US balancing authorities in 2020–25, years when a BA's base-load (10th-percentile) demand grew faster than its own norm saw more negative day-ahead peak forecast bias: about −0.3 pp per %/yr of growth (split-half IV, 95% CI −0.56 to −0.14; half-matched check −0.22). It is an association that does not explain the fleet-wide rise or identify a mechanism.

Point estimate: split-half IV −0.31 [−0.56, −0.14]; half-matched D9 −0.22 [−0.40, −0.08]. Addendum E1 (pre-registered) has formal call **KILL**: after each BA's published forecast is corrected by its own median error over the previous 60 days, no slope steeper than about −0.05 pp per %/yr remains (n = 45). Two post-freeze errata are in `ERRATA.md`.

## What is in this package

| Path | Role |
|---|---|
| `paper/note.pdf`, `paper/note.tex`, `paper/note.md`, `paper/references.bib` | Public note: a licence-cleaned rebuild of the reviewed note (5 pages). |
| `paper/RELEASE_EDITS.diff` | Every change from the reviewed note: author, licence line, "internal / not for circulation" banners, and lab-machine paths replaced by repo-relative paths. No number changed. |
| `paper/build.sh` | PDF rebuild with tectonic from your `PATH`. |
| `ERRATA.md`, `errata/` | Two errata cleared by an independent reviewer, recorded after the freeze, shipped verbatim, with a rerun script. |
| `repro-bundle/` | The frozen, reviewed reproduction bundle: code, hash registers, pre-registration, amendments, frozen outputs, tests. |
| `repro-bundle/RESTORED_DATA.tsv` | The 21 EIA-930 files of the main analysis (2016 H1–2026 H1, 861 MB as CSV): sha256, size and EIA URL. Not in git; restored by `scripts/fetch_data.sh`. |
| `repro-bundle/lab/ba_peak_bias_growth/depth/data/EIA930_BALANCE_2026_Jul_Dec.csv.gz` | The 2026 H2 file read by addendum E1 (6.8 MB compressed, 37 MB as CSV), shipped because EIA has since revised it upstream. |
| `repro-bundle/NOT_SHIPPED.tsv`, `repro-bundle/MANIFEST.release.sha256` | The 7 frozen files not shipped (third-party prior-art documents, a NOAA download-check sample), and the frozen manifest minus those 7. |
| `scripts/reproduce.sh` | One-command reproduction (below). |
| `scripts/number_check/` | Scripted check of every number in the public note against the result JSONs. |
| `scripts/check_release_paper.py`, `scripts/verify_bundle_split.py` | Public note vs reviewed note; frozen-manifest split check. |
| `scripts/fetch_data.sh` | Download the 21 EIA files (or copy them with `--from-dir`, as `.csv` or `.csv.gz`) and check them against the frozen sha256. |
| `scripts/PATH_REWRITES.md`, `scripts/run_all.sh.diff` | The one change to the frozen bundle (its manifest gate) and how absolute lab paths are handled. |
| `NOTICE`, `CITATION.cff`, `MANIFEST.md`, `SHA256SUMS` | Third-party terms, citation, inventory and checksums. |

## Reproduce (Linux, CPython 3.13, a few minutes after the downloads)

```bash
git clone <this repository> && cd <repository>
./scripts/reproduce.sh            # downloads the 21 EIA files (861 MB) and the pinned Python packages (pip --require-hashes)
DATA_FROM_DIR=/path/to/eia WHEELHOUSE=/path/to/wheels ./scripts/reproduce.sh   # fully offline, from local copies
```

On 7 December 2026 all 21 upstream EIA files had their frozen sizes and the two checked by sha256 (2018 H1, 2026 H1) were byte-identical. EIA regenerates these files; if one is revised, `fetch_data.sh` reports `SHA256 DIFFERS` and the run stops, because the hash gate accepts only the exact bytes used.

Expected: shuffle run PIVOT, official run GO (final GO), addendum E1 KILL; tests 54 + 32 passed; all three result JSONs leaf-identical to the frozen outputs on every non-machine field (only `cpu_s` and `wall_s` differ); number check of the public note 0 MISMATCH (note.md 154 MATCH + 21 MATCH_WEAK; note.tex 153 + 23); Erratum E-1 rerun identical; `check_release_paper.py` prints `RESULT: OK`.

## Rebuild the public PDF

```bash
cd paper && ./build.sh     # tectonic 0.17.0 on PATH; SOURCE_DATE_EPOCH=1796662800
```

Two offline builds of the shipped sources were byte-identical (sha256 in `MANIFEST.md`).

## Historical labels inside repro-bundle/

`repro-bundle/` is kept byte-identical (apart from the one-line manifest gate in `run_all.sh`, see `scripts/run_all.sh.diff`) so its hash gates and the frozen-stage reruns still pass. Those files are not the public paper. Their old "internal only", "licence TBD" and "do not publish" banners are historical and are superseded by this package's `LICENSE`, `LICENSE-paper` and `NOTICE`. They also contain the lab's internal role labels for its AI agents (the reviews were done by AI agents; this README and the public note use neutral wording such as "an independent reviewer") and absolute lab-machine path literals, which `repro-bundle/tools/pathshim` rewrites in memory at run time.

**Provenance note.** Internal lab identifiers remain in the frozen record under `repro-bundle/` for hash integrity: internal agent role labels and absolute lab-machine paths. No internal agent ids or storage ids were found there, and none appear in any file outside `repro-bundle/`.

## Limitations

See the note's Limitations section. In short: the result is an association with no identified mechanism, and it does not explain the fleet-wide rise; the lagged-exposure check D8 (−0.058 [−0.199, +0.104]) includes zero, so the link is with contemporaneous growth only, and a BA-specific within-year demand shock would produce the same pattern; confidence that |β| ≥ 0.25 is LOW–MEDIUM; P10 is an unverified proxy for base load; and in addendum E1 the recency-corrected forecast removes the slope. EIA may also revise the six-month files after download; this package ships the exact bytes used.
