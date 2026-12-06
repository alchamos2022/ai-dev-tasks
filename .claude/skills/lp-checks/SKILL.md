---
name: lp-checks
description: Step 13 of the landing page course. Does the final checks of the finished page before it goes live. Checkers run at the same time as subagents and check search (the keyword in the H1, the title and the copy, compared with the pages that rank), AI answers (FAQ answers, structured data), speed (image weight, fonts, scripts), sharing, links and buttons, and a last read. They make one list of problems. The student agrees on the list before a fix. For the H1, the title and the meta description, it gives 3 options that fit the brand story and the keyword. Changes landing/pages/<name>/design.html. Use when the user says "/lp-checks", "final checks", "check the page before it goes live", "SEO check", "page speed", "compress the images", or after lp-responsive. Requires landing/pages/<name>/design.html with all its visuals.
disable-model-invocation: true
---

# lp-checks

Step 13 is the final check of the page. After step 12, the page looks right and works on each screen. But a visitor is not the only reader. Google reads the page, AI assistants read it, and a slow phone loads it. This step finds what these readers miss, and fixes it before the page goes live.

The step has two parts. First, checkers find the problems and make one list. Then the student agrees on the list, and the skill fixes each row.

## CRITICAL

- If there is no `landing/pages/<name>/design.html`, tell the student to run `lp-hifi`, and stop. If `check_design.py` shows sections under "Not designed yet", tell the student to finish `lp-hifi`. If it shows stand-ins, tell the student to finish `lp-visuals`. Then stop.
- **Check the final file.** The checks read `design.html`, the file that goes live. They do not read the live site.
- **Save the page first.** Before the first change, copy `design.html` to `design/steps/13a-before-checks.html`, if that file does not exist. Then the page as it was just before the checks stays, also after changes that came after step 12. Each copy in `design/steps/` is two folders deeper than `design.html`. In each copy, put `../../` before each relative path in `src`, `srcset` and `url()`, so that it shows its images.
- **The student agrees on the list first.** Do not change the page before the student says yes to the list.
- **Words change in `prototype.md` first.** A new H1, title, meta description or FAQ answer goes into `prototype.md`. Then it goes on the page, word for word.
- **The keyword never bends a line.** An H1 option reads as the customer talks. Never put the keyword in with a colon, and never write a line only to hold it. "Keep the H1 as it is" is always an option.
- **What this step can change:** the `<head>` (title, meta description, canonical, share tags, favicon, structured data), attributes (`alt`, `lang`, `width`, `height`, `loading`, `aria-label`), image files and their paths, link targets, how fonts and scripts load, the font size of the H1 (so that it has 3 lines at most), and the words that the student picks.
- **What this step cannot change:**
  - The layout, the look or the order of a section: tell the student to run a change round of `lp-hifi`.
  - A color or a font: tell the student to change `brand.md` with `lp-brand` first.
  - The content of a visual: tell the student to run a change round of `lp-visuals`.
- **Do not overwrite the source images.** Write each compressed image as a new file. The files in `landing/proof/` stay as they are.
- **The page looks the same.** After the fixes, the page looks the same as before at 1440px and 390px, except for the words that the student picked.
- Never send, post or email a thing for the student.

## Guide the student

The student follows a course. Guide the student through the step. Do not do the work alone for the student.

- **Open:** say where they are first, in one line: "Step 13 of 14: checks". Then say which model to use.
- **Ask one question in each message.** Keep each message short: about 10 lines.
- **Use plain words.** Write "The hero photo is 2.4 MB, so a phone waits 3 seconds for it", not "LCP element exceeds budget".
- **Close:** tell the student what you changed and why the next step comes next. End with one line: "Next: step 14 of 14: measure, /lp-measure".

## Workflow

```
- [ ] Step 1: Read what exists
- [ ] Step 2: Explain the step and the model
- [ ] Step 3: Run the checkers
- [ ] Step 4: Agree on the list
- [ ] Step 5: Fix the page
- [ ] Step 6: Check again
- [ ] Step 7: Point to the next step
```

### Step 1: Read what exists

Run `python3 ../lp-explore-design/scripts/check_design.py <absolute path of design.html>` from the folder of this skill. Read `landing/pages/<name>/brief.md`, `prototype.md` and, if it exists, `design/checks.md`. If there are several pages and the student names none, ask which page.

