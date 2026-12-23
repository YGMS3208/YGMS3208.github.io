/* 3D viewers for the atlas.
   A page asks for one with <figure class="m3d" data-3d="<scene>" data-*="…">; app.js loads this module
   when the figure comes near and calls mount(figure). Each scene builds a small, procedurally modelled
   mechanism that moves the way the real one does. Look and feel follow the site's isometric drawings:
   orthographic camera at the isometric angle, light steel with dark outlines, blue for what moves.
   Rules: see CLAUDE.md (3D section). */
import {
  WebGLRenderer, Scene, OrthographicCamera, Group, Mesh, LineSegments, Line, LineLoop, EdgesGeometry, BufferGeometry,
  BoxGeometry, CylinderGeometry, SphereGeometry, TorusGeometry, ConeGeometry, ExtrudeGeometry, LatheGeometry, TubeGeometry,
  CircleGeometry, PlaneGeometry, Shape, Path, Curve, Vector2, Vector3, Box3, Sphere, Color, MeshStandardMaterial,
  MeshBasicMaterial, LineBasicMaterial, LineDashedMaterial, HemisphereLight, DirectionalLight, CanvasTexture,
  Float32BufferAttribute, MathUtils, DoubleSide, SRGBColorSpace
} from "three";

const TAU = Math.PI * 2;
const RM = matchMedia("(prefers-reduced-motion: reduce)");

/* ---------- look ---------- */
function css(name, fb){ const v = getComputedStyle(document.documentElement).getPropertyValue(name).trim(); return v || fb; }
function palette(){
  const dark = matchMedia("(prefers-color-scheme: dark)").matches && document.documentElement.getAttribute("data-theme") !== "light"
    || document.documentElement.getAttribute("data-theme") === "dark";
  return {
    dark,
    ink: css("--ink", dark ? "#EFEDE7" : "#161512"),
    accent: css("--accent", dark ? "#86A0FF" : "#25459A"),
    mark: css("--mark", dark ? "#E07150" : "#B8401F"),
    steel: dark ? "#9aa3ad" : "#d9dee3",
    steel2: dark ? "#7d8691" : "#b9c1c9",
    iron: dark ? "#5d646d" : "#8e959d",
    paint: dark ? "#6f7d70" : "#c9d3c4",
    warm: dark ? "#8c7f69" : "#e6dcc8",
    edge: dark ? "#0b0b0a" : "#2b2a27"
  };
}
function mats(P){
  const std = (c, o = {}) => new MeshStandardMaterial(Object.assign({ color: new Color(c), roughness: .55, metalness: .18 }, o));
  return {
    steel: std(P.steel), steel2: std(P.steel2), iron: std(P.iron, { roughness: .7 }), paint: std(P.paint, { roughness: .8, metalness: .05 }),
    warm: std(P.warm, { roughness: .85, metalness: 0 }),
    accent: std(P.accent, { roughness: .45, metalness: .25 }),
    ball: std(P.mark, { roughness: .3, metalness: .35 }),
    glass: std(P.steel, { transparent: true, opacity: .22, depthWrite: false, side: DoubleSide }),
    edge: new LineBasicMaterial({ color: new Color(P.edge), transparent: true, opacity: P.dark ? .55 : .5 }),
    edgeSoft: new LineBasicMaterial({ color: new Color(P.edge), transparent: true, opacity: .16 }),
    line: new LineBasicMaterial({ color: new Color(P.accent) }),
    pitch: new MeshBasicMaterial({ color: new Color(P.mark) }),
    dash: new LineDashedMaterial({ color: new Color(P.accent), dashSize: .18, gapSize: .12 })
  };
}
/* a mesh with the drawing's outline */
function part(geo, mat, M, edges = 30, soft){
  const g = new Group(), m = new Mesh(geo, mat); g.add(m);
  if(edges !== false){ const e = new LineSegments(new EdgesGeometry(geo, edges), soft ? M.edgeSoft : M.edge); g.add(e); }
  g.userData.mesh = m; return g;
}
function at(o, x, y, z){ o.position.set(x, y, z); return o; }
/* soft contact shadow, like the ellipse under every drawing */
function shadow(w, d){
  const c = document.createElement("canvas"); c.width = c.height = 128; const x = c.getContext("2d");
  const gr = x.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, "rgba(0,0,0,.30)"); gr.addColorStop(.55, "rgba(0,0,0,.10)"); gr.addColorStop(1, "rgba(0,0,0,0)");
  x.fillStyle = gr; x.fillRect(0, 0, 128, 128);
  const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace;
  const m = new Mesh(new PlaneGeometry(w, d), new MeshBasicMaterial({ map: t, transparent: true, depthWrite: false }));
  m.rotation.x = -Math.PI / 2; m.renderOrder = -1; m.userData.noFit = true; return m;
}
/* a curved arrow round an axis (for rotary axes) */
function arcArrow(r, M, span = 1.3, thick = .035){
  const g = new Group();
  const tor = new Mesh(new TorusGeometry(r, thick, 8, 48, span), M.accent); g.add(tor);
  const cone = new Mesh(new ConeGeometry(thick * 3.2, thick * 9, 16), M.accent);
  cone.position.set(r * Math.cos(span), r * Math.sin(span), 0); cone.rotation.z = span; g.add(cone);
  return g;
}
function straightArrow(len, M, thick = .03){
  const g = new Group();
  const shaft = new Mesh(new CylinderGeometry(thick, thick, len, 10), M.accent); g.add(shaft);
  for(const s of [1, -1]){ const c = new Mesh(new ConeGeometry(thick * 3.2, thick * 9, 16), M.accent); c.position.y = s * len / 2; if(s < 0) c.rotation.z = Math.PI; g.add(c); }
  return g;
}

/* ---------- scenes ---------- */
/* each scene: (M, P, opts) -> { root, labels:[{text, obj, at:Vector3, key?}], update(t, dt), toggles?:[{label, on, set(on)}], fit? } */
const SCENES = {};

/* Involute gear pair. data-z1, data-z2 (teeth), data-helix (deg, 0 = spur), data-toggle="helix" */
function gearShape(z, m, alpha){
  const r = m * z / 2, rb = r * Math.cos(alpha), ra = r + m, rf = r - 1.25 * m;
  const inv = a => Math.tan(a) - a;
  const half = Math.PI / (2 * z) + inv(alpha);
  const N = 7, pts = [];
  const flank = (c, side) => {
    const out = [], r0 = Math.max(rf, rb);
    for(let k = 0; k <= N; k++){
      const rr = r0 + (ra - r0) * k / N, a = Math.acos(Math.min(1, rb / rr));
      const ang = c + side * (half - inv(a)); out.push([rr, ang]);
    }
    if(rf < rb) out.unshift([rf, out[0][1]]);
    return out;
  };
  for(let i = 0; i < z; i++){
    const c = TAU * i / z;
    const L = flank(c, -1), R = flank(c, 1).reverse();
    L.forEach(p => pts.push(p));
    const a0 = L[L.length - 1][1], a1 = R[0][1];
    for(let k = 1; k < 3; k++){ pts.push([ra, a0 + (a1 - a0) * k / 3]); }
    R.forEach(p => pts.push(p));
    const n0 = R[R.length - 1][1]; /* root arc up to the next tooth's left flank */
    const nl = flank(TAU * (i + 1) / z, -1)[0][1];
    for(let k = 1; k < 4; k++){ pts.push([rf, n0 + (nl - n0) * k / 4]); }
  }
  const s = new Shape(pts.map(([rr, a]) => new Vector2(rr * Math.cos(a), rr * Math.sin(a))));
  const hole = new Path(); hole.absarc(0, 0, Math.max(r * .28, m * 1.6), 0, TAU, true); s.holes.push(hole);
  return { shape: s, r, ra, rf };
}
function gearMesh(z, m, width, helixDeg, M, mat){
  const { shape, r, ra } = gearShape(z, m, 20 * Math.PI / 180);
  const geo = new ExtrudeGeometry(shape, { depth: width, bevelEnabled: false, steps: helixDeg ? 10 : 1, curveSegments: 4 });
  geo.translate(0, 0, -width / 2);
  if(helixDeg){
    const k = Math.tan(helixDeg * Math.PI / 180) / r, p = geo.attributes.position;
    for(let i = 0; i < p.count; i++){
      const x = p.getX(i), y = p.getY(i), zz = p.getZ(i), a = zz * k, c = Math.cos(a), s = Math.sin(a);
      p.setXY(i, x * c - y * s, x * s + y * c);
    }
    geo.computeVertexNormals();
  }
  geo.rotateX(-Math.PI / 2);
  const g = part(geo, mat, M, 35);
  /* pitch circle on the top face */
  const circ = new Mesh(new TorusGeometry(r, m * .07, 6, 96), M.pitch); circ.rotation.x = Math.PI / 2; circ.position.y = width / 2 + .01; g.add(circ);
  const hub = part(new CylinderGeometry(Math.max(r * .28, m * 1.6) * .98, Math.max(r * .28, m * 1.6) * .98, width * 2.2, 32), M.iron, M);
  g.add(hub);
  g.userData.r = r; g.userData.ra = ra;
  return g;
}
SCENES.gears = (M, P, o) => {
  const z1 = +(o.z1 || 18), z2 = +(o.z2 || 30), m = .26, w = .9;
  let helix = +(o.helix || 0);
  const root = new Group(), a = m * (z1 + z2) / 2;
  const sh = shadow(a * 2.6, a * 2.2); sh.position.set(a / 2, -w * 1.15, 0); root.add(sh);
  let g1, g2, phase2;
  const build = () => {
    if(g1){ root.remove(g1); root.remove(g2); }
    g1 = gearMesh(z1, m, w, helix, M, M.accent); g2 = gearMesh(z2, m, w, -helix, M, M.steel);
    g2.position.x = a; root.add(g1); root.add(g2);
    phase2 = Math.PI + Math.PI / z2;
  };
  build();
  const ratio = z1 / z2;
  return {
    root,
    labels: [
      { text: `駆動歯車（${z1}歯）`, at: () => new Vector3(-m * z1 / 2 * .2, w * .6, m * z1 / 2 * .9) },
      { text: `被動歯車（${z2}歯）`, at: () => new Vector3(a + m * z2 / 2 * .35, w * .6, m * z2 / 2 * .9) },
      { text: "ピッチ円（朱の線）どうしが接して転がる", at: () => new Vector3(a / 2 + m * (z1 - z2) / 4, w * .55, -m * 2), dim: true }
    ],
    note: `歯数比 ${z2}:${z1}。被動歯車は ${(ratio).toFixed(2)} 倍の速さで逆向きに回る`,
    update(t){ const th = t * .6; g1.rotation.y = th; g2.rotation.y = -th * ratio + phase2; },
    toggles: o.toggle === "helix" ? [{ label: "はすば歯車にする", on: !!helix, set(on){ helix = on ? 22 : 0; build(); } }] : null
  };
};

