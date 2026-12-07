#!/bin/bash
# Regenerate MANIFEST.sha256 (every shipped code/data/frozen-output file under lab/, plus repro/, tools/, requirements.lock; docs excluded).
cd "$(dirname "$0")/.." && find lab repro tools requirements.lock requirements.in -type f ! -path '*/__pycache__/*' ! -name '*.box-store-snap-*' -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > MANIFEST.sha256 && wc -l MANIFEST.sha256
