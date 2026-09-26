# Cause → Effect Magnitude Matrix

Derived from the chains in `connections/*.md`. Each cell scores how strongly a cause (column) moves an effect (row).

## Scale (−1 … +1)

The sign is the direction: **+** means more of the cause gives more of the effect, **−** means less. Scores sit on a 0.25 grid.

| Score | Meaning | Rule for measured changes | Rule for correlations |
|---|---|---|---|
| ±1.0 | Very strong | ≥ 2-fold (≥ +100 % or ≤ −50 %), or an on/off threshold switch | \|r\| ≥ 0.9 |
| ±0.75 | Strong | ≈ +41–100 % / −29–50 % (\|log2 fold change\| 0.5–1) | \|r\| 0.7–0.9 |
| ±0.5 | Moderate | ≈ +19–41 % / −16–29 % (\|log2 FC\| 0.25–0.5) | \|r\| 0.4–0.7 |
| ±0.25 | Weak | < ≈ 19 % / 16 %, or explains < 15 % of variation | \|r\| < 0.4 |
| 0 | No effect | Tested and not significant | — |

Changes in absolute units (e.g. °C of leaf temperature) are scored by judgement; the basis is stated in the provenance table.

## Markers

| Marker | Meaning | How the score was set |
|---|---|---|
| (none) | Size reported in the source | Rule above |
| **~** | Significant, but the size is only in a figure | Placed at ±0.5 |
| **?** | Claim in a review, no data in that paper | From the review's wording: "slight" 0.25, plain 0.5, "much / sharply" 0.75 |
| **±** | Sources disagree | Scored 0; see provenance |

Evidence tiers (A–D) are defined in `connections/README.md`.

## Column key (origins / causes)

| Code | Cause | Group |
|---|---|---|
| SHADE | Shade (light reduced below ambient) | light |
| HI-LIGHT | Light above photosynthetic optimum | light |
| UV-B | UV-B exposure | light |
| LH-SHORT | Leafhopper feeding (≤ 4 days) | insect |
| LH-LONG | Leafhopper feeding (~3 weeks) | insect |
| DAMAGE | Visible leaf damage (hopperburn) | insect |
| WOUND | Mechanical wounding | insect |
| NEROL | (E)-nerolidol exposure | signal |
| JA | Jasmonic acid | signal |
| ABA | Abscisic acid | signal |
| ZEATIN | Zeatin (cytokinin) | signal |
| GA | Gibberellin | signal |
| DREB17 | CsDREB17 expression | signal |
| FARNES | α-farnesene | aroma |
| DIENDIOL | Diendiol I | aroma |
| TEMP | Temperature (warmer; within ~12–30 °C) | climate |
| HEAT | Heat stress (> 35 °C) | climate |
| HUMID | Relative humidity (higher) | climate |
| DROUGHT | Drought / water deficit | climate |
| RAIN | Rain after a dry spell | climate |
| SHORT-DAY | Short days (< ~11 h) | climate |
| ALT | Altitude (higher) | climate |
| SUMMER | Summer harvest (vs spring) | climate |
| N-FERT | Nitrogen fertilisation (more) | management |
| PRUNE | Pruning | management |
| PLUCK | Plucking (removing the shoot tip) | management |
| PLK-INT | Plucking interval (longer) | management |
| INTERCROP | Tree intercropping | management |
| FLUSH | New flush growing over older leaves | plant-state |
| LEAF-AGE | Leaf age (lower position on the shoot) | plant-state |
| CHL | Chlorophyll content | plant-state |
| PHOTOSYN | Photosynthesis (net rate / capacity) | plant-state |
| BUDBREAK | Bud break / active flushing (opposite of dormancy) | plant-state |
| THICK | Leaf thickness / toughness | plant-state |
| FREE-AA | Free amino acids (total) | taste |
| POLYPHEN | Total polyphenols | taste |

## Matrix

Rows are effects, columns are causes. Blank = no link found in the sources read.

<div style="overflow-x:auto">

