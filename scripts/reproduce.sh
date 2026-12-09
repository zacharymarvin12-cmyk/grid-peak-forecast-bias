#!/bin/bash
# Reproduction of the ba_peak note's numbers from a fresh clone.
#   ./scripts/reproduce.sh [OUTDIR]          (default OUTDIR: .repro-work/run; must not exist or be empty)
# Environment:
#   DATA_FROM_DIR=/dir  restore the 21 EIA-930 files from a local directory (.csv or .csv.gz) instead of downloading
#   WHEELHOUSE=/dir   install the hash-pinned Python packages from a local wheel directory (no network)
#   PYTHON=/path      interpreter used to create .venv (CPython 3.13 was used)
# Steps: 1) SHA256SUMS of this package; 2) the frozen-manifest split (scripts/verify_bundle_split.py);
#        3) restore the 21 EIA-930 files of the main analysis (scripts/fetch_data.sh; download or DATA_FROM_DIR) and
#           decompress the shipped 2026 H2 file (sha256 checked again by step 5);
#        4) .venv from repro-bundle/requirements.lock (pip --require-hashes);
#        5) repro-bundle/run_all.sh: MANIFEST.release.sha256 gate, shuffle run, official run, addendum E1, tests,
#           leaf-by-leaf comparison with the frozen outputs;
#        6) scripted number check of the public paper (paper/note.md, paper/note.tex) against the result JSONs;
#        7) Erratum E-1 rerun (errata/rerun_beta_published_ci.py);
#        8) scripts/check_release_paper.py (public paper vs reviewed note: only licence/author/banner text differs).
# Exit 0 = reproduced.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd); B="$ROOT/repro-bundle"
OUT=$(realpath -m "${1:-$ROOT/.repro-work/run}")
cd "$ROOT"
echo "== 1. SHA256SUMS"; sha256sum --quiet -c SHA256SUMS && echo "   OK ($(wc -l < SHA256SUMS) files)"
echo "== 2. frozen manifest split"; python3 scripts/verify_bundle_split.py
echo "== 3. EIA-930 data: restore 21 files (scripts/fetch_data.sh) and decompress the shipped 2026 H2 file"
if [ -n "${DATA_FROM_DIR:-}" ]; then ./scripts/fetch_data.sh --from-dir "$DATA_FROM_DIR"; else ./scripts/fetch_data.sh; fi
gz="$B/lab/ba_peak_bias_growth/depth/data/EIA930_BALANCE_2026_Jul_Dec.csv.gz"; csv="${gz%.gz}"
[ -f "$csv" ] || { nice -n 19 gzip -dc "$gz" > "$csv.part" && mv "$csv.part" "$csv"; }; echo "   2026 H2 file decompressed (sha256 checked by step 5)"
echo "== 4. venv"
if [ ! -x "$ROOT/.venv/bin/python" ]; then
  "${PYTHON:-python3}" -m venv "$ROOT/.venv"
  if [ -n "${WHEELHOUSE:-}" ]; then "$ROOT/.venv/bin/pip" install --quiet --no-index --find-links "$WHEELHOUSE" --require-hashes -r "$B/requirements.lock"
  else "$ROOT/.venv/bin/pip" install --quiet --require-hashes -r "$B/requirements.lock"; fi
fi
echo "== 5. repro-bundle/run_all.sh"
mkdir -p "$(dirname "$OUT")"   # tee below opens "$OUT.run_all.log" before run_all.sh creates the directory
nice -n 19 "$B/run_all.sh" --python "$ROOT/.venv/bin/python" --out-dir "$OUT" | tee "$OUT.run_all.log"
grep -q "^SUMMARY: 2/2" "$OUT/COMPARE.txt" && grep -q "^SUMMARY: 1/1" "$OUT/COMPARE.txt" || { echo "   COMPARE did not report 2/2 and 1/1 identical"; exit 1; }
echo "== 6. number check of the public paper"
python3 scripts/number_check/number_check.py scripts/number_check/config.json --tsv "$OUT/number_check.tsv" | tee "$OUT/number_check.jsonl" \
  | python3 -c "import json,sys; [print('  ', d['paper'], {k: d['counts'].get(k, 0) for k in ('MATCH','MATCH_WEAK','MISMATCH','UNMAPPED')}) for d in map(json.loads, sys.stdin)]"
echo "== 7. Erratum E-1 rerun"
PYTHONDONTWRITEBYTECODE=1 nice -n 19 "$ROOT/.venv/bin/python" errata/rerun_beta_published_ci.py
echo "== 8. public paper vs reviewed note"
python3 scripts/check_release_paper.py
echo "== reproduced"
