  /* JIRSN_START: JIRSN redesign page headers (assets/jirsn). One shared header at the top of the main
     area shows the page title, a short subtitle and the page's artwork on the right 30%. Home and
     Operations Campaigns keep their own designs. The panel's original heading is hidden while the
     header is shown (its text is kept as a context line), and the older photo banners are hidden. */
  function jxPages(){
    return jxPages.P || (jxPages.P = {
      dashboard: '', academy: 'Self-paced lessons with checkpoints and assessments', notes: 'Your notes, organised by course and domain',
      flashcards: 'Spaced review of key terms and facts', acronyms: 'Find a term and what it stands for', cram: 'A condensed, printable quick reference',
      ports: 'Common services, ports and protocols', planner: 'Plan your study weeks around your exam date',
      soc: 'Work a shift: triage alerts, write tickets, escalate', invest: 'Multi-stage case files from first alert to final report',
      analyst: 'Read real-style logs and spot what matters', climastery: 'Practise commands in guided terminal labs',
      cmdquery: 'Commands and queries for investigation work', recognition: 'Fast drills for sources, clues and severity',
      reconops: 'Fictional client briefings and reconnaissance exercises', jobsim: 'Step into a security role and make the calls',
      attacks: 'Compare look-alike attacks by their indicators', exam: 'Timed and untimed practice exams',
      quizzes: 'Short practice sets by source and domain', readiness: 'Check your evidence before you book the exam',
      careerprep: 'Build your application, portfolio and interview practice'
    });
  }
  function jxPanelId(tab){ return ({ quizzes: 'quiz-panel' })[tab] || tab + '-panel'; }
  function jxHead(){
    let h = document.getElementById('jx-head');
    if(!h){ const mi = document.getElementById('main-inner'); if(!mi || !mi.insertBefore) return null;
      h = document.createElement('header'); h.id = 'jx-head'; h.className = 'jx-head'; h.hidden = true;
      h.innerHTML = '<div class="jx-txt"><small class="jx-eyebrow"></small><h1 class="jx-title"></h1><p class="jx-sub"></p><p class="jx-ctx"></p></div>';
      mi.insertBefore(h, mi.firstChild); }
    return h;
  }
  function jxSync(tab){
    jxSyncNow(tab); clearTimeout(jxSync.t); jxSync.t = setTimeout(() => jxSyncNow(tab), 250);
  }
  function jxSyncNow(tab){
    const h = jxHead(); if(!h) return;
    document.querySelectorAll('.jx-h2-hidden').forEach(x => x.classList.remove('jx-h2-hidden'));
    const P = jxPages(), on = Object.prototype.hasOwnProperty.call(P, tab);
    document.body.classList.toggle('jx-on', on); h.hidden = !on;
    if(!on) return;
    let label = tab; try{ label = nav2Meta().labels[tab] || tab; }catch(e){}
    let sub = P[tab];
    if(tab === 'dashboard'){ try{ const lv = levelFromXp(xpState.xp); sub = `Level ${lv} · ${(xpState.xp || 0).toLocaleString()} XP · ${xpState.currentStreak || 0}-day streak`; }catch(e){} }
    let ctx = ''; const panel = document.getElementById(jxPanelId(tab));
    const norm = t => String(t || '').toLowerCase().replace(/[^a-z]/g, '');
    let h2 = panel && panel.querySelector ? Array.from(panel.children || []).find(n => n.tagName === 'H2') : null;
    if(!h2 && panel && panel.querySelector){ const f = panel.querySelector('h2'); if(f && norm(f.textContent).indexOf(norm(label)) === 0) h2 = f; }
    if(h2){ ctx = (h2.textContent || '').trim(); h2.classList.add('jx-h2-hidden'); }
    if(ctx && ctx.toLowerCase().replace(/[^a-z]/g, '') === label.toLowerCase().replace(/[^a-z]/g, '')) ctx = '';
    let cert = ''; try{ cert = nav2CertShort(); }catch(e){}
    h.style.backgroundImage = `url('assets/jirsn/headers/${tab}.webp')`;
    h.querySelector('.jx-eyebrow').textContent = 'JIRSN / Certification Academy' + (cert ? ' · ' + cert : '');
    h.querySelector('.jx-title').textContent = label;
    h.querySelector('.jx-sub').textContent = sub;
    const c = h.querySelector('.jx-ctx'); c.textContent = ctx; c.hidden = !ctx;
  }
  /* Recommended practice: open the quiz custom builder with only this domain selected. */
  function jxQuizDomain(key){
    try{ switchTab('quizzes'); }catch(e){ return; }
    setTimeout(() => { try{
      const sel = document.getElementById('quiz-source-select'); if(!sel) return;
      const ck = (TRACKS[activeTrack] && TRACKS[activeTrack].cert) || 'network_plus', doms = ((CERTIFICATIONS[ck] || {}).domains || []).map(d => d.key);
      sel.value = 'custom'; sel.dispatchEvent(new Event('change'));
      if(doms.includes(key)){ quizCustomSelectedDomains = new Set([key]); renderQuizCustomBuilder(); }
      const w = document.getElementById('quiz-custom-source-wrap'); if(w && w.scrollIntoView) w.scrollIntoView({ block: 'start' });
    }catch(e){} }, 80);
  }
  /* Progress Analytics, redesigned top: lifetime KPIs, this week's results by domain, recommended practice. */
  function jxAnalyticsTop(o){
    const digest = o.digest, ck = (TRACKS[activeTrack] && TRACKS[activeTrack].cert) || '', doms = ((CERTIFICATIONS[ck] || {}).domains || []).map(d => d.key);
    const kpi = [[o.totalGraded ? o.overallAccuracy + '%' : '—', 'Overall accuracy', 'Lifetime, all quizzes and exams'],
      [o.examsTaken ? String(o.avgExamScore) : '—', 'Average exam score', 'Unofficial practice estimate'],
      [o.examsTaken ? `${o.examsPassed} / ${o.examsTaken}` : '—', 'Exams passed', 'Practice exams at or above the line'],
      [String(o.reviewQueueCount), 'Questions to review', 'In your spaced review queue']];
    const week = digest.domainList, weak = week[0] || null;
    const bars = week.map((d, i) => `<div class="jx-dom${i === 0 ? ' weak' : ''}"><div class="jx-dom-top"><span>${escapeHtml(d.label)}</span><em>${d.pct}%</em></div><div class="jx-bar"><span style="width:${d.pct}%"></span></div><div class="jx-dom-n">${d.correct} of ${d.total} correct</div></div>`).join('');
    return `<section class="jx-kpis">${kpi.map(k => `<article class="jx-kpi"><b>${escapeHtml(k[0])}</b><span>${escapeHtml(k[1])}</span><small>${escapeHtml(k[2])}</small></article>`).join('')}</section>
      <div class="jx-duo${weak ? '' : ' one'}">
        <article class="jx-card"><small class="jx-k">This week</small><h2 class="jx-h">Accuracy by domain</h2>
          <p class="jx-muted">${digest.sessionsThisWeek} session${digest.sessionsThisWeek === 1 ? '' : 's'} · ${digest.questionsThisWeek} question${digest.questionsThisWeek === 1 ? '' : 's'} in the last 7 days. Lifetime accuracy by domain is further down.</p>
          ${bars || '<p class="jx-empty">No domain results this week yet. A quiz or exam session will show up here.</p>'}</article>
        ${weak ? `<article class="jx-card jx-rec"><small class="jx-k">Recommended practice</small><h2 class="jx-h">${escapeHtml(weak.label)}</h2>
          <p>Your lowest accuracy this week was ${weak.pct}% (${weak.correct} of ${weak.total}). Try a short quiz on this domain, then review the questions you missed.</p>
          <button type="button" class="btn primary jx-go" data-jxdom="${escapeHtml(doms.includes(weak.key) ? weak.key : '')}">Choose a quiz →</button></article>` : ''}
      </div>`;
  }
  function jxWireAnalytics(el){
    if(!el || !el.querySelectorAll) return;
    el.querySelectorAll('[data-jxdom]').forEach(b => b.addEventListener('click', () => { const k = b.getAttribute('data-jxdom'); if(k) jxQuizDomain(k); else { try{ switchTab('quizzes'); }catch(e){} } }));
  }
  /* JIRSN_END */
