# -*- coding: utf-8 -*-
"""Handbook page, part Q (2026-12-04): the machine selection navigator.
From the work (material, shape, operations, size, tolerance and roughness, monthly quantity and product mix) the
navigator builds a process route with the machine types, the spec ranges to ask for, the number of machines from the
takt time, ways to automate, what to check in the spec meeting, and parts of this atlas made the same way.
It names no maker or model: it gives the class of machine and the spec ranges; the last step is always the maker's
spec sheet. The data (materials, machine types, check items, the parts index) is written here once and goes into the
page as JSON; the logic is the common .selnav component in atlas.js. The text sections below show the same rules,
so readers and AI search can read them without running the navigator."""
import json, os, re
from handbook_lib import T, NOTE, EQ, G
import math
from handbook_h import poly, line, txt, arrow, fig, circ, pline, head, dim

PUB_Q = ("2026-12-04", "2026年12月4日")
PAGES = {}
MT = "/machine-tools/"
def A(slug, text): return f'<a href="{G}{slug}/">{text}</a>'
def M(slug, text): return f'<a href="{MT}{slug}/">{text}</a>'
def QA(q, a): return f'<details class="qa"><summary>{q}</summary><div class="qb"><p>{a}</p></div></details>'
def LEAD(t): return f'<p class="lead-a"><b>答え：</b>{t}</p>'
def box(x, y, w, h, cls): return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], cls)

# ================================================================ data for the navigator (one place)
# material: name, cutting speed for the spindle-speed estimate (m/min, carbide turning, rough guide), density g/cm3,
# guide pages, a pattern that finds the same material family in the parts' material text
MATS = {
 "steel": dict(name="炭素鋼・合金鋼（S45C・SCM など、生材〜調質）", vc=200, rho=7.85, pages=[("material-s45c", "S45C"), ("material-scm435", "SCM435")], kw="S45C|SCM|SCr|SNCM|炭素鋼|合金鋼|クロムモリブデン|鍛鋼|鋼"),
 "hard": dict(name="焼入れする鋼（仕上がり HRC 45 以上）", vc=150, rho=7.85, pages=[("material-scm415", "SCM415（浸炭）"), ("material-suj2", "SUJ2"), ("hardness-conversion", "硬さの換算表")], kw="浸炭|焼入れ|SUJ|SCM4|SCr4|SKD|高周波"),
 "sus": dict(name="ステンレス鋼（SUS304・SUS316 など）", vc=150, rho=7.9, pages=[("material-sus304", "SUS304"), ("material-sus316", "SUS316")], kw="ステンレス|SUS"),
 "ci": dict(name="鋳鉄（FC・FCD）", vc=200, rho=7.2, pages=[("material-cast-iron", "鋳鉄")], kw="鋳鉄|FC|FCD|ダクタイル"),
 "al": dict(name="アルミニウム合金", vc=500, rho=2.7, pages=[("material-a6061", "A6061"), ("material-a7075", "A7075"), ("material-adc12", "ADC12")], kw="アルミ|A[0-9]{4}|ADC"),
 "cu": dict(name="快削黄銅（C3604 など、鉛入り）", vc=250, rho=8.5, pages=[("material-c3604", "C3604")], kw="黄銅|銅|青銅"),
 "brass": dict(name="黄銅・銅（C2700・C2801・C1100 など、管・板）", vc=200, rho=8.5, pages=[("material-c3604", "黄銅の削り方（C3604）")], kw="黄銅|銅|青銅"),
 "ti": dict(name="チタン合金・耐熱合金（Ti-6Al-4V・インコネル）", vc=60, rho=4.5, pages=[("material-ti64", "Ti-6Al-4V"), ("material-inconel718", "インコネル718")], kw="チタン|Ti|インコネル|ニッケル|耐熱"),
 "resin": dict(name="樹脂（POM・PEEK など）", vc=250, rho=1.4, pages=[("material-plastics", "樹脂の削り方")], kw="樹脂|PEEK|POM|CFRP"),
}
SHAPES = {
 "shaft": dict(name="軸・ピン（長さが径の3倍以上）", ops=["turn", "og"]),
 "disk": dict(name="円板・フランジ・リング・スリーブ", ops=["turn", "hole"]),
 "small": dict(name="小径の旋削部品（φ32 以下の棒から）", ops=["turn", "hole"]),
 "pipe": dict(name="パイプ・薄肉の筒（管材から）", ops=["turn"]),
 "block": dict(name="角物（ブロック・ケース・プレート）", ops=["mill", "hole"]),
 "complex": dict(name="曲面・斜めの面（羽根車・金型・人工関節）", ops=["surf3d", "multi"]),
 "gear": dict(name="歯車・スプライン", ops=["turn", "gearcut"]),
 "sheet": dict(name="板金（板から外形を切る）", ops=["cut"]),
}
OPS = [("turn", "外径・内径を削る（旋削）"), ("mill", "平面・溝・ポケット"), ("hole", "穴あけ・タップ"), ("multi", "いくつもの面・斜めの穴"),
       ("surf3d", "自由曲面"), ("gearcut", "歯を削る"), ("og", "外径を研ぐ"), ("ig", "内径を研ぐ"), ("sg", "平面を研ぐ"),
       ("edm", "焼入れ後の細かい形・小さな角R"), ("cut", "板の外形を切る"), ("xhole", "横穴・クロス穴（軸に直角）"), ("plate", "めっき・表面処理（外注）")]
