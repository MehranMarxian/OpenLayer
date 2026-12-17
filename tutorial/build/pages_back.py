"""Part 3 helper chapters and Part 4 reference pages."""

import math

from helpers import (LINKS, badge, brand_icon_uri, check, code, esc, ext, field, intl, line_icon, mission, mock, shot,
                     steps, tile, tip, ui)
from mascots import mascot_svg, name_of

VERSION = "v0.50.0-beta"


def _hero(key, kicker, title, anchor, sub):
    return f"""<div class="hero">
  <div class="hero-m">{mascot_svg(key)}</div>
  <div><div class="kicker">{kicker}</div><h1 class="display" id="{anchor}" style="font-size:32pt;margin:1.5mm 0 2mm">{title}</h1><p class="lead">{sub}</p></div>
</div>"""


# ---------------------------------------------------------------- control room

def control_room_1():
    rows = [("Installed", "ready", "flux-2-klein-4b-fp8.safetensors", "models/diffusion_models/"),
            ("Wrong folder", "warn", "4x-UltraSharp.pth", "Found in models/checkpoints/ · goes in models/upscale_models/"),
            ("Missing", "err", "sam3.1_multiplex_fp16.safetensors", "Goes in models/checkpoints/ · Download 1.7 GB · Unlocks Select by Text")]
    rr = "".join(f'<div class="srow"><span class="pill {c}">{s}</span><div><code>{n}</code><span>{d}</span></div></div>' for s, c, n, d in rows)
    return f"""
<div class="inner">
  {_hero("setup", "Part 3 · The control room", "Setup: what you still need", "ch-control-room", "Spanner's job is simple: tell you exactly which file goes in which folder, and fetch it for you when it safely can.")}
  <div class="g2 mt3" style="grid-template-columns: 1fr 1fr; column-gap:8mm">
    <div>
      <h2 class="sec">Reading the Requirements list</h2>
      <div class="setupmock">{rr}</div>
      <p class="caption">Example rows, redrawn. Each row says Installed, Wrong folder or Missing, the folder it belongs in, its size and what it unlocks.</p>
      {steps(["Home › " + ui("Setup", "home") + ". It works with ComfyUI stopped, the state most people are in when they go looking.",
              "Click " + ui("Check Again") + " after you install or move anything.",
              "A <b>Missing</b> model row offers " + ui("Download") + " beside " + ui("Copy Link") + ". A <b>Wrong folder</b> row asks you to move the file (" + ui("Copy Folder Path") + " helps) rather than download a second copy.",
              "Custom node packs (add-ons) keep " + ui("Copy Link") + " and " + ui("Open") + ": install them through ComfyUI-Manager."])}
    </div>
    <div>
      <div class="card"><h3 class="box">{line_icon("ccx", size="3.6mm", stroke="#2b2b2b")} How Download behaves</h3>
      <ul class="small bul">
        <li>Asks first, naming the size, the destination folder and the download host.</li>
        <li>Downloads in resumable 8 MiB chunks, one model at a time, into <code>&lt;model&gt;.part</code>, which ComfyUI does not list.</li>
        <li>Checks a complete download against the SHA-256 Hugging Face publishes; a resumed one by size, and says which.</li>
        <li>Never fetches licence-gated weights for you (Flux dev, Flux Fill, Qwen-Image 2.1): it gives you the link to read the licence first.</li>
      </ul></div>
      <div class="card mt2"><h3 class="box">{line_icon("vram", size="3.6mm", stroke="#2b2b2b")} What will run well</h3>
      <p class="small">Rates each preset on published model sizes against the VRAM ComfyUI reports. It is an estimate, not a measurement, and an unpublished size reads as unknown rather than a guess.</p></div>
      <div class="card mt2"><h3 class="box">{line_icon("bridge", size="3.6mm", stroke="#2b2b2b")} Agent Bridge lives here too</h3>
      <p class="small">{ui("Turn Agent Bridge On")} and the <b>Bridge port</b>. See {intl("ch-agent-bridge", "the Agent Bridge chapter")}.</p></div>
      <div class="mt2">{mission("setup", "Inventory", "Click Check Again on Setup and find one Missing or Wrong folder row. Write down where the file belongs.", 50)}</div>
    </div>
  </div>
</div>"""


