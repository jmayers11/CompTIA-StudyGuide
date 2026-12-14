/* Security Operations Campaigns (Operation Black Feather): unlock gates, retry, XP idempotency, persistence, carry-forward, report, separation from readiness. */
const fs = require('fs');
const html = fs.readFileSync(process.argv[2] || require('path').join(__dirname, '..', 'index.html'), 'utf8');
const s = html.indexOf('\n<script>\n'), e = html.indexOf('\n</script>', s);
let code = html.slice(s + 10, e);
let store = {};
const localStorage = { getItem: k => (k in store ? store[k] : null), setItem: (k, v) => { store[k] = String(v); }, removeItem: k => { delete store[k]; }, key: i => Object.keys(store)[i] || null, get length(){ return Object.keys(store).length; }, clear(){ for(const k in store) delete store[k]; } };
let alerts = [];
function anything(){ const f = function(){ return anything(); };
  return new Proxy(f, { get(t, p){ if(p === Symbol.toPrimitive) return () => ''; if(p === 'length') return 0; if(p === Symbol.iterator) return function*(){}; if(p === 'then') return undefined; return anything(); }, apply(){ return anything(); }, set(){ return true; } }); }
let els = {};
function makeEl(id){
  const handlers = {};
  const el = { id, value: '', checked: false, disabled: false, innerHTML: '', textContent: '', style: {}, dataset: {}, children: [], options: [], open: false,
    classList: { add(){}, remove(){}, toggle(){}, contains(){ return false; } },
    addEventListener(t, fn){ (handlers[t] = handlers[t] || []).push(fn); }, removeEventListener(){},
    dispatchEvent(ev){ try{ ev.target = el; }catch(_){} (handlers[ev.type] || []).forEach(fn => fn(ev)); return true; },
    click(){ (handlers.click || []).forEach(fn => fn({ type: 'click', target: el, preventDefault(){}, stopPropagation(){} })); },
    querySelector(){ return makeEl('_q'); }, querySelectorAll(){ return []; }, appendChild(c){ return c; }, removeChild(){}, insertBefore(){}, remove(){}, setAttribute(){}, getAttribute(){ return null; }, removeAttribute(){},
    focus(){}, blur(){}, scrollIntoView(){}, getBoundingClientRect(){ return { top:0,left:0,width:0,height:0 }; }, getContext(){ return anything(); }, closest(){ return null; }, contains(){ return false; }, select(){},
    _h: handlers };
  return new Proxy(el, { get(t, p){ if(p in t) return t[p]; return anything(); }, set(t, p, v){ t[p] = v; return true; } });
}
const document = new Proxy({
  getElementById(id){ if(!(id in els)) els[id] = makeEl(id); return els[id]; },
  querySelector(){ return null; }, querySelectorAll(){ return []; }, createElement(tag){ return makeEl('_' + tag); }, createElementNS(){ return makeEl('_ns'); }, createTextNode(){ return makeEl('_t'); },
  addEventListener(){}, removeEventListener(){}, body: makeEl('body'), documentElement: makeEl('html'), head: makeEl('head'), hidden: false, visibilityState: 'visible', readyState: 'complete'
}, { get(t, p){ if(p in t) return t[p]; return anything(); } });
// defaults read from the real markup
const re = /<(input|select)[^>]*id="([^"]+)"[^>]*>/g; let m;
while((m = re.exec(html))){ const el = document.getElementById(m[2]); const tag = m[0];
  const v = /value="([^"]*)"/.exec(tag); if(v && m[1] === 'input') el.value = v[1]; if(/\schecked\b/.test(tag)) el.checked = true; }
document.getElementById('exam-source-select').value = 'bank';
document.getElementById('exam-policy-select').value = 'strict';
document.getElementById('exam-cert-select').value = 'security_plus';
const windowObj = new Proxy({ localStorage, document, addEventListener(){}, removeEventListener(){}, setTimeout: (f) => 0, setInterval: () => 0, clearInterval(){}, clearTimeout(){},
  confirm: () => true, alert: (m) => alerts.push(String(m)), matchMedia: () => ({ matches: false, addEventListener(){}, addListener(){} }), requestAnimationFrame: () => 0, navigator: { serviceWorker: undefined, userAgent: 'node' }, location: { reload(){}, href: '', hash: '' }, innerWidth: 1200, innerHeight: 800 },
  { get(t, p){ if(p in t) return t[p]; if(p in globalThis) return globalThis[p]; return anything(); } });

