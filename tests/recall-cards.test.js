/* Quick Recall flashcard deck: data quality, source wiring, due-review inclusion and SM-2 rating. */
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
const hooked = BASE.replace(/\}\)\(\);\s*$/, '  ;globalThis.__hooks = { RECALL_CARDS, fcCollectRecallCards, fcCollectDueCards, fcAllDomainOptions, fcApplyFilters, getPool: () => fcPool, fcMark, fcKeyFor, getMastery: () => fcMastery };\n})();');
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
  const D = H.RECALL_CARDS;
  ok('deck has at least 100 cards', D.length >= 100);
  ok('every card has a front, back and a CySA+ domain', D.every(c => c.front && c.back && ['secops','vulnmgmt','ir_mgmt','reporting'].includes(c.domain)));
  ok('fronts are unique', new Set(D.map(c => c.front)).size === D.length);
  ok('all four CySA+ domains are represented', ['secops','vulnmgmt','ir_mgmt','reporting'].every(d => D.some(c => c.domain === d)));
  ok('backs are short one-line recall answers (<= 260 chars)', D.every(c => c.back.length <= 260));
  const R = H.fcCollectRecallCards();
  ok('collector labels cards with CySA+ domain names', R.length === D.length && R.every(c => /^\d\.0 /.test(c.domainLabel)));
  ok('source button and select option exist', /data-value="recall"/.test(html) && /<option value="recall">/.test(html));
  document.getElementById('fc-source-select').value = 'recall';
  document.getElementById('fc-domain-select').value = '';
  document.getElementById('fc-hide-known').checked = false;
  H.fcApplyFilters();
  ok('choosing Quick Recall loads the whole deck', H.getPool().length === D.length && H.getPool().every(c => c.noteTopic === 'Quick Recall deck'));
  document.getElementById('fc-domain-select').value = 'ir_mgmt';
  H.fcApplyFilters();
  ok('domain filter narrows the deck', H.getPool().length > 0 && H.getPool().every(c => c.domain === 'ir_mgmt'));
  ok('CySA+ domains appear in the domain filter', H.fcAllDomainOptions().some(([k]) => k === 'ir_mgmt'));
  const first = H.getPool()[0];
  H.fcMark('again');
  const st = H.getMastery()[H.fcKeyFor(first)];
  ok('rating a recall card stores an SM-2 schedule', st && typeof st === 'object' && st.reps === 0);
  st.due = Date.now() - 1000;
  ok('a due recall card shows up in Due for Review', H.fcCollectDueCards().some(c => c.front === first.front));
  ok('recall keys are separate from the progress keys list (no new storage key needed)', !/cybersec_recall/.test(html));
}catch(err){ errors.push('recall: ' + err.message + ' ' + (err.stack || '').split('\n')[1]); }
let fail = 0; checks.forEach(([n, c]) => { if(!c){ fail++; console.log('FAIL', n); } });
errors.forEach(e => { fail++; console.log('ERROR', e); });
console.log(`recall-cards: ${checks.filter(c => c[1]).length} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
