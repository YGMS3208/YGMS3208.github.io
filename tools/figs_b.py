# -*- coding: utf-8 -*-
"""Explanatory figures for sections that were text only (2026-12-04), part B: machining centres, tools, holders,
spindle interfaces, workholding, NC and CAM, accuracy. Same rules as figs_a.py (one view per figure, named on it)."""
import math
from gx2d import *
from figs_a import grain_in

FIGS = {}
def add(slug, sec):
    def deco(f): FIGS[(slug, sec)] = f; return f
    return deco

def spindle_nose(cx, y, w=70, h=60):
    """a vertical spindle head, its nose (end face) at y"""
    return rect(cx - w / 2, y - h, w, h, "x-pt", 3) + rect(cx - w * .32, y - 6, w * .64, 6, "x-dkv")

# ================================================================ machining-centre meetings (meeting-machining-center)
@add("meeting-machining-center", "m-reach")
def fig_reach():
    o = view(20, 22, "横から見た図（立形）")
    base, top = 300, 64
    o += rect(50, base, 380, 22, "x-pt", 3) + txt(240, base + 16, "テーブル", "sm", "middle")
    o += rect(130, base - 44, 200, 44, "x-dk", 3)
    o += block(150, 200, 160, 56, 18)
    o += endmill(230, 184, 18, 40, 30, False)
    o += poly([(214, 114), (246, 114), (262, 70), (198, 70)], "x-dkv")
    o += rect(170, 14, 120, 50, "x-pt", 3) + rect(196, 58, 68, 6, "x-dk")
    o += txt(176, 30, "主軸頭", "sm")
    X = 450
    segs = [(base, base - 44, "治具の高さ"), (base - 44, 200, "ワークの高さ"), (200, 184, "余裕"), (184, top, "工具＋ホルダの長さ")]
    for y1, y2, t in segs:
        o += dim(X, y1, X, y2, "", (0, 0)) + txt(X + 10, (y1 + y2) / 2 + 4, t, "sm")
    o += line(300, top, 640, top, "x-gh") + line(430, base, 640, base, "x-gh")
    o += dim(620, base, 620, top, "", (0, 0)) + txt(630, (base + top) / 2 - 6, "テーブル上面〜", "b") + txt(630, (base + top) / 2 + 12, "主軸端面の", "b") + txt(630, (base + top) / 2 + 30, "最大距離", "b")
    o += txt(530, 40, "左の足し算 ≦ 右の最大距離", "acc", "middle")
    return figure(740, 336, "治具・ワーク・工具の高さの足し算", o,
                  "立形では、治具の高さ＋ワークの高さ＋工具とホルダの長さ＋余裕が、テーブル上面から主軸端面までの最大距離に収まらないと届かない。ストロークが足りていても、背の高い治具や長い工具で足りなくなる。逆に短い工具では、最小距離より近づけず届かないこともある。")

@add("meeting-machining-center", "m-multi")
def fig_tombstone():
    o = view(20, 22, "横形のパレットとトゥームストーン（斜めから）")
    cx, base = 220, 270
    o += poly([(cx - 150, base), (cx + 30, base + 40), (cx + 190, base), (cx + 10, base - 40)], "x-pt")
    # tombstone: square column
    o += block(cx - 60, base - 210, 110, 200, 70, "x-fr")
    for r in range(3):
        for c in range(2):
            x, y = cx - 52 + c * 52, base - 196 + r * 64
            o += block(x, y, 42, 48, 10, "x-st")
    for r in range(3):
        y = base - 196 + r * 64 - 6
        o += poly([(cx + 50 + 6, y + 10), (cx + 50 + 6 + 30, y - 6), (cx + 50 + 6 + 30, y + 30), (cx + 50 + 6, y + 46)], "x-st")
    o += rot(cx - 5, base + 4, 120, 30, 20, 120)
    o += txt(cx - 5, base + 64, "パレットが回って4面を順に削る", "acc", "middle")
    o += txt(440, 100, "1回の段取りで", "ttl") + txt(440, 122, "6個 × 4面 ＝ 24個", "acc")
    o += txt(440, 162, "次のパレットは機械の外で", "sm") + txt(440, 180, "付けておき、入れ替える", "sm")
    o += txt(440, 220, "治具が重く大きくなる", "ngt") + txt(440, 238, "→ 積載・ワーク振り・", "sm") + txt(440, 256, "　 工具の届く範囲を確かめる", "sm")
    return figure(640, 350, "多数個取りのトゥームストーン", o,
                  "横形マシニングセンタでは、パレットに立てた角柱の治具（トゥームストーン）の各面に工作物を並べ、パレットを回して順に削る。1回の段取りで多く削れ、工具交換の回数も減る。ただし治具が重く大きくなり、最大ワーク振り・積載・工具が届く範囲を使い切りやすい。")

