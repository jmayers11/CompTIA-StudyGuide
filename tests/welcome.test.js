/* First Five Minutes: welcome page, first case, level check, link preview. */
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
const hooked = BASE.replace(/\}\)\(\);\s*$/, '  ;globalThis.__hooks = { shareData, campaignRegistry, cmpAllPassed, jxAnalyticsTop, WF_CASE, WF_MIX, wfIsNew, wfLevelPool, wfLevelScore, wfPlan, wfHome, wfGo, wfMissionPick, wfLevelPick, wfLoad, getS: () => wfS, html: () => document.getElementById("wf-root").innerHTML, getTrack: () => activeTrack, PRACTICE_FORMS, EXPOSURE_SUPPLEMENTAL_SET, exposure, evidenceLoad, hist: () => progressHistory, xp: () => xpState.xp, QUESTION_BANKS, STATIC_QUESTION_BANK, EXPLANATIONS, BACKUP_KEYS };\n})();');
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
const plain = t => String(t).replace(/<[^>]+>/g, ' ');
try{
  let H = boot({});
  ok('a brand-new visitor is new; existing users never see the welcome page', H.wfIsNew() && !boot({ cybersec_track_v1: 'cysa' }).wfIsNew() && !boot({ cybersec_xp_v1: JSON.stringify({ xp: 40, currentStreak: 1, longestStreak: 1, lastActiveDate: null, streakFreezes: 1 }) }).wfIsNew()
    && !boot({ cybersec_progress_v1: JSON.stringify({ quizAttempts: [{ ts: 1, score: 1, total: 2, domainStats: {} }], examAttempts: [] }) }).wfIsNew() && !boot({ cybersec_welcome_v1: JSON.stringify({ seen: 1 }) }).wfIsNew());
  ok('damaged welcome data does not break startup', [ 'null', '[]', '5', '{bad' ].every(v => { const X = boot({ cybersec_welcome_v1: v }); return X.wfIsNew() === true && typeof X.wfLoad() === 'object'; }));
  H = boot({}); H.wfHome(); const home = H.html();
  ok('welcome page: one headline, three ways in, real counts, disclaimer, no pass promise', /Work the incident/.test(home) && ['mission', 'level', 'browse'].every(k => home.includes('data-wf="' + k + '"')) && /Not affiliated with or endorsed by CompTIA/.test(home) && !/guarantee|pass rate|#1|best-selling/i.test(plain(home)));
  const C = H.WF_CASE;
  ok('mission: five decisions, each with a hint and a reason', C.steps.length === 5 && C.steps.every(s => s.q && s.why.length > 40 && s.no.length > 30 && (s.k === 'pick' ? s.rows[s.a] && s.rows.every(r => r.length === s.head.length) : s.o.length === 4 && s.o[s.a])));
  ok('mission: the right option is not given away by length', C.steps.filter(s => s.k === 'choice').every(s => { const L = s.o.map(o => o.length), avg = L.reduce((a, b) => a + b, 0) / 4; return L[s.a] / avg > 0.85 && L[s.a] / avg < 1.15; }));
  ok('mission addresses are documentation ranges', (JSON.stringify(C).match(/\d+\.\d+\.\d+\.\d+/g) || []).every(ip => /^(203\.0\.113|198\.51\.100|192\.0\.2)\./.test(ip)));
  H.wfGo('mission'); H.wfGo('next'); H.wfMissionPick(1);
  ok('a wrong choice gives a hint, not the answer', /Not that one/.test(H.html()) && !H.html().includes('Right first time') && !H.html().includes(C.steps[0].why.slice(0, 30)) && H.getS().i === 0);
  H.wfMissionPick(C.steps[0].a); H.wfGo('next'); C.steps.slice(1).forEach(s => { H.wfMissionPick(s.a); H.wfGo('next'); });
  ok('debrief: honest first-try score, one-time XP, CySA+ track set', /4 of 5/.test(plain(H.html())) && H.getTrack() === 'cysa' && H.wfLoad().mission.r === 4 && H.xp() === 25);
  const x1 = H.xp(); H.wfGo('mission'); H.wfGo('next'); C.steps.forEach(s => { H.wfMissionPick(s.a); H.wfGo('next'); });
  ok('replaying the case gives no extra XP', H.xp() === x1);
  const held = new Set(); H.PRACTICE_FORMS.cysa.forEach(f => Object.values(f.mc).forEach(a => a.forEach(i => held.add(i)))); const id = q => q.oid || H.exposure.qid(q.question), pool = H.wfLevelPool();
  ok('level check never uses a practice exam question and every question has a reason (' + pool.length + ' available)', pool.length > 100 && pool.every(q => !held.has(id(q)) && !H.EXPOSURE_SUPPLEMENTAL_SET.has(id(q)) && q.why && q.correct.length === 1) && Object.keys(H.WF_MIX).every(d => pool.filter(q => q.domain === d).length >= 2 * H.WF_MIX[d]));
  H.wfGo('level'); const S = H.getS(), qs = S.qs, cnt = {}; qs.forEach(it => { cnt[it.q.domain] = (cnt[it.q.domain] || 0) + 1; });
  ok('level check: 15 different questions across all four domains', qs.length === 15 && new Set(qs.map(it => id(it.q))).size === 15 && Object.keys(H.WF_MIX).every(d => cnt[d] === H.WF_MIX[d]));
  const first = qs.map((it, i) => i < 6); qs.forEach((it, i) => { if(i === 0) ok('no answer is shown during the level check', !H.html().includes(it.q.why.slice(0, 40))); H.wfLevelPick(first[i] ? it.q.correct[0] : -1); });
  const R = H.wfLevelScore(qs);
  ok('result: score, domains, plan, reasons and a clear "unofficial" note', R.r === 6 && R.level === 'Starting out' && /6 of 15/.test(plain(H.html())) && /unofficial check/.test(H.html()) && /not whether you'd pass/.test(H.html()) && /Day 7/.test(H.html()) && qs.every(it => H.html().includes('Answer: ')));
  ok('results feed the existing history and evidence log once', H.hist().quizAttempts.length === 1 && H.hist().quizAttempts[0].total === 15 && H.evidenceLoad().ev.length === 15);
  const mk = p => qs.map((it, i) => ({ q: it.q, pick: i < p ? it.q.correct[0] : -1 }));
  ok('levels: Starting out, Building, Strong base', [[3, 'Starting out'], [9, 'Building'], [15, 'Strong base']].every(([n, l]) => H.wfLevelScore(mk(n)).level === l));
  ok('the overlay has its own ID, not one already used in the page', !/id="wf-root"/.test(html) && /r\.id = 'wf-root'/.test(html) && !/r\.id = 'welcome'/.test(html));
  const noWhy = ck => H.QUESTION_BANKS[ck].filter(q => String(q.explanation || '').length < 15);
  ok('every CySA+, Security+ and Network+ question has an explanation', ['cysa', 'security_plus', 'network_plus'].every(ck => H.QUESTION_BANKS[ck].length > 1000 && noWhy(ck).length === 0));
  { const ids = new Set([].concat(H.QUESTION_BANKS.cysa, H.QUESTION_BANKS.network_plus).map(id)); ok('every stored explanation belongs to a question', Object.keys(H.EXPLANATIONS).every(k => ids.has(k)) && Object.values(H.EXPLANATIONS).every(t => t.split(' ').length >= 7)); }
  ok('no question points to an "exam note", "exam tip" or study guide', !Object.values(H.QUESTION_BANKS).some(b => b.some(q => /according to the exam (note|tip)|the exam tip|study guide/i.test(q.question))));
  const sc = H.shareData('case'), rk = H.shareData('rank');
  ok('result cards use real results only', sc && sc.big === H.wfLoad().mission.r + ' of 5' && rk && /^Level \d+$/.test(rk.big) && H.shareData('campaign') === null && boot({ cybersec_track_v1: 'cysa' }).shareData('rank') === null && H.shareData('case') === null);
  { const reg = H.campaignRegistry()[0], ms = {}; reg.missions.forEach(m => { ms[m.id] = { passed: true, attempts: [{ score: 90, passed: true, ts: 1 }] }; });
    const C2 = boot({ cybersec_track_v1: 'cysa', cybersec_campaigns_v1: JSON.stringify({ v: 1, c: { [reg.id]: { missions: ms } } }) }), k = C2.shareData('campaign'); ok('campaign card appears only when every mission is passed', k && k.big === reg.missions.length + ' of ' + reg.missions.length && k.title === reg.title && require('fs').existsSync(require('path').join(__dirname, '..', k.art))); }
  ok('no web address on the cards until the app has its own domain', /const SHARE_URL = '';/.test(html) && !/github\.io/.test(html.slice(html.indexOf('SHARE_START'), html.indexOf('SHARE_END'))));
  ok('every card says it is not a certification; the name is never stored; no upload code', /Not a CompTIA certification or exam score/.test(html) && !/lsSet\([^)]*name/i.test(html.slice(html.indexOf('SHARE_START'), html.indexOf('SHARE_END'))) && !/fetch\(|XMLHttpRequest|sendBeacon/.test(html.slice(html.indexOf('SHARE_START'), html.indexOf('SHARE_END'))));
  ok('welcome data is in Backup/Restore', H.BACKUP_KEYS.includes('cybersec_welcome_v1'));
  ok('link preview: title, description and an image that exists', /property="og:title"/.test(html) && /name="description"/.test(html) && /og:image" content="https:\/\/jmayers11\.github\.io\/CompTIA-StudyGuide\/images\/social-card\.jpg"/.test(html) && fs.existsSync(require('path').join(__dirname, '..', 'images', 'social-card.jpg')));
  ok('boot screen greets new and returning users correctly; welcome page can be reopened from Settings', /WELCOME, ANALYST/.test(html) && /WELCOME BACK/.test(html) && !/NET\+\/SEC\+\/LINUX/.test(html) && /data-act="welcome"/.test(html));
}catch(err){ errors.push(err.message + ' ' + (err.stack || '').split('\n')[1]); }
let fail = 0; checks.forEach(([n, c]) => { console.log(c ? '  ok  ' : 'FAIL', n); if(!c) fail++; });
errors.forEach(e => { fail++; console.log('ERROR', e); });
console.log(`welcome: ${checks.filter(c => c[1]).length} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
