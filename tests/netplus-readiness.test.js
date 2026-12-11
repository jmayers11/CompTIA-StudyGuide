/* Network+ objective readiness test: N10-009 per-objective accuracy from exam history and quiz evidence.
   Run:  node tests/netplus-readiness.test.js [path/to/index.html] */
const fs = require('fs');
const html = fs.readFileSync(process.argv[2] || require('path').join(__dirname, '..', 'index.html'), 'utf8');
const s = html.indexOf('\n<script>\n'), e = html.indexOf('\n</script>', s);
let code = html.slice(s + 10, e);
const store = {};
const localStorage = { getItem: k => (k in store ? store[k] : null), setItem: (k, v) => { store[k] = String(v); }, removeItem: k => { delete store[k]; }, key: i => Object.keys(store)[i] || null, get length(){ return Object.keys(store).length; }, clear(){ for(const k in store) delete store[k]; } };
function anything(){ const f = function(){ return anything(); };
  return new Proxy(f, { get(t, p){ if(p === Symbol.toPrimitive) return () => ''; if(p === 'length') return 0; if(p === Symbol.iterator) return function*(){}; if(p === 'then') return undefined; return anything(); }, apply(){ return anything(); }, set(){ return true; } }); }
const els = {};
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
  confirm: () => true, alert: () => {}, matchMedia: () => ({ matches: false, addEventListener(){}, addListener(){} }), requestAnimationFrame: () => 0, navigator: { serviceWorker: undefined, userAgent: 'node' }, location: { reload(){}, href: '', hash: '' }, innerWidth: 1200, innerHeight: 800 },
  { get(t, p){ if(p in t) return t[p]; if(p in globalThis) return globalThis[p]; return anything(); } });
code = code.replace(/\}\)\(\);\s*$/, '  ;globalThis.__hooks = { netObjectiveReadinessData, renderNetObjectiveReadiness, NETPLUS_OBJS, RAW_QUESTION_BANK, exposure, evidenceAdd, evidenceMeta, QUESTION_BANKS };\n})();');
globalThis.pdfjsLib = anything(); globalThis.JSZip = anything(); globalThis.sessionStorage = localStorage; globalThis.getComputedStyle = () => anything(); globalThis.HTMLElement = function(){}; globalThis.Element = function(){};
const run = new Function('window','document','localStorage','navigator','location','confirm','alert','setTimeout','setInterval','clearInterval','clearTimeout','matchMedia','requestAnimationFrame','Event', code);
class Ev { constructor(t){ this.type = t; } }
const errors = [];
try{ run(windowObj, document, localStorage, windowObj.navigator, windowObj.location, () => true, () => {}, () => 0, () => 0, () => {}, () => {}, windowObj.matchMedia, () => 0, Ev); }
catch(err){ errors.push('boot: ' + err.message + ' ' + (err.stack || '').split('\n')[1]); }
const checks = []; const ok = (n, c) => checks.push([n, !!c]);
const H = globalThis.__hooks;
try{
  ok('25 N10-009 objectives listed', H.NETPLUS_OBJS.length === 25 && H.NETPLUS_OBJS[0].obj === '1.1' && H.NETPLUS_OBJS[24].obj === '5.5');
  let D = H.netObjectiveReadinessData();
  ok('with no history every objective shows Not enough data', D.list.length === 25 && D.list.every(o => o.status === 'nodata'));
  ok('each objective counts its available bank questions', D.list.every(o => o.avail > 0));
  ok('bank questions keep their objective in the app', H.QUESTION_BANKS.network_plus.filter(q => q.obj).length > 1200);
  const ex = { network_plus: { v: 1, runs: 2, q: {}, p: {}, hist: [] } };
  const pick = (obj, n) => H.RAW_QUESTION_BANK.filter(q => q.obj === obj).slice(0, n).map(q => H.exposure.qid(q.question));
  pick('1.7', 10).forEach(id => { ex.network_plus.q[id] = [1, 1, 0, 0, 1]; });
  pick('1.7', 2).forEach(id => { ex.network_plus.q[id] = [1, 1, 0, 1, 0]; });
  pick('2.3', 12).forEach(id => { ex.network_plus.q[id] = [1, 1, 0, 1, 0]; });
  localStorage.setItem('cybersec_exposure_v1', JSON.stringify(ex));
  D = H.netObjectiveReadinessData();
  const g = o => D.list.find(x => x.obj === o);
  ok('weak objective rated Needs work', g('1.7').status === 'weak');
  ok('strong objective rated Strong', g('2.3').status === 'strong' && g('2.3').acc === 1);
  ok('a weak objective outranks unpractised ones; strong one is not recommended', D.recs[0].obj === '1.7' && !D.recs.some(o => o.obj === '2.3'));
  // quiz answers recorded through evidenceMeta carry the objective, not the domain
  const q = H.RAW_QUESTION_BANK.find(x => x.obj === '5.5');
  const m = H.evidenceMeta(q.question, 'network_plus');
  ok('quiz evidence is filed under the objective', m.obj === '5.5' && m.cert === 'network_plus');
  H.RAW_QUESTION_BANK.filter(x => x.obj === '5.5').slice(0, 9).forEach(x => { const mm = H.evidenceMeta(x.question, 'network_plus'); H.evidenceAdd('quiz', 'network_plus', mm.id, mm.obj, 0, 0); });
  D = H.netObjectiveReadinessData();
  ok('quiz answers count toward the objective', Math.round(g('5.5') ? D.list.find(x => x.obj === '5.5').pt : 0) === 9 && D.list.find(x => x.obj === '5.5').status === 'weak');
  H.renderNetObjectiveReadiness();
  const html = document.getElementById('obj-readiness').innerHTML;
  ok('panel renders 25 objective rows', (html.match(/<tr><td><strong>/g) || []).length === 25 && /N10-009 objectives/.test(html));
  ok('panel says these are not official scores or pass predictions', /not official CompTIA scores or a prediction of passing/.test(html));
}catch(err){ errors.push('test: ' + err.message + ' ' + (err.stack || '').split('\n')[1]); }
let pass = 0; checks.forEach(([n, c]) => { if(c) pass++; else console.log('FAIL', n); });
errors.forEach(e => console.log('ERROR', e));
console.log('netplus-readiness: ' + pass + ' passed, ' + (checks.length - pass) + ' failed' + (errors.length ? ', ' + errors.length + ' errors' : ''));
process.exit(pass === checks.length && !errors.length ? 0 : 1);
