# -*- coding: utf-8 -*-
"""Explanatory figures, part E (2026-12-23): the saddle and the ram, hobbing, tooth thickness, equipment specifications (handbook_u.py).
Dimensions on the figures are made-up examples. Rules: gx2d.py (one view per figure, the view named on it, blue = motion / good, vermilion = trouble)."""
import math
from gtk import *

FIGS = {}
def add(slug, sec):
    def deco(f): FIGS[(slug, sec)] = f; return f
    return deco

# ================================================================ the saddle
def dc_front(ox=0, hi="saddle", labels=True):
    """a double-column machining centre from the front, 520 wide: hi = saddle / ram"""
    X = lambda v: v + ox
    o = shadow(X(250), 318, 220, 8)
    o += rect(X(96), 280, 308, 34, "x-pt", 3)                                                     # bed
    o += rect(X(60), 70, 48, 244, "x-pt", 3) + rect(X(392), 70, 48, 244, "x-pt", 3)               # columns
    o += rect(X(60), 48, 380, 28, "x-pt", 3)                                                      # top beam
    o += rect(X(130), 256, 240, 24, "x-dkv", 2)                                                   # table
    for k in range(6): o += rect(X(148 + k * 38), 257, 16, 4, "x-bore")
    o += rect(X(196), 222, 130, 34, "x-fr", 1) + line(X(196), 222, X(326), 222, "x-mfe")          # work
    o += rect(X(70), 104, 360, 56, "x-pt", 3)                                                     # cross rail
    for y in (112, 146): o += rect(X(74), y, 352, 7, "x-st", 1)                                   # its two guide rails
    o += rect(X(78), 128, 344, 6, "x-st", 1)                                                      # ball screw
    o += rect(X(214), 94, 84, 82, "x-pt", 4)                                                      # saddle
    for (x, y) in ((221, 101), (291, 101), (221, 169), (291, 169)): o += circ(X(x), y, 2.4, "x-bore")
    o += rect(X(238), 34, 36, 166, "x-stv", 2)                                                    # ram
    o += rect(X(233), 100, 46, 11, "x-dkv", 1.5) + rect(X(233), 159, 46, 11, "x-dkv", 1.5)        # straps of the saddle over the ram
    o += rect(X(242), 200, 28, 8, "x-dkv", 1) + rect(X(250), 208, 12, 14, "x-tlv")
    o += hi_rect(X(214), 94, 84, 82) if hi == "saddle" else hi_rect(X(238), 34, 36, 166)
    o += arrow2(X(150), 88, X(206), 88) + txt(X(146), 92, "Y", "acc", "end")
    o += arrow2(X(312), 184, X(312), 214) + txt(X(320), 204, "Z", "acc")
    return o

@add("saddle", "s-what")
def fig_saddle_front():
    o = view(20, 22, "門形マシニングセンタを正面から見た図") + dc_front(0, "saddle")
    o += callout(410, 132, 462, 132, "クロスレール", "start") + txt(466, 154, "左右のコラムに渡した横けた", "sm")
    o += callout(292, 120, 462, 84, "サドル", "start", "acc") + txt(466, 106, "ラムを抱えて左右（Y）に動く台", "sm")
    o += callout(270, 60, 462, 36, "ラム", "start") + txt(466, 58, "主軸を収めた角柱。上下（Z）に動く", "sm")
    o += callout(256, 216, 462, 196, "主軸・工具", "start") + callout(424, 250, 462, 236, "コラム", "start") + callout(360, 268, 462, 268, "テーブル（前後＝X）", "start")
    return figure(700, 334, "門形マシニングセンタのサドルの位置", o,
                  "サドル（青い枠）は、クロスレールの前面にあって、ラムを抱えたまま左右に動く台。横に走るための案内面と、ラムを上下に滑らせるための案内面の、両方を持っている。")