# ================================================================ spindle interfaces
@add("spindle-interfaces", "i-pull")
def fig_pullstud():
    cy = 160
    o = view(20, 22, "断面（主軸の口元とホルダ）")
    # spindle section: two hatched bodies with a taper bore
    tx0, tx1, r0, r1 = 120, 330, 62, 34
    o += poly([(60, cy - 110), (520, cy - 110), (520, cy - 30), (tx1 + 60, cy - 30), (tx1 + 60, cy - r1 + 2), (tx1, cy - r1), (tx0, cy - r0), (60, cy - r0)], "x-cut")
    o += poly([(60, cy + 110), (520, cy + 110), (520, cy + 30), (tx1 + 60, cy + 30), (tx1 + 60, cy + r1 - 2), (tx1, cy + r1), (tx0, cy + r0), (60, cy + r0)], "x-cut")
    # holder: flange + taper + pull stud
    o += rect(40, cy - 84, 80, 168, "x-st", 2)
    o += poly([(tx0, cy - r0), (tx1, cy - r1), (tx1, cy + r1), (tx0, cy + r0)], "x-st")
    o += rect(tx1, cy - 12, 34, 24, "x-st") + poly([(tx1 + 34, cy - 12), (tx1 + 44, cy - 18), (tx1 + 56, cy - 18), (tx1 + 56, cy + 18), (tx1 + 44, cy + 18), (tx1 + 34, cy + 12)], "x-tl")
    # collet fingers of the drawbar
    o += poly([(tx1 + 40, cy - 30), (tx1 + 110, cy - 26), (tx1 + 110, cy - 20), (tx1 + 58, cy - 20), (tx1 + 52, cy - 24)], "x-dk")
    o += poly([(tx1 + 40, cy + 30), (tx1 + 110, cy + 26), (tx1 + 110, cy + 20), (tx1 + 58, cy + 20), (tx1 + 52, cy + 24)], "x-dk")
    o += rect(tx1 + 110, cy - 20, 80, 40, "x-dk")
    o += arrow(528, cy, 580, cy) + txt(588, cy - 2, "引き込む", "acc") + txt(588, cy + 16, "（皿ばね）", "sm")
    o += line(tx0, cy - r0, tx1, cy - r1, "x-mfe") + line(tx0, cy + r0, tx1, cy + r1, "x-mfe")
    o += callout(tx1 + 50, cy + 18, 400, 300, "プルスタッド（機械メーカーの指定品）", "start", "sm")
    o += callout(220, cy - 48, 230, 34, "7/24 テーパで当たる", "start", "acc")
    o += cl(30, cy, 620, cy)
    return figure(690, 316, "プルスタッドとドローバー", o,
                  "ホルダの後端のプルスタッドを、主軸の中のドローバーの爪がつかみ、皿ばねの力で奥へ引き込んで、テーパ（青）を主軸に密着させる。引込みの角度・長さ・ねじは機械ごとに決まっているので、機械メーカーの指定品を使う。締めすぎるとテーパの小端が膨らみ、振れが増える。")

@add("spindle-interfaces", "i-dual")
def fig_dual():
    o = ""
    def holder(x0, dual):
        cy = 160
        o = view(x0, 22, ("二面拘束（BBT・HSK など）" if dual else "テーパだけ（BT）") + "・断面")
        o += poly([(x0, cy - 100), (x0 + 250, cy - 100), (x0 + 250, cy - 30), (x0 + 120, cy - 30), (x0 + 40, cy - 56), (x0 + 40, cy - 100)], "x-cut")
        o += poly([(x0, cy + 100), (x0 + 250, cy + 100), (x0 + 250, cy + 30), (x0 + 120, cy + 30), (x0 + 40, cy + 56), (x0 + 40, cy + 100)], "x-cut")
        gap = 0 if dual else 6
        o += rect(x0 - 40, cy - 76, 40 - gap + 2, 152, "x-st", 2)
        o += poly([(x0 + 40 - gap, cy - 56), (x0 + 120 - gap, cy - 30), (x0 + 120 - gap, cy + 30), (x0 + 40 - gap, cy + 56)], "x-st")
        o += rect(x0 + 2 - gap, cy - 56, 38, 112, "x-st")
        o += line(x0 + 40, cy - 56, x0 + 120, cy - 30, "x-mfe") + line(x0 + 40, cy + 56, x0 + 120, cy + 30, "x-mfe")
        if dual:
            o += line(x0, cy - 76, x0, cy - 56, "x-mfe") + line(x0, cy + 56, x0, cy + 76, "x-mfe")
            o += callout(x0, cy - 68, x0 + 40, 48, "端面も当たる", "start", "acc")
            o += txt(x0 + 100, 290, "端面とテーパの両方で当たる", "acc", "middle")
            o += txt(x0 + 100, 308, "→ 高速でも奥へ引き込まれない", "sm", "middle")
        else:
            o += callout(x0 - 3, cy - 68, x0 + 40, 48, "端面にすき間", "start", "ngt")
            o += txt(x0 + 100, 290, "テーパだけで当たる", "ngt", "middle")
            o += txt(x0 + 100, 308, "→ ホルダが奥へ引き込まれ、工具の長さが変わる", "sm", "middle")
        o += cl(x0 - 50, cy, x0 + 260, cy)
        return o
    o += holder(60, False) + holder(370, True)
    return figure(640, 322, "テーパだけで支えるホルダと二面拘束のホルダ", o,
                  "テーパだけで支える BT では、主軸の端面とホルダのフランジの間にすき間がある（左）。高速で回ると遠心力で主軸の口元が広がり、ホルダが奥へ引き込まれて工具の長さが変わる（20,000min⁻¹級で数μm〜十数μm、目安）。二面拘束（右）は端面も当たっているので、軸方向の位置が変わらず、曲げにも強い。")

