# Tea Evidence Project

Cited cause → effect chains for *Camellia sinensis*, from the garden to the cup, built from open-access papers.

## Setup

- [uv](https://docs.astral.sh/uv/)
- Internet access for the search scripts and for the libraries and fonts the pages load from CDNs

```bash
uv sync
```

## Layout

| Path                                                 | Contents                                                                              |
| ---------------------------------------------------- | ------------------------------------------------------------------------------------- |
| [Notes.md](Notes.md)                                 | Project brief and themes                                                              |
| [pyproject.toml](pyproject.toml)                     | Python version and dependencies                                                       |
| [sources/index.md](sources/index.md)                 | Citations and retrieval status                                                        |
| [sources/reading-notes.md](sources/reading-notes.md) | Reading notes per paper                                                               |
| `sources/downloads/`                                 | Full texts                                                                            |
| `sources/search-log/`                                | Search logs                                                                           |
| `connections/<theme>.md`                             | Theme files, indexed in [connections/README.md](connections/README.md)                |
| `connections/matrix/`                                | Cause × effect matrix                                                                 |
| `connections/graph/`                                 | Evidence graph, see [connections/graph/README.md](connections/graph/README.md)        |
| `connections/process/`                               | Processing routes, see [connections/process/README.md](connections/process/README.md) |
| `connections/compass/`                               | Tea Compass and Aroma Wheel                                                           |
| `connections/report/`                                | Leaf to Cup report                                                                    |
| `scripts/`                                           | Build, search and query scripts, and page templates                                   |

## Data model

Edited by hand and read by the builds.

### Evidence

| Concept   | Meaning                                                                                        | Stored in                                  |
| --------- | ---------------------------------------------------------------------------------------------- | ------------------------------------------ |
| Paper     | An open-access source, cited by its key                                                        | `sources/index.md`                         |
| Theme     | A subject from `Notes.md` with its cited chains                                                | `connections/<theme>.md`                   |
| Chain     | A sequence of cited cause → effect links within a theme                                        | `connections/<theme>.md`                   |
| Finding   | A single cited result                                                                          | `connections/<theme>.md`                   |
| Node      | A cause or an effect                                                                           | `connections/matrix/nodes.csv`             |
| Link      | A cited cause → effect relation between two nodes                                              | `connections/matrix/edges.csv`             |
| Group     | Related nodes merged into one for the compact matrix                                           | `connections/matrix/groups.csv`            |
| Outcome   | What a drinker or grower notices                                                               | `connections/matrix/outcomes.csv`          |
| Relevance | How a node moves an outcome                                                                    | `connections/matrix/relevance.csv`         |
| Lever     | A cause outside the plant's own mechanisms, with its category, setting and where it is decided | `connections/compass/lever_categories.csv` |

### Link and relevance attributes

| Attribute | Meaning                                                    |
| --------- | ---------------------------------------------------------- |
| Impact    | Direction and size of an effect                            |
| Marker    | How the size was established, or that the sources disagree |
| Tier      | Strength of the evidence                                   |
| Source    | The papers behind a link                                   |
| Basis     | The reported numbers and the reasoning                     |

Definitions: impact and markers in [connections/matrix/matrix.md](connections/matrix/matrix.md), tiers in [connections/README.md](connections/README.md).

### Evidence graph

| Concept         | Meaning                                                                                | Stored in                                   |
| --------------- | -------------------------------------------------------------------------------------- | ------------------------------------------- |
| Variable        | A measurable quantity whose levels and ranges are separate nodes                       | `connections/graph/variables.csv`           |
| Vocabulary      | What each node measures: variable, unit, polarity, stage and topic                     | `connections/graph/vocabulary_curation.csv` |
| Topic           | A `Notes.md` subject or a shared layer, with its theme files                           | `connections/graph/topics.csv`              |
| Structural link | A definitional relation: part of, precursor of, implies                                | `connections/graph/structure.csv`           |
| Retarget rule   | A matrix link retyped, moved or dropped in the graph                                   | `connections/graph/retarget.csv`            |
| Claim override  | A correction to one paper's claim about a node pair                                    | `connections/graph/claim_overrides.csv`     |
| Conflict review | The verdict on a node pair where papers disagree, and the direction the evidence leans | `connections/graph/conflict_review.csv`     |

Definitions: verdicts in [connections/graph/conflicts.md](connections/graph/conflicts.md).

### Processing

| Concept    | Meaning                                                | Stored in                             |
| ---------- | ------------------------------------------------------ | ------------------------------------- |
| Step       | A processing step shared by the teas that use it       | `connections/process/steps.csv`       |
| Tea type   | A finished tea defined by its route through the steps  | `connections/process/teas.csv`        |
| Transition | One arrow of a route: what a step hands on to the next | `connections/process/transitions.csv` |
| Named tea  | A famous tea matched to its tea type                   | `connections/process/varieties.csv`   |

## Configuration

| File                                | Setting                           | Sets                        |
| ----------------------------------- | --------------------------------- | --------------------------- |
| `pyproject.toml`                    | `requires-python`, `dependencies` | Python version and packages |
| `scripts/rebuild.py`                | `BUILD_STEPS`                     | Build order                 |
| `scripts/build_graph_map.py`        | `LINKS`                           | Published page links        |
| `scripts/build_process_map.py`      | `LINKS`                           | Published page links        |
| `scripts/build_tea_compass.py`      | `LINKS`                           | Published page links        |
| `scripts/build_aroma_wheel.py`      | `PAGES`                           | Published page links        |
| `scripts/report_template.html`      | Intro paragraph                   | Published page link         |
| `scripts/graph_stats_template.html` | Intro paragraph                   | Published page link         |

## Usage

### Rebuild everything

```bash
uv run scripts/rebuild.py
```

### Single builds

| Command                               | Builds                  | Run after            |
| ------------------------------------- | ----------------------- | -------------------- |
| `uv run scripts/build_matrix.py`      | Cause × effect matrix   | —                    |
| `uv run scripts/compact_matrix.py`    | Compact matrix          | —                    |
| `uv run scripts/relevance_matrix.py`  | Relevance matrix        | —                    |
| `uv run scripts/build_report.py`      | Leaf to Cup             | —                    |
| `uv run scripts/export_findings.py`   | Findings table          | —                    |
| `uv run scripts/build_graph.py`       | Evidence graph          | `export_findings.py` |
| `uv run scripts/audit_graph.py`       | Graph audit             | `build_graph.py`     |
| `uv run scripts/build_graph_stats.py` | Tea Evidence Graph      | `build_graph.py`     |
| `uv run scripts/build_graph_map.py`   | Tea Evidence Map        | `build_graph.py`     |
| `uv run scripts/build_process_map.py` | Tea Process Map         | `build_graph.py`     |
| `uv run scripts/build_tea_compass.py` | Tea Compass             | `build_graph.py`     |
| `uv run scripts/build_aroma_wheel.py` | Tea Compass Aroma Wheel | —                    |

### Matrix helpers

| Command                                           | Shows                   |
| ------------------------------------------------- | ----------------------- |
| `uv run scripts/build_matrix.py --resolve "TERM"` | The node a term maps to |
| `uv run scripts/compact_matrix.py --scan`         | Merge candidates        |

### Pages

(sourced automatically with Claude)
| Page                    | File                                   | Published                                         |
| ----------------------- | -------------------------------------- | ------------------------------------------------- |
| Leaf to Cup             | `connections/report/leaf-to-cup.html`  | https://claude.ai/artifact/9Ztd24EMLAQdB2zT1FVZBA |
| Tea Evidence Graph      | `connections/graph/stats.html`         | https://claude.ai/artifact/GTVVuw2df5kmQaRrvqR2x5 |
| Tea Evidence Map        | `connections/graph/map.html`           | https://claude.ai/artifact/C192pV7fpcyX2M3U1CXPmh |
| Tea Process Map         | `connections/process/process-map.html` | https://claude.ai/artifact/QzCHzwPY4gaDtbhUGQhkK7 |
| Tea Compass             | `connections/compass/tea-compass.html` | https://claude.ai/artifact/NotmEC17Mos1ScWT3LHjM9 |
| Tea Compass Aroma Wheel | `connections/compass/aroma-wheel.html` | https://claude.ai/artifact/9dwtxiTBs6eVwTcZJa2MHt |

Open a local build:

```bash
open connections/compass/tea-compass.html
```

Screenshot a local build with headless Brave:

```bash
"/Applications/Brave Browser.app/Contents/MacOS/Brave Browser" --headless=new --disable-gpu --enable-logging=stderr --v=0 --virtual-time-budget=12000 --screenshot=/tmp/tea-compass.png "file://$PWD/connections/compass/tea-compass.html"
```
