"""Front matter, Getting started, the First Image quest and the panel tour."""

from helpers import (LINKS, badge, brand_icon_uri, check, code, esc, ext, field, intl, line_icon, mission, mock,
                     shot, steps, tile, tip, ui)
from mascots import mascot_svg, name_of
import pages_tool

VERSION = "v0.50.0-beta"


def runhead(left, right):
    return (left, right)


# ---------------------------------------------------------------- cover

def cover():
    parade = "".join(f'<div class="pm" style="--d:{i}">{mascot_svg(k)}</div>' for i, k in enumerate(
        ["remove-background", "edit-image", "text-to-image", "workflow", "inpaint", "unflatten", "multi-reference"]))
    return f"""
<div class="cover-glow"></div>
<div class="cover-top">
  <div class="brand"><img src="{brand_icon_uri()}" alt=""><span>OpenLayer</span><span class="v">{VERSION}</span></div>
  <div class="kicker" style="margin-top:28mm">The illustrated tutorial</div>
  <h1 class="display cover-title">Layer<br>by Layer</h1>
  <p class="cover-sub">Getting started, every tool, and a field guide for when things wobble, with sixteen tool mascots, missions, self-checks and a certificate at the end.</p>
  <div class="cover-tags">{badge("Free · MIT", "stable")} {badge("Runs on your computer", "new")} {badge("Plugin for Photoshop + ComfyUI", "exp")}</div>
</div>
<div class="parade">{parade}</div>
<div class="cover-foot"><span>Local AI layers, inside Photoshop.</span><span>Built from the OpenLayer repository at {VERSION}</span></div>
"""


# ---------------------------------------------------------------- welcome

def welcome():
    legend = [
        (line_icon("flag", stroke="#1f1f1f", width=2), "Mission", "A small, real task with a checkbox. Tick it in the PDF; your viewer saves it."),
        (line_icon("tip", stroke="#6e540c"), "Pro tip", "The gold box: one thing that saves you time or trouble."),
        (line_icon("check", stroke="#2b2b2b"), "Self-check", "Three questions with answer boxes you can type in. The key is at the back."),
        ('<span class="m-callout-demo">3</span>', "Gold numbers", "Match a walkthrough step to the same control on the panel diagram."),
        (line_icon("camera", stroke="#7d7461"), "Screenshot placeholder", "A dashed frame describing the screenshot to drop in. Shot IDs (S-T2I…) are listed on the ‘To confirm’ page."),
        (badge("Experimental", "exp"), "Badges", "Experimental, licence warnings and “new in v0.50” are marked the way the repository marks them."),
    ]
    rows = "".join(f'<div class="leg"><div class="li-wrap">{i}</div><div><b>{t}</b><span>{d}</span></div></div>' for i, t, d in legend)
    chips = (ui("Capture Active Layer", "cap") + " " + ui("Capture Canvas", "canvas") + " " + ui("Generate", "gen") + " "
             + ui("Import to Layers", "imp") + " " + ui("Import Automatically", "tog") + " " + ui("Cancel Generation") + " " + ui("Text to Image", "home"))
    return f"""
<div class="inner">
  <div class="g2" style="grid-template-columns: 1.15fr .85fr; column-gap: 9mm">
    <div>
      <div class="kicker">Welcome</div>
      <h1 class="display" style="font-size:40pt;margin:2mm 0 5mm" id="welcome">Hello, layer wrangler.</h1>
      <p class="lead">OpenLayer is a free, open-source plugin for Photoshop that talks to ComfyUI running on your own computer. You work in Photoshop; ComfyUI does the generating in the background; every result comes back as a real, named layer.</p>
      <p>No subscription, no credits, no account, no upload. Nothing (no image, prompt, model name or diagnostic) is sent anywhere except the ComfyUI on <code>127.0.0.1</code>.</p>
      <p>This guide is built from the OpenLayer repository at <b>{VERSION}</b>, the second beta (released 24 November 2026). Every button name is the panel's own. Where the repository could not confirm something, the guide says so on the {intl("to-confirm", "To confirm")} page instead of guessing.</p>
      <div class="warn small mt2"><b>Beta, honestly.</b> Tested on Windows 11 with Photoshop 2025 and Photoshop 28, an RTX 4070 Ti (12 GB) and ComfyUI 0.44.0. Not run on macOS. Photoshop 2024 was last confirmed by a tester on v0.37.1. Timings in this guide were measured on that one 12 GB card.</div>
      <h2 class="sec mt3">How to use this guide</h2>
      <ol class="steps small">
        <li><b>Getting started</b> (four pages) and the <b>{intl("quest", "Your First Image")}</b> quest get you from nothing to a first layer.</li>
        <li>The <b>panel tour</b> teaches the colour language every screen shares.</li>
        <li>Then dip into any tool chapter. Each has a story, a mission, steps, a pro tip and a self-check.</li>
        <li>Stuck? The {intl("field-guide", "Field Guide")} is organised by what you see on screen.</li>
      </ol>
    </div>
    <div>
      <div class="welcome-mascot">{mascot_svg("text-to-image")}</div>
      <div class="card">
        <h3 class="box">Reading the page</h3>
        <div class="legend">{rows}</div>
        <h3 class="box mt2">Panel buttons look like this</h3>
        <div class="small" style="line-height:2">{chips}</div>
        <p class="caption mt2">Colours follow the panel: capture blue and green, Generate orange, Import blue. Menus in Photoshop look like {ui("Plugins", "menu")}.</p>
      </div>
    </div>
  </div>
</div>"""


# ---------------------------------------------------------------- cast

