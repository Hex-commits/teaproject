"""Build the evidence graph: canonical vocabulary, per-document label map, per-document edges, GraphML.

Usage:
    python3 scripts/build_graph.py      write connections/graph/*.csv and tea.graphml

Inputs:
    connections/matrix/{nodes,outcomes,groups,edges,relevance}.csv   the curated matrix
    connections/graph/vocabulary_curation.csv   per node: variable, unit/levels, polarity, stage, kind and label
                                                overrides, extra aliases, the canonical variable it is a level /
                                                range / scope of (with qualifier and polarity), composite
                                                components, topic
    connections/graph/variables.csv             graph-only nodes: canonical variables and atomic outcomes
    connections/graph/topics.csv                the topics of Notes.md (biology, terroir, water, ...) plus the
                                                shared layers (chemistry, cup, grower), with their theme files
    connections/graph/structure.csv             structural edges: part_of, precursor_of, implies
    connections/graph/retarget.csv              rules applied to matrix edges before splitting them per document
                                                (retype as association, move to an atomic outcome, or drop)
    connections/graph/claim_overrides.csv       per-claim corrections: sign (optional), note, scope, evidence type
    connections/graph/conflict_review.csv       one verdict per contradicting node pair (resolved, leaning, range,
                                                context, weak, genuine), the leaning, why, and what was changed;
                                                'removed' keeps pairs whose conflict a data correction took away
    connections/findings.csv                    per-document table rows from the theme files
    sources/index.md                            the list of valid document keys

Outputs (connections/graph/):
    nodes.csv           canonical vocabulary (matrix nodes + canonical variables + atomic outcomes), each with
                        its topic
    edges.csv           claims (one per source, target, document) and structural edges; disagreement stays as
                        parallel claim edges; 'theme' names the theme file the claim's chain comes from
    label_map.csv       each document's own wording → canonical node, with contrast and scope qualifiers
    contradictions.csv  pairs whose documents disagree in sign, with the verdict from conflict_review.csv, and
                        variables whose effect depends on the range
    conflicts.md        the contradicting pairs grouped by verdict, plus the pairs removed by a correction
    tea.graphml         the same nodes and edges as a directed multigraph (networkx, Neo4j, Gephi)

Edge types:
    effect / relevance  evidence claims (cause → node; constituent → outcome)
    association         co-variation that is not a mechanism; kept for queries, excluded from causal paths
    part_of             component → aggregate (+)
    precursor_of        substance → the substance formed from it (+)
    implies             definitional link (e.g. coarse plucking → older leaves)
    instance_of         level / range / scope node → its canonical variable, sign = polarity relative to it

Sign of a per-document claim ('sign_method' records which rule applied):
    'edge'     the matrix edge had one document, or several that agree: the edge value's sign
    'manual'   set in claim_overrides.csv after reading the basis
    'finding'  the direction arrow of that document's row in findings.csv (same chain, same node pair)
    'basis'    keywords in that document's clause of the edge's basis text
    'hump'     the document reports a hump-shaped (∩) response
    'unresolved'  none of the above worked; the claim is kept with sign 0 and flagged
    'structural'  structural edges (part_of, precursor_of, implies, instance_of)
"""
import csv
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_matrix as bm

ROOT = Path(__file__).resolve().parent.parent
MATRIX = ROOT / "connections" / "matrix"
GRAPH = ROOT / "connections" / "graph"
FINDINGS = ROOT / "connections" / "findings.csv"
INDEX = ROOT / "sources" / "index.md"

STAGE = {"light": "field", "climate": "field", "soil": "field", "management": "field", "insect": "field",
         "pest": "field", "genotype": "genotype", "harvest": "harvest", "plant-state": "plant",
         "physiology": "plant", "defence": "plant", "signal": "plant", "phenology": "plant",
         "taste": "leaf chemistry", "aroma": "leaf chemistry", "infusion": "cup", "processing": "processing",
         "storage": "storage", "brewing": "brewing"}
KIND = {"light": "driver", "climate": "driver", "soil": "driver", "management": "driver", "insect": "driver",
        "genotype": "driver", "harvest": "driver", "processing": "driver", "storage": "driver",
        "brewing": "driver", "plant-state": "state", "physiology": "state", "defence": "state",
        "signal": "state", "phenology": "state", "pest": "state", "taste": "constituent",
        "aroma": "constituent", "infusion": "constituent"}
