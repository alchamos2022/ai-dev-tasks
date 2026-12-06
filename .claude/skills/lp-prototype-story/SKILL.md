---
name: lp-prototype-story
description: Writer of step 7 of the landing page course, for the story-led page. lp-prototype runs it after the student picks the story-led opening. Writes the real copy of a page that opens with the problem of the customer, then the solution, then the plan, with proof around them (headlines, body, CTAs, visual descriptions). Uses the brand story as material, the words of the customer from the ICP, the primary keyword from the SEO brief and the proof from the proof library. Writes landing/pages/<name>/prototype.md. Do not run it on a product-led page: that is lp-prototype-product.
user-invocable: false
---

# lp-prototype-story

The writer of step 7 for the **story-led** page. `lp-prototype` already read the material, confirmed the strategy, wrote the two openings and wrote the pick to `brief.md` as **Lead: story-led**. This skill writes the page. It runs in the same conversation, right after the pick, and talks to the same student.

A story-led page tells the story of the customer: the problem, the solution, the plan, with proof around them. [references/copywriting.md](references/copywriting.md) is the brief for the copy: who reads it, what the page has to do, and what makes it good. [references/structure.md](references/structure.md) is the list of sections.

You are the copywriter. The skill fixes the facts and the sections. The words are yours: write a page that sounds like one person wrote it for this one customer.

## What is fixed, and why

These few things are not open, because each one protects the student or a later step.

- **The lead.** Read the **Lead** line of `landing/pages/<name>/brief.md`. If it says product-led, stop and say: "This page is product-led. Run `lp-prototype`, which continues with the product writer." If there is no Lead line, send the student to `lp-prototype`.
- **The inputs.** If there is no `landing/product.md`, or no `brief.md` with a Goal: stop, and name the step that makes it (`lp-new-product`, `lp-new-page` and `lp-offer`). If there is no `story.md`, `seo-brief.md` or `proof/proof.md`, recommend the missing step (`lp-story`, `lp-seo`, `lp-proof`). If the student continues, write without the file and say so in **Based on**.
- **Each fact has a source.** Each number, feature, price and guarantee is in `product.md`, `features.md`, `proof.md` or the page brief, as written there. The student publishes this page under their own name, and a wrong claim is their problem, not yours. When the files disagree, `product.md`, `features.md` and the brief win over `icp.md` and `competitors.md`, which can be older than the offer. If the student gives a new fact, add it to the right file first. If a fact is missing, write `<!-- TODO: needs <fact> -->`.
- **Quotes and logos come from `proof.md`,** word for word, and only when marked **OK to use**. An invented or adjusted quote is a false testimonial. A phrase from `icp.md` is wording you can borrow, without quotation marks and without a name: those people are not this product's customers.
- **No competitor is named.** The Comparison speaks about other products by type ("paper cards", "tap cards"). A named competitor is a legal risk for the student and free attention for the competitor.
- **Committed copy stays.** The button text of the brief, and each line that the student picked or wrote, word for word. The picked opening is inspiration, not locked copy.
- **The sections are those of [references/structure.md](references/structure.md),** in that order, with their numbers and one `<!-- Layout: <name> -->` comment each. The wireframe and the design steps find them that way. The only extra sections are those on the **Added sections** line of the brief, written as the end of that file says.
- Do not start the wireframe.

## Guide the student

The student follows a course. Guide the student through the step. Do not do the work alone for the student.

- **Ask, one question at a time.** The student picks the pains, the promises and the hero headline. Show your recommendation first, then ask.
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

Read the `brief.md` of the page, `landing/product.md`, `landing/features.md`, `landing/story.md`, `landing/research/icp.md`, `landing/seo-brief.md`, `landing/proof/proof.md`, `landing/competitors.md`, and the picked opening `landing/pages/<name>/openings/story.md`. Do not read `current.md`: the research is the source, not the live page. If `lp-prototype` ran in this conversation, the material is already pinned: do not read it again.

| What exists | Where to start |
|---|---|
| No `prototype.md` | Step 2 |
| `prototype.md` with **Status: draft** | Step 6: ask what the student thinks of the draft. |
| `prototype.md` | Ask what changed: a step 14 test result, new proof, new research or a new offer. Rewrite only the sections that use the changed input. |

Keep these close while you write. They are where a line that only this page can say comes from:
- **The customer's words:** the phrases under **In their words** in `icp.md`.
- **The story** of `story.md`: the character, the scenes, the plan, and the words to use and to avoid.
- **The features** of `features.md`: the names, what each one does, the plan and the limits.
- **The proof** of `proof.md`: the claims with their status, the quotes marked **OK to use**, the numbers with their dates, the risk reversal, the logos and the screenshots.

### Step 2: Plan the page with the student

Ask one question in each message, and wait for the answer. The strategy (For, Want, Main action, Visitors know, Primary keyword, Lead) is confirmed: do not ask it again.

**2a. The pains.** Show the pains of the customer, in their words, each with the feature that answers it. Recommend the ones the page should carry and ask: "Which of these hurt your customers most?" The picked pains become the Problem, and their features become Features.

**2b. Promises and proof.** Show the promises for the promise strip, each with its source, and the proof for each section. Name each section that the page leaves out, and why, and each added section of the brief with its place. Ask: "Anything here you can't stand behind, or anything missing?"

