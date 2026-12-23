# -*- coding: utf-8 -*-
"""Glossary figures, part C: NC, grinding, gears, EDM and laser (2026-12-05). FIG[term id] -> figure HTML. Rules: see gtk.py."""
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

ref("setup", figs_b.fig_setup)
ref("fixture", figs_b.fig_321)
ref("clamp", figs_b.fig_vise)
ref("tool-radius-comp", figs_b.fig_g41)
ref("grinding-wheel", figs_a.fig_wheel_dims)
ref("dressing", figs_a.fig_dress)
ref("dresser", figs_a.fig_dress)
ref("spark-out", figs_a.fig_cycle)
ref("plunge-grinding", figs_a.fig_plunge_traverse)
ref("traverse-grinding", figs_a.fig_plunge_traverse)
ref("center-hole", figs_a.fig_centre_hole)
ref("in-process-gauge", figs_a.fig_gauge_end)
ref("creep-feed", figs_a.fig_creep)
ref("jig-grinding", figs_a.fig_creep)
ref("swivel-angle", figs_a.fig_swivel3)

MONO = "sm"

# ================================================================ NC
@add("g-code")
def f_gcode():
    o = view(20, 22, "上から見た図（工具の通り道）")
    lines = [("G00 X0 Y0", "早送りで移動", "x-gh"), ("G01 X120 F500", "直線で削る", "x-ar"), ("G03 X180 Y60 R60", "円弧で削る（反時計回り）", "x-ar"), ("G01 Y140", "直線で削る", "x-ar"), ("G00 Z50", "早送りで逃げる", "x-gh")]
    for i, (code, what, cls) in enumerate(lines):
        y = 60 + i * 34
        o += txt(30, y, code, "b") + txt(30, y + 15, what, "sm")
    X = lambda v: 260 + v; Y = lambda v: 250 - v
    o += rect(250, 70, 250, 190, "x-top", 3)
    o += line(X(-30), Y(-30) + 0, X(0), Y(0), "x-gh") + circ(X(-30), Y(-30), 3, "x-ld")
    o += line(X(0), Y(0), X(120), Y(0), "x-ar")
    o += pline([(X(120 + 60 * math.sin(t)), Y(60 - 60 * math.cos(t))) for t in [math.pi / 2 * i / 20 for i in range(21)]], "x-ar")
    o += line(X(180), Y(60), X(180), Y(140), "x-ar") + head(X(180), Y(140), -90)
    o += circ(X(0), Y(0), 4, "x-ldm") + txt(X(0) + 6, Y(0) + 16, "X0 Y0（ワークの原点）", "sm")
    return T(520, 290, "Gコード", o, "Gコードは、NCプログラムで機械の動き方を指定する指令（準備機能）。G00 は早送り、G01 は直線で削る、G02・G03 は円弧（時計回り・反時計回り）、G54 などは座標系を選ぶ。X・Y・Z の数値と組み合わせて、工具の通り道を1行ずつ書く。")

def origins(hi):
    o = view(20, 22, "テーブルを上から見た図")
    o += rect(40, 50, 440, 230, "x-pt", 4)
    for k in range(5): o += rect(52, 72 + k * 44, 416, 8, "x-bore")
    o += block(140, 120, 180, 110, 0)
    mx, my = 470, 60
    o += circ(mx, my, 6, "x-ldm" if hi == "machine" else "x-ld")
    wx, wy = 140, 230
    o += circ(wx, wy, 6, "x-ldm" if hi == "work" else "x-ld")
    o += arrow(wx, wy, wx + 50, wy) + arrow(wx, wy, wx, wy - 50) + txt(wx + 54, wy + 4, "X", "b on") + txt(wx - 4, wy - 56, "Y", "b", "end")
    o += path(f"M{mx - 8} {my + 8} Q 300 90 {wx + 10} {wy - 8}", "x-gh")
    o += callout(mx, my, 400, 34, "機械原点", "end", "acc" if hi == "machine" else "sm")
    o += callout(wx, wy, 60, 296, "ワーク座標の原点（G54 など）", "start", "acc" if hi == "work" else "sm")
    o += txt(500, 300, "原点の差を「ワーク座標系の値」として登録", "sm", "end")
    return o

@add("machine-origin")
def f_mo():
    return T(520, 310, "機械原点", origins("machine"), "機械原点は、機械ごとに決まっている動きの基準の位置。電源を入れたときの原点復帰で、各軸がここを確かめる。工作物の位置は、機械原点からの距離（ワーク座標系の値）として登録する。")

@add("work-coordinate")
def f_wc():
    return T(520, 310, "ワーク座標", origins("work"), "ワーク座標は、工作物のどこを0点にして動きを指令するかを決めた座標。プログラムは図面の寸法どおりにワーク座標で書き、機械原点からその0点までの距離を G54〜G59 などに登録する。段取りで工作物の位置が変わっても、登録値を直すだけで済む。")

@add("tool-offset")
def f_toffset():
    o = view(20, 22, "横から見た図（主軸と工具）")
    for cx, L, d, lab in ((130, 120, 26, "H1"), (280, 170, 18, "H2")):
        o += rect(cx - 50, 40, 100, 40, "x-pt", 4) + poly([(cx - 26, 80), (cx + 26, 80), (cx + 20, 104), (cx - 20, 104)], "x-dkv")
        o += endmill(cx, 80 + L, d, L * .45, L * .55 - 24, False)
        o += dim(cx + 60, 80, cx + 60, 80 + L, "", (0, 0)) + txt(cx + 66, 80 + L / 2 + 4, lab, "acc")
    o += line(60, 80, 470, 80, "x-gh") + txt(470, 74, "主軸端（ゲージライン）", "sm", "end")
    o += line(60, 290, 470, 290, "x-ol") + txt(470, 284, "工作物の面", "sm", "end")
    o += txt(40, 312, "工具ごとの長さ（H）と径（D）を登録すれば、プログラムは同じでよい", "sm")
    return T(520, 320, "工具補正", o, "工具補正は、工具ごとの長さ・径・刃先の位置の違いを、NCに数値で登録して打ち消すこと。長さ補正（H）は主軸端から刃先まで、径補正（D）は工具の半径。工具を替えても、補正値を直せばプログラムはそのまま使える。")

@add("tcp")
def f_tcp():
    o = view(20, 22, "横から見た図（工具を傾ける）")
    px, py = 260, 230
    o += rect(80, 240, 360, 40, "x-top")
    for ang, cls in ((-30, "x-gh"), (0, "x-gh"), (30, "")):
        a = math.radians(ang); c, s = math.cos(a), math.sin(a)
        R = lambda x, y: (px + x * c - y * s, py + x * s + y * c)
        body = [R(-10, 0), R(10, 0), R(10, -70), R(30, -70), R(30, -150), R(-30, -150), R(-30, -70), R(-10, -70)]
        o += poly(body, cls or "x-st") if cls == "" else pline(body + [body[0]], "x-gh")
        if cls == "": o += poly([R(-10, 0), R(10, 0), R(10, -70), R(-10, -70)], "x-tlv")
    o += circ(px, py, 6, "x-ldm")
    o += callout(px, py, 380, 270, "刃先の位置はそのまま", "start", "acc")
    o += txt(330, 60, "工具を傾けると、主軸頭の位置を", "sm") + txt(330, 78, "X・Y・Z で自動で補って動かす", "sm")
    return T(520, 300, "工具先端点制御", o, "工具先端点制御（TCP）は、回転軸で工具の向きを変えても、刃先の位置がずれないように、直線軸を自動で動かして補うNCの機能。プログラムは刃先の位置と向きで書けるので、工具の長さが変わっても作り直さずに済む。5軸加工の基本機能。")

@add("simultaneous-5-axis")
def f_5ax():
    o = view(20, 22, "横から見た図（曲がった面を削る）")
    pts = [(40 + i * 4.4, 250 - 90 * math.sin(math.pi * i / 100)) for i in range(101)]
    o += poly(pts + [(480, 280), (40, 280)], "x-cut")
    o += pline(pts, "x-mfe")
    for i in (18, 40, 62, 84):
        x, y = pts[i]
        x2, y2 = pts[i + 1]
        nx, ny = -(y2 - y), (x2 - x); L = math.hypot(nx, ny); nx, ny = nx / L, ny / L
        if ny > 0: nx, ny = -nx, -ny
        tip = (x + nx * 8, y + ny * 8)
        a = math.atan2(ny, nx)
        R = lambda u, v: (tip[0] + u * math.cos(a) - v * math.sin(a), tip[1] + u * math.sin(a) + v * math.cos(a))
        o += poly([R(0, -8), R(70, -8), R(70, 8), R(0, 8)], "x-tlv" if i == 62 else "x-gh")
        o += circ(*tip, 8, "x-tl" if i == 62 else "x-gh")
    o += arrow(150, 60, 330, 60) + txt(240, 50, "X・Y・Z と回転2軸を同時に動かす", "acc", "middle")
    return T(520, 300, "同時5軸", o, "同時5軸加工は、直線3軸と回転2軸を同時に動かし、工具の向きを面に合わせて変え続けながら削る加工。インペラの羽根や金型の深い面のように、向きを変えないと工具が届かない・当たる形を削る。CAM と工具先端点制御が要る。")

def flow(hi):
    o = view(20, 22, "データの流れ")
    boxes = [("cad", "3Dの形状", "CAD"), ("cam", "工具経路", "CAM"), ("post", "変換", "ポスト"), ("nc", "NCプログラム", "G01 X…"), ("mc", "機械", "削る")]
    for i, (k, t1, t2) in enumerate(boxes):
        x = 22 + i * 100
        o += rect(x, 110, 84, 70, "x-okf" if k == hi else "x-pt", 6)
        o += txt(x + 42, 140, t1, "b", "middle") + txt(x + 42, 160, t2, "sm", "middle")
        if i < 4: o += arrow(x + 86, 145, x + 98, 145)
    notes = {"cam": ("形から工具の通り道を計算し、", "干渉や削り残しを確かめる"), "post": ("機械とNC装置ごとの書き方", "（軸の名前・回転軸・Mコード）に直す")}
    a, b = notes.get(hi, ("", ""))
    o += txt(260, 230, a, "sm", "middle") + txt(260, 248, b, "sm", "middle")
    return o

@add("cam")
def f_cam():
    return T(520, 280, "CAM", flow("cam"), "CAM は、3Dの形状データから工具の通り道（工具経路）を計算し、NCプログラムをつくるソフトウェア。工具・切削条件・削り方を選び、画面で削った結果と干渉を確かめてから、ポストプロセッサで機械用のプログラムに変換する。")

@add("post-processor")
def f_post():
    return T(520, 280, "ポストプロセッサ", flow("post"), "ポストプロセッサは、CAM が計算した工具経路を、特定の機械と NC 装置が読める書き方に変換する部分。軸の名前、回転軸の向き、工具交換やクーラントの M コードなどは機械ごとに違うので、機械に合ったものを使い、試運転で確かめる。")

