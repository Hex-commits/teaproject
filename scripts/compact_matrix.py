"""Build a compacted cause-by-effect matrix by merging nodes listed in connections/matrix/groups.csv.

Usage:
    python3 scripts/compact_matrix.py          write matrix-compact.md + matrix-compact.csv
    python3 scripts/compact_matrix.py --scan   print merge candidates found in the detailed matrix

Merging rules:
    Each member maps to its group; a member written as 'id:-1' has its sign flipped
    (e.g. drought becomes 'less water supply').
    Links between two members of the same group are dropped and listed as absorbed.
    Several links landing in one compact cell are combined:
        opposite directions, or any '±' member  -> '±' (conflict, counted as none)
        otherwise the best-evidenced member is kept: measured > '~' > '?', then tier A > B > C > D,
        then high before low.
"""
import csv
import itertools
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_matrix as bm
import impact

MARKER_RANK = {"": 0, "~": 1, "?": 2}
TIER_RANK = {"A": 0, "B": 1, "C": 2, "D": 3}


def load_groups(nodes):
    """Return (compact node table, member -> (group, sign) map) and validate the groups."""
    compact = {nid: dict(n) for nid, n in nodes.items()}
    mapping = {nid: (nid, 1) for nid in nodes}
    errors = []
    with open(bm.DATA / "groups.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            gid = row["group"]
            if gid in nodes:
                errors.append(f"group id '{gid}' clashes with a node id")
            for spec in row["members"].split("|"):
                mid, _, sign = spec.partition(":")
                if mid not in nodes:
                    errors.append(f"group '{gid}': unknown member '{mid}'")
                    continue
                if mapping[mid][0] != mid:
                    errors.append(f"'{mid}' is in two groups ('{mapping[mid][0]}' and '{gid}')")
                mapping[mid] = (gid, int(sign or 1))
                compact.pop(mid, None)
            aliases = "|".join(nodes[m.partition(":")[0]]["aliases"] for m in row["members"].split("|")
                               if m.partition(":")[0] in nodes)
            compact[gid] = {"id": gid, "short": row["short"], "label": row["label"],
                            "category": row["category"], "aliases": aliases}
    _, dup = bm.alias_index({k: v for k, v in compact.items()})
    errors += [d for d in dup if "duplicates a name of" in d]
    return compact, mapping, errors


def combine(members):
    """Collapse several detailed links into one compact cell."""
    signs = {impact.sign(m["impact"]) for m in members} - {0}
    if len(signs) > 1 or any(m["marker"] == "±" for m in members):
        return {"impact": impact.NONE, "marker": "±"}
    live = [m for m in members if impact.sign(m["impact"])] or members
    best = min(live, key=lambda m: (MARKER_RANK[m["marker"]], TIER_RANK.get(m["tier"], 9), -impact.strength(m["impact"])))
    return {"impact": best["impact"], "marker": best["marker"]}


def fmt(c):
    """Format a compact cell."""
    return impact.symbol(c["impact"], c["marker"])


def compact_edges(nodes, edges, mapping):
    """Map detailed edges onto groups; return compact cells, their members, and absorbed links."""
    cells, absorbed = defaultdict(list), []
    for e in edges:
        (gc, sc), (ge, se) = mapping[e["cause"]], mapping[e["effect"]]
        m = {"impact": e["impact"] if sc * se > 0 else impact.flip(e["impact"]), "marker": e["marker"],
             "tier": e["tier"], "edge": e, "flip": sc * se}
        if gc == ge:
            absorbed.append(e)
        else:
            cells[(gc, ge)].append(m)
    return {k: combine(v) for k, v in cells.items()}, cells, absorbed


def scan(edges):
    """Print row and column pairs whose impacts agree or disagree in direction across shared partners."""
    values = {(e["cause"], e["effect"]): impact.sign(e["impact"]) for e in edges if e["marker"] != "±"}
    for axis, own, other in (("EFFECTS", 1, 0), ("CAUSES", 0, 1)):
        vec = defaultdict(dict)
        for k, v in values.items():
            vec[k[own]][k[other]] = v
        rows = []
        for a, b in itertools.combinations(sorted(vec), 2):
            shared = set(vec[a]) & set(vec[b])
            if len(shared) < 2:
                continue
            agree = sum(1 for k in shared if vec[a][k] * vec[b][k] > 0)
            disagree = sum(1 for k in shared if vec[a][k] * vec[b][k] < 0)
            rows.append((len(shared), agree, disagree, a, b))
        print(f"\n{axis}: shared / agree / disagree")
        for s, ag, d, a, b in sorted(rows, key=lambda r: (-r[1] + r[2], -r[0])):
            print(f"  {s} {ag} {d}  {a} <-> {b}")


def write(compact, cells, members, absorbed, nodes, n_detailed):
    """Write matrix-compact.csv and matrix-compact.md."""
    causes = bm.ordered({c for c, _ in cells}, compact, bm.CAUSE_ORDER)
    effects = bm.ordered({e for _, e in cells}, compact, bm.EFFECT_ORDER)
    missing = [c for c in causes if not compact[c]["short"]]
    if missing:
        sys.exit(f"causes without a short code: {missing}")
    with open(bm.DATA / "matrix-compact.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["effect \\ cause"] + [compact[c]["label"] for c in causes])
        for r in effects:
            w.writerow([compact[r]["label"]] + [fmt(cells[(c, r)]) if (c, r) in cells else "" for c in causes])

    out = [HEADER.format(n_detailed=n_detailed, n_compact=len(compact_used(cells)),
                         rows=len(effects), cols=len(causes), cells=len(cells))]
    out.append("## Column key (origins / causes)\n\n| Code | Cause | Merged from |\n|---|---|---|")
    for c in causes:
        out.append(f"| {compact[c]['short']} | {compact[c]['label']} | {merged_from(c, nodes)} |")
    out.append("\n## Compact matrix\n\nRows are effects, columns are causes. Blank = no link.\n")
    out.append('<div style="overflow-x:auto">\n')
    out.append("| Effect ↓ / Cause → | " + " | ".join(compact[c]["short"] for c in causes) + " |")
    out.append("|---|" + "|".join(":-:" for _ in causes) + "|")
    for r in effects:
        row = [fmt(cells[(c, r)]) if (c, r) in cells else "" for c in causes]
        out.append(f"| **{compact[r]['label']}** | " + " | ".join(row) + " |")
    out.append("\n</div>\n")
    out.append("## Row key (effects)\n\n| Effect | Merged from |\n|---|---|")
    for r in effects:
        out.append(f"| {compact[r]['label']} | {merged_from(r, nodes)} |")
    out.append(DECISIONS)
    out.append("## Absorbed links (both ends fell into the same group)\n\n| Detailed link | Impact | Why it disappears |\n|---|---|---|")
    for e in absorbed:
        out.append(f"| {nodes[e['cause']]['label']} → {nodes[e['effect']]['label']} | {bm.cell(e)} | "
                   f"Internal to one compact node; kept in the detailed matrix |")
    out.append("\n## Compact cell provenance\n\n| Compact cell | Result | Detailed links combined |\n|---|---|---|")
    for c in causes:
        for r in effects:
            if (c, r) not in cells:
                continue
            parts = []
            for m in members[(c, r)]:
                e = m["edge"]
                flip = " (sign flipped)" if m["flip"] < 0 else ""
                parts.append(f"{nodes[e['cause']]['short'] or nodes[e['cause']]['label']} → "
                             f"{nodes[e['effect']]['label']}: {bm.cell(e)}{flip}")
            out.append(f"| {compact[c]['short']} → {compact[r]['label']} | {fmt(cells[(c, r)])} | {'; '.join(parts)} |")
    out.append("\n---\nGenerated by `scripts/compact_matrix.py` from `nodes.csv`, `edges.csv` and `groups.csv`.\n")
    (bm.DATA / "matrix-compact.md").write_text("\n".join(out), encoding="utf-8")
    return causes, effects


GROUP_MEMBERS = {}


def merged_from(gid, nodes):
    """List the detailed nodes behind a compact node."""
    if gid not in GROUP_MEMBERS:
        return "—"
    return "; ".join(f"{nodes[m]['label']}{' (inverted)' if s < 0 else ''}" for m, s in GROUP_MEMBERS[gid])


def compact_used(cells):
    """Return the set of compact nodes appearing in any cell."""
    return {c for c, _ in cells} | {e for _, e in cells}


HEADER = """# Compact Cause → Effect Matrix

A condensed view of [matrix.md](matrix.md). Nodes that measure the same thing, or that the data shows moving together, are merged. Impact scale, markers and tiers are the same as in the detailed matrix. The detailed matrix remains the reference.

**Size:** {n_detailed} detailed nodes → {n_compact} compact nodes; {cols} causes × {rows} effects, {cells} filled cells.

**How cells were combined:** links landing in the same compact cell keep the best-evidenced impact (measured > `~` > `?`, then tier A > B > C, then high before low). If members point in opposite directions, or any member was already `±`, the cell becomes `±`. Every compact cell lists its detailed links at the bottom.
"""

DECISIONS = """
## Merge decisions

The search compared every pair of rows (and of columns) in the detailed matrix. It checked whether their impacts point the same way across the causes (or effects) they share. `python3 scripts/compact_matrix.py --scan` reprints it. Each candidate also had to make sense as a single concept.

| Merge | Data check | Meaning check |
|---|---|---|
| EGCG + total catechins + total polyphenols | 4/4 and 2/2 shared links agree | Nested measures of the same astringent fraction |
| Theanine + free amino acids | 3/3 agree | Theanine is > 60 % of free amino acids |
| Bud break + shoot growth + yield | 3/3 agree | Successive stages of the same flush output |
| Terpenes + diendiol I + hotrienol + bound precursors | No shared conflicts | All are the floral / honey aroma pool |
| Leaf toughness + lignin + wax + callose + PPO | No shared conflicts | Physical and enzymatic barriers |
| Flavonol glycosides + anthocyanins; caffeine + theobromine | No shared conflicts | Same compound families / taste role |
| Leafhopper pressure + anthracnose | Same direction under nerolidol | Biotic pressure on the leaf |
| Leafhopper feeding (≤ 4 d) + visible damage | Same experiment | Two measures of the same short-term attack |
| Wounding + (E)-nerolidol | 2/2 agree | External triggers of the defence response |
| Zeatin + gibberellin | Both promote bud break | Growth hormones |
| Temperature + short days (inverted) | Opposite signs on bud break and growth, so they agree once inverted | Both are the seasonal "growing-season" signal |
| Drought (inverted) + rain after drought | Opposite on bud break, so they agree once inverted | One axis: water supply |
| Plucking + pruning | No shared conflicts | Removal of shoot tips |

**Kept apart although they look close:**

| Pair | Reason |
|---|---|
| Jasmonic acid vs salicylic acid | Shared causes move them differently (leafhoppers raise SA not JA; wounding and nerolidol raise JA not SA) |
| Non-galloylated vs total catechins | Opposite under excess light and leaf age |
| Chlorophyll vs chlorophyll a/b ratio | Opposite under shade |
| Shade vs tree intercropping | Opposite on catechins (intercropping confounded by richer soil) |
| Leafhopper ≤ 4 d vs ~3 weeks | Opposite on catechins |
| Temperature vs heat stress (> 35 °C) | Effects reverse past the threshold |
| Altitude vs drought (4/4 agree in the data) | Coincidental agreement; different mechanisms, so not merged |
| α-farnesene | Is a terpene, but also acts as an airborne defence signal; merging it into aroma would turn "α-farnesene → SA" into "aroma → SA" |
| ABA vs CsDREB17 | ABA's effect on bud break is itself contested (`±`); merging would spread that conflict |

"""


def main():
    """Entry point."""
    nodes, edges = bm.load()
    if "--scan" in sys.argv:
        scan(edges)
        return
    errors = bm.validate(nodes, edges)
    compact, mapping, gerr = load_groups(nodes)
    errors += gerr
    if errors:
        print("Validation failed:\n  " + "\n  ".join(errors))
        sys.exit(1)
    for mid, (gid, sign) in mapping.items():
        if gid != mid:
            GROUP_MEMBERS.setdefault(gid, []).append((mid, sign))
    cells, members, absorbed = compact_edges(nodes, edges, mapping)
    causes, effects = write(compact, cells, members, absorbed, nodes, len({e["cause"] for e in edges} | {e["effect"] for e in edges}))
    conflicts = sum(1 for c in cells.values() if c["marker"] == "±")
    print(f"OK: {len(causes)} causes x {len(effects)} effects, {len(cells)} cells ({conflicts} conflicts), "
          f"{len(absorbed)} links absorbed -> {bm.DATA}/matrix-compact.md, matrix-compact.csv")


if __name__ == "__main__":
    main()
