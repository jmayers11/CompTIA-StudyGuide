#!/usr/bin/env node
/* Psychometric QA audit: answer-length, wording and position cues across every question bank and interactive
   assessment in the app. Reusable: run whenever questions are added.

   Usage:  node tools/qa_audit.js [index.html] [--json out.json] [--md out.md] [--flags flags.json]

   What it measures (all heuristics are documented below; they flag items for human review, they do NOT prove an
   item is good or bad):
     - uniquely-longest / uniquely-shortest correct answer (characters), mean/median lengths, length percentile
     - "technical detail" density, multi-action answers, qualifier phrases, absolute words, stem keyword echo
     - authored answer position (A/B/C/D) and whether the renderer shuffles it at runtime
     - simulated test-taking strategies vs the random-guess baseline, with 95% confidence intervals
   Reserved practice-exam content is never printed: flags list only question IDs.
*/
const fs = require('fs');
const path = require('path');
const args = process.argv.slice(2);
const file = args.find(a => !a.startsWith('--') && /\.html?$/.test(a)) || path.join(__dirname, '..', 'index.html');
const opt = k => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : null; };
const html = fs.readFileSync(file, 'utf8');

function lit(name){
  const i = html.indexOf('const ' + name + ' = '); if(i < 0) return null;
  const L = html.slice(i).split('\n'); const first = L[0];
  if(/[\]}];\s*(\/\/.*)?$/.test(first)) return eval('(' + first.slice(first.indexOf('= ') + 2).replace(/;\s*(\/\/.*)?$/, '') + ')');
  let b = 1; while(b < L.length && !/^ {0,2}[\]}];\s*$/.test(L[b])) b++;
  return eval('(' + L.slice(0, b + 1).join('\n').slice(first.indexOf('= ') + 2).replace(/;\s*$/, '') + ')');
}
const qid = t => { t = String(t || ''); let h = 5381; for(let i = 0; i < t.length; i++){ h = ((h << 5) + h + t.charCodeAt(i)) >>> 0; } return '#' + h.toString(36) + t.length.toString(36); };

// ---------- heuristics ----------
const W = s => String(s).split(/\s+/).filter(Boolean).length;
const C = s => String(s).length;
const TECH = /\b([A-Z]{2,}[A-Za-z0-9]*|[a-z]+\.(exe|dll|ps1|sh|py|conf|log|json|yaml)|\d{2,}|T\d{4}(\.\d{3})?|[A-Za-z]+-[A-Za-z0-9]+|--?[a-z]{1,}|[a-z]+_[a-z]+|\/[a-z]+)/g;
const tech = s => (String(s).match(TECH) || []).length;
const QUAL = /(based on|according to|per (the )?(policy|plan|procedure)|after (obtaining|getting|confirming|verifying)|with (approval|authori[sz]ation)|while preserving|following (established|the documented)|documented|approved|in coordination with|if (possible|needed|supported)|business (requirements|owner|impact)|without (disrupting|losing|alerting)|then|before|until)/ig;
const quals = s => (String(s).match(QUAL) || []).length;
const ABS = /\b(always|never|completely|immediately|only|all|none|guaranteed|every|entirely|permanently)\b/ig;
const absN = s => (String(s).match(ABS) || []).length;
const VERBS = 'isolate block disable reset rotate patch revoke remove delete restore rebuild reimage capture collect preserve hash image notify escalate document verify confirm validate review monitor alert scan rescan update upgrade enable require restrict segment deploy apply configure tune investigate analy[sz]e search correlate enrich contact coordinate report record train replace migrate enforce add create run check compare quarantine purge snapshot sinkhole retain archive forward encrypt'.split(' ');
const VRE = new RegExp('\\b(' + VERBS.join('|') + ')\\w*\\b', 'ig');
const actions = s => (String(s).match(VRE) || []).length;
const STOP = new Set('the a an of to in on for and or with by from at as is are was were be this that which what who when how why most best first next least should would could does do did its it their his her your our has have had can will not no than then into over under about after before while during'.split(' '));
const words = s => String(s).toLowerCase().replace(/[^a-z0-9 ]/g, ' ').split(/\s+/).filter(w => w.length > 3 && !STOP.has(w));
const echo = (stem, o) => { const st = new Set(words(stem)); const w = words(o); return w.length ? w.filter(x => st.has(x)).length / w.length : 0; };

