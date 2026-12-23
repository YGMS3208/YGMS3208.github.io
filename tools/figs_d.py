# -*- coding: utf-8 -*-
"""Explanatory figures, part D (2026-12-05): the drawing-reading course (図面の読み方, handbook_r.py).
One practice part runs through all six lessons, so the reader learns one drawing well instead of six half-drawings:
a flanged shaft (フランジ付きの軸), S45C, flange φ80×15 with 4 counterbored holes on PCD 60, a step φ35×45,
a journal φ25h7×60 (induction hardened and ground, Ra 0.8) and an M8 tapped hole at the right end.
Drawing figures use the theme-aware line classes (atlas.css: x-dl outline, x-dn thin, x-dhd hidden, x-dv phantom,
x-dsp thick chain = special treatment, x-dsec section). One view per figure; each view is named on it."""
import math
from gx2d import *

FIGS = {}
def add(slug, sec):
    def deco(f): FIGS[(slug, sec)] = f; return f
    return deco

# ---------------------------------------------------------------- the practice part (mm)
FL_D, FL_T, ST_D, ST_L, JN_D, JN_L = 80, 15, 35, 45, 25, 60
TOTAL = FL_T + ST_L + JN_L                       # 120
PCD, HOLE, CB_D, CB_H = 60, 9, 14, 9
TAP_DR, TAP_D, TAP_L, DR_L = 6.8, 8, 15, 18

def outline_pts(x0, cy, s, ch=1.0):
    """the outline of the part (front view), chamfer C1 at the right end"""
    xa, xb, xc = x0 + FL_T * s, x0 + (FL_T + ST_L) * s, x0 + TOTAL * s
    rf, rs, rj, c = FL_D / 2 * s, ST_D / 2 * s, JN_D / 2 * s, ch * s
    up = [(x0, cy - rf), (xa, cy - rf), (xa, cy - rs), (xb, cy - rs), (xb, cy - rj), (xc - c, cy - rj), (xc, cy - rj + c)]
    return up + [(x, 2 * cy - y) for x, y in reversed(up)]

def front_view(x0, cy, s, holes=True, tap=True, steps=True):
    """the front view in drawing lines: outline, step lines, hidden bolt holes and tapped hole, centre lines"""
    o = poly(outline_pts(x0, cy, s), "x-dlf")
    xa, xb, xc = x0 + FL_T * s, x0 + (FL_T + ST_L) * s, x0 + TOTAL * s
    if steps:
        o += line(xb, cy - JN_D / 2 * s, xb, cy + JN_D / 2 * s, "x-dl")
        o += line(xc - s, cy - JN_D / 2 * s + s, xc - s, cy + JN_D / 2 * s - s, "x-dl")
    if holes:
        for sg in (-1, 1):
            hy = cy + sg * PCD / 2 * s
            for r in (HOLE / 2, -HOLE / 2): o += line(x0 + CB_H * s, hy + r * s, xa, hy + r * s, "x-dhd")
            for r in (CB_D / 2, -CB_D / 2): o += line(x0, hy + r * s, x0 + CB_H * s, hy + r * s, "x-dhd")
            o += line(x0 + CB_H * s, hy - CB_D / 2 * s, x0 + CB_H * s, hy + CB_D / 2 * s, "x-dhd")
            o += line(x0 - 6, hy, xa + 6, hy, "x-cl")
    if tap:
        r, R, xd, xt = TAP_DR / 2 * s, TAP_D / 2 * s, xc - DR_L * s, xc - TAP_L * s
        tip = xd - r / math.tan(math.radians(59))
        o += pline([(xc, cy - r), (xd, cy - r), (tip, cy), (xd, cy + r), (xc, cy + r)], "x-dhd")
        o += line(xt, cy - r, xt, cy + r, "x-dhd")
        for sg in (-1, 1): o += line(xc, cy + sg * R, xt, cy + sg * R, "x-dhd")
    o += line(x0 - 12, cy, xc + 14, cy, "x-cl")
    return o

def dimh(x1, x2, y, label, ext_from=None, off=-6):
    """a horizontal dimension with extension lines from the given y (or none)"""
    o = ""
    if ext_from:
        for x, yf in ((x1, ext_from[0]), (x2, ext_from[1])): o += line(x, yf + (3 if y > yf else -3), x, y + (4 if y > yf else -4), "x-dn")
    return o + dim(x1, y, x2, y, label, (0, off))

def dimv(x, y1, y2, label, lx=None, anchor="end"):
    o = dim(x, y1, x, y2)
    return o + txt(lx if lx is not None else x - 6, (y1 + y2) / 2 + 4, label, "", anchor)

def surf_sym(x, y, closed=False, text="", h=20, ring=False):
    """the surface texture symbol with its vertex on the surface at (x, y)"""
    r = pline([(x - h * .58, y - h), (x, y), (x + h * 1.16, y - 2 * h)], "x-dl")
    if closed: r += line(x - h * .58, y - h, x + h * .58, y - h, "x-dl")
    if ring: r += circ(x, y - h * .62, h * .34, "x-dl")
    if text: r += line(x + h * 1.16, y - 2 * h, x + h * 1.16 + 5 * h / 1.4 + 20, y - 2 * h, "x-dl") + txt(x + h * 1.16 + 4, y - 2 * h + 14, text, "b")
    return r

