#!/usr/bin/env python3
"""Generate paired light/dark editorial bento SVG assets for garvit-pandia's GitHub profile README.

Design direction inspired by modern editorial bento GitHub profiles:
- Borderless bento cards with rounded corners (no left color accent bars)
- Rich miniature UI/scene posters inside every project card
- Subtle pure-SVG animations (SMIL orbital motion, blinking cursor, traveling merge pulses)
- Paired light/dark themes matching GitHub canvas and Garvit's Open Source Ledger v2 palette
- Zero external fonts, zero JS, zero foreignObject (fully compatible with GitHub Camo CSP)
"""

from __future__ import annotations

from html import escape
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

FONT_DISPLAY = "Iowan Old Style, Charter, Georgia, Times New Roman, serif"
FONT_SANS = "ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, Liberation Mono, Menlo, Consolas, monospace"

THEMES = {
    "light": {
        "bg": "#ffffff",
        "bg_card": "#ffffff",
        "bg_subtle": "#f6f8fb",
        "bg_chip": "#f1f4f8",
        "border": "#d6dee8",
        "border_strong": "#b8c4d4",
        "grid": "#e9eef4",
        "ink": "#0f1722",
        "ink_nav": "#0d1f3c",
        "ink_secondary": "#334155",
        "ink_muted": "#526071",
        "ink_faint": "#758294",
        "cobalt": "#1d4ed8",
        "cobalt_soft": "#ebf1fe",
        "cobalt_bar": "#2563eb",
        "cobalt_bar_end": "#3b82f6",
        "emerald": "#0b6e4f",
        "emerald_soft": "#e6f5ee",
        "emerald_bar": "#0e835e",
        "emerald_bar_end": "#10b981",
        "amber": "#b45309",
        "amber_soft": "#fef3c7",
        "track": "#e6ecf3",
        "tick": "#9fb0c3",
        "stage_bg": "#eef2f7",
        "dot_dim": "#bcc8d6",
        "space_bg1": "#0a1024",
        "space_bg2": "#131c38",
        "sun_glow": "#fbbf24",
        "os_bg1": "#1d4ed8",
        "os_bg2": "#7c3aed",
        "os_bg3": "#0d9488",
        "win_bg": "#ffffff",
        "win_side": "#f1f5f9",
        "win_bar": "#e2e8f0",
        "win_ink": "#0f172a",
        "win_muted": "#64748b",
        "term_bg": "#0f172a",
        "cube_stage": "#eef2f8",
    },
    "dark": {
        "bg": "#0d1117",
        "bg_card": "#11161d",
        "bg_subtle": "#161b22",
        "bg_chip": "#1c222c",
        "border": "#2d333b",
        "border_strong": "#444c56",
        "grid": "#1a2029",
        "ink": "#e6edf3",
        "ink_nav": "#f0f6fc",
        "ink_secondary": "#c9d1d9",
        "ink_muted": "#8b949e",
        "ink_faint": "#6e7681",
        "cobalt": "#58a6ff",
        "cobalt_soft": "#12233d",
        "cobalt_bar": "#388bfd",
        "cobalt_bar_end": "#58a6ff",
        "emerald": "#3fb950",
        "emerald_soft": "#102a1d",
        "emerald_bar": "#2ea043",
        "emerald_bar_end": "#56d364",
        "amber": "#e3b341",
        "amber_soft": "#2d220a",
        "track": "#21262d",
        "tick": "#484f58",
        "stage_bg": "#0b0f15",
        "dot_dim": "#484f58",
        "space_bg1": "#050914",
        "space_bg2": "#0e1730",
        "sun_glow": "#fbbf24",
        "os_bg1": "#1e3a8a",
        "os_bg2": "#5b21b6",
        "os_bg3": "#0f766e",
        "win_bg": "#1c2128",
        "win_side": "#161b22",
        "win_bar": "#262c36",
        "win_ink": "#e6edf3",
        "win_muted": "#8b949e",
        "term_bg": "#0a0e14",
        "cube_stage": "#0c1118",
    },
}


def svg_wrap(w: int, h: int, title: str, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">\n'
        f"  <title>{escape(title)}</title>\n"
        f"{body}\n"
        f"</svg>\n"
    )


def starfield_dots(seed_pts: list[tuple[int, int, float, str, float]]) -> str:
    return "\n".join(
        f'    <circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{o}"/>'
        for x, y, r, c, o in seed_pts
    )


