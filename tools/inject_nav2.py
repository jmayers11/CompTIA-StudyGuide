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
     "    if(tr) tr.textContent = (typeof nav2CertShort === 'function' && activeTrack) ? nav2CertShort() : (badge ? badge.textContent.replace(/\\s*track$/i, '') : '');",
     "typeof nav2CertShort === 'function'")
# Settings: Appearance group with Redtail, data actions move into Data Management
once("    const theme = document.body.classList.contains('theme-light') ? 'light' : document.body.classList.contains('theme-violet') ? 'violet' : 'dark';",
     "    const theme = document.body.classList.contains('theme-light') ? 'light' : document.body.classList.contains('theme-violet') ? 'violet' : document.body.classList.contains('theme-redtail') ? 'redtail' : 'dark';",
     "contains('theme-redtail') ? 'redtail'")
once('<div class="st-group">Display</div>', '<div class="st-group" id="st-appearance">Appearance</div>', 'id="st-appearance"')
once("[['dark', 'Dark'], ['light', 'Light'], ['violet', 'Violet']]", "[['dark', 'Dark'], ['light', 'Light'], ['violet', 'Violet'], ['redtail', 'Redtail']]", "['redtail', 'Redtail']")
once('<h2 id="st-title">⚙️ Settings</h2>', '<h2 id="st-title">Settings</h2>', '<h2 id="st-title">Settings</h2>')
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
    { selector: '#tab-bar', title: 'Navigation', desc: 'Sections are grouped by purpose: Workspace, Knowledge Center, Training Operations, Reference Library and System. Click a section title to collapse it, or use the panel button at the top to shrink the sidebar to icons.' },
    { selector: '#nav2-foot', title: 'Your progress', desc: 'Your level, analyst rank and XP toward the next level. Settings and Data Management are one click away here too.' }
  ];""" + h[b:]
# new storage key: backed up and covered by storage repair
once('THEME_KEY, EXAM_DATE_KEY,', "THEME_KEY, 'cybersec_nav_v1', EXAM_DATE_KEY,", "THEME_KEY, 'cybersec_nav_v1',")
once("THEME_KEY, 'cybersec_nav_v1', EXAM_DATE_KEY,", "THEME_KEY, 'cybersec_nav_v1', 'cybersec_bg_v1', EXAM_DATE_KEY,", "'cybersec_bg_v1', EXAM_DATE_KEY,")
once("    const OBJ = ['cybersec_progress_v1',", "    const OBJ = ['cybersec_nav_v1', 'cybersec_progress_v1',", "const OBJ = ['cybersec_nav_v1',")

open(BASE, 'w', encoding='utf-8', newline='\n').write(h)
print('nav2 applied to base:', 'id="nav2-shell"' in h, '| js', 'NAV2_END' in h, '| css', 'NAV2_CSS_END' in h)