def control_room_2():
    settings = [("Check ComfyUI", "Is the server there? Ready, offline, or online on CPU only."),
                ("Find ComfyUI Active Port", "Scans the usual local ports (8188, 8000 for Comfy Desktop, 8190) and connects."),
                ("Detect GPU & Recommend Models", "Hardware advisor: GPU, total and free VRAM, a recommendation tier."),
                ("Check Workflow Health", "Grouped health cards per preset; names the exact missing file or node and its folder."),
                ("Copy Diagnostics", "Copies a setup report for a bug report. It sends nothing anywhere."),
                ("Save Settings", "Keeps your server URL and defaults."), ("Reset Defaults", "Back to factory settings.")]
    st = "".join(f'<div class="setrow">{ui(a)}<span>{b}</span></div>' for a, b in settings)
    return f"""
<div class="inner">
  <div class="g2" style="grid-template-columns: 1fr 1fr; column-gap:8mm">
    <div>
      <div class="mini-hero"><div class="mh-m">{mascot_svg("settings")}</div><div><div class="kicker">Part 3 · The control room</div><h2 class="sec" style="font-size:22pt">Settings</h2><p class="small muted">Cog keeps the ports, the diagnostics and the theme.</p></div></div>
      {st}
      <p class="small mt2">Also here: <b>ComfyUI server URL</b>, the <b>Status report</b> with a diagnostics line every tool mirrors to, and <b>Panel theme</b>.</p>
      <div class="mt2">{tip("Pro tip · Setup or Health?", "They overlap on purpose. <b>Setup</b> answers what you need and where it goes. <b>Check Workflow Health</b> answers whether a given preset can run right now.")}</div>
    </div>
    <div>
      <div class="mini-hero"><div class="mh-m">{mascot_svg("workflow-presets")}</div><div><div class="kicker">Part 3 · The control room</div><h2 class="sec" style="font-size:22pt">Workflow Presets</h2><p class="small muted">Index, the librarian, files every preset OpenLayer ships.</p></div></div>
      <p class="small">Home › {ui("Workflow Presets", "home")} (in the <b>Workflow</b> section) lists every built-in preset, 39 of them, with what each needs, its largest file and its full stack size. Filter chips narrow it down:</p>
      <div class="chips">{badge("Ready", "stable")} {badge("Experimental", "exp")} {badge("Missing setup", "lic")} {badge("Future / workflow JSON needed", "new")}</div>
      <p class="small mt2">Presets are developer-mapped: each points at a bundled ComfyUI graph and says which node gets your prompt, model, image and settings. To run a graph of your own, you no longer need any of that: use {intl("ch-workflow", "the Workflow screen")}.</p>
      <div class="card mt2"><h3 class="box">The five stacks</h3>
      <p class="small">Almost every preset sits on one of these. Install a stack once and every tool on it lights up.</p>
      <table class="mini wide"><tr><td><b>FLUX.2 Klein 4B</b></td><td>12.5 GB</td><td>Apache-2.0</td></tr>
      <tr><td><b>Z_image_Turbo</b></td><td>20.7 GB</td><td>ungated</td></tr>
      <tr><td><b>Krea-2 Turbo</b></td><td>18.6 GB</td><td>ungated</td></tr>
      <tr><td><b>Flux Fill</b></td><td>34.2 GB</td><td>non-commercial</td></tr>
      <tr><td><b>Qwen-Image 2.1</b></td><td>14.2 GB</td><td>research only</td></tr></table></div>
      <div class="mt2">{mission("settings", "Health Inspector", "Run Settings › Check Workflow Health and find one preset marked Ready and one that needs setup.", 50)}</div>
    </div>
  </div>
</div>"""


# ---------------------------------------------------------------- keepers

def keepers_1():
    return f"""
<div class="inner">
  {_hero("prompt-wallet", "Part 3 · The keepers", "History, Wallet and Enhance", "ch-keepers", "Wally hoards good prompts; Tock remembers every run of this session. Together they make sure nothing good gets lost.")}
  <div class="g3 mt3" style="column-gap:6mm">
    <div>
      <div class="kh">{tile("prompt-wallet", "sm")}<h2 class="sec">Prompt Wallet</h2></div>
      <p class="small">Beside every prompt box: <span class="dot save"></span> <b>green</b> saves the prompt, <span class="dot load"></span> <b>purple</b> loads one back. Hover a dot to read what it does.</p>
      <p class="small">Home › {ui("Prompt Wallet", "home")} opens the whole collection, with <b>Search saved prompts...</b> and, on each entry, {ui("Use")} {ui("Copy")} {ui("Pin")} {ui("Delete")}.</p>
      {mission("wallet", "Pocket Money", "Save three prompts, pin your favourite, and load it into a different tool with the purple dot.", 50)}
    </div>
    <div>
      <div class="kh">{tile("history", "sm")}<h2 class="sec">History</h2></div>
      <p class="small">Home › {ui("History", "home")}: <b>Recent generations</b> of the current session, with their settings. Each entry offers {ui("Preview")}, {ui("Import")} and {ui("Reuse Settings")}, which puts the tool's settings back as they were. {ui("Clear History")} empties it.</p>
      <p class="small muted">History is session memory. Layers themselves do not carry OpenLayer metadata yet.</p>
    </div>
    <div>
      <div class="kh"><span class="tile sm" style="background:#a8761f">{line_icon("enhance", stroke="#fff")}</span><h2 class="sec">Enhance Prompt</h2></div>
      <p class="small">The <span class="dot enh"></span> <b>amber</b> dot expands a short prompt into a longer, more descriptive one, locally, with SuperPrompt-v1 (308 MB) through ComfyUI-KJNodes. Same draft, same result, in under a second once warm.</p>
      <p class="small">It replaces the text in the box; undo (Ctrl+Z) brings your original back. It is a small model: it embellishes and sometimes invents detail (asked to expand “a lighthouse at dusk” it added a city). Treat it as a starting point.</p>
    </div>
  </div>
  <div class="g2 mt3" style="column-gap:8mm">
    {shot("S-WALLET", "The Prompt Wallet screen with a few saved prompts, one pinned, and the Use, Copy, Pin and Delete buttons visible.", "42mm")}
    {shot("S-HISTORY", "The History screen listing two runs from this session, one expanded with its settings and the Reuse Settings button.", "42mm")}
  </div>
</div>"""