@add("spindle-interfaces", "i-hsk")
def fig_hsk():
    cy = 160
    o = view(20, 22, "HSK の断面（中空の短いテーパ）")
    o += poly([(160, cy - 110), (560, cy - 110), (560, cy - 44), (300, cy - 44), (220, cy - 50), (220, cy - 110)], "x-cut")
    o += poly([(160, cy + 110), (560, cy + 110), (560, cy + 44), (300, cy + 44), (220, cy + 50), (220, cy + 110)], "x-cut")
    # holder: flange + short hollow taper
    o += rect(110, cy - 80, 50, 160, "x-st", 2) + rect(160, cy - 50, 60, 100, "x-st")
    o += poly([(220, cy - 50), (300, cy - 44), (300, cy - 30), (220, cy - 34)], "x-st") + poly([(220, cy + 50), (300, cy + 44), (300, cy + 30), (220, cy + 34)], "x-st")
    o += poly([(160, cy - 34), (300, cy - 30), (300, cy + 30), (160, cy + 34)], "x-bore")
    # clamping segments opening outwards inside the taper
    for sgn in (-1, 1):
        o += poly([(236, cy + sgn * 20), (290, cy + sgn * 28), (300, cy + sgn * 14), (250, cy + sgn * 8)], "x-tl")
        o += arrow(268, cy + sgn * 12, 268, cy + sgn * 26)
    o += rect(300, cy - 10, 160, 20, "x-dk")
    o += arrow(470, cy, 520, cy) + txt(474, cy - 18, "引き込む", "acc")
    o += line(160, cy - 80, 160, cy - 50, "x-mfe") + line(160, cy + 50, 160, cy + 80, "x-mfe") + line(220, cy - 50, 300, cy - 44, "x-mfe") + line(220, cy + 50, 300, cy + 44, "x-mfe")
    o += callout(276, cy - 24, 380, 40, "クランプ片が内側から外へ開いてつかむ", "start", "sm")
    o += txt(320, 290, "遠心力でクランプ片がさらに外へ押される → 高速でもつかむ力が落ちにくい", "sm", "middle")
    o += cl(90, cy, 600, cy)
    return figure(640, 304, "HSK のクランプのしくみ", o,
                  "HSK は中空の短いテーパで、内側に入ったクランプ片（金色）が外へ開きながらホルダを引き込み、端面とテーパの両方（青）を当てる。回ると遠心力でクランプ片がさらに外へ押されるので、高速でもつかむ力が落ちにくい。")

# ================================================================ workholding
@add("workholding", "w-321")
def fig_321():
    o = view(20, 22, "3-2-1 の位置決め（斜めから）")
    x, y, w, h, d = 190, 150, 230, 100, 110
    hx, hy = x + w * .5 + d * .8, y + h - d * .5
    o += pline([(hx, hy), (hx, hy + 22)], "x-hid") + circ(hx, hy, 4, "x-hid")
    o += block(x, y, w, h, d, "x-fr")
    for px in (x + 34, x + w - 34):
        py = y + h + 2
        o += poly([(px - 7, py + 18), (px + 7, py + 18), (px + 4, py), (px - 4, py)], "x-dk") + circ(px, py, 4, "x-ldm")
    o += txt(x + w * .5, y + h + 48, "① 下の面を3点で受ける（奥の1点は点線）", "ttl", "middle")
    f1, f2 = (x + 60, y + 50), (x + 170, y + 50)
    o += circ(*f1, 5, "x-ldm") + circ(*f2, 5, "x-ldm")
    o += pline([f1, (x - 20, y + 20)], "x-ldr") + pline([f2, (x + 120, y + 20), (x - 20, y + 20)], "x-ldr")
    o += txt(x - 24, y + 24, "② 長い側面に2点", "ttl", "end")
    sx, sy = x + w + d * .4, y + h * .5 - d * .2
    o += circ(sx, sy, 5, "x-ldm") + pline([(sx, sy), (520, y + h + 4)], "x-ldr") + txt(524, y + h + 8, "③ 端の面に1点", "ttl")
    o += arrow(x + w * .5 + d * .4, y - d * .25 - 50, x + w * .5 + d * .4, y - d * .25 - 6) + txt(x + w * .5 + d * .4 + 10, y - d * .25 - 34, "クランプは受けの点に向けて押す", "acc")
    return figure(660, 340, "3-2-1 の位置決め", o,
                  "工作物の6つの自由度（3方向の移動と3方向の回転）を、いちばん広い面の3点、2番目の面の2点、3番目の面の1点で決める。受ける点が多すぎると、素材のばらつきで工作物がゆがむ。クランプは受けの点に向けて押し、受けの面から工作物を引きはがさない向きにする。")

