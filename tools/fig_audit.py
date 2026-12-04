# -*- coding: utf-8 -*-
"""List the sections of the guides that explain something with text only (no figure, no table, no calculator).

A section is one <h2> of a guide page (/machine-tools/guide/<slug>/). It is listed when it has no <svg>, <table>,
.lab, .calc or 3D view, and its text is long enough to be an explanation. Sections that explain a mechanism, a shape
or a motion (the words in MECH) come first: those are the ones to draw next with gx2d.py (figs_*.py).
Writes tools/figure-report.md. It reports only; it never stops the pipeline."""
import re, glob, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MECH = ["しくみ", "仕組み", "構造", "原理", "動き", "動く", "回る", "回転", "形", "向き", "方向", "断面", "角度", "当た",
        "すき間", "たわ", "曲げ", "流れ", "押し", "引き", "傾け", "振れ", "経路", "位置", "クランプ", "つかむ", "削る", "研削"]
SKIP_H = ("質問", "よくある", "関連", "参考", "出典", "まとめ", "この図鑑の部品", "似た材料", "答え")
MIN_TEXT = 140

def text(s): return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()

rows = []
for f in sorted(glob.glob(f"{ROOT}/machine-tools/guide/*/index.html")):
    slug = f.split("/")[-2]
    h = open(f, encoding="utf-8").read()
    m = re.search(r"<main[^>]*>(.*)</main>", h, re.S)
    if not m: continue
    body = m.group(1)
    parts = re.split(r'(<h2[^>]*>.*?</h2>)', body, flags=re.S)
    for i in range(1, len(parts) - 1, 2):
        head, sec = parts[i], parts[i + 1]
        sec = re.split(r'<(?:footer|section class="share|nav )', sec)[0]
        title = text(head)
        if any(k in title for k in SKIP_H): continue
        if re.search(r'<svg|<table|class="lab|class="calc|data-calc|class="m3d|<img', sec): continue
        t = text(sec)
        if len(t) < MIN_TEXT: continue
        sid = re.search(r'id="([^"]+)"', head)
        score = sum(t.count(k) + title.count(k) * 3 for k in MECH)
        rows.append((score, slug, sid.group(1) if sid else "", title, len(t)))

rows.sort(key=lambda r: (-r[0], r[1]))
hi = [r for r in rows if r[0] >= 6]
out = ["# 文字だけで説明している節（図を足す候補）", "",
       "`python3 tools/fig_audit.py` がガイドの各ページの h2 の節を調べ、図・表・計算ツール・3D がなく、本文が長い節を並べる。"
       "上ほど、しくみ・形・動きを説明している（図にすると分かりやすい）。図は `gx2d.py` の部品で `figs_*.py` に描き、"
       "`handbook.py` が節の最初の段落の後に入れる。", "",
       f"- 対象の節：{len(rows)}（うち、しくみ・形・動きの説明が多いもの：{len(hi)}）", "",
       "| 優先度 | ページ | 節 | 見出し | 文字数 |", "|---:|---|---|---|---:|"]
for s, slug, sid, title, n in rows:
    out.append(f"| {s} | {slug} | {sid} | {title.replace('|', '／')} | {n} |")
open(f"{ROOT}/tools/figure-report.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print(f"fig_audit: {len(rows)} text-only sections ({len(hi)} explain a mechanism) -> tools/figure-report.md")