def cast_page(tools_by_key):
    groups = [
        ("Generate", ["text-to-image", "image-to-image", "edit-image", "camera-angle", "sketch-to-image", "inpaint", "outpaint", "upscale",
                      "remove-background", "select-by-text", "layer-maps", "prompt-from-layer", "unflatten", "live-painting", "style-reference", "multi-reference"]),
        ("Workflow", ["workflow-presets", "workflow"]),
        ("Tools & History", ["layer-tools", "history", "prompt-wallet"]),
        ("Preferences", ["setup", "settings"]),
        ("Also on the team", ["preview", "agent-bridge", "field-guide", "glossary"]),
    ]
    names = {"workflow-presets": ("Workflow Presets", "ch-control-room"), "layer-tools": ("Layer Tools", "ch-layer-tools"),
             "history": ("History", "ch-keepers"), "prompt-wallet": ("Prompt Wallet", "ch-keepers"), "setup": ("Setup", "ch-control-room"),
             "settings": ("Settings", "ch-control-room"), "preview": ("OpenLayer Preview", "tour-home"), "agent-bridge": ("Agent Bridge", "ch-agent-bridge"),
             "field-guide": ("Field Guide", "field-guide"), "glossary": ("Glossary", "glossary"), "workflow": ("Workflow", "ch-workflow")}
    out = []
    for title, keys in groups:
        cells = ""
        for k in keys:
            label, anchor = names.get(k, (tools_by_key[k]["name"] if k in tools_by_key else k, f"ch-{k}"))
            exp = ' <span class="exp-dot" title="experimental"></span>' if k in tools_by_key and tools_by_key[k]["status"] == "experimental" else ""
            cells += f'<a class="castcell" href="#{anchor}"><span class="cm">{mascot_svg(k)}</span><b>{name_of(k)}</b><span>{label}{exp}</span></a>'
        style = "" if len(keys) > 8 else f' style="grid-template-columns:repeat({len(keys)}, 21mm)"'
        out.append(f'<div class="castgroup"><div class="kicker">{title}</div><div class="castgrid"{style}>{cells}</div></div>')
    # the three small groups share one row
    out = [out[0], '<div class="castrow">' + "".join(out[1:4]) + "</div>", out[4]]
    return f"""
<div class="inner">
  <div class="row" style="justify-content:space-between;align-items:flex-end">
    <div><div class="kicker">Who's who</div><h1 class="display" id="cast" style="font-size:38pt;margin:2mm 0 2mm">Meet the Layerlings</h1></div>
    <p class="small muted" style="max-width:78mm;text-align:right">One little stack of layers per tool, grouped exactly as the panel's Home screen groups them. Click any of them to jump to its chapter. <span class="exp-dot"></span> marks an experimental tool.</p>
  </div>
  {"".join(out)}
</div>"""


# ---------------------------------------------------------------- getting started

