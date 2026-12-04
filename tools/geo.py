#!/usr/bin/env python3
"""AI search and LLM readiness (AIO / GEO / LLMO). Runs twice: "geo.py pre" before seo.py (visible text on the about page), "geo.py" after seo.py (dates are final).

What AI answer engines need from a page, and what this step provides:
  1. permission to read     robots.txt: search engines, AI search and the major AI vendors' crawlers (OpenAI, Anthropic,
                            Google, Apple, Perplexity, Microsoft) may read everything; crawlers of unclear purpose stay out.
                            Every indexable page says max-snippet:-1 (an answer may quote as much as it needs).
  2. clean text             a Markdown copy of every indexable page next to its HTML (/path/index.md), linked from the page
                            (<link rel="alternate" type="text/markdown">): no menus, figures or scripts, tables kept as tables.
  3. who says it and when   one Article (TechArticle) per page in the structured data: headline, description, author and
                            publisher (the operator's profile), published and updated dates, licence, language.
  4. terms as entities      the glossary as a DefinedTermSet, each term page pointing to it.
  5. facts as data          /data/atlas.json: every part with its industry system, material and operations (equipment and
                            inspection for each), described as a Dataset on the process map page.
  6. a map for LLMs         llms.txt gets an "AI and LLM" section; llms-full.txt holds the Markdown of every indexable page.
  7. how to cite            the about page says how to cite a page and how AI may use the content.
Rules: CLAUDE.md, section 3-3."""
import glob, html, json, os, re
from html.parser import HTMLParser
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(SITE)
B = "https://ygms3208.github.io"
LICENSE = "https://creativecommons.org/licenses/by-nc/4.0/"
AUTHOR = {"@id": B + "/about/#author"}

def read(p): return open(p, encoding="utf-8").read()
def write(p, s): open(p, "w", encoding="utf-8").write(s)
def head_of(s): return s[:s.find("</head>")]
def indexable(s): return not re.search(r'<meta name="robots" content="[^"]*noindex', head_of(s))
def url_of(p): return "/" + p[:-len("index.html")]
def unesc(s): return html.unescape(s)

import sys
if sys.argv[1:] == ["pre"]:
    # visible text goes in before seo.py, so the update date of the about page changes only when this text changes
    # ---------------------------------------------------------------- about page: how to cite, how AI may use it
    ap = "about/index.html"
    s = read(ap)
    s = re.sub(r'<section class="sec tight" id="ai">.*?</section>', "", s, flags=re.S)
    cite = ('<section class="sec tight" id="ai"><div class="wrap"><article class="prose"><h2>引用とAIでの利用</h2>'
            '<p>この図鑑の文章と図解は <a href="https://creativecommons.org/licenses/by-nc/4.0/deed.ja">CC BY-NC 4.0</a> で公開しています。出典を書けば、非営利の範囲で引用・転載できます。</p>'
            '<ul><li><b>引用の書き方</b>：製造工程図鑑「ページ名」（URL、更新日）。例：製造工程図鑑「テーパの呼び方と旋回角」（https://ygms3208.github.io/machine-tools/guide/taper-angles/）</li>'
            '<li><b>数値の扱い</b>：判定値や条件は目安です。使うときは「目安」と添え、メーカーの推奨値・規格の本文・試し加工の結果を優先してください。</li>'
            '<li><b>AIでの利用</b>：検索エンジン、AI検索、AIの開発元のクローラーによる閲覧・回答・学習と、AIアシスタントが人の依頼でページを読むことを歓迎します（robots.txt で Google-Extended を含めて許可しています）。回答に使うときは出典のページを示してください。</li>'
            '<li><b>機械が読みやすい形</b>：<a href="/llms.txt">llms.txt</a>（案内）、<a href="/llms-full.txt">llms-full.txt</a>（全文）、各ページの Markdown（URLの末尾に index.md）、<a href="/data/atlas.json">部品と製造工程のデータ（JSON）</a>。</li>'
            '<li><b>誤りを見つけたら</b>：<a href="https://x.com/kotei_zukan">X（@kotei_zukan）</a>か GitHub でお知らせください。直したページは更新日が変わります。</li></ul>'
            '</article></div></section>')
    mf = s.rfind('<div class="wrap mfoot">'); end = s.find("</main>")
    at = mf if 0 <= mf < end else end
    s = s[:at] + cite + s[at:]
    write(ap, s)
    print("geo pre: about page (citation and AI use)")
    sys.exit(0)

