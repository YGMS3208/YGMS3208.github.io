#!/usr/bin/env python3
"""Point og:image / twitter:image at the per-term and per-guide share cards in /og (made by og/make_cards.js)."""
import glob, os, re
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(SITE)
B = "https://ygms3208.github.io"
import shutil
# the card images live in tools/og/img (the site reset clears untracked files); copy them in
SRC = os.path.join(SITE, "tools", "og", "img")
for f in os.listdir(SRC):
    if f.endswith(".jpg"): shutil.copyfile(os.path.join(SRC, f), os.path.join("og", f))
n = 0
pairs = [(p, f"og/g-{p.split('/')[2]}.jpg") for p in glob.glob("machine-tools/glossary/*/index.html")]
pairs += [(p, f"og/h-{p.split('/')[2]}.jpg") for p in glob.glob("machine-tools/guide/*/index.html")]
for page, img in pairs:
    if not os.path.exists(img): continue
    s = open(page, encoding="utf-8").read()
    s2 = re.sub(r'(<meta property="og:image" content=")[^"]*(")', rf"\g<1>{B}/{img}\g<2>", s)
    s2 = re.sub(r'(<meta name="twitter:image" content=")[^"]*(")', rf"\g<1>{B}/{img}\g<2>", s2)
    if 'name="twitter:image"' not in s2: s2 = s2.replace('<meta name="twitter:card"', f'<meta name="twitter:image" content="{B}/{img}"><meta name="twitter:card"', 1)
    s2 = re.sub(r'(<meta property="og:image:alt" content=")[^"]*(")', lambda m: m.group(1) + (re.search(r"<title>([^｜<]*)", s2).group(1)) + "（製造工程図鑑）" + m.group(2), s2)
    if s2 != s: open(page, "w", encoding="utf-8").write(s2); n += 1
print("share cards on", n, "pages")
