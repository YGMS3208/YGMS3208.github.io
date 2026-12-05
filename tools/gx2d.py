# -*- coding: utf-8 -*-
"""A small kit for the explanatory figures in the guides (2026-12-04): side views and sections drawn like a technical
illustration, not like a box diagram. Steel is shaded as a real cylinder (light band near the top, dark at the bottom),
grinding wheels carry their grain, tools are gold, machine bodies are pale and quiet. Colours of the shading live in the
shared gradient set (DEFS, put into every page by figdefs.py); lines and labels use the site's CSS variables.

Orientation rules (the reason this kit exists):
  * one figure = one view. In a side view of a shaft (axis left-right), a grinding wheel whose axis is parallel to the
    shaft is a RECTANGLE (its width by its diameter), never a circle. A circle is only right in an end view, looking
    along the axes.
  * say which view it is in the caption or a small note (上から見た図・横から見た図・断面).
"""
import math

def _f(v): return f"{v:.1f}".rstrip("0").rstrip(".")

# ---------------------------------------------------------------- shared gradients (objectBoundingBox, so one set fits every size)
def _lg(i, stops, v=True):
    a = 'x1="0" y1="0" x2="0" y2="1"' if v else 'x1="0" y1="0" x2="1" y2="0"'
    return f'<linearGradient id="{i}" {a}>' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + "</linearGradient>"
_ST = [(0, "#8E979F"), (.1, "#C9CFD5"), (.28, "#F4F6F8"), (.5, "#C7CDD3"), (.82, "#8D969F"), (1, "#6C757E")]
_GW = [(0, "#A79F91"), (.12, "#D6CFC3"), (.3, "#F1ECE3"), (.55, "#D5CDBF"), (.85, "#A59C8C"), (1, "#8E8576")]
_TL = [(0, "#A98843"), (.14, "#D9BE7F"), (.32, "#FBF0CE"), (.56, "#DCC184"), (.86, "#A9894A"), (1, "#8C6F35")]
_DK = [(0, "#3C4148"), (.25, "#6E757D"), (.45, "#59606A"), (1, "#2A2E33")]
_PT = [(0, "#FBFAF7"), (.6, "#EEECE6"), (1, "#DCDAD2")]
DEFS = ("".join([_lg("x-st", _ST), _lg("x-stv", _ST, False), _lg("x-gw", _GW), _lg("x-gwv", _GW, False), _lg("x-tl", _TL), _lg("x-tlv", _TL, False),
                 _lg("x-dk", _DK), _lg("x-dkv", _DK, False), _lg("x-pt", _PT), _lg("x-ptd", [(0, "#3B3A36"), (.6, "#302F2B"), (1, "#262521")]),
                 _lg("x-top", [(0, "#FFFFFF"), (1, "#E3E7EB")]), _lg("x-side", [(0, "#B9C0C7"), (1, "#8E979F")]),
                 _lg("x-fr", [(0, "#DCE3EA"), (1, "#B8C2CC")])])
        + '<radialGradient id="x-gwe" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#F3EEE6"/><stop offset=".7" stop-color="#D4CCBE"/><stop offset="1" stop-color="#ADA495"/></radialGradient>'
        + '<radialGradient id="x-ste" cx=".4" cy=".36" r=".72"><stop offset="0" stop-color="#FAFBFC"/><stop offset=".65" stop-color="#C9D0D6"/><stop offset="1" stop-color="#8F98A1"/></radialGradient>'
        + '<radialGradient id="x-shd" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#000" stop-opacity=".22"/><stop offset=".7" stop-color="#000" stop-opacity=".07"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
        + '<pattern id="x-hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="#D6DCE1"/><line x1="0" y1="0" x2="0" y2="6" stroke="#7F8891" stroke-width="1"/></pattern>'
        + '<pattern id="x-hatchw" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><rect width="6" height="6" fill="#E9E1D2"/><line x1="0" y1="0" x2="0" y2="6" stroke="#A3967E" stroke-width="1"/></pattern>')

# classes (styles in gxstyle.py, ".lab .x-…")
#   x-st steel, axis left-right · x-stv steel, axis up-down · x-ste steel end face · x-gw / x-gwv / x-gwe wheel · x-tl / x-tlv tool
#   x-dk dark (chuck, jaws) · x-pt machine body · x-top / x-side box faces · x-cut section (hatched) · x-cutw wheel section
#   x-shd soft shadow · x-mfe machined surface (accent) · x-cl centre line · x-ldr leader · x-rot rotation arrow · x-spk sparks

def rect(x, y, w, h, cls, r=0):
    return f'<rect class="{cls}" x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}"' + (f' rx="{_f(r)}"' if r else "") + "/>"