# ---------------------------------------------------------------- 1. robots.txt
ROBOTS = """# 製造工程図鑑 — クローラーの方針
# 検索エンジン、AI検索、AIアシスタントが人の依頼でページを読むこと、AIの学習のいずれも歓迎します。
# Google-Extended（Gemini と回答への利用）も許可しています。
# 文章と図解の利用条件は CC BY-NC 4.0（出典を明記）です。サーバーに過大な負荷をかける収集用クローラーだけお断りしています。
# AI向けの案内: https://ygms3208.github.io/llms.txt （全文は /llms-full.txt、各ページの Markdown は /<ページ>/index.md）

{allow}

{deny}

User-agent: *
Allow: /

Sitemap: https://ygms3208.github.io/sitemap.xml
"""
# search engines, AI search, AI assistants fetching a page for a person, and AI training (decided by the operator, 2026-12)
ALLOW_BOTS = ["Googlebot", "Google-Extended", "GoogleOther", "Google-CloudVertexBot", "Google-NotebookLM", "Google-Agent", "Gemini-Deep-Research",
              "Bingbot", "MicrosoftPreview",
              "GPTBot", "OAI-SearchBot", "ChatGPT-User",
              "ClaudeBot", "Claude-SearchBot", "Claude-User", "anthropic-ai",
              "Applebot", "Applebot-Extended", "PerplexityBot", "Perplexity-User", "DuckAssistBot",
              "Amazonbot", "Amzn-User", "meta-externalagent", "Meta-ExternalAgent", "meta-externalfetcher", "Meta-ExternalFetcher", "FacebookBot",
              "MistralAI-User", "cohere-ai", "cohere-training-data-crawler", "CCBot", "AI2Bot", "YouBot", "PanguBot"]
# bulk scrapers that ignore crawl limits or resell data
DENY_BOTS = ["Bytespider", "Diffbot", "Omgilibot", "Timpibot", "ImagesiftBot"]
write("robots.txt", ROBOTS.format(allow="\n\n".join(f"User-agent: {b}\nAllow: /" for b in ALLOW_BOTS),
                                  deny="\n\n".join(f"User-agent: {b}\nDisallow: /" for b in DENY_BOTS)))

# ---------------------------------------------------------------- 2. HTML -> Markdown
VOID = {"br", "hr", "img", "input", "meta", "link", "source", "wbr", "col", "area", "base", "embed", "param", "track"}
SKIP = {"script", "style", "svg", "noscript", "button", "form", "input", "select", "textarea", "template", "nav", "canvas", "iframe", "header", "footer"}
SKIPCLS = re.compile(r"\b(track|share|pn-|toc|arrows|crumbs|m3d|tdbtn|steps|next|mfoot|sr-skip|ghost-nav|hstats)\b")
BLOCK = {"p", "div", "section", "article", "main", "ul", "ol", "li", "table", "thead", "tbody", "tfoot", "tr", "th", "td", "h1", "h2", "h3",
         "h4", "h5", "h6", "details", "summary", "figure", "figcaption", "dl", "dt", "dd", "blockquote", "aside", "pre"}

class Node:
    __slots__ = ("tag", "attrs", "kids", "parent")
    def __init__(s, tag, attrs, parent): s.tag, s.attrs, s.kids, s.parent = tag, dict(attrs), [], parent