@add("workholding", "w-vise")
def fig_vise():
    o = view(20, 22, "バイスを横から見た図")
    o += rect(60, 270, 520, 22, "x-pt", 3)
    o += rect(110, 230, 420, 40, "x-dk", 3)
    o += rect(130, 150, 60, 80, "x-dk", 3) + rect(360, 150, 60, 80, "x-dk", 3)
    o += rect(190, 206, 170, 24, "x-st") + txt(275, 222, "平行台（パラレル）", "sm on", "middle")
    o += rect(190, 120, 170, 86, "x-fr")
    o += txt(275, 166, "工作物", "sm on", "middle")
    o += txt(160, 142, "固定口金", "sm", "middle") + txt(390, 142, "移動口金", "sm", "middle")
    o += line(190, 150, 190, 206, "x-mfe") + line(360, 150, 360, 206, "x-mfe")
    o += dim(104, 150, 104, 206, "", (0, 0)) + txt(98, 182, "つかむ深さ", "sm", "end")
    o += arrow(490, 190, 426, 190) + txt(496, 194, "締める", "acc")
    o += arrow(275, 72, 275, 112) + txt(285, 96, "軽くたたいて平行台に座らせる", "acc")
    o += txt(320, 50, "口金の高さの半分以上をつかむ（目安）", "ttl", "middle")
    return figure(640, 306, "バイスでのつかみ方", o,
                  "下に平行台を敷いて高さを出し、口金の高さの半分以上で工作物をつかむ（青が口金の当たる所）。締めたら軽くたたいて平行台に座らせる。固定口金の側が位置の基準になる。締めすぎると薄い工作物は反り、外すと戻る。")

@add("workholding", "w-zero")
def fig_zero():
    o = view(20, 22, "断面（ゼロポイントクランプ）")
    base = 250
    o += rect(60, base, 520, 40, "x-cut")
    for x in (180, 460):
        o += rect(x - 34, base - 2, 68, 42, "x-dk", 4)
        o += poly([(x - 12, base - 46), (x + 12, base - 46), (x + 12, base + 10), (x + 6, base + 18), (x - 6, base + 18), (x - 12, base + 10)], "x-st")
        o += poly([(x - 30, base + 6), (x - 12, base + 10), (x - 12, base + 18), (x - 30, base + 18)], "x-tl") + poly([(x + 30, base + 6), (x + 12, base + 10), (x + 12, base + 18), (x + 30, base + 18)], "x-tl")
        o += arrow(x, base + 34, x, base + 50)
    o += rect(110, base - 78, 420, 32, "x-pt", 3) + txt(320, base - 58, "治具（下にプルスタッドを付ける）", "sm", "middle")
    o += block(200, base - 158, 240, 80, 0, "x-fr") + txt(320, base - 112, "工作物", "sm on", "middle")
    o += txt(320, 320, "受けが引き込んで固定　繰返し精度 5μm 以下（目安）", "acc", "middle")
    o += txt(320, 52, "機械の外で治具に付けておき、機械の中では載せ替えるだけ", "b", "middle")
    return figure(640, 336, "ゼロポイントクランプ", o,
                  "治具の下にプルスタッドを付け、テーブル側の受け（ゼロポイントクランプ）に差し込むと、受けの中のクランプ（金色）が引き込んで決まった位置に固定する。治具ごと載せ替えても数μmで位置が戻るので、段取りを機械の外でできる。")

# ================================================================ holders and tools
@add("tool-holders", "h-runout")
def fig_runout():
    cx, cy, R, e = 200, 170, 92, 9
    o = view(20, 22, "エンドミルを刃先の方から見た図（振れは誇張）")
    o += circ(cx, cy, R + e, "x-gh")
    pts = []
    for i in range(240):
        ph = 2 * math.pi * i / 240
        u = (ph + .2) % (math.pi / 2)
        if u < .35: r = R - 10 * u
        else:
            t = (u - .35) / (math.pi / 2 - .35)
            r = R - 3.5 - .42 * R * math.sin(math.pi * t ** 1.7)
        pts.append((cx + e + r * math.cos(ph), cy + r * math.sin(ph)))
    o += poly(pts, "x-ste")
    for k in range(4):
        ph = -.2 + k * math.pi / 2
        px, py = cx + e + R * math.cos(ph), cy + R * math.sin(ph)
        o += circ(px, py, 4, "x-ldm" if k == 0 else "x-ld") + txt(cx + e + (R + 22) * math.cos(ph), cy + (R + 22) * math.sin(ph) + 4, f"刃{k + 1}", "b" if k == 0 else "sm", "middle")
    o += circ(cx, cy, 3, "x-ld") + circ(cx + e, cy, 3, "x-ldm")
    o += txt(cx, cy + 136, "点線：回転の中心で回る円　実線：工具", "sm", "middle")
    X = 400
    o += txt(X, 70, "刃ごとの削る量", "ttl")
    for i, v in enumerate([1.5, 1.0, .5, 1.0]):
        o += txt(X, 104 + i * 36, f"刃{i + 1}", "sm") + rect(X + 34, 92 + i * 36, 120 * v, 16, "x-ngf" if v > 1.4 else "x-okf", 3)
    o += txt(X, 254, "外へ振れた1枚だけ多く削り、", "ngt") + txt(X, 272, "先に摩耗・欠損する", "ngt")
    return figure(640, 320, "振れがあると刃ごとの負担がそろわない", o,
                  "工具の中心が回転の中心からずれていると（振れ）、外へ振れた刃は多く、反対の刃は少なく削る。1刃送り 0.01mm で振れが 5μm なら、最も負担の大きい刃は平均の約 1.5 倍削る。仕上げ・小径工具では振れ 3μm 以下を目安にする。")

