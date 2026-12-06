---
name: lp-seo
description: Step 6 of the landing page course. Finds the words that people type into Google and ask AI assistants when they have the problem that the product solves. The copy uses these words and the FAQ answers them. Picks one primary keyword for each page that search feeds, and lists the questions that the page must answer plainly, with who answers them today. Pages that ads or social feed skip this step. Uses the keyword tool that is connected (Ahrefs, DataForSEO or another), and tells the student how to get one if no tool is connected. Writes landing/seo-brief.md. Use when the user says "/lp-seo", "SEO", "keywords", "keyword research", "what should I rank for", "SEO brief", or after lp-story. Requires landing/product.md and landing/research/icp.md. Works best after landing/competitors.md and landing/story.md exist.
disable-model-invocation: true
---

# lp-seo

Step 6 of the course. The next steps write the copy. The copy must use the words that customers already search with, not the words that the founder uses internally. This step finds the one term that the page is built around. It also finds the questions that people ask Google and AI assistants about the problem, so that the FAQ answers them in plain language. The output is a short brief that `lp-prototype` reads. It is not an SEO strategy for the full site.

## CRITICAL

- If `landing/product.md` does not exist, stop. Say: "No product set up yet. Run `lp-new-product` first."
- If `landing/research/icp.md` does not exist, recommend `lp-research` first. The best keywords come from the words of the customer. If the student continues, make the candidates from `product.md` and `competitors.md`, and write "No ICP yet" in **Based on**.
- **Use real search data.** Volumes, difficulty and "who ranks today" come from a connected keyword tool, never from memory. To find a tool, follow [references/data.md](references/data.md). Without a tool, you can still write the brief from the words of the customer and from free sources. But every number column says "no data", and the brief says this at the top.
- **Every number has a source and a date** (tool, country, month). Volumes are different between tools and between months.
- **Only for pages that organic search feeds.** The page brief tells where the visitors come from. Ads, paid search, social, a list or referrals can feed a page. Such a page skips this step, because its headline carries the promise of the ad, not a keyword. If the traffic is mixed, look at the numbers: if organic search brings a quarter or more of the visitors or conversions, the page gets this step. If the brief has no numbers, ask the student. If search feeds no page, say this and point to `lp-prototype`.
- **Use again the keyword data that the student already has.** A keyword file in the repo or a Search Console export is better than a new lookup. Start from it and refresh its numbers. Do not make a second list that does not agree with it, unless you say so.
- **The keywords serve the copy. The copy does not serve the keywords.** Pick terms that the customer uses in a sentence. Do not recommend stuffing, hidden text or a keyword that does not fit the story.
- **No copy.** Do not write headlines, meta descriptions or FAQ answers here. Step 7 writes them. The brief lists keywords and questions, and tells how to use them.
- Keep the number of lookups small. For each product, 10–25 lookups are sufficient. If the student pays for each call, tell them the approximate cost of a run.

## Guide the student

The student follows a course. Guide them through it. Do not do the work alone for them.

- **Open:** say where they are first, in one line: "Step 6 of 14: SEO". Then say why this step comes after the story and before the copy.
- **Suggest from what you found.** Show the candidates with their numbers. Recommend a pick and give the reason. The student picks it or changes it.
- **Explain while you work.** For each part, give one line about why it is important for the page. The primary keyword gives the shape of the headline and the title. The questions give the shape of the FAQ.
- **Get a confirmation before you act.** Get a confirmation of the primary keyword before you start the questions. Get a confirmation of the full brief before you save it.
- **Close:** Tell them what you made, and why the next step is the next step. End with one line: "Next: step 7 of 14: copy, /lp-prototype".

## Workflow

```
- [ ] Step 1: Read what exists and pick up where the student left off
- [ ] Step 2: Explain the step
- [ ] Step 3: Find the keyword tool
- [ ] Step 4: Pick the primary keyword
- [ ] Step 5: Find the questions the page has to answer
- [ ] Step 6: Save the brief
- [ ] Step 7: Point to the next step
```

### Step 1: Read what exists and pick up where the student left off

Read these files:

- `landing/product.md` (what it is, stage, live URL)
- every `landing/pages/*/brief.md` (traffic source, who the page is for)
- `landing/pages/*/current.md`, if it exists (the words that the live page uses now)
- `landing/research/icp.md` (**Pain**, **Critical Event**, **Objections** and all of **In their words**)
- `landing/competitors.md` (competitor names and sites, **What everyone already claims**, **The sentence**)
- `landing/story.md` (**Voice: words to use**, the one-liner)

Then look for keyword data that already exists:

- Files in the repo with names such as `keyword*`, `seo*` or `search-console*`. Search `landing/research/data/`, `docs/`, `reference/` and the root of the repo.
- The Search Console of the student, if the page is live.