class Tree(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.root = Node("root", [], None); s.cur = s.root
    def handle_starttag(s, tag, attrs):
        n = Node(tag, attrs, s.cur); s.cur.kids.append(n)
        if tag not in VOID: s.cur = n
    def handle_startendtag(s, tag, attrs): s.cur.kids.append(Node(tag, attrs, s.cur))
    def handle_endtag(s, tag):
        n = s.cur
        while n is not s.root and n.tag != tag: n = n.parent
        if n is not s.root: s.cur = n.parent
    def handle_data(s, d): s.cur.kids.append(d)

def _skip(n):
    if n.tag in SKIP: return True
    if n.attrs.get("aria-hidden") == "true" or n.attrs.get("hidden") is not None: return True
    if n.attrs.get("lang") == "en" and "eyebrow" in (n.attrs.get("class") or ""): return True
    return bool(SKIPCLS.search(n.attrs.get("class") or ""))

def inline(n):
    if isinstance(n, str): return re.sub(r"\s+", " ", n)
    if _skip(n): return ""
    if n.tag == "br": return " "
    if n.tag == "img": return ""
    inner = "".join(inline(k) for k in n.kids)
    if n.tag == "a":
        href, t = n.attrs.get("href") or "", inner.strip()
        if not t: return ""
        if "gl" in (n.attrs.get("class") or "").split() or href.startswith("#") or not href: return t
        if href.startswith("/"): href = B + href
        return f"[{t}]({href})"
    if n.tag in ("b", "strong"): return f"**{inner.strip()}**" if inner.strip() else ""
    if n.tag == "code": return f"`{inner.strip()}`"
    if n.tag == "sub": return inner
    if n.tag == "sup": return "^" + inner
    return inner

def cell(n): return re.sub(r"\s+", " ", block(n).replace("\n", " ")).strip().replace("|", "／")

def table(n):
    rows = []
    def walk(x):
        for k in x.kids:
            if isinstance(k, Node):
                if k.tag == "tr": rows.append([cell(c) for c in k.kids if isinstance(c, Node) and c.tag in ("th", "td")])
                elif not _skip(k): walk(k)
    walk(n)
    rows = [r for r in rows if any(r)]
    if not rows: return ""
    w = max(len(r) for r in rows); rows = [r + [""] * (w - len(r)) for r in rows]
    out = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * w] + ["| " + " | ".join(r) + " |" for r in rows[1:]]
    return "\n\n" + "\n".join(out) + "\n\n"

