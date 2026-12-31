#!/usr/bin/env python3
"""Generate paired light/dark SVG assets for garvit-pandia's GitHub profile README.

Aesthetic: Architectural drafting monograph — crisp mineral paper / GitHub dark canvas,
deep graphite ink, emerald merge signals, and blueprint cobalt rules.
Zero external fonts, zero scripts, zero foreignObject — safe under GitHub Camo CSP.
"""

from __future__ import annotations

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

FONT_DISPLAY = "Iowan Old Style, Charter, Georgia, Times New Roman, serif"
FONT_SANS = "ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, Liberation Mono, Menlo, Consolas, monospace"

THEMES = {
    "light": {
        "bg": "#ffffff",
        "bg_subtle": "#f6f8fb",
        "bg_chip": "#f1f4f9",
        "border": "#d2dae4",
        "border_strong": "#b6c2d0",
        "grid": "#e9eef4",
        "ink": "#0f1722",
        "ink_nav": "#102a5c",
        "ink_secondary": "#334155",
        "ink_muted": "#526071",
        "ink_faint": "#7b8796",
        "cobalt": "#1d4ed8",
        "cobalt_soft": "#eaf0fd",
        "cobalt_bar": "#2563eb",
        "emerald": "#0b6e4f",
        "emerald_soft": "#e6f4ee",
        "emerald_bar": "#0e835e",
        "amber": "#b45309",
        "rose": "#be123c",
        "track": "#e6ecf3",
        "tick": "#9fb0c3",
        "art_stroke": "#334155",
        "art_faint": "#c7d3e0",
        "art_fill": "#ffffff",
        "sun_glow": "#f59e0b",
        "dot_dim": "#b8c4d4",
    },
    "dark": {
        "bg": "#0d1117",
        "bg_subtle": "#161b22",
        "bg_chip": "#1c222b",
        "border": "#30363d",
        "border_strong": "#444c56",
        "grid": "#1a212b",
        "ink": "#e6edf3",
        "ink_nav": "#f0f6fc",
        "ink_secondary": "#c9d1d9",
        "ink_muted": "#8b949e",
        "ink_faint": "#6e7681",
        "cobalt": "#58a6ff",
        "cobalt_soft": "#12233d",
        "cobalt_bar": "#388bfd",
        "emerald": "#3fb950",
        "emerald_soft": "#102a1d",
        "emerald_bar": "#2ea043",
        "amber": "#d29922",
        "rose": "#f85149",
        "track": "#21262d",
        "tick": "#484f58",
        "art_stroke": "#8b949e",
        "art_faint": "#30363d",
        "art_fill": "#0d1117",
        "sun_glow": "#f0b429",
        "dot_dim": "#484f58",
    },
}


def registration_ticks(w: int, h: int, color: str, inset: int = 12, arm: int = 5) -> str:
    """Subtle corner drafting crosshairs."""
    pts = [
        (inset, inset),
        (w - inset, inset),
        (inset, h - inset),
        (w - inset, h - inset),
    ]
    lines = []
    for cx, cy in pts:
        lines.append(
            f'<line x1="{cx - arm}" y1="{cy}" x2="{cx + arm}" y2="{cy}" '
            f'stroke="{color}" stroke-width="1"/>'
        )
        lines.append(
            f'<line x1="{cx}" y1="{cy - arm}" x2="{cx}" y2="{cy + arm}" '
            f'stroke="{color}" stroke-width="1"/>'
        )
    return "\n  ".join(lines)


def svg_wrap(w: int, h: int, title: str, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">\n'
        f"  <title>{escape(title)}</title>\n"
        f"{body}\n"
        f"</svg>\n"
    )


