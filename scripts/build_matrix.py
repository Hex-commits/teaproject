"""Build the cause-by-effect magnitude matrix from connections/matrix/{nodes,edges}.csv.

Usage:
    python3 scripts/build_matrix.py                 validate and write matrix.md + matrix.csv
    python3 scripts/build_matrix.py --resolve TERM  show which canonical node a term maps to

Validation fails (exit 1) when two different nodes share a normalised name or alias,
when an edge references an unknown node, when a cause-effect pair appears twice,
or when a value or marker is outside the allowed scale.
"""
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "connections" / "matrix"
STOPWORDS = {"tea", "the", "of", "a", "an", "and", "plant", "plants",
             "camellia", "sinensis", "content", "level", "in", "on", "to", "vs"}
ALLOWED_VALUES = {-1.0, -0.75, -0.5, -0.25, 0.0, 0.25, 0.5, 0.75, 1.0}
ALLOWED_MARKERS = {"", "~", "?", "±"}
CAUSE_ORDER = ["light", "insect", "signal", "aroma", "climate", "soil", "genotype", "management", "harvest", "processing", "storage", "brewing", "plant-state", "taste", "defence", "physiology", "pest", "phenology"]
EFFECT_ORDER = ["taste", "aroma", "infusion", "signal", "defence", "physiology", "plant-state", "insect", "pest", "phenology", "light", "climate", "soil", "genotype", "management", "harvest", "processing", "storage", "brewing"]


def stem(token):
    """Crude suffix stripping so 'shade', 'shaded' and 'shading' share one key."""
    if len(token) > 4:
        token = re.sub(r"(ing|ed|es|s|e)$", "", token)
    return token


def normalise(text):
    """Return an order-independent key: 'tea shade' and 'shade tea' give the same key."""
    tokens = re.findall(r"[a-z0-9α-ω]+", text.lower())
    return " ".join(sorted({stem(t) for t in tokens if t not in STOPWORDS}))


def load():
    """Read nodes and edges from CSV."""
    with open(DATA / "nodes.csv", newline="", encoding="utf-8") as f:
        nodes = {row["id"]: row for row in csv.DictReader(f)}
    with open(DATA / "edges.csv", newline="", encoding="utf-8") as f:
        edges = list(csv.DictReader(f))
    return nodes, edges


def alias_index(nodes):
    """Map every normalised label/alias to its node id; report cross-node collisions."""
    index, errors = {}, []
    for nid, node in nodes.items():
        names = [node["label"], nid.replace("_", " ")] + [a for a in node["aliases"].split("|") if a]
        for name in names:
            key = normalise(name)
            if not key:
                continue
            owner = index.setdefault(key, nid)
            if owner != nid:
                errors.append(f"'{name}' ({nid}) duplicates a name of '{owner}' (key '{key}')")
    return index, errors


def validate(nodes, edges):
    """Return a list of validation errors (empty when the data is consistent)."""
    _, errors = alias_index(nodes)
    seen = set()
    for i, e in enumerate(edges, start=2):
        for role in ("cause", "effect"):
            if e[role] not in nodes:
                errors.append(f"edges.csv line {i}: unknown {role} '{e[role]}'")
        pair = (e["cause"], e["effect"])
        if pair in seen:
            errors.append(f"edges.csv line {i}: duplicate pair {pair}")
        seen.add(pair)
        if float(e["value"]) not in ALLOWED_VALUES:
            errors.append(f"edges.csv line {i}: value {e['value']} not on the 0.25 grid")
        if e["marker"] not in ALLOWED_MARKERS:
            errors.append(f"edges.csv line {i}: marker '{e['marker']}' not allowed")
        if e["cause"] in nodes and not nodes[e["cause"]]["short"]:
            errors.append(f"node '{e['cause']}' is used as a cause but has no short code")
    return errors


def ordered(ids, nodes, order):
    """Sort node ids by category order, keeping file order within a category."""
    position = {nid: i for i, nid in enumerate(nodes)}
    return sorted(ids, key=lambda n: (order.index(nodes[n]["category"]), position[n]))


def cell(edge):
    """Format one matrix cell, e.g. '+0.75', '-0.5~', '0±'."""
    v = float(edge["value"])
    text = "0" if v == 0 else f"{v:+.2f}".rstrip("0").rstrip(".")
    return text + edge["marker"]


