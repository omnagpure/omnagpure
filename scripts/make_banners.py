"""Generate the monochrome SVG banners used in README.md.

Edit the HEADER / PROJECTS data below and run:  python scripts/make_banners.py
Standard library only. Colours match the portfolio's dark theme (zinc greys on near-black).
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

BG, GRID, LINE = "#0B0B0E", "#141419", "#2A2A33"
SURFACE, INK, INK2, MUTED, DIM = "#16161B", "#FAFAFA", "#D4D4D8", "#A1A1AA", "#71717A"
SANS = "'Space Grotesk','Inter','Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,'SF Mono','JetBrains Mono',Consolas,'Courier New',monospace"

HEADER = {
    "name": "Om Nagpure",
    "role": "AI & ML Engineering Student",
    "tagline": "I build AI tools that are tested, explainable and actually shipped.",
    "terminal": [
        ("$", "whoami"),
        ("", "om_nagpure"),
        ("$", "cat focus.txt"),
        ("", "applied ML · LLM agents · full-stack"),
        ("$", "cat location.txt"),
        ("", "Pune, India"),
    ],
}

PROJECTS = [
    {
        "file": "project-vesper.svg", "index": "01", "category": "AI / ML · BUSINESS INTELLIGENCE",
        "status": "IN DEVELOPMENT", "title": "Vesper",
        "subtitle": "Upload a business dataset, get KPIs, forecasts, anomalies and a finished report.",
        "steps": [("Ingest", "CSV · Excel"), ("Clean", "quality log"), ("Understand", "column roles"),
                  ("Analyse", "forecast · anomalies"), ("Report", "PDF · HTML")],
    },
    {
        "file": "project-research.svg", "index": "02", "category": "AI / ML · MULTI-AGENT LLM",
        "status": "LIVE", "title": "Multi-Agent Research Assistant",
        "subtitle": "Four agents plan, research, write and fact-check a report with cited sources.",
        "steps": [("Planner", "sub-questions"), ("Researcher", "search · TF-IDF"), ("Writer", "cited draft"),
                  ("Critic", "fact-check"), ("Report", "sources · Markdown")],
        "loop": (3, 2, "revise ≤ 2×"),  # arrow from step 3 (Critic) back to step 2 (Writer), 0-based
    },
    {
        "file": "project-zombified.svg", "index": "03", "category": "FULL-STACK · WEB",
        "status": "LIVE", "title": "Zombified",
        "subtitle": "A community platform to write, share and discover zombie stories.",
        "steps": [("Next.js", "App Router · TS"), ("Cloudflare", "Workers · edge"), ("Supabase", "auth · sessions"),
                  ("PostgreSQL", "stories · likes"), ("Feeds", "tags · search")],
    },
    {
        "file": "project-injection.svg", "index": "04", "category": "AI / ML · LLM SECURITY",
        "status": "F1 0.957", "title": "Prompt-Injection Detector",
        "subtitle": "A fine-tuned transformer that screens prompts before they reach an LLM.",
        "steps": [("Prompt", "user · email · web"), ("Tokenize", "≤ 256 tokens"), ("DistilBERT", "multilingual"),
                  ("Verdict", "P(injection)"), ("Explain", "word signals")],
    },
]


def frame(w, h, title, desc):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d">',
        f'  <title id="t">{escape(title)}</title>',
        f'  <desc id="d">{escape(desc)}</desc>',
        '  <defs>',
        f'    <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="{GRID}" stroke-width="1"/></pattern>',
        '    <radialGradient id="glow" cx="85%" cy="0%" r="70%"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".07"/>'
        '<stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient>',
        f'    <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0 0L10 5L0 10z" fill="{DIM}"/></marker>',
        '  </defs>',
        f'  <rect width="{w}" height="{h}" rx="16" fill="{BG}"/>',
        f'  <rect width="{w}" height="{h}" rx="16" fill="url(#grid)"/>',
        f'  <rect width="{w}" height="{h}" rx="16" fill="url(#glow)"/>',
        f'  <rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="16" fill="none" stroke="{LINE}"/>',
    ]


def header() -> str:
    w, h = 900, 270
    term = "; ".join(t for p, t in HEADER["terminal"] if not p)
    out = frame(w, h, f"{HEADER['name']}, {HEADER['role']}", f"{HEADER['tagline']} {term}")
    out += [
        f'  <rect x="48" y="58" width="28" height="3" fill="{INK}"/>',
        f'  <text x="48" y="90" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{MUTED}">{escape(HEADER["role"].upper())}</text>',
        f'  <text x="46" y="148" font-family="{SANS}" font-size="54" font-weight="700" letter-spacing="-1.5" fill="{INK}">{escape(HEADER["name"])}</text>',
        f'  <text x="48" y="186" font-family="{SANS}" font-size="16" fill="{MUTED}">{escape(HEADER["tagline"])}</text>',
        f'  <circle cx="53" cy="222" r="4" fill="{INK}"><animate attributeName="opacity" values="1;.25;1" dur="2.4s" repeatCount="indefinite"/></circle>',
        f'  <text x="66" y="226" font-family="{MONO}" font-size="12" fill="{DIM}">building in public · github.com/omnagpure</text>',
    ]
    # terminal card
    x, y, cw, ch = 560, 52, 300, 168
    out += [
        f'  <rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="12" fill="{SURFACE}" stroke="{LINE}"/>',
        f'  <circle cx="{x + 18}" cy="{y + 18}" r="4" fill="#3F3F46"/><circle cx="{x + 32}" cy="{y + 18}" r="4" fill="#3F3F46"/>'
        f'<circle cx="{x + 46}" cy="{y + 18}" r="4" fill="#3F3F46"/>',
        f'  <line x1="{x}" y1="{y + 34}" x2="{x + cw}" y2="{y + 34}" stroke="{LINE}"/>',
    ]
    for i, (prompt, text) in enumerate(HEADER["terminal"]):
        ty = y + 58 + i * 20
        colour = DIM if prompt else INK2
        prefix = f'<tspan fill="{MUTED}">$ </tspan>' if prompt else "  "
        out.append(f'  <text x="{x + 18}" y="{ty}" font-family="{MONO}" font-size="12.5" fill="{colour}" xml:space="preserve">{prefix}{escape(text)}</text>')
    out.append("</svg>\n")
    return "\n".join(out)


def project(p) -> str:
    w, h = 900, (300 if "loop" in p else 280)
    steps = p["steps"]
    desc = f"{p['title']}: {p['subtitle']} Pipeline: " + " → ".join(f"{a} ({b})" for a, b in steps) + "."
    out = frame(w, h, p["title"], desc)
    pill_w = 18 + len(p["status"]) * 7.6
    out += [
        f'  <text x="40" y="52" font-family="{MONO}" font-size="12" letter-spacing="2.5" fill="{MUTED}">'
        f'<tspan fill="{INK}">{p["index"]}</tspan>  ·  {escape(p["category"])}</text>',
        f'  <rect x="{w - 40 - pill_w - 14:.0f}" y="34" width="{pill_w + 14:.0f}" height="26" rx="13" fill="none" stroke="{LINE}"/>',
        f'  <circle cx="{w - 40 - pill_w:.0f}" cy="47" r="3.5" fill="{INK}"/>',
        f'  <text x="{w - 40 - pill_w + 10:.0f}" y="51" font-family="{MONO}" font-size="11" letter-spacing="1.5" fill="{INK2}">{escape(p["status"])}</text>',
        f'  <text x="38" y="104" font-family="{SANS}" font-size="36" font-weight="700" letter-spacing="-0.8" fill="{INK}">{escape(p["title"])}</text>',
        f'  <text x="40" y="136" font-family="{SANS}" font-size="15.5" fill="{MUTED}">{escape(p["subtitle"])}</text>',
    ]
    n, gap, x0, y0, bh = len(steps), 22, 40, 178, 72
    bw = (w - 2 * x0 - gap * (n - 1)) / n
    for i, (label, sub) in enumerate(steps):
        bx = x0 + i * (bw + gap)
        out += [
            f'  <rect x="{bx:.1f}" y="{y0}" width="{bw:.1f}" height="{bh}" rx="10" fill="{SURFACE}" stroke="{LINE}"/>',
            f'  <text x="{bx + 14:.1f}" y="{y0 + 24}" font-family="{MONO}" font-size="10" fill="{DIM}">0{i + 1}</text>',
            f'  <text x="{bx + 14:.1f}" y="{y0 + 45}" font-family="{SANS}" font-size="15" font-weight="600" fill="{INK}">{escape(label)}</text>',
            f'  <text x="{bx + 14:.1f}" y="{y0 + 62}" font-family="{MONO}" font-size="10.5" fill="{MUTED}">{escape(sub)}</text>',
        ]
        if i < n - 1:
            ax = bx + bw
            out.append(f'  <line x1="{ax + 3:.1f}" y1="{y0 + bh / 2}" x2="{ax + gap - 3:.1f}" y2="{y0 + bh / 2}" '
                       f'stroke="{DIM}" stroke-width="1.5" marker-end="url(#arr)"/>')
    if "loop" in p:
        src, dst, label = p["loop"]
        sx = x0 + src * (bw + gap) + bw / 2
        dx = x0 + dst * (bw + gap) + bw / 2
        ly = y0 + bh + 26
        out += [
            f'  <path d="M{sx:.1f} {y0 + bh + 2} V{ly} H{dx:.1f} V{y0 + bh + 4}" fill="none" stroke="{DIM}" '
            f'stroke-width="1.5" stroke-dasharray="4 4" marker-end="url(#arr)"/>',
            f'  <rect x="{(sx + dx) / 2 - 44:.1f}" y="{ly - 9}" width="88" height="18" rx="9" fill="{BG}"/>',
            f'  <text x="{(sx + dx) / 2:.1f}" y="{ly + 4}" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="{MUTED}">{escape(label)}</text>',
        ]
    out.append("</svg>\n")
    return "\n".join(out)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "header.svg").write_text(header(), encoding="utf-8")
    for p in PROJECTS:
        (OUT / p["file"]).write_text(project(p), encoding="utf-8")
    print("Wrote header.svg and", ", ".join(p["file"] for p in PROJECTS))
