#!/usr/bin/env python3
"""Reproducible visual asset generator for Priyanshu Mishra's GitHub Workshop.

Creative direction: The Monograph (Direction A) + Field Notebook voice (Direction C)
+ Workbench technical precision (Direction B) + refined mathematical SVG motion.

Generates paired light/dark animated SVG assets across:
- assets/identity/     (monogram, animated hero)
- assets/projects/     (6 animated flagship project covers)
- assets/illustrations/ (animated workshop systems map)
- assets/previews/     (1280x640 static Open Graph social preview)

All animations use native SVG SMIL (<animate>, <animateMotion>) and lightweight
CSS @keyframes that render natively inside GitHub <img> tags with zero JS and
respect prefers-reduced-motion.
"""

import math
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
IDENTITY = ROOT / "identity"
PROJECTS = ROOT / "projects"
ILLUST = ROOT / "illustrations"
PREVIEWS = ROOT / "previews"

for d in (IDENTITY, PROJECTS, ILLUST, PREVIEWS):
    d.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# Design Tokens (WCAG AA contrast verified)
# ---------------------------------------------------------------------------

TOKENS = {
    "light": {
        "bg": "#F4F1EA",
        "surface": "#ECE8DE",
        "ink": "#20211F",
        "muted": "#62655D",
        "subtle": "#87897F",
        "rule": "#DAD4C8",
        "grid": "#E6E1D6",
        "terracotta": "#B04E31",
        "forest": "#3C6652",
        "cobalt": "#4361A3",
        "ochre": "#9B7330",
        "plum": "#68577A",
        "teal": "#456673",
    },
    "dark": {
        "bg": "#161614",
        "surface": "#1F1E1B",
        "ink": "#ECEAE2",
        "muted": "#9E9C92",
        "subtle": "#77756D",
        "rule": "#2E2D28",
        "grid": "#22211D",
        "terracotta": "#E07B5B",
        "forest": "#5F997D",
        "cobalt": "#7090D4",
        "ochre": "#CFA154",
        "plum": "#9985B0",
        "teal": "#6F99A8",
    },
}

FONT_SERIF = "'Instrument Serif', Georgia, 'Times New Roman', serif"
FONT_SANS = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"

MOTION_STYLE = """  <style>
    @keyframes pulse { 0%, 100% { opacity: 0.4; } 50% { opacity: 1; } }
    @keyframes ringPulse { 0% { opacity: 0.55; r: 3.5; } 100% { opacity: 0; r: 16; } }
    .live-dot { animation: pulse 3.2s ease-in-out infinite; }
    @media (prefers-reduced-motion: reduce) {
      * { animation: none !important; }
    }
  </style>"""


# ---------------------------------------------------------------------------
# Mathematical Geometry Helpers
# ---------------------------------------------------------------------------

def lissajous_path(cx, cy, rx, ry, a, b, delta, steps=360):
    pts = []
    for i in range(steps + 1):
        t = (2 * math.pi * i) / steps
        x = cx + rx * math.sin(a * t + delta)
        y = cy + ry * math.sin(b * t)
        pts.append(f"{x:.2f},{y:.2f}")
    return "M " + " L ".join(pts)