MACH = {
 "lathe": ("NC旋盤", MT + "cnc-lathe/", ["cnc-lathe", "heavy-duty-lathe"]),
 "vtl": ("立形旋盤", MT + "vertical-turning-lathe/", ["vertical-turning-lathe"]),
 "swiss": ("主軸移動形自動旋盤", MT + "swiss-type-lathe/", ["swiss-type-lathe"]),
 "turnmill": ("複合加工機", MT + "turn-mill/", []),
 "latheMY": ("NC旋盤（回転工具・Y軸・第2主軸付き）", MT + "cnc-lathe/", []),
 "vmc": ("立形マシニングセンタ", MT + "vertical-machining-center/", ["vertical-machining-center", "compact-machining-center"]),
 "hmc": ("横形マシニングセンタ", MT + "horizontal-machining-center/", ["horizontal-machining-center"]),
 "5ax": ("5軸マシニングセンタ", MT + "5-axis-machining-center/", ["5-axis-machining-center"]),
 "dcmc": ("門形マシニングセンタ", MT + "double-column-machining-center/", ["double-column-machining-center", "horizontal-boring-mill"]),
 "transfer": ("トランスファーマシン", MT + "transfer-machine/", ["transfer-machine"]),
 "cyl": ("円筒研削盤", MT + "cylindrical-grinder/", ["cylindrical-grinder", "crankshaft-grinder", "camshaft-grinder"]),
 "cl": ("センタレス研削盤", MT + "centerless-grinder/", ["centerless-grinder"]),
 "int": ("内面研削盤", MT + "internal-grinder/", ["internal-grinder"]),
 "surf": ("平面研削盤", MT + "surface-grinder/", ["surface-grinder", "double-disc-grinder"]),
 "hob": ("ホブ盤", MT + "gear-hobbing-machine/", ["gear-hobbing-machine"]),
 "skiv": ("スカイビング盤", MT + "gear-skiving-machine/", ["gear-skiving-machine", "gear-shaping-machine"]),
 "gg": ("歯車研削盤", MT + "gear-grinding-machine/", ["gear-grinding-machine"]),
 "edm": ("放電加工機", MT + "edm/", ["electrical-discharge-machine"]),
 "laser": ("レーザ加工機", MT + "laser-machine/", ["laser-processing-machine"]),
}
# what to check in the spec meeting, per machine type (text, link)
CHECK = {
 "lathe": [("振り・カバー振りと、爪の出っ張り（大きなワークは爪が当たる）", G + "meeting-lathe/"), ("チャックの大きさと把握力、心押台・振れ止め", G + "workholding/"),
           ("タレットの工具の本数と回転工具の有無", G + "spec-lathe-grinder/")],
 "latheMY": [("回転工具の回転数・トルクと、Y軸のストローク（大きな横穴を円で削るなら、穴の半径より大きく）", MT + "turn-mill/"),
             ("第2主軸で部品を受けて背面を削れるか、突切った部品の受け取り", G + "spec-lathe-grinder/"), ("管材・棒材の最大径と主軸の貫通穴、バーフィーダの長さ", MT + "automation/bar-feeder/"),
             ("薄肉をつかむ方法（コレット・生爪）と、つかむ力の調整", G + "workholding/")],
 "vtl": [("テーブルの積載と、偏った重さで回したときの回転数の上限", G + "meeting-lathe/"), ("ラムの突出しと、加工高さ", G + "spec-lathe-grinder/")],
 "swiss": [("棒材の最大径、ガイドブッシュの有無", MT + "swiss-type-lathe/"), ("背面加工の工具と、バーフィーダの長さ", MT + "automation/bar-feeder/")],
 "turnmill": [("工具主軸（B軸）の回転数・トルクと、Y軸のストローク", MT + "turn-mill/"), ("第2主軸の有無（両端を1回で削るか）", G + "spec-lathe-grinder/")],
 "vmc": [("ストロークと干渉（工具・ホルダ・治具が届くか）", G + "interference-diagram/"), ("主軸のテーパ（BT・HSK）とトルク", G + "spindle-torque-chart/"), ("ATCの工具の本数", G + "spec-machining-center/")],
 "hmc": [("パレットの大きさ・積載・最大のワーク振り", G + "spec-machining-center/"), ("パレットの枚数と、夜間の無人運転の段取り", G + "unattended-maintenance/")],
 "5ax": [("傾けたときのストロークと干渉、テーブルの積載", G + "3-axis-vs-5-axis/"), ("回転軸の割出し精度と、熱の影響", G + "unattended-accuracy/")],
 "dcmc": [("門の幅（柱の間）と、ワークの高さ", MT + "double-column-machining-center/"), ("アタッチメント（角度ヘッド）の有無", G + "spec-machining-center/")],
 "transfer": [("部品が何年変わらないか（専用機は品種の変更に弱い）", MT + "transfer-machine/"), ("1つの工程が止まったときのライン全体への影響", G + "line-planning/")],
 "cyl": [("センタ間距離・振り、テーパを削るときの旋回", G + "meeting-cylindrical-grinder/"), ("定寸装置と砥石のドレッシング", G + "grinding-conditions/")],
 "cl": [("研ぐ径の範囲と、通し送りか送り込みか", MT + "centerless-grinder/")],
 "int": [("研ぐ穴の径と深さ（深い穴はクイルが細くなる）", G + "meeting-internal-grinder/"), ("チャックと端面の同時研削", G + "meeting-internal-grinder/")],
 "surf": [("テーブルの大きさ・磁気チャック（非磁性材は治具）", MT + "surface-grinder/")],
 "hob": [("最大のモジュールと歯車の外径、ねじれ角", G + "meeting-gear-machines/")],
 "skiv": [("内歯の径と、段との距離（工具の逃げ）", G + "meeting-gear-machines/")],
 "gg": [("歯車の精度等級と、歯面の修整（クラウニングなど）", G + "meeting-gear-machines/")],
 "edm": [("ワイヤか形彫りか、板厚・ストロークとテーパの角度", MT + "edm/")],
 "laser": [("板の大きさ（4×8・5×10）と、切る材料・板厚に対する発振器の出力", MT + "laser-machine/")],
}
COMMON = [("精度の保証の条件と、検収の測り方", G + "accuracy-testing/"), ("据付け：基礎・電源・エア・温度", G + "installation/"),
          ("切りくずとクーラントの処理", G + "coolant-mql/"), ("仕様書の項目を順に確かめる", G + "sales-qa/")]

