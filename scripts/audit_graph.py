"""Audit the evidence graph: node quality and connectivity, optionally against an earlier snapshot.

Usage:
    .venv/bin/python scripts/audit_graph.py [BEFORE_DIR]    write connections/graph/audit.md

BEFORE_DIR, if given, holds an earlier nodes.csv and edges.csv; the audit then reports before → after.

Causal edges are effect, relevance, part_of (component → aggregate), precursor_of and implies.
association and instance_of edges are not causal and are left out of every reachability measure.
"Strong-evidence reach" keeps only claims of tier A or B (structural edges are kept).
Node pairs whose every claim has sign 0 ("no effect") are not connections and are left out.
Each cycle is graded by its weakest link (see EVIDENCE_RANK) and flagged when it mixes insect and
fungal systems, which cannot close as one biological loop.
"""
import csv
import sys
from collections import Counter, defaultdict
from itertools import islice
from pathlib import Path

import networkx as nx

GRAPH = Path(__file__).resolve().parent.parent / "connections" / "graph"
CAUSAL = {"effect", "relevance", "part_of", "precursor_of", "implies"}
CLAIMS = {"effect", "relevance", "association"}
OUTCOME_KINDS = {"outcome", "aggregate"}
EVIDENCE_RANK = {"measured in the plant (gene manipulation)": 3, "measured in the plant": 3,
                 "measured (primary study)": 3, "randomised trial": 3, "meta-analysis": 3,
                 "measured (primary study, figure only)": 2.5, "sensory panel": 2.5, "in vitro": 1.5,
                 "review or cited claim": 1, "model assumption": 1, "inference or definition": 0.5}
STRUCTURAL_RANK = {"part_of": 3, "precursor_of": 3, "implies": 1}
FUNGAL = {"anthracnose", "blister_blight", "leaf_spot", "grey_blight"}
INSECT = {"leafhopper_pressure", "leafhopper_short", "leafhopper_long", "visible_damage"}


