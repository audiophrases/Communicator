from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from PIL import Image

import generate_pixel_direct as base

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = Path(__file__).resolve().parent / "pixel-direct-set"


def slugify(word: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "_", word.lower()).strip("_")
    return slug or "item"


def collect_board_words() -> list[dict[str, str]]:
    vocab_text = (REPO_ROOT / "src" / "vocab.ts").read_text(encoding="utf-8")
    more_text = (REPO_ROOT / "src" / "vocabMore.ts").read_text(encoding="utf-8")

    entries: list[tuple[str, str, str, str]] = []

    core_match = re.search(r"const CORE: Word\[\] = \[(.*?)\];", vocab_text, re.S)
    if core_match:
        for kind, block in re.findall(r"\.\.\.row\('([^']+)',\s*`([^`]*)`\)", core_text := core_match.group(1)):
            for item in block.split("|"):
                parts = item.split("=")
                if len(parts) >= 2 and parts[0]:
                    entries.append((parts[0], kind, "core", parts[2] if len(parts) > 2 else ""))

    for page_id, body in re.findall(r"\{\s*id:\s*'([^']+)'[\s\S]*?words:\s*(?:\[|\s*withSymbols\([^)]+,\s*\[)([\s\S]*?)\]\s*\}", vocab_text):
        for kind, block in re.findall(r"row\('([^']+)',\s*`([^`]*)`\)", body):
            for item in block.split("|"):
                parts = item.split("=")
                if len(parts) >= 2 and parts[0]:
                    entries.append((parts[0], kind, page_id, parts[2] if len(parts) > 2 else ""))

    page_blocks = re.findall(r"^\s{4}([a-zA-Z0-9_-]+):\s*\[(.*?)^\s{4}\],?$", more_text, re.M | re.S)
    for page_id, block_list in page_blocks:
        for kind, block in re.findall(r"\['([^']+)',\s*`([^`]*)`\]", block_list):
            for item in block.split("|"):
                parts = item.split("=")
                if len(parts) >= 2 and parts[0]:
                    entries.append((parts[0], kind, page_id, parts[2] if len(parts) > 2 else ""))

    seen: dict[str, dict[str, object]] = {}
    for word, kind, page_id, ca in entries:
        key = word.lower()
        if key not in seen:
            seen[key] = {
                "word": word,
                "slug": slugify(word),
                "file": f"{slugify(word)}.gif",
                "kind": kind,
                "ca": ca,
                "pages": [page_id],
            }
        else:
            pages = seen[key]["pages"]
            assert isinstance(pages, list)
            if page_id not in pages:
                pages.append(page_id)

    return [item for _, item in sorted(seen.items(), key=lambda kv: str(kv[1]["slug"]))]


def draw_badge_card(c: base.Canvas, x: int, y: int, w: int, h: int, bg: str, sh: str, fg: str = "W"):
    c.rect(x, y, w, h, bg)
    c.rect(x, y + h - 3, w, 3, sh)
    c.rect(x + 1, y + 1, w - 2, 2, "W")
    c.rect(x + 3, y + 6, w - 6, 2, fg)
    c.rect(x + 3, y + 11, w - 8, 2, fg)


