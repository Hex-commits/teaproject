"""Build the evidence map: the graph drawn as nodes and links, boxed by the topics of Notes.md.

Usage:
    python3 scripts/build_graph_map.py      write connections/graph/map.html

Reads connections/graph/{nodes,edges,topics,contradictions,conflict_review}.csv, the theme table in
connections/README.md and the citations in sources/index.md, and injects them as JSON into
scripts/graph_map_template.html at the /*DATA*/ placeholder. The page draws the graph with Cytoscape.js and
the fCoSE layout; each topic is a compound box, and the per-document claims are grouped into one line per
node pair (or one per paper). Contested links carry the verdict of the conflict review.

The default view draws only levers, compounds that reach the cup, and outcomes. Levers are the report's levers
(build_report.lever_group). A lever that acts on a compound or outcome only through plant steps (states,
signals, defences) gets one collapsed line whose route is kept for the panel.
"""
import csv
import json
import re
from collections import Counter
from datetime import date
from pathlib import Path

from build_report import lever_group

ROOT = Path(__file__).resolve().parent.parent
GRAPH = ROOT / "connections" / "graph"
TEMPLATE = Path(__file__).resolve().parent / "graph_map_template.html"
OUT = GRAPH / "map.html"
CLAIM_TYPES = {"effect", "relevance", "association"}
TIER_ORDER = "ABCD"
SHOWN_LAYERS = {"lever", "compound", "outcome"}
MAX_STEPS = 3
LINKS = {"report": "https://claude.ai/artifact/9Ztd24EMLAQdB2zT1FVZBA",
         "stats": "https://claude.ai/artifact/GTVVuw2df5kmQaRrvqR2x5"}


