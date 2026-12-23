"""JIRSN CyberSec Academy sidebar (nav2). Edits the build base so academy_src/build.py carries it.
Usage: python tools/inject_nav2.py   (then python academy_src/build.py)
Safe to re-run: CSS and JS are replaced between their markers; one-off edits are skipped once applied.
Sources: tools/nav2/nav2.css, tools/nav2/nav2.js.
"""
import os, re
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(APP, 'index_backup_2026-12-01_before-academy.html')
SRC = os.path.join(APP, 'tools', 'nav2')
h = open(BASE, encoding='utf-8').read()

def once(old, new, tag):
    global h
    if tag in h: return
    assert h.count(old) == 1, ('anchor not unique', h.count(old), old[:80])
    h = h.replace(old, new)

def block(start, end, content, anchor_before):
    """Replace the text between start/end markers, or insert it before anchor_before the first time."""
    global h
    if start in h:
        a = h.index(start); b = h.index(end, a) + len(end)
        h = h[:a] + content.strip('\n') + h[b:]
    else:
        assert h.count(anchor_before) == 1, anchor_before[:60]
        h = h.replace(anchor_before, content.rstrip('\n') + '\n' + anchor_before)

# ---------- 1) sidebar markup ----------
if 'id="nav2-shell"' not in h:
    s = h.index('<div id="sidebar">\n  <div id="sidebar-header">\n')
    t = h.index('    <div id="tab-bar" role="navigation" aria-label="Main sections">\n', s)
    old_head = h[s:t]
    leg_start = old_head.index('    <div id="theme-picker"')
    legacy = old_head[leg_start:]
    legacy = re.sub(r'\s*<div id="command-palette-hint"[^\n]*</div>', '', legacy)
    assert 'command-palette-hint' not in legacy
    head = ('<div id="sidebar" class="nav2">\n  <div id="nav2-shell">\n'
            '    <div class="nav2-top">\n'
            '      <div class="nav2-brand" id="nav2-brand">\n'
            '        <img class="nav2-logo" src="icons/icon-192.png" alt="" width="36" height="36">\n'
            '        <div class="nav2-brand-text"><div class="nav2-brand-name">JIRSN CYBERSEC</div><div class="nav2-brand-sub">CERTIFICATION ACADEMY</div></div>\n'
            '        <button type="button" id="nav2-rail-btn" class="nav2-iconbtn" aria-controls="sidebar" aria-expanded="true" aria-label="Collapse sidebar"></button>\n'
            '      </div>\n'
            '      <div id="sys-status-line"><span class="status-led" id="sys-led"></span><span>SYSTEM ONLINE</span><span id="sys-clock"></span></div>\n'
            '      <div class="nav2-cert">\n'
            '        <button type="button" id="nav2-cert-btn" aria-haspopup="listbox" aria-expanded="false" aria-controls="nav2-cert-pop"><span class="nav2-cert-ic" aria-hidden="true">?</span><span class="nav2-cert-text"><span class="nav2-cert-k">Active certification</span><span class="nav2-cert-name" id="nav2-cert-name">Choose a certification</span><span class="nav2-cert-sub" id="nav2-cert-sub"></span></span><span class="nav2-cert-chev" aria-hidden="true"></span></button>\n'
            '        <div id="nav2-cert-pop" role="listbox" aria-label="Certification" hidden></div>\n'
            '      </div>\n'
            '      <button type="button" id="command-palette-hint" class="nav2-search" data-tip="Quick search (Ctrl+K)" aria-label="Quick search (Ctrl+K)"><span class="nav2-search-ic" aria-hidden="true"></span><span class="nav2-search-t">Quick search</span><kbd class="nav2-kbd" id="nav2-kbd">Ctrl K</kbd></button>\n'
            '    </div>\n'
            '    <div class="nav2-scroll" id="nav2-scroll">\n')
    h = h[:s] + head + h[t:]
    tail_old = '      </div>\n    </div>\n  </div>\n\n  <div id="home-tab">'
    assert h.count(tail_old) == 1
    tail_new = ('      </div>\n    </div>\n    </div>\n'
                '    <div class="nav2-foot" id="nav2-foot"></div>\n'
                '    <div id="nav2-legacy" hidden>\n' + legacy.rstrip() + '\n    </div>\n'
                '  </div>\n\n  <div id="home-tab">')
    h = h.replace(tail_old, tail_new)

