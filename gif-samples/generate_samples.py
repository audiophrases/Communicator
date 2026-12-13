import math
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from PIL import Image
import numpy as np
from playwright.sync_api import sync_playwright

OUT_DIR = Path(__file__).resolve().parent
SIZE = 200

def ease_in_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)

def ease_out_back(t: float) -> float:
    t = max(0.0, min(1.0, t))
    c1 = 1.70158
    c3 = c1 + 1.0
    return 1.0 + c3 * ((t - 1.0) ** 3) + c1 * ((t - 1.0) ** 2)

def pulse(t: float, center: float, width: float) -> float:
    d = abs(t - center)
    if d >= width:
        return 0.0
    return math.cos((d / width) * (math.pi / 2.0)) ** 2

# ---------------------------------------------------------------------------
# 1. BECAUSE (little / grey) - Style 1: Clean Modern Vector Flat-2.5D
# ---------------------------------------------------------------------------
def svg_because(f: int, n: int) -> str:
    t = f / n
    # Switch press phase: 0.05 -> 0.25 down, holds until 0.80, releases 0.80 -> 0.95
    if t < 0.05:
        press = 0.0
    elif t < 0.22:
        press = ease_in_out((t - 0.05) / 0.17)
    elif t < 0.80:
        press = 1.0
    elif t < 0.95:
        press = 1.0 - ease_in_out((t - 0.80) / 0.15)
    else:
        press = 0.0

    # Spark travels along wire from t=0.20 to t=0.45
    spark_t = max(0.0, min(1.0, (t - 0.20) / 0.25)) if 0.20 <= t <= 0.45 else -1.0

    # Bulb lit from t=0.40 to t=0.85
    if t < 0.38:
        lit = 0.0
    elif t < 0.48:
        lit = ease_out_back((t - 0.38) / 0.10)
    elif t < 0.80:
        lit = 1.0 + 0.06 * math.sin((t - 0.48) * 25.0)
    elif t < 0.92:
        lit = 1.0 - ease_in_out((t - 0.80) / 0.12)
    else:
        lit = 0.0
    lit_clamped = max(0.0, min(1.0, lit))

    finger_dx = press * 13.0
    finger_dy = press * 7.0
    rocker_tilt = -8.0 + press * 16.0

    # Wire path from (66, 114) to (134, 114)
    spark_x = 66 + spark_t * 68 if spark_t >= 0 else 0
    spark_y = 114 + math.sin(spark_t * math.pi) * 26 if spark_t >= 0 else 0

    bulb_fill = '#ffe047' if lit_clamped > 0.35 else '#dce5ec'
    glow_r = 28 + lit * 16
    ray_scale = max(0.0, lit)

    rays = ''
    if ray_scale > 0.05:
        for ang in [-135, -90, -45, 0, 180]:
            rad = math.radians(ang)
            r1 = 31
            r2 = 31 + 12 * ray_scale
            x1, y1 = 144 + math.cos(rad) * r1, 66 + math.sin(rad) * r1
            x2, y2 = 144 + math.cos(rad) * r2, 66 + math.sin(rad) * r2
            rays += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#f59e0b" stroke-width="5" stroke-linecap="round"/>'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 200 200">
      <!-- Curved cause-effect wire -->
      <path d="M 64 114 C 82 146, 118 146, 136 114" fill="none" stroke="#263238" stroke-width="6" stroke-linecap="round"/>
      <path d="M 64 114 C 82 146, 118 146, 136 114" fill="none" stroke="{'#ffb703' if lit_clamped > 0.2 else '#78909c'}" stroke-width="3" stroke-linecap="round"/>
      <!-- Causal arrow on wire -->
      <path d="M 96 131 L 106 138 L 96 145" fill="none" stroke="#263238" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>

      <!-- Wall Switch Plate -->
      <rect x="22" y="56" width="46" height="72" rx="10" fill="#f8fafc" stroke="#1e293b" stroke-width="4"/>
      <rect x="27" y="61" width="36" height="62" rx="6" fill="#e2e8f0"/>
      <!-- Rocker -->
      <g transform="translate(45, 92) rotate({rocker_tilt:.1f})">
        <rect x="-12" y="-20" width="24" height="40" rx="5" fill="{'#38bdf8' if press > 0.5 else '#94a3b8'}" stroke="#1e293b" stroke-width="3.5"/>
        <line x1="-7" y1="0" x2="7" y2="0" stroke="#1e293b" stroke-width="2.5" stroke-linecap="round"/>
      </g>

      <!-- Pressing Finger -->
      <g transform="translate({finger_dx:.1f}, {finger_dy:.1f})">
        <path d="M 4 128 L 24 102 Q 30 95 36 101 Q 41 106 36 113 L 28 124 L 38 122 Q 44 122 44 128 Q 44 134 38 135 L 34 136 Q 40 138 39 144 Q 38 149 32 149 L 12 152 Z" fill="#f4b896" stroke="#1e293b" stroke-width="3.5" stroke-linejoin="round"/>
      </g>

      <!-- Spark pulse -->
      {f'<circle cx="{spark_x:.1f}" cy="{spark_y:.1f}" r="7" fill="#ffbe0b" stroke="#1e293b" stroke-width="2.5"/>' if spark_t >= 0 else ''}

      <!-- Lightbulb -->
      {f'<circle cx="144" cy="66" r="{glow_r:.1f}" fill="#fde047" opacity="0.55"/>' if lit_clamped > 0.1 else ''}
      {rays}
      <path d="M 129 90 C 129 80, 118 76, 118 62 A 26 26 0 1 1 170 62 C 170 76, 159 80, 159 90 Z" fill="{bulb_fill}" stroke="#1e293b" stroke-width="4" stroke-linejoin="round"/>
      <!-- Filament -->
      <path d="M 137 90 L 137 72 L 141 66 L 144 72 L 147 66 L 151 72 L 151 90" fill="none" stroke="{'#d97706' if lit_clamped > 0.35 else '#64748b'}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Bulb Base -->
      <rect x="131" y="90" width="26" height="16" rx="4" fill="#64748b" stroke="#1e293b" stroke-width="3.5"/>
      <line x1="132" y1="96" x2="156" y2="96" stroke="#1e293b" stroke-width="2.5"/>
      <line x1="132" y1="101" x2="156" y2="101" stroke="#1e293b" stroke-width="2.5"/>
      <path d="M 137 106 L 151 106 L 148 113 L 140 113 Z" fill="#334155" stroke="#1e293b" stroke-width="3" stroke-linejoin="round"/>
    </svg>'''

# ---------------------------------------------------------------------------
# 2. WHY (question / purple) - Style 2: Expressive Character Mascot
# ---------------------------------------------------------------------------
def svg_why(f: int, n: int) -> str:
    t = f / n
    sway = math.sin(t * 2 * math.pi)
    lens_t = 0.5 - 0.5 * math.cos(t * 2 * math.pi)
    head_rot = sway * 6.0
    lens_x = 112 + lens_t * 24
    lens_y = 84 - lens_t * 28
    gear_rot = t * 360.0

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 200 200">
      <!-- Expressive Character Mascot -->
      <g transform="translate(74, 128) rotate({head_rot:.1f})">
        <!-- Shoulders -->
        <path d="M -42 54 C -42 28, 42 28, 42 54 Z" fill="#5c6bc0" stroke="#1e1b2e" stroke-width="4" stroke-linejoin="round"/>
        <!-- Cute round head -->
        <circle cx="0" cy="-8" r="40" fill="#ff9e6d" stroke="#1e1b2e" stroke-width="4"/>
        <!-- Hair tuft -->
        <path d="M -10 -47 Q -2 -62 8 -46 Q 18 -58 20 -42" fill="none" stroke="#1e1b2e" stroke-width="4.5" stroke-linecap="round"/>
        <!-- Big expressive eyes looking up-right -->
        <circle cx="-13" cy="-12" r="9" fill="#ffffff" stroke="#1e1b2e" stroke-width="3"/>
        <circle cx="14" cy="-12" r="9" fill="#ffffff" stroke="#1e1b2e" stroke-width="3"/>
        <circle cx="{-11 + lens_t * 3:.1f}" cy="{-14 - lens_t * 2:.1f}" r="4.5" fill="#1e1b2e"/>
        <circle cx="{16 + lens_t * 3:.1f}" cy="{-14 - lens_t * 2:.1f}" r="4.5" fill="#1e1b2e"/>
        <!-- Raised curious eyebrows -->
        <path d="M -22 -26 Q -13 -32 -5 -26" fill="none" stroke="#1e1b2e" stroke-width="3.5" stroke-linecap="round"/>
        <path d="M 6 -28 Q 15 -35 23 -27" fill="none" stroke="#1e1b2e" stroke-width="3.5" stroke-linecap="round"/>
        <!-- Curious 'hmm' mouth -->
        <path d="M -8 10 Q 2 6 10 12" fill="none" stroke="#1e1b2e" stroke-width="3.5" stroke-linecap="round"/>
        <!-- Hand scratching chin -->
        <circle cx="-8" cy="24" r="10" fill="#ffbe98" stroke="#1e1b2e" stroke-width="3.5"/>
      </g>

      <!-- Question mark & hidden cause gears -->
      <g transform="translate(142, 54)">
        <!-- Gears revealed when magnifying glass passes over -->
        <g opacity="{0.25 + 0.75 * lens_t:.2f}">
          <circle cx="-8" cy="-4" r="12" fill="#fbbf24" stroke="#1e1b2e" stroke-width="3" stroke-dasharray="5 3" transform="rotate({gear_rot:.1f} -8 -4)"/>
          <circle cx="-8" cy="-4" r="4" fill="#ffffff" stroke="#1e1b2e" stroke-width="2"/>
          <circle cx="11" cy="10" r="9" fill="#38bdf8" stroke="#1e1b2e" stroke-width="3" stroke-dasharray="4 3" transform="rotate({-gear_rot:.1f} 11 10)"/>
        </g>
        <!-- Bold Question Mark -->
        <path d="M -14 -20 C -14 -36, 16 -36, 16 -18 C 16 -6, 0 -4, 0 8" fill="none" stroke="#1e1b2e" stroke-width="11" stroke-linecap="round"/>
        <path d="M -14 -20 C -14 -36, 16 -36, 16 -18 C 16 -6, 0 -4, 0 8" fill="none" stroke="#9333ea" stroke-width="5.5" stroke-linecap="round"/>
        <circle cx="0" cy="21" r="5.5" fill="#9333ea" stroke="#1e1b2e" stroke-width="3"/>
      </g>

      <!-- Magnifying Glass sweeping up to inspect the WHY -->
      <g transform="translate({lens_x:.1f}, {lens_y:.1f}) rotate(-35)">
        <rect x="-4" y="22" width="8" height="28" rx="4" fill="#8d6e63" stroke="#1e1b2e" stroke-width="3.5"/>
        <circle cx="0" cy="0" r="22" fill="#e0f2fe" fill-opacity="0.45" stroke="#1e1b2e" stroke-width="5"/>
        <path d="M -11 -9 A 14 14 0 0 1 5 -13" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/>
      </g>
    </svg>'''

