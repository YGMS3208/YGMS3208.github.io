#!/usr/bin/env python3
"""Parts added to the structure figures of the base pages (2026-12-23): the saddle (サドル).
  double-column machining center: the saddle slab was drawn but not named; a guide housing that holds the ram is added
    to the drawing (inserted as part 27, so the numbers in callout_parts.json up to 26 stay), and the list is renumbered
    in the order the parts carry each other: column, work, table, cross rail, saddle, ram, spindle, bed.
  vertical turning lathe, CNC lathe: the saddle / carriage that was already drawn gets a number of its own.
Runs before glossary.py (term links) and callouts.py (which part a number highlights). Every replacement must match."""
import os, re
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(SITE)
MT = "machine-tools/"

def lead(n, x1, y1, x2, y2):
    return (f'<line class="leadl" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/><circle class="leadd" cx="{x1}" cy="{y1}" r="2.2"/>'
            f'<circle class="bal" cx="{x2}" cy="{y2}" r="9"/><text x="{x2}" y="{y2 + 4}" text-anchor="middle" class="balt">{n}</text>')
def li(n, name, text): return f'<li><span class="no">{n}</span><div><b>{name}</b><span>{text}</span></div></li>'
def P(cls, pts): return f'<path class="{cls}" d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + 'Z"/>'

def housing():
    """the guide housing of the saddle around the ram, in the same projection as the page's drawing
    (X runs (25, 6.8), Y runs (26.5, -16), Z is straight up)"""
    H = 44
    A, B, C = (385.3, 123.7), (410.3, 130.5), (436.8, 114.5)
    r1, r2, r3, r4 = (392, 119.7), (414, 125.6), (428.9, 116.6), (428.9, 112.4)       # where the ram comes out of the top
    dn = lambda p: (p[0], p[1] + H)
    o = P("pts2", [A, B, C, r4, r3, r2, r1]) + P("pts3", [A, B, dn(B), dn(A)]) + P("pts4", [B, C, dn(C), dn(B)])
    # fixing bolts on the two visible faces
    for f in (.16, .84):
        for g in (.2, .8):
            for (p, q) in ((A, B), (B, C)):
                x, y = p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f + H * g
                o += P("bg", [(x - 1.1, y), (x, y - 1.4), (x + 1.1, y), (x, y + 1.4)])
    o += f'<path class="gr" d="M{r1[0]} {r1[1]}L{r2[0]} {r2[1]}L{r3[0]} {r3[1]}M{B[0]} {B[1]}L{B[0]} {B[1] + H}M{A[0]} {A[1]}L{B[0]} {B[1]}L{C[0]} {C[1]}"/>'
    pts = [A, dn(A), dn(B), dn(C), C, r4, r3, r2, r1, A]
    return o + '<path class="el" d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + '"/>'

def after_part(svg, k, extra):
    """insert after the k-th outline (class="el") of the drawing"""
    pos = [m.end() for m in re.finditer(r'<path class="el"[^>]*/>', svg)]
    return svg[:pos[k]] + extra + svg[pos[k]:]

def edit(page, fn):
    path = f"{MT}{page}/index.html"
    s = open(path, encoding="utf-8").read()
    i = s.index('<div class="anat">'); j = s.index("</ol>", i) + 5
    a = fn(s[i:j]); assert a != s[i:j], page
    open(path, "w", encoding="utf-8").write(s[:i] + a + s[j:])

def dcmc(a):
    for old, new in ((7, 8), (6, 7), (5, 6)):
        n = a.count(f'class="balt">{old}</text>'); assert n == 1, (old, n)
        a = a.replace(f'class="balt">{old}</text>', f'class="balt">{new}</text>').replace(f'<span class="no">{old}</span>', f'<span class="no">{new}</span>')
    a = after_part(a, 26, housing())
    a = a.replace("</svg>", lead(5, 424, 131.5, 616, 131.5) + "</svg>", 1)
    k = a.index('<li><span class="no">6</span>')
    return a[:k] + li(5, "サドル", 'ラムを抱えて、クロスレールの上を左右（Y）に動く台。<a href="/machine-tools/guide/saddle/">サドルの役割</a>') + a[k:]

def add_last(n, name, text, x1, y1, x2, y2):
    def f(a):
        assert f'<span class="no">{n - 1}</span>' in a and f'<span class="no">{n}</span>' not in a
        a = a.replace("</svg>", lead(n, x1, y1, x2, y2) + "</svg>", 1)
        return a[:-5] + li(n, name, text) + "</ol>"
    return f

edit("double-column-machining-center", dcmc)
edit("vertical-turning-lathe", add_last(8, "サドル", 'ラムを抱えて、クロスレールの上を左右（X）に動く。<a href="/machine-tools/guide/saddle/">サドルの役割</a>', 340, 140, 616, 110))
edit("cnc-lathe", add_last(10, "往復台（サドル）", '刃物台を載せて、主軸と平行（Z）に動く台。<a href="/machine-tools/guide/saddle/">サドルの役割</a>', 404, 160, 616, 165))

# the text of the double-column page: say what carries the ram
path = MT + "double-column-machining-center/index.html"
s = open(path, encoding="utf-8").read()
FIX = [("クロスレールに沿って左右（Y軸）に、ラム（主軸を収めた角柱）が上下（Z軸）に動く。",
        "クロスレールに沿って左右（Y軸）に、ラム（主軸を収めた角柱）が上下（Z軸）に動く。このとき、クロスレールの前面で左右に動きながら<b>ラムを抱えている台がサドル</b>で、Y軸の案内面とZ軸の案内面の両方を持つ。ラムを長く下ろしたときの傾きや、加工面にできる段差は、サドルの案内の長さとすき間に左右される（<a href=\"/machine-tools/guide/saddle/\">サドルの役割と見方</a>）。")]
for old, new in FIX:
    t = re.sub(r"<[^>]+>", "", s)
    if old in s: s = s.replace(old, new, 1)
    else: raise SystemExit("structure_more: text not found: " + old[:24] + " / plain text has it: " + str(old in t))
open(path, "w", encoding="utf-8").write(s)
print("structure figures: saddle added on 3 pages")
