#!/usr/bin/env python3
"""More industries (aerospace, construction machinery, railway, medical devices, robots & semiconductor equipment):
industry / system / part / op pages built with the same parts as products.py, plus counts, home cards, menus,
the systems index, the process map, equipment back-links, search, sitemaps and llms.txt.
Data: industries_data.py. Drawings: drawings_ind.py. Runs right after products.py. Rules: CLAUDE.md."""
import glob, hashlib, html, json, os, re, sys
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
SITE = os.path.dirname(S); os.chdir(SITE)
from industries_data import INDUSTRIES
from drawings_ind import ALL as DRAW

PUB, PUB_J = "2026-11-30", "2026年11月30日"
_src = open(os.path.join(S, "products.py"), encoding="utf-8").read()
_helpers = _src[_src.index("# ---------- helpers ----------"):_src.index("# ---------- write standalone images")]
G = {"__name__": "helpers", "html": html, "json": json, "re": re, "os": os, "glob": glob, "B": "https://ygms3208.github.io",
     "TODAY": PUB, "TODAY_J": PUB_J, "e": lambda s: html.escape(s, quote=False), "ea": lambda s: html.escape(s, quote=True),
     "NEWEQ": {}, "DRAW": DRAW}
exec(_helpers, G)
e, ea, read, write, page, crumbs_html = G["e"], G["ea"], G["read"], G["write"], G["page"], G["crumbs_html"]
eq_info, part_svg, thumb_for_op, standalone, MFOOT, ARROWS = G["eq_info"], G["part_svg"], G["thumb_for_op"], G["standalone"], G["MFOOT"], G["ARROWS"]
B = G["B"]

# machine-tool pages a part links to, keyed by the equipment it uses
MT = {"cnc-lathe": "cnc-lathe", "vertical-machining-center": "vertical-machining-center", "horizontal-machining-center": "horizontal-machining-center",
      "5-axis-machining-center": "5-axis-machining-center", "double-column-machining-center": "double-column-machining-center",
      "vertical-turning-lathe": "vertical-turning-lathe", "swiss-type-lathe": "swiss-type-lathe", "cylindrical-grinder": "cylindrical-grinder",
      "internal-grinder": "internal-grinder", "surface-grinder": "surface-grinder", "centerless-grinder": "centerless-grinder",
      "gear-hobbing-machine": "gear-hobbing-machine", "gear-grinding-machine": "gear-grinding-machine", "gear-skiving-machine": "gear-skiving-machine",
      "electrical-discharge-machine": "edm", "laser-processing-machine": "laser-machine", "transfer-machine": "transfer-machine"}
METHODS = {"切削": ("machining", "切削加工とは"), "研削": ("grinding", "研削加工とは"), "熱処理": ("heat-treatment", "熱処理とは"), "歯車": ("gear-cutting", "歯切り・歯車加工とは")}

# ---------- checks ----------
ALLP = [p for ind in INDUSTRIES for p in ind["PARTS"]]
for p in ALLP:
    assert p["slug"] in DRAW, p["slug"]
    for op in p["ops"]:
        assert op[5] or op[6], (p["slug"], op[0])
        for sl, _ in op[5] + op[6]:
            assert os.path.exists(f"equipment/{sl}/index.html"), f"no equipment page: {sl} ({p['slug']} OP{op[0]})"
for p in ALLP: write(f"parts/img/{p['slug']}.svg", standalone(DRAW[p["slug"]]()))

USE = {}   # equipment -> [(part, op, spec, role, system)]
for p in ALLP:
    for op in p["ops"]:
        for sl, spec in op[5]: USE.setdefault(sl, []).append((p, op, spec, "m"))
        for sl, spec in op[6]: USE.setdefault(sl, []).append((p, op, spec, "i"))
SYSALL = {s["slug"]: s for ind in INDUSTRIES for s in ind["SYSTEMS"]}

