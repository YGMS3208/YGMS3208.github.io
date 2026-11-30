#!/usr/bin/env python3
"""The machine-tool hub (/machine-tools/) is the page for the search "工作機械": a short answer at the top,
a table of all 18 machine types, and a question-and-answer section (FAQPage via seo_boost.py).
Runs after handbook.py and before glossary.py (so the glossary links the terms). Rules: CLAUDE.md, section 3-2."""
import os, re
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(SITE)
P = "machine-tools/index.html"
s = open(P, encoding="utf-8").read()
MT = "/machine-tools/"
G = MT + "guide/"

TITLE = "工作機械とは｜18機種の種類・仕組み・選び方を図と3Dで解説｜工作機械図鑑"
DESC = ("工作機械とは、金属などを刃物・砥石・放電・光で削って、部品を決まった形と寸法に仕上げる機械。旋盤・マシニングセンタ・研削盤・歯車加工機など18機種の種類と違い、"
        "仕組み、価格の目安、選び方を図と3Dで解説。")
s = re.sub(r"<title>[^<]*</title>", f"<title>{TITLE}</title>", s, count=1)
for k in ('name="description"', 'property="og:description"'):
    s = re.sub(rf'(<meta {k} content=")[^"]*', lambda m: m.group(1) + DESC, s, count=1)
s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + TITLE.rsplit("｜", 1)[0], s, count=1)

# ---- a short answer, right under the hero ----
SHORT = (
 '<section class="sec tight" id="what"><div class="wrap"><article class="prose mtshort"><h2>工作機械とは、ひとことで</h2>'
 '<p><b>工作機械は、金属などの材料から不要な部分を取り除いて、部品を決まった形と寸法に仕上げる機械</b>である。刃物（バイト・エンドミル・ドリル）、砥石、放電、レーザ光などで削り、'
 '数μm（1000分の数mm）の精度で同じ部品を繰り返しつくる。機械をつくるための機械なので「マザーマシン」と呼ばれる。</p>'
 '<ul><li><b>回すのは工作物か工具か</b>：工作物を回して削るのが旋盤、工具を回して削るのがフライス盤・マシニングセンタ。仕上げは研削盤、歯車は歯車加工機、硬い材料や細かい形は放電加工機・レーザ加工機。</li>'
 '<li><b>動きは軸で表す</b>：X・Y・Z の直線の軸と、A・B・C の回転の軸。軸の数と組み合わせが、削れる形を決める。</li>'
 '<li><b>いまはほとんどが NC</b>：数値のプログラムでサーボモータが軸を動かし、工具の交換や工作物の着脱まで自動で行う。</li></ul>'
 '<p><a class="lnk" href="#types">18機種の種類を一覧で比べる</a>　<a class="lnk" href="#faq">よくある質問</a>　<a class="lnk" href="' + G + 'learning-path/">はじめての人の学び方</a></p>'
 '</article></div></section>')