def path(d, cls): return f'<path class="{cls}" d="{d}"/>'
def poly(pts, cls): return path("M" + " L".join(f"{_f(x)} {_f(y)}" for x, y in pts) + "Z", cls)
def pline(pts, cls): return path("M" + " L".join(f"{_f(x)} {_f(y)}" for x, y in pts), cls)
def line(x1, y1, x2, y2, cls): return f'<line class="{cls}" x1="{_f(x1)}" y1="{_f(y1)}" x2="{_f(x2)}" y2="{_f(y2)}"/>'
def circ(cx, cy, r, cls): return f'<circle class="{cls}" cx="{_f(cx)}" cy="{_f(cy)}" r="{_f(r)}"/>'
def ell(cx, cy, rx, ry, cls): return f'<ellipse class="{cls}" cx="{_f(cx)}" cy="{_f(cy)}" rx="{_f(rx)}" ry="{_f(ry)}"/>'
def txt(x, y, t, cls="", anchor="start"):
    return f'<text x="{_f(x)}" y="{_f(y)}" text-anchor="{anchor}"' + (f' class="{cls}"' if cls else "") + f">{t}</text>"

def shadow(cx, cy, rx, ry=None): return ell(cx, cy, rx, ry or rx * .09, "x-shd")
def cl(x1, y1, x2, y2): return line(x1, y1, x2, y2, "x-cl")

def head(x, y, ang, cls="x-ah", L=9, W=4):
    c, s = math.cos(ang), math.sin(ang)
    return poly([(x, y), (x - L * c + W * s, y - L * s - W * c), (x - L * c - W * s, y - L * s + W * c)], cls)
def arrow(x1, y1, x2, y2, cls="x-ar", hcls="x-ah"):
    """a motion arrow (feed, infeed, traverse): accent, with a solid head"""
    return line(x1, y1, x2, y2, cls) + head(x2, y2, math.atan2(y2 - y1, x2 - x1), hcls)
def arrow2(x1, y1, x2, y2):
    """a back-and-forth motion (traverse, oscillation)"""
    a = math.atan2(y2 - y1, x2 - x1)
    return line(x1, y1, x2, y2, "x-ar") + head(x2, y2, a) + head(x1, y1, a + math.pi)
def dim(x1, y1, x2, y2, label="", off=(0, -6), tcls="sm"):
    a = math.atan2(y2 - y1, x2 - x1)
    o = line(x1, y1, x2, y2, "x-dim") + head(x2, y2, a, "x-dh", 7, 2.6) + head(x1, y1, a + math.pi, "x-dh", 7, 2.6)
    if label: o += txt((x1 + x2) / 2 + off[0], (y1 + y2) / 2 + off[1], label, tcls, "middle")
    return o
def callout(px, py, tx, ty, text, anchor="start", cls=""):
    """a leader from a point on the drawing to a short label"""
    return circ(px, py, 2.2, "x-ld") + pline([(px, py), (tx, ty)], "x-ldr") + txt(tx + (4 if anchor == "start" else -4 if anchor == "end" else 0), ty + 4, text, cls, anchor)

def rot(cx, cy, rx, ry, a0=200, a1=340, cls="x-ar"):
    """a rotation arrow drawn as part of an ellipse around an axis (angles in degrees, the head at a1)"""
    pts = [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in [a0 + (a1 - a0) * i / 24 for i in range(25)]]
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    return pline(pts, cls + " x-rot") + head(x2, y2, math.atan2(y2 - y1, x2 - x1))
def rot_axis_h(x, cy, r):
    """rotation about a left-right axis, seen from the side: a front half-ellipse with a head"""
    return rot(x, cy, r * .32, r * 1.12, 115, 245)

# ---------------------------------------------------------------- parts
def shaft(x, cy, segs, cls="x-st", ends=True):
    """a stepped shaft, axis left-right; segs = [(length, diameter), …]. Each step is shaded as its own cylinder."""
    o, xs = "", x
    for L, D in segs:
        o += rect(xs, cy - D / 2, L, D, cls)
        xs += L
    # one clean outline over the steps
    pts, xs = [], x
    for L, D in segs: pts += [(xs, cy - D / 2), (xs + L, cy - D / 2)]; xs += L
    for L, D in reversed(segs): pts += [(xs, cy + D / 2), (xs - L, cy + D / 2)]; xs -= L
    o += poly(pts, "x-ol")
    return o
def shaft_len(segs): return sum(L for L, _ in segs)

