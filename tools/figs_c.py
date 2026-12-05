# -*- coding: utf-8 -*-
"""Explanatory figures, part C (2026-12-04): forming, GD&T, measurement, gears, ultra-precision, MQL.
Same rules as figs_a.py: one view per figure, the view named on it, no company or product names."""
import math
from gx2d import *

FIGS = {}
def add(slug, sec):
    def deco(f): FIGS[(slug, sec)] = f; return f
    return deco

def gear_pts(cx, cy, z, r, h, internal=False, phase=0, n=6):
    """a simple gear outline: z teeth on pitch radius r, tooth height h (trapezoid teeth)"""
    pts = []
    for k in range(z):
        a = 2 * math.pi * k / z + phase
        p = 2 * math.pi / z
        ro, ri = (r - h / 2, r + h / 2) if internal else (r + h / 2, r - h / 2)
        for f, rr in ((0, ri), (.18, ri), (.32, ro), (.68, ro), (.82, ri)):
            pts.append((cx + rr * math.cos(a + f * p), cy + rr * math.sin(a + f * p)))
    return pts

# ================================================================ shearing
@add("shearing", "s-clearance")
def fig_clearance():
    o = view(20, 22, "断面（パンチとダイで板を抜く）")
    t, c = 40, 10
    o += rect(170, 40, 150, 110, "x-dk", 2) + txt(162, 62, "パンチ", "sm", "end")
    o += rect(60, 190, 110, 90, "x-dk", 2) + rect(330, 190, 260, 90, "x-dk", 2) + callout(570, 250, 620, 250, "ダイ", "start", "sm")
    o += rect(40, 150, 570, t, "x-st")
    o += pline([(320, 150), (325, 170), (330, 190)], "x-ng")
    o += line(320, 150, 320, 160, "x-mfe") + line(330, 180, 330, 190, "x-mfe")
    o += callout(325, 172, 400, 128, "クリアランス c（片側、誇張）", "start", "acc")
    o += dim(612, 150, 612, 190, "", (0, 0)) + txt(606, 174, "t", "b on", "end")
    o += arrow(245, 18, 245, 36)
    o += txt(330, 312, "割れが上下の刃先から走り、真ん中で出合うと切り口がきれい", "sm", "middle")
    o += txt(470, 56, "軟鋼：板厚の 5〜10%", "b") + txt(470, 76, "ステンレス・高張力鋼：8〜15%", "sm") + txt(470, 94, "アルミ：4〜8%（目安）", "sm")
    return figure(760, 330, "クリアランス", o,
                  "パンチとダイの刃先のすき間（片側）がクリアランスで、板厚に対する % で表す。上下の刃先から走った割れ（赤）が真ん中で出合うと切り口がきれいになる。小さすぎると割れが出合わず二次せん断、大きすぎるとだれ・バリが大きくなる。数値は目安で、試し抜きで合わせる。")

@add("shearing", "s-edge")
def fig_edge():
    o = view(20, 22, "抜いた板の切り口（断面、拡大）")
    x0, y0, t = 120, 70, 200
    o += poly([(x0 - 80, y0), (x0 - 2, y0), (x0 + 6, y0 + 8), (x0 + 12, y0 + 30), (x0 + 12, y0 + 110), (x0 + 30, y0 + t - 10), (x0 + 34, y0 + t + 14), (x0 + 26, y0 + t), (x0 - 80, y0 + t)], "x-st")
    zones = [(y0, y0 + 30, "だれ", "刃が入る前に引き込まれて丸くなる"),
             (y0 + 30, y0 + 110, "せん断面", "刃で削り取られた、光った面"),
             (y0 + 110, y0 + t, "破断面", "割れが走って切れた、ざらついた面"),
             (y0 + t, y0 + t + 14, "かえり（バリ）", "破断がずれて残った突起")]
    for i, (a, b, n, d) in enumerate(zones):
        X = 260
        o += line(x0 + 40, a, X - 10, a, "x-gh") if i else ""
        o += txt(X, (a + b) / 2 + (0 if i < 3 else 8), n, "ttl") + txt(X + 110, (a + b) / 2 + (0 if i < 3 else 8), d, "sm")
    o += line(x0 + 12, y0 + 30, x0 + 12, y0 + 110, "x-mfe")
    o += pline([(x0 + 12, y0 + 110), (x0 + 18, y0 + 130), (x0 + 22, y0 + 150), (x0 + 28, y0 + 175), (x0 + 30, y0 + t - 10)], "x-ng")
    return figure(700, 300, "切り口の4つの部分", o,
                  "抜いた板の切り口は、上から だれ・せん断面（青）・破断面（赤）・かえり（バリ）の4つに分かれる。クリアランスが小さいほどせん断面が広く、大きいほど破断面とだれが広くなる。刃先が摩耗するとバリが高くなる。")