/* Ball screw: shaft turns, the nut moves one lead per turn, balls run round the helix and back through the return tube */
class Helix extends Curve {
  constructor(r, lead, turns, x0){ super(); this.r = r; this.lead = lead; this.turns = turns; this.x0 = x0; }
  getPoint(t, v = new Vector3()){ const a = TAU * this.turns * t; return v.set(this.x0 + this.lead * this.turns * t, this.r * Math.cos(a), this.r * Math.sin(a)); }
}
class Bez extends Curve {
  constructor(p0, p1, p2, p3){ super(); this.p = [p0, p1, p2, p3]; }
  getPoint(t, v = new Vector3()){
    const [a, b, c, d] = this.p, u = 1 - t;
    return v.set(0, 0, 0).addScaledVector(a, u * u * u).addScaledVector(b, 3 * u * u * t).addScaledVector(c, 3 * u * t * t).addScaledVector(d, t * t * t);
  }
}
SCENES.ballscrew = (M, P, o) => {
  const R = .55, lead = .5, L = 7, turns = 3, nutL = lead * turns + .5, ballR = .1;
  const root = new Group();
  root.add(at(shadow(L * 1.2, 2.4), 0, -1.35, 0));
  /* supports and motor */
  for(const s of [-1, 1]){
    const b = part(new BoxGeometry(.6, 1.6, 1.3), M.paint, M); b.position.set(s * (L / 2 + .2), -.45, 0); root.add(b);
  }
  const motor = part(new BoxGeometry(1.1, 1.1, 1.1), M.iron, M); motor.position.set(-L / 2 - 1.05, 0, 0); root.add(motor);
  /* shaft with its thread */
  const shaft = new Group(); root.add(shaft);
  const core = part(new CylinderGeometry(R * .82, R * .82, L, 40, 1), M.steel, M, 30); core.rotation.z = Math.PI / 2; shaft.add(core);
  const thread = new Mesh(new TubeGeometry(new Helix(R * .86, lead, L / lead, -L / 2), Math.round(L / lead * 40), R * .2, 8, false), M.steel2); shaft.add(thread);
  /* nut */
  const nut = new Group(); root.add(nut);
  const shell = new Mesh(new CylinderGeometry(R * 1.55, R * 1.55, nutL, 40, 1, true), M.glass); shell.rotation.z = Math.PI / 2; nut.add(shell);
  const shellE = new LineSegments(new EdgesGeometry(new CylinderGeometry(R * 1.55, R * 1.55, nutL, 40, 1, true), 30), M.edge); shellE.rotation.z = Math.PI / 2; nut.add(shellE);
  const fl = part(new CylinderGeometry(R * 2.3, R * 2.3, .22, 40), M.accent, M); fl.rotation.z = Math.PI / 2; fl.position.x = -nutL / 2 - .11; nut.add(fl);
  /* ball path in the nut's frame: helix + return tube over the top */
  const h = new Helix(R, lead, turns, -nutL / 2 + .25);
  const p0 = h.getPoint(1), p1 = h.getPoint(0);
  const top = R * 2.35;
  const ret = new Bez(p0.clone(), new Vector3(p0.x + .3, top, p0.z * .3), new Vector3(p1.x - .3, top, p1.z * .3), p1.clone());
  const retTube = new Mesh(new TubeGeometry(ret, 40, ballR * 1.6, 10, false), M.glass); nut.add(retTube);
  nut.add(new LineSegments(new EdgesGeometry(new TubeGeometry(ret, 12, ballR * 1.6, 6, false), 40), M.edgeSoft));
  const hl = h.getLength(), rl = ret.getLength(), loop = hl + rl;
  const n = Math.floor(loop / (ballR * 2.15));
  const balls = []; const bg = new SphereGeometry(ballR, 14, 10);
  for(let i = 0; i < n; i++){ const b = new Mesh(bg, M.ball); nut.add(b); balls.push(b); }
  const pt = new Vector3();
  let glass = true;
  return {
    root,
    labels: [
      { text: "ねじ軸（回る）", at: () => new Vector3(-L * .3, R * 1.1, 0) },
      { text: "ナット（進む）", obj: nut, at: () => new Vector3(-nutL / 2 - .1, -R * 2.3, 0) },
      { text: "ボール（ねじ溝を転がる）", obj: nut, at: () => new Vector3(nutL / 2, -R * .6, R * 1.4) },
      { text: "リターン経路（元の位置へ戻る）", obj: nut, at: () => new Vector3(0, top + .25, 0), dim: true },
      { text: "サーボモータ", at: () => new Vector3(-L / 2 - 1.05, .7, 0), dim: true }
    ],
    note: "ねじ軸が1回転すると、ナットはリード（ねじ1山ぶん）だけ進む。ボールはすべらずに転がり、端まで来るとリターン経路で戻る",
    update(t){
      const ang = Math.sin(t * .35) * (L - nutL - 1) / lead * Math.PI;  /* shaft angle */
      shaft.rotation.x = ang;
      nut.position.x = ang / TAU * lead;
      /* balls roll at half the relative speed */
      const s0 = ((ang / TAU) * hl / turns * .5) % loop;
      for(let i = 0; i < n; i++){
        let s = (s0 + i * loop / n) % loop; if(s < 0) s += loop;
        if(s < hl) h.getPointAt(s / hl, pt); else ret.getPointAt((s - hl) / rl, pt);
        balls[i].position.copy(pt);
      }
    },
    toggles: [{ label: "ナットを透かす", on: true, set(on){ glass = on; shell.material = on ? M.glass : M.steel2; retTube.material = on ? M.glass : M.steel2; } }]
  };
};

/* Linear guide: the block slides on the rail, balls circulate inside it */
SCENES.lguide = (M, P, o) => {
  const L = 8, bw = 1.7, bl = 2.4, rail = { w: .9, h: .8 }, ballR = .085;
  const root = new Group();
  root.add(at(shadow(L * 1.15, 2.6), 0, -.05, 0));
  const base = part(new BoxGeometry(L + .6, .3, 2.4), M.warm, M, 30, true); base.position.y = -.15; root.add(base);
  const r = part(new BoxGeometry(L, rail.h, rail.w), M.steel, M); r.position.y = rail.h / 2; root.add(r);
  for(let x = -L / 2 + .5; x < L / 2; x += 1){ const hole = new Mesh(new CylinderGeometry(.12, .12, .02, 16), M.iron); hole.position.set(x, rail.h + .005, 0); root.add(hole); }
  const block = new Group(); root.add(block);
  const by = rail.h * .45 + .55;
  const body = new Mesh(new BoxGeometry(bl, 1.1, bw), M.glass); body.position.y = by; block.add(body);
  block.add(at(new LineSegments(new EdgesGeometry(new BoxGeometry(bl, 1.1, bw)), M.edge), 0, by, 0));
  for(const s of [-1, 1]){
    const cap = part(new BoxGeometry(.18, 1.1, bw), M.accent, M); cap.position.set(s * (bl / 2 + .09), by, 0); block.add(cap);
    const seal = part(new BoxGeometry(.06, 1.0, bw * .96), M.iron, M); seal.position.set(s * (bl / 2 + .21), by - .02, 0); block.add(seal);
  }
  /* four ball loops: load row against the rail groove, return row inside the block */
  const loops = [];
  for(const side of [-1, 1]) for(const lvl of [0, 1]){
    const y = rail.h * (lvl ? .82 : .5), zl = side * (rail.w / 2 + ballR * .6), zr = side * (rail.w / 2 + .2 + lvl * .1);
    const half = bl / 2 + .02, rad = Math.abs(zr - zl) / 2, zc = (zl + zr) / 2;
    const segs = [half * 2, Math.PI * rad, half * 2, Math.PI * rad], tot = segs.reduce((a, b) => a + b);
    const at = (s, v) => {
      s = ((s % tot) + tot) % tot;
      if(s < segs[0]) return v.set(-half + s, y, zl);
      s -= segs[0];
      if(s < segs[1]){ const a = s / rad; return v.set(half + Math.sin(a) * rad, y, zc - side * Math.cos(a) * rad); }
      s -= segs[1];
      if(s < segs[2]) return v.set(half - s, y, zr);
      s -= segs[2]; const a = s / rad; return v.set(-half - Math.sin(a) * rad, y, zc + side * Math.cos(a) * rad);
    };
    const n = Math.floor(tot / (ballR * 2.2)), balls = [];
    for(let i = 0; i < n; i++){ const b = new Mesh(new SphereGeometry(ballR, 12, 8), M.ball); block.add(b); balls.push(b); }
    loops.push({ at, n, balls, tot, dir: 1 });
  }
  const v = new Vector3(); let travel = 0;
  return {
    root,
    labels: [
      { text: "レール", at: () => new Vector3(-L * .4, rail.h + .05, 0) },
      { text: "ブロック（進む）", obj: block, at: () => new Vector3(0, by + .7, 0) },
      { text: "ボール（無限に循環）", obj: block, at: () => new Vector3(-bl / 2 - .1, rail.h * .5, rail.w / 2 + .3) },
      { text: "エンドプレート・シール", obj: block, at: () => new Vector3(bl / 2 + .25, by + .45, -bw / 2), dim: true }
    ],
    note: "ブロックが進むと、レールとの間のボールは転がって後ろへ送られ、ブロック内の戻り穴を通って前へ戻る。すべりがないので軽く、精度が長く保たれる",
    update(t){
      const x = Math.sin(t * .45) * (L / 2 - bl / 2 - .6);
      travel = x; block.position.x = x;
      for(const lp of loops){
        const s0 = -x * .5 * 1;  /* balls in contact move back at half speed relative to the block */
        for(let i = 0; i < lp.n; i++){ lp.at(s0 + i * lp.tot / lp.n, v); lp.balls[i].position.copy(v); }
      }
    },
    toggles: [{ label: "ブロックを透かす", on: true, set(on){ body.material = on ? M.glass : M.steel2; } }]
  };
};

