# -*- coding: utf-8 -*-
"""Drawings for the machine-elements industry (products.py): four equipment principle drawings and three parts.
Redrawn on 2026-12-01 to the level of the original drawings. House style: see iso.py.
Equipment principle drawings follow the originals: machine body in pt, tool in t (gold), workpiece in w, sections hatched (cut),
hot zones in h, motion arrows (a/af) and a few short labels (al). Part drawings carry no text."""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from iso import Scene, circle, gear_profile, rounded_rect, stadium

def ring_holes(n, R, r, a0=0.0):
    return [(R * math.cos(a0 + 2 * math.pi * i / n), R * math.sin(a0 + 2 * math.pi * i / n), r) for i in range(n)]

# ---------------------------------------------------------------- equipment (principle drawings)
def jig_grinder():
    s = Scene(52, 166, k=0.9)
    s.shadow(110, 40, 118, 9)
    s.box(0, 0, 0, 220, 86, 16, "pt")                          # bed
    s.box(16, 8, 16, 160, 70, 10, "pt", d=20)                  # table
    s.box(186, 40, 16, 34, 40, 150, "pt", d=-160)              # column
    s.box(74, 50, 140, 126, 30, 26, "pt", d=-150)              # head arm
    # workpiece: hardened plate cut open through the bore
    s.box(40, 18, 26, 64, 54, 26, "w", d=8)
    s.box(104, 18, 26, 40, 54, 26, "w", d=6)
    s.quad([(104, 18, 26), (104, 18, 52), (104, 72, 52), (104, 72, 26)], "cut", d=5)
    for (hx, hy) in [(58, 34), (58, 60), (128, 60)]:
        s.disc_on_top(hx, hy, 52, 5.5, "bg", d=4)
    s.cyl((104, 45, 26), "z", 13, 26, "w", cap=False, d=3, el=False)
    s.cyl((104, 45, 112), "z", 16, 30, "pt", d=-120)           # spindle head
    s.cyl((104, 45, 62), "z", 4, 52, "m", d=-110)              # quill
    s.cyl((106, 45, 30), "z", 7, 22, "t", d=-60)               # small wheel in the bore
    s.arc((104, 45, 146), "z", 22, 3.4, 5.6)
    s.arc((104, 45, 40), "z", 11, -0.4, 1.8)
    s.arrow((232, 60, 104), (232, 60, 64), both=True)
    s.textp((104, 45, 160), "遊星運動", anchor="middle", cls="al", dy=-4)
    s.textp((232, 60, 84), "上下", anchor="start", cls="al", dx=8)
    return s.svg("ジグ研削盤の原理図")

def profile_grinder():
    s = Scene(40, 160, k=0.92)
    s.shadow(120, 45, 120, 8)
    s.box(0, 0, 0, 236, 90, 16, "pt")                          # bed / table
    s.box(18, 12, 16, 180, 66, 10, "dk", d=10)                 # magnetic chuck
    for i in range(8):
        s.box(24 + i * 22, 14, 26, 1, 62, .4, "pt", d=9, el=False)
    prof = [(0, 0), (60, 0), (60, 30), (48, 30), (44, 22), (36, 22), (30, 36), (22, 22), (12, 22), (8, 30), (0, 30)]
    s.prism(prof, (76, 30, 26), "y", 26, "w", d=0)              # punch blank with a formed profile
    for i, (rr, w) in enumerate([(36, 6), (40, 6), (34, 5), (40, 6), (36, 6)]):   # formed wheel (profile dressed into it)
        s.cyl((106, 26 + i * 4.6, 102), "y", rr, 4.6, "t", d=-30 - i * .1)
    s.cyl((106, 18, 102), "y", 9, 8, "m", d=-29)
    s.box(200, 26, 26, 22, 30, 30, "pt", d=-5)                 # dresser
    s.cyl((211, 41, 56), "z", 3, 12, "m", r2=1, d=-6)
    s.arrow((40, -14, 16), (190, -14, 16), both=True)
    s.arc((106, 18, 102), "y", 46, 2.2, 3.6)
    s.textp((115, -14, 16), "テーブル往復", anchor="middle", cls="al", dy=20)
    return s.svg("成形研削盤の原理図")