def fits_together():
    diagram = f"""
<svg class="fig" viewBox="0 0 176 92" xmlns="http://www.w3.org/2000/svg" font-family="Source Sans 3, sans-serif">
  <rect x="1" y="6" width="174" height="84" rx="5" fill="#fffdf8" stroke="#2b2b2b" stroke-width=".5" stroke-dasharray="2 1.6"/>
  <rect x="6" y="2" width="44" height="7" rx="3.5" fill="#2b2b2b"/><text x="28" y="6.9" text-anchor="middle" font-size="3.6" font-weight="700" fill="#ffd95c" letter-spacing=".3">YOUR COMPUTER</text>
  <!-- Photoshop -->
  <rect x="8" y="16" width="66" height="62" rx="3" fill="#2b2b2b"/>
  <text x="12" y="22.5" font-size="3.6" font-weight="700" fill="#eee">Photoshop</text>
  <rect x="12" y="26" width="36" height="46" rx="1.5" fill="#f2ede2"/>
  <rect x="15" y="29" width="30" height="22" fill="#9cc3e6"/><path d="M15 51 L24 40 L31 47 L37 42 L45 51 Z" fill="#5f9e6e"/><circle cx="40" cy="34" r="3" fill="#ffd95c"/>
  <text x="30" y="58" text-anchor="middle" font-size="3" fill="#6c665b">your document</text>
  <rect x="17" y="61" width="26" height="3" rx="1" fill="#d7b64b"/><rect x="17" y="65.5" width="26" height="3" rx="1" fill="#cfc6b3"/>
  <text x="30" y="75" text-anchor="middle" font-size="2.6" fill="#6c665b">new layer lands here</text>
  <rect x="51" y="26" width="19" height="46" rx="1.5" fill="#333" stroke="#555" stroke-width=".4"/>
  <image href="{brand_icon_uri()}" x="55.5" y="28.5" width="10" height="10"/>
  <text x="60.5" y="43" text-anchor="middle" font-size="2.7" font-weight="700" fill="#eee">OpenLayer</text>
  <text x="60.5" y="46.5" text-anchor="middle" font-size="2.3" fill="#aaa">panel</text>
  <rect x="53" y="50" width="15" height="3.2" rx=".8" fill="#2f6fb9"/><rect x="53" y="55" width="15" height="3.2" rx=".8" fill="#22723b"/>
  <rect x="53" y="60" width="15" height="4" rx=".8" fill="#c97920"/><rect x="53" y="66" width="15" height="3.2" rx=".8" fill="#3f73b8"/>
  <!-- arrows -->
  <path d="M74 40 H101" stroke="#2b2b2b" stroke-width=".8" marker-end="url(#ah)"/>
  <path d="M101 54 H74" stroke="#d7b64b" stroke-width="1.1" marker-end="url(#ahg)"/>
  <text x="87.5" y="37.5" text-anchor="middle" font-size="2.9" fill="#2b2b2b">layer + prompt</text>
  <text x="87.5" y="59.5" text-anchor="middle" font-size="2.9" fill="#7d600f" font-weight="700">picture back</text>
  <text x="87.5" y="47.8" text-anchor="middle" font-size="2.6" font-family="JetBrains Mono, monospace" fill="#6c665b">127.0.0.1:8188</text>
  <!-- ComfyUI -->
  <rect x="102" y="16" width="44" height="62" rx="3" fill="#fff" stroke="#2b2b2b" stroke-width=".6"/>
  <text x="124" y="23" text-anchor="middle" font-size="3.8" font-weight="700" fill="#2b2b2b">ComfyUI</text>
  <g stroke="#2b2b2b" stroke-width=".4" fill="#f6f3ec">
    <rect x="107" y="28" width="14" height="8" rx="1"/><rect x="127" y="34" width="14" height="8" rx="1"/><rect x="107" y="44" width="14" height="8" rx="1"/><rect x="127" y="52" width="14" height="8" rx="1"/>
  </g>
  <path d="M121 32 C124 32 124 38 127 38 M121 48 C124 48 124 56 127 56 M134 42 V52" fill="none" stroke="#d7b64b" stroke-width=".7"/>
  <text x="124" y="67" text-anchor="middle" font-size="2.7" fill="#6c665b">runs the workflow</text>
  <text x="124" y="71" text-anchor="middle" font-size="2.7" fill="#6c665b">with your models</text>
  <!-- GPU -->
  <path d="M146 47 H153" stroke="#2b2b2b" stroke-width=".8"/>
  <rect x="153" y="33" width="18" height="28" rx="2" fill="#2b2b2b"/>
  <rect x="156" y="37" width="12" height="12" rx="1" fill="#535353" stroke="#888" stroke-width=".4"/><rect x="159" y="40" width="6" height="6" fill="#d7b64b"/>
  <text x="162" y="55" text-anchor="middle" font-size="3" font-weight="700" fill="#eee">GPU</text>
  <text x="162" y="58.5" text-anchor="middle" font-size="2.4" fill="#aaa">8 GB+ VRAM</text>
  <defs>
    <marker id="ah" viewBox="0 0 6 6" refX="5" refY="3" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L6 3 L0 6 z" fill="#2b2b2b"/></marker>
    <marker id="ahg" viewBox="0 0 6 6" refX="5" refY="3" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L6 3 L0 6 z" fill="#d7b64b"/></marker>
  </defs>
</svg>"""
    reqs = [
        ("req.photoshop", "<b>Photoshop 2024 or newer.</b> The manifest's minimum is Photoshop 25.0 (2024). Verified on Photoshop 2025 and 28."),
        ("req.cc", "<b>The Adobe Creative Cloud desktop app.</b> It is what installs the plugin package (.ccx)."),
        ("req.comfy", "<b>ComfyUI, running on this computer.</b> It is not bundled with the plugin. " + ext("comfyui", "github.com/comfyanonymous/ComfyUI") + "."),
        ("req.gpu", "<b>A graphics card with 8 GB of VRAM or more.</b> 12 GB is what the project targets and what timings here were measured on."),
        ("req.disk", "<b>About 12.5 GB of disk</b> for the starter model (more for other tools; everything is about 196 GB)."),
        ("req.os", "<b>Windows 11 is verified.</b> macOS is untested: reports either way are welcome."),
    ]
    rl = "".join(f'<div class="req">{check(n, "requirement")}<div>{t}</div></div>' for n, t in reqs)
    return f"""
<div class="inner">
  <div class="kicker">Part 1 · Getting started</div>
  <h1 class="display" id="part-1" style="font-size:36pt;margin:2mm 0 2mm">How it fits together</h1>
  <p class="lead" style="max-width:150mm">Three programs on one computer, passing pictures back and forth. Nothing leaves the dashed line.</p>
  <div class="figwrap">{diagram}</div>
  <p class="caption" style="margin-top:-1mm">Infographic: the panel captures a layer (or canvas, or selection) and a prompt, sends them to ComfyUI on <code>127.0.0.1:8188</code>, and imports the picture that comes back as a new layer.</p>
  <div class="g2 mt3" style="grid-template-columns: 1.2fr .8fr; column-gap: 8mm">
    <div>
      <h2 class="sec">What you need</h2>
      <p class="small muted">Tick each one off. This page is fillable.</p>
      {rl}
    </div>
    <div>
      <div class="card"><h3 class="box">{line_icon("privacy", size="3.6mm", stroke="#2b2b2b")} Privacy, in one breath</h3>
      <p class="small">Filesystem access is for temporary files; network access is to reach ComfyUI on <code>127.0.0.1</code>. No telemetry, no account. Copy Diagnostics prepares a report for you to paste yourself; it sends nothing. {ext("privacy", "Privacy policy")}.</p></div>
      <div class="card mt2"><h3 class="box">{line_icon("vram", size="3.6mm", stroke="#2b2b2b")} Rough VRAM guide</h3>
      <table class="mini"><tr><td>Under 8 GB</td><td>SD 1.x at 512 px, modest steps</td></tr><tr><td>8–12 GB</td><td>SD 1.x comfortable; FLUX.2 Klein 4B is the starter</td></tr><tr><td>12–24 GB</td><td>Heavier presets with care</td></tr></table>
      <p class="caption">From the model guide; advisory, not a measurement. Settings › Detect GPU &amp; Recommend Models reads your own card.</p></div>
    </div>
  </div>
</div>"""


def install_page():
    return f"""
<div class="inner">
  <div class="kicker">Part 1 · Getting started · Step 1</div>
  <h1 class="display" id="install" style="font-size:34pt;margin:2mm 0 4mm">Install the plugin</h1>
  <div class="g2" style="column-gap:7mm">
    <div class="route">
      <div class="route-h"><span class="rn">A</span><div><b>Adobe Exchange</b><span>Reviewed by Adobe, one click</span></div></div>
      {steps(["Open the " + ext("exchange", "OpenLayer listing on Adobe Exchange") + " and click <b>Install</b>.",
              "Creative Cloud installs it. Photoshop lists it under " + ui("Plugins", "menu") + " › " + ui("OpenLayer", "menu") + "."])}
      <div class="warn small">The listing carries <b>v0.37.0</b>, the version Adobe approved, and trails the latest release. It is not yet shown to visitors in the EU. To follow this guide (v0.50), use route B.</div>
    </div>
    <div class="route best">
      <div class="route-h"><span class="rn">B</span><div><b>The latest beta (.ccx)</b><span>What this guide describes · recommended</span></div></div>
      {steps(["Download " + ext("ccx", code("openlayer-latest.ccx")) + " from the GitHub releases.",
              "Keep it on the <b>same drive as Photoshop</b>: the installer only searches the drive the file sits on.",
              "Double-click it. Creative Cloud shows a “not verified by Adobe” prompt, because the direct .ccx is not signed. That is expected: click through it.",
              "In Photoshop, open " + ui("Plugins", "menu") + " › " + ui("OpenLayer", "menu") + "."])}
    </div>
  </div>
  <div class="g2 mt3" style="grid-template-columns: 1.1fr .9fr; column-gap:7mm">
    <div>
      <h2 class="sec">If double-clicking does nothing (a Windows 11 quirk)</h2>
      <p class="small">Creative Cloud sometimes opens with no progress and no error. Install directly instead, in a command prompt:</p>
      <pre class="term">"C:\\Program Files\\Common Files\\Adobe\\Adobe Desktop Common\\RemoteComponents\\UPI\\UnifiedPluginInstallerAgent\\UnifiedPluginInstallerAgent.exe" /install "path\\to\\openlayer-latest.ccx"</pre>
      <p class="small"><code>/list all</code> shows what is installed and <code>/remove OpenLayer</code> uninstalls it. <code>/list</code> needs <code>all</code> or the exact product name: a partial name prints nothing, which looks exactly like “nothing installed”.</p>
      <p class="small muted">Building from source instead? {ext("readme", "The README")} has the npm steps; load <code>dist/manifest.json</code> in UXP Developer Tool.</p>
    </div>
    <div>
      {shot("S-INSTALL", "The Plugins menu in Photoshop open on OpenLayer, showing the two panels: OpenLayer and OpenLayer Preview.", "46mm")}
      <div class="mt2">{mission("install", "Plugged In", "Install the .ccx and open the panel from the Plugins menu. You should see the Home screen with its tool cards.", 50)}</div>
    </div>
  </div>
</div>"""


