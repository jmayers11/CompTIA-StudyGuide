// SecAI+ (CY0-001) track and bank: wiring, objective tags, and no-giveaway option gates.
// Usage: node tests/secai-bank.test.js [index.html]
const fs = require('fs'), path = require('path');
const file = process.argv[2] || path.join(__dirname, '..', 'index.html');
const h = fs.readFileSync(file, 'utf8');
const reg = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'SECAI_OBJECTIVES.json'), 'utf8'));
const valid = new Set(reg.objectives.map(o => o.id));
let pass = 0, fail = 0;
const check = (name, ok, info) => { if (ok) pass++; else { fail++; console.log('FAIL ' + name + (info ? ' ' + info : '')); } };
const a = h.indexOf('const RAW_SECAI_BANK = '), b = h.indexOf('/* SECAI_BANK_END */');
check('bank present between markers', a > 0 && b > a);
const bank = JSON.parse(h.slice(h.indexOf('[', a), h.lastIndexOf('];', b) + 1));
const DOM = { '1': 'concepts', '2': 'securing', '3': 'assisted', '4': 'grc' };
check('at least 60 questions (one full exam)', bank.length >= 60, String(bank.length));
check('every question has a valid CY0-001 objective', bank.every(q => valid.has(q.obj)));
check('domain matches the objective number', bank.every(q => DOM[q.obj[0]] === q.domain));
check('all 15 objectives covered', [...valid].every(o => bank.some(q => q.obj === o)));
check('four options, one correct, explanation present', bank.every(q => q.options.length === 4 && q.correct.length === 1 && q.why && q.why.length > 40));
check('question text unique', new Set(bank.map(q => q.question)).size === bank.length);
const L = s => s.length; let longest = 0; const bad = [];
bank.forEach(q => { const c = L(q.options[q.correct[0]]), mx = Math.max(...q.options.filter((o, i) => i !== q.correct[0]).map(L));
  if (c > mx) longest++; if (c > 30 && c > 1.3 * mx) bad.push(q.question.slice(0, 50)); });
check('correct option never more than 1.3x the longest distractor', bad.length === 0, bad.slice(0, 6).join(' | '));
check('correct option longest in at most 50% of questions', longest / bank.length <= 0.5, `${longest}/${bank.length}`);
const pos = [0, 0, 0, 0]; bank.forEach(q => pos[q.correct[0]]++);
check('no answer position used more than 40%', Math.max(...pos) / bank.length <= 0.4, pos.join('/'));
// wiring
check('track defined', /secai: \{ label: 'CompTIA SecAI\+', icon: '[^']+', cert: 'secai'/.test(h));
check('certification: 60 questions, 60 minutes, passing 600', /secai: \{ label: 'CompTIA SecAI\+ \(CY0-001\)', passingScore: 600, domains: SECAI_DOMAINS, examQuestions: 60, examMinutes: 60 \}/.test(h));
check('domain weights 17/40/24/19', /0\.17[\s\S]{0,120}0\.40[\s\S]{0,120}0\.24[\s\S]{0,120}0\.19/.test(h.slice(h.indexOf('const SECAI_DOMAINS'), h.indexOf('const SECAI_DOMAINS') + 600)));
check('bank registered', /secai: transformBank\(RAW_SECAI_BANK\)/.test(h));
check('exam and note selectors list SecAI+', (h.match(/<option value="secai">CompTIA SecAI\+ \(CY0-001\)<\/option>/g) || []).length >= 2);
check('nav layout for the track', /secai: \[\['Learn'/.test(h));
// SecAI+ acronym set
const ai0 = h.indexOf('const ACRONYMS = ['), ai1 = h.indexOf('];\n', ai0);
const ACR = JSON.parse(h.slice(ai0 + 17, ai1 + 1)), aiSet = ACR.filter(x => x.sets.includes('ai'));
check('SecAI+ acronym set has 40+ entries, each with meaning, description and scenario', aiSet.length >= 40 && aiSet.every(x => (x.exp.ai || x.exp.cysa || x.exp.sec) && x.desc && x.scen));
check('core SecAI+ acronyms present', ['LLM', 'RAG', 'MCP', 'ATLAS', 'TEE', 'HITL', 'XAI', 'GAN', 'OWASP', 'SBOM'].every(k => aiSet.some(x => x.acr === k)));
check('acronym list selectable and default for the SecAI+ track', /<option value="ai">CompTIA SecAI\+ CY0-001 \(\d+\)<\/option>/.test(h) && /activeTrack === 'secai' \? 'ai'/.test(h));
check('acronyms in the SecAI+ menu', /secai: \[\['Learn', \[('academy', )?'notes', 'flashcards', 'acronyms'\]/.test(h));
// SecAI+ PBQs
const pq0 = h.indexOf('/* SECAI_PBQ_START */'), pq1 = h.indexOf('/* SECAI_PBQ_END */');
const PBQ = h.slice(pq0, pq1).split('\n').filter(l => l.includes('/* SecAI+ */')).map(l => JSON.parse(l.replace('/* SecAI+ */', '').trim().replace(/,$/, '')));
check('at least 15 SecAI+ PBQs, all four domains', PBQ.length >= 15 && ['1', '2', '3', '4'].every(d => PBQ.some(p => p.obj[0] === d)));
check('PBQs carry cert, valid objective and explanation', PBQ.every(p => p.cert === 'secai' && valid.has(p.obj) && p.prompt && p.explanation));
check('config rows: every answer is one of its options', PBQ.filter(p => p.type === 'config').every(p => p.rows.every(r => r.cells.slice(1).every(c => c.opts.includes(c.ans)))));
check('evidence PBQs: selected lines exist', PBQ.filter(p => p.type === 'evidence').every(p => p.correct.length && p.correct.every(i => i >= 0 && i < p.exhibit.lines.length)));
check('match and order PBQs have 4+ items', PBQ.filter(p => p.type === 'match').every(p => p.pairs.length >= 4) && PBQ.filter(p => p.type === 'order').every(p => p.steps.length >= 4));
// SecAI+ fixed practice exams
const pf0 = h.indexOf('const PRACTICE_FORMS = '), pf1 = h.indexOf(';\n', pf0);
const FORMS = (eval('(' + h.slice(pf0 + 23, pf1) + ')').secai) || [];
const qidT = t => { let x = 5381; for(let k = 0; k < t.length; k++) x = ((x << 5) + x + t.charCodeAt(k)) >>> 0; return '#' + x.toString(36) + t.length.toString(36); };
const bankIds = new Set(bank.map(q => qidT(q.question))), pbqIds = new Set(PBQ.map(p => qidT(p.prompt)));
const allMc = FORMS.flatMap(f => Object.values(f.mc).flat());
check('5 SecAI+ practice exams of 56 MC + 4 PBQs', FORMS.length === 5 && FORMS.every(f => Object.values(f.mc).flat().length === 56 && f.pbq.length === 4));
check('practice exams follow the domain weights (10/22/13/11)', FORMS.every(f => f.mc.concepts.length === 10 && f.mc.securing.length === 22 && f.mc.assisted.length === 13 && f.mc.grc.length === 11));
check('practice exams share no questions', new Set(allMc).size === allMc.length);
check('every practice exam item exists in the bank', allMc.every(id => bankIds.has(id)) && FORMS.every(f => f.pbq.every(id => pbqIds.has(id))));
console.log(`secai-bank: ${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