# ---- all machine types in one table ----
ROWS = [
 ("cnc-lathe", "NC旋盤", "工作物", "X・Z", "軸・円板・穴", "シャフト、フランジ、歯車の素材"),
 ("vertical-turning-lathe", "立形旋盤", "工作物（テーブル）", "X・Z・W", "大径で重い円板・リング", "旋回ベアリング、鉄道車輪、ケース"),
 ("turn-mill", "複合加工機", "工作物と工具", "X・Y・Z・B・C", "旋削と穴・溝・斜め穴を1台で", "航空機部品、油圧部品、医療部品"),
 ("swiss-type-lathe", "主軸移動形自動旋盤", "工作物", "Z1・X1・Y1・Z2", "細長い小物", "骨ねじ、精密ピン、ノズル"),
 ("vertical-machining-center", "立形マシニングセンタ", "工具", "X・Y・Z", "平面・穴・ポケット", "金型、ブラケット、プレート"),
 ("horizontal-machining-center", "横形マシニングセンタ", "工具", "X・Y・Z・B", "箱形部品の多面", "シリンダブロック、ケース、ロボットアーム"),
 ("5-axis-machining-center", "5軸マシニングセンタ", "工具（工作物が傾く）", "X・Y・Z・A・C", "自由曲面、斜めの面と穴", "ブリスク、インペラ、人工関節"),
 ("double-column-machining-center", "門形マシニングセンタ", "工具", "X・Y・Z・W", "大きく重い・長い部品", "プレス金型、機械のベッド、台車枠"),
 ("cylindrical-grinder", "円筒研削盤", "工作物と砥石", "X・Z（＋旋回）", "外径・テーパの仕上げ", "軸、ロール、車軸"),
 ("internal-grinder", "内面研削盤", "工作物と砥石", "X・Z（＋旋回）", "穴・テーパ穴の仕上げ", "軸受の内輪、歯車の穴"),
 ("surface-grinder", "平面研削盤", "砥石", "左右・前後・上下", "平面の仕上げ", "金型のプレート、ゲージ"),
 ("centerless-grinder", "センタレス研削盤", "工作物と砥石", "切込み・通し送り", "細い軸の大量仕上げ", "ピン、ころ、シャフト"),
 ("gear-hobbing-machine", "ホブ盤", "ホブと工作物（同期）", "X・Z・A", "外歯車", "変速機の歯車、減速機の歯車"),
 ("gear-grinding-machine", "歯車研削盤", "砥石と工作物（同期）", "X・Z・シフト", "焼入れ後の歯面", "EV の減速歯車、精密歯車"),
 ("gear-skiving-machine", "ギヤスカイビング盤", "カッタと工作物（同期）", "Z（軸交差角）", "内歯車", "遊星歯車のリングギヤ"),
 ("edm", "放電加工機", "（ワイヤ・電極）", "X・Y・U・V", "焼入れ鋼・超硬の輪郭と穴", "金型、パンチ"),
 ("laser-machine", "レーザ加工機", "（光）", "X・Y・Z", "板の輪郭の切断", "板金部品、フレーム"),
 ("transfer-machine", "専用機・トランスファーマシン", "工具", "ユニットごと", "1つの部品の大量生産", "エンジン部品、バルブボディ"),
]
rows = "".join(f'<tr><td><a href="{MT}{sl}/">{n}</a></td><td>{rot}</td><td>{ax}</td><td>{shape}</td><td>{parts}</td><td><a href="{MT}{sl}/">構造図・3D</a></td></tr>' for sl, n, rot, ax, shape, parts in ROWS)
TYPES = (
 '<section class="sec tight" id="types"><div class="wrap"><article class="prose"><h2>工作機械の種類一覧（18機種）</h2>'
 '<p>工作機械は、<b>何を回すか</b>（工作物か工具か）と、<b>どの軸で動くか</b>で性格が決まる。下の表で18機種を比べ、気になる機種は各ページの構造図と3Dで軸の動きを確かめてほしい。</p>'
 f'<div class="tw"><table><thead><tr><th>機種</th><th>回るもの</th><th>主な軸</th><th>得意な形</th><th>代表的な部品</th><th>詳しく</th></tr></thead><tbody>{rows}</tbody></table></div>'
 f'<p>どれを選ぶかは、工作物の形・大きさ・精度・生産量で決まる。<a href="{G}">工作機械の選び方</a>で条件から機種を絞り込める。よく比べられる組み合わせは'
 f'<a href="{G}lathe-vs-machining-center/">旋盤とマシニングセンタの違い</a>、<a href="{G}vertical-vs-horizontal-mc/">立形と横形の違い</a>、<a href="{G}3-axis-vs-5-axis/">3軸と5軸の違い</a>にまとめた。</p>'
 '</article></div></section>')