@add("tool-holders", "h-types")
def fig_holders():
    o = ""
    def panel(x0, title, kind):
        cy, top = 80, 70
        o = txt(x0 + 90, 40, title, "ttl", "middle")
        cx = x0 + 90
        # holder body (section)
        o += poly([(cx - 50, top), (cx + 50, top), (cx + 34, top + 150), (cx - 34, top + 150)], "x-cut")
        o += rect(cx - 10, top + 40, 20, 170, "x-tlv")
        if kind == "collet":
            o += poly([(cx - 24, top + 100), (cx - 10, top + 100), (cx - 10, top + 150), (cx - 30, top + 150)], "x-st") + poly([(cx + 24, top + 100), (cx + 10, top + 100), (cx + 10, top + 150), (cx + 30, top + 150)], "x-st")
            o += rect(cx - 40, top + 140, 80, 26, "x-dk", 3)
            o += txt(cx, top + 196 + 30, "ナットでコレットを締める", "sm", "middle")
        elif kind == "hydro":
            o += rect(cx - 28, top + 50, 8, 90, "x-okf") + rect(cx + 20, top + 50, 8, 90, "x-okf")
            o += arrow(cx - 18, top + 95, cx - 11, top + 95) + arrow(cx + 18, top + 95, cx + 11, top + 95)
            o += txt(cx, top + 226, "油の圧力で薄い壁がふくらむ", "sm", "middle")
        else:
            o += line(cx - 10, top + 60, cx - 10, top + 150, "x-mfe") + line(cx + 10, top + 60, cx + 10, top + 150, "x-mfe")
            for k in range(3):
                xx = cx - 70 + k * 7
                o += pline([(xx + 4 * math.sin(j * .9), top + 30 + j * 8) for j in range(14)], "x-ng")
            o += txt(cx, top + 226, "加熱して穴を広げ、冷えて締まる", "sm", "middle")
        return o
    o += view(20, 22, "ホルダの断面")
    o += panel(20, "コレットチャック", "collet") + panel(230, "油圧（ハイドロ）チャック", "hydro") + panel(440, "焼ばめホルダ", "shrink")
    return figure(640, 320, "コレット・油圧・焼ばめのつかみ方", o,
                  "コレットチャックは、すり割りの入ったコレットをナットで締めて工具をつかむ（振れ 10〜15μm、高精度品は 5μm 以下）。油圧チャックは、中の油の圧力で薄い壁を内側へふくらませてつかむ（3μm 以下、減衰が良い）。焼ばめホルダは、加熱して広げた穴に工具を入れ、冷えて締まる力でつかむ（3μm 以下、細くて干渉しにくい）。数値は目安。")

@add("cutting-tools", "t-types")
def fig_tooltypes():
    o = view(20, 22, "主な切削工具（横から）")
    base = 250
    o += txt(130, 62, "旋盤（工作物が回る）", "acc", "middle") + line(30, 72, 236, 72, "x-gh")
    o += txt(460, 62, "マシニングセンタ（工具が回る）", "acc", "middle") + line(262, 72, 660, 72, "x-gh")
    o += tool_turn(46, base - 40, 0, 1.2) + txt(82, base + 26, "外径バイト", "sm", "middle")
    o += rect(156, base - 46, 80, 16, "x-dk", 2) + poly([(146, base - 50), (162, base - 50), (162, base - 34), (152, base - 34)], "x-tl") + txt(190, base + 26, "ボーリングバー", "sm", "middle")
    o += rect(278, base - 150, 26, 66, "x-dkv") + rect(258, base - 86, 66, 34, "x-dk", 3)
    for i in range(4): o += rect(259 + i * 17, base - 54, 10, 8, "x-tl")
    o += txt(291, base + 26, "正面フライス", "sm", "middle")
    o += endmill(378, base - 40, 22, 70, 50, False) + txt(378, base + 26, "エンドミル", "sm", "middle")
    o += endmill(462, base - 52, 24, 58, 50, False) + path(f"M450 {base - 52} A12 12 0 0 0 474 {base - 52}Z", "x-tlv") + txt(462, base + 26, "ボールエンドミル", "sm", "middle")
    o += drill(548, base - 40, 18, 120) + txt(548, base + 26, "ドリル", "sm", "middle")
    x = 628
    o += rect(x - 8, base - 160, 16, 60, "x-stv")
    for i in range(9): o += poly([(x - 10, base - 100 + i * 7), (x + 10, base - 100 + i * 7 + 3), (x + 10, base - 100 + i * 7 + 6), (x - 10, base - 100 + i * 7 + 3)], "x-stv")
    o += txt(x, base + 26, "タップ", "sm", "middle")
    o += line(30, base, 660, base, "x-gh")
    return figure(690, 296, "主な切削工具", o,
                  "旋盤では工作物が回り、外径バイトやボーリングバーの刃先（金色のチップ）が当たって削る。マシニングセンタでは工具が回り、平面は正面フライス、側面・溝はエンドミル、曲面はボールエンドミル、穴はドリル、めねじはタップで削る。")