BODY_OUTCOMES = {"stimulant", "calm", "iron_absorption"}
GRAPH_DROPPED_OUTCOMES = {"outcome:yield"}
AGGREGATE_OUTCOMES = {"outcome:pest"}
CLAIM_TYPES = {"effect", "relevance", "association"}
KEY = re.compile(r"\b[a-z]+\d{4}[a-z]?(?:-[a-z0-9]+)?\b")
NODE_FIELDS = ["node_id", "kind", "label", "variable", "unit_or_levels", "polarity", "stage", "topic",
               "category", "groups", "variable_id", "qualifier_type", "qualifier", "polarity_vs_variable",
               "composite", "aliases", "note"]
EDGE_FIELDS = ["claim_id", "source", "target", "edge_type", "document", "location", "sign", "sign_method",
               "value", "direction_text", "magnitude", "contrast", "scope", "evidence_type", "tier", "marker",
               "chain", "theme", "n_documents", "documents_agree", "basis", "note"]
DEFAULT_EVIDENCE = {"A": "measured (primary study)", "B": "measured (primary study, figure only)",
                    "C": "review or cited claim", "D": "inference or definition"}
CITED = re.compile(r"(?:citing|via)\s+(" + r"[a-z]+\d{4}[a-z]?(?:-[a-z0-9]+)?" + r")\b")
LABEL_FIELDS = ["document", "doc_label", "role", "node_id", "method", "contrast", "scope", "file", "chain_id"]
CONTRA_FIELDS = ["level", "source", "target", "kind", "signs", "documents", "claims", "verdict", "leaning",
                 "explanation", "change"]
SETTLED = {"resolved", "leaning"}
OPEN = {"range", "context", "weak", "genuine"}
REMOVED = {"removed"}
VERDICT_ORDER = ["resolved", "leaning", "range", "context", "weak", "genuine"]
VERDICT_MEANING = {
    "resolved": "One side was a misread or misplaced claim; after the correction the papers do not really disagree",
    "leaning": "The weight of evidence points one way; the exceptions are explained or stand alone",
    "range": "The sign depends on dose, time or level (a peak or a threshold)",
    "context": "The sign depends on the setting: tea type, region, month, cultivar, species, pathogen or what is "
               "taken with it",
    "weak": "At least one side is only a review claim, a gene-expression result or a model; no measurement "
            "settles it",
    "genuine": "Measured studies disagree and no reason is known",
    "removed": "A data error (a paper counted twice, or a cited claim scored as a measurement); after the "
               "correction the pair no longer disagrees"}
POS = re.compile(r"↑|\bhigher\b|\bmore\b|\brose\b|\bincreas|\brais|\bpeak|\bup\b|\+\d|×\s?\d", re.I)
NEG = re.compile(r"↓|\blower\b|\bless\b|\bfewer\b|\bfell\b|\bfall|\bdecreas|\breduc|\babsent\b|\bdown\b|−\d|-\d", re.I)
ZERO = re.compile(r"≈|≠|n\.s\.|\bno (?:\w+ )?(?:difference|change|effect|increase|decrease)|unchanged|stable|"
                  r"smallest effect", re.I)


def read(path):
    """Read a CSV file into a list of dicts."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(path, fields, rows):
    """Write dict rows to a CSV file with LF line endings."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def document_keys():
    """Return the set of citation keys defined in sources/index.md."""
    return set(re.findall(r"^- \*\*([a-z0-9-]+)\*\*", INDEX.read_text(encoding="utf-8"), re.M))


def entry(node_id, kind, label, category, aliases, default_stage, groups, c):
    """Build one vocabulary row for a matrix node or outcome, applying curation overrides."""
    return {"node_id": node_id, "kind": c.get("kind_override") or kind,
            "label": c.get("label_override") or label, "variable": c.get("variable", ""),
            "unit_or_levels": c.get("unit_or_levels", ""), "polarity": c.get("polarity", ""),
            "stage": c.get("stage_override") or default_stage, "topic": c.get("topic", ""),
            "category": category, "groups": groups,
            "variable_id": c.get("variable_id", ""), "qualifier_type": c.get("qualifier_type", ""),
            "qualifier": c.get("qualifier", ""), "polarity_vs_variable": c.get("polarity_vs_variable", ""),
            "composite": c.get("composite", ""),
            "aliases": "|".join(x for x in (aliases, c.get("extra_aliases", "")) if x), "note": ""}


