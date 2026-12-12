// Editor aid: show, for every QA option fix of a cert, the ORIGINAL key text next to the NEW option at the key index,
// so a misplaced key is caught before release. Usage: node tools/qa_fix_review.js <original.html> <new.html> <cert>
const { execFileSync } = require('child_process'); const path = require('path');
const [orig, neu, cert] = process.argv.slice(2);
const dump = f => { const j = path.join(require('os').tmpdir(), 'qa_rev_' + path.basename(f) + '.json');
  execFileSync('node', [path.join(__dirname, 'qa_audit.js'), f, '--keys', cert, j]); return require(j); };
const A = dump(orig), B = dump(neu); let bad = 0;
for(const [id, b] of Object.entries(B)){ if(!b.fixed) continue; const a = A[id]; if(!a){ console.log('MISSING', id); bad++; continue; }
  const same = JSON.stringify(a.c) === JSON.stringify(b.c) && a.o.length === b.o.length;
  console.log((same ? '' : 'KEYIDX ') + id + '\n   was: ' + a.c.map(i => a.o[i]).join(' | ') + '\n   now: ' + b.c.map(i => b.o[i]).join(' | ')); if(!same) bad++; }
console.error('problems:', bad);