# ---------- 2) CSS ----------
css = open(os.path.join(SRC, 'nav2.css'), encoding='utf-8').read()
block('  /* NAV2_CSS_START', '/* NAV2_CSS_END */', css, '</style>')

# ---------- 3) JS module (before the boot sequence) ----------
js = open(os.path.join(SRC, 'nav2.js'), encoding='utf-8').read()
block('  /* NAV2_START', '/* NAV2_END */', js, '  /* ---------- Boot sequence ---------- */\n')

# ---------- 4) wiring into existing code ----------
# track layout now builds the new sections (buttons are moved, not recreated)
if 'nav2BuildSections(track);' not in h:
    a = h.index('  function layoutTabsForTrack(track){'); b = h.index('  /* NAV_LAYOUT_END */')
    h = h[:a] + ('  function layoutTabsForTrack(track){\n    try{ applyTrackUiExtras(track); }catch(e){}\n'
                 '    nav2BuildSections(track);\n  }\n') + h[b:]
once('  function switchTab(tab){\n    currentView = tab;\n',
     '  function switchTab(tab){\n    currentView = tab;\n    try{ nav2Sync(tab); }catch(e){}\n', 'nav2Sync(tab); }catch(e){}\n')
once("    document.body.classList.remove('theme-light', 'theme-violet');\n    if(name === 'light') document.body.classList.add('theme-light');\n    if(name === 'violet') document.body.classList.add('theme-violet');",
     "    document.body.classList.remove('theme-light', 'theme-violet', 'theme-redtail');\n    if(name === 'light') document.body.classList.add('theme-light');\n    if(name === 'violet') document.body.classList.add('theme-violet');\n    if(name === 'redtail') document.body.classList.add('theme-redtail');",
     "if(name === 'redtail')")
once("  function persistXpState(){\n    lsSet(XP_KEY, JSON.stringify(xpState));\n  }",
     "  function persistXpState(){\n    lsSet(XP_KEY, JSON.stringify(xpState));\n    try{ nav2Footer(); }catch(e){}\n  }", 'try{ nav2Footer(); }catch(e){}\n  }')
once("b.textContent = open ? '✕' : '☰';", "b.innerHTML = navIcon(open ? 'x' : 'menu');", "b.innerHTML = navIcon(open ? 'x' : 'menu');")
once("e.target.closest('.tab-btn, #switch-track-btn, #cram-sheet-btn, #replay-tour-btn')",
     "e.target.closest('.tab-btn, #switch-track-btn, #cram-sheet-btn, #replay-tour-btn, #command-palette-hint')", "#replay-tour-btn, #command-palette-hint')")
once("  const M_MOVE_SECTIONS = { notes: 'notes-tab', planner: 'planner-tab', cram: 'cram-tab' };",
     "  const M_MOVE_SECTIONS = { notes: 'notes-tab', planner: 'planner-tab', cram: 'cram-tab', dashboard: 'dashboard-tab', readiness: 'readiness-tab' };", "dashboard: 'dashboard-tab', readiness: 'readiness-tab' };")
once("""    mRestoreMoved();
    if(shell){
      mSetDrawer(false);
      const id = M_MOVE_SECTIONS[tab], el = id && document.getElementById(id), box = document.getElementById('m-tabctx');
      if(el && box){ const marker = document.createComment('m-shell:' + id); el.parentNode.insertBefore(marker, el); box.appendChild(el); mMoved = { el, marker }; }
    }""", """    mRestoreMoved();
    if(shell) mSetDrawer(false);
    { /* nav2: the tab's own controls live in the main area on every screen size */
      const id = M_MOVE_SECTIONS[tab], el = id && document.getElementById(id), box = document.getElementById('m-tabctx');
      if(el && box){ const marker = document.createComment('m-shell:' + id); el.parentNode.insertBefore(marker, el); box.appendChild(el); mMoved = { el, marker }; }
      document.body.classList.toggle('nav2-ctxcol', !shell && !!(el && box) && (tab === 'notes' || tab === 'planner'));
    }""", 'nav2: the tab\'s own controls live in the main area')