def connect_page():
    overlay = f"""
<div class="overlay-mock">
  <div class="ttl">OpenLayer needs ComfyUI</div>
  <div class="cp">OpenLayer connects Photoshop to a ComfyUI server running on your own machine — it isn't bundled with the plugin. If it isn't running yet, start it now; OpenLayer will find it automatically.</div>
  <div class="st"><i></i>Looking for ComfyUI...</div>
  <div class="m-btns"><span class="m-btn plain" style="background:#2f6fb9;border-color:#4a83cb">Try again</span><span class="m-btn plain" style="background:#2f6fb9;border-color:#4a83cb">Continue</span><span class="m-btn plain">Skip for now</span></div>
</div>"""
    return f"""
<div class="inner">
  <div class="kicker">Part 1 · Getting started · Step 2</div>
  <h1 class="display" id="connect" style="font-size:34pt;margin:2mm 0 4mm">Start ComfyUI and say hello</h1>
  <div class="g2" style="grid-template-columns: 1.05fr .95fr; column-gap:8mm">
    <div>
      <h2 class="sec">1 · Start ComfyUI</h2>
      <p class="small">Use your normal launch command. OpenLayer looks on port <code>8188</code>, ComfyUI's own default, so an untouched install already matches. For reference:</p>
      <pre class="term"><span class="p">&gt;</span> python main.py --listen 127.0.0.1 --port 8188 --preview-method auto</pre>
      <p class="small"><code>--preview-method auto</code> is optional but recommended: it streams live sampler previews into the panel while generating. Comfy Desktop works too; it runs on port <code>8000</code>.</p>
      <h2 class="sec mt3">2 · Open the panel</h2>
      <p class="small">On first launch the panel looks for ComfyUI by itself. If it cannot find it, the overlay on the right appears: start ComfyUI and it is found automatically, or press <b>Try again</b>. <b>Skip for now</b> lets you look around without a server.</p>
      <h2 class="sec mt3">3 · Server somewhere else? Don't move it</h2>
      {steps(["Click the " + ui("Settings", "home") + " card (under <b>Preferences</b> on Home).",
              "Click " + ui("Find ComfyUI Active Port") + ". It scans the common local ports, including 8000 (Comfy Desktop) and 8190 (the old default), connects, and reports Ready.",
              "Or type your address in <b>ComfyUI server URL</b> and press " + ui("Save Settings") + " to pin it.",
              "Click " + ui("Check ComfyUI") + ". The Home status line should read <b>Ready</b> in green."])}
    </div>
    <div>
      {overlay}
      <p class="caption">The welcome overlay, redrawn from the panel's markup (v0.50.0-beta). The buttons appear depending on what it found.</p>
      <div class="statusdemo mt2"><span>Status:</span><b>Ready</b><i></i></div>
      <p class="caption">Home's status line once connected.</p>
      <div class="card mt2"><h3 class="box">{line_icon("gpu", size="3.6mm", stroke="#2b2b2b")} Two honest messages</h3>
      <p class="small"><b>“ComfyUI is online, but on CPU only.”</b> ComfyUI sees no graphics card. Tools may run very slowly; no tool has been timed on CPU yet.</p>
      <p class="small"><b>“ComfyUI did not answer … within 10 seconds.”</b> It may be frozen, still starting, or stuck on a node. Check the ComfyUI window, or restart it and try again.</p>
      <p class="small muted">Check from a terminal: <code>curl http://127.0.0.1:8188/system_stats</code></p></div>
      <div class="mt2">{mission("connect", "Hello, ComfyUI", "Get the Home status line to say Ready.", 50)}</div>
    </div>
  </div>
</div>"""