def render_hero(t: dict[str, str], mode: str) -> str:
    w, h = 880, 260
    pid = f"hero-grid-{mode}"
    metrics = [
        ("107", "Retained merged PRs", "across 38 repos", t["emerald"]),
        ("8", "Live client websites", "in production", t["cobalt"]),
        ("27", "Sites & demos built", "HTML · React · Next", t["ink_nav"]),
        ("3D", "WebGL & OS builds", "Three.js · React 19", t["ink_nav"]),
    ]
    metric_cells = []
    x0 = 36
    cell_w = 202
    for i, (num, label, sub, num_color) in enumerate(metrics):
        cx = x0 + i * cell_w
        sep = (
            f'<line x1="{cx}" y1="186" x2="{cx}" y2="236" stroke="{t["border"]}" stroke-width="1"/>'
            if i > 0
            else ""
        )
        tx = cx + (18 if i > 0 else 0)
        metric_cells.append(
            f'{sep}'
            f'<text x="{tx}" y="210" font-family="{FONT_MONO}" font-size="22" font-weight="700" '
            f'fill="{num_color}" letter-spacing="-0.5">{num}</text>'
            f'<text x="{tx}" y="226" font-family="{FONT_SANS}" font-size="11.5" font-weight="600" '
            f'fill="{t["ink_secondary"]}">{escape(label)}</text>'
            f'<text x="{tx}" y="240" font-family="{FONT_MONO}" font-size="9.5" '
            f'fill="{t["ink_faint"]}">{escape(sub)}</text>'
        )

    # Right-side orbital / blueprint schematic (subtle nod to Solar System & engineering)
    ox, oy = 742, 92
    orbital_art = f"""
  <g opacity="0.95">
    <!-- drafting axes -->
    <line x1="{ox - 108}" y1="{oy}" x2="{ox + 108}" y2="{oy}" stroke="{t['art_faint']}" stroke-width="0.9" stroke-dasharray="3 3"/>
    <line x1="{ox}" y1="{oy - 72}" x2="{ox}" y2="{oy + 72}" stroke="{t['art_faint']}" stroke-width="0.9" stroke-dasharray="3 3"/>
    <!-- degree ticks circle -->
    <circle cx="{ox}" cy="{oy}" r="66" fill="none" stroke="{t['grid']}" stroke-width="1"/>
    <!-- inclined Keplerian orbits -->
    <ellipse cx="{ox}" cy="{oy}" rx="94" ry="30" transform="rotate(-14 {ox} {oy})" fill="none" stroke="{t['border_strong']}" stroke-width="1"/>
    <ellipse cx="{ox}" cy="{oy}" rx="68" ry="22" transform="rotate(18 {ox} {oy})" fill="none" stroke="{t['cobalt']}" stroke-width="1.2" opacity="0.65"/>
    <ellipse cx="{ox}" cy="{oy}" rx="42" ry="15" transform="rotate(-32 {ox} {oy})" fill="none" stroke="{t['emerald']}" stroke-width="1.2" opacity="0.7"/>
    <!-- subtle star dots -->
    <circle cx="{ox - 84}" cy="{oy - 42}" r="1.4" fill="{t['dot_dim']}"/>
    <circle cx="{ox + 76}" cy="{oy - 48}" r="1.6" fill="{t['cobalt']}" opacity="0.6"/>
    <circle cx="{ox + 88}" cy="{oy + 38}" r="1.2" fill="{t['dot_dim']}"/>
    <circle cx="{ox - 72}" cy="{oy + 46}" r="1.5" fill="{t['emerald']}" opacity="0.65"/>
    <circle cx="{ox - 30}" cy="{oy - 58}" r="1.2" fill="{t['dot_dim']}"/>
    <circle cx="{ox + 34}" cy="{oy + 56}" r="1.2" fill="{t['dot_dim']}"/>
    <!-- orbital bodies -->
    <circle cx="{ox}" cy="{oy}" r="10" fill="{t['sun_glow']}" opacity="0.16"/>
    <circle cx="{ox}" cy="{oy}" r="5.5" fill="{t['cobalt']}"/>
    <circle cx="{ox + 60}" cy="{oy + 4}" r="3.5" fill="{t['cobalt']}"/>
    <circle cx="{ox + 60}" cy="{oy + 4}" r="6.5" fill="none" stroke="{t['cobalt']}" stroke-width="0.9" opacity="0.45"/>
    <circle cx="{ox - 36}" cy="{oy + 12}" r="3.2" fill="{t['emerald']}"/>
    <circle cx="{ox + 82}" cy="{oy - 22}" r="2.6" fill="{t['ink_muted']}"/>
    <!-- coordinate annotation -->
    <text x="{ox - 102}" y="{oy + 64}" font-family="{FONT_MONO}" font-size="8.5" fill="{t['ink_faint']}">e = 0.0167 · J2000.0</text>
  </g>"""

    body = f"""  <defs>
    <pattern id="{pid}" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="{t['grid']}" stroke-width="0.8"/>
    </pattern>
    <linearGradient id="accent-bar-{mode}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['cobalt']}"/>
      <stop offset="55%" stop-color="{t['emerald']}"/>
      <stop offset="100%" stop-color="{t['cobalt']}" stop-opacity="0.25"/>
    </linearGradient>
    <clipPath id="hero-clip-{mode}">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10"/>
    </clipPath>
  </defs>

  <g clip-path="url(#hero-clip-{mode})">
    <rect width="{w}" height="{h}" fill="{t['bg']}"/>
    <rect width="{w}" height="174" fill="url(#{pid})"/>
    <!-- recessed footer metric strip -->
    <rect x="0" y="174" width="{w}" height="{h - 174}" fill="{t['bg_subtle']}"/>
    <line x1="0" y1="174" x2="{w}" y2="174" stroke="{t['border']}" stroke-width="1"/>
    <!-- top rule -->
    <rect x="0" y="0" width="{w}" height="3" fill="url(#accent-bar-{mode})"/>

    {registration_ticks(w, h, t['tick'], inset=14, arm=4)}

    {orbital_art}

    <!-- eyebrow pill -->
    <rect x="36" y="30" width="8" height="8" rx="4" fill="{t['emerald']}"/>
    <text x="51" y="38" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="1.1" fill="{t['ink_muted']}">UDAIPUR, INDIA  ·  B.TECH CSE '26  ·  OPEN SOURCE CONTRIBUTOR</text>

    <!-- name -->
    <text x="36" y="92" font-family="{FONT_DISPLAY}" font-size="44" font-weight="700" letter-spacing="-1" fill="{t['ink_nav']}">Garvit Pandia</text>

    <!-- concise summary -->
    <text x="36" y="124" font-family="{FONT_SANS}" font-size="15.5" font-weight="500" fill="{t['ink_secondary']}">Web developer building interactive 3D apps, production client sites,</text>
    <text x="36" y="146" font-family="{FONT_SANS}" font-size="15.5" font-weight="500" fill="{t['ink_secondary']}">and regression-tested fixes for open source projects.</text>

    <!-- metric cells -->
    {''.join(metric_cells)}
  </g>

  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="none" stroke="{t['border']}" stroke-width="1"/>"""
    return svg_wrap(w, h, "Garvit Pandia — Web Developer and Open Source Contributor", body)


