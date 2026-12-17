"""Inspect the finished PDF: links (internal vs external), form fields, outline.

python3 -I verify_pdf.py <file.pdf>
"""

import sys
from collections import Counter

from pypdf import PdfReader


def main(path):
    r = PdfReader(path)
    internal, external, widgets = Counter(), Counter(), 0
    bad_dest = []
    urls = set()
    named = r.named_destinations if hasattr(r, "named_destinations") else {}
    for i, page in enumerate(r.pages, 1):
        for a in page.get("/Annots") or []:
            a = a.get_object()
            sub = a.get("/Subtype")
            if sub == "/Link":
                act = a.get("/A")
                act = act.get_object() if act is not None else None
                if act is not None and act.get("/S") == "/URI":
                    external[i] += 1
                    urls.add(str(act.get("/URI")))
                elif a.get("/Dest") is not None or (act is not None and act.get("/S") == "/GoTo"):
                    internal[i] += 1
                    dest = a.get("/Dest") if a.get("/Dest") is not None else act.get("/D")
                    if isinstance(dest, str) or hasattr(dest, "startswith"):
                        if str(dest) not in named:
                            bad_dest.append((i, str(dest)))
            elif sub == "/Widget":
                widgets += 1
    fields = r.get_fields() or {}
    kinds = Counter(str(f.get("/FT")) for f in fields.values())
    outline = r.outline

    def count_outline(items):
        n = 0
        for it in items:
            n += count_outline(it) if isinstance(it, list) else 1
        return n

    print(f"pages: {len(r.pages)}")
    print(f"internal links: {sum(internal.values())} on {len(internal)} pages; external links: {sum(external.values())} ({len(urls)} distinct URLs)")
    print(f"named destinations: {len(named)}; unresolved internal destinations: {len(bad_dest)} {bad_dest[:5]}")
    print(f"form fields: {len(fields)} {dict(kinds)}; widget annotations: {widgets}")
    print(f"outline entries: {count_outline(outline)}")
    if "-v" in sys.argv:
        for u in sorted(urls):
            print("  url:", u)


if __name__ == "__main__":
    main(sys.argv[1])
