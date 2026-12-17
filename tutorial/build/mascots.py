"""The Layerlings: one body (a little stack of layers with a face), one prop per tool.

Every mascot shares the same 200 x 220 drawing space, outline weight and
eye/mouth vocabulary, so the cast reads as one family. A prop has a part drawn
behind the body and a part drawn in front of it.
"""

import itertools
import math

INK = "#1f1f1f"
_counter = itertools.count()

PALETTE = {
    "gold": "#e2b93b",
    "blue": "#4a83cb",
    "violet": "#8b74e0",
    "teal": "#35a58c",
    "orange": "#e88a2c",
    "coral": "#e8705f",
    "green": "#4fae6a",
    "slate": "#8a9bb0",
    "brown": "#c08f5c",
    "deepviolet": "#6f5bd6",
}


def _mix(hex_color, other="#ffffff", t=0.4):
    a = [int(hex_color[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(other[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def star(cx, cy, r, fill="#ffd95c", sw=2.2):
    pts = []
    for i in range(8):
        ang = math.pi / 4 * i - math.pi / 2
        rad = r if i % 2 == 0 else r * 0.38
        pts.append(f"{cx + rad * math.cos(ang):.1f},{cy + rad * math.sin(ang):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'


def gear(cx, cy, r, teeth=8, fill="#d6dce3"):
    pts = []
    for i in range(teeth * 4):
        ang = 2 * math.pi * i / (teeth * 4)
        rad = r if (i % 4) in (1, 2) else r * 0.78
        pts.append(f"{cx + rad * math.cos(ang):.1f},{cy + rad * math.sin(ang):.1f}")
    return (f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.32:.1f}" fill="{INK}"/>')


def arrow_head(x, y, angle_deg, size=9, fill=INK):
    a = math.radians(angle_deg)
    p1 = (x, y)
    p2 = (x - size * math.cos(a - 0.5), y - size * math.sin(a - 0.5))
    p3 = (x - size * math.cos(a + 0.5), y - size * math.sin(a + 0.5))
    return f'<polygon points="{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" fill="{fill}"/>'


def _eye(cx, cy, look, big=1.0):
    dx, dy = look
    rx, ry = 12 * big, 14 * big
    pr = 5.6 * big
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx:.1f}" ry="{ry:.1f}" fill="#fff" stroke="{INK}" stroke-width="2.6"/>'
            f'<circle cx="{cx + dx:.1f}" cy="{cy + dy:.1f}" r="{pr:.1f}" fill="{INK}"/>'
            f'<circle cx="{cx + dx - 1.8:.1f}" cy="{cy + dy - 2:.1f}" r="{1.7 * big:.1f}" fill="#fff"/>')


def _mouth(kind):
    if kind == "open":
        return f'<path d="M85 147 Q95 163 105 147 Z" fill="#7a2b2b" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
    if kind == "o":
        return f'<ellipse cx="95" cy="153" rx="5.5" ry="6.5" fill="#7a2b2b" stroke="{INK}" stroke-width="2.6"/>'
    if kind == "grin":
        return (f'<path d="M82 147 Q95 162 108 147" fill="#fff" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
                f'<path d="M84 149 L106 149" stroke="{INK}" stroke-width="1.4"/>')
    if kind == "smirk":
        return f'<path d="M86 151 Q98 157 107 146" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    return f'<path d="M84 148 Q95 159 106 148" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'


def _arm(side, pose, color):
    """Arms end in a little round hand. Returns (svg, hand_xy)."""
    if side == "l":
        table = {
            "down": ("M38 150 Q24 158 20 172", (20, 172)),
            "out": ("M38 140 Q20 138 10 128", (10, 128)),
            "up": ("M38 128 Q22 112 20 92", (20, 92)),
            "hold": ("M38 148 Q26 150 22 160", (22, 160)),
            "none": ("", None),
        }
    else:
        table = {
            "down": ("M152 150 Q166 158 170 172", (170, 172)),
            "out": ("M152 140 Q170 138 180 128", (180, 128)),
            "up": ("M152 128 Q168 112 170 92", (170, 92)),
            "hold": ("M152 148 Q164 150 168 160", (168, 160)),
            "none": ("", None),
        }
    d, hand = table[pose]
    if not d:
        return "", None
    svg = (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
           f'<circle cx="{hand[0]}" cy="{hand[1]}" r="6" fill="{color}" stroke="{INK}" stroke-width="2.6"/>')
    return svg, hand


def layerling(color, look=(0, 1), mouth="smile", arms=("down", "down"), back="", skin="", front="",
              over="", eyes=True, big_eye=None, blush=True, brows=None):
    c = PALETTE.get(color, color)
    c2, c3 = _mix(c, "#ffffff", 0.35), _mix(c, "#ffffff", 0.62)
    uid = next(_counter)
    left_arm, _ = _arm("l", arms[0], c)
    right_arm, _ = _arm("r", arms[1], c)
    parts = [
        f'<ellipse cx="96" cy="209" rx="62" ry="6.5" fill="rgba(0,0,0,0.28)"/>',
        back,
        f'<rect x="58" y="50" width="112" height="124" rx="20" fill="{c3}" stroke="{INK}" stroke-width="3"/>',
        f'<rect x="48" y="61" width="112" height="124" rx="20" fill="{c2}" stroke="{INK}" stroke-width="3"/>',
        f'<rect x="58" y="190" width="24" height="15" rx="7" fill="#2b2b2b" stroke="{INK}" stroke-width="2.4"/>',
        f'<rect x="108" y="190" width="24" height="15" rx="7" fill="#2b2b2b" stroke="{INK}" stroke-width="2.4"/>',
        left_arm,
        right_arm,
        f'<clipPath id="lb{uid}"><rect x="36" y="72" width="116" height="124" rx="22"/></clipPath>',
        f'<rect x="36" y="72" width="116" height="124" rx="22" fill="{c}"/>',
        f'<g clip-path="url(#lb{uid})">{skin}</g>',
        f'<rect x="36" y="72" width="116" height="124" rx="22" fill="none" stroke="{INK}" stroke-width="3"/>',
        f'<path d="M48 100 Q48 84 64 84" fill="none" stroke="#fff" stroke-opacity="0.45" stroke-width="4" stroke-linecap="round"/>',
    ]
    if eyes:
        le = _eye(76, 122, look, big=big_eye[0] if big_eye else 1.0)
        re = _eye(114, 122, look, big=big_eye[1] if big_eye else 1.0)
        parts += [le, re]
    if brows == "up":
        parts.append(f'<path d="M66 100 Q76 94 86 99 M104 99 Q114 94 124 100" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
    elif brows == "focus":
        parts.append(f'<path d="M66 101 L86 104 M104 104 L124 101" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
    if blush:
        parts.append('<ellipse cx="60" cy="146" rx="7" ry="4" fill="#ff8a8a" opacity="0.5"/>'
                     '<ellipse cx="130" cy="146" rx="7" ry="4" fill="#ff8a8a" opacity="0.5"/>')
    parts.append(_mouth(mouth))
    parts.append(front)
    parts.append(over)
    return parts


def _svg(parts, view="0 0 200 220", cls="mascot-svg", title=""):
    t = f"<title>{title}</title>" if title else ""
    return (f'<svg class="{cls}" viewBox="{view}" xmlns="http://www.w3.org/2000/svg" role="img" '
            f'aria-label="{title}">{t}{"".join(p for p in parts if p)}</svg>')


# ---------------------------------------------------------------- the cast

def prompto():
    front = (
        f'<path d="M140 57 L130 77 L156 57" fill="#fffdf8" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
        f'<rect x="118" y="8" width="76" height="52" rx="14" fill="#fffdf8" stroke="{INK}" stroke-width="3"/>'
        f'<rect x="136" y="55" width="22" height="6" fill="#fffdf8"/>'
        f'<path d="M131 22 H155 M143 22 V46" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M163 26 H182 M163 34 H182 M163 42 H175" stroke="{INK}" stroke-width="2.8" stroke-linecap="round"/>'
        + star(24, 40, 11) + star(42, 74, 6)
    )
    return layerling("gold", look=(3, -2), mouth="open", arms=("down", "up"), front=front, brows="up")


def remix():
    back = (f'<path d="M168 86 C194 120 186 164 160 184" fill="none" stroke="#ffd95c" stroke-width="3.5" stroke-linecap="round"/>'
            + arrow_head(160, 184, 125, 11, "#ffd95c"))
    front = (
        f'<rect x="2" y="114" width="54" height="44" rx="4" fill="#fffdf8" stroke="{INK}" stroke-width="3"/>'
        f'<path d="M8 152 L23 134 L33 145 L41 137 L50 152 Z" fill="#6fb27a" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
        f'<circle cx="44" cy="126" r="4.5" fill="#ffd95c" stroke="{INK}" stroke-width="1.8"/>'
        f'<path d="M24 108 C24 70 62 48 96 54" fill="none" stroke="#ffd95c" stroke-width="3.5" stroke-linecap="round"/>'
        + arrow_head(98, 54, 5, 11, "#ffd95c")
    )
    return layerling("blue", look=(-3, 0), mouth="smile", arms=("out", "down"), back=back, front=front)


def tweak():
    pencil = (
        f'<g transform="rotate(-16 100 60)">'
        f'<rect x="56" y="50" width="86" height="19" fill="#ffd95c" stroke="{INK}" stroke-width="3"/>'
        f'<path d="M56 56 H142 M56 63 H142" stroke="#d1a92c" stroke-width="1.6"/>'
        f'<rect x="38" y="50" width="18" height="19" rx="3" fill="#f29bb0" stroke="{INK}" stroke-width="3"/>'
        f'<rect x="53" y="50" width="7" height="19" fill="#c9c9c9" stroke="{INK}" stroke-width="2"/>'
        f'<polygon points="142,50 164,59.5 142,69" fill="#f3d9a6" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
        f'<polygon points="155,55.5 164,59.5 155,63.5" fill="{INK}"/></g>'
    )
    front = pencil + star(176, 30, 9) + star(186, 58, 5)
    return layerling("violet", look=(2, -1), mouth="grin", arms=("down", "hold"), front=front, brows="up")


def orbit():
    back = f'<path d="M4 132 A92 26 0 0 1 188 132" fill="none" stroke="#ffd95c" stroke-width="3" stroke-dasharray="7 6"/>'
    cam = (
        f'<rect x="82" y="35" width="18" height="11" rx="3" fill="#3a3a3a" stroke="{INK}" stroke-width="3"/>'
        f'<rect x="68" y="43" width="56" height="34" rx="7" fill="#3a3a3a" stroke="{INK}" stroke-width="3"/>'
        f'<circle cx="96" cy="60" r="11" fill="#6fb2e6" stroke="#eeeeee" stroke-width="3"/>'
        f'<circle cx="96" cy="60" r="4.5" fill="{INK}"/>'
        f'<rect x="110" y="47" width="8" height="5" rx="1" fill="#ffd95c"/>'
    )
    front = (cam + f'<path d="M188 132 A92 26 0 0 1 4 132" fill="none" stroke="#ffd95c" stroke-width="3" stroke-dasharray="7 6"/>'
             + arrow_head(6, 128, 200, 12, "#ffd95c"))
    return layerling("teal", look=(-2, 0), mouth="smile", arms=("down", "down"), back=back, front=front)


def scribbs():
    front = (
        f'<g transform="rotate(14 170 120)">'
        f'<rect x="162" y="46" width="17" height="14" rx="3" fill="#f29bb0" stroke="{INK}" stroke-width="3"/>'
        f'<rect x="162" y="58" width="17" height="7" fill="#c9c9c9" stroke="{INK}" stroke-width="2"/>'
        f'<rect x="162" y="64" width="17" height="92" fill="#ffd95c" stroke="{INK}" stroke-width="3"/>'
        f'<polygon points="162,156 170.5,178 179,156" fill="#f3d9a6" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
        f'<polygon points="167,169 170.5,178 174,169" fill="{INK}"/></g>'
        f'<path d="M108 212 C116 202 124 216 132 206 S148 214 154 204" fill="none" stroke="#ffd95c" stroke-width="3" stroke-linecap="round"/>'
        + star(28, 58, 10) + star(16, 94, 5)
    )
    return layerling("orange", look=(4, 1), mouth="smirk", arms=("down", "out"), front=front, brows="focus")


def patch():
    back = f'<rect x="22" y="54" width="156" height="156" rx="6" fill="none" stroke="#ffd95c" stroke-width="3" stroke-dasharray="8 6"/>'
    front = (
        f'<g transform="rotate(-24 134 104)"><rect x="118" y="97" width="32" height="13" rx="6.5" fill="#f3c9a0" stroke="{INK}" stroke-width="2.2"/>'
        f'<rect x="128" y="98.5" width="12" height="10" fill="#e3ad7f"/>'
        f'<circle cx="122" cy="103.5" r="1" fill="{INK}"/><circle cx="146" cy="103.5" r="1" fill="{INK}"/></g>'
        f'<path d="M22 164 L44 118" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
        f'<path d="M22 164 L44 118" stroke="#a86b35" stroke-width="5" stroke-linecap="round"/>'
        f'<rect x="38" y="110" width="12" height="10" rx="2" transform="rotate(25 44 115)" fill="#c9c9c9" stroke="{INK}" stroke-width="2"/>'
        f'<path d="M42 108 C38 96 46 88 54 92 C56 100 52 106 46 112 Z" fill="#ffd95c" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
    )
    return layerling("coral", look=(-3, -2), mouth="smile", arms=("hold", "down"), back=back, front=front)


def stretch():
    marks = "".join(
        f'<path d="{d}" fill="none" stroke="#ffd95c" stroke-width="3.5" stroke-linecap="round"/>'
        for d in ("M24 72 V58 H38", "M168 58 H182 V72", "M24 196 V210 H38", "M168 210 H182 V196")
    )
    front = (marks
             + f'<path d="M30 92 H6" stroke="#ffd95c" stroke-width="3.5" stroke-linecap="round"/>' + arrow_head(2, 92, 180, 12, "#ffd95c")
             + f'<path d="M162 92 H190" stroke="#ffd95c" stroke-width="3.5" stroke-linecap="round"/>' + arrow_head(196, 92, 0, 12, "#ffd95c")
             + f'<path d="M96 38 V16" stroke="#ffd95c" stroke-width="3.5" stroke-linecap="round"/>' + arrow_head(96, 9, 270, 12, "#ffd95c"))
    return layerling("green", look=(0, -2), mouth="open", arms=("up", "up"), front=front, brows="up")


def magnus():
    front = (
        f'<path d="M132 142 L164 176" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
        f'<path d="M132 142 L164 176" stroke="#a86b35" stroke-width="6.5" stroke-linecap="round"/>'
        f'<circle cx="114" cy="122" r="24" fill="#bfe3ff" fill-opacity="0.35" stroke="{INK}" stroke-width="5"/>'
        f'<path d="M100 108 Q106 102 114 102" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity="0.8"/>'
        f'<text x="14" y="62" font-family="Fraunces, Georgia, serif" font-weight="800" font-size="30" fill="#ffd95c" stroke="{INK}" stroke-width="1.4">4×</text>'
    )
    return layerling("blue", look=(1, 0), mouth="o", arms=("down", "hold"), front=front, big_eye=(1.0, 1.35))


def snip():
    checks = "".join(
        f'<rect x="{14 + i * 21.5:.1f}" y="{40 + j * 21.4:.1f}" width="21.5" height="21.4" fill="{"#d9d9d9" if (i + j) % 2 else "#f2f2f2"}"/>'
        for i in range(8) for j in range(7)
    )
    back = (f'<clipPath id="cb{next(_counter)}"><rect x="14" y="40" width="172" height="150" rx="10"/></clipPath>'
            f'<g opacity="0.9"><rect x="14" y="40" width="172" height="150" rx="10" fill="#f2f2f2"/>{checks}</g>'
            f'<rect x="14" y="40" width="172" height="150" rx="10" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    front = (
        f'<path d="M170 162 L196 128" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M170 162 L196 128" stroke="#e6e6e6" stroke-width="3.5" stroke-linecap="round"/>'
        f'<path d="M176 168 L200 140" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M176 168 L200 140" stroke="#e6e6e6" stroke-width="3.5" stroke-linecap="round"/>'
        f'<circle cx="164" cy="170" r="8" fill="none" stroke="{INK}" stroke-width="3.2"/>'
        f'<circle cx="178" cy="180" r="8" fill="none" stroke="{INK}" stroke-width="3.2"/>'
        f'<path d="M30 200 L30 60" stroke="#de5959" stroke-width="2.5" stroke-dasharray="5 5"/>'
    )
    return layerling("coral", look=(4, 0), mouth="grin", arms=("down", "hold"), back=back, front=front)


def marchie():
    front = (
        f'<rect x="28" y="64" width="132" height="140" rx="27" fill="none" stroke="#ffd95c" stroke-width="3" stroke-dasharray="7 5"/>'
        f'<path d="M96 22 V54 M88 22 H104 M88 54 H104" stroke="#ffd95c" stroke-width="3.5" stroke-linecap="round"/>'
        f'<path d="M170 124 L176 112" stroke="{INK}" stroke-width="2"/>'
        f'<rect x="148" y="86" width="50" height="24" rx="5" fill="#fffdf8" stroke="{INK}" stroke-width="2.6"/>'
        f'<circle cx="156" cy="98" r="2.6" fill="{INK}"/>'
        f'<text x="162" y="103" font-family="JetBrains Mono, monospace" font-size="12" font-weight="700" fill="{INK}">chair</text>'
    )
    return layerling("gold", look=(3, 1), mouth="smile", arms=("down", "out"), front=front)


def contour():
    dark = _mix(PALETTE["teal"], "#000000", 0.28)
    skin = "".join(
        f'<ellipse cx="98" cy="168" rx="{rx}" ry="{ry}" fill="none" stroke="{dark}" stroke-width="2.2"/>'
        for rx, ry in ((86, 52), (66, 38), (46, 25), (27, 14), (10, 5))
    )
    over = (f'<rect x="54" y="106" width="82" height="30" rx="15" fill="#7fdcff" fill-opacity="0.45" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M62 114 Q70 110 78 112" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" opacity="0.8"/>'
            f'<path d="M54 120 L40 116 M136 120 L150 116" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
    return layerling("teal", look=(0, 0), mouth="smile", arms=("down", "down"), skin=skin, over=over)


def echo():
    front = (
        f'<rect x="2" y="124" width="46" height="38" rx="4" fill="#fffdf8" stroke="{INK}" stroke-width="3"/>'
        f'<circle cx="25" cy="138" r="7" fill="#e8705f" stroke="{INK}" stroke-width="2"/>'
        f'<path d="M10 158 Q25 146 40 158" fill="#e8705f" stroke="{INK}" stroke-width="2"/>'
        f'<path d="M26 118 C24 92 34 70 52 60" fill="none" stroke="#ffd95c" stroke-width="3.2" stroke-linecap="round" stroke-dasharray="1 7"/>'
        f'<path d="M58 44 L52 62 L72 48" fill="#fffdf8" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
        f'<rect x="40" y="6" width="96" height="42" rx="12" fill="#fffdf8" stroke="{INK}" stroke-width="3"/>'
        f'<rect x="54" y="44" width="16" height="6" fill="#fffdf8"/>'
        f'<path d="M54 20 H122 M54 28 H122 M54 36 H100" stroke="{INK}" stroke-width="2.8" stroke-linecap="round"/>'
    )
    return layerling("violet", look=(-3, -3), mouth="open", arms=("hold", "down"), front=front)


def flapjack():
    slabs = ""
    for i, (y, x) in enumerate(((44, 52), (24, 58), (4, 46))):
        tone = ("#f4c36b", "#f0b44e", "#f7d084")[i]
        slabs += (f'<rect x="{x}" y="{y}" width="92" height="13" rx="6.5" fill="{tone}" stroke="{INK}" stroke-width="3"/>'
                  f'<path d="M{x + 10} {y + 5} H{x + 40}" stroke="#fff" stroke-opacity="0.6" stroke-width="2.4" stroke-linecap="round"/>')
    motion = ''.join(f'<path d="M{x} {y} v6" stroke="#ffd95c" stroke-width="2.6" stroke-linecap="round"/>' for x, y in ((40, 22), (44, 40), (156, 16), (152, 34)))
    return layerling("orange", look=(0, -4), mouth="o", arms=("up", "up"), front=slabs + motion, brows="up")


def splash():
    blobs = (
        f'<path d="M22 70 C14 58 26 46 36 54 C46 46 54 60 44 68 C50 78 34 84 30 76 C22 82 14 76 22 70 Z" fill="#8b74e0" stroke="{INK}" stroke-width="2.4"/>'
        f'<path d="M168 196 C160 186 172 176 180 184 C190 180 194 194 184 198 C182 206 170 206 168 196 Z" fill="#4a83cb" stroke="{INK}" stroke-width="2.4"/>'
        f'<circle cx="42" cy="96" r="5" fill="#ffd95c" stroke="{INK}" stroke-width="2"/>'
    )
    brush = (
        f'<path d="M156 136 L182 82" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M156 136 L182 82" stroke="#a86b35" stroke-width="5.5" stroke-linecap="round"/>'
        f'<rect x="176" y="68" width="14" height="12" rx="2" transform="rotate(26 183 74)" fill="#c9c9c9" stroke="{INK}" stroke-width="2.2"/>'
        f'<path d="M180 66 C178 50 190 40 198 46 C200 56 194 64 186 70 Z" fill="#e8705f" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
        f'<circle cx="196" cy="62" r="3" fill="#e8705f" stroke="{INK}" stroke-width="1.6"/>'
    )
    live = (f'<rect x="10" y="10" width="58" height="20" rx="10" fill="#de5959" stroke="{INK}" stroke-width="2.4"/>'
            f'<circle cx="22" cy="20" r="4" fill="#fff"/>'
            f'<text x="30" y="25" font-family="Source Sans 3, sans-serif" font-weight="800" font-size="13" fill="#fff" letter-spacing="1">LIVE</text>')
    return layerling("green", look=(3, -3), mouth="open", arms=("down", "up"), front=blobs + brush + live, brows="up")


def moodie():
    beret = (f'<path d="M44 80 C40 58 84 46 120 52 C150 56 156 72 146 82 C120 74 70 74 44 80 Z" fill="#c2453a" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
             f'<path d="M96 50 L100 40" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    palette = (f'<path d="M2 150 C0 124 34 112 56 124 C66 130 58 140 50 140 C44 142 46 152 54 156 C62 164 50 176 32 174 C14 172 4 164 2 150 Z" fill="#f3d9a6" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
               f'<circle cx="18" cy="138" r="5" fill="#ffd95c" stroke="{INK}" stroke-width="1.6"/>'
               f'<circle cx="32" cy="130" r="5" fill="#4a83cb" stroke="{INK}" stroke-width="1.6"/>'
               f'<circle cx="16" cy="156" r="5" fill="#e8705f" stroke="{INK}" stroke-width="1.6"/>'
               f'<circle cx="32" cy="162" r="5" fill="#4fae6a" stroke="{INK}" stroke-width="1.6"/>')
    return layerling("violet", look=(-2, -1), mouth="smirk", arms=("hold", "down"), front=beret + palette)


def maestro():
    frames = ""
    for x, y, inner in ((4, 58, "tree"), (30, 20, "person"), (70, 2, "pot")):
        frames += f'<rect x="{x}" y="{y}" width="36" height="30" rx="3" fill="#fffdf8" stroke="{INK}" stroke-width="2.6"/>'
        if inner == "tree":
            frames += f'<circle cx="{x + 18}" cy="{y + 12}" r="7" fill="#4fae6a" stroke="{INK}" stroke-width="1.6"/><path d="M{x + 18} {y + 19} V{y + 26}" stroke="{INK}" stroke-width="2"/>'
        elif inner == "person":
            frames += f'<circle cx="{x + 18}" cy="{y + 11}" r="5" fill="#e8705f" stroke="{INK}" stroke-width="1.6"/><path d="M{x + 8} {y + 27} Q{x + 18} {y + 15} {x + 28} {y + 27}" fill="#e8705f" stroke="{INK}" stroke-width="1.6"/>'
        else:
            frames += f'<ellipse cx="{x + 18}" cy="{y + 18}" rx="9" ry="7" fill="#4a83cb" stroke="{INK}" stroke-width="1.6"/><path d="M{x + 27} {y + 16} q6 -2 6 4" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    front = (frames
             + f'<path d="M154 140 L190 96" stroke="{INK}" stroke-width="3.2" stroke-linecap="round"/><circle cx="191" cy="95" r="3.4" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
             + f'<path d="M168 70 Q182 62 186 76 M176 52 Q194 44 196 62" fill="none" stroke="#ffd95c" stroke-width="2.6" stroke-linecap="round"/>'
             + f'<polygon points="80,170 96,178 80,186" fill="{INK}"/><polygon points="112,170 96,178 112,186" fill="{INK}"/><circle cx="96" cy="178" r="3.6" fill="{INK}"/>')
    return layerling("blue", look=(3, -3), mouth="smile", arms=("down", "hold"), front=front, brows="up")


def nodey():
    node = lambda x, y, col: (f'<rect x="{x}" y="{y}" width="52" height="30" rx="5" fill="#fffdf8" stroke="{INK}" stroke-width="2.6"/>'
                              f'<rect x="{x}" y="{y}" width="52" height="9" rx="4" fill="{col}" stroke="{INK}" stroke-width="2.6"/>'
                              f'<path d="M{x + 7} {y + 17} H{x + 32} M{x + 7} {y + 23} H{x + 24}" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>')
    front = (
        f'<path d="M86 26 C104 26 104 46 126 46" fill="none" stroke="#ffd95c" stroke-width="3.2"/>'
        f'<path d="M152 61 C152 70 122 66 112 74" fill="none" stroke="#8fb4e6" stroke-width="3.2"/>'
        + node(34, 10, "#e2b93b") + node(126, 32, "#8b74e0")
        + f'<circle cx="86" cy="26" r="4" fill="#ffd95c" stroke="{INK}" stroke-width="2"/>'
        + f'<circle cx="126" cy="46" r="4" fill="#ffd95c" stroke="{INK}" stroke-width="2"/>'
        + f'<circle cx="152" cy="62" r="4" fill="#8fb4e6" stroke="{INK}" stroke-width="2"/>'
        + f'<circle cx="150" cy="168" r="15" fill="#6f5bd6" stroke="{INK}" stroke-width="2.6"/>'
        + f'<text x="150" y="172" text-anchor="middle" font-family="Source Sans 3, sans-serif" font-weight="800" font-size="10" fill="#fff">NEW</text>'
    )
    return layerling("gold", look=(2, -3), mouth="grin", arms=("down", "down"), front=front, brows="up")


def relay():
    front = (
        f'<path d="M40 112 C38 44 154 44 152 112" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
        f'<path d="M40 112 C38 44 154 44 152 112" fill="none" stroke="#555" stroke-width="3" stroke-linecap="round"/>'
        f'<rect x="26" y="98" width="18" height="30" rx="6" fill="#3a3a3a" stroke="{INK}" stroke-width="3"/>'
        f'<rect x="148" y="98" width="18" height="30" rx="6" fill="#3a3a3a" stroke="{INK}" stroke-width="3"/>'
        f'<path d="M156 128 C156 152 136 160 118 158" fill="none" stroke="{INK}" stroke-width="3"/>'
        f'<circle cx="114" cy="158" r="5" fill="#3a3a3a" stroke="{INK}" stroke-width="2"/>'
        + "".join(f'<path d="M{176 - r * 0.2:.0f} {40 - r} A{r} {r} 0 0 1 {176 + r:.0f} {40 + r * 0.1:.0f}" fill="none" stroke="#ffd95c" stroke-width="3" stroke-linecap="round"/>' for r in (8, 15, 22))
    )
    return layerling("deepviolet", look=(2, 1), mouth="smile", arms=("down", "down"), front=front)


def spanner():
    hat = (f'<path d="M52 78 C52 40 140 40 140 78 Z" fill="#ffd95c" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
           f'<path d="M96 44 V78" stroke="{INK}" stroke-width="2.4"/>'
           f'<rect x="38" y="74" width="116" height="11" rx="5.5" fill="#ffd95c" stroke="{INK}" stroke-width="3"/>')
    wrench = (f'<path d="M152 156 L184 116" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
              f'<path d="M152 156 L184 116" stroke="#aab2ba" stroke-width="7" stroke-linecap="round"/>'
              f'<circle cx="188" cy="110" r="11" fill="#aab2ba" stroke="{INK}" stroke-width="2.8"/>'
              f'<rect x="184" y="98" width="9" height="10" fill="#2b2b2b" transform="rotate(38 188 103)"/>')
    return layerling("orange", look=(-2, 0), mouth="grin", arms=("down", "hold"), front=hat + wrench, brows="focus")


def cog():
    return layerling("slate", look=(0, -2), mouth="smile", arms=("down", "down"), front=gear(96, 50, 26) + gear(150, 30, 12, 6, "#ffd95c"))


def index():
    clip = (f'<rect x="126" y="118" width="58" height="74" rx="5" fill="#c9a26b" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="132" y="128" width="46" height="58" rx="2" fill="#fffdf8" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="142" y="112" width="26" height="12" rx="3" fill="#aab2ba" stroke="{INK}" stroke-width="2.4"/>'
            + "".join(f'<path d="M137 {140 + i * 12} l4 4 l7 -8" fill="none" stroke="#2f7a49" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
                      f'<path d="M152 {140 + i * 12} H172" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>' for i in range(4)))
    return layerling("teal", look=(3, 2), mouth="smile", arms=("down", "hold"), front=clip)


def tock():
    front = (
        f'<path d="M32 70 A74 74 0 0 1 150 54" fill="none" stroke="#ffd95c" stroke-width="3.2" stroke-linecap="round"/>'
        + arrow_head(30, 76, 112, 12, "#ffd95c")
        + f'<path d="M150 150 C144 132 128 132 124 146" fill="none" stroke="#b08a3a" stroke-width="2.4"/>'
        + f'<rect x="161" y="124" width="10" height="8" rx="2" fill="#d1a92c" stroke="{INK}" stroke-width="2"/>'
        + f'<circle cx="166" cy="152" r="21" fill="#fffdf8" stroke="{INK}" stroke-width="3.2"/>'
        + f'<circle cx="166" cy="152" r="16" fill="none" stroke="#d1a92c" stroke-width="2"/>'
        + f'<path d="M166 152 V140 M166 152 L175 157" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>'
    )
    return layerling("slate", look=(4, 2), mouth="smile", arms=("down", "hold"), front=front)


def wally():
    cards = (f'<rect x="118" y="134" width="22" height="30" rx="3" fill="#2f7a49" stroke="{INK}" stroke-width="2.4"/>'
             f'<rect x="140" y="128" width="22" height="34" rx="3" fill="#6a4fa0" stroke="{INK}" stroke-width="2.4"/>'
             f'<rect x="162" y="136" width="22" height="28" rx="3" fill="#a8761f" stroke="{INK}" stroke-width="2.4"/>')
    wallet = (f'<rect x="110" y="152" width="84" height="48" rx="8" fill="#8a5a2b" stroke="{INK}" stroke-width="3"/>'
              f'<path d="M110 166 H194" stroke="{INK}" stroke-width="2.4"/>'
              f'<rect x="168" y="160" width="22" height="14" rx="5" fill="#a87a45" stroke="{INK}" stroke-width="2.4"/>'
              f'<circle cx="178" cy="167" r="2.6" fill="#ffd95c"/>')
    return layerling("green", look=(4, 2), mouth="grin", arms=("down", "hold"), front=cards + wallet)


def porter():
    box = (f'<rect x="116" y="140" width="80" height="60" rx="4" fill="#d9a86a" stroke="{INK}" stroke-width="3"/>'
           f'<path d="M116 156 H196 M156 140 V156" stroke="{INK}" stroke-width="2.4"/>'
           f'<path d="M140 176 l16 -8 l16 8 l-16 8 z M140 184 l16 8 l16 -8" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
           f'<path d="M180 120 V96" stroke="#ffd95c" stroke-width="3.4" stroke-linecap="round"/>' + arrow_head(180, 88, 270, 11, "#ffd95c"))
    return layerling("brown", look=(3, 2), mouth="smile", arms=("down", "hold"), front=box)


def peek():
    front = (
        f'<rect x="84" y="114" width="22" height="12" rx="4" fill="#3a3a3a" stroke="{INK}" stroke-width="2.6"/>'
        f'<circle cx="74" cy="122" r="17" fill="#3a3a3a" stroke="{INK}" stroke-width="3"/>'
        f'<circle cx="116" cy="122" r="17" fill="#3a3a3a" stroke="{INK}" stroke-width="3"/>'
        f'<circle cx="74" cy="122" r="10" fill="#6fb2e6" stroke="#eee" stroke-width="2"/>'
        f'<circle cx="116" cy="122" r="10" fill="#6fb2e6" stroke="#eee" stroke-width="2"/>'
        f'<circle cx="70" cy="118" r="3" fill="#fff"/><circle cx="112" cy="118" r="3" fill="#fff"/>'
    )
    return layerling("blue", mouth="o", arms=("hold", "hold"), front=front, eyes=False)


def ranger():
    hat = (f'<ellipse cx="94" cy="78" rx="64" ry="12" fill="#c9a26b" stroke="{INK}" stroke-width="3"/>'
           f'<path d="M62 78 C62 44 126 44 126 78 Z" fill="#c9a26b" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
           f'<rect x="63" y="64" width="62" height="8" fill="#6b4a2b"/>')
    torch = (f'<polygon points="180,118 200,92 200,148" fill="#ffd95c" opacity="0.45"/>'
             f'<rect x="160" y="112" width="24" height="14" rx="3" fill="#3a3a3a" stroke="{INK}" stroke-width="2.6" transform="rotate(-8 172 119)"/>')
    return layerling("green", look=(4, -1), mouth="smile", arms=("down", "out"), front=hat + torch, brows="focus")


def lexi():
    front = (
        f'<circle cx="76" cy="122" r="17" fill="#fff" fill-opacity="0.12" stroke="{INK}" stroke-width="3.2"/>'
        f'<circle cx="114" cy="122" r="17" fill="#fff" fill-opacity="0.12" stroke="{INK}" stroke-width="3.2"/>'
        f'<path d="M93 120 Q95 116 97 120" fill="none" stroke="{INK}" stroke-width="3"/>'
        f'<path d="M110 158 L150 150 L190 158 L190 196 L150 188 L110 196 Z" fill="#fffdf8" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
        f'<path d="M150 150 V188" stroke="{INK}" stroke-width="2.4"/>'
        f'<path d="M118 166 L142 162 M118 174 L142 170 M158 162 L182 166 M158 170 L182 174" stroke="#9a9384" stroke-width="2" stroke-linecap="round"/>'
    )
    return layerling("violet", look=(2, 2), mouth="smile", arms=("down", "hold"), front=front)


def champion():
    crown = (f'<polygon points="58,80 62,42 80,62 96,34 112,62 130,42 134,80" fill="#ffd95c" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
             f'<circle cx="96" cy="66" r="5" fill="#e8705f" stroke="{INK}" stroke-width="2"/>'
             f'<circle cx="74" cy="70" r="3.5" fill="#4a83cb" stroke="{INK}" stroke-width="1.6"/>'
             f'<circle cx="118" cy="70" r="3.5" fill="#4fae6a" stroke="{INK}" stroke-width="1.6"/>')
    confetti = "".join(f'<rect x="{x}" y="{y}" width="7" height="4" rx="1" fill="{c}" transform="rotate({r} {x} {y})"/>'
                       for x, y, c, r in ((20, 40, "#8b74e0", 30), (172, 52, "#e8705f", -20), (30, 98, "#4a83cb", 60), (184, 96, "#4fae6a", 15), (12, 160, "#ffd95c", -35), (190, 170, "#ffd95c", 45)))
    return layerling("gold", look=(0, -2), mouth="open", arms=("up", "up"), front=crown + confetti, brows="up")


CAST = {
    "text-to-image": ("Prompto", prompto),
    "image-to-image": ("Remix", remix),
    "edit-image": ("Tweak", tweak),
    "camera-angle": ("Orbit", orbit),
    "sketch-to-image": ("Scribbs", scribbs),
    "inpaint": ("Patch", patch),
    "outpaint": ("Stretch", stretch),
    "upscale": ("Magnus", magnus),
    "remove-background": ("Snip", snip),
    "select-by-text": ("Marchie", marchie),
    "layer-maps": ("Contour", contour),
    "prompt-from-layer": ("Echo", echo),
    "unflatten": ("Flapjack", flapjack),
    "live-painting": ("Splash", splash),
    "style-reference": ("Moodie", moodie),
    "multi-reference": ("Maestro", maestro),
    "workflow": ("Nodey", nodey),
    "agent-bridge": ("Relay", relay),
    "setup": ("Spanner", spanner),
    "settings": ("Cog", cog),
    "workflow-presets": ("Index", index),
    "history": ("Tock", tock),
    "prompt-wallet": ("Wally", wally),
    "layer-tools": ("Porter", porter),
    "preview": ("Peek", peek),
    "field-guide": ("Ranger", ranger),
    "glossary": ("Lexi", lexi),
    "champion": ("Champ", champion),
}


def mascot_svg(key, cls="mascot-svg"):
    name, fn = CAST[key]
    return _svg(fn(), cls=cls, title=f"{name}, an illustrated mascot")


def name_of(key):
    return CAST[key][0]
