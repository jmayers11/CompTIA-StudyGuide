/* QA audit (2026-12-12): the option rewrites in QA_OPTION_FIXES must never move or drop a key, change an option count,
   duplicate an option or orphan a question ID, and the remediated CySA+ practice exams must stay inside the
   length-cue limits (no "longest answer" cue and no reverse "shortest answer" cue). Statistical checks only:
   they do not establish technical correctness. */
const { execFileSync } = require('child_process'); const path = require('path'); const fs = require('fs'); const os = require('os');
const file = process.argv[2] || path.join(__dirname, '..', 'index.html');
const tool = path.join(__dirname, '..', 'tools', 'qa_audit.js');
const checks = []; const ok = (n, c) => checks.push([n, !!c]);
const html = fs.readFileSync(file, 'utf8');
const m = html.match(/const QA_OPTION_FIXES = (\{.*?\});\n/);
ok('QA_OPTION_FIXES block present', m);
const FX = m ? JSON.parse(m[1]) : {};
const keys = (cert, extra) => { const out = path.join(os.tmpdir(), 'qaof_' + cert + (extra ? '_raw' : '') + '.json');
  execFileSync('node', [tool, file, '--keys', cert, out].concat(extra ? [extra] : [])); return JSON.parse(fs.readFileSync(out, 'utf8')); };
let total = 0;
for(const [cert, fx] of Object.entries(FX)){
  const before = keys(cert, '--nofix'), after = keys(cert); let missing = 0, moved = 0, count = 0, dup = 0, applied = 0;
  for(const id of Object.keys(fx)){ total++; const b = before[id], a = after[id]; if(!b || !a){ missing++; continue; }
    if(a.fixed) applied++; if(JSON.stringify(a.c) !== JSON.stringify(b.c)) moved++; if(a.o.length !== b.o.length) count++; if(new Set(a.o).size !== a.o.length) dup++; }
  const n = Object.keys(fx).length;
  ok(`${cert}: all ${n} fixed IDs exist in the bank`, missing === 0);
  ok(`${cert}: every fix applied at load time`, applied === n);
  ok(`${cert}: no key index moved`, moved === 0);
  ok(`${cert}: option counts unchanged and options distinct`, count === 0 && dup === 0);
  ok(`${cert}: question count and IDs unchanged`, Object.keys(before).length === Object.keys(after).length && Object.keys(before).every(k => k in after));
}
ok('fixes present (' + total + ')', total > 0);
// exam-level guard for the remediated CySA+ practice exams
const out = path.join(os.tmpdir(), 'qaof_audit.json'); execFileSync('node', [tool, file, '--json', out]);
const R = JSON.parse(fs.readFileSync(out, 'utf8'));
const ex = Object.entries(R.exams).filter(([k]) => k.startsWith('cysa #'));
ok('22 CySA+ practice exams measured', ex.length === 22);
const hi = ex.filter(([, e]) => e.uniquely_longest > 0.33).map(([k]) => k);
ok('every CySA+ practice exam: key is uniquely longest in at most 33% of items' + (hi.length ? ' (over: ' + hi.join(', ') + ')' : ''), !hi.length);
const lo = ex.filter(([, e]) => e.strategies.shortest_chars.acc > 0.36).map(([k]) => k);
ok('every CySA+ practice exam: shortest-answer strategy at most 36%' + (lo.length ? ' (over: ' + lo.join(', ') + ')' : ''), !lo.length);
const lg = ex.filter(([, e]) => e.strategies.longest_chars.acc > 0.38).map(([k]) => k);
ok('every CySA+ practice exam: longest-answer strategy at most 38%' + (lg.length ? ' (over: ' + lg.join(', ') + ')' : ''), !lg.length);
let failed = 0; checks.forEach(([n, c]) => { console.log((c ? '  ok   ' : '  FAIL ') + n); if(!c) failed++; });
console.log(`qa-option-fixes: ${checks.length - failed} passed, ${failed} failed`); process.exit(failed ? 1 : 0);