once("    if(tr) tr.textContent = badge ? badge.textContent.replace(/\\s*track$/i, '') : '';",
     "    if(tr) tr.textContent = (typeof nav2CertCode === 'function' && activeTrack) ? nav2CertCode() : (badge ? badge.textContent.replace(/\\s*track$/i, '') : '');",
     "typeof nav2CertCode === 'function'")
# Settings: Appearance group with Redtail, data actions move into Data Management
once("    const theme = document.body.classList.contains('theme-light') ? 'light' : document.body.classList.contains('theme-violet') ? 'violet' : 'dark';",
     "    const theme = document.body.classList.contains('theme-light') ? 'light' : document.body.classList.contains('theme-violet') ? 'violet' : document.body.classList.contains('theme-redtail') ? 'redtail' : 'dark';",
     "contains('theme-redtail') ? 'redtail'")
once('<div class="st-group">Display</div>', '<div class="st-group" id="st-appearance">Appearance</div>', 'id="st-appearance"')
once("[['dark', 'Dark'], ['light', 'Light'], ['violet', 'Violet']]", "[['dark', 'Dark'], ['light', 'Light'], ['violet', 'Violet'], ['redtail', 'Redtail']]", "['redtail', 'Redtail']")
h = h.replace('<h2 id="st-title">⚙️ Settings</h2>', '<h2 id="st-title">Settings</h2>')
once("""      <div class="st-group">Your data</div>
      <div class="st-note">Everything is saved on this device only. Back up regularly, and restore the file on another device to move your progress.</div>
      <div class="st-actions"><button type="button" class="btn st-btn" data-act="backup">💾 Back up</button><button type="button" class="btn st-btn" data-act="restore">📤 Restore</button><button type="button" class="btn st-btn" data-act="export">📄 Export notes</button><button type="button" class="btn st-btn" data-act="import">📥 Import notes</button></div>""",
     """      <div class="st-group">Your data</div>
      ${row('Data Management', 'Back up, restore, export or import your notes and progress.', '<button type="button" class="btn st-btn" data-act="data">Open</button>')}""",
     "'Data Management', 'Back up, restore")
once("          else if(act){ const map = {",
     "          else if(act === 'data' || act === 'back'){ ov.innerHTML = act === 'data' ? dataSheetHtml() : settingsSheetHtml(); const f = document.getElementById('st-close'); if(f && f.focus) f.focus(); return; }\n          else if(act){ const map = {",
     "act === 'data' || act === 'back'")
once("      ${row('Sound effects', '', sw('sound', !!soundEnabled))}",
     "      ${row('Background image', 'Server-room backdrop behind pages (dark themes).', sw('bgimg', document.body.classList.contains('bg-image')))}\n      ${row('Sound effects', '', sw('sound', !!soundEnabled))}", "sw('bgimg',")
once("          else if(k === 'sound') toggleSound();", "          else if(k === 'sound') toggleSound();\n          else if(k === 'bgimg') nav2SetBg(!document.body.classList.contains('bg-image'), true);", "else if(k === 'bgimg')")
# onboarding tour points at the new sidebar
a = h.index('  const ONBOARDING_STEPS = ['); b = h.index('  ];', a) + 4
h = h[:a] + """  const ONBOARDING_STEPS = [
    { selector: '#nav2-brand', title: 'Welcome to JIRSN CyberSec Academy', desc: 'Your study command center: lessons, notes, flashcards, practice exams and labs. It works offline and saves everything on this device.' },
    { selector: '#nav2-cert-btn', title: 'Your certification', desc: 'Switch between CySA+, Security+, Network+ and the other tracks here. Notes and progress stay with each track.' },
    { selector: '#command-palette-hint', title: 'Quick search', desc: 'Press Ctrl+K (or Cmd+K on Mac) anywhere to search notes, flashcards, questions and PBQs, or jump to any section.' },
    { selector: '#tab-bar', title: 'Navigation', desc: 'Everything is grouped into three pillars: Academy to learn, Operations to apply it in hands-on simulations, and Certification to validate with practice exams. Career and System sit below. Click a section title to collapse it, or use the panel button at the top to shrink the sidebar to icons.' },
    { selector: '#nav2-foot', title: 'Your progress', desc: 'Your level, analyst rank and XP toward the next level. Settings and Data Management are one click away here too.' }
  ];""" + h[b:]
