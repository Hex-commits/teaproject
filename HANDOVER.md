# Handover: Tea Evidence Project, Sessions 1–5 (2026-09-27 to 2026-11-02)

For whoever picks this project up next, most likely a new Claude session on the next topic. Read this first, then `Notes.md` (the project brief) and `connections/README.md`.

## 1. Goal and where we stand

The project maps the tea plant (*Camellia sinensis*) through its literature: find papers per theme, download them, and turn their findings into cited cause → effect chains.

This session covered the **biological themes** from `Notes.md`: bug-bitten leaves, shaded leaves, thick leaves, and flush order. It took them through three derived levels, ending in an interactive report. The theme is finished to a usable state. Its gaps are listed in section 6.

Live report (private until shared from its Share menu): https://claude.ai/artifact/9Ztd24EMLAQdB2zT1FVZBA

**Where we stand (2026-11-02).** Every theme in `Notes.md` is covered; the user dropped Farming inputs and Safety from the list. Sections 1–19 are the history; sections 20–23 cover the last session, and "Open items" at the end lists what is left.
- 17 theme files in `connections/` (plus README), 21 source sections in `sources/index.md` (all open access), 1,213 findings rows.
- Evidence graph: 150 nodes, 787 edges, 733 claims from 194 documents; 42 contradicting pairs, all with a verdict.
- Pages (all private until shared): report https://claude.ai/artifact/9Ztd24EMLAQdB2zT1FVZBA (version 18), statistics https://claude.ai/artifact/GTVVuw2df5kmQaRrvqR2x5 (version 8), evidence map https://claude.ai/artifact/C192pV7fpcyX2M3U1CXPmh (version 8), process map https://claude.ai/artifact/QzCHzwPY4gaDtbhUGQhkK7 (version 5).
- Work since the 2026-10-03 commit (sections 20–23) is not committed; the user commits.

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

**Full rebuild as of 2026-11-02** (matrix, report, findings, graph, audit, pages). `BEFORE_DIR` is a scratch folder holding `nodes.csv`, `edges.csv` and `contradictions.csv` from the last commit (`git show HEAD:connections/graph/<file>`), so the audit's Before column compares against it.

```bash
python3 scripts/build_matrix.py && python3 scripts/compact_matrix.py && python3 scripts/relevance_matrix.py \
  && python3 scripts/build_report.py && python3 scripts/export_findings.py && python3 scripts/build_graph.py \
  && .venv/bin/python scripts/audit_graph.py BEFORE_DIR && .venv/bin/python scripts/build_graph_stats.py \
  && python3 scripts/build_graph_map.py && python3 scripts/build_process_map.py
```

Do not pipe a step through `tail` inside this chain: the pipe hides a failed step, and the later steps then run on stale output. Republish `connections/report/leaf-to-cup.html`, `connections/graph/stats.html`, `connections/graph/map.html` and `connections/process/process-map.html` to their URLs (section 1).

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

- The report was **not visually checked** before publishing in session 1. Since session 5, headless Brave renders the pages (section 23, Tooling).
- In session 1 nothing was committed. The project has been under git since; the user commits.

## 6. Open gaps (candidates for later)

- **Thick leaves** has no direct thickness measurements. Fetch by hand: wijeratne2008, lili2025, chen2022, terashima2001.
- **Leaf-by-leaf chemistry** with numbers: li2016, song2012 (paywalled). Also Tanton 1981 on the banjhi cycle.
- **Theobromine and caffeine thresholds:** scharbert2005 (paywalled) would confirm the "not perceptible" call.
- **Level ③ relies on review weights** for umami, sweetness and part of aroma (`?` cells). Sensory papers with umami or odour-activity data would firm these up.
- **Seasonal theanine conflict:** "spring peak" (wu2025) vs "fall peak" in Mississippi (zhang2020).
- **Full list** of unretrieved papers, marked ✗: `sources/index.md`.

## 7. Starting the next topic

1. Add the theme to `Notes.md`.
2. Search with `scripts/epmc_search.py LOG.json < queries.txt` (Europe PMC open-access subset) or `scripts/oa_search.py` (OpenAlex); both take "key<TAB>query" lines. Log to `sources/search-log/<date>_<topic>_*.json`. Check licences with `scripts/oa_check.py`; open access only, no bronze. Download full texts from NCBI efetch (`db=pmc`) and convert them with `scripts/jats_text.py`. Get APA citations with `scripts/crossref_cite.py` and add them to `sources/index.md` under a new numbered section.
3. Read the papers fully. Keep numbers in `sources/reading-notes.md`.
4. Write a theme file in `connections/` in the same format: summary table first, then chains with per-link magnitude, conditions, source location and tier. Every matrix edge's chain needs a finding row in a theme file.
5. Add nodes (check `--resolve` first to avoid duplicates; a cause needs a short code) and edges to the CSVs. Add relevance weights where needed. Give every new node a row in `graph/vocabulary_curation.csv` with its topic, and list a new theme file under its topic in `graph/topics.csv`.
6. In `graph/claim_overrides.csv`, mark review documents on tier A/B edges as "review or cited claim", and set each document's sign on a new ± edge. Give every new contradicting pair a verdict in `graph/conflict_review.csv`.
7. Run the full rebuild (section 3), check the audit, and republish the four pages.

Scratch files from this session (extracted paper text, OCR) lived in a session-specific temp folder and will not carry over. Re-extract from `sources/downloads/` if needed.

## 8. Session 2 (2026-09-27): Fungal disease

**Theme:** "Fungal disease, e.g. blister blight" from `Notes.md` (the first unfinished biological item). **User rule for this theme: open-access sources only.** Interpreted as gold or hybrid with an open licence (checked via OpenAlex). "Bronze" (free to read, no licence) was excluded.

**Output:** 13 papers in `sources/downloads/` (index section 6), notes appended to `sources/reading-notes.md`, theme file `connections/fungal-disease.md` (chains FG1–FG12), matrices rebuilt, report republished to the same link (version 2).

**Structure decisions**
- Two kinds of fungal evidence are kept apart. **Blister blight and small leaf spot**: young shoot, field, reach the cup (merged in level ② as `shoot_disease`). **Anthracnose and grey blight**: mature, wounded leaves, lab inoculation, 1–6 days, mostly a yield issue. They disagree on EGCG and flavonols, so they stay separate rows.
- Anthracnose left the old `pests` group (that group was deleted). As a cause it lowers EGCG, and a merged row would have read "pest pressure lowers EGCG".
- New nodes: `blister_blight`, `leaf_spot`, `grey_blight`, `sunshine`, `leaf_wetness`, `leaf_sugars` (plucked-shoot sugars, kept apart from `bud_sugars`), `total_volatiles`. The alias "fungal infection" was removed from `anthracnose` (too broad). Short codes were added to `anthracnose`, `total_catechins`, `caffeine`, `anthocyanins` and the `alkaloids` / `other_flavonoids` groups, because these are now causes (anti-fungal edges).
- **Script change:** `relevance_matrix.py` now counts a cause in category `pest` as itself (identity path, e.g. blister blight → pest pressure +1). Without it, disease rows read "less pest pressure" through the amino-acid → leafhopper path. Only the pest row changed for older causes; this was verified against the previous CSV.