/* Trunnion-type 5-axis: A tilts the cradle, C turns the table, the tool stays upright */
SCENES.fiveaxis = (M, P, o) => {
  const root = new Group();
  root.add(at(shadow(7.5, 5.5), 0, -.02, 0));
  const bed = part(new BoxGeometry(6.4, .5, 4.2), M.paint, M); bed.position.y = .25; root.add(bed);
  for(const s of [-1, 1]){ const p = part(new BoxGeometry(.7, 2.0, 1.6), M.paint, M); p.position.set(s * 2.75, 1.5, 0); root.add(p); }
  const cradle = new Group(); cradle.position.y = 2.0; root.add(cradle);
  const cb = part(new BoxGeometry(4.3, .35, 2.2), M.steel, M); cb.position.y = -.6; cradle.add(cb);
  for(const s of [-1, 1]){ const w = part(new BoxGeometry(.35, 1.0, 2.2), M.steel, M); w.position.set(s * 2.15, -.25, 0); cradle.add(w);
    const ax = part(new CylinderGeometry(.32, .32, .5, 24), M.iron, M); ax.rotation.z = Math.PI / 2; ax.position.set(s * 2.45, 0, 0); cradle.add(ax); }
  const table = new Group(); table.position.y = -.42; cradle.add(table);
  table.add(part(new CylinderGeometry(1.45, 1.45, .28, 48), M.accent, M, 40));
  const work = new Group(); work.position.y = .14; table.add(work);
  const wk = part(new CylinderGeometry(.75, .95, .9, 6), M.warm, M); wk.position.y = .45; work.add(wk);
  const head = new Group(); root.add(head);
  const col = part(new BoxGeometry(1.0, 2.4, 1.0), M.paint, M, 30, true); col.position.set(0, 5.6, -1.9); head.add(col);
  const hs = part(new BoxGeometry(1.1, 1.5, 1.6), M.steel2, M); hs.position.set(0, 5.2, -.6); head.add(hs);
  const sp = part(new CylinderGeometry(.38, .38, .9, 32), M.steel, M); sp.position.set(0, 4.05, -.1); head.add(sp);
  const tool = part(new CylinderGeometry(.09, .09, 1.0, 16), M.iron, M); tool.position.set(0, 3.15, -.1); head.add(tool);
  const aA = arcArrow(.85, M, 1.6); aA.rotation.y = Math.PI / 2; aA.position.set(3.35, 2.0, 0); root.add(aA);
  const aC = arcArrow(1.75, M, 1.8); aC.rotation.x = -Math.PI / 2; aC.position.y = .06; table.add(aC);
  const zA = straightArrow(1.0, M); zA.position.set(.85, 4.1, -.1); head.add(zA);
  return {
    root,
    labels: [
      { text: "A軸：クレードルが傾く", at: () => new Vector3(3.35, 2.95, 0), key: "a" },
      { text: "C軸：テーブルが回る", obj: table, at: () => new Vector3(-1.4, .2, 1.2), key: "c" },
      { text: "主軸・工具（X・Y・Zで動く）", at: () => new Vector3(.9, 4.7, -.1) },
      { text: "工作物", obj: work, at: () => new Vector3(0, 1.05, 0), dim: true }
    ],
    note: "工具はまっすぐのまま、テーブル側が傾いて（A軸）回る（C軸）。工作物の5面を、段取り替えなしで工具に向けられる",
    update(t){
      cradle.rotation.x = Math.sin(t * .32) * .62;
      table.rotation.y = t * .28;
      head.position.y = Math.max(0, Math.sin(t * .64 + 1)) * .35;
    }
  };
};

/* Machining center strokes: table X, saddle Y, head Z; the box is what the tool can reach */
SCENES.strokes = (M, P, o) => {
  const sx = +(o.x || 5.2), sy = +(o.y || 3.0), sz = +(o.z || 2.6);
  const root = new Group();
  root.add(at(shadow(sx * 1.9, sy * 2.6), 0, -.02, .4));
  const bed = part(new BoxGeometry(sx * .95, .7, sy * 2.1), M.paint, M); bed.position.set(0, .35, .4); root.add(bed);
  const col = part(new BoxGeometry(1.8, 5.6, 1.6), M.paint, M); col.position.set(0, 3.5, -sy * .85); root.add(col);
  const saddle = new Group(); root.add(saddle);
  saddle.add(at(part(new BoxGeometry(sx * .55, .45, sy * .9), M.steel2, M), 0, .93, 0));
  const table = new Group(); saddle.add(table);
  table.add(at(part(new BoxGeometry(sx * .95, .35, sy * .62), M.steel, M), 0, 1.33, 0));
  for(let k = -1; k <= 1; k++){ const s = new Mesh(new BoxGeometry(sx * .95, .02, .06), M.iron); s.position.set(0, 1.51, k * sy * .18); table.add(s); }
  const work = part(new BoxGeometry(1.2, .7, 1.0), M.warm, M); work.position.set(0, 1.86, 0); table.add(work);
  const head = new Group(); root.add(head);
  head.add(at(part(new BoxGeometry(1.4, 1.6, 1.8), M.steel2, M), 0, 5.0, -sy * .3));
  const sp = part(new CylinderGeometry(.35, .35, .7, 28), M.steel, M); sp.position.set(0, 3.85, -sy * .15 + .2); head.add(sp);
  const tool = part(new CylinderGeometry(.08, .08, .7, 14), M.iron, M); tool.position.set(0, 3.15, -sy * .15 + .2); head.add(tool);
  /* reach box, drawn in dashes, fixed to the table */
  const reach = new LineSegments(new EdgesGeometry(new BoxGeometry(sx * .8, sz * .55, sy * .55)), M.dash);
  reach.computeLineDistances(); reach.position.set(0, 1.5 + sz * .55 / 2, 0); table.add(reach);
  const ax = straightArrow(sx * .5, M); ax.rotation.z = Math.PI / 2; ax.position.set(0, 1.6, sy * .45); table.add(ax);
  const ay = straightArrow(sy * .5, M); ay.rotation.x = Math.PI / 2; ay.position.set(sx * .36, 1.1, 0); saddle.add(ay);
  const az = straightArrow(1.0, M); az.position.set(.95, 4.0, -sy * .15 + .2); head.add(az);
  return {
    root,
    labels: [
      { text: "X：テーブルが左右", obj: table, at: () => new Vector3(-sx * .3, 1.6, sy * .45) },
      { text: "Y：サドルが前後", obj: saddle, at: () => new Vector3(sx * .36, .9, sy * .4) },
      { text: "Z：主軸頭が上下", obj: head, at: () => new Vector3(1.0, 4.7, -sy * .15) },
      { text: "工具が届く範囲（ストローク）", obj: table, at: () => new Vector3(-sx * .4, 1.5 + sz * .55, -sy * .27), dim: true }
    ],
    note: "ストロークは「工具が届く箱」の大きさ。工作物と治具がこの箱に収まり、テーブルや主軸頭が動いても周りに当たらないことを、干渉図で確かめる",
    update(t){
      const ph = (t * .18) % 3, e = x => .5 - .5 * Math.cos(Math.min(1, Math.max(0, x)) * Math.PI);
      const k = Math.floor(ph), f = ph - k;
      table.position.x = (k === 0 ? Math.sin(f * TAU) : 0) * sx * .24;
      saddle.position.z = (k === 1 ? Math.sin(f * TAU) : 0) * sy * .24;
      head.position.y = (k === 2 ? -Math.sin(f * Math.PI) : 0) * .9;
      this.active = ["x", "y", "z"][k];
    }
  };
};

/* Deep-groove ball bearing: inner ring turns, cage at ~0.4x, balls roll */
SCENES.bearing = (M, P, o) => {
  const rows = +(o.rows || 1), Ro = 2.0, Ri = 1.15, w = .9, br = .36, pr = (Ro + Ri) / 2 + .02, nb = 9;
  const root = new Group();
  root.add(at(shadow(5.4, 5.4), 0, -w * rows / 2 - .55, 0));
  /* outer ring with groove facing in, cut away a quarter to show the inside */
  const outerP = [new Vector2(Ro + .55, -w * rows / 2), new Vector2(Ro + .55, w * rows / 2), new Vector2(Ro, w * rows / 2)];
  const gys = rows === 1 ? [0] : [w / 2, -w / 2];
  gys.forEach(gy => { for(let k = 0; k <= 10; k++){ const a = Math.PI / 2 - Math.PI * k / 10; outerP.push(new Vector2(Ro + Math.cos(a) * br * .3, gy + Math.sin(a) * br * 1.05)); } });
  outerP.push(new Vector2(Ro, -w * rows / 2)); outerP.push(outerP[0].clone());
  const outer = part(new LatheGeometry(outerP, 64, Math.PI * .5, Math.PI * 1.5), M.steel, M, 40); root.add(outer);
  const innerP = [new Vector2(Ri - .5, -w * rows / 2), new Vector2(Ri, -w * rows / 2)];
  gys.slice().reverse().forEach(gy => { for(let k = 0; k <= 10; k++){ const a = -Math.PI / 2 + Math.PI * k / 10; innerP.push(new Vector2(Ri - Math.cos(a) * br * .3, gy + Math.sin(a) * br * 1.05)); } });
  innerP.push(new Vector2(Ri, w * rows / 2)); innerP.push(new Vector2(Ri - .5, w * rows / 2)); innerP.push(innerP[0].clone());
  const inner = new Group(); root.add(inner);
  inner.add(part(new LatheGeometry(innerP, 64), M.accent, M, 40));
  const mark = new Mesh(new BoxGeometry(.06, .02, .3), M.iron); mark.position.set(0, w * rows / 2 + .01, -(Ri - .25)); inner.add(mark);
  const cage = new Group(); root.add(cage);
  const balls = [];
  gys.forEach(gy => {
    const c = new Mesh(new TorusGeometry(pr, .04, 6, 72), M.iron); c.rotation.x = Math.PI / 2; c.position.y = gy + br * .75; cage.add(c);
    for(let i = 0; i < nb; i++){ const a = TAU * i / nb; const b = new Mesh(new SphereGeometry(br, 20, 14), M.ball); b.position.set(pr * Math.cos(a), gy, pr * Math.sin(a)); cage.add(b); balls.push(b);
      const strip = new Mesh(new BoxGeometry(.05, .05, .25), M.steel2); strip.position.set(0, br * .82, 0); b.add(strip); }
  });
  return {
    root,
    labels: [
      { text: "外輪（ハウジングに固定）", at: () => new Vector3(-(Ro + .3), w * rows / 2 + .1, 0) },
      { text: "内輪（軸と一緒に回る）", at: () => new Vector3(0, w * rows / 2 + .15, Ri - .2) },
      { text: "玉（自転しながら公転）", at: () => new Vector3(pr * .7, gys[0] + br, pr * .7) },
      { text: "保持器（玉の間隔を保つ）", at: () => new Vector3(pr * .1, gys[0] + br * .9, -pr), dim: true }
    ],
    note: "内輪が回ると、玉は自転しながら内輪のおよそ4割の速さで公転する。すべらずに転がるので、摩擦は平軸受の数分の一",
    update(t){
      const th = t * .9; inner.rotation.y = th; cage.rotation.y = th * .4;
      balls.forEach(b => { b.rotation.x = -th * (Ri / br) * .6; });
    }
  };
};