function median(a){ if(!a.length) return 0; const b = a.slice().sort((x, y) => x - y); const m = b.length >> 1; return b.length % 2 ? b[m] : (b[m - 1] + b[m]) / 2; }
function mean(a){ return a.length ? a.reduce((x, y) => x + y, 0) / a.length : 0; }
function ci95(p, n){ if(!n) return [0, 0]; const z = 1.96, d = 1 + z * z / n, c = (p + z * z / (2 * n)) / d, h = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d; return [Math.max(0, c - h), Math.min(1, c + h)]; }
function comb(n, k){ let r = 1; for(let i = 1; i <= k; i++) r = r * (n - k + i) / i; return r; }

/* strategy score for one item: expected exact-match credit when picking the top-k options by score (ties split evenly) */
function strategyCredit(item, scoreFn, pickMax){
  const n = item.options.length, k = item.correct.length;
  const s = item.options.map((o, i) => scoreFn(o, i, item) * (pickMax ? 1 : -1));
  if(k === 1){
    const best = Math.max(...s), top = s.map((v, i) => v === best ? i : -1).filter(i => i >= 0);
    return top.includes(item.correct[0]) ? 1 / top.length : 0;
  }
  // multi-response: rank, then expected credit = P(chosen set == correct set) under random tie-breaking (Monte Carlo)
  let hit = 0; const T = 200;
  for(let t = 0; t < T; t++){
    const idx = s.map((v, i) => [v + Math.random() * 1e-9, i]).sort((a, b) => b[0] - a[0]).slice(0, k).map(x => x[1]).sort();
    if(idx.join() === item.correct.slice().sort().join()) hit++;
  }
  return hit / T;
}
const STRATS = {
  longest_chars: [(o) => C(o), true],
  shortest_chars: [(o) => C(o), false],
  most_words: [(o) => W(o), true],
  most_technical: [(o) => tech(o) + C(o) / 1000, true],
  most_qualifiers: [(o) => quals(o) + C(o) / 1000, true],
  most_actions: [(o) => actions(o) + C(o) / 1000, true],
  stem_echo: [(o, i, it) => echo(it.question, o), true],
  authored_first: [(o, i) => -i, true],
  authored_second: [(o, i) => i === 1 ? 1 : 0, true]
};

