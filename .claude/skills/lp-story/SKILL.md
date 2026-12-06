---
name: lp-story
description: Step 5 of the landing page course. Turns the research into the brand story that the full page tells. The story has the shape of the hero's journey in movies: the customer is the hero who wants something and has a problem, the product is the guide with a plan, and the story ends in success or failure. Fills each part from the ICP, the competitor brief and the proof library, then adds a one-liner, messaging pillars and the voice for the copy. Writes landing/story.md. Use when the user says "/lp-story", "brand story", "write my brand story", "brand messaging", "one-liner", "messaging pillars", or after lp-proof. Requires landing/product.md and landing/research/icp.md. Works best after landing/competitors.md and landing/proof/proof.md exist.
disable-model-invocation: true
---

# lp-story

Step 5 of the course. All good movies have the same shape. A hero wants something and meets a problem. A guide gives the hero a plan, and the hero wins or loses. A landing page has the same shape.

The customer is the hero, and the product is the power-up that the guide gives to the hero. The story is about who the customer becomes, and never about the product. This step writes that story from the research. Then each section of the page tells a part of the story, and does not only list features.

## CRITICAL

- No `landing/product.md`: stop. "You do not have a product yet. Run `lp-new-product` first."
- No `landing/research/icp.md`: tell the student to run `/lp-research` first. A story without customer research is a guess. If the student wants to continue without it, ask them about each part, one question at a time. Label each answer "(founder)". Write "No ICP yet" in **Based on**.
- No `landing/competitors.md` or `landing/proof/proof.md`: tell the student to run the missing step (`lp-competitors`, `lp-proof`). If the student continues without it, leave out the parts that the missing file gives data to. Say this in **Based on**.
- **The customer is the hero, never the product.** The product appears only in the Guide, the Plan and the plan clause of the one-liner. The want, who they become, failure, success and the transformation describe the life of the hero. These parts contain no feature, price, plan, guarantee, delivery time or product name. Refer to **The product is the power-up** in [references/framework.md](references/framework.md).
- **Never invent facts.** Quotes use the exact words of the research. Authority comes only from claims marked found in `proof.md`. Promises come only from the offer in `product.md`. Each fact tells where it came from. The win of the hero is a picture that comes from the direction of the research. It is not a claim. It cites the quotes that it grows from, and the student confirms it in the review round. If the research does not cover a part, ask the student or mark the part weak. Do not fill the gap with a guess.
- **A competitor is never the villain.** Never name a competitor in the story.
- Write no page copy other than the one-liner and the example headlines in the voice section. Headlines come in a later step.
- Save nothing until the student agrees with the core. The full story stays a draft until the student says that it feels right.

## Guide the student

The student follows a course. Guide them through it. Do not go ahead and do the work for them.

- **Open:** say where they are first, in one line: "Step 5 of 14: brand story". Then say why the story comes before the copy.
- **Suggest from what you found.** Draft each choice from the research, and tell where it came from. Then let the student pick it or change it.
- **Explain as you go.** Give one line about why each part is important for the page.
- **Confirm before acting.** Get agreement on the core (want, villain, one-liner) before you write the rest. Then work on the full draft with the student, round by round, until the student says that it feels right.
- **Close:** tell the student what you made, and why the next step comes next. End with one line: "Next: step 6 of 14: SEO, /lp-seo".

## Workflow

```
- [ ] Step 1: Read what exists and pick up where the student left off
- [ ] Step 2: Explain the step
- [ ] Step 3: Draft the core: the hero's win, the want, the villain, the one-liner
- [ ] Step 4: Write the rest of the story
- [ ] Step 5: Add the messaging pillars and the voice
- [ ] Step 6: Check and save the draft
- [ ] Step 7: Read it together and adjust
- [ ] Step 8: Point to the next step
```

### Step 1: Read what exists and pick up where the student left off

Read these files:

- `landing/product.md` (offer, guarantee)
- `landing/features.md`
- `landing/pages/*/brief.md` (main action, button text)
- `landing/pages/*/current.md`, if it exists
- `landing/research/icp.md` (all of it, but mostly **Pain**, **Impact**, **Decision**, **Objections** and **In their words**)
- `landing/research/findings.md`
- `landing/research/data/*`
- `landing/competitors.md` (**Doing it themselves**, **Doing nothing**, **What everyone already claims**, **The sentence**)
- `landing/proof/proof.md` (claims marked found, risk reversal)

| What exists | Where to start |
|---|---|
| No `landing/story.md` | Step 2 |
| `landing/story.md` with **Status: draft** | Step 7: ask the student what they think of the current draft. |
| `landing/story.md` | Ask what changed: new research, new proof or a new offer. Update the parts that use the changed data, and keep the rest. |

### Step 2: Explain the step

