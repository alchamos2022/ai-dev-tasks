# Polish checklist

Do the groups in this order. Each item has a bad and a good example. Put an item on the list only if the page has the problem.

## 1. Flow: from section to section

**Layout rhythm.** `check_design.py` flags two neighbours with the same `data-flow`.
- Bad: Problem and Solution both have the text on the left and the visual on the right. The eye goes down the same path two times, and the page feels like one long block.
- Good: Solution is mirrored. The text is on the right now, so the page has a zigzag.

**Background rhythm.** `check_design.py` flags two neighbours with the same `data-bg`. Also find two dark or strong sections after each other.
- Bad: Features and Pricing are both cream. The visitor does not see where one ends. Or: the dark How it works band comes right before the dark Final CTA.
- Good: Pricing gets the white surface. The dark bands have at least one light section between them.

**Section edges.** Each change from one section to the next is clear: another background, a line, or more space.
- Bad: the last card of Features is 24px above the eyebrow of Comparison.
- Good: each section has the section space of `brand.md` at the top and the bottom.

**Density.** A heavy section (a grid of 6 cards, a long visual) has a light section before or after it.
- Bad: Features (9 cards), Comparison (a table) and Pricing (3 cards) come one after the other.
- Good: a short testimonial or a one-line promise strip is a light section between them. If the prototype has no such section, tell the student. Polish does not add sections.

**CTA rhythm.** Each button of the main goal has the same label and the same style.
- Bad: the hero says "Start free", the middle says "Try it free", the end says "Get started".
- Good: the same label everywhere. If the labels differ in `prototype.md`, tell the student. Polish does not change words.

## 2. Consistency: the same thing looks the same

**Spacing.** One section space, one gap from eyebrow to H2, from H2 to body, and from body to button.
- Bad: 112px above Problem, 96px above Solution, 140px above Pricing.
- Good: all sections use one variable of the Base block.

**Type.** All H2s have one size, all eyebrows one style, all body text one size. A line of body text is at most about 70 characters.
- Bad: the H2 of How it works is 40px, the others are 48px. Two eyebrows are green text and three are gray pills.
- Good: one H2 size and one eyebrow style, from `brand.md`.

**Visuals.** All visuals share one radius, shadow, frame and crop (the `Visuals` block of step 11).
- Bad: the hero window has a large soft shadow, the Features cards have a hard border and no shadow.
- Good: one shadow and one radius for each kind of frame.

**Icons.** One icon set, one stroke width, one size for each use.
- Bad: outline icons in Features, filled icons in Pricing.
- Good: the same outline set everywhere.

**Buttons.** One primary style. A secondary button is clearly quieter than the primary.
- Bad: two button styles that are almost the same, so the visitor does not know the main action.
- Good: one dark primary button, and a secondary text link.

**Accent color.** The accent marks only the important things.
- Bad: green on eyebrows, icons, links, borders and the label in the visual. No item gets attention.
- Good: green on the one thing in each section that the copy talks about.

**Alignment.** All sections use the same container width and start on the same left edge.
- Bad: the text of Features starts 40px to the right of the text of Problem.
- Good: one container width from `brand.md`.

## 3. Details

**Headlines.** No word alone on the last line of a heading. Use `text-wrap: balance` on headings.

**Rows of cards.** If the texts of the cards in one row have almost the same number of lines, make the numbers the same.
- A difference of one line is almost the same. If the difference is two lines or more, do not remove words. The words are more important than the shape.
- Check the row at 1440px and at 1280px.
- Remove a word from the longest text, or use a shorter word. This is the only change of words that polish can do (see CRITICAL of `lp-polish`).
- Bad: in Problem, two cards have 3 lines of text, and the third card has 4 lines. The third card looks heavier, and the texts do not stop at the same height.
- Good: "When they're ready to call you next month, your number is somewhere in a junk drawer" becomes "When they're ready to call next month, your number is in a junk drawer". All three cards have 3 lines.

**Characters.** The same quotes, dashes, and formats for numbers, prices and dates everywhere.
- Bad: "$29/mo" in the hero and "29 USD per month" in Pricing.

**States.** Each button and link has a hover state and a visible focus state.

**Nav and Footer.** They use the type, the colors and the container of the page.

**The fold.** At 1440 by 900 and at 1280 by 720, the headline and the main button are visible without a scroll.
- Bad: at 1280 by 720, the hero visual moves the button below the fold.
- Good: the visual is smaller, or the button moves above the visual. This is a fix of space only. A new layout is a change round of `lp-hifi`.

## 4. Life: the page looks finished

Steps 10 and 11 often leave parts in black, white and gray. Then the page looks like a wireframe. Give these parts the color of the brand.

- Use only the tokens of `brand.md`: the accent, and soft tints of the accent.
- Make a tint with `color-mix(in srgb, var(--accent) 12%, transparent)`. Do not add a new hex.
- The rule of **Accent color** above stays. Put color on the important things only.

**Each section looks designed.** Look at each section alone, as a visitor. It must look made for this product, not like a default component.
- Bad: the FAQ has 14 questions in the heavy headline font, all closed, on thin gray lines with gray plus signs. It reads as a wall of 14 headlines. It has no brand color.
- Good: the questions use the body font at medium weight. The first question is open, so the visitor sees an answer. The plus sits on a soft tint of the accent. If this is not sufficient, the row is a `Redraw`: for example, the heading on the left and one column of questions on the right.

**Icons and checks.** An icon or a check is a small place for the brand color.
- Bad: the Pricing checks are thin black ticks. The Comparison checks have a soft teal circle. The page has two styles, and the Pricing list looks unfinished.
- Good: each check has an accent tick on a soft tint circle. All checks on the page are the same. The X on the other side stays gray.

**The card that the visitor must pick.** The recommended plan looks different from the other plans. A line alone is not sufficient.
- Bad: the Pro card has only a dark outline. Free and Pro look almost the same.
- Good: the Pro card has a soft tint of the accent as its background. Or it has an accent border and an accent label on its top edge.

**Color in the visuals.** A product screen has one or two details in the brand color. Examples are the cursor, the active field, the selected tab and a status label.
- Bad: three phone screens are black, white and gray. They look like placeholders.
- Good: the active field has an accent border and an accent cursor. The search field has a soft tint of the accent. The content of the visual stays the same.

**Gray areas.** Look at the full screenshot. Each screen height has a minimum of one point of brand color.
- Bad: from Problem to Pricing, only the photo in a text message has color.
- Good: the checks, the active fields and the recommended plan have the accent. The eye finds a point of color on each screen.