def vocabulary():
    """Return canonical node rows: matrix nodes, matrix outcomes and graph-only variables / outcomes."""
    curation = {r["node_id"]: r for r in read(GRAPH / "vocabulary_curation.csv")}
    membership = defaultdict(list)
    for g in read(MATRIX / "groups.csv"):
        for m in g["members"].split("|"):
            node, _, sign = m.partition(":")
            membership[node].append(g["group"] + (" (inverted)" if sign == "-1" else ""))
    rows = []
    for n in read(MATRIX / "nodes.csv"):
        rows.append(entry(n["id"], KIND.get(n["category"], "state"), n["label"], n["category"], n["aliases"],
                          STAGE.get(n["category"], ""), "|".join(membership[n["id"]]), curation.get(n["id"], {})))
    for o in read(MATRIX / "outcomes.csv"):
        oid = "outcome:" + o["id"]
        if oid in GRAPH_DROPPED_OUTCOMES:
            continue
        stage = "grower" if o["audience"] == "grower" else ("drinker (body)" if o["id"] in BODY_OUTCOMES
                                                           else "cup (senses)")
        kind = "aggregate" if oid in AGGREGATE_OUTCOMES else "outcome"
        rows.append(entry(oid, kind, o["label"], "outcome", o["short"].lower(), stage, "", curation.get(oid, {})))
    for v in read(GRAPH / "variables.csv"):
        rows.append({"node_id": v["node_id"], "kind": v["kind"], "label": v["label"], "variable": v["variable"],
                     "unit_or_levels": v["unit_or_levels"], "polarity": v["polarity"], "stage": v["stage"],
                     "topic": v.get("topic", ""),
                     "category": "variable" if v["kind"] == "variable" else "outcome", "groups": "",
                     "variable_id": "", "qualifier_type": "", "qualifier": "", "polarity_vs_variable": "",
                     "composite": "", "aliases": "", "note": v["note"]})
    for r in rows:
        if r["node_id"] == "yield":
            r["aliases"] += "|outcome:yield"
    return rows


def token_set(text):
    """Return the normalised token set used for alias matching."""
    return set(bm.normalise(text).split())


def alias_tokens(nodes):
    """Return {node_id: [token sets]} from labels and aliases."""
    out = {}
    for n in nodes:
        names = [n["label"].split("(")[0]] + [a for a in n["aliases"].split("|") if a and ":" not in a]
        out[n["node_id"]] = [t for t in (token_set(x) for x in names) if t]
    return out


def match_node(text, candidates, aliases):
    """Return the candidate node whose alias tokens best fit the text, or ''."""
    words = token_set(text)
    best, score = "", 0
    for node in candidates:
        for toks in aliases.get(node, []):
            if toks <= words and len(toks) > score:
                best, score = node, len(toks)
    return best


def split_finding(text):
    """Split a finding label 'X → Y' into (subject, object) at the first arrow outside parentheses."""
    depth = 0
    for i, ch in enumerate(text):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif depth == 0 and text.startswith(" → ", i):
            return text[:i].strip(), text[i + 3:].strip()
    return "", text.strip()


def arrow_sign(direction):
    """Return +1, -1, 0, 'hump' or None from a direction cell."""
    d = direction.replace(" ", "")
    if "∩" in d:
        return "hump"
    up, down = "↑" in d, "↓" in d
    if up and not down:
        return 1
    if down and not up:
        return -1
    if ("≈" in d or "≠" in d) and not (up or down):
        return 0
    return None


def text_sign(text):
    """Return a sign read from free text, or None when absent or ambiguous."""
    if "∩" in text:
        return "hump"
    if ZERO.search(text):
        rest = ZERO.sub("", text)
        if not (POS.search(rest) or NEG.search(rest)):
            return 0
    pos, neg = bool(POS.search(text)), bool(NEG.search(text))
    if pos and not neg:
        return 1
    if neg and not pos:
        return -1
    return None