> This is step 5: the brand story. Think of Mario. A small plumber takes a mushroom, becomes Super Mario and saves the princess. Your customer is Mario, and your product is the mushroom. The page is about the princess, not the mushroom. We will write that story from your research, so that each section of the page tells a part of it. First, we make the choices that all the other parts depend on: who your customer becomes, what a win looks like for them, what they want, what stops them, and the one sentence that tells it all.

### Step 3: Draft the core: the hero's win, the want, the villain, the one-liner

Follow [references/framework.md](references/framework.md). Draft these parts in this order. Keep the product out of the first three parts.

1. **The hero's win:** who the customer becomes and what a win looks like for them. Write it as 2–3 scenes from the ICP's **Impact**, the trigger moments and the **What changed** quotes. Do the mushroom test on each line before you show it.
2. **The want:** the destination that those scenes point to. Use one thing, with the motive behind it. Show the 2–3 candidates that the research supports, and recommend one.
3. **The villain:** the root cause. Trace it from the main pain in the ICP.
4. **Two one-liner options.** Build each option from character, problem, plan and success. End each option on the hero's win.

Ask the student to pick or change them. All the other parts use these choices. Do not continue until the student agrees with them.

### Step 4: Write the rest of the story

Follow [references/framework.md](references/framework.md) for each part: the problem (external, internal, philosophical), the guide, the plan, the calls to action, failure, success and the transformation. If the ICP has segments, then write the segments table.

Show each part with its source. Ask the student only about the parts that the research does not cover. Ask one question at a time.

### Step 5: Add the messaging pillars and the voice

Follow the **Messaging pillars** and **Voice** sections in [references/framework.md](references/framework.md). Write 3–4 themes that the page uses again and again. Phrase each theme from the side of the hero, and support it with a found claim. Then write the words to use, the words to avoid and 3 headline patterns.

### Step 6: Check and save the draft

Do the checks at the end of [references/framework.md](references/framework.md), and fix each failure. Use the format in [references/story.md](references/story.md). Save the story to `landing/story.md` with **Status: draft**. Then the student can read the full story in their editor.

### Step 7: Read it together and adjust

This is the story of the student. It is complete when it feels right to the student, not when all the parts have content. Ask the student to read all of it. Then say:

> Read it as your customer will read it. What feels wrong, not quite right, or not like you? Is something missing? Is there something that you never say? Tell me in your own words. Rough notes are fine.

Tell the student which parts need a second look most:

- The hero's win and who they become. The student knows the wins of their customers better than the research does.
- Each part marked weak.
- The philosophical problem and the empathy line. Both are points of view.
- The one-liner.

For each piece of feedback, do these steps:

1. Change the parts that the feedback touches.
2. Keep a source for each change. The student's own words count as "(founder)".
3. Do the checks again. If a change breaks a check (a promise that the offer does not keep, a competitor as the villain), tell the student why in one line. Then give an alternative.
4. Show what changed, and ask again.

Do these steps again until the student says that the story feels right. Then remove **Status: draft**.

### Step 8: Point to the next step

> Saved. Your brand story is in `landing/story.md`. Each section of the page will tell a part of it.
>
> Next: run `/lp-seo`. We know what the page must say. SEO research finds the words that people search with, and the questions that the page must answer. Then the right people find the page.

If `landing/seo-brief.md` already exists, name the next missing step instead: `lp-prototype`.

## Files

| Reads | Writes |
|---|---|
| `landing/product.md`, `landing/features.md`, `landing/pages/*/brief.md`, `landing/pages/*/current.md`, `landing/research/icp.md`, `landing/research/findings.md`, `landing/research/data/*`, `landing/competitors.md`, `landing/proof/proof.md` | `landing/story.md` |

## Examples

**User says:** "/lp-story" on a launched booking app for dog groomers, with an ICP, a competitor brief and a proof library.
**Result:** The agent shows the win first (a Saturday fully booked while both hands stay on the dog, clients who rebook without being asked). It gives three wants and recommends "a full week of bookings while your hands stay on the dog". It traces the villain to "booking by phone and text" and drafts two one-liners. After the student picks, it writes the rest. It tells the student that the internal problem has only two quotes as support. The student thinks that the empathy line is too soft and that the third pillar does not fit the brand. The agent changes both in two rounds, until the story feels right.

**User says:** "write my brand story" on an idea-stage product with an ICP from public research and no proof library.
**Result:** The agent recommends `lp-proof` first. The student continues without it. Thus authority comes from the answers of the founder about why they built the product. The agent marks these answers "(founder)" and weak. The calls to action point to the waitlist, and **Based on** says "No proof library yet".

**User says:** "/lp-story" again after new survey answers came in.
**Result:** The agent reads the new answers and replaces the internal problem with a stronger quote. It updates the pillars that used the old quote, and does not change the rest.
