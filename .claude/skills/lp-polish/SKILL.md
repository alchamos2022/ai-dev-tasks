---
name: lp-polish
description: Step 12, part 1 of the landing page course. Checks the full page so that it reads as one design and looks finished. One reviewer subagent looks at each section as a designer. Then the agent checks the flow from section to section (no two neighbours with the same layout or background), then the consistency of spacing, type, buttons, icons and visuals, then the small details, then life: brand color on icons, checks, the recommended plan and the visuals, so the page looks finished. The student agrees on the list before a fix. A section that only a new layout can fix gets one redraw round. Changes landing/pages/<name>/design.html. Use when the user says "/lp-polish", "polish the page", "make it one design", "clean up the design", or after lp-visuals. Requires landing/pages/<name>/design.html with all its visuals.
disable-model-invocation: true
---

# lp-polish

Step 12 of the course has three parts: polish, animate and responsive. This is part 1. Steps 10 and 11 made the page one section at a time. Thus each section looks good alone, but the full page can feel like a set of parts: two white sections after each other, three sizes of H2, two styles of button. This part finds those problems and fixes them, so the page reads as one design.

Polish makes the page consistent and finished. It does not redesign the page. If only a new layout can make one section look finished, polish runs one redraw round for that section, when the student agrees. The copy, the visuals and the brand stay as they are.

## CRITICAL

- If there is no `landing/pages/<name>/design.html`, tell the student to run `lp-hifi`, and stop. If `check_design.py` shows sections under "Not designed yet", tell the student to finish `lp-hifi`. If it shows stand-ins, tell the student to finish `lp-visuals`. Then stop.
- **Save the page first.** Before the first change, copy `design.html` to `design/steps/11-visuals.html`, if that file does not exist. Each copy in `design/steps/` is two folders deeper than `design.html`. In each copy, put `../../` before each relative path in `src`, `srcset` and `url()`, so that it shows its images.
- **The student agrees on the list first.** Do not change the page before the student says yes to the list.
- **Review each section.** Each section gets its own reviewer. In Claude Code, each reviewer is a subagent on Opus at high effort. Start all of them at the same time. Tell each one to read `references/review-section.md` and to do the task. The reviewers do not change files. You check the full page, and you write `polish.md`.
- **High effort or more.** Never run a reviewer below high effort. If the student asks for medium or low effort, warn them one time: "At medium effort, the reviewers miss many problems. I recommend high." Use medium only if they still want it after the warning.
- **What polish can change:** mirror a section (visual-left to visual-right), give a section another background of `brand.md`, add an edge between two sections (space, a line, a background change), and make spacing, type sizes, buttons, eyebrows, icons, radius and shadows the same everywhere. Polish can also give icons, checks, the recommended card and small details in the visuals the accent of `brand.md`, or a soft tint of it.
- **What polish cannot change:**
  - Words, and a new button or a new section: tell the student to change `prototype.md` with `lp-prototype` first. There is one exception: a shorter text in a row of cards, to give all cards the same number of lines (see **Rows of cards** in the checklist). Show the old words and the new words in the row. When the student agrees, change `prototype.md` first. Then run its fact check: `python3 ../lp-prototype/scripts/check.py <absolute path of prototype.md>`. Then change the page.
  - A new layout for a section (a grid becomes two columns), as a polish fix. If only a new layout can make a section look finished, the row is a `Redraw` (Step 5).
  - A new color or font: tell the student to change `brand.md` with `lp-brand` first.
  - The content of a visual: tell the student to run a change round of `lp-visuals`.
- **Do not touch the movement.** A visual with `data-play` plays once when it comes into view. Do not change its script or its keyframes. `lp-animate` is part 2.
- **Do not fix the phone layout.** `lp-responsive` is part 3. Only make sure that the phone layout is not worse than before.
- Never send, post or email a thing for the student.

## Guide the student

The student follows a course. Guide the student through the step. Do not do the work alone for the student.

- **Open:** say where they are first, in one line: "Step 12 of 14, part 1: polish". Then say which model to use.
- **Ask one question in each message.** Keep each message short: about 10 lines.
- **Use plain words.** Write "Problem and Solution are both white, so the visitor does not see where one stops", not CSS.
- **Close:** tell the student what you changed and why the next part comes next. End with one line: "Next: step 12 of 14, part 2: animation, /lp-animate".

