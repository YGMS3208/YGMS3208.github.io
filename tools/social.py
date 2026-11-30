"""Official X account: footer link, twitter:site, JSON-LD sameAs, and a note on the about page.
Change HANDLE here only; the share button's via= lives in atlas.js (SOCIAL_X)."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
HANDLE = "kotei_zukan"
URL = f"https://x.com/{HANDLE}"
FOOT_OLD = '<a href="/about/">この図鑑について</a><a href="/search/">検索</a></div></nav>'   # footer, ABOUT column
FOOT_NEW = f'<a href="/about/">この図鑑について</a><a href="/search/">検索</a><a href="{URL}" rel="me noopener" target="_blank">X（@{HANDLE}）</a></div></nav>'
SAME_OLD = '"sameAs":["https://github.com/YGMS3208"]'
SAME_NEW = f'"sameAs":["https://github.com/YGMS3208","{URL}"]'
ABOUT_OLD = 'アフィリエイトリンクも掲載していません。</p>'
ABOUT_NEW = ABOUT_OLD + (f'<p>更新のお知らせと「今日の1語」は、X（<a href="{URL}" rel="me noopener" target="_blank">@{HANDLE}</a>）で配信しています。'
                         'ページ末尾の「ポスト」から共有すると、このアカウントが付きます。</p>')
n = {"foot": 0, "same": 0, "card": 0}
for p in ROOT.rglob("*.html"):
    if "tools" in p.relative_to(ROOT).parts: continue
    s = o = p.read_text(encoding="utf-8")
    if FOOT_OLD in s: s = s.replace(FOOT_OLD, FOOT_NEW, 1); n["foot"] += 1
    if SAME_OLD in s: s = s.replace(SAME_OLD, SAME_NEW); n["same"] += 1
    if 'name="twitter:site"' not in s:
        s, k = re.subn(r'(<meta name="twitter:card"[^>]*>)', r'\1<meta name="twitter:site" content="@' + HANDLE + '">', s, count=1); n["card"] += k
    if p == ROOT / "about" / "index.html":
        assert ABOUT_OLD in s; s = s.replace(ABOUT_OLD, ABOUT_NEW, 1)
    if s != o: p.write_text(s, encoding="utf-8")
llms = ROOT / "llms.txt"
t = llms.read_text(encoding="utf-8")
if URL not in t:
    llms.write_text(t.rstrip("\n") + f"\n\n## SNS\n\n- [X（@{HANDLE}）]({URL}): 更新のお知らせと「今日の1語」\n", encoding="utf-8")
print("social:", n)
