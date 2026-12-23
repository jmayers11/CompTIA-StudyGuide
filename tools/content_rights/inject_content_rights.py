# Section 15 of inject_nav2.py: content-rights cleanup. Notes come from banks/notes/seed_notes.json + new_notes.py.
import json, importlib.util
CR = os.path.join(APP, 'tools', 'content_rights')
def _mod(name):
    s = importlib.util.spec_from_file_location(name, os.path.join(CR, name + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
_seed = json.load(open(os.path.join(APP, 'banks', 'notes', 'seed_notes.json'), encoding='utf-8'))
_mig = json.load(open(os.path.join(APP, 'banks', 'notes', 'seed_migration.json'), encoding='utf-8'))
for c, d, m, t, tags, terms, summ, qs in _mod('new_notes').NEW:
    _seed.append({'topic': t, 'module': m, 'examCert': c, 'examDomain': d, 'tags': tags, 'terms': '\n'.join(terms), 'summary': summ, 'questions': '\n'.join(qs), 'since': 2})
assert len({n['topic'] for n in _seed}) == len(_seed)
_js = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
# 15a) built-in notes
a = h.index('  const DEFAULT_SEED_NOTES = ['); b = h.index('\n  ];', a) + 5
h = h[:a] + '  const DEFAULT_SEED_NOTES = [\n' + ',\n'.join('    ' + _js(n) for n in _seed) + '\n  ];' + h[b:]
h = re.sub(r"  /\* Seed notes built from the .*?\*/", "  /* Built-in notes; source of truth is banks/notes/seed_notes.json and tools/content_rights/new_notes.py. Only used to\n     pre-populate a new, empty copy of the app. Existing notes are never overwritten. */", h, flags=re.S)
def _qid(t):
    x = 5381; u = t.encode('utf-16-le'); D = '0123456789abcdefghijklmnopqrstuvwxyz'
    for j in range(0, len(u), 2): x = ((x << 5) + x + u[j] + 256 * u[j+1]) & 0xffffffff
    def b36(v):
        s = ''
        while True:
            v, r = divmod(v, 36); s = D[r] + s
            if not v: return s
    return '#' + b36(x) + b36(len(u) // 2)
for n in _seed:
    if n['topic'].startswith('Linux+ Basics: '): _mig['renames'][_qid(n['topic'].replace('Linux+ Basics: ', 'Linux Fundamentals: '))] = n['topic']
_mig['modules'].append(_qid('Linux Fundamentals — Core Notes'))
# 15b) saved copies: follow new titles; retired built-in notes leave the list unless the user edited them
a = h.index('  /* Built-in notes that were renamed'); b = h.index('  function load(){', a)
h = h[:a] + """  /* Built-in notes that were renamed or retired (2026-12-23). Titles are stored as hashes. Saved copies follow the new
     title. A saved copy of a retired note that was never edited is removed. If any of its text was edited, the note stays,
     the edited text is kept and only the missing built-in part is replaced by a short notice. */
  const SEED_RENAMES = """ + _js(_mig['renames']) + """;
  const SEED_OLD_MODULES = new Set(""" + _js(_mig['modules']) + """);
  const SEED_RETIRED_TEXT = 'This built-in text was retired in the December 2026 content update. Your own edits to this note were kept.';
  function seedHash(t){ t = String(t || ''); let x = 5381; for(let i = 0; i < t.length; i++) x = ((x << 5) + x + t.charCodeAt(i)) >>> 0; return '#' + x.toString(36) + t.length.toString(36); }
  function hydrateNotes(list){
    const seeds = getSeedByTopic(), retiredTracks = new Set();
    const out = list.filter(n => {
      if(!n) return true;
      const to = SEED_RENAMES[seedHash(n.topic)]; if(to) n.topic = to;
      const seed = seeds.get(n.topic);
      if(n.examCert === 'linux_fundamentals'){ n.examCert = 'linux_plus'; n.examDomain = seed ? seed.examDomain : ''; } /* track merged into Linux+ */
      if(seed && SEED_OLD_MODULES.has(seedHash(n.module))) n.module = seed.module;
      if(!Array.isArray(n._seedFields)) return true;
      if(!seed && SEED_TEXT_FIELDS.every(f => n._seedFields.includes(f) && n[f] === undefined)){ retiredTracks.add(n.examCert || 'network_plus'); return false; }
      n._seedFields.forEach(f => { if(n[f] === undefined) n[f] = seed ? seed[f] : SEED_RETIRED_TEXT; });
      delete n._seedFields;
      return true;
    });
    if(retiredTracks.size){ const have = new Set(out.filter(Boolean).map(n => n.topic));
      DEFAULT_SEED_NOTES.forEach(s => { if(s.since === 2 && retiredTracks.has(s.examCert) && !have.has(s.topic)) out.push({ id: uid(), topic: s.topic, date: todayStr(), module: s.module, examCert: s.examCert, examDomain: s.examDomain, tags: s.tags.slice(), terms: s.terms, summary: s.summary, questions: s.questions, updatedAt: Date.now() }); }); }
    return out;
  }
""" + h[b:]
# 15c) rewritten questions keep their IDs
_qr = _mod('question_rewrites')
# 15c-1) questions first written from third-party course notes: removed (IDs in banks/retired_questions.json)
_ret = json.load(open(os.path.join(APP, 'banks', 'retired_questions.json'), encoding='utf-8')); _rid = {i for v in _ret['ids'].values() for i in v}
def _line_id(line):
    om = re.search(r'''\boid"?:\s*["'](#[a-z0-9]+)["']''', line)
    if om: return om.group(1)
    qm = re.search(r"""question"?: ?('((?:[^'\\]|\\.)*)'|"((?:[^"\\]|\\.)*)")""", line)
    return _qid(re.sub(r'\\(.)', lambda m: '\n' if m.group(1) == 'n' else m.group(1), qm.group(2) if qm.group(2) is not None else qm.group(3))) if qm else None
a = h.index('  const RAW_QUESTION_BANK = ['); b = h.index('  const PBQ_BANK = [', a)
_L = h[a:b].split('\n'); _K = [l for l in _L if not (re.match(r'^    \{.*question', l) and _line_id(l) in _rid)]
print('retired questions removed this run:', len(_L) - len(_K))
_t = '\n'.join(_K)
_t = re.sub(r'\n    /\* ---- HTB gap-fill:(?:(?!\*/).)*\*/(?=\n(?:    /\*|  \];))', '', _t, flags=re.S)   # headings left with no questions
_t = _t.replace('/* ---- HTB gap-fill:', '/* ---- Rewritten items:')
h = h[:a] + _t + h[b:]
_m = re.search(r'  const QA_OPTION_FIXES = (\{.*\});\n', h); _fx = json.loads(_m.group(1))
_fx = {c: {k: v for k, v in d.items() if k not in _rid} for c, d in _fx.items()}; h = h[:_m.start(1)] + _js(_fx) + h[_m.end(1):]
_m = re.search(r'  const EXPOSURE_SUPPLEMENTAL = (\[.*\]);', h); h = h[:_m.start(1)] + _js([i for i in json.loads(_m.group(1)) if i not in _rid]) + h[_m.end(1):]
h = h.replace('packet-tool trivia from the HTB\n     traffic-analysis notes: kept', 'recall\n     questions: kept')
# 15c-2) Linux Fundamentals track removed (Linux+ covers it)
if 'const RAW_LINUXFUND_BANK' in h:
    a = h.index('  /* Hack The Box "Linux Fundamentals" path'); b = h.index('\n  ];', h.index('const RAW_LINUXFUND_BANK', a)) + 5; h = h[:a].rstrip() + '\n' + h[b:]
    a = h.rindex('  /*', 0, h.index('  const LINUXFUND_DOMAINS = [')); b = h.index('\n  ];', a) + 5; h = h[:a].rstrip() + '\n' + h[b:]
    h = h.replace('  qaApplyFixes(RAW_LINUXFUND_BANK, "linux_fundamentals");\n', '').replace('    linux_fundamentals: transformBank(RAW_LINUXFUND_BANK),\n', '')
    h = re.sub(r"^    linux_fundamentals: \{ label:.*\n", '', h, flags=re.M); h = re.sub(r'^ *<option value="linux_fundamentals">.*\n', '', h, flags=re.M)
    n0 = 0
    while True:
        m = re.search(r"^    \{ type:'\w+', cert:'linux_fundamentals'", h, flags=re.M)
        if not m: break
        b = re.compile(r"\n    (?=\{ type:|/\*|\{ \"type\"|\{\"type\")|\n  \];").search(h, m.end()).start(); h = h[:m.start()].rstrip(' ') + h[b:].lstrip('\n'); n0 += 1
    print('Linux Fundamentals PBQs removed:', n0)
    h = re.sub(r'\n    /\* ==== Linux Fundamentals[^\n]*', '', h)
    h = h.replace("certKey === 'linux_fundamentals' ? cert.label : ('Modeled on ' + cert.label)", "'Modeled on ' + cert.label")
    h = re.sub(r"certKey === 'linux_fundamentals'\s*\? `Untimed practice quiz.*?`\s*: cert\.passFail", 'cert.passFail', h, flags=re.S)
    h = h.replace("'Linux Fundamentals','CySA+'", "'Linux+','CySA+'").replace('Switch between Network+, Security+, and Linux Fundamentals', 'Switch certification track')
once("  const savedTrack = localStorage.getItem(TRACK_KEY);", "  let savedTrack = localStorage.getItem(TRACK_KEY);\n  if(savedTrack === 'linux_fundamentals'){ savedTrack = 'linux_plus'; lsSet(TRACK_KEY, savedTrack); } /* track merged into Linux+ */", 'let savedTrack = localStorage')
h = h.replace("CERTIFICATIONS[a.cert] ? CERTIFICATIONS[a.cert].label : a.cert)", "CERTIFICATIONS[a.cert] ? CERTIFICATIONS[a.cert].label : a.cert === 'linux_fundamentals' ? 'Linux Fundamentals (retired)' : a.cert)")
block('  /* RETIRED_Q_START */', '/* RETIRED_Q_END */', '  /* RETIRED_Q_START */\n  /* Retired questions (as text hashes) also leave the saved review queue. */\n  const RETIRED_Q = new Set(' + _js(sorted(set(_ret['textHashes']))) + ');\n  function missedQueueKeep(it){ return !(it && (it.cert === \'linux_fundamentals\' || RETIRED_Q.has(seedHash(it.question)))); }\n  /* RETIRED_Q_END */\n', '  function loadMissedQueue(){\n')
once("      missedQueue = raw ? JSON.parse(raw) : [];\n", "      missedQueue = raw ? JSON.parse(raw) : [];\n      if(Array.isArray(missedQueue)) missedQueue = missedQueue.filter(missedQueueKeep);\n", 'missedQueue.filter(missedQueueKeep)')
_done = set()
def _line(m):
    line = m.group(0)
    qm = re.search(r"""question"?: ?('((?:[^'\\]|\\.)*)'|"((?:[^"\\]|\\.)*)")""", line)
    if not qm: return line
    txt = re.sub(r'\\(.)', r'\1', qm.group(2) if qm.group(2) is not None else qm.group(3))
    om = re.search(r'''\boid"?:\s*["'](#[a-z0-9]+)["']''', line); qid = om.group(1) if om else _qid(txt)
    new = _qr.Q.get(qid) or _qr.NEWLF.get(txt)
    if not new: return line
    dom = re.search(r"""domain"?: ?['"](\w+)['"]""", line).group(1); ob = re.search(r"""\bobj"?: ?['"]([\d.]+)['"]""", line)
    _done.add(qid); q, o, c, w = new
    return '    { ' + (f'obj:"{ob.group(1)}", ' if ob else '') + f'domain:"{dom}", question:{_js(q)}, options:{_js(o)}, correct:[{c}], why:{_js(w)}, oid:"{qid}" }}' + (',' if line.rstrip().endswith(',') else '')
a = h.index('  const RAW_QUESTION_BANK = ['); b = h.index('  const PBQ_BANK = [', a)
h = h[:a] + re.sub(r'^    \{.*question.*$', _line, h[a:b], flags=re.M) + h[b:]
print('questions rewritten:', len(_done), 'missing:', sorted(set(_qr.Q) - _done))
assert not set(_qr.Q) - _done
for x, y in _qr.SUB: h = h.replace(x, y)
# 15d) CompTIA naming and neutral track text
h = h.replace("desc: 'CTN-102 CompTIA Network+ (N10-009) coursework — modules, labs, and exam prep.'", "desc: 'CompTIA Network+ (N10-009) — networking concepts, implementation, operations, security, and troubleshooting.'")
h = h.replace("desc: 'Hack The Box Linux Fundamentals path — not a CompTIA cert, tracked separately.'", "desc: 'Beginner Linux skills — not tied to a certification, tracked separately.'")
h = h.replace('Linux Fundamentals (HTB, non-CompTIA)', 'Linux Fundamentals (not a certification)').replace("label: 'Linux Fundamentals (HTB)'", "label: 'Linux Fundamentals'").replace('not a real HTB/CompTIA exam format', 'not a real exam format')
_N = r'(Network\+|Security\+|A\+ Core [12]|CySA\+|SecAI\+|Linux\+|Cloud\+|SecurityX)'
h = re.sub(r"(\blabel: ')" + _N + r"(?=(?: \([A-Z0-9-]+\))?', +(?:passingScore|icon))", r"\1CompTIA \2", h)
h = re.sub(r"(<option value=\"\w+\"(?: selected)?>)" + _N + r"(?= \()", r"\1CompTIA \2", h)
h = re.sub(r"(<option value=\"(?:cysa|sec|ai|lx|cl|sx)\">)" + _N + r"(?= [A-Z0-9-]+ \()", r"\1CompTIA \2", h)
h = h.replace("('Modeled on CompTIA ' + cert.label)", "('Modeled on ' + cert.label)")
h = h.replace('📥 Load Module 1-11 Notes', '📥 Load built-in notes').replace('Load all 11 module notes with one click.', 'Load the built-in notes with one click.').replace('start by loading your module notes.', 'start by loading the built-in notes.').replace('(or load the built-in module notes from the Notes tab)', '(or load the built-in notes from the Notes tab)').replace("'All module notes are already in your notebook", "'All built-in notes are already in your notebook")
# 15e) About & Legal
block('  /* LEGAL_START */', '/* LEGAL_END */', open(os.path.join(CR, 'legal.js'), encoding='utf-8').read(), '  function openSettings(){\n')
once("""'<button type="button" class="btn st-btn" data-act="data">Open</button>')}
    </div>`;""", """'<button type="button" class="btn st-btn" data-act="data">Open</button>')}
      <div class="st-group">About</div>
      ${row('About &amp; Legal', 'Trademarks, terms of use and privacy. Not affiliated with CompTIA.', '<button type="button" class="btn st-btn" data-act="legal">Open</button>')}
    </div>`;""", 'data-act="legal">Open')
once("else if(act === 'data' || act === 'back'){ ov.innerHTML = act === 'data' ? dataSheetHtml() : settingsSheetHtml();", "else if(act === 'data' || act === 'back' || act === 'legal'){ ov.innerHTML = act === 'data' ? dataSheetHtml() : act === 'legal' ? legalSheetHtml() : settingsSheetHtml();", "act === 'legal' ? legalSheetHtml()")
once('    <div class="track-card-grid" id="track-card-grid"></div>', '    <div class="track-card-grid" id="track-card-grid"></div>\n    <div class="track-gate-legal">Independent study app. Not affiliated with or endorsed by CompTIA. Certification names are trademarks of CompTIA, Inc.</div>', 'class="track-gate-legal"')
block('  /* LEGAL_CSS_START */', '/* LEGAL_CSS_END */', '  /* LEGAL_CSS_START */\n  .track-gate-legal{ margin-top:14px; font-size:12px; line-height:1.45; color:var(--muted); text-align:center; }\n  .lg-sec{ border-top:1px solid var(--border); } .lg-sec > summary{ cursor:pointer; padding:12px 2px; min-height:44px; box-sizing:border-box; font-weight:700; }\n  .lg-sec > summary:focus-visible{ outline:none; box-shadow:var(--focus-ring); } .lg-sec p{ margin:0 2px 12px; font-size:14px; line-height:1.55; }\n  /* LEGAL_CSS_END */\n', '</style>')
