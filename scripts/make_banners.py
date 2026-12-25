"""Generate the SVG header, project banners and link badges used in README.md.

Edit the HEADER / PROJECTS / BADGES data below and run:  python scripts/make_banners.py
Standard library only. Monochrome: zinc greys on near-black, matching the portfolio's dark theme.
Coloured brand icons in assets/icons/ come from skillicons.dev.
"""
import base64
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
ICONS = OUT / "icons"

BG, GRID, LINE = "#0B0B0E", "#141419", "#2A2A33"
SURFACE, INK, INK2, MUTED, DIM = "#16161B", "#FAFAFA", "#D4D4D8", "#A1A1AA", "#71717A"
SANS = "'Space Grotesk','Inter','Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,'SF Mono','JetBrains Mono',Consolas,'Courier New',monospace"
STATUS = {}  # status dots use the neutral ink colour

HEADER = {
    "name": "Om Nagpure",
    "eyebrow": "AI & ML ENGINEERING STUDENT  ·  PUNE, INDIA",
    "tagline": "I build AI tools that are tested, explainable and actually shipped.",
    "chips": [("Applied ML", "#FAFAFA"), ("LLM Agents", "#FAFAFA"),
              ("Data Engineering", "#FAFAFA"), ("Full-Stack", "#FAFAFA")],
}

PROJECTS = [
    {
        "file": "project-vesper.svg", "index": "01", "category": "AI / ML · BUSINESS INTELLIGENCE",
        "status": "IN DEVELOPMENT", "title": "Vesper", "accent": ("#FAFAFA", "#71717A"),
        "subtitle": "Upload a business dataset, get KPIs, forecasts, anomalies and a finished report.",
        "steps": [("Ingest", "CSV · Excel"), ("Clean", "quality log"), ("Understand", "column roles"),
                  ("Analyse", "forecast · anomalies"), ("Report", "PDF · HTML")],
    },
    {
        "file": "project-researchlens.svg", "index": "02", "category": "AI / ML · DOCUMENT SEARCH",
        "status": "LIVE", "title": "ResearchLens", "accent": ("#FAFAFA", "#71717A"),
        "subtitle": "Compare research papers side by side and trace each citation to the original PDF.",
        "steps": [("Upload", "2–5 papers"), ("Extract", "text · OCR"), ("Search", "BM25 · embeddings"),
                  ("Compare", "by paper"), ("Verify", "page highlights")],
    },
    {
        "file": "project-research.svg", "index": "03", "category": "AI / ML · MULTI-AGENT LLM",
        "status": "LIVE", "title": "Multi-Agent Research Assistant", "accent": ("#FAFAFA", "#71717A"),
        "subtitle": "Four agents plan, research, write and fact-check a report with cited sources.",
        "steps": [("Planner", "sub-questions"), ("Researcher", "search · TF-IDF"), ("Writer", "cited draft"),
                  ("Critic", "fact-check"), ("Report", "sources · Markdown")],
        "loop": (3, 2, "revise ≤ 2×"),  # arrow from step 3 (Critic) back to step 2 (Writer), 0-based
    },
    {
        "file": "project-zombified.svg", "index": "04", "category": "FULL-STACK · WEB",
        "status": "LIVE", "title": "Zombified", "accent": ("#FAFAFA", "#71717A"),
        "subtitle": "A community platform to write, share and discover zombie stories.",
        "steps": [("Next.js", "App Router · TS"), ("Cloudflare", "Workers · edge"), ("Supabase", "auth · sessions"),
                  ("PostgreSQL", "stories · likes"), ("Feeds", "tags · search")],
    },
    {
        "file": "project-injection.svg", "index": "05", "category": "AI / ML · LLM SECURITY",
        "status": "COMPLETED", "title": "Prompt-Injection Detector", "accent": ("#FAFAFA", "#71717A"),
        "subtitle": "A fine-tuned transformer that screens prompts before they reach an LLM.",
        "steps": [("Prompt", "user · email · web"), ("Tokenize", "≤ 256 tokens"), ("DistilBERT", "multilingual"),
                  ("Verdict", "P(injection)"), ("Explain", "word signals")],
    },
    {
        "file": "project-dwh.svg", "index": "06", "category": "DATA ENGINEERING · SQL SERVER",
        "status": "COMPLETED", "title": "ERP / CRM Data Warehouse", "accent": ("#FAFAFA", "#71717A"),
        "subtitle": "Two source systems merged into one star schema with the Medallion architecture.",
        "steps": [("Sources", "ERP · CRM CSV"), ("Bronze", "raw load"), ("Silver", "cleanse · standardise"),
                  ("Gold", "star schema"), ("Analytics", "customers · sales")],
    },
]

# Link buttons: (file, label, icon). icon is a file in assets/icons/ or "globe" (drawn here).
BADGES = [
    ("badge-portfolio.svg", "Portfolio", "globe"),
    ("badge-linkedin.svg", "LinkedIn", "linkedin.svg"),
    ("badge-email.svg", "Email", "gmail.svg"),
    ("badge-instagram.svg", "Instagram", "instagram.svg"),
]


