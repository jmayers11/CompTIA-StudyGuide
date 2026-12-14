"""Add the installable-app tags (manifest, icons) to the build base. Safe to re-run.
Usage: python tools/inject_pwa.py   (then python academy_src/build.py)"""
import os
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(APP, 'index_backup_2026-12-01_before-academy.html')
h = open(BASE, encoding='utf-8').read()
TAGS = ('<link rel="manifest" href="manifest.webmanifest">\n'
        '<link rel="icon" type="image/svg+xml" href="icons/icon.svg">\n'
        '<link rel="icon" type="image/png" sizes="32x32" href="icons/favicon-32.png">\n'
        '<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">\n')
if 'rel="manifest"' not in h:
    anchor = '<meta name="mobile-web-app-capable" content="yes">\n'
    assert h.count(anchor) == 1
    h = h.replace(anchor, anchor + TAGS)
h = h.replace('<meta name="apple-mobile-web-app-title" content="CyberSec Notes">', '<meta name="apple-mobile-web-app-title" content="CyberSec">')
open(BASE, 'w', encoding='utf-8', newline='\n').write(h)
print('PWA tags in base:', 'rel="manifest"' in h)