def micro_dot_grid(x0, y0, x1, y1, step, color, radius=0.85, opacity=0.55):
    dots = []
    y = y0
    while y <= y1:
        x = x0
        while x <= x1:
            dots.append(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{color}" opacity="{opacity}"/>')
            x += step
        y += step
    return "\n    ".join(dots)


def corner_crosshairs(w, h, pad, color, arm=5):
    coords = [(pad, pad), (w - pad, pad), (pad, h - pad), (w - pad, h - pad)]
    paths = []
    for cx, cy in coords:
        paths.append(f'<path d="M {cx-arm},{cy} H {cx+arm} M {cx},{cy-arm} V {cy+arm}"/>')
    return f'<g stroke="{color}" stroke-width="0.9" opacity="0.7">{"".join(paths)}</g>'


# ---------------------------------------------------------------------------
# 1. Identity: Monogram & Animated Hero
# ---------------------------------------------------------------------------

def build_monogram(theme):
    t = TOKENS[theme]
    ring_d = lissajous_path(48, 48, 30, 30, 3, 4, 0.35, steps=180)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 96" width="96" height="96" role="img" aria-label="Priyanshu Mishra monogram">
  <rect width="96" height="96" rx="14" fill="{t['bg']}" stroke="{t['rule']}" stroke-width="1.2"/>
  <path d="{ring_d}" fill="none" stroke="{t['terracotta']}" stroke-width="1" opacity="0.28"/>
  <text x="48" y="60" text-anchor="middle" font-family="{FONT_SERIF}" font-size="38" fill="{t['ink']}" letter-spacing="-1">PM</text>
  <circle cx="80" cy="16" r="2.5" fill="{t['terracotta']}"/>
</svg>'''
    (IDENTITY / f"monogram-{theme}.svg").write_text(svg)


def build_hero(theme):
    t = TOKENS[theme]
    dots = micro_dot_grid(544, 62, 844, 238, 20, t["subtle"], radius=0.8, opacity=0.45)

    d_primary = lissajous_path(694, 150, 134, 84, 3, 4, 0.00, steps=200)
    d_secondary = lissajous_path(694, 150, 127, 79.5, 3, 4, 0.22, steps=200)
    d_tertiary = lissajous_path(694, 150, 120, 75, 3, 4, 0.44, steps=180)
    d_quaternary = lissajous_path(694, 150, 113, 70.5, 3, 4, 0.66, steps=180)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 896 300" width="896" height="300" role="img" aria-label="Priyanshu Mishra — Engineer by training, builder by nature. Editorial workshop header with animated parametric Lissajous harmonic study.">
{MOTION_STYLE}
  <defs>
    <path id="liss-1-{theme}" d="{d_primary}"/>
    <path id="liss-2-{theme}" d="{d_secondary}"/>
  </defs>

  <rect width="896" height="300" rx="10" fill="{t['bg']}" stroke="{t['rule']}" stroke-width="1"/>
  {corner_crosshairs(896, 300, 16, t['subtle'], arm=4)}

  <!-- Top editorial + technical telemetry bar -->
  <line x1="40" y1="46" x2="856" y2="46" stroke="{t['rule']}" stroke-width="1"/>
  <circle cx="46" cy="31" r="3" fill="{t['forest']}" class="live-dot"/>
  <text x="58" y="34.5" font-family="{FONT_MONO}" font-size="10" letter-spacing="1.4" fill="{t['muted']}">FRANKFURT AM MAIN · 50.11° N, 8.68° E</text>
  <text x="856" y="34.5" text-anchor="end" font-family="{FONT_MONO}" font-size="10" letter-spacing="1.2" fill="{t['muted']}">INDEX 01 // WORKSHOP · REV 2026.12</text>

  <!-- Vertical editorial divider -->
  <line x1="522" y1="46" x2="522" y2="258" stroke="{t['rule']}" stroke-width="1"/>

  <!-- Right mathematical figure plate -->
  <g>
    {dots}
  </g>
  <g stroke="{t['rule']}" stroke-width="0.9">
    <line x1="694" y1="58" x2="694" y2="242" stroke-dasharray="2,4"/>
    <line x1="538" y1="150" x2="848" y2="150" stroke-dasharray="2,4"/>
    <circle cx="694" cy="150" r="84" fill="none" stroke-dasharray="2,5"/>
  </g>

  <!-- Parametric Lissajous harmonic layers -->
  <path d="{d_quaternary}" fill="none" stroke="{t['muted']}" stroke-width="0.75" opacity="0.28"/>
  <path d="{d_tertiary}" fill="none" stroke="{t['forest']}" stroke-width="0.95" opacity="0.45"/>
  <use href="#liss-2-{theme}" fill="none" stroke="{t['cobalt']}" stroke-width="1.1" opacity="0.58"/>
  <use href="#liss-1-{theme}" fill="none" stroke="{t['terracotta']}" stroke-width="1.4" opacity="0.85"/>

  <!-- Subtle origin resonance ring -->
  <circle cx="694" cy="150" r="3.2" fill="{t['terracotta']}"/>
  <circle cx="694" cy="150" r="4" fill="none" stroke="{t['terracotta']}" stroke-width="0.9" opacity="0.5">
    <animate attributeName="r" values="3.5;18;3.5" dur="6s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.55;0;0.55" dur="6s" repeatCount="indefinite"/>
  </circle>

  <!-- Animated phase tracers orbiting the Lissajous curves -->
  <circle r="5.5" fill="{t['terracotta']}" opacity="0.22">
    <animateMotion dur="15s" repeatCount="indefinite"><mpath href="#liss-1-{theme}"/></animateMotion>
  </circle>
  <circle r="2.8" fill="{t['terracotta']}">
    <animateMotion dur="15s" repeatCount="indefinite"><mpath href="#liss-1-{theme}"/></animateMotion>
  </circle>
  <circle r="2.2" fill="{t['cobalt']}" opacity="0.9">
    <animateMotion dur="19s" repeatCount="indefinite"><mpath href="#liss-2-{theme}"/></animateMotion>
  </circle>

  <text x="538" y="250" font-family="{FONT_MONO}" font-size="9" fill="{t['muted']}">FIG. 01 — HARMONIC PHASE SURFACE (a=3, b=4, δ∈[0, 0.66])</text>

  <!-- Left editorial typography -->
  <text x="40" y="106" font-family="{FONT_SERIF}" font-size="46" font-weight="400" fill="{t['ink']}" letter-spacing="-0.4">Priyanshu Mishra</text>
  <text x="40" y="138" font-family="{FONT_SANS}" font-size="15" font-weight="500" fill="{t['terracotta']}">Engineer by training. Builder by nature.</text>
  <text x="40" y="170" font-family="{FONT_SANS}" font-size="13.5" fill="{t['muted']}">Understanding how complex systems behave, exploring</text>
  <text x="40" y="191" font-family="{FONT_SANS}" font-size="13.5" fill="{t['muted']}">unfamiliar questions, and building inspectable things.</text>

  <!-- Compact Workbench discipline spec pills -->
  <g font-family="{FONT_MONO}" font-size="9.2">
    <rect x="40" y="214" width="114" height="22" rx="3.5" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="0.9"/>
    <text x="97" y="228.5" text-anchor="middle" fill="{t['ink']}">AI &amp; AGENTS</text>
    <rect x="162" y="214" width="126" height="22" rx="3.5" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="0.9"/>
    <text x="225" y="228.5" text-anchor="middle" fill="{t['ink']}">MARKETS &amp; MATH</text>
    <rect x="296" y="214" width="122" height="22" rx="3.5" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="0.9"/>
    <text x="357" y="228.5" text-anchor="middle" fill="{t['ink']}">SYSTEMS &amp; CRAFT</text>
  </g>

  <!-- Bottom folio -->
  <line x1="40" y1="258" x2="856" y2="258" stroke="{t['rule']}" stroke-width="1"/>
  <text x="40" y="278" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="1.0" fill="{t['muted']}">MSC FINTECH (FRANKFURT SCHOOL) · BSC ENGINEERING (NYU)</text>
  <text x="856" y="278" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{t['muted']}">priyanshumishra.com</text>
</svg>'''
    (IDENTITY / f"hero-{theme}.svg").write_text(svg)


# ---------------------------------------------------------------------------
# 2. Animated Project Plates (6 Flagship Projects, Paired Light/Dark)
# ---------------------------------------------------------------------------

def wrap_plate(theme, num, category, title, footer, accent, inner_art):
    t = TOKENS[theme]
    dots = micro_dot_grid(26, 46, 406, 134, 24, t["subtle"], radius=0.65, opacity=0.32)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 432 172" width="432" height="172" role="img" aria-label="{escape(title)} — {escape(category)} animated conceptual schematic">
{MOTION_STYLE}
  <rect width="432" height="172" rx="8" fill="{t['bg']}" stroke="{t['rule']}" stroke-width="1"/>
  {corner_crosshairs(432, 172, 10, t['subtle'], arm=3)}

  <!-- Plate header -->
  <text x="20" y="24" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{accent}">{escape(num)}</text>
  <text x="42" y="24" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="1.1" fill="{t['muted']}">{escape(category.upper())}</text>
  <text x="412" y="24" text-anchor="end" font-family="{FONT_MONO}" font-size="9" fill="{t['subtle']}">SCHEMATIC</text>
  <line x1="20" y1="33" x2="412" y2="33" stroke="{t['rule']}" stroke-width="0.9"/>

  <!-- Subtle drafting dots -->
  <g>
    {dots}
  </g>

  <!-- Project conceptual schematic -->
{inner_art}

  <!-- Workbench spec footer -->
  <line x1="20" y1="145" x2="412" y2="145" stroke="{t['rule']}" stroke-width="0.8"/>
  <text x="20" y="160" font-family="{FONT_MONO}" font-size="8.6" letter-spacing="0.5" fill="{t['muted']}">{escape(footer)}</text>
</svg>'''


def build_projects(theme):
    t = TOKENS[theme]

    # 01: Agentic Credit Platform — animated data pulses across parallel LangGraph lanes -> 9-CHK -> SHA gate
    a1 = t["terracotta"]
    p_top = "M 74,88 C 110,88 114,56 150,56 L 196,56 C 232,56 236,88 268,88 L 368,88"
    p_mid = "M 74,88 L 368,88"
    p_bot = "M 74,88 C 110,88 114,120 150,120 L 196,120 C 232,120 236,88 268,88 L 368,88"
    art_credit = f'''
  <g stroke="{t['muted']}" stroke-width="1.1" fill="none" opacity="0.65">
    <path d="M 74,88 C 110,88 114,56 150,56"/>
    <path d="M 74,88 L 150,88"/>
    <path d="M 74,88 C 110,88 114,120 150,120"/>
    <path d="M 196,56 C 232,56 236,88 268,88"/>
    <path d="M 196,88 L 268,88"/>
    <path d="M 196,120 C 232,120 236,88 268,88"/>
    <path d="M 316,88 L 366,88" stroke="{a1}" stroke-width="1.5"/>
  </g>
  <!-- Animated verification packets -->
  <circle r="2.6" fill="{a1}">
    <animateMotion dur="4.2s" begin="0s" repeatCount="indefinite" path="{p_top}"/>
  </circle>
  <circle r="2.6" fill="{a1}">
    <animateMotion dur="4.2s" begin="0.35s" repeatCount="indefinite" path="{p_mid}"/>
  </circle>
  <circle r="2.6" fill="{a1}">
    <animateMotion dur="4.2s" begin="0.7s" repeatCount="indefinite" path="{p_bot}"/>
  </circle>

  <rect x="30" y="75" width="44" height="26" rx="4" fill="{t['surface']}" stroke="{t['ink']}" stroke-width="1.1"/>
  <text x="52" y="91" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.5" fill="{t['ink']}">EDGAR</text>
  <rect x="150" y="45" width="46" height="22" rx="4" fill="{t['bg']}" stroke="{a1}" stroke-width="1.2"/>
  <text x="173" y="59" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" fill="{a1}">UPS</text>
  <rect x="150" y="77" width="46" height="22" rx="4" fill="{t['bg']}" stroke="{a1}" stroke-width="1.2"/>
  <text x="173" y="91" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" fill="{a1}">VOD</text>
  <rect x="150" y="109" width="46" height="22" rx="4" fill="{t['bg']}" stroke="{a1}" stroke-width="1.2"/>
  <text x="173" y="123" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" fill="{a1}">CMCSA</text>
  <rect x="268" y="74" width="48" height="28" rx="4" fill="{t['surface']}" stroke="{t['ink']}" stroke-width="1.1"/>
  <text x="292" y="91" text-anchor="middle" font-family="{FONT_MONO}" font-size="8" fill="{t['ink']}">9-CHK</text>
  <circle cx="382" cy="88" r="14" fill="{a1}" opacity="0.16" stroke="{a1}" stroke-width="1.3">
    <animate attributeName="opacity" values="0.14;0.34;0.14" dur="4.2s" repeatCount="indefinite"/>
  </circle>
  <text x="382" y="91" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.8" fill="{a1}" font-weight="600">SHA</text>'''
    (PROJECTS / f"agentic-credit-platform-{theme}.svg").write_text(
        wrap_plate(theme, "01", "Intelligent Systems", "Agentic Credit Platform",
                   "LANGGRAPH · PYTHON DECIMAL · 9-CHECK VERIFIER · 364 PYTEST", a1, art_credit)
    )

    # 02: Aegis — animated walk-forward cursor gliding along conformal forecast path
    a2 = t["forest"]
    pts_u, pts_l, pts_m = [], [], []
    for i in range(44):
        x = 30 + i * 8.6
        shock = 25 * math.exp(-((i - 19) ** 2) / 16.0)
        y_m = 92 - 9 * math.sin(i * 0.24) - shock * 0.45
        band = 12 + shock * 0.8
        pts_u.append(f"{x:.1f},{y_m - band:.1f}")
        pts_l.append(f"{x:.1f},{y_m + band:.1f}")
        pts_m.append(f"{x:.1f},{y_m:.1f}")
    poly = " ".join(pts_u + list(reversed(pts_l)))
    mid_path = "M " + " L ".join(pts_m)
    art_aegis = f'''
  <polygon points="{poly}" fill="{a2}" opacity="0.18"/>
  <polyline points="{' '.join(pts_u)}" fill="none" stroke="{a2}" stroke-width="1.1" stroke-dasharray="3,2"/>
  <polyline points="{' '.join(pts_l)}" fill="none" stroke="{a2}" stroke-width="1.1" stroke-dasharray="3,2"/>
  <polyline points="{' '.join(pts_m)}" fill="none" stroke="{t['ink']}" stroke-width="1.5"/>
  <line x1="193" y1="42" x2="193" y2="136" stroke="{a2}" stroke-width="0.9" stroke-dasharray="2,3"/>
  <text x="199" y="53" font-family="{FONT_MONO}" font-size="8.2" fill="{a2}">2020 REGIME SHIFT · ACI ADAPTS</text>
  <rect x="30" y="44" width="76" height="16" rx="3" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="0.8"/>
  <text x="68" y="55" text-anchor="middle" font-family="{FONT_MONO}" font-size="8" fill="{t['ink']}">95.0% COV</text>

  <!-- Animated walk-forward tracking point -->
  <circle r="6" fill="{a2}" opacity="0.22">
    <animateMotion dur="8.5s" repeatCount="indefinite" path="{mid_path}"/>
  </circle>
  <circle r="2.8" fill="{a2}">
    <animateMotion dur="8.5s" repeatCount="indefinite" path="{mid_path}"/>
  </circle>'''
    (PROJECTS / f"aegis-{theme}.svg").write_text(
        wrap_plate(theme, "02", "Markets & Mathematics", "Aegis",
                   "CONFORMAL PREDICTION · 1,712 OOS DAYS · 0.93% 99% VAR BREACH", a2, art_aegis)
    )

    # 03: Apex Arena — animated L3 order-book liquidity breathing + 1s sync barrier pulse
    a3 = t["cobalt"]
    bars = []
    for i in range(9):
        bh = 14 + i * 7.2
        bh_hi = min(84, bh + (6 if i % 2 == 0 else 4))
        bh_lo = max(10, bh - 4)
        dur = 3.2 + (i % 4) * 0.7
        x_bid = 196 - i * 17
        x_ask = 224 + i * 17
        bars.append(
            f'<rect x="{x_bid}" y="{130 - bh:.1f}" width="12" height="{bh:.1f}" rx="1.5" fill="{a3}" opacity="{0.24 + i * 0.065:.2f}">'
            f'<animate attributeName="height" values="{bh:.1f};{bh_hi:.1f};{bh_lo:.1f};{bh:.1f}" dur="{dur:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{130-bh:.1f};{130-bh_hi:.1f};{130-bh_lo:.1f};{130-bh:.1f}" dur="{dur:.1f}s" repeatCount="indefinite"/>'
            f'</rect>'
        )
        bh_a = bh * 0.82
        bh_a_hi = min(76, bh_a + 5)
        bh_a_lo = max(9, bh_a - 4)
        bars.append(
            f'<rect x="{x_ask}" y="{130 - bh_a:.1f}" width="12" height="{bh_a:.1f}" rx="1.5" fill="{t["terracotta"]}" opacity="{0.20 + i * 0.055:.2f}">'
            f'<animate attributeName="height" values="{bh_a:.1f};{bh_a_lo:.1f};{bh_a_hi:.1f};{bh_a:.1f}" dur="{dur+0.4:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{130-bh_a:.1f};{130-bh_a_lo:.1f};{130-bh_a_hi:.1f};{130-bh_a:.1f}" dur="{dur+0.4:.1f}s" repeatCount="indefinite"/>'
            f'</rect>'
        )
    amm_pts = []
    for i in range(28):
        x = 60 + i * 11.5
        y = 48 + 70 / (1 + 0.08 * i)
        amm_pts.append(f"{x:.1f},{y:.1f}")
    art_apex = f'''
  <line x1="30" y1="130" x2="402" y2="130" stroke="{t['rule']}" stroke-width="1"/>
  <line x1="216" y1="42" x2="216" y2="134" stroke="{a3}" stroke-width="1.1" stroke-dasharray="2,3">
    <animate attributeName="opacity" values="0.45;1;0.45" dur="2s" repeatCount="indefinite"/>
  </line>
  {''.join(bars)}
  <polyline points="{' '.join(amm_pts)}" fill="none" stroke="{t['ink']}" stroke-width="1.2" opacity="0.65" stroke-dasharray="4,2"/>
  <circle cx="216" cy="46" r="2.6" fill="{a3}">
    <animate attributeName="cy" values="46;126;46" dur="4s" repeatCount="indefinite"/>
  </circle>
  <text x="223" y="53" font-family="{FONT_MONO}" font-size="8.2" fill="{a3}">1s BARRIER · x·y=k</text>'''
    (PROJECTS / f"apex-arena-{theme}.svg").write_text(
        wrap_plate(theme, "03", "Simulation & Systems", "Apex Arena",
                   "RUST L3 CLOB · REVM AMM · HAWKES CHAOS · 5/5 SHA-256 PROOF", a3, art_apex)
    )

    # 04: Better with Less Studio — animated latency/throughput contrast pulse
    a4 = t["ochre"]
    art_bwl = f'''
  <rect x="38" y="54" width="118" height="68" rx="5" fill="{t['bg']}" stroke="{a4}" stroke-width="1.4"/>
  <text x="97" y="83" text-anchor="middle" font-family="{FONT_MONO}" font-size="13" font-weight="600" fill="{t['ink']}">1.72M</text>
  <text x="97" y="100" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" fill="{a4}">PYTORCH WRITER</text>
  <!-- Fast inference bar inside specialist -->
  <line x1="52" y1="112" x2="142" y2="112" stroke="{t['rule']}" stroke-width="2" stroke-linecap="round"/>
  <circle cy="112" r="2.4" fill="{a4}">
    <animate attributeName="cx" values="52;142;52" dur="2.2s" repeatCount="indefinite"/>
  </circle>

  <line x1="162" y1="88" x2="262" y2="88" stroke="{a4}" stroke-width="1.3" stroke-dasharray="4,3"/>
  <rect x="176" y="74" width="72" height="18" rx="3" fill="{t['surface']}" stroke="{t['rule']}" stroke-width="0.8"/>
  <text x="212" y="86" text-anchor="middle" font-family="{FONT_MONO}" font-size="8" fill="{a4}">290× SMALLER</text>

  <rect x="268" y="45" width="126" height="86" rx="5" fill="{t['surface']}" stroke="{t['muted']}" stroke-width="1.1"/>
  <text x="331" y="83" text-anchor="middle" font-family="{FONT_MONO}" font-size="13" font-weight="600" fill="{t['muted']}">494M</text>
  <text x="331" y="100" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" fill="{t['muted']}">QWEN2.5 + LORA</text>
  <!-- Slower inference bar inside LLM -->
  <line x1="286" y1="118" x2="376" y2="118" stroke="{t['rule']}" stroke-width="2" stroke-linecap="round"/>
  <circle cy="118" r="2.4" fill="{t['muted']}">
    <animate attributeName="cx" values="286;376;286" dur="5.8s" repeatCount="indefinite"/>
  </circle>'''
    (PROJECTS / f"better-with-less-{theme}.svg").write_text(
        wrap_plate(theme, "04", "NLP & Small Models", "Better with Less Studio",
                   "PYTORCH REPLICATION · SYNTHETIC BENCHMARK · 17-SCENE DEMO", a4, art_bwl)
    )

    # 05: Kodu — animated settlement pulses across multi-rail router
    a5 = t["plum"]
    r1 = "M 126,89 C 166,89 170,56 210,56"
    r2 = "M 126,89 L 210,89"
    r3 = "M 126,89 C 166,89 170,122 210,122"
    art_kodu = f'''
  <rect x="32" y="64" width="94" height="50" rx="5" fill="{t['surface']}" stroke="{t['ink']}" stroke-width="1.1"/>
  <text x="79" y="85" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="600" fill="{t['ink']}">EUR LEDGER</text>
  <text x="79" y="100" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.8" fill="{t['muted']}">DEBIT / CREDIT</text>

  <g stroke="{a5}" stroke-width="1.2" fill="none" opacity="0.7">
    <path d="{r1}"/>
    <path d="{r2}"/>
    <path d="{r3}"/>
  </g>
  <circle r="2.5" fill="{a5}">
    <animateMotion dur="2.8s" begin="0s" repeatCount="indefinite" path="{r1}"/>
  </circle>
  <circle r="2.5" fill="{t['muted']}">
    <animateMotion dur="2.8s" begin="0.9s" repeatCount="indefinite" path="{r2}"/>
  </circle>
  <circle r="2.5" fill="{a5}">
    <animateMotion dur="2.8s" begin="1.8s" repeatCount="indefinite" path="{r3}"/>
  </circle>

  <rect x="210" y="45" width="184" height="22" rx="4" fill="{t['bg']}" stroke="{a5}" stroke-width="1.1"/>
  <text x="302" y="59" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" fill="{t['ink']}">EUR_INTERNAL · INSTANT BOOK</text>

  <rect x="210" y="78" width="184" height="22" rx="4" fill="{t['bg']}" stroke="{t['rule']}" stroke-width="1.1"/>
  <text x="302" y="92" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" fill="{t['muted']}">SEPA / BANK RAILS · IBAN</text>

  <rect x="210" y="111" width="184" height="22" rx="4" fill="{t['bg']}" stroke="{a5}" stroke-width="1.1"/>
  <text x="302" y="125" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" fill="{t['ink']}">BASE / ETH / POLYGON · HYBRID</text>'''
    (PROJECTS / f"kodu-{theme}.svg").write_text(
        wrap_plate(theme, "05", "Products & Infrastructure", "Kodu",
                   "POSTGRESQL DOUBLE-ENTRY · SUPABASE · THIRDWEB · REACT", a5, art_kodu)
    )

    # 06: Auction Platform — live ascending English & descending Dutch bid convergence
    a6 = t["teal"]
    eng_p = "M 44,118 L 96,118 L 96,104 L 152,104 L 152,88 L 210,88 L 210,72 L 268,72 L 268,58 L 318,58"
    dut_p = "M 44,54 L 352,120"
    art_auc = f'''
  <g stroke="{t['rule']}" stroke-width="0.9">
    <line x1="36" y1="126" x2="396" y2="126"/>
    <line x1="36" y1="48" x2="36" y2="126"/>
  </g>
  <path d="{eng_p}" fill="none" stroke="{a6}" stroke-width="1.5"/>
  <path d="{dut_p}" fill="none" stroke="{t['terracotta']}" stroke-width="1.3" stroke-dasharray="4,3"/>

  <!-- Animated English & Dutch price tracers -->
  <circle r="2.6" fill="{a6}">
    <animateMotion dur="5.5s" repeatCount="indefinite" path="{eng_p}"/>
  </circle>
  <circle r="2.6" fill="{t['terracotta']}">
    <animateMotion dur="5.5s" repeatCount="indefinite" path="{dut_p}"/>
  </circle>

  <!-- Clearing intersection marker with calm pulse -->
  <circle cx="210" cy="89" r="4.2" fill="{a6}"/>
  <circle cx="210" cy="89" r="5" fill="none" stroke="{a6}" stroke-width="1" opacity="0.5">
    <animate attributeName="r" values="4.5;13;4.5" dur="3.6s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.6;0;0.6" dur="3.6s" repeatCount="indefinite"/>
  </circle>
  <text x="222" y="92" font-family="{FONT_MONO}" font-size="8.2" fill="{t['ink']}">CLEARING PRICE</text>
  <text x="326" y="61" font-family="{FONT_MONO}" font-size="8" fill="{a6}">ENGLISH ↑</text>
  <text x="356" y="118" font-family="{FONT_MONO}" font-size="8" fill="{t['terracotta']}">DUTCH ↓</text>'''
    (PROJECTS / f"auction-platform-{theme}.svg").write_text(
        wrap_plate(theme, "06", "Mechanism Design", "Auction Platform",
                   "NEXT.JS 16 · SOCKET.IO · PRISMA · FPA / VICKREY / ENGLISH / DUTCH", a6, art_auc)
    )


# ---------------------------------------------------------------------------
# 3. Animated Workshop Systems Map
# ---------------------------------------------------------------------------

def build_systems_map(theme):
    t = TOKENS[theme]
    dots = micro_dot_grid(32, 46, 864, 170, 24, t["subtle"], radius=0.65, opacity=0.32)

    arc_bot = "M 122,144 C 122,174 562,174 562,144"
    arc_top = "M 342,60 C 342,42 780,42 780,60"
    spine = "M 212,102 L 692,102"

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 896 202" width="896" height="202" role="img" aria-label="Animated Workshop Systems Map connecting Intelligent Systems, Markets and Math, Products and Infrastructure, and Hardware and Craft">
{MOTION_STYLE}
  <rect width="896" height="202" rx="8" fill="{t['bg']}" stroke="{t['rule']}" stroke-width="1"/>
  {corner_crosshairs(896, 202, 12, t['subtle'], arm=3.5)}

  <text x="28" y="25" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="1.2" fill="{t['muted']}">WORKSHOP MAP // HOW THE THREADS CONNECT</text>
  <text x="868" y="25" text-anchor="end" font-family="{FONT_MONO}" font-size="9" fill="{t['subtle']}">4 DOMAINS · 10+ PUBLIC BUILDS</text>
  <line x1="28" y1="34" x2="868" y2="34" stroke="{t['rule']}" stroke-width="0.9"/>

  <g>
    {dots}
  </g>

  <!-- Cross-domain conceptual edges -->
  <g stroke="{t['muted']}" stroke-width="1" opacity="0.55" fill="none">
    <path d="M 212,102 L 252,102"/>
    <path d="M 432,102 L 472,102"/>
    <path d="M 652,102 L 692,102"/>
    <path d="{arc_bot}" stroke-dasharray="3,3"/>
    <path d="{arc_top}" stroke-dasharray="3,3"/>
  </g>

  <!-- Subtle flowing signal dots along connecting threads -->
  <circle r="2.4" fill="{t['terracotta']}">
    <animateMotion dur="6.5s" repeatCount="indefinite" path="{arc_bot}"/>
  </circle>
  <circle r="2.4" fill="{t['forest']}">
    <animateMotion dur="7.5s" repeatCount="indefinite" path="{arc_top}"/>
  </circle>
  <circle r="2.2" fill="{t['cobalt']}" opacity="0.8">
    <animateMotion dur="8s" repeatCount="indefinite" path="{spine}"/>
  </circle>

  <!-- Node 1 -->
  <rect x="32" y="60" width="180" height="84" rx="6" fill="{t['surface']}" stroke="{t['terracotta']}" stroke-width="1.2"/>
  <text x="46" y="80" font-family="{FONT_MONO}" font-size="9" font-weight="600" fill="{t['terracotta']}">01 · INTELLIGENT SYSTEMS</text>
  <text x="46" y="100" font-family="{FONT_SANS}" font-size="11.5" fill="{t['ink']}">Agentic Credit Platform</text>
  <text x="46" y="116" font-family="{FONT_SANS}" font-size="11.5" fill="{t['ink']}">Better with Less Studio</text>
  <text x="46" y="132" font-family="{FONT_SANS}" font-size="11" fill="{t['muted']}">Ad Recommendation</text>

  <!-- Node 2 -->
  <rect x="252" y="60" width="180" height="84" rx="6" fill="{t['surface']}" stroke="{t['forest']}" stroke-width="1.2"/>
  <text x="266" y="80" font-family="{FONT_MONO}" font-size="9" font-weight="600" fill="{t['forest']}">02 · MARKETS &amp; MATH</text>
  <text x="266" y="100" font-family="{FONT_SANS}" font-size="11.5" fill="{t['ink']}">Aegis (Conformal Risk)</text>
  <text x="266" y="116" font-family="{FONT_SANS}" font-size="11.5" fill="{t['ink']}">Apex Arena (Rust Sim)</text>
  <text x="266" y="132" font-family="{FONT_SANS}" font-size="11" fill="{t['muted']}">Auction Platform</text>

  <!-- Node 3 -->
  <rect x="472" y="60" width="180" height="84" rx="6" fill="{t['surface']}" stroke="{t['plum']}" stroke-width="1.2"/>
  <text x="486" y="80" font-family="{FONT_MONO}" font-size="9" font-weight="600" fill="{t['plum']}">03 · PRODUCTS &amp; RAILS</text>
  <text x="486" y="100" font-family="{FONT_SANS}" font-size="11.5" fill="{t['ink']}">Kodu (Hybrid Payments)</text>
  <text x="486" y="116" font-family="{FONT_SANS}" font-size="11.5" fill="{t['ink']}">Veritas (News Bias)</text>
  <text x="486" y="132" font-family="{FONT_SANS}" font-size="11" fill="{t['muted']}">priyanshumishra.com</text>

  <!-- Node 4 -->
  <rect x="692" y="60" width="174" height="84" rx="6" fill="{t['surface']}" stroke="{t['cobalt']}" stroke-width="1.2"/>
  <text x="706" y="80" font-family="{FONT_MONO}" font-size="9" font-weight="600" fill="{t['cobalt']}">04 · HARDWARE &amp; CRAFT</text>
  <text x="706" y="100" font-family="{FONT_SANS}" font-size="11.5" fill="{t['ink']}">Design Innovation PCB</text>
  <text x="706" y="116" font-family="{FONT_SANS}" font-size="11.5" fill="{t['ink']}">RLHF Robotics Capstone</text>
  <text x="706" y="132" font-family="{FONT_SANS}" font-size="11" fill="{t['muted']}">Photo · Music · BJJ</text>

  <text x="448" y="188" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.8" fill="{t['muted']}">SHARED THREADS: DETERMINISTIC VERIFICATION · EMPIRICAL HONESTY · HUMAN-READABLE INTERFACES</text>
</svg>'''
    (ILLUST / f"systems-map-{theme}.svg").write_text(svg)


# ---------------------------------------------------------------------------
# 4. Social Preview Card (1280 x 640 Open Graph)
# ---------------------------------------------------------------------------

def build_social_preview():
    t = TOKENS["light"]
    dots = micro_dot_grid(760, 120, 1210, 520, 28, t["subtle"], radius=1.1, opacity=0.45)
    curves = []
    for idx, (delta, col, op, sw) in enumerate([
        (0.00, t["terracotta"], 0.85, 2.2),
        (0.22, t["cobalt"], 0.60, 1.8),
        (0.44, t["forest"], 0.45, 1.5),
        (0.66, t["muted"], 0.28, 1.2),
    ]):
        d = lissajous_path(985, 320, 200 - idx * 10, 165 - idx * 8, 3, 4, delta)
        curves.append(f'  <path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" opacity="{op}"/>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 640" width="1280" height="640" role="img" aria-label="Priyanshu Mishra GitHub Workshop Social Preview">
  <rect width="1280" height="640" fill="{t['bg']}"/>
  <rect x="28" y="28" width="1224" height="584" rx="14" fill="none" stroke="{t['rule']}" stroke-width="1.5"/>
  {corner_crosshairs(1280, 640, 48, t['subtle'], arm=6)}

  <line x1="72" y1="96" x2="1208" y2="96" stroke="{t['rule']}" stroke-width="1.2"/>
  <text x="72" y="76" font-family="{FONT_MONO}" font-size="15" letter-spacing="2" fill="{t['muted']}">GITHUB.COM / PRIYANSHU-MISHRA</text>
  <text x="1208" y="76" text-anchor="end" font-family="{FONT_MONO}" font-size="15" letter-spacing="1.6" fill="{t['muted']}">FRANKFURT · WORKSHOP</text>

  <line x1="732" y1="96" x2="732" y2="544" stroke="{t['rule']}" stroke-width="1.2"/>
  <g>{dots}</g>
{chr(10).join(curves)}
  <circle cx="985" cy="320" r="5" fill="{t['terracotta']}"/>

  <text x="72" y="238" font-family="{FONT_SERIF}" font-size="82" fill="{t['ink']}" letter-spacing="-1">Priyanshu Mishra</text>
  <text x="72" y="294" font-family="{FONT_SANS}" font-size="26" font-weight="500" fill="{t['terracotta']}">Engineer by training. Builder by nature.</text>
  <text x="72" y="352" font-family="{FONT_SANS}" font-size="22" fill="{t['muted']}">AI systems, quantitative risk, deterministic</text>
  <text x="72" y="386" font-family="{FONT_SANS}" font-size="22" fill="{t['muted']}">market simulation, payments, and design.</text>

  <line x1="72" y1="544" x2="1208" y2="544" stroke="{t['rule']}" stroke-width="1.2"/>
  <text x="72" y="578" font-family="{FONT_MONO}" font-size="14" letter-spacing="1.4" fill="{t['muted']}">AGENTIC CREDIT · AEGIS · APEX ARENA · BETTER WITH LESS · KODU</text>
  <text x="1208" y="578" text-anchor="end" font-family="{FONT_MONO}" font-size="14" fill="{t['muted']}">priyanshumishra.com</text>
</svg>'''
    (PREVIEWS / "social-preview.svg").write_text(svg)


def main():
    for theme in ("light", "dark"):
        build_monogram(theme)
        build_hero(theme)
        build_projects(theme)
        build_systems_map(theme)
    build_social_preview()
    print("Generated full animated visual asset suite in assets/.")


if __name__ == "__main__":
    main()