def centre_hole(x, cy, depth=10, d=8, right=False):
    """the 60° centre hole at a shaft end, drawn as a hidden-line cone"""
    s = -1 if right else 1
    return pline([(x, cy - d / 2), (x + s * depth * .7, cy - d * .18), (x + s * depth, cy), (x + s * depth * .7, cy + d * .18), (x, cy + d / 2)], "x-hid")

def centre(xtip, cy, right=False, L=26, D=20, body=None):
    """a dead centre (60° point) pointing at the work from the left (right=False) or from the right"""
    s = 1 if right else -1                         # body side
    cone = [(xtip, cy), (xtip + s * D * .9, cy - D / 2), (xtip + s * D * .9, cy + D / 2)]
    o = poly(cone, "x-stv" if False else "x-st") + rect(min(xtip + s * D * .9, xtip + s * (D * .9 + L)), cy - D / 2, L, D, "x-st")
    return o

def box(x, y, w, h, cls="x-pt", r=4): return rect(x, y, w, h, cls, r)

def wheel(cx, cy, width, dia, spindle=True, side="top"):
    """a grinding wheel whose axis is left-right, seen from the side or from above: a rectangle of its width × diameter
    with grain, flanges and the spindle. The axis line is drawn too."""
    x, y = cx - width / 2, cy - dia / 2
    o = rect(x, y, width, dia, "x-gw", 2)
    # grain: fixed pseudo-random speckle
    k = 7
    for i in range(int(width * dia / 70)):
        k = (k * 1103515245 + 12345) % 2147483648
        px = x + 2 + (k % 1000) / 1000 * (width - 4); k = (k * 1103515245 + 12345) % 2147483648
        py = y + 2 + (k % 1000) / 1000 * (dia - 4)
        o += circ(px, py, .7, "x-grn")
    fl = dia * .42
    if spindle:
        o += rect(x - 7, cy - fl / 2, 7, fl, "x-dk", 1.5) + rect(x + width, cy - fl / 2, 7, fl, "x-dk", 1.5)
        o += rect(x + width + 7, cy - dia * .09, 46, dia * .18, "x-st")
    o += cl(x - 16, cy, x + width + 60, cy)
    return o

def wheel_end(cx, cy, r, hub=.3):
    """a grinding wheel seen along its axis (end view): a disc. Use only in an end view."""
    o = circ(cx, cy, r, "x-gwe")
    k = 11
    for i in range(int(r * r / 22)):
        k = (k * 1103515245 + 12345) % 2147483648; a = (k % 3600) / 3600 * 2 * math.pi
        k = (k * 1103515245 + 12345) % 2147483648; rr = math.sqrt((k % 1000) / 1000) * (r - 3)
        if rr > r * hub + 3: o += circ(cx + rr * math.cos(a), cy + rr * math.sin(a), .7, "x-grn")
    o += circ(cx, cy, r * hub, "x-dk") + circ(cx, cy, r * hub * .45, "x-ste")
    return o

def disc_end(cx, cy, r, cls="x-ste", bore=0):
    o = circ(cx, cy, r, cls)
    if bore: o += circ(cx, cy, bore, "x-bore")
    return o

def block(x, y, w, h, d=0, cls="x-fr"):
    """a block seen from the front with an oblique top (d = depth of the top face). The front face is the one to read."""
    o = ""
    if d:
        o += poly([(x, y), (x + d * .8, y - d * .5), (x + w + d * .8, y - d * .5), (x + w, y)], "x-top")
        o += poly([(x + w, y), (x + w + d * .8, y - d * .5), (x + w + d * .8, y + h - d * .5), (x + w, y + h)], "x-side")
    return o + rect(x, y, w, h, cls)

def tool_turn(x, y, ang=0, s=1.0, insert="x-tl"):
    """a turning tool: shank to the right/below, the insert tip at (x, y). ang rotates the whole tool (degrees)."""
    a = math.radians(ang)
    def T(px, py): return (x + (px * math.cos(a) - py * math.sin(a)) * s, y + (px * math.sin(a) + py * math.cos(a)) * s)
    shank = [T(10, 4), T(70, 4), T(70, 26), T(4, 26)]
    tip = [T(0, 0), T(18, 0), T(18, 14), T(6, 14)]
    return poly(shank, "x-dk") + poly(tip, insert)

def endmill(cx, ytip, d, flute=40, shank=40, holder=True):
    """an end mill, axis up-down, tip at ytip. Flutes are drawn as helix lines."""
    x = cx - d / 2
    o = rect(x, ytip - flute, d, flute, "x-tlv")
    n = max(3, int(flute / (d * .55)))
    for i in range(n + 1):
        yy = ytip - flute + i * flute / n
        o += pline([(x, yy), (x + d, yy - d * .55)], "x-fl") if yy - d * .55 > ytip - flute else ""
    o += rect(x, ytip - flute - shank, d, shank, "x-stv")
    if holder: o += poly([(cx - d * .9, ytip - flute - shank + 14), (cx + d * .9, ytip - flute - shank + 14), (cx + d * 1.4, ytip - flute - shank - 26), (cx - d * 1.4, ytip - flute - shank - 26)], "x-dkv")
    return o

