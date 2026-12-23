# -*- coding: utf-8 -*-
"""Explanatory figures for sections that were text only (2026-12-04), part A: grinding and turning.
Each figure is keyed by (guide slug, h2 id); handbook.py puts it right after the first paragraph or list of that section.
Drawn with gx2d.py; one view per figure, and the view is named on the figure."""
import math
from gx2d import *

FIGS = {}
def add(slug, sec):
    def deco(f): FIGS[(slug, sec)] = f; return f
    return deco

def clip(poly_pts, inside, inter):
    """Sutherland–Hodgman against one half-plane"""
    out = []
    for i in range(len(poly_pts)):
        a, b = poly_pts[i - 1], poly_pts[i]
        ia, ib = inside(a), inside(b)
        if ib:
            if not ia: out.append(inter(a, b))
            out.append(b)
        elif ia: out.append(inter(a, b))
    return out
def cut_x(x0, keep_right=True):
    return (lambda p: p[0] >= x0 if keep_right else p[0] <= x0,
            lambda a, b: (x0, a[1] + (b[1] - a[1]) * (x0 - a[0]) / (b[0] - a[0])))
def cut_y(y0, keep_above=True):
    return (lambda p: p[1] <= y0 if keep_above else p[1] >= y0,
            lambda a, b: (a[0] + (b[0] - a[0]) * (y0 - a[1]) / (b[1] - a[1]), y0))
def rot_rect(cx, cy, w, h, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a)
    return [(cx + x * c - y * s, cy + x * s + y * c) for x, y in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]
def grain_in(pts, n, seed=5):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    def inside(x, y):
        c = False
        for i in range(len(pts)):
            (x1, y1), (x2, y2) = pts[i - 1], pts[i]
            if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
        return c
    o, k, m = "", seed, 0
    while m < n:
        k = (k * 1103515245 + 12345) % 2147483648; x = min(xs) + (k % 1000) / 1000 * (max(xs) - min(xs))
        k = (k * 1103515245 + 12345) % 2147483648; y = min(ys) + (k % 1000) / 1000 * (max(ys) - min(ys))
        if inside(x, y): o += circ(x, y, .7, "x-grn"); m += 1
    return o

# ================================================================ cylindrical grinder (meeting-cylindrical-grinder)
def fig_cyl_plan():
    """the corrected overview: seen from above, the wheel's axis is parallel to the work, so the wheel is a rectangle"""
    cy = 206
    o = view(20, 24, "上から見た図")
    o += box(20, 262, 600, 26, "x-pt", 3)                                              # table
    o += box(30, 160, 92, 92, "x-pt") + txt(76, 276 + 0, "", "")                       # headstock
    o += box(516, 168, 94, 76, "x-pt")                                                 # tailstock
    o += centre(142, cy, right=False) + centre(496, cy, right=True)
    segs = [(74, 40), (160, 68), (120, 44)]
    o += shaft(144, cy, segs)
    o += centre_hole(144, cy) + centre_hole(498, cy, right=True)
    # wheel head behind the work (up in this view); wheel width 92, diameter 128 (seen from above: a rectangle)
    wx, ww, wd = 318, 92, 128
    o += box(400, 62, 120, 84, "x-pt")
    o += wheel(wx, cy - 34 - wd / 2, ww, wd)
    o += line(wx - ww / 2 + 4, cy - 34, wx + ww / 2 - 4, cy - 34, "x-mfe")
    o += arrow(wx - 70, 64, wx - 70, 104) + txt(wx - 76, 60, "切込み", "acc", "end")
    o += rot_axis_h(184, cy, 22)
    # shoulder and the gauge (from the front: down in this view)
    o += callout(378, cy - 34, 420, 176, "肩（段の面）")
    o += rect(430, 236, 40, 16, "x-dk", 2) + pline([(440, 236), (440, cy + 22)], "x-gh") + pline([(460, 236), (460, cy - 22)], "x-gh")
    o += callout(470, 248, 530, 296, "定寸装置", "start", "sm")
    o += dim(142, 312, 496, 312, "心間距離（センタの先から先まで）", (0, -7))
    o += txt(76, 150, "主軸台", "sm", "middle") + txt(563, 160, "心押台", "sm", "middle") + txt(460, 54, "砥石台", "sm", "middle")
    o += txt(wx, 24, "砥石（軸は工作物と平行）", "b", "middle")
    return figure(640, 330, "円筒研削盤を上から見た図：センタ・砥石・肩・定寸装置", o,
                  "上から見ると、砥石の軸は工作物の軸と平行に並ぶ（砥石は幅×直径の長方形に見える）。工作物は両端のセンタで支えて回し、砥石台が手前へ切り込む。肩（段）の際まで砥石が届くか、定寸装置の測定子が入る場所があるか、全長が心間距離に収まるかを確かめる。")

def _shoulder_work(x0, cy, big=(150, 76), small=(140, 44), groove=False):
    o = shaft(x0, cy, [big, small])
    xs = x0 + big[0]
    if groove: o += rect(xs, cy - small[1] / 2, 7, 5, "x-ngf")
    return o, xs

