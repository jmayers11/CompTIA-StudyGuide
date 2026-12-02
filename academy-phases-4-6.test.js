/* Academy Phases 4-6: Command Center labs, SOC shift 7, mastery states, pathways, v1-to-v2 migration, capstones and portfolio. */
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
const hooked = BASE.replace(/\}\)\(\);\s*$/, '  ;globalThis.__hooks = { ACADEMY_MODULES, ACADEMY_LESSONS, AC_CAPSTONES, AC_PATHWAYS, AC_VERSION, acLessonStatus, acNextLesson, acPortfolioMarkdown, acCapstoneOptionOrder, getAcData: () => acData, CLI_LABS, SOC_SHIFTS, startLab, getLabRun: () => labRun, BACKUP_KEYS };\n})();');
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
const lenGate = (items, label) => { let longest = 0, worst = 0; items.forEach(([opts, ans]) => { const L = opts.map(o => o.length), c = L[ans], o = Math.max(...L.filter((x, i) => i !== ans)); if(c > o) longest++; worst = Math.max(worst, c / o); }); return [longest / items.length, worst]; };
try{
  const H = boot({ cybersec_track_v1: 'cysa' });
  // ---- Command Center labs (Phase 4)
  ok('Command Center: at least 40 terminal labs with unique ids', H.CLI_LABS.length >= 40 && new Set(H.CLI_LABS.map(l => l.id)).size === H.CLI_LABS.length);
  ok('Command Center: every lab step has a prompt and at least one valid regex answer', H.CLI_LABS.every(l => l.steps.every(s => s.prompt && (s.kind !== 'cmd' || (Array.isArray(s.accept) && s.accept.length && s.accept.every(r => { try{ new RegExp(r); return true; }catch(e){ return false; } }))))));
  const ccAsk = []; H.CLI_LABS.filter(l => /^cysa-cc-/.test(l.id)).forEach(l => l.steps.forEach(s => { if(s.kind === 'ask' && s.answer && s.answer.type === 'choice') ccAsk.push([s.answer.options, s.answer.correct]); }));
  const [ccLong, ccWorst] = lenGate(ccAsk); const ccPos = [0, 0, 0, 0]; ccAsk.forEach(([o, c]) => ccPos[c]++);
  ok('Command Center: new CySA+ lab questions are not length or position giveaways (longest ' + Math.round(ccLong * 100) + '%, worst ' + ccWorst.toFixed(2) + ', positions ' + ccPos.join('/') + ')', ccAsk.length >= 10 && ccLong <= 0.5 && ccWorst <= 1.3 && ccPos.every(n => n > 0));
  ['guided', 'practice', 'assessment'].forEach(m => { H.startLab(H.CLI_LABS[0].id, m); const r = H.getLabRun(); ok('Command Center: ' + m + ' mode starts a run in that mode', r && r.mode === m && r.idx === 0); });
  H.startLab(H.CLI_LABS[0].id, 'bogus'); ok('Command Center: unknown mode falls back to practice', H.getLabRun().mode === 'practice');
  // ---- SOC shift 7 (Phase 4)
  const s7 = H.SOC_SHIFTS.find(s => s.id === 's7');
  ok('SOC: shift 7 exists with six alerts, each with telemetry, a valid evidence key and a disposition', s7 && s7.alerts.length === 6 && s7.alerts.every(a => a.tele && a.tele.length && a.key >= 0 && a.key < a.tele.length && a.disp && a.why));
  const t2 = s7.alerts.filter(a => a.t2).map(a => [a.t2.o, 0]);
  const [t2long, t2worst] = lenGate(t2);
  ok('SOC: shift 7 Tier 2 answers are not length giveaways (worst ratio ' + t2worst.toFixed(2) + ')', t2worst <= 1.3 && t2long <= 0.5);
  // ---- Pathways (Phase 5)
  const allMods = H.ACADEMY_MODULES.map(m => m.id).sort().join();
  ok('pathways: four pathways, each covering every module exactly once', Object.keys(H.AC_PATHWAYS).length === 4 && Object.values(H.AC_PATHWAYS).every(p => p.modules.slice().sort().join() === allMods));
  ok('pathways: next lesson for a new learner is the first lesson of the chosen pathway', (() => { const l = H.acNextLesson(); return l && l.module === H.AC_PATHWAYS.classroom.modules[0] && l.n === 1; })());
  const He = boot({ cybersec_track_v1: 'cysa', cybersec_academy_v1: JSON.stringify({ v: 2, lessons: {}, bookmarks: [], notes: {}, prefs: { pathway: 'exam' }, capstones: {} }) });
  ok('pathways: the exam-cram pathway changes the recommended next lesson', (() => { const l = He.acNextLesson(); return l && l.module === He.AC_PATHWAYS.exam.modules[0]; })());
  // ---- Migration v1 -> v2 (Phase 5/6 data safety)
  const v1 = { v: 1, lessons: { 'm01-l1': { slide: 4, seen: ['intro', 'objectives'], checks: {}, assess: { best: 0.8, last: 0.8, tries: 1, ts: Date.now() } } }, bookmarks: [{ l: 'm01-l1', s: 2 }], notes: { 'm01-l1#intro': 'my note' }, prefs: { rate: 1.1 } };
  const Hm = boot({ cybersec_academy_v1: JSON.stringify(v1) }); const dm = Hm.getAcData();
  ok('migration: v1 data upgrades to v2 and keeps lessons, bookmarks, notes and prefs', dm.v === Hm.AC_VERSION && dm.v >= 2 && dm.lessons['m01-l1'].slide === 4 && dm.bookmarks.length === 1 && dm.notes['m01-l1#intro'] === 'my note' && dm.prefs.rate === 1.1);
  ok('migration: v2 adds an empty capstones record and a default Classroom pathway', dm.capstones && typeof dm.capstones === 'object' && !Array.isArray(dm.capstones) && dm.prefs.pathway === 'classroom');
  const Hb = boot({ cybersec_academy_v1: JSON.stringify({ v: 2, lessons: {}, prefs: { pathway: 'nonsense' }, capstones: [1, 2] }) }); const db = Hb.getAcData();
  ok('migration: invalid pathway and capstones values are repaired', db.prefs.pathway === 'classroom' && !Array.isArray(db.capstones));
  // ---- Mastery states (Phase 5)
  const L = H.ACADEMY_LESSONS[0], now = Date.now(), day = 864e5;
  const st = rec => { const Hs = boot({ cybersec_academy_v1: JSON.stringify({ v: 2, lessons: rec ? { [L.id]: rec } : {}, prefs: {}, capstones: {} }) }); return Hs.acLessonStatus(Hs.ACADEMY_LESSONS[0]).k; };
  const cases = [
    ['Not started', null, 'notstarted'],
    ['Introduced', { seen: ['intro'], checks: {} }, 'introduced'],
    ['Learning', { seen: ['intro', 'objectives', 'concept'], checks: {} }, 'learning'],
    ['Practicing', { seen: ['intro', 'objectives'], checks: { c1: { tries: 1 } } }, 'practicing'],
    ['Proficient', { seen: ['intro'], checks: {}, assess: { best: 0.8, last: 0.8, tries: 1, ts: now } }, 'proficient'],
    ['Mastered', { seen: ['intro'], checks: {}, assess: { best: 1, last: 1, tries: 2, ts: now } }, 'mastered'],
    ['Review required (old)', { seen: ['intro'], checks: {}, assess: { best: 0.9, last: 0.9, tries: 2, ts: now - 40 * day } }, 'review'],
    ['Review required (recent drop)', { seen: ['intro'], checks: {}, assess: { best: 0.9, last: 0.5, tries: 3, ts: now } }, 'review']
  ];
  cases.forEach(([name, rec, k]) => ok('mastery: ' + name + ' state', st(rec) === k));
  // ---- Capstones and portfolio (Phase 6)
  ok('capstones: four capstones with valid objectives, briefs and three tasks each', H.AC_CAPSTONES.length >= 4 && H.AC_CAPSTONES.every(c => /^[1-4]\.[1-6]$/.test(c.obj) && c.brief && c.tasks.length >= 3 && c.tasks.every(t => t.opts.length === 4 && t.ans >= 0 && t.ans < 4 && t.why && new Set(t.opts).size === 4)));
  const capItems = []; H.AC_CAPSTONES.forEach(c => c.tasks.forEach(t => capItems.push([t.opts, t.ans])));
  const [capLong, capWorst] = lenGate(capItems);
  ok('capstones: correct answers are not length giveaways (longest in ' + Math.round(capLong * 100) + '%, worst ratio ' + capWorst.toFixed(2) + ')', capLong <= 0.5 && capWorst <= 1.3);
  const pos = [0, 0, 0, 0]; H.AC_CAPSTONES.forEach(c => c.tasks.forEach((t, i) => { const order = H.acCapstoneOptionOrder(c, i); pos[order.indexOf(t.ans)]++; }));
  ok('capstones: displayed correct-answer positions use all four slots (' + pos.join('/') + ')', pos.every(n => n > 0) && Math.max(...pos) / capItems.length <= 0.4);
  const md = H.acPortfolioMarkdown();
  ok('portfolio: export is clearly labelled as simulated training and not real experience', /SIMULATED TRAINING ARTIFACT/.test(md) && /not represent employment/i.test(md) && /not certification scores/i.test(md));
  ok('academy progress (including capstones) remains in Backup/Restore', H.BACKUP_KEYS.includes('cybersec_academy_v1'));
}catch(e){ checks.push(['no exceptions: ' + (e && e.stack || e), false]); }
let pass = 0, fail = 0;
checks.forEach(([n, c]) => { console.log((c ? '  ok   ' : 'FAIL ') + n); c ? pass++ : fail++; });
console.log(`academy-phases-4-6: ${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