/* ---------- machine tools: data-3d="machine" data-kind="<kind>" ----------
   Every machine is built from boxes and cylinders in the same look, and its axes move one after another
   (the label of the moving axis lights up). Spindles, wheels and tables that turn all the time keep turning.
   A kind returns { root, axes:[{key, obj, k:"x"|"y"|"z"|"rx"|"ry"|"rz", amp}], spins:[{obj, k, w}], labels, note, toggles?, extra? } */
const MACHINES = {};
function mkKit(M){
  const H = Math.PI / 2;
  const B = (p, w, h, d, mat, x, y, z, soft) => { const o = at(part(new BoxGeometry(w, h, d), mat, M, 30, soft), x, y, z); p.add(o); return o; };
  const C = (p, r, h, mat, x, y, z, ax = "y", seg = 32, r2) => {
    const o = part(new CylinderGeometry(r2 === undefined ? r : r2, r, h, seg), mat, M, 40);
    if(ax === "x") o.rotation.z = -H; if(ax === "z") o.rotation.x = H;
    at(o, x, y, z); p.add(o); return o;
  };
  const G = (p, x = 0, y = 0, z = 0) => { const g = new Group(); g.position.set(x, y, z); p.add(g); return g; };
  const LA = (p, ax, len, x, y, z) => { const a = straightArrow(len, M); if(ax === "x") a.rotation.z = H; if(ax === "z") a.rotation.x = H; at(a, x, y, z); p.add(a); return a; };
  const RA = (p, ax, r, x, y, z, span = 1.5) => { const a = arcArrow(r, M, span); if(ax === "y") a.rotation.x = -H; if(ax === "x") a.rotation.y = H; at(a, x, y, z); p.add(a); return a; };
  const tube = (p, ro, ri, len, mat, x, y, z, ax = "y") => {
    const pts = [new Vector2(ri, -len / 2), new Vector2(ro, -len / 2), new Vector2(ro, len / 2), new Vector2(ri, len / 2), new Vector2(ri, -len / 2)];
    const o = part(new LatheGeometry(pts, 48), mat, M, 40);
    if(ax === "x") o.rotation.z = -H; if(ax === "z") o.rotation.x = H;
    at(o, x, y, z); p.add(o); return o;
  };
  const V = (x, y, z) => () => new Vector3(x, y, z);
  return { B, C, G, LA, RA, tube, V, H };
}
const DEG = Math.PI / 180;

MACHINES.hmc = (M, k) => {
  const { B, C, G, LA, RA, V, H } = k, root = new Group();
  root.add(at(shadow(8, 7.5), 0, -.02, .8));
  B(root, 5.6, .6, 6.4, M.paint, 0, .3, .9);
  const colX = G(root);
  B(colX, 1.8, 4.4, 1.3, M.paint, 0, 2.8, -1.5);
  const headY = G(colX);
  B(headY, 1.4, 1.2, 1.4, M.steel2, 0, 2.6, -.4);
  C(headY, .32, .7, M.steel, 0, 2.6, .6, "z"); C(headY, .08, .7, M.iron, 0, 2.6, 1.25, "z");
  const tabZ = G(root);
  B(tabZ, 2.4, .35, 2.2, M.steel2, 0, .78, 2.6);
  const tabB = G(tabZ, 0, .95, 2.6);
  B(tabB, 2.0, .2, 2.0, M.steel, 0, .1, 0);
  B(tabB, .9, 1.9, .9, M.iron, 0, 1.15, 0);
  for(const [x, z] of [[0, .5], [.5, 0], [0, -.5], [-.5, 0]]) B(tabB, x ? .14 : .55, .55, x ? .55 : .14, M.warm, x, 1.3, z);
  RA(tabB, "y", 1.45, 0, .25, 0, 1.6);
  B(root, .9, .9, .9, M.paint, 0, .75, 5.0); B(root, 2.0, .2, 2.0, M.steel, 0, 1.3, 5.0);
  B(root, .55, .55, .14, M.warm, 0, 1.68, 5.0, true);
  LA(colX, "x", 1.6, 0, 5.3, -1.5); LA(headY, "y", 1.0, 1.0, 2.6, -.4); LA(tabZ, "z", 1.2, 1.45, .8, 2.6);
  return { root,
    axes: [{ key: "x", obj: colX, k: "x", amp: 1.0 }, { key: "y", obj: headY, k: "y", amp: .7 }, { key: "z", obj: tabZ, k: "z", amp: -.6 }, { key: "b", obj: tabB, k: "ry", amp: H }],
    labels: [
      { text: "X：コラムが左右", obj: colX, at: V(0, 5.5, -1.5), key: "x" },
      { text: "Y：主軸頭が上下", obj: headY, at: V(1.0, 3.2, -.4), key: "y" },
      { text: "Z：テーブルが前後（主軸へ近づく）", obj: tabZ, at: V(1.5, .8, 2.0), key: "z" },
      { text: "B：テーブルが回って割り出す", obj: tabB, at: V(-1.2, .3, .9), key: "b" },
      { text: "主軸（水平）", obj: headY, at: V(0, 2.95, 1.3), dim: true },
      { text: "次のパレット（外で段取り）", at: V(-.9, 1.4, 5.6), dim: true }
    ],
    note: "主軸が水平。テーブル（B軸）が回り、イケールに付けた工作物の4面を順に工具へ向ける。切りくずは下へ落ちる。加工中に、もう1枚のパレットで次の段取りができる" };
};

