---
name: app-store-screenshots
description: Use when designing, generating, critiquing or improving App Store / Play Store screenshots for an iOS app — new set from scratch, redesign of an existing set, "make these look like the Screenshot First Company", or founder pitch mockups. Also use when asked which screen/feature should be screenshot 1, 2, 3.
license: MIT (code and docs); Apple bezel images are not included, see assets/bezels/README.md
compatibility: Built for Claude Code. Rendering needs Python 3 with websocket-client, ffmpeg, and Google Chrome.
metadata:
  author: anirudhkannan9
  version: "1.0"
---

# App Store screenshots

Produce a 5–8 frame set that converts: strategy (what each frame says, in what order) + craft (poster-grade composition). Method distilled from The Screenshot First Company's annotated work; the studio's 143 thinking traces (critiques, before/afters, explainers) are bundled in `references/traces/` (start with `references/traces/INDEX.md`). Each trace links its images to the public reference corpus at https://github.com/anirudhkannan9/app-store-screenshots/tree/main/screenshot-first-company; open an image when a trace's text isn't enough.

**Two layers, two failure modes.** Strategy is learnable from the traces and an interview. Craft is where first drafts fail: they come out as *pages* (headline, gap, phone, polite margins) instead of *posters*. The craft axioms below exist because v1/v2 of a real set violated every one of them and v3, which applied them, was the first to read at store size.

## Process

1. **Interview + inventory.** Who searches for this, what words do they type, what is the hero *action* and its *result*, what proof exists (ratings, users, press), what emotional state is the searcher in. Inventory real screens (simulator captures or design files), brand tokens, mascots, photos. Read `references/strategy.md`.
2. **Set outline.** One idea per frame. Frame 1 = category words in the biggest type + hero action in real UI + one emotional visual; brand small. Frame 2 = the result of frame 1's action, or the differentiator. Frames 1–2 decide A/B tests; never treat frames as interchangeable. Write the outline as a table: frame · headline · visual · why.
3. **Copy.** Load a `copywriting` skill if one is installed. Plain search words, benefit before mechanism, no exclamation marks, no shame framing. Then **persona-test** headline alternatives with 2–3 ICP role-play subagents (different sub-segments, in character, rank + gut reaction). Gimmicky numbers ("in 60 seconds") and absolute slogans ("Never … again") lose; factual beats emotive for private/ashamed audiences.
4. **Build frames** with `references/craft.md` open. Write a fresh HTML file per app (one `<section class="frame" id="fN">` per screenshot at 1242×2688; layouts differ per set, so don't reuse an old one). Put phones in Apple's official iPhone bezels from `assets/bezels/` (screen rect + corner radius per PNG in `assets/bezels/bezels.json`); never draw a CSS phone. Render with `scripts/render.py` (setup in `references/rendering.md`): PNGs, a strip, a **store-size thumbnail sheet**, and rounded showcase frames.
5. **Look-adjust-look.** Minimum 4 passes. After every render view the thumbnail sheet first, then individual frames. Each frame must pass: one word + one shape readable at ~120px wide.
6. **Hand off the 20%.** Props, photoreal device, 3D orbs, commissioned/generated photos and mascots go to Figma or an image tool. Export layers; do not fake them in CSS beyond a comp.

## Craft axioms (the ones first drafts break)

| Axiom | Test |
|---|---|
| Poster, not page | Something is cut by a frame edge in most frames (phone, numeral, card, photo) |
| Scale 2–3× | Headline spans the full width; hero fills a third of the frame |
| No voids | Every vertical third carries an element |
| One accent per headline | One word in italic or brand colour; otherwise one face, one weight |
| Accent comes from brand tokens | Never invent an accent colour; take it from the app's design system (test agent invented amber for a brand with none) |
| No captions | Proof goes in the image as a sticker/badge, not sub-copy |
| Rebuild UI for the frame | Phone shows 3–5 enlarged elements; never a raw screenshot, never an empty phone |
| A subject, not a layout | A person, object, mascot or giant numeral in every frame |
| Light and material | One light direction, contact shadows, real Apple bezels from `assets/bezels/`; dark photo never on dark field |
| Rhythm within identity | Backgrounds vary (brand / black / paper / brand) while type + accent stay fixed |
| Continuity is a hero or nothing | Cross-gutter elements must be obviously intentional (an arm, half a headline); slivers read as mistakes |
| Design for the thumbnail | Check the 3-up store-size sheet every pass |

## Red flags

- "The pop-out card is the hero so the phone can be empty"
- "One brand colour" applied as identical backgrounds
- Two lines of sub-copy under a headline
- A screenshot scaled into the phone instead of rebuilt
- Reviewing only 1000px previews, never the thumbnail sheet
- Declaring done after 2 passes

## Files

- `references/strategy.md` — frame-order rules, A/B evidence, critique structure, with trace pointers
- `references/traces/` — the studio's thinking traces (text, bundled); `INDEX.md` lists all 143, images link to the public corpus
- `references/craft.md` — composition recipes per frame type, measured from references
- `scripts/render.py` — renders any frames HTML to App Store PNGs + review sheets
- `references/rendering.md` — render setup, outputs, and the bezel HTML snippet
- `assets/bezels/` — Apple's official iPhone 17 / Air / 18 bezel PNGs (portrait + landscape, Apple's colourways); `assets/bezels/bezels.json` = each PNG's size, screen rect and corner radius
- `references/handoff.md` — what to export for Figma and which tools cover the remaining gap
