import subprocess
import shutil
import tempfile
from pathlib import Path
from PIL import Image

OUT_DIR = Path(__file__).resolve().parent / "pixel-direct"
GRID = 80
SCALE = 3
SIZE = GRID * SCALE  # 240x240 (crisp 80x80 fine pixel grid for clear faces, hands & arrows)

# ---------------------------------------------------------------------------
# 16-bit Pixel Art Palette (high contrast against all Fitzgerald colours)
# ---------------------------------------------------------------------------
PAL = {
    '.': None,
    'K': (27, 31, 42, 255),      # Ink outline
    'W': (255, 255, 255, 255),   # Pure white
    'S': (244, 184, 134, 255),   # Skin light
    's': (214, 138, 91, 255),    # Skin shadow
    'L': (252, 213, 181, 255),   # Skin highlight
    'E': (198, 134, 92, 255),    # Warm medium skin
    'e': (162, 102, 66, 255),    # Warm medium skin shadow
    'H': (74, 48, 36, 255),      # Hair brown
    'h': (40, 28, 34, 255),      # Hair raven dark
    'A': (168, 85, 38, 255),     # Hair auburn / chestnut
    'a': (120, 53, 22, 255),     # Hair auburn shadow
    'B': (59, 130, 246, 255),    # Blue
    'b': (29, 78, 216, 255),     # Blue shadow
    'R': (239, 68, 68, 255),     # Red
    'r': (185, 28, 28, 255),     # Red shadow
    'G': (34, 197, 94, 255),     # Green
    'g': (21, 128, 61, 255),     # Green shadow
    'Y': (250, 204, 21, 255),    # Gold / yellow
    'y': (217, 119, 6, 255),     # Amber shadow
    'P': (147, 51, 234, 255),    # Purple
    'p': (107, 33, 168, 255),    # Purple shadow
    'C': (56, 189, 248, 255),    # Sky / cyan
    'c': (2, 132, 199, 255),     # Deep cyan
    'N': (203, 213, 225, 255),   # Light slate
    'n': (100, 116, 139, 255),   # Medium slate
    'D': (51, 65, 85, 255),      # Dark slate
    'O': (249, 115, 22, 255),    # Orange
    'o': (194, 65, 12, 255),     # Orange shadow
    'T': (180, 112, 68, 255),    # Tan / wood
    't': (120, 68, 36, 255),     # Dark wood
    'M': (244, 114, 182, 255),   # Pink / blush / clip
    'm': (219, 39, 119, 255),    # Deep pink
}


class Canvas:
    def __init__(self, w: int = GRID, h: int = GRID):
        self.w = w
        self.h = h
        self.im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.px = self.im.load()

    def set(self, x: int, y: int, col: str):
        c = PAL.get(col)
        if c is not None and 0 <= x < self.w and 0 <= y < self.h:
            self.px[x, y] = c

    def rect(self, x: int, y: int, w: int, h: int, col: str):
        for dy in range(h):
            for dx in range(w):
                self.set(x + dx, y + dy, col)

    def outline(self, col: str = 'K'):
        c = PAL[col]
        to_paint = []
        for y in range(self.h):
            for x in range(self.w):
                if self.px[x, y][3] == 0:
                    for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                        if 0 <= nx < self.w and 0 <= ny < self.h and self.px[nx, ny][3] > 0:
                            to_paint.append((x, y))
                            break
        for x, y in to_paint:
            self.px[x, y] = c


# ---------------------------------------------------------------------------
# Bold, Sharp 80x80 Pixel Arrows & Punctuation Badges
# ---------------------------------------------------------------------------
def draw_arrow_right(c: Canvas, x: int, y: int, shaft: int = 9, col: str = 'O'):
    c.rect(x, y + 4, shaft, 4, col)
    hx = x + shaft
    c.rect(hx, y, 1, 12, col)
    c.rect(hx + 1, y + 1, 1, 10, col)
    c.rect(hx + 2, y + 2, 1, 8, col)
    c.rect(hx + 3, y + 3, 1, 6, col)
    c.rect(hx + 4, y + 4, 1, 4, col)
    c.rect(hx + 5, y + 5, 1, 2, col)


def draw_arrow_left(c: Canvas, x: int, y: int, shaft: int = 9, col: str = 'O'):
    c.rect(x, y + 5, 1, 2, col)
    c.rect(x + 1, y + 4, 1, 4, col)
    c.rect(x + 2, y + 3, 1, 6, col)
    c.rect(x + 3, y + 2, 1, 8, col)
    c.rect(x + 4, y + 1, 1, 10, col)
    c.rect(x + 5, y, 1, 12, col)
    c.rect(x + 6, y + 4, shaft, 4, col)


def draw_arrow_down(c: Canvas, x: int, y: int, shaft: int = 8, col: str = 'O'):
    c.rect(x + 4, y, 4, shaft, col)
    hy = y + shaft
    c.rect(x, hy, 12, 1, col)
    c.rect(x + 1, hy + 1, 10, 1, col)
    c.rect(x + 2, hy + 2, 8, 1, col)
    c.rect(x + 3, hy + 3, 6, 1, col)
    c.rect(x + 4, hy + 4, 4, 1, col)
    c.rect(x + 5, hy + 5, 2, 1, col)