@add("cutting-tools", "t-chip")
def fig_chips():
    o = view(20, 22, "切りくずの形")
    def cshape(x, y, s=1.0):
        pts = [(x + s * 14 * math.cos(t) , y + s * 10 * math.sin(t) - s * t * 2) for t in [i * .25 for i in range(20)]]
        return pline(pts, "x-chip")
    # good: C / 6 / 9 shapes
    for i, (x, y) in enumerate([(70, 120), (110, 150), (150, 110), (100, 90), (160, 160)]):
        o += path(f"M{x} {y} a14 14 0 1 1 6 18", "x-chip")
    o += txt(110, 220, "C形・6の字・9の字", "acc", "middle") + txt(110, 240, "扱いやすい", "sm", "middle")
    # long ribbon
    pts = [(250 + i * 4, 140 + 30 * math.sin(i * .5) + i * .6) for i in range(40)]
    o += pline(pts, "x-chip")
    o += txt(330, 220, "長くつながる", "ngt", "middle") + txt(330, 240, "絡む → 送りを上げる・ブレーカを替える", "sm", "middle")
    # needle / dust
    k = 3
    for i in range(36):
        k = (k * 1103515245 + 12345) % 2147483648
        x = 480 + (k % 100); k = (k * 1103515245 + 12345) % 2147483648; y = 100 + (k % 90)
        o += line(x, y, x + 5, y + 2, "x-chip")
    o += txt(530, 220, "細かく砕ける（鋳鉄）", "sm", "middle") + txt(530, 240, "き裂型", "sm", "middle")
    return figure(640, 260, "切りくずの形の見分け方", o,
                  "旋削で扱いやすいのは、数cmで切れる C形・6の字・9の字の切りくず（左）。長くつながると工作物や工具に絡む（中）。チップブレーカには使える切込みと送りの範囲があり、その外では切りくずが切れない。目安として、切込みはノーズR以上、送りはノーズRの半分以下にとる。")

@add("surface-roughness", "sr-theory")
def fig_rz():
    o = view(20, 22, "工具が通った跡（断面、高さを誇張）")
    yb, f, r = 214, 120, 130
    yc = yb - r
    hw = math.asin((f / 2) / r)
    surf = []
    for k in range(5):
        cx = 80 + k * f
        for i in range(21):
            t = -hw + 2 * hw * i / 20
            surf.append((cx + r * math.sin(t), yc + r * math.cos(t)))
    o += poly(surf + [(surf[-1][0], 280), (surf[0][0], 280)], "x-cut")
    o += pline(surf, "x-mfe")
    cx = 80 + 2 * f
    o += pline([(cx + r * math.sin(math.radians(a)), yc + r * math.cos(math.radians(a))) for a in range(-100, 101, 5)], "x-gh") + circ(cx, yc, 2.5, "x-ld")
    a0, a1 = math.radians(-35), math.radians(35)
    arc = [(cx + r * math.sin(a0 + (a1 - a0) * i / 16), yc + r * math.cos(a0 + (a1 - a0) * i / 16)) for i in range(17)]
    o += poly([(cx - 110, yc + 30), (cx - 70, yc - 20), (cx + 80, yc - 20), (cx + 110, yc + 30)] + arc[::-1], "x-tl")
    o += pline([(cx, yc), (cx + r * math.sin(a1 * .6), yc + r * math.cos(a1 * .6))], "x-dim") + txt(cx + 30, yc + 56, "r", "b on")
    o += dim(80 + f, yb + 46, 80 + 2 * f, yb + 46, "送り f", (0, 16), "b on")
    hpk = r - r * math.cos(hw)
    xp = 80 + 3.5 * f
    o += line(xp - 30, yb - hpk, xp + 40, yb - hpk, "x-gh") + line(xp + 10, yb, xp + 40, yb, "x-gh")
    o += dim(xp + 34, yb - hpk, xp + 34, yb, "", (0, 0)) + txt(xp + 42, yb - hpk / 2 + 4, "Rz", "b")
    o += callout(cx - 40, yc - 10, 170, 60, "ノーズR r（刃先の丸み）", "end", "sm")
    o += txt(330, 318, "Rz（理論）≒ f² ÷ (8 × r)　送りを半分にすると 1/4", "ttl", "middle")
    return figure(660, 334, "送りとノーズRで決まる理論粗さ", o,
                  "旋削の仕上げ面には、刃先の丸み（ノーズR）の円弧が送りの間隔で並んだ山が残る。山の高さ（理論粗さ）は送りの2乗に比例し、ノーズRに反比例する。例：f＝0.2mm、r＝0.8mm で約 6.25μm（Ra はおよそその 1/4）。")


# ================================================================ NC, CAM, setup
@add("nc-programming", "n-radius")
def fig_g41():
    o = view(20, 22, "上から見た図（外側の輪郭を G41 で削る）")
    x, y, w, h, R = 150, 90, 260, 150, 22
    o += rect(x, y, w, h, "x-top", 10) + txt(x + w / 2, y + h / 2 + 4, "工作物", "sm on", "middle")
    o += rect(x, y, w, h, "x-mfe", 10)
    o += rect(x - R, y - R, w + 2 * R, h + 2 * R, "x-gh", 10 + R)
    for px, py in [(x + 70, y - R), (x + w + R, y + 80), (x + 140, y + h + R), (x - R, y + 60)]:
        o += circ(px, py, R, "x-ste") + circ(px, py, 2.5, "x-ld")
    o += arrow(x + 110, y - R, x + 170, y - R) + arrow(x + w + R, y + 110, x + w + R, y + 140)
    o += arrow(x + 110, y + h + R, x + 60, y + h + R) + arrow(x - R, y + 40, x - R, y + 10)
    o += rot(x + 70, y - R, 30, 30, 200, 330)
    o += callout(x + w / 2 + 30, y, 520, 70, "プログラムの形（図面どおり）", "start", "acc")
    o += callout(x + w + R, y + 30, 520, 120, "工具中心の通り道（半径分ずれる）", "start", "sm")
    o += txt(520, 176, "G41：進む向きの左に寄せる", "ttl") + txt(520, 196, "主軸正転（M03）で時計回り", "sm") + txt(520, 214, "→ ダウンカット", "sm")
    o += txt(520, 248, "G42：右に寄せる（アップカット）", "sm")
    return figure(760, 300, "工具径補正 G41", o,
                  "プログラムは図面の形（青）のまま書き、工具の半径の分は径補正で外へずらす（点線が工具中心の通り道）。G41 は進む向きの左に工具を寄せる。主軸を正転させ、外側の輪郭を時計回りに G41 で削るとダウンカットになる。")

