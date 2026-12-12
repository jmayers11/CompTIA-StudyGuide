/* CySA+ exhibit rewrites (banks/cysa_exhibits_e*.py): rewritten practice-exam questions show their evidence as a
   log/table/output exhibit, keep their original IDs, and keep a valid, balanced answer key. */
const fs = require('fs');
const html = fs.readFileSync(process.argv[2] || require('path').join(__dirname, '..', 'index.html'), 'utf8');
function lit(name){
  const i = html.indexOf('const ' + name + ' = '); const L = html.slice(i).split('\n'); const first = L[0];
  if(/[\]}];\s*$/.test(first)) return eval('(' + first.slice(first.indexOf('= ') + 2).replace(/;\s*$/, '') + ')');
  let b = 1; while(!/^  \];/.test(L[b])) b++;
  return eval('(' + L.slice(0, b + 1).join('\n').slice(first.indexOf('= ') + 2).replace(/;\s*$/, '') + ')');
}
const qid = t => { t = String(t || ''); let h = 5381; for(let i = 0; i < t.length; i++){ h = ((h << 5) + h + t.charCodeAt(i)) >>> 0; } return '#' + h.toString(36) + t.length.toString(36); };
const checks = []; const ok = (n, c) => checks.push([n, !!c]);
const raw = lit('RAW_CYSA_BANK'), X = lit('CYSA_EXHIBITS'), PF = lit('PRACTICE_FORMS');
const orig = {}; raw.forEach(q => { orig[q.oid || qid(q.question)] = JSON.parse(JSON.stringify(q)); });
// apply the same patch the app applies at load
const s = html.indexOf('  (function(){\n    const qh', html.indexOf('const CYSA_EXHIBITS')), e = html.indexOf('/* CYSA_EXHIBITS_END */');
const RAW_CYSA_BANK = raw; const CYSA_EXHIBITS = X; eval(html.slice(s, e));
const by = {}; raw.forEach(q => { by[q.oid || qid(q.question)] = q; });
const keys = Object.keys(X);
ok(keys.length + ' rewrites, every one keyed to an existing question', keys.length > 0 && keys.every(k => orig[k]));
ok('IDs unchanged: each rewritten item now carries its original ID as oid', keys.every(k => by[k] && by[k].oid === k && by[k].exhibit === 1));
const examIds = new Set(PF.cysa.filter(f => f.n <= 20).flatMap(f => Object.values(f.mc).flat()));
ok('rewrites only touch practice exams 1-20', keys.every(k => examIds.has(k)));
ok('practice exams still resolve every question', PF.cysa.every(f => Object.values(f.mc).flat().every(id => by[id])));
ok('each rewrite has an exhibit block (3+ lines) and ends with a question', keys.every(k => { const L = by[k].question.split('\n'); return L.length >= 3 && /\?(\s*\(Select TWO\.\))?$/.test(L[L.length - 1].trim()); }));
ok('answer keys valid and options distinct', keys.every(k => { const q = by[k]; return q.correct.length >= 1 && q.correct.every(c => c >= 0 && c < q.options.length) && new Set(q.options.map(o => o.toLowerCase())).size === q.options.length && (/Select TWO/.test(q.question) ? q.correct.length === 2 : q.correct.length === 1); }));
ok('rewrites that keep their options keep the same answer', keys.filter(k => !X[k].o).every(k => JSON.stringify(by[k].options) === JSON.stringify(orig[k].options) && JSON.stringify(by[k].correct) === JSON.stringify(orig[k].correct)));
const six = keys.filter(k => by[k].options.length === 6);
ok(`5- and 6-option "Select TWO" items added (${six.length} six-option)`, six.length >= 1 && six.every(k => by[k].correct.length === 2 && !by[k].trap));
const W = t => t.split(/\s+/).filter(Boolean).length;
const changed = keys.filter(k => X[k].o).map(k => by[k]).filter(q => q.correct.length === 1);
ok('new single-answer option sets: correct option not uniquely longest', changed.every(q => { const L = q.options.map(W), c = L[q.correct[0]]; return !(c === Math.max(...L) && L.filter(x => x === c).length === 1); }));
// coverage: every exam that has been reworked shows evidence in at least 24 of its 81 questions (~30%)
const art = q => /\n/.test(q.question);
const touched = PF.cysa.filter(f => f.n <= 20 && Object.values(f.mc).flat().some(id => X[id]));
const share = touched.map(f => [f.n, Object.values(f.mc).flat().filter(id => art(by[id])).length]);
ok('exhibit share: exams 1-15 and 19-20 at 60%+ (49+ of 81), Validation 16-18 near the real ratio (34-40) (' + share.map(x => x.join(':')).join(' ') + ')', share.length === 20 && share.every(([n, c]) => n >= 16 && n <= 18 ? c >= 34 && c <= 40 : c >= 49));
ok('exam runner renders exhibit lines in a monospace box', /function examQTextSet/.test(html) && /\.q-exhibit\{/.test(html) && /examQTextSet\(document\.getElementById\('exam-question-text'\)/.test(html));
let failed = 0; checks.forEach(([n, c]) => { console.log((c ? '  ok   ' : '  FAIL ') + n); if(!c) failed++; });
console.log(`cysa-exhibits: ${checks.length - failed} passed, ${failed} failed`); process.exit(failed ? 1 : 0);