def render_hero(t: dict[str, str], mode: str) -> str:
    w, h = 880, 290
    ox, oy = 708, 108
    # Ambient constellation lines + stars
    stars = [
        (560, 40, 1.3, t["dot_dim"], 0.7),
        (594, 62, 1.6, t["cobalt"], 0.65),
        (618, 28, 1.1, t["dot_dim"], 0.6),
        (652, 46, 1.2, t["dot_dim"], 0.5),
        (778, 34, 1.5, t["emerald"], 0.65),
        (824, 58, 1.2, t["dot_dim"], 0.6),
        (842, 112, 1.7, t["cobalt"], 0.55),
        (812, 162, 1.3, t["dot_dim"], 0.6),
        (752, 180, 1.5, t["emerald"], 0.55),
        (648, 174, 1.2, t["dot_dim"], 0.55),
        (590, 152, 1.4, t["dot_dim"], 0.6),
        (572, 108, 1.1, t["cobalt"], 0.45),
        (798, 92, 1.0, t["dot_dim"], 0.45),
        (676, 30, 1.0, t["dot_dim"], 0.45),
        (732, 160, 1.1, t["dot_dim"], 0.45),
        (628, 128, 1.0, t["dot_dim"], 0.4),
    ]

    metrics = [
        ("107", "Retained merged PRs", "38 upstream repos", t["emerald"]),
        ("1.08M", "Combined repo stars", "frp · svelte · Chart.js", t["cobalt"]),
        ("8", "Live client websites", "in production", t["ink_nav"]),
        ("27", "Web builds & demos", "3D · OS · arcade", t["ink_nav"]),
    ]
    metric_cells = []
    cell_w = w / 4
    for i, (num, label, sub, num_color) in enumerate(metrics):
        cx = i * cell_w
        sep = (
            f'<line x1="{cx:.0f}" y1="220" x2="{cx:.0f}" y2="270" stroke="{t["border"]}" stroke-width="1"/>'
            if i > 0
            else ""
        )
        tx = cx + 32
        metric_cells.append(
            f"{sep}"
            f'<text x="{tx:.0f}" y="242" font-family="{FONT_MONO}" font-size="22" font-weight="700" '
            f'fill="{num_color}" letter-spacing="-0.6">{num}</text>'
            f'<text x="{tx:.0f}" y="259" font-family="{FONT_SANS}" font-size="11.5" font-weight="600" '
            f'fill="{t["ink_secondary"]}">{escape(label)}</text>'
            f'<text x="{tx:.0f}" y="274" font-family="{FONT_MONO}" font-size="9.5" '
            f'fill="{t["ink_faint"]}">{escape(sub)}</text>'
        )

    body = f"""  <defs>
    <pattern id="hg-{mode}" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="{t['grid']}" stroke-width="0.8"/>
    </pattern>
    <radialGradient id="hglow-{mode}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['cobalt']}" stop-opacity="{'0.13' if mode == 'light' else '0.24'}"/>
      <stop offset="55%" stop-color="{t['emerald']}" stop-opacity="{'0.06' if mode == 'light' else '0.10'}"/>
      <stop offset="100%" stop-color="{t['bg_card']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="sunglow-{mode}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['sun_glow']}" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="{t['sun_glow']}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="hc-{mode}">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14"/>
    </clipPath>
    <!-- Smooth orbit paths for animateMotion -->
    <path id="orb1-{mode}" d="M {ox - 46},{oy} A 46,16 0 1,0 {ox + 46},{oy} A 46,16 0 1,0 {ox - 46},{oy}"/>
    <path id="orb2-{mode}" d="M {ox - 80},{oy} A 80,26 0 1,0 {ox + 80},{oy} A 80,26 0 1,0 {ox - 80},{oy}"/>
    <path id="orb3-{mode}" d="M {ox - 118},{oy} A 118,38 0 1,0 {ox + 118},{oy} A 118,38 0 1,0 {ox - 118},{oy}"/>
  </defs>

  <g clip-path="url(#hc-{mode})">
    <rect width="{w}" height="{h}" fill="{t['bg_card']}"/>
    <rect width="{w}" height="206" fill="url(#hg-{mode})"/>
    <!-- soft ambient halo behind orbital system -->
    <circle cx="{ox}" cy="{oy}" r="165" fill="url(#hglow-{mode})"/>

    <!-- constellation hairline links -->
    <g stroke="{t['border']}" stroke-width="0.7" opacity="0.65">
      <line x1="560" y1="40" x2="594" y2="62"/>
      <line x1="594" y1="62" x2="618" y2="28"/>
      <line x1="778" y1="34" x2="824" y2="58"/>
      <line x1="824" y1="58" x2="842" y2="112"/>
      <line x1="842" y1="112" x2="812" y2="162"/>
      <line x1="590" y1="152" x2="648" y2="174"/>
    </g>
{starfield_dots(stars)}

    <!-- animated Keplerian orbital schematic -->
    <g>
      <circle cx="{ox}" cy="{oy}" r="88" fill="none" stroke="{t['border']}" stroke-width="0.7" stroke-dasharray="2 4"/>
      <line x1="{ox - 134}" y1="{oy}" x2="{ox + 134}" y2="{oy}" stroke="{t['border']}" stroke-width="0.7" stroke-dasharray="3 4"/>
      <line x1="{ox}" y1="{oy - 88}" x2="{ox}" y2="{oy + 88}" stroke="{t['border']}" stroke-width="0.7" stroke-dasharray="3 4"/>

      <!-- Outer orbit (-14deg) -->
      <g transform="rotate(-14 {ox} {oy})">
        <ellipse cx="{ox}" cy="{oy}" rx="118" ry="38" fill="none" stroke="{t['border_strong']}" stroke-width="1"/>
        <circle r="3.4" fill="{t['ink_muted']}">
          <animateMotion dur="28s" repeatCount="indefinite" begin="-8s">
            <mpath href="#orb3-{mode}"/>
          </animateMotion>
        </circle>
      </g>

      <!-- Middle orbit (+16deg) -->
      <g transform="rotate(16 {ox} {oy})">
        <ellipse cx="{ox}" cy="{oy}" rx="80" ry="26" fill="none" stroke="{t['cobalt']}" stroke-width="1.2" opacity="0.65"/>
        <g>
          <circle r="6.8" fill="{t['cobalt']}" opacity="0.18"/>
          <circle r="4.0" fill="{t['cobalt']}"/>
          <animateMotion dur="18s" repeatCount="indefinite" begin="-3s">
            <mpath href="#orb2-{mode}"/>
          </animateMotion>
        </g>
      </g>

      <!-- Inner orbit (-28deg) -->
      <g transform="rotate(-28 {ox} {oy})">
        <ellipse cx="{ox}" cy="{oy}" rx="46" ry="16" fill="none" stroke="{t['emerald']}" stroke-width="1.2" opacity="0.72"/>
        <circle r="3.2" fill="{t['emerald']}">
          <animateMotion dur="11s" repeatCount="indefinite" begin="-5s">
            <mpath href="#orb1-{mode}"/>
          </animateMotion>
        </circle>
      </g>

      <!-- pulsing central star -->
      <circle cx="{ox}" cy="{oy}" r="18" fill="url(#sunglow-{mode})">
        <animate attributeName="r" values="16;22;16" dur="4.5s" repeatCount="indefinite"/>
      </circle>
      <circle cx="{ox}" cy="{oy}" r="6.2" fill="{t['sun_glow']}"/>
      <circle cx="{ox}" cy="{oy}" r="3.2" fill="#fff7d6"/>

      <text x="{ox}" y="{oy + 84}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.5" letter-spacing="0.9" fill="{t['ink_faint']}">KEPLER · J2000.0 · 24.58°N 73.71°E</text>
    </g>

    <!-- left identity block -->
    <g>
      <!-- Monogram mark -->
      <rect x="36" y="34" width="26" height="26" rx="7" fill="{t['cobalt_soft']}" stroke="{t['cobalt']}" stroke-width="1" stroke-opacity="0.45"/>
      <text x="49" y="51.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{t['cobalt']}">GP</text>

      <!-- live status dot + label -->
      <circle cx="78" cy="47" r="3.6" fill="{t['emerald']}">
        <animate attributeName="opacity" values="1;0.35;1" dur="2.6s" repeatCount="indefinite"/>
      </circle>
      <text x="89" y="50.5" font-family="{FONT_MONO}" font-size="10.2" font-weight="600" letter-spacing="1.0" fill="{t['ink_muted']}">UDAIPUR, INDIA  ·  B.TECH CSE '26  ·  OPEN SOURCE CONTRIBUTOR</text>

      <!-- Display name -->
      <text x="36" y="114" font-family="{FONT_DISPLAY}" font-size="48" font-weight="700" letter-spacing="-1.2" fill="{t['ink_nav']}">Garvit Pandia</text>

      <!-- Crisp positioning line -->
      <text x="36" y="148" font-family="{FONT_SANS}" font-size="16" font-weight="500" fill="{t['ink_secondary']}">Web developer crafting interactive 3D worlds, fast client sites,</text>
      <text x="36" y="172" font-family="{FONT_SANS}" font-size="16" font-weight="500" fill="{t['ink_secondary']}">and regression-tested fixes for open source software.</text>
    </g>

    <!-- recessed bottom telemetry strip -->
    <rect x="0" y="206" width="{w}" height="{h - 206}" fill="{t['bg_subtle']}"/>
    <line x1="0" y1="206" x2="{w}" y2="206" stroke="{t['border']}" stroke-width="1"/>
    {''.join(metric_cells)}
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="none" stroke="{t['border']}" stroke-width="1"/>"""
    return svg_wrap(w, h, "Garvit Pandia — Web Developer and Open Source Contributor", body)


# ──────────────────────────────────────────────────────────────────────────────
# FULL-BLEED MINIATURE POSTER ARTWORK FOR EACH PROJECT CARD (430 × 132 viewport)
# ──────────────────────────────────────────────────────────────────────────────

