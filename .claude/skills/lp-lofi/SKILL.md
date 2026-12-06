---
name: lp-lofi
description: Step 8 of the landing page course. Turns the confirmed prototype.md into a lo-fi wireframe, one black-and-white HTML page with the real copy, the layout that each section's layout comment names, and labeled placeholders for the visuals. Open TODOs show as yellow notes. Writes landing/pages/<name>/wireframe.html. Use when the user says "/lp-lofi", "lo-fi wireframe", "wireframe", "show me the layout", "make the wireframe", or after lp-prototype. Requires a confirmed landing/pages/<name>/prototype.md.
disable-model-invocation: true
---

# lp-lofi

Step 8 of the course. The prototype says what the page says and how each section is laid out. This step draws it: one plain HTML page in black and white, with the real copy and a labeled box for each visual. The student sees the page for the first time, before any design.

The wireframe follows the prototype. It never leads. If a section looks wrong, change `prototype.md` and make the wireframe again.

## CRITICAL

- No `landing/pages/<name>/prototype.md`, or it still says **Status: draft**: point the student to `lp-prototype` and stop.
- **Never edit the wireframe by hand to fix a section.** Change `prototype.md` (copy or layout comment), then make the wireframe again.
- **Use the copy word for word.** Do not shorten, improve or reorder it. If a line reads badly, tell the student. Do not fix it in the HTML.
- **Use only the blocks in [references/template.html](references/template.html),** one block for each layout name. Copy its `<style>` block as it is. Do not invent new styles.
- **Black and white only.** No brand colors, fonts, images, icons or illustrations. The only color is the yellow TODO note. Brand and design are steps 9 and 10.
- **Every visual is a labeled placeholder.** The label is the prototype's `> **Visual:**` text. A visual without its label is useless to the designer.
- **One self-contained file.** No external CSS, fonts, scripts or images. No JavaScript. It renders the same offline.
- Never send, post or email a thing for the student.

## Guide the student

The student follows a course. Guide the student through the step. Do not do the work alone for the student.

- **Open:** say where they are first, in one line: "Step 8 of 14: wireframe". Then say that this is the first time they see the page.
- **Keep each message short.** One question in each message.
- **Opening files:** open a file for the student only when `landing/preferences.json` does not have `"openFiles": false`. When the student says not to open files, write that key and give the path in the chat from then on.
- **Close:** tell the student what you made and why the next step comes next. End with one line: "Next: step 9 of 14: brand, /lp-brand".

## Workflow

```
- [ ] Step 1: Read the prototype and the template
- [ ] Step 2: Explain the step
- [ ] Step 3: Build the wireframe
- [ ] Step 4: Show it to the student and adjust through the prototype
- [ ] Step 5: Point to the next step
```

### Step 1: Read the prototype and the template

Read `landing/pages/<name>/prototype.md` and [references/template.html](references/template.html). If there are several pages and the student names none, ask which.

| What exists | Where to start |
|---|---|
| No `wireframe.html` | Step 2 |
| `wireframe.html` | Ask what changed in the prototype. Make the wireframe again from the prototype as it is now. |

For each section, take: the number and name, the `<!-- Layout: ... -->` comment, the headline, subhead, body, the CTA lines, each `> **Visual:**` text, each `<!-- TODO: ... -->`, and the sub-blocks (features, steps, quotes, plans, questions). A section or a card can have no subhead, no body or no line next to the button: the writer left it out on purpose. Draw only what the prototype has, and never write a line to fill the place. A section with no layout comment, or a name that is not in its **Layouts** list in the structure of its lead (`lp-prototype-story/references/structure.md`, or `lp-prototype-product/references/structure-product.md` if the **Lead** line of the prototype says product-led), gets the default layout. Tell the student about it in Step 4. An added section (a number from 17 up, named under **Added** in the Page plan) names its block in full, for example `<!-- Layout: faq · accordion -->`: use that block, with the section's own number and name in the label.

