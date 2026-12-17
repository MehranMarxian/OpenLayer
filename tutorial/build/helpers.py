"""Small HTML builders shared by the print edition and the companion page."""

import base64
import html
import os

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
GH = "https://github.com/MehranMarxian/OpenLayer"
LINKS = {
    "repo": GH,
    "releases": f"{GH}/releases",
    "ccx": f"{GH}/releases/latest/download/openlayer-latest.ccx",
    "discussions": f"{GH}/discussions",
    "issues": f"{GH}/issues",
    "tester": f"{GH}/issues/new?template=tester_report.yml",
    "exchange": "https://exchange.adobe.com/apps/cc/1e827d3d",
    "site": "https://mehran-ahmadi.com/OpenLayer/",
    "getting-started": f"{GH}/blob/main/docs/getting-started.md",
    "limitations": f"{GH}/blob/main/docs/known-limitations.md",
    "model-guide": f"{GH}/blob/main/docs/model-guide.md",
    "custom-workflows": f"{GH}/blob/main/docs/custom-workflows.md",
    "bridge": f"{GH}/blob/main/bridge/README.md",
    "mcp-doc": f"{GH}/blob/main/docs/mcp-bridge.md",
    "changelog": f"{GH}/blob/main/CHANGELOG.md",
    "readme": f"{GH}#readme",
    "smoke": f"{GH}/blob/main/docs/uxp-smoke-checklist.md",
    "comfyui": "https://github.com/comfyanonymous/ComfyUI",
    "privacy": "https://mehran-ahmadi.com/OpenLayer/privacy.html",
    "cropstitch": "https://github.com/lquesada/ComfyUI-Inpaint-CropAndStitch",
    "controlnet-aux": "https://github.com/Fannovel16/comfyui_controlnet_aux",
    "ipadapter": "https://github.com/cubiq/ComfyUI_IPAdapter_plus",
    "florence": "https://github.com/kijai/ComfyUI-Florence2",
    "artventure": "https://github.com/sipherxyz/comfyui-art-venture",
    "gguf": "https://github.com/city96/ComfyUI-GGUF",
}

TOOL_ICON_FILES = {
    "text-to-image": "text-to-image.png",
    "image-to-image": "image-to-image.png",
    "edit-image": "edit-image.png",
    "camera-angle": "camera-angle.png",
    "sketch-to-image": "sketch-to-image.png",
    "inpaint": "inpaint.png",
    "outpaint": "outpaint.png",
    "upscale": "upscale.png",
    "remove-background": "remove-background.png",
    "select-by-text": "select-by-text.png",
    "layer-maps": "layer-maps.png",
    "prompt-from-layer": "prompt-from-layer.png",
    "unflatten": "unflatten.png",
    "live-painting": "live-painting.png",
    "style-reference": "style-reference.png",
    "multi-reference": "multi-reference.png",
    "workflow-presets": "workflow-presets.png",
    "workflow": "workflow.png",
    "layer-tools": "layer-tools.png",
    "history": "history.png",
    "prompt-wallet": "prompt-wallet.png",
    "settings": "settings.png",
}

_icon_cache = {}


def tool_icon_uri(key):
    if key not in _icon_cache:
        path = os.path.join(REPO, "src", "icons", "tools", TOOL_ICON_FILES[key])
        with open(path, "rb") as fh:
            _icon_cache[key] = "data:image/png;base64," + base64.b64encode(fh.read()).decode()
    return _icon_cache[key]


def brand_icon_uri():
    key = "__brand"
    if key not in _icon_cache:
        with open(os.path.join(REPO, "src", "icons", "openlayer-icon-225.png"), "rb") as fh:
            _icon_cache[key] = "data:image/png;base64," + base64.b64encode(fh.read()).decode()
    return _icon_cache[key]