def poster_macos(t: dict[str, str], mode: str) -> str:
    return f"""
    <defs>
      <linearGradient id="bs-wall-{mode}" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="{t['os_bg1']}"/>
        <stop offset="52%" stop-color="{t['os_bg2']}"/>
        <stop offset="100%" stop-color="{t['os_bg3']}"/>
      </linearGradient>
    </defs>
    <rect x="0" y="0" width="430" height="136" fill="url(#bs-wall-{mode})"/>
    <!-- Big Sur ribbon waves -->
    <path d="M -10 105 C 90 40, 190 135, 300 62 C 360 22, 410 48, 445 28 L 445 142 L -10 142 Z" fill="#ffffff" opacity="0.11"/>
    <path d="M -10 120 C 110 72, 230 128, 360 80 C 400 65, 425 78, 445 68 L 445 142 L -10 142 Z" fill="#000000" opacity="0.18"/>
    <!-- Top menu bar -->
    <rect x="0" y="0" width="430" height="16" fill="#000000" opacity="0.34"/>
    <circle cx="14" cy="8" r="3" fill="#ffffff" opacity="0.9"/>
    <text x="26" y="11" font-family="{FONT_SANS}" font-size="7.5" font-weight="700" fill="#ffffff">Finder</text>
    <text x="58" y="11" font-family="{FONT_SANS}" font-size="7.2" fill="#ffffff" opacity="0.8">File   Edit   View</text>
    <text x="416" y="11" text-anchor="end" font-family="{FONT_MONO}" font-size="7" fill="#ffffff" opacity="0.85">23:55</text>

    <!-- Rear Finder window -->
    <rect x="44" y="26" width="212" height="86" rx="7" fill="{t['win_bg']}" fill-opacity="0.96" stroke="#ffffff" stroke-opacity="0.25" stroke-width="0.8"/>
    <rect x="44" y="26" width="212" height="18" rx="7" fill="{t['win_bar']}"/>
    <rect x="44" y="36" width="212" height="8" fill="{t['win_bar']}"/>
    <circle cx="55" cy="35" r="2.7" fill="#ff5f56"/>
    <circle cx="64" cy="35" r="2.7" fill="#ffbd2e"/>
    <circle cx="73" cy="35" r="2.7" fill="#27c93f"/>
    <text x="150" y="38" text-anchor="middle" font-family="{FONT_SANS}" font-size="7.5" font-weight="600" fill="{t['win_ink']}">Applications</text>
    <rect x="44" y="44" width="52" height="68" fill="{t['win_side']}"/>
    <line x1="96" y1="44" x2="96" y2="112" stroke="{t['border']}" stroke-width="0.8"/>
    <rect x="51" y="53" width="38" height="5" rx="2" fill="{t['cobalt']}" opacity="0.28"/>
    <rect x="51" y="64" width="30" height="4" rx="2" fill="{t['win_muted']}" opacity="0.35"/>
    <rect x="51" y="73" width="34" height="4" rx="2" fill="{t['win_muted']}" opacity="0.35"/>
    <rect x="51" y="82" width="28" height="4" rx="2" fill="{t['win_muted']}" opacity="0.35"/>
    <!-- mini file icons -->
    <rect x="110" y="54" width="22" height="18" rx="4" fill="#3b82f6" opacity="0.85"/>
    <rect x="144" y="54" width="22" height="18" rx="4" fill="#10b981" opacity="0.85"/>
    <rect x="178" y="54" width="22" height="18" rx="4" fill="#f59e0b" opacity="0.85"/>
    <rect x="212" y="54" width="22" height="18" rx="4" fill="#8b5cf6" opacity="0.85"/>
    <rect x="110" y="82" width="22" height="18" rx="4" fill="#ec4899" opacity="0.75"/>
    <rect x="144" y="82" width="22" height="18" rx="4" fill="#06b6d4" opacity="0.8"/>

    <!-- Foreground Terminal window -->
    <rect x="188" y="42" width="198" height="72" rx="7" fill="{t['term_bg']}" stroke="#ffffff" stroke-opacity="0.22" stroke-width="0.9"/>
    <rect x="188" y="42" width="198" height="16" rx="7" fill="#1e293b"/>
    <rect x="188" y="50" width="198" height="8" fill="#1e293b"/>
    <circle cx="198" cy="50" r="2.4" fill="#ff5f56"/>
    <circle cx="206" cy="50" r="2.4" fill="#ffbd2e"/>
    <circle cx="214" cy="50" r="2.4" fill="#27c93f"/>
    <text x="287" y="53" text-anchor="middle" font-family="{FONT_MONO}" font-size="6.8" fill="#94a3b8">garvit — zsh</text>
    <text x="199" y="72" font-family="{FONT_MONO}" font-size="8.2" fill="#38bdf8">~/mac-os</text>
    <text x="242" y="72" font-family="{FONT_MONO}" font-size="8.2" fill="#e2e8f0"> % npm test</text>
    <text x="199" y="87" font-family="{FONT_MONO}" font-size="8" fill="#4ade80">✓ 184 unit tests passed</text>
    <text x="199" y="101" font-family="{FONT_MONO}" font-size="8" fill="#94a3b8">11 apps · virtual FS ready</text>
    <rect x="331" y="93.5" width="5" height="8.5" fill="#4ade80">
      <animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/>
    </rect>

    <!-- Floating translucent Dock -->
    <rect x="128" y="119" width="174" height="13" rx="6" fill="#ffffff" opacity="0.22" stroke="#ffffff" stroke-opacity="0.3" stroke-width="0.7"/>
    <circle cx="144" cy="125.5" r="3.8" fill="#3b82f6"/>
    <circle cx="160" cy="125.5" r="3.8" fill="#10b981"/>
    <circle cx="176" cy="125.5" r="3.8" fill="#f59e0b"/>
    <circle cx="192" cy="125.5" r="3.8" fill="#e2e8f0"/>
    <circle cx="208" cy="125.5" r="3.8" fill="#ec4899"/>
    <circle cx="224" cy="125.5" r="3.8" fill="#06b6d4"/>
    <circle cx="240" cy="125.5" r="3.8" fill="#a855f7"/>
    <circle cx="256" cy="125.5" r="3.8" fill="#f97316"/>
    <line x1="268" y1="121.5" x2="268" y2="129.5" stroke="#ffffff" stroke-opacity="0.4" stroke-width="0.8"/>
    <circle cx="282" cy="125.5" r="3.6" fill="#94a3b8"/>"""


