/* 製造工程図鑑 — runtime for the static site: menu, search, tabs, carousels. */
(function(){
"use strict";
var d = document, RM = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
function $(s, r){ return (r || d).querySelector(s); }
function $$(s, r){ return Array.prototype.slice.call((r || d).querySelectorAll(s)); }
function esc(s){ return String(s == null ? "" : s).replace(/[&<>"']/g, function(c){ return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"}[c]; }); }
function hl(s, q){
  s = String(s || ""); if(!q) return esc(s);
  var lo = s.toLowerCase(), out = "", i = 0, j;
  while((j = lo.indexOf(q, i)) >= 0){ out += esc(s.slice(i, j)) + "<mark>" + esc(s.slice(j, j + q.length)) + "</mark>"; i = j + q.length; }
  return out + esc(s.slice(i));
}
function fmt(n){ return Math.round(n).toLocaleString("ja-JP"); }

/* ---------- overlays ---------- */
var sov = $("#sov"), mov = $("#mov"), qIn = $("#q"), last = null;
function openOv(el){ last = d.activeElement; el.classList.add("on"); d.body.style.overflow = "hidden"; if(el === sov){ loadIdx(); setTimeout(function(){ qIn.focus(); }, 60); } else { var a = el.querySelector("a"); if(a) a.focus(); } }
function closeOv(){ var was = sov.classList.contains("on") || mov.classList.contains("on"); [sov, mov].forEach(function(e){ e.classList.remove("on"); }); d.body.style.overflow = ""; if(was && last && last.focus) last.focus({ preventScroll: true }); }
$("#sbtn").addEventListener("click", function(){ openOv(sov); });
$("#mbtn").addEventListener("click", function(){ openOv(mov); });
$$("[data-close]").forEach(function(b){ b.addEventListener("click", closeOv); });
d.addEventListener("keydown", function(e){
  if(e.key === "Escape") closeOv();
  if(e.key === "/" && !/input|textarea/i.test((d.activeElement || {}).tagName || "")){ e.preventDefault(); openOv(sov); }
});

/* ---------- search index (loaded on first use) ---------- */
var IDX = null, waiting = [], loading = false;
function loadIdx(cb){
  if(IDX){ if(cb) cb(); return; }
  if(cb) waiting.push(cb);
  if(loading) return; loading = true;
  fetch(d.documentElement.getAttribute("data-si")).then(function(r){ return r.json(); }).then(function(j){ IDX = j; var w = waiting; waiting = []; w.forEach(function(f){ f(); }); });
}
function has(t, q){ return String(t || "").toLowerCase().indexOf(q) >= 0; }
var qs = $("#qs"), QUICK = qs.innerHTML, composing = false;
function suggest(){
  var raw = qIn.value.trim(), q = raw.toLowerCase();
  if(!q){ qs.innerHTML = QUICK; return; }
  loadIdx(function(){
    var out = [];
    IDX.p.forEach(function(p){ if(out.length < 5 && (has(p[0], q) || has(p[1], q))) out.push("<a href=\"" + p[3] + "\">" + hl(p[0], q) + " <small>部品</small></a>"); });
    IDX.c.forEach(function(c){ if(out.length < 9 && has(c[0], q)) out.push("<a href=\"" + c[2] + "\">" + hl(c[0], q) + " <small>設備</small></a>"); });
    IDX.k.forEach(function(k){ if(out.length < 10 && has(k[0], q)) out.push("<a href=\"" + k[1] + "\">" + hl(k[0], q) + " <small>加工法</small></a>"); });
    (IDX.m || []).forEach(function(m){ if(out.length < 11 && has(m[0], q)) out.push("<a href=\"" + m[2] + "\">" + hl(m[0], q) + " <small>" + esc(m[1]) + "</small></a>"); });
    IDX.o.forEach(function(o){ if(out.length < 12 && has(o[2], q)) out.push("<a href=\"" + o[5] + "\">" + hl(o[2], q) + " <small>" + esc(o[0]) + "・" + o[1] + "</small></a>"); });
    var all = "/search/?q=" + encodeURIComponent(raw);
    qs.innerHTML = "<p lang=\"en\">SUGGESTIONS</p>" + (out.join("") || "<a href=\"" + all + "\">「" + esc(raw) + "」で全体を検索</a>") + (out.length ? "<a class=\"all\" href=\"" + all + "\">すべての結果を見る</a>" : "");
  });
}
qIn.addEventListener("compositionstart", function(){ composing = true; });
qIn.addEventListener("compositionend", function(){ composing = false; suggest(); });
qIn.addEventListener("input", function(){ if(!composing) suggest(); });
qIn.addEventListener("keydown", function(e){ if(e.key === "Enter" && !e.isComposing && qIn.value.trim()) location.href = "/search/?q=" + encodeURIComponent(qIn.value.trim()); });

/* ---------- search page ---------- */
var sres = $("#sres");
if(sres){
  var raw = (new URLSearchParams(location.search).get("q") || "").trim(), q = raw.toLowerCase();
  var si = $("#sq"); if(si) si.value = raw;
  if(q){
    $("#sh1").textContent = "「" + raw + "」";
    d.title = "「" + raw + "」の検索結果｜製造工程図鑑";
    sres.innerHTML = "<p class=\"sub\">検索しています…</p>";
    loadIdx(function(){
      var rp = IDX.p.filter(function(p){ return has(p[0], q) || has(p[1], q) || has(p[2], q); });
      var rc = IDX.c.filter(function(c){ return has(c[0], q) || has(c[1], q); });
      var ro = IDX.o.filter(function(o){ return has(o[2], q) || has(o[3], q) || has(o[4], q); });
      var rm = IDX.r.filter(function(r){ return has(r[1], q) || has(r[2], q); });
      var rk = IDX.k.filter(function(k){ return has(k[0], q); });
      var rmt = (IDX.m || []).filter(function(m){ return has(m[0], q); });
      var h = "<h2 class=\"sr\">検索結果</h2><div class=\"stats\" style=\"margin-bottom:12px\"><div><b>" + rp.length + "</b><span>部品</span></div><div><b>" + rc.length + "</b><span>設備</span></div><div><b>" + ro.length + "</b><span>工程</span></div><div><b>" + rm.length + "</b><span>仕様・メーカー</span></div></div>";
      if(!(rp.length + rc.length + ro.length + rm.length + rk.length + rmt.length)){ sres.innerHTML = h + "<p class=\"sub\" style=\"margin-top:32px\">当てはまる項目がありません。表記を変えるか、短い言葉で試してください（例：研削、プレス）。</p>"; return; }
      if(rmt.length) h += "<div class=\"gblock\"><h3>工作機械図鑑<small>" + rmt.length + "</small></h3>" + rmt.map(function(m){ return "<a class=\"use\" href=\"" + m[2] + "\"><span class=\"w\"><b>" + hl(m[0], q) + "</b><small>" + esc(m[1]) + "</small></span></a>"; }).join("") + "</div>";
      if(rk.length) h += "<div class=\"gblock\"><h3>加工法<small>" + rk.length + "</small></h3>" + rk.map(function(k){ return "<a class=\"use\" href=\"" + k[1] + "\"><span class=\"w\"><b>" + hl(k[0], q) + "</b></span></a>"; }).join("") + "</div>";
      if(rc.length) h += "<div class=\"gblock\"><h3>設備<small>" + rc.length + "</small></h3>" + rc.map(function(c){ return "<a class=\"use\" href=\"" + c[2] + "\"><span class=\"w\"><b>" + hl(c[0], q) + "</b><small>" + esc(c[3]) + "</small></span><span class=\"s\">" + hl(c[1], q) + "</span><span class=\"m\"></span></a>"; }).join("") + "</div>";
      if(rp.length) h += "<div class=\"gblock\"><h3>部品<small>" + rp.length + "</small></h3>" + rp.map(function(p){ return "<a class=\"use\" href=\"" + p[3] + "\"><span class=\"w\"><b>" + hl(p[0], q) + "</b><small>" + esc(p[4]) + "</small></span><span class=\"s\">" + hl(p[2], q) + "</span><span class=\"m\">" + hl(p[1], q) + "</span></a>"; }).join("") + "</div>";
      if(rm.length) h += "<div class=\"gblock\"><h3>設備の仕様・メーカー<small>" + rm.length + "</small></h3>" + rm.map(function(r){ return "<a class=\"use\" href=\"" + r[6] + "\"><span class=\"w\"><b>" + esc(r[0]) + " <span class=\"role" + (r[7] === "i" ? " i" : "") + "\">" + (r[7] === "i" ? "検査" : "設備") + "</span></b><small>" + esc(r[3]) + " · <span class=\"tn\">" + r[4] + "</span>" + esc(r[5]) + "</small></span><span class=\"s\">" + hl(r[1], q) + "</span><span class=\"m\">" + hl(r[2], q) + "</span></a>"; }).join("") + "</div>";
      if(ro.length) h += "<div class=\"gblock\"><h3>工程<small>" + ro.length + "</small></h3>" + ro.map(function(o){ return "<a class=\"use\" href=\"" + o[5] + "\"><span class=\"w\"><b>" + esc(o[0]) + "</b><small><span class=\"tn\">" + o[1] + "</span>" + hl(o[2], q) + "</small></span><span class=\"s\">" + hl(o[3], q) + "</span><span class=\"m\">" + hl(o[4], q) + "</span></a>"; }).join("") + "</div>";
      sres.innerHTML = h;
    });
  }
}

/* ---------- machine-tool finder ---------- */
var selF = $("#selector"), selD = $("#seldata");
if(selF && selD){
  var SD = JSON.parse(selD.textContent), NM = {};
  SD.names.forEach(function(x){ NM[x[0]] = x; });
  function val(name){ var e = selF.querySelector("input[name=" + name + "]:checked"); return e ? e.value : ""; }
  function runSel(){
    var a = { shape: val("shape"), prec: val("prec"), vol: val("vol"), size: val("size") }, res = [];
    Object.keys(SD.t).forEach(function(slug){
      var t = SD.t[slug], sc = 0;
      var si = t[0].indexOf(a.shape);
      if(si < 0) return;
      sc += si === 0 ? 4 : 2;                                   // primary shape counts more
      if(a.prec === "high") sc += t[1].indexOf("high") >= 0 ? 2 : -3; else if(t[1].indexOf("std") < 0) sc -= 3;
      sc += t[2].indexOf(a.vol) >= 0 ? 2 : -1;
      sc += t[3].indexOf(a.size) >= 0 ? 1 : -2;
      if(sc >= 2) res.push([sc, slug]);
    });
    res.sort(function(x, y){ return y[0] - x[0]; });
    var box = $("#selres");
    if(!res.length){ box.innerHTML = "<p class=\"sub\">この組み合わせに合う機種は、この図鑑の範囲では見つかりませんでした。条件を1つ変えて試してください。</p>"; return; }
    box.innerHTML = "<p class=\"selh\">まず検討したい機種</p><div class=\"list\">" + res.slice(0, 4).map(function(x, i){ var n = NM[x[1]]; return "<a class=\"li" + (i ? "" : " top") + "\" href=\"" + n[2] + "\"><span class=\"t\">" + esc(n[1]) + "</span><span class=\"n\">" + esc(SD.t[x[1]][4]) + "</span></a>"; }).join("") + "</div><p class=\"selnote\">目安です。実際には、試し削りやメーカーへの相談で確認してください。</p>";
  }
  selF.addEventListener("change", runSel);
  runSel();
}

/* ---------- carousels ---------- */
$$(".track").forEach(function(t){
  function upd(){ var bs = $$("[data-car=\"" + t.id + "\"]"); if(bs.length === 2){ bs[0].disabled = t.scrollLeft < 4; bs[1].disabled = t.scrollLeft + t.clientWidth > t.scrollWidth - 4; } }
  t.addEventListener("scroll", upd, { passive: true }); upd();
});

/* ---------- tabs (every state is already in the page) ---------- */
function countFrom(oldP, newP){
  if(RM || !oldP) return;
  var a = $$("[data-to]", oldP), b = $$("[data-to]", newP);
  b.forEach(function(el, i){
    var to = +el.getAttribute("data-to"), from = a[i] ? +a[i].getAttribute("data-to") : to, t0 = null;
    if(from === to) return;
    function step(ts){ if(t0 === null) t0 = ts; var k = Math.min(1, (ts - t0) / 650), e = 1 - Math.pow(1 - k, 3); el.textContent = fmt(from + (to - from) * e); if(k < 1) requestAnimationFrame(step); }
    requestAnimationFrame(step);
  });
}
function selectTab(btn, focus){
  var list = btn.closest("[role=tablist]"), old = list.querySelector("[aria-selected=true]");
  if(old === btn) return;
  var oldP = old ? d.getElementById(old.getAttribute("aria-controls")) : null, newP = d.getElementById(btn.getAttribute("aria-controls"));
  if(old){ old.setAttribute("aria-selected", "false"); old.setAttribute("tabindex", "-1"); }
  btn.setAttribute("aria-selected", "true"); btn.removeAttribute("tabindex");
  if(oldP) oldP.hidden = true;
  if(newP){ newP.hidden = false; countFrom(oldP, newP); }
  if(focus) btn.focus();
  if(list.id === "seg2") $$(".cc").forEach(function(c){ c.classList.toggle("on", c.getAttribute("data-cc") === btn.getAttribute("data-pt")); });
}
d.addEventListener("click", function(e){
  var t = e.target; if(!t || !t.closest) return;
  var tab = t.closest("[role=tab]");
  if(tab){ selectTab(tab); return; }
  var cc = t.closest(".cc [data-pt]");
  if(cc){ var b = $("#seg2 [data-pt=\"" + cc.getAttribute("data-pt") + "\"]"); if(b){ selectTab(b); $("#shift").scrollIntoView({ behavior: RM ? "auto" : "smooth" }); } return; }
  var c = t.closest("[data-car]");
  if(c){ var tr = d.getElementById(c.getAttribute("data-car")); if(tr) tr.scrollBy({ left: +c.getAttribute("data-dir") * tr.clientWidth * .8, behavior: RM ? "auto" : "smooth" }); return; }
  if(t.closest(".mm a") || t.closest("#qs a")) closeOv();
});
d.addEventListener("keydown", function(e){
  var tab = e.target && e.target.closest && e.target.closest("[role=tab]");
  if(!tab || (e.key !== "ArrowRight" && e.key !== "ArrowLeft")) return;
  var tabs = $$("[role=tab]", tab.closest("[role=tablist]")), i = tabs.indexOf(tab);
  var n = tabs[(i + (e.key === "ArrowRight" ? 1 : tabs.length - 1)) % tabs.length];
  e.preventDefault(); selectTab(n, true);
});

/* ---------- composition table filter ---------- */
var od = $("#onlydiff");
if(od) od.addEventListener("change", function(){ $("#matrix").classList.toggle("only", od.checked); });

/* ---------- operation rail: keep the current step in view ---------- */
var cur = $(".steps [aria-current]");
if(cur){ var r = cur.closest(".steps"); r.scrollLeft = Math.max(0, cur.parentNode.offsetLeft - r.clientWidth / 2 + 56); }

/* ---------- training hub: show the visitor's own best score ---------- */
$$("[data-simbest]").forEach(function(a){
  try {
    var b = JSON.parse(localStorage.getItem("mts-sim-" + a.getAttribute("data-simbest")) || "null"), el = a.querySelector(".best");
    if(b && el){ el.textContent = "BEST " + b.p + " · " + b.g; el.hidden = false; }
  } catch(e){}
});
})();

/* ---------- atlas layer: reading bar, header, reveals, statement, counters ---------- */
(function(){
"use strict";
var d = document, root = d.documentElement, RM = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
var bar = d.createElement("div"); bar.className = "rd"; bar.setAttribute("aria-hidden", "true"); d.body.appendChild(bar);
var hero = d.querySelector(".home .hero"), stmt = d.querySelectorAll(".stmt .q span, .stmt .q em");
var lastY = window.scrollY, ticking = false;
function frame(){
  ticking = false;
  var y = window.scrollY, h = root.scrollHeight - window.innerHeight;
  bar.style.transform = "scaleX(" + (h > 0 ? Math.min(1, y / h) : 0) + ")";
  lastY = y;
  if(RM) return;
  if(stmt.length){
    var line = window.innerHeight * .62;
    for(var i = 0; i < stmt.length; i++){ var r = stmt[i].getBoundingClientRect(); stmt[i].classList.toggle("on", r.top < line); }
  }
}
window.addEventListener("scroll", function(){ if(!ticking){ ticking = true; requestAnimationFrame(frame); } }, { passive: true });
frame();
if(hero) requestAnimationFrame(function(){ requestAnimationFrame(function(){ hero.classList.add("in"); }); });

/* process ticker: drifts on its own, but stays a normal scroller you can swipe or drag */
var tk = d.querySelector(".tick");
if(tk){
  var pos = 0, hold = 0, half = 0, own = false, drag = null;
  function measure(){ half = tk.querySelector(".row>div").offsetWidth; }
  function wrap(){ if(!half) return; if(tk.scrollLeft >= half){ tk.scrollLeft -= half; } else if(tk.scrollLeft <= 0 && hold){ tk.scrollLeft += half; } pos = tk.scrollLeft; }
  function pause(){ hold = Date.now() + 2600; }
  measure(); window.addEventListener("resize", measure);
  ["touchstart", "wheel", "keydown", "focusin"].forEach(function(ev){ tk.addEventListener(ev, pause, { passive: true }); });
  tk.addEventListener("mouseenter", function(){ hold = Infinity; });
  tk.addEventListener("mouseleave", function(){ if(!drag) pause(); });
  tk.addEventListener("scroll", function(){ if(own){ own = false; return; } pos = tk.scrollLeft; pause(); wrap(); }, { passive: true });
  tk.addEventListener("pointerdown", function(e){ if(e.pointerType !== "mouse") return; drag = { x: e.clientX, s: tk.scrollLeft, moved: false }; hold = Infinity; });
  window.addEventListener("pointermove", function(e){ if(!drag) return; var dx = e.clientX - drag.x; if(Math.abs(dx) > 4){ drag.moved = true; tk.classList.add("drag"); } tk.scrollLeft = drag.s - dx; });
  window.addEventListener("pointerup", function(){ if(!drag) return; var m = drag.moved; drag = null; setTimeout(function(){ tk.classList.remove("drag"); }, 0); if(!tk.matches(":hover")) pause(); if(m) pause(); });
  tk.addEventListener("click", function(e){ if(tk.classList.contains("drag")) e.preventDefault(); }, true);
  var seen = true;
  if("IntersectionObserver" in window) new IntersectionObserver(function(es){ seen = es[0].isIntersecting; }).observe(tk);
  var t0 = 0;
  (function loop(ts){
    var dt = t0 ? Math.min(64, ts - t0) : 16; t0 = ts;
    if(!RM && seen && Date.now() > hold && half){ pos += dt * .04; if(pos >= half) pos -= half; own = true; tk.scrollLeft = pos; }
    requestAnimationFrame(loop);
  })(0);
}

function count(el){
  var to = +el.getAttribute("data-n"), t0 = null;
  if(RM || !to){ el.textContent = to.toLocaleString("ja-JP"); return; }
  function step(ts){ if(t0 === null) t0 = ts; var k = Math.min(1, (ts - t0) / 1600), e = 1 - Math.pow(1 - k, 4); el.textContent = Math.round(to * e); if(k < 1) requestAnimationFrame(step); }
  requestAnimationFrame(step);
}
var els = d.querySelectorAll("[data-r], [data-n]");
if(!("IntersectionObserver" in window)){ Array.prototype.forEach.call(els, function(e){ e.classList.add("in"); }); return; }
var io = new IntersectionObserver(function(es){
  es.forEach(function(e){
    if(!e.isIntersecting) return;
    e.target.classList.add("in");
    if(e.target.hasAttribute("data-n")) count(e.target);
    io.unobserve(e.target);
  });
}, { rootMargin: "0px 0px -8% 0px", threshold: .08 });
Array.prototype.forEach.call(els, function(e){ io.observe(e); });
if(stmt.length) frame();
})();

/* ---------- glossary: remember where you came from, preview on hover, filter ---------- */
(function(){
"use strict";
var d = document, RM = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
var GL = "/machine-tools/glossary/", onGL = location.pathname.indexOf(GL) === 0, onGLIndex = location.pathname === GL, KEY = "gl-back", RKEY = "gl-restore";
function ss(k, v){ try { if(v === undefined) return JSON.parse(sessionStorage.getItem(k) || "null"); if(v === null) sessionStorage.removeItem(k); else sessionStorage.setItem(k, JSON.stringify(v)); } catch(e){ return null; } }
/* returning from the glossary: put the reader back where they were */
var rs = ss(RKEY);
if(rs && rs.u === location.href.split("#")[0]){ ss(RKEY, null); window.__glBack = 1; (document.readyState === "complete" ? function(f){ setTimeout(f, 0); } : function(f){ window.addEventListener("load", f); })(function(){ window.scrollTo(0, rs.y); }); }
/* leaving for the glossary */
if(!onGL) d.addEventListener("click", function(e){
  var a = e.target.closest && e.target.closest('a[href^="' + GL + '"]');
  if(!a) return;
  ss(KEY, { u: location.href.split("#")[0], t: ((d.querySelector("main h1.d1, main h1.d2") || {}).textContent || d.title.split("｜")[0] || "前のページ").trim(), y: window.scrollY });
}, true);

if(onGL){
  var back = ss(KEY), ref = d.referrer.split("#")[0];
  if(back && back.u !== location.href.split("#")[0]){
    var b = d.createElement("a"); b.className = "glback"; b.href = back.u; b.hidden = true;
    b.innerHTML = '<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M10 3 5 8l5 5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg><span></span>';
    b.querySelector("span").textContent = "「" + back.t + "」に戻る";
    d.body.appendChild(b);
    requestAnimationFrame(function(){ requestAnimationFrame(function(){ b.hidden = false; }); });
    b.addEventListener("click", function(e){
      e.preventDefault();
      ss(RKEY, { u: back.u, y: back.y }); ss(KEY, null);
      if(ref === back.u && history.length > 1) history.back(); else location.href = back.u;
    });
  }
  /* jumping between terms keeps a single history entry, so "back" returns to the article */
  function hit(id){ var el = d.getElementById(id); if(!el) return; d.querySelectorAll(".gt.hit").forEach(function(x){ x.classList.remove("hit"); }); el.classList.add("hit"); }
  d.addEventListener("click", function(e){
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if(!a) return;
    var id = a.getAttribute("href").slice(1), el = d.getElementById(id);
    if(!el) return;
    e.preventDefault();
    history.replaceState(null, "", "#" + id);
    el.scrollIntoView({ behavior: RM ? "auto" : "smooth", block: "start" });
    if(id.indexOf("t-") === 0) hit(id);
  });
  if(location.hash.indexOf("#t-") === 0) hit(location.hash.slice(1));
  /* filter */
  var q = d.getElementById("gq"), arts = d.querySelectorAll(".gt"), cats = d.querySelectorAll(".gcat"), none = d.getElementById("gnone");
  if(q) q.addEventListener("input", function(){
    var v = q.value.trim().toLowerCase(), any = false;
    arts.forEach(function(a){ var ok = !v || a.getAttribute("data-s").indexOf(v) >= 0 || a.textContent.toLowerCase().indexOf(v) >= 0; a.hidden = !ok; if(ok) any = true; });
    cats.forEach(function(c){ c.hidden = !c.querySelector(".gt:not([hidden])"); });
    none.hidden = any;
  });
}

/* hover preview (mouse / trackpad only; a tap simply opens the glossary) */
var src = d.documentElement.getAttribute("data-gj");
if(!src || !(window.matchMedia && window.matchMedia("(hover: hover) and (pointer: fine)").matches)) return;
var data = null, tip = null, timer = 0, cur = null;
function load(cb){ if(data) return cb(); fetch(src).then(function(r){ return r.json(); }).then(function(j){ data = j; cb(); }).catch(function(){}); }
function show(a){
  var t = data && data[a.getAttribute("data-t") || (a.hash || "").replace("#t-", "")];
  if(!t || cur !== a) return;
  if(!tip){ tip = d.createElement("div"); tip.className = "gtip"; tip.setAttribute("role", "tooltip"); d.body.appendChild(tip); }
  tip.innerHTML = ""; var b = d.createElement("b"), i = d.createElement("i"), p = d.createElement("p"), s = d.createElement("small");
  b.textContent = t[0]; i.textContent = t[1]; p.textContent = t[2]; s.textContent = onGL ? "クリックでこの用語へ移動" : "クリックで用語辞典を開く";
  tip.appendChild(b); tip.appendChild(i); tip.appendChild(p); tip.appendChild(s);
  var r = a.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight;
  var x = Math.max(16, Math.min(r.left + r.width / 2 - w / 2, window.innerWidth - w - 16));
  var y = r.top - h - 10 < 64 ? r.bottom + 10 : r.top - h - 10;
  tip.style.left = x + "px"; tip.style.top = y + "px"; tip.style.transformOrigin = (r.left + r.width / 2 - x) + "px " + (y > r.top ? "0" : "100%"); tip.classList.add("on");
}
function hide(){ clearTimeout(timer); cur = null; if(tip) tip.classList.remove("on"); }
d.addEventListener("mouseover", function(e){
  var a = e.target.closest && e.target.closest("a.gl, .gt .rl a");
  if(!a || a === cur) return;
  cur = a; clearTimeout(timer);
  timer = setTimeout(function(){ load(function(){ show(a); }); }, 220);
});
d.addEventListener("mouseout", function(e){ var a = e.target.closest && e.target.closest("a.gl, .gt .rl a"); if(a && !a.contains(e.relatedTarget)) hide(); });
window.addEventListener("scroll", hide, { passive: true });
})();

/* ---------- motion layer ---------- */
(function(){
"use strict";
var d = document, RM = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
/* header: highlight follows the hovered link */
var nav = d.querySelector(".gn nav");
if(nav){
  var hl = d.createElement("span"); hl.className = "gn-hl"; hl.setAttribute("aria-hidden", "true"); nav.appendChild(hl);
  nav.addEventListener("mouseover", function(e){
    var a = e.target.closest && e.target.closest("a"); if(!a || !nav.contains(a)) return;
    hl.style.left = a.offsetLeft + "px"; hl.style.width = a.offsetWidth + "px";
  });
}
/* menu: stagger the items */
d.querySelectorAll(".ov .mm").forEach(function(mm){
  var k = 0; mm.querySelectorAll(":scope > a, .grp > *").forEach(function(el){ el.style.setProperty("--k", k++); });
});
/* tabs: a sliding indicator */
d.querySelectorAll(".seg[role=tablist]").forEach(function(seg){
  var ind = d.createElement("span"); ind.className = "seg-ind"; ind.setAttribute("aria-hidden", "true"); seg.insertBefore(ind, seg.firstChild); seg.classList.add("js-ind");
  function move(){ var b = seg.querySelector("[aria-selected=true]"); if(!b) return; ind.style.left = b.offsetLeft + "px"; ind.style.width = b.offsetWidth + "px"; }
  move(); window.addEventListener("resize", move); if(d.fonts && d.fonts.ready) d.fonts.ready.then(move);
  new MutationObserver(move).observe(seg, { attributes: true, subtree: true, attributeFilter: ["aria-selected"] });
});
/* accordions open and close smoothly */
d.querySelectorAll("details.qa").forEach(function(det){
  var sum = det.querySelector("summary"), body = det.querySelector(".qb"); if(!sum || !body || RM) return;
  var anim = null;
  sum.addEventListener("click", function(e){
    e.preventDefault(); if(anim) anim.cancel();
    var open = det.open, h0 = det.offsetHeight;
    if(!open){ det.open = true; }
    var h1 = open ? sum.offsetHeight : det.offsetHeight;
    det.style.overflow = "hidden";
    anim = det.animate({ height: [h0 + "px", h1 + "px"] }, { duration: open ? 260 : 380, easing: "cubic-bezier(.16,1,.3,1)" });
    if(!open) body.animate({ opacity: [0, 1], transform: ["translateY(-6px)", "none"] }, { duration: 380, easing: "cubic-bezier(.16,1,.3,1)" });
    anim.onfinish = function(){ if(open) det.open = false; det.style.overflow = ""; anim = null; };
  });
});
/* copy a link to a section */
var toast = null, tt = 0;
function say(msg){
  if(!toast){ toast = d.createElement("div"); toast.className = "toast"; toast.setAttribute("role", "status"); d.body.appendChild(toast); }
  toast.textContent = msg; toast.classList.add("on"); clearTimeout(tt); tt = setTimeout(function(){ toast.classList.remove("on"); }, 1800);
}
d.querySelectorAll(".gguide h2[id], .pblk[id] > header h3, .prac[id] .hd h2").forEach(function(h){
  var id = h.id || h.closest("[id]").id; if(!id) return;
  var b = d.createElement("button"); b.type = "button"; b.className = "hlink"; b.textContent = "#"; b.setAttribute("aria-label", "この見出しへのリンクをコピー");
  b.addEventListener("click", function(e){
    e.preventDefault(); e.stopPropagation();
    var url = location.href.split("#")[0] + "#" + id;
    (navigator.clipboard ? navigator.clipboard.writeText(url) : Promise.reject()).then(function(){ say("リンクをコピーしました"); b.textContent = "✓"; b.classList.add("done"); setTimeout(function(){ b.textContent = "#"; b.classList.remove("done"); }, 1600); }, function(){ history.replaceState(null, "", "#" + id); say("アドレス欄のリンクを使えます"); });
  });
  h.appendChild(b);
});
/* a soft light follows the pointer on dark panels */
if(window.matchMedia && window.matchMedia("(hover: hover) and (pointer: fine)").matches && !RM){
  d.querySelectorAll(".tile.dk").forEach(function(t){
    t.addEventListener("pointermove", function(e){ var r = t.getBoundingClientRect(); t.style.setProperty("--mx", (e.clientX - r.left) + "px"); t.style.setProperty("--my", (e.clientY - r.top) + "px"); });
  });
}
})();

/* ---------- figures: every rule here keys off the shared markup, so new pages inherit it ----------
   .anat > figure.stage, .pvis > figure.stage (assemblies), figure[data-td]  -> teardown (exploded view)
   svg.ilu with .a / .mfe / .hl / .cool / .cutl / .beam                      -> process motion
   svg.ilu with .bal + .balt beside ol.notes                                 -> numbered callouts, linked to the list
   .lab svg (charts and diagrams in the guides)                              -> lines draw in
   .oplist                                                                   -> process rail that follows the reader
   opt out of any of them with data-motion="off" on the figure or list */
(function(){
"use strict";
var d = document, RM = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches, HAS_IO = "IntersectionObserver" in window;
function cls(el){ return (el.getAttribute("class") || "").trim(); }
function off(el){ return !!(el.closest && el.closest('[data-motion="off"]')); }
function len(el){ try { return Math.ceil(el.getTotalLength()) + 1; } catch(e){ return 0; } }
function dashed(el){ var v = getComputedStyle(el).strokeDasharray; return v && v !== "none"; }
/* run fn once when el comes near, and keep a "live" class while it is on screen */
function watch(el, near, fn, opt){
  if(!HAS_IO){ near(); fn(); return; }
  var done = false, pre = false;
  new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting && !pre){ pre = true; near(); } }); }, { rootMargin: "300px 0px" }).observe(el);
  new IntersectionObserver(function(es){ es.forEach(function(e){
    el.classList.toggle("live", e.isIntersecting);
    if(e.isIntersecting && !done){ done = true; if(!pre){ pre = true; near(); } fn(); }
  }); }, opt || { threshold: .35 }).observe(el);
}

