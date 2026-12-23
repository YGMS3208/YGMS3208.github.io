#!/usr/bin/env python3
"""Search: the steps that help pages rank, applied to the whole generated site (runs before seo.py).
1. One page per topic: when a glossary entry has the same subject as a full page (ボールねじ, タレット …),
   the glossary page stays for readers but is kept out of search (noindex,follow, out of the sitemap) and points to the full page,
   so the two do not compete for the same search.
2. Glossary pages show how each term is used on the site: under "…が出てくるページ", one sentence from each page.
   Unique text for "〇〇とは" searches and a reason to follow the links.
3. Question-and-answer blocks (details.qa) are also given as FAQPage structured data.
4. Page speed: app.js loads after the first paint, the font stylesheet never blocks it, and a doubled </main> is closed once.
Rules: CLAUDE.md, section 3-2 (SEO)."""
import glob, html, json, os, re
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(SITE)
B = "https://ygms3208.github.io"
GL = "/machine-tools/glossary/"

def read(p): return open(p, encoding="utf-8").read()
def write(p, s): open(p, "w", encoding="utf-8").write(s)
def url_of(p): return "/" + p[:-len("index.html")]
def plain(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()
def indexable(s): return not re.search(r'<meta name="robots" content="[^"]*noindex', s[:s.find("</head>")])

files = [p for p in glob.glob("**/index.html", recursive=True) if not p.startswith(("tools/", "node_modules/"))]
cache = {p: read(p) for p in files}
changed = set()

# ---- 4. speed and markup ----
# "lf": long lists may fold on phones (atlas.css). Set before the first paint so nothing jumps; removed again if the script cannot load.
LOADER = ('<script>(function(){var h=document.documentElement;h.classList.add("lf");function go(){var s=document.createElement("script");s.src="__SRC__";s.onerror=function(){h.classList.remove("lf")};document.head.appendChild(s)}'
          'function later(){requestAnimationFrame(function(){setTimeout(go,0)})}'
          'if(document.readyState==="loading")addEventListener("DOMContentLoaded",later);else later()})()</script>')
# (a preload of the heading font was tried and removed: it took bandwidth from the CSS and made the first paint later)
PRE = ""
for p, s0 in cache.items():
    s = s0.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + PRE, 1) if PRE and PRE not in s0 else s0
    t = re.sub(r'(?<!<noscript>)<link rel="stylesheet" href="(/assets/fonts\.[0-9a-f]+\.css)">', "", s, count=1) if 'rel="preload" href="/assets/fonts.' in s else s
    t = t.replace("</main></main>", "</main>")
    # app.js after the first paint: on slow phones its start-up work otherwise runs before anything is drawn
    t = re.sub(r'<script src="(/assets/app\.[0-9a-f]+\.js)" defer></script>', lambda mm: LOADER.replace("__SRC__", mm.group(1)), t, count=1)
    if t != s0: cache[p] = t; changed.add(p)

# ---- 1. one page per topic ----
def subject(s):
    m = re.search(r"<title>(.*?)</title>", s, re.S)
    return re.split(r"とは|｜|：", html.unescape(m.group(1)))[0].strip() if m else None
owner = {}
for p, s in cache.items():
    if p.startswith("machine-tools/glossary/") or not indexable(s): continue
    k = subject(s)
    if k: owner.setdefault(k, url_of(p))
dups = {}
for p, s in cache.items():
    if not re.match(r"machine-tools/glossary/[^/]+/index\.html$", p) or not indexable(s): continue
    k = subject(s)
    if k in owner:
        main = owner[k]; dups[url_of(p)] = main
        s = s.replace('<meta name="robots" content="index,follow,max-image-preview:large">', '<meta name="robots" content="noindex,follow">', 1)
        s = s.replace("</head>", f"<!-- seo: topic covered by {main} -->\n</head>", 1)
        if f'href="{main}"' not in s[s.find("<main"):]:
            s = s.replace('<h2>関連する用語</h2>', f'<p><a class="lnk" href="{main}">{html.escape(k)}をもっと詳しく（図解のページへ）</a></p><h2>関連する用語</h2>', 1)
        cache[p] = s; changed.add(p)