# The guide's own line icons, drawn to sit beside the panel's 128 px set:
# round caps, even stroke, 24 px grid. Used where the panel has no icon.
LINE = {
    "setup": '<path d="M14.5 6.5a4 4 0 0 0-5.3 5.3L4 17l3 3 5.2-5.2a4 4 0 0 0 5.3-5.3l-2.6 2.6-2.4-.6-.6-2.4z"/>',
    "preview": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 9h18"/><circle cx="12" cy="14" r="2.6"/>',
    "bridge": '<path d="M7 7l10 10M7 17L17 7"/><circle cx="5" cy="5" r="2.2"/><circle cx="19" cy="19" r="2.2"/><circle cx="19" cy="5" r="2.2"/><circle cx="5" cy="19" r="2.2"/><circle cx="12" cy="12" r="2.4"/>',
    "enhance": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z"/>',
    "flag": '<path d="M5 21V4"/><path d="M5 4h11l-2 4 2 4H5"/>',
    "tip": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-4 10.5c.9.9 1.4 1.8 1.5 3h5c.1-1.2.6-2.1 1.5-3A6 6 0 0 0 12 3z"/>',
    "check": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M7.5 12.5l3 3 6-7"/>',
    "warn": '<path d="M12 3l9.5 17h-19z"/><path d="M12 10v4.5M12 17.5v.2"/>',
    "licence": '<path d="M12 3v18M5 7h14"/><path d="M5 7l-3 7a3.5 3.5 0 0 0 6 0zM19 7l-3 7a3.5 3.5 0 0 0 6 0z"/><path d="M8 21h8"/>',
    "story": '<path d="M4 5.5C6.5 4 9.5 4 12 5.5 14.5 4 17.5 4 20 5.5V19c-2.5-1.5-5.5-1.5-8 0-2.5-1.5-5.5-1.5-8 0z"/><path d="M12 5.5V19"/>',
    "time": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    "disk": '<ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6"/><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
    "camera": '<path d="M4 8h3l1.5-2.5h7L17 8h3v11H4z"/><circle cx="12" cy="13.5" r="3.5"/>',
    "link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "map": '<path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2z"/><path d="M9 4v14M15 6v14"/>',
    "terminal": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9l3 3-3 3M12.5 15H17"/>',
    "folder": '<path d="M3 6.5A1.5 1.5 0 0 1 4.5 5H9l2 2.5h8.5A1.5 1.5 0 0 1 21 9v9.5a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 18.5z"/>',
    "gpu": '<rect x="5" y="5" width="14" height="14" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 2v3M15 2v3M9 19v3M15 19v3M2 9h3M2 15h3M19 9h3M19 15h3"/>',
    "lock": '<rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/><path d="M12 14.5v2.5"/>',
    "plug": '<path d="M9 3v5M15 3v5M6 8h12v3a6 6 0 0 1-12 0z"/><path d="M12 17v4"/>',
    "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    "seed": '<rect x="3.5" y="3.5" width="17" height="17" rx="3.5"/><circle cx="8.5" cy="8.5" r="1.3"/><circle cx="15.5" cy="15.5" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="15.5" cy="8.5" r="1.3"/><circle cx="8.5" cy="15.5" r="1.3"/>',
    "node": '<rect x="2.5" y="4" width="7" height="6" rx="1.5"/><rect x="14.5" y="14" width="7" height="6" rx="1.5"/><path d="M9.5 7C15 7 9 17 14.5 17"/>',
    "lora": '<path d="M4 20c4-1 6-4 7-8s4-7 9-8"/><circle cx="7" cy="17" r="1.6"/><circle cx="17" cy="6.5" r="1.6"/>',
    "denoise": '<path d="M3 12c2-5 4-5 6 0s4 5 6 0 4-5 6 0"/><path d="M3 18h18" stroke-dasharray="1.5 2.5"/>',
    "mask": '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="12" cy="12" r="5" fill="currentColor" fill-opacity=".35"/>',
    "alpha": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h6V3M9 15h6V9M15 21v-6h6M3 15h6v6M15 3v6h6"/>',
    "vram": '<rect x="3" y="7" width="18" height="10" rx="1.5"/><path d="M7 7v10M11 7v10M15 7v10M5 17v3M19 17v3"/>',
    "port": '<circle cx="12" cy="12" r="9"/><path d="M8 12h8M12 8v8"/>',
    "checkpoint": '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M12 12l8-4.5M12 12v9M12 12L4 7.5"/>',
    "addon": '<path d="M9 3h6v4a2 2 0 1 0 0 4v4h-4a2 2 0 1 0-4 0H3V9h4a2 2 0 1 0 0-4V3z"/>',
    "ccx": '<path d="M12 3v11M8 10l4 4 4-4"/><path d="M4 16v3a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-3"/>',
    "health": '<path d="M3 12h4l2-5 4 10 2-5h6"/>',
    "privacy": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "certificate": '<rect x="3" y="4" width="18" height="12" rx="1.5"/><circle cx="12" cy="16" r="3.2"/><path d="M10 18.8V22l2-1.2 2 1.2v-3.2"/>',
    "quest": '<path d="M5 20l4-11 6 6-11 4z"/><path d="M14 4l6 6M17 3l4 4"/>',
    "cancel": '<circle cx="12" cy="12" r="9"/><path d="M8.5 8.5l7 7M15.5 8.5l-7 7"/>',
    "import": '<path d="M12 3v10M8 9l4 4 4-4"/><path d="M4 15l8 5 8-5"/>',
    "capture": '<path d="M4 8V5a1 1 0 0 1 1-1h3M16 4h3a1 1 0 0 1 1 1v3M20 16v3a1 1 0 0 1-1 1h-3M8 20H5a1 1 0 0 1-1-1v-3"/><circle cx="12" cy="12" r="3"/>',
    "selection": '<rect x="4" y="4" width="16" height="16" rx="1" stroke-dasharray="3 2.4"/>',
    "dot": '<circle cx="12" cy="12" r="5"/>',
}