| Effect ↓ / Cause → | SHADE | HI-LIGHT | UV-B | LH-SHORT | LH-LONG | DAMAGE | WOUND | NEROL | JA | ABA | ZEATIN | GA | DREB17 | FARNES | DIENDIOL | TEMP | HEAT | HUMID | DROUGHT | RAIN | SHORT-DAY | ALT | SUMMER | N-FERT | PRUNE | PLUCK | PLK-INT | INTERCROP | FLUSH | LEAF-AGE | CHL | PHOTOSYN | BUDBREAK | THICK | FREE-AA | POLYPHEN |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **Free amino acids (total)** | +0.5~ |  |  |  | -1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  | +1 |  |  | -0.75? |  |  |  |  |  |
| **Total polyphenols** | -0.5~ |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ | -0.5? |  |  |  |  |  |  |  |  |  |  |  |  |
| **Theanine** | +0.5~ |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  | -0.5? |  | -0.5? |  |  |  | 0± | +0.5? |  |  |  |  |  | -0.5~ | -0.75? |  |  |  |  |  |
| **Total catechins** | -0.5~ | -0.25 | +0.5~ |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  | -0.5? | +0.5? |  | +0.5? |  |  | +1 |  | -0.5? | +0.5? |  |  |  |  |  |
| **EGCG** | -0.5~ | -0.25 |  |  | +0.5~ | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5~ |  | +1 |  |  |  |  |
| **Non-galloylated catechins (C / EC / EGC)** |  | -0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |
| **Flavonol glycosides** | -0.5~ |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Anthocyanins** |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Caffeine** | +0.5~ |  |  |  | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  | -0.5? | +0.5~ |  | +0.5? |  |  |  |  | -0.5~ |  |  |  |  |  |  |
| **Theobromine** |  |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **α-farnesene** |  |  |  | +1 |  |  | +0.5~ |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Diendiol I** |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Terpene volatiles (floral / woody)** |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  | +0.75 |  |  |  |  |  |  |  | -0.5? |  |  |  |  |  |  |
| **Hotrienol (formed in processing)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Green-leaf volatiles (grassy)** |  |  |  |  |  | +0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |
| **Bound aroma precursors (glycosides)** | +0.5~ |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Jasmonic acid** |  |  |  |  | 0 |  | +0.5~ | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **CsDREB17 expression** |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Salicylic acid** |  |  |  |  | +0.5~ |  | 0 | 0 |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Glutathione** |  |  |  |  | -1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Polyphenol oxidase activity** |  |  |  |  |  |  |  | +0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Callose** |  |  |  |  |  |  |  | +0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Lignin** |  |  |  |  |  |  |  | +0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |
| **Cuticular wax alkanes** |  |  |  |  | +0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Chlorophyll a/b ratio** | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Leaf / canopy temperature** | -0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5 |  |  |  |  |  |  |  |  |
| **Overwintering-leaf share of canopy photosynthesis** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -1 |  |  |  |  |  |  |  |
| **Chlorophyll content** | +0.5~ | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |
| **Photosynthesis (net rate / capacity)** | +0.5~ | -1 |  |  |  |  |  |  |  |  |  |  |  |  |  | 0± | -1 |  | -1 |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |
| **Bud break / active flushing (opposite of dormancy)** |  |  |  |  |  |  |  |  |  | 0± | +0.5~ | +0.5? | -0.5 |  |  | +0.5~ |  |  | -0.5? | +0.5? | -0.5~ |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |
| **Leaf thickness / toughness** |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Visible leaf damage (hopperburn)** |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Leafhopper pressure (population / feeding / survival)** | -0.5? |  |  |  |  |  |  | -0.75 |  |  |  |  |  |  |  | +1 | -1 | +0.5? |  |  |  |  |  | +0.5? | -0.5? |  |  | -0.5? |  |  |  |  |  | -0.5? | +0.5? | -0.5? |
| **Anthracnose infection** |  |  |  |  |  |  |  | -0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Soluble sugars in the bud** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5~ |  |  |  |
| **Shoot growth (rate / weight)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.75 |  |  | -1 |  | -0.5~ | -0.5? |  |  |  |  | +1 |  |  |  |  |  | +0.25 |  |  |  |
| **Yield** |  |  |  |  | -0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

</div>

## De-duplication decisions