If you find keyword data, tell the student. Use it as the start list. In the brief, write where its numbers and your numbers are different.

| What exists | Where to start |
|---|---|
| No `landing/seo-brief.md` | Step 2 |
| `landing/seo-brief.md` with **Status: draft** | Ask what they think of the draft. Then go to Step 6. |
| `landing/seo-brief.md` | Ask what changed: a new page, new research, or the page is now live. Refresh the numbers for the keywords that they already picked. Add the new search page. Keep the remaining content. |

### Step 2: Explain the step

> This is step 6: SEO research. Your customers describe their problem in their own words. They type these words into Google, and they ask ChatGPT about them. The next step writes the page. So first, we find the words to write it in. We find the one search term for your headline. We also find the questions that people ask. The FAQ must answer them plainly.

### Step 3: Find the keyword tool

Follow [references/data.md](references/data.md). Look for Ahrefs first, then DataForSEO, then a different keyword tool or access to Search Console. In one line, tell the student which tool you will use. If no tool is connected, explain the choice (DataForSEO costs less). Ask if they want to set up a tool now or continue with free sources. They can continue. The brief tells what is missing.

For a live page, ask if they have Google Search Console. Its queries show the terms that the page already ranks for. This is better than a guess. They can export the queries as a CSV file and put the file in `landing/research/data/`.

### Step 4: Pick the primary keyword

Follow the **Keywords** section in [references/keywords.md](references/keywords.md).

1. Make 10–20 candidates from the words of the ICP, the competitor brief, the current page and the suggestions of the tool.
2. Look up volume, difficulty and intent.
3. Show a table.
4. Recommend **one primary keyword for each search page**. This is the term that the headline, title and URL are built around.
5. For a product at the idea stage, tell the student in one line what the volumes show about demand.
6. Ask the student to pick the keyword or change it.

Do not continue until you and the student agree on the primary keyword. The questions use it as their base.

### Step 5: Find the questions the page has to answer

Follow the **Questions** section in [references/keywords.md](references/keywords.md).

1. Write draft questions from the **Pain**, **Critical Event** and **Objections** of the ICP, and from **What everyone already claims**.
2. Compare them with the questions that people really ask (the question lists of the tool, People Also Ask, autocomplete).
3. For the 5–10 most important questions, find who answers them today: the top results, if an AI answer shows, and the shape of the answer.

These questions become the FAQ, so that the page is cited for them.

Show the list with its sources. Ask the student to add, remove or change the order of questions.

### Step 6: Save the brief

For the format, follow [references/brief.md](references/brief.md).

1. Do the checks at the end of that file.
2. Save the brief to `landing/seo-brief.md` with **Status: draft**.
3. Ask the student to read it in their editor.
4. Correct the problems that they find.
5. Do the checks again.
6. Remove **Status: draft**.

### Step 7: Point to the next step

> Saved. Your SEO brief is in `landing/seo-brief.md`. The headline will contain your keyword, and the FAQ will answer these questions.
>
> Next: run `/lp-prototype`. Now we know what the page must say, and in which words. Next, we write it into the page.

## Files

| Reads | Writes |
|---|---|
| `landing/product.md`, `landing/pages/*/brief.md`, `landing/pages/*/current.md`, `landing/research/icp.md`, `landing/research/data/*`, `landing/competitors.md`, `landing/story.md` | `landing/seo-brief.md` |

## Examples

**User says:** "/lp-seo" on a launched booking app for dog groomers. The app has an ICP, a competitor brief and a story. The homepage brief says that most traffic comes from organic search. Ahrefs is connected.
**Result:** The skill finds `docs/keywords.md` in the repo. The file is six months old. The skill starts from it and refreshes its numbers. It makes 16 candidates from the file, from quotes such as "I lose bookings while my hands are full", and from the terms of the competitors. It looks them up. It recommends "dog grooming booking software" (1,900/mo, KD 24, commercial) as primary. It does not recommend "grooming app", because that term is bigger but has mixed intent. It finds 9 questions, and People Also Ask confirms 6 of them. It tells the student that two directory sites and the blog of one competitor answer all of them today. The student removes one question. The skill saves the brief after the student says yes.

**User says:** "keyword research" on a product at the idea stage, with no tool connected.
**Result:** The skill explains the two options. The student picks DataForSEO, and comes back after they add money to the account. The volumes show that the category term gets 300 searches each month in their country. The skill tells the student plainly that this is a signal about demand. It recommends the problem phrasing that customers use, because that term is bigger.

**User says:** "/lp-seo" when the only page is an ad page for Meta ads.
**Result:** The skill says that the page gets its visitors from ads. Its headline carries the promise of the ad, so there is nothing to research here. The skill points to `lp-prototype`.
