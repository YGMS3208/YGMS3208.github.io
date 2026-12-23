# -*- coding: utf-8 -*-
"""Term-figure kit (2026-12-05): helpers for the figures of the glossary (/machine-tools/glossary/<id>/), on top of gx2d.py.
Same rules as the guide figures: one view per figure and the view named on it, steel shaded, tools gold, machine bodies pale,
blue = the thing the term names (or motion / good), vermilion = trouble. Figures are 520 wide unless they need more.

  T(w, h, label, body, cap)   the figure (gx2d.figure)
  vmc(hi) / lathe(hi)         a vertical machining centre (side view) / a lathe (front view) with one part highlighted
  axes / curve / normal       small charts (time, distributions)
  bearing(kind)               half section of a rolling bearing
"""
import math
from gx2d import *

W = 520

def T(w, h, label, body, cap):
    return figure(w, h, label, body, cap)

import gx2d as _g

def tw(t, cls=""):
    """rough width of a label in px (full-width 12px, half-width .6em; sm is 11px)"""
    fs = 11 if "sm" in cls else 12.6 if ("acc" in cls or "b" in cls.split() or "ngt" in cls) else 12
    return sum(fs if ord(ch) > 0x2000 else fs * .6 for ch in t)

def callout(px, py, tx, ty, text, anchor="start", cls=""):
    """a leader from a point on the drawing to a label. The text stays where it is placed (as gx2d.callout);
    the leader stops at the edge of the text nearest to the point, so it never runs through the words."""
    w = tw(text, cls)
    a = tx + 4 if anchor == "start" else tx - 4 - w if anchor == "end" else tx - w / 2
    b = a + w
    if px < a - 2: ex, ey = a - 3, ty
    elif px > b + 2: ex, ey = b + 3, ty
    else: ex, ey = px, (ty - 12 if py < ty else ty + 6)
    return circ(px, py, 2.2, "x-ld") + pline([(px, py), (ex, ey)], "x-ldr") + txt(a, ty + 4, text, cls, "start")

def hi_rect(x, y, w, h, r=3): return rect(x - 3, y - 3, w + 6, h + 6, "x-hi", r + 2)
def tag(px, py, tx, ty, t, anchor="start"): return callout(px, py, tx, ty, t, anchor, "acc")

# ---------------------------------------------------------------- a vertical machining centre, side view
def vmc(hi="", note=""):
    """hi: bed, column, head, spindle, table, saddle, screw, guide, motor, atc, nc, coolant, tool, work"""
    o = view(20, 22, "立形マシニングセンタを横から見た図")
    P = {"bed": (40, 246, 330, 36), "saddle": (90, 222, 220, 24), "table": (70, 206, 260, 16), "column": (300, 46, 70, 200),
         "head": (170, 74, 130, 64), "nc": (430, 120, 70, 120), "atc": (380, 60, 34, 120)}
    o += shadow(250, 290, 230, 8)
    o += rect(*P["bed"], "x-pt", 3) + rect(*P["column"], "x-pt", 3)
    o += rect(*P["saddle"], "x-pt", 2) + rect(*P["table"], "x-dkv", 2)
    for k in range(6): o += rect(84 + k * 40, 207, 18, 4, "x-bore")
    o += block(150, 172, 110, 34, 0)
    o += rect(*P["head"], "x-pt", 4)
    o += rect(212, 138, 46, 18, "x-stv") + poly([(219, 156), (251, 156), (243, 170), (227, 170)], "x-dkv")
    o += endmill(235, 186, 12, 16, 0, False)
    o += rect(316, 18, 38, 28, "x-dk", 3)  # servo motor on the column
    o += line(310, 50, 310, 236, "x-hid") + line(296, 50, 296, 236, "x-ol")
    o += rect(*P["atc"], "x-pt", 3)
    for k in range(5): o += circ(397, 74 + k * 24, 8, "x-dk")
    o += rect(*P["nc"], "x-pt", 4) + rect(440, 132, 50, 36, "x-dk", 2)
    for k in range(3): o += circ(450 + k * 15, 186, 4, "x-ste")
    o += pline([(214, 150), (200, 164), (224, 182)], "x-cool")
    L = {"bed": ("ベッド", (100, 270), (40, 312)), "column": ("コラム", (335, 150), (510, 60)), "head": ("主軸頭", (200, 96), (60, 70)),
         "spindle": ("主軸", (235, 147), (60, 110)), "table": ("テーブル", (100, 214), (40, 160)), "saddle": ("サドル", (120, 234), (40, 190)),
         "screw": ("ボールねじ（コラムの中）", (310, 120), (510, 40)), "guide": ("案内面", (296, 160), (510, 60)), "motor": ("サーボモータ", (335, 32), (510, 40)),
         "atc": ("ATC（工具マガジン）", (397, 98), (510, 40)), "nc": ("NC装置", (465, 150), (510, 100)), "coolant": ("クーラント", (205, 166), (60, 120)),
         "tool": ("工具", (235, 180), (60, 120)), "work": ("工作物", (190, 189), (40, 140))}
    if hi in P: o += hi_rect(*P[hi])
    elif hi == "spindle": o += hi_rect(212, 138, 46, 18)
    elif hi == "screw": o += line(310, 50, 310, 236, "x-mfe")
    elif hi == "guide": o += line(296, 50, 296, 236, "x-mfe")
    elif hi == "motor": o += hi_rect(316, 18, 38, 28)
    elif hi == "tool": o += hi_rect(229, 156, 12, 30)
    elif hi == "work": o += hi_rect(150, 172, 110, 34)
    if hi:
        t, p, q = L[hi]
        o += tag(*p, *q, t, "end" if q[0] > 420 else "start")
    if note: o += txt(500, 310, note, "sm", "end")
    return o

