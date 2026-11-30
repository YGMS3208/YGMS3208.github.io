#!/usr/bin/env python3
"""3D viewers: copy the bundle into /assets and put a 3D figure on the pages listed in PAGES.
To give a new page a 3D view, add it to PAGES (or write the same <figure class="m3d"> markup into the page's generator).
Scenes live in tools/m3d/src.js (rebuild with tools/m3d/build.sh). Rules: CLAUDE.md, section 2-2."""
import hashlib, html, os, re, shutil
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(SITE)

# scene -> (heading, lead)
SCENE_TEXT = {
    "gears": ("かみ合いを3Dで見る", "図をドラッグすると向きを変えられます。歯の形と、ピッチ円（点線）どうしがすべらずに転がる様子を、好きな角度から確かめてください。"),
    "ballscrew": ("ボールの循環を3Dで見る", "ナットを透かしています。ねじ溝を転がったボールが、端まで来るとリターン経路を通って戻る様子を確かめられます。"),
    "lguide": ("ボールの循環を3Dで見る", "ブロックを透かしています。4列のボールが、レールの溝を転がってからブロックの中を通って戻る様子を確かめられます。"),
    "fiveaxis": ("5軸の動きを3Dで見る", "テーブル傾斜形（トラニオン形）の5軸です。A軸でクレードルが傾き、C軸でテーブルが回ります。工具はまっすぐのまま、工作物の向きが変わります。"),
    "strokes": ("ストロークを3Dで見る", "X・Y・Zの3軸が順に動きます。点線の箱が、工具の届く範囲（ストローク）です。"),
    "bearing": ("転がりを3Dで見る", "外輪の一部を切り欠いています。内輪が回ると、玉と保持器がどう動くかを確かめられます。"),
}
# machine tools: data-3d="machine" data-kind=<kind> -> (heading, lead)
MACHINE_TEXT = {
    "hmc": ("軸の動きを3Dで見る", "コラムが左右（X）、主軸頭が上下（Y）、テーブルが前後（Z）に動き、B軸でテーブルが回ります。動いている軸の名前が濃くなります。"),
    "lathe": ("軸の動きを3Dで見る", "工作物が回り、往復台が軸方向（Z）、刃物台が径方向（X）に動きます。タレットが回って工具を割り出します。"),
    "turnmill": ("軸の動きを3Dで見る", "旋盤の X・Z に、工具主軸の Y と B（傾き）、第2主軸が加わります。動いている軸の名前が濃くなります。"),
    "swiss": ("軸の動きを3Dで見る", "主軸台が棒材をつかんだまま前後（Z1）に動き、ガイドブッシュの横で止まっている刃物が切り込みます。"),
    "vtl": ("軸の動きを3Dで見る", "テーブルが工作物を載せて回り、刃物台が左右（X）、ラムが上下（Z）、クロスレールが上下（W）に動きます。"),
    "dcmc": ("軸の動きを3Dで見る", "テーブルが前後（X）、サドルが左右（Y）、ラムが上下（Z）、クロスレールが上下（W）に動きます。"),
    "cyl": ("軸の動きとテーパの旋回を3Dで見る", "テーブルの往復（Z）と砥石台の切込み（X）が順に動きます。「テーブルを旋回」「砥石台を旋回」で、テーパを削るときの構えを確かめられます。"),
    "int": ("軸の動きとテーパの旋回を3Dで見る", "内研軸が穴に出入り（Z）し、切り込みます（X）。「主軸台を旋回」で、テーパ穴を削るときの構えを確かめられます。"),
    "surf": ("軸の動きを3Dで見る", "テーブルの左右の往復、サドルの前後の送り、砥石頭の切込みが順に動きます。"),
    "centerless": ("支え方と通し送りを3Dで見る", "研削砥石・調整車・ブレードの3点で工作物を支えます。調整車の傾きで、工作物が回りながら通り抜けます。"),
    "hob": ("同期回転と軸の動きを3Dで見る", "ホブと工作物が同期して回り、ホブが歯幅方向（Z）に送られます。切込み（X）とホブ頭の旋回（A）も確かめられます。"),
    "gearGrind": ("同期回転と軸の動きを3Dで見る", "ねじ状砥石と工作物が同期して回ります。送り（Z）・切込み（X）・砥石のシフトが順に動きます。"),
    "skiving": ("軸交差角と同期回転を3Dで見る", "斜めに構えたカッタと内歯車が同期して回り、カッタが歯幅方向に送られます。"),
    "wedm": ("軸の動きとテーパ切りを3Dで見る", "テーブルが X・Y に動いて輪郭を描きます。上ガイドが U・V に動くと、ワイヤが傾いてテーパが切れます。"),
    "laser": ("軸の動きを3Dで見る", "ガントリが左右（X）、ヘッドが前後（Y）に動き、ノズルの高さ（Z）を一定に保ちます。"),
    "transfer": ("割出しと同時加工を3Dで見る", "テーブルが1ステーションずつ回り、止まるたびに周りのユニットが一斉に進んで削ります。"),
}
# page -> (scene, {data-*}, where)   where: "anat" = after the structure-diagram section, "paper" = before the first paper section,
#                                     "before:<regex>" = inline, before the first match (for long guides)
PAGES = {
    "machine-elements/gear-guide/index.html": ("gears", {"z1": 18, "z2": 30, "toggle": "helix"}, r'before:<h2 id="g-material"'),
    "parts/gear-mass-production/index.html": ("gears", {"z1": 19, "z2": 37, "toggle": "helix"}, "anat"),
    "parts/gear-large-one-off/index.html": ("gears", {"z1": 17, "z2": 53, "toggle": "helix"}, "anat"),
    "parts/transmission-gear/index.html": ("gears", {"z1": 23, "z2": 31, "helix": 25, "toggle": "helix"}, "anat"),
    "parts/e-axle-reduction-gear/index.html": ("gears", {"z1": 19, "z2": 58, "helix": 25, "toggle": "helix"}, "anat"),
    "machine-tools/components/ball-screw/index.html": ("ballscrew", {}, "anat"),
    "parts/precision-ball-screw/index.html": ("ballscrew", {}, "anat"),
    "machine-tools/components/linear-guide/index.html": ("lguide", {}, "anat"),
    "machine-tools/guide/guideways/index.html": ("lguide", {}, "paper"),
    "machine-tools/5-axis-machining-center/index.html": ("fiveaxis", {}, "anat"),
    "machine-tools/guide/3-axis-vs-5-axis/index.html": ("fiveaxis", {}, "paper"),
    "machine-tools/vertical-machining-center/index.html": ("strokes", {}, "anat"),
    "machine-tools/horizontal-machining-center/index.html": ("machine", {"kind": "hmc"}, "anat"),
    "machine-tools/cnc-lathe/index.html": ("machine", {"kind": "lathe"}, "anat"),
    "machine-tools/turn-mill/index.html": ("machine", {"kind": "turnmill"}, "anat"),
    "machine-tools/swiss-type-lathe/index.html": ("machine", {"kind": "swiss"}, "anat"),
    "machine-tools/vertical-turning-lathe/index.html": ("machine", {"kind": "vtl"}, "anat"),
    "machine-tools/double-column-machining-center/index.html": ("machine", {"kind": "dcmc"}, "anat"),
    "machine-tools/cylindrical-grinder/index.html": ("machine", {"kind": "cyl"}, "anat"),
    "machine-tools/internal-grinder/index.html": ("machine", {"kind": "int"}, "anat"),
    "machine-tools/surface-grinder/index.html": ("machine", {"kind": "surf"}, "anat"),
    "machine-tools/centerless-grinder/index.html": ("machine", {"kind": "centerless", "az": 0.35}, "anat"),
    "machine-tools/gear-hobbing-machine/index.html": ("machine", {"kind": "hob", "az": -0.6}, "anat"),
    "machine-tools/gear-grinding-machine/index.html": ("machine", {"kind": "gearGrind", "az": -0.6}, "anat"),
    "machine-tools/gear-skiving-machine/index.html": ("machine", {"kind": "skiving", "az": -0.6}, "anat"),
    "machine-tools/edm/index.html": ("machine", {"kind": "wedm"}, "anat"),
    "machine-tools/laser-machine/index.html": ("machine", {"kind": "laser"}, "anat"),
    "machine-tools/transfer-machine/index.html": ("machine", {"kind": "transfer"}, "anat"),
    "machine-tools/guide/interference-diagram/index.html": ("strokes", {}, "paper"),
    "parts/ball-bearing/index.html": ("bearing", {}, "anat"),
    "parts/hub-bearing/index.html": ("bearing", {"rows": 2}, "anat"),
}

