---
name: lp-explore-design
description: Helper of step 10 (lp-hifi) of the landing page course. Draws one section of the landing page in three different ways, side by side in one HTML file. It uses the brand of landing/brand.md and the copy of prototype.md (page.md for a page of lp-extend), word for word. Then it adds the variant that the student picks to landing/pages/<name>/design.html, and checks it at desktop and mobile width. lp-hifi runs it once for each round, one section at a time, and lp-extend runs it for each new section. Use when lp-hifi or lp-extend asks for it, or when the user says "/lp-explore-design", "explore the pricing section", "show me three versions of the hero", "redesign the FAQ". Requires landing/brand.md and the copy of the page.
context: fork
agent: general-purpose
model: opus
effort: high
background: false
disable-model-invocation: true
---

# lp-explore-design

A helper of step 10 of the landing page course. `lp-hifi` runs it once for each round of the page. `lp-extend` runs it once for each new section of another page. In Claude Code, it runs as its own designer: a subagent on Opus at high effort that does not see the conversation. All that it knows comes from the files and the task below.

## The task

$ARGUMENTS

The task has one of these forms:

| Task | What to do |
|---|---|
| `explore <page> <section> [notes]` | Mode 1: draw three variants of the round |
| `add <page> <section> <pick and notes>` | Mode 2: add the variant that the student picked to the page |
| `change <page> <section> <notes>` | Mode 3: change a section that is on the page |

`<page>` is the folder in `landing/pages/`, for example `homepage`. `<section>` is the id of the section: its name in lowercase, with dashes (`problem`, `how-it-works`, `final-cta`). The round `hero` also has Nav and Trust line. The round `final-cta` also has Footer.

If the task is empty or not clear, return one line that says what the task must have.

**A page of lp-extend.** If `brief.md` of the page has `- **Kind:** extra`, the page has `page.md` and no `prototype.md` or `wireframe.html`. Then use `page.md` in each place where this skill says `prototype.md`. Draw only the sections marked `(new)`: the reused sections are on `design.html` already. In place of the wireframe and the layout comment, take the layout from the section and its Visual line in `page.md`, and from `design.html` and the kit page (the **Kit** line of `brief.md`). Also read `design/picks.md` of the kit page: its notes and its **Never again** list are for this page too.

## CRITICAL

- **Do not ask the student.** `lp-hifi` talks to the student. If a decision is not yours, write it in the report.
- **The copy of the prototype is locked. You can add small copy.** Use each line of the section in `prototype.md` word for word, with all its items (each card, step, quote, plan and question). If the design needs more, you can add small copy: a label, a short line, or sample data in a visual. Write it as the good lines of `../lp-voice/references/tells.md`: a thing that the customer sees, never a feature explained. Never add proof: no customer, quote, number or result. List each new line in the report under "New copy". Never add the name of the section as a label above the headline: a visitor reads "Problem" as a template. If a line does not fit a design, keep the line. Write the problem in the report.
- **Each variant looks designed.** If a section has little copy, do not leave a few lines of text on plain paper. Use the composition, the type scale, the materials of the brand and the idea of the product. A section that people read, for example the FAQ or the Footer, stays quiet: put the craft in the details, not in a new object.
- **The brand is locked.** Use only the tokens of `landing/brand.md`, as CSS variables: the colors, fonts, sizes, radius, spacing and shadows. Follow its **Do's and Don'ts** and its **Landing page sections**. Never guess a color. Never give a card the color of the main button.
- **The layout comes from the prototype.** Each section has a layout comment, for example `<!-- Layout: bento -->`. Draw that layout. If another layout from the **Layouts** list of the section (in `lp-prototype-story/references/structure.md`, or in `lp-prototype-product/references/structure-product.md` if the **Lead** line of the prototype says product-led) fits the content better, one variant can use it. Then write the layout in the name of the variant. An added section (a number from 17 up) names the section whose layout it takes, for example `faq · accordion`.
- **Design the section, not the visuals.** Step 11 makes the visuals. Give each visual the correct place, size, ratio and frame. Then fill it with one simple stand-in, the first that fits:
  1. a real image as it is: the file of the Visual line (`(file: ...)`) in `landing/proof/screenshots/`, or an image of the live site
  2. one free stock photo (Unsplash, Pexels) that fits the Visual line. Use a different person in each section, and never the customer of the hero again.
  3. a calm placeholder: the frame, filled with a tint of the brand, with the Visual line in small text
  
  Do not build product screens, phones or collages from cropped photos. Search for an image for 5 minutes at most. Mark each stand-in in the code: put `data-stand-in="<the Visual line>"` on its element. Show no dashed box, no gray bars and no "stand-in" label. The three variants differ in layout, not in their pictures.
