#!/usr/bin/env python3
"""Turn a Google Search Console export into a to-do list for getting pages onto the first page of results.

How to get the input (once a month):
  Search Console → 検索パフォーマンス → 期間「過去3か月」→ 右上の「エクスポート」→「CSV をダウンロード」.
  The zip holds クエリ.csv (Queries.csv) and ページ.csv (Pages.csv). Put the zip or the CSVs in tools/gsc/ and run
    python3 tools/gsc_opportunities.py            (reads tools/gsc/*.zip or tools/gsc/*.csv)
  The result is tools/gsc-report.md. Rules: CLAUDE.md, section 3-2.

What it lists:
  1. あと一歩（掲載順位 4〜20、表示が多い）: the page that should answer the query, and what to do.
  2. クリックされない（順位は高いのにCTRが低い）: rewrite the title and description.
  3. 沈んでいるページ（表示はあるが順位 20 位より下）: deepen the page or merge it.
  4. 答えるページがない検索語: candidates for new pages (or a section on an existing one).
The site files are read to match each query to the page whose title, h1 and description cover it best."""
import csv, glob, html, io, os, re, sys, zipfile
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(SITE)
B = "https://ygms3208.github.io"
IN = sys.argv[1] if len(sys.argv) > 1 else "tools/gsc"

# expected CTR by position (typical organic curve, desktop+mobile); below half of this is "not clicked"
EXP = {1: .28, 2: .16, 3: .11, 4: .08, 5: .06, 6: .05, 7: .04, 8: .03, 9: .03, 10: .025}

def tables():
    out = {}
    srcs = []
    for z in glob.glob(os.path.join(IN, "*.zip")):
        with zipfile.ZipFile(z) as zf:
            for n in zf.namelist():
                if n.endswith(".csv"): srcs.append((n, zf.read(n).decode("utf-8-sig")))
    for c in glob.glob(os.path.join(IN, "*.csv")): srcs.append((c, open(c, encoding="utf-8-sig").read()))
    for name, text in srcs:
        rows = list(csv.reader(io.StringIO(text)))
        if not rows: continue
        h = [x.strip() for x in rows[0]]
        kind = "q" if any(k in h[0] for k in ("クエリ", "queries", "Queries", "Query")) else "p" if any(k in h[0] for k in ("ページ", "Pages", "Page")) else None
        if not kind: continue
        def num(x): return float(str(x).replace("%", "").replace(",", "") or 0)
        data = []
        for r in rows[1:]:
            if len(r) < 5: continue
            ctr = num(r[3]); ctr = ctr / 100 if ctr > 1 or "%" in r[3] else ctr
            data.append({"key": r[0], "clicks": num(r[1]), "imp": num(r[2]), "ctr": ctr, "pos": num(r[4])})
        out[kind] = data
    return out

def site_pages():
    pages = []
    for p in glob.glob("**/index.html", recursive=True):
        if p.startswith(("tools/", "node_modules/")): continue
        s = open(p, encoding="utf-8").read(); head = s[:s.find("</head>")]
        if "noindex" in head: continue
        t = re.search(r"<title>(.*?)</title>", head, re.S); d = re.search(r'name="description" content="([^"]*)"', head)
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
        hs = " ".join(re.findall(r"<h[23][^>]*>(.*?)</h[23]>", s))
        f = lambda x: html.unescape(re.sub(r"<[^>]+>", "", x or "")).lower()
        pages.append({"url": "/" + p[:-len("index.html")], "title": f(t.group(1) if t else ""), "h1": f(h1.group(1) if h1 else ""),
                      "desc": f(d.group(1) if d else ""), "heads": f(hs)})
    return pages

def match(q, pages):
    toks = [t for t in re.split(r"[\s　]+", q.lower()) if t]
    best, score = None, 0
    for pg in pages:
        sc = sum(3 * (t in pg["title"]) + 2 * (t in pg["h1"]) + (t in pg["desc"]) + (t in pg["heads"]) for t in toks)
        if sc > score: best, score = pg, sc
    return best, score / max(1, 7 * len(toks))

def main():
    T = tables()
    if not T:
        print(f"gsc: no export found in {IN}/ (see the comment at the top of this file)"); return
    pages = site_pages(); out = ["# Search Console からの改善リスト\n\n", f"入力：`{IN}`。`python3 tools/gsc_opportunities.py` で作り直す。\n"]
    q = T.get("q", [])
    near = sorted([r for r in q if 4 <= r["pos"] <= 20 and r["imp"] >= 20], key=lambda r: -r["imp"])[:40]
    out.append("\n## 1. あと一歩で1ページ目（順位 4〜20、表示が多い順）\n\n|検索語|表示|順位|答えるページ|すること|\n|---|---|---|---|---|\n")
    for r in near:
        pg, m = match(r["key"], pages)
        act = "タイトル・h1 の前の方にこの言葉を入れ、節（h2）を1つ足して答える。関連ページから内部リンクを2〜3本足す" if m >= .45 else "答える節がない。いちばん近いページに h2 で節を足すか、新しいページを検討"
        out.append(f"|{r['key']}|{int(r['imp'])}|{r['pos']:.1f}|{pg['url'] if pg else '—'}|{act}|\n")
    low = sorted([r for r in q if r["pos"] <= 10 and r["imp"] >= 30 and r["ctr"] < EXP.get(max(1, round(r["pos"])), .02) / 2], key=lambda r: -r["imp"])[:30]
    out.append("\n## 2. 表示されるのにクリックされない（順位10位以内、CTR が目安の半分未満）\n\n|検索語|表示|順位|CTR|ページ|すること|\n|---|---|---|---|---|---|\n")
    for r in low:
        pg, _ = match(r["key"], pages)
        out.append(f"|{r['key']}|{int(r['imp'])}|{r['pos']:.1f}|{r['ctr']*100:.1f}%|{pg['url'] if pg else '—'}|タイトルの頭に検索語、説明文の最初の60字に答え（数字・目安）を書く|\n")
    p = T.get("p", [])
    sunk = sorted([r for r in p if r["pos"] > 20 and r["imp"] >= 50], key=lambda r: -r["imp"])[:30]
    out.append("\n## 3. 沈んでいるページ（表示はあるが順位 20 位より下）\n\n|ページ|表示|順位|すること|\n|---|---|---|---|\n")
    for r in sunk:
        out.append(f"|{r['key'].replace(B, '')}|{int(r['imp'])}|{r['pos']:.1f}|数字・比較表・図を足して深くする。似たページがあればまとめる|\n")
    gaps = []
    for r in q:
        if r["imp"] < 10: continue
        pg, m = match(r["key"], pages)
        if m < .25: gaps.append(r)
    out.append("\n## 4. 答えるページがない検索語（新しいページ・節の候補）\n\n|検索語|表示|順位|\n|---|---|---|\n")
    for r in sorted(gaps, key=lambda r: -r["imp"])[:40]:
        out.append(f"|{r['key']}|{int(r['imp'])}|{r['pos']:.1f}|\n")
    tot_c = sum(r["clicks"] for r in q); tot_i = sum(r["imp"] for r in q)
    out.insert(2, f"\n検索語 {len(q)}、ページ {len(p)}。合計 クリック {int(tot_c)}・表示 {int(tot_i)}。\n")
    open("tools/gsc-report.md", "w", encoding="utf-8").write("".join(out))
    print(f"gsc: {len(near)} near the first page, {len(low)} not clicked, {len(sunk)} sunk pages, {len(gaps)} queries with no page -> tools/gsc-report.md")

main()
