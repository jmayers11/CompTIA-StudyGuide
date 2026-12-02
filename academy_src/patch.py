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
data = '  /* ACADEMY_DATA_START */\n  const ACADEMY_MODULES = ' + js(mods) + ';\n  const ACADEMY_LESSONS = ' + js(lessons) + ';\n  /* ACADEMY_DATA_END */\n'
rep('  /* EXAM_QUICKSTART_START */', data + open(D + 'engine.js', encoding='utf-8').read() + '  /* EXAM_QUICKSTART_START */')
rep('</style>', open(D + 'academy.css', encoding='utf-8').read() + '</style>')
rep('        <button class="tab-btn" data-tab="soc" ', '        <button class="tab-btn" data-tab="academy" title="JIRSN Cyber Academy: a self-paced CySA+ CS0-004 course with slide lessons, demonstrations, checkpoints and assessments">🎓 CySA+ Academy</button>\n        <button class="tab-btn" data-tab="soc" ')
rep('  <div id="soc-tab" style="display:none;"></div>', '  <div id="soc-tab" style="display:none;"></div>\n  <div id="academy-tab" style="display:none;"></div>')
rep('    <div id="soc-panel" style="display:none;">', '''    <div id="academy-panel" style="display:none;">
      <h2>🎓 JIRSN Cyber Academy · CySA+ CS0-004</h2>
      <div class="qz-pool-info panel-intro" style="margin-top:0;">A self-paced course built on the official CS0-004 objectives. Each lesson is a slide presentation with diagrams, a worked demonstration, checkpoints, a scenario exercise and an assessment. Original study material; not affiliated with CompTIA.</div>
      <div id="academy-area" style="margin-top:12px;"></div>
    </div>

    <div id="soc-panel" style="display:none;">''')
rep("    document.getElementById('soc-tab').style.display = tab === 'soc' ? 'block' : 'none';", "    document.getElementById('soc-tab').style.display = tab === 'soc' ? 'block' : 'none';\n    document.getElementById('academy-tab').style.display = tab === 'academy' ? 'block' : 'none';")
rep("    document.getElementById('soc-panel').style.display = 'none';", "    document.getElementById('soc-panel').style.display = 'none';\n    document.getElementById('academy-panel').style.display = 'none';")
rep("    }else if(tab === 'soc'){", "    }else if(tab === 'academy'){\n      document.getElementById('academy-panel').style.display = 'block';\n      try{ renderAcademy(); }catch(e){}\n    }else if(tab === 'soc'){")
rep("soc: 'SOC Simulator', jobsim:", "soc: 'SOC Simulator', academy: 'CySA+ Academy', jobsim:")
rep("cysa: [['Learn', ['notes', ", "cysa: [['Learn', ['academy', 'notes', ")
rep("'cybersec_jobsim_v1', 'cybersec_exam_inprogress_v1', 'cybersec_recent_examq_v1', 'cybersec_traps_v1'];", "'cybersec_jobsim_v1', 'cybersec_exam_inprogress_v1', 'cybersec_recent_examq_v1', 'cybersec_traps_v1', 'cybersec_academy_v1'];")
rep("'cybersec_dyslexia_font_v1', 'cybersec_acr_expand_v1', 'cybersec_traps_v1'\n  ];", "'cybersec_dyslexia_font_v1', 'cybersec_acr_expand_v1', 'cybersec_traps_v1', 'cybersec_academy_v1'\n  ];")
rep("    const SRC = { exam: 'exam', quiz: 'quiz', atc: 'drill', inv: 'case', soc: 'SOC' };", "    const SRC = { exam: 'exam', quiz: 'quiz', atc: 'drill', inv: 'case', soc: 'SOC', academy: 'lesson' };")
open(p, 'w', encoding='utf-8', newline='\n').write(h); print('patched', len(mods), 'modules', len(lessons), 'lessons')
