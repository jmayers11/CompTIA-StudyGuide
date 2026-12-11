/* CySA+ "odd process or session" scenario set (rev "2026-12-cs4p", 15 items).
   Spot the process, port or session that doesn't fit in EDR, netstat/ss, Sysmon and Zeek output.
   Checks structure, objective tags, exam-pool eligibility and the answer-giveaway gates.
   Run:  node tests/cysa-port-anomaly.test.js [path/to/index.html] */
const fs = require('fs');
const html = fs.readFileSync(process.argv[2] || require('path').join(__dirname, '..', 'index.html'), 'utf8');
let pass = 0, fail = 0;
function check(name, ok, info){ if(ok){ pass++; } else { fail++; console.log('FAIL', name, info === undefined ? '' : info); } }
const i = html.indexOf('const RAW_CYSA_BANK = ['), j = html.indexOf('\n  ];', i);
const bank = html.slice(i, j).split('\n').map(l => l.trim()).filter(l => l.startsWith('{')).map(l => eval('(' + l.replace(/,\s*$/, '') + ')'));
const P = bank.filter(q => q.rev === '2026-12-cs4p');
check('15 items found', P.length === 15, P.length);
check('oids unique across the bank', new Set(bank.map(q => q.oid).filter(Boolean)).size === bank.filter(q => q.oid).length);
check('objective tags match domain', P.every(q => ['1.2', '1.3', '3.2'].includes(q.obj) && (q.obj[0] === '1' ? q.domain === 'secops' : q.domain === 'ir_mgmt')));
check('every stem is a scenario (25+ words)', P.every(q => q.question.split(/\s+/).length >= 25));
check('most stems include log or tool output', P.filter(q => q.question.includes('\n')).length >= 12);
check('4+ unique options, valid keys', P.every(q => q.options.length >= 4 && new Set(q.options).size === q.options.length && q.correct.every(c => c >= 0 && c < q.options.length)));
check('Select TWO items have two keys', P.every(q => (/Select TWO/.test(q.question) ? 2 : 1) === q.correct.length));
check('explanations have 25+ words', P.every(q => q.why.split(/\s+/).length >= 25));
const W = s => (String(s).match(/\S+/g) || []).length;
const S = P.filter(q => q.correct.length === 1);
let longest = 0, ratios = [], pos = [0, 0, 0, 0];
S.forEach(q => { const k = q.correct[0], L = q.options.map(W), o = L.filter((_, x) => x !== k); if(L[k] > Math.max(...o)) longest++; ratios.push(L[k] / (o.reduce((a, b) => a + b, 0) / o.length)); pos[k]++; });
check('correct answer uniquely longest in <= 15%', longest / S.length <= 0.15, longest);
const r = ratios.reduce((a, b) => a + b, 0) / ratios.length;
check('length ratio within 0.90-1.10', r >= 0.90 && r <= 1.10, r.toFixed(2));
check('stored positions spread (no slot over 40%)', Math.max(...pos) / S.length <= 0.4, pos.join('/'));
const sup = html.indexOf('const EXPOSURE_SUPPLEMENTAL = '); const SUP = new Set(eval(html.slice(sup, html.indexOf('\n', sup)).replace(/^\s*const EXPOSURE_SUPPLEMENTAL = /, '').replace(/;\s*$/, '')));
check('items are in the exam pool, not quiz-only', P.every(q => !SUP.has(q.oid)));
check('no raw </ in item text', P.every(q => !JSON.stringify(q).includes('</')));
console.log('cysa-port-anomaly: ' + pass + ' passed, ' + fail + ' failed');
process.exit(fail ? 1 : 0);
