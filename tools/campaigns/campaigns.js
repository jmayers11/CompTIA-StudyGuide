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

  /* ---------- immersion helpers ---------- */
  function cmpImm(c){ return (c && c.immersion) || {}; }
  function cmpScene(c, m){ return (m && (m.scene || m.art)) || cmpImm(c).hero || c.banner || ''; }
  function cmpMastered(cid, mid){ const st = (cmpState(cid).missions || {})[mid]; return !!(st && st.attempts && st.attempts.some(a => a.passed && a.score === 100 && !a.assisted)); }
  function cmpMState2(cid, mid){ const st = (cmpState(cid).missions || {})[mid]; return st || null; }
  function cmpBest(cid, mid){ const st = cmpMState2(cid, mid); return st && st.attempts && st.attempts.length ? st.attempts.reduce((b, a) => Math.max(b, a.score), 0) : null; }
  function cmpEstMin(m){ return 10 + 4 * m.questions.length + m.evidence.length; }
  function cmpCompetencies(c){
    return (c.competencies || []).map(([name, ids]) => { const ms = ids.map(id => cmpMission(c, id)).filter(Boolean);
      const val = ms.length ? Math.round(ms.reduce((s, m) => s + (cmpBest(c.id, m.id) || 0), 0) / ms.length) : 0;
      return { name, val, mastered: ms.every(m => cmpMastered(c.id, m.id)), started: ms.some(m => cmpBest(c.id, m.id) !== null) }; });
  }
  function cmpCat(source){
    const s = String(source || '').toLowerCase();
    if(/mail|user report/.test(s)) return 'Email';
    if(/identity|auth/.test(s)) return 'Authentication';
    if(/edr|antivirus/.test(s)) return 'Endpoint';
    if(/proxy|dlp|backup|file audit|data owner/.test(s)) return 'Network and data';
    if(/intel|osint|analyst/.test(s)) return 'Intelligence';
    return 'Case and response';
  }
  /* entities named in an event (hosts, accounts, addresses, domains, files) for correlation and indicators */
  function cmpEntities(ev){
    const out = []; String(ev || '').split(/\s+/).forEach(tok => { const i = tok.indexOf('='); if(i <= 0) return;
      const k = tok.slice(0, i), v = tok.slice(i + 1).replace(/^"|"$/g, '');
      if(/^(host|src|dst|user|account|employee|sender|reply_to|url|indicator|endpoints?|destination|session_src|copied_to|identity|file|path|runs|cmd)$/.test(k)) v.split(',').forEach(x => { x = x.replace(/^https?:\/\//, '').replace(/\/.*$/, ''); if(x && !/^(yes|no|unknown|pending)$/i.test(x)){ out.push(x); if(/@/.test(x)) out.push(x.split('@')[1]); } }); });
    return out;
  }
  function cmpIocType(v){
    if(/^\d{1,3}(\.\d{1,3}){3}(:\d+)?$/.test(v)) return 'IP address';
    if(/\.example$/i.test(v) || /@/.test(v)) return /@/.test(v) ? 'Email address' : 'Domain';
    if(/^[A-Z]+-\d+$/.test(v)) return 'Host';
    if(/\.(js|zip|html|pdf|exe)$/i.test(v) || /%APPDATA%/i.test(v)) return 'File';
    if(/^(finance|svc)-/i.test(v)) return 'Account';
    return 'Other';
  }
  /* every evidence line marked so far across the campaign (passed attempts and current drafts) */
  function cmpMarkedAll(c){
    const s = cmpState(c.id), out = [];
    c.missions.forEach((m, i) => { const st = s.missions[m.id]; if(!st) return;
      const sel = new Set(st.passed && st.attempts.length && !(cmpUi().mid === m.id) ? ((st.attempts.filter(a => a.passed).slice(-1)[0] || {}).ev || []) : ((st.draft && st.draft.ev) || []));
      m.evidence.forEach(e => { if(sel.has(e.id)) out.push(Object.assign({ mission: m.id, mi: i }, e)); }); });
    return out;
  }
  function cmpImg(src, alt, cls, eager){ return src ? `<img class="${cls || ''}" src="${escapeHtml(src)}" alt="${escapeHtml(alt || '')}" ${eager ? '' : 'loading="lazy"'} decoding="async">` : ''; }

  /* ---------- navigation ---------- */
  function cmpInit(){
    if(cmpInit.done) return; cmpInit.done = true;
    document.querySelectorAll('[data-go-campaigns]').forEach(b => b.addEventListener('click', () => { try{ switchTab('campaigns'); }catch(e){} }));
    document.addEventListener('keydown', e => { if(e.key === 'Escape'){ const ui = cmpUi(); if((ui.mode === 'brief' || ui.mode === 'debrief') && typeof currentView !== 'undefined' && currentView === 'campaigns'){ const c = cmpGet(ui.cid); if(c && ui.mode === 'brief') cmpGo(c.id, ui.mid, 'mission'); } } });
  }
  function cmpGo(cid, mid, mode){
    const ui = cmpUi(); ui.cid = cid; ui.mid = mid || null; ui.mode = mode || 'landing'; if(mode !== 'mission') ui.result = ui.result === mid ? ui.result : null; cmpSave();
    try{ if(typeof currentView === 'undefined' || currentView !== 'campaigns') switchTab('campaigns'); else cmpRender(); }catch(e){ cmpRender(); }
    try{ const mn = document.getElementById('main'); if(mn) mn.scrollTop = 0; window.scrollTo(0, 0); }catch(e){}
  }
  /* open a mission: cinematic briefing the first time (unless skipped), the workstation after that */
  function cmpOpen(cid, mid, mode){
    if(mode && mode !== 'mission') return cmpGo(cid, mid, mode);
    if(!mid) return cmpGo(cid, null, 'landing');
    const ui = cmpUi(), st = cmpMState2(cid, mid), fresh = !st || !st.attempts || !st.attempts.length;
    ui.result = null;
    return cmpGo(cid, mid, fresh && !ui.skipCine && !st?.briefed ? 'brief' : 'mission');
  }
  function cmpRender(){
    const a = cmpArea(); if(!a) return;
    const ui = cmpUi(), list = campaignRegistry();
    if(!list.length){ a.innerHTML = '<div class="qz-pool-info">No campaigns are installed.</div>'; return; }
    const c = cmpGet(ui.cid) || (list.length === 1 ? list[0] : null);
    let html;
    if(!c) html = cmpListHtml(list);
    else {
      const m = cmpMission(c, ui.mid), open = m && cmpUnlocked(c, m);
      if(ui.mode === 'report') html = cmpReportHtml(c);
      else if(ui.mode === 'exec' && cmpAllPassed(c)) html = cmpExecHtml(c);
      else if(open && ui.mode === 'brief') html = cmpBriefHtml(c, m);
      else if(open && ui.mode === 'debrief' && cmpPassed(c.id, m.id)) html = cmpDebriefHtml(c, m);
      else if(open && (ui.mode === 'mission' || ui.mode === 'brief' || ui.mode === 'debrief')){ ui.mode = 'mission'; const st = cmpMState(c.id, m.id); if(!st.openedTs){ st.openedTs = Date.now(); cmpSave(); } html = cmpMissionHtml(c, m); }
      else html = cmpLandingHtml(c, list.length > 1);
    }
    a.innerHTML = `<div class="cmp-stage">${html}</div>`;
    cmpWire(a);
  }
  function cmpListHtml(list){
    return `<header class="cmp-pagehead"><div class="cmp-eyebrow">Operations · Apply</div><h2 class="cmp-ph-title">Operations Campaigns</h2><p class="cmp-muted">Story-driven investigations. Training scores only; separate from certification readiness.</p></header>
      <div class="cmp-list">${list.map((c, i) => { const st = cmpStats(c);
      return `<button type="button" class="cmp-list-card" data-open="${escapeHtml(c.id)}"><span class="cmp-list-img" style="background-image:url('${escapeHtml(c.banner)}')"></span><span class="cmp-list-txt"><span class="cmp-eyebrow">Campaign ${String(i + 1).padStart(3, '0')}</span><b>${escapeHtml(c.title)}</b><span>${st.passed}/${st.total} missions · ${st.xp.toLocaleString()} / ${st.maxXp.toLocaleString()} XP</span></span></button>`; }).join('')}</div>`;
  }

  /* ---------- landing ---------- */
  function cmpLandingHtml(c, multi){
    const st = cmpStats(c), nx = cmpNext(c), all = cmpAllPassed(c), pr = c.progression || {}, idx = campaignRegistry().indexOf(c) + 1, imm = cmpImm(c);
    const pct = Math.round(100 * st.passed / st.total), started = st.attempts > 0 || !!cmpState(c.id).started;
    const mastered = c.missions.filter(m => cmpMastered(c.id, m.id)).length;
    let reportDone = false; try{ reportDone = !!progLoad().once[cmpXpKey(c.id, 'report')]; }catch(e){}
    const totalMin = c.missions.reduce((s, m) => s + cmpEstMin(m), 0) + 30;
    const cta = all ? `<button type="button" class="btn primary cmp-cta" data-exec="1">${cmpIcon('play')} Executive briefing</button><button type="button" class="btn cmp-cta" data-report="1">${cmpIcon('file-text')} Final incident report</button>`
      : `<button type="button" class="btn primary cmp-cta" data-mission="${nx.id}">${cmpIcon('play')} ${started ? 'Resume Operation' : 'Begin Operation'}</button><span class="cmp-cta-sub">${started ? 'Next: ' : 'Mission 1: '}${escapeHtml(nx.title)}</span>`;
    const node = (m, i) => { const done = cmpPassed(c.id, m.id), open = cmpUnlocked(c, m), mast = cmpMastered(c.id, m.id), best = cmpBest(c.id, m.id);
      const state = mast ? 'mastered' : done ? 'done' : open ? 'cur' : 'locked', label = mast ? 'Mastered' : done ? 'Completed' : open ? 'Available' : 'Locked';
      return `<li class="cmp-tl-item ${state}"><button type="button" class="cmp-node ${state}" ${open ? `data-mission="${m.id}"` : 'disabled aria-disabled="true"'} aria-label="Mission ${i + 1}: ${escapeHtml(m.title)}, ${label}">
        <span class="cmp-node-ic">${cmpIcon(mast ? 'star' : done ? 'circle-check' : open ? 'play' : 'lock')}</span>
        <span class="cmp-node-img">${cmpImg(cmpScene(c, m), '', 'cmp-thumb')}</span>
        <span class="cmp-node-txt"><b>${escapeHtml(m.title)}</b><span>${escapeHtml(m.sub || '')} · ${escapeHtml(m.difficulty)} · about ${cmpEstMin(m)} min</span></span>
        <span class="cmp-node-state"><span class="cmp-state-tag ${state}">${label}</span>${best !== null ? `<span class="cmp-best">best ${best}/100</span>` : ''}</span></button></li>`; };
    const adv = imm.adversary, revS = adv && cmpPassed(c.id, adv.symbolAfter), revI = adv && cmpPassed(c.id, adv.imageAfter);
    const comps = cmpCompetencies(c);
    return `${multi ? '<button type="button" class="btn cmp-back" data-list="1">All campaigns</button>' : ''}
      <section class="cmp-hero">${cmpImg(c.banner, c.title + ' campaign art', 'cmp-hero-img', true)}
        <div class="cmp-hero-txt"><div class="cmp-hero-l"><div class="cmp-eyebrow">Operations campaign ${String(idx).padStart(3, '0')}</div><h2 class="cmp-title">${escapeHtml(c.title)}</h2>
          <div class="cmp-sub">${escapeHtml(c.subtitle || '')}${c.organization ? ' · ' + escapeHtml(c.organization) : ''}</div>
          <div class="cmp-chips"><span>${cmpIcon('gauge')}${escapeHtml(c.difficultyRange || '')}</span><span>${cmpIcon('layers')}${c.missions.length} missions</span><span>${cmpIcon('clock')}${escapeHtml(c.estimatedTime || ('About ' + Math.round(totalMin / 60) + ' hours'))}</span><span>${cmpIcon('award')}${st.maxXp.toLocaleString()} XP available</span></div>
          <div class="cmp-cta-row">${cta}</div></div>
          <div class="cmp-ring" role="img" aria-label="${pct}% complete"><svg viewBox="0 0 80 80" width="92" height="92" aria-hidden="true"><circle cx="40" cy="40" r="34" class="cmp-ring-bg"/><circle cx="40" cy="40" r="34" class="cmp-ring-fg" stroke-dasharray="${(2 * Math.PI * 34).toFixed(1)}" stroke-dashoffset="${(2 * Math.PI * 34 * (1 - pct / 100)).toFixed(1)}" transform="rotate(-90 40 40)"/></svg><div><b>${pct}%</b><span>complete</span></div></div></div></section>
      <div class="cmp-stats">
        <div><b>${st.passed}/${st.total}</b><span>Missions complete</span></div>
        <div><b>${mastered}</b><span>Mastered (100, no hint)</span></div>
        <div><b>${st.xp.toLocaleString()}</b><span>of ${st.maxXp.toLocaleString()} campaign XP</span></div>
        <div><b>${st.avg === null ? '—' : st.avg + '/100'}</b><span>Average best score</span></div>
        <div><b>${st.evidence === null ? '—' : st.evidence + '%'}</b><span>Key evidence found</span></div>
        <div><b>${st.assisted}</b><span>TALON-assisted attempts</span></div>
      </div>
      <p class="cmp-note">Campaign results are training scores for this simulation only. They do not count toward certification readiness.</p>
      <div class="cmp-grid">
        <section class="cmp-card"><h4>${cmpIcon('target')} Mission timeline</h4><ol class="cmp-tl">${c.missions.map(node).join('')}
          <li class="cmp-tl-item ${all ? (reportDone ? 'done' : 'cur') : 'locked'}"><button type="button" class="cmp-node ${all ? (reportDone ? 'done' : 'cur') : 'locked'}" ${all ? 'data-report="1"' : 'disabled aria-disabled="true"'}><span class="cmp-node-ic">${cmpIcon(all ? (reportDone ? 'circle-check' : 'file-text') : 'lock')}</span><span class="cmp-node-img">${all ? cmpImg(imm.reportArt, '', 'cmp-thumb') : ''}</span><span class="cmp-node-txt"><b>Final incident report</b><span>${all ? 'Write, self-review and export' : 'Unlocks after the last mission'}</span></span><span class="cmp-node-state"><span class="cmp-state-tag ${all ? (reportDone ? 'done' : 'cur') : 'locked'}">${all ? (reportDone ? 'Completed' : 'Available') : 'Locked'}</span></span></button></li></ol></section>
        <div class="cmp-side">
          <section class="cmp-card"><h4>${cmpIcon('trending-up')} Analyst competencies</h4>${comps.length ? comps.map(k => `<div class="cmp-comp"><div class="cmp-comp-top"><span>${escapeHtml(k.name)}</span><b>${k.started ? k.val + '%' : '—'}${k.mastered ? ' · mastered' : ''}</b></div><div class="cmp-bar"><span style="width:${k.val}%"></span></div></div>`).join('') : '<p class="cmp-muted">No competencies defined.</p>'}<p class="cmp-muted">Best score in the missions that build each skill.</p></section>
          <section class="cmp-card cmp-ach"><h4>${cmpIcon('award')} Achievements</h4>${imm.badges ? cmpImg(imm.badges, '', 'cmp-ach-art') : ''}<ul class="cmp-facts">
            <li><b>Badge</b> ${escapeHtml(pr.badge || '')} · ${all ? 'earned' : 'locked'}</li><li><b>Title</b> ${escapeHtml(pr.title || '')} · ${all ? 'earned' : 'locked'}</li>
            <li><b>Mastery</b> ${mastered} of ${c.missions.length} missions</li><li><b>Report</b> ${reportDone ? 'reviewed, bonus earned' : 'not yet reviewed'}</li></ul></section>
          ${imm.organization ? `<section class="cmp-card cmp-org"><h4>${cmpIcon('briefcase')} Organization profile</h4>${cmpImg(imm.organization.image, imm.organization.name, 'cmp-org-img')}<div class="cmp-org-name">${escapeHtml(imm.organization.name)}</div><ul class="cmp-facts">${(imm.organization.facts || []).map(f => `<li><b>${escapeHtml(f[0])}</b> ${escapeHtml(f[1])}</li>`).join('')}</ul></section>` : ''}
          ${adv ? `<section class="cmp-card cmp-adv"><h4>${cmpIcon('scan-eye')} Adversary dossier</h4>${revI ? cmpImg(adv.image, 'Illustration of the fictional adversary', 'cmp-adv-img') : revS ? cmpImg(adv.symbol, 'Black feather symbol', 'cmp-adv-img') : `<div class="cmp-adv-locked">${cmpIcon('lock')}<span>No adversary identified yet</span></div>`}
            ${revI ? `<div class="cmp-org-name">${escapeHtml(adv.name)}</div><ul class="cmp-checks">${(adv.profile || []).map(p => `<li>${cmpIcon('check')}${escapeHtml(p)}</li>`).join('')}</ul>` : `<p class="cmp-muted">${revS ? 'Signals of a wider campaign. The dossier opens as the investigation develops.' : 'The dossier opens as your investigation uncovers more.'}</p>`}</section>` : ''}
          <section class="cmp-card"><h4>${cmpIcon('book-open')} The storyline</h4><p>${escapeHtml(c.storyline || '')}</p></section>
          <section class="cmp-card"><h4>${cmpIcon('check')} Learning objectives</h4><ul class="cmp-checks">${(c.objectives || []).map(o => `<li>${cmpIcon('check')}${escapeHtml(o)}</li>`).join('')}</ul></section>
          <section class="cmp-card"><h4>${cmpIcon('award')} Rewards</h4><ul class="cmp-facts"><li><b>XP</b> ${c.missions[0] ? c.missions[0].xp : 0} per mission, ${pr.completionBonus || 0} for finishing, ${pr.reportBonus || 0} for a reviewed passing report (up to ${cmpMaxXp(c).toLocaleString()})</li><li><b>Portfolio</b> an exportable incident report (simulated training, not work experience)</li></ul></section>
        </div>
      </div>`;
  }

  /* ---------- cinematic screens ---------- */
  function cmpBriefHtml(c, m){
    const idx = c.missions.indexOf(m), imm = cmpImm(c), loc = (imm.locations || {})[m.id] || c.organization, line = (imm.narrative || {})[m.id] || m.brief;
    return `<section class="cmp-cine" style="background-image:url('${escapeHtml(imm.hero || c.banner)}')" aria-labelledby="cmp-cine-t">
      <div class="cmp-cine-in">
        <div class="cmp-cine-meta cmp-anim a1"><span class="cmp-eyebrow">${escapeHtml(c.title)} · Mission ${String(idx + 1).padStart(2, '0')} of ${String(c.missions.length).padStart(2, '0')} · ${escapeHtml(m.difficulty)}</span><span class="cmp-loc">${cmpIcon('target')}${escapeHtml(loc || '')}</span></div>
        <h2 class="cmp-cine-title cmp-anim a2" id="cmp-cine-t">${escapeHtml(m.title)}</h2>
        <div class="cmp-cine-body cmp-anim a3">${cmpImg(cmpScene(c, m), 'Scene illustration (decorative)', 'cmp-cine-scene', true)}
          <div><p class="cmp-cine-brief">${escapeHtml(m.brief)}</p><div class="cmp-cine-meta2">${m.questions.length} decisions · ${m.evidence.length} evidence lines · about ${cmpEstMin(m)} minutes</div></div></div>
        <div class="cmp-talon-say cmp-anim a4">${cmpImg(imm.talon || 'images/bot-hawk-128.webp', '', 'cmp-talon-av', true)}<div><b>TALON</b><p>${escapeHtml(line)}</p></div></div>
        <div class="cmp-cine-actions cmp-anim a5"><button type="button" class="btn primary" data-begin="1" autofocus>${cmpIcon('play')} Begin investigation</button><button type="button" class="btn" data-begin="1">Skip briefing</button>
          <label class="cmp-pick"><input type="checkbox" id="cmp-skipcine" ${cmpUi().skipCine ? 'checked' : ''}><span>Skip briefings from now on</span></label><button type="button" class="btn cmp-ghost" data-map="1">Campaign map</button></div>
      </div></section>`;
  }
  function cmpAar(c, m, att){
    const st = cmpMState(c.id, m.id), wrong = m.questions.filter(q => !cmpQScore(q, att.ans[q.id]).ok);
    const mins = st.openedTs && att.ts > st.openedTs ? Math.max(1, Math.round((att.ts - st.openedTs) / 60000)) : null;
    return `<section class="cmp-aar"><h4>${cmpIcon('clipboard-check')} After-action report</h4>
      <div class="cmp-aar-grid"><div><span>Score</span><b>${att.score}/100</b></div><div><span>Key evidence</span><b>${att.evOk ? 'all found' : 'incomplete'}</b></div><div><span>Attempts</span><b>${st.attempts.length}</b></div><div><span>Time on mission</span><b>${mins ? mins + ' min' : '—'}</b></div><div><span>TALON hint</span><b>${att.assisted ? 'used' : 'not used'}</b></div></div>
      <div class="cmp-aar-cols"><div><h5>What went well</h5><ul>${m.questions.filter(q => cmpQScore(q, att.ans[q.id]).ok).map(q => `<li>${escapeHtml(q.prompt.replace(/\s*Select all that apply\.?$/i, ''))}</li>`).join('') || '<li>Keep going: every decision is a chance to practise.</li>'}${att.evOk ? '<li>You marked the evidence your finding depends on.</li>' : ''}</ul></div>
        <div><h5>To improve</h5><ul>${wrong.map(q => `<li><b>${escapeHtml(q.prompt.replace(/\s*Select all that apply\.?$/i, ''))}</b> ${escapeHtml(q.feedback || '')}</li>`).join('') || '<li>Nothing missed on the decisions.</li>'}${!att.evOk ? `<li>Key evidence still needed: ${escapeHtml((att.missing || []).join(', '))}.</li>` : ''}${att.assisted ? '<li>Try the next mission without a hint to work toward mastery.</li>' : ''}</ul></div></div></section>`;
  }
  function cmpDebriefHtml(c, m){
    const idx = c.missions.indexOf(m), imm = cmpImm(c), st = cmpMState(c.id, m.id), att = st.attempts.filter(a => a.passed).slice(-1)[0] || st.attempts[st.attempts.length - 1];
    const mast = cmpMastered(c.id, m.id), nx = cmpNext(c), last = idx === c.missions.length - 1;
    const ach = [`${m.xp} XP for completing this mission (paid once)`]; if(mast) ach.push('Mission mastered: 100/100 without a hint');
    if(cmpAllPassed(c)){ const pr = c.progression || {}; ach.push(`Campaign complete: badge "${pr.badge}" and title "${pr.title}"`, `${pr.completionBonus || 0} XP completion bonus (paid once)`); }
    return `<section class="cmp-cine done" style="background-image:url('${escapeHtml(cmpScene(c, m))}')" aria-labelledby="cmp-db-t"><div class="cmp-cine-in">
        <div class="cmp-cine-meta cmp-anim a1"><span class="cmp-eyebrow">Mission ${String(idx + 1).padStart(2, '0')} · ${escapeHtml(m.title)}</span><span class="cmp-loc">${cmpIcon('target')}${escapeHtml(((imm.locations || {})[m.id]) || '')}</span></div>
        <h2 class="cmp-cine-title cmp-anim a2" id="cmp-db-t">${mast ? 'Mission mastered' : 'Mission complete'}</h2>
        <div class="cmp-talon-say cmp-anim a3">${cmpImg(imm.talon || 'images/bot-hawk-128.webp', '', 'cmp-talon-av', true)}<div><b>TALON</b><p>${escapeHtml(((imm.debrief || {})[m.id]) || 'Good work. The case moves on.')}</p></div></div>
        <div class="cmp-ach-list cmp-anim a4">${ach.map(x => `<span>${cmpIcon('award')}${escapeHtml(x)}</span>`).join('')}</div>
      </div></section>
      ${cmpAar(c, m, att)}
      <div class="cmp-res-actions cmp-center">${last ? `<button type="button" class="btn primary" data-exec="1">${cmpIcon('play')} Enter the executive briefing</button>` : nx ? `<button type="button" class="btn primary" data-mission="${nx.id}">${cmpIcon('play')} Next mission: ${escapeHtml(nx.title)}</button>` : ''}
        <button type="button" class="btn" data-review="${m.id}">Review this mission</button><button type="button" class="btn" data-map="1">Campaign map</button></div>`;
  }
  function cmpExecHtml(c){
    const imm = cmpImm(c), st = cmpStats(c), comps = cmpCompetencies(c), mastered = c.missions.filter(m => cmpMastered(c.id, m.id)).length;
    return `<section class="cmp-cine exec" style="background-image:url('${escapeHtml(imm.executiveArt || imm.hero || c.banner)}')" aria-labelledby="cmp-ex-t"><div class="cmp-cine-in">
        <div class="cmp-cine-meta cmp-anim a1"><span class="cmp-eyebrow">${escapeHtml(c.title)} · Executive briefing</span><span class="cmp-loc">${cmpIcon('target')}${escapeHtml(((imm.locations || {})[c.missions[c.missions.length - 1].id]) || '')}</span></div>
        <h2 class="cmp-cine-title cmp-anim a2" id="cmp-ex-t">Operation debrief</h2>
        <div class="cmp-talon-say cmp-anim a3">${cmpImg(imm.talon || 'images/bot-hawk-128.webp', '', 'cmp-talon-av', true)}<div><b>TALON</b><p>All eight missions are closed. Your record of the operation is below. The last step is the written incident report.</p></div></div>
      </div></section>
      <div class="cmp-stats"><div><b>${st.passed}/${st.total}</b><span>Missions complete</span></div><div><b>${mastered}</b><span>Mastered</span></div><div><b>${st.avg === null ? '—' : st.avg + '/100'}</b><span>Average best score</span></div><div><b>${st.evidence === null ? '—' : st.evidence + '%'}</b><span>Key evidence found</span></div><div><b>${st.firstTry}</b><span>Passed first try</span></div><div><b>${st.xp.toLocaleString()}</b><span>Campaign XP</span></div></div>
      <section class="cmp-card"><h4>${cmpIcon('trending-up')} Competency record</h4>${comps.map(k => `<div class="cmp-comp"><div class="cmp-comp-top"><span>${escapeHtml(k.name)}</span><b>${k.val}%${k.mastered ? ' · mastered' : ''}</b></div><div class="cmp-bar"><span style="width:${k.val}%"></span></div></div>`).join('')}</section>
      <div class="cmp-res-actions cmp-center"><button type="button" class="btn primary" data-report="1">${cmpIcon('file-text')} Write the final incident report</button>${cmpAllPassed(c) ? '<button type="button" class="btn" data-share="campaign">Get your result card</button>' : ''}<button type="button" class="btn" data-map="1">Campaign map</button></div>`;
  }

  /* ---------- mission workstation ---------- */
  function cmpEvRows(m, sel, disabled){
    return m.evidence.map(e => `<tr data-cat="${escapeHtml(cmpCat(e.source))}"><td><label class="cmp-pick"><input type="checkbox" class="cmp-ev" value="${escapeHtml(e.id)}" ${sel.has(e.id) ? 'checked' : ''} ${disabled ? 'disabled' : ''} aria-label="Mark ${escapeHtml(e.id)} as key evidence"><span>${escapeHtml(e.id)}</span></label></td><td>${escapeHtml(e.time)}</td><td><span class="cmp-src">${escapeHtml(e.source)}</span></td><td class="cmp-evt">${cmpEventHtml(e.event)}</td></tr>`).join('');
  }
  function cmpCorrHtml(m, st){
    const rows = m.evidence.filter(e => st.draft.ev.includes(e.id)).sort((a, b) => a.time.localeCompare(b.time));
    if(!rows.length) return '<p class="cmp-muted">Mark evidence lines to line them up here by time and see which hosts, accounts and addresses they share.</p>';
    const count = {}; rows.forEach(e => new Set(cmpEntities(e.event)).forEach(x => { count[x] = (count[x] || 0) + 1; }));
    return `<ol class="cmp-corr">${rows.map(e => `<li><span class="cmp-corr-t">${escapeHtml(e.time)}</span><span class="cmp-corr-id">${escapeHtml(e.id)}</span><span class="cmp-src">${escapeHtml(e.source)}</span><span class="cmp-corr-ents">${Array.from(new Set(cmpEntities(e.event))).map(x => `<span class="cmp-ent${count[x] > 1 ? ' shared' : ''}">${escapeHtml(x)}</span>`).join('')}</span></li>`).join('')}</ol>
      ${Object.keys(count).some(k => count[k] > 1) ? '<p class="cmp-muted">Highlighted entities appear in more than one marked line.</p>' : ''}`;
  }
  function cmpObjHtml(c, m, st){
    const s = cmpState(c.id), answered = m.questions.filter(q => cmpAnswered(q, st.draft.ans[q.id])).length, note = !!(s.notes[m.id] || '').trim(), ev = st.draft.ev.length;
    const done = (ev ? 1 : 0) + answered + (note ? 1 : 0), total = m.questions.length + 2, pct = Math.round(100 * done / total);
    const item = (ok, t) => `<li class="${ok ? 'ok' : ''}">${cmpIcon(ok ? 'circle-check' : 'circle')}<span>${t}</span></li>`;
    return `<div class="cmp-prog"><div class="cmp-bar"><span style="width:${pct}%"></span></div><span>${pct}% of this mission's work</span></div>
      <ul class="cmp-objs">${item(ev > 0, `Mark the key evidence (${ev} marked, ${m.requiredEvidence.length} needed)`)}${item(answered === m.questions.length, `Make ${m.questions.length} analyst decisions (${answered} done)`)}${item(note, 'Record your finding')}</ul>`;
  }
  function cmpStatusHtml(c, m, st){
    const best = cmpBest(c.id, m.id), state = cmpMastered(c.id, m.id) ? 'Mastered' : st.passed ? 'Completed' : st.attempts.length ? 'In progress' : 'Not started';
    return `<ul class="cmp-facts"><li><b>Status</b> ${state}</li><li><b>Attempts</b> ${st.attempts.length}</li><li><b>Best</b> ${best === null ? '—' : best + '/100'} (pass at ${m.passScore})</li><li><b>Hint</b> ${st.draft.assisted ? 'used on this attempt' : 'not used'}</li></ul>`;
  }
  function cmpRightDyn(c){
    const all = cmpMarkedAll(c), iocs = {};
    all.forEach(e => cmpEntities(e.event).forEach(v => { const t = cmpIocType(v); if(t === 'Other') return; (iocs[t] = iocs[t] || new Set()).add(v); }));
    const tl = all.slice().sort((a, b) => a.mi - b.mi || a.time.localeCompare(b.time));
    return {
      collect: all.length ? `<ul class="cmp-coll">${all.map(e => `<li><b>${escapeHtml(e.id)}</b><span>${escapeHtml(e.mission)} · ${escapeHtml(e.source)}</span></li>`).join('')}</ul>` : '<p class="cmp-muted">Evidence you mark is collected here and carried into later missions.</p>',
      ioc: Object.keys(iocs).length ? Object.keys(iocs).map(t => `<div class="cmp-ioc"><span>${escapeHtml(t)}</span><div>${Array.from(iocs[t]).map(v => `<code>${escapeHtml(v)}</code>`).join('')}</div></div>`).join('') + '<p class="cmp-muted">Taken from the lines you marked; review before using them to hunt.</p>' : '<p class="cmp-muted">Indicators from the evidence you mark appear here.</p>',
      tl: tl.length ? `<ol class="cmp-tline">${tl.map(e => `<li><span>${escapeHtml(e.time)}</span><b>${escapeHtml(e.id)}</b><em>${escapeHtml(e.source)}</em></li>`).join('')}</ol>` : '<p class="cmp-muted">Your investigation timeline builds as you mark evidence.</p>'
    };
  }
  function cmpMissionHtml(c, m){
    const idx = c.missions.indexOf(m), st = cmpMState(c.id, m.id), s = cmpState(c.id), last = st.attempts[st.attempts.length - 1] || null, ui = cmpUi(), imm = cmpImm(c);
    const showResult = ui.result === m.id && last;
    const caseEv = cmpCaseEvidence(c, idx), prior = c.missions.slice(0, idx).filter(p => (s.notes[p.id] || '').trim());
    const sel = new Set(st.draft.ev), seed = m.id + ':' + Math.max(0, st.attempts.length - (showResult ? 1 : 0));
    const cats = Array.from(new Set(m.evidence.map(e => cmpCat(e.source))));
    const srcCount = {}; m.evidence.forEach(e => { srcCount[e.source] = (srcCount[e.source] || 0) + 1; });
    const qs = m.questions.map((q, qi) => { const opts = cmpSeedShuffle(q.options, seed + ':' + q.id), pickd = st.draft.ans[q.id], multi = q.type === 'multi';
      const on = o => multi ? Array.isArray(pickd) && pickd.includes(o.id) : pickd === o.id;
      return `<fieldset class="cmp-q${multi ? ' multi' : ''}"><legend><span class="cmp-qn">Decision ${qi + 1}${multi ? ' · select all that apply' : ''}</span>${escapeHtml(q.prompt.replace(/\s*Select all that apply\.?$/i, ''))} <span class="cmp-pts">${q.points} pts</span></legend>
        ${opts.map(o => `<label class="cmp-opt"><input type="${multi ? 'checkbox' : 'radio'}" name="cmp-${escapeHtml(q.id)}" value="${escapeHtml(o.id)}" data-q="${escapeHtml(q.id)}" data-multi="${multi ? 1 : 0}" ${on(o) ? 'checked' : ''} ${showResult ? 'disabled' : ''}><span>${escapeHtml(o.text)}</span></label>`).join('')}</fieldset>`; }).join('');
    let res = '';
    if(showResult){
      const g = last, nx = cmpNext(c);
      res = `<section class="cmp-result ${g.passed ? 'ok' : 'no'}" aria-live="polite" id="cmp-result"><div class="cmp-res-head"><b>${g.passed ? 'Assessment passed' : 'Assessment not passed yet'}</b><span>${g.score}/100 · key evidence ${g.evOk ? 'found' : 'incomplete'}${g.assisted ? ' · TALON-assisted' : ''}</span></div>
        ${m.questions.map((q, qi) => { const r = cmpQScore(q, g.ans[q.id]), ok = r.ok, rightIds = cmpCorrectIds(q), txt = id => (q.options.find(o => o.id === id) || {}).text || '';
          const pickedIds = q.type === 'multi' ? (Array.isArray(g.ans[q.id]) ? g.ans[q.id] : []) : (g.ans[q.id] ? [g.ans[q.id]] : []);
          return `<div class="cmp-fb ${ok ? 'ok' : 'no'}">${cmpIcon(ok ? 'circle-check' : 'x')}<div><b>Decision ${qi + 1}: ${ok ? 'correct' : r.pts ? 'partly right' : 'not quite'} (${r.pts}/${q.points})</b>${!ok && pickedIds.length ? `<div>You chose: ${pickedIds.map(id => escapeHtml(txt(id))).join('; ')}</div>` : ''}<div>${rightIds.length > 1 ? 'Correct choices' : 'Best answer'}: ${rightIds.map(id => escapeHtml(txt(id))).join('; ')}</div><div class="cmp-why">${escapeHtml(q.feedback || '')}</div></div></div>`; }).join('')}
        <div class="cmp-fb ${g.evOk ? 'ok' : 'no'}">${cmpIcon(g.evOk ? 'circle-check' : 'x')}<div><b>Key evidence</b><div>${g.evOk ? 'You marked the evidence this finding depends on.' : 'Still needed: ' + escapeHtml((g.missing || []).join(', ')) + '. Mark the lines your finding relies on.'}</div></div></div>
        <div class="cmp-res-actions">${g.passed ? `<button type="button" class="btn primary" data-debrief="${m.id}">Mission debrief</button>${nx ? `<button type="button" class="btn" data-mission="${nx.id}">Next mission: ${escapeHtml(nx.title)}</button>` : ''}` : ''}
          <button type="button" class="btn" data-retry="1">${g.passed ? 'Practice this mission again' : 'Try again'}</button></div></section>`;
    }
    const dyn = cmpRightDyn(c), loc = (imm.locations || {})[m.id] || '';
    const mt = ['brief', 'work', 'case'].includes(ui.mtab) ? ui.mtab : 'work';
    return `<div class="cmp-ws${ui.hideL ? ' hide-l' : ''}${ui.hideR ? ' hide-r' : ''}" data-mtab="${mt}">
      <div class="cmp-ws-top"><button type="button" class="btn cmp-ghost" data-map="1">${cmpIcon('compass')} Campaign map</button>
        <div class="cmp-ws-title"><span class="cmp-eyebrow">Mission ${String(idx + 1).padStart(2, '0')} · ${escapeHtml(m.difficulty)}</span><b>${escapeHtml(m.title)}</b></div>
        <div class="cmp-ws-tg"><button type="button" class="btn cmp-ghost cmp-tog" data-tog="l" aria-pressed="${ui.hideL ? 'false' : 'true'}" aria-controls="cmp-pl">${cmpIcon('panel-left-close')}<span>Briefing</span></button><button type="button" class="btn cmp-ghost cmp-tog" data-tog="r" aria-pressed="${ui.hideR ? 'false' : 'true'}" aria-controls="cmp-pr">${cmpIcon('book-open')}<span>Case file</span></button></div></div>
      <div class="cmp-mtabs" role="tablist" aria-label="Mission panels">${[['brief', 'Briefing'], ['work', 'Investigate'], ['case', 'Case file']].map(([k, l]) => `<button type="button" role="tab" data-mtab="${k}" aria-selected="${mt === k}" class="${mt === k ? 'on' : ''}">${l}</button>`).join('')}</div>
      <aside class="cmp-pl" id="cmp-pl" aria-label="Mission briefing">
        <div class="cmp-scene">${cmpImg(cmpScene(c, m), 'Scene illustration (decorative)', 'cmp-scene-img', true)}<span class="cmp-loc">${cmpIcon('target')}${escapeHtml(loc)}</span></div>
        <section class="cmp-pn"><h4>Mission briefing</h4><p>${escapeHtml(m.brief)}</p><div class="cmp-mmeta">${m.questions.length} decisions · ${m.evidence.length} evidence lines · ${m.requiredEvidence.length} key lines to find · pass at ${m.passScore}/100</div></section>
        <section class="cmp-pn"><h4>Objectives and progress</h4><div id="cmp-obj">${cmpObjHtml(c, m, st)}</div></section>
        <section class="cmp-pn"><h4>Investigation status</h4><div id="cmp-status">${cmpStatusHtml(c, m, st)}</div></section>
        <section class="cmp-pn"><h4>Campaign progress</h4><ol class="cmp-mini">${c.missions.map((x, i) => `<li class="${cmpPassed(c.id, x.id) ? 'done' : x.id === m.id ? 'cur' : ''}" title="${escapeHtml(x.title)}">${String(i + 1).padStart(2, '0')}</li>`).join('')}</ol></section>
      </aside>
      <section class="cmp-pc" aria-label="Investigation">
        ${idx > 0 && (caseEv.length || prior.length) ? `<details class="cmp-card cmp-case"><summary>Case file so far (${caseEv.length} key evidence item${caseEv.length === 1 ? '' : 's'}, ${prior.length} finding${prior.length === 1 ? '' : 's'})</summary>
          ${caseEv.length ? `<div class="exposure-table-wrap"><table class="exposure-table cmp-evtable"><thead><tr><th>ID</th><th>Mission</th><th>UTC</th><th>Source</th><th>Event</th></tr></thead><tbody>${caseEv.map(e => `<tr><td>${escapeHtml(e.id)}</td><td>${escapeHtml(e.mission)}</td><td>${escapeHtml(e.time)}</td><td>${escapeHtml(e.source)}</td><td class="cmp-evt">${cmpEventHtml(e.event)}</td></tr>`).join('')}</tbody></table></div>` : ''}
          ${prior.map(p => `<div class="cmp-prior"><b>${escapeHtml(p.id)} ${escapeHtml(p.title)}</b><p>${escapeHtml(s.notes[p.id])}</p></div>`).join('')}</details>` : ''}
        <section class="cmp-card"><h4>${cmpIcon('search')} Evidence viewer <span class="cmp-muted">synthetic data</span></h4>
          <div class="cmp-filt" role="group" aria-label="Filter evidence">${['All'].concat(cats).map(k => `<button type="button" data-filt="${escapeHtml(k)}" class="${k === 'All' ? 'on' : ''}" aria-pressed="${k === 'All'}">${escapeHtml(k)}</button>`).join('')}</div>
          <div class="exposure-table-wrap cmp-evwrap"><table class="exposure-table cmp-evtable"><thead><tr><th>Key</th><th>UTC</th><th>Source</th><th>Event</th></tr></thead><tbody>${cmpEvRows(m, sel, showResult)}</tbody></table></div>
          <p class="cmp-muted">Mark the lines your finding depends on. Hosts, people, IPs (documentation ranges) and domains (.example) are fictional.</p></section>
        <section class="cmp-card"><h4>${cmpIcon('network')} Evidence correlation</h4><div id="cmp-corr">${cmpCorrHtml(m, st)}</div></section>
        <section class="cmp-card"><h4>${cmpIcon('target')} Analyst decisions</h4>${qs}
          ${showResult ? '' : `<div class="cmp-submit"><button type="button" class="btn primary" data-submit="1">Submit assessment</button><span id="cmp-msg" class="cmp-muted" role="status"></span></div>`}</section>
        ${res}
      </section>
      <aside class="cmp-pr" id="cmp-pr" aria-label="Case file">
        <section class="cmp-pn cmp-talon-card"><div class="cmp-talon-say sm">${cmpImg(imm.talon || 'images/bot-hawk-128.webp', '', 'cmp-talon-av')}<div><b>TALON</b><p>${escapeHtml(((imm.narrative || {})[m.id]) || 'Work the evidence before you decide.')}</p></div></div>
          <p class="cmp-update">${cmpIcon('clock')}New evidence: ${m.evidence.length} lines from ${escapeHtml(Object.keys(srcCount).join(', '))}.</p>
          <button type="button" class="btn" data-hint="1" ${showResult ? 'disabled' : ''}>${cmpIcon('lightbulb')} Ask TALON for a hint</button>
          <div id="cmp-hint" class="cmp-hint" ${st.draft.assisted && !showResult ? '' : 'hidden'}><b>TALON:</b> ${escapeHtml(m.talonHint || '')}</div><p class="cmp-muted">A hint marks the attempt as TALON-assisted.</p></section>
        <section class="cmp-pn"><h4>Case notebook</h4><label class="cmp-lab" for="cmp-note">Finding for this mission</label><textarea class="cmp-ta" id="cmp-note" rows="5" maxlength="4000" placeholder="${escapeHtml(m.deliverable)}">${escapeHtml(s.notes[m.id] || '')}</textarea>
          <label class="cmp-lab" for="cmp-notebook">Running notes (whole campaign)</label><textarea class="cmp-ta" id="cmp-notebook" rows="4" maxlength="20000" placeholder="Open questions, hypotheses, things to check">${escapeHtml(s.notebook || '')}</textarea></section>
        <section class="cmp-pn"><h4>Collected evidence</h4><div id="cmp-collect">${dyn.collect}</div></section>
        <section class="cmp-pn"><h4>Indicators of compromise</h4><div id="cmp-ioc">${dyn.ioc}</div></section>
        <section class="cmp-pn"><h4>Investigation timeline</h4><div id="cmp-tl">${dyn.tl}</div></section>
      </aside>
    </div>`;
  }
  function cmpRefreshSide(c, m){
    const st = cmpMState(c.id, m.id), set = (id, h) => { const el = document.getElementById(id); if(el) el.innerHTML = h; };
    set('cmp-obj', cmpObjHtml(c, m, st)); set('cmp-status', cmpStatusHtml(c, m, st)); set('cmp-corr', cmpCorrHtml(m, st));
    const d = cmpRightDyn(c); set('cmp-collect', d.collect); set('cmp-ioc', d.ioc); set('cmp-tl', d.tl);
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
      <section class="cmp-card cmp-report-head">${cmpImg(cmpImm(c).reportArt, '', 'cmp-report-art')}<div><div class="cmp-eyebrow">Final step</div><h3 class="cmp-title sm">${escapeHtml(c.title)}: simulated incident report</h3>
        <p class="cmp-muted">Write in your own words. Helpers below copy in your marked evidence and your mission findings so you can edit them.</p></div></section><section class="cmp-card">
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
    const on = (sel, fn) => a.querySelectorAll(sel).forEach(b => b.addEventListener('click', () => fn(b)));
    on('[data-open]', b => cmpGo(b.getAttribute('data-open'), null, 'landing'));
    on('[data-list]', () => { ui.cid = null; ui.mid = null; cmpSave(); cmpRender(); });
    if(!c) return;
    on('[data-mission]', b => cmpOpen(c.id, b.getAttribute('data-mission')));
    on('[data-map]', () => { ui.result = null; cmpGo(c.id, null, 'landing'); });
    on('[data-report]', () => cmpGo(c.id, null, 'report'));
    on('[data-exec]', () => cmpGo(c.id, null, 'exec'));
    on('[data-debrief]', b => cmpGo(c.id, b.getAttribute('data-debrief'), 'debrief'));
    on('[data-review]', b => { ui.result = b.getAttribute('data-review'); cmpGo(c.id, ui.result, 'mission'); });
    const m = cmpMission(c, ui.mid);
    if(m && ui.mode === 'brief'){
      const sk = document.getElementById('cmp-skipcine'); if(sk) sk.addEventListener('change', () => { ui.skipCine = sk.checked; cmpSave(); });
      on('[data-begin]', () => { cmpMState(c.id, m.id).briefed = true; cmpGo(c.id, m.id, 'mission'); });
      const f = a.querySelector('[data-begin]'); if(f && f.focus) try{ f.focus({ preventScroll: true }); }catch(e){}
    }
    if(m && ui.mode === 'mission'){
      const st = cmpMState(c.id, m.id), s = cmpState(c.id), ws = a.querySelector('.cmp-ws');
      a.querySelectorAll('.cmp-ev').forEach(cb => cb.addEventListener('change', () => { const set = new Set(st.draft.ev); if(cb.checked) set.add(cb.value); else set.delete(cb.value); st.draft.ev = Array.from(set); cmpSave(); cmpRefreshSide(c, m); }));
      a.querySelectorAll('.cmp-opt input').forEach(r => r.addEventListener('change', () => { const qid = r.getAttribute('data-q');
        if(r.getAttribute('data-multi') === '1'){ const set = new Set(Array.isArray(st.draft.ans[qid]) ? st.draft.ans[qid] : []); if(r.checked) set.add(r.value); else set.delete(r.value); st.draft.ans[qid] = Array.from(set); }
        else st.draft.ans[qid] = r.value; cmpSave(); cmpRefreshSide(c, m); }));
      on('[data-hint]', () => { cmpHint(); cmpRefreshSide(c, m); });
      on('[data-submit]', () => {
        const missing = m.questions.filter(q => !cmpAnswered(q, st.draft.ans[q.id])).length, msg = document.getElementById('cmp-msg');
        if(missing){ if(msg) msg.textContent = `Answer every decision first (${missing} left).`; return; }
        if(!st.draft.ev.length){ if(msg) msg.textContent = 'Mark at least one key evidence line first.'; return; }
        const att = cmpSubmit(c.id, m.id); ui.result = m.id; cmpSave();
        if(att && att.passed) cmpGo(c.id, m.id, 'debrief');
        else { cmpRender(); const r = document.getElementById('cmp-result'); if(r && r.scrollIntoView) try{ r.scrollIntoView({ block: 'start' }); }catch(e){} }
      });
      on('[data-retry]', () => { st.draft.ans = {}; st.draft.assisted = false; ui.result = null; cmpSave(); cmpRender(); });
      const note = document.getElementById('cmp-note'); if(note) note.addEventListener('input', () => { s.notes[m.id] = note.value; clearTimeout(cmpWire.t1); cmpWire.t1 = setTimeout(() => { cmpSave(); const el = document.getElementById('cmp-obj'); if(el) el.innerHTML = cmpObjHtml(c, m, st); }, 400); });
      on('[data-filt]', b => { const k = b.getAttribute('data-filt');
        a.querySelectorAll('[data-filt]').forEach(x => { const sel = x === b; x.classList.toggle('on', sel); x.setAttribute('aria-pressed', sel ? 'true' : 'false'); });
        a.querySelectorAll('.cmp-evwrap tbody tr').forEach(tr => { tr.hidden = k !== 'All' && tr.getAttribute('data-cat') !== k; }); });
      on('[data-tog]', b => { const k = b.getAttribute('data-tog') === 'l' ? 'hideL' : 'hideR'; ui[k] = !ui[k]; cmpSave();
        if(ws){ ws.classList.toggle(k === 'hideL' ? 'hide-l' : 'hide-r', !!ui[k]); } b.setAttribute('aria-pressed', ui[k] ? 'false' : 'true'); });
      on('.cmp-mtabs [data-mtab]', b => { ui.mtab = b.getAttribute('data-mtab'); cmpSave(); if(ws) ws.setAttribute('data-mtab', ui.mtab);
        a.querySelectorAll('.cmp-mtabs [data-mtab]').forEach(x => { const sel = x === b; x.classList.toggle('on', sel); x.setAttribute('aria-selected', sel ? 'true' : 'false'); }); });
    }
    const nb = document.getElementById('cmp-notebook'); if(nb) nb.addEventListener('input', () => { cmpState(c.id).notebook = nb.value; clearTimeout(cmpWire.t2); cmpWire.t2 = setTimeout(cmpSave, 400); });
    if(ui.mode === 'report'){
      const r = cmpState(c.id).report;
      a.querySelectorAll('.cmp-rf').forEach(f => f.addEventListener('input', () => { r.fields[f.getAttribute('data-f')] = f.value; clearTimeout(cmpWire.t3); cmpWire.t3 = setTimeout(cmpSave, 400); }));
      on('[data-fill]', b => { if(!cmpFill(c, b.getAttribute('data-fill'))){ try{ showToast('Nothing to insert yet.'); }catch(e){} } cmpRender(); });
      const upd = () => { const t = (c.reportCriteria || []).reduce((x, k) => x + (+r.self[k[0]] || 0), 0), el = document.getElementById('cmp-total'); if(el) el.textContent = t + '/100'; };
      a.querySelectorAll('.cmp-self').forEach(sl => sl.addEventListener('change', () => { r.self[sl.getAttribute('data-k')] = +sl.value; cmpSave(); upd(); }));
      const rv = document.getElementById('cmp-reviewed'); if(rv) rv.addEventListener('change', () => { r.reviewed = rv.checked; cmpSave(); });
      on('[data-selfcheck]', () => { const out = cmpSelfCheck(c), msg = document.getElementById('cmp-rmsg');
        if(msg) msg.textContent = out.pass ? (out.got ? `Recorded: ${out.total}/100. Report bonus earned.` : `Recorded: ${out.total}/100. Report bonus already earned.`) : `Recorded: ${out.total}/100. ${r.reviewed ? 'The bonus needs 80 or more.' : 'Tick the review box to qualify for the bonus.'}`; });
      on('[data-export]', b => { if(b.getAttribute('data-export') === 'md') cmpDownload(`${c.id}-incident-report-${new Date().toISOString().slice(0, 10)}.md`, cmpReportMarkdown(c), 'text/markdown'); else cmpPrint(c); });
    }
  }
  /* TALON hint for the open mission (training mode); marks the attempt as assisted. */
  function cmpHint(){
    const ui = cmpUi(), c = cmpGet(ui.cid), m = cmpMission(c, ui.mid); if(!c || !m || ui.result === m.id || ui.mode !== 'mission') return false;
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
      if(typeof currentView !== 'undefined' && currentView === 'campaigns' && m && ui.mode === 'mission' && ui.result !== m.id)
        out.push({ ico: 'lightbulb', label: `Hint for ${m.title} (marks the attempt as assisted)`, go: () => { cmpHint(); } });
      campaignRegistry().forEach(cc => { const s = cmpData().c[cc.id]; if(!s || !s.started) return; const nx = cmpNext(cc);
        if(nx) out.push({ ico: 'shield-check', label: `Continue ${cc.title}: ${nx.title}`, go: () => cmpOpen(cc.id, nx.id) }); });
    }catch(e){}
    return out;
  }
  function campaignBadgeDefs(){
    return campaignRegistry().filter(c => c.progression && c.progression.badge).map(c => ({ ico: 'shield-check', title: c.progression.badge, group: 'mastery',
      desc: `Complete every mission of ${c.title}.`, check: () => { try{ return cmpAllPassed(c); }catch(e){ return false; } } }));
  }
  /* CAMPAIGNS_END */
