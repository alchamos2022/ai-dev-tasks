---
version: alpha
name: <Product> brand
description: <one line: the feel of the brand, for example "warm, plain and confident, with one bold accent">
colors:
  primary: "<the main brand color>"
  main-action: "<the color of the main button of the brief; it can be the primary color>"
  on-main-action: "<text on the main button>"
  ink: "<headlines and body text>"
  muted: "<secondary text, captions>"
  background: "<page background>"
  surface: "<cards and panels>"
  line: "<borders and dividers>"
  accent: "<one highlight color, if the brand has one>"
  dark: "<background of dark bands, for example the numbers row and the final CTA>"
typography:
  display:
    fontFamily: <family>
    fontSize: <the size of the hero headline>
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: -0.02em
  h2:
    fontFamily: <family>
    fontSize: 40px
    fontWeight: 700
    lineHeight: 1.1
  h3:
    fontFamily: <family>
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.3
  lede:
    fontFamily: <family>
    fontSize: 19px
    fontWeight: 400
    lineHeight: 1.5
  body:
    fontFamily: <family>
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: <family>
    fontSize: 13px
    fontWeight: 600
    lineHeight: 1.4
rounded:
  sm: 6px
  md: 12px
  lg: 20px
  full: 9999px
spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 48px
  section: 96px
components:
  button-main:
    backgroundColor: "{colors.main-action}"
    textColor: "{colors.on-main-action}"
    rounded: "<the radius of the brand's buttons>"
    typography: "{typography.label}"
  card:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
  badge:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
---

# <Product> brand

Source: <the repo files, the live site and the extraction tool, or the Landingfolio picks and the direction the student chose>. Confirmed on the hero of `landing/pages/<name>/wireframe.html`, rendered in `landing/brand/hero.html`.

## Overview

<Three to five sentences: the people that the brand talks to, the feel (for example calm or loud, full or spacious, warm or cool), and the one rule to use when no token applies. Take the feel from **Who they become** and **Voice** in the story, never from the features.>

## Colors

<One line for each color: the name, the value and the role. Add the hard rules, for example "Primary is only for the main action" or "No gray text on the dark band".>

## Typography

<The font families and the reason for them. Then one line for each level: where to use it.>

## Layout

<The width of the content, the space between sections, the grid for card rows, and how the layout changes on mobile.>

## Elevation & Depth

<Flat or raised. The elements that have a shadow, and the shadow value.>

## Shapes

<The corner radius of buttons, cards, badges and images, and the shape language (soft, sharp, pill).>

## Components

<Buttons (the main button of the brief, `button-main`, and the secondary button), the line next to the button, cards, badges, section labels, the icon style and the image style (photos or illustrations, crops, backgrounds).>

### Landing page sections

<How each section of the course structure looks in this brand: the hero and its proof badges, the trust line, the card rows, the bento, the dark band, the comparison, the pricing tiers, the FAQ and the final CTA.>

### CSS starter

```css
:root {
  /* One custom property for each token above. Then a plain HTML page shows the brand. */
}
```

## Do's and Don'ts

- Do <a rule that keeps the page on brand>.
- Don't <a pattern that the student rejected, or that is not on brand>.

### Prompt for any agent

> <One paragraph that an agent can read before it designs a page in this brand: the feel, the fonts, the colors and their roles, the shapes and the three most important rules.>
