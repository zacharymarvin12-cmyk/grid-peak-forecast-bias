"""Verify Amendment 3 strictly: PREREG + Amendment 1/2/3 slice hashes, the MANIFEST_amendment3.txt hash recorded
inside the Amendment 3 slice, and every file listed in it (code, tests, frozen inputs and all EIA-930 data files)."""
import hashlib, re, sys
R = '/workspace/lab/ba_peak_bias_growth/'
t = open(R + 'README.md', encoding='utf-8').read()
ok = True
for n, tag in (('PREREG', 'PREREG_SHA256'), ('AMENDMENT 1', 'AMENDMENT1_SHA256'), ('AMENDMENT 2', 'AMENDMENT2_SHA256'), ('AMENDMENT 3', 'AMENDMENT3_SHA256')):
    a, b = '<!-- %s START -->' % n, '<!-- %s END -->' % n
    s = t.index(a); e = t.index(b) + len(b); h = hashlib.sha256(t[s:e].encode()).hexdigest()
    m = re.search(tag + r': ([0-9a-f]{64})', t[e:]); g = bool(m) and m.group(1) == h; ok &= g
    print(tag, h, 'OK' if g else 'MISMATCH')
    if tag == 'AMENDMENT3_SHA256': a3 = t[s:e]
man = open(R + 'MANIFEST_amendment3.txt', 'rb').read()
mm = re.search(r'MANIFEST_amendment3.txt sha256 ([0-9a-f]{64})', a3)
g = bool(mm) and mm.group(1) == hashlib.sha256(man).hexdigest(); ok &= g; print('manifest3 hash', 'OK' if g else 'MISMATCH')
bad = 0
for line in man.decode().splitlines():
    if not line.strip(): continue
    hh, f = line.split(None, 1); f = f.strip()
    g = hashlib.sha256(open(R + f, 'rb').read()).hexdigest() == hh; ok &= g; bad += (not g)
    print(f, 'OK' if g else 'MISMATCH')
print('files mismatched:', bad)
sys.exit(0 if ok else 1)
