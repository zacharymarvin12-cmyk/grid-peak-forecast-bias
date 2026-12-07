#!/bin/bash
# Rebuild paper/note.pdf from paper/note.tex with tectonic 0.17.0 on PATH (note.tex is hand-maintained; note.md is its
# Markdown twin, not a build input). SOURCE_DATE_EPOCH is fixed (2026-12-07 17:00:00 UTC), so builds are byte-identical.
set -euo pipefail
cd "$(dirname "$0")"
export SOURCE_DATE_EPOCH=1796662800 FORCE_SOURCE_DATE=1
command -v tectonic >/dev/null 2>&1 || { echo "tectonic not on PATH (tectonic 0.17.0 was used)" >&2; exit 1; }
# Offline: TECTONIC_ARGS=--only-cached with TECTONIC_CACHE_DIR pointing at a filled tectonic cache.
tectonic -X compile ${TECTONIC_ARGS:-} note.tex
sha256sum note.pdf
