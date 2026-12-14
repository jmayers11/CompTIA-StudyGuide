"""Draw the app icon (original design: angular 'cyber falcon' in teal and blue) and export
every size the installable app needs. Usage: python tools/make_app_icon.py
Writes to icons/: icon.svg, icon-192.png, icon-512.png, icon-maskable-512.png,
apple-touch-icon.png (180), favicon-32.png, favicon-16.png.
"""
import os, math, cairo
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(APP, 'icons'); os.makedirs(OUT, exist_ok=True)

def hexc(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16)/255, int(h[2:4], 16)/255, int(h[4:6], 16)/255, a)

def poly(c, pts, fill, stroke=None, lw=0):
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path()
    if isinstance(fill, cairo.Pattern): c.set_source(fill)
    else: c.set_source_rgba(*fill)
    if stroke: c.fill_preserve(); c.set_source_rgba(*stroke); c.set_line_width(lw); c.stroke()
    else: c.fill()

def lin(x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for off, col in stops: g.add_color_stop_rgba(off, *col)
    return g

def rounded(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 3*math.pi/2); c.close_path()

def draw(c, full_bleed=False, art_scale=1.0):
    """Draw in a 512x512 design space."""
    # --- background tile
    if full_bleed: c.rectangle(0, 0, 512, 512)
    else: rounded(c, 8, 8, 496, 496, 104)
    bg = cairo.RadialGradient(300, 210, 20, 256, 256, 380)
    bg.add_color_stop_rgba(0, *hexc('#123049'))
    bg.add_color_stop_rgba(0.55, *hexc('#0b1626'))
    bg.add_color_stop_rgba(1, *hexc('#060b14'))
    c.set_source(bg); c.fill_preserve()
    c.save(); c.clip()
    # faint circuit grid in the background
    c.set_line_width(2)
    for (x0, y0, x1, y1, x2, y2) in [(40, 470, 150, 470, 190, 430), (470, 90, 420, 90, 390, 60), (470, 400, 430, 400, 400, 430), (40, 120, 90, 120, 120, 90)]:
        c.set_source_rgba(*hexc('#38bdf8', 0.16)); c.move_to(x0, y0); c.line_to(x1, y1); c.line_to(x2, y2); c.stroke()
        c.arc(x2, y2, 5, 0, 2*math.pi); c.fill()
    c.restore()

    c.save()
    c.translate(256, 256); c.scale(art_scale, art_scale); c.translate(-256, -268)

    # --- swept-back feather blades (left): tapered spears, each with a circuit trace
    blades = [
        ([(262, 168), (150, 128), (34, 104), (140, 160), (244, 214)], '#5eead4', '#0f766e'),
        ([(250, 212), (140, 196), (22, 196), (132, 226), (246, 258)], '#2dd4bf', '#0e7490'),
        ([(250, 256), (140, 262), (34, 290), (146, 294), (254, 302)], '#38bdf8', '#0369a1'),
        ([(258, 298), (160, 330), (70, 384), (178, 364), (270, 342)], '#60a5fa', '#1d4ed8'),
        ([(272, 340), (196, 392), (142, 458), (222, 414), (292, 376)], '#3b82f6', '#1e3a8a'),
    ]
    for pts, a, b in blades:
        g = lin(pts[0][0], pts[0][1], pts[2][0], pts[2][1], [(0, hexc(a)), (1, hexc(b, 0.95))])
        poly(c, pts, g, hexc('#020617', 0.6), 2.5)
        bx, by = (pts[0][0]+pts[4][0])/2, (pts[0][1]+pts[4][1])/2
        tx, ty = pts[2]
        px, py = bx+(tx-bx)*0.62, by+(ty-by)*0.62
        c.set_source_rgba(*hexc('#e0f2fe', 0.8)); c.set_line_width(2.6)
        c.move_to(bx-10, by); c.line_to(px, py); c.stroke()
        c.arc(px, py, 5, 0, 2*math.pi); c.fill()

    edge = hexc('#020617', 0.65)
    # --- head facets
    poly(c, [(206, 196), (280, 142), (362, 134), (414, 158), (402, 200), (300, 200)],
         lin(206, 196, 414, 158, [(0, hexc('#0f766e')), (1, hexc('#22d3ee'))]), edge, 2.5)                      # crown
    poly(c, [(206, 196), (300, 200), (292, 252), (252, 352), (226, 304), (234, 244)],
         lin(206, 196, 252, 352, [(0, hexc('#115e59')), (1, hexc('#0c4a6e'))]), edge, 2.5)                       # nape
    poly(c, [(300, 200), (402, 200), (414, 228), (382, 264), (320, 264), (292, 252)],
         lin(300, 200, 414, 228, [(0, hexc('#155e75')), (1, hexc('#38bdf8'))]), edge, 2.5)                       # cheek
    poly(c, [(292, 252), (382, 264), (366, 330), (304, 386), (252, 352)],
         lin(292, 252, 304, 386, [(0, hexc('#1e40af')), (1, hexc('#0b1a3a'))]), edge, 2.5)                       # throat
    c.set_source_rgba(*hexc('#ccfbf1', 0.28)); c.set_line_width(2)
    for (x, y) in [(250, 178), (282, 164), (316, 156), (262, 268), (250, 236), (272, 318)]:
        c.move_to(x - 12, y + 8); c.line_to(x, y); c.line_to(x + 12, y + 8); c.stroke()
    # falcon malar stripe under the eye
    poly(c, [(344, 204), (366, 206), (346, 268), (326, 300), (322, 262)], hexc('#0b1f33'), hexc('#020617', 0.5), 2)
    # beak: strong raptor hook, steel with a teal edge
    poly(c, [(414, 158), (448, 166), (474, 188), (488, 222), (484, 262), (466, 304), (458, 272), (444, 250), (422, 236), (402, 200)],
         lin(420, 160, 480, 296, [(0, hexc('#f1f5f9')), (0.5, hexc('#94a3b8')), (1, hexc('#1e293b'))]), edge, 2.5)
    poly(c, [(422, 236), (444, 250), (450, 262), (420, 258), (400, 246)],
         lin(414, 228, 452, 258, [(0, hexc('#475569')), (1, hexc('#0f172a'))]), edge, 2.5)                       # lower mandible
    c.set_source_rgba(*hexc('#5eead4')); c.set_line_width(4)
    c.move_to(418, 165); c.line_to(448, 174); c.line_to(472, 196); c.stroke()                                      # cere edge
    # fierce brow ridge and glowing eye
    eg = cairo.RadialGradient(368, 190, 2, 368, 190, 26)
    eg.add_color_stop_rgba(0, *hexc('#ecfeff')); eg.add_color_stop_rgba(0.35, *hexc('#67e8f9')); eg.add_color_stop_rgba(1, *hexc('#0891b2', 0))
    c.set_source(eg); c.arc(368, 190, 26, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('#020617')); c.arc(370, 191, 6, 0, 2*math.pi); c.fill()
    c.set_source_rgba(*hexc('#ffffff')); c.arc(365, 186, 2.4, 0, 2*math.pi); c.fill()
    poly(c, [(304, 166), (408, 150), (420, 170), (384, 178), (344, 182)], hexc('#04121f'), hexc('#22d3ee', 0.35), 1.5)
    # circuit traces on the head
    c.set_source_rgba(*hexc('#a5f3fc', 0.85)); c.set_line_width(2.8)
    for path in [[(240, 220), (276, 230), (296, 214)], [(276, 300), (300, 316), (318, 352)], [(388, 238), (370, 250)]]:
        c.move_to(*path[0]); [c.line_to(*q) for q in path[1:]]; c.stroke()
        c.arc(*path[-1], 4.6, 0, 2*math.pi); c.fill()
    c.restore()

def render_png(path, size, full_bleed=False, art_scale=1.0):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size); c = cairo.Context(s)
    c.scale(size/512, size/512); draw(c, full_bleed, art_scale); s.write_to_png(path)

def render_svg(path):
    s = cairo.SVGSurface(path, 512, 512); c = cairo.Context(s); draw(c); s.finish()

if __name__ == '__main__':
    render_svg(os.path.join(OUT, 'icon.svg'))
    for n in (512, 192): render_png(os.path.join(OUT, f'icon-{n}.png'), n)
    render_png(os.path.join(OUT, 'icon-maskable-512.png'), 512, full_bleed=True, art_scale=0.78)  # safe zone for Android/Chrome masks
    render_png(os.path.join(OUT, 'apple-touch-icon.png'), 180, full_bleed=True, art_scale=0.92)   # iOS rounds the corners itself
    for n in (32, 16): render_png(os.path.join(OUT, f'favicon-{n}.png'), n)
    print('icons written to', OUT)