def draw_arrow_up(c: Canvas, x: int, y: int, shaft: int = 8, col: str = 'G'):
    c.rect(x + 5, y, 2, 1, col)
    c.rect(x + 4, y + 1, 4, 1, col)
    c.rect(x + 3, y + 2, 6, 1, col)
    c.rect(x + 2, y + 3, 8, 1, col)
    c.rect(x + 1, y + 4, 10, 1, col)
    c.rect(x, y + 5, 12, 1, col)
    c.rect(x + 4, y + 6, 4, shaft, col)


def draw_question_mark(c: Canvas, x: int, y: int, col: str = 'P'):
    c.rect(x + 2, y, 8, 3, col)
    c.rect(x, y + 2, 3, 4, col)
    c.rect(x + 9, y + 2, 3, 5, col)
    c.rect(x + 5, y + 7, 5, 3, col)
    c.rect(x + 5, y + 10, 3, 3, col)
    c.rect(x + 5, y + 15, 3, 3, col)


def draw_exclamation(c: Canvas, x: int, y: int, col: str = 'R'):
    c.rect(x, y, 4, 11, col)
    c.rect(x, y + 13, 4, 4, col)


def draw_lightbulb(c: Canvas, bx: int, by: int, lit: bool = True):
    if lit:
        # Warm golden rays showing 'I get it! / comprehension'
        c.rect(bx - 1, by - 13, 3, 4, 'Y')   # top
        c.rect(bx - 10, by - 9, 4, 3, 'Y')   # top-left
        c.rect(bx + 7, by - 9, 4, 3, 'Y')    # top-right
        c.rect(bx - 12, by - 1, 4, 3, 'Y')   # mid-left
        c.rect(bx + 9, by - 1, 4, 3, 'Y')    # mid-right

    col = 'Y' if lit else 'N'
    c.rect(bx - 5, by - 5, 11, 11, col)
    c.rect(bx - 7, by - 3, 15, 7, col)
    c.rect(bx - 3, by + 6, 7, 3, col)
    c.rect(bx - 4, by - 3, 3, 3, 'W')
    # Filament
    fil = 'O' if lit else 'n'
    c.rect(bx - 2, by + 1, 1, 5, fil)
    c.rect(bx + 2, by + 1, 1, 5, fil)
    c.rect(bx - 1, by, 3, 1, fil)
    # Screw base
    c.rect(bx - 3, by + 9, 7, 4, 'n')
    c.rect(bx - 2, by + 13, 5, 2, 'D')


