/* CySA+ wrong answers that can be ruled out with no CySA+ knowledge.
   Covers every question that can appear in an exam (practice exams 1-20 and the exam pool; the
   supplemental quiz-only set is excluded). Checks:
   - no throwaway wrong answers (irrelevant details such as wallpaper, fonts or colours; joke roles such as
     an intern or competitors; obvious sabotage such as deleting the logs or posting on social media;
     impossible promises such as "guarantees no breaches")
   - the correct answer isn't given away by length
   Run:  node tests/distractor-quality.test.js [path/to/index.html] */
const fs = require('fs');
const html = fs.readFileSync(process.argv[2] || require('path').join(__dirname, '..', 'index.html'), 'utf8');
let pass = 0, fail = 0;
function check(name, ok, info){ if(ok){ pass++; console.log('  ok   ' + name); } else { fail++; console.log('FAIL ' + name + (info === undefined ? '' : ' ' + info)); } }
const qid = t => { t = String(t || ''); let h = 5381; for(let i = 0; i < t.length; i++){ h = ((h << 5) + h + t.charCodeAt(i)) >>> 0; } return '#' + h.toString(36) + t.length.toString(36); };
const i = html.indexOf('const RAW_CYSA_BANK = ['), j = html.indexOf('\n  ];', i);
const bank = html.slice(i, j).split('\n').map(l => l.trim()).filter(l => l.startsWith('{')).map(l => eval('(' + l.replace(/,\s*$/, '') + ')'));
const L = html.indexOf('const PRACTICE_FORMS = {'); const PF = eval('(' + html.slice(L, html.indexOf('\n', L)).replace(/^\s*const PRACTICE_FORMS = /, '').replace(/;\s*$/, '') + ')');
const S = html.indexOf('const EXPOSURE_SUPPLEMENTAL = '); const SUP = new Set(eval(html.slice(S, html.indexOf('\n', S)).replace(/^\s*const EXPOSURE_SUPPLEMENTAL = /, '').replace(/;\s*$/, '')));
const inForm = new Set(); PF.cysa.forEach(f => Object.values(f.mc).forEach(a => a.forEach(id => inForm.add(id))));
const exam = bank.filter(q => { const id = q.oid || qid(q.question); return inForm.has(id) || !SUP.has(id); });
check('found the exam-eligible CySA+ questions (' + exam.length + ')', exam.length > 1500);
const JUNK = /\b(wallpaper|fonts?|colou?rs?|colou?r scheme|alphabetical(?:ly)?|hallway|favou?rite|email signature|cleaning contractor|break room|refreshments|keyboard|monitor brightness|chassis|cooling fans|intern|competitors?|influencer|newsletter|landlord|social media|ad agency|screen saver)\b|guarantees? (?:no|zero|every)|eliminat\w+ (?:of )?(?:all|every)|no need for (?:any )?analysts|removes? the need for any|replaces? the need for any|delete (?:the |all )?(?:logs|evidence)\b|disabl\w+ (?:all )?logging|turn\w* off (?:all )?logging|pay the ransom first/i;
const junk = [];
exam.forEach(q => q.options.forEach((o, k) => { if(!q.correct.includes(k) && JUNK.test(o) && !q.correct.some(c => JUNK.test(q.options[c]))) junk.push(o + '  [' + q.question.slice(0, 50) + ']'); }));
check('no throwaway wrong answers in exam-eligible questions', junk.length === 0, junk.length + '\n    ' + junk.slice(0, 15).join('\n    '));
const W = s => (String(s).match(/\S+/g) || []).length;
let single = 0, longest = 0, ratios = [];
exam.filter(q => q.correct.length === 1).forEach(q => {
  const c = W(q.options[q.correct[0]]), oth = q.options.filter((o, k) => k !== q.correct[0]).map(W);
  single++; if(c > Math.max(...oth)) longest++; ratios.push(c / (oth.reduce((a, b) => a + b, 0) / oth.length));
});
const pct = 100 * longest / single, ratio = ratios.reduce((a, b) => a + b, 0) / ratios.length;
check(`correct answer uniquely longest in <= 15% of exam-eligible items (${pct.toFixed(1)}%)`, pct <= 15);
check(`correct/wrong length ratio within 0.85-1.15 (${ratio.toFixed(2)})`, ratio >= 0.85 && ratio <= 1.15);
let tiny = 0; exam.filter(q => q.correct.length === 1).forEach(q => { const c = W(q.options[q.correct[0]]); if(c >= 8 && q.options.some((o, k) => k !== q.correct[0] && W(o) <= 2)) tiny++; });
check(`few items pair a long correct answer with a 1-2 word wrong answer (${tiny})`, tiny <= 10);
// quiz-only (supplemental) questions
const supp = bank.filter(q => { const id = q.oid || qid(q.question); return !inForm.has(id) && SUP.has(id); });
const junkS = []; supp.forEach(q => q.options.forEach((o, k) => { if(!q.correct.includes(k) && JUNK.test(o) && !q.correct.some(c => JUNK.test(q.options[c]))) junkS.push(o + '  [' + q.question.slice(0, 50) + ']'); }));
check('no throwaway wrong answers in quiz-only questions', junkS.length === 0, junkS.length + '\n    ' + junkS.slice(0, 15).join('\n    '));
let sS = 0, lS = 0, l3 = 0, rS = [];
supp.filter(q => q.correct.length === 1).forEach(q => { const c = W(q.options[q.correct[0]]), oth = q.options.filter((o, k) => k !== q.correct[0]).map(W);
  sS++; if(c > Math.max(...oth)) lS++; if(c - Math.max(...oth) >= 3) l3++; rS.push(c / (oth.reduce((a, b) => a + b, 0) / oth.length)); });
const pS = 100 * lS / sS, p3 = 100 * l3 / sS, rq = rS.reduce((a, b) => a + b, 0) / rS.length;
check(`quiz-only: correct answer uniquely longest in <= 35% (${pS.toFixed(1)}%)`, pS <= 35);
check(`quiz-only: correct answer 3+ words longer than every wrong answer in <= 3% (${p3.toFixed(1)}%)`, p3 <= 3);
check(`quiz-only: correct/wrong length ratio within 0.85-1.20 (${rq.toFixed(2)})`, rq >= 0.85 && rq <= 1.2);
console.log(`distractor-quality: ${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