@add("single-block")
def f_sb():
    o = view(20, 22, "プログラムを実行する順")
    prog = ["N10 G00 X50 Y20", "N20 G01 Z-5 F200", "N30 X120", "N40 Y80", "N50 G00 Z50"]
    for i, l in enumerate(prog):
        y = 60 + i * 40
        o += rect(40, y - 18, 220, 30, "x-okf" if i == 2 else "x-pt", 4) + txt(54, y + 2, l, "b" if i == 2 else "sm")
    o += poly([(28, 136), (36, 142), (28, 148)], "x-ah")
    o += txt(290, 140, "1行ごとに止まる", "acc")
    o += txt(290, 162, "起動ボタンを押すと、次の1行だけ動く", "sm")
    o += txt(290, 200, "新しいプログラムの1個目・", "sm") + txt(290, 218, "段取りのあとに使う", "sm")
    return T(520, 270, "シングルブロック", o, "シングルブロックは、プログラムを1行ずつ実行し、行ごとに止める運転モード。起動ボタンを押すたびに1行だけ動くので、新しいプログラムや段取りの後に、座標と動きを確かめながら進められる。")

@add("override")
def f_override():
    o = view(20, 22, "操作盤のダイヤルを正面から見た図")
    cx, cy, R = 170, 170, 90
    o += circ(cx, cy, R + 14, "x-pt") + circ(cx, cy, R - 30, "x-dk")
    for i, v in enumerate(range(0, 151, 10)):
        a = math.radians(135 + 270 * i / 15)
        o += line(cx + (R - 8) * math.cos(a), cy + (R - 8) * math.sin(a), cx + R * math.cos(a), cy + R * math.sin(a), "x-dim")
        if v % 50 == 0: o += txt(cx + (R + 26) * math.cos(a), cy + (R + 26) * math.sin(a) + 4, f"{v}", "sm", "middle")
    a = math.radians(135 + 270 * 8 / 15)
    o += line(cx, cy, cx + (R - 34) * math.cos(a), cy + (R - 34) * math.sin(a), "x-mfe")
    o += callout(cx + R * math.cos(a), cy + R * math.sin(a), 300, 60, "送りオーバライド 80%", "start", "acc")
    o += txt(300, 120, "F500 の指令 → 400 mm/min で動く", "sm")
    o += txt(300, 160, "早送り・主軸の回転にも", "sm") + txt(300, 178, "それぞれのオーバライドがある", "sm")
    o += txt(300, 216, "1個目は下げて様子を見る", "acc")
    return T(520, 300, "オーバライド", o, "オーバライドは、プログラムの送り・早送り・主軸の回転の速さを、操作盤のダイヤルで一時的に上げ下げする機能。送りは 0〜150% 程度（機械による）。1個目や不安な所では下げて様子を見て、プログラムを直したら 100% に戻す。")

@add("dry-run")
def f_dry():
    o = view(20, 22, "横から見た図")
    o += rect(60, 220, 320, 60, "x-fr") + rect(140, 200, 120, 20, "x-fr")
    o += pline([(80, 196), (140, 196), (140, 180), (260, 180), (260, 196), (360, 196)], "x-gh")
    o += pline([(80, 116), (140, 116), (140, 100), (260, 100), (260, 116), (360, 116)], "x-ar")
    o += arrow(400, 190, 400, 120) + txt(408, 160, "Z を上げて", "sm") + txt(408, 178, "（浮かせて）動かす", "sm")
    o += callout(200, 180, 120, 290, "本当に削るときの経路", "start", "sm")
    o += callout(200, 100, 120, 50, "試運転の経路：動き・順番・干渉を見る", "start", "acc")
    return T(520, 300, "試運転", o, "試運転（ドライラン）は、実際に削る前に、工具を工作物から浮かせたり、工作物を外したりして、動きだけを確かめる運転。座標の入れ間違い、工具の順番、治具との干渉を、ぶつける前に見つける。")

@add("rapid-traverse")
def f_rapid():
    o = view(20, 22, "上から見た図")
    o += block(240, 120, 220, 120, 0)
    o += pline([(60, 60), (260, 140)], "x-gh") + head(260, 140, math.atan2(80, 200), "x-dh")
    o += pline([(260, 140), (440, 140), (440, 220), (260, 220)], "x-ar") + head(260, 220, math.pi)
    o += pline([(260, 220), (80, 270)], "x-gh")
    o += txt(80, 50, "早送り（G00）：30〜60 m/min", "b") + txt(80, 70, "削らない移動はいちばん速く（目安）", "sm")
    o += txt(270, 110, "切削送り（G01）：0.1〜5 m/min 程度", "acc")
    return T(520, 290, "早送り", o, "早送りは、削らないときに工具やテーブルを最高速で移動させる動き（G00）。今の機械では 30〜60 m/min 程度（目安）。速いぶん、座標を間違えると一瞬でぶつかるので、試運転では早送りのオーバライドを下げる。")

@add("warm-up")
def f_warm():
    o = view(20, 22, "主軸の伸び（Z の変化）と時間")
    o += axes(60, 250, 420, 200, "運転した時間", "Z の変化")
    X = lambda t: 60 + t * 3.6; Y = lambda v: 250 - v * 7
    o += curve(lambda t: 24 * (1 - math.exp(-t / 30)), 0, 110, X, Y, cls="x-ng")
    o += curve(lambda t: 24 * (1 - math.exp(-(t + 30) / 30)) if t >= 0 else 0, 0, 80, lambda t: X(t + 30), Y)
    o += rect(X(0), 60, X(30) - X(0), 190, "x-okf") + txt(X(15), 80, "暖機", "acc", "middle")
    o += txt(X(50), Y(10), "暖機なし：加工中に伸びていく", "ngt")
    o += txt(X(40), Y(24) - 12, "暖機あり：安定してから削る", "acc")
    o += txt(X(15), 268, "15〜30分（目安）", "sm", "middle")
    return T(520, 290, "暖機運転", o, "暖機運転は、加工の前に主軸や送り軸を空運転させ、機械の温度を安定させること。冷えた機械はしばらく伸び続けるので、朝いちばんの加工で寸法がずれる。主軸を段階的に回す暖機プログラムを 15〜30分（目安）回してから削る。")

@add("seating-check")
def f_seat():
    o = view(20, 22, "断面（座面とエアの穴）")
    o += rect(40, 220, 440, 50, "x-cut")
    for x in (110, 360):
        o += rect(x - 30, 200, 60, 20, "x-st") + rect(x - 3, 200, 6, 70, "x-bore")
    o += rect(60, 140, 380, 60, "x-fr")
    o += poly([(330, 200), (345, 192), (352, 200)], "x-ngf")
    o += pline([(110, 270), (110, 206)], "x-ar") + pline([(360, 270), (360, 206)], "x-ar")
    for k in range(3): o += line(370 + k * 6, 196, 384 + k * 10, 180 - k * 4, "x-cool")
    o += callout(342, 194, 400, 80, "切りくずが挟まる → すき間からエアがもれる", "end", "ngt")
    o += callout(110, 203, 60, 290, "エアの圧力が上がれば密着（OK）", "start", "acc")
    o += txt(500, 290, "上がらなければ機械を止める", "ngt", "end")
    return T(520, 300, "着座確認", o, "着座確認は、工作物や工具が座面にきちんと密着しているかを確かめること。座面の小さな穴からエアを出し、すき間がなければ圧力が上がる。切りくずが挟まって浮いていると圧力が上がらないので、加工を始める前に止められる。")

@add("first-article")
def f_first():
    o = view(20, 22, "図面と測定の結果（例）")
    o += rect(40, 50, 200, 200, "x-pt", 4)
    o += rect(80, 100, 120, 100, "x-ol", 2) + circ(140, 150, 26, "x-ol")
    for n, (x, y) in enumerate(((80, 90), (200, 90), (140, 116), (60, 150), (220, 210)), 1):
        o += circ(x, y, 9, "x-ldm") + txt(x, y + 4, str(n), "sm", "middle")
    rows = [("1", "寸法 80.00", "79.98", True), ("2", "寸法 60.00", "60.01", True), ("3", "穴 φ30H7", "30.012", True), ("4", "平面度 0.02", "0.015", True), ("5", "粗さ Ra1.6", "Ra2.1", False)]
    for i, (n, item, val, ok) in enumerate(rows):
        y = 60 + i * 36
        o += rect(270, y, 220, 30, "x-okf" if ok else "x-ngf", 3)
        o += txt(280, y + 20, n + "　" + item, "sm") + txt(480, y + 20, val + ("　合格" if ok else "　不合格"), "acc" if ok else "ngt", "end")
    o += txt(270, 270, "全項目を測り、合格してから量産へ", "b")
    return T(520, 290, "初品確認", o, "初品確認は、段取りや工具交換の後、最初に加工した1個を、図面の全項目について測って合格を確かめること。1つでも外れていれば、直してから次を削る。結果は記録に残し、量産の途中の確認（中間品）と比べる。")

@add("cycle-time")
def f_ct():
    o = view(20, 22, "1個の加工にかかる時間の内訳（例）")
    segs = [(110, "x-okf", "削る"), (24, "x-pt", "早送り"), (36, "x-pt", "工具交換"), (60, "x-top", "着脱")]
    o += bars(130, 70, [("サイクルタイム", segs)], 1.5, 34)
    o += dim(130, 124, 130 + 230 * 1.5, 124, "230 秒", (0, 16), "b")
    o += txt(40, 200, "タクトタイム（売れる速さから決まる、1個に使ってよい時間）とは別のもの。", "sm")
    o += txt(40, 220, "サイクルタイム ≦ タクトタイム なら、1台で間に合う。", "acc")
    return T(520, 250, "サイクルタイム", o, "サイクルタイムは、1個の加工にかかる時間。削る時間に、早送り・工具交換・着脱などの削らない時間を足したもの。必要な生産の速さから決まるタクトタイムと比べて、台数や工程の分け方を決める。")

@add("canned-cycle")
def f_canned():
    o = view(20, 22, "横から見た図（G83 深穴のペック）")
    o += rect(60, 150, 300, 130, "x-cut") + rect(196, 150, 28, 110, "x-bore")
    o += line(210, 50, 210, 120, "x-gh") + txt(220, 54, "初期点", "sm")
    o += line(170, 120, 250, 120, "x-dim") + txt(256, 124, "R点（ここから送り）", "sm")
    depths = [180, 210, 240, 260]
    px = 380
    o += txt(300, 60, "G83 X_ Y_ Z-110 R2 Q30 F_", "b")
    y = 120
    for i, d in enumerate(depths):
        o += line(150 + i * 12, y, 150 + i * 12, d, "x-ar") + head(150 + i * 12, d, math.pi / 2)
        o += line(154 + i * 12, d, 154 + i * 12, 120, "x-gh")
    o += line(60, 260, 360, 260, "x-dim") + txt(366, 264, "Z（穴の底）", "sm")
    o += callout(156, 180, 300, 156, "Q ずつ掘って、R点まで戻る", "start", "acc")
    o += txt(304, 196, "1行で、繰り返しの動きを", "sm") + txt(304, 214, "まとめて指令できる", "sm on")
    return T(520, 290, "固定サイクル", o, "固定サイクルは、穴あけ・タップ・ボーリングのような決まった動きを、1行で指令できる機能。G81（ドリル）、G83（深穴のペック）、G84（タップ）など。位置（X・Y）・深さ（Z）・R点・1回の切込み（Q）を書けば、往復の動きは NC がつくる。")