def locate(source, key):
    """Return the location string that follows a document key in a source cell."""
    m = re.search(re.escape(key) + r"\b([^;]*?)(?=;| vs |$)", source)
    return m.group(1).strip(" ,") if m else ""


def clause(basis, key):
    """Return the basis clause(s) that mention a document key, or the whole basis if none do."""
    parts = [p.strip() for p in re.split(r";|\. | vs | but ", basis) if p.strip()]
    hit = [p for p in parts if key in p]
    return "; ".join(hit) if hit else basis


def sign_of(value):
    """Return the sign of a matrix value as +1, -1 or 0."""
    v = float(value)
    return 1 if v > 0 else (-1 if v < 0 else 0)


def raw_claims():
    """Return matrix edges and relevance rows as raw claims, after applying retarget.csv."""
    rules = {(r["source"], r["target"]): r for r in read(GRAPH / "retarget.csv")}
    raw = [dict(e, edge_type="effect", target=e["effect"], note="") for e in read(MATRIX / "edges.csv")]
    raw += [{"cause": r["node"], "target": "outcome:" + r["outcome"], "value": r["weight"], "marker": r["marker"],
             "tier": r["tier"], "chain": "", "source": r["source"], "basis": r["basis"],
             "edge_type": "relevance", "note": ""} for r in read(MATRIX / "relevance.csv")]
    out = []
    for e in raw:
        rule = rules.pop((e["cause"], e["target"]), None)
        if rule:
            if rule["edge_type"] == "drop":
                continue
            e.update(cause=rule["new_source"], target=rule["new_target"], edge_type=rule["edge_type"],
                     note=rule["note"])
        out.append(e)
    if rules:
        sys.exit(f"retarget.csv rows match no matrix edge: {sorted(rules)}")
    return out


def find_row(e, doc, by_chain, aliases):
    """Return (findings row, role) of the table row that states this claim, or (None, '')."""
    for f in by_chain.get(e["chain"], []):
        if doc not in f["source"]:
            continue
        subj, obj = split_finding(f["finding"])
        if match_node(obj, [e["target"]], aliases):
            return f, "target"
        if not subj and match_node(obj, [e["cause"]], aliases):
            return f, "source"
    return None, ""


def claims(nodes, keys):
    """Return per-document claim rows and label-map rows."""
    aliases = alias_tokens(nodes)
    by_chain = defaultdict(list)
    for f in read(FINDINGS):
        if f["row_type"] == "link":
            by_chain[f["chain_id"]].append(f)
    chain_file = {c: rows[0]["file"] for c, rows in by_chain.items() if c}
    edges, labels, n = [], [], 0
    for e in raw_claims():
        cited = set(CITED.findall(e["source"]))
        docs = [k for k in dict.fromkeys(KEY.findall(e["source"])) if k in keys and k not in cited]
        cited_note = "; ".join(f"cites {k} (not counted as a separate document)" for k in sorted(cited & keys))
        if not docs:
            docs = ["(" + (e["source"].split()[0] if e["source"] else "none") + ")"]
        disputed = "±" in e["marker"] and len(docs) > 1
        for doc in docs:
            n += 1
            rec = dict.fromkeys(EDGE_FIELDS, "")
            rec.update(claim_id=f"C{n:04d}", source=e["cause"], target=e["target"], edge_type=e["edge_type"],
                       document=doc, location=locate(e["source"], doc), value=e["value"], tier=e["tier"],
                       marker=e["marker"], chain=e["chain"], theme=chain_file.get(e["chain"], ""),
                       n_documents=len(docs),
                       note="; ".join(x for x in (e["note"], cited_note) if x),
                       evidence_type=DEFAULT_EVIDENCE.get(e["tier"], ""),
                       basis=clause(e["basis"], doc) if len(docs) > 1 else e["basis"])
            hit, role = find_row(e, doc, by_chain, aliases)
            if hit:
                subj, obj = split_finding(hit["finding"])
                rec.update(direction_text=hit["direction"], magnitude=hit["magnitude"] or hit["other"][:160],
                           contrast=subj, scope=hit["conditions"])
                labels.append({"document": doc, "doc_label": obj, "role": role,
                               "node_id": e["target"] if role == "target" else e["cause"],
                               "method": "finding row + chain edge", "contrast": subj, "scope": hit["conditions"],
                               "file": hit["file"], "chain_id": hit["chain_id"]})
                if subj:
                    labels.append({"document": doc, "doc_label": subj, "role": "source", "node_id": e["cause"],
                                   "method": "finding row + chain edge", "contrast": subj,
                                   "scope": hit["conditions"], "file": hit["file"], "chain_id": hit["chain_id"]})
            if "∩" in e["basis"] and e["marker"] == "±" and not disputed:
                rec.update(sign="hump", sign_method="hump")
            elif not disputed:
                rec.update(sign=sign_of(e["value"]), sign_method="edge")
            else:
                s = arrow_sign(hit["direction"]) if hit and role == "target" else None
                method = "finding"
                if s is None:
                    s, method = text_sign(rec["basis"]), "basis"
                if s is None:
                    s, method = 0, "unresolved"
                if s == "hump":
                    method = "hump"
                rec.update(sign=s, sign_method=method)
            edges.append(rec)
    overrides = {(o["source"], o["target"], o["document"]): o for o in read(GRAPH / "claim_overrides.csv")}
    for r in edges:
        o = overrides.pop((r["source"], r["target"], r["document"]), None)
        if o:
            if o["sign"]:
                r.update(sign=o["sign"] if o["sign"] == "hump" else int(o["sign"]), sign_method="manual")
            r.update(note=o["note"] or r["note"], scope=o.get("scope") or r["scope"],
                     evidence_type=o.get("evidence_type") or r["evidence_type"])
    if overrides:
        sys.exit(f"claim_overrides.csv rows match no claim: {sorted(overrides)}")
    for r in edges:
        if r["evidence_type"] in ("review or cited claim", "model assumption") and r["tier"] in ("A", "B"):
            r["tier"] = "C"
    return edges, labels


