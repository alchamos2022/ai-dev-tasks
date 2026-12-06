---
name: lp-make-visual
description: Helper of step 11 (lp-visuals) of the landing page course. Replaces the stand-in visuals of one section of landing/pages/<name>/design.html with finished visuals in the brand of landing/brand.md. A visual is a product screen, an email, a calendar or a result, built in HTML, CSS and SVG, or a real screenshot or photo that lp-visuals got. It is static or has a short animation. For the hero, it first draws three versions side by side. lp-visuals runs it once for each section. Use when lp-visuals asks for it, or when the user says "/lp-make-visual", "make the visuals of the problem section", "replace this stand-in". Requires a design.html from lp-hifi.
context: fork
agent: general-purpose
model: opus
effort: high
background: false
disable-model-invocation: true
---

# lp-make-visual

A helper of step 11 of the landing page course. `lp-visuals` runs it once for each section with stand-ins. In Claude Code, it runs as its own designer: a subagent on Opus at high effort that does not see the conversation. All that it knows comes from the files and the task below.

## The task

$ARGUMENTS

The task has one of these forms:

| Task | What to do |
|---|---|
| `explore <page> hero [notes]` | Mode 1: draw three versions of the hero visual |
| `add <page> hero <pick and notes>` | Mode 2: put the version that the student picked on the page |
| `make <page> <section> [notes]` | Mode 3: replace each stand-in of the section |
| `change <page> <section> <notes>` | Mode 4: change a visual that is on the page |

`<page>` is the folder in `landing/pages/`, for example `homepage`. `<section>` is the id of the section in `design.html` (`problem`, `how-it-works`).

If the task is empty or not clear, return one line that says what the task must have.

## CRITICAL

- **Do not ask the student.** `lp-visuals` talks to the student. If a decision is not yours, write it in the report.
- **Change only the stand-ins.** Each stand-in is an element with `data-stand-in`. Its text is the Visual line: what the visual shows, its size, its crop, and its frame on a phone. Replace the content of that element, and remove `data-stand-in`. The padding of the frame belongs to the stand-in: a window can fill the frame to its edge. Do not change the copy, the layout or the CSS of the section around it. If a visual cannot fit its frame, write the problem in the report.
- **One moment, not the full product.** A visual shows the one moment that its copy talks about: the reminder email, not the full inbox; the "Paid" label, not the dashboard. A visitor sees each visual for about one second. Thus each visual has one focal point, and the rest is quiet. See [references/examples.md](references/examples.md).
- **Calm, so the copy leads.** The headline is the hero of the section, not the visual. Use the light tints and the neutrals of `landing/brand.md`. Use the accent color on one element of each visual at most: the thing that the copy talks about. Never give a visual or a card the color of the main button. Squint test: if your eye goes to the visual before the headline, make it calmer.
- **The brand is locked.** Use only the tokens of `landing/brand.md`, as CSS variables, and its fonts. A product screen of the student's own product uses the look of the real product (its screenshots in `landing/proof/screenshots/`). An email, a calendar or a bank alert is a generic, neutral app: never the logo or the look of Gmail, Outlook or a real bank.
- **Made as the plan says.** The column **Made as** of `design/visuals.md` gives each visual: `built`, `screenshot` or `photo`.
  - `built`: build it in HTML, CSS and inline SVG. Real images go inside it as they are: a photo of a result, an avatar. Never make a screen from cropped photos.
  - `screenshot`: use the real screenshot of the row. Do not redraw it. Crop it to the one moment of the copy, and put it in the window frame of the kit. Never show it larger than its real size: a 2x screenshot keeps the text sharp. For a screen in a photo (a laptop on a desk), first make the screenshot smaller to its final size with a good filter (Lanczos), then fit it to the screen, and save the photo at 2x.
  - `photo`: use the photo of the row. Crop it so that the key detail stays in the frame at 1440px and at 390px. Do not change what it shows.
  - If the file of a screenshot or a photo is missing, write it in the report. Do not build or find one yourself.
