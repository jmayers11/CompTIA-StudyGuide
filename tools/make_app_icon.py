"""Build every app-icon size from the owner's emblem (icons/source/cyber-hawk-shield.png).
Usage: python tools/make_app_icon.py
Writes to icons/: icon-512.png, icon-192.png, icon-maskable-512.png, apple-touch-icon.png (180),
favicon-32.png, favicon-16.png and icon.svg (an SVG wrapper around a small 128 px copy).
To change the icon, replace the source PNG and re-run.
"""
import os, io, base64
from PIL import Image, ImageFilter
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(APP, 'icons')
SRC = os.path.join(OUT, 'source', 'cyber-hawk-shield.png')
BG = (22, 27, 33, 255)          # the emblem tile's own dark charcoal, for full-bleed versions

src = Image.open(SRC).convert('RGBA')
box = src.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()   # trim the transparent margin
tile = src.crop(box)
side = max(tile.size)
sq = Image.new('RGBA', (side, side), (0, 0, 0, 0))
sq.paste(tile, ((side - tile.width) // 2, (side - tile.height) // 2))

def fit(img, n, sharpen=False):
    out = img.resize((n, n), Image.LANCZOS)
    return out.filter(ImageFilter.UnsharpMask(radius=0.6, percent=60, threshold=2)) if sharpen else out

def full_bleed(n, scale):
    """Opaque square: emblem tile scaled onto its own background colour (for masks and iOS)."""
    canvas = Image.new('RGBA', (n, n), BG)
    k = int(round(n * scale)); art = fit(sq, k)
    canvas.alpha_composite(art, ((n - k) // 2, (n - k) // 2))
    return canvas

fit(sq, 512).save(os.path.join(OUT, 'icon-512.png'), optimize=True)
fit(sq, 192, True).save(os.path.join(OUT, 'icon-192.png'), optimize=True)
full_bleed(512, 0.72).save(os.path.join(OUT, 'icon-maskable-512.png'), optimize=True)    # shield stays inside the 80% safe circle
full_bleed(180, 0.98).convert('RGB').save(os.path.join(OUT, 'apple-touch-icon.png'), optimize=True)  # iOS rounds corners itself
fit(sq, 32, True).save(os.path.join(OUT, 'favicon-32.png'), optimize=True)
fit(sq, 16, True).save(os.path.join(OUT, 'favicon-16.png'), optimize=True)
buf = io.BytesIO(); fit(sq, 128, True).quantize(colors=200, method=Image.FASTOCTREE).save(buf, 'PNG', optimize=True)
b64 = base64.b64encode(buf.getvalue()).decode()
open(os.path.join(OUT, 'icon.svg'), 'w', encoding='utf-8').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 256 256" width="256" height="256">'
    f'<image width="256" height="256" href="data:image/png;base64,{b64}" xlink:href="data:image/png;base64,{b64}"/></svg>\n')
print('icons written from', os.path.relpath(SRC, APP))
