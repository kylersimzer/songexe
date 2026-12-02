"""Draws songexe's app icons (PNG + Windows .ico) from the <o> mark, into the app's icons/ folder.

Usage:  python build_app_icons.py <icons folder>
Needs Pillow. The geometry matches build_brand.py: < > around a whole note on a 24 x 24 grid.
"""
import math
import os
import sys

from PIL import Image, ImageDraw

OUT = sys.argv[1]
SS = 4  # supersampling, for smooth edges

INK = (255, 255, 255, 255)
TILE = (0, 0, 0, 255)

MARK = dict(sw=2.0, lx=4.4, rx=19.6, h=9.0, w=3.4, nrx=3.5, nry=2.4)   # the full mark
ICON = dict(sw=2.6, lx=4.1, rx=19.9, h=10, w=3.8, nrx=4.1, nry=2.85)   # heavier, for small sizes


def ellipse_pts(cx, cy, rx, ry, rot, n=180):
    t = math.radians(rot)
    return [(cx + rx * math.cos(a) * math.cos(t) - ry * math.sin(a) * math.sin(t),
             cy + rx * math.cos(a) * math.sin(t) + ry * math.sin(a) * math.cos(t))
            for a in (2 * math.pi * i / n for i in range(n))]


def draw_mark(d, geo, ox, oy, s, ink, hole):
    """Draw the mark: 24-unit grid placed at (ox, oy), s pixels per unit."""
    P = lambda x, y: (ox + x * s, oy + y * s)
    g = geo
    sw = g['sw'] * s
    for cx, dirn in ((g['lx'], 1), (g['rx'], -1)):
        back, tip = cx + dirn * g['w'] / 2, cx - dirn * g['w'] / 2
        pts = [P(back, 12 - g['h'] / 2), P(tip, 12), P(back, 12 + g['h'] / 2)]
        d.line(pts, fill=ink, width=round(sw), joint='curve')
        for x, y in pts:  # round ends and corner
            d.ellipse([x - sw / 2, y - sw / 2, x + sw / 2, y + sw / 2], fill=ink)
    d.polygon([P(x, y) for x, y in ellipse_pts(12, 12, g['nrx'], g['nry'], -14)], fill=ink)
    d.polygon([P(x, y) for x, y in ellipse_pts(12, 12, g['nrx'] * 0.62, g['nry'] * 0.42, -32)], fill=hole)


def icon(size, *, maskable=False, geo=None):
    """Black tile (rounded, or full-bleed for maskable) with the white mark."""
    big = size * SS
    im = Image.new('RGBA', (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if maskable:
        d.rectangle([0, 0, big, big], fill=TILE)
        scale = 0.6  # keep the mark inside the safe circle that launchers crop to
    else:
        d.rounded_rectangle([0, 0, big - 1, big - 1], radius=big * 5.5 / 24, fill=TILE)
        scale = 0.82
    geo = geo or (ICON if size <= 48 else MARK)
    s = big / 24 * scale
    off = (big - 24 * s) / 2
    draw_mark(d, geo, off, off, s, INK, TILE)
    return im.resize((size, size), Image.LANCZOS)


os.makedirs(OUT, exist_ok=True)
icon(192).save(os.path.join(OUT, 'icon-192.png'))
icon(512).save(os.path.join(OUT, 'icon-512.png'))
icon(512, maskable=True).save(os.path.join(OUT, 'icon-maskable-512.png'))
icon(180).save(os.path.join(OUT, 'apple-touch-icon.png'))
sizes = [16, 24, 32, 48, 64, 128, 256]
frames = [icon(n) for n in sizes]
frames[-1].save(os.path.join(OUT, 'songexe.ico'), sizes=[(n, n) for n in sizes], append_images=frames[:-1])
print('wrote icons to', OUT)
