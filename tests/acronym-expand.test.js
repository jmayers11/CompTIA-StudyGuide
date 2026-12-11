/* Abbreviation meanings shown in questions (display only). */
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
const hooked = BASE.replace(/\}\)\(\);\s*$/, '  ;globalThis.__hooks = { switchTab, BACKUP_KEYS, importBackupFile, validateBackupPayload, sanitizeNotesArray, getNotes: () => notes, acrSeed, acrOpt, getExam: () => examState, acrX, acrH, acrAsksMeaning, setAcrExpand, startQuizWith, renderQuizQuestion, selectQuizAnswer, getQuiz: () => quizState, ACRONYMS };\n})();');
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
  const s1 = new Set();
  const t = H.acrX('A SIEM alert shows the EDR agent flagged an IoC; the SIEM also logged it.', s1);
  ok('first use is expanded in parentheses', /SIEM \(Security Information and Event Management\) alert/.test(t) && /EDR \(Endpoint Detection and Response\)/.test(t) && /IoC \(Indicator of Compromise\)/.test(t));
  ok('later uses in the same question are not repeated', (t.match(/Security Information and Event Management/g) || []).length === 1);
  ok('options share the question\'s seen list', H.acrX('Tune the SIEM rule', s1) === 'Tune the SIEM rule');
  ok('plurals are handled', /IoCs \(Indicator of Compromise\)/.test(H.acrX('Share the IoCs with the ISAC', new Set())));
  ok('already spelled out text is left alone', H.acrX('SIEM (Security Information and Event Management) tools', new Set()) === 'SIEM (Security Information and Event Management) tools');
  ok('words inside paths or codes are not changed', H.acrX('GET /api/orders and EventCode=4625', new Set()) === 'GET /api/orders and EventCode=4625');
  ok('lowercase words are not treated as abbreviations', H.acrX('the soar and edr settings', new Set()) === 'the soar and edr settings');
  ok('DNS uses the standard expansion', /DNS \(Domain Name System\)/.test(H.acrX('DNS tunneling', new Set())));
  ok('questions about what an abbreviation means are detected', H.acrAsksMeaning('What does SOAR stand for?') && H.acrAsksMeaning('Which acronym describes...') && !H.acrAsksMeaning('A SOAR playbook isolates a host. What is the risk?'));
  const hh = H.acrH('<div class="why">The SIEM correlates events.</div><span title="SIEM">x</span>', new Set());
  ok('HTML feedback is expanded in text only, never inside tags', /The SIEM \(Security Information and Event Management\) correlates/.test(hh) && /title="SIEM"/.test(hh));
  // quiz display vs grading
  H.startQuizWith([{ question: 'Which tool should tune the SIEM rule?', options: ['SOAR playbook', 'EDR policy', 'DLP rule', 'WAF rule'], answer: 'SOAR playbook', explanation: 'SOAR automates.', domain: 'secops', domainLabel: '1.0', cert: 'cysa' }], 'custom');
  const qt = String(els['quiz-question-text'].textContent);
  ok('quiz question shows the meaning', /SIEM \(Security Information and Event Management\)/.test(qt));
  H.selectQuizAnswer('SOAR playbook', { classList: { add(){}, remove(){} } });
  ok('grading still uses the original answer text', H.getQuiz().score === 1);
  const sd = H.acrSeed(new Set(), ['Spoofing', 'Tampering', 'Repudiation', 'Denial of service']);
  ok('a framework abbreviation is not expanded when its meaning contains the options (STRIDE)', H.acrX('Which STRIDE category fits?', sd) === 'Which STRIDE category fits?');
  ok('short abbreviation-only options stay as written (no answer giveaway)', H.acrOpt('SOAR', new Set()) === 'SOAR' && H.acrOpt('EDR policy', new Set()) === 'EDR policy' && /\(/.test(H.acrOpt('Send the alert to the SOAR platform', new Set())));
  H.setAcrExpand(false);
  ok('the toggle turns expansion off (exam-style)', H.acrX('A SIEM alert', new Set()) === 'A SIEM alert' && store.cybersec_acr_expand_v1 === '0');
  H.setAcrExpand(true);
  ok('acronym trainers are never expanded (no hook in their renderers)', !/function renderAcrQ\(\)\{\n\s*try\{ setTimeout\(\(\) => acrExpandDom/.test(html));
}catch(err){ errors.push('acr: ' + err.message + ' ' + (err.stack || '').split('\n')[1]); }
let pass = 0; checks.forEach(([n, c]) => { if(c) pass++; else console.log('FAIL', n); });
errors.forEach(e => console.log('ERROR', e));
console.log('acronym-expand: ' + pass + ' passed, ' + (checks.length - pass) + ' failed' + (errors.length ? ', ' + errors.length + ' errors' : ''));
process.exit(pass === checks.length && !errors.length ? 0 : 1);