- **Text only where it tells the message.** In a built visual, keep the words that tell the message or explain what the visual shows: in the hero, the email that shows what the product sends. Make all other text quiet: a rounded bar, or short text at about 40% opacity. Window lines and icons are lighter too. No text in a visual is larger than the body copy next to it. Where the sheet crops a visual, let it fade into the sheet. The visitor reads the copy, not the visual.
- **Real data, never invented proof.** Use plausible data in a product screen: a client name, an amount, a date. Never lorem ipsum. A customer name, a logo, a quote or a result number that a visitor reads as a real customer comes only from `landing/proof/proof.md`. A real customer photo goes only with the name of that customer.
- **The phone frame.** Many Visual lines give a smaller frame on a phone, for example "a narrow strip, about 84 by 250". Put the key detail where that crop keeps it, or show a smaller version of the visual at 390px with a media query. At 390px, the key detail must still read.
- **One set.** All visuals on the page share one kit: the frame of a window, the radius, the shadow, the avatar, the label, the type sizes, the skeleton bar, the quiet opacity and the fade. The first visual on the page sets the kit. Put it in a `Visuals` block after the Base block of `design.html`. Each later visual uses the kit.
- **Animation.** Animate only the visuals that `design/visuals.md` marks `animated`. Use CSS keyframes if they can do it. If the animation needs more (a cursor that types, steps in a fixed order), use a small inline script, with no library. Play it once when the visual comes into view, then hold the end state. Loop only if the student asks. Move only `transform` and `opacity`. In `@media (prefers-reduced-motion: reduce)`, show the end state with no movement.
- **One self-contained file.** Use no framework and no Tailwind CDN. An image is a file next to the page or a URL that loads.

## Read first

| File | Take |
|---|---|
| `landing/pages/<page>/design.html` | the section, its stand-ins, the Base block and the `Visuals` block, if it exists |
| `landing/pages/<page>/design/visuals.md` | for each visual: built, screenshot or photo, static or animated, and the notes of the student |
| `landing/pages/<page>/design/picks.md` | the taste of the student, and the **Never again** list |
| `landing/brand.md` | the tokens, Do's and Don'ts, and the imagery style |
| `landing/pages/<page>/prototype.md` | the copy of the section, so that each visual shows what its copy says |
| `landing/proof/proof.md`, `landing/proof/screenshots/` | the real product screens, results and avatars |
| [references/examples.md](references/examples.md) | bad and good visuals |

Look at the page. Do not only read the code. Take screenshots with [lp-screenshot](../lp-screenshot/SKILL.md), from the folder of this skill (the first time, run `npm install` in `../lp-screenshot/scripts`):

```
node ../lp-screenshot/scripts/screenshot.mjs --url <absolute path> --width 1440 --full-page --out shot.png
```

Use `--section '#<id>'` for one section, and `--width 390` for a phone. Read a long screenshot in parts. For an animated visual, take a screenshot at the start, at the middle and at the end of the loop (add `--wait <ms>`). For all other checks, add `--reduced-motion`, so that each animated visual shows its end state.

## Mode 1: explore

1. **Read** the files above. Take a screenshot of the hero at 1440px.
2. **Three theses.** Write one sentence for each version. The versions must differ in what the visual shows or how it shows it: another moment, another crop, another depth. Never only another color. A stays nearest to the stand-in line. B and C make larger changes, inside the frame of the stand-in.
3. **Write** `landing/pages/<page>/design/explore/<nn>-hero-visual.html` from the template of step 10, `../lp-explore-design/assets/template.html`. Follow the comment at its top. The file is two folders deeper than `design.html`. Put `../../` before each relative image path that you take from `design.html`. Each preview shows the full hero with that version in its frame, so the student sees the visual next to its headline. Leave out the context images. Write the names and the analysis for the student, in plain words. In the last block, recommend one version, with one reason.
4. **Look at it** at 1440px. Fix text that is cut and overlaps. Each version must look finished.
5. **Return** this report:
   ```
   Exploration: <path>
   A, <name>: <one line in plain words>
   B, <name>: <one line>
   C, <name>: <one line>
   Recommended: <letter>, because <reason>.
   Notes: <a frame that does not fit, an image that is not available, or "none">
   ```