/* ---- callouts: balloons and leaders appear in order; list and drawing point at each other ---- */
function callouts(svg){
  var ts = svg.querySelectorAll(".balt"); if(!ts.length) return null;
  var map = {}, order = 0, pend = [];
  [].forEach.call(svg.querySelectorAll(".leadl, .leadd, .bal, .balt"), function(el){
    pend.push(el);
    if(cls(el) !== "balt") return;
    var k = el.textContent.trim(); order++;
    pend.forEach(function(p){ p.style.setProperty("--n", order); p.setAttribute("data-k", k); if(cls(p) === "leadl") p.style.setProperty("--len", len(p)); });
    (map[k] = map[k] || []).push.apply(map[k], pend); pend = [];
  });
  svg.classList.add("co");
  var box = svg.closest(".anat"), list = box && box.querySelector("ol.notes"), lis = {};
  if(list) [].forEach.call(list.children, function(li){ var n = li.querySelector(".no"); if(n) lis[n.textContent.trim()] = li; });
  var sticky = null;
  function pick(k){
    svg.classList.toggle("pick", !!k);
    [].forEach.call(svg.querySelectorAll(".co .on"), function(x){ x.classList.remove("on"); });
    Object.keys(lis).forEach(function(n){ lis[n].classList.toggle("on", n === k); });
    if(k && map[k]) map[k].forEach(function(x){ x.classList.add("on"); });
    if(api.onpick) api.onpick(k);
  }
  Object.keys(lis).forEach(function(k){
    var li = lis[k];
    li.addEventListener("mouseenter", function(){ pick(k); });
    li.addEventListener("mouseleave", function(){ pick(sticky); });
    li.addEventListener("click", function(e){ if(e.target.closest("a")) return; sticky = sticky === k ? null : k; pick(sticky); });
  });
  Object.keys(map).forEach(function(k){ map[k].forEach(function(x){
    x.addEventListener("mouseenter", function(){ pick(k); });
    x.addEventListener("mouseleave", function(){ pick(sticky); });
  }); });
  var api = {
    map: map,
    show: function(){ svg.classList.add("cin"); },
    hide: function(){ svg.classList.remove("cin"); }
  };
  return api;
}

/* ---- teardown + callouts: each leader stays attached to its part while the parts move apart ---- */
function link(svg, co){
  var parts = [].slice.call(svg.querySelectorAll("g.td")), pk = {}, legs = [], resolved = false;
  function offs(g){ var cs = getComputedStyle(g); return [parseFloat(cs.getPropertyValue("--dx")) || 0, parseFloat(cs.getPropertyValue("--dy")) || 0]; }
  /* which parts does each number name: the figure's data-pk (checked by hand, see tools/callout_parts.json),
     else the topmost part painted under the leader's dot */
  var fixed = null; try { fixed = JSON.parse(svg.getAttribute("data-pk") || "null"); } catch(e){}
  function resolve(){
    resolved = true;
    Object.keys(co.map).forEach(function(k){
      var dot = null, line = null;
      co.map[k].forEach(function(x){ var c = cls(x); if(c.indexOf("leadd") === 0) dot = x; if(c.indexOf("leadl") === 0) line = x; });
      if(!dot) return;
      var gs = [];
      if(fixed && fixed[k]) gs = fixed[k].map(function(i){ return parts[i]; }).filter(Boolean);
      if(!gs.length){
        var cx = +dot.getAttribute("cx"), cy = +dot.getAttribute("cy"), g = null, m = dot.getScreenCTM();
        if(m && d.elementsFromPoint){
          var px = m.a * cx + m.c * cy + m.e, py = m.b * cx + m.d * cy + m.f;
          if(px > 0 && py > 0 && px < innerWidth && py < innerHeight)
            d.elementsFromPoint(px, py).some(function(el){ var t = el.closest && el.closest("g.td"); if(t && svg.contains(t)){ g = t; return true; } return false; });
        }
        if(!g){
          var best = 0;
          parts.forEach(function(p){ var b = p.getBBox(), a = b.width * b.height; if(cx >= b.x - 2 && cx <= b.x + b.width + 2 && cy >= b.y - 2 && cy <= b.y + b.height + 2 && (!g || a < best)){ g = p; best = a; } });
        }
        if(g) gs = [g];
      }
      if(!gs.length) return;
      pk[k] = gs;
      var o = offs(gs[0]); dot.style.setProperty("--ldx", o[0] + "px"); dot.style.setProperty("--ldy", o[1] + "px"); dot.classList.add("tdl");
      if(line){
        var x1 = +line.getAttribute("x1"), y1 = +line.getAttribute("y1"), x2 = +line.getAttribute("x2"), y2 = +line.getAttribute("y2");
        var dcx = +dot.getAttribute("cx"), dcy = +dot.getAttribute("cy");
        var first = Math.hypot(x1 - dcx, y1 - dcy) <= Math.hypot(x2 - dcx, y2 - dcy);
        legs.push({ el: line, a: first ? "x1" : "x2", b: first ? "y1" : "y2", x: first ? x1 : x2, y: first ? y1 : y2, dx: o[0], dy: o[1] });
      }
    });
  }
  var raf = 0, k0 = 0;
  function ease(t){ return 1 - Math.pow(1 - t, 4); }
  co.onpick = function(k){
    if(!resolved) resolve();
    parts.forEach(function(p){ p.classList.remove("on"); });
    svg.classList.toggle("tdpick", !!(k && pk[k]));
    if(k && pk[k]) pk[k].forEach(function(g){ g.classList.add("on"); });
  };
  return function(on){
    if(!resolved) resolve();
    cancelAnimationFrame(raf);
    var from = k0, to = on ? 1 : 0, t0 = performance.now(), dur = RM ? 0 : 950;
    (function step(ts){
      var t = dur ? Math.min(1, (ts - t0) / dur) : 1; k0 = from + (to - from) * ease(t);
      legs.forEach(function(l){ l.el.setAttribute(l.a, (l.x + l.dx * k0).toFixed(1)); l.el.setAttribute(l.b, (l.y + l.dy * k0).toFixed(1)); });
      if(t < 1) raf = requestAnimationFrame(step);
    })(t0);
  };
}

/* ---- process motion: arrows and machined faces draw in, heat and coolant keep moving while visible ---- */
function motion(svg){
  var lines = [].filter.call(svg.querySelectorAll(".a, .mfe"), function(el){ return el.tagName !== "text" && !dashed(el); });
  var loops = svg.querySelectorAll(".hl, .cool, .cutl, .cutframe, .beam, .beamf");
  if(!lines.length && !loops.length && !svg.querySelector(".af")) return false;
  lines.forEach(function(el){ el.style.setProperty("--len", len(el)); });
  [].forEach.call(svg.querySelectorAll(".hl"), function(el, i){ el.style.setProperty("--n", i % 6); });
  svg.classList.add("mo");
  return true;
}

/* ---- teardown: split the flattened drawing at each outline (class="el") and move the parts apart ---- */
var NOTE = /^(a|af|al|hl|lead|leadl|leadd|bal|balt|no|tol|tbg|tbl|ttl)$/;
function explode(svg){
  var vb = svg.viewBox && svg.viewBox.baseVal; if(!vb || !vb.width) return 0;
  var W = vb.width, H = vb.height, kids = [].slice.call(svg.children);
  var comps = [], cur = [], notes = [], shadow = [];
  kids.forEach(function(el){
    var t = el.tagName.toLowerCase(); if(t === "defs" || t === "title" || t === "desc" || t === "style") return;
    var c = cls(el), c0 = c.split(/\s+/)[0];
    if(c0 === "sh"){ shadow.push(el); return; }
    if(t === "text" || NOTE.test(c)){ notes.push(el); return; }
    cur.push(el);
    if(c0 === "el"){ comps.push(cur); cur = []; }
  });
  if(cur.length) comps.push(cur);
  if(comps.length < 6) return 0;
  var box = comps.map(function(c){
    var x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    c.forEach(function(e){ try { var b = e.getBBox(); if(!b.width && !b.height) return; x0 = Math.min(x0, b.x); y0 = Math.min(y0, b.y); x1 = Math.max(x1, b.x + b.width); y1 = Math.max(y1, b.y + b.height); } catch(err){} });
    if(x0 > x1) return [0, 0, 0, 0, 0];
    return [x0, y0, x1, y1, (x1 - x0) * (y1 - y0)];
  });
  var n = comps.length, amax = Math.max.apply(null, box.map(function(b){ return b[4]; }));
  if(!amax) return 0;
  /* the base: among the large parts, the one reaching lowest */
  var base = -1;
  box.forEach(function(b, i){ if(b[4] >= .18 * amax && (base < 0 || b[3] > box[base][3] || (b[3] === box[base][3] && b[4] > box[base][4]))) base = i; });
  var bx = (box[base][0] + box[base][2]) / 2, by = (box[base][1] + box[base][3]) / 2;
  /* small parts ride along with the part they sit on */
  var small = .004 * W * H, parent = [];
  for(var i = 0; i < n; i++){
    parent[i] = i;
    if(box[i][4] >= small) continue;
    var cx = (box[i][0] + box[i][2]) / 2, cy = (box[i][1] + box[i][3]) / 2, best = -1;
    for(var j = 0; j < n; j++){
      if(j === i || box[j][4] < small) continue;
      if(box[j][0] - 4 <= cx && cx <= box[j][2] + 4 && box[j][1] - 4 <= cy && cy <= box[j][3] + 4 && (best < 0 || box[j][4] < box[best][4])) best = j;
    }
    if(best >= 0) parent[i] = best;
  }
  var mv = {};
  for(i = 0; i < n; i++){
    if(parent[i] !== i) continue;
    if(i === base){ mv[i] = [0, 0]; continue; }
    /* spread outward in proportion to the distance from the base, with a lift, so neighbours separate */
    var b = box[i], vx = (b[0] + b[2]) / 2 - bx, vy = (b[1] + b[3]) / 2 - by - .18 * H, L = Math.hypot(vx, vy) || 1, S = Math.max(W, H);
    var dist = Math.max(.06 * S, Math.min(.17 * S, L * .42));
    var dx = vx / L * dist, dy = vy / L * dist, m = 4, ex = dx, ey = dy;
    if(b[0] + dx < m) dx = m - b[0];
    if(b[2] + dx > W - m) dx = W - m - b[2];
    if(b[1] + dy < m) dy = m - b[1];
    if(b[3] + dy > H - m) dy = H - m - b[3];
    if((dx > 0) !== (ex > 0) && Math.abs(vx) > 1) dx = 0;
    if((dy > 0) !== (ey > 0) && Math.abs(vy) > 1) dy = 0;
    mv[i] = [dx, dy];
  }
  var NS = "http://www.w3.org/2000/svg";
  shadow.forEach(function(e){ svg.appendChild(e); });
  comps.forEach(function(c, i){
    var g = d.createElementNS(NS, "g"), v = mv[parent[i]] || [0, 0];
    g.setAttribute("class", "td");
    g.setAttribute("style", "--dx:" + v[0].toFixed(1) + "px;--dy:" + v[1].toFixed(1) + "px;--i:" + Math.min(i, 40));
    c.forEach(function(e){ g.appendChild(e); });
    svg.appendChild(g);
  });
  var gn = d.createElementNS(NS, "g"); gn.setAttribute("class", "tdn");
  notes.forEach(function(e){ gn.appendChild(e); }); svg.appendChild(gn);
  return n;
}
function assembly(){
  var h = d.querySelector("h1.kicker");
  return /assembl|-test\b|-unit\b/.test(location.pathname) || (h && /組立|アセンブリ|ユニット|試験/.test(h.textContent));
}
var BTN = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M8 2v4M8 10v4M2 8h4M10 8h4"/></svg><span>分解して見る</span>';

var cands = [].slice.call(d.querySelectorAll("figure[data-td], .anat > figure.stage"));
if(assembly()) cands = cands.concat([].slice.call(d.querySelectorAll(".pvis > figure.stage")));
var tdSet = new Set(cands.filter(function(f){ return f.getAttribute("data-td") !== "off" && !off(f) && f.querySelector("svg.ilu"); }));

/* every large drawing on the page */
d.querySelectorAll("svg.ilu").forEach(function(svg){
  if(svg.closest(".thumb, .tile, .hero, .card, .gtip") || off(svg)) return;
  var fig = svg.closest("figure, .stage") || svg.parentNode;
  var td = tdSet.has(fig), co = null, mo = false, ctl = null;
  watch(fig, function(){
    if(td && explode(svg)){
      fig.classList.add("tdfig");
      var b = d.createElement("button"); b.type = "button"; b.className = "tdbtn"; b.setAttribute("aria-pressed", "false"); b.innerHTML = BTN;
      var cap = fig.querySelector("figcaption"); if(cap && cap.parentNode === fig) fig.insertBefore(b, cap); else fig.appendChild(b);
      ctl = { fig: fig, btn: b };
    }
    co = callouts(svg);
    mo = motion(svg);
    if(ctl){
      var touched = false, t1 = 0, t2 = 0, t3 = 0;
      var follow = co ? link(svg, co) : null;
      ctl.set = function(on){
        if(follow) follow(on);
        fig.classList.toggle("boom", on); clearTimeout(t3);
        ctl.btn.setAttribute("aria-pressed", on ? "true" : "false"); ctl.btn.querySelector("span").textContent = on ? "元に戻す" : "分解して見る";
      };
      ctl.btn.addEventListener("click", function(){ touched = true; clearTimeout(t1); clearTimeout(t2); ctl.set(!fig.classList.contains("boom")); });
      ctl.auto = function(){
        if(RM) return;
        t1 = setTimeout(function(){ if(!touched) ctl.set(true); }, (mo || co) ? 1500 : 450);
        t2 = setTimeout(function(){ if(!touched) ctl.set(false); }, (mo || co) ? 4300 : 3300);
      };
    }
    if(RM){ svg.classList.add("play"); if(co) co.show(); }
  }, function(){
    if(RM) return;
    svg.classList.add("play");
    if(co) co.show();
    if(ctl) ctl.auto();
  }, { threshold: td ? .55 : .35 });
});

/* ---- charts in the guides: lines draw in, areas and labels follow ---- */
d.querySelectorAll(".lab svg").forEach(function(svg){
  if(off(svg) || RM) return;
  var k = 0, lines = [];
  [].forEach.call(svg.querySelectorAll("path, polyline, line"), function(el){
    var cs = getComputedStyle(el);
    if(el.closest("defs") || /\bgrid\b/.test(cls(el)) || cs.stroke === "none" || dashed(el)) return;
    if(el.tagName !== "line" && cs.fill !== "none") return;
    var L = len(el); if(L < 40) return;
    el.style.setProperty("--len", L); el.style.setProperty("--n", k++); lines.push(el);
  });
  if(!lines.length) return;
  svg.classList.add("dr");
  watch(svg, function(){}, function(){
    svg.classList.add("play");
    setTimeout(function(){ svg.classList.add("done"); lines.forEach(function(el){ el.style.removeProperty("--len"); }); }, 1800 + k * 160);
  }, { threshold: .4 });
});

/* ---- process rail: a line runs down the operations and the one you are reading lights up ---- */
d.querySelectorAll(".oplist").forEach(function(ol){
  if(off(ol)) return;
  var ops = ol.querySelectorAll(".opx"); if(ops.length < 3) return;
  var rail = d.createElement("i"); rail.className = "oprail"; rail.setAttribute("aria-hidden", "true"); rail.innerHTML = "<b></b><s></s>"; ol.appendChild(rail); ol.classList.add("railed");
  var fill = rail.firstChild, dot = rail.lastChild, tick = false, curI = -1;
  function upd(){
    tick = false;
    var r = ol.getBoundingClientRect(), line = window.innerHeight * .45;
    var p = Math.max(0, Math.min(1, (line - r.top) / r.height));
    fill.style.transform = "scaleY(" + p + ")"; dot.style.transform = "translateY(" + (p * r.height) + "px)"; dot.style.opacity = p > 0 && p < 1 ? 1 : 0;
    var now = -1;
    for(var i = 0; i < ops.length; i++){ if(ops[i].getBoundingClientRect().top < line) now = i; }
    if(r.bottom < line) now = -1;
    if(now !== curI){
      if(curI >= 0) ops[curI].classList.remove("now");
      if(now >= 0) ops[now].classList.add("now");
      for(i = 0; i < ops.length; i++) ops[i].classList.toggle("past", i < now);
      curI = now;
    }
  }
  window.addEventListener("scroll", function(){ if(!tick){ tick = true; requestAnimationFrame(upd); } }, { passive: true });
  window.addEventListener("resize", upd); upd();
});

/* ---- quiet reveals for the inner pages (the home page has its own) ---- */
if(!RM && HAS_IO && !d.querySelector(".home")){
  var vh = window.innerHeight, rio = new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add("in"); rio.unobserve(e.target); } }); }, { rootMargin: "0px 0px -6% 0px", threshold: .05 });
  d.querySelectorAll("main .sec .hd, .opx, .notes li, .pblk, .legend li, .refs li, .grid-cards > *, .specs > div, .stats > div, details.qa").forEach(function(el){
    if(el.closest("[data-r], [data-motion=off]") || el.getBoundingClientRect().top < vh * .92) return;
    var sib = el.parentNode ? [].indexOf.call(el.parentNode.children, el) : 0;
    el.style.setProperty("--k", sib % 6); el.classList.add("rv"); rio.observe(el);
  });
}

/* ---- figures in the specs count up when they come into view ---- */
d.querySelectorAll(".specs > div > b, .stats > div > b").forEach(function(b){
  var t = b.textContent.trim(); if(!/^\d{1,3}(,\d{3})*$/.test(t) || RM) return;
  var to = +t.replace(/,/g, ""); if(to < 3) return;
  b.style.minWidth = b.offsetWidth + "px"; b.style.display = "inline-block";
  watch(b, function(){}, function(){
    var t0 = null;
    (function step(ts){ if(t0 === null) t0 = ts; var k = Math.min(1, (ts - t0) / 1300), e = 1 - Math.pow(1 - k, 4); b.textContent = Math.round(to * e).toLocaleString("ja-JP"); if(k < 1) requestAnimationFrame(step); })(performance.now());
  }, { threshold: .6 });
});
})();

/* ---------- 3D views: figure.m3d[data-3d] loads the viewer module only when it comes near ---------- */
(function(){
"use strict";
var d = document, src = d.documentElement.getAttribute("data-m3d"), figs = d.querySelectorAll("figure.m3d[data-3d]");
if(!figs.length) return;
function drop(f){ var s = f.closest(".m3dsec, .m3dinline") || f; s.hidden = true; }
var gl = false;
try { var c = d.createElement("canvas"); gl = !!(window.WebGLRenderingContext && (c.getContext("webgl2") || c.getContext("webgl"))); } catch(e){}
if(!src || !gl || !("IntersectionObserver" in window)){ figs.forEach(drop); return; }
var mod = null;
function load(){ return mod || (mod = import(src)); }
var io = new IntersectionObserver(function(es){
  es.forEach(function(e){
    if(!e.isIntersecting) return;
    io.unobserve(e.target);
    load().then(function(m){ if(!m.mount(e.target)) drop(e.target); }, function(){ drop(e.target); });
  });
}, { rootMargin: "600px 0px" });
figs.forEach(function(f){ io.observe(f); });
})();

