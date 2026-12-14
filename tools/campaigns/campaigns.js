  /* CAMPAIGNS_START: Security Operations Campaigns (inside SOC Operations). A campaign is a chain of missions
     defined in campaignRegistry() (built by tools/make_campaigns.py). Each mission has synthetic evidence,
     scored analyst decisions, required key evidence and a written finding. Evidence you mark and your notes
     carry forward into later missions and into the final report. Campaign results are stored in
     cybersec_campaigns_v1 and never feed exam readiness or the evidence log. XP is paid once per mission,
     once for finishing the campaign and once for a self-reviewed passing report, through progOnce.
     The page works offline, so answer keys are in the page source; they are only shown after you submit. */

  /* ---------- storage ---------- */
  function cmpData(){
    if(cmpData.d) return cmpData.d;
    let d = null; try{ d = JSON.parse(localStorage.getItem('cybersec_campaigns_v1') || 'null'); }catch(e){ d = null; }
    if(!d || typeof d !== 'object' || Array.isArray(d)) d = {};
    if(!d.c || typeof d.c !== 'object') d.c = {};
    if(!d.ui || typeof d.ui !== 'object') d.ui = {};
    d.v = 1;
    return (cmpData.d = d);
  }
  function cmpSave(){ try{ lsSet('cybersec_campaigns_v1', JSON.stringify(cmpData())); }catch(e){} }
  function cmpState(cid){
    const d = cmpData(), s = d.c[cid] || (d.c[cid] = {});
    if(!s.missions || typeof s.missions !== 'object') s.missions = {};
    if(!s.notes || typeof s.notes !== 'object') s.notes = {};
    if(typeof s.notebook !== 'string') s.notebook = '';
    if(!s.report || typeof s.report !== 'object') s.report = { fields: {}, self: {}, reviewed: false };
    if(!s.report.fields || typeof s.report.fields !== 'object') s.report.fields = {};
    if(!s.report.self || typeof s.report.self !== 'object') s.report.self = {};
    return s;
  }
  function cmpMState(cid, mid){
    const s = cmpState(cid), m = s.missions[mid] || (s.missions[mid] = {});
    if(!Array.isArray(m.attempts)) m.attempts = [];
    if(!m.draft || typeof m.draft !== 'object') m.draft = {};
    if(!m.draft.ans || typeof m.draft.ans !== 'object') m.draft.ans = {};
    if(!Array.isArray(m.draft.ev)) m.draft.ev = [];
    return m;
  }
  function cmpGet(cid){ return campaignRegistry().find(c => c.id === cid) || null; }
  function cmpMission(c, mid){ return c ? c.missions.find(m => m.id === mid) || null : null; }

  /* ---------- progression rules ---------- */
  function cmpPassed(cid, mid){ const m = (cmpState(cid).missions || {})[mid]; return !!(m && m.passed); }
  function cmpUnlocked(c, m){ return !m.prerequisite || cmpPassed(c.id, m.prerequisite); }
  function cmpAllPassed(c){ return c.missions.every(m => cmpPassed(c.id, m.id)); }
  function cmpNext(c){ return c.missions.find(m => cmpUnlocked(c, m) && !cmpPassed(c.id, m.id)) || null; }
  /* Grade an attempt: points for correct decisions, plus the required evidence must be among those marked. */
  function cmpGrade(m, ans, ev){
    let score = 0; const per = m.questions.map(q => { const r = cmpQScore(q, ans[q.id]); score += r.pts; return { id: q.id, ok: r.ok, pts: r.pts, picked: ans[q.id] || null }; });
    const sel = new Set(ev || []), missing = m.requiredEvidence.filter(e => !sel.has(e));
    return { score, per, missing, evOk: !missing.length, passed: score >= m.passScore && !missing.length };
  }
  /* single choice: all or nothing. Select-all: credit for each correct pick minus each wrong pick, never below zero. */
  function cmpCorrectIds(q){ return q.type === 'multi' ? (q.correctOptionIds || []) : [q.correctOptionId]; }
  function cmpQScore(q, a){
    if(q.type === 'multi'){ const C = new Set(q.correctOptionIds || []), P = Array.isArray(a) ? a : [];
      const hits = P.filter(x => C.has(x)).length, wrong = P.filter(x => !C.has(x)).length, frac = C.size ? Math.max(0, (hits - wrong) / C.size) : 0;
      return { pts: Math.round(q.points * frac), ok: frac === 1 }; }
    const ok = a === q.correctOptionId; return { pts: ok ? q.points : 0, ok };
  }
  function cmpAnswered(q, a){ return q.type === 'multi' ? Array.isArray(a) && a.length > 0 : !!a; }
  function cmpXpKey(cid, part){ return 'cmp:' + cid + ':' + part; }
  function cmpXpEarned(c){
    let once = {}; try{ once = progLoad().once || {}; }catch(e){}
    const pr = c.progression || {};
    let xp = 0; c.missions.forEach(m => { if(once[cmpXpKey(c.id, m.id)]) xp += m.xp; });
    if(once[cmpXpKey(c.id, 'all')]) xp += pr.completionBonus || 0;
    if(once[cmpXpKey(c.id, 'report')]) xp += pr.reportBonus || 0;
    return xp;
  }
  function cmpMaxXp(c){ const pr = c.progression || {}; return c.missions.reduce((s, m) => s + m.xp, 0) + (pr.completionBonus || 0) + (pr.reportBonus || 0); }
  function cmpAward(key, xp, msg){ let got = 0; try{ got = progOnce(key, xp); }catch(e){} if(got){ try{ showToast(msg + ' +' + got + ' XP'); }catch(e){} } return got; }
  /* Submit an attempt (used by the UI and by tests). Returns the stored attempt. */
  function cmpSubmit(cid, mid){
    const c = cmpGet(cid), m = cmpMission(c, mid); if(!c || !m || !cmpUnlocked(c, m)) return null;
    const st = cmpMState(cid, mid), g = cmpGrade(m, st.draft.ans, st.draft.ev);
    const att = { ts: Date.now(), score: g.score, ans: Object.assign({}, st.draft.ans), ev: st.draft.ev.slice(), evOk: g.evOk, missing: g.missing, passed: g.passed, assisted: !!st.draft.assisted };
    st.attempts.push(att); if(st.attempts.length > 40) st.attempts = st.attempts.slice(-40);
    const s = cmpState(cid); if(!s.started) s.started = att.ts; s.last = att.ts;
    if(g.passed && !st.passed){ st.passed = true; st.passedTs = att.ts; }
    st.best = Math.max(st.best || 0, g.score);
    cmpSave();
    if(g.passed){
      cmpAward(cmpXpKey(cid, mid), m.xp, `${m.title} complete.`);
      if(cmpAllPassed(c)) cmpAward(cmpXpKey(cid, 'all'), (c.progression || {}).completionBonus || 0, `${c.title} complete.`);
      try{ if(typeof logActivity === 'function') logActivity(`🛡️ CAMPAIGN — ${c.title}: ${m.title} passed (${g.score}/100)`); }catch(e){}
    }
    return att;
  }
  /* Campaign performance, kept apart from certification readiness. */
  function cmpStats(c){
    const s = cmpState(c.id); let atts = 0, firstTry = 0, assisted = 0, sum = 0, nScored = 0, evHit = 0, evNeed = 0;
    c.missions.forEach(m => { const st = s.missions[m.id]; if(!st || !st.attempts || !st.attempts.length) return;
      atts += st.attempts.length; assisted += st.attempts.filter(a => a.assisted).length;
      if(st.attempts[0].passed) firstTry++;
      const best = st.attempts.reduce((b, a) => Math.max(b, a.score), 0); sum += best; nScored++;
      const last = st.attempts[st.attempts.length - 1]; evNeed += m.requiredEvidence.length; evHit += m.requiredEvidence.length - (last.missing || []).length; });
    return { passed: c.missions.filter(m => cmpPassed(c.id, m.id)).length, total: c.missions.length, attempts: atts, firstTry, assisted,
      avg: nScored ? Math.round(sum / nScored) : null, evidence: evNeed ? Math.round(100 * evHit / evNeed) : null, xp: cmpXpEarned(c), maxXp: cmpMaxXp(c) };
  }

  /* ---------- helpers ---------- */
  function cmpSeedShuffle(arr, seed){
    let h = 2166136261; for(let i = 0; i < seed.length; i++){ h ^= seed.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; }
    const a = arr.slice(); for(let i = a.length - 1; i > 0; i--){ h = Math.imul(h ^ (h >>> 15), 2246822519) >>> 0; const j = h % (i + 1); [a[i], a[j]] = [a[j], a[i]]; }
    return a;
  }
  function cmpEventHtml(t){
    return String(t || '').split(/\s+/).filter(Boolean).map(tok => { const i = tok.indexOf('=');
      return i > 0 ? `<span class="cmp-kv"><b>${escapeHtml(tok.slice(0, i).replace(/_/g, ' '))}</b>${escapeHtml(tok.slice(i + 1).replace(/_/g, ' '))}</span>` : `<span class="cmp-kv">${escapeHtml(tok.replace(/_/g, ' '))}</span>`; }).join('');
  }
  function cmpCaseEvidence(c, uptoIdx){
    /* evidence marked in earlier missions (latest attempt or draft), carried forward as the case file */
    const s = cmpState(c.id), out = [];
    c.missions.slice(0, uptoIdx).forEach(m => { const st = s.missions[m.id]; if(!st) return;
      const sel = new Set(st.passed && st.attempts.length ? (st.attempts.filter(a => a.passed).slice(-1)[0] || {}).ev || [] : (st.draft && st.draft.ev) || []);
      m.evidence.forEach(e => { if(sel.has(e.id)) out.push(Object.assign({ mission: m.id }, e)); }); });
    return out;
  }
  function cmpIcon(n){ try{ return progIcon(n); }catch(e){ return ''; } }
  function cmpUi(){ const d = cmpData(); return d.ui; }
  function cmpArea(){ return document.getElementById('campaign-area'); }

  /* ---------- views ---------- */
  function cmpShowView(v){
    const ui = cmpUi(); ui.view = v === 'campaigns' ? 'campaigns' : 'shifts'; cmpSave();
    const a = cmpArea(), s = document.getElementById('soc-area');
    if(a) a.hidden = ui.view !== 'campaigns'; if(s) s.hidden = ui.view === 'campaigns';
    document.querySelectorAll('.cmp-switch button').forEach(b => { const on = b.getAttribute('data-v') === ui.view; b.classList.toggle('on', on); b.setAttribute('aria-selected', on ? 'true' : 'false'); });
    if(ui.view === 'campaigns') cmpRender();
  }
  function cmpInit(){
    const sw = document.querySelector('.cmp-switch'); if(!sw || cmpInit.done) return; cmpInit.done = true;
    sw.querySelectorAll('button').forEach(b => b.addEventListener('click', () => cmpShowView(b.getAttribute('data-v'))));
    cmpShowView(cmpUi().view || 'shifts');
  }
  function cmpOpen(cid, mid, mode){
    const ui = cmpUi(); ui.cid = cid; ui.mid = mid || null; ui.mode = mode || (mid ? 'mission' : 'landing'); cmpSave();
    try{ if(typeof currentView === 'undefined' || currentView !== 'soc') switchTab('soc'); }catch(e){}
    cmpShowView('campaigns');
    try{ const m = document.getElementById('main'); if(m) m.scrollTop = 0; }catch(e){}
  }
  function cmpRender(){
    const a = cmpArea(); if(!a) return;
    const ui = cmpUi(), list = campaignRegistry();
    if(!list.length){ a.innerHTML = '<div class="qz-pool-info">No campaigns are installed.</div>'; return; }
    const c = cmpGet(ui.cid) || (list.length === 1 ? list[0] : null);
    if(!c){ a.innerHTML = cmpListHtml(list); cmpWire(a); return; }
    const m = cmpMission(c, ui.mid);
    if(ui.mode === 'report') a.innerHTML = cmpReportHtml(c);
    else if(m && cmpUnlocked(c, m)) a.innerHTML = cmpMissionHtml(c, m);
    else a.innerHTML = cmpLandingHtml(c, list.length > 1);
    cmpWire(a);
  }
  function cmpListHtml(list){
    return `<div class="cmp-list">${list.map((c, i) => { const st = cmpStats(c);
      return `<button type="button" class="cmp-list-card" data-open="${escapeHtml(c.id)}"><span class="cmp-list-img" style="background-image:url('${escapeHtml(c.banner)}')"></span><span class="cmp-list-txt"><span class="cmp-eyebrow">Campaign ${String(i + 1).padStart(3, '0')}</span><b>${escapeHtml(c.title)}</b><span>${st.passed}/${st.total} missions · ${st.xp.toLocaleString()} / ${st.maxXp.toLocaleString()} XP</span></span></button>`; }).join('')}</div>`;
  }
  function cmpLandingHtml(c, multi){
    const st = cmpStats(c), nx = cmpNext(c), all = cmpAllPassed(c), pr = c.progression || {}, idx = campaignRegistry().indexOf(c) + 1;
    const cta = nx ? { label: st.attempts ? `Continue: ${nx.title}` : `Start mission 1: ${nx.title}`, attr: `data-mission="${nx.id}"` } : { label: 'Write the final incident report', attr: 'data-report="1"' };
    const map = c.missions.map((m, i) => { const done = cmpPassed(c.id, m.id), open = cmpUnlocked(c, m), cur = !done && open;
      const ico = done ? 'circle-check' : cur ? 'play' : 'lock';
      return `<li><button type="button" class="cmp-node ${done ? 'done' : cur ? 'cur' : 'locked'}" ${open ? `data-mission="${m.id}"` : 'disabled aria-disabled="true"'} aria-label="Mission ${i + 1}: ${escapeHtml(m.title)}, ${done ? 'complete' : open ? 'available' : 'locked'}">
        <span class="cmp-node-ic">${cmpIcon(ico)}</span><span class="cmp-node-img" style="background-image:url('${escapeHtml(m.art)}')"></span>
        <span class="cmp-node-txt"><b>${escapeHtml(m.title)}</b><span>${escapeHtml(m.sub || m.difficulty)}</span></span><span class="cmp-node-tag">${String(i + 1).padStart(2, '0')}</span></button></li>`; }).join('');
    const reportDone = (() => { try{ return !!progLoad().once[cmpXpKey(c.id, 'report')]; }catch(e){ return false; } })();
    return `${multi ? '<button type="button" class="btn cmp-back" data-list="1">All campaigns</button>' : ''}
      <section class="cmp-hero">${c.banner ? `<img class="cmp-hero-img" src="${escapeHtml(c.banner)}" alt="${escapeHtml(c.title)} campaign art" decoding="async">` : ''}<div class="cmp-hero-txt">
        <div class="cmp-eyebrow">Campaign ${String(idx).padStart(3, '0')}</div><h3 class="cmp-title">${escapeHtml(c.title)}</h3>
        <div class="cmp-sub">${escapeHtml(c.subtitle || '')}${c.organization ? ' · ' + escapeHtml(c.organization) : ''}</div>
        <button type="button" class="btn primary cmp-cta" ${cta.attr}>${cmpIcon('play')} ${escapeHtml(cta.label)}</button></div></section>
      <div class="cmp-stats">
        <div><b>${st.passed}/${st.total}</b><span>Missions complete</span></div>
        <div><b>${st.xp.toLocaleString()}</b><span>of ${st.maxXp.toLocaleString()} campaign XP</span></div>
        <div><b>${st.avg === null ? '—' : st.avg + '/100'}</b><span>Average best score</span></div>
        <div><b>${st.evidence === null ? '—' : st.evidence + '%'}</b><span>Key evidence found</span></div>
        <div><b>${st.firstTry}</b><span>Passed first try</span></div>
        <div><b>${st.assisted}</b><span>TALON-assisted attempts</span></div>
      </div>
      <p class="cmp-note">Campaign results are training scores for this simulation only. They do not count toward certification readiness.</p>
      <div class="cmp-grid">
        <section class="cmp-card"><h4>Mission progression</h4><ol class="cmp-map">${map}</ol>
          <button type="button" class="cmp-node ${all ? (reportDone ? 'done' : 'cur') : 'locked'}" ${all ? 'data-report="1"' : 'disabled aria-disabled="true"'}><span class="cmp-node-ic">${cmpIcon(all ? (reportDone ? 'circle-check' : 'file-text') : 'lock')}</span><span class="cmp-node-txt"><b>Final incident report</b><span>${all ? 'Write, self-review and export' : 'Unlocks after the last mission'}</span></span></button></section>
        <div class="cmp-side">
          <section class="cmp-card"><h4>The storyline</h4><p>${escapeHtml(c.storyline || '')}</p></section>
          <section class="cmp-card"><h4>Campaign overview</h4><ul class="cmp-facts"><li><b>Difficulty</b> ${escapeHtml(c.difficultyRange || '')}</li><li><b>Missions</b> ${c.missions.length}, one connected case</li><li><b>Focus</b> ${escapeHtml((c.focus || []).join(' · '))}</li></ul></section>
          <section class="cmp-card"><h4>Learning objectives</h4><ul class="cmp-checks">${(c.objectives || []).map(o => `<li>${cmpIcon('check')}${escapeHtml(o)}</li>`).join('')}</ul></section>
          <section class="cmp-card"><h4>Rewards</h4><ul class="cmp-facts">
            <li><b>XP</b> ${c.missions[0] ? c.missions[0].xp : 0} per mission, ${pr.completionBonus || 0} for finishing, ${pr.reportBonus || 0} for a reviewed passing report (up to ${cmpMaxXp(c).toLocaleString()})</li>
            <li><b>Badge</b> ${escapeHtml(pr.badge || '')}${all ? ' · earned' : ''}</li><li><b>Title</b> ${escapeHtml(pr.title || '')}${all ? ' · earned' : ''}</li>
            <li><b>Portfolio</b> an exportable incident report (simulated training, not work experience)</li></ul></section>
        </div>
      </div>`;
  }
  function cmpMissionHtml(c, m){
    const idx = c.missions.indexOf(m), st = cmpMState(c.id, m.id), s = cmpState(c.id), last = st.attempts[st.attempts.length - 1] || null;
    const showResult = cmpUi().result === m.id && last;
    const caseEv = cmpCaseEvidence(c, idx), prior = c.missions.slice(0, idx).filter(p => (s.notes[p.id] || '').trim());
    const sel = new Set(st.draft.ev), seed = m.id + ':' + Math.max(0, st.attempts.length - (showResult ? 1 : 0));
    const evRows = m.evidence.map(e => `<tr><td><label class="cmp-pick"><input type="checkbox" class="cmp-ev" value="${escapeHtml(e.id)}" ${sel.has(e.id) ? 'checked' : ''} ${showResult ? 'disabled' : ''}><span>${escapeHtml(e.id)}</span></label></td><td>${escapeHtml(e.time)}</td><td>${escapeHtml(e.source)}</td><td class="cmp-evt">${cmpEventHtml(e.event)}</td></tr>`).join('');
    const qs = m.questions.map((q, qi) => { const opts = cmpSeedShuffle(q.options, seed + ':' + q.id), pickd = st.draft.ans[q.id], multi = q.type === 'multi';
      const on = o => multi ? Array.isArray(pickd) && pickd.includes(o.id) : pickd === o.id;
      return `<fieldset class="cmp-q${multi ? ' multi' : ''}"><legend><span class="cmp-qn">Decision ${qi + 1}${multi ? ' · select all that apply' : ''}</span>${escapeHtml(q.prompt.replace(/\s*Select all that apply\.?$/i, ''))} <span class="cmp-pts">${q.points} pts</span></legend>
        ${opts.map(o => `<label class="cmp-opt"><input type="${multi ? 'checkbox' : 'radio'}" name="cmp-${escapeHtml(q.id)}" value="${escapeHtml(o.id)}" data-q="${escapeHtml(q.id)}" data-multi="${multi ? 1 : 0}" ${on(o) ? 'checked' : ''} ${showResult ? 'disabled' : ''}><span>${escapeHtml(o.text)}</span></label>`).join('')}</fieldset>`; }).join('');
    let res = '';
    if(showResult){
      const nx = cmpNext(c), g = last;
      res = `<section class="cmp-result ${g.passed ? 'ok' : 'no'}" aria-live="polite"><div class="cmp-res-head"><b>${g.passed ? 'Mission passed' : 'Not passed yet'}</b><span>${g.score}/100 · key evidence ${g.evOk ? 'found' : 'incomplete'}${g.assisted ? ' · TALON-assisted' : ''}</span></div>
        ${m.questions.map((q, qi) => { const r = cmpQScore(q, g.ans[q.id]), ok = r.ok, rightIds = cmpCorrectIds(q), txt = id => (q.options.find(o => o.id === id) || {}).text || '';
          const pickedIds = q.type === 'multi' ? (Array.isArray(g.ans[q.id]) ? g.ans[q.id] : []) : (g.ans[q.id] ? [g.ans[q.id]] : []);
          return `<div class="cmp-fb ${ok ? 'ok' : 'no'}">${cmpIcon(ok ? 'circle-check' : 'x')}<div><b>Decision ${qi + 1}: ${ok ? 'correct' : r.pts ? 'partly right' : 'not quite'} (${r.pts}/${q.points})</b>${!ok && pickedIds.length ? `<div>You chose: ${pickedIds.map(id => escapeHtml(txt(id))).join('; ')}</div>` : ''}<div>${rightIds.length > 1 ? 'Correct choices' : 'Best answer'}: ${rightIds.map(id => escapeHtml(txt(id))).join('; ')}</div><div class="cmp-why">${escapeHtml(q.feedback || '')}</div></div></div>`; }).join('')}
        <div class="cmp-fb ${g.evOk ? 'ok' : 'no'}">${cmpIcon(g.evOk ? 'circle-check' : 'x')}<div><b>Key evidence</b><div>${g.evOk ? 'You marked the evidence this finding depends on.' : 'Still needed: ' + escapeHtml((g.missing || []).join(', ')) + '. Mark the lines your finding relies on.'}</div></div></div>
        <div class="cmp-res-actions">${g.passed ? (nx ? `<button type="button" class="btn primary" data-mission="${nx.id}">Next mission: ${escapeHtml(nx.title)}</button>` : `<button type="button" class="btn primary" data-report="1">Write the final incident report</button>`) : ''}
          <button type="button" class="btn" data-retry="1">${g.passed ? 'Practice this mission again' : 'Try again'}</button><button type="button" class="btn" data-map="1">Campaign map</button></div></section>`;
    }
    return `<button type="button" class="btn cmp-back" data-map="1">${cmpIcon('compass')} Campaign map</button>
      <section class="cmp-mhead" style="background-image:url('${escapeHtml(m.art)}')"><div class="cmp-mhead-txt"><div class="cmp-eyebrow">${escapeHtml(c.title)} · Mission ${String(idx + 1).padStart(2, '0')} · ${escapeHtml(m.difficulty)}${st.passed ? ' · complete' : ''}</div><h3 class="cmp-title sm">${escapeHtml(m.title)}</h3><p>${escapeHtml(m.brief)}</p><div class="cmp-mmeta">${m.questions.length} decisions · ${m.evidence.length} evidence lines · ${m.requiredEvidence.length} key lines to find · pass at ${m.passScore}/100</div></div></section>
      ${idx > 0 ? `<details class="cmp-card cmp-case" ${caseEv.length || prior.length ? 'open' : ''}><summary>Case file so far (${caseEv.length} key evidence item${caseEv.length === 1 ? '' : 's'}, ${prior.length} finding${prior.length === 1 ? '' : 's'})</summary>
        ${caseEv.length ? `<table class="exposure-table cmp-evtable"><thead><tr><th>ID</th><th>Mission</th><th>UTC</th><th>Source</th><th>Event</th></tr></thead><tbody>${caseEv.map(e => `<tr><td>${escapeHtml(e.id)}</td><td>${escapeHtml(e.mission)}</td><td>${escapeHtml(e.time)}</td><td>${escapeHtml(e.source)}</td><td class="cmp-evt">${cmpEventHtml(e.event)}</td></tr>`).join('')}</tbody></table>` : '<p class="cmp-muted">No key evidence marked in earlier missions yet.</p>'}
        ${prior.map(p => `<div class="cmp-prior"><b>${escapeHtml(p.id)} ${escapeHtml(p.title)}</b><p>${escapeHtml(s.notes[p.id])}</p></div>`).join('')}</details>` : ''}
      <section class="cmp-card"><h4>${cmpIcon('search')} Evidence (synthetic)</h4><p class="cmp-muted">Mark the lines your finding depends on. All hosts, people, IPs (documentation ranges) and domains (.example) are fictional.</p>
        <div class="exposure-table-wrap"><table class="exposure-table cmp-evtable"><thead><tr><th>Key</th><th>UTC</th><th>Source</th><th>Event</th></tr></thead><tbody>${evRows}</tbody></table></div></section>
      <section class="cmp-card"><h4>${cmpIcon('target')} Analyst decisions</h4>${qs}
        <div class="cmp-talon"><button type="button" class="btn" data-hint="1" ${showResult ? 'disabled' : ''}>${cmpIcon('lightbulb')} Ask TALON for a hint</button><span class="cmp-muted">${st.draft.assisted ? 'Hint used: this attempt is marked as TALON-assisted.' : 'A hint marks this attempt as TALON-assisted.'}</span></div>
        <div id="cmp-hint" class="cmp-hint" ${st.draft.assisted && !showResult ? '' : 'hidden'}><b>TALON:</b> ${escapeHtml(m.talonHint || 'Compare timestamps, entities and sources. Separate what you observed from what you conclude.')}</div>
        ${showResult ? '' : `<div class="cmp-submit"><button type="button" class="btn primary" data-submit="1">Submit decisions</button><span id="cmp-msg" class="cmp-muted" role="status"></span></div>`}</section>
      ${res}
      <section class="cmp-card"><h4>${cmpIcon('file-text')} Your finding for this mission</h4><p class="cmp-muted">${escapeHtml(m.deliverable)} It carries into later missions and your final report.</p>
        <textarea class="cmp-ta" id="cmp-note" rows="4" maxlength="4000" placeholder="Finding, evidence IDs, confidence, next action">${escapeHtml(s.notes[m.id] || '')}</textarea></section>
      <details class="cmp-card"><summary>Case notebook (whole campaign)</summary><textarea class="cmp-ta" id="cmp-notebook" rows="6" maxlength="20000" placeholder="Running notes, open questions, hypotheses">${escapeHtml(s.notebook || '')}</textarea></details>`;
  }
  function cmpReportSections(c){
    return String(c.reportTemplate || '').split('\n').filter(l => /^##\s+/.test(l)).map(l => l.replace(/^##\s+/, '').trim());
  }
  function cmpReportHtml(c){
    const s = cmpState(c.id), r = s.report, secs = cmpReportSections(c), all = cmpAllPassed(c), crit = c.reportCriteria || [];
    const total = crit.reduce((t, k) => t + (+r.self[k[0]] || 0), 0);
    let bonus = false; try{ bonus = !!progLoad().once[cmpXpKey(c.id, 'report')]; }catch(e){}
    if(!all) return `<button type="button" class="btn cmp-back" data-map="1">${cmpIcon('compass')} Campaign map</button><div class="qz-pool-info">The final report unlocks after the last mission is passed.</div>`;
    return `<button type="button" class="btn cmp-back" data-map="1">${cmpIcon('compass')} Campaign map</button>
      <section class="cmp-card"><h3 class="cmp-title sm">${escapeHtml(c.title)}: simulated incident report</h3>
        <p class="cmp-muted">Write in your own words. Helpers below copy in your marked evidence and your mission findings so you can edit them.</p>
        <div class="cmp-two"><label>Analyst<input type="text" class="cmp-rf" data-f="_analyst" value="${escapeHtml(r.fields._analyst || '')}" maxlength="80"></label><label>Date<input type="text" class="cmp-rf" data-f="_date" value="${escapeHtml(r.fields._date || new Date().toISOString().slice(0, 10))}" maxlength="40"></label></div>
        <div class="cmp-helpers"><button type="button" class="btn" data-fill="timeline">${cmpIcon('clock')} Insert evidence timeline</button><button type="button" class="btn" data-fill="findings">${cmpIcon('file-text')} Insert my mission findings</button><button type="button" class="btn" data-fill="register">${cmpIcon('layers')} Insert evidence register</button></div>
        ${secs.map(h => `<label class="cmp-rsec"><span>${escapeHtml(h)}</span><textarea class="cmp-ta cmp-rf" data-f="${escapeHtml(h)}" rows="4" maxlength="8000">${escapeHtml(r.fields[h] || '')}</textarea></label>`).join('')}</section>
      <section class="cmp-card"><h4>${cmpIcon('clipboard-check')} Self-assessment (not automated grading)</h4><p class="cmp-muted">Score your report honestly against each criterion. ${80}/100 with the review box ticked earns the report bonus once.</p>
        ${crit.map(k => `<div class="cmp-crit"><div><b>${escapeHtml(k[1])}</b><span>${escapeHtml(k[2])}</span></div><select class="cmp-self" data-k="${escapeHtml(k[0])}" aria-label="${escapeHtml(k[1])} score">${[0, 10, 20].map(v => `<option value="${v}" ${(+r.self[k[0]] || 0) === v ? 'selected' : ''}>${v} / 20${v === 0 ? ' · missing' : v === 10 ? ' · partly' : ' · fully'}</option>`).join('')}</select></div>`).join('')}
        <label class="cmp-pick cmp-rev"><input type="checkbox" id="cmp-reviewed" ${r.reviewed ? 'checked' : ''}><span>I reviewed my report against these criteria</span></label>
        <div class="cmp-submit"><b id="cmp-total">${total}/100</b><button type="button" class="btn primary" data-selfcheck="1">Record self-assessment</button><span id="cmp-rmsg" class="cmp-muted" role="status">${bonus ? 'Report bonus earned.' : ''}</span></div></section>
      <section class="cmp-card"><h4>${cmpIcon('database')} Export</h4><div class="cmp-helpers"><button type="button" class="btn primary" data-export="md">Download report (.md)</button><button type="button" class="btn" data-export="print">Print or save as PDF</button></div>
        <p class="cmp-muted">Simulated training only, not employment experience.</p></section>`;
  }
  function cmpReportMarkdown(c){
    const r = cmpState(c.id).report, secs = cmpReportSections(c);
    return `# ${c.title} — simulated incident report\nAnalyst: ${r.fields._analyst || '___'} | Date: ${r.fields._date || '___'}\n\n`
      + secs.map(h => `## ${h}\n${(r.fields[h] || '').trim() || '_Not written yet._'}\n`).join('\n')
      + `\nSimulated training only — not employment experience. Organization, hosts, accounts and indicators are fictional.\n`;
  }
  function cmpFill(c, kind){
    const s = cmpState(c.id), r = s.report, secs = cmpReportSections(c), pick = re => secs.find(h => re.test(h)) || secs[0];
    const ev = cmpCaseEvidence(c, c.missions.length).sort((a, b) => a.time.localeCompare(b.time));
    let key, text;
    if(kind === 'timeline'){ key = pick(/timeline/i); text = ev.map(e => `- ${e.time} UTC — ${e.id} (${e.source}): ${e.event.replace(/_/g, ' ')}`).join('\n'); }
    else if(kind === 'register'){ key = pick(/evidence register/i); text = ev.map(e => `- ${e.id} · ${e.mission} · ${e.source} · synthetic`).join('\n'); }
    else { key = pick(/executive summary/i); text = c.missions.filter(m => (s.notes[m.id] || '').trim()).map(m => `- ${m.title}: ${s.notes[m.id].trim()}`).join('\n'); }
    if(!text) return false;
    r.fields[key] = ((r.fields[key] || '').trim() ? r.fields[key].trim() + '\n' : '') + text; cmpSave(); return true;
  }
  function cmpSelfCheck(c){
    const r = cmpState(c.id).report, total = (c.reportCriteria || []).reduce((t, k) => t + (+r.self[k[0]] || 0), 0);
    const pass = r.reviewed && total >= 80; r.selfTotal = total; r.selfTs = Date.now(); cmpSave();
    const got = pass ? cmpAward(cmpXpKey(c.id, 'report'), (c.progression || {}).reportBonus || 0, 'Incident report reviewed.') : 0;
    return { total, pass, got };
  }
  function cmpDownload(name, text, type){
    try{ const blob = new Blob([text], { type }), url = URL.createObjectURL(blob), a = document.createElement('a'); a.href = url; a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 1000); }catch(e){ alert('Could not create the file on this device.'); }
  }
  function cmpPrint(c){
    let box = document.getElementById('cmp-print'); if(!box){ box = document.createElement('div'); box.id = 'cmp-print'; document.body.appendChild(box); }
    const md = cmpReportMarkdown(c);
    box.innerHTML = md.split('\n').map(l => l.startsWith('# ') ? `<h1>${escapeHtml(l.slice(2))}</h1>` : l.startsWith('## ') ? `<h2>${escapeHtml(l.slice(3))}</h2>` : l.startsWith('- ') ? `<p>• ${escapeHtml(l.slice(2))}</p>` : l.trim() ? `<p>${escapeHtml(l)}</p>` : '').join('');
    document.body.classList.add('cmp-printing');
    const done = () => { document.body.classList.remove('cmp-printing'); window.removeEventListener('afterprint', done); };
    window.addEventListener('afterprint', done); setTimeout(() => { try{ window.print(); }catch(e){} setTimeout(done, 1500); }, 50);
  }
  function cmpWire(a){
    const ui = cmpUi(), c = cmpGet(ui.cid) || (campaignRegistry().length === 1 ? campaignRegistry()[0] : null);
    a.querySelectorAll('[data-open]').forEach(b => b.addEventListener('click', () => cmpOpen(b.getAttribute('data-open'))));
    a.querySelectorAll('[data-list]').forEach(b => b.addEventListener('click', () => { ui.cid = null; ui.mid = null; cmpSave(); cmpRender(); }));
    if(!c) return;
    a.querySelectorAll('[data-mission]').forEach(b => b.addEventListener('click', () => { ui.result = null; cmpOpen(c.id, b.getAttribute('data-mission'), 'mission'); }));
    a.querySelectorAll('[data-map]').forEach(b => b.addEventListener('click', () => { ui.result = null; cmpOpen(c.id, null, 'landing'); }));
    a.querySelectorAll('[data-report]').forEach(b => b.addEventListener('click', () => cmpOpen(c.id, null, 'report')));
    const m = cmpMission(c, ui.mid);
    if(m && ui.mode === 'mission'){
      const st = cmpMState(c.id, m.id), s = cmpState(c.id);
      a.querySelectorAll('.cmp-ev').forEach(cb => cb.addEventListener('change', () => { const set = new Set(st.draft.ev); if(cb.checked) set.add(cb.value); else set.delete(cb.value); st.draft.ev = Array.from(set); cmpSave(); }));
      a.querySelectorAll('.cmp-opt input').forEach(r => r.addEventListener('change', () => { const qid = r.getAttribute('data-q');
        if(r.getAttribute('data-multi') === '1'){ const set = new Set(Array.isArray(st.draft.ans[qid]) ? st.draft.ans[qid] : []); if(r.checked) set.add(r.value); else set.delete(r.value); st.draft.ans[qid] = Array.from(set); }
        else st.draft.ans[qid] = r.value; cmpSave(); }));
      const hint = a.querySelector('[data-hint]'); if(hint) hint.addEventListener('click', () => cmpHint());
      const sub = a.querySelector('[data-submit]'); if(sub) sub.addEventListener('click', () => {
        const missing = m.questions.filter(q => !cmpAnswered(q, st.draft.ans[q.id])).length, msg = document.getElementById('cmp-msg');
        if(missing){ if(msg) msg.textContent = `Answer every decision first (${missing} left).`; return; }
        if(!st.draft.ev.length){ if(msg) msg.textContent = 'Mark at least one key evidence line first.'; return; }
        cmpSubmit(c.id, m.id); ui.result = m.id; cmpSave(); cmpRender(); });
      const retry = a.querySelector('[data-retry]'); if(retry) retry.addEventListener('click', () => { st.draft.ans = {}; st.draft.assisted = false; ui.result = null; cmpSave(); cmpRender(); });
      const note = document.getElementById('cmp-note'); if(note) note.addEventListener('input', () => { s.notes[m.id] = note.value; clearTimeout(cmpWire.t1); cmpWire.t1 = setTimeout(cmpSave, 400); });
    }
    const nb = document.getElementById('cmp-notebook'); if(nb) nb.addEventListener('input', () => { cmpState(c.id).notebook = nb.value; clearTimeout(cmpWire.t2); cmpWire.t2 = setTimeout(cmpSave, 400); });
    if(ui.mode === 'report'){
      const r = cmpState(c.id).report;
      a.querySelectorAll('.cmp-rf').forEach(f => f.addEventListener('input', () => { r.fields[f.getAttribute('data-f')] = f.value; clearTimeout(cmpWire.t3); cmpWire.t3 = setTimeout(cmpSave, 400); }));
      a.querySelectorAll('[data-fill]').forEach(b => b.addEventListener('click', () => { if(!cmpFill(c, b.getAttribute('data-fill'))){ try{ showToast('Nothing to insert yet.'); }catch(e){} } cmpRender(); }));
      const upd = () => { const t = (c.reportCriteria || []).reduce((x, k) => x + (+r.self[k[0]] || 0), 0), el = document.getElementById('cmp-total'); if(el) el.textContent = t + '/100'; };
      a.querySelectorAll('.cmp-self').forEach(sl => sl.addEventListener('change', () => { r.self[sl.getAttribute('data-k')] = +sl.value; cmpSave(); upd(); }));
      const rv = document.getElementById('cmp-reviewed'); if(rv) rv.addEventListener('change', () => { r.reviewed = rv.checked; cmpSave(); });
      const sc = a.querySelector('[data-selfcheck]'); if(sc) sc.addEventListener('click', () => { const out = cmpSelfCheck(c), msg = document.getElementById('cmp-rmsg');
        if(msg) msg.textContent = out.pass ? (out.got ? `Recorded: ${out.total}/100. Report bonus earned.` : `Recorded: ${out.total}/100. Report bonus already earned.`) : `Recorded: ${out.total}/100. ${r.reviewed ? 'The bonus needs 80 or more.' : 'Tick the review box to qualify for the bonus.'}`; });
      a.querySelectorAll('[data-export]').forEach(b => b.addEventListener('click', () => { if(b.getAttribute('data-export') === 'md') cmpDownload(`${c.id}-incident-report-${new Date().toISOString().slice(0, 10)}.md`, cmpReportMarkdown(c), 'text/markdown'); else cmpPrint(c); }));
    }
  }
  /* TALON hint for the open mission (training mode); marks the attempt as assisted. */
  function cmpHint(){
    const ui = cmpUi(), c = cmpGet(ui.cid), m = cmpMission(c, ui.mid); if(!c || !m || ui.result === m.id) return false;
    const st = cmpMState(c.id, m.id); st.draft.assisted = true; cmpSave();
    const h = document.getElementById('cmp-hint'); if(h) h.hidden = false;
    try{ botSay('Hint for ' + m.title + ': ' + (m.talonHint || ''), 9000); }catch(e){}
    return true;
  }
  /* Extra TALON actions: continue the campaign, or a hint for the mission on screen. */
  function campaignTalonActions(){
    const out = [];
    try{
      const ui = cmpUi(), c = cmpGet(ui.cid), m = cmpMission(c, ui.mid);
      if(typeof currentView !== 'undefined' && currentView === 'soc' && ui.view === 'campaigns' && m && ui.mode === 'mission' && ui.result !== m.id)
        out.push({ ico: 'lightbulb', label: `Hint for ${m.title} (marks the attempt as assisted)`, go: () => { cmpHint(); } });
      campaignRegistry().forEach(cc => { const s = cmpData().c[cc.id]; if(!s || !s.started) return; const nx = cmpNext(cc);
        if(nx) out.push({ ico: 'shield-check', label: `Continue ${cc.title}: ${nx.title}`, go: () => cmpOpen(cc.id, nx.id, 'mission') }); });
    }catch(e){}
    return out;
  }
  function campaignBadgeDefs(){
    return campaignRegistry().filter(c => c.progression && c.progression.badge).map(c => ({ ico: 'shield-check', title: c.progression.badge, group: 'mastery',
      desc: `Complete every mission of ${c.title}.`, check: () => { try{ return cmpAllPassed(c); }catch(e){ return false; } } }));
  }
  /* CAMPAIGNS_END */