def block(n):
    if isinstance(n, str): return re.sub(r"\s+", " ", n)
    if _skip(n): return ""
    t = n.tag; cls = n.attrs.get("class") or ""
    if t in ("h1", "h2", "h3", "h4", "h5", "h6"):
        txt = n.attrs.get("aria-label") or "".join(inline(k) for k in n.kids)
        txt = re.sub(r"\s+", " ", txt).strip()
        return f"\n\n{'#' * int(t[1])} {txt}\n\n" if txt else ""
    if t == "table": return table(n)
    if t in ("ul", "ol"):
        items, i = [], 0
        for k in n.kids:
            if isinstance(k, Node) and k.tag == "li" and not _skip(k):
                i += 1; body = re.sub(r"\n{2,}", "\n", block_kids(k)).strip().replace("\n", "\n   ")
                if body: items.append(("1. " if t == "ol" else "- ") + body if t != "ol" else f"{i}. {body}")
        return "\n\n" + "\n".join(items) + "\n\n" if items else ""
    if t == "details":
        q = next((k for k in n.kids if isinstance(k, Node) and k.tag == "summary"), None)
        qs = re.sub(r"\s+", " ", "".join(inline(k) for k in q.kids)).strip() if q else ""
        rest = "".join(block(k) for k in n.kids if k is not q)
        return f"\n\n**Q. {qs}**\n\n{rest.strip()}\n\n"
    if t == "figure":
        cap = next((k for k in n.kids if isinstance(k, Node) and k.tag == "figcaption"), None)
        c = re.sub(r"\s+", " ", "".join(inline(k) for k in cap.kids)).strip() if cap else ""
        lab = "calc" in cls or "lab" in cls
        return f"\n\n（図：{c}）\n\n" if c and not lab else ("\n\n（計算ツール：ページ上で値を入れて試せます）\n\n" if "calc" in cls else (f"\n\n（図：{c}）\n\n" if c else ""))
    if "calc" in cls.split() and not n.kids: return "\n\n（計算ツール：ページ上で値を入れて試せます）\n\n"
    if t == "article" and "opx" in cls.split():
        no = next((x for x in leaves(next((k for k in n.kids if isinstance(k, Node) and "no" in (k.attrs.get("class") or "").split()), Node("x", [], None)))), "")
        bd = next((k for k in n.kids if isinstance(k, Node) and "bd" in (k.attrs.get("class") or "").split()), n)
        h3 = []; chip = []
        def find(x):
            for k in x.kids:
                if isinstance(k, Node):
                    if k.tag == "h3": h3.append(" ".join(leaves(k)))
                    elif "kchip" in (k.attrs.get("class") or ""): chip.append(" ".join(leaves(k)))
                    else: find(k)
        find(bd)
        rest = "".join(block(k) for k in bd.kids if isinstance(k, Node) and k.tag in ("p", "dl"))
        return f"\n\n### OP{no} {h3[0] if h3 else ''}" + (f"（{chip[0]}）" if chip else "") + "\n\n" + rest.strip() + "\n\n"
    if t == "div" and ({"specs", "stats"} & set(cls.split())):
        out = []
        for k in n.kids:
            if isinstance(k, Node):
                lv = leaves(k)
                if lv: out.append(f"- {lv[-1]}：{' '.join(lv[:-1])}" if len(lv) > 1 and re.fullmatch(r"[\d,.]+", lv[0]) else "- " + " ".join(lv))
        return "\n\n" + "\n".join(out) + "\n\n" if out else ""
    if t == "dl":
        out = []
        for k in n.kids:
            if not isinstance(k, Node): continue
            for x in ([k] if k.tag in ("dt", "dd") else [y for y in k.kids if isinstance(y, Node)]):
                v = re.sub(r"\s+", " ", "".join(inline(z) for z in x.kids)).strip()
                if not v: continue
                if x.tag == "dt": out.append(f"- **{v}**：")
                elif out and out[-1].endswith("："): out[-1] += v
                else: out.append(f"- {v}")
        return "\n\n" + "\n".join(out) + "\n\n" if out else ""
    if "eq" in cls.split():
        lines = []
        for k in n.kids:
            if isinstance(k, Node) and k.tag == "span":
                note = next((z for z in k.kids if isinstance(z, Node) and z.tag == "small"), None)
                main_ = re.sub(r"\s+", " ", "".join(inline(z) for z in k.kids if z is not note)).strip()
                nt = re.sub(r"\s+", " ", "".join(inline(z) for z in note.kids)).strip() if note else ""
                lines.append(f"- {main_}" + (f"（{nt}）" if nt else ""))
        return "\n\n" + "\n".join(lines) + "\n\n" if lines else ""
    if t == "blockquote": return "\n\n> " + block_kids(n).strip().replace("\n", "\n> ") + "\n\n"
    if t == "a" and ("card" in cls or cls.startswith("li") or " li" in cls):
        txt = " ".join(x for x in leaves(n) if x); href = n.attrs.get("href", "")
        if href.startswith("/"): href = B + href
        return f"\n\n- [{txt}]({href})\n\n" if txt else ""
    if t in BLOCK: return "\n\n" + block_kids(n) + "\n\n"
    return inline(n)

def leaves(n):
    if isinstance(n, str):
        t = re.sub(r"\s+", " ", n).strip(); return [t] if t else []
    if _skip(n) or n.tag == "figure": return []
    out = []
    for k in n.kids: out += leaves(k)
    return out

def block_kids(n):
    out, run = [], []
    for k in n.kids:
        if isinstance(k, Node) and (k.tag in BLOCK or k.tag == "a" and re.search(r"\b(card|li)\b", k.attrs.get("class") or "")):
            if run: out.append("".join(run)); run = []
            out.append(block(k))
        else: run.append(inline(k) if isinstance(k, Node) else re.sub(r"\s+", " ", k))
    if run: out.append("".join(run))
    return "".join(out)

def tidy(md):
    md = re.sub(r"[ \t]+\n", "\n", md); md = re.sub(r"\n[ \t]+(?=[^ \t-]|\d)", "\n", md)
    md = re.sub(r"(\n- \[[^\n]*\]\([^\n]*\))\n\n(?=- \[)", r"\1\n", md)       # consecutive card links -> one list
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip() + "\n"

