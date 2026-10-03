# Evidence graph

A document-level version of the matrix. It has a canonical vocabulary of atomic variables and one edge per claim per source document. When documents disagree, their claims stay as **parallel edges** instead of being merged into one ± cell.

## Build, query, audit

```
python3 scripts/export_findings.py          # theme files → connections/findings.csv
python3 scripts/build_graph.py              # vocabulary, label map, claims, structure, GraphML
.venv/bin/python scripts/audit_graph.py     # node quality and connectivity → audit.md
.venv/bin/python scripts/build_graph_stats.py   # interactive statistics page → stats.html
python3 scripts/build_graph_map.py          # explorable network, boxed by topic → map.html
.venv/bin/python scripts/query_graph.py stats
.venv/bin/python scripts/query_graph.py evidence drought caffeine
.venv/bin/python scripts/query_graph.py contradictions
.venv/bin/python scripts/query_graph.py paths shade outcome:umami 3
.venv/bin/python scripts/query_graph.py paths air_temperature outcome:umami 3    # a whole variable
.venv/bin/python scripts/query_graph.py node theaflavins
.venv/bin/python scripts/query_graph.py document payne2025
```

The graph store is **networkx** (a `MultiDiGraph` loaded from `tea.graphml`), installed in the project's `.venv/` (`python3 -m venv .venv && .venv/bin/pip install networkx`). The same GraphML file loads into Neo4j (APOC `apoc.import.graphml`), Gephi or yEd without changes.

## Model

**Nodes** (`nodes.csv`)

