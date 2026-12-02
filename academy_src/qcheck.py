"""Lists lesson questions whose correct answer stands out by length, and the share of questions where
the correct option is the longest. Usage: python academy_src/qcheck.py [module, e.g. m09]
Lines starting with BIG fail the test gate (correct > 1.3x the longest distractor and over 30 chars).
Aim for the 'correct is longest' share to stay under about 35% per module (the test limit is 50% overall)."""
import sys, os, glob, importlib
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
mod = sys.argv[1] if len(sys.argv) > 1 else None
n = longest = 0
for f in sorted(glob.glob(os.path.join(D, 'lessons_m*.py'))):
    if mod and mod not in f: continue
    for l in importlib.import_module(os.path.basename(f)[:-3]).LESSONS:
        for s in l['slides']:
            for b in s['blocks']:
                items = b['items'] if b['t'] == 'assess' else ([b] + b['variants'] if b['t'] == 'check' else [])
                for it in items:
                    L = [len(o) for o in it['opts']]; c = L[it['ans']]; o = max(L[i] for i in range(len(L)) if i != it['ans'])
                    n += 1; longest += c > o
                    if c > 1.15 * o:
                        tag = 'BIG ' if c > 30 and c > 1.3 * o else '    '
                        print(f"{tag}{l['id']}  {c}/{o}  {it['q'][:70]}")
if n: print(f"correct option is the longest in {longest}/{n} questions ({round(100 * longest / n)}%)")
