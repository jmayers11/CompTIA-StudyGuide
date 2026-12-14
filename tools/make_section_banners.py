"""Section banners for the major areas of JIRSN CyberSec Academy.

Drop your own artwork into images/source/sections/ using these names (png, jpg, jpeg or webp):
    academy   -> Cyber Academy            (Knowledge and learning)
    soc       -> SOC Simulation Center    (Operational training)
    invest    -> Investigations           (Evidence and threat analysis)
    command   -> Command Center           (Technical proficiency; Command Line Lab + Commands & Queries)
    exam      -> Certification Center     (Exams and assessments)
    career    -> Career Center            (Professional development)
    ops       -> Operations pillar         (all Operations pages without their own banner)

Then run:  python tools/make_section_banners.py  &&  python tools/inject_nav2.py  &&  python academy_src/build.py
Only images that exist become banners; a section without an image shows no banner at all.
Use only artwork you own or are licensed to use (no watermarked or third-party images).
Output: images/sections/<key>-1400.webp and <key>-720.webp (a slim 14:3 strip) and <key>-tile.webp (16:10, for the Home tiles).
"""
import os, sys
from PIL import Image

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(APP, 'images', 'source', 'sections')
OUT = os.path.join(APP, 'images', 'sections')
# key -> (title, subtitle, panel ids)
SECTIONS = {
    'academy': ('Cyber Academy', 'Knowledge and learning', ['academy-panel']),
    'soc':     ('SOC Simulation Center', 'Operational training', ['soc-panel']),
    'invest':  ('Investigations', 'Evidence and threat analysis', ['invest-panel']),
    'command': ('Command Center', 'Technical proficiency', ['climastery-panel', 'cmdquery-panel']),
    'exam':    ('Certification Center', 'Exams and assessments', ['exam-panel']),
    'career':  ('Career Center', 'Professional development', ['careerprep-panel']),
    # Operations pillar banner: used on every Operations page that has no banner of its own above
    'ops':     ('Operations', 'Apply your skills in hands-on simulations', ['soc-panel', 'invest-panel', 'analyst-panel', 'climastery-panel',
                'cmdquery-panel', 'recognition-panel', 'reconops-panel', 'jobsim-panel', 'attacks-panel']),
}

def source_for(key):
    for ext in ('png', 'jpg', 'jpeg', 'webp'):
        p = os.path.join(SRC, key + '.' + ext)
        if os.path.exists(p): return p
    return None

def crop_strip(im, ratio=14 / 3):
    w, h = im.size
    if w / h > ratio:
        nw = int(h * ratio); x = (w - nw) // 2; return im.crop((x, 0, x + nw, h))
    nh = int(w / ratio); y = max(0, (h - nh) // 5)  # keep the upper part, where heads and subjects usually sit
    return im.crop((0, y, w, y + nh))

def main():
    os.makedirs(OUT, exist_ok=True)
    made = []
    for key in SECTIONS:
        src = source_for(key)
        if not src: continue
        im = crop_strip(Image.open(src).convert('RGB'))
        for width, q in ((1400, 74), (720, 70)):
            out = im.resize((width, round(width * 3 / 14)), Image.LANCZOS) if im.size[0] > width else im
            out.save(os.path.join(OUT, f'{key}-{width}.webp'), 'WEBP', quality=q, method=6)
        # Home pillar tile: 16:10, 640 wide
        full = Image.open(src).convert('RGB'); w, h = full.size
        if w / h > 1.6: nw = int(h * 1.6); x = (w - nw) // 2; full = full.crop((x, 0, x + nw, h))
        else: nh = int(w / 1.6); y = max(0, (h - nh) // 5); full = full.crop((0, y, w, y + nh))
        full.resize((640, 400), Image.LANCZOS).save(os.path.join(OUT, f'{key}-tile.webp'), 'WEBP', quality=72, method=6)
        made.append(key)
    print('banners built:', ', '.join(made) if made else 'none (no images in images/source/sections/)')

if __name__ == '__main__':
    main()
