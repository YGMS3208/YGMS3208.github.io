#!/usr/bin/env python3
"""/making/ : how this atlas was made — the operator's note (AI instructions, in order). Runs after profile.py.
Landing parts are shared rules in atlas.css (".lp-*"); the copy button is atlas.js (button[data-copy-from]).
NOTE_URL: the note's address. While it is empty, the buttons read "noteで公開予定" and link nowhere."""
import glob, html, json, os, re, shutil, sys
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
_src = open(os.path.join(S, "products.py"), encoding="utf-8").read()
_helpers = _src[_src.index("# ---------- helpers ----------"):_src.index("# ---------- write standalone images")]
PUB, PUB_J = "2026-12-05", "2026年12月5日"
_g = {"__name__": "helpers", "html": html, "json": json, "re": re, "os": os, "glob": glob, "B": "https://ygms3208.github.io", "TODAY": PUB, "TODAY_J": PUB_J,
      "e": lambda s: html.escape(s, quote=False), "ea": lambda s: html.escape(s, quote=True), "NEWEQ": {}, "DRAW": {}}
os.chdir(os.path.dirname(S))
exec(_helpers, _g)
e, ea, write, read, page, crumbs_html = _g["e"], _g["ea"], _g["write"], _g["read"], _g["page"], _g["crumbs_html"]
from gxstyle import CSS
import gterms_a, gterms_c

NOTE_URL = ""
PATH = "/making/"
B = "https://ygms3208.github.io"

# images: screenshots of this site (tools/making/), copied every run
os.makedirs("making/img", exist_ok=True)
for f in ("machine.jpg", "ph_light.jpg", "ph_dark.jpg", "top.jpg"):
    shutil.copyfile(f"{S}/making/{f}", f"making/img/{f}")
shutil.copyfile(f"{S}/making/og.jpg", "making/og.jpg")

# counts, as profile.py reads them
home = read("index.html")
def n(label):
    m = re.search(r'data-n="(\d+)">\d+</b><span>' + label, home)
    return int(m.group(1)) if m else 0
ops = n("工程")
terms = len([d for d in glob.glob("machine-tools/glossary/*/") if os.path.exists(d + "index.html")])
pages = len([p for p in glob.glob("**/index.html", recursive=True) if not p.startswith(("tools/", "node_modules/"))])
pages_r = f"{round(pages, -2):,}"

ARROW = '<svg width="18" height="12" viewBox="0 0 18 12" aria-hidden="true"><path d="M0 6h16M11 1l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
def cta():
    if NOTE_URL:
        return f'<a class="cta" href="{ea(NOTE_URL)}" rel="noopener">noteで読む{ARROW}</a>'
    return '<span class="cta off" aria-disabled="true">noteで公開予定</span>'

PROMPT = """サイトの見た目の基準を決めて、ルールブック（CLAUDE.md）に書いて。
・「AIっぽさのない」静かで上質な見た目。Appleの製品ページのような余白と抑制を基準にする
・見出しは明朝体、本文はシステムのゴシック。英字の小見出しは字間を広げる
・色はCSS変数だけを使う（文字の濃・中・薄、線、背景、紙、強調の青、注意の朱）
・ライトとダークの両方を用意し、両方で確かめる
・動きのイージングは「減速」と「少し弾む」の2つだけ
まずトップページだけ作って、スマホ（幅390px）とパソコン（幅1440px）、ライトとダークの画面を撮って見せて。"""

TOC = [("始める前に知っておく3つの考え方", ""), ("準備：アカウントと公開の設定", "GitHub Pages で、サーバー代0円"), ("企画：だれに、何を、どんな形で", ""),
       ("土台：サイト全体を自動で作り直す仕組み", ""), ("デザイン：静かで上質な見た目の決め方", ""), ("図とイラスト：写真なしで美しく見せる", "等角図と説明図の指示、品質の基準"),
       ("中身：初心者にも詳しい人にも通じる文章", ""), ("動きと便利な機能", "目次、検索、計算ツール、3D"), ("公開前のチェック", ""), ("検索とAI検索に見つけてもらう", ""),
       ("育て続けるための習慣", ""), ("直させ方の型", ""), ("ルールブック完全版", "コピーしてそのまま使える"), ("よくあるつまずきと対処", "")]