def read(path):
    """Read a CSV file into a list of dicts."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def short_label(label):
    """Drop a trailing parenthesis from a node label."""
    return re.sub(r"\s*\(.*\)$", "", label)


def sign(value):
    """Return a claim sign as an int, or 'hump'."""
    return value if value == "hump" else int(value or 0)


def layers_data(rows, claims):
    """Return {node id: layer}: lever, compound (carries a cup or body outcome), outcome, or step."""
    kind = {r["node_id"]: r["kind"] for r in rows}
    topic = {r["node_id"]: r["topic"] for r in rows}
    levers = {r["node_id"] for r in rows if r["kind"] in ("driver", "state") and lever_group(r["node_id"], r)}
    carriers = {c["s"] for c in claims if c["ty"] == "relevance" and topic.get(c["t"]) in ("cup", "drinker")}
    layer = {}
    for node_id in kind:
        if kind[node_id] in ("outcome", "aggregate"):
            layer[node_id] = "outcome"
        elif node_id in levers:
            layer[node_id] = "lever"
        elif node_id in carriers:
            layer[node_id] = "compound"
        else:
            layer[node_id] = "step"
    return layer, {r["node_id"]: lever_group(r["node_id"], r) for r in rows if r["node_id"] in levers}


def hop_signs(claims):
    """Return {(source, target): (sign, weakest needed tier)} for causal node pairs with a non-zero effect."""
    signs, best = {}, {}
    for c in claims:
        if c["ty"] == "association":
            continue
        key = (c["s"], c["t"])
        signs.setdefault(key, set())
        if c["sg"] != 0:
            signs[key].add(c["sg"])
        best[key] = min(best.get(key, "D"), c["ti"], key=TIER_ORDER.index)
    out = {}
    for key, found in signs.items():
        if found:
            out[key] = (found.pop() if len(found) == 1 and found != {"hump"} else "mixed", best[key])
    return out, set(signs)


def routes_data(claims, layer):
    """Return collapsed lines: lever → compound or outcome through step nodes only, when no direct link exists."""
    hops, direct = hop_signs(claims)
    successors = {}
    for source, target in hops:
        successors.setdefault(source, []).append(target)
    found = {}

    def walk(path):
        for target in successors.get(path[-1], []):
            if target in path:
                continue
            if layer.get(target) == "step":
                if len(path) <= MAX_STEPS:
                    walk(path + [target])
            elif len(path) > 1 and layer.get(target) in ("compound", "outcome"):
                found.setdefault((path[0], target), []).append(path + [target])

    for node_id, node_layer in layer.items():
        if node_layer == "lever":
            walk([node_id])
    routes = []
    for (source, target), paths in sorted(found.items()):
        if (source, target) in direct:
            continue
        signs, tiers = set(), []
        for path in paths:
            sign, weakest = 1, "A"
            for step in zip(path, path[1:]):
                hop_sign, hop_tier = hops[step]
                sign = "mixed" if "mixed" in (sign, hop_sign) else sign * hop_sign
                weakest = max(weakest, hop_tier, key=TIER_ORDER.index)
            signs.add(sign)
            tiers.append(weakest)
        verdict = {1: "up", -1: "down"}.get(signs.pop(), "mixed") if len(signs) == 1 else "mixed"
        routes.append({"id": f"r:{source}|{target}", "s": source, "t": target, "v": verdict,
                       "ti": min(tiers, key=TIER_ORDER.index), "paths": paths})
    return routes


def nodes_data(rows, layer, groups):
    """Return the node list; nodes whose short label would be ambiguous keep their full label."""
    short = {r["node_id"]: short_label(r["label"]) for r in rows}
    taken = Counter(short.values())
    return [{"id": r["node_id"], "label": r["label"],
             "short": short[r["node_id"]] if taken[short[r["node_id"]]] == 1 else r["label"],
             "kind": r["kind"], "topic": r["topic"], "stage": r["stage"], "variable": r["variable"],
             "unit": r["unit_or_levels"], "polarity": r["polarity"], "vid": r["variable_id"],
             "qual": r["qualifier"], "composite": r["composite"],
             "aliases": [a for a in r["aliases"].split("|") if a and not a.startswith("outcome:")],
             "note": r["note"], "layer": layer[r["node_id"]], "group": groups.get(r["node_id"], "")} for r in rows]


def edges_data():
    """Return (claims, structural edges) with short keys."""
    claims, structure = [], []
    for e in read(GRAPH / "edges.csv"):
        if e["edge_type"] in CLAIM_TYPES:
            claims.append({"id": e["claim_id"], "s": e["source"], "t": e["target"], "ty": e["edge_type"],
                           "d": e["document"], "loc": e["location"], "sg": sign(e["sign"]),
                           "mag": e["magnitude"], "dir": e["direction_text"], "con": e["contrast"],
                           "sc": e["scope"], "ev": e["evidence_type"], "ti": e["tier"] or "D",
                           "ch": "" if e["chain"] == "—" else e["chain"], "th": e["theme"],
                           "b": e["basis"], "no": e["note"]})
        else:
            structure.append({"id": e["claim_id"], "s": e["source"], "t": e["target"], "ty": e["edge_type"],
                              "d": e["document"], "no": e["note"], "con": e["contrast"]})
    return claims, structure


def topics_data(nodes):
    """Return the topics in Notes.md order with their theme files and node counts."""
    per_topic = Counter(n["topic"] for n in nodes)
    return [{"id": t["topic"], "label": t["label"], "heading": t["notes_heading"],
             "files": [f + ".md" for f in t["theme_files"].split("|") if f], "note": t["note"],
             "shared": not t["notes_heading"], "n": per_topic[t["topic"]]}
            for t in sorted(read(GRAPH / "topics.csv"), key=lambda t: int(t["order"]))]


def themes_data():
    """Return {theme file: description} from the file table in connections/README.md."""
    text = (ROOT / "connections" / "README.md").read_text(encoding="utf-8")
    return {m.group(1): m.group(2).strip()
            for m in re.finditer(r"^\| \[([a-z-]+\.md)\]\([^)]*\) \| (.+?) \|$", text, re.M)}


def docs_data():
    """Return {key: {cite, doi, ok}} from the citations and status tables in sources/index.md."""
    text = (ROOT / "sources" / "index.md").read_text(encoding="utf-8")
    status = {m.group(1): m.group(2) == "✓" for m in re.finditer(r"^\| ([a-z0-9-]+) \| (✓|✗) \|", text, re.M)}
    out = {}
    for m in re.finditer(r"^- \*\*([a-z0-9-]+)\*\*\s*[:—–-]\s*(.+)$", text, re.M):
        cite = m.group(2).strip()
        doi = re.search(r"https?://doi\.org/\S+", cite)
        out[m.group(1)] = {"cite": cite, "doi": doi.group(0).rstrip(".") if doi else "",
                           "ok": status.get(m.group(1), True)}
    return out


def reviews_data():
    """Return {'source|target': {v, l, x}}: the conflict verdicts, including pairs whose conflict was removed."""
    out = {f"{c['source']}|{c['target']}": {"v": c["verdict"], "l": c["leaning"], "x": c["explanation"]}
           for c in read(GRAPH / "contradictions.csv") if c["level"] == "node pair" and c["verdict"]}
    for r in read(GRAPH / "conflict_review.csv"):
        if r["verdict"] == "removed":
            out[f"{r['source']}|{r['target']}"] = {"v": "removed", "l": r["leaning"],
                                                    "x": f"{r['explanation']} {r['change']}"}
    return out


def main():
    """Collect the data and write the page."""
    rows = read(GRAPH / "nodes.csv")
    claims, structure = edges_data()
    layer, groups = layers_data(rows, claims)
    nodes = nodes_data(rows, layer, groups)
    routes = routes_data(claims, layer)
    docs = docs_data()
    papers = {c["d"] for c in claims if c["d"] in docs}
    pairs = {(c["s"], c["t"], c["ty"] == "association") for c in claims}
    data = {"built": date.today().isoformat(), "links": LINKS, "topics": topics_data(nodes),
            "themes": themes_data(), "nodes": nodes, "claims": claims, "structure": structure, "routes": routes,
            "reviews": reviews_data(), "docs": {k: v for k, v in docs.items() if k in papers},
            "counts": {"nodes": len(nodes), "claims": len(claims), "pairs": len(pairs), "papers": len(papers)}}
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = TEMPLATE.read_text(encoding="utf-8").replace("/*DATA*/", payload, 1)
    OUT.write_text(html, encoding="utf-8")
    shown = sum(1 for n in nodes if n["layer"] in SHOWN_LAYERS)
    print(f"OK: {len(nodes)} nodes ({shown} in the lever view), {len(claims)} claims in {len(pairs)} links, "
          f"{len(routes)} collapsed routes, {len(structure)} structural edges, {len(papers)} papers -> {OUT} "
          f"({len(html) // 1024} KB)")


if __name__ == "__main__":
    main()
