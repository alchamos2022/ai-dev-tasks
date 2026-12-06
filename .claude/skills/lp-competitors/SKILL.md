---
name: lp-competitors
description: Step 3 of the landing page course. Finds the alternatives that customers compare the product against. These include the option to do it themselves and the option to do nothing. Reads the site of each competitor (promise, offer, proof) and its reviews (what customers love, hate and switch for). Then finds the gaps that the product can own, and one "better than X because Y" sentence that later steps use again. Writes landing/competitors.md. Use when the user says "/lp-competitors", "competitor research", "who are my competitors", "analyze my competitors", "find gaps in the market", or after lp-research. Requires landing/product.md. Gives the best result after landing/research/icp.md exists.
disable-model-invocation: true
---

# lp-competitors

Step 3 of the course. Customers do not judge a page alone. They judge it against the other things that they can do. This step finds those alternatives. It finds what they promise, what they charge and what their customers complain about. Then the page can claim a thing that no other alternative claims. The page uses this research in three ways. What customers hate becomes the pains in Problem. Doing it themselves and doing nothing become the "without" column in Comparison. The page does not lead with the claims that all competitors already make. The brand story also uses this research.

## CRITICAL

- If `landing/product.md` does not exist, stop. Say: "No product set up yet. Run `lp-new-product` first."
- If `landing/research/icp.md` does not exist, recommend that the student runs `lp-research` first. The ICP tells who the customers really compare the product against. If the student wants to continue without it, start the list from the answers of the student. Then write "No ICP yet" in **Based on**.
- **Only read.** A browser can be signed in to the accounts of the student. Never sign up for a competitor, start a trial, post, comment, vote, send a message or contact a person.
- **Never invent prices, claims, quotes or numbers.** Each fact about a competitor must come from a page that you read. Write the link of the page and the date that you read it. If a page does not show a fact (for example, pricing behind "contact sales"), write "not shown".
- **Attribute quotes by role, never by name.** Do not copy the names of reviewers.
- Do not write anything until the student confirms.

## Guide the student

The student follows a course. Lead the student through the course. Do not do all the work alone for the student.

- **Open** the step. Say where they are first, in one line: "Step 3 of 14: competitors". Then say why competitors come before the brand story.
- **Suggest from what you found.** Start the list from the ICP. Then ask what the student wants to add.
- **Explain as you go.** When you find a pattern, tell the student in one line what it means for the page.
- **Confirm before you act.** Confirm the list before you research it. Confirm the brief before you save it.
- **Close** the step. Tell the student what the step made, and why the next step comes next. End with one line: "Next: step 4 of 14: proof, /lp-proof".

## Workflow

```
- [ ] Step 1: Read what exists and pick up where the student left off
- [ ] Step 2: Explain the step and build the list of alternatives
- [ ] Step 3: Research each competitor
- [ ] Step 4: Price the "do nothing" option
- [ ] Step 5: Find the gaps and the one sentence
- [ ] Step 6: Write the brief, confirm, save
- [ ] Step 7: Point to the next step
```

### Step 1: Read what exists and pick up where the student left off

Read `landing/product.md` (stage, offer, pricing), `landing/research/icp.md` (especially **Decision** and **Why they chose us**), `landing/research/findings.md` and all the files in `landing/research/data/`. Step 2 often collected competitor reviews already (`public-quotes.md`). Use these reviews again. Do not collect them again.

| What exists | Where to start |
|---|---|
| No `competitors.md` | Step 2 |
| `competitors.md` | Ask what changed: a new competitor, new pricing or a new feature in the product of the student. Update those parts. If the file is older than 6 months, make it again. |

### Step 2: Explain the step and build the list of alternatives

Open:

> This is step 3: competitor research. Before your customers buy, they compare you with other options. This can be another tool. It can also be to do the work themselves, or to do nothing at all. We will look at what these alternatives promise, what they charge and what their customers complain about. This shows what your page can claim that no other option claims.

Then make the list in this order:

1. **From the research:** add each alternative that the ICP, the findings and the quotes name. This includes the tools that customers switched from, compared against or use together with the product. It also includes what customers did before (spreadsheets, an assistant, an agency, nothing).
2. **From the student:** show what you found. Ask who else the student sees as competition. Ask if some of these alternatives do not fit.
3. **From search:** look for alternatives that you and the student did not name. Search for "<category> software" and "<biggest competitor> alternatives". Look at the category page on G2 or Capterra, and at the App Store. Add only the alternatives that serve the same customer.

