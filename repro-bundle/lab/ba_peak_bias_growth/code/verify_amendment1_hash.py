"""Verify Amendment 1: (1) PREREG slice unchanged, (2) AMENDMENT 1 slice hash, (3) every file in
MANIFEST_amendment1.txt (informational once MANIFEST_amendment2.txt exists), (4) the manifest's own sha256 recorded inside the amendment slice."""
import hashlib, re, sys
R = '/workspace/lab/ba_peak_bias_growth/'
t = open(R + 'README.md', encoding='utf-8').read()
def sl(a, b):
    s = t.index(a); e = t.index(b) + len(b); return t[s:e], e
pre, pe = sl('<!-- PREREG START -->', '<!-- PREREG END -->')
am, ae = sl('<!-- AMENDMENT 1 START -->', '<!-- AMENDMENT 1 END -->')
ok = True
hp = hashlib.sha256(pre.encode()).hexdigest(); mp = re.search(r'PREREG_SHA256: ([0-9a-f]{64})', t[pe:])
ok &= bool(mp) and mp.group(1) == hp; print('prereg slice', 'OK' if ok else 'MISMATCH')
ha = hashlib.sha256(am.encode()).hexdigest(); ma = re.search(r'AMENDMENT1_SHA256: ([0-9a-f]{64})', t[ae:])
g = bool(ma) and ma.group(1) == ha; ok &= g; print('amendment1 slice', ha, 'OK' if g else 'MISMATCH')
man = open(R + 'MANIFEST_amendment1.txt', 'rb').read()
mm = re.search(r'MANIFEST_amendment1.txt sha256 ([0-9a-f]{64})', am)
g = bool(mm) and mm.group(1) == hashlib.sha256(man).hexdigest(); ok &= g; print('manifest hash', 'OK' if g else 'MISMATCH')
import os
superseded = os.path.exists(R + 'MANIFEST_amendment2.txt')   # Amendment 2 re-freezes the files strictly
for line in man.decode().splitlines():
    if not line.strip(): continue
    hh, f = line.split(None, 1); f = f.strip()
    g = hashlib.sha256(open(R + f, 'rb').read()).hexdigest() == hh
    if superseded: print(f, 'A1-match' if g else 'changed since A1 (see Amendment 2 manifest)')
    else: ok &= g; print(f, 'OK' if g else 'MISMATCH')
sys.exit(0 if ok else 1)
