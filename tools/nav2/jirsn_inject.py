# Section 14 of inject_nav2.py: JIRSN redesign (page headers, Progress Analytics layout, modal thumbnails).
# exec()'d with h, once, block, os, APP in scope. Safe to re-run.
JS = open(os.path.join(APP, 'tools', 'nav2', 'jirsn.js'), encoding='utf-8').read()
block('  /* JIRSN_START', '/* JIRSN_END */', JS, '  /* ---------- Boot sequence ---------- */\n')

OLD_DASH = """    el.innerHTML = `
      ${gaugeRow}
      <div class="dash-stat-grid">
        ${statCards.map(s => `<div class="dash-stat-card"><div class="dash-stat-value">${s.value}</div><div class="dash-stat-label">${s.label}</div></div>`).join('')}
      </div>
      ${weeklyHtml}
      ${renderActivityHeatmap()}"""
NEW_DASH = """    el.innerHTML = `
      ${jxAnalyticsTop({ digest, totalGraded, overallAccuracy, examsTaken, avgExamScore, examsPassed, reviewQueueCount })}
      <section class="jx-card jx-heat">${renderActivityHeatmap()}</section>"""
once(OLD_DASH, NEW_DASH, 'jxAnalyticsTop({ digest,')
once("""      <div class="dash-section-title">Mastery by domain</div>
      <div class="exam-domain-breakdown">${domainHtml}</div>
      ${recentHtml ? `<div class="dash-section-title">Recent activity</div>${recentHtml}` : ''}
      <div class="dash-section-title">System Activity Log</div>""",
     """      <div class="dash-section-title">Lifetime accuracy by domain</div>
      <div class="exam-domain-breakdown">${domainHtml}</div>
      ${recentHtml ? `<div class="dash-section-title">Recent activity</div>${recentHtml}` : ''}
      <details class="jx-more"><summary>Additional study metrics</summary>${gaugeRow}
        <div class="dash-stat-grid">${statCards.map(s => `<div class="dash-stat-card"><div class="dash-stat-value">${s.value}</div><div class="dash-stat-label">${s.label}</div></div>`).join('')}</div></details>
      <div class="dash-section-title">System Activity Log</div>""", 'Lifetime accuracy by domain</div>')
once("""    renderActivityFeed('dash-activity-feed');
    animateStatCards(el);
  }""", """    renderActivityFeed('dash-activity-feed');
    animateStatCards(el);
    try{ jxWireAnalytics(el); jxSync('dashboard'); }catch(e){}
  }""", 'jxWireAnalytics(el); jxSync')

# card thumbnails in utility dialogs
once('<h2 id="st-title">Settings</h2>', '<h2 id="st-title"><img class="jx-thumb" src="assets/jirsn/cards/settings.webp" alt="" width="40" height="40">Settings</h2>', 'cards/settings.webp')
once('      <div style="font-size:16px; font-weight:700;">⌨️ Keyboard Shortcuts</div>',
     '      <div style="font-size:16px; font-weight:700;" class="jx-mtitle"><img class="jx-thumb" src="assets/jirsn/cards/shortcuts.webp" alt="" width="40" height="40">Keyboard Shortcuts</div>', 'cards/shortcuts.webp')
once('<div id="binary-chart-title">🔢 Binary ↔ Decimal Octet Cheat Sheet</div>',
     '<div id="binary-chart-title" class="jx-mtitle"><img class="jx-thumb" src="assets/jirsn/cards/binary.webp" alt="" width="40" height="40">Binary ↔ Decimal Octet Cheat Sheet</div>', 'cards/binary.webp')

# Study Notes domain chooser and Flashcards deck chooser
once('    <div id="upload-status"></div>\n    <div id="note-list"></div>', '    <div id="upload-status"></div>\n    <div id="jx-note-domains" class="jx-chooser"></div>\n    <div id="note-list"></div>', 'id="jx-note-domains"')
once("""    let filtered = visibleNotes().filter(n => matchesSearch(n, q));
    if(activeTagFilter){""", """    try{ jxRenderNoteDomains(); }catch(e){}
    let filtered = visibleNotes().filter(n => matchesSearch(n, q));
    try{ filtered = jxNoteFilter(filtered); }catch(e){}
    if(activeTagFilter){""", 'filtered = jxNoteFilter(filtered)')
once('    <div id="flashcards-panel" style="display:none;">\n      <div class="fc-toolbar">', '    <div id="flashcards-panel" style="display:none;">\n      <div id="jx-fc-decks" class="jx-chooser"></div>\n      <div class="fc-toolbar">', 'id="jx-fc-decks"')
once("      sel.value = btn.getAttribute('data-value');\n      sel.dispatchEvent(new Event('change'));\n    });", "      sel.value = btn.getAttribute('data-value');\n      sel.dispatchEvent(new Event('change'));\n      try{ jxRenderFcDecks(); }catch(e){}\n    });", "try{ jxRenderFcDecks(); }catch(e){}\n    });")
