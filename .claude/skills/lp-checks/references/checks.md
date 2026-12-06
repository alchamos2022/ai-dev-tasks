# Final checks

Each checker does its part of this file. Many items have a bad and a good example. Put an item in the table only if the page has the problem.

## 1. Search

**One H1, and headings in order.** The page has one H1. Each section headline is an H2, and a card title is an H3.
- Bad: the hero headline is a `div`, and the Pricing headline is the only H1.
- Good: the hero headline is the H1. The section headlines are H2s.

**The H1.** The H1 tells a stranger what the product is, or it holds the primary keyword of `seo-brief.md`, or a close form of it. If it does neither, write 3 new options in the `checks.md` part **H1 options**:
- Make each option from the one-liner and the desire of the hero in `story.md`, in the voice of `story.md`, with the primary keyword or a close form of it.
- Each option reads as the customer talks. The keyword never bends the line. No option has a tell of `../../lp-voice/references/tells.md`.
- Write the current H1 first, as the option to keep. Then recommend one option, with one reason.
- The hero H1 never has more than 3 lines. If the picked H1 has more lines at a width, make the font size of the H1 smaller at that width, until it has 3 lines.
- Bad: "Free Digital Business Card: Saved Before the Handshake Ends". The keyword sits in front of the line with a colon.
- Good: "A free digital business card, in their phone before the handshake ends". The keyword is part of the promise.

**Title and meta description.** The title tag (50–60 characters) and the meta description (150–160 characters) hold the primary keyword. They make the same promise as the H1. If one must change, write 2 options for it.

**The page compared with the pages that rank.** Find the 5 pages that rank first for the primary keyword. Use the keyword tool of `../lp-seo/references/data.md`, or a web search. Read the text of each page. Then make this table:

```
| Term | This page | Top 5 (median) |
|---|---|---|
| digital business card | 4 | 9 |
| QR code | 6 | 7 |
```

Use the primary keyword and 5–10 terms that the top pages and `seo-brief.md` use. The counts are information, not a target. The problem is a topic that 4 or 5 of the top pages cover and this page does not.
- Bad: the fix puts "digital business card" in 5 more sentences, to match the median.
- Good: 4 of the 5 top pages answer "Does the QR code expire?", and this page does not. The fix is a new FAQ item.

**The questions of the SEO brief.** Each question under **Questions** in `seo-brief.md` has a plain answer on the page.

**Technical.** The page has a canonical tag with its own URL and no `noindex`. The `<html>` tag has `lang`. Each content image has an `alt` text that says what it shows. A decoration image has `alt=""`. A link text tells where the link goes.
- Bad: `alt="image1"`, and three links that say "Learn more".
- Good: `alt="Maria's card on a lock screen, with a QR code"`.

## 2. AI answers

AI assistants quote a page that answers plainly, in text, with the same facts everywhere.

**The first sentence answers.** The first sentence of each FAQ answer gives the answer. The rest of the answer explains it.
- Bad: "Great question! Many people ask us about this. The truth is that it depends."
- Good: "No. Your QR code never expires, also on the free plan."

**What the product is.** Near the top, one plain sentence says what the product is and who it is for. An AI assistant uses that sentence when a person asks "What is <product>?".

**Structured data.** The `<head>` has JSON-LD for the organization, for the product (`SoftwareApplication` or `Product`, with the price of `product.md` as an offer), and `FAQPage` with the questions and answers of the page, word for word. The structured data holds only facts that are on the page.

**The facts are text.** The price, the plans, the trial and what the product is are text in the HTML. They are not only in an image, in an SVG drawing, or in text that a script writes.

**The same facts everywhere.** The name, the price, the plan names and the length of the trial are the same in the copy, the structured data, the title and `product.md`.
- Bad: Pricing says "14-day trial", the FAQ says "two weeks free", and `product.md` says 7 days.
- Good: "7-day trial" in each place.

## 3. Speed

**Lighthouse.** Serve the `landing/` folder on a local port (for example `python3 -m http.server`). Then run Lighthouse on the page, for a phone:

```
npx -y lighthouse http://localhost:<port>/pages/<name>/design.html --only-categories=performance --form-factor=mobile --output=json --output-path=lighthouse.json --chrome-flags="--headless"
```

If Lighthouse cannot find Chrome, set `CHROME_PATH` to the Chromium of Playwright. A local file gives other times than the live site. Use the list of problems of the report, not the score.

**Image weight.** Measure the width at which each image shows, at 1440px and at 390px. Use `lp-screenshot` with `--widths 1440,390 --images` (`node ../lp-screenshot/scripts/screenshot.mjs`, from the folder of `lp-checks`). It writes the sizes to `images-<width>.json`. Each image file is at most 2 times that width. Photos are WebP or AVIF, at a quality of about 75–80. Write the weight of the page before and after the fix.
- Bad: the hero photo is a 3000px PNG of 2.4 MB, and it shows at 560px.
- Good: a 1120px WebP of 120 KB, with a 600px version in `srcset` for phones.

**No layout shift.** Each `<img>` has `width` and `height`, or a CSS `aspect-ratio`. Then the page does not jump when an image comes in. If the CSS of an image sets its width and an `aspect-ratio` but no height, the fix also adds `height: auto` to that CSS. If it does not, the `height` attribute wins, and the image gets taller.

**First screen first.** The images below the first screen have `loading="lazy"`. The largest image of the first screen has `fetchpriority="high"`, and no `loading="lazy"`.

**Fonts.** The page loads only the font weights that it uses. The font link has `display=swap` and a `preconnect` to the font host.

**Scripts.** Each script has `defer` or `async`, or it is at the end of `<body>`. A script of another company (a chat, a tracker) never blocks the first paint.

## 4. Sharing

**Share tags.** The `<head>` has `og:title`, `og:description`, `og:url`, `og:image` (1200 by 630, an absolute URL) and `twitter:card` with the value `summary_large_image`. Without them, a link on LinkedIn, X or in a message shows no picture.

**Share image.** If the page has no share image, the fix is a new share image from `lp-share-image`. The Kind of the row is `image`.

**Icons.** The page has a favicon and an `apple-touch-icon`.

## 5. Links and buttons

**Each button goes to the correct place.** Each button of the main goal goes to the destination of `brief.md`. No link has `href="#"` or an empty `href`. A link to a section of the page goes to an `id` that exists.

**No dead links.** Open each link to another page. Each one gives a page, not a 404.

**The offer is the same as in checkout.** The prices, the plans and the trial on the page are the same as in `product.md` and in the checkout of the product.

## 6. Last read

**Errors.** No typos. One spelling everywhere (US or UK). The same number everywhere (a price, a count of reviews).
- Bad: "3,480+ reviews" in the hero and "3,500 reviews" in the FAQ.

**Leftovers.** No `TODO` comment, placeholder text, "Lorem ipsum", `data-stand-in`, `example.com` or test link. The copyright year is the current year.

**Tells.** Read the page against `../../lp-voice/references/tells.md`: a list of all that the product does, a process headline, a slogan formula, a subhead that only fills its place, every headline in one shape. A tell is a reason to look at a line again, not a fault by itself: a line that is specific and that a person would say out loud stays. On a product-led page (the **Lead** line of `prototype.md`), a line that names a feature and says what it does is correct. Each real tell is a `words` row, with the new line as the fix.

**Labels.** Each button or link that shows only an icon has an `aria-label`. Each form field has a label. These are attributes only: they do not change the look of the page.
