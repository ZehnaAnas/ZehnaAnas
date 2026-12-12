#!/usr/bin/env python3
"""
Generates every SVG used by the profile README — "editorial index" design.

    npm i simple-icons            # once, for brand logos (or keep assets/icons.json)
    python scripts/build_assets.py

SVGs loaded via <img> keep their CSS animations on GitHub but cannot load web
fonts or JS, so text uses system font stacks and motion is pure CSS.
Brand logos come from simple-icons (CC0) and are cached in assets/icons.json.
"""
from __future__ import annotations

import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
ICONS = json.loads((OUT / "icons.json").read_text())

# --------------------------------------------------------------------------- #
# CONTENT
# --------------------------------------------------------------------------- #
FIRST, LAST = "Zehna", "Anas"
ROLE = "Aspiring AI Engineer"
ABOUT = ("Building AI systems that solve real-world problems "
         "and push technology to the next level.")
INTERESTS = ["Artificial Intelligence", "Computer Vision", "Machine Learning",
             "Full-Stack", "Robotics", "Blockchain", "Game Development",
             "Cinematic Content"]

# (category, [(label, icon-slug-or-None)])
STACK = [
    ("Languages", [("Python", "python"), ("Java", "openjdk"), ("SQL", None)]),
    ("Frontend", [("React", "react"), ("Tailwind", "tailwindcss"), ("Three.js", "threedotjs")]),
    ("Backend", [("FastAPI", "fastapi"), ("Spring Boot", "springboot"), ("Supabase", "supabase")]),
    ("Databases", [("PostgreSQL", "postgresql"), ("MongoDB", "mongodb")]),
    ("AI / LLM", [("LangChain", "langchain"), ("LangGraph", "langgraph"), ("LangSmith", "langchain")]),
    ("IoT", [("Arduino", "arduino"), ("MQTT", "mqtt")]),
    ("DevOps", [("Docker", "docker")]),
    ("Creative", [("Blender", "blender"), ("DaVinci", "davinciresolve")]),
]

# (slug, title, category, description, stack, note)
PROJECTS = [
    ("nexusrag", "NexusRAG", "Retrieval-Augmented Generation",
     "Hybrid RAG platform — dense + BM25 ensemble retrieval, Cohere reranking, "
     "history-aware queries and grounded answers with sources.",
     "FastAPI · LangChain · Chroma · React · Docker",
     "API-key auth · owner-scoped documents"),
    ("tripweaver", "TripWeaver", "Multi-Agent System",
     "MCP-based travel planner. A LangGraph router delegates each turn to "
     "specialist agents that reach hotels, flights and activities through MCP servers.",
     "LangGraph · MCP · FastAPI · React 19 · Tailwind",
     "3 MCP servers · zero hard-coded API calls"),
    ("vitalcheer", "VitalCheer", "IoT · HealthTech · Team",
     "Smart IV infusion monitoring and control device with infiltration "
     "detection, shaped by clinical input from Park Hospital.",
     "Arduino · MQTT · Spring Boot · PostgreSQL · React",
     "My role: IoT pipeline, web and brand"),
    ("llama", "Llama 2 Sentiment", "LLM Fine-Tuning",
     "QLoRA fine-tuning of Llama 2 7B Chat for binary sentiment classification, "
     "with adapters merged and the model published to the Hugging Face Hub.",
     "PyTorch · Transformers · PEFT · TRL · bitsandbytes",
     "4-bit QLoRA · SFTTrainer · HF Hub"),
    ("notesapi", "Notes API", "Backend Architecture",
     "Async-first REST service with cache-aside reads, a Celery task queue "
     "and versioned migrations, orchestrated as containers.",
     "FastAPI · PostgreSQL · Redis · Celery · Docker",
     "Cache-aside · producer/consumer queue"),
    ("huesense", "HueSense", "Computer Vision",
     "Real-time colour detection on live webcam video using HSV "
     "segmentation, binary masks and automatic bounding boxes.",
     "Python · OpenCV · NumPy",
     "Live feed + mask view"),
]

CONTACTS = [
    ("linkedin", "LinkedIn", "zehna-anas", "linkedin"),
    ("email", "Email", "anaszehna7@gmail.com", "gmail"),
    ("github", "GitHub", "ZehnaAnas", "github"),
]

# --------------------------------------------------------------------------- #
# STYLE
# --------------------------------------------------------------------------- #
PAPER = "#121214"
INK = "#ededee"
SOFT = "#8e8e96"
RULE = "#26262c"
ACC = "#ff4d1a"
SERIF = "Georgia,'Iowan Old Style','Times New Roman',serif"
SANS = "'Inter','Segoe UI',-apple-system,'Helvetica Neue',Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
CSS = f"""
.se {{ font-family: {SERIF}; }} .sa {{ font-family: {SANS}; }} .mo {{ font-family: {MONO}; }}
@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
"""
e = html.escape


