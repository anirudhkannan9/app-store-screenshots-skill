# iPhone bezels

The PNGs aren't in this repo (Apple's terms cover using them in your own marketing, not redistributing them). Download Apple's official iPhone bezels from https://developer.apple.com/design/resources/ ("Product Bezels") and unzip them here, keeping Apple's folder layout:

```
assets/bezels/iPhone-18/iPhone 18 Pro/iPhone 18 Pro - Black - Portrait.png
```

`bezels.json` lists, for each PNG, its pixel size and the screen cutout (`x`, `y`, `w`, `h`, `radius`) so screen content lines up exactly. See `references/rendering.md` for the HTML snippet.
