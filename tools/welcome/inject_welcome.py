# Section 16 of inject_nav2.py: First Five Minutes (welcome page, mission, level check, link preview).
WF = os.path.join(APP, 'tools', 'welcome')
block('  /* WELCOME_CSS_START */', '/* WELCOME_CSS_END */', open(os.path.join(WF, 'welcome.css'), encoding='utf-8').read(), '</style>')
block('  /* WELCOME_START */', '/* WELCOME_END */', open(os.path.join(WF, 'welcome.js'), encoding='utf-8').read(), '  /* ---------- Boot sequence ---------- */\n')
block('  /* SHARE_CSS_START */', '/* SHARE_CSS_END */', open(os.path.join(WF, 'share.css'), encoding='utf-8').read(), '</style>')
block('  /* SHARE_START */', '/* SHARE_END */', open(os.path.join(WF, 'share.js'), encoding='utf-8').read(), '  /* ---------- Boot sequence ---------- */\n')
once("""    if(!savedTrack){
      openTrackGate();
    }else{""", """    if(!savedTrack){
      if(wfIsNew()) wfHome(); else openTrackGate();
    }else{""", 'if(wfIsNew())')
once("'LOADING QUESTION BANKS (NET+/SEC+/LINUX)... [OK]'", "'LOADING QUESTION BANKS...              [OK]'", "'LOADING QUESTION BANKS...   ")
once("'ALL SYSTEMS NOMINAL. WELCOME BACK.'", "wfIsNew() ? 'ALL SYSTEMS NOMINAL. WELCOME, ANALYST.' : 'ALL SYSTEMS NOMINAL. WELCOME BACK.'", 'WELCOME, ANALYST.')
once("    'cybersec_daily_goal_v1', 'cybersec_study_planner_v1',", "    'cybersec_welcome_v1', 'cybersec_daily_goal_v1', 'cybersec_study_planner_v1',", "'cybersec_welcome_v1', 'cybersec_daily_goal_v1'")
once("'cybersec_xp_v1', 'cybersec_flashcard_mastery_v1',", "'cybersec_xp_v1', 'cybersec_welcome_v1', 'cybersec_flashcard_mastery_v1',", "'cybersec_welcome_v1', 'cybersec_flashcard_mastery_v1'")
once("      ${row('About &amp; Legal',", "      ${row('Welcome page', 'Replay the first case or check your level again.', '<button type=\"button\" class=\"btn st-btn\" data-act=\"welcome\">Open</button>')}\n      ${row('About &amp; Legal',", 'data-act=\"welcome\"')
once("          else if(act === 'data' || act === 'back' || act === 'legal'){", "          else if(act === 'welcome'){ closeSettings(); wfHome(); return; }\n          else if(act === 'data' || act === 'back' || act === 'legal'){", "act === 'welcome'")
_U = 'https://jmayers11.github.io/CompTIA-StudyGuide/'; _T = "JIRSN CyberSec Academy: don't just memorize it. Work the incident."; _D = 'Hands-on practice for the CompTIA CySA+ exam and more: read the logs, work the case, then test yourself. Free first case, no account needed.'
once('<title>JIRSN CyberSec Academy</title>', '<title>JIRSN CyberSec Academy</title>\n<meta name="description" content="' + _D + '">\n<meta property="og:type" content="website">\n<meta property="og:site_name" content="JIRSN CyberSec Academy">\n<meta property="og:title" content="' + _T + '">\n<meta property="og:description" content="' + _D + '">\n<meta property="og:url" content="' + _U + '">\n<meta property="og:image" content="' + _U + 'images/social-card.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="A red-tailed hawk beside security monitors with the words: Don\'t just memorize it. Work the incident.">\n<meta name="twitter:card" content="summary_large_image">', 'property="og:title"')

# simple menu: on for brand-new visitors, switch in Settings, matching phone sub-tabs and tour text
h = h.replace("      if(wfIsNew()) wfHome(); else openTrackGate();", "      if(wfIsNew()){ nav2SetSimple(true); wfHome(); } else openTrackGate();")
once("      <div class=\"st-group\" id=\"st-appearance\">Appearance</div>\n", "      ${row('Menu', 'Simple shows the essentials and adds tools as you open them.', seg('menu', [['simple', 'Simple'], ['full', 'Full']], nav2Load().simple ? 'simple' : 'full'))}\n      <div class=\"st-group\" id=\"st-appearance\">Appearance</div>\n", "seg('menu',")
once("          else if(k === 'theme') applyTheme(v);", "          else if(k === 'menu') nav2SetSimple(v === 'simple');\n          else if(k === 'theme') applyTheme(v);", "k === 'menu'")
once("    if(!lay) return ['quizzes', 'flashcards'];\n    const out = ['quizzes'];", "    if(!lay) return ['quizzes', 'flashcards'];\n    let only = null; try{ if(nav2Load().simple) only = nav2SimpleTabs(activeTrack); }catch(e){}\n    const out = ['quizzes'];", 'if(nav2Load().simple) only =')
once("if(t !== 'notes' && t !== 'academy' && !out.includes(t)) out.push(t); }); });\n    return out;", "if(t !== 'notes' && t !== 'academy' && !out.includes(t)) out.push(t); }); });\n    if(only){ if(!out.includes('campaigns')) out.push('campaigns'); return out.filter(t => only.has(t)); }\n    return out;", "if(only){ if(!out")
once("    document.getElementById('ob-desc').textContent = step.desc;", "    document.getElementById('ob-desc').textContent = (step.selector === '#tab-bar' && nav2Load().simple) ? 'Start with these essentials: learn, practice, take exams and track your progress. Other tools join the menu when you open them, or choose Show all tools at any time.' : step.desc;", "Start with these essentials")
