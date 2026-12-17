"""The two-page spread every tool chapter uses: an opener and a walkthrough."""

from helpers import badge, esc, field, line_icon, mission, mock, shot, steps, tile, tip, TOOL_ICON_FILES
from mascots import mascot_svg, name_of

GRAIN = ('<svg class="grain" viewBox="0 0 210 132" preserveAspectRatio="none" aria-hidden="true">'
         '<defs><pattern id="dots" width="4" height="4" patternUnits="userSpaceOnUse">'
         '<circle cx="1" cy="1" r=".35" fill="#ffffff" fill-opacity=".07"/></pattern></defs>'
         '<rect width="210" height="132" fill="url(#dots)"/>'
         '<circle cx="168" cy="58" r="56" fill="#ffffff" fill-opacity=".035"/>'
         '<circle cx="168" cy="58" r="40" fill="#ffffff" fill-opacity=".03"/></svg>')


def status_badge(status):
    return badge("Experimental", "exp") if status == "experimental" else badge("Stable", "stable")


def opener(ch, num):
    key = ch["key"]
    icon = tile(key, "") if key in TOOL_ICON_FILES else tile(key, "", svg_name=ch.get("svg_icon", "dot"))
    badges = status_badge(ch["status"]) + "".join(badge(t, k) for t, k in ch.get("badges", []))
    when = "".join(f"<li>{w}</li>" for w in ch["when"])
    needs = "".join(f"<dt>{esc(k)}</dt><dd>{v}</dd>" for k, v in ch["needs"])
    m_title, m_body = ch["mission"]
    return f"""
<div class="opener-top">{GRAIN}
  <div class="chnum">{num:02d}</div>
  <div class="mascot">{mascot_svg(ch.get("mascot", key))}</div>
  <div class="titles">
    <div class="toolname">{icon}<span class="nm">{esc(ch["name"])}</span></div>
    <h1 class="display" id="ch-{key}">{ch["title"]}</h1>
    <div class="sub">{ch["sub"]}</div>
  </div>
  <div class="nametag"><b>Meet {esc(name_of(ch.get("mascot", key)))}</b>{ch["nametag"]}</div>
  <div class="badges">{badges}</div>
</div>
<div class="opener-body">
  <div class="g2" style="grid-template-columns: 1.08fr .92fr; column-gap: 7mm;">
    <div>
      <div class="story mb3"><svg class="qm" viewBox="0 0 24 24"><path d="M3 21v-7c0-6 3-9 8-10v3c-3 1-4 3-4 6h4v8zm11 0v-7c0-6 3-9 8-10v3c-3 1-4 3-4 6h4v8z" fill="#d7b64b"/></svg><p class="lead">{ch["story"]}</p></div>
      <h3 class="box kicker" style="color:var(--text)">What it does</h3>
      <p class="small">{ch["what"]}</p>
      <h3 class="box kicker mt2" style="color:var(--text)">When to use it</h3>
      <ul class="small bul">{when}</ul>
    </div>
    <div>
      <div class="card mb3"><h3 class="box">You'll need</h3><dl class="needs">{needs}</dl></div>
      {mission(key, m_title, m_body, ch.get("xp", 100))}
    </div>
  </div>
  {glance(ch)}
</div>"""


def glance(ch):
    items = ch.get("glance")
    if not items:
        return ""
    cells = "".join(f'<div class="g">{line_icon(i)}<div><b>{v}</b><span>{l}</span></div></div>' for i, v, l in items)
    return f'<div class="glance">{cells}</div>'


def hiccups(ch):
    items = ch.get("hiccups")
    if not items:
        return ""
    rows = "".join(f'<div class="h"><b>{s}</b> {f}</div>' for s, f in items)
    return f'<div class="hiccups"><h3 class="box">If something looks off</h3>{rows}</div>'


def walkthrough(ch, num):
    key = ch["key"]
    sc = ""
    for i, (q, _a) in enumerate(ch["selfcheck"], 1):
        sc += f'<div class="q"><span class="n">{i}.</span>{q}</div>{field(f"selfcheck.{key}.{i}", label=q)}'
    icon_key = key if key in TOOL_ICON_FILES else None
    mock_html = mock(ch["mock"], icon_key=icon_key, title=ch.get("screen_title", ch["name"])) if ch.get("mock") else ""
    sid, sdesc = ch["shot"]
    tip_title, tip_body = ch["tip"]
    extra = ch.get("extra", "")
    return f"""
<div class="inner">
  <div class="row" style="justify-content:space-between;align-items:flex-end;margin-bottom:4mm">
    <div><div class="kicker">Chapter {num:02d} · Walkthrough</div>
    <h2 class="sec" style="font-size:20pt;margin:1mm 0 0">{esc(ch["name"])}, step by step</h2></div>
    <div class="caption" style="text-align:right;max-width:62mm">{ch.get("walk_note", "Numbers in gold match the panel diagram.")}</div>
  </div>
  <div class="g2" style="grid-template-columns: 1fr 64mm; column-gap: 7mm; align-items:start">
    <div>
      {steps(ch["steps"])}
      <div class="mt2">{tip(tip_title, tip_body)}</div>
      {hiccups(ch)}
      {extra}
    </div>
    <div>
      {mock_html}
      <div class="mock-cap">{ch.get("mock_caption", "Panel diagram, simplified. Labels are the panel's own (v0.50.0-beta).")}</div>
      <div class="mt2">{shot(sid, sdesc, ch.get("shot_h", "44mm"))}</div>
    </div>
  </div>
  <div class="selfcheck" style="position:absolute;left:0;right:0;bottom:0">
    <div class="row" style="justify-content:space-between;align-items:baseline">
      <h3 class="box">{line_icon("check", size="3.4mm", stroke="#2b2b2b", width=2.2)} Self-check</h3>
      <span class="caption">Type your answers. The key is on {ch.get("answer_ref", "the answer key page")}.</span>
    </div>
    {sc}
  </div>
</div>"""