| What exists | Where to start |
|---|---|
| No `checks.md` | Step 2 |
| `checks.md` with `open` rows | Ask the student about the list. Continue with Step 4. |
| `checks.md` with `agreed` rows | Tell the student which fixes are done. Continue with Step 5. |
| All rows `done` or `skipped` | Ask what must change. Then go to Step 6. |

### Step 2: Explain the step and the model

> This is step 13: final checks. Your page looks right now. But Google, AI assistants and slow phones read it too. I check six things: search, AI answers, speed, sharing, the links and buttons, and a last read for small errors. You get one list. You say what to fix, and I fix it. Your page looks the same after the fixes.

> A strong model finds more of these problems. Use the strongest model of your tool, at high effort or more. Do not use medium effort: it misses many of them.

### Step 3: Run the checkers

Start four checkers at the same time. In Claude Code, each checker is a subagent on Opus at high effort. Never run a checker below high effort. If the student asks for medium or low effort, warn them one time: "At medium effort, the checkers miss many problems. I recommend high." Use medium only if they still want it after the warning. It does not see this conversation, so give it all that it needs in its task:

- the absolute path of `design.html` and of the `landing/` folder
- its part of [references/checks.md](references/checks.md), and the path of that file
- the return format below

| Checker | Part of `checks.md` | Also reads |
|---|---|---|
| Search | 1. Search | `landing/seo-brief.md`, `landing/story.md`, `prototype.md`, and [../lp-seo/references/data.md](../lp-seo/references/data.md) for the keyword tool |
| AI answers | 2. AI answers | `landing/product.md`, `landing/features.md`, `landing/seo-brief.md`, `prototype.md` |
| Speed | 3. Speed | the image files of the page |
| Sharing, links and last read | 4. Sharing, 5. Links and buttons, 6. Last read | `brief.md`, `landing/product.md`, `prototype.md` |

If the page has no `seo-brief.md` (search does not feed it), the Search checker does only the technical checks.

Each checker reads the page and does its checks. It does not change a file. It returns this table:

```
| Area | Where | Problem | Why it matters | Fix | Kind |
|---|---|---|---|---|---|
| Speed | Hero | The photo is 2.4 MB and 3000px wide, but it shows at 560px | A phone waits about 3 seconds for the first screen | A 1120px WebP of about 120 KB, with width and height | image |
```

**Kind** is `code` (an attribute, the `<head>`, a link, a script), `image` (a new image file), or `words` (a change in `prototype.md`). After the table, the checker writes one line for each check that found no problem.

If your tool cannot run subagents, do the four checks one after the other in this conversation.

When all four checkers return, make one list. Remove the rows that two checkers both found. Put the rows in order of effect: first what stops a reader (a page that Google cannot index, a broken button), then what costs visitors (a slow first screen, a missing keyword), then the small details. Put only real problems on the list. A page with 8 good fixes is better than a page with 30 small ones.

Write `landing/pages/<name>/design/checks.md`:

```
# Final checks: <page>

| # | Area | Where | Problem | Fix | Kind | Status |
|---|---|---|---|---|---|---|
| 1 | Search | H1 | The H1 does not say what the product is, and the keyword is only in the FAQ | 3 options, see below | words | open |

## H1 options

<the options of row 1, from the Search checker>

## Checked, no problem

- <one line for each check that found no problem>
```

### Step 4: Agree on the list

Show the list in plain words, one line for each row, with its number. Show the speed numbers as numbers that the student understands: the weight of the page before and after, in MB. Then ask:

> Do you agree? Tell me the numbers that you want to skip, or add what you see yourself.

Set each row to `agreed` or `skipped`. If the student asks for a thing that this step cannot change, tell which step does it (see CRITICAL).

If the share image row is `agreed`, start `lp-share-image` with `explore <page>` immediately, as a subagent. Tell the subagent to read `../lp-share-image/SKILL.md` and do the task. It works while you ask about the other rows.

Then ask about each `words` row, one row in each message. For the H1, show the options of the Search checker, each in one line, with the recommendation and its reason:

> Which H1 do you want? You can also keep the H1 as it is, or write your own.

When `lp-share-image` returns, show the two JPGs. Give each one in one line, and the recommendation of the designer. Then ask:

