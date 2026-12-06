---
name: lp-brand
description: Step 9 of the landing page course. Makes the brand guidelines of the product, as a DESIGN.md file with design tokens (colors, type, spacing, radius, components) and rules. If the student has a style, it reads it from the repo and the live site (dembrandt). If not, the student picks heroes on Landingfolio and then chooses one of three directions, drawn on the hero of the student. The student confirms the brand on the hero of their wireframe. Writes landing/brand.md and landing/brand/hero.html. Use when the user says "/lp-brand", "brand guidelines", "design system", "brand tokens", "what should it look like", "pick a style", or after lp-lofi. Requires a wireframe from lp-lofi.
disable-model-invocation: true
---

# lp-brand

Step 9 of the course. The wireframe shows the content of the page and its layout. This step sets the look: the colors, the type, the shapes and the style of the images. The result is one file, `landing/brand.md`. Each later step reads it. The file uses the DESIGN.md format of Google, so other tools (Claude Code, Cursor, Stitch) can also read it.

The brand belongs to the product, not to one page. All pages of the product use the same `brand.md`.

## CRITICAL

- If there is no `landing/pages/<name>/wireframe.html`, tell the student to run `lp-lofi` first, and stop. The student confirms the brand on the hero of that wireframe.
- **Never invent a brand.** A brand comes from what the student has (the repo, the live site, the logo) or from what the student likes (the Landingfolio picks). A prompt alone is not a source.
- **The copy is locked.** Each hero that you draw uses the hero copy of `prototype.md`, word for word. The student must judge the style, not new words.
- **Fonts:** for a new style, use only Google Fonts. They are free, and each later step can load them. An existing style keeps its fonts.
- **Do not make a logo mark.** If the student has no logo, the logo is the product name in the display font.
- **The personality comes from the customer.** Take it from **Who they become** and **Voice** in `story.md`, never from the features.
- **To change the look, change `brand.md`, then draw the hero again.** Never edit the hero by hand.
- Never send, post or email a thing for the student.

## Guide the student

The student follows a course. Guide the student through the step. Do not do the work alone for the student.

- **Open:** say where they are first, in one line: "Step 9 of 14: brand". Then say why the brand comes before the design.
- **Ask, one question at a time.** Show your recommendation first, then ask.
- **Keep each message short.** About 10 lines.
- **Use plain words.** Write "a warm, plain look with one strong color", not hex codes, unless the student asks for them.
- **Opening files:** open a file for the student only when `landing/preferences.json` does not have `"openFiles": false`. When the student says not to open files, write that key and give the path in the chat from then on.
- **Close:** tell the student what you made and why the next step comes next. End with one line: "Next: step 10 of 14: design, /lp-hifi".

## Workflow

```
- [ ] Step 1: Read what exists
- [ ] Step 2: Explain the step
- [ ] Step 3: Existing style or a new one?
- [ ] Step 4A: Existing style: collect it from the repo and the live site
- [ ] Step 4B: New style: Landingfolio picks, then three directions on the hero
- [ ] Step 5: Write brand.md
- [ ] Step 6: Draw the hero in the brand and confirm it with the student
- [ ] Step 7: Point to the next step
```

### Step 1: Read what exists

Read `landing/product.md` (the name, the live URL), the **Voice** and **Who they become** of `landing/story.md`, and `landing/pages/<name>/prototype.md` and `wireframe.html` of the page that the student builds. If there are several pages and the student names none, ask which.

| What exists | Where to start |
|---|---|
| No `landing/brand.md` | Step 2 |
| `landing/brand.md` | Ask what must change: a new logo, a new color, a rebrand. For a small change, edit `brand.md` and go to Step 6. For a rebrand, start at Step 3. |

### Step 2: Explain the step

> This is step 9: brand guidelines. Your wireframe shows what the page says and where each part goes. Now we decide how it looks: the colors, the fonts, the shapes and the style of the images. We put all of it in one file, so each page and each tool after this step gives the same look. At the end, you see your own hero in the new style, and you tell me if it is right for you.

### Step 3: Existing style or a new one?

Look before you ask. A live URL in `product.md`, or design files in the repo (Step 4A, item 1), show that a style exists. Then ask:

> Does <product> already have a look that you want to keep (your live site, a brand guide, a logo), or do you want a new look?

A student with a live site that they do not like can pick a new style. If they want to keep their logo, keep it.

### Step 4A: Existing style

1. **Search the repo,** in this order: a `DESIGN.md` or `design-system.md`, a style guide, the Tailwind config or a CSS `@theme` block, `:root` variables, font files, logo files (`logo*`, `*.svg` in `public/` or `assets/`). If you find a full design doc, convert it to the format of `brand.md`. Do not run an extraction.
2. **Read the live site** with dembrandt, on the homepage and one inner page:
   ```
   npx dembrandt <live URL> /pricing --design-md --tailwind --save-output
   ```
   It reads the colors, fonts, spacing, radius, shadows and buttons that the browser really renders, and writes a DESIGN.md draft and a Tailwind theme to `output/<domain>/`. Copy the output to `landing/brand/extract/`. If the command fails (for example on a canvas site or a login page), tell the student. Then use only the repo and the screenshots.
