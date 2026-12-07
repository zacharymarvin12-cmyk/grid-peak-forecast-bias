"""Verify the PREREG slice hash in README.md (strict). Frozen-file hashes listed inside the slice are
the v0 freeze; files changed by Amendment 1 are verified strictly by code/verify_amendment1_hash.py
against MANIFEST_amendment1.txt, so here they are reported but only the slice decides the exit code."""
import hashlib, re, sys
R = '/workspace/lab/ba_peak_bias_growth/'
t = open(R + 'README.md', encoding='utf-8').read()
s = t.index('<!-- PREREG START -->'); e = t.index('<!-- PREREG END -->') + len('<!-- PREREG END -->')
h = hashlib.sha256(t[s:e].encode('utf-8')).hexdigest()
m = re.search(r'PREREG_SHA256: ([0-9a-f]{64})', t[e:])
ok = bool(m) and m.group(1) == h
print('slice', h, 'recorded', m.group(1) if m else None, 'OK' if ok else 'MISMATCH')
for f, hh in re.findall(r'^- (\S+) ([0-9a-f]{64})', t[s:e], re.M):
    g = hashlib.sha256(open(R + f, 'rb').read()).hexdigest()
    print(f, 'v0-match' if g == hh else 'changed since v0 (see Amendment 1 manifest)')
sys.exit(0 if ok else 1)