def render_card_art(kind: str, t: dict[str, str]) -> str:
    """Minimal geometric drafting schematic placed in top-right of each project card."""
    # Bounding box roughly x=316..406, y=22..96
    if kind == "portfolio":
        return f"""
    <g>
      <rect x="322" y="28" width="52" height="36" rx="4" fill="{t['art_fill']}" stroke="{t['border_strong']}" stroke-width="1.2"/>
      <line x1="322" y1="36" x2="374" y2="36" stroke="{t['border']}" stroke-width="1"/>
      <circle cx="328" cy="32" r="1.4" fill="{t['dot_dim']}"/>
      <rect x="328" y="42" width="22" height="14" rx="2" fill="{t['cobalt_soft']}" stroke="{t['cobalt']}" stroke-width="0.8"/>
      <line x1="354" y1="45" x2="368" y2="45" stroke="{t['border_strong']}" stroke-width="1.4"/>
      <line x1="354" y1="50" x2="365" y2="50" stroke="{t['border']}" stroke-width="1.4"/>

      <rect x="348" y="50" width="54" height="38" rx="4" fill="{t['art_fill']}" stroke="{t['cobalt']}" stroke-width="1.2"/>
      <line x1="348" y1="58" x2="402" y2="58" stroke="{t['border']}" stroke-width="1"/>
      <circle cx="354" cy="54" r="1.4" fill="{t['emerald']}"/>
      <circle cx="359" cy="54" r="1.4" fill="{t['dot_dim']}"/>
      <rect x="354" y="64" width="42" height="7" rx="1.5" fill="{t['emerald_soft']}"/>
      <rect x="354" y="75" width="19" height="7" rx="1.5" fill="{t['bg_chip']}" stroke="{t['border']}" stroke-width="0.7"/>
      <rect x="377" y="75" width="19" height="7" rx="1.5" fill="{t['bg_chip']}" stroke="{t['border']}" stroke-width="0.7"/>
    </g>"""

    if kind == "macos":
        return f"""
    <g>
      <rect x="320" y="28" width="84" height="58" rx="6" fill="{t['art_fill']}" stroke="{t['border_strong']}" stroke-width="1.2"/>
      <line x1="320" y1="40" x2="404" y2="40" stroke="{t['border']}" stroke-width="1"/>
      <circle cx="329" cy="34" r="2.2" fill="#f87171"/>
      <circle cx="337" cy="34" r="2.2" fill="#fbbf24"/>
      <circle cx="345" cy="34" r="2.2" fill="#34d399"/>
      <!-- sidebar -->
      <rect x="321" y="40.5" width="22" height="44.5" fill="{t['bg_subtle']}"/>
      <line x1="343" y1="40" x2="343" y2="86" stroke="{t['border']}" stroke-width="0.9"/>
      <line x1="326" y1="49" x2="338" y2="49" stroke="{t['border_strong']}" stroke-width="1.5"/>
      <line x1="326" y1="56" x2="336" y2="56" stroke="{t['border']}" stroke-width="1.5"/>
      <line x1="326" y1="63" x2="337" y2="63" stroke="{t['border']}" stroke-width="1.5"/>
      <!-- terminal prompt lines -->
      <text x="349" y="54" font-family="{FONT_MONO}" font-size="8.5" font-weight="600" fill="{t['emerald']}">~ %</text>
      <line x1="369" y1="51" x2="394" y2="51" stroke="{t['cobalt']}" stroke-width="1.5"/>
      <line x1="349" y1="62" x2="386" y2="62" stroke="{t['border_strong']}" stroke-width="1.3"/>
      <line x1="349" y1="69" x2="378" y2="69" stroke="{t['border']}" stroke-width="1.3"/>
      <!-- mini dock -->
      <rect x="336" y="79" width="52" height="10" rx="4" fill="{t['bg_chip']}" stroke="{t['border_strong']}" stroke-width="0.9"/>
      <circle cx="345" cy="84" r="2.2" fill="{t['cobalt']}"/>
      <circle cx="353" cy="84" r="2.2" fill="{t['emerald']}"/>
      <circle cx="361" cy="84" r="2.2" fill="{t['ink_muted']}"/>
      <circle cx="369" cy="84" r="2.2" fill="{t['amber']}"/>
      <circle cx="377" cy="84" r="2.2" fill="{t['cobalt']}" opacity="0.5"/>
    </g>"""

    if kind == "solar":
        cx, cy = 364, 58
        return f"""
    <g>
      <ellipse cx="{cx}" cy="{cy}" rx="42" ry="15" transform="rotate(-16 {cx} {cy})" fill="none" stroke="{t['border_strong']}" stroke-width="1"/>
      <ellipse cx="{cx}" cy="{cy}" rx="28" ry="10.5" transform="rotate(14 {cx} {cy})" fill="none" stroke="{t['cobalt']}" stroke-width="1.1" opacity="0.75"/>
      <ellipse cx="{cx}" cy="{cy}" rx="17" ry="6.5" transform="rotate(-24 {cx} {cy})" fill="none" stroke="{t['emerald']}" stroke-width="1.1" opacity="0.7"/>
      <circle cx="{cx}" cy="{cy}" r="8" fill="{t['sun_glow']}" opacity="0.18"/>
      <circle cx="{cx}" cy="{cy}" r="4.5" fill="{t['sun_glow']}"/>
      <circle cx="{cx + 26}" cy="{cy + 4}" r="2.8" fill="{t['cobalt']}"/>
      <circle cx="{cx - 38}" cy="{cy + 10}" r="2.4" fill="{t['emerald']}"/>
      <circle cx="{cx + 15}" cy="{cy - 9}" r="2" fill="{t['ink_muted']}"/>
      <circle cx="{cx - 24}" cy="{cy - 24}" r="1.1" fill="{t['dot_dim']}"/>
      <circle cx="{cx + 34}" cy="{cy - 22}" r="1.2" fill="{t['dot_dim']}"/>
      <circle cx="{cx + 28}" cy="{cy + 26}" r="1.1" fill="{t['dot_dim']}"/>
      <circle cx="{cx - 12}" cy="{cy + 24}" r="1.0" fill="{t['dot_dim']}"/>
    </g>"""

    if kind == "spacetyper":
        return f"""
    <g>
      <!-- radar reticle / falling trajectory -->
      <rect x="322" y="28" width="80" height="58" rx="6" fill="{t['bg_subtle']}" stroke="{t['border_strong']}" stroke-width="1.1"/>
      <line x1="336" y1="36" x2="348" y2="52" stroke="{t['cobalt']}" stroke-width="1" stroke-dasharray="2 2" opacity="0.7"/>
      <line x1="382" y1="34" x2="372" y2="58" stroke="{t['emerald']}" stroke-width="1" stroke-dasharray="2 2" opacity="0.7"/>
      <circle cx="348" cy="52" r="2.8" fill="{t['cobalt']}"/>
      <circle cx="372" cy="58" r="2.8" fill="{t['emerald']}"/>
      <!-- glowing target keys -->
      <rect x="331" y="64" width="16" height="14" rx="2.5" fill="{t['art_fill']}" stroke="{t['cobalt']}" stroke-width="1"/>
      <text x="339" y="74" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.5" font-weight="700" fill="{t['cobalt']}">T</text>
      <rect x="351" y="64" width="16" height="14" rx="2.5" fill="{t['art_fill']}" stroke="{t['border_strong']}" stroke-width="1"/>
      <text x="359" y="74" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.5" font-weight="700" fill="{t['ink_secondary']}">Y</text>
      <rect x="371" y="64" width="16" height="14" rx="2.5" fill="{t['art_fill']}" stroke="{t['emerald']}" stroke-width="1"/>
      <text x="379" y="74" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.5" font-weight="700" fill="{t['emerald']}">P</text>
      <!-- falling word pill -->
      <rect x="333" y="34" width="32" height="11" rx="2" fill="{t['cobalt_soft']}" stroke="{t['cobalt']}" stroke-width="0.8"/>
      <text x="349" y="42" text-anchor="middle" font-family="{FONT_MONO}" font-size="6.8" font-weight="700" fill="{t['cobalt']}">ORBIT</text>
    </g>"""

    if kind == "cube":
        # Isometric 3x3 cube
        cx, cy = 364, 57
        dx, dy = 10, 5.8
        vh = 10.6
        def iso_pt(u: float, v: float, z: float) -> str:
            x = cx + (u - v) * dx
            y = cy + (u + v) * dy - z * vh
            return f"{x:.1f},{y:.1f}"

        faces = []
        top_colors = [t["bg_chip"], t["amber"], t["bg_chip"],
                      t["cobalt_soft"], t["bg_chip"], t["emerald_soft"],
                      t["bg_chip"], t["bg_chip"], t["cobalt_soft"]]
        left_colors = [t["cobalt"], t["bg_chip"], t["cobalt"],
                       t["bg_chip"], t["cobalt"], t["bg_chip"],
                       t["cobalt_soft"], t["cobalt"], t["bg_chip"]]
        right_colors = [t["emerald"], t["emerald_soft"], t["bg_chip"],
                        t["bg_chip"], t["emerald"], t["emerald"],
                        t["emerald"], t["bg_chip"], t["emerald_soft"]]

        # Top face (z=3, u=0..3, v=0..3)
        k = 0
        for u in range(3):
            for v in range(3):
                pts = " ".join([
                    iso_pt(u, v, 3), iso_pt(u + 1, v, 3),
                    iso_pt(u + 1, v + 1, 3), iso_pt(u, v + 1, 3)
                ])
                faces.append(
                    f'<polygon points="{pts}" fill="{top_colors[k]}" stroke="{t["border_strong"]}" stroke-width="0.9"/>'
                )
                k += 1
        # Left face (v=3, u=0..3, z=0..3)
        k = 0
        for u in range(3):
            for z in range(3):
                pts = " ".join([
                    iso_pt(u, 3, z), iso_pt(u + 1, 3, z),
                    iso_pt(u + 1, 3, z + 1), iso_pt(u, 3, z + 1)
                ])
                faces.append(
                    f'<polygon points="{pts}" fill="{left_colors[k]}" fill-opacity="0.82" stroke="{t["border_strong"]}" stroke-width="0.9"/>'
                )
                k += 1
        # Right face (u=3, v=0..3, z=0..3)
        k = 0
        for v in range(3):
            for z in range(3):
                pts = " ".join([
                    iso_pt(3, v, z), iso_pt(3, v + 1, z),
                    iso_pt(3, v + 1, z + 1), iso_pt(3, v, z + 1)
                ])
                faces.append(
                    f'<polygon points="{pts}" fill="{right_colors[k]}" fill-opacity="0.82" stroke="{t["border_strong"]}" stroke-width="0.9"/>'
                )
                k += 1
        return f'<g transform="translate(0, 14)">{"".join(faces)}</g>'

    # oss: git merge graph
    return f"""
    <g>
      <!-- main branch -->
      <line x1="326" y1="74" x2="398" y2="74" stroke="{t['emerald']}" stroke-width="2"/>
      <!-- merged feature branches -->
      <path d="M 332 74 C 338 50, 344 40, 356 40 L 368 40 C 378 40, 382 54, 386 74" fill="none" stroke="{t['cobalt']}" stroke-width="1.4"/>
      <path d="M 344 74 C 349 58, 354 54, 362 54 L 369 54 C 374 54, 377 62, 379 74" fill="none" stroke="{t['emerald']}" stroke-width="1.4" opacity="0.8"/>
      <!-- commits -->
      <circle cx="332" cy="74" r="3.6" fill="{t['art_fill']}" stroke="{t['emerald']}" stroke-width="1.8"/>
      <circle cx="356" cy="40" r="3.4" fill="{t['cobalt']}"/>
      <circle cx="364" cy="54" r="3.2" fill="{t['emerald']}"/>
      <circle cx="379" cy="74" r="3.8" fill="{t['emerald']}"/>
      <circle cx="394" cy="74" r="3.8" fill="{t['emerald']}"/>
      <text x="326" y="34" font-family="{FONT_MONO}" font-size="8" font-weight="600" fill="{t['emerald']}">MERGED · 107</text>
    </g>"""


