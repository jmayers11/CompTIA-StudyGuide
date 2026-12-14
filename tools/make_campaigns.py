"""Builds the campaign registry for Security Operations Campaigns from campaigns/<id>/.
Each campaign folder holds data/campaign.json, optional data/extras.json, evidence/*.csv and images/*.webp.
Output: tools/campaigns/campaign_data.js (embedded in the page so campaigns work offline) and
images/campaigns/<id>/*.webp. Validates prerequisites, evidence IDs, option keys and points.
Usage: python tools/make_campaigns.py   (then python tools/inject_nav2.py and python academy_src/build.py)"""
import os, json, csv, shutil, sys
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(APP, 'campaigns')
OUT_JS = os.path.join(APP, 'tools', 'campaigns', 'campaign_data.js')
errors, regs = [], []
for cid in sorted(os.listdir(SRC)):
    base = os.path.join(SRC, cid)
    cj = os.path.join(base, 'data', 'campaign.json')
    if not os.path.isfile(cj): continue
    c = json.load(open(cj, encoding='utf-8'))
    ex = {}
    if os.path.isfile(os.path.join(base, 'data', 'extras.json')): ex = json.load(open(os.path.join(base, 'data', 'extras.json'), encoding='utf-8'))
    img_out = os.path.join(APP, 'images', 'campaigns', c['id']); os.makedirs(img_out, exist_ok=True)
    def img(rel, sub=''):
        if not rel: return ''
        if rel.startswith('/'):  # path from the app root, e.g. /images/source/operations/<id>/x.webp
            p = os.path.join(APP, rel.lstrip('/'))
            if not os.path.isfile(p): errors.append(f'{cid}: missing image {rel}'); return ''
            d = os.path.join(img_out, 'immersion'); os.makedirs(d, exist_ok=True); name = os.path.basename(rel); shutil.copyfile(p, os.path.join(d, name))
            return f'images/campaigns/{c["id"]}/immersion/{name}'
        p = os.path.join(base, rel)
        if not os.path.isfile(p): errors.append(f'{cid}: missing image {rel}'); return ''
        name = os.path.basename(rel); shutil.copyfile(p, os.path.join(img_out, name))
        return f'images/campaigns/{c["id"]}/{name}'
    ids, missions = set(), []
    for m in c['missions']:
        ev = []
        p = os.path.join(base, m['evidence'])
        if os.path.isfile(p):
            with open(p, encoding='utf-8', newline='') as f:
                for r in csv.DictReader(f):
                    ev.append({'id': r['id'], 'time': r.get('time_utc', ''), 'source': r.get('source', ''), 'event': r.get('synthetic_event', '')})
        else: errors.append(f'{m["id"]}: evidence file missing ({m["evidence"]})')
        evids = {e['id'] for e in ev}
        for r in m['requiredEvidence']:
            if r not in evids: errors.append(f'{m["id"]}: required evidence {r} not in its CSV')
        if m['prerequisite'] and m['prerequisite'] not in ids: errors.append(f'{m["id"]}: prerequisite {m["prerequisite"]} must come earlier')
        pts = 0
        for q in m['questions']:
            ids_ = {o['id'] for o in q['options']}
            keys = q.get('correctOptionIds') if q.get('type') == 'multi' else [q.get('correctOptionId')]
            if not keys or any(k not in ids_ for k in keys): errors.append(f'{q["id"]}: correct option missing')
            if q.get('type') == 'multi' and len(keys) >= len(ids_): errors.append(f'{q["id"]}: select-all needs at least one wrong option')
            pts += q['points']
        if pts != 100: errors.append(f'{m["id"]}: points add to {pts}, expected 100')
        ids.add(m['id'])
        missions.append({'id': m['id'], 'title': m['title'], 'sub': ex.get('missionSubtitles', {}).get(m['id'], ''), 'difficulty': m['difficulty'], 'art': img(m.get('art')),
                         'brief': m['brief'], 'prerequisite': m['prerequisite'], 'evidence': ev, 'questions': m['questions'], 'requiredEvidence': m['requiredEvidence'],
                         'passScore': m.get('passScore', 70), 'xp': m.get('xp', 500), 'deliverable': m.get('deliverable', ''), 'talonHint': m.get('talonHint', '')})
    pr = c.get('progression', {})
    total = sum(m['xp'] for m in missions) + pr.get('completionBonus', 0) + pr.get('reportBonus', 0)
    if pr.get('maxXP') and total != pr['maxXP']: errors.append(f'{cid}: XP adds to {total}, progression says {pr["maxXP"]}')
    tpl = ''
    if os.path.isfile(os.path.join(base, 'FINAL_REPORT_TEMPLATE.md')): tpl = open(os.path.join(base, 'FINAL_REPORT_TEMPLATE.md'), encoding='utf-8').read()
    im = ex.get('immersion', {}) or {}
    imm = {}
    if im:
        imm = {'hero': img(im.get('hero')), 'talon': img(im.get('talon')), 'badges': img(im.get('badges')), 'reportArt': img(im.get('reportArt')), 'executiveArt': img(im.get('executiveArt')),
               'missionArt': {k: img(v) for k, v in (im.get('missionArt') or {}).items()}, 'locations': im.get('locations', {}), 'narrative': im.get('narrative', {}), 'debrief': im.get('debrief', {}),
               'organization': dict(im.get('organization', {}), image=img((im.get('organization') or {}).get('image'))) if im.get('organization') else None,
               'adversary': dict(im.get('adversary', {}), symbol=img((im.get('adversary') or {}).get('symbol')), image=img((im.get('adversary') or {}).get('image'))) if im.get('adversary') else None}
        for k in imm['missionArt']:
            if k not in ids: errors.append(f'{cid}: immersion art for unknown mission {k}')
        for mm in missions:
            if imm['missionArt'].get(mm['id']): mm['scene'] = imm['missionArt'][mm['id']]
    for k, ms in ex.get('competencies', []):
        for x in ms:
            if x not in ids: errors.append(f'{cid}: competency {k} names unknown mission {x}')
    regs.append({'immersion': imm, 'competencies': ex.get('competencies', []), 'estimatedTime': ex.get('estimatedTime', ''),
                 'id': c['id'], 'title': c['title'], 'organization': c.get('organization', ''), 'banner': img(c.get('banner')), 'progression': pr,
                 'subtitle': ex.get('subtitle', ''), 'difficultyRange': ex.get('difficultyRange', ''), 'storyline': ex.get('storyline', ''), 'focus': ex.get('focus', []),
                 'objectives': ex.get('objectives', []), 'reportCriteria': ex.get('reportCriteria', []), 'reportTemplate': tpl, 'missions': missions})
if errors:
    print('\n'.join(errors)); sys.exit(1)
os.makedirs(os.path.dirname(OUT_JS), exist_ok=True)
open(OUT_JS, 'w', encoding='utf-8', newline='\n').write('  /* CAMPAIGN_DATA: generated by tools/make_campaigns.py from campaigns/<id>/. Fictional, synthetic training content. */\n'
    '  function campaignRegistry(){ return campaignRegistry.R || (campaignRegistry.R = ' + json.dumps(regs, ensure_ascii=False) + '); }\n')
print('campaigns built:', ', '.join(f'{r["id"]} ({len(r["missions"])} missions)' for r in regs))
