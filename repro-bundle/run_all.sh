#!/bin/bash
# ba_peak note bundle — one-command reproduction of the 3 result JSONs from the EIA-930 data shipped in lab/ (no network).
#   ./run_all.sh [--out-dir DIR] [--python PY] [--force] [--no-test]
#     --out-dir DIR  where every output goes (default ./out_rerun). Never anything under lab/ (the shipped frozen outputs).
#                    Refuses a non-empty DIR unless --force.
#     --python PY    interpreter of a venv built from requirements.lock (default ./.venv/bin/python)
#     --no-test      skip the project test suites
# Order (as the frozen run plan requires): shuffle timing run -> official run -> E1 (run_e1.py), then tests, then a leaf-by-leaf
# comparison with the shipped JSONs. The frozen scripts run unchanged on disk through repro/run_frozen.py (see REPRO.md).
# nice 19, OMP_NUM_THREADS=1, one core, < 1 GB RAM, ~1.5-2 min.
set -euo pipefail
B=$(cd "$(dirname "$0")" && pwd)
OUT="$B/out_rerun"; PY="$B/.venv/bin/python"; FORCE=0; TEST=1
while [ $# -gt 0 ]; do case "$1" in
  --out-dir) OUT="$2"; shift 2;; --out-dir=*) OUT="${1#*=}"; shift;;
  --python) PY="$2"; shift 2;; --force) FORCE=1; shift;; --no-test) TEST=0; shift;;
  -h|--help) sed -n 2,11p "$0"; exit 0;; *) echo "unknown argument: $1" >&2; exit 64;; esac; done
OUT=$(realpath -m "$OUT")   # resolve WITHOUT creating, so a refused path leaves nothing behind
case "$OUT/" in "$B/lab/"*|"$B/") echo "REFUSED: --out-dir $OUT is inside the shipped bundle content (lab/)" >&2; exit 2;; esac
if [ -d "$OUT" ] && [ -n "$(ls -A "$OUT")" ] && [ $FORCE = 0 ]; then echo "REFUSED: $OUT is not empty (use a new --out-dir, or --force to overwrite files there)" >&2; exit 2; fi
mkdir -p "$OUT"
[ -x "$PY" ] || { echo "missing $PY -- create it: python3 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements.lock" >&2; exit 1; }
"$PY" -c "import sys,numpy,pandas,scipy; sys.exit(0 if sys.prefix!=sys.base_prefix and (numpy.__version__,pandas.__version__,scipy.__version__)==('2.5.5','2.3.3','1.18.1') else 'REFUSED: not a venv with the pinned numpy 2.5.5 / pandas 2.3.3 / scipy 1.18.1')"
LAB="$B/lab"; P="$LAB/ba_peak_bias_growth"
export BUNDLE_OUT="$OUT" BUNDLE_LAB_ROOT="$LAB" PYTHONPATH="$B/tools/pathshim${PYTHONPATH:+:$PYTHONPATH}" OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
(cd "$B" && sha256sum --quiet -c MANIFEST.release.sha256) || { echo "!!! bundle MANIFEST.release.sha256 mismatch (shipped data/code changed). ABORTING." >&2; exit 2; }
echo "== bundle MANIFEST.release.sha256 OK (data, code, frozen outputs)"
echo "== out-dir: $OUT"
cd "$P"; T0=$(date +%s)
run() { local name=$1 json=$2; shift 2; echo "== $name  $(TZ=America/New_York date '+%H:%M:%S ET')"; local t=$(date +%s)
        nice -n 19 "$PY" "$B/repro/run_frozen.py" "$@" > "$OUT/$name.log" 2>&1 || { echo "FAILED at $name (see $OUT/$name.log)"; tail -8 "$OUT/$name.log"; exit 1; }
        echo "   hash gates: $(grep -cE ' OK$|: OK|files mismatched: 0' "$OUT/$name.log") OK lines, $(grep -iE 'MISMATCH' "$OUT/$name.log" | grep -vc 'mismatched: 0') MISMATCH lines; $(grep -cE 'changed since (v0|A1)' "$OUT/$name.log") informational 'changed since v0/A1' lines (expected, see REPRO.md)"
        "$PY" -c "import json,sys; d=json.load(open(sys.argv[1])); print('   call:', d.get('call'), '| final_call:', d.get('final_call', '-'))" "$OUT/$json"; echo "   wall $(( $(date +%s) - t )) s"; }
run run_shuffle  results_shuffle.json code/run_outcomes.py --shuffle
run run_official results.json         code/run_outcomes.py
run run_e1       e1_results.json      depth/code/run_e1.py
if [ $TEST = 1 ]; then
  echo "== tests (frozen suites; pathshim relocates their hard-coded paths in memory)"
  (nice -n 19 "$PY" -m pytest -q -p no:cacheprovider --assert=plain tests/test_decide.py 2>&1 | tail -1 | sed 's/^/   tests\/test_decide.py: /' || true
   nice -n 19 "$PY" -m pytest -q -p no:cacheprovider --assert=plain depth/tests/test_e1.py 2>&1 | tail -1 | sed 's/^/   depth\/tests\/test_e1.py: /') || true
fi
echo "== compare with the shipped frozen outputs"
{ "$PY" "$B/tools/compare_outputs.py" "$P/outputs" "$OUT" results_shuffle.json results.json
  "$PY" "$B/tools/compare_outputs.py" "$P/depth/outputs" "$OUT" e1_results.json; } | tee "$OUT/COMPARE.txt"
echo "TOTAL wall $(( $(date +%s) - T0 )) s"