function analyzeItems(items){
  const single = items.filter(q => q.correct.length === 1 && q.options.length >= 2);
  const r = { n: items.length, single: single.length, multi: items.length - single.length };
  let longest = 0, shortest = 0, longestW = 0; const cc = [], ic = [], cw = [], iw = [], pct = [];
  let techMore = 0, multiAct = 0, qualMore = 0, absWrong = 0, absRight = 0, echoMore = 0;
  const pos = {};
  single.forEach(q => {
    const c = q.correct[0], L = q.options.map(C), Lw = q.options.map(W);
    const others = L.filter((_, i) => i !== c), othersW = Lw.filter((_, i) => i !== c);
    if(L[c] > Math.max(...others)) longest++;
    if(L[c] < Math.min(...others)) shortest++;
    if(Lw[c] > Math.max(...othersW)) longestW++;
    cc.push(L[c]); others.forEach(x => ic.push(x)); cw.push(Lw[c]); othersW.forEach(x => iw.push(x));
    pct.push(L.filter(x => x < L[c]).length / (L.length - 1));
    const T = q.options.map(tech), A = q.options.map(actions), Q = q.options.map(quals), E = q.options.map(o => echo(q.question, o));
    if(T[c] >= 2 && T.every((t, i) => i === c || t <= T[c] - 2)) techMore++;
    if(A[c] >= 2 && A.every((a, i) => i === c || a <= 1)) multiAct++;
    if(Q[c] >= 1 && Q.every((x, i) => i === c || x === 0)) qualMore++;
    if(E[c] > 0.3 && E.every((x, i) => i === c || x < E[c] - 0.25)) echoMore++;
    const ab = q.options.map(absN); absRight += ab[c] ? 1 : 0; absWrong += ab.some((x, i) => i !== c && x) ? 1 : 0;
    const k = q.options.length + ':' + c; pos[k] = (pos[k] || 0) + 1;
  });
  const n = single.length || 1;
  Object.assign(r, {
    uniquely_longest: longest / n, uniquely_shortest: shortest / n, uniquely_longest_words: longestW / n,
    mean_correct_chars: mean(cc), mean_wrong_chars: mean(ic), median_correct_chars: median(cc), median_wrong_chars: median(ic),
    mean_correct_words: mean(cw), mean_wrong_words: mean(iw), mean_length_percentile: mean(pct),
    tech_detail_flag: techMore / n, multi_action_flag: multiAct / n, qualifier_flag: qualMore / n, stem_echo_flag: echoMore / n,
    abs_in_correct: absRight / n, abs_in_some_wrong: absWrong / n, authored_positions: pos
  });
  // strategies
  const strat = {};
  for(const [name, [fn, mx]] of Object.entries(STRATS)){
    const credits = items.map(q => strategyCredit(q, fn, mx)), acc = mean(credits);
    strat[name] = { acc, ci: ci95(acc, items.length) };
  }
  r.baseline = mean(items.map(q => 1 / comb(q.options.length, q.correct.length)));
  r.strategies = strat;
  return r;
}
function flagItem(q){
  const f = [];
  if(q.correct.length !== 1) return f;
  const c = q.correct[0], L = q.options.map(C), others = L.filter((_, i) => i !== c);
  if(L[c] > Math.max(...others) * 1.25 && L[c] - Math.max(...others) >= 12) f.push('much_longer');
  else if(L[c] > Math.max(...others)) f.push('uniquely_longest');
  if(L[c] < Math.min(...others) * 0.7) f.push('much_shorter');
  const T = q.options.map(tech); if(T[c] >= 2 && T.every((t, i) => i === c || t <= T[c] - 2)) f.push('tech_detail');
  const A = q.options.map(actions); if(A[c] >= 2 && A.every((a, i) => i === c || a <= 1)) f.push('multi_action');
  const Q = q.options.map(quals); if(Q[c] >= 1 && Q.every((x, i) => i === c || x === 0)) f.push('qualifier');
  const E = q.options.map(o => echo(q.question, o)); if(E[c] > 0.3 && E.every((x, i) => i === c || x < E[c] - 0.25)) f.push('stem_echo');
  const ab = q.options.map(absN); if(!ab[c] && ab.filter((x, i) => i !== c && x).length >= 2) f.push('absolutes_in_wrong');
  return f;
}

// ---------- load banks ----------
const BANKS = { network_plus: 'RAW_QUESTION_BANK', security_plus: 'RAW_SECPLUS_BANK', aplus_core1: 'RAW_APLUS_CORE1_BANK', aplus_core2: 'RAW_APLUS_CORE2_BANK',
  linux_fundamentals: 'RAW_LINUXFUND_BANK', cysa: 'RAW_CYSA_BANK', secai: 'RAW_SECAI_BANK', linux_plus: 'RAW_LINUXPLUS_BANK', cloud_plus: 'RAW_CLOUDPLUS_BANK', securityx: 'RAW_SECURITYX_BANK' };