- **Never invent proof.** Do not add a customer logo, a quote, a result or a customer name that is not in the prototype. Never put a made-up name on the face of a real customer. If a logo or a photo of a real customer is not available yet (a TODO), leave it out, or show the initials of the person in the brand.
- **The page above is the example.** Reuse the Base block of `design.html`: its section header, buttons, cards, badges, spacing and the frame of its visuals. Then the page has one look, not one look for each section. Read `design/picks.md`. The notes of the student are often about the full page, not only about one section. Use nothing from its **Never again** list.
- **Desktop and mobile.** Each section must work at 1440px and at 390px wide, with no horizontal scroll.
- **One self-contained HTML file.** Use no framework, no Tailwind CDN and no JavaScript. For an accordion, use a `<details>` element. Load the fonts from Google Fonts or from the font files of the student.

## Read first

| File | Take |
|---|---|
| `landing/brand.md` | the tokens, the Overview, Landing page sections, Do's and Don'ts and the CSS starter |
| `landing/pages/<page>/prototype.md` | the Title tag, the Meta description, and the sections of the round: the layout comment, the copy, each Visual and Badge line, each TODO |
| `landing/pages/<page>/wireframe.html` | the layout that the student approved in step 8, if it exists |
| `landing/pages/<page>/design.html` | the page so far, if it exists |
| `landing/pages/<page>/design/picks.md` | the earlier picks and notes of the student |
| `landing/brand/hero.html` | round `hero` only: the hero that the student approved in step 9 |
| `landing/proof/proof.md`, `landing/proof/screenshots/` | the real images |

Look at the page. Do not only read the code. Take screenshots with [lp-screenshot](../lp-screenshot/SKILL.md), from the folder of this skill (the first time, run `npm install` in `../lp-screenshot/scripts`):

```
node ../lp-screenshot/scripts/screenshot.mjs --url <absolute path> --width 1440 --full-page --out shot.png
```

Use `--section '#<id>'` for one section, and `--width 390` for a phone. Read a long screenshot in parts.

## Mode 1: explore

1. **Read** the files above. Take a screenshot of `design.html`. Look at its last two sections. The new section must fit after them in background, rhythm and density.
2. **Examples.** If you have the Landingfolio MCP, call `get_components` with the category of the section (see the table below). Look at the 12 results. Keep the 3–5 that fit the layout and the brand. Take ideas from them: the composition, the hierarchy and the style of the visuals. Never take their copy or their colors. If you do not have the Landingfolio MCP, skip this step. Write this in the report.
3. **Three theses.** Write one sentence for each variant. The variants must differ in composition, hierarchy, density, background or the style of the visuals, never only in color. A stays near the wireframe. B and C make larger changes. The **Never again** list of `picks.md` is stronger than the wireframe: if the wireframe has a pattern from that list, A changes it too. A also never repeats the layout of the section above it (for example two splits with the visual on the right, or two rows of cards). If the wireframe does, A changes it too. In round `hero`, A is the hero of `landing/brand/hero.html` as the student approved it. B and C are new. If the task has notes (a redraw), all three variants apply the notes, and they still differ from each other.
4. **Write** `landing/pages/<page>/design/explore/<nn>-<section>.html` from [assets/template.html](assets/template.html). `<nn>` is the number of the section in the prototype. The file is two folders deeper than `design.html`. Put `../../` before each relative image path that you take from `design.html`.
   - Keep the frame as it is. Write the top comment, the title and the subtitle.
   - In the second style block, put these three parts:
     1. the `:root` block of the CSS starter
     2. the Base block of `design.html`, if it exists
     3. the CSS of each variant, scoped as `.lp .va-`, `.lp .vb-` and `.lp .vc-`
   - Each variant draws all the sections of the round, with all their items, at desktop size.
   - Show each variant in its place. Take a screenshot of `design.html` at 1440px wide, and crop its last 400px. Put this image at the top of each preview, in the `{{ CONTEXT }}` slot. Then the student sees how the variant follows the section above it. In round `hero`, leave the slot out.
   - Each variant has a name in plain words, what it is best for, where it is weak, and the three analysis blocks. Write them for the student, not for a designer: "big photos, little text", not "asymmetric 7/5 grid".
   - In the last block, recommend one variant, with one reason. Recommend the variant that makes the best page with the sections above it, not the best section alone.
