#!/usr/bin/env python3
"""Fact check for a design.html: the hard rules that a script can check.

It checks facts, not taste. It gives no score and blocks nothing; the agent
reads each finding and decides. Checks:

- copy: each line of copy in prototype.md (or page.md, for a page of
  lp-extend that has no prototype.md) (headlines, subheads, card titles
  and bodies, list items, buttons, the line next to the button, questions and
  answers) is in the element of design.html whose id is the section name,
  word for word. Case, spaces, punctuation and markup are ignored.
- colors: each hex color in design.html is a color of brand.md. A color inside
  a stand-in drawing can be correct; the agent decides.
- images: the same image in more than one section, so one face does not
  carry the whole page
- sections: the sections of prototype.md that design.html does not have yet
- stand-ins: each element marked data-stand-in, which step 11 replaces
- flow: each section has data-flow (center, visual-left, visual-right, grid)
  and data-bg (the brand.md color token of its background). Two neighbours
  with the same layout or the same background make the page read as one
  long block. A section inside another section (the Trust line in the hero)
  is part of that section, so it needs no tags of its own.

Usage:
    python3 check_design.py landing/pages/homepage/design.html

No third-party dependencies. Python 3.8+.
"""

import hashlib
import re
import sys
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path

FLOWS = {"center", "visual-left", "visual-right", "grid"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
SKIP = {"style", "script", "template"}


def read(path):
    return path.read_text(encoding="utf-8") if path.exists() else ""


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def norm(text):
    """Only letters and digits, so markup, quotes and line breaks do not count."""
    return re.sub(r"[\W_]+", "", text.lower())


def unquote(text):
    return text.strip().strip('"“”').strip()


def unlink(text):
    """A line can end in its link target (`→ https://…`, `→ #faq`, `→ pricing`), which is not copy."""
    return re.sub(r"\s*→\s*\S+$", "", text)


def unstep(text):
    """A chapter heading can start with its number (`Step 2: Build next week`), which the design shows as a badge."""
    return re.sub(r"^\w+ \d+:\s*", "", text)


def copy_lines(body):
    """The reader-facing lines of one prototype section."""
    out = []
    for line in re.sub(r"<!--.*?-->", "", body, flags=re.S).splitlines():
        line = unlink(line.strip())
        if not line or line.startswith(">") or line == "---":
            continue
        if line.startswith("### "):
            out.append(unstep(line[4:]))
            continue
        m = re.match(r"(?:- )?\*\*(.+?):\*\*\s*(.*)$", line)
        if m:
            label, rest = m.group(1).lower(), m.group(2)
            if label.startswith("cta"):
                out += re.findall(r"`([^`]+)`", rest)
            elif "·" in rest:
                out += [unquote(p) for p in rest.split("·")]
            elif rest:
                out.append(unquote(rest))
            continue
        if line.startswith("- "):
            out.append(unquote(line[2:]))
        elif line.startswith(('"', "“")):
            out.append(unquote(line))
    return [l for l in out if norm(l)]


class SectionText(HTMLParser):
    """The visible text inside each element whose id is in `ids`."""

    def __init__(self, ids):
        super().__init__(convert_charrefs=True)
        self.ids, self.text = ids, {}
        self.stack, self.skip = [], 0
        self.images = defaultdict(set)
        self.order = []
        self.nested = set()

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
            return
        if tag in VOID:
            src = dict(attrs).get("src") if tag == "img" else None
            section = next((i for i in reversed(self.stack) if i), None)
            # The logo is in Nav and Footer on every page, so those two are not counted.
            if src and section and section not in ("nav", "footer"):
                self.images[hashlib.md5(src.encode()).hexdigest()].add(section)
            return
        el_id = dict(attrs).get("id")
        if el_id in self.ids and el_id not in self.text:
            self.text[el_id] = []
            self.order.append((el_id, dict(attrs)))
            if any(self.stack):
                self.nested.add(el_id)
        self.stack.append(el_id if el_id in self.ids else None)

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
        elif tag not in VOID and self.stack:
            self.stack.pop()

    def handle_data(self, data):
        if self.skip:
            return
        for el_id in self.stack:
            if el_id:
                self.text[el_id].append(data)


def hexes(text):
    out = []
    for h in re.findall(r"#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b", text):
        h = h.lower()
        out.append("#" + ("".join(c * 2 for c in h) if len(h) == 3 else h))
    return out


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows consoles choke on “→”
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 check_design.py landing/pages/<name>/design.html")
    design = Path(sys.argv[1]).resolve()
    html = read(design)
    if not html:
        sys.exit(f"Can't read {design}")
    source = design.parent / "prototype.md"
    if not source.exists():
        source = design.parent / "page.md"  # a page of lp-extend
    proto = read(source)
    if not proto:
        sys.exit(f"Can't read {design.parent / 'prototype.md'} or page.md")
    brand = read(design.parent.parent.parent / "brand.md")

    parts = re.split(r"^## \d+\.\s*(.+)$", proto, flags=re.M)
    sections = []
    for i in range(1, len(parts), 2):
        # page.md marks each heading "(new)" or "(reuse: <id> from <page>/design.html)".
        m = re.match(r"(.+?)\s*\((?:reuse:\s*([\w-]+)\b[^)]*|new)\)\s*$", parts[i].strip())
        name = m.group(1) if m else parts[i]
        sections.append((m and m.group(2) or slug(name), name, parts[i + 1]))
    parser = SectionText({s for s, _, _ in sections})
    parser.feed(html)
    findings, missing = [], []

    # Copy
    for sid, name, body in sections:
        if sid not in parser.text:
            missing.append(f"{name.strip()} (id=\"{sid}\")")
            continue
        page = norm(" ".join(parser.text[sid]))
        for line in copy_lines(body):
            if norm(line) not in page:
                findings.append(f"Copy in {name.strip()} is not word for word: “{line[:80]}”")

    # Images
    for sections_with_image in parser.images.values():
        if len(sections_with_image) > 1:
            findings.append("Image: the same image is in " + " and ".join(sorted(sections_with_image))
                            + ". Use another one, unless the student asked for it.")

    # Colors
    brand_colors = set(hexes(brand))
    if brand_colors:
        css = " ".join(re.findall(r"<style[^>]*>(.*?)</style>", html, flags=re.S | re.I))
        css += " ".join(re.findall(r'style="([^"]*)"', html))
        for color, n in sorted(Counter(hexes(css)).items()):
            if color not in brand_colors:
                findings.append(f"Color: {color} ({n}x) is not in brand.md. Use a token, unless it is inside a stand-in.")

    # Flow. Nav and Footer frame the page, so they are not part of it.
    # A section inside another one is checked with the section around it.
    flow_sections = [(i, a) for i, a in parser.order if i not in ("nav", "footer") and i not in parser.nested]
    untagged = []
    for el_id, attrs in flow_sections:
        flow = attrs.get("data-flow")
        if flow and flow not in FLOWS:
            findings.append(f"Flow: {el_id} has data-flow=\"{flow}\". Use one of: " + ", ".join(sorted(FLOWS)) + ".")
        if not flow or not attrs.get("data-bg"):
            untagged.append(el_id)
    for (a, a_attrs), (b, b_attrs) in zip(flow_sections, flow_sections[1:]):
        for attr, what in (("data-flow", "layout"), ("data-bg", "background")):
            value = a_attrs.get(attr)
            if value and value == b_attrs.get(attr):
                findings.append(f"Flow: {a} and {b} have the same {what} ({value}). Change one of them.")

    print("\n".join(f"- {f}" for f in findings) if findings else "Nothing to fix.")
    if missing:
        print("\nNot designed yet: " + ", ".join(missing))
    stand_ins = re.findall(r'data-stand-in="([^"]*)"', html)
    if stand_ins:
        print(f"\nStand-ins for step 11 ({len(stand_ins)}):")
        print("\n".join(f"- {s}" for s in stand_ins))
    if untagged:
        print(f"\nNo data-flow or data-bg yet: " + ", ".join(untagged))


if __name__ == "__main__":
    main()
