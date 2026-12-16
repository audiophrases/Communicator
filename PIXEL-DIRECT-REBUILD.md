# Pixel Direct 2.0 — quality-first rebuild

## Revised workflow — 15 December 2026

Quality remains the priority. The teacher clarified that only visual verification is postponed, not individual semantic design. Every remaining word must receive a separately authored illustration with meaningful animation. Reuse drawing primitives where appropriate, but never substitute rasterized existing symbols, bouncing emoji, generic category templates or word labels for semantic design.

The previous automated conversion was a misunderstanding and is rejected as a completion method. Its files are archived outside production. Preserve the 173 previously approved illustrations and all existing manual drafts and review records.

Continue creating and technically validating custom scenes in batches. Save rendered GIFs, manifests, contact sheets and pending review records for later inspection. No fabricated review scores or automatic visual approvals. The live board retains approved illustrations and classic fallback pictures until the pending designs are reviewed.

The rules below remain in force, except that visual inspection is deferred to a separate later phase.

## Opt-in preview release — 16 December 2026

The teacher subsequently requested the complete new set on both the classroom laptop and the hosted online board. All 2,590 individually authored GIFs are included in the selectable Pixel Direct preview, with Classic symbols remaining the default and fallback.

The 173 approved assets and 2,417 rendered drafts retain their respective review statuses. Making drafts available for preview is not visual approval. Rejected bulk conversions remain excluded.

Both asset directories are tracked by Git and included in the online release fingerprint. Running classroom.bat from the current, clean main checkout after pushing to origin/main builds both sets and uses the existing authenticated online-release mechanism. Python is not required for normal classroom builds. Detailed staging galleries and review files remain local and are not deployed.

## Drafting completed — 16 December 2026 (historical checkpoint)

All 2,590 catalog entries now have individually authored semantic animation designs. No planned or needs_revision entries remain; the six previously rejected core concepts have revised candidates awaiting inspection.

| Status | Entries |
| --- | ---: |
| Previously approved | 173 |
| Rendered, pending visual and semantic review | 2,417 |
| Planned | 0 |
| Awaiting a revised draft | 0 |
| Total | 2,590 |

The full technical audit passed for all 2,590 current assets, with no duplicate filenames, binary hashes or decoded animation hashes. Production build passed, all 49 application tests passed, lint reported zero errors and one existing React Fast Refresh warning, and git diff --check passed. Production still bundles exactly 173 approved GIFs.

Drafting coverage is 100%; approval coverage is 6.68%. Technical uniqueness does not establish semantic clarity or visual quality. The 2,417 pending designs require actual visual inspection, including motion, anatomy, clipping, small-size readability, ambiguous word senses, grammatical distinctions, and the accuracy of foreign-language lettering and sign-language illustrations. No learner comprehension trial has been conducted.

The next phase is visual review and selective publication. Continue using the existing approval gate and preserve the classic fallback for unapproved designs. The manually authored scene sources, catalog, staged GIFs and pending review records must be retained. Staging is intentionally excluded from production and Git. No commit, push or deployment has been performed during this drafting checkpoint.

## Non-negotiable rules
- Meaning first. Every scene must depict a specific concept, not its grammatical class or an arbitrary character.
- Reuse drawing primitives, never generic semantic placeholders. No registered scene means no GIF.
- Work in batches of 3–8 difficult or 8–15 concrete words; smaller when needed. No production quota.
- Review actual rendered GIFs, multiple frames, small-size legibility and contrasts. Do not equate technical uniqueness with meaning.
- Only explicitly reviewed, approved assets enter the live manifest. A rejected or ambiguous image stays classic. No automatic approval.
- Preserve classic symbols, custom images and emojis. Do not change vocabulary positions or translations during artwork production.
- Keep the 2,589 original GIFs and their manifest intact in `gif-samples/pixel-direct-set/` (legacy snapshot, Git commit e959521). Do not serve them as the new theme.

## Audit and baseline
Legacy manifest: 2,590 entries; 2,589 files; 112 distinct binary hashes. Two generic images cover 1,225 words. The old slug rule also mapped `?` and `item` to `item.gif`. New explicit word-to-file mapping uses a stable hash suffix and rejects duplicates. The original ten prototypes are candidates, not automatically approved.

## Roadmap
0. Secure fallback and publish gate; review original prototypes in two batches of five.
1. Core: 60 words, including five prototypes. Remaining 55: (1) eat, drink, see, give, go, come, get, have; (2) like, know, think, feel, say, can; (3) do, make, be; (4) happy, tired, hot, cold, big, small; (5) good, bad, here, now, more, very; (6) I, you, he, she, we; (7) they, it, this, that, my; (8) what, when, where, who, how, ?; (9) and, but, for, in, to, with; (10) yes, no, not, please.
2. Actions; 3. Body/health; 4. Descriptions/emotions; 5. Questions/social; 6. Spatial/grammatical; 7. People; 8. School; 9. Food; 10. Things; 11. Places; 12. Clothes/colours; 13. Animals; 14. Nature; 15. Time; 16. Numbers; 17. Free time; 18. Work; 19. Languages; 20. Society; 21. Ideas; 22. Final audit.