def saddle_section():
    o = view(20, 22, "サドルの高さで水平に切った断面（上から見た図）")
    # cross rail (hollow casting) at the back
    o += rect(40, 50, 440, 74, "x-cut", 3) + rect(72, 66, 170, 40, "x-pt", 4) + rect(278, 66, 170, 40, "x-pt", 4)
    o += rect(40, 124, 440, 12, "x-st", 1)                                         # hardened guide rail, runs left-right
    # saddle body: a frame around the ram
    o += f'<path class="x-cut" fill-rule="evenodd" d="M130 142H390V310H130Z M196 168H324V296H196Z"/>'
    for x in (150, 350): o += rect(x - 4, 136, 28, 6, "x-tl", 1)                    # carriages / sliding pads on the rail
    # ram: a square tube with the spindle in it
    o += f'<path class="x-side" fill-rule="evenodd" d="M206 178H314V286H206Z M224 196H296V268H224Z"/>'
    o += circ(260, 232, 27, "x-ste") + circ(260, 232, 11, "x-dk")
    # guides of the ram: pads in the gap, one side adjustable (gib)
    for a in (rect(218, 168, 22, 10, "x-tl", 1), rect(280, 168, 22, 10, "x-tl", 1), rect(218, 286, 22, 10, "x-tl", 1), rect(280, 286, 22, 10, "x-tl", 1),
              rect(196, 190, 10, 22, "x-tl", 1), rect(196, 252, 10, 22, "x-tl", 1)): o += a
    o += poly([(314, 188), (324, 188), (324, 276), (314, 276)], "x-hi") + rect(315, 190, 8, 84, "x-ngf", 1)
    o += arrow2(60, 160, 118, 160) + txt(60, 180, "左右（Y）", "acc")
    return o

@add("saddle", "s-hold")
def fig_saddle_section():
    o = saddle_section()
    o += callout(440, 90, 520, 74, "クロスレール（中空の鋳物）") + callout(470, 130, 520, 108, "Yの案内面")
    o += callout(374, 160, 520, 150, "サドル", "start", "acc") + callout(300, 188, 520, 190, "ラム（中に主軸）")
    o += callout(319, 232, 520, 232, "ギブ（すき間を詰める板）", "start", "ngt") + callout(291, 291, 520, 274, "Zの案内（すべり・ころがり）")
    return figure(700, 326, "サドルがラムを抱える断面", o,
                  "サドルはクロスレールの案内面に乗り、四角いラムを四方から案内で囲む。片側に、すき間を詰めるギブ（くさび形の板）や予圧の調整がある。ここが緩むと、ラムは傾き、下ろすほど工具の先が大きくずれる。")

@add("saddle", "s-over")
def fig_ram_overhang():
    o = view(20, 22, "正面から見た図（傾きは誇張）")
    def one(x, drop, title, d, cls):
        q = txt(x, 48, title, "b", "middle")
        q += rect(x - 105, 74, 210, 46, "x-pt", 3) + rect(x - 105, 80, 210, 6, "x-st", 1) + rect(x - 105, 108, 210, 6, "x-st", 1)
        q += rect(x - 44, 64, 88, 74, "x-pt", 4)
        a = math.radians(-2.2)
        R = lambda px, py: (x + (px - x) * math.cos(a) - (py - 100) * math.sin(a), 100 + (px - x) * math.sin(a) + (py - 100) * math.cos(a))
        yb = 150 + drop
        q += poly([R(x - 17, 58), R(x + 17, 58), R(x + 17, yb), R(x - 17, yb)], "x-stv")
        q += poly([R(x - 6, yb), R(x + 6, yb), R(x + 6, yb + 20), R(x - 6, yb + 20)], "x-tlv")
        tip = R(x, yb + 20)
        q += line(x, 56, x, 318, "x-cl") + rect(x - 48, 66, 5, 70, "x-tl") + rect(x + 43, 66, 5, 70, "x-tl")
        q += line(tip[0], tip[1], tip[0], 312, "x-dn")
        q += arrow(x - 40, 304, x, 304, "x-arm", "x-ngf") + arrow(tip[0] + 40, 304, tip[0], 304, "x-arm", "x-ngf") + txt(tip[0] + 46, 308, d, "ngt")
        q += dim(x + 78, 138, x + 78, tip[1], "") + txt(x + 86, (138 + tip[1]) / 2 + 4, "突出し", "sm")
        return q
    o += one(170, 20, "短く使う", "小さい", "x-ok") + one(480, 120, "長く下ろす", "大きい", "x-ng")
    return figure(640, 330, "ラムの突出しと工具先端のずれ", o,
                  "サドルの中のすき間やたわみでラムがわずかに傾くと、工具の先のずれは突出しに比例して大きくなる。同じ機械でも、ラムを長く下ろした所では、加工面の段差やびびりが出やすい。")