def starter_page():
    files = [("flux-2-klein-4b-fp8.safetensors", "models/diffusion_models/", 4.07, "diffusion model"),
             ("qwen_3_4b.safetensors", "models/text_encoders/", 8.04, "text encoder"),
             ("flux2-vae.safetensors", "models/vae/", 0.336, "VAE")]
    bars = ""
    for name, folder, gb, role in files:
        w = gb / 8.04 * 100
        bars += (f'<div class="fbar"><div class="fl"><code>{name}</code><span>{role} → <b>{folder}</b></span></div>'
                 f'<div class="ft"><div class="fb" style="width:{max(w, 2):.1f}%"></div><span>{gb:g} GB</span></div></div>')
    unlock = "".join(f'<a class="unl" href="#ch-{k}">{tile(k, "sm")}<span>{n}{" ✦" if e else ""}</span></a>' for k, n, e in
                     [("text-to-image", "Text to Image", 0), ("image-to-image", "Image to Image", 0), ("edit-image", "Edit Image", 0), ("inpaint", "Inpaint", 1), ("multi-reference", "Multi-Reference", 1)])
    return f"""
<div class="inner">
  <div class="kicker">Part 1 · Getting started · Step 3</div>
  <h1 class="display" id="starter" style="font-size:34pt;margin:2mm 0 3mm">One button, five tools</h1>
  <p class="lead" style="max-width:150mm">On a fresh ComfyUI, start with <b>FLUX.2 Klein 4B</b>: three files, 12.5 GB, Apache-2.0 (fine for client work), no sign-in, no add-ons. The panel downloads it for you.</p>
  <div class="g2 mt2" style="grid-template-columns: 1fr 1fr; column-gap:8mm">
    <div>
      {steps(["With ComfyUI running and a document open, click " + ui("Setup", "home") + " on Home (under <b>Preferences</b>).",
              "The <b>Start here</b> card at the top checks what ComfyUI already has.",
              "Click " + ui("Download starter (12.5 GB)", "gen") + ". The box that opens lists each file, its size, the folder it goes in and where it comes from (huggingface.co). Click " + ui("Download") + ".",
              "If OpenLayer asks for a folder, choose ComfyUI's <b>models</b> folder: the one with <code>diffusion_models</code>, <code>text_encoders</code> and <code>vae</code> inside. It asks once per ComfyUI address.",
              "Files download one after another, smallest first, each checked against the size and checksum Hugging Face publishes. <b>Stop</b> is safe: press Download starter again to resume.",
              "When the last file is in, the card disappears and the status line says which tools can run now."])}
    </div>
    <div>
      <div class="card"><h3 class="box">{line_icon("disk", size="3.6mm", stroke="#2b2b2b")} The starter stack, to scale</h3>{bars}
      <p class="caption">Sizes as Hugging Face reports them. <code>qwen_3_4b</code> is shared with Z-Image Turbo, so either saves 8 GB on the other.</p></div>
      <div class="card mt2"><h3 class="box">Unlocks</h3><div class="unlocks">{unlock}</div>
      <p class="caption">✦ experimental. Inpaint also needs the <b>comfyui-inpaint-cropandstitch</b> node pack, installed through ComfyUI-Manager.</p></div>
      <div class="mt2">{tip("Pro tip · already have some files?", "The card counts only what is missing. A file sitting in the wrong folder gets a “move it” message instead of a second download. Text to Image and Image to Image then open on Klein, unless you picked another workflow yourself; your pick sticks.")}</div>
    </div>
  </div>
  <div class="mt2">{mission("starter", "Starter Pack", "Download the starter from Setup and watch the Start here card disappear.", 100)}</div>
</div>"""


# ---------------------------------------------------------------- quest

QUEST = [
    ("Wake the engine", "Start ComfyUI with your usual command and leave its window open.", "q1"),
    ("Open a canvas", "In Photoshop: File › New, 1024 × 1024 is perfect. Any open document works.", "q2"),
    ("Summon the panel", "Plugins › OpenLayer. Check the Home status line says Ready.", "q3"),
    ("Collect the starter", "Setup › Start here › Download starter (12.5 GB), if you have not already.", "q4"),
    ("Enter the tower", "Back to Tools, then click the Text to Image card.", "q5"),
    ("Speak the words", "Prompt: “a lighthouse on a rocky coast at dusk, waves”. Workflow txt2img-flux2-klein, 1024 × 1024.", "q6"),
    ("Cast Generate", "Click the orange Generate. Watch progress and the preview fill in (about 12 s on a 12 GB card).", "q7"),
    ("Claim the layer", "Click Import to Layers. A layer named OpenLayer_Generated_… appears in your document.", "q8"),
]