def build_part(p, IND, PARTS, pi):
    IURL = f"/{IND['slug']}/"; sysd = SYSALL[p["system"]]; base = f"/parts/{p['slug']}/"
    mach, insp = [], []
    for op in p["ops"]:
        for sl, _ in op[5]:
            if sl not in mach: mach.append(sl)
        for sl, _ in op[6]:
            if sl not in insp: insp.append(sl)
    crumbs = [("トップ", "/"), (IND["name"], IURL), (sysd["name"], f"/systems/{sysd['slug']}/"), (p["name"], base)]
    cards = []
    for op in p["ops"]:
        first = (op[5] or op[6])[0][0]
        cards.append(f'<a class="card op" href="{base}op{op[0]}/" style="background:var(--bg)"><div class="stage thumb">{thumb_for_op(op, p)}</div>'
                     f'<div class="tx"><div style="display:flex;justify-content:space-between;align-items:baseline;gap:12px"><span class="no">OP{op[0]}</span>'
                     f'<span class="kchip {op[3]}"><i></i>{e(op[2])}</span></div><h3>{e(op[1])}</h3><p>{e(eq_info(first)["name"])}</p></div></a>')
    def eqlinks(lst): return "、".join(f'<a href="/equipment/{sl}/">{e(eq_info(sl)["name"])}</a>' for sl, _ in lst) or '<span class="muted">—</span>'
    oplist = "".join(
        f'<article class="opx" id="op{op[0]}"><span class="no tn">{op[0]}</span><div class="bd"><div class="hrow"><h3>{e(op[1])}</h3><span class="kchip {op[3]}"><i></i>{e(op[2])}</span></div>'
        f'<p>{e(op[4])}</p><dl><div><dt>設備</dt><dd>{eqlinks(op[5])}</dd></div>{('<div><dt>検査</dt><dd>' + eqlinks(op[6]) + '</dd></div>') if op[6] else ''}'
        f'<div><dt>管理ポイント</dt><dd>{e("、".join(op[7]))}</dd></div></dl><a class="lnk sm" href="{base}op{op[0]}/">OP{op[0]}の工程図を見る</a></div></article>' for op in p["ops"])
    cnt = {}
    for op in p["ops"]:
        for sl, _ in op[5] + op[6]: cnt[sl] = cnt.get(sl, 0) + 1
    lst = lambda sls: "".join(f'<a class="li" href="/equipment/{sl}/"><span class="t">{e(eq_info(sl)["name"])}</span><span class="n">{"×" + str(cnt[sl]) if cnt[sl] > 1 else ""}</span></a>' for sl in sls)
    cats = {op[2] for op in p["ops"]}
    learn = [f'<a class="pill" href="/methods/{m}/">{t}</a>' for c, (m, t) in METHODS.items() if c in cats and os.path.exists(f"methods/{m}/index.html")]
    for sl in mach:
        mt = MT.get(sl)
        if mt and os.path.exists(f"machine-tools/{mt}/index.html"):
            nm = re.search(r'<h1 class="d1"[^>]*>(.*?)</h1>', read(f"machine-tools/{mt}/index.html")).group(1)
            learn.append(f'<a class="pill" href="/machine-tools/{mt}/">{e(nm)}の構造と仕組み</a>')
    prev_p = PARTS[pi - 1] if pi > 0 else None; next_p = PARTS[pi + 1] if pi + 1 < len(PARTS) else None
    nav = ('<div class="wrap"><nav class="next" aria-label="前後の部品">'
           + (f'<a href="/parts/{prev_p["slug"]}/"><small lang="en">PREV</small><b>{e(prev_p["name"])}</b></a>' if prev_p else "<span></span>")
           + (f'<a href="/parts/{next_p["slug"]}/"><small lang="en">NEXT</small><b>{e(next_p["name"])}</b></a>' if next_p else "<span></span>") + "</nav></div>")
    points = "".join(f"<li>{e(x)}</li>" for x in p["points"])
    main = ('<main id="main"><div class="page">' + crumbs_html(crumbs) +
            f'<section class="phero wrap"><p class="eyebrow"><a href="/systems/{sysd["slug"]}/">{e(sysd["name"])}</a></p><h1 class="kicker">{e(p["kicker"])}</h1>'
            f'<p class="d1" style="font-size:clamp(34px,5.6vw,80px)">{e(p["name"])}</p><p class="mat">{e(p["mat"])}</p></section>'
            f'<div class="wrap pvis"><figure class="stage">{part_svg(p)}<figcaption>{e(p["name"])}のイメージ（模式図）</figcaption></figure></div>'
            f'<div class="wrap"><div class="specs"><div><b>{len(p["ops"])}</b><span>工程</span></div><div><b>{len(mach)}</b><span>加工・生産設備</span></div><div><b>{len(insp)}</b><span>検査・測定</span></div>'
            f'<div><span>業界</span><div class="fit"><i class="on">{e(IND["name"])}</i></div></div></div>'
            f'<p class="desc" style="margin-top:clamp(40px,5vw,64px)">{e(p["desc"])}</p></div>'
            f'<section class="sec tight" style="padding-bottom:0"><div class="wrap"><article class="prose"><h2>つくり方の勘どころ</h2><ul>{points}</ul></article></div></section>'
            f'<section class="sec paper"><div class="hd row wrap"><div><p class="eyebrow" lang="en">PROCESS</p><h2 class="d3">{len(p["ops"])}の工程で、できあがる。</h2>'
            f'<p class="sub" style="font-size:16px">各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。</p></div>{ARROWS}</div>'
            f'<div class="track big" id="car2">{"".join(cards)}</div></section>'
            f'<section class="sec tight" id="ops"><div class="wrap"><div class="hd"><p class="eyebrow" lang="en">OPERATIONS</p><h2 class="d3">{e(p["name"])}の工程と設備</h2></div>'
            f'<div class="oplist">{oplist}</div></div></section>'
            f'<section class="sec tight" style="padding-top:0"><div class="wrap"><div class="hd"><p class="eyebrow" lang="en">EQUIPMENT</p><h2 class="d3">この部品で使う設備</h2></div>'
            f'<div class="cols2"><div><p class="h4">加工・生産設備</p><div class="list">{lst(mach)}</div></div><div><p class="h4">検査・測定・試験機</p><div class="list">{lst(insp)}</div></div></div></div></section>'
            f'<section class="sec tight" style="padding-top:0"><div class="wrap"><div class="hd"><p class="eyebrow" lang="en">LEARN MORE</p><h2 class="d3">{e(p["name"])}の加工法と工作機械を詳しく</h2></div><div class="pills">{"".join(learn)}</div></div></section>'
            + nav + '<div style="height:40px"></div></div>' + MFOOT + "</main>")
    write(f"parts/{p['slug']}/index.html", page("parts/marine-reduction-gear/index.html", f"{p['kicker']}｜工程と設備を図解｜製造工程図鑑", p["desc"], base, crumbs, main))
    for k, op in enumerate(p["ops"]):
        steps = "".join(f'<li class="{o[3]}"><a href="{base}op{o[0]}/"{" aria-current=\"step\"" if o is op else ""}><span class="bar"></span><span class="o">OP{o[0]}</span><span class="n">{e(o[1])}</span></a></li>' for o in p["ops"])
        def eqt(rows, head):
            if not rows: return ""
            rr = "".join(f'<div class="r"><div class="cat"><a href="/equipment/{sl}/">{e(eq_info(sl)["name"])}</a><small>{e(eq_info(sl)["group"])}</small></div>'
                         f'<div class="spec"><span class="lab">仕様・用途</span>{e(spec)}</div><div class="mk"><span class="lab">メーカー例</span>{e(eq_info(sl)["makers"])}</div></div>' for sl, spec in rows)
            lab, h2 = ("MACHINES", "加工・生産設備") if head == "m" else ("INSPECTION", "検査・測定・試験機")
            pad = "" if head == "m" else ' style="padding-top:0"'
            return (f'<section class="sec tight"{pad}><div class="wrap"><div class="hd"><p class="eyebrow" lang="en">{lab}</p><h2 class="d3">{h2}</h2></div>'
                    f'<div class="eqt"><div class="r th"><span lang="en">{"MACHINE" if head == "m" else "INSPECTION"}</span><span lang="en">SPEC</span><span lang="en">MAKERS</span></div>{rr}</div></div></section>')
        first = (op[5] or op[6])[0][0]
        prv = p["ops"][k - 1] if k > 0 else None; nxt = p["ops"][k + 1] if k + 1 < len(p["ops"]) else None
        onav = ('<div class="wrap"><nav class="next" aria-label="前後の工程">'
                + (f'<a href="{base}op{prv[0]}/"><small>OP{prv[0]}</small><b>{e(prv[1])}</b></a>' if prv else f'<a href="{base}"><small>PART</small><b>{e(p["name"])}</b></a>')
                + (f'<a href="{base}op{nxt[0]}/"><small>OP{nxt[0]}</small><b>{e(nxt[1])}</b></a>' if nxt else f'<a href="{base}"><small>PART</small><b>{e(p["name"])}</b></a>') + "</nav></div>")
        checks = "".join(f"<li>{e(c)}</li>" for c in op[7])
        omain = ('<main id="main"><div class="page">' + crumbs_html(crumbs + [(f"OP{op[0]}", f"{base}op{op[0]}/")]) +
                 f'<div class="wrap"><ol class="steps" aria-label="工程の順序">{steps}</ol><section class="ohead"><span class="big">{op[0]}</span><div class="meta">'
                 f'<p class="eyebrow">OPERATION {k + 1} / {len(p["ops"])}</p><h1 class="d3">{e(op[1])}</h1><div class="row"><span class="kchip {op[3]}"><i></i>{e(op[2])}</span>'
                 f'<a href="{base}">{e(p["name"])}</a></div></div></section></div>'
                 f'<div class="wrap ovis"><figure class="stage">{thumb_for_op(op, p)}<figcaption>{e(p["name"])}のOP{op[0]}「{e(op[1])}」の工程図（模式図）</figcaption></figure></div>'
                 f'<div class="wrap oside"><div><p class="desc">{e(op[4])}</p></div><div class="mini"><div class="stage thumb">{eq_info(first)["svg"]}</div><p>主な設備 — <a href="/equipment/{first}/">{e(eq_info(first)["name"])}</a>の原理図</p></div></div>'
                 + eqt(op[5], "m") + eqt(op[6], "i") +
                 f'<section class="sec tight" style="padding-top:0"><div class="wrap"><div class="hd"><p class="eyebrow" lang="en">CHECK POINTS</p><h2 class="d3">管理ポイント</h2></div><ul class="checks">{checks}</ul></div></section>'
                 + onav + '<div style="height:40px"></div></div>' + MFOOT + "</main>")
        write(f"parts/{p['slug']}/op{op[0]}/index.html", page("parts/marine-reduction-gear/op50/index.html", f"{p['name']} OP{op[0]} {op[1]}｜工程図と設備｜製造工程図鑑",
              op[4], f"{base}op{op[0]}/", crumbs + [(f"OP{op[0]}", f"{base}op{op[0]}/")], omain))