def keepers_2():
    return f"""
<div class="inner">
  {_hero("layer-tools", "Part 3 · The keepers", "Layer Tools: the export desk", "ch-layer-tools", "Porter needs no model and no ComfyUI. It packs a layer, a selection or a mask into a PNG and carries it where you say.")}
  <div class="g2 mt3" style="grid-template-columns: 1fr 64mm; column-gap:8mm">
    <div>
      {steps(["Home › " + ui("Layer Tools", "home") + " (under <b>Tools &amp; History</b>).",
              "Under <b>Export</b> (PNG) there are three rows: <b>Active layer</b>, <b>Selection</b> and <b>Selection mask</b>. Each has its own two buttons.",
              "On the row you want, click " + ui("Save As…") + " to write a PNG file anywhere. This works with ComfyUI stopped.",
              "Or click that row's " + ui("Send to ComfyUI") + " to put the image in ComfyUI's <code>input</code> folder. The status says “Sent … to ComfyUI as … It can now be referenced by a workflow.”"])}
      <div class="warn small mt2">Send to ComfyUI does not build or run a workflow for you: reference the uploaded file from a Load Image node yourself, or use {intl("ch-workflow", "the Workflow screen")}, which uploads your capture for you.</div>
      <div class="mt3">{mission("layer-tools", "Special Delivery", "Export a selection's mask as a PNG with Save As…, then open it and check white is where you selected.", 50)}</div>
    </div>
    <div>{mock([("raw", '<div class="m-nav"><span class="m-back">Back to Tools</span><span class="m-title">Layer Tools</span></div>'),
               ("open",), ("sec", "Export", "PNG"),
               ("lbl", "Active layer", False, 2), ("btns", [("Save As…", "plain"), ("Send to ComfyUI", "plain")], 3),
               ("lbl", "Selection", False), ("btns", [("Save As…", "plain"), ("Send to ComfyUI", "plain")]),
               ("lbl", "Selection mask", False), ("btns", [("Save As…", "plain"), ("Send to ComfyUI", "plain")]), ("close",)])}
      <p class="mock-cap">Layer Tools, simplified. A Status section sits below.</p></div>
  </div>
  <h2 class="sec mt3">Little helpers worth knowing</h2>
  <div class="g3" style="column-gap:6mm">
    <div class="card small"><b>{ui("Cancel Generation")}</b> removes OpenLayer's own job from the ComfyUI queue, or interrupts it by name if it is running. Anything else on a shared ComfyUI is left alone.</div>
    <div class="card small"><b>Time limits.</b> 10 s for status checks, up to 2 minutes for uploads and downloads, 10 minutes for a whole generation. A frozen ComfyUI produces a message, not a frozen panel.</div>
    <div class="card small"><b>16 megapixels.</b> Captures are limited to 4096 × 4096 for now. Crop, use a smaller layer or a smaller selection.</div>
  </div>
</div>"""


# ---------------------------------------------------------------- speed card (static chart: one series, direct labels, log scale)

TIMINGS = [("Line art (Layer Maps, 768 × 512)", 0.7), ("Select by Text", 2), ("Remove Background", 2.2), ("Remove object (LaMa only)", 4),
           ("Depth map (Layer Maps, 768 × 512)", 3.0), ("Text to Image, Klein 1024²", 12), ("Remove object (LaMa + Klein)", 16),
           ("Camera Angle (after first run)", 22), ("Qwen-Image 2.1 edit", 25), ("Camera Angle, first run", 34), ("Unflatten, four layers", 120)]