function lathe(M, k, o){
  const { B, C, G, LA, RA, V } = k, root = new Group();
  root.add(at(shadow(8, 4.5), 0, -.02, 0));
  B(root, 6.8, .8, 2.8, M.paint, 0, .4, 0);
  B(root, 1.6, 2.2, 1.8, M.paint, -2.6, 1.9, 0);
  const spin = G(root, 0, 2.2, 0);
  C(spin, .85, .45, M.steel, -1.6, 0, 0, "x");
  for(let i = 0; i < 3; i++){ const j = G(spin); j.rotation.x = i * TAU / 3; B(j, .3, .2, .22, M.iron, -1.28, .5, 0); }
  C(spin, .42, o.workLen || 2.0, M.warm, -1.38 + (o.workLen || 2.0) / 2, 0, 0, "x");
  RA(root, "x", 1.15, -1.75, 2.2, 0, 1.4);
  return { root, spin };
}
MACHINES.lathe = (M, k) => {
  const { B, C, G, LA, V, H } = k, L = lathe(M, k, {}), root = L.root;
  B(root, 1.0, 1.3, 1.3, M.paint, 2.6, 1.45, 0); C(root, .16, .8, M.steel, 1.85, 2.2, 0, "x", 20); C(root, .04, .3, M.iron, 1.33, 2.2, 0, "x", 4, .16);
  const carZ = G(root);
  B(carZ, 1.6, .35, 2.6, M.steel2, .2, .98, 0);
  const slant = G(carZ, .2, 2.2, 0); slant.rotation.x = Math.PI / 4;
  const crossX = G(slant);
  B(crossX, 1.2, .4, 1.6, M.steel2, 0, 0, -2.3);
  const tur = G(crossX, 0, 0, -1.45);
  C(tur, .72, .5, M.steel, 0, 0, 0, "x", 8);
  for(let i = 0; i < 8; i++){ const a = i * TAU / 8, t = G(tur); t.rotation.x = a; B(t, .14, .14, .45, i ? M.iron : M.accent, 0, 0, .9); }
  LA(carZ, "x", 1.6, .2, .6, 1.5); LA(crossX, "z", .9, .85, 0, -1.6);
  return { root,
    axes: [{ key: "z", obj: carZ, k: "x", amp: -.9 }, { key: "x", obj: crossX, k: "z", amp: .35 }, { key: "t", obj: tur, k: "rx", amp: Math.PI / 4 }],
    spins: [{ obj: L.spin, k: "rx", w: 4 }],
    labels: [
      { text: "主軸：工作物を回す", at: V(-1.7, 3.3, 0) },
      { text: "Z：往復台が軸方向", obj: carZ, at: V(.2, .7, 1.5), key: "z" },
      { text: "X：刃物台が径方向（斜めのベッド）", obj: crossX, at: V(.8, .3, -2.4), key: "x" },
      { text: "タレット：工具を割り出す", obj: tur, at: V(0, -.8, 0), key: "t" },
      { text: "心押台", at: V(2.6, 2.2, .6), dim: true }
    ],
    note: "工作物が回り、工具は回らない。往復台が軸方向（Z）、刃物台が径方向（X）に動いて形をつくる。X は斜めのベッドに沿って動き、切りくずは下へ落ちる" };
};
MACHINES.turnmill = (M, k) => {
  const { B, C, G, LA, RA, V } = k, L = lathe(M, k, { workLen: 2.4 }), root = L.root;
  const sub = G(root);
  B(sub, 1.2, 1.6, 1.4, M.paint, 2.7, 1.6, 0); C(sub, .6, .35, M.steel, 1.95, 2.2, 0, "x");
  const colZ = G(root);
  B(colZ, 1.0, 3.6, 1.0, M.paint, 0, 2.6, -1.9);
  const headX = G(colZ), headY = G(headX), bt = G(headY, 0, 3.6, -.6);
  B(bt, .9, .9, .9, M.steel2, 0, 0, 0);
  C(bt, .22, .6, M.steel, 0, -.7, 0, "y"); C(bt, .06, .55, M.accent, 0, -1.25, 0, "y");
  RA(bt, "z", .75, 0, 0, .5, 1.6);
  LA(colZ, "x", 1.4, 0, 4.7, -1.9); LA(headX, "y", .8, .75, 3.6, -.6); LA(headY, "z", .8, -.75, 3.6, -.2);
  return { root,
    axes: [{ key: "z", obj: colZ, k: "x", amp: .9 }, { key: "x", obj: headX, k: "y", amp: .35 }, { key: "y", obj: headY, k: "z", amp: .3 }, { key: "b", obj: bt, k: "rz", amp: Math.PI / 3 }, { key: "s", obj: sub, k: "x", amp: -.45 }],
    spins: [{ obj: L.spin, k: "rx", w: 2.5 }],
    labels: [
      { text: "C：主軸（旋削も割出しも）", at: V(-2.0, 1.2, 1.0) },
      { text: "Z：コラムが軸方向", obj: colZ, at: V(0, 4.9, -1.9), key: "z" },
      { text: "X：工具主軸が上下", obj: headX, at: V(1.0, 3.9, -.6), key: "x" },
      { text: "Y：前後", obj: headY, at: V(-1.1, 4.4, -.6), key: "y" },
      { text: "B：工具主軸が傾く", obj: bt, at: V(.5, -.9, .6), key: "b" },
      { text: "第2主軸（受け渡して裏を削る）", obj: sub, at: V(2.7, 2.5, .6), key: "s" }
    ],
    note: "旋盤の主軸に、回転工具を持つB軸の工具主軸を足した機械。主軸をC軸で止めて割り出せば、穴あけ・フライス・斜めの穴まで1台で済む。第2主軸に持ち替えて裏側も削る" };
};
MACHINES.swiss = (M, k) => {
  const { B, C, G, LA, V } = k, root = new Group();
  root.add(at(shadow(8, 4), 0, -.02, 0));
  B(root, 6.8, .8, 2.6, M.paint, 0, .4, 0);
  B(root, .6, 1.8, 1.2, M.steel2, 0, 1.7, 0); C(root, .3, .62, M.steel, 0, 2.2, 0, "x");
  const head = G(root);
  B(head, 1.8, 1.6, 1.5, M.paint, -1.8, 1.7, 0);
  const bar = G(head, 0, 2.2, 0);
  C(bar, .55, .3, M.steel, -.8, 0, 0, "x"); C(bar, .17, 4.6, M.warm, -.6, 0, 0, "x", 24);
  const gang = G(root);
  B(gang, .5, .4, 1.8, M.steel2, .6, 3.1, -.2);
  for(let i = 0; i < 4; i++) B(gang, .1, .7, .1, i === 1 ? M.accent : M.iron, .5, 2.7, -.8 + i * .4);
  const back = G(root);
  B(back, 1.0, 1.3, 1.2, M.paint, 2.7, 1.55, 0); C(back, .4, .3, M.steel, 2.05, 2.2, 0, "x");
  LA(head, "x", 1.4, -1.8, 2.9, .9); LA(gang, "y", .7, 1.0, 3.1, .5); LA(gang, "z", .8, .6, 3.5, -.2); LA(back, "x", 1.0, 2.7, 2.6, .7);
  return { root,
    axes: [{ key: "z1", obj: head, k: "x", amp: .55 }, { key: "x1", obj: gang, k: "y", amp: .25 }, { key: "y1", obj: gang, k: "z", amp: .4 }, { key: "z2", obj: back, k: "x", amp: -.5 }],
    spins: [{ obj: bar, k: "rx", w: 4 }],
    labels: [
      { text: "Z1：主軸台が材料をつかんで前後", obj: head, at: V(-1.8, 3.1, .9), key: "z1" },
      { text: "ガイドブッシュ（刃物のすぐ横で支える）", at: V(0, 1.2, .65), dim: true },
      { text: "X1：くし刃が上下", obj: gang, at: V(1.0, 3.5, .5), key: "x1" },
      { text: "Y1：工具を選ぶ", obj: gang, at: V(.6, 3.5, -1.2), key: "y1" },
      { text: "Z2：背面主軸", obj: back, at: V(2.7, 2.6, .6), key: "z2" }
    ],
    note: "刃物はガイドブッシュのすぐ横で止まったまま。主軸台が棒材をつかんで前後（Z1）に動き、くし刃（X1・Y1）が切り込む。支えから刃までが短いので、細長い部品でもたわまない" };
};
MACHINES.vtl = (M, k) => {
  const { B, C, G, LA, V, tube } = k, root = new Group();
  root.add(at(shadow(7.5, 6.5), 0, -.02, -.4));
  B(root, 5.2, .7, 5.0, M.paint, 0, .35, 0);
  const tab = G(root, 0, .9, 0);
  C(tab, 2.2, .4, M.steel, 0, 0, 0, "y", 64);
  for(let i = 0; i < 4; i++){ const j = G(tab); j.rotation.y = i * Math.PI / 2; B(j, .35, .3, .5, M.iron, 0, .35, 1.75); }
  tube(tab, 1.6, 1.05, .8, M.warm, 0, .6, 0);
  for(const s of [-1, 1]) B(root, .9, 5.2, 1.0, M.paint, s * 2.6, 2.95, -2.1);
  const rail = G(root);
  B(rail, 6.1, .7, .8, M.steel2, 0, 4.4, -1.4);
  const sad = G(rail);
  B(sad, 1.0, 1.0, .6, M.steel, 0, 4.4, -.8);
  const ram = G(sad);
  B(ram, .5, 2.2, .5, M.steel2, 0, 3.4, -.6); B(ram, .14, .5, .14, M.accent, 0, 2.1, -.6);
  LA(rail, "y", .8, -3.4, 4.4, -1.4); LA(sad, "x", 1.4, 0, 5.2, -.8); LA(ram, "y", .9, .5, 3.4, -.6);
  return { root,
    axes: [{ key: "x", obj: sad, k: "x", amp: 1.1 }, { key: "z", obj: ram, k: "y", amp: -.35 }, { key: "w", obj: rail, k: "y", amp: .45 }],
    spins: [{ obj: tab, k: "ry", w: .9 }],
    labels: [
      { text: "テーブル：工作物を載せて回す", at: V(-1.7, 1.2, 1.8) },
      { text: "X：刃物台が左右", obj: sad, at: V(.5, 5.1, -.8), key: "x" },
      { text: "Z：ラムが上下", obj: ram, at: V(.5, 3.0, -.6), key: "z" },
      { text: "W：クロスレールが上下（高さ合わせ）", obj: rail, at: V(-3.0, 4.9, -1.4), key: "w" }
    ],
    note: "大きく重い円盤やリングを、水平のテーブルに載せて回す。重さはテーブルの真下で受けるので、横向きの旋盤よりつかみやすく、たわみにくい。クロスレール（W）は工作物の高さに合わせて止めてから削る" };
};
MACHINES.dcmc = (M, k) => {
  const { B, C, G, LA, V } = k, root = new Group();
  root.add(at(shadow(6, 9), 0, -.02, 0));
  B(root, 2.8, .6, 7.4, M.paint, 0, .3, 0);
  const tab = G(root);
  B(tab, 2.6, .4, 3.8, M.steel, 0, .8, 0); B(tab, 1.8, .8, 1.8, M.warm, 0, 1.4, 0);
  for(const s of [-1, 1]) B(root, .8, 4.4, 1.0, M.paint, s * 2.1, 2.2, -.3);
  const rail = G(root);
  B(rail, 5.0, .7, .7, M.steel2, 0, 4.0, .5);
  const sad = G(rail);
  B(sad, .9, 1.0, .7, M.steel, 0, 4.0, 1.1);
  const ram = G(sad);
  B(ram, .5, 2.0, .5, M.steel2, 0, 3.1, 1.15); C(ram, .07, .4, M.accent, 0, 1.95, 1.15);
  LA(tab, "z", 2.0, 1.55, .8, 0); LA(sad, "x", 1.4, 0, 4.8, 1.1); LA(ram, "y", .8, .45, 3.1, 1.5); LA(rail, "y", .7, -2.8, 4.0, .5);
  return { root,
    axes: [{ key: "x", obj: tab, k: "z", amp: 1.5 }, { key: "y", obj: sad, k: "x", amp: 1.2 }, { key: "z", obj: ram, k: "y", amp: -.3 }, { key: "w", obj: rail, k: "y", amp: .4 }],
    labels: [
      { text: "X：テーブルが前後", obj: tab, at: V(1.5, .6, 1.5), key: "x" },
      { text: "Y：サドルが左右", obj: sad, at: V(.4, 4.8, 1.1), key: "y" },
      { text: "Z：ラムが上下", obj: ram, at: V(.4, 2.9, 1.5), key: "z" },
      { text: "W：クロスレールが上下", obj: rail, at: V(-2.6, 4.5, .5), key: "w" },
      { text: "コラム（門の柱）", at: V(2.1, 3.6, .2), dim: true }
    ],
    note: "門の形で、左右2本のコラムがクロスレールを両側から支える。テーブルは前後（X）だけに動くので、重い金型を載せても姿勢がくずれにくい" };
};
function grinderBase(M, k){
  const { B, G } = k, root = new Group();
  root.add(at(shadow(8.5, 5), 0, -.02, -.2));
  B(root, 6.8, .8, 3.8, M.paint, 0, .4, -.2);
  return { root };
}
MACHINES.cyl = (M, k) => {
  const { B, C, G, LA, RA, V } = k, { root } = grinderBase(M, k);
  const tabZ = G(root), sw = G(tabZ, 0, 0, .9);
  B(sw, 5.4, .3, 1.0, M.steel, 0, .95, 0);
  B(sw, 1.0, 1.0, .9, M.paint, -2.2, 1.6, 0); B(sw, .8, .9, .8, M.paint, 2.2, 1.55, 0);
  const work = G(sw, 0, 1.75, 0);
  C(work, .3, 3.2, M.warm, 0, 0, 0, "x"); C(work, .5, .2, M.iron, -1.5, 0, 0, "x");
  const whX = G(root), whB = G(whX, 0, 1.75, -1.0);
  B(whX, 2.2, 1.4, 1.6, M.steel2, 0, 1.75, -2.1);
  const wheel = G(whB, 0, 0, .58);
  C(wheel, 1.05, .55, M.steel, 0, 0, 0, "x", 48); C(wheel, .45, .6, M.iron, 0, 0, 0, "x");
  C(whB, .25, 1.0, M.steel2, 0, 0, -.4, "z");
  LA(tabZ, "x", 1.6, 0, .9, 1.65); LA(whX, "z", .8, 1.35, 1.75, -1.5);
  const swArrow = RA(sw, "y", .9, 0, .82, 0, 1.0);
  return { root,
    axes: [{ key: "z", obj: tabZ, k: "x", amp: .9 }, { key: "x", obj: whX, k: "z", amp: .14 }],
    spins: [{ obj: work, k: "rx", w: 2.2 }, { obj: wheel, k: "rx", w: -9 }],
    labels: [
      { text: "Z：テーブルが左右（トラバース）", obj: tabZ, at: V(-.2, .8, 1.7), key: "z" },
      { text: "X：砥石台が前後（切込み）", obj: whX, at: V(1.3, 2.4, -1.6), key: "x" },
      { text: "工作物（センタで支えて回す）", obj: sw, at: V(-.6, 2.15, 0) },
      { text: "砥石", obj: whB, at: V(-1.0, .8, .4), dim: true },
      { text: "テーブル旋回（テーパ）", obj: sw, at: V(1.0, .7, .5), dim: true },
      { text: "砥石台旋回", obj: whX, at: V(-1.2, 2.6, -2.1), dim: true }
    ],
    toggles: [
      { label: "テーブルを旋回（テーパ）", on: false, set(on){ sw.rotation.y = on ? 8 * DEG : 0; } },
      { label: "砥石台を旋回", on: false, set(on){ whB.rotation.y = on ? -30 * DEG : 0; } }
    ],
    note: "工作物が回り、砥石が逆向きに速く回る。テーブルが左右に往復（Z）し、砥石台が少しずつ切り込む（X）。テーブルを数度旋回すると、長くゆるいテーパ（例 1/20）。急で短いテーパは砥石台や主軸台を旋回する（ボタンの角度は見やすく誇張）" };
};
MACHINES.int = (M, k) => {
  const { B, C, G, LA, V, tube } = k, { root } = grinderBase(M, k);
  const sw = G(root, -1.0, 0, 0);
  B(sw, 1.6, 1.4, 1.5, M.paint, -1.4, 1.5, 0);
  const work = G(sw, 0, 1.7, 0);
  C(work, .9, .4, M.steel, -.5, 0, 0, "x");
  tube(work, .75, .42, .7, M.warm, 0, 0, 0, "x");
  const whZ = G(root), whX = G(whZ);
  B(whX, 1.6, 1.2, 1.4, M.steel2, 2.1, 1.7, 0);
  C(whX, .14, 1.4, M.steel, .7, 1.7, 0, "x", 20);
  const wheel = G(whX, -.15, 1.7, 0); C(wheel, .28, .32, M.accent, 0, 0, 0, "x", 32);
  LA(whZ, "x", 1.2, 1.2, 2.6, .9); LA(whX, "z", .5, 2.1, 2.5, .2);
  return { root,
    axes: [{ key: "z", obj: whZ, k: "x", amp: -.62 }, { key: "x", obj: whX, k: "z", amp: -.12 }],
    spins: [{ obj: work, k: "rx", w: 2.2 }, { obj: wheel, k: "rx", w: -14 }],
    labels: [
      { text: "主軸台：工作物をチャックで回す", obj: sw, at: V(-1.4, 2.4, .3) },
      { text: "Z：内研軸が穴に出入り", obj: whZ, at: V(1.6, 1.0, .9), key: "z" },
      { text: "X：切込み", obj: whX, at: V(2.9, 2.5, -.4), key: "x" },
      { text: "小径の砥石（高速で回る）", obj: wheel, at: V(0, .9, -.3), dim: true },
      { text: "主軸台旋回（テーパ穴）", obj: sw, at: V(0, .9, .9), dim: true }
    ],
    toggles: [{ label: "主軸台を旋回（テーパ穴）", on: false, set(on){ sw.rotation.y = on ? 10 * DEG : 0; } }],
    note: "穴の中に入る小さな砥石を、細い軸（クイル）の先で高速に回す。穴の奥まで往復（Z）しながら切り込む（X）。テーパ穴は主軸台を半角だけ旋回して削る（ボタンの角度は見やすく誇張）" };
};
MACHINES.surf = (M, k) => {
  const { B, C, G, LA, V } = k, root = new Group();
  root.add(at(shadow(7, 6), 0, -.02, 0));
  B(root, 4.0, .8, 4.2, M.paint, 0, .4, 0);
  const sad = G(root);
  B(sad, 3.0, .35, 2.2, M.steel2, 0, .98, .6);
  const tab = G(sad);
  B(tab, 5.0, .3, 1.8, M.steel, 0, 1.3, .6); B(tab, 3.6, .25, 1.4, M.iron, 0, 1.57, .6); B(tab, 1.3, .3, .8, M.warm, 0, 1.85, .6);
  B(root, 1.4, 4.2, 1.2, M.paint, 0, 2.5, -1.7);
  const head = G(root);
  B(head, 1.3, 1.1, 1.6, M.steel2, 0, 3.4, -.7);
  C(head, .12, 1.0, M.steel, 0, 2.95, -.1, "z");
  const wheel = G(head, 0, 2.95, .6); C(wheel, .9, .38, M.steel, 0, 0, 0, "z", 48);
  LA(tab, "x", 2.0, 0, 1.6, 1.6); LA(sad, "z", .9, -2.0, 1.0, .6); LA(head, "y", .6, .9, 3.4, -.7);
  return { root,
    axes: [{ key: "x", obj: tab, k: "x", amp: 1.2 }, { key: "y", obj: sad, k: "z", amp: .3 }, { key: "z", obj: head, k: "y", amp: -.12 }],
    spins: [{ obj: wheel, k: "rz", w: -8 }],
    labels: [
      { text: "左右：テーブルが往復", obj: tab, at: V(2.2, 1.45, 1.4), key: "x" },
      { text: "前後：サドルが送る", obj: sad, at: V(-1.9, .9, -.4), key: "y" },
      { text: "上下：砥石頭が切り込む", obj: head, at: V(.9, 3.9, -.7), key: "z" },
      { text: "電磁チャック（工作物を吸着）", obj: tab, at: V(-1.2, 1.7, 1.3), dim: true }
    ],
    note: "電磁チャックで吸い付けた工作物の上を、回る砥石が往復しながら平らにする。テーブルが左右に往復するたびにサドルが少し前後に送り、1回の切込みは数µm〜数十µm" };
};
MACHINES.centerless = (M, k) => {
  const { B, C, G, LA, RA, V } = k, root = new Group();
  root.add(at(shadow(7, 5.5), 0, -.02, 0));
  B(root, 5.6, .8, 4.6, M.paint, 0, .4, 0);
  const gw = G(root, 0, 2.3, -1.75); C(gw, 1.4, 1.8, M.steel, 0, 0, 0, "x", 64);
  B(root, 2.6, .9, 1.6, M.steel2, 0, .85, -1.75);
  const regX = G(root), tilt = G(regX, 0, 2.3, 1.3);
  B(regX, 2.6, .9, 1.4, M.steel2, 0, .85, 1.3);
  const rw = G(tilt); C(rw, .9, 1.8, M.iron, 0, 0, 0, "x", 48);
  B(root, 3.2, .7, .14, M.steel2, 0, 1.95, 0);
  const works = G(root, 0, 2.48, 0), ws = [];
  for(let i = 0; i < 5; i++){ const w = G(works, -3 + i * 1.5, 0, 0); C(w, .26, .9, M.warm, 0, 0, 0, "x", 24); ws.push(w); }
  LA(regX, "z", .7, 0, 1.6, 2.2); RA(tilt, "z", 1.15, 1.4, 0, 0, 1.0);
  return { root,
    axes: [{ key: "x", obj: regX, k: "z", amp: -.06 }, { key: "t", obj: tilt, k: "rz", amp: 3 * DEG }],
    spins: [{ obj: gw, k: "rx", w: -6 }, { obj: rw, k: "rx", w: -1.2 }],
    extra(t){ ws.forEach((w, i) => { let x = ((-3 + i * 1.5 + t * .35) % 7.5 + 7.5) % 7.5 - 3.75; w.position.x = x; w.rotation.x = t * 3; w.visible = Math.abs(x) < 3.0; }); },
    labels: [
      { text: "研削砥石", obj: gw, at: V(0, 1.55, 0) },
      { text: "調整車（工作物を回し、送る）", obj: rw, at: V(-.9, -.3, .95) },
      { text: "調整車の傾き：通し送りの速さ", obj: tilt, at: V(1.1, -.8, .6), key: "t" },
      { text: "切込み", obj: regX, at: V(-.9, 1.3, 2.2), key: "x" },
      { text: "ブレード（下から支える）", at: V(-1.6, 1.75, .1), dim: true },
      { text: "工作物（センタなしで流れる）", at: V(-2.4, 2.9, 0), dim: true }
    ],
    note: "センタで支えず、研削砥石・調整車・ブレードの3点で工作物を支える。調整車をわずかに傾けると、工作物が回りながら軸方向に送られ、次々と通り抜ける（通し送り）" };
};
function gearCutter(M, k, o){
  const { B, C, G, LA, RA, V } = k, root = new Group();
  root.add(at(shadow(7.5, 5), 0, -.02, 0));
  B(root, 6.2, .6, 3.6, M.paint, 0, .3, 0);
  const tab = G(root, -.8, .85, 0);
  C(tab, 1.4, .5, M.steel, 0, 0, 0, "y", 48);
  const gear = gearMesh(24, .1, .7, o.helix || 0, M, M.warm); gear.position.y = .6; tab.add(gear);
  const colX = G(root);
  B(colX, 1.2, 4.2, 1.8, M.paint, 2.4, 2.4, 0);
  const slide = G(colX);
  B(slide, .7, 1.3, 1.5, M.steel2, 1.55, 1.45, 0);
  const swA = G(slide, o.cx, 1.45, 0);
  const tool = G(swA);
  o.build(tool);
  C(swA, .08, o.len + .6, M.iron, 0, 0, 0, "z", 12);
  LA(slide, "y", .9, 1.55, 1.45, 1.1); LA(colX, "x", .8, 2.4, 4.8, 0);
  return { root, tab, colX, slide, swA, tool };
}
MACHINES.hob = (M, k) => {
  const { C, G, V, RA } = k;
  const g = gearCutter(M, k, { cx: .74, len: 1.6, build(t){ C(t, .34, 1.6, M.accent, 0, 0, 0, "z", 24); for(let i = -6; i <= 6; i++){ const r = new Mesh(new TorusGeometry(.34, .045, 6, 24), M.steel2); r.position.z = i * .12; t.add(r); } } });
  g.swA.rotation.x = 6 * DEG;
  RA(g.tab, "y", 1.75, 0, .1, 0, 1.4);
  return { root: g.root,
    axes: [{ key: "z", obj: g.slide, k: "y", amp: .3 }, { key: "x", obj: g.colX, k: "x", amp: .25 }, { key: "a", obj: g.swA, k: "rx", amp: 12 * DEG }],
    spins: [{ obj: g.tool, k: "rz", w: 6 }, { obj: g.tab, k: "ry", w: -6 / 24 }],
    labels: [
      { text: "ホブ（ねじ状の工具）が回る", obj: g.swA, at: V(-.1, .8, 1.0) },
      { text: "C：テーブルがホブと同期して回る", obj: g.tab, at: V(-1.4, .2, 1.4) },
      { text: "Z：歯幅方向へ送る", obj: g.slide, at: V(1.7, 3.0, .8), key: "z" },
      { text: "X：切込み（中心距離）", obj: g.colX, at: V(2.4, 5.1, 0), key: "x" },
      { text: "A：ホブ頭の旋回（ねじれ角に合わせる）", obj: g.swA, at: V(0, -.65, .9), key: "a" }
    ],
    note: "ホブが1回転するごとに、工作物が1歯ぶん回る（同期）。ねじとねじ歯車がかみ合うように歯形が創成され、ホブを歯幅方向（Z）に送って全幅を削る。ホブ頭は、ホブのねじれ角と歯車のねじれ角に合わせて旋回する" };
};
MACHINES.gearGrind = (M, k) => {
  const { C, G, V } = k;
  const g = gearCutter(M, k, { cx: 1.02, len: 2.4, helix: 0, build(t){ C(t, .62, 2.2, M.steel, 0, 0, 0, "z", 32); for(let i = -8; i <= 8; i++){ const r = new Mesh(new TorusGeometry(.62, .05, 6, 32), M.steel2); r.position.z = i * .13; t.add(r); } } });
  g.swA.rotation.x = 4 * DEG;
  const shift = g.tool;
  return { root: g.root,
    axes: [{ key: "z", obj: g.slide, k: "y", amp: .3 }, { key: "x", obj: g.colX, k: "x", amp: .2 }, { key: "y", obj: g.swA, k: "z", amp: .5 }],
    spins: [{ obj: shift, k: "rz", w: 5 }, { obj: g.tab, k: "ry", w: -5 / 24 }],
    labels: [
      { text: "ねじ状砥石", obj: g.swA, at: V(-.2, 1.0, 1.1) },
      { text: "C：工作物が砥石と同期して回る", obj: g.tab, at: V(-1.4, .2, 1.4) },
      { text: "Z：歯幅方向へ送る", obj: g.slide, at: V(1.7, 3.0, .8), key: "z" },
      { text: "X：切込み", obj: g.colX, at: V(2.4, 5.1, 0), key: "x" },
      { text: "シフト：砥石の新しい部分を使う", obj: g.swA, at: V(0, -.8, 1.2), key: "y" }
    ],
    note: "ホブ盤と同じ創成の動きを、ねじ状の砥石で行う。焼入れで生じたひずみを取り、歯形・歯すじを µm 単位で仕上げる。砥石を軸方向にシフトして、すり減っていない部分を順に使う" };
};
MACHINES.skiving = (M, k) => {
  const { B, C, G, LA, RA, V, tube } = k, root = new Group();
  root.add(at(shadow(7, 5), 0, -.02, 0));
  B(root, 6.0, .6, 3.6, M.paint, 0, .3, 0);
  const tab = G(root, -.6, .85, 0);
  C(tab, 1.8, .5, M.steel, 0, 0, 0, "y", 64);
  tube(tab, 1.6, 1.15, .7, M.warm, 0, .6, 0);
  for(let i = 0; i < 40; i++){ const j = G(tab); j.rotation.y = i * TAU / 40; B(j, .08, .7, .12, M.warm, 1.13, .6, 0, true); }
  RA(tab, "y", 2.05, 0, .1, 0, 1.3);
  B(root, 1.2, 4.4, 1.6, M.paint, 2.3, 2.5, 0);
  const slide = G(root);
  B(slide, .9, 1.2, 1.4, M.steel2, 1.3, 2.6, 0);
  const cross = G(slide, .0, 1.5, 0); cross.rotation.x = 22 * DEG;
  C(cross, .1, 1.6, M.iron, 0, .8, 0, "y", 12);
  const cut = G(cross); const cg = gearMesh(20, .085, .35, 0, M, M.accent); cut.add(cg);
  LA(slide, "y", .9, 2.0, 2.6, .9);
  return { root,
    axes: [{ key: "z", obj: slide, k: "y", amp: -.25 }],
    spins: [{ obj: cut, k: "ry", w: 8 }, { obj: tab, k: "ry", w: 8 * 20 / 40 }],
    labels: [
      { text: "工作物（内歯車）が同期して回る", at: V(-2.1, 1.3, 1.0) },
      { text: "スカイビングカッタ", obj: cross, at: V(.4, -.3, .7) },
      { text: "軸交差角（約20°）で滑りが生まれて削れる", obj: cross, at: V(0, 1.6, 0), dim: true },
      { text: "Z：歯幅方向へ送る", obj: slide, at: V(2.0, 1.9, .9), key: "z" }
    ],
    note: "歯車の形のカッタを、工作物の軸に対して斜め（軸交差角）に構え、両方を高速で同期回転させる。傾きによる滑りで歯すじ方向に削れる。ブローチやシェーパより速く内歯を削れる" };
};
MACHINES.wedm = (M, k) => {
  const { B, C, G, LA, V } = k, root = new Group();
  root.add(at(shadow(6.5, 6), 0, -.02, -.3));
  B(root, 4.6, .8, 4.6, M.paint, 0, .4, -.3);
  const tabY = G(root), tabX = G(tabY);
  B(tabX, 3.0, .2, 2.2, M.steel, 0, .95, 0);
  B(tabX, 1.6, .6, 1.2, M.warm, 0, 1.4, 0);
  B(root, 3.6, 1.2, 2.8, M.glass, 0, 1.4, 0, true);
  B(root, 1.2, 3.8, 1.0, M.paint, 0, 2.3, -2.2);
  B(root, .5, .4, 2.2, M.steel2, 0, 3.4, -1.2);
  B(root, .5, .3, 2.2, M.steel2, 0, .72, -1.1);
  C(root, .14, .25, M.steel, 0, .97, 0);
  const uv = G(root);
  C(uv, .16, .5, M.steel, 0, 3.0, 0);
  const wire = G(root, 0, 1.0, 0); const wm = new Mesh(new CylinderGeometry(.022, .022, 2.0, 6), M.ball); wm.position.y = 1.0; wire.add(wm);
  LA(tabX, "x", 1.2, 0, 1.15, 1.35); LA(tabY, "z", .9, 1.75, 1.15, 0); LA(uv, "x", .6, 0, 3.4, .35);
  return { root,
    axes: [{ key: "x", obj: tabX, k: "x", amp: .35 }, { key: "y", obj: tabY, k: "z", amp: .3 }, { key: "u", obj: uv, k: "x", amp: .3 }, { key: "v", obj: uv, k: "z", amp: .25 }],
    extra(){ const u = uv.position.x, v = uv.position.z; wire.rotation.z = -Math.atan2(u, 2.0); wire.rotation.x = Math.atan2(v, 2.0); },
    labels: [
      { text: "ワイヤ（放電して切る）", at: V(.15, 2.4, .1) },
      { text: "X：テーブルが左右", obj: tabX, at: V(-.3, 1.2, 1.4), key: "x" },
      { text: "Y：テーブルが前後", obj: tabY, at: V(1.6, 1.2, -.2), key: "y" },
      { text: "U：上ガイドが左右（テーパ）", obj: uv, at: V(.9, 3.1, .2), key: "u" },
      { text: "V：上ガイドが前後（テーパ）", obj: uv, at: V(-1.0, 3.5, .3), key: "v" },
      { text: "加工液の槽", at: V(-1.7, 2.0, 1.4), dim: true }
    ],
    note: "細いワイヤと工作物の間で放電させて、糸のこのように切る。テーブル（X・Y）で輪郭を描き、上ガイド（U・V）をずらすとワイヤが傾いて、抜き勾配やテーパが切れる" };
};
MACHINES.laser = (M, k) => {
  const { B, C, G, LA, V } = k, root = new Group();
  root.add(at(shadow(7, 5.5), 0, -.02, 0));
  B(root, 5.4, .8, 4.4, M.paint, 0, .4, 0);
  for(let i = 0; i < 11; i++) B(root, .05, .22, 3.0, M.iron, -2.2 + i * .44, .92, 0, true);
  B(root, 4.6, .05, 2.8, M.steel, 0, 1.06, 0);
  for(const s of [-1, 1]) B(root, 5.4, .25, .35, M.steel2, 0, .95, s * 2.0);
  const gx = G(root);
  for(const s of [-1, 1]) B(gx, .6, 1.5, .4, M.steel2, 0, 1.75, s * 2.0);
  B(gx, .6, .55, 4.4, M.steel2, 0, 2.7, 0);
  const hy = G(gx);
  B(hy, .7, .9, .6, M.steel, .6, 2.55, 0);
  const hz = G(hy);
  C(hz, .12, .45, M.iron, .6, 1.6, 0, "y", 16, .22);
  const beam = new Mesh(new CylinderGeometry(.025, .025, .3, 8), M.ball); beam.position.set(.6, 1.22, 0); hz.add(beam);
  LA(gx, "x", 1.5, 0, 3.3, 0); LA(hy, "z", 1.0, 1.1, 2.6, 0); LA(hz, "y", .5, 1.0, 1.9, -.3);
  return { root,
    axes: [{ key: "x", obj: gx, k: "x", amp: 1.4 }, { key: "y", obj: hy, k: "z", amp: .9 }, { key: "z", obj: hz, k: "y", amp: .06 }],
    labels: [
      { text: "X：ガントリが左右", obj: gx, at: V(0, 3.5, 1.6), key: "x" },
      { text: "Y：ヘッドが前後", obj: hy, at: V(1.1, 2.9, -.2), key: "y" },
      { text: "Z：ノズルの高さを一定に保つ", obj: hz, at: V(1.0, 1.85, .4), key: "z" },
      { text: "板材（剣山状のパレットで支える）", at: V(-1.8, 1.1, 1.2), dim: true }
    ],
    note: "板は動かさず、ヘッドを載せた門（ガントリ）が軽く速く動いて輪郭を切る。ノズルと板のすき間は、静電容量センサで測って Z 軸で一定に保つ" };
};
MACHINES.transfer = (M, k) => {
  const { B, C, G, LA, RA, V } = k, root = new Group();
  root.add(at(shadow(8, 8), 0, -.02, 0));
  C(root, 2.4, .8, M.paint, 0, .4, 0, "y", 64);
  const tab = G(root, 0, .9, 0);
  C(tab, 1.9, .3, M.steel, 0, 0, 0, "y", 64);
  for(let i = 0; i < 6; i++){ const j = G(tab); j.rotation.y = i * TAU / 6; B(j, .55, .6, .55, M.warm, 1.3, .45, 0); }
  const units = [];
  for(let i = 0; i < 5; i++){
    const a = G(root); a.rotation.y = i * TAU / 6;
    B(a, 1.0, 1.0, 1.2, M.paint, 3.4, .5, 0);
    const u = G(a);
    B(u, 1.0, .8, 1.0, M.steel2, 3.0, 1.4, 0);
    for(const z of [-.25, 0, .25]) C(u, .05, .45, i === 0 ? M.accent : M.iron, 2.3, 1.4, z, "x", 10);
    units.push(u);
  }
  RA(tab, "y", 2.15, 0, .1, 0, 1.0);
  return { root,
    axes: [],
    extra(t){
      const c = t * .35, n = Math.floor(c), f = c - n;
      const e = f < .35 ? (.5 - .5 * Math.cos(f / .35 * Math.PI)) : 1;
      tab.rotation.y = -(n + e) * TAU / 6;
      const adv = f < .4 ? 0 : Math.sin((f - .4) / .6 * Math.PI);
      units.forEach(u => { u.position.x = -adv * .45; });
      this.active = f < .35 ? "idx" : "unit";
    },
    labels: [
      { text: "割出しテーブル：工作物を次の工程へ", obj: tab, at: V(-1.4, .5, 1.6), key: "idx" },
      { text: "加工ユニット（1つの工程だけを受け持つ）", at: V(3.3, 2.0, 0), key: "unit" },
      { text: "多軸ヘッド：数本の穴を一度にあける", at: V(-1.4, 2.0, 2.7), dim: true }
    ],
    note: "テーブルが1ステーションずつ回り、止まるたびに周りのユニットが一斉に進んで、それぞれの工程を同時に削る。1サイクルごとに完成品が1個出てくる" };
};

