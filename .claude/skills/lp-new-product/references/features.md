# features.md

This file lists the features of the product, one row for each feature. The data comes from what exists. Each later step reads this file:

- `lp-proof` finds proof and screenshots for each feature.
- `lp-story` builds the plan from it.
- `lp-prototype` selects the feature blocks and writes their copy from it. It also checks each feature claim against it.

## Where to look

Examine each source that exists, in this order:

1. **The code**, if this repo is the product: routes and pages, plan and pricing config, feature flags, UI components, settings screens, integrations, and limits in the code (counts, file sizes, quotas).
2. **The live site**: the homepage, the pricing page, the features pages, the docs or help center, and the changelog.
3. **The data that is already in `landing/`**: the offer in `product.md`, and the founder answers in `story.md` and `proof.md`. Give the file as the source.
4. **The student**: for the features behind a login, the features in beta and, at the idea stage, the features that the student plans to build.

## Rules

- **Name:** Use the name that users use. Do not use an internal name or a marketing name ("Save contact", not "SmartSave").
- **What it does:** Write one concrete sentence about what the user does or gets. Include the limits and the numbers ("First 3 leads per card on Free, unlimited on Pro").
- Each feature must have a source. Do not guess a feature.
- The code, the live site and `product.md` can be different. The difference can go in either direction: a claim that the code does not support, a feature or limit that the site does not mention, or a different number. If you find a difference:
  1. Tell the student.
  2. Ask the student which is correct.
  3. Record the answer in the row or under **Limits**.
  4. If `product.md` is wrong and the student agrees, update `product.md`.
- If users see small items as one thing, put them in one feature (three templates are one row, "Templates").
- Do not include the internal parts that users never see (auth, logging, the database).

## Format

```markdown
# Features: <product>

Based on: <sources checked, and what couldn't be checked>

| Feature | What it does | Plan | Status | Source |
|---|---|---|---|---|
| <name> | <one concrete sentence> | <Free / Pro / all> | <live / beta / planned> | <file path, URL or "student"> |

## Integrations

- <tool>: <what the integration does> (<source>)

## Limits

- <what the product doesn't do, or caps> (<source>)
```