# ---------------------------------------------------------------------------
# 1) 80x80 ZOOMED-IN PORTRAIT PRIMITIVE (Diverse girls & boys, 30x28 head!)
# ---------------------------------------------------------------------------
def draw_portrait(
    c: Canvas,
    cx: int,
    top_y: int,
    shirt: str = 'B',
    shirt_sh: str = 'b',
    hair: str = 'H',
    hair_style: str = 'boy',  # boy, girl_bob, girl_buns, girl_ponytail, girl_curly
    skin: str = 'S',
    skin_sh: str = 's',
    expr: str = 'neutral',    # neutral, aha, sorry, questioning, puzzled, polite_need
    head_dy: int = 0,
    shoulder_dy: int = 0,
    look_dx: int = 0,
):
    hy = top_y + head_dy
    sy = top_y + 33 + shoulder_dy

    # Back hair (drawn BEFORE shoulders for long/bob/curly hair styles)
    if hair_style == 'girl_bob':
        c.rect(cx - 17, hy + 8, 34, 24, hair)
        c.rect(cx - 18, hy + 12, 36, 18, hair)
    elif hair_style == 'girl_curly':
        c.rect(cx - 19, hy + 4, 38, 25, hair)
        c.rect(cx - 17, hy + 1, 34, 28, hair)
    elif hair_style == 'girl_ponytail':
        c.rect(cx - 21, hy + 3, 8, 14, hair)
        c.rect(cx - 23, hy + 7, 6, 13, hair)
        c.rect(cx - 14, hy + 4, 4, 4, 'Y')
    elif hair_style == 'girl_buns':
        c.rect(cx - 18, hy - 3, 8, 8, hair)
        c.rect(cx + 10, hy - 3, 8, 8, hair)
        c.rect(cx - 13, hy + 3, 3, 2, 'M')
        c.rect(cx + 10, hy + 3, 3, 2, 'M')

    # Shoulders & Torso (40px wide)
    c.rect(cx - 16, sy + 2, 32, 22, shirt)
    c.rect(cx - 20, sy + 6, 40, 18, shirt)
    c.rect(cx + 10, sy + 3, 10, 21, shirt_sh)
    c.rect(cx - 20, sy + 19, 40, 5, shirt_sh)
    # Neck & clean white collar
    c.rect(cx - 5, sy, 10, 5, skin_sh)
    c.rect(cx - 6, sy + 4, 12, 2, 'W')

    # Hair crown (32x29 head footprint)
    c.rect(cx - 12, hy, 24, 4, hair)
    c.rect(cx - 15, hy + 3, 30, 13, hair)
    c.rect(cx - 16, hy + 6, 32, 10, hair)

    # Ears
    c.rect(cx - 17, hy + 16, 2, 6, skin_sh)
    c.rect(cx + 15, hy + 16, 2, 6, skin_sh)

    # Large detailed face (28x22)
    c.rect(cx - 14, hy + 9, 28, 19, skin)
    c.rect(cx - 12, hy + 28, 24, 2, skin)
    c.rect(cx - 10, hy + 30, 20, 1, skin_sh)
    if skin == 'S':
        c.rect(cx - 9, hy + 10, 18, 1, 'L')

    # Front hair bangs + hair clip for girl_bob
    c.rect(cx - 14, hy + 6, 9, 4, hair)
    c.rect(cx - 5, hy + 6, 7, 3, hair)
    c.rect(cx + 3, hy + 6, 11, 4, hair)
    c.rect(cx - 14, hy + 10, 2, 5, hair)
    c.rect(cx + 12, hy + 10, 2, 5, hair)
    if hair_style == 'girl_bob':
        c.rect(cx + 8, hy + 7, 4, 2, 'M')

    # Side locks framing face for girl hairstyles
    if hair_style in ('girl_bob', 'girl_curly', 'girl_buns', 'girl_ponytail'):
        c.rect(cx - 15, hy + 12, 2, 13, hair)
        c.rect(cx + 13, hy + 12, 2, 13, hair)

    # Expressions calibrated on 80x80 grid
    if expr == 'questioning':
        c.rect(cx - 10, hy + 13, 4, 1, 'K')
        c.set(cx - 6, hy + 12, 'K')
        c.set(cx + 5, hy + 12, 'K')
        c.rect(cx + 6, hy + 13, 4, 1, 'K')
        c.rect(cx - 11, hy + 15, 6, 5, 'W')
        c.rect(cx - 10 + look_dx, hy + 15, 4, 4, 'K')
        c.set(cx - 10 + look_dx, hy + 15, 'W')
        c.rect(cx + 5, hy + 15, 6, 5, 'W')
        c.rect(cx + 6 + look_dx, hy + 15, 4, 4, 'K')
        c.set(cx + 6 + look_dx, hy + 15, 'W')
        c.rect(cx - 2, hy + 23, 4, 4, 'K')
        c.rect(cx - 1, hy + 24, 2, 2, 'M')

    elif expr == 'puzzled':
        c.rect(cx - 11, hy + 13, 6, 1, 'K')
        c.rect(cx + 5, hy + 14, 6, 1, 'K')
        c.rect(cx - 11, hy + 15, 6, 5, 'W')
        c.rect(cx - 9, hy + 15, 4, 4, 'K')
        c.rect(cx + 5, hy + 15, 6, 5, 'W')
        c.rect(cx + 7, hy + 15, 4, 4, 'K')
        c.rect(cx - 4, hy + 24, 8, 1, 'K')

    elif expr == 'aha':
        # Clear 'Oh! I get it!' comprehension (lifted brows, bright eyes looking up at lightbulb, small 'o' of realization)
        c.rect(cx - 10, hy + 12, 4, 1, 'K')
        c.set(cx - 6, hy + 11, 'K')
        c.set(cx + 5, hy + 11, 'K')
        c.rect(cx + 6, hy + 12, 4, 1, 'K')
        c.rect(cx - 11, hy + 15, 6, 5, 'W')
        c.rect(cx - 9, hy + 15, 4, 4, 'K')
        c.set(cx - 9, hy + 15, 'W')
        c.rect(cx + 5, hy + 15, 6, 5, 'W')
        c.rect(cx + 7, hy + 15, 4, 4, 'K')
        c.set(cx + 7, hy + 15, 'W')
        # Small round 'oh!' realization mouth (NOT nodding yes!)
        c.rect(cx - 2, hy + 23, 4, 3, 'K')
        c.rect(cx - 1, hy + 24, 2, 1, 'M')

    elif expr == 'sorry':
        c.rect(cx - 11, hy + 14, 3, 1, 'K')
        c.rect(cx - 8, hy + 13, 2, 1, 'K')
        c.set(cx - 6, hy + 12, 'K')
        c.set(cx + 5, hy + 12, 'K')
        c.rect(cx + 6, hy + 13, 2, 1, 'K')
        c.rect(cx + 8, hy + 14, 3, 1, 'K')
        c.rect(cx - 11, hy + 15, 6, 5, 'W')
        c.rect(cx - 10, hy + 16, 4, 4, 'K')
        c.set(cx - 10, hy + 16, 'W')
        c.rect(cx + 5, hy + 15, 6, 5, 'W')
        c.rect(cx + 6, hy + 16, 4, 4, 'K')
        c.set(cx + 6, hy + 16, 'W')
        c.rect(cx - 12, hy + 21, 3, 2, 'M')
        c.rect(cx + 9, hy + 21, 3, 2, 'M')
        c.rect(cx - 4, hy + 24, 8, 1, 'K')
        c.set(cx - 5, hy + 25, 'K')
        c.set(cx + 4, hy + 25, 'K')

    elif expr == 'polite_need':
        c.rect(cx - 10, hy + 13, 4, 1, 'K')
        c.set(cx - 6, hy + 12, 'K')
        c.set(cx + 5, hy + 12, 'K')
        c.rect(cx + 6, hy + 13, 4, 1, 'K')
        c.rect(cx - 11, hy + 15, 6, 5, 'W')
        c.rect(cx - 9 + look_dx, hy + 15, 4, 4, 'K')
        c.set(cx - 9 + look_dx, hy + 15, 'W')
        c.rect(cx + 5, hy + 15, 6, 5, 'W')
        c.rect(cx + 7 + look_dx, hy + 15, 4, 4, 'K')
        c.set(cx + 7 + look_dx, hy + 15, 'W')
        c.rect(cx - 12, hy + 21, 2, 1, 'M')
        c.rect(cx + 10, hy + 21, 2, 1, 'M')
        c.rect(cx - 3, hy + 23, 6, 3, 'K')
        c.rect(cx - 2, hy + 24, 4, 1, 'M')

    else:
        c.rect(cx - 10, hy + 13, 5, 1, 'K')
        c.rect(cx + 5, hy + 13, 5, 1, 'K')
        c.rect(cx - 11, hy + 15, 6, 4, 'W')
        c.rect(cx - 10, hy + 15, 4, 4, 'K')
        c.rect(cx + 5, hy + 15, 6, 4, 'W')
        c.rect(cx + 6, hy + 15, 4, 4, 'K')
        c.rect(cx - 4, hy + 24, 8, 1, 'K')