# ================================================================ bending
@add("bending", "b-types")
def fig_bendtypes():
    o = view(20, 22, "断面（4つの曲げ方）")
    def panel(x0, title, kind):
        o = txt(x0 + 80, 52, title, "ttl", "middle")
        cx = x0 + 80
        if kind == "air":
            o += poly([(cx - 70, 200), (cx - 26, 200), (cx, 236), (cx + 26, 200), (cx + 70, 200), (cx + 70, 260), (cx - 70, 260)], "x-dk")
            o += poly([(cx - 10, 90), (cx + 10, 90), (cx + 10, 180), (cx, 196), (cx - 10, 180)], "x-pt")
            o += pline([(cx - 74, 170), (cx - 26, 200), (cx, 212), (cx + 26, 200), (cx + 74, 170)], "x-mfe")
            o += txt(cx, 284, "途中まで押す", "sm", "middle") + txt(cx, 302, "1つの型で角度を変える", "sm", "middle")
        elif kind == "bottom":
            o += poly([(cx - 70, 200), (cx - 40, 200), (cx, 240), (cx + 40, 200), (cx + 70, 200), (cx + 70, 260), (cx - 70, 260)], "x-dk")
            o += poly([(cx - 30, 90), (cx + 30, 90), (cx + 30, 196), (cx, 232), (cx - 30, 196)], "x-pt")
            o += pline([(cx - 74, 166), (cx, 238), (cx + 74, 166)], "x-mfe")
            o += txt(cx, 284, "底まで押し付ける", "sm", "middle") + txt(cx, 302, "角度が安定", "sm", "middle")
        elif kind == "wipe":
            o += rect(cx - 70, 180, 80, 80, "x-dk") + rect(cx - 70, 120, 70, 50, "x-pt") + txt(cx - 35, 150, "押さえ", "sm", "middle")
            o += rect(cx + 18, 100, 34, 90, "x-pt")
            o += pline([(cx - 70, 175), (cx + 12, 175), (cx + 14, 240)], "x-mfe")
            o += arrow(cx + 35, 196, cx + 35, 236)
            o += txt(cx, 284, "押さえて片側を", "sm", "middle") + txt(cx, 302, "曲げ下ろす", "sm", "middle")
        else:
            for px, py in ((cx - 46, 220), (cx + 46, 220), (cx, 150)):
                o += circ(px, py, 22, "x-ste") + circ(px, py, 4, "x-ld")
            o += path(f"M{cx - 76} 214 A110 110 0 0 1 {cx + 76} 214", "x-mfe")
            o += txt(cx, 284, "3本のローラで", "sm", "middle") + txt(cx, 302, "丸く曲げる", "sm", "middle")
        return o
    for i, (t, k) in enumerate([("エアベンド（V曲げ）", "air"), ("ボトミング", "bottom"), ("L曲げ", "wipe"), ("ロール曲げ", "roll")]):
        o += panel(10 + i * 176, t, k)
    return figure(720, 316, "曲げの方法", o,
                  "エアベンドはパンチを途中まで押し込み、3点で曲げる。1つの型でいろいろな角度にでき、今の主流。ボトミングは型の底まで押し付けて角度を安定させる（大きな力が要る）。L曲げは板を押さえて片側を曲げ下ろす。ロール曲げは3本のローラで円筒や大きなRに曲げる。青が板。")

