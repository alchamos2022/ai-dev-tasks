---
name: lp-animate
description: Step 12, part 2 of the landing page course. Adds small load and scroll effects to the page, so that it does not feel static. First asks the student if they want effects or want to skip this part. Then adds them without a list, and tells the student what changed. Changes landing/pages/<name>/design.html. Use when the user says "/lp-animate", "animate the page", "add scroll effects", "add load animations", "make it feel less static", or after lp-polish. Requires landing/pages/<name>/design.html with all its visuals.
disable-model-invocation: true
---

# lp-animate

Step 12 of the course has three parts: polish, animate and responsive. This is part 2. After polish, the page reads as one design, but it is still: each section is there before the visitor scrolls to it. This part adds small effects. The hero comes in when the page loads, and each section comes in when the visitor scrolls to it. The effects are short and calm, and each one plays only one time.

This part is optional. Some pages are better still. The student decides.

## CRITICAL

- If there is no `landing/pages/<name>/design.html`, tell the student to run `lp-hifi`, and stop. If `check_design.py` shows sections under "Not designed yet" or stand-ins, tell the student to finish `lp-hifi` and `lp-visuals` first, and stop.
- **Ask first.** Before you read the page in detail, ask the student if they want effects. If they skip, point to part 3 and stop.
- **Save the page first.** Before the first change, copy `design.html` to `design/steps/12a-polish.html`, if that file does not exist. Each copy in `design/steps/` is two folders deeper than `design.html`. In each copy, put `../../` before each relative path in `src`, `srcset` and `url()`, so that it shows its images.
- **Add, do not list.** After the student says yes in Step 1, select the effects and add them. Do not write a list for the student to agree on first. After the change, tell the student what you added.
- **Effects only.** The copy, the layout, the colors and the visuals stay as they are. If the student wants another thing, tell which step does it: `lp-prototype` for words, `lp-hifi` for a layout, `lp-brand` for a color, `lp-visuals` for a visual.
- **Do not touch the visuals that move.** A visual with `data-play` already plays one time when it comes into view. Do not change its script or its keyframes. Do not put an effect on that visual: the section around it can come in, the visual stays where it is.
- **Calm effects only:**
  - Animate only `opacity` and `transform`. Never animate the size, the margin or the color of a layout element.
  - Each effect plays one time. It does not play again when the visitor scrolls back.
  - An effect is short: at most 600ms. The full load effect of the hero is done in less than 1 second.
  - No parallax, no scroll-jacking, no effect that follows the mouse, no bounce and no text that types itself.
  - Nothing moves more than 24px.
- **The page works without the effects.** With reduced motion, or without JavaScript, the visitor sees the full page at once. Nothing is hidden at the start that only the script shows.
- **Do not fix the phone layout.** `lp-responsive` is part 3. Only make sure that the phone layout is not worse than before.
- Never send, post or email a thing for the student.

## Guide the student

The student follows a course. Guide the student through the step. Do not do the work alone for the student.

- **Open:** say where they are first, in one line: "Step 12 of 14, part 2: animation". Then say which model to use.
- **Ask one question in each message.** Keep each message short: about 10 lines.
- **Use plain words.** Write "the three cards come in one after the other", not CSS.
- **Close:** tell the student what you changed and why the next part comes next. End with one line: "Next: step 12 of 14, part 3: phones and tablets, /lp-responsive".

## Workflow

```
- [ ] Step 1: Ask if the student wants effects
- [ ] Step 2: Read what exists
- [ ] Step 3: Select the effects
- [ ] Step 4: Add the effects
- [ ] Step 5: Look at the full page
- [ ] Step 6: Point to the next part
```

### Step 1: Ask if the student wants effects

> This is step 12, part 2: animate. Your page is still now: each section is already there before your visitor scrolls to it. I can add small effects: the top of the page comes in when it loads, and each section comes in when your visitor scrolls to it. Each effect is short and plays one time. The visuals that already move stay as they are.
>
> This part is optional. Some pages are better still. Do you want the effects, or do you want to skip to part 3?

If the student skips, go to Step 6 and use its second text.

> A strong model makes calmer effects. Use the strongest model of your tool, at high effort or more. Do not use medium effort: the effects get clearly worse.

### Step 2: Read what exists

Run `python3 ../lp-explore-design/scripts/check_design.py <absolute path of design.html>` from the folder of this skill. Read `landing/brand.md`, `design.html` and, if it exists, `design/polish.md`. If there are several pages and the student names none, ask which page. If the page already has effects (`data-reveal`), ask what must change. Then go to Step 5.

In `design.html`, find:

- the visuals with `data-play` and their script. Do not change them.
- the transitions that are already there, for example on the buttons.
- the `@media (prefers-reduced-motion: ...)` rules that are already there.

### Step 3: Select the effects

