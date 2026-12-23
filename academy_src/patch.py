# Usage: python3 patch.py <copy of the pre-Academy index.html>   (rebuilds the Academy into that file)
import sys, json, os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, D)
import curriculum, lesson_m11_l1, importlib, glob, os
p = sys.argv[1]; h = open(p, encoding='utf-8').read()
def rep(a, b, cnt=1):
    global h
    assert h.count(a) == cnt, (h.count(a), a[:100]); h = h.replace(a, b)
mods = [{'id': m[0], 'dom': m[1], 'objs': m[2], 'title': m[3], 'lessons': m[4]} for m in curriculum.MODULES]
L = dict(lesson_m11_l1.LESSON); L['n'] = 1
lessons = [L]
for f in sorted(glob.glob(D + 'lessons_m*.py')):
    lessons += importlib.import_module(os.path.basename(f)[:-3]).LESSONS
order = {m['id']: i for i, m in enumerate(mods)}
lessons.sort(key=lambda l: (order[l['module']], l['n']))
assert len({l['id'] for l in lessons}) == len(lessons)
# Spread correct-answer positions: deterministic per-question shuffle (same build -> same order).
import hashlib, random
def shuf(it):
    r = random.Random(hashlib.md5(it['q'].encode()).hexdigest())
    idx = list(range(len(it['opts']))); r.shuffle(idx)
    it['opts'] = [it['opts'][i] for i in idx]
    if isinstance(it.get('why'), list): it['why'] = [it['why'][i] for i in idx]
    it['ans'] = idx.index(it['ans'])
for l in lessons:
    for s in l['slides']:
        for b in s['blocks']:
            if b['t'] == 'assess':
                [shuf(x) for x in b['items']]
                # If the shuffle happens to put every answer in the same position, rotate one item.
                if len({x['ans'] for x in b['items']}) == 1 and len(b['items']) > 1:
                    it = b['items'][-1]; k = len(it['opts'])
                    it['opts'] = it['opts'][1:] + it['opts'][:1]; it['ans'] = (it['ans'] - 1) % k
            if b['t'] == 'check': [shuf(x) for x in [b] + b['variants']]
for l in lessons:
    m = next(x for x in mods if x['id'] == l['module'])
    assert m['lessons'][l['n'] - 1] == l['title'], (m['lessons'][l['n'] - 1], l['title'])
js = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
# Extra courses live in academy_src/courses/<track key>/ (curriculum.py with META and MODULES, plus lessons_*.py).
courses = {'cysa': {'key': 'cysa', 'title': 'CompTIA CySA+ CS0-004', 'brand': 'JIRSN Cyber Academy · CompTIA CySA+ CS0-004',
  'intro': 'A self-paced course built on the official CS0-004 objectives. Each lesson is a slide presentation with diagrams, a worked demonstration, checkpoints, a scenario exercise and an assessment. Original study material; not affiliated with CompTIA.',
  'modules': mods, 'lessons': lessons}}
for cdir in sorted(glob.glob(D + 'courses/*/')):
    key = os.path.basename(os.path.dirname(cdir))
    sys.path.insert(0, cdir)
    for mname in [m for m in list(sys.modules) if m == 'curriculum' or m.startswith('lessons_')]: del sys.modules[mname]
    cur = importlib.import_module('curriculum')
    cm = [{'id': m[0], 'dom': m[1], 'objs': m[2], 'title': m[3], 'lessons': m[4]} for m in cur.MODULES]
    cl = []
    for f in sorted(glob.glob(cdir + 'lessons_*.py')): cl += importlib.import_module(os.path.basename(f)[:-3]).LESSONS
    corder = {m['id']: i for i, m in enumerate(cm)}
    cl.sort(key=lambda l: (corder[l['module']], l['n']))
    # Optional reasons.py: REASONS = {"question||option": "fuller explanation"} replaces terse wrong-option reasons.
    if os.path.exists(cdir + 'reasons.py'):
        for mname in [m for m in list(sys.modules) if m == 'reasons']: del sys.modules[mname]
        RS = dict(importlib.import_module('reasons').REASONS); used = set()
        def _walk(o):
            if isinstance(o, dict):
                if 'q' in o and isinstance(o.get('why'), list):
                    for i, op in enumerate(o['opts']):
                        k = o['q'] + '||' + op
                        if k in RS: o['why'][i] = RS[k]; used.add(k)
                for v in o.values(): _walk(v)
            elif isinstance(o, list):
                for v in o: _walk(v)
        _walk(cl)
        assert not set(RS) - used, ('unused reasons keys', sorted(set(RS) - used)[:5])
    for l in cl:
        assert l['id'].startswith(cur.META['prefix']), ('lesson id must carry the course prefix', l['id'])
        m = next(x for x in cm if x['id'] == l['module'])
        assert m['lessons'][l['n'] - 1] == l['title'], (key, m['lessons'][l['n'] - 1], l['title'])
        for s in l['slides']:
            for b in s['blocks']:
                if b['t'] == 'assess':
                    [shuf(x) for x in b['items']]
                    if len({x['ans'] for x in b['items']}) == 1 and len(b['items']) > 1:
                        it = b['items'][-1]; k = len(it['opts']); it['opts'] = it['opts'][1:] + it['opts'][:1]; it['ans'] = (it['ans'] - 1) % k
                if b['t'] == 'check': [shuf(x) for x in [b] + b['variants']]
    courses[key] = dict(cur.META, key=key, modules=cm, lessons=cl)
    sys.path.remove(cdir)
