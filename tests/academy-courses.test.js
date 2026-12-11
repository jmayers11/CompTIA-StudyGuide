/* Academy courses other than CySA+ (academy_src/courses/*): structure and answer-giveaway gates.
   Run:  node tests/academy-courses.test.js [path/to/index.html] */
const fs = require('fs');
const html = fs.readFileSync(process.argv[2] || require('path').join(__dirname, '..', 'index.html'), 'utf8');
let pass = 0, fail = 0;
function check(name, ok, info){ if(ok){ pass++; } else { fail++; console.log('FAIL', name, info === undefined ? '' : info); } }
const i = html.indexOf('const ACADEMY_COURSES = '), j = html.indexOf(';\n  let ACADEMY_MODULES', i);
check('ACADEMY_COURSES present', i > 0 && j > i);
const C = JSON.parse(html.slice(i + 'const ACADEMY_COURSES = '.length, j).replace(/<\\\//g, '</'));
check('CySA+ course kept with 110 lessons', C.cysa && C.cysa.lessons.length === 110, C.cysa && C.cysa.lessons.length);
const REQUIRED = ['Introduction', 'Learning objectives', 'Knowledge checkpoint', 'Common misconceptions', 'Lesson summary', 'Knowledge assessment'];
const ids = [];
Object.keys(C).filter(k => k !== 'cysa').forEach(k => {
  const c = C[k];
  check(`${k}: has title, prefix and objectives`, c.title && c.prefix && c.objs && Object.keys(c.objs).length > 0);
  check(`${k}: modules use the course's objectives`, c.modules.every(m => m.objs.every(o => c.objs[o])));
  const qs = [];
  c.lessons.forEach(l => {
    ids.push(l.id);
    check(`${k}/${l.id}: id prefix`, l.id.startsWith(c.prefix));
    check(`${k}/${l.id}: minutes is a number`, typeof l.minutes === 'number' && l.minutes > 0);
    check(`${k}/${l.id}: objectives valid`, l.obj.length && l.obj.every(o => c.objs[o]));
    const kinds = new Set(l.slides.map(s => s.kind));
    check(`${k}/${l.id}: required slide kinds`, REQUIRED.every(x => kinds.has(x)), REQUIRED.filter(x => !kinds.has(x)).join(', '));
    l.slides.forEach(s => s.blocks.forEach(b => {
      if(b.t === 'assess') b.items.forEach(it => qs.push(it));
      if(b.t === 'check') [b].concat(b.variants || []).forEach(it => qs.push(it));
    }));
  });
  const logs = []; c.lessons.forEach(l => l.slides.forEach(s => s.blocks.forEach(b => { if(b.t === 'log') logs.push(b); })));
  check(`${k}: log blocks hold one string per line`, logs.every(b => b.lines.every(x => typeof x === 'string')));
  qs.forEach((q, n) => check(`${k}: question ${n} has a reason per option`, Array.isArray(q.why) && q.why.length === q.opts.length));
  const L = s => String(s).length;
  let longest = 0, bad = [];
  qs.forEach(q => { const c0 = L(q.opts[q.ans]), others = q.opts.filter((o, x) => x !== q.ans).map(L), mx = Math.max(...others);
    if(c0 > mx) longest++; if(c0 > 30 && c0 > 1.3 * mx) bad.push(q.q.slice(0, 60)); });
  check(`${k}: correct option never more than 1.3x the longest distractor`, bad.length === 0, bad.join(' | '));
  if(k !== 'cysa'){
    const terse = []; qs.forEach(q => q.why.forEach((w, x) => { if(x !== q.ans && /^(No|Unrelated|Not this)\.?$/.test(String(w).trim())) terse.push(q.q.slice(0, 50) + ' -> ' + q.opts[x]); }));
    check(`${k}: wrong-option reasons explain why (no bare "No." / "Unrelated.")`, terse.length === 0, terse.slice(0, 5).join(' | '));
  }
  if(qs.length >= 10){
    check(`${k}: correct option longest in at most 50% of questions`, longest / qs.length <= 0.5, `${longest}/${qs.length}`);
    const pos = [0, 0, 0, 0, 0, 0]; qs.forEach(q => pos[q.ans]++);
    check(`${k}: no answer position used more than 40%`, Math.max(...pos) / qs.length <= 0.4, pos.join('/'));
  }
});
C.cysa.lessons.forEach(l => ids.push(l.id));
check('lesson ids unique across courses', new Set(ids).size === ids.length);
check('Network+ Academy listed in the Network+ menu', /network_plus: \[\['Learn', \['academy', /.test(html));
check('SecAI+ Academy listed in the SecAI+ menu', /secai: \[\['Learn', \['academy', /.test(html));
check('Linux+ Academy listed in the Linux+ menu', /linux_plus: \[\['Learn', \['academy', /.test(html));
check('Cloud+ Academy listed in the Cloud+ menu', /cloud_plus: \[\['Learn', \['academy', /.test(html));
check('SecurityX Academy listed in the SecurityX menu', /securityx: \[\['Learn', \['academy', /.test(html));
console.log('academy-courses: ' + pass + ' passed, ' + fail + ' failed');
process.exit(fail ? 1 : 0);