def render_project_card(card: dict, t: dict[str, str], mode: str) -> str:
    w, h = 430, 198
    accent = t[card["accent"]]
    pills = []
    px = 24
    for tag in card["tags"]:
        tw = max(44, len(tag) * 6.4 + 16)
        pills.append(
            f'<rect x="{px}" y="156" width="{tw:.0f}" height="21" rx="4" '
            f'fill="{t["bg_chip"]}" stroke="{t["border"]}" stroke-width="0.9"/>'
            f'<text x="{px + tw / 2:.1f}" y="170" text-anchor="middle" '
            f'font-family="{FONT_MONO}" font-size="9.5" font-weight="500" '
            f'fill="{t["ink_secondary"]}">{escape(tag)}</text>'
        )
        px += tw + 6

    body = f"""  <defs>
    <clipPath id="card-{card['id']}-{mode}">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10"/>
    </clipPath>
  </defs>
  <g clip-path="url(#card-{card['id']}-{mode})">
    <rect width="{w}" height="{h}" fill="{t['bg']}"/>
    <rect x="0" y="0" width="4" height="{h}" fill="{accent}"/>

    {render_card_art(card['id'], t)}

    <!-- eyebrow -->
    <text x="24" y="32" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" letter-spacing="0.9" fill="{accent}">{escape(card['eyebrow'])}</text>

    <!-- title -->
    <text x="24" y="60" font-family="{FONT_DISPLAY}" font-size="22" font-weight="700" letter-spacing="-0.4" fill="{t['ink_nav']}">{card['title_svg']}</text>

    <!-- subtle live label -->
    <text x="24" y="79" font-family="{FONT_MONO}" font-size="9.5" fill="{t['ink_faint']}">{escape(card['host'])}</text>

    <!-- description lines -->
    <text x="24" y="109" font-family="{FONT_SANS}" font-size="12.5" fill="{t['ink_secondary']}">{escape(card['line1'])}</text>
    <text x="24" y="128" font-family="{FONT_SANS}" font-size="12.5" fill="{t['ink_secondary']}">{escape(card['line2'])}</text>

    <!-- bottom divider -->
    <line x1="24" y1="145" x2="{w - 24}" y2="145" stroke="{t['grid']}" stroke-width="1"/>

    <!-- tech pills -->
    {''.join(pills)}
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="none" stroke="{t['border']}" stroke-width="1"/>"""
    return svg_wrap(w, h, f"{card['title']} — {card['line1']}", body)


