# Data mining

Finds the patterns in the data of the student and writes `landing/research/findings.md`. The goal: find who the best customers are, and why they bought, in their own words.

## Contents

- Prepare the data
- Numbers: who converts
- Words: why they bought
- Combine the two
- Write findings.md

## Prepare the data

1. List all files in `landing/research/data/`. For each file, look at the columns and some rows.
2. For more than a few dozen rows, use a script (Python with pandas, or a tool that the agent has). Count the data. Do not estimate by eye.
3. **Survey with different questions** than the six in collect.md: before you tag answers, make a table. In the table, show each question and the SPICED part that it covers (or "none"). Show the table to the student and put it in findings.md. If no question covers a part, keep that part empty. Do not use other answers to fill it.
4. **Analytics:** if more than one event can mean "purchase" or "signup", list these events. Ask the student which event counts. Do not guess.
5. If the survey answers and the analytics users both have a user ID, match them by user ID. Most survey exports have no ID. In that case, compare at group level (the channels that people say they came from vs the channels that analytics shows). Tell the student that you did this.
6. Do not put names or emails in the chat or in `findings.md`.

## Numbers: who converts

From analytics, find:

- Visitors and conversion rate by traffic source: which sources bring people who really sign up or buy?
- Conversion by landing page, country and device.
- The content that converted visitors looked at before they converted (pages, pricing, examples).

Look for groups that are different. For example: one source converts at two times the rate of another source, or one country makes half of the buyers.

## Words: why they bought

Read each survey answer (or public quote) and tag it:

| Tag | Survey question |
|---|---|
| Situation: role or type of business | 1 |
| Critical Event: what made them look at that moment | 2 |
| Pain: the problem | 3 |
| Impact: what changed | 4 |
| Decision: why they chose this over alternatives, and what almost stopped them | 5 |
| Objection or complaint | 6, and all other places where it occurs |

Then put the tags into themes and count them: "Client deadline: 14 of 40". For each theme, keep the 2–3 strongest verbatim quotes. These quotes are specific and vivid, and they use words that a customer really uses.

**Multiple-choice answers count, but they are not the words of the customer.** The founder wrote the options. Use these answers for the counts, but never as quotes. If most answers are multiple choice and the open-text answers are few or short, tell the student. Then collect real quotes from the reviews of the product and from public research (collect.md) before you write the ICP.

## Combine the two

In this part, the real ICP becomes visible. Compare the words with the numbers:

- Which situations (roles, business types) come from which sources, and which situations convert best?
- Do different situations have different triggers and pains? If yes, these are the segments.
- Is there a group that buys a lot but has a clear, different pain? Such a group is frequently the best segment for a page.

If a group is in the data but the founder does not know about it, tell the student. Do the same for a group that the founder knows about but that is not in the data. Ask the student about the group.

## Write findings.md

```markdown
# Research findings

## Based on

- <file>: <what it is, how many rows or answers, date range>

## Numbers

<Short table or bullets: visitors and conversion rate per source, page and country.>

## Themes

| Theme | SPICED | Count | Strongest quote |
|---|---|---|---|

## Segments we see

- <Segment>: <who, how many, what makes them different, value>

## Surprises and gaps

- <What doesn't match the student's expectations, and what data is missing>
```

Give the sample size in all places where it is important. 12 answers is a hint, not a fact.

**Only the founder's answers** (filled in together, no survey or public quotes): there is nothing to count. Do not include the Numbers section. In the Themes table, write "founder" in place of a count. Never estimate counts or percentages.

**Public quotes only** (no survey or analytics): in the Numbers section, write only one line that says there is no survey or analytics yet. In Themes, the counts are counts of quotes ("5 of 46 quotes").