@add("bending", "b-spring")
def fig_springback():
    o = view(20, 22, "断面（曲げた板）")
    cx, cy = 300, 230
    def vee(half, cls):
        a = math.radians(half)
        L = 190
        return pline([(cx - L * math.sin(a), cy - L * math.cos(a)), (cx, cy), (cx + L * math.sin(a), cy - L * math.cos(a))], cls)
    o += vee(42, "x-gh") + vee(47, "x-mfe")
    o += txt(cx - 150, cy - 160, "押している間（点線）", "sm", "end")
    o += txt(cx + 150, cy - 128, "力を抜くと開く（青）", "acc")
    a1, a2 = math.radians(42), math.radians(47)
    o += path(f"M{cx + 150 * math.sin(a1):.1f} {cy - 150 * math.cos(a1):.1f} A150 150 0 0 1 {cx + 150 * math.sin(a2):.1f} {cy - 150 * math.cos(a2):.1f}", "x-arm")
    o += txt(cx + 150 * math.sin(a2) + 10, cy - 150 * math.cos(a2) + 20, "戻り（スプリングバック）", "ngt")
    o += txt(320, 278, "大きくなる：引張強さが高い・板が薄い・曲げ半径が大きい", "sm", "middle")
    return figure(640, 294, "スプリングバック", o,
                  "曲げた板は、力を抜くと弾性の分だけ少し開く（スプリングバック）。軟鋼のエアベンドで 1〜3° 前後、ステンレス・高張力鋼はそれ以上が目安。戻る分だけ深く曲げる、ボトミングにする、角度を測って自動で補正するプレスブレーキを使う、で合わせる。")

@add("bending", "b-flat")
def fig_flat():
    o = view(20, 22, "断面（90° に曲げた板）")
    cx, cy, ri, t, K = 200, 220, 34, 26, .42
    ro, rn = ri + t, ri + K * t
    def arc(r): return [(cx - r * math.cos(math.radians(a)) + 0, cy - r * math.sin(math.radians(a))) for a in range(0, 91, 5)]
    # outer path: from long horizontal leg to vertical leg
    inner = [(cx + 300, cy + ri), ]
    pts = [(cx + 300, cy + ro)] + [(cx - ro * math.sin(math.radians(a)), cy + ro * math.cos(math.radians(a))) for a in range(0, 91, 5)] + [(cx - ro, cy - 150)]
    pts += [(cx - ri, cy - 150)] + [(cx - ri * math.sin(math.radians(a)), cy + ri * math.cos(math.radians(a))) for a in range(90, -1, -5)] + [(cx + 300, cy + ri)]
    o += poly(pts, "x-st")
    neu = [(cx + 300, cy + rn)] + [(cx - rn * math.sin(math.radians(a)), cy + rn * math.cos(math.radians(a))) for a in range(0, 91, 5)] + [(cx - rn, cy - 150)]
    o += pline(neu, "x-ar")
    o += callout(cx + 200, cy + rn, 440, 100, "中立軸（伸びも縮みもしない）", "start", "acc")
    o += line(cx, cy, cx - ri * .7, cy + ri * .7, "x-dim") + txt(cx + 6, cy + 10, "内R", "sm")
    o += dim(cx + 300 + 14, cy + ri, cx + 300 + 14, cy + ro, "", (0, 0)) + txt(cx + 324, cy + ri + 18, "t", "b")
    o += txt(440, 150, "中立軸の位置 ＝ 内R ＋ K × t", "b") + txt(440, 172, "K ≒ 0.3〜0.5（目安）", "sm")
    o += txt(440, 206, "展開長 ＝ まっすぐな部分", "sm") + txt(440, 224, "　＋ π(内R＋K·t)×角度÷180", "sm")
    return figure(700, 300, "展開長と Kファクタ", o,
                  "曲げると外側は伸び、内側は縮む。伸びも縮みもしない面（中立軸、青）の位置を板厚に対する比で表したのが Kファクタで、0.3〜0.5 前後が目安。展開長は、まっすぐな部分の長さに、曲げ部の中立軸の長さを足して求める。実際は材料と設備で曲げて測った値で合わせる。")

