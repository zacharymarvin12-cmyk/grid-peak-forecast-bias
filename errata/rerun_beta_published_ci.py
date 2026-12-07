#!/usr/bin/env python3
"""Re-run errata/beta_published_ci.py (Erratum E-1) against repro-bundle/ and compare with the shipped
errata/beta_published_ci.json. The erratum script is shipped verbatim and hard-codes '/workspace/lab'; this runner rewrites
that prefix to <repo>/repro-bundle/lab in memory, runs it in a temporary directory, and compares every leaf.
Needs the repro-bundle venv (numpy, pandas) and the decompressed EIA-930 CSVs (scripts/reproduce.sh does both).
usage: PYTHON errata/rerun_beta_published_ci.py   (exit 0 = identical)"""
import json, os, runpy, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; LAB = ROOT / 'repro-bundle' / 'lab'
os.environ['BUNDLE_LAB_ROOT'] = str(LAB); sys.path.insert(0, str(ROOT / 'repro-bundle' / 'tools' / 'pathshim'))
import sitecustomize  # noqa: F401  (relocates the frozen modules' '/workspace/lab' paths in memory)
src = (ROOT / 'errata' / 'beta_published_ci.py').read_text()
assert src.count('/workspace/lab') == 3, 'unexpected path anchors'
w = tempfile.mkdtemp(prefix='erratum_e1_'); os.chdir(w)
sys.stdout = open(os.path.join(w, 'stdout.txt'), 'w')
exec(compile(src.replace('/workspace/lab', str(LAB)), 'beta_published_ci.py', 'exec'), {'__name__': '__main__'})
sys.stdout.close(); sys.stdout = sys.__stdout__
a = json.load(open(ROOT / 'errata' / 'beta_published_ci.json')); b = json.load(open(os.path.join(w, 'beta_published_ci.json')))
print('Erratum E-1 rerun:', 'IDENTICAL to errata/beta_published_ci.json' if a == b else 'DIFFERS', '|', 'beta_published', b['beta_published'])
sys.exit(0 if a == b else 1)