def structural(nodes):
    """Return structural edges from structure.csv and the instance_of edges implied by the vocabulary."""
    rows, n = [], 0
    for s in read(GRAPH / "structure.csv"):
        n += 1
        rows.append(dict(dict.fromkeys(EDGE_FIELDS, ""), claim_id=f"S{n:04d}", source=s["source"],
                         target=s["target"], edge_type=s["relation"], document=s["document"], sign=int(s["sign"]),
                         sign_method="structural", tier=s["tier"], note=s["note"]))
    for v in nodes:
        if v["variable_id"]:
            n += 1
            rows.append(dict(dict.fromkeys(EDGE_FIELDS, ""), claim_id=f"S{n:04d}", source=v["node_id"],
                             target=v["variable_id"], edge_type="instance_of", document="definition",
                             sign=int(v["polarity_vs_variable"] or 1), sign_method="structural", tier="D",
                             contrast=v["qualifier"], scope=v["qualifier_type"],
                             note=f"{v['qualifier_type']}: {v['qualifier']}"))
    return rows


def unmapped_findings(nodes, labels):
    """Return label-map rows for finding rows that no claim used, with a best-effort node guess."""
    aliases = alias_tokens(nodes)
    ids = [n["node_id"] for n in nodes]
    used = {(l["document"], l["doc_label"], l["file"]) for l in labels}
    out = []
    for f in read(FINDINGS):
        if f["row_type"] != "link":
            continue
        docs = KEY.findall(f["source"]) or ["(none)"]
        subj, obj = split_finding(f["finding"])
        for doc in docs:
            if (doc, obj, f["file"]) in used:
                continue
            node = match_node(obj, ids, aliases)
            out.append({"document": doc, "doc_label": obj, "role": "target" if subj else "unknown",
                        "node_id": node,
                        "method": "alias only, unverified (no claim edge)" if node else "not a variable (data row, score or context)",
                        "contrast": subj, "scope": f["conditions"], "file": f["file"], "chain_id": f["chain_id"]})
    return out


def agreement(edges):
    """Mark documents_agree on claim edges and return {(source, target): [claims]}."""
    by_pair = defaultdict(list)
    for r in edges:
        if r["edge_type"] in CLAIM_TYPES:
            by_pair[(r["source"], r["target"])].append(r)
    for rs in by_pair.values():
        signs = {str(r["sign"]) for r in rs}
        for r in rs:
            r["documents_agree"] = "yes" if len(signs) == 1 else "no"
    return by_pair


