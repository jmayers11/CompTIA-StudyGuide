"""Build the Sentinel Hawk brand images from images/source/sentinel-hawk.png.
Usage: python tools/make_brand_images.py
Writes:
  images/hero-hawk-1254.webp, images/hero-hawk-720.webp   Home banner (head, shoulders and dashboards)
  images/bg-server-1376.webp, -900.webp                  main-area background
  images/boot-hawk.webp                                    faded background behind the boot animation
  images/splash/splash-<w>x<h>.jpg                         iPhone/iPad launch screens (apple-touch-startup-image)
Also prints the <link> tags for the splash screens (inject_brand.py uses SPLASHES below).
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(APP, 'images'); SPL = os.path.join(IMG, 'splash')
SRC = os.path.join(IMG, 'source', 'sentinel-hawk.png')
BG = (5, 7, 12)
# (css width, css height, pixel ratio): common portrait iPhone and iPad screens
SPLASHES = [
    (440, 956, 3), (402, 874, 3), (430, 932, 3), (393, 852, 3), (390, 844, 3), (428, 926, 3),
    (375, 812, 3), (414, 896, 2), (375, 667, 2),
    (1024, 1366, 2), (834, 1194, 2), (820, 1180, 2), (810, 1080, 2), (744, 1133, 2),
]

def font(size, bold=True):
    for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
              'C:/Windows/Fonts/segoeuib.ttf' if bold else 'C:/Windows/Fonts/segoeui.ttf'):
        if os.path.exists(f): return ImageFont.truetype(f, size)
    return ImageFont.load_default()

def faded_square(img, n):
    """Square art with edges fading into the background colour."""
    art = img.resize((n, n), Image.LANCZOS).convert('RGB')
    mask = Image.new('L', (n, n), 0)
    ImageDraw.Draw(mask).ellipse((n * 0.04, n * 0.02, n * 0.96, n * 0.98), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(n * 0.07))
    out = Image.new('RGB', (n, n), BG); out.paste(art, (0, 0), mask)
    return out

if __name__ == '__main__':
    os.makedirs(SPL, exist_ok=True)
    src = Image.open(SRC).convert('RGB')
    W, H = src.size
    # Home banner: top band, keeps the hawk's head and the world-map dashboard
    band = src.crop((0, int(H * 0.01), W, int(H * 0.01) + int(W / 2.2)))
    band.save(os.path.join(IMG, 'hero-hawk-1254.webp'), quality=80, method=6)
    band.resize((720, int(720 / band.width * band.height)), Image.LANCZOS).save(os.path.join(IMG, 'hero-hawk-720.webp'), quality=78, method=6)
    # boot background
    src.save(os.path.join(IMG, 'boot-hawk.webp'), quality=80, method=6)   # full 1254 px: shown clearly on the launch screen
    # app background (server corridor), behind the main area
    bg = Image.open(os.path.join(IMG, 'source', 'server-room.jpg')).convert('RGB')
    bg.save(os.path.join(IMG, 'bg-server-1376.webp'), quality=72, method=6)
    bg.resize((900, int(900 / bg.width * bg.height)), Image.LANCZOS).save(os.path.join(IMG, 'bg-server-900.webp'), quality=70, method=6)
    # iOS launch screens
    for cw, ch, r in SPLASHES:
        w, h = cw * r, ch * r
        # full-bleed: hawk fills the screen from the top, fading to dark behind the title
        k = max(w / W, h / H); sw_, sh_ = int(W * k + 0.5), int(H * k + 0.5)
        big = src.resize((sw_, sh_), Image.LANCZOS)
        cx = int(sw_ * 0.45); left = max(0, min(sw_ - w, cx - w // 2))
        can = big.crop((left, 0, left + w, h)).convert('RGB')
        shade = Image.new('L', (1, h))
        for y in range(h):
            t = y / h
            shade.putpixel((0, y), int(255 * (0 if t < 0.55 else min(0.92, (t - 0.55) / 0.25 * 0.92))))
        can = Image.composite(Image.new('RGB', (w, h), BG), can, shade.resize((w, h)))
        d = ImageDraw.Draw(can)
        unit = min(w, h * 0.6)
        f1, f2 = font(int(unit * 0.032)), font(int(unit * 0.07))
        y = int(h * 0.80)
        for text, f, col, gap in (('J I R S N', f1, (56, 189, 248), 0.02), ('CYBERSEC ACADEMY', f2, (230, 237, 243), 0)):
            tw = d.textlength(text, font=f); d.text(((w - tw) / 2, y), text, font=f, fill=col); y += int(f.size * 1.35 + unit * gap)
        can.save(os.path.join(SPL, f'splash-{w}x{h}.jpg'), quality=78, optimize=True, progressive=True)
    print('brand images written')
