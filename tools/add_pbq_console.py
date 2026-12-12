"""Adds the interactive tool console (SIEM search, packet list, scan report) to configuration PBQs.
A config PBQ may carry q.console = {kind, title, fields:[...], rows:[[...]], help:[...], examples:[...]}.
The learner types filters and pipeline commands, reads the results, then answers the config rows.
Grading is unchanged (config rows). Idempotent: re-running replaces the marked block."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'index_backup_2026-12-01_before-academy.html')
h = open(BASE, encoding='utf-8').read()

JS = r"""  /* PBQ_CONSOLE_START */
  /* Interactive tool console for configuration PBQs (SIEM search, packet list, scan report).
     Query language (deliberately small and forgiving, close to SPL/KQL/Wireshark habits):
       field=value  field!=value  field>N  field<N  field>=N  field<=N  field~text (contains)
       value* wildcards, "quoted values", bare words search every field
       terms are ANDed; OR / || between groups; and / && / AND are ignored
       | count by field   | stats count by field   | sort field   | sort -field   | head N
       | table f1,f2      | fields f1 f2           | dedup field */
  function pbqConsoleSplit(s, sep){
    const out = []; let cur = '', q = null;
    for(let i = 0; i < s.length; i++){
      const c = s[i];
      if(q){ cur += c; if(c === q) q = null; continue; }
      if(c === '"' || c === "'"){ q = c; cur += c; continue; }
      if(sep === ' ' ? /\s/.test(c) : c === sep){ if(cur.trim() || sep !== ' ') out.push(cur.trim()); cur = ''; continue; }
      cur += c;
    }
    if(cur.trim()) out.push(cur.trim());
    return out.filter(x => x !== '');
  }
  function pbqConsoleUnq(v){ v = String(v || ''); return (/^(["']).*\1$/.test(v)) ? v.slice(1, -1) : v; }
  function pbqConsoleMatchVal(cell, op, val){
    const c = String(cell === undefined || cell === null ? '' : cell), v = pbqConsoleUnq(val);
    const cn = parseFloat(c), vn = parseFloat(v), num = !isNaN(cn) && !isNaN(vn) && /^-?[\d.]+$/.test(v);
    if(op === '>' ) return num && cn > vn;
    if(op === '<' ) return num && cn < vn;
    if(op === '>=') return num && cn >= vn;
    if(op === '<=') return num && cn <= vn;
    if(op === '~' ) return c.toLowerCase().includes(v.toLowerCase());
    let hit;
    if(v.includes('*')){ const re = new RegExp('^' + v.split('*').map(p => p.replace(/[.+?^${}()|[\]\\]/g, '\\$&')).join('.*') + '$', 'i'); hit = re.test(c); }
    else hit = num ? cn === vn : c.toLowerCase() === v.toLowerCase();
    return op === '!=' ? !hit : hit;
  }
  function pbqConsoleRun(con, query){
    const F = con.fields, idx = {}; F.forEach((f, i) => { idx[f.toLowerCase()] = i; });
    let parts = pbqConsoleSplit(query || '', '|');
    if(/^\s*\|/.test(query || '')) parts = [''].concat(parts.filter(x => x));  // '| count by f' = no filter, then pipeline
    const filt = parts.length ? parts[0] : '';
    let rows = con.rows.slice(), cols = F.slice(), err = '';
    const toks = pbqConsoleSplit(filt, ' ').filter(t => !/^(and|&&)$/i.test(t));
    const groups = [[]];
    toks.forEach(t => { if(/^(or|\|\|)$/i.test(t)) groups.push([]); else groups[groups.length - 1].push(t); });
    const preds = groups.filter(g => g.length).map(g => g.map(t => {
      const m = t.match(/^([A-Za-z_][\w.]*)\s*(==|!=|>=|<=|=|>|<|~)\s*(.*)$/);
      if(m && idx[m[1].toLowerCase()] !== undefined){ const op = m[2] === '==' ? '=' : m[2]; const k = idx[m[1].toLowerCase()]; return r => pbqConsoleMatchVal(r[k], op, m[3]); }
      if(m){ err = 'Unknown field "' + m[1] + '". Fields: ' + F.join(', '); return () => false; }
      const w = pbqConsoleUnq(t).toLowerCase();
      return r => r.some(c => String(c).toLowerCase().includes(w));
    }));
    if(preds.length) rows = rows.filter(r => preds.some(g => g.every(p => p(r))));
    const matched = rows.length;
    for(const cmd of parts.slice(1)){
      const w = pbqConsoleSplit(cmd, ' '), op = (w[0] || '').toLowerCase();
      const col = n => { const k = idx[String(n || '').replace(/^-/, '').toLowerCase()]; return k; };
      if(op === 'count' || op === 'stats'){
        const by = w.indexOf('by') >= 0 ? w[w.indexOf('by') + 1] : null, k = col(by);
        if(k === undefined){ err = 'Use: count by <field>'; break; }
        const m = new Map(); rows.forEach(r => m.set(r[k], (m.get(r[k]) || 0) + 1));
        rows = Array.from(m.entries()).sort((a, b) => b[1] - a[1]).map(([v, n]) => [v, n]); cols = [F[k], 'count'];
        const aidx = {}; cols.forEach((c, i) => { aidx[c.toLowerCase()] = i; }); Object.keys(idx).forEach(x => delete idx[x]); Object.assign(idx, aidx);
      }else if(op === 'sort'){
        const f = w[1] || '', k = col(f); if(k === undefined){ err = 'Use: sort <field> or sort -<field>'; break; }
        const desc = f.startsWith('-');
        rows = rows.slice().sort((a, b) => { const x = a[k], y = b[k], xn = parseFloat(x), yn = parseFloat(y);
          const r = (!isNaN(xn) && !isNaN(yn)) ? xn - yn : String(x).localeCompare(String(y)); return desc ? -r : r; });
      }else if(op === 'head'){ rows = rows.slice(0, Math.max(1, parseInt(w[1], 10) || 10)); }
      else if(op === 'dedup'){ const k = col(w[1]); if(k === undefined){ err = 'Use: dedup <field>'; break; } const s = new Set(); rows = rows.filter(r => s.has(r[k]) ? false : (s.add(r[k]), true)); }
      else if(op === 'table' || op === 'fields'){
        const want = pbqConsoleSplit(w.slice(1).join(' ').replace(/,/g, ' '), ' ');
        const ks = want.map(col); if(ks.some(k => k === undefined)){ err = 'Unknown field in table. Fields: ' + cols.join(', '); break; }
        rows = rows.map(r => ks.map(k => r[k])); cols = ks.map(k => cols[k]);
        const aidx = {}; cols.forEach((c, i) => { aidx[c.toLowerCase()] = i; }); Object.keys(idx).forEach(x => delete idx[x]); Object.assign(idx, aidx);
      }else if(op){ err = 'Unknown command "' + op + '". Try: count by, sort, head, table, dedup'; break; }
    }
    return { cols, rows, matched, total: con.rows.length, err };
  }
  function pbqConsoleResultHtml(con, res){
    const shown = res.rows.slice(0, 120);
    return `<div class="pbq-con-meta">${res.err ? `<span class="pbq-con-err">${escapeHtml(res.err)}</span>` : `${res.matched} of ${res.total} ${escapeHtml(con.unit || 'events')} matched${res.rows.length !== res.matched ? ` · ${res.rows.length} result rows` : ''}${res.rows.length > shown.length ? ` · showing first ${shown.length}` : ''}`}</div>`
      + `<div class="pbq-con-table-wrap"><table class="pbq-con-table"><thead><tr>${res.cols.map(c => `<th>${escapeHtml(String(c))}</th>`).join('')}</tr></thead><tbody>`
      + (shown.length ? shown.map(r => `<tr>${r.map(c => `<td>${escapeHtml(String(c))}</td>`).join('')}</tr>`).join('') : `<tr><td colspan="${res.cols.length}" class="pbq-con-empty">No results</td></tr>`)
      + `</tbody></table></div>`;
  }
  function pbqConsoleHtml(q){
    const con = q.console; if(!con) return '';
    const cur = q._consoleQuery || '';
    const kindIco = { siem: '🔎', pcap: '🦈', scan: '🛡️', edr: '🖥️' }[con.kind] || '⌨️';
    return `<div class="pbq-con" data-kind="${escapeHtml(con.kind || '')}">
      <div class="pbq-con-head"><span>${kindIco} ${escapeHtml(con.title || 'Console')}</span><button type="button" class="pbq-con-helpbtn" aria-expanded="false">? help</button></div>
      <div class="pbq-con-help" hidden>
        <div><strong>Fields:</strong> ${con.fields.map(f => `<code>${escapeHtml(f)}</code>`).join(' ')}</div>
        <div><strong>Filter:</strong> <code>field=value</code> <code>field!=value</code> <code>field&gt;N</code> <code>field~text</code> <code>value*</code> · bare words search all fields · <code>OR</code> between groups</div>
        <div><strong>Pipe:</strong> <code>| count by field</code> <code>| sort -field</code> <code>| head 10</code> <code>| table f1,f2</code> <code>| dedup field</code></div>
        ${(con.help || []).map(l => `<div>${escapeHtml(l)}</div>`).join('')}
        ${(con.examples || []).length ? `<div class="pbq-con-ex"><strong>Try:</strong> ${con.examples.map(e => `<button type="button" class="pbq-con-exbtn" data-q="${escapeHtml(e)}">${escapeHtml(e)}</button>`).join(' ')}</div>` : ''}
      </div>
      <form class="pbq-con-form" autocomplete="off"><span class="pbq-con-prompt">${con.kind === 'pcap' ? 'filter&gt;' : con.kind === 'scan' ? 'report&gt;' : 'search&gt;'}</span><input class="pbq-con-input" type="text" spellcheck="false" autocapitalize="off" value="${escapeHtml(cur)}" placeholder="${escapeHtml(con.placeholder || 'Type a filter, then press Enter (blank shows everything)')}" aria-label="${escapeHtml((con.title || 'Console') + ' query')}"><button type="submit" class="pbq-con-run">Run</button></form>
      <div class="pbq-con-out">${pbqConsoleResultHtml(con, pbqConsoleRun(con, cur))}</div>
    </div>`;
  }
  function pbqWireConsole(wrap, q){
    const box = wrap.querySelector('.pbq-con'); if(!box || !q.console) return;
    const inp = box.querySelector('.pbq-con-input'), out = box.querySelector('.pbq-con-out');
    const run = () => { q._consoleQuery = inp.value; out.innerHTML = pbqConsoleResultHtml(q.console, pbqConsoleRun(q.console, inp.value)); };
    box.querySelector('.pbq-con-form').addEventListener('submit', e => { e.preventDefault(); run(); });
    const hb = box.querySelector('.pbq-con-helpbtn'), hp = box.querySelector('.pbq-con-help');
    hb.addEventListener('click', () => { hp.hidden = !hp.hidden; hb.setAttribute('aria-expanded', String(!hp.hidden)); });
    box.querySelectorAll('.pbq-con-exbtn').forEach(b => b.addEventListener('click', () => { inp.value = b.getAttribute('data-q'); run(); }));
  }
  /* PBQ_CONSOLE_END */
"""

CSS = """  /* PBQ_CONSOLE_CSS */
  .pbq-con{ border:1px solid var(--border); border-radius:10px; background:#070a12; margin-bottom:12px; overflow:hidden; }
  .pbq-con-head{ display:flex; justify-content:space-between; align-items:center; padding:8px 10px; background:#0d1220; border-bottom:1px solid var(--border); font-weight:700; font-size:13px; }
  .pbq-con-helpbtn, .pbq-con-exbtn{ background:transparent; border:1px solid var(--border); color:var(--muted); border-radius:6px; padding:3px 8px; font-size:12px; cursor:pointer; }
  .pbq-con-exbtn{ font-family:'SFMono-Regular', Consolas, monospace; margin:2px; }
  .pbq-con-help{ padding:8px 10px; font-size:12px; color:var(--muted); border-bottom:1px solid var(--border); line-height:1.7; }
  .pbq-con-help code{ background:#111827; padding:1px 4px; border-radius:4px; color:var(--text); }
  .pbq-con-form{ display:flex; gap:6px; align-items:center; padding:8px 10px; border-bottom:1px solid var(--border); }
  .pbq-con-prompt{ font-family:'SFMono-Regular', Consolas, monospace; color:var(--accent, #4fd1c5); font-size:13px; white-space:nowrap; }
  .pbq-con-input{ flex:1; min-width:0; background:#0b0e16; color:var(--text); border:1px solid var(--border); border-radius:6px; padding:8px; font-family:'SFMono-Regular', Consolas, monospace; font-size:16px; }
  .pbq-con-run{ background:var(--accent, #4fd1c5); color:#06231f; border:0; border-radius:6px; padding:8px 12px; font-weight:700; cursor:pointer; }
  .pbq-con-meta{ padding:6px 10px; font-size:12px; color:var(--muted); }
  .pbq-con-err{ color:var(--danger, #f87171); }
  .pbq-con-table-wrap{ overflow:auto; max-height:320px; }
  .pbq-con-table{ border-collapse:collapse; width:max-content; min-width:100%; font-family:'SFMono-Regular', Consolas, monospace; font-size:12px; }
  .pbq-con-table th{ position:sticky; top:0; background:#0d1220; color:var(--muted); text-align:left; }
  .pbq-con-table th, .pbq-con-table td{ padding:4px 8px; border-bottom:1px solid #1a2233; white-space:nowrap; }
  .pbq-con-empty{ color:var(--muted); text-align:center; }
"""

def block(a, b, new):
    global h
    i, j = h.find(a), h.find(b)
    if i >= 0:
        j = h.index('\n', j) + 1; h = h[:i] + new + h[j:]; return True
    return False

if not block('  /* PBQ_CONSOLE_START */', '  /* PBQ_CONSOLE_END */', JS):
    anchor = '  function renderPBQConfig(q, wrap){'
    assert h.count(anchor) == 1; h = h.replace(anchor, JS + anchor)
if '/* PBQ_CONSOLE_CSS */' not in h:
    anchor = '  .pbq-config-wrap{ overflow-x:auto; }'
    assert h.count(anchor) == 1; h = h.replace(anchor, CSS + anchor)

def rep(a, b):
    global h
    if b in h: return
    assert h.count(a) == 1, a[:60]; h = h.replace(a, b)
# clone the console into the per-attempt PBQ instance
rep("      clone.context = def.context || null;\n      clone.exhibit = def.exhibit || null;",
    "      clone.context = def.context || null;\n      clone.exhibit = def.exhibit || null;\n      clone.console = def.console || null;")
# render the console above the config table, then wire it
rep("    html += `<div class=\"pbq-config-wrap\"><table class=\"pbq-config\">",
    "    if(q.console) html += pbqConsoleHtml(q);\n    html += `<div class=\"pbq-config-wrap\"><table class=\"pbq-config\">")
rep("    if(q.exhibit && q.exhibit.tabs) pbqWireExTabs(wrap);\n    wrap.querySelectorAll('select[data-key]')",
    "    if(q.exhibit && q.exhibit.tabs) pbqWireExTabs(wrap);\n    if(q.console) pbqWireConsole(wrap, q);\n    wrap.querySelectorAll('select[data-key]')")
open(BASE, 'w', encoding='utf-8').write(h)
print('console engine installed')