def render_oss_ledger(t: dict[str, str], mode: str) -> str:
    w, h = 880, 344
    # Verified retained merged counts from open-source-site/public/contributions.json (Dec 30, 2026)
    bars = [
        ("SVG-Edit/svgedit", 15, "7.9k ★"),
        ("dolanmiu/docx", 10, "6.0k ★"),
        ("BabylonJS/Babylon.js", 8, "26.9k ★"),
        ("unovue/reka-ui", 7, "7.0k ★"),
        ("katspaugh/wavesurfer.js", 4, "10.5k ★"),
        ("electerm/electerm", 4, "16.0k ★"),
        ("html2canvas-pro", 4, "0.6k ★"),
        ("danielmiessler/Fabric", 3, "45.0k ★"),
        ("MagicMirror", 3, "24.3k ★"),
    ]
    max_val = 15
    bar_x = 198
    bar_max_w = 248

    rows_svg = []
    for i, (repo, cnt, stars) in enumerate(bars):
        ry = 76 + i * 24
        bw = (cnt / max_val) * bar_max_w
        fill = t["emerald_bar"] if i < 4 else t["cobalt_bar"]
        rows_svg.append(
            f'<text x="{bar_x - 12}" y="{ry + 11}" text-anchor="end" '
            f'font-family="{FONT_MONO}" font-size="10.5" fill="{t["ink_secondary"]}">{escape(repo)}</text>'
            f'<rect x="{bar_x}" y="{ry + 2}" width="{bar_max_w}" height="10" rx="2" fill="{t["track"]}"/>'
            f'<rect x="{bar_x}" y="{ry + 2}" width="{bw:.1f}" height="10" rx="2" fill="{fill}"/>'
            f'<text x="{bar_x + bar_max_w + 10}" y="{ry + 11}" '
            f'font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t["ink"]}">{cnt}</text>'
            f'<text x="{bar_x + bar_max_w + 34}" y="{ry + 11}" '
            f'font-family="{FONT_MONO}" font-size="9.5" fill="{t["ink_faint"]}">{escape(stars)}</text>'
        )

    # Right column: highest-star upstream repositories with retained merges
    notable = [
        ("fatedier/frp", "111.4k ★", "2"),
        ("sveltejs/svelte", "90.6k ★", "1"),
        ("chartjs/Chart.js", "67.9k ★", "2"),
        ("slidevjs/slidev", "50.0k ★", "1"),
        ("react-hook-form", "45.0k ★", "1"),
        ("psf/black", "42.4k ★", "2"),
        ("schollz/croc", "41.3k ★", "2"),
        ("kovidgoyal/kitty", "36.3k ★", "2"),
        ("ianstormtaylor/slate", "31.8k ★", "1"),
        ("grpc-gateway", "20.0k ★", "1"),
        ("Tonejs/Tone.js", "15.2k ★", "2"),
    ]
    nx = 556
    notable_svg = []
    # 2 compact sub-columns? No, 1 clean column of 11 rows at 19.5px fits nicely!
    for i, (repo, stars, cnt) in enumerate(notable):
        ny = 86 + i * 19.2
        if i > 0:
            notable_svg.append(
                f'<line x1="{nx}" y1="{ny - 12.2}" x2="{w - 28}" y2="{ny - 12.2}" stroke="{t["grid"]}" stroke-width="0.7"/>'
            )
        notable_svg.append(
            f'<circle cx="{nx + 4}" cy="{ny - 3.5}" r="2.4" fill="{t["emerald"]}"/>'
            f'<text x="{nx + 15}" y="{ny}" font-family="{FONT_MONO}" font-size="10.2" fill="{t["ink_secondary"]}">{escape(repo)}</text>'
            f'<text x="{w - 68}" y="{ny}" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{t["ink_muted"]}">{escape(stars)}</text>'
            f'<rect x="{w - 58}" y="{ny - 10}" width="30" height="13" rx="3" fill="{t["emerald_soft"]}"/>'
            f'<text x="{w - 43}" y="{ny - 0.5}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" fill="{t["emerald"]}">{cnt} PR</text>'
        )

    body = f"""  <defs>
    <clipPath id="oss-clip-{mode}">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10"/>
    </clipPath>
  </defs>
  <g clip-path="url(#oss-clip-{mode})">
    <rect width="{w}" height="{h}" fill="{t['bg']}"/>
    <!-- Header strip -->
    <rect x="0" y="0" width="{w}" height="46" fill="{t['bg_subtle']}"/>
    <line x1="0" y1="46" x2="{w}" y2="46" stroke="{t['border']}" stroke-width="1"/>
    <rect x="24" y="19" width="8" height="8" rx="4" fill="{t['emerald']}"/>
    <text x="40" y="27" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="0.8" fill="{t['ink_nav']}">OPEN SOURCE CONTRIBUTION LEDGER</text>
    <text x="{w - 24}" y="27" text-anchor="end" font-family="{FONT_MONO}" font-size="10" fill="{t['ink_muted']}">107 retained merges · 38 repositories · Dec 2026</text>

    <!-- Left title -->
    <text x="24" y="65" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" letter-spacing="0.7" fill="{t['ink_faint']}">TOP REPOSITORIES BY RETAINED MERGED PRS</text>
    {''.join(rows_svg)}

    <!-- Center divider -->
    <line x1="534" y1="58" x2="534" y2="294" stroke="{t['border']}" stroke-width="1"/>

    <!-- Right title -->
    <text x="{nx}" y="65" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" letter-spacing="0.7" fill="{t['ink_faint']}">HIGH-STAR UPSTREAM PROJECTS</text>
    {''.join(notable_svg)}

    <!-- Footer note -->
    <line x1="0" y1="306" x2="{w}" y2="306" stroke="{t['border']}" stroke-width="1"/>
    <rect x="0" y="307" width="{w}" height="{h - 307}" fill="{t['bg_subtle']}"/>
    <text x="24" y="329" font-family="{FONT_MONO}" font-size="9.5" fill="{t['ink_muted']}">Source snapshot: Dec 30, 2026 · 108 merged total (1 reverted same day: usememos/memos #6880) · Counts exclude open &amp; closed PRs.</text>
    <text x="{w - 24}" y="329" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" fill="{t['cobalt']}">Contributor</text>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="none" stroke="{t['border']}" stroke-width="1"/>"""
    return svg_wrap(w, h, "Open source contribution ledger: 107 retained merged pull requests across 38 repositories", body)


