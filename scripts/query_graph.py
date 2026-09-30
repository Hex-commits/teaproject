"""Query the evidence graph (connections/graph/tea.graphml) with networkx.

Setup (once):  python3 -m venv .venv && .venv/bin/pip install networkx
Usage:
    .venv/bin/python scripts/query_graph.py node NODE              vocabulary entry, in- and out-edges
    .venv/bin/python scripts/query_graph.py evidence SOURCE TARGET per-document claims for one pair
    .venv/bin/python scripts/query_graph.py contradictions         pairs whose documents disagree in sign
    .venv/bin/python scripts/query_graph.py paths SOURCE TARGET [MAX_HOPS]
                                                                   causal paths, each with the product of
                                                                   per-pair consensus signs
    .venv/bin/python scripts/query_graph.py document KEY           every claim made by one document
    .venv/bin/python scripts/query_graph.py stats                  graph size and degree leaders

The graph is a MultiDiGraph: one edge per (source, target, document) claim, so disagreeing
documents are parallel edges. A pair's consensus sign is used for path signs only when every
document agrees; otherwise the pair is marked '±' and the path sign becomes '±'.

Paths follow causal edges only (effect, relevance, part_of, precursor_of, implies); association
and instance_of edges are never traversed. A canonical variable (e.g. air_temperature) as SOURCE
expands to its level / range nodes, and each path's sign is given in the variable's direction.
"""
import sys
from collections import Counter
from pathlib import Path

import networkx as nx

GRAPHML = Path(__file__).resolve().parent.parent / "connections" / "graph" / "tea.graphml"
CAUSAL = {"effect", "relevance", "part_of", "precursor_of", "implies"}


def load():
    """Load the evidence graph as a networkx MultiDiGraph."""
    return nx.read_graphml(GRAPHML, force_multigraph=True)


def claims(g, u, v, causal_only=False):
    """Return the attribute dicts on all parallel edges u → v (optionally causal types only)."""
    data = g.get_edge_data(u, v) or {}
    rows = [d for d in data.values() if not causal_only or d.get("edge_type") in CAUSAL]
    return sorted(rows, key=lambda d: d.get("document", ""))


def causal_view(g):
    """Return a simple DiGraph containing only causal edges."""
    h = nx.DiGraph()
    h.add_nodes_from(g.nodes)
    h.add_edges_from((u, v) for u, v, d in g.edges(data=True) if d.get("edge_type") in CAUSAL)
    return h


def instances(g, node):
    """Return [(instance, polarity)] for a canonical variable, or [(node, 1)] for any other node."""
    inst = [(u, int(d["sign"])) for u, _, d in g.in_edges(node, data=True) if d.get("edge_type") == "instance_of"]
    return inst or [(node, 1)]


def consensus(g, u, v):
    """Return the shared sign of all causal edges u → v, or '±' when they disagree."""
    signs = {c["sign"] for c in claims(g, u, v, causal_only=True)}
    return signs.pop() if len(signs) == 1 else "±"


def show_claim(c, u=None, v=None):
    """Format one claim or structural edge as a single line."""
    head = f"{u} → {v}  " if u else ""
    return (f"  {head}[{c['sign']:>4}] {c['edge_type'][:11]:<11} {c['document']:<16} {c['location'][:24]:<24} "
            f"tier {c['tier'] or '-':<3} {c['sign_method']:<10} {(c['note'] or c['basis'])[:80]}")


def cmd_node(g, node):
    """Print a node's vocabulary entry and its incoming and outgoing pairs."""
    if node not in g:
        sys.exit(f"unknown node '{node}'")
    a = g.nodes[node]
    print(f"{node}: {a['label']}\n  kind {a['kind']}, stage {a['stage']}, category {a['category']}")
    print(f"  variable: {a['variable']}\n  unit / levels: {a['unit_or_levels']}\n  polarity: {a['polarity']}")
    print(f"  groups: {a['groups'] or '-'}")
    if a.get("variable_id"):
        print(f"  level / range of variable {a['variable_id']}: {a['qualifier']} (polarity {a['polarity_vs_variable']})")
    if a.get("composite"):
        print(f"  composite of: {a['composite']}")
    inst = [(u, p) for u, p in instances(g, node) if u != node]
    if inst:
        print("  levels / ranges: " + ", ".join(f"{u} ({'+' if p > 0 else '−'})" for u, p in inst))
    for title, pairs in (("in", sorted({u for u, _ in g.in_edges(node)})),
                         ("out", sorted({v for _, v in g.out_edges(node)}))):
        print(f"  {title}-edges ({len(pairs)} pairs):")
        for other in pairs:
            u, v = (other, node) if title == "in" else (node, other)
            docs = ", ".join(c["document"] for c in claims(g, u, v))
            print(f"    {u} → {v}  consensus {consensus(g, u, v)}  [{docs}]")


