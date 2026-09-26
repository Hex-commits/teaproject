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


def detailed_level(nodes, edges):
    """Level 1: every cause → effect link."""
    causes = bm.ordered({e["cause"] for e in edges}, nodes, bm.CAUSE_ORDER)
    effects = bm.ordered({e["effect"] for e in edges}, nodes, bm.EFFECT_ORDER)
    cells = {}
    for e in edges:
        cells[f"{e['cause']}|{e['effect']}"] = {
            "v": float(e["value"]), "m": e["marker"], "off": False,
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
        out[f"{c}|{r}"] = {"v": cell["v"], "m": cell["marker"], "off": False, "notes": notes}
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
                                      f"{bm.cell(e)} × weight {float(w['weight']):+g}{w['marker']} "
                                      f"({w['basis']})",
                              "src": f"{e['source']}; {w['source']}", "tier": e["tier"], "chain": e["chain"]})
        out[f"{c}|{o}"] = {"v": cell["v"], "m": cell["marker"], "off": cell["offsetting"], "notes": notes}
    for c in causes:
        parts = []
        for o in outcomes:
            cell = cells.get((c, o["id"]))
            if not cell:
                continue
            if cell["v"] != 0:
                parts.append({"o": o["id"], "text": rm.phrase(o["label"], cell["v"]), "m": cell["marker"],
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
                     "drives": [{"o": olab[w["outcome"]]["label"], "w": float(w["weight"]), "m": w["marker"]}
                                for w in ws],
                     "basis": [{"text": w["basis"], "src": w["source"]} for w in ws]})
    return rows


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
    data = {
        "levels": {
            "relevance": relevance_level(nodes, edges, compact, mapping, outcomes, weights),
            "compact": compact_level(nodes, edges, compact, mapping),
            "detailed": detailed_level(nodes, edges),
        },
        "compounds": compounds_table(nodes, edges, outcomes, weights),
        "sources": sources(),
    }
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = TEMPLATE.read_text(encoding="utf-8").replace("/*__DATA__*/null", blob)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    print(f"OK: {OUT} ({len(html) // 1024} KB)")


if __name__ == "__main__":
    main()
