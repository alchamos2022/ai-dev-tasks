---
name: lp-screenshot
description: Helper of the landing page course. Takes a screenshot of a page in headless Chrome, as a PNG file. It can take the full page, one section, one element, the top of the page, or each section in one run. It can render with reduced motion, so that animated visuals show their end state. The other lp- skills run its script when they must look at a page. Use when an lp- skill asks for it, or when the user says "/lp-screenshot", "take a screenshot of the page", "screenshot the FAQ", "show me the page on a phone". Uses the Google Chrome of the computer through playwright-core.
disable-model-invocation: true
---

# lp-screenshot

A helper of the landing page course. The other skills must look at the page, not only read the code. This helper takes the screenshots. It loads the page in headless Chrome, saves a PNG and prints its path. Then the agent reads the PNG.

It is based on the screenshot skill of [danny.md](https://www.danny.md/skills/screenshot) (CC BY-NC 4.0, see [LICENSE.md](LICENSE.md)).

## CRITICAL

- **The first time,** run `npm install` in `<skill-dir>/scripts`. It installs `playwright-core` only. It does not download a browser.
- **The script uses Google Chrome.** If Chrome is not installed, it uses the Chromium of Playwright. If that is not installed too, run `npx playwright install chromium` one time.
- **The last line of the output is the path of the PNG.** Read that PNG. A screenshot that you do not read is not a check.
- **Use `--reduced-motion` for a check of the page.** Without it, an animated visual below the fold shows its empty start state.
- Read a long screenshot in parts.
- **Do not write your own screenshot script.** Lazy images load before each shot, and the script waits up to 10 seconds only for the images that show. A hidden image does not stop the run.

## The command

From the folder of a course skill:

```
node ../lp-screenshot/scripts/screenshot.mjs --url <absolute path of design.html> [what] [how] --out <file.png>
```

`--url` takes an absolute file path or a URL.

| What to take | Flag |
|---|---|
| The top of the page (one screen) | no flag |
| The full page | `--full-page` |
| One section | `--section '#faq'` (an id), `--section 'Questions people ask'` (heading text) or `--section 3` (the third section) |
| One element | `--selector '.pricing-card'` |
| Each section, one PNG each | `--each '#nav, main > section, #footer' --out <folder>`. The files are `<width>-<id>.png`. |
| Several widths in one run | `--widths 1440,1024,768,390 --out <folder>`. The files are `<width>-<what>.png`. |
| The size of each image | `--images`: also writes `images-<width>.json`. For each image: its file, the size at which it shows, the size of the file, and if it loaded. |

| How | Flag | Default |
|---|---|---|
| Width and height of the window | `--width 1440 --height 900` | 1280 × 800 |
| A phone, a tablet | `--device mobile`, `--device tablet` | none |
| Sharp image | `--scale 2` | 1 |
| End state of the animations | `--reduced-motion` | off |
| Wait before the shot | `--wait 1500` (ms) or `--wait '<css>'` | none |
| Space around a section or an element | `--pad 24` | 0 |

## Examples

**Full page at 1440px, for a check:**
`node ../lp-screenshot/scripts/screenshot.mjs --url /abs/landing/pages/homepage/design.html --width 1440 --full-page --reduced-motion --out shots/full-1440.png`

**The FAQ on a phone:**
`node ../lp-screenshot/scripts/screenshot.mjs --url /abs/.../design.html --width 390 --height 844 --section '#faq' --reduced-motion --out shots/faq-390.png`

**Each section at 768px:**
`node ../lp-screenshot/scripts/screenshot.mjs --url /abs/.../design.html --width 768 --each '#nav, main > section, #footer' --reduced-motion --out shots/768`

**Before and after, at four widths, with the image sizes:**
`node ../lp-screenshot/scripts/screenshot.mjs --url /abs/.../design.html --widths 1440,1024,768,390 --full-page --reduced-motion --images --out shots/after`

**An animated visual in the middle of its loop:** no `--reduced-motion`, and `--wait 1200`.

## Problems

| Problem | Fix |
|---|---|
| `Cannot find package 'playwright-core'` | Run `npm install` in `<skill-dir>/scripts`. |
| `Failed to launch Chrome` | Run `npx playwright install chromium` in `<skill-dir>/scripts`. |
| `Could not find anything matching` | Use the id of the section: `--section '#<id>'`. |
| An empty or half-loaded image | Add `--wait 1500`. |