def frame(w, h, title, desc, accent=None, glow=True):
    a1, a2 = accent or ("#FFFFFF", "#FFFFFF")
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d">',
        f'  <title id="t">{escape(title)}</title>',
        f'  <desc id="d">{escape(desc)}</desc>',
        '  <defs>',
        f'    <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="{GRID}" stroke-width="1"/></pattern>',
        f'    <linearGradient id="acc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{a1}"/><stop offset="1" stop-color="{a2}"/></linearGradient>',
        f'    <radialGradient id="glow" cx="88%" cy="0%" r="75%"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".06"/>'
        f'<stop offset="1" stop-color="{a2}" stop-opacity="0"/></radialGradient>',
        f'    <radialGradient id="glow2" cx="0%" cy="100%" r="60%"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".03"/>'
        f'<stop offset="1" stop-color="{a1}" stop-opacity="0"/></radialGradient>',
        f'    <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0 0L10 5L0 10z" fill="{a1}"/></marker>',
        f'    <clipPath id="card"><rect width="{w}" height="{h}" rx="16"/></clipPath>',
        '  </defs>',
        f'  <rect width="{w}" height="{h}" rx="16" fill="{BG}"/>',
        f'  <rect width="{w}" height="{h}" rx="16" fill="url(#grid)"/>',
    ]
    if glow:
        out += [f'  <rect width="{w}" height="{h}" rx="16" fill="url(#glow)"/>',
                f'  <rect width="{w}" height="{h}" rx="16" fill="url(#glow2)"/>']
    if accent:
        out.append(f'  <rect width="{w}" height="4" fill="url(#acc)" clip-path="url(#card)"/>')
    out.append(f'  <rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="16" fill="none" stroke="{LINE}"/>')
    return out


def header() -> str:
    w, h, cx = 900, 266, 450
    out = frame(w, h, f"{HEADER['name']}, AI and ML engineering student", HEADER["tagline"], glow=False)
    out[3:3] = [  # extra gradients for the aurora
        '  <defs>',
        '    <radialGradient id="au1" cx="18%" cy="10%" r="55%"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".07"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient>',
        '    <radialGradient id="au2" cx="85%" cy="95%" r="55%"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".04"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient>',
        '    <linearGradient id="bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#71717A"/><stop offset=".5" stop-color="#FAFAFA"/><stop offset="1" stop-color="#71717A"/></linearGradient>',
        '  </defs>',
    ]
    out += [
        f'  <rect width="{w}" height="{h}" rx="16" fill="url(#au1)"/>',
        f'  <rect width="{w}" height="{h}" rx="16" fill="url(#au2)"/>',
        f'  <text x="{cx}" y="62" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{MUTED}">{escape(HEADER["eyebrow"])}</text>',
        f'  <text x="{cx}" y="124" text-anchor="middle" font-family="{SANS}" font-size="56" font-weight="700" letter-spacing="-1.5" fill="{INK}">{escape(HEADER["name"])}</text>',
        f'  <rect x="{cx - 60}" y="152" width="120" height="4" rx="2" fill="url(#bar)"/>',
        f'  <text x="{cx}" y="186" text-anchor="middle" font-family="{SANS}" font-size="16" fill="{INK2}">{escape(HEADER["tagline"])}</text>',
    ]
    # focus chips, centred as a row
    widths = [34 + len(t) * 6.9 for t, _ in HEADER["chips"]]
    gap = 10
    x = cx - (sum(widths) + gap * (len(widths) - 1)) / 2
    for (text, colour), cw in zip(HEADER["chips"], widths):
        out += [
            f'  <rect x="{x:.1f}" y="206" width="{cw:.1f}" height="28" rx="14" fill="{SURFACE}" stroke="{LINE}"/>',
            f'  <circle cx="{x + 15:.1f}" cy="220" r="4" fill="{colour}"/>',
            f'  <text x="{x + 26:.1f}" y="224.5" font-family="{SANS}" font-size="12.5" fill="{INK2}">{escape(text)}</text>',
        ]
        x += cw + gap
    out.append("</svg>\n")
    return "\n".join(out)


