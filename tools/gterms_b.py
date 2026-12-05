# -*- coding: utf-8 -*-
"""Glossary figures, part B: cutting (2026-12-05). FIG[term id] -> figure HTML. Rules: see gtk.py."""
import math
from gtk import *
import figs_a, figs_b, figs_c

FIG = {}
def add(*ids):
    def deco(f):
        for i in ids: FIG[i] = f
        return f
    return deco
def ref(i, f): FIG[i] = f

ref("chip", figs_b.fig_chips)
ref("nose-radius", figs_b.fig_rz)
ref("die-clearance", figs_c.fig_clearance)
ref("springback", figs_c.fig_springback)
ref("shrink-fit-holder", figs_b.fig_holders)
ref("hydraulic-chuck", figs_b.fig_holders)
ref("mql", figs_c.fig_mql)

# ---------------------------------------------------------------- orthogonal cutting, close to the edge (section)
TIP = (260, 180)
def rake_x(y): return 260 + 19 * (180 - y) / 134          # the rake face runs from the tip (260,180) to (279,46)
def flank_y(x): return 180 - (x - 260) * .105              # the flank rises at about 6° behind the tip

def ortho(tool=True, chip="normal", work_extra="", arrow_=True):
    """section through the cutting edge: work hatched, tool gold, chip warm-hatched. The tool moves to the left."""
    o = view(20, 22, "刃先の近くの断面（拡大）")
    o += poly([(30, 150), (225, 150), (260, 180), (490, 180), (490, 232), (30, 232)], "x-cut") + work_extra
    if chip == "normal":
        o += path("M260 180 L225 150 C212 108 232 66 270 52 L276 72 C254 80 250 104 268 118 Z", "x-cutw")
    if tool:
        o += poly([TIP, (279, 46), (430, 46), (430, flank_y(430))], "x-tl") + callout(400, 80, 446, 80, "工具", "start", "sm")
    if arrow_:
        o += arrow(196, 122, 110, 122) + txt(153, 112, "工具が進む向き", "sm", "middle")
    return o

@add("specific-cutting-force")
def f_kc():
    o = ortho()
    o += dim(60, 150, 60, 180, "", (0, 0)) + txt(68, 170, "h（削る厚さ＝送り）", "sm on")
    o += arrow(300, 32, 380, 32) + txt(388, 36, "主分力 Fc", "acc")
    o += txt(40, 258, "Fc ＝ kc × 切込み × 送り", "b")
    o += txt(40, 278, "kc：比切削抵抗（N/mm²）。炭素鋼で約 2,000〜2,500（目安）", "sm")
    return T(520, 296, "比切削抵抗", o, "比切削抵抗 kc は、削り取る層の断面積（切込み × 送り）1mm² あたりにかかる主分力。主分力 Fc ＝ kc × 断面積、切削動力 ＝ Fc × 切削速度で、必要な主軸の動力を見積もる。値は材料と削る厚さで変わり、薄く削るほど大きくなる（目安）。")

@add("flank-wear")
def f_flank():
    o = view(20, 22, "逃げ面を正面から見た図（拡大）")
    o += rect(70, 70, 280, 170, "x-tlv", 4)
    o += line(70, 70, 350, 70, "x-mfe")
    band = [(70, 70), (270, 70), (270, 98), (240, 100), (200, 96), (160, 99), (120, 97), (90, 98), (70, 96)]
    o += poly(band, "x-ngf")
    o += poly([(270, 70), (292, 70), (292, 118), (270, 112)], "x-ngf")
    o += dim(54, 70, 54, 98, "", (0, 0)) + txt(48, 90, "VB", "b", "end")
    o += line(281, 50, 281, 256, "x-gh")
    o += callout(281, 118, 330, 210, "切込みの境（深くえぐれやすい）", "start", "sm")
    o += callout(160, 70, 120, 46, "切れ刃", "start", "acc")
    o += callout(200, 90, 370, 120, "逃げ面摩耗の帯", "start", "ngt")
    o += txt(374, 146, "VB 0.2〜0.3mm で", "sm") + txt(374, 164, "交換（目安）", "sm")
    return T(520, 290, "逃げ面摩耗", o, "逃げ面摩耗は、刃先の下側（逃げ面）が削った面とこすれて、帯のようにすり減ること。帯の幅 VB で工具の寿命を判定する（仕上げで 0.2mm、荒で 0.3〜0.4mm 程度が目安）。VB が増えると寸法が変わり、面が荒れ、切削抵抗と熱が増える。")

@add("crater-wear")
def f_crater():
    o = ortho()
    o += poly([(rake_x(152), 152), (288, 140), (290, 116), (rake_x(102), 102)], "x-ngf")
    o += callout(288, 128, 300, 262, "クレータ（すくい面のくぼみ）", "start", "ngt")
    o += callout(226, 96, 160, 70, "切りくず", "end", "sm")
    return T(520, 280, "クレータ摩耗", o, "クレータ摩耗は、すくい面の刃先から少し離れた所が、流れる切りくずの熱と摩擦でくぼむ摩耗。高い切削速度で鋼を削るときに出やすい。深くなると刃先が弱くなって欠ける。速度を下げるか、熱に強いコーティング（Al₂O₃ など）の材種にする。")

@add("built-up-edge")
def f_bue():
    o = ortho()
    o += poly([(259, 182), (244, 174), (240, 160), (248, 150), (rake_x(146), 146)], "x-ngf")
    o += pline([(262, 182)] + [(270 + k * 9, 182 + (3 if k % 2 else -1)) for k in range(25)], "x-ng")
    o += callout(244, 164, 40, 262, "構成刃先（溶着した材料）", "start", "ngt")
    o += callout(380, 184, 500, 262, "面がむしれて荒れる", "end", "ngt")
    return T(520, 280, "構成刃先", o, "構成刃先は、削った材料が刃先に溶着して、刃の一部のように付いたもの。付いたり取れたりを繰り返すので、寸法がぶれ、面がむしれる。低い切削速度で、軟鋼・アルミ・ステンレスを削るときに出やすい。速度を上げる、すくい角の大きい鋭い刃にする、潤滑をよくする。")

@add("chip-breaker")
def f_breaker():
    o = ortho(tool=False, chip="none")
    o += poly([TIP, (rake_x(168), 168), (280, 150), (rake_x(128), 128), (279, 46), (430, 46), (430, flank_y(430))], "x-tl") + callout(400, 80, 446, 80, "工具", "start", "sm")
    o += path("M260 180 L225 150 C200 118 214 88 246 90 L252 106 C236 106 234 126 262 156 Z", "x-cutw")
    for x, y, a in ((170, 80, 20), (138, 60, -30)):
        o += path(f"M{x} {y} a 14 14 0 1 1 18 8 l -4 -6 a 8 8 0 1 0 -10 -4 Z", "x-cutw")
    o += callout(276, 152, 260, 262, "ブレーカ（溝）で切りくずを強く曲げる", "start", "acc")
    o += callout(176, 74, 90, 40, "短く折れた切りくず", "start", "sm")
    return T(520, 280, "チップブレーカ", o, "チップブレーカは、刃先のすぐ後ろに付けた溝や段。流れ出る切りくずを強く曲げて、短く折る。長い切りくずが工作物や工具に絡むのを防ぐ。送りと切込みに合う形を選ぶ（仕上げ用・中切削用・荒用）。")

@add("work-hardening")
def f_work_hard():
    o = ortho()
    o += rect(30, 150, 195, 8, "x-ngf") + rect(260, 180, 230, 8, "x-ngf")
    o += callout(100, 154, 60, 60, "前の刃で硬くなった層", "start", "ngt")
    o += callout(400, 186, 500, 252, "削った面もまた硬くなる", "end", "ngt")
    o += txt(500, 282, "硬化層より深く、送りを止めずに削る", "acc", "end")
    return T(520, 290, "加工硬化", o, "加工硬化は、金属が変形を受けて硬くなる現象。ステンレス（オーステナイト系）やニッケル合金では、削った面が硬くなり、次の刃先を傷める。硬くなった層をこすらないよう、切込みと送りを小さくしすぎず、刃先を止めずに削る。")