### Step 2: Explain the step

> This is step 8: the lo-fi wireframe. Your prototype says what the page says and how each section is laid out. Now we draw it as a plain page in black and white, with your real copy and a gray box for each visual. It shows how the page reads from top to bottom before we spend time on design. If something looks wrong, we fix it in the prototype and draw the page again.

### Step 3: Build the wireframe

Write `landing/pages/<name>/wireframe.html`:

1. Copy the template's `<head>` and its `<style>` block as they are. Set `<title>` to "<page name> · Lo-fi wireframe".
2. For each section of the prototype, in order, use the block whose name is the section and its layout (for example `features · grid`). Nav and Footer use their own blocks.
3. Fill the block with the prototype's text:
   - Remove the quotation marks around copy and the backticks around button labels.
   - Buttons are real links: the label and the destination from the CTA line.
   - Repeat an item (a feature, step, quote, plan, question, logo, pain, promise) as often as the prototype has items. Use the grid class that the block's comment names for that count.
   - Each `> **Visual:**` becomes a `.ph` box with the text as its label, without the `(file: ...)` part. In a card layout, each card gets its own box. Each `> **Badge:**` becomes a `.badge` on the hero visual.
   - Keep the visuals large, as the template has them. The page shows more than it tells.
   - Each `<!-- TODO: ... -->` becomes a `.todo` note at the same place.
4. Leave out a slot that the prototype has nothing for. Never write placeholder text.
5. Keep the section label (`.label`) with the number, name and layout, so the student can find the section in the prototype.
6. Remove the template's top comment and every block that the page does not use.

### Step 4: Show it to the student and adjust

Open the wireframe in the student's browser (`open` on macOS, `start` on Windows, `xdg-open` on Linux). Then say:

> Here is your page as a wireframe. Scroll through it as your customer would. Does the order feel right? Does any section look too long, too empty, or in the wrong layout? Rough notes are fine.

Tell the student which parts most need a look: the hero on mobile, the longest section, and the yellow TODO notes.

For each piece of feedback:
- **Copy** (too long, unclear, wrong): change the section in `prototype.md`. Run lp-prototype's fact check on it (`lp-prototype/scripts/check.py`).
- **Layout** (wrong form for a section): show the options from its **Layouts** list. Change the layout comment in `prototype.md` and rewrite the body of that section to fit the new layout.
- **A section the student wants to add or remove:** the structure is fixed. Say so in one line and tell them which section already carries what they want.

Then make the wireframe again from the prototype and show it again. Do this until the student says that the page is right.

### Step 5: Point to the next step

> Saved. Your wireframe is in `landing/pages/<name>/wireframe.html`. It follows your prototype, so when the copy changes, we draw it again.
>
> Next: run `/lp-brand`, step 9, brand guidelines. We decide how the page looks: colors, type and the style of the visuals. Then step 10 turns this wireframe into the real design.

**Do not start the brand guidelines.**

## Examples

**User says:** "/lp-lofi" after the student confirmed the HeadshotPro homepage prototype.
**Result:** reads 14 sections with their layouts (Hero `split` with a rating badge, Problem `cards`, Features `bento`, Showcase `before-after`, Pricing `tiers`), builds the wireframe with 4 yellow TODO notes and opens it. The student says Testimonials looks empty with two quotes; the agent changes the layout comment to `single`, rewrites the section around the stronger quote and draws the page again. The student says it's right. Points to step 9.

**User says:** "make the wireframe" while `prototype.md` still says **Status: draft**.
**Result:** "Your prototype is still a draft. Finish reading it with `lp-prototype` first, then come back."

## Files

| Reads | Writes |
|---|---|
| `landing/pages/<name>/prototype.md`, [references/template.html](references/template.html), `lp-prototype-story/references/structure.md` or `lp-prototype-product/references/structure-product.md` (the Layouts lists) | `landing/pages/<name>/wireframe.html`; `prototype.md` only for changes that the student asks for |
