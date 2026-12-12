"""QA option fixes (psychometric audit, 2026-12-12): editorial rewrites of answer OPTIONS that removed length/wording
cues (correct answer conspicuously longer, more specific or more qualified than the distractors). Question stems,
IDs, correct-answer meaning and practice-exam membership are unchanged. Source of truth: banks/qa_fixes/<cert>_*.py,
each defining F = { question_id: {'o': [options in authored order], optional 'c': [correct indices]} }.
Applied at load time to the RAW banks (after the CySA+ exhibit rewrites) and the ID is pinned as oid.
Idempotent. Usage: python3 tools/inject_qa_fixes.py [build base]"""
import sys, os, json, glob, importlib.util
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'index_backup_2026-12-01_before-academy.html')
CERTS = {'network_plus': 'RAW_QUESTION_BANK', 'security_plus': 'RAW_SECPLUS_BANK', 'aplus_core1': 'RAW_APLUS_CORE1_BANK', 'aplus_core2': 'RAW_APLUS_CORE2_BANK',
         'linux_fundamentals': 'RAW_LINUXFUND_BANK', 'cysa': 'RAW_CYSA_BANK', 'secai': 'RAW_SECAI_BANK', 'linux_plus': 'RAW_LINUXPLUS_BANK',
         'cloud_plus': 'RAW_CLOUDPLUS_BANK', 'securityx': 'RAW_SECURITYX_BANK'}
FX = {}
OVERRIDES = []
for f in sorted(glob.glob(os.path.join(ROOT, 'banks', 'qa_fixes', '*.py'))):
    cert = next(c for c in sorted(CERTS, key=len, reverse=True) if os.path.basename(f).startswith(c + '_'))
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for k, v in m.F.items():
        d = FX.setdefault(cert, {})
        series = os.path.basename(f)[len(cert) + 1:][:1]   # 'b' = length batches, 'd' = distractor review
        if k in d:
            assert series == 'd' and d[k].get('s') != 'd', ('fixed twice', cert, k, f)
            OVERRIDES.append(k)
        o = v['o']; assert len(o) >= 2 and len(set(o)) == len(o) and all(isinstance(x, str) and x.strip() for x in o), (cert, k)
        if 'c' in v: assert all(0 <= c < len(o) for c in v['c']), (cert, k)
        if 'keyfix' in v: assert 'c' in v and len(v['keyfix']) > 20, ('key correction needs c and a reason', k)
        if 'trap' in v: assert len(v['trap']) == len(o) and all(ch in '-xSAEOTMGW' for ch in v['trap']), ('bad trap', k)
        if series == 'd': assert v.get('why') and len(v['why']) >= 150, ('distractor-review entries need a full explanation', k)
        e = {'o': o, 's': series}
        for fld in ('why', 'q', 'trap', 'keyfix'):
            if v.get(fld): e[fld] = v[fld]
        if 'c' in v: e['c'] = sorted(v['c'])
        d[k] = e
h = open(BASE, encoding='utf-8').read()
qh = "const qh = t => { t = String(t || ''); let x = 5381; for(let k = 0; k < t.length; k++){ x = ((x << 5) + x + t.charCodeAt(k)) >>> 0; } return '#' + x.toString(36) + t.length.toString(36); };"
def block(certs, first):
    js = '\n  /* QA_OPTION_FIXES_%s_START */\n' % ('A' if first else 'B')
    if first:
        js += ('  /* QA audit option rewrites; source of truth banks/qa_fixes/*.py (tools/inject_qa_fixes.py). Options only: stems, IDs and the\n'
               '     correct answer are unchanged; the ID is pinned as oid. The option count must match the bank (checked at load). */\n'
               '  const QA_OPTION_FIXES = ' + json.dumps(FX, ensure_ascii=False).replace('</', '<\\/') + ';\n'
               '  function qaApplyFixes(raw, cert){\n    const fx = QA_OPTION_FIXES[cert]; if(!fx) return;\n    ' + qh + '\n'
               '    raw.forEach(q => { const id = q.oid || qh(q.question), x = fx[id]; if(!x || !Array.isArray(q.options) || x.o.length !== q.options.length) return;\n'
               '      q.oid = id; q.options = x.o.slice(); if(x.c) q.correct = x.c.slice(); if(x.why){ q.why = x.why; if(q.explanation) q.explanation = x.why; } if(x.q) q.question = x.q; if(x.trap) q.trap = x.trap; q.qaRev = x.s === "d" ? 2 : 1; });\n  }\n')
    js += ''.join('  qaApplyFixes(%s, %s);\n' % (CERTS[c], json.dumps(c)) for c in certs)
    return js + '  /* QA_OPTION_FIXES_%s_END */\n' % ('A' if first else 'B')
def put(h, tag, anchor, js):
    a = h.find('\n  /* QA_OPTION_FIXES_%s_START */' % tag)
    if a >= 0:
        b = h.index('/* QA_OPTION_FIXES_%s_END */\n' % tag, a) + len('/* QA_OPTION_FIXES_%s_END */\n' % tag)
        return h[:a] + js + h[b:]
    assert h.count(anchor) == 1, anchor
    i = h.index(anchor); return h[:i] + js.lstrip('\n') + h[i:]
early = ['network_plus', 'security_plus', 'aplus_core1', 'aplus_core2', 'linux_fundamentals', 'cysa']
h = put(h, 'A', '  const STATIC_QUESTION_BANK = RAW_QUESTION_BANK.map(', block(early, True))
h = put(h, 'B', '  const QUESTION_BANKS = {\n', block([c for c in CERTS if c not in early], False))
open(BASE, 'w', encoding='utf-8').write(h)
print('QA option fixes:', {k: len(v) for k, v in FX.items()}, 'total', sum(len(v) for v in FX.values()), '| distractor review:', sum(1 for d in FX.values() for e in d.values() if e['s'] == 'd'), '| superseding:', len(OVERRIDES), '| key corrections:', sum(1 for d in FX.values() for e in d.values() if e.get('keyfix')))