# ================================================================ deep drawing
@add("deep-drawing", "d-how")
def fig_draw():
    o = view(20, 22, "断面（深絞り）")
    cx, t = 330, 8
    o += rect(40, 210, cx - 110 - 40, 100, "x-dk", 3) + rect(cx + 110, 210, 620 - cx - 110, 100, "x-dk", 3)
    o += rect(40, 150, cx - 116 - 40, 52, "x-dkv", 3) + rect(cx + 116, 150, 620 - cx - 116, 52, "x-dkv", 3)
    for sg in (-1, 1):
        xo = cx + sg * 110
        o += rect(min(xo, xo + sg * 170), 202, 170, t, "x-st")
        o += poly([(xo, 202), (xo, 210), (cx + sg * 98, 218), (cx + sg * 90, 218)], "x-st")
        o += rect(min(cx + sg * 98, cx + sg * 90), 218, 8, 70, "x-st")
    o += rect(cx - 98, 288, 196, t, "x-st")
    o += rect(cx - 90, 40, 180, 248, "x-pt", 3) + txt(cx, 70, "パンチ", "sm", "middle")
    o += arrow(cx, 14, cx, 34)
    o += txt(440, 116, "フランジが縮みながら引き込まれる", "acc") + arrow(620, 136, 540, 136)
    o += callout(cx + 94, 286, 650, 286, "肩で切れる＝割れ", "start", "ngt")
    o += callout(600, 170, 650, 190, "しわ押さえ", "start", "sm") + callout(600, 240, 650, 236, "ダイ", "start", "sm")
    o += callout(80, 206, 40, 112, "しわ（押さえが弱い）", "start", "ngt")
    return figure(800, 316, "深絞りのしくみ", o,
                  "パンチが板の中央を押し込むと、外側の板（フランジ）は円周方向に縮みながらダイの中へ引き込まれる。縮む力でフランジが波打つのがしわ、引き込む力にパンチの肩が耐えられずに切れるのが割れ。しわ押さえでフランジを押さえる力の加減が絞りの要。")

@add("deep-drawing", "d-iron")
def fig_iron():
    o = view(20, 22, "断面")
    def cup(cx, w, h, t, top):
        return rect(cx - w / 2, top + h - t, w, t, "x-st") + rect(cx - w / 2, top, t, h, "x-st") + rect(cx + w / 2 - t, top, t, h, "x-st")
    o += txt(170, 52, "再絞り：細く深くする", "ttl", "middle") + txt(500, 52, "しごき：側面を薄く伸ばす", "ttl", "middle")
    o += pline([(100, 90), (100, 160), (240, 160), (240, 90)], "x-gh")
    o += cup(170, 90, 160, 8, 90)
    o += arrow(118, 120, 128, 120) + arrow(222, 120, 212, 120)
    o += txt(170, 276, "1回の絞り比 1.2〜1.3 前後（目安）", "sm", "middle")
    o += rect(450, 60, 100, 210, "x-pt", 3)
    o += rect(436, 140, 14, 130, "x-st") + rect(550, 140, 14, 130, "x-st")
    o += rect(440, 60, 10, 80, "x-st") + rect(550, 60, 10, 80, "x-st")
    o += rect(380, 130, 56, 30, "x-dk", 2) + rect(564, 130, 56, 30, "x-dk", 2)
    o += callout(560, 100, 620, 80, "厚い", "start", "sm") + callout(557, 200, 620, 220, "薄く伸びる", "start", "acc")
    o += txt(500, 296, "すき間を板厚より狭くする（飲料缶・電池の缶）", "sm", "middle")
    return figure(700, 310, "再絞りとしごき", o,
                  "再絞りは、1回目の容器（点線）をさらに細く深くする工程で、1回あたりの絞り比は 1.2〜1.3 前後が目安（左）。しごきは、パンチとダイのすき間を板厚より狭くして、側面を薄く伸ばす（右）。肉厚がそろった深い容器ができる。")