@add("saddle", "s-where")
def fig_saddle_where():
    o = ""
    def cell(x, y, t, s):
        return rect(x, y, 306, 178, "x-dbg", 6) + txt(x + 14, y + 24, t, "b") + txt(x + 14, y + 166, s, "sm")
    # vertical machining centre, side view
    o += cell(8, 8, "立形マシニングセンタ（横から）", "ベッドとテーブルの間で前後（Y）に動く")
    o += rect(60, 138, 200, 18, "x-pt", 2) + rect(196, 44, 44, 94, "x-pt", 2) + rect(120, 54, 76, 34, "x-pt", 3) + rect(140, 88, 14, 14, "x-dkv") + rect(144, 102, 6, 10, "x-tlv")
    o += rect(78, 122, 112, 16, "x-pt", 1) + hi_rect(78, 122, 112, 16) + rect(66, 112, 136, 10, "x-dkv", 1)
    o += arrow2(24, 130, 62, 130)
    # lathe, front view
    o += cell(326, 8, "旋盤（正面から）", "往復台とも呼ぶ。主軸と平行（Z）に動く")
    o += rect(350, 132, 262, 16, "x-pt", 2) + rect(350, 52, 56, 80, "x-pt", 3) + rect(406, 66, 14, 48, "x-dk", 2) + rect(420, 80, 116, 20, "x-st") + rect(566, 70, 42, 62, "x-pt", 3) + poly([(536, 90), (550, 83), (566, 83), (566, 97), (550, 97)], "x-st")
    o += rect(462, 118, 66, 14, "x-pt", 1) + hi_rect(462, 118, 66, 14) + rect(480, 102, 30, 16, "x-dk", 2)
    o += arrow2(426, 126, 456, 126) + arrow2(536, 126, 560, 126)
    # surface grinder, side view
    o += cell(8, 196, "平面研削盤（横から）", "テーブルを載せて前後に動く機種が多い")
    o += rect(60, 328, 200, 16, "x-pt", 2) + rect(212, 226, 40, 102, "x-pt", 2) + rect(118, 236, 94, 28, "x-pt", 3) + wheel(150, 272, 12, 44, False)
    o += rect(84, 310, 116, 18, "x-pt", 1) + hi_rect(84, 310, 116, 18) + rect(70, 298, 126, 12, "x-dkv", 1)
    o += arrow2(24, 319, 68, 319)
    # vertical turning lathe, front view
    o += cell(326, 196, "立形旋盤（正面から）", "ラムを抱えて半径方向（X）に動く")
    o += rect(396, 226, 26, 118, "x-pt", 2) + rect(568, 226, 26, 118, "x-pt", 2) + rect(396, 240, 198, 26, "x-pt", 2) + rect(400, 246, 190, 4, "x-st") + rect(400, 257, 190, 4, "x-st")
    o += rect(440, 328, 110, 16, "x-dk", 2) + rect(462, 312, 66, 16, "x-fr", 1)
    o += rect(500, 232, 38, 42, "x-pt", 2) + hi_rect(500, 232, 38, 42) + rect(511, 216, 16, 82, "x-stv", 1) + tool_turn(516, 306, 0, .3)
    o += arrow2(454, 228, 494, 228)
    return figure(640, 382, "機種ごとのサドルの位置", o,
                  "青い枠がサドル。立形マシニングセンタと平面研削盤ではテーブルの下、旋盤ではベッドの上、門形マシニングセンタと立形旋盤ではクロスレールの前にある。どれも「直角な2方向の動きを重ねるために、間に入る台」である。")

