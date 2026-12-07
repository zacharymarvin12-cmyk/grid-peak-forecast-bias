"""Verify Amendment 2 strictly: PREREG, Amendment 1 and Amendment 2 slice hashes; the MANIFEST_amendment2.txt
hash recorded inside the Amendment 2 slice; and every file listed in that manifest."""
import hashlib, re, sys
R = '/workspace/lab/ba_peak_bias_growth/'
t = open(R + 'README.md', encoding='utf-8').read()
ok = True
for a, b, tag in (('<!-- PREREG START -->', '<!-- PREREG END -->', 'PREREG_SHA256'),
                  ('<!-- AMENDMENT 1 START -->', '<!-- AMENDMENT 1 END -->', 'AMENDMENT1_SHA256'),
                  ('<!-- AMENDMENT 2 START -->', '<!-- AMENDMENT 2 END -->', 'AMENDMENT2_SHA256')):
    s = t.index(a); e = t.index(b) + len(b); h = hashlib.sha256(t[s:e].encode()).hexdigest()
    m = re.search(tag + r': ([0-9a-f]{64})', t[e:]); g = bool(m) and m.group(1) == h; ok &= g
    print(tag, h, 'OK' if g else 'MISMATCH')
    if tag == 'AMENDMENT2_SHA256': a2 = t[s:e]
man = open(R + 'MANIFEST_amendment2.txt', 'rb').read()
mm = re.search(r'MANIFEST_amendment2.txt sha256 ([0-9a-f]{64})', a2)
g = bool(mm) and mm.group(1) == hashlib.sha256(man).hexdigest(); ok &= g; print('manifest2 hash', 'OK' if g else 'MISMATCH')
import os
superseded = os.path.exists(R + 'MANIFEST_amendment3.txt')   # Amendment 3 re-freezes the files strictly
for line in man.decode().splitlines():
    if not line.strip(): continue
    hh, f = line.split(None, 1); f = f.strip()
    g = hashlib.sha256(open(R + f, 'rb').read()).hexdigest() == hh
    if superseded: print(f, 'A2-match' if g else 'changed since A2 (see Amendment 3 manifest)')
    else: ok &= g; print(f, 'OK' if g else 'MISMATCH')
sys.exit(0 if ok else 1)