def part_card(p):
    return (f'<a class="card" href="/parts/{p["slug"]}/"><div class="stage thumb"><img src="{p["img"]}" alt="{ea(p["name"])}の模式図（製造工程図鑑）" loading="lazy" decoding="async" width="320" height="200"></div>'
            f'<div class="tx"><p class="eyebrow" lang="en">{len(p["ops"])} OPS</p><h3>{e(p["name"])}</h3><p>{e(p["desc"][:70] + ("…" if len(p["desc"]) > 70 else ""))}</p><span class="ft"><span>{e(p["mat"])}</span></span></div></a>')

def sys_cards(ind):
    P = ind["PARTS"]
    return "".join(
        f'<a class="card" href="/systems/{sd["slug"]}/"><div class="stage thumb"><img src="{sd["img"]}" alt="{ea(sd["name"])}の模式図（製造工程図鑑）" loading="lazy" decoding="async" width="320" height="200"></div>'
        f'<div class="tx"><p class="eyebrow">{sd["no"]}</p><h3>{e(sd["name"])}</h3><p>{e(sd["sub"])}</p><span class="ft"><span lang="en">{sum(1 for p in P if p["system"] == sd["slug"])} PARTS</span>'
        f'<span lang="en">{sum(len(p["ops"]) for p in P if p["system"] == sd["slug"])} OPS</span></span></div></a>' for sd in ind["SYSTEMS"])