def poster_solar(t: dict[str, str], mode: str) -> str:
    cx, cy = 215, 70
    stars = [
        (26, 22, 1.1, 0.8), (54, 48, 0.9, 0.5), (82, 16, 1.4, 0.9), (112, 92, 0.8, 0.55),
        (138, 30, 1.0, 0.65), (38, 108, 1.2, 0.7), (76, 118, 0.9, 0.6), (170, 18, 1.1, 0.55),
        (268, 22, 1.3, 0.85), (306, 40, 0.9, 0.6), (344, 18, 1.2, 0.75), (382, 34, 1.5, 0.9),
        (408, 72, 0.9, 0.55), (392, 112, 1.2, 0.75), (346, 102, 1.0, 0.65), (298, 120, 1.1, 0.7),
        (246, 118, 0.8, 0.5), (156, 118, 1.1, 0.75), (18, 74, 1.0, 0.6), (366, 60, 0.8, 0.5),
        (102, 62, 0.9, 0.45), (322, 76, 0.9, 0.55), (192, 106, 0.7, 0.45), (262, 38, 0.8, 0.5),
    ]
    star_svg = "\n".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e2e8f0" opacity="{o}"/>'
        for x, y, r, o in stars
    )
    return f"""
    <defs>
      <linearGradient id="sp-bg-{mode}" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="{t['space_bg1']}"/>
        <stop offset="100%" stop-color="{t['space_bg2']}"/>
      </linearGradient>
      <radialGradient id="sp-sun-{mode}" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stop-color="#fff7d6" stop-opacity="1"/>
        <stop offset="28%" stop-color="#fbbf24" stop-opacity="0.85"/>
        <stop offset="65%" stop-color="#f59e0b" stop-opacity="0.22"/>
        <stop offset="100%" stop-color="#f59e0b" stop-opacity="0"/>
      </radialGradient>
      <path id="so1-{mode}" d="M {cx - 56},{cy} A 56,16 0 1,0 {cx + 56},{cy} A 56,16 0 1,0 {cx - 56},{cy}"/>
      <path id="so2-{mode}" d="M {cx - 98},{cy} A 98,28 0 1,0 {cx + 98},{cy} A 98,28 0 1,0 {cx - 98},{cy}"/>
      <path id="so3-{mode}" d="M {cx - 146},{cy} A 146,40 0 1,0 {cx + 146},{cy} A 146,40 0 1,0 {cx - 146},{cy}"/>
    </defs>
    <rect x="0" y="0" width="430" height="136" fill="url(#sp-bg-{mode})"/>
    {star_svg}
    <!-- subtle asteroid belt ring -->
    <ellipse cx="{cx}" cy="{cy}" rx="122" ry="34" transform="rotate(-9 {cx} {cy})" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="1.4 6.5" opacity="0.32"/>

    <!-- Orbit 3: Saturn-like ringed planet -->
    <g transform="rotate(-9 {cx} {cy})">
      <ellipse cx="{cx}" cy="{cy}" rx="146" ry="40" fill="none" stroke="#64748b" stroke-width="0.9" opacity="0.5"/>
      <g>
        <ellipse rx="11" ry="3.2" fill="none" stroke="#fcd34d" stroke-width="1.3" opacity="0.7" transform="rotate(-18)"/>
        <circle r="5.2" fill="#e5c07b"/>
        <animateMotion dur="26s" repeatCount="indefinite" begin="-4s">
          <mpath href="#so3-{mode}"/>
        </animateMotion>
      </g>
    </g>

    <!-- Orbit 2: Earth-blue planet -->
    <g transform="rotate(-9 {cx} {cy})">
      <ellipse cx="{cx}" cy="{cy}" rx="98" ry="28" fill="none" stroke="#60a5fa" stroke-width="1" opacity="0.45"/>
      <g>
        <circle r="6.5" fill="#38bdf8" opacity="0.22"/>
        <circle r="4.0" fill="#38bdf8"/>
        <animateMotion dur="16s" repeatCount="indefinite" begin="-11s">
          <mpath href="#so2-{mode}"/>
        </animateMotion>
      </g>
    </g>

    <!-- Orbit 1: Inner emerald/teal rocky world -->
    <g transform="rotate(-9 {cx} {cy})">
      <ellipse cx="{cx}" cy="{cy}" rx="56" ry="16" fill="none" stroke="#34d399" stroke-width="0.95" opacity="0.45"/>
      <circle r="3.0" fill="#34d399">
        <animateMotion dur="10s" repeatCount="indefinite" begin="-2s">
          <mpath href="#so1-{mode}"/>
        </animateMotion>
      </circle>
    </g>

    <!-- Sun -->
    <circle cx="{cx}" cy="{cy}" r="30" fill="url(#sp-sun-{mode})">
      <animate attributeName="r" values="28;34;28" dur="4s" repeatCount="indefinite"/>
    </circle>
    <circle cx="{cx}" cy="{cy}" r="10.5" fill="#fbbf24"/>
    <circle cx="{cx}" cy="{cy}" r="6.2" fill="#fef3c7"/>

    <!-- Minimal HUD telemetry badges -->
    <text x="16" y="21" font-family="{FONT_MONO}" font-size="7.5" letter-spacing="0.8" fill="#93c5fd" opacity="0.85">JPL · KEPLER SOLVER</text>
    <text x="414" y="124" text-anchor="end" font-family="{FONT_MONO}" font-size="7.5" letter-spacing="0.7" fill="#cbd5e1" opacity="0.75">8,900+ STARS · KTX2</text>"""


def poster_cube(t: dict[str, str], mode: str) -> str:
    cx, cy = 215, 63
    dx, dy, vh = 14.2, 7.9, 14.4

    def iso(u: float, v: float, z: float) -> str:
        return f"{cx + (u - v) * dx:.1f},{cy + (u + v) * dy - z * vh:.1f}"

    # Studio Rubik's colors (refined saturation so they look gorgeous in light & dark)
    W, Y, B, G, R, O = "#f8fafc", "#fbbf24", "#2563eb", "#10b981", "#ef4444", "#f97316"
    top_c = [W, Y, W, B, W, W, W, O, G]
    left_c = [B, R, B, B, B, Y, W, B, B]
    right_c = [G, G, O, G, G, W, Y, G, R]
    edge = "#0f172a"

    faces = []
    # Top face (z=3)
    k = 0
    for u in range(3):
        for v in range(3):
            pts = " ".join([iso(u, v, 3), iso(u + 1, v, 3), iso(u + 1, v + 1, 3), iso(u, v + 1, 3)])
            faces.append(f'<polygon points="{pts}" fill="{top_c[k]}" stroke="{edge}" stroke-width="1.35" stroke-linejoin="round"/>')
            k += 1
    # Left face (v=3)
    k = 0
    for u in range(3):
        for z in range(3):
            pts = " ".join([iso(u, 3, z), iso(u + 1, 3, z), iso(u + 1, 3, z + 1), iso(u, 3, z + 1)])
            faces.append(f'<polygon points="{pts}" fill="{left_c[k]}" stroke="{edge}" stroke-width="1.35" stroke-linejoin="round"/>')
            k += 1
    # Right face (u=3)
    k = 0
    for v in range(3):
        for z in range(3):
            pts = " ".join([iso(3, v, z), iso(3, v + 1, z), iso(3, v + 1, z + 1), iso(3, v, z + 1)])
            faces.append(f'<polygon points="{pts}" fill="{right_c[k]}" stroke="{edge}" stroke-width="1.35" stroke-linejoin="round"/>')
            k += 1

    return f"""
    <defs>
      <radialGradient id="cb-glow-{mode}" cx="50%" cy="55%" r="55%">
        <stop offset="0%" stop-color="{t['cobalt']}" stop-opacity="{'0.16' if mode == 'light' else '0.28'}"/>
        <stop offset="100%" stop-color="{t['cube_stage']}" stop-opacity="0"/>
      </radialGradient>
    </defs>
    <rect x="0" y="0" width="430" height="136" fill="{t['cube_stage']}"/>
    <circle cx="{cx}" cy="68" r="110" fill="url(#cb-glow-{mode})"/>
    <!-- floor shadow -->
    <ellipse cx="{cx}" cy="122" rx="48" ry="6.5" fill="#000000" opacity="{'0.11' if mode == 'light' else '0.45'}"/>
    <!-- subtle motion arcs showing face turns -->
    <path d="M 148 48 C 134 62, 138 84, 156 94" fill="none" stroke="{t['cobalt']}" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.6"/>
    <path d="M 282 48 C 296 62, 292 84, 274 94" fill="none" stroke="{t['emerald']}" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.6"/>
    <!-- floating cube with gentle vertical hover (entire cube + shadow stay cleanly inside y=10..128) -->
    <g transform="translate(0, 3)">
      <animateTransform attributeName="transform" type="translate" values="0,3; 0,-1; 0,3" dur="4.6s" repeatCount="indefinite"/>
      {''.join(faces)}
    </g>
    <!-- move notation badges -->
    <text x="20" y="23" font-family="{FONT_MONO}" font-size="8" font-weight="600" letter-spacing="0.8" fill="{t['ink_muted']}">EXACT INTEGER STATE</text>
    <text x="410" y="124" text-anchor="end" font-family="{FONT_MONO}" font-size="8.5" font-weight="700" letter-spacing="0.8" fill="{t['emerald']}">R · U · R' · U'</text>"""