/* ---------- calculators: <div class="lab calc" data-calc="<name>"></div> builds itself from CALC below ---------- */
(function(){
"use strict";
var d = document, boxes = d.querySelectorAll(".calc[data-calc]"); if(!boxes.length) return;
var PI = Math.PI;
function dms(a){ var dg = Math.floor(a), m = (a - dg) * 60, mi = Math.floor(m), sc = Math.round((m - mi) * 60); if(sc === 60){ mi++; sc = 0; } if(mi === 60){ dg++; mi = 0; } return dg + "°" + String(mi).padStart(2, "0") + "′" + String(sc).padStart(2, "0") + "″"; }
function f(x, n){ if(!isFinite(x)) return "—"; return x.toLocaleString("ja-JP", { minimumFractionDigits: n < 0 ? 0 : n, maximumFractionDigits: Math.abs(n) }); }
/* inputs: [key, label, unit, default, step, (choices)]; outputs: [key, label, unit, digits (negative: up to that many, only when needed)] */
var CALC = {
  turning: {
    inputs: [["D", "工作物の直径 D", "mm", 60, 1], ["vc", "切削速度 Vc", "m/min", 200, 5], ["f", "送り f", "mm/rev", 0.2, 0.01], ["ap", "切込み ap", "mm", 2, 0.1], ["re", "ノーズR rε", "mm", 0.8, 0.1], ["L", "削る長さ L", "mm", 100, 1], ["kc", "比切削抵抗 kc", "N/mm²", 2000, 50]],
    out: [["n", "回転数 n", "min⁻¹", 0], ["vf", "送り速度 Vf", "mm/min", 0], ["q", "除去量 Q", "cm³/min", 1], ["pc", "切削動力 Pc", "kW", 2], ["t", "加工時間", "秒", 1], ["rz", "理論粗さ Rz", "μm", 2]],
    calc: function(v){ var n = 1000 * v.vc / (PI * v.D), vf = v.f * n;
      return { n: n, vf: vf, q: v.vc * v.ap * v.f, pc: v.vc * v.ap * v.f * v.kc / 60000, t: v.L / vf * 60, rz: v.f * v.f / (8 * v.re) * 1000,
        msg: "Raの目安は Rz の約1/4（" + f(v.f * v.f / (8 * v.re) * 250, 2) + " μm）。主軸の出力は、Pc を機械効率（0.8前後）で割った値に余裕を見て比べる。" }; }
  },
  milling: {
    inputs: [["D", "工具径 D", "mm", 10, 1], ["z", "刃数 z", "枚", 4, 1], ["vc", "切削速度 Vc", "m/min", 120, 5], ["fz", "1刃送り fz", "mm/t", 0.05, 0.005], ["ap", "軸方向の切込み ap", "mm", 10, 0.5], ["ae", "径方向の切込み ae", "mm", 1, 0.1], ["kc", "比切削抵抗 kc", "N/mm²", 2000, 50]],
    out: [["n", "回転数 n", "min⁻¹", 0], ["vf", "送り速度 Vf", "mm/min", 0], ["q", "除去量 Q", "cm³/min", 1], ["pc", "切削動力 Pc（目安）", "kW", 2], ["k", "チップシニングの補正倍率", "倍", 2], ["fz2", "補正後の1刃送り", "mm/t", 3]],
    calc: function(v){ var n = 1000 * v.vc / (PI * v.D), vf = v.fz * v.z * n, r = Math.min(1, v.ae / v.D);
      var k = r < 0.5 ? 1 / Math.sqrt(1 - Math.pow(1 - 2 * r, 2)) : 1, q = v.ap * v.ae * vf / 1000;
      return { n: n, vf: vf, q: q, pc: q * v.kc / 60000 * 1000 / 1000, k: k, fz2: v.fz * k,
        msg: r < 0.5 ? "径方向の切込みが直径の半分より小さいので、切りくずは1刃送りより薄くなる。刃がこすらないよう、送りを補正倍率まで上げられるか検討する（工具メーカーの推奨値の範囲で）。" : "径方向の切込みが直径の半分以上なので、チップシニングの補正は要らない。" }; }
  },
  drilling: {
    inputs: [["D", "ドリル径 D", "mm", 10, 0.5], ["vc", "切削速度 Vc", "m/min", 80, 5], ["f", "送り f", "mm/rev", 0.2, 0.01], ["L", "穴の深さ L", "mm", 30, 1], ["M", "タップの呼び径 d", "mm", 10, 1], ["P", "ねじのピッチ P", "mm", 1.5, 0.05]],
    out: [["n", "回転数 n", "min⁻¹", 0], ["vf", "送り速度 Vf", "mm/min", 0], ["t", "1穴の加工時間", "秒", 1], ["cut", "切削タップの下穴", "mm", 2], ["roll", "転造タップの下穴（目安）", "mm", 2], ["tf", "タップの送り（同期）", "mm/min", 0]],
    calc: function(v){ var n = 1000 * v.vc / (PI * v.D), vf = v.f * n;
      return { n: n, vf: vf, t: v.L / vf * 60, cut: v.M - v.P, roll: v.M - 0.45 * v.P, tf: v.P * n,
        msg: "深さが直径の3倍を超えたらステップ送り（G83）や内部給油のドリルを考える。タップの送りはピッチ×回転数（上の回転数でタップした場合）。" }; }
  },
  taylor: {
    inputs: [["v1", "いまの切削速度 V₁", "m/min", 200, 5], ["t1", "いまの工具寿命 T₁", "分", 30, 1], ["nn", "寿命指数 n（超硬 0.2〜0.3）", "", 0.25, 0.01], ["v2", "変えたい切削速度 V₂", "m/min", 240, 5]],
    out: [["t2", "変えた後の寿命 T₂", "分", 1], ["r", "寿命の比", "倍", 2], ["c", "定数 C", "", 0]],
    calc: function(v){ var t2 = v.t1 * Math.pow(v.v1 / v.v2, 1 / v.nn);
      return { t2: t2, r: t2 / v.t1, c: v.v1 * Math.pow(v.t1, v.nn), msg: "V×Tⁿ＝C から。速度を上げると加工時間は縮むが、工具交換の回数と費用が増える。量産では、寿命を交換しやすい時間にそろえる速度を選ぶ。" }; }
  },
  chatter: {
    inputs: [["n", "回転数 n", "min⁻¹", 8000, 100], ["z", "刃数 z", "枚", 3, 1], ["fn", "工具・主軸系の固有振動数 fn", "Hz", 1200, 10]],
    out: [["ft", "刃の通過周波数", "Hz", 0], ["l0", "安定ポケット k=0", "min⁻¹", 0], ["l1", "k=1", "min⁻¹", 0], ["l2", "k=2", "min⁻¹", 0], ["l3", "k=3", "min⁻¹", 0]],
    calc: function(v){ var lob = function(k){ return 60 * v.fn / (v.z * (k + 1)); };
      return { ft: v.n * v.z / 60, l0: lob(0), l1: lob(1), l2: lob(2), l3: lob(3),
        msg: "刃の通過周波数が固有振動数の整数分の1に近い回転数（安定ポケット）では、びびりが出にくく、深く切り込める。固有振動数はハンマリング試験で測る。ポケットは減衰で少し右にずれるので、表の値の少し上から試す。" }; }
  },
  thermal: {
    inputs: [["L", "長さ L", "mm", 500, 10], ["dt", "温度の変化 ΔT", "℃", 3, 0.5], ["a", "線膨張係数 α", "×10⁻⁶/℃", 11.5, 0.1]],
    out: [["dl", "伸び ΔL", "μm", 1], ["per", "1℃あたり", "μm/℃", 2]],
    calc: function(v){ var dl = v.a * 1e-6 * v.L * v.dt * 1000;
      return { dl: dl, per: v.a * 1e-6 * v.L * 1000, msg: "目安の線膨張係数：鋼 11.5、鋳鉄 10前後、アルミ 23、ステンレス(SUS304) 17、インバー 1前後（×10⁻⁶/℃）。部品と測定器の温度がそろっていないと、この量がそのまま測定誤差になる。" }; }
  },
  grinding: {
    inputs: [["vs", "砥石の周速 vs", "m/s", 45, 1], ["vw", "工作物の周速 vw", "m/min", 25, 1], ["ae", "1回転あたりの切込み ae", "μm", 5, 0.5], ["b", "研削幅 b", "mm", 20, 1]],
    out: [["q", "速度比 q＝vs/vw", "", 0], ["qp", "比研削量 Q'", "mm³/mm·s", 2], ["heq", "等価研削厚さ heq", "μm", 4], ["qt", "除去量 Q", "mm³/s", 1]],
    calc: function(v){ var vw = v.vw / 60, qp = v.ae * 1e-3 * vw * 1000, heq = qp / (v.vs * 1000) * 1000;
      return { q: v.vs / vw, qp: qp, heq: heq, qt: qp * v.b,
        msg: "目安：円筒プランジの速度比 60〜150、比研削量は一般砥石の粗研削で1〜5、CBNで5〜30、仕上げで0.1〜1 mm³/mm·s。速度比が整数に近いと、同じ位置に同じ傷が重なってうねりが出やすい。" }; }
  },
  takt: {
    inputs: [["year", "年間の必要数", "個", 240000, 1000], ["days", "年間の稼働日", "日", 240, 1], ["shift", "直数", "直", 2, 1], ["hours", "1直の実働時間", "時間", 7.5, 0.5], ["avail", "可動率", "%", 88, 1], ["yield", "良品率", "%", 98, 0.5], ["ct", "設備1台のサイクルタイム", "秒", 95, 1]],
    out: [["takt", "タクトタイム", "秒", 1], ["need", "必要台数（計算値）", "台", 2], ["mach", "必要台数（切り上げ）", "台", 0], ["load", "1台あたりの負荷率", "%", 0]],
    calc: function(v){ var sec = v.days * v.shift * v.hours * 3600, takt = sec / v.year;
      var need = v.year * v.ct / (sec * v.avail / 100 * v.yield / 100), m = Math.ceil(need - 1e-9);
      return { takt: takt, need: need, mach: m, load: need / m * 100,
        msg: (need / m > 0.9 ? "負荷率が90%を超えている。故障や段取り替えで遅れを取り戻せないので、台数を1台増やすか、サイクルタイムを縮める案を持っておく。" : "負荷率に余裕がある。将来の増産、段取り替え、品種追加をどこまで吸収できるかも合わせて見る。") }; }
  },
  oee: {
    inputs: [["plan", "計画稼働時間", "分", 900, 10], ["down", "停止時間（故障・段取り・調整）", "分", 90, 5], ["ct", "基準サイクルタイム", "秒", 60, 1], ["made", "加工した数", "個", 700, 1], ["good", "良品数", "個", 686, 1]],
    out: [["a", "時間稼働率", "%", 1], ["p", "性能稼働率", "%", 1], ["q", "良品率", "%", 1], ["oee", "設備総合効率 OEE", "%", 1]],
    calc: function(v){ var run = v.plan - v.down, a = run / v.plan, p = v.made * v.ct / 60 / run, q = v.good / v.made;
      return { a: a * 100, p: p * 100, q: q * 100, oee: a * p * q * 100,
        msg: "いちばん低い率が、まず手を付けるロス。性能稼働率が100%を超える場合は、基準サイクルタイムの設定が実力より長い。" }; }
  },
  payback: {
    inputs: [["inv", "投資額（本体＋付帯費）", "万円", 6000, 100], ["life", "償却年数", "年", 8, 1], ["maint", "保全費", "万円/年", 120, 10], ["kw", "平均の消費電力", "kW", 12, 1], ["yen", "電力単価", "円/kWh", 25, 1], ["hours", "年間の稼働時間", "時間", 4000, 100], ["labor", "人件費（この設備の分）", "万円/年", 300, 10], ["parts", "年間の良品数", "個", 120000, 1000], ["save", "1個あたりの削減額（いまと比べて）", "円", 150, 5]],
    out: [["dep", "減価償却費", "万円/年", 0], ["pw", "電力費", "万円/年", 0], ["cpp", "1個あたりの設備費", "円", 1], ["sv", "年間の削減額", "万円/年", 0], ["pb", "単純回収年数", "年", 1]],
    calc: function(v){ var dep = v.inv / v.life, pw = v.kw * v.yen * v.hours / 10000, tot = dep + v.maint + pw + v.labor;
      var sv = v.save * v.parts / 10000;
      return { dep: dep, pw: pw, cpp: tot * 10000 / v.parts, sv: sv, pb: v.inv / sv,
        msg: "単純回収年数＝投資額÷年間の削減額。付帯費（治具、初期の工具一式、ローダ、基礎・電源工事、教育）を本体と別の行で見積もると、相見積の比較がしやすい。" }; }
  },
  swing: {
    inputs: [["C", "カバー内径（振り）", "mm", 360, 10], ["J", "爪がワーク外径より外に出る量（片側）", "mm", 18, 1], ["G", "爪とカバーのすき間（片側）", "mm", 12, 1], ["W", "加工したいワークの外径", "mm", 325, 1]],
    out: [["max", "このカバーで取り付けられる最大外径", "mm", 0], ["need", "そのワークに要るカバー内径", "mm", 0], ["rest", "余裕（＋）／不足（−）", "mm", 0]],
    calc: function(v){ var m = v.C - 2 * (v.J + v.G), need = v.W + 2 * (v.J + v.G);
      return { max: m, need: need, rest: m - v.W, msg: (m >= v.W ? "取り付けられる寸法。ただし工作物の質量・慣性、主軸の回転数、カバーの扉の開き、旋回したときの干渉は別に確かめる。" : "このカバーには入らない。カバーを大きくするか、爪の出ない取り付け方（端面クランプ・治具）を考える。カバーを大きくすると、主軸台の旋回や小物の作業性に影響することがある。") }; }
  },
  taper: {
    inputs: [["D", "大端の径 D", "mm", 30, 0.1], ["d", "小端の径 d", "mm", 25, 0.1], ["L", "テーパの長さ L", "mm", 100, 1]],
    out: [["x", "テーパ比 1：x の x", "", 2], ["inc", "テーパ角（全角）", "°", 4], ["half", "旋回角（半角）", "°", 4], ["mpm", "直径の変化（1mあたり）", "mm", 2]],
    calc: function(v){ var c = (v.D - v.d) / v.L, h = Math.atan(c / 2) * 180 / Math.PI;
      return { x: 1 / c, inc: 2 * h, half: h, mpm: c * 1000, msg: "旋回角（半角）は " + dms(h) + "、全角は " + dms(2 * h) + "。テーブル・主軸台・砥石台を振るのは半角の分。" }; }
  },
  taperset: {
    inputs: [["x", "テーパ比 1：x の x", "", 20, 1], ["La", "ダイヤルゲージを当てて動かす長さ", "mm", 100, 10]],
    out: [["half", "旋回角（半角）", "°", 4], ["inc", "テーパ角（全角）", "°", 4], ["dr", "その長さでの半径の変化（ダイヤルの読み）", "mm", 3], ["dd", "その長さでの直径の差", "mm", 3]],
    calc: function(v){ var c = 1 / v.x, h = Math.atan(c / 2) * 180 / Math.PI;
      return { half: h, inc: 2 * h, dr: v.La * c / 2, dd: v.La * c, msg: "1：" + v.x + " は「長さ " + v.x + " で直径が 1 変わる」。旋回角は " + dms(h) + "（全角 " + dms(2 * h) + "）。" }; }
  },
  taperdeg: {
    inputs: [["A", "図面のテーパ角", "°", 5, 0.5], ["full", "その角度は全角か（全角＝1、半角＝0）", "", 1, 1], ["La", "確かめる長さ", "mm", 100, 10]],
    out: [["half", "旋回角（半角）", "°", 4], ["x", "テーパ比 1：x の x", "", 3], ["dd", "その長さでの直径の差", "mm", 3]],
    calc: function(v){ var h = v.full >= 0.5 ? v.A / 2 : v.A, c = 2 * Math.tan(h * Math.PI / 180);
      return { half: h, x: 1 / c, dd: v.La * c, msg: (v.full >= 0.5 ? "全角 " + v.A + "° なら、振るのは半分の " + dms(h) + "。" : "半角（片側）" + v.A + "° なら、振るのはそのまま " + dms(h) + "。") + "図面の角度が全角か半角かは、角度の寸法線が両側の母線の間か、中心線と母線の間かで見分ける。" }; }
  },
  shrinkfit: {
    inputs: [["D", "穴の径 D", "mm", 20, 1], ["fit", "締め代（直径）", "mm", 0.04, 0.005], ["gap", "差し込むためのすき間（直径）", "mm", 0.02, 0.005], ["a", "ホルダの線膨張係数", "×10⁻⁶/℃", 12, 0.5], ["room", "室温", "℃", 20, 1]],
    out: [["dt", "必要な温度上昇", "℃", 0], ["temp", "加熱温度の目安", "℃", 0], ["grow", "その温度での穴の広がり", "μm", 1]],
    calc: function(v){ var need = v.fit + v.gap, dt = need / (v.a * 1e-6 * v.D), t = v.room + dt;
      return { dt: dt, temp: t, grow: need * 1000, msg: t > 400 ? "400℃を超える。ホルダの焼戻しや酸化（青〜紫の色）の恐れがあり、締め代か工具径を見直す。" : "ΔD＝α×D×ΔT から。実際の装置は数秒〜十数秒で穴の周りだけを温める。加熱しすぎは把持力の低下につながる。" }; }
  },
  deflection: {
    inputs: [["F", "工具にかかる力 F", "N", 300, 10], ["L", "突出し L", "mm", 40, 1], ["d", "工具（シャンク）の径 d", "mm", 10, 0.5], ["E", "縦弾性係数 E（超硬 600、鋼 210）", "GPa", 600, 10]],
    out: [["delta", "先端のたわみ", "μm", 1], ["ld", "突出しの比 L/D", "倍", 1], ["k", "先端の剛性", "N/μm", 2]],
    calc: function(v){ var I = Math.PI * Math.pow(v.d, 4) / 64, dl = v.F * Math.pow(v.L, 3) / (3 * v.E * 1000 * I);
      return { delta: dl * 1000, ld: v.L / v.d, k: v.F / (dl * 1000), msg: "δ＝F×L³÷(3×E×I)、I＝π×d⁴÷64（中実の丸棒として計算。刃の溝で実際はもっと柔らかい）。突出しを半分にすると、たわみは1/8になる。" }; }
  },
  balance: {
    inputs: [["G", "バランス等級 G", "mm/s", 2.5, 0.5], ["m", "ホルダ＋工具の質量 m", "kg", 1.0, 0.1], ["n", "回転数 n", "min⁻¹", 20000, 500]],
    out: [["U", "許容残留アンバランス U", "g·mm", 2], ["e", "重心の偏心", "μm", 2], ["F", "そのときの遠心力", "N", 1]],
    calc: function(v){ var U = 9549 * v.G * v.m / v.n, w = 2 * Math.PI * v.n / 60;
      return { U: U, e: U / v.m, F: U * 1e-6 * w * w, msg: "U＝9549×G×m÷n。等級だけでなく、U（g·mm）と回転数の組で指定する。主軸への付け外しのたびに数μmずれるので、それより小さいUを求めても意味が薄い。" }; }
  },
  cusp: {
    inputs: [["R", "ボールの半径 R", "mm", 3, 0.5], ["ae", "経路の間隔（ピックフィード）ae", "mm", 0.3, 0.05], ["h", "目標のカスプ高さ", "μm", 2, 0.5]],
    out: [["cusp", "カスプ高さ", "μm", 2], ["ae2", "目標の高さにする間隔", "mm", 3]],
    calc: function(v){ var h = (v.R - Math.sqrt(Math.max(0, v.R * v.R - v.ae * v.ae / 4))) * 1000, ae2 = 2 * Math.sqrt(Math.max(0, v.R * v.R - Math.pow(v.R - v.h / 1000, 2)));
      return { cusp: h, ae2: ae2, msg: "平らな面をボールで削った場合（傾いた面では変わる）。近似式は h≒ae²÷(8R)。間隔を半分にすると、高さはおよそ1/4、加工時間は2倍になる。" }; }
  },
  tur: {
    inputs: [["lo", "公差の下限", "mm", -0.1, 0.01], ["hi", "公差の上限", "mm", 0.1, 0.01], ["U", "拡張不確かさ U（k=2）", "mm", 0.025, 0.005], ["x", "測った値（基準からのずれ）", "mm", 0.08, 0.005]],
    out: [["ratio", "公差÷不確かさの比", "：1", 1], ["glo", "合格と言える範囲（下）", "mm", 3], ["ghi", "合格と言える範囲（上）", "mm", 3]],
    calc: function(v){ var tol = v.hi - v.lo, r = tol / (2 * v.U), glo = v.lo + v.U, ghi = v.hi - v.U, j;
      if(v.x >= glo && v.x <= ghi) j = "合格と言える"; else if(v.x < v.lo - v.U || v.x > v.hi + v.U) j = "不合格と言える"; else j = "判定できない（不確かさの帯の中）";
      return { ratio: r, glo: glo, ghi: ghi, msg: "判定：" + j + "。ISO 14253-1 の考え方では、合格を言うには公差の両端から不確かさの分だけ内側に入っている必要がある。比は4：1以上、できれば10：1が目安。" }; }
  },
  blanking: {
    inputs: [["L", "切り口の長さ（外周＋穴の周）", "mm", 200, 1], ["t", "板厚", "mm", 2, 0.1], ["sb", "引張強さ σB", "N/mm²", 400, 10], ["k", "せん断抵抗÷引張強さ", "", 0.8, 0.05]],
    out: [["kN", "抜き力", "kN", 1], ["tf", "抜き力", "tf", 1], ["need", "プレス能力の目安（3割の余裕）", "kN", 0]],
    calc: function(v){ var P = v.L * v.t * v.sb * v.k / 1000; return { kN: P, tf: P / 9.807, need: P * 1.3, msg: "抜き力 P＝L×t×τ（τ≒0.8σB）。ストリッパ力（抜き力の数%〜10%前後）と刃先の摩耗も見込む。シャー角を付けるとピークを下げられる。目安であり、型・プレスメーカーの値と試し抜きで確かめる。" }; }
  },
  bending: {
    inputs: [["t", "板厚", "mm", 2, 0.1], ["b", "曲げ長さ", "mm", 1000, 10], ["V", "V 幅（ダイの溝の幅）", "mm", 16, 1], ["sb", "引張強さ σB", "N/mm²", 400, 10]],
    out: [["kN", "曲げ力", "kN", 0], ["tpm", "1mあたり", "tf/m", 1], ["ri", "内側の曲げ半径（目安）", "mm", 1], ["fmin", "最小フランジ長さ（目安）", "mm", 1]],
    calc: function(v){ var P = 1.33 * v.b * v.t * v.t * v.sb / v.V / 1000, r = v.V / v.t;
      return { kN: P, tpm: P / 9.807 / (v.b / 1000), ri: v.V / 6, fmin: v.V * 0.7, msg: "エアベンド（V曲げ）の目安。V 幅÷板厚＝" + r.toFixed(1) + (r < 6 ? "（小さい：力が大きく、型と板に跡が付きやすい）" : r > 12 ? "（大きい：内R が大きく、角度がばらつきやすい）" : "（6〜12 の範囲。8 前後が標準）") + "。プレスブレーキのメーカーの曲げ力表がある場合はそちらを優先する。" }; }
  },
  drawing: {
    inputs: [["d", "容器の内径（パンチ径）", "mm", 50, 1], ["h", "容器の深さ", "mm", 40, 1], ["t", "板厚", "mm", 1, 0.1], ["sb", "引張強さ σB", "N/mm²", 350, 10], ["lim", "1回目の限界絞り比（軟鋼は1.8〜2.0）", "", 1.9, 0.05]],
    out: [["D", "ブランク径", "mm", 1], ["beta", "絞り比 D÷d", "", 2], ["n", "絞りの回数（目安）", "回", 0], ["kN", "1回目の絞り力（k＝0.8）", "kN", 0]],
    calc: function(v){ var D = Math.sqrt(v.d * v.d + 4 * v.d * v.h), b = D / v.d, n = 1, dd = D / v.lim;
      while (dd > v.d && n < 12) { dd = dd / 1.25; n++; }
      var d1 = Math.max(v.d, D / v.lim), P = Math.PI * d1 * v.t * v.sb * 0.8 / 1000;
      return { D: D, beta: b, n: n, kN: P, msg: (b <= v.lim ? "1回で絞れる範囲（目安）。" : "1回目は直径 約" + (D / v.lim).toFixed(1) + "mm まで、その後は1回あたり絞り比1.25前後で再絞り（目安）。") + "ブランク径は平らな底・角の丸みなしの近似。実際は成形シミュレーションと試し打ちで決める。" }; }
  },
  multipart: {
    inputs: [["price", "1個の単価", "円", 480, 10], ["n", "1面に付ける数", "個", 6, 1], ["f", "面の数", "面", 3, 1], ["ct", "1パレット（全部の面）の加工時間", "分", 75, 5], ["night", "無人で回す時間", "時間", 6, 0.5], ["pal", "用意したパレットの数", "枚", 4, 1], ["rate", "機械の時間あたりの費用（償却・電力・保全）", "円/時", 2800, 100]],
    out: [["set", "1段取り（1パレット）の売上", "円", 0], ["run", "時間内に回せるパレット", "枚", 0], ["sales", "無人の時間の売上", "円", 0], ["ph", "機械1時間あたりの売上", "円/時", 0], ["gain", "機械の費用を引いた額", "円", 0]],
    calc: function(v){ var per = v.price * v.n * v.f, can = Math.floor(v.night * 60 / v.ct + 1e-9), run = Math.min(v.pal, can), sales = per * run;
      var m = v.pal < can ? "パレットが足りず、時間が " + Math.round(v.night * 60 - v.pal * v.ct) + " 分余る（あと " + (can - v.pal) + " 枚あれば埋まる）。" : (v.pal > can ? "時間内に全部は回らない（" + (v.pal - can) + " 枚残る）。" : "パレットの数と時間がちょうど合っている。");
      return { set: per, run: run, sales: sales, ph: per / (v.ct / 60), gain: sales - v.rate * run * v.ct / 60,
        msg: m + "工具費・素材費・検査の手間は別。工具の寿命が夜の数にもつか、1つの誤りが全数の不良にならないか（シミュレーション・初品の確認）を確かめる。" }; }
  },
  grip: {
    inputs: [["w", "素材の幅", "mm", 80, 1], ["d", "素材の奥行", "mm", 60, 1], ["g1", "いまのつかみ代", "mm", 12, 0.5], ["g2", "変えた後のつかみ代", "mm", 5, 0.5], ["q", "年間の数", "個", 1200, 10], ["rho", "比重（鋼7.85・SUS 7.9・チタン合金4.43・アルミ2.7）", "g/cm³", 7.93, 0.01], ["yen", "素材の単価（自社の購入単価）", "円/kg", 900, 50]],
    out: [["kg1", "1個のつかみ代の質量（いま）", "kg", 3], ["c1", "年間のつかみ代の素材費（いま）", "万円", 1], ["c2", "年間のつかみ代の素材費（変えた後）", "万円", 1], ["save", "年間の削減額", "万円", 1], ["pct", "削減率", "%", 0]],
    calc: function(v){ var k = v.w * v.d * v.rho / 1e6, kg1 = k * v.g1, kg2 = k * v.g2, c1 = kg1 * v.q * v.yen / 1e4, c2 = kg2 * v.q * v.yen / 1e4;
      return { kg1: kg1, c1: c1, c2: c2, save: c1 - c2, pct: (v.g1 - v.g2) / v.g1 * 100,
        msg: "つかみ代の部分だけの素材費（幅×奥行×つかみ代×比重×単価×数）。切断の取り代、つかみ代を減らすための前加工（歯形・アリ溝・ねじ穴）の時間と治具の費用は別に足して比べる。" }; }
  },
  coolconc: {
    inputs: [["brix", "屈折計の読み（Brix）", "%", 5.5, 0.1], ["k", "屈折計の係数（クーラントのメーカーの値）", "", 1.5, 0.1], ["target", "目標の濃度", "%", 7, 0.5], ["V", "タンクの中の液量", "L", 400, 10]],
    out: [["c", "いまの濃度", "%", 1], ["water", "目標まで下げるのに足す水", "L", 0], ["stock", "目標まで上げるのに足す原液", "L", 1]],
    calc: function(v){ var c = v.brix * v.k, w = c > v.target ? v.V * (c / v.target - 1) : 0, s = c < v.target ? v.V * (v.target - c) / (100 - v.target) : 0;
      var m = c > v.target * 1.2 ? "濃い：泡・漏れ・皮膚のかぶれ・原液のむだの原因。水を足す（タンクの空きが足りなければ、液を抜いてから）。" : (c < v.target * 0.8 ? "薄い：さび・腐敗・工具寿命の低下の原因。原液を足すか、濃いめの補給液を使う。" : "目標の近く。蒸発で減った分は水だけで補う。");
      return { c: c, water: w, stock: s, msg: m + "濃度＝屈折計の読み×係数。係数はクーラントごとに違うので、メーカーの資料で確かめる。" }; }
  },
  ram: {
    inputs: [["B", "サドルの案内の長さ", "mm", 900, 10], ["g", "案内の上端と下端のずれ（すき間・たわみ）", "μm", 10, 1], ["L", "ラムの突出し（サドル下面から工具の先）", "mm", 1000, 50], ["F", "横向きの切削力", "N", 2000, 100], ["a", "ラムの一辺", "mm", 350, 10], ["w", "ラムの肉厚", "mm", 45, 1]],
    out: [["tilt", "傾きによる先端のずれ", "μm", 1], ["bend", "ラムのたわみ", "μm", 1], ["sum", "合計", "μm", 1], ["half", "突出しを半分にしたとき", "μm", 1]],
    calc: function(v){ var I = (Math.pow(v.a, 4) - Math.pow(Math.max(0, v.a - 2 * v.w), 4)) / 12, fn = function(L){ return [v.g * L / v.B, v.F * Math.pow(L, 3) / (3 * 130000 * I) * 1000]; };
      var x = fn(v.L), y = fn(v.L / 2);
      return { tilt: x[0], bend: x[1], sum: x[0] + x[1], half: y[0] + y[1], msg: "傾きの分は突出しに比例し、たわみの分は突出しの3乗で増える。ラムは中空の角柱（鋳鉄 E＝130GPa）、サドルとクロスレールは動かないとした計算で、実際はこれより大きくなる。比べるための目安。" }; }
  },
  hobbing: {
    inputs: [["m", "モジュール（歯直角）", "mm", 3, 0.25], ["z", "歯数", "枚", 40, 1], ["b", "歯幅", "mm", 25, 1], ["D", "ホブの外径", "mm", 90, 5], ["s", "ホブの条数", "条", 2, 1], ["vc", "切削速度", "m/min", 100, 5], ["fa", "送り（工作物1回転あたり）", "mm/rev", 2, 0.1], ["n", "重ねて削る枚数", "枚", 1, 1]],
    out: [["rpm", "ホブの回転数", "min⁻¹", 0], ["tab", "工作物の回転数", "min⁻¹", 1], ["E", "食付きの長さ", "mm", 1], ["t", "1個の切削時間", "秒", 0]],
    calc: function(v){ var h = 2.25 * v.m, E = Math.sqrt(h * Math.max(0, v.D - h)), U = v.m, n = 1000 * v.vc / (PI * v.D), nt = n * v.s / v.z, len = E + v.b * v.n + U;
      return { rpm: n, tab: nt, E: E, t: len / (nt * v.fa) * 60 / v.n, msg: "平歯車を1回で切る場合の計算（抜けはモジュールと同じ長さとした）。食付きは送る長さの " + Math.round(E / len * 100) + "%。はすば歯車は食付きが長くなる。着脱・位置決め・面取りの時間は別。切削速度と送りは工具メーカーの推奨値を優先する。" }; }
  },
  span: {
    inputs: [["m", "モジュール（歯直角）", "mm", 3, 0.25], ["z", "歯数", "枚", 40, 1], ["al", "圧力角", "°", 20, 0.5], ["be", "ねじれ角", "°", 0, 1], ["x", "転位係数", "", 0, 0.05], ["W", "測ったまたぎ歯厚（0なら計算だけ）", "mm", 0, 0.01]],
    out: [["k", "またぐ枚数", "枚", 0], ["w", "またぎ歯厚 W（すき間なしの値）", "mm", 3], ["dw", "測定値との差", "mm", 3], ["da", "追加の切込み（径方向）", "mm", 3]],
    calc: function(v){ var r = PI / 180, a = v.al * r, b = v.be * r, at = Math.atan(Math.tan(a) / Math.cos(b)), inv = function(q){ return Math.tan(q) - q; };
      var zv = v.z * inv(at) / inv(a), k = Math.max(2, Math.round(zv * v.al / 180 + 0.5 + 2 * v.x / (PI * Math.tan(a)))), w = v.m * Math.cos(a) * ((k - 0.5) * PI + v.z * inv(at)) + 2 * v.x * v.m * Math.sin(a), dw = v.W > 0 ? v.W - w : "—";
      var bb = Math.asin(Math.sin(b) * Math.cos(a)), need = w * Math.sin(bb);
      return { k: k, w: w, dw: dw, da: v.W > 0 ? dw / (2 * Math.sin(a)) : "—", msg: (v.W > 0 ? (dw > 0 ? "まだ歯が厚い。上の切込みを足す（バックラッシのための薄め代は、図面の許容差で別に見る）。" : "計算値より薄い。図面の許容差の中かを確かめる。") : "図面の値は、この値からバックラッシのための薄め代を引いた範囲で決まる。") + (v.be > 0 ? "はすば歯車でまたぐには、歯幅がおよそ " + need.toFixed(1) + "mm より広く要る。狭ければオーバーピンで測る。" : "") }; }
  },
  overpin: {
    inputs: [["m", "モジュール（歯直角）", "mm", 3, 0.25], ["z", "歯数", "枚", 40, 1], ["al", "圧力角", "°", 20, 0.5], ["be", "ねじれ角", "°", 0, 1], ["x", "転位係数", "", 0, 0.05], ["dp", "ピン（玉）の径", "mm", 5.2, 0.1]],
    out: [["dm", "オーバーピン寸法 dM", "mm", 3], ["dr", "歯厚が0.01mm薄いときの変化", "mm", 3], ["best", "ピン径の目安（1.728×モジュール）", "mm", 2]],
    calc: function(v){ var r = PI / 180, a = v.al * r, b = v.be * r, at = Math.atan(Math.tan(a) / Math.cos(b)), inv = function(q){ return Math.tan(q) - q; };
      function dM(ds){ var i = inv(at) + v.dp / (v.z * v.m * Math.cos(a)) - PI / (2 * v.z) + 2 * v.x * Math.tan(a) / v.z + ds / (v.m * v.z), q = 0.5; if(!(i > 0)) return NaN;
        for(var j = 0; j < 80; j++){ q -= (inv(q) - i) / Math.pow(Math.tan(q), 2); if(q < 0.01) q = 0.01; if(q > 1.5) q = 1.5; }
        return v.m * v.z * Math.cos(at) / (Math.cos(b) * Math.cos(q)) * (v.z % 2 ? Math.cos(PI / (2 * v.z)) : 1) + v.dp; }
      var d0 = dM(0); return { dm: d0, dr: dM(-0.01) - d0, best: 1.728 * v.m, msg: "すき間なし（理論の歯厚）の値。図面の値は、バックラッシのための薄め代だけ小さくなる。はすば歯車はピンではなく玉で測る。ピン径が違うと寸法も変わるので、必ず組で書く。" }; }
  },
  fit: {
    inputs: [["D", "基準寸法（1〜500）", "mm", 25, 1],
      ["h", "穴の公差クラス", "", 1, 1, [[0, "H6"], [1, "H7"], [2, "H8"], [3, "H9"], [4, "G7"], [5, "F8"], [6, "JS7"]]],
      ["s", "軸の公差クラス", "", 3, 1, [[0, "d9"], [1, "e8"], [2, "f7"], [3, "g6"], [4, "h6"], [5, "h7"], [6, "h9"], [7, "js6"], [8, "k6"], [9, "m6"], [10, "n6"], [11, "p6"], [12, "r6"], [13, "s6"]]]],
    out: [["hu", "穴の上の許容差", "μm", -1], ["hl", "穴の下の許容差", "μm", -1], ["su", "軸の上の許容差", "μm", -1], ["sl", "軸の下の許容差", "μm", -1], ["cmax", "最大すきま（−はしめしろ）", "μm", -1], ["cmin", "最小すきま（−はしめしろ）", "μm", -1]],
    calc: function(v){
      /* ISO 286-1 / JIS B 0401: standard tolerance grades and fundamental deviations (μm), size steps up to 500 mm */
      var B = [3, 6, 10, 18, 30, 50, 80, 120, 180, 250, 315, 400, 500], i = B.findIndex(function(b){ return v.D <= b; });
      if(!(v.D > 0) || i < 0) return { hu: NaN, hl: NaN, su: NaN, sl: NaN, cmax: NaN, cmin: NaN };
      var IT = { 6: [6, 8, 9, 11, 13, 16, 19, 22, 25, 29, 32, 36, 40], 7: [10, 12, 15, 18, 21, 25, 30, 35, 40, 46, 52, 57, 63],
        8: [14, 18, 22, 27, 33, 39, 46, 54, 63, 72, 81, 89, 97], 9: [25, 30, 36, 43, 52, 62, 74, 87, 100, 115, 130, 140, 155] };
      var UP = { d: [-20, -30, -40, -50, -65, -80, -100, -120, -145, -170, -190, -210, -230], e: [-14, -20, -25, -32, -40, -50, -60, -72, -85, -100, -110, -125, -135],
        f: [-6, -10, -13, -16, -20, -25, -30, -36, -43, -50, -56, -62, -68], g: [-2, -4, -5, -6, -7, -9, -10, -12, -14, -15, -17, -18, -20] };
      var LO = { k: [0, 1, 1, 1, 2, 2, 2, 3, 3, 4, 4, 4, 5], m: [2, 4, 6, 7, 8, 9, 11, 13, 15, 17, 20, 21, 23],
        n: [4, 8, 10, 12, 15, 17, 20, 23, 27, 31, 34, 37, 40], p: [6, 12, 15, 18, 22, 26, 32, 37, 43, 50, 56, 62, 68] };
      var RS = { r: [[3, 10], [6, 15], [10, 19], [18, 23], [30, 28], [50, 34], [65, 41], [80, 43], [100, 51], [120, 54], [140, 63], [160, 65], [180, 68], [200, 77], [225, 80], [250, 84], [280, 94], [315, 98], [355, 108], [400, 114], [450, 126], [500, 132]],
        s: [[3, 14], [6, 19], [10, 23], [18, 28], [30, 35], [50, 43], [65, 53], [80, 59], [100, 71], [120, 79], [140, 92], [160, 100], [180, 108], [200, 122], [225, 130], [250, 140], [280, 158], [315, 170], [355, 190], [400, 208], [450, 232], [500, 252]] };
      function half(g){ var t = IT[g][i]; return g >= 7 && t % 2 ? (t - 1) / 2 : t / 2; }
      var H = [["H", 6], ["H", 7], ["H", 8], ["H", 9], ["G", 7], ["F", 8], ["JS", 7]][Math.round(v.h)] || ["H", 7];
      var S = [["d", 9], ["e", 8], ["f", 7], ["g", 6], ["h", 6], ["h", 7], ["h", 9], ["js", 6], ["k", 6], ["m", 6], ["n", 6], ["p", 6], ["r", 6], ["s", 6]][Math.round(v.s)] || ["g", 6];
      var hl, hu, sl, su, t = IT[H[1]][i];
      if(H[0] === "JS"){ hu = half(H[1]); hl = -hu; } else { hl = H[0] === "H" ? 0 : -UP[H[0].toLowerCase()][i]; hu = hl + t; }
      var ts = IT[S[1]][i], L = S[0];
      if(L === "js"){ su = half(S[1]); sl = -su; }
      else if(UP[L]){ su = UP[L][i]; sl = su - ts; }
      else if(L === "h"){ su = 0; sl = -ts; }
      else { sl = LO[L] ? LO[L][i] : RS[L].find(function(r){ return v.D <= r[0]; })[1]; su = sl + ts; }
      var cmax = hu - sl, cmin = hl - su, name = H[0] + H[1] + "/" + S[0] + S[1], kind,
        mm = function(x){ return (v.D + x / 1000).toFixed(3); };
      if(cmin >= 0) kind = "すきまばめ（いつもすきまがある）";
      else if(cmax <= 0) kind = "しまりばめ（いつもしめしろがある。圧入・焼ばめ）";
      else kind = "中間ばめ（組み合わせによって、すきまにも、しめしろにもなる）";
      return { hu: hu, hl: hl, su: su, sl: sl, cmax: cmax, cmin: cmin,
        msg: name + " は " + kind + "。穴 " + mm(hl) + "〜" + mm(hu) + " mm、軸 " + mm(sl) + "〜" + mm(su) + " mm。JIS B 0401（ISO 286）の表による。実際の部品は規格の本文と図面の指示で確かめる。" };
    }
  },
  tapdrill: {
    inputs: [["D", "ねじの呼び径 D", "mm", 10, 1], ["P", "ピッチ P", "mm", 1.5, 0.25], ["rate", "ねらうひっかかり率", "%", 85, 5], ["L", "必要なねじの長さ", "mm", 15, 1]],
    out: [["cut", "切削タップの下穴径", "mm", 2], ["dp", "よく使う下穴径 D−P", "mm", 2], ["roll", "盛上げタップの下穴径（目安）", "mm", 2], ["d1", "めねじの谷の径 D1（基準）", "mm", 3], ["depth", "止まり穴の下穴の深さ（目安）", "mm", 1]],
    calc: function(v){
      var H1 = 0.54127 * v.P, cut = v.D - 2 * H1 * v.rate / 100, dp = v.D - v.P;
      return { cut: cut, dp: dp, roll: v.D - 0.5 * v.P, d1: v.D - 2 * H1, depth: v.L + 3 * v.P,
        msg: "メートルねじのひっかかりの高さ H1＝0.541×P。D−P の下穴は、ひっかかり率およそ92%にあたる。ひっかかり率を75〜85%に下げてもねじの強さはほとんど変わらず、タップの負担は大きく減る。盛上げタップは削らずに材料を押し上げるので、下穴はD−0.5P前後と大きくなる（タップメーカーの表を優先）。止まり穴は食付き部の山の分（3P前後）とドリルの先端（約0.3×下穴径）を足した深さにする。" };
    }
  },
  clamp: {
    inputs: [["Fc", "切削力（工作物を動かす向き）", "N", 1500, 50], ["sf", "安全率", "", 2.5, 0.5], ["mu", "摩擦係数", "", 0.15, 0.01], ["nc", "クランプの数", "個", 2, 1]],
    out: [["Ft", "必要なクランプ力（合計）", "N", 0], ["Fe", "クランプ1個あたり", "N", 0], ["kN", "1個あたり", "kN", 2]],
    calc: function(v){ var F = v.Fc * v.sf / v.mu; return { Ft: F, Fe: F / v.nc, kN: F / v.nc / 1000, msg: "摩擦だけで保持する場合の見積り。上下2面で挟むなら摩擦は2面に働く。切削力はストッパや位置決めの面で受ける向きにすると、必要な力は大きく下がる。" }; }
  }
};
function shake(el){ if(!el || !el.animate || matchMedia("(prefers-reduced-motion: reduce)").matches) return; el.animate({ transform: ["translateX(0)", "translateX(-6px)", "translateX(5px)", "translateX(-3px)", "translateX(2px)", "translateX(0)"] }, { duration: 360, easing: "ease-out" }); }
boxes.forEach(function(box){
  var def = CALC[box.getAttribute("data-calc")]; if(!def) return;
  var form = d.createElement("form"), read = d.createElement("div"), msg = d.createElement("p"), ins = {}, outs = {};
  form.setAttribute("onsubmit", "return false"); read.className = "read"; msg.className = "msg"; read.setAttribute("aria-live", "polite");
  def.inputs.forEach(function(i){
    /* i[5] (optional): a list of [value, label] turns the field into a choice */
    var lb = d.createElement("label"), sp = d.createElement("span"), inp = d.createElement(i[5] ? "select" : "input");
    sp.textContent = i[1] + (i[2] ? "（" + i[2] + "）" : "");
    if(i[5]) i[5].forEach(function(o){ var op = d.createElement("option"); op.value = o[0]; op.textContent = o[1]; inp.appendChild(op); });
    else { inp.type = "number"; inp.inputMode = "decimal"; inp.step = i[4]; }
    inp.value = box.getAttribute("data-" + i[0].toLowerCase()) || i[3];
    lb.appendChild(sp); lb.appendChild(inp); form.appendChild(lb); ins[i[0]] = inp;
    inp.addEventListener(i[5] ? "change" : "input", run);
  });
  def.out.forEach(function(o){
    var dv = d.createElement("div"), b = d.createElement("b"), s = d.createElement("span");
    s.textContent = o[1] + (o[2] ? "（" + o[2] + "）" : ""); dv.appendChild(b); dv.appendChild(s); read.appendChild(dv); outs[o[0]] = [b, o[3]];
  });
  box.appendChild(form); box.appendChild(read); box.appendChild(msg);
  box.setAttribute("role", "group");
  function run(){
    var v = {}, ok = true;
    Object.keys(ins).forEach(function(k){ v[k] = parseFloat(ins[k].value); var bad = !isFinite(v[k]); ins[k].classList.toggle("bad", bad); if(bad) ok = false; });
    if(!ok){ msg.textContent = "数字を入れてください。"; shake(d.activeElement && d.activeElement.classList.contains("bad") ? d.activeElement : form.querySelector(".bad")); return; }
    var r = def.calc(v);
    if(Object.keys(outs).some(function(k){ return typeof r[k] === "number" && !isFinite(r[k]); })){
      var a = d.activeElement && form.contains(d.activeElement) ? d.activeElement : null;
      if(a){ a.classList.add("bad"); shake(a); }
      msg.textContent = "この値では計算できません。0 や負の値になっていないか確かめてください。"; return;
    }
    Object.keys(outs).forEach(function(k){ var o = outs[k], prev = o[0].textContent, now = f(r[k], o[1]); o[0].textContent = now; if(prev && prev !== now){ o[0].classList.remove("tick"); void o[0].offsetWidth; o[0].classList.add("tick"); } });
    msg.textContent = r.msg || "";
  }
  run();
});
})();

