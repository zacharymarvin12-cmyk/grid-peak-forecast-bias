"""Run one frozen, hash-registered project script UNCHANGED ON DISK, relocated to this bundle and redirected to an out-dir.
usage: BUNDLE_OUT=DIR BUNDLE_LAB_ROOT=<bundle>/lab python repro/run_frozen.py <script under lab/> [args]

The frozen scripts hard-code '/workspace/lab/...' (run_outcomes.py and the verify_*_hash.py gates), write their result JSON in place
under outputs/ or depth/outputs/, and refuse to run when that JSON exists (one-shot guards for the ORIGINAL official run).
Their bytes are covered by MANIFEST_amendment2/3 and MANIFEST_E1, so they are NOT edited. Instead this runner reads the source,
applies the substitutions below IN MEMORY (each must match exactly once, or it aborts), and executes it:
  * '/workspace/lab' -> $BUNDLE_LAB_ROOT                       (relocation; all inputs are read from the bundle copy)
  * result JSON paths -> $BUNDLE_OUT                           (shipped outputs are never written)
  * the 'already done' one-shot guards are dropped              (a reproduction must be repeatable)
  * run_outcomes.py's hash-gate subprocesses go through this runner (so the gates verify the bundle copy, relocated)
Nothing else changes: same estimator code, seeds, inputs and decision rules."""
import os, sys
LAB = os.path.abspath(os.environ['BUNDLE_LAB_ROOT']); OUTD = os.path.abspath(os.environ['BUNDLE_OUT'])
ME = os.path.abspath(__file__)
SUBS = {
 'run_outcomes.py': [
   ("assert subprocess.run([sys.executable, R + 'code/' + v]).returncode == 0, v",
    "assert subprocess.run([sys.executable, " + repr(ME) + ", R + 'code/' + v]).returncode == 0, v"),
   ("out_name = O + (", "out_name = " + repr(OUTD + '/') + " + ("),
   ("    assert not os.path.exists(out_name), 'official run already done'\n", "    pass  # BUNDLE: one-shot guard dropped (writes to BUNDLE_OUT)\n"),
   ("assert os.path.exists(O + 'results_shuffle.json')", "assert os.path.exists(" + repr(OUTD + '/') + " + 'results_shuffle.json')"),
   ("json.load(open(O + 'results_shuffle.json'))", "json.load(open(" + repr(OUTD + '/') + " + 'results_shuffle.json'))")],
 'run_e1.py': [
   ("OUTF = os.path.join(DEPTH, 'outputs', 'e1_results.json')", "OUTF = os.path.join(" + repr(OUTD) + ", 'e1_results.json')"),
   ("assert not os.path.exists(OUTF), 'official E1 run already done'\n", "pass  # BUNDLE: one-shot guard dropped (writes to BUNDLE_OUT)\n")],
}
script = os.path.abspath(sys.argv[1])
if not script.startswith(LAB + os.sep): sys.exit(f'REFUSED: {script} is not under {LAB}')
src = open(script, encoding='utf-8').read().replace('/workspace/lab', LAB)   # relocation first (inserted paths below may contain it)
for old, new in SUBS.get(os.path.basename(script), []):
    if src.count(old) != 1: sys.exit(f'REFUSED: substitution anchor not found exactly once in {script}: {old[:70]!r}')
    src = src.replace(old, new)
os.makedirs(OUTD, exist_ok=True)
sys.argv = [script] + sys.argv[2:]
sys.path.insert(0, os.path.dirname(script))
g = {'__name__': '__main__', '__file__': script}
exec(compile(src, script, 'exec'), g)