@add("cam-toolpaths", "c-rough")
def fig_rough():
    o = view(20, 22, "上から見た図")
    o += txt(170, 50, "等高線荒取り（オフセット）", "ttl", "middle") + txt(500, 50, "トロコイド（溝を削る）", "ttl", "middle")
    for k in range(5):
        i = k * 16
        o += rect(60 + i, 80 + i, 220 - 2 * i, 160 - 2 * i, "x-ar" if k else "x-mfe", 14)
    o += rect(360, 120, 290, 90, "x-top", 4)
    o += rect(360, 120, 290, 90, "x-gh", 4)
    pts = [(390 + 3.2 * t + 26 * math.cos(t), 165 + 26 * math.sin(t)) for t in [i * .12 for i in range(0, 520)]]
    pts = [p for p in pts if p[0] < 628]
    o += pline(pts, "x-ar")
    o += circ(pts[-1][0], pts[-1][1], 14, "x-ste")
    o += txt(170, 276, "形に沿って層ごとに外へ広げる", "sm", "middle")
    o += txt(505, 240, "円を描きながら進む：径方向の切込みは", "sm", "middle") + txt(505, 258, "工具径の5〜15%、軸方向は深く（目安）", "sm", "middle")
    return figure(700, 290, "等高線荒取りとトロコイド", o,
                  "等高線荒取りは、高さを一定ずつ下げながら、形に沿って層ごとに削る（左）。トロコイドは、径方向の切込みを工具径の 5〜15% に抑え、円を描きながら進むので、工具の長い刃を深く使える。溝や難削材に向く（右）。数値は目安。")

@add("cam-toolpaths", "c-finish")
def fig_finish():
    o = view(20, 22, "横から見た図（山形の面と、工具が通る位置）")
    def profile(x0):
        # flat top + steep walls
        return [(x0, 230), (x0 + 50, 230), (x0 + 80, 110), (x0 + 200, 100), (x0 + 230, 230), (x0 + 280, 230)]
    def yat(pr, x):
        for (x1, y1), (x2, y2) in zip(pr, pr[1:]):
            if x1 <= x <= x2: return y1 + (y2 - y1) * (x - x1) / (x2 - x1)
    for x0, mode in ((40, "x"), (380, "z")):
        pr = profile(x0)
        o += poly(pr + [(x0 + 280, 250), (x0, 250)], "x-cut") + pline(pr, "x-ol")
        if mode == "x":
            for i in range(15):
                xx = x0 + 10 + i * 18.5; yy = yat(pr, xx)
                o += circ(xx, yy, 4, "x-ld")
            o += line(x0 + 50, 230, x0 + 80, 110, "x-ng") + line(x0 + 200, 100, x0 + 230, 230, "x-ng")
            o += txt(x0 + 140, 56, "走査線：横に等間隔", "ttl", "middle") + txt(x0 + 140, 282, "急な壁で間隔が開く（赤）", "ngt", "middle")
        else:
            for k in range(9):
                yy = 228 - k * 15
                for xx in (x0 + 50 + (230 - yy) * 30 / 120, x0 + 230 - (230 - yy) * 30 / 120):
                    if yy >= 100: o += circ(xx, yy, 4, "x-ld")
            o += line(x0 + 80, 110, x0 + 200, 100, "x-ng")
            o += txt(x0 + 140, 56, "等高線：高さを等間隔", "ttl", "middle") + txt(x0 + 140, 282, "平らな所で間隔が開く（赤）", "ngt", "middle")
    return figure(700, 300, "走査線と等高線の仕上げ", o,
                  "走査線は横に等間隔で通るので、急な壁で通る位置の間隔が開き、削り残しが大きくなる（左）。等高線は高さを等間隔にとるので、平らな所で間隔が開く（右）。金型の仕上げでは、傾きで2つを切り替える複合の経路を使う。")

@add("setup-reduction", "s-what")
def fig_setup():
    o = view(20, 22, "時間の流れ（左から右へ）")
    def bar(x, y, w, t, cls, tc="sm"):
        return rect(x, y, w, 30, cls, 4) + txt(x + w / 2, y + 20, t, tc, "middle")
    o += txt(30, 78, "改善前", "ttl")
    o += bar(110, 60, 120, "加工（前のロット）", "x-okf") + bar(230, 60, 300, "内段取り（機械が止まる）", "x-ngf") + bar(530, 60, 110, "加工", "x-okf")
    for i, t in enumerate(["準備", "載せ替え・原点", "試し削り"]):
        o += txt(250 + i * 100, 108, t, "sm")
    o += txt(30, 178, "改善後", "ttl")
    o += bar(110, 160, 120, "加工（前のロット）", "x-okf") + bar(230, 160, 120, "内段取り", "x-ngf") + bar(350, 160, 290, "加工（早く始まる）", "x-okf")
    o += rect(110, 200, 120, 26, "x-pt", 4) + txt(170, 218, "外段取り：準備", "sm", "middle")
    o += arrow(250, 112, 190, 198)
    o += txt(330, 258, "① 内段取りを外段取りに移す　② 残った内段取りを速くする", "acc", "middle")
    return figure(680, 280, "内段取りと外段取り", o,
                  "機械を止めないとできない作業が内段取り（赤）、機械が動いている間にできる作業が外段取り。治具や工具の準備を加工中に済ませておけば（外段取りに移す）、機械が止まる時間が短くなる。目標の一つは段取り10分未満（シングル段取り）。")

