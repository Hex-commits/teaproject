"""Export every finding from the theme reports in connections/ into one CSV.

Usage:
    python3 scripts/export_findings.py      write connections/findings.csv

Each Markdown table row in a theme file becomes one CSV row:
    - row_type 'summary': the "At a glance" table (headline size and what it means in the cup)
    - row_type 'link': rows of the evidence tables under each chain heading (e.g. "## PR3. ...")
    - row_type 'conflict': rows of the "Open conflicts between sources" tables (also from README.md)
Known headers are mapped to fixed columns (finding, direction, magnitude, conditions, source,
cup_meaning, side_a, side_b, reason); any other column is kept as "Header: value" in 'other'.
The evidence tier is taken from the section's "**Tier:**" line, or from a "Source (tier)" cell.
Blank first cells (continuation rows) inherit the finding from the row above.
Chain ids (e.g. "FR3", "DRINK2") must be unique across theme files: the matrix and the graph
refer to a chain by its id alone, so the export stops if two files use the same one.
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONNECTIONS = ROOT / "connections"
OUT = CONNECTIONS / "findings.csv"
FIELDS = ["theme", "file", "chain_id", "section", "row_type", "finding", "direction", "magnitude",
          "conditions", "source", "tier", "cup_meaning", "side_a", "side_b", "reason", "other"]
SKIP_SECTIONS = ("sources", "cross-theme links", "not retrieved", "paywalled", "still missing")


def clean(text):
    """Strip Markdown emphasis and code marks and squeeze whitespace."""
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"(?<!\w)\*(.+?)\*(?!\w)", r"\1", text)
    return " ".join(text.replace("`", "").split())


def split_row(line):
    """Split a Markdown table line into cleaned cells."""
    cells = line.strip().strip("|").split("|")
    return [clean(c) for c in cells]


def subject(finding):
    """Return the part of 'X → Y' before the first arrow outside parentheses, or '' if there is none."""
    depth = 0
    for i, ch in enumerate(finding):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif depth == 0 and finding.startswith(" → ", i):
            return finding[:i]
    return ""


def is_separator(cells):
    """Return True for a header separator row like |---|:--:|."""
    return all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c) and any(cells)


def column_role(header, index, row_type):
    """Map a table header to a fixed CSV column, or None for 'other'."""
    h = header.lower()
    if row_type == "conflict":
        if index == 0:
            return "finding"
        if h.startswith("source a"):
            return "side_a"
        if h.startswith("source b"):
            return "side_b"
        if "reason" in h:
            return "reason"
        return None
    if row_type == "summary":
        if h in ("#",):
            return "chain_id"
        if h.startswith("chain") or h.startswith("theme"):
            return "finding"
        if h.startswith("size") or h.startswith("magnitude"):
            return "magnitude"
        if "mean" in h or "cup" in h or "drinker" in h or "qualitative" in h:
            return "cup_meaning"
        return None
    if index == 0:
        return "finding"
    if h.startswith("dir"):
        return "direction"
    if h.startswith("magnitude") or h.startswith("threshold") or h in ("effect", "size of effect"):
        return "magnitude"
    if h.startswith("conditions"):
        return "conditions"
    if h.startswith("source") or h == "evidence":
        return "source"
    return None


def section_tier(lines):
    """Return the tier stated on a '**Tier:**' line in a section, or ''."""
    for line in lines:
        m = re.match(r"\*\*Tier:\*\*\s*(.+)", line.strip())
        if m:
            return clean(m.group(1)).rstrip(".")
    return ""


def parse_tables(lines):
    """Yield (headers, rows) for each Markdown table in a list of lines."""
    i = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|") and i + 1 < len(lines) and is_separator(split_row(lines[i + 1])):
            headers = split_row(lines[i])
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                rows.append(split_row(lines[j]))
                j += 1
            yield headers, rows
            i = j
        else:
            i += 1


def sections(text):
    """Split a Markdown file into (heading, lines) for each '## ' section."""
    out, heading, buf = [], "", []
    for line in text.splitlines():
        if line.startswith("## "):
            out.append((heading, buf))
            heading, buf = line[3:].strip(), []
        else:
            buf.append(line)
    out.append((heading, buf))
    return [(h, b) for h, b in out if h]


def theme_title(text, fallback):
    """Return the '# ' title of a theme file."""
    for line in text.splitlines():
        if line.startswith("# "):
            return clean(line[2:])
    return fallback


def export_file(path, readme=False):
    """Return CSV rows for one theme file (README contributes only its conflict table)."""
    text = path.read_text(encoding="utf-8")
    theme = "Cross-theme (README)" if readme else theme_title(text, path.stem)
    rows = []
    for heading, lines in sections(text):
        low = heading.lower()
        if any(low.startswith(s) for s in SKIP_SECTIONS):
            continue
        if low.startswith("open conflicts"):
            row_type = "conflict"
        elif low.startswith("at a glance"):
            row_type = "summary"
        elif readme:
            continue
        else:
            row_type = "link"
        m = re.match(r"([A-Z]+\d+)\.\s*(.*)", heading)
        chain_id = m.group(1) if m else ""
        tier = section_tier(lines)
        for headers, table in parse_tables(lines):
            roles = [column_role(h, k, row_type) for k, h in enumerate(headers)]
            last_finding = ""
            last_conditions = ""
            for cells in table:
                cells = cells + [""] * (len(headers) - len(cells))
                rec = dict.fromkeys(FIELDS, "")
                rec.update(theme=theme, file=path.name, chain_id=chain_id, section=clean(heading),
                           row_type=row_type, tier=tier)
                other = []
                for header, role, cell in zip(headers, roles, cells):
                    if not cell:
                        continue
                    if role:
                        rec[role] = cell
                    else:
                        other.append(f"{header}: {cell}")
                if not rec["finding"]:
                    rec["finding"] = last_finding
                elif rec["finding"].startswith("→") and subject(last_finding):
                    rec["finding"] = subject(last_finding) + " " + rec["finding"]
                last_finding = rec["finding"]
                if rec["conditions"].lower().rstrip(".") in ("same", "as above"):
                    rec["conditions"] = last_conditions
                last_conditions = rec["conditions"]
                t = re.search(r"\(tier ([A-D](?:/[A-D])?)\)|\b([A-D])\)$", rec["source"])
                if t and not rec["tier"]:
                    rec["tier"] = t.group(1) or t.group(2)
                rec["other"] = "; ".join(other)
                if any(rec[k] for k in ("finding", "magnitude", "direction", "side_a", "other")):
                    rows.append(rec)
    return rows


def main():
    """Write connections/findings.csv from all theme files; stop if two files share a chain id."""
    files = sorted(p for p in CONNECTIONS.glob("*.md") if p.name != "README.md")
    rows = []
    for path in files:
        rows += export_file(path)
    owners = {}
    for r in rows:
        if r["row_type"] == "link" and r["chain_id"]:
            owners.setdefault(r["chain_id"], set()).add(r["file"])
    clashes = {k: sorted(v) for k, v in owners.items() if len(v) > 1}
    if clashes:
        sys.exit(f"Chain ids used in more than one theme file (rename one prefix): {clashes}")
    rows += export_file(CONNECTIONS / "README.md", readme=True)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    counts = {}
    for r in rows:
        counts[r["row_type"]] = counts.get(r["row_type"], 0) + 1
    print(f"OK: {len(rows)} rows from {len(files)} theme files + README -> {OUT}  {counts}")


if __name__ == "__main__":
    main()