**Findings worth remembering**
- Blister blight (field): catechins −24 %, EGCG −35 %, caffeine −19 %, amino acids −25 %, theanine −22 %, sugars +77 to +132 %, total volatiles −42 %, yield −20 to −50 %. Triggered by RH > 80 %, ≥ 11 h leaf wetness, < 3.5 h sun a day, 15–25 °C; stopped by ≥ 32–35 °C.
- **Unresolved sweetness conflict:** the han2024 panel tasted diseased tea as clearly sweeter. zhong2023 says sugars sit below taste threshold, and the level-③ derivation gives *slightly less* sweet. The weights were not tuned to match; this is documented in fungal-disease.md FG3.
- han2024 and wan2023 are the same group, site and harvest: not independent.
- Small leaf spot is worse for the cup than blister blight (theanine −51 %, volatiles −63 %).

**Gaps:** Mur 2015, Gulati 1999, Ponmurugan 2016, Zhou 2024, Deng 2023, Wang 2016 are all closed access (list in fungal-disease.md). No open-access made-tea (processed) data on diseased leaf exists in the set.

**Next unfinished biological items in `Notes.md`:** frost and cold damage; drought, heat and climate extremes.

## 9. Session 2, continued: Frost and cold; Drought, heat and climate extremes

Both topics are done through all three levels; the report is at **version 3**. Theme files: `connections/frost-cold.md` (FR1–FR7) and `connections/drought-heat.md` (DR1–DR7, HT1–HT3). Sources are in index sections 7 and 8, with notes in `reading-notes.md`. Open access only, as in section 8.

**Tooling notes (new)**
- **Google Scholar returned a CAPTCHA** during the drought search. The OpenAlex API (`api.openalex.org/works?filter=open_access.is_oa:true&search=...`) worked as a substitute and also gives the open-access status and licence. Logs are `search-log/*_openalex_*.json`.
- **MDPI PDFs** are blocked on mdpi.com but download from `https://mdpi-res.com/d_attachment/<journal>/<journal>-<vol>-<id>/article_deploy/<journal>-<vol>-<id>.pdf`.
- **ScienceDirect** blocks even open-access Elsevier papers, also for a web-fetch agent. Four such papers are listed as ✗ to fetch by hand.
- Check the first author with Crossref *before* naming files: three frost files and one drought file were first misnamed from Scholar or OpenAlex hints and then renamed (ahmed2014b is not "kowalsick2014").

**Matrix changes**
- New nodes: `chilling` (0–10 °C, no ice), `frost_injury` (plant-state; causes: altitude, bud break, chilling ↓, frost protection ↓), `frost_protection`, `monsoon_rain` (season-long rain, separate from `rain_after_drought`).
- Existing review-based edges were **replaced by measurements** where available: heat → theanine (now −0.75 A, li2018-ht); drought → theanine (−0.5 A). Drought → catechins, EGCG, caffeine and polyphenols are now **± (conflict)**: severe lab drought ↓ vs field or mild drought ↑. Drought → terpenes is ±.
- `temperature` → catechins and caffeine are ± (two reviews disagree); → theanine −0.5 ?.

**Findings worth remembering**
- Spring frost: buds are damaged below 4 °C Tmin; one Zhejiang frost (2016) cost 3,700 t and 1.8 billion yuan. Frost frequency reaches 68 % at 1,600 m. **Conflict:** frost days are falling in China, but phenology-weighted risk is rising in Japanese hill gardens, because bud break advances 0.33 d per year.
- Monsoon rain after a spring drought: leaves up to +50 %, catechins and caffeine up to −50 %, price −51 % (ahmed2014a). Heat at 35 °C for 5 days: theanine −36 %.
- Level ③ quirk: frost_injury → "less pest pressure?" through the amino-acid → leafhopper path (kanu2025 claim). It is technically consistent but weak.

**Next unfinished items in `Notes.md`:** Terroir (sun, altitude, soil pH and microbiome), then Water chemistry for brewing.

## 10. Session 2, continued: Terroir

Done through all three levels; the report is at **version 4**. Theme file: `connections/terroir.md` (TE1–TE7). Sources are in index section 9 (13 papers, including one wine review), with notes in `reading-notes.md`. The search used OpenAlex only.

**Matrix changes**
- New category **`soil`**, added to both `CAUSE_ORDER` and `EFFECT_ORDER` in `build_matrix.py`. New nodes: `soil_ph`, `soil_fertility`, `plantation_age` (soil category); `legume_intercrop`, `organic_fert` (management).
- `altitude → total_catechins` is now ± (su2019 +11 % vs wu2025 claim). `uvb → flavonol_glycosides` was upgraded to ~ B (liu2018-uv), and `uvb → egcg` was added.
- Soil microbes are **not** matrix nodes. Every microbe → cup link in the sources is correlational; see "Soil microbes" in terroir.md.

**Overlap with future `Notes.md` topics:** `legume_intercrop` and `organic_fert` belong to "Farming inputs", and the ancient-garden comparison (TE7) to "Plant age, ancient trees". Reuse these nodes rather than creating duplicates when those topics come up.

**Next unfinished item in `Notes.md`:** Water (brewing-water chemistry: magnesium, hardness, iron). After that come the candidate themes (cultivar, farming inputs, harvest, processing, storage, brewing, safety, effects on the drinker).

## 11. Session 2, continued: Brewing water

Done through all three levels; the report is at **version 5** (lede now mentions brewing water and clarity). Theme file: `connections/water.md` (WA1–WA6). Sources are in index section 10 (6 papers; dlugaszek2024 ✗ Springer-blocked), with notes in `reading-notes.md`. Search logs: `search-log/2026-09-28_water_openalex_1/2.json`.

**Matrix changes**
- New categories **`brewing`** (cause) and **`infusion`** (effect), added to both order lists in `build_matrix.py`. New nodes: `water_alkalinity` (ALK-W), `water_minerals` (HARD-W), `water_iron` (IRON-W), `infusion_browning`, `infusion_turbidity`. Edges are chains WA1–WA5.
- New outcome **`clarity`** (CLARITY) in `outcomes.csv`. Relevance weights: `infusion_browning → green_colour −1.0 D`, `infusion_turbidity → clarity −1.0 D`.
- `relevance_matrix.py` now gives pest-category causes an identity edge (`self_edges`), and `propagate` takes `nodes`.

**Verdicts on the brief's examples**
- "High Mg → sweeter": only partly supported. Mineral-rich tap water made green tea taste sweeter because it extracted about half the EGCG, so the tea was less bitter (franks2019). No open-access study isolates Mg, and Yin 2014 (cited) reports the opposite for Ca.
- "Hard water + iron → darker": the darkening is well supported and driven by alkalinity (cabrera2021, ma2024 r = −0.91 to −0.98). There are no open-access data on iron and colour; the only iron data is an aroma hump at 0.1 mg/L Fe³⁺.

**New helpers in `scripts/`** (the scratchpad copies were lost between sessions):
- `oa_check.py`: reads "key DOI-or-title" lines on stdin and prints OA status, licence, PMCID and year.
- `jats_text.py`: converts JATS XML to text, including tables in `floats-group`.

**Next unfinished item in `Notes.md`:** the candidate themes, starting with **Cultivar and genetics**, then farming inputs, harvest, processing, storage, brewing (temperature/time; reuse the `brewing` category), safety (dissolved As and metals from bai2023 fit here) and effects on the drinker.

## 12. Session 2, continued: Cultivar and genetics