@add("free-cutting")
def f_free():
    inc = ""
    k = 7
    for i in range(26):
        k = (k * 1103515245 + 12345) % 2147483648
        x = 40 + (k % 430); y = 190 + (k // 430) % 36
        if x < 460: inc += ell(x, y, 7, 2, "x-dk")
    o = ortho(chip="none", work_extra=inc)
    for k, (x, y) in enumerate(((246, 150), (232, 116), (238, 84))):
        o += poly([(x, y), (x + 22, y + 6), (x + 30, y - 22), (x + 6, y - 28)], "x-cutw")
    o += callout(120, 200, 70, 262, "MnS・鉛などの介在物（切りくずの切れ目になる）", "start", "sm")
    o += callout(244, 96, 170, 60, "切りくずが短く切れる", "end", "acc")
    return T(520, 280, "快削鋼", o, "快削鋼は、硫黄（MnS）・鉛などを加えて削りやすくした鋼。材料の中の小さな粒（介在物）が切りくずの切れ目になり、切りくずが短く切れ、工具も長持ちする。自動旋盤で量産する小物部品に使う。強さや溶接性は普通の鋼より劣ることがある。")

# ---------------------------------------------------------------- speeds and feeds
@add("cutting-speed")
def f_vc():
    cx, cy, r = 170, 160, 100
    o = view(20, 22, "工作物を軸の方向から見た図（旋削）")
    o += circ(cx, cy, r, "x-ste") + circ(cx, cy, 5, "x-ld")
    o += poly([(cx + r + 1, cy), (cx + r + 20, cy - 12), (cx + r + 46, cy - 12), (cx + r + 46, cy + 10), (cx + r + 18, cy + 10)], "x-tl")
    o += rect(cx + r + 46, cy - 14, 80, 26, "x-dkv", 2)
    o += arrow(cx + r - 14, cy - 50, cx + r - 14, cy + 40) + txt(cx + r - 22, cy + 4, "V", "acc on", "end")
    o += rot(cx, cy, r + 18, r + 18, 200, 280)
    o += dim(cx - r, cy + r + 18, cx + r, cy + r + 18, "D", (0, -6), "b")
    o += txt(310, 210, "V ＝ π × D × n ÷ 1000", "b")
    o += txt(310, 230, "V：切削速度（m/min）", "sm") + txt(310, 246, "D：直径（mm）　n：回転数（min⁻¹）", "sm")
    o += txt(310, 266, "例：D 50mm・1,000 min⁻¹", "sm") + txt(310, 282, "　→ 約157 m/min", "sm")
    return T(520, 300, "切削速度", o, "切削速度は、刃先が材料の表面を進む速さ（m/min）。V ＝ π × D × n ÷ 1000 で、同じ回転数でも直径が大きいほど速くなる。工具メーカーは材料ごとに推奨の切削速度を出しているので、そこから回転数を逆算する。")

@add("feed")
def f_feed():
    o = view(20, 22, "旋削（上から見た図）") + view(280, 22, "ミーリング（上から見た図）")
    cy = 140
    o += shaft(30, cy, [(110, 84), (110, 64)])
    for k in range(10): o += line(150 + k * 10, cy - 32, 150 + k * 10, cy + 32, "x-gh")
    o += poly([(140, cy + 32), (152, cy + 46), (152, cy + 70), (134, cy + 70), (128, cy + 46)], "x-tl")
    o += arrow(172, cy + 86, 116, cy + 86) + txt(144, cy + 106, "送り", "acc", "middle")
    o += dim(160, cy - 44, 170, cy - 44, "", (0, 0)) + txt(165, cy - 52, "f", "b", "middle")
    o += txt(30, 280, "f：1回転で進む距離（mm/rev）", "sm")
    cx = 390
    o += rect(300, cy + 30, 200, 70, "x-top")
    for dx, cls in ((-16, "x-gh"), (0, "x-ol")):
        o += circ(cx + dx, cy, 50, cls)
    o += circ(cx, cy, 50, "x-tl")
    for k in range(4):
        a = math.radians(45 + 90 * k)
        o += line(cx + 24 * math.cos(a), cy + 24 * math.sin(a), cx + 50 * math.cos(a), cy + 50 * math.sin(a), "x-fl")
    o += rot(cx, cy, 62, 62, 200, 290)
    o += arrow(cx + 60, cy - 70, cx + 110, cy - 70) + txt(cx + 85, cy - 78, "送り", "acc", "middle")
    o += dim(cx - 16, cy + 60, cx, cy + 60, "", (0, 0)) + txt(cx - 8, cy + 76, "fz", "b on", "middle")
    o += txt(300, 262, "fz：1刃あたりの送り（mm/刃）", "sm") + txt(300, 280, "送り速度 F ＝ fz × 刃数 × 回転数", "sm")
    return T(520, 300, "送り", o, "送りは、工具を材料に対して進める量。旋削では1回転あたりの送り f（mm/rev）、ミーリングでは1刃あたりの送り fz（mm/刃）で考え、機械には送り速度 F（mm/min）で指令する。送りを上げると能率は上がるが、面は荒れる（理論粗さは送りの2乗に比例）。")

@add("depth-of-cut")
def f_ap():
    cy = 170
    o = view(20, 22, "横から見た図（旋削）")
    o += shaft(40, cy, [(220, 140), (220, 96)])
    o += poly([(262, cy - 70), (280, cy - 90), (300, cy - 90), (300, cy - 76), (276, cy - 62)], "x-tl")
    o += rect(300, cy - 104, 30, 36, "x-dkv", 2)
    o += line(262, cy - 70, 262, cy - 48, "x-mfe")
    o += dim(240, cy - 70, 240, cy - 48, "", (0, 0)) + txt(234, cy - 54, "ap", "acc on", "end")
    o += dim(24, cy - 70, 24, cy + 70, "", (0, 0)) + txt(30, cy + 90, "D", "b")
    o += dim(474, cy - 48, 474, cy + 48, "", (0, 0)) + txt(480, cy + 4, "d", "b")
    o += arrow(250, cy - 100, 200, cy - 100)
    o += txt(225, cy - 108, "送り", "acc", "middle")
    o += txt(500, 282, "ap ＝ (D − d) ÷ 2　荒 2〜5mm、仕上げ 0.2〜0.5mm（鋼の旋削の目安）", "sm", "end")
    o += cl(20, cy, 500, cy)
    return T(520, 300, "切込み", o, "切込み ap は、1回の加工で削り取る厚さ。旋削では半径で数え、直径 D を d にするなら ap ＝ (D − d) ÷ 2。荒加工は深く切り込んで回数を減らし、仕上げは浅くして寸法と面を整える。")

@add("stock-allowance")
def f_stock():
    o = view(20, 22, "部品の表面近くの断面（厚さは誇張）")
    o += rect(40, 170, 440, 100, "x-cut")
    o += rect(40, 140, 440, 30, "x-okf")
    o += line(40, 170, 480, 170, "x-mfe")
    o += pline([(40, 104), (480, 104)], "x-gh")
    o += callout(120, 104, 60, 70, "素材の面", "start", "sm")
    o += callout(200, 140, 200, 70, "前の工程（旋削）の面", "start", "sm")
    o += callout(320, 155, 330, 70, "取り代：次の工程で削る厚さ", "start", "acc")
    o += callout(420, 170, 470, 290, "図面の寸法（仕上がり）", "end", "acc")
    o += txt(60, 230, "例：旋削 → 研削　直径で 0.2〜0.4mm", "sm on") + txt(60, 248, "　　鍛造 → 旋削　片側 2〜3mm（目安）", "sm on")
    return T(520, 300, "取り代", o, "取り代は、次の工程で削り取るために、あらかじめ残しておく厚み。少なすぎると前の工程の傷・ひずみ・熱処理の変形が取り切れず、多すぎると時間と工具がかかる。熱処理で変形する部品は、その分を見込んで多めに残す。")

@add("chatter")
def f_chatter():
    o = view(20, 22, "削った壁を正面から見た図")
    o += rect(40, 150, 440, 110, "x-fr")
    for k in range(20):
        x = 50 + k * 11
        o += pline([(x, 152), (x + 4, 200), (x, 258)], "x-ng")
    o += rect(300, 150, 180, 110, "x-top")
    o += endmill(290, 262, 30, 110, 40, True)
    o += arrow2(244, 200, 336, 200)
    o += callout(336, 200, 360, 120, "工具や工作物が振動する", "start", "ngt")
    o += callout(120, 220, 60, 286, "面に規則正しい模様（びびりマーク）", "start", "ngt")
    o += txt(500, 286, "まだ削っていない面", "sm", "end")
    return T(520, 300, "びびり", o, "びびりは、加工中に工具や工作物が振動し、面に規則正しい模様が付く現象。工具の突出しが長い、薄い工作物、回転数が悪い所に当たっている、などで起きる。突出しを短くする、回転数を変える（安定ポケットへ）、切込みを減らす、クランプを固くする。")

@add("tool-life")
def f_tool_life():
    o = view(20, 22, "逃げ面摩耗の進み方")
    X = lambda t: 70 + t * 10
    Y = lambda v: 250 - v * 380
    o += axes(70, 250, 410, 210, "", "逃げ面摩耗 VB（mm）") + txt(480, 284, "切削時間（min）", "sm", "end")
    f = lambda t: .08 * (1 - math.exp(-t / 2)) + .006 * t + .002 * math.exp((t - 25) / 2.5)
    o += curve(f, 0, 33.5, X, Y)
    o += line(70, Y(.3), 460, Y(.3), "x-ng") + txt(460, Y(.3) - 8, "交換の目安 VB 0.3mm", "ngt", "end")
    o += line(X(31.8), Y(.3), X(31.8), 250, "x-gh") + txt(X(31.8), 268, "工具寿命 T", "acc", "middle")
    o += txt(X(2), Y(.1) - 6, "初期摩耗", "sm") + txt(X(14), Y(.2) + 22, "定常摩耗（ゆっくり）", "sm") + txt(X(27) - 6, Y(.36), "急に進む", "sm", "end")
    for t in (0, 10, 20): o += txt(X(t), 266, str(t), "sm", "middle")
    return T(520, 290, "工具寿命", o, "工具寿命は、工具が使えなくなるまでの時間や加工数。逃げ面摩耗 VB が決めた値（例：0.3mm）に達するまでの時間で決めることが多い。量産では、寸法・面・切りくずの変化で判定し、余裕を見て加工数で交換する（目安）。")

@add("overhang")
def f_overhang():
    o = view(20, 22, "横から見た図")
    for cx, L, lab in ((150, 70, "短い"), (370, 140, "長い（2倍）")):
        o += rect(cx - 40, 40, 80, 50, "x-dkv", 4)
        o += endmill(cx, 90 + L, 22, L - 30, 30, False)
        o += dim(cx - 52, 90, cx - 52, 90 + L, "", (0, 0)) + txt(cx - 58, 90 + L / 2 + 4, "L", "b", "end")
        o += txt(cx, 268, lab, "b", "middle")
    o += pline([(359, 90), (362, 160), (378, 230)], "x-gh")
    o += arrow(382, 230, 404, 230, "x-arm", "x-ahm") + txt(410, 234, "たわみ δ", "ngt")
    o += txt(500, 290, "たわみは L の3乗に比例：L が2倍なら δ は8倍", "sm", "end")
    o += callout(150, 66, 220, 30, "ホルダ（保持するところ）", "start", "sm")
    return T(520, 300, "突出し", o, "突出しは、工具や工作物が、つかんでいる所から飛び出している長さ。たわみは突出しの3乗に比例するので、2倍にすると8倍たわむ。びびりや寸法の狂いが出たら、まず突出しを短くできないかを見る。工具では L/D（突出し÷直径）が4を超えると注意（目安）。")

# ---------------------------------------------------------------- holes and threads
def thread_wall(x0, x1, y, p, h, up=True, cls="x-cut"):
    """a thread profile along a wall (60° vees), material on one side"""
    pts = []
    x = x0
    while x < x1 - 1e-6:
        pts += [(x, y), (x + p / 2, y + (h if up else -h))]
        x += p
    pts += [(x1, y)]
    return pts

@add("pilot-hole")
def f_pilot():
    o = view(20, 22, "断面（下穴とタップ）")
    for x0, t in ((50, "① 下穴をあける"), (290, "② タップでねじを切る")):
        o += txt(x0 + 90, 50, t, "ttl", "middle")
        o += rect(x0, 70, 180, 190, "x-cut")
        o += rect(x0 + 62, 70, 56, 160, "x-bore")
        o += poly([(x0 + 62, 230), (x0 + 118, 230), (x0 + 90, 246)], "x-bore")
    for side, xs in ((-1, 352), (1, 408)):
        pts = []
        for k in range(14):
            y = 80 + k * 10
            pts += [(xs, y), (xs + side * -7, y + 5)]
        o += pline(pts + [(xs, 220)], "x-mfe")
    o += dim(112, 266, 168, 266, "", (0, 0)) + txt(140, 284, "下穴 8.5mm", "acc", "middle")
    o += txt(380, 284, "M10×1.5 のめねじ", "acc", "middle")
    return T(520, 300, "下穴", o, "下穴は、ねじを切る前や大きな穴を仕上げる前にあけておく穴。切削タップの下穴は、およそ「呼び径 − ピッチ」（M10×1.5 なら 8.5mm、目安）。小さすぎるとタップが折れやすく、大きすぎるとねじ山が低くなる。")

@add("rigid-tapping")
def f_rigid():
    cx = 200
    o = view(20, 22, "断面（主軸・タップ・穴）")
    o += rect(cx - 60, 30, 120, 60, "x-pt", 4) + rect(cx - 16, 90, 32, 20, "x-stv")
    o += rect(cx - 12, 110, 24, 60, "x-tlv")
    for k in range(8): o += line(cx - 12, 172 + k * 9, cx + 12, 176 + k * 9, "x-fl")
    o += poly([(cx - 12, 170), (cx + 12, 170), (cx + 12, 244), (cx, 252), (cx - 12, 244)], "x-tlv")
    for k in range(8): o += line(cx - 12, 176 + k * 9, cx + 12, 180 + k * 9, "x-fl")
    o += rect(60, 200, 300, 80, "x-cut") + rect(cx - 13, 200, 26, 70, "x-bore")
    o += poly([(cx - 12, 200), (cx + 12, 200), (cx + 12, 244), (cx, 252), (cx - 12, 244)], "x-tlv")
    o += rot(cx, 100, 30, 8, 200, 340) + txt(cx + 40, 92, "回転 n", "acc")
    o += arrow(cx + 50, 130, cx + 50, 180) + txt(cx + 58, 160, "送り F", "acc")
    o += txt(330, 70, "F ＝ n × P（ピッチ）", "b") + txt(330, 92, "例：M10×1.5、500 min⁻¹", "sm") + txt(330, 110, "→ 750 mm/min", "sm")
    o += txt(330, 140, "穴の底で、回転と送りを", "sm") + txt(330, 158, "同時に止めて逆に回す", "sm")
    return T(520, 300, "同期タップ", o, "同期タップは、主軸の回転と Z の送りを、ねじのピッチどおりに正確に合わせて（F ＝ n × P）ねじを切る方式。浮動式のタップホルダが要らず、深さと速さが安定する。穴の底で回転と送りを同時に止め、逆転して抜く。")

@add("thread-engagement")
def f_engage():
    o = view(20, 22, "めねじとおねじの断面（拡大）")
    p, yR, yM, yc, t = 80, 100, 143, 126, .577     # root of the nut (major dia), basic crest (minor dia), actual crest, tan 30°
    hw = lambda y: 10 + (yM - y) * t
    nut = [(30, 50)]
    for k in range(-1, 6):
        xc = 70 + k * p
        nut += [(xc - 34.8, yR), (xc - hw(yc), yc), (xc + hw(yc), yc), (xc + 34.8, yR)]
    nut = [(max(30, min(490, x)), y) for x, y in nut] + [(490, yR), (490, 50)]
    bolt = [(30, 250)]
    for k in range(-1, 6):
        xb = 110 + k * p
        bolt += [(xb - 36.7, 158), (xb - 5, 103), (xb + 5, 103), (xb + 36.7, 158)]
    bolt = [(max(30, min(490, x)), y) for x, y in bolt] + [(490, 158), (490, 250)]
    o += poly(bolt, "x-st") + poly(nut, "x-cut")
    for k in range(0, 6):
        xc = 70 + k * p
        o += pline([(xc - hw(yc), yc), (xc - 10, yM), (xc + 10, yM), (xc + hw(yc), yc)], "x-gh")
        o += line(xc - hw(yc), yc, xc + hw(yc), yc, "x-mfe")
    o += dim(500, yR, 500, yM, "", (0, 0)) + dim(486, yR, 486, yc, "", (0, 0))
    o += callout(230, yc, 40, 284, "下穴の大きさで決まる山の先", "start", "acc")
    o += callout(310, yM, 300, 284, "基準の山の先（100%）", "start", "sm")
    o += txt(40, 40, "ひっかかり率 ＝ 残っている山の高さ ÷ 基準の山の高さ（図は約60%）", "sm")
    o += txt(250, 210, "おねじ", "sm on", "middle") + txt(250, 72, "めねじ（ナット側）", "sm on", "middle")
    return T(520, 300, "ひっかかり率", o, "ひっかかり率は、めねじの山の高さのうち、実際に山として残っている割合。下穴を大きくすると山の先が削られて率が下がる。75%前後でも強さはほとんど落ちず、タップは楽になる（目安）。かみ合う長さや材料の強さで決める。")

@add("form-tap")
def f_form_tap():
    o = view(20, 22, "穴の壁の断面（拡大）")
    o += txt(140, 50, "切削タップ", "ttl", "middle") + txt(380, 50, "盛上げタップ", "ttl", "middle")
    o += rect(30, 170, 220, 100, "x-cut") + rect(270, 170, 220, 100, "x-cut")
    o += poly([(110, 110), (170, 110), (140, 196)], "x-tl")
    o += path("M126 168 C 110 150, 100 130, 116 116 L 122 124 C 112 136, 120 150, 134 160 Z", "x-cutw")
    o += callout(108, 130, 60, 80, "切りくずが出る", "start", "sm")
    o += path("M340 110 L420 110 L396 186 Q380 202 364 186 Z", "x-tl")
    o += path("M320 170 Q336 170 350 156 L 356 170 Z", "x-okf") + path("M440 170 Q424 170 410 156 L 404 170 Z", "x-okf")
    o += arrow(380, 70, 380, 100)
    o += callout(334, 164, 296, 222, "盛り上がって山になる", "start", "acc on")
    o += txt(380, 292, "切りくずが出ない・ねじ山の組織が切れない", "sm", "middle") + txt(140, 292, "削って溝をつくる", "sm", "middle")
    return T(520, 310, "盛上げタップ", o, "盛上げタップは、削らずに材料を押し広げて盛り上げ、めねじをつくるタップ。切りくずが出ず、ねじ山の組織が切れないので強い。下穴は切削タップより大きい（M6 なら約5.5mm、目安）。伸びの小さい材料（鋳鉄など）には向かない。")

@add("broaching")
def f_broach():
    cy = 150
    o = view(20, 22, "断面（ブローチと工作物）")
    o += rect(230, 70, 120, 50, "x-cut") + rect(230, 170, 120, 50, "x-cut")
    teeth = [(40, cy + 20)]
    for k in range(12):
        x = 60 + k * 34; h = min(30, 8 + k * 2.6)
        teeth += [(x, cy - h), (x + 24, cy - h + 2), (x + 34, cy - 4)]
    teeth += [(470, cy - 4), (470, cy + 20)]
    o += poly([(20, cy - 4), (40, cy - 4)] + teeth[1:] + [(20, cy + 20)], "x-tlv")
    o += line(230, 120, 350, 120, "x-mfe")
    o += arrow(90, 250, 30, 250) + txt(60, 270, "引く", "acc", "middle")
    o += txt(40, 70, "刃の高さが少しずつ上がる", "sm") + txt(40, 88, "（1刃 0.02〜0.1mm、目安）", "sm")
    o += txt(290, 254, "1回引くと形が仕上がる", "acc", "middle")
    o += cl(10, cy + 8, 500, cy + 8)
    return T(520, 290, "ブローチ加工", o, "ブローチ加工は、刃の高さが少しずつ上がる長い工具（ブローチ）を、穴や外形に沿って1回引き（または押し）通して形を仕上げる加工。キー溝・スプライン・角穴などを数秒〜数十秒で削れる。工具が高いので量産向き。")

# ---------------------------------------------------------------- tools
@add("end-mill")
def f_endmill():
    o = view(20, 22, "横から見た図")
    cx = 180
    o += endmill(cx, 250, 56, 120, 80, False)
    o += line(cx - 28, 250, cx + 28, 250, "x-mfe") + line(cx + 28, 130, cx + 28, 250, "x-mfe")
    o += callout(cx + 28, 190, 300, 190, "外周刃（側面で削る）", "start", "acc")
    o += callout(cx, 250, 300, 266, "底刃（先端で削る）", "start", "acc")
    o += callout(cx - 20, 160, 60, 120, "ねじれ溝（切りくずの通り道）", "start", "sm")
    o += callout(cx, 80, 300, 70, "シャンク（ホルダでつかむ）", "start", "sm")
    for x, kind, lab in ((330, "sq", "スクエア"), (400, "ball", "ボール"), (470, "rad", "ラジアス")):
        if kind == "sq": o += rect(x - 16, 110, 32, 40, "x-tlv")
        elif kind == "ball": o += path(f"M{x - 16} 110 L{x + 16} 110 L{x + 16} 134 A16 16 0 0 1 {x - 16} 134 Z", "x-tlv")
        else: o += path(f"M{x - 16} 110 L{x + 16} 110 L{x + 16} 142 Q{x + 16} 150 {x + 8} 150 L{x - 8} 150 Q{x - 16} 150 {x - 16} 142 Z", "x-tlv")
        o += txt(x, 168, lab, "sm", "middle")
    return T(520, 290, "エンドミル", o, "エンドミルは、側面（外周刃）と先端（底刃）に刃のある、回して削る棒状の工具。溝・側面・ポケットなどを削るマシニングセンタの基本工具。先端の形でスクエア・ボール・ラジアスに分かれる。")

@add("turning-tool")
def f_turning_tool():
    cy = 110
    o = view(20, 22, "上から見た図（外径の旋削）")
    o += rect(20, cy - 70, 20, 140, "x-dk", 3)
    o += shaft(40, cy, [(160, 100), (240, 76)])
    o += poly([(200, cy + 38), (226, cy + 60), (218, cy + 80), (196, cy + 66)], "x-tl")
    o += poly([(214, cy + 66), (250, cy + 100), (250, cy + 190), (196, cy + 190), (196, cy + 76)], "x-dkv")
    o += arrow(150, cy + 120, 100, cy + 120)
    o += txt(125, cy + 140, "送り", "acc", "middle")
    o += line(200, cy + 38, 440, cy + 38, "x-mfe")
    o += callout(222, cy + 62, 330, cy + 100, "チップ（刃先）", "start", "acc")
    o += callout(250, cy + 160, 330, cy + 160, "シャンク（刃物台に付ける）", "start", "sm")
    o += callout(380, cy + 38, 420, 30, "削った面", "start", "acc")
    o += cl(10, cy, 500, cy)
    return T(520, 310, "バイト", o, "バイトは、旋盤で回る工作物に当てて削る、刃の付いた工具。シャンクを刃物台に固定し、先のチップ（刃先）で削る。今は刃先を交換できるスローアウェイ式が主で、外径・端面・内径・溝・ねじ用などの形がある。")

@add("insert")
def f_insert():
    o = view(20, 22, "チップを上から見た図")
    cx, cy = 170, 160
    pts = [(cx - 120, cy), (cx + 10, cy - 70), (cx + 120, cy), (cx - 10, cy + 70)]
    o += poly(pts, "x-ste") + circ(cx, cy, 22, "x-bore")
    o += poly([(cx - 120, cy), (cx - 96, cy - 13), (cx - 96, cy + 13)], "x-ngf")
    o += callout(cx - 100, cy, 40, 270, "使った角（摩耗した）", "start", "ngt")
    o += rot(cx, cy, 150, 104, 150, 330)
    o += callout(cx + 112, cy, 330, 70, "向きを変えて次の角を使う", "start", "acc")
    o += callout(cx, cy - 22, 120, 40, "穴（ねじで締める）", "start", "sm")
    for x, n, lab in ((340, 3, "三角形：3つの角"), (450, 4, "正方形：4つの角")):
        r = 26
        o += poly([(x + r * math.cos(math.radians(-90 + 360 * k / n)), 180 + r * math.sin(math.radians(-90 + 360 * k / n))) for k in range(n)], "x-ste")
        o += txt(x, 228, lab, "sm", "middle")
    o += txt(395, 250, "両面使えるものは角の数が2倍", "sm", "middle")
    return T(520, 300, "スローアウェイチップ", o, "スローアウェイチップ（インサート）は、工具の先にねじやクランプで付ける刃先。1つの角が摩耗したら、向きを変えて次の角を使い、全部の角を使ったら交換する。刃先を研ぎ直さずに済み、交換しても刃先の位置がほぼ変わらない。")

def grains(core=False):
    o = ""
    k = 11
    for i in range(7):
        for j in range(5):
            k = (k * 1103515245 + 12345) % 2147483648
            cx = 58 + i * 44 + (k % 14) - 7; cy = 66 + j * 46 + (k // 14 % 12) - 6
            n = 5 + k % 3; r = 16 + k % 6
            pts = [(cx + r * math.cos(2 * math.pi * m / n + k % 7), cy + r * .86 * math.sin(2 * math.pi * m / n + k % 7)) for m in range(n)]
            if core:
                o += poly(pts, "x-pt") + circ(cx, cy, r * .55, "x-dkv")
            else:
                o += poly(pts, "x-ste")
    return o

@add("cemented-carbide")
def f_carbide():
    o = view(20, 22, "組織（拡大した模式図）")
    o += rect(30, 40, 300, 250, "x-tl", 4) + grains()
    o += callout(300, 112, 360, 100, "WC の粒（とても硬い）", "start", "b")
    o += callout(322, 160, 360, 160, "コバルト（粒をつなぐ）", "start", "sm")
    o += txt(364, 210, "粒の大きさ 0.5〜5μm", "sm") + txt(364, 228, "（目安）", "sm")
    return T(560, 300, "超硬合金", o, "超硬合金は、炭化タングステン（WC）の硬い粒を、コバルトでつないで焼き固めた材料。粒が細かくコバルトが少ないほど硬く、コバルトが多いほど粘り強い（欠けにくい）。切削工具の刃先・エンドミル・ドリルの主な材料。")

@add("cermet")
def f_cermet():
    o = view(20, 22, "組織（拡大した模式図）")
    o += rect(30, 40, 300, 250, "x-tl", 4) + grains(True)
    o += callout(300, 112, 360, 90, "TiC・TiCN の芯", "start", "b")
    o += callout(310, 100, 360, 130, "まわりの層", "start", "sm")
    o += callout(322, 160, 360, 190, "ニッケル・コバルト（つなぐ）", "start", "sm")
    return T(560, 300, "サーメット", o, "サーメットは、チタンの炭化物・炭窒化物（TiC・TiCN）の粒を、ニッケルやコバルトでつないだ工具材料。鉄と反応しにくく、刃先に溶着しにくいので、鋼の仕上げできれいな面が出る。超硬より欠けやすいので、軽い切削に使う。")

@add("tool-coating")
def f_coating():
    o = view(20, 22, "刃先の断面（膜の厚さは誇張）")
    o += rect(70, 70, 260, 210, "x-tl", 16) + rect(82, 82, 248, 198, "x-dkv", 12) + rect(94, 94, 236, 186, "x-st", 8) + rect(106, 106, 224, 174, "x-cut", 3)
    o += callout(220, 76, 360, 60, "表面：TiN など", "start", "sm")
    o += callout(220, 88, 360, 100, "Al₂O₃：熱をさえぎる", "start", "sm")
    o += callout(220, 100, 360, 140, "TiCN：摩耗に強い", "start", "sm")
    o += callout(240, 190, 360, 180, "母材（超硬合金）", "start", "sm")
    o += callout(74, 74, 30, 40, "切れ刃", "start", "acc")
    o += txt(364, 230, "膜の厚さ 2〜20μm（目安）", "acc")
    return T(560, 300, "工具コーティング", o, "工具コーティングは、工具の表面に付ける数μmの硬い膜。CVD（Al₂O₃ など厚い膜、旋削の鋼向き）と PVD（TiAlN など薄く鋭い膜、ミーリング・ドリル向き）がある。摩耗と熱から刃先を守り、工具寿命を数倍にのばす。")

@add("pcd-tool")
def f_pcd():
    o = view(20, 22, "チップを上から見た図")
    cx, cy = 200, 160
    o += poly([(cx - 130, cy), (cx + 10, cy - 76), (cx + 130, cy), (cx - 10, cy + 76)], "x-ste") + circ(cx, cy, 22, "x-bore")
    o += poly([(cx - 130, cy), (cx - 90, cy - 22), (cx - 80, cy - 4), (cx - 90, cy + 22)], "x-dk")
    o += callout(cx - 100, cy - 16, 40, 60, "PCD（ダイヤモンドの焼結体）をろう付け", "start", "acc")
    o += callout(cx + 60, cy - 30, 360, 100, "台は超硬合金", "start", "sm")
    o += txt(340, 210, "向く：アルミ・銅・樹脂・CFRP", "sm") + txt(340, 230, "向かない：鋼・鋳鉄", "ngt") + txt(340, 248, "（炭素が鉄に溶け込む）", "sm")
    return T(520, 300, "PCD", o, "PCD（多結晶ダイヤモンド）は、ダイヤモンドの粉を焼き固めた工具材料。超硬の台の角にろう付けして使う。非常に硬く摩耗に強いので、アルミ合金（とくにシリコンの多い鋳物）や CFRP を長く削れる。鉄系の材料には使わない。")

@add("milling-chuck")
def f_milling_chuck():
    cy = 150
    o = view(20, 22, "ミーリングチャックの断面")
    o += poly([(40, cy - 36), (140, cy - 56), (140, cy + 56), (40, cy + 36)], "x-st")
    for s in (-1, 1):
        o += poly([(140, cy + s * 56), (330, cy + s * 46), (330, cy + s * 22), (140, cy + s * 22)], "x-cut")
        o += rect(240, min(cy + s * 70, cy + s * 46), 100, 24, "x-dkv", 3)
        for k in range(6): o += rect(250 + k * 13, min(cy + s * 44, cy + s * 36), 8, 8, "x-ste")
    o += rect(150, cy - 20, 330, 40, "x-tlv")
    o += arrow(290, cy - 96, 290, cy - 76) + arrow(290, cy + 96, 290, cy + 76)
    o += callout(290, cy - 70, 380, 50, "太いナットを回すと", "start", "sm")
    o += txt(384, 72, "全周から強く締まる", "acc")
    o += callout(276, cy - 40, 320, 270, "ころ（ニードル）でテーパを押す", "start", "sm")
    o += cl(20, cy, 500, cy)
    return T(520, 300, "ミーリングチャック", o, "ミーリングチャックは、太いナットを回してスリーブを締め、工具のシャンクを強い力で全周から保持するホルダ。ストレートシャンクのエンドミルで重い荒加工をするときに使う。振れは焼ばめ・油圧より少し大きいことがある（目安）。")

# ---------------------------------------------------------------- milling directions
def chip_area(cx, cy, r, fz, top):
    """the uncut chip between the present cutter circle and the previous one (shifted left by fz), below y=top"""
    a1 = math.asin((top - cy) / r)          # entry on the right side, angle from +x (screen y down)
    xi = cx - fz / 2; ai = math.acos((xi - cx) / r)
    cur = [(cx + r * math.cos(t), cy + r * math.sin(t)) for t in [a1 + (ai - a1) * i / 30 for i in range(31)]]
    b1 = math.asin((top - cy) / r)
    pc = cx - fz
    prev = [(pc + r * math.cos(t), cy + r * math.sin(t)) for t in [ai + 0 + (b1 - ai) * i / 30 for i in range(31)]]
    return poly(cur + prev, "x-cutw")

def work_top(cx, cy, r, top, x0, x1, bottom):
    """the work seen from above: the uncut side ahead (edge at y=top), the cut side behind (edge at the cutter's lowest point)"""
    ex = cx + math.sqrt(r * r - (top - cy) ** 2)
    arc = [(cx + r * math.cos(t), cy + r * math.sin(t)) for t in [math.pi / 2 - (math.pi / 2 - math.asin((top - cy) / r)) * i / 20 for i in range(21)]]
    return poly([(x0, cy + r)] + arc + [(x1, top), (x1, bottom), (x0, bottom)], "x-top")

def cutter_top(cx, cy, r, top, cw):
    """the cutter seen from above, drawn as its path circle (so the chip under it stays visible), with one tooth where it enters"""
    o = circ(cx, cy, r, "x-ol") + circ(cx, cy, r * .35, "x-tl") + circ(cx, cy, 4, "x-ld")
    a = math.asin((top - cy) / r) if cw else math.pi / 2
    x, y = cx + r * math.cos(a), cy + r * math.sin(a)
    ux, uy = math.cos(a), math.sin(a)
    o += poly([(x, y), (x - 22 * ux - 6 * uy, y - 22 * uy + 6 * ux), (x - 22 * ux + 6 * uy, y - 22 * uy - 6 * ux)], "x-tl")
    o += line(cx + r * .35 * ux, cy + r * .35 * uy, x - 20 * ux, y - 20 * uy, "x-ol")
    return o

@add("down-cut", "up-cut")
def f_down_up():
    o = view(20, 22, "上から見た図（側面を削る）")
    cy, r, fz = 150, 60, 16
    for cx, title, cw in ((140, "ダウンカット", True), (380, "アップカット", False)):
        top = cy + 26
        o += txt(cx, 56, title, "ttl", "middle")
        o += work_top(cx, cy, r, top, cx - 120, cx + 118, 270)
        o += chip_area(cx, cy, r, fz, top)
        o += cutter_top(cx, cy, r, top, cw)
        if cw:
            o += rot(cx, cy, r + 14, r + 14, 190, 260)
            ex, ey = cx + math.sqrt(r * r - (top - cy) ** 2), top
            o += callout(ex, ey, cx - 100, 288, "厚い所から食い付く", "start", "acc")
        else:
            o += rot(cx, cy, r + 14, r + 14, 350, 280)
            o += callout(cx, cy + r, cx - 100, 288, "薄い所から入り、こすれる", "start", "ngt")
        o += arrow(cx - 30, 74, cx + 30, 74) + txt(cx + 36, 78, "送り", "acc")
    return T(520, 300, "ダウンカットとアップカット", o, "ダウンカット（左）は、刃が切りくずの厚い所から食い付いて薄く抜ける向き。刃がこすれないので、面がよく工具が長持ちし、今の機械では基本になる。アップカット（右）は、薄い所から入るので刃先がこすれて摩耗しやすいが、黒皮などの硬い表面を下からすくうときに使う。")

@add("chip-thinning")
def f_thinning():
    o = view(20, 22, "上から見た図（径方向の切込みが小さい）")
    cx, cy, r, fz = 190, 158, 90, 30
    top = cy + r - 22
    o += work_top(cx, cy, r, top, 40, 400, 280)
    o += chip_area(cx, cy, r, fz, top)
    o += cutter_top(cx, cy, r, top, True)
    o += rot(cx, cy, r + 14, r + 14, 190, 260)
    o += dim(410, top, 410, cy + r, "", (0, 0)) + txt(418, top + 16, "ae", "b")
    o += dim(cx - fz, cy - r - 12, cx, cy - r - 12, "", (0, 0)) + txt(cx - fz / 2, cy - r - 20, "fz", "b", "middle")
    o += callout(cx + 60, top + 6, 300, 70, "切りくずの厚さ hex は fz より薄い", "start", "acc")
    o += txt(300, 120, "hex ＝ fz × 2√(ae/D − (ae/D)²)", "sm") + txt(300, 140, "例：ae/D ＝ 0.1 → hex ≈ 0.6 × fz", "sm")
    o += txt(300, 162, "→ 送りを上げて厚さを戻す", "acc")
    return T(520, 300, "チップシニング", o, "チップシニングは、横方向の切込み ae が工具径 D の半分より小さいと、切りくずが1刃あたりの送り fz より薄くなる現象。薄すぎると刃先がこすれて摩耗が早くなるので、送りを上げて、狙いの厚さに戻す（hex ＝ fz × 2√(ae/D − (ae/D)²)）。")

@add("trochoidal-milling")
def f_trochoid():
    o = view(20, 22, "上から見た図（溝を削る）")
    o += rect(30, 60, 460, 60, "x-top") + rect(30, 200, 460, 60, "x-top")
    o += rect(30, 120, 460, 80, "x-fr")
    pts = []
    for i in range(281):
        t = i / 40 * 2 * math.pi
        pts.append((70 + 8.5 * t + 26 * math.cos(t), 160 + 26 * math.sin(t)))
    o += pline([(x, y) for x, y in pts if x < 420], "x-ar")
    o += circ(380, 160, 14, "x-tl")
    o += arrow(432, 160, 480, 160) + txt(456, 150, "進む", "acc on", "middle")
    o += callout(380, 146, 300, 44, "小径の工具が円を描きながら進む", "start", "sm")
    o += txt(30, 290, "刃が当たる時間が短く、熱がこもらない → 深く切り込める", "sm")
    return T(520, 300, "トロコイド加工", o, "トロコイド加工は、径方向の切込みを小さく、軸方向を深くとって、円を描きながら進む削り方。刃が材料に触れる時間が短く、熱と負荷が一定になるので、溝や硬い材料でも工具が長持ちし、刃長いっぱいを使える。CAM で経路をつくる。")

@add("cusp-height")
def f_cusp():
    o = view(20, 22, "断面（ボールエンドミルの通った跡、高さは誇張）")
    R, pe, base = 70, 110, 230
    xs = [60 + k * pe for k in range(5)]
    surf = [(30, base - 60)]
    for x in range(30, 491, 2):
        ys = [base - R + math.sqrt(R * R - (x - c) ** 2) for c in xs if abs(x - c) <= R]
        surf.append((x, max(ys) if ys else base - 60))
    o += poly(surf + [(490, base + 36), (30, base + 36)], "x-cut")
    o += pline(surf[1:], "x-mfe")
    c = xs[2]
    o += circ(c, base - R, R, "x-gh") + rect(c - R, 40, 2 * R, base - R - 40, "x-gh")
    o += dim(xs[1], 270, xs[2], 270, "", (0, 0)) + txt((xs[1] + xs[2]) / 2, 288, "経路の間隔 pe", "sm", "middle")
    xm = (xs[2] + xs[3]) / 2; ycusp = base - R + math.sqrt(R * R - (pe / 2) ** 2)
    o += dim(xm + 30, ycusp, xm + 30, base, "", (0, 0)) + txt(xm + 36, ycusp + 22, "h", "acc")
    o += txt(500, 60, "h ≈ pe² ÷ (8R)", "b", "end") + txt(500, 80, "例：R 5mm・pe 0.5mm → 約6μm", "sm", "end")
    return T(520, 300, "カスプ高さ", o, "カスプ高さは、ボールエンドミルで仕上げたとき、隣り合う経路の間に残る山の高さ。h ≈ pe² ÷ (8R) で、間隔を半分にすると高さは約1/4になる。狙いの面粗さから経路の間隔を決める（傾いた面では実際の高さが変わる）。")

@add("interference")
def f_interf():
    o = view(20, 22, "横から見た図（立形）")
    o += rect(40, 250, 440, 30, "x-dkv", 2) + block(110, 170, 260, 80, 0)
    o += rect(170, 190, 60, 60, "x-bore")
    o += rect(80, 130, 30, 120, "x-dk", 3) + rect(80, 130, 90, 20, "x-dk", 3)
    o += rect(150, 40, 100, 50, "x-pt", 4)
    o += poly([(176, 90), (224, 90), (214, 130), (186, 130)], "x-dkv")
    o += endmill(200, 230, 20, 60, 40, False)
    o += circ(172, 136, 18, "x-ngf")
    o += callout(160, 128, 40, 60, "ホルダがクランプに当たる", "start", "ngt")
    o += txt(300, 120, "工具を長く出すか、", "sm") + txt(300, 138, "クランプの位置を変える", "sm") + txt(300, 156, "（CAM のシミュレーションで確かめる）", "sm")
    return T(520, 300, "干渉", o, "干渉は、工具・ホルダ・主軸・治具・工作物が、意図しない所でぶつかること。深いポケットの近くのクランプ、5軸で傾けたときの主軸頭、テーブルの上の治具などで起きやすい。CAM のシミュレーションと、機械の干渉チェックで事前に確かめる。")

# ---------------------------------------------------------------- charts
@add("taylor-equation")
def f_taylor():
    o = view(20, 22, "切削速度と工具寿命（両対数）")
    o += axes(70, 250, 400, 210, "工具寿命 T（min）", "切削速度 V（m/min）")
    X = lambda T: 70 + (math.log10(T) - .3) * 260
    Y = lambda V: 250 - (math.log10(V) - 1.9) * 260
    C, n = 600, .25
    V = lambda T: C / T ** n
    o += line(X(2), Y(V(2)), X(60), Y(V(60)), "x-ar")
    for T_ in (5, 10, 20, 40): o += circ(X(T_), Y(V(T_)), 4, "x-ldm")
    o += line(X(10), Y(V(10)), X(10), 250, "x-gh") + line(X(4.8), Y(V(4.8)), X(4.8), 250, "x-gh")
    o += txt(X(10), 266, "10", "sm", "middle") + txt(X(4.8), 266, "4.8", "sm", "middle")
    o += txt(310, 70, "V × Tⁿ ＝ C", "b") + txt(310, 90, "n：超硬で 0.2〜0.3（目安）", "sm")
    o += txt(280, 200, "速度を2割上げると", "sm") + txt(280, 218, "寿命は約半分（n ＝ 0.25）", "acc")
    return T(520, 290, "テイラーの寿命式", o, "テイラーの寿命式 V × Tⁿ ＝ C は、切削速度 V と工具寿命 T の関係。両対数のグラフで直線になる。n が小さい工具ほど、速度を上げたときに寿命が大きく縮む。工具の費用と加工時間の釣り合いから、いちばん安い速度を考えるのに使う。")

@add("stability-lobe")
def f_lobes():
    o = view(20, 22, "安定限界線図（1自由度のモデル）")
    fn, z, N = 600.0, .03, 3
    n0, n1, nb = 3000, 20000, 170
    X = lambda n: 70 + (n - n0) / (n1 - n0) * 400
    best = [None] * (nb + 1)
    for k in range(6):
        for i in range(1, 3000):
            r = 1 + i * .0004
            den = (1 - r * r) ** 2 + (2 * z * r) ** 2
            re, im = (1 - r * r) / den, -2 * z * r / den
            eps = 3 * math.pi + 2 * math.atan2(im, re)
            n = 60 * fn * r / (N * (k + eps / (2 * math.pi)))
            if not n0 <= n <= n1: continue
            j = round((n - n0) / (n1 - n0) * nb)
            b = -1 / (2 * re)
            if best[j] is None or b < best[j]: best[j] = b
    bmin = min(b for b in best if b)
    Y = lambda b: 234 - math.log(min(b / bmin, 14)) / math.log(14) * 176
    env = [(X(n0 + (n1 - n0) * j / nb), Y(b)) for j, b in enumerate(best) if b]
    o += poly(env + [(env[-1][0], 46), (env[0][0], 46)], "x-ngf")
    o += pline(env, "x-ar")
    o += axes(70, 250, 410, 210, "主軸の回転数（min⁻¹）", "切込みの限界")
    pk = min([p for p in env if p[0] > 150], key=lambda p: p[1])
    o += circ(pk[0], pk[1], 5, "x-ldm")
    o += callout(pk[0], pk[1], pk[0] - 20, 120, "安定ポケット：深く切り込める", "end", "acc")
    o += txt(110, 70, "びびる", "ngt") + txt(470, 236, "びびらない", "acc", "end")
    return T(520, 290, "安定限界線図", o, "安定限界線図は、回転数ごとに、びびらずに切り込める限界の深さ（幅）を描いた図。線より上でびびる。山（安定ポケット）の回転数を選ぶと、同じ工具でも深く切り込める。工具の先をハンマーでたたいて振動特性を測り、計算で描く。")

def material_bars(hard=False):
    o = view(20, 22, "超硬工具での切削速度の目安（m/min、旋削）")
    rows = [("アルミ合金", 500), ("快削鋼", 250), ("炭素鋼", 200), ("鋳鉄", 180), ("ステンレス", 150), ("チタン合金", 60), ("ニッケル基耐熱合金", 35)]
    for i, (lab, v) in enumerate(rows):
        y = 50 + i * 32
        bad = hard and v <= 150
        o += txt(150, y + 15, lab, "b" if bad else "sm", "end")
        o += rect(160, y, v * .5, 20, "x-ngf" if bad else "x-okf", 3)
        o += txt(166 + v * .5, y + 15, f"約{v}" + ("〜1,000" if v == 500 else ""), "sm")
    if hard: o += txt(500, 290, "朱：難削材（速度を大きく下げる）", "ngt", "end")
    else: o += txt(500, 290, "条件は工具メーカーの推奨を優先する", "sm", "end")
    return o

@add("work-material")
def f_workmat():
    return T(520, 300, "被削材", material_bars(), "被削材は、削られる側の材料。材料によって、削れる速さ・工具の傷み方・切りくずの形が大きく違う。図は超硬工具で旋削するときの切削速度のおおよその目安で、実際は工具・コーティング・条件で変わる。")

@add("difficult-to-cut")
def f_hardmat():
    return T(520, 300, "難削材", material_bars(True), "難削材は、炭素鋼より工具が速く傷み、切削速度を大きく下げないと削れない材料。熱が逃げにくい（チタン）、加工硬化する（ステンレス・ニッケル合金）、高温でも強い（耐熱合金）などが理由。鋭い刃、十分なクーラント、送りを止めない削り方が基本。")

# ---------------------------------------------------------------- the rest
@add("flower-pattern")
def f_flower():
    o = view(20, 22, "断面（各段の形を重ねた図）")
    cx, base, web, fl = 260, 230, 140, 110
    for i, deg in enumerate((0, 18, 36, 54, 72, 90)):
        a = math.radians(deg)
        lx, rx = cx - web / 2, cx + web / 2
        L = [(lx - fl * math.cos(a), base - fl * math.sin(a)), (lx, base), (rx, base), (rx + fl * math.cos(a), base - fl * math.sin(a))]
        o += pline(L, "x-mfe" if deg == 90 else "x-dim")
        if deg not in (0, 90): o += txt(L[-1][0] + 8, L[-1][1] + 4, f"{i + 1}", "sm")
    o += txt(cx + web / 2 + fl + 8, base + 4, "① 平らな板", "sm")
    o += txt(cx + web / 2 + 8, base - fl - 6, "⑥ 製品の形", "acc")
    o += txt(cx, base + 30, "1段ごとに少しずつ曲げる（各段 15〜20°程度、目安）", "sm", "middle")
    return T(520, 290, "フラワーパターン", o, "フラワーパターンは、ロール成形で、平らな板から製品の断面まで、各段でどれだけ曲げるかを重ねて描いた図。花びらのように開いて見えるのでこう呼ぶ。1段で曲げすぎると、板の縁が伸びて波打つので、段の数と角度の配分を決める。")

@add("diamond-turning")
def f_diamond():
    o = view(20, 22, "横から見た図（端面を削る）")
    cy = 150
    o += rect(30, cy - 80, 90, 160, "x-pt", 4) + rect(120, cy - 50, 30, 100, "x-dk", 3)
    o += rect(150, cy - 70, 40, 140, "x-ste", 2)
    o += line(190, cy - 70, 190, cy + 70, "x-mfe")
    o += poly([(196, cy - 30), (230, cy - 40), (300, cy - 40), (300, cy - 18), (230, cy - 18)], "x-stv")
    o += poly([(191, cy - 30), (200, cy - 36), (206, cy - 30), (200, cy - 24)], "x-dk")
    o += callout(200, cy - 36, 240, 70, "単結晶ダイヤモンドの刃先", "start", "sm")
    o += callout(190, cy + 40, 250, cy + 110, "鏡のような面（Ra 数nm）", "start", "acc")
    o += callout(80, cy + 80, 60, 290, "空気静圧の主軸", "start", "sm")
    o += arrow(250, cy + 20, 250, cy + 60) + txt(258, cy + 46, "送り 数μm/rev", "sm")
    o += txt(360, 130, "向く：アルミ・銅・樹脂・", "sm") + txt(360, 148, "　　ゲルマニウムなど", "sm") + txt(360, 172, "向かない：鉄（刃が摩耗）", "ngt")
    o += cl(20, cy, 330, cy)
    return T(520, 300, "ダイヤモンド切削", o, "ダイヤモンド切削は、刃先を鋭く研いだ単結晶ダイヤモンドの工具で、鏡のような面（Ra 数nm）とナノメートル単位の形に削る加工。空気静圧の主軸と、nm 単位で動く超精密旋盤を使う。レンズの型、光学部品、反射鏡などをつくる。")

@add("ded")
def f_ded():
    o = view(20, 22, "断面（ノズルの先）")
    cx = 220
    o += poly([(cx - 70, 40), (cx + 70, 40), (cx + 22, 150), (cx - 22, 150)], "x-pt")
    o += poly([(cx - 6, 40), (cx + 6, 40), (cx + 3, 196), (cx - 3, 196)], "x-okf")
    for s in (-1, 1):
        for k in range(7): o += circ(cx + s * (36 - k * 5), 150 + k * 7, 2.4, "x-ld")
    o += rect(60, 236, 340, 40, "x-cut")
    for k in range(3):
        o += path(f"M{90} {236 - k * 14} " + " ".join(f"Q{100 + j * 40} {222 - k * 14} {120 + j * 40} {236 - k * 14}" for j in range(6)), "x-cutw")
    o += ell(cx, 196, 18, 6, "x-ngf")
    o += callout(cx, 100, 330, 70, "レーザ（またはアーク）", "start", "acc")
    o += callout(cx + 28, 164, 330, 130, "金属の粉末（またはワイヤ）", "start", "sm")
    o += callout(cx + 16, 198, 330, 180, "溶けた所（溶融池）", "start", "ngt")
    o += callout(150, 214, 330, 230, "盛った層", "start", "sm")
    o += arrow(260, 290, 320, 290) + txt(254, 294, "動かしながら盛る", "acc", "end")
    return T(520, 310, "DED", o, "DED（指向性エネルギー堆積）は、金属の粉末やワイヤを送りながら、レーザやアークで溶かして盛り付ける積層造形。大きな部品、既存の部品への盛り足し、摩耗した部分の補修に向く。盛った面は粗いので、あとで削って仕上げる。")

@add("hybrid-machine")
def f_hybrid():
    o = view(20, 22, "横から見た図")
    for x0, t in ((30, "① 盛る（DED）"), (280, "② 削る（エンドミル）")):
        o += txt(x0 + 105, 52, t, "ttl", "middle")
        o += rect(x0, 250, 210, 24, "x-dkv", 2)
    for k in range(6):
        y = 238 - k * 18
        o += path(f"M70 {y + 12} " + " ".join(f"Q{80 + j * 30} {y - 6} {95 + j * 30} {y + 12}" for j in range(5)), "x-cutw")
    o += poly([(100, 60), (160, 60), (140, 116), (120, 116)], "x-pt") + poly([(128, 116), (132, 116), (131, 132), (129, 132)], "x-okf")
    o += rect(320, 140, 120, 110, "x-cutw") + line(440, 140, 440, 250, "x-mfe") + line(320, 140, 440, 140, "x-mfe")
    o += endmill(458, 250, 22, 80, 30, True)
    o += callout(440, 200, 340, 290, "削って寸法と面を出す", "start", "acc")
    o += txt(135, 290, "粗い形で盛る", "sm", "middle")
    return T(520, 300, "AM複合加工機", o, "AM複合加工機は、金属を盛り付けるAM（積層造形、DED など）と、削る切削を1台で行う機械。盛る→削るを繰り返せば、工具が届かなくなる内側も途中で仕上げられる。補修や、高価な材料を無駄なく使う部品に向く。")

@add("mill-scale")
def f_scale():
    cy = 200
    o = view(20, 22, "横から見た図（上半分は断面）")
    o += rect(40, cy - 90, 440, 90, "x-cut")
    pts = [(40, cy - 90)] + [(40 + k * 11, cy - 98 - (k * 7919 % 5)) for k in range(41)] + [(480, cy - 90)]
    o += poly(pts, "x-dk")
    o += rect(40, cy, 440, 60, "x-st")
    o += poly([(250, cy - 70), (268, cy - 92), (288, cy - 92), (288, cy - 78), (264, cy - 64)], "x-tl")
    o += rect(288, cy - 124, 28, 50, "x-dkv", 2)
    o += line(250, cy - 70, 480, cy - 70, "x-mfe")
    o += callout(120, cy - 96, 80, 50, "黒皮（硬い酸化膜・砂を含む）", "start", "ngt")
    o += callout(380, cy - 70, 360, 140, "黒皮の下まで切り込む", "start", "acc on")
    o += txt(60, 286, "1回目は黒皮より深く（片側 1〜2mm 以上、目安）。浅いと刃先が早く欠ける", "sm")
    o += cl(20, cy, 500, cy)
    return T(520, 300, "黒皮", o, "黒皮は、圧延・鍛造・熱処理でできる鋼の表面の黒い酸化膜。鋳物の表面（鋳肌）も硬く不均一。黒皮だけをこするように浅く削ると刃先がすぐ欠けるので、1回目は黒皮より深く切り込み、刃先の強い材種を使う。")

@add("shaping-mc")
def f_shaping():
    o = view(20, 22, "上から見た図（ポケットの角）")
    o += txt(140, 54, "エンドミル", "ttl", "middle") + txt(380, 54, "ヘール加工", "ttl", "middle")
    for x0 in (40, 280):
        o += rect(x0, 70, 200, 200, "x-top")
    o += path("M40 270 L40 150 L140 150 Q160 150 160 170 L160 270 Z", "x-fr")
    o += circ(140, 170, 20, "x-tl")
    o += callout(156, 156, 50, 110, "工具の半径が角に残る", "start", "ngt on")
    o += path("M280 270 L280 150 L400 150 L400 270 Z", "x-fr")
    o += poly([(400, 150), (430, 120), (446, 136)], "x-tl")
    o += arrow(380, 240, 380, 175)
    o += callout(400, 150, 440, 100, "角までとがらせて削れる", "end", "acc on")
    o += txt(390, 292, "主軸を止め、工具を引いて少しずつ削る", "sm", "middle")
    return T(520, 300, "ヘール加工", o, "ヘール加工は、主軸を回さずに工具を固定し、かんなのように引きずって削る加工。エンドミルでは工具の半径が残る内側の角を、とがった角まで削れる。キー溝や金型の細い溝・内角に使う。1回の削り量は小さく、何度も往復する。")