const banks = {};
for(const [k, v] of Object.entries(BANKS)){ const b = lit(v); if(b) banks[k] = b.map(q => Object.assign({}, q)); }
// apply the CySA+ exhibit rewrites exactly as the app does at load time
const EX = lit('CYSA_EXHIBITS') || {};
if(banks.cysa) banks.cysa.forEach(q => { const id = q.oid || qid(q.question), x = EX[id]; if(!x) return; q.oid = id; q.question = x.q; if(x.o){ q.options = x.o.slice(); q.correct = x.c.slice(); } });
// apply the QA option fixes exactly as the app does at load time
const QF = args.includes('--nofix') ? {} : (lit('QA_OPTION_FIXES') || {});
for(const [cert, fx] of Object.entries(QF)) (banks[cert] || []).forEach(q => { const id = q.oid || qid(q.question), x = fx[id]; if(!x) return; q.oid = id; if(x.q) q.question = x.q; q.options = x.o.slice(); if(x.c) q.correct = x.c.slice(); if(x.why){ q.why = x.why; if(q.explanation) q.explanation = x.why; } if(x.trap) q.trap = x.trap; q.qaFixed = 1; q.qaSeries = x.s; q.keyfix = x.keyfix || ''; });
const idOf = q => q.oid || qid(q.question);
const PF = lit('PRACTICE_FORMS') || {};
const PBQ = lit('PBQ_BANK') || [];
const report = { file: path.basename(file), generated: new Date().toISOString(), certs: {}, exams: {}, groups: {}, pbq: {}, engines: {}, flags: {} };

for(const [cert, items] of Object.entries(banks)){
  const valid = items.filter(q => Array.isArray(q.options) && Array.isArray(q.correct) && q.correct.length);
  report.certs[cert] = analyzeItems(valid);
  // revision groups and difficulty levels
  const byRev = {}; valid.forEach(q => { const g = (q.rev || 'original') + (q.lvl ? '/lvl-' + q.lvl : ''); (byRev[g] = byRev[g] || []).push(q); });
  for(const [g, list] of Object.entries(byRev)) if(list.length >= 20) report.groups[cert + ' ' + g] = analyzeItems(list);
  const byId = {}; valid.forEach(q => { byId[idOf(q)] = q; });
  (PF[cert] || []).forEach(f => { const list = Object.values(f.mc).flat().map(id => byId[id]).filter(Boolean); report.exams[cert + ' #' + f.n + (f.format ? ' (' + f.format + ')' : '')] = analyzeItems(list); });
  valid.forEach(q => { const fl = flagItem(q); if(fl.length) report.flags[cert + ' ' + idOf(q)] = fl; });
}

// ---------- dump mode (editor aid; prints item text, so never paste its output into a report) ----------
if(opt('--dump')){
  const cert = opt('--dump'), exam = opt('--exam'), want = (opt('--flags') || 'much_longer,uniquely_longest').split(','), lim = +(opt('--limit') || 60);
  const items = banks[cert].filter(q => Array.isArray(q.options) && q.correct && q.correct.length);
  let ids = null, notIn = null; if(exam === 'none'){ notIn = new Set((PF[cert] || []).flatMap(f => Object.values(f.mc).flat())); } else if(exam){ const f = (PF[cert] || []).find(f => String(f.n) === exam); ids = new Set(Object.values(f.mc).flat()); }
  const skip = new Set((opt('--skip') || '').split(',').filter(Boolean));
  let out = [], n = 0;
  for(const q of items){ const id = idOf(q); if(ids && !ids.has(id)) continue; if(notIn && notIn.has(id)) continue; if(skip.has(id) || q.qaFixed) continue;
    const fl = flagItem(q); if(!fl.some(f => want.includes(f))) continue; if(n++ >= lim) break;
    out.push('### ' + id + ' [' + fl.join(',') + '] c=' + q.correct.join(',') + (q.trap ? ' trap=' + q.trap : '') + '\nQ: ' + q.question.replace(/\n/g, ' | ').slice(0, 420) + '\n' + q.options.map((o, i) => (q.correct.includes(i) ? '*' : ' ') + i + ' (' + C(o) + ') ' + o).join('\n')); }
  console.log(out.join('\n')); console.error(n + ' items'); process.exit(0);
}