# ---------------------------------------------------------------- a lathe, front view
def lathe(hi="", note=""):
    """hi: bed, headstock, chuck, spindle, turret, carriage, tailstock, work, centre"""
    o = view(20, 22, "旋盤を正面から見た図")
    cy = 130
    o += shadow(260, 292, 240, 8)
    o += rect(40, 210, 440, 30, "x-pt", 3) + rect(60, 240, 50, 44, "x-pt", 2) + rect(410, 240, 50, 44, "x-pt", 2)
    o += rect(40, 60, 100, 150, "x-pt", 4)  # headstock
    o += rect(140, cy - 46, 30, 92, "x-dk", 3) + rect(170, cy - 30, 14, 14, "x-st") + rect(170, cy + 16, 14, 14, "x-st")
    o += shaft(170, cy, [(230, 36)])
    o += rect(400, 104, 70, 56, "x-pt", 4) + rect(380, cy - 8, 20, 16, "x-stv") + poly([(380, cy - 8), (366, cy), (380, cy + 8)], "x-st")
    o += rect(230, 176, 120, 34, "x-pt", 3)  # carriage
    o += poly([(250, 176), (330, 176), (316, 150), (264, 150)], "x-dk")
    o += tool_turn(292, cy + 18, -90, .7)
    L = {"bed": ("ベッド", (120, 225), (60, 300)), "headstock": ("主軸台", (90, 90), (40, 50)), "chuck": ("チャック", (155, 90), (120, 50)),
         "spindle": ("主軸", (120, 130), (40, 50)), "turret": ("刃物台", (290, 160), (330, 60)), "carriage": ("往復台", (300, 195), (380, 290)),
         "tailstock": ("心押台", (435, 120), (500, 60)), "work": ("工作物", (260, cy), (250, 60)), "centre": ("センタ", (372, cy), (380, 60))}
    R = {"bed": (40, 210, 440, 30), "headstock": (40, 60, 100, 150), "chuck": (140, cy - 46, 44, 92), "turret": (250, 150, 80, 26),
         "carriage": (230, 176, 120, 34), "tailstock": (380, 104, 90, 56), "work": (170, cy - 18, 230, 36), "centre": (364, cy - 9, 36, 18)}
    if hi == "spindle": o += line(60, cy, 170, cy, "x-mfe") + line(60, cy - 14, 140, cy - 14, "x-hid") + line(60, cy + 14, 140, cy + 14, "x-hid")
    elif hi in R: o += hi_rect(*R[hi])
    if hi:
        t, p, q = L[hi]
        o += tag(*p, *q, t, "end" if q[0] > 420 else "start")
    o += cl(30, cy, 490, cy)
    if note: o += txt(500, 312, note, "sm", "end")
    return o

# ---------------------------------------------------------------- charts
def axes(x0, y0, w, h, xl="", yl="", ticks=False):
    o = line(x0, y0, x0 + w, y0, "x-dim") + line(x0, y0, x0, y0 - h, "x-dim")
    o += head(x0 + w, y0, 0, "x-dh", 7, 3) + head(x0, y0 - h, -90, "x-dh", 7, 3)
    if xl: o += txt(x0 + w, y0 + 18, xl, "sm", "end")
    if yl: o += txt(x0 + 6, y0 - h - 4, yl, "sm")
    return o

def curve(f, x0, x1, X, Y, n=60, cls="x-ar"):
    """plot y=f(x) for x in [x0,x1]; X, Y map data to screen"""
    return pline([(X(x0 + (x1 - x0) * i / n), Y(f(x0 + (x1 - x0) * i / n))) for i in range(n + 1)], cls)

