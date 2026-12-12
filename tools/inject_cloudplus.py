"""Writes banks/cloudplus_bank*.py into the build base as RAW_CLOUDPLUS_BANK (between CLOUDPLUS_BANK markers).
Option order is shuffled deterministically per question. Usage: python3 tools/inject_cloudplus.py [build base]"""
import sys, os, json, hashlib, random, glob, importlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'banks'))
BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'index_backup_2026-12-01_before-academy.html')
DOM = {'1': 'architecture', '2': 'deployment', '3': 'operations', '4': 'security', '5': 'devops', '6': 'troubleshooting'}
mods = sorted(os.path.basename(f)[:-3] for f in glob.glob(os.path.join(ROOT, 'banks', 'cloudplus_bank*.py')))
Q = []
for m in mods: Q += importlib.import_module(m).Q
items, seen = [], set()
for obj, q, correct, wrong, why in Q:
    assert q not in seen, ('duplicate question', q); seen.add(q)
    assert len(wrong) == 3 and correct not in wrong, q
    opts = [correct] + list(wrong)
    r = random.Random(hashlib.md5(q.encode()).hexdigest()); idx = list(range(4)); r.shuffle(idx)
    items.append({'domain': DOM[obj[0]], 'obj': obj, 'question': q, 'options': [opts[i] for i in idx], 'correct': [idx.index(0)], 'why': why})
js = ('  /* CLOUDPLUS_BANK_START */\n  /* Cloud+ CV0-004 original questions; source of truth is banks/cloudplus_bank*.py (regenerate with tools/inject_cloudplus.py). */\n'
      '  const RAW_CLOUDPLUS_BANK = ' + json.dumps(items, ensure_ascii=False, indent=0).replace('</', '<\\/') + ';\n  /* CLOUDPLUS_BANK_END */\n')
h = open(BASE, encoding='utf-8').read()
a, b = h.find('  /* CLOUDPLUS_BANK_START */'), h.find('  /* CLOUDPLUS_BANK_END */')
if a >= 0:
    b = h.index('\n', b) + 1; h = h[:a] + js + h[b:]
else:
    anchor = '  const QUESTION_BANKS = {\n'; assert h.count(anchor) == 1
    h = h.replace(anchor, js + '\n' + anchor)
open(BASE, 'w', encoding='utf-8').write(h)
print('Cloud+ questions written:', len(items), 'from', mods)


# ---- Cloud+ PBQs: banks/cloudplus_pbqs.py -> PBQ_BANK (between CLOUDPLUS_PBQ markers, before the Linux+ block) ----
import cloudplus_pbqs
h = open(BASE, encoding='utf-8').read()
lines = ''.join('    /* Cloud+ */ ' + json.dumps(p, ensure_ascii=False).replace('</', '<\\/') + ',\n' for p in cloudplus_pbqs.P)
block = '    /* CLOUDPLUS_PBQ_START */\n' + lines + '    /* CLOUDPLUS_PBQ_END */\n'
a, b = h.find('    /* CLOUDPLUS_PBQ_START */'), h.find('    /* CLOUDPLUS_PBQ_END */')
if a >= 0:
    b = h.index('\n', b) + 1; h = h[:a] + block + h[b:]
else:
    anchor = '    /* LINUXPLUS_PBQ_START */\n'; assert h.count(anchor) == 1
    h = h.replace(anchor, block + anchor)
open(BASE, 'w', encoding='utf-8').write(h)
print('Cloud+ PBQs written:', len(cloudplus_pbqs.P))

# ---- Cloud+ fixed practice exams -> PRACTICE_FORMS.cloud_plus ----
# 86 multiple-choice + 4 PBQs (90, like the real exam), weighted 20/16/15/16/9/10 by domain (23/19/17/19/10/12%).
# Published exams are frozen in banks/cloudplus_forms.json; new exams use only questions and PBQs no earlier exam uses (up to 5).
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
PER = {'architecture': 20, 'deployment': 16, 'operations': 15, 'security': 16, 'devops': 9, 'troubleshooting': 10}
by_dom = {}
for it in items: by_dom.setdefault(it['domain'], {}).setdefault(it['obj'], []).append(it)
def rr(dom):
    objs = sorted(by_dom[dom]); out = []; i = 0
    pools = {o: sorted(by_dom[dom][o], key=lambda it: hashlib.md5(it['question'].encode()).hexdigest()) for o in objs}
    while any(pools.values()):
        o = objs[i % len(objs)]; i += 1
        if pools[o]: out.append(pools[o].pop(0))
    return out
seqs = {d: rr(d) for d in PER}
FJ = os.path.join(ROOT, 'banks', 'cloudplus_forms.json')
forms = json.load(open(FJ)) if os.path.exists(FJ) else []
bank_ids = {qid(it['question']) for it in items}; pbq_ids = {qid(p['prompt']) for p in cloudplus_pbqs.P}
for f in forms:
    for d in f['mc']: assert all(x in bank_ids for x in f['mc'][d]), ('frozen exam references a removed question', f['n'])
    assert all(x in pbq_ids for x in f['pbq']), ('frozen exam references a removed PBQ', f['n'])
used_q = {x for f in forms for d in f['mc'] for x in f['mc'][d]}; used_p = {x for f in forms for x in f['pbq']}
pb = sorted(cloudplus_pbqs.P, key=lambda p: (p['obj'].split('.')[0], int(p['obj'].split('.')[1])))
ORDER = ['6', '4', '3', '2', '1', '5']
while len(forms) < 5:
    free = {d: [it for it in seqs[d] if qid(it['question']) not in used_q] for d in PER}
    freep = [p for p in pb if qid(p['prompt']) not in used_p]
    if any(len(free[d]) < PER[d] for d in PER) or len(freep) < 4: break
    picks = []; k = len(forms)
    for d in ORDER[k % 6:] + ORDER[:k % 6]:
        c = [p for p in freep if p['obj'][0] == d and p not in picks]
        if c and len(picks) < 4: picks.append(c[0])
    for c in freep:  # top up from any domain if some domains have run out
        if len(picks) < 4 and c not in picks: picks.append(c)
    mc = {d: [qid(it['question']) for it in free[d][:PER[d]]] for d in PER}
    f = {'n': len(forms) + 1, 'mc': mc, 'pbq': [qid(p['prompt']) for p in picks]}
    forms.append(f); used_q |= {x for d in mc for x in mc[d]}; used_p |= set(f['pbq'])
json.dump(forms, open(FJ, 'w'), indent=1)
h = open(BASE, encoding='utf-8').read()
i = h.index('  const PRACTICE_FORMS = '); j = h.index(';\n', i)
line = h[i:j]
if ', cloud_plus: [' in line:
    k = line.index(', cloud_plus: ['); depth = 0
    for m in range(k + len(', cloud_plus: '), len(line)):
        if line[m] == '[': depth += 1
        elif line[m] == ']':
            depth -= 1
            if depth == 0: break
    line = line[:k] + line[m + 1:]
line = line[:-1].rstrip() + ', cloud_plus: ' + json.dumps(forms) + ' }'
h = h[:i] + line + h[j:]
open(BASE, 'w', encoding='utf-8').write(h)
print('Cloud+ practice exams:', len(forms))
