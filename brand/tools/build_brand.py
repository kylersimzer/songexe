"""Builds the final songexe brand SVGs into the folder given as its first argument (brand/final/ in this repo).

The mark is T6 from brand/tag.html: < > around a whole note.
The wordmark "songexe" is set in Fira Mono (SIL Open Font License) and converted to outlines.
"""
import math
import os
import sys

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

OUT = sys.argv[1]
FONT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)


def f(n):
    return f"{n:.2f}".rstrip("0").rstrip(".")


def ellipse_path(cx, cy, rx, ry, rot):
    """An ellipse as a path (two arcs), so it can share an even-odd fill with another."""
    t = math.radians(rot)
    x0, y0 = cx - rx * math.cos(t), cy - rx * math.sin(t)
    x1, y1 = cx + rx * math.cos(t), cy + rx * math.sin(t)
    return (f"M{f(x0)} {f(y0)}A{f(rx)} {f(ry)} {f(rot)} 1 0 {f(x1)} {f(y1)}"
            f"A{f(rx)} {f(ry)} {f(rot)} 1 0 {f(x0)} {f(y0)}Z")


def mark_body(ink, *, sw=2.0, lx=4.4, rx=19.6, h=9.0, w=3.4, nrx=3.5, nry=2.4):
    """< > around a whole note, on a 24 x 24 grid."""
    cy = 12
    left = f"M{f(lx + w / 2)} {f(cy - h / 2)}L{f(lx - w / 2)} {cy}L{f(lx + w / 2)} {f(cy + h / 2)}"
    right = f"M{f(rx - w / 2)} {f(cy - h / 2)}L{f(rx + w / 2)} {cy}L{f(rx - w / 2)} {f(cy + h / 2)}"
    note = ellipse_path(12, 12, nrx, nry, -14) + ellipse_path(12, 12, nrx * 0.62, nry * 0.42, -32)
    return (f'<path d="{left}{right}" fill="none" stroke="{ink}" stroke-width="{f(sw)}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{note}" fill="{ink}" fill-rule="evenodd"/>')


# Heavier, larger version for 16-32 px (favicons, title bars, app icons).
ICON = dict(sw=2.6, lx=4.1, rx=19.9, h=10, w=3.8, nrx=4.1, nry=2.85)


def svg(view, body, w=None, h=None):
    size = f' width="{w}" height="{h}"' if w else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}"{size}>{body}</svg>\n'


def write(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote", name)


# ---- wordmark: "songexe" as outlines ----
font = TTFont(FONT)
gs = font.getGlyphSet()
cmap = font.getBestCmap()
upm = font["head"].unitsPerEm
xh = font["OS/2"].sxHeight or 527
X_HEIGHT = 8.6  # in mark units: close to the height of the < >
scale = X_HEIGHT / xh
baseline = 12 + X_HEIGHT / 2  # lowercase letters centre on the mark's middle


def word_path(text, x0):
    pen = SVGPathPen(gs)
    x = 0
    for ch in text:
        gname = cmap[ord(ch)]
        tpen = TransformPen(pen, (scale, 0, 0, -scale, x0 + x * scale, baseline))
        gs[gname].draw(tpen)
        x += gs[gname].width
    return pen.getCommands(), x * scale


GAP = 5.5
wpath, wwidth = word_path("songexe", 24 + GAP)
LOCK_W = 24 + GAP + wwidth + 1


def lockup(ink):
    return svg(f"0 0 {f(LOCK_W)} 24", mark_body(ink) + f'<path d="{wpath}" fill="{ink}"/>',
               f(LOCK_W * 10), 240)


def wordmark(ink):
    p, ww = word_path("songexe", 0.5)
    return svg(f"0 3 {f(ww + 1)} 18", f'<path d="{p}" fill="{ink}"/>', f((ww + 1) * 10), 180)


# ---- files ----
write("songexe-mark.svg", svg("0 0 24 24", mark_body("#ffffff"), 240, 240))
write("songexe-mark-black.svg", svg("0 0 24 24", mark_body("#000000"), 240, 240))
write("songexe-mark-solid.svg", svg("0 0 24 24", mark_body("currentColor"), 240, 240))
write("songexe-mark-on-black.svg", svg("0 0 24 24", '<rect width="24" height="24" fill="#000000"/>'
                                       + mark_body("#ffffff"), 1024, 1024))
write("songexe-icon.svg", svg("0 0 24 24", mark_body("currentColor", **ICON), 24, 24))
write("favicon.svg", svg("0 0 24 24", '<rect width="24" height="24" rx="5.5" fill="#000000"/>'
                         + f'<g transform="translate(12 12) scale(0.82) translate(-12 -12)">{mark_body("#ffffff", **ICON)}</g>'))
write("songexe-lockup-white.svg", lockup("#ffffff"))
write("songexe-lockup-black.svg", lockup("#000000"))
write("songexe-wordmark-white.svg", wordmark("#ffffff"))
write("songexe-wordmark-black.svg", wordmark("#000000"))
print("x-height", xh, "upm", upm, "lockup width", f(LOCK_W))