Every cause and effect is one canonical node in `nodes.csv` with a list of aliases. Names are normalised before comparison (lower case, word order ignored, "tea", "plant" and similar filler dropped, simple suffixes stripped). "Tea shade", "shade tea", "shading" and "shaded leaves" all resolve to **Shade**. The build fails if two nodes share a normalised name. Normalising catches word order and inflection only. Real synonyms that use different words (e.g. "leaf toughness" / "thick leaves") are matched through the alias list, so add new synonyms there. Check a term with `python3 scripts/build_matrix.py --resolve "term"`.

**Merged because they are the same axis:**

- *Bud dormancy* and *bud break* → one node, **Bud break**. Anything that promotes dormancy scores negative.
- *Photosynthetic capacity*, *net photosynthesis* and *photoinhibition* → **Photosynthesis**. Photoinhibition counts as a negative effect on it.
- *Leafhopper population, incidence, survival, feeding rate* → **Leafhopper pressure**.
- *Low-chlorophyll (albino / yellow) cultivars* → the cause **Chlorophyll content**, with the sign inverted. These cells hold across cultivars, not within one plant under shade.
- *Shoot growth rate, shoot weight, leaf appearance rate* → **Shoot growth**.

**Kept separate on purpose (not duplicates):**

- **Shade** vs **Light above optimum**: catechins respond in a hump (shade.md S4). A single "light" axis would cancel two opposite effects out.
- **Temperature (12–30 °C)** vs **Heat stress (> 35 °C)**: past a threshold, the same direction of change reverses its effect.
- **Leafhopper feeding ≤ 4 days** vs **~3 weeks**: catechins go down short-term and up long-term.
- **Theanine** ⊂ **Free amino acids**; **EGCG** and **non-galloylated catechins** ⊂ **Total catechins** ⊂ **Total polyphenols**; **α-farnesene** ⊂ **Terpene volatiles**. These are nested measurements that papers report separately. Each is kept at the level the paper measured.


## Cell provenance

