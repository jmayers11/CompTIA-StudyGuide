"""List the valid subobjective labels (lesson 'subs' must use these exactly) and which have lessons.
Usage: python academy_src/subs.py [objective]     e.g.  python academy_src/subs.py 1.1
"""
import json, os, re, sys, glob, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); APP = os.path.dirname(HERE)
h = open(os.path.join(APP, 'index_backup_2026-12-01_before-academy.html'), encoding='utf-8').read()
cc = json.loads(re.search(r'const COVERAGE_CONCEPTS = (\[.*?\]);\n', h).group(1))
sys.path.insert(0, HERE)
taught = {}
for f in sorted(glob.glob(os.path.join(HERE, 'lesson*_m*.py'))):
    mod = importlib.import_module(os.path.basename(f)[:-3])
    for l in getattr(mod, 'LESSONS', [getattr(mod, 'LESSON', None)]):
        for s in (l or {}).get('subs', []): taught.setdefault(s, []).append(l['id'])
want = sys.argv[1] if len(sys.argv) > 1 else None
for obj, label, _ in cc:
    if want and obj != want: continue
    print(f"{obj}  {'[x]' if label in taught else '[ ]'}  {label}" + (f"   <- {', '.join(taught[label])}" if label in taught else ''))
