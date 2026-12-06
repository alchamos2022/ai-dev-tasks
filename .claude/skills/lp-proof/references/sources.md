# Finding proof

This file gives the sources of proof, by type. Use the types that fit the stage. A launched product can also use the proof types for products without customers.

## Contents

- Testimonials
- Numbers
- Founder proof
- Showing the product
- Numbers about the problem
- Risk reversal
- Tips for collecting testimonials

## Testimonials

Sources, best first:

1. **The step 2 survey** in `landing/research/data/`. Answers to "Can you give an example of how [product] helped you?" and "Why did you choose [product]?" make the best testimonials. They are specific, and they use the words of the customer.
2. **Testimonials already on the product's own site:** the homepage, case studies or a reviews page. These are usually **OK to use**.
3. **The product's own reviews:** Trustpilot, G2, the App Store, Product Hunt. Read them in a browser. Save the link and the date.
4. **Text that the student pastes:** emails, DMs, support replies.

Quotes from the customers of competitors (`competitor-reviews.md`, `public-quotes.md`) are never testimonials for this product.

For each claim, pick the quotes that prove it. Do not pick quotes that only praise. "Booked out my Saturday in one evening" proves that it works. "Love it!" proves nothing. Prefer quotes with a number, a before/after or a named situation. Copy the quotes exactly. Cut only from the start or the end, and mark each cut with "…".

Permission tag:

- **OK to use:** the survey answer has a tick for "Can we quote you on our site?", or the student confirms that they have permission.
- **Ask first:** all other quotes, including public reviews, until the student confirms.

## Numbers

Suggest the numbers that support each claim: customers or users, things that people made with the product (bookings, photos, invoices), time saved, rating and review count, and repeat purchases. Ask the student for these numbers, or offer to read them yourself.

To read the numbers yourself after the student says yes:

- **PostHog:** if the agent has access, use the PostHog MCP or API. If not, ask the student to read the number from their dashboard.
- **Database:** use a read-only `count(*)` or `sum()` through the connection that the repo already uses. Show the query before you run it. Never select rows of customers.
- **No access to either:** ask the student for the numbers.

For each number, record the value, what it counts, the source and the date that you read it. Round down: "12,000+", not "12,437". A number older than 6 months is **weak**.

## Founder proof

Use founder proof for products that have no customers yet. Also use it as more proof for any product. Ask the student these questions, one at a time:

1. Why did you build this? What happened that made you start?
2. Have you used it yourself? What changed for you?
3. What in your background makes you the person to build it?

Keep their answers in their words. Only use facts that a visitor can check or will believe: "ran a grooming salon for 6 years", not "passionate about pets".

## Showing the product

A screenshot, a demo or a before/after proves a claim without a testimonial from a person. Write down which claims a screenshot can prove. [assets.md](assets.md) takes these screenshots.

## Numbers about the problem

Use facts about the problem from a credible public source, with the link: industry reports, studies, government statistics. Example: "Groomers lose 1 in 5 bookings to no-shows (source)". These facts prove that the problem is real. They do not prove that the product solves it. Do not use numbers from the marketing of a competitor.

## Risk reversal

The guarantee, free plan, trial or "cancel anytime" from `product.md`. It answers "what if it doesn't work?" when there are no customers to give a testimonial yet. If `product.md` has none, tell the student one time that one of these helps. Then point to `lp-offer`.

## Tips for collecting testimonials

Use these tips for products with few or no testimonials. Give them as tips. Do not write messages.

- **Ask at the best moment:** immediately after the customer gets the result, in the product or in the follow-up email.
- **Ask specific questions:** "What were you doing before?" and "What changed?" give proof. "What do you think?" gives only praise.
- **Ask permission in the same message:** "Can we quote you on our site?"
- **Beta users:** give a few people free access in exchange for honest feedback. After they use the product, ask them for a quote.
- **Save praise that comes in by itself:** emails, DMs, support replies. Ask the sender before you use it.
- **Ask for a photo and full name** from customers who agree. Visitors believe a named quote with a face much more than an anonymous quote.
