import sys, json, re
# usage: python3 fixbank.py FILE < JSON {old_correct: [new_correct, d1, d2, d3]}  (bank tuple format)
p = sys.argv[1]; s = open(p).read(); F = json.load(sys.stdin)
for c, new in F.items():
    pat = re.compile(r'\n ' + re.escape(json.dumps(c, ensure_ascii=False)) + r', \[[^\]\n]*\],')
    assert len(pat.findall(s)) == 1, (len(pat.findall(s)), c)
    s = pat.sub(lambda _: '\n ' + json.dumps(new[0], ensure_ascii=False) + ', ' + json.dumps(new[1:], ensure_ascii=False) + ',', s)
open(p, 'w').write(s); print('ok', len(F))
