/* JIRSN redesign: page headers for every section, Progress Analytics top (weekly vs lifetime, recommendation hidden when empty), dialog thumbnails. */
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
const hooked = BASE.replace(/\}\)\(\);\s*$/, '  ;globalThis.__hooks = { jxPages, jxAnalyticsTop, jxPanelId, M_TAB_NAMES, jxNoteDomains, jxNoteFilter, jxFcDecks, visibleNotes, fcCollectBankCards, RECALL_CARDS, setTrack: t => { activeTrack = t; } };\n})();');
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
  const H = boot({ cybersec_track_v1: 'cysa' }), fs = require('fs'), path = require('path'), P = H.jxPages();
  const tabs = [...html.matchAll(/class="tab-btn[^"]*" data-tab="([a-z]+)"/g)].map(m => m[1]);
  ok('every section except Home and Operations Campaigns gets a JIRSN header', tabs.filter(t => t !== 'home' && t !== 'campaigns').every(t => t in P) && !('home' in P) && !('campaigns' in P));
  ok('header artwork exists for every section and utility dialog', Object.keys(P).concat(['settings', 'data', 'shortcuts', 'binary']).every(k => fs.existsSync(path.join(__dirname, '..', 'assets', 'jirsn', 'headers', k + '.webp')) && fs.existsSync(path.join(__dirname, '..', 'assets', 'jirsn', 'cards', k + '.webp'))));
  ok('every header maps to a real panel or the notes view', Object.keys(P).every(k => k === 'notes' || html.includes('id="' + H.jxPanelId(k) + '"')));
  const base = { totalGraded: 50, overallAccuracy: 64, examsTaken: 2, avgExamScore: 650, examsPassed: 0, reviewQueueCount: 7 };
  const empty = H.jxAnalyticsTop(Object.assign({ digest: { domainList: [], questionsThisWeek: 0, sessionsThisWeek: 0 } }, base));
  ok('no results this week: no recommendation, an honest empty state', !/Recommended practice/.test(empty) && /No domain results this week yet/.test(empty) && /jx-duo one/.test(empty));
  const wk = H.jxAnalyticsTop(Object.assign({ digest: { domainList: [{ key: 'secops', label: '1.0 Security Operations', pct: 61, correct: 22, total: 36 }, { key: 'vulnmgmt', label: '2.0 Vulnerability Management', pct: 74, correct: 28, total: 38 }], questionsThisWeek: 95, sessionsThisWeek: 2 } }, base));
  ok('weekly results by domain are shown separately from lifetime accuracy', /This week/.test(wk) && /1\.0 Security Operations/.test(wk) && /Lifetime accuracy by domain is further down/.test(wk) && /64%/.test(wk) && /Lifetime, all quizzes and exams/.test(wk));
  ok('weakest domain links to the quiz flow', /Recommended practice/.test(wk) && /61%/.test(wk) && /data-jxdom="/.test(wk));
  ok('KPIs use real values and label scores as unofficial', /650/.test(wk) && /0 \/ 2/.test(wk) && /Unofficial practice estimate/.test(wk) && />7</.test(wk));
  ok('Progress Analytics keeps heatmap, trends, radar, history, refresh and moves the old gauges into a details section', /jxAnalyticsTop\(\{ digest,/.test(html) && /renderActivityHeatmap\(\)/.test(html) && /renderScoreTrendChart\(\)/.test(html) && /renderDomainRadarChart\(domainStats\)/.test(html) && /Additional study metrics/.test(html) && /dashboard-refresh-btn/.test(html));
  ok('dialog thumbnails: settings, data management, shortcuts and binary', /cards\/settings\.webp/.test(html) && /cards\/data\.webp/.test(html) && /cards\/shortcuts\.webp/.test(html) && /cards\/binary\.webp/.test(html));
  ok('the design preview itself is not loaded into the app', !/pages\.js/.test(html) && !/JIRSN • Preview/.test(html));
  // Study Notes domain chooser
  const mk = (i, cert, dom) => ({ id: 'n' + i, name: 'N' + i, content: 'x', tags: [], examCert: cert, examDomain: dom, created: i, updated: i });
  const seedNotes = [mk(1,'cysa','secops'), mk(2,'cysa','secops'), mk(3,'cysa','vulnmgmt'), mk(4,'cysa',''), mk(5,'cysa','threats'), mk(6,'security_plus','general')];
  const N = boot({ cybersec_track_v1: 'cysa', cybersec_notes_v1: JSON.stringify(seedNotes) });
  const D = N.jxNoteDomains(), cnt = k => (D.doms.find(d => d.key === k) || {}).n;
  ok('notes chooser counts only this track\'s notes, per official domain', D.total === 5 && D.doms.length === 4 && cnt('secops') === 2 && cnt('vulnmgmt') === 1 && cnt('ir_mgmt') === 0 && D.other === 2);
  const all = N.visibleNotes();
  N.jxNoteFilter.s = { track: 'cysa', dom: 'secops' };
  ok('picking a domain filters the list to that domain', N.jxNoteFilter(all).map(n => n.id).join() === 'n1,n2');
  N.jxNoteFilter.s = { track: 'cysa', dom: '_other' };
  ok('"Other notes" holds notes with no domain or another track\'s domain', N.jxNoteFilter(all).map(n => n.id).join() === 'n4,n5');
  N.jxNoteFilter.s = { track: 'cysa', dom: '' };
  ok('"All notes" leaves the list unfiltered', N.jxNoteFilter(all).length === 5);
  N.jxNoteFilter.s = { track: 'security_plus', dom: 'general' };
  ok('a domain picked on another track does not filter this one', N.jxNoteFilter(all).length === 5);
  ok('notes chooser sits above the list and the filter runs inside renderList before tag filtering', /id="jx-note-domains"[^>]*><\/div>\s*<div id="note-list">/.test(html) && /jxRenderNoteDomains\(\); \}catch\(e\)\{\}\s*let filtered = visibleNotes\(\)[^\n]*\n\s*try\{ filtered = jxNoteFilter\(filtered\)/.test(html));
  // Flashcards deck chooser
  const F = N.jxFcDecks(), byK = k => F.find(d => d.k === k);
  ok('flashcard decks: My notes, Quick Recall, Built-in bank, Due for review, Acronyms', F.map(d => d.k).join() === 'terms,recall,bank,due,acronyms');
  ok('deck counts come from the real card sources', byK('recall').n === N.RECALL_CARDS.length && byK('bank').n === N.fcCollectBankCards().length && byK('bank').n > 0 && typeof byK('due').n === 'number' && byK('acronyms').n > 0);
  ok('deck cards drive the existing source buttons and Acronyms opens its own page', /\.fc-source-btn\[data-value="' \+ k \+ '"\]'\)/.test(html) && /switchTab\('acronyms'\)/.test(html) && /id="jx-fc-decks"[^>]*><\/div>\s*<div class="fc-toolbar">/.test(html));
}catch(err){ errors.push(err.message + ' ' + (err.stack || '').split('\n')[1]); }
let fail = 0; checks.forEach(([n, c]) => { console.log(c ? '  ok  ' : 'FAIL', n); if(!c) fail++; });
errors.forEach(e => { fail++; console.log('ERROR', e); });
console.log(`jirsn: ${checks.filter(c => c[1]).length} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
