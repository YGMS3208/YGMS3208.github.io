# -*- coding: utf-8 -*-
"""Isometric drawing kit that emits the same face classes as the site's illustrations.

House style (the original drawings in /parts/img are the reference — match them):
  * side faces use the shaded classes <mat>s1 (lit) … <mat>s4 (dark); the visible end face uses the material's gradient
    class (w = steel, m = bright steel, alu = aluminium, t = gold/titanium, dk = dark, bg = holes and recesses);
  * every part is closed with an outline path class="el" (silhouette, visible end, far rim) — the teardown animation
    and the crisp look both depend on it;
  * curved surfaces use 48–64 facets; real features are drawn (teeth, holes, bolts, chamfers, steps, ribs);
  * the part fills about two thirds of the 320×200 frame, sits on one soft shadow, and carries no text.
Primitives: box, cyl (any axis, frustum, bore, holes on the end face), prism (any 2-D profile extruded along any
axis, with holes), ball, quad, plus the older helpers (disc_on_top, shadow, arrow, arc, text)."""
import math

EX = (0.985, 0.180)    # +x : right, slightly down
EY = (0.792, -0.608)   # +y : depth, up-right
VIEW = (0.30, -0.80, 0.52)          # toward the viewer (+x, -y, +z visible)
LIGHT = (-0.35, -0.55, 0.76)

def f(v): return f"{v:.1f}".rstrip("0").rstrip(".")
def _dot(a, b): return sum(a[i] * b[i] for i in range(3))
def _cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def _norm(a):
    L = math.sqrt(_dot(a, a)) or 1
    return (a[0] / L, a[1] / L, a[2] / L)
_AX = {"x": ((1, 0, 0), (0, 1, 0), (0, 0, 1)), "y": ((0, 1, 0), (1, 0, 0), (0, 0, 1)), "z": ((0, 0, 1), (1, 0, 0), (0, 1, 0))}
def basis(axis):
    """axis: 'x' | 'y' | 'z' or a 3-vector. Returns (a, u, v): the axis and two unit vectors across it."""
    if isinstance(axis, str): return _AX[axis]
    a = _norm(axis); t = (0, 0, 1) if abs(a[2]) < 0.9 else (1, 0, 0)
    u = _norm(_cross(t, a)); v = _cross(a, u)
    return a, u, v
def shade(n):
    """lighting suffix 1 (lit) … 4 (dark) for an outward normal"""
    lum = _dot(_norm(n), LIGHT)
    return 1 if lum > .45 else 2 if lum > .05 else 3 if lum > -.35 else 4
def circle(r, n=40, a0=0.0):
    return [(r * math.cos(a0 + 2 * math.pi * i / n), r * math.sin(a0 + 2 * math.pi * i / n)) for i in range(n)]
def gear_profile(z, r_root, r_tip, tip=.38, root=.42):
    """a spur-gear outline (trapezoid teeth) in the u-v plane, counter-clockwise"""
    pts = []
    for i in range(z):
        a = 2 * math.pi * i / z; p = 2 * math.pi / z
        q = [(0.0, r_root), (root / 2, r_root), (.5 - tip / 2, r_tip), (.5 + tip / 2, r_tip), (1 - root / 2, r_root)]
        for fr, r in q:
            pts.append((r * math.cos(a + fr * p), r * math.sin(a + fr * p)))
    return pts
def rounded_rect(w, h, r, n=6):
    """rectangle centred on 0 with rounded corners, counter-clockwise"""
    out = []
    for cx, cy, a0 in ((w / 2 - r, -h / 2 + r, -math.pi / 2), (w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, math.pi / 2), (-w / 2 + r, -h / 2 + r, math.pi)):
        for i in range(n + 1):
            a = a0 + (math.pi / 2) * i / n
            out.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return out
def stadium(L, r, n=14):
    """a slot / link outline: two half circles joined by straight lines, centred on 0, along u"""
    out = []
    for i in range(n + 1):
        a = -math.pi / 2 + math.pi * i / n; out.append((L / 2 + r * math.cos(a), r * math.sin(a)))
    for i in range(n + 1):
        a = math.pi / 2 + math.pi * i / n; out.append((-L / 2 + r * math.cos(a), r * math.sin(a)))
    return out