def qa(q, a): return f'<details class="qa"><summary>{q}</summary><div class="qb"><p>{a}</p></div></details>'
FAQ = ('<section class="sec tight" id="faq"><div class="wrap"><article class="prose"><h2>工作機械のよくある質問</h2>'
 + qa("工作機械とは何ですか", "金属などの材料から不要な部分を削り取り、部品を決まった形と寸法に仕上げる機械です。刃物・砥石・放電・レーザ光などで加工します。機械の部品をつくる機械なので「マザーマシン」と呼ばれます。")
 + qa("工作機械にはどんな種類がありますか", f"大きく、旋盤系（工作物を回す）、マシニングセンタ・フライス盤系（工具を回す）、研削盤（砥石で仕上げる）、歯車加工機、放電加工機・レーザ加工機などの特殊加工機、専用機に分かれます。この図鑑では18機種を<a href=\"#types\">一覧表</a>にまとめています。")
 + qa("工作機械とプレス機械・産業機械の違いは", "工作機械は材料を削り取って形をつくる機械です。プレス機械や鍛造機械は材料を押しつぶしたり曲げたりして形を変え、削り取らないため、一般に工作機械とは分けて扱います。産業機械は、工作機械も含めた工場で使う機械全体を指す広い言葉です。")
 + qa("工作機械はどんな部品でできていますか", f"主軸（工具や工作物を回す）、送り軸（<a href=\"{MT}components/ball-screw/\">ボールねじ</a>とサーボモータ）、案内面（<a href=\"{MT}components/linear-guide/\">リニアガイド</a>やすべり案内面）、ベッド・コラムなどの構造物、そして全体を動かす <a href=\"{MT}components/cnc/\">NC装置</a> が中心です。構成部品の各ページ（<a href=\"{MT}components/spindle/\">主軸</a>など）で仕組みを図解しています。")
 + qa("工作機械の価格はどのくらいですか", f"新品の本体で、小型の立形マシニングセンタや NC 旋盤が1,000万〜2,500万円前後、横形マシニングセンタや複合加工機が3,000万〜1億円前後、5軸機や門形・大型機は数千万〜数億円が目安です。工具・治具・自動化・据付けで本体の2〜5割ほどが加わることが多く、仕様と時期で大きく変わるため、見積りで確かめてください。投資の考え方は<a href=\"{G}line-planning/\">設備計画の基本</a>にあります。")
 + qa("工作機械はどれくらい使えますか", f"手入れをすれば20年以上使われる機械も多くあります。精度を保つには、潤滑・レベル・主軸の点検と、定期的な精度検査が欠かせません（<a href=\"{G}maintenance-basics/\">工作機械の保全</a>）。税法上の耐用年数は業種の区分で決まるため、国税庁の表や税理士に確かめてください。")
 + qa("日本の工作機械メーカーにはどこがありますか", "例として、DMG森精機、ヤマザキマザック、オークマ、牧野フライス製作所、ジェイテクト、安田工業、岡本工作機械製作所、三井精機工業などがあり、NC装置ではファナックが知られています（並びは順位ではありません）。機種ごとの代表的なメーカーの例は、各設備のページに載せています。")
 + qa("工作機械の受注額はなぜ注目されるのですか", "工作機械は工場の設備投資で最初に買われることが多く、受注の増減が製造業の景気の先行きを映すためです。日本工作機械工業会が毎月の受注額を公表しています。")
 + qa("中古の工作機械を買うときの注意は", f"精度・主軸・送り軸の状態、NC 装置の保守の期限、安全装置、取扱説明書とプログラムの有無を確かめます。詳しくは<a href=\"{G}used-machines/\">中古工作機械の見方</a>にあります。")
 + qa("工作機械はどこから学べばよいですか", f"<a href=\"{G}learning-path/\">工作機械の学び方（10のステップ）</a>から読むのがおすすめです。用語は<a href=\"{MT}glossary/\">用語辞典</a>、数字は<a href=\"{G}\">実務ハンドブック</a>の計算ツールで確かめられます。")
 + "</article></div></section>")

if 'id="types"' not in s:
    # short answer right after the hero (the first section that follows the h1)
    h1 = s.index("<h1")
    i = s.index("</section>", h1) + len("</section>")
    s = s[:i] + SHORT + s[i:]
    # table and questions before the guide list ("選び方と、違い。")
    j = s.rindex('<section', 0, s.index("選び方と、違い。"))
    s = s[:j] + TYPES + s[j:]
    k = s.index('</div><div class="wrap mfoot">')   # inside the page, after the last article
    s = s[:k] + FAQ + s[k:]
    s = s.replace("</style>", ".mtshort{max-width:860px}.mtshort ul{margin-top:.6em}#types table td:last-child{white-space:nowrap}</style>", 1)
open(P, "w", encoding="utf-8").write(s)
S = os.path.join(SITE, "tools", "extra_chars.txt")
cur = set(open(S, encoding="utf-8").read()) if os.path.exists(S) else set()
open(S, "w", encoding="utf-8").write("".join(sorted(cur | set("工作機械とは、ひとことで工作機械の種類一覧（18機種）工作機械のよくある質問"))))
print("machine-tool hub: short answer, 18-type table, FAQ")
