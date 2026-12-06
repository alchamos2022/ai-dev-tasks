---
name: lp-prototype-product
description: Writer of step 7 of the landing page course, for the product-led page. lp-prototype runs it after the student picks the product-led opening. Writes the real copy of a page that opens with what the product is, shows how it works, and then shows the product in numbered chapters (headlines, body, CTAs, which real screen each visual shows). Uses the features from features.md, the pillars and voice of the brand story, the words of the customer from the ICP, the primary keyword from the SEO brief and the screens from the proof library. Writes landing/pages/<name>/prototype.md. Do not run it on a story-led page: that is lp-prototype-story.
user-invocable: false
---

# lp-prototype-product

The writer of step 7 for the **product-led** page. `lp-prototype` already read the material, confirmed the strategy, wrote the two openings and wrote the pick to `brief.md` as **Lead: product-led**. This skill writes the page. It runs in the same conversation, right after the pick, and talks to the same student.

A product-led page is a tour of the product for a visitor who knows the problem already and compares a few products. [references/copywriting.md](references/copywriting.md) is the brief for the copy: who reads it, what the page has to do, and what makes it good. [references/structure-product.md](references/structure-product.md) is the list of sections.

You are the copywriter. The skill fixes the facts and the sections. The words are yours: write a page that sounds like one person wrote it about this one product.

## What is fixed, and why

These few things are not open, because each one protects the student or a later step.

- **The lead.** Read the **Lead** line of `landing/pages/<name>/brief.md`. If it says story-led, stop and say: "This page is story-led. Run `lp-prototype`, which continues with the story writer." If there is no Lead line, send the student to `lp-prototype`.
- **The inputs.** If there is no `landing/product.md`, no `brief.md` with a Goal, or no `features.md`: stop, and name the step that makes it (`lp-new-product`, `lp-new-page` and `lp-offer`). If there is no `story.md`, `seo-brief.md` or `proof/proof.md`, recommend the missing step (`lp-story`, `lp-seo`, `lp-proof`). If the student continues, write without the file and say so in **Based on**.
- **Each fact has a source.** Each number, feature, plan, limit, price and guarantee is in `product.md`, `features.md`, `proof.md` or the page brief, as written there. The student publishes this page under their own name, and a wrong claim is their problem, not yours. When the files disagree, `product.md`, `features.md` and the brief win over `icp.md` and `competitors.md`, which can be older than the offer. If the student gives a new fact, add it to the right file first. If a fact is missing, write `<!-- TODO: needs <fact> -->`.
- **Quotes and logos come from `proof.md`,** word for word, and only when marked **OK to use**. An invented or adjusted quote is a false testimonial.
- **No competitor is named.** The Comparison speaks about other products by type ("paper cards", "tap cards"). A named competitor is a legal risk for the student and free attention for the competitor.
- **Every visual is the real product:** a real screen from `proof.md`, with its file. This visitor came to see the product, and the design step builds from these files. If there is no screen, write a TODO that says which screen is needed.
- **Committed copy stays.** The button text of the brief, and each line that the student picked or wrote, word for word. The picked opening is inspiration, not locked copy.
- **The sections are those of [references/structure-product.md](references/structure-product.md),** in that order, with their numbers and one `<!-- Layout: <name> -->` comment each. The wireframe and the design steps find them that way. The page has no Problem section and no Solution section. The only extra sections are those on the **Added sections** line of the brief, written as the end of that file says.
- Do not start the wireframe.

## Guide the student

The student follows a course. Guide the student through the step. Do not do the work alone for the student.

- **Ask, one question at a time.** The student picks the chapters and their order, the hero headline and the hero screen. Show your recommendation first, then ask.
- **Keep each message short.** About 10 lines.
- **Talk like a person.** Tell the student what you did and what they must decide. Never show rule names or checks.
- **Close:** tell the student what you made and why the next step comes next. End with one line: "Next: step 8 of 14: wireframe, /lp-lofi".
- Never send, post or email a thing for the student.

## Workflow

```
- [ ] Step 1: Read what exists
- [ ] Step 2: Plan the page with the student, one question at a time
- [ ] Step 3: Write the copy
- [ ] Step 4: Save the draft
- [ ] Step 5: Check the facts, then get a second reader
- [ ] Step 6: Read it together and adjust
- [ ] Step 7: Point to the next step
```