# new storage key: backed up and covered by storage repair
once('THEME_KEY, EXAM_DATE_KEY,', "THEME_KEY, 'cybersec_nav_v1', EXAM_DATE_KEY,", "THEME_KEY, 'cybersec_nav_v1',")
once("THEME_KEY, 'cybersec_nav_v1', EXAM_DATE_KEY,", "THEME_KEY, 'cybersec_nav_v1', 'cybersec_bg_v1', EXAM_DATE_KEY,", "'cybersec_nav_v1', 'cybersec_bg_v1'")
once("    const OBJ = ['cybersec_progress_v1',", "    const OBJ = ['cybersec_nav_v1', 'cybersec_progress_v1',", "const OBJ = ['cybersec_nav_v1',")

# ---------- 5) progression + Home command center (tools/nav2/progress.js) ----------
pj = open(os.path.join(SRC, 'progress.js'), encoding='utf-8').read()
block('  /* PROG_START', '/* PROG_END */', pj, '  /* ---------- Boot sequence ---------- */\n')
# mastery XP from the evidence log
once("      const c = Math.max(0, Math.min(1, +credit || 0));\n      d.ev.push(",
     "      const c = Math.max(0, Math.min(1, +credit || 0)), wasRes = d.resolved[key] !== undefined;\n      d.ev.push(", "wasRes = d.resolved[key] !== undefined;")
once("      if(c < 1 && d.resolved[key] !== undefined) delete d.resolved[key];\n      evidenceSave();\n",
     "      if(c < 1 && d.resolved[key] !== undefined) delete d.resolved[key];\n      evidenceSave();\n      if(typeof progOnEvidence === 'function') progOnEvidence(src, key, c, first, !wasRes && d.resolved[key] !== undefined);\n",
     "progOnEvidence(src, key, c, first,")
# coarse awards: small completion bonuses, capped; pass bonus once per exam
once("    const xpGain = 10 + quizState.score * 3;", "    const xpGain = progQuizBonus(quizState.questions.length); // answers earn XP through the evidence log", "progQuizBonus(quizState.questions.length)")
once("    awardXp(50 + (passed ? 100 : 0));", "    awardXp(progExamBonus(ckEarly, examState.form, total, passed));", "progExamBonus(ckEarly,")
once("    fcMastery[card._key] = fcNextState(card._key, rating);\n    if(rating === 'good' || rating === 'easy') awardXp(rating === 'easy' ? 3 : 2);",
     "    const fcWasDue = !fcMastery[card._key] || fcIsDue(card._key);\n    fcMastery[card._key] = fcNextState(card._key, rating);\n    awardXp(progFlashXp(fcWasDue, rating));", "progFlashXp(fcWasDue, rating)")
once("          awardXp(15);\n          if(typeof logActivity === 'function') logActivity(`🎯 RECON OPS — completed",
     "          progOnce('rp:' + sId + ':' + pId, 15);\n          if(typeof logActivity === 'function') logActivity(`🎯 RECON OPS — completed", "progOnce('rp:'")
once("          awardXp(15);\n          if(typeof logActivity === 'function') logActivity(`💼 JOB SIM — completed",
     "          progOnce('jp:' + sId + ':' + pId, 15);\n          if(typeof logActivity === 'function') logActivity(`💼 JOB SIM — completed", "progOnce('jp:'")
once("        awardXp(wasCorrect ? 10 : 3);\n        if(typeof logActivity === 'function') logActivity(`🎯 RECON OPS — interpreted",
     "        progOnce('ri:' + sId + ':' + pId, wasCorrect ? 10 : 0);\n        if(typeof logActivity === 'function') logActivity(`🎯 RECON OPS — interpreted", "progOnce('ri:'")
once("          awardXp(wasCorrect ? 10 : 3);\n          if(typeof logActivity === 'function') logActivity(`💼 JOB SIM — decision made",
     "          progOnce('jd:' + sId + ':' + pId, wasCorrect ? 10 : 0);\n          if(typeof logActivity === 'function') logActivity(`💼 JOB SIM — decision made", "progOnce('jd:' + sId + ':' + pId, wasCorrect ? 10 : 0);\n          if")
once("            awardXp(wasCorrect ? 10 : 3);\n            if(typeof logActivity === 'function') logActivity(`⏱ JOB SIM",
     "            progOnce('jd:' + sId + ':' + pId, wasCorrect ? 10 : 0);\n            if(typeof logActivity === 'function') logActivity(`⏱ JOB SIM", "progOnce('jd:' + sId + ':' + pId, wasCorrect ? 10 : 0);\n            if")
