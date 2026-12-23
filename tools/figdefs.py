# -*- coding: utf-8 -*-
"""Shared gradients for the explanatory figures (gx2d.DEFS) go into the hidden <svg class="ildefs"> of the pages that have one of these figures (class "x-ill"),
next to the gradients of the isometric drawings. Runs after navmenu.py."""
import glob, os
from gx2d import DEFS
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
os.chdir(ROOT)
AT = '<svg class="ildefs"'
n = 0
for p in glob.glob("**/*.html", recursive=True):
    if p.startswith(("tools/", "node_modules/")): continue
    s = open(p, encoding="utf-8").read()
    if 'id="x-st"' in s or AT not in s or 'class="lab x-ill"' not in s: continue
    i = s.index("<defs>", s.index(AT)) + len("<defs>")
    open(p, "w", encoding="utf-8").write(s[:i] + DEFS + s[i:]); n += 1
print(f"figdefs: {n} pages")