/* ---------- ballbar: sliders add each error, the trace shows its signature ---------- */
(function(){
"use strict";
var d = document, box = d.querySelector(".calc-bb"); if(!box) return;
var NS = "http://www.w3.org/2000/svg", S = [
  ["bl", "バックラッシ（段差）", 0, 10, 0], ["sp", "反転時の摩擦（象限突起）", 0, 10, 4], ["sq", "直角度の誤差", -10, 10, 0],
  ["gn", "サーボゲインの不一致", -10, 10, 0], ["sc", "スケールの差（X軸が長い）", -10, 10, 0], ["cy", "ねじのピッチ誤差（周期）", 0, 10, 0]];
var W = 360, C = W / 2, R0 = 120, K = 4.5, svg = d.createElementNS(NS, "svg");
svg.setAttribute("viewBox", "0 0 " + W + " " + W); svg.setAttribute("role", "img"); svg.setAttribute("aria-label", "ボールバーの測定結果（誤差を拡大して表示）");
function el(t, a){ var e = d.createElementNS(NS, t); for(var k in a) e.setAttribute(k, a[k]); svg.appendChild(e); return e; }
el("circle", { cx: C, cy: C, r: R0, class: "grid" }); el("circle", { cx: C, cy: C, r: R0 - 10 * K, class: "grid" }); el("circle", { cx: C, cy: C, r: R0 + 10 * K, class: "grid" });
el("line", { x1: C, y1: 8, x2: C, y2: W - 8, class: "grid" }); el("line", { x1: 8, y1: C, x2: W - 8, y2: C, class: "grid" });
var tx = el("text", { x: W - 12, y: C - 6, "text-anchor": "end", class: "en" }); tx.textContent = "X";
var ty = el("text", { x: C + 8, y: 18, class: "en" }); ty.textContent = "Y";
var p1 = el("path", { class: "tq" }), p2 = el("path", { class: "pw6" });
var wrap = d.createElement("div"); wrap.className = "bbwrap"; wrap.appendChild(svg);
var ctl = d.createElement("div"); ctl.className = "bbctl"; var v = {};
S.forEach(function(s){
  var lb = d.createElement("label"), sp = d.createElement("span"), r = d.createElement("input");
  sp.textContent = s[1]; r.type = "range"; r.min = s[2]; r.max = s[3]; r.step = 1; r.value = s[4]; v[s[0]] = s[4];
  r.addEventListener("input", function(){ v[s[0]] = +r.value; draw(); });
  lb.appendChild(sp); lb.appendChild(r); ctl.appendChild(lb);
});
wrap.appendChild(ctl); box.appendChild(wrap);
var leg = d.createElement("p"); leg.className = "legend2"; leg.innerHTML = '<span><i></i>反時計回り（CCW）</span><span><i class="p d"></i>時計回り（CW）</span><span>円のずれを約' + K * 10 + '倍に拡大</span>';
box.appendChild(leg);
function trace(dir){
  var pts = [];
  for(var i = 0; i <= 360; i += 2){
    var a = i * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), e = 0;
    /* backlash: a step on the axis that has just reversed; spikes: short bumps right after each reversal */
    var vx = -s * dir, vy = c * dir;
    /* each axis lags half the backlash behind its direction of travel; radial error = ex·cos + ey·sin */
    e += -v.bl * 0.5 * ((vx > 0 ? 1 : -1) * c + (vy > 0 ? 1 : -1) * s);
    [0, 90, 180, 270].forEach(function(q){ var dd = ((i - q) * dir + 720) % 360; if(dd < 14) e += v.sp * 0.9 * Math.exp(-dd / 3.5); });
    e += v.sq * 0.6 * s * c;
    e += v.gn * 0.6 * Math.sin(2 * a) * dir * 0.5;
    e += v.sc * 0.6 * (c * c - s * s) * 0.5;
    e += v.cy * 0.35 * Math.sin(a * 12);
    var r = R0 + e * K;
    pts.push((pts.length ? "L" : "M") + (C + r * c).toFixed(1) + " " + (C - r * s).toFixed(1));
  }
  return pts.join("");
}
var read = d.createElement("p"); read.className = "msg"; box.appendChild(read);
function draw(){
  p1.setAttribute("d", trace(1)); p2.setAttribute("d", trace(-1));
  var t = [];
  if(v.bl) t.push("軸の向きが変わる所（X軸は円の左右の端、Y軸は上下の端）で円が段違いになる → バックラッシ。ボールねじ・支持軸受の摩耗や予圧抜けを疑い、補正量が増えていないかも見る");
  if(v.sp) t.push("各象限の切り替わりの直後に小さな突起 → 反転時の摩擦（象限突起）。NCの反転補正の調整、潤滑、案内面の状態を見る");
  if(v.sq) t.push("斜め45°の楕円で、回る向きを変えても同じ形 → 2軸の直角度の誤差（幾何誤差）");
  if(v.gn) t.push("斜め45°の楕円で、回る向きを変えると傾きが逆になる → 2軸のサーボゲイン（追従の遅れ）の不一致");
  if(v.sc) t.push("縦か横に伸びた楕円 → 2軸のスケール（位置決めの尺度）の差。ピッチ誤差補正や熱による伸びを確かめる");
  if(v.cy) t.push("細かい周期の波 → ねじのピッチ誤差やモータ・エンコーダの周期誤差");
  read.innerHTML = t.length ? "<strong>読み方：</strong>" + t.join("。") + "。" : "誤差なし：理想的な円。実際の測定では、いくつもの誤差が重なった形になる。";
}
draw();
})();