def quest_pages():
    pts = [(18, 150), (52, 126), (30, 96), (70, 78), (112, 96), (150, 74), (128, 40), (164, 18)]
    path = "M" + " L".join(f"{x} {y}" for x, y in pts)
    nodes = ""
    for i, (x, y) in enumerate(pts, 1):
        nodes += (f'<circle cx="{x}" cy="{y}" r="7.5" fill="{"#ffd95c" if i == 8 else "#fffdf8"}" stroke="#2b2b2b" stroke-width="1.1"/>'
                  f'<text x="{x}" y="{y + 2.6}" text-anchor="middle" font-family="Fraunces, serif" font-weight="800" font-size="7.4" fill="#2b2b2b">{i}</text>')
    mapsvg = f"""<svg class="questmap" viewBox="0 0 190 165" xmlns="http://www.w3.org/2000/svg">
      <rect x="0" y="0" width="190" height="165" rx="6" fill="#efe6d2"/>
      <g opacity=".5" fill="none" stroke="#d6c7a6" stroke-width=".6">{''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*0.6}"/>' for cx, cy, r in [(150,130,30),(150,130,20),(150,130,10),(40,40,26),(40,40,15)])}</g>
      <path d="{path}" fill="none" stroke="#2b2b2b" stroke-width="1.4" stroke-dasharray="3 2.5" stroke-linecap="round"/>
      {nodes}
      <text x="178" y="10" text-anchor="end" font-family="Source Sans 3" font-weight="800" font-size="5" fill="#7d600f" letter-spacing=".6">FIRST LAYER</text>
      <path d="M8 156 l6 -4 l6 4" fill="none" stroke="#7d600f" stroke-width="1"/><text x="24" y="158" font-family="Source Sans 3" font-size="4.6" fill="#6c665b">start</text>
    </svg>"""
    items = "".join(f'<div class="qitem"><span class="qn">{i}</span><div><b>{t}</b><span>{d}</span></div>{check("quest." + k, t)}</div>'
                    for i, (t, d, k) in enumerate(QUEST, 1))
    p1 = f"""
<div class="inner">
  <div class="kicker">Part 1 · The quest</div>
  <h1 class="display" id="quest" style="font-size:40pt;margin:2mm 0 2mm">Your First Image</h1>
  <p class="lead" style="max-width:150mm">Eight waypoints between you and your first OpenLayer layer. Prompto has packed snacks. Tick each waypoint as you pass it.</p>
  <div class="g2 mt2" style="grid-template-columns: 92mm 1fr; column-gap:7mm">
    <div>{mapsvg}<div class="mascot-q">{mascot_svg("text-to-image")}</div></div>
    <div class="qlist">{items}</div>
  </div>
</div>"""
    p2 = f"""
<div class="inner">
  <div class="kicker">Part 1 · The quest · Debrief</div>
  <h2 class="sec" id="quest-debrief" style="font-size:22pt;margin:1mm 0 4mm">Quest complete. Here is your loot.</h2>
  <div class="g2" style="grid-template-columns: 1fr 1fr; column-gap: 8mm">
    <div>
      <div class="loot">
        <div class="lr"><span>Layer name</span><code>OpenLayer_Generated_YYYYMMDD_HHMM</code></div>
        <div class="lr"><span>Workflow</span><code>txt2img-flux2-klein</code></div>
        <div class="lr"><span>Model</span><code>flux-2-klein-4b-fp8.safetensors</code></div>
        <div class="lr"><span>Size</span><code>1024 × 1024</code></div>
        <div class="lr"><span>Licence</span><span>Apache-2.0: yours to use, client work included</span></div>
      </div>
      <div class="mt3">{shot("S-QUEST", "Your finished quest: the lighthouse layer in the Layers panel, named OpenLayer_Generated_…, with the panel's Preview beside it.", "84mm")}</div>
      <h3 class="box mt3">Achievement unlocked</h3>
      <div class="ach">{line_icon("certificate", stroke="#7d600f")}<div><b>First Light</b><span>Generated and imported a layer. +250 XP</span></div></div>
    </div>
    <div>
      <h2 class="sec">Side quests</h2>
      <div class="side">{check("side.wallet", "Save the prompt")}<div><b>Pocket it.</b> Click the green dot <span class="dot save"></span> beside <b>Prompt</b> to save the lighthouse prompt to the Prompt Wallet.</div></div>
      <div class="side">{check("side.preview", "Open the Preview panel")}<div><b>Get a big screen.</b> {ui("Plugins", "menu")} › {ui("OpenLayer", "menu")} › {ui("OpenLayer Preview", "menu")} opens a second, resizable panel that mirrors the preview.</div></div>
      <div class="side">{check("side.auto", "Auto import")}<div><b>Hands-free.</b> Turn on {ui("Import Automatically", "tog")}, Generate again, and watch the layer land by itself.</div></div>
      <div class="side">{check("side.cancel", "Cancel a run")}<div><b>Change of heart.</b> Raise Steps, Generate, then click {ui("Cancel Generation")}. You see “Generation cancelled.” and no layer is added.</div></div>
      <div class="side">{check("side.history", "Find it in History")}<div><b>Look back.</b> Home › {ui("History", "home")} lists the run with its settings; {ui("Reuse Settings")} puts them back.</div></div>
      <h2 class="sec mt3">The waypoint went wrong?</h2>
      <table class="mini wide">
        <tr><td>3</td><td>Status is not Ready</td><td>{intl("fg-connect", "Field guide: connection")}</td></tr>
        <tr><td>4</td><td>Download stopped</td><td>Press Download starter again: it resumes</td></tr>
        <tr><td>6</td><td>Workflow says txt2img-basic</td><td>The starter is not in yet (Setup)</td></tr>
        <tr><td>7</td><td>“Prompt required.”</td><td>Type a prompt first</td></tr>
        <tr><td>8</td><td>“No document is open…”</td><td>Open a document, then import</td></tr>
      </table>
      <p class="caption mt2">In a brand-new document with a transparent background, the empty Layer 1 disappears on this first import. That is Photoshop's own behaviour (File › Place Embedded does the same), not a bug.</p>
    </div>
  </div>
  <h2 class="sec" style="margin-top:8mm">Where to next?</h2>
  <div class="nexts">{"".join(f'<a class="nx" href="#ch-{k}"><span class="nx-m">{mascot_svg(k)}</span><span><b>{t}</b><i>{d}</i></span></a>' for k, t, d in [
      ("image-to-image", "Remix your lighthouse", "Image to Image keeps the layout and re-renders it in a new style."),
      ("edit-image", "Change one thing", "Edit Image: “make it night, with the lamp lit”."),
      ("upscale", "Make it poster size", "Upscale: four times bigger with 4x-UltraSharp, or regenerated detail with SeedVR2."),
  ])}</div>
</div>"""
    return p1, p2


# ---------------------------------------------------------------- tour

