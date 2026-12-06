---
name: lp-offer
description: Step 1 of the landing page course. It decides what a page is for before the research starts: one conversion goal, the offer, the traffic source and the audience of the page. The first time, it writes the default offer of the product (plans, pricing, trial, guarantee) to landing/product.md. It writes the offer and the goal of the page to landing/pages/<name>/brief.md, so an ad page can have a different offer than the homepage. It suggests answers from the live page and the repo, so the student confirms the answers and does not start from zero. Use when the user says "/lp-offer", "define the goal for this page", "write the page brief", "what's the offer", or after lp-new-page. Requires landing/pages/<name>/brief.md. If this file is missing, run lp-new-page first.
disable-model-invocation: true
---

# lp-offer

Step 1 of the course. All the steps after this one read the brief that this step writes. The research looks for the people that the brief names. The copy sells the offer that the brief describes. The page is measured against the one goal in the brief.

## CRITICAL

- If no `landing/pages/*/brief.md` exists, stop. Tell the student: "You have not started a page yet. Run `lp-new-page` first."
- **One page, one goal.** If the student names two goals ("sign up and book a demo"), tell the student to select the main goal. The other goal can stay as a small secondary link. It must not be a second main button.
- Do not invent prices, guarantees or numbers. Suggest only the data that you found on the live page or in the repo. Tell the student where you found it.
- **If the sources do not agree** (for example, a spec gives one price and the billing code gives a different price): trust the source that charges the customer (the Stripe price config, the plan entitlements). Do not trust the docs and specs more than this source. Tell the student about the conflict and ask the student to confirm the price.
- Do not write to a file before the student confirms the draft.

## Guide the student

The student follows a course. Guide the student through the course. Do not do the work alone for the student.

- **Start** with where the student is, in one line: "Step 1 of 14: offer". Then say why this step is first.
- **Suggest. Do not assume.** Fill in the data that you found, and let the student confirm or correct it. It is easier for the student to answer "yes, but…" than to answer an empty question.
- **Explain the effect of each answer on the page** in one line. Then the student learns why the answer is important.
- **Get a confirmation before you act.** Show the draft and wait for a "yes".
- **End** with what you saved and why the next step is next, then one line: "Next: step 2 of 14: research, /lp-research".
- Do not send, post or email anything for the student.

## Workflow

```
- [ ] Step 1: Pick the page and read what exists
- [ ] Step 2: Explain the step and ask, with suggestions filled in
- [ ] Step 3: Push back on weak answers
- [ ] Step 4: Show the draft, confirm, write
- [ ] Step 5: Point to the next step
```

### Step 1: Pick the page and read what exists

Find the pages in `landing/pages/` that have a `brief.md` with no filled-in `## Goal` (it still shows "Filled in by lp-offer"). If there is one page, use it. If there are several pages, ask the student which page to use. If there are no pages, ask the student for which page to do the goal again.

Read these items:

- `landing/product.md`: the stage, the live URL, and `## Offer` if an earlier page filled it in
- `landing/pages/<name>/brief.md`: the status, the live URL
- `landing/pages/<name>/current.md` if it exists: the main CTA, the prices, and the text about the trial and the guarantee
- If `product.md` does not have the offer yet: read `current.md` if it shows pricing. If not, read the pricing page of the live site, and the pricing constants or plan config in the repo (search the site path for `price`, `plan`, `trial`)

### Step 2: Explain the step and ask, with suggestions filled in

Send one message. Start with this text:

> This is step 1. Here we decide what this page is for, before we research who it is for. A page that tries to do three things converts less well than a page that does one thing well. All the next steps build on these answers: the research, the copy and the design.
>
> <where the suggestions came from>

The second line is different for each result that you found:

- **Live page:** "I filled in what I found on your live page. Please correct anything that is wrong."
- **Code, no live page:** "Your page is not live yet. So I filled in what I found in your code: the pricing and the plan settings. Please correct anything that is wrong."
- **Nothing found:** "I did not find a page or code yet. So I will ask you the questions directly."

Then ask the questions. Give your suggestion for each question and tell where it came from. If `product.md` already has an offer, do not ask part A. Show the offer in one line. Ask if this page has the same offer or a different offer (for example a discount, one plan, or a longer trial). If the page has a different offer, ask questions 1–4 for this page only.

**A. The offer** (the default offer of the product the first time. Each page starts from this offer.)

If you found pricing in the code, the offer is real, also when there is no live page. Suggest it as you do for a live page.

If there is no product yet (the stage is `idea`, or you found nothing in the repo), the page tests if people want the product. Do not help the student invent an offer. Ask what the student plans to offer and at what price. The main action is a waitlist or a pre-order (see Step 3).

1. **What people get**: the plans, what is free and what is paid. Give a summary in one or two sentences. Do not give the full list of features. The copy steps use the details later.
2. **Price**: for each plan, with the billing period
3. **Trial or free tier**, if there is one
4. **Guarantee or risk reversal**: money back, cancel at any time, no card necessary. A free tier, "no card needed" or a trial that the customer can cancel at any time is also a risk reversal. If you found one of these, suggest it here.

**B. This page**

5. **The one action** that you want visitors to do: sign up, buy, book a call, join a waitlist, or a different action. Suggest the main CTA from `current.md`. If there is no live page, suggest the CTA from the homepage copy in the repo.
6. **The main source of the visitors**:
   - **Cold ads**: the visitors do not know you. The page must explain the problem and get their trust before it asks for the action.
   - **Search**: the visitors typed a question or a need. The page must answer it immediately, in their words.
   - **Warm list or referrals**: the visitors know you already. The page can show the offer quickly.
   - **Social or content**: the visitors saw a post. The page must continue from the point where the post stopped.
   Select one main source. If there is a mix of sources, select the largest source.
