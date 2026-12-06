---
name: lp-new-page
description: Starts a new landing page for a product in the landing page course. It creates landing/pages/<name>/ with a brief.md stub. If the page is already live, it also saves the copy and the section order of the live page to current.md. Then later steps can read what the page says today. At the end, it names the next course step. Use when the user says "/lp-new-page", "start a new page", "add an ad page", "work on my homepage", "redesign my landing page", or "improve my existing landing page". Requires landing/product.md. If this file is missing, run lp-new-product first.
disable-model-invocation: true
---

# lp-new-page

This skill creates the folder for one page. It also decides the next step for the student. Each page has its own folder. All the pages use the same product-level research. Every page has the same sections. The differences between the pages are the offer, the traffic and, because of these, the copy.

## CRITICAL

- If `landing/product.md` does not exist, stop: "No product set up yet. Run `lp-new-product` first."
- If `landing/pages/<name>/` already exists, stop and tell the student which files it has. Do not overwrite the files.
- `current.md` is an exact copy of the live page. Copy the text word for word. Do not summarize, judge or correct the text.

## Guide the student

The student does a course. Guide the student through the course. Do not do the work without the student.

- **Open:** say where they are first, in one line: "Setup, before step 1 of 14". This step starts one page and gives the page its own folder. It also decides the next course steps.
- **Ask, do not assume.** If something is not clear, ask. For example: does this page replace a live page?
- **Confirm before you act.** Tell the student what you will create. For a live page, also tell the student that you will read the page and save its text. Then wait for a yes.
- **Close:** tell the student what you made, what it is for, and why the next step comes next. End with one line: "Next: step 1 of 14: offer, /lp-offer".
- Do not send, post or email anything for the student.

## Workflow

```
- [ ] Step 1: Check landing/product.md exists
- [ ] Step 2: Explain the step, ask the page name and whether it's new or live
- [ ] Step 3: Confirm, then create landing/pages/<name>/brief.md
- [ ] Step 4: For a live page, save current.md and show what was captured
- [ ] Step 5: Point to the next step
```

### Step 1: Check landing/product.md exists

Find `landing/product.md` at the repo root (`git rev-parse --show-toplevel`). If the file is missing, stop (refer to CRITICAL). If the file is there, read it to get the live URL and the stage.

### Step 2: Explain the step, ask two questions

First, tell the student what this step does. Then ask the two questions in the same message:

> Let's start a page. Each page gets its own folder in `landing/pages/`. This way, a homepage and an ad page each keep their own offer, copy and design. All your pages use the same product research.
>
> I have two questions:

1. **Page name**, in lowercase with dashes: `homepage`, `ads-realtors`, `launch-offer`
2. **Is there a live version of this page today?** If the new page will replace a live page, the page is live. This is also true if you rebuild the page from the start. The reason: the live version is the baseline, and the new version must be better than it. If the page is live, ask for the URL. For `homepage`, the student can say "same as my site". This means the live URL in `product.md`.

### Step 3: Confirm, then create landing/pages/<name>/brief.md

Tell the student what you will do, and wait for a yes. For a live page, include the URL that you will read. Then the student can correct it:

> I will create `landing/pages/homepage/` with a `brief.md` for this page. Then I will read your live page at https://www.example.com. I will save its text and section order to `current.md`, word for word. The research steps read this file to see what your page says today.
>
> Is this OK?

Then write the stub. `lp-offer` fills in the remaining parts.

```markdown
# Page brief: <name>

- **Status:** <new | live>
- **Live URL:** <url, or "none">
- **Baseline conversion rate:** <for live pages: "unknown, record before the new version ships"; for new pages: "none">

## Offer

Filled in by lp-offer: this page's offer.

## Goal

Filled in by lp-offer: the conversion goal and the traffic source.
```

### Step 4: Save current.md (live pages only)

**Get the raw HTML** with `curl -sL <url>`, or with an agent tool that gives the page without changes. Then get the text from the HTML. Do not use a fetch tool that summarizes or changes the page. The copy must be word for word. If the raw HTML has less than 500 characters of visible text, the page renders on the client side. In this case, use a browser tool if one is available. If no method works, ask the user to paste the text of the page.

