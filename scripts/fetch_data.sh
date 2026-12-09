#!/bin/bash
# Restore the 21 EIA-930 BALANCE six-month files of the main analysis (2016 H1 to 2026 H1; public domain, not shipped to keep
# the repository small) into repro-bundle/lab/ba_peak_bias_growth/data/ and check each against the sha256 the frozen analysis
# used (repro-bundle/RESTORED_DATA.tsv). Files already present with the right sha256 are kept.
#   ./scripts/fetch_data.sh                 download from EIA (about 861 MB of CSV; needs network)
#   ./scripts/fetch_data.sh --from-dir DIR  copy from a local directory holding the same files, as .csv or .csv.gz (offline)
# On 7 December 2026 all 21 upstream files had the frozen sizes, and the two checked by sha256 (2018 H1, 2026 H1) were
# byte-identical. EIA regenerates these files and can revise them; a mismatch is reported as SHA256 DIFFERS and the run's
# hash gate will then refuse. The 2026 H2 file used by addendum E1 had already changed upstream, so it is shipped
# (repro-bundle/lab/ba_peak_bias_growth/depth/data/EIA930_BALANCE_2026_Jul_Dec.csv.gz) instead of fetched.
# Exit 0 = all 21 present and sha256-identical.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd); B="$ROOT/repro-bundle"; FROM=""
[ "${1:-}" = "--from-dir" ] && FROM=$(realpath "${2:?--from-dir needs a directory}")
ok=0; bad=0
while IFS=$'\t' read -r h n p url how; do
  f="$B/$p"; mkdir -p "$(dirname "$f")"
  if [ -f "$f" ] && [ "$(sha256sum "$f" | cut -d' ' -f1)" = "$h" ]; then ok=$((ok+1)); continue; fi
  if [ -n "$FROM" ]; then
    b=$(basename "$p"); s=$(find "$FROM" -type f \( -name "$b" -o -name "$b.gz" \) -print -quit)
    [ -n "$s" ] || { echo "   MISSING in $FROM: $b"; bad=$((bad+1)); continue; }
    case "$s" in *.gz) gzip -dc "$s" > "$f.part";; *) cp "$s" "$f.part";; esac
  else
    curl -fsSL --retry 3 --retry-all-errors --connect-timeout 30 --max-time 1800 --speed-limit 10000 --speed-time 120 -o "$f.part" "$url" \
      || { echo "   DOWNLOAD FAILED (curl rc=$?) $p"; rm -f "$f.part"; bad=$((bad+1)); continue; }
  fi
  if [ "$(sha256sum "$f.part" | cut -d' ' -f1)" = "$h" ]; then mv "$f.part" "$f"; ok=$((ok+1))
  else echo "   SHA256 DIFFERS (upstream changed?) $p"; rm -f "$f.part"; bad=$((bad+1)); fi
done < <(tail -n +2 "$B/RESTORED_DATA.tsv")
echo "   $ok of 21 EIA-930 files present and sha256-identical, $bad failed"; [ $bad = 0 ]
