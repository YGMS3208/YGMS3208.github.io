# -*- coding: utf-8 -*-
"""Operator profile and site description (2026-12-04).
The old profile ("工作機械商社で10年以上…営業担当者") lives in the base pages: in the Person JSON-LD of every page and on the
about page. The old site description named only three industries. This step replaces both on every generated page.
Runs after social.py and before seo_boost.py; the update date changes only where the visible text changed (seo.py)."""
import glob, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
os.chdir(ROOT)
def read(p): return open(p, encoding="utf-8").read()
def write(p, s): open(p, "w", encoding="utf-8").write(s)

OLD_PROFILE = ("工作機械商社で10年以上、自動車部品メーカー向けに工作機械・自動化設備・検査装置の技術提案からアフターサービスまでを"
               "担当してきた営業担当者。量産ラインの設備検討に立ち会ってきた経験をもとに、個人でこの図鑑を運営しています。")
NEW_PROFILE = ("工作機械に携わる人間です。現場で見てきた工作機械と製造工程を、初めての人にも分かり、"
               "知っている人も納得できる形で残すために、個人でこの図鑑を運営しています。")

# counts from the home page (the stats band) and from the generated folders
home = read("index.html")
def n(label):
    m = re.search(r'data-n="(\d+)">\d+</b><span>' + label, home)
    return int(m.group(1)) if m else 0
parts, ops, eq = n("部品"), n("工程"), n("設備")
guides = len([d for d in glob.glob("machine-tools/guide/*/") if os.path.exists(d + "index.html")])
terms = len([d for d in glob.glob("machine-tools/glossary/*/") if os.path.exists(d + "index.html")])

OLD_SITE = re.compile(r"製造工程図鑑は、自動車・舶用エンジン・データセンター向け非常用発電設備の部品が、[^<]*?いまの名前になりました。")
NEW_SITE = (f"製造工程図鑑は、部品がどんな工程と工作機械・検査機でつくられているかを、自作の図解で一つずつ説明する個人運営の図鑑です。"
            f"自動車・航空機と宇宙・建設機械と農業機械・鉄道車両・医療機器・ロボットと半導体製造装置・舶用エンジン・データセンター向け非常用発電・"
            f"機械要素と金型の9分野で、{parts}部品・{ops:,}工程・{eq}設備を収めています。"
            f"「工作機械図鑑」では18機種の構造と軸の動きを3Dで確かめられ、実務ハンドブックとガイド（{guides}ページ）では切削条件・精度・保全・自動化・商談まで、"
            f"現場で判断に使える目安の数字と計算ツールを、用語辞典（{terms}語）とあわせてまとめています。"
            f"2026年9月に「自動車製造工程図鑑」として公開し、2026年10月に分野を広げて、いまの名前になりました。")

OLD_HERO = "クルマ、船のエンジン、データセンターの非常用発電機。部品をつくる工程と、そこで働く工作機械・検査機を、ひとつずつ解き明かす図鑑。"
NEW_HERO = "クルマから航空機、建設機械、医療機器、船のエンジンまで。部品をつくる工程と、そこで働く工作機械・検査機を、ひとつずつ解き明かす図鑑。"

HIST_AT = "<h2 id=\"history\">更新履歴</h2><ul>"
HIST_ADS = "<li>2026年12月4日　AIのクローラーとAIアシスタントによる閲覧の許可を広げ、Cookieについての説明を追加</li>"
HIST_NAV = "<li>2026年12月4日　加工の条件から機種・仕様の範囲・台数を出す<a href=\"/machine-tools/guide/machine-selection/\">工作機械の選定ナビ</a>を追加</li>"
HIST_NEW = ("<li>2026年12月4日　図鑑の説明と運営者の紹介を改め、はめあい・ねじの下穴・表面粗さ・硬さの換算・そのほかの工作機械の"
            "ガイドと、はめあい・下穴の計算ツールを追加</li>")