def mark(x, y, n, cls="x-mkn"):
    return circ(x, y, 9, cls) + txt(x, y + 4, str(n), "x-mkt", "middle")

def practice_drawing(markers=False):
    """the practice part as it appears on its drawing (front view with dimensions); markers: the 8 points to ask about"""
    s, x0, cy = 2.4, 190, 196
    o = rect(8, 8, 704, 384, "x-dbg", 6) + view(22, 30, "図面（正面図・尺度は縮小）")
    o += front_view(x0, cy, s)
    xa, xb, xc = x0 + FL_T * s, x0 + (FL_T + ST_L) * s, x0 + TOTAL * s
    yf0, yf1 = cy - FL_D / 2 * s, cy + FL_D / 2 * s
    # lengths: 15 and 60 in a row, 120 overall (45 is not written twice)
    o += dimh(x0, xa, cy + 128, "15", (yf1, yf1)) + dimh(xb, xc, cy + 128, "60", (cy + JN_D / 2 * s, cy + JN_D / 2 * s))
    o += dimh(x0, xc, cy + 158, "120", (yf1, cy + JN_D / 2 * s))
    # diameters
    o += line(x0 - 4, yf0, x0 - 44, yf0, "x-dn") + line(x0 - 4, yf1, x0 - 44, yf1, "x-dn") + dimv(x0 - 38, yf0, yf1, "φ80", x0 - 44)
    o += dimv((xa + xb) / 2 + 10, cy - ST_D / 2 * s, cy + ST_D / 2 * s, "φ35", (xa + xb) / 2 + 16, "start")
    o += dimv(xb + 28, cy - JN_D / 2 * s, cy + JN_D / 2 * s, "φ25h7", xb + 33, "start")
    # chamfer, fillet, holes, tap
    o += callout(xc - 1.2, cy - JN_D / 2 * s + 1.2, xc + 34, cy - 66, "C1")
    o += callout(xb + 2, cy - JN_D / 2 * s - 1, xb + 30, cy - 84, "R1")
    o += callout(x0 + 10, cy - PCD / 2 * s - 4, x0 + 16, 46, "4-φ9キリ φ14ザグリ深さ9（PCD60）")
    o += callout(xc - 8, cy + 3, xc + 40, cy + 70, "M8×1.25 深さ15")
    # surface, heat treatment, title note
    o += surf_sym(xb + 96, cy - JN_D / 2 * s, True, "Ra 0.8", 14)
    o += line(xb + 5 * s, cy + JN_D / 2 * s + 10, xc - 5 * s, cy + JN_D / 2 * s + 10, "x-dsp")
    o += txt((xb + xc) / 2, cy + JN_D / 2 * s + 30, "高周波焼入れ HRC50〜58", "sm", "middle")
    o += txt(500, 306, "材料 S45C　普通公差 JIS B 0405-m", "sm") + txt(500, 324, "指示のない角は C0.5", "sm")
    if markers:
        pts = [(x0, yf0 + 2, 1), ((xa + xb) / 2, cy - ST_D / 2 * s, 2), (xb + 120, cy - JN_D / 2 * s - 2, 3), (xc - 10, cy + JN_D / 2 * s + 10, 4),
               (xc + 22, cy - 12, 5), (x0 + 4, cy - PCD / 2 * s + 18, 6), (x0, cy + 40, 7), (488, 302, 8)]
        for x, y, n in pts: o += mark(x, y, n)
    return o

