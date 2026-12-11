/* SecAI+ objective readiness test: CY0-001 per-objective accuracy from exam history and quiz evidence.
   Run:  node tests/secai-readiness.test.js [path/to/index.html] */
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
code = code.replace(/\}\)\(\);\s*$/, '  ;globalThis.__hooks = { certObjectiveReadinessData, renderCertObjectiveReadiness, SECAI_OBJS, RAW_SECAI_BANK, exposure, evidenceAdd, evidenceMeta, QUESTION_BANKS, netObjectiveReadinessData };\n})();');
globalThis.pdfjsLib = anything(); globalThis.JSZip = anything(); globalThis.sessionStorage = localStorage; globalThis.getComputedStyle = () => anything(); globalThis.HTMLElement = function(){}; globalThis.Element = function(){};
const run = new Function('window','document','localStorage','navigator','location','confirm','alert','setTimeout','setInterval','clearInterval','clearTimeout','matchMedia','requestAnimationFrame','Event', code);
class Ev { constructor(t){ this.type = t; } }
const errors = [];
try{ run(windowObj, document, localStorage, windowObj.navigator, windowObj.location, () => true, () => {}, () => 0, () => 0, () => {}, () => {}, windowObj.matchMedia, () => 0, Ev); }
catch(err){ errors.push('boot: ' + err.message + ' ' + (err.stack || '').split('\n')[1]); }
const checks = []; const ok = (n, c) => checks.push([n, !!c]);
const H = globalThis.__hooks;
try{
  ok('15 CY0-001 objectives listed', H.SECAI_OBJS.length === 15 && H.SECAI_OBJS[0].obj === '1.1' && H.SECAI_OBJS[14].obj === '4.3');
  let D = H.certObjectiveReadinessData('secai');
  ok('with no history every objective shows Not enough data', D.list.length === 15 && D.list.every(o => o.status === 'nodata'));
  ok('each objective counts its available bank questions', D.list.every(o => o.avail > 0));
  ok('SecAI+ bank questions keep their objective in the app', H.QUESTION_BANKS.secai.every(q => /^[1-4]\.\d$/.test(q.obj || '')));
  ok('domain weights follow the exam (2.x objectives weigh most)', D.list.find(o => o.obj === '2.1').weight > D.list.find(o => o.obj === '1.1').weight);
  const ex = { secai: { v: 1, runs: 1, q: {}, p: {}, hist: [] } };
  const ids = obj => H.RAW_SECAI_BANK.filter(q => q.obj === obj).map(q => H.exposure.qid(q.question));
  ids('2.6').forEach(id => { ex.secai.q[id] = [1, 1, 0, 0, 1]; });
  ids('1.1').forEach(id => { ex.secai.q[id] = [1, 1, 0, 1, 0]; });
  localStorage.setItem('cybersec_exposure_v1', JSON.stringify(ex));
  D = H.certObjectiveReadinessData('secai');
  const g = o => D.list.find(x => x.obj === o);
  ok('weak objective rated Needs work', g('2.6').n >= 8 ? g('2.6').status === 'weak' : g('2.6').status === 'nodata');
  ok('strong objective rated Strong when enough answers', g('1.1').n >= 8 ? g('1.1').status === 'strong' : g('1.1').status === 'nodata');
  const q = H.RAW_SECAI_BANK.find(x => x.obj === '3.1');
  const m = H.evidenceMeta(q.question, 'secai');
  ok('quiz evidence is filed under the objective', m.obj === '3.1' && m.cert === 'secai');
  H.RAW_SECAI_BANK.filter(x => x.obj === '3.1').slice(0, 9).concat(H.RAW_SECAI_BANK.filter(x => x.obj === '3.1').slice(0, 9)).slice(0, 9).forEach(x => { const mm = H.evidenceMeta(x.question, 'secai'); H.evidenceAdd('quiz', 'secai', mm.id, mm.obj, 0, 0); });
  D = H.certObjectiveReadinessData('secai');
  ok('quiz answers count toward the objective', Math.round(D.list.find(x => x.obj === '3.1').pt) >= 8);
  ok('Network+ readiness still works through the shared code', H.netObjectiveReadinessData().list.length === 25);
  H.renderCertObjectiveReadiness('secai');
  const html = document.getElementById('obj-readiness').innerHTML;
  ok('panel renders 15 objective rows', (html.match(/<tr><td><strong>/g) || []).length === 15 && /CY0-001 objectives/.test(html));
  ok('panel says these are not official scores or pass predictions', /not official CompTIA scores or a prediction of passing/.test(html));
}catch(err){ errors.push('test: ' + err.message + ' ' + (err.stack || '').split('\n')[1]); }
let pass = 0; checks.forEach(([n, c]) => { if(c) pass++; else console.log('FAIL', n); });
errors.forEach(e => console.log('ERROR', e));
console.log('secai-readiness: ' + pass + ' passed, ' + (checks.length - pass) + ' failed' + (errors.length ? ', ' + errors.length + ' errors' : ''));
process.exit(pass === checks.length && !errors.length ? 0 : 1);