n_ops_all = 0
for ind in INDUSTRIES:
    IND, SYSTEMS, PARTS = ind["INDUSTRY"], ind["SYSTEMS"], ind["PARTS"]
    IURL = f"/{IND['slug']}/"
    for pi, p in enumerate(PARTS): build_part(p, IND, PARTS, pi)
    n_ops = sum(len(p["ops"]) for p in PARTS); n_ops_all += n_ops
    for sd in SYSTEMS:
        ps = [p for p in PARTS if p["system"] == sd["slug"]]
        path = f"/systems/{sd['slug']}/"; crumbs = [("トップ", "/"), (IND["name"], IURL), (sd["name"], path)]
        main = ('<main id="main"><div class="page">' + crumbs_html(crumbs) +
                f'<section class="phero wrap"><p class="eyebrow">SYSTEM {sd["no"]}</p><h1 class="kicker">{e(sd["name"])}の部品と製造工程</h1><p class="d1" style="font-size:clamp(40px,6.4vw,88px)">{e(sd["name"])}</p><p class="sub">{e(sd["lead"])}</p></section>'
                f'<div class="wrap pvis"><div class="stage"><img src="{sd["img"]}" alt="{ea(sd["name"])}の模式図" width="640" height="400" style="display:block;width:100%;height:auto"></div></div>'
                f'<div class="wrap"><div class="specs"><div><b>{len(ps)}</b><span>部品</span></div><div><b>{sum(len(p["ops"]) for p in ps)}</b><span>工程</span></div>'
                f'<div><b>{sum(1 for p in ps for op in p["ops"] if op[3] == "f1")}</b><span>機械加工の工程</span></div><div><b>{len(ps)}</b><span>詳細工程図のある部品</span></div></div></div>'
                f'<section class="sec"><div class="wrap"><div class="hd"><p class="eyebrow" lang="en">PARTS</p><h2 class="d3">{e(sd["name"])}の部品</h2></div><div class="grid-cards">{"".join(part_card(p) for p in ps)}</div></div></section>'
                '<div style="height:40px"></div></div>' + MFOOT + "</main>")
        write(f"systems/{sd['slug']}/index.html", page("systems/marine-propulsion/index.html", f"{sd['name']}の部品と製造工程｜{sd['sub']}｜製造工程図鑑", sd["lead"], path, crumbs, main))
    eq_all = sorted({sl for p in PARTS for op in p["ops"] for sl, _ in op[5] + op[6]})
    mlist = "".join(f'<li><a href="/equipment/{sl}/">{e(eq_info(sl)["name"])}</a>: {e(t.split(": ", 1)[1])}</li>' for sl, t in IND["machines"])
    plist = "".join(f'<li><a href="/parts/{p["slug"]}/">{e(p["name"])}</a>：{e(p["desc"][:60])}…</li>' for p in PARTS)
    icr = [("トップ", "/"), ("業界と部品", "/systems/"), (IND["name"], IURL)]
    imain = ('<main id="main"><div class="page">' + crumbs_html(icr) +
             f'<section class="phero wrap"><p class="eyebrow" lang="en">INDUSTRY · {IND["en"]}</p><h1 class="kicker">{e(IND["name"])}の製造工程</h1>'
             f'<p class="d1" style="font-size:clamp(34px,5.6vw,80px)">{e(IND["name"])}</p><p class="sub">{e(IND["lead"])}</p></section>'
             f'<div class="wrap pvis"><div class="stage"><img src="{IND["img"]}" alt="{ea(PARTS[0]["name"])}の模式図" width="640" height="400" style="display:block;width:100%;height:auto"></div></div>'
             f'<div class="wrap"><div class="specs"><div><b>{len(SYSTEMS)}</b><span>系統</span></div><div><b>{len(PARTS)}</b><span>部品</span></div><div><b>{n_ops}</b><span>工程</span></div><div><b>{len(eq_all)}</b><span>設備・検査機の種類</span></div></div></div>'
             f'<section class="sec"><div class="wrap"><div class="hd"><p class="eyebrow" lang="en">SYSTEMS</p><h2 class="d3">{e(IND["name"])}の系統</h2></div><div class="grid-cards">{sys_cards(ind)}</div></div></section>'
             '<section class="sec tight" style="padding-top:0"><div class="wrap"><article class="prose">'
             f'<h2>{e(IND["name"])}の部品</h2><ul>{plist}</ul>'
             '<h2>業界の構造</h2><ul>' + "".join(f"<li>{e(x)}</li>" for x in IND["structure"]) + '</ul>'
             '<h2>つくり方の特徴</h2><ul>' + "".join(f"<li>{e(x)}</li>" for x in IND["features"]) + '</ul>'
             f'<h2>必要とされる工作機械・設備</h2><ul>{mlist}</ul>'
             '<p>数値は一般的な目安です。実際の工程・設備・規格は、製品とメーカー、取引先の要求によって異なります。</p></article></div></section>'
             '<div style="height:40px"></div></div>' + MFOOT + "</main>")
    names = "・".join(p["name"].split("（")[0] for p in PARTS)
    write(f"{IND['slug']}/index.html", page("marine/index.html", f"{IND['name']}の製造工程｜{names}を図解｜製造工程図鑑", IND["lead"], IURL, icr, imain, og_type="website"))