def parts_index():
    """[name, path, material, [machine keys]] for every part page (read from the generated part pages: data/atlas.json is
    written later in the pipeline, by geo.py)"""
    import glob, html
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    rev = {eq: k for k, (_, _, eqs) in MACH.items() for eq in eqs}
    out = []
    for p in sorted(glob.glob(os.path.join(root, "parts", "*", "index.html"))):
        s = open(p, encoding="utf-8").read()
        name = re.search(r'<p class="d1"[^>]*>(.*?)</p>', s, re.S)
        if not name or 'http-equiv="refresh"' in s: continue
        mat = re.search(r'<p class="mat">([^<]*)</p>', s)
        eqs = set()
        for m in re.finditer(r"<dt>設備</dt><dd>(.*?)</dd>", s, re.S): eqs |= set(re.findall(r'href="/equipment/([^"/]+)/"', m.group(1)))
        ks = sorted({rev[e] for e in eqs if e in rev})
        if ks: out.append([html.unescape(re.sub(r"<[^>]+>", "", name.group(1))).strip(), "/parts/" + os.path.basename(os.path.dirname(p)) + "/",
                           html.unescape(mat.group(1)) if mat else "", ks])
    return out

def data_json():
    d = dict(mats={k: dict(name=v["name"], vc=v["vc"], rho=v["rho"], pages=[[G + s + "/", t] for s, t in v["pages"]], kw=v["kw"]) for k, v in MATS.items()},
             shapes=SHAPES, ops=OPS, mach={k: [n, u] for k, (n, u, _) in MACH.items()},
             check={k: [[t, u] for t, u in v] for k, v in CHECK.items()}, common=[[t, u] for t, u in COMMON], parts=parts_index())
    return json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