# ================================================================ forging, rolling
@add("forging-types", "fg-strength")
def fig_flow():
    o = view(20, 22, "断面（組織の流れ＝鍛流線）")
    def tee(x0):
        return [(x0, 90), (x0 + 200, 90), (x0 + 200, 150), (x0 + 130, 150), (x0 + 130, 250), (x0 + 70, 250), (x0 + 70, 150), (x0, 150)]
    for x0, forged in ((60, False), (380, True)):
        o += poly(tee(x0), "x-st")
        if not forged:
            for k in range(10):
                y = 98 + k * 16
                o += line(x0 + 2, y, x0 + 198, y, "x-ar") if y < 150 else line(x0 + 72, y, x0 + 128, y, "x-ar")
            o += txt(x0 + 100, 52, "丸棒から削り出す", "ttl", "middle") + txt(x0 + 100, 282, "流れが角で切れる", "ngt", "middle")
            o += circ(x0 + 70, 150, 7, "x-ngf") + circ(x0 + 130, 150, 7, "x-ngf")
        else:
            for y in (98, 108):
                o += line(x0 + 2, y, x0 + 198, y, "x-ar")
            for d in (8, 19, 29):
                y = 150 - d
                xl, xr = x0 + 70 + d, x0 + 130 - d
                r = 10 + d * .3
                o += path(f"M{x0 + 2} {y} L{xl - r} {y} Q{xl} {y} {xl} {y + r} L{xl} 248", "x-ar")
                o += path(f"M{x0 + 198} {y} L{xr + r} {y} Q{xr} {y} {xr} {y + r} L{xr} 248", "x-ar")
            o += txt(x0 + 100, 52, "鍛造", "ttl", "middle") + txt(x0 + 100, 282, "流れが形に沿って続く", "acc", "middle")
    return figure(660, 300, "鍛流線", o,
                  "鍛造では、金属の組織が形に沿って流れるように並ぶ（鍛流線、右）。丸棒から削り出すと流れが角で切れ（左）、そこから疲れの割れが始まりやすい。繰り返しの力を受けるクランクシャフト・コンロッド・ランディングギアは鍛造でつくる。")


@add("rolling-extrusion", "r-roll")
def fig_roll():
    o = view(20, 22, "断面（ねじ山と組織の流れ）")
    P, RT, CR = 50, 230, 170
    def prof(x0, x):
        u = (x - x0) % P
        if u < 8 or u > 42: return RT
        if u < 20: return RT - (u - 8) * 5
        if u <= 30: return CR
        return CR + (u - 30) * 5
    def thread(x0, rolled):
        xs = [x0 + i for i in range(0, 4 * P + 1, 2)]
        o = poly([(x, prof(x0, x)) for x in xs] + [(x0 + 4 * P, 290), (x0, 290)], "x-st")
        if rolled:
            for d, a in ((10, .78), (24, .52), (40, .28), (56, .1)):
                o += pline([(x, RT + d - (RT - prof(x0, x)) * a) for x in xs], "x-ar")
        else:
            for y in (190, 210):
                for k in range(4):
                    w = (RT - y) / 5
                    o += line(x0 + k * P + 8 + w, y, x0 + k * P + 42 - w, y, "x-ar")
            for y in (240, 256, 272):
                o += line(x0, y, x0 + 4 * P, y, "x-ar")
            for k in range(4):
                o += circ(x0 + k * P + 12, 210, 4, "x-ngf")
        return o
    o += '<g transform="translate(0,-96)">' + thread(60, False) + thread(400, True)
    o += txt(160, 140, "削ったねじ", "ttl", "middle") + txt(160, 316, "流れが山の側面で切れる", "ngt", "middle")
    o += txt(500, 140, "転造ねじ", "ttl", "middle") + txt(500, 316, "流れが山に沿う・表面が硬くなる", "acc", "middle") + "</g>"
    return figure(660, 236, "削ったねじと転造ねじ", o,
                  "削ったねじは、素材の組織の流れ（青の線）が山の側面で切れる（左）。転造は表面を押し込んで山をつくるので、流れが途切れず形に沿い、表面が加工硬化して圧縮の残留応力が残る（右）。そのため削ったねじより疲れに強い。")

# ================================================================ GD&T, measurement
def datum_tag(x, y, letter, ax, ay):
    """the datum feature symbol: a filled triangle on the surface at (ax, ay), a leader, a framed letter at (x, y)"""
    return (poly([(ax - 7, ay), (ax + 7, ay), (ax, ay + (8 if y > ay else -8))], "x-ld") + line(ax, ay, x, y, "x-ldr")
            + rect(x - 11, y - 11, 22, 22, "x-flr") + txt(x, y + 5, letter, "b", "middle"))

