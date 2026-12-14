"""Add the Sentinel Hawk branding to the build base: Home banner, boot-screen background and
iPhone/iPad launch screens. Safe to re-run (each edit is skipped if already present).
Usage: python tools/inject_brand.py   (then python academy_src/build.py)
"""
import os, sys
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(APP, 'tools'))
from make_brand_images import SPLASHES
BASE = os.path.join(APP, 'index_backup_2026-12-01_before-academy.html')
h = open(BASE, encoding='utf-8').read()

def once(old, new, tag):
    global h
    if tag in h: return
    assert h.count(old) == 1, old[:70]
    h = h.replace(old, new)

# 1) iOS launch screens
links = ''.join(
    f'<link rel="apple-touch-startup-image" media="screen and (device-width: {cw}px) and (device-height: {ch}px) and (-webkit-device-pixel-ratio: {r}) and (orientation: portrait)" href="images/splash/splash-{cw*r}x{ch*r}.jpg">\n'
    for cw, ch, r in SPLASHES)
once('<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">\n',
     '<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">\n' + links, 'apple-touch-startup-image')

# 2) styles: boot background + home banner
once('  #boot-log{\n', '''  #boot-sequence{
    background:linear-gradient(rgba(5,7,12,0.05) 0%, rgba(5,7,12,0.15) 45%, rgba(5,7,12,0.88) 72%, rgba(5,7,12,0.97) 100%), url('images/boot-hawk.webp') center top / cover no-repeat, #05070c;
    align-items:flex-end;
    padding-bottom:max(40px, env(safe-area-inset-bottom));
    box-sizing:border-box;
  }
  #boot-log{ text-shadow:0 1px 3px rgba(0,0,0,0.9); background:rgba(5,7,12,0.74); border:1px solid rgba(56,189,248,0.25); border-radius:10px; padding:12px 16px; -webkit-backdrop-filter:blur(6px); backdrop-filter:blur(6px); box-sizing:border-box; }
  .home-hero{ position:relative; border-radius:14px; overflow:hidden; border:1px solid var(--border); margin:0 0 16px; background:#05070c; }
  .home-hero img{ display:block; width:100%; aspect-ratio:2.2 / 1; object-fit:cover; object-position:60% 20%; max-height:340px; }
  .home-hero-text{ position:absolute; left:0; right:0; bottom:0; padding:30px 20px 14px; background:linear-gradient(rgba(5,7,12,0), rgba(5,7,12,0.88)); }
  .home-hero-eyebrow{ font-family:var(--mono); font-size:11px; font-weight:700; letter-spacing:0.22em; text-transform:uppercase; color:#38bdf8; }
  .home-hero-title{ font-size:clamp(20px, 3.2vw, 32px); font-weight:800; line-height:1.15; color:#f1f5f9; margin-top:6px; text-shadow:0 2px 8px rgba(0,0,0,0.6); }
  .home-hero.no-img img{ display:none; }
  .home-hero.no-img .home-hero-text{ position:static; background:none; }
  @media (max-width:760px){ .home-hero img{ aspect-ratio:16 / 9; } .home-hero-text{ padding:24px 14px 10px; } }
  #boot-log{
''', '.home-hero{')

# 3) banner markup at the top of the Home panel
once('    <div id="home-panel" style="display:none;">\n      <div id="home-greeting"></div>',
     '''    <div id="home-panel" style="display:none;">
      <div id="home-hero" class="home-hero">
        <img src="images/hero-hawk-1254.webp" srcset="images/hero-hawk-720.webp 720w, images/hero-hawk-1254.webp 1254w" sizes="(max-width: 760px) 100vw, 960px" alt="A red-tailed hawk perched on a server in front of security dashboards" decoding="async">
        <div class="home-hero-text">
          <div class="home-hero-eyebrow">JIRSN CyberSec Academy</div>
          <div class="home-hero-title">Detect. Analyze. Respond. Certify.</div>
        </div>
      </div>
      <div id="home-greeting"></div>''', 'id="home-hero"')

# 4) if the banner image is missing (e.g. a local copy without the images folder), keep just the text
once('  /* ---------- Boot sequence ---------- */\n',
     '''  /* ---------- Home banner image fallback ---------- */
  (function(){
    const img = document.querySelector('#home-hero img');
    if(!img) return;
    const hide = () => { const hero = document.getElementById('home-hero'); if(hero) hero.classList.add('no-img'); };
    img.addEventListener('error', hide);
    if(img.complete && img.naturalWidth === 0 && img.getAttribute('src')) hide();
  })();

  /* ---------- Boot sequence ---------- */
''', 'Home banner image fallback')

open(BASE, 'w', encoding='utf-8', newline='\n').write(h)
print('brand edits in base: banner', 'id="home-hero"' in h, '| splash links', h.count('apple-touch-startup-image'))
