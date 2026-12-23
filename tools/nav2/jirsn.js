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
    if(tab === 'flashcards') try{ jxRenderFcDecks(); }catch(e){}
    if(tab === 'notes') try{ jxRenderNoteDomains(); }catch(e){}
    let label = tab; try{ label = nav2Meta().labels[tab] || tab; }catch(e){}
    let sub = P[tab];
    if(tab === 'dashboard'){ try{ const lv = levelFromXp(xpState.xp); sub = `Level ${lv} · ${(xpState.xp || 0).toLocaleString()} XP · ${xpState.currentStreak || 0}-day streak`; }catch(e){} }
    let ctx = ''; const panel = document.getElementById(jxPanelId(tab));
    const norm = t => String(t || '').toLowerCase().replace(/[^a-z]/g, '');
    let h2 = panel && panel.querySelector ? Array.from(panel.children || []).find(n => n.tagName === 'H2') : null;
    if(!h2 && panel && panel.querySelector){ const f = panel.querySelector('h2'); if(f && norm(f.textContent).indexOf(norm(label)) === 0) h2 = f; }
    if(h2){ ctx = (h2.textContent || '').trim(); h2.classList.add('jx-h2-hidden'); }
    if(ctx && ctx.toLowerCase().replace(/[^a-z]/g, '') === label.toLowerCase().replace(/[^a-z]/g, '')) ctx = '';
    let cert = ''; try{ const mc = nav2Meta().certs[activeTrack]; cert = mc ? mc[0] : ''; }catch(e){}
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
    return `${xpState.xp > 0 ? '<div class="jx-share"><button type="button" class="btn" data-share="rank">Share my rank</button></div>' : ''}<section class="jx-kpis">${kpi.map(k => `<article class="jx-kpi"><b>${escapeHtml(k[0])}</b><span>${escapeHtml(k[1])}</span><small>${escapeHtml(k[2])}</small></article>`).join('')}</section>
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
  /* ---- Study Notes: domain chooser (filters the notes list; counts are this track's notes) ---- */
  function jxNoteDomains(){
    const track = (typeof activeTrack !== 'undefined' && activeTrack) || 'network_plus', ck = (TRACKS[track] && TRACKS[track].cert) || track;
    const doms = ((CERTIFICATIONS[ck] || {}).domains || []).map(d => ({ key: d.key, label: d.label }));
    const keys = new Set(doms.map(d => d.key)), list = visibleNotes(), cnt = {}; let other = 0;
    list.forEach(n => { const k = n.examDomain || ''; if(keys.has(k)) cnt[k] = (cnt[k] || 0) + 1; else other++; });
    return { track, total: list.length, doms: doms.map(d => Object.assign(d, { n: cnt[d.key] || 0 })), other };
  }
  function jxNoteFilter(arr){
    const st = jxNoteFilter.s; if(!st || st.track !== activeTrack || !st.dom) return arr;
    const D = jxNoteDomains(), keys = new Set(D.doms.map(d => d.key));
    return st.dom === '_other' ? arr.filter(n => !keys.has(n.examDomain || '')) : arr.filter(n => (n.examDomain || '') === st.dom);
  }
  function jxRenderNoteDomains(){
    const el = document.getElementById('jx-note-domains'); if(!el) return;
    const D = jxNoteDomains(), st = jxNoteFilter.s && jxNoteFilter.s.track === activeTrack ? jxNoteFilter.s.dom : '';
    if(!D.total){ el.innerHTML = ''; return; }
    const card = (k, label, n, sub) => `<button type="button" class="jx-pick${st === k ? ' on' : ''}" data-ndom="${escapeHtml(k)}" aria-pressed="${st === k}"${n || !k ? '' : ' disabled'}><span class="jx-pick-n">${n}</span><span class="jx-pick-t">${escapeHtml(label)}</span><span class="jx-pick-s">${escapeHtml(sub)}</span></button>`;
    el.innerHTML = `<div class="jx-pick-head"><small class="jx-k">Browse by domain</small>${st ? '<button type="button" class="jx-clear" data-ndom="">Show all</button>' : ''}</div>
      <div class="jx-picks">${card('', 'All notes', D.total, 'Every note for this track')}${D.doms.map(d => card(d.key, d.label.replace(/^\d+\.0\s*/, ''), d.n, d.label.match(/^\d+\.0/) ? 'Domain ' + d.label.match(/^\d+/)[0] : 'Domain')).join('')}${D.other ? card('_other', 'Other notes', D.other, 'No domain or another track\'s domain') : ''}</div>`;
    el.querySelectorAll('[data-ndom]').forEach(b => b.addEventListener('click', () => { jxNoteFilter.s = { track: activeTrack, dom: b.getAttribute('data-ndom') }; try{ renderList(); }catch(e){} }));
  }
  /* ---- Flashcards: deck chooser (drives the existing source buttons) ---- */
  function jxFcDecks(){
    const safe = f => { try{ return f(); }catch(e){ return null; } };
    const notesN = safe(() => fcCollectNoteCards().length), bankN = safe(() => fcCollectBankCards().length), recallN = safe(() => fcCollectRecallCards().length), dueN = safe(() => fcCollectDueCards().length);
    let acr = null; safe(() => { const pool = acrPool(acrDefaultSet(), 'all'), m = acrMastery(pool); acr = { n: pool.length, due: m.due, fresh: m.fresh }; });
    return [
      { k: 'terms', t: 'My notes', n: notesN, s: 'Key terms from your notes' },
      { k: 'recall', t: 'Quick Recall', n: recallN, s: 'One-line facts and tool details' },
      { k: 'bank', t: 'Built-in bank', n: bankN, s: 'Objective facts from the question bank' },
      { k: 'due', t: 'Due for review', n: dueN, s: 'Missed or scheduled cards' },
      { k: 'acronyms', t: 'Acronyms', n: acr ? acr.n : null, s: acr ? `${acr.due} due · ${acr.fresh} new` : 'Acronym library', tab: true }
    ];
  }
  function jxRenderFcDecks(){
    const el = document.getElementById('jx-fc-decks'); if(!el) return;
    const cur = (document.getElementById('fc-source-select') || {}).value || 'terms';
    el.innerHTML = `<div class="jx-pick-head"><small class="jx-k">Choose a deck</small></div><div class="jx-picks">${jxFcDecks().map(d => `<button type="button" class="jx-pick${!d.tab && d.k === cur ? ' on' : ''}${d.tab ? ' ext' : ''}" data-deck="${d.k}" aria-pressed="${!d.tab && d.k === cur}"${d.n === 0 && !d.tab && d.k !== cur ? ' disabled' : ''}><span class="jx-pick-n">${d.n === null ? '—' : d.n.toLocaleString()}</span><span class="jx-pick-t">${escapeHtml(d.t)}${d.tab ? ' →' : ''}</span><span class="jx-pick-s">${escapeHtml(d.s)}</span></button>`).join('')}</div>`;
    el.querySelectorAll('[data-deck]').forEach(b => b.addEventListener('click', () => { const k = b.getAttribute('data-deck');
      if(k === 'acronyms'){ try{ switchTab('acronyms'); }catch(e){} return; }
      const sb = document.querySelector('.fc-source-btn[data-value="' + k + '"]'); if(sb) sb.click(); jxRenderFcDecks(); }));
  }
  /* JIRSN_END */
