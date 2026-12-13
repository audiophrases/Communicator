# Pixel Direct Style Guide

Pixel Direct is the 16-bit animated pixel-art picture style for **Communicator**, designed for high legibility on buttons across all modified Fitzgerald word-class colors.

## Grid, Scale, and Export

* **Logical grid:** `80x80` pixels
* **Render scale:** `3x` nearest-neighbor (`240x240` output)
* **Animation:** 20 frames at 12 FPS by default, exported as animated GIFs with `ffmpeg` (`palettegen` with `max_colors=64:reserve_transparent=1:stats_mode=diff` and `paletteuse=dither=none:diff_mode=rectangle`, `-gifflags -offsetting`)
* **Outline pass:** 1-pixel `#1B1F2A` (`K`) ink outline around non-transparent pixels (`c.outline()`) so sprites stay readable against yellow, green, blue, orange, grey, purple, pink, and red button backgrounds

## Visual & Character Conventions

* **Diverse characters:** Mix boys and girls with varied hair styles (`boy`, `girl_bob`, `girl_buns`, `girl_ponytail`, `girl_curly`), hair colors, and skin tones (`S`/`s`/`L`, `E`/`e`).
* **Clear expressions & actions:** Use expressive eyes, brows, mouths, gestures, and directional arrows/badges (`?`, `!`, lightbulb) so abstract words, verbs, social words, and spatial concepts read immediately without clutter.
* **Consistency:** Keep recurring primitives (portraits, full-body figures, arrows, badges, props) aligned with the 10 core prototypes (`because`, `why`, `understand`, `remember`, `change`, `between`, `sorry`, `want`, `need`, `help`) as the set expands across board pages.