def speed_page():
    data = sorted(TIMINGS, key=lambda t: t[1])
    x0, x1 = 60.0, 160.0
    lo, hi = math.log10(0.5), math.log10(150)
    sx = lambda v: x0 + (math.log10(v) - lo) / (hi - lo) * (x1 - x0)
    rows = ""
    for i, (label, v) in enumerate(data):
        y = 8 + i * 9
        w = sx(v) - x0
        val = "up to 4 s" if label.startswith("Remove object (LaMa only") else (f"{v:g} s" if v < 60 else "~2 min")
        rows += (f'<text x="{x0 - 2}" y="{y + 4.3}" text-anchor="end" font-size="3.3" fill="#2b2b2b">{esc(label)}</text>'
                 f'<rect x="{x0}" y="{y + 1}" width="{w:.1f}" height="4.6" rx="1" fill="#c99a1e"/>'
                 f'<text x="{x0 + w + 1.6:.1f}" y="{y + 4.4}" font-size="3.2" font-weight="700" fill="#2b2b2b">{val}</text>')
    ticks = ""
    for t, lab in [(1, "1 s"), (10, "10 s"), (60, "1 min"), (120, "2 min")]:
        x = sx(t)
        ticks += (f'<line x1="{x:.1f}" y1="6" x2="{x:.1f}" y2="{8 + len(data) * 9}" stroke="#d6cdb9" stroke-width=".3"/>'
                  f'<text x="{x:.1f}" y="{12 + len(data) * 9}" text-anchor="middle" font-size="3" fill="#6c665b">{lab}</text>')
    chart = f'<svg class="fig" viewBox="0 0 176 {16 + len(data) * 9}" font-family="Source Sans 3, sans-serif">{ticks}{rows}</svg>'
    stacks = [("FLUX.2 Klein 4B", 12.5, "Apache-2.0"), ("Krea-2 Turbo", 18.6, "ungated"), ("Z_image_Turbo", 20.7, "ungated"),
              ("Qwen-Image 2.1", 14.2, "research only"), ("Flux Fill", 34.2, "non-commercial"), ("Unflatten files", 30.0, "Apache-2.0"), ("Camera Angle files", 31.0, "Apache-2.0")]
    sb = "".join(f'<div class="fbar"><div class="fl"><b>{n}</b><span>{l}</span></div><div class="ft"><div class="fb{" r" if l in ("research only", "non-commercial") else ""}" style="width:{gb / 34.2 * 100:.1f}%"></div><span>{gb:g} GB</span></div></div>' for n, gb, l in stacks)
    return f"""
<div class="inner">
  <div class="kicker">Part 4 · Reference</div>
  <h1 class="display" id="speed" style="font-size:34pt;margin:2mm 0 2mm">The speed &amp; size card</h1>
  <p class="lead" style="max-width:150mm">How long things take and how much they weigh, as the repository measured them.</p>
  <div class="mt2">
    <div class="card"><h3 class="box">{line_icon("time", size="3.6mm", stroke="#2b2b2b")} Seconds per run (log scale)</h3>{chart}
      <p class="caption">One RTX 4070 Ti (12 GB), warm models, as reported in the README and CHANGELOG. Your card will differ; only this card was measured.</p></div>
    <div class="card mt3"><h3 class="box">{line_icon("disk", size="3.6mm", stroke="#2b2b2b")} Download size per stack (GB)</h3><div class="sizecols">{sb}</div>
      <p class="caption">Red bars carry licence limits. Shared files (the Qwen3 4B encoder, the Qwen2.5-VL encoder, the ae VAE) make real totals smaller: everything is about <b>196 GB</b> deduplicated, against about 431 GB without the sharing.</p></div>
  </div>
  <div class="g3 mt3" style="column-gap:5mm">
    <div class="stat"><b>39</b><span>built-in presets</span></div>
    <div class="stat"><b>16</b><span>tools in the Generate section</span></div>
    <div class="stat"><b>13</b><span>tools on the Agent Bridge</span></div>
  </div>
</div>"""


# ---------------------------------------------------------------- field guide

