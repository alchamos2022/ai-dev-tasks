#!/usr/bin/env python3
"""Fact check for a prototype.md: the hard rules that a script can check.

It checks facts, not style. It gives no score and blocks nothing; the agent
reads each finding and decides. It reads the **Lead** line of the prototype
(story-led or product-led) and checks against the structure of that lead:
lp-prototype-story/references/structure.md or
lp-prototype-product/references/structure-product.md. Checks:

- sections: every section of the structure is there, in order, or is named
  under Left out; no section that the structure does not have, except the
  sections named under Added in the page plan or on the Added sections line
  of the brief
- numbers: each number in the copy, the badges and the visuals is in
  product.md, features.md, proof.md or the page's brief.md
- quotes: each testimonial and each quote in curly quotes is in proof.md,
  word for word, and Testimonials has at least 2 quotes
- competitors: no competitor from competitors.md is named anywhere
- button: the main button has the text of the brief everywhere
- keyword: the primary keyword of the page strategy is in the title tag, the
  meta description and at least once in the copy
- layouts: each section has a layout comment with a name from its Layouts
  list in the structure of its lead; an added section names the block of
  another section ("faq · accordion")
- leftovers: no [placeholder] or {{ slot }} in the copy, no em dashes

After the findings, it lists the open TODOs for the student.

Usage:
    python3 check.py landing/pages/homepage/prototype.md

No third-party dependencies. Python 3.8+.
"""

import re
import sys
from pathlib import Path

SKILLS = Path(__file__).resolve().parent.parent.parent
STRUCTURES = {
    "story": SKILLS / "lp-prototype-story" / "references" / "structure.md",
    "product": SKILLS / "lp-prototype-product" / "references" / "structure-product.md",
}

# Headings in competitors.md that are not competitor names.
NOT_COMPETITORS = {
    "the alternatives", "doing it themselves", "doing nothing", "what everyone already claims",
    "gaps", "the sentence", "price compared", "sources",
}

# Small whole numbers ("3 steps", "2 or 3 selfies") are too common to trace usefully.
SMALL_NUMBER = 12


def read(path):
    return path.read_text(encoding="utf-8") if path.exists() else ""


def strip_comments(text):
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def copy_text(body):
    """The reader-facing copy of a section: no comments, no visual blocks."""
    lines = [l for l in strip_comments(body).splitlines() if not l.lstrip().startswith(">")]
    return "\n".join(lines)


def visual_text(body):
    """Badge and Visual lines, without the "(file: ...)" part, whose names hold numbers."""
    lines = [l for l in strip_comments(body).splitlines() if l.lstrip().startswith(">")]
    return re.sub(r"\((?:file|proof):[^)]*\)", "", "\n".join(lines))


def parse_sections(text):
    """Numbered sections ("## 4. Problem") as (number, name, body)."""
    parts = re.split(r"^## (\d+)\.\s*(.+)$", text, flags=re.M)
    return [(int(parts[i]), parts[i + 1].strip(), parts[i + 2]) for i in range(1, len(parts), 3)]


def lead_of(header, page_dir):
    """story or product, from the Lead line of the prototype, else of the brief, else story."""
    for text in (header, read(page_dir / "brief.md")):
        m = re.search(r"\*\*Lead:\*\*\s*(story|product)", text, flags=re.I)
        if m:
            return m.group(1).lower()
    return "story"


def section_order(structure):
    return [m.strip().lower() for m in re.findall(r"^## \d+\.\s*(.+)$", read(structure), flags=re.M)]


def layouts_by_section(structure):
    out, current = {}, None
    for line in read(structure).splitlines():
        m = re.match(r"^## \d+\.\s*(.+)$", line)
        if m:
            current = m.group(1).strip().lower()
        m = re.match(r"^\*\*Layouts:\*\*(.+)$", line)
        if m and current:
            for name in re.findall(r"`([^`]+)`", m.group(1)):
                if name not in out.setdefault(current, []):
                    out[current].append(name)
    return out


