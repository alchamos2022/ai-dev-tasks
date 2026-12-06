---
name: lp-responsive
description: Step 12, part 3 of the landing page course. Checks the page on phones and tablets with one fixer subagent for each section, all at the same time, and fixes what breaks: horizontal scroll, a hero button below the fold, small tap areas, type that is too large or too small, padding on top of padding, and long stacks of cards. It fixes without a list, then tells the student what changed. The desktop page does not change. Changes landing/pages/<name>/design.html. Use when the user says "/lp-responsive", "make it work on mobile", "fix the phone layout", "check it on a phone", "responsive", or after lp-animate. Requires landing/pages/<name>/design.html with all its visuals.
disable-model-invocation: true
---

# lp-responsive

Step 12 of the course has three parts: polish, animate and responsive. This is part 3. It comes last, because the design does not change after this. Steps 10 and 11 already made each section at 390px wide. But each section was made alone, and only at one phone width. This part checks the full page on phones and tablets, and fixes what breaks.

Responsive fixes the page on small screens. It does not redesign it. The desktop page stays as it is.

## CRITICAL

- If there is no `landing/pages/<name>/design.html`, tell the student to run `lp-hifi`, and stop. If `check_design.py` shows sections under "Not designed yet", tell the student to finish `lp-hifi`. If it shows stand-ins, tell the student to finish `lp-visuals`. Then stop.
- **Save the page first.** Before the first change, copy `design.html` to `design/steps/12b-animate.html`, if that file does not exist. If the student skipped `lp-animate`, copy it to `design/steps/12a-polish.html`, if that file does not exist. Each copy in `design/steps/` is two folders deeper than `design.html`. In each copy, put `../../` before each relative path in `src`, `srcset` and `url()`, so that it shows its images.
- **One fixer for each section.** In Claude Code, each fixer is a subagent on Opus at medium effort. Start all of them at the same time. Tell each one to read `references/fix-section.md` and to do the task. All the fixers write `design.html`. Thus each fixer changes only the CSS block of its own section, and reads the file again right before each edit. A fix for all sections and a change of taste come back in its report. You do them.
- **Fix, do not list.** These are not changes of taste: a tap area is too small, or a label is cut off. Find the problems and fix them. Do not write a list for the student to agree on first. After the fixes, tell the student what changed.
- **The desktop page does not change.** Change only the CSS inside the media queries of the phone and the tablet. At 1440px, the page must look the same as before, pixel for pixel.
- **What responsive can change on a phone or a tablet:** sizes, spacing, padding, the order of the parts of a section, a grid that becomes one column or a swipe row, a frame or a background that you hide, and a visual that shows only its key detail.
- **What responsive cannot change:**
  - Words, and a new button or a new section: tell the student to change `prototype.md` with `lp-prototype` first.
  - A new layout for a section on desktop: tell the student to run a change round of `lp-hifi`.
  - A new color or font: tell the student to change `brand.md` with `lp-brand` first.
  - The content of a visual: tell the student to run a change round of `lp-visuals`.
- **Do not break the movement.** The visuals with `data-play` and the effects of `lp-animate` must still play one time on a phone. Do not change their scripts.
- Never send, post or email a thing for the student.

## Guide the student

The student follows a course. Guide the student through the step. Do not do the work alone for the student.

- **Open:** say where they are first, in one line: "Step 12 of 14, part 3: phones and tablets". Then say which model to use.
- **Ask one question in each message.** Keep each message short: about 10 lines.
- **Use plain words.** Write "on a phone, the three plans stack into one tall column, so the visitor scrolls three screens", not CSS.
- **Close:** tell the student what you changed and why the next step comes next. End with one line: "Next: step 13 of 14: checks, /lp-checks".

## Workflow

```
- [ ] Step 1: Read what exists
- [ ] Step 2: Explain the step and the model
- [ ] Step 3: Check the full page
- [ ] Step 4: Fix each section
- [ ] Step 5: Join and check
- [ ] Step 6: Look at the full page
- [ ] Step 7: Point to the next step
```

### Step 1: Read what exists

Run `python3 ../lp-explore-design/scripts/check_design.py <absolute path of design.html>` from the folder of this skill. Read `landing/brand.md` (its **Layout** part has the phone rules), `design.html` and, if they exist and `design/polish.md`. If there are several pages and the student names none, ask which page.

### Step 2: Explain the step and the model

> This is step 12, part 3: responsive. Most of your visitors will see your page on a phone. We made each section at phone size, but one at a time. Now I check the full page on phones and tablets. Then a fixer for each section fixes what breaks, all at the same time. Then I tell you what changed. Your page on a computer stays as it is.

