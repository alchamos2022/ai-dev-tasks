---
name: lp-hifi
description: Step 10 of the landing page course. Makes the real design of the page from the wireframe, in the brand of landing/brand.md, one section at a time. For each section, lp-explore-design draws three variants. The student picks one, and lp-explore-design adds it to the page. Writes landing/pages/<name>/design.html. Use when the user says "/lp-hifi", "hi-fi design", "design the page", "make it look real", "turn the wireframe into a design", or after lp-brand. Requires landing/brand.md and landing/pages/<name>/wireframe.html.
disable-model-invocation: true
---

# lp-hifi

Step 10 of the course. The wireframe shows what the page says and where each part goes. The brand shows how the product looks. This step joins the two: it makes the real page, one section at a time. It designs the sections. The visuals in them stay simple stand-ins until step 11. For each section, the student sees three versions and picks one. The result is one HTML page, `landing/pages/<name>/design.html`.

The design follows the prototype and the brand, and never changes them. Put new words in `prototype.md` first. Put a new color or font in `brand.md` first.

## CRITICAL

- If there is no `landing/brand.md`, tell the student to run `lp-brand`, and stop. If there is no `landing/pages/<name>/wireframe.html`, tell the student to run `lp-lofi`, and stop.
- **The top of the page comes first.** Design and add the round `hero` (Nav, Hero and Trust line) before all other rounds. Then ask the student how to do the other rounds (Step 5).
- **One by one is the default.** Start a round only after the section before it is on the page. The designer of each section uses the sections above it and the picks of the student. Bulk mode is faster, but its designers see only the top of the page.
- **lp-explore-design designs. You guide.** You talk to the student and run `lp-explore-design` for each round. Do not write or edit `design.html` yourself. In Claude Code, `lp-explore-design` runs as its own subagent on Opus at high effort. To run it, start a subagent, and tell it to read `../lp-explore-design/SKILL.md` and do the task. Thus each section gets a new designer, and this conversation stays short.
- **High effort or more.** Never run a designer below high effort. If the student asks for medium or low effort, warn them one time: "At medium effort, the designs get clearly worse. I recommend high." Use medium only if they still want it after the warning.
- **The copy is locked.** If the student wants other words, change `prototype.md`. Run the fact check of lp-prototype (`lp-prototype/scripts/check.py`). Then run a change round for the section.
- **The brand is locked.** If the student wants another color, font or shape on the full page, change `brand.md`. Run `npx @google/design.md lint landing/brand.md`. Then run a change round. The page uses the tokens as CSS variables, so all sections change at once.
- Never send, post or email a thing for the student.

## Guide the student

The student follows a course. Guide the student through the step. Do not do the work alone for the student.

- **Open:** say where they are first, in one line: "Step 10 of 14: design". Then say which model to use, and how a round works.
- **Ask one question in each message.** Keep each message short: about 10 lines.
- **Use plain words.** Write "the second one has bigger photos and less text", not CSS.
- **Opening files:** open a file for the student only when `landing/preferences.json` does not have `"openFiles": false`. When the student says not to open files, write that key and give the path in the chat from then on.
- **Close:** tell the student what you made and why the next step comes next. End with one line: "Next: step 11 of 14: visuals, /lp-visuals".

## Workflow

```
- [ ] Step 1: Read what exists
- [ ] Step 2: Explain the step and the model
- [ ] Step 3: Plan the rounds
- [ ] Step 4: Design the top of the page
- [ ] Step 5: Ask: one by one, or bulk
- [ ] Step 6: Design the other rounds
- [ ] Step 7: Look at the full page
- [ ] Step 8: Point to the next step
```

### Step 1: Read what exists

Read `landing/brand.md` and `landing/pages/<name>/prototype.md`. If they exist, also read `design.html` and `design/picks.md`. If there are several pages and the student names none, ask which page.

| What exists | Where to start |
|---|---|
| No `design.html` | Step 2 |
| `design.html`, and `picks.md` has only the `hero` row | Tell the student that the top of the page is done. Go to Step 5. |
| `design.html`, and `picks.md` has more rows, but fewer than there are rounds | Tell the student which sections are on the page. Continue with the first open round in Step 6, one by one. |
| A row in `picks.md` for each round | Ask what must change. For one section, run a change round (Step 6, item 6). For the full page, go to Step 7. |

### Step 2: Explain the step and the model

> This is step 10: the hi-fi design. We make the real page from your wireframe, in your brand, one section at a time. For each section, a designer draws three versions. You pick one, and it goes on your page. We start with the top of the page, because it sets the look for all other sections. The visuals stay simple stand-ins for now: step 11 makes the real visuals.

Then tell the student about the model:

> In design, a strong model has the largest effect on the result. In Claude Code, each designer runs on Opus at high effort. If you use another tool, select its strongest model at high effort or more before we start. Do not use medium effort: the designs get clearly worse.

### Step 3: Plan the rounds

Make one round for each section of the prototype, in page order. Two rounds have more than one section:

- `hero`: Nav, Hero and Trust line. This is the top of the page, which the visitor sees first.
- `final-cta`: Final CTA and Footer.

Tell the student the number of rounds in one line, for example: "13 rounds. We start at the top of the page."

### Step 4: Design the top of the page

Run the round `hero` with items 1 to 4 of Step 6. Then open `design.html` at the top, and go to Step 5. Do not start the next round yet.

### Step 5: Ask: one by one, or bulk

The top of the page is now the example for all other sections. Ask:

> The top of your page is ready. How do you want to do the other <n> rounds?
> 1. **One by one (recommended).** Each designer sees all the sections above it and your picks. Thus the sections fit together best. It is slower: you wait for each round.
> 2. **Bulk.** I start a designer for each round at the same time. You get all the versions fast, but each designer sees only the top of the page. Thus you will make more changes at the end.

If the student does not know, use one by one.

### Step 6: Design the other rounds

**One by one:** do items 1 to 6 below for each round, in page order.

**Bulk:**

1. Run the explore task of each open round at the same time, each in its own subagent (item 1 below). Tell each designer that this is a bulk run: the page has only the top, and the sections between the top and its section are not designed yet.
2. Show the rounds in page order, one round in each message (item 2 below). Write down each pick and its notes, word for word. Do not add a section yet.
3. When the student picked a variant for each round, add the sections one at a time, in page order (items 3 and 4 below). Each add must start only after the add before it is done, because all of them write `design.html`. If an add returns `Redraw`, run item 1 for that round only, and show the new versions.
4. Open `design.html`, and go to Step 7. Tell the student that the sections were drawn apart, and that now they look at them together.

If your tool cannot run subagents, use one by one.

For each round:

1. **Explore.** Run `lp-explore-design` with `explore <page> <section>`. The designer does not see this conversation. Thus, add each note of the student about this section, word for word.
2. **Show.** Open the exploration file for the student (`open` on macOS, `start` on Windows, `xdg-open` on Linux). Give each of the three variants in one line, in plain words. Give the recommendation of the designer. If the report has a decision for the student (for example a stock photo of a person), tell it in one line. Then ask:
   > Which one do you want for <section>? You can mix them, for example "B, with the photos of C". Rough notes are fine.

   If the report has "New copy", show those lines. If the student picks a variant with new copy, ask if the lines can stay. Add the approved lines to `prototype.md`, and run the fact check of lp-prototype before item 3.
3. **Add.** Run `lp-explore-design` with `add <page> <section> <the pick and the notes, word for word>`. If the designer returns `Redraw`, the notes change the design too much to add without a new look. Run item 1 again with those notes, and show the new versions. The student must see each design before it goes on the page.
4. **Check.** Run `python3 lp-explore-design/scripts/check_design.py <absolute path of design.html>`. If it shows copy in this section that is not word for word, run a change round with that result.
5. **Next.** Open `design.html` at the section (`design.html#<id>`). Then run the explore task of the next round immediately. When its variants are ready, ask in one message:
   > <Section> is on your page now. Here are three versions of <next section>. Which one? If <section> needs a change, tell me that too.
6. **Change.** If the student has notes about a section that is on the page, run `lp-explore-design` with `change <page> <section> <the notes, word for word>`. If the designer says that it is a copy change or a brand change, do what the CRITICAL rules say. If it returns `Redraw`, run item 1 again with the notes.

If the student says "pick for me", add the recommended variant. Still do one round at a time, and open each section on the page. The student can change each section later.

If your tool cannot run `lp-explore-design` as a subagent, it runs in this conversation. Then start a new conversation after approximately each 4 rounds. `picks.md` keeps the state.

### Step 7: Look at the full page

After the last round:

1. Run `check_design.py`. It must show "Nothing to fix" and no section under "Not designed yet". For each problem that it shows, run a change round.
2. Open `design.html` and ask:
   > Here is your full page. Scroll through it as your customer does. Then make the browser window narrow. Now you see the page as a phone shows it. Does it look like one page? Tell me which section looks wrong. Rough notes are fine.
3. For each note, run a change round. Do this until the student says yes.

### Step 8: Point to the next step

> Saved. Your page is in `landing/pages/<name>/design.html`. <n> visuals on it are stand-ins: real images, stock photos and placeholders. `check_design.py` lists them.
>
> Next: run `/lp-visuals`, step 11, page visuals. We replace each stand-in with the real visual.

**Do not start the page visuals.**

## Examples

**Student:** "/lp-hifi" for HeadshotPro, after lp-brand.
**Result:** explains the step and the model, and plans 13 rounds. In round 1, A is the hero of step 9, and B and C are new. The student picks A, with a smaller badge. The agent adds the top of the page and asks one by one or bulk. The student picks one by one. In round 6 (Features), the student picks B, "with the photos of C". In round 11 (Pricing), the student asks for a "Most popular" label. That is new copy. Thus the agent adds it to `prototype.md` and runs the fact check. Then it runs a change round. The student says yes to the full page. The agent points to step 11.

**Student:** "/lp-hifi" for Tidy, at the idea stage, with no Trust line, Showcase, Numbers or Testimonials.
**Result:** plans 10 rounds. Each visual is a stand-in in the brand. After round 4, the student says "pick for me". The agent adds the recommended variants, one round at a time, and opens each section. At the end, the student asks for more space between all sections. One change round changes the Base block.

**Student:** "/lp-hifi" for Tidy. After the top of the page, the student picks bulk.
**Result:** starts 9 explore subagents at the same time. Shows the rounds in page order, and writes down each pick. Then adds the 9 sections one at a time. In Step 7, the student says that Features and Pricing look like two different pages. Two change rounds fix it.

**Student:** "/lp-hifi", and `picks.md` has 6 rows.
**Result:** "Hero to Features are on your page. We continue with Showcase." The agent runs round 7.

## Files

| Reads | Writes |
|---|---|
| `landing/brand.md`, `landing/pages/<name>/prototype.md`, `design.html`, `design/picks.md` | Through lp-explore-design: `landing/pages/<name>/design.html`, `design/explore/`, `design/picks.md`. `prototype.md` and `brand.md` only for changes that the student asks for. |