/* ---------- positioning accuracy (ISO 230-2): paste deviations, get A, B, R, E, M and the error curve ---------- */
(function(){
"use strict";
var d = document, box = d.querySelector(".calc-pos"); if(!box) return;
var NS = "http://www.w3.org/2000/svg";
/* sample data: a 600 mm axis, 7 targets, 5 runs each way (μm) with a pitch slope, backlash and scatter */
function sample(){
  var rows = [], seed = 7; function rnd(){ seed = (seed * 9301 + 49297) % 233280; return seed / 233280 - .5; }
  for(var i = 0; i <= 6; i++){
    var x = i * 100, base = 0.006 * x - 1.5 + 1.2 * Math.sin(i * 1.3), r = [x];
    for(var k = 0; k < 5; k++) r.push((base + 1.6 + rnd() * 1.6).toFixed(1));
    for(k = 0; k < 5; k++) r.push((base - 1.6 + rnd() * 1.6).toFixed(1));
    rows.push(r.join(", "));
  }
  return "# 目標位置(mm), 正方向5回(μm), 負方向5回(μm)\n" + rows.join("\n");
}
var ta = d.createElement("textarea"); ta.rows = 9; ta.spellcheck = false; ta.value = sample(); ta.setAttribute("aria-label", "測定値");
var svg = d.createElementNS(NS, "svg"); svg.setAttribute("viewBox", "0 0 640 300"); svg.setAttribute("role", "img"); svg.setAttribute("aria-label", "位置偏差の曲線");
var read = d.createElement("div"); read.className = "read"; var msg = d.createElement("p"); msg.className = "msg";
var lab = d.createElement("p"); lab.className = "legend2"; lab.innerHTML = '<span><i></i>正方向の平均</span><span><i class="p"></i>負方向の平均</span><span><i class="d"></i>平均±2s</span>';
box.appendChild(ta); box.appendChild(svg); box.appendChild(lab); box.appendChild(read); box.appendChild(msg);
var OUT = [["A", "両方向の位置決め精度 A"], ["R", "両方向の繰返し性 R"], ["B", "反転値 B"], ["E", "系統的な位置偏差 E"], ["M", "平均の位置偏差 M"], ["Ru", "一方向の繰返し性 R↑/R↓"]], outs = {};
OUT.forEach(function(o){ var dv = d.createElement("div"), b = d.createElement("b"), s = d.createElement("span"); s.textContent = o[1] + "（μm）"; dv.appendChild(b); dv.appendChild(s); read.appendChild(dv); outs[o[0]] = b; });
function mean(a){ return a.reduce(function(s, v){ return s + v; }, 0) / a.length; }
function sd(a){ var m = mean(a); return Math.sqrt(a.reduce(function(s, v){ return s + (v - m) * (v - m); }, 0) / (a.length - 1)); }
function el(t, at){ var e = d.createElementNS(NS, t); for(var k in at) e.setAttribute(k, at[k]); svg.appendChild(e); return e; }
function run(){
  var pts = [];
  ta.value.split(/\n/).forEach(function(line){
    line = line.replace(/#.*/, "").trim(); if(!line) return;
    var v = line.split(/[\s,\t]+/).map(parseFloat).filter(function(x){ return isFinite(x); });
    if(v.length < 5) return;
    var n = Math.floor((v.length - 1) / 2), up = v.slice(1, 1 + n), dn = v.slice(1 + n, 1 + 2 * n);
    if(n < 2) return;
    pts.push({ x: v[0], mu: mean(up), su: sd(up), md: mean(dn), sd: sd(dn) });
  });
  if(pts.length < 2){ msg.textContent = "1行に「目標位置、正方向の値…、負方向の値…」を、2行以上入れてください（各方向2回以上）。"; return; }
  var A = -1e9, Amin = 1e9, R = 0, Ru = 0, B = 0, Emax = -1e9, Emin = 1e9, Mmax = -1e9, Mmin = 1e9;
  pts.forEach(function(p){
    var Bi = p.mu - p.md;
    B = Math.max(B, Math.abs(Bi));
    Ru = Math.max(Ru, 4 * p.su, 4 * p.sd);
    R = Math.max(R, 2 * p.su + 2 * p.sd + Math.abs(Bi), 4 * p.su, 4 * p.sd);
    A = Math.max(A, p.mu + 2 * p.su, p.md + 2 * p.sd); Amin = Math.min(Amin, p.mu - 2 * p.su, p.md - 2 * p.sd);
    Emax = Math.max(Emax, p.mu, p.md); Emin = Math.min(Emin, p.mu, p.md);
    var m = (p.mu + p.md) / 2; Mmax = Math.max(Mmax, m); Mmin = Math.min(Mmin, m);
  });
  var v = { A: A - Amin, R: R, B: B, E: Emax - Emin, M: Mmax - Mmin, Ru: Ru };
  Object.keys(outs).forEach(function(k){ outs[k].textContent = v[k].toFixed(1); });
  /* chart */
  while(svg.firstChild) svg.removeChild(svg.firstChild);
  var L = 56, Rr = 620, T = 16, Bt = 262, x0 = pts[0].x, x1 = pts[pts.length - 1].x, y0 = Amin - 1, y1 = A + 1;
  var X = function(x){ return L + (Rr - L) * (x - x0) / ((x1 - x0) || 1); }, Y = function(y){ return Bt - (Bt - T) * (y - y0) / (y1 - y0); };
  for(var g = Math.ceil(y0); g <= y1; g += Math.max(1, Math.round((y1 - y0) / 6))){ el("line", { x1: L, x2: Rr, y1: Y(g), y2: Y(g), class: "grid" }); var t = el("text", { x: L - 8, y: Y(g) + 4, "text-anchor": "end", class: "en" }); t.textContent = g; }
  pts.forEach(function(p){ var t = el("text", { x: X(p.x), y: Bt + 22, "text-anchor": "middle", class: "en" }); t.textContent = p.x; });
  el("line", { x1: L, x2: Rr, y1: Bt, y2: Bt, class: "ax" });
  function path(f){ return pts.map(function(p, i){ return (i ? "L" : "M") + X(p.x).toFixed(1) + " " + Y(f(p)).toFixed(1); }).join(""); }
  el("path", { d: path(function(p){ return p.mu + 2 * p.su; }), class: "tq6" }); el("path", { d: path(function(p){ return p.mu - 2 * p.su; }), class: "tq6" });
  el("path", { d: path(function(p){ return p.md + 2 * p.sd; }), class: "pw6" }); el("path", { d: path(function(p){ return p.md - 2 * p.sd; }), class: "pw6" });
  el("path", { d: path(function(p){ return p.mu; }), class: "tq" }); el("path", { d: path(function(p){ return p.md; }), class: "pw" });
  var ty = el("text", { x: L, y: 12 }); ty.textContent = "偏差（μm）"; var tx = el("text", { x: Rr, y: 296, "text-anchor": "end" }); tx.textContent = "目標位置（mm）";
  msg.innerHTML = "<strong>読み方：</strong>2本の平均の線の間隔が反転値B（バックラッシなど）、線の傾きとうねりが系統的な偏差E（ピッチ誤差補正で直せる）、点線の帯の幅が繰返し性（補正では直せない）。" + (v.B > v.R / 2 ? "この例では反転値が大きく、反転時のロストモーションが精度を決めている。" : "");
}
ta.addEventListener("input", run); run();
})();

/* ---------- stability lobes (one degree of freedom): where chatter starts ---------- */
(function(){
"use strict";
var d = document, box = d.querySelector(".calc-lobes"); if(!box) return;
var NS = "http://www.w3.org/2000/svg";
var F = [["fn", "固有振動数 fn（Hz）", 1200, 10], ["zeta", "減衰比 ζ（%）", 3, 0.5], ["k", "剛性 k（N/μm）", 20, 1], ["ks", "比切削抵抗 Ks（N/mm²）", 2000, 100], ["z", "刃数 z", 3, 1], ["n", "いまの回転数（min⁻¹）", 9000, 100], ["b", "いまの切込み幅（mm）", 2, 0.1]];
var form = d.createElement("form"), v = {}; form.setAttribute("onsubmit", "return false");
F.forEach(function(f){ var lb = d.createElement("label"), sp = d.createElement("span"), i = d.createElement("input"); sp.textContent = f[1]; i.type = "number"; i.step = f[3]; i.value = f[2]; v[f[0]] = f[2];
  i.addEventListener("input", function(){ var x = parseFloat(i.value); if(isFinite(x) && x > 0){ v[f[0]] = x; draw(); } }); lb.appendChild(sp); lb.appendChild(i); form.appendChild(lb); });
var svg = d.createElementNS(NS, "svg"); svg.setAttribute("viewBox", "0 0 640 320"); svg.setAttribute("role", "img"); svg.setAttribute("aria-label", "安定限界線図");
var msg = d.createElement("p"); msg.className = "msg";
box.appendChild(form); box.appendChild(svg); box.appendChild(msg);
function el(t, at){ var e = d.createElementNS(NS, t); for(var k in at) e.setAttribute(k, at[k]); svg.appendChild(e); return e; }
function draw(){
  while(svg.firstChild) svg.removeChild(svg.firstChild);
  var wn = 2 * Math.PI * v.fn, z = v.zeta / 100, k = v.k * 1000 /* N/mm */, lobes = [], nmax = 0;
  for(var lob = 0; lob < 6; lob++){
    var pts = [];
    for(var r = 1.0005; r < 1.6; r += 0.002){
      var den = (1 - r * r) * (1 - r * r) + (2 * z * r) * (2 * z * r), re = (1 - r * r) / (k * den), im = -2 * z * r / (k * den);
      if(re >= 0) continue;
      var blim = -1 / (2 * v.ks * re), psi = Math.atan2(im, re), eps = 3 * Math.PI + 2 * psi, wc = r * wn;
      var T = (eps + 2 * Math.PI * lob) / wc, n = 60 / (v.z * T);
      pts.push([n, blim]);
    }
    lobes.push(pts); pts.forEach(function(p){ nmax = Math.max(nmax, p[0]); });
  }
  var nlo = Math.max(500, 60 * v.fn / v.z / 7), nhi = Math.min(nmax, Math.max(v.n * 1.4, 60 * v.fn / v.z * 1.25));
  var bmin = 1e9; lobes.forEach(function(pts){ pts.forEach(function(p){ bmin = Math.min(bmin, p[1]); }); });
  var bmax = Math.max(bmin * 6, v.b * 1.4);
  var L = 56, R = 620, T0 = 16, Bt = 280, X = function(n){ return L + (R - L) * (n - nlo) / (nhi - nlo); }, Y = function(b){ return Bt - (Bt - T0) * Math.min(b, bmax) / bmax; };
  el("rect", { x: L, y: T0, width: R - L, height: Bt - T0, class: "zone" });
  for(var g = 0; g <= 5; g++){ var bb = bmax * g / 5; el("line", { x1: L, x2: R, y1: Y(bb), y2: Y(bb), class: "grid" }); var t = el("text", { x: L - 8, y: Y(bb) + 4, "text-anchor": "end", class: "en" }); t.textContent = bb.toFixed(bb < 10 ? 1 : 0); }
  for(g = 0; g <= 5; g++){ var nn = nlo + (nhi - nlo) * g / 5, tt = el("text", { x: X(nn), y: Bt + 20, "text-anchor": "middle", class: "en" }); tt.textContent = Math.round(nn / 100) * 100; }
  /* the stable region is under the lowest lobe at each speed */
  var N = 220, low = [];
  for(var i = 0; i <= N; i++){
    var n0 = nlo + (nhi - nlo) * i / N, best = bmax;
    lobes.forEach(function(pts){ for(var j = 1; j < pts.length; j++){ var a = pts[j - 1], c = pts[j]; if((a[0] - n0) * (c[0] - n0) <= 0){ var tt2 = (n0 - a[0]) / ((c[0] - a[0]) || 1); best = Math.min(best, a[1] + (c[1] - a[1]) * tt2); } } });
    low.push([n0, best]);
  }
  el("path", { d: "M" + X(nlo) + " " + Bt + low.map(function(p){ return "L" + X(p[0]).toFixed(1) + " " + Y(p[1]).toFixed(1); }).join("") + "L" + X(nhi) + " " + Bt + "Z", fill: "var(--accent)", opacity: ".12" });
  el("path", { d: low.map(function(p, i){ return (i ? "L" : "M") + X(p[0]).toFixed(1) + " " + Y(p[1]).toFixed(1); }).join(""), class: "tq" });
  el("line", { x1: L, x2: R, y1: Y(bmin), y2: Y(bmin), class: "pw6" });
  var tl = el("text", { x: R - 4, y: Y(bmin) - 6, "text-anchor": "end", class: "zl" }); tl.textContent = "どの回転数でも安定な切込み（無条件安定限界）";
  var px = X(v.n), py = Y(v.b);
  el("circle", { cx: px, cy: py, r: 6, fill: "var(--mark)" });
  var here = low.reduce(function(a, p){ return Math.abs(p[0] - v.n) < Math.abs(a[0] - v.n) ? p : a; }, low[0]);
  var ok = v.b < here[1];
  var ax = el("text", { x: L, y: 12 }); ax.textContent = "限界の切込み幅（mm）"; var ay = el("text", { x: R, y: 314, "text-anchor": "end" }); ay.textContent = "回転数（min⁻¹）";
  /* the best pocket near the current speed */
  var bestN = low.reduce(function(a, p){ return p[1] > a[1] ? p : a; }, low[0]);
  msg.innerHTML = "<strong>" + (ok ? "安定：" : "びびりの領域：") + "</strong>いまの条件（朱の点）での限界はおよそ " + here[1].toFixed(2) + " mm。" +
    "この範囲で最も深く切り込めるのは " + Math.round(bestN[0] / 100) * 100 + " min⁻¹ 付近（限界 " + bestN[1].toFixed(2) + " mm）。" +
    "山の頂上より少し低い回転数側は谷が急なので、少し高めに合わせる。これは1自由度・旋削の簡単なモデルで、フライスでは目安として使う。";
}
draw();
})();

/* ---------- NC backplot: pick a block, see where the tool goes ---------- */
(function(){
"use strict";
var d = document; d.querySelectorAll(".ncplay[data-prog]").forEach(function(box){
  var NS = "http://www.w3.org/2000/svg", prog; try { prog = JSON.parse(box.getAttribute("data-prog")); } catch(e){ return; }
  var rows = box.querySelectorAll("tbody tr"), svg = d.createElementNS(NS, "svg"), RM = matchMedia("(prefers-reduced-motion: reduce)").matches;
  svg.setAttribute("viewBox", "-22 -66 90 86"); svg.setAttribute("role", "img"); svg.setAttribute("aria-label", "工具の経路（上から見た図）");
  var stage = d.createElement("div"); stage.className = "ncstage"; stage.appendChild(svg);
  var bar = d.createElement("div"); bar.className = "m3d-ui"; var play = d.createElement("button"); play.type = "button"; play.className = "m3d-b"; play.textContent = "1行ずつ再生";
  var z = d.createElement("span"); z.className = "nczr"; bar.appendChild(play); bar.appendChild(z); stage.appendChild(bar);
  box.insertBefore(stage, box.firstChild);
  function el(t, at, p){ var e = d.createElementNS(NS, t); for(var k in at) e.setAttribute(k, at[k]); (p || svg).appendChild(e); return e; }
  /* the part: 50 mm square */
  el("rect", { x: 0, y: -50, width: 50, height: 50, class: "zone" }); el("rect", { x: 0, y: -50, width: 50, height: 50, fill: "none", class: "ax" });
  var t0 = el("text", { x: 0, y: 6, class: "en" }); t0.textContent = "G54 原点"; t0.setAttribute("font-size", "5");
  /* positions after each block */
  var pos = [], p = { x: null, y: null, z: null, m: "" };
  prog.forEach(function(b){ var q = { x: b.x == null ? p.x : b.x, y: b.y == null ? p.y : b.y, z: b.z == null ? p.z : b.z, m: b.m || p.m }; pos.push({ from: p, to: q, m: b.m || "", t: b.tx != null ? { x: b.tx, y: b.ty } : null }); p = q; });
  var segs = pos.map(function(s, i){
    if(s.from.x == null || s.to.x == null || (s.from.x === s.to.x && s.from.y === s.to.y)) return null;
    return el("line", { x1: s.from.x, y1: -s.from.y, x2: s.to.x, y2: -s.to.y, class: s.m === "G00" ? "ncr" : "ncc", "data-i": i });
  });
  var tool = el("circle", { r: 5, class: "nctool", cx: -10, cy: 10 });
  function pick(i){
    rows.forEach(function(r, k){ r.classList.toggle("on", k === i); });
    segs.forEach(function(s, k){ if(s){ s.classList.toggle("on", k === i); s.classList.toggle("done", k < i); } });
    var q = pos[i] && pos[i].to, c = (pos[i] && pos[i].t) || q; if(c && c.x != null){ tool.setAttribute("cx", c.x); tool.setAttribute("cy", -c.y); }
    z.textContent = q && q.z != null ? "Z " + q.z : "";
  }
  rows.forEach(function(r, i){ r.tabIndex = 0; r.addEventListener("click", function(){ stop(); pick(i); }); r.addEventListener("keydown", function(e){ if(e.key === "Enter"){ stop(); pick(i); } }); });
  var timer = 0, cur = -1;
  function stop(){ clearInterval(timer); timer = 0; play.textContent = "1行ずつ再生"; }
  play.addEventListener("click", function(){
    if(timer){ stop(); return; }
    play.textContent = "止める"; cur = -1;
    timer = setInterval(function(){ cur++; if(cur >= prog.length){ stop(); return; } pick(cur); }, RM ? 1500 : 900);
  });
  pick(Math.max(0, prog.findIndex(function(b){ return b.x != null; })));
});
})();

/* ---------- G83 peck drilling: change Q and watch the tool go in and out ---------- */
(function(){
"use strict";
var d = document, box = d.querySelector(".ncpeck"); if(!box) return;
var NS = "http://www.w3.org/2000/svg", RM = matchMedia("(prefers-reduced-motion: reduce)").matches;
var F = [["Z", "穴の深さ Z（mm）", 30, 1], ["Q", "1回の切込み Q（mm）", 6, 0.5], ["R", "R点の高さ（mm）", 3, 0.5]], v = {};
var form = d.createElement("form"); form.setAttribute("onsubmit", "return false");
F.forEach(function(f){ var lb = d.createElement("label"), sp = d.createElement("span"), i = d.createElement("input"); sp.textContent = f[1]; i.type = "number"; i.step = f[3]; i.value = f[2]; v[f[0]] = f[2];
  i.addEventListener("input", function(){ var x = parseFloat(i.value); if(isFinite(x) && x > 0){ v[f[0]] = x; build(); } }); lb.appendChild(sp); lb.appendChild(i); form.appendChild(lb); });
var svg = d.createElementNS(NS, "svg"); svg.setAttribute("viewBox", "0 0 640 300"); svg.setAttribute("role", "img"); svg.setAttribute("aria-label", "G83の工具の動き（横から見た図）");
var code = d.createElement("p"); code.className = "msg"; box.appendChild(form); box.appendChild(svg); box.appendChild(code);
function el(t, at){ var e = d.createElementNS(NS, t); for(var k in at) e.setAttribute(k, at[k]); svg.appendChild(e); return e; }
var anim = 0;
function build(){
  cancelAnimationFrame(anim); while(svg.firstChild) svg.removeChild(svg.firstChild);
  var top = 70, sc = Math.min(5, 200 / (v.Z + v.R + 12)), Y = function(z){ return top - z * sc; }, X0 = 300;
  el("rect", { x: 120, y: top, width: 360, height: 220, class: "zone" }); el("line", { x1: 120, x2: 480, y1: top, y2: top, class: "ax" });
  el("rect", { x: X0 - 12, y: top, width: 24, height: v.Z * sc, fill: "var(--bg)" });
  el("line", { x1: 100, x2: 520, y1: Y(v.R), y2: Y(v.R), class: "grid", "stroke-dasharray": "4 4" });
  var tr = el("text", { x: 96, y: Y(v.R) + 4, "text-anchor": "end" }); tr.textContent = "R点";
  var ti = el("text", { x: 96, y: Y(v.R + 10) + 4, "text-anchor": "end" }); ti.textContent = "初めの高さ";
  /* moves: rapid to R, feed to depth, rapid back to R, rapid down to just above last depth, feed on... */
  var mv = [{ z: v.R + 10, f: 0 }, { z: v.R, f: 0 }], depth = 0, n = 0;
  while(depth < v.Z - 1e-6){ var nxt = Math.min(v.Z, depth + v.Q); if(depth > 0){ mv.push({ z: -(depth) + 1, f: 0 }); } mv.push({ z: -nxt, f: 1 }); mv.push({ z: v.R, f: 0 }); depth = nxt; n++; }
  var xs = 0;
  mv.forEach(function(m, i){ if(!i) return; var a = mv[i - 1]; xs += 6; el("line", { x1: X0 + 40 + xs - 6, x2: X0 + 40 + xs, y1: Y(a.z), y2: Y(m.z), class: m.f ? "ncc" : "ncr" }); });
  var drill = el("rect", { x: X0 - 10, y: Y(v.R + 10) - 120, width: 20, height: 120, class: "ncdrill" });
  code.innerHTML = "<code>G83 X0 Y0 Z-" + v.Z + ". R" + v.R + ". Q" + v.Q + ". F150 ;</code>　→ " + n + " 回に分けて削り、そのたびにR点まで戻って切りくずを出す。右の線は時間の流れ（実線：切削、点線：早送り）。";
  if(RM){ drill.setAttribute("y", Y(-v.Z) - 120); return; }
  var t0 = null, per = 700, tot = (mv.length - 1) * per;
  (function step(ts){ if(t0 === null) t0 = ts; var t = Math.max(0, ts - t0) % (tot + 800), k = Math.min(mv.length - 2, Math.floor(t / per)), f = Math.min(1, (t - k * per) / per);
    var a = mv[k], b = mv[k + 1], zz = a.z + (b.z - a.z) * (b.f ? f : Math.min(1, f * 3)); drill.setAttribute("y", Y(zz) - 120); anim = requestAnimationFrame(step); })(performance.now());
}
build();
})();

/* ---------- page navigator: every long page gets a contents button (and a rail on wide screens) ----------
   built from the page's h2; add data-nav="off" to <main> to switch it off */
(function(){
"use strict";
var d = document, main = d.querySelector("main"); if(!main || main.getAttribute("data-nav") === "off") return;
var RM = matchMedia("(prefers-reduced-motion: reduce)").matches;
var hs = [].filter.call(main.querySelectorAll("h2"), function(h){
  return !h.closest(".card, .tile, .gtip, .m3d, .lab, .list, nav, .mfoot, .ncplay, .calc") && h.textContent.trim();
});
if(hs.length < 4) return;
function label(h){ var c = h.cloneNode(true); [].forEach.call(c.querySelectorAll(".hlink, .no, button"), function(x){ x.remove(); }); return c.textContent.replace(/\s+/g, " ").trim(); }
var items = hs.map(function(h, i){ if(!h.id) h.id = "s" + (i + 1); h.classList.add("pn-h"); return { h: h, t: label(h) }; });
/* button */
var btn = d.createElement("button"); btn.type = "button"; btn.className = "pn-btn"; btn.setAttribute("aria-haspopup", "dialog"); btn.setAttribute("aria-expanded", "false");
btn.innerHTML = '<span class="pn-i" aria-hidden="true"><svg class="pn-ring" viewBox="0 0 32 32"><circle cx="16" cy="16" r="14"/><circle class="pn-rv" cx="16" cy="16" r="14" pathLength="100"/></svg><svg viewBox="0 0 16 16"><path d="M3 4h10M3 8h10M3 12h6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></span><span class="pn-l">目次</span><span class="pn-c"></span>';
var cur = btn.querySelector(".pn-c"), prog = btn.querySelector(".pn-rv");
/* sheet */
var sheet = d.createElement("div"); sheet.className = "pn-sheet"; sheet.setAttribute("role", "dialog"); sheet.setAttribute("aria-modal", "true"); sheet.setAttribute("aria-label", "このページの目次"); sheet.hidden = true;
var h1 = d.querySelector("main h1");
sheet.innerHTML = '<div class="pn-back"></div><div class="pn-panel"><i class="pn-grab" aria-hidden="true"></i><div class="pn-head"><b>このページの目次</b><button type="button" class="pn-x" aria-label="閉じる">×</button></div><ol class="pn-list"></ol><button type="button" class="pn-top">ページの先頭へ</button></div>';
var list = sheet.querySelector(".pn-list");
items.forEach(function(it, i){ var li = d.createElement("li"), a = d.createElement("a"); a.href = "#" + it.h.id; a.innerHTML = '<span class="n">' + String(i + 1).padStart(2, "0") + "</span>"; a.appendChild(d.createTextNode(it.t)); li.appendChild(a); list.appendChild(li); it.a = a; });
/* rail (wide screens) */
var rail = d.createElement("nav"); rail.className = "pn-rail"; rail.setAttribute("aria-label", "このページの節");
items.forEach(function(it){ var a = d.createElement("a"); a.href = "#" + it.h.id; a.innerHTML = "<i></i><span></span>"; a.querySelector("span").textContent = it.t; rail.appendChild(a); it.r = a; });
d.body.appendChild(btn); d.body.appendChild(sheet); d.body.appendChild(rail);
function go(el){ var top = el.getBoundingClientRect().top + scrollY - (parseFloat(getComputedStyle(d.documentElement).getPropertyValue("--gn")) || 56) - 16;
  scrollTo({ top: Math.max(0, top), behavior: RM ? "auto" : "smooth" }); }
function open(){ sheet.hidden = false; btn.setAttribute("aria-expanded", "true"); requestAnimationFrame(function(){ sheet.classList.add("on"); });
  var on = list.querySelector(".on") || list.querySelector("a"); if(on){ on.scrollIntoView({ block: "center" }); on.focus({ preventScroll: true }); } }
function close(){ sheet.classList.remove("on"); btn.setAttribute("aria-expanded", "false"); setTimeout(function(){ sheet.hidden = true; }, RM ? 0 : 280); btn.focus({ preventScroll: true }); }
btn.addEventListener("click", function(){ sheet.hidden ? open() : close(); });
sheet.querySelector(".pn-back").addEventListener("click", close);
sheet.querySelector(".pn-x").addEventListener("click", close);
sheet.querySelector(".pn-top").addEventListener("click", function(){ close(); scrollTo({ top: 0, behavior: RM ? "auto" : "smooth" }); });
d.addEventListener("keydown", function(e){ if(e.key === "Escape" && !sheet.hidden) close(); });
function jump(e){ var a = e.target.closest("a"); if(!a) return; var el = d.getElementById(a.getAttribute("href").slice(1)); if(!el) return; e.preventDefault(); history.replaceState(null, "", "#" + el.id); if(!sheet.hidden) close(); go(el); }
list.addEventListener("click", jump); rail.addEventListener("click", jump);
/* drag the sheet down by its top edge to close it */
var panel = sheet.querySelector(".pn-panel"), dg = null;
panel.addEventListener("pointerdown", function(e){
  if(innerWidth >= 900 || e.button > 0 || e.target.closest("a, button") || e.clientY - panel.getBoundingClientRect().top > 64) return;
  dg = { y: e.clientY, dy: 0, t: Date.now() }; panel.setPointerCapture(e.pointerId); panel.classList.add("drag");
});
panel.addEventListener("pointermove", function(e){ if(!dg) return; dg.dy = Math.max(0, e.clientY - dg.y); panel.style.transform = "translateY(" + dg.dy + "px)"; sheet.querySelector(".pn-back").style.opacity = String(Math.max(0, 1 - dg.dy / 300)); });
function drop(){ if(!dg) return; var fast = dg.dy / Math.max(1, Date.now() - dg.t) > .5, far = dg.dy > 90; panel.classList.remove("drag"); panel.style.transform = ""; sheet.querySelector(".pn-back").style.opacity = ""; dg = null; if(far || fast) close(); }
panel.addEventListener("pointerup", drop); panel.addEventListener("pointercancel", drop);
/* where are we */
var tick = false, last = -2, lastY = scrollY;
function upd(){
  tick = false;
  var line = innerHeight * .3, k = -1;
  for(var i = 0; i < items.length; i++){ if(items[i].h.getBoundingClientRect().top < line) k = i; }
  var h = d.documentElement.scrollHeight - innerHeight;
  prog.style.strokeDashoffset = 100 - 100 * (h > 0 ? Math.min(1, scrollY / h) : 0);
  btn.classList.toggle("show", scrollY > innerHeight * .5);
  btn.classList.toggle("mini", scrollY > lastY + 2 && innerWidth < 900); lastY = scrollY;
  rail.classList.toggle("show", scrollY > innerHeight * .3);
  if(k === last) return; last = k;
  cur.textContent = k >= 0 ? items[k].t : (h1 ? h1.textContent.trim() : "");
  items.forEach(function(it, i){ it.a.classList.toggle("on", i === k); it.r.classList.toggle("on", i === k); });
}
addEventListener("scroll", function(){ if(!tick){ tick = true; requestAnimationFrame(upd); } }, { passive: true });
addEventListener("resize", upd); upd();
})();

/* ---------- long tables fold on phones: the first rows, then "show the rest" ---------- */
(function(){
"use strict";
var d = document, KEEP = 5;
d.querySelectorAll("main .tw").forEach(function(tw){
  if(tw.closest(".ncplay")) return;
  var rows = tw.querySelectorAll("tbody > tr"); if(rows.length <= KEEP + 1) return;
  tw.classList.add("fold");
  var b = d.createElement("button"); b.type = "button"; b.className = "fold-b";
  b.textContent = "残り" + (rows.length - KEEP) + "行を表示";
  b.setAttribute("aria-expanded", "false");
  b.addEventListener("click", function(){ var o = tw.classList.toggle("open"); b.setAttribute("aria-expanded", o ? "true" : "false"); b.textContent = o ? "たたむ" : "残り" + (rows.length - KEEP) + "行を表示";
    if(!o){ var t = tw.getBoundingClientRect().top; if(t < 0) scrollBy({ top: t - 80 }); } });
  tw.parentNode.insertBefore(b, tw.nextSibling);
});
})();

/* ---------- usability pass: table labels, print, glossary filter, search page ---------- */
(function(){
"use strict";
var d = document;
/* every table cell knows its column name (used when tables stack on phones) */
d.querySelectorAll("main .tw table").forEach(function(t){
  var hs = [].map.call(t.querySelectorAll("thead th"), function(th){ return th.textContent.trim(); });
  if(!hs.length) return;
  /* short column names sit beside the value when the table stacks (atlas.css: table.lbs) */
  if(hs.slice(1).every(function(h){ return h.length <= 8; })) t.classList.add("lbs");
  t.querySelectorAll("tbody tr").forEach(function(tr){ [].forEach.call(tr.children, function(td, i){ if(!td.hasAttribute("data-l") && hs[i]) td.setAttribute("data-l", hs[i]); }); });
});
/* print: open the answers */
addEventListener("beforeprint", function(){ d.querySelectorAll("details").forEach(function(x){ if(!x.open){ x.open = true; x.setAttribute("data-po", ""); } }); });
addEventListener("afterprint", function(){ d.querySelectorAll("details[data-po]").forEach(function(x){ x.open = false; x.removeAttribute("data-po"); }); });
})();

(function(){
"use strict";
/* glossary filter: names, readings and aliases first; matches only in the text come after, faded */
var d = document, q = d.getElementById("gq"); if(!q) return;
var arts = [].slice.call(d.querySelectorAll(".gt")), cats = d.querySelectorAll(".gcat"), none = d.getElementById("gnone");
var cnt = d.createElement("p"); cnt.className = "gcount"; cnt.setAttribute("aria-live", "polite"); q.parentNode.insertBefore(cnt, q.nextSibling);
function norm(s){ return (s || "").toLowerCase().replace(/[ァ-ン]/g, function(c){ return String.fromCharCode(c.charCodeAt(0) - 0x60); }); }
var keyText = arts.map(function(a){ return norm(a.getAttribute("data-s")); }), allText = arts.map(function(a){ return norm(a.textContent); });
q.addEventListener("input", function(e){
  e.stopImmediatePropagation();
  var v = norm(q.value.trim()), strong = 0, weak = 0;
  arts.forEach(function(a, i){
    var s = !v || keyText[i].indexOf(v) >= 0, w = !s && v && allText[i].indexOf(v) >= 0;
    a.hidden = !(s || w); a.classList.toggle("weak", !!w);
    if(s) strong++; else if(w) weak++;
    if(w) a.parentNode.appendChild(a);   /* text-only matches go to the end of their group */
  });
  cats.forEach(function(c){ c.hidden = !c.querySelector(".gt:not([hidden])"); });
  if(none) none.hidden = !!(strong + weak);
  cnt.textContent = v ? ("名前で一致 " + strong + "語" + (weak ? "・説明に含む " + weak + "語（薄く表示）" : "")) : "";
}, true);
})();

(function(){
"use strict";
/* search page: results while typing, empty groups hidden, biggest groups first */
var d = document, sres = d.getElementById("sres"), sq = d.getElementById("sq"); if(!sres || !sq) return;
var IDX = null, src = d.documentElement.getAttribute("data-si"), timer = 0, composing = false;
function esc(s){ return String(s || "").replace(/[&<>"]/g, function(c){ return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
function has(t, q){ return String(t || "").toLowerCase().indexOf(q) >= 0; }
function hl(t, q){ var s = String(t || ""), i = s.toLowerCase().indexOf(q); return i < 0 ? esc(s) : esc(s.slice(0, i)) + "<mark>" + esc(s.slice(i, i + q.length)) + "</mark>" + esc(s.slice(i + q.length)); }
function run(){
  var raw = sq.value.trim(), q = raw.toLowerCase();
  history.replaceState(null, "", raw ? "?q=" + encodeURIComponent(raw) : location.pathname);
  var h1 = d.getElementById("sh1"); if(h1 && raw) h1.textContent = "「" + raw + "」";
  if(!q){ sres.innerHTML = ""; return; }
  var G = [
    ["工作機械図鑑・ガイド・用語", (IDX.m || []).filter(function(m){ return has(m[0], q); }), function(m){ return '<a class="use" href="' + m[2] + '"><span class="w"><b>' + hl(m[0], q) + "</b><small>" + esc(m[1]) + "</small></span></a>"; }],
    ["加工法", IDX.k.filter(function(k){ return has(k[0], q); }), function(k){ return '<a class="use" href="' + k[1] + '"><span class="w"><b>' + hl(k[0], q) + "</b></span></a>"; }],
    ["設備", IDX.c.filter(function(c){ return has(c[0], q) || has(c[1], q); }), function(c){ return '<a class="use" href="' + c[2] + '"><span class="w"><b>' + hl(c[0], q) + "</b><small>" + esc(c[3]) + "</small></span></a>"; }],
    ["部品", IDX.p.filter(function(p){ return has(p[0], q) || has(p[1], q) || has(p[2], q); }), function(p){ return '<a class="use" href="' + p[3] + '"><span class="w"><b>' + hl(p[0], q) + "</b><small>" + esc(p[4]) + "</small></span></a>"; }],
    ["工程", IDX.o.filter(function(o){ return has(o[2], q) || has(o[3], q) || has(o[4], q); }), function(o){ return '<a class="use" href="' + o[5] + '"><span class="w"><b>' + esc(o[0]) + " " + esc(o[1]) + "　" + hl(o[2], q) + "</b></span></a>"; }],
    ["設備の仕様・メーカー", IDX.r.filter(function(r){ return has(r[1], q) || has(r[2], q); }), function(r){ return '<a class="use" href="' + r[6] + '"><span class="w"><b>' + esc(r[0]) + "</b><small>" + esc(r[3]) + " " + esc(r[4]) + "</small></span></a>"; }]
  ].filter(function(g){ return g[1].length; });
  var total = G.reduce(function(a, g){ return a + g[1].length; }, 0);
  if(!total){ sres.innerHTML = '<p class="sub" aria-live="polite">「' + esc(raw) + '」に当てはまる項目がありません。短い言葉や、ひらがな・カタカナ・英語の言い換えで試してください。用語は<a href="/machine-tools/glossary/">用語辞典</a>からも探せます。</p>'; return; }
  var first = G.shift(); G.sort(function(a, b){ return b[1].length - a[1].length; }); G.unshift(first);
  if(!first[1].length) G.shift();
  var nav = '<p class="sstats" aria-live="polite">' + G.map(function(g, i){ return '<a href="#sg' + i + '">' + esc(g[0]) + " <b>" + g[1].length + "</b></a>"; }).join("") + "</p>";
  sres.innerHTML = nav + G.map(function(g, i){ return '<div class="gblock" id="sg' + i + '"><h3>' + esc(g[0]) + "<small>" + g[1].length + "</small></h3>" + g[1].slice(0, 60).map(g[2]).join("") + (g[1].length > 60 ? '<p class="sub">ほか ' + (g[1].length - 60) + " 件。言葉を足して絞り込んでください。</p>" : "") + "</div>"; }).join("");
}
function go(){ clearTimeout(timer); if(!IDX && sq.value.trim() && !sres.querySelector("a, .skel")) sres.innerHTML = '<div class="skel" aria-hidden="true"><i></i><i></i><i></i><i></i></div>'; timer = setTimeout(function(){ if(IDX) run(); else fetch(src).then(function(r){ return r.json(); }).then(function(j){ IDX = j; run(); }); }, 220); }
sq.addEventListener("compositionstart", function(){ composing = true; });
sq.addEventListener("compositionend", function(){ composing = false; go(); });
sq.addEventListener("input", function(){ if(!composing) go(); });
if(sq.value.trim()) go();
var f = sq.closest("form"); if(f) f.addEventListener("submit", function(e){ e.preventDefault(); go(); });
})();

/* ---------- share: X, LINE, copy link, and the phone's own share sheet (every page except search) ---------- */
(function(){
"use strict";
var d = document, main = d.querySelector("main"); if(!main || location.pathname.indexOf("/search/") === 0) return;
var url = (d.querySelector('link[rel=canonical]') || {}).href || location.href.split("#")[0];
var h1 = d.querySelector("main h1"), title = (h1 ? h1.textContent : d.title.split("｜")[0]).replace(/\s+/g, " ").trim();
var text = title + "｜製造工程図鑑";
var box = d.createElement("div"); box.className = "wrap share";
var ic = { x: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.8 3h3.1l-6.8 7.8 8 10.2h-6.3l-4.9-6.4L5.3 21H2.2l7.3-8.3L1.8 3h6.4l4.4 5.8L17.8 3zm-1.1 16.2h1.7L7.4 4.7H5.6l11.1 14.5z" fill="currentColor"/></svg>',
  line: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3C6.5 3 2 6.6 2 11c0 3.9 3.5 7.2 8.3 7.9.3.1.8.2.9.5.1.3.1.7 0 1l-.1.9c0 .3-.2 1 .9.5 1.1-.4 5.8-3.4 7.9-5.9 1.4-1.6 2.1-3.2 2.1-4.9C22 6.6 17.5 3 12 3z" fill="currentColor"/></svg>',
  link: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 14a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1 1M14 10a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1-1" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
  share: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12M7 8l5-5 5 5M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>' };
var SOCIAL_X = "kotei_zukan"; /* the site's X account (also tools/social.py) */
var x = "https://x.com/intent/post?text=" + encodeURIComponent(text) + "&url=" + encodeURIComponent(url) + "&via=" + SOCIAL_X;
var line = "https://social-plugins.line.me/lineit/share?url=" + encodeURIComponent(url);
box.innerHTML = '<p class="share-t">このページを共有</p><div class="share-b">' +
  '<a class="sb" href="' + x + '" target="_blank" rel="noopener">' + ic.x + '<span>ポスト</span></a>' +
  '<a class="sb" href="' + line + '" target="_blank" rel="noopener">' + ic.line + '<span>LINE</span></a>' +
  '<button type="button" class="sb" data-copy>' + ic.link + '<span>リンクをコピー</span></button>' +
  (navigator.share ? '<button type="button" class="sb" data-native>' + ic.share + '<span>その他</span></button>' : "") + "</div>";
var foot = main.querySelector(".mfoot");
if(foot) foot.parentNode.insertBefore(box, foot); else main.appendChild(box);
var say = function(m){ var t = d.querySelector(".toast"); if(!t){ t = d.createElement("div"); t.className = "toast"; t.setAttribute("role", "status"); d.body.appendChild(t); } t.textContent = m; t.classList.add("on"); clearTimeout(say.t); say.t = setTimeout(function(){ t.classList.remove("on"); }, 1800); };
var cb = box.querySelector("[data-copy]"), cbHtml = cb.innerHTML, cbT = 0;
cb.addEventListener("click", function(){ (navigator.clipboard ? navigator.clipboard.writeText(url) : Promise.reject()).then(function(){
  cb.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path class="ck" d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg><span>コピーしました</span>';
  cb.classList.add("done"); clearTimeout(cbT); cbT = setTimeout(function(){ cb.innerHTML = cbHtml; cb.classList.remove("done"); }, 1800);
}, function(){ say(url); }); });
var nb = box.querySelector("[data-native]"); if(nb) nb.addEventListener("click", function(){ navigator.share({ title: text, url: url }).catch(function(){}); });
/* the contents sheet gets a share row too */
var top = d.querySelector(".pn-top"); if(top && navigator.share){ var s = d.createElement("button"); s.type = "button"; s.className = "pn-top"; s.textContent = "このページを共有"; s.addEventListener("click", function(){ navigator.share({ title: text, url: url }).catch(function(){}); }); top.parentNode.insertBefore(s, top); }
})();

/* ---------- small interactions: the header steps aside, read pages get a check, the search box shows examples,
   the page title rises in. Each answers something the reader does; none plays on its own. ---------- */
(function(){
"use strict";
var d = document, RM = matchMedia("(prefers-reduced-motion: reduce)").matches, path = location.pathname;
function store(k, v){ try { if(v === undefined) return JSON.parse(localStorage.getItem(k) || "null"); localStorage.setItem(k, JSON.stringify(v)); } catch(e){ return null; } }

/* header: on phones it slides away while you read down and comes back as soon as you scroll up */
var gn = d.querySelector(".gn");
if(gn){
  var y0 = scrollY, tk = false;
  addEventListener("scroll", function(){ if(tk) return; tk = true; requestAnimationFrame(function(){
    tk = false; var y = scrollY, open = d.querySelector(".ov.on, .pn-sheet.on");
    if(innerWidth < 900 && !open && y > 120 && y > y0 + 6) gn.classList.add("away");
    else if(y < y0 - 6 || y <= 120 || open) gn.classList.remove("away");
    gn.classList.toggle("lift", y > 8);
    y0 = y;
  }); }, { passive: true });
  gn.addEventListener("focusin", function(){ gn.classList.remove("away"); });
}

/* reading record: a guide counts as read once you are past the middle; links to read pages get a check */
var KEY = "atlas-read", read = store(KEY) || [];
if(!Array.isArray(read)) read = [];
if(/^\/machine-tools\/guide\/[^/]+\/$/.test(path) && read.indexOf(path) < 0){
  var mark = function(){ var h = d.documentElement.scrollHeight - innerHeight; if(h <= 0 || scrollY / h > .5){ removeEventListener("scroll", mark); if(read.indexOf(path) < 0){ read.push(path); store(KEY, read); } } };
  addEventListener("scroll", mark, { passive: true });
}
var links = [].filter.call(d.querySelectorAll(".list a.li, .hbgroups a, .hbfeat a, .lp-links a, .lpnav a"), function(a){ return read.indexOf(a.pathname) >= 0 && a.pathname !== path; });
if(links.length){
  links.forEach(function(a){ a.classList.add("seen"); a.setAttribute("aria-label", a.textContent.replace(/\s+/g, " ").trim() + "（読んだページ）"); });
  /* the learning path: a step whose pages are all read gets its number checked, one after another */
  var steps = d.querySelectorAll("ol.lp > li"), done = 0;
  steps.forEach(function(li){ var as = li.querySelectorAll(".lp-links a[href^='/machine-tools/guide/']"); if(as.length && [].every.call(as, function(a){ return a.classList.contains("seen"); })){ li.classList.add("done"); li.style.setProperty("--k", done++); } });
  var lp = d.querySelector("ol.lp");
  if(lp && steps.length){
    var p = d.createElement("p"); p.className = "lp-prog"; p.innerHTML = "<b>" + done + "</b> / " + steps.length + " ステップを読み終えました<i><i style=\"--w:" + (done / steps.length) + "\"></i></i>";
    lp.parentNode.insertBefore(p, lp);
  }
  if("IntersectionObserver" in window && !RM){
    var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add("pop"); io.unobserve(e.target); } }); }, { threshold: .4 });
    var k = 0; links.forEach(function(a){ a.style.setProperty("--ck", (k++ % 8)); io.observe(a); });
  } else links.forEach(function(a){ a.classList.add("pop"); });
}

/* search boxes show what you can type, one example at a time, until you click in */
var EX = { sq: ["チャタリング", "HSK", "クランクシャフト", "焼ばめ", "ボールねじ", "タクトタイム", "研削焼け"], gq: ["びびり", "ATC", "コレット", "ISO 230-2", "可動率", "クーラント"], q: ["歯車", "ホブ盤", "HSK", "シリンダブロック", "5軸"] };
Object.keys(EX).forEach(function(id){
  var inp = d.getElementById(id); if(!inp) return;
  var base = inp.getAttribute("placeholder") || "", words = EX[id];
  if(RM){ inp.setAttribute("placeholder", "例：" + words[0]); return; }
  var w = 0, c = 0, dir = 1, t = 0, seen = true;
  if("IntersectionObserver" in window) new IntersectionObserver(function(es){ seen = es[0].isIntersecting; }).observe(inp);
  function tick(){
    if(d.activeElement === inp || inp.value || !seen || d.hidden){ inp.setAttribute("placeholder", base); t = setTimeout(tick, 1200); return; }
    var word = words[w]; c += dir;
    inp.setAttribute("placeholder", "例：" + word.slice(0, c) + (dir > 0 && c < word.length ? "｜" : ""));
    if(dir > 0 && c >= word.length){ dir = -1; t = setTimeout(tick, 1800); return; }
    if(dir < 0 && c <= 0){ dir = 1; w = (w + 1) % words.length; t = setTimeout(tick, 400); return; }
    t = setTimeout(tick, dir > 0 ? 110 : 45);
  }
  t = setTimeout(tick, 1500);
  inp.addEventListener("focus", function(){ inp.setAttribute("placeholder", base); });
});

/* the page title rises in, a character at a time (inner pages, once) */
var h1 = d.querySelector("main h1");
if(h1 && !RM && !d.querySelector(".home") && h1.getBoundingClientRect().top < innerHeight && !h1.closest("[data-motion=off]")){
  var text = h1.textContent.replace(/\s+/g, " ").trim(), n = 0, step = Math.min(28, 520 / Math.max(1, text.length));
  var walker = d.createTreeWalker(h1, NodeFilter.SHOW_TEXT), nodes = [];
  while(walker.nextNode()) nodes.push(walker.currentNode);
  nodes.forEach(function(tn){
    var f = d.createDocumentFragment();
    Array.from(tn.nodeValue).forEach(function(ch){ if(/\s/.test(ch)){ f.appendChild(d.createTextNode(ch)); return; } var sp = d.createElement("span"); sp.className = "ch"; sp.textContent = ch; sp.style.animationDelay = Math.round(n++ * step) + "ms"; f.appendChild(sp); });
    tn.parentNode.replaceChild(f, tn);
  });
  h1.setAttribute("aria-label", text); h1.classList.add("split");
  h1.querySelectorAll(".ch").forEach(function(c){ c.setAttribute("aria-hidden", "true"); });
}
})();

/* ---------- machine selection navigator: <div class="lab selnav"> with its data in <script class="selnav-data"> ----------
   From the work (material, shape, operations, size, tolerance, roughness, quantity, product mix) it builds the process
   route with the machine types, the spec ranges to ask for, the number of machines from the takt time, ways to automate,
   what to check, related guides and parts of this atlas. Rules are rough guides; the page says so. */