SCENES.machine = (M, P, o) => {
  const make = MACHINES[o.kind] || MACHINES.hmc;
  const kit = mkKit(M), S = make(M, kit);
  const axes = S.axes || [], spins = S.spins || [];
  for(const a of axes){ a.p0 = a.obj.position.clone(); a.r0 = a.obj.rotation.clone(); }
  const keyOf = { x: "x", y: "y", z: "z", rx: "x", ry: "y", rz: "z" };
  return {
    root: S.root, labels: S.labels, note: S.note, toggles: S.toggles,
    update(t, dt){
      if(axes.length){
        const ph = (t * .2) % axes.length, kk = Math.floor(ph), f = ph - kk;
        axes.forEach((a, i) => {
          const v = i === kk ? Math.sin(f * TAU) * a.amp : 0, c = keyOf[a.k];
          if(a.k.length === 1) a.obj.position[c] = a.p0[c] + v; else a.obj.rotation[c] = a.r0[c] + v;
        });
        this.active = axes[kk].key;
      }
      for(const s of spins) s.obj.rotation[keyOf[s.k]] = t * s.w;
      if(S.extra) S.extra.call(this, t, dt);
    }
  };
};

/* ---------- viewer ---------- */
const ISO_AZ = Math.PI / 4, ISO_EL = Math.atan(1 / Math.SQRT2);
export function mount(fig){
  const make = SCENES[fig.getAttribute("data-3d")];
  if(!make) return false;
  let renderer;
  try { renderer = new WebGLRenderer({ antialias: true, alpha: true, powerPreference: "low-power" }); }
  catch(e){ return false; }
  const stage = fig.querySelector(".m3d-stage") || fig;
  renderer.setPixelRatio(Math.min(2, devicePixelRatio || 1));
  renderer.outputColorSpace = SRGBColorSpace;
  stage.appendChild(renderer.domElement);
  renderer.domElement.setAttribute("aria-hidden", "true");
  const scene = new Scene();
  let P = palette(); const M = mats(P);
  const hemi = new HemisphereLight(0xffffff, 0x8a8070, 1.25); scene.add(hemi);
  const sun = new DirectionalLight(0xffffff, 1.6); sun.position.set(-4, 9, 6); scene.add(sun);
  const fill = new DirectionalLight(0xffffff, .5); fill.position.set(6, 3, -4); scene.add(fill);
  const opts = {}; for(const a of fig.attributes) if(a.name.startsWith("data-") && a.name !== "data-3d") opts[a.name.slice(5)] = a.value;
  let S = make(M, P, opts); scene.add(S.root);
  /* camera: orthographic at the drawings' isometric angle, framed to the model */
  const cam = new OrthographicCamera(-1, 1, 1, -1, -100, 100);
  /* frame the model: the largest extent it shows while turning round at the default elevation */
  const box = new Box3();
  S.root.updateMatrixWorld(true);
  S.root.traverse(o => { if(o.isMesh && !o.userData.noFit){ o.geometry.computeBoundingBox(); box.union(o.geometry.boundingBox.clone().applyMatrix4(o.matrixWorld)); } });
  const center = box.getCenter(new Vector3());
  let az = ISO_AZ + (+opts.az || 0), el = ISO_EL;
  function place(){
    cam.position.set(center.x + Math.sin(az) * Math.cos(el) * 20, center.y + Math.sin(el) * 20, center.z + Math.cos(az) * Math.cos(el) * 20);
    cam.lookAt(center); cam.updateMatrixWorld();
  }
  const corners = [];
  for(const x of [box.min.x, box.max.x]) for(const y of [box.min.y, box.max.y]) for(const z of [box.min.z, box.max.z]) corners.push(new Vector3(x, y, z));
  function extent(a, e){
    const sa = az, se = el; az = a; el = e; place();
    let hw = 0, hh = 0; const p = new Vector3();
    for(const c of corners){ p.copy(c).applyMatrix4(cam.matrixWorldInverse); hw = Math.max(hw, Math.abs(p.x)); hh = Math.max(hh, Math.abs(p.y)); }
    az = sa; el = se; return [hw, hh];
  }
  let HW = 0, HH = 0;
  for(let k = 0; k < 12; k++){ const [w, h] = extent(az + k * Math.PI / 6, el); HW = Math.max(HW, w); HH = Math.max(HH, h); }
  const [w0, h0] = extent(az, el); HW = (HW + w0) / 2; HH = (HH + h0) / 2;  /* mostly the default view, with room to turn */
  function size(){
    const w = stage.clientWidth, h = stage.clientHeight || w * .62;
    renderer.setSize(w, h, false);
    const asp = w / h, m = 1.12;
    let hw = HW * m, hh = HH * m;
    if(hw / hh > asp) hh = hw / asp; else hw = hh * asp;
    cam.left = -hw; cam.right = hw; cam.top = hh; cam.bottom = -hh;
    cam.updateProjectionMatrix(); dirty = true;
  }
  /* labels */
  const layer = document.createElement("div"); layer.className = "m3d-labels"; stage.appendChild(layer);
  const labs = S.labels.map(l => { const e = document.createElement("span"); e.className = "m3d-l" + (l.dim ? " dim" : "") + (l.key ? " k" : ""); e.textContent = l.text; layer.appendChild(e); return { l, e }; });
  const cap = fig.querySelector(".m3d-note"); if(cap && S.note && !cap.textContent.trim()) cap.textContent = S.note;
  const v = new Vector3();
  function placeLabels(){
    const w = stage.clientWidth, h = stage.clientHeight;
    for(const { l, e } of labs){
      v.copy(l.at()); if(l.obj) l.obj.localToWorld(v); v.project(cam);
      const x = (v.x * .5 + .5) * w, y = (-v.y * .5 + .5) * h;
      const ow = e.offsetWidth, flip = x + ow > w - 8 && x - ow > 8;
      e.classList.toggle("flip", flip);
      e.style.transform = `translate(${(flip ? x - ow + 12 : x).toFixed(1)}px,${y.toFixed(1)}px)`;
      e.classList.toggle("on", !!(l.key && S.active === l.key));
    }
  }
  /* controls: drag to turn (touch: sideways only, so the page still scrolls) */
  const cv = renderer.domElement; let drag = null;
  cv.style.touchAction = "pan-y";
  cv.addEventListener("pointerdown", e => { drag = { x: e.clientX, y: e.clientY, az, el, touch: e.pointerType !== "mouse" }; cv.setPointerCapture(e.pointerId); fig.classList.add("grab"); });
  cv.addEventListener("pointermove", e => {
    if(!drag) return;
    az = drag.az - (e.clientX - drag.x) * .008;
    if(!drag.touch) el = MathUtils.clamp(drag.el + (e.clientY - drag.y) * .006, .08, 1.35);
    place(); dirty = true; fig.classList.add("turned");
  });
  const end = () => { drag = null; fig.classList.remove("grab"); };
  cv.addEventListener("pointerup", end); cv.addEventListener("pointercancel", end);
  cv.addEventListener("dblclick", () => { az = ISO_AZ + (+opts.az || 0); el = ISO_EL; place(); dirty = true; fig.classList.remove("turned"); });
  /* buttons */
  const ui = fig.querySelector(".m3d-ui");
  let playing = !RM.matches;
  if(ui){
    const pb = document.createElement("button"); pb.type = "button"; pb.className = "m3d-b";
    const setP = () => { pb.textContent = playing ? "一時停止" : "動かす"; pb.setAttribute("aria-pressed", playing ? "false" : "true"); };
    pb.addEventListener("click", () => { playing = !playing; setP(); last = 0; });
    setP(); ui.appendChild(pb);
    (S.toggles || []).forEach(tg => {
      const b = document.createElement("button"); b.type = "button"; b.className = "m3d-b"; b.textContent = tg.label;
      b.setAttribute("aria-pressed", tg.on ? "true" : "false");
      b.addEventListener("click", () => { tg.on = !tg.on; b.setAttribute("aria-pressed", tg.on ? "true" : "false"); tg.set(tg.on); dirty = true; });
      ui.appendChild(b);
    });
    const rs = document.createElement("button"); rs.type = "button"; rs.className = "m3d-b ghost"; rs.textContent = "向きを戻す";
    rs.addEventListener("click", () => { az = ISO_AZ + (+opts.az || 0); el = ISO_EL; place(); dirty = true; fig.classList.remove("turned"); });
    ui.appendChild(rs);
  }
  /* run only while on screen */
  let seen = false, t = 2.2, last = 0, dirty = true, raf = 0;
  function frame(ts){
    raf = 0;
    if(!seen) return;
    if(playing){ const dt = last ? Math.min(.05, (ts - last) / 1000) : 0; last = ts; t += dt; S.update.call(S, t, dt); dirty = true; }
    if(dirty){ renderer.render(scene, cam); placeLabels(); dirty = false; }
    raf = requestAnimationFrame(frame);
  }
  new IntersectionObserver(es => { seen = es[0].isIntersecting; last = 0; if(seen && !raf) raf = requestAnimationFrame(frame); }, { threshold: .05 }).observe(fig);
  new ResizeObserver(size).observe(stage);
  /* theme */
  const retheme = () => {
    P = palette(); const N = mats(P);
    for(const k in M){ M[k].color.copy(N[k].color); if("opacity" in N[k]) M[k].opacity = N[k].opacity; }
    dirty = true;
  };
  matchMedia("(prefers-color-scheme: dark)").addEventListener("change", retheme);
  new MutationObserver(retheme).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
  S.update.call(S, t, 0); place(); size();
  fig.classList.add("ready");
  return true;
}