# ---------------------------------------------------------------------------
# 3. UNDERSTAND (verb / green) - Style 3: Die-Cut Pop Sticker
# ---------------------------------------------------------------------------
def svg_understand(f: int, n: int) -> str:
    t = f / n
    if t < 0.35:
        join = ease_in_out(t / 0.35)
    elif t < 0.80:
        join = 1.0
    else:
        join = 1.0 - ease_in_out((t - 0.80) / 0.20)

    sep = (1.0 - join) * 24.0
    spark = pulse(t, 0.45, 0.25)
    bounce = 1.0 + 0.08 * pulse(t, 0.38, 0.14)

    # Left piece + Right piece shapes
    left_d = "M 34 68 H 84 V 86 A 12 12 0 1 1 84 110 V 128 H 34 Z"
    right_d = "M 84 68 H 134 V 128 H 84 V 110 A 12 12 0 1 0 84 86 Z"

    rays = ''
    if spark > 0.05:
        for ang in [-130, -90, -50, 50, 90, 130]:
            rad = math.radians(ang)
            x1, y1 = 100 + math.cos(rad) * 44, 98 + math.sin(rad) * 44
            x2, y2 = 100 + math.cos(rad) * (44 + 16 * spark), 98 + math.sin(rad) * (44 + 16 * spark)
            rays += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#f59e0b" stroke-width="5" stroke-linecap="round"/>'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 200 200">
      <!-- Die-Cut Sticker Backing + Hard Offset Shadow -->
      <g transform="translate(100, 98) scale({bounce:.3f}) translate(-100, -98)">
        <!-- Offset shadow -->
        <g transform="translate(5, 6)">
          <path d="{left_d}" transform="translate({16 - sep:.1f}, 0)" fill="#111827" stroke="#111827" stroke-width="16" stroke-linejoin="round"/>
          <path d="{right_d}" transform="translate({16 + sep:.1f}, 0)" fill="#111827" stroke="#111827" stroke-width="16" stroke-linejoin="round"/>
        </g>
        <!-- White sticker border -->
        <g>
          <path d="{left_d}" transform="translate({16 - sep:.1f}, 0)" fill="#ffffff" stroke="#ffffff" stroke-width="16" stroke-linejoin="round"/>
          <path d="{right_d}" transform="translate({16 + sep:.1f}, 0)" fill="#ffffff" stroke="#ffffff" stroke-width="16" stroke-linejoin="round"/>
        </g>
        <!-- Colored Puzzle Pieces -->
        <path d="{left_d}" transform="translate({16 - sep:.1f}, 0)" fill="#38bdf8" stroke="#111827" stroke-width="4" stroke-linejoin="round"/>
        <path d="{right_d}" transform="translate({16 + sep:.1f}, 0)" fill="#fbbf24" stroke="#111827" stroke-width="4" stroke-linejoin="round"/>
        <!-- Cute connected smile across seam when joined -->
        {f'<path d="M 86 105 Q 100 118 114 105" fill="none" stroke="#111827" stroke-width="4" stroke-linecap="round"/><circle cx="76" cy="90" r="4" fill="#111827"/><circle cx="124" cy="90" r="4" fill="#111827"/>' if join > 0.7 else ''}
      </g>
      {rays}
    </svg>'''

# ---------------------------------------------------------------------------
# 4. REMEMBER (verb / green) - Style 4: Warm Storybook Paper-Cut
# ---------------------------------------------------------------------------
def svg_remember(f: int, n: int) -> str:
    t = f / n
    rise = 0.5 - 0.5 * math.cos(t * 2 * math.pi)
    star_y = 104 - rise * 48
    star_scale = 0.55 + rise * 0.55
    ring_r = 16 + rise * 22

    # 5-pointed star polygon
    pts = []
    for i in range(10):
        r = 22 if i % 2 == 0 else 10
        a = math.radians(-90 + i * 36)
        pts.append(f"{math.cos(a)*r:.1f},{math.sin(a)*r:.1f}")
    star_pts = ' '.join(pts)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 200 200">
      <!-- Head silhouette in warm paper-cut teal/navy -->
      <path d="M 54 176 L 54 148 C 40 140, 36 120, 42 104 C 34 100, 34 90, 44 84 C 46 52, 74 34, 108 38 C 142 42, 160 68, 154 102 C 150 124, 134 138, 122 144 L 122 176 Z" fill="#2a4d69" stroke="#182c3d" stroke-width="4" stroke-linejoin="round"/>
      <!-- Soft inner mind recess -->
      <ellipse cx="102" cy="88" rx="38" ry="34" fill="#4b86b4"/>
      <!-- Expanding memory ripple -->
      <circle cx="104" cy="{star_y:.1f}" r="{ring_r:.1f}" fill="none" stroke="#fef08a" stroke-width="3.5" opacity="{1.0 - rise * 0.65:.2f}"/>
      <!-- Rising golden memory star -->
      <g transform="translate(104, {star_y:.1f}) scale({star_scale:.2f}) rotate({rise * 25:.1f})">
        <polygon points="{star_pts}" fill="#ffd166" stroke="#7c2d12" stroke-width="3.5" stroke-linejoin="round"/>
        <circle cx="-5" cy="-3" r="2.5" fill="#7c2d12"/>
        <circle cx="5" cy="-3" r="2.5" fill="#7c2d12"/>
        <path d="M -4 4 Q 0 8 4 4" fill="none" stroke="#7c2d12" stroke-width="2.5" stroke-linecap="round"/>
      </g>
      <!-- Foreground layered cloud rim -->
      <path d="M 66 112 Q 84 102 102 112 Q 122 102 138 114 Q 130 132 102 132 Q 74 132 66 112 Z" fill="#adcbe3" stroke="#182c3d" stroke-width="3" stroke-linejoin="round"/>
    </svg>'''