| Cause → Effect | Value | Tier | Chain | Source | Basis for the score |
|---|---|---|---|---|---|
| SHADE → Free amino acids (total) | +0.5~ | B | S2 | niu2025 Fig 2 | Sig.; size only in figure |
| SHADE → Total polyphenols | -0.5~ | B | S3 | niu2025 Fig 2 | Sig.; size only in figure |
| SHADE → Theanine | +0.5~ | B | S2 | niu2025 Fig S1 | Sig.; size only in figure |
| SHADE → Total catechins | -0.5~ | B | S3 | niu2025 Fig 2 | All 8 catechins sig. lower |
| SHADE → EGCG | -0.5~ | B | S3 | niu2025 Fig 2 | Sig.; size only in figure |
| SHADE → Flavonol glycosides | -0.5~ | B | S3 | niu2025 §3.3 | Sig. (metabolomics) |
| SHADE → Caffeine | +0.5~ | B | S7 | niu2025 Fig 2 | Sig.; size only in figure |
| SHADE → Bound aroma precursors (glycosides) | +0.5~ | B | S8 | niu2025 §3.3 | Sig. (metabolomics) |
| SHADE → Chlorophyll a/b ratio | -0.5~ | B | S1 | niu2025 Fig 1C | Sig.; size only in figure |
| SHADE → Leaf / canopy temperature | -0.75 | C | S6 | decosta2007 citing Gee 1982 | −10 to −12 °C at midday (absolute change, judged strong) |
| SHADE → Chlorophyll content | +0.5~ | B | S1 | niu2025 Fig 1C; xiang2025 Fig 1 | Sig. after 5 d under 85 % net; size only in figure |
| SHADE → Photosynthesis (net rate / capacity) | +0.5~ | C | S6 | decosta2007 citing Mohotti 2000 | 150 vs 650 µmol PAR: 'consistently higher'; less photoinhibition |
| SHADE → Leafhopper pressure (population / feeding / survival) | -0.5? | C | B12 | kanu2025 §5.4 | Review claim, no data |
| HI-LIGHT → Total catechins | -0.25 | A | S4 | xiang2021 Results | +13.0 % at 250 vs 550 (log2 0.18) |
| HI-LIGHT → EGCG | -0.25 | A | S4 | xiang2021 Results | +14.5 % at 250 vs 550 (log2 0.20) |
| HI-LIGHT → Non-galloylated catechins (C / EC / EGC) | -0.75 | A | S4 | xiang2021 Results | Non-esterified +74.7 % (log2 0.80); EGC +98.9 % |
| HI-LIGHT → Chlorophyll content | -0.5~ | B | S1 | xiang2021 Fig 2B; xiang2025 Fig 1A | 450/550 lower than 150/250; size only in figure |
| HI-LIGHT → Photosynthesis (net rate / capacity) | -1 | A | S5 | xiang2021 Fig 2 | Pn +130.5 % at 250 vs 550 µmol (log2 1.20) |
| UV-B → Total catechins | +0.5~ | B | S10 | niu2025 §3.2 | Inferred: UV-filtering film lowered catechins (film also warmer and more humid) |
| UV-B → Flavonol glycosides | +0.5? | C | S10 | wu2025 §3.2.2 | Review claim |
| UV-B → Anthocyanins | +0.5? | C | S10 | wu2025 §3.2.2 | Review claim |
| LH-SHORT → α-farnesene | +1 | A | B1 | scott2020 Table 1 | +7.2 ln units at 0.31 insects/leaf |
| LH-SHORT → Diendiol I | +1 | A | B2 | scott2020 Table 1 | Slope 3.67 ln units per insect/leaf (~39×) |
| LH-SHORT → Terpene volatiles (floral / woody) | +1 | A | B1 | scott2020 Table 1 | Step jumps of +7.1 to +7.2 ln units (~1,000×, derived) above 0.25–0.7 insects/leaf |
| LH-SHORT → Visible leaf damage (hopperburn) | +1 | A | B4 | scott2020 Fig 1 | Threshold switch: < 3 % leaf area until 0.6 insects/leaf, up to 11.6 % |
| LH-LONG → Free amino acids (total) | -1 | A | B6 | zhao2020 Results | −59 % (log2 −1.29) |
| LH-LONG → Theanine | -0.5~ | A | B6 | zhao2020 Results | Declined; share of the −59 % not reported separately. kanu2025 claim of an increase rejected (no data) |
| LH-LONG → Total catechins | +0.5~ | B | B5 | zhao2020 Fig 2 | Flavanols up after 3 weeks; opposite of short-term (see visible_damage) |
| LH-LONG → EGCG | +0.5~ | B | B5 | zhao2020 Fig 2 | Up after 3 weeks; size only in heatmap |
| LH-LONG → Caffeine | 0 | A | B6 | zhao2020 Table S3 | No significant change |
| LH-LONG → Bound aroma precursors (glycosides) | +0.5~ | B | B3 | zhao2020 Fig 2 | Up; size only in heatmap |
| LH-LONG → Jasmonic acid | 0 | B | B7 | zhao2020 Fig 3 | Slight rise, n.s. |
| LH-LONG → Salicylic acid | +0.5~ | B | B7 | zhao2020 Fig 3 | 'Prominently elevated'; size only in figure |
| LH-LONG → Glutathione | -1 | A | B6 | zhao2020 Results | Fell to about the detection limit |
| LH-LONG → Cuticular wax alkanes | +0.75 | A | B8 | zhao2020 Fig 5 | C29 alkanes +43.6 % (log2 0.52) |
| LH-LONG → Leaf thickness / toughness | +0.5? | C | T1 | scott2020 Introduction | Listed hopperburn symptom, not measured |
| LH-LONG → Yield | -0.5 | C | B9 | scott2020 & zhao2020 citing Fu 2014 / Qin 2015 | 15–50 % loss (log2 −0.23 to −1; midpoint used) |
| DAMAGE → Total polyphenols | -0.5~ | A | B5 | scott2020 Fig 4A | Sig. linear decline (p = 0.035) |
| DAMAGE → EGCG | -0.5~ | A | B5 | scott2020 Fig 5 | Sig. linear decline |
| DAMAGE → Theobromine | -0.5~ | A | B5 | scott2020 Fig 5 | Sig. linear decline |
| DAMAGE → Green-leaf volatiles (grassy) | +0.25 | A | B4 | scott2020 Table 2 | Explains 7.7 % of volatile variation (r ≈ 0.28), p = 0.076 |
| WOUND → α-farnesene | +0.5~ | B | B10 | wang2019 Fig 1C | Sig. (p ≤ 0.01) |
| WOUND → Jasmonic acid | +0.5~ | B | B10 | wang2019 Fig 5B | Sig.; size only in figure |
| WOUND → Salicylic acid | 0 | B | B7 | zhao2020 Fig 3 | Needle-pricking did not raise SA |
| NEROL → Jasmonic acid | +0.5~ | A | B11 | chen2020 Fig 7 | Burst peaking at 0.5 h; size only in figure |
| NEROL → Salicylic acid | 0 | A | B11 | chen2020 Fig 7e | No change |
| NEROL → Polyphenol oxidase activity | +0.75 | A | B11 | chen2020 Fig 8 | ×1.48 (log2 0.57) |
| NEROL → Callose | +0.75 | A | B11 | chen2020 Fig 8 | ×1.76 (log2 0.82) |
| NEROL → Lignin | +0.5 | A | B11 | chen2020 Fig 9 | ×1.37 (log2 0.45) |
| NEROL → Leafhopper pressure (population / feeding / survival) | -0.75 | A | B11 | chen2020 Fig 8 | Nymph survival 66 % (log2 −0.60); feeding −42.9 % (log2 −0.81) |
| NEROL → Anthracnose infection | -0.75 | A | B11 | chen2020 Fig 9d | Lesion area −43.1 % (log2 −0.81) |
| JA → α-farnesene | +0.5~ | B | B10 | wang2019 Fig 5C | Sig.; size only in figure |
| ABA → CsDREB17 expression | +0.5~ | B | F7 | liu2023 Fig 1J | Induced by 50 mg/l ABA; size only in figure |
| ABA → Bud break / active flushing (opposite of dormancy) | 0± | C | F6 | hao2017 Introduction vs tang2023 Fig 8 | Literature: ABA high in dormancy. tang2023: ABA higher in bud-break buds. The zeatin:ABA ratio is thought to matter |
| ZEATIN → Bud break / active flushing (opposite of dormancy) | +0.5~ | B | F6 | tang2023 Fig 8 | Sig. higher in bud-break buds |
| GA → Bud break / active flushing (opposite of dormancy) | +0.5? | C | F6 | tang2023 & hao2017 | Claimed (GA3 releases dormant buds) |
| DREB17 → Bud break / active flushing (opposite of dormancy) | -0.5 | A | F7 | liu2023 | QTL explains 16.4 % of flush timing (r ≈ 0.40); higher in late cultivars |
| FARNES → Salicylic acid | +0.5~ | B | B10 | wang2019 Fig 6 | In neighbouring undamaged leaves; size only in figure |
| DIENDIOL → Hotrienol (formed in processing) | +0.5? | C | B2 | scott2020 citing Kawakami 1995 & Cho 2007 | Conversion during processing, claimed |
| TEMP → CsDREB17 expression | -0.5~ | B | F7 | liu2023 Fig 1I | Low temperature induces; size only in figure |
| TEMP → Photosynthesis (net rate / capacity) | 0± | C | S6 | decosta2007 | Pn at 17 °C = 21 % of 28 °C, but another study: Pn 37 % higher at 20 °C than at 30 °C |
| TEMP → Bud break / active flushing (opposite of dormancy) | +0.5~ | C | F4 | hao2017; decosta2007 | Winter dormancy when minimum < 13 °C for ≥ 6 weeks |
| TEMP → Leafhopper pressure (population / feeding / survival) | +1 | C | B12 | kanu2025 Table 1 | Doubling time 8.7 d at 15 °C → 2.9 d at 30 °C (3×) |
| TEMP → Shoot growth (rate / weight) | +0.75 | C | F3 | decosta2007 citing Stephens & Carr 1993 | Shoot cycle 95 → 65 d for +5 °C (rate log2 0.55) |
| HEAT → Theanine | -0.5? | C | — | wu2025 §3.2.1 | Review claim (38 °C lowers GOGAT) |
| HEAT → Photosynthesis (net rate / capacity) | -1 | C | S6 | decosta2007 citing Hadfield 1975 | Falls rapidly above 37 °C; zero at 42 °C |
| HEAT → Leafhopper pressure (population / feeding / survival) | -1 | C | B12 | kanu2025 Table 1 | Doubling 2.9 d (30 °C) → 6.9 d (35 °C) (log2 −1.26) |
| HUMID → Leafhopper pressure (population / feeding / survival) | +0.5? | C | B12 | kanu2025 §5.2 | Review claim: fecundity peaks at 80–90 % RH |
| DROUGHT → Theanine | -0.5? | C | — | wu2025 §3.2.3 | Review claim |
| DROUGHT → Total catechins | -0.5? | C | — | wu2025 §3.2.3 | Review claim |
| DROUGHT → Flavonol glycosides | +0.5? | C | — | wu2025 §3.2.3 | Review claim (glycosylated flavonoids) |
| DROUGHT → Caffeine | -0.5? | C | — | wu2025 §3.2.3 | Review claim |
| DROUGHT → Terpene volatiles (floral / woody) | +0.5? | C | — | wu2025 §3.2.3 | Review claim (linalool, geraniol) |
| DROUGHT → Photosynthesis (net rate / capacity) | -1 | C | — | decosta2007 citing Anandacoomaraswamy 1996 | Pmax 9.3 → 0.7 (susceptible), 6.5 → 2.3 (tolerant) |
| DROUGHT → Bud break / active flushing (opposite of dormancy) | -0.5? | C | F4 | decosta2007 | Water stress accumulates dormant buds |
| DROUGHT → Shoot growth (rate / weight) | -1 | C | F3 | decosta2007 citing Stephens & Carr 1993 | 3-leaf shoot 130 → 15 mm (also unfertilised); cycle 75 → 180 d |
| RAIN → Bud break / active flushing (opposite of dormancy) | +0.5? | C | F4 | decosta2007 citing Fordham | Synchronised 'rush crop' |
| SHORT-DAY → Bud break / active flushing (opposite of dormancy) | -0.5~ | C | F4 | decosta2007; hao2017 | Threshold ≈ 11 h 15 min |
| SHORT-DAY → Shoot growth (rate / weight) | -0.5~ | C | F4 | decosta2007 | Growth depressed below ≈ 11 h |
| ALT → Free amino acids (total) | +0.5? | C | S12 | wu2025 §3.2.4 | Review claim |
| ALT → Total catechins | -0.5? | C | S12 | wu2025 §3.2.4 | Review claim |
| ALT → Caffeine | -0.5? | C | S12 | wu2025 §3.2.4 | Review claim |
| ALT → Terpene volatiles (floral / woody) | +0.75 | A | S12 | wang2022-dancong Table 1 | Linalool 422 → 701 µg/g (×1.66, log2 0.73), geraniol ×1.24; 110 m vs 730 m, oolong |
| ALT → Hotrienol (formed in processing) | +1 | A | S12 | wang2022-dancong Table 1 | Hotrienol 1,100 → 2,664 µg/g (×2.42, log2 1.28); 110 m vs 730 m |
| ALT → Shoot growth (rate / weight) | -0.5? | C | F3 | decosta2007 citing Squire 1993 | Slower extension, longer cycle |
| SUMMER → Total polyphenols | +0.5~ | A | F10 | zhang2020 Fig 2D | Highest in summer for most cultivars |
| SUMMER → Theanine | 0± | A | F10 | zhang2020 Table 5 vs wu2025 | Summer lower in 3 cultivars, higher in 2, n.s. in 4; review says spring peak |
| SUMMER → Total catechins | +0.5? | C | F10 | wu2025 §3.2.5 | Review claim ('summer bitterness') |
| SUMMER → Caffeine | +0.5~ | A | F10 | zhang2020 Fig 2C | Summer > spring > fall in all 9 cultivars |
| N-FERT → Total polyphenols | -0.5? | C | — | wu2025 §3.1.1 | Review claim (N deficiency raises polyphenols) |
| N-FERT → Theanine | +0.5? | C | — | wu2025 §4.2 | Review claim |
| N-FERT → Chlorophyll content | +0.5? | C | — | decosta2007 citing Krishnapillai 1986 | Claim (N with K) |
| N-FERT → Leafhopper pressure (population / feeding / survival) | +0.5? | C | B12 | kanu2025 §5.4 | Review claim |
| PRUNE → Total catechins | +0.5? | C | F12 | wu2025 §4.3 | Review claim |
| PRUNE → Caffeine | +0.5? | C | F12 | wu2025 §4.3 | Review claim |
| PRUNE → Leafhopper pressure (population / feeding / survival) | -0.5? | C | B12 | kanu2025 §5.4 | Review claim |
| PLUCK → Bud break / active flushing (opposite of dormancy) | +0.5? | C | F1 | decosta2007 | Removes apical dominance |
| PLK-INT → Shoot growth (rate / weight) | +1 | C | F1 | decosta2007 citing Tanton 1979 | 7 → 14 d doubles shoot biomass (log2 1.0) |
| INTERCROP → Free amino acids (total) | +1 | C | S12 | wu2025 §5 (ref 124) | +50–212 % |
| INTERCROP → Total catechins | +1 | C | S12 | wu2025 §5 (ref 124) | +92–242 %; soil N/P/K +41–230 % confounds |
| INTERCROP → Leaf / canopy temperature | -0.5 | C | S12 | wu2025 §5 (ref 124) | Canopy −5.5 °C (absolute change, judged moderate) |
| INTERCROP → Leafhopper pressure (population / feeding / survival) | -0.5? | C | B12 | wu2025 §4.1 | Review claim (more natural enemies) |
| FLUSH → Overwintering-leaf share of canopy photosynthesis | -1 | A | F8 | okano1996 Table 1 & Fig 5 | 100 % → ~10 % of canopy CO2 fixation; overwintering-leaf Pmax −44 % |
| LEAF-AGE → Theanine | -0.5~ | B | F9 | wang2022 Fig 1g; wu2025 §3.2.5 | 1st > 3rd leaf (figure); review: declines linearly |
| LEAF-AGE → Total catechins | -0.5? | C | F9 | wu2025 §3.2.5 | Review claim |
| LEAF-AGE → EGCG | -0.5~ | B | F9 | wang2022 Fig 1g | 1st > 3rd leaf; size only in figure |
| LEAF-AGE → Non-galloylated catechins (C / EC / EGC) | +0.5? | C | F9 | wu2025 §3.2.5 | Review claim |
| LEAF-AGE → Caffeine | -0.5~ | B | F9 | wang2022 Fig 1g | 1st > 3rd leaf; size only in figure |
| LEAF-AGE → Terpene volatiles (floral / woody) | -0.5? | C | F9 | wu2025 §3.2.5 | Review claim (monoterpenes) |
| LEAF-AGE → Green-leaf volatiles (grassy) | +0.5? | C | F9 | wu2025 §3.2.5 | Review claim (fatty-acid-derived volatiles) |
| LEAF-AGE → Lignin | +0.5~ | B | T3 | wang2022 Fig 6 | Lignin-building peroxidase 3rd > 1st leaf |
| LEAF-AGE → Photosynthesis (net rate / capacity) | +0.5~ | A | F8 | okano1996 Fig 3; decosta2007 | Rises from near zero in the unfolding leaf to mature level at plucking |
| CHL → Free amino acids (total) | -0.75? | C | S9 | fan2024 §3.1 | Across cultivars only (albino/yellow vs green); 'much higher' in low-chlorophyll leaves |
| CHL → Theanine | -0.75? | C | S9 | fan2024 §3.1 | Across cultivars only; not within a plant under shade |
| CHL → Total catechins | +0.5? | C | S9 | fan2024 §3.2 | Across cultivars only |
| PHOTOSYN → EGCG | +1 | B | S5 | xiang2025 Fig 3 | Surface model R² = 0.912 (r ≈ 0.95) |
| BUDBREAK → Soluble sugars in the bud | -0.5~ | B | F6 | tang2023 sugar figure | Glucose, sucrose, soluble sugars sig. lower at bud break |
| BUDBREAK → Shoot growth (rate / weight) | +0.25 | C | F1 | decosta2007 citing Wijeratne 1994 | Active shoot 10–18 % heavier than dormant (log2 0.19) |
| THICK → Leafhopper pressure (population / feeding / survival) | -0.5? | C | T2 | kanu2025 §6 | Review claim |
| FREE-AA → Leafhopper pressure (population / feeding / survival) | +0.5? | C | T2 | kanu2025 §6 | Review claim |
| POLYPHEN → Leafhopper pressure (population / feeding / survival) | -0.5? | C | T2 | kanu2025 §6 | Review claim |

---
36 causes × 37 effects, 121 filled cells. Generated by `scripts/build_matrix.py` from `nodes.csv` and `edges.csv`; edit those, not this file.
