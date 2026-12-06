---
name: lp-prototype
description: Step 7 of the landing page course. Picks the lead of the page and then writes its copy. First confirms the page strategy, then has two writers write two openings at the same time, story-led (a hero and the problem of the customer) and product-led (a hero that says what it is, and how it works). The student reads both as text and picks one. The pick is saved to the page brief. A quick look at similar pages then shows if this kind of product needs a section that the course does not have (a course: its outline and its author). Then this skill continues, in the same conversation, with the writer of that lead (lp-prototype-story or lp-prototype-product), which writes landing/pages/<name>/prototype.md. Use when the user says "/lp-prototype", "write the copy", "fill in the copy", "draft the prototype", "textual prototype", "page structure", "which sections", or after lp-seo. The wireframe is the next step.
disable-model-invocation: true
---

# lp-prototype

Step 7 of the course. Steps 1–6 collected what the page must say. This step writes the words into the fixed sections of the course. Step 8 puts them in a layout.

A page has one of two leads, and the student picks it here, from two real openings:

- **Story-led:** the page opens with the problem of the customer, then the solution, then the plan. For visitors who feel the problem first (ads, social), or a product that does one thing. Written by [`lp-prototype-story`](../lp-prototype-story/SKILL.md).
- **Product-led:** the page opens with what the product is and for whom, then shows how it works, then the product in chapters. For visitors who know the solution already (a search for the category, referrals) and a product with several features and real screens. Written by [`lp-prototype-product`](../lp-prototype-product/SKILL.md).

The two openings are inspiration for the pick. They are not the copy of the page. After the pick, this skill continues with the writer of that lead, in this conversation. The student types one command.

## CRITICAL

- If there is no `landing/product.md`, stop. Say: "No product set up yet. Run `lp-new-product` first."
- **The page must have a `brief.md` with a Goal.** If it has none, send the student to `lp-new-page` and `lp-offer`, and stop.
- If there is no `story.md`, `seo-brief.md` or `proof/proof.md`, recommend the missing step (`lp-story`, `lp-seo`, `lp-proof`). If the student continues, go on without the file and say so.
- **The student picks the lead.** Recommend one, with the reason. Never pick for the student, and never skip the openings because the brief makes the pick look obvious.
- **The openings are text.** Two markdown files in `landing/pages/<name>/openings/`, in the format of the prototype, opened in the student's editor. Never paste their copy into the chat, and never make them a web page.
- **The pick locks the lead, not the lines.** Write the lead to `brief.md`. The writer skill writes every section new.
- **Continue with the writer in this conversation.** The student does not type a second command.

## Guide the student

The student follows a course. Guide the student through the step. Do not do the work alone for the student.

- **Open:** say where they are first, in one line: "Step 7 of 14: copy". Then say why the copy comes before the wireframe.
- **Opening files:** open a file for the student only when `landing/preferences.json` does not have `"openFiles": false`. When the student says not to open files, write that key and give the path in the chat from then on.
- **Ask, one question at a time.** Show your recommendation first, then ask.
- **Keep each message short.** About 10 lines.
- **Talk like a person.** Tell the student what you did and what they must decide. Never show rule names or checks.

## Workflow

```
- [ ] Step 1: Read what exists and pin the material
- [ ] Step 2: Explain the step
- [ ] Step 3: Confirm the strategy
- [ ] Step 4: Two openings
- [ ] Step 5: The pick
- [ ] Step 6: Sections that similar pages have
- [ ] Step 7: Continue with the writer
```

### Step 1: Read what exists and pin the material

Read the `brief.md` of the page. Then read `landing/product.md`, `landing/features.md`, `landing/story.md`, `landing/research/icp.md`, `landing/seo-brief.md`, `landing/proof/proof.md` and `landing/competitors.md`. Do not read `current.md`: the research is the source, not the live page. If there are many pages and the student did not name one, ask which page.

| What exists | Where to start |
|---|---|
| No **Lead** line in `brief.md` | Step 2 |
| **Lead** line in `brief.md`, no `prototype.md` | The pick is made: say which lead the page has. Step 6 if the brief has no **Added sections** line, else Step 7. |
| **Lead** line and `prototype.md` | Step 6 if the brief has no **Added sections** line (the writer then adds the picked sections to the page). Else Step 7: the writer asks what changed. If the student wants to change the lead, start at Step 3. |

Pin these, so that the writer skill does not read them again:
- **The customer's words:** 5–8 phrases that customers really used, from **In their words** in `icp.md`.
- **The features:** from `features.md`: the names, what each one does, the plan and the limits.
- **The proof:** from `proof.md`: the claims with their status, the quotes marked **OK to use**, the numbers with their dates, the risk reversal, the logos and the screenshots.

### Step 2: Explain the step

> This is step 7: the textual prototype. Every page in this course has the same sections: a hero, proof, the product, pricing, questions, a last call. Now we write the real words: every headline, every line of body copy and every button, plus what each visual shows. We build it from your research, so the page speaks in your customers' words and only claims what you can prove. From now on, this file is the page. The wireframe and the design follow it.
>
> There are two ways to open the page. The story way starts with the problem of your customer, then the solution, then the plan. The product way starts with what the product is, shows how it works, and then shows the product chapter by chapter. Two writers now write both openings: a hero and the section after it. You read both and pick the one that fits your visitors. Then we write the whole page that way.

### Step 3: Confirm the strategy

The earlier steps decided it. Show it short and ask only if something changed:

1. **For:** the **For** line of the brief, and the Character of the story
2. **Want:** the **Wants** of the story
3. **Main action:** the button text and the destination from the brief, and the secondary link if there is one
4. **Visitors know:** from the brief. If it is missing, get it from the traffic source (ads, social: problem-aware; search: solution-aware; warm list: product-aware) and add it to `brief.md`.
5. **Primary keyword:** from `seo-brief.md`. A page without search traffic has none.