if(opt('--keys')){ const cert = opt('--keys'), out = {}; banks[cert].forEach(q => { if(q.correct) out[idOf(q)] = { o: q.options, c: q.correct, fixed: !!q.qaFixed, q: q.question, why: q.why || q.explanation || '', kf: q.keyfix || '', series: q.qaSeries || '', trap: q.trap || '' }; });
  fs.writeFileSync(args[args.indexOf('--keys') + 2], JSON.stringify(out)); process.exit(0); }
if(opt('--ranks')){ // editor aid: key length rank (1 = shortest) for every QA-fixed single-answer item of a cert
  const cert = opt('--ranks'); const hist = {}, histAll = {}; const ex = opt('--exam');
  let ids = null; if(ex === 'none'){ const all = new Set((PF[cert] || []).flatMap(f => Object.values(f.mc).flat())); ids = new Set(banks[cert].map(idOf).filter(i => !all.has(i))); } else if(ex){ const f = (PF[cert] || []).find(f => String(f.n) === ex); ids = new Set(Object.values(f.mc).flat()); }
  banks[cert].filter(q => q.correct && q.correct.length === 1 && (!ids || ids.has(idOf(q)))).forEach(q => { const L = q.options.map(C), c = q.correct[0];
    const r = 1 + L.filter((l, i) => i !== c && l < L[c]).length; histAll[r] = (histAll[r] || 0) + 1; });
  console.error('all items rank histogram', JSON.stringify(histAll));
  banks[cert].filter(q => q.qaFixed && q.correct.length === 1 && (!ids || ids.has(idOf(q)))).forEach(q => { const L = q.options.map(C), c = q.correct[0];
    const r = 1 + L.filter((l, i) => i !== c && l < L[c]).length; const tie = L.filter((l, i) => i !== c && l === L[c]).length;
    hist[r] = (hist[r] || 0) + 1; console.log(idOf(q), 'rank', r + (tie ? '=' : '') + '/' + L.length, L.join(',')); });
  console.error(JSON.stringify(hist)); process.exit(0);
}

// ---------- distractor screen (automated leads only; every flagged item still needs contextual review) ----------
// THROW: options a candidate can dismiss without subject knowledge. CAUTION: the "professional, careful" register.
const THROW = /\b(ignore|do nothing|take no action|no action|close (it|the (alert|ticket|case|finding))|wait (for|until)|disable (all |the )?(logging|auditing|log|edr|antivirus|mfa|firewall)|turn off (logging|auditing|the (edr|firewall|mfa))|delete (the |all )?(logs?|evidence|alerts?|findings?)|clear (the )?(event )?logs?|skip|without (any )?(approval|authori[sz]ation|telling|testing|checking|review|reading)|no (longer )?(false positives|risk)|eliminat\w* (all|every)|guarantee|completely (safe|secure|protect)|100%|(shut ?down|disconnect|wipe|reimage|rebuild|block|disable|reset) (every|all|the entire|everything)|company-wide|whole (network|company|domain)|permanently|forever|indefinitely|pay the ransom|press release|public(ly)? post|post .* (public|website)|email every|share .* publicly|personal account|any public|anyone|let any|fire|discipline|hire more|buy a new|printing|print (out|each)|run it in production|production host)\b/i;
const CAUTION = /\b(verify|validat\w*|confirm\w*|coordinat\w*|correlat\w*|review\w*|approv\w*|document\w*|preserv\w*|scope|investigat\w*|evidence|baseline|test(ed|ing)?|risk-based|owner|legal|exception|compensating|prioriti[sz]\w*)\b/i;
function screenItem(q){
  const c = q.correct, wrong = q.options.map((o, i) => [o, i]).filter(([, i]) => !c.includes(i));
  const tw = wrong.filter(([o]) => THROW.test(o)).map(([, i]) => i);
  const kc = c.every(i => CAUTION.test(q.options[i])), wc = wrong.filter(([o]) => CAUTION.test(o)).length;
  const exhibit = String(q.question).split('\n').length >= 3;
  const flags = [];
  if(tw.length) flags.push('throwaway:' + tw.length);
  if(kc && wc === 0) flags.push('only-cautious-key');
  if(exhibit && (tw.length >= 2 || (kc && wc === 0))) flags.push('exhibit-maybe-decorative');
  return { flags, tw };
}
if(opt('--screen')){
  const cert = opt('--screen'), exs = (opt('--exams') || '').split(',').filter(Boolean), out = { exams: {}, items: {} };
  const byId = {}; banks[cert].forEach(q => { byId[idOf(q)] = q; });
  (PF[cert] || []).filter(f => !exs.length || exs.includes(String(f.n))).forEach(f => {
    const ids = Object.values(f.mc).flat(); const st = { n: 0, items_flagged: 0, throwaway_options: 0, only_cautious_key: 0, exhibit_decorative: 0, exhibits: 0 };
    ids.forEach(id => { const q = byId[id]; if(!q || !q.correct) return; st.n++; const r = screenItem(q);
      if(String(q.question).split('\n').length >= 3) st.exhibits++;
      if(r.flags.length){ st.items_flagged++; out.items[id] = { exam: f.n, flags: r.flags }; }
      st.throwaway_options += r.tw.length; if(r.flags.includes('only-cautious-key')) st.only_cautious_key++; if(r.flags.includes('exhibit-maybe-decorative')) st.exhibit_decorative++; });
    out.exams[f.n] = st; });
  if(opt('--out')) fs.writeFileSync(opt('--out'), JSON.stringify(out, null, 1));
  console.log('exam  items flagged throwaway-opts cautious-key decorative-exhibit exhibits');
  Object.entries(out.exams).forEach(([n, s]) => console.log(String(n).padEnd(5), String(s.n).padEnd(5), String(s.items_flagged).padEnd(7), String(s.throwaway_options).padEnd(14), String(s.only_cautious_key).padEnd(12), String(s.exhibit_decorative).padEnd(18), s.exhibits));
  process.exit(0);
}

