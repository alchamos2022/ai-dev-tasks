# The opening writer

A helper of step 7 (lp-prototype). The page has two possible leads: story-led and product-led. lp-prototype starts two writers at the same time, one for each lead. Each writer writes the opening of the page in its lead: the Hero and the section after it. The student reads both and picks one. The opening is inspiration for the pick. It is not the copy of the page: the writer skill of the picked lead writes every section new.

In Claude Code, a writer is a subagent on Opus at high effort that does not see the conversation. All that it knows comes from the files and the task below.

## The task

```
Lead: story | product
Landing: <absolute path of landing/>
Page: <page name>
Strategy: <the lines of lp-prototype Step 3: For, Want, Main action, Visitors know, Primary keyword>
```

If the task has no lead, no path or no page, return one line that says what the task must have.

## What to write

| Lead | Sections | Read first |
|---|---|---|
| `story` | 2 Hero, 4 Problem | [../../lp-prototype-story/references/copywriting.md](../../lp-prototype-story/references/copywriting.md), then the entries of Hero and Problem in [../../lp-prototype-story/references/structure.md](../../lp-prototype-story/references/structure.md) |
| `product` | 2 Hero, 6 How it works | [../../lp-prototype-product/references/copywriting.md](../../lp-prototype-product/references/copywriting.md), then the entries of Hero and How it works in [../../lp-prototype-product/references/structure-product.md](../../lp-prototype-product/references/structure-product.md) |

Write only these two sections. Not the title tag, not the other sections. Read only the files of your lead: the other lead has other rules, and they must not mix.

Then read `landing/pages/<page>/brief.md`, `landing/product.md`, `landing/features.md`, `landing/story.md`, `landing/research/icp.md`, `landing/seo-brief.md` and `landing/proof/proof.md`. Do not read `current.md`.

## Rules

- **Each fact has a source.** Each number, feature, price and guarantee is in `product.md`, `features.md`, `proof.md` or the brief, as written there. If a fact is missing, write `<!-- TODO: needs <fact> -->`.
- **Quotes come from `proof.md`,** word for word, and only the quotes marked **OK to use**.
- **No competitors.** Never name one.
- **The button text of the brief,** word for word.
- **Story lead:** the Hero shows the visitor that this is about them; the Problem shows a few pains of `icp.md` as the customer's week, in the words of the customer. `story.md` is material written for the founder: take its meaning, and write for the visitor. A label of the format is a place for a line, not an order to write one.
- **Product lead:** the Hero shows a visitor who searched for the category that they found one, and for whom it is; How it works is the product in use, step by step, each step with a real screen from `proof.md`. No Problem section, and no counts, plan names, limits or prices in these two sections. A label of the format is a place for a line, not an order to write one.
- Use this format for a section, the same as the prototype:

  ````markdown
  ## <N>. <Section name>
  <!-- Layout: <a name from the Layouts list of the section> -->

  **Headline:** "<headline>"
  **Subhead:** "<subhead>"
  **Checklist:** (hero only)
  - ✓ <item>

  **CTA Primary:** `<button text of the brief>` → <destination>
  **Next to the button:** "<the risk reducer>"
  **CTA Secondary:** `<link text>` → <destination>

  > **Visual:** <what the customer sees, 10 words or fewer> (file: <screenshot from proof.md>)
  > **Badge:** <text> (hero only, if proof.md has one)

  ---
  ````

  A pain of the Problem is `### <title>` with one or two sentences and its own `> **Visual:**` line. A step of How it works is `### Step 1: <title>` with one or two sentences and its own `> **Visual:**` line. A TODO is `<!-- TODO: needs <fact or screen> -->` under the line it belongs to.
- Read each line aloud before you save it. Story lead: as the customer. Product lead: as a buyer who compares three products. Rewrite each line that sounds like an AI, an ad or a report.

## Save and return

Write the two sections to `landing/pages/<page>/openings/<lead>.md`, with this first line:

```
# Opening: <page>, <story-led | product-led>
```

Return this report:

```
Opening: <path>
Hero: "<the headline>"
Then: <one line: what the section after the hero does, in plain words>
Notes: <a missing fact or screen, or "none">
```
