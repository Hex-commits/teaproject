"""Build the tea process map: every tea type's route through the processing steps, drawn as a graph.

Usage:
    python3 scripts/build_process_map.py      write connections/process/process.graphml and process-map.html

Inputs (connections/process/, edited by hand):
    steps.csv        the processing steps shared by all teas, with the evidence-graph node of each step
    teas.csv         the finished teas; 'via' and 'branch_at' let a route start from another tea's route
    transitions.csv  one row per arrow of a route: what the step hands to the next ('handed_on', the short
                     label on the arrow; 'detail', with magnitudes), conditions, source and evidence tier
    varieties.csv    famous named teas matched to a tea type: origin, leaf, what is special, the steps and the
                     evidence-graph levers and compounds behind it, source and tier
The chemistry of each step comes from connections/graph/edges.csv (the evidence graph), and the citations
from sources/index.md. The page is scripts/process_map_template.html with the data injected at /*DATA*/.
"""
import csv
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_graph_map as gm

ROOT = Path(__file__).resolve().parent.parent
PROCESS = ROOT / "connections" / "process"
GRAPH = ROOT / "connections" / "graph"
TEMPLATE = Path(__file__).resolve().parent / "process_map_template.html"
OUT = PROCESS / "process-map.html"
KEY = re.compile(r"\b[a-z]+\d{4}[a-z]?(?:-[a-z0-9]+)?\b")
LINKS = {"report": "https://claude.ai/artifact/9Ztd24EMLAQdB2zT1FVZBA",
         "evidence": "https://claude.ai/artifact/C192pV7fpcyX2M3U1CXPmh"}


def routes(teas, transitions):
    """Return {tea: [transition index, ...]} in route order, following 'via' / 'branch_at' for branched teas."""
    own = defaultdict(list)
    for i, t in enumerate(transitions):
        own[t["tea_id"]].append(i)
    for tid, idx in own.items():
        idx.sort(key=lambda i: int(transitions[i]["order"]))
    out = {}
    for tid, tea in teas.items():
        path = []
        if tea["via"]:
            base = out.get(tea["via"]) or own[tea["via"]]
            for i in base:
                path.append(i)
                if transitions[i]["to"] == tea["branch_at"]:
                    break
            else:
                sys.exit(f"{tid}: branch step {tea['branch_at']} is not on the route of {tea['via']}")
        path += own[tid]
        out[tid] = path
    return out


def check(teas, steps, transitions, route):
    """Stop unless every route runs from the fresh leaf to its own tea without gaps."""
    for tid, path in route.items():
        if not path:
            sys.exit(f"{tid}: no transitions")
        if transitions[path[0]]["from"] != "fresh_leaf":
            sys.exit(f"{tid}: route does not start at the fresh leaf")
        if transitions[path[-1]]["to"] != "tea:" + tid:
            sys.exit(f"{tid}: route does not end at tea:{tid}")
        for a, b in zip(path, path[1:]):
            if transitions[a]["to"] != transitions[b]["from"]:
                sys.exit(f"{tid}: gap between {transitions[a]['to']} and {transitions[b]['from']}")
        if teas[tid]["defining_step"] not in steps:
            sys.exit(f"{tid}: unknown defining step {teas[tid]['defining_step']}")


def step_evidence(steps):
    """Return {step: [effect claim pairs]} from the evidence graph, for steps that map to a graph node."""
    labels = {n["node_id"]: gm.short_label(n["label"]) for n in gm.read(GRAPH / "nodes.csv")}
    by_pair = defaultdict(list)
    for e in gm.read(GRAPH / "edges.csv"):
        if e["edge_type"] == "effect":
            by_pair[(e["source"], e["target"])].append(e)
    out = {}
    for s in steps.values():
        node = s["graph_node"]
        rows = []
        for (src, tgt), claims in by_pair.items():
            if src != node:
                continue
            signs = {c["sign"] for c in claims}
            verdict = ("mixed" if len(signs) > 1 else
                       {"1": "up", "-1": "down", "0": "none", "hump": "hump"}.get(next(iter(signs)), "none"))
            docs = sorted({c["document"] for c in claims})
            best = min(c["tier"] or "D" for c in claims)
            rows.append({"target": tgt, "label": labels.get(tgt, tgt), "verdict": verdict, "docs": docs,
                         "tier": best, "basis": claims[0]["basis"]})
        rows.sort(key=lambda r: (r["verdict"] == "none", -len(r["docs"]), r["tier"], r["label"]))
        out[s["step_id"]] = rows
    return out


def check_varieties(varieties, steps, teas, graph_ids):
    """Stop unless every famous tea names a known tea type, known steps and known evidence-graph nodes."""
    errors = []
    for v in varieties:
        if v["tea_id"] not in teas:
            errors.append(f"{v['variety_id']}: unknown tea type {v['tea_id']}")
        errors += [f"{v['variety_id']}: unknown step {s}" for s in filter(None, v["steps"].split("|")) if s not in steps]
        errors += [f"{v['variety_id']}: {n} is not an evidence-graph node" for col in ("levers", "compounds")
                   for n in filter(None, v[col].split("|")) if n not in graph_ids]
    if len({v["variety_id"] for v in varieties}) != len(varieties):
        errors.append("duplicate variety_id")
    if errors:
        sys.exit("varieties.csv: " + "; ".join(errors))


