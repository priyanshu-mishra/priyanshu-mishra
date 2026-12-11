#!/usr/bin/env python3
"""Generate custom SVG prototypes and an interactive HTML comparison preview
for the three creative directions (A: The Monograph, B: The Workbench, C: The Field Notebook).
"""

import math
import os
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# Mathematical SVG helpers
# ---------------------------------------------------------------------------

def lissajous_path(cx, cy, rx, ry, a, b, delta, steps=420):
    pts = []
    for i in range(steps + 1):
        t = (2 * math.pi * i) / steps
        x = cx + rx * math.sin(a * t + delta)
        y = cy + ry * math.sin(b * t)
        pts.append(f"{x:.2f},{y:.2f}")
    return "M " + " L ".join(pts)


def flow_field_streamlines(x0, y0, w, h, nx=11, ny=7, steps=38, ds=7.5):
    """Generate smooth curl-like mathematical streamlines for Direction C."""
    paths = []
    for ix in range(nx):
        for iy in range(ny):
            x = x0 + (ix + 0.5) * (w / nx)
            y = y0 + (iy + 0.5) * (h / ny)
            pts = [f"{x:.1f},{y:.1f}"]
            for _ in range(steps):
                u = (x - x0) / w
                v = (y - y0) / h
                angle = (
                    math.sin(u * 4.2 + 0.4) * 0.9
                    + math.cos(v * 3.6 - 0.3) * 0.75
                    + 0.35 * math.sin((u + v) * 5.0)
                )
                x += math.cos(angle) * ds
                y += math.sin(angle) * ds
                if x < x0 - 10 or x > x0 + w + 10 or y < y0 - 10 or y > y0 + h + 10:
                    break
                pts.append(f"{x:.1f},{y:.1f}")
            if len(pts) > 6:
                paths.append("M " + " L ".join(pts))
    return paths


# ---------------------------------------------------------------------------
# DIRECTION A: THE MONOGRAPH (Warm Editorial & Independent Design Studio)
# ---------------------------------------------------------------------------

