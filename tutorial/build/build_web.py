"""Build the companion interactive HTML from the same pages as the PDF.

Reads out/print.html (made by build.py), turns the PDF's form-field stand-ins
into real inputs, adds answer reveals, filters, a progress meter and a
printable certificate, inlines subset WOFF2 fonts, and writes one
self-contained file: out/OpenLayer-Tutorial-Companion.html.

Progress is kept in the browser's localStorage only; nothing is sent anywhere.
Run after build.py:  python3 -I build_web.py
"""
import base64
import html as H
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fontTools import subset  # noqa: E402
from fontTools.ttLib import TTFont  # noqa: E402

import content_tools  # noqa: E402
from build import BOOK, VERSION  # noqa: E402
from helpers import LINKS  # noqa: E402

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "out")
FONTS = os.path.join(ROOT, "fonts")


def subset_font(path, text):
    font = TTFont(path)
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["*"]
    opts.name_IDs = ["*"]
    opts.notdef_outline = True
    s = subset.Subsetter(opts)
    s.populate(text=text)
    s.subset(font)
    buf = io.BytesIO()
    font.flavor = "woff2"
    font.save(buf)
    return base64.b64encode(buf.getvalue()).decode()


def main():
    src = open(os.path.join(OUT, "print.html"), encoding="utf-8").read()
    css = open(os.path.join(HERE, "print.css"), encoding="utf-8").read()
    toc = json.load(open(os.path.join(OUT, "toc.json"), encoding="utf-8"))

    # ---- form fields -> real inputs
    def chk(m):
        name, label = m.group(1), m.group(2)
        return f'<input type="checkbox" class="ff-check" data-name="{name}" aria-label="{label or name}">'
    src = re.sub(r'<span class="ff-check" data-ff="check" data-name="([^"]*)" aria-label="([^"]*)"></span>', chk, src)

    answers = {}
    for t in content_tools.TOOLS:
        for i, (_q, a) in enumerate(t["selfcheck"], 1):
            answers[f"selfcheck.{t['key']}.{i}"] = a

    def txt(m):
        cls, multi, name, label = m.group(1), m.group(2), m.group(3), m.group(4)
        tag = (f'<textarea class="{cls}" data-name="{name}" aria-label="{label}" rows="2"></textarea>' if multi == "1"
               else f'<input type="text" class="{cls}" data-name="{name}" aria-label="{label}" autocomplete="off">')
        if name in answers:
            tag += f'<details class="reveal"><summary>Show answer</summary><span>{answers[name]}</span></details>'
        return tag
    src = re.sub(r'<span class="(ff-text[^"]*)" data-ff="text" data-multiline="(\d)" data-name="([^"]*)" aria-label="([^"]*)"></span>', txt, src)

    # XP for the final checklist rows (mirrors of the missions)
    src = re.sub(r'(<input type="checkbox" class="ff-check" data-name="final\.[^"]*")([^>]*>)(.*?<span class="xp">\+(\d+)</span>)',
                 lambda m: f'{m.group(1)} data-xp="{m.group(4)}"{m.group(2)}{m.group(3)}', src)

    # checklist rows are <a> links: clicking the box must not jump
    src = src.replace('<a class="cl" href=', '<a class="cl" data-href=')

    # filters for the glossary and the field guide
    src = re.sub(r'(<h1 class="display" id="glossary"[^>]*>.*?</h1>)',
                 r'\1<input type="search" class="filter" data-filter=".gl" placeholder="Filter the glossary: try “VAE” or “port”…" aria-label="Filter the glossary">', src, count=1, flags=re.S)
    src = re.sub(r'(<h1 class="display" id="field-guide"[^>]*>.*?</h1>)',
                 r'\1<input type="search" class="filter" data-filter=".fg" placeholder="Filter the field guide: paste the message you see…" aria-label="Filter the field guide">', src, count=1, flags=re.S)

    # external links open in a new tab
    src = re.sub(r'<a ([^>]*href="https?://)', r'<a target="_blank" rel="noopener" \1', src)

    body = re.search(r"<body>(.*)</body>", src, re.S).group(1)

    # ---- fonts: subset to the characters the guide uses
    text = H.unescape(re.sub(r"<[^>]+>", " ", body)) + "".join(chr(c) for c in range(32, 127)) + "’“”…–—•›×²✓"
    faces = [
        ("Fraunces", "Fraunces[SOFT,WONK,opsz,wght].ttf", "100 900", "normal"),
        ("Fraunces", "Fraunces-Italic[SOFT,WONK,opsz,wght].ttf", "100 900", "italic"),
        ("Source Sans 3", "SourceSans3[wght].ttf", "200 900", "normal"),
        ("Source Sans 3", "SourceSans3-Italic[wght].ttf", "200 900", "italic"),
        ("JetBrains Mono", "JetBrainsMono-Regular.ttf", "400", "normal"),
        ("JetBrains Mono", "JetBrainsMono-Bold.ttf", "700", "normal"),
    ]
    ff = ""
    for fam, f, w, st in faces:
        b64 = subset_font(os.path.join(FONTS, f), text)
        ff += f'@font-face {{ font-family: "{fam}"; src: url(data:font/woff2;base64,{b64}) format("woff2"); font-weight: {w}; font-style: {st}; font-display: swap; }}\n'
    css = re.sub(r"@font-face \{[^}]*\}\n?", "", css)

    # ---- sidebar
    items = ""
    for e in toc:
        lvl = e["level"]
        items += f'<a class="nav-l{lvl}" href="#{e["anchor"]}" data-anchor="{e["anchor"]}"><span>{H.escape(e["title"])}</span></a>'
    links = "".join(f'<a href="{LINKS[k]}" target="_blank" rel="noopener">{t}</a>' for k, t in
                    [("repo", "GitHub repository"), ("releases", "Releases"), ("getting-started", "Getting started"),
                     ("model-guide", "Model guide"), ("discussions", "Discussions"), ("issues", "Report an issue")] if k in LINKS)

    web_css = open(os.path.join(HERE, "web.css"), encoding="utf-8").read()
    web_js = open(os.path.join(HERE, "web.js"), encoding="utf-8").read()

    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{BOOK}: interactive companion (OpenLayer {VERSION})</title>
<meta name="description" content="Interactive companion to Layer by Layer, the illustrated tutorial for OpenLayer {VERSION}, the free, open-source plugin for Photoshop that drives a local ComfyUI.">
<style>
{ff}
{css}
{web_css}
</style>
</head><body class="web">
<aside class="side-nav" aria-label="Contents">
  <div class="sn-head"><b>{BOOK}</b><span>OpenLayer {VERSION} · interactive companion</span></div>
  <div class="meter" aria-live="polite"><div class="meter-row"><span>Missions</span><b id="m-count">0 / 0</b></div>
    <div class="bar"><i id="m-bar"></i></div><div class="meter-row"><span>XP</span><b id="m-xp">0</b></div>
    <div class="meter-row small"><span>Saved in this browser only</span><button type="button" id="reset">Reset</button></div></div>
  <nav class="sn-toc">{items}</nav>
  <div class="sn-links"><a class="pdf" href="OpenLayer-Tutorial.pdf" download>Download the PDF</a>{links}</div>
</aside>
<button class="nav-toggle" type="button" aria-label="Show contents">☰ Contents</button>
<main class="book">
{body}
</main>
<div class="toast" id="toast" role="status"></div>
<script>
{web_js}
</script>
</body></html>"""
    dest = os.path.join(OUT, "OpenLayer-Tutorial-Companion.html")
    open(dest, "w", encoding="utf-8").write(page)
    print(f"wrote {dest}: {len(page) / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