# ================================================================ hobbing
def hob_side(cx, cy, L, D, m=9, cls="x-tl"):
    """a hob with its axis left-right: hubs, thread (slanted rows of teeth), gash lines"""
    r = D / 2; o = rect(cx - L / 2 - 14, cy - r * .55, L + 28, r * 1.1, cls, 2) + rect(cx - L / 2, cy - r + m, L, 2 * (r - m), cls)
    n = int(L // (m * 2.4)); p = L / n
    for i in range(n):
        x = cx - L / 2 + p * (i + .5)
        for s, sh in ((-1, 0), (1, p / 2)):
            a = x + sh * .5 - p / 4 * .5
            o += poly([(a - p * .34, cy + s * (r - m)), (a - p * .16, cy + s * r), (a + p * .16, cy + s * r), (a + p * .34, cy + s * (r - m))], cls)
        o += line(x - p * .16, cy - r + m, x + p * .3, cy + r - m, "x-fl")
    return o

@add("hobbing", "h-move")
def fig_hob_move():
    o = view(20, 22, "真上から見た図（ホブの軸は、ほぼ水平）")
    cx, cy, m, z = 210, 250, 8.4, 30
    o += poly(gear(cx, cy, m, z, 20, math.pi / 2 * 3), "x-fr") + circ(cx, cy, 34, "x-dk") + circ(cx, cy, 20, "x-ste")
    o += circ(cx, cy, m * z / 2, "x-hid")
    top = cy - m * z / 2 - m
    o += hob_side(cx, top - 30 + m * 2, 190, 66, 13)
    o += rect(cx + 109, top - 30 + m * 2 - 9, 60, 18, "x-st") + rect(cx - 169, top - 30 + m * 2 - 9, 60, 18, "x-st")
    hy = top - 30 + m * 2
    o += rot_axis_h(cx + 150, hy, 18) + rot(cx, cy, 72, 72, 150, 30)
    o += arrow(cx - 186, hy - 46, cx - 186, hy + 8) + txt(cx - 178, hy - 34, "切込み", "acc")
    x0 = 420
    o += txt(x0, 92, "ホブ", "b") + txt(x0, 112, "ねじの形に刃を並べた工具", "sm")
    o += txt(x0, 150, "かみ合いの比", "b") + txt(x0, 172, "1条のホブが1回転すると、", "") + txt(x0, 192, "歯車は1歯ぶん回る", "acc")
    o += txt(x0, 232, "送り", "b") + txt(x0, 254, "回りながら、ホブは歯幅の方向", "") + txt(x0, 274, "（紙面の手前から奥）へ進む", "")
    o += txt(x0, 320, "ホブの1刃は歯みぞの一部だけを削る。", "sm") + txt(x0, 338, "刃の跡が重なって歯形になる", "sm")
    return figure(640, 392, "ホブ切りの動き", o,
                  "ホブと歯車は、ウォームとウォームホイールのように、決まった比で回り続ける。割り出して止まる動きがないので、連続して削れる。はすば歯車では、送りに合わせて歯車の回転を少しだけ足し引きして、歯すじをねじる。")

@add("hobbing", "h-time")
def fig_hob_time():
    o = view(20, 22, "ホブの軸の方向から見た図")
    gx, y0, y1, h = 330, 150, 262, 26                         # tooth tip line x=gx, gear face from y0 to y1
    o += rect(gx, y0, 150, y1 - y0, "x-fr") + rect(gx, y0, h, y1 - y0, "x-side")
    o += txt(gx + 92, (y0 + y1) / 2 + 4, "歯車", "b on", "middle") + line(gx + h, y0, gx + h, y1, "x-hid")
    R = 78; E = math.sqrt(h * (2 * R - h)); cx = gx + h - R
    ya, yb = y1 + E, y0 - 12
    for y, c in ((ya, "x-tl"), (yb, "x-hid")): o += circ(cx, y, R, c)
    for k in range(12):
        a = 2 * math.pi * k / 12
        o += line(cx + (R - 22) * math.cos(a), ya + (R - 22) * math.sin(a), cx + R * math.cos(a), ya + R * math.sin(a), "x-fl")
    o += circ(cx, ya, 26, "x-dk") + txt(cx, ya + 48, "はじめ", "sm on", "middle") + txt(cx, yb - 14, "終わり", "sm", "middle")
    o += arrow(cx - R - 24, ya, cx - R - 24, yb) + txt(cx - R - 32, (ya + yb) / 2, "送り", "acc", "end")
    X = 520
    for y in (ya, y1, y0, yb): o += line(cx if y in (ya, yb) else gx + 150, y, X + 12, y, "x-dn")
    o += dim(X, ya, X, y1, "") + txt(X + 10, (ya + y1) / 2 + 4, "食付き E", "acc")
    o += dim(X, y1, X, y0, "") + txt(X + 10, (y0 + y1) / 2 + 4, "歯幅 b")
    o += dim(X + 60, y0, X + 60, yb, "") + txt(X + 72, (y0 + yb) / 2 + 4, "抜け U")
    return figure(640, 422, "ホブが送られる長さ", o,
                  "ホブは丸いので、歯幅の手前から削り始める。この食付きの長さ E は、ホブの径と歯たけで決まり、薄い歯車では歯幅より長いこともある。加工時間は、E＋b＋U の長さで計算する。")

@add("hobbing", "h-dry")
def fig_hob_dry():
    o = view(20, 22, "横から見た図")
    def one(x, ok):
        q = txt(x + 140, 48, "切りくずがすぐ落ちて外へ出る" if ok else "切りくずが機械の中にたまる", "b" if ok else "ngt", "middle")
        q += rect(x + 206, 74, 60, 210, "x-pt", 3) + rect(x + 170, 116, 36, 60, "x-pt", 3)          # column, hob head
        q += circ(x + 156, 146, 24, "x-tl") + circ(x + 156, 146, 7, "x-dk")
        q += rect(x + 60, 122, 68, 42, "x-fr", 1) + rect(x + 126, 122, 7, 42, "x-side") + rect(x + 86, 96, 16, 26, "x-dkv") + rect(x + 74, 164, 40, 20, "x-dkv")
        if ok:
            q += rect(x + 60, 184, 68, 30, "x-pt", 2) + poly([(x + 60, 214), (x + 206, 214), (x + 206, 284), (x + 170, 284), (x + 60, 226)], "x-pt")
            q += rect(x + 128, 262, 78, 22, "x-dk", 3)
            for i in range(9): q += rect(x + 138 + (i * 7) % 20, 178 + i * 9, 6, 2.4, "x-ngf")
            q += arrow(x + 176, 190, x + 172, 252) + txt(x + 168, 306, "コンベヤ・吸引で外へ", "acc", "middle")
        else:
            q += rect(x + 40, 184, 166, 100, "x-pt", 2)
            pts = [(x + 100, 184), (x + 116, 172), (x + 134, 168), (x + 160, 166), (x + 184, 172), (x + 204, 184)]
            q += poly(pts, "x-ngf")
            for i in range(14): q += rect(x + 112 + (i * 17) % 82, 172 + (i * 5) % 10, 7, 2.2, "x-ngf")
            q += arrow(x + 140, 196, x + 140, 240, "x-arm", "x-ngf") + txt(x + 124, 262, "熱が伝わる", "ngt", "middle")
        return q
    o += one(20, False) + one(340, True)
    return figure(640, 322, "乾式ホブ切りの切りくずの落ち方", o,
                  "乾式では、切削の熱の多くを切りくずが持っている。赤くはなくても数百℃の切りくずが機械の上に積もると、テーブルやベッドが少しずつ伸びて歯厚が変わる。真下に落として、すぐ外へ出す構造かどうかを見る。")

@add("hobbing", "h-clamp")
def fig_hob_clamp():
    o = view(20, 22, "軸に沿った断面")
    def one(x, ok):
        w = 118 if ok else 58
        q = txt(x, 50, "歯底の近くまで支える" if ok else "支えが小さい", "b" if ok else "ngt", "middle")
        q += rect(x - 18, 70, 36, 214, "x-stv", 2)                                                # arbor
        for s in (-1, 1):
            q += rect(x + (18 if s > 0 else -88), 150, 70, 40, "x-cut")                           # gear web + rim
            q += rect(x + (76 if s > 0 else -88), 150, 12, 40, "x-side")
        q += rect(x - w / 2 - 6, 190, w + 12, 26, "x-dkv", 2) + rect(x - w / 2, 126, w, 24, "x-dkv", 2)  # seat, clamp ring
        q += poly([(x - 22, 70), (x + 22, 70), (x + 14, 126), (x - 14, 126)], "x-stv")
        q += arrow(x, 62, x, 100) if ok else arrow(x, 62, x, 100)
        q += circ(x + 118, 168, 26, "x-tl") + circ(x + 118, 168, 8, "x-dk")
        if ok: q += line(x - w / 2, 190, x + w / 2, 190, "x-mfe")
        else:
            q += pline([(x + 40, 196), (x + 60, 202), (x + 88, 210)], "x-ng") + arrow(x + 82, 236, x + 82, 206, "x-arm", "x-ngf") + txt(x + 82, 252, "縁が揺れる", "ngt", "middle")
        q += line(x, 64, x, 292, "x-cl")
        return q
    o += one(150, False) + one(450, True)
    return figure(640, 304, "ホブ切りの工作物の押さえ方", o,
                  "削る力は歯のある外周にかかる。端面を受ける座と、上から押さえるリングが小さいと、外周がたわんで揺れ、歯すじの誤差・びびり・刃の欠けになる。ホブと当たらない範囲で、歯底の近くまで大きく支える。")

@add("hobbing", "h-shift")
def fig_hob_shift():
    o = view(20, 22, "ホブを横から見た図")
    o += hob_side(300, 110, 400, 80, 13)
    for i, x in enumerate((130, 190, 250, 310, 370, 430)):
        o += rect(x, 168, 48, 16, "x-okf" if i else "x-ngf", 2)
    o += txt(154, 202, "1個目の位置", "sm", "middle") + arrow(184, 218, 478, 218) + txt(330, 238, "数個ごとに、少しずつずらす（シフト）", "acc", "middle")
    def wear(y, t, f, cls, c2):
        q = txt(60, y - 52, t, "b" if c2 == "acc" else "ngt") + line(100, y, 500, y, "x-dim")
        for i in range(26):
            hh = f(i / 25); q += rect(102 + i * 15.3, y - hh, 11, hh, cls, 1)
        return q
    o += wear(340, "ずらさない：同じ刃だけが減る", lambda t: 42 * math.exp(-((t - .18) / .07) ** 2) + 1.5, "x-ngf", "ngt")
    o += wear(424, "ずらす：全体が同じように減る", lambda t: 15 if .05 < t < .95 else 6, "x-okf", "acc")
    o += txt(506, 344, "摩耗", "sm") + txt(506, 428, "摩耗", "sm")
    return figure(640, 442, "ホブシフトと刃の摩耗", o,
                  "ホブの中で実際に削っているのは、かみ合っている部分の刃だけである。工作物を何個か削るごとにホブを軸の方向へずらすと、摩耗が長さ全体に広がり、1回の研ぎ直しまでに削れる数が増える。")

@add("hobbing", "h-load")
def fig_hob_load():
    o = view(20, 22, "1個あたりの時間（目安の例：加工45秒の歯車）")
    rows = [("人の手", [(45, "x-fr", "加工 45秒"), (20, "x-ngf", "20")]), ("ロボット", [(45, "x-fr", "加工 45秒"), (12, "x-ngf", "12")]),
            ("ガントリー", [(45, "x-fr", "加工 45秒"), (8, "x-ngf", "8")]), ("旋回式", [(45, "x-fr", "加工 45秒"), (4, "x-ngf", "4")])]
    o += bars(110, 48, rows, 6.4, 30, 16)
    o += txt(110, 246, "朱：機械が削っていない時間（扉・着脱・クランプ・位置決め）", "sm")
    return figure(640, 262, "着脱の方法と、1個あたりの時間", o,
                  "加工時間が短い歯車ほど、着脱の時間の差が効く。秒数は機械・質量・搬送の距離で変わる。比べるときは「扉が開き始めてから、次の1個の切削が始まるまで」のように、同じ区切りで測る。")

# ================================================================ tooth thickness, hob drawing
M_, Z_ = 11.5, 24
def _w(k, m=M_, z=Z_): return m * math.cos(math.radians(20)) * ((k - .5) * math.pi + z * inv(math.radians(20)))

@add("gear-measurement", "t-span")
def fig_span():
    o = view(20, 22, "歯車の軸の方向から見た図")
    cx, cy, k = 250, 330, 3
    rb = M_ * Z_ / 2 * math.cos(math.radians(20)); w = _w(k)
    pts = gear(cx, cy, M_, Z_, 20, -math.pi / 2)
    o += '<clipPath id="gm-c"><rect x="60" y="100" width="380" height="180"/></clipPath><g clip-path="url(#gm-c)">' + poly(pts, "x-fr") + circ(cx, cy, rb, "x-hid") + "</g>"
    y = cy - rb
    for s in (-1, 1):
        x = cx + s * w / 2
        o += rect(x if s > 0 else x - 9, y - 26, 9, 52, "x-st", 1) + rect(x + 9 if s > 0 else x - 60, y - 7, 51, 14, "x-stv" if False else "x-st", 1)
        o += line(x, y - 30, x, 74, "x-dn")
        o += circ(x, y, 3, "x-ngf")
    o += line(cx - w / 2, y, cx + w / 2, y, "x-mfe")
    o += dim(cx - w / 2, 80, cx + w / 2, 80, "またぎ歯厚 W（3枚またぎ）", (0, -8), "acc")
    o += callout(cx + rb * math.sin(.62), cy - rb * math.cos(.62), 470, 236, "基礎円") + callout(cx + w / 2 + 6, y - 18, 470, 130, "歯厚マイクロメータの円板")
    o += txt(474, 152, "平らな面で、歯の両側を挟む", "sm") + callout(cx, y, 470, 184, "基礎円に接する線", "start", "acc")
    return figure(700, 292, "またぎ歯厚の測り方", o,
                  "平らな円板で歯を何枚かまたいで挟むと、測る線はいつも基礎円に接する。インボリュート曲線の性質で、挟む位置が少し回ってずれても値は変わらない。外径の誤差の影響も受けないので、機械の横で歯厚を測るのに向く。")

@add("gear-measurement", "t-pin")
def fig_pin():
    o = view(20, 22, "歯車の軸の方向から見た図")
    cx, cy, m, z = 190, 190, 13, 18
    al = math.radians(20); dp = 1.728 * m; r = m * z / 2; rb = r * math.cos(al)
    iv = inv(al) + dp / (z * m * math.cos(al)) - math.pi / (2 * z)
    a = .4
    for _ in range(60): a -= (inv(a) - iv) / (math.tan(a) ** 2)
    rm = rb / math.cos(a)
    o += poly(gear(cx, cy, m, z, 20, math.pi / z), "x-fr") + circ(cx, cy, 40, "x-dk") + circ(cx, cy, 26, "x-pt")
    for s in (-1, 1): o += circ(cx + s * rm, cy, dp / 2, "x-tl")
    for s in (-1, 1): o += rect(cx + s * (rm + dp / 2) if s > 0 else cx - rm - dp / 2 - 10, cy - 24, 10, 48, "x-st", 1)
    X = rm + dp / 2
    for s in (-1, 1): o += line(cx + s * X, cy + 28, cx + s * X, 350, "x-dn")
    o += dim(cx - X, 344, cx + X, 344, "オーバーピン寸法 dM", (0, 18), "acc")
    o += callout(cx + rm, cy - 4, 400, 90, "ピン（または玉）") + txt(404, 112, "歯みぞの両側の歯面に当たる太さを選ぶ", "sm") + txt(404, 130, "（モジュールの1.68〜1.9倍前後が目安）", "sm")
    o += txt(400, 190, "歯数が偶数：向かい合う2か所に入れる", "") + txt(400, 214, "歯数が奇数：いちばん遠い2か所に入れる", "")
    o += txt(400, 238, "（計算式が少し変わる）", "sm")
    return figure(640, 376, "オーバーピン寸法の測り方", o,
                  "向かい合う歯みぞにピンを入れ、その外側を測る。歯みぞが広い（歯が薄い）ほどピンが深く沈み、寸法が小さくなる。歯幅が狭くてまたげないはすば歯車や、歯数の少ない歯車で使う。ピンの径を必ず添えて書く。")

@add("gear-measurement", "t-err")
def fig_err():
    o = view(20, 22, "歯形の測定線図（まっすぐなほど良い）")
    P = [("ねらいどおり", lambda t: .12 * math.sin(9 * t), "x-ar", "acc", "ごく小さな波だけ"), ("片側へ傾く", lambda t: 1.1 * (t - .5), "x-arm", "ngt", "圧力角がずれている"),
         ("大きく波打つ", lambda t: .55 * math.sin(4.2 * math.pi * t), "x-arm", "ngt", "ホブの振れ・取付け")]
    for i, (t, f, c, tc, s) in enumerate(P):
        x = 110 + i * 205
        o += rect(x - 88, 46, 176, 190, "x-dbg", 6) + txt(x, 70, t, "b" if i == 0 else "ngt", "middle")
        o += line(x, 88, x, 196, "x-cl") + curve(lambda u: 0, 0, .001, lambda u: x, lambda v: 88)
        o += pline([(x + 34 * f(u / 60), 196 - 108 * u / 60) for u in range(61)], c)
        o += txt(x - 78, 96, "歯先", "sm") + txt(x - 78, 200, "歯元", "sm") + txt(x, 224, s, "sm", "middle")
    return figure(640, 250, "歯形の線図の形と原因", o,
                  "歯車測定機の歯形の線図は、理想のインボリュート曲線からのずれを横に引き伸ばして描く。傾きか、波か、一部だけの山かで、疑う所が変わる。1本の歯だけで決めず、90°おきの4枚と左右の歯面を並べて見る。")

@add("gear-measurement", "t-hob")
def fig_hob_dims():
    o = view(20, 22, "ホブを横から見た図")
    cx, cy = 280, 160
    o += hob_side(cx, cy, 260, 120, 17)
    for s in (-1, 1): o += line(cx - 170, cy + s * 20, cx + 170, cy + s * 20, "x-hid")
    o += cl(cx - 176, cy, cx + 176, cy)
    o += line(cx - 28.6, cy - 43, cx - 8.7, cy + 43, "x-mfe")
    o += dim(cx - 130, 252, cx + 130, 252, "刃のある長さ", (0, 18)) + line(cx - 130, 210, cx - 130, 258, "x-dn") + line(cx + 130, 210, cx + 130, 258, "x-dn")
    o += dim(cx - 144, 300, cx + 144, 300, "全長", (0, 18)) + line(cx - 144, 196, cx - 144, 306, "x-dn") + line(cx + 144, 196, cx + 144, 306, "x-dn")
    o += dim(80, cy - 60, 80, cy + 60, "") + txt(72, cy + 4, "外径", "", "end")
    for s in (-1, 1): o += line(76, cy + s * 60, cx - 130, cy + s * 60, "x-dn")
    o += callout(cx + 142, cy + 20, 480, 212, "穴（アーバの径・キー溝）") + callout(cx + 138, cy - 28, 480, 120, "ハブ：振れを見る基準の面") + callout(cx - 26, cy - 34, 480, 70, "進み角と、ねじの向き", "start", "acc")
    return figure(700, 330, "ホブの図面で見る寸法", o,
                  "ホブの図面では、刃の形（モジュール・圧力角・歯たけ）のほかに、機械に付くかを決める寸法（外径・全長・穴）と、取付けの角度を決める寸法（進み角・向き・条数）を見る。両端のハブは、取り付けたあとの振れを測る基準になる。")

# ================================================================ equipment specifications
@add("equipment-specification", "e-flow")
def fig_spec_flow():
    o = ""
    S = [("要求仕様書", "使う側が書く", "何を・何個・どの精度", "x-okf"), ("見積仕様書", "つくる側が書く", "この機械で、こう満たす", "x-pt"),
         ("打ち合わせの記録", "両者で残す", "変えた所と決めた日", "x-pt"), ("最終の仕様書", "両者が合意", "発注と検収の基準", "x-okf")]
    for i, (a, b, c, k) in enumerate(S):
        x = 12 + i * 158
        o += rect(x, 60, 140, 116, k, 8) + txt(x + 70, 88, a, "b", "middle") + txt(x + 70, 114, b, "sm", "middle") + txt(x + 70, 150, c, "sm", "middle")
        if i < 3: o += arrow(x + 141, 118, x + 156, 118)
    o += pline([(560, 182), (560, 214), (86, 214), (86, 186)], "x-hid") + head(86, 182, -math.pi / 2, "x-dh") + txt(320, 232, "検収では、最初に書いた数字に戻って確かめる", "acc", "middle")
    o += view(20, 30, "仕様の書類の流れ")
    return figure(640, 246, "設備の仕様の書類の流れ", o, "要求仕様書は、見積りを取るためだけの紙ではない。設計・検収・増設のときまで、同じ数字に戻れるようにするための基準である。途中で変えた所は、版と日付を付けて残す。")

@add("equipment-specification", "e-cycle")
def fig_spec_cycle():
    o = view(20, 22, "1個つくる間の時間（例）")
    segs = [(6, "x-pt", "着脱"), (4, "x-pt", "扉"), (52, "x-fr", "切削"), (8, "x-pt", "位置決め"), (4, "x-pt", "扉"), (6, "x-pt", "搬送")]
    x, s, y = 40, 7, 84
    xs = [x]
    for v, c, t in segs:
        o += rect(x, y, v * s, 44, c, 2) + txt(x + v * s / 2, y + 27, t if v > 5 else "", "sm on" if c == "x-fr" else "sm", "middle"); x += v * s; xs.append(x)
    o += txt(xs[1] + 14, y - 8, "扉", "sm", "middle") + txt(xs[4] + 14, y - 8, "扉", "sm", "middle")
    o += dim(xs[2], 158, xs[3], 158, "切削時間 52秒", (0, 18)) + dim(xs[1], 200, xs[5], 200, "機械の時間 68秒", (0, 18)) + dim(xs[0], 242, xs[6], 242, "1個のサイクルタイム 80秒", (0, 18), "acc")
    for i, yy in ((2, 164), (3, 164), (1, 206), (5, 206), (0, 248), (6, 248)): o += line(xs[i], y + 46, xs[i], yy, "x-dn")
    return figure(640, 274, "サイクルタイムの区切り方", o, "「サイクルタイム」とだけ書くと、切削時間・機械の時間・着脱まで含めた時間のどれでも読める。例では52秒と80秒で、必要な台数が1.5倍も変わる。どこからどこまでかを、図か文で書く。")

@add("equipment-specification", "e-scope")
def fig_spec_scope():
    o = view(20, 22, "上から見た配置（例）")
    o += rect(150, 56, 340, 190, "x-hi", 10) + txt(320, 48, "見積りの範囲", "acc", "middle")
    o += rect(280, 90, 140, 90, "x-pt", 5) + txt(350, 138, "工作機械", "b", "middle") + rect(280, 196, 140, 30, "x-pt", 4) + txt(350, 215, "ローダ", "sm", "middle")
    o += rect(166, 98, 100, 40, "x-pt", 4) + txt(216, 122, "チップコンベヤ", "sm", "middle")
    o += rect(20, 194, 112, 34, "x-dbg", 4) + txt(76, 215, "前の工程", "sm", "middle") + rect(510, 194, 112, 34, "x-dbg", 4) + txt(566, 215, "次の工程", "sm", "middle")
    o += arrow(134, 211, 276, 211) + arrow(424, 211, 506, 211)
    o += rect(20, 98, 96, 40, "x-dbg", 4) + txt(68, 122, "切りくず箱", "sm", "middle") + line(116, 118, 166, 118, "x-hid")
    o += pline([(566, 84), (566, 110), (420, 110)], "x-ng") + txt(566, 76, "電源・エア", "ngt", "middle")
    for x, y in ((150, 211), (490, 211), (150, 118), (490, 110)): o += circ(x, y, 6, "x-ngf")
    return figure(640, 262, "見積りの範囲と境目", o, "もめるのは機械の中ではなく、範囲の境目（朱の点）である。電源は盤の一次側までか、コンベヤの受け渡しの高さは、切りくず箱はどちらが用意するか、信号の線はどちらが引くか。境目の数だけ、担当を1行ずつ書く。")
