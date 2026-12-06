# Responsive checklist

Do the groups in this order. Each item has a bad and a good example. Fix an item only if the page has the problem.

## 1. Fit

**No horizontal scroll.** At each width from 360 to 1440px, the page is as wide as the screen.
- Bad: at 360px, the Pricing price is wider than the screen, so the full page moves sideways under the thumb.
- Good: the price is smaller on a small phone, and the page never moves sideways.

**Between the breakpoints.** A layout works at each width, not only at 390, 768 and 1024px.
- Bad: at 1000px, the two Comparison cards are still side by side, and each line wraps to four lines.
- Good: below 1100px, the cards stack, or the columns get more space.

## 2. Hero

**The fold.** On a phone of 390 by 844, the headline, the subhead and the main button are visible without a scroll.
- Bad: the hero visual comes before the button, so the button is on the second screen.
- Good: the text and the button come first, then the visual. Or the visual is lower, so the button stays on the first screen.

## 3. Tap

**Tap areas.** Each button and link has a tap area of at least 44 by 44px, and two tap areas do not touch.
- Bad: the footer links are 24px tall and 8px apart, so a thumb hits the wrong one.
- Good: each link has more padding, so its tap area is 44px tall. The text stays the same size.

## 4. Type

**Text size.** Body text is at least 15px on a phone. Small print (a label, a date) is at least 12px.
- Bad: the Features text is 13px, so the visitor must zoom in.
- Good: the body size of `brand.md` on a phone.

**Headlines.** On a phone, a headline has 2 or 3 lines, with no word alone on its last line.
- Bad: the Solution headline is 40px and has 6 lines on a 360px phone.
- Good: the headline size of `brand.md` for a phone, so it has 3 lines.

**Line length.** On a tablet, a line of body text is at most about 70 characters.
- Bad: at 768px, the subhead runs across the full width in two long lines.
- Good: the subhead has a maximum width.

## 5. Space

**Padding on top of padding.** On a phone, text has one layer of side space, not two or three.
- Bad: a card with 32px padding sits in a sheet with 24px padding in a section with 20px padding. The text is 230px wide on a 390px phone.
- Good: on a phone, the card loses its own padding or its frame, and the text uses the full width.

**Section space.** On a phone, sections are closer together than on desktop, with the phone value of `brand.md`.
- Bad: 112px between all sections on a phone, so the visitor scrolls through empty cream.
- Good: 64px on a phone.

## 6. Long stacks

**A row of peer cards.** On a phone, a row of cards of the same kind (plans, steps, quotes, features) that stacks into a column of more than about two screens becomes a swipe row. The next card shows a little at the edge, so the visitor sees that the row continues.
- Bad: three plans stack into one column, and the visitor scrolls three screens to compare them.
- Good: the plans are a swipe row, with the next plan showing at the edge.
- Not: a row where the visitor must read all items in order (the steps of How it works, two lists that the visitor compares line by line). Then a short stack is better.

## 7. Visuals

**The key detail.** On a phone, each visual shows the one detail that its copy talks about, at a size that you can read.
- Bad: the invoice list is scaled down to 40%, so "Paid" is 6px tall.
- Good: the visual is cropped to the row with "Paid", at full size.

**Below the visual.** On a phone, no visual is so tall that the next section starts on the third screen.

## 8. Nav and Footer

**Nav.** On a phone, the nav has only the logo and the main button, on one line.
- Bad: the nav links wrap to a second line, and the button is cut off.
- Good: the links are hidden on a phone. The button is smaller than the hero button.

**Footer.** On a phone, the links stack or wrap in clear groups, with the tap areas of group 3.