@add("gdt", "g-datum")
def fig_datum():
    o = view(20, 22, "データム系（斜めから）")
    x, y, w, h, d = 210, 150, 220, 90, 110
    o += poly([(x - 40, y + h + 26), (x + w + 30, y + h + 26), (x + w + 30 + d * .8, y + h + 26 - d * .5), (x - 40 + d * .8, y + h + 26 - d * .5)], "x-okf")
    o += txt(x - 46, y + h + 30, "A：第1データム（面に3点）", "acc", "end")
    o += poly([(x + d * .8 - 10, y - d * .5 - 40), (x + w + d * .8 + 20, y - d * .5 - 40), (x + w + d * .8 + 20, y + h - d * .5 + 20), (x + d * .8 - 10, y + h - d * .5 + 20)], "x-okf")
    o += txt(x + w + d * .8 + 26, y - d * .5 - 30, "B：第2データム（2点）", "acc")
    o += block(x, y, w, h, d, "x-fr")
    o += line(x - 26, y - 30, x - 26, y + h + 10, "x-mfe") + line(x - 26, y - 30, x - 26 + d * .8, y - 30 - d * .5, "x-mfe")
    o += txt(x - 32, y + 40, "C：第3データム", "acc", "end") + txt(x - 32, y + 58, "（1点）", "sm", "end")
    o += txt(330, 330, "3つで部品を3次元に固定する＝治具の 3-2-1 と同じ考え方", "ttl", "middle")
    return figure(700, 346, "データム系", o,
                  "データムは、公差を測るときの基準になる面・線・点。第1データム A は面に3点で当て、第2データム B は2点、第3データム C は1点で当てて、部品を3次元に固定する（データム系）。治具の 3-2-1 の位置決めと同じ考え方で、図面のデータムと加工の基準をそろえると、測った値と削った基準が食い違わない。")

@add("gdt", "g-mmr")
def fig_mmr():
    o = view(20, 22, "穴の大きさと、許される位置度")
    X0, Y0, W, H = 110, 270, 360, 200
    def px(d): return X0 + (d - 10.0) / .1 * W
    def py(t): return Y0 - (t - .0) / .2 * H
    o += line(X0, Y0, X0 + W + 20, Y0, "x-dim") + line(X0, Y0, X0, Y0 - H - 20, "x-dim")
    o += txt(X0 + W / 2, Y0 + 40, "仕上がった穴の径（mm）", "sm", "middle") + txt(X0 - 10, Y0 - H - 28, "許される位置度（φmm）", "sm", "start")
    for d in (10.0, 10.05, 10.1):
        o += txt(px(d), Y0 + 18, f"{d:.2f}".rstrip("0").rstrip(".") if d != 10.0 else "10.0", "sm", "middle")
    for t in (.1, .2):
        o += txt(X0 - 8, py(t) + 4, f"{t:.1f}", "sm", "end") + line(X0, py(t), X0 + W, py(t), "x-gh")
    o += poly([(px(10.0), py(0)), (px(10.0), py(.1)), (px(10.1), py(.2)), (px(10.1), py(0))], "x-okf")
    o += line(px(10.0), py(.1), px(10.1), py(.2), "x-mfe")
    o += line(px(10.08), Y0, px(10.08), py(.18), "x-gh") + line(X0, py(.18), px(10.08), py(.18), "x-gh") + circ(px(10.08), py(.18), 5, "x-ldm")
    o += txt(px(10.08) - 8, py(.18) - 12, "φ10.08 → φ0.18 まで可", "b", "end")
    o += txt(X0 + 10, py(.1) + 22, "最小の穴（最大実体）で φ0.1", "sm")
    o += txt(520, 120, "大きく仕上がった分が", "sm") + txt(520, 138, "位置度に足される", "sm") + txt(520, 156, "（ボーナス公差）", "acc")
    o += txt(520, 194, "例：穴 φ10.0〜10.1", "sm") + txt(520, 212, "位置度 φ0.1 Ⓜ", "sm")
    return figure(680, 330, "最大実体公差方式のボーナス公差", o,
                  "穴の位置度にⓂ（最大実体公差方式）が付いていると、穴が最小の径（最大実体状態）から大きくなった分だけ、位置度の公差が増える（ボーナス公差、青の範囲）。例：穴 φ10.0〜10.1、位置度 φ0.1Ⓜ で、穴が φ10.08 に仕上がれば位置度は φ0.18 まで許される。")