# ---------- existing equipment: back-links, counts ----------
for sl, uses in USE.items():
    p = f"equipment/{sl}/index.html"; s = read(p)
    newparts = {u[0]["slug"] for u in uses}; newsys = {u[0]["system"] for u in uses}
    s = re.sub(r'<div class="stats" style="margin-top:32px"><div><b>(\d+)</b><span>工程で使用</span></div><div><b>(\d+)</b><span>部品</span></div><div><b>(\d+)</b><span>系統</span></div></div>',
               lambda m: f'<div class="stats" style="margin-top:32px"><div><b>{int(m.group(1)) + len(uses)}</b><span>工程で使用</span></div><div><b>{int(m.group(2)) + len(newparts)}</b><span>部品</span></div><div><b>{int(m.group(3)) + len(newsys)}</b><span>系統</span></div></div>', s, count=1)
    makers = eq_info(sl)["makers"]; usys = ""
    for sk, sd in SYSALL.items():
        us = [u for u in uses if u[0]["system"] == sk]
        if not us: continue
        usys += f'<div class="usys"><h3>{e(sd["name"])}<small>{len(us)}</small></h3>' + "".join(
            f'<a class="use" href="/parts/{u[0]["slug"]}/#op{u[1][0]}"><span class="w"><b>{e(u[0]["name"])}</b><small><span class="tn">OP{u[1][0]}</span>{e(u[1][1])} <span class="role{" i" if u[3] == "i" else ""}">{"検査" if u[3] == "i" else "設備"}</span></small></span>'
            f'<span class="s">{e(u[2])}</span><span class="m">{e(makers)}</span></a>' for u in us) + "</div>"
    anchor = '<h2 class="d3">使われている部品と工程</h2></div>'
    if anchor in s:
        i = s.index(anchor) + len(anchor); j = s.index("</div></section>", i); s = s[:j] + usys + s[j:]
    write(p, s)
    grp = re.search(r'<a href="/equipment/group/([^/]+)/">', s)
    if grp:
        gp = f"equipment/group/{grp.group(1)}/index.html"; g = read(gp)
        g = re.sub(rf'(<a class="erow" href="/equipment/{re.escape(sl)}/">.*?<span class="c" lang="en">)(\d+) OPS · (\d+) PARTS',
                   lambda m: f'{m.group(1)}{int(m.group(2)) + len(uses)} OPS · {int(m.group(3)) + len(newparts)} PARTS', g, count=1, flags=re.S)
        write(gp, g)