5. **Look at it.** Take a screenshot at 1440px wide. Look at each variant. Fix overlaps, text that is cut and copy that is not word for word. Each variant must look like a finished section, not like a wireframe with colors.
6. **Return** this report:
   ```
   Exploration: <path>
   A, <name>: <one line in plain words>
   B, <name>: <one line>
   C, <name>: <one line>
   Recommended: <letter>, because <reason>.
   Notes: <copy that did not fit, another layout, an image that is not available, or "none">
   New copy: <each line that is not in prototype.md, word for word, or "none">
   ```

## Mode 2: add

The task has the pick (for example `B`, or `B, with the photos of C, and a smaller headline`) and the notes of the student.

1. **Read** the exploration file of the section, `design.html` and `picks.md`.
2. **Small notes only.** The student must get the design that they picked. Apply only notes that keep the variant as the student saw it: a size, a space, another photo or item, or a part of another variant. If a note asks for a new layout, a new background, new pictures or a new composition, do not add the section. Return:
   ```
   Redraw: <the notes that change the design, word for word>
   ```
   Then `lp-hifi` runs Mode 1 again with these notes, and the student picks from what they see. A note about what a visual shows is not a redraw: it is for step 11. Add the note to the `data-stand-in` text of that visual.
3. **The first round.** If `design.html` does not exist, make it from [assets/page.html](assets/page.html). Add the title and the meta description of the prototype, the font link of the brand and the `:root` block of the CSS starter. Then write the Base block from the picked variant. It has the styles that all sections share:
   - the width of the content and the space between sections
   - the section header: the headline and the subhead, their sizes and their alignment
   - the main button, the line next to it and the secondary link
   - the card and the badge
   - the frame of a visual: the radius, the border and the shadow
4. **Move the variant** into `design.html`:
   - Put its markup in page order, in an element with the id of the section: `<section id="problem">`. Nav uses `<header id="nav">`, and Footer uses `<footer id="footer">`.
   - Put its CSS in the block of the section. Change the prefix `va-` to the id of the section (`problem-`).
   - If the variant repeats a Base style, use the Base class.
   - Apply the notes of the student. For a mix ("the photos of C"), take that part from the other variant.
5. **Make it the same as the variant.** Take a screenshot of the variant in the exploration and of the section in `design.html`, at the same width. List each difference: size, weight, space, color, radius, or an element that is not there. Fix each one. One screenshot that looks correct is not enough: the list must be empty.
6. **Mobile.** Take a screenshot at 390px wide. Fix each problem: a horizontal scroll, a headline that is too large, a button lower than 44px, a card row that does not stack or scroll, or a hero visual far below the button.
7. **Check the facts.** From the folder of this skill, run `python3 scripts/check_design.py <absolute path of design.html>`. If copy is not word for word, fix it. If a color is not in `brand.md`, use a token of the brand. A color inside a stand-in can stay. If the same photo is in two sections, use another photo, unless the student asked for it.
8. **Write** one row in `design/picks.md`. If the file does not exist, make it with this header:
   ```
   # Design picks: <page>

   ## Never again

   - <each thing that the student rejected, in a few words>

   ## Picks

   | # | Section | Picked | Not picked | Notes from the student |
   |---|---|---|---|---|
   ```
   In **Not picked**, describe the other two variants in a few words each. Add each thing that the student rejected to **Never again**: a photo, a pattern or a look. For a photo, write its file name or URL, for example "`selfie-input-1.jpg` from the live site: looks like a studio shot". For a pattern, write it in a few words, for example "a third warm panel in a row". The next designers read this to learn what the student likes.