Write `landing/pages/<name>/current.md`:

```markdown
# Current page: <name>

- **URL:** <url>
- **Captured:** <YYYY-MM-DD>
- **Title tag:** <title>
- **Meta description:** <description>

## Nav

<Link labels, comma-separated.>

## 1. <Section type, e.g. Hero>

<Every heading, sub-heading, paragraph, bullet and button label in this section, verbatim, in page order.>

- **CTA:** "<button text>" → <link>
- **Visual:** <what the image, video or animation shows>

## 2. <Section type>
...

## Footer

<Link labels, comma-separated.>
```

Rules:

- Put `## Nav` first and `## Footer` last. These two sections have no number and contain only link labels. Give a number to each section between them, in the order that the page shows them.
- Give each section the name of its type: Hero, Logos, Problem, How it works, Features, Testimonials, Pricing, Comparison, FAQ, Final CTA. If no type is correct, use a short name that tells what the section is ("Free tools", "Definition"). Do not put a section into a type that is not correct.
- Testimonials: write the quote, the name, the role and the company, word for word.
- Repeated items (feature cards, tool cards, pricing tiers): write one `###` for each item, in page order. Give each item its own copy, CTA and visual.
- Comparison grids: write a markdown table. Write each cell word for word.
- Raw HTML often repeats the nav and the footer (a desktop version and a mobile version). Write each link one time only.
- Write all visible numbers (prices, statistics, customer counts) as the page shows them.
- Text in a product mockup or an illustration ("36 headshots ready", fake dashboard numbers) is part of the visual. Describe it under **Visual**, not as body copy.

Then show the student the list of sections that you captured. Ask the student to compare it with their page: "I captured 17 sections: Hero, Logos, Problem, … Footer. Anything missing?" It is easy to miss a section that shows only after a click, a tab or a login.

### Step 5: Point to the next step

The next skill is always `lp-offer`. This skill fills in `brief.md` for this page. After that, check which product-level files exist. If an earlier page made the file for a step, skip that step:

| Step | File | Skill |
|---|---|---|
| 1. Goal & offer | `## Goal` in `landing/pages/<name>/brief.md` | `lp-offer` |
| 2. Customer research | `landing/research/icp.md` | `lp-research` |
| 3. Competitor research | `landing/competitors.md` | `lp-competitors` |
| 4. Proof & assets | `landing/proof/` | `lp-proof` |
| 5. Brand story | `landing/story.md` | `lp-story` |
| 6. SEO research | `landing/seo-brief.md` | `lp-seo` |

After step 6, continue with `lp-prototype`.

Close: tell the student what you made and why the next step comes next. If the skill will skip steps 2–6 because an earlier page did them, tell the student. Then the student knows the reason:

> Done. `landing/pages/homepage/` is ready.
>
> Next: run `/lp-offer`. Before we do research, we decide what this page is for. This is the one action that you want visitors to do, what they get, and where they come from. Every later step uses this decision.

## Files

| Reads | Writes |
|---|---|
| `landing/product.md`, product-level files to find the next step | `landing/pages/<name>/brief.md`, `landing/pages/<name>/current.md` (live pages) |

## Examples

**User says:** "/lp-new-page" on a launched product that has no research yet. The user answers "homepage, live".
**Result:** The skill explains the step and gets a confirmation. It writes `brief.md` with status `live`. It gets the live URL from `product.md` and reads that page. It writes `current.md` with Nav, 17 numbered sections and Footer. It shows the list of sections to the student for a check. Then it says: "Next: run `/lp-offer`."

**User says:** "add an ad page" on a product that already has an ICP, a brand story and an SEO brief from its homepage.
**Result:** The skill gets a confirmation and writes `landing/pages/ads-realtors/brief.md` with status `new`. Then it says: "Next: run `/lp-offer`. The research from your homepage is reused, so after that you go straight to `lp-prototype`."