@add("other-machine-tools", "om-boring")
def fig_boring():
    o = view(20, 22, "横から見た図（横中ぐり盤）")
    base = 280
    o += rect(40, base, 620, 20, "x-pt", 3)
    o += rect(60, 60, 110, 220, "x-pt", 4) + txt(115, 76, "コラム", "sm", "middle")
    o += rect(150, 110, 90, 80, "x-dk", 4) + txt(195, 104, "主軸頭", "sm", "middle")
    o += rect(240, 128, 60, 44, "x-stv") + txt(270, 122, "クイル", "sm", "middle")
    o += rect(300, 138, 170, 24, "x-stv")
    o += poly([(470, 141), (480, 141), (482, 150), (480, 159), (470, 159)], "x-tl")
    o += pline([(300, 150), (380, 153), (470, 160)], "x-gh")
    o += rect(400, 96, 240, 184, "x-fr")
    o += rect(400, 138, 120, 24, "x-bore")
    o += arrow(320, 206, 400, 206) + txt(330, 224, "W：主軸を伸ばす", "acc")
    o += callout(440, 160, 500, 64, "伸ばすほどたわむ（点線、誇張）", "start", "ngt")
    return figure(700, 316, "横中ぐり盤の主軸", o,
                  "横中ぐり盤の主軸は、筒（クイル）の中から棒が伸びる二重の構造で、工作物を動かさずに深い穴まで削れる。ただし伸ばすほどたわんでびびりやすいので、仕上げは伸ばす量を小さくし、テーブルやコラムを寄せる。")

@add("accuracy-testing", "a-spindle")
def fig_spindle_runout():
    o = view(20, 22, "横から見た図（テストバーで振れを測る）")
    cy = 172
    o += rect(40, cy - 70, 120, 140, "x-pt", 4) + txt(100, cy - 78, "主軸", "sm", "middle")
    o += poly([(160, cy - 40), (200, cy - 22), (200, cy + 22), (160, cy + 40)], "x-dkv")
    o += shaft(200, cy, [(360, 44)])
    o += cl(30, cy, 600, cy)
    for x, t in ((220, "主軸端"), (520, "300mm 先")):
        o += rect(x - 6, cy - 92, 12, 70, "x-dk", 2) + circ(x, cy - 112, 22, "x-ste") + line(x, cy - 112, x + 12, cy - 124, "x-ar")
        o += txt(x, cy + 50, t, "b", "middle")
    o += dim(220, cy + 78, 520, cy + 78, "300", (0, -6))
    o += txt(360, 292, "2か所の差から傾きを読む", "acc", "middle")
    return figure(640, 304, "主軸の振れの測り方", o,
                  "テストバーを付けてダイヤルゲージで振れを、主軸端と 300mm 先の2か所で測り、その差から主軸の傾きを読む。ただし、ここで見る振れにはバー自体の偏心や取付けの誤差が混ざる。主軸そのものの回転の誤差は、回転誤差運動として別に評価する（ISO 230-7、最新版を確かめる）。")

@add("rigidity-thermal", "r-static")
def fig_loop():
    o = view(20, 22, "横から見た図（立形マシニングセンタ）")
    o += rect(60, 270, 480, 30, "x-pt", 3) + txt(300, 290, "ベッド", "sm", "middle")
    o += rect(400, 60, 90, 210, "x-pt", 4) + txt(445, 54, "コラム", "sm", "middle")
    o += rect(240, 80, 160, 60, "x-pt", 4) + txt(320, 112, "主軸頭", "sm", "middle")
    o += endmill(280, 200, 16, 30, 30, True)
    o += rect(120, 240, 260, 30, "x-dk", 3) + callout(140, 262, 80, 226, "テーブル", "end", "sm")
    o += block(200, 200, 130, 40, 0)
    loop = [(280, 196), (300, 150), (380, 110), (445, 110), (470, 240), (440, 285), (250, 285), (230, 250), (260, 210)]
    o += pline(loop + [loop[0]], "x-arm")
    o += arrow(250, 196, 274, 196, "x-arm", "x-ahm")
    o += txt(560, 120, "ループ剛性", "ttl") + txt(560, 140, "工具→主軸→コラム→", "sm") + txt(560, 158, "ベッド→テーブル→", "sm") + txt(560, 176, "治具→工作物→工具", "sm")
    o += txt(560, 214, "20N/μm なら", "sm") + txt(560, 232, "1,000N で 50μm たわむ", "acc")
    return figure(720, 310, "ループ剛性", o,
                  "削る力は、工具から主軸・コラム・ベッド・テーブル・治具・工作物をぐるりと回って工具に戻る（赤の輪）。この輪全体のたわみにくさがループ剛性で、いちばん弱い所が全体を決める。20N/μm なら 1,000N の切削力で 50μm たわむ（目安）。")