QA = [("プログラミングの知識は必要か。", "コードを読み書きする必要はない。指示は日本語で出し、出来上がりは画面で確かめる。用語は記事の中でその都度説明している。"),
      ("お金はどのくらいかかるか。", "公開には GitHub Pages（公開リポジトリなら無料）を使うので、サーバー代はかからない。AI（Claude Code）を使うための Claude の有料プランが要る。料金は各サービスの公式サイトで確かめてほしい。"),
      ("読めば同じ水準のサイトが作れるか。", "指示と順番はすべて書いた。ただ、仕上がりは「画面を見て直す」往復をどれだけ重ねるかで決まる。一度で完成するものではない。"),
      ("工作機械以外のテーマでも使えるか。", "使える。指示文とルールブックは、（ ）を書き換えればどのテーマにも使える形にしてある。図鑑・ガイド・用語集のように、ページの種類がはっきりしたサイトほど向いている。")]

def qa(q, a):
    return (f'<details class="qa"><summary><span class="qm" lang="en">Q</span><span class="qt">{e(q)}</span></summary>'
            f'<div class="qb"><p class="qa1"><span class="qm" lang="en">A</span><span>{e(a)}</span></p></div></details>')

fig_bs, fig_dr = gterms_a.FIG["ball-screw"](), gterms_c.FIG["dressing"]()
cr = [("トップ", "/"), ("この図鑑の作り方", PATH)]
main = ('<main id="main"><div class="page">' + crumbs_html(cr) +
  '<section class="lp-hero night"><div class="wrap lp-hx"><div class="lp-t">'
  '<h1 class="lp-kick">この図鑑の作り方：AIへの指示書</h1>'
  '<p class="d1"><span class="ln">AIに頼んで、</span><span class="ln"><em>ここまで</em>作れる。</span></p>'
  f'<p class="sub">この図鑑は、運営者がAI（Claude Code）に日本語で指示を出して作った。約{pages_r}ページ、写真ゼロ、サーバー代0円。そのとき出した指示を、出した順番のままnoteにまとめた。</p>'
  f'<p class="lp-ctas">{cta()}<a class="lnk" href="/">図鑑を見る</a></p></div>'
  '<figure class="lp-dev" aria-label="ノートパソコンとスマホで見た、この図鑑"><div class="lap"><img src="/making/img/machine.jpg" alt="立形マシニングセンタの構造図（部位番号付き）" width="1400" height="1102"></div>'
  '<div class="ph"><img src="/making/img/ph_light.jpg" alt="スマホで見たボールねじの説明図" width="600" height="1022"></div></figure></div>'
  '<div class="wrap"><div class="specs lp-specs">'
  f'<div><b>{pages:,}</b><span>ページ</span></div><div><b>{ops:,}</b><span>製造工程</span></div><div><b>{terms}</b><span>用語をすべて図解</span></div>'
  '<div><b>0</b><span>枚の写真（図はすべて自作）</span></div><div><b>0</b><span>円のサーバー代</span></div></div></div></section>'

  '<section class="sec"><div class="wrap"><div class="lp-sh"><div><p class="eyebrow" lang="en">PLATES</p><h2 class="d2"><span class="ln">どの図も、</span><span class="ln">AIに描かせた</span></h2></div>'
  '<p>写真も素材集も使っていない。部品の等角図も、しくみの説明図も、日本語の指示と「ここが変」のくり返しで仕上げた。下の2つの説明図は、<a href="/machine-tools/glossary/">用語辞典</a>の「<a href="/machine-tools/glossary/ball-screw/">ボールねじ</a>」「<a href="/machine-tools/glossary/dressing/">ドレッシング</a>」の図そのものである。</p></div>'
  '<figure class="lp-shot"><img src="/making/img/top.jpg" alt="この図鑑のトップページ" width="1600" height="917" loading="lazy"><figcaption><i lang="en">Fig. 01</i>トップページ。見出しは明朝体、余白を広く、色は決めた数色だけ。</figcaption></figure>'
  f'<div class="lp-figs">{fig_bs}{fig_dr}</div>'
  '<figure class="lp-shot"><div class="lp-phones"><img src="/making/img/ph_dark.jpg" alt="スマホのダークモード表示" width="600" height="1022" loading="lazy"><img src="/making/img/ph_light.jpg" alt="スマホのライトモード表示" width="600" height="1022" loading="lazy"></div>'
  '<figcaption><i lang="en">Fig. 02</i>スマホとダークモードにも対応。公開前に毎回、4通りの画面で確かめる。</figcaption></figure></div></section>'

  '<section class="sec paper"><div class="wrap"><div class="lp-sh"><div><p class="eyebrow" lang="en">WHY</p><h2 class="d2"><span class="ln">「おしゃれにして」では、</span><span class="ln">ありきたりになる</span></h2></div>'
  '<p>AIに丸投げすると、どこかで見たようなサイトになる。変わったのは、次の3つを決めてからだった。</p></div><ol class="lp-ideas">'
  f'<li><h3>ページを手で作らない</h3><p>中身はデータに書き、ページは生成の仕組みで組み立てる。見た目を1か所直せば、{pages_r}ページすべてが変わる。</p></li>'
  '<li><h3>決まりをファイルに残す</h3><p>AIは会話が変わると忘れる。決まったことはルールブック（CLAUDE.md）に書き、毎回それを読ませる。</p></li>'
  '<li><h3>見て、言葉で直す</h3><p>コードは読めなくていい。AIに画面を撮らせ、自分の目で見て「ここが変」と伝える。</p></li></ol></div></section>'

  '<section class="sec"><div class="wrap lp-try"><div><p class="eyebrow" lang="en">SAMPLE</p><h2 class="d2">見た目を決めた指示</h2>'
  '<p>見た目の基準を決めたときの、実際の指示である。noteには、このような指示が30本以上、準備から公開・運用までの順番で入っている。</p>'
  '<p>大事なのは最後の1行。作らせっぱなしにせず、必ず画面を見せてもらう。</p></div>'
  f'<div class="lp-prompt"><div class="bar"><span lang="en">PROMPT</span><button type="button" data-copy-from="lp-p1">コピー</button></div><pre id="lp-p1">{e(PROMPT)}</pre></div></div></section>'

  '<section class="sec paper"><div class="wrap"><div class="lp-sh"><div><p class="eyebrow" lang="en">CONTENTS</p><h2 class="d2">noteの中身</h2></div>'
  '<p>準備から公開、検索対策、育て方まで。読みながら、そのまま手を動かせる順番にした。</p></div><ol class="lp-toc">'
  + "".join(f'<li>{e(t)}{f"<small>{e(s)}</small>" if s else ""}</li>' for t, s in TOC) + '</ol>'
  '<div class="lp-gets"><div><b>30<small>本以上</small></b><p>コピーしてそのまま送れる指示文。（ ）を書き換えれば、どのテーマにも使える。</p></div>'
  '<div><b>1<small>ファイル</small></b><p>AIに毎回守らせるルールブックの完全版。デザイン・図・動き・文章・検索の決まりを1つに。</p></div>'
  '<div><b>5<small>つの要素</small></b><p>AIが間違えたときの直させ方の型。場所・何が変か・範囲・基準・終わり。</p></div></div></div></section>'

  '<section class="sec"><div class="wrap lp-two"><div><h2 class="d3">こんな人に</h2><ul class="lp-chk">'
  '<li>自分の知識や好きなことを、ちゃんとしたサイトにしたい</li><li>テンプレートのサイトでは物足りない</li>'
  '<li>AIに頼んでみたが、ありきたりな見た目にしかならなかった</li><li>月々のサーバー代をかけずに始めたい</li></ul></div>'
  '<div><h2 class="d3">書いた人</h2><p>工作機械に携わる人間。現場の知識を、これから学ぶ人の役に立てたくて、この図鑑を作った。</p>'
  '<p>したことは、日本語で指示を出すことと、出来上がりを見て「ここが変」と伝えること。一度で今の形になったわけではなく、何度も往復して直し、そのたびに決まりを1つずつ増やしてきた。</p></div></div></section>'

  '<section class="sec tight paper"><div class="wrap lp-faq"><div class="hd"><p class="eyebrow" lang="en">Q&amp;A</p><h2 class="d3">よくある質問</h2></div>'
  + '<div class="qas">' + "".join(qa(q, a) for q, a in QA) + '</div></div></section>'

  f'<section class="lp-end night"><div class="wrap"><p class="d1">あなたのサイトづくりを、<br>今日から始める。</p>'
  f'<p class="sub">最初にやることは、noteの3章にある「企画の指示」を送ることだけ。</p><p class="lp-ctas">{cta()}</p>'
  '<p class="lp-disc">ここで紹介しているnoteは、この図鑑の運営者が書いた有料の記事です。</p></div></section>'
  f'</div><div class="wrap mfoot"><p>文・図：<a href="/about/">Machine Tool Scout</a>　公開 <time datetime="{PUB}">{PUB_J}</time>　更新 <time datetime="{PUB}">{PUB_J}</time></p></div></main>')