@add("meeting-cylindrical-grinder", "c-shoulder")
def fig_angular():
    cy = 210
    o = ""
    # left: straight wheel
    x0 = 20
    w, xs = _shoulder_work(x0, cy, groove=True)
    o += w + view(x0, 24, "ストレート形（上から見た図）")
    wx = xs + 46
    o += wheel(wx, cy - 22 - 55, 64, 110, spindle=False) + rect(wx + 32, cy - 22 - 55 - 10, 40, 20, "x-st")
    o += line(wx - 30, cy - 22, wx + 30, cy - 22, "x-mfe")
    o += callout(xs + 3, cy - 20, xs - 40, 280, "逃げ溝（砥石の角の丸みが入らない所）", "start", "sm")
    o += txt(150, 300, "外径と肩の端面は別々に研ぐ", "ngt", "middle")
    # right: angular wheel, inclined 30°, its dressed profile fits the shoulder corner
    x0 = 330
    w2, xs2 = _shoulder_work(x0, cy)
    o += w2 + view(x0, 24, "アンギュラ形（上から見た図）")
    ytop, ybig = cy - 22, cy - 38
    # a dressed angular wheel: a rectangle tilted 30°, its lower-left corner dressed to the shoulder corner
    t3 = math.sqrt(3)
    b = (50 - 16 / t3) / (1 / t3 + t3); a = (16 + b) / t3            # corner inside the work so the facets are 16 (shoulder) and 50 (OD)
    R0 = rot_rect(0, 0, 76, 150, -30)
    dx, dy = xs2 + a - R0[3][0], ytop + b - R0[3][1]
    tl, tr, br, bl = [(x + dx, y + dy) for x, y in R0]
    p1 = (br[0] + (bl[0] - br[0]) * (ytop - br[1]) / (bl[1] - br[1]), ytop)
    W = [tl, tr, br, p1, (xs2, ytop), (xs2, ybig)]
    o += poly(W, "x-gw") + grain_in(W, 120)
    ax0 = ((tl[0] + bl[0]) / 2, (tl[1] + bl[1]) / 2); ax1 = ((tr[0] + br[0]) / 2, (tr[1] + br[1]) / 2)
    ux, uy = ax1[0] - ax0[0], ax1[1] - ax0[1]
    o += cl(ax0[0] - ux * .5, ax0[1] - uy * .5, ax1[0] + ux * .9, ax1[1] + uy * .9)
    o += txt(ax0[0] - ux * .5 - 10, ax0[1] - uy * .5 + 4, "砥石の軸（30°傾ける）", "sm", "end")
    o += line(xs2, ytop, p1[0], ytop, "x-mfe") + line(xs2, ytop, xs2, ybig, "x-mfe")
    o += arrow(xs2 + 150, 62, xs2 + 126, 86) + txt(xs2 + 156, 54, "斜めに切り込む", "acc", "end")
    o += txt(470, 300, "外径と肩を1回で仕上げる", "acc", "middle")
    return figure(640, 318, "ストレート形とアンギュラ形の円筒研削", o,
                  "左：砥石の軸が工作物と平行なふつうの円筒研削盤。砥石の角には丸みがあるので、肩の際まで外径を研ぐには逃げ溝が要り、肩の端面は別に研ぐ。右：砥石台を斜め（例 30°）に構えたアンギュラ研削盤。砥石の外周と側面を肩の形に合わせて整え（ドレス）、外径（青）と肩の端面（青）を同時に仕上げる。")

@add("meeting-cylindrical-grinder", "c-wheel")
def fig_plunge_traverse():
    cy = 196
    o = ""
    x0 = 24
    o += view(x0, 24, "プランジ研削（上から見た図）")
    o += shaft(x0, cy, [(60, 40), (110, 64), (100, 40)])
    o += wheel(x0 + 115, cy - 32 - 58, 116, 116, spindle=False)
    o += line(x0 + 60, cy - 32, x0 + 170, cy - 32, "x-mfe")
    o += arrow(x0 + 115, 28, x0 + 115, 58) + txt(x0 + 124, 44, "真っすぐ押し込む", "acc")
    o += dim(x0 + 60, cy + 54, x0 + 170, cy + 54, "削る長さ ≦ 砥石の幅", (0, 18))
    o += txt(x0 + 135, 290, "速い（量産の段付き軸の外径）", "b", "middle")
    x0 = 340
    o += view(x0, 24, "トラバース研削（上から見た図）")
    o += shaft(x0, cy, [(276, 52)])
    o += wheel(x0 + 120, cy - 26 - 58, 46, 116, spindle=False)
    o += line(x0 + 8, cy - 26, x0 + 268, cy - 26, "x-mfe")
    o += arrow2(x0 + 30, cy + 46, x0 + 246, cy + 46) + txt(x0 + 138, cy + 66, "テーブル（工作物）が往復する", "acc", "middle")
    o += dim(x0 + 8, cy + 86, x0 + 268, cy + 86, "削る長さ ＞ 砥石の幅", (0, 13))
    o += arrow(x0 + 120, 28, x0 + 120, 50) + txt(x0 + 130, 42, "往復の端で少し切り込む", "acc")
    return figure(640, 300, "プランジ研削とトラバース研削", o,
                  "削る長さが砥石の幅より短ければ、砥石を真っすぐ押し込むプランジ研削で速く仕上がる（左）。長ければ、工作物を載せたテーブルを往復させ、往復の端で少しずつ切り込むトラバース研削になり、時間がかかる（右）。青い線が研いだ面。")

