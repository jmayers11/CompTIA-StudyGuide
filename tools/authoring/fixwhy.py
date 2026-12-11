import sys, json, ast, re
# usage: python3 fixwhy.py FILE < JSON {option_text: new_reason}  (key may be "question fragment::option")
p = sys.argv[1]; s = open(p).read(); F = json.load(sys.stdin)
def span(s, i):  # i at '[' -> index after matching ']', skipping string contents
    d = 0; q = None; k = i
    while k < len(s):
        c = s[k]
        if q:
            if c == '\\': k += 2; continue
            if c == q: q = None
        elif c in '"\'': q = c
        elif c == '[': d += 1
        elif c == ']':
            d -= 1
            if d == 0: return k + 1
        k += 1
for key, reason in F.items():
    qf, opt = key.split('::') if '::' in key else (None, key)
    hits = []
    for m in re.finditer(re.escape(json.dumps(opt, ensure_ascii=False)), s):
        # find the start of the enclosing options list
        a = s.rfind('[', 0, m.start()); 
        while s[a+1] != '"': a = s.rfind('[', 0, a)
        b = span(s, a); opts = ast.literal_eval(s[a:b])
        if opt not in opts or not re.match(r'\s*,\s*\d+\s*,\s*\[', s[b:]): continue
        if qf and qf not in s[max(0, a-400):a]: continue
        hits.append((a, b, opts))
    assert len(hits) == 1, (len(hits), key)
    a, b, opts = hits[0]
    c = s.index('[', b); d = span(s, c); why = ast.literal_eval(s[c:d])
    why[opts.index(opt)] = reason
    s = s[:c] + json.dumps(why, ensure_ascii=False) + s[d:]
open(p, 'w').write(s); print('ok', len(F))
