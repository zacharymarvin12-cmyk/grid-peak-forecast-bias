"""Verify the E1 PREREG strictly: the slice between the E1 PREREG markers in depth/E1_PREREG.md hashes to the
E1_PREREG_SHA256 line after it; the MANIFEST_E1.txt sha256 recorded inside the slice matches; every file in the
manifest matches. Paths are relative to this file."""
import hashlib, os, re, sys
DEPTH = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PROJ = os.path.dirname(DEPTH)
t = open(os.path.join(DEPTH, 'E1_PREREG.md'), encoding='utf-8').read(); ok = True
a, b = '<!-- E1 PREREG START -->', '<!-- E1 PREREG END -->'
s = t.index(a); e = t.index(b) + len(b); sl = t[s:e]; h = hashlib.sha256(sl.encode()).hexdigest()
m = re.search(r'E1_PREREG_SHA256: ([0-9a-f]{64})', t[e:]); g = bool(m) and m.group(1) == h; ok &= g
print('E1_PREREG_SHA256', h, 'OK' if g else 'MISMATCH')
man = open(os.path.join(DEPTH, 'MANIFEST_E1.txt'), 'rb').read()
mm = re.search(r'MANIFEST_E1.txt sha256 ([0-9a-f]{64})', sl)
g = bool(mm) and mm.group(1) == hashlib.sha256(man).hexdigest(); ok &= g; print('MANIFEST_E1 hash', 'OK' if g else 'MISMATCH')
bad = 0
for line in man.decode().splitlines():
    if not line.strip(): continue
    hh, f = line.split(None, 1); f = f.strip()
    g = hashlib.sha256(open(os.path.join(PROJ, f), 'rb').read()).hexdigest() == hh; ok &= g; bad += (not g)
    if not g: print(f, 'MISMATCH')
print('files checked:', len([l for l in man.decode().splitlines() if l.strip()]), 'mismatched:', bad)
sys.exit(0 if ok else 1)