const BASE = code;
const hooked = BASE.replace(/\}\)\(\);\s*$/, '  ;globalThis.__hooks = { campaignRegistry, cmpGet, cmpMission, cmpUnlocked, cmpMState, cmpState, cmpSubmit, cmpStats, cmpXpEarned, cmpMaxXp, cmpSelfCheck, cmpReportMarkdown, cmpFill, cmpSeedShuffle, cmpMissionHtml, cmpLandingHtml, cmpQScore, cmpBriefHtml, cmpDebriefHtml, cmpExecHtml, cmpRightDyn, cmpUi, cmpMastered, cmpAllPassed, campaignBadgeDefs, BACKUP_KEYS, xp: () => xpState.xp, evLen: () => evidenceLoad().ev.length, exams: () => progressHistory.examAttempts.length };\n})();');
globalThis.pdfjsLib = anything(); globalThis.JSZip = anything(); globalThis.sessionStorage = localStorage; globalThis.getComputedStyle = () => anything(); globalThis.HTMLElement = function(){}; globalThis.Element = function(){};
class Ev { constructor(t){ this.type = t; } }
let pendingReader = null;
globalThis.FileReader = class { readAsText(f){ this.result = f._text; pendingReader = this; } };
const errors = [];
function boot(seed){
  store = {}; els = {}; alerts = []; Object.keys(seed).forEach(k => { store[k] = seed[k]; });
  const re2 = /<(input|select)[^>]*id="([^"]+)"[^>]*>/g; let mm;
  while((mm = re2.exec(html))){ const el = document.getElementById(mm[2]); const v = /value="([^"]*)"/.exec(mm[0]); if(v && mm[1] === 'input') el.value = v[1]; if(/\schecked\b/.test(mm[0])) el.checked = true; }
  document.getElementById('exam-source-select').value = 'bank'; document.getElementById('exam-policy-select').value = 'strict'; document.getElementById('exam-cert-select').value = 'security_plus';
  ['fc-source-select','fc-domain-select'].forEach(id => { const el = document.getElementById(id); el.options = new Proxy([], { get(t, p){ if(p === 'length') return 1; if(typeof p === 'string' && /^\d+$/.test(p)) return { text: 'All', value: '' }; return t[p]; } }); el.selectedIndex = 0; });
  const run = new Function('window','document','localStorage','navigator','location','confirm','alert','setTimeout','setInterval','clearInterval','clearTimeout','matchMedia','requestAnimationFrame','Event', hooked);
  run(windowObj, document, localStorage, windowObj.navigator, windowObj.location, () => true, (m) => alerts.push(String(m)), () => 0, () => 0, () => {}, () => {}, windowObj.matchMedia, () => 0, Ev);
  return globalThis.__hooks;
}