def project(p) -> str:
    w, h = 900, (300 if "loop" in p else 280)
    steps, (a1, a2) = p["steps"], p["accent"]
    desc = f"{p['title']}: {p['subtitle']} Pipeline: " + " → ".join(f"{a} ({b})" for a, b in steps) + "."
    out = frame(w, h, p["title"], desc, accent=p["accent"])
    dot = STATUS.get(p["status"], INK)
    pill_w = 18 + len(p["status"]) * 7.6
    out += [
        f'  <text x="40" y="54" font-family="{MONO}" font-size="12" letter-spacing="2.5" fill="{MUTED}">'
        f'<tspan fill="{a1}" font-weight="700">{p["index"]}</tspan>  ·  {escape(p["category"])}</text>',
        f'  <rect x="{w - 40 - pill_w - 14:.0f}" y="36" width="{pill_w + 14:.0f}" height="26" rx="13" fill="{SURFACE}" stroke="{LINE}"/>',
        f'  <circle cx="{w - 40 - pill_w:.0f}" cy="49" r="3.5" fill="{dot}"/>',
        f'  <text x="{w - 40 - pill_w + 10:.0f}" y="53" font-family="{MONO}" font-size="11" letter-spacing="1.5" fill="{INK2}">{escape(p["status"])}</text>',
        f'  <text x="38" y="106" font-family="{SANS}" font-size="36" font-weight="700" letter-spacing="-0.8" fill="{INK}">{escape(p["title"])}</text>',
        f'  <text x="40" y="138" font-family="{SANS}" font-size="15.5" fill="{MUTED}">{escape(p["subtitle"])}</text>',
    ]
    n, gap, x0, y0, bh = len(steps), 22, 40, 180, 72
    bw = (w - 2 * x0 - gap * (n - 1)) / n
    for i, (label, sub) in enumerate(steps):
        bx = x0 + i * (bw + gap)
        swatch = p.get("swatches", {}).get(i)
        num_colour = swatch or a1
        out += [
            f'  <rect x="{bx:.1f}" y="{y0}" width="{bw:.1f}" height="{bh}" rx="10" fill="{SURFACE}" stroke="{LINE}"/>',
            f'  <rect x="{bx + 14:.1f}" y="{y0 + 15}" width="16" height="3" rx="1.5" fill="{num_colour}"/>',
            f'  <text x="{bx + 36:.1f}" y="{y0 + 20}" font-family="{MONO}" font-size="10" fill="{DIM}">0{i + 1}</text>',
            f'  <text x="{bx + 14:.1f}" y="{y0 + 45}" font-family="{SANS}" font-size="15" font-weight="600" fill="{INK}">{escape(label)}</text>',
            f'  <text x="{bx + 14:.1f}" y="{y0 + 62}" font-family="{MONO}" font-size="10.5" fill="{MUTED}">{escape(sub)}</text>',
        ]
        if i < n - 1:
            ax = bx + bw
            out.append(f'  <line x1="{ax + 3:.1f}" y1="{y0 + bh / 2}" x2="{ax + gap - 3:.1f}" y2="{y0 + bh / 2}" '
                       f'stroke="{a1}" stroke-opacity=".8" stroke-width="1.5" marker-end="url(#arr)"/>')
    if "loop" in p:
        src, dst, label = p["loop"]
        sx = x0 + src * (bw + gap) + bw / 2
        dx = x0 + dst * (bw + gap) + bw / 2
        ly = y0 + bh + 26
        out += [
            f'  <path d="M{sx:.1f} {y0 + bh + 2} V{ly} H{dx:.1f} V{y0 + bh + 4}" fill="none" stroke="{a2}" '
            f'stroke-width="1.5" stroke-dasharray="4 4" marker-end="url(#arr)"/>',
            f'  <rect x="{(sx + dx) / 2 - 44:.1f}" y="{ly - 9}" width="88" height="18" rx="9" fill="{BG}"/>',
            f'  <text x="{(sx + dx) / 2:.1f}" y="{ly + 4}" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="{INK2}">{escape(label)}</text>',
        ]
    out.append("</svg>\n")
    return "\n".join(out)


def _icon(name: str, x: float, y: float, size: float) -> str:
    if name == "globe":  # portfolio: gradient tile with a white globe
        s = size / 24
        return (f'<g transform="translate({x} {y}) scale({s})">'
                '<defs><linearGradient id="pg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14B8A6"/>'
                '<stop offset="1" stop-color="#6366F1"/></linearGradient></defs>'
                '<rect width="24" height="24" rx="6" fill="url(#pg)"/>'
                '<g fill="none" stroke="#fff" stroke-width="1.6"><circle cx="12" cy="12" r="6.5"/>'
                '<ellipse cx="12" cy="12" rx="2.8" ry="6.5"/><path d="M5.5 12h13"/></g></g>')
    data = base64.b64encode((ICONS / name).read_bytes()).decode()
    return f'<image x="{x}" y="{y}" width="{size}" height="{size}" href="data:image/svg+xml;base64,{data}"/>'


def badge(label: str, icon: str) -> str:
    h, icon_size = 36, 20
    w = round(12 + icon_size + 9 + len(label) * 7.5 + 14)
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(label)}">',
        f'  <title>{escape(label)}</title>',
        f'  <rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="9" fill="{SURFACE}" stroke="{LINE}"/>',
        f'  {_icon(icon, 12, (h - icon_size) / 2, icon_size)}',
        f'  <text x="{12 + icon_size + 9}" y="22.5" font-family="{SANS}" font-size="13.5" font-weight="600" fill="{INK}">{escape(label)}</text>',
        "</svg>\n",
    ])


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "header.svg").write_text(header(), encoding="utf-8")
    for p in PROJECTS:
        (OUT / p["file"]).write_text(project(p), encoding="utf-8")
    for file, label, icon in BADGES:
        (OUT / file).write_text(badge(label, icon), encoding="utf-8")
    print("Wrote header.svg,", ", ".join(p["file"] for p in PROJECTS), "and", ", ".join(b[0] for b in BADGES))