> Which share image do you want? Rough notes are fine.

If the student has notes, run `lp-share-image` with `change <page> <version> <the notes, word for word>`.

### Step 5: Fix the page

1. **Images.** If rows of the kind `image` are `agreed`, start one subagent for them. The share image row is not part of it: `lp-share-image` makes it. It writes the new image files to `landing/pages/<name>/images/`, and returns the new paths and sizes. It does not change `design.html`. While it works, do items 2 and 3.
2. **Words.** Write the words that the student picked in `prototype.md`. Then put them on the page, word for word.
3. **Code.** Fix the `code` rows, in the order of the list.
4. **Image paths.** When the image subagent returns, put the new paths, `srcset`, `width` and `height` in `design.html`.
5. **Share image.** Copy the picked JPG to `landing/pages/<name>/og-<name>.jpg`. Add the share tags that `lp-share-image` returned to the `<head>` of `design.html`. Their domain is the domain of the canonical tag.
6. Set each fixed row to `done`.

### Step 6: Check again

1. Run `check_design.py`. It must show no copy, color or image problems. The copy check makes sure that the words on the page are the words of `prototype.md`.
2. Do again the checks of each fixed row. For speed, run Lighthouse again, and compare the weight of the page before and after.
3. Take the screenshots and the image sizes of the page before and after, with [lp-screenshot](../lp-screenshot/SKILL.md), from the folder of this skill. Run the two commands at the same time. Do not write your own screenshot script.

   ```
   node ../lp-screenshot/scripts/screenshot.mjs --url <absolute path of design/steps/13a-before-checks.html> --widths 1440,1024,768,390 --full-page --reduced-motion --images --out shots/before
   node ../lp-screenshot/scripts/screenshot.mjs --url <absolute path of design.html> --widths 1440,1024,768,390 --full-page --reduced-motion --images --out shots/after
   ```

   Compare the screenshots at 1440px and at 390px. Only the picked words can look different. Compare the `images-<width>.json` files: each image that shows must have the same `width` and `height` before and after, and `loaded` must be true.
4. Copy `design.html` to `design/steps/13-checks.html`.

Then tell the student what changed, in one short line for each row.

### Step 7: Point to the next step

> Saved. Your page is ready to go live, in `landing/pages/<name>/design.html`. The page before the checks is in `design/steps/13a-before-checks.html`.
>
> Next: run `/lp-measure`, step 14, the last step: measure. When your page is live, we set up the measurement in your analytics tool, so you see if it converts.

**Do not start the measure step.**

## Examples

**Student:** "/lp-checks" for Tidy, after lp-responsive.
**Result:** the four checkers return 11 rows. The agent removes 2 rows that two checkers both found. The list has 9 rows: the H1 "Get paid without the awkward follow-up" does not say what Tidy is; the hero photo is 2.1 MB; the FAQ has no structured data; three FAQ answers start with "Great question"; the share image is missing; the Pricing button goes to `#`; the fonts block the first paint; two icon buttons have no label; "invoicing" and "invoiceing" are both on the page. The student skips the share image: "I make it myself". For the H1, the Search checker gives 3 options. The student picks "Invoice reminders that get you paid, without the awkward follow-up". The agent writes it in `prototype.md`, then on the page. The image subagent makes WebP files. The page goes from 4.8 MB to 0.9 MB.

**Student:** "/lp-checks", and the student says "make the hero shorter".
**Result:** "A shorter hero is a change of the layout, so it is not part of the final checks. Run a change round of lp-hifi for the hero. Then we continue here."

**Student:** "/lp-checks" for an ad page, with no `seo-brief.md`.
**Result:** the Search checker does only the technical checks: one H1, the title, the meta description, the canonical tag and the alt text. It does not compare the page with the pages that rank.

## Files

| Reads | Writes |
|---|---|
| `landing/pages/<name>/design.html`, `prototype.md`, `brief.md`, `design/checks.md`, `landing/seo-brief.md`, `landing/story.md`, `landing/product.md`, `landing/features.md` | `design.html`, `prototype.md` (the picked words only), `design/checks.md`, `landing/pages/<name>/images/`, `og-<name>.jpg` (through `lp-share-image`), `design/steps/13a-before-checks.html`, `design/steps/13-checks.html` |