def wrap(text: str, limit: int) -> list[str]:
    lines, cur = [], ""
    for word in text.split():
        if len(cur) + len(word) + 1 > limit and cur:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    return lines + [cur]


def svg(W, H, label, body, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'role="img" aria-label="{e(label)}"><title>{e(label)}</title>'
            f"<style>{CSS}{css}</style>{body}</svg>")


def paper(W, H, r=20):
    return f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="{r}" fill="{PAPER}" stroke="{RULE}"/>'


def icon(slug, x, y, size, color=None):
    if slug is None:  # generic database glyph for SQL
        c = color or INK
        s = size / 24
        return (f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{c}" stroke-width="2">'
                f'<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/>'
                f'<path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/></g>')
    ic = ICONS[slug]
    c = color or f"#{ic['hex']}"
    h = c.lstrip("#")
    if len(h) == 6 and sum(int(h[i:i+2], 16) * w for i, w in ((0, .299), (2, .587), (4, .114))) < 90:
        c = INK  # brand colour too dark for a dark tile
    return (f'<g transform="translate({x},{y}) scale({size/24})">'
            f'<path d="{ic["path"]}" fill="{c}"/></g>')


# --------------------------------------------------------------------------- #
# HERO — editorial type + live neural graph + interest marquee
# --------------------------------------------------------------------------- #
def hero():
    import base64
    W, H = 1000, 440
    A1, A2 = ACC, "#ffb347"
    photo = None
    for ext, mime in (("jpg", "jpeg"), ("jpeg", "jpeg"), ("png", "png")):
        f = OUT / f"photo.{ext}"
        if f.exists():
            photo = f"data:image/{mime};base64," + base64.b64encode(f.read_bytes()).decode()
            break
    css = """
.orb { animation: drift 16s ease-in-out infinite alternate; }
.o2 { animation-duration: 20s; animation-delay: -7s; }
@keyframes drift { from { transform: translate(0,0) } to { transform: translate(50px,24px) } }
.up { animation: up .9s cubic-bezier(.2,.8,.2,1) both; }
.d1{animation-delay:.12s}.d2{animation-delay:.24s}.d3{animation-delay:.36s}.d4{animation-delay:.48s}
@keyframes up { from { opacity:0; transform: translateY(12px) } to { opacity:1; transform:none } }
.ring { animation: spin 24s linear infinite; transform-origin: 800px 200px; }
@keyframes spin { to { transform: rotate(360deg) } }
"""
    b = [f"""<defs>
<radialGradient id="g1"><stop offset="0" stop-color="{A1}" stop-opacity=".32"/><stop offset="1" stop-color="{A1}" stop-opacity="0"/></radialGradient>
<radialGradient id="g2"><stop offset="0" stop-color="#6d5dfc" stop-opacity=".22"/><stop offset="1" stop-color="#6d5dfc" stop-opacity="0"/></radialGradient>
<linearGradient id="tg" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#ffd9c7"/><stop offset="1" stop-color="{A1}"/></linearGradient>
<linearGradient id="rg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{A1}"/><stop offset="1" stop-color="{A1}" stop-opacity="0"/></linearGradient>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#fff" stroke-opacity=".035"/></pattern>
<clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath>
<clipPath id="ph"><circle cx="800" cy="200" r="118"/></clipPath>
</defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{PAPER}"/><rect width="{W}" height="{H}" fill="url(#grid)"/>
<circle class="orb" cx="820" cy="120" r="320" fill="url(#g1)"/><circle class="orb o2" cx="120" cy="430" r="300" fill="url(#g2)"/></g>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="22" fill="none" stroke="{RULE}"/>"""]
    b.append(f'<text class="sa up" x="58" y="150" font-size="70" font-weight="800" letter-spacing="-2.5" fill="url(#tg)">{FIRST} {LAST}</text>')
    b.append(f'<text class="sa up d1" x="62" y="196" font-size="24" font-weight="600" fill="{INK}">{e(ROLE)}</text>')
    for i, line in enumerate(wrap(ABOUT, 50)):
        b.append(f'<text class="sa up d2" x="62" y="{238 + i*27}" font-size="18" fill="{SOFT}">{e(line)}</text>')
    x, y, chips = 62, 316, []
    for t in INTERESTS:
        pw = len(t) * 13 * .56 + 24
        if x + pw > 640:
            x, y = 62, y + 38
        chips.append(f'<rect x="{x}" y="{y}" width="{pw:.0f}" height="28" rx="14" fill="#fff" fill-opacity=".04" stroke="#fff" stroke-opacity=".12"/>'
                     f'<text class="sa" x="{x+pw/2:.0f}" y="{y+18.5}" font-size="13" fill="{INK}" text-anchor="middle">{e(t)}</text>')
        x += pw + 8
    b.append(f'<g class="up d3">{"".join(chips)}</g>')
    # photo slot
    b.append(f'<circle class="ring" cx="800" cy="200" r="132" fill="none" stroke="url(#rg)" stroke-width="2"/>')
    if photo:
        b.append(f'<image href="{photo}" x="682" y="82" width="236" height="236" preserveAspectRatio="xMidYMid slice" clip-path="url(#ph)"/>')
    else:
        b.append(f'<circle cx="800" cy="200" r="118" fill="#1c1c21" stroke="{RULE}"/>'
                 f'<text class="sa" x="800" y="218" font-size="54" font-weight="700" fill="{SOFT}" text-anchor="middle">ZA</text>'
                 f'<text class="sa" x="800" y="356" font-size="12" fill="{SOFT}" text-anchor="middle">add assets/photo.jpg</text>')
    return svg(W, H, f"{FIRST} {LAST} — {ROLE}. {ABOUT} Interests: {', '.join(INTERESTS)}.", "".join(b), css)