def read(path):
    """Read a CSV file into a list of dicts."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load(folder):
    """Return (nodes by id, edge rows) from a graph folder."""
    nodes = {n["node_id"]: n for n in read(Path(folder) / "nodes.csv")}
    edges = read(Path(folder) / "edges.csv")
    for e in edges:
        e.setdefault("edge_type", "effect")
    return nodes, edges


def causal_graph(nodes, edges, strong=False):
    """Return a DiGraph of causal edges with a non-zero sign; strong=True keeps only tier A/B claims."""
    signs = defaultdict(set)
    for e in edges:
        if e["edge_type"] not in CAUSAL:
            continue
        if strong and e["edge_type"] in CLAIMS and e["tier"] not in ("A", "B"):
            continue
        signs[(e["source"], e["target"])].add(str(e["sign"]))
    g = nx.DiGraph()
    g.add_nodes_from(nodes)
    g.add_edges_from(k for k, v in signs.items() if v != {"0"})
    return g


def edge_strength(edges):
    """Return {(u, v): best evidence rank among the causal edges on that pair}."""
    best = defaultdict(float)
    for e in edges:
        if e["edge_type"] in CLAIMS - {"association"}:
            r = EVIDENCE_RANK.get(e.get("evidence_type", ""), 1)
        elif e["edge_type"] in STRUCTURAL_RANK:
            r = STRUCTURAL_RANK[e["edge_type"]]
        else:
            continue
        k = (e["source"], e["target"])
        best[k] = max(best[k], r)
    return best


def cycles(g):
    """Return the simple cycles of g, each rotated to start at its smallest node, in sorted order."""
    out = []
    for c in nx.simple_cycles(g):
        i = c.index(min(c))
        out.append(c[i:] + c[:i])
    return sorted(out)


def grade_cycles(nodes, edges):
    """Return one row per cycle: loop sign, weakest link and grade."""
    g = causal_graph(nodes, edges)
    signs = pair_sign(edges)
    strength = edge_strength(edges)
    rows = []
    for cyc in cycles(g):
        pairs = list(zip(cyc, cyc[1:] + cyc[:1]))
        sign = 1
        for p in pairs:
            x = signs.get(p, "1")
            if x in ("±", "hump") or sign == "±":
                sign = "±"
            else:
                sign *= int(x)
        weakest = min(pairs, key=lambda p: strength.get(p, 1))
        w = strength.get(weakest, 1)
        grade = "supported" if w >= 2.5 else ("partly supported" if w >= 1.5 else "weak")
        mixed = bool(set(cyc) & FUNGAL) and bool(set(cyc) & INSECT)
        kind = "balancing (negative)" if sign == -1 else ("reinforcing (positive)" if sign == 1 else "sign disputed")
        rows.append({"cycle": " → ".join(cyc + [cyc[0]]), "length": len(cyc), "loop": kind,
                     "weakest": f"{weakest[0]} → {weakest[1]}", "weakest_rank": w,
                     "grade": "not one loop (mixes insect and fungal systems)" if mixed else grade})
    return sorted(rows, key=lambda r: (r["grade"], r["length"]))


def pair_sign(edges):
    """Return {(u, v): sign} for causal pairs: the shared sign of all claims, or '±' when they disagree."""
    signs = defaultdict(set)
    for e in edges:
        if e["edge_type"] in CAUSAL:
            signs[(e["source"], e["target"])].add(str(e["sign"]))
    return {k: (v.pop() if len(v) == 1 else "±") for k, v in signs.items()}


def metrics(nodes, edges):
    """Return a dict of audit metrics for one graph version."""
    g = causal_graph(nodes, edges)
    gs = causal_graph(nodes, edges, strong=True)
    full = nx.DiGraph()
    full.add_nodes_from(nodes)
    full.add_edges_from((e["source"], e["target"]) for e in edges)
    outcomes = [n for n, a in nodes.items() if a["kind"] in OUTCOME_KINDS]
    drivers = [n for n, a in nodes.items() if a["kind"] == "driver"]
    reach = {d: {o for o in outcomes if nx.has_path(g, d, o)} for d in drivers}
    reach_s = {d: {o for o in outcomes if nx.has_path(gs, d, o)} for d in drivers}
    dead = sorted(n for n, a in nodes.items() if a["kind"] not in OUTCOME_KINDS | {"variable"}
                  and not any(nx.has_path(g, n, o) for o in outcomes))
    comps = sorted(nx.connected_components(full.to_undirected()), key=len, reverse=True)
    gc = g.subgraph([n for n in g if nodes[n]["kind"] != "variable"])
    ccomps = sorted(nx.connected_components(gc.to_undirected()), key=len, reverse=True)
    und = g.to_undirected()
    signs = pair_sign(edges)
    ambiguous = 0
    checked = 0
    for d in drivers:
        for o in reach[d]:
            path_signs = set()
            for path in islice(nx.all_simple_paths(g, d, o, cutoff=4), 200):
                s = 1
                for a, b in zip(path, path[1:]):
                    x = signs.get((a, b), "1")
                    if x in ("±", "hump") or s in ("±", "hump"):
                        s = "±"
                    else:
                        s *= int(x)
                path_signs.add(str(s))
            checked += 1
            if len(path_signs) > 1:
                ambiguous += 1
    claims = [e for e in edges if e["edge_type"] in CLAIMS]
    return {
        "nodes": len(nodes), "kinds": dict(Counter(a["kind"] for a in nodes.values())),
        "edges": len(edges), "edge_types": dict(Counter(e["edge_type"] for e in edges)),
        "claims": len(claims), "documents": len({e["document"] for e in claims}),
        "components_all": [len(c) for c in comps], "small_components": [sorted(c) for c in comps[1:]],
        "components_causal": [len(c) for c in ccomps],
        "isolated_causal": sorted(n for n in g if g.degree(n) == 0 and nodes[n]["kind"] != "variable"),
        "dead_ends": dead,
        "drivers": len(drivers),
        "drivers_no_outcome": sorted(d for d in drivers if not reach[d]),
        "mean_outcomes_per_driver": round(sum(len(v) for v in reach.values()) / max(1, len(drivers)), 1),
        "mean_outcomes_per_driver_strong": round(sum(len(v) for v in reach_s.values()) / max(1, len(drivers)), 1),
        "drivers_no_outcome_strong": sorted(d for d in drivers if not reach_s[d]),
        "outcome_reach": {o: (g.in_degree(o), sum(o in v for v in reach.values()),
                              sum(o in v for v in reach_s.values())) for o in outcomes},
        "bridges": sorted(tuple(sorted(b)) for b in nx.bridges(und)),
        "articulation": sorted(nx.articulation_points(und)),
        "cycles": cycles(g),
        "zero_pairs": len({(e["source"], e["target"]) for e in edges if e["edge_type"] in CAUSAL}) - g.number_of_edges(),
        "driver_outcome_pairs": checked, "ambiguous_pairs": ambiguous,
        "betweenness": [(n, round(v, 3)) for n, v in sorted(nx.betweenness_centrality(g).items(),
                                                             key=lambda x: -x[1])[:10]],
    }


def node_quality(nodes, edges):
    """Return lists describing vocabulary quality in the current graph."""
    variables = defaultdict(list)
    for n, a in nodes.items():
        if a.get("variable_id"):
            variables[a["variable_id"]].append(f"{n} ({a['qualifier']}, polarity {a['polarity_vs_variable']})")
    composites = [(n, a["composite"]) for n, a in nodes.items() if a.get("composite")]
    aggregates = defaultdict(list)
    for e in edges:
        if e["edge_type"] == "part_of":
            aggregates[e["target"]].append(e["source"])
    missing_units = [n for n, a in nodes.items() if not a.get("unit_or_levels")]
    return variables, composites, aggregates, missing_units


def fmt_list(items):
    """Format a list for Markdown, or '—' when empty."""
    return ", ".join(f"`{x}`" for x in items) if items else "—"


def report(before, after, nodes, edges):
    """Return the audit as Markdown."""
    variables, composites, aggregates, missing_units = node_quality(nodes, edges)
    contra = read(GRAPH / "contradictions.csv")
    labels = read(GRAPH / "label_map.csv")
    L = ["# Evidence graph audit", "",
         "Generated by `scripts/audit_graph.py`. Causal edges: effect, relevance, part_of, precursor_of, implies. "
         "`association` and `instance_of` edges are excluded from reachability.", ""]
    rows = [("Nodes", "nodes"), ("Edges (all types)", "edges"), ("Evidence claims", "claims"),
            ("Documents", "documents"), ("Drivers", "drivers"),
            ("Weakly connected components (all edges)", "components_all"),
            ("Components (causal edges only, variable nodes left out)", "components_causal"),
            ("Non-outcome nodes that reach no outcome", "dead_ends"),
            ("Drivers that reach no outcome", "drivers_no_outcome"),
            ("Mean outcomes reachable per driver", "mean_outcomes_per_driver"),
            ("… using only tier A/B claims", "mean_outcomes_per_driver_strong"),
            ("Drivers reaching no outcome on tier A/B claims", "drivers_no_outcome_strong"),
            ("Single-edge dependencies (bridges)", "bridges"), ("Articulation points", "articulation"),
            ("Cycles (feedback loops)", "cycles"),
            ("Driver→outcome pairs whose paths disagree in sign", "ambiguous_pairs")]

    def show(m, key):
        """Render one metric value compactly."""
        v = m[key]
        if isinstance(v, list) and v and not isinstance(v[0], int):
            return str(len(v))
        return str(v)

    L += ["## Summary", "", "| Metric | " + ("Before | " if before else "") + "Now |",
          "|---|" + ("---|" if before else "") + "---|"]
    for title, key in rows:
        L.append(f"| {title} | " + (f"{show(before, key)} | " if before else "") + f"{show(after, key)} |")
    L += ["", f"Driver→outcome pairs checked for sign agreement: {after['driver_outcome_pairs']} "
          f"(up to 200 simple paths of ≤ 4 hops each).", ""]
    L += ["## Node kinds and edge types", "", f"- Kinds: {after['kinds']}", f"- Edge types: {after['edge_types']}", ""]
    L += ["## Connectivity", "",
          f"- Small components (all edges): {after['small_components'] or '—'}",
          f"- Nodes with no causal edge at all: {fmt_list(after['isolated_causal'])}",
          f"- Non-outcome nodes that reach no outcome: {fmt_list(after['dead_ends'])}",
          f"- Drivers that reach no outcome: {fmt_list(after['drivers_no_outcome'])}",
          f"- Drivers that reach no outcome on tier A/B claims alone: {fmt_list(after['drivers_no_outcome_strong'])}",
          f"- Bridges: {', '.join(f'{a}–{b}' for a, b in after['bridges']) or '—'}",
          f"- Articulation points: {fmt_list(after['articulation'])}",
          f"- Cycles: {'; '.join(' → '.join(c + [c[0]]) for c in after['cycles']) or '—'}",
          f"- Highest betweenness: {', '.join(f'{n} ({v})' for n, v in after['betweenness'])}", "",
          "### Outcomes: direct inputs and how many drivers reach them", "",
          "| Outcome | Direct causal inputs | Drivers reaching (all claims) | Drivers reaching (tier A/B only) |",
          "|---|---|---|---|"]
    for o, (d, r, rs) in sorted(after["outcome_reach"].items()):
        L.append(f"| `{o}` | {d} | {r} | {rs} |")
    cyc = grade_cycles(nodes, edges)
    L += ["", "## Cycles (feedback loops), graded by their weakest link", "",
          "Evidence rank of a link: 3 = measured in the plant, trial or definitional part_of / precursor_of; "
          "2.5 = measured, figure only; 1.5 = in vitro only; 1 = review or cited claim, model assumption, "
          "or an `implies` assumption; 0.5 = inference. See `cycles.md` for the source-by-source validation.", "",
          "| Cycle | Loop | Weakest link (rank) | Grade |", "|---|---|---|---|"]
    for r in cyc:
        L.append(f"| {r['cycle']} | {r['loop']} | {r['weakest']} ({r['weakest_rank']}) | {r['grade']} |")
    L += ["", "## Atomicity", "", "### Canonical variables and their level / range / scope nodes", ""]
    for v, inst in sorted(variables.items()):
        L.append(f"- `{v}`: " + "; ".join(inst))
    L += ["", "### Aggregates (explicit part_of hierarchy)", ""]
    for a, parts in sorted(aggregates.items()):
        L.append(f"- `{a}` ⊇ " + ", ".join(f"`{p}`" for p in sorted(parts)))
    L += ["", "### Composite nodes (several measures in one node; kept because the documents measured them together)", ""]
    for n, c in sorted(composites):
        L.append(f"- `{n}`: {c}")
    L += ["", f"Nodes without unit or levels: {fmt_list(missing_units)}", "",
          "## Evidence", "",
          f"- Contradicting node pairs (documents disagree): {sum(1 for c in contra if c['level'] == 'node pair')}",
          f"- Range- or level-dependent variable effects (not contradictions): "
          f"{sum(1 for c in contra if c['level'] != 'node pair')}",
          f"- Label map: {len(labels)} document labels, {sum(1 for l in labels if l['node_id'])} mapped, "
          f"{sum(1 for l in labels if l['method'].startswith('alias only'))} mapped by alias only (no claim edge; "
          f"candidates for review), {sum(1 for l in labels if not l['node_id'])} not variables", ""]
    return "\n".join(L) + "\n"


def main():
    """Compute metrics, print the summary and write audit.md."""
    nodes, edges = load(GRAPH)
    after = metrics(nodes, edges)
    before = None
    if len(sys.argv) > 1:
        bn, be = load(sys.argv[1])
        before = metrics(bn, be)
    text = report(before, after, nodes, edges)
    (GRAPH / "audit.md").write_text(text, encoding="utf-8")
    print(text.split("## Node kinds")[0])


if __name__ == "__main__":
    main()
