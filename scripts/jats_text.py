"""Convert a JATS full-text XML file (Europe PMC / NCBI PMC) to plain text.

Usage: python3 scripts/jats_text.py PAPER.xml > PAPER.txt
Keeps the abstract, section headings, paragraphs, figure and table captions,
and table rows (cells joined with ' | '), including floats placed after the body.
"""
import re
import sys
from xml.etree import ElementTree as ET


def text(element):
    """Return the whitespace-normalised text of an element."""
    return re.sub(r"\s+", " ", "".join(element.itertext())).strip()


def walk(element, out, depth=0):
    """Append readable lines for the children of element to out."""
    for child in element:
        if child.tag == "sec":
            title = child.find("title")
            out.append("\n" + "#" * (depth + 2) + " " + (text(title) if title is not None else ""))
            walk(child, out, depth + 1)
        elif child.tag == "p":
            out.append(text(child))
        elif child.tag in ("table-wrap", "fig"):
            label, caption = child.find("label"), child.find("caption")
            out.append(f"[{child.tag.upper()} {text(label) if label is not None else ''}] "
                       f"{text(caption) if caption is not None else ''}")
            table = child.find(".//table")
            if table is not None:
                out.extend(" | ".join(text(cell) for cell in row) for row in table.iter("tr"))
        elif child.tag in ("list", "disp-quote", "boxed-text"):
            out.append(text(child))
        elif child.tag != "title":
            walk(child, out, depth)


def main():
    """Print the plain text of the file given as the first argument."""
    raw = re.sub(r"<!DOCTYPE[^>]*>", "", open(sys.argv[1], encoding="utf8").read())
    root = ET.fromstring(raw)
    found = root.find(".//article")
    article = root if root.tag == "article" or found is None else found
    out = []
    abstract = article.find(".//abstract")
    if abstract is not None:
        out.append("ABSTRACT: " + text(abstract))
    for part in (".//body", ".//floats-group"):
        element = article.find(part)
        if element is not None:
            walk(element, out)
    print("\n".join(out))


if __name__ == "__main__":
    main()