def generate_hero_a(theme="light"):
    if theme == "light":
        bg, ink, muted, rule = "#F4F1EA", "#20211F", "#6F7168", "#DDD8CD"
        c1, c2, c3 = "#C45D3E", "#4867AA", "#416B57"
        grid_op = "0.45"
    else:
        bg, ink, muted, rule = "#161614", "#ECEAE2", "#9A988E", "#2D2C27"
        c1, c2, c3 = "#D97556", "#6D8CD1", "#5E947A"
        grid_op = "0.35"

    # Layered Lissajous harmonic curves on the right plate
    curves = []
    for idx, (delta, color, op, sw) in enumerate([
        (0.00, c1, 0.78, 1.35),
        (0.24, c2, 0.55, 1.05),
        (0.48, c3, 0.42, 0.90),
        (0.72, muted, 0.28, 0.75),
    ]):
        d = lissajous_path(695, 146, 138 - idx * 8, 96 - idx * 5, 3, 4, delta)
        curves.append(f'  <path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" opacity="{op}"/>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 896 290" width="896" height="290" role="img" aria-label="Priyanshu Mishra — Editorial Monograph Hero with parametric Lissajous harmonic figure">
  <rect width="896" height="290" rx="10" fill="{bg}" stroke="{rule}" stroke-width="1"/>
  <!-- Editorial top rule & folio -->
  <line x1="44" y1="46" x2="852" y2="46" stroke="{rule}" stroke-width="1"/>
  <text x="44" y="34" font-family="'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" letter-spacing="1.8" fill="{muted}">INDEX · FRANKFURT AM MAIN · 50.11° N, 8.68° E</text>
  <text x="852" y="34" text-anchor="end" font-family="'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" letter-spacing="1.4" fill="{muted}">NO. 01 / WORKSHOP</text>

  <!-- Vertical editorial divider -->
  <line x1="518" y1="46" x2="518" y2="254" stroke="{rule}" stroke-width="1"/>

  <!-- Subtle coordinate hairlines in right plate -->
  <g stroke="{rule}" stroke-width="0.8" opacity="{grid_op}">
    <line x1="695" y1="54" x2="695" y2="242" stroke-dasharray="2,4"/>
    <line x1="538" y1="146" x2="844" y2="146" stroke-dasharray="2,4"/>
    <circle cx="695" cy="146" r="96" fill="none" stroke-dasharray="2,5"/>
  </g>

  <!-- Parametric Lissajous study -->
{chr(10).join(curves)}
  <circle cx="695" cy="146" r="3" fill="{c1}"/>
  <text x="536" y="248" font-family="'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace" font-size="9.5" fill="{muted}">FIG. 01 — HARMONIC PHASE STUDY (a=3, b=4, δ∈[0, 0.72])</text>

  <!-- Left editorial typography -->
  <text x="44" y="108" font-family="'Instrument Serif', Georgia, 'Times New Roman', serif" font-size="44" font-weight="400" fill="{ink}" letter-spacing="-0.4">Priyanshu Mishra</text>
  <text x="44" y="142" font-family="'Inter', -apple-system, BlinkMacSystemFont, sans-serif" font-size="15.5" font-weight="500" fill="{c1}">Engineer by training. Builder by nature.</text>
  <text x="44" y="174" font-family="'Inter', -apple-system, BlinkMacSystemFont, sans-serif" font-size="13.5" fill="{muted}">Understanding how systems work, exploring unfamiliar ideas,</text>
  <text x="44" y="195" font-family="'Inter', -apple-system, BlinkMacSystemFont, sans-serif" font-size="13.5" fill="{muted}">and turning them into working software, models, and tools.</text>

  <!-- Bottom hairline & discipline folio -->
  <line x1="44" y1="254" x2="852" y2="254" stroke="{rule}" stroke-width="1"/>
  <text x="44" y="274" font-family="'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10" letter-spacing="1.2" fill="{muted}">SOFTWARE · AI SYSTEMS · MARKETS &amp; RISK · APPLIED MATH · DESIGN</text>
  <text x="852" y="274" text-anchor="end" font-family="'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10" fill="{muted}">priyanshumishra.com</text>
</svg>'''
    (ASSETS / f"hero-a-{theme}.svg").write_text(svg)


def generate_card_a(slug, num, title, subtitle, accent, motif, theme="light"):
    if theme == "light":
        bg, ink, muted, rule, plate = "#F4F1EA", "#20211F", "#6F7168", "#DDD8CD", "#ECE8DE"
    else:
        bg, ink, muted, rule, plate = "#161614", "#ECEAE2", "#9A988E", "#2D2C27", "#1F1E1B"

    if motif == "dag":
        art = f'''
  <g stroke="{muted}" stroke-width="1.1" fill="none" opacity="0.65">
    <path d="M 68,78 C 110,78 115,44 155,44"/>
    <path d="M 68,78 L 155,78"/>
    <path d="M 68,78 C 110,78 115,112 155,112"/>
    <path d="M 185,44 C 225,44 230,78 270,78"/>
    <path d="M 185,78 L 270,78"/>
    <path d="M 185,112 C 225,112 230,78 270,78"/>
    <path d="M 300,78 L 368,78" stroke="{accent}" stroke-width="1.5"/>
  </g>
  <rect x="38" y="66" width="30" height="24" rx="4" fill="{bg}" stroke="{ink}" stroke-width="1.2"/>
  <rect x="155" y="34" width="30" height="20" rx="4" fill="{bg}" stroke="{accent}" stroke-width="1.3"/>
  <rect x="155" y="68" width="30" height="20" rx="4" fill="{bg}" stroke="{accent}" stroke-width="1.3"/>
  <rect x="155" y="102" width="30" height="20" rx="4" fill="{bg}" stroke="{accent}" stroke-width="1.3"/>
  <rect x="270" y="66" width="30" height="24" rx="4" fill="{bg}" stroke="{ink}" stroke-width="1.2"/>
  <circle cx="378" cy="78" r="10" fill="{accent}" opacity="0.18" stroke="{accent}" stroke-width="1.4"/>
  <circle cx="378" cy="78" r="3.2" fill="{accent}"/>
  <text x="38" y="140" font-family="'IBM Plex Mono', monospace" font-size="9" fill="{muted}">SEC EDGAR · PARALLEL AGENTS · 9-CHECK VERIFIER · SHA-256 GATE</text>'''
    elif motif == "conformal":
        pts_u, pts_l, pts_m = [], [], []
        for i in range(42):
            x = 34 + i * 8.6
            shock = 26 * math.exp(-((i - 18) ** 2) / 18.0)
            y_m = 82 - 10 * math.sin(i * 0.25) - shock * 0.5
            band = 13 + shock * 0.78
            pts_u.append(f"{x:.1f},{y_m - band:.1f}")
            pts_l.append(f"{x:.1f},{y_m + band:.1f}")
            pts_m.append(f"{x:.1f},{y_m:.1f}")
        poly = " ".join(pts_u + list(reversed(pts_l)))
        art = f'''
  <polygon points="{poly}" fill="{accent}" opacity="0.16"/>
  <polyline points="{' '.join(pts_u)}" fill="none" stroke="{accent}" stroke-width="1.1" stroke-dasharray="3,2"/>
  <polyline points="{' '.join(pts_l)}" fill="none" stroke="{accent}" stroke-width="1.1" stroke-dasharray="3,2"/>
  <polyline points="{' '.join(pts_m)}" fill="none" stroke="{ink}" stroke-width="1.5"/>
  <line x1="189" y1="30" x2="189" y2="124" stroke="{accent}" stroke-width="0.9" stroke-dasharray="2,3" opacity="0.7"/>
  <text x="195" y="42" font-family="'IBM Plex Mono', monospace" font-size="8.5" fill="{accent}">REGIME SHIFT</text>
  <text x="34" y="140" font-family="'IBM Plex Mono', monospace" font-size="9" fill="{muted}">ACI 95.0% COVERAGE · 1,712 OUT-OF-SAMPLE DAYS · BASEL GREEN</text>'''
    elif motif == "orderbook":
        bars = []
        for i in range(10):
            bh = 16 + i * 7.5
            x_bid = 198 - i * 16
            x_ask = 224 + i * 16
            bars.append(f'<rect x="{x_bid}" y="{118 - bh:.1f}" width="12" height="{bh:.1f}" rx="1.5" fill="{accent}" opacity="{0.22 + i * 0.06:.2f}"/>')
            bars.append(f'<rect x="{x_ask}" y="{118 - bh * 0.85:.1f}" width="12" height="{bh * 0.85:.1f}" rx="1.5" fill="{muted}" opacity="{0.18 + i * 0.05:.2f}"/>')
        art = f'''
  <line x1="36" y1="118" x2="394" y2="118" stroke="{rule}" stroke-width="1"/>
  <line x1="216" y1="28" x2="216" y2="122" stroke="{accent}" stroke-width="1" stroke-dasharray="2,3"/>
  {''.join(bars)}
  <text x="36" y="140" font-family="'IBM Plex Mono', monospace" font-size="9" fill="{muted}">RUST L3 CLOB · REVM AMM · HAWKES CHAOS · 5/5 SHA-256</text>'''
    else:
        art = f'''
  <rect x="44" y="42" width="118" height="68" rx="6" fill="{bg}" stroke="{ink}" stroke-width="1.2"/>
  <text x="103" y="72" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="11" fill="{ink}">1.72M</text>
  <text x="103" y="90" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="8.5" fill="{muted}">SPECIALIST</text>
  <line x1="168" y1="76" x2="256" y2="76" stroke="{accent}" stroke-width="1.4" stroke-dasharray="4,3"/>
  <text x="212" y="68" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="8.5" fill="{accent}">290× SMALLER</text>
  <rect x="262" y="34" width="126" height="84" rx="6" fill="{plate}" stroke="{muted}" stroke-width="1.1"/>
  <text x="325" y="72" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="11" fill="{muted}">494M</text>
  <text x="325" y="90" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="8.5" fill="{muted}">QWEN2.5 + LORA</text>
  <text x="44" y="140" font-family="'IBM Plex Mono', monospace" font-size="9" fill="{muted}">PYTORCH REPLICATION · 17-SCENE INTERACTIVE PROGRAMME</text>'''

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 432 162" width="432" height="162" role="img" aria-label="{escape(title)} — {escape(subtitle)}">
  <rect width="432" height="162" rx="8" fill="{bg}" stroke="{rule}" stroke-width="1"/>
  <text x="20" y="24" font-family="'IBM Plex Mono', monospace" font-size="10" fill="{accent}" font-weight="600">{escape(num)}</text>
  <text x="42" y="24" font-family="'IBM Plex Mono', monospace" font-size="10" fill="{muted}" letter-spacing="1.1">{escape(subtitle.upper())}</text>
  <line x1="20" y1="32" x2="412" y2="32" stroke="{rule}" stroke-width="0.8"/>
{art}
</svg>'''
    (ASSETS / f"card-a-{slug}-{theme}.svg").write_text(svg)


# ---------------------------------------------------------------------------
# DIRECTION B: THE WORKBENCH (Technical Workshop & Creative Hacker Aesthetic)
# ---------------------------------------------------------------------------

def generate_hero_b(theme="light"):
    if theme == "light":
        bg, ink, muted, rule, grid = "#F6F7F5", "#14171A", "#5C646D", "#D6DCE0", "#E7EBEE"
        a1, a2, a3 = "#D4522A", "#2E8B6E", "#3B72C4"
    else:
        bg, ink, muted, rule, grid = "#0E1114", "#E8ECEF", "#8B949E", "#262C34", "#171C22"
        a1, a2, a3 = "#E86F48", "#3FB98E", "#5892E6"

    # Engineering 24px grid lines
    grid_lines = []
    for x in range(24, 896, 24):
        grid_lines.append(f'<line x1="{x}" y1="0" x2="{x}" y2="270"/>')
    for y in range(24, 270, 24):
        grid_lines.append(f'<line x1="0" y1="{y}" x2="896" y2="{y}"/>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 896 270" width="896" height="270" role="img" aria-label="Priyanshu Mishra — Technical Workbench Hero with systems topology diagram">
  <rect width="896" height="270" rx="6" fill="{bg}" stroke="{rule}" stroke-width="1"/>
  <g stroke="{grid}" stroke-width="0.8">{''.join(grid_lines)}</g>

  <!-- Corner registration crosshairs -->
  <g stroke="{muted}" stroke-width="1">
    <path d="M 16,24 H 32 M 24,16 V 32"/>
    <path d="M 864,24 H 880 M 872,16 V 32"/>
    <path d="M 16,246 H 32 M 24,238 V 254"/>
    <path d="M 864,246 H 880 M 872,238 V 254"/>
  </g>

  <!-- Top telemetry strip -->
  <rect x="40" y="24" width="816" height="28" rx="3" fill="{bg}" stroke="{rule}" stroke-width="1"/>
  <circle cx="56" cy="38" r="3.5" fill="{a2}"/>
  <text x="68" y="42" font-family="'IBM Plex Mono', monospace" font-size="10.5" fill="{ink}" font-weight="600">PRIYANSHU MISHRA</text>
  <text x="218" y="42" font-family="'IBM Plex Mono', monospace" font-size="10.5" fill="{muted}">// INDEPENDENT WORKSHOP</text>
  <text x="844" y="42" text-anchor="end" font-family="'IBM Plex Mono', monospace" font-size="10" fill="{muted}">FRA · MSC FINTECH · REV 2026.12</text>

  <!-- Left main block -->
  <text x="44" y="106" font-family="'Space Grotesk', -apple-system, BlinkMacSystemFont, sans-serif" font-size="34" font-weight="700" fill="{ink}" letter-spacing="-0.8">Build systems to understand</text>
  <text x="44" y="144" font-family="'Space Grotesk', -apple-system, BlinkMacSystemFont, sans-serif" font-size="34" font-weight="700" fill="{ink}" letter-spacing="-0.8">how things actually work.</text>
  <text x="44" y="178" font-family="'IBM Plex Mono', monospace" font-size="11.5" fill="{muted}">Deterministic financial engines · multi-agent verification ·</text>
  <text x="44" y="198" font-family="'IBM Plex Mono', monospace" font-size="11.5" fill="{muted}">conformal risk forecasting · Rust market simulation · product tools</text>

  <!-- Spec pills -->
  <rect x="44" y="218" width="112" height="22" rx="3" fill="{bg}" stroke="{a1}" stroke-width="1"/>
  <text x="100" y="232.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="9.5" fill="{a1}">01 AI / AGENTS</text>
  <rect x="166" y="218" width="128" height="22" rx="3" fill="{bg}" stroke="{a2}" stroke-width="1"/>
  <text x="230" y="232.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="9.5" fill="{a2}">02 MARKETS / MATH</text>
  <rect x="304" y="218" width="126" height="22" rx="3" fill="{bg}" stroke="{a3}" stroke-width="1"/>
  <text x="367" y="232.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="9.5" fill="{a3}">03 SYSTEMS / PROD</text>

  <!-- Right systems topology schematic -->
  <rect x="556" y="70" width="300" height="170" rx="4" fill="{bg}" stroke="{rule}" stroke-width="1"/>
  <text x="570" y="88" font-family="'IBM Plex Mono', monospace" font-size="9" fill="{muted}">TOPOLOGY // ACTIVE BENCH</text>
  <line x1="556" y1="96" x2="856" y2="96" stroke="{rule}" stroke-width="0.8"/>

  <!-- Nodes & links -->
  <g stroke="{muted}" stroke-width="1" opacity="0.6">
    <line x1="612" y1="132" x2="706" y2="162"/>
    <line x1="612" y1="204" x2="706" y2="162"/>
    <line x1="706" y1="162" x2="800" y2="128"/>
    <line x1="706" y1="162" x2="800" y2="200"/>
    <line x1="612" y1="132" x2="800" y2="128" stroke-dasharray="3,3"/>
  </g>
  <rect x="574" y="118" width="76" height="26" rx="3" fill="{bg}" stroke="{a1}" stroke-width="1.2"/>
  <text x="612" y="134.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="9.5" fill="{ink}">CREDIT AI</text>
  <rect x="574" y="190" width="76" height="26" rx="3" fill="{bg}" stroke="{a2}" stroke-width="1.2"/>
  <text x="612" y="206.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="9.5" fill="{ink}">AEGIS RISK</text>
  <circle cx="706" cy="162" r="22" fill="{bg}" stroke="{ink}" stroke-width="1.3"/>
  <text x="706" y="165.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="9" fill="{ink}">KERNEL</text>
  <rect x="762" y="115" width="76" height="26" rx="3" fill="{bg}" stroke="{a3}" stroke-width="1.2"/>
  <text x="800" y="131.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="9.5" fill="{ink}">APEX SIM</text>
  <rect x="762" y="187" width="76" height="26" rx="3" fill="{bg}" stroke="{muted}" stroke-width="1.2"/>
  <text x="800" y="203.5" text-anchor="middle" font-family="'IBM Plex Mono', monospace" font-size="9.5" fill="{ink}">KODU PAY</text>
</svg>'''
    (ASSETS / f"hero-b-{theme}.svg").write_text(svg)


# ---------------------------------------------------------------------------
# DIRECTION C: THE FIELD NOTEBOOK (Digital Garden & Experimental Personal Index)
# ---------------------------------------------------------------------------

def generate_hero_c(theme="light"):
    if theme == "light":
        bg, ink, muted, rule = "#F7F4EC", "#1F241E", "#6F7268", "#E1DCD0"
        c1, c2, c3, c4 = "#3D6B54", "#C26142", "#49659E", "#B08338"
    else:
        bg, ink, muted, rule = "#131614", "#EAE6DC", "#94988E", "#282D29"
        c1, c2, c3, c4 = "#5B9A79", "#DE7D5D", "#6F8EC9", "#CE9F4F"

    streamlines = flow_field_streamlines(470, 26, 400, 236, nx=10, ny=7, steps=32, ds=6.8)
    s_svg = []
    palette = [c1, c2, c3, muted]
    for i, d in enumerate(streamlines):
        col = palette[i % len(palette)]
        s_svg.append(f'  <path d="{d}" fill="none" stroke="{col}" stroke-width="0.95" opacity="0.34" stroke-linecap="round"/>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 896 286" width="896" height="286" role="img" aria-label="Priyanshu Mishra — Digital Garden &amp; Field Notebook Hero with mathematical flow field">
  <rect width="896" height="286" rx="12" fill="{bg}" stroke="{rule}" stroke-width="1"/>

  <!-- Flow field on right half -->
  <clipPath id="ff-clip-{theme}">
    <rect x="470" y="20" width="404" height="246" rx="8"/>
  </clipPath>
  <g clip-path="url(#ff-clip-{theme})">
{chr(10).join(s_svg)}
  </g>

  <!-- Subtle conceptual attractors over flow field -->
  <g font-family="'IBM Plex Mono', monospace" font-size="9">
    <circle cx="556" cy="92" r="4" fill="{c2}"/>
    <text x="566" y="95" fill="{ink}">agents &amp; reasoning</text>
    <circle cx="688" cy="144" r="4" fill="{c1}"/>
    <text x="698" y="147" fill="{ink}">uncertainty &amp; risk</text>
    <circle cx="584" cy="208" r="4" fill="{c3}"/>
    <text x="594" y="211" fill="{ink}">markets &amp; simulation</text>
    <circle cx="754" cy="76" r="3.5" fill="{c4}"/>
    <text x="764" y="79" fill="{muted}">design &amp; craft</text>
  </g>

  <!-- Left open notebook introduction -->
  <text x="42" y="46" font-family="'IBM Plex Mono', monospace" font-size="10" letter-spacing="1.4" fill="{c1}">FIELD NOTEBOOK · FRANKFURT</text>
  <text x="42" y="100" font-family="'Inter', -apple-system, BlinkMacSystemFont, sans-serif" font-size="30" font-weight="600" fill="{ink}" letter-spacing="-0.6">Hey, I'm Priyanshu.</text>
  <text x="42" y="132" font-family="'Instrument Serif', Georgia, serif" font-style="italic" font-size="22" fill="{c2}">Notes, experiments, and working systems.</text>

  <text x="42" y="168" font-family="'Inter', -apple-system, BlinkMacSystemFont, sans-serif" font-size="13.5" fill="{muted}">I like figuring out how complex systems behave—then</text>
  <text x="42" y="189" font-family="'Inter', -apple-system, BlinkMacSystemFont, sans-serif" font-size="13.5" fill="{muted}">building small, inspectable things to test what I learned.</text>
  <text x="42" y="218" font-family="'Inter', -apple-system, BlinkMacSystemFont, sans-serif" font-size="12.5" fill="{muted}">MSc Financial Technology (Frankfurt) · BSc Engineering (NYU)</text>

  <line x1="42" y1="244" x2="438" y2="244" stroke="{rule}" stroke-width="1"/>
  <text x="42" y="264" font-family="'IBM Plex Mono', monospace" font-size="10" fill="{muted}">↳ scroll for selected threads, active experiments &amp; archive</text>
</svg>'''
    (ASSETS / f"hero-c-{theme}.svg").write_text(svg)


def generate_all_assets():
    for theme in ("light", "dark"):
        generate_hero_a(theme)
        generate_hero_b(theme)
        generate_hero_c(theme)
        generate_card_a("credit", "01", "Agentic Credit Platform", "Intelligent Systems", "#C45D3E" if theme == "light" else "#D97556", "dag", theme)
        generate_card_a("aegis", "02", "Aegis", "Markets & Mathematics", "#416B57" if theme == "light" else "#5E947A", "conformal", theme)
        generate_card_a("apex", "03", "Apex Arena", "Simulation & Systems", "#4867AA" if theme == "light" else "#6D8CD1", "orderbook", theme)
        generate_card_a("bwl", "04", "Better with Less Studio", "NLP & Small Models", "#A67C37" if theme == "light" else "#CCA052", "nlp", theme)


# ---------------------------------------------------------------------------
# INTERACTIVE HTML COMPARISON PREVIEW
# ---------------------------------------------------------------------------

def generate_html():
    html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>GitHub Profile Redesign — 3 Creative Directions Preview</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">
<style>
  :root {
    --gh-bg: #ffffff;
    --gh-canvas: #f6f8fa;
    --gh-border: #d0d7de;
    --gh-text: #1f2328;
    --gh-muted: #656d76;
    --gh-link: #0969da;
    --gh-code-bg: rgba(175,184,193,0.2);
    --toolbar-bg: #18181b;
    --toolbar-text: #f4f4f5;
  }
  [data-theme="dark"] {
    --gh-bg: #0d1117;
    --gh-canvas: #010409;
    --gh-border: #30363d;
    --gh-text: #e6edf3;
    --gh-muted: #8b949e;
    --gh-link: #58a6ff;
    --gh-code-bg: rgba(110,118,129,0.25);
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif;
    background: var(--gh-canvas);
    color: var(--gh-text);
    transition: background .2s, color .2s;
  }
  /* Floating studio toolbar */
  .studio-bar {
    position: sticky; top: 0; z-index: 50;
    background: var(--toolbar-bg); color: var(--toolbar-text);
    padding: 10px 20px; display: flex; flex-wrap: wrap; gap: 12px;
    align-items: center; justify-content: space-between;
    border-bottom: 1px solid #2e2e33;
    font-size: 13px;
  }
  .studio-bar .brand { font-family: 'IBM Plex Mono', monospace; font-size: 12px; letter-spacing: .06em; color: #d4d4d8; }
  .btn-group { display: inline-flex; background: #27272a; border-radius: 7px; padding: 3px; gap: 3px; }
  .btn {
    border: 0; background: transparent; color: #a1a1aa; padding: 6px 12px;
    border-radius: 5px; cursor: pointer; font-size: 12.5px; font-weight: 500;
    transition: all .15s;
  }
  .btn:hover { color: #fff; }
  .btn.active { background: #f4f1ea; color: #18181b; }
  .badge-rec { font-size: 10px; background: #c45d3e; color: #fff; padding: 1px 5px; border-radius: 4px; margin-left: 4px; vertical-align: middle; }

  /* Realistic GitHub Profile Frame */
  .viewport-shell {
    margin: 24px auto 64px;
    padding: 0 16px;
    max-width: 1280px;
    transition: max-width .25s ease;
  }
  .viewport-shell.mobile {
    max-width: 422px;
  }
  .gh-frame {
    background: var(--gh-bg);
    border: 1px solid var(--gh-border);
    border-radius: 10px;
    overflow: hidden;
    box-shadow: 0 8px 28px rgba(0,0,0,0.08);
  }
  .gh-header {
    background: var(--gh-canvas);
    border-bottom: 1px solid var(--gh-border);
    padding: 12px 24px;
    display: flex; align-items: center; justify-content: space-between;
    font-size: 13px; color: var(--gh-muted);
  }
  .gh-body {
    display: grid;
    grid-template-columns: 272px minmax(0, 1fr);
    gap: 28px;
    padding: 28px 28px 40px;
  }
  .viewport-shell.mobile .gh-body {
    grid-template-columns: 1fr;
    padding: 16px;
    gap: 20px;
  }
  .gh-sidebar { font-size: 14px; }
  .avatar-ph {
    width: 240px; height: 240px; border-radius: 50%;
    background: linear-gradient(135deg, #2b2d2a, #416b57);
    border: 1px solid var(--gh-border);
    display: flex; align-items: center; justify-content: center;
    color: #f4f1ea; font-family: 'Instrument Serif', serif; font-size: 56px;
    margin-bottom: 14px;
  }
  .viewport-shell.mobile .avatar-ph { width: 72px; height: 72px; font-size: 24px; }
  .gh-name { font-size: 22px; font-weight: 600; margin: 0; }
  .gh-login { font-size: 17px; color: var(--gh-muted); margin: 0 0 12px; font-weight: 300; }
  .gh-bio { font-size: 14px; line-height: 1.45; margin: 0 0 14px; }
  .gh-meta { list-style: none; padding: 0; margin: 0; font-size: 13px; color: var(--gh-muted); display: flex; flex-direction: column; gap: 6px; }

  /* Markdown README Box */
  .readme-box {
    border: 1px solid var(--gh-border);
    border-radius: 6px;
    padding: 24px 28px;
    background: var(--gh-bg);
  }
  .viewport-shell.mobile .readme-box { padding: 14px; }
  .readme-crumb {
    font-family: 'IBM Plex Mono', monospace; font-size: 12px; color: var(--gh-muted);
    margin-bottom: 16px;
  }
  .markdown-body { font-size: 15px; line-height: 1.6; }
  .markdown-body img { max-width: 100%; height: auto; display: block; }
  .markdown-body h2 {
    font-size: 1.25em; font-weight: 600; padding-bottom: 6px;
    border-bottom: 1px solid var(--gh-border); margin: 28px 0 14px;
  }
  .markdown-body h3 { font-size: 1.05em; font-weight: 600; margin: 16px 0 6px; }
  .markdown-body a { color: var(--gh-link); text-decoration: none; }
  .markdown-body a:hover { text-decoration: underline; }
  .markdown-body code {
    font-family: 'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 85%; padding: .2em .4em; border-radius: 4px; background: var(--gh-code-bg);
  }
  .markdown-body table { width: 100%; border-collapse: collapse; margin: 12px 0; }
  .markdown-body td, .markdown-body th {
    border: 1px solid var(--gh-border); padding: 10px 12px; vertical-align: top; text-align: left;
  }
  .card-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }
  .viewport-shell.mobile .card-grid { grid-template-columns: 1fr; }
  .card-cell {
    border: 1px solid var(--gh-border); border-radius: 8px; padding: 12px;
  }
  .card-meta { font-size: 12.5px; color: var(--gh-muted); margin: 6px 0; }
  .card-links { font-size: 13px; font-weight: 500; }
  .direction-pane { display: none; }
  .direction-pane.active { display: block; }
  .note-banner {
    margin: 14px 0 0; padding: 12px 16px; border-radius: 8px;
    border: 1px solid var(--gh-border); background: var(--gh-canvas);
    font-size: 13px; color: var(--gh-muted); line-height: 1.5;
  }
  .note-banner strong { color: var(--gh-text); }
</style>
</head>
<body data-theme="light">

<div class="studio-bar">
  <div class="brand">WORKSHOP REDESIGN // 3 CREATIVE DIRECTIONS</div>
  <div class="btn-group" id="dir-buttons">
    <button class="btn active" data-dir="a">A · The Monograph <span class="badge-rec">REC</span></button>
    <button class="btn" data-dir="b">B · The Workbench</button>
    <button class="btn" data-dir="c">C · The Field Notebook</button>
  </div>
  <div style="display:flex; gap:10px;">
    <div class="btn-group" id="theme-buttons">
      <button class="btn active" data-set-theme="light">GitHub Light</button>
      <button class="btn" data-set-theme="dark">GitHub Dark</button>
    </div>
    <div class="btn-group" id="vp-buttons">
      <button class="btn active" data-vp="desktop">Desktop 1440</button>
      <button class="btn" data-vp="mobile">Mobile 390</button>
    </div>
  </div>
</div>

<div class="viewport-shell" id="viewport">
  <div class="gh-frame">
    <div class="gh-header">
      <div><strong>github.com / priyanshu-mishra</strong> · Overview · Repositories (20)</div>
      <div id="active-label">Direction A — The Monograph (Warm Editorial)</div>
    </div>

    <div class="gh-body">
      <!-- Simulated Native GitHub Sidebar -->
      <aside class="gh-sidebar">
        <div class="avatar-ph">PM</div>
        <h1 class="gh-name">Priyanshu Mishra</h1>
        <p class="gh-login">priyanshu-mishra</p>
        <p class="gh-bio">Engineer by training, builder by nature. Exploring software, AI, financial markets, mathematics, and design.</p>
        <ul class="gh-meta">
          <li>Frankfurt School · NYU</li>
          <li>Frankfurt am Main, Germany</li>
          <li>https://priyanshumishra.com</li>
          <li>linkedin.com/in/priyanshu-mishra-</li>
        </ul>
      </aside>

      <!-- Simulated GitHub Profile README Container -->
      <main>
        <div class="readme-box">
          <div class="readme-crumb">priyanshu-mishra / README.md</div>

          <!-- ================= DIRECTION A ================= -->
          <article class="markdown-body direction-pane active" id="pane-a">
            <img class="theme-img" data-light="assets/hero-a-light.svg" data-dark="assets/hero-a-dark.svg" src="assets/hero-a-light.svg" alt="Direction A Monograph Hero"/>

            <p style="margin-top:18px;">
              Hey, I'm Priyanshu. I like understanding how systems work, exploring unfamiliar ideas, and building tangible things with what I learn. Currently studying Financial Technology in Frankfurt, after finishing my engineering degree at NYU.
            </p>

            <h2>Selected Work</h2>
            <div class="card-grid">
              <div class="card-cell">
                <img class="theme-img" data-light="assets/card-a-credit-light.svg" data-dark="assets/card-a-credit-dark.svg" src="assets/card-a-credit-light.svg" alt="Agentic Credit Platform"/>
                <h3>Agentic Credit Platform</h3>
                <p class="card-meta">Multi-agent credit research separating parallel LLM reasoning from deterministic Python <code>Decimal</code> SEC/ESEF math, 9-check verification, and human approval.</p>
                <div class="card-links"><a href="#">Repository</a> · <a href="#">Live Workbench</a> · <code>LangGraph</code> <code>FastAPI</code> <code>Next.js</code></div>
              </div>
              <div class="card-cell">
                <img class="theme-img" data-light="assets/card-a-aegis-light.svg" data-dark="assets/card-a-aegis-dark.svg" src="assets/card-a-aegis-light.svg" alt="Aegis"/>
                <h3>Aegis — Conformal Portfolio Risk</h3>
                <p class="card-meta">Adaptive conformal prediction around volatility and VaR forecasts, audited walk-forward across 1,712 unseen trading days (95.0% coverage; 0.93% 99% VaR breaches).</p>
                <div class="card-links"><a href="#">Repository</a> · <a href="#">Guided Study</a> · <code>Python</code> <code>Conformal</code> <code>Basel</code></div>
              </div>
              <div class="card-cell">
                <img class="theme-img" data-light="assets/card-a-apex-light.svg" data-dark="assets/card-a-apex-dark.svg" src="assets/card-a-apex-light.svg" alt="Apex Arena"/>
                <h3>Apex Arena</h3>
                <p class="card-meta">Deterministic Rust fixed-point L3 order book, embedded <code>revm</code> AMM, and Markov-Hawkes chaos engine for stress-testing AI trading agents.</p>
                <div class="card-links"><a href="#">Repository</a> · <a href="#">Live Arena</a> · <code>Rust</code> <code>revm</code> <code>PyO3</code> <code>MCP</code></div>
              </div>
              <div class="card-cell">
                <img class="theme-img" data-light="assets/card-a-bwl-light.svg" data-dark="assets/card-a-bwl-dark.svg" src="assets/card-a-bwl-light.svg" alt="Better with Less Studio"/>
                <h3>Better with Less Studio</h3>
                <p class="card-meta">Empirical replication of small specialist Transformers (1.5M–1.7M params) vs. Qwen2.5-0.5B on synthetic financial receipt understanding, with a 17-scene web programme.</p>
                <div class="card-links"><a href="#">Repository</a> · <a href="#">Interactive Demo</a> · <code>PyTorch</code> <code>NLP</code> <code>TypeScript</code></div>
              </div>
            </div>

            <h2>Other Explorations &amp; Archive</h2>
            <table>
              <thead><tr><th>Index</th><th>Project</th><th>What it explores</th></tr></thead>
              <tbody>
                <tr><td><code>05</code></td><td><strong><a href="#">Kodu</a></strong></td><td>Hybrid P2P payments bridging a PostgreSQL EUR double-entry ledger, bank rails, and multi-chain crypto.</td></tr>
                <tr><td><code>06</code></td><td><strong><a href="#">Auction Platform</a></strong></td><td>Real-time First-Price, Vickrey, English, and Dutch auction simulator with classroom mode.</td></tr>
                <tr><td><code>07</code></td><td><strong><a href="#">Ad Recommendation System</a></strong></td><td>Two-Tower neural network retrieval experiment with FastAPI inference.</td></tr>
                <tr><td><code>08</code></td><td><strong><a href="#">Design Innovation (NYUAD)</a></strong></td><td>Custom PCB design, 3D CAD enclosures, and embedded C++ firmware.</td></tr>
                <tr><td><code>09</code></td><td><strong><a href="#">Veritas</a></strong></td><td>Chrome extension comparing political news framing across sources (Mozilla Open Lab 2020).</td></tr>
              </tbody>
            </table>

            <h2>Elsewhere &amp; Away from the Keyboard</h2>
            <p>Outside engineering, I spend time on photography, music composition and production, Brazilian Jiu-Jitsu, and public speaking. You can find longer notes and work at <a href="#">priyanshumishra.com</a> or connect on <a href="#">LinkedIn</a>.</p>

            <div class="note-banner">
              <strong>Direction A — The Monograph (Recommended):</strong> Warm editorial paper &amp; ink foundation with restrained project accents, mathematical Lissajous hero, numbered 2-column visual plates, and clean Markdown index tables. Scales effortlessly from 1440px desktop to 390px mobile.
            </div>
          </article>

          <!-- ================= DIRECTION B ================= -->
          <article class="markdown-body direction-pane" id="pane-b">
            <img class="theme-img" data-light="assets/hero-b-light.svg" data-dark="assets/hero-b-dark.svg" src="assets/hero-b-light.svg" alt="Direction B Workbench Hero"/>

            <h2>Active Bench // Selected Systems</h2>
            <table>
              <thead><tr><th>ID</th><th>System</th><th>Architecture &amp; Scope</th><th>Links</th></tr></thead>
              <tbody>
                <tr>
                  <td><code>SYS-01</code></td>
                  <td><strong>Agentic Credit Platform</strong><br><sub>AI / Financial Kernel</sub></td>
                  <td>5-stage LangGraph multi-agent workflow over deterministic Python <code>Decimal</code> SEC/ESEF math, 9-check verifier, SHA-256 human approval gate (364 pytest + 10 E2E).</td>
                  <td><a href="#">Repo</a><br><a href="#">Live</a></td>
                </tr>
                <tr>
                  <td><code>SYS-02</code></td>
                  <td><strong>Aegis</strong><br><sub>Quantitative Risk</sub></td>
                  <td>Adaptive Conformal Inference for portfolio volatility &amp; VaR; audited walk-forward across 1,712 unseen trading days; 201 offline tests; nightly CI refresh.</td>
                  <td><a href="#">Repo</a><br><a href="#">Study</a></td>
                </tr>
                <tr>
                  <td><code>SYS-03</code></td>
                  <td><strong>Apex Arena</strong><br><sub>Rust Simulation</sub></td>
                  <td>Fixed-point Rust L3 order book + embedded <code>revm</code> AMM + Markov-Hawkes chaos engine + Python/MCP SDK; 5/5 identical SHA-256 replay proof.</td>
                  <td><a href="#">Repo</a><br><a href="#">Arena</a></td>
                </tr>
                <tr>
                  <td><code>SYS-04</code></td>
                  <td><strong>Better with Less Studio</strong><br><sub>Small-Model NLP</sub></td>
                  <td>PyTorch replication comparing 1.5M–1.7M specialist Transformers against Qwen2.5-0.5B + LoRA on synthetic bank receipts; 17-scene web programme.</td>
                  <td><a href="#">Repo</a><br><a href="#">Demo</a></td>
                </tr>
                <tr>
                  <td><code>SYS-05</code></td>
                  <td><strong>Kodu</strong><br><sub>Payments / Ledger</sub></td>
                  <td>Hybrid P2P payments uniting atomic PostgreSQL double-entry EUR books, bank rails, and Thirdweb multi-chain settlement.</td>
                  <td><a href="#">Repo</a></td>
                </tr>
              </tbody>
            </table>

            <h2>Secondary Builds &amp; Hardware</h2>
            <p><code>auction-platform</code> (real-time mechanism design simulator) · <code>Ad-Recommendation-System</code> (Two-Tower neural retrieval) · <code>Design-Innovation-NYUAD</code> (custom PCB + embedded C++) · <code>Veritas</code> (news bias Chrome extension) · <code>priyanshumishra.com</code></p>

            <h2>Profile Spec</h2>
            <p><strong>Education:</strong> MSc Financial Technology (Frankfurt School, 2025–2027) · BSc General/Computer Engineering (NYU, 2019–2024)<br>
            <strong>Offline:</strong> Photography · Music composition &amp; production · Brazilian Jiu-Jitsu · Public speaking<br>
            <strong>Links:</strong> <a href="#">priyanshumishra.com</a> · <a href="#">LinkedIn</a> · <a href="#">X</a></p>

            <div class="note-banner">
              <strong>Direction B — The Workbench:</strong> Drafting-grid schematic hero, tabular engineering spec layout, high information density, and zero ornament. Very strong for quant/systems hiring managers, slightly cooler and less personal than Direction A.
            </div>
          </article>

          <!-- ================= DIRECTION C ================= -->
          <article class="markdown-body direction-pane" id="pane-c">
            <img class="theme-img" data-light="assets/hero-c-light.svg" data-dark="assets/hero-c-dark.svg" src="assets/hero-c-light.svg" alt="Direction C Field Notebook Hero"/>

            <h2>Threads of Inquiry</h2>

            <p><strong>Can multi-agent AI write institutional credit research without inventing a single number?</strong><br>
            → <a href="#"><strong>Agentic Credit Platform</strong></a> (<a href="#">live workbench</a>) — splits parallel LangGraph reasoning from deterministic Python <code>Decimal</code> SEC/ESEF arithmetic, guarded by a 9-check verifier and SHA-256 human approval.</p>

            <p><strong>How do you make a portfolio risk model honest when the market regime breaks?</strong><br>
            → <a href="#"><strong>Aegis</strong></a> (<a href="#">guided study</a>) — wraps volatility and VaR forecasts in adaptive conformal prediction intervals and audits them walk-forward across 1,712 unseen trading days (including the 2020 crash).</p>

            <p><strong>What happens when you test AI trading agents against a market that actually fights back?</strong><br>
            → <a href="#"><strong>Apex Arena</strong></a> (<a href="#">live arena</a>) — a deterministic Rust L3 order book, embedded <code>revm</code> AMM, and Markov-Hawkes chaos engine with a 1-second reasoning barrier.</p>

            <p><strong>Can a 1.7M-parameter specialist read messy bank receipts as well as a model 290× larger?</strong><br>
            → <a href="#"><strong>Better with Less Studio</strong></a> (<a href="#">17-scene demo</a>) — a PyTorch replication and interactive web programme comparing tiny custom Transformers against Qwen2.5-0.5B.</p>

            <p><strong>What does a single payment interface look like across EUR ledgers, banks, and blockchains?</strong><br>
            → <a href="#"><strong>Kodu</strong></a> — a hybrid P2P payment app built on an atomic PostgreSQL double-entry ledger and multi-chain settlement.</p>

            <h2>Currently Exploring &amp; Smaller Rabbit Holes</h2>
            <ul>
              <li><strong>Mechanism design in the browser:</strong> <a href="#">auction-platform</a> — live First-Price, Vickrey, English, and Dutch auctions for classroom experiments.</li>
              <li><strong>Embedding retrieval:</strong> <a href="#">Ad-Recommendation-System</a> — Two-Tower neural network experiment.</li>
              <li><strong>Hardware &amp; earlier builds:</strong> <a href="#">Design-Innovation-NYUAD</a> (custom PCB + C++ firmware), <a href="#">Veritas</a> (news framing extension), <a href="#">Capstone-2023</a> (RLHF robot navigation design doc).</li>
            </ul>

            <h2>Away from the Keyboard</h2>
            <p>Photography, composing and producing music, Brazilian Jiu-Jitsu, and public speaking. More writing and projects live at <a href="#">priyanshumishra.com</a>.</p>

            <div class="note-banner">
              <strong>Direction C — The Field Notebook:</strong> Question-led digital garden with mathematical flow-field hero and essayistic rhythm. Warm, human, and unmistakable—though lighter on per-project visual artifacts unless paired with subtle thumbnails.
            </div>
          </article>

        </div>
      </main>
    </div>
  </div>
</div>

<script>
  const labels = {
    a: "Direction A — The Monograph (Warm Editorial & Independent Studio)",
    b: "Direction B — The Workbench (Technical Workshop & Precision Spec)",
    c: "Direction C — The Field Notebook (Digital Garden & Personal Index)"
  };
  let currentTheme = "light";

  function syncImages() {
    document.querySelectorAll(".theme-img").forEach(img => {
      img.src = img.dataset[currentTheme];
    });
  }

  document.querySelectorAll("#dir-buttons .btn").forEach(btn => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("#dir-buttons .btn").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      const dir = btn.dataset.dir;
      document.querySelectorAll(".direction-pane").forEach(p => p.classList.remove("active"));
      document.getElementById("pane-" + dir).classList.add("active");
      document.getElementById("active-label").textContent = labels[dir];
    });
  });

  document.querySelectorAll("#theme-buttons .btn").forEach(btn => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("#theme-buttons .btn").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      currentTheme = btn.dataset.setTheme;
      document.body.setAttribute("data-theme", currentTheme);
      syncImages();
    });
  });

  document.querySelectorAll("#vp-buttons .btn").forEach(btn => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("#vp-buttons .btn").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      document.getElementById("viewport").classList.toggle("mobile", btn.dataset.vp === "mobile");
    });
  });
</script>
</body>
</html>
'''
    (ROOT / "directions-compare.html").write_text(html)


if __name__ == "__main__":
    generate_all_assets()
    generate_html()
    print("Generated SVG prototypes and previews/directions-compare.html successfully.")