def drill(cx, ytip, d, L=70):
    x = cx - d / 2
    o = poly([(cx, ytip), (x + d, ytip - d * .3), (x + d, ytip - L), (x, ytip - L), (x, ytip - d * .3)], "x-tlv")
    for i in range(1, int(L / (d * .8))):
        yy = ytip - d * .3 - i * d * .8
        if yy - d * .5 > ytip - L: o += pline([(x, yy), (x + d, yy - d * .5)], "x-fl")
    return o

def chuck(xface, cy, r, w=34, jaws=True, jaw_r=None, jaw_h=14):
    """a 3-jaw chuck seen from the side, face at xface, body to the left. jaw_r: radius where the jaws touch the work"""
    o = rect(xface - w, cy - r, w, 2 * r, "x-dk", 3)
    if jaws and jaw_r is not None:
        for sgn in (-1, 1):
            y0 = cy + sgn * jaw_r
            o += rect(xface, min(y0, y0 + sgn * jaw_h), 16, jaw_h, "x-st", 1.5)
    return o

def spark(x, y, ang=200, n=7, L=22):
    o, k = "", 3
    for i in range(n):
        k = (k * 1103515245 + 12345) % 2147483648
        a = math.radians(ang + (k % 60) - 30); l = L * (.5 + (k % 100) / 200)
        o += line(x, y, x + l * math.cos(a), y + l * math.sin(a), "x-spk")
    return o

def coolant(x1, y1, x2, y2): return pline([(x1, y1), (x2, y2)], "x-cool")

def note(x, y, t, cls="sm", anchor="start"): return txt(x, y, t, cls, anchor)
def view(x, y, t, anchor="start"):
    """the small view label in a corner: 上から見た図 / 横から見た図 / 断面"""
    return txt(x, y, t, "x-view", anchor)

def figure(w, h, label, body, cap, motion=False):
    m = "" if motion else ' data-motion="off"'
    return (f'<figure class="lab x-ill"><div class="x-sc"><svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}"{m}>{body}</svg></div>'
            f'<figcaption class="legend2">{cap}</figcaption></figure>')

# styles: tools/atlas.css (".lab .x-…"), gradients: DEFS above (figdefs.py puts them into every page)

if __name__ == "__main__":
    # preview: python3 tools/gx2d.py [filter] -> /_preview_fig.html (all figures of figs_*.py, not committed)
    #          python3 tools/gx2d.py gl:[filter] -> the glossary figures (gterms_*.py, filter on the term id)
    import sys, glob, importlib, os
    here = os.path.dirname(os.path.abspath(__file__)); site = os.path.dirname(here)
    sys.path.insert(0, here)
    import gxstyle
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    css = os.path.basename(glob.glob(site + "/assets/site.*.css")[0])
    atl = open(here + "/atlas.css", encoding="utf-8").read()
    x = atl[atl.index("/* ---------- explanatory figures"):]
    out = [f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><link rel="stylesheet" href="/assets/{css}"><style>{gxstyle.CSS}{x} body{{background:var(--bg)}} .w{{max-width:780px;margin:20px auto}}</style></head>'
           f'<body><svg width="0" height="0" style="position:absolute"><defs>{DEFS}</defs></svg><main><div class="gx w">']
    n = 0
    gl = only.startswith("gl:")
    if gl:
        only = only[3:]
        for f in sorted(glob.glob(here + "/gterms_*.py")):
            M = importlib.import_module(os.path.basename(f)[:-3])
            for k, fn in M.FIG.items():
                if only and only not in k: continue
                out.append(f"<h3>{n}: {k}</h3>" + fn()); n += 1
    for f in ([] if gl else sorted(glob.glob(here + "/figs_*.py"))):
        M = importlib.import_module(os.path.basename(f)[:-3])
        for (slug, sec), fn in list(getattr(M, "PAGE_FIGS", {}).items()) + list(M.FIGS.items()):
            if only and only not in slug + "#" + sec: continue
            out.append(f"<h3>{n}: {slug} #{sec}</h3>" + fn()); n += 1
    out.append("</div></main></body></html>")
    open(site + "/_preview_fig.html", "w", encoding="utf-8").write("".join(out))
    print(n, "figures -> /_preview_fig.html")