# ---- the bundle ----
src = os.path.join(SITE, "tools", "m3d", "m3d.bundle.js")
data = open(src, "rb").read()
for f in os.listdir("assets"):
    if f.startswith("m3d.") and f.endswith(".js"): os.remove(os.path.join("assets", f))
url = f"/assets/m3d.{hashlib.sha1(data).hexdigest()[:10]}.js"
open(url[1:], "wb").write(data)

def figure(scene, attrs):
    a = "".join(f' data-{k}="{html.escape(str(v))}"' for k, v in attrs.items())
    return (f'<figure class="m3d" data-3d="{scene}"{a}><div class="m3d-stage"></div>'
            '<div class="m3d-bar"><div class="m3d-ui"></div><span class="m3d-hint">ドラッグで向きを変えられます</span></div>'
            '<figcaption class="m3d-note"></figcaption></figure>')

n = 0
for page, (scene, attrs, where) in PAGES.items():
    if not os.path.exists(page): print("m3d: missing", page); continue
    s = open(page, encoding="utf-8").read()
    if 'class="m3d"' in s: continue
    h, lead = MACHINE_TEXT[attrs["kind"]] if scene == "machine" else SCENE_TEXT[scene]
    fig = figure(scene, attrs)
    if where.startswith("before:"):
        m = re.search(where[7:], s)
        if not m: print("m3d: anchor not found on", page); continue
        block = f'<div class="m3dinline"><h3 class="m3dh">{h}</h3><p class="m3dlead">{lead}</p>{fig}</div>'
        s = s[:m.start()] + block + s[m.start():]
    else:
        sec = (f'<section class="sec tight m3dsec"><div class="wrap"><div class="hd"><p class="eyebrow" lang="en">IN 3D</p>'
               f'<h2 class="d3">{h}</h2><p class="sub">{lead}</p></div>{fig}</div></section>')
        pos = -1
        if where == "anat" and 'class="anat"' in s:
            pos = s.find("</section>", s.index('class="anat"'))
            if pos >= 0: pos += len("</section>")
        if pos < 0:
            m = re.search(r'<section class="sec tight paper', s)
            pos = m.start() if m else -1
        if pos < 0:
            m = re.search(r"</main>", s); pos = m.start()
        s = s[:pos] + sec + s[pos:]
    s = s.replace("<html ", f'<html data-m3d="{url}" ', 1)
    open(page, "w", encoding="utf-8").write(s); n += 1
print("3D views on", n, "pages ->", url)
