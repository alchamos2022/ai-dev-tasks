---
name: lp-measure
description: Step 14, the last step of the landing page course. Adds measurement to the live page in the analytics tool of the student. Then the student can see if the page converts and where visitors leave it. At the end, it tells the student how to make the page better with the numbers. Optional. Use when the user says "/lp-measure", "set up tracking", "add analytics", "measure the page", "how do I know if it converts", or after lp-checks. Requires landing/pages/<name>/design.html.
disable-model-invocation: true
---

# lp-measure

Step 14 is the last step of the course. The page is done. Now the student must know if the page works. They must know how many visitors do the main action, and in which section visitors leave. This step adds that measurement in the tool of the student. It does not make a dashboard or a report.

This step is optional. The student decides.

## CRITICAL

- **Open:** say where they are first, in one line: "Step 14 of 14: measure". This is the last step.
- **Ask first.** Ask if the student wants measurement now. Ask which analytics tool they use. If they skip, close the course and stop.
- **Use the tool of the student.** Do not tell the student to change tools. If the student has no tool, recommend PostHog. Its free plan has events, funnels, heatmaps and session recordings. Other good tools are Google Analytics 4, Plausible, Umami and Fathom. Microsoft Clarity has heatmaps.
- **Use the docs of the tool.** Read the current docs of the tool, or use its MCP if you have one. Do not write the snippet from memory.
- **Do not put a secret key in the page.** A public project key in the snippet is correct. A secret API key must never go in `design.html`.
- **Do not change the page.** The words, the design and the effects stay as they are. Add only the snippet and the events.
- Never send, post or email a thing for the student. Do not make an account for the student.

## Workflow

```
- [ ] Step 1: Ask
- [ ] Step 2: Add the measurement
- [ ] Step 3: Tell the student how to make the page better
```

### Step 1: Ask

> This is step 14, the last step: measure. Your page is done. Now you must know if it works. You must know how many visitors click your button, and where they leave the page. I add this measurement in your analytics tool. This step is optional.
>
> Do you want this now? If yes, which analytics tool do you use? If you have none, I recommend PostHog. It is free for most pages.

### Step 2: Add the measurement

Add these four items. Use the same event names in each tool. Then the numbers have the same names everywhere.

1. **The snippet:** add the snippet of the tool to the page. Use its docs.
2. **The goal:** add the event `cta_click` to each button of the goal of step 1 (`landing/pages/<name>/brief.md`). Give the event the place of the button (`hero`, `pricing`, `final-cta`). If the goal is on another page (a checkout or a sign-up), count it on that page too.
3. **The sections:** add the event `section_view`, with the id of the section. Send it one time for each section, when the section shows on the screen. Then the student sees where visitors leave the page.
4. **The funnel:** make a funnel in the tool, from the page view, through the sections, to `cta_click`. If the tool has heatmaps or session recordings, turn them on.

Then test the measurement:

1. Open the page.
2. Click a button.
3. Make sure that the events show in the tool.

Tell the student what you added, in one short line for each item.

### Step 3: Tell the student how to make the page better

> Your page has measurement now. Return after about 2 weeks, or after about 1,000 visitors. Then do these steps:
>
> 1. Look at the funnel. Find the section where most visitors leave.
> 2. Change one thing in that section. Start with the largest problems, the hero and the offer. Do the small details last.
> 3. Make the change in `prototype.md` (step 7). Then run a change round of `lp-hifi` for that section.
> 4. If you have a lot of traffic, run an A/B test. Decide its length before you start it. If you have little traffic, compare 2 weeks before the change with 2 weeks after it.
> 5. Write each test and its result in `landing/pages/<name>/tests.md`. Also write the tests that lose. Then each test helps the next test.

Then close the course with a small celebration:

> 🎉 That's it, nice! Your page is done. Congrats.
>
> Look at what you made in 14 steps. You found the words of your customers, and your page talks in those words. Each promise on it has proof. It looks like your brand, it works on each screen, and now it shows you where visitors leave. Most pages never get this far.
>
> Take a minute and look at your page as a visitor. Then send the link to a friend, or post it. You built it, so show it.
>
> This is the end of the course. For your next page, run `/lp-new-page`. The research of your product stays, so the next page goes faster.

## Files

| Reads | Writes |
|---|---|
| `landing/pages/<name>/brief.md`, `landing/pages/<name>/design.html` | `design.html` (the snippet and the events only) |