FIELD_GUIDE = [
    ("fg-connect", "The Unanswered Call", "The panel opens but ComfyUI does not connect. “Looking for ComfyUI...” or an offline status.",
     "ComfyUI is not running, or runs on another port.",
     "Start ComfyUI. Then Settings › " + ui("Find ComfyUI Active Port") + " (it scans 8188, 8000 and 8190). Check with <code>curl http://127.0.0.1:8188/system_stats</code>."),
    ("fg-port", "The Migrating Port", "It connected before an update and does not now.",
     "The default port moved from 8190 to 8188 in v0.25.",
     ui("Find ComfyUI Active Port") + " puts it back in one click, or type your address in ComfyUI server URL and " + ui("Save Settings") + "."),
    ("fg-cpu", "The Missing Card", "“ComfyUI is online, but on CPU only.”",
     "ComfyUI sees no graphics card (or was started with --cpu).",
     "Start ComfyUI on your GPU. Settings › Detect GPU &amp; Recommend Models should then name your card. No tool has been timed on CPU."),
    ("fg-timeout", "The Long Silence", "“ComfyUI did not answer … within 10 seconds. It may be frozen, still starting, or stuck on a node.”",
     "ComfyUI is busy loading, frozen, or stuck.",
     "Look at the ComfyUI window. Wait for it to finish starting, or restart it and try again."),
    ("fg-empty", "The Empty Shelf", "The checkpoint or model list is empty.",
     "ComfyUI had not fully started, or models are elsewhere.",
     "Click " + ui("Check ComfyUI") + " once ComfyUI has fully started. Confirm the models are installed and the server URL matches the running port."),
    ("fg-missing", "The Misplaced File", "Generate fails; a message names a model, a node or a folder.",
     "A model is missing or in the wrong folder (the most common cause). CheckpointLoaderSimple reads <code>models/checkpoints/</code>; UNETLoader reads <code>models/diffusion_models/</code>.",
     "Settings › " + ui("Check Workflow Health") + " names the file or node and where it belongs. Move the file, refresh ComfyUI, " + ui("Check ComfyUI") + "."),
    ("fg-nodoc", "The Missing Canvas", "“No document is open. Open a document before importing a result.”",
     "OpenLayer imports into the active document.",
     "Open or create a document, make it active, import again."),
    ("fg-busy", "The Busy Signal", "“OpenLayer is busy with … Wait for it to finish.”",
     "One run at a time, whether clicked or asked for by an agent.",
     "Wait, or " + ui("Cancel Generation") + ". Stop a live session before using other tools."),
    ("fg-prompt", "The Silent Prompt", "“Prompt required.”",
     "The prompt box is empty.",
     "Type a prompt. (Remove object (LaMa) and Workflow with its own prompt are the exceptions.)"),
    ("fg-size", "The Oversized Catch", "“This capture is … larger than OpenLayer's current 16-megapixel capture limit.”",
     "Captures are limited to 4096 × 4096 for now.",
     "Crop the document, use a smaller layer, or make a smaller selection, then capture again."),
    ("fg-plugin", "The Invisible Panel", "The plugin does not appear in Photoshop.",
     "Not installed, installed from another drive, or the Windows installer quirk.",
     "Check " + ui("Plugins", "menu") + " › " + ui("OpenLayer", "menu") + ". Keep the .ccx on the same drive as Photoshop. Use the installer command on the " + intl("install", "install page") + "."),
    ("fg-ps2024", "The Frozen Buttons", "On Photoshop 2024 the panel draws but no button responds.",
     "Older UXP (issue 127), fixed in v0.37.1.",
     "Install the latest .ccx (the Exchange listing carries v0.37.0). Please report how it goes on Photoshop 2024: it is unconfirmed for v0.50."),
    ("fg-mac", "The Blank Panel", "A macOS install gives a blank panel.",
     "Packages before v0.10.0-alpha had Windows-style paths.",
     "Use the current .ccx. macOS is still untested: reports welcome."),
    ("fg-layer1", "The Vanishing Layer 1", "The empty Layer 1 disappears on the first import into a new document.",
     "Photoshop's own behaviour: File › Place Embedded does the same.",
     "Nothing to fix. Paint something on Layer 1 first if you want to keep it."),
    ("fg-unflatten", "The Unsplittable Pancake", "Unflatten hands the picture back unchanged.",
     "The subject fills the frame; there is no front and back to find.",
     "Use a wider shot with a subject standing clear of the background."),
    ("fg-gguf", "The Quiet Add-on", "The Flux.2 dev (GGUF) preset says its nodes are missing although ComfyUI-GGUF is installed.",
     "The <code>gguf</code> Python package is missing inside ComfyUI's environment; the add-on then registers no nodes and gives no error.",
     "Install <code>gguf</code> in ComfyUI's Python environment and restart ComfyUI."),
    ("fg-vae", "The Short VAE", "Klein misbehaves after downloading flux2-vae from Setup before v0.38.",
     "Hugging Face re-uploaded the file at a new size; the old downloader stopped short.",
     "Delete <code>flux2-vae.safetensors</code> and download it again from Setup."),
    ("fg-preview", "The Still Preview", "No live sampler steps in the preview while generating.",
     "ComfyUI was started without previews.",
     "Start ComfyUI with <code>--preview-method auto</code>. The preview may flicker between steps."),
]


def field_guide_pages():
    pages = []
    per = [6, 6, 6]
    i = 0
    for pn, n in enumerate(per):
        cards = ""
        for anchor, name, sym, cause, fix in FIELD_GUIDE[i:i + n]:
            cards += (f'<div class="fg" id="{anchor}"><div class="fgh"><span class="fgn">{line_icon("warn", stroke="#a33b3b")}</span><b>{name}</b></div>'
                      f'<div class="fgr"><span>Sighting</span><div>{sym}</div></div><div class="fgr"><span>Why</span><div>{cause}</div></div>'
                      f'<div class="fgr fix"><span>Remedy</span><div>{fix}</div></div></div>')
        i += n
        head = ""
        if pn == 0:
            head = f"""<div class="hero" style="margin-bottom:4mm"><div class="hero-m">{mascot_svg("field-guide")}</div><div><div class="kicker">Part 4 · Reference</div>
<h1 class="display" id="field-guide" style="font-size:32pt;margin:1.5mm 0 2mm">Ranger's Field Guide</h1>
<p class="lead">Troubleshooting, catalogued like wildlife. Find the sighting that matches your screen, read why, apply the remedy. Messages in quotes are the panel's own words.</p></div></div>"""
        else:
            head = f'<div class="kicker">Part 4 · Field guide, continued</div><h2 class="sec" style="font-size:20pt;margin:1mm 0 4mm">More sightings</h2>'
        foot = ""
        if pn == len(per) - 1:
            foot = f"""<div class="card mt2"><h3 class="box">Still stuck? Call the rangers</h3><p class="small">Settings › {ui("Copy Diagnostics")} prepares a report (it sends nothing). Paste it into {ext("discussions", "GitHub Discussions")} or an {ext("issues", "issue")}, with your card, model and what you clicked. Testers on Photoshop 2024, macOS or a clean install: the {ext("tester", "tester report form")} helps the beta most.</p></div>"""
        pages.append(f'<div class="inner">{head}<div class="fggrid">{cards}</div>{foot}</div>')
    return pages