def contradictions(by_pair, nodes):
    """Return document disagreements per pair, plus range- or level-dependent effects at variable level."""
    out = []
    for (s, t), rs in sorted(by_pair.items()):
        signs = sorted({str(r["sign"]) for r in rs})
        if len(signs) > 1:
            kind = "opposite" if "1" in signs and "-1" in signs else "effect vs none/hump"
            out.append({"level": "node pair", "source": s, "target": t, "kind": kind, "signs": " | ".join(signs),
                        "documents": " | ".join(f"{r['document']} ({r['sign']})" for r in rs),
                        "claims": " | ".join(r["claim_id"] for r in rs)})
    inst = {n["node_id"]: (n["variable_id"], int(n["polarity_vs_variable"] or 1), n["qualifier"])
            for n in nodes if n["variable_id"]}
    per_var = defaultdict(list)
    for (s, t), rs in by_pair.items():
        if s in inst:
            var, pol, qual = inst[s]
            for r in rs:
                sg = r["sign"] if r["sign"] == "hump" else int(r["sign"]) * pol
                per_var[(var, t)].append((qual, sg, r["document"], r["claim_id"]))
    for (var, t), rs in sorted(per_var.items()):
        by_scope = defaultdict(set)
        for qual, sg, _, _ in rs:
            by_scope[qual].add(str(sg))
        if len(by_scope) > 1 and len({x for v in by_scope.values() for x in v}) > 1:
            out.append({"level": "variable (by range / level)", "source": var, "target": t,
                        "kind": "range- or level-dependent",
                        "signs": " | ".join(f"{q}: {'/'.join(sorted(v))}" for q, v in sorted(by_scope.items())),
                        "documents": " | ".join(sorted({d for _, _, d, _ in rs})),
                        "claims": " | ".join(c for _, _, _, c in rs)})
    return out


def review(contra, by_pair):
    """Merge conflict_review.csv into the node-pair contradictions.

    Returns (pairs still without a verdict, rows with verdict 'removed'). Stops on a verdict for a pair that no
    longer contradicts, on a 'removed' pair that contradicts again, on an unknown verdict, and when the matrix
    marker does not match the verdict: settled pairs (resolved, leaning, removed) must have lost their '±', open
    pairs (range, context, weak, genuine) must keep it so that the cup model scores them 0.
    """
    rows = {(r["source"], r["target"]): r for r in read(GRAPH / "conflict_review.csv")}
    pairs = {(c["source"], c["target"]) for c in contra if c["level"] == "node pair"}
    removed = {k: r for k, r in rows.items() if r["verdict"] in REMOVED}
    live = {k: r for k, r in rows.items() if k not in removed}
    stale = sorted(live.keys() - pairs)
    if stale:
        sys.exit(f"conflict_review.csv rows for pairs that no longer contradict (mark them 'removed'): {stale}")
    again = sorted(removed.keys() & pairs)
    if again:
        sys.exit(f"conflict_review.csv: pairs marked 'removed' contradict again (review them): {again}")
    problems = []
    for key, r in sorted(rows.items()):
        disputed = any("±" in c["marker"] for c in by_pair.get(key, []))
        if r["verdict"] not in SETTLED | OPEN | REMOVED:
            problems.append(f"{key}: unknown verdict '{r['verdict']}'")
        elif r["verdict"] in SETTLED | REMOVED and disputed:
            problems.append(f"{key}: verdict '{r['verdict']}' but the edge is still marked ±")
        elif r["verdict"] in OPEN and not disputed:
            problems.append(f"{key}: verdict '{r['verdict']}' but the edge is not marked ±")
    if problems:
        sys.exit("conflict_review.csv does not match the matrix:\n  " + "\n  ".join(problems))
    for c in contra:
        r = live.get((c["source"], c["target"])) if c["level"] == "node pair" else None
        c.update({k: r[k] if r else "" for k in ("verdict", "leaning", "explanation", "change")})
    return sorted(pairs - live.keys()), [removed[k] for k in sorted(removed)]


