---
name: lp-proof
description: Step 4 of the landing page course. Lists the claims that the page will make (from the competitor brief, the promises and objections of the ICP, and the offer). Then finds proof for each claim: testimonials with permission, numbers from analytics or the database, the founder story, logos and product screenshots. If a claim has no proof, the skill tones it down or cuts it, and never fakes proof. Writes landing/proof/proof.md plus landing/proof/logos/ and landing/proof/screenshots/. Use when the user says "/lp-proof", "collect proof", "find testimonials", "proof for my landing page", "social proof", or after lp-competitors. Requires landing/product.md. Works best after landing/research/icp.md and landing/competitors.md exist.
disable-model-invocation: true
---

# lp-proof

Step 4 of the course. Each page makes claims, and visitors believe the claims that they can check. This step lists the claims of the page and finds the proof for each claim. It tones down or cuts the claims that have no proof. Thus the copy never has placeholder testimonials or numbers that nobody can prove.

## CRITICAL

- No `landing/product.md`: stop. "You have no product set up yet. Run `lp-new-product` first."
- No `landing/competitors.md` or `landing/research/icp.md`: recommend that the student runs the missing step first (`lp-research`, then `lp-competitors`). The claims come from these files. If the student wants to continue anyway, do these steps:
  - Start the claims from the offer and the answers of the student.
  - Ask the student which objections they hear, and label these objections as assumptions.
  - Write what is missing in **Based on**.
- **Never invent testimonials, numbers or logos.** Each quote comes from a file or a link. Each number comes from a source with a date. Do not use placeholders. If a claim has no proof, tone it down or cut it.
- **Never contact anyone.** Do not write outreach messages. Give tips on how to collect proof (see [references/sources.md](references/sources.md)).
- **Only read.** Database queries and analytics queries are read-only. They return counts, never rows of customers. In the browser, never sign up, buy, post, change settings or upload anything.
- **Customer data is private.** Do not put names or emails in the chat or in `proof.md`. Quote people by their role. Never capture a screen that shows the names, emails or photos of real customers. The exception is a screen that is already public on the product's own site.
- Do not write anything until the student confirms.

## Guide the student

The student follows a course. Lead them through the steps. Do not do the work for them.

- **Open:** say where they are first, in one line: "Step 4 of 14: proof". Then say why proof comes before the brand story.
- **Suggest from what you found.** Draft the claims from the research. Then ask the student which claims to add or cut.
- **Explain as you go.** If a claim has no proof, tell the student in one line what this means for the page.
- **Confirm before acting.** Confirm the claims before you look for proof. Ask before you query analytics or the database. Confirm the library before you save it.
- **Close:** tell the student what you made and why the next step comes next. End with one line: "Next: step 5 of 14: brand story, /lp-story".

## Workflow

```
- [ ] Step 1: Read what exists and pick up where the student left off
- [ ] Step 2: Explain the step and list the claims
- [ ] Step 3: Find proof for each claim
- [ ] Step 4: Gather logos and screenshots
- [ ] Step 5: Tone down or cut what has no proof
- [ ] Step 6: Write the library, confirm, save
- [ ] Step 7: Point to the next step
```

### Step 1: Read what exists and pick up where the student left off

Read these files: `landing/product.md` (stage, offer, guarantee), `landing/features.md`, `landing/competitors.md` (**The sentence**, **Proof needed**, **Gaps**), `landing/research/icp.md` (**Impact**, **Objections**, **In their words**), `landing/research/findings.md` and all files in `landing/research/data/`. Quotes from the customers of competitors are never testimonials for this product. This includes the quotes in **In their words**.

If the **Offer** in `product.md` is still empty, recommend `lp-offer`. Until then, take the price and the guarantee from `landing/pages/*/current.md`, if this file exists.

| What exists | Where to start |
|---|---|
| No `landing/proof/` | Step 2 |
| `proof/proof.md` | Ask what is new: new testimonials, permissions that the student received, or a new claim. List each number with its date, and ask which numbers to update. Update those parts. |

### Step 2: Explain the step and list the claims

Open:

> This is step 4: proof. Your page will make promises, and visitors only believe the promises that they can check. So before we write any copy, we list the claims of the page. Then we find the proof for each claim: customer quotes, numbers, logos and screenshots. If we cannot prove a claim, we tone it down or cut it. This way, your page never has fake proof or placeholder proof.