Done through all three levels; the report is at **version 6** (the intro now starts with "How cultivar, shade, …"). Theme file: `connections/cultivar.md` (CV1–CV5). Sources are in index section 11 (14 new papers; the Enshi cultivar study was already `li2022` in section 5 and is reused), with notes in `reading-notes.md`. Search logs: `search-log/2026-09-29_cultivar_openalex_1/2.json`.

**Matrix changes**
- New category **`genotype`**, in both order lists in `build_matrix.py`. New cause nodes: `var_assamica` (ASSAMICA), `albino_cultivar` (ALBINO), `purple_cultivar` (PURPLE), `theobromine_type` (NO-CAF). Edges are chains CV1–CV4.
- The aliases `albino|chlorina` moved from `chlorophyll` to `albino_cultivar`.
- `chlorophyll → theanine` and `chlorophyll → free_aa` were upgraded from `? C` to tier A (huang2023: r < −0.8).
- `relevance.csv`: `theobromine → bitterness` is now `0 ± C` (zeng2022: caffeine-free wild tea was the most bitter).
- CV5 (cultivar spread under one process) has no matrix node, because it has no direction; it lives in the theme file only.

**Verdicts on the brief's examples**
- "var. sinensis vs var. assamica": the Assam type has +47 % catechins and 2.5–9× the flavonol glycosides. It does **not** differ in caffeine or theanine (136 and 339 accessions). The EGCG result conflicts between sources.
- "Albino/yellow → more theanine, fewer catechins": supported (theanine ×2.8, catechins −37 %, EGCG −47 %; li2019).

**Tooling**
- New `scripts/oa_search.py`: OpenAlex OA search that retries on HTTP 429 and writes the search-log JSON. Input is "key<TAB>query" lines on stdin.
- `jats_text.py` skips tables inside some XML; dump `table-wrap` elements directly when a paper's tables are missing.
- Python's `csv.writer` writes CRLF by default. Pass `lineterminator="\n"` or convert afterwards, or the whole CSV shows as changed in git.
- Check the index for an existing DOI before adding a paper (this is how the `li2022` duplicate was caught).

**Next unfinished item in `Notes.md`:** Farming inputs (nitrogen fertilisation → theanine and umami; organic vs conventional). Reuse `nitrogen`, `organic_fert` and `legume_intercrop`.

## 13. Session 3: Harvest decisions

Done through all three levels; the report is at **version 7** (the lede now names harvest season, plucking standard, machine harvesting and tree age). Theme file: `connections/harvest.md` (HV1–HV10). Sources are in index section 12 (26 papers; 5 open-access papers blocked, marked ✗). Notes are in `reading-notes.md`, and the search logs are `search-log/2026-09-29_harvest_1/2.json`. **Google Scholar worked again** (no CAPTCHA); OpenAlex was used only for OA status and returned many HTTP 503s (retry with waits).

