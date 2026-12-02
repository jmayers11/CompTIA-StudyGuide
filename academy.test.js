/* CySA+ Academy: objective registry, lesson schema and the slide player. */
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
const hooked = BASE.replace(/\}\)\(\);\s*$/, '  ;globalThis.__hooks = { ACADEMY_MODULES, ACADEMY_LESSONS, AC_CALLOUTS, AC_OBJ_OFFICIAL, academyRegistry, acOpen, acGo, renderAcademy, acSummaryMarkdown, acPrintHtml, acSearch, acAllCallouts, acLessonStatus, acLoad, getAc: () => ac, getAcData: () => acData, COVERAGE_CONCEPTS, BACKUP_KEYS, switchTab, CYSA_DOMAINS };\n})();');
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
try{
  const H = boot({ cybersec_track_v1: 'cysa' });
  // ---- registry
  const R = H.academyRegistry();
  const objs = R.domains.reduce((a, d) => a.concat(d.objectives), []);
  ok('registry: 4 domains weighted 34/26/24/16 (sum 100%)', R.domains.length === 4 && R.domains.map(d => Math.round(d.weight * 100)).join() === '34,26,24,16');
  ok('registry: 15 official objectives with descriptions', objs.length === 15 && objs.every(o => o.description && o.description.length > 20));
  ok('registry: 194 subobjectives, each under its own objective', objs.reduce((a, o) => a + o.subobjectives.length, 0) === 194 && objs.every(o => o.subobjectives.length > 0));
  ok('registry: every objective has planned lessons and practice items', objs.every(o => o.lessons.planned > 0 && o.assessments.mc > 0));
  ok('registry: source and verification date stated', /comptia\.org/.test(R.source) && /2026-12-01/.test(R.source));
  // ---- curriculum outline
  const M = H.ACADEMY_MODULES, L = H.ACADEMY_LESSONS;
  ok('outline: 15-25 modules, 90-120 lessons, unique module ids', M.length >= 15 && M.length <= 25 && new Set(M.map(m => m.id)).size === M.length && (() => { const n = M.reduce((a, m) => a + m.lessons.length, 0); return n >= 90 && n <= 120; })());
  ok('outline: every objective is covered by at least one module', Object.keys(H.AC_OBJ_OFFICIAL).every(o => M.some(m => m.objs.includes(o))));
  ok('outline: modules use valid domains and objective ids', M.every(m => H.CYSA_DOMAINS.some(d => d.key === m.dom) && m.objs.every(o => H.AC_OBJ_OFFICIAL[o] && o[0] === H.CYSA_DOMAINS.find(d => d.key === m.dom).label[0])));
  // ---- lesson schema
  const SUBS = new Set(H.COVERAGE_CONCEPTS.map(c => c[1]));
  const errs = [];
  ok('lessons: unique ids', new Set(L.map(l => l.id)).size === L.length);
  L.forEach(l => {
    const m = M.find(x => x.id === l.module); if(!m || m.lessons[l.n - 1] !== l.title) errs.push(l.id + ': not in its module outline');
    if(!l.obj.every(o => m && m.objs.includes(o))) errs.push(l.id + ': objective not in module');
    (l.subs || []).forEach(s => { if(!SUBS.has(s)) errs.push(l.id + ': unknown subobjective ' + s); });
    if(!l.sources || !l.sources.length) errs.push(l.id + ': no sources');
    if(new Set(l.slides.map(s => s.id)).size !== l.slides.length) errs.push(l.id + ': duplicate slide ids');
    l.slides.forEach(s => {
      if(!s.title || !s.kind || !s.blocks.length) errs.push(l.id + '/' + s.id + ': incomplete slide');
      if(!s.notes) errs.push(l.id + '/' + s.id + ': no instructor notes');
      s.blocks.forEach(b => {
        if(b.t === 'callout' && (!H.AC_CALLOUTS[b.k] || !b.why)) errs.push(s.id + ': callout without valid type or reason');
        if(b.t === 'check'){ [b].concat(b.variants || []).forEach(v => { if(!(v.ans >= 0 && v.ans < v.opts.length) || v.why.length !== v.opts.length) errs.push(s.id + ': bad checkpoint'); }); if(!b.hint) errs.push(s.id + ': checkpoint without hint'); }
        if(b.t === 'order' && b.ans.slice().sort().join() !== b.items.map((x, i) => i).join()) errs.push(s.id + ': order answer is not a permutation');
        if(b.t === 'assess') b.items.forEach((it, i) => { if(!(it.ans >= 0 && it.ans < it.opts.length) || !it.why || new Set(it.opts).size !== it.opts.length) errs.push(s.id + ': bad assessment item ' + i); });
        if(b.t === 'svg'){ const parts = (b.svg.match(/data-part="([a-z0-9]+)"/g) || []).map(x => x.slice(11, -1)); if(!parts.length || parts.some(p => !b.parts[p])) errs.push(s.id + ': diagram part without explanation'); }
        if(b.t === 'demo' && b.steps.length < 2) errs.push(s.id + ': demo too short');
      });
    });
    const kinds = l.slides.map(s => s.kind);
    ['Introduction', 'Learning objectives', 'Knowledge checkpoint', 'Common misconceptions', 'Lesson summary', 'Knowledge assessment'].forEach(k => { if(!kinds.includes(k)) errs.push(l.id + ': missing ' + k + ' slide'); });
    const assess = l.slides.reduce((a, s) => a.concat(s.blocks.filter(b => b.t === 'assess')), []);
    if(!assess.length || assess[0].items.length < 5) errs.push(l.id + ': assessment needs at least 5 items');
  });
  ok('lessons: schema valid (' + (errs.slice(0, 5).join('; ') || 'no errors') + ')', errs.length === 0);
  ok('lessons: answer positions in the assessment are not all the same', L.every(l => { const a = l.slides.reduce((x, s) => x.concat(s.blocks.filter(b => b.t === 'assess')), [])[0]; return new Set(a.items.map(i => i.ans)).size > 1 || a.items.length < 3; }));
  // ---- answer-quality gates across every lesson question (checkpoints, variants, assessments)
  const QS = [];
  L.forEach(l => l.slides.forEach(s => s.blocks.forEach(b => { if(b.t === 'assess') QS.push(...b.items); if(b.t === 'check') QS.push(b, ...(b.variants || [])); })));
  const posN = [0, 0, 0, 0]; QS.forEach(q => posN[q.ans]++);
  ok('lessons: correct answers spread across positions (none above 40%; ' + posN.join('/') + ')', posN.every(n => n / QS.length <= 0.4));
  const lens = QS.map(q => { const c = q.opts[q.ans].length, o = Math.max(...q.opts.filter((x, i) => i !== q.ans).map(x => x.length)); return [c, o]; });
  const longest = lens.filter(([c, o]) => c > o).length / QS.length, giveaway = lens.filter(([c, o]) => c > 30 && c > 1.3 * o).length;
  ok('lessons: the correct answer is not a length giveaway (longest in ' + Math.round(longest * 100) + '%, ' + giveaway + ' far longer)', longest <= 0.5 && giveaway === 0);
  // ---- player behaviour
  const l = L[0];
  H.switchTab('academy');
  H.acOpen(l.id);
  let A = H.getAc(), D = H.getAcData();
  ok('player: opening a lesson starts at slide 1 and records it as seen', A.view === 'player' && A.slide === 0 && D.lessons[l.id].seen.includes(l.slides[0].id));
  H.acGo(3); H.acGo(99);
  ok('player: navigation is clamped to the last slide and saved for resume', H.getAc().slide === l.slides.length - 1 && JSON.parse(store.cybersec_academy_v1).lessons[l.id].slide === l.slides.length - 1);
  H.acGo(-5); ok('player: navigation is clamped to the first slide', H.getAc().slide === 0);
  ok('status: learning after visiting multiple slides', H.acLessonStatus(l).k === 'learning');
  const d2 = JSON.parse(store.cybersec_academy_v1); d2.lessons[l.id].assess = { best: 0.8, last: 0.8, tries: 1 }; store.cybersec_academy_v1 = JSON.stringify(d2);
  const H2 = boot({ cybersec_track_v1: 'cysa', cybersec_academy_v1: store.cybersec_academy_v1 });
  ok('progress persists across reloads and 80% counts as proficient', H2.acLessonStatus(l).k === 'proficient');
  ok('corrupted academy data is repaired on load', (() => { const H3 = boot({ cybersec_academy_v1: '{"lessons":[1,2],"bookmarks":"x","notes":null}' }); const d = H3.getAcData(); return d.lessons && !Array.isArray(d.lessons) && Array.isArray(d.bookmarks) && d.bookmarks.length === 0 && typeof d.notes === 'object'; })());
  const md = H.acSummaryMarkdown(l);
  ok('summary download contains every slide title and the sources', l.slides.every(s => md.includes('## ' + s.title)) && md.includes('## Sources'));
  const ph = H.acPrintHtml(l);
  ok('print view contains the slides but not the interactive answers', l.slides.every(s => ph.includes(s.title.replace(/'/g, '&#39;').replace(/&/g, '&amp;').slice(0, 10)) || ph.includes(s.title.slice(0, 10))) && !/ac-asubmit/.test(ph));
  ok('search finds lesson content', H.acSearch('EPSS').length >= 3 && H.acSearch('zzzz-none').length === 0);
  ok('callout library collects every callout with a type', H.acAllCallouts().length >= 10 && H.acAllCallouts().every(x => H.AC_CALLOUTS[x.b.k]));
  ok('academy progress is included in Backup/Restore', H.BACKUP_KEYS.includes('cybersec_academy_v1'));
}catch(e){ checks.push(['no exceptions: ' + (e && e.stack || e), false]); }
let pass = 0, fail = 0;
checks.forEach(([n, c]) => { console.log((c ? '  ok   ' : 'FAIL ') + n); c ? pass++ : fail++; });
console.log(`academy: ${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
