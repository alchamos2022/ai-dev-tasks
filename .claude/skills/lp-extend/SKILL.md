---
name: lp-extend
description: Makes another page of the site in the style of the landing page that the student made. Examples are a pricing page, an about page, a contact page, a blog article or a legal page. It reuses only the frame of the landing page: the nav, the footer, and a CTA or FAQ section with the same job. It designs all other sections new with the components of the kit, one at a time. It writes landing/pages/<name>/brief.md, page.md and design.html. It adds each new component to landing/brand.md. Use when the user says "/lp-extend", "make other pages in this style", "now make a pricing page", "an about page", "more pages for my site", or "a contact page that looks like my landing page". Requires landing/brand.md and at least one page with a design.html.
disable-model-invocation: true
---

# lp-extend

The course makes one landing page with a fixed structure. A site also has other pages: pricing, about, contact, articles and legal pages. These pages have no fixed structure. The job of the page gives the sections. This skill makes such a page in the style of the student.

The landing page is the kit. Its `design.html` has finished sections. The file `brand.md` has the tokens and the component rules. This skill reuses only the frame of the kit: the nav, the footer, and a CTA or FAQ section with the same job. It designs all other sections new, with the tokens and the components of the kit. Thus, the page looks like the same site, but each section and each picture is about the subject of this page. Each new component goes into `brand.md`. Thus, the kit gets larger with each page.

## CRITICAL

- If there is no `landing/brand.md`, stop: "No brand yet. Run `lp-brand`, step 9, first."
- If no `landing/pages/*/design.html` exists, stop: "No designed page yet. Make your landing page first, up to `lp-hifi`, step 10."
- If `landing/pages/<name>/` exists, tell the student which files it has. Continue from the first open step. Do not overwrite a file.
- **Use this skill only for pages that are not landing pages.** For a new landing page (an ad page, a launch page), use `lp-new-page`.
- **Each fact has a source.** Take prices, numbers, features and guarantees only from `product.md`, `features.md` and `proof/`.
- Do not invent a price, a number or a quote. If a fact is not available, write `<!-- TODO: needs <fact> -->`.
- **Take quotes and logos only from `proof/proof.md`.** Use a quote word for word. Use only a quote with the mark **OK to use**.
- **Write the text before the design.** Do not design a section before the student approves `page.md`.
- **Reuse only the frame.** Reuse the nav and the footer. Reuse a CTA or FAQ section only if its job on this page is the same. Design all other sections new.
- **Do not reuse a picture of the kit.** Each picture shows the subject of this page.
- **Copy a reused section 1:1.** Do not change its markup, classes or CSS. Change only the copy.
- If this page has more or fewer items (cards, questions, rows), copy or remove an item of the source, with its markup.
- **Design one new section at a time.** Do not design two new sections in the same round.
- **Use only the tokens of `brand.md`.** If the student wants a different color or font, change `brand.md` first.
- Do not send, post or email a thing for the student.

## Guide the student

The student does the course. Guide the student through this step. Do not do the work without the student.

- **Open:** Tell the student what this step does. It makes one more page of the site in the style of the landing page.
- **Ask one question in each message.** Give your recommendation first. Then ask.
- **Confirm before you act.** At each gate (the outline, the copy, each pick), wait for a yes.
- **Use simple words.** Write "the same footer as your homepage". Do not write CSS terms.
- **Opening files:** open a file for the student only when `landing/preferences.json` does not have `"openFiles": false`. When the student says not to open files, write that key and give the path in the chat from then on.
- **Close:** Tell the student what you made and what the kit has now. Tell the student how to make the next page.

## Orchestration

You run the skill. You talk to the student, and you control each gate. Keep this conversation short. Start a subagent for each large subtask. Give it the file paths and the task. The subagent does not see this conversation. Thus, give it each note of the student word for word. The subagent gives back a short result.

| Subtask | The subagent gets | The subagent gives back |
|---|---|---|
| Capture a live page (Step 1) | the URL, the path of `source.md` | the path, and the list of captured sections |
| Write the copy (Step 3) | `brief.md`, the outline, the input files | the path of `page.md`, the TODOs, the questions for the student |
| Voice pass (Step 3) | `lp-voice` with the path of `page.md`, `Only:` and `Locked:` | the changed lines |
| Build the reused sections (Step 4) | `page.md`, each source `design.html`, `brand.md` | the path of `design.html`, the sections on it, the copy that did not fit |
| Draw one new section (Step 4) | `lp-explore-design` with `explore <name> <section>`, and the notes of the student | the report of `lp-explore-design` |
| Add the pick (Step 4) | `lp-explore-design` with `add <name> <section> <the pick and the notes>` | the report of `lp-explore-design` |
| Check the full page (Step 5) | `design.html`, `brand.md`, the source `design.html` | the fixed seams, the screenshot paths, the problems that stay |
| Add to the kit (Step 6) | `design.html`, `brand.md`, the new sections | the new lines in `brand.md` |

