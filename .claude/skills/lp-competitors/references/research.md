# Researching a competitor

This file tells how to collect the five items for each competitor. The research has two layers: what the site of the competitor says, and what its customers say. The site shows what the competitor claims. The reviews show the weak points of the competitor. The gaps come from these weak points.

## Contents

- Their site
- Their reviews
- When a site blocks you
- Rules

## Their site

Read the homepage and the pricing page. Read a feature page only if the promise on the homepage is not clear.

1. **Promise:** copy the headline and subheadline verbatim. Then put the main claim in one of these types: category ("the scheduling app"), audience ("for salons"), problem, outcome ("never miss a booking"), proof ("used by 50,000 companies") or difference ("the only one that…"). Write down who the page speaks to. Also write down how much knowledge the page expects from them. Pages with much jargon are for people who already compare tools.
2. **Offer:** write each plan with its price and billing period. Write the free plan or trial and its limits, and the guarantee or refund policy. Also write each item that makes the cost higher than it looks (seat minimums, annual-only billing, paid hardware, add-ons). Write the date that you read the page, because prices change.
3. **Proof:** write what they show first: customer counts, logos, ratings, testimonials, case studies. Write the type and the number, not the full testimonial.
4. **Their real strength:** the one thing that they do well and that their customers confirm in reviews. Name it honestly. The page must not claim that the product is better at it.

## Their reviews

First, look in `landing/research/data/`. Step 2 often collected reviews of these competitors already. Use these reviews. Collect more reviews only for competitors with fewer than about 10 quotes. If you cannot get 10, use the quotes that you have. Write the number in the **Based on** line of the competitor.

Where to look depends on the product: G2, Capterra, Trustpilot, the App Store or Google Play, Product Hunt, Reddit threads that name the competitor ("<competitor> alternative", "switched from <competitor>").

- **Read 2–4 star reviews first.** 5-star reviews only praise, and 1-star reviews only show anger. The reviews in the middle show what is really good and bad. Read some 5-star reviews to find what customers love.
- **Last 12 months only,** if the site shows dates. The competitor possibly fixed the older complaints.
- **Use the review site's own fields** if the site has them. G2 asks "What do you dislike?" and lists reasons for a switch. These are the most useful parts.

Tag each quote:

| Tag | What it looks like |
|---|---|
| Love | "The best part is…", what they will miss if they leave |
| Hate | complaints, "I wish…", deal-breakers |
| Switched away | "We left X because…", "switched to Y" |
| Almost didn't buy | worries before they buy: price, setup, lock-in. These become the objections on the page. |

## When a site blocks you

G2, Capterra and Reddit often block plain web fetches. Some pages load but hide the review text ("Sign in to view"). These pages are also blocked.

1. **Use a browser tool** if the agent has one: Claude in Chrome, the built-in browser in the Claude desktop app, or the browser tools in Codex or Cursor. A real browser can open most blocked pages. Some browser tools refuse some sites, for example Claude in Chrome with Reddit. If this occurs, go to step 2. If the agent has no browser tool, go directly to step 2.
2. **No browser tool, or still blocked:** tell the student which sites you could not open. Ask the student to paste reviews or threads that they find.
3. Write the sites that you could not open in the **Based on** line of the competitor. Then the brief shows what it does not have.

## Rules

- Copy quotes verbatim with the link and date. If the date is not shown, write "date not shown". Do not guess a date. Some fetch tools summarize pages. These tools can change the words and remove dates. For review sites, read the page text in a browser when possible.
- Attribute by role, never by name: "salon owner, G2 review of Calendly". If the reviewer does not say what they do, write "G2 reviewer of Calendly".
- One review is an anecdote. Count how many reviews say the same thing.
- Do not use reviews that look fake: many reviews on the same day, or all 5 stars with the same words.

Save the new quotes to `landing/research/data/competitor-reviews.md`. Do not save the quotes that are already in `landing/research/data/`. Group the quotes by competitor, then by tag.