// ---------- PBQ answer pools ----------
const pb = { config_rows: 0, config_first: 0, config_opts: 0, config_first_baseline: 0, zones_items: 0, zones_first: 0, zones_baseline: 0, evidence_items: 0, evidence_first_correct: 0, evidence_items_baseline: 0, by_type: {} };
PBQ.forEach(p => {
  pb.by_type[p.type] = (pb.by_type[p.type] || 0) + 1;
  if(p.type === 'config') p.rows.forEach(r => r.cells.forEach(c => { if(c.opts){ pb.config_rows++; pb.config_opts += c.opts.length; pb.config_first_baseline += 1 / c.opts.length; if(c.opts[0] === c.ans) pb.config_first++; } }));
  if(p.type === 'zones') p.items.forEach(it => { pb.zones_items++; pb.zones_baseline += 1 / p.zones.length; if(p.zones[0] === it.ans) pb.zones_first++; });
  if(p.type === 'evidence' && p.mode === 'items'){ pb.evidence_items++; pb.evidence_items_baseline += p.correct.length / p.items.length; if(p.correct.includes(0)) pb.evidence_first_correct++; }
});
report.pbq = pb;

// ---------- other interactive engines (authored correct position) ----------
function enginePos(name, list){ // list of {n, c} : number of options, correct index (first correct)
  const first = list.filter(x => x.c === 0).length, base = mean(list.map(x => 1 / x.n));
  report.engines[name] = { items: list.length, correct_first: list.length ? first / list.length : 0, baseline: base };
}
const ACC = lit('ACADEMY_COURSES') || {};
const acChecks = [], acAssess = [];
(function walk(b){
  if(Array.isArray(b)) return b.forEach(walk);
  if(!b || typeof b !== 'object') return;
  if(b.t === 'check' && b.opts){ acChecks.push({ n: b.opts.length, c: b.ans }); (b.variants || []).forEach(v => v.opts && acChecks.push({ n: v.opts.length, c: v.ans })); }
  if(b.t === 'assess' && b.items) b.items.forEach(it => acAssess.push({ n: it.opts.length, c: it.ans }));
  Object.values(b).forEach(walk);
})(ACC);
enginePos('academy_checks', acChecks); enginePos('academy_assessments', acAssess);
const labs = (lit('CLI_LABS') || []).concat(lit('CLI_LABS_EXTRA') || []);
const labChoice = []; labs.forEach(l => (l.steps || []).forEach(s => { if(s.answer && s.answer.type === 'choice') labChoice.push({ n: s.answer.options.length, c: s.answer.correct !== undefined ? s.answer.correct : s.answer.ans }); }));
enginePos('cli_lab_choice_steps', labChoice);
const recon = []; (lit('RECON_SCENARIOS') || []).forEach(s => (s.phases || []).forEach(p => p.interpret && recon.push({ n: p.interpret.options.length, c: p.interpret.options.findIndex(o => o.correct) })));
enginePos('recon_interpret', recon);
const jobs = []; (lit('JOB_SCENARIOS') || []).forEach(s => (s.phases || []).forEach(p => p.decision && jobs.push({ n: p.decision.options.length, c: p.decision.options.findIndex(o => o.correct) })));
enginePos('jobsim_decisions', jobs);