def render_stack(t: dict[str, str], mode: str) -> str:
    w, h = 880, 176
    cols = [
        ("LANGUAGES", t["cobalt"], ["JavaScript · TypeScript", "Python · SQL", "Java · C++", "HTML · CSS"]),
        ("FRONT END", t["emerald"], ["React · Next.js", "Three.js · WebGL", "Tailwind CSS · Vite", "GSAP · Astro"]),
        ("BACK END & DATA", t["ink_nav"], ["Node.js", "REST APIs", "MySQL", "Pandas · Tableau"]),
        ("SEO & TOOLING", t["amber"], ["Search Console · JSON-LD", "Git · GitHub Actions", "Vercel · Cloudflare", "Vitest · Playwright"]),
    ]
    cw = w // 4
    col_svgs = []
    for i, (label, accent, lines) in enumerate(cols):
        cx = i * cw
        if i > 0:
            col_svgs.append(
                f'<line x1="{cx}" y1="44" x2="{cx}" y2="{h - 18}" stroke="{t["border"]}" stroke-width="1"/>'
            )
        tx = cx + 24
        col_svgs.append(
            f'<rect x="{tx}" y="60" width="18" height="2" rx="1" fill="{accent}"/>'
            f'<text x="{tx}" y="79" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" '
            f'letter-spacing="0.8" fill="{t["ink_muted"]}">{escape(label)}</text>'
        )
        for j, ln in enumerate(lines):
            col_svgs.append(
                f'<text x="{tx}" y="{102 + j * 18}" font-family="{FONT_SANS}" font-size="12" '
                f'font-weight="500" fill="{t["ink_secondary"]}">{escape(ln)}</text>'
            )

    body = f"""  <defs>
    <clipPath id="stack-clip-{mode}">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10"/>
    </clipPath>
  </defs>
  <g clip-path="url(#stack-clip-{mode})">
    <rect width="{w}" height="{h}" fill="{t['bg']}"/>
    <rect x="0" y="0" width="{w}" height="42" fill="{t['bg_subtle']}"/>
    <line x1="0" y1="42" x2="{w}" y2="42" stroke="{t['border']}" stroke-width="1"/>
    <text x="24" y="25" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="0.9" fill="{t['ink_nav']}">TECHNICAL STACK</text>
    <text x="{w - 24}" y="25" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{t['ink_faint']}">B.Tech CSE · Lovely Professional University (2022–2026)</text>
    {''.join(col_svgs)}
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="none" stroke="{t['border']}" stroke-width="1"/>"""
    return svg_wrap(w, h, "Technical stack: Languages, Front end, Back end and data, SEO and tooling", body)