# ---------- counts everywhere ----------
h = read("index.html")
old = dict(sys=int(re.search(r'data-n="(\d+)">\d+</b><span>系統', h).group(1)), parts=int(re.search(r'data-n="(\d+)">\d+</b><span>部品', h).group(1)),
           ops=int(re.search(r'data-n="(\d+)">\d+</b><span>工程', h).group(1)), eq=int(re.search(r'data-n="(\d+)">\d+</b><span>設備', h).group(1)))
ind_old = int(re.search(r"(\d+)つの業界を、工程で読む。", h).group(1))
new = dict(sys=old["sys"] + sum(len(i["SYSTEMS"]) for i in INDUSTRIES), parts=old["parts"] + len(ALLP), ops=old["ops"] + n_ops_all, eq=old["eq"])
ind_new = ind_old + len(INDUSTRIES)
OLD_LIST = "自動車、舶用エンジン、データセンター向け非常用発電設備、歯車・ボールねじ・金型などの機械要素が"
NEW_LIST = "自動車・航空機・建設機械・鉄道車両・医療機器・ロボット・半導体製造装置・舶用エンジン・発電設備・機械要素の部品が"
REPL = [(f"{old['parts']}部品・{old['ops']}工程・{old['eq']}設備", f"{new['parts']}部品・{new['ops']}工程・{new['eq']}設備"),
        (f"「{old['parts']}部品」「{old['ops']}工程」", f"「{new['parts']}部品」「{new['ops']}工程」"),
        (f"{old['parts']} Parts · {old['ops']} Operations", f"{new['parts']} Parts · {new['ops']} Operations"),
        (f"{ind_old}つの業界を{old['sys']}の系統に分け、{old['parts']}の部品", f"{ind_new}つの業界を{new['sys']}の系統に分け、{new['parts']}の部品"),
        (f"{old['parts']}部品・{old['ops']}工程", f"{new['parts']}部品・{new['ops']}工程"), (f"{old['parts']}部品の製造工程", f"{new['parts']}部品の製造工程"),
        (f"{old['parts']}の部品を見る", f"{new['parts']}の部品を見る"), (f"{ind_old}つの業界を、工程で読む。", f"{ind_new}つの業界を、工程で読む。"),
        ("自動車・舶用・発電の", f"{ind_new}業界の"), (f"{ind_old}業界・", f"{ind_new}業界・"), (OLD_LIST, NEW_LIST)]