@add("meeting-cylindrical-grinder", "c-center")
def fig_centre_hole():
    cy = 158
    o = view(20, 24, "断面（工作物の端とセンタ）")
    x0, r0, t30 = 300, 30, math.tan(math.radians(30))
    depth = r0 / t30                                   # 60° included angle: half-angle 30°
    o += poly([(x0, cy - 92), (620, cy - 92), (620, cy + 92), (x0, cy + 92)], "x-cut")
    apex = x0 + depth
    o += poly([(x0, cy - r0), (apex - 4 / t30, cy - 4), (apex + 26, cy - 4), (apex + 26, cy + 4), (apex - 4 / t30, cy + 4), (x0, cy + r0)], "x-bore")
    # the centre fills the cone; its tip stops short of the bottom
    tip = apex - 7 / t30
    base = x0 - 34
    o += poly([(tip, cy - 7), (base, cy - (tip - base) * t30 - 7), (base, cy + (tip - base) * t30 + 7), (tip, cy + 7)], "x-st")
    o += rect(base - 170, cy - 46, 170, 92, "x-st")
    o += line(x0, cy - r0, tip, cy - 7, "x-mfe") + line(x0, cy + r0, tip, cy + 7, "x-mfe")
    o += cl(20, cy, 630, cy)
    a0, a1, r = math.radians(150), math.radians(210), 92
    o += pline([(apex + r * math.cos(a0 + (a1 - a0) * i / 16), cy + r * math.sin(a0 + (a1 - a0) * i / 16)) for i in range(17)], "x-dim")
    o += txt(apex - r - 8, cy + 4, "60°", "b on", "end")
    o += callout(x0 + 24, cy - 17, 380, 44, "円すい面が当たる所（回転の中心が決まる）", "start", "sm")
    o += callout(apex + 18, cy, 420, 272, "奥の逃げ（先端は当てない）", "start", "sm")
    o += txt(150, 82, "センタ（60°・回らない）", "b", "middle")
    o += txt(160, 282, "傷・打痕・角度違い・小さすぎ → 真円度が出ない", "ngt", "middle")
    return figure(640, 296, "センタ穴とセンタの当たり", o,
                  "工作物の両端のセンタ穴（一般に 60°）に、センタの円すい面が当たって回転の中心を決める（青い線が当たる面）。センタの先端は穴の底に当てない。センタ穴に傷や打痕があったり、角度が違ったり、小さすぎたりすると、当たりが片寄り、研いだ外径の真円度が出ない。研削の前にセンタ穴を研いで整えることもある。")

@add("meeting-cylindrical-grinder", "c-gauge")
def fig_gauge_end():
    cy = 170
    o = view(20, 24, "工作物の軸の方向から見た図")
    # wheel (end view: a disc is right here)
    o += wheel_end(150, cy, 118) + rot(150, cy, 132, 132, 210, 260)
    # work (end view)
    wx = 310
    o += disc_end(wx, cy, 40) + rot(wx, cy, 52, 52, 300, 350)
    o += spark(270, cy, 100, 8, 20)
    # gauge: two fingers on the diameter, from the front (right)
    o += pline([(wx, cy - 40), (wx + 60, cy - 40), (wx + 110, cy - 60), (wx + 190, cy - 60)], "x-flr") + pline([(wx, cy + 40), (wx + 60, cy + 40), (wx + 110, cy + 60), (wx + 190, cy + 60)], "x-flr")
    o += circ(wx, cy - 40, 4, "x-ld") + circ(wx, cy + 40, 4, "x-ld")
    o += rect(wx + 190, cy - 76, 90, 152, "x-dk", 6) + txt(wx + 235, cy + 100, "定寸装置", "sm", "middle")
    o += arrow(wx + 235, cy - 100, wx + 205, cy - 100) + txt(wx + 240, cy - 96, "手前から入る", "acc")
    o += dim(wx - 64, cy - 40, wx - 64, cy + 40, "", (0, 0)) + txt(wx - 70, cy + 4, "外径", "sm on", "end")
    o += txt(150, 316, "砥石（この向きでは円に見える）", "sm", "middle")
    o += txt(wx, 316, "工作物", "sm", "middle")
    return figure(640, 330, "定寸装置の測定子が外径を挟む", o,
                  "軸の方向から見ると、砥石も工作物も円に見える。定寸装置は手前から入り、2本の測定子で外径を上下から挟んで、研ぎながら直径を測る。狙いの寸法になったら砥石を戻す。測定子が当たる所に肩・溝・キー溝があると測れないので、図面で測る位置を決めておく。")

@add("meeting-cylindrical-grinder", "c-heavy")
def fig_steady():
    cy = 170
    o = view(20, 24, "上から見た図（たわみは誇張）")
    o += box(24, 130, 70, 80, "x-pt") + box(546, 136, 70, 68, "x-pt")
    o += centre(112, cy) + centre(528, cy, right=True)
    # bent shaft (ghost) and the straight one
    o += shaft(114, cy, [(412, 30)])
    bend = [(114 + i * 412 / 40, cy - 14 * math.sin(math.pi * i / 40)) for i in range(41)]
    o += pline([(x, y - 15) for x, y in bend], "x-gh") + pline([(x, y + 15) for x, y in bend], "x-gh")
    o += wheel(320, cy - 15 - 62 - 14, 50, 124, spindle=False)
    o += arrow(320, 28, 320, 50) + txt(330, 42, "砥石が押す", "acc")
    # steady rest under the work (front), shoes on the diameter
    o += poly([(300, cy + 15), (340, cy + 15), (352, cy + 70), (288, cy + 70)], "x-dk") + rect(276, cy + 70, 88, 22, "x-pt", 3)
    o += txt(320, cy + 112, "振れ止め（途中を支える）", "b", "middle")
    # result: barrel shape (exaggerated), small inset
    o += txt(530, 262, "支えないと、仕上がりは", "sm", "middle") + txt(530, 280, "中央が太い「たいこ形」（誇張）", "ngt", "middle")
    pts = [(470 + i * 120 / 30, 300 - 7 - 5 * math.sin(math.pi * i / 30)) for i in range(31)]
    o += poly(pts + [(x, 300 + (300 - y)) for x, y in reversed(pts)], "x-st") + cl(460, 300, 600, 300)
    return figure(640, 330, "細長い工作物のたわみと振れ止め", o,
                  "細長い工作物は砥石に押されて逃げ（点線、誇張）、逃げた分だけ削れ残るので、仕上がりは中央が太いたいこ形になる。長さが直径の10倍前後を超えるときは、振れ止めで途中を支える。")

