# Section 13 of inject_nav2.py: Home uses the wide desktop layout (two columns under the hero and tiles).
OLD = '''      <div id="home-countdown"></div>
      <div id="home-recommend"></div>
      <div id="home-saved-exam"></div>
      <div id="home-daily-challenge"></div>
      <div id="home-weekly-recap"></div>
      <div id="home-daily-fact"></div>
      <div id="home-status-board"></div>
      <div class="dash-section-title" style="margin-top:6px;">System Activity Log</div>
      <div class="term-feed" id="home-activity-feed"></div>
      <div id="home-card-grid"></div>
'''
NEW = '''      <div class="home-cols">
        <div class="home-col-main">
          <div id="home-recommend"></div>
          <div id="home-saved-exam"></div>
          <div id="home-daily-challenge"></div>
          <div id="home-weekly-recap"></div>
        </div>
        <div class="home-col-side">
          <div id="home-countdown"></div>
          <div id="home-daily-fact"></div>
          <div id="home-status-board"></div>
          <div class="dash-section-title home-act-title" style="margin-top:6px;">System Activity Log</div>
          <div class="term-feed" id="home-activity-feed"></div>
          <div id="home-card-grid"></div>
        </div>
      </div>
'''
if 'class="home-cols"' not in h:
    assert h.count(OLD) == 1, 'home block'
    h = h.replace(OLD, NEW)
# The old shortcut tiles at the bottom of Home duplicate the sidebar, so they stay hidden.
# (The element is kept because renderHome() still writes into it.)
h = h.replace('          <div id="home-card-grid"></div>\n', '          <div id="home-card-grid" hidden aria-hidden="true"></div>\n')