def line_icon(name, size=None, stroke="currentColor", width=1.8, cls="li"):
    style = f' style="width:{size};height:{size}"' if size else ""
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="{stroke}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{style}>{LINE[name]}</svg>')


def esc(text):
    return html.escape(text, quote=True)


def ui(label, tone=""):
    """A panel control, written the way the panel writes it."""
    return f'<span class="ui {tone}">{esc(label)}</span>'


def code(text):
    return f"<code>{esc(text)}</code>"


def badge(text, kind):
    return f'<span class="badge {kind}">{esc(text)}</span>'


def ext(href_key_or_url, text):
    href = LINKS.get(href_key_or_url, href_key_or_url)
    return f'<a class="x" href="{esc(href)}">{text}</a>'


def intl(anchor, text):
    return f'<a class="int" href="#{anchor}">{text}</a>'


def tile(key, size="", svg_name=None):
    if svg_name:
        inner = line_icon(svg_name, stroke="#ffffff", width=1.7)
    else:
        inner = f'<img src="{tool_icon_uri(key)}" alt="">'
    return f'<span class="tile {size}">{inner}</span>'


def check(name, label=""):
    return f'<span class="ff-check" data-ff="check" data-name="{esc(name)}" aria-label="{esc(label)}"></span>'


def field(name, tall=False, boxed=False, label=""):
    cls = "ff-text" + (" tall" if tall else "") + (" box" if boxed else "")
    multi = "1" if tall else "0"
    return f'<span class="{cls}" data-ff="text" data-multiline="{multi}" data-name="{esc(name)}" aria-label="{esc(label)}"></span>'


def shot(sid, desc, height="40mm", extra_style=""):
    return (f'<div class="shot" style="height:{height};{extra_style}"><span class="id">{esc(sid)}</span>'
            f'{line_icon("camera", stroke="#7d7461")}<div class="lab">Screenshot placeholder</div>'
            f'<div class="desc">{desc}</div></div>')


def tip(title, body):
    return (f'<div class="tip">{line_icon("tip", cls="ico", stroke="#6e540c")}'
            f'<h3 class="box">{title}</h3><div class="small">{body}</div></div>')


