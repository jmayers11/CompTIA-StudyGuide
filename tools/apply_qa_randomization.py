"""QA audit fix: answer-order randomization for every interactive question type that rendered choices in authored order.
Idempotent; patches the build base (index_backup_2026-12-01_before-academy.html) and academy_src/engine.js.

What it changes
  * PBQ config dropdowns: each dropdown's options are Fisher-Yates shuffled when the PBQ is instantiated for an exam
    attempt (instantiatePBQ). The shuffled clone lives in examState, which is what the save/resume feature stores, so
    the order survives navigation, refresh and resume; a new attempt instantiates (and shuffles) again. Grading already
    compares by option value, never by position. Natural orders (numeric/time/priority scales) are left as authored.
    A pool that several rows share is shuffled once per PBQ so the rows stay easy to scan.
  * PBQ evidence (item mode): the selectable items are permuted and the answer key remapped to the new indices.
  * Placeholders read "Select an answer..." and have value "" (never a valid answer; nothing is preselected).
  * Quiz entry points that received unshuffled bank items (startQuizWith) now copy and shuffle; biased
    sort(() => Math.random() - 0.5) shuffles are replaced with the Fisher-Yates shuffle().
  * Daily challenge, job simulator, recon simulator, CLI-lab choice steps and terminal-PBQ choice steps render options
    through qaDisplayOrder(), a persisted per-item permutation; buttons keep the original option index as their id.
  * Academy checks and assessments (engine.js) render through the same helper; letters and per-option feedback follow
    the displayed order.
"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'index_backup_2026-12-01_before-academy.html')
ENG = os.path.join(ROOT, 'academy_src', 'engine.js')

HELPERS = r'''  /* QA_RANDOMIZE_START */
  /* Answer-order randomization (QA audit 2026-12-12). shuffle() above is an unbiased Fisher-Yates shuffle. */
  function qaHash(s){ s = String(s); let h = 2166136261; for(let i = 0; i < s.length; i++){ h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; }
  function qaRng(seed){ let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  function qaShuffleWith(arr, rnd){ const a = arr.slice(); for(let i = a.length - 1; i > 0; i--){ const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
  const QA_ORD = new Map();
  /* Persisted display order for an item's options: indices into the authored array. With seed, the order is
     reproducible for that seed (e.g. the day's challenge); without, it is random and kept for this session. */
  function qaDisplayOrder(key, n, seed){
    const k = key + '|' + n + (seed ? '|' + seed : '');
    if(!QA_ORD.has(k)){ const idx = Array.from({ length: n }, (_, i) => i); QA_ORD.set(k, seed ? qaShuffleWith(idx, qaRng(qaHash(k))) : shuffle(idx)); }
    return QA_ORD.get(k);
  }
  /* Options whose order carries meaning (numbers, durations, priority or severity scales) stay as authored. */
  function qaOrderValue(t){
    const s = String(t).toLowerCase(), m = s.match(/(\d+(?:\.\d+)?)\s*(-\s*\d+\s*)?(ms|s|sec|seconds?|min|minutes?|h|hrs?|hours?|d|days?|w|weeks?|months?|years?|ghz|mhz|%|kb|mb|gb|tb)?\b/);
    if(!m) return null;
    const v = parseFloat(m[1]), u = (m[3] || '').replace(/s$/, '');
    const mult = { ms: 1 / 3600000, s: 1 / 3600, sec: 1 / 3600, second: 1 / 3600, min: 1 / 60, minute: 1 / 60, h: 1, hr: 1, hour: 1, d: 24, day: 24, w: 168, week: 168, month: 720, year: 8760 }[u];
    return mult ? v * mult : v;
  }
  function qaNaturalKey(t){
    const s = String(t).trim().toLowerCase();
    let m = s.match(/^(\d{1,2}):(\d{2})(?::(\d{2}))?(?!\d)/); if(m) return (+m[1]) * 3600 + (+m[2]) * 60 + (+(m[3] || 0));
    m = s.match(/^(?:p|sev\s*|tier\s*|step\s*|level\s*)(\d+)\b/); if(m) return +m[1];
    return qaOrderValue(t);
  }
  /* Options that form a scale (times, numbers, durations, priority/severity words) are shown sorted into that natural
     order - the same order on every attempt and independent of which option is correct. Returns null otherwise. */
  function qaNaturalOrder(opts){
    if(!Array.isArray(opts) || opts.length < 2) return null;
    const scales = [['informational', 'low', 'medium', 'high', 'critical'], ['emergency', 'high', 'normal'], ['public', 'internal', 'confidential', 'restricted']];
    const lead = opts.map(o => String(o).toLowerCase().split(/[\s(:,-]/)[0]);
    const sc = scales.find(sc => lead.every(w => sc.includes(w)));
    if(sc) return opts.map((o, i) => [o, sc.indexOf(lead[i]), i]).sort((a, b) => a[1] - b[1] || a[2] - b[2]).map(x => x[0]);
    const vals = opts.map(qaNaturalKey);
    if(vals.filter(v => v !== null).length < Math.max(2, opts.length - 1)) return null;
    return opts.map((o, i) => [o, vals[i] === null ? Infinity : vals[i], i]).sort((a, b) => a[1] - b[1] || a[2] - b[2]).map(x => x[0]);
  }
  function qaIsNaturalOrder(opts){ return !Array.isArray(opts) || opts.length < 2 || qaNaturalOrder(opts) !== null; }
  function pbqShuffleConfigRows(rows, keep){
    const pools = new Map();
    return (rows || []).map(r => Object.assign({}, r, { cells: (r.cells || []).map(c => {
      if(!c || !Array.isArray(c.opts)) return c;
      if(keep || c.keepOrder) return Object.assign({}, c, { opts: c.opts.slice() });
      const nat = qaNaturalOrder(c.opts);
      if(nat) return Object.assign({}, c, { opts: nat });
      const key = c.opts.slice().sort().join('\u0001');
      if(!pools.has(key)) pools.set(key, shuffle(c.opts));
      return Object.assign({}, c, { opts: pools.get(key).slice() });
    }) }));
  }
  /* QA_RANDOMIZE_END */
'''

def rep(h, a, b, count=1, name=''):
    if b in h: return h
    assert h.count(a) == count, (name or a[:60], h.count(a))
    return h.replace(a, b)

h = open(BASE, encoding='utf-8').read()
if '/* QA_RANDOMIZE_START */' not in h:
    anchor = '  function instantiatePBQ(def){\n'; assert h.count(anchor) == 1
    h = h.replace(anchor, HELPERS + anchor)
h = rep(h, '      clone.rows = def.rows;\n', '      clone.rows = pbqShuffleConfigRows(def.rows, def.keepOrder);\n', name='config rows')
h = rep(h, "      clone.items = (def.items || []).slice();\n      clone.correct = def.correct.slice();\n",
        "      clone.items = (def.items || []).slice();\n      clone.correct = def.correct.slice();\n"
        "      if(clone.mode === 'items' && !def.keepOrder && clone.items.length > 1){ const perm = shuffle(clone.items.map((_, i) => i)); clone.items = perm.map(i => def.items[i]); clone.correct = def.correct.map(c => perm.indexOf(c)); }\n", name='evidence items')
h = rep(h, '<option value="">— choose —</option>', '<option value="">Select an answer…</option>', name='config placeholder')
h = rep(h, '— choose zone —', 'Select a zone…', name='zone placeholder')
h = rep(h, ".sort(() => Math.random() - 0.5)", "", count=2, name='biased sort') if ".sort(() => Math.random() - 0.5)" in h else h
h = h.replace("startQuizWith(missedQs.slice(), 'retry-missed')", "startQuizWith(shuffle(missedQs), 'retry-missed')") if "startQuizWith(missedQs.slice(), 'retry-missed')" in h else h.replace("startQuizWith(missedQs.slice()", "startQuizWith(shuffle(missedQs)")
h = h.replace("startQuizWith(xRetry.slice()", "startQuizWith(shuffle(xRetry)")
h = rep(h, "      .map(q => Array.isArray(q.answer) ? Object.assign({}, q, { answer: q.answer[0] }) : q);\n",
        "      .map(q => Object.assign({}, q, { answer: Array.isArray(q.answer) ? q.answer[0] : q.answer, options: shuffle(q.options) }));  // copy: never reorder the bank item itself\n", name='startQuizWith')
# daily challenge: stable order for the day
h = rep(h, "    const optsHtml = q.options.map(opt => {\n",
        "    const optsHtml = qaDisplayOrder('daily:' + dailyChallengeState.cert + ':' + dailyChallengeState.qIndex, q.options.length, dailyChallengeState.date || dailyChallengeState.day || new Date().toDateString()).map(i => q.options[i]).map(opt => {\n", name='daily')
# recon + job simulators
h = rep(h, "        phase.interpret.options.forEach((opt, oIdx) => {\n",
        "        qaDisplayOrder('recon:' + scenario.id + ':' + phase.id, phase.interpret.options.length).forEach(oIdx => { const opt = phase.interpret.options[oIdx];\n", name='recon')
h = rep(h, "        phase.decision.options.forEach((opt, i) => {\n",
        "        qaDisplayOrder('job:' + scenario.id + ':' + phase.id, phase.decision.options.length).forEach(i => { const opt = phase.decision.options[i];\n", name='jobsim')
# CLI lab choice steps (practice labs) and terminal PBQ choice steps (exam state keeps the order)
h = rep(h, "${step.answer.options.map((o, i) => `<button type=\"button\" class=\"exam-option-btn lab-choice\"",
        "${((labRun.ord = labRun.ord || {})[labRun.idx] = labRun.ord[labRun.idx] || shuffle(step.answer.options.map((_, k) => k))).map(i => [step.answer.options[i], i]).map(([o, i]) => `<button type=\"button\" class=\"exam-option-btn lab-choice\"", name='lab choice')
h = rep(h, "${step.answer.options.map((o, oi) => `<button type=\"button\" class=\"exam-option-btn pbq-term-choice\"",
        "${((st.ord = st.ord || {})[i] = st.ord[i] || shuffle(step.answer.options.map((_, k) => k))).map(k => [step.answer.options[k], k]).map(([o, oi]) => `<button type=\"button\" class=\"exam-option-btn pbq-term-choice\"", name='terminal choice')
open(BASE, 'w', encoding='utf-8').write(h)

# ---- academy engine ----
e = open(ENG, encoding='utf-8').read()
e = rep(e, "${v.opts.map((o, i) => { let cls", "${qaDisplayOrder('ac:' + key + ':' + (ac.checkVar[key] || 0), v.opts.length).map((i, pos) => { const o = v.opts[i]; let cls", name='ac check')
e = rep(e, "data-i=\"${i}\" ${st ? 'disabled' : ''}><span class=\"opt-letter\">${String.fromCharCode(65 + i)}</span>",
        "data-i=\"${i}\" ${st ? 'disabled' : ''}><span class=\"opt-letter\">${String.fromCharCode(65 + pos)}</span>", name='ac check letter')
e = rep(e, "${v.opts.map((o, i) => `<li><strong>${String.fromCharCode(65 + i)}.</strong> ${escapeHtml(v.why[i])}</li>`).join('')}",
        "${qaDisplayOrder('ac:' + key + ':' + (ac.checkVar[key] || 0), v.opts.length).map((i, pos) => `<li><strong>${String.fromCharCode(65 + pos)}.</strong> ${escapeHtml(v.why[i])}</li>`).join('')}", name='ac check why')
e = rep(e, "${it.opts.map((o, j) => { let cls", "${((st.ord = st.ord || {})[i] = st.ord[i] || shuffle(it.opts.map((_, k) => k))).map((j, pos) => { const o = it.opts[j]; let cls", name='ac assess')
e = rep(e, "data-q=\"${i}\" data-i=\"${j}\" ${st.done ? 'disabled' : ''}><span class=\"opt-letter\">${String.fromCharCode(65 + j)}</span>",
        "data-q=\"${i}\" data-i=\"${j}\" ${st.done ? 'disabled' : ''}><span class=\"opt-letter\">${String.fromCharCode(65 + pos)}</span>", name='ac assess letter')
open(ENG, 'w', encoding='utf-8').write(e)
print('randomization patch applied')
