"""Add the Quick Recall flashcard deck (banks/recall_cards.py) to the app.

Edits the build base (index_backup_2026-12-01_before-academy.html) so academy_src/build.py
carries it into index.html. Safe to re-run: the deck between the RECALL_CARDS markers is
replaced, and the one-off code edits are skipped if already present.
Usage: python tools/inject_recall_cards.py   (then python academy_src/build.py)
"""
import json, os, sys, importlib.util
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(APP, 'index_backup_2026-12-01_before-academy.html')
spec = importlib.util.spec_from_file_location('rc', os.path.join(APP, 'banks', 'recall_cards.py'))
rc = importlib.util.module_from_spec(spec); spec.loader.exec_module(rc)

DOMS = {'secops', 'vulnmgmt', 'ir_mgmt', 'reporting'}
fronts = set()
for d, f, b in rc.CARDS:
    assert d in DOMS, (d, f)
    assert f.strip() and b.strip(), f
    assert f not in fronts, 'duplicate front: ' + f
    fronts.add(f)
deck = [{'front': f, 'back': b, 'domain': d} for d, f, b in rc.CARDS]

h = open(BASE, encoding='utf-8').read()
S, E = '/* RECALL_CARDS_START */', '/* RECALL_CARDS_END */'
block = S + '\n  const RECALL_CARDS = ' + json.dumps(deck, ensure_ascii=False) + ';\n  ' + E
if S in h:
    a = h.index(S); b = h.index(E) + len(E)
    h = h[:a] + block + h[b:]
else:
    anchor = '/* ---------- Flashcards ---------- */'
    assert h.count(anchor) == 1
    h = h.replace(anchor, block + '\n  ' + anchor)

def once(old, new, tag):
    global h
    if tag in h: return
    assert h.count(old) == 1, old[:60]
    h = h.replace(old, new)

once('<button class="fc-source-btn" data-value="bank" type="button">Built-in Bank</button>',
     '<button class="fc-source-btn" data-value="recall" type="button" title="Quick one-line recall: Security+ carry-over facts and CySA+ tool details">⚡ Quick Recall</button>\n                <button class="fc-source-btn" data-value="bank" type="button">Built-in Bank</button>',
     'data-value="recall"')
once('<option value="bank">Built-in objectives bank (question stems)</option>',
     '<option value="recall">Quick Recall (Security+ carry-over and tool facts)</option>\n                <option value="bank">Built-in objectives bank (question stems)</option>',
     '<option value="recall">')
once('  function fcCollectDueCards(){',
     '''  function fcCollectRecallCards(){
    return RECALL_CARDS.map(c => ({
      front: c.front,
      back: c.back,
      domain: c.domain,
      domainLabel: domainLabelFor('cysa', c.domain),
      noteTopic: 'Quick Recall deck'
    }));
  }

  function fcCollectDueCards(){''', 'function fcCollectRecallCards')
once('    const all = fcCollectNoteCards().concat(fcCollectBankCards());\n    all.forEach(c => c._key = fcKeyFor(c));\n    return all.filter(c => fcIsDue(c._key));',
     '    const all = fcCollectNoteCards().concat(fcCollectBankCards(), fcCollectRecallCards());\n    all.forEach(c => c._key = fcKeyFor(c));\n    return all.filter(c => fcIsDue(c._key));',
     'fcCollectBankCards(), fcCollectRecallCards())')
once("    const seen = new Map();\n    fcCollectNoteCards().concat(fcCollectBankCards()).forEach(c => {",
     "    const seen = new Map();\n    fcCollectNoteCards().concat(fcCollectBankCards(), fcCollectRecallCards()).forEach(c => {",
     "concat(fcCollectBankCards(), fcCollectRecallCards()).forEach")
once("let cards = source === 'bank' ? fcCollectBankCards() :",
     "let cards = source === 'recall' ? fcCollectRecallCards() : source === 'bank' ? fcCollectBankCards() :",
     "source === 'recall' ? fcCollectRecallCards()")

once('  .fc-source-toggle{\n    display:flex;\n    gap:6px;\n  }',
     '  .fc-source-toggle{\n    display:flex;\n    gap:6px;\n    flex-wrap:wrap;\n  }\n  .fc-source-toggle .fc-source-btn{ min-width:calc(50% - 3px); }',
     '.fc-source-toggle .fc-source-btn{ min-width')

open(BASE, 'w', encoding='utf-8', newline='\n').write(h)
print('recall deck:', len(deck), 'cards injected into base')
