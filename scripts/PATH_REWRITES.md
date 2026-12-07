# Path handling and the one change to the frozen bundle

All paths in this package's own files (README, scripts, number-check config, errata rerun) are relative to the repository root.

## Frozen files keep their absolute paths

The frozen analysis scripts under `repro-bundle/lab/ba_peak_bias_growth/` hard-code `/workspace/lab/...` (the lab machine's
layout). Their bytes are registered in the pre-registration and amendment hash gates, so they are not edited.
`repro-bundle/run_all.sh` puts `repro-bundle/tools/pathshim` on `PYTHONPATH`; its `sitecustomize.py` rewrites the string
`/workspace/lab` to `repro-bundle/lab` **in memory at import time**, only for Python sources inside the bundle. Nothing on disk
changes. With `BUNDLE_TRACE` set, any open of a `/workspace/lab` path outside the bundle is logged. The cold start of this
package ran with `/workspace/lab` hidden, no network, and logged 0 such opens.

`errata/rerun_beta_published_ci.py` does the same for the verbatim erratum script `errata/beta_published_ci.py`: it reads the
script, replaces its project root with `repro-bundle/lab/ba_peak_bias_growth` in memory, runs it, and compares the result with
`errata/beta_published_ci.json`.

## The one edit inside repro-bundle/

`repro-bundle/run_all.sh` checked the full frozen manifest `MANIFEST.sha256` (130 files). Seven of those files are not shipped
(third-party prior-art documents and a NOAA download-check sample; see `repro-bundle/NOT_SHIPPED.tsv`). The gate now checks
`repro-bundle/MANIFEST.release.sha256`, which is the frozen manifest minus exactly those seven lines. The two-line change is in
`scripts/run_all.sh.diff`. `scripts/verify_bundle_split.py` proves that `MANIFEST.release.sha256` + `NOT_SHIPPED.tsv` equal
`MANIFEST.sha256` line for line (123 + 7 = 130), and that every shipped file matches its frozen hash. `MANIFEST.sha256` itself
is shipped unchanged.

The 21 EIA-930 files of the main analysis are not in git; `scripts/fetch_data.sh` restores them to their frozen paths
(`repro-bundle/RESTORED_DATA.tsv`). The 2026 H2 file is shipped as `.csv.gz` (`gzip -9n`) and decompressed next to it by
`scripts/reproduce.sh` step 3. The run_all gate then checks every CSV against its frozen sha256.
