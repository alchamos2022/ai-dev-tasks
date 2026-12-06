# Logos and screenshots

The agent gathers these assets itself. Then it shows the student one overview to confirm. These are raw assets. Step 12 makes the finished visuals of the page.

## Logos

Use logos only for `launched` and `live` products. Use them only if the customers include companies or schools that a visitor recognises.

1. **Find the companies.** If the student gives their OK, count customers by email domain in the database. Use a read-only query (`group by` domain, counts only). Skip free email providers (gmail.com, outlook.com…). Survey answers to "What do you do?" can also name companies. Never save the list of emails. If there is no database, ask the student which customers a visitor recognises. Or use the logos that are already on the live site.
2. **Pick 4–8** companies that the visitors of the page recognise. Prefer companies that match the ICP.
3. **Get each logo** from the company's own site. Use the brand page or the press page if the site has one. If not, use the logo file in the homepage header. Prefer SVG. Save it as `landing/proof/logos/<company>.svg` (or `.png`).
4. **Ask** the student which logos they can show. Many companies do not let another site show their logo without permission. The student decides.

## Screenshots

1. **Write a shot list.** Make one shot for each claim that a screen can prove, and one shot for each main feature in `features.md`. Examples: "Results page after one upload" (claim: ready in 2 hours). "Week view with a full calendar" (claim: no double bookings).
2. **Take the shots that you can:**
   - Public pages of the live product: open them in the browser.
   - The local app: take the shots if the app runs, or if the student starts it.
   - Save each shot as a PNG at desktop width. Use a tool that writes files: the browser of the agent if it can save screenshots, or [lp-screenshot](../../lp-screenshot/SKILL.md) from the folder of `lp-proof` (`node ../lp-screenshot/scripts/screenshot.mjs --url <url> --width 1440 --height 900 --out <file>`; the first time, run `npm install` in `../lp-screenshot/scripts`). If no tool can save a file, put the shot on the list of the student.
3. **Skip** each screen that shows the names, emails or photos of real customers. The exception is a screen that is already public on the product's own site (a section with customer examples). The student takes the other shots with demo data.
4. Save each shot as `landing/proof/screenshots/<what-it-shows>.png`.

## The overview

Show one list before you save anything to `proof.md`:

```
Logos (4): Northside Vets, Paws & Co, ... → which may you show?
Screenshots (3 taken): booking-page.png → claim 1, ...
For you to add (2): week-calendar.png (behind login) → claim 3, ...
```