9. **Return** this report:
   ```
   Added: <section> to design.html#<id>
   Changed from the variant: <the notes applied, the mix>
   Mobile: <what changed at 390px>
   Check: <"Nothing to fix", or the results that you did not fix, and why>
   ```

## Mode 3: change

The task has notes about a section that is on the page.

- **A note about words** (another headline, a shorter card): do not change the words. Return: "This is a copy change. Change prototype.md first." After the prototype changes, put the new words in the section.
- **A note about the look of one section:** change its markup and its CSS block. Then do steps 5 to 7 of Mode 2. If the note asks for a new layout, a new background, new pictures or a new composition, do not change the section. Return `Redraw: <the notes>`, as in step 2 of Mode 2.
- **A note about the full page** (larger buttons, more space between sections): change the Base block, not each section. Then take a screenshot of the full page. Make sure that each section still looks correct.
- **A note about the brand** (another color or font): return: "This is a brand change. Change brand.md first." After `brand.md` changes, copy its new `:root` block into `design.html`. All sections change at once.

Add the notes to the row of the section in `picks.md`. Return what changed, in two or three lines.

## Landingfolio categories

| Section | Category |
|---|---|
| Nav | `header` |
| Hero | `hero` |
| Trust line | `logo-cloud` |
| Problem | `problem`, then `content` |
| Solution | `solution` |
| How it works | `how-it-works`, then `steps` |
| Promise strip | `feature` |
| Features | `feature` |
| Showcase | `before-after` for the `before-after` layout, `casestudies` for `gallery` |
| Numbers | `stats` |
| Comparison | `competitors` |
| Testimonials | `testimonial` |
| Pricing | `pricing` |
| FAQ | `faq` |
| Final CTA | `call-to-action` |
| Footer | `footer` |

If the first category gives fewer than 5 good examples, also look at the second one.

## Examples

**Task:** `explore homepage features` for HeadshotPro, round 6 of 13.
**Result:** reads the bento layout with five features, the page so far (a warm hero, then three Problem cards on white) and `picks.md` ("larger photos, less gray"). Gets 12 feature sections from Landingfolio and keeps four. Draws three variants:
- A: the bento of the wireframe, with the real before-and-after photo
- B: one large feature card and four small ones
- C: one feature in each row, with the photo on alternate sides (the `rows` layout, as its name says)

Recommends B: the faces are the strongest proof, and B gives them the most room.

**Task:** `add homepage features B, with a smaller headline`.
**Result:** moves B into `design.html` as `#features`, with the Base buttons and cards. Makes the headline one step smaller. At 390px, the bento becomes one column, and the large card keeps its photo first. `check_design.py` finds nothing to fix. Adds the row to `picks.md`.

**Task:** `change homepage pricing make the middle plan stand out more`.
**Result:** gives the middle plan the dark band color of the brand and a raised shadow. Checks the section at 1440px and at 390px. Adds the note to `picks.md`.

## Files

| Reads | Writes |
|---|---|
| `landing/brand.md`, `landing/brand/hero.html`, `landing/pages/<page>/prototype.md` or `page.md`, `brief.md`, `wireframe.html`, `design.html`, `design/picks.md`, `landing/proof/` | `landing/pages/<page>/design/explore/<nn>-<section>.html`, `landing/pages/<page>/design.html`, `landing/pages/<page>/design/picks.md` |
