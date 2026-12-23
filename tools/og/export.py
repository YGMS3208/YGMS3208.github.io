#!/usr/bin/env python3
"""Write og/cards.json: one share card per glossary term and per handbook page (rendered by og/make_cards.js)."""
import json, os, re, sys
T = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, T)
from glossary_data import TERMS, CATS
import handbook_a, handbook_b, handbook_c, handbook_d, handbook_e, handbook_f, handbook_g, handbook_h, handbook_i, handbook_j, handbook_k, handbook_l, handbook_m, handbook_n, handbook_o, handbook_p, handbook_q, handbook_r, handbook_s, handbook_t, handbook_u
CATN = {c[0]: c[1] for c in CATS}
cards = []
for t in TERMS:
    det = "".join(re.split(r"(?<=。)", t[7])[:2])
    if len(det) > 110: det = re.split(r"(?<=。)", t[7])[0]
    sub = (t[2] + "　" if t[2] != t[1] and t[2] != t[1].lower() else "") + t[3]
    cards.append({"file": f"g-{t[0]}.jpg", "eyebrow": "工作機械 用語辞典 ／ " + CATN[t[4]], "title": t[1], "sub": sub,
                  "panel": "ひとことで言うと", "lines": [t[6]], "detail": det, "foot": "／".join(t[5][:3])})
for m in (handbook_a, handbook_b, handbook_c, handbook_d, handbook_e, handbook_f, handbook_g, handbook_h, handbook_i, handbook_j, handbook_k, handbook_l, handbook_m, handbook_n, handbook_o, handbook_p, handbook_q, handbook_r, handbook_s, handbook_t, handbook_u):
    for slug, p in m.PAGES.items():
        hs = [re.sub(r"<[^>]+>", "", h) for h in re.findall(r"<h2[^>]*>(.*?)</h2>", p.get("body", ""))]
        if slug == "learning-path": hs = ["工作機械とは何か", "削る仕組みと条件", "旋盤とマシニングセンタ", "工具・NCプログラム・精度・研削", "自動化・保全・安全"]
        cards.append({"file": f"h-{slug}.jpg", "eyebrow": "実務ハンドブック ／ " + p["eyebrow"], "title": p["h1"].split("：")[0],
                      "sub": p["h1"].split("：")[1] if "：" in p["h1"] else "", "panel": "このページでわかること", "lines": hs[:5], "foot": ""})
json.dump(cards, open(os.path.join(T, "og", "cards.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(cards), "cards")