TITLE = "AIでつくる図鑑サイトの作り方｜この図鑑を作った指示と手順｜製造工程図鑑"
DESC = (f"この図鑑は、AI（Claude Code）に日本語で指示を出して作った。約{pages_r}ページ・用語{terms}語の図解・サーバー代0円。"
        "見た目の基準、図の描かせ方、自動で作り直す仕組み、公開前の確かめ方など、出した指示を順番どおりにまとめたnoteを紹介する。")
pg = page("machine-tools/guide/machine-accuracy/index.html", TITLE, DESC, PATH, cr, main).replace("</style>", CSS + "</style>", 1)
pg = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + B + "/making/og.jpg", pg, count=1)
pg = re.sub(r'(<meta name="twitter:image" content=")[^"]*', lambda m: m.group(1) + B + "/making/og.jpg", pg, count=1)
pg = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1) + "AIに頼んで、ここまで作れる。この図鑑の作り方", pg, count=1)
write("making/index.html", pg)

# sitemap, and a way in from the about page (the operator) and the home page footer line
s = read("sitemap-pages.xml")
if f"{B}{PATH}<" not in s:
    write("sitemap-pages.xml", s.replace("</urlset>", f"<url><loc>{B}{PATH}</loc><lastmod>{PUB}</lastmod></url>\n</urlset>"))
ab = read("about/index.html")
LINK = '<p>この図鑑をどう作ったか（AIへの指示と手順）は、<a href="/making/">この図鑑の作り方</a>にまとめた。</p>'
if "/making/" not in ab and '<h2 id="author">' in ab:
    i = ab.index('<h2 id="author">'); j = ab.index("<h2", i + 5)
    write("about/index.html", ab[:j] + LINK + ab[j:])

# display-font characters for the new headings (they reach the font on the next run, like every new heading)
ex = read(f"{S}/extra_chars.txt")
heads = "".join(re.findall(r'<(?:h[123]|p class="d1")[^>]*>(.*?)</(?:h[123]|p)>', main))
write(f"{S}/extra_chars.txt", "".join(sorted(set(ex) | set(re.sub(r"<[^>]+>", "", heads)))))
print(f"making: /making/ ({pages} pages, {ops} ops, {terms} terms){' note linked' if NOTE_URL else ' (note URL not set)'}")