def poster_spacetyper(t: dict[str, str], mode: str) -> str:
    # Perspective horizon grid + falling words + lock-on laser + mechanical keys
    grid_lines = []
    for i in range(9):
        bx = -30 + i * 62
        grid_lines.append(f'<line x1="{bx}" y1="136" x2="{215 + (bx - 215) * 0.25:.0f}" y2="78" stroke="#38bdf8" stroke-width="0.6" opacity="0.22"/>')
    for y in (88, 100, 114, 128):
        grid_lines.append(f'<line x1="0" y1="{y}" x2="430" y2="{y}" stroke="#38bdf8" stroke-width="0.6" opacity="0.18"/>')

    keys = [("T", 156, "#38bdf8"), ("Y", 188, "#64748b"), ("P", 220, "#34d399"), ("E", 252, "#64748b")]
    keys_svg = "\n".join(
        f'<rect x="{x}" y="101" width="24" height="22" rx="4" fill="#0f172a" stroke="{c}" stroke-width="1.2"/>'
        f'<text x="{x + 12}" y="116" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{c}">{ch}</text>'
        for ch, x, c in keys
    )
    return f"""
    <defs>
      <linearGradient id="st-bg-{mode}" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#060b16"/>
        <stop offset="100%" stop-color="#111b33"/>
      </linearGradient>
    </defs>
    <rect x="0" y="0" width="430" height="136" fill="url(#st-bg-{mode})"/>
    <!-- perspective floor -->
    {''.join(grid_lines)}
    <!-- lock-on sightline -->
    <line x1="215" y1="101" x2="152" y2="50" stroke="#fbbf24" stroke-width="1.1" stroke-dasharray="3 3" opacity="0.8"/>

    <!-- drifting word targets -->
    <g>
      <animateTransform attributeName="transform" type="translate" values="0,0; 0,7; 0,0" dur="4.2s" repeatCount="indefinite"/>
      <rect x="116" y="34" width="72" height="22" rx="5" fill="#172554" stroke="#fbbf24" stroke-width="1.2"/>
      <text x="152" y="49" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="#fde68a">ORBIT</text>
    </g>
    <g>
      <animateTransform attributeName="transform" type="translate" values="0,4; 0,-3; 0,4" dur="5.0s" repeatCount="indefinite"/>
      <rect x="268" y="24" width="66" height="20" rx="5" fill="#0f2922" stroke="#34d399" stroke-width="1"/>
      <text x="301" y="37.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="700" letter-spacing="1.1" fill="#6ee7b7">ASYNC</text>
    </g>
    <g>
      <animateTransform attributeName="transform" type="translate" values="0,-2; 0,5; 0,-2" dur="3.8s" repeatCount="indefinite"/>
      <rect x="40" y="56" width="58" height="19" rx="5" fill="#1e293b" stroke="#60a5fa" stroke-width="0.9"/>
      <text x="69" y="69" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.5" font-weight="700" letter-spacing="1" fill="#93c5fd">VEC3</text>
    </g>
    <g>
      <rect x="330" y="60" width="64" height="19" rx="5" fill="#1e293b" stroke="#94a3b8" stroke-width="0.8" opacity="0.85"/>
      <text x="362" y="73" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.5" font-weight="700" letter-spacing="1" fill="#cbd5e1">FRAME</text>
    </g>

    <!-- bottom mechanical keycaps -->
    {keys_svg}
    <text x="16" y="21" font-family="{FONT_MONO}" font-size="7.5" letter-spacing="0.8" fill="#fbbf24" opacity="0.85">CANVAS · WEBGL</text>
    <text x="414" y="21" text-anchor="end" font-family="{FONT_MONO}" font-size="7.5" letter-spacing="0.8" fill="#94a3b8">WPM SIMULATED</text>"""


def poster_portfolio(t: dict[str, str], mode: str) -> str:
    return f"""
    <rect x="0" y="0" width="430" height="136" fill="{t['stage_bg']}"/>
    <!-- subtle drafting dot matrix -->
    <pattern id="pf-dots-{mode}" width="18" height="18" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="0.9" fill="{t['border_strong']}" opacity="0.55"/>
    </pattern>
    <rect x="0" y="0" width="430" height="136" fill="url(#pf-dots-{mode})"/>

    <!-- Left tilted client frame: dark finance -->
    <g transform="translate(22, 34) rotate(-4)">
      <rect x="0" y="0" width="136" height="86" rx="6" fill="#0f172a" stroke="#334155" stroke-width="1"/>
      <line x1="0" y1="15" x2="136" y2="15" stroke="#334155" stroke-width="0.8"/>
      <circle cx="9" cy="7.5" r="2" fill="#475569"/>
      <circle cx="16" cy="7.5" r="2" fill="#475569"/>
      <rect x="12" y="25" width="60" height="6" rx="2" fill="#38bdf8"/>
      <rect x="12" y="36" width="90" height="4" rx="2" fill="#64748b"/>
      <rect x="12" y="50" width="52" height="24" rx="3" fill="#1e293b"/>
      <rect x="70" y="50" width="54" height="24" rx="3" fill="#1e293b"/>
      <path d="M 18 68 L 30 62 L 42 64 L 56 54" fill="none" stroke="#34d399" stroke-width="1.5"/>
    </g>

    <!-- Right tilted client frame: emerald logistics -->
    <g transform="translate(274, 30) rotate(4)">
      <rect x="0" y="0" width="136" height="86" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1"/>
      <line x1="0" y1="15" x2="136" y2="15" stroke="#e2e8f0" stroke-width="0.8"/>
      <circle cx="9" cy="7.5" r="2" fill="#94a3b8"/>
      <circle cx="16" cy="7.5" r="2" fill="#94a3b8"/>
      <rect x="12" y="25" width="112" height="22" rx="3" fill="#dcfce7"/>
      <rect x="18" y="32" width="56" height="4" rx="2" fill="#0b6e4f"/>
      <rect x="12" y="54" width="34" height="20" rx="3" fill="#e2e8f0"/>
      <rect x="51" y="54" width="34" height="20" rx="3" fill="#e2e8f0"/>
      <rect x="90" y="54" width="34" height="20" rx="3" fill="#e2e8f0"/>
    </g>

    <!-- Center hero showcase frame -->
    <g transform="translate(128, 18)">
      <rect x="0" y="3" width="174" height="106" rx="8" fill="#000000" opacity="{'0.10' if mode == 'light' else '0.45'}"/>
      <rect x="0" y="0" width="174" height="104" rx="8" fill="{t['win_bg']}" stroke="{t['cobalt']}" stroke-width="1.2"/>
      <line x1="0" y1="18" x2="174" y2="18" stroke="{t['border']}" stroke-width="0.9"/>
      <circle cx="11" cy="9" r="2.5" fill="#f87171"/>
      <circle cx="20" cy="9" r="2.5" fill="#fbbf24"/>
      <circle cx="29" cy="9" r="2.5" fill="#34d399"/>
      <rect x="44" y="5.5" width="112" height="7" rx="3" fill="{t['bg_chip']}"/>
      <!-- inside layout -->
      <rect x="14" y="28" width="90" height="8" rx="2" fill="{t['ink_nav']}" opacity="0.88"/>
      <rect x="14" y="42" width="120" height="4.5" rx="2" fill="{t['border_strong']}"/>
      <rect x="14" y="50" width="88" height="4.5" rx="2" fill="{t['border']}"/>
      <rect x="14" y="64" width="44" height="28" rx="4" fill="{t['cobalt_soft']}" stroke="{t['cobalt']}" stroke-width="0.8" stroke-opacity="0.5"/>
      <rect x="65" y="64" width="44" height="28" rx="4" fill="{t['emerald_soft']}" stroke="{t['emerald']}" stroke-width="0.8" stroke-opacity="0.5"/>
      <rect x="116" y="64" width="44" height="28" rx="4" fill="{t['amber_soft']}" stroke="{t['amber']}" stroke-width="0.8" stroke-opacity="0.45"/>
    </g>

    <!-- floating badge -->
    <rect x="16" y="14" width="98" height="17" rx="8.5" fill="{t['bg_card']}" stroke="{t['border']}" stroke-width="0.9"/>
    <circle cx="26" cy="22.5" r="2.6" fill="{t['emerald']}"/>
    <text x="34" y="25.5" font-family="{FONT_MONO}" font-size="7.5" font-weight="700" fill="{t['ink_secondary']}">8 LIVE · 19 DEMO</text>"""


