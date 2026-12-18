"""Build the SVG figures used in README.md.

Run from the repository root:

    python scripts/build_assets.py

Each figure is written twice, as assets/<name>-light.svg and assets/<name>-dark.svg,
so README.md can switch between them with <picture>. Only the standard library is used.
To change a number or a label, edit the data below and run the script again.
"""

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

# Colours follow the wave banner (0f172a / 1e3a8a / 0ea5e9).
THEMES = {
    "light": {
        "card": "#f8fafc", "border": "#cbd5e1", "text": "#0f172a", "muted": "#475569",
        "accent": "#0ea5e9", "deep": "#1e3a8a", "warn": "#ea580c", "grid": "#e2e8f0",
        "chip": "#e0f2fe", "chip_text": "#0c4a6e",
    },
    "dark": {
        "card": "#0f172a", "border": "#1e3a8a", "text": "#e2e8f0", "muted": "#94a3b8",
        "accent": "#38bdf8", "deep": "#60a5fa", "warn": "#fb923c", "grid": "#1e293b",
        "chip": "#172554", "chip_text": "#bae6fd",
    },
}

# ---------------------------------------------------------------- data

PIPELINE = [
    ("X-ray", ["4 corner points", "per vertebra"]),
    ("3D spine registration", ["translation + rotation,", "held-out corner check"]),
    ("Body pose transfer", ["candidate spine pose", "onto a human body"]),
    ("Synthetic gait", ["walking sequences,", "class and source balanced"]),
    ("ScoNet-MT", ["Macro F1 and neutral", "recall on real test set"]),
]

# Macro F1 (%), seed 0, from github.com/anthonyqwo/synth-scoliosis-gait
RESULTS = [
    ("E2", "real data only", 81.24, False),
    ("E4", "first synthetic version", 14.44, True),
    ("E9", "class and source balanced", 66.07, False),
]
RESULTS_NOTE = ("E4 predicted 748 of 749 samples as negative: the model probably learned "
                "to tell real from synthetic data instead of reading the curve.")

SKILLS = [
    ("Medical imaging & ML", ["Python", "PyTorch", "OpenGait / ScoNet-MT", "3D registration",
                              "TD learning", "ML-Agents"]),
    ("Competitive programming", ["C++", "ICPC / NCPC / CPE"]),
    ("Embedded & hardware", ["ESP32 / ESP32-S3", "Pico W", "STM32", "Raspberry Pi",
                             "PCB / EasyEDA", "Servos / IK"]),
    ("Games & XR", ["Unity 6", "Godot", "OpenXR / Quest 3"]),
    ("Apps & tools", ["Swift / SwiftUI / CoreMotion", "Flutter / Dart",
                      "Tauri 2 / Rust / React", "FastAPI", "Flask / SQLite"]),
]

# ---------------------------------------------------------------- helpers


def text_width(s, size):
    """Rough width of s in px for a sans-serif font; good enough for layout."""
    narrow = set("iljtf.,:;|!' ()/-")
    wide = set("MWmw@")
    w = 0.0
    for ch in s:
        if ch in narrow:
            w += 0.32
        elif ch in wide:
            w += 0.82
        elif ch.isupper() or ch.isdigit():
            w += 0.62
        else:
            w += 0.53
    return w * size


def svg(width, height, theme, body, extra_css=""):
    t = THEMES[theme]
    css = f"""
    text {{ font-family: {FONT}; fill: {t['text']}; }}
    .muted {{ fill: {t['muted']}; }}
    .fade {{ animation: fade 0.6s ease-out both; }}
    @keyframes fade {{ from {{ opacity: 0; transform: translateY(6px); }} }}
    {extra_css}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    """
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img">\n<style>{css}</style>\n{body}\n</svg>\n')


def t_(x, y, s, size=13, weight=400, cls="", anchor="start", fill=None):
    attrs = f'x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}"'
    if cls:
        attrs += f' class="{cls}"'
    if anchor != "start":
        attrs += f' text-anchor="{anchor}"'
    if fill:
        attrs += f' style="fill:{fill}"'
    return f"<text {attrs}>{escape(s)}</text>"

# ---------------------------------------------------------------- figures