### Step 1: Read what exists

Read the `brief.md` of the page, `landing/product.md`, `landing/features.md`, `landing/story.md`, `landing/research/icp.md`, `landing/seo-brief.md`, `landing/proof/proof.md`, `landing/competitors.md`, and the picked opening `landing/pages/<name>/openings/product.md`. Do not read `current.md`: the research is the source, not the live page. If `lp-prototype` ran in this conversation, the material is already pinned: do not read it again.

| What exists | Where to start |
|---|---|
| No `prototype.md` | Step 2 |
| `prototype.md` with **Status: draft** | Step 6: ask what the student thinks of the draft. |
| `prototype.md` | Ask what changed: a step 14 test result, new proof, new research or a new offer. Rewrite only the sections that use the changed input. |

Keep these close while you write. They are where a line that only this product can say comes from:
- **The features** of `features.md`: the names, what each one does, the plan, the limits.
- **The pillars and the voice** of `story.md`: which features matter most, and the words to use and to avoid.
- **The screens** of `proof.md`: each screenshot and what it shows.
- **The customer's words:** the phrases under **In their words** in `icp.md`.

### Step 2: Plan the page with the student

Ask one question in each message, and wait for the answer. The strategy (For, Want, Main action, Visitors know, Primary keyword, Lead) is confirmed: do not ask it again.

**2a. The chapters.** Group the live features of `features.md` into chapters, in the order that a customer meets them. The messaging pillars of `story.md` say which features matter most. For each chapter, name the features in it and the screen from `proof.md`, or "no screen yet". Recommend an order and ask: "These are the chapters. Which ones, and in which order?" A feature that is live but unused, or that the student keeps off the page (`features.md` says so), gets no chapter.

**2b. How it works, promises and proof.** Show the steps of How it works with the screen for each, the promises for the promise strip with their sources, and the proof per section. Name each section that the page leaves out, and why, and each added section of the brief with its place. Ask: "Anything here you can't stand behind, or anything missing?"

**2c. The hero.** Show the student three headlines that really differ: the opening's headline, and two that take another angle (a customer's phrase, a detail only this product has, the plainest possible label). On a search page, the primary keyword sits in at least two of them, where a person would say it. Recommend one, and name the hero screen: the screen that the customer uses most, from `proof.md`. Ask the student to pick a headline, or to write their own, and to confirm the screen.

Write the **title tag** (50–60 characters) and the **meta description** (150–160 characters) yourself. Both contain the primary keyword. The student reads them in Step 6.

### Step 3: Write the copy

Read [references/copywriting.md](references/copywriting.md) now, and work the way it describes: options before you commit, and a second try for each line that could sit on the page of any similar product. Read the picked opening once more: its direction and the lines that the student liked go into the page, but write the page new.

Then go through [references/structure-product.md](references/structure-product.md) in order. Each entry says what the section is for and where its content comes from. Answer each question of `seo-brief.md` in the section that covers it, or in the FAQ.

#### The format of a section

The wireframe step reads these labels, so use them as written. A label is a place for a line, not an order to write one: use only the labels that this section needs.

````markdown
## <N>. <Section name from references/structure-product.md>
<!-- Layout: <a name from the Layouts list of the section> -->

**Headline:** "<headline>"
**Subhead:** "<subhead, if it adds something>"
**Body:** "<body copy, or the literal on-screen strings of a utility section>"

**CTA Primary:** `<button text>` → <destination>
**Next to the button:** "<what lowers the risk, if there is something to say>"
**CTA Secondary:** `<link text>` → <destination>

> **Visual:** <what the customer sees, 10 words or fewer> (file: <screenshot from proof.md>)

---
````

- A step of How it works is `### Step 1: <title>`, with its Body and its Visual.
- A chapter of Features is `### 01 · <headline>`, then `**Feature:** <the name from features.md>`, then a **Subhead:** and a **Points:** list if the chapter needs them, and its Visual.
- A promise is `### <promise>`. An FAQ item is `### <Question>`, followed by the answer.
- A Comparison row is `**Row:**`, `**With <product>:**` and `**Without:**`.
- A plan in Pricing is `### <plan>`, then `**Price:**`, a list of what is in it, and the CTA lines if the plan has a button. A note for a plan without a button goes in `**Body:**`.
- The hero checklist is `**Checklist:**` with `- ✓ <item>` lines. A hero proof badge is `> **Badge:** <text>`, under the hero Visual.
- An on-screen string inside a quoted line gets single quotes.
- Nav and Footer have no headline. Put their literal on-screen strings in `Body`.
- `Body` is copy that a person reads. A description of the interface ("A row of logos…") goes in the `> **Visual:**` line.