all_ids = [l['id'] for c in courses.values() for l in c['lessons']]
assert len(set(all_ids)) == len(all_ids), 'lesson ids must be unique across courses'
data = ('  /* ACADEMY_DATA_START */\n  const ACADEMY_COURSES = ' + js(courses) + ';\n'
        '  let ACADEMY_MODULES = ACADEMY_COURSES.cysa.modules;\n  let ACADEMY_LESSONS = ACADEMY_COURSES.cysa.lessons;\n  /* ACADEMY_DATA_END */\n')
rep('  /* EXAM_QUICKSTART_START */', data + open(D + 'engine.js', encoding='utf-8').read() + '  /* EXAM_QUICKSTART_START */')
rep('</style>', open(D + 'academy.css', encoding='utf-8').read() + '</style>')
rep('        <button class="tab-btn" data-tab="soc" ', '        <button class="tab-btn" data-tab="academy" title="Academy: self-paced courses with slide lessons, demonstrations, checkpoints and assessments">🎓 Academy</button>\n        <button class="tab-btn" data-tab="soc" ')
rep('  <div id="soc-tab" style="display:none;"></div>', '  <div id="soc-tab" style="display:none;"></div>\n  <div id="academy-tab" style="display:none;"></div>')
rep('    <div id="soc-panel" style="display:none;">', '''    <div id="academy-panel" style="display:none;">
      <h2 id="academy-heading"><span class="ui-ic" data-ic="graduation-cap" aria-hidden="true"></span>JIRSN Cyber Academy · CompTIA CySA+ CS0-004</h2>
      <div class="qz-pool-info panel-intro" id="academy-intro" style="margin-top:0;">A self-paced course built on the official CS0-004 objectives. Each lesson is a slide presentation with diagrams, a worked demonstration, checkpoints, a scenario exercise and an assessment. Original study material; not affiliated with CompTIA.</div>
      <div id="academy-area" style="margin-top:12px;"></div>
    </div>

    <div id="soc-panel" style="display:none;">''')
rep("    document.getElementById('soc-tab').style.display = tab === 'soc' ? 'block' : 'none';", "    document.getElementById('soc-tab').style.display = tab === 'soc' ? 'block' : 'none';\n    document.getElementById('academy-tab').style.display = tab === 'academy' ? 'block' : 'none';")
rep("    document.getElementById('soc-panel').style.display = 'none';", "    document.getElementById('soc-panel').style.display = 'none';\n    document.getElementById('academy-panel').style.display = 'none';")
rep("    }else if(tab === 'soc'){", "    }else if(tab === 'academy'){\n      document.getElementById('academy-panel').style.display = 'block';\n      try{ renderAcademy(); }catch(e){}\n    }else if(tab === 'soc'){")
rep("soc: 'SOC Simulator', jobsim:", "soc: 'SOC Simulator', academy: 'Academy', jobsim:")
rep("cysa: [['Learn', ['notes', ", "cysa: [['Learn', ['academy', 'notes', ")
if 'network_plus' in courses: rep("network_plus: [['Learn', ['notes', ", "network_plus: [['Learn', ['academy', 'notes', ")
if 'secai' in courses: rep("secai: [['Learn', ['notes', ", "secai: [['Learn', ['academy', 'notes', ")
if 'linux_plus' in courses: rep("linux_plus: [['Learn', ['notes', ", "linux_plus: [['Learn', ['academy', 'notes', ")
if 'cloud_plus' in courses: rep("cloud_plus: [['Learn', ['notes', ", "cloud_plus: [['Learn', ['academy', 'notes', ")
if 'securityx' in courses: rep("securityx: [['Learn', ['notes', ", "securityx: [['Learn', ['academy', 'notes', ")
rep("'cybersec_jobsim_v1', 'cybersec_exam_inprogress_v1', 'cybersec_recent_examq_v1', 'cybersec_traps_v1'];", "'cybersec_jobsim_v1', 'cybersec_exam_inprogress_v1', 'cybersec_recent_examq_v1', 'cybersec_traps_v1', 'cybersec_academy_v1'];")
rep("'cybersec_dyslexia_font_v1', 'cybersec_acr_expand_v1', 'cybersec_traps_v1'\n  ];", "'cybersec_dyslexia_font_v1', 'cybersec_acr_expand_v1', 'cybersec_traps_v1', 'cybersec_academy_v1'\n  ];")
rep("    const SRC = { exam: 'exam', quiz: 'quiz', atc: 'drill', inv: 'case', soc: 'SOC' };", "    const SRC = { exam: 'exam', quiz: 'quiz', atc: 'drill', inv: 'case', soc: 'SOC', academy: 'lesson' };")
open(p, 'w', encoding='utf-8', newline='\n').write(h); print('patched', len(mods), 'modules', len(lessons), 'lessons')