def NAV():
    return ('<div class="lab selnav" role="group" aria-label="工作機械の選定ナビ"><script type="application/json" class="selnav-data">'
            + data_json() + '</script><noscript><p>選定ナビは JavaScript で動きます。下の表で同じ考え方をたどれます。</p></noscript></div>')

# ================================================================ figure
def fig_flow():
    o = ""
    steps = [("1 形", "丸物か角物か", "旋盤系か、マシニングセンタ系か"), ("2 大きさ", "外径・幅・長さ・重さ", "機械のクラスと仕様の範囲"),
             ("3 精度", "公差・粗さ・硬さ", "切削で終わるか、研削が要るか"), ("4 数量", "月産と品種の数", "台数・専用化・自動化")]
    for i, (h, a, b) in enumerate(steps):
        x = 14 + i * 156
        o += box(x, 40, 140, 150, "body2" if i else "wk")
        o += txt(x + 70, 72, h, "b", "middle") + txt(x + 70, 104, a, "", "middle") + line(x + 18, 120, x + 122, 120, "grid") + txt(x + 70, 146, b.split("、")[0] if "、" in b else b, "sm", "middle")
        if "、" in b: o += txt(x + 70, 164, b.split("、")[1], "sm", "middle")
        if i < 3: o += arrow(x + 142, 115, x + 154, 115)
    o += txt(320, 226, "→ 機種の候補・必要な仕様の範囲・台数 → 最後はメーカーの仕様書と試し加工で確かめる", "acc", "middle")
    return fig(640, 244, "工作機械を選ぶ4つの順番", o,
               "機種は、ワークの形・大きさ・精度・数量の順にしぼると、ほぼ決まる。どのメーカーのどの型式かは、その後に仕様書と試し加工で比べる。")


def fig_pipe():
    """top view, looking down the cross hole: tube stock in the collet, the hole milled by circular interpolation"""
    cy, x0, x1 = 138, 196, 326                      # part 40.7mm long, 3.2 px/mm; OD 39.9 -> 128 px
    o = txt(14, 24, "上から見た図（横穴の向きから）", "b")
    o += poly([(14, 52), (108, 52), (108, 224), (14, 224)], "body2") + txt(61, 244, "主軸", "sm", "middle")
    o += poly([(60, cy - 64), (x1, cy - 64), (x1, cy + 64), (60, cy + 64)], "wk")
    o += poly([(108, cy - 76), (150, cy - 70), (150, cy - 64), (108, cy - 64)], "jaw") + poly([(108, cy + 64), (150, cy + 64), (150, cy + 70), (108, cy + 76)], "jaw")
    o += line(40, cy, 470, cy, "cl")
    hx, R, r = 262, 37.6, 14
    o += circ(hx, cy, R, "body") + circ(hx, cy, R - r, "ghost")
    o += circ(hx + R - r, cy, r, "jaw")
    arc = [(hx + 52 * math.cos(math.radians(a)), cy + 52 * math.sin(math.radians(a))) for a in range(-150, 31, 6)]
    o += pline(arc, "arw") + head(arc[-1][0], arc[-1][1], math.radians(30 + 90), "arwh", 9, 4)
    o += poly([(352, cy - 80), (420, cy - 80), (420, cy + 80), (352, cy + 80)], "ghost") + txt(386, cy + 100, "第2主軸", "sm", "middle")
    o += arrow(348, cy - 92, x1 + 8, cy - 92)
    o += line(x0, cy - 72, x0, cy + 72, "pw6") + txt(x0, cy - 78, "突切り", "ngt", "middle")
    o += dim(x0, cy + 84, x1, cy + 84, "L 40.7", (0, 16))
    o += txt(500, 70, "① 管材を送り、コレットで全周を軽くつかむ", "sm") + txt(500, 92, "（3つ爪で強くつかむと楕円になる）", "sm")
    o += txt(500, 126, "② 端面・面取り。内径を削るならここで", "sm")
    o += txt(500, 160, "③ 横穴：回転工具のエンドミルを", "acc") + txt(500, 182, "　Y・Z の円弧補間で回し、両側の肉を抜く", "acc")
    o += txt(500, 216, "④ 第2主軸がつかんでから突切り（朱の線）", "sm") + txt(500, 238, "　背面の面取り、ばりを取る", "sm")
    return fig(820, 280, "黄銅パイプの横穴を、Y軸付きのNC旋盤で削る順番", o,
               "外径φ39.9・肉厚0.7mm の黄銅の管に、φ23.5 の横穴を貫通させる例。寸法は質問の例で、図は模式図（縮尺はおおよそ）。")