Show the list in three groups. On each line, say where the item came from:

```
Other tools
- Calendly (ICP: 6 customers switched from it)
- Acuity (search: G2 category leader)

Doing it themselves
- Booking by text message (ICP: what most used before)

Doing nothing
- Taking walk-ins and losing the ones who can't wait
```

Tell the student about each alternative that no source in the research mentions. Possibly, customers never compare the product against it. Then ask the student to confirm, add or remove items. Research a maximum of 5 tools in depth. If the list is longer, ask the student to choose the 5 tools that their customers mention most. Always keep doing it themselves and doing nothing in the list.

Before you go to the web, tell the student which sites you will read. These are the homepage and the pricing page of each competitor, and its reviews on G2, Capterra, Trustpilot or the App Store.

### Step 3: Research each competitor

Follow [references/research.md](references/research.md). Collect these items for each competitor:

1. **Promise:** the headline claim of the competitor, and the people that it speaks to
2. **Offer:** pricing, free plan or trial, guarantee
3. **Proof** that they show first
4. **Reviews:** what customers love, what they hate and why they switch
5. **Their real strength:** the one thing that they do well, which the page must not fight

After each competitor, tell the student in one line the one thing that you noticed most. Save new review quotes to `landing/research/data/competitor-reviews.md`. Do not save the quotes that are already in `landing/research/data/`.

### Step 4: Price the "do nothing" option

For doing it themselves and doing nothing, find what each option costs the customer in time, money or missed chances. If the research has numbers, use them ("12 of 40 said they spent an afternoon a week on it"). If not, ask the student for an estimate and label it **assumption**.

This option is often the real competitor. Many buyers agree that they have the problem, but they do not change. The page must answer "why change at all?" before it answers "why us?".

### Step 5: Find the gaps and the one sentence

Follow [references/gaps.md](references/gaps.md). Show the student:

- **What everyone already claims:** the promises that all competitors make. The page must not repeat them.
- **The gaps:** complaints that occur for most competitors and that the product really solves. Ask the student to confirm that the product solves each one. Never assume it.
- **2–3 candidate sentences** with the form "better than [alternative] because [provable difference]". Check each sentence against the sameness test.

The student chooses one sentence or writes it again. Do not save a sentence that the student did not choose. If the sentence that the student chooses or writes fails a test, tell the student which test and why. Tell them one time only. If the student keeps the sentence, save it with a note of the failed test below it.

### Step 6: Write the brief, confirm, save

Follow [references/brief.md](references/brief.md) for the format. Show the draft and ask "OK to save?". Save to `landing/competitors.md` only after the student says yes.

### Step 7: Point to the next step

> Saved. Your competitor brief is in `landing/competitors.md`.
>
> Next: run `/lp-proof`. Your page will soon make claims. The first claim is the sentence that we just chose. In the next step, we collect the proof for these claims: testimonials, numbers, logos and screenshots. Then your page will not make promises that nobody can check.

If `landing/proof/` already exists, name the first step that is missing instead: `lp-story` (`landing/story.md`), `lp-seo` (`landing/seo-brief.md`).

## Files

| Reads | Writes |
|---|---|
| `landing/product.md`, `landing/research/icp.md`, `landing/research/findings.md`, `landing/research/data/*` | `landing/research/data/competitor-reviews.md`, `landing/competitors.md` |

## Examples

**User says:** "/lp-competitors" for a live booking app for dog groomers. The ICP comes from public quotes.
**Result:** The agent lists three booking tools from the ICP. It adds a fourth tool after the student names it. It uses the quotes from step 2 again. It reads each site and pricing page. It shows "all four charge per staff member; reviewers of three of them complain about it". The student chooses a sentence from the gaps. The agent saves the brief after the student says yes.

**User says:** "who are my competitors" for a launched meal-planning app. Its survey says that most customers planned with a notebook before.
**Result:** The agent puts the notebook in "doing it themselves", with the hour each week that it takes. It researches 3 tools. It looks for the gap in what none of the tools do.

**User says:** "/lp-competitors" with no ICP.
**Result:** The agent recommends `lp-research` first. The student continues anyway, so the list starts from the answers of the student and from search. The brief says "No ICP yet".
