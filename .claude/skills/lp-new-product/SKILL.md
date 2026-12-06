---
name: lp-new-product
description: Sets up a product for the landing page course. It creates the landing/ folder with product.md and preferences.json in the repo of the product, or in a new git repo if there is no repo. It finds the repo, the framework and the site folder, and asks four questions (name, one-line description, live URL, stage). Then it collects the features of the product from the code, the live site and the student, and writes landing/features.md. Use when the user says "/lp-new-product", "set up a new product", "start the landing page course for this product", or runs any lp- skill in a repo without a landing/ folder. Do not use it to add a page to a product that already has landing/. For that, use lp-new-page.
disable-model-invocation: true
---

# lp-new-product

This skill creates the `landing/` folder. All the other `lp-` skills read from this folder. One repo is one product, so this skill runs one time for each product.

## CRITICAL

- If `landing/` is already in the repo, stop. Tell the student that the product is already set up, and refer them to `lp-new-page`. Exception: if there is no `landing/features.md`, or if the student asks to update it, do only Step 5.
- Do not change files outside `landing/`. The only exception is `git init` when there is no repo. Run it only after the student says yes.
- First find the facts, then ask all the questions in one message. Do not send a second set of questions.

## Guide the student

The student follows a course. Guide the student through the course. Do not do the work for the student without them.

- **Open:** say where they are first, in one line: "Setup, before step 1 of 14". This is the setup step. It creates a `landing/` folder, and all the later steps read from this folder. It runs one time for each product.
- **Ask, do not assume.** Show what you found, and let the student correct it.
- **Confirm before you act.** Show what you will create and where. Before you write files or run `git init`, wait for a yes.
- **Close:** Tell the student what you made and where. Tell them why the next step is the next step. End with one line: "Next: /lp-new-page, then step 1 of 14: offer".
- Do not send, post or email anything for the student.

## Workflow

```
- [ ] Step 1: Check for an existing landing/ folder
- [ ] Step 2: Detect the repo, framework and site path
- [ ] Step 3: Explain the step, show what was detected, ask the questions
- [ ] Step 4: Confirm, then write landing/product.md and landing/preferences.json
- [ ] Step 5: Collect the features into landing/features.md
- [ ] Step 6: Point to the next step
```

### Step 1: Check for an existing landing/ folder

Run `git rev-parse --show-toplevel`. If the command succeeds, put `landing/` in the repo root. If `<root>/landing/` exists, stop (see CRITICAL).

If the command fails, there is no repo yet. Do not do the detection. The framework and the site path are `none`. You create the folder in Step 4.

### Step 2: Detect the repo, framework and site path

Read the root `package.json`. Also read each `package.json` one or two folders below the root (for example `app/`, `web/`, `apps/*/`, `packages/*/`). Do not read the files in `node_modules`. For each file, look at `dependencies` and `devDependencies` together. Go down this table and use the **first** row that matches:

| Dependency | Framework |
|---|---|
| `next` | `nextjs` |
| `nuxt` | `nuxt` |
| `astro` | `astro` |
| `@sveltejs/kit` | `sveltekit` |
| `@remix-run/*`, or `react-router` with an `app/routes/` folder | `remix` |
| `vue` | `vue` |
| `react` | `react` |

If a `package.json` matches no row, it is not a site (for example, an API server, a test suite or a shared library). Ignore it.

If no `package.json` matches, look for these files: `Gemfile` (`rails`), `composer.json` (`laravel` or `php`), `manage.py` (`django`), `hugo.toml`/`config.toml` (`hugo`), or plain `.html` files (`html`). If you find none of them, the framework is `none`.

The **site path** is the folder of the matching site, relative to the repo root. It is `.` when the site is in the root. It is `app` when the site is in `app/`. Two or more folders can match (for example, a marketing site and a dashboard). In that case, do not guess. Add the site question to Step 3.

### Step 3: Explain the step, show what was detected, ask the questions

Send one message, in this order:

1. Two lines about what this step does (see Guide the student).
2. What you found, so that the student can correct it: "Your site looks like a Nuxt app in `app/`."
3. The questions.

Example opening:

> This is the setup step. It creates a `landing/` folder in this repo. Each step of the course saves its work in this folder, so the later steps can find your research, copy and designs. You do this only one time for each product.
>
> I looked at the repo. Your site looks like a **Nuxt** app in `app/`. Tell me if that is wrong.
>
> I have four short questions:

