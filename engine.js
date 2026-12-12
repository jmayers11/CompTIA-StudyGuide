  /* ACADEMY_START */
  /* JIRSN Cyber Academy (CySA+ CS0-004). A course player with lessons made of slides. Each slide holds
     blocks: text, lists, tables, callouts, interactive SVG diagrams, step-by-step demos, logs, checkpoint
     questions, ordering exercises and a lesson assessment. Progress, bookmarks, personal notes and
     preferences are saved in cybersec_academy_v1. Content data: ACADEMY_MODULES (the planned outline) and
     ACADEMY_LESSONS (lessons that are built). */
  const ACADEMY_KEY = 'cybersec_academy_v1';
  const AC_VERSION = 2;
  const AC_PATHWAYS_CYSA = {
    classroom: { label: 'Classroom', desc: 'Follow the full course in its teaching order.', modules: ['m01','m02','m03','m04','m05','m06','m07','m08','m09','m10','m11','m12','m13','m14','m15','m16','m17','m18','m19','m20'] },
    accelerated: { label: 'Accelerated', desc: 'Prioritize core tools, indicators, vulnerability work, and incident response.', modules: ['m01','m05','m06','m07','m09','m10','m11','m12','m15','m16','m17','m18','m19','m20','m02','m03','m04','m08','m13','m14'] },
    career: { label: 'Career', desc: 'Build practical analyst skills across systems, tools, threat work, and response.', modules: ['m01','m03','m04','m06','m07','m08','m09','m10','m11','m12','m13','m14','m15','m16','m17','m18','m19','m02','m05','m20'] },
    exam: { label: 'Exam cram', desc: 'Review prioritization, response, reporting, and scenario technique first.', modules: ['m20','m11','m12','m15','m17','m18','m19','m06','m09','m10','m13','m14','m16','m01','m02','m03','m04','m05','m07','m08'] }
  };
  const AC_CAPSTONES_CYSA = [
    { id: 'triage', title: 'Credential incident triage', obj: '1.2', brief: 'A simulated employee account shows password failures, one success, and a new inbox rule. Decide what to validate, contain, and communicate.', tasks: [
      { q: 'Which evidence most strongly supports account compromise?', opts: ['Many failures, then a success, then a new inbox rule', 'Many failures from one IP with no later success', 'A success from a new country using the managed laptop', 'A password reset logged by the help desk at 02:00'], ans: 0, why: 'The success after repeated failures and the new rule form a coherent compromise sequence. Failures alone show an attempt; a new location on a managed device and an approved reset each have common benign explanations.' },
      { q: 'What is the best immediate containment step after preserving the sign-in and mailbox evidence?', opts: ['Revoke sessions, reset the password, remove the rule', 'Reset the password and leave existing sessions open', 'Disable the account and delete the mailbox rule log', 'Block the source IP and wait for further activity'], ans: 0, why: 'Revoke access and remove persistence while keeping evidence for scoping. A reset alone leaves tokens valid, deleting logs destroys evidence, and blocking one IP is easy to bypass.' },
      { q: 'What should the handoff to Tier 2 state?', opts: ['Verified facts, times, actions taken and open questions', 'A likely threat actor based on the source IP location', 'Confirmation that no mail was read, pending the audit', 'The final disposition and the analyst who closed it'], ans: 0, why: 'A useful handoff separates verified facts from remaining uncertainty. Attribution from an IP is weak, and claiming no data was read before the audit is premature.' }
    ] },
    { id: 'vuln', title: 'Risk-based vulnerability action plan', obj: '2.3', brief: 'A simulated vulnerability queue mixes an exposed exploited service, a high-severity internal finding, and a scanner result that may be a false positive.', tasks: [
      { q: 'Which item should receive the first validation and mitigation review?', opts: ['A KEV-listed flaw on an internet-facing payment API', 'A CVSS 9.8 flaw on an isolated lab server with no data', 'A CVSS 8.1 flaw on an internal HR server, no exploit', 'The oldest open finding, which is now 200 days overdue'], ans: 0, why: 'Exposure, active exploitation and business impact outrank a higher base score on an isolated host, an internal finding without exploitation, or ticket age.' },
      { q: 'A scanner flags a package, but the vendor says the fix was backported. What should you do?', opts: ['Check the installed package release with credentials', 'Close the finding, since the vendor confirmed the fix', 'Patch to the upstream version to clear the finding', 'Run the public exploit against the server to confirm'], ans: 0, why: 'Backports keep upstream version strings, so verify the installed vendor release. Closing without checking, forcing upstream versions or exploiting production are all inappropriate.' },
      { q: 'Which action plan is most defensible?', opts: ['Owner, fix, dependencies, due date and how to verify', 'CVSS-sorted findings with due dates set by severity', 'A list of affected hosts with the patch to deploy', 'Due dates agreed with owners, with an escalation path'], ans: 0, why: 'A complete plan makes ownership, sequencing, verification and dates explicit. The other options each leave out ownership, dependencies or verification.' }
    ] },
    { id: 'forensics', title: 'Evidence preservation and recovery', obj: '3.3', brief: 'A simulated workstation ran a suspicious script and connected to an external host. The endpoint is still online and may contain volatile evidence.', tasks: [
      { q: 'What is the first response when policy permits live collection?', opts: ['Isolate it with EDR and capture memory before cleanup', 'Shut it down cleanly to protect the disk contents', 'Image the disk first, then capture memory afterwards', 'Delete the script, then capture memory and the disk'], ans: 0, why: 'Network isolation limits risk while preserving volatile memory. Shutting down loses memory, disk is less volatile than memory, and deleting the script destroys evidence.' },
      { q: 'How should a collected disk image be handled?', opts: ['Hash it, log custody, store it securely, work on copies', 'Hash it and store it on the shared case drive for use', 'Log custody and analyze the original image directly', 'Store it securely and hash it after the analysis is done'], ans: 0, why: 'Integrity hashes, an unbroken custody record, secure storage and working copies together make evidence defensible. Each other option skips one of them.' },
      { q: 'When is the host ready for return to service?', opts: ['After rebuild, verified scans and owner approval', 'After the malicious process and files are removed', 'After 24 hours in isolation with no new alerts', 'After a clean antivirus scan and a fresh reboot'], ans: 0, why: 'Release needs eradication or rebuild, verification and approval. Removing known files, waiting or an antivirus scan doesn’t prove persistence is gone.' }
    ] },
    { id: 'reporting', title: 'Executive update and handoff', obj: '4.2', brief: 'A simulated incident affects a customer-facing service. Technical teams have confirmed containment, while the data-access review is still underway.', tasks: [
      { q: 'Which opening best fits an executive update?', opts: ['Impact, containment status and what is still unknown', 'The attack timeline with technique IDs for each step', 'Confirmation that no data was taken, pending review', 'A summary of every alert the SOC raised this week'], ans: 0, why: 'Executives need a concise, evidence-based status with clear limits on what is known. Technique IDs are for technical readers, and an early claim that no data was taken may be wrong.' },
      { q: 'Who should approve external and regulator communications?', opts: ['Legal and leadership, under the communication plan', 'The incident commander, once containment is done', 'The privacy officer, acting on their own authority', 'The PR team, after the technical lead signs off'], ans: 0, why: 'External notices go through legal and leadership as the plan defines. The IC, privacy and PR contribute, but don’t approve alone.' },
      { q: 'Which metric pair best helps review detection and response?', opts: ['Mean time to detect and mean time to respond', 'Total alerts and mean time to close tickets', 'False positive rate and analysts per shift', 'Mean time to remediate and tickets closed'], ans: 0, why: 'MTTD and MTTR measure detection and response directly. The other pairs mix workload, staffing or closure counts with timing.' }
    ] }
  ];
  const AC_OBJ_OFFICIAL_CYSA = { '1.1': 'Explain system and network architecture concepts in security operations', '1.2': 'Analyze indicators of potential malicious activity', '1.3': 'Use tools to determine malicious activity', '1.4': 'Explain threat intelligence and threat-hunting concepts', '1.5': 'Describe efficiency and process improvement in security operations', '1.6': 'Summarize concepts related to the use of AI in security operations', '2.1': 'Implement the appropriate vulnerability scanning method', '2.2': 'Analyze output from vulnerability assessment tools', '2.3': 'Prioritize and mitigate vulnerabilities', '2.4': 'Explain concepts related to control types, risks, and vulnerability management', '3.1': 'Summarize concepts related to attack methodology frameworks', '3.2': 'Outline the incident response process', '3.3': 'Implement incident response techniques', '4.1': 'Explain vulnerability management reporting and communication', '4.2': 'Describe security operations, incident response reporting, and communication' };
  const AC_CALLOUTS = { must: ['MUST KNOW', '🔑'], exam: ['EXAM FOCUS', '🎯'], tip: ['ANALYST TIP', '🛠️'], mistake: ['COMMON MISTAKE', '⚠️'], remember: ['REMEMBER', '📌'], compare: ['COMPARE', '⚖️'], real: ['REAL-WORLD APPLICATION', '🌐'], cmd: ['COMMAND TO KNOW', '⌨️'], pbq: ['PBQ PREPARATION', '🧩'], warn: ['SECURITY WARNING', '🛑'] };
  /* Multi-course: the active course follows the active track. CySA+ is the default and keeps its pathways,
     capstones and objective registry; other courses get a single Classroom pathway. Progress for every course
     lives in the same store, keyed by lesson id (ids are unique across courses). */
  let AC_PATHWAYS = AC_PATHWAYS_CYSA, AC_CAPSTONES = AC_CAPSTONES_CYSA, AC_OBJ_OFFICIAL = AC_OBJ_OFFICIAL_CYSA, acCourseKey = 'cysa';
  function acCourseForTrack(track){ return ACADEMY_COURSES[track] ? track : (!track || track === 'cysa' ? 'cysa' : null); }
  function acUseCourse(key){
    if(!ACADEMY_COURSES[key]) key = 'cysa';
    const C = ACADEMY_COURSES[key]; acCourseKey = key; ACADEMY_MODULES = C.modules; ACADEMY_LESSONS = C.lessons;
    if(key === 'cysa'){ AC_PATHWAYS = AC_PATHWAYS_CYSA; AC_CAPSTONES = AC_CAPSTONES_CYSA; AC_OBJ_OFFICIAL = AC_OBJ_OFFICIAL_CYSA; }
    else { AC_PATHWAYS = { classroom: { label: 'Classroom', desc: 'Follow the full course in its teaching order.', modules: C.modules.map(m => m.id) } }; AC_CAPSTONES = []; AC_OBJ_OFFICIAL = C.objs || {}; }
    try{ const h = document.getElementById('academy-heading'), i = document.getElementById('academy-intro'); if(h) h.textContent = '🎓 ' + (C.brand || C.title); if(i) i.textContent = C.intro || ''; }catch(e){}
  }
  const AC_PASS = 0.8;
  const ac = { view: 'home', lesson: null, slide: 0, showNotes: false, showThumbs: false, showMine: false, demo: {}, checkVar: {}, checkState: {}, orderState: {}, assessState: {}, capstone: null, capstonePicks: {}, filter: '', query: '', full: false };
  function acLoad(){
    try{ const d = JSON.parse(localStorage.getItem(ACADEMY_KEY) || 'null'); if(d && typeof d === 'object' && !Array.isArray(d)){ d.lessons = (d.lessons && typeof d.lessons === 'object' && !Array.isArray(d.lessons)) ? d.lessons : {}; d.bookmarks = Array.isArray(d.bookmarks) ? d.bookmarks.filter(b => b && typeof b.l === 'string' && typeof b.s === 'number') : []; d.notes = (d.notes && typeof d.notes === 'object' && !Array.isArray(d.notes)) ? d.notes : {}; d.prefs = (d.prefs && typeof d.prefs === 'object' && !Array.isArray(d.prefs)) ? d.prefs : {}; if(!Number.isInteger(d.v) || d.v < 1) d.v = 1; if(d.v < 2){ d.capstones = {}; d.v = 2; } d.capstones = (d.capstones && typeof d.capstones === 'object' && !Array.isArray(d.capstones)) ? d.capstones : {}; if(!AC_PATHWAYS[d.prefs.pathway]) d.prefs.pathway = 'classroom'; d.v = Math.max(AC_VERSION, d.v); return d; } }catch(e){}
    return { v: AC_VERSION, lessons: {}, bookmarks: [], notes: {}, prefs: { pathway: 'classroom' }, capstones: {} };
  }
  let acData = acLoad();
  function acSave(){ try{ lsSet(ACADEMY_KEY, JSON.stringify(acData)); }catch(e){} }
  function acLessonById(id){ return ACADEMY_LESSONS.find(l => l.id === id) || null; }
  function acRec(id){ const r = acData.lessons[id] || (acData.lessons[id] = { slide: 0, seen: [], checks: {}, assess: null }); if(!Array.isArray(r.seen)) r.seen = []; if(!r.checks || typeof r.checks !== 'object') r.checks = {}; return r; }
  function acReducedMotion(){ try{ if(acData.prefs.motion === 'reduce') return true; if(acData.prefs.motion === 'full') return false; return !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches); }catch(e){ return false; } }
  function acLessonStatus(l){
    const r = acData.lessons[l.id]; if(!r || !r.seen || !r.seen.length) return { k: 'notstarted', label: 'Not started' };
    const checks = Object.values(r.checks || {}).reduce((n, x) => n + (x && x.tries || 0), 0), a = r.assess || {};
    const old = a.ts && Date.now() - a.ts > 30 * 864e5;
    if(a.best >= AC_PASS && a.last < 0.65) return { k: 'review', label: 'Review required: recent result fell below 65%' };
    if(a.best >= AC_PASS && old) return { k: 'review', label: 'Review required: last assessment was over 30 days ago' };
    if(a.best >= 0.9 && a.tries >= 2) return { k: 'mastered', label: `Mastered (best ${Math.round(a.best * 100)}%)` };
    if(a.best >= AC_PASS) return { k: 'proficient', label: `Proficient (best ${Math.round(a.best * 100)}%)` };
    if(checks || a.tries) return { k: 'practicing', label: `Practicing (${checks} checkpoint attempts)` };
    if(r.seen.length > 1) return { k: 'learning', label: `Learning: ${r.seen.length} of ${l.slides.length} slides` };
    return { k: 'introduced', label: 'Introduced' };
  }
  function acPathwayModules(){ const p = AC_PATHWAYS[acData.prefs.pathway] || AC_PATHWAYS.classroom; return p.modules.map(id => ACADEMY_MODULES.find(m => m.id === id)).filter(Boolean); }
  function acNextLesson(){
    const modules = acPathwayModules();
    for(const m of modules){ for(let i = 0; i < m.lessons.length; i++){ const l = ACADEMY_LESSONS.find(x => x.module === m.id && x.n === i + 1); if(l && !['proficient','mastered'].includes(acLessonStatus(l).k)) return l; } }
    return ACADEMY_LESSONS.find(l => acLessonStatus(l).k === 'review') || null;
  }
  /* plain text of a slide, used for search, narration and summaries */
  function acBlockText(b){
    if(!b) return '';
    if(b.t === 'p') return b.x; if(b.t === 'ul') return b.x.join('. ');
    if(b.t === 'callout') return (AC_CALLOUTS[b.k] || [''])[0] + ': ' + b.x;
    if(b.t === 'table') return [b.head.join(', ')].concat(b.rows.map(r => r.join(', '))).join('. ');
    if(b.t === 'svg') return Object.keys(b.parts || {}).map(k => b.parts[k]).join(' ');
    if(b.t === 'demo') return b.steps.map(s => s.title + ': ' + s.x).join(' ');
    if(b.t === 'log') return b.lines.join(' ');
    if(b.t === 'check') return b.q; if(b.t === 'order') return b.prompt + ' ' + b.items.join('. ');
    if(b.t === 'assess') return b.items.map(i => i.q).join(' ');
    return '';
  }
  function acSlideText(s){ return s.title + '. ' + s.blocks.map(acBlockText).join(' '); }
  function acCalloutHtml(b){ const c = AC_CALLOUTS[b.k] || ['NOTE', '•']; return `<div class="ac-callout ac-c-${escapeHtml(b.k)}"><div class="ac-c-head">${c[1]} ${c[0]}</div><div>${escapeHtml(b.x)}</div>${b.why ? `<div class="ac-c-why"><strong>Why it matters:</strong> ${escapeHtml(b.why)}</div>` : ''}</div>`; }
  function acBlockHtml(b, si, bi){
    const key = si + '-' + bi;
    if(b.t === 'p') return `<p class="ac-p">${escapeHtml(b.x)}</p>`;
    if(b.t === 'ul') return `<ul class="ac-ul">${b.x.map(x => `<li>${escapeHtml(x)}</li>`).join('')}</ul>`;
    if(b.t === 'callout') return acCalloutHtml(b);
    if(b.t === 'table') return `<div class="ac-tablewrap"><table class="ac-table"><thead><tr>${b.head.map(h => `<th>${escapeHtml(h)}</th>`).join('')}</tr></thead><tbody>${b.rows.map(r => `<tr>${r.map(c => `<td>${escapeHtml(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
    if(b.t === 'log') return `<pre class="ac-log">${b.lines.map(escapeHtml).join('\n')}</pre>`;
    if(b.t === 'svg') return `<div class="ac-diagram" data-key="${key}">${b.svg}<div class="ac-part-info" aria-live="polite">Tap or select a box in the diagram to learn about it.</div></div>`;
    if(b.t === 'demo'){
      const n = ac.demo[key] || 1;
      return `<div class="ac-demo" data-key="${key}">${b.steps.slice(0, n).map((s, i) => `<div class="ac-demo-step${i === n - 1 && !acReducedMotion() ? ' ac-anim' : ''}"><div class="ac-demo-num">${i + 1}</div><div><strong>${escapeHtml(s.title)}</strong><div>${escapeHtml(s.x)}</div></div></div>`).join('')}
        <div class="ac-row">${n < b.steps.length ? `<button type="button" class="btn primary ac-demo-next">Next step (${n}/${b.steps.length})</button><button type="button" class="btn ac-demo-all">Show all</button>` : `<button type="button" class="btn ac-demo-reset">Replay</button>`}</div></div>`;
    }
    if(b.t === 'check') return acCheckHtml(b, key);
    if(b.t === 'order') return acOrderHtml(b, key);
    if(b.t === 'assess') return acAssessHtml(b, key);
    return '';
  }
  function acCheckVariant(b, key){ const v = ac.checkVar[key] || 0; return v === 0 ? b : Object.assign({ hint: b.hint }, b.variants[v - 1]); }
  function acCheckHtml(b, key){
    const v = acCheckVariant(b, key), st = ac.checkState[key];
    return `<div class="ac-check" data-key="${key}"><div class="ac-q">${escapeHtml(v.q)}</div>
      <div class="ac-opts">${qaDisplayOrder('ac:' + key + ':' + (ac.checkVar[key] || 0), v.opts.length).map((i, pos) => { const o = v.opts[i]; let cls = ''; if(st){ if(i === v.ans) cls = ' fb-correct'; else if(i === st.pick) cls = ' fb-incorrect'; } return `<button type="button" class="exam-option-btn ac-opt${cls}" data-i="${i}" ${st ? 'disabled' : ''}><span class="opt-letter">${String.fromCharCode(65 + pos)}</span><span class="opt-text">${escapeHtml(o)}</span></button>`; }).join('')}</div>
      ${st ? `<div class="answer-feedback ${st.pick === v.ans ? 'fb-correct' : 'fb-incorrect'}" style="display:block;"><strong>${st.pick === v.ans ? 'Correct.' : 'Not quite.'}</strong><ul>${qaDisplayOrder('ac:' + key + ':' + (ac.checkVar[key] || 0), v.opts.length).map((i, pos) => `<li><strong>${String.fromCharCode(65 + pos)}.</strong> ${escapeHtml(v.why[i])}</li>`).join('')}</ul></div>` : ''}
      <div class="ac-row">${!st && v.hint ? `<button type="button" class="btn ac-hint">💡 Hint</button>` : ''}${st && b.variants && b.variants.length ? `<button type="button" class="btn ac-variant">🔁 Try another scenario</button>` : ''}${st ? `<button type="button" class="btn ac-retry">Retry</button>` : ''}</div>
      <div class="ac-hint-box" style="display:none;">${escapeHtml(v.hint || '')}</div></div>`;
  }
  function acOrderStart(b){ const n = b.items.length; const o = b.items.map((x, i) => i); for(let i = 0; i < n; i++){ const j = (i * 3 + 1) % n; const t = o[i]; o[i] = o[j]; o[j] = t; } if(o.every((x, i) => x === b.ans[i])) o.reverse(); return o; }
  function acOrderHtml(b, key){
    const st = ac.orderState[key] || (ac.orderState[key] = { order: acOrderStart(b), done: false });
    const right = st.done ? st.order.filter((x, i) => x === b.ans[i]).length : 0;
    return `<div class="ac-order" data-key="${key}"><div class="ac-q">${escapeHtml(b.prompt)}</div><ol class="ac-olist">${st.order.map((it, pos) => `<li class="${st.done ? (it === b.ans[pos] ? 'fb-correct' : 'fb-incorrect') : ''}"><span>${escapeHtml(b.items[it])}</span>${st.done ? '' : `<span class="ac-mv"><button type="button" class="btn ac-up" data-p="${pos}" aria-label="Move up" ${pos === 0 ? 'disabled' : ''}>▲</button><button type="button" class="btn ac-down" data-p="${pos}" aria-label="Move down" ${pos === st.order.length - 1 ? 'disabled' : ''}>▼</button></span>`}</li>`).join('')}</ol>
      ${st.done ? `<div class="answer-feedback ${right === b.items.length ? 'fb-correct' : 'fb-incorrect'}" style="display:block;"><strong>${right} of ${b.items.length} in the right position.</strong> Correct order: ${b.ans.map((i, n) => `${n + 1}. ${escapeHtml(b.items[i])}`).join('; ')}.<div style="margin-top:6px;">${escapeHtml(b.why)}</div></div>` : ''}
      <div class="ac-row">${st.done ? `<button type="button" class="btn ac-oretry">Try again</button>` : `<button type="button" class="btn primary ac-ocheck">Check order</button>${b.hint ? `<button type="button" class="btn ac-hint">💡 Hint</button>` : ''}`}</div><div class="ac-hint-box" style="display:none;">${escapeHtml(b.hint || '')}</div></div>`;
  }
  function acAssessHtml(b, key){
    const st = ac.assessState[key] || (ac.assessState[key] = { picks: {}, done: false });
    const r = acRec(ac.lesson.id);
    const score = st.done ? b.items.filter((it, i) => st.picks[i] === it.ans).length : 0;
    return `<div class="ac-assess" data-key="${key}">${r.assess ? `<div class="qz-pool-info" style="margin-top:0;">Best score so far: ${Math.round(r.assess.best * 100)}% (${r.assess.tries} attempt${r.assess.tries === 1 ? '' : 's'}). ${Math.round(AC_PASS * 100)}% passes.</div>` : `<div class="qz-pool-info" style="margin-top:0;">${b.items.length} questions. ${Math.round(AC_PASS * 100)}% or higher passes the lesson.</div>`}
      ${b.items.map((it, i) => `<div class="ac-aq"><div class="ac-q">${i + 1}. ${escapeHtml(it.q)}</div><div class="ac-opts">${((st.ord = st.ord || {})[i] = st.ord[i] || shuffle(it.opts.map((_, k) => k))).map((j, pos) => { const o = it.opts[j]; let cls = st.picks[i] === j ? ' selected' : ''; if(st.done){ if(j === it.ans) cls = ' fb-correct'; else if(st.picks[i] === j) cls = ' fb-incorrect'; } return `<button type="button" class="exam-option-btn ac-aopt${cls}" data-q="${i}" data-i="${j}" ${st.done ? 'disabled' : ''}><span class="opt-letter">${String.fromCharCode(65 + pos)}</span><span class="opt-text">${escapeHtml(o)}</span></button>`; }).join('')}</div>${st.done ? `<div class="pq-name">${st.picks[i] === it.ans ? '✓' : '✗'} ${escapeHtml(it.why)}</div>` : ''}</div>`).join('')}
      ${st.done ? `<div class="answer-feedback ${score / b.items.length >= AC_PASS ? 'fb-correct' : 'fb-incorrect'}" style="display:block;"><strong>${score} of ${b.items.length} (${Math.round(100 * score / b.items.length)}%).</strong> ${score / b.items.length >= AC_PASS ? 'Lesson passed.' : 'Review the slides for the questions you missed, then retake.'}</div><div class="ac-row"><button type="button" class="btn ac-aretry">Retake</button></div>` : `<div class="ac-row"><button type="button" class="btn primary ac-asubmit">Submit assessment</button></div>`}</div>`;
  }
  function acStopSpeech(){ try{ if(window.speechSynthesis) window.speechSynthesis.cancel(); }catch(e){} }
  function acSpeak(){
    const l = ac.lesson; if(!l) return;
    if(!('speechSynthesis' in window) || typeof SpeechSynthesisUtterance === 'undefined'){ showToast('Narration isn\'t available in this browser.'); return; }
    acStopSpeech();
    const u = new SpeechSynthesisUtterance(acSlideText(l.slides[ac.slide])); u.rate = parseFloat(acData.prefs.rate) || 1; window.speechSynthesis.speak(u);
  }
  function acGo(n){
    const l = ac.lesson; if(!l) return;
    acStopSpeech();
    ac.slide = Math.max(0, Math.min(l.slides.length - 1, n));
    const r = acRec(l.id); r.slide = ac.slide; if(!r.seen.includes(l.slides[ac.slide].id)) r.seen.push(l.slides[ac.slide].id); r.ts = Date.now(); acSave();
    renderAcademy();
    try{ const sl = document.getElementById('ac-player'); if(sl && sl.scrollIntoView) sl.scrollIntoView({ block: 'start' }); }catch(e){}
    if(acData.prefs.autoNarrate) acSpeak();
  }
  function acOpen(id, slide){
    const l = acLessonById(id); if(!l) return;
    ac.lesson = l; ac.view = 'player'; ac.checkState = {}; ac.orderState = {}; ac.assessState = {}; ac.demo = {}; ac.checkVar = {};
    const r = acRec(id); acGo(typeof slide === 'number' && !isNaN(slide) ? slide : (r.slide || 0));
  }
  function acSummaryMarkdown(l){
    const lines = [`# ${l.title}`, '', `JIRSN Cyber Academy, CySA+ CS0-004, objective ${l.obj.join(', ')}. Original study material, not CompTIA content.`, ''];
    l.slides.forEach(s => {
      lines.push(`## ${s.title}`, '');
      s.blocks.forEach(b => {
        if(b.t === 'p') lines.push(b.x, '');
        else if(b.t === 'ul'){ b.x.forEach(x => lines.push('- ' + x)); lines.push(''); }
        else if(b.t === 'callout') lines.push(`> **${(AC_CALLOUTS[b.k] || ['NOTE'])[0]}:** ${b.x}`, '');
        else if(b.t === 'table'){ lines.push('| ' + b.head.join(' | ') + ' |', '|' + b.head.map(() => '---').join('|') + '|'); b.rows.forEach(r => lines.push('| ' + r.join(' | ') + ' |')); lines.push(''); }
        else if(b.t === 'log'){ lines.push('```'); b.lines.forEach(x => lines.push(x)); lines.push('```', ''); }
        else if(b.t === 'demo'){ b.steps.forEach((x, i) => lines.push(`${i + 1}. **${x.title}:** ${x.x}`)); lines.push(''); }
        else if(b.t === 'svg'){ Object.keys(b.parts).forEach(k => lines.push('- ' + b.parts[k])); lines.push(''); }
      });
      const mine = acData.notes[l.id + '#' + s.id]; if(mine) lines.push(`*My note:* ${mine}`, '');
    });
    if(l.sources){ lines.push('## Sources'); l.sources.forEach(x => lines.push('- ' + x)); }
    return lines.join('\n');
  }
  function acDownload(name, text, type){
    try{ const blob = new Blob([text], { type: type || 'text/markdown' }); const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click(); setTimeout(() => { try{ URL.revokeObjectURL(a.href); a.remove(); }catch(e){} }, 500); }catch(e){ showToast('Download failed in this browser.'); }
  }
  function acPrintHtml(l){
    return `<h1>${escapeHtml(l.title)}</h1><p>JIRSN Cyber Academy · CySA+ CS0-004 · objective ${escapeHtml(l.obj.join(', '))}</p>` + l.slides.map((s, si) => `<section><h2>${si + 1}. ${escapeHtml(s.title)}</h2>${s.blocks.filter(b => !['check', 'order', 'assess'].includes(b.t)).map((b, bi) => b.t === 'svg' ? `<ul>${Object.keys(b.parts).map(k => `<li>${escapeHtml(b.parts[k])}</li>`).join('')}</ul>` : b.t === 'demo' ? `<ol>${b.steps.map(x => `<li><strong>${escapeHtml(x.title)}:</strong> ${escapeHtml(x.x)}</li>`).join('')}</ol>` : acBlockHtml(b, si, bi)).join('')}</section>`).join('');
  }
  function acPrint(l){
    let box = document.getElementById('ac-print'); if(!box){ box = document.createElement('div'); box.id = 'ac-print'; document.body.appendChild(box); }
    box.innerHTML = acPrintHtml(l);
    document.body.classList.add('ac-printing');
    const done = () => { document.body.classList.remove('ac-printing'); window.removeEventListener('afterprint', done); };
    window.addEventListener('afterprint', done);
    try{ window.print(); }catch(e){} setTimeout(done, 60000);
  }
  function acAllCallouts(){ const out = []; ACADEMY_LESSONS.forEach(l => l.slides.forEach((s, si) => s.blocks.forEach(b => { if(b.t === 'callout') out.push({ l, si, b }); }))); return out; }
  function acSearch(q){
    q = String(q || '').trim().toLowerCase(); if(q.length < 2) return [];
    const out = []; ACADEMY_LESSONS.forEach(l => l.slides.forEach((s, si) => { const t = acSlideText(s); const i = t.toLowerCase().indexOf(q); if(i !== -1) out.push({ l, si, s, snip: t.slice(Math.max(0, i - 50), i + q.length + 70) }); }));
    return out;
  }
  /* machine-readable objective registry, built from the app's own data */
  function academyRegistry(){
    let rd = null; try{ rd = objectiveReadinessData(); }catch(e){}
    const status = {}; try{ (rd && rd.list || []).forEach(o => { status[o.obj] = o.status; }); }catch(e){}
    const cnt = (arr, f) => { try{ return arr.filter(f).length; }catch(e){ return 0; } };
    return { version: 1, exam: 'CompTIA CySA+ CS0-004 (V4)', source: 'Objective titles and domain weights verified on comptia.org (CySA+ V4 page) on 2026-12-01. Subobjective bullets come from the CS0-004 objectives document v2.0, as used for COVERAGE_MATRIX.md; the labels here are short paraphrases.',
      domains: CYSA_DOMAINS.map(d => ({ id: d.label.split(' ')[0], key: d.key, name: d.label.replace(/^\d\.\d\s+/, ''), weight: d.weight,
        objectives: Object.keys(AC_OBJ_OFFICIAL).filter(o => o[0] === d.label[0]).map(o => ({ id: o, description: AC_OBJ_OFFICIAL[o],
          subobjectives: COVERAGE_CONCEPTS.filter(c => c[0] === o).map(c => ({ name: c[1], lessons: ACADEMY_LESSONS.filter(l => (l.subs || []).includes(c[1])).map(l => l.id) })),
          lessons: { built: ACADEMY_LESSONS.filter(l => l.obj.includes(o)).map(l => l.id), planned: ACADEMY_MODULES.filter(m => m.objs.includes(o)).reduce((a, m) => a + m.lessons.length, 0) },
          assessments: { mc: cnt(RAW_CYSA_BANK, q => q.obj === o), pbq: cnt(PBQ_BANK, p => p.cert === 'cysa' && p.obj === o), drills: cnt(ATC_DRILLS, x => x.obj === o), investigations: cnt(INVESTIGATIONS, v => (v.objs || []).includes(o)) },
          mastery: status[o] || 'nodata' })) })) };
  }
  function acRegistryHtml(){
    const R = academyRegistry(), S = { nodata: 'Not enough data', weak: 'Needs work', developing: 'Developing', strong: 'Strong' };
    return `<div class="qz-pool-info" style="margin-top:0;">${escapeHtml(R.source)}</div><div class="ac-row"><button type="button" class="btn" id="ac-reg-dl">⬇ Download registry (.json)</button></div>
      ${R.domains.map(d => `<div class="qz-config-label">${escapeHtml(d.id)} ${escapeHtml(d.name)} · ${Math.round(d.weight * 100)}%</div><div class="exposure-table-wrap"><table class="exposure-table"><thead><tr><th>Objective</th><th>Subobjectives</th><th>Lessons built / planned</th><th>Practice items (MC · PBQ · drills · cases)</th><th>Your status</th></tr></thead><tbody>
      ${d.objectives.map(o => `<tr><td><strong>${o.id}</strong> ${escapeHtml(o.description)}</td><td>${o.subobjectives.length} (${o.subobjectives.filter(s => s.lessons.length).length} taught)</td><td>${o.lessons.built.length} / ${o.lessons.planned}</td><td>${o.assessments.mc} · ${o.assessments.pbq} · ${o.assessments.drills} · ${o.assessments.investigations}</td><td>${S[o.mastery] || escapeHtml(o.mastery)}</td></tr>`).join('')}</tbody></table></div>`).join('')}`;
  }
  function acHomeHtml(){
    const built = ACADEMY_LESSONS.length, planned = ACADEMY_MODULES.reduce((a, m) => a + m.lessons.length, 0);
    const bm = acData.bookmarks.filter(b => acLessonById(b.l) && acLessonById(b.l).slides[b.s]);
    const resume = Object.keys(acData.lessons).map(id => ({ id, r: acData.lessons[id], l: acLessonById(id) })).filter(x => x.l && x.r && x.r.seen && x.r.seen.length).sort((a, b) => (b.r.ts || 0) - (a.r.ts || 0))[0];
    const first = ACADEMY_LESSONS[0];
    const pathKey = AC_PATHWAYS[acData.prefs.pathway] ? acData.prefs.pathway : 'classroom', path = AC_PATHWAYS[pathKey], modules = acPathwayModules();
    return `${!resume && first ? `<div class="ac-resume"><div><strong>Start here:</strong> ${escapeHtml(first.title)} · ${first.slides.length} slides, about ${first.minutes} minutes</div><button type="button" class="btn primary ac-open" data-id="${first.id}">▶ Start lesson</button></div>` : ''}${resume ? `<div class="ac-resume"><div><strong>Continue:</strong> ${escapeHtml(resume.l.title)} · slide ${(resume.r.slide || 0) + 1} of ${resume.l.slides.length}</div><button type="button" class="btn primary ac-open" data-id="${resume.id}">▶ Resume</button></div>` : ''}
      <div class="qz-pool-info">Course outline: ${ACADEMY_MODULES.length} modules and ${planned} planned lessons across ${new Set(ACADEMY_MODULES.map(m => m.dom)).size} exam domains. ${built >= planned ? 'All lessons are built.' : built + ' lesson' + (built === 1 ? ' is' : 's are') + ' built so far; the rest are being written in phases.'} Each module links to the practice that already exists for its objectives.</div>
      ${bm.length ? `<div class="qz-config-label">🔖 Bookmarks</div><div class="ac-row">${bm.map(b => `<button type="button" class="btn ac-open" data-id="${b.l}" data-s="${b.s}">${escapeHtml(acLessonById(b.l).slides[b.s].title)}</button>`).join('')}</div>` : ''}
      ${Object.keys(AC_PATHWAYS).length > 1 ? '<div class="qz-config-label">Choose a learning pathway</div>' : ''}<div class="ac-row ac-pathways"${Object.keys(AC_PATHWAYS).length > 1 ? '' : ' hidden'}>${Object.keys(AC_PATHWAYS).map(k => `<button type="button" class="btn ac-pathway${pathKey === k ? ' primary' : ''}" data-path="${k}" aria-pressed="${pathKey === k}">${escapeHtml(AC_PATHWAYS[k].label)}</button>`).join('')}</div>${Object.keys(AC_PATHWAYS).length > 1 ? `<div class="qz-pool-info" style="margin-top:0;">${escapeHtml(path.desc)} This changes module order only; your lesson progress stays in place.</div>` : ''}
      <div class="ac-modules">${modules.map(m => { const lessons = m.lessons.map((t, i) => ({ t, l: ACADEMY_LESSONS.find(x => x.module === m.id && x.n === i + 1) }));
        return `<details class="ac-module"${lessons.some(x => x.l) ? ' open' : ''}><summary><span class="ac-mnum">${escapeHtml(m.id.toUpperCase())}</span> ${escapeHtml(m.title)} <span class="ac-mmeta">${m.objs.join(', ')} · ${lessons.filter(x => x.l).length}/${m.lessons.length} built</span></summary>
          <ol class="ac-lessons">${lessons.map((x, i) => x.l ? `<li><button type="button" class="ac-lesson-btn ac-open" data-id="${x.l.id}"><span>${i + 1}. ${escapeHtml(x.t)}</span><span class="ac-st ac-st-${acLessonStatus(x.l).k}">${escapeHtml(acLessonStatus(x.l).label)}</span></button></li>` : `<li class="ac-planned"><span>${i + 1}. ${escapeHtml(x.t)}</span> <span class="ac-st">Planned</span></li>`).join('')}</ol>
          <div class="ac-row"><span class="pq-name">Practice ${m.objs.join(', ')} now:</span>${acCourseKey === 'cysa' ? '<button type="button" class="btn ac-go" data-tab="analyst">🧪 Analyst Training</button>' : ''}<button type="button" class="btn ac-go" data-tab="quizzes">❓ Quizzes</button><button type="button" class="btn ac-go" data-tab="readiness">🎯 Readiness</button></div></details>`; }).join('')}`;
  }
  function acCalloutsHtml(){
    const all = acAllCallouts(), f = ac.filter;
    return `<div class="qz-pool-info" style="margin-top:0;">Every highlighted point from the built lessons. Filter by type, then open the slide it came from.</div><div class="ac-row ac-chips"><button type="button" class="btn ac-cf${f ? '' : ' primary'}" data-k="">All (${all.length})</button>${Object.keys(AC_CALLOUTS).map(k => { const n = all.filter(x => x.b.k === k).length; return n ? `<button type="button" class="btn ac-cf${f === k ? ' primary' : ''}" data-k="${k}">${AC_CALLOUTS[k][1]} ${AC_CALLOUTS[k][0]} (${n})</button>` : ''; }).join('')}</div>
      ${all.filter(x => !f || x.b.k === f).map(x => `<div class="ac-cl-item">${acCalloutHtml(x.b)}<button type="button" class="btn ac-open" data-id="${x.l.id}" data-s="${x.si}">Open slide: ${escapeHtml(x.l.slides[x.si].title)}</button></div>`).join('') || '<div class="qz-pool-info">No callouts yet.</div>'}`;
  }
  function acSearchHtml(){
    const res = acSearch(ac.query);
    return `<input type="search" id="ac-q" class="ac-search" placeholder="Search lessons, for example EPSS, KEV or scope" value="${escapeHtml(ac.query)}" aria-label="Search academy lessons">
      <div class="ac-results">${ac.query.trim().length < 2 ? '<div class="qz-pool-info">Type at least 2 characters.</div>' : res.length ? res.map(x => `<button type="button" class="ac-result ac-open" data-id="${x.l.id}" data-s="${x.si}"><strong>${escapeHtml(x.s.title)}</strong> · ${escapeHtml(x.l.title)}<div class="pq-name">…${escapeHtml(x.snip)}…</div></button>`).join('') : '<div class="qz-pool-info">No matches.</div>'}</div>`;
  }
  function acNotesHtml(){
    const rows = Object.keys(acData.notes || {}).filter(k => String(acData.notes[k] || '').trim()).map(k => { const parts = k.split('#'), l = acLessonById(parts[0]), si = l ? l.slides.findIndex(x => x.id === parts[1]) : -1; return { k, l, si, note: String(acData.notes[k]) }; }).filter(x => x.l && x.si >= 0);
    return `<div class="qz-pool-info" style="margin-top:0;">All personal notes saved across Academy lessons. Notes stay on this device until you export or back up app progress.</div>${rows.length ? rows.map(x => `<div class="cmdq-card"><div class="cmdc-label">${escapeHtml(x.l.title)} · ${escapeHtml(x.l.slides[x.si].title)}</div><div class="qz-pool-info">${escapeHtml(x.note).replace(/\n/g,'<br>')}</div><button type="button" class="btn ac-open" data-id="${x.l.id}" data-s="${x.si}">Open slide</button></div>`).join('') : '<div class="qz-pool-info">No Academy notes yet. Add a note from any lesson slide to see it here.</div>'}`;
  }
  function acPortfolioMarkdown(){
    const rows = AC_CAPSTONES.map(c => { const r = acData.capstones[c.id]; return `| ${c.title} | ${r ? Math.round(r.best * 100) + '%' : 'Not attempted'} | ${r ? r.tries : 0} |`; });
    return ['# JIRSN Cyber Defense Internship - Training Portfolio', '', '> **SIMULATED TRAINING ARTIFACT.** These scenarios, organizations, events, and scores are fictional practice work. This file does not represent employment, client work, or independently verified professional experience.', '', `Exported: ${new Date().toISOString()}`, '', '| Capstone | Best practice result | Attempts |', '|---|---:|---:|', ...rows, '', 'Scores are local practice results, not certification scores or professional performance ratings.', ''].join('\n');
  }
  function acCapstoneOptionOrder(c, taskIndex){ const ci = AC_CAPSTONES.indexOf(c), order = c.tasks[taskIndex].opts.map((_,i) => i), target = (Math.max(0,ci) + taskIndex) % order.length; const t = order[0]; order[0] = order[target]; order[target] = t; return order; }
  function acInternshipHtml(){
    const selected = AC_CAPSTONES.find(c => c.id === ac.capstone), report = ac.capstoneReport;
    const list = AC_CAPSTONES.map(c => { const r = acData.capstones[c.id]; return `<div class="cmdq-card"><div class="cmdc-label">${escapeHtml(c.title)} <span class="pq-name">Objective ${c.obj}</span></div><div class="qz-pool-info">${escapeHtml(c.brief)}</div><div class="pq-name">${r ? `Best practice result: ${Math.round(r.best * 100)}% · ${r.tries} attempt${r.tries === 1 ? '' : 's'}` : 'Not attempted'}</div><button type="button" class="btn primary ac-capstone-start" data-id="${c.id}">${r ? 'Retry capstone' : 'Start capstone'}</button></div>`; }).join('');
    const run = selected ? `<div class="cmdq-card"><div class="cmdc-label">${escapeHtml(selected.title)}</div><div class="qz-pool-info">${escapeHtml(selected.brief)}</div>${selected.tasks.map((t,i) => `<div class="ac-capstone-task"><div class="cmdq-prompt">${i+1}. ${escapeHtml(t.q)}</div><div class="cmdq-opts">${acCapstoneOptionOrder(selected,i).map(j => `<button type="button" class="cmdq-opt ac-capstone-answer${ac.capstonePicks[i] === j ? ' selected' : ''}" data-q="${i}" data-a="${j}"><span class="opt-mark"></span><span>${escapeHtml(t.opts[j])}</span></button>`).join('')}</div></div>`).join('')}<div class="ac-row"><button type="button" class="btn primary" id="ac-capstone-submit" ${Object.keys(ac.capstonePicks).length === selected.tasks.length ? '' : 'disabled'}>Submit capstone</button><button type="button" class="btn" id="ac-capstone-cancel">Back to internship</button></div></div>` : '';
    const result = report ? `<div class="qz-pool-info"><strong>Last attempt:</strong> ${report.correct}/${report.total} decisions correct (${Math.round(report.score * 100)}%). Your highest result is saved as a practice record.</div><div class="qz-review-list">${report.items.map(x => `<div class="qz-review-item"><strong>${x.ok ? 'Correct' : 'Review'}:</strong> ${escapeHtml(x.q)}<div class="pq-name">${escapeHtml(x.why)}</div></div>`).join('')}</div>` : '';
    return `<h3>JIRSN Cyber Defense Internship</h3><div class="qz-pool-info" style="border-left:4px solid var(--warn);"><strong>SIMULATED TRAINING.</strong> All environments, evidence, organizations, and outcomes are fictional. These capstones are practice exercises and do not represent real client work or employment experience.</div>${result}<div class="ac-row"><button type="button" class="btn" id="ac-portfolio-export">Export simulated portfolio (.md)</button></div>${run || `<div class="ac-capstones">${list}</div>`}`;
  }
  function acWireInternship(box){
    box.querySelectorAll('.ac-capstone-start').forEach(b => b.addEventListener('click', () => { ac.capstone = b.getAttribute('data-id'); ac.capstonePicks = {}; ac.capstoneReport = null; renderAcademy(); }));
    box.querySelectorAll('.ac-capstone-answer').forEach(b => b.addEventListener('click', () => { ac.capstonePicks[+b.getAttribute('data-q')] = +b.getAttribute('data-a'); renderAcademy(); }));
    const submit = document.getElementById('ac-capstone-submit'); if(submit) submit.addEventListener('click', () => { const c = AC_CAPSTONES.find(x => x.id === ac.capstone); if(!c || Object.keys(ac.capstonePicks).length !== c.tasks.length) return; const correct = c.tasks.filter((t,i) => ac.capstonePicks[i] === t.ans).length, score = correct / c.tasks.length, prev = acData.capstones[c.id] || {}; acData.capstones[c.id] = { best: Math.max(score, prev.best || 0), last: score, tries: (prev.tries || 0) + 1, ts: Date.now() }; acSave(); try{ c.tasks.forEach((t,i) => evidenceAdd('academy','cysa','capstone:'+c.id+':'+i,c.obj,ac.capstonePicks[i] === t.ans ? 1 : 0,0)); }catch(e){} ac.capstoneReport = { correct, total: c.tasks.length, score, items: c.tasks.map((t,i) => ({ q: t.q, why: t.why, ok: ac.capstonePicks[i] === t.ans })) }; ac.capstone = null; ac.capstonePicks = {}; renderAcademy(); });
    const cancel = document.getElementById('ac-capstone-cancel'); if(cancel) cancel.addEventListener('click', () => { ac.capstone = null; ac.capstonePicks = {}; renderAcademy(); });
    const exp = document.getElementById('ac-portfolio-export'); if(exp) exp.addEventListener('click', () => acDownload('jirsn-cyber-defense-internship-simulated-portfolio.md', acPortfolioMarkdown(), 'text/markdown'));
  }
  function acPlayerHtml(){
    const l = ac.lesson, s = l.slides[ac.slide], n = l.slides.length, key = l.id + '#' + s.id;
    const marked = acData.bookmarks.some(b => b.l === l.id && b.s === ac.slide);
    const rate = acData.prefs.rate || '1';
    return `<div class="ac-player${ac.full ? ' ac-full' : ''}" id="ac-player">
      <div class="ac-ptop"><button type="button" class="btn ac-exit" aria-label="Back to the course">← Course</button><div class="ac-ptitle"><div>${escapeHtml(l.title)}</div><div class="pq-name">${escapeHtml(s.kind)} · slide ${ac.slide + 1} of ${n} · objective ${escapeHtml(l.obj.join(', '))}</div></div></div>
      <div class="exam-progress-bar ac-bar"><div class="exam-progress-bar-fill" style="width:${Math.round(100 * (ac.slide + 1) / n)}%"></div></div>
      ${ac.showThumbs ? `<div class="ac-thumbs" role="list">${l.slides.map((x, i) => `<button type="button" class="ac-thumb${i === ac.slide ? ' current' : ''}${acRec(l.id).seen.includes(x.id) ? ' seen' : ''}" data-s="${i}" role="listitem"><span>${i + 1}</span>${escapeHtml(x.title)}</button>`).join('')}</div>` : ''}
      <div class="ac-slide${acReducedMotion() ? '' : ' ac-anim'}" id="ac-slide" tabindex="-1"><div class="ac-kind">${escapeHtml(s.kind)}</div><h3 class="ac-stitle">${escapeHtml(s.title)}</h3>${s.blocks.map((b, bi) => acBlockHtml(b, ac.slide, bi)).join('')}</div>
      ${ac.showNotes ? `<div class="ac-notes"><strong>🎓 Instructor notes</strong><div>${escapeHtml(s.notes || 'No notes for this slide.')}</div></div>` : ''}
      ${ac.showMine ? `<div class="ac-notes"><label for="ac-mine"><strong>✏️ My notes for this slide</strong> (saved automatically)</label><textarea id="ac-mine" class="ac-mine" rows="3">${escapeHtml(acData.notes[key] || '')}</textarea></div>` : ''}
      <div class="ac-controls">
        <button type="button" class="btn ac-prev" ${ac.slide === 0 ? 'disabled' : ''}>◀ Previous</button>
        <button type="button" class="btn primary ac-next" ${ac.slide === n - 1 ? 'disabled' : ''}>Next ▶</button>
      </div>
      <div class="ac-tools">
        <button type="button" class="btn ac-t-thumbs" aria-pressed="${ac.showThumbs}">☰ Slides</button>
        <button type="button" class="btn ac-t-notes" aria-pressed="${ac.showNotes}">🎓 Notes</button>
        <button type="button" class="btn ac-t-mine" aria-pressed="${ac.showMine}">✏️ My notes</button>
        <button type="button" class="btn ac-t-bm" aria-pressed="${marked}">${marked ? '🔖 Bookmarked' : '🔖 Bookmark'}</button>
        <details class="ac-more"><summary class="btn">⋯ More</summary><div class="ac-more-body">
        <button type="button" class="btn ac-t-say">🔊 Narrate</button>
        <label class="ac-rate">Speed <select id="ac-rate">${['0.75', '1', '1.25', '1.5'].map(v => `<option value="${v}"${v === rate ? ' selected' : ''}>${v}×</option>`).join('')}</select></label>
        <label class="ac-rate"><input type="checkbox" id="ac-auto" ${acData.prefs.autoNarrate ? 'checked' : ''}> Auto-narrate</label>
        <button type="button" class="btn ac-t-full">${ac.full ? '⤡ Exit full screen' : '⛶ Full screen'}</button>
        <button type="button" class="btn ac-t-dl">⬇ Summary</button>
        <button type="button" class="btn ac-t-print">🖨 Print</button>
      </div></details></div>
      <div class="pq-name ac-keys">Keys: ← → to move, F full screen, N instructor notes, B bookmark. On a phone or iPad, swipe left or right on the slide.</div></div>`;
  }
  function renderAcademy(){
    const box = document.getElementById('academy-area'); if(!box) return;
    const want = acCourseForTrack(typeof activeTrack !== 'undefined' ? activeTrack : null);
    if(!want){
      const list = Object.keys(ACADEMY_COURSES).map(k => `<li><strong>${escapeHtml(ACADEMY_COURSES[k].title)}</strong> · ${ACADEMY_COURSES[k].lessons.length} lessons</li>`).join('');
      box.innerHTML = `<div class="dash-empty de2"><div class="de-ico" aria-hidden="true">🎓</div><h2>No course for this track yet</h2><p>Academy courses so far:</p><ul style="text-align:left; display:inline-block;">${list}</ul><p>Switch track from Settings to open one.</p></div>`;
      return;
    }
    if(want !== acCourseKey){ acUseCourse(want); ac.view = 'home'; ac.lesson = null; }
    else acUseCourse(want);
    if(ac.view === 'player' && ac.lesson){ box.innerHTML = acPlayerHtml(); acWirePlayer(box); return; }
    const tabs = [['home', '📚 Course'], ['callouts', '📌 Key callouts'], ['search', '🔍 Search'], ['registry', '🗂 Objective registry'], ['internship', '🎓 Internship']].filter(t => acCourseKey === 'cysa' || (t[0] !== 'registry' && t[0] !== 'internship'));
    box.innerHTML = `<div class="ac-row ac-viewtabs" role="tablist">${tabs.map(t => `<button type="button" class="btn ac-view${ac.view === t[0] ? ' primary' : ''}" data-v="${t[0]}" role="tab" aria-selected="${ac.view === t[0]}">${t[1]}</button>`).join('')}
      <label class="ac-rate">Motion <select id="ac-motion"><option value="">Follow system</option><option value="reduce"${acData.prefs.motion === 'reduce' ? ' selected' : ''}>Reduced</option><option value="full"${acData.prefs.motion === 'full' ? ' selected' : ''}>Full</option></select></label></div>
      <div id="ac-view">${ac.view === 'callouts' ? acCalloutsHtml() : ac.view === 'search' ? acSearchHtml() : ac.view === 'registry' ? acRegistryHtml() : ac.view === 'notes' ? acNotesHtml() : ac.view === 'internship' ? acInternshipHtml() : acHomeHtml()}</div>`;
    box.querySelectorAll('.ac-view').forEach(b => b.addEventListener('click', () => { ac.view = b.getAttribute('data-v'); renderAcademy(); }));
    box.querySelectorAll('.ac-pathway').forEach(b => b.addEventListener('click', () => { const k = b.getAttribute('data-path'); if(AC_PATHWAYS[k]){ acData.prefs.pathway = k; acSave(); renderAcademy(); } }));
    if(ac.view === 'internship') acWireInternship(box);
    const mo = document.getElementById('ac-motion'); if(mo) mo.addEventListener('change', () => { acData.prefs.motion = mo.value; acSave(); });
    box.querySelectorAll('.ac-open').forEach(b => b.addEventListener('click', () => { const s = b.getAttribute('data-s'); acOpen(b.getAttribute('data-id'), s === null ? undefined : parseInt(s, 10)); }));
    box.querySelectorAll('.ac-go').forEach(b => b.addEventListener('click', () => switchTab(b.getAttribute('data-tab'))));
    box.querySelectorAll('.ac-cf').forEach(b => b.addEventListener('click', () => { ac.filter = b.getAttribute('data-k'); renderAcademy(); }));
    const q = document.getElementById('ac-q'); if(q){ q.addEventListener('input', () => { ac.query = q.value; const pos = q.selectionStart; renderAcademy(); const q2 = document.getElementById('ac-q'); if(q2){ q2.focus(); try{ q2.setSelectionRange(pos, pos); }catch(e){} } }); }
    const dl = document.getElementById('ac-reg-dl'); if(dl) dl.addEventListener('click', () => acDownload('cysa-cs0-004-objective-registry.json', JSON.stringify(academyRegistry(), null, 2), 'application/json'));
  }
  function acBlockAt(l, k){ const p = k.split('-').map(Number); return l.slides[p[0]].blocks[p[1]]; }
  function acWirePlayer(box){
    const l = ac.lesson;
    const on = (sel, fn) => box.querySelectorAll(sel).forEach(el => el.addEventListener('click', fn));
    on('.ac-exit', () => { acStopSpeech(); ac.view = 'home'; ac.full = false; try{ if(document.fullscreenElement && document.exitFullscreen) document.exitFullscreen().catch(() => {}); }catch(e){} renderAcademy(); });
    on('.ac-prev', () => acGo(ac.slide - 1)); on('.ac-next', () => acGo(ac.slide + 1));
    on('.ac-thumb', e => acGo(parseInt(e.currentTarget.getAttribute('data-s'), 10)));
    on('.ac-t-thumbs', () => { ac.showThumbs = !ac.showThumbs; renderAcademy(); });
    on('.ac-t-notes', () => { ac.showNotes = !ac.showNotes; renderAcademy(); });
    on('.ac-t-mine', () => { ac.showMine = !ac.showMine; renderAcademy(); });
    on('.ac-t-bm', () => { const i = acData.bookmarks.findIndex(b => b.l === l.id && b.s === ac.slide); if(i === -1) acData.bookmarks.push({ l: l.id, s: ac.slide }); else acData.bookmarks.splice(i, 1); acSave(); renderAcademy(); });
    on('.ac-t-say', acSpeak);
    on('.ac-t-full', () => { ac.full = !ac.full; try{ const el = document.getElementById('academy-area'); if(ac.full && el.requestFullscreen) el.requestFullscreen().catch(() => {}); else if(!ac.full && document.fullscreenElement && document.exitFullscreen) document.exitFullscreen().catch(() => {}); }catch(e){} renderAcademy(); });
    on('.ac-t-dl', () => acDownload(`academy-${l.id}-summary.md`, acSummaryMarkdown(l)));
    on('.ac-t-print', () => acPrint(l));
    const rate = document.getElementById('ac-rate'); if(rate) rate.addEventListener('change', () => { acData.prefs.rate = rate.value; acSave(); });
    const auto = document.getElementById('ac-auto'); if(auto) auto.addEventListener('change', () => { acData.prefs.autoNarrate = !!auto.checked; acSave(); });
    const mine = document.getElementById('ac-mine'); if(mine) mine.addEventListener('input', () => { const k = l.id + '#' + l.slides[ac.slide].id; if(mine.value.trim()) acData.notes[k] = mine.value; else delete acData.notes[k]; clearTimeout(acWirePlayer._t); acWirePlayer._t = setTimeout(acSave, 300); });
    box.querySelectorAll('.ac-diagram').forEach(d => { const b = acBlockAt(l, d.getAttribute('data-key')), info = d.querySelector('.ac-part-info');
      d.querySelectorAll('.ac-part').forEach(p => { const show = () => { d.querySelectorAll('.ac-part').forEach(x => x.classList.remove('on')); p.classList.add('on'); info.textContent = b.parts[p.getAttribute('data-part')] || ''; }; p.addEventListener('click', show); p.addEventListener('keydown', e => { if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); show(); } }); }); });
    box.querySelectorAll('.ac-demo').forEach(d => { const k = d.getAttribute('data-key'), b = acBlockAt(l, k);
      d.querySelectorAll('.ac-demo-next').forEach(x => x.addEventListener('click', () => { ac.demo[k] = (ac.demo[k] || 1) + 1; renderAcademy(); }));
      d.querySelectorAll('.ac-demo-all').forEach(x => x.addEventListener('click', () => { ac.demo[k] = b.steps.length; renderAcademy(); }));
      d.querySelectorAll('.ac-demo-reset').forEach(x => x.addEventListener('click', () => { ac.demo[k] = 1; renderAcademy(); })); });
    box.querySelectorAll('.ac-check').forEach(d => { const k = d.getAttribute('data-key'), b = acBlockAt(l, k);
      d.querySelectorAll('.ac-opt').forEach(o => o.addEventListener('click', () => { const v = acCheckVariant(b, k), pick = parseInt(o.getAttribute('data-i'), 10); ac.checkState[k] = { pick }; const r = acRec(l.id), ck = r.checks[b.id] || (r.checks[b.id] = { tries: 0, right: 0 }); ck.tries++; if(pick === v.ans) ck.right++; acSave();
        try{ evidenceAdd('academy', 'cysa', 'ac:' + l.id + ':' + b.id + ':' + (ac.checkVar[k] || 0), l.obj[0], pick === v.ans ? 1 : 0, 0); }catch(e){} renderAcademy(); }));
      d.querySelectorAll('.ac-retry').forEach(x => x.addEventListener('click', () => { delete ac.checkState[k]; renderAcademy(); }));
      d.querySelectorAll('.ac-variant').forEach(x => x.addEventListener('click', () => { ac.checkVar[k] = ((ac.checkVar[k] || 0) + 1) % (b.variants.length + 1); delete ac.checkState[k]; renderAcademy(); })); });
    box.querySelectorAll('.ac-hint').forEach(h => h.addEventListener('click', () => { const hb = h.closest('.ac-check, .ac-order'); const box2 = hb && hb.querySelector('.ac-hint-box'); if(box2) box2.style.display = 'block'; }));
    box.querySelectorAll('.ac-order').forEach(d => { const k = d.getAttribute('data-key'), b = acBlockAt(l, k), st = ac.orderState[k];
      const mv = (p, dir) => { const q = p + dir; if(q < 0 || q >= st.order.length) return; const t = st.order[p]; st.order[p] = st.order[q]; st.order[q] = t; renderAcademy(); };
      d.querySelectorAll('.ac-up').forEach(x => x.addEventListener('click', () => mv(parseInt(x.getAttribute('data-p'), 10), -1)));
      d.querySelectorAll('.ac-down').forEach(x => x.addEventListener('click', () => mv(parseInt(x.getAttribute('data-p'), 10), 1)));
      d.querySelectorAll('.ac-ocheck').forEach(x => x.addEventListener('click', () => { st.done = true; const right = st.order.filter((it, i) => it === b.ans[i]).length; const r = acRec(l.id), ck = r.checks[b.id] || (r.checks[b.id] = { tries: 0, right: 0 }); ck.tries++; ck.right += right / b.items.length; acSave(); try{ evidenceAdd('academy', 'cysa', 'ac:' + l.id + ':' + b.id, l.obj[0], right / b.items.length, 0); }catch(e){} renderAcademy(); }));
      d.querySelectorAll('.ac-oretry').forEach(x => x.addEventListener('click', () => { delete ac.orderState[k]; renderAcademy(); })); });
    box.querySelectorAll('.ac-assess').forEach(d => { const k = d.getAttribute('data-key'), b = acBlockAt(l, k), st = ac.assessState[k];
      d.querySelectorAll('.ac-aopt').forEach(o => o.addEventListener('click', () => { st.picks[parseInt(o.getAttribute('data-q'), 10)] = parseInt(o.getAttribute('data-i'), 10); renderAcademy(); }));
      d.querySelectorAll('.ac-asubmit').forEach(x => x.addEventListener('click', () => {
        if(Object.keys(st.picks).length < b.items.length && !confirm('Some questions are unanswered. Submit anyway?')) return;
        st.done = true; const score = b.items.filter((it, i) => st.picks[i] === it.ans).length / b.items.length;
        const r = acRec(l.id); r.assess = { best: Math.max(score, (r.assess && r.assess.best) || 0), last: score, tries: ((r.assess && r.assess.tries) || 0) + 1, ts: Date.now() }; acSave();
        b.items.forEach((it, i) => { try{ evidenceAdd('academy', 'cysa', 'ac:' + l.id + ':a' + i, l.obj[0], st.picks[i] === it.ans ? 1 : 0, 0); }catch(e){} });
        if(score >= AC_PASS){ try{ showToast('🎓 Lesson passed!'); }catch(e){} } renderAcademy(); }));
      d.querySelectorAll('.ac-aretry').forEach(x => x.addEventListener('click', () => { delete ac.assessState[k]; renderAcademy(); })); });
    const sl = document.getElementById('ac-slide');
    if(sl){ let x0 = null, y0 = null; sl.addEventListener('touchstart', e => { const t = e.touches && e.touches[0]; if(t){ x0 = t.clientX; y0 = t.clientY; } }, { passive: true });
      sl.addEventListener('touchend', e => { const t = e.changedTouches && e.changedTouches[0]; if(!t || x0 === null) return; const dx = t.clientX - x0, dy = t.clientY - y0; x0 = null; if(Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.5){ if(dx < 0) acGo(ac.slide + 1); else acGo(ac.slide - 1); } }); }
  }
  document.addEventListener('keydown', e => {
    if(ac.view !== 'player' || !ac.lesson || currentView !== 'academy') return;
    const tg = e.target && e.target.tagName; if(tg === 'INPUT' || tg === 'TEXTAREA' || tg === 'SELECT') return;
    if(e.key === 'ArrowRight' || e.key === 'PageDown'){ e.preventDefault(); acGo(ac.slide + 1); }
    else if(e.key === 'ArrowLeft' || e.key === 'PageUp'){ e.preventDefault(); acGo(ac.slide - 1); }
    else if(e.key === 'Home'){ acGo(0); } else if(e.key === 'End'){ acGo(ac.lesson.slides.length - 1); }
    else if(e.key === 'f' || e.key === 'F'){ const b = document.querySelector('.ac-t-full'); if(b) b.click(); }
    else if(e.key === 'n' || e.key === 'N'){ ac.showNotes = !ac.showNotes; renderAcademy(); }
    else if(e.key === 'b' || e.key === 'B'){ const b = document.querySelector('.ac-t-bm'); if(b) b.click(); }
    else if(e.key === 'Escape' && ac.full){ ac.full = false; renderAcademy(); }
  });
  try{ document.addEventListener('fullscreenchange', () => { if(!document.fullscreenElement && ac.full){ ac.full = false; renderAcademy(); } }); }catch(e){}
  /* ACADEMY_END */
