#!/usr/bin/env node
// Screenshot a web page, a section, a specific element, or the viewport — using
// headless Chrome. Drives the locally-installed Google Chrome via playwright-core
// (no bundled-browser download). Prints the saved PNG path on the last stdout line.
//
// Usage:
//   node screenshot.mjs --url <url> [target] [render] [browser] [output]
//   --url also takes an absolute file path (/abs/path/design.html -> file://...).
//
// TARGET — what to capture (pick at most one; --selector wins if several given):
//   (none)               The current viewport (above-the-fold).
//   --full-page          The entire scrollable page.
//   --selector <css>     One exact element (button, nav, card, .hero, #footer …).
//   --section  <value>   Smart match, resolved in this order:
//                          1. integer N  -> the Nth <section> (1-based)
//                          2. CSS-looking -> used as a selector (starts with . # [ or has > ~)
//                          3. otherwise   -> heading text; captures the enclosing
//                                            <section>/<article>/<main> (or --container)
//   --container <css>    When matching by heading text, capture this ancestor instead.
//   --each <css>         Every element that matches, one PNG each, in one page load.
//                        --out is then a folder; files are <width>-<id or n>.png.
//
// Before each capture, lazy images load, and the script waits up to 10 s for the
// images that show. A hidden image (display: none at this width) is not awaited.
//
// RENDER:
//   --device <name>  Preset: mobile | tablet | desktop (sets width/height/scale).
//   --width  <px>    Viewport width        (default 1280)
//   --height <px>    Viewport height       (default 800)
//   --scale  <n>     Device scale factor   (default 1; 2 for a crisp retina image)
//   --reduced-motion Render with prefers-reduced-motion: reduce, so animations
//                    show their end state instead of an empty start state.
//   --wait   <v>     Extra wait before shot: integer ms, or a CSS selector to await.
//   --pad    <px>    Padding around a section/element clip (default 0)
//   --widths <list>  Several widths in one run, for example 1440,1024,768,390.
//                    --out is then a folder; files are <width>-<target>.png.
//   --images         Also write images-<width>.json next to the PNG: for each <img>,
//                    its file, the size it shows at, the size of the file, and if it loaded.
//
// BROWSER:
//   --channel <name> chrome | msedge | chromium  (default chrome, then chromium)
//   --headed         Show the browser window (default headless)
//   --cdp <wsUrl>    Attach to an already-running Chrome via CDP instead of launching
//                    one. Reuses that browser's cookies/session (logged-in pages).
//
// OUTPUT:
//   --out <path>     Where to write the PNG (default: system temp dir, timestamped).
//
// Based on the screenshot skill of danny.md (CC BY-NC 4.0). Changes for the
// landing page course: --reduced-motion, --each, --widths, --images, the lazy-image
// load, file paths as --url, scale 1, and a fallback to Playwright's Chromium when Google Chrome is not installed.

import { chromium, devices } from 'playwright-core';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

// width/height/scale presets for --device. Explicit --width/--height/--scale override.
const DEVICE_PRESETS = {
  mobile: { width: 390, height: 844, scale: 3, isMobile: true },
  tablet: { width: 820, height: 1180, scale: 2, isMobile: true },
  desktop: { width: 1280, height: 800, scale: 2, isMobile: false },
};

function parseArgs(argv) {
  const flags = new Set(['--full-page', '--headed', '--reduced-motion', '--images']);
  const out = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (flags.has(a)) { out[a.slice(2)] = true; continue; }
    if (a.startsWith('--')) { out[a.slice(2)] = argv[++i]; continue; }
    out._.push(a);
  }
  return out;
}

function safeSlug(s) {
  return (s || 'page').toString().toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 40) || 'page';
}

function defaultOutPath(url, label) {
  const host = (() => { try { return new URL(url).hostname; } catch { return 'page'; } })();
  const stamp = new Date().toISOString().replace(/[:.]/g, '-');
  return path.join(os.tmpdir(), `${safeSlug(host)}__${safeSlug(label)}__${stamp}.png`);
}