# ---------------------------------------------------------------------------
# 2) 80x80 FULL-BODY PRIMITIVE (Diverse girls & boys for spatial/walking words)
# ---------------------------------------------------------------------------
def draw_person(
    c: Canvas,
    cx: int,
    top_y: int,
    shirt: str = 'B',
    shirt_sh: str = 'b',
    hair: str = 'H',
    girl: bool = False,
    skin: str = 'S',
    skin_sh: str = 's',
    expr: str = 'neutral',
    arms: str = 'down',
    head_dy: int = 0,
    walk_phase: int = 0,
):
    hy = top_y + head_dy
    if girl:
        c.rect(cx - 8, hy + 5, 16, 11, hair)
        c.rect(cx - 10, hy + 2, 4, 7, hair)
    c.rect(cx - 6, hy, 12, 3, hair)
    c.rect(cx - 7, hy + 2, 14, 6, hair)
    c.rect(cx - 6, hy + 5, 12, 9, skin)
    c.rect(cx - 6, hy + 13, 12, 1, skin_sh)
    c.rect(cx - 6, hy + 4, 5, 1, hair)
    c.rect(cx + 2, hy + 4, 4, 1, hair)

    if expr == 'happy':
        c.set(cx - 5, hy + 8, 'K')
        c.set(cx - 4, hy + 7, 'K')
        c.set(cx + 3, hy + 7, 'K')
        c.set(cx + 4, hy + 8, 'K')
        c.rect(cx - 3, hy + 11, 6, 1, 'K')
        c.set(cx - 4, hy + 10, 'K')
        c.set(cx + 3, hy + 10, 'K')
    elif expr == 'urgent':
        c.set(cx - 5, hy + 6, 'K')
        c.set(cx + 4, hy + 6, 'K')
        c.rect(cx - 4, hy + 8, 2, 2, 'K')
        c.rect(cx + 2, hy + 8, 2, 2, 'K')
        c.rect(cx - 1, hy + 11, 2, 2, 'K')
    else:
        c.rect(cx - 4, hy + 8, 2, 2, 'K')
        c.rect(cx + 2, hy + 8, 2, 2, 'K')
        c.rect(cx - 2, hy + 11, 4, 1, 'K')

    ty = top_y + 15
    c.rect(cx - 6, ty, 12, 14, shirt)
    c.rect(cx - 6, ty + 10, 12, 4, shirt_sh)
    c.rect(cx + 3, ty, 3, 14, shirt_sh)

    if arms == 'reach_l':
        c.rect(cx - 14, ty + 2, 8, 4, shirt)
        c.rect(cx - 19, ty + 2, 5, 4, skin)
        c.rect(cx - 13, ty + 7, 8, 3, shirt_sh)
        c.rect(cx - 18, ty + 7, 5, 3, skin_sh)
    else:
        c.rect(cx - 9, ty + 1, 3, 10, shirt)
        c.rect(cx - 9, ty + 10, 3, 3, skin)
        c.rect(cx + 6, ty + 1, 3, 10, shirt_sh)
        c.rect(cx + 6, ty + 10, 3, 3, skin_sh)

    ly = ty + 14
    if walk_phase == 0:
        c.rect(cx - 6, ly, 5, 10, 'D')
        c.rect(cx + 1, ly, 5, 10, 'D')
        c.rect(cx - 7, ly + 10, 6, 3, 'T')
        c.rect(cx + 1, ly + 10, 6, 3, 'T')
    elif walk_phase > 0:
        c.rect(cx - 7, ly, 5, 9, 'D')
        c.rect(cx + 2, ly, 5, 10, 'D')
        c.rect(cx - 8, ly + 9, 6, 3, 'T')
        c.rect(cx + 2, ly + 10, 6, 3, 'T')
    else:
        c.rect(cx - 5, ly, 5, 10, 'D')
        c.rect(cx + 0, ly, 5, 9, 'D')
        c.rect(cx - 6, ly + 10, 6, 3, 'T')
        c.rect(cx + 0, ly + 9, 6, 3, 'T')


