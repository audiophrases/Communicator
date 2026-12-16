# Pixel Direct Style Guide

Pixel Direct is the 16-bit animated pixel-art picture style for **Communicator**, designed for high legibility on buttons across all modified Fitzgerald word-class colors.

## Individual semantic design

Every Pixel Direct GIF must be individually designed to convey its word through meaningful imagery and motion. Visual verification is temporarily postponed. At the teacher's request, the complete individually authored set is available locally and online as the opt-in Pixel Direct preview: 173 previously approved illustrations and 2,417 technically validated but visually unreviewed drafts. The preview manifest preserves the distinction between approved and rendered designs. Classic symbols remain the default and fallback. Rejected bulk conversions remain excluded. Run `python gif-samples/pixel_export_preview.py` after changing the staged designs or approvals, and commit the updated preview assets and manifests before starting the classroom release.

## Grid, Scale, and Export

* **Logical grid:** `80x80` pixels
* **Render scale:** `3x` nearest-neighbor (`240x240` output)
* **Animation:** 20 logical frames at 12 FPS by default; exact fixed-palette Pillow GIF encoding, with decoded pixel and timing verification. Consecutive identical frames may be merged without changing playback timing. See `PIXEL-DIRECT-REBUILD.md` for the approval workflow.
* **Outline pass:** 1-pixel `#1B1F2A` (`K`) ink outline around non-transparent pixels (`c.outline()`) so sprites stay readable against yellow, green, blue, orange, grey, purple, pink, and red button backgrounds

## Visual & Character Conventions

* **Diverse characters:** Mix boys and girls with varied hair styles (`boy`, `girl_bob`, `girl_buns`, `girl_ponytail`, `girl_curly`), hair colors, and skin tones (`S`/`s`/`L`, `E`/`e`).
* **Clear expressions & actions:** Use expressive eyes, brows, mouths, gestures, and directional arrows/badges (`?`, `!`, lightbulb) so abstract words, verbs, social words, and spatial concepts read immediately without clutter.
* **Consistency:** Keep recurring primitives (portraits, full-body figures, arrows, badges, props) aligned with the 10 core prototypes (`because`, `why`, `understand`, `remember`, `change`, `between`, `sorry`, `want`, `need`, `help`) as the set expands across board pages.
