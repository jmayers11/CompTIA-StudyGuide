// Practice exams for the newer tracks must not re-ask the same question in different words.
// Flags any pair of multiple-choice items in DIFFERENT practice exams whose question + answer wording overlaps heavily.
// Usage: node tests/form-overlap.test.js [index.html]
const fs = require('fs'), path = require('path');
const file = process.argv[2] || path.join(__dirname, '..', 'index.html');
const h = fs.readFileSync(file, 'utf8');
let pass = 0, fail = 0;
const check = (name, ok, info) => { if (ok) pass++; else { fail++; console.log('FAIL ' + name + (info ? ' ' + info : '')); } };
const pf0 = h.indexOf('const PRACTICE_FORMS = '), pf1 = h.indexOf(';\n', pf0);
const ALLF = eval('(' + h.slice(pf0 + 23, pf1) + ')');
const qidT = t => { let x = 5381; for (let k = 0; k < t.length; k++) x = ((x << 5) + x + t.charCodeAt(k)) >>> 0; return '#' + x.toString(36) + t.length.toString(36); };
const words = s => new Set((s.toLowerCase().match(/[a-z0-9]+/g) || []).filter(w => w.length > 3));
const jac = (a, b) => { let i = 0; a.forEach(w => { if (b.has(w)) i++; }); return i / Math.max(1, a.size + b.size - i); };
const TRACKS = { cloud_plus: 'RAW_CLOUDPLUS_BANK', linux_plus: 'RAW_LINUXPLUS_BANK', securityx: 'RAW_SECURITYX_BANK' };
for (const [ck, raw] of Object.entries(TRACKS)) {
  const a = h.indexOf('const ' + raw + ' = '); if (a < 0) { check(ck + ' bank present', false); continue; }
  const b = h.indexOf('];\n', a);
  const bank = JSON.parse(h.slice(h.indexOf('[', a), b + 1));
  const byId = new Map(bank.map(q => [qidT(q.question), q]));
  const forms = ALLF[ck] || [];
  const items = [];
  forms.forEach(f => Object.values(f.mc).flat().forEach(id => { const q = byId.get(id); if (q) items.push({ form: f.n, w: words(q.question + ' ' + q.options[q.correct[0]]), q: q.question }); }));
  const bad = [];
  for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) {
    if (items[i].form === items[j].form) continue;
    if (jac(items[i].w, items[j].w) >= 0.6) bad.push(`${items[i].form}/${items[j].form}: ${items[i].q.slice(0, 45)} ~ ${items[j].q.slice(0, 45)}`);
  }
  check(`${ck}: no near-duplicate questions across practice exams`, bad.length === 0, `${bad.length} pairs; e.g. ${bad.slice(0, 3).join(' | ')}`);
}
console.log(`form-overlap: ${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