def norm_number(token):
    return token.replace(",", "").replace("$", "").rstrip("+%")


def numbers_in(text):
    return {norm_number(t) for t in re.findall(r"\$?\d[\d,]*(?:\.\d+)?[%+]?", text)}


def tokens_to_check(text):
    """Numbers worth tracing: all prices and percentages, and other numbers above SMALL_NUMBER."""
    out = set()
    for t in re.findall(r"\$?\d[\d,]*(?:\.\d+)?[%+]?", text):
        n = norm_number(t)
        try:
            small = float(n) <= SMALL_NUMBER and float(n).is_integer()
        except ValueError:
            small = False
        if not small or t.startswith("$") or t.endswith("%"):
            out.add(n)
    return out


def norm_quote(text):
    text = text.replace("’", "'").replace("‘", "'")
    return re.sub(r"\s+", " ", text).strip().lower()


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 check.py landing/pages/<name>/prototype.md")
    proto = Path(sys.argv[1]).resolve()
    page_dir = proto.parent
    landing = page_dir.parent.parent
    text = read(proto)
    if not text:
        sys.exit(f"Can't read {proto}")

    sections = parse_sections(text)
    # Everything before the first numbered section: the title tag, the meta description, the page strategy.
    header = re.split(r"^## \d+\.", text, maxsplit=1, flags=re.M)[0]
    copy = {name: copy_text(body) for _, name, body in sections}
    all_copy = "\n".join(copy.values())
    findings = []

    lead = lead_of(header, page_dir)
    structure = STRUCTURES[lead]
    if not structure.exists():
        sys.exit(f"Can't read {structure}")
    print(f"Lead: {lead}-led ({structure.name})")

    # Sections
    order = section_order(structure)
    names = [name.lower() for _, name, _ in sections]
    left_out = " ".join(re.findall(r"\*\*Left out:\*\*(.+)", text)).lower()
    # Sections that the student added in lp-prototype, because similar pages have them.
    added = " ".join(re.findall(r"\*\*Added(?: sections)?:\*\*(.+)", header + read(page_dir / "brief.md"))).lower()
    for n in names:
        if n not in order and n not in added:
            if lead == "product" and n in ("problem", "solution"):
                findings.append(f"Section: a product-led page has no {n.capitalize()} section. Its content goes into Comparison or FAQ.")
            else:
                findings.append(f"Section: \"{n}\" is not a section of {structure.name}.")
    known_names = [n for n in names if n in order]
    if known_names != sorted(known_names, key=order.index):
        findings.append(f"Section: the sections are not in the order of {structure.name}.")
    for n in order:
        if n not in names and n not in left_out:
            findings.append(f"Section: {n} is missing, and Left out does not name it.")
    if lead == "product" and "how it works" in left_out:
        findings.append("Section: How it works is never left out on a product-led page.")

    # Numbers
    sources = "\n".join(read(p) for p in [
        landing / "product.md", landing / "features.md", landing / "proof" / "proof.md", page_dir / "brief.md",
    ])
    known = numbers_in(sources)
    for _, name, body in sections:
        for n in sorted(tokens_to_check(copy[name] + "\n" + visual_text(body))):
            if n not in known:
                findings.append(f"Number: {n} in {name} is not in product.md, features.md, proof.md or brief.md.")

    # Quotes
    proof = norm_quote(read(landing / "proof" / "proof.md"))
    for name, c in copy.items():
        quotes = re.findall(r"“([^”]+)”", c)
        if name.lower() == "testimonials":
            for body in re.findall(r"^\*\*Body:\*\*\s*(.+)$", c, flags=re.M):
                quotes.append(body.strip().strip('"“”').strip())
            if len({norm_quote(q.strip('“”')) for q in quotes if len(q.split()) >= 6}) < 2:
                findings.append("Testimonials: fewer than 2 quotes. Leave the section out until proof.md has 2 real quotes.")
        for q in {norm_quote(q.strip('“”')): q for q in quotes}.values():
            if len(q.split()) >= 6 and norm_quote(q.strip('“”')) not in proof:
                findings.append(f"Quote in {name} is not word for word in proof.md: “{q[:70]}…”")

    # Competitors
    competitors = [h.strip() for h in re.findall(r"^## (.+)$", read(landing / "competitors.md"), flags=re.M)
                   if h.strip().lower() not in NOT_COMPETITORS]
    for comp in competitors:
        for name, c in copy.items():
            if re.search(r"\b" + re.escape(comp) + r"\b", c):
                findings.append(f"Competitor: {comp} is named in {name}. Use its type, and only in Comparison.")

    # Button
    buttons = sorted(set(re.findall(r"\*\*CTA Primary:\*\*\s*`([^`]+)`", text)))
    m = re.search(r"button\s*[\"“`]([^\"”`]+)[\"”`]", read(page_dir / "brief.md"), flags=re.I)
    if m:
        for b in buttons:
            if b != m.group(1).strip():
                findings.append(f"Button: `{b}` is not the button text of the brief, `{m.group(1).strip()}`.")
    elif len(buttons) > 1:
        findings.append("Button: the main button has different texts: " + ", ".join(f"`{b}`" for b in buttons) + ".")

    # Keyword
    # The page strategy names the keyword; a page without search traffic says "none".
    m = re.search(r"\*\*Primary keyword:\*\*\s*(.+)", header)
    kw = m.group(1).strip().strip("`\"").lower() if m else ""
    if kw and not kw.startswith(("none", "n/a", "-")):
        for label in ["Title tag", "Meta description"]:
            line = re.search(r"\*\*" + label + r":\*\*(.+)", header)
            if not line or kw not in line.group(1).lower():
                findings.append(f"Keyword: \"{kw}\" is not in the {label.lower()}.")
        if kw not in all_copy.lower():
            findings.append(f"Keyword: \"{kw}\" is not in the copy. Use it once where a customer can say it.")

    # Layouts
    allowed = layouts_by_section(structure)
    any_block = {}
    for s in STRUCTURES.values():
        for section, layouts in layouts_by_section(s).items():
            any_block.setdefault(section, set()).update(layouts)
    for _, name, body in sections:
        if name.lower() in ("nav", "footer"):
            continue
        if name.lower() not in order and name.lower() in added:
            m = re.search(r"<!--\s*Layout:\s*([\w ]+?)\s*·\s*([\w-]+)\s*-->", body)
            if not m or m.group(2) not in any_block.get(m.group(1).strip().lower(), ()):
                findings.append(f"Layout: {name} is an added section. Its layout comment names the block of another section, for example `faq · accordion`.")
            continue
        m = re.search(r"<!--\s*Layout:\s*([\w-]+)\s*-->", body)
        options = allowed.get(name.lower())
        if not m:
            findings.append(f"Layout: {name} has no layout comment.")
        elif options and m.group(1) not in options:
            findings.append(f"Layout: `{m.group(1)}` is not a layout of {name}. Use one of: {', '.join(options)}.")

    # Leftovers
    for name, c in copy.items():
        if re.search(r"\[[^\]]*placeholder[^\]]*\]|\{\{", c, flags=re.I):
            findings.append(f"Leftover: {name} has a placeholder. Write the copy or a <!-- TODO -->.")
        # Button labels are locked copy from the brief, so they are not checked for dashes.
        if "—" in re.sub(r"`[^`]*`", "", c):
            findings.append(f"Em dash in {name}. Use a period or a comma.")

    if findings:
        print("\n".join(f"- {f}" for f in findings))
    else:
        print("Nothing to fix.")

    todos = [t.strip() for t in re.findall(r"<!--\s*TODO:(.*?)-->", text, flags=re.S)]
    if todos:
        print(f"\nOpen TODOs for the student ({len(todos)}):")
        print("\n".join(f"- {t}" for t in todos))


if __name__ == "__main__":
    main()
