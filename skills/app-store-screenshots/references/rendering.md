# Rendering

`scripts/render.py` turns any HTML file of screenshot frames into App Store PNGs plus review sheets. Build the frames fresh for each app (layouts in `references/craft.md`); the only contract is:

- one `<section class="frame" id="f1">` per screenshot, each exactly `width:1242px;height:2688px;overflow:hidden`
- lay them out however you like for previewing (side by side is easiest); the script shows one at a time when capturing

## Setup (once)

```bash
pip3 install websocket-client          # Python package the script needs
brew install ffmpeg                    # builds the strip + thumbnail sheets
# start Chrome with remote debugging on :9222 (separate profile so it doesn't touch your normal one)
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --remote-debugging-port=9222 --user-data-dir="$HOME/.cache/chrome-cdp" &
```

## Run

```bash
python3 scripts/render.py path/to/frames.html        # all frames
python3 scripts/render.py path/to/frames.html f1 f3  # just these ids
```

Writes to `out/` next to the HTML:

| File | What it's for |
|---|---|
| `NN-id.png` | 1242×2688, upload these to App Store Connect |
| `_thumbs.png` | the set at store size; review this every pass |
| `_strip.png` | the set side by side, larger |
| `_showcase.png`, `rounded-NN.png` | rounded-corner presentation for pitches |

## Phone frames

Use Apple's bezels in `assets/bezels/` instead of drawing a CSS phone (not in the repo: download from https://developer.apple.com/design/resources/, see `assets/bezels/README.md`). `assets/bezels/bezels.json` gives each PNG's size and its screen rect (`x, y, w, h`, `radius` in px). Put the screen content in a box at that rect and the bezel PNG on top:

```html
<div class="phone" style="position:absolute;width:1350px;height:2760px;left:...;top:...;transform:rotate(-9deg) scale(.8)">
  <div style="position:absolute;left:72px;top:69px;width:1206px;height:2622px;border-radius:188px;overflow:hidden">
    <!-- rebuilt UI or screenshot -->
  </div>
  <img src="path/to/bezels/iPhone-18/iPhone 18 Pro/iPhone 18 Pro - Black - Portrait.png" style="position:absolute;inset:0;width:100%">
</div>
```
