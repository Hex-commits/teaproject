"""Build the relevance level: what each cause does to the tea people drink (and to the grower).

Usage:
    python3 scripts/relevance_matrix.py      write connections/matrix/relevance-matrix.md + .csv

Inputs (connections/matrix/): nodes.csv, edges.csv, groups.csv, outcomes.csv, relevance.csv.

Method:
    1. relevance.csv weights how strongly each detailed effect node drives an outcome
       (taste thresholds, odour activity, reconstitution tests).
    2. Each detailed cause → node link is multiplied by that node's outcome weight.
       A pest or disease, and a brewing addition with its own weights (milk), also counts as
       itself: its own weights (e.g. blister blight → pest pressure) enter as a direct path.
    3. Paths into one cause–outcome cell are merged separately by direction,
       pos = 1 − Π(1 − x) for x > 0 and neg likewise, and the cell is pos − neg,
       rounded half-away-from-zero to the 0.25 grid. Opposing paths both ≥ 0.25 are flagged '*' (offsetting).
    4. The weakest evidence on any path sets the marker ('?' > '~' > measured); a '±' input is carried through.
    5. Causes are then grouped as in groups.csv (sign flips applied) using the compact combine rule.
"""
import csv
import math
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_matrix as bm
import compact_matrix as cm

WEAKNESS = {"": 0, "~": 1, "?": 2}
POST_HARVEST = {"processing", "brewing", "storage"}


