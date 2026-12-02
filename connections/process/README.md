# Process graph

The route each tea type takes from the fresh leaf to the finished tea, drawn as a directed graph. The nodes are the processing steps and the finished teas. Each arrow belongs to one tea's route and says what that step hands on to the next, with magnitudes, conditions, sources and an evidence tier. The narrative and all numbers are in [../tea-types.md](../tea-types.md). The chemistry of each step comes from the evidence graph ([../graph/README.md](../graph/README.md)).

## Build

```
python3 scripts/build_process_map.py      # checks the routes, writes process.graphml and process-map.html
```

The page is published at https://claude.ai/artifact/QzCHzwPY4gaDtbhUGQhkK7 (template: `scripts/process_map_template.html`). After a rebuild, republish the same file path, or pass the URL from a new session.

## Files

| File | What it is | Edited by hand? |
|---|---|---|
| `steps.csv` | The 13 processing steps shared by all teas: what happens, typical conditions, and the evidence-graph node (`graph_node`) whose effects the page lists | **Yes** |
| `teas.csv` | The 9 finished teas: Chinese name, examples, oxidation, defining step, what is special, the cup, and the chain in tea-types.md. `via` and `branch_at` let a route branch off another tea's route (roasted oolong, ripe pu-erh) | **Yes** |
| `transitions.csv` | One row per arrow: tea, order, from, to, `handed_on` (the short label drawn on the arrow), `detail` (the result, with magnitudes), conditions, source, tier | **Yes** |
| `varieties.csv` | 37 famous named teas matched to a tea type: origin, leaf, what is special, magnitudes, the steps (`steps`) and evidence-graph factors and compounds (`factors`, `compounds`) behind it, source and tier. The narrative is [../famous-teas.md](../famous-teas.md) | **Yes** |
| `process.graphml` | Steps, teas and famous teas as nodes; route arrows (`next_step`) and famous tea → type (`variety_of`) as edges (networkx, Gephi, Neo4j) | Generated |
| `process-map.html` | The interactive page | Generated |

## Model

- A step node is shared by every tea that uses it. The tea-specific settings and results sit on the arrows: withering, for example, is 4–6 h of spreading for green tea but 30–72 h for white tea.
- A route runs from `fresh_leaf` to the tea's own node (`tea:<id>`). The build stops if a route has a gap, does not start at the fresh leaf, or does not end at its tea.
- Roasted oolong and ripe pu-erh reuse the light-oolong and raw pu-erh arrows up to `branch_at` (drying; sun drying) and add their own.
- Famous teas hang off their tea type. Picking a tea on the page shows its famous teas below the map; each links to the steps that make it special and, through `factors` and `compounds`, to the evidence map (`#node` deep links). The build stops if a famous tea names an unknown type, step or evidence-graph node.
- The process graph is kept apart from the evidence graph. Its arrows mean "comes next", not "causes", so they must stay out of causal paths. `graph_node` links the two: withering, tossing, fixing, oxidation, yellowing, pile fermentation, drying, roasting and ageing are also drivers in the matrix.

## Adding a tea or a famous tea

Add a row to `teas.csv`, its arrows to `transitions.csv` (order from 1) and a chain to tea-types.md. Give it a colour token `--t-<tea_id>` in `scripts/process_map_template.html`, in the light block and both dark blocks.

A famous tea is one row in `varieties.csv` (tea type, steps, factors, compounds, source) and one row in the matching table of famous-teas.md.