once("if(cb.checked && typeof awardXp === 'function') awardXp(5);", "if(cb.checked && typeof progOnce === 'function') progOnce('cp:' + id, 5);", "progOnce('cp:' + id, 5)")
# badges: mastery badges added, earned badges kept
once("check: () => levelFromXp(xpState.xp) >= 5 }\n  ];", "check: () => levelFromXp(xpState.xp) >= 5 }\n  ].concat(progBadgeDefs());", "].concat(progBadgeDefs()")
once("    const unlockedNow = BADGE_DEFS.filter(b => b.check()).map(b => b.title);\n    const newOnes = unlockedNow.filter(t => !seen.includes(t));\n    if(newOnes.length > 0){\n      lsSet(BADGE_SEEN_KEY, JSON.stringify(unlockedNow));",
     "    if(!Array.isArray(seen)) seen = [];\n    const unlockedNow = BADGE_DEFS.filter(b => { try{ return b.check(); }catch(e){ return false; } }).map(b => b.title);\n    const newOnes = unlockedNow.filter(t => !seen.includes(t));\n    if(newOnes.length > 0){\n      lsSet(BADGE_SEEN_KEY, JSON.stringify(Array.from(new Set(seen.concat(unlockedNow)))));",
     "JSON.stringify(Array.from(new Set(seen.concat(unlockedNow))))")
if 'return progRenderBadges();' not in h:
    a = h.index('  function renderBadges(){\n'); b = h.index('\n  }\n', a) + 4
    h = h[:a] + '  function renderBadges(){\n    return progRenderBadges();\n  }\n' + h[b:]
once('      <div class="dash-section-title">Achievements</div>', '      ${progRankLadderHtml()}\n      <div class="dash-section-title">Achievements</div>', '${progRankLadderHtml()}')
# Home: command center replaces the greeting card
if "innerHTML = progCommandCenterHtml(cont);" not in h:
    a = h.index("    document.getElementById('home-greeting').innerHTML = `\n      <h2>${homeGreeting()}</h2>")
    b = h.index("    `;\n", a) + len("    `;\n")
    h = h[:a] + "    document.getElementById('home-greeting').innerHTML = progCommandCenterHtml(cont);\n" + h[b:]
# Today's mission: exam date, overdue reviews and weakest domain join the plan
once("  function buildTodayPlan(){\n    const items = [], ck = (activeTrack && TRACKS[activeTrack] && TRACKS[activeTrack].cert) || 'security_plus';\n",
     "  function buildTodayPlan(){\n    const items = [], ck = (activeTrack && TRACKS[activeTrack] && TRACKS[activeTrack].cert) || 'security_plus';\n    let ext = { pre: [], post: [] }; try{ ext = progMissionExtras(ck); }catch(e){}\n",
     "ext = progMissionExtras(ck)")
once("    return items.slice(0, 4);", "    return ext.pre.concat(items.slice(0, 1), ext.post, items.slice(1)).slice(0, 4);", "return ext.pre.concat(")
once("<h3>📋 Today's plan</h3>", "<h3>Today's mission</h3>", "<h3>Today's mission</h3>")
# XP ledger is backed up and covered by storage repair
once("'cybersec_bg_v1', EXAM_DATE_KEY,", "'cybersec_bg_v1', 'cybersec_xpl_v1', EXAM_DATE_KEY,", "'cybersec_bg_v1', 'cybersec_xpl_v1'")
once("    const OBJ = ['cybersec_nav_v1',", "    const OBJ = ['cybersec_nav_v1', 'cybersec_xpl_v1',", "OBJ = ['cybersec_nav_v1', 'cybersec_xpl_v1',")
# onboarding: footer no longer carries the settings shortcuts (they live in the System section)
h = h.replace("desc: 'Your level, analyst rank and XP toward the next level. Settings and Data Management are one click away here too.' }",
              "desc: 'Your analyst rank, level and XP. XP comes mostly from questions right on the first try and from fixing ones you missed. Settings and Data Management are in the System section.' }")