PAGE_FIGS = {("meeting-cylindrical-grinder", "c-fig"): fig_cyl_plan}

# ================================================================ lathe meetings (meeting-lathe)
def chuck_face(cx, cy, R, jaw_in, jaw_len=30, jaw_w=26, outward=False):
    """a 3-jaw chuck seen from the front (end view). jaw_in: radius where the jaws touch the work."""
    o = circ(cx, cy, R, "x-dk") + circ(cx, cy, R * .93, "x-ol")
    for k in range(3):
        a = math.radians(-90 + 120 * k)
        c, s = math.cos(a), math.sin(a)
        r0, r1 = (jaw_in, jaw_in + jaw_len) if not outward else (jaw_in - jaw_len, jaw_in)
        # slot
        o += poly([(cx + (R * .2) * c - 9 * s, cy + (R * .2) * s + 9 * c), (cx + R * .9 * c - 9 * s, cy + R * .9 * s + 9 * c),
                   (cx + R * .9 * c + 9 * s, cy + R * .9 * s - 9 * c), (cx + (R * .2) * c + 9 * s, cy + (R * .2) * s - 9 * c)], "x-bore")
        o += poly([(cx + r0 * c - jaw_w / 2 * s, cy + r0 * s + jaw_w / 2 * c), (cx + r1 * c - jaw_w / 2 * s, cy + r1 * s + jaw_w / 2 * c),
                   (cx + r1 * c + jaw_w / 2 * s, cy + r1 * s - jaw_w / 2 * c), (cx + r0 * c + jaw_w / 2 * s, cy + r0 * s - jaw_w / 2 * c)], "x-st")
    return o

@add("meeting-lathe", "l-jaw")
def fig_jaws():
    o = view(20, 24, "チャックを正面から見た図")
    cx, cy = 160, 170
    o += chuck_face(cx, cy, 120, 46) + disc_end(cx, cy, 46)
    for k in range(3):
        a = math.radians(-90 + 120 * k)
        o += arrow(cx + 104 * math.cos(a), cy + 104 * math.sin(a), cx + 80 * math.cos(a), cy + 80 * math.sin(a))
    o += txt(cx, 318, "外づかみ：爪が外から締める", "b", "middle")
    cx2 = 470
    o += chuck_face(cx2, cy, 120, 74, outward=True)
    o += circ(cx2, cy, 100, "x-ste") + circ(cx2, cy, 74, "x-bore")
    for k in range(3):
        a = math.radians(-90 + 120 * k); c, s = math.cos(a), math.sin(a)
        o += poly([(cx2 + 44 * c - 13 * s, cy + 44 * s + 13 * c), (cx2 + 74 * c - 13 * s, cy + 74 * s + 13 * c), (cx2 + 74 * c + 13 * s, cy + 74 * s - 13 * c), (cx2 + 44 * c + 13 * s, cy + 44 * s - 13 * c)], "x-st")
        o += arrow(cx2 + 30 * c, cy + 30 * s, cx2 + 52 * c, cy + 52 * s)
    o += txt(cx2, 318, "内づかみ：リングを内側から広げる", "b", "middle")
    o += callout(cx + 30, cy - 36, 236, 50, "生爪（ワークの径に合わせて削る）", "start", "sm")
    return figure(640, 330, "外づかみと内づかみ", o,
                  "3つの爪が同時に中心へ動いて工作物をつかむ。外径をつかむ外づかみ（左）と、リングの内径を広げてつかむ内づかみ（右）。1組の爪がつかめる径の幅は狭いので、径の違う工作物では爪の位置を変えるか付け替える。軟らかい生爪をその径に合わせて削ると、振れを 0.01mm 前後に抑えられる。")

@add("meeting-lathe", "l-long")
def fig_ld():
    o = view(20, 22, "横から見た図（たわみは誇張）")
    rows = [(76, "L/D 3 以下：チャックだけ", 150, False, False), (178, "L/D 3〜8：心押しのセンタで押す", 330, True, False), (280, "L/D 8〜10 を超える：心押し＋振れ止め", 440, True, True)]
    for cy, label, L, tail, steady in rows:
        o += chuck(84, cy, 36, 30, True, 13, 10) + rect(40, cy - 28, 20, 56, "x-pt", 2)
        D = 26 if not steady else 18
        o += shaft(84, cy, [(L, D)])
        if not tail:
            o += pline([(84 + i * L / 20, cy - D / 2 + 14 * (i / 20) ** 2) for i in range(21)], "x-gh")
            o += tool_turn(84 + L - 4, cy + D / 2 + 1, 0, .8)
        else:
            o += centre(84 + L + 2, cy, right=True, L=24, D=16) + rect(84 + L + 2 + 16 * .9 + 24, cy - 22, 40, 44, "x-pt", 3)
            o += tool_turn(84 + L * .5, cy + D / 2 + 1, 0, .8)
        if steady:
            o += poly([(84 + L * .72 - 14, cy + D / 2), (84 + L * .72 + 14, cy + D / 2), (84 + L * .72 + 20, cy + 40), (84 + L * .72 - 20, cy + 40)], "x-dk")
            o += callout(84 + L * .72, cy - D / 2, 84 + L * .72 + 40, cy - 34, "振れ止め", "start", "sm")
        o += txt(40, cy - 38, label, "ttl", "start")
    return figure(640, 330, "L/D と心押し・振れ止め", o,
                  "長さ L と直径 D の比が大きいほど、工作物は刃物に押されてたわみ、びびる（上の点線）。L/D が 3 を超えたら心押台のセンタで押し、8〜10 を超えたら途中を振れ止めで支える。振れ止めが当たる外径は先に仕上げておく。数値は目安。")