def pipeline(theme):
    t = THEMES[theme]
    n = len(PIPELINE)
    w, gap, top, box_h = 160, 25, 12, 118
    width = n * w + (n - 1) * gap
    height = top + box_h + 12
    parts = [f'<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" '
             f'markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{t["accent"]}"/>'
             f'</marker></defs>']
    for i, (title, lines) in enumerate(PIPELINE):
        x = i * (w + gap)
        delay = i * 0.35
        g = [f'<g class="fade" style="animation-delay:{delay:.2f}s">',
             f'<rect x="{x}" y="{top}" width="{w}" height="{box_h}" rx="10" fill="{t["card"]}" '
             f'stroke="{t["border"]}"/>',
             f'<rect x="{x}" y="{top}" width="{w}" height="4" rx="2" fill="{t["accent"]}"/>',
             t_(x + 14, top + 28, f"{i + 1:02d}", 12, 700, fill=t["accent"])]
        # Title may need two lines.
        words, title_lines, cur = title.split(), [], ""
        for word in words:
            trial = (cur + " " + word).strip()
            if text_width(trial, 15) > w - 28 and cur:
                title_lines.append(cur)
                cur = word
            else:
                cur = trial
        title_lines.append(cur)
        y = top + 50
        for tl in title_lines:
            g.append(t_(x + 14, y, tl, 15, 650))
            y += 19
        y = max(y, top + 84) + 2
        for line in lines:
            g.append(t_(x + 14, y, line, 11.5, cls="muted"))
            y += 15
        g.append("</g>")
        parts.extend(g)
        if i < n - 1:
            x1, x2, ym = x + w + 4, x + w + gap - 4, top + box_h / 2
            parts.append(f'<line class="draw" x1="{x1}" y1="{ym}" x2="{x2}" y2="{ym}" '
                         f'stroke="{t["accent"]}" stroke-width="2" marker-end="url(#arrow)" '
                         f'style="animation-delay:{delay + 0.25:.2f}s"/>')
    css = (".draw { stroke-dasharray: 30; stroke-dashoffset: 0; "
           "animation: draw 0.4s ease-out both; } "
           "@keyframes draw { from { stroke-dashoffset: 30; opacity: 0; } }")
    return svg(width, height, theme, "\n".join(parts), css)


def results(theme):
    t = THEMES[theme]
    width, label_w, bar_x0, bar_w = 900, 250, 260, 560
    row_h, top = 46, 46
    height = top + len(RESULTS) * row_h + 44
    parts = [t_(0, 20, "Macro F1 on the real test set (seed 0)", 15, 650),
             t_(0, 38, "higher is better", 12, cls="muted")]
    # Grid lines every 25 %.
    grid_bottom = top + len(RESULTS) * row_h - 8
    for pct in (0, 25, 50, 75, 100):
        x = bar_x0 + bar_w * pct / 100
        parts.append(f'<line x1="{x:.1f}" y1="{top - 6}" x2="{x:.1f}" y2="{grid_bottom}" '
                     f'stroke="{t["grid"]}"/>')
        parts.append(t_(x, grid_bottom + 16, f"{pct}%", 11, cls="muted", anchor="middle"))
    for i, (exp, label, value, warn) in enumerate(RESULTS):
        y = top + i * row_h
        colour = t["warn"] if warn else t["accent"]
        parts.append(t_(0, y + 21, exp, 14, 700, fill=colour))
        parts.append(t_(34, y + 21, label, 13.5))
        w = bar_w * value / 100
        parts.append(f'<rect class="grow" x="{bar_x0}" y="{y + 6}" width="{w:.1f}" height="22" '
                     f'rx="4" fill="{colour}" style="animation-delay:{0.2 + i * 0.25:.2f}s"/>')
        parts.append(t_(bar_x0 + w + 8, y + 22, f"{value:.2f}%", 13.5, 700))
    parts.append(t_(0, height - 8, RESULTS_NOTE, 12, cls="muted"))
    css = (".grow { transform-box: fill-box; transform-origin: left center; "
           "animation: grow 0.8s cubic-bezier(.2,.7,.2,1) both; } "
           "@keyframes grow { from { transform: scaleX(0); } }")
    return svg(width, height, theme, "\n".join(parts), css)


def skills(theme):
    t = THEMES[theme]
    width, label_w, pad_x, chip_h, chip_gap, size = 900, 230, 12, 28, 8, 12.5
    parts, y = [], 0
    for i, (group, items) in enumerate(SKILLS):
        # Lay chips out left to right, wrapping when the row is full.
        rows, cur, cur_w = [], [], 0.0
        avail = width - label_w
        for item in items:
            cw = text_width(item, size) + 2 * pad_x
            if cur and cur_w + chip_gap + cw > avail:
                rows.append(cur)
                cur, cur_w = [], 0.0
            cur_w += (chip_gap if cur else 0) + cw
            cur.append((item, cw))
        rows.append(cur)
        block_h = len(rows) * chip_h + (len(rows) - 1) * chip_gap
        g = [f'<g class="fade" style="animation-delay:{i * 0.15:.2f}s">',
             f'<rect x="0" y="{y + 4}" width="4" height="{block_h - 8}" rx="2" fill="{t["accent"]}"/>',
             t_(16, y + 19, group, 14, 650)]
        cy = y
        for row in rows:
            cx = label_w
            for item, cw in row:
                g.append(f'<rect x="{cx:.1f}" y="{cy}" width="{cw:.1f}" height="{chip_h}" rx="14" '
                         f'fill="{t["chip"]}"/>')
                g.append(t_(cx + cw / 2, cy + 18.5, item, size, 500, anchor="middle",
                            fill=t["chip_text"]))
                cx += cw + chip_gap
            cy += chip_h + chip_gap
        g.append("</g>")
        parts.extend(g)
        y += block_h + 18
    return svg(width, y - 10, theme, "\n".join(parts))


FIGURES = {
    "research-pipeline": pipeline,
    "research-results": results,
    "skills": skills,
}


def main():
    OUT.mkdir(exist_ok=True)
    for name, build in FIGURES.items():
        for theme in THEMES:
            path = OUT / f"{name}-{theme}.svg"
            path.write_text(build(theme), encoding="utf-8")
            print(f"wrote {path.relative_to(OUT.parent)} ({path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