# ================================================================ lesson 1: views, lines, sections, title block
@add("drawing-basics", "d-proj")
def fig_proj():
    """third-angle projection of an L-bracket: the pictorial on the left, three views placed where they are seen from"""
    c, sn, k = math.cos(math.radians(30)), math.sin(math.radians(30)), 1.55
    ox, oy = 60, 230
    def P(x, y, z): return (ox + (x + y) * c * k, oy + (x - y) * sn * k - z * k)
    def F(pts, cls): return poly([P(*p) for p in pts], cls)
    o = view(20, 26, "立体（左）と、第三角法の3つの図（右）")
    o += F([(0, 0, 15), (60, 0, 15), (60, 25, 15), (0, 25, 15)], "x-top")          # base top
    o += F([(0, 0, 0), (60, 0, 0), (60, 0, 15), (0, 0, 15)], "x-fr")               # base front
    o += F([(0, 25, 15), (60, 25, 15), (60, 25, 40), (0, 25, 40)], "x-fr")         # upright front
    o += poly([P(30 + 6 * math.cos(t / 24 * 2 * math.pi), 25, 27.5 + 6 * math.sin(t / 24 * 2 * math.pi)) for t in range(24)], "x-bore")
    o += F([(60, 0, 0), (60, 40, 0), (60, 40, 40), (60, 25, 40), (60, 25, 15), (60, 0, 15)], "x-side")
    o += F([(0, 25, 40), (60, 25, 40), (60, 40, 40), (0, 40, 40)], "x-top")
    # where you look from
    fx, fy = P(20, 0, 7); o += arrow(fx - 46, fy + 34, fx - 6, fy + 4) + txt(fx - 50, fy + 50, "前から", "acc", "middle")
    tx_, ty_ = P(30, 32, 40); o += arrow(tx_, ty_ - 54, tx_, ty_ - 8) + txt(tx_, ty_ - 60, "上から", "acc", "middle")
    rx, ry = P(60, 20, 20); o += arrow(rx + 50, ry + 22, rx + 8, ry + 4) + txt(rx + 58, ry + 40, "右から", "acc", "middle")
    # three views, 2 px/mm
    s, FX, FB, TB, RX = 2.0, 380, 330, 222, 530
    o += rect(FX, FB - 80, 120, 80, "x-dlf") + line(FX, FB - 30, FX + 120, FB - 30, "x-dl") + circ(FX + 60, FB - 55, 12, "x-dl")
    o += line(FX + 60, FB - 72, FX + 60, FB - 38, "x-cl") + line(FX + 43, FB - 55, FX + 77, FB - 55, "x-cl")
    o += rect(FX, TB - 80, 120, 80, "x-dlf") + line(FX, TB - 50, FX + 120, TB - 50, "x-dl")
    o += line(FX + 48, TB - 50, FX + 48, TB - 80, "x-dhd") + line(FX + 72, TB - 50, FX + 72, TB - 80, "x-dhd") + line(FX + 60, TB - 84, FX + 60, TB - 46, "x-cl")
    o += poly([(RX, FB), (RX + 80, FB), (RX + 80, FB - 80), (RX + 50, FB - 80), (RX + 50, FB - 30), (RX, FB - 30)], "x-dlf")
    o += line(RX + 50, FB - 43, RX + 80, FB - 43, "x-dhd") + line(RX + 50, FB - 67, RX + 80, FB - 67, "x-dhd") + line(RX + 46, FB - 55, RX + 84, FB - 55, "x-cl")
    # projection lines (where the views line up)
    for x in (FX, FX + 120): o += line(x, TB + 4, x, FB - 84, "x-pln")
    for y in (FB - 80, FB - 30): o += line(FX + 124, y, RX - 4, y, "x-pln")
    o += txt(FX + 60, FB + 22, "正面図（前から見た形）", "b", "middle")
    o += txt(FX + 60, TB - 90, "平面図（上から見た形）", "b", "middle")
    o += txt(RX + 40, FB + 22, "右側面図", "b", "middle") + txt(RX + 40, FB + 38, "（右から見た形）", "sm", "middle")
    o += txt(FX + 150, TB - 40, "見た側に置く", "acc") + txt(FX + 150, TB - 22, "（上から→上、右から→右）", "sm")
    return figure(720, 380, "第三角法の図の並べ方", o,
                  "第三角法では、上から見た形は正面図の上に、右から見た形は正面図の右に置く。「見た側に置く」と覚える。穴は見えない向きでは破線（かくれ線）になる。")

@add("drawing-basics", "d-lines")
def fig_lines():
    s, x0, cy = 2.6, 70, 176
    o = view(20, 26, "正面図（練習部品）") + front_view(x0, cy, s)
    xb, xc = x0 + (FL_T + ST_L) * s, x0 + TOTAL * s
    # the mating bearing as a phantom line, the overall length
    o += rect(xb + 70, cy - 58, 54, 116, "x-dv", 2)
    yl = cy + FL_D / 2 * s
    o += dimh(x0, xc, yl + 34, "120", (yl, cy + JN_D / 2 * s))
    # labels
    L = 470
    rows = [("x-dl", "外形線（太い実線）", "見える形のふち"), ("x-dhd", "かくれ線（破線）", "見えない穴・溝"), ("x-cl", "中心線（一点鎖線）", "穴と軸の中心"),
            ("x-dn", "寸法線・寸法補助線（細い実線）", "大きさを書く線"), ("x-dv", "想像線（二点鎖線）", "相手部品・動いた先"), ("x-dsp", "特殊指定線（太い一点鎖線）", "焼入れなどの範囲")]
    for i, (cls, a, b) in enumerate(rows):
        y = 60 + i * 46
        o += line(L, y, L + 54, y, cls) + txt(L + 66, y - 2, a, "b") + txt(L + 66, y + 14, b, "sm")
    o += callout(x0 + 20, cy - PCD / 2 * s - HOLE / 2 * s, x0 + 60, 30, "穴（見えない）", "start", "sm")
    o += callout(xb + 120, cy - 58, xb + 100, 40, "軸受（相手部品）", "start", "sm")
    return figure(720, 340, "図面の線の種類", o,
                  "線は太さと形で意味が分かれる。太い実線が見える形、破線が見えない穴、一点鎖線が中心。寸法の線はすべて細い実線。")