@add("meeting-lathe", "l-bar")
def fig_bar():
    cy = 150
    o = view(20, 24, "横から見た図")
    o += box(26, cy - 26, 150, 52, "x-pt") + txt(100, cy + 46, "バーフィーダ", "sm", "middle")
    o += box(250, cy - 70, 190, 140, "x-pt") + txt(345, cy - 78, "主軸台（主軸の穴に棒を通す）", "sm", "middle")
    o += rect(250, cy - 18, 190, 36, "x-bore")
    o += shaft(60, cy, [(436, 24)])
    o += chuck(476, cy, 48, 36, True, 12, 10)
    o += arrow(140, cy - 40, 196, cy - 40) + txt(168, cy - 48, "棒を押し出す", "acc", "middle")
    o += tool_turn(510, cy + 13, 0, .8) + rect(522, cy - 12, 4, 30, "x-tl")
    o += line(524, cy - 30, 524, cy + 40, "x-ng")
    o += txt(524, cy - 38, "突切り", "ngt", "middle")
    o += shaft(560, cy, [(40, 24)]) + arrow(580, cy + 22, 580, cy + 56) + txt(580, cy + 72, "受け取る", "acc", "middle")
    o += dim(60, 262, 496, 262, "棒の長さ（例 3m・4m）：機械の後ろに置き場が要る", (0, -7))
    return figure(640, 286, "バーフィーダで棒材から連続して削る", o,
                  "バーフィーダが長い棒を主軸の穴に通して押し出し、1個分を削っては突切りで切り離す。通せる棒の太さ（バー作業能力）は主軸の貫通穴より小さい。切り離した部品はパーツキャッチャか第2主軸で受け取る。")

@add("meeting-lathe", "l-two")
def fig_two():
    cy = 140
    o = view(20, 24, "横から見た図")
    o += box(20, cy - 60, 70, 120, "x-pt") + chuck(130, cy, 52, 40, True, 20, 12)
    o += shaft(130, cy, [(70, 40), (60, 56)])
    o += line(130 + 70 + 60, cy - 28, 130 + 70 + 60, cy + 28, "x-mfe") + line(200, cy - 20, 200, cy - 28, "x-mfe")
    o += txt(190, 230, "1 表を削る（第1主軸）", "ttl", "middle")
    o += arrow2(296, cy - 76, 400, cy - 76) + txt(348, cy - 86, "機械の中で持ち替える", "acc", "middle")
    o += box(550, cy - 60, 70, 120, "x-pt") + rect(510, cy - 52, 40, 104, "x-dk", 3)
    for sgn in (-1, 1): o += rect(494, cy + sgn * 28 - (12 if sgn < 0 else 0), 16, 12, "x-st", 1.5)
    o += shaft(374, cy, [(60, 40), (60, 56)])
    o += line(374, cy - 20, 374, cy + 20, "x-mfe")
    o += txt(470, 230, "2 裏を削る（第2主軸）", "ttl", "middle")
    o += txt(320, 268, "表と裏の同軸度・直角度は、持ち替えの精度で決まる", "sm", "middle")
    return figure(640, 286, "第2主軸で表と裏を1台で削る", o,
                  "第1主軸で表側を削り終えると、向かい合う第2主軸が工作物をつかみ、機械の中で持ち替えて裏側を削る。作業者が持ち替える手間と、2台目の旋盤が要らなくなる。表と裏の同軸度・直角度は持ち替えの精度で決まるので、図面の公差と比べて確かめる。")

# ================================================================ grinding conditions (grinding-conditions)
@add("grinding-conditions", "g-dress")
def fig_dress():
    cy = 150
    o = view(20, 24, "上から見た図（単石ダイヤモンドでトラバースドレス）")
    o += wheel(300, cy, 160, 200, spindle=True)
    o += rot_axis_h(220, cy, 70)
    # diamond dresser in front of the wheel face (the wheel face is the left-right edge at the bottom in this view? -> the periphery faces us at y = cy + 100)
    dx = 270
    o += poly([(dx - 6, cy + 100), (dx + 6, cy + 100), (dx + 12, cy + 150), (dx - 12, cy + 150)], "x-dk") + poly([(dx - 4, cy + 100), (dx, cy + 94), (dx + 4, cy + 100)], "x-ste")
    o += rect(dx - 22, cy + 150, 44, 26, "x-pt", 3)
    o += arrow2(230, cy + 192, 390, cy + 192) + txt(310, cy + 210, "砥石の幅を横切る（リード：砥石1回転あたりの送り）", "acc", "middle")
    o += pline([(222 + i * 8, cy + 100 - (2 if i % 2 else 0)) for i in range(20)], "x-ol")
    o += callout(dx + 2, cy + 98, 400, 262, "ダイヤの先で外周を薄く削り、", "start", "sm") + txt(404, 282, "切れ刃をつくり直す", "sm")
    return figure(640, 380, "単石ダイヤモンドでのドレス", o,
                  "回っている砥石の外周に単石ダイヤモンドを当て、砥石の幅を横切るように送る。砥石1回転あたりの送り（リード）が大きいほど表面が粗くよく切れ（面は粗い）、小さいほど細かく面は良いが焼けやすい。1パスの切込みは粗研削で 10〜30μm、仕上げで 2〜5μm が目安。")

