# -*- coding: utf-8 -*-
"""Menu links to the machine selection navigator (2026-12-04).
The base pages carry the menu; this step adds "選定ナビ" next to "工作機械の選び方" on every page and a pill on the home page.
The menu sits outside <main>, so the update dates do not change (seo.py looks at <main> only). Runs after profile.py."""
import glob, os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
os.chdir(ROOT)
NAV = "/machine-tools/guide/machine-selection/"
OLD = '<a href="/machine-tools/guide/">工作機械の選び方</a>'
NEW = OLD + f'<a href="{NAV}">工作機械の選定ナビ</a>'
PILL = '<a class="pill" href="/machine-tools/guide/">工作機械の選び方</a>'
changed = 0
for p in glob.glob("**/*.html", recursive=True):
    if p.startswith(("tools/", "node_modules/")): continue
    s = open(p, encoding="utf-8").read()
    if NAV + '">工作機械の選定ナビ' in s or OLD not in s and PILL not in s: continue
    t = s.replace(OLD, NEW)
    if p == "index.html": t = t.replace(PILL, PILL + f'<a class="pill" href="{NAV}">工作機械の選定ナビ</a>', 1)
    if t != s: open(p, "w", encoding="utf-8").write(t); changed += 1
assert os.path.exists("machine-tools/guide/machine-selection/index.html"), "navigator page missing"
print(f"navmenu: {changed} pages")
