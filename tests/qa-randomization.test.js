/* QA audit (2026-12-12): answer-order randomization and grading-by-identity for every interactive question type.
   Runs 10,000 simulated shuffles per randomization path and checks uniform position, grading, persistence,
   placeholder behaviour and that the master bank is never mutated. */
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
const hooked = BASE.replace(/\}\)\(\);\s*$/, '  ;globalThis.__hooks = { shuffle, instantiatePBQ, gradeExamQuestion, isQuestionAnswered, PBQ_BANK, examSaveReplacer, examSaveReviver, qaDisplayOrder, qaIsNaturalOrder, qaNaturalOrder, pbqShuffleConfigRows, QUESTION_BANKS, startQuizWith, getQuiz: () => quizState };\n})();');
globalThis.pdfjsLib = anything(); globalThis.JSZip = anything(); globalThis.sessionStorage = localStorage; globalThis.getComputedStyle = () => anything(); globalThis.HTMLElement = function(){}; globalThis.Element = function(){};
class Ev { constructor(t){ this.type = t; } }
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

const checks = []; const ok = (n, c, extra) => checks.push([n + (extra ? ' (' + extra + ')' : ''), !!c]);
const N = 10000;
const chi = (counts, exp) => counts.reduce((t, c, i) => t + (c - exp[i]) * (c - exp[i]) / exp[i], 0);
// chi-square critical values at p = 0.001 for df = 1..9
const CRIT = [0, 10.83, 13.82, 16.27, 18.47, 20.52, 22.46, 24.32, 26.12, 27.88];
try{
  const H = boot({ cybersec_track_v1: 'cysa' });
  const snapshot = JSON.stringify(H.PBQ_BANK);
  // 1) the base Fisher-Yates shuffle is uniform for n = 2..6
  for(const n of [2, 3, 4, 5, 6]){
    const pos = new Array(n).fill(0); for(let t = 0; t < N; t++){ const a = H.shuffle([...Array(n).keys()]); pos[a.indexOf(0)]++; }
    ok(`shuffle(): element 0 lands uniformly over ${n} positions in ${N} runs`, chi(pos, pos.map(() => N / n)) < CRIT[n - 1], pos.join('/'));
  }
  // 2) PBQ config dropdowns: correct option position is uniform across 10,000 instantiations (all shuffled cells pooled per option-count)
  const cfg = H.PBQ_BANK.filter(p => p.type === 'config');
  let cellsAll = 0, natural = 0;
  cfg.forEach(p => p.rows.forEach(r => r.cells.forEach(c => { if(c.opts){ cellsAll++; if(H.qaIsNaturalOrder(c.opts)) natural++; } })));
  ok(`config dropdowns found: ${cellsAll}, natural-order (shown sorted): ${natural}`, cellsAll > 500 && natural < cellsAll * 0.25);
  const byN = {}; const firstCredit = { got: 0, exp: 0 };
  for(let t = 0; t < N; t++){
    const def = cfg[t % cfg.length], q = H.instantiatePBQ(def);
    q.rows.forEach((r, ri) => r.cells.forEach((c, ci) => { if(!c.opts) return; const orig = def.rows[ri].cells[ci];
      if(H.qaIsNaturalOrder(orig.opts)) return;
      const ans = Array.isArray(orig.ans) ? orig.ans : [orig.ans]; const k = c.opts.length;
      (byN[k] = byN[k] || new Array(k).fill(0))[c.opts.findIndex(o => ans.includes(o))]++;
      firstCredit.got += ans.includes(c.opts[0]) ? 1 : 0; firstCredit.exp += ans.length / k; }));
  }
  Object.entries(byN).filter(([k, v]) => v.reduce((a, b) => a + b, 0) >= 200 * k).forEach(([k, v]) => { const tot = v.reduce((a, b) => a + b, 0);
    ok(`config ${k}-option dropdowns: correct position uniform over ${tot} samples`, chi(v, v.map(() => tot / k)) < CRIT[k - 1], v.join('/')); });
  ok('"always pick the first dropdown option" earns no more than chance', Math.abs(firstCredit.got - firstCredit.exp) / firstCredit.exp < 0.05, `got ${firstCredit.got}, chance ${Math.round(firstCredit.exp)}`);
  // 3) grading by identity survives shuffling, partial credit intact, untouched dropdowns earn nothing
  let gradeOk = 0, gradeN = 0, blankZero = 0, placeholderNot = 0;
  cfg.forEach(def => { for(let t = 0; t < 20; t++){ const q = H.instantiatePBQ(def); const full = {}, part = {};
    def.rows.forEach((r, ri) => r.cells.forEach((c, ci) => { if(c.opts){ const a = Array.isArray(c.ans) ? c.ans[0] : c.ans; full[ri + ':' + ci] = a; } }));
    const keys = Object.keys(full); keys.forEach((k, i) => { if(i > 0) part[k] = full[k]; });
    const g = H.gradeExamQuestion(q, full), gp = H.gradeExamQuestion(q, part), gb = H.gradeExamQuestion(q, {}), gph = H.gradeExamQuestion(q, Object.fromEntries(keys.map(k => [k, ''])));
    gradeN++; if(g.isCorrect && g.credit === 1 && (keys.length < 2 || (gp.credit > 0 && gp.credit < 1))) gradeOk++;
    if(!gb.isCorrect && gb.credit === 0) blankZero++; if(gph.credit === 0) placeholderNot++; } });
  ok(`config grading by value after shuffling: ${gradeOk}/${gradeN} full + partial checks`, gradeOk === gradeN);
  ok('untouched dropdowns and the placeholder value never earn credit', blankZero === gradeN && placeholderNot === gradeN);
  // 4) evidence item-mode: items permuted, key remapped, uniform correct positions, grading by identity
  const evi = H.PBQ_BANK.filter(p => p.type === 'evidence' && p.mode === 'items');
  let evFirst = 0, evExp = 0, evOk = 0;
  for(let t = 0; t < N; t++){ const def = evi[t % evi.length], q = H.instantiatePBQ(def);
    const key = def.correct.map(c => q.items.indexOf(def.items[c]));
    if(H.gradeExamQuestion(q, key).isCorrect && key.every((k, i) => q.correct.includes(k))) evOk++;
    evFirst += q.correct.includes(0) ? 1 : 0; evExp += def.correct.length / def.items.length; }
  ok(`evidence items: grading by identity correct in ${evOk}/${N} shuffled instances`, evOk === N);
  ok('evidence items: first item is correct only at the chance rate', Math.abs(evFirst - evExp) / evExp < 0.05, `got ${evFirst}, chance ${Math.round(evExp)}`);
  // 5) persistence: a saved attempt restores the same order and the same grading
  { const def = cfg[3], q = H.instantiatePBQ(def), sel = {}; q.rows.forEach((r, ri) => r.cells.forEach((c, ci) => { if(c.opts) sel[ri + ':' + ci] = c.opts[0]; }));
    const st = { questions: [q], selections: [sel] }; const back = JSON.parse(JSON.stringify(st, H.examSaveReplacer), H.examSaveReviver);
    ok('save/resume keeps the dropdown order and the selections', JSON.stringify(back.questions[0].rows) === JSON.stringify(q.rows) && JSON.stringify(back.selections[0]) === JSON.stringify(sel));
    ok('save/resume grades the restored answers exactly as before', H.gradeExamQuestion(back.questions[0], back.selections[0]).credit === H.gradeExamQuestion(q, sel).credit);
    const q2 = H.instantiatePBQ(def); let differs = false; for(let t = 0; t < 30 && !differs; t++){ if(JSON.stringify(H.instantiatePBQ(def).rows) !== JSON.stringify(q.rows)) differs = true; }
    ok('a new attempt can get a new order', differs); }
  // 6) natural orders are preserved
  ok('natural-order detection recognises numeric, time, duration and priority scales', ['1 - Fix now|2 - This week|3 - Normal SLA|4 - Exception', '15 minutes|24 hours|Never', '1|6|11|36|149', 'Low|Medium|High|Critical'].every(s => H.qaIsNaturalOrder(s.split('|'))) && !H.qaIsNaturalOrder(['Policy', 'Standard', 'Procedure', 'Guideline']));
  ok('scales are shown sorted, not in authored order (times, numbers, severity words)',
    JSON.stringify(H.qaNaturalOrder(['13:03:41', '12:53:41', '12:58:41', '13:08:41'])) === JSON.stringify(['12:53:41', '12:58:41', '13:03:41', '13:08:41'])
    && JSON.stringify(H.qaNaturalOrder(['High', 'Low', 'Critical', 'Medium'])) === JSON.stringify(['Low', 'Medium', 'High', 'Critical'])
    && JSON.stringify(H.qaNaturalOrder(['Never', '24 hours', '15 minutes'])) === JSON.stringify(['15 minutes', '24 hours', 'Never']));
  { let same = 0, tot = 0, sorted = 0; cfg.forEach(def => { const a = H.instantiatePBQ(def), b = H.instantiatePBQ(def);
      def.rows.forEach((r, ri) => r.cells.forEach((c, ci) => { if(!c.opts || !H.qaIsNaturalOrder(c.opts)) return; tot++;
        const x = a.rows[ri].cells[ci].opts, y = b.rows[ri].cells[ci].opts; if(x.join() === y.join()) same++;
        if(x.join() === H.qaNaturalOrder(c.opts).join()) sorted++; })); });
    ok(`every scale dropdown (${tot}) is shown in its sorted natural order on every attempt`, tot > 0 && same === tot && sorted === tot);
    let f = 0, l = 0, e = 0; cfg.forEach(def => def.rows.forEach(r => r.cells.forEach(c => { if(!c.opts || !H.qaIsNaturalOrder(c.opts)) return;
      const o = H.qaNaturalOrder(c.opts), ans = Array.isArray(c.ans) ? c.ans : [c.ans]; if(ans.includes(o[0])) f++; if(ans.includes(o[o.length - 1])) l++; e += ans.length / o.length; })));
    ok(`sorted scales don't favour the ends: key first ${f}, key last ${l}, chance ${e.toFixed(1)} each`, f <= e * 1.6 + 3 && l <= e * 1.6 + 3); }
  // 7) master bank never mutated
  for(let t = 0; t < 500; t++) H.instantiatePBQ(H.PBQ_BANK[t % H.PBQ_BANK.length]);
  ok('PBQ master bank unchanged after thousands of instantiations', JSON.stringify(H.PBQ_BANK) === snapshot);
  // 8) qaDisplayOrder: stable per key, seeded reproducible, uniform across keys
  { const a = H.qaDisplayOrder('k1', 4), b = H.qaDisplayOrder('k1', 4); ok('display order is stable for the same item (navigation does not reshuffle)', a.join() === b.join());
    const pos = [0, 0, 0, 0]; for(let t = 0; t < N; t++) pos[H.qaDisplayOrder('u' + t, 4).indexOf(0)]++;
    ok(`display order uniform over ${N} items`, chi(pos, [N / 4, N / 4, N / 4, N / 4]) < CRIT[3], pos.join('/'));
    const sp = [0, 0, 0, 0]; for(let t = 0; t < N; t++) sp[H.qaDisplayOrder('s' + t, 4, 'day-1').indexOf(0)]++;
    ok(`seeded display order uniform over ${N} items`, chi(sp, [N / 4, N / 4, N / 4, N / 4]) < CRIT[3], sp.join('/')); }
  // 9) multiple-choice: the quiz entry point copies and shuffles; the bank is untouched; answer identity kept
  { const bank = H.QUESTION_BANKS.cysa.filter(q => q.answer.length === 1).slice(0, 400), snap = JSON.stringify(bank);
    const pos = [0, 0, 0, 0]; let kept = 0, tot = 0;
    for(let r = 0; r < 25; r++){ H.startQuizWith(bank, 'test'); const Q = H.getQuiz(); Q.questions.forEach((q, i) => { if(q.options.length !== 4) return; tot++; pos[q.options.indexOf(q.answer)]++; if(q.options.includes(q.answer) && bank[i].answer[0] === q.answer) kept++; }); }
    ok(`quiz options shuffled per run: correct position uniform over ${tot} samples`, chi(pos, pos.map(() => tot / 4)) < CRIT[3], pos.join('/'));
    ok('quiz keeps answer identity and never mutates the bank', kept === tot && JSON.stringify(bank) === snap); }
}catch(e){ checks.push(['harness error: ' + (e && e.stack || e), false]); }
let failed = 0; checks.forEach(([n, c]) => { console.log((c ? '  ok   ' : '  FAIL ') + n); if(!c) failed++; });
console.log(`qa-randomization: ${checks.length - failed} passed, ${failed} failed`); process.exit(failed ? 1 : 0);