# --------------------------------------------------------------------------- #
# SECTION HEADING
# --------------------------------------------------------------------------- #
def heading(num, title, right):
    W, H = 1000, 110
    b = (f'<text class="sa" x="2" y="34" font-size="14" fill="{ACC}">{num}</text>'
         f'<text class="se" x="0" y="86" font-size="46" fill="{INK}" letter-spacing="-1.2">{e(title)}</text>'
         f'<text class="sa" x="1000" y="86" font-size="14" fill="{SOFT}" text-anchor="end">{e(right)}</text>'
         f'<line x1="0" y1="104" x2="1000" y2="104" stroke="{INK}" stroke-width="1.5"/>')
    # transparent background: draw a paper backing so it reads in dark mode too
    return svg(W, H, f"{title}", f'<rect width="{W}" height="{H}" rx="14" fill="{PAPER}"/>'
               f'<g transform="translate(24,0) scale(.952,1)">{b}</g>')


# --------------------------------------------------------------------------- #
# PROJECT ROW
# --------------------------------------------------------------------------- #
def row(i, p):
    slug, title, cat, desc, stack, note = p
    W, H = 1000, 168
    css = """
.ar { animation: nudge 2.4s ease-in-out infinite; }
@keyframes nudge { 0%,100% { transform: translate(0,0) } 50% { transform: translate(4px,-4px) } }
.bar { animation: grow 1.2s cubic-bezier(.2,.8,.2,1) both; transform-origin: left; }
@keyframes grow { from { transform: scaleX(0) } to { transform: scaleX(1) } }
"""
    b = [paper(W, H, 16), f'<defs><clipPath id="k"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16"/></clipPath></defs>']
    b.append(f'<g clip-path="url(#k)"><rect class="bar" x="0" y="0" width="6" height="{H}" fill="{ACC}"/></g>')
    b.append(f'<text class="sa" x="40" y="54" font-size="14" fill="{ACC}">{i:02d}</text>')
    b.append(f'<text class="se" x="84" y="60" font-size="38" fill="{INK}" letter-spacing="-1">{e(title)}</text>')
    b.append(f'<text class="sa" x="84" y="90" font-size="14" fill="{SOFT}">{e(cat)}</text>')
    for j, line in enumerate(wrap(desc, 56)):
        b.append(f'<text class="sa" x="430" y="{50 + j*22}" font-size="15" fill="{INK}">{e(line)}</text>')
    b.append(f'<line x1="430" y1="{H-58}" x2="{W-110}" y2="{H-58}" stroke="{RULE}"/>')
    b.append(f'<text class="sa" x="430" y="{H-30}" font-size="13" fill="{SOFT}">{e(stack)}</text>')
    b.append(f'<text class="sa" x="84" y="{H-30}" font-size="13" font-style="italic" fill="{SOFT}">{e(note)}</text>')
    # arrow button
    b.append(f'<circle cx="{W-56}" cy="{H/2}" r="26" fill="none" stroke="{RULE}" stroke-width="1.5"/>'
             f'<g class="ar"><path d="M{W-64} {H/2+8} L{W-48} {H/2-8} M{W-60} {H/2-8} H{W-48} V{H/2+4}" '
             f'stroke="{ACC}" stroke-width="2.2" fill="none" stroke-linecap="round"/></g>')
    return svg(W, H, f"{title} — {cat}. {desc} Stack: {stack}.", "".join(b), css)