# ---------- 6) section banners: only for images that exist (tools/make_section_banners.py) ----------
import importlib.util, json
_spec = importlib.util.spec_from_file_location('msb', os.path.join(APP, 'tools', 'make_section_banners.py')); _msb = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_msb)
_ban = [{'key': k, 'title': t, 'sub': sub, 'panels': ps, 'tile': os.path.exists(os.path.join(APP, 'images', 'sections', k + '-tile.webp'))} for k, (t, sub, ps) in _msb.SECTIONS.items()
        if os.path.exists(os.path.join(APP, 'images', 'sections', k + '-1400.webp')) and os.path.exists(os.path.join(APP, 'images', 'sections', k + '-720.webp'))]
block('  /* SECBAN_START', '/* SECBAN_END */',
      '  /* SECBAN_START: generated by tools/inject_nav2.py from images/sections/ */\n  function secBannerList(){ return ' + json.dumps(_ban) + '; }\n'
      "  (function(){ try{ secBannerInit(); }catch(e){} try{ uiIconizeStart(); }catch(e){} try{ botAvatarInit(); }catch(e){} })();\n  /* SECBAN_END */",
      '  /* ---------- Boot sequence ---------- */\n')
print('section banners:', [b['key'] for b in _ban] or 'none')
# daily goal hint matches the new XP rules; the app tour lives in the System section
once("'XP to earn each day. A correct answer is worth about 10 XP.'", "'XP to earn each day. A new question answered correctly is worth about 4 to 5 XP.'", "worth about 4 to 5 XP.")
h = h.replace("""      <div class="st-group">Help</div>
      <div class="st-actions"><button type="button" class="btn st-btn" data-act="tour">🧭 Replay app tour</button></div>
""", "")

# Home hero: image card with the mission line underneath, then the pillar tiles
once("""          <div class="home-hero-eyebrow">JIRSN CyberSec Academy</div>
          <div class="home-hero-title">Detect. Analyze. Respond. Certify.</div>""",
     """          <div class="home-hero-eyebrow">Redtail · Training environment</div>
          <div class="home-hero-title">Your mission continues.</div>
          <div class="home-hero-sub">Detect. Analyze. Respond. Certify.</div>""", 'class="home-hero-sub"')
once("    { const cb = document.getElementById('hh-continue'); if(cb) cb.addEventListener('click', () => { try{ cont.go(); }catch(e){} }); }",
     "    { const cb = document.getElementById('hh-continue'); if(cb) cb.addEventListener('click', () => { try{ cont.go(); }catch(e){} }); }\n    try{ progWireTiles(document.getElementById('home-greeting')); }catch(e){}",
     "progWireTiles(document.getElementById('home-greeting'))")

# ---------- 7) consistency fixes ----------
once('<title>CyberSec Notes</title>', '<title>JIRSN CyberSec Academy</title>', '<title>JIRSN CyberSec Academy</title>')
once('<meta name="apple-mobile-web-app-title" content="CyberSec">', '<meta name="apple-mobile-web-app-title" content="JIRSN CyberSec">', 'content="JIRSN CyberSec"')
once('to start taking notes for your Network+ course.', 'to start taking notes for your <span class="nw-cert">certification</span> course.', 'class="nw-cert"')
once('The real exam typically includes 3–5 PBQs, usually near the start.',
     'CompTIA does not publish a fixed number of PBQs. Real exams usually include a few, often near the start, and the count varies between exams.',
     'does not publish a fixed number of PBQs')
# static panel headings: a leading emoji becomes a Lucide icon slot (filled at runtime), so the page reads cleanly without scripts too
_EMO = {'📋': 'clipboard-check', '🔌': 'network', '🛡️': 'shield-alert', '🧪': 'scan-eye', '🔤': 'case-sensitive', '🧠': 'lightbulb', '🧾': 'file-text',
        '🖥️': 'monitor', '🕵️': 'search', '⌨️': 'keyboard', '🎯': 'target'}
def _h(m):
    ic = _EMO.get(m.group(2))
    return m.group(1) + (f'<span class="ui-ic" data-ic="{ic}" aria-hidden="true"></span>' if ic else '')
h = re.sub(r"(<h[234][^>]*>)\s*(📋|🔌|🛡️|🧪|🔤|🧠|🧾|🖥️|🕵️|⌨️|🎯)\s*", _h, h)