def load_csv(name):
    """Read a CSV from the matrix data folder."""
    with open(bm.DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def validate(nodes, outcomes, weights):
    """Return validation errors for outcomes and relevance weights."""
    errors, seen, keys = [], set(), {}
    for o in outcomes:
        key = bm.normalise(o["label"])
        if key in keys:
            errors.append(f"outcome '{o['id']}' duplicates '{keys[key]}'")
        keys[key] = o["id"]
    ids = {o["id"] for o in outcomes}
    for i, w in enumerate(weights, start=2):
        if w["node"] not in nodes:
            errors.append(f"relevance.csv line {i}: unknown node '{w['node']}'")
        if w["outcome"] not in ids:
            errors.append(f"relevance.csv line {i}: unknown outcome '{w['outcome']}'")
        if (w["node"], w["outcome"]) in seen:
            errors.append(f"relevance.csv line {i}: duplicate pair")
        seen.add((w["node"], w["outcome"]))
        if float(w["weight"]) not in bm.ALLOWED_VALUES:
            errors.append(f"relevance.csv line {i}: weight not on the 0.25 grid")
    return errors


def weakest(markers):
    """Return the weakest evidence marker among path markers."""
    plain = [m for m in markers if m in WEAKNESS]
    return max(plain, key=WEAKNESS.get) if plain else ""


def self_edges(edges, nodes, weights):
    """Return identity links (cause → itself, +1) for pests, diseases and brewing additions with own weights."""
    pests = {e["cause"] for e in edges if nodes[e["cause"]]["category"] == "pest"}
    additions = {w["node"] for w in weights if nodes[w["node"]]["category"] == "brewing"}
    self_basis = {c: "The pest or disease itself" for c in pests}
    self_basis.update({c: "The addition itself" for c in additions})
    return [{"cause": c, "effect": c, "value": "1.0", "marker": "", "tier": "D", "chain": "—",
             "source": "definition", "basis": self_basis[c]} for c in sorted(self_basis)]


def propagate(edges, weights, nodes):
    """Return {(cause, outcome): {'v','marker','paths','offsetting'}} for detailed causes.

    Causes that act after harvest (POST_HARVEST categories) cannot change yield or pest
    pressure, so their paths into grower outcomes are dropped.
    """
    grower = {o["id"] for o in load_csv("outcomes.csv") if o["audience"] == "grower"}
    by_node = defaultdict(list)
    for w in weights:
        by_node[w["node"]].append(w)
    paths = defaultdict(list)
    for e in edges + self_edges(edges, nodes, weights):
        post_harvest = nodes[e["cause"]]["category"] in POST_HARVEST
        for w in by_node.get(e["effect"], []):
            if post_harvest and w["outcome"] in grower:
                continue
            x = float(e["value"]) * float(w["weight"])
            paths[(e["cause"], w["outcome"])].append({"x": x, "edge": e, "w": w})
    cells = {}
    for key, ps in paths.items():
        pos = neg = 1.0
        for p in ps:
            if p["x"] > 0:
                pos *= 1 - p["x"]
            elif p["x"] < 0:
                neg *= 1 + p["x"]
        pos, neg = 1 - pos, 1 - neg
        net = pos - neg
        v = math.copysign(math.floor(abs(net) * 4 + 0.5 + 1e-9) / 4, net)
        markers = [p["edge"]["marker"] for p in ps] + [p["w"]["marker"] for p in ps]
        live = [p for p in ps if p["x"] != 0] or ps
        marker = weakest([p["edge"]["marker"] for p in live] + [p["w"]["marker"] for p in live])
        if "±" in markers:
            marker += "±"
        cells[key] = {"v": v, "marker": marker, "paths": ps, "offsetting": pos >= 0.25 and neg >= 0.25,
                      "tier": "C"}
    return cells


def group_causes(cells, mapping):
    """Merge detailed-cause cells into compact causes using the compact combine rule."""
    grouped = defaultdict(list)
    for (c, o), cell in cells.items():
        gid, sign = mapping[c]
        grouped[(gid, o)].append({**cell, "v": cell["v"] * sign, "cause": c, "sign": sign})
    out = {}
    for key, members in grouped.items():
        base = cm.combine([{"v": m["v"], "marker": m["marker"].replace("±", ""), "tier": m["tier"]}
                           for m in members])
        marker = base["marker"]
        if any("±" in m["marker"] for m in members) and "±" not in marker:
            marker += "±"
        out[key] = {"v": base["v"], "marker": marker, "members": members,
                    "offsetting": any(m["offsetting"] for m in members)}
    return out


def fmt(cell):
    """Format a relevance cell."""
    v = cell["v"]
    text = "0" if v == 0 else f"{v:+.2f}".rstrip("0").rstrip(".")
    return text + cell["marker"] + ("*" if cell["offsetting"] else "")


def node_class(weights_for_node):
    """Classify how much a detailed node matters for the drinker or grower."""
    top = max((abs(float(w["weight"])) for w in weights_for_node), default=None)
    if top is None:
        return "Mechanism only: matters only through the nodes it changes"
    if top >= 0.75:
        return "Key driver"
    if top >= 0.5:
        return "Contributor"
    if top > 0:
        return "Minor"
    return "Not perceptible: safe to ignore for quality"


def phrase(outcome_label, v):
    """Plain-language fragment for a summary line."""
    size = {1.0: "much", 0.75: "clearly", 0.5: "somewhat", 0.25: "slightly"}[abs(v)]
    return f"{size} {'more' if v > 0 else 'less'} {outcome_label.lower()}"


def main():
    """Entry point."""
    nodes, edges = bm.load()
    outcomes, weights = load_csv("outcomes.csv"), load_csv("relevance.csv")
    compact, mapping, gerr = cm.load_groups(nodes)
    errors = bm.validate(nodes, edges) + gerr + validate(nodes, outcomes, weights)
    if errors:
        print("Validation failed:\n  " + "\n  ".join(errors))
        sys.exit(1)
    for mid, (gid, sign) in mapping.items():
        if gid != mid:
            cm.GROUP_MEMBERS.setdefault(gid, []).append((mid, sign))

    detailed = propagate(edges, weights, nodes)
    cells = group_causes(detailed, mapping)
    oid = [o["id"] for o in outcomes]
    olab = {o["id"]: o for o in outcomes}
    causes = bm.ordered({c for c, _ in cells}, compact, bm.CAUSE_ORDER)

    with open(bm.DATA / "relevance-matrix.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["outcome \\ cause"] + [compact[c]["label"] for c in causes])
        for o in oid:
            w.writerow([olab[o]["label"]] + [fmt(cells[(c, o)]) if (c, o) in cells else "" for c in causes])

    out = [HEADER]
    out.append("## What people care about\n\n| Code | Outcome | For | More of it means |\n|---|---|---|---|")
    out += [f"| {o['short']} | {o['label']} | {o['audience']} | {o['more_means']} |" for o in outcomes]

    out.append("\n## Which measured things actually matter\n")
    out.append("Every effect in the detailed matrix, ranked by how strongly it reaches something a drinker or grower notices.\n")
    out.append("| Measured effect | Relevance | Drives (weight) | Basis |\n|---|---|---|---|")
    wn = defaultdict(list)
    for w_ in weights:
        wn[w_["node"]].append(w_)
    effect_ids = bm.ordered({e["effect"] for e in edges}, nodes, bm.EFFECT_ORDER)
    rank = {"Key driver": 0, "Contributor": 1, "Minor": 2, "Not perceptible: safe to ignore for quality": 3}
    rows = []
    for n in effect_ids:
        cls = node_class(wn[n])
        drives = ", ".join(f"{olab[x['outcome']]['short']} {float(x['weight']):+g}{x['marker']}" for x in wn[n]) or "—"
        basis = "; ".join(x["basis"] for x in wn[n]) or "Upstream step (signal, physiology or phenology)"
        rows.append((rank.get(cls, 4), nodes[n]["label"], cls, drives, basis))
    out += [f"| {r[1]} | **{r[2]}** | {r[3]} | {r[4]} |" for r in sorted(rows)]

    out.append("\n## Relevance matrix\n")
    out.append("Rows are outcomes, columns are causes (codes as in [matrix-compact.md](matrix-compact.md)). "
               "`*` = the cause pushes this outcome both ways through different compounds, and the net is small.\n")
    out.append('<div style="overflow-x:auto">\n')
    out.append("| Outcome ↓ / Cause → | " + " | ".join(compact[c]["short"] for c in causes) + " |")
    out.append("|---|" + "|".join(":-:" for _ in causes) + "|")
    for o in oid:
        row = [fmt(cells[(c, o)]) if (c, o) in cells else "" for c in causes]
        out.append(f"| **{olab[o]['label']}** | " + " | ".join(row) + " |")
    out.append("\n</div>\n")

    out.append("## In plain words\n")
    for c in causes:
        parts = []
        for o in oid:
            cell = cells.get((c, o))
            if not cell:
                continue
            if cell["v"] != 0:
                note = " (mixed)" if cell["offsetting"] else ""
                parts.append(phrase(olab[o]["label"], cell["v"]) + cell["marker"] + note)
            elif cell["offsetting"]:
                parts.append(f"{olab[o]['label'].lower()} roughly unchanged (opposing effects cancel)")
            elif "±" in cell["marker"]:
                parts.append(f"{olab[o]['label'].lower()}: sources disagree")
        if parts:
            out.append(f"- **{compact[c]['label']}**: " + "; ".join(parts) + ".")

    out.append("\n## Cell provenance\n\n| Cause → Outcome | Result | Paths (cause → node × weight) |\n|---|---|---|")
    for c in causes:
        for o in oid:
            cell = cells.get((c, o))
            if not cell:
                continue
            ps = []
            for m in cell["members"]:
                for p in m["paths"]:
                    flip = " (inverted)" if m["sign"] < 0 else ""
                    ps.append(f"{nodes[m['cause']]['short'] or nodes[m['cause']]['label']}{flip} → "
                              f"{nodes[p['edge']['effect']]['label']} {bm.cell(p['edge'])} × "
                              f"{float(p['w']['weight']):+g}{p['w']['marker']}")
            out.append(f"| {compact[c]['short']} → {olab[o]['label']} | {fmt(cell)} | {'; '.join(ps)} |")
    out.append("\n---\nGenerated by `scripts/relevance_matrix.py` from `edges.csv`, `groups.csv`, `outcomes.csv` "
               "and `relevance.csv`.\n")
    (bm.DATA / "relevance-matrix.md").write_text("\n".join(out), encoding="utf-8")
    offs = sum(1 for c in cells.values() if c["offsetting"])
    print(f"OK: {len(causes)} causes x {len(oid)} outcomes, {len(cells)} cells ({offs} offsetting) "
          f"-> {bm.DATA}/relevance-matrix.md, relevance-matrix.csv")


HEADER = """# Relevance Matrix: What It Does to the Tea

The third level of the derivation:

1. [matrix.md](matrix.md): every cause → measured effect (compounds, physiology), from the papers.
2. [matrix-compact.md](matrix-compact.md): related effects merged.
3. **This file:** effects translated into what a drinker notices (taste, aroma, colour, caffeine) or a grower cares about (yield, pests).

**How the translation works.** Each measured compound gets a weight for each outcome, taken from sensory studies. The main measure is dose-over-threshold: how many times above the level people can taste or smell it the compound sits in a real infusion. Reconstitution tests (rebuilding a tea's taste from pure compounds) are also used. See the table "Which measured things actually matter". A cause's score for an outcome combines all its paths: cause → compound (from the matrix) × compound → outcome (weight). Same-direction paths add up with diminishing returns. Opposite paths subtract.

**Scale and markers** as in the detailed matrix (−1 … +1; `~` size not reported, `?` claim or unmeasured weight, `±` sources disagree). The marker shows the *weakest* evidence along any path. `*` means different compounds push the outcome in opposite directions.

**New sources for this level:** ye2025 (taste thresholds and reconstitution: bitterness/astringency), zhong2023 (e-tongue correlations; national grading weights: appearance 25 %, liquor colour 10 %, aroma 25 %, taste 30 %, infused leaf 10 %), li2022 (colour ↔ chlorophyll; caffeine taste threshold), wang2022-dancong (odour activity values; altitude). Full citations in `sources/index.md`.
"""


if __name__ == "__main__":
    main()
