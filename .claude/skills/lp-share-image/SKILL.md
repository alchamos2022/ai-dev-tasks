---
name: lp-share-image
description: Helper of step 13 (lp-checks) of the landing page course. Makes the share image of the page, the picture that shows when a person posts the link on LinkedIn, X, Slack or in a message. Takes ideas from real share images of the Landingfolio OG image gallery (get_og_images), then draws two versions in the brand of landing/brand.md, with the H1 of prototype.md, and renders each one as a 2400 by 1260 JPG. Returns the share tags for design.html. lp-checks runs it as a subagent. Use when lp-checks asks for it, or when the user says "/lp-share-image", "make the share image", "OG image for my landing page", "social card". Requires landing/brand.md and landing/pages/<name>/prototype.md.
disable-model-invocation: true
---

# lp-share-image

A helper of step 13 of the landing page course. `lp-checks` runs it when the page has no share image. In Claude Code, it runs as its own designer: a subagent on Opus at high effort that does not see the conversation. All that it knows comes from the files and the task below.

The share image is a small poster: one message, in the brand, that a person reads in one second.

## CRITICAL

- **Only the brand of the student.** The colors, the fonts and the logo come from `brand.md` and `landing/proof/`. An example from Landingfolio gives ideas for the composition, never its words, logo, product screen or colors.
- **Only the words of the page.** The headline is the H1 of `prototype.md`, or a shorter form of it. The subline uses only facts that the page shows.
- **Do not change `design.html`.** `lp-checks` changes the page at the same time. Return the share tags, and `lp-checks` adds them.
- **You do not talk to the student.** `lp-checks` shows your versions to the student and gives you the pick and the notes.
- Never send, post or email a thing for the student.

## The task

The task is one of these:

- `explore <page>`: get examples, draw two versions, render both, and recommend one.
- `change <page> <version> <notes>`: apply the notes of the student to the picked version, and render it again.

## Read first

| File | What you take from it |
|---|---|
| [references/design.md](references/design.md) | the canvas, the safe area, the type, the layouts and the checks. Read it before you write the HTML. |
| `landing/brand.md` | the colors, the fonts and the logo |
| `landing/pages/<page>/prototype.md` | the H1, the Trust line, the title tag, the meta description and the URL |
| `landing/product.md` | the name, the domain and the industry |
| `landing/proof/` | the logo and the product screenshots |
| `landing/pages/<page>/design.html` | the hero visual, if a version shows a part of it |

`<skill-dir>` below is the folder of this file.

## Mode 1: explore

1. **Examples.** If you have the Landingfolio MCP, call `get_og_images` with the industry of the product. If the tool does not know the industry, it lists the valid industries. Use the nearest one. Look at each image. Keep the 3–5 that fit the brand. Write in one line what you take from them: the composition, the type size, the contrast, the quantity of text. If you do not have the Landingfolio MCP, skip this step. Write this in the report.
2. **Two versions.** Select two layouts of `design.md` that differ, for example centered and split. Use split or peek only if the page has a strong product screen.
3. **Write** each version as `landing/pages/<page>/share/og-a.html` and `og-b.html`, from `<skill-dir>/assets/template.html`. Set the `:root` variables to the colors and the font of `brand.md`. Put the logo inline as SVG, or as an `<img>` with a path relative to the HTML file. Write the headline and the subline. Keep one layout, and remove the others.
4. **Render** each version. The first time, run `npm install` in `<skill-dir>/scripts`.
   ```
   node <skill-dir>/scripts/render.mjs --html landing/pages/<page>/share/og-a.html --out landing/pages/<page>/share/og-a.jpg
   ```
   If the script shows a `WARNING:` line, fix the cause and render again. Do this until it shows no warning.
5. **Look at** each JPG. Do the checks of `design.md`. If a check fails, fix it and render again.
6. **Return** this report:
   ```
   Versions: share/og-a.jpg (<layout>), share/og-b.jpg (<layout>)
   A: <one line, in plain words>
   B: <one line, in plain words>
   Examples: <what you took from Landingfolio, with the source pages, or "no Landingfolio MCP">
   Recommendation: <A or B>, because <one reason>
   Share tags: <the share tags of design.md, for og-<page>.jpg>
   ```
   The domain of the share tags is the domain of the canonical tag of `design.html`. If `design.html` has no canonical tag, use the domain of `product.md`, and say so.

## Mode 2: change

1. Read the HTML of the picked version and the notes.
2. Apply the notes. A note about words follows the CRITICAL rule: only the words of the page.
3. Render again, and do the checks of `design.md`.
4. Return what changed, in one or two lines.

## The final image

When the student agrees on a version, `lp-checks` copies its JPG to `landing/pages/<page>/og-<page>.jpg`, and adds the share tags of `design.md` to the `<head>` of `design.html`. When the page goes live, the image goes in the folder that the site serves at its root, so that the URL of `og:image` works.

## Examples

**Task:** `explore homepage` for Tidy.
**Result:** `get_og_images` with `saas` gives 12 images. The designer keeps 4: large headlines on one flat color, a small logo at the top, little text. It draws A (centered, cream field, the H1 "Get paid without the awkward follow-up", the subline "Rated 4.8 by 1,200 freelancers") and B (split, the same headline, the reminder email of the hero visual off the right edge). Both render without a warning. It recommends B, because the email shows what Tidy is at a glance.

**Task:** `change homepage B "logo larger, less space at the top"`.
**Result:** the logo goes from 40 to 52px, and the headline moves up 24px. The render shows no warning.

## Files

| Reads | Writes |
|---|---|
| `landing/brand.md`, `landing/product.md`, `landing/proof/`, `landing/pages/<page>/prototype.md`, `design.html` | `landing/pages/<page>/share/og-a.html`, `og-a.jpg`, `og-b.html`, `og-b.jpg` |