WEBSITE_OLD = '"@type":"WebSite","@id":"https://ygms3208.github.io/#website","name":"製造工程図鑑",'
WEBSITE_NEW = ('"@type":"WebSite","@id":"https://ygms3208.github.io/#website","name":"製造工程図鑑",'
               f'"description":"部品の製造工程と、工作機械・検査機のしくみを図解で説明する図鑑。{parts}部品・{ops}工程・{eq}設備、'
               f'工作機械18機種、実務ハンドブックとガイド{guides}ページ、用語{terms}語。",')

# 2026-12-04: the old "no ads, no affiliate links" sentence goes; a short cookie note is added
OLD_INDEP = "<p>本サイトは所属する企業とは関係のない、個人のサイトです。特定の企業や製品を推奨・宣伝するものではなく、広告やアフィリエイトリンクも掲載していません。</p>"
NEW_INDEP = "<p>本サイトは所属する企業とは関係のない、個人のサイトです。特定の企業や製品を推奨するものではありません。</p>"
ADS_AT = '<h2 id="analytics">アクセス解析</h2>'
# third-party cookies: the privacy note ad programs ask for, written without announcing ads
ADS = ('<h2 id="cookie">Cookieについて</h2>'
       "<p>このサイトでは、Google などの第三者の配信事業者が Cookie を使い、このサイトやほかのサイトへの訪問に基づいた広告を表示することがあります。"
       "パーソナライズ広告は、各事業者の設定（Google の場合は<a href=\"https://myadcenter.google.com/\" rel=\"nofollow noopener\" target=\"_blank\">マイアド センター</a>）で無効にできます。"
       "Google による情報の使い方は<a href=\"https://policies.google.com/technologies/partner-sites?hl=ja\" rel=\"nofollow noopener\" target=\"_blank\">Google のポリシー</a>をご覧ください。</p>")

changed = 0
for p in glob.glob("**/*.html", recursive=True):
    if p.startswith(("tools/", "node_modules/")): continue
    s = read(p); t = s.replace(OLD_PROFILE, NEW_PROFILE)
    if '"description":"部品の製造工程と' not in t: t = t.replace(WEBSITE_OLD, WEBSITE_NEW)
    if p == "about/index.html":
        t = OLD_SITE.sub(NEW_SITE, t)
        if HIST_NEW not in t: t = t.replace(HIST_AT, HIST_AT + HIST_NEW, 1)
        assert OLD_INDEP in t or NEW_INDEP in t, "about page: independence paragraph not found"
        t = t.replace(OLD_INDEP, NEW_INDEP)
        if 'id="cookie"' not in t:
            assert ADS_AT in t; t = t.replace(ADS_AT, ADS + ADS_AT, 1)
        if HIST_ADS not in t: t = t.replace(HIST_AT, HIST_AT + HIST_ADS, 1)
        if HIST_NAV not in t: t = t.replace(HIST_AT, HIST_AT + HIST_NAV, 1)
        t = t.replace("製造工程図鑑（旧・自動車製造工程図鑑）の運営者（Machine Tool Scout）、編集方針",
                      "製造工程図鑑の説明（9分野の部品と工程、工作機械18機種、実務ハンドブック）、運営者（Machine Tool Scout、工作機械に携わる個人）、編集方針")
    if p == "index.html": t = t.replace(OLD_HERO, NEW_HERO)
    if t != s: write(p, t); changed += 1

left = [p for p in glob.glob("**/*.html", recursive=True) if not p.startswith("tools/") and "工作機械商社で10年" in read(p)]
assert not left, f"old profile still in {left[:3]}"
assert NEW_SITE in read("about/index.html"), "about page: site description not replaced"
assert NEW_HERO in read("index.html"), "home: hero text not replaced"
print(f"profile: {changed} pages (profile, site description: {parts} parts / {ops} ops / {eq} equipment / {guides} guides / {terms} terms)")
