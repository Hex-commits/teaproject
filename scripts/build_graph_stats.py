"""Build the interactive statistics page for the evidence graph.

Usage:
    .venv/bin/python scripts/build_graph_stats.py      write connections/graph/stats.html

Reads connections/graph/{nodes,edges,contradictions,label_map}.csv and sources/index.md, computes node,
edge, document and cycle statistics (cycles graded with scripts/audit_graph.py), and injects them as JSON
into scripts/graph_stats_template.html at the /*DATA*/ placeholder. Needs networkx (project .venv).
"""
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit_graph as ag

ROOT = Path(__file__).resolve().parent.parent
GRAPH = ROOT / "connections" / "graph"
TEMPLATE = Path(__file__).resolve().parent / "graph_stats_template.html"
OUT = GRAPH / "stats.html"
CLAIMS = {"effect", "relevance", "association"}
CAUSAL = {"effect", "relevance", "part_of", "precursor_of", "implies"}


def read(path):
    """Read a CSV file into a list of dicts."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def citations():
    """Return {key: (short citation, retrieved?, is_review)} parsed from sources/index.md."""
    text = (ROOT / "sources" / "index.md").read_text(encoding="utf-8")
    status, review = {}, set()
    for line in text.splitlines():
        m = re.match(r"\| ([a-z0-9-]+) \| (✓|✗) \|(.*)", line)
        if m:
            status[m.group(1)] = m.group(2) == "✓"
            if "review" in m.group(3).lower():
                review.add(m.group(1))
    out = {}
    for m in re.finditer(r"^- \*\*([a-z0-9-]+)\*\*\s*[:—–-]?\s*(.+)$", text, re.M):
        key, rest = m.group(1), m.group(2)
        author = rest.split(",")[0].strip()
        year = re.search(r"\((\d{4}[a-z]?)\)", rest)
        title = re.search(r"\(\d{4}[a-z]?\)\.\s*(.+?)(?:\.\s*\*|\*)", rest)
        short = f"{author} ({year.group(1) if year else '?'})"
        if title:
            t = re.sub(r"<[^>]+>|\*", "", title.group(1)).strip()
            short += " · " + (t[:110] + "…" if len(t) > 110 else t)
        out[key] = (short, status.get(key, True), key in review)
    return out


def main():
    """Compute the statistics and write the page."""
    nodes = read(GRAPH / "nodes.csv")
    edges = read(GRAPH / "edges.csv")
    contra = read(GRAPH / "contradictions.csv")
    labels = read(GRAPH / "label_map.csv")
    cites = citations()
    nmap = {n["node_id"]: n for n in nodes}
    claims = [e for e in edges if e["edge_type"] in CLAIMS]
    structural = [e for e in edges if e["edge_type"] not in CLAIMS]

    sig = defaultdict(set)
    for e in edges:
        if e["edge_type"] in CAUSAL:
            sig[(e["source"], e["target"])].add(str(e["sign"]))
    live = {k for k, v in sig.items() if v != {"0"}}
    indeg, outdeg = Counter(), Counter()
    for s, t in live:
        outdeg[s] += 1
        indeg[t] += 1
    touch_claims, touch_docs, touch_tiers = Counter(), defaultdict(set), defaultdict(Counter)
    for e in claims:
        for x in (e["source"], e["target"]):
            touch_claims[x] += 1
            touch_docs[x].add(e["document"])
            touch_tiers[x][e["tier"] or "D"] += 1

    node_rows = []
    for n in nodes:
        i = n["node_id"]
        node_rows.append({"id": i, "label": n["label"], "kind": n["kind"], "stage": n["stage"],
                          "category": n["category"], "variable": n["variable_id"], "qualifier": n["qualifier"],
                          "composite": n["composite"], "groups": n["groups"], "unit": n["unit_or_levels"],
                          "polarity": n["polarity"], "in": indeg[i], "out": outdeg[i],
                          "claims": touch_claims[i], "docs": len(touch_docs[i]),
                          "tiers": dict(touch_tiers[i])})

    claim_rows = [{"s": e["source"], "t": e["target"], "type": e["edge_type"], "doc": e["document"],
                   "sign": str(e["sign"]), "tier": e["tier"] or "D", "ev": e["evidence_type"],
                   "loc": e["location"], "scope": e["scope"][:120],
                   "basis": (e["note"] or e["basis"])[:200]} for e in claims]
    struct_rows = [{"s": e["source"], "t": e["target"], "type": e["edge_type"], "sign": str(e["sign"]),
                    "doc": e["document"], "note": e["note"][:160]} for e in structural]

    by_doc = defaultdict(list)
    for e in claims:
        by_doc[e["document"]].append(e)
    doc_rows = []
    for d, es in by_doc.items():
        short, retrieved, review_flag = cites.get(d.strip("()"), (d, True, False))
        review_share = sum(e["evidence_type"] == "review or cited claim" for e in es) / len(es)
        doc_rows.append({"key": d, "cite": short, "claims": len(es),
                         "pairs": len({(e["source"], e["target"]) for e in es}),
                         "tiers": dict(Counter(e["tier"] or "D" for e in es)),
                         "review": review_flag or review_share >= 0.5, "retrieved": retrieved})

    cycles = ag.grade_cycles({n["node_id"]: n for n in nodes}, edges)
    data = {
        "built": date.today().isoformat(),
        "nodes": node_rows, "claims": claim_rows, "structural": struct_rows, "docs": doc_rows,
        "contradictions": [c for c in contra if c["level"] == "node pair"],
        "rangeDependent": [c for c in contra if c["level"] != "node pair"],
        "cycles": cycles,
        "labels": {"rows": len(labels), "chain": sum(l["method"].startswith("finding row") for l in labels),
                   "alias": sum(l["method"].startswith("alias only") for l in labels),
                   "none": sum(not l["node_id"] for l in labels)},
        "zeroPairs": len([k for k, v in sig.items() if v == {"0"}]),
    }
    html = TEMPLATE.read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    OUT.write_text(html.replace("/*DATA*/", payload), encoding="utf-8")
    print(f"OK: {OUT} ({OUT.stat().st_size // 1024} KB): {len(node_rows)} nodes, {len(claim_rows)} claims, "
          f"{len(doc_rows)} documents, {len(cycles)} cycles")


if __name__ == "__main__":
    main()