function looksLikeSelector(v) {
  return /^[.#\[]/.test(v) || /[>~]/.test(v) || /^[a-zA-Z][\w-]*[.#\[]/.test(v);
}

async function resolveTarget(page, { selector, section, container }) {
  if (selector) return { locator: page.locator(selector).first(), how: `element "${selector}"` };
  if (section == null || section === '') return null; // page-level capture

  if (/^\d+$/.test(String(section))) {
    const idx = parseInt(section, 10) - 1;
    return { locator: page.locator('section').nth(idx), how: `section #${section}` };
  }
  if (looksLikeSelector(String(section))) {
    return { locator: page.locator(String(section)).first(), how: `element "${section}"` };
  }

  // Heading-text match -> enclosing block.
  const heading = page.getByRole('heading', { name: String(section), exact: false }).first();
  if (await heading.count()) {
    if (container) {
      const c = page.locator(container, { has: heading }).first();
      if (await c.count()) return { locator: c, how: `heading "${section}" inside "${container}"` };
    }
    const sectionAncestor = heading.locator('xpath=ancestor-or-self::*[self::section or self::article or self::main][1]');
    if (await sectionAncestor.count()) return { locator: sectionAncestor.first(), how: `section containing heading "${section}"` };
    return { locator: heading.locator('xpath=..'), how: `parent block of heading "${section}"` };
  }

  // Last resort: any element whose text matches.
  const byText = page.getByText(String(section), { exact: false }).first();
  if (await byText.count()) {
    const anc = byText.locator('xpath=ancestor-or-self::*[self::section or self::article][1]');
    if (await anc.count()) return { locator: anc.first(), how: `section containing text "${section}"` };
  }
  throw new Error(`Could not find anything matching "${section}". Try --selector "<css>" for an exact element, or --section <N> for the Nth <section>.`);
}

async function applyWait(page, wait) {
  if (!wait) return;
  if (/^\d+$/.test(String(wait))) { await page.waitForTimeout(parseInt(wait, 10)); return; }
  await page.waitForSelector(String(wait), { timeout: 15000 }).catch(() => {});
}

// Lazy images below the fold never load in a screenshot. Load them all, scroll the
// page once for content that loads on scroll, then wait only for the images that
// show: a hidden image never loads, and must not stop the run.
async function loadImages(page, scroll) {
  await page.evaluate(async ({ scroll, timeout }) => {
    for (const img of document.images) if (img.loading === 'lazy') img.loading = 'eager';
    if (scroll) {
      for (let y = 0; y < document.documentElement.scrollHeight; y += innerHeight) {
        scrollTo(0, y);
        await new Promise((done) => setTimeout(done, 50));
      }
      scrollTo(0, 0);
    }
    const shown = [...document.images].filter((img) => img.getClientRects().length && !img.complete);
    await Promise.race([
      Promise.all(shown.map((img) => new Promise((done) => {
        img.addEventListener('load', done, { once: true });
        img.addEventListener('error', done, { once: true });
      }))),
      new Promise((done) => setTimeout(done, timeout)),
    ]);
  }, { scroll, timeout: 10000 });
}

async function imageSizes(page) {
  return page.evaluate(() => [...document.images].map((img) => {
    const box = img.getBoundingClientRect();
    return {
      src: img.currentSrc || img.src,
      alt: img.alt,
      shown: img.getClientRects().length > 0,
      width: Math.round(box.width),
      height: Math.round(box.height),
      fileWidth: img.naturalWidth,
      fileHeight: img.naturalHeight,
      loaded: img.complete && img.naturalWidth > 0,
    };
  }));
}

async function main() {
  const a = parseArgs(process.argv.slice(2));
  if (!a.url || a.help || a.h) {
    console.error('Required: --url <url>. See the file header for all options.');
    process.exit(a.url ? 0 : 2);
  }

  const dev = a.device ? DEVICE_PRESETS[String(a.device).toLowerCase()] : null;
  if (a.device && !dev) {
    console.error(`Unknown --device "${a.device}". Use: mobile | tablet | desktop.`);
    process.exit(2);
  }
  const width = parseInt(a.width || (dev && dev.width) || 1280, 10);
  const height = parseInt(a.height || (dev && dev.height) || 800, 10);
  const scale = parseFloat(a.scale || (dev && dev.scale) || 1);
  const isMobile = dev ? dev.isMobile : false;
  const channel = a.channel || 'chrome';
  if (String(a.url).startsWith('/')) a.url = 'file://' + a.url;
  const label = a.selector || a.section || (a['full-page'] ? 'full' : (a.device || 'viewport'));
  const outPath = a.out || defaultOutPath(a.url, label);

  let browser, context, ownsBrowser = true;
  try {
    const ctxOpts = { viewport: { width, height }, deviceScaleFactor: scale };
    if (a['reduced-motion']) ctxOpts.reducedMotion = 'reduce';
    if (isMobile) {
      ctxOpts.isMobile = true;
      ctxOpts.hasTouch = true;
      if (devices['iPhone 13']) ctxOpts.userAgent = devices['iPhone 13'].userAgent;
    }

    if (a.cdp) {
      browser = await chromium.connectOverCDP(String(a.cdp));
      ownsBrowser = false;
      context = browser.contexts()[0] || await browser.newContext(ctxOpts);
    } else {
      try {
        browser = await chromium.launch({ channel, headless: !a.headed });
      } catch (e) {
        // No Google Chrome: try the Chromium of Playwright, unless a channel was asked for.
        if (!a.channel) browser = await chromium.launch({ headless: !a.headed }).catch(() => null);
        if (!browser) throw new Error(
          `Failed to launch Chrome (channel "${channel}"). Install Google Chrome, or run ` +
          `"npx playwright install chromium" in the skill's scripts/ folder and pass --channel chromium.\n` +
          `Underlying error: ${e.message}`
        );
      }
      context = await browser.newContext(ctxOpts);
    }

    const page = context.pages()[0] || await context.newPage();
    // --widths: one browser, one pass for each width. --out is then a folder.
    const widths = a.widths ? String(a.widths).split(',').map((w) => parseInt(w, 10)) : [width];
    const dir = a.widths || a.each
      ? (a.out || path.join(os.tmpdir(), `${safeSlug(new URL(a.url).hostname)}__${Date.now()}`))
      : path.dirname(outPath);
    fs.mkdirSync(dir, { recursive: true });

    for (const w of widths) {
      await page.setViewportSize({ width: w, height }).catch(() => {});
      await page.goto(String(a.url), { waitUntil: 'networkidle', timeout: 45000 }).catch(async () => {
        // networkidle can hang on sites with long-polling; fall back to load.
        await page.goto(String(a.url), { waitUntil: 'load', timeout: 45000 });
      });
      await applyWait(page, a.wait);
      await loadImages(page, !!(a['full-page'] || a.each));

      if (a.images) {
        const file = path.join(dir, `images-${w}.json`);
        fs.writeFileSync(file, JSON.stringify(await imageSizes(page), null, 2));
        console.error(`Images: ${file}`);
      }

      if (a.each) {
        // One PNG for each element that matches.
        const els = await page.locator(String(a.each)).all();
        if (!els.length) throw new Error(`Matched 0 elements for "${a.each}".`);
        for (const [i, el] of els.entries()) {
          const id = (await el.getAttribute('id')) || String(i + 1);
          const file = path.join(dir, `${w}-${safeSlug(id)}.png`);
          await el.scrollIntoViewIfNeeded({ timeout: 10000 }).catch(() => {});
          await el.screenshot({ path: file });
          console.log(file);
        }
        console.error(`Captured ${els.length} elements of ${a.url} at ${w}x${height} @${scale}x`);
        console.error(`Saved:  ${dir}`);
        continue;
      }

      const file = a.widths ? path.join(dir, `${w}-${safeSlug(label)}.png`) : outPath;
      let target = null;
      if (!a['full-page']) {
        target = await resolveTarget(page, { selector: a.selector, section: a.section, container: a.container });
      }

      let how;
      if (target) {
        const el = target.locator;
        if (!(await el.count())) throw new Error(`Matched 0 elements for ${target.how}.`);
        await el.scrollIntoViewIfNeeded({ timeout: 10000 }).catch(() => {});
        const pad = parseInt(a.pad || '0', 10);
        const box = pad > 0 ? await el.boundingBox() : null;
        if (box) {
          await page.screenshot({
            path: file,
            clip: { x: Math.max(0, box.x - pad), y: Math.max(0, box.y - pad), width: box.width + pad * 2, height: box.height + pad * 2 },
          });
        } else {
          await el.screenshot({ path: file });
        }
        how = target.how;
      } else {
        await page.screenshot({ path: file, fullPage: !!a['full-page'] });
        how = a['full-page'] ? 'full page' : 'viewport';
      }

      const dims = `${w}x${height}${dev ? ` (${a.device})` : ''} @${scale}x`;
      console.error(`Captured ${how} of ${a.url} — ${dims}`);
      console.error(`Saved:  ${file}`);
      console.error(`Open:   file://${file}`); // cmd/ctrl-clickable in most terminals
      console.log(file); // last stdout line = the full absolute PNG path
    }
  } catch (err) {
    console.error(`screenshot error: ${err.message}`);
    process.exit(1);
  } finally {
    try { if (context && ownsBrowser) await context.close(); } catch {}
    try { if (browser && ownsBrowser) await browser.close(); } catch {}
  }
}

main();