@add("macro-program")
def f_macro():
    o = view(20, 22, "上から見た図（ボルト穴の円）")
    cx, cy, R = 150, 160, 90
    o += circ(cx, cy, R + 34, "x-top") + circ(cx, cy, R, "x-gh") + circ(cx, cy, 30, "x-bore")
    for k in range(8):
        a = 2 * math.pi * k / 8
        o += circ(cx + R * math.cos(a), cy + R * math.sin(a), 9, "x-bore")
    o += line(cx, cy, cx + R, cy, "x-dim") + txt(cx + 40, cy - 6, "R", "b on")
    code = ["#1 = 8　（穴の数）", "#2 = 0", "WHILE [#2 LT #1] DO1", "  #3 = 360 * #2 / #1", "  G81 X[R*COS[#3]] Y[R*SIN[#3]] …", "  #2 = #2 + 1", "END1"]
    for i, c in enumerate(code): o += txt(300, 70 + i * 22, c, "sm")
    o += txt(300, 250, "数を変えるだけで、別の円にも使える", "acc")
    return T(520, 300, "マクロプログラム", o, "マクロプログラムは、変数・計算・条件分岐・繰り返しを使える NC プログラム。ボルト穴の円や、寸法だけ違う似た部品を、数を変えるだけで削れる。測定の結果で補正を変えるような処理もできる。")

@add("retrofit")
def f_retro():
    o = vmc("nc")
    o += hi_rect(316, 18, 38, 28)
    o += txt(40, 312, "替える：NC装置・サーボモータ・アンプ・配線　そのまま：ベッド・コラム・案内面", "sm")
    return T(520, 320, "レトロフィット", o, "レトロフィットは、古い工作機械の NC 装置・サーボモータ・アンプ・配線などを、新しい世代のものに替える改造。ベッドや案内面などの機械の部分はそのまま使う。部品が手に入らなくなった機械を延命できるが、精度の回復は別に直す必要がある。")

