"""Export all matrix levels into one self-contained interactive HTML report.

Usage:
    python3 scripts/build_report.py    write connections/report/leaf-to-cup.html

Reads the same CSVs as build_matrix.py, compact_matrix.py and relevance_matrix.py,
recomputes every level, and injects the result as JSON into scripts/report_template.html.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_matrix as bm
import compact_matrix as cm
import impact
import relevance_matrix as rm

ROOT = bm.ROOT
OUT = ROOT / "connections" / "report" / "leaf-to-cup.html"
TEMPLATE = Path(__file__).resolve().parent / "report_template.html"


def col_entry(nid, table, extra_aliases=""):
    """Describe a cause column for the report."""
    n = table[nid]
    return {"id": nid, "short": n["short"] or n["label"], "label": n["label"], "category": n["category"],
            "aliases": [a for a in (n["aliases"] + "|" + extra_aliases).split("|") if a]}


def members_text(gid, nodes):
    """Human-readable member list for a compact node."""
    if gid not in cm.GROUP_MEMBERS:
        return ""
    return "; ".join(nodes[m]["label"] + (" (inverted)" if s < 0 else "") for m, s in cm.GROUP_MEMBERS[gid])


def drawn(effect):
    """Return how the pages draw an impact: 1 for high, 0.5 for low, 0 for none, signed by direction.

    Args:
        effect: a value on the impact scale.
    Returns:
        The drawing strength the page templates use for colour and bar length.
    """
    return impact.RANK[effect] / 2


def detailed_level(nodes, edges):
    """Level 1: every cause → effect link."""
    causes = bm.ordered({e["cause"] for e in edges}, nodes, bm.CAUSE_ORDER)
    effects = bm.ordered({e["effect"] for e in edges}, nodes, bm.EFFECT_ORDER)
    cells = {}
    for e in edges:
        cells[f"{e['cause']}|{e['effect']}"] = {
            "v": drawn(e["impact"]), "s": impact.symbol(e["impact"]), "m": e["marker"], "off": False,
            "notes": [{"text": e["basis"], "src": e["source"], "tier": e["tier"], "chain": e["chain"]}]}
    return {"cols": [col_entry(c, nodes) for c in causes],
            "rows": [{"id": r, "label": nodes[r]["label"], "sub": nodes[r]["category"]} for r in effects],
            "cells": cells}


def compact_level(nodes, edges, compact, mapping):
    """Level 2: related nodes merged."""
    cells, members, absorbed = cm.compact_edges(nodes, edges, mapping)
    causes = bm.ordered({c for c, _ in cells}, compact, bm.CAUSE_ORDER)
    effects = bm.ordered({e for _, e in cells}, compact, bm.EFFECT_ORDER)
    out = {}
    for (c, r), cell in cells.items():
        notes = []
        for m in members[(c, r)]:
            e = m["edge"]
            flip = " (sign flipped)" if m["flip"] < 0 else ""
            notes.append({"text": f"{nodes[e['cause']]['label']} → {nodes[e['effect']]['label']}: "
                                  f"{bm.cell(e)}{flip}. {e['basis']}",
                          "src": e["source"], "tier": e["tier"], "chain": e["chain"]})
        out[f"{c}|{r}"] = {"v": drawn(cell["impact"]), "s": impact.symbol(cell["impact"]), "m": cell["marker"],
                           "off": False, "notes": notes}
    return {"cols": [dict(col_entry(c, compact), members=members_text(c, nodes)) for c in causes],
            "rows": [{"id": r, "label": compact[r]["label"], "sub": members_text(r, nodes) or compact[r]["category"]}
                     for r in effects],
            "cells": out,
            "absorbed": [f"{nodes[e['cause']]['label']} → {nodes[e['effect']]['label']} ({bm.cell(e)})"
                         for e in absorbed]}


def relevance_level(nodes, edges, compact, mapping, outcomes, weights):
    """Level 3: what it does to the cup and the grower."""
    cells = rm.group_causes(rm.propagate(edges, weights, nodes), mapping)
    causes = bm.ordered({c for c, _ in cells}, compact, bm.CAUSE_ORDER)
    olab = {o["id"]: o for o in outcomes}
    out, summaries = {}, {}
    for (c, o), cell in cells.items():
        notes = []
        for m in cell["members"]:
            for p in m["paths"]:
                e, w = p["edge"], p["w"]
                flip = " (inverted)" if m["sign"] < 0 else ""
                notes.append({"text": f"{nodes[m['cause']]['label']}{flip} → {nodes[e['effect']]['label']} "
                                      f"{bm.cell(e)}, then {impact.symbol(w['impact'], w['marker'])} "
                                      f"({w['basis']})",
                              "src": f"{e['source']}; {w['source']}", "tier": e["tier"], "chain": e["chain"]})
        out[f"{c}|{o}"] = {"v": drawn(cell["impact"]), "s": impact.symbol(cell["impact"]), "m": cell["marker"],
                           "off": cell["offsetting"], "notes": notes}
    for c in causes:
        parts = []
        for o in outcomes:
            cell = cells.get((c, o["id"]))
            if not cell:
                continue
            if impact.sign(cell["impact"]):
                parts.append({"o": o["id"], "text": rm.phrase(o["label"], cell["impact"]), "m": cell["marker"],
                              "mixed": cell["offsetting"]})
            elif cell["offsetting"]:
                parts.append({"o": o["id"], "text": f"{o['label'].lower()} roughly unchanged (opposing effects cancel)",
                              "m": cell["marker"], "mixed": True})
            elif "±" in cell["marker"]:
                parts.append({"o": o["id"], "text": f"{o['label'].lower()}: sources disagree", "m": "±", "mixed": False})
        summaries[c] = parts
    return {"cols": [dict(col_entry(c, compact), members=members_text(c, nodes)) for c in causes],
            "rows": [{"id": o["id"], "label": o["label"], "sub": o["more_means"], "audience": o["audience"],
                      "short": o["short"]} for o in outcomes],
            "cells": out, "summaries": summaries}


def compounds_table(nodes, edges, outcomes, weights):
    """Ranked list of measured effects by relevance."""
    olab = {o["id"]: o for o in outcomes}
    by = {}
    for w in weights:
        by.setdefault(w["node"], []).append(w)
    rows = []
    for n in bm.ordered({e["effect"] for e in edges}, nodes, bm.EFFECT_ORDER):
        ws = by.get(n, [])
        rows.append({"label": nodes[n]["label"], "cls": rm.node_class(ws).split(":")[0],
                     "drives": [{"o": olab[w["outcome"]]["label"], "w": drawn(w["impact"]), "s": impact.symbol(w["impact"]),
                                 "m": w["marker"]}
                                for w in ws],
                     "basis": [{"text": w["basis"], "src": w["source"]} for w in ws]})
    return rows


LEVER_GROUPS = [
    ("Cultivar & plant", "Chosen by the grower; a buyer chooses among teas"),
    ("Place, soil & weather", "Conditions of the garden and the season"),
    ("Growing practice", "The grower's decisions in the field"),
    ("Pests & disease", "What happens to the leaf in the field"),
    ("Harvest", "When and what the plucker picks"),
    ("Processing", "The tea maker's decisions"),
    ("Storage & ageing", "The seller and the drinker"),
    ("Brewing", "The drinker"),
]
KEY = re.compile(r"\b[a-z]+\d{4}[a-z]?(?:-[a-z0-9]+)?\b")
CITED = re.compile(r"(?:citing|via)\s+([a-z]+\d{4}[a-z]?(?:-[a-z0-9]+)?)\b")


def lever_group(nid, node):
    """Return the lever group of a cause, or None for mechanisms (signals, defences, physiology)."""
    cat = node["category"]
    if cat == "genotype" or nid == "tree_age":
        return "Cultivar & plant"
    if nid == "leaf_age":
        return "Harvest"
    if nid == "shade":
        return "Growing practice"
    if cat in ("climate", "soil") or nid in ("uvb", "excess_light", "frost_injury"):
        return "Place, soil & weather"
    if cat == "management":
        return "Growing practice"
    if (cat in ("insect", "pest")) and nid != "wounding":
        return "Pests & disease"
    return {"harvest": "Harvest", "processing": "Processing", "storage": "Storage & ageing",
            "brewing": "Brewing"}.get(cat)


def papers_in(texts, keys):
    """Return the sorted document keys cited in source strings (keys named only after 'citing' / 'via' excluded)."""
    found = set()
    for t in texts:
        cited = set(CITED.findall(t))
        found |= {k for k in KEY.findall(t) if k in keys and k not in cited}
    return sorted(found)


def short_label(label):
    """Drop a trailing parenthesis from a node label."""
    return re.sub(r"\s*\(.*\)$", "", label)


def cup_level(nodes, edges, outcomes, weights, keys):
    """Cup-first view: per outcome, the compounds that carry it and the levers that move it."""
    cells = rm.propagate(edges, weights, nodes)
    levers = {c for c, _ in cells if nodes[c]["category"] and lever_group(c, nodes[c])}
    out_cells = {}
    for (c, o), cell in cells.items():
        if c not in levers:
            continue
        paths = []
        for p in cell["paths"]:
            e, w = p["edge"], p["w"]
            paths.append({"n": e["effect"], "nl": short_label(nodes[e["effect"]]["label"]) if e["effect"] in nodes else e["effect"],
                          "e": drawn(e["impact"]), "es_": impact.symbol(e["impact"]), "em": e["marker"], "et": e["tier"],
                          "es": e["source"], "eb": e["basis"][:260], "w": drawn(w["impact"]),
                          "ws_": impact.symbol(w["impact"]), "wm": w["marker"], "wt": w["tier"],
                          "ws": w["source"], "wb": w["basis"][:200], "x": drawn(p["impact"])})
        docs = papers_in([p["es"] for p in paths] + [p["ws"] for p in paths], keys)
        out_cells[f"{c}|{o}"] = {"v": drawn(cell["impact"]), "s": impact.symbol(cell["impact"]), "m": cell["marker"],
                                 "off": cell["offsetting"],
                                 "docs": docs, "paths": sorted(paths, key=lambda p: -abs(p["x"]))}
    compounds = {}
    for w in weights:
        if nodes[w["node"]]["category"] == "brewing":
            continue
        compounds.setdefault(w["outcome"], []).append({
            "n": w["node"], "nl": short_label(nodes[w["node"]]["label"]), "w": drawn(w["impact"]),
            "s": impact.symbol(w["impact"]), "m": w["marker"],
            "tier": w["tier"], "src": w["source"], "basis": w["basis"]})
    for v in compounds.values():
        v.sort(key=lambda r: -abs(r["w"]))
    lever_rows = []
    shorts = [short_label(nodes[c]["label"]) for c in levers]
    ambiguous = {x for x in shorts if shorts.count(x) > 1}
    for c in bm.ordered(levers, nodes, bm.CAUSE_ORDER):
        parts = []
        for o in outcomes:
            cell = cells.get((c, o["id"]))
            if cell and impact.sign(cell["impact"]):
                parts.append(rm.phrase(o["label"], cell["impact"]))
        name = nodes[c]["label"] if short_label(nodes[c]["label"]) in ambiguous else short_label(nodes[c]["label"])
        lever_rows.append({"id": c, "label": name, "full": nodes[c]["label"],
                           "group": lever_group(c, nodes[c]), "category": nodes[c]["category"],
                           "aliases": [a for a in nodes[c]["aliases"].split("|") if a], "summary": parts})
    return {"outcomes": [{"id": o["id"], "label": o["label"], "short": o["short"], "group": o.get("group", ""),
                          "audience": o["audience"], "more": o["more_means"]} for o in outcomes],
            "leverGroups": [{"id": g, "who": who} for g, who in LEVER_GROUPS],
            "levers": lever_rows, "cells": out_cells, "compounds": compounds}


def sources():
    """Parse citations from sources/index.md."""
    text = (ROOT / "sources" / "index.md").read_text(encoding="utf-8")
    out = []
    for m in re.finditer(r"^- \*\*([\w-]+)\*\*: (.+)$", text, re.M):
        cite = m.group(2)
        doi = re.search(r"https://doi\.org/\S+", cite)
        section = text[:m.start()].rsplit("\n## ", 1)[-1].split("\n", 1)[0]
        out.append({"key": m.group(1), "cite": re.sub(r"\s*https://doi\.org/\S+", "", cite).strip(),
                    "doi": doi.group(0) if doi else "", "section": section})
    return out


def main():
    """Entry point."""
    nodes, edges = bm.load()
    compact, mapping, gerr = cm.load_groups(nodes)
    outcomes, weights = rm.load_csv("outcomes.csv"), rm.load_csv("relevance.csv")
    errors = bm.validate(nodes, edges) + gerr + rm.validate(nodes, outcomes, weights)
    if errors:
        print("Validation failed:\n  " + "\n  ".join(errors))
        sys.exit(1)
    for mid, (gid, sign) in mapping.items():
        if gid != mid:
            cm.GROUP_MEMBERS.setdefault(gid, []).append((mid, sign))
    srcs = sources()
    data = {
        "cup": cup_level(nodes, edges, outcomes, weights, {s["key"] for s in srcs}),
        "levels": {
            "relevance": relevance_level(nodes, edges, compact, mapping, outcomes, weights),
            "compact": compact_level(nodes, edges, compact, mapping),
            "detailed": detailed_level(nodes, edges),
        },
        "compounds": compounds_table(nodes, edges, outcomes, weights),
        "sources": srcs,
    }
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = TEMPLATE.read_text(encoding="utf-8").replace("/*__DATA__*/null", blob)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    print(f"OK: {OUT} ({len(html) // 1024} KB)")


if __name__ == "__main__":
    main()