## Workflow

```
- [ ] Step 1: Read what exists
- [ ] Step 2: Explain the step and the model
- [ ] Step 3: Tag the flow
- [ ] Step 4: Make the polish list
- [ ] Step 5: Fix the page
- [ ] Step 6: Look at the full page
- [ ] Step 7: Point to the next part
```

### Step 1: Read what exists

Run `python3 ../lp-explore-design/scripts/check_design.py <absolute path of design.html>` from the folder of this skill. Read `landing/brand.md`, `design.html` and, if it exists, `design/polish.md`. If there are several pages and the student names none, ask which page.

| What exists | Where to start |
|---|---|
| No `polish.md` | Step 2 |
| `polish.md` with `agreed` rows | Tell the student which fixes are done. Continue with Step 5. |
| All rows `done` or `skipped` | Tell the student that polish already ran, and how many fixes are on the page. Ask: "Do you want to start polish again, with a new review of each section? Or do you only want to change a few things?" To start again, rename `polish.md` to `polish-1.md` (or the next free number), and go to Step 3. For a few changes, ask what must change, then go to Step 6. |

### Step 2: Explain the step and the model

> This is step 12, part 1: polish. We made your page one section at a time. Now a reviewer looks at each section, as a designer who must ship it: the details, your brand color, and if it looks finished. Then I look at the full page: how each section flows into the next, and if the same things look the same everywhere. You get one list. You say what to fix, and I fix it. Your words, visuals and brand stay as they are.

> A strong model sees more of these problems. Use the strongest model of your tool, at high effort or more. Do not use medium effort: it misses many of them.

### Step 3: Tag the flow

Give each section of `design.html`, except Nav and Footer, two attributes. They change nothing that the visitor sees:

- `data-flow`: the layout. `center` (text in the middle, visual below or none), `visual-left`, `visual-right`, or `grid` (cards or tiles).
- `data-bg`: the name of the color token of `brand.md` that is the background of the section, for example `background`, `surface` or `dark`.

Run `check_design.py` again. It flags two neighbours with the same layout or the same background. A flag is a hint, not a row of the list. Look at each flag in the screenshot of Step 4. A sheet, a hairline or a dark band inside a section can already make a clear edge. If the eye sees the problem, it goes on the list. If not, it goes under "Checked, no fix" in `polish.md`, with the reason.

### Step 4: Make the polish list

1. **Screenshots.** Use [lp-screenshot](../lp-screenshot/SKILL.md), from the folder of this skill. The first time, run `npm install` in `../lp-screenshot/scripts`. Always add `--reduced-motion`. If you do not, the animated visuals below the fold show their empty start state. Take a screenshot of the full page at 1440px, and of the top of the page at 1280 by 720:

   ```
   node ../lp-screenshot/scripts/screenshot.mjs --url <absolute path of design.html> --width 1440 --full-page --reduced-motion --out full-1440.png
   node ../lp-screenshot/scripts/screenshot.mjs --url <absolute path of design.html> --width 1280 --height 720 --reduced-motion --out top-1280.png
   ```

2. **Review each section.** Start one reviewer for each section of `design.html`, at the same time (see CRITICAL). Join a very small section, for example a trust line or a logo strip, with the section above it. Nav goes with the first section, and Footer with the last. Give each reviewer the absolute paths of `design.html`, `brand.md`, `design/picks.md` and `lp-screenshot/scripts/screenshot.mjs`, the id of its section, and the ids of the sections before and after it. If polish ran before, also give the path of the old list (`polish-1.md`). If your tool cannot run subagents, do the task of [references/review-section.md](references/review-section.md) yourself, for each section, one at a time.
3. **Review the page.** While the reviewers work, do group 1 of [references/checklist.md](references/checklist.md) (Flow) and the item **Gray areas** of group 4 on the full screenshot. Read a long screenshot in parts. Look at each flag of Step 3.
4. **Join the reports.** When all the reviewers are done, compare their reports for group 2 (Consistency): the same thing must look the same in all sections. If more sections have the same problem, make one row. Each section must be in `polish.md`: with a row, or with its verdict under "Checked, no fix". Do not cut a row to keep the list short.

Write `landing/pages/<name>/design/polish.md`:

```
# Polish: <page>

| # | Group | Where | Problem | Fix | Status |
|---|---|---|---|---|---|
| 1 | Flow | Problem, Solution | Both have the cream background, so they blur into one | Solution gets the white surface | open |

## Checked, no fix

- <the flag of check_design.py>: <why the eye does not see a problem>
- <section>: finished. <the verdict of the reviewer>
```

Show the list in plain words, in page order, one line for each row, with its number. For a `Redraw` row, say that the section gets three new versions, and the student picks one. Then ask:

> Do you agree? Tell me the numbers that you want to skip, or add what you see yourself.

Set each row to `agreed` or `skipped`. If the student asks for a thing that polish cannot change, tell which step does it (see CRITICAL).

### Step 5: Fix the page

1. Fix the `agreed` rows, in the order of the list. Flow first: a mirrored section changes what the sections around it need. Put a shared value in the Base block of `design.html` as a CSS variable, not in each section. Do the `Redraw` rows last.
   - **Redraw:** run one round of `lp-hifi` for the section (its Step 6, items 1 to 4). Run `lp-explore-design` with `explore <page> <section> <the fix of the row>`, show the three versions, and run `add` with the pick of the student. Tell the designer that the section has the finished visuals of step 11, and that the new versions keep them.
2. Set each fixed row to `done`, and update `data-flow` and `data-bg`.
3. Run `check_design.py`. It must show no copy, color or image problems. The copy check makes sure that no word changed. A flow flag can stay if it is under "Checked, no fix".
4. Take the screenshots again with `lp-screenshot` and `--reduced-motion`, and one at 390px. Compare them with `design/steps/11-visuals.html`. Only the rows of the list can look different. The phone layout must not be worse.

### Step 6: Look at the full page

Open `design.html` and ask:

> Here is your polished page. Scroll through it as your customer does. Does it read as one page now? Tell me what still looks wrong. Rough notes are fine.

For each note, add a row to `polish.md` and fix it. Do this until the student says yes.

### Step 7: Point to the next part

> Saved. Your page reads as one design now, in `landing/pages/<name>/design.html`. The page before polish is in `design/steps/11-visuals.html`.
>
> Next: run `/lp-animate`, step 12, part 2, animate. We add small load and scroll effects, so that the page does not feel static.

**Do not start the animation.**

## Examples

**Student:** "/lp-polish" for Tidy, after lp-visuals.
**Result:** the flow tags show that Problem and Solution are both `visual-left` on the cream background. The list has 9 rows: Solution mirrors to `visual-right` and gets the white surface; the H2 of How it works is 40px, but all other H2s are 48px; two eyebrows are green text and three are gray pills; the hero button has 14px radius and the other buttons 10px; the hero headline ends with one word alone on its line; at 1280 by 720, the button is under the fold; the Pricing checks are black and the Pro card has only an outline. The student skips the fold row: "I like the big visual". The agent fixes 8 rows. `check_design.py` shows "Nothing to fix".

**Student:** "/lp-polish" for ProIntro.
**Result:** 11 reviewers start at the same time. The FAQ reviewer finds 14 questions in the heavy headline font, all closed, with gray plus signs: "a wall of headlines, no brand color". Its row: questions in the body font at medium weight, the first one open, the plus on a soft tint of the accent. The Problem reviewer finds three gray phones, and gives the active field and the cursor the accent. The list has 12 rows. The student agrees to all of them.

**Student:** "/lp-polish", and the student says "add a button after the testimonials".
**Result:** "A new button is a copy change, so it is not part of polish. Add it in prototype.md with lp-prototype, then run a change round of lp-hifi for that section. Then we continue here."

**Student:** "/lp-polish", and `polish.md` has 3 rows `agreed` and 2 rows `done`.
**Result:** "2 of 5 fixes are on your page. I continue with row 3." The agent fixes rows 3 to 5.

## Files

| Reads | Writes |
|---|---|
| `landing/brand.md`, `landing/pages/<name>/design.html`, `design/polish.md`, `design/picks.md`, `references/checklist.md`, `references/review-section.md` | `design.html`, `design/polish.md`, `design/polish-1.md` (a restart), `design/steps/11-visuals.html`. Through lp-explore-design, for a `Redraw` row: `design/explore/`, `design/picks.md`. |