def vacuum_furnace():
    s = Scene(30, 154, k=0.88)
    s.shadow(130, 40, 132, 9)
    s.box(10, 10, 0, 240, 60, 12, "pt")                        # base
    # chamber cut open on the front: back wall, floor, hatched section of the double wall
    s.box(20, 50, 12, 200, 8, 112, "pt", d=40)                 # back wall
    s.box(20, 10, 12, 200, 40, 8, "pt", d=30)                  # floor
    s.box(20, 10, 116, 200, 48, 8, "pt", d=-60)                # roof
    s.quad([(20, 10, 12), (220, 10, 12), (220, 10, 20), (20, 10, 20)], "cut", d=-61)
    s.quad([(20, 10, 116), (220, 10, 116), (220, 10, 124), (20, 10, 124)], "cut", d=-62)
    s.box(40, 46, 22, 130, 4, 90, "h", d=35)                   # heating elements (hot zone)
    for i in range(6):
        s.box(46 + i * 21, 44, 26, 3, 3, 84, "h", d=34)
    for i in range(3):                                         # tray of gears
        for j in range(2):
            s.cyl((70 + i * 34, 22 + j * 16, 28), "z", 10, 9, "w", hole=4, d=10 - i - j)
    s.box(52, 16, 20, 124, 34, 8, "m", d=12)                   # tray
    s.cyl((220, 34, 64), "x", 44, 14, "dk", d=-80)             # door
    s.cyl((234, 34, 64), "x", 16, 10, "m", d=-81)
    s.arrow((100, 34, 110), (100, 34, 84))
    s.arrow((150, 34, 110), (150, 34, 84))
    s.textp((125, 34, 130), "窒素ガスで急冷", anchor="middle", cls="al", dy=-6)
    return s.svg("真空熱処理炉の原理図")

def lead_tester():
    s = Scene(30, 156, k=0.92)
    s.shadow(130, 40, 124, 7)
    s.box(0, 0, 0, 258, 84, 16, "pt")                          # granite bed
    s.box(6, 30, 16, 26, 26, 40, "pt", d=10)                   # headstock
    s.box(220, 30, 16, 26, 26, 40, "pt", d=4)                  # tailstock
    s.cyl((32, 43, 46), "x", 9, 188, "w", d=0)                 # ball-screw shaft
    for i in range(20):
        s.cyl((44 + i * 8.4, 43, 46), "x", 9.4, 2.4, "dk", cap=False, d=-1)
    s.box(44, 6, 16, 170, 10, 4, "m", d=-30)                   # guide
    s.box(110, 2, 20, 30, 18, 16, "pt", d=-35)                 # measuring carriage
    s.box(122, 14, 36, 6, 6, 10, "t", d=-36)                   # probe in the groove
    s.box(236, -4, 16, 14, 16, 16, "dk", d=-40)                # laser interferometer
    s.line((140, 10, 28), (236, 10, 28), "laserl")
    s.arc((32, 43, 46), "x", 16, 1.0, 2.8)
    s.arrow((110, -16, 16), (160, -16, 16))
    s.textp((24, 43, 70), "1回転", anchor="middle", cls="al", dy=-4)
    s.textp((135, -16, 16), "1リードの移動を測る", anchor="middle", cls="al", dy=20)
    return s.svg("リード測定機の原理図")

# ---------------------------------------------------------------- parts (no text)
def precision_jig():
    s = Scene(44, 150, k=0.92)
    s.shadow(120, 50, 124, 10)
    s.prism(rounded_rect(240, 110, 6), (120, 55, 0), "z", 20, "w", holes=[(-108, -46, 3), (108, -46, 3), (-108, 46, 3), (108, 46, 3)], d=40)   # base plate
    s.prism(rounded_rect(150, 76, 4), (110, 55, 20), "z", 14, "w", holes=[(-20, 0, 9), (30, 0, 9)], d=30)                                    # sub plate
    for (x, y) in [(52, 30), (52, 80), (168, 30), (168, 80)]:                              # rest pads
        s.cyl((x, y, 34), "z", 6, 4, "m", d=20 - x / 100)
    s.cyl((70, 55, 34), "z", 5, 14, "m", r2=4, d=18)                                       # round locating pin
    s.prism([(-5, -2.4), (5, -2.4), (5, 2.4), (-5, 2.4)], (150, 55, 34), "z", 14, "m", d=17)   # diamond pin
    for (x, y, dd) in [(214, 24, 5), (214, 86, -10), (14, 86, -5)]:                        # hydraulic swing clamps
        s.cyl((x, y, 20), "z", 11, 30, "dk", d=dd)
        s.cyl((x, y, 50), "z", 4, 8, "m", d=dd - 1)
        s.prism(stadium(30, 5), (x - 15, y, 58), "z", 7, "m", holes=[(15, 0, 2.2)], d=dd - 2)
    for x in (100, 140):                                                                   # drill-bushing plate on posts
        s.cyl((x, 18, 34), "z", 5, 40, "m", d=-20 - x / 100)
    s.prism(rounded_rect(70, 16, 3), (120, 18, 74), "z", 8, "w", holes=[(-16, 0, 4), (0, 0, 4), (16, 0, 4)], d=-30)
    return s.svg("高精度治具の模式図")