### Step 4: Save the draft

Save the draft to `landing/pages/<name>/prototype.md`:

```markdown
# Prototype: <page name>

**Status: draft**

Based on: <files read, and what's missing>

- **Title tag:** <50–60 characters, contains the primary keyword>
- **Meta description:** <150–160 characters, contains the primary keyword>
- **URL:** /<slug>

## Page strategy

<the strategy lines of brief.md: For, Want, Main action, Visitors know, Primary keyword>
- **Lead:** product-led

The **Primary keyword** line holds only the keyword: the fact check reads the whole line.

## Page plan

- **Chapters:** <01 <feature(s)> → <screen or TODO>; 02 …>
- **Promises:** <each, with its source>
- **Left out:** <section>: <reason>
- **Added:** <section of the **Added sections** line of the brief>, after <section>
```

Then the sections, numbered as in `structure-product.md` (there is no 4 and no 5).

### Step 5: Check the facts, then get a second reader

Run the fact check of lp-prototype:

```
python3 ../lp-prototype/scripts/check.py <absolute path to landing/pages/<name>/prototype.md>
```

It checks what a script can check: missing or extra sections, numbers and quotes without a source, named competitors, a button that is not the text of the brief, the primary keyword missing from the title tag, the meta description or the copy, wrong layout names, placeholders and em dashes. Then it lists the open TODOs, which you give to the student. Fix each real finding. It gives no score.

Then read the full page once, top to bottom, as the buyer with three tabs open. Rewrite each line that you would not say out loud. Look at the headlines as a set: if they all have one shape, change some. Cut a line that repeats another section.

Then get a second reader. You wrote the copy, so you do not see its habits. Start a subagent on Opus at high effort. Tell it to read `../lp-voice/SKILL.md` and do the task: the absolute path of `prototype.md`, `Lead: product`, `Only: all`, and under `Locked:` the lines that the student picked or wrote, word for word. It changes the file in place. If a new line lost a fact, put it back. Run the fact check again. The student reads the page only after this pass.

Tell the student, in plain words:
1. Where the draft is: the path of the saved file.
2. **What you must decide:** each choice that only the student can make, as a question.
3. **What is missing:** each open `<!-- TODO -->`, with the screen or fact the student must get to close it.

### Step 6: Read it together and adjust

> Read it as a buyer who compares a few products, from top to bottom. Is anything unclear about what the product does? Does anything promise more than it does? Does any line sound like it could be on anyone's page? Rough notes are fine.

Tell the student which parts most need a second look: the hero, the chapter order and the open TODOs. Tell them that they can change the layout of a section, and show the options from its **Layouts** list. If the layout changes, rewrite the body to fit it.

For each item of feedback, change the sections that it touches. Then run `lp-voice` on the lines that you changed (`Only:` those lines). A line that the student wrote goes under `Locked:`, so it stays. Then run the fact check again. If a change breaks one of the fixed things (a number without a source, a named competitor, a problem section), give the reason in one line and offer an alternative. Do this until the student says that the copy is correct. Then remove **Status: draft**.

### Step 7: Point to the next step

> Saved. Your page copy is in `landing/pages/<name>/prototype.md`. From now on, this file is the page.
>
> Next: run `/lp-lofi`, step 8, the lo-fi wireframe. It puts this copy on a black-and-white page, with placeholders for the screens. If the layout is wrong, we change the prototype and make the wireframe again.

Do not start the wireframe.

## Files

| Reads | Writes |
|---|---|
| `landing/pages/<name>/brief.md` (the **Lead** line), `landing/pages/<name>/openings/product.md`, `landing/product.md`, `landing/features.md`, `landing/story.md`, `landing/research/icp.md`, `landing/seo-brief.md`, `landing/proof/proof.md`, `landing/competitors.md`, `references/copywriting.md`, `references/structure-product.md` | `landing/pages/<name>/prototype.md`; a new fact from the student in `product.md`, `features.md` or `proof.md` |