def tour_anatomy():
    spec = [
        ("raw", '<div class="m-nav" style="position:relative"><span class="m-back">Back to Tools</span><span class="m-title">Image to Image</span><span class="m-callout" style="right:-3.4mm;top:.2mm">A</span></div>'),
        ("open",), ("sec", "Source layer", "Input image"),
        ("raw", '<div class="m-btns" style="position:relative"><span class="m-btn cap">Capture Active Layer</span><span class="m-btn canvas">Capture Canvas</span><span class="m-callout" style="right:-3.4mm;top:.2mm">B</span></div>'),
        ("src", "Source captured", "Layer 1 · 1024 × 1024"), ("close",),
        ("open",), ("sec", "Generate", "Prompt and workflow"),
        ("raw", '<div class="m-lbl" style="position:relative"><span>Prompt</span><span class="dots"><i style="background:#2f7a49"></i><i style="background:#6a4fa0"></i><i style="background:#a8761f"></i></span><span class="m-callout" style="right:-3.4mm;top:-.6mm">C</span></div>'),
        ("input", "a detailed furry fox, soft studio light", True, True),
        ("raw", '<div style="position:relative"><div class="m-lbl"><span>Workflow</span></div><div class="m-pick">img2img-flux2-klein</div><div class="m-lbl"><span>Model</span></div><div class="m-pick">flux-2-klein-4b-fp8.safetensors</div><span class="m-callout" style="right:-3.4mm;top:2mm">D</span></div>'),
        ("raw", '<div class="m-btns" style="position:relative;margin-top:1.4mm"><span class="m-btn gen">Generate Image to Image</span><span class="m-callout" style="right:-3.4mm;top:.6mm">E</span></div>'),
        ("raw", '<div class="m-btns" style="position:relative"><span class="m-btn plain">Cancel Generation</span><span class="m-callout" style="right:-3.4mm;top:.2mm">F</span></div>'),
        ("close",),
        ("open",), ("sec", "Result preview", "Generated result appears here"),
        ("raw", '<div class="m-preview" style="position:relative"><svg viewBox="0 0 60 30" style="width:100%;height:100%"><rect width="60" height="30" fill="#9cc3e6"/><path d="M0 30 L18 14 L28 22 L38 12 L60 30Z" fill="#5f9e6e"/><circle cx="48" cy="8" r="4" fill="#ffd95c"/></svg><span class="m-callout" style="right:-3.4mm;top:.2mm">G</span></div>'),
        ("raw", '<div class="m-btns" style="position:relative"><span class="m-btn imp">Import to Layers</span><span class="m-btn tog">Import Automatically</span><span class="m-callout" style="right:-3.4mm;top:.2mm">H</span></div>'),
        ("close",),
    ]
    legend = [
        ("A", "Back to Tools", "returns to Home. The screen title and icon say where you are."),
        ("B", "Capture", "is how a tool reads your document. " + ui("Capture Active Layer", "cap") + " takes the selected layer, " + ui("Capture Canvas", "canvas") + " everything visible. Some tools add " + ui("Capture Selection") + "."),
        ("C", "Prompt + three dots", '<span class="dot save"></span> save to the Prompt Wallet, <span class="dot load"></span> load from it, <span class="dot enh"></span> Enhance Prompt.'),
        ("D", "Workflow and Model", "pickers. Workflow lists presets by id (e.g. <code>img2img-flux2-klein</code>). Click to open them; the mouse wheel scrolls the panel instead of changing them."),
        ("E", "The orange button", "runs the tool. Its label names the action: Generate, Compose, Select, Unflatten…"),
        ("F", "Cancel Generation", "appears while a run is going. It stops only OpenLayer's own job, never someone else's on a shared ComfyUI."),
        ("G", "Preview", "shows progress and the result. The same picture is mirrored in the OpenLayer Preview panel."),
        ("H", "Import", ui("Import to Layers", "imp") + " places the result as a named layer; " + ui("Import Automatically", "tog") + " does it for every run. Every tool with a result has both since v0.50."),
    ]
    leg = "".join(f'<div class="anat"><span class="m-callout-demo">{l}</span><div><b>{t}</b> {d}</div></div>' for l, t, d in legend)
    loop = "".join(f'<div class="lp"><span class="lpi">{line_icon(i, stroke="#ffd95c")}</span><b>{t}</b><span>{d}</span></div>' for i, t, d in
                   [("capture", "Capture", "a layer, the canvas or a selection"), ("story", "Describe", "prompt, workflow, a few settings"),
                    ("enhance", "Generate", "ComfyUI does the work"), ("preview", "Preview", "check it in the panel"), ("import", "Import", "a real, named layer")])
    return f"""
<div class="inner">
  <div class="kicker">Part 1 · Panel tour</div>
  <h1 class="display" id="tour" style="font-size:34pt;margin:2mm 0 2mm">Anatomy of a tool screen</h1>
  <p class="lead" style="max-width:155mm">Learn one screen and you have learned them all: every tool shares the same parts, in the same order, in the same colours.</p>
  <div class="g2 mt2" style="grid-template-columns: 70mm 1fr; column-gap:8mm; align-items:start">
    <div>{mock(spec)}<p class="mock-cap">Panel diagram, simplified, of the Image to Image screen with a capture and a result.</p></div>
    <div>{leg}</div>
  </div>
  <h2 class="sec mt3">The OpenLayer loop</h2>
  <div class="loop">{loop}</div>
  <p class="caption mt2">Exactly one run at a time. Ask for a second while one is going and the panel says “OpenLayer is busy with … Wait for it to finish.”</p>
</div>"""


def tour_home(tools):
    secs = [("Generate", ["text-to-image", "image-to-image", "edit-image", "camera-angle", "sketch-to-image", "inpaint", "outpaint", "upscale",
                          "remove-background", "select-by-text", "layer-maps", "prompt-from-layer", "unflatten", "live-painting", "style-reference", "multi-reference"]),
            ("Workflow", ["workflow-presets", "workflow"]), ("Tools & History", ["layer-tools", "history", "prompt-wallet"]), ("Preferences", ["settings"])]
    names = {t["key"]: t["name"] for t in tools}
    names.update({"workflow-presets": "Workflow Presets", "layer-tools": "Layer Tools", "history": "History", "prompt-wallet": "Prompt Wallet", "settings": "Settings"})
    blocks = ""
    for title, keys in secs:
        cells = "".join(f'<div class="hc">{tile(k, "sm")}<span>{names[k]}</span></div>' for k in keys)
        if title == "Preferences":
            cells = f'<div class="hc">{tile("setup", "sm", svg_name="setup")}<span>Setup</span></div>' + cells
        blocks += f'<div class="hsec"><div class="hst">{title}</div><div class="hgrid">{cells}</div></div>'
    return f"""
<div class="inner">
  <div class="kicker">Part 1 · Panel tour</div>
  <h1 class="display" id="tour-home" style="font-size:34pt;margin:2mm 0 4mm">Home, sweet Home</h1>
  <div class="g2" style="grid-template-columns: 1.15fr .85fr; column-gap:8mm">
    <div>
      <div class="homemap"><div class="hhead"><img src="{brand_icon_uri()}" alt=""><div><b>OpenLayer</b><span>Local AI layers for Photoshop</span></div></div>
      <div class="statusdemo" style="margin:1.5mm 0 2mm"><span>Status:</span><b>Ready</b><i></i></div>{blocks}</div>
      <p class="caption">Infographic of the Home screen's four sections, in the panel's order. The icons are the panel's own.</p>
    </div>
    <div>
      <h2 class="sec">The status line</h2>
      <p class="small">Top of Home. Green <b>Ready</b> means ComfyUI answered. Generation tools grey out when it cannot be reached; Layer Tools keeps working with ComfyUI stopped.</p>
      <h2 class="sec mt3">OpenLayer Preview</h2>
      <div class="peek-row"><div class="peek-m">{mascot_svg("preview")}</div>
      <p class="small">A second panel just for the picture: {ui("Plugins", "menu")} › {ui("OpenLayer", "menu")} › {ui("OpenLayer Preview", "menu")}. Dock it, resize it, park it beside the canvas. A <b>1:1 / Fit</b> toggle switches between actual pixels and fit; it can import results too. Meet Peek, its lookout.</p></div>
      <h2 class="sec mt3">Three themes</h2>
      <p class="small">Settings › <b>Panel theme</b>: <b>Compact Adobe Dark</b> (the compact layout this guide draws), <b>Artist-Friendly Dark</b> (adds sliders and a <b>Roll</b> button beside five seed fields, so nobody has to type a seed) and <b>Classic v0.4</b> (the older grey and gold palette).</p>
      <div class="mt2">{tip("Pro tip · dropdowns ignore the wheel", "Workflow and Model pickers are fields you click to open. One wheel notch while scrolling the panel used to switch models without anyone noticing; since v0.39 the wheel just scrolls.")}</div>
    </div>
  </div>
</div>"""