7. **What the visitors know already** when they arrive. Suggest it from the traffic source, and let the student correct it:
   - **Problem-aware**: the visitors feel the problem, but they do not know that products like this exist. Cold ads and social posts usually bring these visitors. The page must name the problem first.
   - **Solution-aware**: the visitors know that products like this exist, and they compare them. A search for a category term ("invoice reminder tool") brings these visitors. The page can show the difference of this product sooner.
   - **Product-aware**: the visitors know this product already. Warm lists and referrals bring these visitors. The page can show the offer quickly.
8. **The audience of this page**: all your customers, or one group, for example agencies or teams?
9. Live pages only: **the current conversion rate**, if the student knows it (the visitors who do the goal action, from their analytics). The answer "Don't know" is acceptable. The rate gets recorded before the new page ships. If `brief.md` already has a number, show it and ask if it is still correct. If the page is not live, do not ask this question.

### Step 3: Push back on weak answers

The data on the live page is not always correct. Frequently, it is the problem to fix. Do these checks on the answers of the student and on the data that you found on the live page:

- **Two goals**: ask which goal is more important. The other goal becomes a secondary link.
- **"All customers" on a page that is not the homepage**: ask which group this page is for. Specific pages convert better.
- **The student says "no guarantee", but part A has a free tier or a trial that the customer can cancel at any time**: do not ask again. Usually the student means that there is no refund policy. Save it as "No money-back guarantee; <the free tier or trial> lowers the risk."
- **No guarantee or risk reversal**: do this check only if nothing in part A is a risk reversal. Tell the student one time that a free tier, "no card needed" or "cancel anytime" helps. Then save it as "none". Do not tell the student a second time.
- **The product is at the idea stage, and the student wants people to sign up or pay**: there is nothing to sign up for yet, so the page cannot do this. Explain that this page tests the interest of people. Then give the two options:
  - a **waitlist**: an email address, which is easy to get
  - a **pre-order**: money before the product exists, which is the strongest proof that people want the product

  Do not save "sign up" or "buy" as the main action for a product that does not exist. If the student selects a pre-order, ask one time what occurs if the product does not ship. Usually the answer is a full refund. Save the answer as the guarantee.
- **The goal does not agree with the traffic** (for a product that exists): it is difficult to get a visitor from a cold ad to buy immediately. Tell the student this one time, and accept the decision of the student.

Put the pushback in one short message. Include only the checks that apply.

### Step 4: Show the draft, confirm, write

Show the drafts as you will save them, and ask "OK to save?". Save only after the student says yes.

Replace the placeholder under `## Offer` in `landing/product.md` (only the first time). Put the same four lines under `## Offer` in the `brief.md` of the page, above `## Goal`. These lines are the offer of the product or the different offer of this page. The copy reads only the offer of the page.

```markdown
## Offer

- **What they get:** <plans, what's free, what's paid>
- **Price:** <per plan, with billing period>
- **Trial / free tier:** <or "none">
- **Guarantee / risk reversal:** <or "none">
```

Replace the placeholder under `## Goal` in `landing/pages/<name>/brief.md`. If the student gave a number, fill in the baseline line:

```markdown
## Goal

- **Main action:** <the one action>, button "<CTA text>" → <link, or "not built yet">
- **Secondary link:** <or "none">
- **Traffic source:** <main source>
  - **Visitors know:** <problem-aware / solution-aware / product-aware>
- **For:** <all customers, or the group>

### What this means for the page

- <One line per answer on what the page has to do because of it. For example: "Mostly search traffic: answer 'free digital business card' in the first screen, in those words.">
```

### Step 5: Point to the next step

At the end, tell the student what you saved and the first product-level step that is missing. The table is for you only. Tell the student only the next step and why it is next:

| Step | File | Skill |
|---|---|---|
| 2. Customer research | `landing/research/icp.md` | `lp-research` |
| 3. Competitor research | `landing/competitors.md` | `lp-competitors` |
| 4. Proof & assets | `landing/proof/` | `lp-proof` |
| 5. Brand story | `landing/story.md` | `lp-story` |
| 6. SEO research | `landing/seo-brief.md` | `lp-seo` |

If all these files exist (for example, for a second page of the same product), the next step is `/lp-prototype`.

> Saved. Your offer is in `product.md`. The offer and the goal of this page are in `brief.md`.
>
> Next, run `/lp-research`. We now know what the page sells and who it is for. In the next step, we find out how these people describe their problem in their own words. We will write the copy from these words.

## Files

| Reads | Writes |
|---|---|
| `landing/product.md`, `landing/pages/<name>/brief.md`, `landing/pages/<name>/current.md`, the live pricing page, pricing config in the repo | `## Offer` in `landing/product.md` (first time), `## Offer`, `## Goal` and the baseline in `landing/pages/<name>/brief.md` |

## Examples

**User says:** "/lp-offer" after the student started a live homepage for a freemium product.
**Result:** The skill finds "Create your card" as the main CTA and "Free for one card. Pro is $49/yr or $6.99/mo" on the live page, and suggests them. It asks about the traffic and the audience of the page. After a yes, it saves the offer to `product.md` and the goal to `brief.md`. It points to `lp-research`.

**User says:** "write the brief for my ad page" for a product whose homepage already went through the course.
**Result:** The skill shows the offer of the product in one line. The student says that the ad has the offer "first year of Pro at half price". The skill saves this as the offer of this page in `brief.md` and asks only the page questions. It points to `lp-prototype`, because the research already exists.
