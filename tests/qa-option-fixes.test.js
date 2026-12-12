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
    if(a.fixed) applied++; if(JSON.stringify(a.c) !== JSON.stringify(b.c) && !(b.kf && b.kf.length > 20)) moved++; if(a.o.length !== b.o.length) count++; if(new Set(a.o).size !== a.o.length) dup++; }
  const n = Object.keys(fx).length;
  ok(`${cert}: all ${n} fixed IDs exist in the bank`, missing === 0);
  ok(`${cert}: every fix applied at load time`, applied === n);
  ok(`${cert}: no key index moved except documented key corrections`, moved === 0);
  ok(`${cert}: option counts unchanged and options distinct`, count === 0 && dup === 0);
  ok(`${cert}: question count and IDs unchanged`, Object.keys(before).length === Object.keys(after).length && Object.keys(before).every(k => k in after));
}
ok('fixes present (' + total + ')', total > 0);
// Key-text guard: after a rewrite, the option at the key index must still be the closest match to the original key,
// so a key can't silently swap places with a distractor. Deliberate key rewordings are listed with their reason.
const REWORDED = { '#1mfi8tj1k': 'key corrected for accuracy (Server 2003 added forest trusts)' };
{ const W = s => new Set(String(s).toLowerCase().match(/[a-z0-9]+/g)?.filter(w => w.length > 2) || []);
  const sim = (a, b) => { const A = W(a), B = W(b); let i = 0; A.forEach(w => { if(B.has(w)) i++; }); return i / Math.max(1, new Set([...A, ...B]).size); };
  const swapped = [];
  for(const cert of Object.keys(FX)){ const before = keys(cert, '--nofix'), after = keys(cert);
    for(const id of Object.keys(FX[cert])){ const a = before[id], b = after[id]; if(!a || !b || REWORDED[id] || (b.kf && b.kf.length > 20)) continue;
      b.c.forEach(ci => { const old = a.o[ci]; const s0 = sim(old, b.o[ci]); const best = b.o.reduce((m, o, j) => sim(old, o) > sim(old, b.o[m]) ? j : m, ci);
        if(best !== ci && s0 < 0.5) swapped.push(id); }); } }
  ok('no key swapped with a distractor in any rewrite' + (swapped.length ? ' (check: ' + swapped.join(', ') + ')' : ''), !swapped.length); }
// exam-level guard for the remediated CySA+ practice exams
const out = path.join(os.tmpdir(), 'qaof_audit.json'); execFileSync('node', [tool, file, '--json', out]);
const R = JSON.parse(fs.readFileSync(out, 'utf8'));
const ex = Object.entries(R.exams).filter(([k]) => k.startsWith('cysa #'));
ok('22 CySA+ practice exams measured', ex.length === 22);
// Limits (tightened 2026-12-12 after the CySA+ remediation). Chance is about 24%. One exam has ~80 items (standard
// error ~4.8 points), the 22 exams pooled have ~1,780 (standard error ~1 point), so the pooled limits are the strict ones.
const STRATS = ['longest_chars', 'shortest_chars', 'most_words', 'most_technical', 'most_qualifiers', 'most_actions', 'stem_echo'];
const over = (lim, f) => ex.filter(([, e]) => f(e) > lim).map(([k]) => k);
let o = over(0.31, e => e.uniquely_longest);
ok('every CySA+ exam: key is uniquely longest in at most 31% of items' + (o.length ? ' (over: ' + o.join(', ') + ')' : ''), !o.length);
o = over(0.34, e => e.strategies.longest_chars.acc);
ok('every CySA+ exam: "pick the longest" scores at most 34%' + (o.length ? ' (over: ' + o.join(', ') + ')' : ''), !o.length);
o = over(0.35, e => e.strategies.shortest_chars.acc);
ok('every CySA+ exam: "pick the shortest" scores at most 35% (no reverse cue)' + (o.length ? ' (over: ' + o.join(', ') + ')' : ''), !o.length);
o = []; ex.forEach(([k, e]) => STRATS.forEach(st => { if(e.strategies[st].acc > e.baseline + 0.13) o.push(k + ' ' + st); }));
ok('every CySA+ exam: no surface strategy beats chance by more than 13 points' + (o.length ? ' (over: ' + o.join(', ') + ')' : ''), !o.length);
const N = ex.reduce((t, [, e]) => t + e.n, 0), pooled = f => ex.reduce((t, [, e]) => t + f(e) * e.n, 0) / N;
const base = pooled(e => e.baseline);
STRATS.forEach(st => { const v = pooled(e => e.strategies[st].acc);
  ok(`22 exams pooled (n=${N}): "${st}" ${(100 * v).toFixed(1)}% is within 5 points of chance ${(100 * base).toFixed(1)}%`, v <= base + 0.05); });
const C = R.certs.cysa;
ok(`whole CySA+ bank (n=${C.n}): key uniquely longest ${(100 * C.uniquely_longest).toFixed(1)}% <= 30%`, C.uniquely_longest <= 0.30);
ok(`whole CySA+ bank: "pick the longest" ${(100 * C.strategies.longest_chars.acc).toFixed(1)}% <= 33%`, C.strategies.longest_chars.acc <= 0.33);
ok(`whole CySA+ bank: "pick the shortest" ${(100 * C.strategies.shortest_chars.acc).toFixed(1)}% <= 30%`, C.strategies.shortest_chars.acc <= 0.30);
let failed = 0; checks.forEach(([n, c]) => { console.log((c ? '  ok   ' : '  FAIL ') + n); if(!c) failed++; });
console.log(`qa-option-fixes: ${checks.length - failed} passed, ${failed} failed`); process.exit(failed ? 1 : 0);
