import json
import re
from datetime import date
from pathlib import Path

import build_matrix as bm
import impact
import relevance_matrix as rm
from build_graph_map import docs_data
from build_tea_compass import CATEGORIES, KEY, LINKS, read

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = Path(__file__).resolve().parent / "aroma_wheel_template.html"
OUT = ROOT / "connections" / "compass" / "aroma-wheel.html"
AROMA_GROUP = "Aroma"
PAGES = {**LINKS, "compass": "https://claude.ai/artifact/NotmEC17Mos1ScWT3LHjM9",
         "itma": "https://teamasters.org/itma-tea-aroma-wheel/"}


def evidence(row):
    """Return the impact, marker, tier, source and basis of an edge or relevance row."""
    return {"i": row["impact"], "m": row["marker"], "t": row["tier"], "s": row["source"], "b": row["basis"]}


def without_parenthesis(label):
    """Return a label without its trailing parenthesis."""
    return re.sub(r"\s*\(.*\)$", "", label)


def path_order(path, categories):
    """Return a sort key that runs from strong raises through disputed paths to strong drops."""
    strength = impact.sign(path["i"]) * impact.strength(path["i"])
    lever = categories[path["lever"]]
    return -strength, lever["category"], lever["setting"]


def notes_data(nodes, outcomes, cells, categories):
    """Return the aroma notes, each with its compounds and every lever path into them."""
    notes = []
    for o in outcomes:
        if o["group"] != AROMA_GROUP:
            continue
        compounds = {}
        for (cause, outcome), cell in cells.items():
            if outcome != o["id"] or cause not in categories:
                continue
            for p in cell["paths"]:
                node = p["w"]["node"]
                compound = compounds.setdefault(node, {
                    "id": node, "name": without_parenthesis(nodes[node]["label"]), "label": nodes[node]["label"],
                    "weight": evidence(p["w"]), "paths": []})
                compound["paths"].append({"lever": cause, "i": p["impact"], "edge": evidence(p["edge"])})
        for compound in compounds.values():
            compound["paths"].sort(key=lambda p: path_order(p, categories))
        ordered = sorted(compounds.values(), key=lambda c: (-impact.strength(c["weight"]["i"]), -len(c["paths"]), c["name"]))
        notes.append({"id": o["id"], "name": o["short"].capitalize(), "label": o["label"], "compounds": ordered})
    return notes


def levers_data(notes, cells, categories):
    """Return {lever: category, setting, where and its net impact on each aroma note} for the levers on the wheel."""
    levers = {}
    for note in notes:
        for compound in note["compounds"]:
            for path in compound["paths"]:
                lever = levers.setdefault(path["lever"], {**{k: categories[path["lever"]][k] for k in ("category", "setting", "where")},
                                                          "notes": {}})
                cell = cells[(path["lever"], note["id"])]
                lever["notes"][note["id"]] = {"i": cell["impact"], "m": cell["marker"], "x": cell["offsetting"]}
    return levers


def cited_keys(notes):
    """Return the citation keys named in the evidence shown on the wheel."""
    sources = [c["weight"]["s"] for n in notes for c in n["compounds"]]
    sources += [p["edge"]["s"] for n in notes for c in n["compounds"] for p in c["paths"]]
    return {k for s in sources for k in KEY.findall(s)}


def main():
    """Collect the data and write the page."""
    nodes, edges = bm.load()
    outcomes, weights = rm.load_csv("outcomes.csv"), rm.load_csv("relevance.csv")
    cells = rm.propagate(edges, weights, nodes)
    categories = {r["node_id"]: r for r in read(CATEGORIES)}
    notes = notes_data(nodes, outcomes, cells, categories)
    levers = levers_data(notes, cells, categories)
    citations = docs_data()
    keys = sorted(k for k in cited_keys(notes) if k in citations)
    data = {"built": date.today().isoformat(), "pages": PAGES, "papers": len(keys),
            "docs": {k: citations[k]["doi"] for k in keys if citations[k]["doi"]}, "notes": notes, "levers": levers}
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = TEMPLATE.read_text(encoding="utf-8").replace("/*DATA*/", payload, 1)
    OUT.write_text(html, encoding="utf-8")
    paths = sum(len(c["paths"]) for n in notes for c in n["compounds"])
    print(f"OK: {len(notes)} notes, {sum(len(n['compounds']) for n in notes)} compounds, {paths} paths, "
          f"{len(levers)} levers, {len(keys)} papers -> {OUT} ({len(html) // 1024} KB)")


if __name__ == "__main__":
    main()