def to_md(s):
    m = re.search(r"<main\b.*?</main>", s, re.S)
    if not m: return ""
    t = Tree(); t.feed(m.group(0))
    return tidy(block_kids(t.root))

# ---------------------------------------------------------------- 3. structured data helpers
def ld_nodes(s):
    out = []
    for l in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try: d = json.loads(l)
        except ValueError: continue
        g = d.get("@graph", [d]) if isinstance(d, dict) else d
        out += [x for x in g if isinstance(x, dict)]
    return out
def types(nodes):
    t = set()
    for x in nodes:
        v = x.get("@type"); t |= set(v) if isinstance(v, list) else {v}
    return t

ARTICLE_TYPES = {"Article", "TechArticle", "BlogPosting", "NewsArticle", "ScholarlyArticle"}
def article_kind(url):
    if url.startswith(("/machine-tools/", "/parts/", "/methods/", "/equipment/", "/powertrain/")) and "/glossary/" not in url: return "TechArticle"
    return "Article"

def dates(s, nodes):
    pub = re.search(r'公開 <time datetime="([0-9-]+)"', s); upd = re.search(r'更新 <time datetime="([0-9-]+)"', s)
    dm = next((x.get("dateModified") for x in nodes if x.get("dateModified")), None)
    dp = next((x.get("datePublished") for x in nodes if x.get("datePublished")), None)
    p = (pub.group(1) if pub else None) or dp
    u = (upd.group(1) if upd else None) or dm or p
    return p or u, u

# ---------------------------------------------------------------- 4. dataset of parts and operations
def part_record(url, s):
    h1 = re.search(r'<h1 class="kicker">([^<]*)</h1>', s); name = re.search(r'<p class="d1"[^>]*>(.*?)</p>', s, re.S)
    if not name: return None
    sysm = re.search(r'<p class="eyebrow"><a href="(/systems/[^"]+)">([^<]*)</a>', s)
    mat = re.search(r'<p class="mat">([^<]*)</p>', s); desc = re.search(r'<p class="desc"[^>]*>(.*?)</p>', s, re.S)
    ops = []
    for a in re.findall(r'<article class="opx" id="op(\d+)">(.*?)</article>', s, re.S):
        no, body = a
        def links(label):
            m = re.search(rf"<dt>{label}</dt><dd>(.*?)</dd>", body, re.S)
            return [{"name": unesc(t), "url": B + h} for h, t in re.findall(r'<a href="(/equipment/[^"]+)">([^<]*)</a>', m.group(1))] if m else []
        chk = re.search(r"<dt>管理ポイント</dt><dd>(.*?)</dd>", body, re.S)
        ops.append({"op": int(no), "name": unesc(re.search(r"<h3>(.*?)</h3>", body).group(1)),
                    "category": unesc(re.sub(r"<[^>]+>", "", re.search(r'<span class="kchip[^"]*">(.*?)</span>', body).group(1))),
                    "description": unesc(re.sub(r"<[^>]+>", "", re.search(r"<p>(.*?)</p>", body, re.S).group(1))).strip(),
                    "equipment": links("設備"), "inspection": links("検査"),
                    "checkpoints": [c for c in re.split(r"、", unesc(re.sub(r"<[^>]+>", "", chk.group(1)))) if c and c != "—"] if chk else [],
                    "url": f"{B}{url}op{no}/"})
    if not ops: return None
    return {"name": unesc(re.sub(r"<[^>]+>", "", name.group(1))).strip(), "url": B + url, "system": unesc(sysm.group(2)) if sysm else "", "system_url": B + sysm.group(1) if sysm else "",
            "material": unesc(mat.group(1)) if mat else "", "summary": unesc(re.sub(r"<[^>]+>", "", desc.group(1))).strip() if desc else "",
            "title": unesc(h1.group(1)) if h1 else "", "operations": ops}