| kind | What it is |
|---|---|
| driver | Something set or happening: light, climate, soil, genotype, management, harvest, processing, storage, brewing, insects, treatments |
| state | Plant state, physiology, defence, signal, phenology, disease |
| constituent | Compound or infusion property |
| outcome | What a drinker or grower notices (cup senses, drinker's body, yield) |
| aggregate | An outcome that sums several nodes (`outcome:pest`), fed only by part_of edges |
| variable | A canonical variable whose levels, ranges or scopes are separate nodes (e.g. `air_temperature`) |

Every node carries a variable, unit or levels, polarity (what "+" means), stage, topic, group membership and aliases. The **topic** is the node's category from `Notes.md` (biology, terroir, water, cultivar, farming inputs, harvest, processing, storage, drinker) or one of the shared layers every topic acts on (chemistry, cup, grower); `topics.csv` lists them. Level / range / scope nodes also carry `variable_id`, `qualifier_type` (range, level, contrast, duration, organ, material), `qualifier` and `polarity_vs_variable`. Nodes that bundle several measures because the documents measured them together are marked in `composite`.

**Edges** (`edges.csv`)

| edge_type | Meaning | In causal paths? |
|---|---|---|
| effect | Evidence claim: cause → node, one row per document | yes |
| relevance | Evidence claim: constituent → outcome, one row per document | yes |
| association | Co-variation that is not a mechanism (chlorophyll vs amino acids across cultivars) | **no** |
| part_of | Component → aggregate (theanine → free amino acids; pest nodes → outcome:pest) | yes |
| precursor_of | Substance → what it becomes (catechins → theaflavins → thearubigins → theabrownins; theobromine → caffeine) | yes |
| implies | Definitional link (coarse plucking → older leaves; intercropping → shade) | yes |
| instance_of | Level / range node → its canonical variable; sign = polarity relative to the variable | **no** |

`sign` is +1, −1, 0 or `hump`. `sign_method` records where it came from: `edge` (single document or all agree), `manual` (checked by hand in `claim_overrides.csv`), `finding` (the document's own table row), `basis` (keywords in its clause), `hump`, `structural`.

`evidence_type` says what kind of evidence a claim is: measured in the plant (with or without gene manipulation), measured with the size only in a figure, randomised trial or meta-analysis, sensory panel, **in vitro**, review or cited claim, model assumption, inference or definition. A review or cited claim is at most tier C, whatever the pair's tier in the matrix. `scope` records conditions such as pathogen species, feeding duration or "between cultivars".

`theme` names the theme file a claim's chain comes from (chain S3 → `shade.md`). Relevance claims and the few matrix edges without a chain have none. Chain ids are unique across theme files; `export_findings.py` stops if two files share one.

A pair whose every claim has sign 0 ("no effect") is kept as evidence of absence, but is not a connection: it is left out of paths, cycles and reachability. A document named only after "citing" or "via" (e.g. "jeyaraj2023 citing wang2016") is noted on the claim and not counted as a separate document.

`contradictions.csv` has two levels. **Node pair**: documents disagree about the same contrast. **Variable (by range / level)**: different ranges or levels of one variable act in different directions, e.g. irradiance → EGCG is + below ambient and − above the optimum. This is a hump, not a contradiction.

**Conflict review.** Every node-pair contradiction has a verdict in `conflict_review.csv`, merged into `contradictions.csv` and written out as [conflicts.md](conflicts.md): **resolved** (a misread or misplaced claim, corrected), **leaning** (the weight of evidence points one way), **range** (the sign depends on dose, time or level), **context** (on the setting), **weak** (one side is only a claim, genes or a model) or **genuine** (unexplained). Rows marked **removed** keep the pairs whose conflict a data correction took away. The build ties the verdict to the matrix marker: resolved, leaning and removed pairs must have lost their ±, so the cup model uses their value; the other four must keep it, so the cup model scores them 0 and the value beside the ± is only the leaning. The build stops if a reviewed pair no longer disagrees, if a removed pair disagrees again or if a verdict and marker do not match; it lists contradicting pairs that have no verdict yet.

## Files

| File | What it is | Edited by hand? |
|---|---|---|
| `vocabulary_curation.csv` | Per node: variable, unit or levels, polarity, stage / kind / label overrides, extra aliases, the variable it belongs to, composite components, topic | **Yes** |
| `variables.csv` | Graph-only nodes: the canonical variables, with their topic | **Yes** |
| `topics.csv` | The topics of `Notes.md` in their order, plus the shared layers; each topic's theme files. The build stops if a node has no known topic or a theme file is not listed | **Yes** |
| `structure.csv` | part_of, precursor_of and implies edges with source and tier | **Yes** |
| `retarget.csv` | Rules applied to matrix edges: retype as association, move to an atomic outcome, or drop an identity | **Yes** |
| `claim_overrides.csv` | Hand-checked sign for each document on disputed edges; also the evidence type of review claims on those edges (so they are capped at tier C) | **Yes** |
| `conflict_review.csv` | One verdict per contradicting node pair: verdict, leaning, why (with magnitudes) and what the review changed | **Yes** |
| `nodes.csv`, `edges.csv`, `label_map.csv`, `contradictions.csv`, `tea.graphml` | Generated | No |
| `conflicts.md` | The contradicting pairs grouped by verdict, with each paper's direction | Generated |
| `audit.md` | Node quality, connectivity metrics and every cycle graded by its weakest link | Generated |
| `stats.html` | Interactive statistics page, published at https://claude.ai/artifact/GTVVuw2df5kmQaRrvqR2x5 (template: `scripts/graph_stats_template.html`) | Generated |
| `map.html` | Explorable network, boxed by topic, published at https://claude.ai/artifact/C192pV7fpcyX2M3U1CXPmh (template: `scripts/graph_map_template.html`) | Generated |
| `cycles.md` | Source-by-source validation of the feedback loops, with verdicts and magnitudes | **Yes** (analysis) |

## Where the graph departs from the matrix

The matrix and report stay reader-oriented. The graph refines them in these places, each recorded in a curated file:

- **Levels, ranges and scopes of one variable** become instances of a canonical variable. temperature / heat / chilling → `air_temperature`; shade / excess light → `irradiance`; drought / rain after drought / monsoon → `water_supply`; summer / autumn / late spring → `harvest_season`; short / long leafhopper feeding → `leafhopper_feeding`; bud / shoot sugars → `soluble_sugars`; three storage times → `storage_time`; albino / purple → `shoot_colour`; short days → `day_length`.
- **Bundled outcomes are split** at the source (outcomes.csv): leaf colour vs liquor colour, clarity (haze) vs brightness (theaflavins), floral vs honey (hotrienol). The report and the graph now use the same atomic outcomes.
- **Duplicates and aggregates.** `outcome:yield` is merged into the `yield` node. `outcome:pest` is an aggregate fed by part_of edges, and the leafhopper-specific relevance claims point at `leafhopper_pressure`.
- **Correlation is not mechanism.** The three chlorophyll → amino acid / theanine / catechin edges are cross-cultivar co-variation and are typed `association`. Before this change they produced a wrong-signed path (shade → chlorophyll → amino acids → umami came out negative).

## Known limits

- **Composite nodes remain** where the documents measured several things together: water hardness (Ca, Mg, dissolved solids), alkalinity / pH, haze / cream / film, soil fertility, withering degree / time, oxidation time / O₂, and others (see `audit.md`). They can only be split with new, component-level evidence.
- **Terminal markers.** Salicylic acid, glutathione, wax alkanes, chlorophyll a/b ratio, leaf temperature, bud sugars, flush growth and old-leaf share reach no cup or grower outcome, because no source links them further. They are kept as mechanism markers.
- **Evidence gaps.** Humidity, leaf wetness, nitrogen, photoperiod, plucking, plucking interval, frost protection and water iron reach outcomes only through review claims or inferences (tier C/D).
- **Signs along paths.** About half of all driver → outcome pairs have paths that disagree in sign. A single path therefore can't answer "what does X do to the cup". Use the weighted level ③ of the report, or read `evidence` for each hop.
- **Label map.** Rows marked "alias only, unverified" are mapping candidates without a claim edge. A 40-row sample was about 85 % right; wrong matches come from context words ("at plucking", "dry weight").
- Findings attributed to studies cited inside a review stay under the review's key, with the cited work named in the note or basis.
- **Cycles.** Of 30 cycles, only anthracnose ↔ anthocyanins is demonstrated in both directions. 16 mix insect and fungal links and are compositions, not observed loops (`cycles.md`). Path queries can still walk through them, so check each hop's `evidence_type` and `scope`.
