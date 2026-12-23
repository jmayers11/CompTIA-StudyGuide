/* A renamed built-in note: saved copies (including the slim form that relies on the built-in text) keep their content under the new title. */
const fs = require('fs');
const html = fs.readFileSync(process.argv[2] || require('path').join(__dirname, '..', 'index.html'), 'utf8');
const s = html.indexOf('\n<script>\n'), e = html.indexOf('\n</script>', s);
let code = html.slice(s + 10, e);
let store = {};
const localStorage = { getItem: k => (k in store ? store[k] : null), setItem: (k, v) => { store[k] = String(v); }, removeItem: k => { delete store[k]; }, key: i => Object.keys(store)[i] || null, get length(){ return Object.keys(store).length; }, clear(){ for(const k in store) delete store[k]; } };
let alerts = [];
function anything(){ const f = function(){ return anything(); };
  return new Proxy(f, { get(t, p){ if(p === Symbol.toPrimitive) return () => ''; if(p === 'length') return 0; if(p === Symbol.iterator) return function*(){}; if(p === 'then') return undefined; return anything(); }, apply(){ return anything(); }, set(){ return true; } }); }
let els = {};
function makeEl(id){
  const handlers = {};
  const el = { id, value: '', checked: false, disabled: false, innerHTML: '', textContent: '', style: {}, dataset: {}, children: [], options: [], open: false,
    classList: { add(){}, remove(){}, toggle(){}, contains(){ return false; } },
    addEventListener(t, fn){ (handlers[t] = handlers[t] || []).push(fn); }, removeEventListener(){},
    dispatchEvent(ev){ try{ ev.target = el; }catch(_){} (handlers[ev.type] || []).forEach(fn => fn(ev)); return true; },
    click(){ (handlers.click || []).forEach(fn => fn({ type: 'click', target: el, preventDefault(){}, stopPropagation(){} })); },
    querySelector(){ return makeEl('_q'); }, querySelectorAll(){ return []; }, appendChild(c){ return c; }, removeChild(){}, insertBefore(){}, remove(){}, setAttribute(){}, getAttribute(){ return null; }, removeAttribute(){},
    focus(){}, blur(){}, scrollIntoView(){}, getBoundingClientRect(){ return { top:0,left:0,width:0,height:0 }; }, getContext(){ return anything(); }, closest(){ return null; }, contains(){ return false; }, select(){},
    _h: handlers };
  return new Proxy(el, { get(t, p){ if(p in t) return t[p]; return anything(); }, set(t, p, v){ t[p] = v; return true; } });
}
const document = new Proxy({
  getElementById(id){ if(!(id in els)) els[id] = makeEl(id); return els[id]; },
  querySelector(){ return null; }, querySelectorAll(){ return []; }, createElement(tag){ return makeEl('_' + tag); }, createElementNS(){ return makeEl('_ns'); }, createTextNode(){ return makeEl('_t'); },
  addEventListener(){}, removeEventListener(){}, body: makeEl('body'), documentElement: makeEl('html'), head: makeEl('head'), hidden: false, visibilityState: 'visible', readyState: 'complete'
}, { get(t, p){ if(p in t) return t[p]; return anything(); } });
// defaults read from the real markup
const re = /<(input|select)[^>]*id="([^"]+)"[^>]*>/g; let m;
while((m = re.exec(html))){ const el = document.getElementById(m[2]); const tag = m[0];
  const v = /value="([^"]*)"/.exec(tag); if(v && m[1] === 'input') el.value = v[1]; if(/\schecked\b/.test(tag)) el.checked = true; }
document.getElementById('exam-source-select').value = 'bank';
document.getElementById('exam-policy-select').value = 'strict';
document.getElementById('exam-cert-select').value = 'security_plus';
const windowObj = new Proxy({ localStorage, document, addEventListener(){}, removeEventListener(){}, setTimeout: (f) => 0, setInterval: () => 0, clearInterval(){}, clearTimeout(){},
  confirm: () => true, alert: (m) => alerts.push(String(m)), matchMedia: () => ({ matches: false, addEventListener(){}, addListener(){} }), requestAnimationFrame: () => 0, navigator: { serviceWorker: undefined, userAgent: 'node' }, location: { reload(){}, href: '', hash: '' }, innerWidth: 1200, innerHeight: 800 },
  { get(t, p){ if(p in t) return t[p]; if(p in globalThis) return globalThis[p]; return anything(); } });

