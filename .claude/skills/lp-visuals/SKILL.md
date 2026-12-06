---
name: lp-visuals
description: Step 11 of the landing page course. Replaces each stand-in visual that lp-hifi left on the page with a finished visual, one section at a time. Most visuals are static tiles. A visual where the movement is the message becomes an animated mockup. The student picks how each visual is made: built in HTML, a real screenshot of the product, or a photo. lp-make-visual draws them. The hero visual gets three versions, and the student picks one. Changes landing/pages/<name>/design.html. Use when the user says "/lp-visuals", "page visuals", "make the visuals", "replace the stand-ins", "fill the placeholders", or after lp-hifi. Requires landing/pages/<name>/design.html.
disable-model-invocation: true
---

# lp-visuals

Step 11 of the course. After step 10, the page has its design, but each visual is a simple stand-in: a real image as it is, a stock photo or a calm placeholder. This step replaces each stand-in with the finished visual: a product screen, an email, a calendar or a result, drawn in the brand. Most visuals are static. A visual where the movement is the message ("Overdue" changes to "Paid") becomes an animated mockup.

The student picks how each visual is made: built in HTML and CSS in the brand, a real screenshot of the product, or a photo.

The visuals follow the page, and never change it. The copy, the brand and the layout of each section stay as they are.

## CRITICAL

- If there is no `landing/pages/<name>/design.html`, tell the student to run `lp-hifi`, and stop. If `check_design.py` shows sections under "Not designed yet", tell the student to finish `lp-hifi` first, and stop.
- **The first round comes first.** The visuals of the first round set the look of all the visuals after it: the kit in the `Visuals` block. Finish that round before all other rounds. Then ask the student how to do the other rounds (Step 5).
- **One by one is the default.** Start a round only after the visuals of the section before it are on the page. Bulk mode is faster, but the student sees all the visuals only at the end.
- **lp-make-visual draws. You guide.** You talk to the student and run `lp-make-visual` for each round. Do not edit `design.html` yourself. In Claude Code, `lp-make-visual` runs as its own subagent on Opus at high effort. To run it, start a subagent, and tell it to read `../lp-make-visual/SKILL.md` and do the task.
- **High effort or more.** Never run a designer below high effort. If the student asks for medium or low effort, warn them one time: "At medium effort, the visuals get clearly worse. I recommend high." Use medium only if they still want it after the warning.
- **The student agrees on the plan first.** The plan says, for each visual, how it is made (built, screenshot or photo) and if it is static or animated. Do not start a round before the student says yes.
- **Screenshots from a safe copy.** Take a screenshot only in a test account or a local copy of the product, with demo data. Never change a shared or public copy of the product, and never show real customer data. The student signs in, not you.
- **The page is locked.** If the student wants other words, a new layout or another color, this is not step 11. Tell the student which step to run again: `lp-prototype` for words, `lp-hifi` for a layout, `lp-brand` for a color.
- Never send, post or email a thing for the student.

## Guide the student

The student follows a course. Guide the student through the step. Do not do the work alone for the student.

- **Open:** say where they are first, in one line: "Step 11 of 14: visuals". Then say which model to use, and how a round works.
- **Ask one question in each message.** Keep each message short: about 10 lines.
- **Use plain words.** Write "the email moves up and the label turns green", not CSS.
- **Opening files:** open a file for the student only when `landing/preferences.json` does not have `"openFiles": false`. When the student says not to open files, write that key and give the path in the chat from then on.
- **Close:** tell the student what you made and why the next step comes next. End with one line: "Next: step 12 of 14: polish, /lp-polish".

## Workflow

```
- [ ] Step 1: Read what exists
- [ ] Step 2: Explain the step and the model
- [ ] Step 3: Plan the visuals
- [ ] Step 4: Make the first round
- [ ] Step 5: Ask: one by one, or bulk
- [ ] Step 6: Make the other rounds
- [ ] Step 7: Look at the full page
- [ ] Step 8: Point to the next step
```

### Step 1: Read what exists

Run `python3 ../lp-explore-design/scripts/check_design.py <absolute path of design.html>` from the folder of this skill. It lists each stand-in. If it exists, read `design/visuals.md`. If there are several pages and the student names none, ask which page.

| What exists | Where to start |
|---|---|
| Stand-ins, and no `visuals.md` | Step 2 |
| `visuals.md`, and no round is done | Step 4 |
| `visuals.md`, only the first round is done | Tell the student that the visuals of <section> are on the page. Go to Step 5. |
| `visuals.md`, more rounds are done, and stand-ins are left | Tell the student which sections have their visuals. Continue with the first open round in Step 6, one by one. |
| No stand-ins | Ask what must change. For one visual, run a change round (Step 6, item 5). For the full page, go to Step 7. |