# ---------------------------------------------------------------------------
# 5. CHANGE (verb / green) - Style 5: Kinetic Geometric Morph
# ---------------------------------------------------------------------------
def svg_change(f: int, n: int) -> str:
    t = f / n
    # Morph between square (m=0) and 5-star (m=1)
    if t < 0.40:
        m = ease_out_back(t / 0.40)
    elif t < 0.55:
        m = 1.0
    elif t < 0.90:
        m = 1.0 - ease_out_back((t - 0.55) / 0.35)
    else:
        m = 0.0
    m = max(0.0, min(1.12, m))

    # Interpolate 10 polar points between a rounded-feel square and a 5-point star
    pts = []
    rot = t * 180.0
    for i in range(10):
        ang = math.radians(-90 + i * 36)
        # Square radius along angle
        ca, sa = abs(math.cos(ang)), abs(math.sin(ang))
        r_sq = 34.0 / max(ca, sa, 0.001)
        r_sq = min(r_sq, 42.0)
        # Star radius
        r_st = 46.0 if i % 2 == 0 else 20.0
        r = r_sq * (1.0 - m) + r_st * m
        pts.append(f"{math.cos(ang)*r:.1f},{math.sin(ang)*r:.1f}")

    mc = max(0.0, min(1.0, m))
    # Blend color from blue (37, 99, 235) to coral (249, 115, 22)
    red = int(37 * (1 - mc) + 249 * mc)
    grn = int(99 * (1 - mc) + 115 * mc)
    blu = int(235 * (1 - mc) + 22 * mc)
    fill = f"rgb({red},{grn},{blu})"

    arrow_rot = t * 360.0
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 200 200">
      <!-- Orbiting transformation arrows -->
      <g transform="translate(100, 100) rotate({arrow_rot:.1f})">
        <path d="M -64 -16 A 66 66 0 0 1 56 -34" fill="none" stroke="#0f172a" stroke-width="5.5" stroke-linecap="round"/>
        <polygon points="64,-24 44,-30 56,-44" fill="#0f172a"/>
        <path d="M 64 16 A 66 66 0 0 1 -56 34" fill="none" stroke="#0f172a" stroke-width="5.5" stroke-linecap="round"/>
        <polygon points="-64,24 -44,30 -56,44" fill="#0f172a"/>
      </g>
      <!-- Morphing Center Shape -->
      <g transform="translate(100, 100) rotate({rot:.1f})">
        <polygon points="{' '.join(pts)}" fill="{fill}" stroke="#0f172a" stroke-width="4.5" stroke-linejoin="round"/>
        <circle cx="-9" cy="-4" r="3.5" fill="#ffffff"/>
        <circle cx="9" cy="-4" r="3.5" fill="#ffffff"/>
      </g>
    </svg>'''

# ---------------------------------------------------------------------------
# 6. BETWEEN (little / grey) - Style 6: Isometric 3D Toy Blocks & Sphere
# ---------------------------------------------------------------------------
def iso_cube(cx: float, cy: float, w: float, h: float, top_c: str, left_c: str, right_c: str) -> str:
    dx = w * 0.866
    dy = w * 0.5
    top = f"{cx},{cy-dy} {cx+dx},{cy} {cx},{cy+dy} {cx-dx},{cy}"
    left = f"{cx-dx},{cy} {cx},{cy+dy} {cx},{cy+dy+h} {cx-dx},{cy+h}"
    right = f"{cx},{cy+dy} {cx+dx},{cy} {cx+dx},{cy+h} {cx},{cy+dy+h}"
    return f'''<g stroke="#1e293b" stroke-width="3" stroke-linejoin="round">
      <polygon points="{top}" fill="{top_c}"/>
      <polygon points="{left}" fill="{left_c}"/>
      <polygon points="{right}" fill="{right_c}"/>
    </g>'''

def svg_between(f: int, n: int) -> str:
    t = f / n
    bounce = abs(math.sin(t * 2 * math.pi))
    spread = 4.0 * math.sin(t * 2 * math.pi)
    ball_y = 104 - bounce * 26
    sx = 1.0 + (1.0 - bounce) * 0.14
    sy = 1.0 - (1.0 - bounce) * 0.12

    left_block = iso_cube(44 - spread, 92, 28, 44, '#5eead4', '#14b8a6', '#0f766e')
    right_block = iso_cube(156 + spread, 92, 28, 44, '#5eead4', '#14b8a6', '#0f766e')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 200 200">
      {left_block}
      {right_block}
      <!-- Shadow under bouncing center sphere -->
      <ellipse cx="100" cy="132" rx="{16 - bounce * 6:.1f}" ry="{7 - bounce * 2.5:.1f}" fill="#334155" opacity="0.35"/>
      <!-- Glossy 3D Sphere BETWEEN the blocks -->
      <g transform="translate(100, {ball_y:.1f}) scale({sx:.2f}, {sy:.2f})">
        <circle cx="0" cy="0" r="20" fill="#f43f5e" stroke="#1e293b" stroke-width="3.5"/>
        <path d="M -12 8 A 16 16 0 0 0 14 -6 A 18 18 0 0 1 -12 8 Z" fill="#be123c"/>
        <ellipse cx="-6" cy="-7" rx="6" ry="4" transform="rotate(-25 -6 -7)" fill="#fda4af"/>
      </g>
      <!-- Inward relational arrows pointing to the center gap -->
      <path d="M 62 56 L 78 56 M 72 50 L 79 56 L 72 62" fill="none" stroke="#1e293b" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M 138 56 L 122 56 M 128 50 L 121 56 L 128 62" fill="none" stroke="#1e293b" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>'''