**Matrix changes**
- New category **`harvest`** (in both order lists in `build_matrix.py`; the report template's `CATEGORY_NAMES` now also labels harvest, genotype, soil, brewing and infusion). `summer` moved from `climate` to `harvest`.
- New nodes: `autumn` (AUTUMN), `late_spring` (LATE-SPR), `coarse_plucking` (COARSE), `stem_inclusion` (STEMS), `machine_harvest` (MACHINE), all harvest category; `tree_age` (TREE-AGE, plant-state). `tree_age` is not `plantation_age` (soil sickness from monoculture).
- The four old `summer` edges were replaced by measured ones: theanine is now **−0.75 A** (was ±), catechins +0.5 A, EGCG +0.75 A, and caffeine is now **±** (was +0.5).
- Pruning gained measured edges from pruned vs unpruned bushes (li2022-unprune): amino acids −0.75 A, EGCG +0.5 A.
- The key `zhou2024` was already taken (leaf-spot paper), so the mechanisation paper is **`zhou2024-mech`**.

**Verdicts on the brief**
- Theanine season conflict: **spring vs summer settled** (summer ×0.55–0.56, two HPLC studies); **spring vs autumn still open** (China lower, Mississippi higher).
- Machine vs hand: a non-selective cutter caused ≥ 50 % metabolite losses and 66 % low-grade tea (vs 9 %), but hand-held shears lost only 1–3 %. Selectivity is what matters.
- Ancient trees: panels agree on a sweeter, mellower cup (small margins; fragrance fainter). The chemistry is inconsistent apart from lower EGCG. Unpruned bushes alone gave +53 % amino acids.

**Known quirks**
- Level ③ gives coarse plucking as *less* bitter (via caffeine), but the panels said more bitter. This is documented in harvest.md HV6 and not tuned.
- In this project "autumn" can mean August (huang2025) or October (yin2022); see harvest.md HV2.

**Parallel sessions:** another session (processing theme) ran at the same time. By agreement it takes index section 13, HANDOVER section 14 and report version 8. Re-read the CSVs before writing, and append rather than rewrite shared files.

**Next unfinished item in `Notes.md`:** Farming inputs (nitrogen, organic vs conventional; reuse `nitrogen`, `organic_fert`, `legume_intercrop`). Processing is under way in the other session.

## 14. Session 3 (parallel): Processing

Done through all three levels; the report is at **version 8** (the lede adds "how withering, oxidation and drying shape it"). Theme file: `connections/processing.md` (PR1–PR7). Sources are in index section 13 (12 papers; lee2019 ✗, Springer blocked), with notes in `reading-notes.md`. Scope agreed with the Storage session: this theme covers enzymatic processing only (withering, fixing, rolling, oxidation, drying); pile fermentation and ageing are theirs.

**Matrix changes**
- New category **`processing`**, in both order lists and in the template's `CATEGORY_NAMES`. Cause nodes: `withering` (WITHER), `sun_withering` (SUN-WITHER), `oxidation` (OXID), `ferment_temp` (FERM-TEMP), `drying` (DRYING). New taste nodes: `theaflavins`, `thearubigins`, `theabrownins`. Chains PR1–PR5; fixing (PR6) has no node because it is a trade-off with no single direction.
- `relevance.csv`: theaflavins → clarity +0.75 A (brightness, zhu2022-fe R² > 0.7); theaflavins → astringency +0.5 ? C; thearubigins → clarity −0.5 ~ B; theabrownins → clarity −0.75 A. The `clarity` outcome ("clarity and brightness") now covers black-tea brightness as well as haze.
- `scripts/relevance_matrix.py`: `POST_HARVEST = {"processing", "brewing", "storage"}`. Causes in these categories skip grower outcomes (yield, pest). Without it, drying → free amino acids → leafhopper attraction produced a nonsense "pest pressure" cell.

**Verdicts on the brief's examples**
- "Withering degree and temperature → aroma, amino acids": amino acids +17–32 % (Phe ×39); linalool ∩, +61 % at 10 h; best at 66–70 % moisture or 8–10 h. Theanine falls in black tea (−23 %). Consumers did not notice the difference (ntezimana2021). No open-access paper isolated withering *temperature*; only degree, time and light.
- "Oxidation time and temperature → theaflavins/thearubigins, colour, briskness": polyphenols −46 % with more oxygen, redness +37 %; theaflavins ∩ (peak ~3.5 h); 20 → 30 °C cuts theaflavins 58 %. Briskness is only a cited claim.

**Tooling**
- The OpenAlex daily quota ran out (HTTP 429 with Retry-After ~67,700 s). `scripts/oa_search.py` now gives up if asked to wait more than 300 s. The new `scripts/epmc_search.py` searches the Europe PMC open-access subset (same "key<TAB>query" input; prints licences). Use `TITLE:` field queries, because full-text matches are noisy.
- Europe PMC also throttles (503s, empty bodies). NCBI efetch (`db=pmc`) and Crossref were reliable for full texts and metadata.
- The Artifact publish is refused when another session has published since. Diff against the saved copy, Read part of it, then republish.

**Next unfinished items in `Notes.md`:** Farming inputs (unless the parallel session takes it); Brewing beyond water; Safety; Effects on the drinker. Storage is in progress in the parallel session (index 14, HANDOVER 15, report v9).

## 15. Session 3: Storage, ageing and microbes

Done through all three levels; the report is at **version 9** (the lede adds "how pile fermentation and years of storage transform it"). Theme file: `connections/storage.md` (ST1–ST8). Sources are in index section 14 (24 papers; 9 open-access papers blocked, ✗). Notes are in `reading-notes.md`. Search logs: `search-log/2026-09-29_storage_1.json` (Scholar) and `_storage_epmc_1.json` (Europe PMC). OpenAlex's daily quota was used up, so licences were checked through Europe PMC (`isOpenAccess`, `license`) and Crossref (`license` URLs).

**Matrix changes**
- New category **`storage`** (both order lists in `build_matrix.py`; it was already in `POST_HARVEST` in `relevance_matrix.py`). New causes: `pile_fermentation` (PILE-FERM), `fungal_flowering` (FLOWERING), `aging_raw` (AGE-RAW), `aging_ripe` (AGE-RIPE), `shelf_time` (SHELF), `storage_temp` (STORE-T).
- New effect `aged_aroma` (aroma) and new drinker **outcome `aged_note`** ("Aged / woody / stale aroma") with `aged_aroma → aged_note 1.0 D`. Also `theabrownins → astringency −0.25 ? C`.
- Reuses the processing session's `theaflavins`, `thearubigins`, `theabrownins` nodes.
- Raw and ripe ageing are separate causes because they differ (ripe tea has already lost its catechins; raw tea still browns).
- Do not add "ageing" as an alias: it normalises to "age" and collides with `tree_age`.

**Verdicts on the brief**
- Pile fermentation is the biggest chemical change in the project (EGCG ×0.02, theabrownins ×5), and caffeine survives it.
- Ageing follows a hump (raw pu-erh dips at 3–5 yr and peaks at 9; ripe pu-erh balances at ~15; Kejia green tea is best at 10 of 20 yr).

**Known quirks**
- Level ③ cannot reproduce the sweetness that panels report after fermentation or ageing (the sugar edge is ±). Documented in storage.md ST2 and README link 20, as for FG3 and WA6.
- Green tea `shelf_time` shows only "less bitter/astringent" at level ③; its real losses (colour, fresh aroma) lack open-access numbers.

## 16. Session 3 (parallel): Effects on the drinker

(Section 15 is reserved for the Storage theme, which the parallel session is writing.)

Built through all three levels. **No separate report version:** Storage's **version 9** was built with these CSVs already in place, and a rebuild after it was byte-identical, so version 9 carries this theme. Theme file: `connections/drinker.md` (DRINK1–DRINK6). Sources are in index section 15 (10 papers; the classic isotope trials are paywalled or bronze and are used only via delimont2017), with notes in `reading-notes.md`. Search: Europe PMC (`search-log/2026-09-29_drinker_epmc_1/2.json`).

**Matrix changes (no new category or nodes)**
- `outcomes.csv`: `stimulant` is relabelled **"Alertness and attention (caffeine kick)"** (short ALERT). New drinker outcomes: **`calm`** (CALM, "Calm / stress relief") and **`iron_absorption`** (IRON, "Iron absorbed from a meal").
- `relevance.csv`:
  - caffeine → stimulant is upgraded to A (payne2025, dodd2015); theanine → stimulant 0 ± A (helps alone, cancels caffeine at tea doses).
  - theanine → calm +0.25 ? B; caffeine and EGCG → calm −0.25 ? C (the CE/TA claim).
  - polyphenols → iron −1.0 A (black tea −61 to −72 %); total_catechins → iron −0.5 ± A (green tea n.s.); thearubigins → iron −1.0 ~ D, so oxidation shows as offsetting for iron instead of falsely "iron-friendly".
- CSV quoting: the committed `relevance.csv` and `outcomes.csv` quote the basis / more_means column. Rewriting a whole file with `csv.writer` changes the quoting of every row. Restore unchanged rows from `git show HEAD:` or append only.

**Verdicts on the brief's examples**
- "Caffeine + L-theanine → alertness, mood": small-to-moderate attention gain (SMD 0.20–0.71, hour 2), mostly caffeine. At 1–2-cup doses, theanine cancelled caffeine's gains in one RCT. Trial theanine doses (100–200 mg) equal 7–20 ordinary cups, but one 60 mL gyokuro (~170 mg).
- "Tea polyphenols → less non-haem iron": strong for single meals (black tea −61 to −72 %; green tea −26 % n.s.). Weak for iron status (ferritin −10 to −15 % at ≥ 3 cups/day; deficiency OR n.s.).

**Next unfinished items in `Notes.md`:** Farming inputs; Brewing beyond water (temperature, steep time, milk); Safety of what's in the cup.

**Findings export (2026-09-29):** `scripts/export_findings.py` writes `connections/findings.csv`, one row per table row across all theme files plus README's conflicts (897 rows: 123 summary, 696 link, 78 conflict). Columns: theme, file, chain_id, section, row_type, finding, direction, magnitude, conditions, source, tier, cup_meaning, side_a, side_b, reason, other. Re-run it after adding or editing a theme.

**Evidence graph (2026-09-29):** `connections/graph/`, see its README. `scripts/build_graph.py` builds the canonical vocabulary (122 nodes: variable, unit/levels, polarity, stage, groups), a label map from each document's wording to nodes (with contrast and scope qualifiers), and one edge per claim per document: 567 claims over 409 pairs from 125 documents, with 34 contradicting pairs kept as parallel edges. It also writes `tea.graphml`. `scripts/query_graph.py` loads it into networkx from the project's `.venv/` (added to `.gitignore`). The hand-edited inputs are `graph/vocabulary_curation.csv` (add a row for every new node, or the build flags it) and `graph/claim_overrides.csv` (set the sign for each document on a new ± edge). Re-run `export_findings.py` and then `build_graph.py` after any theme or matrix change.

**Graph audit and restructure (2026-09-29, report version 10):** see `connections/graph/README.md` and `audit.md`.
- **Source fixes.** Document keys corrected in the cultivar theme and matrix (li2019 → li2019-xx, wang2014 → wang2014-ch, li2016 → li2016-ab). 9 sourced edges added to the matrix (PPO chain B5, machine harvest HV7, intercropping microclimate S12, summer → heat HV1). `ppo` has short code PPO.
- **Graph layer.** 9 canonical variables group the level / range / scope nodes (e.g. temperature / heat / chilling → air_temperature). There are part_of / precursor_of / implies edges; chlorophyll's cross-cultivar edges are typed `association` and left out of causal paths. Bundled outcomes are split (leaf vs liquor colour, clarity vs brightness, floral vs honey); outcome:yield is merged into yield, and outcome:pest is an aggregate. Wrong roles fixed: tree_age and nerolidol are drivers, visible_damage is a state.
- **Results (before → now).** One connected graph (was 120 + an island of 2). Mean outcomes reachable per driver 9.6 → 12.4 (3.9 → 6.5 on tier A/B claims). Drivers with no strong-evidence outcome 12 → 8 (humidity, leaf wetness, nitrogen, photoperiod, plucking, plucking interval, frost protection, water iron). There are 20 feedback loops (leafhopper ↔ leaf chemistry, fungus ↔ antifungal compounds). About half of driver → outcome pairs have paths that disagree in sign.
- **When adding nodes.** Give each a row in `graph/vocabulary_curation.csv`, plus `variable_id` if it's a level or range of an existing variable. Then run `export_findings.py`, `build_graph.py` and `.venv/bin/python scripts/audit_graph.py`.

**Cycle validation (2026-09-29):** `connections/graph/cycles.md`. 30 cycles once zero-sign ("no effect") pairs are left out. Only anthracnose ↔ anthocyanins is shown in both directions (li2023, same pathogen, gene manipulation in tea leaves). Leafhopper ↔ amino acids / callose and bud break ↔ frost are plausible, with one side measured or established physiology. The catechin / caffeine / theobromine ↔ anthracnose loops rest on in-vitro links and li2023 contradicts them in the leaf. 16 insect–fungal compositions are not real loops. Graph changes:
- zero-sign pairs are excluded from paths and metrics, and second-hand "citing X" keys are no longer counted as documents;
- claims carry `evidence_type` and `scope`, and a review claim is at most tier C;
- new matrix edge: leafhopper infestation (12 h) → callose (chen2020), and a new structural link leafhopper numbers → short-term feeding;
- `audit.md` grades each cycle by its weakest link.

**Graph statistics page (2026-09-29):** https://claude.ai/artifact/GTVVuw2df5kmQaRrvqR2x5, built by `.venv/bin/python scripts/build_graph_stats.py` from the graph CSVs (template `scripts/graph_stats_template.html`, output `connections/graph/stats.html`). After rebuilding the graph, rerun it and republish the same file path, or pass the URL from a new session.

## Report redesign: cup-first (2026-09-29, report version 12)

The Leaf to Cup report (https://claude.ai/artifact/9Ztd24EMLAQdB2zT1FVZBA) now opens on what reaches the drinker. The matrices moved to an "Evidence" appendix.
- **Your cup** (default view): pick an outcome grouped as Taste / Aroma / Look / In your body / For the grower. The page lists the levers that raise it and the levers that lower it, strongest first, each with a confidence label (measured, figure only, claim, disputed, opposing routes) and an expandable trail: lever → compound (value, tier, paper) × compound → outcome weight. Alongside, "What carries it" lists the compound weights. The URL hash deep-links to an outcome, e.g. `#bitterness`.
- **By lever**: the whole cup profile of one lever. Only real levers appear, in 8 groups (Cultivar & plant, Place soil & weather, Growing practice, Pests & disease, Harvest, Processing, Storage & ageing, Brewing). Hormones, signals, defences and physiology stay in the matrices. The URL hash deep-links to a lever, e.g. `#shade`.
- **Outcomes split at the source.** outcomes.csv has a new `group` column and the atomic outcomes leaf_colour, liquor_colour, clarity, brightness, floral and honey (replacing green_colour and the combined clarity and floral outcomes). Now 17 outcomes. The graph's retarget rules and extra outcome nodes for these were removed.
- **Where things live.** `scripts/build_report.py` builds the new views in `cup_level()`, using the same one-hop scoring as level ③ but per lever. Lever groups are in `LEVER_GROUPS` / `lever_group()`; new cause categories must be mapped there or they stay out of the cup views.
- **The lede is no longer a topic list.** Don't `sed` new topics into it; new outcomes and levers appear automatically.

## Evidence map and topics (2026-09-30)

The evidence graph is drawn as an explorable network: https://claude.ai/artifact/C192pV7fpcyX2M3U1CXPmh (version 1). Build it with `python3 scripts/build_graph_map.py` (template `scripts/graph_map_template.html`, output `connections/graph/map.html`), then republish the same file path, or pass the URL from a new session.
- **What it shows.** Cytoscape.js with the fCoSE layout. Each topic is a box; nodes are coloured and shaped by kind; lines are coloured by direction (raises, lowers, papers disagree, no effect), thicker with more papers, and dashed or dotted when the best evidence is a review or an inference. A switch shows one line per paper, so contradictions appear as parallel lines. Clicking a node lists its links and traces causes up or effects down (1–3 steps or all), grouped by topic. Clicking a line lists every paper's claim with magnitude, conditions, notes file, chain and citation. Filters cover topics, evidence tier, structure links, associations, variables and contested links only. The URL hash deep-links to a node (`#outcome.umami`) or a topic (`#topic.biology`).
- **Topics are part of the vocabulary.** `connections/graph/topics.csv` lists the `Notes.md` categories in order (as of 2026-11-02: biology, terroir, water, cultivar, harvest, processing, storage, brewing, drinker; farming inputs and safety were removed, see section 22), plus the shared layers chemistry, cup and grower, with each topic's theme files. Every node has a `topic` in `vocabulary_curation.csv` or `variables.csv`. `nodes.csv` and the GraphML carry it. Each claim in `edges.csv` carries `theme`, the file of its chain.
- **How nodes were assigned.** A node goes to the topic whose theme files supply most of its claims. Where `Notes.md` names an item under a topic, that wins: altitude and UV-B → terroir; nitrogen, organic fertiliser and legume green manure → terroir (farming inputs until 2026-11-02); plucking, plucking interval, pruning and tree age → harvest. Compounds go to chemistry, sensory outcomes to cup, body outcomes to drinker, and yield and pest pressure to grower. Brewing has 13 nodes since session 5 (9 levers and 4 canonical variables).
- **When adding a theme.** List the new theme file under its topic in `topics.csv`, and give every new node a `topic`. `build_graph.py` stops otherwise, and suggests a topic from the node's claims.
- **Chain ids renamed.** drinker.md used DR1–DR6, the same ids as drought-heat.md. It now uses DRINK1–DRINK6 (also in README cross-link 18 and section 16 above). `export_findings.py` accepts longer prefixes and stops if two theme files share a chain id. Graph nodes and edges were unchanged by the rename.
- **Audit output is now stable.** Cycles are listed rotated to their smallest node and sorted, so reruns give identical files. The Before column only appears when the audit is given the pre-restructure snapshot (`audit_graph.py BEFORE_DIR`). That snapshot lives in a session scratchpad, not in the repo.

## 17. Session 4: Tea types, the processing route of each type (2026-09-30)

Follow-up to Processing: "curate the processing steps for tea, e.g. what is special about oolong", as a graph whose arrows describe what each step hands to the next.
- **Sources.** 17 new open-access papers (index section 16, via Europe PMC; log `search-log/2026-09-30_tea-types_epmc.json`), all as JATS XML. li2023-six (section 13) anchors the six-type comparison; pile fermentation and ageing reuse section 14. Notes are in reading-notes.md under "Tea types".
- **Theme file** `connections/tea-types.md`, with chains SIX1, GREEN1, WHITE1, YELLOW1, OOLONG1, OOLONG2 (roasting), BLACK1, DARK1, PUERH1 and PUERH2. Each row is a transition: what the next step receives, with magnitude, conditions, source and tier. Chain ids are meaningful words; `export_findings.py` accepts any capital prefix and stops on duplicates.
- **What is special about each type.**
  - Oolong is bruised on purpose. Three or four tossing-and-rest rounds (6–18 h) cut EGC by 32 % and EGCG by 15 %, peak the theaflavins, raise jasmonic acid ×10.7, and release nerolidol, indole and farnesene about 40 min after each tossing. Oxidation is about 10–60 % by style, and then the leaf is fixed.
  - Roasting oolong costs 52–81 % of the theanine and gives roasted, sweet notes.
  - Green tea: fixing drives off 76 % of the volatiles and raises umami amino acids by 31–72 %.
  - White tea: 30–72 h of withering, never fixed or rolled.
  - Yellow tea: 10–13 h of damp heat after rolling; sweetness peaks at about 10 h.
  - Black tea: catechins −96 %.
  - Dark tea: 12 h of piling; microbes supply new enzymes.
  - Raw and ripe pu-erh: sun-dried maocha, then years of ageing, or 30–60 days of wet piling.
- **Matrix.**
  - New processing drivers `fixing` (FIX), `tossing` (TOSS), `yellowing` (YELLOW) and `roasting` (ROAST), with 24 edges.
  - New edges withering → caffeine, withering → flavonol glycosides, oxidation → EGCG and pile fermentation → flavonol glycosides.
  - Updated edges oxidation → total catechins (now tier A), oxidation → theaflavins, and pile fermentation → amino acids, polyphenols and sugars (with deka2021 and li2018-dark).
  - Rows for these were added to processing.md PR1/PR3 and storage.md ST1, so every edge's chain has its finding row.
- **Graph.** 137 nodes, 612 claims, 138 papers. topics.csv lists tea-types.md under Processing. One hand-set hump sign was added in claim_overrides.csv (oxidation → theaflavins, deka2021). The cycles are unchanged (30).
- **Process graph** in `connections/process/` (steps, teas, transitions; see its README). Built by `python3 scripts/build_process_map.py`, published at https://claude.ai/artifact/QzCHzwPY4gaDtbhUGQhkK7 (version 1). It is kept apart from the evidence graph because its arrows mean "comes next", not "causes".
- **Republished.** Report version 13, evidence map version 3, stats page version 3.
- **Known conflict.** Tasting panels say roasting raises sweet aftertaste. The derived cup score gives −0.25 for sweetness, because the sweet amino acids are destroyed and the compound weights do not cover roast products.
- **Not yet in the matrix.** Rolling and sun drying have no chemistry-level evidence of their own in these sources, so they exist only in the process graph.

## 18. Session 4: Famous teas matched to their type (2026-09-30)

Request: add the famous teas ("duck shit and so on") as a list matched to their tea type, with what is special about each.
- **Sources.** 22 new open-access papers (index section 17; logs `search-log/2026-09-30_famous-teas_epmc.json` and `_2.json`), with notes in reading-notes.md under "Famous teas". Teas covered by earlier themes reuse their sources. No open-access study was found for Junshan Yinzhen, Huoshan Huangya, Mengding Huangya or Darjeeling.
- **Theme file** `connections/famous-teas.md`, with chains FAMOUS1 (green), FAMOUS2 (yellow and white), FAMOUS3 (oolong), FAMOUS4 (black) and FAMOUS5 (dark and pu-erh). There are 37 teas, one table row each: what is special, magnitude, origin and leaf, source. topics.csv lists it under Processing.
- **Data** `connections/process/varieties.csv`, one row per famous tea: type (tea_id), origin, leaf, special, detail, steps, levers, compounds, source, tier. The famous-teas.md tables were generated from it once; keep the two in step by hand.
- **Ya Shi Xiang ("Duck Shit Aroma")** is a Phoenix Dancong single-bush variety. The name is literal, but its top volatile is hotrienol (22.8 %), the Oriental Beauty honey compound, and ketones make up 36 % of its aroma (zheng2024-dc). The paper places it in two different aroma families; this is logged as a conflict.
- **What sets famous teas apart:** the leaf (Tieguanyin, Dancong, Rougui, Anji Bai Cha), the place (Taiping Houkui, Lu'an Guapian, Wuyi vs Huizhou), the field (shade: gyokuro and matcha; leafhoppers: Oriental Beauty; old bushes: Laocong Shuixian, ancient-tree pu-erh), or a process twist (Longjing pressed flat, Lapsang smoked over pine, Fu brick's golden-flower mould, roasting of Wuyi and Dong Ding).
- **Matrix.** One change: yellowing → chlorophyll is now measured (wu2025-yt, tier B, marker ~) instead of a cited claim. sun2024-gy's part stays a cited claim through claim_overrides.csv.
- **Process map version 2** (https://claude.ai/artifact/QzCHzwPY4gaDtbhUGQhkK7):
  - Picking a tea hangs its famous teas below the map.
  - Each famous tea has a panel with what is special, the measurements, its steps, links into the evidence map, and citations.
  - The at-a-glance table gains a "Famous teas" column, and a full "Famous teas" table sits below it.
  - Deep links: `#oolong` for a tea, `#v.ya_shi_xiang` for a famous tea.
  - Step boxes were made taller so two-line labels fit.
- **Republished.** Report version 14, evidence map version 4, stats page version 4.

## 19. Session 4: Conflict review of the evidence graph (2026-09-30 to 10-01)

Request: check the written-out conflicts in the graph, find sources where needed, and correct them.
- **What a conflict is.** A node pair in `connections/graph/contradictions.csv` whose papers disagree in sign. There were 34; after the review there are 38: 2 disappeared through corrections, and 6 new ones appeared because the new papers added data to neighbouring edges (altitude → EGCG, amino acids, theanine; autumn → caffeine, polyphenols; drought → green-leaf volatiles).
- **Verdicts.** `connections/graph/conflict_review.csv` (hand-edited) gives each pair a verdict, its leaning, the reason with magnitudes, and what changed. `build_graph.py` merges it into contradictions.csv and writes `connections/graph/conflicts.md`. Current count: 1 resolved, 3 leaning, 11 range, 16 context, 5 weak, 2 genuine, plus 2 removed.
  - Resolved, leaning and removed pairs have lost their ±, so the cup model now scores them.
  - Range, context, weak and genuine pairs keep ±, so they score 0; the value beside the ± is only the leaning.
  - The build checks that verdict and marker agree. It also stops on stale or re-contradicting rows, and lists pairs that have no verdict yet.
- **Data errors fixed.**
  - The two Ahmed 2014 papers had each been entered on both the drought edges and, as mirror images, the rain-after-drought edges. ahmed2014a (field, spring drought vs monsoon) now sits only on rain after drought; ahmed2014b (greenhouse water level) only on drought. Rain after drought → caffeine is now −0.75.
  - tang2023 measured more ABA *content* in bursting buds while ABA signalling was switched off, so it is recorded as "no effect" on ABA → bud break (now −0.5 ?).
  - sabhapondit2012 only cites older work on flavonol glycosides in Assam type, so it was taken off that edge; yu2020 measured ×2.5–9.
- **New evidence (14 open-access papers, index section 18, notes under "Conflict review").**
  - Altitude: chen2014-alt (Taiwan oolong 170–1,600 m: catechins −50 %, EGCG −65 %), ren2025-alt (Fenghuang; mid-altitude peak; theanine −58 % at the top, tied to soil K), chen2026-lsy (Lushan, two picks). Altitude → catechins is now −0.5 (leaning) and altitude → caffeine −0.5 (tier A).
  - Temperature: zhang2014-sh separates temperature from light. Warmer leaves at equal light have 4–12 % fewer catechins, so temperature → catechins is −0.25 (leaning) and the summer catechin rise is attributed to light.
  - Withering: cheng2022-wrky shows water loss breaks theanine down (−54 % in 24 h, none in shoots kept in water); wang2022-wo adds solar withering. Withering → theanine leans −0.5, still ±, because the short green-tea spread raises it.
  - Stems: huang2024-stem and zhang2022-stem make stems about half as rich in caffeine as leaves, so keeping stems → caffeine is −0.25 (leaning); paiva2020 stands alone.
  - Mild drought aroma: liu2024-md finds linalool −5 to −50 %, green notes ↓ and linalool oxides ↑, against the review claims.
  - Autumn: zhang2022-wt shows Sep–Oct white tea has less caffeine and polyphenols than spring tea, while huang2025's August "autumn" has more.
  - Tree age: fang2025-at (+9 % caffeine, genotype confounded).
  - Cold: samarina2020 (amino acids ×3–5 under chilling), wang2025-th (review: cold lowers theanine), liu2025-cold (a freeze raises terpene emission; context only).
  - kimura2021 was added to temperature → bud break as a model.
- **Search gaps.** No new open-access study for summer vs spring caffeine, measured theanine under chilling, or Assam vs China type EGCG in one design. konwar2025 was downloaded and dropped (ranges only).
- **Theme files updated.** drought-heat (DR1, DR4 with a new magnitude column, DR6, HT3), terroir (TE3 rewritten), processing (PR1), harvest (HV2, HV4, HV6, HV9), frost-cold (FR5, FR7), flush-order (F4, F6), plus the conflict tables of cultivar, storage, fungal-disease, drinker and README. Each conflict row now names its verdict in bold.
- **Pipeline fixes.**
  - Findings like "Altitude (170 → 1,600 m) → …" and "Extra oxygen (0 → 3 h) → …" were split at the arrow inside the parentheses. `export_findings.py` and `build_graph.py` now split at the first arrow outside parentheses, which corrected six claim contrasts.
  - Review claims on the touched edges carry the evidence type "review or cited claim" in claim_overrides.csv, so they are capped at tier C.
- **Downstream.** 33 cells of the relevance matrix changed. Examples:
  - Altitude: astringency 0 → −0.5 and bitterness −0.5 → −0.75; umami +0.5 → 0, because altitude → amino acids is now disputed.
  - Autumn bitterness: +0.75 → +0.25 ±.
  - Stems: bitterness −0.25.
  - In the audit, driver → outcome pairs whose paths disagree in sign fell from 339 to 335.
- **Pages.**
  - The stats page lists every disagreement with its verdict and reason, and has verdict bars that filter the list.
  - The evidence map shows the verdict and reason in the link panel and in the "only where papers disagree" list.
  - Republished: report version 15, stats version 5, evidence map version 5, process map version 3.

## 20. Session 5: Brewing beyond water (2026-11-01)

Request: the three brewing questions in `Notes.md` (temperature, steep time and leaf ratio; the vessel, e.g. Yixing clay; milk).
- **Sources.** 19 open-access papers (index section 19; logs `search-log/2026-11-01_brewing_epmc.json` to `_epmc_4.json`), notes under "Brewing beyond water".
- **Theme file** `connections/brewing.md`, chains BREW1–BREW8. Headline numbers:
  - Hotter water: caffeine +29 to +60 % and theaflavins +60 % for +20–30 °C; more bitter and astringent, less umami.
  - Steep time: caffeine +53 to +70 % from 2 to 5 min; little change later.
  - Leaf per cup is the strongest brewing factor.
  - Second infusion: theanine 58 %, caffeine 83 %, EGCG 106 % of the first.
  - Cold brew: polyphenols −17 to −34 %. Tea bags: caffeine +30 to +90 %. Steel vs porcelain pot: +11–17 % extraction.
  - Milk: less astringency and bitterness, more sweetness; health effects with milk rest on closed-access studies.
- **Matrix.** Nine levers in category `brewing`: `brew_temperature` (BREW-T), `steep_time` (STEEP), `leaf_ratio` (LEAF-RATIO), `infusion_number` (RESTEEP), `cold_brew` (COLD-BREW), `tea_bag` (BAG), `teapot_steel` (POT-STEEL), `clay_teapot` (POT-CLAY), `milk` (MILK). 36 edges in BREW1–BREW7.
  - Milk has no compound edges. It scores the cup directly through `relevance.csv` (astringency −0.5 ~ B, bitterness −0.5 ~ B, sweetness +0.5 ~ B).
  - `relevance_matrix.py` `self_edges` gives brewing nodes with their own weights an identity path, as for pests. `build_report.py` leaves brewing nodes out of "What carries it".
- **Graph.** Conflict verdicts: re-steeping → caffeine (range), re-steeping → EGCG (range), cold brew → EGCG (context).
- **Fixed on the way.** An unquoted comma in an older `edges.csv` row (leafhopper_short → callose); a missing chain value that crashed `build_report.py`.
- **Republished.** Report version 16, stats version 6, evidence map version 6.

## 21. Session 5: Effects on the drinker, second pass, and a source-free validation (2026-11-02)

- **Sources.** 19 open-access papers (index section 20; logs `search-log/2026-11-01_drinker_epmc.json` and `_2.json`), notes under "Effects on the drinker, second pass".
- **Theme file** `connections/drinker.md` gained two chains:
  - DRINK7, tea itself → stress and sleep: a stress marker −12 %, subjective sleep better, EEG sleep unchanged.
  - DRINK8, brewing decides the dose: cold water extracts 44 % of the caffeine and 30 % of the EGCG per gram of leaf; hotter or longer steeps raise the caffeine + EGCG : theanine + arginine (CE/TA) ratio.
  - DRINK2, 4, 5 and 6 gained rows (theanine trials and a meta-analysis, the CE/TA threshold, a polyphenol isotope trial at −42 %, iron-status surveys).
- **Relevance.** caffeine → calm −0.25 ~ B; theanine → calm +0.25 ~ B; theanine → stimulant stays 0 ± A (matyus2025 meta-analysis, baba2021 added); polyphenols → iron absorption adds buerkli2022.
- **Caution.** alzaheb2017 (adjusted OR 0.01) and gibore2021 (AOR 0.06) report implausible odds ratios; only their prevalences are used.
- **Validation without the sources** (does the written knowledge hold up on its own?):
  - Arithmetic of every "a → b (x %)", "×k" and log2 figure: 121 checked, no real errors.
  - Edge sign vs the arrow in its theme-file row: 213 pairs, 22 mismatches, all explained, no flips.
  - A domain-knowledge screen of 148 headline facts; 9 doubtful facts were checked against the papers.
  - One real error: li2024-hs reported a range across samples, which had been read as a 55–60 % catechin loss in storage. shelf_time → total catechins is now −0.5 ~ B (was −1.0).
  - Over-generalisations narrowed: the 96 % catechin loss is Assam CTC black tea (tea-types.md, README link 23); the PR5 theanine loss is black-tea drying.
  - Kept on purpose: altitude → catechins −0.5 against a −50 % measurement, as the compromise across conflicting altitude studies.
  - Evidence types corrected in `claim_overrides.csv`: cao2022-tgy (cold brew), payne2025, dashwood2025 and unno2025 had been typed as measurements.
- **Republished.** Report version 17, stats version 7, evidence map version 7, process map version 4.

## 22. Topics and brewing variables (2026-11-02)

- **Topics.** The user removed Farming inputs and Safety from `Notes.md`. `graph/topics.csv` lost both rows (orders now 1–12). `nitrogen`, `organic_fert` and `legume_intercrop` moved to terroir, whose note now covers fertiliser and soil-building inputs. The evidence map's columns and lede follow (`COLUMNS` in `scripts/graph_map_template.html`).
- **Brewing variables** in `graph/variables.csv`, with the instance links in `vocabulary_curation.csv`:
  - `brewing_temperature`: hot brewing (`brew_temperature`) and cold brewing (`cold_brew`, inverted).
  - `steeping_contact`: `steep_time` and `infusion_number`.
  - `leaf_particle_size`: `tea_bag`. `brewing_vessel`: `teapot_steel` and `clay_teapot`.
  - Three new range-dependent effects: steeping contact → caffeine, polyphenols and theanine (up within one infusion, down over later infusions).
- **Still stale:** `connections/graph/README.md` lists farming inputs among the topics.

## 23. Session 5: Dead ends and weak drivers (2026-11-02)

Request: research the two weak spots from the audit. **Marker nodes** reached no outcome at all: bud_sugars, chl_ab_ratio, flush_growth, glutathione, leaf_temperature, old_leaf_share, sa, wax_alkanes. **Drivers** reached outcomes only through review claims: frost_protection, humidity, leaf_wetness, nitrogen, photoperiod_short, plucking, plucking_interval, water_iron.
- **Sources.** 30 open-access papers read, 17 used (index section 21; logs `search-log/2026-11-02_deadends_epmc*.json` and `_openalex*.json`), notes under "Dead ends and weak drivers". The index section lists the papers read but not used, with the reason.
- **Results.** Markers without a route 8 → 2; drivers without a tier A/B route 8 → 4.

| Node | New evidence | Where |
|---|---|---|
| Nitrogen | Yield +35 to +54 % at 300 vs 0 kg N/ha (8 years, Rwanda); theanine ×2.25 after 10 years on poor soil, +21 to +36 % in one autumn (−7.5 % in summer); catechins fall step by step; caffeine +24 % in one trial; topsoil pH −0.37 units; polyphenols ∩ (range verdict) | terroir.md TE8 |
| Plucking interval | 7 → 21-day rounds: annual yield −40 to −42 % (8 years, two sites) | harvest.md HV8 |
| Machine harvesting | Yield −46 to −63 %; removing immature shoots explains most of it | harvest.md HV7 |
| Maintenance foliage (old_leaf_share) | Cutting 15 leaves per bush per fortnight: shoot density −12 %, shoot weight −10 % | flush-order.md F8 |
| Day length (12 vs 16 h) | Sprouting 4 days later; photosynthesis and chlorophyll −17 % (chamber seedlings; the daily light sum also differs) | flush-order.md F4 |
| Pruning | Axillary bud grows out within 16 days; trans-zeatin up (figure) | flush-order.md F12 |
| Bud sugars | Reserves fuel bud break (authors' claim, tier C) | flush-order.md F6 |
| Iron in water | 4 µM Fe²⁺ during 40 min at 100 °C: green volatiles −18 to −38 %, catechins −5 %, aroma score 7.0 → 5.5. Bottled-tea conditions; small in a fresh cup | water.md WA5 |
| Salicylic acid | Grey blight raises SA ×1.7–2.6; leaves with less SA grow larger lesions (figure) | fungal-disease.md FG10 |
| Glutathione | Adds thickness (kokumi), umami, astringency and bitterness, but tested at 4–6× the natural cup level; weights 0.25 ~ B | bug-bitten.md B6 |
| Leaf temperature | Photosynthesis falls above ~35 °C (review); co-varies with phenolics across cultivars (association, no causal path) | shade.md S6 |
| Frost fans | Canopy top +1.6–2.0 °C within 20 m; frost injury not measured, so no new edge | frost-cold.md FR6 |
| Chlorophyll a/b | 2.5 in matcha and gyokuro vs 3.5 in other green teas; a marker of shading, no link to the cup | shade.md S1 |
| Wax alkanes | Do not set the leaf's water barrier; aroma role unproven | bug-bitten.md B8 |

- **Still without measured evidence:** frost_protection, humidity, leaf_wetness and plucking (tip removal). No open primary data was found. Still unconnected on purpose: chl_ab_ratio and wax_alkanes.
- **Matrix and graph files.**
  - Short codes added for new cause nodes: BUD-SUGAR, LEAF-TEMP, OLD-LEAF, SA.
  - `retarget.csv`: leaf_temperature → polyphenols is an association.
  - `conflict_review.csv`: nitrogen → polyphenols (range).
  - `claim_overrides.csv`: review documents on the upgraded edges (wu2025, decosta2007, hao2017, zhang2024, bai2023, ma2024) typed as cited claims; signs and scopes for cai2024-n, benti2022, hu2024-photo, gao2021-fe, herrera2022 and niu2025.
  - terroir.md TE5 lost its sentence about the removed Farming inputs theme.
- **Side effect: feedback loops 30 → 58.** All new loops come from SA ↔ grey blight and bud sugars ↔ bud break; 26 of them are longer chains through SA. `graph/cycles.md` still describes the 30 checked loops.
- **Not retrieved** (open access; MDPI and ScienceDirect blocked the download, and Unpaywall knows no other copy): pan2024-spr (sprinkler frost protection, 10.3390/agriculture14122302), zheng2026-pv (solar panels over a tea field, 10.3390/agriculture16010125), xiang2026-rh (high air humidity raises catechins, 10.1016/j.envexpbot.2025.106280). The `mdpi-res.com` route from section 9 was not tried for the first two.
- **Tooling.**
  - Headless Brave renders the pages for a check: `"/Applications/Brave Browser.app/Contents/MacOS/Brave Browser" --headless=new --disable-gpu --enable-logging=stderr --v=0 --virtual-time-budget=12000 --screenshot=OUT.png file://PAGE`. The built pages have no `</head>` or `</body>`, so append a check script at the end of a copy. macOS has no `timeout` command.
  - Do not use a headless browser to get past publisher bot checks; the permission system refuses it.
  - On an edge with several documents, every document's claim takes the edge's tier and the type "measured" unless `claim_overrides.csv` says otherwise.
  - Insert new `conflict_review.csv` rows above the block of `removed` rows; the leaning is `none` when there is none.
- **Republished.** Report version 18, stats version 8, evidence map version 8, process map version 5 (this also carries the section 22 changes).

## Open items (2026-11-02)

- **Blocked papers:** the three listed in section 23, plus the earlier ✗ entries in `sources/index.md`. Download by hand into `sources/downloads/`.
- **Weak spots in the graph:** frost_protection, humidity, leaf_wetness and plucking reach outcomes only through review claims.
- **`graph/cycles.md`** describes 30 loops; there are 58.
- **Label map:** 333 rows are "alias only, unverified" (a 40-row sample was about 85 % right; graph/README.md).
- **Explanatory UI text:** the report, stats page, evidence map and process map carry notes and help text that the user's global rules no longer allow in interfaces.
- **Evidence map layout:** fCoSE gives a different arrangement on each load, and topic boxes overlap.
- **Stale documentation:** `connections/graph/README.md` still lists farming inputs among the topics.
- **Commit:** the last commit is from 2026-10-03 (through section 19). Everything from section 20 on, and this handover update, is uncommitted.
