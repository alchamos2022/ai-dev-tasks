# The proof library

This is the format of `landing/proof/proof.md`. The copy and the visuals use items from this file. Thus each item tells which claim it supports.

## Rules

- Each item has a source: a file, a link with the date that you read it, or "(founder)".
- Copy quotes exactly. Attribute them by role, never by name. The student adds names and photos on the page for the quotes that they have permission for.
- Each quote has its permission tag: **OK to use** or **ask first**.
- Round down each number, and give each number a date.
- Do not write headlines or page copy. Later steps do this.

## Template

```markdown
# Proof library: <product>

Based on: <what was read: survey answers, reviews, analytics, database, date>

## Claims

| # | Claim | Proof | Status |
|---|---|---|---|
| 1 | <claim> | <quotes 2, 5; number 1; screenshot booking-page.png> | found / weak / missing |

Toned down: <original claim> → <what the proof backs> (<why>)
Cut: <claim> (<why>)

## Testimonials

> "<quote>"
> <role>, <source>, <date> · **OK to use** / **ask first** · Claim <#> / objection "<objection>"

## Numbers

| Number | What it counts | Source | Date |
|---|---|---|---|
| 12,000+ | <what> | <PostHog / database query / student> | <date> |

## Founder story

- **Why I built it:** <their words>
- **My own result:** <their words>
- **Background:** <checkable facts>

## Numbers about the problem

- <fact> (<link>, <date>)

## Risk reversal

<guarantee, trial or free plan from product.md>

## Logos

| File | Company | OK to show |
|---|---|---|
| logos/<company>.svg | <name> | yes / ask first |

## Screenshots

| File | What it shows | Claim |
|---|---|---|
| screenshots/<name>.png | <what> | <#> |

## Missing

- <what's still needed, for which claim, and how to get it>
```
