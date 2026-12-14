/* Progression: analyst ranks, mastery-based XP with anti-farming caps, badges (earned ones kept), Home command center and Today's mission. */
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
const hooked = BASE.replace(/\}\)\(\);\s*$/, '  ;globalThis.__hooks = { progRank, nav2Rank, rankBadgeSvg, evidenceAdd, progOnce, progQuizBonus, progExamBonus, progFlashXp, BADGE_DEFS, progRenderBadges, progCommandCenterHtml, progKpis, buildTodayPlan, BACKUP_KEYS, progRankLadderHtml, xp: () => xpState.xp, todayDateStr };\n})();');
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
    let H = boot({ cybersec_track_v1: 'cysa', cybersec_xp_v1: JSON.stringify({ xp: 1340, currentStreak: 3, longestStreak: 8, lastActiveDate: null, streakFreezes: 0 }) });
    ok('existing XP is kept (1340 XP is level 6, Junior Analyst)', H.xp() === 1340 && H.nav2Rank(6) === 'Junior Analyst');
    ok('six rank bands in order', ['Recruit','Recruit','Junior Analyst','Junior Analyst','SOC Analyst','SOC Analyst','Threat Hunter','Incident Commander','Redtail Elite','Redtail Elite'].join() === [1,4,5,9,10,19,20,30,40,55].map(l => H.progRank(l).name).join());
    ok('rank colors: gray, blue, green, purple, amber, red', [1,5,10,20,30,40].map(l => H.progRank(l).color).join() === '#8b97ae,#4f8ff7,#22c55e,#a78bfa,#f59e0b,#ef4444');
    ok('shield insignia has one pip per tier and a white diamond', [1,2,3,4,5,6].every(t => (H.rankBadgeSvg(t).match(/<circle /g) || []).length === t) && /fill="#fff"/.test(H.rankBadgeSvg(3)));
    let x0 = H.xp(); H.evidenceAdd('quiz', 'cysa', 'p-q1', '1.1', 1, 0); await tick();
    ok('first-attempt correct answer earns 4 XP', H.xp() - x0 === 4);
    x0 = H.xp(); H.evidenceAdd('exam', 'cysa', 'p-q2', '1.1', 1, 0); H.evidenceAdd('exam', 'cysa', 'p-q3', '1.2', 0.5, 0); await tick();
    ok('exam items earn 5 XP, partial credit scales it, and rows are batched into one award', H.xp() - x0 === 5 + 3);
    x0 = H.xp(); H.evidenceAdd('quiz', 'cysa', 'p-q4', '1.1', 0, 0); await tick();
    ok('a wrong answer earns nothing', H.xp() === x0);
    x0 = H.xp(); for(let i = 0; i < 40; i++) H.evidenceAdd('quiz', 'cysa', 'p-q1', '1.1', 1, 0); await tick();
    ok('repeating a known item is capped at 25 XP a day', H.xp() - x0 === 25);
    H = boot({ cybersec_track_v1: 'cysa' });
    x0 = H.xp(); H.evidenceAdd('quiz', 'cysa', 'p-f1', '2.1', 0, 0); H.evidenceAdd('quiz', 'cysa', 'p-f1', '2.1', 1, 0); H.evidenceAdd('quiz', 'cysa', 'p-f1', '2.1', 1, 0); await tick();
    ok('fixing a missed question (two right in a row) earns 6 XP', H.xp() - x0 === 1 + 6);
    x0 = H.xp(); H.evidenceAdd('quiz', 'cysa', 'p-f1', '2.1', 0, 0); H.evidenceAdd('quiz', 'cysa', 'p-f1', '2.1', 1, 0); H.evidenceAdd('quiz', 'cysa', 'p-f1', '2.1', 1, 0); await tick();
    ok('missing on purpose and fixing again does not pay the fix bonus twice', H.xp() - x0 === 1);
    x0 = H.xp(); H.progOnce('rp:s1:p1', 15); H.progOnce('rp:s1:p1', 15); H.progOnce('ri:s1:p1', 0);
    ok('lab phases and decisions pay once; a wrong decision pays nothing', H.xp() - x0 === 15 && H.progOnce('ri:s1:p1', 10) === 10 && H.progOnce('ri:s1:p1', 10) === 0);
    ok('quiz completion bonus only for 5+ questions, capped at 30 a day', H.progQuizBonus(4) === 0 && [1,2,3,4,5,6,7].map(() => H.progQuizBonus(10)).join() === '5,5,5,5,5,5,0');
    ok('exam pass bonus is paid once per exam form', H.progExamBonus('cysa', 3, 85, true) === 75 && H.progExamBonus('cysa', 3, 85, true) === 25 && H.progExamBonus('cysa', 4, 85, false) === 25);
    ok('flashcards pay only when new or due, capped', H.progFlashXp(false, 'easy') === 0 && H.progFlashXp(true, 'again') === 0 && H.progFlashXp(true, 'good') === 2);
    ok('XP ledger is in the backup', H.BACKUP_KEYS.includes('cybersec_xpl_v1') && /OBJ = \['cybersec_nav_v1', 'cybersec_xpl_v1'/.test(html));
    ok('old badges kept and 9 mastery badges added', H.BADGE_DEFS.length === 17 && ['Level 5','Exam Passer','Cold Run Cleared','PBQ Operator','Full Spectrum','Misconceptions Cleared','30-Day Discipline'].every(t => H.BADGE_DEFS.some(b => b.title === t)));
    H = boot({ cybersec_track_v1: 'cysa', cybersec_badges_seen_v1: JSON.stringify(['Level 5']) });
    const bh = H.progRenderBadges();
    ok('an earned badge stays earned even if its condition no longer holds', /badge-tile unlocked[^"]*" title="Reach Level 5/.test(bh) && !/[\u{1F300}-\u{1FAFF}]/u.test(bh));
    const cc = H.progCommandCenterHtml({ cta: 'Next lesson', label: 'Lesson 1', go(){} });
    ok('command center: rank greeting, five KPIs, Continue training, unofficial label', /Welcome back, Recruit\./.test(cc) && (cc.match(/class="cc-kpi /g) || []).length === 5 && /id="hh-continue"/.test(cc) && /Continue training/.test(cc) && /not official CompTIA results/.test(cc));
    ok('KPIs cover readiness, unseen accuracy, average score, streak, certification progress', H.progKpis().map(k => k.k).join() === 'ready,fresh,avg,streak,cert');
    ok('rank ladder lists all six ranks and explains XP', (H.progRankLadderHtml().match(/class="rk-row/g) || []).length === 6 && /first try/.test(H.progRankLadderHtml()));
    { const m = /function secBannerList\(\)\{ return (\[.*?\]); \}/.exec(html), list = m ? JSON.parse(m[1]) : null, fs = require('fs'), path = require('path');
      ok('section banners: listed only when both image sizes exist (no placeholders)', Array.isArray(list) && list.every(b => [1400, 720].every(w => fs.existsSync(path.join(__dirname, '..', 'images', 'sections', b.key + '-' + w + '.webp'))))); }
    const d = new Date(Date.now() + 5 * 86400000), ds = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
    H = boot({ cybersec_track_v1: 'cysa', cybersec_exam_date_v1: ds });
    const plan = H.buildTodayPlan();
    ok("Today's mission puts a close exam date first", /Exam in 5 days/.test(plan[0].title) && plan.length <= 4 && plan.some(p => /Practice Exam 1\b/.test(p.title)));
  }catch(err){ errors.push(err.message + ' ' + (err.stack || '').split('\n')[1]); }
  let fail = 0; checks.forEach(([n, c]) => { console.log(c ? '  ok  ' : 'FAIL', n); if(!c) fail++; });
  errors.forEach(e => { fail++; console.log('ERROR', e); });
  console.log(`progression: ${checks.filter(c => c[1]).length} passed, ${fail} failed`);
  process.exit(fail ? 1 : 0);
})();