If your tool cannot start a subagent, do the subtask in this conversation.

## Workflow

```
- [ ] Step 1: Job: the page, its one action, its content
- [ ] Step 2: Outline: reuse or new, for each section
- [ ] Step 3: Copy: write page.md
- [ ] Step 4: Design: reused sections, then each new section
- [ ] Step 5: Check: seams and screenshots
- [ ] Step 6: Add to the kit and close
```

### Step 1: Job

1. Find the repo root (`git rev-parse --show-toplevel`).
2. Make sure that the two requirements are true (refer to CRITICAL).
3. Read `landing/product.md` and the list of `landing/pages/`.
4. If the request does not make the kind of page clear, ask: "Does this page sell its own offer to its own visitors?"
   - If yes, it is a landing page. Stop. Tell the student to run `/lp-new-page`. That skill reuses the product research.
   - If no, continue.
5. Ask these questions, one question in each message:
   1. **Which page?** The name in lowercase with dashes: `pricing`, `about`, `contact`, `blog-late-invoices`.
   2. **The one action.** What must a visitor do on this page? Examples: pick a plan, send a message, go to the product.
   3. **The content source.** Where do the words come from?
      - **A live page:** Start a subagent. It captures the page to `landing/pages/<name>/source.md`.
      - **Code in the repo:** Get the route of the page. Read the text of the page from the code.
      - **The student:** The student gives the facts or the text.

For a live page, the subagent uses the method of Step 4 of `lp-new-page`:

- It runs `curl -sL <url>` and takes the text from the HTML, word for word.
- It does not use a fetch tool that makes a summary.
- If the page renders on the client side, it uses a browser tool.
- If no method works, it asks the student to paste the text.

Show the student the list of sections. Ask if a section is not on the list.

Tell the student what you will create, and wait for a yes. Then write `landing/pages/<name>/brief.md`:

```markdown
# Page brief: <name>

- **Kind:** extra
- **Main action:** <the one action, and the button text>
- **Content source:** <URL, code route, or "from the student">
- **Kit:** landing/pages/<page>/design.html
```

If two or more pages have a `design.html`, ask which page is the kit. If the student does not know, use `homepage`.

### Step 2: Outline

1. Read [references/pages.md](references/pages.md). Read it only in this step.
2. Find the row of the page. The row tells you what the page must answer.
3. Read the kit `design.html`, and make a list of its sections.
4. Make a list of the sections of the new page, in page order.

Each section answers one question of the row, or helps the one action. Give each section one of these marks:

- `reuse: <section> from <page>/design.html`, only for the nav, the footer, and a CTA or FAQ section with the same job.
- `new`, for all other sections, also when the kit has a similar section.

Show the outline to the student in one message, with one line for each section. Each new section needs one design round. Ask: "Is this the page? Do you want to add, remove or reuse a section?" Write the approved outline at the end of `brief.md`.

### Step 3: Copy

Start a subagent. It writes `landing/pages/<name>/page.md`. It reads these files:

- `brief.md`
- `source.md`, if it exists
- `product.md`, `features.md`, `story.md`, `research/icp.md` and `proof/proof.md`

If an input file is not available, the subagent writes without it. It writes the name of that file in **Based on**.

The format is the same as the format of `prototype.md` in `lp-prototype`. The sections are the sections of the outline:

```markdown
# Page: <name>

**Status: draft**

Based on: <files read, and what is missing>

- **Title tag:** <50–60 characters>
- **Meta description:** <150–160 characters>
- **URL:** /<slug>

## 1. <Section name> (reuse: <section> from <page>/design.html | new)

**Headline:** "<real headline>"
**Body:** "<real body>"
**CTA Primary:** `<button text>` → <destination>
> **Visual:** <what the visitor sees, 10 words or fewer>
```

Each **Visual** shows the subject of this page. Do not describe a picture of the kit.

The subagent uses these rules:

- Take the voice from `story.md`. Take the words of the customer from **In their words** in `icp.md`.
- The content of this page sets the number of items (cards, questions, rows). The kit does not set it.
- Do not add an item only to match the kit.
- Use a live page for the facts. Do not copy its wording.
- Read `../lp-prototype-story/references/copywriting.md` (or `../lp-prototype-product/references/copywriting.md` if the **Lead** line of the homepage prototype says product-led). It is the brief for the copy: write this page the way it describes.

When the subagent is done, run the voice pass. The writer does not see its own tells. Start a subagent. Tell it to read `../lp-voice/SKILL.md` and do the task. Give it the absolute path of `page.md`, the `Lead:` of the homepage prototype (`story` or `product`), `Only: all`, and under `Locked:` the button text and each line that the student wrote. It changes the file in place. If a new line lost a fact, put the fact back. The student reads the page only after this pass.