@add("drawing-basics", "d-section")
def fig_section():
    s, cy = 2.6, 180
    o = view(20, 26, "左側面図（左）と 断面 A-A（右）")
    # end view of the flange, seen from the left, with the cutting plane
    cx = 130
    o += circ(cx, cy, FL_D / 2 * s, "x-dlf") + circ(cx, cy, PCD / 2 * s, "x-cl")
    for a in (0, 90, 180, 270):
        hx, hy = cx + PCD / 2 * s * math.cos(math.radians(a)), cy + PCD / 2 * s * math.sin(math.radians(a))
        o += circ(hx, hy, CB_D / 2 * s, "x-dl") + circ(hx, hy, HOLE / 2 * s, "x-dl")
    o += line(cx - 118, cy, cx + 118, cy, "x-cl")
    o += line(cx, cy - 120, cx, cy + 120, "x-cl")
    for sg in (-1, 1):
        y = cy + sg * 120
        o += line(cx, y - sg * 2, cx, y + sg * 10, "x-dl") + arrow(cx, y + sg * 10, cx + 24, y + sg * 10, "x-ar", "x-ah") + txt(cx + 32, y + sg * 10 + 4, "A", "b")
    # section A-A: hatched upper and lower halves (mm -> px)
    x0 = 300
    def X(u): return x0 + u * s
    def half(sg):
        def Y(r): return cy - sg * r * s
        tip = (TOTAL - DR_L) - (TAP_DR / 2) / math.tan(math.radians(59))
        inner = [(0, 0), (0, PCD / 2 - CB_D / 2), (CB_H, PCD / 2 - CB_D / 2), (CB_H, PCD / 2 - HOLE / 2), (FL_T, PCD / 2 - HOLE / 2), (FL_T, ST_D / 2),
                 (FL_T + ST_L, ST_D / 2), (FL_T + ST_L, JN_D / 2), (TOTAL - 1, JN_D / 2), (TOTAL, JN_D / 2 - 1), (TOTAL, TAP_DR / 2), (TOTAL - DR_L, TAP_DR / 2), (tip, 0)]
        outer = [(0, PCD / 2 + CB_D / 2), (0, FL_D / 2), (FL_T, FL_D / 2), (FL_T, PCD / 2 + HOLE / 2), (CB_H, PCD / 2 + HOLE / 2), (CB_H, PCD / 2 + CB_D / 2)]
        r = poly([(X(u), Y(v)) for u, v in inner], "x-dsec") + poly([(X(u), Y(v)) for u, v in outer], "x-dsec")
        r += line(X(TOTAL - TAP_L), Y(TAP_D / 2), X(TOTAL), Y(TAP_D / 2), "x-dn")
        return r
    o += half(1) + half(-1) + line(x0 - 10, cy, X(TOTAL) + 12, cy, "x-cl")
    o += txt(X(TOTAL / 2), cy + FL_D / 2 * s + 26, "断面 A-A", "b", "middle")
    o += callout(X(4), cy - (PCD / 2) * s, X(30), 52, "ザグリ穴の形が見える", "start", "sm")
    o += callout(X(TOTAL - 8), cy - TAP_DR / 2 * s, X(TOTAL) - 10, 92, "めねじ（下穴と深さ）", "middle", "sm")
    return figure(720, 360, "断面図の読み方", o,
                  "左の図の切断線 A-A で切って、矢印の向きに見たのが右の断面。切り口にはハッチング（斜線）を入れる。穴の段や深さが、破線ではなく実線で読める。")

@add("drawing-basics", "d-title")
def fig_title():
    o = view(20, 26, "図面の右下（表題欄）")
    o += pline([(40, 60), (680, 60), (680, 330)], "x-dl") + txt(60, 90, "（図はここより上と左）", "sm")
    X0, Y0, W, H = 250, 160, 430, 170
    o += rect(X0, Y0, W, H, "x-dbg") + rect(X0, Y0, W, H, "x-dl")
    rows = [Y0, Y0 + 44, Y0 + 88, Y0 + 128, Y0 + H]
    for y in rows[1:-1]: o += line(X0, y, X0 + W, y, "x-dn")
    cells = [  # (x1, x2, row, label, value)
        (X0, X0 + 250, 0, "品名", "フランジ軸"), (X0 + 250, X0 + W, 0, "図番", "D-1024-03 ③"),
        (X0, X0 + 150, 1, "材料", "S45C"), (X0 + 150, X0 + 250, 1, "数量", "4"), (X0 + 250, X0 + 330, 1, "尺度", "1:1"), (X0 + 330, X0 + W, 1, "投影法", ""),
        (X0, X0 + 250, 2, "普通公差", "JIS B 0405-m"), (X0 + 250, X0 + W, 2, "単位", "mm"),
        (X0, X0 + 143, 3, "作成", ""), (X0 + 143, X0 + 286, 3, "検図", ""), (X0 + 286, X0 + W, 3, "承認", "")]
    for x1, x2, r, lab, val in cells:
        if x1 > X0: o += line(x1, rows[r], x1, rows[r + 1], "x-dn")
        o += txt(x1 + 6, rows[r] + 14, lab, "sm") + (txt(x1 + 10, rows[r] + 34, val, "b") if val else "")
    # the third-angle symbol in the 投影法 cell
    sx, sy = X0 + 342, Y0 + 72
    o += poly([(sx, sy - 9), (sx + 22, sy - 5), (sx + 22, sy + 5), (sx, sy + 9)], "x-dl") + circ(sx + 44, sy, 9, "x-dl") + circ(sx + 44, sy, 5, "x-dl")
    # revision table above
    o += rect(X0, Y0 - 62, W, 46, "x-dl") + line(X0 + 50, Y0 - 62, X0 + 50, Y0 - 16, "x-dn") + txt(X0 + 14, Y0 - 34, "③", "b") + txt(X0 + 60, Y0 - 34, "φ25 の公差を h7 に変更（改訂の記録）", "sm")
    # reading order
    for n, (x, y) in enumerate([(X0 + 410, Y0 + 26), (X0 + 230, Y0 + 26), (X0 + 130, Y0 + 70), (X0 + 312, Y0 + 70), (X0 + 418, Y0 + 70), (X0 + 230, Y0 + 114)], 1):
        o += mark(x, y, n, "x-mka")
    o += txt(40, 130, "読む順番", "b")
    for i, t in enumerate(["図番と版（③）", "品名・数量", "材料", "尺度", "投影法の記号", "普通公差・単位"]):
        o += mark(52, 156 + i * 28, i + 1, "x-mka") + txt(68, 160 + i * 28, t, "")
    return figure(720, 350, "表題欄の読み方", o,
                  "図面を開いたら、まず右下の表題欄を見る。図番と版（改訂の番号）を間違えると、正しく作っても不良品になる。普通公差は「公差を書いていない寸法」の許される幅を決める。")

