"""Writes banks/secai_bank.py into the build base as RAW_SECAI_BANK (between SECAI_BANK markers).
Option order is shuffled deterministically per question (md5 of the question text), so rebuilds are stable.
Usage: python3 tools/inject_secai.py [build base path]"""
import sys, os, json, hashlib, random
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'banks'))
import secai_bank, secai_bank_b2, secai_bank_b3, secai_bank_b4
BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'index_backup_2026-12-01_before-academy.html')
DOM = {'1': 'concepts', '2': 'securing', '3': 'assisted', '4': 'grc'}
items, seen = [], set()
for obj, q, correct, wrong, why in secai_bank.Q + secai_bank_b2.Q + secai_bank_b3.Q + secai_bank_b4.Q:
    assert q not in seen, ('duplicate question', q); seen.add(q)
    assert len(wrong) == 3 and correct not in wrong, q
    opts = [correct] + list(wrong)
    r = random.Random(hashlib.md5(q.encode()).hexdigest())
    idx = list(range(4)); r.shuffle(idx)
    opts = [opts[i] for i in idx]
    items.append({'domain': DOM[obj[0]], 'obj': obj, 'question': q, 'options': opts, 'correct': [idx.index(0)], 'why': why})
js = '  /* SECAI_BANK_START */\n  /* SecAI+ CY0-001 original questions; source of truth is banks/secai_bank.py (regenerate with tools/inject_secai.py). */\n  const RAW_SECAI_BANK = ' + \
     json.dumps(items, ensure_ascii=False, indent=0).replace('</', '<\\/') + ';\n  /* SECAI_BANK_END */\n'
h = open(BASE, encoding='utf-8').read()
a, b = h.find('  /* SECAI_BANK_START */'), h.find('  /* SECAI_BANK_END */')
if a >= 0:
    b = h.index('\n', b) + 1
    h = h[:a] + js + h[b:]
else:
    anchor = '  const QUESTION_BANKS = {\n'
    assert h.count(anchor) == 1
    h = h.replace(anchor, js + '\n' + anchor)
open(BASE, 'w', encoding='utf-8').write(h)
print('SecAI+ questions written:', len(items))

# ---- SecAI+ PBQs: banks/secai_pbqs.py -> PBQ_BANK (between SECAI_PBQ markers) ----
import secai_pbqs
h = open(BASE, encoding='utf-8').read()
lines = ''.join('    /* SecAI+ */ ' + json.dumps(p, ensure_ascii=False).replace('</', '<\\/') + ',\n' for p in secai_pbqs.P)
block = '    /* SECAI_PBQ_START */\n' + lines + '    /* SECAI_PBQ_END */\n'
a, b = h.find('    /* SECAI_PBQ_START */'), h.find('    /* SECAI_PBQ_END */')
if a >= 0:
    b = h.index('\n', b) + 1
    h = h[:a] + block + h[b:]
else:
    i = h.index('const PBQ_BANK = [')
    k = h.index('[', i) + 1; d = 0; s = None
    while True:
        c = h[k]
        if s:
            if c == '\\': k += 2; continue
            if c == s: s = None
        elif c in '"\'`': s = c
        elif c == '/' and h[k+1] == '/': k = h.index('\n', k); continue
        elif c == '/' and h[k+1] == '*': k = h.index('*/', k) + 2; continue
        elif c in '[{': d += 1
        elif c in ']}':
            if d == 0: break
            d -= 1
        k += 1
    ls = h.rfind('\n', 0, k) + 1   # start of the line holding the closing ]
    h = h[:ls] + block + h[ls:]
open(BASE, 'w', encoding='utf-8').write(h)
print('SecAI+ PBQs written:', len(secai_pbqs.P))

# ---- SecAI+ fixed practice exams -> PRACTICE_FORMS.secai ----
# 56 multiple-choice + 4 PBQs per exam (60 total, matching the real maximum), weighted 17/40/24/19.
# Forms don't share questions; objectives are spread round-robin inside each domain. Deterministic.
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
PER = {'concepts': 10, 'securing': 22, 'assisted': 13, 'grc': 11}
by_dom = {}
for it in items:
    by_dom.setdefault(it['domain'], {}).setdefault(it['obj'], []).append(it)
def rr(dom):
    objs = sorted(by_dom[dom]); out = []; i = 0
    pools = {o: sorted(by_dom[dom][o], key=lambda it: hashlib.md5(it['question'].encode()).hexdigest()) for o in objs}
    while any(pools.values()):
        o = objs[i % len(objs)]; i += 1
        if pools[o]: out.append(pools[o].pop(0))
    return out
seqs = {d: rr(d) for d in PER}
# Published exams are frozen in banks/secai_forms.json so their questions never change; new exams are
# built only from questions and PBQs that no earlier exam uses.
FJ = os.path.join(ROOT, 'banks', 'secai_forms.json')
forms = json.load(open(FJ)) if os.path.exists(FJ) else []
bank_ids = {qid(it['question']) for it in items}; pbq_ids = {qid(p['prompt']): p for p in secai_pbqs.P}
for f in forms:
    for d in f['mc']: assert all(x in bank_ids for x in f['mc'][d]), ('frozen exam references a removed question', f['n'])
    assert all(x in pbq_ids for x in f['pbq']), ('frozen exam references a removed PBQ', f['n'])
used_q = {x for f in forms for d in f['mc'] for x in f['mc'][d]}; used_p = {x for f in forms for x in f['pbq']}
pb = sorted(secai_pbqs.P, key=lambda p: (p['obj'][0], p['obj']))
order = ['2', '3', '2', '1', '4', '2', '3', '2']
while len(forms) < 5:
    free = {d: [it for it in seqs[d] if qid(it['question']) not in used_q] for d in PER}
    freep = [p for p in pb if qid(p['prompt']) not in used_p]
    if any(len(free[d]) < PER[d] for d in PER) or len(freep) < 4: break
    mc = {d: [qid(it['question']) for it in free[d][:PER[d]]] for d in PER}
    picks = []
    for d in order:
        c = [p for p in freep if p['obj'][0] == d and p not in picks]
        if c and len(picks) < 4: picks.append(c[0])
    for p in freep:
        if len(picks) >= 4: break
        if p not in picks: picks.append(p)
    f = {'n': len(forms) + 1, 'mc': mc, 'pbq': [qid(p['prompt']) for p in picks]}
    forms.append(f); used_q |= {x for d in mc for x in mc[d]}; used_p |= set(f['pbq'])
json.dump(forms, open(FJ, 'w'), indent=1)
h = open(BASE, encoding='utf-8').read()
i = h.index('  const PRACTICE_FORMS = '); j = h.index(';\n', i)
line = h[i:j]
if ', secai: [' in line:   # remove only the secai array (other tracks may follow it)
    k = line.index(', secai: ['); depth = 0
    for m in range(k + len(', secai: '), len(line)):
        if line[m] == '[': depth += 1
        elif line[m] == ']':
            depth -= 1
            if depth == 0: break
    line = line[:k] + line[m + 1:]
assert line.endswith('}')
line = line[:-1].rstrip() + ', secai: ' + json.dumps(forms) + ' }'
h = h[:i] + line + h[j:]
open(BASE, 'w', encoding='utf-8').write(h)
print('SecAI+ practice exams written:', len(forms), 'of', 5, '(limited by bank size)' if len(forms) < 5 else '')