class Scene:
    def __init__(s, ox, oy, k=1.0, dy=0.55):
        s.ox, s.oy, s.k, s.dy = ox, oy, k, dy
        s.items = []          # (depth, svg)
        s.over = []           # drawn last (arrows, text)
        s.under = []          # drawn first (shadows)
    def p(s, x, y, z):
        k = s.k
        return (s.ox + k * (x * EX[0] + y * s.dy * EY[0]), s.oy + k * (x * EX[1] + y * s.dy * EY[1] - z))
    def pts(s, P): return " ".join(f"{f(a)},{f(b)}" for a, b in P)
    def path(s, P, cls, extra=""):
        d = "M" + " L".join(f"{f(a)} {f(b)}" for a, b in P) + "Z"
        return f'<path class="{cls}"{extra} d="{d}"/>'
    def lines(s, segs, cls="el"):
        """segments in 3-D: [(p0, p1, …), …] -> one outline path"""
        d = "".join("M" + " L".join(f"{f(a)} {f(b)}" for a, b in (s.p(*q) for q in seg)) for seg in segs if len(seg) > 1)
        return f'<path class="{cls}" d="{d}"/>' if d else ""
    def depth(s, x, y, z):  # larger = farther from viewer
        return -(x * VIEW[0] + y * VIEW[1] + z * VIEW[2])
    def add(s, d, svg): s.items.append((d, svg))

    # --- solids ---
    def box(s, x, y, z, dx, dy, dz, mat, d=None, el=True):
        P = s.p
        front = [P(x, y, z), P(x + dx, y, z), P(x + dx, y, z + dz), P(x, y, z + dz)]
        right = [P(x + dx, y, z), P(x + dx, y + dy, z), P(x + dx, y + dy, z + dz), P(x + dx, y, z + dz)]
        top = [P(x, y, z + dz), P(x + dx, y, z + dz), P(x + dx, y + dy, z + dz), P(x, y + dy, z + dz)]
        svg = s.path(front, f"{mat}s2 x") + s.path(right, f"{mat}s4 x") + s.path(top, mat, ' fill-rule="evenodd"')
        if el:
            c = [(x, y, z), (x + dx, y, z), (x + dx, y + dy, z), (x + dx, y + dy, z + dz), (x, y + dy, z + dz), (x, y, z + dz)]
            svg += s.lines([c + [c[0]], [(x + dx, y, z + dz), (x, y, z + dz)], [(x + dx, y, z + dz), (x + dx, y, z)], [(x + dx, y, z + dz), (x + dx, y + dy, z + dz)]])
        s.add(d if d is not None else s.depth(x + dx / 2, y + dy / 2, z + dz / 2), svg)

    def prism(s, prof, c, axis, L, mat, holes=(), d=None, cap=True, el=True, holemat="bg", edges=25, light=False):
        """extrude a 2-D outline prof [(u, v), …] (any winding) from point c along axis by L.
        holes: [(u, v, r)] round holes, or lists of (u, v) points, cut through the visible end face."""
        a, u, v = basis(axis)
        P3 = lambda q, t: tuple(c[j] + a[j] * t + u[j] * q[0] + v[j] * q[1] for j in range(3))
        area = sum(prof[i][0] * prof[(i + 1) % len(prof)][1] - prof[(i + 1) % len(prof)][0] * prof[i][1] for i in range(len(prof)))
        if area < 0: prof = prof[::-1]
        n = len(prof); A = [P3(q, 0) for q in prof]; Bq = [P3(q, L) for q in prof]
        faces, vis, nrm = [], [], []
        for i in range(n):
            j = (i + 1) % n
            du, dv = prof[j][0] - prof[i][0], prof[j][1] - prof[i][1]
            nv = tuple(dv * u[q] - du * v[q] for q in range(3)); nrm.append(nv)
            ok = _dot(_norm(nv), VIEW) > 0.02; vis.append(ok)
            if ok:
                mid = [(A[i][q] + Bq[j][q]) / 2 for q in range(3)]
                faces.append((s.depth(*mid), s.path([s.p(*A[i]), s.p(*A[j]), s.p(*Bq[j]), s.p(*Bq[i])], f"{mat}s{shade(nv)}")))
        svg = "".join(x for _, x in sorted(faces, key=lambda t: -t[0]))
        near = Bq if _dot(a, VIEW) > 0 else A; far = A if near is Bq else Bq; tnear = L if near is Bq else 0
        segs = []
        if cap:
            hp = ""
            for h in holes:
                ring = [(h[0] + h[2] * math.cos(2 * math.pi * i / 24), h[1] + h[2] * math.sin(2 * math.pi * i / 24)) for i in range(24)] if len(h) == 3 and not isinstance(h[0], tuple) else list(h)
                R3 = [P3(q, tnear) for q in ring]
                hp += s.path([s.p(*q) for q in R3], holemat); segs.append(R3 + [R3[0]])
            svg += s.path([s.p(*q) for q in near], mat, ' fill-rule="evenodd"') + hp
            segs.append(near + [near[0]])
        if el:
            for i in range(n):
                j = (i + 1) % n
                if vis[i] and not light: segs.append([far[i], far[j]])
                if vis[i] != vis[i - 1] and not light: segs.append([A[i], Bq[i]])
                elif vis[i] and vis[i - 1] and not light:
                    ca = _dot(_norm(nrm[i]), _norm(nrm[i - 1]))
                    if ca < math.cos(math.radians(edges)): segs.append([A[i], Bq[i]])
            svg += s.lines(segs)
        if d is None:
            cu = sum(q[0] for q in prof) / n; cv = sum(q[1] for q in prof) / n
            d = s.depth(*P3((cu, cv), L / 2))
        s.add(d, svg)

    def cyl(s, c, axis, r, L, mat, n=56, d=None, cap=True, hole=0, holemat="bg", r2=None, holes=(), el=True, wall=None):
        """cylinder (or frustum, r2 = radius at the far end) from centre c along axis ('x','y','z' or a vector)."""
        r2 = r if r2 is None else r2
        a, u, v = basis(axis)
        def ring(t, rr):
            return [tuple(c[j] + a[j] * t + rr * (math.cos(2 * math.pi * i / n) * u[j] + math.sin(2 * math.pi * i / n) * v[j]) for j in range(3)) for i in range(n)]
        A, B = ring(0, r), ring(L, r2)
        faces, vis = [], []
        slope = (r - r2) / L if L else 0
        for i in range(n):
            j = (i + 1) % n
            ang = 2 * math.pi * (i + .5) / n
            nv = tuple(math.cos(ang) * u[q] + math.sin(ang) * v[q] + slope * a[q] for q in range(3))
            ok = _dot(_norm(nv), VIEW) > 0.0; vis.append(ok)
            if ok: faces.append(s.path([s.p(*A[i]), s.p(*A[j]), s.p(*B[j]), s.p(*B[i])], f"{mat}s{shade(nv)}"))
        vis_end = _dot(a, VIEW) > 0
        capring, rr, t = (B, r2, L) if vis_end else (A, r, 0)
        farring = A if vis_end else B
        svg = "".join(faces)
        segs = []
        if cap:
            svg += s.path([s.p(*q) for q in capring], mat, ' fill-rule="evenodd"')
            for hr_, hu, hv in ([(hole, 0, 0)] if hole else []) + [(h[2], h[0], h[1]) for h in holes]:
                hr = [tuple(c[j] + a[j] * t + hu * u[j] + hv * v[j] + hr_ * (math.cos(2 * math.pi * i / 32) * u[j] + math.sin(2 * math.pi * i / 32) * v[j]) for j in range(3)) for i in range(32)]
                svg += s.path([s.p(*q) for q in hr], holemat); segs.append(hr + [hr[0]])
                if hr_ == hole and hole and (wall or (wall is None and hole > 18)):
                    sgn = -1 if vis_end else 1; depth_ = wall if isinstance(wall, (int, float)) and not isinstance(wall, bool) else L * .9
                    for i in range(32):
                        j = (i + 1) % 32; ang = 2 * math.pi * (i + .5) / 32
                        nin = tuple(-(math.cos(ang) * u[q] + math.sin(ang) * v[q]) for q in range(3))
                        if _dot(nin, VIEW) <= 0: continue
                        q0, q1 = hr[i], hr[j]
                        q2 = tuple(q1[k] + sgn * a[k] * depth_ for k in range(3)); q3 = tuple(q0[k] + sgn * a[k] * depth_ for k in range(3))
                        svg += s.path([s.p(*q0), s.p(*q1), s.p(*q2), s.p(*q3)], f"{mat}s{min(4, shade(nin) + 1)}")
            segs.append(capring + [capring[0]])
        if el:
            for i in range(n):
                j = (i + 1) % n
                if vis[i]:
                    segs.append([farring[i], farring[j]])
                    if not cap: segs.append([capring[i], capring[j]])
                if vis[i] != vis[i - 1]: segs.append([A[i], B[i]])
            svg += s.lines(segs)
        mid = [c[q] + a[q] * L / 2 for q in range(3)]
        s.add(d if d is not None else s.depth(*mid), svg)

    def ball(s, c, r, cls="ball", d=None):
        x, y = s.p(*c); R = r * s.k
        s.add(d if d is not None else s.depth(*c), f'<circle class="{cls}" cx="{f(x)}" cy="{f(y)}" r="{f(R)}"/><circle class="el" cx="{f(x)}" cy="{f(y)}" r="{f(R)}"/>')

    def quad(s, pts3, cls, d=None, el=True):
        """any flat polygon given in 3-D (for slanted faces, blades, windows)"""
        svg = s.path([s.p(*q) for q in pts3], cls) + (s.lines([list(pts3) + [pts3[0]]]) if el else "")
        if d is None: d = s.depth(*[sum(q[i] for q in pts3) / len(pts3) for i in range(3)])
        s.add(d, svg)

    def disc_on_top(s, cx, cy, z, r, cls="bg", n=28, d=None):
        P = [s.p(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n), z) for i in range(n)]
        s.add(d if d is not None else s.depth(cx, cy, z) - .01, s.path(P, cls))

    def shadow(s, cx, cy, rx, ry):
        x, y = s.p(cx, cy, 0)
        s.under.append(f'<ellipse class="sh" cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}"/>')

    # --- annotations (equipment principle drawings only; part drawings carry no text) ---
    def arrow(s, a, b, both=False):
        (x1, y1), (x2, y2) = s.p(*a), s.p(*b)
        out = [f'<line class="a" x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}"/>']
        def head(xa, ya, xb, yb):
            L = math.hypot(xb - xa, yb - ya) or 1; ux, uy = (xb - xa) / L, (yb - ya) / L
            tip = (xb + ux * 3.5, yb + uy * 3.5); bx, by = xb - ux * 3, yb - uy * 3
            return f'<polygon class="af" points="{f(tip[0])},{f(tip[1])} {f(bx - uy * 3.6)},{f(by + ux * 3.6)} {f(bx + uy * 3.6)},{f(by - ux * 3.6)}"/>'
        out.append(head(x1, y1, x2, y2))
        if both: out.append(head(x2, y2, x1, y1))
        s.over.append("".join(out))
    def arc(s, c, axis, r, a0, a1, n=18):
        _, u, v = basis(axis)
        P = [s.p(*[c[j] + r * (math.cos(a) * u[j] + math.sin(a) * v[j]) for j in range(3)]) for a in [a0 + (a1 - a0) * i / n for i in range(n + 1)]]
        d = "M" + " L".join(f"{f(a)} {f(b)}" for a, b in P)
        (xa, ya), (xb, yb) = P[-2], P[-1]
        L = math.hypot(xb - xa, yb - ya) or 1; ux, uy = (xb - xa) / L, (yb - ya) / L
        tip = (xb + ux * 3.5, yb + uy * 3.5); bx, by = xb - ux * 2.5, yb - uy * 2.5
        s.over.append(f'<path class="a" d="{d}"/><polygon class="af" points="{f(tip[0])},{f(tip[1])} {f(bx - uy * 3.6)},{f(by + ux * 3.6)} {f(bx + uy * 3.6)},{f(by - ux * 3.6)}"/>')
    def line(s, a, b, cls="hl"):
        (x1, y1), (x2, y2) = s.p(*a), s.p(*b)
        s.over.append(f'<line class="{cls}" x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}"/>')
    def text(s, x, y, t, anchor="middle", cls=""):
        c = f' class="{cls}"' if cls else ""
        s.over.append(f'<text x="{f(x)}" y="{f(y)}" text-anchor="{anchor}"{c}>{t}</text>')
    def textp(s, P3, t, dx=0, dy=0, anchor="middle", cls=""):
        x, y = s.p(*P3); s.text(x + dx, y + dy, t, anchor, cls)

    def svg(s, label, w=320, h=200):
        body = "".join(s.under) + "".join(v for _, v in sorted(s.items, key=lambda t: -t[0])) + "".join(s.over)
        return f'<svg class="ilu " viewBox="0 0 {w} {h}" role="img" aria-label="{label}">{body}</svg>'