@add("drawing-basics", "d-practice")
def fig_practice():
    return figure(720, 400, "この講座で読む図面（練習部品）", practice_drawing(),
                  "6回を通して、この1枚の図面を読む。第1回で形、第2回で寸法と公差、第3回で粗さ・材料・熱処理、第4回で工程、第5回で値段、第6回で問い合わせを読み取る。")

# ================================================================ lesson 2: dimensions and tolerances
@add("drawing-dimensions", "dd-sym")
def fig_dims():
    return figure(720, 400, "寸法の記号を図面で読む", practice_drawing(),
                  "φは直径、Rは半径、Cは45°の面取り、h7は軸の公差の記号、「4-φ9キリ」は直径9の通し穴が4つ。45は書いていない（120−15−60 で決まる）。同じ長さを2回書かないのが図面の決まり。")

@add("drawing-dimensions", "dd-holes")
def fig_holes():
    o = view(20, 26, "断面（4種類の穴）")
    k, y0, Hh = 4.0, 62, 92
    out = ""
    specs = []
    # 1. through hole φ9
    x = 22; cx = x + 75; r = 4.5 * k
    out += rect(x, y0, 75 - r, Hh, "x-dsec") + rect(cx + r, y0, 75 - r, Hh, "x-dsec")
    specs.append((cx, "φ9キリ", "通し穴（ドリル）"))
    # 2. counterbore φ14 depth 9 + φ9
    x = 197; cx = x + 75; R = 7 * k; dep = 9 * k * .55
    out += poly([(x, y0), (cx - R, y0), (cx - R, y0 + dep), (cx - r, y0 + dep), (cx - r, y0 + Hh), (x, y0 + Hh)], "x-dsec")
    out += poly([(cx + R, y0), (x + 150, y0), (x + 150, y0 + Hh), (cx + r, y0 + Hh), (cx + r, y0 + dep), (cx + R, y0 + dep)], "x-dsec")
    specs.append((cx, "φ9キリ φ14ザグリ深さ9", "ボルトの頭を沈める"))
    # 3. countersink 90° φ18
    x = 372; cx = x + 75; R2 = 9 * k * .8; dep2 = R2 - r
    out += poly([(x, y0), (cx - R2, y0), (cx - r, y0 + dep2), (cx - r, y0 + Hh), (x, y0 + Hh)], "x-dsec")
    out += poly([(cx + R2, y0), (x + 150, y0), (x + 150, y0 + Hh), (cx + r, y0 + Hh), (cx + r, y0 + dep2)], "x-dsec")
    specs.append((cx, "φ9キリ 90°皿ザグリ φ18", "皿ねじの頭を沈める"))
    # 4. tapped blind hole M8, drill φ6.8 depth 18
    x = 547; cx = x + 75; rd = 3.4 * k; R8 = 4 * k; dd = 18 * k * .9; dt = 15 * k * .9
    tip = dd + rd / math.tan(math.radians(59))
    out += poly([(x, y0), (cx - rd, y0), (cx - rd, y0 + dd), (cx, y0 + tip), (cx + rd, y0 + dd), (cx + rd, y0), (x + 150, y0), (x + 150, y0 + Hh), (x, y0 + Hh)], "x-dsec")
    out += line(cx - R8, y0, cx - R8, y0 + dt, "x-dn") + line(cx + R8, y0, cx + R8, y0 + dt, "x-dn")
    specs.append((cx, "M8×1.25 深さ15", "下穴φ6.8 深さ18（目安）"))
    o += out
    for cx, a, b in specs:
        o += line(cx, y0 - 10, cx, y0 + Hh + 8, "x-cl") + txt(cx, y0 + Hh + 30, a, "b", "middle") + txt(cx, y0 + Hh + 48, b, "sm", "middle")
    o += txt(22, 236, "新しい書き方（JIS B 0001）では ⌴ がザグリ、⌵ が皿ザグリ、↧ が深さの記号。図面の年で書き方が違う。", "sm")
    return figure(720, 252, "穴の指示の読み方", o,
                  "穴の指示は「直径・種類・深さ」の順に読む。キリは通し穴、ザグリはボルトの頭を沈める段、皿は皿ねじ用の円すい。めねじは、ねじの深さと下穴の深さが別にある。")

