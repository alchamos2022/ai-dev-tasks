# The share image

A share image is the picture that shows when a person posts the link of the page on LinkedIn, X, Slack, iMessage or WhatsApp. People see it small, next to other posts, for about one second. Thus it has one message that a person reads at a glance.

## Canvas

- Write the canvas at 1200 by 630. The render script makes it 2400 by 1260, so that the text is sharp on a retina screen.
- The body is exactly 1200 by 630, with `overflow: hidden`. The render crops all that is outside.
- **Safe area:** keep the text and the logo at least 64px from each edge. WhatsApp and iMessage can crop the sides. Thus the headline stays in the middle 1000px.

## Brand

All colors, fonts and the logo come from `brand.md` and `landing/proof/`. Never take them from an example.

| Input | Use | If it is missing |
|---|---|---|
| The main color of `brand.md` | the eyebrow, one shape or line, or the full field of a bold card | ask the student |
| The background of `brand.md` | the field | the lightest neutral of `brand.md` |
| The text color of `brand.md` | the headline | near black on a light field, near white on a dark field |
| The logo (SVG, or PNG) | the top of the card, about 40px high | the product name as text, in the brand font |
| The heading font of `brand.md` | all text | the body font of `brand.md` |
| A product screen (optional) | the split and peek layouts | the centered layout |

- **Contrast:** the headline has at least 7:1 against the field, because people read it small. Other text has at least 4.5:1.
- **One field color.** One flat color of the brand. No gradient over the full card, and no busy photo behind the text.

## Type

- **Headline:** 56–72px, weight 700–800, line height about 1.05, letter spacing -0.02em. One or two lines, never three. If it wraps to three lines, make the words shorter first. Then make the size 4px smaller each time, never below 52px.
- **Eyebrow** (optional): 16–18px, bold, capitals, letter spacing +0.08em. Use the eyebrow style of `brand.md`. If `brand.md` has none, use the main color.
- **Subline** (optional): 24–28px, weight 500, in a muted color. One line.
- **Logo:** about 40px high. The headline is the loudest thing on the card.

## Words

- The headline is the H1 of `prototype.md`, or a shorter form of it with 8 words or fewer. It is the promise of the page, not the name of the product.
- If the H1 is longer than 8 words, the eyebrow can carry the part that says what the product is, for example "FREE DIGITAL BUSINESS CARD" above "In their phone before the handshake is over".
- The subline is one proof item of the Trust line, or a plain line that says what the product is. Use only numbers that the page shows.
- No "Learn more" and no URL. The platform already shows the domain.
- Bad: "Tidy: The Invoice Reminder Platform".
- Good: "Get paid without the awkward follow-up".

## Layouts

**Centered** (the default): the logo, the headline, the subline, in the middle of a flat field. It works with each brand.

**Split:** the headline on the left, and one product screen on the right that goes off the right edge (`data-bleed`). Show the most known corner of the product screen, not the full window made small. Use it when the page has a strong product screen.

**Peek:** the headline at the top, and a product screen that comes up from the bottom edge and goes off it (`data-bleed`). Use it when the product screen is the hero of the page.

The product screen can be a screenshot of `landing/proof/screenshots/`, or a part of the hero visual of `design.html`. Copy its HTML and CSS into the canvas.

## Examples from Landingfolio

The `get_og_images` tool of the Landingfolio MCP gives real share images of other sites, 12 for each page. Look at each image. Take from them the composition, the type size, the contrast and the quantity of text. Never take their words, logos, product screens or colors.

## Checks

1. **Squint test:** at 400px wide, the headline is easy to read, and the eye goes to it first.
2. **Crop test:** nothing important is closer than 64px to an edge. No letter or logo is cut.
3. **Two lines:** the headline has one or two lines.
4. **Font:** the render uses the brand font, not a fallback font. The render script tells you.
5. **Contrast:** the headline has at least 7:1 against the field.
6. **Size:** 2400 by 1260, and less than about 1 MB.

## Share tags

```html
<meta property="og:title" content="<the title tag>">
<meta property="og:description" content="<the meta description>">
<meta property="og:url" content="https://<domain>/<url>">
<meta property="og:image" content="https://<domain>/og-<page>.jpg">
<meta property="og:image:width" content="2400">
<meta property="og:image:height" content="1260">
<meta property="og:image:alt" content="<the headline of the card>">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://<domain>/og-<page>.jpg">
```

The URLs are absolute, with `https://` and the domain of `product.md`. The URL of the page comes from **URL** in `prototype.md`. Platforms keep an old image for a long time. Thus a new version of the image gets a new file name, for example `og-homepage-2.jpg`.
