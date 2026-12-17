"""The book's page order. Shared by the PDF build and the companion page."""

import pages_back as B
import pages_front as F
import pages_tool as T
from content_tools import BY_KEY, GENERATE_KEYS, TOOLS
from helpers import esc

PART3 = ["workflow"]  # tool-template chapters in Part 3 (Agent Bridge goes last)

EXTRA_SHOTS = [("S-INSTALL", "Install", "install"), ("S-QUEST", "First Image quest", "quest"),
               ("S-WALLET", "Prompt Wallet", "ch-keepers"), ("S-HISTORY", "History", "ch-keepers")]


def missions():
    m = [("install", "Plugged In: install the plugin", "install", 50),
         ("connect", "Hello, ComfyUI: status Ready", "connect", 50),
         ("starter", "Starter Pack: download the starter", "starter", 100),
         ("quest", "First Light: the First Image quest", "quest", 250)]
    for k in GENERATE_KEYS + ["workflow"]:
        t = BY_KEY[k]
        m.append((k, f'{t["mission"][0]}: {t["name"]}', f"ch-{k}", t.get("xp", 100)))
    m += [("setup", "Inventory: Setup", "ch-control-room", 50), ("settings", "Health Inspector: Settings", "ch-control-room", 50),
          ("wallet", "Pocket Money: Prompt Wallet", "ch-keepers", 50), ("layer-tools", "Special Delivery: Layer Tools", "ch-layer-tools", 50),
          ("agent-bridge", f'{BY_KEY["agent-bridge"]["mission"][0]}: Agent Bridge', "ch-agent-bridge", 100)]
    return m


def assemble(book):
    tools_head = lambda name: ("Part 2 · The tools", esc(name))
    book.add(F.cover(), cls="dark cover", folio=False, anchor="cover")
    book.add(F.welcome(), head=("Layer by Layer", "Welcome"), toc=[(0, "Before you begin", "welcome"), (1, "Welcome and how to use this guide", "welcome")])
    book.add(F.contents_page, head=("Layer by Layer", "Contents"), anchor="contents")
    book.add(F.cast_page(BY_KEY), head=("Layer by Layer", "The cast"), toc=[(1, "Meet the Layerlings", "cast")])

    book.add(F.fits_together(), head=("Part 1 · Getting started", "How it fits together"),
             toc=[(0, "Part 1 · Getting started", "part-1"), (1, "How it fits together · what you need", "part-1")])
    book.add(F.install_page(), head=("Part 1 · Getting started", "Install"), toc=[(1, "Install the plugin", "install")])
    book.add(F.connect_page(), head=("Part 1 · Getting started", "Connect"), toc=[(1, "Start ComfyUI and connect", "connect")])
    book.add(F.starter_page(), head=("Part 1 · Getting started", "The starter model"), toc=[(1, "Get the starter model", "starter")])
    q1, q2 = F.quest_pages()
    book.add(q1, head=("Part 1 · The quest", "Your First Image"), toc=[(1, "Quest: Your First Image", "quest")])
    book.add(q2, head=("Part 1 · The quest", "Debrief"))
    book.add(F.tour_anatomy(), head=("Part 1 · Panel tour", "Anatomy"), toc=[(1, "Panel tour: anatomy of a tool screen", "tour")])
    book.add(F.tour_home(TOOLS), head=("Part 1 · Panel tour", "Home"), toc=[(1, "Home, Preview panel and themes", "tour-home")])
    book.add(F.which_tool(), head=("Part 1 · Panel tour", "Which tool?"), toc=[(1, "Which tool do I need?", "which-tool")])

    first = True
    for n, k in enumerate(GENERATE_KEYS, 1):
        ch = BY_KEY[k]
        toc = [(1, f'{n:02d} · {ch["name"]}: {ch["title"]}', f"ch-{k}")]
        if first:
            toc.insert(0, (0, "Part 2 · The tools", f"ch-{k}"))
            first = False
        book.add(T.opener(ch, n), cls="opener", toc=toc)
        book.add(T.walkthrough(ch, n), head=tools_head(ch["name"]))

    n = len(GENERATE_KEYS)
    ch = BY_KEY["workflow"]
    n += 1
    book.add(T.opener(ch, n), cls="opener", toc=[(0, "Part 3 · Workflow, helpers and the bridge", "ch-workflow"), (1, f'{n:02d} · Workflow: {ch["title"]}', "ch-workflow")])
    book.add(T.walkthrough(ch, n), head=("Part 3 · Workflow", "Workflow"))
    book.add(B.control_room_1(), head=("Part 3 · The control room", "Setup"), toc=[(1, "The control room: Setup", "ch-control-room")])
    book.add(B.control_room_2(), head=("Part 3 · The control room", "Settings · Workflow Presets"), toc=[(2, "Settings and Workflow Presets", "ch-control-room")])
    book.add(B.keepers_1(), head=("Part 3 · The keepers", "History · Wallet · Enhance"), toc=[(1, "The keepers: History, Prompt Wallet, Enhance", "ch-keepers")])
    book.add(B.keepers_2(), head=("Part 3 · The keepers", "Layer Tools"), toc=[(1, "Layer Tools and little helpers", "ch-layer-tools")])
    ch = BY_KEY["agent-bridge"]
    n += 1
    book.add(T.opener(ch, n), cls="opener", toc=[(1, f'{n:02d} · Agent Bridge: {ch["title"]}', "ch-agent-bridge")])
    book.add(T.walkthrough(ch, n), head=("Part 3 · Agent Bridge", "Agent Bridge (MCP)"))

    book.add(B.speed_page(), head=("Part 4 · Reference", "Speed & size"), toc=[(0, "Part 4 · Reference", "speed"), (1, "The speed & size card", "speed")])
    for i, pg in enumerate(B.field_guide_pages()):
        book.add(pg, head=("Part 4 · Reference", "Field guide"), toc=[(1, "Ranger's Field Guide (troubleshooting)", "field-guide")] if i == 0 else None)
    for i, pg in enumerate(B.glossary_pages()):
        book.add(pg, head=("Part 4 · Reference", "Glossary"), toc=[(1, "Lexi's Glossary", "glossary")] if i == 0 else None)

    def confirm(book):
        shots = [(t["shot"][0], t["name"], book.page_of(f'ch-{t["key"]}') + 1) for t in [BY_KEY[k] for k in GENERATE_KEYS + ["workflow", "agent-bridge"]]]
        shots += [(s, name, book.page_of(a)) for s, name, a in EXTRA_SHOTS]
        return B.to_confirm(sorted(shots, key=lambda r: r[2]))
    book.add(confirm, head=("Part 4 · Reference", "To confirm"), toc=[(1, "To confirm (and the screenshot list)", "to-confirm")])

    def answers(which):
        def f(book):
            pages = {t["key"]: book.page_of(f'ch-{t["key"]}') + 1 for t in TOOLS}
            order = [BY_KEY[k] for k in GENERATE_KEYS + ["workflow", "agent-bridge"]]
            return B.answer_pages(order, pages)[which]
        return f
    book.add(answers(0), head=("Part 4 · Reference", "Answer key"), toc=[(1, "Answer key", "answers")])
    book.add(answers(1), head=("Part 4 · Reference", "Answer key"))
    book.add(B.checklist(missions()), head=("Part 4 · Reference", "Final checklist"), toc=[(1, "Final checklist", "checklist")])
    book.add(B.certificate(), cls="dark", folio=False, toc=[(1, "Your certificate", "certificate")])
    book.add(B.back_cover(), cls="dark", folio=False)
