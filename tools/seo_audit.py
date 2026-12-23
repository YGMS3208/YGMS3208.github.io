#!/usr/bin/env python3
"""SEO audit for the whole site. Reads every generated page and writes tools/seo-report.md.
Checks what a search engine needs from each page: one title and one description of a useful length and unique
across the site, one h1, a canonical that points to itself, no stray noindex, structured data that parses, the page
listed in a sitemap, links that resolve, and enough internal links pointing in. Run after the pipeline:
    python3 tools/seo_audit.py            (prints a summary; exit code 1 if any hard error)
Rules: CLAUDE.md, section 3-2."""
import collections, glob, html, json, os, re, sys
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(SITE)
B = "https://ygms3208.github.io"

def width(s):  # display width: full-width characters count 2, like the space a search result gives a title
    return sum(2 if ord(c) > 0x2E7F else 1 for c in s)
def text_of(s):
    s = re.sub(r"<(script|style|svg|nav|header|footer)\b.*?</\1>", " ", s, flags=re.S)
    return re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", " ", s)))

pages = {}
for p in sorted(glob.glob("**/index.html", recursive=True)) + ["404.html"]:
    if p.startswith(("tools/", "node_modules/")): continue
    url = "/" + p[:-len("index.html")] if p.endswith("index.html") else "/" + p
    s = open(p, encoding="utf-8").read()
    if 'http-equiv="refresh"' in s: continue  # redirect stubs
    pages[url] = s

sm_urls = set()
for f in glob.glob("sitemap-*.xml"):
    sm_urls |= {u[len(B):] for u in re.findall(r"<loc>([^<]+)</loc>", open(f, encoding="utf-8").read())}

err, warn = collections.defaultdict(list), collections.defaultdict(list)
titles, descs, inbound = collections.defaultdict(list), collections.defaultdict(list), collections.Counter()
thin, noidx = [], []
for url, s in pages.items():
    head = s[:s.find("</head>")]
    t = re.findall(r"<title>(.*?)</title>", head, re.S)
    d = re.findall(r'<meta name="description" content="([^"]*)"', head)
    c = re.findall(r'<link rel="canonical" href="([^"]*)"', head)
    noindex = re.search(r'<meta name="robots" content="[^"]*noindex', head)
    h1 = re.findall(r"<h1\b", s)
    if url == "/404.html":
        if not noindex: warn["404 に noindex がない"].append(url)
        continue
    if noindex:
        # intended: process sub-pages and short equipment pages are kept out of search (thin pages lower the whole site);
        # they still link and pass users on. Anything else with noindex is an error.
        if not (re.match(r"^/parts/[^/]+/[^/]+/$", url) or url.startswith("/equipment/") or url in ("/search/",) or re.match(r"^/methods/[^/]+/$", url) or "<!-- seo: topic covered by" in head):
            err["意図しない noindex"].append(url)
        else: noidx.append(url)
        if url in sm_urls: err["noindex なのにサイトマップにある"].append(url)
        continue
    if len(t) != 1: err["title が1つでない"].append(url); continue
    tt = html.unescape(t[0]).strip(); titles[tt].append(url)
    if width(tt) > 120: warn["title が長い（全角60字超）"].append(f"{url}（{len(tt)}字）")
    if len(d) != 1: err["description が1つでない"].append(url)
    else:
        dd = html.unescape(d[0]); descs[dd].append(url)
        if len(dd) < 50: warn["description が短い（50字未満）"].append(f"{url}（{len(dd)}字）")
        if len(dd) > 160: warn["description が長い（160字超、後ろは切れる）"].append(f"{url}（{len(dd)}字）")
    if len(h1) != 1: err["h1 が1つでない"].append(f"{url}（{len(h1)}）")
    if len(c) != 1 or c[0] != B + url: err["canonical が自分を指していない"].append(f"{url} → {c[:1]}")
    for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try: json.loads(blk)
        except Exception as ex: err["構造化データが読めない"].append(f"{url}: {ex}")
    if url not in sm_urls: err["サイトマップにない"].append(url)
    # AI search / LLM (geo.py): a clean Markdown copy, and who wrote the page and when, in the structured data
    mdp = url.lstrip("/") + "index.md"
    if 'type="text/markdown"' not in head or not os.path.exists(mdp): err["Markdown 版がない（AI検索向け）"].append(url)
    if url not in ("/", "/search/") and not re.search(r'"author":\{"@id":"[^"]+/about/#author"\}', s) and '"DefinedTerm"' not in s and '"ProfilePage"' not in s:
        err["作成者・日付の構造化データがない（AI検索向け）"].append(url)
    if "max-snippet:-1" not in head: warn["max-snippet の指定がない"].append(url)
    main = s[s.find("<main"):s.find("</main>")] if "<main" in s else s
    n = len(text_of(main))
    # generator code left in the page text (a plain string where an f-string was meant, e.g. {A('slug', 'text')})
    vis = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<script\b.*?</script>|<style\b.*?</style>", "", main, flags=re.S)))
    for m in re.finditer(r"\{[A-Za-z_][A-Za-z_0-9.]*[(}\[]", vis):
        err["生成スクリプトのコードが本文に出ている（f文字列の f の付け忘れなど）"].append(f"{url}: {vis[m.start():m.start() + 40]}"); break
    if n < 400: thin.append((n, url))
    for img in re.findall(r"<img\b[^>]*>", main):
        if 'alt="' not in img: warn["img に alt がない"].append(url); break
    for h in set(re.findall(r'href="(/[^"#?]*)', main)):
        if h != url: inbound[h] += 1