@add("3d-scanner", "s-tri")
def fig_tri():
    o = view(20, 22, "上から見た図（三角測量）")
    L, C = (170, 74), (470, 74)
    o += rect(L[0] - 34, L[1] - 26, 68, 34, "x-dk", 4) + txt(L[0], L[1] - 34, "光を当てる", "sm", "middle")
    o += rect(C[0] - 34, C[1] - 26, 68, 34, "x-dk", 4) + circ(C[0], C[1] + 8, 9, "x-ste") + txt(C[0], C[1] - 34, "カメラ", "sm", "middle")
    o += dim(L[0], 26, C[0], 26, "基線", (0, -4))
    surf = [(60, 250), (200, 240), (300, 214), (400, 244), (560, 250)]
    o += poly(surf + [(560, 300), (60, 300)], "x-cut") + pline(surf, "x-ol")
    P = (300, 214)
    o += line(L[0], L[1] + 8, P[0], P[1], "x-arm") + line(C[0], C[1] + 8, P[0], P[1], "x-ar")
    o += circ(*P, 5, "x-ldm")
    o += path(f"M{P[0] - 26} {P[1] - 34} A40 40 0 0 1 {P[0] + 24} {P[1] - 34}", "x-dim")
    o += txt(P[0], P[1] - 46, "角度から位置を計算", "acc", "middle")
    o += rect(392, 236, 40, 14, "x-ngf") + callout(412, 248, 480, 292, "死角", "start", "ngt on") + txt(530, 296, "（光かカメラの一方からしか見えない）", "sm")
    return figure(780, 320, "三角測量", o,
                  "光を当てる位置とカメラの位置をずらして置き（基線）、光が当たった点がカメラにどう写るかから、三角形の関係で点の位置を計算する。基線・作動距離・視野が精度を決める。光とカメラの両方から見える所しか取れないので、深い溝や穴の奥は死角になる。")

# ================================================================ internal gears, ultra-precision, MQL
@add("meeting-gear-machines", "g-internal")
def fig_internal():
    o = view(20, 22, "内歯車の削り方")
    def ring(cx, cy):
        return circ(cx, cy, 96, "x-ste") + poly(gear_pts(cx, cy, 30, 78, 10, True), "x-bore")
    cx, cy = 120, 170
    o += txt(cx, 52, "歯車形削り（軸の方向から）", "ttl", "middle")
    o += ring(cx, cy) + poly(gear_pts(cx + 38, cy, 12, 34, 10, False, .12), "x-tl") + circ(cx + 38, cy, 6, "x-dk")
    o += txt(cx, 300, "工具が上下に往復して削る", "sm", "middle") + txt(cx, 318, "肩が近い・小ロット", "acc", "middle")
    cx = 360
    o += txt(cx, 52, "ブローチ（断面）", "ttl", "middle")
    o += rect(cx - 70, 110, 140, 120, "x-cut") + rect(cx - 44, 110, 88, 120, "x-bore")
    o += rect(cx - 22, 74, 44, 230, "x-stv")
    for k in range(9):
        w = 36 + k * 1.2
        o += rect(cx - w, 86 + k * 22, 2 * w, 10, "x-tlv", 2)
    o += arrow(cx + 56, 90, cx + 56, 130) + txt(cx + 64, 106, "引き抜く", "acc")
    o += txt(cx, 318, "大量生産・貫通した内歯", "acc", "middle")
    cx = 600
    o += txt(cx, 52, "ギヤスカイビング（軸の方向から）", "ttl", "middle")
    o += ring(cx, cy) + poly(gear_pts(cx + 30, cy, 16, 44, 10, False, .05), "x-tl") + circ(cx + 30, cy, 8, "x-dk")
    o += rot(cx, cy, 108, 108, 200, 250) + rot(cx + 30, cy, 54, 54, 280, 340)
    o += txt(cx, 300, "工具の軸を傾け、同期して回して削る", "sm", "middle") + txt(cx, 318, "中〜大量・速い", "acc", "middle")
    return figure(740, 330, "内歯車の加工法", o,
                  "内歯車は、ホブが入らないので別の方法で削る。歯車形削りは小さな歯車形の工具が上下に往復して削る（肩が近い・小ロット向き、遅い）。ブローチは歯形の刃が並んだ長い工具を引き抜いて一度に削る（大量・貫通した内歯向き、工具は専用で高価）。ギヤスカイビングは工具の軸を傾けて工作物と同期して回し、速く削る（機械の剛性と同期の精度が要る）。")

