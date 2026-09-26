# Handover: Biological Themes, Session 1 (2026-09-27)

For whoever picks this project up next, most likely a new Claude session on the next topic. Read this first, then `Notes.md` (the project brief) and `connections/README.md`.

## 1. Goal and where we stand

The project maps the tea plant (*Camellia sinensis*) through its literature: find papers per theme, download them, and turn their findings into cited cause → effect chains.

This session covered the **biological themes** from `Notes.md`: bug-bitten leaves, shaded leaves, thick leaves, and flush order. It took them through three derived levels, ending in an interactive report. The theme is finished to a usable state. Its gaps are listed in section 6.

Live report (private until shared from its Share menu): https://claude.ai/artifact/9Ztd24EMLAQdB2zT1FVZBA

## 2. What was done, in order

| Step | What happened | Output |
|---|---|---|
| 1. Sourcing | Google Scholar searches per theme (scripted; Scholar was reachable without captcha). 27 open-access candidates, 19 retrieved. Publisher sites (ScienceDirect, MDPI, OUP, Wiley) block scripted downloads, so 12 papers came as full-text XML from Europe PMC | `sources/downloads/`, `sources/search-log/`, `sources/index.md` |
| 2. Citations | APA citations resolved through Crossref, not copied from Scholar | `sources/index.md` |
| 3. Reading | All 19 papers read in full. The scanned Okano 1996 was OCR'd (the English body came out cleanly). Notes with numbers kept per paper | `sources/reading-notes.md` |
| 4. Chains | Cited correlation chains per theme, each link with direction, conditions, source location and evidence tier | `connections/{bug-bitten,shade,leaf-structure,flush-order}.md` |
| 5. Magnitudes (user request, mid-step) | Every link got a size of effect and a qualitative "what it means" line. Summary tables were added to the top of each theme file | same files |
| 6. Matrix level ① | Cause × effect matrix, −1…+1 scale, canonical vocabulary with aliases, automatic duplicate check | `connections/matrix/{nodes,edges}.csv` → `matrix.md/.csv` |
| 7. Matrix level ② | Data-driven search for rows/columns that move together, checked for meaning, then merged | `groups.csv` → `matrix-compact.md/.csv` |
| 8. Matrix level ③ | New sensory sources (taste/odour thresholds) to translate compounds into what drinkers and growers notice | `outcomes.csv`, `relevance.csv` → `relevance-matrix.md/.csv` |
| 9. Report | All levels exported into one interactive HTML page and published | `connections/report/leaf-to-cup.html` |

## 3. How the data pipeline works

The CSVs in `connections/matrix/` are the single source of truth. Everything else is generated.

```
nodes.csv + edges.csv ──build_matrix.py──▶ matrix.md / matrix.csv                       (level ①)
        + groups.csv ──compact_matrix.py──▶ matrix-compact.md / .csv                   (level ②)
   + outcomes.csv + relevance.csv ──relevance_matrix.py──▶ relevance-matrix.md / .csv  (level ③)
                  all of the above ──build_report.py──▶ connections/report/leaf-to-cup.html
```

Rebuild everything after any CSV edit:

```bash
python3 scripts/build_matrix.py && python3 scripts/compact_matrix.py \
  && python3 scripts/relevance_matrix.py && python3 scripts/build_report.py
```

Then republish the HTML from the same file path to keep the same link.

Useful commands:

- `python3 scripts/build_matrix.py --resolve "shade tea"`: shows which canonical node a term maps to. Use it before adding a node.
- `python3 scripts/compact_matrix.py --scan`: similarity search for merge candidates.
- `python3 scripts/scholar_search.py OUT.json "query" ...`: Scholar search (sleeps between queries).
- `python3 scripts/crossref_cite.py`: resolves `key DOI-or-title` lines on stdin into APA citations.

**What each data file holds:**

- `nodes.csv`: `id, short, label, category, aliases`. `short` is required for any node used as a cause.
- `edges.csv`: `cause, effect, value, marker, tier, chain, source, basis`. One row per cause–effect pair.
- `groups.csv`: merges for level ②. A member written as `id:-1` has its sign flipped (e.g. `drought:-1` inside "Water supply").
- `relevance.csv`: `node, outcome, weight, marker, tier, source, basis`. How strongly a compound drives a drinker/grower outcome.
- `outcomes.csv`: the ten outcomes (8 drinker, 2 grower).

The build fails on duplicate names, unknown ids, duplicate pairs, or values off the 0.25 grid.

## 4. Conventions agreed in this session