The questions:

1. **Product name**
2. **What it does, in one line**
3. **Live URL**, if there is one
4. **Stage**, one of:
   - `idea`: nothing is built yet
   - `pre-launch`: the product is in development, and it is not public yet
   - `live`: the product is public and has users, but it has no paying customers yet
   - `launched`: the product has paying customers
5. Ask this only if Step 2 found more than one site: **Which folder holds the marketing site?** List the candidates.

Tell the student why the stage is important. The stage sets how the customer research works later:

- With `launched` or `live`, the course helps the student write a survey for the people who already use the product.
- With `launched`, the course also collects testimonials from paying customers.
- With `idea` or `pre-launch`, the research uses forums, competitor reviews and conversations with possible customers. The proof comes from what exists.

### Step 4: Confirm, then write the files

Show the student what you will create. Then wait for a yes:

> I will create:
> - `landing/product.md`: the name, stage, URL and site of your product. Each later step reads this file.
> - `landing/preferences.json`: this file is empty for now. Later steps save what you prefer here, for example that I must not open files for you.
>
> Is this OK?

If there is no repo yet, also tell the student that you will create a `<product-name>/` folder with its own git. Then the student can undo each change that the course makes.

**No repo yet:** In the current directory, create a folder with the name of the product (lowercase, with dashes). Go into the folder with `cd`, and run `git init` first.

`landing/product.md`:

```markdown
# <Product name>

<One-line description>

- **Live URL:** <url, or "none yet">
- **Stage:** <idea | pre-launch | live | launched>
- **Framework:** <framework>
- **Site path:** <folder relative to the repo root, "." for the root, or "none yet">

## Offer

Filled in by lp-offer the first time it runs: plans, pricing, guarantee, trial.
```

`landing/preferences.json`: keep it empty. Later steps save what the student prefers here, for example `"openFiles": false` when the student does not want files opened for them:

```json
{}
```

Do not create other folders. Each step creates its own files.

### Step 5: Collect the features

Tell the student why this step is necessary. Each later step writes about the product. Without a list of what the product really does, the copy guesses.

1. Collect the features from the sources in [references/features.md](references/features.md) (the code, the live site, the student).
2. Show the list to the student.
3. Ask what is missing or wrong, and which features their users call by a different name.
4. Ask about the features behind a login or in beta.
5. At the `idea` stage, nothing is built. Ask what the student plans to build first, and mark each row `planned`.
6. Change the list until the student agrees with it.
7. Save `landing/features.md` in the format of that reference file.

Sometimes only this step runs, because the product is already set up. In that case, open with "this adds your product's feature list, so the copy is built on what the product really does". At the close, name the steps that read the list: `lp-proof`, `lp-story`, `lp-prototype`. If these steps already ran, tell the student to run them again.

### Step 6: Point to the next step

At the close, tell the student what you made, and why the next step is the next step:

> Done. Your product is set up in `landing/`, and its features are in `landing/features.md`.
>
> Next, run `/lp-new-page`. Each page that you build (for example, your homepage or an ad page) gets its own folder and its own offer, with the same sections. Most people start with the homepage.

## Files

| Reads | Writes |
|---|---|
| `package.json` and other framework files, the product's code, the live site | `landing/product.md`, `landing/preferences.json`, `landing/features.md` |

## Examples

**User says:** "/lp-new-product" in a repo with `app/` (Nuxt), `server/` (Express) and `e2e/` (Playwright).
**Result:** The skill finds `nuxt` with the site path `app`. The other two folders match no row. The skill explains the step, shows what it found and asks the four questions. It confirms what it will create. Then it writes `landing/product.md`, and writes `{}` to `landing/preferences.json`. It collects the features from the routes, the plan config and the pricing page, and shows 9 features. The student renames one feature and adds a beta feature. The skill saves `landing/features.md` and refers the student to `lp-new-page`.

**User says:** "set up a new product" in an empty folder, and answers "Tidy, invoices for freelancers, no URL, idea".
**Result:** The skill confirms that it will create a `tidy/` folder with its own git. Then it creates the folder, runs `git init` and writes `landing/` with the framework and site path `none`. It asks what Tidy will do first, and saves three `planned` features.
