/* Exam-day rehearsal, trap tagging and messy PBQs. */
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
const hooked = BASE.replace(/\}\)\(\);\s*$/, '  ;globalThis.__hooks = { TRAP_TYPES, trapIndex, trapRecord, trapLoad, trapOf, trapPanelHtml, trapNoteHtml, rehInit, rehTick, rehSummary, rehPace, rehSkip, rehPanelHtml, startRehearsal, getExam: () => examState, PBQ_BANK, RAW_CYSA_BANK, PRACTICE_FORMS, BACKUP_KEYS, pbqExTabs, startMessyPbqs, reservedPracticeIds, exposure };\n})();');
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
  // ---- trap tags
  const tagged = H.RAW_CYSA_BANK.filter(q => typeof q.trap === 'string');
  ok('282 questions carry trap tags (162 Gauntlet + 120 practice)', tagged.length === 282 && tagged.filter(q => q.rev === '2026-11-cs4h').length === 162 && tagged.filter(q => q.rev === '2026-11-cs4e').length === 120);
  ok('one tag per option, "-" exactly on the correct answers', tagged.every(q => q.trap.length === q.options.length && q.options.every((o, k) => (q.trap[k] === '-') === q.correct.includes(k))));
  ok('tags use only the 8 trap types or x', tagged.every(q => /^[-SAEOTMGWx]+$/.test(q.trap)));
  const cnt = {}; tagged.forEach(q => q.trap.split('').forEach(c => { if(c !== '-') cnt[c] = (cnt[c] || 0) + 1; }));
  ok('every trap type is used at least 15 times (' + Object.keys(H.TRAP_TYPES).map(c => c + ':' + (cnt[c] || 0)).join(' ') + ')', Object.keys(H.TRAP_TYPES).every(c => (cnt[c] || 0) >= 15));
  const tq = tagged.find(q => q.trap.includes('T') && q.correct.length === 1);
  const wrongT = tq.options[tq.trap.indexOf('T')], right = tq.options[tq.correct[0]];
  ok('trapOf names the trap of a wrong option, none for the right one', H.trapOf(tq.question, wrongT) === 'T' && H.trapOf(tq.question, right) === '');
  ok('untagged questions are ignored', H.trapRecord('not a real question', ['x']) === null);
  ok('picking a tagged wrong option counts a hit', H.trapRecord(tq.question, [wrongT]) === 'T' && H.trapLoad().t.T[0] === 1 && H.trapLoad().t.T[1] === 1);
  ok('a right answer counts the exposure only', H.trapRecord(tq.question, [right]) === '' && H.trapLoad().t.T[0] === 1 && H.trapLoad().t.T[1] === 2);
  ok('fewer than 10 answers shows a waiting message', /patterns show after 10/.test(H.trapPanelHtml(null)));
  for(let k = 0; k < 10; k++) H.trapRecord(tq.question, [wrongT]);
  const panel = H.trapPanelHtml({ T: 2 });
  ok('panel ranks traps and shows the tip for the top one', panel.includes('Trusting the surface</span>') && panel.includes('This exam: Trusting the surface ×2') && panel.includes('trap-top'));
  ok('trap progress is in Backup/Restore', H.BACKUP_KEYS.includes('cybersec_traps_v1'));
  // ---- messy PBQs
  const M = H.PBQ_BANK.filter(p => p.messy);
  ok('8 messy PBQs, 2 per domain, rev 2026-11-cs4m', M.length === 8 && ['secops','vulnmgmt','ir_mgmt','reporting'].every(d => M.filter(p => p.domain === d).length === 2) && M.every(p => p.rev === '2026-11-cs4m' && p.cert === 'cysa' && p.obj));
  ok('every messy PBQ has a tabbed exhibit with 2+ tabs whose sizes add up', M.every(p => p.exhibit && p.exhibit.tabs.length >= 2 && p.exhibit.tabs.reduce((a, t) => a + t.n, 0) === p.exhibit.lines.length));
  ok('evidence answers point at real lines, with noise left over', M.filter(p => p.type === 'evidence').every(p => p.correct.every(c => c >= 0 && c < p.exhibit.lines.length) && p.exhibit.lines.length >= p.correct.length * 2));
  ok('config answers are valid options', M.filter(p => p.type === 'config').every(p => p.rows.every(r => r.cells[1].opts.includes(r.cells[1].ans))));
  const resP = H.reservedPracticeIds('cysa').p;
  ok('messy PBQs are in the practice pool (not held back in an exam)', M.every(p => !resP.has(H.exposure.qid(p.prompt))) && H.PRACTICE_FORMS.cysa.every(f => M.every(p => !f.pbq.includes(H.exposure.qid(p.prompt)))));
  // ---- rehearsal
  document.getElementById('exam-cert-select').value = 'cysa'; document.getElementById('reh-form').value = 'fresh'; document.getElementById('exam-coldrun-form').value = 'fresh';
  H.startRehearsal();
  const st = H.getExam();
  ok('rehearsal starts a timed Cold Run with real CySA+ length (85 questions, 165 min)', st && st.rehearsal && st.isColdRun && !st.instant && st.questions.length === 85 && Math.abs(st.rehearsal.limitMs - 165 * 60000) < 5000);
  const firstMc = st.questions.findIndex(q => !(q.type && q.type !== 'mc'));
  ok('PBQs come first, like the real exam', firstMc > 0 && st.questions.slice(0, firstMc).every(q => q.type && q.type !== 'mc'));
  // answer change: wrong -> right
  const qi = firstMc + 2, q = st.questions[qi], wrong = q.options.find(o => !q.answer.includes(o));
  st.currentIndex = qi; H.rehTick(); st.selections[qi] = [wrong];
  st.currentIndex = qi + 1; H.rehTick(); st.selections[qi] = q.answer.slice();
  // right -> wrong on another
  const qj = firstMc + 5, q2 = st.questions[qj], wrong2 = q2.options.find(o => !q2.answer.includes(o));
  st.currentIndex = qj; H.rehTick(); st.selections[qj] = q2.answer.slice();
  st.currentIndex = qj + 1; H.rehTick(); st.selections[qj] = [wrong2];
  st.rehearsal.tq[firstMc + 7] = 200000;
  const sum = H.rehSummary(st, []);
  ok('changed answers are classified (1 wrong→right, 1 right→wrong)', sum.changes.wr === 1 && sum.changes.rw === 1 && sum.changes.ww === 0);
  ok('slow multiple-choice questions are listed', sum.slowCount >= 1 && sum.slow.some(x => x.n === firstMc + 8));
  ok('blank questions are counted', sum.unanswered >= 80);
  st.rehearsal.start = Date.now() - st.rehearsal.limitMs * 0.3; H.rehPace(); H.rehPace();
  ok('pace check fires once at 25% of the time', st.rehearsal.checks.length === 1 && st.rehearsal.checks[0].f === 0.25 && st.rehearsal.checks[0].target === 21);
  st.rehearsal.strategy = 'skip'; st.currentIndex = 0; H.rehSkip();
  ok('skip strategy flags the PBQ and jumps to the first multiple-choice question', st.flagged[0] === true && st.currentIndex === firstMc);
  const ph = H.rehPanelHtml(H.rehSummary(st, []));
  ok('pacing report shows time, checks, changes and advice', /pacing report/.test(ph) && /25% of the time/.test(ph) && /wrong → right/.test(ph) && /left blank/.test(ph));
  // tabs helper
  st.questions[0] = M[0]; st.currentIndex = 0; st._exTab = { 0: 1 };
  const tb = H.pbqExTabs(M[0].exhibit);
  ok('exhibit tabs show only the selected slice', tb && tb.cur === 1 && tb.show(M[0].exhibit.tabs[0].n) && !tb.show(0) && /data-extab="2"/.test(tb.bar));
}catch(e){ checks.push(['no exceptions: ' + (e && e.stack || e), false]); }
let pass = 0, fail = 0;
checks.forEach(([n, c]) => { console.log((c ? '  ok   ' : 'FAIL ') + n); c ? pass++ : fail++; });
console.log(`rehearsal-traps: ${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
