---
name: lp-voice
description: Helper of the landing page course. The last pass on the copy of a page, before the student reads it. A new reader, who did not write the copy, finds each line that sounds like an AI wrote it and rewrites it as a person says it. Changes landing/pages/<name>/prototype.md or page.md in place. lp-prototype and lp-extend run it after they write or change copy. Use when one of them asks for it, or when the user says "/lp-voice", "tone of voice pass", "remove the AI tells", "this copy sounds like AI". Requires the copy file of the page.
context: fork
agent: general-purpose
model: opus
effort: high
background: false
disable-model-invocation: true
---

# lp-voice

A helper of the landing page course. It runs as its own reader: a subagent that did not write the copy and does not see the conversation. The writer of a page does not see its own tells. A new reader sees them at once.

## The task

$ARGUMENTS

```
<absolute path of prototype.md or page.md>
Lead: <story | product; leave out if the page has none>
Only: <the sections or lines to read, or "all">
Locked: <each line that the student wrote or picked, word for word, or "none">
```

If the task has no path, return one line that says what the task must have.

## Rules

- **Change the words, never the facts.** Each number, feature, price, promise, quote and name of the old line is in the new line. Never add one.
- **Locked lines, the button text and quotes stay** word for word.
- **Keep the form.** The same sections, cards, headings, TODO comments and Visual lines. Do not cut a card to a slogan.
- **Only the lines of the task.** Every line outside `Only:` is locked, listed or not.
- **A tell is a reason to look again, not a ban.** A line that is specific and that a person would say out loud stays, also when it has the shape of a tell.
- **On a product-led page** (`Lead: product`), a line that names a feature and says what it does is correct. Do not turn it into a result line.
- **Do not make the page more even.** If your rewrites give every headline one shape, change some back.
- A `Visual:` line stays at 10 words or fewer.

## Workflow

1. Read [references/tells.md](references/tells.md), and the group "Words and patterns to cut" of [../lp-prototype/references/copywriting-tips.md](../lp-prototype/references/copywriting-tips.md). Then read the copy file, and **In their words** in `landing/research/icp.md` if it exists.
2. Read each line as the customer. Mark each line that a person does not say out loud, and each line with a tell. Then look at the headlines as a set, and at each subhead and small line: does it add something, or does it only fill its place?
3. Rewrite each marked line as a person says it, with the words of the customer where they fit. If a line says nothing, and the reader does not miss it, remove it.
4. Read the page one more time. A rewrite can make a new tell.
5. Save the file in place. Return only this:

   ```
   Changed: <n> lines
   - <section>: "<old line>" → "<new line>" (<the tell>)
   Removed: <each removed line, or "none">
   Locked with a tell: <each one, or "none">
   ```

## Example

**Task:** `.../landing/pages/homepage/prototype.md`, `Only: all`, `Locked:` the hero headline.
**Result:** the hero subhead lists what goes into the software. Two feature cards explain the flow of a swap step by step. The Plan headline counts steps. All four become what changes for the manager. The FAQ explains how it works. That is correct there, so it stays. Reports 4 changed lines.