Draft 5–8 claims. For each claim, give its source:

1. **The sentence** from `competitors.md`, and its **Proof needed** line
2. **Gaps** that the product closes, from `competitors.md`
3. **The main outcome** that customers get, from the **Impact** of the ICP
4. **Each objection** in the ICP, and the proof that answers it ("Will it look like me?" needs before/after examples)
5. **The offer:** the price, the trial and the guarantee from `product.md`. The guarantee is proof by itself. It answers "what if it doesn't work?"
6. **The main features** from `features.md`: the features that support a claim above or answer an objection. For each feature, a screenshot that shows the feature in use is the proof.

```
1. Ready in 2 hours, not 2 weeks (competitors.md: the sentence)
2. Works for groomers with 1–5 staff (ICP: primary customer)
3. "What if clients don't use it?" (ICP: top objection)
```

Ask the student to confirm, add or cut claims.

### Step 3: Find proof for each claim

Follow [references/sources.md](references/sources.md). The stage in `product.md` sets what counts as proof:

- **`launched` or `live`:** testimonials from the step 2 survey and from the product's own reviews, numbers from analytics or the database, and logos.
- **`idea` or `pre-launch`:** founder proof, showing the product, numbers about the problem from public sources, and risk reversal. Tell the student one time that testimonials from real users make the page stronger. Give them the tips from `sources.md` on how to collect these testimonials.

If a `live` or `launched` product has little customer proof yet, also use the proof types for products without customers.

Give each quote a permission tag: **OK to use** (the customer agreed that the student can quote them, or the student confirms that they have permission) or **ask first**. Do not put "ask first" quotes on the page until the student confirms permission.

Before you query PostHog or the database, tell the student which numbers you want and why. Then ask for permission.

### Step 4: Gather logos and screenshots

Follow [references/assets.md](references/assets.md). Gather the assets that you can. Then show one overview: each logo and screenshot, what it shows and which claim it supports. Ask the student which logos they have permission to show. List the assets that the student must add (screens behind a login, screens with customer data).

### Step 5: Tone down or cut what has no proof

Mark each claim as **found**, **weak** (one quote, an old number or an "ask first" quote) or **missing**. For each weak or missing claim, suggest a toned-down version that the proof supports ("the fastest" → "ready in 2 hours"). Or suggest that the student cuts the claim. The student makes the choice.

### Step 6: Write the library, confirm, save

Use the format in [references/library.md](references/library.md). Show the draft and ask "OK to save?". Save to `landing/proof/proof.md` only after the student says yes.

### Step 7: Point to the next step

> Saved. Your proof library is in `landing/proof/proof.md`. The logos and screenshots are next to it.
>
> Next: run `/lp-story`. We now know who the customer is, what they compare you with and what you can prove. The brand story turns this into the message of the whole page.

If `landing/story.md` already exists, give the first step that is not done instead: `lp-seo` (`landing/seo-brief.md`).

## Files

| Reads | Writes |
|---|---|
| `landing/product.md`, `landing/features.md`, `landing/pages/*/current.md`, `landing/competitors.md`, `landing/research/icp.md`, `landing/research/findings.md`, `landing/research/data/*` | `landing/proof/proof.md`, `landing/proof/logos/*`, `landing/proof/screenshots/*` |

## Examples

**User says:** "/lp-proof" on a launched booking app for dog groomers, with 40 survey answers and PostHog.
**Result:** The agent lists 6 claims and finds 9 quotes for them (4 OK to use, 5 ask first). After a yes, it reads the bookings count from PostHog. It saves 4 customer logos and 3 screenshots of the public booking page. It tones down "used by thousands" to "1,200+ salons". After a yes, it saves the library.

**User says:** "find testimonials" on a pre-launch meal-planning app.
**Result:** The agent tells the student that there are no customers to quote yet. It asks the founder three questions for their story, and it takes screenshots of the prototype. It finds a number with a source about the time that people spend to plan meals. It uses the 30-day refund as risk reversal. It lists tips on how to get the first user quotes.

**User says:** "/lp-proof" with no competitor brief.
**Result:** The agent recommends `lp-competitors` first. The student continues anyway. Thus the claims start from the ICP and the offer, and **Based on** says "No competitor brief yet".