Show the student the path, each TODO, and each decision that only the student can make. Ask the student to read the page as a visitor. Change the page until the student says yes. After each change, run `lp-voice` on the changed lines only (`Only:` those lines). A line that the student wrote goes under `Locked:`. Then remove **Status: draft**.

### Step 4: Design

This skill has no lo-fi step. The brand and the layout rules exist.

1. **Build all the reused sections in one round.** Start a subagent. It makes `landing/pages/<name>/design.html` from the kit:
   - It uses the same head, fonts, `:root` block and Base block as the kit.
   - It copies each reused section 1:1 from its source. It changes only the copy to the copy of `page.md`.
   - For each new section, it puts an empty `<section id="<id>">` in the correct place. The id is the section name in lowercase, with dashes.
   - The page has exactly one `<h1>`, on the headline of this page. Do not keep the `<h1>` of the kit hero.
   - If the headline of the kit is an `<h2>`, change only the tag. Keep its class.

   Open the page for the student.
2. **Draw each new section, one at a time, in page order.** Start a subagent. Tell it to read `../lp-explore-design/SKILL.md` and do the task `explore <name> <section>`.
   - The subagent uses `page.md` in place of `prototype.md`.
   - It uses the style decisions in `design/picks.md` of the kit page.

   Open the explore file. Write each variant in one line, in simple words, with your recommendation. Ask: "Which one? You can mix them."
3. **Add the pick.** Start a subagent with the task `add <name> <section> <the pick and the notes, word for word>`.
   - It writes the row of the section in `design/picks.md` of this page.
   - If it gives back `Redraw`, do item 2 again with those notes.

   Then start the next new section.

If the student wants different words, change `page.md` first. Then change the section.

### Step 5: Check

Start a subagent. It examines the full page one time. It looks at the seams between the reused sections and the new sections:

- The space between the sections is the same as on the kit page.
- The backgrounds alternate. Two adjacent sections do not look like one block.
- The same element looks the same everywhere: buttons, cards, headings, numbers.

Then the subagent does these tasks:

1. It takes screenshots at 1440px and 390px wide with [lp-screenshot](../lp-screenshot/SKILL.md). It uses `--full-page --reduced-motion`.
2. It reads each PNG.
3. It fixes each problem: a horizontal scroll, text that is cut, a button lower than 44px.

Show the student the page. Ask: "Does this look like the same site as your landing page?" Fix each note.

### Step 6: Add to the kit and close

1. Start a subagent. It adds each new component to the **Components** section of `landing/brand.md`. It writes one line for each component, in the format of the lines in that section. Then the next page can reuse the component.
2. Run `npx @google/design.md lint landing/brand.md`.
3. In `landing/pages/<name>/design/picks.md`, add a line for the reused sections and their source.
4. If `picks.md` does not exist (no new sections), make it in the format of `lp-explore-design`.
5. Close:

> Done. Your <name> page is in `landing/pages/<name>/design.html`. It reuses <n> sections of your <kit> page, and it has <m> new ones. I added the new ones to `brand.md`, so your next page can reuse them too.
>
> Next: run `/lp-visuals`, step 11. It replaces the simple pictures with finished visuals. Then each step points to the next one, up to `/lp-measure`.
>
> For the next page, run `/lp-extend` again. For a new landing page, run `/lp-new-page`.

## Files

| Reads | Writes |
|---|---|
| `landing/product.md`, `features.md`, `story.md`, `research/icp.md`, `proof/`, `brand.md`, the kit `landing/pages/<page>/design.html` and `design/picks.md`, a live URL or a code route | `landing/pages/<name>/brief.md`, `source.md` (live page only), `page.md`, `design.html`, `design/explore/`, `design/picks.md`; new components in `landing/brand.md` |

## Examples

**User says:** "/lp-extend now make a pricing page" for Tidy, after the homepage.
**Result:**
- The student names the page `pricing`, with the action "pre-order". The student gives the content.
- The outline reuses Nav, FAQ, Final CTA and Footer from `homepage/design.html`. It has two new sections: the plans, and a table that shows what each plan includes.
- The copy takes the $12 price from `product.md`. It has a TODO for the refund rule, because no file has one.
- The agent builds the reused sections in one round. Then it does one round of three variants for each new section, one after the other.
- The check finds a gap above the FAQ that is too small, and fixes it. The plan table goes into `brand.md` as a component.

**User says:** "make an about page in this style", with a live about page at /about.
**Result:**
- A subagent captures the live page to `source.md`, with 4 sections.
- The outline reuses Nav, Final CTA and Footer. It has three new sections: the hero with a photo of the founders, the founder story and the reason to trust.
- The copy uses the founder story in `proof.md` and the voice of `story.md`.
- Each new section gets one round, one after the other. After the check, the new components go into `brand.md`.
