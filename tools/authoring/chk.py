import sys, importlib
import os; sys.path[:0] = ['courses/' + os.environ.get('C', 'secai'), '.']
m = importlib.import_module(sys.argv[1])
def walk(o):
    if isinstance(o, dict):
        if 'q' in o and 'opts' in o: yield o
        for v in o.values(): yield from walk(v)
    elif isinstance(o, list):
        for v in o: yield from walk(v)
n = l = 0
for L in m.LESSONS:
    for q in walk(L):
        n += 1
        c = len(q['opts'][q['ans']]); mx = max(len(x) for i, x in enumerate(q['opts']) if i != q['ans'])
        bad = [q['opts'][i] for i, w in enumerate(q['why']) if i != q['ans'] and w.strip() in ('No.', 'Unrelated.')]
        if c > mx: l += 1
        if c > mx or bad: print('X' if (c > 30 and c > 1.3 * mx) else 'L' if c > mx else '-', c, mx, q['q'][:60], '| BARE:' + '; '.join(bad) if bad else '')
print('longest', l, 'of', n)
