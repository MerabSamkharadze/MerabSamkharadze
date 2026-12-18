"""Minimal SVG typesetter: brand fonts -> outline paths, so the banner renders
identically everywhere (GitHub serves SVG through camo; webfonts never load)."""
import colorsys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen


def hsl(h, s, l):
    r, g, b = colorsys.hls_to_rgb(h / 360.0, l / 100.0, s / 100.0)
    return "#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b * 255))


class Face:
    """One weight of one variable font, ready to draw."""

    def __init__(self, path, wght):
        f = TTFont(path)
        if "fvar" in f:
            f = instancer.instantiateVariableFont(
                f, {"wght": wght}, inplace=False, updateFontNames=False
            )
        self.upem = f["head"].unitsPerEm
        self.glyphs = f.getGlyphSet()
        self.cmap = f.getBestCmap()
        self.hmtx = f["hmtx"]
        self._cache = {}

    def name(self, ch):
        return self.cmap.get(ord(ch))

    def path(self, gname):
        if gname not in self._cache:
            pen = SVGPathPen(self.glyphs, ntos=lambda v: f"{v:.0f}")
            self.glyphs[gname].draw(pen)
            self._cache[gname] = pen.getCommands()
        return self._cache[gname]

    def advance(self, gname):
        return self.hmtx[gname][0]


def measure(face, text, size, tracking=0.0):
    """Width in px. `tracking` is in em, like CSS letter-spacing."""
    units = 0.0
    for ch in text:
        g = face.name(ch)
        units += face.advance(g) if g else face.upem * 0.5
        units += tracking * face.upem
    return units * size / face.upem


def draw(face, text, size, x, y, fill, tracking=0.0, opacity=None):
    """A line of text as outlines, baseline at (x, y). Returns (svg, width_px)."""
    scale = size / face.upem
    pen_x, parts = 0.0, []
    for ch in text:
        g = face.name(ch)
        if g is None:
            pen_x += face.upem * 0.5 + tracking * face.upem
            continue
        d = face.path(g)
        if d.strip():
            parts.append(f'<path transform="translate({pen_x:.0f} 0)" d="{d}"/>')
        pen_x += face.advance(g) + tracking * face.upem
    op = f' fill-opacity="{opacity}"' if opacity is not None else ""
    svg = (
        f'<g transform="translate({x:.1f} {y:.1f}) scale({scale:.5f} {-scale:.5f})"'
        f' fill="{fill}"{op}>{"".join(parts)}</g>'
    )
    return svg, pen_x * scale