CARDS = [
    {
        "id": "portfolio",
        "eyebrow": "PORTFOLIO · 27 BUILDS",
        "title": "Website Portfolio",
        "title_svg": "Website Portfolio",
        "host": "sites.garvitpandia.me",
        "line1": "8 live client websites and 19 interactive demos",
        "line2": "presented in a filterable browser gallery.",
        "tags": ["HTML", "CSS", "JavaScript"],
        "accent": "cobalt",
    },
    {
        "id": "macos",
        "eyebrow": "BROWSER OS · 11 APPS",
        "title": "macOS Big Sur",
        "title_svg": "macOS Big Sur",
        "host": "mac-os-gules.vercel.app  ·  source",
        "line1": "React reducer window manager with drag, resize,",
        "line2": "Finder, Terminal on a virtual FS & 184 unit tests.",
        "tags": ["React 19", "TypeScript", "184 tests"],
        "accent": "emerald",
    },
    {
        "id": "solar",
        "eyebrow": "WEBGL · ASTRONOMY",
        "title": "Solar System Model",
        "title_svg": "Solar System Model",
        "host": "solar.garvitpandia.me  ·  source",
        "line1": "Keplerian orbits solved from JPL elements,",
        "line2": "~8,900 catalogue stars & instanced asteroid belts.",
        "tags": ["Three.js", "TypeScript", "KTX2"],
        "accent": "cobalt",
    },
    {
        "id": "spacetyper",
        "eyebrow": "ARCADE · GAMEPLAY",
        "title": "Space Typer",
        "title_svg": "Space Typer",
        "host": "spacetyper.garvitpandia.me",
        "line1": "Fast-paced browser typing arcade game with",
        "line2": "difficulty tuned via simulated typists.",
        "tags": ["TypeScript", "Canvas", "Playwright"],
        "accent": "amber",
    },
    {
        "id": "cube",
        "eyebrow": "WEBGL · 3D SOLVER",
        "title": "Cube³",
        "title_svg": 'Cube<tspan font-size="13" dy="-7">3</tspan>',
        "host": "garvit-pandia.github.io/cube  ·  source",
        "line1": "3×3 Rubik's cube simulator with exact integer",
        "line2": "state, drag-to-turn slices & two-phase solver.",
        "tags": ["React", "Three.js", "TypeScript"],
        "accent": "emerald",
    },
    {
        "id": "oss",
        "eyebrow": "OPEN SOURCE · 38 REPOS",
        "title": "Contribution Ledger",
        "title_svg": "Contribution Ledger",
        "host": "garvit-pandia-open-source.gpsites.workers.dev",
        "line1": "Searchable index of 107 retained merged PRs",
        "line2": "with test notes, diff scope & revert tracking.",
        "tags": ["107 merged", "Regression tests"],
        "accent": "emerald",
    },
]


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    written = 0
    for mode, theme in THEMES.items():
        (ASSETS / f"hero-{mode}.svg").write_text(render_hero(theme, mode), encoding="utf-8")
        (ASSETS / f"oss-ledger-{mode}.svg").write_text(render_oss_ledger(theme, mode), encoding="utf-8")
        (ASSETS / f"stack-{mode}.svg").write_text(render_stack(theme, mode), encoding="utf-8")
        written += 3
        for card in CARDS:
            (ASSETS / f"card-{card['id']}-{mode}.svg").write_text(
                render_project_card(card, theme, mode), encoding="utf-8"
            )
            written += 1
    print(f"Generated {written} SVG files in {ASSETS}")


if __name__ == "__main__":
    main()