def conflicts_md(contra, removed, nodes):
    """Write connections/graph/conflicts.md: every contradicting node pair grouped by its verdict."""
    label = {n["node_id"]: re.sub(r"\s*\(.*\)$", "", n["label"]) for n in nodes}
    glyph = {"1": "↑", "-1": "↓", "0": "none", "hump": "∩"}

    def link(s, t):
        return f"{label.get(s, s)} → {label.get(t, t)}"

    def papers(c):
        out = []
        for part in c["documents"].split(" | "):
            m = re.match(r"(.+) \((.+)\)$", part)
            out.append(f"{m.group(1)} {glyph.get(m.group(2), m.group(2))}" if m else part)
        return " · ".join(out)

    pairs = [c for c in contra if c["level"] == "node pair"]
    groups = {v: [c for c in pairs if c["verdict"] == v] for v in VERDICT_ORDER}
    groups["removed"] = removed
    counts = ", ".join(f"{len(groups[v])} {v}" for v in VERDICT_ORDER if groups[v])
    if removed:
        counts += f"; {len(removed)} more were removed by a data correction"
    lines = ["# Conflicts in the evidence graph", "",
             "Generated by `scripts/build_graph.py` from `contradictions.csv` and `conflict_review.csv`. "
             "Edit the review file, not this page.", "",
             "A conflict is a pair of nodes on which papers disagree: one finds a rise and another a fall, or one "
             "an effect and another none or a peak. Each conflict has a verdict:", "",
             "| Verdict | Meaning | In the matrix |", "|---|---|---|"]
    lines += [f"| **{v}** | {VERDICT_MEANING[v]} | {'scored' if v in SETTLED | REMOVED else '± (scored 0 in the cup model)'} |"
              for v in VERDICT_ORDER + ["removed"]]
    lines += ["", f"{len(pairs)} node pairs still disagree ({counts}). Arrows after each paper give its "
              "direction: ↑ up, ↓ down, ∩ peak, none no effect.", ""]
    for v in ["resolved", "removed"] + [x for x in VERDICT_ORDER if x != "resolved"]:
        rows = groups[v]
        if not rows:
            continue
        lines += [f"## {v.capitalize()} ({len(rows)})", ""]
        if v == "removed":
            lines += ["| Link | Leaning | What was wrong and what changed |", "|---|---|---|"]
            lines += [f"| {link(r['source'], r['target'])} | {r['leaning']} | {r['explanation']} {r['change']} |"
                      for r in rows]
        else:
            lines += ["| Link | Papers | Leaning | Why | Changed in the review |", "|---|---|---|---|---|"]
            lines += [f"| {link(c['source'], c['target'])} | {papers(c)} | {c['leaning']} | {c['explanation']} | "
                      f"{c['change']} |" for c in rows]
        lines.append("")
    unreviewed = [c for c in pairs if not c["verdict"]]
    if unreviewed:
        lines += [f"## Not yet reviewed ({len(unreviewed)})", "", "| Link | Papers |", "|---|---|"]
        lines += [f"| {link(c['source'], c['target'])} | {papers(c)} |" for c in unreviewed]
        lines.append("")
    (GRAPH / "conflicts.md").write_text("\n".join(lines), encoding="utf-8")


def check_topics(nodes, edges):
    """Stop unless every theme file belongs to one topic and every node has a topic; return nodes per topic."""
    topics = read(GRAPH / "topics.csv")
    owner = {}
    for t in topics:
        for stem in filter(None, t["theme_files"].split("|")):
            if stem + ".md" in owner:
                sys.exit(f"topics.csv lists {stem}.md under two topics")
            owner[stem + ".md"] = t["topic"]
    themes = {p.name for p in (ROOT / "connections").glob("*.md") if p.name != "README.md"}
    if themes != owner.keys():
        sys.exit(f"topics.csv theme_files do not match connections/*.md: not listed {sorted(themes - owner.keys())}, "
                 f"no such file {sorted(owner.keys() - themes)}")
    known = {t["topic"] for t in topics}
    bad = [n for n in nodes if n["topic"] not in known]
    if bad:
        hints = []
        for n in bad:
            votes = Counter(owner[e["theme"]] for e in edges
                            if e["theme"] and n["node_id"] in (e["source"], e["target"]))
            hint = votes.most_common(1)[0][0] if votes else "no theme"
            hints.append(f"{n['node_id']} ('{n['topic']}'; its claims suggest {hint})")
        sys.exit("nodes without a known topic (set 'topic' in vocabulary_curation.csv or variables.csv): "
                 + ", ".join(hints))
    return Counter(n["topic"] for n in nodes)