def poster_oss(t: dict[str, str], mode: str) -> str:
    # Animated git merge constellation feeding into emerald main spine
    return f"""
    <defs>
      <pattern id="og-{mode}" width="22" height="22" patternUnits="userSpaceOnUse">
        <path d="M 22 0 L 0 0 0 22" fill="none" stroke="{t['grid']}" stroke-width="0.8"/>
      </pattern>
      <path id="gb1-{mode}" d="M 38 78 C 80 78, 92 34, 152 34 L 222 34 C 266 34, 282 78, 314 78"/>
      <path id="gb2-{mode}" d="M 76 78 C 110 78, 120 112, 168 112 L 246 112 C 282 112, 294 78, 328 78"/>
      <path id="gb3-{mode}" d="M 118 78 C 148 78, 160 54, 198 54 L 260 54 C 288 54, 300 78, 342 78"/>
    </defs>
    <rect x="0" y="0" width="430" height="136" fill="{t['bg_subtle']}"/>
    <rect x="0" y="0" width="430" height="136" fill="url(#og-{mode})"/>

    <!-- main branch spine -->
    <line x1="20" y1="78" x2="404" y2="78" stroke="{t['emerald']}" stroke-width="2.4"/>

    <!-- curved feature branches -->
    <use href="#gb1-{mode}" fill="none" stroke="{t['cobalt']}" stroke-width="1.6" opacity="0.8"/>
    <use href="#gb2-{mode}" fill="none" stroke="{t['emerald']}" stroke-width="1.5" opacity="0.7"/>
    <use href="#gb3-{mode}" fill="none" stroke="{t['amber']}" stroke-width="1.4" opacity="0.75"/>

    <!-- animated traveling merge pulses -->
    <circle r="3.8" fill="{t['cobalt']}">
      <animateMotion dur="4.2s" repeatCount="indefinite" begin="0s">
        <mpath href="#gb1-{mode}"/>
      </animateMotion>
    </circle>
    <circle r="3.5" fill="{t['emerald']}">
      <animateMotion dur="4.8s" repeatCount="indefinite" begin="-1.6s">
        <mpath href="#gb2-{mode}"/>
      </animateMotion>
    </circle>
    <circle r="3.2" fill="{t['amber']}">
      <animateMotion dur="3.9s" repeatCount="indefinite" begin="-2.4s">
        <mpath href="#gb3-{mode}"/>
      </animateMotion>
    </circle>

    <!-- commit nodes -->
    <circle cx="38" cy="78" r="4.5" fill="{t['bg_card']}" stroke="{t['emerald']}" stroke-width="2"/>
    <circle cx="152" cy="34" r="3.8" fill="{t['cobalt']}"/>
    <circle cx="222" cy="34" r="3.8" fill="{t['cobalt']}"/>
    <circle cx="168" cy="112" r="3.6" fill="{t['emerald']}"/>
    <circle cx="246" cy="112" r="3.6" fill="{t['emerald']}"/>
    <circle cx="198" cy="54" r="3.4" fill="{t['amber']}"/>
    <circle cx="314" cy="78" r="4.8" fill="{t['emerald']}"/>
    <circle cx="342" cy="78" r="4.8" fill="{t['emerald']}"/>
    <circle cx="386" cy="78" r="5.5" fill="{t['emerald']}">
      <animate attributeName="r" values="4.8;6.4;4.8" dur="2.5s" repeatCount="indefinite"/>
    </circle>

    <!-- crisp metro-map repo labels with opaque pill backing -->
    <rect x="137" y="15" width="100" height="14" rx="3" fill="{t['bg_card']}" stroke="{t['border']}" stroke-width="0.7"/>
    <text x="187" y="25" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.6" font-weight="700" fill="{t['cobalt']}">SVG-Edit · 15 PRs</text>

    <rect x="172" y="47" width="114" height="13" rx="3" fill="{t['bg_card']}" stroke="{t['border']}" stroke-width="0.7"/>
    <text x="229" y="56.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.2" font-weight="600" fill="{t['amber']}">frp · svelte · black</text>

    <rect x="138" y="114" width="138" height="14" rx="3" fill="{t['bg_card']}" stroke="{t['border']}" stroke-width="0.7"/>
    <text x="207" y="124" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.6" font-weight="700" fill="{t['emerald']}">docx · 10 · Babylon.js · 8</text>

    <text x="18" y="21" font-family="{FONT_MONO}" font-size="7.5" font-weight="700" letter-spacing="0.8" fill="{t['ink_muted']}">MAIN · 107 MERGED</text>"""


POSTERS = {
    "macos": poster_macos,
    "solar": poster_solar,
    "cube": poster_cube,
    "spacetyper": poster_spacetyper,
    "portfolio": poster_portfolio,
    "oss": poster_oss,
}


def render_project_card(card: dict, t: dict[str, str], mode: str) -> str:
    w, h = 430, 266
    pills = []
    px = 22
    for tag in card["tags"]:
        tw = max(46, len(tag) * 6.3 + 16)
        pills.append(
            f'<rect x="{px}" y="228" width="{tw:.0f}" height="21" rx="5" '
            f'fill="{t["bg_chip"]}" stroke="{t["border"]}" stroke-width="0.9"/>'
            f'<text x="{px + tw / 2:.1f}" y="242" text-anchor="middle" '
            f'font-family="{FONT_MONO}" font-size="9.5" font-weight="500" '
            f'fill="{t["ink_secondary"]}">{escape(tag)}</text>'
        )
        px += tw + 6

    poster_svg = POSTERS[card["id"]](t, mode)
    body = f"""  <defs>
    <clipPath id="cc-{card['id']}-{mode}">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14"/>
    </clipPath>
    <clipPath id="cp-{card['id']}-{mode}">
      <rect x="0" y="0" width="{w}" height="136"/>
    </clipPath>
  </defs>
  <g clip-path="url(#cc-{card['id']}-{mode})">
    <rect width="{w}" height="{h}" fill="{t['bg_card']}"/>

    <!-- Top visual scene poster (no left accent bar!) -->
    <g clip-path="url(#cp-{card['id']}-{mode})">
      {poster_svg}
    </g>
    <line x1="0" y1="136" x2="{w}" y2="136" stroke="{t['border']}" stroke-width="1"/>

    <!-- Bottom editorial card body -->
    <text x="22" y="159" font-family="{FONT_MONO}" font-size="9.2" font-weight="600" letter-spacing="0.9" fill="{t[card['accent']]}">{escape(card['eyebrow'])}</text>
    <text x="{w - 22}" y="159" text-anchor="end" font-family="{FONT_MONO}" font-size="9.2" fill="{t['ink_faint']}">↗ {escape(card['cta'])}</text>

    <text x="22" y="185" font-family="{FONT_DISPLAY}" font-size="22" font-weight="700" letter-spacing="-0.4" fill="{t['ink_nav']}">{card['title_svg']}</text>
    <text x="22" y="207" font-family="{FONT_SANS}" font-size="12.5" fill="{t['ink_secondary']}">{escape(card['line'])}</text>

    {''.join(pills)}
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="none" stroke="{t['border']}" stroke-width="1"/>"""
    return svg_wrap(w, h, f"{card['title']} — {card['line']}", body)


