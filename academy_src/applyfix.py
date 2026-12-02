"""Apply exact one-line replacements to lesson files. Usage: python academy_src/applyfix.py academy_src/fix_xxx.txt
Format: '=== <file>' then pairs of lines '<<< old' / '>>> new'. Each old text must occur exactly once."""
import sys, os
D = os.path.dirname(os.path.abspath(__file__))
for b in open(sys.argv[1], encoding='utf-8').read().split('=== ')[1:]:
    lines = b.split('\n'); f = os.path.join(D, lines[0].strip()); s = open(f, encoding='utf-8').read()
    n = 0
    for i in range(1, len(lines) - 1):
        if lines[i].startswith('<<< ') and lines[i + 1].startswith('>>> '):
            o, w = lines[i][4:], lines[i + 1][4:]
            if s.count(o) != 1: print('NOT APPLIED (found %d times):' % s.count(o), o[:80]); continue
            s = s.replace(o, w); n += 1
    open(f, 'w', encoding='utf-8').write(s); print(lines[0].strip(), n, 'replacements')
