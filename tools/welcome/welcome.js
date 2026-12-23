  /* WELCOME_START */
  /* First Five Minutes: welcome page, a five-decision mission and a 15-question level check (CySA+).
     Shown once, only when no track has been chosen and no study data exists. Source: tools/welcome/. */
  const WELCOME_KEY = 'cybersec_welcome_v1';
  function wfLoad(){ try{ const d = JSON.parse(localStorage.getItem(WELCOME_KEY) || '{}'); return d && typeof d === 'object' && !Array.isArray(d) ? d : {}; }catch(e){ return {}; } }
  function wfSave(p){ try{ lsSet(WELCOME_KEY, JSON.stringify(Object.assign(wfLoad(), p))); }catch(e){} }
  function wfIsNew(){
    if(wfLoad().seen) return false;
    try{ if(localStorage.getItem(TRACK_KEY)) return false; }catch(e){ return false; }
    return !(progressHistory.examAttempts.length || progressHistory.quizAttempts.length || (xpState && xpState.xp > 0) || missedQueue.length);
  }
  const WF_CASE = {
    title: 'The Invoice Rule', org: 'Harbor & Pine Outfitters (fictional)',
    brief: 'It\'s 7:52 a.m. and you\'ve just started your shift. An alert says a new inbox rule was created in the mailbox of Mia Torres, who pays the company\'s suppliers. Mia says she didn\'t make one.',
    steps: [
      { k: 'pick', tag: 'Find the break-in', q: 'Here is Mia\'s sign-in log. Tap the line that shows when the attacker got in.',
        head: ['Time', 'Result', 'From', 'Device'],
        rows: [['06:41', 'Success, MFA approved', '203.0.113.24 (office)', 'Windows, known'], ['07:38', 'Password correct, MFA denied', '198.51.100.77 (hosting provider)', 'Linux, new'], ['07:39', 'Password correct, MFA denied', '198.51.100.77 (hosting provider)', 'Linux, new'], ['07:41', 'Success, MFA approved', '198.51.100.77 (hosting provider)', 'Linux, new'], ['07:46', 'Success, session refreshed', '203.0.113.24 (office)', 'Windows, known']],
        a: 3, why: 'At 07:41 a new device on a hosting provider\'s network got in. The two tries before it failed only because the MFA prompt was denied.',
        no: 'Look for the first success from a device and network that Mia doesn\'t normally use.' },
      { k: 'choice', tag: 'Explain how', q: 'Mia says her phone kept buzzing with sign-in prompts, so she tapped Approve to make it stop. What happened?',
        o: ['The attacker had her password and wore her down with MFA prompts', 'The attacker guessed her password after hundreds of failed sign-ins', 'The attacker copied her phone\'s SIM card and received her text codes', 'The attacker stole her office laptop and signed in with saved details'],
        a: 0, why: 'This is MFA fatigue, also called push bombing. The log shows a correct password each time, so the password was already stolen.',
        no: 'Check the log again. The password was right every time, and the prompts went to Mia\'s own phone.' },
      { k: 'pick', tag: 'Spot the hiding place', q: 'These changes were made in the mailbox today. Which one helps the attacker stay hidden?',
        head: ['Time', 'Change', 'Detail'],
        rows: [['06:44', 'Calendar updated', 'Supplier call moved to 10:00'], ['06:58', 'Folder created', '"Invoices Q3" under Inbox'], ['07:44', 'Inbox rule created', 'If subject has "bank" or "invoice": mark as read, move to RSS Feeds'], ['07:48', 'Signature viewed', 'No change saved']],
        a: 2, why: 'Replies about invoices would skip the inbox and land in a folder nobody opens. That buys time for a payment scam.',
        no: 'Think about what the attacker doesn\'t want Mia to see.' },
      { k: 'choice', tag: 'Contain it', q: 'The attacker is still signed in. What should you do FIRST?',
        o: ['Reset Mia\'s password and ask her to sign in again on her laptop', 'End all of Mia\'s sessions and reset her password and MFA methods', 'Block 198.51.100.77 at the office firewall and watch for new alerts', 'Delete the inbox rule and tell Mia to deny any prompts from now on'],
        a: 1, why: 'Ending the sessions removes the attacker now. The reset stops them coming back. A new password alone may leave an open session working.',
        no: 'That leaves the attacker a way to stay. They have a live session, a stolen password and an approved sign-in.' },
      { k: 'choice', tag: 'Tell the business', q: 'The finance manager asks, "What do I need to know?" Which reply is BEST?',
        o: ['We saw a T1621 event with T1564.008 from a hosting ASN, and the sessions were revoked at 07:58', 'Someone tricked their way into an email account, but IT fixed it, so finance can carry on as normal', 'Someone got into Mia\'s email. They\'re out now. Hold bank detail changes until we check what was sent', 'We think a supplier was hacked. Please stop all payments to every supplier until further notice'],
        a: 2, why: 'It says what happened, where things stand and what finance must do, in plain words. The review of sent mail comes next.',
        no: 'A manager needs plain facts and a clear, proportionate action.' }
    ],
    skills: [['Reading sign-in logs', '1.2'], ['Recognizing MFA fatigue', '1.2'], ['Containing an account takeover', '3.3'], ['Communicating an incident', '4.2']]
  };
  let wfS = null;
  function wfRoot(){
    let r = document.getElementById('wf-root');
    if(!r){ r = document.createElement('div'); r.id = 'wf-root'; r.setAttribute('role', 'dialog'); r.setAttribute('aria-modal', 'true'); r.setAttribute('aria-labelledby', 'wf-h');
      document.body.appendChild(r); r.addEventListener('click', wfClick); }
    return r;
  }
  function wfShow(html, cls){
    const r = wfRoot(); r.className = 'open ' + (cls || ''); r.innerHTML = html; r.scrollTop = 0; document.body.classList.add('wf-open');
    ['sidebar', 'main', 'm-bottomnav', 'm-topbar'].forEach(id => { const e = document.getElementById(id); if(e && e.setAttribute) e.setAttribute('inert', ''); });
    const f = r.querySelector('#wf-h'); if(f && f.focus) f.focus();
  }
  function wfClose(tab){
    const r = document.getElementById('wf-root'); if(r){ r.className = ''; r.innerHTML = ''; } document.body.classList.remove('wf-open');
    ['sidebar', 'main', 'm-bottomnav', 'm-topbar'].forEach(id => { const e = document.getElementById(id); if(e && e.removeAttribute) e.removeAttribute('inert'); });
    wfS = null; if(tab){ try{ switchTab(tab); }catch(e){} }
  }
  function wfTrack(){ if(activeTrack !== 'cysa'){ try{ setActiveTrack('cysa'); }catch(e){} } }
  function wfBrand(){ return '<div class="wf-brand"><img src="icons/icon-192.png" alt="" width="36" height="36"><span><strong>JIRSN CYBERSEC</strong><small>CERTIFICATION ACADEMY</small></span></div>'; }
  function wfHome(){
    const n = (QUESTION_BANKS.cysa || []).length, x = (PRACTICE_FORMS.cysa || []).length;
    wfShow(`<div class="wf-wrap wf-home">${wfBrand()}
      <section class="wf-hero"><p class="wf-k">CompTIA CySA+ practice</p><h1 id="wf-h" tabindex="-1">Don't just memorize it.<br><span>Work the incident.</span></h1>
        <p class="wf-lead">Read the logs, make the call and see why it was right or wrong. Then use lessons and practice exams to get ready for test day.</p>
        <div class="wf-cta"><button type="button" class="wf-btn main" data-wf="mission">Work your first case<small>5 decisions, about 5 minutes</small></button>
        <button type="button" class="wf-btn" data-wf="level">Find my level<small>15 questions, about 15 minutes</small></button></div>
        <button type="button" class="wf-link" data-wf="browse">Skip and choose a certification</button></section>
      <ul class="wf-facts"><li><strong>${n.toLocaleString()}</strong> CySA+ practice questions</li><li><strong>${x}</strong> full practice exams</li><li><strong>No account</strong> needed. Progress stays on this device</li><li><strong>Works offline</strong> after the first visit</li></ul>
      <p class="wf-legal">Independent study app. Not affiliated with or endorsed by CompTIA. CySA+ is a trademark of CompTIA, Inc. Practice questions are not real exam questions.</p></div>`, 'is-home');
  }
  /* ---- mission ---- */
  function wfMissionStart(){ wfS = { m: 'mission', i: -1, first: [], tries: 0, done: false }; wfMission(); }
  function wfBar(i, n, label){ return `<div class="wf-top"><button type="button" class="wf-x" data-wf="home">← Exit</button><span>${escapeHtml(label)}</span></div><div class="wf-prog" role="progressbar" aria-valuemin="0" aria-valuemax="${n}" aria-valuenow="${i}" aria-label="Progress"><i style="width:${Math.round(100 * i / n)}%"></i></div>`; }
  function wfMission(){
    const C = WF_CASE, S = wfS, n = C.steps.length;
    if(S.i < 0){ wfShow(`<div class="wf-wrap wf-card">${wfBar(0, n, 'Your first case')}<img class="wf-art" src="images/sections/soc-1400.webp" alt=""><p class="wf-k">${escapeHtml(C.org)}</p><h1 id="wf-h" tabindex="-1">${escapeHtml(C.title)}</h1><p class="wf-lead">${escapeHtml(C.brief)}</p><p class="wf-note">You'll make five decisions. If one is wrong, you'll get a hint and can try again.</p><button type="button" class="wf-btn main" data-wf="next">Start the case</button></div>`); return; }
    if(S.i >= n){ wfDebrief(); return; }
    const s = C.steps[S.i], ok = S.done;
    const body = s.k === 'pick'
      ? `<div class="wf-log" role="group" aria-label="Log lines">${`<div class="wf-row head" aria-hidden="true" style="--c:${s.head.length}">${s.head.map(x => `<span>${escapeHtml(x)}</span>`).join('')}</div>`}${s.rows.map((r, j) => `<button type="button" class="wf-row${ok && j === s.a ? ' good' : ''}${S.wrong && S.wrong.includes(j) ? ' bad' : ''}" style="--c:${s.head.length}" data-a="${j}"${ok || (S.wrong && S.wrong.includes(j)) ? ' disabled' : ''}>${r.map((x, k) => `<span data-h="${escapeHtml(s.head[k])}">${escapeHtml(x)}</span>`).join('')}</button>`).join('')}</div>`
      : `<div class="wf-opts">${S.order.map(j => `<button type="button" class="wf-opt${ok && j === s.a ? ' good' : ''}${S.wrong && S.wrong.includes(j) ? ' bad' : ''}" data-a="${j}"${ok || (S.wrong && S.wrong.includes(j)) ? ' disabled' : ''}>${escapeHtml(s.o[j])}</button>`).join('')}</div>`;
    const fb = ok ? `<div class="wf-fb good"><strong>${S.first[S.i] ? 'Right first time.' : 'That\'s it.'}</strong> ${escapeHtml(s.why)}</div><button type="button" class="wf-btn main" data-wf="next">${S.i === n - 1 ? 'See the debrief' : 'Next decision'}</button>`
      : S.wrong && S.wrong.length ? `<div class="wf-fb"><strong>Not that one.</strong> ${escapeHtml(s.no)}</div>` : '';
    wfShow(`<div class="wf-wrap wf-card">${wfBar(S.i, n, `Decision ${S.i + 1} of ${n}`)}<p class="wf-k">${escapeHtml(s.tag)}</p><h1 id="wf-h" class="wf-q" tabindex="-1">${escapeHtml(s.q)}</h1>${body}<div aria-live="polite">${fb}</div></div>`);
    if(fb){ const f = document.querySelector('#wf-root .wf-fb'); if(f && f.scrollIntoView) f.scrollIntoView({ block: 'nearest' }); }
  }
  function wfMissionNext(){ const S = wfS; S.i++; S.done = false; S.wrong = []; const s = WF_CASE.steps[S.i]; if(s && s.k === 'choice') S.order = shuffle(s.o.map((_, j) => j)); wfMission(); }
  function wfMissionPick(j){
    const S = wfS, s = WF_CASE.steps[S.i]; if(!s || S.done) return;
    if(S.first[S.i] === undefined) S.first[S.i] = j === s.a;
    if(j === s.a) S.done = true; else S.wrong.push(j);
    wfMission();
  }
  function wfDebrief(){
    const C = WF_CASE, r = wfS.first.filter(Boolean).length, n = C.steps.length;
    wfTrack(); wfSave({ seen: 1, mission: { r, n, ts: Date.now() } }); let xp = 0; try{ xp = progOnce('welcome:mission', 25); }catch(e){}
    wfShow(`<div class="wf-wrap wf-card">${wfBar(n, n, 'Case closed')}<p class="wf-k">After-action report</p><h1 id="wf-h" tabindex="-1">You shut the attacker out.</h1>
      <p class="wf-lead"><strong>${r} of ${n}</strong> right on the first try${xp ? ` · +${xp} XP` : ''}</p>
      <ol class="wf-time"><li><b>07:38</b> A stolen password is used. Mia denies two prompts.</li><li><b>07:41</b> She approves one, and the attacker is in.</li><li><b>07:44</b> A rule hides replies about invoices.</li><li><b>07:58</b> You end the sessions and reset the account.</li><li><b>Next</b> Review sent mail and call any supplier who got new bank details.</li></ol>
      <h2>What you practiced</h2><ul class="wf-skills">${C.skills.map(s => `<li>${escapeHtml(s[0])}<small>CySA+ objective ${s[1]}</small></li>`).join('')}</ul>
      <div class="wf-cta"><button type="button" class="wf-btn main" data-wf="level">Find my level<small>15 questions and a starter plan</small></button><button type="button" class="wf-btn" data-wf="campaign">Try a bigger case<small>Operation Black Feather</small></button></div>
      <button type="button" class="wf-link" data-share="case">Get a card to share</button><br><button type="button" class="wf-link" data-wf="dash">Go to my dashboard</button></div>`);
  }
  /* ---- level check: uses only questions outside the practice exams ---- */
  const WF_MIX = { secops: 5, vulnmgmt: 4, ir_mgmt: 4, reporting: 2 };
  function wfLevelPool(){
    const held = new Set(); (PRACTICE_FORMS.cysa || []).forEach(f => Object.keys(f.mc).forEach(d => f.mc[d].forEach(i => held.add(i))));
    return RAW_CYSA_BANK.filter(q => { const id = q.oid || exposure.qid(q.question); return q.why && q.correct.length === 1 && q.options.length === 4 && q.question.length < 420 && !held.has(id) && !EXPOSURE_SUPPLEMENTAL_SET.has(id); });
  }
  function wfLevelStart(){
    const P = wfLevelPool(), pick = [];
    Object.keys(WF_MIX).forEach(d => { const used = new Set(), c = shuffle(P.filter(q => q.domain === d)), a = [];
      c.forEach(q => { if(a.length < WF_MIX[d] && !used.has(q.obj)){ used.add(q.obj); a.push(q); } }); c.forEach(q => { if(a.length < WF_MIX[d] && !a.includes(q)) a.push(q); }); pick.push(...a); });
    wfS = { m: 'level', i: 0, qs: shuffle(pick).map(q => ({ q, order: shuffle(q.options.map((_, j) => j)), pick: null })) }; wfTrack(); wfLevel();
  }
  function wfLevel(){
    const S = wfS, n = S.qs.length, it = S.qs[S.i], q = it.q;
    wfShow(`<div class="wf-wrap wf-card">${wfBar(S.i, n, `Question ${S.i + 1} of ${n}`)}<p class="wf-k">Find my level</p><h1 id="wf-h" class="wf-q" tabindex="-1">${escapeHtml(q.question)}</h1><div class="wf-opts">${it.order.map(j => `<button type="button" class="wf-opt" data-a="${j}">${escapeHtml(q.options[j])}</button>`).join('')}<button type="button" class="wf-opt idk" data-a="-1">I don't know yet</button></div><p class="wf-note">No timer. You'll see every answer and the reason at the end.</p></div>`);
  }
  function wfLevelPick(j){ const S = wfS, it = S.qs[S.i]; if(!it || it.pick !== null) return; it.pick = j; S.i++; if(S.i < S.qs.length) wfLevel(); else wfLevelResult(); }
  function wfLevelScore(qs){
    const doms = {}; qs.forEach(it => { const d = doms[it.q.domain] || (doms[it.q.domain] = { correct: 0, total: 0 }); d.total++; if(it.pick === it.q.correct[0]) d.correct++; });
    const r = qs.filter(it => it.pick === it.q.correct[0]).length, pct = Math.round(100 * r / qs.length);
    const need = Object.keys(doms).sort((a, b) => (1 - doms[b].correct / doms[b].total) * WF_MIX[b] - (1 - doms[a].correct / doms[a].total) * WF_MIX[a]);
    return { r, n: qs.length, pct, doms, focus: need[0], level: pct < 45 ? 'Starting out' : pct < 75 ? 'Building' : 'Strong base' };
  }
  const WF_LEVEL_TEXT = { 'Starting out': 'Begin with the Academy lessons, then practice each topic in short quizzes.', 'Building': 'You know some of this. Close the gaps by topic, then move to practice exams.', 'Strong base': 'Go to a full practice exam next, and use lessons for the topics you miss.' };
  function wfDom(k){ return String(domainLabelFor('cysa', k) || k).replace(/^\d+\.0\s*/, ''); }
  function wfPlan(R){
    const f = wfDom(R.focus), strong = R.level === 'Strong base';
    return [['Today', `Read the explanations below for the questions you missed.`], ['Day 2', strong ? 'Take Practice Exam 1 to get a fuller picture.' : `Academy: start with a lesson from ${f}.`], ['Day 3', `10-question quiz on ${f}.`], ['Day 4', 'Hands-on: work one alert queue in the SOC Simulator.'], ['Day 5', 'Acronym cards, then your review queue.'], ['Day 6', strong ? `Review the weakest topic from Practice Exam 1.` : `Another ${f} lesson and its assessment.`], ['Day 7', 'Rest, or play a mission in Operation Black Feather.']];
  }
  function wfLevelResult(){
    const S = wfS, R = wfLevelScore(S.qs);
    if(!S.saved){ S.saved = true; S.qs.forEach(it => { try{ evidenceAdd('quiz', 'cysa', it.q.oid || exposure.qid(it.q.question), it.q.obj, it.pick === it.q.correct[0] ? 1 : 0, 0); }catch(e){} });
      try{ recordQuizAttempt(R.r, R.n, R.doms, 'level'); }catch(e){} wfSave({ seen: 1, level: { r: R.r, n: R.n, level: R.level, focus: R.focus, ts: Date.now() } }); }
    wfShow(`<div class="wf-wrap wf-card">${wfBar(R.n, R.n, 'Your result')}<p class="wf-k">Your starting level</p><h1 id="wf-h" tabindex="-1">${R.level}</h1><p class="wf-lead"><strong>${R.r} of ${R.n}</strong> right. ${WF_LEVEL_TEXT[R.level]}</p>
      <div class="wf-doms">${Object.keys(WF_MIX).map(k => { const d = R.doms[k]; return `<div class="wf-dom${k === R.focus && d.correct < d.total ? ' focus' : ''}"><span>${escapeHtml(wfDom(k))}${k === R.focus && d.correct < d.total ? ' <em>Start here</em>' : ''}</span><b>${d.correct}/${d.total}</b><i><u style="width:${Math.round(100 * d.correct / d.total)}%"></u></i></div>`; }).join('')}</div>
      <p class="wf-note">This is a quick, unofficial check. A few questions per topic show where to start, not whether you'd pass.</p>
      <h2>Your first week</h2><ol class="wf-time">${wfPlan(R).map(d => `<li><b>${d[0]}</b> ${escapeHtml(d[1])}</li>`).join('')}</ol>
      <h2>Have an exam date?</h2><div class="wf-date"><label>Exam date<input type="date" id="wf-date"></label><button type="button" class="wf-btn" data-wf="plan">Build my full plan</button></div><p class="wf-note" id="wf-date-msg" aria-live="polite"></p>
      <h2>Answers and reasons</h2><div class="wf-rev">${S.qs.map((it, i) => { const ok = it.pick === it.q.correct[0]; return `<details${ok ? '' : ' class="miss"'}><summary>${ok ? '✓' : '✗'} ${i + 1}. ${escapeHtml(it.q.question.split('\n')[0].slice(0, 110))}${it.q.question.length > 110 ? '…' : ''}</summary><p class="wf-pre">${escapeHtml(it.q.question)}</p>${ok ? '' : `<p>You chose: ${it.pick < 0 ? 'I don\'t know yet' : escapeHtml(it.q.options[it.pick])}</p>`}<p><strong>Answer: ${escapeHtml(it.q.options[it.q.correct[0]])}</strong></p><p>${escapeHtml(it.q.why)}</p></details>`; }).join('')}</div>
      <div class="wf-cta"><button type="button" class="wf-btn main" data-wf="${R.level === 'Strong base' ? 'exam' : 'academy'}">${R.level === 'Strong base' ? 'Open practice exams' : 'Start the first lesson'}</button><button type="button" class="wf-btn" data-wf="dash">Go to my dashboard</button></div></div>`);
  }
  function wfMakePlan(){
    const v = (document.getElementById('wf-date') || {}).value, msg = document.getElementById('wf-date-msg'), t = new Date(); t.setHours(0, 0, 0, 0);
    if(!v || !(new Date(v + 'T00:00:00') > t)){ if(msg) msg.textContent = 'Choose a date after today.'; return; }
    let s = {}; try{ s = JSON.parse(localStorage.getItem(STUDY_PLANNER_KEY) || '{}') || {}; }catch(e){}
    lsSet(STUDY_PLANNER_KEY, JSON.stringify(Object.assign({ daysPerWeek: 5, minutesPerDay: 45, academyPathway: 'classroom' }, s, { cert: 'cysa', examDate: v })));
    try{ const c = document.getElementById('planner-cert-select'), d = document.getElementById('planner-exam-date'); if(c && c.options && c.options.length) c.value = 'cysa'; if(d) d.value = v; }catch(e){}
    wfClose('planner');
  }
  function wfClick(e){
    const b = e.target && e.target.closest ? e.target.closest('[data-wf], [data-a]') : null; if(!b || b.disabled) return;
    if(b.hasAttribute('data-a')){ const j = +b.getAttribute('data-a'); if(wfS && wfS.m === 'mission') wfMissionPick(j); else if(wfS) wfLevelPick(j); return; }
    wfGo(b.getAttribute('data-wf'));
  }
  function wfGo(a){
    if(a === 'home') { wfS = null; wfHome(); }
    else if(a === 'mission') wfMissionStart();
    else if(a === 'next') wfMissionNext();
    else if(a === 'level') wfLevelStart();
    else if(a === 'plan') wfMakePlan();
    else if(a === 'browse'){ wfSave({ seen: 1 }); wfClose(); openTrackGate(); }
    else { wfSave({ seen: 1 }); wfTrack(); wfClose({ dash: 'home', academy: 'academy', exam: 'exam', campaign: 'campaigns' }[a] || 'home'); }
  }
  /* WELCOME_END */