def which_tool():
    lanes = [
        ("Make something new", "#e2b93b", [("From words", "text-to-image"), ("From your drawing", "sketch-to-image"), ("While you paint", "live-painting"),
                                           ("From several layers", "multi-reference"), ("In a reference's colours", "style-reference"), ("With your own graph", "workflow")]),
        ("Change what's there", "#4a83cb", [("Re-render it all", "image-to-image"), ("Change one thing, in words", "edit-image"), ("Fix or remove inside a selection", "inpaint"),
                                           ("Go past the edges", "outpaint"), ("Move the camera", "camera-angle"), ("Make it bigger", "upscale")]),
        ("Pull something out", "#4fae6a", [("The subject, on its own layer", "remove-background"), ("A selection, by name", "select-by-text"), ("Separate layers", "unflatten"),
                                           ("Depth, lines or normals", "layer-maps"), ("A prompt, in words", "prompt-from-layer")]),
    ]
    from content_tools import BY_KEY
    names = {k: v["name"] for k, v in BY_KEY.items()}
    cols = ""
    for title, color, items in lanes:
        rows = "".join(f'<a class="wt" href="#ch-{k}"><span class="q">{q}</span><span class="arrow">→</span>{tile(k, "sm")}<b>{names[k]}</b></a>' for q, k in items)
        cols += f'<div class="lane"><div class="lane-h" style="background:{color}">{title}</div>{rows}</div>'
    return f"""
<div class="inner">
  <div class="kicker">Part 1 · Panel tour</div>
  <h1 class="display" id="which-tool" style="font-size:34pt;margin:2mm 0 2mm">Which tool do I need?</h1>
  <p class="lead" style="max-width:150mm">Start from what you want, not from the tool list. Every arrow is a link.</p>
  <div class="lanes mt2">{cols}</div>
  <div class="g2 mt3" style="column-gap:8mm">
    {tip("Pro tip · tools chain", "Select by Text <code>person</code> → Inpaint with Remove object (LaMa + Klein). Prompt from Layer → Send to Text to Image. Remove Background → Multi-Reference. Text to Image → Upscale.")}
    <div class="card"><h3 class="box">{line_icon("licence", size="3.6mm", stroke="#2b2b2b")} Licence compass</h3><p class="small">Client work? Stay on Apache-2.0 models: <b>FLUX.2 Klein 4B</b> (the starter) and <b>Qwen-Image-Layered</b> (Unflatten). <b>Qwen-Image 2.1</b> is research and evaluation only; <b>Flux1-dev, Flux Fill and Flux.2 dev</b> are non-commercial. The panel labels the restricted presets.</p></div>
  </div>
</div>"""


# ---------------------------------------------------------------- assemble the front of the book

def _anatomy_of_chapter():
    def blk(lbl, h, tone="#e9e3d6", fg="#5c564b"):
        return f'<div class="ac-b" style="height:{h}mm;background:{tone};color:{fg}">{lbl}</div>'
    left = (blk("Number, mascot, title", 15, "#2b2b2b", "#d7b64b") + blk("Story", 6) + blk("What it does · When to use it", 9)
            + blk("You'll need", 6) + blk("Mission", 6, "#fbf1cf", "#7d600f") + blk("At a glance", 4))
    right = (blk("Numbered steps", 15) + blk("Panel diagram", 13, "#333", "#ddd") + blk("Pro tip", 6, "#fbf1cf", "#7d600f")
             + blk("Screenshot placeholder", 6) + blk("Self-check", 7, "#ece5d6"))
    return f"""<div class="ac"><div class="kicker" style="margin-bottom:2mm">How a tool chapter works</div>
<div class="ac-spread"><div class="ac-pg">{left}<span>left page · meet the tool</span></div><div class="ac-pg">{right}<span>right page · do it</span></div></div>
<p class="small muted" style="margin-top:2mm">Every one of the sixteen Generate tools, plus Workflow and the Agent Bridge, gets this two-page spread. Gold numbers in the steps match the numbers on the panel diagram.</p></div>"""


def contents_page(book):
    rows = []
    for level, title, anchor, index in book.toc:
        cls = {0: "toc-part", 1: "toc-ch", 2: "toc-sub"}[level]
        rows.append(f'<a class="{cls}" href="#{anchor}"><span class="t">{title}</span><span class="lead-dots"></span><span class="p">{index + 1}</span></a>')
    half = (len(rows) + 1) // 2
    # split at a part boundary close to the middle
    split = half
    for i in range(half, len(rows)):
        if 'toc-part' in rows[i]:
            split = i
            break
    return f"""<div class="inner"><div class="kicker">Contents</div>
<h1 class="display" id="contents-h" style="font-size:40pt;margin:2mm 0 5mm">Where to find things</h1>
<div class="g2 toc" style="column-gap:9mm"><nav>{"".join(rows[:split])}</nav><nav>{"".join(rows[split:])}{_anatomy_of_chapter()}</nav></div></div>"""
