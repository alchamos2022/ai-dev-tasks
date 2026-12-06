# The story-led page

A page in the course has one of two leads. The **story-led** page opens with the problem of the customer, then the solution, then the plan, with proof around them. (The product-led page has its own list of sections in `lp-prototype-product`; the student picks the lead in `lp-prototype`.) This file is the list of sections of the story-led page: what each one is for and where its content comes from. How each section is worded is the writer's call.

Pages differ in their offer, their traffic and their copy, not in their sections, because the wireframe and the design find the sections by number. Do not add a section, except those on the **Added sections** line of the brief (see the end of this file). Leave one out only for the reason in its entry, and write which section and why under **Left out**.

Each section except Nav and Footer has a list of **Layouts**. The first one is the default. Under the heading of each section, write one layout comment with a name from its list, for example `<!-- Layout: cards -->`. The wireframe reads that name, and the body takes the form of the layout: paragraphs for `prose`, one `###` card for each pain for `cards`.

The page is mostly visual. Each section except Nav, Trust line, Numbers, Comparison, Pricing, FAQ and Footer has a visual, and in a card layout each card has its own. A `Visual:` line is a note for the designer, so keep it to what the customer sees, in 10 words or fewer. Where the visual is the product, use a real screen from `proof.md`.

The main button is in the Nav, the Hero, after Features, in Pricing and in the Final CTA, with the same text each time.

## 1. Nav

The logo, links to How it works, Pricing and FAQ, and the main button. For ad traffic: only the logo and the main button.

## 2. Hero

**For:** the visitor sees in the first screen that this is about them, what they get, and what to click.

**Content:** the character and what they want, from the story. The main button with what lowers the risk next to it, the secondary link if the story has one, and a visual of the real output or a real screen from `proof.md`. A short checklist and up to two proof badges are there if they earn the space. For ad traffic, the promise of the ad is here. No price.

**Layouts:** `split` (text left, visual right), `centered` (text above, visual below).

## 3. Trust line

**For:** a reason to trust a name the visitor has not heard before.

**Content:** one proof item from `proof.md` (a rating or a dated number) and the logos marked "yes". No button or link. When the logos are good (names the visitor knows, enough to fill a row), the logos alone are the Trust line: a logo cloud with one short label above it, and no proof item.

**Left out when:** `proof.md` has no rating, no dated number and no logos.

**Layouts:** `strip` (the proof item with the logos in one row), `logo-cloud` (good logos only, with a short label).

## 4. Problem

**For:** the visitor recognises their own situation.

**Content:** the problem of the story, shown as the customer's week: a few concrete pains from `icp.md` and `competitors.md`, in the words of the customer. The pains are about the customer's situation, never about other products, and a feature further down answers each one. How much room it gets follows **Visitors know**: full for problem-aware visitors (ads, social), short for solution-aware visitors (search), one line for product-aware visitors (a warm list).

**Layouts:** `cards` (one card for each pain, with its own visual), `prose` (short paragraphs next to one visual).

## 5. Solution

**For:** the turn of the page: it does not have to be this way.

**Content:** the **Success** of the story that answers the problem above it, and who helps. A wide visual of the result. No features, no button.

**Layouts:** `statement` (one large centered line, with a wide visual under it).

## 6. How it works

**For:** the way from here to there looks short.

**Content:** the **Plan** steps of the story, the same number, in order.

**Layouts:** `cards` (one card for each step, with a visual of that step above its title), `timeline` (steps from top to bottom, each next to its visual).

## 7. Promise strip

**For:** the objections that stop a visitor, answered at a glance.

**Content:** a few short promises that `features.md` or `proof.md` supports. No button.

**Left out when:** fewer than 3 promises have support.

**Layouts:** `cards` (a small card for each promise, with an icon), `strip` (one row of short promises).

## 8. Features

**For:** proof that the product does what the story said.

**Content:** the messaging pillars of the story: usually 4 to 6 live features from `features.md`, by the names that file uses, each one answering a pain from the Problem. The visual of each is the screenshot that `proof.md` lists for it. The section ends on the main button.

**Layouts:** `bento` (cards of different sizes, each mostly visual), `rows` (one feature for each row, visual left and right in turn).

## 9. Showcase

**For:** success, shown.

**Content:** the product in real use: real output or the results of customers, from the screenshots and examples in `proof.md`, each with a short caption that says whose it is or what it shows. Never a mock-up or an invented example.

**Left out when:** `proof.md` has no real output or customer example.

**Layouts:** `before-after` (pairs of before and after), `gallery` (many examples together).

## 10. Numbers

**For:** authority.

**Content:** 3 to 5 dated numbers from `proof.md`.

**Left out when:** there are fewer than 3 dated numbers.

**Layouts:** `stat-row`.

## 11. Comparison

**For:** life with the product next to life without it.

**Content:** the product against the old way (paper, a spreadsheet, doing it yourself, doing nothing, other tools by type), row by row, as facts. The material comes from the **Transformation** of the story and the alternatives in `competitors.md`. It is the only section that mentions other products, and it never names one.

**Layouts:** `two-columns` (a with card with ✓ items and a without card with ✗ items), `table` (rows with a with and a without column).

## 12. Testimonials

**For:** other customers saying it in their own words.

**Content:** quotes from `proof.md` marked **OK to use**, word for word, with name and role. If a quote is marked **Ask first**, keep the section with a `<!-- TODO -->` until the permission comes.

**Left out when:** `proof.md` has fewer than 2 real customer quotes marked **OK to use** or **Ask first**. One quote alone does not make a section; leave it out and name it under **Left out**.

**Layouts:** `cards` (quote cards side by side), `single` (one large quote above the others).

## 13. Pricing

**For:** what it costs and what the catch is, with nothing in small print.

**Content:** the offer of this page from `brief.md`: plans, prices, trial, guarantee. The main button with what lowers the risk. The secondary link of the brief as a quiet text link.

A plan is a short list, because a visitor compares the plans at a glance and a long list reads as a wall. The page above already showed what the product does, so a plan does not repeat it. List what decides the choice: what this plan gives that the other does not, and the limits that a buyer would be angry to find later. Join small items into one line, and leave the rest to the FAQ.

**Layouts:** `tiers` (plans side by side), `single-card` (one plan).

## 14. FAQ

**For:** the questions a visitor really asks before they start.

**Content:** the objections of `icp.md` and the questions of `seo-brief.md` that no other section answers. The answer comes first; the limits are admitted.

**Layouts:** `accordion`, `two-columns`.

## 15. Final CTA

**For:** the end of the story, and one last easy way in.

**Content:** why this matters, or what success looks like, from the story. The main button of the hero again, and a visual of the result.

**Layouts:** `banner`.

## 16. Footer

Links: the secondary link of the brief, the other pages of the product, legal.

## Added sections

Some kinds of product need a section that this list does not have: a course page has an outline of the course and a part about the author. `lp-prototype` looks for them on similar pages, the student picks them, and the brief names them on its **Added sections** line. Write those, and no others.

- **Number and place:** 17 and up. The section stands after the section that the line names. The other sections keep their numbers.
- **Layout:** the block of a section that it looks like, with the name of that section: `<!-- Layout: faq · accordion -->` for the modules of a course, `<!-- Layout: problem · prose -->` for a part about the author. The body takes the form of that block.
- **Content:** the rules of each other section. Each fact is in `product.md`, `features.md`, `proof.md` or the brief, and what is missing gets a `<!-- TODO -->`.
- **Page plan:** name each one under **Added**, with its place.
