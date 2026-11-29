// Render share cards (1200x630) from og/cards.json into /og. Run: node tools/og/make_cards.js  (needs Playwright)
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const T = path.dirname(__dirname), OUT = path.join(__dirname, 'img');
const cards = JSON.parse(fs.readFileSync(path.join(__dirname, 'cards.json'), 'utf8'));
const font = 'file://' + path.join(T, 'font', 'zen-old-mincho-japanese-600-normal.woff2');
const only = process.argv[2];
const esc = s => String(s || '').replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
const html = c => `<!doctype html><html lang="ja"><head><meta charset="utf-8"><style>
@font-face{font-family:M;src:url(${font}) format('woff2')}
*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;background:linear-gradient(135deg,#1a1a1b,#0e0e0f);color:#f4f2ec;font-family:"Hiragino Sans","Noto Sans CJK JP","WenQuanYi Zen Hei",sans-serif;position:relative;overflow:hidden}
.l{position:absolute;left:72px;top:64px;width:520px;bottom:64px;display:flex;flex-direction:column}
.e{font-size:15px;letter-spacing:.18em;color:#a5a29a}
.t{text-wrap:balance;font-family:M,serif;font-size:${c.title.length > 12 ? 48 : c.title.length > 8 ? 54 : c.title.length > 5 ? 64 : 76}px;line-height:1.22;margin-top:26px;letter-spacing:.02em}
.s{font-size:22px;line-height:1.55;color:#d5d1c7;margin-top:22px}
.b{margin-top:auto;display:flex;align-items:center;gap:14px}.b i{width:30px;height:30px;border-radius:50%;background:conic-gradient(#f4f2ec 0 25%,#111 0 50%,#f4f2ec 0 75%,#111 0);box-shadow:0 0 0 2px #f4f2ec}
.b b{font-size:20px;letter-spacing:.08em}.b small{display:block;font-size:11px;letter-spacing:.34em;color:#8f8c84;margin-top:4px}
.r{position:absolute;right:48px;top:48px;width:552px;bottom:48px;border-radius:26px;background:#f1efe9;color:#1a1916;padding:44px 46px;display:flex;flex-direction:column}
.r h2{font-size:15px;letter-spacing:.16em;color:#b8401f;font-weight:600}
.r ul{list-style:none;padding:0;margin-top:22px;display:flex;flex-direction:column;gap:14px}
.r li{font-size:${c.lines.length > 1 ? 23 : 30}px;line-height:1.55;${c.lines.length > 1 ? 'padding-left:22px;position:relative' : ''}}
.r li::before{${c.lines.length > 1 ? 'content:"";position:absolute;left:0;top:.7em;width:8px;height:2px;background:#25459a' : ''}}
.r .d{margin-top:22px;padding-top:18px;border-top:1px solid #d8d4ca;font-size:18px;line-height:1.7;color:#3a3833}.r .f{margin-top:auto;font-size:16px;color:#6e6b63}.bar{position:absolute;left:0;top:0;height:6px;width:180px;background:#b8401f}
</style></head><body><i class="bar"></i><div class="l"><p class="e">${esc(c.eyebrow)}</p><h1 class="t">${esc(c.title)}</h1><p class="s">${esc(c.sub)}</p>
<div class="b"><i></i><div><b>製造工程図鑑</b><small>MANUFACTURING ATLAS</small></div></div></div>
<div class="r"><h2>${esc(c.panel)}</h2><ul>${c.lines.map(l => '<li>' + esc(l) + '</li>').join('')}</ul>${c.detail ? '<p class="d">' + esc(c.detail) + '</p>' : ''}${c.foot ? '<p class="f">別名：' + esc(c.foot) + '</p>' : ''}</div></body></html>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1200, height: 630}});
  let n = 0;
  for (const c of cards) {
    if (only && !c.file.includes(only)) continue;
    await p.setContent(html(c), {waitUntil: 'load'}); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({path: path.join(OUT, c.file), type: 'jpeg', quality: 82}); n++;
  }
  await b.close(); console.log('cards:', n);
})();
