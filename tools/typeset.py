#!/usr/bin/env python3
"""Typesetting of the display headings, run after every step that writes or compares text (seo.py, geo.py).
- a line breaks only between phrases (BudouX puts <wbr> between them; the stylesheet keeps the rest together), so a long
  heading never splits in the middle of a word on a phone, in any browser
- a title of the form 「主題：内容」 is set as a title with a smaller second line; the text itself does not change
Idempotent. Needs: pip install budoux"""
import glob, html, os, re
import budoux

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
P = budoux.load_default_japanese_parser()
KANA = r"[ァ-ヺー]"; KANJI = r"[一-鿿々]"

TAIL = "マシン|ケース|ロッド|ディスク|ロータ|メンバ|ナックル|ウインドシールド|パネル|ギヤ|プラスチック|ハウジング|エンジニアリング"   # long katakana compounds may break here

def phrases(t):
    """phrases of a heading; a long compound may also break between kanji and katakana, or after a middle dot"""
    out = []; t = re.sub(r"(?<=[^\0（「])(?=（)", "\0", t); words = []
    for q in t.split("\0"):                          # a short bracket stays in one piece
        m = re.match(r"（[^）]{1,11}）", q)
        words += [m.group(0)] + P.parse(q[m.end():]) if m and q[m.end():] else [q] if m else P.parse(q)
    for w in words:
        w = re.sub(r"([・：、／])(?=[^\s」）])", "\\1\0", w)
        for x in w.split("\0"):
            if len(x) > 7: x = re.sub(rf"(?<=向け)(?=[^\0])|(?<={KANJI})(?={KANA}{{3}})|(?<={KANA}{{3}})(?={KANJI}{{2}})|(?<={KANA}{{4}})(?={TAIL})", "\0", x)
            out += x.split("\0")
    # nothing may start a line that belongs to the word before it
    res = []
    for x in out:
        if res and (re.match(r"[・：、。）」』？！ーァィゥェォッャュョ]", x) or re.search(r"[（「『]$", res[-1]) or (res[-1][-1] in "）」" and re.match(r"[ぁ-ん]{1,3}$", x))): res[-1] += x
        elif x: res.append(x)
    return res

def mark(inner):
    """<wbr> between the phrases of each run of text; tags are left alone"""
    parts = re.split(r"(<[^>]+>)", inner)
    for i in range(0, len(parts), 2):
        t = html.unescape(parts[i])
        if len(t) > 5 and re.search(r"[ぁ-ヺ一-鿿]", t): parts[i] = "<wbr>".join(html.escape(x, quote=False) for x in phrases(t))
    # browsers may break after a closing bracket even so: keep the particle that follows on the same line
    for i in range(0, len(parts), 2): parts[i] = re.sub(r"([）」])([ぁ-ん]{1,3})(?=<wbr>|$)", r'<span class="kp">\1\2</span>', parts[i])
    return "".join(parts)

HEAD = re.compile(r'<(h1|h2)\b([^>]*)>(.*?)</\1>|<(p|h3)( class="(?:d1|d2|d3)\b[^>]*|(?<=h3)[^>]*)>(.*?)</\4>', re.S)

def fix(m):
    tag, attr, inner = (m.group(1), m.group(2), m.group(3)) if m.group(1) else (m.group(4), m.group(5), m.group(6))
    if "<wbr>" in inner or "<svg" in inner or 'class="ln"' in inner or 'class="nw"' in inner: return m.group(0)
    if "lp-kick" in attr: return m.group(0)
    if tag == "h1" and "<" not in inner and "kicker" not in attr:
        a, sep, b = inner.partition("：")
        if sep and 3 <= len(a) <= 22 and len(b) >= 4:
            return f'<h1{attr}>{mark(a)}<span class="h1c">：</span><span class="h1s">{mark(b)}</span></h1>'
    return f"<{tag}{attr}>{mark(inner)}</{tag}>"

if __name__ == "__main__":
    n = k = 0
    for p in glob.glob("**/*.html", recursive=True):
        if p.startswith(("tools/", "_preview")): continue
        s = open(p, encoding="utf-8").read(); i = s.find("<main"); j = s.find("</main>")
        if i < 0: continue
        body = HEAD.sub(fix, s[i:j])
        if body != s[i:j]:
            open(p, "w", encoding="utf-8").write(s[:i] + body + s[j:]); n += 1; k += body.count('class="h1s"')
    print(f"typeset: phrases marked on {n} pages, {k} two-line titles")
