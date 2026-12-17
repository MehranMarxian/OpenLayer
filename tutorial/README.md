# Layer by Layer: the illustrated OpenLayer tutorial

Source for the tutorial PDF and its interactive companion, published at
`docs/tutorial/OpenLayer-Tutorial.pdf` and `docs/tutorial/index.html`
(https://mehran-ahmadi.com/OpenLayer/tutorial/). Written against **v0.50.0-beta** (commit `f058a8c`).

## Rebuild

```
cd tutorial/build
npm ci                                  # pdf-lib, for the fillable fields
pip install fonttools brotli pypdf      # font subsetting and PDF checks
./build_all.sh                          # builds, checks, copies to docs/tutorial/
```

Needs Python 3.10+, Node 20+, and Playwright's Chromium (`require("playwright")` must resolve).
`make_pdf.mjs` exits non-zero if any page overflows its live area, if content runs under a pinned
self-check or glance strip, if the PDF page count drifts from the HTML, or if two fields share a name.

## Where things are

| File | What it holds |
|---|---|
| `build/content_tools.py` | Every tool chapter: story, steps, panel diagram, tips, self-check answers |
| `build/pages_front.py`, `pages_back.py`, `pages_tool.py` | Page layouts: front matter, Part 1, Parts 3 and 4, tool spreads |
| `build/layout.py` | Page order |
| `build/mascots.py` | The Layerlings (SVG) |
| `build/helpers.py` | Links, icons, UI chips, form-field stand-ins |
| `build/print.css` | The design system (palette from the panel's own CSS) |
| `build/web.css`, `web.js`, `build_web.py` | Companion HTML: sidebar, progress, saved answers, filters |
| `fonts/` | Fraunces, Source Sans 3, JetBrains Mono, with their OFL licences |

## Updating for a new release

Every UI label in the guide must exist verbatim in `src/`. Before rebuilding for a new version,
check button names, preset ids and model filenames against `src/ui/appMarkup.ts`,
`src/comfy/presetRegistry.ts` and the CHANGELOG, bump `VERSION` in `build/build.py`, and review
the "To confirm" page in `build/pages_back.py`.
