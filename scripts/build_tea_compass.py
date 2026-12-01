"""Build Tea Compass: the reader-facing overview of what changes a cup of tea.

Usage:
    python3 scripts/build_tea_compass.py      write connections/compass/tea-compass.html

Reads the matrix (nodes, edges, outcomes, relevance), the lever categories in
connections/compass/lever_categories.csv (general category, specific setting, where it is decided), the
process tables (teas, steps, transitions) and the graph's paper count, and injects them as JSON into
scripts/tea_compass_template.html at the /*DATA*/ placeholder. Levers and their cup impacts are the ones
the Leaf to Cup report uses (build_report.lever_group and relevance_matrix.propagate). The build stops
when a lever has no category.
"""
import csv
import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

import build_matrix as bm
import relevance_matrix as rm
from build_report import lever_group

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = Path(__file__).resolve().parent / "tea_compass_template.html"
OUT = ROOT / "connections" / "compass" / "tea-compass.html"
CATEGORIES = ROOT / "connections" / "compass" / "lever_categories.csv"
PROCESS = ROOT / "connections" / "process"
GRAPH = ROOT / "connections" / "graph"
KEY = re.compile(r"[a-z]+\d{4}[a-z]?(?:-[a-z0-9]+)?")
LINKS = {"report": "https://claude.ai/artifact/9Ztd24EMLAQdB2zT1FVZBA",
         "map": "https://claude.ai/artifact/C192pV7fpcyX2M3U1CXPmh"}


def read(path):
    """Read a CSV file into a list of dicts."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def levers_data(nodes, cells):
    """Return (levers with category, setting, where and impact on each outcome; categories in file order).

    A category is listed under the place where most of its settings are decided.
    """
    rows = read(CATEGORIES)
    known = {r["node_id"]: r for r in rows}
    levers = {c for c, _ in cells if nodes[c]["category"] and lever_group(c, nodes[c])}
    missing = sorted(levers - set(known))
    if missing:
        sys.exit(f"levers without a category in {CATEGORIES.name}: {missing}")
    out = []
    for r in rows:
        c = r["node_id"]
        if c not in levers:
            continue
        effects = {o: {"i": cell["impact"], "m": cell["marker"], "x": cell["offsetting"]}
                   for (cause, o), cell in cells.items() if cause == c}
        out.append({"id": c, "category": r["category"], "setting": r["setting"], "where": r["where"],
                    "effects": effects})
    categories = []
    for name in dict.fromkeys(l["category"] for l in out):
        members = [l for l in out if l["category"] == name]
        home = Counter(l["where"] for l in members).most_common(1)[0][0]
        categories.append({"name": name, "where": home, "levers": [l["id"] for l in members]})
    return out, categories


def teas_data():
    """Return the tea types with their cup description, key step and full route through the steps."""
    steps = {s["step_id"]: s["label"] for s in read(PROCESS / "steps.csv")}
    by_tea = {}
    for t in read(PROCESS / "transitions.csv"):
        by_tea.setdefault(t["tea_id"], []).append(t)
    for rows in by_tea.values():
        rows.sort(key=lambda r: int(r["order"]))

    def own_route(tea_id):
        rows = by_tea.get(tea_id, [])
        if not rows:
            return []
        return [rows[0]["from"]] + [r["to"] for r in rows if not r["to"].startswith("tea:")]

    out = []
    for t in read(PROCESS / "teas.csv"):
        route = own_route(t["tea_id"])
        if t["via"]:
            parent = own_route(t["via"])
            route = parent[:parent.index(t["branch_at"]) + 1] + [s for s in route if s != t["branch_at"]]
        out.append({"id": t["tea_id"], "name": t["label"], "local": t["chinese"], "examples": t["examples"],
                    "cup": t["cup"], "key": steps.get(t["defining_step"], ""),
                    "route": [steps[s] for s in route if s in steps and s != "fresh_leaf"]})
    return out


def papers():
    """Return the number of papers behind the evidence graph."""
    docs = {e["document"] for e in read(GRAPH / "edges.csv")
            if e["edge_type"] in ("effect", "relevance", "association") and KEY.fullmatch(e["document"] or "")}
    return len(docs)


def main():
    """Collect the data and write the page."""
    nodes, edges = bm.load()
    outcomes, weights = rm.load_csv("outcomes.csv"), rm.load_csv("relevance.csv")
    cells = rm.propagate(edges, weights, nodes)
    levers, categories = levers_data(nodes, cells)
    teas = teas_data()
    data = {"built": date.today().isoformat(), "pages": LINKS, "papers": papers(),
            "outcomes": [{"id": o["id"], "group": o["group"]} for o in outcomes], "levers": levers,
            "categories": categories, "teas": teas}
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = TEMPLATE.read_text(encoding="utf-8").replace("/*DATA*/", payload, 1)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    print(f"OK: {len(levers)} levers in {len(categories)} categories, {len(teas)} teas -> {OUT} ({len(html) // 1024} KB)")


if __name__ == "__main__":
    main()