def render_experience(t: dict[str, str], mode: str) -> str:
    w, h = 880, 206
    roles = [
        {
            "period": "AUG 2026 – PRESENT",
            "live": True,
            "org": "Tecstox Securities",
            "domain": "tecstox.com",
            "role": "Full Stack Web Dev & SEO Intern",
            "bullets": [
                "PHP → static JS + Node.js build",
                "Searchable ~2,650 NSE directory",
                "20 investor guides & CI/CD deploys",
            ],
        },
        {
            "period": "DEC 2026 – PRESENT",
            "live": True,
            "org": "Dr. Sujay Gupta",
            "domain": "drsujayortho.com",
            "role": "Freelance Web Developer",
            "bullets": [
                "JS, Vite, GSAP & Hindi home page",
                "16 articles & 7 tools (3D knee)",
                "Serverless WhatsApp booking",
            ],
        },
        {
            "period": "JUN – OCT 2026",
            "live": False,
            "org": "Shivaay Logistics",
            "domain": "shivaaylogistics.in",
            "role": "Freelance Web Developer",
            "bullets": [
                "Next.js 16, React 19 & Tailwind",
                "Leaflet map & 12 customs files",
                "JSON-LD SEO & open source repo",
            ],
        },
    ]

    cols = []
    cw = w / 3
    for i, r in enumerate(roles):
        cx = i * cw
        tx = cx + 26
        if i > 0:
            cols.append(f'<line x1="{cx:.0f}" y1="44" x2="{cx:.0f}" y2="{h - 14}" stroke="{t["border"]}" stroke-width="1"/>')
        dot_color = t["emerald"] if r["live"] else t["cobalt"]
        pulse = (
            '<animate attributeName="opacity" values="1;0.35;1" dur="2.4s" repeatCount="indefinite"/>'
            if r["live"]
            else ""
        )
        cols.append(
            f'<circle cx="{tx + 3:.0f}" cy="66" r="3.4" fill="{dot_color}">{pulse}</circle>'
            f'<text x="{tx + 14:.0f}" y="69.5" font-family="{FONT_MONO}" font-size="9.2" font-weight="600" letter-spacing="0.8" fill="{dot_color}">{r["period"]}</text>'
            f'<text x="{tx:.0f}" y="97" font-family="{FONT_DISPLAY}" font-size="20" font-weight="700" letter-spacing="-0.3" fill="{t["ink_nav"]}">{escape(r["org"])}</text>'
            f'<text x="{tx:.0f}" y="114" font-family="{FONT_MONO}" font-size="9.5" fill="{t["cobalt"]}">{escape(r["domain"])}</text>'
            f'<text x="{tx:.0f}" y="131" font-family="{FONT_SANS}" font-size="11.2" font-weight="600" fill="{t["ink_secondary"]}">{escape(r["role"])}</text>'
        )
        for j, b in enumerate(r["bullets"]):
            cols.append(
                f'<text x="{tx:.0f}" y="{150 + j * 15}" font-family="{FONT_SANS}" font-size="11" fill="{t["ink_muted"]}">· {escape(b)}</text>'
            )

    body = f"""  <defs>
    <clipPath id="exp-clip-{mode}">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14"/>
    </clipPath>
  </defs>
  <g clip-path="url(#exp-clip-{mode})">
    <rect width="{w}" height="{h}" fill="{t['bg_card']}"/>
    <rect x="0" y="0" width="{w}" height="44" fill="{t['bg_subtle']}"/>
    <line x1="0" y1="44" x2="{w}" y2="44" stroke="{t['border']}" stroke-width="1"/>
    <text x="26" y="26" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="0.9" fill="{t['ink_nav']}">PRODUCTION EXPERIENCE &amp; CLIENT WORK</text>
    <text x="{w - 26}" y="26" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{t['ink_faint']}">3 live production websites</text>
    {''.join(cols)}
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="none" stroke="{t['border']}" stroke-width="1"/>"""
    return svg_wrap(w, h, "Experience and client work: Tecstox Securities, Dr. Sujay Gupta, Shivaay Logistics", body)


