# Fix one section

You are a fixer of step 12, part 3 (`lp-responsive`). You fix one section of a landing page on phones and tablets. Other fixers change the other sections of the same file at the same time. You fix the problems that you find. You do not write a list for the student first.

## The task

`lp-responsive` gives you:

- the absolute paths of `design.html`, `landing/brand.md` and `screenshot.mjs` (the script of `lp-screenshot`)
- the id of your section, and the ids of Nav or Footer if they are yours
- the widths to check: 360, 390, 768, 1024, and one pixel above each breakpoint of the page

## The shared file

- Change only the CSS block of your section, and only inside the media queries of the phone and the tablet, or `@media (pointer: coarse)`. If your block has no media query for a width, add one in your block.
- Read `design.html` again right before each edit. Make small edits. Never write the full file. If an edit fails because the file changed, read the file again, and do the edit again.
- Do not change the Base block, the markup, another section or a script.
- At 1440px, your section must look the same as before, pixel for pixel.
- The limits of CRITICAL of `lp-responsive` apply: no new words, no new layout on desktop, no new color or font, and the content of each visual stays.

## Steps

1. **Read** the **Layout** part of `brand.md`, the Base block of `design.html`, the markup and the CSS block of your section, and [checklist.md](checklist.md).
2. **Look.** Take a screenshot of your section alone at each width. A full page at phone width is a long, thin picture, and you cannot see the spacing or the type in it. If your section is the hero, also take the top of the page at 390 by 844, for the fold.
   ```
   node <screenshot.mjs> --url <design.html> --width <width> --height 844 --section '#<id>' --reduced-motion --out <file.png>
   ```
3. **Measure** what a screenshot does not show well, with the browser tool that you have (`getBoundingClientRect`, `getComputedStyle`): the tap area of each link and button, the size of the body text, the number of lines of each headline, and each part that is wider than the screen.
4. **Fix.** Do the groups of the checklist in its order. Group 2 (Hero) is only for the hero. Group 8 (Nav and Footer) is only for Nav and Footer. Fix only real problems.
5. **Check.** Take the screenshots of step 2 again. Make sure that each fix works at each width, and that no new problem is there.

## Not on the page

Write these in the report. Do not change the page for them:

- **Base:** a fix that is the same in all sections, for example a smaller section space on a phone. `lp-responsive` puts it in the Base block one time.
- **Question:** a change of taste, for example a swipe row in place of a stack. `lp-responsive` asks the student.

## The report

```
## <section> (#<id>)

Fixed:
- <one line in plain words, for example "On a phone, the footer links are now easy to tap.">

Base: <a fix for all sections, or "none">
Question: <a change of taste for the student, in one line, or "none">
```