# ---------------------------------------------------------------------------
# 7. DIZZY (describe / blue) - Style 7: Hand-Drawn Comic Ink & Pastel Wash
# ---------------------------------------------------------------------------
def svg_dizzy(f: int, n: int) -> str:
    t = f / n
    ang = t * 2 * math.pi
    wobble_x = math.sin(ang) * 9.0
    wobble_rot = math.sin(ang) * 10.0
    eye_rot = t * 360.0

    # Orbiting stars (back and front of head)
    stars_back = ''
    stars_front = ''
    for idx in range(3):
        a = ang + idx * (2 * math.pi / 3)
        sx = 100 + math.cos(a) * 54
        sy = 46 + math.sin(a) * 14
        sc = 0.75 + 0.35 * ((math.sin(a) + 1) / 2)
        star_svg = f'''<g transform="translate({sx:.1f}, {sy:.1f}) scale({sc:.2f})">
          <polygon points="0,-11 3,-3 11,-3 5,2 7,10 0,5 -7,10 -5,2 -11,-3 -3,-3" fill="#fde047" stroke="#1e1b18" stroke-width="2.5" stroke-linejoin="round"/>
        </g>'''
        if math.sin(a) < 0:
            stars_back += star_svg
        else:
            stars_front += star_svg

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 200 200">
      {stars_back}
      <!-- Orbit ring -->
      <ellipse cx="100" cy="46" rx="54" ry="14" fill="none" stroke="#1e1b18" stroke-width="2.5" stroke-dasharray="7 6"/>
      <!-- Wobbling Head -->
      <g transform="translate({100 + wobble_x:.1f}, 116) rotate({wobble_rot:.1f})">
        <!-- Soft watercolor cheek wash -->
        <circle cx="0" cy="0" r="46" fill="#fde68a" stroke="#1e1b18" stroke-width="4"/>
        <circle cx="-26" cy="10" r="9" fill="#fda4af" opacity="0.75"/>
        <circle cx="26" cy="10" r="9" fill="#fda4af" opacity="0.75"/>
        <!-- Spinning Spiral Eyes -->
        <g transform="translate(-17, -6) rotate({eye_rot:.1f})">
          <circle cx="0" cy="0" r="12" fill="#ffffff" stroke="#1e1b18" stroke-width="3"/>
          <path d="M 0 0 C 3 0, 4 4, 0 5 C -5 6, -7 -1, -2 -6 C 4 -10, 10 -3, 8 4" fill="none" stroke="#1e1b18" stroke-width="2.5" stroke-linecap="round"/>
        </g>
        <g transform="translate(17, -6) rotate({-eye_rot:.1f})">
          <circle cx="0" cy="0" r="12" fill="#ffffff" stroke="#1e1b18" stroke-width="3"/>
          <path d="M 0 0 C 3 0, 4 4, 0 5 C -5 6, -7 -1, -2 -6 C 4 -10, 10 -3, 8 4" fill="none" stroke="#1e1b18" stroke-width="2.5" stroke-linecap="round"/>
        </g>
        <!-- Wavy dizzy mouth -->
        <path d="M -16 22 Q -8 15 0 22 Q 8 29 16 22" fill="none" stroke="#1e1b18" stroke-width="3.5" stroke-linecap="round"/>
      </g>
      {stars_front}
    </svg>'''

# ---------------------------------------------------------------------------
# 8. CHOICE (noun / orange) - Style 8: Crisp 16-Bit Pixel Art (50x50 -> 200x200)
# ---------------------------------------------------------------------------
def svg_choice(f: int, n: int) -> str:
    t = f / n
    # Hand moves left (t=0..0.35), right (0.35..0.70), selects right (0.70..1.0)
    if t < 0.35:
        hx = 14
        left_bob = -2
        right_bob = 0
        picked = False
    elif t < 0.65:
        hx = 34
        left_bob = 0
        right_bob = -2
        picked = False
    else:
        hx = 34
        left_bob = 0
        right_bob = -3
        picked = True

    def px_rect(x, y, w, h, c):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'

    parts = []
    # Left Option Card (Apple)
    ly = 10 + left_bob
    parts.append(px_rect(5, ly, 16, 18, '#1e293b'))
    parts.append(px_rect(6, ly+1, 14, 16, '#ffffff'))
    # Pixel Apple
    parts.append(px_rect(12, ly+3, 2, 2, '#15803d'))
    parts.append(px_rect(10, ly+5, 6, 8, '#ef4444'))
    parts.append(px_rect(9, ly+6, 8, 6, '#ef4444'))
    parts.append(px_rect(11, ly+6, 2, 2, '#fca5a5'))

    # Right Option Card (Book / Star)
    ry = 10 + right_bob
    border_col = '#f59e0b' if picked else '#1e293b'
    parts.append(px_rect(29, ry, 16, 18, border_col))
    parts.append(px_rect(30, ry+1, 14, 16, '#fef9c3' if picked else '#ffffff'))
    # Pixel Star
    parts.append(px_rect(36, ry+4, 2, 10, '#f59e0b'))
    parts.append(px_rect(33, ry+7, 8, 3, '#f59e0b'))
    parts.append(px_rect(34, ry+6, 6, 6, '#fbbf24'))

    # Pixel Sparkles when picked
    if picked:
        parts.append(px_rect(27, ry-2, 2, 2, '#f59e0b'))
        parts.append(px_rect(45, ry-2, 2, 2, '#f59e0b'))
        parts.append(px_rect(36, ry-4, 2, 2, '#f59e0b'))

    # Pixel Pointer Hand below cards
    hy = 31 if not picked else 29
    parts.append(px_rect(hx-1, hy, 3, 7, '#1e293b'))
    parts.append(px_rect(hx, hy+1, 1, 6, '#ffffff'))
    parts.append(px_rect(hx-3, hy+6, 8, 7, '#1e293b'))
    parts.append(px_rect(hx-2, hy+7, 6, 5, '#ffffff'))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 50 50" shape-rendering="crispEdges">
      {''.join(parts)}
    </svg>'''