- **Scale:** −1…+1 on a 0.25 grid. For measured changes, |log2 fold change| ≥ 1 scores 1.0, 0.5–1 scores 0.75, 0.25–0.5 scores 0.5, below that 0.25. For correlations, |r| ≥ 0.9 → 1.0, 0.7–0.9 → 0.75, 0.4–0.7 → 0.5, < 0.4 → 0.25. Absolute units (°C) are scored by judgement, with the reason in `basis`.
- **Markers:** none = size measured; `~` = significant, size only in a figure (placed at 0.5); `?` = review claim, scored from wording (0.25 / 0.5 / 0.75); `±` = sources disagree (scored 0); `*` (level ③ only) = opposing paths partly cancel.
- **Evidence tiers:** A primary with numbers; B primary, figure only; C review; D inference or not from tea.
- **Deduplication:** names are normalised (word order ignored, filler words dropped, simple suffix stemming). "tea shade" = "shade tea" = "shading". Real synonyms with different words must be added as aliases. Antonyms are merged onto one axis (dormancy = negative bud break; photoinhibition = negative photosynthesis).
- **Derived numbers** (my calculations from reported values) are labelled "(derived)".
- **Code style (user's global rule):** no inline comments; docstrings only.
- **User preferences:** every correlation carries a magnitude and a qualitative "what it does" line. The user cares most about what reaches the cup, not statistics about compounds nobody tastes.

## 5. Corrections and decisions made along the way

**Data and source corrections**

- **Blocked downloads.** Publisher PDFs came back as HTML bot pages. Those were deleted, and Europe PMC full-text XML was used instead. One Europe PMC outage (HTTP 503) was waited out.
- **A loop bug mangled filenames** (`name PMC123.xml`, 128-byte error files). The files were deleted and re-fetched correctly.
- **Two wrong Crossref matches** were fixed by hand: liao2019 had resolved to a supplement DOI; wijeratne2008 has no DOI, so its pages are unverified.
- **kanu2025 (review) claims leafhoppers *raise* theanine.** It gives no data, and zhao2020 measured −59 % free amino acids. The claim was rejected and the conflict is documented.
- **Altitude → aroma** was upgraded from a review claim (0.5?) to measured values from wang2022-dancong: hotrienol ×2.4 (+1.0), linalool ×1.7 (+0.75).
- **The zhao2020 wax unit** is printed as "mg/cm²" and may be µg. It is flagged as unverified.

**Content decisions**

- **The user's example chain** "shade → more chlorophyll → thicker leaves → sweeter, more robust" holds only in part:
  - Shade → chlorophyll: supported.
  - → sweeter: supported, but via theanine ↑ and catechins ↓, not via thickness.
  - Chlorophyll → thicker leaves: no evidence, and possibly reversed (Terashima 2001, unread, is titled "Why are sun leaves thicker than shade leaves?").
  - "More robust": no evidence.
- **Short-term and 3-week leafhopper feeding stay separate.** Catechins drop at 4 days (scott2020) but rise at 3 weeks (zhao2020).
- **Shade and "light above optimum" stay separate**, because catechins respond in a hump (xiang2021).
- **Theobromine is classed "not perceptible".** This is inferred from ye2025: bitterness was fully rebuilt without it. No threshold data exists in the sources.
- **The "Chlorophyll content" cause in levels ②/③ is a comparison across cultivars** (albino vs green). It does not describe one plant under shade.

**Script bugs fixed**

- Dropping the word "leaf" during normalisation collapsed "leaf temperature" into "temperature". "leaf" was removed from the filler-word list. "chlorophyll a and b" collided with the a/b ratio node, and the alias was removed.
- An incomplete category-order list crashed the sort. Both order lists now cover every category.
- Python's `round()` rounds half to even, so 0.125 became 0 and weak effects vanished. It was replaced with round-half-away-from-zero.
- A CSS typo in the report template was removed before publishing.

**Not done**

- The report was **not visually checked** before publishing; no headless browser was available on this machine.
- **Nothing is committed to git.** The whole project is untracked. Commit before the next topic if you want a checkpoint.

## 6. Open gaps (candidates for later)

- **Thick leaves** has no direct thickness measurements. Fetch by hand: wijeratne2008, lili2025, chen2022, terashima2001.
- **Leaf-by-leaf chemistry** with numbers: li2016, song2012 (paywalled). Also Tanton 1981 on the banjhi cycle.
- **Theobromine and caffeine thresholds:** scharbert2005 (paywalled) would confirm the "not perceptible" call.
- **Level ③ relies on review weights** for umami, sweetness and part of aroma (`?` cells). Sensory papers with umami or odour-activity data would firm these up.
- **Seasonal theanine conflict:** "spring peak" (wu2025) vs "fall peak" in Mississippi (zhang2020).
- **Full list** of unretrieved papers, marked ✗: `sources/index.md`.

## 7. Starting the next topic

1. Add the theme to `Notes.md`.
2. Search with `scripts/scholar_search.py` and log to `sources/search-log/<date>_<topic>_N.json`. Download open-access papers; if the publisher blocks it, use Europe PMC XML. Add citations to `sources/index.md` under a new numbered section.
3. Read the papers fully. Keep numbers in `sources/reading-notes.md`.
4. Write a theme file in `connections/` in the same format: summary table first, then chains with per-link magnitude, conditions, source location and tier.
5. Add nodes (check `--resolve` first to avoid duplicates) and edges to the CSVs. Add groups and relevance weights where needed. Rebuild all levels, then republish the report.

Scratch files from this session (extracted paper text, OCR) lived in a session-specific temp folder and will not carry over. Re-extract from `sources/downloads/` if needed.