**2c. The hero headline.** Show the student three headlines that really differ: the opening's headline, and two that take another angle (the result they want, the moment that makes them act, a customer's own phrase). Recommend one and ask the student to pick one, or to write their own.

Write the **title tag** (50–60 characters) and the **meta description** (150–160 characters) yourself. Both contain the primary keyword. The student reads them in Step 6.

### Step 3: Write the copy

Read [references/copywriting.md](references/copywriting.md) now, and work the way it describes: options before you commit, and a second try for each line that could sit on the page of any other product. Read the picked opening once more: its direction and the lines that the student liked go into the page, but write the page new.

Then go through [references/structure.md](references/structure.md) in order. Each entry says what the section is for and where its content comes from. Answer each question of `seo-brief.md` in the section that covers it, or in the FAQ. The primary keyword goes on the page where a customer would say it. It never bends a headline.

#### The format of a section

The wireframe step reads these labels, so use them as written. A label is a place for a line, not an order to write one: use only the labels that this section needs.

````markdown
## <N>. <Section name from references/structure.md>
<!-- Layout: <a name from the Layouts list of the section> -->

**Headline:** "<headline>"
**Subhead:** "<subhead, if it adds something>"
**Body:** "<body copy, or the literal on-screen strings of a utility section>"

**CTA Primary:** `<button text>` → <destination>
**Next to the button:** "<what lowers the risk, if there is something to say>"
**CTA Secondary:** `<link text>` → <destination>

> **Visual:** <what the customer sees, 10 words or fewer> (file: <screenshot from proof.md, if there is one>)

---
````

- A card (a pain, a step, a feature) is `### <title>` under its section, with its own Body if it needs one, and its own Visual. A step title has no number: the wireframe adds it.
- A promise is `### <promise>` and nothing more: the strip has no room for a body.
- An FAQ item is `### <Question>`, followed by the answer.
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
- **Lead:** story-led

## Page plan

- **Pains → features:** <pain in the customer's words> → <feature>
- **Promises:** <each, with its source>
- **Left out:** <section>: <reason>
- **Added:** <section of the **Added sections** line of the brief>, after <section>
```

The **Primary keyword** line holds only the keyword: the fact check reads the whole line.

Then the sections, with the numbers of `structure.md`.

### Step 5: Check the facts, then get a second reader

Run the fact check of lp-prototype:

```
python3 ../lp-prototype/scripts/check.py <absolute path to landing/pages/<name>/prototype.md>
```

It checks what a script can check: missing or extra sections, numbers and quotes without a source, named competitors, a button that is not the text of the brief, the primary keyword missing from the title tag, the meta description or the copy, wrong layout names, placeholders and em dashes. Then it lists the open TODOs, which you give to the student. Fix each real finding. It gives no score. A finding that is wrong (for example, a number that is in a file in a different form) needs no fix.

Then read the full page once, top to bottom, as the customer. Rewrite each line that you would not say out loud. Look at the headlines as a set: if they all have one shape, change some. Cut a line that repeats another section.

Then get a second reader. You wrote the copy, so you do not see its habits. Start a subagent on Opus at high effort. Tell it to read `../lp-voice/SKILL.md` and do the task: the absolute path of `prototype.md`, `Lead: story`, `Only: all`, and under `Locked:` the lines that the student picked or wrote, word for word. It changes the file in place. If a new line lost a fact, put it back. Run the fact check again. The student reads the page only after this pass.

Tell the student, in plain words:
1. Where the draft is: the path of the saved file.
2. **What you must decide:** each choice that only the student can make, as a question.
3. **What is missing:** each open `<!-- TODO -->`, with what the student must get to close it.

### Step 6: Read it together and adjust

> Read it the way your customer would, from top to bottom. What sounds wrong, or not like you? What would you never say? Does anything promise more than you deliver? Does any line sound like it could be on anyone's page? Rough notes are fine.

Tell the student which parts most need a second look: the hero and the open TODOs. Tell them that they can change the layout of a section, and show the options from its **Layouts** list. If the layout changes, rewrite the body to fit it.

For each item of feedback, change the sections that it touches. Then run `lp-voice` on the lines that you changed (`Only:` those lines). A line that the student wrote goes under `Locked:`, so it stays. Then run the fact check again. If a change breaks one of the fixed things (a number without a source, a named competitor), give the reason in one line and offer an alternative. Do this until the student says that the copy is correct. Then remove **Status: draft**.

### Step 7: Point to the next step

> Saved. Your page copy is in `landing/pages/<name>/prototype.md`. From now on, this file is the page.
>
> Next: run `/lp-lofi`, step 8, the lo-fi wireframe. It puts this copy on a black-and-white page, with placeholders for the visuals. If the layout is wrong, we change the prototype and make the wireframe again.

Do not start the wireframe.

## Files

| Reads | Writes |
|---|---|
| `landing/pages/<name>/brief.md` (the **Lead** line), `landing/pages/<name>/openings/story.md`, `landing/product.md`, `landing/features.md`, `landing/story.md`, `landing/research/icp.md`, `landing/seo-brief.md`, `landing/proof/proof.md`, `landing/competitors.md`, `references/copywriting.md`, `references/structure.md` | `landing/pages/<name>/prototype.md`; a new fact from the student in `product.md`, `features.md` or `proof.md` |