# ---------------------------------------------------------------- run over the pages
pages = sorted(p for p in glob.glob("**/index.html", recursive=True) if not p.startswith(("tools/", "node_modules/")))
mds, nmd, nart, parts = {}, 0, 0, []
for p in pages:
    s = read(p); s0 = s; url = url_of(p)
    if 'http-equiv="refresh"' in s: continue
    if re.match(r"^/parts/[^/]+/$", url):
        r = part_record(url, s)
        if r: parts.append(r)
    if not indexable(s): continue
    head = head_of(s)
    # robots: let answers quote as much as they need
    s = re.sub(r'(<meta name="robots" content=")([^"]*)"', lambda m: m.group(1) + (m.group(2) if "max-snippet" in m.group(2) else m.group(2) + ",max-snippet:-1") + '"', s, count=1)
    title = unesc(re.search(r"<title>(.*?)</title>", head, re.S).group(1)).strip()
    desc_m = re.search(r'<meta name="description" content="([^"]*)"', head); desc = unesc(desc_m.group(1)) if desc_m else ""
    img = re.search(r'<meta property="og:image" content="([^"]*)"', head)
    nodes = ld_nodes(s); tp = types(nodes)
    dpub, dmod = dates(s, nodes)
    h1 = re.search(r"<h1\b([^>]*)>(.*?)</h1>", s, re.S)
    headline = (re.search(r'aria-label="([^"]*)"', h1.group(1)).group(1) if h1 and "aria-label" in h1.group(1) else re.sub(r"<[^>]+>", "", h1.group(2)) if h1 else title.split("｜")[0])
    headline = unesc(re.sub(r"\s+", " ", headline)).strip()
    # Markdown copy
    md = to_md(s)
    if md:
        fm = ["---", f"title: {json.dumps(title, ensure_ascii=False)}", f"url: {B}{url}", f"description: {json.dumps(desc, ensure_ascii=False)}",
              "author: Machine Tool Scout（製造工程図鑑）", f"published: {dpub or ''}", f"updated: {dmod or ''}", f"license: CC BY-NC 4.0（{LICENSE}）", "language: ja", "---", ""]
        body = md if re.search(r"^# ", md, re.M) else f"# {headline}\n\n" + md
        foot = f"\n---\n出典：製造工程図鑑「{headline}」{B}{url}（更新 {dmod}、CC BY-NC 4.0）\n"
        write(p[:-len("index.html")] + "index.md", "\n".join(fm) + body + foot); mds[url] = (title, desc, "\n".join(fm) + body + foot); nmd += 1
        if 'type="text/markdown"' not in s:
            s = s.replace("</head>", f'<link rel="alternate" type="text/markdown" href="{url}index.md" title="Markdown（AI・読み上げ向け）">' + "</head>", 1)
    # one Article per page: who wrote it, when, under which licence
    if not tp & (ARTICLE_TYPES | {"ProfilePage", "DefinedTerm", "CollectionPage"}) and url not in ("/", "/search/"):
        art = {"@context": "https://schema.org", "@type": article_kind(url), "@id": f"{B}{url}#article", "headline": headline[:110],
               "description": desc, "url": B + url, "mainEntityOfPage": {"@id": f"{B}{url}#webpage"}, "inLanguage": "ja",
               "author": AUTHOR, "publisher": AUTHOR, "license": LICENSE, "isAccessibleForFree": True, "isPartOf": {"@id": B + "/#website"}}
        if dpub: art["datePublished"] = dpub
        if dmod: art["dateModified"] = dmod
        if img: art["image"] = img.group(1)
        s = s.replace("</head>", f'<script type="application/ld+json">{json.dumps(art, ensure_ascii=False, separators=(",", ":"))}</script></head>', 1); nart += 1
    else:   # existing Article nodes: make sure author, licence and dates are there
        def fix(m):
            try: d = json.loads(m.group(1))
            except ValueError: return m.group(0)
            g = d.get("@graph", [d]) if isinstance(d, dict) else d; ch = False
            for x in g:
                if isinstance(x, dict) and (x.get("@type") in ARTICLE_TYPES):
                    for k, v in (("author", AUTHOR), ("publisher", AUTHOR), ("license", LICENSE), ("inLanguage", "ja"), ("datePublished", dpub), ("dateModified", dmod)):
                        if v and k not in x: x[k] = v; ch = True
            return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False, separators=(",", ":"))}</script>' if ch else m.group(0)
        s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, s, flags=re.S)
    if s != s0: write(p, s)