@add("ultra-precision", "p-cut")
def fig_ductile():
    o = view(20, 22, "断面（刃先の近く、拡大）")
    def panel(x0, ductile):
        o = poly([(x0, 200), (x0 + 260, 200), (x0 + 260, 290), (x0, 290)], "x-cut")
        o += poly([(x0 + 130, 70), (x0 + 210, 70), (x0 + 150, 196), (x0 + 136, 200), (x0 + 128, 120)], "x-tlv")
        if ductile:
            o += poly([(x0, 192), (x0 + 128, 192), (x0 + 136, 200), (x0, 200)], "x-st")
            o += path(f"M{x0 + 128} 192 Q{x0 + 112} 150 {x0 + 80} 120 L{x0 + 76} 126 Q{x0 + 104} 156 {x0 + 124} 196Z", "x-st")
            o += line(x0 + 136, 200, x0 + 260, 200, "x-mfe")
            o += txt(x0 + 130, 40, "延性モード（切込み 数十〜数百nm）", "ttl", "middle") + txt(x0 + 130, 314, "ちぎれずに流れ、鏡のような面", "acc", "middle")
        else:
            o += poly([(x0, 180), (x0 + 128, 180), (x0 + 136, 200), (x0, 200)], "x-st")
            for dx, dy in ((150, 236), (176, 226), (200, 246)):
                o += pline([(x0 + 140, 202), (x0 + dx, dy)], "x-ng")
            for k in range(5): o += rect(x0 + 60 + k * 14, 140 - k * 10, 8, 6, "x-stv")
            o += txt(x0 + 130, 40, "切込みが大きい", "ttl", "middle") + txt(x0 + 130, 314, "割れて欠け、面が荒れる", "ngt", "middle")
        o += txt(x0 + 180, 94, "ダイヤモンド", "sm")
        return o
    o += panel(40, False) + panel(380, True)
    return figure(680, 330, "もろい材料の延性モード加工", o,
                  "ガラスやシリコンのようにもろい材料は、切込みが大きいと割れが入って欠け、面が荒れる（左）。単結晶ダイヤモンドの鋭い刃先で、切込みを数十〜数百nm に抑えると、割れずに延びるように削れ、鏡のような面になる（延性モード、右）。数値は目安。")

@add("coolant-mql", "k-mql")
def fig_mql():
    o = view(20, 22, "断面（MQL の給油）")
    def mist(x1, y1, x2, y2, n=12):
        o, k = "", 7
        for i in range(n):
            k = (k * 1103515245 + 12345) % 2147483648
            t = i / n
            o += circ(x1 + (x2 - x1) * t + (k % 9) - 4, y1 + (y2 - y1) * t + (k // 9 % 9) - 4, 1.6, "x-cool")
        return o
    cx = 170
    o += txt(cx, 50, "外部給油", "ttl", "middle")
    o += rect(cx - 50, 70, 100, 60, "x-pt", 3) + drill(cx, 250, 22, 120)
    o += rect(40, 210, 260, 80, "x-cut")
    o += poly([(52, 124), (60, 118), (112, 186), (104, 192)], "x-dk") + mist(110, 190, cx - 6, 238)
    o += txt(cx, 316, "後付けしやすいが、穴の奥に届かない", "sm", "middle")
    cx = 500
    o += txt(cx, 50, "内部給油（主軸・工具の中を通す）", "ttl", "middle")
    o += rect(cx - 50, 70, 100, 60, "x-pt", 3) + drill(cx, 270, 22, 140)
    o += line(cx, 76, cx, 262, "x-ar")
    o += rect(370, 210, 260, 80, "x-cut") + rect(cx - 13, 210, 26, 64, "x-bore")
    o += drill(cx, 270, 22, 140)
    o += line(cx - 4, 140, cx - 4, 262, "x-ar") + line(cx + 4, 140, cx + 4, 262, "x-ar")
    o += mist(cx - 10, 268, cx - 40, 230, 8) + mist(cx + 10, 268, cx + 40, 230, 8)
    o += txt(cx, 316, "刃先から出る：深穴・ドリルに効く", "acc", "middle")
    return figure(680, 330, "MQL の外部給油と内部給油", o,
                  "MQL は、ごく少量の油を空気で霧にして刃先に送る。外部給油はノズルから吹き付けるので後付けしやすいが、届く範囲が限られる（左）。内部給油は主軸と工具の中を通して刃先から出すので、深穴やドリルに効く（右）。切りくずが乾いているので、機内にたまりやすく熱を持つ。カバーの傾斜、切りくずの排出、ミストの回収、熱変位の補正も合わせて考える。")
