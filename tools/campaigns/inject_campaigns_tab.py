# Section 12 of tools/inject_nav2.py: Operations Campaigns get their own page (tab 'campaigns').
# exec()'d by inject_nav2.py with `h`, `once` in scope. Safe to re-run.
once('<button class="tab-btn" data-tab="soc" title="CySA+ SOC simulation: work a shift as Tier 1 and Tier 2 with alerts, tickets and a shift report">🖥️ SOC Simulator</button>',
     '<button class="tab-btn" data-tab="soc" title="CySA+ SOC simulation: work a shift as Tier 1 and Tier 2 with alerts, tickets and a shift report">🖥️ SOC Simulator</button>\n'
     '        <button class="tab-btn" data-tab="campaigns" title="Story-driven investigation campaigns with connected missions">🛡️ Operations Campaigns</button>', 'data-tab="campaigns"')
once('  <div id="soc-tab" style="display:none;"></div>', '  <div id="soc-tab" style="display:none;"></div>\n  <div id="campaigns-tab" style="display:none;"></div>', 'id="campaigns-tab"')
OLD_SWITCH = ('      <div class="cmp-switch" role="tablist" aria-label="SOC Operations mode"><button type="button" role="tab" data-v="shifts" aria-selected="true">SOC shifts</button>'
              '<button type="button" role="tab" data-v="campaigns" aria-selected="false">Security Operations Campaigns</button></div>\n      <div id="campaign-area" hidden></div>\n')
h = h.replace(OLD_SWITCH, '      <div class="cmp-soclink">Looking for the story-driven investigations? <button type="button" class="btn" data-go-campaigns>Open Operations Campaigns</button></div>\n')
once('    <div id="invest-panel" style="display:none;">', '    <div id="campaigns-panel" style="display:none;">\n      <div id="campaign-area"></div>\n    </div>\n\n    <div id="invest-panel" style="display:none;">', 'id="campaigns-panel"')
once("    document.getElementById('soc-tab').style.display = tab === 'soc' ? 'block' : 'none';\n",
     "    document.getElementById('soc-tab').style.display = tab === 'soc' ? 'block' : 'none';\n    document.getElementById('campaigns-tab').style.display = tab === 'campaigns' ? 'block' : 'none';\n",
     "getElementById('campaigns-tab').style.display")
once("    document.getElementById('soc-panel').style.display = 'none';\n    document.getElementById('cmdquery-panel')",
     "    document.getElementById('soc-panel').style.display = 'none';\n    document.getElementById('campaigns-panel').style.display = 'none';\n    document.getElementById('cmdquery-panel')",
     "getElementById('campaigns-panel').style.display = 'none';")
once("    }else if(tab === 'soc'){\n      document.getElementById('soc-panel').style.display = 'block';\n      renderSoc();\n",
     "    }else if(tab === 'soc'){\n      document.getElementById('soc-panel').style.display = 'block';\n      renderSoc();\n    }else if(tab === 'campaigns'){\n      document.getElementById('campaigns-panel').style.display = 'block';\n      try{ cmpRender(); }catch(e){}\n",
     "}else if(tab === 'campaigns'){")
once("invest:'quizzes', soc:'quizzes',", "invest:'quizzes', soc:'quizzes', campaigns:'quizzes',", "soc:'quizzes', campaigns:'quizzes',")