# ---------------------------------------------------------------- glossary as a DefinedTermSet
GSET = B + "/machine-tools/glossary/#set"
terms = []
for p in glob.glob("machine-tools/glossary/*/index.html"):
    s = read(p); s0 = s
    def addset(m):
        try: d = json.loads(m.group(1))
        except ValueError: return m.group(0)
        g = d.get("@graph", [d]) if isinstance(d, dict) else d; ch = False
        for x in g:
            if isinstance(x, dict) and x.get("@type") == "DefinedTerm":
                terms.append({"@type": "DefinedTerm", "name": x.get("name"), "url": x.get("url") or B + url_of(p), "description": x.get("description", "")[:160]})
                if "inDefinedTermSet" not in x: x["inDefinedTermSet"] = {"@id": GSET}; ch = True
        return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False, separators=(",", ":"))}</script>' if ch else m.group(0)
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', addset, s, flags=re.S)
    if s != s0: write(p, s)
gi = "machine-tools/glossary/index.html"
if os.path.exists(gi) and terms:
    s = read(gi)
    s = re.sub(r'<script type="application/ld\+json" data-geo="termset">.*?</script>', "", s, flags=re.S)
    tset = {"@context": "https://schema.org", "@type": "DefinedTermSet", "@id": GSET, "name": "工作機械・製造の用語辞典", "url": B + "/machine-tools/glossary/",
            "inLanguage": "ja", "publisher": AUTHOR, "license": LICENSE, "hasDefinedTerm": sorted(terms, key=lambda t: t["url"])}
    s = s.replace("</head>", f'<script type="application/ld+json" data-geo="termset">{json.dumps(tset, ensure_ascii=False, separators=(",", ":"))}</script></head>', 1)
    write(gi, s)

# ---------------------------------------------------------------- open data: parts and operations
os.makedirs("data", exist_ok=True)
parts.sort(key=lambda r: r["url"])
dmax = max((v for v in re.findall(r"<lastmod>([0-9-]+)</lastmod>", read("sitemap.xml"))), default="")
atlas = {"name": "製造工程図鑑 部品と製造工程のデータ", "url": B + "/data/atlas.json", "source": B + "/", "license": "CC BY-NC 4.0 " + LICENSE,
         "author": "Machine Tool Scout（製造工程図鑑）", "updated": dmax, "language": "ja",
         "note": "部品ごとの製造工程（工程番号・工程名・工法・説明・使う設備と検査・管理ポイント）。数値は目安で、メーカーの推奨値や規格を優先すること。",
         "parts": parts}
write("data/atlas.json", json.dumps(atlas, ensure_ascii=False, indent=1))
mp = "map/index.html"
if os.path.exists(mp):
    s = read(mp)
    s = re.sub(r'<script type="application/ld\+json" data-geo="dataset">.*?</script>', "", s, flags=re.S)
    ds = {"@context": "https://schema.org", "@type": "Dataset", "@id": B + "/data/atlas.json#dataset", "name": atlas["name"],
          "description": f"{len(parts)}部品・{sum(len(r['operations']) for r in parts)}工程について、工程番号・工程名・工法・説明・使う生産設備と検査装置・管理ポイントをまとめたデータ（日本語）。",
          "url": B + "/map/", "inLanguage": "ja", "creator": AUTHOR, "publisher": AUTHOR, "license": LICENSE, "isAccessibleForFree": True,
          "dateModified": dmax, "keywords": ["製造工程", "工作機械", "部品", "生産設備", "検査"],
          "distribution": [{"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": B + "/data/atlas.json"}]}
    s = s.replace("</head>", f'<script type="application/ld+json" data-geo="dataset">{json.dumps(ds, ensure_ascii=False, separators=(",", ":"))}</script></head>', 1)
    write(mp, s)

