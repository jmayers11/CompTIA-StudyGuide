// Network+ bank: every question carries a valid N10-009 objective tag (except a few exam-format questions).
// Usage: node tests/netplus-objectives.test.js [index.html]
const fs = require('fs'), path = require('path');
const file = process.argv[2] || path.join(__dirname, '..', 'index.html');
const h = fs.readFileSync(file, 'utf8');
const reg = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'NETPLUS_OBJECTIVES.json'), 'utf8'));
const valid = new Set(reg.objectives.map(o => o.id));
let pass = 0, fail = 0;
const check = (name, ok, info) => { if (ok) pass++; else { fail++; console.log('FAIL ' + name + (info ? ' ' + info : '')); } };

function arr(name) {
  const i = h.indexOf('const ' + name + ' = [');
  let j = h.indexOf('[', i), d = 0, k = j, s = null;
  for (; k < h.length; k++) {
    const c = h[k];
    if (s) { if (c === '\\') { k++; continue } if (c === s) s = null; continue }
    if (c === '"' || c === "'" || c === '`') { s = c; continue }
    if (c === '/' && h[k + 1] === '/') { k = h.indexOf('\n', k); continue }
    if (c === '/' && h[k + 1] === '*') { k = h.indexOf('*/', k) + 1; continue }
    if (c === '[') d++; else if (c === ']') { d--; if (!d) break }
  }
  return eval(h.slice(j, k + 1));
}
const bank = arr('RAW_QUESTION_BANK');
// Questions about the exam itself (length, time, scoring, PBQ strategy) have no content objective.
const EXAM_FORMAT = /N10-009\) (has up to|exam is scored)|total time allowed for the CompTIA Network\+|performance-based question \(PBQ\), what is generally the best first step|N10-009 exam\. What is the maximum number of questions|finish the CompTIA Network\+ N10-009 exam|performance-based question opens with/;
const untagged = bank.filter(q => !q.obj && !EXAM_FORMAT.test(q.question));
check('every Network+ question has an objective tag', untagged.length === 0, untagged.slice(0, 3).map(q => q.question.slice(0, 60)).join(' | '));
const badObj = bank.filter(q => q.obj && !valid.has(q.obj));
check('every tag is a real N10-009 objective', badObj.length === 0, badObj.slice(0, 3).map(q => q.obj).join(', '));
const seen = new Set(bank.map(q => q.obj).filter(Boolean));
check('all 25 objectives have questions', [...valid].every(o => seen.has(o)), [...valid].filter(o => !seen.has(o)).join(', '));
check('exam-format exceptions stay few', bank.filter(q => !q.obj).length <= 5, String(bank.filter(q => !q.obj).length));
check('STATIC_QUESTION_BANK keeps the obj field', /explanation: q\.explanation \|\| q\.why \|\| '',\s*obj: q\.obj \|\| ''/.test(h));
// Defender-side rewrites (2026-12-10): keep original IDs; no attacker evasion how-to left in the bank.
const rw = bank.filter(q => q.src === 'defender-rewrite-2026-12-10');
check('34 defender-side rewrites present, each keeping its original ID', rw.length === 34 && rw.every(q => /^#[0-9a-z]+$/.test(q.oid || '')));
check('rewritten IDs are unique', new Set(rw.map(q => q.oid)).size === rw.length);
const evasion = bank.filter(q => /-D RND|--source-port 53|decoy scanning option|least stealthy|bypass a firewall|evasion results|enumeration phase|stealth/i.test(q.question + ' ' + q.options.join(' ')));
check('no evasion or enumeration how-to questions remain', evasion.length === 0, evasion.slice(0, 3).map(q => q.question.slice(0, 50)).join(' | '));
const Ln = s => s.length, badRw = rw.filter(q => { const c = Ln(q.options[q.correct[0]]), mx = Math.max(...q.options.filter((o, i) => i !== q.correct[0]).map(Ln)); return c > 30 && c > 1.3 * mx; });
check('rewritten items: correct option never more than 1.3x the longest distractor', badRw.length === 0, badRw.slice(0, 5).map(q => q.question.slice(0, 50)).join(' | '));
const longestRw = rw.filter(q => { const c = Ln(q.options[q.correct[0]]); return q.options.every((o, i) => i === q.correct[0] || Ln(o) < c); }).length;
check('rewritten items: correct option longest in at most 50%', longestRw / rw.length <= 0.5, `${longestRw}/${rw.length}`);
check('STATIC_QUESTION_BANK keeps oid for rewritten questions', /obj: q\.obj \|\| '',\s*oid: q\.oid/.test(h));
console.log(`netplus-objectives: ${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
