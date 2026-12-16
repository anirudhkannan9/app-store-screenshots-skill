# Handoff: what HTML cannot finish, and what to export

## Still out of reach from the terminal (ask for these)

| Gap | Why it matters | Tool that closes it |
|---|---|---|
| A real subject (lit night-time photo of the user, or an illustrated character) | Frames 1–2 live or die on it; stock B&W reads as filler | Image generation (Gemini / GPT image, Midjourney) + `rembg` for cut-outs, or a commissioned shoot |
| Photoreal device in 3D / perspective | Apple's flat bezels in `assets/bezels/` cover front-on and rotated phones; angled or 3D hero shots still need more | Rotato, Mockuuups, Figma mockup plugins |
| 3D orbs / badges | Conic gradients pass at thumbnail, fail up close | Spline / Blender render, or the app's Lottie rendered at 4K |
| Mascot at hero size | Small in-app PNGs cannot be upscaled | Source file from the client, or regenerate |
| Optical finishing (kerning, laurel art, sticker shadows matching one light, hairlines on paper) | The 5% that separates "good comp" from "studio" | Figma / Illustrator by hand |
| Iteration speed | Studio does dozens of look-adjust cycles per frame; HTML costs a write + render + read per judgement | Figma with the HTML comp imported as the base layer |
| Figma MCP on a Starter plan | Call cap hit after ~17 asset calls | Figma REST API with a personal access token ([`tools/figma_export.py`](https://github.com/anirudhkannan9/app-store-screenshots/tree/main/screenshot-first-company/tools/figma_export.py) pattern) |

## Export for Figma

From the harness, per frame: background (PNG), photo with mask applied (PNG, alpha), phone screen (PNG at the bezel's screen size from `assets/bezels/bezels.json`, plus the bezel PNG itself), headline as SVG (keep live text in Figma instead: use the app's own font files), stickers and cards as PNG with alpha. The showcase render (`out/_showcase.png`, rounded 140px on `#EDEDEA`) is the pitch artefact; the flat `out/NN-id.png` files are what App Store Connect takes.