@add("grinding-conditions", "g-cycle")
def fig_cycle():
    o = ""
    X0, Y0, W, H = 70, 40, 520, 230
    o += line(X0, Y0 + H, X0 + W, Y0 + H, "x-dim") + line(X0, Y0, X0, Y0 + H, "x-dim")
    o += txt(X0 + W, Y0 + H + 22, "時間", "sm", "end") + txt(X0 - 8, Y0 + 4, "砥石の位置", "sm", "end") + txt(X0 - 8, Y0 + 20, "（直径）", "sm", "end")
    pts = [(0, 0), (60, 120), (130, 150), (250, 200), (330, 212), (390, 218), (480, 218)]
    P = [(X0 + x, Y0 + 10 + y) for x, y in pts]
    o += pline(P, "x-ar")
    labels = ["早送り", "エアカット", "粗研削", "精研削", "微研削", "スパーク\nアウト"]
    for i, lb in enumerate(labels):
        (x1, y1), (x2, y2) = P[i], P[i + 1]
        o += line(x2, Y0 + H, x2, y2, "x-gh")
        for k, part in enumerate(lb.split("\n")):
            o += txt((x1 + x2) / 2, Y0 + H + 18 + k * 14, part, "sm", "middle")
    o += line(X0, Y0 + 10 + 218, X0 + W, Y0 + 10 + 218, "x-gh") + txt(X0 + W, Y0 + 10 + 232, "", "sm") + txt(X0 + 6, Y0 + 10 + 212, "仕上がり寸法", "sm")
    o += txt(X0 + 300, Y0 + 158, "直径＋30〜50μm で切替え", "sm") + txt(X0 + 336, Y0 + 196, "＋5〜10μm", "sm")
    o += txt(X0 + 440, Y0 + 205, "送りを止めて", "acc", "middle") + txt(X0 + 440, Y0 + 190, "3〜10回転", "acc", "middle")
    return figure(640, 310, "プランジ研削の研削サイクル", o,
                  "砥石の位置（直径の方向）を時間で描いた図。早送りで近づき、当たる前から遅い送り（エアカット）に変え、粗研削→精研削→微研削と送りを落とし、最後に送りを止めて工作物を数回転させ、たわみの戻りで削り残した分を取り切る（スパークアウト）。切替えの値は目安。")

@add("grinding-conditions", "g-creep")
def fig_creep():
    o = ""
    # 1 creep feed: a deep cut in one slow pass (side view)
    o += view(20, 22, "クリープフィード（横から）")
    o += poly([(20, 196), (150, 196), (150, 170), (200, 170), (200, 230), (20, 230)], "x-fr") + line(20, 196, 150, 196, "x-mfe")
    o += wheel_end(150, 134, 62) + rot(150, 134, 72, 72, 200, 250)
    o += arrow(190, 250, 120, 250) + txt(110, 274, "ゆっくり1回で深く", "acc", "middle")
    o += dim(208, 170, 208, 196, "", (0, 0)) + txt(204, 188, "1〜10mm", "sm on", "end")
    # 2 jig grinding: planetary motion (top view)
    o += view(240, 22, "ジグ研削（上から）")
    cx, cy = 330, 150
    o += rect(250, 70, 160, 160, "x-fr") + circ(cx, cy, 48, "x-bore") + circ(cx, cy, 48, "x-mfe")
    o += circ(cx + 34, cy, 14, "x-gwe") + rot(cx, cy, 34, 34, 20, 300) + rot(cx + 34, cy, 20, 20, 200, 470)
    o += txt(cx, 262, "自転しながら穴の中を公転", "acc", "middle")
    # 3 form grinding: the dressed profile is copied (side view of the wheel edge)
    o += view(450, 22, "成形研削（横から）")
    prof = [(470, 160), (500, 160), (512, 140), (532, 140), (544, 160), (576, 160), (588, 132), (610, 132)]
    o += poly([(470, 80), (610, 80)] + list(reversed(prof))[0:0] + [(610, 132), (588, 132), (576, 160), (544, 160), (532, 140), (512, 140), (500, 160), (470, 160)], "x-gw")
    o += poly([(470, 166), (500, 166), (512, 146), (532, 146), (544, 166), (576, 166), (588, 138), (610, 138), (610, 230), (470, 230)], "x-fr")
    o += pline([(470, 166), (500, 166), (512, 146), (532, 146), (544, 166), (576, 166), (588, 138), (610, 138)], "x-mfe")
    o += txt(540, 262, "砥石の形を写す", "acc", "middle")
    return figure(640, 290, "クリープフィード研削・ジグ研削・成形研削", o,
                  "左：切込み 1〜10mm、毎分 50〜500mm のゆっくりした送りで、形を1回で削り出す（タービン翼の根元など）。中：砥石を自転させながら穴の中心のまわりを公転させ、焼入れ後の穴の位置と径を数μmで仕上げる。右：砥石の外周をドレッサで形どおりに整え、その形を工作物に写す。数値は目安。")