# ---------------------------------------------------------------------------
# 9. GROW (verb / green) - Style 9: Soft Kawaii / Chibi Botanical
# ---------------------------------------------------------------------------
def svg_grow(f: int, n: int) -> str:
    t = f / n
    # Smooth growth cycle: 0 -> 0.70 grows tall & blooms, 0.70 -> 0.85 happy bounce, 0.85 -> 1.0 resets
    if t < 0.70:
        g = ease_in_out(t / 0.70)
    elif t < 0.86:
        g = 1.0
    else:
        g = 1.0 - ease_in_out((t - 0.86) / 0.14)

    stem_top = 122 - g * 64
    leaf_scale = max(0.1, min(1.0, (g - 0.15) / 0.55))
    bloom = max(0.0, min(1.1, ease_out_back(max(0.0, (g - 0.50) / 0.45))))

    petals = ''
    if bloom > 0.05:
        for i in range(6):
            a = math.radians(i * 60 + t * 30)
            px = 100 + math.cos(a) * 14 * bloom
            py = stem_top + math.sin(a) * 14 * bloom
            petals += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{10 * bloom:.1f}" fill="#f472b6" stroke="#4a3728" stroke-width="3"/>'
        petals += f'<circle cx="100" cy="{stem_top:.1f}" r="{9 * bloom:.1f}" fill="#fde047" stroke="#4a3728" stroke-width="3"/>'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 200 200">
      <!-- Upward growth chevron indicator -->
      <path d="M 152 96 L 162 84 L 172 96 M 152 76 L 162 64 L 172 76" fill="none" stroke="#15803d" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round" opacity="{0.3 + 0.7 * g:.2f}"/>

      <!-- Growing Stem -->
      <path d="M 100 124 Q 96 {(124 + stem_top)/2:.1f} 100 {stem_top:.1f}" fill="none" stroke="#22c55e" stroke-width="8" stroke-linecap="round"/>
      <path d="M 100 124 Q 96 {(124 + stem_top)/2:.1f} 100 {stem_top:.1f}" fill="none" stroke="#4a3728" stroke-width="3" stroke-linecap="round" stroke-dasharray="0 100"/>

      <!-- Left & Right Kawaii Leaves -->
      <g transform="translate(99, {122 - g * 34:.1f}) scale({leaf_scale:.2f})">
        <path d="M 0 0 C -18 -14, -34 -6, -32 8 C -20 14, -8 8, 0 0 Z" fill="#4ade80" stroke="#4a3728" stroke-width="3.5" stroke-linejoin="round"/>
      </g>
      <g transform="translate(101, {122 - g * 44:.1f}) scale({leaf_scale:.2f})">
        <path d="M 0 0 C 18 -14, 34 -6, 32 8 C 20 14, 8 8, 0 0 Z" fill="#4ade80" stroke="#4a3728" stroke-width="3.5" stroke-linejoin="round"/>
      </g>

      <!-- Flower Bloom -->
      {petals}

      <!-- Cute Smiling Terracotta Pot -->
      <path d="M 66 130 H 134 L 126 176 H 74 Z" fill="#e07a5f" stroke="#4a3728" stroke-width="4" stroke-linejoin="round"/>
      <rect x="60" y="120" width="80" height="13" rx="6" fill="#f29e85" stroke="#4a3728" stroke-width="4"/>
      <!-- Kawaii Face on Pot -->
      <circle cx="88" cy="150" r="3.5" fill="#4a3728"/>
      <circle cx="112" cy="150" r="3.5" fill="#4a3728"/>
      <circle cx="81" cy="155" r="4.5" fill="#f472b6" opacity="0.65"/>
      <circle cx="119" cy="155" r="4.5" fill="#f472b6" opacity="0.65"/>
      <path d="M 95 154 Q 100 160 105 154" fill="none" stroke="#4a3728" stroke-width="3" stroke-linecap="round"/>
    </svg>'''

# ---------------------------------------------------------------------------
# 10. SORRY (social / pink) - Style 10: Tactile Stitched Felt Stop-Motion
# ---------------------------------------------------------------------------
def svg_sorry(f: int, n: int) -> str:
    t = f / n
    if t < 0.35:
        mend = ease_in_out(t / 0.35)
    elif t < 0.80:
        mend = 1.0
    else:
        mend = 1.0 - ease_in_out((t - 0.80) / 0.20)

    split = (1.0 - mend) * 14.0
    bow = math.sin(t * 2 * math.pi) * 5.0

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 200 200">
      <g transform="translate(100, 102) rotate({bow:.1f}) translate(-100, -102)">
        <!-- Left Felt Heart Half -->
        <g transform="translate({-split:.1f}, 0)">
          <path d="M 100 66 C 88 46, 48 48, 48 84 C 48 116, 100 148, 100 148 L 95 122 L 105 104 L 94 86 Z" fill="#e11d48" stroke="#4c0519" stroke-width="4" stroke-linejoin="round"/>
          <!-- Felt stitch border -->
          <path d="M 92 70 C 82 54, 55 56, 55 84 C 55 110, 93 138, 93 138" fill="none" stroke="#fecdd3" stroke-width="2.5" stroke-dasharray="5 4" stroke-linecap="round"/>
        </g>
        <!-- Right Felt Heart Half -->
        <g transform="translate({split:.1f}, 0)">
          <path d="M 100 66 C 112 46, 152 48, 152 84 C 152 116, 100 148, 100 148 L 95 122 L 105 104 L 94 86 Z" fill="#f43f5e" stroke="#4c0519" stroke-width="4" stroke-linejoin="round"/>
          <path d="M 108 70 C 118 54, 145 56, 145 84 C 145 110, 107 138, 107 138" fill="none" stroke="#fecdd3" stroke-width="2.5" stroke-dasharray="5 4" stroke-linecap="round"/>
        </g>
        <!-- Mending Bandage / Stitch when brought together -->
        {f'<g transform="translate(100, 104) rotate(-22) scale({mend:.2f})"><rect x="-24" y="-11" width="48" height="22" rx="6" fill="#fde68a" stroke="#4c0519" stroke-width="3.5"/><rect x="-9" y="-10" width="18" height="20" fill="#fef3c7"/><circle cx="-15" cy="-4" r="1.8" fill="#92400e"/><circle cx="-15" cy="4" r="1.8" fill="#92400e"/><circle cx="15" cy="-4" r="1.8" fill="#92400e"/><circle cx="15" cy="4" r="1.8" fill="#92400e"/></g>' if mend > 0.25 else ''}
      </g>
      <!-- Gentle offering hands below -->
      <path d="M 36 146 Q 58 166 86 164" fill="none" stroke="#4c0519" stroke-width="9" stroke-linecap="round"/>
      <path d="M 36 146 Q 58 166 86 164" fill="none" stroke="#fcd5ce" stroke-width="4.5" stroke-linecap="round"/>
      <path d="M 164 146 Q 142 166 114 164" fill="none" stroke="#4c0519" stroke-width="9" stroke-linecap="round"/>
      <path d="M 164 146 Q 142 166 114 164" fill="none" stroke="#fcd5ce" stroke-width="4.5" stroke-linecap="round"/>
    </svg>'''

