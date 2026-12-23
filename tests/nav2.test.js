/* JIRSN sidebar (nav2): structure, coverage of every tab, preserved controls, storage, Redtail, Data Management. Behaviour was also checked in a real browser (all tracks, every item, rail, sections, dialogs). */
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
const hooked = BASE.replace(/\}\)\(\);\s*$/, '  ;globalThis.__hooks = { nav2Essentials, nav2SimpleTabs, nav2SetSimple, nav2Save, mSubnavTabs, NAV_LAYOUTS, TRACKS, nav2Meta, nav2Rank, nav2Load, dataSheetHtml, settingsSheetHtml, M_TAB_NAMES, NAV_LAYOUTS, BACKUP_KEYS, ONBOARDING_STEPS };\n})();');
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
try{
  const H = boot({ cybersec_track_v1: 'cysa', cybersec_nav_v1: '{"rail":"yes","closed":"oops"}' });
  const M = H.nav2Meta();
  const tabs = Object.keys(H.M_TAB_NAMES);
  const btnTabs = new Set([...html.matchAll(/class="tab-btn[^"]*" data-tab="([a-z]+)"/g)].map(m => m[1]));
  ok('every tab button has a label and a Lucide icon', [...btnTabs].every(t => M.labels[t] && M.icons[t]));
  const placed = new Set([].concat(...M.sections.map(s => s[2])));
  ok('every tab is placed in a named section (none left only to More Tools)', [...btnTabs].every(t => placed.has(t)));
  ok('sections follow the three pillars (Academy, Operations, Certification)', M.sections.map(s => s[1]).join('|') === 'Workspace|Academy · Learn|Operations · Apply|Certification · Validate|Career');
  ok('System actions: Settings, Appearance, Data Management, Keyboard Shortcuts, App Tour, plus Binary/Decimal', ['settings', 'appearance', 'data', 'shortcuts', 'tour', 'binary'].every(a => M.acts.some(x => x[0] === a)));
  ok('no emoji in nav labels', Object.values(M.labels).concat(M.acts.map(a => a[1])).every(l => !/[\u{1F300}-\u{1FAFF}☀-➿]/u.test(l)));
  ok('every certification track has selector text', Object.keys(M.certs).length === 7 && Object.values(M.certs).every(c => c[0] && c[2]));
  ok('analyst rank is derived from level', H.nav2Rank(1) === 'Recruit' && H.nav2Rank(4) === 'Recruit' && H.nav2Rank(5) === 'Junior Analyst' && H.nav2Rank(12) === 'SOC Analyst' && H.nav2Rank(25) === 'Threat Hunter' && H.nav2Rank(30) === 'Incident Commander' && H.nav2Rank(40) === 'Redtail Elite');
  // simple menu
  const tr = Object.keys(H.TRACKS), flat = t => [].concat(...H.nav2Essentials(t).map(x => x[2]));
  ok('simple menu: 9 to 11 real tools per certification, no repeats, plain section names', tr.every(t => { const f = flat(t); return f.length >= 9 && f.length <= 11 && new Set(f).size === f.length && f.every(k => btnTabs.has(k)); }) && H.nav2Essentials('cysa').map(x => x[1]).join() === 'Start,Learn,Practice,Exams,Progress');
  ok('existing users keep the full menu', boot({ cybersec_track_v1: 'cysa' }).nav2Load().simple === false && boot({ cybersec_track_v1: 'cysa', cybersec_nav_v1: '{"rail":true,"closed":["more"]}' }).nav2Load().simple === false);
  ok('damaged simple-menu data is ignored', (() => { const X = boot({ cybersec_track_v1: 'cysa', cybersec_nav_v1: '{"simple":"yes","used":"x"}' }).nav2Load(); return X.simple === false && Array.isArray(X.used); })());
  const Z = boot({ cybersec_track_v1: 'cysa', cybersec_nav_v1: '{"rail":true,"closed":["more"],"simple":true,"used":["acronyms"]}' });
  ok('phone sub-tabs match the simple menu, plus opened tools', (() => { const a = Z.mSubnavTabs('quizzes'); return a.includes('quizzes') && a.includes('soc') && a.includes('campaigns') && a.includes('acronyms') && !a.includes('analyst') && !a.includes('cmdquery'); })());
  Z.nav2SetSimple(false);
  ok('switching to the full menu keeps other menu settings', (() => { const a = Z.nav2Load(); return a.simple === false && a.rail === true && a.used.join() === 'acronyms' && Z.mSubnavTabs('quizzes').includes('analyst'); })());
  ok('menu switch in Settings and a Show all button in the menu', /data-set="menu"/.test(Z.settingsSheetHtml()) && /data-menu', 'full'/.test(html));
  const st = H.nav2Load();
  ok('corrupted nav preferences fall back safely', typeof st.rail === 'boolean' && Array.isArray(st.closed));
  ok('nav preference key is backed up', H.BACKUP_KEYS.includes('cybersec_nav_v1'));
  ok('nav preference key is covered by storage repair', /const OBJ = \['cybersec_nav_v1',/.test(html));
  const ds = H.dataSheetHtml();
  ok('Data Management has backup, restore, export and import', ['backup', 'restore', 'export', 'import'].every(a => ds.includes('data-act="' + a + '"')) && /Data Management/.test(ds));
  const ss = H.settingsSheetHtml();
  ok('Settings has an Appearance group with Redtail', /id="st-appearance"/.test(ss) && /data-v="redtail"/.test(ss));
  ok('Settings links to Data Management instead of loose data buttons', /data-act="data"/.test(ss) && !/data-act="backup"/.test(ss));
  ok('Redtail theme is defined and applied by applyTheme', /body\.theme-redtail\{/.test(html) && /if\(name === 'redtail'\) document\.body\.classList\.add\('theme-redtail'\)/.test(html));
  ok('onboarding tour points at elements that exist', H.ONBOARDING_STEPS.every(s => { const m = /^#([\w-]+)$/.exec(s.selector); return !m || html.includes('id="' + m[1] + '"'); }));
}catch(err){ errors.push('nav2: ' + err.message + ' ' + (err.stack || '').split('\n')[1]); }
// static structure
ok('sidebar shell with brand, certification selector and search', /<div id="sidebar" class="nav2">/.test(html) && /id="nav2-brand"/.test(html) && /id="nav2-cert-btn" aria-haspopup="listbox"/.test(html) && /id="command-palette-hint" class="nav2-search"/.test(html));
ok('navigation landmark kept', /id="tab-bar" role="navigation" aria-label="Main sections"/.test(html));
ok('collapsible rail button with state', /id="nav2-rail-btn"[^>]*aria-controls="sidebar"[^>]*aria-expanded=/.test(html));
ok('JIRSN emblem in the sidebar brand', /class="nav2-logo" src="icons\/icon-192\.png"/.test(html));
ok('footer for level, rank and XP', /id="nav2-foot"/.test(html) && /role="progressbar" aria-label="XP toward level/.test(html));
ok('original controls kept (hidden) so their handlers still work', ['backup-data-btn', 'restore-data-btn', 'export-md-btn', 'import-md-btn', 'restore-data-input', 'import-md-input', 'switch-track-btn', 'binary-chart-btn', 'replay-tour-btn', 'shortcuts-hint-btn', 'settings-open-btn', 'sound-toggle-btn', 'density-toggle-btn', 'text-size-btn', 'acr-expand-btn', 'dyslexia-toggle-btn'].every(id => html.includes('id="' + id + '"')) && /id="nav2-legacy" hidden/.test(html));
ok('260px sidebar, 64px rail, 36-40px rows', /#sidebar\.nav2\{ width:260px;/.test(html) && /body\.nav-rail:not\(\.m-shell\) #sidebar\.nav2\{ width:64px;/.test(html) && /min-height:38px/.test(html));
ok('visible focus on nav rows, sections and selector', /#sidebar\.nav2 \.tab-btn:focus-visible/.test(html) && /\.nav2-sec-head:focus-visible/.test(html) && /#nav2-cert-btn:focus-visible/.test(html));
ok('thin scrollbar replaces the glowing one', /::-webkit-scrollbar\{ width:8px; height:8px; \}/.test(html) && /scrollbar-width:thin/.test(html));
ok('scanlines reduced', /--scan-line:rgba\(var\(--accent-rgb\),0\.012\)/.test(html));
ok('Lucide icons embedded with attribution (offline)', /Icons: Lucide \(https:\/\/lucide\.dev\), ISC License/.test(html));
ok('tab side panels move into the main area on all screen sizes', /nav2: the tab's own controls live in the main area/.test(html) && /dashboard: 'dashboard-tab', readiness: 'readiness-tab' \}/.test(html));
ok('server-room background on dark themes, with an Appearance switch and saved choice', /body\.bg-image:not\(\.theme-light\) #main::before\{/.test(html) && /images\/bg-server-1376\.webp/.test(html) && /sw\('bgimg'/.test(html) && /'cybersec_bg_v1',[^\n]*EXAM_DATE_KEY/.test(html));
ok('background images exist and are cached best-effort', ['images/bg-server-1376.webp', 'images/bg-server-900.webp'].every(f => require('fs').existsSync(require('path').join(__dirname, '..', f))) && /'\.\/images\/bg-server-900\.webp'/.test(require('fs').readFileSync(require('path').join(__dirname, '..', 'sw.js'), 'utf8')));
let fail = 0; checks.forEach(([n, c]) => { if(!c){ fail++; console.log('FAIL', n); } });
errors.forEach(e => { fail++; console.log('ERROR', e); });
console.log(`nav2: ${checks.filter(c => c[1]).length} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