### Step 2: Explain the step and the model

> This is step 11: the page visuals. Your page has <n> stand-ins: simple pictures that hold the place of the real visuals. We replace them one section at a time. Each visual shows the one moment that its copy talks about, drawn in your brand. Most are still. A few move, where the movement is the message.

Then tell the student about the model:

> In design, a strong model has the largest effect on the result. In Claude Code, each visual designer runs on Opus at high effort. If you use another tool, select its strongest model at high effort or more before we start. Do not use medium effort: the visuals get clearly worse.

### Step 3: Plan the visuals

Make one round for each section with stand-ins, in page order. For each visual, select how it is made:

- **Built** (the default): drawn in HTML, CSS and SVG, in the brand. Best for one moment of the product: an email, a label that changes, a calendar. It is sharp at each width, and it can move.
- **Screenshot**: a real screenshot of the product. Best when the visitor wants to see the real product: a dashboard, an editor, a report. Use a screenshot from `landing/proof/screenshots/`, or take a new one.
- **Photo**: a photo of people or a place: a team at work, a salon, a cockpit. Use a photo of the student, or a free stock photo.

Then select static or animated:

- **Animated** if the copy is about a change, and a still picture cannot show that change. Examples: "Overdue" changes to "Paid", three reminders go out on day 1, 7 and 14, a messy list becomes a clean one. There is no limit: if each of the three steps of How it works is a change, all three move.
- **Static** for all other visuals. A static visual is not less work: it is the same product screen without the movement.

Write `landing/pages/<name>/design/visuals.md`:

```
# Visuals: <page>

| # | Section | Visual | Made as | Kind | Status | Notes from the student |
|---|---|---|---|---|---|---|
| 1 | Hero | A client's inbox: a friendly day-1 reminder | built | static | open | |
```

Show the plan in plain words, for example:

> 8 visuals in 4 rounds. 6 are built in your brand, 1 is a screenshot of your invoice list, and 1 is a photo of a freelancer at a desk. 2 move: the invoice that changes from Overdue to Paid, and the three reminders. Do you agree, or do you want another visual made in a different way?

When the student agrees, get each screenshot and photo before the first round. Ask about one visual in each message.

- **Screenshot:** if `landing/proof/screenshots/` has the screen, use it. If not, ask: "Do you have a screenshot of <the screen>, or do I take it? To take it, I need a test account or a local copy with demo data." To take it, open the product in a browser, and let the student sign in. Do the steps of a user until the screen shows the moment of the Visual line. Take the screenshot at the size of the frame on the page, at 2x. If the screen needs no sign-in, use [lp-screenshot](../lp-screenshot/SKILL.md) with its URL. Save it to `landing/proof/screenshots/`.
- **Photo:** ask if the student has a real photo. If not, find a free stock photo (Unsplash, Pexels) that fits the Visual line. Make a photo with an AI tool only if the student asks for it. Show each photo to the student before a designer uses it. Ask them to check the details that only a person of the field sees. Save the photo to `landing/pages/<name>/images/`, and write its source and credit in the notes of its row.

### Step 4: Make the first round

Before the first round, copy `design.html` to `design/steps/10-hifi.html`, if that file does not exist. Then the page of step 10 stays. The copy is two folders deeper than `design.html`. In the copy, put `../../` before each relative path in `src`, `srcset` and `url()`, so that it shows its images.

Run the first round with items 1 to 4 of Step 6. If the hero has a stand-in, this is the hero, with its three versions. Then open `design.html` at the section, ask if the visuals look right, and go to Step 5 when the student says yes. Do not start the next round yet.

### Step 5: Ask: one by one, or bulk

The visuals of the first round are now the example for all other visuals. Ask:

> The look of your visuals is set. How do you want to do the other <n> rounds?
> 1. **One by one (recommended).** You see each section before the next one starts. You have more control over the final result. It is slower.
> 2. **Bulk.** I start a designer for each round at the same time. All the visuals are ready fast, but you see them only at the end. Thus you will make more changes at the end.

If the student does not know, use one by one.

### Step 6: Make the other rounds

**One by one:** do items 2 to 5 below for each round, in page order.

**Bulk:**

1. Run the make task of each open round at the same time, each in its own subagent (item 2 below). All of them write `design.html` and `visuals.md`. Thus tell each designer that this is a bulk run: change only the markup of its section, the CSS block of its section and its own rows in `visuals.md`, with small edits, and read the file again right before each edit. Never rewrite the full file, and never change the `Visuals` block. If the kit needs a change, write it in the report.
2. When all the designers are done, run `check_design.py` (item 4 below). If a section still has stand-ins, or its visuals are gone, run its make task again, alone.
3. Tell the student about each section in one line, in page order. Give the kit changes that the designers asked for. Then go to Step 7.