def write_csv(causes, effects, lookup, nodes):
    """Write the plain matrix for spreadsheets."""
    with open(DATA / "matrix.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["effect \\ cause"] + [nodes[c]["label"] for c in causes])
        for r in effects:
            w.writerow([nodes[r]["label"]] + [cell(lookup[(c, r)]) if (c, r) in lookup else "" for c in causes])


def write_md(causes, effects, lookup, nodes, edges):
    """Write the readable matrix document."""
    out = [HEADER]
    out.append("## Column key (origins / causes)\n")
    out.append("| Code | Cause | Group |\n|---|---|---|")
    out += [f"| {nodes[c]['short']} | {nodes[c]['label']} | {nodes[c]['category']} |" for c in causes]
    out.append("\n## Matrix\n")
    out.append("Rows are effects, columns are causes. Blank = no link found in the sources read.\n")
    out.append('<div style="overflow-x:auto">\n')
    out.append("| Effect ↓ / Cause → | " + " | ".join(nodes[c]["short"] for c in causes) + " |")
    out.append("|---|" + "|".join(":-:" for _ in causes) + "|")
    for r in effects:
        cells = [cell(lookup[(c, r)]) if (c, r) in lookup else "" for c in causes]
        out.append(f"| **{nodes[r]['label']}** | " + " | ".join(cells) + " |")
    out.append("\n</div>\n")
    out.append(MERGES)
    out.append("## Cell provenance\n")
    out.append("| Cause → Effect | Value | Tier | Chain | Source | Basis for the score |\n|---|---|---|---|---|---|")
    by_cause = defaultdict(list)
    for e in edges:
        by_cause[e["cause"]].append(e)
    for c in causes:
        for e in sorted(by_cause[c], key=lambda e: effects.index(e["effect"])):
            out.append(f"| {nodes[c]['short']} → {nodes[e['effect']]['label']} | {cell(e)} | {e['tier']} | "
                       f"{e['chain']} | {e['source']} | {e['basis']} |")
    out.append(f"\n---\n{len(causes)} causes × {len(effects)} effects, {len(edges)} filled cells. "
               "Generated by `scripts/build_matrix.py` from `nodes.csv` and `edges.csv`; edit those, not this file.\n")
    (DATA / "matrix.md").write_text("\n".join(out), encoding="utf-8")


HEADER = """# Cause → Effect Magnitude Matrix

Derived from the chains in `connections/*.md`. Each cell scores how strongly a cause (column) moves an effect (row).

## Scale (−1 … +1)

The sign is the direction: **+** means more of the cause gives more of the effect, **−** means less. Scores sit on a 0.25 grid.

| Score | Meaning | Rule for measured changes | Rule for correlations |
|---|---|---|---|
| ±1.0 | Very strong | ≥ 2-fold (≥ +100 % or ≤ −50 %), or an on/off threshold switch | \\|r\\| ≥ 0.9 |
| ±0.75 | Strong | ≈ +41–100 % / −29–50 % (\\|log2 fold change\\| 0.5–1) | \\|r\\| 0.7–0.9 |
| ±0.5 | Moderate | ≈ +19–41 % / −16–29 % (\\|log2 FC\\| 0.25–0.5) | \\|r\\| 0.4–0.7 |
| ±0.25 | Weak | < ≈ 19 % / 16 %, or explains < 15 % of variation | \\|r\\| < 0.4 |
| 0 | No effect | Tested and not significant | — |

Changes in absolute units (e.g. °C of leaf temperature) are scored by judgement; the basis is stated in the provenance table.

## Markers

| Marker | Meaning | How the score was set |
|---|---|---|
| (none) | Size reported in the source | Rule above |
| **~** | Significant, but the size is only in a figure | Placed at ±0.5 |
| **?** | Claim in a review, no data in that paper | From the review's wording: "slight" 0.25, plain 0.5, "much / sharply" 0.75 |
| **±** | Sources disagree | Scored 0 downstream; a value beside the ± is the side the evidence leans to (verdicts in `connections/graph/conflicts.md`) |

Evidence tiers (A–D) are defined in `connections/README.md`.
"""

MERGES = """## De-duplication decisions

Every cause and effect is one canonical node in `nodes.csv` with a list of aliases. Names are normalised before comparison (lower case, word order ignored, "tea", "plant" and similar filler dropped, simple suffixes stripped). "Tea shade", "shade tea", "shading" and "shaded leaves" all resolve to **Shade**. The build fails if two nodes share a normalised name. Normalising catches word order and inflection only. Real synonyms that use different words (e.g. "leaf toughness" / "thick leaves") are matched through the alias list, so add new synonyms there. Check a term with `python3 scripts/build_matrix.py --resolve "term"`.

**Merged because they are the same axis:**

- *Bud dormancy* and *bud break* → one node, **Bud break**. Anything that promotes dormancy scores negative.
- *Photosynthetic capacity*, *net photosynthesis* and *photoinhibition* → **Photosynthesis**. Photoinhibition counts as a negative effect on it.
- *Leafhopper population, incidence, survival, feeding rate* → **Leafhopper pressure**.
- *Low-chlorophyll (albino / yellow) cultivars* → the cause **Chlorophyll content**, with the sign inverted. These cells hold across cultivars, not within one plant under shade.
- *Shoot growth rate, shoot weight, leaf appearance rate* → **Shoot growth**.

**Kept separate on purpose (not duplicates):**

- **Shade** vs **Light above optimum**: catechins respond in a hump (shade.md S4). A single "light" axis would cancel two opposite effects out.
- **Temperature (12–30 °C)** vs **Heat stress (> 35 °C)**: past a threshold, the same direction of change reverses its effect.
- **Leafhopper feeding ≤ 4 days** vs **~3 weeks**: catechins go down short-term and up long-term.
- **Theanine** ⊂ **Free amino acids**; **EGCG** and **non-galloylated catechins** ⊂ **Total catechins** ⊂ **Total polyphenols**; **α-farnesene** ⊂ **Terpene volatiles**. These are nested measurements that papers report separately. Each is kept at the level the paper measured.

"""


def main():
    """Entry point."""
    nodes, edges = load()
    if len(sys.argv) == 3 and sys.argv[1] == "--resolve":
        index, _ = alias_index(nodes)
        key = normalise(sys.argv[2])
        nid = index.get(key)
        print(f"'{sys.argv[2]}' -> key '{key}' -> {nid + ' (' + nodes[nid]['label'] + ')' if nid else 'NO MATCH'}")
        return
    errors = validate(nodes, edges)
    if errors:
        print("Validation failed:\n  " + "\n  ".join(errors))
        sys.exit(1)
    lookup = {(e["cause"], e["effect"]): e for e in edges}
    causes = ordered({e["cause"] for e in edges}, nodes, CAUSE_ORDER)
    effects = ordered({e["effect"] for e in edges}, nodes, EFFECT_ORDER)
    write_csv(causes, effects, lookup, nodes)
    write_md(causes, effects, lookup, nodes, edges)
    print(f"OK: {len(causes)} causes x {len(effects)} effects, {len(edges)} cells -> {DATA}/matrix.md, matrix.csv")


if __name__ == "__main__":
    main()