# ---------------------------------------------------------------- glossary

GLOSSARY = [
    ("alpha", "Alpha", "The transparency channel. “Real alpha” means a layer that is genuinely see-through, not a white background."),
    ("bridge", "Agent Bridge", "OpenLayer's MCP server: lets an AI client press the panel's own buttons. Off by default; lives in the repository."),
    ("node", "API format", "ComfyUI's machine-readable workflow (File › Export (API)). The Workflow screen also accepts a normal save."),
    ("capture", "Capture", "How a tool reads your document: the active layer, the visible canvas, or a selection."),
    ("ccx", ".ccx", "Adobe's plugin package. Double-click it and Creative Cloud installs it."),
    ("checkpoint", "Checkpoint", "A single model file holding the whole image model (SD 1.5, SDXL). Lives in models/checkpoints/."),
    ("denoise", "CFG", "How strictly the sampler follows the prompt. Klein runs at CFG 1."),
    ("node", "ComfyUI", "The free app that runs image models on your own graphics card. OpenLayer talks to it on 127.0.0.1."),
    ("addon", "Add-on (custom node)", "An extension for ComfyUI, installed once through ComfyUI-Manager, not downloaded into a models folder."),
    ("lineart", "ControlNet", "A guide model that makes generation follow a sketch, depth or edges (Sketch to Image)."),
    ("selection", "Crop & stitch", "Samples a masked area at a fixed 1024 and blends the patch back, so small masks on big documents still get detail."),
    ("denoise", "Denoise", "How far an image-to-image result may wander from its source. Low stays close."),
    ("checkpoint", "Diffusion model", "The image model alone, loaded by UNETLoader from models/diffusion_models/; needs its text encoder and VAE beside it."),
    ("flag", "Experimental", "Works, but is not yet dependable. Try it on a duplicate."),
    ("health", "Workflow Health", "Settings check that says whether each preset can run now, naming any missing file or node."),
    ("import", "Import Automatically", "A toggle that places every result as a layer without clicking Import to Layers."),
    ("lora", "LoRA / LCM LoRA", "A small add-on model that adjusts a bigger one. An LCM LoRA makes SD 1.5 fast enough for Live Painting."),
    ("mask", "Mask", "Black and white map of where to change: white repaints, black keeps."),
    ("bridge", "MCP", "Model Context Protocol: the standard way AI clients talk to tools."),
    ("layers", "Model stack", "The set of files one family needs (diffusion model + text encoder + VAE). Install once, many tools light up."),
    ("story", "Negative prompt", "What to avoid. Behind Show Negative Prompt."),
    ("port", "Port", "The number after the address. ComfyUI's default is 8188; Comfy Desktop uses 8000."),
    ("map", "Preset", "A built-in, tested workflow (39 ship). The Workflow picker lists them by id, e.g. txt2img-flux2-klein."),
    ("story", "Prompt", "The words that describe what you want."),
    ("licence", "Research licence", "Qwen-Image 2.1's terms: research and evaluation only, not commercial work."),
    ("seed", "Seed", "The number that makes a run repeatable. Empty means Random; Artist-Friendly Dark adds a Roll button."),
    ("selection", "Selection", "Photoshop's marching ants. Inpaint, Edit Image (Qwen) and Workflow can use one."),
    ("ccx", "Setup pack", "A release download with the requirements list and a downloader; it contains no model weights."),
    ("certificate", "Starter", "FLUX.2 Klein 4B: three files, 12.5 GB, Apache-2.0. One button in Setup."),
    ("denoise", "Steps", "How many sampling passes. Klein needs only a few."),
    ("story", "Text encoder", "The model that turns your prompt into numbers the image model understands."),
    ("plug", "UXP", "Adobe's plugin platform. It behaves differently from a web browser, which is why the panel is tested in Photoshop."),
    ("vram", "VAE", "Turns the model's internal picture into pixels and back."),
    ("gpu", "VRAM", "Your graphics card's memory. 8 GB minimum, 12 GB targeted."),
    ("node", "Workflow", "A ComfyUI graph of connected nodes. Also the name of the v0.50 screen that runs your own."),
]


def glossary_pages():
    items = sorted(GLOSSARY, key=lambda g: g[1].lstrip(".").lower())
    half = (len(items) + 1) // 2
    out = []
    for pn, chunk in enumerate((items[:half], items[half:])):
        cells = "".join(f'<div class="gl"><span class="gi">{line_icon(i if i != "lineart" else "quest", stroke="#ffd95c")}</span><div><b>{t}</b><span>{d}</span></div></div>' for i, t, d in chunk)
        head = (f'<div class="hero" style="margin-bottom:4mm"><div class="hero-m">{mascot_svg("glossary")}</div><div><div class="kicker">Part 4 · Reference</div>'
                f'<h1 class="display" id="glossary" style="font-size:32pt;margin:1.5mm 0 2mm">Lexi’s Glossary</h1><p class="lead">Every word this guide leans on, with an icon to find it by.</p></div></div>'
                if pn == 0 else '<div class="kicker">Part 4 · Glossary, continued</div><div style="height:4mm"></div>')
        out.append(f'<div class="inner">{head}<div class="glgrid">{cells}</div></div>')
    return out