for p in [p for p in glob.glob("**/*.html", recursive=True) if not p.startswith("tools/")] + ["llms.txt"]:
    s = read(p); o = s
    if not any(a in s for a, _ in REPL): continue
    for a, b in REPL: s = s.replace(a, b)
    if s != o: write(p, s)
h = read("index.html")
for k, lab in [("sys", "系統"), ("parts", "部品"), ("ops", "工程")]:
    h = h.replace(f'<b class="tn" data-n="{old[k]}">{old[k]}</b><span>{lab}', f'<b class="tn" data-n="{new[k]}">{new[k]}</b><span>{lab}')
h = h.replace(f'<b>部品のつくり方</b><span class="n">{old["parts"]}</span>', f'<b>部品のつくり方</b><span class="n">{new["parts"]}</span>')
h = re.sub(r"<title>[^<]*</title>", "<title>製造工程図鑑｜自動車・航空機・建機・鉄道・医療機器の部品と工作機械を図解</title>", h, count=1)
h = re.sub(r'(<meta property="og:title" content=")[^"]*', r"\1製造工程図鑑｜自動車・航空機・建機・鉄道・医療機器の部品と工作機械を図解", h, count=1)
cards = ""
for n, ind in enumerate(INDUSTRIES):
    IND = ind["INDUSTRY"]; P = ind["PARTS"]
    cards += (f'<a class="card" data-r style="--i:{(n + 4) % 6}" href="/{IND["slug"]}/"><div class="stage thumb"><img src="{IND["img"]}" alt="{ea(P[0]["name"])}の模式図（製造工程図鑑）" loading="lazy" decoding="async" width="320" height="200"></div>'
              f'<div class="tx"><p class="eyebrow" lang="en">{IND["en"]}</p><h3>{e(IND["name"])}</h3><p>{e(IND["tagline"])}</p><span class="ft"><span lang="en">{len(ind["SYSTEMS"])} SYSTEMS</span><span lang="en">{len(P)} PARTS</span><span lang="en">{sum(len(p["ops"]) for p in P)} OPS</span></span></div></a>')
i = h.index('id="industries"'); j = h.index('</div></div></section>', i)
h = h[:j] + cards + h[j:]
write("index.html", h)
si = read("systems/index.html")
j = si.index("</a>", si.index('href="/machine-elements/"', si.index('<div class="grid-cards">'))) + 4   # the overview shows every industry
si = si[:j] + re.sub(r' data-r style="--i:\d+"', "", cards) + si[j:]
k = si.index("</div></section>", si.rindex('<div class="grid-cards">'))
sec = "".join(f'<div class="hd" style="margin:72px 0 24px"><p class="eyebrow" lang="en">{ind["INDUSTRY"]["en"]}</p><h2 class="d3"><a href="/{ind["INDUSTRY"]["slug"]}/">{e(ind["INDUSTRY"]["name"])}</a></h2></div>'
              f'<div class="grid-cards">{sys_cards(ind)}</div>' for ind in INDUSTRIES)
si = si[:k] + sec + si[k:]
write("systems/index.html", si)
MENU_OLD = '<a href="/machine-elements/">機械要素・金型</a><a href="/systems/">業界と部品の一覧</a>'
MENU_NEW = '<a href="/machine-elements/">機械要素・金型</a>' + "".join(f'<a href="/{i["INDUSTRY"]["slug"]}/">{e(i["INDUSTRY"]["name"])}</a>' for i in INDUSTRIES) + '<a href="/systems/">業界と部品の一覧</a>'
for p in glob.glob("**/*.html", recursive=True):
    if p.startswith("tools/"): continue
    s = read(p)
    if MENU_OLD in s: write(p, s.replace(MENU_OLD, MENU_NEW))

# ---------- process map ----------
AB = {"切削": "削", "研削": "研", "歯車": "歯", "熱処理": "熱", "表面処理": "表", "素材": "素", "鍛造": "鍛", "組立": "組", "検査": "検"}
mp = read("map/index.html"); msec = ""
for ind in INDUSTRIES:
    msec += f'<div class="hd" style="margin:64px 0 0"><p class="eyebrow" lang="en">{ind["INDUSTRY"]["en"]}</p><h2 class="d3"><a href="/{ind["INDUSTRY"]["slug"]}/">{e(ind["INDUSTRY"]["name"])}</a></h2></div>'
    for sd in ind["SYSTEMS"]:
        ps = [p for p in ind["PARTS"] if p["system"] == sd["slug"]]
        msec += (f'<div class="msys"><h3><a href="/systems/{sd["slug"]}/">{e(sd["name"])}</a><small lang="en">{len(ps)} PARTS · {sum(len(p["ops"]) for p in ps)} OPS</small></h3>'
                 + "".join(f'<div class="mrow"><a href="/parts/{p["slug"]}/">{e(p["name"])}</a><div class="cells">' + "".join(
                     f'<a class="{op[3]}" href="/parts/{p["slug"]}/#op{op[0]}" title="OP{op[0]} {ea(op[1])}（{op[2]}）" aria-label="OP{op[0]} {ea(op[1])}">{AB.get(op[2], op[2][0])}</a>' for op in p["ops"]) + "</div></div>" for p in ps) + "</div>")
