#!/usr/bin/env python3
"""Search index: glossary entries carry their readings, aliases and English names, so 「チャタリング」 or "ballscrew" finds the term."""
import glob, hashlib, json, os, re, sys
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
os.chdir(os.path.dirname(S))
from glossary_data import TERMS
by_url = {f"/machine-tools/glossary/{t[0]}/": t for t in TERMS}
si_old = glob.glob("assets/search.*.json")[0]
d = json.load(open(si_old, encoding="utf-8"))
n = 0
for m in d["m"]:
    t = by_url.get(m[2])
    if not t or m[1] != "用語": continue
    extra = [a for a in t[5] if a not in m[0]] + [t[3], t[2], t[3].replace(" ", "").lower()]
    extra = [x for x in extra if x != t[1]]
    m[0] = f'{t[1]}（{"・".join(dict.fromkeys(x for x in extra if x))}）'; n += 1
sj = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
si_new = f"assets/search.{hashlib.sha1(sj.encode()).hexdigest()[:10]}.json"
open(si_new, "w", encoding="utf-8").write(sj)
if si_new != si_old:
    os.remove(si_old)
    for p in glob.glob("**/*.html", recursive=True):
        s = open(p, encoding="utf-8").read()
        if si_old in s: open(p, "w", encoding="utf-8").write(s.replace("/" + si_old, "/" + si_new))
print("search: glossary entries with aliases:", n)
