"""Study-Bot avatar: crops the owner's red-tailed hawk badge (images/source/bot-hawk.png) to a round,
transparent-edged avatar. Output: images/bot-hawk-128.webp and bot-hawk-256.webp."""
import os
from PIL import Image, ImageDraw
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = Image.open(os.path.join(APP, 'images', 'source', 'bot-hawk.png')).convert('RGB')
cx, cy, r = 977, 746, 220            # centre and radius of the badge's outer red ring in the source image
box = (cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6)
im = src.crop(box)
S = im.size[0]
big = 4 * S
mask = Image.new('L', (big, big), 0)
ImageDraw.Draw(mask).ellipse((4 * 4, 4 * 4, big - 4 * 4, big - 4 * 4), fill=255)
mask = mask.resize((S, S), Image.LANCZOS)
im.putalpha(mask)
for n in (128, 256):
    im.resize((n, n), Image.LANCZOS).save(os.path.join(APP, 'images', f'bot-hawk-{n}.webp'), 'WEBP', quality=86, method=6)
print('bot avatar written')