# ---------------------------------------------------------------- to confirm

def to_confirm(shots):
    items = [
        ("macOS", "Untested. The guide gives Windows steps only where they differ (the installer quirk)."),
        ("Photoshop 2024 with v0.50", "Manifest minimum is Photoshop 25.0 (2024); last confirmed by a tester on v0.37.1."),
        ("A first image on a clean install", "Not yet confirmed on a machine other than the author's (CHANGELOG v0.50)."),
        ("CPU-only ComfyUI", "No tool has been timed; the guide gives no CPU timings."),
        ("Other graphics cards", "All timings are from one RTX 4070 Ti (12 GB). SeedVR2 limits for 16 and 24 GB are the repository's estimates."),
        ("Outpaint canvas growth", "The README says to enlarge the canvas in Photoshop; the panel's code pads the image by Left/Top/Right/Bottom and grows the canvas on import. The guide follows the code; please confirm in Photoshop."),
        ("Inpaint capture labels", "docs/getting-started.md says Capture Selection; the panel's buttons read Capture Visible and Capture Active Layer. The guide follows the panel."),
        ("Agent Bridge reach", "One README line says every generation tool except Live Painting is reachable; its own list and bridge/src/protocol.mjs give 13 tools (no Select by Text, Camera Angle or Workflow). The guide says 13."),
        ("Experimental labels", "Outpaint and Style Reference show as available cards on Home, but their presets and the README mark them experimental. The guide marks them experimental."),
        ("Stale notes in known-limitations.md", "It says Inpaint has four presets and Upscale has no generative option; the code has six Inpaint presets and SeedVR2."),
        ("Default theme", "Inferred from the markup (the panel starts in the compact theme)."),
        ("Live Painting latency", "Described as near real time; the only figures are from the Live Painting v2 design note, so none are quoted."),
        ("Exchange listing", "Carries v0.37.0 and is not shown in the EU; check before pointing readers there."),
    ]
    rows = "".join(f'<div class="tc">{check("confirm." + str(i), t)}<div><b>{esc(t)}</b><span>{d}</span></div></div>' for i, (t, d) in enumerate(items))
    shot_rows = "".join(f'<tr><td><code>{s}</code></td><td>{esc(t)}</td><td>{p}</td></tr>' for s, t, p in shots)
    return f"""
<div class="inner">
  <div class="kicker">Part 4 · Honesty page</div>
  <h1 class="display" id="to-confirm" style="font-size:32pt;margin:2mm 0 2mm">To confirm</h1>
  <p class="lead" style="max-width:155mm">What the repository could not confirm, and where its documents disagree. Nothing here was invented to fill the gap.</p>
  <div class="g2 mt2" style="grid-template-columns: 1.05fr .95fr; column-gap:7mm">
    <div class="tclist">{rows}</div>
    <div><div class="card"><h3 class="box">{line_icon("camera", size="3.6mm", stroke="#2b2b2b")} Screenshot shot list</h3>
      <table class="mini wide shots"><tr><th>ID</th><th>Tool</th><th>Page</th></tr>{shot_rows}</table>
      <p class="caption">Each placeholder describes the shot. All panel diagrams in this guide are drawn from the v0.50.0-beta markup, not photographed.</p></div></div>
  </div>
</div>"""


# ---------------------------------------------------------------- answer key

def answer_pages(tools, chapter_pages):
    blocks = []
    for t in tools:
        qa = "".join(f'<p class="small"><b>{i}.</b> {esc(a)}</p>' for i, (q, a) in enumerate(t["selfcheck"], 1))
        blocks.append(f'<div class="ak"><h3 class="box">{esc(t["name"])} <span class="muted">· p. {chapter_pages[t["key"]]}</span></h3>{qa}</div>')
    half = (len(blocks) + 1) // 2
    p1 = f'<div class="inner"><div class="kicker">Part 4 · Reference</div><h1 class="display" id="answers" style="font-size:32pt;margin:2mm 0 4mm">Answer key</h1><div class="akgrid">{"".join(blocks[:half])}</div></div>'
    p2 = f'<div class="inner"><div class="kicker">Answer key, continued</div><div style="height:4mm"></div><div class="akgrid">{"".join(blocks[half:])}</div></div>'
    return p1, p2


# ---------------------------------------------------------------- final checklist