const checks = []; const ok = (n, c) => checks.push([n, !!c]);
const tick = () => new Promise(r => setTimeout(r, 0));
(async () => {
try{
  let H = boot({ cybersec_track_v1: 'cysa' });
  const C = H.cmpGet('black-feather'), M = id => H.cmpMission(C, id);
  const answer = (mid, right, ev) => { const m = M(mid), st = H.cmpMState('black-feather', mid);
    m.questions.forEach(q => { const keys = q.type === 'multi' ? q.correctOptionIds : [q.correctOptionId], wrong = q.options.find(o => !keys.includes(o.id)).id; st.draft.ans[q.id] = right ? (q.type === 'multi' ? keys.slice() : keys[0]) : (q.type === 'multi' ? [wrong] : wrong); });
    st.draft.ev = ev === undefined ? m.requiredEvidence.slice() : ev; return H.cmpSubmit('black-feather', mid); };
  ok('campaign registry: Operation Black Feather, 8 missions, 5,000 XP maximum', C && C.missions.length === 8 && H.cmpMaxXp(C) === 5000);
  ok('every mission is worth 100 points; decisions and key evidence grow from 2 to 5 and 2 to 4', C.missions.every(m => m.questions.reduce((s, q) => s + q.points, 0) === 100) && C.missions.every((m, i) => i === 0 || (m.questions.length >= C.missions[i - 1].questions.length && m.requiredEvidence.length >= C.missions[i - 1].requiredEvidence.length)) && C.missions[0].questions.length === 2 && C.missions[7].questions.length === 5 && C.missions[7].requiredEvidence.length === 4);
  ok('later missions use select-all decisions', C.missions.slice(1).filter(m => m.questions.some(q => q.type === 'multi')).length >= 6);
  ok('no single-choice key is the uniquely longest option', C.missions.every(m => m.questions.filter(q => q.type !== 'multi').every(q => { const L = q.options.map(o => o.text.length), mx = Math.max(...L); return !(L.filter(x => x === mx).length === 1 && q.options[L.indexOf(mx)].id === q.correctOptionId); })));
  ok('only mission 1 is open at the start', H.cmpUnlocked(C, M('BF-01')) && !H.cmpUnlocked(C, M('BF-02')));
  ok('a locked mission cannot be submitted', H.cmpSubmit('black-feather', 'BF-02') === null);
  ok('Operations Campaigns has its own page and sidebar entry, separate from SOC shifts', /data-tab="campaigns"/.test(html) && /<div id="campaigns-panel"[^>]*>\s*<div id="campaign-area">/.test(html) && html.indexOf('id="campaign-area"') > html.indexOf('id="campaigns-panel"') && /data-go-campaigns/.test(html));
  const land0 = H.cmpLandingHtml(C, false);
  ok('fresh landing: Begin Operation, 0% complete, later missions locked, adversary not revealed', /Begin Operation/.test(land0) && /0%/.test(land0) && (land0.match(/disabled aria-disabled="true"/g) || []).length >= 8 && !/threat_actor\.webp/.test(land0) && !/black_feather_symbol\.webp/.test(land0));
  const brief = H.cmpBriefHtml(C, M('BF-01'));
  ok('cinematic briefing: location, TALON line, scene art, begin and skip, no answers', /Finance, floor 4/.test(brief) && /TALON/.test(brief) && /corporate_office\.webp/.test(brief) && /Begin investigation/.test(brief) && /Skip briefing/.test(brief) && !/look-alike sender/.test(brief));
  const wsHtml = H.cmpMissionHtml(C, M('BF-01'));
  ok('workstation: briefing, investigation and case-file panels with mobile tabs and collapse toggles', /id="cmp-pl"/.test(wsHtml) && /id="cmp-pr"/.test(wsHtml) && /class="cmp-pc"/.test(wsHtml) && /data-mtab="case"/.test(wsHtml) && /data-tog="l"/.test(wsHtml));
  ok('evidence viewer groups sources (email, network) and offers filters', /data-filt="Email"/.test(wsHtml) && /data-cat="Network and data"/.test(wsHtml));
  ok('text-heavy concept art (fake logs, numbers, reports) is never used as mission art', !/(data_exfiltration|threat_intelligence|auth_log_analysis|endpoint_compromise|containment_recovery|phishing_email_alert)\.webp/.test(html));
  const x0 = H.xp(), ev0 = H.evLen(), ex0 = H.exams();
  const html0 = H.cmpMissionHtml(C, M('BF-01'));
  ok('answer key and feedback stay hidden before submitting', !/look-alike sender/.test(html0) && !/correctOption/.test(html0) && /data-submit/.test(html0));
  let a = answer('BF-01', false);
  ok('wrong decisions: not passed, next mission stays locked, no XP', a && !a.passed && a.score === 0 && !H.cmpUnlocked(C, M('BF-02')) && H.xp() === x0);
  a = answer('BF-01', true, ['E01']);
  ok('right decisions but missing key evidence: not passed', !a.passed && a.score === 100 && a.missing.join() === 'E04');
  H.cmpMState('black-feather', 'BF-01').draft.assisted = true;
  H.cmpState('black-feather').notes['BF-01'] = 'Phishing confirmed by E01 and E02; escalate.';
  a = answer('BF-01', true);
  await tick();
  ok('right decisions plus key evidence: passed, 500 XP, mission 2 unlocks', a.passed && H.xp() - x0 === 500 && H.cmpUnlocked(C, M('BF-02')));
  ok('TALON-assisted attempt is recorded as assisted', a.assisted === true);
  a = answer('BF-01', true); await tick();
  ok('retrying a passed mission pays no more XP', a.passed && H.xp() - x0 === 500);
  const html2 = H.cmpMissionHtml(C, M('BF-02'));
  ok('evidence and findings carry forward into the next mission', /Case file so far/.test(html2) && /E01/.test(html2) && /Phishing confirmed by E01/.test(html2));
  const saved = JSON.parse(JSON.stringify(store));
  H = boot(saved);
  const C2 = H.cmpGet('black-feather');
  ok('progress survives a reload', H.cmpUnlocked(C2, H.cmpMission(C2, 'BF-02')) && H.cmpState('black-feather').missions['BF-01'].attempts.length === 4);
  const answer2 = mid => { const m = H.cmpMission(C2, mid), st = H.cmpMState('black-feather', mid); m.questions.forEach(q => { st.draft.ans[q.id] = q.type === 'multi' ? q.correctOptionIds.slice() : q.correctOptionId; }); st.draft.ev = m.requiredEvidence.slice(); return H.cmpSubmit('black-feather', mid); };
  const xa = H.xp();
  ['BF-02', 'BF-03', 'BF-04', 'BF-05', 'BF-06', 'BF-07', 'BF-08'].forEach(answer2); await tick();
  ok('all eight missions: 7 more x 500 + 500 completion bonus', H.xp() - xa === 7 * 500 + 500 && H.cmpAllPassed(C2));
  ok('campaign badge unlocks when every mission is passed', H.campaignBadgeDefs()[0].title === 'Black Feather Defender' && H.campaignBadgeDefs()[0].check());
  const r = H.cmpState('black-feather').report;
  ['timeline', 'citations', 'scope', 'containment', 'recs'].forEach(k => { r.self[k] = 20; });
  r.reviewed = false; let sc = H.cmpSelfCheck(C2);
  ok('report bonus needs the review box', !sc.pass && sc.got === 0);
  r.self.recs = 0; r.self.containment = 10; r.reviewed = true; sc = H.cmpSelfCheck(C2);
  ok('report bonus needs 80/100 (70 is not enough)', sc.total === 70 && !sc.pass);
  r.self.recs = 10; sc = H.cmpSelfCheck(C2); await tick();
  ok('reviewed report at 80/100 pays 500 once', sc.pass && sc.got === 500);
  sc = H.cmpSelfCheck(C2); await tick();
  ok('report bonus is not paid twice; campaign total is exactly 5,000 XP', sc.got === 0 && H.cmpXpEarned(C2) === 5000);
  H.cmpFill(C2, 'timeline');
  const md = H.cmpReportMarkdown(C2);
  ok('report export: template sections, timeline from marked evidence, training disclaimer', /## Executive summary/.test(md) && /## Timeline \(UTC, evidence IDs\)/.test(md) && /08:11 UTC — E01 \(mail gateway\)/.test(md) && /not employment experience/.test(md));
  ok('campaign play never touches certification readiness (evidence log and exam history)', H.evLen() === ev0 && H.exams() === ex0);
  const s1 = H.cmpSeedShuffle([1, 2, 3, 4, 5], 'BF-01:0:Q1').join(), s2 = H.cmpSeedShuffle([1, 2, 3, 4, 5], 'BF-01:0:Q1').join();
  ok('option order is stable for a given attempt', s1 === s2);
  const mq = C2.missions[1].questions.find(q => q.type === 'multi'), k = mq.correctOptionIds, w = mq.options.find(o => !k.includes(o.id)).id;
  const sc1 = H.cmpQScore(mq, [k[0]]), sc2 = H.cmpQScore(mq, k.concat([w])), sc3 = H.cmpQScore(mq, k.slice());
  ok('select-all scoring: partial credit, wrong picks cost credit, full marks only for exactly the right set', sc1.pts > 0 && sc1.pts < mq.points && !sc1.ok && sc2.pts < mq.points && sc3.pts === mq.points && sc3.ok);
  ok('campaign progress is in backups', H.BACKUP_KEYS.includes('cybersec_campaigns_v1'));
  const land = H.cmpLandingHtml(C2, false);
  ok('landing shows 8/8, XP and the separation note', /8\/8/.test(land) && /5,000/.test(land) && /do not count toward certification readiness/.test(land));
  ok('completed landing reveals the adversary dossier and offers the executive briefing', /threat_actor\.webp/.test(land) && /Executive briefing/.test(land) && /100%/.test(land));
  const db = H.cmpDebriefHtml(C2, H.cmpMission(C2, 'BF-08'));
  ok('mission debrief: completion screen, after-action report, achievements, executive briefing next', /Mission (complete|mastered)/.test(db) && /After-action report/.test(db) && /Campaign complete: badge/.test(db) && /data-exec/.test(db));
  ok('mastery needs 100/100 without a hint (BF-01 was hint-assisted at 100)', !H.cmpMastered('black-feather', 'BF-01') && H.cmpMastered('black-feather', 'BF-02'));
  const ex = H.cmpExecHtml(C2);
  ok('executive briefing: competency record and report call to action', /Competency record/.test(ex) && /Write the final incident report/.test(ex));
  const dyn = H.cmpRightDyn(C2);
  ok('case file builds IOCs and a timeline from marked evidence across missions', /203\.0\.113\.77/.test(dyn.ioc) && /IP address/.test(dyn.ioc) && /E01/.test(dyn.tl) && /E53/.test(dyn.tl));
  ok('reduced motion and lazy-loaded artwork are supported', /prefers-reduced-motion: reduce\)\{ \.cmp-stage, \.cmp-anim/.test(html) && /loading="lazy"/.test(H.cmpLandingHtml(C2, false)));
  const fs = require('fs'), path = require('path');
  ok('campaign images exist for offline use', C2.missions.concat([{ art: C2.banner }]).every(m => !m.art || fs.existsSync(path.join(__dirname, '..', m.art))));
}catch(err){ errors.push(err.message + ' ' + (err.stack || '').split('\n')[1]); }
let fail = 0; checks.forEach(([n, c]) => { console.log(c ? '  ok  ' : 'FAIL', n); if(!c) fail++; });
errors.forEach(e => { fail++; console.log('ERROR', e); });
console.log(`campaigns: ${checks.filter(c => c[1]).length} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
})();