# ================================================================ tapers (taper-angles)
@add("taper-angles", "t-where")
def fig_swivel3():
    o = ""
    def panel(x0, title, which):
        o = view(x0, 22, "上から見た図") + txt(x0 + 95, 44, title, "ttl", "middle")
        cy = 170
        a = math.radians(-8)
        def R(px, py, cx, cyy): return (cx + (px - cx) * math.cos(a) - (py - cyy) * math.sin(a), cyy + (px - cx) * math.sin(a) + (py - cyy) * math.cos(a))
        table = [(x0, cy + 30), (x0 + 190, cy + 30), (x0 + 190, cy + 50), (x0, cy + 50)]
        work = [(x0 + 30, cy - 14), (x0 + 160, cy - 9), (x0 + 160, cy + 9), (x0 + 30, cy + 14)]
        if which == "table":
            o += poly([R(*p, x0 + 95, cy) for p in [(x0, cy - 40), (x0 + 190, cy - 40), (x0 + 190, cy + 40), (x0, cy + 40)]], "x-pt")
            o += poly([R(*p, x0 + 95, cy) for p in [(x0 + 30, cy - 14), (x0 + 160, cy - 14), (x0 + 160, cy + 14), (x0 + 30, cy + 14)]], "x-st")
            o += circ(x0 + 95, cy, 3, "x-ld") + rot(x0 + 95, cy, 70, 70, -60, -30)
            o += rect(x0 + 60, cy - 100, 70, 72, "x-gw", 2) + line(x0 + 64, cy - 28, x0 + 126, cy - 28, "x-mfe")
            o += txt(x0 + 95, 268, "上テーブルごと工作物を傾ける", "sm", "middle") + txt(x0 + 95, 286, "長くゆるいテーパ", "acc", "middle")
        elif which == "head":
            o += poly([R(*p, x0 + 60, cy) for p in [(x0 + 10, cy - 34), (x0 + 60, cy - 34), (x0 + 60, cy + 34), (x0 + 10, cy + 34)]], "x-pt")
            o += poly([R(*p, x0 + 60, cy) for p in [(x0 + 60, cy - 24), (x0 + 74, cy - 24), (x0 + 74, cy + 24), (x0 + 60, cy + 24)]], "x-dk")
            o += poly([R(*p, x0 + 60, cy) for p in [(x0 + 74, cy - 18), (x0 + 150, cy - 18), (x0 + 150, cy + 18), (x0 + 74, cy + 18)]], "x-st")
            o += circ(x0 + 60, cy, 3, "x-ld") + rot(x0 + 60, cy, 54, 54, -70, -35)
            o += rect(x0 + 104, cy - 96, 64, 72, "x-gw", 2)
            o += txt(x0 + 95, 268, "主軸台を回す（チャックで片持ち）", "sm", "middle") + txt(x0 + 95, 286, "急なテーパ・内面のテーパ", "acc", "middle")
        else:
            o += rect(x0 + 20, cy - 16, 150, 32, "x-st")
            b = math.radians(-20)
            W = [(x0 + 70, cy - 90), (x0 + 140, cy - 90), (x0 + 140, cy - 18), (x0 + 70, cy - 18)]
            cxw, cyw = x0 + 105, cy - 54
            W = [(cxw + (px - cxw) * math.cos(b) - (py - cyw) * math.sin(b), cyw + (px - cxw) * math.sin(b) + (py - cyw) * math.cos(b)) for px, py in W]
            o += poly(W, "x-gw") + grain_in(W, 60) + rot(cxw, cyw, 58, 58, 20, 55)
            o += txt(x0 + 95, 268, "砥石台を回す", "sm", "middle") + txt(x0 + 95, 286, "短く急なテーパ・肩", "acc", "middle")
        return o
    o += panel(12, "テーブル", "table") + panel(222, "主軸台", "head") + panel(432, "砥石台", "wheel")
    return figure(640, 300, "テーパを削るときにどこを振るか", o,
                  "円筒研削盤でテーパを削るときに振る（旋回させる）ところは3つある。長くゆるいテーパは上テーブルごと工作物を、急なテーパや内面のテーパは主軸台を、短く急なテーパや肩は砥石台を回す。どこをどれだけ振れるかは機種で大きく違うので、仕様書の旋回角で確かめる。")

@add("taper-angles", "t-check")
def fig_taper_contact():
    o = view(20, 22, "テーパゲージをはめて、塗料の当たりを見る")
    def gauge(x0, good):
        o = poly([(x0, 70), (x0 + 220, 90), (x0 + 220, 150), (x0, 170)], "x-st")
        # bluing: contact pattern on the cone surface (unwrapped strip below)
        o += rect(x0, 200, 220, 40, "x-fr")
        if good: o += rect(x0 + 8, 204, 204, 32, "x-okf")
        else: o += poly([(x0 + 140, 204), (x0 + 216, 204), (x0 + 216, 236), (x0 + 160, 236)], "x-ngf")
        return o
    o += gauge(40, True) + txt(150, 266, "全長でむらなく当たる（例 80% 以上）", "acc", "middle") + txt(150, 192, "当たりを展開した帯", "sm", "middle")
    o += gauge(360, False) + txt(470, 266, "片側だけ当たる → 角度がずれている", "ngt", "middle") + txt(470, 192, "当たりを展開した帯", "sm", "middle")
    return figure(640, 290, "テーパの当たりの見方", o,
                  "テーパに塗料を薄く塗ってゲージをはめ、軽く回してから抜くと、当たった所だけ塗料が移る。全長でむらなく当たっていれば角度が合っている（左）。大端か小端の片側だけが当たるなら、角度がずれている（右）。求める当たりの広さ（例 70〜80% 以上）は図面と社内基準に従う。")