def graphml(nodes, edges, path):
    """Write nodes and edges as a GraphML directed multigraph."""
    ns = "http://graphml.graphdrawing.org/xmlns"
    ET.register_namespace("", ns)
    root = ET.Element(f"{{{ns}}}graphml")
    node_keys = [f for f in NODE_FIELDS if f != "node_id"]
    edge_keys = [f for f in EDGE_FIELDS if f not in ("source", "target")]
    for k in node_keys:
        ET.SubElement(root, f"{{{ns}}}key", id=f"n_{k}", **{"for": "node", "attr.name": k, "attr.type": "string"})
    for k in edge_keys:
        ET.SubElement(root, f"{{{ns}}}key", id=f"e_{k}", **{"for": "edge", "attr.name": k, "attr.type": "string"})
    g = ET.SubElement(root, f"{{{ns}}}graph", id="tea", edgedefault="directed")
    for n in nodes:
        el = ET.SubElement(g, f"{{{ns}}}node", id=n["node_id"])
        for k in node_keys:
            ET.SubElement(el, f"{{{ns}}}data", key=f"n_{k}").text = str(n[k])
    for e in edges:
        el = ET.SubElement(g, f"{{{ns}}}edge", id=e["claim_id"], source=e["source"], target=e["target"])
        for k in edge_keys:
            ET.SubElement(el, f"{{{ns}}}data", key=f"e_{k}").text = str(e[k])
    ET.indent(root)
    ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)


def main():
    """Build all graph outputs and print a summary."""
    keys = document_keys()
    nodes = vocabulary()
    ids = {n["node_id"] for n in nodes}
    edges, labels = claims(nodes, keys)
    edges += structural(nodes)
    per_topic = check_topics(nodes, edges)
    missing = sorted({x for e in edges for x in (e["source"], e["target"]) if x not in ids})
    if missing:
        sys.exit(f"edges reference nodes missing from the vocabulary: {missing}")
    bad_docs = sorted({e["document"] for e in edges if e["document"].startswith("(") and e["document"] != "(definition)"})
    labels += unmapped_findings(nodes, labels)
    by_pair = agreement(edges)
    contra = contradictions(by_pair, nodes)
    unreviewed, removed = review(contra, by_pair)
    conflicts_md(contra, removed, nodes)
    write(GRAPH / "nodes.csv", NODE_FIELDS, nodes)
    write(GRAPH / "edges.csv", EDGE_FIELDS, edges)
    write(GRAPH / "label_map.csv", LABEL_FIELDS, labels)
    write(GRAPH / "contradictions.csv", CONTRA_FIELDS, contra)
    graphml(nodes, edges, GRAPH / "tea.graphml")
    types = defaultdict(int)
    methods = defaultdict(int)
    for e in edges:
        types[e["edge_type"]] += 1
        if e["edge_type"] in CLAIM_TYPES:
            methods[e["sign_method"]] += 1
    mapped = sum(1 for l in labels if l["node_id"])
    no_unit = [n["node_id"] for n in nodes if not n["unit_or_levels"]]
    pairs = sum(1 for c in contra if c["level"] == "node pair")
    print(f"OK: {len(nodes)} nodes, {len(edges)} edges {dict(types)}")
    print(f"    {len(by_pair)} claim pairs, {pairs} contradicting pairs, "
          f"{len(contra) - pairs} range- or level-dependent variable effects")
    verdicts = Counter(c["verdict"] for c in contra if c["level"] == "node pair" and c["verdict"])
    print(f"    conflict verdicts: {dict(verdicts)}")
    if unreviewed:
        print(f"    contradicting pairs without a verdict in conflict_review.csv: {unreviewed}")
    print(f"    claim sign methods: {dict(methods)}")
    print(f"    label map: {len(labels)} rows, {mapped} mapped to a node, {len(labels) - mapped} not a variable")
    if bad_docs:
        print(f"    claims without a valid document key: {bad_docs}")
    print(f"    nodes per topic: {dict(per_topic)}")
    if no_unit:
        print(f"    nodes without unit/levels: {no_unit}")


if __name__ == "__main__":
    main()