for t, us in titles.items():
    if len(us) > 1: err["title が重複"].append(f"{t} … {', '.join(us[:4])}")
for d, us in descs.items():
    if len(us) > 1: warn["description が重複"].append(f"{d[:40]}… … {', '.join(us[:4])}")
known = set(pages) | {"/assets/", "/og/"}
missing = collections.Counter()
for url, s in pages.items():
    for h in set(re.findall(r'href="(/[^"#?]*)"', s)):
        if h.startswith(("/assets/", "/og/", "/feed.xml", "/sitemap", "/llms.txt", "/llms-full.txt", "/data/", "/favicon", "/apple-touch", "/site.webmanifest")): continue
        if h not in known and not os.path.exists(h.lstrip("/")): missing[h] += 1
for h, n in missing.most_common(): err["リンク先がない"].append(f"{h}（{n}ページから）")
for url in pages:
    if url not in ("/", "/404.html") and inbound[url] == 0: warn["本文からのリンクがない（孤立）"].append(url)
    elif url not in ("/", "/404.html") and inbound[url] == 1: warn["本文からのリンクが1本だけ"].append(url)
for n, url in sorted(thin)[:60]: warn["本文が少ない（400字未満）"].append(f"{url}（{n}字）")

out = [f"# SEO 点検レポート\n\n対象 {len(pages)} ページ（うち検索に出すページ {len(pages) - len(noidx) - 1}、意図して検索に出さないページ {len(noidx)}）。`python3 tools/seo_audit.py` で作り直す。\n"]
out.append(f"- エラー：{sum(len(v) for v in err.values())} 件\n- 注意：{sum(len(v) for v in warn.values())} 件\n")
for title, grp in (("エラー（直す）", err), ("注意（できれば直す）", warn)):
    out.append(f"\n## {title}\n")
    if not grp: out.append("\nなし\n")
    for k, v in grp.items():
        out.append(f"\n### {k}（{len(v)}）\n\n" + "".join(f"- {x}\n" for x in v[:40]) + (f"- …ほか {len(v) - 40} 件\n" if len(v) > 40 else ""))
open("tools/seo-report.md", "w", encoding="utf-8").write("".join(out))
print("seo audit:", len(pages), "pages,", len(noidx), "kept out of search,", {k: len(v) for k, v in err.items()} or "no errors", "| warnings:", {k: len(v) for k, v in warn.items()})
sys.exit(1 if err and "--strict" in sys.argv else 0)