@add("drawing-dimensions", "dd-chain")
def fig_chain():
    o = view(20, 26, "正面図（段付きの部品）")
    def part(y, w=60, k=3.0, x0=110):
        # three steps of 20 mm each, heights 60/44/28 mm, scaled
        pts = [(x0, y), (x0 + 3 * w, y), (x0 + 3 * w, y - 28 * 1.1), (x0 + 2 * w, y - 28 * 1.1), (x0 + 2 * w, y - 44 * 1.1), (x0 + w, y - 44 * 1.1), (x0 + w, y - 60 * 1.1), (x0, y - 60 * 1.1)]
        return poly(pts, "x-dlf")
    x0, w = 110, 120
    # top: chain dimensions
    ya = 128
    o += part(ya, w)
    for i in range(3): o += dimh(x0 + i * w, x0 + (i + 1) * w, ya + 26, "20±0.1", (ya, ya))
    o += txt(x0 + 3 * w + 24, ya - 30, "直列に書く", "b") + txt(x0 + 3 * w + 24, ya - 12, "端から端は ±0.3 までずれうる", "ngt")
    # bottom: from one datum
    yb = 300
    o += part(yb, w) + line(x0, yb - 66, x0, yb + 2, "x-mfe")
    for i, lab in enumerate(["20±0.1", "40±0.1", "60±0.1"]):
        o += dimh(x0, x0 + (i + 1) * w, yb + 20 + i * 20, lab, (yb, yb))
    o += txt(x0 - 8, yb - 70, "基準の面", "acc", "end")
    o += txt(x0 + 3 * w + 24, yb - 30, "基準から書く", "b") + txt(x0 + 3 * w + 24, yb - 12, "どの段も ±0.1 に収まる", "acc")
    return figure(720, 380, "寸法の入れ方と公差の積み重なり", o,
                  "同じ ±0.1 でも、直列に書くと誤差が足し算で積み重なる。基準の面から書けば、どの段も基準から ±0.1 に入る。図面の書き方で、加工の基準と測り方が決まる。")

@add("drawing-dimensions", "dd-zone")
def fig_zone():
    o = view(20, 26, "直径25の、許される範囲（数直線）")
    def X(v): return 60 + (v - 24.75) * 1200
    o += line(X(24.75), 170, X(25.25), 170, "x-dn")
    for v in [24.8, 24.9, 25.0, 25.1, 25.2]:
        o += line(X(v), 166, X(v), 174, "x-dn") + txt(X(v), 192, f"{v:.1f}", "sm", "middle")
    o += line(X(25), 50, X(25), 174, "x-cl")
    bars = [(24.8, 25.2, 62, "普通公差 m（±0.2）", "x-okf"), (24.9, 25.1, 96, "25±0.1", "x-okf"), (24.979, 25.0, 130, "φ25h7（25.000〜24.979）", "x-ngf")]
    for a, b, y, lab, cls in bars:
        o += rect(X(a), y, X(b) - X(a), 18, cls, 3) + (txt(X(b) + 10, y + 14, lab, "ngt") if "h7" in lab else txt(X(a) + 8, y + 14, lab, "b"))
    o += txt(X(24.75), 214, "幅 0.4mm", "sm") + txt(X(25.0) + 6, 158, "幅 0.021mm（髪の毛の太さの約1/4）", "sm")
    return figure(720, 230, "公差の幅を数直線で見る", o,
                  "同じ「直径25」でも、許される幅は 0.4mm から 0.021mm まで20倍ちがう。h7 の幅は旋盤の仕上げの限界に近く、焼入れ後なら研削になる（目安）。")

# ================================================================ lesson 3: surface, material, heat treatment, plating
@add("drawing-surface-material", "ds-surf")
def fig_surf():
    o = view(20, 26, "表面の記号（図面の書き方）")
    def sym(x, y, closed=False, ring=False, text=""): return surf_sym(x, y, closed, text, 20, ring)
    rows = [(False, False, "Ra 3.2", "削っても削らなくてもよい", "Ra 3.2 以下ならよい"),
            (True, False, "Ra 0.8", "削って（除去加工で）仕上げる", "研削などで Ra 0.8 以下"),
            (False, True, "", "削ってはいけない", "鋳肌・鍛造肌・黒皮のまま")]
    for i, (cl_, ring, t, a, b) in enumerate(rows):
        y = 92 + i * 82
        o += line(50, y, 190, y, "x-dl") + sym(100, y, cl_, ring, t)
        o += txt(240, y - 22, a, "b") + txt(240, y - 4, b, "sm")
    o += txt(470, 70, "図面の右下の一括指示", "b") + txt(470, 92, "√Ra 6.3（√Ra 0.8）", "") + txt(470, 112, "＝記号のない面は Ra 6.3、", "sm") + txt(470, 128, "　図の中に書いた面はその値", "sm")
    o += txt(470, 168, "古い図面の ▽▽▽ ≒ Ra 1.6", "") + txt(470, 188, "▽▽ ≒ Ra 6.3（目安）", "")
    return figure(720, 290, "表面性状の記号", o,
                  "記号の形で「削るか・削らないか」、数字で「どこまでなめらかか」が決まる。数字が小さいほどなめらかで、時間と費用がかかる。")