(function(){
"use strict";
var d = document, box = d.querySelector(".selnav"); if(!box) return;
var src = box.querySelector(".selnav-data"), D; try { D = JSON.parse(src.textContent); } catch(e){ return; }
var G = "/machine-tools/guide/", AU = "/machine-tools/automation/", PI = Math.PI;
function n0(x){ return isFinite(x) ? Math.round(x).toLocaleString("ja-JP") : "—"; }
function n1(x){ return isFinite(x) ? x.toLocaleString("ja-JP", { maximumFractionDigits: 1 }) : "—"; }
function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
function a(u, t){ return '<a href="' + u + '">' + t + "</a>"; }
function M(k){ return a(D.mach[k][1], D.mach[k][0]); }
function el(t, c, h){ var e = d.createElement(t); if(c) e.className = c; if(h != null) e.innerHTML = h; return e; }

/* ---- inputs ---- */
var TOL = [[0.1, "±0.1mm 以上（緩い）"], [0.05, "±0.05mm（一般）"], [0.02, "±0.02mm"], [0.01, "±0.01mm（IT7前後）"], [0.005, "±0.005mm（IT6前後）"], [0.002, "±0.002mm 以下"]];
var RA = [[6.3, "Ra 6.3"], [3.2, "Ra 3.2"], [1.6, "Ra 1.6"], [0.8, "Ra 0.8"], [0.4, "Ra 0.4"], [0.2, "Ra 0.2"], [0.1, "Ra 0.1 以下"]];
var MIX = [["few", "1〜3品種"], ["mid", "数〜数十品種"], ["many", "多品種（毎日段取り）"]];
var v = { mat: "steel", shape: "shaft", ops: {}, D: 40, L: 200, H: 40, ID: 0, xd: 0, tol: 0.01, ra: 1.6, qty: 1000, mix: "mid", hrs: 16, days: 20, ct: 0, lot: 0, plt: 0 };
D.shapes.shaft.ops.forEach(function(o){ v.ops[o] = 1; });
var form = el("form", "sn-form"); form.setAttribute("onsubmit", "return false");
function fs(title){ var f = el("fieldset", "sn-fs"); f.appendChild(el("legend", "", title)); form.appendChild(f); return f; }
var sels = {};
function sel(f, key, label, opts){ var lb = el("label"), s = d.createElement("select"); sels[key] = s; lb.appendChild(el("span", "", label));
  opts.forEach(function(o){ var op = d.createElement("option"); op.value = o[0]; op.textContent = o[1]; s.appendChild(op); }); s.value = v[key];
  s.addEventListener("change", function(){ v[key] = isNaN(+s.value) ? s.value : +s.value; if(key === "shape") setOps(); run(); }); lb.appendChild(s); f.appendChild(lb); return s; }
var nums = {};
function num(f, key, label, step){ var lb = el("label"), i = d.createElement("input"); lb.appendChild(el("span", "", label)); i.type = "number"; i.inputMode = "decimal"; i.min = 0; i.step = step; i.value = v[key];
  i.addEventListener("input", function(){ var x = parseFloat(i.value); if(isFinite(x) && x >= 0){ v[key] = x; i.removeAttribute("aria-invalid"); run(); } else i.setAttribute("aria-invalid", "true"); });
  nums[key] = i; lb.appendChild(i); f.appendChild(lb); return i; }
var f0 = fs("0 図面の条件を貼り付ける（任意）"), ft = d.createElement("textarea"), fb = el("button", "sn-read", "読み取る"), fr = el("div", "sn-read-out");
ft.className = "sn-free"; ft.rows = 4; ft.setAttribute("aria-label", "図面の条件（材料・寸法・公差・めっき・数量）");
ft.placeholder = "例：S45C　外径φ32（+0/-0.1）　内径φ18（±0.05）貫通　L55（±0.1）　横穴φ8　亜鉛めっき8μ　500～8,000/L";
fb.type = "button"; fr.setAttribute("aria-live", "polite"); f0.appendChild(ft); f0.appendChild(fb); f0.appendChild(fr);
var f1 = fs("1 ワーク");
var sMat = sel(f1, "mat", "材料", Object.keys(D.mats).map(function(k){ return [k, D.mats[k].name]; }));
var sShape = sel(f1, "shape", "形", Object.keys(D.shapes).map(function(k){ return [k, D.shapes[k].name]; }));
var f2 = fs("2 加工すること（複数）"), chips = el("div", "sn-chips"), chipB = {};
D.ops.forEach(function(o){ var b = el("button", "sn-chip", esc(o[1])); b.type = "button"; b.setAttribute("aria-pressed", v.ops[o[0]] ? "true" : "false");
  b.addEventListener("click", function(){ if(v.ops[o[0]]) delete v.ops[o[0]]; else v.ops[o[0]] = 1; b.setAttribute("aria-pressed", v.ops[o[0]] ? "true" : "false"); run(); });
  chipB[o[0]] = b; chips.appendChild(b); });
f2.appendChild(chips);
function setOps(){ v.ops = {}; D.shapes[v.shape].ops.forEach(function(o){ v.ops[o] = 1; }); for(var k in chipB) chipB[k].setAttribute("aria-pressed", v.ops[k] ? "true" : "false"); }
var f3 = fs("3 大きさ（mm）");
num(f3, "D", "外径（角物・板は幅）", 1); num(f3, "L", "長さ", 1); num(f3, "H", "高さ（板は板厚）", 1); num(f3, "ID", "内径（中空なら。無垢は0）", 0.1); num(f3, "xd", "横穴の径（なければ0）", 0.1);
var f4 = fs("4 精度");
sel(f4, "tol", "いちばん厳しい公差", TOL); sel(f4, "ra", "いちばん細かい粗さ", RA);
var f5 = fs("5 数量");
num(f5, "qty", "月産（個）", 10); sel(f5, "mix", "同じ設備で流す品種", MIX); num(f5, "hrs", "1日の稼働（時間）", 1); num(f5, "days", "月の稼働日", 1); num(f5, "ct", "いちばん長い工程の1個の時間（分、分かれば）", 0.5); num(f5, "lot", "1ロットの数（分かれば）", 10);
var out = el("div", "sn-out"); out.setAttribute("aria-live", "polite");
box.appendChild(form); box.appendChild(out);

/* ---- rules ---- */
var CHUCK = [[100, "6インチ"], [160, "8インチ"], [210, "10インチ"], [300, "12インチ"], [400, "15インチ"]];
function chuck(x){ for(var i = 0; i < CHUCK.length; i++) if(x <= CHUCK[i][0]) return CHUCK[i][1]; return "18インチ以上（立形旋盤も比べる）"; }
function pallet(x){ var P = [400, 500, 630, 800, 1000, 1250]; for(var i = 0; i < P.length; i++) if(x <= P[i]) return P[i] + "mm 角"; return "1250mm 角を超える（門形・横中ぐりも比べる）"; }
var NONMAG = { al: 1, cu: 1, ti: 1, resin: 1, sus: 1 };
function plan(){
  var o = v.ops, m = D.mats[v.mat], R = [], hard = v.mat === "hard", round = /^(shaft|disk|small|gear|pipe)$/.test(v.shape), sheet = v.shape === "sheet";
  var Dm = Math.max(v.D, 1), L = Math.max(v.L, 1), H = Math.max(v.H, 0.1), W = Dm;
  var hollow = round && v.ID > 0 && v.ID < Dm, wall = hollow ? (Dm - v.ID) / 2 : Dm / 2, thin = hollow && (wall < 2 || wall / Dm < 0.05);
  var pipe = round && (v.shape === "pipe" || (hollow && v.ID / Dm >= 0.6)), xh = round && (o.xhole || v.xd > 0), xd = v.xd;
  var fine = v.tol <= 0.005 || v.ra <= 0.4, mid = v.tol <= 0.01 || v.ra <= 0.8, hardTurn = hard && round && v.tol >= 0.01 && v.ra >= 0.8;
  var mass = (round ? PI / 4 * (Dm * Dm - (hollow ? v.ID * v.ID : 0)) * L : L * W * H) * m.rho * 1e-6;
  var many = v.mix === "many", few = v.mix === "few", q = v.qty;
  var avail = v.hrs * v.days * 60 * 0.85, limit = q > 0 ? avail / q : Infinity;
  function step(p, k, alt, note){ R.push({ p: p, k: k, alt: alt || [], note: note || "" }); }
  /* material */
  if(pipe) step("素材（管材）", null, [], (hollow ? "肉厚 " + n1(wall) + "mm の筒。棒から削り出すと素材の約 " + n0((1 - (Dm * Dm - v.ID * v.ID) / (Dm * Dm)) * 100) + "% が切りくずになるので、" : "") +
    (v.mat === "brass" || v.mat === "cu" ? "黄銅・銅の管（継目無管など）" : "この材料の管") + "から作る。管の外径・内径の公差（引抜きの精度）が図面に入るかを素材の会社に確かめ、入れば内径は削らずに済む。管材もバーフィーダで送れる（" + a("/methods/material-preparation/", "素材の準備") + "）。");
  else if(sheet) step("材料", null, [], "定尺の板（" + (L <= 2500 && W <= 1250 ? "4×8（1250×2500mm）" : L <= 3050 && W <= 1525 ? "5×10（1525×3050mm）" : "大判（6m 以上）") + "）から切る。");
  else step("素材", null, [], (round ? (Dm <= 65 ? "φ" + n0(Dm) + " 前後の棒材から（バーフィーダで連続加工しやすい太さ）" : "棒材の切断、または鍛造・鋳造の素材") : (v.mat === "ci" ? "鋳物の素材" : "板・角材を切断、または鋳造・鍛造の素材")) +
    "。削る量を減らすほど、加工時間と工具の費用が下がる（" + a("/methods/material-preparation/", "素材の準備") + "）。");
  var prism = null, turn = null;
  /* turning */
  if(round){
    var swissOK = Dm <= 32 && (v.shape === "small" || L >= 3 * Dm), needMill = o.mill || o.multi || xh;   /* axial holes are drilled on the lathe */
    if(xh && Dm < 500 && !(swissOK && q >= 300) && !(q <= 100 && many)){ turn = "latheMY"; step(pipe ? "旋削・横穴（管材から、1回の段取りで）" : "旋削・横穴（1回の段取りで）", "latheMY", ["turnmill", "lathe"],
      "外径・端面・面取り・横穴・突切り・背面までを1台で終える。横穴は回転工具で開け、第2主軸が部品をつかんでから突切る。" + (q >= 10000 && few ? "品種が1つで月1万個を超えるなら、旋盤で筒を作り、横穴は多数個取りの治具を載せたマシニングセンタ・専用の穴あけ機・プレスの穴抜き（芯金を入れて抜く）に分けるラインも比べる。" : "")); }
    else if(Dm >= 500 && L <= 0.8 * Dm){ turn = "vtl"; step("旋削", "vtl", ["lathe"], "外径が大きく短い重いワークは、テーブルに寝かせて回す立形旋盤が安定する。" + (needMill ? "穴・溝はミーリング付きの立形旋盤か、マシニングセンタで。" : "")); if(needMill) prism = "vmc"; }
    else if(swissOK && q >= 300){ turn = "swiss"; step("旋削（棒材から）", "swiss", ["lathe"], "細長い小物は、ガイドブッシュのすぐ近くで削る主軸移動形がたわまない。背面とクロスの工具で穴・溝まで1台で終える。"); }
    else if(needMill && (q <= 1000 || many)){ turn = "turnmill"; step("旋削＋フライス・穴（1回の段取りで）", "turnmill", ["lathe", "vmc"], "品種が多く数量が少ないので、旋削の後の穴・溝・平面まで1台で終える（段取りと移し替えの誤差が減る）。数量が増えたら旋盤とマシニングセンタに分けると、1台が止まっても流れる。"); }
    else { turn = "lathe"; step("旋削", "lathe", swissOK ? ["swiss"] : needMill ? ["turnmill"] : [], (L / Dm > 10 ? "長さが径の10倍を超えるので、心押台に加えて振れ止めを使う。" : L / Dm > 4 ? "長さが径の4倍を超えるので、心押台で支える。" : "") + (hard ? "焼入れの前に削り、研削・仕上げの取り代（直径で0.1〜0.3mm が目安）を残す。" : "")); if(needMill) prism = q >= 3000 && few ? "hmc" : "vmc"; }
  }
  if(round && turn && R.length){ var TS = R[R.length - 1];
    if(xh) TS.note += (xd > 0 ? "横穴 φ" + n1(xd) + (xd > 13 || xd > 0.3 * Dm ? " は大きいので、同じ径のドリルより、小さめのエンドミルを Y軸・Z軸の円弧補間で回して抜くほうが、ばりと変形が小さい（Y軸のストロークは穴の半径 " + n1(xd / 2) + "mm より大きく）。" : " はドリルで開け、C軸で向きを割り出す。") : "横穴は回転工具で開け、C軸で向きを割り出す。") +
      (hollow ? "筒の内側に出るばりは見えにくく取りにくいので、工具の抜け方で小さくし、残りはバレル・ブラシで取る。" : "");
    if(thin) TS.note += "肉厚 " + n1(wall) + "mm の薄肉。3つ爪で強くつかむと楕円・三角形にゆがむので、コレットか全周で当たる生爪で、低い圧力でつかむ。外径と内径は同じつかみで仕上げる。";
    if(v.mat === "brass") TS.note += "C2700 などの鉛の少ない黄銅は、快削黄銅より切りくずが長くつながる。チップブレーカと高圧クーラントで切りくずを切る。";
  }
  /* prismatic */
  if(!round && !sheet){
    var big = Math.max(L, W) > 1300 || H > 800;
    if(big) prism = "dcmc";
    else if(v.shape === "complex" || o.surf3d) prism = "5ax";
    else if(o.multi) prism = q >= 1000 && !many ? "hmc" : "5ax";
    else prism = q >= 3000 && few ? "hmc" : "vmc";
  }
  if(prism){
    var pn = { vmc: "平面と穴を、1〜2回の段取りで削る。", hmc: "パレットの上に多面の治具（トゥームストーン）を立て、4面を1回で削る。切りくずが下に落ち、段取りは機械の外でできる。", "5ax": "斜めの面と穴、曲面を、1回の段取りで削る（3＋2軸の割出しか同時5軸）。", dcmc: "長さ・幅の大きいワークは、門の下でテーブルが動く門形で削る。" }[prism];
    var alt = { vmc: ["hmc", "5ax"], hmc: ["5ax", "vmc"], "5ax": ["hmc", "vmc"], dcmc: [] }[prism].slice();
    if(q >= 10000 && few && prism !== "dcmc") alt.unshift("transfer");
    step(round ? "フライス・穴あけ" : "フライス・穴あけ（荒→仕上げ）", prism, alt, pn + (hard && !round ? "焼入れ後に削るなら、高硬度用の工具で仕上げ代だけを削る。" : "") + (q >= 10000 && few && prism !== "dcmc" ? "月1万個を超え、品種がほぼ変わらないなら、専用のトランスファーマシンも比べる。" : ""));
  }
  /* gears */
  if(v.shape === "gear" || o.gearcut) step("歯切り", "hob", ["skiv"], "外歯はホブ盤。内歯や段のすぐ近くの歯は、工具の逃げが少なくて済むスカイビングかギヤシェーパで。" + (q >= 3000 ? "量産は自動ローダ付きで、歯切りの後に面取り（チャンファリング）まで流す。" : ""));
  /* sheet */
  if(sheet || o.cut){
    var k = { sus: 1.3, al: 1.6, cu: 2, ti: 1.3 }[v.mat] || 1, t = H * k;
    var pw = t <= 6 ? "2〜3kW" : t <= 12 ? "4〜6kW" : t <= 20 ? "6〜12kW" : "12kW を超える（プラズマ・ガス切断も比べる）";
    step("外形を切る", "laser", [], "板厚 " + n1(H) + "mm の" + (v.mat === "steel" || v.mat === "hard" ? "軟鋼" : "この材料") + "なら、発振器の出力 " + pw + " が目安。" + (v.mat === "al" || v.mat === "cu" ? "アルミ・銅は光を反射しやすいので、ファイバーレーザで出力に余裕を見る。" : "") + "曲げがあれば " + a(G + "bending/", "プレスブレーキ") + "、量産の打抜きは " + a(G + "press-machines/", "プレス") + " で。");
  }
  /* heat treatment */
  if(hard) step("熱処理（焼入れ）", null, [], "浸炭焼入れ・高周波焼入れなど。焼入れで寸法が変わり（ひずみ）、硬くなるので、精度の要る所は焼入れの後に研削で仕上げる（" + a("/methods/heat-treatment/", "熱処理") + "）。");
  /* finishing */
  if(round){
    if(hardTurn && !o.og) step("焼入れ後の仕上げ旋削", "lathe", ["cyl"], "公差 ±" + v.tol + "mm・Ra " + v.ra + " なら、CBN の工具による焼入れ後の旋削で研削を省けることがある（剛性の高い旋盤と、白層・粗さの確認が要る）。");
    else if(o.og || (v.shape !== "gear" && (fine || hard))){
      var cl = (v.shape === "small" || v.shape === "shaft") && q >= 2000 && !many;
      step("外径の研削", cl ? "cl" : "cyl", [cl ? "cyl" : "cl"], cl ? "段の少ない軸を大量に研ぐなら、センタ穴が要らず速いセンタレス研削。段や端面もあれば円筒研削。" : "外径と端面を、センタで支えて研ぐ。" + (v.tol <= 0.002 ? "±0.002mm 以下は、恒温の環境と機上の定寸装置が前提になる。" : ""));
    }
    if(o.ig || ((v.shape === "disk" || v.shape === "gear") && o.hole && (fine || hard))) step("内径の研削", "int", [], "穴の真円度・円筒度と、端面との直角を1回のつかみで仕上げる。" + (v.shape === "gear" ? "歯車は歯面を基準に穴を研ぐことが多い。" : ""));
  }
  if(v.shape === "gear" || o.gearcut){ if(hard || fine) step("歯車の研削", "gg", [], "焼入れのひずみを取り、歯形・歯すじを整える。騒音の要る歯車は歯面の修整（クラウニングなど）も。"); }
  if(!round && !sheet && (o.sg || fine)) step("平面の研削", "surf", [], NONMAG[v.mat] ? "この材料は磁気チャックが効かないので、治具か真空チャックで固定する。" : "磁気チャックに載せ、平面度と平行度を出す。");
  if(o.edm || (hard && v.shape === "complex")) step("放電加工", "edm", [], "焼入れ後の細かい形・小さな角R・深いスリットは、工具の届かない所を放電で。ワイヤは抜けた形、形彫りは止まりの形。");
  if(xh || o.plate) step("ばり取り・洗浄", null, [], (xh ? "横穴のばりを取る（バレル・ブラシ・高圧水）。" : "") + (o.plate ? "めっきの前に、切削油と切りくずを残さず落とす。めっきは下地のばり・打痕・削り目を隠さないので、部品どうしが当たらない箱で運ぶ。" : ""));
  if(o.plate) step("めっき・表面処理（外注）", null, [], (v.plt > 0 ? "めっきの厚さ " + n1(v.plt) + "μm なら、外径は直径で約 " + (2 * v.plt / 1000).toFixed(3) + "mm 太り、穴は細くなる。" : "めっきの厚さの分だけ寸法が変わる（片側 t なら直径で 2t）。") +
    "図面の寸法がめっきの前か後かを決め、削る寸法を決める。穴の内側は電流が届きにくく、めっきが薄くつく。（" + a("/methods/surface-treatment/", "表面処理") + "）");
  step("測定", null, [], (fine ? "μm の測定は恒温室で、三次元測定機・真円度測定機・粗さ計を使う。" : "三次元測定機・ゲージ・粗さ計で測る。") + (thin ? "薄肉は楕円になりやすく、2点の測定（ノギス・マイクロメータ）と、全周で当たるゲージでは値が変わる。どちらで合否を決めるかを先に決める。" : "") + (q >= 1000 && mid ? "量産で公差が厳しいなら、機上・工程内の自動計測でフィードバックする。" : "") + "（" + a("/methods/inspection/", "検査") + "）");
  return { hollow: hollow, thin: thin, pipe: pipe, wall: wall, xh: xh, R: R, round: round, sheet: sheet, hard: hard, fine: fine, mid: mid, mass: mass, limit: limit, avail: avail, Dm: Dm, L: L, H: round ? Dm : H, W: W, m: m };
}
function specs(k, P){
  var Dm = P.Dm, L = P.L, H = P.H, W = P.W, s = [], rpm = 1000 * P.m.vc / (PI * Dm), mass = P.mass;
  if(k === "lathe" || k === "turnmill" || k === "latheMY"){
    s.push(["最大加工径（振り）", "φ" + n0(Math.ceil(Dm * 1.1)) + " 以上"]); s.push(["最大加工長さ", n0(L + 50) + "mm 以上（つかむ部分を含めて）"]);
    s.push(["チャック", P.thin || P.pipe ? (Dm <= 65 ? "コレットチャック（φ" + n1(Dm) + "）。薄肉なので低い圧力で全周をつかむ" : "全周で当たる生爪（成形した爪）を、低い圧力で") : chuck(Dm) + "（外径でつかむ場合）"]); s.push(["主軸回転数", "外径で約 " + n0(rpm) + " min⁻¹。小さい径の仕上げでは、もっと高い回転が要る"]);
    if(Dm <= 65) s.push(["主軸の貫通穴", "φ" + n0(Dm + 1) + " 以上（" + (P.pipe ? "管材" : "棒材") + "を通すなら）"]);
    if(L / Dm > 4) s.push(["支え", L / Dm > 10 ? "心押台＋振れ止め" : "心押台"]);
    if(k === "latheMY"){ s.push(["Y軸のストローク", "±" + n0(Math.max(v.xd > 0 ? v.xd / 2 + 5 : 0, 25)) + "mm 以上" + (v.xd > 0 ? "（横穴 φ" + n1(v.xd) + " を円弧補間で削る分）" : "")]);
      s.push(["回転工具", "横穴・溝の工具の本数と、回転数・トルク"]); s.push(["第2主軸", "突切る前に部品をつかみ、背面の面取り・ばり取りまで"]); }
    if(k === "turnmill") s.push(["工具主軸とY軸", "穴・溝の位置に届く Y軸のストローク（±" + n0(Dm / 2) + "mm 程度）と、工具主軸の回転数・トルク"]);
  }
  if(k === "swiss"){ s.push(["最大加工径", "φ" + n0(Math.ceil(Dm)) + " 以上（棒材の径）"]); s.push(["主軸回転数", "約 " + n0(rpm) + " min⁻¹ 以上（小径ほど高回転）"]); s.push(["背面・クロスの工具", "穴・溝の数だけ"]); }
  if(k === "vtl"){ s.push(["テーブル径・振り", "φ" + n0(Math.ceil(Dm * 1.05)) + " 以上"]); s.push(["加工高さ", n0(L + 100) + "mm 以上"]); s.push(["テーブルの積載", n0(Math.ceil(mass * 1.5)) + "kg 以上（治具を含む目安）"]); }
  if(k === "vmc"){ s.push(["ストローク X × Y", n0(L + 100) + " × " + n0(W + 100) + "mm 以上"]); s.push(["主軸端〜テーブル", n0(H + 350) + "mm 以上（工具・ホルダ・治具の分）"]);
    s.push(["テーブルの積載", n0(Math.ceil(mass * 1.5 + 20)) + "kg 以上"]); s.push(["主軸のテーパ", P.m === D.mats.al && Math.max(L, W) <= 400 ? "BT30 クラスも候補（アルミの小物）" : P.m === D.mats.ti || Math.max(L, W) > 1000 ? "BT50 クラス（重切削）" : "BT40 クラス"]); }
  if(k === "hmc"){ s.push(["パレットの大きさ", pallet(Math.max(L, W))]); s.push(["最大ワーク振り", "φ" + n0(Math.ceil(Math.sqrt(L * L + W * W))) + " 以上（パレットが回るため。治具を立てるならさらに）"]); s.push(["最大ワーク高さ", n0(H + 100) + "mm 以上"]); s.push(["パレットの積載", n0(Math.ceil(mass * 1.5 + 50)) + "kg 以上（治具を含む）"]); }
  if(k === "5ax"){ s.push(["テーブル径", "φ" + n0(Math.max(L, W)) + " 以上"]); s.push(["最大ワーク振り", "φ" + n0(Math.ceil(Math.sqrt(L * L + W * W))) + " 以上"]); s.push(["最大ワーク高さ", n0(H + 50) + "mm 以上"]);
    s.push(["テーブルの積載", n0(Math.ceil(mass * 1.3 + 10)) + "kg 以上" + (mass > 300 ? "（重いので、主軸頭が傾く形も比べる）" : "")]); }
  if(k === "dcmc"){ s.push(["門の幅（柱の間）", n0(W + 300) + "mm 以上"]); s.push(["X軸のストローク", n0(L + 200) + "mm 以上"]); s.push(["加工高さ", n0(H + 400) + "mm 以上"]); }
  if(k === "cyl"){ s.push(["振り", "φ" + n0(Math.ceil(Dm * 1.1)) + " 以上"]); s.push(["センタ間距離", n0(L + 50) + "mm 以上"]); s.push(["定寸装置", P.fine ? "要る" : "量産なら要る"]); }
  if(k === "cl"){ s.push(["研削径の範囲", "φ" + n1(Dm) + " が入る"]); s.push(["研削の方法", "段がなければ通し送り、段があれば送り込み"]); }
  if(k === "int"){ s.push(["研ぐ穴", "穴の径と深さ。深さが径の3倍を超えるとクイルが細くなり、たわむ"]); s.push(["チャックに入る外径", "φ" + n0(Dm) + " 以上"]); }
  if(k === "surf"){ s.push(["テーブル（チャック）", n0(L) + " × " + n0(W) + "mm 以上"]); s.push(["固定", NONMAG[v.mat] ? "治具・真空チャック（磁気が効かない）" : "磁気チャック"]); }
  if(k === "hob" || k === "skiv" || k === "gg"){ s.push(["歯車の外径", "φ" + n0(Dm) + " 以上が入る"]); s.push(["モジュール・ねじれ角", "図面の最大値が入るか"]); if(k === "gg") s.push(["精度等級", "図面の等級（JIS B 1702・ISO 1328）と、歯面の修整"]); }
  if(k === "edm"){ s.push(["ワークの大きさ", n0(L) + " × " + n0(W) + " × " + n0(H) + "mm が載る"]); s.push(["板厚・テーパ", "ワイヤなら板厚とテーパの角度"]); }
  if(k === "laser"){ s.push(["板の大きさ", L <= 2500 && W <= 1250 ? "4×8（1250×2500mm）" : L <= 3050 && W <= 1525 ? "5×10（1525×3050mm）" : "大判（6m 以上）"]); s.push(["板厚", n1(H) + "mm を切れる出力"]); }
  return s;
}
function hints(P, keys){
  var h = [], q = v.qty, lim = P.limit, has = function(k){ return keys.indexOf(k) >= 0; }, many = v.mix === "many";
  if(P.round && P.Dm <= 65 && (has("lathe") || has("swiss") || has("turnmill") || has("latheMY")) && q >= 200) h.push([(P.pipe ? "バーフィーダで管材を送り" : "バーフィーダで棒材を送り") + "、無人で続けて削る", AU + "bar-feeder/"]);
  if(P.round && q >= 2000 && !many && (has("lathe") || has("cyl") || has("hob"))) h.push(["ガントリーローダで、旋盤・研削盤・歯切り盤の間をつなぐ", AU + "gantry-loader/"]);
  if(q >= 300 && (has("vmc") || has("5ax") || has("turnmill") || (has("lathe") && P.Dm > 65))) h.push(["ロボットでワークを付け外しする（品種が多ければ、カメラとハンドの交換）", AU + "robot-loading/"]);
  if(has("hmc") || (has("5ax") && q >= 100)) h.push(["パレットチェンジャ・パレットの棚で、夜間も段取り済みのワークを回す", AU + "pallet-changer/"]);
  if(many && (has("hmc") || has("5ax") || has("vmc"))) h.push(["多品種なら、複数台とパレットの棚を1つの制御でまとめる FMS", AU + "fms-cell/"]);
  if((has("vmc") || has("5ax") || has("hmc")) && q >= 20) h.push(["1つの治具に多数個を並べ（多数個取り）、夜の無人運転で数を稼ぐ", G + "five-axis-utilization/"]);
  if(P.mid && q >= 1000) h.push(["工程内・機上の自動計測で寸法を測り、補正を返す", AU + "in-process-gauging/"]);
  if(q >= 500 && /steel|sus|al|ti|brass/.test(v.mat)) h.push(["長い切りくずが出る材料なので、チップコンベヤで無人運転中の切りくずを出す", AU + "chip-conveyor/"]);
  if(lim < 1) h.push(["1個あたり1分を切る。専用機・トランスファーマシンで工程を細かく分けたラインを考える", D.mach.transfer[1]]);
  if(v.lot > 0 && v.ct > 0) h.push(["1ロット " + n0(v.lot) + " 個なら、段取り1時間は1個あたり " + n1(3600 / v.lot) + " 秒（加工 " + n1(v.ct * 60) + " 秒に対して " + n0(60 / v.lot / v.ct * 100) + "%）。" + (60 / v.lot / v.ct > 0.1 ? "段取りを縮める（コレット・爪の交換、プログラムの呼び出し）" : "段取りより、無人で続けて流す時間を延ばす"), G + "setup-reduction/"]);
  else if(v.lot > 0 && v.lot < 1000) h.push(["1ロット " + n0(v.lot) + " 個と少ないロットがあるなら、段取り1時間でも1個あたり " + n1(3600 / v.lot) + " 秒。段取りを縮める（コレット・爪の交換、プログラムの呼び出し）", G + "setup-reduction/"]);
  if(many || q < 50) h.push(["品種が多い・数が少ないなら、自動化より先に段取り時間を縮める", G + "setup-reduction/"]);
  if(v.hrs >= 20) h.push(["無人運転が長いなら、工具寿命の管理・熱変位の補正・保全を先に決める", G + "unattended-maintenance/"]);
  h.push(["投資の回収年数と1個あたりの設備費を計算する", G + "automation-planning/"]);
  return h;
}
function guides(P, keys){
  var g = P.m.pages.slice(), has = function(k){ return keys.indexOf(k) >= 0; };
  if(v.tol <= 0.01) g.push([G + "fits-tolerances/", "はめあいと寸法公差"]);
  if(v.ra <= 0.8) g.push([G + "surface-roughness/", "表面粗さ"]);
  if(has("cyl") || has("cl") || has("int") || has("surf") || has("gg")) g.push([G + "grinding-conditions/", "研削条件"]);
  if(has("5ax")) g.push([G + "3-axis-vs-5-axis/", "3軸と5軸の違い"]);
  if(has("turnmill") || has("latheMY")) g.push([G + "lathe-vs-machining-center/", "旋盤とマシニングセンタの違い"]);
  if(P.thin || P.pipe) g.push([G + "workholding/", "ワークの保持"]);
  if(v.ops.plate) g.push(["/methods/surface-treatment/", "表面処理"]);
  if(has("hmc") || has("vmc")) g.push([G + "vertical-vs-horizontal-mc/", "立形と横形の違い"]);
  g.push([G + "cutting-conditions/", "切削条件"]); g.push([G + "line-planning/", "ラインの計画とタクト"]);
  return g;
}
function parts(P, keys){
  var re = new RegExp(P.m.kw || "^$"), list = [];
  D.parts.forEach(function(p){ var s = 0; p[3].forEach(function(k){ if(keys.indexOf(k) >= 0) s += 2; }); if(s && re.test(p[2])) s += 3; if(s >= 4) list.push([s, p]); });
  list.sort(function(x, y){ return y[0] - x[0] || x[1][0].localeCompare(y[1][0], "ja"); });
  return list.slice(0, 6).map(function(x){ return x[1]; });
}

/* ---- output ---- */
function run(){
  var P = plan(), keys = [];
  P.R.forEach(function(r){ if(r.k && keys.indexOf(r.k) < 0) keys.push(r.k); });
  var h = '<h3 class="sn-h">工程の流れと機種の候補</h3><ol class="sn-route">';
  P.R.forEach(function(r){ h += "<li" + (r.k ? "" : ' class="sn-nm"') + '><span class="sn-p">' + r.p + "</span>" + (r.k ? '<b class="sn-m">' + M(r.k) + "</b>" : "") +
    (r.alt.length ? '<span class="sn-alt">ほかに：' + r.alt.map(M).join("、") + "</span>" : "") + (r.note ? '<p class="sn-n">' + r.note + "</p>" : "") + "</li>"; });
  h += "</ol>";
  /* takt */
  var lim = P.limit, units = v.ct > 0 && isFinite(lim) ? Math.ceil(v.ct / lim) : 0;
  h += '<h3 class="sn-h">数量から：1個あたりの時間と台数</h3><div class="sn-kpi">' +
    "<div><b>" + n1(lim) + "</b><span>1個あたりに使える時間（分）</span></div>" +
    "<div><b>" + n0(P.avail / 60) + "</b><span>1か月に使える時間（時間、可動率85%）</span></div>" +
    (v.ct > 0 ? "<div><b>" + n0(units) + "</b><span>いちばん長い工程に要る台数</span></div><div><b>" + n0(v.ct / (lim * units) * 100) + "</b><span>その工程の負荷（%）</span></div>" : "") + "</div>";
  h += '<p class="sn-n">' + (v.ct > 0 ? "1個 " + n1(v.ct) + " 分の工程は、" + n1(lim) + " 分ごとに1個を出すために " + n0(units) + " 台が要る。" + (v.ct / (lim * units) > 0.85 ? "負荷が85%を超えるので、段取りや故障で間に合わなくなる。1台を足すか、時間を縮める。" : "") :
    "各工程の1個の時間が " + n1(lim) + " 分を超えるなら、その工程の台数を増やすか、工程を分ける。") + "質量の目安 " + (P.mass < 1 ? n0(P.mass * 1000) + "g" : n1(P.mass) + "kg") + (P.hollow ? "（中空の筒として）" : "（中身の詰まった形として）") + "。</p>";
  /* specs */
  h += '<h3 class="sn-h">打ち合わせで求める仕様の範囲（目安）</h3><div class="sn-specs">';
  keys.forEach(function(k){ var s = specs(k, P); if(!s.length) return; h += '<div class="sn-spec"><h4>' + M(k) + "</h4><dl>" + s.map(function(r){ return "<dt>" + r[0] + "</dt><dd>" + r[1] + "</dd>"; }).join("") + "</dl></div>"; });
  h += "</div>";
  /* automation */
  h += '<h3 class="sn-h">自動化の考え方</h3><ul class="sn-list">' + hints(P, keys).map(function(x){ return "<li>" + a(x[1], x[0]) + "</li>"; }).join("") + "</ul>";
  /* checklist */
  var seen = {}, ck = [];
  keys.forEach(function(k){ (D.check[k] || []).forEach(function(c){ if(!seen[c[0]]){ seen[c[0]] = 1; ck.push([c, D.mach[k][0]]); } }); });
  h += '<h3 class="sn-h">打ち合わせで確かめること</h3><ul class="sn-check">' + ck.map(function(x){ return '<li><span class="sn-tag">' + x[1] + "</span>" + a(x[0][1], x[0][0]) + "</li>"; }).join("") +
    D.common.map(function(c){ return '<li><span class="sn-tag">共通</span>' + a(c[1], c[0]) + "</li>"; }).join("") + "</ul>";
  /* guides and parts */
  var gs = guides(P, keys), seenG = {};
  h += '<h3 class="sn-h">関連するガイド</h3><p class="sn-links">' + gs.filter(function(x){ if(seenG[x[0]]) return false; return seenG[x[0]] = 1; }).map(function(x){ return a(x[0], x[1]); }).join("") + "</p>";
  var ps = P.sheet ? [] : parts(P, keys);   /* the atlas has few sheet-metal parts; a laser mark alone is not "made the same way" */
  if(ps.length) h += '<h3 class="sn-h">この図鑑の、似たつくり方の部品</h3><p class="sn-links">' + ps.map(function(p){ return a(p[1], esc(p[0])); }).join("") + "</p>";
  h += '<p class="sn-foot">機種と仕様の範囲は一般的な考え方による目安。メーカーの仕様書・干渉の確認・試し加工で確かめる。</p>';
  out.innerHTML = h;
  if(touched) save();
}
/* ---- free text: paste the drawing's notes, the form is filled from what can be read; what was read is listed ---- */
function readText(raw){
  var t = String(raw).replace(/[！-～]/g, function(c){ return String.fromCharCode(c.charCodeAt(0) - 0xFEE0); })
    .replace(/[ΦΦø∅⌀]/g, "φ").replace(/[〜～∼]/g, "~").replace(/µ/g, "μ").replace(/[−–—](?=\s*\d)/g, "-").replace(/　/g, " ");
  var got = [], warn = [], n = function(x){ return parseFloat(String(x).replace(/,/g, "")); }, ops = {};
  t = t.replace(/(\d)\.0\.(\d)/g, function(m0, p1, p2){ warn.push("「" + m0 + "」は " + p1 + ".0" + p2 + " と読んだ"); return p1 + ".0" + p2; });
  /* material */
  var MAT = [["hard", /HRC\s*[4-6]\d|焼入|浸炭|SUJ\d|SKD\d|SKH\d/i], ["cu", /C36\d\d|C37\d\d|快削黄銅/i], ["brass", /C[1-7]\d{3}|黄銅|真鍮|銅|青銅/i], ["sus", /SUS\s*\d|ステンレス/i],
    ["ti", /Ti-?6|チタン|インコネル|ハステロイ/i], ["al", /A\d{4}|ADC\d|アルミ/i], ["ci", /FCD?\d|鋳鉄/i], ["resin", /POM|PEEK|PTFE|ナイロン|樹脂|ABS/i], ["steel", /S\d\dC|SCM\d|SCr\d|SNCM|SS\d{3}|SPCC|SPHC|S\d\dC|炭素鋼|鋼/i]];
  for(var i = 0; i < MAT.length; i++){ var mm = t.match(MAT[i][1]); if(mm){ v.mat = MAT[i][0]; got.push("材料：" + mm[0] + " → " + D.mats[v.mat].name); break; } }
  /* sizes */
  var m, Dv = 0, IDv = 0, Lv = 0, xdv = 0, box3 = t.match(/(\d+(?:\.\d+)?)\s*[x×*]\s*(\d+(?:\.\d+)?)\s*[x×*]\s*(\d+(?:\.\d+)?)/);
  if((m = t.match(/(?:外径|外\s*径|OD)\s*[:：]?\s*φ?\s*(\d+(?:\.\d+)?)/i))) Dv = n(m[1]);
  if((m = t.match(/(?:内径|内\s*径|ID|穴径)\s*[:：]?\s*φ?\s*(\d+(?:\.\d+)?)/i))) IDv = n(m[1]);
  if((m = t.match(/(?:クロス穴|横穴|直交穴|交差穴)\s*[:：]?\s*φ?\s*(\d+(?:\.\d+)?)/))) xdv = n(m[1]);
  if((m = t.match(/(?:全長|長さ|(?:^|[^A-Za-z/])L)[ \t]*[=:：]?[ \t]*(\d+(?:\.\d+)?)/))) Lv = n(m[1]);
  if(!Dv && !box3 && (m = t.match(/φ\s*(\d+(?:\.\d+)?)/))) Dv = n(m[1]);
  if(/クロス穴|横穴|直交穴|交差穴/.test(t)) ops.xhole = 1;
  if(/M\d+(?:\.\d+)?|タップ|ねじ穴|穴/.test(t.replace(/(?:内径|クロス穴|横穴|直交穴|交差穴)/g, ""))) ops.hole = 1;
  if(/キー溝|溝|二面幅|平面|ポケット|座ぐり/.test(t)) ops.mill = 1;
  if(/めっき|メッキ|鍍金|アルマイト|塗装|化成|黒染|パーカー|クロメート/.test(t)) ops.plate = 1;
  if(/研削|研磨/.test(t)) ops.og = 1;
  var shape = null;
  if(/歯車|歯数|モジュール/.test(t)) shape = "gear";
  else if(/板厚|板金|t\s*=\s*\d/.test(t) && !Dv) shape = "sheet";
  else if(Dv){ shape = IDv && IDv / Dv >= 0.6 ? "pipe" : Lv >= 3 * Dv ? "shaft" : Dv <= 32 ? "small" : "disk"; }
  else if(box3) shape = "block";
  if(shape){ v.shape = shape; v.ops = {}; D.shapes[shape].ops.forEach(function(o){ v.ops[o] = 1; }); got.push("形：" + D.shapes[shape].name); }
  if(Dv){ v.D = Dv; got.push("外径：φ" + Dv); }
  if(IDv && (!Dv || IDv < Dv)){ v.ID = IDv; got.push("内径：φ" + IDv + (Dv ? "（肉厚 " + n1((Dv - IDv) / 2) + "mm）" : "")); } else if(shape) v.ID = 0;
  if(Lv){ v.L = Lv; got.push("長さ：" + Lv + "mm"); }
  if(box3 && !Dv){ var bs = [n(box3[1]), n(box3[2]), n(box3[3])].sort(function(x, y){ return y - x; }); v.L = bs[0]; v.D = bs[1]; v.H = bs[2]; got.push("大きさ：" + bs.join(" × ") + "mm"); }
  if(xdv){ v.xd = xdv; got.push("横穴：φ" + xdv); } else if(shape) v.xd = 0;
  for(var k in ops) v.ops[k] = 1;
  var on = Object.keys(v.ops).map(function(k){ var f = D.ops.filter(function(o){ return o[0] === k; })[0]; return f ? f[1] : ""; }).filter(Boolean);
  if(on.length) got.push("加工：" + on.join("・"));
  /* tolerance: ±a and +a/-b (half the width); the tightest one */
  var tl = [], re = /±\s*(\d*\.?\d+)/g; while((m = re.exec(t))) tl.push(n(m[1]));
  re = /\+\s*(\d*\.?\d+)\s*\/?\s*-\s*(\d*\.?\d+)/g; while((m = re.exec(t))) tl.push((n(m[1]) + n(m[2])) / 2);
  tl = tl.filter(function(x){ return x > 0; });
  if(tl.length){ var tmin = Math.min.apply(null, tl), pick = TOL[TOL.length - 1][0];
    for(i = 0; i < TOL.length; i++) if(TOL[i][0] <= tmin + 1e-9){ pick = TOL[i][0]; break; }
    v.tol = pick; got.push("いちばん厳しい公差：±" + n1(tmin * 1000) / 1000 + "mm → 「" + TOL.filter(function(x){ return x[0] === pick; })[0][1] + "」"); }
  else if(shape){ v.tol = 0.1; warn.push("公差が読み取れなかったので「±0.1mm 以上」とした"); }
  if(!/Ra\s*\d/i.test(t) && shape){ v.ra = 3.2; warn.push("粗さの指定がないので Ra 3.2（一般の切削面）とした"); }
  if((m = t.match(/Ra\s*(\d*\.?\d+)/i))){ var r0 = n(m[1]), rp = RA[RA.length - 1][0]; for(i = 0; i < RA.length; i++) if(RA[i][0] <= r0 + 1e-9){ rp = RA[i][0]; break; } v.ra = rp; got.push("粗さ：Ra " + r0); }
  /* plating thickness: the μm written after Ni / Cr / めっき */
  if(ops.plate){ var pt = 0; re = /(?:Ni|ニッケル|Cr|クロム|Zn|亜鉛|Cu|銅|めっき|メッキ|鍍金|アルマイト)[^0-9μ]{0,12}(\d*\.?\d+)\s*μ/gi; while((m = re.exec(t))) pt += n(m[1]);
    v.plt = pt; got.push("めっき・表面処理" + (pt ? "：合計 約 " + n1(pt) + "μm" : "")); }
  /* quantity: monthly, and the lot size (300~40,000/L) */
  var lotM = t.match(/(\d[\d,]*)\s*個?\s*~\s*(\d[\d,]*)\s*個?\s*\/\s*(?:L|ロット|lot)(?![A-Za-z])/i) || t.match(/(?:ロット|lot)\s*[:：]?\s*(\d[\d,]*)(?:\s*~\s*(\d[\d,]*))?/i) || t.match(/(\d[\d,]*)\s*個?\s*\/\s*(?:L|ロット|lot)(?![A-Za-z])/i);
  var monM = t.match(/月産\s*[:：]?\s*(\d[\d,]*)(?:\s*~\s*(\d[\d,]*))?/) || t.match(/(\d[\d,]*)(?:\s*~\s*(\d[\d,]*))?\s*個?\s*\/\s*(?:月|M)(?![A-Za-z])/);
  if(lotM){ var l1 = n(lotM[1]), l2 = lotM[2] ? n(lotM[2]) : l1; v.lot = Math.min(l1, l2); got.push("ロット：" + n0(l1) + (l2 !== l1 ? "〜" + n0(l2) : "") + " 個"); }
  if(monM){ v.qty = n(monM[2] || monM[1]); got.push("月産：" + n0(v.qty) + " 個"); }
  else if(lotM){ v.qty = Math.max(n(lotM[1]), n(lotM[2] || lotM[1])); warn.push("月産が書かれていないので、いちばん大きいロット " + n0(v.qty) + " 個を1か月で流すと仮定した。月産をフォームで直すと台数が変わる"); }
  if(lotM || monM) v.mix = /品種|機種/.test(t) ? "mid" : "few";
  if(!got.length) warn.push("読み取れる条件が見つからなかった。材料（C2700・S45C など）、外径φ・内径φ・L、±の公差、めっき、数量（/月・/L）の書き方で書くと読める");
  return { got: got, warn: warn };
}
fb.addEventListener("click", function(){
  var r = readText(ft.value); sync(); touched = true; run();
  fr.innerHTML = (r.got.length ? '<p class="sn-rh">読み取った条件（フォームに入れた）</p><ul>' + r.got.map(function(x){ return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>" : "") +
    r.warn.map(function(x){ return '<p class="sn-rw">' + esc(x) + "</p>"; }).join("");
});
/* ---- the conditions stay in the URL, so a result can be shared ---- */
var touched = false;
form.addEventListener("input", function(){ touched = true; }); form.addEventListener("change", function(){ touched = true; }); form.addEventListener("click", function(e){ if(e.target.closest(".sn-chip")) touched = true; }, true);
var KEYS = ["mat", "shape", "D", "L", "H", "ID", "xd", "tol", "ra", "qty", "mix", "hrs", "days", "ct", "lot", "plt"];
function save(){ try { var p = new URLSearchParams(); KEYS.forEach(function(k){ p.set(k, v[k]); }); p.set("ops", Object.keys(v.ops).join(".")); history.replaceState(null, "", location.pathname + "?" + p.toString() + location.hash); } catch(e){} }
function load(){ try { var p = new URLSearchParams(location.search); if(!p.has("shape")) return;
  KEYS.forEach(function(k){ var x = p.get(k); if(x == null) return; if(k === "mat" || k === "shape" || k === "mix"){ if((k === "mat" ? D.mats : k === "shape" ? D.shapes : { few: 1, mid: 1, many: 1 })[x]) v[k] = x; } else if(isFinite(+x) && +x >= 0) v[k] = +x; });
  v.ops = {}; (p.get("ops") || "").split(".").forEach(function(o){ if(chipB[o]) v.ops[o] = 1; });
  sync(); } catch(e){} }
function sync(){ for(var k in sels) sels[k].value = v[k]; for(k in nums) nums[k].value = v[k]; for(k in chipB) chipB[k].setAttribute("aria-pressed", v.ops[k] ? "true" : "false"); }
load(); run();
})();

/* ---------- quote navigator: <div class="lab qnav"> with its data in <script class="qnav-data"> ----------
   Paste a rough inquiry (material, φ, ±, R/C, #600, L and quantities per lot) and it reads the part, plans the route
   (a tube used as drawn is polished, cut, end-finished; a bar is turned; a block is milled), times each step, prices it
   with the reader's own hour rates and material price, sizes the machines and drafts the questions to send back.
   Every number is a rough guide; the page says so. The rates are kept in this browser only (localStorage). */
(function(){
"use strict";
var d = document, box = d.querySelector(".qnav"); if(!box) return;
var src = box.querySelector(".qnav-data"), D; try { D = JSON.parse(src.textContent); } catch(e){ return; }
var PI = Math.PI;
function n0(x){ return isFinite(x) ? Math.round(x).toLocaleString("ja-JP") : "—"; }
function n1(x){ return isFinite(x) ? x.toLocaleString("ja-JP", { maximumFractionDigits: 1 }) : "—"; }
function n2(x){ return isFinite(x) ? x.toLocaleString("ja-JP", { maximumFractionDigits: 2 }) : "—"; }
function yen(x){ return isFinite(x) ? n0(x) + "円" : "—"; }
function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
function a(u, t){ return u ? '<a href="' + u + '">' + t + "</a>" : t; }
function el(t, c, h){ var e = d.createElement(t); if(c) e.className = c; if(h != null) e.innerHTML = h; return e; }
function MK(k){ var m = D.mach[k]; return m ? a(m[1], m[0]) : k; }

/* ---- the part (read from the text or typed) and the rates (the reader's own; kept in this browser) ---- */
var FIN = [["none", "指定なし（削ったまま・素材のまま）"], ["ra", "研削（Ra 0.4 以下・公差 ±0.01 以下）"], ["400", "研磨 #400"], ["600", "研磨 #600"], ["800", "研磨 #800"], ["mirror", "鏡面（バフ）"]];
var SHP = [["tube", "管（パイプ）"], ["bar", "丸物（棒から）"], ["block", "角物（ブロック・板）"]];
var P = { mat: "al", shape: "bar", D: 28, Dt: 0.1, ID: 12, IDt: 0.1, W: 0, H: 0, fin: "none", edge: 1, holes: 0, taps: 0, xh: 0, heat: 0, plate: 1, out: 0, tol: 0.1,
          eo: "", ei: "", items: [{ L: 35, q: [200, 1000] }, { L: 50, q: [3000] }], notes: [] };
var R = JSON.parse(JSON.stringify(D.rates));
try { var sv = JSON.parse(localStorage.getItem("qnav-rates") || "null"); if(sv) for(var k0 in sv) if(k0 in R && isFinite(+sv[k0])) R[k0] = +sv[k0]; } catch(e){}
function saveR(){ try { localStorage.setItem("qnav-rates", JSON.stringify(R)); } catch(e){} }
var matPriceSet = false;

/* ---- form ---- */
var form = el("form", "sn-form"); form.setAttribute("onsubmit", "return false");
function fs(title){ var f = el("fieldset", "sn-fs"); f.appendChild(el("legend", "", title)); form.appendChild(f); return f; }
var ctl = [], matIn = null;
function sel(f, obj, key, label, opts, cb){ var lb = el("label"), s = d.createElement("select"); lb.appendChild(el("span", "", label));
  opts.forEach(function(o){ var op = d.createElement("option"); op.value = o[0]; op.textContent = o[1]; s.appendChild(op); }); s.value = obj[key];
  s.addEventListener("change", function(){ obj[key] = s.value; if(cb) cb(); run(); }); lb.appendChild(s); f.appendChild(lb); ctl.push([s, obj, key]); return s; }
function num(f, obj, key, label, step, cb){ var lb = el("label"), i = d.createElement("input"); lb.appendChild(el("span", "", label)); i.type = "number"; i.inputMode = "decimal"; i.min = 0; i.step = step; i.value = obj[key];
  i.addEventListener("input", function(){ var x = parseFloat(i.value); if(isFinite(x) && x >= 0){ obj[key] = x; i.removeAttribute("aria-invalid"); if(cb) cb(); run(); } else i.setAttribute("aria-invalid", "true"); });
  lb.appendChild(i); f.appendChild(lb); ctl.push([i, obj, key]); return i; }
function chk(f, obj, key, label){ var lb = el("label", "qn-ck"), i = d.createElement("input"); i.type = "checkbox"; i.checked = !!obj[key];
  i.addEventListener("change", function(){ obj[key] = i.checked ? 1 : 0; run(); }); lb.appendChild(i); lb.appendChild(el("span", "", label)); f.appendChild(lb); ctl.push([i, obj, key]); return i; }

var f0 = fs("0 問い合わせの文を貼り付ける"), ft = d.createElement("textarea"), bar = el("div", "qn-bar"), fb = el("button", "sn-read", "読み取って見積る"), fx = el("button", "qn-ex", "例を入れる"), fr = el("div", "sn-read-out");
ft.className = "sn-free"; ft.rows = 7; ft.setAttribute("aria-label", "問い合わせの文（材料・寸法・公差・仕上げ・長さと数量）");
ft.placeholder = "例：\nアルミのカラー　A5052　アルマイト\n外径φ28±0.1　内径φ12±0.1貫通\n両端　角C0.5\nL 35±0.1　200個/L、1,000個/L\nL 50±0.1　3,000個/L";
fb.type = "button"; fx.type = "button"; fr.setAttribute("aria-live", "polite"); bar.appendChild(fb); bar.appendChild(fx);
f0.appendChild(ft); f0.appendChild(bar); f0.appendChild(fr);
var f1 = fs("1 ワーク（読み取った値を直せる）");
sel(f1, P, "mat", "材料", Object.keys(D.mats).map(function(k){ return [k, D.mats[k].name]; }), function(){ matPriceSet = false; setPrice(); });
sel(f1, P, "shape", "形", SHP); num(f1, P, "D", "外径（角物は幅）mm", 0.1); num(f1, P, "Dt", "外径の公差 ±mm", 0.01);
num(f1, P, "ID", "内径 mm（無垢は0）", 0.1); num(f1, P, "IDt", "内径の公差 ±mm", 0.01); num(f1, P, "H", "角物の高さ mm", 1);
sel(f1, P, "fin", "外径・面の仕上げ", FIN);
var f2 = fs("2 加工と処理");
chk(f2, P, "edge", "両端の端面・面取り"); num(f2, P, "holes", "穴（個）", 1); num(f2, P, "taps", "めねじ（個）", 1); num(f2, P, "xh", "横穴（個）", 1);
chk(f2, P, "heat", "熱処理（外注）"); chk(f2, P, "plate", "めっき・表面処理（外注）"); num(f2, P, "out", "外注費 円/個（分かれば）", 1);
var f3 = fs("3 長さと見積数量（1ロットの数。カンマで段階を並べる）"), rows = el("div", "qn-rows"), addB = el("button", "qn-add", "＋ 長さを足す");
addB.type = "button"; f3.appendChild(rows); f3.appendChild(addB);
addB.addEventListener("click", function(){ P.items.push({ L: P.items.length ? P.items[P.items.length - 1].L : 100, q: [100] }); drawRows(); run(); });
function drawRows(){
  rows.innerHTML = "";
  P.items.forEach(function(it, i){
    var r = el("div", "qn-row"), l1 = el("label"), iL = d.createElement("input"), l2 = el("label"), iQ = d.createElement("input"), del = el("button", "qn-del", "削除");
    l1.appendChild(el("span", "", "長さ L mm")); iL.type = "number"; iL.inputMode = "decimal"; iL.min = 0; iL.step = 1; iL.value = it.L; l1.appendChild(iL);
    l2.appendChild(el("span", "", "見積数量（個/ロット）")); iQ.type = "text"; iQ.inputMode = "numeric"; iQ.value = it.q.join(", "); l2.appendChild(iQ);
    iL.addEventListener("input", function(){ var x = parseFloat(iL.value); if(x > 0){ it.L = x; iL.removeAttribute("aria-invalid"); run(); } else iL.setAttribute("aria-invalid", "true"); });
    iQ.addEventListener("input", function(){ var q = (iQ.value.match(/\d[\d,]*/g) || []).map(function(s){ return +s.replace(/,/g, ""); }).filter(function(x){ return x > 0; });
      if(q.length){ it.q = q; iQ.removeAttribute("aria-invalid"); run(); } else iQ.setAttribute("aria-invalid", "true"); });
    del.type = "button"; del.disabled = P.items.length < 2; del.setAttribute("aria-label", "この長さを削除");
    del.addEventListener("click", function(){ P.items.splice(i, 1); drawRows(); run(); });
    r.appendChild(l1); r.appendChild(l2); r.appendChild(del); rows.appendChild(r);
  });
}
var f4 = fs("4 単価の条件（仮の値。自社の値に置き換える。この端末に保存）");
function rnum(key, label, step){ return num(f4, R, key, label, step, saveR); }
matIn = rnum("mat", "材料の単価 円/kg", 10); rnum("stock", "定尺（材料1本の長さ）mm", 100); rnum("cut", "切断 円/時間", 100); rnum("cnc", "旋盤・面取り機 円/時間", 100);
rnum("mc", "マシニングセンタ 円/時間", 100); rnum("grind", "研削・研磨 円/時間", 100); rnum("hand", "洗浄・梱包・検査 円/時間", 100); rnum("margin", "管理費・利益 %", 1);
rnum("feed", "研磨の送り m/min", 0.5); rnum("heads", "研磨機のヘッドの数", 1); rnum("hrs", "1日の稼働 時間", 1); rnum("days", "月の稼働日", 1); rnum("freq", "各ロットを流す回数 回/月", 0.5);
function setPrice(){ if(matPriceSet) return; var m = D.mats[P.mat]; R.mat = P.shape === "tube" ? m.pt : m.pb; if(matIn) matIn.value = R.mat; }
matIn.addEventListener("input", function(){ matPriceSet = true; });
var out = el("div", "sn-out"); out.setAttribute("aria-live", "polite");
box.appendChild(form); box.appendChild(out);

/* ---- reading the text ---- */
function readText(raw){
  var t = String(raw).replace(/[！-～]/g, function(c){ return String.fromCharCode(c.charCodeAt(0) - 0xFEE0); })
    .replace(/[Φøφ∅⌀]/g, "φ").replace(/[〜～∼]/g, "~").replace(/µ/g, "μ").replace(/[−–—](?=\s*\d)/g, "-").replace(/　/g, " ").replace(/\r/g, "");
  var got = [], warn = [], m, n = function(x){ return parseFloat(String(x).replace(/,/g, "")); };
  function tolOf(s){ if(!s) return 0; var x = s.match(/±\s*(\d*\.?\d+)/); if(x) return n(x[1]); x = s.match(/\+\s*(\d*\.?\d+)\s*\/?\s*-\s*(\d*\.?\d+)/); return x ? (n(x[1]) + n(x[2])) / 2 : 0; }
  var TOLRE = "(\\s*(?:±\\s*\\d*\\.?\\d+|\\(?\\s*\\+\\s*\\d*\\.?\\d+\\s*\\/?\\s*-\\s*\\d*\\.?\\d+\\s*\\)?))?";
  /* material */
  for(var i = 0; i < D.matre.length; i++){ var mm = t.match(new RegExp(D.matre[i][1], "i")); if(mm){ P.mat = D.matre[i][0]; got.push("材料：" + mm[0] + " → " + D.mats[P.mat].name); break; } }
  if(i === D.matre.length) warn.push("材料が読み取れなかった（いまの選択：" + D.mats[P.mat].name + "）。材料の記号（SUS304・S45C・A5052 など）を書くと読める");
  /* sizes */
  var Dv = 0, Dt = 0, IDv = 0, IDt = 0;
  if((m = t.match(new RegExp("(?:外径|外\\s*径|OD)[ \\t]*[:：]?[ \\t]*φ?[ \\t]*(\\d+(?:\\.\\d+)?)" + TOLRE, "i")))){ Dv = n(m[1]); Dt = tolOf(m[2]); }
  if((m = t.match(new RegExp("(?:内径|内\\s*径|ID|穴径)[ \\t]*[:：]?[ \\t]*φ?[ \\t]*(\\d+(?:\\.\\d+)?)" + TOLRE, "i")))){ IDv = n(m[1]); IDt = tolOf(m[2]); }
  if(!Dv && (m = t.match(new RegExp("φ\\s*(\\d+(?:\\.\\d+)?)" + TOLRE)))){ Dv = n(m[1]); Dt = tolOf(m[2]); }
  var box3 = t.match(/(\d+(?:\.\d+)?)\s*[x×*]\s*(\d+(?:\.\d+)?)\s*[x×*]\s*(\d+(?:\.\d+)?)/);
  /* lengths and the quantities that follow each one */
  var items = [], cur = null, loose = [];
  var LRE = /(?:L\s*長|全\s*長|長\s*さ|(?:^|[^A-Za-z\/])L)[ \t]*[=:：]?[ \t]*(\d+(?:\.\d+)?)(\s*(?:±\s*\d*\.?\d+|\(?\s*\+\s*\d*\.?\d+\s*\/?\s*-\s*\d*\.?\d+\s*\)?))?/;
  var QRE = /(\d[\d,]*)\s*(?:個|本|pcs|ヶ|コ)?\s*\/\s*(?:L|ロット|lot)(?![A-Za-z])|(?:数量|個数|ロット|lot)[^\d\n]{0,8}(\d[\d,]*)|(\d[\d,]*)\s*(?:個|本|pcs)(?!\s*\/\s*[月年])/gi;
  t.split("\n").forEach(function(line){
    var lm = line.match(LRE);
    if(lm && !/外径|内径|φ/.test(line.slice(0, lm.index + 1))){ cur = { L: n(lm[1]), Lt: tolOf(lm[2]), q: [] }; items.push(cur); }
    var qm; QRE.lastIndex = 0;
    while((qm = QRE.exec(line))){ var q = n(qm[1] || qm[2] || qm[3]); if(!(q > 0) || (lm && q === n(lm[1]))) continue; (cur ? cur.q : loose).push(q); }
  });
  items = items.filter(function(it){ return it.L > 0; });
  items.forEach(function(it){ if(!it.q.length) it.q = loose.length ? loose.slice() : []; });
  if(!items.length && loose.length) warn.push("長さ（L）が読み取れなかった。下の「長さと見積数量」に入れる");
  var mon = t.match(/(\d[\d,]*)\s*(?:個|本)?\s*\/\s*月|月産\s*[:：]?\s*(\d[\d,]*)/);
  var yr = t.match(/(\d[\d,]*)\s*(?:個|本)?\s*\/\s*年|年間\s*[:：]?\s*(\d[\d,]*)/);
  /* shape */
  var shape = Dv && IDv && IDv < Dv ? (IDv / Dv >= 0.6 ? "tube" : "bar") : Dv ? "bar" : box3 ? "block" : P.shape;
  P.shape = shape;
  if(Dv){ P.D = Dv; P.Dt = Dt || 0.1; got.push("外径：φ" + Dv + (Dt ? " ±" + Dt : "（公差なし → ±0.1 とした）")); if(!Dt) warn.push("外径の公差が書かれていない。普通公差の等級を確かめる"); }
  if(IDv && IDv < Dv){ P.ID = IDv; P.IDt = IDt || 0.1; got.push("内径：φ" + IDv + (IDt ? " ±" + IDt : "") + (/貫通|通し|抜け/.test(t) ? "（貫通）" : "") + "　肉厚 " + n2((Dv - IDv) / 2) + "mm"); }
  else if(Dv) P.ID = 0;
  if(box3 && !Dv){ var bs = [n(box3[1]), n(box3[2]), n(box3[3])].sort(function(x, y){ return y - x; }); P.D = bs[1]; P.H = bs[2]; P.ID = 0;
    if(!items.length) items = [{ L: bs[0], Lt: 0, q: loose.length ? loose.slice() : [] }]; got.push("大きさ：" + bs.join(" × ") + "mm（角物）"); }
  got.push("形：" + SHP.filter(function(s){ return s[0] === shape; })[0][1]);
  if(items.length){ P.items = items.map(function(it){ return { L: it.L, q: it.q.length ? it.q : [100] }; });
    items.forEach(function(it){ got.push("長さ L " + it.L + (it.Lt ? " ±" + it.Lt : "") + "mm：" + (it.q.length ? it.q.map(n0).join("個 / ") + "個（1ロット）" : "数量なし → 100個とした")); }); }
  if(mon) got.push("月産：" + n0(n(mon[1] || mon[2])) + "個"); if(yr) got.push("年間：" + n0(n(yr[1] || yr[2])) + "個");
  /* edges: R / C on each line, outside or inside by the words on that line */
  P.eo = ""; P.ei = ""; var ERE = /(?:^|[^A-Za-z0-9])([RC])\s*(\d{1,2}(?:\.\d+)?)(?![\d.])/g;
  t.split("\n").forEach(function(line){ var em; ERE.lastIndex = 0;
    while((em = ERE.exec(line))){ if(n(em[2]) > 10) continue; var lab = em[1] + em[2], where = /内径|内側|内周|内/.test(line) ? "ei" : /外径|外側|外周|外/.test(line) ? "eo" : "eo"; P[where] = lab; } });
  P.edge = P.eo || P.ei || /面取|端面|バリ/.test(t) ? 1 : P.edge;
  if(P.eo || P.ei) got.push("端の角：" + (P.eo ? "外 " + P.eo : "") + (P.eo && P.ei ? "、" : "") + (P.ei ? "内 " + P.ei : "") + (/両端/.test(t) ? "（両端）" : ""));
  /* finish */
  var grit = t.match(/#\s*(\d{3,4})/), mirror = /鏡面|バフ|ミラー/.test(t), ra = t.match(/Ra\s*(\d*\.?\d+)/i);
  P.fin = "none";
  if(grit){ var g = n(grit[1]); P.fin = g >= 800 ? "800" : g >= 600 ? "600" : "400"; }
  if(mirror && (!grit || n(grit[1]) >= 800)) P.fin = "mirror";
  if(!grit && !mirror && ra && n(ra[1]) <= 0.4) P.fin = "ra";
  if(P.fin !== "none") got.push("仕上げ：" + FIN.filter(function(f){ return f[0] === P.fin; })[0][1] + (/全面/.test(t) ? "（外径の全面）" : ""));
  P.notes = [];
  if(grit && mirror && n(grit[1]) < 800) P.notes.push("mirror-grit");
  if(ra) got.push("粗さ：Ra " + ra[1]);
  /* holes, threads, treatments */
  var hc = 0; t.replace(/(\d+)\s*[-×x]\s*φ\s*\d/g, function(s, c){ hc += +c; return s; }); if(!hc && /キリ|穴/.test(t.replace(/内径|横穴|クロス穴/g, ""))) hc = (t.match(/キリ/g) || []).length;
  var tc = 0; t.replace(/(?:(\d+)\s*[-×x]\s*)?M\d+(?:\.\d+)?/g, function(s, c){ tc += c ? +c : 1; return s; });
  var xc = (t.match(/横穴|クロス穴|直交穴/g) || []).length;
  P.holes = hc; P.taps = tc; P.xh = xc;
  if(hc) got.push("穴：" + hc + "個"); if(tc) got.push("めねじ：" + tc + "個"); if(xc) got.push("横穴：" + xc + "個");
  P.heat = /焼入|焼き入|HRC|浸炭|調質|窒化/.test(t) ? 1 : 0; P.plate = /めっき|メッキ|鍍金|アルマイト|塗装|化成|黒染|クロメート/.test(t) ? 1 : 0;
  if(P.heat) got.push("熱処理あり（外注）"); if(P.plate) got.push("めっき・表面処理あり（外注）");
  if((P.heat || P.plate) && !P.out) warn.push("熱処理・めっきの外注費は入っていない。外注先の見積りを「外注費 円/個」に入れる");
  /* the tightest tolerance (for the route) */
  var tl = [], re = /±\s*(\d*\.?\d+)/g; while((m = re.exec(t))) tl.push(n(m[1]));
  P.tol = tl.length ? Math.min.apply(null, tl.filter(function(x){ return x > 0; }).concat([9])) : 0.1;
  if(!got.length) warn.push("読み取れる条件が見つからなかった");
  return { got: got, warn: warn };
}

/* ---- the route for one length and one lot size: steps with the machine, seconds per piece, setup minutes, rate ---- */
var PASSES = { "400": 2, "600": 3, "800": 4, mirror: 5, ra: 2 };
function route(L, q){
  var m = D.mats[P.mat], S = [], Dm = Math.max(P.D, 0.1), ID = P.shape === "block" ? 0 : Math.min(P.ID, Dm - 0.01), wall = ID > 0 ? (Dm - ID) / 2 : Dm / 2;
  var A = P.shape === "block" ? Dm * Math.max(P.H, 1) : PI / 4 * (Dm * Dm - ID * ID);   /* section mm2 */
  var asIs = P.shape === "tube" && P.Dt >= 0.1 && P.IDt >= 0.1 && P.fin !== "ra";
  var pol = PASSES[P.fin] && P.fin !== "ra", Lk = L + 3, stock = Math.max(R.stock, 1), pcs = Math.max(1, Math.floor((stock - 100) / Lk));
  if((stock - 100) < Lk) stock = Lk + 100;
  function step(p, k, cyc, setup, rate, note){ S.push({ p: p, k: k, cyc: cyc, setup: setup, rate: rate, note: note || "" }); }
  var info = { asIs: asIs, pcs: pcs, stock: stock, wall: wall, A: A, Dm: Dm, ID: ID };
  if(P.shape === "tube" && asIs){
    if(pol){ var np = PASSES[P.fin], nps = Math.ceil(np / Math.max(R.heads, 1)), tStock = nps * (stock / 1000) / Math.max(R.feed, 0.1) * 60 + 40;
      step("外径の研磨（定尺のまま、通し送り）", "cl", tStock / pcs, 60, "grind", "定尺 " + n0(stock) + "mm の管を、" + np + " 段の番手（例：#240→#400→#600）で磨く。ヘッド " + n0(R.heads) + " 個の機械なら " + nps + " 回通す" + (P.fin === "mirror" ? "。鏡面はバフで仕上げる" : "") + "。1本から " + pcs + " 個とる。切った後に1本ずつ磨くより速く、端のだれも出ない。"); }
    if(L <= 250 && Dm <= 65 && q >= 300) step("切断と両端の面取り（管を送って突切る）", "lathe", 14 + A / 60 + (P.edge ? 12 : 0), 45, "cnc", "バーフィーダで管を送り、突切りの前後で両端の端面・面取りまで終える（第2主軸か背面工具）。");
    else {
      step("切断", "cut", 8 + A / 40 + (L > 1500 ? 6 : 0), 20, "cut", "定尺から長さ L に切る（切り代・端面の取り代を約 3mm とした）。" + (wall < 1.5 ? "肉厚 " + n2(wall) + "mm の薄肉なので、全周で当たるクランプで、つぶさず楕円にしない。" : ""));
      if(P.edge) q >= 1000 ? step("両端の端面・面取り（両頭で同時に）", "endm", 20, 40, "cnc", "両端を同時に、端面・外の角" + (P.eo ? "（" + P.eo + "）" : "") + "・内の角" + (P.ei ? "（" + P.ei + "）" : "") + "を削り、内側のバリを取る。")
        : step("両端の端面・面取り（片端ずつ）", "lathe", 2 * (16 + A / 200), 30, "cnc", "管を主軸に通してつかみ、片端ずつ端面・面取り。数が増えたら両頭の面取り機に。");
    }
  } else if(P.shape === "block"){
    var H = Math.max(P.H, 1), vol = L * Dm * H, stockV = (L + 6) * (Dm + 6) * (H + 6), rem = stockV - vol + 0.2 * vol;
    var mk = q >= 3000 ? "hmc" : "vmc";
    step("切断（材料）", "cut", 10 + A / 30, 15, "cut", "板・角材を大きさに切る。");
    step("フライス・穴あけ（2面）", mk, 60 + rem / 1000 / m.mrrm * 60 + P.holes * 12 + P.taps * 18, 90, "mc", (mk === "hmc" ? "数が多いので、パレットとトゥームストーンで多面を1回に。" : "上下2回の段取りで6面を仕上げる。") + "削る量 約 " + n0(rem / 1000) + "cm³（外形の取り代と、ポケット・穴で体積の2割を削るとした）。");
    if(P.tol <= 0.01 || P.fin === "ra") step("平面の研削", "surf", 60, 60, "grind", "±0.01mm 以下・Ra 0.4 以下の面を研ぐ。");
  } else {
    /* a bar, or a tube that has to be turned (tight diameters) */
    var tubeS = P.shape === "tube", Ds = Dm + 2, IDs = tubeS ? Math.max(ID - 2, 0) : 0;
    var remV = PI / 4 * (Ds * Ds - Dm * Dm) * L + (ID > 0 ? PI / 4 * (ID * ID - IDs * IDs) * L : 0);
    var nOD = 1000 * m.vc / (PI * Dm), fin = L / (0.15 * nOD) + (ID > 0 ? L / (0.12 * 1000 * m.vc / (PI * ID)) : 0);
    var swiss = !tubeS && Dm <= 32 && L >= 3 * Dm && q >= 300, mk2 = P.xh ? "latheMY" : swiss ? "swiss" : "lathe";
    var cyc = 15 + remV / 1000 / m.mrrt * 60 + fin * 60 + 8 + (P.edge ? 8 : 0) + P.holes * 10 + P.taps * 15 + P.xh * 25;
    if(L > 10 * Dm) cyc *= 1.3;
    step(tubeS ? "旋削（管材から外径・内径）" : "旋削（棒材から）", mk2, cyc, 60, "cnc", (L > 10 * Dm ? "長さが径の10倍を超えるので振れ止めを使い、送りを落とす。" : "") + "削る量 約 " + n1(remV / 1000) + "cm³（素材は仕上がり +2mm とした）。" + (ID > 0 && !tubeS ? "内径は下穴から中ぐり。" : ""));
    if(P.heat) step("熱処理（外注）", null, 0, 0, "hand", "焼入れ・調質など。日数（3〜7日が目安）がかかり、ひずみが出る。");
    if(P.tol <= 0.01 || P.fin === "ra" || P.heat){ var cl = !P.xh && q >= 2000; step("外径の研削", cl ? "cl" : "cyl", 25 + L / 8, 60, "grind", cl ? "段のない丸物を大量に研ぐなら、センタ穴の要らないセンタレス研削。" : "センタで支えて外径と端面を研ぐ。"); }
    if(pol) step("研磨（バフ・ベルト）", "buff", 15 + Math.ceil(PASSES[P.fin] / Math.max(R.heads, 1)) * (L / 1000) / Math.max(R.feed, 0.1) * 60, 30, "grind", "番手を上げて " + PASSES[P.fin] + " 段。");
  }
  if(P.plate) step("めっき・表面処理（外注）", null, 0, 0, "hand", "膜厚の分だけ寸法が変わる（直径で膜厚の2倍）。図面の寸法が処理の前か後かを確かめる。");
  var prot = pol ? 20 + L / 1000 * 10 : 0;
  step("洗浄・乾燥", "wash", 10, 0, "hand", "切削油・研磨液を落とす（かごにまとめて流す）。");
  if(pol) step("保護（1本ずつ）", "pack", prot, 0, "hand", "磨いた面に傷・指紋を付けないよう、1本ずつフィルムかスリーブに入れる（手作業。人を増やせば並べて進む）。");
  step("検査・梱包", "insp", 6 + (pol ? 10 : 0) + (P.tol <= 0.01 ? 15 : 0), 30, "hand", "最初の数個は全寸法、あとは抜取り（外観は全数" + (pol ? "。研磨面の傷・むらを見る" : "") + "）。");
  return { S: S, info: info };
}
function cost(L, q){
  var r = route(L, q), m = D.mats[P.mat], I = r.info, kg, c = { mat: 0, run: 0, set: 0, out: P.out || 0 }, hrs = {};
  if(P.shape === "tube" && I.asIs) kg = m.rho * I.A * I.stock * 1e-6 / I.pcs;
  else if(P.shape === "block") kg = m.rho * (L + 6) * (P.D + 6) * (Math.max(P.H, 1) + 6) * 1e-6;
  else { var Ds = P.D + 2, IDs = P.shape === "tube" ? Math.max(P.ID - 2, 0) : 0; kg = m.rho * PI / 4 * (Ds * Ds - IDs * IDs) * (L + 5) * 1e-6 * 1.08; }   /* +8%: the bar end and the remnant */
  c.mat = kg * R.mat;
  r.S.forEach(function(s){ var rt = R[s.rate] || 0; c.run += s.cyc / 3600 * rt; c.set += s.setup / 60 * rt / q;
    if(s.k){ hrs[s.k] = (hrs[s.k] || 0) + (s.cyc * q / 3600 + s.setup / 60); } });
  var sub = c.mat + c.run + c.set + c.out, unit = sub * (1 + R.margin / 100);
  var lotH = 0, maxH = 0; for(var k in hrs){ lotH += hrs[k]; if(k !== "pack") maxH = Math.max(maxH, hrs[k]); }   /* hand work runs in parallel: add people */
  var days = Math.ceil(maxH / Math.max(R.hrs * 0.85, 1)) + 1 + (P.heat || P.plate ? 5 : 0);
  return { r: r, kg: kg, c: c, unit: unit, lot: unit * q, hrs: hrs, lotH: lotH, days: days };
}

/* ---- what a machine has to have (spec ranges to ask for) ---- */
function specs(k, Ls){
  var Dm = P.D, Lmin = Math.min.apply(null, Ls), Lmax = Math.max.apply(null, Ls), wall = P.ID > 0 ? (Dm - P.ID) / 2 : 0, s = [], st = Math.max(R.stock, Lmax + 100);
  if(k === "cl"){ s.push(["研磨する径", "φ" + n1(Dm) + " が範囲に入る（通し送り）"]); s.push(["長さ", P.shape === "tube" ? "定尺 " + n0(st) + "mm の管を、入口と出口のローラー台で受けて送る" : "L " + n0(Lmax) + "mm まで"]);
    s.push(["ヘッドの数", (PASSES[P.fin] || 2) + " 段の番手を1回で通せる数が速い（少ないと同じ管を何回も通す）"]); s.push(["研磨粉・液", "ステンレス・アルミは粉じんと発火に注意。湿式なら液の管理と防錆"]); }
  if(k === "cut"){ s.push(["切断できる大きさ", P.shape === "block" ? n0(Dm) + " × " + n0(P.H) + "mm 以上" : "φ" + n1(Dm) + " 以上"]); s.push(["材料の送り", "定尺 " + n0(st) + "mm を自動で送り、長さ " + n0(Lmin) + "〜" + n0(Lmax) + "mm に切る"]);
    if(wall && wall < 1.5) s.push(["つかみ方", "肉厚 " + n2(wall) + "mm。全周で当たるクランプで低い圧力（つぶれ・楕円を防ぐ）"]); s.push(["刃", "メタルソー・チップソー（バンドソーは薄肉の管で振れ・バリが大きい）。切り口の内側のバリ"]); }
  if(k === "endm"){ s.push(["管の径と長さ", "φ" + n1(Dm) + "、L " + n0(Lmin) + "〜" + n0(Lmax) + "mm が入る（長さの段取り替えの時間も）"]); s.push(["加工", "両端同時に端面・外の角" + (P.eo ? " " + P.eo : "") + "・内の角" + (P.ei ? " " + P.ei : "")]); s.push(["内側のバリ", "内径側にバリを残さない工具と、切りくずを管の中に残さない向き"]); }
  if(k === "lathe"){ s.push(["主軸の貫通穴", "φ" + n0(Dm + (P.shape === "tube" ? 1 : 3)) + " 以上" + (P.shape === "tube" ? "（管を通す）" : "（棒材を通す）")]);
    if(Lmax > 300) s.push(["長いワークの支え", "L " + n0(Lmax) + "mm。主軸の後ろ（または前）に受け台・振れ止め"]); s.push(["つかみ", wall && wall < 2 ? "コレットで低い圧力（薄肉）" : Dm <= 65 ? "コレット・バーフィーダ" : "チャック"]); }
  if(k === "latheMY"){ s.push(["主軸の貫通穴", "φ" + n0(Dm + 1) + " 以上"]); s.push(["回転工具・Y軸", "横穴の径と位置に届く"]); }
  if(k === "swiss"){ s.push(["最大の棒径", "φ" + n1(Dm) + " 以上"]); s.push(["長さ", "1回の送りで L " + n0(Lmax) + "mm を出せるか（チャックの掴み替え）"]); }
  if(k === "cyl"){ s.push(["振り・センタ間", "φ" + n0(Dm * 1.1) + " 以上、" + n0(Lmax + 50) + "mm 以上"]); s.push(["定寸装置", "量産なら要る"]); }
  if(k === "vmc" || k === "hmc"){ s.push(["ストローク", n0(Lmax + 100) + " × " + n0(Dm + 100) + "mm 以上"]); s.push(["治具", "数が多いなら多数個取り"]); }
  if(k === "surf"){ s.push(["テーブル", n0(Lmax) + " × " + n0(Dm) + "mm 以上"]); s.push(["固定", /sus|al|cu|brass|ti|resin/.test(P.mat) ? "磁気が効かないので治具・真空チャック" : "磁気チャック"]); }
  if(k === "buff"){ s.push(["研磨の方法", "ベルト・バフ。手作業か自動機か（数で決める）"]); }
  if(k === "wash"){ s.push(["かごの大きさ", "L " + n0(Lmax) + "mm が入る"]); s.push(["洗浄", "脱脂（切削油・研磨液）と乾燥。" + (P.shape === "tube" ? "管の内側も流す" : "")]); }
  if(k === "pack"){ s.push(["資材", "フィルムかスリーブ、仕切りのある箱（長さ " + n0(Lmax) + "mm が入る）"]); s.push(["扱い", "手袋で持ち、研磨面を台に直接置かない"]); }
  if(k === "insp"){ s.push(["測定具", "外径・内径（" + (P.Dt <= 0.05 ? "マイクロメータ・シリンダゲージ" : "ノギス・ピンゲージ") + "）、長さ、" + (PASSES[P.fin] ? "研磨面の見本（限度見本）" : "粗さ計")]); }
  return s;
}

/* ---- the questions to send back (what the text does not settle) ---- */
function questions(){
  var Q = [], wall = P.ID > 0 ? (P.D - P.ID) / 2 : 0, Ls = P.items.map(function(x){ return x.L; }), Lmax = Math.max.apply(null, Ls);
  function q(where, now, ask, why){ Q.push({ w: where, n: now, a: ask, y: why }); }
  if(P.notes.indexOf("mirror-grit") >= 0) q("外径の仕上げ", "「#600」と「鏡面」が両方書かれている。#600 は研磨の目が見えるつや（Ra 0.2〜0.4 が目安）で、鏡面（像が映る）は #800 以上かバフ", "#600 の研磨目でよいか、鏡面（バフ）か。Ra の上限か、限度見本で決めたい", "番手が上がるほど、通す回数と時間が増える");
  if(PASSES[P.fin] && P.fin !== "ra") q("研磨の範囲と向き", "外径の全面を、長さの方向に磨くと理解している", "端（面取りの所）・端面・内面は磨かなくてよいか。研磨の目の向きは長さの方向でよいか", "端まで磨くと切った後に1本ずつ磨くことになる");
  if(P.shape === "tube"){ q("素材の管", "外径・内径の公差が ±" + P.Dt + " / ±" + P.IDt + " なので、管をそのまま使い、外径・内径は削らない", "継目無管か溶接管か（溶接のビードが研磨面に見えてよいか）。素材の指定・ミルシートは要るか", "溶接管のほうが安いが、ビードの跡が残る");
    if(Lmax / P.D > 20) q("真直度", "長さ " + n0(Lmax) + "mm（径の " + n0(Lmax / P.D) + " 倍）の管で、曲がりの指定がない", "真直度（例：全長で 0.5mm 以下）の指定はあるか", "薄肉の長い管は、切断・研磨・運搬で曲がりやすい");
    if(wall && wall < 1) q("薄肉の扱い", "肉厚 " + n2(wall) + "mm。打痕・へこみ・楕円になりやすい", "外観の基準（打痕・傷の大きさ）と、梱包の仕方の指定はあるか", "1本ずつの保護と箱の仕切りで、梱包の費用が変わる"); }
  var eo = parseFloat((P.eo || "").slice(1)) || 0, ei = parseFloat((P.ei || "").slice(1)) || 0;
  if(wall && (eo + ei) >= wall * 0.6) q("端面の角", "外の " + P.eo + " と内の " + P.ei + " で、肉厚 " + n2(wall) + "mm の端面に平らな所が約 " + n2(Math.max(wall - eo - ei, 0)) + "mm しか残らない", "この形でよいか（相手の部品との当たり・シール面ではないか）", "端面がほとんど刃のようになり、打痕がつきやすい");
  if(eo && eo <= 0.2) q("小さい角の丸み", "外の角 " + P.eo + " は、ほぼ糸面取り（角を落とす程度）", "形を測る必要はあるか、それとも「角が立っていない（手で触って引っかからない）」でよいか", "R" + eo + " を測って保証すると検査に時間がかかる");
  q("数量と納期", "1ロット " + P.items.map(function(x){ return x.q.map(n0).join("・"); }).join(" / ") + " 個で見積る", "年間の数量、ロットを流す頻度、分納の可否、初回の納期", "段取りを何個に割るか、材料をまとめて買えるかで単価が変わる");
  q("検査と書類", "抜取り検査、検査成績書はなしで見積る", "検査成績書（測る項目と個数）、材料の証明書（ミルシート）は要るか", "全数の測定は時間が大きく増える");
  if(P.heat || P.plate) q("外注の処理", "熱処理・めっきの外注費は入れていない", "処理の種類・硬さ・膜厚と、寸法が処理の前か後か", "外注の費用と日数が単価と納期に加わる");
  return Q;
}

/* ---- output ---- */
function run(){
  var Ls = P.items.map(function(x){ return x.L; }), h = "";
  /* route (the first length, its smallest lot) */
  var it0 = P.items[0], r0 = route(it0.L, Math.min.apply(null, it0.q));
  h += '<h3 class="sn-h">工程と機械（L ' + n0(it0.L) + "mm の例）</h3>";
  if(P.shape === "tube") h += '<p class="sn-n">' + (r0.info.asIs ? "外径・内径の公差（±" + P.Dt + "・±" + P.IDt + "）が管の精度で足りるので、管をそのまま使い、外径・内径は削らない。" : "外径・内径の公差が厳しいので、管材から旋削する。") + "肉厚 " + n2(r0.info.wall) + "mm。</p>";
  h += '<ol class="sn-route">';
  r0.S.forEach(function(s){ h += "<li" + (s.k ? "" : ' class="sn-nm"') + '><span class="sn-p">' + s.p + "</span>" + (s.k ? '<b class="sn-m">' + MK(s.k) + "</b>" : "") +
    '<span class="sn-alt">' + (s.cyc ? "1個 約 " + n0(s.cyc) + " 秒" : "") + (s.setup ? "・段取り " + n0(s.setup) + " 分" : "") + "</span>" + (s.note ? '<p class="sn-n">' + s.note + "</p>" : "") + "</li>"; });
  h += "</ol>";
  /* the quote */
  h += '<h3 class="sn-h">見積り（目安）</h3><div class="tw">';
  var all = [];
  P.items.forEach(function(it){ it.q.forEach(function(q){ all.push([it, q, cost(it.L, q)]); }); });
  /* column names go on every cell, since this table is built after the page's table pass (atlas.css: table.lbs) */
  var hasOut = all.some(function(a){ return a[2].c.out; }),
    cols = [["長さ L", function(a){ return n0(a[0].L) + "mm"; }], ["数量/ロット", function(a){ return n0(a[1]) + "個"; }], ["単価", function(a){ return "<b>" + yen(a[2].unit) + "</b>"; }],
      ["材料", function(a){ return yen(a[2].c.mat); }], ["加工", function(a){ return yen(a[2].c.run); }], ["段取り", function(a){ return yen(a[2].c.set); }]]
      .concat(hasOut ? [["外注", function(a){ return yen(a[2].c.out); }]] : [])
      .concat([["ロットの金額", function(a){ return yen(a[2].lot); }], ["加工の時間", function(a){ return n0(a[2].lotH) + " 時間"; }], ["日数の目安", function(a){ return n0(a[2].days) + " 日"; }]]);
  h += '<table class="qn-t lbs"><thead><tr>' + cols.map(function(c){ return "<th>" + c[0] + "</th>"; }).join("") + "</tr></thead><tbody>" +
    all.map(function(a){ return "<tr>" + cols.map(function(c){ return '<td data-l="' + c[0] + '">' + c[1](a) + "</td>"; }).join("") + "</tr>"; }).join("") + "</tbody></table></div>";
  var c0 = all[0][2];
  h += '<p class="sn-n">単価＝（材料＋加工＋段取り÷ロットの数＋外注）×（1＋管理費・利益 ' + n0(R.margin) + "%）。材料は1個 約 " + (c0.kg < 1 ? n0(c0.kg * 1000) + "g" : n2(c0.kg) + "kg") +
    (P.shape === "tube" && r0.info.asIs ? "（定尺 " + n0(r0.info.stock) + "mm から " + r0.info.pcs + " 個とる。端材を含む）" : "") + "、単価 " + n0(R.mat) + "円/kg。時間単価・材料の単価は仮の値なので、上の「4 単価の条件」を自社の値に置き換える。日数は、いちばん時間のかかる機械を1台・1日 " + n0(R.hrs) + " 時間で動かしたときの目安（材料の手配・外注・輸送は別）。</p>";
  /* machines: the monthly load */
  var load = {}, avail = R.hrs * R.days * 0.85;
  P.items.forEach(function(it){ var c = cost(it.L, Math.max.apply(null, it.q)); for(var k in c.hrs) load[k] = (load[k] || 0) + c.hrs[k] * R.freq; });
  h += '<h3 class="sn-h">機械の選定と台数</h3><p class="sn-n">各長さの<b>いちばん大きいロット</b>を月に ' + n1(R.freq) + " 回ずつ流すとして、1か月の時間を機械ごとに足した（1台が使えるのは月 " + n0(avail) + " 時間、可動率85%）。</p><div class=\"sn-specs\">";
  Object.keys(load).forEach(function(k){ var hrs = load[k], units = Math.max(1, Math.ceil(hrs / avail)), sp = specs(k, Ls);
    h += '<div class="sn-spec"><h4>' + MK(k) + "</h4><dl><dt>月の時間</dt><dd>" + n0(hrs) + " 時間 → <b>" + units + (k === "pack" ? " 人" : " 台") + "</b>（負荷 " + n0(hrs / (avail * units) * 100) + "%）</dd>" +
      sp.map(function(x){ return "<dt>" + x[0] + "</dt><dd>" + x[1] + "</dd>"; }).join("") + "</dl></div>"; });
  h += "</div>";
  /* questions and the draft */
  var Q = questions();
  h += '<h3 class="sn-h">見積りの前に確かめること</h3><ul class="sn-check">' + Q.map(function(x){ return '<li><span class="sn-tag">' + x.w + "</span><span>" + x.a + "<small class=\"qn-why\">" + x.y + "</small></span></li>"; }).join("") + "</ul>";
  var draft = "件名：お見積りの前の確認（" + Q.length + "点）\n\nお問い合わせの品（" + D.mats[P.mat].short + "、外径φ" + P.D + (P.ID ? "×内径φ" + P.ID : "") + "、L " + Ls.map(n0).join("・") + "）について、お見積りの前に確認させてください。\n\n" +
    Q.map(function(x, i){ return (i + 1) + ". " + x.w + "\n　今の理解：" + x.n + "\n　確認：" + x.a; }).join("\n\n") + "\n\n以上、ご回答をいただければ、正式なお見積りをお出しします。";
  h += '<p class="sn-n">問い合わせ文の下書き（番号を付けて1通にまとめる。書き方は' + a(D.g + "drawing-inquiry/", "図面の問い合わせの仕方") + "）</p><pre class=\"qn-draft\" id=\"qn-draft\">" + esc(draft) + '</pre><button type="button" class="qn-copy" data-copy-from="qn-draft">下書きをコピー</button>';
  h += '<p class="sn-foot">時間・単価は一般的な考え方による目安。実際の見積りは、自社の時間単価・材料の仕入れ値・外注先の見積り・試し加工で確かめる。機械の詳しい選び方は' + a(D.g + "machine-selection/", "選定ナビ") + "。</p>";
  out.innerHTML = h;
}
function sync(){ ctl.forEach(function(c){ if(c[0].type === "checkbox") c[0].checked = !!c[1][c[2]]; else c[0].value = c[1][c[2]]; }); drawRows(); }
fb.addEventListener("click", function(){
  var r = readText(ft.value); matPriceSet = false; setPrice(); sync(); run();
  fr.innerHTML = (r.got.length ? '<p class="sn-rh">読み取った条件（下のフォームに入れた）</p><ul>' + r.got.map(function(x){ return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>" : "") +
    r.warn.map(function(x){ return '<p class="sn-rw">' + esc(x) + "</p>"; }).join("");
  var o = out.querySelector(".sn-h"); if(o && o.scrollIntoView && window.innerWidth < 760) fr.scrollIntoView({ block: "start", behavior: "smooth" });
});
fx.addEventListener("click", function(){ ft.value = D.example; fb.click(); });
setPrice(); sync(); run();
})();

/* ---------- figures drawn on demand: svg[data-src] (the glossary list) ----------
   the box, label and caption are already in the page; the drawing (JSON string of the svg's inside) is fetched when it comes near */
(function(){
"use strict";
var L = document.querySelectorAll("svg[data-src]"); if(!L.length) return;
function get(s){ if(!s.getAttribute("data-src")) return; var u = s.getAttribute("data-src"); s.removeAttribute("data-src");
  fetch(u).then(function(r){ if(!r.ok) throw 0; return r.json(); }).then(function(b){ s.innerHTML = b; }).catch(function(){ s.setAttribute("data-src", u); }); }
if(!("IntersectionObserver" in window)){ Array.prototype.forEach.call(L, get); return; }
var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ io.unobserve(e.target); get(e.target); } }); }, { rootMargin: "900px 0px" });
Array.prototype.forEach.call(L, function(s){ io.observe(s); });
window.addEventListener("beforeprint", function(){ Array.prototype.forEach.call(document.querySelectorAll("svg[data-src]"), get); });
})();

/* ---------- copy a block of text: button[data-copy-from="<id>"] (e.g. a sample prompt on a landing page) ----------
   the button answers "コピーしました"; when the clipboard is refused, the text is selected so it can be copied by hand */
(function(){
"use strict";
document.addEventListener("click", function(ev){
  var b = ev.target.closest && ev.target.closest("button[data-copy-from]"); if(!b) return;
  var src = document.getElementById(b.getAttribute("data-copy-from")); if(!src) return;
  var label = b.getAttribute("data-label") || b.textContent; b.setAttribute("data-label", label);
  function done(m, ok){ b.textContent = m; b.classList.toggle("ok", ok); clearTimeout(b._t); b._t = setTimeout(function(){ b.textContent = label; b.classList.remove("ok"); }, 1800); }
  (navigator.clipboard ? navigator.clipboard.writeText(src.textContent) : Promise.reject()).then(function(){ done("コピーしました", true); }, function(){
    try { var r = document.createRange(); r.selectNodeContents(src); var s = getSelection(); s.removeAllRanges(); s.addRange(r); } catch(e){}
    done("選択しました", false); });
});
})();

/* ---------- long lists fold on phones (CLAUDE.md: 長い一覧の折りたたみ) ----------
   html.lf is set in <head> before the first paint, so the folded lists never jump.
   Everything stays in the HTML (search engines, the Markdown copies and print see all of it);
   a link to anything inside a fold opens it. Only at 760px or less (the CSS rules are inside that width). */
(function(){
"use strict";
var d = document, H = d.documentElement;
if(!H.classList.contains("lf") || !(window.matchMedia && matchMedia("(max-width:760px)").matches)) return;
var folds = [];
function btn(cls, txt){ var b = d.createElement("button"); b.type = "button"; b.className = cls; b.setAttribute("aria-expanded", "false"); b.textContent = txt; return b; }
function set(f, o){
  f.box.classList.toggle("open", o); f.b.setAttribute("aria-expanded", o ? "true" : "false");
  if(f.on) f.b.textContent = o ? f.on : f.off;
}
function reg(box, b, on){
  var f = { box: box, b: b, on: on, off: b.textContent }; folds.push(f);
  b.addEventListener("click", function(){
    var y = b.getBoundingClientRect().top, o = !box.classList.contains("open");
    set(f, o);
    if(!o){ var dy = b.getBoundingClientRect().top - y; if(dy < 0) scrollBy({ top: dy }); }   /* closing: the button stays under the finger */
  });
  return f;
}
/* glossary: per term (drawing and long text), per field (after 8 terms) */
d.querySelectorAll(".gt .gtb").forEach(function(b){ reg(b.closest(".gt"), b); });
d.querySelectorAll(".gcat > .fold-m").forEach(function(b){ reg(b.parentNode, b, "たたむ"); });
/* lists of uses: three per group */
d.querySelectorAll(".usys").forEach(function(box){
  var n = box.querySelectorAll(":scope > a.use").length; if(n < 5) return;
  var b = btn("fold-m", "残り" + (n - 3) + "件を表示"); box.appendChild(b); reg(box, b, "たたむ");
});
/* pages where a term appears: five */
d.querySelectorAll("ul.tocc").forEach(function(ul){
  var n = ul.children.length; if(n < 7) return;
  var b = btn("fold-m", "残り" + (n - 5) + "ページを表示"); ul.parentNode.insertBefore(b, ul.nextSibling); reg(ul, b, "たたむ");
});
/* guide groups: the name and the count, the list opens */
d.querySelectorAll(".hbg").forEach(function(g){
  var t = g.querySelector(":scope > .hbg-t"), l = g.querySelector(":scope > .hbg-l"); if(!t || !l) return;
  var b = btn("hbg-b", t.textContent), s = d.createElement("small"); s.textContent = l.querySelectorAll("a").length + "ページ";
  b.appendChild(s); t.textContent = ""; t.appendChild(b); reg(g, b);
});
/* footer: the notes behind one line that already says the point */
d.querySelectorAll(".foot .in > div").forEach(function(div){
  var p = div.querySelector(":scope > p:not(.lic)"); if(!p) return;
  div.classList.add("foot-n");
  var b = btn("foot-nb", "数値と図について（数値は目安・図は模式図）"); div.insertBefore(b, p); reg(div, b);
});
if(!folds.length) return;
/* a link, the table of contents or the address bar pointing inside a fold opens it */
function reveal(el){
  var hid = !el.offsetParent && getComputedStyle(el).position !== "fixed", hit = false;
  /* open the folds that hide it; a term that is linked to also shows its drawing. A field's own heading (the chips) opens nothing */
  folds.forEach(function(f){ if(f.box.contains(el) && !f.box.classList.contains("open") && (hid || f.box === el && el.classList.contains("gt"))){ set(f, true); hit = true; } });
  return hid && hit;
}
function fromHash(h, jump){
  if(!h || h.length < 2) return;
  var el; try { el = d.getElementById(decodeURIComponent(h.slice(1))); } catch(e){ return; }
  if(el && reveal(el) && jump) el.scrollIntoView({ block: "start" });
}
d.addEventListener("click", function(e){
  var a = e.target.closest && e.target.closest('a[href*="#"]'); if(!a) return;
  if(a.pathname === location.pathname && a.host === location.host) fromHash(a.hash, false);
}, true);
addEventListener("hashchange", function(){ fromHash(location.hash, true); });
fromHash(location.hash, true);
/* the glossary filter shows everything that matches (atlas.css: .gbody.q) */
var q = d.getElementById("gq"), gb = d.querySelector(".gbody");
if(q && gb) d.addEventListener("input", function(e){ if(e.target === q) gb.classList.toggle("q", !!q.value.trim()); }, true);
/* coming back to the page (the glossary's "back" link restores the scroll): open what was open */
var K = "fo:" + location.pathname;
var nav = (performance.getEntriesByType && performance.getEntriesByType("navigation")[0]) || {};
if(nav.type === "back_forward" || window.__glBack){
  try { var was = JSON.parse(sessionStorage.getItem(K) || "[]"); was.forEach(function(i){ if(folds[i]) set(folds[i], true); }); } catch(e){}
}
addEventListener("pagehide", function(){
  var o = []; folds.forEach(function(f, i){ if(f.box.classList.contains("open")) o.push(i); });
  try { if(o.length) sessionStorage.setItem(K, JSON.stringify(o)); else sessionStorage.removeItem(K); } catch(e){}
});
/* print: the CSS folds only on screens, nothing to do */
})();

/* ---------- quiz (確かめ問題): <div class="quiz" data-a="2"><p class="qq">…</p><ol class="qo"><li>…</li></ol><p class="qe">…</p></div>
   The choices become buttons; one tap shows right or wrong and the reason. Without the script the answer is simply printed. */
(function(){
"use strict";
var d = document;
d.querySelectorAll(".quiz[data-a]").forEach(function(q){
  var ans = +q.getAttribute("data-a"), lis = q.querySelectorAll(".qo > li"), qe = q.querySelector(".qe");
  if(!lis.length || !qe) return;
  qe.setAttribute("aria-live", "polite");
  lis.forEach(function(li, i){
    var b = d.createElement("button"); b.type = "button";
    var k = d.createElement("span"); k.className = "k"; k.textContent = (i + 1) + "．";
    var t = d.createElement("span"); while(li.firstChild) t.appendChild(li.firstChild);
    b.appendChild(k); b.appendChild(t); li.appendChild(b);
    b.addEventListener("click", function(){
      if(q.classList.contains("done")) return;
      lis[ans - 1].classList.add("ok"); if(i !== ans - 1) li.classList.add("ng");
      q.classList.add("done");
      lis.forEach(function(x){ x.querySelector("button").disabled = true; });
    });
  });
  q.classList.add("on");
});
})();