SAMPLES = [
    ("01_because_vector_flat.gif", "because", "little", "perquè", "Style 1: Modern Vector Flat-2.5D", svg_because, 24, 16),
    ("02_why_character_mascot.gif", "why", "question", "per què", "Style 2: Expressive Character Mascot", svg_why, 24, 16),
    ("03_understand_diecut_sticker.gif", "understand", "verb", "entendre", "Style 3: Die-Cut Pop Sticker (White Rim)", svg_understand, 24, 16),
    ("04_remember_storybook_papercut.gif", "remember", "verb", "recordar", "Style 4: Storybook Paper-Cut", svg_remember, 24, 16),
    ("05_change_kinetic_morph.gif", "change", "verb", "canviar", "Style 5: Kinetic Geometric Morph", svg_change, 28, 18),
    ("06_between_isometric_3d.gif", "between", "little", "entre", "Style 6: Isometric 3D Toy Blocks", svg_between, 24, 16),
    ("07_dizzy_ink_watercolor.gif", "dizzy", "describe", "marejat", "Style 7: Hand-Drawn Comic Ink & Wash", svg_dizzy, 24, 16),
    ("08_choice_pixel_art.gif", "choice", "noun", "elecció", "Style 8: Crisp 16-Bit Pixel Art", svg_choice, 20, 12),
    ("09_grow_kawaii_chibi.gif", "grow", "verb", "créixer / cultivar", "Style 9: Soft Kawaii / Chibi", svg_grow, 28, 16),
    ("10_sorry_felt_stopmotion.gif", "sorry", "social", "perdó / ho sento", "Style 10: Tactile Felt Stop-Motion", svg_sorry, 18, 10),
]