k = mp.rindex('</div></section></div><div class="wrap mfoot">')
write("map/index.html", mp[:k] + msec + mp[k:])

# ---------- search, sitemaps, llms.txt, display-font characters ----------
si_old = glob.glob("assets/search.*.json")[0]
d = json.load(open(si_old, encoding="utf-8"))
for p in ALLP:
    d["p"].append([p["name"], p["mat"], p["desc"], f"/parts/{p['slug']}/", SYSALL[p["system"]]["name"]])
    for op in p["ops"]:
        d["o"].append([p["name"], f"OP{op[0]}", op[1], op[4], "、".join(op[7]), f"/parts/{p['slug']}/#op{op[0]}"])
        for sl, spec in op[5] + op[6]:
            info = eq_info(sl)
            d["r"].append([info["name"], spec, "" if info["makers"] == "—" else info["makers"], p["name"], f"OP{op[0]}", op[1], f"/parts/{p['slug']}/#op{op[0]}", "i" if (sl, spec) in op[6] else "m"])
sj = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
si_new = f"assets/search.{hashlib.sha1(sj.encode()).hexdigest()[:10]}.json"
write(si_new, sj)
if si_new != si_old:
    os.remove(si_old)
    for p in glob.glob("**/*.html", recursive=True):
        s = read(p)
        if si_old in s: write(p, s.replace("/" + si_old, "/" + si_new))
def add_urls(fn, urls):
    s = read(fn)
    add = "".join(f"<url><loc>{B}{u}</loc><lastmod>{PUB}</lastmod></url>\n" for u in urls if f"{B}{u}<" not in s)
    write(fn, s.replace("</urlset>", add + "</urlset>"))
add_urls("sitemap-pages.xml", [f"/{i['INDUSTRY']['slug']}/" for i in INDUSTRIES])
add_urls("sitemap-parts.xml", [f"/systems/{sd['slug']}/" for i in INDUSTRIES for sd in i["SYSTEMS"]] + [f"/parts/{p['slug']}/" for p in ALLP])
L = read("llms.txt").split("\n")
def insert_after_section(lines, head, new_lines):
    i = lines.index(head) + 1
    while i < len(lines) and not lines[i].startswith("## "): i += 1
    while lines[i - 1] == "": i -= 1
    return lines[:i] + new_lines + lines[i:]
L = insert_after_section(L, "## 業界", [f"- [{i['INDUSTRY']['name']}の製造工程]({B}/{i['INDUSTRY']['slug']}/): {i['INDUSTRY']['lead']}" for i in INDUSTRIES])
L = insert_after_section(L, "## 系統", [f"- [{sd['name']}]({B}/systems/{sd['slug']}/): {sd['lead']}" for i in INDUSTRIES for sd in i["SYSTEMS"]])
L = insert_after_section(L, "## 部品", [f"- [{p['name']}]({B}/parts/{p['slug']}/): {p['desc']}" for p in ALLP])
write("llms.txt", "\n".join(L))
chars = set("".join(i["INDUSTRY"]["name"] + "".join(s["name"] + s["sub"] for s in i["SYSTEMS"]) for i in INDUSTRIES)
            + "".join(p["name"] + p["kicker"] + "".join(o[1] for o in p["ops"]) for p in ALLP) + "の部品業界の構造つくり方の特徴必要とされる工作機械・設備")
ef = f"{S}/extra_chars.txt"
cur = set(open(ef, encoding="utf-8").read()) if os.path.exists(ef) else set()
open(ef, "w", encoding="utf-8").write("".join(sorted(cur | chars)))
print(f"industries: {len(INDUSTRIES)} industries, {sum(len(i['SYSTEMS']) for i in INDUSTRIES)} systems, {len(ALLP)} parts, {n_ops_all} ops | totals {new}")
