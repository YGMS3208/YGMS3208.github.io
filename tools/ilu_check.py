#!/usr/bin/env python3
"""Illustration check: every drawing made with iso.py must reach the level of the original drawings in /parts/img.
Fails the pipeline (exit 1) when a drawing falls short. Thresholds come from the 150+ original part drawings
(median: 131 shapes, 11 outlines, part spans 76% of the width / 81% of the height, no text).
  part drawings:      ≥ 60 shapes, outlines (class="el"), no text, the part spans ≥ 60% of the frame (width or height)
  equipment drawings: ≥ 40 shapes, outlines; short labels (class="al") are allowed
  all drawings:       every class used must exist in the house stylesheet (an unknown class renders black)
Also writes /_preview_ilu.html (not committed) showing each drawing next to two originals, for the visual review.
Rules: CLAUDE.md, section 1 (図の水準)."""
import os, re, sys
S = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, S)
SITE = os.path.dirname(S)
import drawings, drawings_ind
PARTS = dict(drawings_ind.ALL)
PARTS.update({k: drawings.ALL[k] for k in ("precision-jig", "precision-press-die", "roll-forming-rolls")})
EQUIP = {k: v for k, v in drawings.ALL.items() if k not in PARTS}

ref = open(os.path.join(SITE, "parts/img/piston.svg"), encoding="utf-8").read()
style = re.search(r"<style>(.*?)</style>", ref, re.S).group(1)
KNOWN = set(re.findall(r"\.ilu \.([a-zA-Z][\w-]*)", style)) | {"ilu", "sh", "el", "x", "a", "af", "al"}

def metrics(svg):
    shapes = len(re.findall(r"<(path|ellipse|circle|polygon|rect|line)\b", svg))
    el = len(re.findall(r'class="el"', svg)); text = len(re.findall(r"<text\b", svg))
    xs, ys = [], []
    for d in re.findall(r' d="([^"]+)"', svg):
        n = [float(x) for x in re.findall(r"-?\d+\.?\d*", d)]; xs += n[0::2]; ys += n[1::2]
    span = max((max(xs) - min(xs)) / 320, (max(ys) - min(ys)) / 200) if xs else 0
    classes = {c for cl in re.findall(r'class="([^"]+)"', svg) for c in cl.split()}
    return shapes, el, text, span, classes - KNOWN

bad = []
for kind, group, need in (("part", PARTS, 60), ("equipment", EQUIP, 40)):
    for k, fn in group.items():
        svg = fn(); shapes, el, text, span, unknown = metrics(svg)
        why = []
        if shapes < need: why.append(f"図形が{shapes}個（{need}個以上）")
        if el < 1: why.append("輪郭線 class=\"el\" がない")
        if kind == "part" and text: why.append(f"部品図に文字が{text}個（部品図は文字なし）")
        if kind == "part" and span < .6: why.append(f"枠に対して小さい（{span:.0%}、60%以上）")
        if unknown: why.append("定義のないクラス " + "・".join(sorted(unknown)))
        if why: bad.append(f"{k}: " + "、".join(why))

# process drawings (工程図) of the generated parts: each must show the part itself, never the equipment drawing
import opscenes
n_ops = 0
for p, psvg in opscenes.all_parts():
    for op in p["ops"]:
        svg = opscenes.scene(psvg, op, p["slug"]); n_ops += 1
        shapes, el, text, span, unknown = metrics(svg)
        why = []
        if '<g data-part="1"' not in svg: why.append("部品が入っていない")
        if shapes < 60: why.append(f"図形が{shapes}個（60個以上）")
        if unknown: why.append("定義のないクラス " + "・".join(sorted(unknown)))
        if why: bad.append(f"{p['slug']} OP{op[0]}（工程図）: " + "、".join(why))

head = re.sub(r"^<svg[^>]*>", "", ref[:ref.index("</defs></svg>") + len("</defs></svg>")])
XS = '<svg xmlns="http://www.w3.org/2000/svg" class='
cells = "".join(f'<figure style="width:300px;display:inline-block;margin:3px;background:#f2f2f0"><img src="/parts/img/{b}.svg" style="width:100%"><figcaption>{b}（元の図）</figcaption></figure>' for b in ("piston", "crankshaft"))
for k, fn in list(PARTS.items()) + list(EQUIP.items()):
    cells += f'<figure style="width:300px;display:inline-block;margin:3px;background:#f2f2f0">{fn().replace("<svg class=", XS, 1).replace(">", ">" + head, 1)}<figcaption>{k}</figcaption></figure>'
open(os.path.join(SITE, "_preview_ilu.html"), "w", encoding="utf-8").write(f'<!doctype html><html lang="ja"><head><meta charset="utf-8"></head><body style="width:1260px;font:12px sans-serif">{cells}</body></html>')

if bad:
    print("illustration check FAILED (直すまで公開しない):\n  " + "\n  ".join(bad)); sys.exit(1)
print(f"illustration check: {len(PARTS)} part drawings, {len(EQUIP)} equipment drawings, {n_ops} process drawings OK (preview: /_preview_ilu.html)")