# ================================================================ page
PAGES["machine-selection"] = dict(
 pub=PUB_Q, h1="工作機械の選び方：加工の条件から機種と仕様を決める選定ナビ", eyebrow="MACHINE SELECTION NAVIGATOR",
 lead="材料・形・加工・大きさ・精度・数量を入れると、工程の流れと、各工程に向く機種の種類、打ち合わせで求める仕様の範囲、必要な台数、自動化の方法、確かめることを出す。メーカーや型式は出さない。機種の種類と仕様の範囲までをしぼり、その先はメーカーの仕様書と試し加工で比べる。",
 title="工作機械の選び方｜加工の条件から機種・仕様・台数を出す選定ナビ｜工作機械図鑑",
 desc="工作機械は形・大きさ・精度・数量の4つでほぼ決まる。材料・形・加工・寸法・公差・月産を入れると、工程の流れ、向く機種、仕様の範囲、必要な台数、自動化、打ち合わせで確かめることを出す無料の選定ナビ。",
 body=f'''
{LEAD("工作機械は、<b>①ワークの形（丸物なら旋盤系、角物ならマシニングセンタ系）</b>、<b>②大きさ（機械のクラスと仕様の範囲）</b>、<b>③精度（IT6・Ra 0.4 より厳しい、または焼入れ後なら研削）</b>、<b>④数量（1個あたりに使える時間から台数と自動化）</b>の順にしぼると、ほぼ決まる。下の選定ナビに条件を入れると、工程の流れと機種の候補、仕様の範囲、台数の目安を出す。")}
<h2 id="sn-nav">選定ナビ：条件を入れる</h2>
<p>分かるところだけ入れればよい。形を選ぶと、よくある加工が先に選ばれる。図面の材料・寸法・公差・めっき・数量の書き込みは、いちばん上の欄にそのまま貼り付けて「読み取る」を押せば、フォームに入る（読み取った内容は下に出るので、違っていればフォームで直す）。結果は条件を変えるたびに変わる。</p>
{NAV()}
{NOTE("結果の扱い", "機種と仕様の範囲は、一般的な考え方による目安。同じ部品でも、工場の既存の設備、治具、工程の分け方、メーカーの機種の構成で答えは変わる。最後はメーカーの仕様書、干渉の確認、試し加工（テストカット）で確かめる。")}
<h2 id="sn-order">選ぶ順番：形・大きさ・精度・数量</h2>
{fig_flow()}
<p>機種の名前やメーカーから入ると、「大は小を兼ねる」と大きすぎる機械を選んだり、研削が要るのに旋盤だけで考えたりしやすい。ワークの条件から順に決めると、機種の種類と仕様の範囲は自然にしぼれる。メーカーを比べるのは、その後でよい。</p>
<h2 id="sn-shape">形と加工で決まる機種</h2>
{T(["ワークの形", "主に使う機種", "こんなときは別の機種"], [
 ["軸・ピン", M("cnc-lathe", "NC旋盤") + "（長いものは心押台・振れ止め）", "穴・溝・平面もあり多品種なら" + M("turn-mill", "複合加工機") + "、φ32以下の細長い量産品は" + M("swiss-type-lathe", "主軸移動形自動旋盤")],
 ["円板・フランジ・リング", M("cnc-lathe", "NC旋盤"), "外径 φ500 以上で短く重いものは" + M("vertical-turning-lathe", "立形旋盤")],
 ["小径の旋削部品", M("swiss-type-lathe", "主軸移動形自動旋盤"), "短く太いものは NC旋盤＋バーフィーダ"],
 ["パイプ・薄肉の筒", M("cnc-lathe", "NC旋盤") + "（管材をバーフィーダで送り、コレットで軽くつかむ）", "横穴があれば回転工具・Y軸・第2主軸付きのNC旋盤。数万個で形が変わらないなら、管の切断＋プレスの穴抜きのラインも比べる"],
 ["角物（1〜2面）", M("vertical-machining-center", "立形マシニングセンタ"), "量産の多面加工は" + M("horizontal-machining-center", "横形マシニングセンタ") + "、長さ 1.3m を超える大物は" + M("double-column-machining-center", "門形マシニングセンタ")],
 ["曲面・斜めの面と穴", M("5-axis-machining-center", "5軸マシニングセンタ"), "量産で面の向きが決まっているなら横形MC＋治具"],
 ["歯車", "NC旋盤（素材）→ " + M("gear-hobbing-machine", "ホブ盤"), "内歯車・段のすぐ近くの歯は" + M("gear-skiving-machine", "スカイビング盤") + "、焼入れ後の精度は" + M("gear-grinding-machine", "歯車研削盤")],
 ["板金", M("laser-machine", "レーザ加工機"), "曲げは" + A("bending", "プレスブレーキ") + "、量産の打抜きは" + A("press-machines", "プレス")]])}
<p>図面の形・公差・熱処理から、機械と工程の順番を読む考え方は<a href="/machine-tools/guide/drawing-to-process/">図面から加工工程を読む</a>で、1つの部品を通しで説明している。</p>
<h2 id="sn-size">大きさで決まる仕様の目安</h2>
<p>機械の大きさは、ワークの寸法に「工具・治具・つかむ部分」の余裕を足して決める。次の表は打ち合わせの最初に使う目安で、実際は干渉図と仕様書で確かめる。</p>
{T(["機種", "見る仕様", "ワークからの目安"], [
 ["NC旋盤", "最大加工径・加工長さ・チャック", "加工径はワークの外径の1.1倍以上。チャックは外径をつかむなら φ100 まで 6インチ、φ160 まで 8インチ、φ210 まで 10インチ、φ300 まで 12インチ（目安）。長さが径の4倍を超えたら心押台、10倍を超えたら振れ止め"],
 ["立形旋盤", "テーブル径・加工高さ・積載", "テーブル径はワークの外径以上。積載は治具を含めて重さの1.5倍"],
 ["立形マシニングセンタ", "X・Y・Z のストローク、積載", "X は長さ＋100mm、Y は幅＋100mm、主軸端からテーブルまではワークの高さ＋350mm（工具・ホルダ・治具の分）"],
 ["横形マシニングセンタ", "パレットの大きさ・最大ワーク振り", "パレットは 400・500・630・800・1000mm の段。振りはワークの対角の長さ（パレットが回るため）以上"],
 ["5軸マシニングセンタ", "テーブル径・最大ワーク振り・積載", "振りはワークの対角以上。テーブルが傾く形は積載が数百kgまでのものが多い"],
 ["円筒研削盤", "振り・センタ間距離", "振りは外径の1.1倍以上、センタ間距離は長さ＋50mm 以上"],
 ["レーザ加工機", "板の大きさ・出力", "4×8（1250×2500mm）か 5×10（1525×3050mm）。軟鋼の板厚が 6mm まで 2〜3kW、12mm まで 4〜6kW、20mm まで 6〜12kW（目安）"]])}
<h2 id="sn-precision">精度で決まる仕上げ：切削か研削か</h2>
{T(["求める精度", "仕上げの目安", "詳しく"], [
 ["公差 ±0.02mm 以上、Ra 1.6 以上", "切削（旋削・フライス）で仕上がる", A("cutting-conditions", "切削条件")],
 ["公差 ±0.01mm（IT7 前後）、Ra 0.8", "切削の仕上げで届くことが多い。温度と工具の摩耗を管理する", A("rigidity-thermal", "熱変位")],
 ["公差 ±0.005mm 以下（IT6 より厳しい）、Ra 0.4 以下", "研削（円筒・内面・平面）。長い穴はホーニング", A("grinding-conditions", "研削条件")],
 ["焼入れ後（HRC 45 以上）", "研削。公差と粗さが緩ければ CBN による焼入れ後の旋削、細かい形は放電加工", A("hardness-conversion", "硬さと削り方")]])}
<p>公差の記号の読み方は{A("fits-tolerances", "はめあいと寸法公差")}、粗さは{A("surface-roughness", "表面粗さ")}を参照。</p>
<h2 id="sn-qty">数量で決まる台数と自動化</h2>
{EQ([("1か月に使える時間 ＝ 1日の稼働時間 × 稼働日 × 60 × 可動率（目安 0.85）", "分"), ("1個あたりに使える時間 ＝ 1か月に使える時間 ÷ 月産", "タクトタイム"), ("1工程に要る台数 ＝ その工程の1個の時間 ÷ 1個あたりに使える時間（切り上げ）", "")])}
{T(["数量と品種", "向く考え方"], [
 ["多品種・少量（月に数個〜数十個）", "段取りの短い汎用機。5軸・複合加工機で工程を集める。多数個取りと夜の無人運転で稼ぐ（" + A("five-axis-utilization", "5軸で稼ぐ使い方") + "）"],
 ["中品種・中量（月に数百〜数千個）", "汎用機＋ロボット・ガントリーローダ・パレットチェンジャで無人化（" + A("automation-planning", "自動化の進め方") + "）"],
 ["少品種・大量（月に数万個）", "工程を分けてラインにする。1個1分を切るなら専用機・" + M("transfer-machine", "トランスファーマシン") + "（" + A("line-planning", "ラインの計画") + "）"]])}
<p>同じ条件から、1個の時間・単価・ロットの金額まで出すなら<a href="/machine-tools/guide/quote-estimator/">加工の見積りナビ</a>に、問い合わせの文を貼り付ける。</p>
<h2 id="sn-pipe">例：黄銅パイプに大きな横穴、めっき仕上げの量産品はどの機械か</h2>
{LEAD("C2700 の管（外径φ39.9・内径φ38.5・肉厚0.7mm・長さ40.7mm）に φ23.5 の横穴を貫通させ、ニッケル＋クロムめっきで仕上げる部品を、1ロット300〜40,000個で作るなら、第一候補は<b>管材をバーフィーダで送る、回転工具・Y軸・第2主軸付きのNC旋盤</b>。端面・面取り・横穴・突切り・背面までを1台で終える。数が月に数万個で形がほとんど変わらないなら、管の切断と端面の加工、プレスでの穴抜きを分けたラインも比べる（どれも目安で、最後は試し加工で決める）。")}
<p>読者から届いた質問の例である。<a href="?mat=brass&amp;shape=pipe&amp;D=39.9&amp;L=40.7&amp;H=40&amp;ID=38.5&amp;xd=23.5&amp;tol=0.05&amp;ra=3.2&amp;qty=40000&amp;mix=few&amp;hrs=16&amp;days=20&amp;ct=0&amp;lot=300&amp;plt=5.2&amp;ops=turn.xhole.plate#sn-nav">この条件を選定ナビで開く</a>と、同じ考え方の結果が出る。</p>
{fig_pipe()}
{T(["見るところ", "この部品では", "決め方の目安"], [
 ["素材", "肉厚0.7mm の筒。棒から削り出すと、素材の約93%が切りくずになる", "黄銅の管（C2700 の継目無管など）から作る。管の外径・内径の公差が図面に入るなら、内径は削らずに済む。入らなければ内径を軽く削る（薄肉なので一度に削る量を小さく）"],
 ["つかみ方", "外径に対して肉が非常に薄い（外径の約1.8%）", "コレットか、全周で当たる生爪で、低い圧力でつかむ。3つ爪で強くつかむと、はずした後に楕円・三角形に戻る（" + A("meeting-internal-grinder", "薄物のつかみ方") + "）"],
 ["横穴", "φ23.5 は外径の約6割。同じ径のドリルでは薄い肉が引き込まれ、ばりが大きい", "小さめのエンドミルを回転工具に付け、Y軸とZ軸の円弧補間で回して抜く。Y軸のストロークは穴の半径（11.75mm）より大きいこと"],
 ["材料", "C2700 は鉛の少ない黄銅で、快削黄銅（C3604）より切りくずが長くつながる", "チップブレーカのある工具、高圧のクーラントで切りくずを切る。バーフィーダの無人運転では、切りくずの絡みがいちばん止まる原因になる"],
 ["めっき", "Ni 5μm 以上＋Cr 0.2μm 以上。外径は直径で約0.01mm 太る。穴の中はめっきが薄く付く", "図面の寸法がめっきの前か後かを決める。装飾のめっきは削り目・ばり・打痕をそのまま映すので、ばり取り・洗浄・部品どうしが当たらない運び方まで決めてから外注する"],
 ["測り方", "内径 ±0.05mm。薄肉は楕円になりやすい", "2点の測定（ノギス・内側マイクロメータ）と、通り・止まりのゲージ（全周で当たる）では値が変わる。どちらで合否を決めるかを先に決める"],
 ["台数", "月産40,000個・1日16時間・月20日・可動率85%なら、1個あたりに使える時間は約24.5秒", "1個 45〜60秒（目安）の加工なら 2〜3台。1ロット300個のときは段取りの時間が効くので、コレットの交換とプログラムの呼び出しで段取りを短くする"]])}
<p>同じ質問は「量産なら専用機」と答えがちだが、ロットが300個から40,000個まで変わるなら、段取りを替えて流せる汎用のNC旋盤を並べたほうが、品種が増えたときにも使える。逆に、品種が1つで何年も変わらないなら、多軸自動盤や、切断・穴抜き・ばり取りをつないだ専用のラインのほうが1個の費用は下がる（{A("line-planning", "ラインの計画")}）。</p>
<h2 id="sn-check">機種を決めた後に確かめること</h2>
<ul>
<li><b>仕様書</b>：{A("spec-lathe-grinder", "旋盤・研削盤の仕様書")}、{A("spec-machining-center", "マシニングセンタの仕様書")}の項目を順に。</li>
<li><b>取付けと干渉</b>：{A("workpiece-feasibility", "取付・加工可否の確認")}と{A("interference-diagram", "干渉図")}。</li>
<li><b>打ち合わせの言葉</b>：機種ごとの{A("meeting-lathe", "打ち合わせの読み解き")}、{A("sales-qa", "商談でよく聞かれる質問")}。</li>
<li><b>精度と検収</b>：{A("accuracy-testing", "精度検査")}と{A("installation", "据付け")}。</li>
<li><b>お金</b>：投資の回収と1個あたりの設備費は{A("automation-planning", "自動化の進め方")}の計算で。中古も候補なら{A("used-machines", "中古機の見方")}。</li>
</ul>
<h2 id="sn-qa">工作機械の選び方のよくある質問</h2>
{QA("NC旋盤と複合加工機、どちらを選ぶ？", "旋削のあとに穴・溝・平面がある部品で、品種が多く数量が少ないなら複合加工機（1回の段取りで終わる）。数量が多いなら、NC旋盤とマシニングセンタに工程を分けたほうが、1台が止まっても流れ、機械の値段も下がることが多い（" + A("lathe-vs-machining-center", "旋盤とマシニングセンタの違い") + "）。")}
{QA("3軸と5軸、どちらが要る？", "曲面や斜めの穴があるなら5軸。角物の4〜5面を1回で削りたいときも5軸（3＋2軸の割出し）が効く。平面と穴が1〜2面なら3軸の立形で足りる（" + A("3-axis-vs-5-axis", "3軸と5軸の違い") + "）。")}
{QA("大きめの機械を買っておけば安心？", "大は小を兼ねない。大きい機械は小さなワークで回転数・剛性・段取りの面で不利になり、場所と値段も増える。いちばん多いワークに合わせ、まれな大物は外注も考える（" + A("meeting-lathe", "打ち合わせの読み解き") + "）。")}
{QA("立形と横形のマシニングセンタはどう選ぶ？", "量産で多面を削るなら横形（切りくずが落ち、パレットで段取りが外に出せる）。1〜2面の少量なら立形。詳しくは" + A("vertical-vs-horizontal-mc", "立形と横形の違い") + "。")}
{QA("パイプに横穴がある部品は、旋盤とマシニングセンタのどちらで削る？", "数百個以上なら、回転工具・Y軸・第2主軸付きのNC旋盤で、端面から横穴・突切りまで1台で終えることが多い（移し替えがなく、横穴と端面の位置がずれない）。品種が1つで月に数万個なら、管の切断と、プレスでの穴抜きや専用の穴あけ機に分けるほうが速い。横穴が大きく肉が薄いときは、ドリルよりエンドミルの円弧補間のほうが、ばりと変形が小さい（目安）。")}
{QA("このナビにメーカーや型式が出ないのはなぜ？", "型式は毎年のように変わり、オプションで仕様も変わるため。このナビは機種の種類と仕様の範囲までをしぼり、その条件でメーカーに仕様書と見積りを求める使い方を想定している（" + A("machine-tool-makers", "機種別のメーカーの例") + "）。")}
''')

ORDER_Q = ["machine-selection"]