def cmd_evidence(g, u, v):
    """Print every per-document claim for one pair."""
    cs = claims(g, u, v)
    if not cs:
        sys.exit(f"no claims for {u} → {v}")
    print(f"{u} → {v}: {len(cs)} claim(s), consensus {consensus(g, u, v)}")
    for c in cs:
        print(show_claim(c))
        if c["contrast"] or c["scope"]:
            print(f"      contrast: {c['contrast'][:80]}  scope: {c['scope'][:80]}")


def cmd_contradictions(g):
    """Print every pair whose documents report different signs."""
    pairs = sorted({(u, v) for u, v, d in g.edges(data=True)
                    if d.get("edge_type") in ("effect", "relevance") and consensus(g, u, v) == "±"})
    print(f"{len(pairs)} contradicting pairs")
    for u, v in pairs:
        print(f"{u} → {v}")
        for c in claims(g, u, v, causal_only=True):
            print(show_claim(c))


def cmd_paths(g, u, v, max_hops=3):
    """Print causal simple paths from u (or its levels / ranges) to v with the product of consensus signs."""
    simple = causal_view(g)
    found = 0
    for start, polarity in instances(g, u):
        for path in nx.all_simple_paths(simple, start, v, cutoff=max_hops):
            sign, docs = polarity, []
            for a, b in zip(path, path[1:]):
                s = consensus(g, a, b)
                if sign not in ("±", "hump"):
                    sign = s if s in ("±", "hump") else sign * int(s)
                docs.append("/".join(c["document"] for c in claims(g, a, b, causal_only=True)))
            found += 1
            print(f"[{sign:>4}] " + " → ".join(path) + f"   ({'; '.join(docs)})")
    if not found:
        print(f"no causal path from {u} to {v} within {max_hops} hops")


def cmd_document(g, key):
    """Print every claim made by one document."""
    rows = [(u, v, d) for u, v, d in g.edges(data=True) if d.get("document") == key]
    print(f"{key}: {len(rows)} claim(s)")
    for u, v, d in sorted(rows, key=lambda r: (r[0], r[1])):
        print(show_claim(d, u, v))


def cmd_stats(g):
    """Print graph size, pair and document counts, and the most connected nodes."""
    pairs = {(u, v) for u, v in g.edges()}
    docs = Counter(d["document"] for _, _, d in g.edges(data=True))
    print(f"{g.number_of_nodes()} nodes, {g.number_of_edges()} claims over {len(pairs)} pairs, {len(docs)} documents")
    print("kinds:", dict(Counter(a["kind"] for _, a in g.nodes(data=True))))
    print("most cited documents:", docs.most_common(8))
    deg = sorted(g.degree(), key=lambda x: -x[1])[:10]
    print("most connected nodes:", deg)


def main():
    """Dispatch the command-line query."""
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    g = load()
    cmd, rest = args[0], args[1:]
    if cmd == "node" and len(rest) == 1:
        cmd_node(g, rest[0])
    elif cmd == "evidence" and len(rest) == 2:
        cmd_evidence(g, *rest)
    elif cmd == "contradictions":
        cmd_contradictions(g)
    elif cmd == "paths" and len(rest) in (2, 3):
        cmd_paths(g, rest[0], rest[1], int(rest[2]) if len(rest) == 3 else 3)
    elif cmd == "document" and len(rest) == 1:
        cmd_document(g, rest[0])
    elif cmd == "stats":
        cmd_stats(g)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