# ================================================================ grinding: the wheel surface
def wheel_surface(mode=""):
    """section of a vitrified wheel surface (above) over the work (below), magnified"""
    o = view(20, 22, "砥石の表面の断面（拡大した模式図）")
    o += rect(30, 40, 460, 140, "x-pt", 0)
    k = 5
    grains = []
    for i in range(12):
        k = (k * 1103515245 + 12345) % 2147483648
        x = 50 + i * 38 + k % 10; y = 150 - (k // 10) % 40
        grains.append((x, y, 13 + k % 5))
    for j, (x, y, r) in enumerate(grains):
        if mode == "shedding" and j in (3, 7):
            o += circ(x, y, r + 1, "x-ngf")
            continue
        n = 6
        pts = [(x + r * math.cos(2 * math.pi * m / n + j), y + r * .9 * math.sin(2 * math.pi * m / n + j)) for m in range(n)]
        if mode == "glazing" and y > 132:
            pts = [(px, min(py, y + r * .35)) for px, py in pts]
        o += poly(pts, "x-ste")
        if mode == "glazing" and y > 132: o += line(x - r * .8, y + r * .35, x + r * .8, y + r * .35, "x-ng")
    for (x1, y1, _), (x2, y2, _) in zip(grains, grains[1:]):
        o += path(f"M{x1 + 8} {y1 - 6} Q {(x1 + x2) / 2} {(y1 + y2) / 2 - 22} {x2 - 8} {y2 - 6}", "x-mfe" if mode == "bond" else "x-ol")
    for i in range(10):
        x = 70 + i * 40
        o += ell(x, 80 + (i % 3) * 22, 10, 7, "x-ngf" if mode == "loading" else "x-bore")
    o += rect(30, 168, 460, 100, "x-cut")
    o += arrow(400, 30, 470, 30) + txt(394, 34, "砥石が回る向き", "sm", "end")
    return o, grains

@add("abrasive-grain")
def f_grain():
    o, g = wheel_surface()
    x, y, r = max(g, key=lambda q: q[1])
    o += circ(x, y + r * .8, 4, "x-ldm")
    o += callout(x, y, 300, 290, "砥粒の角が刃になって、薄く削る", "start", "acc")
    o += callout(110, 80, 60, 290, "気孔（削りかすの逃げ場）", "start", "sm")
    return T(520, 300, "砥粒", o, "砥粒は、砥石の中で実際に削る役目をする硬い粒。角が小さな刃となり、1つの粒が数μm以下の薄い削りかすを出す。材料はアルミナ・炭化ケイ素（一般砥石）と、CBN・ダイヤモンド（超砥粒）。粒の大きさは番手（#60、#120 など）で表す。")

@add("bond")
def f_bond():
    o, g = wheel_surface("bond")
    o += callout(g[4][0] + 20, g[4][1] - 22, 300, 290, "結合剤（粒をつなぐ橋）", "start", "acc")
    o += txt(40, 292, "ビトリファイド・レジノイド・メタル・電着", "sm")
    return T(520, 300, "結合剤", o, "結合剤は、砥粒どうしをつなぎ止めて砥石の形をつくる材料。ガラス質のビトリファイド（形を保ち、ドレスしやすい）、樹脂のレジノイド（弾力があり、仕上げや切断に）、金属のメタルや電着（超砥粒を強く保持）がある。結合の強さは結合度（A〜Z）で表す。")

@add("glazing")
def f_glaze():
    o, g = wheel_surface("glazing")
    o += callout(g[5][0], g[5][1] + 6, 300, 290, "粒の先が平らにすり減る", "start", "ngt")
    o += txt(40, 292, "こすれて熱が出る → 焼けの原因", "sm")
    return T(520, 300, "目つぶれ", o, "目つぶれは、砥粒の先が摩耗して平らになり、切れなくなった状態。粒が落ちずに残るので、こすれて熱が出て、研削焼けやびびりの原因になる。結合度が高すぎる（硬すぎる）砥石で起きやすい。ドレスして新しい刃を出す。")

@add("loading")
def f_load():
    o, g = wheel_surface("loading")
    o += callout(150, 102, 300, 290, "気孔に削りかすが詰まる", "start", "ngt")
    return T(520, 300, "目詰まり", o, "目詰まりは、砥粒のすき間（気孔）に削りかすが詰まり、切れなくなった状態。アルミや軟らかい鋼、樹脂など、粘る材料で起きやすい。気孔の多い砥石にする、クーラントで洗い流す、ドレスする。")

@add("shedding")
def f_shed():
    o, g = wheel_surface("shedding")
    o += callout(g[3][0], g[3][1], 300, 290, "粒が早く抜け落ちる", "start", "ngt")
    o += txt(40, 292, "砥石が減って形と寸法がくずれる", "sm")
    return T(520, 300, "目こぼれ", o, "目こぼれは、砥粒がまだ切れるうちに脱落して、砥石がどんどん減る状態。結合度が低すぎる（軟らかすぎる）砥石や、負荷が大きすぎる条件で起きる。形と寸法がくずれやすい。結合度の高い砥石にするか、切込みを減らす。")

@add("wheel-concentration")
def f_conc():
    o = view(20, 22, "砥粒層の断面（拡大した模式図）")
    for x0, n, lab in ((40, 10, "集中度 50"), (290, 20, "集中度 100")):
        o += rect(x0, 160, 190, 80, "x-pt") + rect(x0, 80, 190, 80, "x-tl")
        k = 3
        for i in range(n):
            k = (k * 1103515245 + 12345) % 2147483648
            o += circ(x0 + 14 + k % 162, 92 + (k // 162) % 58, 7, "x-ste")
        o += txt(x0 + 95, 64, lab, "ttl", "middle")
        o += txt(x0 + 95, 206, "台金", "sm", "middle")
    o += txt(40, 270, "集中度 100 ＝ 砥粒層 1cm³ に 4.4 カラット（体積で約25%）", "sm")
    return T(520, 290, "集中度", o, "集中度は、CBN やダイヤモンドの砥石で、砥粒層に含まれる砥粒の量を表す数字。100 が砥粒層 1cm³ あたり 4.4 カラット（体積で約25%）。高いほど砥石は長持ちするが値段が上がり、切れ味と発熱も変わる。")

@add("cbn")
def f_cbn():
    o = view(20, 22, "砥粒の硬さ（ヌープ硬さの目安）")
    rows = [("アルミナ", 2100, "x-pt"), ("炭化ケイ素", 2500, "x-pt"), ("CBN", 4500, "x-okf"), ("ダイヤモンド", 7000, "x-pt")]
    for i, (lab, v, cls) in enumerate(rows):
        y = 60 + i * 44
        o += txt(140, y + 18, lab, "b" if cls == "x-okf" else "sm", "end") + rect(150, y, v * .044, 26, cls, 3) + txt(156 + v * .044, y + 18, f"約{v:,}", "sm")
    o += txt(40, 260, "CBN：鉄と反応しにくい → 焼入れ鋼・工具鋼を長く研削できる", "acc")
    o += txt(40, 280, "ダイヤモンド：鉄と反応して減る → 超硬・セラミックス向き", "sm")
    return T(520, 296, "CBN", o, "CBN（立方晶窒化ホウ素）は、ダイヤモンドに次いで硬い人工の砥粒。高温でも鉄と反応しにくいので、焼入れ鋼・工具鋼の研削に向き、一般砥石の数十〜数百倍長持ちする（目安）。カムシャフト・ベアリング・歯車の研削に使う。")

@add("truing")
def f_truing():
    o = view(20, 22, "砥石を軸の方向から見た図（振れは誇張）")
    cx, cy = 200, 160
    o += circ(cx + 10, cy, 110, "x-gh")
    o += wheel_end(cx, cy, 104)
    o += poly([(cx + 104, cy - 8), (cx + 150, cy - 16), (cx + 190, cy - 16), (cx + 190, cy + 16), (cx + 150, cy + 16), (cx + 104, cy + 8)], "x-stv")
    o += poly([(cx + 102, cy), (cx + 112, cy - 6), (cx + 112, cy + 6)], "x-dk")
    o += callout(cx + 10 + 110, cy - 30, 340, 60, "振れて出っ張った所（点線）", "start", "ngt")
    o += callout(cx + 104, cy + 20, 320, 250, "ダイヤモンドで削って真円に戻す", "start", "acc")
    return T(520, 300, "ツルーイング", o, "ツルーイングは、砥石の振れや形のくずれを削って直し、正しい形と回転の中心に合わせる作業。砥石を付け替えたときや、総形の形がくずれたときに行う。切れ味を戻すドレッシングと目的が違うが、同時に行うことも多い。")

@add("grinding-burn")
def f_burn():
    o = view(20, 22, "横から見た図（表面近くは断面、層の厚さは誇張）")
    o += rect(40, 150, 440, 120, "x-cut")
    o += rect(40, 150, 300, 14, "x-ngf") + rect(40, 164, 300, 22, "x-okf")
    o += wheel_end(390, 92, 60)
    o += spark(340, 150, 200, 6, 26)
    o += callout(120, 157, 60, 60, "焼き戻されて軟らかくなった層", "start", "ngt")
    o += callout(220, 176, 220, 290, "その下は元の硬さ", "start", "sm")
    o += txt(500, 290, "ひどいと再焼入れ・割れ", "ngt", "end")
    return T(520, 300, "研削焼け", o, "研削焼けは、研削の熱で表面の組織が変わり、焼き戻されて硬さが落ちたり、急に冷えて再焼入れされ、割れが入ったりする不良。見た目では分からないことが多い。切れる砥石・十分なクーラント・切込みを減らすことで防ぎ、ナイタルエッチングなどで検査する。")

@add("nital-etch")
def f_nital():
    o = view(20, 22, "研削した軸の表面を腐食させたあと（上から見た図）")
    o += shaft(40, 150, [(440, 120)])
    o += ell(200, 140, 40, 22, "x-dkv") + ell(330, 170, 26, 16, "x-dkv") + ell(400, 130, 18, 10, "x-pt")
    o += callout(220, 162, 160, 260, "黒っぽい所：焼き戻された（軟らかい）", "start", "ngt")
    o += callout(400, 120, 360, 60, "白い所：再焼入れ", "start", "ngt")
    o += txt(40, 60, "まだらがなければ焼けなし", "acc")
    return T(520, 290, "ナイタルエッチング", o, "ナイタルエッチングは、硝酸とアルコールの液（ナイタル）で表面を軽く腐食させ、研削焼けを色の違いで見つける検査。焼き戻された所は黒っぽく、再焼入れされた所は白く見える。薬品の扱いと、検査のあとの防錆・中和に注意する。")

@add("wheel-balance")
def f_balance_w():
    o = view(20, 22, "砥石とフランジを軸の方向から見た図")
    cx, cy = 190, 160
    o += wheel_end(cx, cy, 110, .45)
    o += circ(cx, cy, 46, "x-st") + circ(cx, cy, 34, "x-gh")
    for a in (200, 280, 330):
        r = math.radians(a)
        o += circ(cx + 34 * math.cos(r), cy + 34 * math.sin(r), 7, "x-ldm")
    o += callout(cx + 34 * math.cos(math.radians(330)), cy + 34 * math.sin(math.radians(330)), 320, 70, "動かせるおもり", "start", "acc")
    o += txt(360, 140, "おもりの位置を変えて、", "sm") + txt(360, 158, "重さの偏りを打ち消す", "sm")
    o += txt(360, 200, "機上の自動バランサも", "sm") + txt(360, 218, "ある", "sm")
    return T(520, 300, "砥石バランス", o, "砥石バランスは、砥石の重さの偏りをなくし、回したときに揺れないようにする調整。フランジの溝にあるおもりの位置を変えて打ち消す。偏りがあると、面にびびりの模様が出て、軸受も傷む。砥石を付けたとき・ドレスで径が減ったときに取り直す。")

@add("carrier")
def f_carrier():
    cy = 150
    o = view(20, 22, "横から見た図（センタで支えた工作物）")
    o += rect(20, cy - 70, 50, 140, "x-pt", 3) + rect(70, cy - 90, 20, 180, "x-st", 2)
    o += rect(90, cy - 80, 14, 16, "x-dk", 2)
    o += centre(126, cy) + shaft(126, cy, [(300, 70)])
    o += rect(140, cy - 56, 40, 112, "x-dkv", 4)
    o += poly([(160, cy - 56), (172, cy - 56), (104, cy - 84), (96, cy - 76)], "x-dkv")
    o += rect(150, cy - 70, 20, 14, "x-st")
    o += centre(426, cy, True)
    o += callout(97, cy - 72, 40, 40, "回し金（主軸と一緒に回る）", "start", "sm")
    o += callout(176, cy + 40, 200, 260, "ケレ（工作物に締め付ける）", "start", "acc")
    o += rot(70, cy, 20, 70, 115, 245)
    return T(520, 290, "ケレ", o, "ケレは、センタで支えた工作物に締め付けて、主軸の回し金から回転を伝える金具。センタは支えるだけで回す力を伝えないので、ケレで回す。ケレを付けた所は削れないので、付け替えて両側を削るか、主軸側を別に仕上げる。")

def centerless(hi):
    o = view(20, 22, "工作物の軸の方向から見た図")
    gx, rx, wx, cy = 140, 400, 270, 170
    o += wheel_end(gx, cy, 120)
    o += circ(rx, cy, 80, "x-dk" if hi != "regulating" else "x-dk") + circ(rx, cy, 14, "x-st")
    o += line(20, cy, 500, cy, "x-cl")
    o += poly([(wx - 18, cy + 18), (wx + 22, cy + 6), (wx + 22, 300), (wx - 18, 300)], "x-st")
    o += circ(wx, cy - 14, 22, "x-ste")
    o += rot(gx, cy, 140, 140, 300, 340) + rot(rx, cy, 96, 96, 200, 240)
    if hi == "height":
        o += line(wx - 60, cy - 14, wx, cy - 14, "x-gh")
        o += dim(wx - 50, cy, wx - 50, cy - 14, "", (0, 0)) + callout(wx - 50, cy - 7, 200, 290, "芯高 h", "end", "acc")
        o += txt(500, 312, "高すぎるとびびり、低すぎると丸くなりにくい（目安：径の 1/2 以下）", "sm", "end")
    if hi == "regulating":
        o += callout(rx + 60, cy - 54, 430, 50, "調整車（ゴム結合・遅く回す）", "end", "acc")
        o += txt(500, 312, "工作物を回す速さと送る速さを決める", "sm", "end")
    if hi == "blade":
        o += hi_rect(wx - 18, cy + 8, 40, 120)
        o += callout(wx + 22, cy + 60, 320, 296, "受板（下から支える）", "start", "acc")
    o += callout(gx, cy - 120, 60, 40, "砥石", "start", "sm") + callout(wx, cy - 36, 230, 50, "工作物", "end", "sm")
    if hi != "regulating": o += callout(rx + 40, cy - 70, 470, 70, "調整車", "end", "sm")
    return o

@add("centering-height")
def f_ch():
    return T(520, 320, "芯高", centerless("height"), "芯高は、センタレス研削で、工作物の中心を砥石と調整車の中心を結ぶ線より上げる高さ。上げることで、丸みの山と谷が回るたびに削られて真円に近づく。高すぎるとびびる。旋削では、刃先の高さを工作物の中心に合わせることも芯高という。")

@add("regulating-wheel")
def f_rw():
    return T(520, 320, "調整車", centerless("regulating"), "調整車は、センタレス研削で、工作物を押さえて回転させ、送る役目をする車。ゴムなどの結合剤で摩擦を大きくし、砥石よりずっと遅く回して、工作物の回る速さを決める。通し送りでは少し傾けて、工作物を軸の方向に送る。")

@add("work-rest-blade")
def f_blade():
    return T(520, 320, "受板", centerless("blade"), "受板は、センタレス研削で、砥石と調整車の間で工作物を下から支える板。上の面は斜めになっていて、工作物を調整車の側へ寄せる。耐摩耗のため先に超硬を付ける。高さで芯高が決まる。")

@add("through-feed")
def f_thru():
    o = view(20, 22, "上から見た図")
    o += wheel(260, 90, 300, 70, False)
    o += poly([(110, 186), (410, 172), (412, 232), (112, 246)], "x-dkv")
    for i, x in enumerate((40, 150, 260, 370)):
        o += shaft(x, 148, [(80, 30)])
    o += arrow(400, 290, 480, 290) + txt(394, 294, "工作物が次々に通り抜ける", "acc", "end")
    o += txt(110, 270, "調整車を少し傾ける（1〜5°、目安）→ 工作物を前へ送る", "sm")
    o += callout(400, 60, 470, 40, "砥石", "end", "sm")
    return T(520, 300, "通し送り研削", o, "通し送り研削は、センタレス研削で、調整車を少し傾けておき、工作物を砥石と調整車の間に次々と通しながら削る方法。止めずに流れるので、ピン・ころ・棒のような段のない部品を、非常に速く大量に仕上げられる。")

@add("quill")
def f_quill():
    cy = 150
    o = view(20, 22, "断面（内面研削）")
    o += rect(30, cy - 100, 60, 200, "x-dk", 3)
    o += rect(90, cy - 80, 160, 160, "x-cut") + rect(90, cy - 34, 160, 68, "x-bore")
    o += rect(150, cy - 22, 70, 44, "x-gw", 3)
    o += rect(220, cy - 9, 180, 18, "x-st") + rect(400, cy - 40, 100, 80, "x-pt", 4)
    o += pline([(220, cy - 9), (310, cy - 11), (400, cy - 9)], "x-gh")
    o += callout(300, cy, 300, 260, "クイル（細く長い軸）", "start", "acc")
    o += callout(185, cy - 22, 150, 40, "小さな砥石", "start", "sm")
    o += txt(300, 290, "細く長いほどたわむ → 太く短く選ぶ", "sm")
    o += cl(20, cy, 510, cy)
    return T(520, 300, "クイル", o, "クイルは、内面研削で、砥石を先端に付けて穴の中に差し込む細い軸。穴より細く、深さより長くなければならないので、たわみやすい。たわむと穴がテーパになり、びびりが出る。できるだけ太く短いクイルを選ぶ。")

@add("magnetic-chuck")
def f_magchuck():
    o = view(20, 22, "断面（電磁チャックと工作物）")
    o += rect(40, 190, 440, 70, "x-pt", 3)
    for k in range(11):
        o += rect(50 + k * 40, 176, 34, 14, "x-dkv" if k % 2 else "x-st", 1)
    o += rect(120, 140, 280, 36, "x-fr")
    for k in range(5):
        x = 140 + k * 56
        o += path(f"M{x} 182 Q {x + 20} 128 {x + 40} 182", "x-ar")
    o += wheel_end(260, 70, 50)
    o += callout(380, 160, 420, 120, "磁力の通り道", "start", "acc")
    o += callout(70, 182, 60, 290, "N・S の極が交互に並ぶ", "start", "sm")
    o += txt(500, 290, "鉄の工作物だけ。終わったら脱磁する", "sm", "end")
    return T(520, 300, "電磁チャック", o, "電磁チャックは、電磁石の力で鉄の工作物を面全体で吸い付けて固定する台。平面研削盤で、薄い板や小物をそのまま並べて削れる。吸い付ける力で薄い板は反りがまっすぐになり、外すと戻ることがある。加工後は脱磁する。")

@add("grinding-ratio")
def f_gratio():
    o = view(20, 22, "削った体積と減った砥石の体積")
    o += block(60, 110, 200, 110, 40) + txt(160, 170, "削った工作物 Vw", "b on", "middle")
    o += block(330, 196, 24, 24, 10, "x-gw") + txt(342, 246, "減った砥石 Vs", "sm", "middle")
    o += txt(300, 80, "研削比 G ＝ Vw ÷ Vs", "b")
    o += txt(300, 110, "一般砥石：数〜数十", "sm") + txt(300, 130, "CBN 砥石：数百〜数千（目安）", "acc")
    return T(520, 270, "研削比", o, "研削比は、削り取った工作物の体積を、減った砥石の体積で割った値。大きいほど砥石が長持ちする。一般砥石では数〜数十、CBN では数百〜数千（目安）。条件が強いほど小さくなる。")

@add("specific-removal-rate")
def f_qprime():
    o = view(20, 22, "横から見た図（平面研削）")
    o += rect(40, 180, 440, 80, "x-fr")
    o += rect(40, 164, 200, 16, "x-okf")
    o += wheel_end(270, 108, 72)
    o += arrow(400, 280, 330, 280) + txt(406, 284, "vw（mm/s）", "sm")
    o += dim(30, 164, 30, 180, "", (0, 0)) + txt(24, 176, "a", "b", "end")
    o += txt(300, 40, "Q′ ＝ a × vw（mm³/mm·s）", "b")
    o += txt(300, 60, "砥石の幅 1mm あたり、1秒に削る体積", "sm")
    o += txt(300, 80, "一般 1〜10、高能率 数十以上（目安）", "sm")
    return T(520, 300, "比研削量", o, "比研削量 Q′ は、砥石の幅 1mm あたり、1秒間に削り取る体積（mm³/mm·s）。切込み a × 工作物の速さ vw で計算し、研削の強さを表す。砥石や機械の能力を比べるときの共通の物差しになる。")

@add("cover-swing")
def f_cover():
    o = view(20, 22, "主軸の方向から見た図（内面研削盤）")
    cx, cy = 200, 160
    o += circ(cx, cy, 120, "x-pt") + circ(cx, cy, 104, "x-bore")
    o += circ(cx, cy, 70, "x-dk")
    for a in (90, 210, 330):
        r = math.radians(a)
        o += poly([(cx + 40 * math.cos(r - .2), cy + 40 * math.sin(r - .2)), (cx + 92 * math.cos(r - .12), cy + 92 * math.sin(r - .12)), (cx + 92 * math.cos(r + .12), cy + 92 * math.sin(r + .12)), (cx + 40 * math.cos(r + .2), cy + 40 * math.sin(r + .2))], "x-st")
    o += circ(cx, cy, 100, "x-gh")
    o += dim(cx - 104, 296, cx + 104, 296, "", (0, 0)) + txt(cx, 290, "カバー振り（カバーの内径）", "acc", "middle")
    o += callout(cx + 86, cy - 40, 360, 60, "爪の先が回る円", "start", "sm")
    o += callout(cx + 112, cy, 360, 120, "カバー", "start", "sm")
    o += txt(360, 180, "回るもの（爪・ワーク）は", "sm") + txt(360, 198, "この内側に収まること", "sm")
    return T(520, 310, "カバー振り", o, "カバー振りは、内面研削盤などで、チャックのまわりを囲むカバーの内径。チャックの爪や工作物など、回るものはこの内側に収まらなければならない。爪が外に出る分だけ、つかめる工作物の外径は小さくなる。")

@add("honing")
def f_honing():
    o = view(20, 22, "穴の断面")
    o += rect(40, 60, 440, 50, "x-cut") + rect(40, 210, 440, 50, "x-cut")
    o += rect(40, 110, 440, 100, "x-pt")
    for k in range(0, 18):
        x = 40 + k * 22
        if x + 58 <= 480: o += line(x, 110, x + 58, 210, "x-gh") + line(x + 58, 110, x, 210, "x-gh")
    o += rect(200, 124, 120, 72, "x-st") + rect(220, 112, 80, 12, "x-gw") + rect(220, 196, 80, 12, "x-gw")
    o += rect(250, 20, 20, 104, "x-stv")
    o += arrow2(330, 160, 410, 160) + txt(370, 150, "往復", "acc", "middle")
    o += rot(260, 50, 30, 8, 200, 340) + txt(296, 46, "回転", "acc")
    o += callout(260, 112, 120, 290, "砥石を穴の壁に押し広げる", "start", "acc")
    o += txt(500, 290, "クロスハッチ（30〜60°、目安）", "sm", "end")
    return T(520, 300, "ホーニング", o, "ホーニングは、砥石を穴の壁に押し広げて、回転と往復を同時にさせて穴を仕上げる加工。真円度・円筒度と面を整え、壁に交差する細い筋（クロスハッチ）を残す。筋に油がたまるので、エンジンのシリンダや油圧の穴に使う。")

@add("lapping")
def f_lap():
    o = view(20, 22, "断面（定盤と工作物）")
    o += rect(40, 200, 440, 50, "x-dkv", 3)
    for x in (100, 300):
        o += rect(x, 150, 120, 46, "x-fr")
    k = 9
    for i in range(60):
        k = (k * 1103515245 + 12345) % 2147483648
        o += circ(104 + k % 112 + (200 if i % 2 else 0), 198, 2.2, "x-ste")
    o += arrow(140, 130, 200, 130) + arrow(340, 130, 400, 130)
    o += callout(260, 198, 260, 290, "砥粒と油（遊離砥粒）", "start", "sm")
    o += callout(160, 150, 120, 80, "工作物（軽く押さえる）", "start", "sm")
    o += callout(60, 230, 40, 290, "定盤（ラップ）", "start", "sm")
    o += txt(500, 60, "平面度 0.1〜1μm・鏡面（目安）", "acc", "end")
    return T(520, 300, "ラッピング", o, "ラッピングは、定盤（ラップ）と工作物の間に細かい砥粒と油を入れて、すり合わせながら少しずつ削る仕上げ。平面度・面粗さを非常に細かくでき、ゲージブロック・シール面・ウエハなどに使う。")

@add("superfinishing")
def f_superfin():
    cy = 170
    o = view(20, 22, "横から見た図")
    o += shaft(40, cy, [(440, 100)])
    o += rect(220, 70, 60, 50, "x-gw", 3) + rect(236, 40, 28, 30, "x-pt")
    o += arrow2(196, 96, 304, 96)
    o += txt(250, 34, "細かい砥石を軽く押し当てる", "sm", "middle")
    o += txt(316, 92, "細かく揺らす", "acc") + txt(316, 110, "（数mm・毎分数百〜数千回、目安）", "sm")
    o += rot_axis_h(30, cy, 40)
    o += line(280, cy - 50, 480, cy - 50, "x-mfe")
    o += txt(40, 290, "研削の山をならし、Ra 0.05〜0.2μm 程度の油の保ちやすい面に（目安）", "sm")
    o += cl(20, cy, 500, cy)
    return T(520, 300, "超仕上げ", o, "超仕上げは、細かい砥石を軽い力で押し当て、短い振幅で細かく揺らしながら面を仕上げる加工。研削の細かい山をならし、軸受の転がり面やシャフトのシール面を、なめらかで油を保ちやすい面にする。")

# ================================================================ gears
@add("module")
def f_module():
    o = view(20, 22, "歯車を軸の方向から見た図")
    for cx, m, z, lab in ((140, 9, 20, "m ＝ 9（歯が大きい）"), (380, 6, 30, "m ＝ 6（歯が小さい）")):
        o += poly(gear(cx, 160, m, z), "x-ste") + circ(cx, 160, 18, "x-bore")
        o += circ(cx, 160, m * z / 2, "x-gh")
        o += txt(cx, 286, lab, "b", "middle")
    o += txt(260, 40, "直径 d ＝ モジュール m × 歯数 z（どちらも d ＝ 180）", "sm", "middle")
    return T(520, 300, "モジュール", o, "モジュールは、歯車の歯の大きさを表す数値（mm）。ピッチ円の直径 d ＝ m × z（歯数）で、同じ直径なら m が大きいほど歯が大きく数が少ない。かみ合う歯車は、モジュールと圧力角が同じでなければならない。")

@add("involute")
def f_involute():
    o = view(20, 22, "基礎円に巻いた糸をほどく")
    cx, cy, rb = 170, 190, 90
    o += circ(cx, cy, rb, "x-ste")
    pts = []
    for i in range(0, 61):
        t = i / 60 * 1.6
        x = cx + rb * (math.cos(-math.pi / 2 + t) + t * math.sin(-math.pi / 2 + t))
        y = cy + rb * (math.sin(-math.pi / 2 + t) - t * math.cos(-math.pi / 2 + t))
        pts.append((x, y))
    o += pline(pts, "x-mfe")
    for t in (.5, 1.0, 1.5):
        a = -math.pi / 2 + t
        tx, ty = cx + rb * math.cos(a), cy + rb * math.sin(a)
        ex, ey = tx + rb * t * math.sin(a), ty - rb * t * math.cos(a)
        o += line(tx, ty, ex, ey, "x-dim") + circ(ex, ey, 3, "x-ld")
    o += callout(*pts[45], 320, 80, "インボリュート曲線（歯の形）", "start", "acc")
    o += callout(cx, cy - rb, 60, 60, "基礎円", "start", "sm")
    o += txt(330, 200, "ほどいた糸の先が描く線", "sm") + txt(330, 220, "中心の距離がずれても", "sm") + txt(330, 238, "なめらかにかみ合う", "sm")
    return T(520, 300, "インボリュート", o, "インボリュートは、円（基礎円）に巻いた糸をぴんと張ってほどいたとき、糸の先が描く曲線。この形の歯は、中心の距離が少しずれても回転がなめらかに伝わり、ラックのような直線の刃で削り出せるので、ほとんどの歯車に使われる。")

@add("generating")
def f_gen():
    o = view(20, 22, "軸の方向から見た図（ラック形の刃で歯を削り出す）")
    cx, cy, m, z = 260, 330, 14, 24
    r = m * z / 2; p = math.pi * m
    base = rack(60, 460, cy - r, m, phase=(cx - 60) % p, up=False)
    def place(th):
        out = []
        for x, y in base:
            u, v = x - cx + r * th, cy - y
            out.append((cx + u * math.cos(th) - v * math.sin(th), cy - (u * math.sin(th) + v * math.cos(th))))
        return out
    o += poly(gear(cx, cy, m, z, phase=-math.pi / 2), "x-ste")
    for i in range(-6, 7):
        if i: o += pline(place(i * .035), "x-gh")
    o += poly(base + [(460, cy - r - 70), (60, cy - r - 70)], "x-tlv")
    o += arrow(330, 70, 410, 70) + txt(420, 74, "刃が動く", "acc")
    o += rot(cx, cy, r + 40, r + 40, 300, 330) + txt(470, 200, "歯車が回る", "acc", "end")
    o += txt(500, 290, "点線：少しずつ位置を変えた刃。重ねると歯の形になる", "sm on", "end")
    return T(520, 300, "創成", o, "創成は、工具と工作物を、かみ合う歯車（またはラックと歯車）のように動かしながら、歯の形を少しずつつくり出す加工法。1つの工具で、歯数の違う歯車を正しいインボリュートに削れる。ホブ切り・ギヤシェーパ・歯車研削などがこの方式。")

@add("hob")
def f_hob():
    o = view(20, 22, "横から見た図")
    o += rect(60, 170, 300, 80, "x-ste", 3)
    for k in range(16): o += line(70 + k * 18, 170, 80 + k * 18, 250, "x-ol")
    o += rect(90, 70, 240, 70, "x-tlv", 4)
    for k in range(13): o += line(100 + k * 18, 70, 92 + k * 18, 140, "x-fl")
    o += rect(30, 98, 60, 14, "x-stv") + rect(330, 98, 60, 14, "x-stv")
    o += rot_axis_h(60, 105, 40) + rot(210, 210, 160, 18, 20, 160)
    o += callout(300, 80, 360, 50, "ホブ（ねじ状に刃が並ぶ）", "start", "sm")
    o += callout(300, 200, 420, 200, "歯車（工作物）", "start", "sm")
    o += txt(40, 290, "ホブが1回転すると歯車が1歯ぶん回る（1条ホブ）→ 同期して歯を創成", "acc")
    return T(520, 300, "ホブ", o, "ホブは、ねじ状に切れ刃が並んだ歯切り工具。ホブと工作物を、ねじと歯車がかみ合うように同期して回しながら、軸の方向に送って歯を削る（ホブ切り）。平歯車・はすば歯車を速く削れ、自動車の歯車の多くはこの方法で歯を切る。")

@add("tooth-profile")
def f_profile():
    o = view(20, 22, "歯の断面（歯形）") + view(300, 22, "歯を外から見た図（歯すじ）")
    pts = gear(150, 400, 22, 18, phase=-math.pi / 2)
    o += poly(pts, "x-ste")
    o += circ(150, 400, 22 * 18 / 2, "x-gh")
    o += callout(186, 150, 60, 60, "歯形（インボリュート）", "start", "acc")
    for x0, lab, sl in ((320, "平歯車", 0), (420, "はすば歯車", 30)):
        o += rect(x0, 70, 70, 180, "x-st", 3)
        for k in range(5):
            y = 80 + k * 36
            o += line(x0, y, x0 + 70, y + sl, "x-mfe" if k == 2 else "x-ol")
        o += txt(x0 + 35, 272, lab, "sm", "middle")
    o += txt(410, 56, "青：歯すじ（幅の方向の線）", "sm", "middle")
    return T(520, 290, "歯形", o, "歯形は、歯車の歯を軸に直角に切った断面の形（多くはインボリュート）。歯すじは、歯の幅の方向に沿った線で、平歯車ではまっすぐ、はすば歯車では斜めになる。歯形と歯すじの狂いを測って、歯車の精度を判定する。")

@add("crowning")
def f_crown():
    o = view(20, 22, "歯面を正面から見た図（歯の幅の方向、膨らみは誇張）")
    o += rect(60, 60, 180, 200, "x-st", 3)
    o += path("M 150 60 Q 196 160 150 260", "x-mfe") + line(150, 60, 150, 260, "x-gh")
    o += ell(170, 160, 16, 50, "x-okf")
    o += txt(60, 286, "左：クラウニングあり", "sm")
    o += rect(300, 60, 180, 200, "x-st", 3)
    o += line(390, 60, 390, 260, "x-ol")
    o += poly([(392, 60), (406, 60), (400, 110), (392, 110)], "x-ngf")
    o += txt(300, 286, "右：なし（軸が傾くと端に当たる）", "sm")
    o += callout(186, 160, 250, 40, "幅の中央を数μm膨らませる", "start", "acc")
    return T(520, 300, "クラウニング", o, "クラウニングは、歯の幅の中央をわずかに（数μm〜十数μm、目安）膨らませる修整。軸のたわみや組み付けの傾きがあっても、歯の端だけに力が集中せず、当たりが中央に来る。騒音と歯の欠けを防ぐ。")

@add("tooth-thickness")
def f_tthk():
    o = view(20, 22, "歯の断面（拡大）")
    cx, cy, m, z = 260, 560, 26, 34
    o += poly(gear(cx, cy, m, z, phase=-math.pi / 2), "x-ste")
    r = m * z / 2
    o += path(f"M{cx - 110} {cy - math.sqrt(r * r - 110 * 110)} A {r} {r} 0 0 1 {cx + 110} {cy - math.sqrt(r * r - 110 * 110)}", "x-gh")
    psi = math.pi / (2 * z)
    a1, a2 = -math.pi / 2 - psi, -math.pi / 2 + psi
    p1 = (cx + r * math.cos(a1), cy + r * math.sin(a1)); p2 = (cx + r * math.cos(a2), cy + r * math.sin(a2))
    o += line(*p1, *p2, "x-mfe")
    o += callout((p1[0] + p2[0]) / 2, p1[1], 320, 70, "歯厚（ピッチ円の上で測る）", "start", "acc")
    o += callout(cx + 100, cy - math.sqrt(r * r - 100 * 100), 400, 200, "ピッチ円", "start", "sm on")
    o += txt(40, 280, "歯厚を少し薄くして、バックラッシをつくる", "sm on")
    return T(520, 290, "歯厚", o, "歯厚は、歯の厚さ。ピッチ円の上の弧の長さ（または弦の長さ）で表し、またぎ歯厚やオーバーピン寸法で測る。歯厚を基準より少し薄くして、かみ合う歯車どうしのすき間（バックラッシ）をつくる。")

@add("backlash")
def f_backlash():
    o = view(20, 22, "かみ合う歯の断面（すき間は誇張）")
    m, z, cy = 8, 18, 186
    r = m * z / 2
    o += poly(gear(190, cy + r, m, z, phase=-math.pi / 2 + .05), "x-ste")
    o += poly(gear(190, cy - r, m, z, phase=math.pi / 2 + math.pi / z), "x-st")
    o += line(60, cy, 330, cy, "x-cl")
    o += callout(186, cy, 340, 134, "すき間（バックラッシ）", "start", "acc")
    o += txt(340, 220, "少なすぎ：熱で詰まる", "sm") + txt(340, 238, "多すぎ：逆転でガタが出る", "sm")
    return T(520, 344, "バックラッシ", o, "バックラッシは、かみ合う歯車やねじとナットの間にある、回る向きのわずかなすき間。潤滑と熱膨張のために少しは必要だが、多すぎると逆転したときにガタが出て、位置決めが狂う。工作機械の送りでは、予圧やバックラッシ補正で打ち消す。")

@add("gear-grade")
def f_grade():
    o = view(20, 22, "精度等級と許容値（例：歯形の誤差、目安）")
    o += axes(70, 250, 410, 210, "", "許容値") + txt(480, 286, "等級（数が小さいほど高精度）", "sm", "end")
    for i, g in enumerate(range(3, 11)):
        v = 3 * 1.41 ** (g - 3)
        x = 90 + i * 48
        o += rect(x, 250 - v * 2.5, 30, v * 2.5, "x-okf" if g in (5, 6) else "x-pt", 2)
        o += txt(x + 15, 266, str(g), "sm", "middle")
    o += txt(300, 80, "1つ上がるごとに許容値は約1.4倍", "sm")
    o += txt(290, 100, "自動車の変速機で 5〜7 級程度（目安）", "acc")
    return T(520, 296, "精度等級", o, "精度等級は、歯車の精度を規格（ISO 1328 / JIS B 1702 など、最新版を確かめる）で決めた段階で表したもの。数が小さいほど高精度で、1つ上がるごとに許容値はおよそ1.4倍になる。歯形・歯すじ・ピッチ・振れのそれぞれに許容値がある。")

@add("crossing-angle")
def f_cross():
    o = view(20, 22, "上から見た図（ギヤスカイビング）")
    o += rect(80, 120, 360, 80, "x-ste", 3)
    for k in range(18): o += line(90 + k * 20, 120, 90 + k * 20, 200, "x-ol")
    o += line(40, 160, 480, 160, "x-cl")
    a = math.radians(20)
    cx, cy = 260, 160
    o += poly([(cx - 70 * math.cos(a) - 20 * math.sin(a), cy - 70 * math.sin(a) + 20 * math.cos(a)), (cx + 70 * math.cos(a) - 20 * math.sin(a), cy + 70 * math.sin(a) + 20 * math.cos(a)), (cx + 70 * math.cos(a) + 20 * math.sin(a), cy + 70 * math.sin(a) - 20 * math.cos(a)), (cx - 70 * math.cos(a) + 20 * math.sin(a), cy - 70 * math.sin(a) - 20 * math.cos(a))], "x-tlv")
    o += line(cx - 220 * math.cos(a), cy - 220 * math.sin(a), cx + 220 * math.cos(a), cy + 220 * math.sin(a), "x-ar")
    o += path(f"M{cx + 150} {cy} A 150 150 0 0 1 {cx + 150 * math.cos(a)} {cy + 150 * math.sin(a)}", "x-dim")
    o += txt(500, cy + 74, "交差角 Σ（10〜30°、目安）", "acc", "end")
    o += callout(cx - 60, cy - 30, 60, 60, "工具（カッタ）の軸", "start", "sm") + callout(80, 160, 60, 260, "工作物の軸", "start", "sm")
    return T(520, 300, "交差角", o, "交差角は、ギヤスカイビングで、工具の軸と工作物の軸を傾ける角度。両方を同期して回すと、傾けた分だけ刃が歯すじの方向に滑って、削る動きが生まれる。角度が大きいほど削る速さは上がるが、工具の形と干渉の条件が厳しくなる。")

@add("pressure-angle")
def f_pa():
    o = view(20, 22, "かみ合いの点の近く（軸の方向から見た図）")
    c1, c2, r1, r2 = (150, 430), (150, -150), 260, 320
    P = (150, 170)
    a = math.radians(20)
    o += path(f"M{P[0] - 160} {c1[1] - math.sqrt(r1 * r1 - 160 * 160)} A {r1} {r1} 0 0 1 {P[0] + 160} {c1[1] - math.sqrt(r1 * r1 - 160 * 160)}", "x-gh")
    o += line(20, 170, 480, 170, "x-dim")
    o += line(P[0] - 140 * math.cos(a), P[1] - 140 * math.sin(a), P[0] + 300 * math.cos(a), P[1] + 300 * math.sin(a), "x-ar")
    o += path(f"M{P[0] + 120} {P[1]} A 120 120 0 0 1 {P[0] + 120 * math.cos(a)} {P[1] + 120 * math.sin(a)}", "x-dim")
    o += txt(P[0] + 128, P[1] + 30, "α ＝ 20°", "acc")
    o += circ(*P, 5, "x-ldm")
    o += callout(P[0] + 260 * math.cos(a), P[1] + 260 * math.sin(a), 380, 280, "力の向き（作用線）", "end", "acc")
    o += txt(330, 150, "ピッチ円の接線", "sm")
    o += callout(*P, 60, 80, "ピッチ点", "start", "sm")
    return T(520, 300, "圧力角", o, "圧力角は、かみ合う歯どうしが押し合う力の向き（作用線）が、ピッチ円の接線に対して傾いている角度。標準は 20°。大きいほど歯の根元が太く強くなるが、軸受を押す力が増え、かみ合いの重なりは減る。かみ合う歯車は圧力角をそろえる。")

@add("helix-angle")
def f_helix():
    o = view(20, 22, "はすば歯車を外から見た図")
    o += rect(80, 70, 340, 170, "x-st", 4)
    for k in range(-4, 12):
        x = 80 + k * 36
    a = math.radians(30)
    for k in range(-6, 12):
        x0 = 80 + k * 34
        xa, ya, xb, yb = x0, 70, x0 + 170 * math.tan(a), 240
        if xb < 80 or xa > 420: continue
        if xa < 80: ya = 70 + (80 - xa) / math.tan(a); xa = 80
        if xb > 420: yb = 240 - (xb - 420) / math.tan(a); xb = 420
        o += line(xa, ya, xb, yb, "x-ol")
    o += line(250, 50, 250, 260, "x-cl")
    o += line(250, 70, 250 + 170 * math.tan(a), 240, "x-mfe")
    o += path(f"M250 150 A 80 80 0 0 0 {250 + 80 * math.sin(a)} {70 + 80 * math.cos(a)}", "x-dim")
    o += txt(280, 170, "β", "acc on")
    o += txt(400, 284, "ねじれ角 β（15〜30°、目安）。静かに回るが、軸の方向に力が出る", "sm", "end")
    return T(520, 296, "ねじれ角", o, "ねじれ角は、はすば歯車の歯すじが、軸に対して傾いている角度。傾けると歯が少しずつかみ合うので、平歯車より静かで強いが、軸の方向に力（スラスト）が出るので、軸受で受ける。自動車の変速機では 15〜30° 程度（目安）。")

@add("profile-shift")
def f_shift():
    o = view(20, 22, "歯の断面（歯数の少ない歯車）")
    m, z, gy = 16, 12, 200
    o += poly(gear(140, gy, m, z, phase=-math.pi / 2), "x-ste") + circ(140, gy, 26, "x-bore")
    o += poly(gear(380, gy, m, z, phase=-math.pi / 2, x=.5), "x-ste") + circ(380, gy, 26, "x-bore")
    ra = lambda x: m * z / 2 - m * (1.25 - x)
    rootp = lambda cx, x: (cx + ra(x) * math.cos(-math.pi / 2 + math.pi / z), gy + ra(x) * math.sin(-math.pi / 2 + math.pi / z))
    o += txt(140, 40, "転位なし（x ＝ 0）", "b", "middle") + txt(380, 40, "正の転位（x ＝ +0.5）", "acc", "middle")
    o += callout(*rootp(140, 0), 40, 70, "根元がえぐれる（切下げ）", "start", "ngt")
    o += callout(*rootp(380, .5), 400, 70, "根元が太く強い", "start", "acc")
    return T(520, 330, "転位", o, "転位は、歯を削る工具の位置を半径方向にずらして、歯の形を少し変えること。正の転位では歯の根元が太くなり、歯数が少ないときの切下げ（根元がえぐれること）を防ぎ、強さが上がる。中心の距離を合わせるのにも使う。")

@add("contact-ratio")
def f_contact_ratio():
    o = view(20, 22, "かみ合いの間に、かみ合っている歯の組の数（かみあい率 1.6 の例）")
    o += axes(60, 220, 420, 140, "回転", "組の数")
    X = lambda t: 60 + t * 120
    for k in range(3):
        o += rect(X(k), 220 - 100, X(k + .6) - X(k), 100, "x-okf", 2) + rect(X(k + .6), 220 - 50, X(k + 1) - X(k + .6), 50, "x-pt", 2)
    o += txt(X(.3), 110, "2組", "acc", "middle") + txt(X(.8), 160, "1組", "sm", "middle")
    o += txt(60, 260, "1.6 なら、60% の時間は2組、40% は1組でかみ合う", "sm")
    o += txt(60, 280, "大きいほど力が分かれ、静かに回る（平歯車で 1.4〜1.8、目安）", "sm")
    return T(520, 296, "かみあい率", o, "かみあい率は、同時にかみ合っている歯の組の数の平均。1.6 なら、60% の時間は2組、残りは1組でかみ合う。1 より大きくないと回転が途切れる。大きいほど1枚の歯の負担が減り、音が小さくなる。はすば歯車では重なりの分が足される。")

@add("transmission-error")
def f_te():
    o = view(20, 22, "出力の歯車の回転の進み・遅れ")
    o += axes(60, 160, 420, 120, "入力の回転", "進み・遅れ")
    o += line(60, 160, 480, 160, "x-gh")
    o += curve(lambda t: 26 * math.sin(t * 2 * math.pi * 6) + 6 * math.sin(t * 2 * math.pi), 0, 1, lambda t: 60 + t * 410, lambda v: 160 - v, 240)
    o += dim(60 + 410 / 6 * 1.25, 236, 60 + 410 / 6 * 2.25, 236, "", (0, 0)) + txt(60 + 410 / 6 * 1.75, 254, "1歯ごとの波", "acc", "middle")
    o += txt(60, 280, "かみ合いの周波数（歯数 × 回転数）の音になる", "sm")
    return T(520, 296, "伝達誤差", o, "伝達誤差は、入力の歯車を一定の速さで回したとき、出力の歯車の回転がわずかに進んだり遅れたりする量。歯の形の狂いや、力で歯がたわむことで生まれ、1歯ごとの波が歯車のうなり音（ギヤノイズ）になる。電気自動車では特に小さくする。")

@add("pitting")
def f_pit():
    o = view(20, 22, "歯面を正面から見た図")
    o += rect(80, 60, 300, 200, "x-st", 4)
    o += line(80, 160, 380, 160, "x-gh") + txt(390, 164, "ピッチ線", "sm")
    k = 3
    for i in range(30):
        k = (k * 1103515245 + 12345) % 2147483648
        o += circ(100 + k % 260, 160 + (k // 260) % 40 - 4, 2 + k % 4, "x-ngf")
    o += callout(200, 170, 360, 220, "小さな穴（ピッチング）", "start", "ngt")
    o += txt(80, 286, "ピッチ線の近く・少し根元側に出やすい", "sm")
    return T(520, 300, "ピッチング", o, "ピッチングは、歯面に小さな穴が点々とあく損傷。繰り返し押されることで表面の下に疲れのき裂ができ、かけらが抜ける。ピッチ線の近くに出やすい。歯面の硬さ・粗さ・潤滑油の粘度と清浄度で防ぐ。")

@add("case-depth")
def f_case():
    o = view(20, 22, "歯の断面") + view(290, 22, "表面からの深さと硬さ")
    m = 30
    m, z = 22, 10
    cy = 100 + m * z / 2 + m
    o += poly(gear(150, cy, m, z, phase=-math.pi / 2), "x-okf") + poly(gear(150, cy, m * .9, z, phase=-math.pi / 2), "x-ste")
    o += callout(150 + 10, 104, 40, 60, "硬くした層（浸炭焼入れ）", "start", "acc")
    o += axes(300, 250, 190, 190, "深さ", "硬さ")
    X = lambda d: 300 + d * 120; Y = lambda h: 250 - (h - 300) * .4
    o += curve(lambda d: 300 + 450 / (1 + math.exp((d - .9) * 6)), 0, 1.5, X, Y)
    o += line(300, Y(550), 490, Y(550), "x-gh") + txt(490, Y(550) - 6, "550 HV", "sm", "end")
    o += line(X(.9), Y(550), X(.9), 250, "x-gh") + txt(X(.9), 268, "有効硬化層深さ", "acc", "middle")
    return T(520, 300, "有効硬化層深さ", o, "有効硬化層深さは、浸炭焼入れなどで硬くした表面の層のうち、決めた硬さ（多くは 550 HV）以上ある深さ。断面の硬さを表面から測って決める。歯車ではモジュールに合わせて 0.5〜1.5mm 程度（目安）を指定し、研削でその分を削りすぎないようにする。")

@add("shaving")
def f_shaving():
    o = view(20, 22, "上から見た図")
    o += rect(80, 130, 360, 70, "x-st", 3)
    for k in range(18): o += line(90 + k * 20, 130, 90 + k * 20, 200, "x-ol")
    a = math.radians(15); cx, cy = 260, 120
    o += poly([(cx - 90 * math.cos(a) + 24 * math.sin(a), cy - 90 * math.sin(a) - 24 * math.cos(a)), (cx + 90 * math.cos(a) + 24 * math.sin(a), cy + 90 * math.sin(a) - 24 * math.cos(a)), (cx + 90 * math.cos(a) - 24 * math.sin(a), cy + 90 * math.sin(a) + 24 * math.cos(a)), (cx - 90 * math.cos(a) - 24 * math.sin(a), cy - 90 * math.sin(a) + 24 * math.cos(a))], "x-tlv")
    o += callout(cx + 40, cy, 300, 50, "シェービングカッタ（細かい溝の刃）", "start", "sm")
    o += callout(120, 190, 60, 260, "歯車（焼入れ前）", "start", "sm")
    o += txt(300, 250, "軸を 10〜15° 交差させて滑らせ、", "sm") + txt(300, 268, "歯面を数十μm 削る（目安）", "acc")
    return T(520, 290, "シェービング", o, "シェービングは、歯の面に細かい溝（刃）を持つ歯車形のカッタと、軸を交差させてかみ合わせ、焼入れ前の歯面を数十μm 削って精度を上げる仕上げ。速く安く仕上げられ、クラウニングもつけられる。焼入れの変形は残るので、高精度には研削を使う。")

@add("tooth-contact")
def f_contact():
    o = view(20, 22, "歯面を正面から見た図（塗料の当たり）")
    for x0, ok in ((60, True), (290, False)):
        o += rect(x0, 60, 170, 180, "x-st", 3)
        if ok: o += ell(x0 + 85, 150, 56, 46, "x-okf")
        else: o += poly([(x0 + 130, 70), (x0 + 166, 70), (x0 + 166, 140), (x0 + 140, 120)], "x-ngf")
    o += txt(145, 270, "良い：中央に広く当たる", "acc", "middle") + txt(375, 270, "悪い：端に片寄る", "ngt", "middle")
    return T(520, 290, "歯当たり", o, "歯当たりは、かみ合う歯面の実際に当たっている範囲。歯面に薄く塗料を塗って回し、色の移り方で見る。歯の幅と高さの中央に広く当たるのが良く、端に片寄ると、その部分に力が集中して欠けやピッチングが起きる。")

@add("worm-profile")
def f_worm():
    o = view(20, 22, "ウォームの歯の断面（軸を含む面、模式図）")
    for i, (lab, bow) in enumerate((("ZA：軸断面で直線", 0), ("ZN：歯直角の断面で直線", 3), ("ZI：インボリュート", 6), ("ZK：円弧で凸", 10))):
        x0 = 30 + i * 120
        o += path(f"M{x0} 220 L{x0 + 24} 220 Q {x0 + 34 - bow} 160 {x0 + 44} 100 L{x0 + 64} 100 Q {x0 + 74 + bow} 160 {x0 + 84} 220 L{x0 + 104} 220 L{x0 + 104} 240 L{x0} 240 Z", "x-ste")
        o += txt(x0 + 52, 266, lab.split("：")[0], "b", "middle") + txt(x0 + 52, 284, lab.split("：")[1], "sm", "middle")
    o += txt(40, 60, "どの刃物・砥石で、どの面で削るかで形が決まる。相手のウォームホイールも同じ形で削る", "sm")
    return T(520, 300, "ウォームの歯形", o, "ウォームの歯形は、ウォームの歯の形の種類。旋削の刃をどの面に置くか、どんな砥石で研削するかで決まり、ZA（軸を含む断面で直線）・ZN・ZI（インボリュート）・ZK などの記号で表す。かみ合うウォームホイールは、同じ歯形のホブで削る。")

# ================================================================ EDM and laser
@add("resistivity")
def f_resist():
    o = view(20, 22, "ワイヤ放電加工機の水の回り方")
    o += rect(40, 70, 180, 120, "x-pt", 4) + rect(60, 120, 140, 60, "x-okf")
    o += line(130, 50, 130, 180, "x-dk") + txt(130, 210, "加工槽", "sm", "middle")
    o += rect(290, 70, 80, 120, "x-pt", 4) + txt(330, 130, "イオン", "sm", "middle") + txt(330, 148, "交換樹脂", "sm", "middle")
    o += arrow(220, 160, 290, 160) + arrow(290, 100, 220, 100)
    o += circ(440, 110, 34, "x-pt") + line(440, 110, 458, 92, "x-mfe") + txt(440, 164, "比抵抗計", "sm", "middle")
    o += line(370, 110, 406, 110, "x-dim")
    o += txt(40, 250, "比抵抗が下がる（水が汚れる）と放電が不安定・電食が出る", "sm")
    o += txt(40, 270, "樹脂に通して、数万 Ω·cm 程度に保つ（機械と材料による、目安）", "acc")
    return T(520, 290, "比抵抗", o, "比抵抗は、ワイヤ放電加工で使う水の、電気の流れにくさ（Ω·cm）。加工で溶けた金属のイオンが増えると下がり、放電が不安定になったり、工作物が錆びる・電食したりする。イオン交換樹脂に通して、機械と材料に合った値に保つ。")

@add("slug")
def f_slug():
    o = view(20, 22, "板を上から見た図")
    o += rect(40, 50, 440, 220, "x-top", 3)
    o += pline([(260, 100), (380, 100), (380, 220), (140, 220), (140, 100), (240, 100)], "x-ar")
    o += rect(140, 100, 240, 120, "x-fr")
    o += line(240, 100, 260, 100, "x-ng")
    o += circ(250, 100, 8, "x-ngf")
    o += callout(250, 100, 300, 40, "最後に残す小さなつなぎ", "start", "ngt")
    o += txt(260, 166, "中子", "b on", "middle")
    o += txt(40, 292, "中子が落ちるとワイヤが切れたりノズルが傷んだりする → つなぎを残して後で外す", "sm")
    return T(520, 300, "中子", o, "中子は、ワイヤ放電加工で切り抜いた内側の部分。切り終わる瞬間に落ちたり傾いたりすると、ワイヤが切れたり、ノズルや工作物を傷めたりする。小さなつなぎを残して止め、あとで外す。無人運転では中子の処理が課題になる。")

@add("recast-layer")
def f_recast():
    o = view(20, 22, "加工面の断面（拡大、層の厚さは誇張）")
    o += rect(40, 140, 440, 130, "x-cut")
    pts = [(40 + i * 11, 120 + (i * 7919 % 9)) for i in range(41)]
    o += poly(pts + [(480, 140), (40, 140)], "x-ngf")
    o += rect(40, 140, 440, 24, "x-gh")
    for x in (140, 300): o += line(x, 124, x + 4, 150, "x-ng")
    o += callout(90, 126, 60, 60, "溶けて固まり直した層（白層）", "start", "ngt")
    o += callout(300, 150, 360, 60, "細いき裂", "start", "ngt")
    o += callout(200, 160, 200, 290, "熱の影響を受けた層", "start", "sm")
    o += txt(500, 290, "数μm〜数十μm（目安）", "sm", "end")
    return T(520, 300, "変質層", o, "変質層は、放電やレーザの熱で溶けて固まり直した、加工面の薄い層（白層）と、その下の熱の影響を受けた層。硬くもろく、細いき裂を含むことがあり、疲れの強さを下げる。仕上げの放電（セカンドカット）や研磨で薄くする。")

@add("second-cut")
def f_second():
    o = view(20, 22, "上から見た図（切った溝の壁、拡大）")
    o += rect(40, 60, 440, 80, "x-top")
    o += rect(40, 140, 440, 30, "x-okf")
    o += rect(40, 170, 440, 100, "x-fr")
    for x, y, cls, lab in ((110, 196, "x-gh", "1回目（荒）"), (250, 180, "x-gh", "2回目"), (390, 172, "x-ste", "3回目（仕上げ）")):
        o += circ(x, y, 14, cls) + txt(x, y + 40, lab, "sm on", "middle")
    o += txt(40, 292, "同じ輪郭を、エネルギーを下げて少しずつずらしてなぞる → 寸法・面・変質層が良くなる", "sm")
    return T(520, 300, "セカンドカット", o, "セカンドカットは、ワイヤ放電加工で最初に切ったあと、同じ輪郭をエネルギーを下げ、ワイヤを少しずつずらしてなぞる仕上げ。1回目でできた面の凹凸・変質層・たわみによる形の狂いを取り、寸法を数μm、面を細かく仕上げる。回数は精度と時間の兼ね合いで決める。")

@add("focus-position")
def f_focus():
    o = view(20, 22, "断面（レーザ光と板）")
    for x0, f, lab in ((80, 130, "上面"), (250, 150, "板の中"), (420, 172, "下面寄り")):
        o += poly([(x0 - 30, 50), (x0 + 30, 50), (x0, f)], "x-okf") + poly([(x0, f), (x0 + 24, f + 60), (x0 - 24, f + 60)], "x-okf")
        o += circ(x0, f, 4, "x-ldm")
        o += txt(x0, 260, lab, "b", "middle")
    o += rect(30, 130, 460, 40, "x-cut")
    o += txt(40, 290, "材料・板厚・ガスで変える（例：軟鋼＋酸素は上面付近、ステンレス＋窒素は下寄り）", "sm")
    return T(520, 300, "焦点位置", o, "焦点位置は、レーザ光をいちばん小さく絞った点の、材料に対する高さ。切れ幅・切断面の傾き・ドロスの付き方が変わる。材料・板厚・アシストガスで最適な位置が違うので、加工条件の表に従い、試し切りで合わせる。")

@add("assist-gas")
def f_gas():
    o = view(20, 22, "断面（ノズルと切断の溝）")
    o += poly([(180, 40), (340, 40), (280, 130), (240, 130)], "x-pt")
    o += poly([(256, 40), (264, 40), (262, 200), (258, 200)], "x-okf")
    o += rect(40, 150, 210, 60, "x-cut") + rect(270, 150, 210, 60, "x-cut")
    for k in range(3): o += line(250 + k * 6, 130, 252 + k * 6, 240, "x-cool")
    o += circ(256, 228, 5, "x-ngf") + circ(264, 246, 4, "x-ngf")
    o += callout(300, 100, 380, 70, "アシストガス", "start", "acc")
    o += callout(264, 240, 300, 270, "溶けた金属を下へ吹き飛ばす", "start", "sm")
    o += txt(30, 50, "酸素：軟鋼を速く切る", "sm") + txt(30, 70, "窒素：酸化しない面", "sm") + txt(30, 90, "空気：安い（薄板）", "sm")
    return T(520, 290, "アシストガス", o, "アシストガスは、レーザ切断でノズルから吹き付け、溶けた金属を切断の溝から吹き飛ばすガス。酸素は燃焼の熱で軟鋼を速く切れるが、切り口が酸化する。窒素は酸化しないきれいな面になるが、高い圧力と多くのガスが要る。")

@add("dross")
def f_dross():
    o = view(20, 22, "切断面の断面（裏側）")
    o += rect(40, 80, 200, 100, "x-cut") + rect(280, 80, 200, 100, "x-cut")
    for x in (230, 214, 290, 306):
        o += ell(x, 186, 9, 7, "x-ngf")
    o += callout(214, 190, 120, 260, "ドロス（裏に付いたかす）", "start", "ngt")
    o += txt(300, 230, "ガスの圧力・焦点・速さが", "sm") + txt(300, 248, "合っていないと付く", "sm")
    o += arrow(260, 40, 260, 76) + txt(270, 50, "レーザ", "acc")
    return T(520, 280, "ドロス", o, "ドロスは、レーザ切断で、切断面の裏側に付く、溶けて固まった金属のかす。アシストガスの圧力不足、焦点位置のずれ、速すぎ・遅すぎで出る。付くと後でバリ取りが要るので、条件を直して出ないようにする。")

@add("fiber-laser")
def f_fiber():
    o = view(20, 22, "しくみ（模式図）")
    o += rect(40, 110, 80, 60, "x-dk", 4)
    o += callout(80, 110, 60, 70, "励起用の半導体レーザ", "start", "sm")
    for k in range(4): o += ell(200, 140, 40 - k * 6, 26 - k * 4, "x-ar")
    o += txt(200, 200, "光ファイバ（増幅）", "sm", "middle")
    o += line(120, 140, 160, 140, "x-ar") + line(240, 140, 360, 140, "x-ar")
    o += poly([(360, 110), (420, 110), (400, 200), (380, 200)], "x-pt")
    o += poly([(388, 200), (392, 200), (391, 240), (389, 240)], "x-okf")
    o += rect(300, 240, 180, 24, "x-cut")
    o += txt(390, 96, "加工ヘッド", "sm", "middle")
    o += txt(40, 290, "光の通り道がファイバだけ → 調整が少なく、効率が高い（電気→光 30〜50%、目安）", "sm")
    return T(520, 300, "ファイバレーザ", o, "ファイバレーザは、光ファイバの中で光を増幅してつくるレーザ。ミラーの調整が要らず、電気から光への効率が高く、細いファイバでヘッドまで送れる。薄板から中厚板の切断で、今は CO₂ レーザに代わって主流になっている。")