def checklist(missions):
    rows = "".join(f'<a class="cl" href="#{a}">{check("final." + k, t)}<span class="t">{esc(t)}</span><span class="lead-dots"></span><span class="xp">+{xp}</span></a>' for k, t, a, xp in missions)
    total = sum(m[3] for m in missions)
    return f"""
<div class="inner">
  <div class="kicker">Part 4 · The end of the road</div>
  <h1 class="display" id="checklist" style="font-size:32pt;margin:2mm 0 2mm">Final checklist</h1>
  <p class="lead" style="max-width:155mm">Tick every mission you have completed. {total:,} XP is up for grabs; the certificate on the next page is yours whenever you decide you have earned it.</p>
  <div class="clgrid mt2">{rows}</div>
  <div class="g2 mt3" style="column-gap:7mm">
    <div class="card"><h3 class="box">I can now…</h3>
      <div class="side">{check("skill.connect", "connect")}<div>connect the panel to ComfyUI and read the status line</div></div>
      <div class="side">{check("skill.capture", "capture")}<div>capture a layer, the canvas or a selection</div></div>
      <div class="side">{check("skill.import", "import")}<div>generate, preview, import, and cancel a run</div></div>
      <div class="side">{check("skill.setup", "setup")}<div>find out what a tool needs with Setup and Workflow Health</div></div>
      <div class="side">{check("skill.licence", "licence")}<div>choose an Apache-2.0 model for client work</div></div></div>
    <div class="card"><h3 class="box">Keep going</h3><p class="small">{ext("repo", "GitHub repository")} · {ext("releases", "Releases and changelog")} · {ext("getting-started", "Getting started")} · {ext("limitations", "What works, what does not")} · {ext("model-guide", "Model &amp; VRAM guide")} · {ext("custom-workflows", "Custom workflows")} · {ext("bridge", "Agent Bridge")} · {ext("discussions", "Discussions")} · {ext("site", "Website")}</p>
    <p class="small muted">If OpenLayer is useful to you, a star on GitHub helps other artists find it.</p></div>
  </div>
</div>"""


def certificate():
    return f"""
<div class="cert">
  <div class="cert-border"></div>
  <div class="cert-in">
    <img class="cert-logo" src="{brand_icon_uri()}" alt="">
    <div class="kicker" style="color:#d7b64b;letter-spacing:.3em">OpenLayer · {VERSION}</div>
    <h1 class="display" id="certificate" style="font-size:40pt;color:#fff;margin:4mm 0 2mm">Certificate of<br>Layer Mastery</h1>
    <p class="cert-p">This certifies that</p>
    <div class="cert-name">{field("certificate.name", boxed=False, label="Your name")}</div>
    <p class="cert-p">has completed the missions in <i>Layer by Layer</i>, the illustrated OpenLayer tutorial, and can turn words, sketches and selections into real, editable layers, on their own computer.</p>
    <div class="cert-m">{mascot_svg("champion")}</div>
    <div class="cert-sig">
      <div><div class="cert-line">{field("certificate.date", label="Date")}</div><span>Date</span></div>
      <div class="seal"><b>LAYER</b><span>MASTER</span><small>16 tools · 1 loop</small></div>
      <div><div class="cert-line">{field("certificate.xp", label="Total XP")}</div><span>Total XP</span></div>
    </div>
  </div>
</div>"""


def back_cover():
    return f"""
<div class="inner" style="display:flex;flex-direction:column;justify-content:space-between">
  <div>
    <img src="{brand_icon_uri()}" alt="" style="width:16mm;height:16mm">
    <h2 class="display" style="font-size:26pt;color:#fff;margin:4mm 0 3mm">Layer by Layer</h2>
    <p style="color:#cfcfcf;max-width:120mm">An illustrated tutorial for OpenLayer {VERSION}, the free, open-source (MIT) plugin for Photoshop that drives a ComfyUI running on your own computer.</p>
  </div>
  <div class="colophon">
    <div><h3 class="box" style="color:#d7b64b">Sources</h3><p>Built from the OpenLayer repository at {VERSION} (commit f058a8c): README, CHANGELOG, docs/, the v0.50.0-beta release notes, and the panel's own source for every label. Where documents disagreed, the panel's source won; see “To confirm”.</p></div>
    <div><h3 class="box" style="color:#d7b64b">Links</h3><p>{ext("repo", "github.com/MehranMarxian/OpenLayer")}<br>{ext("releases", "Releases")} · {ext("ccx", "Latest .ccx")} · {ext("site", "Website")}<br>{ext("discussions", "Discussions")} · {ext("issues", "Issues")} · {ext("privacy", "Privacy")}</p></div>
    <div><h3 class="box" style="color:#d7b64b">Type &amp; art</h3><p>Set in Fraunces, Source Sans 3 and JetBrains Mono (SIL Open Font Licence). Tool icons are the panel's own. The Layerlings were drawn for this guide. Colours come from the panel's stylesheet.</p></div>
    <div><h3 class="box" style="color:#d7b64b">The fine print</h3><p>OpenLayer is MIT-licensed. The OpenLayer name and logo may not be used by derivative works without permission. Photoshop is a trademark of Adobe; OpenLayer is an independent project. Model licences are their owners'.</p></div>
  </div>
  <div class="parade small-parade">{"".join(f'<div class="pm">{mascot_svg(k)}</div>' for k in ["glossary", "field-guide", "agent-bridge", "champion", "history", "setup", "preview"])}</div>
</div>"""
