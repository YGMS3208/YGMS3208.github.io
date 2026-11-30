# -*- coding: utf-8 -*-
"""Isometric drawings of the parts in the industries added on 2026-11-30 (industries.py).
Same kit and face classes as drawings.py; each part ends up as /parts/img/<slug>.svg and on its part page."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from iso import Scene

def wing_rib():
    s = Scene(40, 150, k=0.95)
    s.shadow(110, 40, 112, 8)
    s.box(0, 0, 0, 220, 80, 5, "w")                       # web
    for (x0, x1) in [(0, 55), (55, 110), (110, 165), (165, 220)]:
        s.disc_on_top((x0 + x1) / 2 + 1.5, 40, 5, 15, "dk", d=10)   # lightening holes
    s.box(0, 0, 5, 220, 3, 20, "w", d=-30)               # front flange
    s.box(0, 77, 5, 220, 3, 20, "w", d=40)               # back flange
    for x in (0, 55, 110, 165, 217):
        s.box(x, 3, 5, 3, 74, 20, "w", d=-x / 40)        # stiffeners
    s.textp((110, 0, 25), "厚板から9割を削り取る", anchor="middle", cls="al", dy=30)
    return s.svg("主翼リブ（一体削り出し）の模式図")

def landing_gear():
    s = Scene(110, 170, k=0.95)
    s.shadow(40, 40, 70, 8)
    s.box(10, 30, 128, 60, 20, 14, "m", d=-60)            # top trunnion block
    s.cyl((0, 40, 135), "x", 7, 80, "m", d=-61)           # trunnion pin
    s.cyl((40, 40, 60), "z", 15, 75, "m", d=-40)          # main fitting (cylinder)
    s.cyl((40, 40, 18), "z", 10, 44, "t", d=-30)          # sliding piston (coated)
    s.cyl((-30, 40, 14), "x", 7, 140, "t", d=-20)         # axle
    s.cyl((-34, 40, 14), "x", 30, 22, "dk", d=-10)        # wheel (left, dark tyre)
    s.cyl((92, 40, 14), "x", 30, 22, "dk", d=-50)         # wheel (right)
    s.box(58, 36, 40, 26, 8, 6, "m", d=-45)               # torque link
    s.box(58, 36, 62, 26, 8, 6, "m", d=-46)
    s.textp((40, 40, 30), "溶射でつくる摺動面", anchor="end", cls="al", dx=-60, dy=-30)
    return s.svg("ランディングギア（主脚）の模式図")

def blisk():
    s = Scene(160, 118, k=1.0)
    s.shadow(0, 0, 100, 18)
    R0, R1, H = 46, 86, 16
    s.cyl((0, 0, 0), "z", R0, H, "m", hole=16, n=40, d=0)
    n = 22
    for i in range(n):
        a = 2 * math.pi * i / n; tw = 0.42
        p = lambda r, z, t: s.p(r * math.cos(a + t), r * math.sin(a + t), z)
        quad = [p(R0, 2, -0.05), p(R1, 2, -0.05 + tw * .3), p(R1, H - 2, 0.05 + tw * .3), p(R0, H - 2, 0.05)]
        d = s.depth(R1 * math.cos(a) * .8, R1 * math.sin(a) * .8, H / 2)
        cls = "ts1" if math.sin(a) < -0.2 else "ts3" if math.cos(a) > 0 else "ts2"
        s.add(d, s.path(quad, cls))
    s.textp((0, -R1, 0), "翼とディスクが一体", anchor="middle", cls="al", dy=40)
    return s.svg("ブリスク（一体翼車）の模式図")

def hydraulic_cylinder():
    s = Scene(34, 128, k=1.0)
    s.shadow(120, 40, 120, 8)
    s.cyl((10, 40, 40), "x", 6, 18, "m", hole=0, d=10)     # bottom clevis
    s.cyl((22, 40, 40), "x", 26, 140, "m", d=0)            # tube
    s.cyl((162, 40, 40), "x", 20, 12, "m", d=-5)           # head (gland)
    s.cyl((174, 40, 40), "x", 9, 70, "t", d=-8)            # rod (hard chrome)
    s.cyl((244, 40, 40), "x", 14, 14, "m", hole=0, d=-12)  # rod eye
    for x in (40, 150):
        s.cyl((x, 40, 66), "z", 5, 8, "m", d=-2 - x / 100)  # ports
    s.textp((250, 40, 49), "硬質クロムめっきのロッド", anchor="end", cls="al", dy=-22)
    s.textp((90, 40, 66), "ホーニングした内面", anchor="middle", cls="al", dy=-14)
    return s.svg("油圧シリンダの模式図")

def slewing_bearing():
    s = Scene(160, 118, k=1.0)
    s.shadow(0, 0, 104, 22)
    s.cyl((0, 0, 0), "z", 96, 16, "m", hole=78, n=48, d=5)          # outer ring with gear teeth
    for i in range(40):
        a = 2 * math.pi * i / 40
        s.disc_on_top(99 * math.cos(a), 99 * math.sin(a), 8, 2.5, "m", n=8, d=-1 + math.sin(a))
    s.cyl((0, 0, 2), "z", 76, 18, "t", hole=60, n=48, d=0)          # inner ring
    for i in range(16):
        a = 2 * math.pi * (i + .5) / 16
        s.disc_on_top(68 * math.cos(a), 68 * math.sin(a), 20, 2.6, "dk", n=10, d=-3)
    s.textp((0, -96, 8), "外歯車と一体の外輪", anchor="middle", cls="al", dy=26)
    return s.svg("旋回ベアリング（旋回輪）の模式図")

def final_drive():
    s = Scene(70, 120, k=1.0)
    s.shadow(90, 40, 104, 14)
    s.cyl((0, 40, 50), "x", 26, 50, "m", d=10)            # hydraulic motor
    s.cyl((50, 40, 50), "x", 54, 60, "m", d=0)            # reducer housing
    s.cyl((110, 40, 50), "x", 64, 14, "pt", hole=0, d=-10)  # sprocket hub flange
    for i in range(10):
        a = 2 * math.pi * (i + .5) / 10
        s.cyl((124, 40 + 50 * math.cos(a), 50 + 50 * math.sin(a)), "x", 3.4, 4, "dk", d=-21)
    s.textp((80, 40, 104), "遊星歯車が中に2段", anchor="middle", cls="al", dy=-4)
    return s.svg("走行減速機（遊星歯車式）の模式図")

def railway_wheel():
    s = Scene(150, 112, k=1.0)
    s.shadow(0, 40, 90, 12)
    s.cyl((-12, 40, 0), "x", 90, 4, "m", cap=False, d=3)     # flange (behind the tread)
    s.cyl((-8, 40, 0), "x", 84, 14, "m", cap=False, d=2)     # rim with tread
    s.cyl((-2, 40, 0), "x", 76, 4, "pt", d=1)                 # web (disc face)
    s.cyl((-20, 40, 0), "x", 30, 36, "t", hole=14, d=0)      # hub (bore)
    s.textp((10, 40, 84), "踏面とフランジ", anchor="start", cls="al", dx=10)
    return s.svg("鉄道車輪の模式図")

def railway_axle():
    s = Scene(28, 128, k=1.0)
    s.shadow(130, 40, 130, 6)
    segs = [(0, 22, 9, "t"), (22, 20, 13, "t"), (42, 26, 15, "m"), (68, 124, 12, "m"), (192, 26, 15, "m"), (218, 20, 13, "t"), (238, 22, 9, "t")]
    for i, (x, L, r, mat) in enumerate(segs):
        s.cyl((x, 40, 40), "x", r, L, mat, d=-i)
    s.textp((11, 40, 52), "軸受座", anchor="middle", cls="al", dy=-10)
    s.textp((55, 40, 58), "車輪座", anchor="middle", cls="al", dy=-10)
    s.textp((130, 40, 54), "高周波焼入れ・研削", anchor="middle", cls="al", dy=-10)
    return s.svg("鉄道車軸の模式図")

def bogie_frame():
    s = Scene(40, 150, k=0.95)
    s.shadow(110, 48, 116, 10)
    s.box(0, 0, 10, 230, 16, 26, "m", d=-20)              # side frame (front)
    s.box(0, 84, 10, 230, 16, 26, "m", d=40)              # side frame (back)
    for x in (80, 134):
        s.box(x, 16, 14, 18, 68, 18, "m", d=10 - x / 100) # cross beams
    for (x, y) in [(22, 8), (208, 8), (22, 92), (208, 92)]:
        s.cyl((x, y, 36), "z", 9, 10, "pt", d=-30 + y / 4)  # axle-spring seats
    for (x, y) in [(115, 8), (115, 92)]:
        s.cyl((x, y, 36), "z", 13, 8, "t", d=-31 + y / 4)  # air-spring seats
    s.textp((115, 0, 36), "溶接した鋼板の骨組み", anchor="middle", cls="al", dy=44)
    return s.svg("台車枠の模式図")

def hip_stem():
    s = Scene(120, 176, k=1.1)
    s.shadow(30, 30, 46, 6)
    s.cyl((30, 30, 0), "z", 5, 110, "t", r2=13, d=0)      # tapered stem
    s.box(20, 24, 104, 22, 12, 14, "t", d=-2)             # shoulder
    s.cyl((40, 30, 118), "x", 5.5, 26, "t", r2=4.5, d=-4)  # neck with 12/14 taper
    s.cyl((64, 30, 118), "x", 15, 18, "w", d=-6)           # ceramic head
    s.textp((30, 30, 60), "表面にチタン溶射", anchor="end", cls="al", dx=-14)
    s.textp((52, 30, 118), "テーパで骨頭を固定", anchor="middle", cls="al", dy=-24)
    return s.svg("人工股関節ステムの模式図")

def bone_screw():
    s = Scene(40, 118, k=1.0)
    s.shadow(110, 40, 110, 6)
    s.cyl((20, 40, 40), "x", 5, 170, "t", r2=2, d=0)       # core
    for i in range(24):
        x = 40 + i * 6
        s.cyl((x, 40, 40), "x", 8.5 - i * .14, 1.6, "t", d=-.1 - i * .01)  # thread ridges
    s.cyl((2, 40, 40), "x", 11, 18, "t", d=1)               # head
    s.textp((110, 40, 52), "スレッドワーリングで削るねじ", anchor="middle", cls="al", dy=-8)
    return s.svg("骨接合スクリューの模式図")

def dental_implant():
    s = Scene(150, 172, k=1.6)
    s.shadow(20, 20, 30, 4)
    s.cyl((20, 20, 0), "z", 3, 44, "t", r2=5, d=0)          # tapered body
    for i in range(9):
        s.cyl((20, 20, 6 + i * 4.2), "z", 4.2 + i * .14, 1.2, "t", d=-.1 - i * .01)
    s.cyl((20, 20, 44), "z", 5.2, 4, "t", d=-1)            # collar
    s.cyl((20, 20, 48), "z", 3.4, 14, "pt", r2=2.6, d=-2)   # abutment
    s.textp((20, 20, 22), "粗面化した表面", anchor="start", cls="al", dx=16)
    return s.svg("歯科インプラントの模式図")

def rv_reducer():
    s = Scene(160, 128, k=1.0)
    s.shadow(0, 0, 96, 22)
    s.cyl((0, 0, 0), "z", 84, 34, "m", hole=0, n=48, d=5)  # case (pin gear inside)
    for i in range(18):
        a = 2 * math.pi * i / 18
        s.disc_on_top(76 * math.cos(a), 76 * math.sin(a), 34, 2.4, "dk", n=8, d=-1)
    s.cyl((0, 0, 34), "z", 58, 12, "t", n=48, d=-2)        # output flange
    for i in range(3):
        a = 2 * math.pi * i / 3 + .5
        s.disc_on_top(34 * math.cos(a), 34 * math.sin(a), 46, 7, "dk", n=14, d=-3)  # crankshaft holes
    s.cyl((0, 0, 46), "z", 10, 20, "t", d=-4)               # input shaft
    s.textp((0, -84, 17), "ピン歯車のケース", anchor="middle", cls="al", dy=28)
    return s.svg("精密減速機（RV形）の模式図")

def robot_arm():
    s = Scene(90, 176, k=0.9)
    s.shadow(40, 40, 70, 10)
    s.cyl((40, 40, 0), "z", 34, 24, "m", d=10)              # base
    s.cyl((40, 40, 24), "z", 28, 22, "m", d=8)              # turret
    s.box(28, 28, 46, 24, 24, 96, "m", d=0)                  # lower arm
    s.cyl((40, 20, 142), "y", 16, 40, "m", d=-4)            # elbow
    s.box(40, 30, 132, 120, 20, 20, "m", d=-6)               # upper arm
    s.cyl((160, 40, 142), "x", 9, 26, "t", d=-8)            # wrist
    s.cyl((40, 20, 58), "y", 18, 40, "m", d=-2)              # shoulder joint
    s.textp((40, 40, 100), "軸受穴を削って仕上げる", anchor="start", cls="al", dx=30)
    return s.svg("ロボットアーム（鋳物）の模式図")

def vacuum_chamber():
    s = Scene(56, 156, k=0.95)
    s.shadow(100, 60, 110, 10)
    s.box(0, 0, 0, 200, 120, 70, "w", d=5)                  # block body
    s.disc_on_top(100, 60, 70, 46, "dk", n=40, d=-1)         # opening on top
    s.disc_on_top(100, 60, 70.2, 40, "w", n=40, d=-1.1)
    s.disc_on_top(100, 60, 70.4, 34, "dk", n=40, d=-1.2)
    s.cyl((60, -12, 35), "y", 22, 12, "m", hole=14, d=-20)  # ports
    s.cyl((140, -12, 35), "y", 16, 12, "m", hole=10, d=-21)
    s.textp((100, 60, 70), "Oリング溝とシール面", anchor="middle", cls="al", dy=-60)
    return s.svg("半導体製造装置の真空チャンバの模式図")

ALL = {
 "wing-rib": wing_rib, "landing-gear": landing_gear, "blisk": blisk,
 "hydraulic-cylinder": hydraulic_cylinder, "slewing-bearing": slewing_bearing, "final-drive": final_drive,
 "railway-wheel": railway_wheel, "railway-axle": railway_axle, "bogie-frame": bogie_frame,
 "hip-stem": hip_stem, "bone-screw": bone_screw, "dental-implant": dental_implant,
 "rv-reducer": rv_reducer, "robot-arm": robot_arm, "vacuum-chamber": vacuum_chamber,
}