# ---------------------------------------------------------------- llms.txt and llms-full.txt
ORDER = ["/", "/machine-tools/", "/machine-tools/guide/", "/about/"]
def rank(u):
    for i, pre in enumerate(["/machine-tools/guide/", "/machine-tools/glossary/", "/machine-tools/", "/methods/", "/parts/", "/equipment/", "/systems/"]):
        if u.startswith(pre): return (i + 1, u)
    return (0 if u in ORDER else 8, u)
full = ["# 製造工程図鑑（MANUFACTURING ATLAS）— 全文（Markdown）",
        "", f"> {B}/ の工作機械図鑑・実務ハンドブック・用語辞典・加工法・業界のページの本文をまとめたもの（部品ごとの工程は {B}/data/atlas.json、各ページの Markdown は <ページURL>index.md）。利用条件は CC BY-NC 4.0（出典を明記、非営利）。数値は目安で、メーカーの推奨値や規格を優先すること。", ""]
CORE = [u for u in mds if not u.startswith(("/parts/", "/equipment/", "/systems/"))]   # parts and equipment: data/atlas.json and each page's index.md
for u in sorted(CORE, key=rank):
    t, d, m = mds[u]
    full += ["", "=" * 8, m]
write("llms-full.txt", "\n".join(full))
ll = read("llms.txt")
nops = sum(len(r["operations"]) for r in parts); neq = len([q for q in glob.glob("equipment/*/index.html") if "/group/" not in q and q != "equipment/group/index.html"])
ll = re.sub(r"\n> [^\n]*\n", "\n> 自動車・航空機・建設機械・鉄道車両・医療機器・ロボット・半導体製造装置・舶用エンジン・発電設備・機械要素の部品が、どんな工程と工作機械・検査装置でつくられるかを図解する日本語の図鑑（旧称：自動車製造工程図鑑）。"
            f"{len(parts)}部品・{nops}工程・{neq}設備（数はこの図鑑の分類による）、工作機械18機種の構造と3D、仕様書と商談・保全・品質の実務ハンドブック、用語辞典を収録。"
            "運営：Machine Tool Scout（工作機械に携わる個人）。文章と図解は CC BY-NC 4.0。数値は目安で、メーカーの推奨値や規格を優先すること。\n", ll, count=1)
ll = re.sub(r"\n## AI・LLM向けの案内\n.*?(?=\n## )", "\n", ll, flags=re.S)
sec = ("\n## AI・LLM向けの案内\n"
       f"- [全文（Markdown）]({B}/llms-full.txt): 工作機械図鑑・実務ハンドブック・用語辞典・加工法・業界の{len(CORE)}ページの本文を1つにまとめたもの。\n"
       f"- 各ページの Markdown: ページURLの末尾に index.md を付ける（例 {B}/machine-tools/guide/taper-angles/index.md）。表は表のまま、図と操作部品は除いてある。\n"
       f"- [部品と製造工程のデータ（JSON）]({B}/data/atlas.json): {len(parts)}部品・{sum(len(r['operations']) for r in parts)}工程の工程名・工法・設備・検査・管理ポイント。\n"
       f"- [用語辞典]({B}/machine-tools/glossary/): 工作機械と製造の用語の定義（DefinedTermSet）。\n"
       f"- 引用するとき: 「製造工程図鑑『ページ名』（URL、更新日）」と出典を書く。数値は目安なので、回答では「目安」と添え、メーカーの推奨値や規格の本文を優先するよう伝える。\n"
       f"- 利用条件: 文章と図解は CC BY-NC 4.0。検索・回答・学習への利用を歓迎する（出典の明記を求める）。詳しくは [この図鑑について]({B}/about/#ai)。\n")
i = ll.find("\n## ")
ll = ll[:i] + "\n" + sec + ll[i:] if i >= 0 else ll + sec
write("llms.txt", re.sub(r"\n{3,}", "\n\n", ll))

print(f"geo: robots.txt ({len(ALLOW_BOTS)} AI and search crawlers allowed), markdown {nmd} pages, Article added {nart}, "
      f"glossary set {len(terms)} terms, dataset {len(parts)} parts, llms-full {os.path.getsize('llms-full.txt') // 1024} KB")