Take screenshots of the full page at 1440px with reduced motion (see `lp-polish`, Step 4). Look at each section. Then select effects from this menu. Use only the effects that help the page. A page with 4 good effects is better than a page with 10.

| Effect | Where | What the visitor sees |
|---|---|---|
| Load | the hero | the headline, the subhead, the button and the visual come in one after the other |
| Section | each section below the fold | the head of the section fades in and moves up a little when it comes into view |
| Row | a row or grid of items (cards, steps, plans) | the items come in one after the other, from left to right |
| Hover | buttons, links, cards that are links | the hover state of `lp-polish` changes in a short transition, not at once |

Do not give an effect to the Nav, the Footer or a section where the visual with `data-play` is the first thing in view. Do not move an element that holds a `data-play` visual: the visual moves with it. Do not give the Row effect to the cells of one shared sheet: a moving cell shows the color behind the sheet.

### Step 4: Add the effects

1. Put a Motion part in the Base block of `design.html`: the shared styles at the top of the page, which all sections use. Give it CSS variables for the duration, the easing, the distance and the delay between two items. All effects use these variables. Example values: 500ms, `cubic-bezier(0.2, 0.7, 0.2, 1)`, 16px, 80ms.
2. Put each effect on its elements with a data attribute, not a new class in each section: `data-reveal` on an element that comes in, and `data-reveal-row` on a row whose items come in one after the other. Put `data-reveal` on an element that has its own box at every width, such as a headline. A wrapper that is `display: contents` on a phone has no box, and its effect does not play.
3. Build the start state in this way. If you do not, the hero shows, fades out and comes back, or its effect does not play:
   - Add `js-motion` to the page with a one-line script in `<head>`, before the first paint.
   - Put the start state in `@media (prefers-reduced-motion: no-preference)`, under `.js-motion`, and write it as "not in yet": `.js-motion [data-reveal]:not(.in)`. Thus, without the script or with reduced motion, nothing is hidden.
   - Put the transition only on the `.in` state. Then an element never fades out.
4. Add one small script at the end of `<body>`. A script in the middle of the page does not see the sections under it, and they stay hidden. The script marks each `data-reveal` element as `in` when it comes into view, then stops to watch that element. If the page has a `data-play` script, use its `IntersectionObserver` pattern. The hero gets its load effect without the observer.
5. Run `check_design.py`. It must show no copy, color or image problems. The copy check makes sure that no word changed.
6. Look at the page with effects and with reduced motion, at 1440px and at 390px:
   - With reduced motion, the page looks the same as `design/steps/12a-polish.html`.
   - With effects, each section is fully in view after its effect. No element stays hidden or half moved, also when the visitor jumps to a section with a link of the nav.
   - The page has no horizontal scroll while an element moves.
   - The visuals with `data-play` still play one time when they come into view.
7. Tell the student what you added, in one short line for each effect, for example: "The three promise cards come in one after the other."

### Step 5: Look at the full page

Open `design.html` and ask:

> Here is your page with its effects. Reload it and scroll through it as your customer does. Do the effects feel calm, or is a thing too much? Tell me what to change. Rough notes are fine.

For each note, change the page. Do this until the student says yes. Then copy `design.html` to `design/steps/12b-animate.html`.

### Step 6: Point to the next part

If the student added effects:

> Saved. Your page has its effects now, in `landing/pages/<name>/design.html`. The page before them is in `design/steps/12a-polish.html`.
>
> Next: run `/lp-responsive`, step 12, part 3, responsive. We make the page work well on phones and tablets.

If the student skipped this part:

> OK. Your page stays still. Next: run `/lp-responsive`, step 12, part 3, responsive. We make the page work well on phones and tablets.

**Do not start the responsive part.**

## Examples

**Student:** "/lp-animate" for Tidy, after lp-polish.
**Result:** the student wants effects. The agent adds 4: the hero comes in on load; each section head fades in and moves up; the three Promise strip cards come in one after the other; the buttons change color in 150ms. How it works and Features get no row effect, because their visuals already move. The Problem pains get none, because they are cells of one sheet. The agent tells the student the 4 effects, one line each. The student says "too much on the cards", and the agent removes the row effect. With reduced motion, the page looks the same as before.

**Student:** "/lp-animate", and the student says "no thanks, I like it still".
**Result:** "OK. Your page stays still. Next: run `/lp-responsive`, step 12, part 3, responsive." The agent changes nothing.

**Student:** "/lp-animate", and the student says "make the headline type itself".
**Result:** "Text that types itself makes the visitor wait for your headline. It is not one of the effects of this step. I can let the headline fade in with the rest of the hero."

## Files

| Reads | Writes |
|---|---|
| `landing/brand.md`, `landing/pages/<name>/design.html`, `design/polish.md` | `design.html`, `design/steps/12a-polish.html`, `design/steps/12b-animate.html` |