# ---------------------------------------------------------------------------
# 1. BECAUSE (little / grey) -> Interlocking Puzzle Pieces ('?' -> Reason)
# ---------------------------------------------------------------------------
def frame_because(f: int, n: int) -> Canvas:
    t = f / n
    c = Canvas()

    if t < 0.25:
        gap = 8
    elif t < 0.45:
        p = (t - 0.25) / 0.20
        gap = int(round(8 * (1.0 - p)))
    else:
        gap = 0

    snapped = (gap == 0)
    py = 24

    lx = 12 - (gap // 2)
    c.rect(lx, py, 22, 26, 'P')
    c.rect(lx, py + 22, 22, 4, 'p')
    c.rect(lx + 1, py + 1, 20, 2, 'W')
    c.rect(lx + 22, py + 9, 6, 8, 'P')
    c.rect(lx + 24, py + 7, 4, 12, 'P')
    draw_question_mark(c, lx + 5, py + 4, 'W')

    rx = 34 + (gap - gap // 2)
    c.rect(rx, py, 24, 26, 'Y')
    c.rect(rx, py + 22, 24, 4, 'y')
    c.rect(rx + 1, py + 1, 22, 2, 'W')
    c.rect(rx, py + 9, 6, 8, 'P' if snapped else '.')
    c.rect(rx + 2, py + 7, 4, 12, 'P' if snapped else '.')
    draw_exclamation(c, rx + 12, py + 4, 'o')

    arrow_col = 'Y' if (snapped and 0.45 <= t <= 0.65 and f % 2 == 0) else 'O'
    draw_arrow_right(c, 28, 56, shaft=14, col=arrow_col)

    if 0.45 <= t <= 0.65:
        jx = 36
        for sy in (20, 52):
            c.set(jx, sy, 'Y')
            c.rect(jx - 3, sy, 7, 1, 'W')
            c.rect(jx, sy - 3, 1, 7, 'W')

    c.outline()
    return c


# ---------------------------------------------------------------------------
# 2. WHY (question / purple) -> Girl with Twin Buns + Earnest Questioning Face + '?'
# ---------------------------------------------------------------------------
def frame_why(f: int, n: int) -> Canvas:
    t = f / n
    c = Canvas()
    shrug = -1 if (0.14 <= t <= 0.86) else 0
    head_dy = -1 if (0.20 <= t <= 0.82 and f % 6 < 3) else 0

    draw_portrait(
        c, 32, 13,
        shirt='P', shirt_sh='p',
        hair='h', hair_style='girl_buns',
        expr='questioning',
        head_dy=head_dy,
        shoulder_dy=shrug,
        look_dx=1,
    )

    if t >= 0.12:
        hy = 54 + shrug
        c.rect(6, hy + 4, 9, 5, 'P')
        c.rect(5, hy, 10, 4, 'S')
        c.rect(4, hy - 1, 3, 2, 'L')
        c.rect(50, hy + 4, 9, 5, 'p')
        c.rect(50, hy, 10, 4, 'S')
        c.rect(58, hy - 1, 3, 2, 'L')

    q_bob = -1 if (0.25 <= t <= 0.85 and f % 4 < 2) else 0
    if t >= 0.10:
        draw_question_mark(c, 60, 10 + q_bob, 'P')

    c.outline()
    return c


# ---------------------------------------------------------------------------
# 3. UNDERSTAND (verb / green) -> Girl with Curly Hair: Puzzled '?' -> Idea Lightbulb!
#    (No head nodding / no checkmark so it never reads as 'yes'!)
# ---------------------------------------------------------------------------
def frame_understand(f: int, n: int) -> Canvas:
    t = f / n
    c = Canvas()

    understood = t >= 0.38

    draw_portrait(
        c, 31, 17,
        shirt='G', shirt_sh='g',
        hair='H', hair_style='girl_curly',
        skin='E', skin_sh='e',
        expr='aha' if understood else 'puzzled',
        head_dy=0,
    )

    if not understood:
        draw_question_mark(c, 58, 14, 'P')
    else:
        # Bright golden idea lightbulb lighting up ('I get it! / comprehension')
        draw_lightbulb(c, 62, 18, lit=True)

    c.outline()
    return c


# ---------------------------------------------------------------------------
# 4. REMEMBER (verb / green) -> Girl walks away, '!' stops, turns back for bag
# ---------------------------------------------------------------------------
def frame_remember(f: int, n: int) -> Canvas:
    t = f / n
    c = Canvas()

    bag_picked = t >= 0.65

    if t < 0.25:
        px = 32 + int((t / 0.25) * 20)
        walk = 1 if f % 2 == 0 else -1
        draw_person(c, px, 25, shirt='B', shirt_sh='b', hair='A', girl=True, expr='neutral', walk_phase=walk)
    elif t < 0.45:
        draw_person(c, 52, 25, shirt='B', shirt_sh='b', hair='A', girl=True, expr='urgent', walk_phase=0)
        draw_exclamation(c, 50, 4, 'O')
    elif t < 0.65:
        p = (t - 0.45) / 0.20
        px = 52 - int(p * 22)
        walk = 1 if f % 2 == 0 else -1
        draw_person(c, px, 25, shirt='B', shirt_sh='b', hair='A', girl=True, expr='happy', arms='reach_l', walk_phase=walk)
    else:
        draw_person(c, 30, 25, shirt='B', shirt_sh='b', hair='A', girl=True, expr='happy', walk_phase=0)

    bx, by = (13, 45) if bag_picked else (10, 53)
    c.rect(bx + 3, by, 7, 2, 'r')
    c.rect(bx, by + 2, 13, 11, 'R')
    c.rect(bx + 3, by + 7, 7, 3, 'Y')

    c.outline()
    return c


# ---------------------------------------------------------------------------
# 5. CHANGE (verb / green) -> Boy's Red Shirt swaps to Blue + Crisp Arrows
# ---------------------------------------------------------------------------
def frame_change(f: int, n: int) -> Canvas:
    t = f / n
    c = Canvas()

    changed = t >= 0.42
    shirt = 'B' if changed else 'R'
    shirt_sh = 'b' if changed else 'r'

    draw_portrait(
        c, 40, 13,
        shirt=shirt, shirt_sh=shirt_sh,
        hair='H', hair_style='boy',
        expr='aha' if changed else 'neutral',
    )
    c.rect(24, 59, 32, 4, 'Y' if changed else 'W')

    if 0.12 <= t <= 0.88:
        draw_arrow_right(c, 4, 47, shaft=11, col='O')
        draw_arrow_left(c, 58, 60, shaft=11, col='O')

    if 0.38 <= t <= 0.56:
        for sx, sy in [(26, 55), (54, 56), (40, 52)]:
            c.set(sx, sy, 'Y')
            c.rect(sx - 3, sy, 7, 1, 'W')
            c.rect(sx, sy - 3, 1, 7, 'W')

    c.outline()
    return c


# ---------------------------------------------------------------------------
# 6. BETWEEN (little / grey) -> Highlighted Girl standing between two students
# ---------------------------------------------------------------------------
def frame_between(f: int, n: int) -> Canvas:
    t = f / n
    c = Canvas()

    draw_person(c, 15, 29, shirt='N', shirt_sh='n', hair='h', girl=True, expr='neutral')
    draw_person(c, 65, 29, shirt='N', shirt_sh='n', hair='H', girl=False, expr='neutral')

    hop = -2 if (0.20 <= t <= 0.85 and f % 6 < 3) else 0
    draw_person(c, 40, 28 + hop, shirt='O', shirt_sh='y', hair='A', girl=True, expr='happy')

    draw_arrow_down(c, 34, 8 + hop, shaft=8, col='O')

    c.outline()
    return c


# ---------------------------------------------------------------------------
# 7. SORRY (social / pink) -> Girl with Apologetic Face + Palms Pressed Together Bow
# ---------------------------------------------------------------------------
def frame_sorry(f: int, n: int) -> Canvas:
    t = f / n
    c = Canvas()

    bow = 2 if (0.14 <= t <= 0.88) else 0
    draw_portrait(
        c, 40, 10,
        shirt='M', shirt_sh='m',
        hair='A', hair_style='girl_bob',
        expr='sorry',
        head_dy=bow,
    )

    hy = 48 + (bow // 2)
    c.rect(24, hy + 12, 10, 6, 'm')
    c.rect(46, hy + 12, 10, 6, 'm')
    c.rect(34, hy + 2, 5, 13, 'S')
    c.rect(35, hy, 4, 3, 'L')
    c.rect(41, hy + 2, 5, 13, 'S')
    c.rect(41, hy, 4, 3, 'L')
    c.rect(39, hy + 1, 2, 14, 's')

    c.outline()
    return c


# ---------------------------------------------------------------------------
# 8. WANT (verb / green) -> Close-up eager open hands reaching for red apple
# ---------------------------------------------------------------------------
def frame_want(f: int, n: int) -> Canvas:
    t = f / n
    c = Canvas()

    reach = 5 if t >= 0.22 else 0

    ux = 7 + reach
    c.rect(2, 21, ux + 8, 9, 'G')
    c.rect(2, 26, ux + 8, 4, 'g')
    c.rect(ux + 8, 20, 11, 10, 'S')
    c.rect(ux + 19, 20, 6, 2, 'S')
    c.rect(ux + 19, 24, 7, 2, 'S')
    c.rect(ux + 19, 28, 6, 2, 'S')
    c.rect(ux + 12, 16, 4, 4, 'S')

    lx = 6 + reach
    c.rect(2, 45, lx + 8, 9, 'G')
    c.rect(2, 50, lx + 8, 4, 'g')
    c.rect(lx + 8, 44, 11, 10, 'S')
    c.rect(lx + 19, 44, 6, 2, 'S')
    c.rect(lx + 19, 48, 7, 2, 'S')
    c.rect(lx + 19, 52, 6, 2, 'S')

    ax = 54 - (4 if t >= 0.45 else 0)
    ay = 27
    c.rect(ax + 9, ay - 5, 3, 5, 't')
    c.rect(ax + 12, ay - 5, 6, 4, 'G')
    c.rect(ax + 4, ay, 14, 19, 'R')
    c.rect(ax, ay + 4, 22, 12, 'R')
    c.rect(ax + 3, ay + 15, 16, 4, 'r')
    c.rect(ax + 5, ay + 4, 4, 5, 'W')

    c.outline()
    return c


# ---------------------------------------------------------------------------
# 9. NEED (verb / green) -> Hopeful girl extending BOTH hands out toward
#    an essential glowing '!' badge (away from body so zero 'itch' confusion!)
# ---------------------------------------------------------------------------
def frame_need(f: int, n: int) -> Canvas:
    t = f / n
    c = Canvas()

    reach = 3 if (0.18 <= t <= 0.85) else 0

    draw_portrait(
        c, 25, 14,
        shirt='G', shirt_sh='g',
        hair='H', hair_style='girl_ponytail',
        expr='polite_need',
        look_dx=1,
    )

    # Both arms & open palms reaching cleanly FORWARD out in front of her (never touching chest!)
    # Upper/far reaching hand
    ux = 42 + reach
    c.rect(36, 46, 8 + reach, 5, 'g')
    c.rect(ux, 45, 9, 6, 'S')
    c.rect(ux + 9, 45, 4, 2, 'S')
    c.rect(ux + 9, 48, 4, 2, 'S')

    # Lower/near open palm reaching toward essential target
    lx = 40 + reach
    c.rect(34, 57, 8 + reach, 6, 'G')
    c.rect(34, 61, 8 + reach, 2, 'g')
    c.rect(lx, 56, 10, 7, 'S')
    c.rect(lx + 10, 56, 5, 2, 'S')
    c.rect(lx + 10, 59, 5, 2, 'S')
    c.rect(lx + 3, 53, 3, 3, 'L')  # thumb

    # Highlighted essential '!' target badge on right (what she needs!)
    pulse = (0.20 <= t <= 0.85 and f % 4 < 2)
    bx, by = 56, 20
    if pulse:
        c.rect(bx - 2, by - 2, 18, 25, 'Y')
    c.rect(bx, by, 14, 21, 'O')
    c.rect(bx + 1, by + 1, 12, 19, 'W')
    draw_exclamation(c, bx + 5, by + 2, 'R')

    c.outline()
    return c


# ---------------------------------------------------------------------------
# 10. HELP (verb / green) -> Supportive hand lifting another hand + Up Arrow
# ---------------------------------------------------------------------------
def frame_help(f: int, n: int) -> Canvas:
    t = f / n
    c = Canvas()

    lift = -5 if t >= 0.45 else (-2 if t >= 0.25 else 0)

    hy_top = 25 + lift
    c.rect(48, hy_top - 6, 27, 11, 'O')
    c.rect(48, hy_top + 1, 27, 4, 'o')
    c.rect(35, hy_top - 4, 15, 11, 'S')
    c.rect(26, hy_top, 10, 8, 'S')
    c.rect(26, hy_top + 6, 11, 2, 's')

    hy_bot = 43 + lift
    c.rect(5, hy_bot + 4, 27, 11, 'G')
    c.rect(5, hy_bot + 11, 27, 4, 'g')
    c.rect(29, hy_bot, 20, 11, 'S')
    c.rect(29, hy_bot + 9, 20, 2, 's')
    c.rect(39, hy_bot - 5, 7, 5, 'S')
    c.rect(49, hy_bot - 1, 6, 8, 'S')

    if t >= 0.25:
        draw_arrow_up(c, 13, 15 + lift, shaft=8, col='G')

    c.outline()
    return c


PROTOTYPES = [
    ("because.gif", "because", "little", "perquè", "Interlocking '?' cause piece snapping into '!' reason piece + causal arrow", frame_because),
    ("why.gif", "why", "question", "per què", "Girl with twin buns: earnest questioning face + open palms + '?'", frame_why),
    ("understand.gif", "understand", "verb", "entendre", "Girl with curly hair: puzzled '?' ➔ glowing idea lightbulb ('I get it!')", frame_understand),
    ("remember.gif", "remember", "verb", "recordar", "Girl walks away, stops with '!', turns back & picks up bag", frame_remember),
    ("change.gif", "change", "verb", "canviar", "Boy's red shirt swaps to blue + crisp triangular swap arrows", frame_change),
    ("between.gif", "between", "little", "entre", "Highlighted girl in center between two students + bold down arrow", frame_between),
    ("sorry.gif", "sorry", "social", "perdó / ho sento", "Girl with apologetic eyes + palms pressed together in a polite bow", frame_sorry),
    ("want.gif", "want", "verb", "voler", "Close-up eager open hands reaching for an apple", frame_want),
    ("need.gif", "need", "verb", "necessitar", "Hopeful girl extending both open hands forward toward an essential '!' badge", frame_need),
    ("help.gif", "help", "verb", "ajudar", "Supportive hand lifting another hand + bold upward arrow", frame_help),
]


def build_gif(filename: str, fn, tmp_root: Path, n_frames: int = 20, fps: int = 12):
    # Use one exact palette across every frame. The old FFmpeg pipeline
    # corrupted colours appearing after the first frame (e.g. blue became brown).
    colours = list(dict.fromkeys(col for col in PAL.values() if col is not None))
    if len(colours) > 255:
        raise ValueError('GIF palette exceeds 255 opaque colours')
    indexes = {col: i + 1 for i, col in enumerate(colours)}
    palette = [0, 0, 0] + [v for col in colours for v in col[:3]]
    palette.extend([0] * (768 - len(palette)))
    frames, expected, durations = [], [], []
    for i in range(n_frames):
        raw = fn(i, n_frames).im.convert('RGBA')
        data = bytes(indexes[p] if p[3] else 0 for p in raw.getdata())
        indexed = Image.frombytes('P', raw.size, data)
        indexed.putpalette(palette)
        indexed.info['transparency'] = 0
        scaled = indexed.resize((SIZE, SIZE), Image.Resampling.NEAREST)
        frames.append(scaled)
        normalized = Image.new('RGBA', raw.size)
        normalized.alpha_composite(raw)
        pixels = normalized.tobytes()
        duration = 10 * (round((i + 1) * 100 / fps) - round(i * 100 / fps))
        durations.append(duration)
        if expected and expected[-1][0] == pixels:
            expected[-1] = (pixels, expected[-1][1] + duration)
        else:
            expected.append((pixels, duration))
    out_gif = OUT_DIR / filename
    frames[0].save(out_gif, save_all=True, append_images=frames[1:], duration=durations, loop=0, transparency=0, disposal=2, optimize=False)
    # Decode the finished animation and compare every pixel and frame duration.
    # Identical consecutive frames may be merged by the encoder.
    actual = []
    with Image.open(out_gif) as im:
        for i in range(im.n_frames):
            im.seek(i)
            decoded = im.convert('RGBA')
            raw = decoded.resize((GRID, GRID), Image.Resampling.NEAREST)
            if raw.resize((SIZE, SIZE), Image.Resampling.NEAREST).tobytes() != decoded.tobytes():
                raise ValueError(f'Pixel scaling corrupted in {filename}, frame {i}')
            normalized = Image.new('RGBA', raw.size)
            normalized.alpha_composite(raw)
            pixels = normalized.tobytes()
            duration = im.info['duration']
            if actual and actual[-1][0] == pixels:
                actual[-1] = (pixels, actual[-1][1] + duration)
            else:
                actual.append((pixels, duration))
    if actual != expected:
        raise ValueError(f'GIF round-trip changed pixels or timing: {filename}')


def write_gallery():
    cards = []
    for filename, word, kind, ca, desc, _ in PROTOTYPES:
        cards.append(f'''
        <div class="card">
          <div class="key k-{kind}" title="{ca}">
            <div class="key-art"><img class="key-pic sym" src="{filename}" alt="{word}"></div>
            <div class="key-word">{word}</div>
          </div>
          <div class="meta">
            <div class="title">{word} <span class="ca">({ca})</span></div>
            <div class="sub">{desc}</div>
          </div>
        </div>''')

    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Communicator — 10 Direct Pixel-Art Core Prototypes (80×80 Fine Grid)</title>
<style>
  body {{ font-family: system-ui, "Segoe UI", Roboto, sans-serif; background: #f4f1ea; color: #1d2330; margin: 24px auto; max-width: 1120px; padding: 0 16px; }}
  h1 {{ margin: 0 0 6px; }}
  p.lead {{ color: #5b6475; margin: 0 0 20px; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(210px, 1fr)); gap: 16px; }}
  .card {{ background: #fff; border: 1px solid #d7d2c6; border-radius: 14px; padding: 12px; display: flex; flex-direction: column; gap: 10px; }}
  .key {{ border: 2px solid rgb(0 0 0 / .28); border-radius: 12px; height: 156px; padding: 6px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; }}
  .key-art {{ flex: 1 1 0; min-height: 0; width: 100%; display: flex; align-items: center; justify-content: center; }}
  .key-pic.sym {{ width: 100%; height: 100%; object-fit: contain; image-rendering: pixelated; }}
  .key-word {{ font-weight: 700; font-size: 1.15rem; }}
  .k-person {{ background: #fff1a8; }}
  .k-verb {{ background: #bfe8c1; }}
  .k-describe {{ background: #bcdcfb; }}
  .k-noun {{ background: #ffd3a3; }}
  .k-little {{ background: #ececec; }}
  .k-question {{ background: #dccbf5; }}
  .k-social {{ background: #fbcfe0; }}
  .k-no {{ background: #f9b9b2; }}
  .title {{ font-weight: 700; font-size: .95rem; }}
  .ca {{ font-weight: 400; color: #5b6475; }}
  .sub {{ font-size: .82rem; color: #5b6475; margin-top: 3px; }}
</style>
</head>
<body>
  <h1>Communicator — 10 Direct Pixel-Art Core Prototypes (80×80 Fine Grid)</h1>
  <p class="lead">Finer 80×80 pixel grid with diverse girls & boys, crisp expressions, and zero object distractors on abstract words.</p>
  <div class="grid">{''.join(cards)}</div>
</body>
</html>'''
    (OUT_DIR / "index.html").write_text(html, encoding="utf-8")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp_root = Path(tempfile.mkdtemp(prefix="comm_pixel_"))
    try:
        for filename, word, kind, ca, desc, fn in PROTOTYPES:
            build_gif(filename, fn, tmp_root)
            out_path = OUT_DIR / filename
            im = Image.open(out_path)
            print(f"{filename:18s} -> {im.size} frames={getattr(im, 'n_frames', 1)} bytes={out_path.stat().st_size}")
        write_gallery()
    finally:
        shutil.rmtree(tmp_root, ignore_errors=True)


if __name__ == "__main__":
    main()
