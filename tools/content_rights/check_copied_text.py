"""Copied-text check. Compares the app's text with the owner's reference books, slides and quizzes (local files only;
they are never uploaded). Exit code 1 = a passage matches too closely, which blocks build.py --deploy.
Usage: python3 tools/content_rights/check_copied_text.py [html]
Fails on: a shared run of 14+ words (8+ of them real words), or a question of 8+ words that is 85%+ shared.
Reviewed standard facts go in allowed_phrases.json. A pass lowers risk; it is not legal clearance."""
import collections, glob, hashlib, html as H, json, os, pickle, re, subprocess, sys, tempfile, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); APP = os.path.dirname(os.path.dirname(HERE)); K = 8
ROOTS = [os.path.join(APP, 'Non App Folders'), os.path.join(os.path.dirname(APP), 'CS0-004 CompTIA CySA+'), os.path.join(os.path.dirname(APP), 'SYO-701 CompTIA Security+')]
tok = lambda t: re.findall(r'[a-z0-9]+', re.sub(r"[’']", '', t.lower()))
key = lambda ws: int.from_bytes(hashlib.blake2b(' '.join(ws).encode(), digest_size=8).digest(), 'big')
def text_of(p):
    e = p.lower().rsplit('.', 1)[-1]
    if e == 'pdf':
        r = subprocess.run(['pdftotext', p, '-'], capture_output=True, timeout=300); return r.stdout.decode('utf8', 'ignore')
    if e == 'txt': return open(p, encoding='utf8', errors='ignore').read()
    pat = {'epub': r'\.x?html?$', 'pptx': r'ppt/(slides|notesSlides)/[^/]+\.xml$', 'docx': r'word/document\.xml$'}[e]
    z = zipfile.ZipFile(p); return '\n'.join(H.unescape(re.sub(r'<[^>]+>', ' ', z.read(n).decode('utf8', 'ignore'))) for n in z.namelist() if re.search(pat, n))
def sources():
    out = []
    for r in ROOTS:
        for d, _, fs in os.walk(r):
            out += [os.path.join(d, f) for f in fs if re.search(r'\.(pdf|epub|pptx|docx)$', f, re.I) or re.search(r'(transcript|recap).*\.txt$', f, re.I)]
    return sorted(out)
def index(files):
    sig = hashlib.sha1(repr([(os.path.basename(f), os.path.getsize(f)) for f in files]).encode()).hexdigest()[:16]
    c = os.path.join(tempfile.gettempdir(), 'jirsn_copycheck_' + sig + '.pkl')
    if os.path.exists(c): return pickle.load(open(c, 'rb'))
    idx, names = {}, []
    for f in files:
        w = tok(text_of(f)); names.append((os.path.basename(f), len(w)))
        for i in range(len(w) - K + 1): idx.setdefault(key(w[i:i+K]), len(names) - 1)
    pickle.dump((idx, names), open(c, 'wb')); return idx, names
def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(APP, 'index.html'); files = sources()
    if not files: print('copied-text check: SKIPPED, no reference files found'); return 0
    idx, names = index(files); empty = [n for n, c in names if c < 50]
    allow = [' '.join(tok(x)) for x in json.load(open(os.path.join(HERE, 'allowed_phrases.json'), encoding='utf8'))]
    h = open(path, encoding='utf8').read(); s = h.index('\n<script>\n'); body = h[s:h.index('\n</script>', s)]
    bad, n = [], 0
    for m in re.finditer(r"""(question"?: ?)?('(?:[^'\\\n]|\\.)*'|"(?:[^"\\\n]|\\.)*")""", body):
        raw = m.group(2)[1:-1]
        if raw.count(' ') < 7: continue
        for part in re.split(r'\\n|\n', raw):
            w = tok(re.sub(r"\\(.)", r'\1', part)); n += 1
            hit = [i for i in range(len(w) - K + 1) if key(w[i:i+K]) in idx]
            if not hit: continue
            cov = set(); [cov.update(range(i, i + K)) for i in hit]
            if m.group(1) and len(w) >= 8 and len(cov) / len(w) >= .85:
                t = ' '.join(w)
                if not any(a in t or t in a for a in allow): bad.append(('question', len(w), t, names[idx[key(w[hit[0]:hit[0]+K])]][0]))
                continue
            i = 0
            while i < len(hit):
                j = i
                while j + 1 < len(hit) and hit[j+1] == hit[j] + 1: j += 1
                run = w[hit[i]:hit[j]+K]
                if len(run) >= 14 and sum(x.isalpha() and len(x) > 2 for x in run) >= 8:
                    t = ' '.join(run)
                    if not any(a in t for a in allow): bad.append(('passage', len(run), t, names[idx[key(run[:K])]][0]))
                i = j + 1
    print(f'copied-text check: {n} text items against {len(files)} reference files' + (f' ({len(empty)} had no readable text: {", ".join(empty)})' if empty else '') + f', {len(bad)} too close')
    for b in sorted(bad, key=lambda b: -b[1]): print('  ', b[0], b[1], 'words |', b[2][:260], '<-', b[3][:50])
    return 1 if bad else 0
sys.exit(main())
