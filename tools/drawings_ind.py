# -*- coding: utf-8 -*-
"""Isometric drawings of the parts added on 2026-11-30 (industries.py), redrawn on 2026-12-01 to the level of the
original drawings in /parts/img: real features, shaded faces, outlines on every part, the part filling the frame, no text.
House style: see the docstring of iso.py. Preview: python3 tools/drawings_ind.py → /_preview_ind.html (not committed)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from iso import Scene, circle, gear_profile, rounded_rect, stadium

def rot(prof, ang, du=0.0, dv=0.0):
    c, s_ = math.cos(ang), math.sin(ang)
    return [(du + u * c - v * s_, dv + u * s_ + v * c) for u, v in prof]
def link(p0, p1, r, n=12):
    """stadium outline between two points (u, v)"""
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    return rot(stadium(L, r, n), ang, (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
def ring_holes(n, R, r, a0=0.0):
    return [(R * math.cos(a0 + 2 * math.pi * i / n), R * math.sin(a0 + 2 * math.pi * i / n), r) for i in range(n)]

# ---------------------------------------------------------------- aerospace
def wing_rib():
    s = Scene(36, 150, k=0.98)
    s.shadow(122, 30, 124, 10)
    C = 236
    def half(x):
        t = x / C
        return 190 * (0.2969 * math.sqrt(t) - 0.126 * t - 0.3516 * t * t + 0.2843 * t ** 3 - 0.1015 * t ** 4)
    zc = lambda x: 40 + 9 * math.sin(math.pi * x / C)
    xs = [C * (1 - math.cos(math.pi * i / 40)) / 2 for i in range(41)]
    up = [(x, zc(x) + half(x)) for x in xs]; lo = [(x, zc(x) - half(x)) for x in xs]
    web = up + lo[::-1][1:-1]
    holes = [(x, zc(x), half(x) * .58) for x in (46, 96, 146)] + [(194, zc(194), half(194) * .5)]
    s.prism(web, (0, 2, 0), "y", 3, "alu", holes=holes, d=12)
    for x in (22, 71, 121, 168, 212):                        # stiffeners, toward the viewer
        s.prism([(x, zc(x) - half(x) + 1), (x + 3, zc(x) - half(x) + 1), (x + 3, zc(x) + half(x) - 1), (x, zc(x) + half(x) - 1)], (0, -9, 0), "y", 11, "alu", d=2 - x / 300)
    band_u = up + [(x, z + 3) for x, z in up[::-1]]
    band_l = [(x, z - 3) for x, z in lo] + lo[::-1]
    s.prism(band_l, (0, -12, 0), "y", 30, "alu", d=-6)          # lower flange
    s.prism(band_u, (0, -12, 0), "y", 30, "alu", d=-8)          # upper flange
    for x in (40, 90, 140, 186):                                # stringer cut-outs in the upper flange
        s.disc_on_top(x, 3, zc(x) + half(x) + 3.05, 4.2, "bg", d=-9)
    return s.svg("主翼リブ（一体削り出し）の模式図")

def landing_gear():
    s = Scene(150, 172, k=0.9)
    s.shadow(0, 20, 120, 12)
    for xw, dd in ((-70, -10), (70, -40)):                     # wheels: tyre, rim, hub
        s.cyl((xw - 14, 20, 34), "x", 34, 28, "dk", d=dd + 2)
        s.cyl((xw - 15, 20, 34), "x", 22, 30, "w", holes=ring_holes(8, 14, 2.2), d=dd + 1)
        s.cyl((xw + 14, 20, 34), "x", 9, 6, "m", d=dd)
    s.cyl((-64, 20, 34), "x", 8, 128, "m", cap=False, d=-15)    # axle
    s.box(-14, 8, 24, 28, 24, 22, "w", d=-20)                  # axle yoke
    s.cyl((0, 20, 44), "z", 12, 50, "m", d=-22)                # sliding piston (coated)
    s.cyl((0, 20, 92), "z", 17, 64, "w", d=-24)                # main fitting (outer cylinder)
    s.cyl((0, 20, 88), "z", 19, 6, "w", d=-23)                 # gland nut
    s.cyl((-58, 20, 160), "x", 10, 116, "w", d=-30)            # trunnion
    for xe in (-62, 54):
        s.cyl((xe, 20, 160), "x", 14, 8, "w", hole=5, d=-31 - xe / 200)
    s.prism(link((0, 150), (34, 128), 7), (0, 10, 0), "y", 8, "w", holes=[(34, 128, 3.2)], d=-26)   # side-brace lug
    s.prism(link((0, 120), (-16, 100), 5), (0, -2, 0), "y", 5, "w", holes=[(-16, 100, 2.2)], d=-27)  # torque links
    s.prism(link((-16, 100), (0, 62), 5), (0, -2, 0), "y", 5, "w", holes=[(0, 62, 2.2)], d=-28)
    return s.svg("ランディングギア（主脚）の模式図")

def blisk():
    from iso import shade, VIEW
    s = Scene(160, 104, k=0.94)
    s.shadow(0, 0, 112, 28)
    R0, R1, H = 50, 96, 30
    n = 24
    for i in range(n):
        a = 2 * math.pi * i / n
        def P(r, da, z): return (r * math.cos(a + da), r * math.sin(a + da), z)
        # pressure side and suction side of a twisted blade, a little apart, so it reads as a solid airfoil
        for side, off in ((0, 0.0), (1, 0.035)):
            q = [P(R0, -0.13 + off, 4), P(R1, -0.03 + off, 2), P(R1, 0.24 + off, H), P(R0, 0.13 + off, H - 2)]
            e1 = [q[1][j] - q[0][j] for j in range(3)]; e2 = [q[3][j] - q[0][j] for j in range(3)]
            nv = (e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0])
            if sum(nv[j] * VIEW[j] for j in range(3)) < 0: nv = tuple(-x for x in nv)
            s.quad(q, f"ws{min(4, shade(nv) + side)}", d=s.depth(*P((R0 + R1) / 2, 0.06, H / 2)) - side * .01)
        s.quad([P(R1, -0.03, 2), P(R1, 0.005, 2), P(R1, 0.275, H), P(R1, 0.24, H)], "ws2", d=s.depth(*P(R1, 0.1, H / 2)) - .02)   # tip
    s.cyl((0, 0, 2), "z", R0 + 1, H - 4, "w", d=s.depth(0, 0, 10) + 34)            # rim between the blades
    s.cyl((0, 0, -6), "z", 40, H + 14, "w", hole=13, holes=ring_holes(12, 27, 2.6), d=s.depth(0, 0, 10) + 33)   # disc hub
    return s.svg("ブリスク（一体翼車）の模式図")

# ---------------------------------------------------------------- construction machinery
def hydraulic_cylinder():
    s = Scene(22, 126, k=0.86)
    s.shadow(150, 30, 150, 10)
    s.cyl((0, 18, 30), "y", 15, 24, "w", hole=7.5, d=20)                  # cap-end eye (pin bore)
    s.cyl((0, 18.5, 30), "y", 9, 25, "m", hole=6, d=19)                   # spherical bearing
    s.cyl((12, 30, 30), "x", 22, 16, "w", d=18)                           # end cap
    s.cyl((28, 30, 30), "x", 27, 150, "w", d=10)                          # tube
    for x in (36, 162):                                                   # ports with fittings
        s.cyl((x, 30, 54), "z", 7, 6, "w", d=4 - x / 400)
        s.prism(circle(6, 6), (x, 30, 60), "z", 6, "m", holes=[(0, 0, 3)], d=3 - x / 400)
    s.cyl((178, 30, 30), "x", 27, 4, "w", r2=24, d=-4)                    # chamfer to the head
    s.cyl((182, 30, 30), "x", 24, 16, "w", holes=ring_holes(4, 17, 2.2, .3), d=-5)   # head (gland)
    s.cyl((198, 30, 30), "x", 10.5, 72, "m", d=-6)                        # rod
    s.cyl((268, 30, 30), "x", 12, 10, "w", d=-7)                          # rod-end neck
    s.cyl((290, 18, 30), "y", 15, 24, "w", hole=7.5, d=-12)               # rod eye
    s.cyl((290, 18.5, 30), "y", 9, 25, "m", hole=6, d=-13)
    return s.svg("油圧シリンダの模式図")

def slewing_bearing():
    s = Scene(160, 104, k=0.98)
    s.shadow(0, 0, 112, 28)
    s.prism(gear_profile(52, 90, 100, tip=.30, root=.34), (0, 0, 0), "z", 18, "w", holes=[(0, 0, 80)] + ring_holes(26, 85.5, 1.9), d=20, light=True)
    s.cyl((0, 0, -1), "z", 79, 23, "w", hole=56, holes=ring_holes(24, 68, 2.4, .13), d=10)
    for a in (0.6, 2.7, 4.8):                                             # grease nipples
        s.cyl((62 * math.cos(a), 62 * math.sin(a), 22), "z", 2.6, 5, "m", d=5)
    return s.svg("旋回ベアリング（旋回輪）の模式図")

def final_drive():
    s = Scene(40, 116, k=0.82)
    s.shadow(110, 40, 130, 16)
    s.cyl((0, 40, 60), "x", 32, 40, "w", d=40)                            # hydraulic motor
    for zz in (90, 30):
        s.prism(circle(6, 6), (14, 40, zz + (4 if zz > 60 else -10)), "z", 6, "m", holes=[(0, 0, 3)], d=38)
    s.cyl((40, 40, 60), "x", 44, 10, "w", d=35)                           # motor flange
    s.cyl((50, 40, 60), "x", 58, 52, "w", d=30)                           # rotating case
    for k in range(3):                                                    # ribs on the case
        s.cyl((60 + k * 14, 40, 60), "x", 60, 3, "w", d=29 - k)
    s.cyl((102, 40, 60), "x", 70, 10, "w", holes=ring_holes(16, 63, 2.4), d=20)          # sprocket flange
    s.prism(gear_profile(21, 70, 86, tip=.22, root=.30), (112, 40, 60), "x", 16, "w", holes=[(0, 0, 50)] + ring_holes(12, 60, 3), d=10, light=True)
    s.cyl((128, 40, 60), "x", 46, 10, "m", holes=[(0, 0, 4)] + ring_holes(8, 36, 2), d=5)  # end cover
    return s.svg("走行減速機（遊星歯車式）の模式図")

# ---------------------------------------------------------------- railway
def railway_wheel():
    s = Scene(130, 102, k=0.98)
    s.shadow(0, 30, 96, 14)
    s.cyl((-26, 30, 0), "x", 88, 6, "w", d=30)                            # flange (back)
    s.cyl((-20, 30, 0), "x", 80, 30, "w", r2=78, d=20)                    # rim with tread
    s.cyl((-12, 30, 0), "x", 72, 14, "w", r2=34, cap=False, d=10)         # dished web
    s.cyl((-24, 30, 0), "x", 30, 46, "w", hole=17, d=0)                   # hub (bore)
    return s.svg("鉄道車輪の模式図")

def railway_axle():
    s = Scene(18, 118, k=0.8)
    s.shadow(165, 30, 170, 8)
    seg = [(0, 26, 12, 12, "m"), (26, 4, 12, 15, "w"), (30, 12, 15, 15, "w"), (42, 4, 15, 19, "w"), (46, 30, 19, 19, "m"),
           (76, 10, 19, 15, "w"), (86, 34, 15, 15, "w"), (120, 30, 18, 18, "m"), (150, 70, 15, 15, "w"),
           (220, 10, 15, 19, "w"), (230, 30, 19, 19, "m"), (260, 4, 19, 15, "w"), (264, 12, 15, 15, "w"), (276, 4, 15, 12, "w"), (280, 26, 12, 12, "m")]
    for i, (x, L, r1, r2, m) in enumerate(seg):
        last = i == len(seg) - 1
        s.cyl((x, 30, 30), "x", r1, L, m, r2=r2, d=-i, holes=([(0, 0, 2)] + ring_holes(3, 7, 1.6, .5)) if last else ())
    return s.svg("鉄道車軸の模式図")

def bogie_frame():
    s = Scene(24, 146, k=0.9)
    s.shadow(122, 56, 130, 14)
    side = [(0, 30), (54, 30), (78, 12), (162, 12), (186, 30), (240, 30), (240, 52), (186, 52), (166, 38), (74, 38), (54, 52), (0, 52)]
    for yy, dd in ((96, 30), (0, -30)):
        s.prism(side, (0, yy, 0), "y", 18, "w", d=dd)
        s.box(-2, yy - 2, 6, 24, 22, 24, "w", d=dd - 1)          # axle-box guides
        s.box(218, yy - 2, 6, 24, 22, 24, "w", d=dd - 2)
        s.cyl((10, yy + 9, 52), "z", 9, 5, "m", hole=3, d=dd - 3)   # axle-spring caps
        s.cyl((230, yy + 9, 52), "z", 9, 5, "m", hole=3, d=dd - 4)
        s.cyl((120, yy + 9, 38), "z", 17, 6, "m", hole=6, d=dd - 5)  # air-spring seat
    for x in (96, 144):                                           # transoms (pipes)
        s.cyl((x, 18, 22), "y", 9, 78, "w", cap=False, d=0 - x / 100)
        s.box(x - 7, 34, 4, 14, 10, 18, "w", d=-1 - x / 100)     # motor / brake brackets
    return s.svg("台車枠の模式図")

# ---------------------------------------------------------------- medical
def hip_stem():
    s = Scene(118, 184, k=0.92)
    s.shadow(20, 10, 46, 7)
    prof = [(16, 0), (22, 0), (30, 40), (38, 90), (44, 118), (40, 130), (22, 136), (6, 132), (-2, 118), (4, 90), (10, 40)]
    s.prism(prof, (0, 0, 0), "y", 14, "w", d=10)
    coat = [(36, 84), (44, 118), (40, 130), (22, 136), (6, 132), (-2, 118), (4, 84)]
    s.prism(coat, (0, -0.6, 0), "y", 15.2, "gw", d=8)
    a = (-0.62, 0, 0.78)
    s.cyl((20, 7, 132), a, 8, 22, "w", d=4)                        # neck
    s.cyl((20 - .62 * 22, 7, 132 + .78 * 22), a, 6.2, 14, "m", r2=5.2, d=2)   # 12/14 trunnion
    s.ball((20 - .62 * 46, 7, 132 + .78 * 46), 22, "ball", d=0)    # ceramic head
    return s.svg("人工股関節ステムの模式図")

def bone_screw():
    s = Scene(28, 112, k=1.12)
    s.shadow(110, 20, 118, 6)
    s.cyl((0, 20, 30), "x", 1, 14, "t", r2=4.6, d=20)              # self-tapping tip
    x = 12; i = 0
    while x < 168:
        rr = min(8.6, 3 + (x - 12) * 0.5)
        s.cyl((x, 20, 30), "x", 4.6, 3.4, "t", r2=rr, d=10 - i * .1)
        s.cyl((x + 3.4, 20, 30), "x", rr, 1.6, "t", r2=4.6, d=9.9 - i * .1)
        x += 5.4; i += 1
    s.cyl((168, 20, 30), "x", 4.6, 6, "t", r2=6, d=-5)
    hexs = [(4.2 * math.cos(math.pi / 3 * k + math.pi / 6), 4.2 * math.sin(math.pi / 3 * k + math.pi / 6)) for k in range(6)]
    s.cyl((174, 20, 30), "x", 10, 9, "t", r2=9.4, d=-6)
    s.prism(circle(9.4, 48), (183, 20, 30), "x", 1.6, "t", holes=[hexs], d=-7)
    return s.svg("骨接合スクリューの模式図")

def dental_implant():
    s = Scene(136, 186, k=2.0)
    s.shadow(10, 10, 34, 5)
    s.cyl((10, 10, 0), "z", 2, 6, "w", r2=5, d=10)                   # apex
    z = 6; i = 0
    while z < 40:
        r_core = 5 + (z - 6) * 0.05
        s.cyl((10, 10, z), "z", r_core, 2.4, "w", r2=r_core + 2.2, d=9 - i * .1)
        s.cyl((10, 10, z + 2.4), "z", r_core + 2.2, 1.2, "w", r2=r_core, d=8.9 - i * .1)
        z += 3.6; i += 1
    s.cyl((10, 10, 40), "z", 6.8, 4, "m", r2=7.2, d=2)               # polished collar
    hexs = [(10 + 2.6 * math.cos(math.pi / 3 * k), 10 + 2.6 * math.sin(math.pi / 3 * k)) for k in range(6)]
    s.prism(circle(7.2, 48), (10, 10, 44), "z", 0.8, "m", holes=[[(u - 10, v - 10) for u, v in hexs]], d=1)
    s.cyl((10, 10, 54), "z", 6.2, 4, "w", d=-2)                      # abutment (shown lifted)
    s.cyl((10, 10, 58), "z", 6.2, 14, "w", r2=4.4, hole=1.8, d=-3)
    return s.svg("歯科インプラントの模式図")

# ---------------------------------------------------------------- robots & semiconductor equipment
def rv_reducer():
    s = Scene(160, 116, k=1.04)
    s.shadow(0, 0, 112, 30)
    s.cyl((0, 0, 0), "z", 92, 10, "w", holes=ring_holes(16, 86, 2.4, .1), d=20)   # mounting flange of the case
    s.cyl((0, 0, 10), "z", 78, 30, "w", d=15)                                       # case (pin gear inside)
    s.cyl((0, 0, 40), "z", 66, 2, "dk", d=12)                                       # oil seal
    s.cyl((0, 0, 42), "z", 64, 14, "m", hole=16, holes=ring_holes(8, 52, 2.6, .2) + ring_holes(3, 34, 7, .55), d=10)   # output flange
    s.cyl((0, 0, 56), "z", 15, 3, "w", hole=10, d=5)
    return s.svg("精密減速機（RV形）の模式図")

def robot_arm():
    s = Scene(110, 186, k=0.82)
    s.shadow(30, 30, 86, 14)
    s.cyl((30, 30, 0), "z", 46, 14, "w", holes=ring_holes(8, 40, 2.4), d=40)        # base
    s.cyl((30, 30, 14), "z", 36, 30, "m", d=36)                                    # J1 turret
    s.cyl((62, 30, 30), "x", 14, 26, "w", d=34)                                    # J1 motor
    s.cyl((30, 6, 64), "y", 30, 48, "m", d=30)                                     # J2 housing
    s.cyl((30, -2, 64), "y", 16, 8, "w", d=31)                                     # J2 motor
    s.prism(link((0, 0), (14, 104), 22), (30, 10, 64), "y", 40, "m", d=22)         # lower arm
    s.cyl((44, 6, 168), "y", 26, 48, "m", d=18)                                    # elbow
    s.cyl((16, 30, 168), "x", 15, 22, "w", d=19)                                   # J3 motor (behind the elbow)
    s.prism(link((0, 0), (122, 6), 17), (44, 14, 168), "y", 32, "m", d=10)         # upper arm
    s.cyl((182, 30, 174), "x", 15, 14, "w", d=4)                                   # wrist
    s.cyl((196, 30, 174), "x", 12, 8, "m", d=3)
    s.cyl((204, 30, 174), "x", 13, 4, "w", hole=4, holes=ring_holes(6, 9, 1.4), d=2)   # tool flange
    return s.svg("ロボットアーム（鋳物）の模式図")

def vacuum_chamber():
    s = Scene(160, 132, k=0.98)
    s.shadow(0, 0, 118, 30)
    R = 92; N = 8; a0 = math.pi / 8
    oct_ = circle(R, N, a0)
    s.prism(oct_, (0, 0, 0), "z", 64, "alu", cap=False, d=30)
    s.prism(circle(R - 4, N, a0), (0, 0, 64), "z", 10, "alu", holes=[(0, 0, 44)] + ring_holes(16, 54, 2.4) + [(-60, 20, 9), (30, 62, 9)], d=20)
    s.cyl((0, 0, 74), "z", 41, 8, "m", hole=0, holes=[(0, 0, 18)] + ring_holes(8, 32, 2), d=10)       # top window flange
    from iso import VIEW
    for k in range(N):                                         # slit-valve ports on the side faces facing the viewer
        p0 = (R * math.cos(a0 + 2 * math.pi * k / N), R * math.sin(a0 + 2 * math.pi * k / N))
        p1 = (R * math.cos(a0 + 2 * math.pi * (k + 1) / N), R * math.sin(a0 + 2 * math.pi * (k + 1) / N))
        mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
        nx, ny = mx / math.hypot(mx, my), my / math.hypot(mx, my)
        if nx * VIEW[0] + ny * VIEW[1] <= 0.05: continue
        tx, ty = (p1[0] - p0[0]) / 2, (p1[1] - p0[1]) / 2
        def P(fx, z, out): return (mx + tx * fx + nx * out, my + ty * fx + ny * out, z)
        s.quad([P(-.62, 22, 3), P(.62, 22, 3), P(.62, 44, 3), P(-.62, 44, 3)], "ms2", d=-k)
        s.quad([P(-.46, 28, 3.1), P(.46, 28, 3.1), P(.46, 38, 3.1), P(-.46, 38, 3.1)], "bg", d=-k - .1)
    return s.svg("半導体製造装置の真空チャンバの模式図")

ALL = {
 "wing-rib": wing_rib, "landing-gear": landing_gear, "blisk": blisk,
 "hydraulic-cylinder": hydraulic_cylinder, "slewing-bearing": slewing_bearing, "final-drive": final_drive,
 "railway-wheel": railway_wheel, "railway-axle": railway_axle, "bogie-frame": bogie_frame,
 "hip-stem": hip_stem, "bone-screw": bone_screw, "dental-implant": dental_implant,
 "rv-reducer": rv_reducer, "robot-arm": robot_arm, "vacuum-chamber": vacuum_chamber,
}

if __name__ == "__main__":
    import glob, re
    site = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    head = open(site + "/parts/img/piston.svg", encoding="utf-8").read()
    head = head[:head.index("</defs></svg>") + len("</defs></svg>")]
    head = head.replace('<svg xmlns="http://www.w3.org/2000/svg" class="ilu " viewBox="0 0 320 200">', "")
    names = sys.argv[1:] or list(ALL)
    base = ["piston", "crankshaft", "transmission-gear", "hub-bearing"]
    cells = "".join(f'<figure style="width:420px;display:inline-block;margin:4px;background:#f2f2f0"><img src="/parts/img/{b}.svg" style="width:100%"><figcaption>{b}（基準）</figcaption></figure>' for b in base[:2])
    for k in names:
        svg = ALL[k]().replace('<svg class="ilu "', '<svg xmlns="http://www.w3.org/2000/svg" class="ilu "', 1).replace(">", ">" + head, 1)
        open(f"/tmp/_pv_{k}.svg", "w").write(svg)
        cells += f'<figure style="width:420px;display:inline-block;margin:4px;background:#f2f2f0">{svg}<figcaption>{k}</figcaption></figure>'
    open(site + "/_preview_ind.html", "w", encoding="utf-8").write(f'<!doctype html><html lang="ja"><head><meta charset="utf-8"></head><body style="width:1300px;font:12px sans-serif">{cells}</body></html>')
    print("preview: /_preview_ind.html")
