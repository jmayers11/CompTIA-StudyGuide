import sys, json
# usage: python3 rp.py FILE  (reads JSON object {old: new} on stdin; each old must match exactly once)
p = sys.argv[1]; s = open(p).read(); R = json.load(sys.stdin)
for a, b in R.items():
    n = s.count(a); assert n == 1, (n, a[:70]); s = s.replace(a, b)
open(p, 'w').write(s); print('ok', len(R))
