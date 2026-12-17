"""Assemble the print edition: out/print.html, one .page per PDF page.

Run: python3 -I build.py   (from this folder; -I keeps Python from importing
anything from the working directory other than these modules, added below).
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from helpers import esc  # noqa: E402

OUT = os.path.join(HERE, "..", "out")
VERSION = "v0.50.0-beta"
BOOK = "Layer by Layer"


class Book:
    def __init__(self):
        self.pages = []      # dicts: html, cls, head_left, head_right, folio, anchors
        self.toc = []        # (level, title, anchor, page_index)

    def add(self, html, cls="", head=("", ""), folio=True, toc=None, anchor=None):
        index = len(self.pages)
        self.pages.append({"html": html, "cls": cls, "head": head, "folio": folio, "anchor": anchor})
        if toc:
            for level, title, anc in toc:
                self.toc.append((level, title, anc, index))
        return index

    def page_of(self, anchor):
        for level, title, anc, index in self.toc:
            if anc == anchor:
                return index + 1
        for i, p in enumerate(self.pages):
            if p["anchor"] == anchor:
                return i + 1
        raise KeyError(anchor)

    def render(self, css_href="../build/print.css"):
        body = []
        for i, p in enumerate(self.pages, 1):
            html = p["html"]
            if callable(html):
                html = html(self)
            head = ""
            if p["head"][0] or p["head"][1]:
                head = f'<div class="runhead"><span>{p["head"][0]}</span><span>{p["head"][1]}</span></div>'
            folio = ""
            if p["folio"]:
                folio = (f'<div class="folio"><span class="num">{i}</span>'
                         f'<span><a href="#contents">{BOOK}</a> · OpenLayer {VERSION}</span></div>')
            anchor = f' id="{p["anchor"]}"' if p["anchor"] else ""
            body.append(f'<section class="page {p["cls"]}"{anchor} data-page="{i}">{head}{html}{folio}</section>')
        return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>{BOOK}: the illustrated OpenLayer tutorial ({VERSION})</title>
<meta name="description" content="A playful, accurate tutorial for OpenLayer {VERSION}, the free, open-source plugin for Photoshop that drives a local ComfyUI.">
<link rel="stylesheet" href="{css_href}">
</head><body>
{"".join(body)}
</body></html>"""


def main(spike=False):
    import layout

    book = Book()
    layout.assemble(book)
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "print.html"), "w", encoding="utf-8") as fh:
        fh.write(book.render())
    with open(os.path.join(OUT, "toc.json"), "w", encoding="utf-8") as fh:
        json.dump([{"level": l, "title": t, "anchor": a, "page": i + 1} for l, t, a, i in book.toc], fh, indent=1)
    print(f"pages: {len(book.pages)}")


if __name__ == "__main__":
    main(spike="--spike" in sys.argv)