### Step 4: Two openings

Start two writers at the same time, one for each lead. In Claude Code, each writer is a subagent on Opus at high effort. Tell each one to read `references/opening.md` and do the task: the lead (`story` or `product`), the absolute path of `landing/`, the page name, and the five lines of Step 3. If your tool cannot run subagents, write both openings yourself from `references/opening.md`, the product one first.

The story writer writes the Hero and the Problem. The product writer writes the Hero and How it works. Each saves one text file.

When both are ready, open the two files for the student in their editor: `landing/pages/<name>/openings/story.md` and `openings/product.md`. In the chat, give each opening in one line: its headline, and what the section after it does. Never paste the copy into the chat. Then recommend one, with the reason: product-led fits when the visitors know the solution already (a search for the category, referrals) and the product has several features with real screens; story-led fits when the visitors feel the problem first (ads, social), or when the product does one thing. Ask:

> Which opening fits your visitors? Rough notes are fine, for example "the product one, but keep the junk drawer line somewhere".

### Step 5: The pick

Write the pick to the Goal part of `landing/pages/<name>/brief.md`:

```
- **Lead:** story-led | product-led (picked <date> from the two openings)
```

Keep both files in `landing/pages/<name>/openings/`: a test in step 14 can start from the other one. The notes of the student go to the writer in Step 7, word for word.

### Step 6: Sections that similar pages have

The sections of the course fit most products. Some kinds of product need one more: a course page has an outline of the course and a part about the author, and an event page has the schedule and the speakers. A quick look at similar pages finds it. Keep it quick: this is not new competitor research.

1. Take 3 to 5 landing pages that sell the same kind of thing to the same kind of customer: first the ones in `competitors.md`, then a search for well-known ones. In Claude Code, one subagent on Sonnet reads them and returns only the list of sections of each page, from top to bottom.
2. Compare the lists with the sections of the picked lead (`../lp-prototype-story/references/structure.md` or `../lp-prototype-product/references/structure-product.md`). A candidate is a section that most of the pages have, and that the structure does not have under another name. Often there is none, and that is a good result.
3. Show the candidates to the student, 3 at most, each in one line: what it is, how many of the pages have it, and after which section it goes. Recommend, then ask: "Do you want these on your page?"
4. Write the answer to the Goal part of `brief.md`:

```
- **Added sections:** Course outline (after Features: the modules and their lessons), About the author (after Testimonials: who teaches it, and why them)
```

If the page needs none, or no page loads, write `none (checked <date>)`. The writer writes each added section as the end of its structure file says.

### Step 7: Continue with the writer

Say in one line which writer takes over and what it will ask first. Then invoke the skill of the lead in this conversation: `lp-prototype-story` or `lp-prototype-product` (the Skill tool). If your tool cannot invoke a skill, read `../lp-prototype-<lead>/SKILL.md` and follow it from its Step 1. Give it the notes of the student on the openings. The writer plans the page with the student, writes the copy, checks it and points to step 8.

**Do NOT write the page yourself, and do NOT start the wireframe.**

## Examples

**Student:** "/lp-prototype" for a homepage with search traffic for the category, a product with 9 live features and screens.
**Result:** reads the brief and the research files, and pins the customer's words, the features and the proof. Explains the step. Confirms the strategy. Two writers write the openings. The story one opens with "Post next week's schedule in 10 minutes" and the Sunday night on a printout. The product one opens with "Shift scheduling app for restaurants" and three steps with real screens. The agent opens both files, gives each in one line, and recommends product-led: the visitors search for the category, and the screens carry the argument. The student picks product-led. The agent writes the Lead to the brief and continues with `lp-prototype-product`, which asks about the chapters first.

**Student:** "/lp-prototype" for an ad page to realtors, with the offer "first year of Pro at half price".
**Result:** the same two openings. There is no SEO brief, so neither headline has a keyword. The agent recommends story-led: the visitors come from an ad about a pain, and the page has one offer. The student picks story-led. The Lead goes to the brief, and `lp-prototype-story` takes over and asks about the pains first.

**Student:** "/lp-prototype" for the page of a video course. The student picks story-led.
**Result:** after the pick, the agent looks at four course pages. All four have an outline of the course, and three have a part about the teacher. The structure has neither. The student wants both. The agent writes the **Added sections** line to the brief, and `lp-prototype-story` takes over.

**Student:** "/lp-prototype" on a page whose brief already has **Lead: product-led** and a finished `prototype.md`.
**Result:** "This page is product-led, and the copy exists. What changed?" and continues with `lp-prototype-product`, which rewrites only the sections that the change touches.

**Student:** "/lp-prototype write the copy for my new page" for a page without a brief.
**Result:** "The copy needs the page's goal and offer first, and this page has no brief yet. Run `lp-new-page`, then `lp-offer`, and come back."

## Files

| Reads | Writes |
|---|---|
| `landing/pages/<name>/brief.md`, `landing/product.md`, `landing/features.md`, `landing/story.md`, `landing/research/icp.md`, `landing/seo-brief.md`, `landing/proof/proof.md`, `landing/competitors.md`, `references/opening.md`, the structure file of the picked lead, 3 to 5 similar landing pages | `landing/pages/<name>/openings/story.md` and `openings/product.md` (through the writers); the **Lead** line, the **Added sections** line, and the **Visitors know** line if it was missing, in `landing/pages/<name>/brief.md` |

`scripts/check.py` is the fact check of both writers. It reads the **Lead** line of the prototype and checks the page against the structure of its lead.
