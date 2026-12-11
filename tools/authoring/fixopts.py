import sys, re, json
# usage: python3 fixopts.py FILE < JSON {correct_text: [new_correct, d1, d2, d3]}
p = sys.argv[1]; s = open(p).read(); F = json.load(sys.stdin)
for c, new in F.items():
    pat = re.compile(r'\[' + re.escape(json.dumps(c)) + r', [^\[\]\n]*\], 0,')
    m = pat.findall(s); assert len(m) == 1, (len(m), c)
    s = pat.sub(lambda _: json.dumps(new, ensure_ascii=False) + ', 0,', s)
open(p, 'w').write(s); print('ok', len(F))