@add("drawing-surface-material", "ds-heat")
def fig_heat():
    o = view(20, 26, "横から見た図（焼入れの範囲）")
    s, x0, cy = 2.6, 90, 170
    segs = [(FL_T * s, FL_D * s), (ST_L * s, ST_D * s), (JN_L * s, JN_D * s)]
    o += shaft(x0, cy, segs)
    xb, xc = x0 + (FL_T + ST_L) * s, x0 + TOTAL * s
    hb, h0, h1 = 2 * s, xb + 5 * s, xc - 5 * s
    for sg in (-1, 1):
        y = cy + sg * JN_D / 2 * s
        o += rect(h0, min(y, y - sg * hb), h1 - h0, hb, "x-okf", 1)
    o += line(h0, cy - JN_D / 2 * s - 12, h1, cy - JN_D / 2 * s - 12, "x-dsp")
    o += dimh(h0, h1, cy - JN_D / 2 * s - 40, "50（焼入れの範囲）")
    o += callout(xc - 40, cy + JN_D / 2 * s - 4, xc + 20, cy + 50, "硬くなった層（有効硬化層 1.5〜2.5）", "start", "sm")
    o += txt(xb + 8, cy + 96, "図面の指示：高周波焼入れ HRC50〜58　有効硬化層深さ 1.5〜2.5", "b")
    o += txt(xb + 8, cy + 116, "→ 焼入れの後は硬くて旋盤では削れない。φ25h7 は研削で仕上げる", "acc")
    return figure(720, 310, "熱処理の範囲の指示", o,
                  "太い一点鎖線（特殊指定線）は「この範囲だけ処理する」という印。硬さ（HRC）と、硬くする深さを読む。熱処理があると、工程の順番（削る→焼入れ→研削）が決まる。")

@add("drawing-surface-material", "ds-plate")
def fig_plate():
    o = view(20, 26, "断面（軸の表面を拡大）")
    o += rect(60, 150, 330, 110, "x-cut") + rect(60, 130, 330, 20, "x-okf")
    o += txt(80, 210, "軸（鋼）", "on") + txt(436, 145, "めっき 10μm（片側）", "acc")
    o += line(390, 130, 430, 130, "x-dn") + line(390, 150, 430, 150, "x-dn") + dim(420, 130, 420, 150)
    o += txt(60, 92, "直径は「厚さ×2」大きくなる：φ24.98 → φ25.00", "b")
    o += txt(60, 290, "図面の寸法が「めっき後」なら、削るときは めっき分だけ小さく仕上げる", "")
    return figure(720, 310, "めっきと寸法", o,
                  "めっきは表面に膜を足すので、直径は膜厚の2倍大きくなる。図面の寸法がめっきの前か後かで、削る寸法が変わる。書いていなければ必ず聞く。")

# ================================================================ lesson 4: from the drawing to the process
@add("drawing-to-process", "dp-flow")
def fig_flow():
    o = view(20, 26, "練習部品の工程（横から見た図）")
    W = 116
    frames = ["OP10 切断", "OP20 旋削", "OP30 穴あけ", "OP40 焼入れ", "OP50 研削", "OP60 検査"]
    for i, t in enumerate(frames):
        x = 10 + i * (W + 2); cx = x + W / 2
        o += rect(x + 4, 44, W - 8, 160, "x-dbg", 6) + txt(cx, 226, t, "b", "middle")
    cy = 128
    # OP10 bar and saw
    x = 14; o += shaft(x + 6, cy, [(92, 44)]) + rect(x + 64, cy - 40, 6, 80, "x-tlv") + line(x + 67, cy - 46, x + 67, cy + 46, "x-ng")
    # OP20 chuck, part, tool
    x = 10 + W + 2; o += chuck(x + 34, cy, 36, 26, True, 20, 10) + shaft(x + 34, cy, [(10, 40), (26, 20), (34, 14)]) + tool_turn(x + 84, cy - 9, -90, .45)
    o += line(x + 44, cy - 10, x + 104, cy - 10, "x-mfe")
    # OP30 the part stands on its flange; a drill makes the 4 holes
    x = 10 + 2 * (W + 2)
    o += rect(x + 22, cy + 18, 76, 14, "x-st") + rect(x + 48, cy - 12, 24, 30, "x-stv") + rect(x + 53, cy - 46, 14, 34, "x-stv")
    o += line(x + 30, cy + 18, x + 30, cy + 32, "x-hid") + line(x + 38, cy + 18, x + 38, cy + 32, "x-hid") + drill(x + 34, cy + 16, 8, 44)
    o += line(x + 30, cy + 18, x + 38, cy + 18, "x-mfe") + txt(x + 60, cy + 54, "4か所", "sm", "middle")
    # OP40 induction coil around the journal
    x = 10 + 3 * (W + 2); o += shaft(x + 14, cy, [(10, 40), (26, 20), (60, 14)])
    for k in range(4): o += ell(x + 64 + k * 9, cy, 4, 16, "x-arm")
    o += rect(x + 58, cy - 7, 38, 14, "x-ngf", 2)
    # OP50 grinding between centres
    x = 10 + 4 * (W + 2); o += shaft(x + 14, cy + 24, [(10, 40), (26, 20), (60, 14)]) + rect(x + 65, cy - 35, 30, 52, "x-gw", 2)
    o += line(x + 66, cy + 17, x + 94, cy + 17, "x-mfe")
    # OP60 measuring: a micrometer frame across the journal
    x = 10 + 5 * (W + 2); o += shaft(x + 14, cy, [(10, 40), (26, 20), (60, 14)])
    o += pline([(x + 74, cy - 10), (x + 74, cy - 34), (x + 104, cy - 34), (x + 104, cy + 34), (x + 74, cy + 34), (x + 74, cy + 10)], "x-dl") + txt(x + 58, cy + 56, "φ25を測る", "sm", "middle")
    for i in range(5):
        xa = 10 + (i + 1) * (W + 2) - 6
        o += head(xa + 4, 124, 0, "x-ah", 7, 3.5)
    return figure(720, 244, "図面から決まる工程の流れ", o,
                  "丸い形→旋盤、フランジの穴→マシニングセンタ、焼入れ→熱処理、h7とRa0.8→研削、最後に検査。図面の記号1つ1つが、工程と機械に置き換わる。")