> A strong model sees more of these problems. Use the strongest model of your tool, at its highest effort.

### Step 3: Check the full page

1. **Find the breakpoints** of the page: the widths in its `@media` rules. The fixers check these widths:

   | Width | Why |
   |---|---|
   | 390 by 844 | a usual phone, and the fold |
   | 360 | a small phone |
   | 768 | a tablet, upright |
   | 1024 | a tablet on its side, or a small laptop |
   | one pixel above each breakpoint | for example 881px for a breakpoint at 880px. Just above a breakpoint, a layout has the least space, and most problems are there. |

2. **Measure sideways scroll** at each width from 360 to 1440px, in steps of 40px. Write down the widths where the page is wider than the screen, and the section that causes it.
3. **Take the desktop screenshot** that you compare with at the end. Use [lp-screenshot](../lp-screenshot/SKILL.md), from the folder of this skill (the first time, run `npm install` in `../lp-screenshot/scripts`):

   ```
   node ../lp-screenshot/scripts/screenshot.mjs --url <absolute path of the saved page in design/steps/> --width 1440 --full-page --reduced-motion --out before-1440.png
   ```

### Step 4: Fix each section

Start one fixer for each section of `design.html`, at the same time (see CRITICAL). Nav goes with the first section, and Footer with the last. Give each fixer:

- the absolute paths of `design.html`, `brand.md` and `lp-screenshot/scripts/screenshot.mjs`
- the id of its section
- the widths of Step 3
- the widths where its section causes sideways scroll, if there are any

If your tool cannot run subagents, do the task of [references/fix-section.md](references/fix-section.md) yourself, for each section, one at a time.

### Step 5: Join and check

1. **Base fixes.** When all the fixers are done, read their reports. Put each **Base** fix in the Base block one time, as a CSS variable, inside the media query of its width.
2. **Questions.** Ask the student each **Question** of the reports, one in each message. Do a change only after a yes.
3. Run `check_design.py`. It must show no copy, color or image problems. The copy check makes sure that no word changed.
4. Do these checks:
   - At 1440px, the full page is the same as `before-1440.png`, pixel for pixel.
   - At each width from 360 to 1440px, the page does not scroll sideways.
   - On a phone, the visuals with `data-play` and the effects of `lp-animate` still play one time. Test this with motion on, one screen at a time.

   If a check fails, find the section, and fix it yourself.
5. Tell the student what changed, in one short line for each fix, from the reports. For example: "On a phone, the footer links are now easy to tap."

### Step 6: Look at the full page

Open `design.html` and ask:

> Here is your page for phones and tablets. Make the browser window narrow, or open the phone view of your browser (in Chrome: right-click, Inspect, then the phone icon). Scroll through it as your customer does on a phone. What still looks wrong? Rough notes are fine.

Fix each note. Do this until the student says yes. Then copy `design.html` to `design/steps/12c-responsive.html`.

### Step 7: Point to the next step

> Saved. Your page works on phones and tablets now, in `landing/pages/<name>/design.html`. The page before this part is in `design/steps/`.
>
> Step 12 is done: your page reads as one design, it moves where it helps, and it works on each screen. Next: run `/lp-checks`, step 13, final checks. We check the page for search, AI answers, speed, sharing and small errors, before it goes live.

**Do not start the final checks.**

## Examples

**Student:** "/lp-responsive" for Tidy, after lp-animate.
**Result:** the agent finds two breakpoints, at 880 and 1100px. It starts 9 fixers at the same time. Phones at 360 and 390px need almost nothing. The fixers fix 7 problems, most of them on tablets and just above the phone layout: the footer and nav links get a 44px tap area, long lines on a tablet get a maximum width, the picture strips show their key detail, and the Final CTA headline has 3 lines at 900px. One fixer returns a question, and the agent asks it: "On a phone, the two Comparison lists stack. Do you want them as a swipe row?" The student says no. At 1440px, the page is the same as before. The agent tells the student the 7 changes, one line each.

**Student:** "/lp-responsive", and the student says "make the hero headline shorter on mobile".
**Result:** "Other words are a copy change, so they are not part of this step. Change the headline in prototype.md with lp-prototype, then run a change round of lp-hifi. I can make the headline smaller on a phone, so it fits in fewer lines."

## Files

| Reads | Writes |
|---|---|
| `landing/brand.md`, `landing/pages/<name>/design.html`, `design/polish.md`, `references/checklist.md`, `references/fix-section.md` | `design.html`, `design/steps/12c-responsive.html` |
