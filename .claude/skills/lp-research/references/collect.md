# Collecting data

How to help the student get the data for the ICP. Use the section that applies.

## Contents

- Survey
- Analytics
- Public research
- Filling in together

## Survey

Write `landing/research/survey.md` with the questions, the reward, and the method to send the survey to customers. Replace "[product]" with the name of the product. Ask the student for their first name, to sign the email and the in-product message.

### The questions

Ask about real past events, not about imagined behavior. Each question covers one part of SPICED:

1. What do you do? *(Situation)*
2. What made you start looking for a solution like [product] at that moment? *(Critical Event)*
3. What problem did [product] solve for you? *(Pain)*
4. Can you give an example of how [product] helped you? *(Impact)*
5. Why did you choose [product] over other options? *(Decision)*
6. Is there anything we could have done better?

All six questions are open text. Do not add rating scales or multiple choice. The purpose is to get their own words. Do not add more questions. Each extra question causes fewer answers.

End with one checkbox: "Can we quote you on our site?" If the survey does not have this checkbox, no answer can go on the page as a testimonial until the student asks that customer.

For `live` products with free users, use the same questions. "Choose [product]" also applies to a person who signed up for free.

### Who to ask

- `launched`: paying customers, newest first. Recent buyers remember why they bought.
- `live`: active users who did an important action (published, invited a teammate), not all users who signed up.
- Set a target of 20+ answers. By email, this usually needs 200+ people. In the product, it needs fewer people, because people answer while the experience is new to them.

### Give something for answering

A small reward gets many more answers. Ask the student what they can give that costs them little but has value for the customer: extra credits, bonus results, a free month, a discount on the next order, early access. Give the reward after the customer answers. Tell the customer about the reward at the start: "Answer 6 questions and get [reward]." Without a reward, expect only a small part of the answers.

### How it reaches customers

Offer the two methods. Let the student choose one or both:

1. **Email** to current customers: the fastest method to get answers from people who already bought.
2. **In the product, at the right moment**: gets each new customer from now on, at the time when they remember why they bought.

### Option 1: the email

The email is short, personal and from the founder. Write a draft for the student to send from their own email or their email tool:

```
Subject: Quick question about [product]

Hi [first name],

I'm [founder], I make [product]. I'm trying to understand why people like you picked it, so I can explain it better to others.

Would you answer 6 short questions? Takes about 3 minutes, and you'll get [reward] as a thank-you: [survey link]

Thanks,
[founder]
```

Tell the student to make the form in the tool they use (Tally, Google Forms, Typeform). When the answers are in, tell them to export the answers as CSV. Then they run `lp-research` again.

### Option 2: in the product

The right moment is immediately after the customer got what they came for: their order is delivered, their first result is ready, or they published for the first time. Do not show the survey at signup (they did not use the product yet). Do not show it at checkout (it interrupts the payment).

1. Ask the student what that moment is in their product. If you can see a moment in the code, suggest it.
2. Look in the code for a survey or feedback feature that the product already has. If it accepts open-text answers, use it again. If not, choose the simplest option: a short block on that page with a link to the form. A PostHog survey (if they use PostHog) or an embedded form is also possible. Use the same six questions and the same reward.
3. Show the survey one time for each customer, and make it easy to skip.
4. Offer to add the survey to the code of the product. Do this only after a yes. Show the change before you make it. Never deploy it yourself.

Answers from the product come in over days and weeks. Tell the student to run `lp-research` again when they have 15+ answers.

## Analytics

Useful data: visitors, signups and purchases by traffic source (referrer, UTM), by landing page, by country and by device, with the conversion rate for each.

- **PostHog:** export a trend or funnel of the signup or purchase event, with a breakdown by `$initial_referring_domain` or UTM source. Or export the persons list with those properties.
- **Google Analytics, Plausible:** export traffic and conversions by source and country.
- **No analytics yet:** recommend that the student sets it up (the free tier of PostHog covers this). But do not wait for it. It takes weeks to collect useful data. Continue with the survey.

## Public research

Collect what people already say in public about this problem. Use this research:

- for `idea` and `pre-launch` products, as the main source
- for all products while you wait for survey answers. Then the student has an ICP to use now, and updates it when the answers are in.
- when most survey answers are multiple choice, to add real customer words (see data-mining.md)

First ask: "Do you know of any communities, subreddits or competitors I should start with?" Their answer is better than a guess.

For a launched product, start with its own reviews (Trustpilot, G2, App Store). These reviews contain the words of its customers. Then search the web for:

- **Reddit and forums:** threads where people describe the problem or ask for a solution ("how do you deal with…", "is there a tool for…"). Start with the communities that the student named.
- **Competitor reviews:** G2, Capterra, Trustpilot, App Store, Product Hunt. Low ratings (1–3 stars) show the pain that competitors do not solve. High ratings show what people value.
- **X and LinkedIn posts** about the problem, where search works without a login.

### When a site blocks you

Reddit, X, G2 and Capterra frequently block plain web fetches. If this occurs:

1. **Use a browser tool** if the agent has one (Claude in Chrome, the built-in browser in the Claude desktop app, or the browser tools in Codex or Cursor). A real browser gets past most blocks, for example the blocks of G2 and Capterra. Some browser tools refuse some sites completely, for example Claude in Chrome with Reddit. In that case, go to step 2.
2. **No browser tool, or still blocked:** tell the student which sites you could not get access to. Ask them to paste in threads or reviews that they find themselves.
3. At the top of `public-quotes.md`, write the sites that you could not get access to. Then the ICP shows what data it does not have.

A browser can be signed in to the accounts of the student. Only read. Never post, comment, vote, follow or send a message to anyone.

### Rules

- Collect 30+ quotes. Copy each quote verbatim, with its link and date. Fetch tools that summarize pages can remove review dates or change the words. For review sites, read the page text in a browser if possible. If the page does not show a date, write "date not shown". Do not guess a date.
- Attribute by role, never by name: "insurance broker, Trustpilot review of Blinq", or "Trustpilot reviewer of Blinq" if the reviewer does not say what they do. Do not copy the names of reviewers.
- Do not collect quotes that do not describe a real situation ("this looks cool"). A quote without a role is acceptable. A quote without a situation is not acceptable.
- Quotes about competitors come from the customers of competitors. Write this in the ICP.

Save the quotes to `landing/research/data/public-quotes.md`, in groups by source.

## Filling in together

If the student chooses to fill in together, start from the survey answers or data they already have. Then interview them about their best customers. Ask about one SPICED part at a time. Ask for specific details:

1. **Situation:** "Think of three of your best customers. What do they do? What's their situation?"
2. **Critical Event:** "What happened right before they signed up? Why then and not a month earlier?"
3. **Pain:** "What were they using or doing before? What was wrong with it?"
4. **Impact:** "What changed for them after? Any numbers?"
5. **Decision:** "What almost stopped them from buying? Who else had a say?"

Save the answers to `landing/research/data/founder-interview.md`. In the ICP, label all data from this source as **assumption**.