# ================================================================ spec sheets (spec-lathe-grinder)
@add("spec-lathe-grinder", "l-swing")
def fig_swing():
    cx, cy = 230, 160
    o = view(20, 22, "主軸の方向から見た図")
    o += poly([(60, 272), (400, 272), (384, 312), (76, 312)], "x-pt") + txt(230, 298, "ベッド", "sm", "middle")
    o += rect(150, 228, 160, 26, "x-pt", 3) + txt(230, 246, "往復台", "sm", "middle")
    o += circ(cx, cy, 112, "x-gh") + circ(cx, cy, 68, "x-gh") + circ(cx, cy, 56, "x-okf")
    o += circ(cx, cy, 2.5, "x-ld")
    o += tool_turn(cx + 57, cy - 8, 0, .8)
    rows = [(112, "ベッド上の振り", "ベッドに当たらずに回せる径。削れる径ではない", "b"),
            (68, "往復台上の振り", "往復台・刃物台の上で回せる径", "b"),
            (56, "最大加工径", "工具が届き、どこにも当たらずに削れる径", "acc")]
    for i, (r, t1, t2, c) in enumerate(rows):
        a = math.radians(-58 + i * 22)
        px, py = cx + r * math.cos(a), cy + r * math.sin(a)
        ty = 64 + i * 62
        o += callout(px, py, 400, ty, t1, "start", c) + txt(400, ty + 18, t2, "sm")
    o += txt(400, 268, "比べるのは「最大加工径」", "ttl") + txt(400, 286, "工具の付け方で変わる → 干渉図で確かめる", "sm")
    return figure(730, 326, "振り・往復台上の振り・最大加工径", o,
                  "ベッド上の振りは、ベッドに当たらずに回せる最大の直径で、削れる径ではない。往復台や刃物台の上では、回せる径はもっと小さくなる（往復台上の振り）。比べるのは、工具が届き、どこにも当たらずに削れる最大加工径（青）で、工具の付け方で変わるので干渉図で確かめる。")

@add("spec-lathe-grinder", "l-axis")
def fig_xdia():
    cy = 160
    o = view(20, 22, "横から見た図")
    o += shaft(60, cy, [(260, 120)])
    o += line(60, cy - 60, 320, cy - 60, "x-mfe")
    o += pline([(60, cy - 55), (320, cy - 55)], "x-gh") + pline([(60, cy + 55), (320, cy + 55)], "x-gh")
    o += tool_turn(330, cy - 60, 180, .9)
    o += dim(240, cy - 60, 240, cy + 60, "", (0, 0)) + txt(232, cy + 4, "X（直径）", "b on", "end")
    o += txt(400, cy + 10, "X を 0.01 動かすと", "b") + txt(400, cy + 32, "直径が 0.01 変わる", "acc") + txt(400, cy + 54, "（刃物台は半径で 0.005 動く）", "sm")
    o += cl(40, cy, 340, cy)
    return figure(640, 260, "旋盤の X は直径で指令する", o,
                  "旋盤の X は、工具の位置ではなく削った後の直径で指令するのが一般的。X を 0.01 動かすと、刃物台は半径の方向に 0.005mm だけ動き、直径が 0.01mm 変わる。摩耗の補正も直径の値で入れる。")

@add("spec-lathe-grinder", "g-wheel")
def fig_wheel_dims():
    cy = 160
    o = view(20, 22, "砥石の断面")
    D, T, Hh = 200, 60, 64
    x0 = 140
    o += rect(x0, cy - D / 2, T, (D - Hh) / 2, "x-cutw") + rect(x0, cy + Hh / 2, T, (D - Hh) / 2, "x-cutw")
    o += cl(x0 - 30, cy, x0 + T + 30, cy)
    o += dim(x0 - 40, cy - D / 2, x0 - 40, cy + D / 2, "", (0, 0)) + txt(x0 - 48, cy + 4, "外径 D", "b", "end")
    o += dim(x0, cy - D / 2 - 18, x0 + T, cy - D / 2 - 18, "厚さ T", (0, -6), "b")
    o += dim(x0 + T + 22, cy - Hh / 2, x0 + T + 22, cy + Hh / 2, "", (0, 0)) + txt(x0 + T + 30, cy + 4, "穴径 H", "b")
    o += txt(330, 110, "表示：D × T × H", "ttl") + txt(330, 134, "例　405 × 50 × 127（mm）", "")
    o += txt(330, 176, "周速 V（m/s）＝ π × D × n ÷ 60,000", "ttl") + txt(330, 200, "例　D＝405、n＝1,800 → 約 38m/s", "")
    o += txt(330, 230, "砥石が減ると、同じ回転数では周速が下がる", "sm")
    return figure(640, 290, "砥石の寸法の表し方と周速", o,
                  "砥石の大きさは外径 D × 厚さ T × 穴径 H（mm）で書く。周速は外径と回転数で決まり、一般のビトリファイド砥石は 33〜45m/s が目安。砥石に書かれた最高使用周速度を超えて使わない。")