def press_die():
    s = Scene(52, 162, k=0.9)
    s.shadow(116, 44, 122, 10)
    s.prism(rounded_rect(240, 100, 5), (116, 50, 0), "z", 22, "w", d=40)                    # lower die set
    s.prism(rounded_rect(170, 60, 3), (116, 50, 22), "z", 16, "w", holes=[(-60, 0, 6), (-30, 0, 6), (0, 0, 7), (30, 0, 7), (60, -10, 4), (60, 10, 4)], d=30)  # die plate
    s.box(20, 38, 38, 196, 24, 1.6, "cu", d=20)                                            # strip being punched
    for (x, y, dd) in [(8, 8, 25), (224, 8, 0), (8, 92, 10), (224, 92, -20)]:             # guide posts
        s.cyl((x, y, 22), "z", 6, 96, "m", d=dd)
        s.cyl((x, y, 22), "z", 9, 8, "w", d=dd + 1)
    s.prism(rounded_rect(240, 100, 5), (116, 50, 118), "z", 22, "w", d=-80)                # upper die set (lifted)
    for i, x in enumerate((56, 86, 116, 146)):                                             # punches
        s.cyl((x, 50, 74), "z", 6 if i < 2 else 7, 44, "m", d=-60 - i)
    s.prism(rounded_rect(170, 60, 3), (116, 50, 104), "z", 14, "w", d=-70)                 # punch plate
    return s.svg("精密プレス金型（順送）の模式図")

def forming_rolls():
    s = Scene(44, 178, k=0.8)
    s.shadow(126, 40, 126, 10)
    def roll(z, upper, dd):
        s.cyl((0, 40, z), "x", 10, 250, "m", d=dd + 3)                                    # shaft
        prof = [(56, 20, 30, 30), (76, 20, 30, 42), (96, 24, 42, 42), (120, 20, 42, 30), (140, 20, 30, 30)] if not upper else \
               [(56, 20, 38, 38), (76, 20, 38, 26), (96, 24, 26, 26), (120, 20, 26, 38), (140, 20, 38, 38)]
        for i, (x, L, r1, r2) in enumerate(prof):
            s.cyl((x, 40, z), "x", r1, L, "w", r2=r2, d=dd - i * .1)
        s.cyl((40, 40, z), "x", 16, 16, "w", d=dd + 1)                                    # spacer collars
        s.cyl((160, 40, z), "x", 16, 16, "w", holes=[(0, 0, 10.5)], d=dd - 1)
    roll(52, False, 10)
    roll(125, True, -20)
    return s.svg("フォーミングロールの模式図")

ALL = {
 "jig-grinder": jig_grinder, "profile-grinder": profile_grinder,
 "vacuum-heat-treatment-furnace": vacuum_furnace, "lead-measuring-machine": lead_tester,
 "precision-jig": precision_jig, "precision-press-die": press_die, "roll-forming-rolls": forming_rolls,
}

if __name__ == "__main__":
    site = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    head = open(site + "/parts/img/piston.svg", encoding="utf-8").read()
    head = head[:head.index("</defs></svg>") + len("</defs></svg>")].replace('<svg xmlns="http://www.w3.org/2000/svg" class="ilu " viewBox="0 0 320 200">', "")
    import glob
    css = sorted(glob.glob(site + "/assets/site.*.css"))[-1].replace(site, "")
    XS = '<svg xmlns="http://www.w3.org/2000/svg" class='
    cells = ""
    for k, fn in ALL.items():
        svg = fn().replace("<svg class=", XS, 1).replace(">", ">" + head, 1)
        cells += f'<figure style="width:420px;display:inline-block;margin:4px;background:#f2f2f0">{svg}<figcaption>{k}</figcaption></figure>'
    open(site + "/_preview_draw.html", "w", encoding="utf-8").write(f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><link rel="stylesheet" href="{css}"></head><body style="width:1320px;font:12px sans-serif">{cells}</body></html>')
    print("preview: /_preview_draw.html")