const BASE = code;
const hooked = BASE.replace(/\}\)\(\);\s*$/, '  ;globalThis.__hooks = { getNotes: () => notes, DEFAULT_SEED_NOTES, QUESTION_BANKS, legalSheetHtml, settingsSheetHtml, serializeNotes, TRACKS, getTrack: () => activeTrack, switchTab, getMissed: () => missedQueue, PBQ_BANK, EXPOSURE_SUPPLEMENTAL, SEED_TEXT_FIELDS };\n})();');
globalThis.pdfjsLib = anything(); globalThis.JSZip = anything(); globalThis.sessionStorage = localStorage; globalThis.getComputedStyle = () => anything(); globalThis.HTMLElement = function(){}; globalThis.Element = function(){};
class Ev { constructor(t){ this.type = t; } }
let pendingReader = null;
globalThis.FileReader = class { readAsText(f){ this.result = f._text; pendingReader = this; } };
const errors = [];
function boot(seed){
  store = {}; els = {}; alerts = []; Object.keys(seed).forEach(k => { store[k] = seed[k]; });
  const re2 = /<(input|select)[^>]*id="([^"]+)"[^>]*>/g; let mm;
  while((mm = re2.exec(html))){ const el = document.getElementById(mm[2]); const v = /value="([^"]*)"/.exec(mm[0]); if(v && mm[1] === 'input') el.value = v[1]; if(/\schecked\b/.test(mm[0])) el.checked = true; }
  document.getElementById('exam-source-select').value = 'bank'; document.getElementById('exam-policy-select').value = 'strict'; document.getElementById('exam-cert-select').value = 'security_plus';
  ['fc-source-select','fc-domain-select'].forEach(id => { const el = document.getElementById(id); el.options = new Proxy([], { get(t, p){ if(p === 'length') return 1; if(typeof p === 'string' && /^\d+$/.test(p)) return { text: 'All', value: '' }; return t[p]; } }); el.selectedIndex = 0; });
  const run = new Function('window','document','localStorage','navigator','location','confirm','alert','setTimeout','setInterval','clearInterval','clearTimeout','matchMedia','requestAnimationFrame','Event', hooked);
  run(windowObj, document, localStorage, windowObj.navigator, windowObj.location, () => true, (m) => alerts.push(String(m)), () => 0, () => 0, () => {}, () => {}, windowObj.matchMedia, () => 0, Ev);
  return globalThis.__hooks;
}

