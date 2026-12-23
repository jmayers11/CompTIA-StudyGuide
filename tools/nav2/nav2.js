  /* NAV2_START: JIRSN CyberSec Academy sidebar. Sections, 64px icon rail with tooltips, certification
     selector, XP footer, Data Management. Tab buttons are moved and restyled, never recreated, so the
     click handlers bound at startup keep working. Everything here is defined lazily (no top-level consts),
     so it is safe to call from code that runs earlier during startup. */
  /* Icons: Lucide (https://lucide.dev), ISC License. Path data embedded so the app stays offline. */
  function navIcon(name, cls){
    const P = navIcon.P || (navIcon.P = {
      'layout-dashboard': '<rect width="7" height="9" x="3" y="3" rx="1"/><rect width="7" height="5" x="14" y="3" rx="1"/><rect width="7" height="9" x="14" y="12" rx="1"/><rect width="7" height="5" x="3" y="16" rx="1"/>',
      'gauge': '<path d="m12 14 4-4"/><path d="M3.34 19a10 10 0 1 1 17.32 0"/>',
      'calendar': '<path d="M8 2v4"/><path d="M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/>',
      'chart-column': '<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>',
      'graduation-cap': '<path d="M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z"/><path d="M22 10v6"/><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"/>',
      'file-text': '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',
      'layers': '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
      'case-sensitive': '<path d="m3 15 4-8 4 8"/><path d="M4 13h6"/><circle cx="18" cy="12" r="3"/><path d="M21 9v6"/>',
      'scan-eye': '<path d="M3 7V5a2 2 0 0 1 2-2h2"/><path d="M17 3h2a2 2 0 0 1 2 2v2"/><path d="M21 17v2a2 2 0 0 1-2 2h-2"/><path d="M7 21H5a2 2 0 0 1-2-2v-2"/><circle cx="12" cy="12" r="1"/><path d="M18.944 12.33a1 1 0 0 0 0-.66 7.5 7.5 0 0 0-13.888 0 1 1 0 0 0 0 .66 7.5 7.5 0 0 0 13.888 0"/>',
      'shield-alert': '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="M12 8v4"/><path d="M12 16h.01"/>',
      'clipboard-check': '<rect width="8" height="4" x="8" y="2" rx="1" ry="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="m9 14 2 2 4-4"/>',
      'circle-help': '<circle cx="12" cy="12" r="10"/><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"/><path d="M12 17h.01"/>',
      'terminal': '<polyline points="4 17 10 11 4 5"/><line x1="12" x2="20" y1="19" y2="19"/>',
      'file-search': '<path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M4.268 21a2 2 0 0 0 1.727 1H18a2 2 0 0 0 2-2V7l-5-5H6a2 2 0 0 0-2 2v3"/><path d="m9 18-1.5-1.5"/><circle cx="5" cy="14" r="3"/>',
      'code': '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>',
      'search': '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
      'monitor': '<rect width="20" height="14" x="2" y="3" rx="2"/><line x1="8" x2="16" y1="21" y2="21"/><line x1="12" x2="12" y1="17" y2="21"/>',
      'crosshair': '<circle cx="12" cy="12" r="10"/><line x1="22" x2="18" y1="12" y2="12"/><line x1="6" x2="2" y1="12" y2="12"/><line x1="12" x2="12" y1="6" y2="2"/><line x1="12" x2="12" y1="22" y2="18"/>',
      'briefcase': '<path d="M16 20V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/><rect width="20" height="14" x="2" y="6" rx="2"/>',
      'scroll-text': '<path d="M15 12h-5"/><path d="M15 8h-5"/><path d="M19 17V5a2 2 0 0 0-2-2H4"/><path d="M8 21h12a2 2 0 0 0 2-2v-1a1 1 0 0 0-1-1H11a1 1 0 0 0-1 1v1a2 2 0 1 1-4 0V5a2 2 0 1 0-4 0v2a1 1 0 0 0 1 1h3"/>',
      'network': '<rect x="16" y="16" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="9" y="2" width="6" height="6" rx="1"/><path d="M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3"/><path d="M12 12V8"/>',
      'binary': '<rect x="14" y="14" width="4" height="6" rx="2"/><rect x="6" y="4" width="4" height="6" rx="2"/><path d="M6 20h4"/><path d="M14 10h4"/><path d="M6 14h2v6"/><path d="M14 4h2v6"/>',
      'rocket': '<path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"/><path d="m12 15-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2z"/><path d="M9 12H4s.55-3.03 2-4c1.62-1.08 5 0 5 0"/><path d="M12 15v5s3.03-.55 4-2c1.08-1.62 0-5 0-5"/>',
      'settings': '<path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/><circle cx="12" cy="12" r="3"/>',
      'palette': '<circle cx="13.5" cy="6.5" r=".5" fill="currentColor"/><circle cx="17.5" cy="10.5" r=".5" fill="currentColor"/><circle cx="8.5" cy="7.5" r=".5" fill="currentColor"/><circle cx="6.5" cy="12.5" r=".5" fill="currentColor"/><path d="M12 2C6.5 2 2 6.5 2 12s4.5 10 10 10c.926 0 1.648-.746 1.648-1.688 0-.437-.18-.835-.437-1.125-.29-.289-.438-.652-.438-1.125a1.64 1.64 0 0 1 1.668-1.668h1.996c3.051 0 5.555-2.503 5.555-5.554C21.965 6.012 17.461 2 12 2z"/>',
      'database': '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5V19A9 3 0 0 0 21 19V5"/><path d="M3 12A9 3 0 0 0 21 12"/>',
      'keyboard': '<path d="M10 8h.01"/><path d="M12 12h.01"/><path d="M14 8h.01"/><path d="M16 12h.01"/><path d="M18 8h.01"/><path d="M6 8h.01"/><path d="M7 16h10"/><path d="M8 12h.01"/><rect width="20" height="16" x="2" y="4" rx="2"/>',
      'compass': '<path d="m16.24 7.76-1.804 5.411a2 2 0 0 1-1.265 1.265L7.76 16.24l1.804-5.411a2 2 0 0 1 1.265-1.265z"/><circle cx="12" cy="12" r="10"/>',
      'chevron-down': '<path d="m6 9 6 6 6-6"/>',
      'chevrons-up-down': '<path d="m7 15 5 5 5-5"/><path d="m7 9 5-5 5 5"/>',
      'panel-left-close': '<rect width="18" height="18" x="3" y="3" rx="2"/><path d="M9 3v18"/><path d="m16 15-3-3 3-3"/>',
      'panel-left-open': '<rect width="18" height="18" x="3" y="3" rx="2"/><path d="M9 3v18"/><path d="m14 9 3 3-3 3"/>',
      'menu': '<line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="6" y2="6"/><line x1="4" x2="20" y1="18" y2="18"/>',
      'x': '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
      'check': '<path d="M20 6 9 17l-5-5"/>',
      'target': '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
      'flag': '<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><line x1="4" x2="4" y1="22" y2="15"/>',
      'circle': '<circle cx="12" cy="12" r="10"/>'
    });
    return `<svg class="${cls || 'nav2-ic'}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">${P[name] || P.circle}</svg>`;
  }
  function nav2Meta(){
    if(nav2Meta.m) return nav2Meta.m;
    return (nav2Meta.m = {
      labels: { home: 'Dashboard', readiness: 'Exam Readiness', planner: 'Study Planner', dashboard: 'Progress Analytics',
        academy: 'Academy', notes: 'Study Notes', flashcards: 'Flashcards', acronyms: 'Acronym Library', recognition: 'Recognition Drills', attacks: 'Attack Comparisons',
        exam: 'Practice Exams', quizzes: 'Practice Quizzes', climastery: 'Command Line Lab', analyst: 'Log Analysis', cmdquery: 'Commands & Queries',
        invest: 'Investigations', soc: 'SOC Simulator', reconops: 'Recon Ops', jobsim: 'Job Simulations',
        cram: 'Cram Sheets', ports: 'Ports & Protocols', careerprep: 'Career Prep', campaigns: 'Operations Campaigns' },
      icons: { home: 'layout-dashboard', readiness: 'gauge', planner: 'calendar', dashboard: 'chart-column',
        academy: 'graduation-cap', notes: 'file-text', flashcards: 'layers', acronyms: 'case-sensitive', recognition: 'scan-eye', attacks: 'shield-alert',
        exam: 'clipboard-check', quizzes: 'circle-help', climastery: 'terminal', analyst: 'file-search', cmdquery: 'code',
        invest: 'search', soc: 'monitor', reconops: 'crosshair', jobsim: 'briefcase',
        cram: 'scroll-text', ports: 'network', careerprep: 'rocket', campaigns: 'flag' },
      sections: [
        ['workspace', 'Workspace', ['home', 'dashboard']],
        ['academy', 'Academy · Learn', ['academy', 'notes', 'flashcards', 'acronyms', 'cram', 'ports', '@binary', 'planner']],
        ['operations', 'Operations · Apply', ['home', 'campaigns', 'soc', 'invest', 'analyst', 'climastery', 'cmdquery', 'recognition', 'reconops', 'jobsim', 'attacks']],
        ['certification', 'Certification · Validate', ['exam', 'quizzes', 'readiness']],
        ['career', 'Career', ['careerprep']]
      ],
      always: ['home', 'cram', 'ports', 'campaigns'],
      acts: [['binary', 'Binary/Decimal Reference', 'binary'], ['settings', 'Settings', 'settings'], ['appearance', 'Appearance', 'palette'],
        ['data', 'Data Management', 'database'], ['shortcuts', 'Keyboard Shortcuts', 'keyboard'], ['tour', 'App Tour', 'compass']],
      certs: { cysa: ['CompTIA CySA+', 'Cybersecurity Analyst · CS0-004', 'CS+'], security_plus: ['CompTIA Security+', 'Security fundamentals · SY0-701', 'S+'],
        network_plus: ['CompTIA Network+', 'Networking · N10-009', 'N+'], securityx: ['CompTIA SecurityX', 'Security architect · CAS-005', 'SX'],
        cloud_plus: ['CompTIA Cloud+', 'Cloud operations · CV0-004', 'C+'], linux_plus: ['CompTIA Linux+', 'Linux administration · XK0-006', 'L+'],
        secai: ['CompTIA SecAI+', 'AI security · CY0-001', 'AI+'] },
      ranks: [[1, 'Recruit'], [5, 'Junior Analyst'], [10, 'SOC Analyst'], [20, 'Threat Hunter'], [30, 'Incident Commander'], [40, 'Redtail Elite']]
    });
  }
  function nav2Load(){
    try{ const r = JSON.parse(localStorage.getItem('cybersec_nav_v1'));
      if(r && typeof r === 'object' && !Array.isArray(r)) return { rail: !!r.rail, closed: Array.isArray(r.closed) ? r.closed.filter(x => typeof x === 'string').slice(0, 20) : ['more'],
        simple: r.simple === true, used: Array.isArray(r.used) ? r.used.filter(x => typeof x === 'string').slice(0, 30) : [] }; }catch(e){}
    return { rail: false, closed: ['more'], simple: false, used: [] };
  }
  function nav2Save(s){ try{ lsSet('cybersec_nav_v1', JSON.stringify({ rail: !!s.rail, closed: s.closed || [], simple: !!s.simple, used: s.used || [] })); }catch(e){} }
  function nav2Rank(level){ let r = 'Recruit'; nav2Meta().ranks.forEach(([min, name]) => { if(level >= min) r = name; }); return r; }
  function nav2CertCode(){ const c = nav2Meta().certs[activeTrack]; return c ? (c[1].split(' · ')[1] || c[0]) : nav2CertShort(); }
  function nav2CertShort(){ const c = nav2Meta().certs[activeTrack]; return c ? c[0].replace(/^CompTIA /, '') : (TRACKS[activeTrack] ? TRACKS[activeTrack].label : ''); }
  /* reusable nav row: an existing tab button gets an icon and a label; an action row is created once */
  function nav2Enhance(btn){
    if(!btn || btn.getAttribute('data-nav2')) return;
    const t = btn.getAttribute('data-tab'), M = nav2Meta();
    const label = M.labels[t] || String(btn.textContent || '').replace(/^[^A-Za-z0-9]+/, '').trim();
    btn.setAttribute('data-nav2', '1');
    if(btn.getAttribute('title')){ btn.setAttribute('data-desc', btn.getAttribute('title')); btn.removeAttribute('title'); }
    btn.setAttribute('data-tip', label);
    btn.classList.add('nav2-item');
    btn.innerHTML = navIcon(M.icons[t] || 'circle') + `<span class="nav2-label">${escapeHtml(label)}</span>`;
  }
  function nav2Acts(){
    if(nav2Acts.a) return nav2Acts.a;
    const a = {};
    nav2Meta().acts.forEach(([act, label, icon]) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'nav2-item nav2-act';
      b.setAttribute('data-act', act); b.setAttribute('data-tip', label); b.innerHTML = navIcon(icon) + `<span class="nav2-label">${escapeHtml(label)}</span>`; a[act] = b; });
    return (nav2Acts.a = a);
  }
  /* Simple menu (new users): the essentials for the chosen certification, plus any other tool the person opens.
     Existing users keep the full menu. The switch is in the menu itself and in Settings. */
  function nav2Essentials(track){
    const extra = { cysa: ['soc'], security_plus: ['jobsim'], network_plus: ['jobsim'], linux_plus: ['climastery'] }[track] || [];
    return [['s-start', 'Start', ['home']], ['s-learn', 'Learn', ['academy', 'notes', 'flashcards']], ['s-practice', 'Practice', ['quizzes'].concat(extra, ['campaigns'])],
      ['s-exams', 'Exams', ['exam']], ['s-progress', 'Progress', ['readiness', 'dashboard']]];
  }
  function nav2SimpleTabs(track){ const t = new Set(); nav2Essentials(track).forEach(x => x[2].forEach(k => t.add(k))); nav2Load().used.forEach(k => t.add(k)); return t; }
  function nav2SetSimple(on){ const st = nav2Load(); st.simple = !!on; nav2Save(st); try{ nav2BuildSections(activeTrack); }catch(e){} try{ mBottomNavSync(currentView); }catch(e){} }
  function nav2BuildSections(track){
    const bar = document.getElementById('tab-bar'); if(!bar || !bar.querySelectorAll) return;
    const M = nav2Meta(), st = nav2Load(), acts = nav2Acts();
    const btns = {}; Array.from(bar.querySelectorAll('.tab-btn')).forEach(b => { const t = b.getAttribute('data-tab'); if(t){ btns[t] = b; nav2Enhance(b); } });
    if(!Object.keys(btns).length) return;
    const lay = (typeof NAV_LAYOUTS !== 'undefined' && track) ? NAV_LAYOUTS[track] : null;
    const rel = new Set(M.always);
    if(lay) lay.forEach(([, ts]) => ts.forEach(t => rel.add(t))); else Object.keys(btns).forEach(t => rel.add(t));
    Array.from(bar.children).forEach(n => n.remove());
    const used = new Set();
    const mk = (id, title, items) => {
      items = items.filter(Boolean); if(!items.length) return;
      const open = !st.closed.includes(id);
      const sec = document.createElement('div'); sec.className = 'nav2-sec'; sec.setAttribute('data-sec', id);
      sec.innerHTML = `<button type="button" class="nav2-sec-head" aria-expanded="${open}" aria-controls="nav2-list-${id}"><span>${escapeHtml(title)}</span>${navIcon('chevron-down')}</button>`;
      const list = document.createElement('div'); list.className = 'nav2-list'; list.id = 'nav2-list-' + id; if(!open) list.hidden = true;
      items.forEach(x => list.appendChild(x)); sec.appendChild(list); bar.appendChild(sec);
    };
    document.body.classList.toggle('nav-simple', st.simple);
    if(st.simple){
      nav2Essentials(track).forEach(([id, title, tabs]) => mk(id, title, tabs.map(t => { if(btns[t] && !used.has(t)){ used.add(t); return btns[t]; } return null; })));
      mk('s-used', 'Tools you\u2019ve opened', st.used.filter(t => btns[t] && !used.has(t)).map(t => { used.add(t); return btns[t]; }));
      const total = Object.keys(btns).length, b = document.createElement('button'); b.type = 'button'; b.className = 'nav2-item nav2-all'; b.setAttribute('data-menu', 'full'); b.setAttribute('data-tip', 'Show all ' + total + ' tools');
      b.innerHTML = navIcon('chevrons-up-down') + `<span class="nav2-label">Show all ${total} tools</span>`;
      mk('s-more', 'More', [b, acts.settings]);
      /* buttons that aren't shown stay in the page, hidden, so search, links and shortcuts can still open them */
      const rest = document.createElement('div'); rest.hidden = true; rest.id = 'nav2-rest'; Object.keys(btns).forEach(t => { if(!used.has(t)) rest.appendChild(btns[t]); }); bar.appendChild(rest);
      nav2Cert(); try{ nav2Sync(typeof currentView !== 'undefined' ? currentView : 'home'); }catch(e){}
      return;
    }
    M.sections.forEach(([id, title, tabs]) => mk(id, title, tabs.map(t => {
      if(t.charAt(0) === '@') return acts[t.slice(1)];
      if(btns[t] && rel.has(t) && !used.has(t)){ used.add(t); return btns[t]; } return null; })));
    mk('more', 'More Tools', Object.keys(btns).filter(t => !used.has(t)).map(t => { used.add(t); return btns[t]; }));
    mk('system', 'System', ['settings', 'appearance', 'data', 'shortcuts', 'tour'].map(a => acts[a]));
    nav2Cert();
    try{ nav2Sync(typeof currentView !== 'undefined' ? currentView : 'home'); }catch(e){}
  }
  function nav2Sync(tab){
    /* simple menu: a tool opened from search or a link joins the menu */
    try{ const st = nav2Load(); if(st.simple && activeTrack && document.querySelector('#nav2-rest .tab-btn[data-tab="' + tab + '"]')){ st.used = st.used.filter(x => x !== tab).concat(tab); nav2Save(st); nav2BuildSections(activeTrack); return; } }catch(e){}
    try{ const tp = document.getElementById('talon-panel'); if(tp && tp.classList.contains('open')) setTimeout(talonRender, 0); }catch(e){}
    try{ jxSync(tab); }catch(e){}
    try{ document.body.classList.toggle('ops-wide', ['home', 'campaigns', 'soc', 'invest', 'analyst', 'recognition', 'reconops', 'jobsim', 'attacks', 'cmdquery', 'climastery', 'dashboard', 'readiness'].includes(tab)); }catch(e){}
    document.querySelectorAll('#tab-bar .tab-btn').forEach(b => { if(b.getAttribute('data-tab') === tab) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current'); });
    const a = document.querySelector('#tab-bar .tab-btn[data-tab="' + tab + '"]');
    const list = a && a.closest ? a.closest('.nav2-list') : null;
    if(list && list.hidden){ list.hidden = false; const h = list.parentNode.querySelector('.nav2-sec-head'); if(h) h.setAttribute('aria-expanded', 'true'); }
    nav2Footer();
  }
  function nav2Cert(){
    const c = nav2Meta().certs[activeTrack];
    const n = document.getElementById('nav2-cert-name'), s = document.getElementById('nav2-cert-sub'), ic = document.querySelector('#nav2-cert-btn .nav2-cert-ic'), b = document.getElementById('nav2-cert-btn');
    if(n) n.textContent = c ? c[0] : (activeTrack && TRACKS[activeTrack] ? TRACKS[activeTrack].label : 'Choose a certification');
    if(s) s.textContent = c ? c[1] : '';
    try{ document.querySelectorAll('.nw-cert').forEach(e => { e.textContent = (c ? c[0] : '') || 'certification'; }); }catch(e){}
    if(ic) ic.textContent = c ? c[2] : '?';
    if(b) b.setAttribute('data-tip', 'Certification: ' + (c ? c[0] : 'not chosen'));
  }
  function nav2CertOpen(open){
    const pop = document.getElementById('nav2-cert-pop'), btn = document.getElementById('nav2-cert-btn'); if(!pop || !btn) return;
    if(open && document.body.classList.contains('nav-rail') && !mIsShell()){ openTrackGate(); return; }
    if(!open){ pop.hidden = true; btn.setAttribute('aria-expanded', 'false'); return; }
    const M = nav2Meta();
    pop.innerHTML = Object.keys(TRACKS).map(k => { const c = M.certs[k] || [TRACKS[k].label, '', TRACKS[k].label.slice(0, 2)]; const sel = k === activeTrack;
      return `<button type="button" class="nav2-cert-opt" role="option" aria-selected="${sel}" data-track="${k}" tabindex="-1"><span class="nav2-cert-ic" aria-hidden="true">${escapeHtml(c[2])}</span><span class="nav2-cert-text"><span class="nav2-cert-name">${escapeHtml(c[0])}</span><span class="nav2-cert-sub">${escapeHtml(c[1])}</span></span>${sel ? navIcon('check') : ''}</button>`; }).join('');
    pop.hidden = false; btn.setAttribute('aria-expanded', 'true');
    const f = pop.querySelector('[aria-selected="true"]') || pop.querySelector('.nav2-cert-opt'); if(f) f.focus();
  }
  function nav2Footer(){
    const el = document.getElementById('nav2-foot'); if(!el || typeof xpState === 'undefined' || !xpState) return;
    const xp = Math.max(0, Number(xpState.xp) || 0), lv = levelFromXp(xp), into = xpIntoLevel(xp), pct = Math.round(into / XP_PER_LEVEL * 100), rank = nav2Rank(lv);
    const rk = typeof progRank === 'function' ? progRank(lv) : null;
    el.innerHTML = `<div class="nav2-lvl${rk ? ' has-badge' : ''}" role="img" aria-label="Level ${lv}, ${escapeHtml(rank)}" data-tip="Level ${lv} · ${escapeHtml(rank)} · ${into}/${XP_PER_LEVEL} XP">${rk ? rankBadgeSvg(rk.tier, 32) + `<span class="nav2-lvl-n">${lv}</span>` : lv}</div>
      <div class="nav2-xp-body"><div class="nav2-xp-top"><span class="nav2-rank"${rk ? ` style="color:${rk.color}"` : ''}>${escapeHtml(rank)}</span><span class="nav2-xp-lv">Level ${lv}</span></div>
      <div class="nav2-xp-bar" role="progressbar" aria-label="XP toward level ${lv + 1}" aria-valuemin="0" aria-valuemax="${XP_PER_LEVEL}" aria-valuenow="${into}"><span style="width:${pct}%"></span></div>
      <div class="nav2-xp-sub">${into} / ${XP_PER_LEVEL} XP · ${xp.toLocaleString()} total</div></div>`;
  }
  function nav2SetRail(on, save){
    document.body.classList.toggle('nav-rail', !!on);
    const b = document.getElementById('nav2-rail-btn');
    if(b){ b.innerHTML = navIcon(on ? 'panel-left-open' : 'panel-left-close'); b.setAttribute('aria-expanded', String(!on)); const l = on ? 'Expand sidebar' : 'Collapse sidebar'; b.setAttribute('aria-label', l); b.setAttribute('data-tip', l); }
    if(save){ const st = nav2Load(); st.rail = !!on; nav2Save(st); }
    nav2Tip(null);
  }
  function nav2Tip(el){
    let t = document.getElementById('nav2-tip');
    if(!el || !document.body.classList.contains('nav-rail') || mIsShell()){ if(t) t.classList.remove('show'); return; }
    if(!t){ t = document.createElement('div'); t.id = 'nav2-tip'; t.setAttribute('role', 'tooltip'); document.body.appendChild(t); }
    t.textContent = el.getAttribute('data-tip') || '';
    const r = el.getBoundingClientRect(); t.style.left = Math.round(r.right + 10) + 'px'; t.style.top = Math.round(r.top + r.height / 2) + 'px';
    t.classList.add('show');
  }
  function nav2StorageKb(){
    let n = 0; try{ for(let i = 0; i < localStorage.length; i++){ const k = localStorage.key(i); if(k && k.indexOf('cybersec_') === 0) n += k.length + String(localStorage.getItem(k) || '').length; } }catch(e){}
    return Math.max(1, Math.round(n * 2 / 1024));
  }
  function dataSheetHtml(){
    const nNotes = (typeof notes !== 'undefined' && Array.isArray(notes)) ? notes.length : 0;
    const row = (t, d, ctl) => `<div class="st-row"><div class="st-l"><div class="st-t">${t}</div>${d ? `<div class="st-d">${d}</div>` : ''}</div><div class="st-c">${ctl}</div></div>`;
    return `<div class="st-panel" role="dialog" aria-modal="true" aria-labelledby="dm-title">
      <div class="st-head"><h2 id="dm-title"><img class="jx-thumb" src="assets/jirsn/cards/data.webp" alt="" width="40" height="40">Data Management</h2><button type="button" class="st-x" id="st-close" aria-label="Close data management">✕</button></div>
      <div class="st-note">Everything is stored in this browser on this device. Back up regularly, and restore the file on another device to move your progress.</div>
      <div class="dm-stats"><div><strong>${nNotes}</strong><span>notes</span></div><div><strong>${nav2StorageKb()} KB</strong><span>saved data</span></div><div><strong>${escapeHtml(nav2CertCode() || 'None')}</strong><span>active track</span></div></div>
      <div class="st-group">Full backup</div>
      ${row('Back up everything', 'Downloads one .json file with your notes, progress, exams, flashcards and settings.', '<button type="button" class="btn st-btn" data-act="backup">Download backup</button>')}
      ${row('Restore from a backup', 'Loads a backup file you saved earlier.', '<button type="button" class="btn st-btn" data-act="restore">Choose file</button>')}
      <div class="st-group">Notes files</div>
      ${row('Export notes', 'Saves all notes as one Markdown (.md) file.', '<button type="button" class="btn st-btn" data-act="export">Export .md</button>')}
      ${row('Import notes', 'Adds notes from a Markdown file exported by this app. Existing notes are kept.', '<button type="button" class="btn st-btn" data-act="import">Import .md</button>')}
      <div class="st-actions"><button type="button" class="btn st-btn" data-act="back">Back to Settings</button></div>
    </div>`;
  }
  function openDataManager(){
    openSettings();
    const ov = document.getElementById('settings-sheet'); if(!ov) return;
    ov.innerHTML = dataSheetHtml();
    const x = document.getElementById('st-close'); if(x && x.focus) x.focus();
  }
  function nav2SetBg(on, save){
    document.body.classList.toggle('bg-image', !!on);
    if(save){ try{ lsSet('cybersec_bg_v1', on ? '1' : '0'); }catch(e){} }
  }
  function nav2ExpandAll(){ document.querySelectorAll('#tab-bar .nav2-list[hidden]').forEach(l => { l.hidden = false; const h = l.parentNode.querySelector('.nav2-sec-head'); if(h) h.setAttribute('aria-expanded', 'true'); }); }
  function nav2DoAct(act){
    if(act === 'settings') openSettings();
    else if(act === 'appearance'){ openSettings(); const g = document.getElementById('st-appearance'); if(g && g.scrollIntoView) g.scrollIntoView({ block: 'start' }); }
    else if(act === 'data') openDataManager();
    else if(act === 'shortcuts') openShortcutsModal();
    else if(act === 'tour'){ if(!mIsShell()) nav2SetRail(false, false); nav2ExpandAll(); const b = document.getElementById('replay-tour-btn'); if(b) b.click(); }
    else if(act === 'binary') openBinaryChart();
    if(act !== 'tour' && mIsShell()) mSetDrawer(false);
  }
  (function nav2Init(){
    const sb = document.getElementById('sidebar'); if(!sb || !document.getElementById('nav2-shell')) return;
    Object.assign(M_TAB_NAMES, nav2Meta().labels);
    const logo = document.querySelector('.nav2-logo');
    if(logo){ const hide = () => { logo.style.display = 'none'; }; logo.addEventListener('error', hide); if(logo.complete && logo.naturalWidth === 0 && logo.getAttribute('src')) hide(); }
    const si = document.querySelector('.nav2-search-ic'); if(si) si.innerHTML = navIcon('search');
    const ch = document.querySelector('.nav2-cert-chev'); if(ch) ch.innerHTML = navIcon('chevrons-up-down');
    const kbd = document.getElementById('nav2-kbd'); try{ if(kbd && /Mac|iPhone|iPad/.test(navigator.platform || '')) kbd.textContent = '⌘K'; }catch(e){}
    const mb = document.getElementById('m-menu-btn'); if(mb) mb.innerHTML = navIcon('menu');
    const ms = document.getElementById('m-settings-btn'); if(ms) ms.innerHTML = navIcon('settings');
    const bnIcons = { home: 'layout-dashboard', academy: 'graduation-cap', quizzes: 'target', exam: 'clipboard-check', readiness: 'gauge' };
    document.querySelectorAll('#m-bottomnav .m-bn').forEach(b => { const i = b.querySelector('.m-bn-i'); const ic = bnIcons[b.getAttribute('data-tab')]; if(i && ic) i.innerHTML = navIcon(ic); });
    nav2SetRail(nav2Load().rail && !mIsShell(), false);
    { let bg = '1'; try{ bg = localStorage.getItem('cybersec_bg_v1') || '1'; }catch(e){} nav2SetBg(bg !== '0', false); }
    sb.addEventListener('click', e => {
      const t = e.target && e.target.closest ? e.target : null; if(!t) return;
      const head = t.closest('.nav2-sec-head');
      if(head){ const list = document.getElementById(head.getAttribute('aria-controls')); if(!list) return; const open = list.hidden; list.hidden = !open; head.setAttribute('aria-expanded', String(open));
        const id = head.parentNode.getAttribute('data-sec'), st = nav2Load(); st.closed = st.closed.filter(x => x !== id); if(!open) st.closed.push(id); nav2Save(st); return; }
      if(t.closest('#nav2-rail-btn')){ nav2SetRail(!document.body.classList.contains('nav-rail'), true); return; }
      if(t.closest('#nav2-cert-btn')){ const pop = document.getElementById('nav2-cert-pop'); nav2CertOpen(!pop || pop.hidden); return; }
      const opt = t.closest('.nav2-cert-opt');
      if(opt){ const k = opt.getAttribute('data-track'); nav2CertOpen(false); if(k && k !== activeTrack) setActiveTrack(k); const b = document.getElementById('nav2-cert-btn'); if(b && b.focus) b.focus(); if(mIsShell()) mSetDrawer(false); return; }
      const mn = t.closest('[data-menu]'); if(mn){ nav2SetSimple(mn.getAttribute('data-menu') !== 'full'); const f = document.querySelector('#tab-bar .nav2-sec-head'); if(f && f.focus) f.focus(); return; }
      const act = t.closest('.nav2-act'); if(act){ nav2DoAct(act.getAttribute('data-act')); }
    });
    sb.addEventListener('keydown', e => {
      const pop = document.getElementById('nav2-cert-pop'); if(!pop || pop.hidden) return;
      const opts = Array.from(pop.querySelectorAll('.nav2-cert-opt')), i = opts.indexOf(document.activeElement);
      if(e.key === 'Escape'){ e.preventDefault(); e.stopPropagation(); nav2CertOpen(false); const b = document.getElementById('nav2-cert-btn'); if(b) b.focus(); }
      else if(e.key === 'ArrowDown' || e.key === 'ArrowUp'){ e.preventDefault(); const n = opts[(i + (e.key === 'ArrowDown' ? 1 : -1) + opts.length) % opts.length]; if(n) n.focus(); }
      else if(e.key === 'Home' || e.key === 'End'){ e.preventDefault(); const n = e.key === 'Home' ? opts[0] : opts[opts.length - 1]; if(n) n.focus(); }
      else if(e.key === 'Tab') nav2CertOpen(false);
    });
    document.addEventListener('click', e => { const pop = document.getElementById('nav2-cert-pop'); if(pop && !pop.hidden && !(e.target.closest && e.target.closest('.nav2-cert'))) nav2CertOpen(false); });
    const tipOf = e => (e.target && e.target.closest) ? e.target.closest('[data-tip]') : null;
    sb.addEventListener('mouseover', e => { const el = tipOf(e); if(el) nav2Tip(el); });
    sb.addEventListener('mouseout', e => { const el = tipOf(e); if(el && !(e.relatedTarget && el.contains(e.relatedTarget))) nav2Tip(null); });
    sb.addEventListener('focusin', e => { const el = tipOf(e); if(el) nav2Tip(el); else nav2Tip(null); });
    sb.addEventListener('focusout', () => nav2Tip(null));
    const sc = document.getElementById('nav2-scroll'); if(sc) sc.addEventListener('scroll', () => nav2Tip(null), { passive: true });
    nav2BuildSections(typeof activeTrack !== 'undefined' ? activeTrack : null);
    nav2Footer();
  })();
  /* NAV2_END */

