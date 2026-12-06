---
name: lp-research
description: Step 2 of the landing page course. Builds the Ideal Customer Profile (ICP) in SPICED format (Situation, Pain, Impact, Critical Event, Decision) from the real data of the student: customer surveys and product analytics. If that data is missing, it helps the student collect it first. For idea or pre-launch products, it collects real quotes from Reddit, forums and competitor reviews itself. Writes landing/research/icp.md. Use when the user says "/lp-research", "build my ICP", "customer research", "who are my customers", "analyze my survey results", or after lp-offer. Requires landing/product.md.
disable-model-invocation: true
---

# lp-research

Step 2 of the course. This step builds the ICP. All later steps write from the ICP: the brand story uses its pains, the copy uses its quotes, and the FAQ answers its objections. An ICP from real data makes a page that sounds like the customer. An ICP from guesses makes a generic page.

## CRITICAL

- If `landing/product.md` does not exist, stop. Say: "No product set up yet. Run `lp-new-product` first."
- **Never contact anyone.** Write drafts of surveys and emails for the student to send. Do not send, post, email or comment yourself.
- **Never invent quotes, numbers or customers.** Each quote in the ICP must come from a file or a link. Each claim must show its source. If something comes from the answers of the student and not from data, label it as an assumption.
- **Customer data is private.** Do not paste names or emails into the chat or into `icp.md`. Quote people by role ("sales manager, 2-person agency"). If the repo is public, add `landing/research/data/` to `.gitignore` before you save data there.
- Do not write anything until the student confirms.

## Guide the student

The student follows a course. Lead the student through the course. Do not do the work for them alone.

- **Open:** say where they are first, in one line: "Step 2 of 14: research". Then say why research comes before copy.
- **Ask, do not assume.** Ask what data they have. Do not guess.
- **Explain while you work.** When you find a pattern, tell the student in one line what it means for the page.
- **Confirm before you act.** Show the findings before you write the ICP. Show the ICP draft before you save it.
- **Close:** tell the student what you made and why the next step comes next. End with one line: "Next: step 3 of 14: competitors, /lp-competitors".

## Workflow

```
- [ ] Step 1: Read what exists and pick up where the student left off
- [ ] Step 2: Explain the step and ask what data they have
- [ ] Step 3: Collect what's missing, or skip
- [ ] Step 4: Mine the data and show the findings
- [ ] Step 5: Write the ICP, confirm, save
- [ ] Step 6: Point to the next step
```

### Step 1: Read what exists and pick up where the student left off

Read `landing/product.md` (stage, offer) and all `landing/pages/*/brief.md` files (who each page is for). Only the stage is necessary. An empty offer or brief is acceptable for this step. Then examine `landing/research/`:

| What exists | Where to start |
|---|---|
| Nothing | Step 2 |
| `survey.md` but no results in `data/` | Ask if the survey results are available. If yes: Step 4. If no: offer to continue with the available data, or to continue later. |
| Files in `data/`, no `icp.md` | Step 4 |
| `icp.md` | Ask if they want to update it with new data or make it again from the start |

### Step 2: Explain the step and ask what data they have

Open:

> This is step 2: customer research. Before we write any copy, we find out who your best customers are. We find out what problem made them look for a solution, and how they describe it in their own words. We write the copy from that. This makes your page sound like your customer, not like AI.

Then ask the question for the stage in `product.md`:

**`launched` or `live`:** first look for a survey that the student already did. Search the code of the product for a survey or feedback feature (components, admin pages, database models), and search the project for survey questions or exports. If you find one, show the student its questions and where the answers are kept, and ask if they already ran it. If yes, ask them to export the answers. Never offer a new survey before the student says there is no earlier one.

Then ask which of these data sources they have. Ask them to drag the files into the chat or to tell you where the files are:

1. **Customer survey answers**: answers from a survey or feedback form, as a CSV or export
2. **Product analytics**: PostHog, Google Analytics, Plausible or a similar tool. This data shows where visitors come from, which pages they see, and who converts.
3. Other data with customer words in it: support emails, reviews, notes from sales calls

Copy all the files they give you into `landing/research/data/`. Give each file a clear name (`survey-2026-10.csv`, `posthog-signups-by-source.csv`).