# ================================================================ lesson 5: what sets the price
@add("drawing-cost", "dc-corner")
def fig_corner():
    o = view(20, 26, "上から見た図（ポケットの角）")
    for i, (R, d, lab, cls, note2) in enumerate([(1, 2, "角 R1", "x-ngf", "φ2のエンドミルしか入らない：遅い・折れやすい"),
                                                (6, 10, "角 R6", "x-okf", "φ10で一気に削れる：数倍速い（目安）")]):
        x0 = 60 + i * 330; k = 6.0
        o += rect(x0, 60, 240, 150, "x-dlf", R * k)
        o += circ(x0 + 240 - R * k, 60 + R * k, d / 2 * k, cls) + circ(x0 + 240 - R * k, 60 + R * k, 1.6, "x-ld")
        o += txt(x0, 236, lab, "b") + txt(x0, 256, note2, "ngt" if i == 0 else "acc")
        o += callout(x0 + 240 - R * k, 60 + R * k, x0 + 150, 120, f"工具 φ{d}", "end", "sm")
    return figure(720, 280, "内側の角の丸みと工具", o,
                  "ポケットの内側の角は、工具の半径より小さくできない。角を R1 と書くと φ2 の細い工具で全体を削ることになり、時間が何倍にもなる。機能に関係なければ大きいRを提案する。")

@add("drawing-cost", "dc-tol")
def fig_tolcost():
    o = view(20, 26, "公差と、加工時間の目安（普通公差を1とした比）")
    data = [("±0.2", "普通公差", 1.0), ("±0.05", "ふつうの切削", 1.3), ("±0.02", "精密な切削", 1.8), ("±0.01", "研削", 2.6), ("±0.005", "精密研削", 4.0), ("±0.002", "ラップ・ホーニング", 7.0)]
    base, top = 230, 60
    for i, (t, p, v) in enumerate(data):
        x = 70 + i * 104; h = (base - top) * v / 7.2
        o += rect(x, base - h, 60, h, "x-okf" if v < 2 else "x-ngf", 3) + txt(x + 30, base - h - 8, f"×{v:g}", "b", "middle")
        o += txt(x + 30, base + 20, t, "b", "middle") + txt(x + 30, base + 37, p, "sm", "middle")
    o += line(56, base, 690, base, "x-dn")
    return figure(720, 290, "公差と加工時間の目安", o,
                  "公差を1桁厳しくすると、工程が1つ増え、時間は倍近くになることが多い（部品・数量で大きく変わる目安）。本当に要る所だけ厳しくするのが、安くつくる一番の方法。")

# ================================================================ lesson 6: inquiries
@add("drawing-inquiry", "di-flow")
def fig_inq():
    o = view(20, 26, "問い合わせの流れ（1往復＝おおむね1日）")
    cols = [(110, "お客様（設計）"), (360, "商社・営業"), (610, "加工する会社")]
    for x, t in cols: o += rect(x - 90, 44, 180, 34, "x-pt", 6) + txt(x, 66, t, "b", "middle") + line(x, 80, x, 300, "x-pln")
    # A: relayed questions
    o += txt(20, 104, "伝言だけ", "ngt")
    ys = [118, 146, 174, 202]
    o += arrow(600, ys[0], 370, ys[0], "x-arm", "x-ahm") + txt(485, ys[0] - 5, "面取りは？", "sm", "middle")
    o += arrow(350, ys[1], 120, ys[1], "x-arm", "x-ahm") + txt(235, ys[1] - 5, "（そのまま転送）", "sm", "middle")
    o += arrow(120, ys[2], 350, ys[2], "x-arm", "x-ahm") + txt(235, ys[2] - 5, "C0.5で", "sm", "middle")
    o += arrow(370, ys[3], 600, ys[3], "x-arm", "x-ahm") + txt(485, ys[3] - 5, "（次の質問へ…）", "sm", "middle")
    # B: answered on the spot
    o += txt(20, 246, "その場で答える", "acc")
    o += arrow(600, 262, 370, 262) + txt(485, 257, "面取りは？", "sm", "middle")
    o += arrow(370, 286, 600, 286) + txt(485, 281, "表題欄に「指示なき角C0.5」", "sm", "middle")
    return figure(720, 310, "問い合わせの往復", o,
                  "図面に書いてあることを聞かれて転送すると、1問で往復が2回増える。図面から答えられることはその場で答え、本当に設計者にしか決められないことだけをまとめて聞く。")

@add("drawing-inquiry", "di-marked")
def fig_marked():
    return figure(720, 400, "この図面で確かめる8か所", practice_drawing(markers=True),
                  "番号は、加工する側が見積りの前に確かめたくなる所。①フランジ外周は黒皮のままでよいか ②φ35の公差（普通公差でよいか）③h7は研削後の寸法か ④焼入れの範囲の端と、ねじ部に硬さが入ってよいか ⑤めねじの下穴深さ ⑥ザグリ面の粗さ ⑦振れの基準（データムがない）⑧普通公差と面取りの一括指示。")
