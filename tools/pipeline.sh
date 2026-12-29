#!/usr/bin/env bash
# Regenerate the whole site from the base commit. Run from anywhere: bash tools/pipeline.sh
# Needs Python 3.9+ with fonttools and brotli and budoux (pip install fonttools brotli budoux).
set -e
cd "$(dirname "$0")"
python3 ilu_check.py               # illustrations must reach the level of the original drawings (stops here if not)
python3 build.py | tail -2        # reset the generated site to the base commit, design + motion layer, fonts, home page
python3 practice.py                # machine pages: spec meeting items, how to use, cautions, Q&A
python3 products.py                # machine elements and dies industry, parts / operations / equipment, menus, search, sitemaps
python3 industries.py              # more industries: aerospace, construction machinery, railway, medical, robots & semiconductor (industries_data.py)
python3 guides.py                  # guides (torque chart, interference, guideways, coolant, maintenance) and the physical-AI page
python3 handbook.py                # practical handbook: 11 guides with calculators, learning path, links (handbook*.py)
python3 mt_hub.py                 # machine-tool hub: short answer, all 18 types in one table, FAQ (search "工作機械")
python3 corrections.py             # fixes from the expert review that live only in generated pages
python3 structure_more.py          # structure figures: the saddle named (double-column, vertical lathe, CNC lathe)
python3 glossary.py > /dev/null    # glossary, term pages, in-text term links
python3 searchx.py                 # search index: glossary aliases, readings and English names
python3 m3d.py                     # 3D views (bundle from m3d/m3d.bundle.js; pages listed in m3d.py)
python3 callouts.py                # pin each callout number to the parts it names (callout_parts.json)
python3 social.py                  # official X account: footer, twitter:site, sameAs, about page
python3 profile.py                 # operator profile and site description on every page (about, home, JSON-LD)
python3 making.py                  # /making/ : how this atlas was made (the operator's note), shared .lp-* landing parts
python3 navmenu.py                 # menu links to the machine selection navigator
python3 figdefs.py                 # gradients of the explanatory figures (gx2d.py) on the pages that have them
python3 ogmeta.py                  # share cards for glossary terms and guides (images: og/make_cards.js)
python3 seo_boost.py                # search: one page per topic, usage sentences on glossary pages, FAQPage, non-blocking fonts
python3 geo.py pre                # AI search: how to cite and how AI may use the content (about page text)
python3 seo.py                    # shared CSS file, update dates only where the text changed
python3 geo.py                    # AI search / LLM: robots.txt, Markdown copies, Article data, glossary set, dataset, llms-full.txt
python3 typeset.py                 # headings break between phrases; 「主題：内容」 becomes a two-line title (after every text step)
python3 seo_audit.py               # SEO check of every page -> tools/seo-report.md (errors are listed there)
python3 fig_audit.py               # guide sections still explained with text only -> tools/figure-report.md (report only)
git -C .. reset -q                 # build.py checks out the base commit into the index; leave the index matching HEAD