once('    <div id="nav2-legacy" hidden>', '    <!-- Original sidebar controls, kept hidden: scripts, shortcuts and tests still use their IDs. The visible versions are in the sidebar System section and Data Management. -->\n    <div id="nav2-legacy" hidden aria-hidden="true">', 'id="nav2-legacy" hidden aria-hidden="true"')

# ---------- 8) (moved) built-in note titles are handled in section 15 ----------

# ---------- 9) Study-Bot avatar: the owner's red-tailed hawk badge (tools/make_bot_avatar.py) ----------
once('<div id="bot-mascot" title="Study bot">🤖</div>',
     '<div id="bot-mascot" class="has-art" title="Study bot" role="button" tabindex="0" aria-label="Study bot"><img src="images/bot-hawk-128.webp" srcset="images/bot-hawk-128.webp 1x, images/bot-hawk-256.webp 2x" alt="" width="60" height="60" decoding="async"></div>',
     'images/bot-hawk-128.webp')


# ---------- 10) TALON replaces Study-Bot and Sgt. Byte (one assistant) ----------
h = h.replace('title="Study bot" role="button" tabindex="0" aria-label="Study bot"', 'title="TALON" role="button" tabindex="0" aria-label="Open TALON, your training assistant" aria-haspopup="dialog" aria-expanded="false"')
once('<div id="bot-bubble"><div class="bot-bubble-label">STUDY-BOT</div>', '<div id="bot-bubble"><div class="bot-bubble-label">TALON</div>', '<div class="bot-bubble-label">TALON</div>')
once('<div id="sgt-bubble"><div class="bot-bubble-label">SGT. BYTE</div>', '<div id="sgt-bubble"><div class="bot-bubble-label">TALON</div>', '<div id="sgt-bubble"><div class="bot-bubble-label">TALON</div>')
once("'SPINNING UP STUDY-BOT...               [OK]',", "'SPINNING UP TALON...                   [OK]',", "'SPINNING UP TALON...")
once("""  document.getElementById('bot-mascot').addEventListener('click', () => {
    const bubble = document.getElementById('bot-bubble');
    if(bubble.classList.contains('show')){
      bubble.classList.remove('show');
    }else{
      botSay(BOT_IDLE_LINES[Math.floor(Math.random() * BOT_IDLE_LINES.length)], 5000);
    }
  });""", """  document.getElementById('bot-mascot').addEventListener('click', () => {
    const bubble = document.getElementById('bot-bubble');
    if(bubble.classList.contains('show')) bubble.classList.remove('show');
    try{ talonToggle(); }catch(e){ botSay(BOT_IDLE_LINES[Math.floor(Math.random() * BOT_IDLE_LINES.length)], 5000); }
  });""", "try{ talonToggle(); }")
once("""  function sgtSay(message, holdMs){
    const mascot = document.getElementById('sgt-mascot');""", """  function sgtSay(message, holdMs){
    /* TALON speaks for the exam proctor too; nothing is said during Cold Runs or fixed practice exams */
    try{ if(examState && (examState.isColdRun || examState.form)) return; if(typeof botSay === 'function'){ botSay(message, holdMs); return; } }catch(e){}
    const mascot = document.getElementById('sgt-mascot');""", "TALON speaks for the exam proctor too")
once("  /* ---------- Second character: Sgt. Byte (Exam Mode only) ---------- */", "  /* ---------- Exam proctor lines (spoken by TALON; Exam Mode only) ---------- */", "Exam proctor lines (spoken by TALON")


# PBQ count: CompTIA publishes no fixed number, so code comments should not state one either
once("     The real N10-009 exam mixes in 3-5 performance-based items alongside\n     multiple choice",
     "     Real CompTIA exams mix a varying number of performance-based items (CompTIA publishes no fixed\n     count) in with multiple choice", "CompTIA publishes no fixed\n     count")