3. **Look at the live page.** Take a screenshot at desktop and at mobile width with the browser tool that you have. Write the items that the tools cannot read: the personality, the style of the images and icons, and the things that the brand never does.
4. **The logo:** from the repo first, then from the live site (the logo image or the favicon). If neither has it, ask the student for the file. Save it in `landing/brand/`.
5. **Conflicts:** if the doc, the code and the live site do not agree (for example, two different blues), the code wins. Show each conflict that the student can see on the page, with your recommendation. Ask one question at a time.

### Step 4B: New style

1. **The picks.** Ask the student to pick 3–5 heroes that they like. With the Landingfolio MCP, use `pick_components` with the category `hero`, share the link, and load the picks with `get_components_by_id`. The student can also name one full page; load it with `get_inspiration_page`, which also gives its colors. If the tool asks if the student wants to adapt a design system or copy the page, do not ask the student. This step makes a new brand from what the picks have in common. Without the Landingfolio MCP, ask for 3–5 URLs of sites that they like and take a screenshot of each.
2. **What the picks share.** Look at the screenshots. Say in plain words what they have in common: light or dark, warm or cool, full or spacious, serif or sans, photos or illustrations, soft or sharp corners. Ask the student if this is correct.
3. **Three directions.** Write three different directions in words. Each direction has a name, one Google Fonts pairing, a palette taken from the colors of the picks, a shape (radius) and a density. `get_components_by_id` gives only screenshots. Read the colors from the screenshot pixels (for example with Python PIL), or from `get_inspiration_page`. Never guess a color value. All three fit the picks and the **Voice** of the story.
4. **Draw them.** Write `landing/brand/directions.html`: the hero of the wireframe three times, once in each direction, one under the other, each with its name. Use the hero copy word for word. Draw the visual as a rough stand-in in the style of that direction, with a small "stand-in" label (for example, an email card in an inbox). Do not draw an empty box: the student must see the full look. Open the file for the student and ask which direction they want. Allow one round of changes ("direction 2, with the font of 3"). Then draw the direction again.
5. **The logo:** if the student has no logo, write the product name in the display font of the chosen direction.

### Step 5: Write brand.md

Write `landing/brand.md` from [references/brand-template.md](references/brand-template.md):

- **The tokens** in the frontmatter come from the extracted CSS (4A) or from the CSS of the chosen direction (4B). Give each color a role.
- **Overview:** the feel, from the story. Never the features.
- **Components → Landing page sections:** how each section of the course structure looks in this brand.
- **Do's and Don'ts:** the rules of the brand. In 4B, add what the student rejected in the other directions.
- **CSS starter:** one custom property for each token, so a plain HTML page renders in the brand.
- **Prompt for any agent:** one paragraph that an agent reads before it designs a page in this brand.

Then check the file:

```
npx @google/design.md lint landing/brand.md
```

Fix each error. For each warning about contrast, change the color. Or, in **Do's and Don'ts**, write where the two colors must not be used together. A warning about a token that no component uses needs no fix.

### Step 6: Draw the hero in the brand and confirm it

Write `landing/brand/hero.html`: the hero of the wireframe in the brand. Use the CSS starter of `brand.md`, the fonts from Google Fonts or the student's font files, and the logo. Keep the copy word for word. Draw the visual as a stand-in, with a small "stand-in" label: for an existing style, use images from the live site; for a new style, draw a rough version of the visual in the brand style. Do not draw an empty box. Step 11 makes the real visuals.

Open it for the student (`open` on macOS, `start` on Windows, `xdg-open` on Linux) and ask:

> Here is your hero in your brand. Is this right for you? Tell me what is wrong: the colors, the fonts, the shapes or the space. Rough notes are fine.

For each note, change `brand.md`, run the linter again and draw the hero again. Do this until the student says yes.

### Step 7: Point to the next step

> Saved. Your brand is in `landing/brand.md`, and your hero in it is in `landing/brand/hero.html`. Every page of <product> uses this file.
>
> Next: run `/lp-hifi`, step 10, hi-fi design. We turn the wireframe into the real page, section by section, in this brand.

**Do not start the hi-fi design.**

## Examples

**Student:** "/lp-brand" for HeadshotPro, which has a full design doc in its repo.
**Result:** finds `design-system.md` and converts it to `brand.md` without an extraction. Keeps its color rules ("azure only for money"). Draws the hero, and the student says yes. Points to step 10.

**Student:** "/lp-brand" for ProIntro, with tokens in `tailwind.css` and an older design doc copied from another product.
**Result:** runs dembrandt on the live site. Finds that the doc and the code do not agree on the primary color, recommends the code, and asks the student. Draws the hero. The student wants rounder buttons. Changes `rounded` in `brand.md` and draws the hero again. The student says yes.

**Student:** "/lp-brand" for Tidy, at the idea stage with no site.
**Result:** the student picks four heroes on Landingfolio. The agent says what they have in common ("light, spacious, one strong color, soft corners"). It proposes three directions and draws them on the Tidy hero. The student picks the second direction with the font of the third. The agent writes `brand.md` and draws the hero. The student says yes.

## Files

| Reads | Writes |
|---|---|
| `landing/product.md`, `landing/story.md`, `landing/pages/<name>/prototype.md`, `landing/pages/<name>/wireframe.html`, the design files and logo in the repo, the live site | `landing/brand.md`, `landing/brand/hero.html`, `landing/brand/directions.html` (new style only), `landing/brand/extract/` (existing style only), the logo in `landing/brand/` |
