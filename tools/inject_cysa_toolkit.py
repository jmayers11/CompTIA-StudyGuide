"""CySA+ Tool Lab (Practice Exams 21-22): writes banks/cysa_toolkit_bank_*.py into RAW_CYSA_BANK, the console PBQs from
banks/cysa_toolkit_pbqs.py into PBQ_BANK, and appends exams 21-22 to PRACTICE_FORMS.cysa (frozen in banks/cysa_toolkit_forms.json).
Needs the PBQ console engine (tools/add_pbq_console.py). Idempotent. Usage: python3 tools/inject_cysa_toolkit.py [build base]"""
import sys, os, json, hashlib, random, glob, importlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'banks'))
BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'index_backup_2026-12-01_before-academy.html')
DOM = {'1': 'secops', '2': 'vulnmgmt', '3': 'ir_mgmt', '4': 'reporting'}
REV, SRC = '2026-12-cs4t', 'toolkit-2026-12-11'
QUOTA = {'1.1': 5, '1.2': 7, '1.3': 6, '1.4': 4, '1.5': 3, '1.6': 3, '2.1': 5, '2.2': 5, '2.3': 7, '2.4': 4,
         '3.1': 4, '3.2': 7, '3.3': 8, '4.1': 6, '4.2': 7}
PER = {'secops': 28, 'vulnmgmt': 21, 'ir_mgmt': 19, 'reporting': 13}