# --------------------------------------------------------------------------- #
# STACK — real logos, grouped
# --------------------------------------------------------------------------- #
def stack():
    W = 1000
    cols = 4
    cw, gap = 232, 24
    tile, tgap = 58, 9
    rh = 172
    rows = (len(STACK) + cols - 1) // cols
    H = rows * rh + (rows - 1) * gap
    css = """
.tl { animation: pop .7s cubic-bezier(.2,.8,.2,1) both; }
@keyframes pop { from { opacity:0; transform: translateY(8px) } to { opacity:1; transform:none } }
"""
    b = []
    k = 0
    for i, (cat, items) in enumerate(STACK):
        cx = (i % cols) * (cw + gap)
        cy = (i // cols) * (rh + gap)
        b.append(f'<rect x="{cx+.5}" y="{cy+.5}" width="{cw-1}" height="{rh-1}" rx="16" fill="{PAPER}" stroke="{RULE}"/>')
        b.append(f'<text class="sa" x="{cx+20}" y="{cy+33}" font-size="15" font-weight="600" fill="{INK}">{e(cat)}</text>')
        tx = cx + 20
        for label, slug in items:
            ty = cy + 52
            b.append(f'<g class="tl" style="animation-delay:{k*0.05:.2f}s">'
                     f'<rect x="{tx}" y="{ty}" width="{tile}" height="{tile}" rx="14" fill="#1b1b1f" stroke="{RULE}"/>'
                     f'{icon(slug, tx+14, ty+14, 30)}'
                     f'<text class="sa" x="{tx+tile/2}" y="{ty+tile+22}" font-size="11" fill="{INK}" '
                     f'text-anchor="middle">{e(label)}</text></g>')
            tx += tile + tgap
            k += 1
    label = "Tech stack — " + "; ".join(f"{c}: {', '.join(l for l, _ in it)}" for c, it in STACK)
    return svg(W, H, label, "".join(b), css)


# --------------------------------------------------------------------------- #
# CONTACT BUTTONS + FOOTER
# --------------------------------------------------------------------------- #
def contact(key, label, value, slug):
    W, H = 320, 96
    ic = icon(slug, 26, 30, 36, INK) if slug in ICONS else ""
    if slug == "linkedin" or slug not in ICONS:  # simple-icons removed LinkedIn; draw "in" mark
        ic = (f'<rect x="26" y="30" width="36" height="36" rx="7" fill="{INK}"/>'
              f'<text class="sa" x="44" y="56" font-size="20" font-weight="700" fill="#121214" text-anchor="middle">in</text>')
    if slug == "github" and slug not in ICONS:
        ic = (f'<circle cx="44" cy="48" r="18" fill="{INK}"/>'
              f'<text class="mo" x="44" y="53" font-size="14" fill="{PAPER}" text-anchor="middle">gh</text>')
    b = (paper(W, H, 16) + ic +
         f'<text class="sa" x="80" y="42" font-size="13" fill="{SOFT}">{e(label)}</text>'
         f'<text class="sa" x="80" y="66" font-size="15" fill="{INK}">{e(value)}</text>'
         f'<text class="sa" x="{W-24}" y="56" font-size="20" fill="{ACC}" text-anchor="end">↗</text>')
    return svg(W, H, f"{label}: {value}", b)


def footer():
    W, H = 1000, 210
    css = ".cur { animation: blink 1.1s steps(1) infinite; } @keyframes blink { 50% { opacity: 0 } }"
    b = (f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="20" fill="#0b0b0d" stroke="{RULE}"/>'
         f'<text class="sa" x="48" y="56" font-size="14" fill="{ACC}">04 — Contact</text>'
         f'<text class="se" x="44" y="128" font-size="56" fill="{INK}" letter-spacing="-1.5">Let’s build '
         f'<tspan font-style="italic">something</tspan> that matters<tspan fill="{ACC}" class="cur">.</tspan></text>'
         f'<text class="sa" x="48" y="172" font-size="15" fill="#a9a6a0">Open to collaborations, research and ambitious projects — reach out below.</text>')
    return svg(W, H, "Let's build something that matters.", b, css)


def main():
    for old in OUT.glob("*.svg"):
        old.unlink()
    files = {
        "hero.svg": hero(),
        "h-work.svg": heading("01", "Selected Work", "Six projects, 2025–26"),
        "h-stack.svg": heading("02", "Toolkit", "What I build with"),
        "h-activity.svg": heading("03", "Activity", "Contribution graph"),
        "stack.svg": stack(),
        "footer.svg": footer(),
    }
    for i, p in enumerate(PROJECTS, 1):
        files[f"p-{p[0]}.svg"] = row(i, p)
    for c in CONTACTS:
        files[f"c-{c[0]}.svg"] = contact(*c)
    for n, s in files.items():
        (OUT / n).write_text(s, encoding="utf-8")
    print("wrote", len(files), "files")


if __name__ == "__main__":
    main()