// ---------- output ----------
const pctf = x => (100 * x).toFixed(1) + '%';
function mdTable(title, obj){
  let s = `\n### ${title}\n\n| Set | Items | Uniq. longest | Uniq. shortest | Mean chars C/W | Longest-strategy | Shortest-strategy | Most-technical | Baseline |\n|---|---|---|---|---|---|---|---|---|\n`;
  for(const [k, r] of Object.entries(obj)) s += `| ${k} | ${r.n} | ${pctf(r.uniquely_longest)} | ${pctf(r.uniquely_shortest)} | ${r.mean_correct_chars.toFixed(0)}/${r.mean_wrong_chars.toFixed(0)} | ${pctf(r.strategies.longest_chars.acc)} | ${pctf(r.strategies.shortest_chars.acc)} | ${pctf(r.strategies.most_technical.acc)} | ${pctf(r.baseline)} |\n`;
  return s;
}
let md = `# QA audit (${report.file}, ${report.generated})\n`;
md += mdTable('By certification', report.certs);
md += mdTable('Practice exams', report.exams);
md += mdTable('Revision groups / levels (20+ items)', report.groups);
md += `\n### PBQ answer pools (authored order)\n\nConfig dropdowns: ${pb.config_rows}; correct listed first ${pctf(pb.config_first / (pb.config_rows || 1))} (baseline ${pctf(pb.config_first_baseline / (pb.config_rows || 1))}).\nZone selects: ${pb.zones_items}; correct is first zone ${pctf(pb.zones_first / (pb.zones_items || 1))} (baseline ${pctf(pb.zones_baseline / (pb.zones_items || 1))}).\nEvidence (item mode) PBQs: ${pb.evidence_items}; first item is a correct one ${pctf(pb.evidence_first_correct / (pb.evidence_items || 1))} (baseline ${pctf(pb.evidence_items_baseline / (pb.evidence_items || 1))}).\nTypes: ${JSON.stringify(pb.by_type)}\n`;
md += `\n### Other interactive engines (authored order)\n\n| Engine | Items | Correct authored first | Baseline |\n|---|---|---|---|\n` + Object.entries(report.engines).map(([k, r]) => `| ${k} | ${r.items} | ${pctf(r.correct_first)} | ${pctf(r.baseline)} |`).join('\n') + '\n';
md += `\nFlagged items: ${Object.keys(report.flags).length} (IDs only in the flags file).\n`;
if(opt('--json')) fs.writeFileSync(opt('--json'), JSON.stringify(report, null, 1));
if(opt('--md')) fs.writeFileSync(opt('--md'), md);
if(opt('--flags')) fs.writeFileSync(opt('--flags'), JSON.stringify(report.flags, null, 1));
if(!opt('--json') && !opt('--md')) process.stdout.write(md);
module.exports = { analyzeItems, flagItem };