def qid(t):
    u = t.encode('utf-16-le'); x = 5381
    for k in range(0, len(u), 2):
        x = ((x << 5) + x + (u[k] | (u[k + 1] << 8))) & 0xffffffff
    def b36(n):
        a = '0123456789abcdefghijklmnopqrstuvwxyz'; o = ''
        while True:
            o = a[n % 36] + o; n //= 36
            if not n: return o
    return '#' + b36(x) + b36(len(u) // 2)

mods = sorted(os.path.basename(f)[:-3] for f in glob.glob(os.path.join(ROOT, 'banks', 'cysa_toolkit_bank_*.py')))
Q = []
for m in mods: Q += importlib.import_module(m).Q
items, seen = [], set()
for obj, q, correct, wrong, why in Q:
    assert q not in seen, ('duplicate question', q); seen.add(q)
    cor = correct if isinstance(correct, list) else [correct]
    assert len(cor) + len(wrong) == 4 and not set(cor) & set(wrong), q
    assert (len(cor) == 2) == ('Select TWO' in q), q
    opts = cor + list(wrong)
    r = random.Random(hashlib.md5(q.encode()).hexdigest()); idx = list(range(4)); r.shuffle(idx)
    items.append({'domain': DOM[obj[0]], 'question': q, 'options': [opts[i] for i in idx],
                  'correct': sorted(idx.index(k) for k in range(len(cor))), 'why': why, 'oid': qid(q), 'rev': REV, 'obj': obj,
                  'src': SRC, 'lvl': 'a'})

h = open(BASE, encoding='utf-8').read()
assert '/* PBQ_CONSOLE_START */' in h, 'run tools/add_pbq_console.py first'
# ---- MC items: inside RAW_CYSA_BANK, just before its closing '  ];' ----
i = h.index('  const RAW_CYSA_BANK = [')
end = h.index('\n  ];', i)
block = '    /* CYSA_TOOLKIT_START */\n' + ''.join('    ' + json.dumps(it, ensure_ascii=False).replace('</', '<\\/') + ',\n' for it in items) + '    /* CYSA_TOOLKIT_END */'
a = h.find('    /* CYSA_TOOLKIT_START */', i)
if 0 <= a < end:
    b = h.index('    /* CYSA_TOOLKIT_END */', a) + len('    /* CYSA_TOOLKIT_END */')
    h = h[:a] + block + h[b:]
else:
    h = h[:end] + '\n' + block + h[end:]
old_ids = set()
# existing bank IDs (other than ours) to prove the new IDs don't collide
import re
seg = h[i:h.index('\n  ];', i)]
for m_ in re.finditer(r'"oid": "(#[0-9a-z]+)"|oid:\s*\'(#[0-9a-z]+)\'|oid:\s*"(#[0-9a-z]+)"', seg):
    old_ids.add(m_.group(1) or m_.group(2) or m_.group(3))
print('CySA+ Tool Lab questions written:', len(items), 'from', mods)

# ---- PBQs ----
import cysa_toolkit_pbqs
lines = ''.join('    /* CySA+ */ ' + json.dumps(p, ensure_ascii=False).replace('</', '<\\/') + ',\n' for p in cysa_toolkit_pbqs.P)
pblock = '    /* CYSA_TOOLKIT_PBQ_START */\n' + lines + '    /* CYSA_TOOLKIT_PBQ_END */\n'
a, b = h.find('    /* CYSA_TOOLKIT_PBQ_START */'), h.find('    /* CYSA_TOOLKIT_PBQ_END */')
if a >= 0:
    b = h.index('\n', b) + 1; h = h[:a] + pblock + h[b:]
else:
    anchor = '    /* SECURITYX_PBQ_START */\n'; assert h.count(anchor) == 1
    h = h.replace(anchor, pblock + anchor)
print('CySA+ Tool Lab PBQs written:', len(cysa_toolkit_pbqs.P))

# ---- Forms 21-22 ----
FJ = os.path.join(ROOT, 'banks', 'cysa_toolkit_forms.json')
ids = {qid(it['question']) for it in items}; pids = [qid(p['prompt']) for p in cysa_toolkit_pbqs.P]
if os.path.exists(FJ):
    forms = json.load(open(FJ))
    for f in forms:
        assert all(x in ids for d in f['mc'] for x in f['mc'][d]), 'frozen Tool Lab exam references a removed question'
        assert all(x in pids for x in f['pbq']), 'frozen Tool Lab exam references a removed PBQ'
else:
    forms = [{'n': 21, 'reserved': True, 'format': 'toolkit', 'mc': {d: [] for d in PER}, 'pbq': []},
             {'n': 22, 'reserved': True, 'format': 'toolkit', 'mc': {d: [] for d in PER}, 'pbq': []}]
    for o, n in QUOTA.items():
        pool = sorted([it for it in items if it['obj'] == o], key=lambda it: hashlib.md5(it['question'].encode()).hexdigest())
        assert len(pool) >= 2 * n, (o, len(pool))
        for k, f in enumerate(forms):
            f['mc'][DOM[o[0]]] += [qid(it['question']) for it in pool[k * n:(k + 1) * n]]
    # 8 console PBQs: each exam gets one per domain where possible (kinds mixed)
    P = cysa_toolkit_pbqs.P
    byd = {}
    for p in P: byd.setdefault(p['domain'], []).append(p)
    used = set()
    for k, f in enumerate(forms):
        for d in ['secops', 'vulnmgmt', 'ir_mgmt', 'reporting']:
            c = [p for p in byd.get(d, []) if qid(p['prompt']) not in used]
            if c: f['pbq'].append(qid(c[0]['prompt'])); used.add(qid(c[0]['prompt']))
    rest = [p for p in P if qid(p['prompt']) not in used]
    for k, f in enumerate(forms):
        while len(f['pbq']) < 4 and rest:
            p = rest.pop(0); f['pbq'].append(qid(p['prompt']))
    json.dump(forms, open(FJ, 'w'), indent=1)
for f in forms:
    assert all(len(f['mc'][d]) == PER[d] for d in PER) and len(f['pbq']) == 4, f['n']

i = h.index('  const PRACTICE_FORMS = '); j = h.index(';\n', i); line = h[i:j]
k = line.index('cysa: [') + len('cysa: '); depth = 0
for m in range(k, len(line)):
    if line[m] == '[': depth += 1
    elif line[m] == ']':
        depth -= 1
        if depth == 0: break
arr = json.loads(line[k:m + 1])
arr = [f for f in arr if f['n'] < 21] + forms
line = line[:k] + json.dumps(arr) + line[m + 1:]
h = h[:i] + line + h[j:]

# ---- label ----
tag_old = "    if(f.format === 'gauntlet') return ' (Gauntlet: hardest exam, new questions)';\n"
tag_new = tag_old + "    if(f.format === 'toolkit') return ' (Tool Lab: SIEM, packet and scan consoles, new questions)';\n"
if "f.format === 'toolkit'" not in h:
    assert h.count(tag_old) == 1; h = h.replace(tag_old, tag_new)
note_old = "    const fmtLine = fm && fm.format === 'standard' ?"
note_new = "    const tkLine = fm && fm.format === 'toolkit' ? 'Tool Lab exam: every PBQ gives you a working console (SIEM search, packet list, EDR events or scan report). Type filters such as result=failure | count by src_ip to find the answers; tap ? help for the syntax. ' : '';\n" + note_old
if 'const tkLine' not in h:
    assert h.count(note_old) == 1; h = h.replace(note_old, note_new)
    h = h.replace("note.innerHTML = `${advLine}${fmtLine}", "note.innerHTML = `${advLine}${tkLine}${fmtLine}", 1)
open(BASE, 'w', encoding='utf-8').write(h)
print('CySA+ practice exams:', len(arr), '(Tool Lab 21-22)')
