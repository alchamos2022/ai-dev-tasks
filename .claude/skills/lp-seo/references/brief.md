# The SEO brief

This is the format of `landing/seo-brief.md`. The page structure and the copy read it. Thus it must be short enough to read in one minute. It must also be clear, so that an agent that writes copy knows which words to use and which questions to answer.

## Rules

- Every number has its source: tool, country and month. "1,900/mo (Ahrefs, US, Sep 2026)". Without a tool, write "no data".
- **Based on** tells what was used. **Gaps** tells what to do about the missing items. "No Search Console" shows one time only, under **Gaps**, with the fix.
- Name existing keyword data (a repo file, a Search Console export) under **Based on**. If a number is different from that data, add a note.
- Write one **Keywords** block for each page that organic search feeds.
- Keep **Status: draft** at the top until the student reads the brief and agrees.
- No copy: no headlines, titles, meta descriptions or FAQ answers.
- Keep the brief to one screen for each page. If it becomes longer, move the candidates to `landing/research/data/`. They do not go here.

## Template

```markdown
# SEO brief: <product>

**Status: draft**

Based on: <files read, the tool used (country, month), and what's missing>

## How to use this brief

- The **primary keyword** goes in the title tag, the meta description and the URL. On the page, it goes in once, where a customer would say it. It never bends a headline.
- Every question under **Questions** gets a plain answer on the page: the FAQ, or a sentence or two in the section that covers it. The page has fixed sections, so a question or a definition never gets a section of its own.
- A synonym of the primary keyword goes on the page once, where it reads naturally. That is often an FAQ answer.
- Refresh the numbers <month, 6 months from now> or when the page goes live.

## Keywords: <page name>

**Primary:** <keyword> — <volume> (<tool, country, month>), difficulty <n>, <intent>
Why: <one line>

## Questions

| Question | Source | Found | Who answers it today | Shape of the winning answer |
|---|---|---|---|---|
| "<question>" | ICP: Objections | searched / asked | <domain, domain>; AI Overview: yes / no / not checked | <list / definition / price range / how-to> |

## Gaps

- <what the data couldn't answer, and how to get it: a keyword tool, Search Console, another country>
```

## Checks before saving

- Each search page has one primary keyword, and the keyword reads naturally in a sentence.
- Every number has a tool, country and month, or says "no data".
- Every question has a source. The list contains all the top objections from the ICP.
- The questions use the words of the customer.
- The file contains no copy.
- **Based on** names the tool, the country and all missing items.