const checks = []; const ok = (n, c) => checks.push([n, !!c]);
const OLD = 'Network+ Gap-Fill: PoE Power Modes, Ethernet Frame Fields & Fiber Optics Math (Professor Messer Course Notes)';
const NEW = 'Network+ In Depth: PoE Power Modes, Ethernet Frame Fields & Fiber Optics Math';
const F = ['terms', 'summary', 'questions'];
const THIRD = /Hack The Box|\bHTB\b|Sybex|Seidl|Chapple|Jill West|McMillan|Messer|Instructor:|CTN-102|Grading Breakdown/;
try{
  const old = (id, topic, module, cert, x) => Object.assign({ id, topic, module, date: '2026-01-01', examCert: cert, examDomain: 'secops', tags: ['t'], _seedFields: F.slice() }, x || {});
  const RET = 'CySA+ Gap-Fill: Suricata Rule Anatomy & Syntax (HTB Suricata Rule Development module)', RET2 = 'CySA+ Gap-Fill: Sysmon Fundamentals & Key Event IDs (HTB Analyzing Evil module)';
  const saved = [
    old('n1', OLD, 'CompTIA Network+ N10-009 — Professor Messer Course Notes Gap-Fill', 'network_plus'),
    { id: 'n2', topic: 'My own note', module: 'x', date: '2026-01-01', tags: [], terms: 'a', summary: 'b', questions: 'c' },
    old('n3', RET, 'CompTIA CySA+ (CS0-004) — HTB Suricata Rule Development Gap-Fill', 'cysa'),
    old('n4', RET2, 'CompTIA CySA+ (CS0-004) — HTB Analyzing Evil Gap-Fill', 'cysa', { summary: 'my own summary', _seedFields: ['terms', 'questions'] }),
    old('n5', 'Module 2: Addressing Fundamentals', 'Module 2 - Week 1: Foundations', 'network_plus', { terms: 'my edited terms', _seedFields: ['summary', 'questions'] }),
    old('n6', 'Security+ Domain 1 Gap-Fill: PKI Details, Data Obfuscation & Change Management Nuances (Sybex Practice Tests)', 'my own label', 'security_plus')
  ];
  const H = boot({ cybersec_track_v1: 'network_plus', cybersec_notes_v1: JSON.stringify(saved) });
  const ns = H.getNotes(), g = id => ns.find(n => n.id === id), S = H.DEFAULT_SEED_NOTES;
  ok('saved copy follows the new title and label and keeps its built-in text', g('n1') && g('n1').topic === NEW && /In Depth/.test(g('n1').module) && /PoE Power Delivery Modes/.test(g('n1').terms) && g('n1').summary.length > 50);
  ok('the user\'s own notes are untouched', g('n2') && g('n2').topic === 'My own note' && g('n2').terms === 'a' && g('n2').module === 'x');
  ok('an unedited copy of a retired note is removed', !g('n3'));
  ok('an edited copy of a retired note stays with the user\'s text and no blank fields', g('n4') && g('n4').summary === 'my own summary' && F.every(f => g('n4')[f]) && /retired/.test(g('n4').terms));
  ok('edited text in a renamed note is kept', g('n5') && g('n5').topic === 'Network+ Core 2: IP Addressing' && g('n5').terms === 'my edited terms' && g('n5').summary.length > 50);
  ok('a label the user changed is kept', g('n6') && g('n6').module === 'my own label' && g('n6').terms.length > 50);
  ok('replacement notes arrive once, only for the affected track', ns.filter(n => /^CySA\+ In Depth: Reading IDS/.test(n.topic)).length === 1 && !ns.some(n => n.examCert === 'linux_plus'));
  const again = H.serializeNotes(), H2 = boot({ cybersec_track_v1: 'network_plus', cybersec_notes_v1: again }), n2 = H2.getNotes();
  ok('a second load changes nothing', n2.length === ns.length && n2.every((n, i) => n.topic === ns[i].topic && F.every(f => n[f] === ns[i][f])));
  ok('built-in notes are complete, unique and name no third-party course, book, school or person', S.length === 180 && new Set(S.map(n => n.topic)).size === S.length && S.every(n => F.every(f => typeof n[f] === 'string' && n[f].length > 40) && !THIRD.test(JSON.stringify(n))));
  const all = Object.values(H.QUESTION_BANKS).reduce((a, b) => a.concat(b), []);
  ok('no question names a third-party course or refers to "the text"', !all.some(q => THIRD.test([q.question, q.explanation].concat(q.options).join(' ')) || /according to the text|cited in the text/.test(q.question)));
  const byId = id => all.filter(q => q.oid === id);
  ok('rewritten questions keep their IDs, options and answers', ['#1k2tkig1z', '#1n67p7g2e', '#w2cuuw2t', '#f654xp2l'].every(id => byId(id).length === 1 && byId(id)[0].options.length === 4 && byId(id)[0].options.includes(byId(id)[0].answer[0])));
  // retired third-party questions and the Linux Fundamentals track
  const R = JSON.parse(fs.readFileSync(require('path').join(__dirname, '..', 'banks', 'retired_questions.json'), 'utf8')), rid = new Set([].concat(...Object.values(R.ids)));
  const qh = t => { let x = 5381; for(let i = 0; i < t.length; i++) x = ((x << 5) + x + t.charCodeAt(i)) >>> 0; return '#' + x.toString(36) + t.length.toString(36); };
  ok('no retired question is left in any bank or list', rid.size > 700 && !all.some(q => rid.has(q.oid || qh(q.question)) || R.textHashes.includes(qh(q.question))) && !H.EXPOSURE_SUPPLEMENTAL.some(i => rid.has(i)));
  ok('Linux Fundamentals track, bank and PBQs are gone; Linux+ has its basics notes', !H.TRACKS.linux_fundamentals && !H.QUESTION_BANKS.linux_fundamentals && !H.PBQ_BANK.some(p => p.cert === 'linux_fundamentals') && S.filter(n => n.examCert === 'linux_plus').length === 10);
  const keepQ = H.QUESTION_BANKS.cysa[5], mq = (q, c) => ({ key: q + '::a', question: q, options: ['a', 'b'], answer: 'a', cert: c, domain: 'secops', interval: 0, ease: 2.5, reps: 0, due: 0 });
  const L = boot({ cybersec_track_v1: 'linux_fundamentals', cybersec_progress_v1: JSON.stringify({ quizAttempts: [], examAttempts: [{ ts: Date.now() - 864e5, cert: 'linux_fundamentals', scaledScore: 700, passed: true, correctCount: 8, total: 10, domainStats: { permissions: { correct: 3, total: 4 } } }] }),
    cybersec_missed_queue_v1: JSON.stringify([mq(keepQ.question, 'cysa'), mq('What is Nmap primarily used for?', 'network_plus'), mq('Any old Linux question?', 'linux_fundamentals')]),
    cybersec_notes_v1: JSON.stringify([{ id: 'mine', topic: 'My Linux note', module: 'x', date: '2026-01-01', examCert: 'linux_fundamentals', examDomain: 'shell', tags: [], terms: 'my terms', summary: 's', questions: 'q' },
      old('lf1', 'Linux Fundamentals: Regular Expressions — Grouping, Character Classes, Quantifiers, OR/AND (HTB — Not a CompTIA Track)', 'Hack The Box — Linux Fundamentals Path (Standalone, Not Part of CTN-102)', 'linux_fundamentals'),
      old('lf2', 'Linux Fundamentals: Finding Files', 'Linux Fundamentals — Core Notes', 'linux_fundamentals')]) });
  const ln = L.getNotes(), my = ln.find(n => n.id === 'mine'), l2 = ln.find(n => n.id === 'lf2');
  ok('someone on the old track lands on Linux+ with their own notes', L.getTrack() === 'linux_plus' && my && my.examCert === 'linux_plus' && my.terms === 'my terms' && !ln.some(n => n.id === 'lf1') && l2 && l2.topic === 'Linux+ Basics: Finding Files' && l2.terms.length > 50 && ln.filter(n => /^Linux\+ Basics: /.test(n.topic)).length === 10);
  ok('retired questions leave the review queue; other saved questions stay', L.getMissed().length === 1 && L.getMissed()[0].question === keepQ.question);
  let nav = ''; ['home', 'dashboard', 'exam', 'quizzes', 'readiness', 'flashcards', 'notes'].forEach(t => { try{ L.switchTab(t); }catch(e){ nav += t + ': ' + e.message + '; '; } });
  ok('main pages open with old Linux Fundamentals history saved ' + nav, !nav);
  const lg = H.legalSheetHtml();
  ok('About & Legal: not affiliated, trademarks, terms, privacy, no email address, opened from Settings and noted on the track picker', /not affiliated with, authorized by or endorsed by CompTIA/.test(lg) && /registered trademarks of CompTIA, Inc\./.test(lg) && /Terms of use/.test(lg) && /Privacy/.test(lg) && /cdnjs/.test(lg) && !/@/.test(lg) && /data-act="legal"/.test(H.settingsSheetHtml()) && /class="track-gate-legal"/.test(html));
}catch(err){ errors.push(err.message + ' ' + (err.stack || '').split('\n')[1]); }
let fail = 0; checks.forEach(([n, c]) => { console.log(c ? '  ok  ' : 'FAIL', n); if(!c) fail++; });
errors.forEach(e => { fail++; console.log('ERROR', e); });
console.log(`note-rename: ${checks.filter(c => c[1]).length} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