# ---------- 11) Security Operations Campaigns (tools/campaigns/, data from tools/make_campaigns.py) ----------
CSRC = os.path.join(APP, 'tools', 'campaigns')
block('  /* CAMPAIGNS_CSS_START', '/* CAMPAIGNS_CSS_END */', open(os.path.join(CSRC, 'campaigns.css'), encoding='utf-8').read(), '</style>')
block('  /* CAMPAIGNS_JS_START', '/* CAMPAIGNS_JS_END */', '  /* CAMPAIGNS_JS_START */\n' + open(os.path.join(CSRC, 'campaign_data.js'), encoding='utf-8').read() + open(os.path.join(CSRC, 'campaigns.js'), encoding='utf-8').read() + '  /* CAMPAIGNS_JS_END */\n', '  /* ---------- Boot sequence ---------- */\n')
once('      <div id="soc-area" style="margin-top:14px;"></div>',
     '      <div class="cmp-switch" role="tablist" aria-label="SOC Operations mode"><button type="button" role="tab" data-v="shifts" aria-selected="true">SOC shifts</button><button type="button" role="tab" data-v="campaigns" aria-selected="false">Security Operations Campaigns</button></div>\n'
     '      <div id="campaign-area" hidden></div>\n      <div id="soc-area" style="margin-top:14px;"></div>', 'id="campaign-area"')
h = h.replace("try{ botAvatarInit(); }catch(e){} })();", "try{ botAvatarInit(); }catch(e){} try{ cmpInit(); }catch(e){} })();")
if 'campaignBadgeDefs());' not in h: h = h.replace("].concat(progBadgeDefs());", "].concat(progBadgeDefs(), campaignBadgeDefs());")
once("'cybersec_bg_v1', 'cybersec_xpl_v1', EXAM_DATE_KEY,", "'cybersec_bg_v1', 'cybersec_xpl_v1', 'cybersec_campaigns_v1', EXAM_DATE_KEY,", "'cybersec_campaigns_v1', EXAM_DATE_KEY,")
once("    const OBJ = ['cybersec_nav_v1', 'cybersec_xpl_v1',", "    const OBJ = ['cybersec_nav_v1', 'cybersec_xpl_v1', 'cybersec_campaigns_v1',", "'cybersec_xpl_v1', 'cybersec_campaigns_v1',")

# ---------- 12) Operations Campaigns page (tools/campaigns/inject_campaigns_tab.py) ----------
exec(open(os.path.join(APP, 'tools', 'campaigns', 'inject_campaigns_tab.py'), encoding='utf-8').read())

# ---------- 13) Home wide desktop layout (tools/nav2/home_wide.py) ----------
exec(open(os.path.join(APP, 'tools', 'nav2', 'home_wide.py'), encoding='utf-8').read())

# ---------- 14) JIRSN redesign (tools/nav2/jirsn_inject.py) ----------
exec(open(os.path.join(APP, 'tools', 'nav2', 'jirsn_inject.py'), encoding='utf-8').read())

# ---------- 15) Content-rights cleanup: notes, rewritten questions, naming, About & Legal ----------
exec(open(os.path.join(APP, 'tools', 'content_rights', 'inject_content_rights.py'), encoding='utf-8').read())

# ---------- 16) First Five Minutes (tools/welcome/) ----------
exec(open(os.path.join(APP, 'tools', 'welcome', 'inject_welcome.py'), encoding='utf-8').read())

# ---------- 17) Explanations for older questions (banks/explanations.json, by question ID) ----------
_ex = json.load(open(os.path.join(APP, 'banks', 'explanations.json'), encoding='utf-8'))
block('  /* EXPLANATIONS_START */', '/* EXPLANATIONS_END */', '  /* EXPLANATIONS_START */\n  /* Reasons for older questions that had none; source of truth is banks/explanations.json. An existing reason always wins. */\n  const EXPLANATIONS = ' + json.dumps(_ex, ensure_ascii=False).replace('</', '<\\/') + ';\n  (function(){ const qh = t => { t = String(t || \'\'); let x = 5381; for(let k = 0; k < t.length; k++) x = ((x << 5) + x + t.charCodeAt(k)) >>> 0; return \'#\' + x.toString(36) + t.length.toString(36); };\n    [RAW_QUESTION_BANK, RAW_CYSA_BANK].forEach(b => b.forEach(q => { if(q.why || q.explanation) return; const e = EXPLANATIONS[q.oid || qh(q.question)]; if(e) q.why = e; })); })();\n  /* EXPLANATIONS_END */\n', '  const STATIC_QUESTION_BANK = RAW_QUESTION_BANK.map(q => ({\n')

open(BASE, 'w', encoding='utf-8', newline='\n').write(h)
print('nav2 applied to base:', 'id="nav2-shell"' in h, '| js', 'NAV2_END' in h, '| css', 'NAV2_CSS_END' in h)
