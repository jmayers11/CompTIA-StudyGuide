"""Build the CySA+ Academy into the app.

Usage (run from the app folder, the one that contains index.html):
    python academy_src/build.py            -> writes academy_build.html (safe; nothing deployed)
    python academy_src/build.py --deploy   -> backs up index.html, then replaces it with the build

How it works: it starts from the pre-Academy base file (BASE below), inserts the outline,
every lessons_m*.py file, the engine and the CSS via patch.py, then checks the script parses.
IMPORTANT: if you change non-Academy code in index.html, make the same change in BASE too,
or the next build will drop it. See AGENTS.md.
"""
import os, shutil, subprocess, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.dirname(HERE)
BASE = os.path.join(APP, 'index_backup_2026-12-01_before-academy.html')
OUT = os.path.join(APP, 'academy_build.html')

shutil.copyfile(BASE, OUT)
subprocess.check_call([sys.executable, os.path.join(HERE, 'patch.py'), OUT])

# Syntax check of the main <script> block, if Node is available.
h = open(OUT, encoding='utf-8').read()
s = h.index('\n<script>\n') + 10; e = h.index('\n</script>', s)
js = os.path.join(APP, 'academy_build_main.js')
open(js, 'w', encoding='utf-8').write(h[s:e])
try:
    subprocess.check_call(['node', '-e', "new Function(require('fs').readFileSync(process.argv[1],'utf8'))", js])
    print('script syntax OK')
except FileNotFoundError:
    print('node not found: skipped syntax check (run the tests before deploying)')
finally:
    os.remove(js)

if '--deploy' in sys.argv:
    # Copied-text check: a passage too close to a reference book, slide deck or quiz stops the deploy.
    if subprocess.call([sys.executable, os.path.join(APP, 'tools', 'content_rights', 'check_copied_text.py'), OUT]) != 0:
        sys.exit('NOT DEPLOYED: copied-text check failed (see above)')
    stamp = datetime.datetime.now().strftime('%Y-%m-%d_%H%M')
    os.makedirs(os.path.join(APP, 'backups', 'deploys'), exist_ok=True)
    bak = os.path.join(APP, 'backups', 'deploys', f'index_backup_{stamp}_before-academy-build.html')
    shutil.copyfile(os.path.join(APP, 'index.html'), bak)
    shutil.copyfile(OUT, os.path.join(APP, 'index.html'))
    os.remove(OUT)
    print('deployed; previous index.html saved as', os.path.basename(bak))
else:
    print('built', OUT)