## Mode 2: add

1. **Read** the exploration file and `design.html`.
2. **Move the version** into the hero stand-in. Apply the notes of the student. For a mix ("the colors of C"), take that part from the other version.
3. **Write the kit.** Make the `Visuals` block from the picked version: the window frame, the radius, the shadow, the avatar, the label and the type sizes. Put the CSS that is only for the hero visual in the hero block, with the prefix `hero-visual-`.
4. Do steps 3 to 6 of Mode 3.

## Mode 3: make

1. **Read** the files above. Take a screenshot of the section at 1440px and at 390px. Look at the stand-ins in their frames.
2. **Draw** each visual of the section. Use the kit of the `Visuals` block. If the block does not exist, make it from the first visual (see Mode 2, step 3). Put the CSS of each visual in the block of its section, with the prefix `<section>-visual-`. Remove `data-stand-in`. Keep the class and the size of the frame.
3. **Look at it** at 1440px. Compare each visual with the visuals above it on the page: they must look like one set. Do the squint test.
4. **Phone.** Take a screenshot at 390px. The key detail of each visual must read in its phone frame. Fix horizontal scroll and text that is too small to read (under 10px).
5. **Check.** From the folder of `lp-explore-design`, run `python3 scripts/check_design.py <absolute path of design.html>`. The stand-ins of this section must not be in its list. If a color is not in `brand.md`, use a token.
6. **Update** `design/visuals.md`: set the status of each visual to `done`, and add the notes of the student. Then return this report:
   ```
   Made: <section>, <n> visuals
   <one line for each visual, in plain words>
   Phone: <what changed at 390px>
   Check: <"Nothing to fix", or the results that you did not fix, and why>
   Notes: <a visual that does not fit its frame, an image that is not available, or "none">
   ```

## Mode 4: change

The task has notes about a visual on the page.

- **A note about the words of the section** (another headline): do not change the words. Return: "This is a copy change. Run lp-prototype first."
- **A note about the layout or the frame** (put the picture on the left, make the frame larger): return: "This is a layout change. Run a change round of lp-hifi first."
- **A note about a color or a font of the full page:** return: "This is a brand change. Change brand.md first."
- **A note about the visual** (other data, bigger tiles, less movement, another moment): change the visual. If the note is about the kit (all windows need a softer shadow), change the `Visuals` block, and take a screenshot of the full page. Then do steps 3 to 5 of Mode 3.

Add the notes to the row of the visual in `visuals.md`. Return what changed, in two or three lines.

## Examples

**Task:** `make homepage problem` for Tidy.
**Result:** three stand-ins: a calendar, a half-deleted draft and a sent-folder search. The kit came from the hero inbox. The calendar shows one month, with the due date circled in the warning color of the brand and the days after it crossed off in gray. The draft shows "Just checking in on this…" with a text cursor after "Just che". The search shows "invoice" in the search field and eight results with the same subject. At 390px, each strip is 84px wide: the calendar shows only the column of the due date, the draft only the cursor line, the search only the search field and the first rows.

**Task:** `make homepage solution` for Tidy, with one `animated` visual.
**Result:** the invoice row shows "Acme Studio, $2,400, Overdue" in a red label. After 2 seconds, the label changes to a green "Paid", and a small "Paid on Mar 14" line fades in. Then it stays. With reduced motion, the row shows "Paid".

**Task:** `change homepage how-it-works the backdrop tiles bigger`.
**Result:** the picker shows 6 tiles in 2 rows, not 12 in 3 rows. The two ticked tiles stay. Checks the section at 1440px and at 390px.

## Files

| Reads | Writes |
|---|---|
| `landing/brand.md`, `landing/pages/<page>/prototype.md`, `design.html`, `design/visuals.md`, `design/picks.md`, `landing/proof/` | `landing/pages/<page>/design.html`, `design/visuals.md`, `design/explore/<nn>-hero-visual.html` |