**`idea` or `pre-launch`:** there are no customers to ask yet. Tell the student that you will collect real quotes from Reddit, forums and competitor reviews. In these places, people describe this problem in their own words. Then go to Step 3, public research.

### Step 3: Collect what's missing, or skip

Surveys are the most important source. They are the only source of the words of the customer. Analytics shows where visitors come from and who converts.

- **Has survey answers (15 or more):** go to Step 4. If analytics is missing, that is acceptable. Tell the student one time what analytics can add.
- **Has fewer than 15 answers or no survey:** offer three options:
  1. **Survey**: set up the survey with the student, by email, in the product, or both. This takes a few days. While they wait, offer public research. Then they have a first ICP now, and they update it when the answers come in. Recommend this option if they have customers or active users to ask (about 100 or more).
  2. **Research online**: collect what people already say about the problem on Reddit, forums and in competitor reviews. Recommend this option if they have too few customers to get answers from a survey.
  3. **Fill in together**: the student answers questions about their best customers. Combine these answers with the answers or data they already have. This option is the fastest, but it shows mostly the view of the student, not the view of the customers. Label all data from their answers as an assumption. Also offer public research, so the ICP has some real customer words.

  Before they choose, explain why it is worth the time to wait for real answers. Use your own words:

  > A page that describes the problem exactly as your customers describe it converts much better than a page from your own guesses. People recognize their own words. They read the page and think "that's me." Copy from guesses sounds like all other landing pages.
  >
  > This research is not only for this page. You will write all your later pages, ads, emails and onboarding from the same ICP. You do the research one time, and you use it again for the full life of the product. The value of a few days of waiting is many times larger than its cost.

For the survey, analytics, public research and the "Filling in together" option, follow [references/collect.md](references/collect.md).

### Step 4: Mine the data and show the findings

Follow [references/data-mining.md](references/data-mining.md). This reference writes `landing/research/findings.md`.

Show the student a short summary, not the full file. Include:

- the quantity of data that the findings come from
- the 3–5 most important findings
- the segments that you see
- the data that surprised you

Ask if the findings agree with what the student knows about their customers. Their answer can change the segments. Data together with the knowledge of the founder is better than each of the two alone.

### Step 5: Write the ICP, confirm, save

Follow [references/icp.md](references/icp.md) for the format. Show the draft and ask "OK to save?". Save to `landing/research/icp.md` only after the student says yes.

### Step 6: Point to the next step

> Saved. Your ICP is in `landing/research/icp.md`.
>
> Next: run `/lp-competitors`. We now know who your customers are and what they compare you with. In the next step, we look at those alternatives: what they promise, what they charge, and the gaps that you can own.

If `landing/competitors.md` already exists, give the name of the first step that is not done: `lp-proof` (`landing/proof/`), `lp-story` (`landing/story.md`), `lp-seo` (`landing/seo-brief.md`).

## Files

| Reads | Writes |
|---|---|
| `landing/product.md`, `landing/pages/*/brief.md`, files the student provides | `landing/research/data/*`, `landing/research/survey.md`, `landing/research/findings.md`, `landing/research/icp.md` |

## Examples

**User says:** "/lp-research" on a launched product. The user drags in a survey CSV with 40 answers and a PostHog export of signups by source.
**Result:** saves the two files to `data/` and mines them. Shows "Most answers come from agencies, who mention client deadlines as the trigger, and search converts twice as well as ads". Writes the ICP after a yes. Points to `lp-competitors`.

**User says:** "/lp-research" on a launched product. The code has an in-app survey with an admin page for the answers.
**Result:** shows the questions of that survey and asks "Did you already run this survey? If so, export the answers from the admin page and drag them in." Offers a new survey only if the student says the old one has no answers.

**User says:** "build my ICP" on a launched product with no survey.
**Result:** recommends to collect data first. Writes `survey.md` with the six questions and an email for the student to send. Tells the student to run `/lp-research` again when the answers are in.

**User says:** "/lp-research" on an idea-stage product.
**Result:** searches Reddit, forums and competitor reviews. Saves 30+ quotes with links to `data/public-quotes.md`. Shows the findings and writes the ICP from them.