def normal(cx, s, base, hgt, cls="x-okf", n=60, span=3.6):
    pts = [(cx + s * (-span + 2 * span * i / n), base - hgt * math.exp(-0.5 * (-span + 2 * span * i / n) ** 2)) for i in range(n + 1)]
    return poly(pts + [(cx + s * span, base), (cx - s * span, base)], cls)

def bars(x0, y0, rows, scale, h=26, gap=12):
    """rows: [(label, [(value, cls, text)])] -> horizontal stacked bars, label at the left"""
    o = ""
    for i, (lab, segs) in enumerate(rows):
        y = y0 + i * (h + gap); x = x0
        o += txt(x0 - 10, y + h / 2 + 4, lab, "b", "end")
        for v, cls, t in segs:
            o += rect(x, y, v * scale, h, cls, 3)
            if t: o += txt(x + v * scale / 2, y + h / 2 + 4, t, "sm on" if cls in ("x-top", "x-fr", "x-st", "x-side") else "sm", "middle")
            x += v * scale
    return o

# ---------------------------------------------------------------- bearings (half section above the axis)
def bearing(cx, cy, kind="ball", B=70, ro=80, ri=40):
    """a rolling bearing cut through its axis (axis left-right at cy); upper half drawn, lower half mirrored"""
    o = ""
    for s in (-1, 1):
        y_o, y_i = cy - s * ro, cy - s * ri
        mid = (ro + ri) / 2; t = (ro - ri) * .28
        o += rect(cx - B / 2, min(y_o, y_o + s * t), B, t, "x-cut", 2)
        o += rect(cx - B / 2, min(y_i, y_i - s * t), B, t, "x-cut", 2)
        ym = cy - s * mid; d = (ro - ri) - 2 * t
        if kind == "ball":
            o += circ(cx, ym, d / 2 + 2, "x-ste")
        elif kind == "angular":
            o += circ(cx, ym, d / 2 + 2, "x-ste")
            o += line(cx - 12 * s * 0 - 14, ym + s * 14, cx + 14, ym - s * 14, "x-ar")
        elif kind == "roller":
            o += rect(cx - d * .7, ym - d / 2, d * 1.4, d, "x-st", 2)
        elif kind == "needle":
            o += rect(cx - B * .4, ym - d * .22, B * .8, d * .44, "x-st", 2)
        elif kind == "taper":
            o += poly([(cx - d * .7, ym - s * d * .5), (cx + d * .7, ym - s * d * .3), (cx + d * .7, ym + s * d * .3), (cx - d * .7, ym + s * d * .5)], "x-st")
        elif kind == "spherical":
            for dx in (-1, 1): o += ell(cx + dx * d * .55, ym, d * .5, d * .42, "x-ste")
    return o

# ---------------------------------------------------------------- involute gears
def inv(a): return math.tan(a) - a

def gear(cx, cy, m, z, alpha=20, phase=0, x=0, steps=8):
    """outline points of an involute spur gear (module m in px, z teeth, profile shift x), tooth 0 centred at angle phase (rad)"""
    al = math.radians(alpha)
    r = m * z / 2; rb = r * math.cos(al); ra = r + m * (1 + x); rf = r - m * (1.25 - x)
    psi = math.pi / (2 * z) + 2 * x * math.tan(al) / z
    def th(rho):
        rho = max(rho, rb)
        return psi + inv(al) - inv(math.acos(min(1, rb / rho)))
    pts = []
    for k in range(z):
        c = phase + 2 * math.pi * k / z
        rs = [rf] + [max(rf, rb) + (ra - max(rf, rb)) * i / steps for i in range(steps + 1)]
        P = lambda rho, a: (cx + rho * math.cos(a), cy + rho * math.sin(a))
        pts += [P(rho, c - th(rho)) for rho in rs]
        pts += [P(ra, c - th(ra) + (2 * th(ra)) * i / 3) for i in range(1, 3)]
        pts += [P(rho, c + th(rho)) for rho in reversed(rs)]
    return pts

def rack(x0, x1, y, m, phase=0, alpha=20, up=True):
    """a basic rack profile (pitch line at y, teeth pointing up if up) from x0 to x1"""
    p = math.pi * m; t = math.tan(math.radians(alpha)); s = -1 if up else 1
    pts = []
    x = x0 - p + (phase % p)
    while x < x1 + p:
        # tooth centred at x + p/2: tip half width at addendum
        c = x + p / 2
        pts += [(c - p / 4 - 1.25 * m * t, y - s * 1.25 * m), (c - p / 4 + m * t, y + s * m),
                (c + p / 4 - m * t, y + s * m), (c + p / 4 + 1.25 * m * t, y - s * 1.25 * m)]
        x += p
    return [(min(max(px, x0), x1), py) for px, py in pts]