def mission(key, title, body, xp=100):
    return (f'<div class="mission">{line_icon("flag", cls="flag", stroke="#1f1f1f", width=2)}'
            f'<h3 class="box">Mission · {esc(title)} <span class="xp">+{xp} XP</span></h3>'
            f'<div class="small mb1">{body}</div>'
            f'<div class="small row" style="align-items:center">{check("mission." + key, "Mission complete")}<b>Mission complete</b></div></div>')


def steps(items):
    lis = "".join(f"<li>{it}</li>" for it in items)
    return f'<ol class="steps">{lis}</ol>'


# ---------------------------------------------------------------- panel mock-up

def mock(spec, icon_key=None, title="", width="100%"):
    """Draw a simplified panel screen. Every label must be the panel's own."""
    rows = []
    for item in spec:
        kind = item[0]
        n = item[-1] if isinstance(item[-1], int) and not isinstance(item[-1], bool) else None
        call = f'<span class="m-callout" style="right:-3.4mm;top:.2mm">{n}</span>' if n else ""
        if kind == "nav":
            img = f'<img src="{tool_icon_uri(icon_key)}" alt="">' if icon_key else ""
            rows.append(f'<div class="m-nav"><span class="m-back">Back to Tools</span><span class="m-title">{img}{esc(title)}</span></div>')
        elif kind == "status":
            rows.append(f'<div class="m-status"><i></i>{esc(item[1])}</div>')
        elif kind == "sec":
            rows.append(f'<div class="m-head" style="position:relative"><b>{esc(item[1])}</b><span>{esc(item[2])}</span>{call}</div>')
        elif kind == "btns":
            btns = "".join(f'<span class="m-btn {tone}">{esc(lbl)}</span>' for lbl, tone in item[1])
            rows.append(f'<div class="m-btns" style="position:relative">{btns}{call}</div>')
        elif kind == "src":
            rows.append(f'<div class="m-src" style="position:relative;margin-bottom:1.1mm"><span class="m-thumb"></span><span><b>{esc(item[1])}</b><br><span style="color:#9a9a9a">{esc(item[2])}</span></span>{call}</div>')
        elif kind == "lbl":
            dots = '<span class="dots"><i style="background:#2f7a49"></i><i style="background:#6a4fa0"></i><i style="background:#a8761f"></i></span>' if item[2] else ""
            rows.append(f'<div class="m-lbl" style="position:relative"><span>{esc(item[1])}</span>{dots}{call}</div>')
        elif kind == "input":
            cls = "m-input" + (" area" if item[2] else "") + (" val" if len(item) > 3 and item[3] is True else "")
            rows.append(f'<div class="{cls}" style="position:relative">{esc(item[1])}{call}</div>')
        elif kind == "pick":
            rows.append(f'<div class="m-lbl"><span>{esc(item[1])}</span></div><div class="m-pick" style="position:relative">{esc(item[2])}{call}</div>')
        elif kind == "pair":
            (l1, v1), (l2, v2) = item[1]
            rows.append(f'<div class="m-pair" style="position:relative"><div><div class="m-lbl"><span>{esc(l1)}</span></div><div class="m-input val">{esc(v1)}</div></div>'
                        f'<div><div class="m-lbl"><span>{esc(l2)}</span></div><div class="m-input val">{esc(v2)}</div></div>{call}</div>')
        elif kind == "gen":
            rows.append(f'<div class="m-btns" style="position:relative;margin-top:1.4mm"><span class="m-btn gen">{esc(item[1])}</span>{call}</div>')
        elif kind == "preview":
            rows.append(f'<div class="m-preview" style="position:relative">{esc(item[1])}{call}</div>')
        elif kind == "imp":
            label2 = item[1] if len(item) > 1 and isinstance(item[1], str) else "Import Automatically"
            rows.append(f'<div class="m-btns" style="position:relative"><span class="m-btn imp">Import to Layers</span><span class="m-btn tog">{esc(label2)}</span>{call}</div>')
        elif kind == "open":
            rows.append(f'<div class="m-sec">')
        elif kind == "close":
            rows.append("</div>")
        elif kind == "raw":
            rows.append(item[1])
    return f'<div class="mock" style="width:{width}">{"".join(rows)}</div>'