def draw_scene_frame(word: str, kind: str, idx: int, f: int, n: int) -> base.Canvas:
    t = f / n
    c = base.Canvas()
    bob = -2 if (0.2 <= t <= 0.8 and f % 6 < 3) else 0
    shift = int(((t * 2) % 1.0 - 0.5) * 8) if kind == "verb" else 0

    skins = [("S", "s"), ("E", "e")]
    hairs = ["H", "h", "A", "B", "P", "O"]
    shirts = [("B", "b"), ("G", "g"), ("R", "r"), ("P", "p"), ("O", "o"), ("C", "c")]
    styles = ["boy", "girl_bob", "girl_buns", "girl_ponytail", "girl_curly"]

    sk, sk_sh = skins[idx % len(skins)]
    hr = hairs[idx % len(hairs)]
    sh, sh_s = shirts[idx % len(shirts)]
    st = styles[idx % len(styles)]
    is_girl = st.startswith("girl_")

    if kind in ("person", "social", "question"):
        expr = "questioning" if kind == "question" else ("polite_need" if kind == "social" else "aha")
        base.draw_portrait(c, 36 + (shift // 2), 14 + bob, shirt=sh, shirt_sh=sh_s, hair=hr, hair_style=st, skin=sk, skin_sh=sk_sh, expr=expr)
        if kind == "question":
            base.draw_question_mark(c, 58, 12 + bob, "P")
        elif kind == "social":
            c.rect(24, 52 + bob, 10, 6, sh_s)
            c.rect(46, 52 + bob, 10, 6, sh_s)
            c.rect(35, 44 + bob, 10, 11, sk)
    elif kind == "verb":
        walk = 1 if f % 2 == 0 else -1
        base.draw_person(c, 36 + shift, 22 + bob, shirt=sh, shirt_sh=sh_s, hair=hr, girl=is_girl, skin=sk, skin_sh=sk_sh, expr="happy", arms="reach_l" if t >= 0.4 else "down", walk_phase=walk)
        base.draw_arrow_right(c, 52, 26 + bob, shaft=8, col="G")
    elif kind == "describe":
        base.draw_portrait(c, 32, 15 + bob, shirt=sh, shirt_sh=sh_s, hair=hr, hair_style=st, skin=sk, skin_sh=sk_sh, expr="aha" if t >= 0.35 else "neutral")
        c.rect(54, 24 + bob, 14, 14, "C")
        c.rect(56, 26 + bob, 10, 10, "W")
        c.rect(58, 30 + bob, 6, 2, "c")
        if t >= 0.35:
            c.rect(60, 28 + bob, 2, 6, "c")
    elif kind == "little":
        c.rect(14, 30, 18, 18, "N")
        c.rect(14, 45, 18, 3, "n")
        c.rect(48, 30 + bob, 18, 18, "B")
        c.rect(48, 45 + bob, 18, 3, "b")
        base.draw_arrow_right(c, 33, 34, shaft=6, col="O")
    elif kind == "no":
        draw_badge_card(c, 22, 22 + bob, 36, 36, "R", "r")
        c.rect(31, 38 + bob, 18, 4, "W")
    else:
        draw_badge_card(c, 20, 20 + bob, 40, 40, "T", "t")
        if idx % 2 == 0:
            base.draw_lightbulb(c, 40, 36 + bob, lit=t >= 0.3)

    c.outline()
    return c


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    catalog = collect_board_words()
    proto_map = {word.lower(): fn for _, word, _, _, _, fn in base.PROTOTYPES}

    tmp_root = Path(tempfile.mkdtemp(prefix="comm_pixel_set_"))
    manifest_items: list[dict[str, object]] = []
    try:
        for idx, item in enumerate(catalog):
            word = str(item["word"])
            filename = str(item["file"])
            kind = str(item["kind"])
            fn = proto_map.get(word.lower())
            source_type = "prototype"
            if fn is None:
                source_type = "generated"
                fn = lambda f, n, w=word, k=kind, i=idx: draw_scene_frame(w, k, i, f, n)

            base.OUT_DIR = OUT_DIR
            base.build_gif(filename, fn, tmp_root)
            out_path = OUT_DIR / filename
            im = Image.open(out_path)
            manifest_items.append({
                **item,
                "source": source_type,
                "width": im.size[0],
                "height": im.size[1],
                "frames": int(getattr(im, "n_frames", 1)),
                "bytes": int(out_path.stat().st_size),
            })
            if (idx + 1) % 50 == 0 or idx + 1 == len(catalog):
                print(f"Generated {idx + 1}/{len(catalog)}: {filename}", flush=True)
    finally:
        shutil.rmtree(tmp_root, ignore_errors=True)

    (OUT_DIR / "manifest.json").write_text(json.dumps(manifest_items, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Done. Total entries: {len(manifest_items)} -> {OUT_DIR}", flush=True)


if __name__ == "__main__":
    main()