If your tool cannot run subagents, use one by one.

For each round:

1. **Hero only: explore.** If the hero has a stand-in, run `lp-make-visual` with `explore <page> hero`. Open the exploration file for the student. Give each of the three versions in one line, in plain words, and the recommendation of the designer. Then ask:
   > Which one do you want for your hero? You can mix them, for example "B, with the colors of C". Rough notes are fine.

   Then run `lp-make-visual` with `add <page> hero <the pick and the notes, word for word>`.
2. **Other sections: make.** Run `lp-make-visual` with `make <page> <section>`. The designer does not see this conversation. Thus, add each note of the student about these visuals, word for word.
3. **Show.** Open `design.html` at the section (`design.html#<id>`). Give each new visual in one line. Then run the make task of the next round immediately. When it is ready, ask in one message:
   > The visuals of <section> are on your page now. Do they look right? Rough notes are fine. I already started <next section>.
4. **Check.** Run `check_design.py`. The stand-ins of the section must not be in its list. If a color is not in `brand.md`, run a change round with that result.
5. **Change.** If the student has notes about a visual on the page, run `lp-make-visual` with `change <page> <section> <the notes, word for word>`. If the designer says that it is a copy, layout or brand change, do what the CRITICAL rules say.

If the student says "do the rest for me", run the rounds without a question. Still do one round at a time, and open each section on the page. The student can change each visual later.

If your tool cannot run `lp-make-visual` as a subagent, it runs in this conversation. Then start a new conversation after approximately each 3 rounds. `visuals.md` keeps the state.

### Step 7: Look at the full page

After the last round:

1. Run `check_design.py`. It must show "Nothing to fix" and no stand-ins.
2. Open `design.html` and ask:
   > Here is your page with all its visuals. Scroll through it as your customer does. Then make the browser window narrow, as a phone. Do the visuals look like one set? Tell me which one looks wrong. Rough notes are fine.
3. For each note, run a change round. Do this until the student says yes.

### Step 8: Point to the next step

> Saved. Your page has all its visuals now, in `landing/pages/<name>/design.html`.
>
> Next: run `/lp-polish`, step 12, polish. We make the page read as one design, add scroll and load effects, and make it work well on phones.

**Do not start the polish.**

## Examples

**Student:** "/lp-visuals" for Tidy, after lp-hifi.
**Result:** `check_design.py` lists 8 stand-ins in 4 sections. The plan has 2 animated visuals: the invoice row that changes from Overdue to Paid, and the three reminders on day 1, 7 and 14. The student agrees. In round 1, the designer draws three versions of the inbox in the hero. The student picks B, "with a shorter subject line". That is a note about the visual, not about the page copy, so the designer applies it. The agent asks one by one or bulk. The student picks one by one. The Problem round draws the calendar, the half-deleted draft and the sent folder. On a phone, each one shows only its key detail in the narrow strip.

**Student:** "/lp-visuals" for HeadshotPro, where the hero already has a real photo.
**Result:** the hero has no stand-in, so there is no explore round. 3 visuals in 1 round (How it works): the selfie upload, the backdrop picker and the results grid. All three are animated, because each step is an action: the selfies go up, two tiles get a tick, three headshots get a star. The student asks for "the backdrop tiles bigger". One change round.

**Student:** "/lp-visuals" for Tidy. After the hero visual, the student picks bulk.
**Result:** starts 3 make subagents at the same time, one for each other round. Each one changes only its own section. `check_design.py` shows no stand-ins. In Step 7, the student says the calendar looks heavier than the other visuals. One change round fixes it.

**Student:** "/lp-visuals" for Tidy, with a screenshot in the plan.
**Result:** the plan has 1 screenshot: the invoice list in Solution. `landing/proof/screenshots/` does not have it. The student says "take it", opens the browser and signs in to a test account with demo invoices. The agent opens the invoice list, sorts it by due date, and takes the screenshot at the size of the frame, at 2x. It saves `landing/proof/screenshots/invoice-list.png`. The designer puts it in the window frame of the kit, cropped to the three overdue rows.

**Student:** "/lp-visuals", and the student says "use a different headline in Problem".
**Result:** "That is a copy change, so it is not part of step 11. Run lp-prototype for the new headline, then a change round of lp-hifi. Then we continue here."

## Files

| Reads | Writes |
|---|---|
| `landing/pages/<name>/design.html`, `design/visuals.md` | `design/visuals.md`. Through lp-make-visual: `design.html`, `design/explore/`. |