if dups:
    sm = read("sitemap-machine-tools.xml")
    for u in dups: sm = re.sub(rf"<url><loc>{re.escape(B + u)}</loc>.*?</url>\n?", "", sm)
    write("sitemap-machine-tools.xml", sm)

# ---- 2. glossary: one sentence from each page that uses the term ----
def sentence(s, tid):
    i = s.find(f'data-t="{tid}"')
    if i < 0: return None
    a = max(s.rfind(x, 0, i) for x in ("<p", "<li", "<td", "<dd"))
    tag = s[a + 1:a + 3].strip(">")
    b = s.find(f"</{tag}", i)
    if a < 0 or b < 0: return None
    text = re.sub(r"^\d+\s*", "", plain(re.sub(r'<span class="no">.*?</span>', "", s[a:b]))); term = plain(s[i:s.find("</a>", i)].split(">", 1)[-1])
    for sen in re.split(r"(?<=。)", text):
        if term and term in sen and 18 <= len(sen) <= 140: return sen.strip()
    return text[:110] + "…" if term in text and len(text) > 18 else None
n_snip = 0
for p, s in cache.items():
    m = re.match(r"machine-tools/glossary/([^/]+)/index\.html$", p)
    if not m or 'class="tocc"' not in s or 'class="tsnip"' in s: continue
    tid = m.group(1)
    def add(mm):
        global n_snip
        u = mm.group(1); f = u.lstrip("/") + "index.html"
        sen = sentence(cache[f], tid) if f in cache else None
        if not sen: return mm.group(0)
        n_snip += 1
        return f'<li><a href="{u}">{mm.group(2)}</a><span class="tsnip">{html.escape(sen)}</span></li>'
    block = s[s.index('<ul class="tocc">'):s.index("</ul>", s.index('<ul class="tocc">'))]
    k = [0]
    def limited(mm):
        k[0] += 1
        return add(mm) if k[0] <= 8 else mm.group(0)
    nb = re.sub(r'<li><a href="([^"]+)">([^<]+)</a></li>', limited, block)
    if nb != block: cache[p] = s.replace(block, nb, 1); changed.add(p)

# ---- 5. descriptions under 50 characters: finish them with what the title promises ----
n_desc = 0
for p, s in cache.items():
    if not indexable(s): continue
    m = re.search(r'<meta name="description" content="([^"]*)"', s)
    t = re.search(r"<title>(.*?)</title>", s, re.S)
    if not m or not t or len(html.unescape(m.group(1))) >= 50: continue
    parts = html.unescape(t.group(1)).split("｜")
    what = parts[1] if len(parts) > 2 else ""
    if not what: continue
    old = m.group(1)
    new = html.unescape(old).rstrip("。") + "。" + (parts[0].replace("とは", "") + "の" if not what.startswith(parts[0][:2]) else "") + what + "を図で解説。"
    new = html.escape(new, quote=True)
    s = s.replace(f'content="{old}"', f'content="{new}"')
    cache[p] = s; changed.add(p); n_desc += 1

# ---- 3. FAQPage for question-and-answer blocks ----
n_faq = 0
for p, s in cache.items():
    if not indexable(s) or "FAQPage" in s: continue
    qs = re.findall(r'<details class="qa"><summary>(.*?)</summary><div class="qb">(.*?)</div></details>', s, re.S)
    if len(qs) < 2: continue
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "url": B + url_of(p),
          "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in qs[:20]]}
    cache[p] = s.replace("</head>", '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(",", ":")) + "</script>\n</head>", 1)
    changed.add(p); n_faq += 1

for p in changed: write(p, cache[p])
print(f"seo boost: {len(changed)} pages; one page per topic: {len(dups)} glossary entries point to the full page; "
      f"{n_snip} usage sentences on glossary pages; FAQPage on {n_faq} pages; {n_desc} short descriptions finished")
