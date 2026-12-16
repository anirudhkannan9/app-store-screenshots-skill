# Craft layer: composition recipes

Canvas 1242×2688 (6.5"/6.7" portrait). Store shows ~3 frames across a phone screen, so each frame is read at roughly 120–380px wide. Everything below is calibrated against Setgraph, Victor AI, Ellie, Catchr and Reset sets in the public reference corpus ([`raw/`](https://github.com/anirudhkannan9/app-store-screenshots/tree/main/screenshot-first-company/raw)); the matching traces are in `references/traces/`.

## Measured norms (from references)

| Element | Reference norm | First-draft mistake |
|---|---|---|
| Headline | 180–230px serif/display, full width (1100px), 2 lines, line-height 0.9, letter-spacing −0.02em, top ≈150px | 120–170px, centred with 100px margins |
| Accent | One word italic or brand colour; sometimes the verb ("**Log** sets") | Zero accents, one colour |
| Sub-copy | None, or one short line as a sticker | Two lines of 36–40px caption |
| Phone | 1000–1100px wide, cut by bottom or side edge, often rotated 6–12°; shows 3–5 elements at 36–150px type | 760–1010px fully inside the frame, raw screenshot at 2.5× |
| Hero numeral | 600–1200px, bleeds past edges | 300px inside a card |
| Stickers/pills | 40–50px bold, white or brand fill, rotated ±3–8°, placed at edges or overlapping the hero | Not used |
| Pop-out cards | 1000–1200px wide, overlapping the phone edge or frame edge, 50–120px type | Inside the phone |
| Photo | Full-bleed or masked radial, graded to the palette, subject clearly lit | Dark photo on dark field at 0.75 opacity |
| Backgrounds | 2–3 distinct grounds per set (brand / black / paper), type system constant | Seven identical |
| Edge | At least one element cut by the frame edge in ≥5 of 7 frames | Nothing cut |

## Recipes by frame type

**Hero (frame 1):** wordmark 60px top-centre → headline 230px with accent word → proof badges (laurels 70px tall, big number 66px) → photo masked radially behind → phone 1080px wide rotated −9°, anchored bottom-right, cut by bottom and right edges → one white sticker overlapping phone edge with the key stat.

**Action (panic/record/scan):** full-bleed photo with a top-to-bottom black gradient (0.9 → 0.1 → 0.35) → headline → the trigger as a full-width pill that bleeds past both side edges (250px tall, 90px type) → the *result* below as a second serif line → one glowing orb/visual at the bottom cut by the edge → two small dark pills with the micro-instructions.

**Number (streak/progress):** headline → numeral at 1100–1200px, line-height 0.78, letter-spacing −0.06em, nearly touching both side edges → caps label 46px tracked +0.24em → green sticker rotated +6° overlapping the numeral → one dark card cut by the right edge with the secondary metric at 300px.

**Blocker/cluster:** paper or brand ground → 6 app-icon tiles 330px, rotated −12…+10°, overlapping → a 1000px red circle-slash ring over them → red sticker → phone from 1620px down, cut by bottom edge, showing "Protected." + power button + 3 rows.

**Chat:** black ground → headline → time stamp as the second hero in brand tint at 230px serif ("3:12 AM") → 2–3 bubbles at 62px type, 980px max width, AI avatar overlapping the bubble corner → typing indicator → phone enters from 2240px with only the input bar + chips visible.

**Community:** brand ground → headline → one-line anonymity reassurance → two post cards 1180px wide rotated −5° / +3°, first one cut by the left edge → streak stickers overlapping card corners → phone from 2270px showing tab title + segmented control only.

**Reward:** night ground → headline → one 1200px orb/badge cut by the right edge with a highlight and rim shadow → "The goal" sticker → name 200px serif + unlock rule → ladder of 7 small orbs along the bottom, lit → dim.

## Where values come from

Fonts, accent colour, grounds and glow policy come from the app's design-language doc or asset catalog, never from taste. If no system exists, derive the palette from the app icon and the most-used UI colour, and say so.

## Light and material

- One light source, top-left. Shadows: `0 60–90px 120–140px rgba(0,0,0,.5–.6)` for cards and phones; stickers `0 30px 60px rgba(0,0,0,.35)`.
- Bezel: use Apple's official PNGs in `assets/bezels/` (pick the model and colour that suit the ground; Pro/Pro Max for most sets). Place the screen content at the rect in `assets/bezels/bezels.json` with its `radius`, bezel `<img>` on top; snippet in `references/rendering.md`. Rotate/scale the whole phone wrapper, never just the screen. No CSS-drawn phones.
- Spheres: conic gradient + radial highlight at 38%/32% + inset rim shadow bottom-right. Never upscale a small PNG past 2×.
- Photos: `grayscale(1) contrast(1.2–1.35) brightness(1.3–1.9)`; on a dark field use `mix-blend-mode:screen` at 0.75–0.95, never `luminosity`. If the subject still doesn't read, the photo is wrong, not the filter.
- Grain overlay 5–9% `mix-blend-mode:overlay` on every ground.
- Colour glows are allowed only when the brand system prescribes them (Reset does); otherwise neutral shadows.

## The review loop

Every pass: render → open `_thumbs.png` (store size) → open `_strip.png` → open the 2 worst frames at 1000px → edit → render. Budget ≥4 passes. Stop only when each thumbnail reads as one word + one shape and no frame has a void third.