Page overlap is intentional; the catalog tracks each normalized word once. Review sense ambiguity and actual board coverage before each phase. Existing manifest extraction is the starting catalog, not proof of complete coverage of every custom board.

## Workflow
From repository root (Python with Pillow). The rebuilt encoder uses a fixed exact palette, transparent background and pixel-for-pixel round-trip verification, including frame timing. The legacy FFmpeg export corrupted colours in several later animation frames.

```powershell
python gif-samples/pixel_rebuild.py init
python gif-samples/pixel_rebuild.py stage p00a because why understand remember change --legacy
python gif-samples/pixel_rebuild.py stage p00b between sorry want need help --legacy
```

Open each staged `index.html` to watch GIFs on all eight Fitzgerald colours. Inspect `contact-1.png` and related sheets: five sampled frames plus 64px examples. Record observations in `review.json` without changing the GIF after review. Each approved review requires reviewer, specific notes, exact SHA-256, decision `approved`, and scores. Other decisions remain outside the live manifest. Reviewers must reject misleading or insufficiently differentiated scenes regardless of numeric score.

Scoring: semantic 40, recognisable 20, distinct 15, motion 10, legibility 10, style 5. Minimum 90 overall, 36 semantic and 18 recognisable. No auto-scoring. Abstract concepts may use learnable conventions, but contrast tests are mandatory.

```powershell
python gif-samples/pixel_rebuild.py publish p00a
python gif-samples/pixel_rebuild.py validate
npm run build
npm run lint
npm test
```

Add new word-specific frame functions to semantic modules and register them in `pixel_scenes.py`. Stage with a fresh batch ID (without `--legacy`). Never overwrite a previously approved asset through the normal publish path. New revisions of rejected drafts get their own batch ID. A separately reviewed migration is needed for an approved replacement.

The approved directory and catalog are tracked. Staging is local and should not be deployed. Preserve meaningful review records by copying approved review metadata into the catalog/manifest (the publisher does this). Use Git checkpoints after verified batches; do not push or deploy without authorization.

## Progress
- Phase 0: isolated legacy assets; explicit approved-only manifest and original-picture fallback implemented. Production build and all 49 existing tests passed with zero active GIFs.
- Reviewed legacy prototype contact sheets p00a/p00b: none published. Because needs clearer causality; why resembles a generic question; understand needs a comprehension clue distinct from idea; remember resembles picking up a bag; change has a corrupted blue shirt; between has a clear spatial arrangement; sorry resembles please; want resembles reaching/getting; need lacks a concrete necessity; help has ambiguous disconnected hands. Preserve useful concepts, but re-render and review before any approval.
- Encoder defect confirmed by comparing original logical pixels against decoded GIFs: understand, change and between had colour errors. Fixed-palette encoding introduced; verify new renders before approval.
- See `gif-samples/pixel-rebuild-catalog.json` for per-word approval state.
- First production checkpoint: nine approved GIFs: change, between, eat, drink, see, give, go, come, get. Each was visually inspected across all decoded frames and eight background colours. Approval is an assistant design review, not a classroom comprehension trial.
- Nine candidates require revision: because, why, understand, remember, sorry, want, need, help, have. Review notes are recorded in the catalog. Keep their classic symbols active.
- Core review checkpoint: 58 approved concepts before locomotion. The remaining seven core concepts (be, do, very, but, for, feel, sorry) require further revisions; retain their classic symbols rather than lowering the approval standard. Remember was also confirmed from the restored image previews. Review decisions are recorded in the catalog.
- Phase 2 actions: articulated profile walking, running, jumping, sitting, standing and sleeping scenes introduced. Walk, run, sit and sleep passed visual inspection; jump requires additional headroom, and stand requires a stronger contrast with sit. Continue with everyday actions in small batches. Technical validation and production test results are checked separately from visual review.
- Verified production checkpoint at 62 approved assets: build passed, all 49 tests passed, zero lint errors (one existing React refresh warning), and exactly 62 GIFs in dist. Later batches individually validated. Additional action groups cover door movements, reading/writing, communication, daily activities and object manipulation.
- Milestone: 100 approved and technically validated word-specific animated GIFs. Additional groups include cooking, food preparation, breathing and hygiene, facial expressions, singing, sports, throwing and dropping. At the 100-asset checkpoint, production build passed, all 49 tests passed, lint reported zero errors and the existing React refresh warning, git diff --check passed, and exactly 100 GIFs were bundled. Subsequent push and pull revisions passed visual inspection. Continue word-specific production; do not generate generic substitutes for the remaining catalog.
- Limitation: visual inspection is an assistant design review using decoded frame strips and small-size colour previews, not a classroom comprehension trial. Missing attachments must not be treated as successful visual reviews.

- Checkpoint: 158 approved GIFs (6.10% of 2,590), six pending revisions and 2,426 planned. Catalog validation, production build, all 49 tests and git diff --check passed. Exactly 158 GIFs bundled. Lint: zero errors and one existing React Fast Refresh warning. Next: body and health vocabulary. No classroom comprehension trial or deployment performed.
