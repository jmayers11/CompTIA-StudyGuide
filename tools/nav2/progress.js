  /* PROG_START: progression (analyst ranks, mastery-based XP, achievement badges) and the Home
     command center. XP now comes mainly from demonstrated learning: first-attempt correct answers,
     fixing a question you missed before, and finishing real work once. Repeating easy activity is
     capped per day. XP earned before this change is kept as it was. Defined lazily like NAV2. */
  function progRanks(){
    return progRanks.R || (progRanks.R = [
      { tier: 1, min: 1,  name: 'Recruit',            color: '#8b97ae' },
      { tier: 2, min: 5,  name: 'Junior Analyst',     color: '#4f8ff7' },
      { tier: 3, min: 10, name: 'SOC Analyst',        color: '#22c55e' },
      { tier: 4, min: 20, name: 'Threat Hunter',      color: '#a78bfa' },
      { tier: 5, min: 30, name: 'Incident Commander', color: '#f59e0b' },
      { tier: 6, min: 40, name: 'Redtail Elite',      color: '#ef4444' }
    ]);
  }
  function progRank(level){
    const R = progRanks(); let r = R[0];
    R.forEach(x => { if(level >= x.min) r = x; });
    return Object.assign({ next: R[r.tier] || null }, r);
  }
  /* Shield rank insignia: dark shield, rank-colored border, wing chevron, white diamond, one pip per tier. */
  function rankBadgeSvg(tier, size, label){
    const r = progRanks()[Math.max(1, Math.min(6, tier | 0 || 1)) - 1], c = r.color, s = size || 40;
    let pips = ''; const n = r.tier, gap = 5.4, x0 = 24 - (n - 1) * gap / 2;
    for(let i = 0; i < n; i++) pips += `<circle cx="${(x0 + i * gap).toFixed(1)}" cy="13" r="1.7" fill="${c}"/>`;
    return `<svg class="rank-badge" viewBox="0 0 48 56" width="${s}" height="${Math.round(s * 56 / 48)}" ${label ? `role="img" aria-label="${escapeHtml(label)}"` : 'aria-hidden="true"'} focusable="false">`
      + `<path d="M24 2 44 9v17c0 14-9 23-20 28C13 49 4 40 4 26V9Z" fill="#11151c" stroke="${c}" stroke-width="2.6" stroke-linejoin="round"/>`
      + `<path d="M24 7 39.5 12.5V26c0 11-7 18.5-15.5 22.6C15.5 44.5 8.5 37 8.5 26V12.5Z" fill="none" stroke="${c}" stroke-opacity="0.3" stroke-width="1"/>`
      + pips
      + `<path d="M11 20.5 24 29.5 37 20.5" fill="none" stroke="${c}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>`
      + `<path d="M15 26 24 32 33 26" fill="none" stroke="${c}" stroke-opacity="0.55" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>`
      + `<path d="M24 34.5 28.2 39 24 43.5 19.8 39Z" fill="#fff"/></svg>`;
  }

  /* ---- XP ledger: once-only awards and daily caps ---- */
  function progLoad(){
    if(progLoad.d) return progLoad.d;
    let d = null; try{ d = JSON.parse(localStorage.getItem('cybersec_xpl_v1') || 'null'); }catch(e){ d = null; }
    if(!d || typeof d !== 'object') d = {};
    if(!d.once || typeof d.once !== 'object') d.once = {};
    if(!d.cap || typeof d.cap !== 'object') d.cap = {};
    d.v = 1;
    return (progLoad.d = d);
  }
  function progSave(){ try{ lsSet('cybersec_xpl_v1', JSON.stringify(progLoad())); }catch(e){} }
  function progDay(){ try{ return todayDateStr(); }catch(e){ return new Date().toISOString().slice(0, 10); } }
  /* Daily allowances for activity that can be repeated: grant what is left of today's cap. */
  function progCaps(){ return { rep: 25, fc: 40, qz: 30, ex: 75 }; }
  function progCapTake(kind, want){
    const d = progLoad(), day = progDay();
    if(d.cap.day !== day) d.cap = { day };
    const max = progCaps()[kind] || 0, used = +d.cap[kind] || 0, give = Math.max(0, Math.min(want, max - used));
    if(give){ d.cap[kind] = used + give; progSave(); }
    return give;
  }
  function progOnce(key, xp){
    if(!(xp > 0)) return 0;
    const d = progLoad(); if(d.once[key]) return 0;
    d.once[key] = 1; progSave();
    try{ awardXp(xp); }catch(e){}
    return xp;
  }
  /* Evidence rows arrive one per graded answer; batch them into a single award. */
  function progQueue(xp){
    progQueue.n = (progQueue.n || 0) + xp;
    if(progQueue.q) return; progQueue.q = true;
    const f = () => { progQueue.q = false; const n = progQueue.n; progQueue.n = 0; if(n > 0){ try{ awardXp(n); }catch(e){} } };
    if(typeof queueMicrotask === 'function') queueMicrotask(f); else Promise.resolve().then(f);
  }
  /* Called by evidenceAdd for every graded answer.
     first-attempt: about 4 XP per item (5 for exams, SOC shifts and investigations), scaled by partial credit;
     a previously missed item fixed (two right in a row): 6 XP, once per item;
     a repeat correct answer: 1 XP, at most 25 a day; a wrong answer: nothing. */
  function progOnEvidence(src, key, credit, first, fixed){
    try{
      const mult = (src === 'exam' || src === 'soc' || src === 'inv') ? 1.25 : 1;
      let xp = 0;
      if(fixed){ const d = progLoad(); if(!d.once['fx:' + key]){ d.once['fx:' + key] = 1; progSave(); xp = 6; } }
      else if(first) xp = Math.round(4 * credit * mult);
      else if(credit >= 1) xp = progCapTake('rep', 1);
      if(xp > 0) progQueue(xp);
    }catch(e){}
  }
  function progQuizBonus(n){ return n >= 5 ? progCapTake('qz', 5) : 0; }
  function progExamBonus(ck, form, total, passed){
    let xp = total >= 20 ? progCapTake('ex', 25) : 0;
    if(passed && total >= 40){ const d = progLoad(), k = 'pass:' + ck + ':' + (form || 'mixed'); if(!d.once[k]){ d.once[k] = 1; progSave(); xp += 50; } }
    return xp;
  }
  function progFlashXp(wasNewOrDue, rating){
    if(!wasNewOrDue || (rating !== 'good' && rating !== 'easy')) return 0;
    return progCapTake('fc', rating === 'easy' ? 3 : 2);
  }

  /* ---- stats from the evidence log and exam history (cached until either changes) ---- */
  function progDom(obj){ obj = String(obj || ''); const m = obj.match(/^(\d+)\./); return m ? m[1] : obj; }
  function progStats(){
    let d = { ev: [], resolved: {} }; try{ d = evidenceLoad(); }catch(e){}
    const ex = (typeof progressHistory !== 'undefined' && progressHistory && progressHistory.examAttempts) || [];
    const ev = d.ev || [], sig = ev.length + ':' + (ev.length ? ev[ev.length - 1][0] : 0) + ':' + ex.length + ':' + Object.keys(d.resolved || {}).length;
    if(progStats.c && progStats.sig === sig) return progStats.c;
    const s = { cert: {}, dom: {}, ops: 0, academy: 0, resolved: Object.keys(d.resolved || {}).length };
    ev.forEach(r => {
      const src = r[1], ck = r[2], cr = +r[5] || 0, first = r[6] === 1;
      if((src === 'soc' || src === 'inv') && cr >= 0.8) s.ops++;
      if(!first) return;
      if(src === 'academy' && cr >= 1) s.academy++;
      const c = s.cert[ck] || (s.cert[ck] = { n: 0, c: 0 }); c.n++; c.c += cr;
      const dk = progDom(r[4]); if(!dk) return;
      const t = s.dom[ck + '|' + dk] || (s.dom[ck + '|' + dk] = { ck, dk, n: 0, c: 0 }); t.n++; t.c += cr;
    });
    progStats.sig = sig; progStats.c = s;
    return s;
  }
  function progActiveCert(){ try{ return (activeTrack && TRACKS[activeTrack] && TRACKS[activeTrack].cert) || 'security_plus'; }catch(e){ return 'security_plus'; } }

  /* ---- badges added to BADGE_DEFS (earned badges are never taken away) ---- */
  function progBadgeDefs(){
    const ex = () => (progressHistory.examAttempts || []);
    return [
      { ico: 'flag', title: 'Baseline Established', group: 'mastery', desc: 'Finish a full-length practice exam (60+ questions).', check: () => ex().some(a => a.total >= 60) },
      { ico: 'snowflake', title: 'Cold Run Cleared', group: 'mastery', desc: '80% or better on 40+ never-seen questions in one exam.', check: () => ex().some(a => a.freshTotal >= 40 && a.freshCorrect / a.freshTotal >= 0.8) },
      { ico: 'clipboard-check', title: 'PBQ Operator', group: 'mastery', desc: '80% of PBQ points on a full-length exam.', check: () => ex().some(a => a.total >= 60 && a.pbqPointsPossible >= 4 && a.pbqPoints / a.pbqPointsPossible >= 0.8) },
      { ico: 'crosshair', title: 'Domain Specialist', group: 'mastery', desc: '40+ first-attempt questions in one domain at 85% or better.', check: () => Object.values(progStats().dom).some(t => t.n >= 40 && t.c / t.n >= 0.85) },
      { ico: 'layers', title: 'Full Spectrum', group: 'mastery', desc: 'Every domain of your active certification: 15+ first-attempt questions at 70% or better.', check: () => { const ck = progActiveCert(), ds = ((CERTIFICATIONS[ck] || {}).domains || []).length; if(!ds) return false; return Object.values(progStats().dom).filter(t => t.ck === ck && t.n >= 15 && t.c / t.n >= 0.7).length >= ds; } },
      { ico: 'lightbulb', title: 'Misconceptions Cleared', group: 'mastery', desc: 'Fix 10 questions you had missed (two right in a row).', check: () => progStats().resolved >= 10 },
      { ico: 'scan-eye', title: 'Analyst in the Loop', group: 'mastery', desc: '25 strong results in SOC shifts or investigations.', check: () => progStats().ops >= 25 },
      { ico: 'book-open', title: 'Academy Scholar', group: 'mastery', desc: '100 Academy checks right on the first try.', check: () => progStats().academy >= 100 },
      { ico: 'calendar-check', title: '30-Day Discipline', group: 'habit', desc: 'Study 30 days in a row.', check: () => (xpState.longestStreak || 0) >= 30 }
    ];
  }
  function progBadgeIcon(title){
    return ({ 'First Quiz': 'circle-help', 'Perfect Score': 'star', 'Exam Passer': 'graduation-cap', 'Quiz Master': 'circle-check',
      'Flashcard Fan': 'layers', '3-Day Streak': 'flame', '7-Day Streak': 'flame', 'Level 5': 'trophy' })[title] || 'award';
  }
  function progBadgeSeen(){ try{ const v = JSON.parse(localStorage.getItem(BADGE_SEEN_KEY) || '[]'); return Array.isArray(v) ? v : []; }catch(e){ return []; } }
  function progRenderBadges(){
    const seen = new Set(progBadgeSeen());
    const tiles = BADGE_DEFS.map(b => {
      let on = seen.has(b.title); if(!on){ try{ on = !!b.check(); }catch(e){} }
      const ic = b.ico || progBadgeIcon(b.title);
      return { on, html: `<div class="badge-tile ${on ? 'unlocked' : 'locked'}${b.group === 'mastery' ? ' mastery' : ''}" title="${escapeHtml(b.desc)}">
        <div class="badge-tile-icon" aria-hidden="true">${progIcon(ic)}</div>
        <div class="badge-tile-title">${escapeHtml(b.title)}</div>
        <div class="badge-tile-desc">${escapeHtml(b.desc)}</div>
        <span class="sr-only">${on ? 'Earned' : 'Not earned yet'}</span>
      </div>` };
    });
    return tiles.map(t => t.html).join('');
  }
  function progRankLadderHtml(){
    const xp = Math.max(0, Number(xpState.xp) || 0), lv = levelFromXp(xp), cur = progRank(lv);
    const rows = progRanks().map(r => {
      const st = r.tier < cur.tier ? 'done' : r.tier === cur.tier ? 'cur' : 'next';
      const hi = progRanks()[r.tier] ? 'Levels ' + r.min + '–' + (progRanks()[r.tier].min - 1) : 'Level ' + r.min + '+';
      return `<li class="rk-row rk-${st}" style="--rk:${r.color}">${rankBadgeSvg(r.tier, 30)}<span class="rk-name">${r.name}</span><span class="rk-lv">${hi}</span>${st === 'cur' ? '<span class="rk-you">You</span>' : ''}</li>`;
    }).join('');
    const nx = cur.next, need = nx ? (nx.min - 1) * XP_PER_LEVEL - xp : 0;
    return `<div class="dash-section-title">Analyst rank</div>
      <div class="rk-card"><div class="rk-sum">${rankBadgeSvg(cur.tier, 52, cur.name)}<div><div class="rk-cur" style="color:${cur.color}">${cur.name}</div><div class="rk-sub">Level ${lv} · ${xp.toLocaleString()} XP${nx ? ` · ${need.toLocaleString()} XP to ${nx.name}` : ''}</div></div></div>
      <ol class="rk-ladder">${rows}</ol>
      <p class="rk-note">XP comes mostly from learning you can show: questions right on the first try, fixing questions you missed, passing a practice exam for the first time and finishing labs and cases. Repeating the same easy items earns a little, up to a daily limit.</p></div>`;
  }
  function progIcon(name){
    const P = progIcon.P || (progIcon.P = {
      'flame': '<path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.07-2.14-.22-4.05 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.15.43-2.29 1-3a2.5 2.5 0 0 0 2.5 2.5z"/>',
      'award': '<path d="m15.48 12.89 1.51 8.53a.5.5 0 0 1-.81.47l-3.58-2.69a1 1 0 0 0-1.2 0l-3.59 2.69a.5.5 0 0 1-.81-.47l1.51-8.53"/><circle cx="12" cy="8" r="6"/>',
      'trophy': '<path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/>',
      'star': '<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>',
      'circle-check': '<circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/>',
      'book-open': '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
      'lightbulb': '<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/>',
      'calendar-check': '<path d="M8 2v4"/><path d="M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/><path d="m9 16 2 2 4-4"/>',
      'flag': '<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><line x1="4" x2="4" y1="22" y2="15"/>',
      'snowflake': '<line x1="2" x2="22" y1="12" y2="12"/><line x1="12" x2="12" y1="2" y2="22"/><path d="m20 16-4-4 4-4"/><path d="m4 8 4 4-4 4"/><path d="m16 4-4 4-4-4"/><path d="m8 20 4-4 4 4"/>',
      'play': '<polygon points="6 3 20 12 6 21 6 3"/>',
      'rotate-ccw': '<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/>',
      'trending-up': '<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>',
      'clock': '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
      'lock': '<rect width="18" height="11" x="3" y="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
      'shield-check': '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>'
    });
    if(!P[name]){ try{ return navIcon(name); }catch(e){ return ''; } }
    return `<svg class="nav2-ic" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">${P[name]}</svg>`;
  }

  /* ---- Home command center ---- */
  function progKpis(){
    const ck = progActiveCert(), cert = CERTIFICATIONS[ck] || {}, out = [];
    let R = null; try{ R = readinessData(ck); }catch(e){}
    const pct = x => Math.round(x * 100) + '%';
    { const lv = R ? R.level : 'insufficient', est = R && R.fresh ? readinessEstimateFromRaw(R.fresh.p) : null;
      out.push({ k: 'ready', label: 'Exam readiness', value: R && R.level !== 'insufficient' ? R.label : 'Building',
        sub: R && R.level !== 'insufficient' ? (cert.passFail || est === null ? 'Practice estimate, not official' : `~${est} practice estimate`) : 'Needs 60+ never-seen exam questions', tone: lv }); }
    { let v = null, sub = '';
      if(R && R.fresh && R.freshTotal){ v = R.fresh.p; sub = R.freshTotal + ' never-seen exam questions'; }
      else { const c = progStats().cert[ck]; if(c && c.n){ v = c.c / c.n; sub = c.n + ' first-attempt answers'; } }
      out.push({ k: 'fresh', label: 'Unseen-question accuracy', value: v === null ? '—' : pct(v), sub: sub || 'Answer new questions to start' }); }
    { const full = (progressHistory.examAttempts || []).filter(a => a.cert === ck && a.total >= 40).slice(-5);
      let value = '—', sub = 'Take a full practice exam';
      if(full.length){
        if(cert.passFail){ const m = full.reduce((s, a) => s + (a.pointsPossible ? a.points / a.pointsPossible : a.correctCount / a.total), 0) / full.length; value = pct(m); }
        else value = String(Math.round(full.reduce((s, a) => s + (+a.scaledScore || 0), 0) / full.length));
        sub = `Last ${full.length} full exam${full.length === 1 ? '' : 's'} · unofficial`;
      }
      out.push({ k: 'avg', label: 'Average practice score', value, sub }); }
    out.push({ k: 'streak', label: 'Study streak', value: (xpState.currentStreak || 0) + (xpState.currentStreak === 1 ? ' day' : ' days'), sub: 'Best ' + (xpState.longestStreak || 0) + (xpState.streakFreezes ? ` · ${xpState.streakFreezes} freeze${xpState.streakFreezes === 1 ? '' : 's'}` : '') });
    { let forms = []; try{ forms = practiceFormsFor(ck) || []; }catch(e){}
      const passed = new Set((progressHistory.examAttempts || []).filter(a => a.cert === ck && a.form && a.passed).map(a => a.form));
      out.push({ k: 'cert', label: 'Certification progress', value: forms.length ? `${passed.size}/${forms.length}` : String((progressHistory.examAttempts || []).filter(a => a.cert === ck && a.passed).length),
        sub: forms.length ? 'Practice exams passed' : 'Practice exams passed', bar: forms.length ? passed.size / forms.length : null }); }
    return out;
  }
  function progCommandCenterHtml(cont){
    const xp = Math.max(0, Number(xpState.xp) || 0), lv = levelFromXp(xp), into = xpIntoLevel(xp), rk = progRank(lv);
    const goal = dailyGoalXp(), today = xpState.xpDay === todayDateStr() ? (xpState.xpToday || 0) : 0, gPct = Math.min(100, Math.round(100 * today / goal));
    const due = reviewDueCount(), certName = (function(){ try{ return nav2CertShort(); }catch(e){ return ''; } })();
    const kp = progKpis().map(k => `<div class="cc-kpi cc-${k.k}${k.tone ? ' tone-' + k.tone : ''}"><div class="cc-kpi-l">${escapeHtml(k.label)}</div><div class="cc-kpi-v">${escapeHtml(k.value)}</div>${k.bar !== null && k.bar !== undefined ? `<div class="cc-kpi-bar"><span style="width:${Math.round(k.bar * 100)}%"></span></div>` : ''}<div class="cc-kpi-s">${escapeHtml(k.sub)}</div></div>`).join('');
    return progTilesHtml() + `<div class="cc-head">
        <div class="cc-rank">${rankBadgeSvg(rk.tier, 46, rk.name + ', level ' + lv)}</div>
        <div class="cc-id"><div class="cc-kicker">JIRSN CyberSec Academy${certName ? ' · ' + escapeHtml(certName) : ''}</div>
          <h2 class="cc-title">Welcome back, ${escapeHtml(rk.name)}.</h2>
          <div class="cc-xp"><span class="cc-xp-t">Level ${lv}</span><span class="cc-xp-bar" role="progressbar" aria-label="XP toward level ${lv + 1}" aria-valuemin="0" aria-valuemax="${XP_PER_LEVEL}" aria-valuenow="${into}"><span style="width:${Math.round(into / XP_PER_LEVEL * 100)}%;background:${rk.color}"></span></span><span class="cc-xp-t">${into}/${XP_PER_LEVEL} XP</span></div>
        </div>
      </div>
      <div class="cc-kpis">${kp}</div>
      <div class="cc-actions">
        <button type="button" class="btn primary hh-continue" id="hh-continue"><span class="hh-c-main">${progIcon('play')} Continue training: ${escapeHtml(cont.cta)}</span><span class="hh-c-sub">${escapeHtml(cont.label)}</span></button>
        <div class="cc-goal" role="img" aria-label="Daily goal: ${today} of ${goal} XP"><div class="cc-goal-top"><span>Daily goal</span><b>${gPct >= 100 ? 'Done' : today + ' / ' + goal + ' XP'}</b></div><div class="cc-goal-bar${gPct >= 100 ? ' done' : ''}"><span style="width:${gPct}%"></span></div>${due ? `<button type="button" class="cc-due" id="hh-due">${progIcon('rotate-ccw')} ${due} review${due === 1 ? '' : 's'} due</button>` : ''}</div>
      </div>
      <p class="cc-note">Readiness and scores are practice estimates from this app, not official CompTIA results.</p>`;
  }
  /* Extra mission steps for Today's mission: exam-date urgency, overdue reviews, weakest domain. */
  function progMissionExtras(ck){
    const pre = [], post = [];
    try{
      const ds = localStorage.getItem('cybersec_exam_date_v1') || '';
      if(ds){ const days = Math.ceil((new Date(ds + 'T00:00:00') - new Date(todayDateStr() + 'T00:00:00')) / 86400000);
        if(days >= 0 && days <= 14) pre.push({ ico: '⏳', title: days === 0 ? 'Exam day: light review only' : `Exam in ${days} day${days === 1 ? '' : 's'}: take a timed practice exam`, detail: days <= 2 ? 'Skim your cram sheet and weakest notes. Rest matters more than new material now.' : 'Run a full timed exam under real conditions, then review every miss.', cta: days <= 2 ? 'Open cram sheet' : 'Open exam', go: () => switchTab(days <= 2 ? 'cram' : 'exam') }); }
    }catch(e){}
    try{ const due = reviewDueCount(); if(due) pre.push({ ico: '🔁', title: `Clear ${due} overdue review${due === 1 ? '' : 's'}`, detail: 'Questions you missed come back on a schedule. Clearing them is the fastest way to fix weak spots.', cta: 'Review', go: startReviewSession }); }catch(e){}
    if(ck !== 'cysa') try{ const R = readinessData(ck), w = R && R.weakest; if(w && w.pct !== null && w.pct < 0.8 && w.total >= 5) post.push({ ico: '🎯', title: `Strengthen ${w.label}`, detail: `${Math.round(w.pct * 100)}% across your recent full exams. A focused quiz on this domain will help most.`, cta: 'Practice', go: () => switchTab('quizzes') }); }catch(e){}
    return { pre, post };
  }
  /* Section banners: secBannerList() is generated by tools/inject_nav2.py and lists only the banner
     images that exist in images/sections/, so a section without artwork shows nothing. */
  function secBannerInit(){
    const list = typeof secBannerList === 'function' ? secBannerList() : [];
    const small = !!(window.matchMedia && window.matchMedia('(max-width:720px)').matches);
    list.forEach(b => b.panels.forEach(id => {
      const p = document.getElementById(id); if(!p || !p.insertBefore || p.querySelector('.sec-banner')) return;
      const el = document.createElement('div'); el.className = 'sec-banner sec-' + b.key; el.setAttribute('role', 'img'); el.setAttribute('aria-label', b.title + ': ' + b.sub);
      el.style.backgroundImage = `url('images/sections/${b.key}-${small ? 720 : 1400}.webp')`;
      el.innerHTML = `<div class="sec-banner-text"><div class="sec-banner-title">${escapeHtml(b.title)}</div><div class="sec-banner-sub">${escapeHtml(b.sub)}</div></div>`;
      p.insertBefore(el, p.firstChild);
    }));
  }
  /* ---- Design system: replace leading emoji in headings, buttons and Home cards with Lucide icons ----
     Runs in the browser only (MutationObserver), so pages rendered later are handled too. Only a leading
     emoji is touched; the text after it is kept. Unknown emoji are removed rather than guessed. */
  function uiEmojiIcons(){
    return uiEmojiIcons.M || (uiEmojiIcons.M = {
      '🎓': 'graduation-cap', '🖥': 'monitor', '💻': 'terminal', '⌨': 'keyboard', '🕵': 'search', '🔍': 'search', '🔎': 'search',
      '📋': 'clipboard-check', '📝': 'file-text', '📄': 'file-text', '📑': 'file-text', '🗂': 'layers', '🃏': 'layers', '🔤': 'case-sensitive', '🔠': 'case-sensitive',
      '📊': 'chart-column', '📈': 'trending-up', '📅': 'calendar', '🗓': 'calendar', '🎯': 'target', '🔁': 'rotate-ccw', '🔄': 'rotate-ccw', '⏳': 'clock', '⏱': 'clock', '⌛': 'clock',
      '💼': 'briefcase', '🚀': 'rocket', '🧭': 'compass', '⚙': 'settings', '💾': 'database', '📤': 'database', '📥': 'database', '🛡': 'shield-alert', '🚨': 'shield-alert', '⚠': 'shield-alert',
      '❓': 'circle-help', '📚': 'book-open', '📖': 'book-open', '🏆': 'trophy', '🥇': 'trophy', '🔥': 'flame', '⭐': 'star', '✨': 'star', '💡': 'lightbulb', '🧠': 'lightbulb',
      '🌐': 'network', '🔌': 'network', '📡': 'network', '✅': 'circle-check', '✔': 'check', '🏁': 'flag', '🚩': 'flag', '❄': 'snowflake', '🧊': 'snowflake', '▶': 'play', '🎮': 'play',
      '🔢': 'binary', '🧮': 'binary', '🔬': 'scan-eye', '👁': 'scan-eye', '🧪': 'scan-eye', '🕹': 'crosshair', '🎖': 'award', '🏅': 'award', '📌': 'target'
    });
  }
  function uiIconize(root){
    if(!root || !root.querySelectorAll) return;
    const re = /^\s*((?:\p{Extended_Pictographic}|\p{Regional_Indicator})(?:️|⃣|[\u{1F3FB}-\u{1F3FF}]|‍\p{Extended_Pictographic}️?)*)\s*/u;
    const M = uiEmojiIcons();
    root.querySelectorAll('.ui-ic[data-ic]').forEach(el => { if(!el.firstChild) el.innerHTML = progIcon(el.getAttribute('data-ic')); });
    root.querySelectorAll(['h2, h3, h4, summary, label, .dash-section-title, .home-countdown-label, button.btn, .home-countdown-edit-btn, .today-ico',
      '.atc-card-head, .cmdc-head > span, .cmdc-label, .mo-card-title, .ops-scenario-title, .ops-phase-title, .rs-title, .lab-title, .saved-exam-title',
      '.daily-challenge-title, .track-card-title, .home-card-title, .cram-domain-title, .section-title, .section-head, .pbq-exhibit-title',
      '.cli-card-head, .cmdc-alt-title, .trap-row-head, .exam-topbar-title, .whatsnew-card li, .qz-pool-info > strong:first-child, .ni-topic'].join(', ')).forEach(el => {
      let tn = null;
      for(const n of Array.from(el.childNodes)){ if(n.nodeType === 3){ if(n.nodeValue.trim()){ tn = n; break; } } else break; }
      if(!tn) return;
      const m = re.exec(tn.nodeValue); if(!m) return;
      const key = m[1].replace(/[️‍]|[\u{1F3FB}-\u{1F3FF}]/gu, '').slice(0, 2), name = M[key] || M[Array.from(key)[0]];
      const rest = tn.nodeValue.slice(m[0].length);
      if(el.classList.contains('today-ico')){ tn.nodeValue = ''; el.innerHTML = progIcon(name || 'target'); return; }
      if(!rest.trim() && !tn.nextSibling) return; // an emoji-only label keeps its emoji (it is its only label)
      tn.nodeValue = rest;
      if(name){ const s = document.createElement('span'); s.className = 'ui-ic'; s.setAttribute('aria-hidden', 'true'); s.innerHTML = progIcon(name); el.insertBefore(s, tn); }
    });
  }
  function uiIconizeStart(){
    if(typeof MutationObserver === 'undefined' || !document.body || !document.body.classList) return;
    const run = () => { uiIconizeStart.q = false; ['main-inner', 'settings-sheet'].forEach(id => { try{ uiIconize(document.getElementById(id)); }catch(e){} }); };
    run();
    const mo = new MutationObserver(() => { if(uiIconizeStart.q) return; uiIconizeStart.q = true; (window.requestAnimationFrame || setTimeout)(run); });
    ['main-inner', 'settings-sheet'].forEach(id => { const el = document.getElementById(id); if(el) mo.observe(el, { childList: true, subtree: true }); });
  }
  /* Home pillar tiles (SOC Operations, Investigations, Command Center, Certification Center). Each tile uses
     the owner's section art when images/sections/<key>-tile.webp exists, then the Operations art for SOC,
     and otherwise a tinted crop of the server-room background with the section icon. */
  function progTiles(){
    let cmd = 'climastery';
    try{ const lay = NAV_LAYOUTS[activeTrack]; if(lay && [].concat(...lay.map(g => g[1])).includes('cmdquery')) cmd = 'cmdquery'; }catch(e){}
    return [
      { key: 'soc', tab: 'soc', title: 'SOC Operations', sub: 'Enter simulation', ico: 'monitor', alt: 'ops', pos: '50% 30%' },
      { key: 'invest', tab: 'invest', title: 'Investigations', sub: 'Analyze the evidence', ico: 'search', pos: '20% 50%' },
      { key: 'command', tab: cmd, title: 'Command Center', sub: 'Develop technical skills', ico: 'terminal', pos: '80% 50%' },
      { key: 'exam', tab: 'exam', title: 'Certification Center', sub: 'Validate your knowledge', ico: 'shield-check', pos: '50% 70%' }
    ];
  }
  function progTilesHtml(){
    let have = {}; try{ (typeof secBannerList === 'function' ? secBannerList() : []).forEach(b => { if(b.tile) have[b.key] = 1; }); }catch(e){}
    return `<nav class="cc-tiles" aria-label="Training areas">${progTiles().map(t => {
      const img = have[t.key] ? t.key : (t.alt && have[t.alt] ? t.alt : '');
      const bg = img ? `background-image:url('images/sections/${img}-tile.webp')` : `background-image:url('images/bg-server-900.webp');background-position:${t.pos}`;
      return `<button type="button" class="cc-tile${img ? ' has-art' : ' no-art'} tile-${t.key}" data-go="${t.tab}">
        <span class="cc-tile-img" style="${bg}" aria-hidden="true">${img ? '' : `<span class="cc-tile-mark">${progIcon(t.ico)}</span>`}</span>
        <span class="cc-tile-txt"><span class="cc-tile-t">${escapeHtml(t.title)}</span><span class="cc-tile-s">${escapeHtml(t.sub)}</span></span></button>`;
    }).join('')}</nav>`;
  }
  function progWireTiles(root){
    if(!root || !root.querySelectorAll) return;
    root.querySelectorAll('.cc-tile[data-go]').forEach(b => b.addEventListener('click', () => { try{ switchTab(b.getAttribute('data-go')); }catch(e){} }));
  }
  /* Study-Bot avatar: fall back to the robot emoji if the image file is missing; Enter/Space opens it like a click. */
  function botAvatarInit(){
    const m = document.getElementById('bot-mascot'); if(!m || !m.querySelector) return;
    const img = m.querySelector('img');
    if(img){ const fb = () => { m.classList.remove('has-art'); m.textContent = '🤖'; }; img.addEventListener('error', fb); if(img.complete && img.naturalWidth === 0 && img.getAttribute('src')) fb(); }
    m.addEventListener('keydown', e => { if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); m.click(); } });
  }
  /* ---- TALON: JIRSN training assistant. Everything is worked out on this device from your own progress
     (evidence log, exam history, Today's mission). No AI service is called. TALON stays offline while an
     exam is in progress so the result is your own work. ---- */
  function talonRole(tab){
    const R = { home: 'Training advisor', dashboard: 'Training advisor', planner: 'Training advisor',
      academy: 'Cybersecurity instructor', notes: 'Cybersecurity instructor', flashcards: 'Cybersecurity instructor', acronyms: 'Cybersecurity instructor', cram: 'Cybersecurity instructor', ports: 'Cybersecurity instructor',
      soc: 'Supervising analyst', campaigns: 'Supervising analyst', invest: 'Investigation mentor',
      climastery: 'Technical instructor', cmdquery: 'Technical instructor', analyst: 'Technical instructor', recognition: 'Technical instructor', reconops: 'Technical instructor', jobsim: 'Technical instructor', attacks: 'Technical instructor',
      exam: 'Performance analyst', quizzes: 'Performance analyst', readiness: 'Performance analyst', careerprep: 'Career development advisor' };
    return R[tab] || 'Training advisor';
  }
  function talonTip(role){
    return ({
      'Cybersecurity instructor': 'Ask me about any term or acronym below. I will pull its meaning and a short example from the academy material.',
      'Supervising analyst': 'Read the telemetry before trusting the tool\'s severity. Escalate on evidence, not on the label.',
      'Investigation mentor': 'Before each choice, say what you would check next and why. The evidence decides, not the first guess.',
      'Technical instructor': 'Type commands from memory first, then check. Recall builds faster than recognition.',
      'Career development advisor': 'One finished checklist or portfolio item a week adds up quickly.'
    })[role] || '';
  }
  function talonDomainLabel(ck, dk){
    try{ const ds = (CERTIFICATIONS[ck] || {}).domains || []; const d = /^\d+$/.test(dk) ? ds[+dk - 1] : ds.find(x => x.key === dk); return d ? String(d.label).replace(/^\d+\.0\s*/, '') : ''; }catch(e){ return ''; }
  }
  /* One honest sentence from real data: strongest and weakest domain, or what to do to get one. */
  function talonInsight(){
    const ck = progActiveCert();
    try{ const R = readinessData(ck), rated = (R.domains || []).filter(d => d.pct !== null && d.total >= 10);
      if(rated.length >= 2){ const s = rated.slice().sort((a, b) => b.pct - a.pct), hi = s[0], lo = s[s.length - 1];
        if(hi.pct - lo.pct >= 0.05) return `Your recent full exams are strongest in ${String(hi.label).replace(/^\d+\.0\s*/, '')} (${Math.round(hi.pct * 100)}%) and weakest in ${String(lo.label).replace(/^\d+\.0\s*/, '')} (${Math.round(lo.pct * 100)}%). Review the weaker one before your next practice exam.`;
        return `Your recent full exams are even across domains (${Math.round(lo.pct * 100)}% to ${Math.round(hi.pct * 100)}%). Keep taking fresh practice exams to confirm it.`; } }catch(e){}
    try{ const doms = Object.values(progStats().dom).filter(t => t.ck === ck && t.n >= 12).map(t => ({ l: talonDomainLabel(ck, t.dk), p: t.c / t.n, n: t.n })).filter(x => x.l);
      if(doms.length >= 2){ doms.sort((a, b) => b.p - a.p); const hi = doms[0], lo = doms[doms.length - 1];
        return `On first attempts so far you do best in ${hi.l} (${Math.round(hi.p * 100)}%) and find ${lo.l} hardest (${Math.round(lo.p * 100)}%). A focused quiz on ${lo.l} is a good next step.`; } }catch(e){}
    return 'I do not have enough results yet to spot strengths and gaps. A full practice exam gives me the most to work with.';
  }
  function talonActions(){
    const out = [], seen = new Set(), add = (ico, label, go) => { if(seen.has(label)) return; seen.add(label); out.push({ ico, label, go }); };
    try{ if(typeof campaignTalonActions === 'function') campaignTalonActions().forEach(a => add(a.ico, a.label, a.go)); }catch(e){}
    try{ const c = homeContinueTarget(); add('play', 'Continue training: ' + c.cta, c.go); }catch(e){}
    try{ buildTodayPlan().slice(0, 2).forEach(p => add('target', p.title, p.go)); }catch(e){}
    add('gauge', 'Analyze my exam readiness', () => switchTab('readiness'));
    add('compass', 'Help me find something in the academy', () => { try{ openCommandPalette(); }catch(e){} });
    return out.slice(0, 5);
  }
  /* Local "ask": acronyms, quick-recall cards and the active course's lessons. */
  function talonSearch(q){
    q = String(q || '').trim(); if(q.length < 2) return [];
    const lq = q.toLowerCase(), words = lq.split(/\s+/).filter(w => w.length > 2), res = [];
    try{ ACRONYMS.forEach(a => { const e = acrExp(a) || '', hit = a.acr.toLowerCase() === lq ? 3 : (e.toLowerCase().includes(lq) ? 2 : (lq.length >= 3 && a.acr.toLowerCase().startsWith(lq) ? 1 : 0));
      if(hit) res.push({ s: hit + 1, kind: 'Acronym', title: a.acr + ' · ' + e, body: [a.desc, a.scen ? 'Example: ' + a.scen : ''].filter(Boolean).join(' ') }); }); }catch(e){}
    try{ RECALL_CARDS.forEach(c => { const f = c.front.toLowerCase(); const sc = f.includes(lq) ? 2 : (words.length && words.every(w => (f + ' ' + c.back.toLowerCase()).includes(w)) ? 1 : 0);
      if(sc) res.push({ s: sc, kind: 'Quick recall', title: c.front, body: c.back }); }); }catch(e){}
    try{ const C = (typeof ACADEMY_COURSES !== 'undefined') && (ACADEMY_COURSES[activeTrack] || ACADEMY_COURSES.cysa);
      if(C) C.lessons.forEach(l => { const t = String(l.title || '').toLowerCase(); const sc = t.includes(lq) ? 2 : (words.length && words.every(w => t.includes(w)) ? 1 : 0);
        if(sc) res.push({ s: sc, kind: 'Lesson', title: l.title, body: 'Open this lesson in the Academy.', go: () => { switchTab('academy'); try{ acUseCourse(C.key); acOpen(l.id); }catch(e){} } }); }); }catch(e){}
    return res.sort((a, b) => b.s - a.s).slice(0, 4);
  }
  function talonLocked(){ try{ return document.body.classList.contains('exam-active') && currentView === 'exam' && !!examState; }catch(e){ return false; } }
  function talonGreeting(){ const h = new Date().getHours(); return h < 12 ? 'Good morning' : h < 18 ? 'Good afternoon' : 'Good evening'; }
  function talonRender(){
    const p = document.getElementById('talon-panel'); if(!p) return;
    const tab = (typeof currentView !== 'undefined' && currentView) || 'home', role = talonRole(tab);
    let rank = 'Analyst'; try{ rank = progRank(levelFromXp(xpState.xp)).name; }catch(e){}
    const locked = talonLocked();
    const head = `<div class="tl-head"><img class="tl-av" src="images/bot-hawk-128.webp" alt="" width="44" height="44"><div class="tl-id"><div class="tl-name">TALON</div><div class="tl-sub">JIRSN training assistant · ${escapeHtml(role)}</div><div class="tl-status${locked ? ' off' : ''}">${locked ? 'Offline during this exam' : 'Operational'}</div></div><button type="button" class="tl-x" id="talon-close" aria-label="Close TALON">${navIcon('x')}</button></div>`;
    if(locked){ p.innerHTML = head + `<div class="tl-msg"><b>Exam in progress.</b> I stay quiet until you submit, so your score reflects your own work. I will be here for the review.</div>`; talonWire(p, []); return; }
    const acts = talonActions(), tip = talonTip(role);
    p.innerHTML = head + `<div class="tl-msg"><b>${talonGreeting()}, ${escapeHtml(rank)}.</b> ${escapeHtml(talonInsight())}${tip ? `<div class="tl-tip">${escapeHtml(tip)}</div>` : ''}</div>
      <div class="tl-k">Recommended actions</div>
      <div class="tl-acts">${acts.map((a, i) => `<button type="button" class="tl-act" data-i="${i}">${progIcon(a.ico)}<span>${escapeHtml(a.label)}</span>${navIcon('chevron-down', 'nav2-ic tl-chev')}</button>`).join('')}</div>
      <form class="tl-ask" id="talon-ask" autocomplete="off"><input type="text" id="talon-q" placeholder="Ask TALON about a term or topic" aria-label="Ask TALON about a term or topic" maxlength="80"><button type="submit" class="tl-send" aria-label="Ask">${progIcon('play')}</button></form>
      <div class="tl-res" id="talon-res" aria-live="polite"></div>
      <div class="tl-foot">Answers come from the app's own material on this device. Scores are practice estimates.</div>`;
    talonWire(p, acts);
  }
  function talonWire(p, acts){
    const x = document.getElementById('talon-close'); if(x) x.addEventListener('click', () => talonOpen(false));
    p.querySelectorAll('.tl-act').forEach(b => b.addEventListener('click', () => { const a = acts[+b.getAttribute('data-i')]; talonOpen(false); try{ a.go(); }catch(e){} }));
    const f = document.getElementById('talon-ask');
    if(f) f.addEventListener('submit', e => { e.preventDefault(); const q = document.getElementById('talon-q').value, out = document.getElementById('talon-res'), r = talonSearch(q);
      out.innerHTML = r.length ? r.map((x, i) => `<div class="tl-hit"><div class="tl-hit-k">${escapeHtml(x.kind)}</div><div class="tl-hit-t">${escapeHtml(x.title)}</div><div class="tl-hit-b">${escapeHtml(x.body)}</div>${x.go ? `<button type="button" class="btn tl-hit-go" data-i="${i}">Open lesson</button>` : ''}</div>`).join('')
        + `<button type="button" class="tl-more" id="talon-more">Search notes, questions and PBQs for "${escapeHtml(q)}"</button>`
        : `<div class="tl-hit"><div class="tl-hit-b">Nothing in the acronym list, quick-recall cards or lessons matches "${escapeHtml(q)}".</div></div><button type="button" class="tl-more" id="talon-more">Search notes, questions and PBQs instead</button>`;
      out.querySelectorAll('.tl-hit-go').forEach(b => b.addEventListener('click', () => { talonOpen(false); try{ r[+b.getAttribute('data-i')].go(); }catch(e){} }));
      const m = document.getElementById('talon-more'); if(m) m.addEventListener('click', () => { talonOpen(false); try{ openCommandPalette(); const i = document.getElementById('command-palette-input'); i.value = q; renderCommandPaletteResults(q); }catch(e){} });
    });
  }
  function talonOpen(on){
    let p = document.getElementById('talon-panel');
    if(on && !p){ p = document.createElement('div'); p.id = 'talon-panel'; p.setAttribute('role', 'dialog'); p.setAttribute('aria-label', 'TALON training assistant'); document.body.appendChild(p);
      document.addEventListener('keydown', e => { if(e.key === 'Escape' && p.classList.contains('open')) talonOpen(false); }); }
    if(!p) return;
    if(on){ try{ const b = document.getElementById('bot-bubble'); if(b) b.classList.remove('show'); }catch(e){} talonRender(); p.classList.add('open'); const f = p.querySelector('.tl-act, #talon-q, #talon-close'); if(f && f.focus) f.focus(); }
    else{ p.classList.remove('open'); const m = document.getElementById('bot-mascot'); if(m && m.focus) m.focus(); }
    const m = document.getElementById('bot-mascot'); if(m) m.setAttribute('aria-expanded', on ? 'true' : 'false');
  }
  function talonToggle(){ const p = document.getElementById('talon-panel'); talonOpen(!(p && p.classList.contains('open'))); }
  /* PROG_END */