def graphml(steps, teas, transitions, varieties, path):
    """Write steps, teas and famous teas as nodes; route arrows and 'variety of' links as edges."""
    ns = "http://graphml.graphdrawing.org/xmlns"
    ET.register_namespace("", ns)
    root = ET.Element(f"{{{ns}}}graphml")
    node_keys = ["kind", "label", "what_happens", "typical_conditions", "graph_node", "chinese", "examples",
                 "oxidation", "defining_step", "special", "cup", "chain", "origin", "leaf", "detail", "steps", "levers",
                 "compounds", "source", "tier"]
    edge_keys = ["relation", "tea_id", "order", "handed_on", "detail", "conditions", "source", "tier"]
    for k in node_keys:
        ET.SubElement(root, f"{{{ns}}}key", id=f"n_{k}", **{"for": "node", "attr.name": k, "attr.type": "string"})
    for k in edge_keys:
        ET.SubElement(root, f"{{{ns}}}key", id=f"e_{k}", **{"for": "edge", "attr.name": k, "attr.type": "string"})
    g = ET.SubElement(root, f"{{{ns}}}graph", id="tea-process", edgedefault="directed")
    for s in steps.values():
        el = ET.SubElement(g, f"{{{ns}}}node", id=s["step_id"])
        for k in node_keys:
            ET.SubElement(el, f"{{{ns}}}data", key=f"n_{k}").text = "step" if k == "kind" else s.get(k, "")
    for t in teas.values():
        el = ET.SubElement(g, f"{{{ns}}}node", id="tea:" + t["tea_id"])
        for k in node_keys:
            ET.SubElement(el, f"{{{ns}}}data", key=f"n_{k}").text = "tea" if k == "kind" else t.get(k, "")
    for v in varieties:
        el = ET.SubElement(g, f"{{{ns}}}node", id="variety:" + v["variety_id"])
        fields = dict(v, kind="variety", label=v["name"], chinese=v["local_name"])
        for k in node_keys:
            ET.SubElement(el, f"{{{ns}}}data", key=f"n_{k}").text = fields.get(k, "")
    for i, t in enumerate(transitions):
        el = ET.SubElement(g, f"{{{ns}}}edge", id=f"T{i + 1:03d}", source=t["from"], target=t["to"])
        for k in edge_keys:
            ET.SubElement(el, f"{{{ns}}}data", key=f"e_{k}").text = "next_step" if k == "relation" else t[k]
    for v in varieties:
        el = ET.SubElement(g, f"{{{ns}}}edge", id="V:" + v["variety_id"], source="variety:" + v["variety_id"],
                           target="tea:" + v["tea_id"])
        for k in edge_keys:
            value = {"relation": "variety_of", "tea_id": v["tea_id"], "source": v["source"], "tier": v["tier"]}.get(k, "")
            ET.SubElement(el, f"{{{ns}}}data", key=f"e_{k}").text = value
    ET.indent(root)
    ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)


def main():
    """Check the routes, collect the data and write the GraphML and the page."""
    steps = {s["step_id"]: s for s in gm.read(PROCESS / "steps.csv")}
    teas = {t["tea_id"]: t for t in gm.read(PROCESS / "teas.csv")}
    transitions = gm.read(PROCESS / "transitions.csv")
    ids = set(steps) | {"tea:" + t for t in teas}
    bad = [(t["tea_id"], t["from"], t["to"]) for t in transitions
           if t["from"] not in ids or t["to"] not in ids or t["tea_id"] not in teas]
    if bad:
        sys.exit(f"transitions refer to unknown steps or teas: {bad}")
    route = routes(teas, transitions)
    check(teas, steps, transitions, route)
    varieties = gm.read(PROCESS / "varieties.csv")
    graph_nodes = {n["node_id"]: n for n in gm.read(GRAPH / "nodes.csv")}
    check_varieties(varieties, steps, teas, set(graph_nodes))
    evidence = step_evidence(steps)
    docs = gm.docs_data()
    used = set()
    for t in transitions:
        used |= set(KEY.findall(t["source"]))
    for rows in evidence.values():
        for r in rows:
            used |= set(r["docs"])
    for v in varieties:
        used |= set(KEY.findall(v["source"]))
    linked = {n for v in varieties for col in ("levers", "compounds") for n in v[col].split("|") if n}
    node_labels = {n: gm.short_label(graph_nodes[n]["label"]) for n in linked}
    graphml(steps, teas, transitions, varieties, PROCESS / "process.graphml")
    themes = gm.themes_data()
    data = {"built": date.today().isoformat(), "links": LINKS, "steps": list(steps.values()),
            "teas": list(teas.values()), "transitions": transitions, "routes": route, "evidence": evidence,
            "varieties": varieties, "nodeLabels": node_labels,
            "themes": {k: v for k, v in themes.items() if k in ("tea-types.md", "processing.md", "storage.md")},
            "docs": {k: v for k, v in docs.items() if k in used}}
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = TEMPLATE.read_text(encoding="utf-8").replace("/*DATA*/", payload, 1)
    OUT.write_text(html, encoding="utf-8")
    missing = sorted(k for k in used if k not in docs)
    print(f"OK: {len(steps)} steps, {len(teas)} teas, {len(transitions)} transitions, {len(varieties)} famous teas, "
          f"{sum(len(v) for v in evidence.values())} step effects from the evidence graph -> {OUT} "
          f"({len(html) // 1024} KB)")
    if missing:
        print(f"    keys without a citation in sources/index.md: {missing}")


if __name__ == "__main__":
    main()
