# app-store-screenshots

An [Agent Skill](https://agentskills.io) for designing App Store / Play Store screenshot sets that convert: what each frame says and in what order (strategy), and how to compose frames that read like posters at store size (craft). It also includes a renderer that turns an HTML file of frames into upload-ready 1242×2688 PNGs plus a store-size review sheet.

The method comes from The Screenshot First Company's annotated work. Their 143 thinking traces (critiques, before/afters, explainers) ship inside the skill as text in `references/traces/`; the ~2,000 reference images they cite stay in the public corpus at [anirudhkannan9/app-store-screenshots](https://github.com/anirudhkannan9/app-store-screenshots/tree/main/screenshot-first-company) and are linked from each trace.

## Install

```bash
npx skills add anirudhkannan9/app-store-screenshots-skill
```

Or copy `skills/app-store-screenshots/` into `~/.claude/skills/` (Claude Code) or your agent's skills folder.

Then download Apple's iPhone bezels into `skills/app-store-screenshots/assets/bezels/` (see the README there), and set up rendering per `skills/app-store-screenshots/references/rendering.md`.

## Contents

```
skills/app-store-screenshots/
├── SKILL.md                 process, craft axioms, red flags
├── references/
│   ├── strategy.md          frame order, A/B evidence, critique structure
│   ├── craft.md             composition recipes per frame type
│   ├── handoff.md           what HTML can't finish and what to export for Figma
│   ├── traces/              143 studio thinking traces (images linked to the corpus)
│   └── rendering.md         render setup + bezel snippet
├── scripts/render.py        HTML frames → App Store PNGs + review sheets
└── assets/bezels/           bezels.json (screen cutouts); Apple PNGs downloaded separately
```

## License

MIT, see [LICENSE](LICENSE). Apple's bezel images are not covered and not included.
