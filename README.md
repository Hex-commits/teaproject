# Tea Evidence Project

Cited cause → effect chains for *Camellia sinensis*, from the garden to the cup, built from open-access papers.

Result of playing around with trying to judge LLM-Models skill from extracting knowledge, from larger and complicated texts.

## Setup

Linux/Mac UV-Install
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

```bash
uv sync
```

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

| File                               | Setting                           | Sets                                      |
| ---------------------------------- | --------------------------------- | ----------------------------------------- |
| `pyproject.toml`                   | `requires-python`, `dependencies` | Supported Python versions and packages    |
| `.python-version`                  |                                   | Python version used locally and on GitHub |
| `pyproject.toml`                   | `[project.scripts]`               | The `tea` command                         |
| `src/teaproject/build.py`          | `steps`                           | Build order                               |
| `src/teaproject/pages/__init__.py` | `PAGES`, `TITLES`                 | Page files and titles                     |
| `.github/workflows/pages.yml`      | `on`                              | When the site is published                |

## Usage

### Build

```bash
uv run tea build
```

### View

```bash
uv run tea serve
```

### Matrix helpers

| Command                     | Shows                   |
| --------------------------- | ----------------------- |
| `uv run tea resolve "TERM"` | The node a term maps to |
| `uv run tea scan`           | Merge candidates        |

### Pages

| Page                    | File                    |
| ----------------------- | ----------------------- |
| Tea Aroma Wheel         | `site/aroma-wheel.html` |
| Leaf to Cup             | `site/report.html`      |
| Tea Evidence Map        | `site/map.html`         |
| Tea Process Map         | `site/process.html`     |
| Tea Evidence Graph      | `site/stats.html`       |

Published: https://hex-commits.github.io/teaproject/

Screenshot a local build with headless Brave:

```bash
"/Applications/Brave Browser.app/Contents/MacOS/Brave Browser" --headless=new --disable-gpu --enable-logging=stderr --v=0 --virtual-time-budget=12000 --screenshot=/tmp/tea-map.png "file://$PWD/site/map.html"
```