def render_oss_ledger(t: dict[str, str], mode: str) -> str:
    w, h = 880, 356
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
        ry = 80 + i * 24.5
        bw = (cnt / max_val) * bar_max_w
        fill = f"url(#bar-em-{mode})" if i < 4 else f"url(#bar-co-{mode})"
        rows_svg.append(
            f'<text x="{bar_x - 12}" y="{ry + 11}" text-anchor="end" '
            f'font-family="{FONT_MONO}" font-size="10.5" fill="{t["ink_secondary"]}">{escape(repo)}</text>'
            f'<rect x="{bar_x}" y="{ry + 2}" width="{bar_max_w}" height="10" rx="3" fill="{t["track"]}"/>'
            f'<rect x="{bar_x}" y="{ry + 2}" width="{bw:.1f}" height="10" rx="3" fill="{fill}"/>'
            f'<text x="{bar_x + bar_max_w + 10}" y="{ry + 11}" '
            f'font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t["ink"]}">{cnt}</text>'
            f'<text x="{bar_x + bar_max_w + 34}" y="{ry + 11}" '
            f'font-family="{FONT_MONO}" font-size="9.5" fill="{t["ink_faint"]}">{escape(stars)}</text>'
        )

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
    for i, (repo, stars, cnt) in enumerate(notable):
        ny = 90 + i * 19.6
        if i > 0:
            notable_svg.append(
                f'<line x1="{nx}" y1="{ny - 12.4}" x2="{w - 28}" y2="{ny - 12.4}" stroke="{t["grid"]}" stroke-width="0.7"/>'
            )
        notable_svg.append(
            f'<circle cx="{nx + 4}" cy="{ny - 3.5}" r="2.4" fill="{t["emerald"]}"/>'
            f'<text x="{nx + 15}" y="{ny}" font-family="{FONT_MONO}" font-size="10.2" fill="{t["ink_secondary"]}">{escape(repo)}</text>'
            f'<text x="{w - 68}" y="{ny}" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{t["ink_muted"]}">{escape(stars)}</text>'
            f'<rect x="{w - 58}" y="{ny - 10}" width="30" height="13" rx="3" fill="{t["emerald_soft"]}"/>'
            f'<text x="{w - 43}" y="{ny - 0.5}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" fill="{t["emerald"]}">{cnt} PR</text>'
        )

    body = f"""  <defs>
    <linearGradient id="bar-em-{mode}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['emerald_bar']}"/>
      <stop offset="100%" stop-color="{t['emerald_bar_end']}"/>
    </linearGradient>
    <linearGradient id="bar-co-{mode}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['cobalt_bar']}"/>
      <stop offset="100%" stop-color="{t['cobalt_bar_end']}"/>
    </linearGradient>
    <clipPath id="oss-clip-{mode}">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14"/>
    </clipPath>
  </defs>
  <g clip-path="url(#oss-clip-{mode})">
    <rect width="{w}" height="{h}" fill="{t['bg_card']}"/>
    <rect x="0" y="0" width="{w}" height="48" fill="{t['bg_subtle']}"/>
    <line x1="0" y1="48" x2="{w}" y2="48" stroke="{t['border']}" stroke-width="1"/>
    <circle cx="28" cy="24" r="3.8" fill="{t['emerald']}">
      <animate attributeName="opacity" values="1;0.4;1" dur="2.6s" repeatCount="indefinite"/>
    </circle>
    <text x="41" y="28" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="0.8" fill="{t['ink_nav']}">OPEN SOURCE CONTRIBUTION LEDGER</text>
    <text x="{w - 26}" y="28" text-anchor="end" font-family="{FONT_MONO}" font-size="10" fill="{t['ink_muted']}">107 retained merges · 38 repos · 1,084,894 ★ combined</text>

    <text x="26" y="68" font-family="{FONT_MONO}" font-size="9.4" font-weight="600" letter-spacing="0.7" fill="{t['ink_faint']}">TOP REPOSITORIES BY RETAINED MERGED PRS</text>
    {''.join(rows_svg)}

    <line x1="534" y1="60" x2="534" y2="306" stroke="{t['border']}" stroke-width="1"/>

    <text x="{nx}" y="68" font-family="{FONT_MONO}" font-size="9.4" font-weight="600" letter-spacing="0.7" fill="{t['ink_faint']}">HIGH-STAR UPSTREAM PROJECTS</text>
    {''.join(notable_svg)}

    <line x1="0" y1="316" x2="{w}" y2="316" stroke="{t['border']}" stroke-width="1"/>
    <rect x="0" y="317" width="{w}" height="{h - 317}" fill="{t['bg_subtle']}"/>
    <text x="26" y="340" font-family="{FONT_MONO}" font-size="9.5" fill="{t['ink_muted']}">Snapshot: Dec 30, 2026 · 108 merged total (1 reverted same day: usememos/memos #6880) · Open &amp; closed PRs excluded.</text>
    <text x="{w - 26}" y="340" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" fill="{t['emerald']}">Contributor</text>
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="none" stroke="{t['border']}" stroke-width="1"/>"""
    return svg_wrap(w, h, "Open source contribution ledger: 107 retained merged PRs across 38 repositories", body)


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
                f'<line x1="{cx}" y1="44" x2="{cx}" y2="{h - 16}" stroke="{t["border"]}" stroke-width="1"/>'
            )
        tx = cx + 26
        col_svgs.append(
            f'<circle cx="{tx + 3}" cy="71" r="2.8" fill="{accent}"/>'
            f'<text x="{tx + 12}" y="74.5" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" '
            f'letter-spacing="0.8" fill="{t["ink_muted"]}">{escape(label)}</text>'
        )
        for j, ln in enumerate(lines):
            col_svgs.append(
                f'<text x="{tx}" y="{99 + j * 18}" font-family="{FONT_SANS}" font-size="12" '
                f'font-weight="500" fill="{t["ink_secondary"]}">{escape(ln)}</text>'
            )

    body = f"""  <defs>
    <clipPath id="stack-clip-{mode}">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14"/>
    </clipPath>
  </defs>
  <g clip-path="url(#stack-clip-{mode})">
    <rect width="{w}" height="{h}" fill="{t['bg_card']}"/>
    <rect x="0" y="0" width="{w}" height="44" fill="{t['bg_subtle']}"/>
    <line x1="0" y1="44" x2="{w}" y2="44" stroke="{t['border']}" stroke-width="1"/>
    <text x="26" y="26" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="0.9" fill="{t['ink_nav']}">TECHNICAL STACK</text>
    <text x="{w - 26}" y="26" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{t['ink_faint']}">B.Tech CSE · Lovely Professional University (2022–2026) · CGPA 7.79</text>
    {''.join(col_svgs)}
  </g>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="none" stroke="{t['border']}" stroke-width="1"/>"""
    return svg_wrap(w, h, "Technical stack: Languages, Front end, Back end and data, SEO and tooling", body)


CARDS = [
    {
        "id": "macos",
        "eyebrow": "BROWSER OS · 11 APPS",
        "cta": "LIVE · SOURCE",
        "title": "macOS Big Sur",
        "title_svg": "macOS Big Sur",
        "line": "Reducer window manager, Finder, virtual FS Terminal.",
        "tags": ["React 19", "TypeScript", "184 tests"],
        "accent": "emerald",
    },
    {
        "id": "solar",
        "eyebrow": "WEBGL · ASTRONOMY",
        "cta": "LIVE · SOURCE",
        "title": "Solar System Model",
        "title_svg": "Solar System Model",
        "line": "JPL Keplerian orbits, ~8,900 stars & asteroid belts.",
        "tags": ["Three.js", "TypeScript", "KTX2"],
        "accent": "cobalt",
    },
    {
        "id": "cube",
        "eyebrow": "WEBGL · 3D SOLVER",
        "cta": "LIVE · SOURCE",
        "title": "Cube³",
        "title_svg": 'Cube<tspan font-size="13" dy="-7">3</tspan>',
        "line": "Exact integer 3×3 state, drag slices & optimal solver.",
        "tags": ["React", "Three.js", "TypeScript"],
        "accent": "emerald",
    },
    {
        "id": "spacetyper",
        "eyebrow": "ARCADE · GAMEPLAY",
        "cta": "LIVE DEMO",
        "title": "Space Typer",
        "title_svg": "Space Typer",
        "line": "Typing arcade tuned with simulated-typist difficulty.",
        "tags": ["TypeScript", "Canvas", "Playwright"],
        "accent": "amber",
    },
    {
        "id": "portfolio",
        "eyebrow": "PORTFOLIO · 27 BUILDS",
        "cta": "LIVE GALLERY",
        "title": "Website Portfolio",
        "title_svg": "Website Portfolio",
        "line": "8 live client sites and 19 demos in a filterable gallery.",
        "tags": ["HTML", "CSS", "JavaScript"],
        "accent": "cobalt",
    },
    {
        "id": "oss",
        "eyebrow": "OPEN SOURCE · 38 REPOS",
        "cta": "LEDGER",
        "title": "Contribution Ledger",
        "title_svg": "Contribution Ledger",
        "line": "Searchable index of 107 retained merged PRs & tests.",
        "tags": ["107 merged", "1.08M★ reach"],
        "accent": "emerald",
    },
]


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    # Remove any stale svgs
    written = 0
    for mode, theme in THEMES.items():
        (ASSETS / f"hero-{mode}.svg").write_text(render_hero(theme, mode), encoding="utf-8")
        (ASSETS / f"experience-{mode}.svg").write_text(render_experience(theme, mode), encoding="utf-8")
        (ASSETS / f"oss-ledger-{mode}.svg").write_text(render_oss_ledger(theme, mode), encoding="utf-8")
        (ASSETS / f"stack-{mode}.svg").write_text(render_stack(theme, mode), encoding="utf-8")
        written += 4
        for card in CARDS:
            (ASSETS / f"card-{card['id']}-{mode}.svg").write_text(
                render_project_card(card, theme, mode), encoding="utf-8"
            )
            written += 1
    print(f"Generated {written} SVG files in {ASSETS}")


if __name__ == "__main__":
    main()