def build_gif(page, filename: str, fn, n_frames: int, fps: int, tmp_root: Path):
    frame_dir = tmp_root / filename.replace(".gif", "")
    frame_dir.mkdir(parents=True, exist_ok=True)

    for i in range(n_frames):
        svg = fn(i, n_frames)
        html = f"""<!doctype html><html><body style="margin:0;padding:0;width:{SIZE}px;height:{SIZE}px;background:transparent;overflow:hidden;">{svg}</body></html>"""
        page.set_content(html)
        raw_png = frame_dir / f"raw_{i:03d}.png"
        clean_png = frame_dir / f"frame_{i:03d}.png"
        page.screenshot(path=str(raw_png), omit_background=True)

        # Harden semi-transparent edges against dark/neutral ink so GIF 1-bit transparency has zero white halos
        im = Image.open(raw_png).convert("RGBA")
        arr = np.array(im, dtype=np.uint8)
        alpha = arr[:, :, 3]
        # Keep pixels with alpha >= 110 opaque; zero out faint anti-alias fringes
        mask = alpha >= 110
        arr[~mask] = [0, 0, 0, 0]
        arr[mask, 3] = 255
        Image.fromarray(arr, "RGBA").save(clean_png)

    out_gif = OUT_DIR / filename
    palette_png = frame_dir / "palette.png"
    # Generate palette reserving transparent color
    subprocess.run([
        "ffmpeg", "-y", "-framerate", str(fps), "-i", str(frame_dir / "frame_%03d.png"),
        "-vf", "palettegen=max_colors=128:reserve_transparent=1:stats_mode=diff",
        str(palette_png)
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    subprocess.run([
        "ffmpeg", "-y", "-framerate", str(fps), "-i", str(frame_dir / "frame_%03d.png"),
        "-i", str(palette_png),
        "-lavfi", "paletteuse=dither=bayer:bayer_scale=2:diff_mode=rectangle",
        "-gifflags", "-offsetting",
        str(out_gif)
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def write_gallery():
    cards = []
    for filename, word, kind, ca, style, _, _, _ in SAMPLES:
        cards.append(f'''
        <div class="card">
          <div class="key k-{kind}" title="{ca}">
            <div class="key-art"><img class="key-pic sym" src="{filename}" alt="{word}"></div>
            <div class="key-word">{word}</div>
          </div>
          <div class="meta">
            <div class="style-name">{style}</div>
            <div class="sub">Category: <code>{kind}</code> · Catalan: <i>{ca}</i> · File: <code>{filename}</code></div>
          </div>
        </div>''')

    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Communicator — 10 Animated Transparent GIF Style Prototypes</title>
<style>
  body {{ font-family: system-ui, "Segoe UI", Roboto, sans-serif; background: #f4f1ea; color: #1d2330; margin: 24px auto; max-width: 1120px; padding: 0 16px; }}
  h1 {{ margin: 0 0 6px; }}
  p.lead {{ color: #5b6475; margin: 0 0 20px; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(210px, 1fr)); gap: 16px; }}
  .card {{ background: #fff; border: 1px solid #d7d2c6; border-radius: 14px; padding: 12px; display: flex; flex-direction: column; gap: 10px; }}
  .key {{ border: 2px solid rgb(0 0 0 / .28); border-radius: 12px; height: 156px; padding: 6px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; }}
  .key-art {{ flex: 1 1 0; min-height: 0; width: 100%; display: flex; align-items: center; justify-content: center; }}
  .key-pic.sym {{ width: 100%; height: 100%; object-fit: contain; }}
  .key-word {{ font-weight: 700; font-size: 1.1rem; }}
  .k-person {{ background: #fff1a8; }}
  .k-verb {{ background: #bfe8c1; }}
  .k-describe {{ background: #bcdcfb; }}
  .k-noun {{ background: #ffd3a3; }}
  .k-little {{ background: #ececec; }}
  .k-question {{ background: #dccbf5; }}
  .k-social {{ background: #fbcfe0; }}
  .k-no {{ background: #f9b9b2; }}
  .style-name {{ font-weight: 700; font-size: .95rem; }}
  .sub {{ font-size: .8rem; color: #5b6475; margin-top: 3px; }}
</style>
</head>
<body>
  <h1>Communicator — 10 Animated Transparent GIF Prototypes</h1>
  <p class="lead">Rendered on actual modified Fitzgerald category button colours so transparency and legibility can be compared side by side.</p>
  <div class="grid">{''.join(cards)}</div>
</body>
</html>'''
    (OUT_DIR / "index.html").write_text(html, encoding="utf-8")

def main():
    tmp_root = Path(tempfile.mkdtemp(prefix="comm_gifs_"))
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": SIZE, "height": SIZE}, device_scale_factor=1)
            for filename, word, kind, ca, style, fn, n_frames, fps in SAMPLES:
                build_gif(page, filename, fn, n_frames, fps, tmp_root)
                out_path = OUT_DIR / filename
                im = Image.open(out_path)
                print(f"{filename:35s} -> {im.size} frames={getattr(im, 'n_frames', 1)} bytes={out_path.stat().st_size}")
            browser.close()
        write_gallery()
    finally:
        shutil.rmtree(tmp_root, ignore_errors=True)

if __name__ == "__main__":
    main()
