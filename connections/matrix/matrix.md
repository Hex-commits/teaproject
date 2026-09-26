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
| CHILL | Chilling / cold acclimation (about 0–10 °C, no ice) | climate |
| HUMID | Relative humidity (higher) | climate |
| DROUGHT | Drought / water deficit | climate |
| RAIN | Rain after a dry spell | climate |
| MONSOON | Heavy / prolonged monsoon rain (season total, late retreat) | climate |
| SHORT-DAY | Short days (< ~11 h) | climate |
| ALT | Altitude (higher) | climate |
| SUN-HRS | Sunshine hours (more; less cloud) | climate |
| LEAF-WET | Leaf wetness duration (longer) | climate |
| SUMMER | Summer harvest (vs spring) | climate |
| SOIL-PH | Soil pH (higher; tea range ~3.3–6.5) | soil |
| SOIL-FERT | Soil fertility (organic matter, available N and P) | soil |
| MONOCROP | Years of continuous tea monoculture (soil sickness) | soil |
| N-FERT | Nitrogen fertilisation (more) | management |
| PRUNE | Pruning | management |
| PLUCK | Plucking (removing the shoot tip) | management |
| PLK-INT | Plucking interval (longer) | management |
| INTERCROP | Tree intercropping | management |
| LEGUME | Legume intercropping / green manure (soybean, vetch) | management |
| ORG-FERT | Organic instead of chemical fertiliser (long-term) | management |
| FROST-PROT | Frost protection (fans / wind machines) | management |
| FLUSH | New flush growing over older leaves | plant-state |
| LEAF-AGE | Leaf age (lower position on the shoot) | plant-state |
| CHL | Chlorophyll content | plant-state |
| PHOTOSYN | Photosynthesis (net rate / capacity) | plant-state |
| BUDBREAK | Bud break / active flushing (opposite of dormancy) | plant-state |
| THICK | Leaf thickness / toughness | plant-state |
| FROST | Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break) | plant-state |
| FREE-AA | Free amino acids (total) | taste |
| POLYPHEN | Total polyphenols | taste |
| CATECH | Total catechins | taste |
| ANTHO | Anthocyanins | taste |
| CAFF | Caffeine | taste |
| ANTHRAC | Anthracnose / brown blight infection (Colletotrichum; mature leaves) | pest |
| BLISTER | Blister blight infection (Exobasidium vexans; young shoot, field) | pest |
| LEAFSPOT | Small leaf spot infection (Didymella segeticola; young shoot, field) | pest |
| GREY-BLT | Grey blight infection (Pestalotiopsis-like fungi; wounded mature leaves) | pest |

## Matrix

Rows are effects, columns are causes. Blank = no link found in the sources read.

<div style="overflow-x:auto">

| Effect ↓ / Cause → | SHADE | HI-LIGHT | UV-B | LH-SHORT | LH-LONG | DAMAGE | WOUND | NEROL | JA | ABA | ZEATIN | GA | DREB17 | FARNES | DIENDIOL | TEMP | HEAT | CHILL | HUMID | DROUGHT | RAIN | MONSOON | SHORT-DAY | ALT | SUN-HRS | LEAF-WET | SUMMER | SOIL-PH | SOIL-FERT | MONOCROP | N-FERT | PRUNE | PLUCK | PLK-INT | INTERCROP | LEGUME | ORG-FERT | FROST-PROT | FLUSH | LEAF-AGE | CHL | PHOTOSYN | BUDBREAK | THICK | FROST | FREE-AA | POLYPHEN | CATECH | ANTHO | CAFF | ANTHRAC | BLISTER | LEAFSPOT | GREY-BLT |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **Free amino acids (total)** | +0.5~ |  |  |  | -1 |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  | -0.5~ |  |  |  | +0.5? |  |  |  | +0.5~ | +0.5 | -0.5~ |  |  |  |  | +1 | +0.5 | +0.5~ |  |  |  | -0.75? |  |  |  | -0.75? |  |  |  |  |  |  | -0.5 | -0.75 |  |
| **Total polyphenols** | -0.5~ |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  | 0± | +0.5~ |  |  |  |  |  | +0.5~ |  |  | -0.5~ | -0.5? |  |  |  |  | -0.25 |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |
| **Theanine** | +0.5~ |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  | -0.5? | -0.75 | 0± |  | -0.5 |  |  |  | 0 |  |  | 0± |  |  | -0.5~ | +0.5? |  |  |  |  |  |  |  |  | -0.5~ | -0.75? |  |  |  |  |  |  |  |  |  |  | -0.5 | -1 |  |
| **Total catechins** | -0.5~ | -0.25 | +0.5~ |  | +0.5~ |  |  |  |  |  |  |  |  |  |  | 0± |  | -0.5? |  | 0± | -0.75 |  |  | 0± |  |  | +0.5? | 0± |  |  |  | +0.5? |  |  | +1 |  |  |  |  | -0.5? | +0.5? |  |  |  |  |  |  |  |  |  |  | -0.5 | -0.25 |  |
| **EGCG** | -0.5~ | -0.25 | +0.5~ |  | +0.5~ | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  | 0± |  |  |  | +0.25 |  |  |  |  | -0.5 |  |  |  |  |  |  |  |  |  |  | -0.5~ |  | +1 |  |  |  |  |  |  |  |  | -0.75 | -0.75 | -0.5~ | +1 |
| **Non-galloylated catechins (C / EC / EGC)** |  | -0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5 |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  | +0.5 | +0.75 |  |
| **Flavonol glycosides** | -0.5~ |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  | -1 |
| **Anthocyanins** |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +1 |  |  |  |
| **Caffeine** | +0.5~ |  |  |  | 0 |  |  |  |  |  |  |  |  |  |  | 0± |  |  |  | 0± | 0± |  |  | -0.5? |  |  | +0.5~ | 0± |  |  |  | +0.5? |  |  |  | -0.5 | -0.5~ |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  | 0± | -0.5 | -0.5~ | +1 |
| **Soluble sugars in the plucked shoot** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.75 | +0.5 |  |
| **Theobromine** |  |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5~ |  |  |  |
| **α-farnesene** |  |  |  | +1 |  |  | +0.5~ |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Diendiol I** |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Terpene volatiles (floral / woody)** |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  | 0± |  | 0± |  |  |  | +0.75 |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  |  |  |  |  |  |  |  |  |  |  | -0.75 |  |
| **Hotrienol (formed in processing)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Green-leaf volatiles (grassy)** |  |  |  |  |  | +0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  | -1 |  |  |
| **Bound aroma precursors (glycosides)** | +0.5~ |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Total volatiles (overall aroma load)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.75 | -1 |  |
| **Jasmonic acid** |  |  |  |  | 0 |  | +0.5~ | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +1 | +0.5? |  |  |
| **CsDREB17 expression** |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Salicylic acid** |  |  |  |  | +0.5~ |  | 0 | 0 |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  | +0.5? |
| **Glutathione** |  |  |  |  | -1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Polyphenol oxidase activity** |  |  |  |  |  |  |  | +0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Callose** |  |  |  |  |  |  |  | +0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |
| **Lignin** |  |  |  |  |  |  |  | +0.5 |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Cuticular wax alkanes** |  |  |  |  | +0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Chlorophyll a/b ratio** | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Leaf / canopy temperature** | -0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Overwintering-leaf share of canopy photosynthesis** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Chlorophyll content** | +0.5~ | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5 |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Photosynthesis (net rate / capacity)** | +0.5~ | -1 |  |  |  |  |  |  |  |  |  |  |  |  |  | 0± | -1 |  |  | -1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Bud break / active flushing (opposite of dormancy)** |  |  |  |  |  |  |  |  |  | 0± | +0.5~ | +0.5? | -0.5 |  |  | +0.5~ |  |  |  | -0.5? | +0.5? |  | -0.5~ |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  |  |  |  |  |  |  |  |
| **Leaf thickness / toughness** |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0± |  | -0.75 |  |  |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |
| **Visible leaf damage (hopperburn)** |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Leafhopper pressure (population / feeding / survival)** | -0.5? |  |  |  |  |  |  | -0.75 |  |  |  |  |  |  |  | +1 | -1 |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  | +0.5? | -0.5? |  |  | -0.5? |  |  |  |  |  |  |  |  | -0.5? |  | +0.5? | -0.5? |  |  |  |  |  |  |  |
| **Anthracnose / brown blight infection (Colletotrichum; mature leaves)** |  |  |  |  |  |  |  | -0.75 |  |  |  |  |  |  |  | +0.5~ | -1~ |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5~ | -0.5~ | -0.5~ |  |  |  |  |
| **Blister blight infection (Exobasidium vexans; young shoot, field)** |  |  | -0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  | -1 |  | +1 |  |  |  |  | +0.5? | -1 | +1 |  |  |  |  |  | +0.5? | -0.5? |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Soluble sugars in the bud** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |
| **Shoot growth (rate / weight)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.75 |  |  |  | -1 | +0.75 |  | -0.5~ | -0.5? |  |  |  | 0± |  | -0.5~ |  |  |  | +1 |  |  |  |  |  |  |  |  | +0.25 |  |  |  |  |  |  |  |  |  |  |  |
| **Yield** |  |  |  |  | -0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5 |  | -0.25 |  | -0.5? | +0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.75 |  |  |  |  |  | -0.75 | -0.75 |  |  |
| **Soil pH (higher; tea range ~3.3–6.5)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -1 |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Soil fertility (organic matter, available N and P)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  | +0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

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
| UV-B → EGCG | +0.5~ | B | TE6 | liu2018-uv Results | Supplemental UV-B raised EGCG in leaves; UVR8 pathway; size in figure |
| UV-B → Flavonol glycosides | +0.5~ | B | S10 | liu2018-uv Results (UV-B cabinet); wu2025 §3.2.2 | Supplemental UV-B raised flavonols (kaempferol glycosides) in leaves; shading (UV-B cut) lowered them; size in figure |
| UV-B → Anthocyanins | +0.5? | C | S10 | wu2025 §3.2.2 | Review claim |
| UV-B → Blister blight infection (Exobasidium vexans; young shoot, field) | -0.5? | C | FG6 | chaliha2021 §1.4.1 | Review: removing UV-B increased blister numbers; full sunlight reduced sporulating blisters |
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
| NEROL → Anthracnose / brown blight infection (Colletotrichum; mature leaves) | -0.75 | A | B11 | chen2020 Fig 9d | Lesion area −43.1 % (log2 −0.81) |
| JA → α-farnesene | +0.5~ | B | B10 | wang2019 Fig 5C | Sig.; size only in figure |
| ABA → CsDREB17 expression | +0.5~ | B | F7 | liu2023 Fig 1J | Induced by 50 mg/l ABA; size only in figure |
| ABA → Bud break / active flushing (opposite of dormancy) | 0± | C | F6 | hao2017 Introduction vs tang2023 Fig 8 | Literature: ABA high in dormancy. tang2023: ABA higher in bud-break buds. The zeatin:ABA ratio is thought to matter |
| ZEATIN → Bud break / active flushing (opposite of dormancy) | +0.5~ | B | F6 | tang2023 Fig 8 | Sig. higher in bud-break buds |
| GA → Bud break / active flushing (opposite of dormancy) | +0.5? | C | F6 | tang2023 & hao2017 | Claimed (GA3 releases dormant buds) |
| DREB17 → Bud break / active flushing (opposite of dormancy) | -0.5 | A | F7 | liu2023 | QTL explains 16.4 % of flush timing (r ≈ 0.40); higher in late cultivars |
| FARNES → Salicylic acid | +0.5~ | B | B10 | wang2019 Fig 6 | In neighbouring undamaged leaves; size only in figure |
| DIENDIOL → Hotrienol (formed in processing) | +0.5? | C | B2 | scott2020 citing Kawakami 1995 & Cho 2007 | Conversion during processing, claimed |
| TEMP → Theanine | -0.5? | C | HT1 | liu2022-env §3.3; li2018-ht Introduction | Review: 30/27 °C lowers theanine; spring tea highest, declines as it warms |
| TEMP → Total catechins | 0± | C | HT3 | liu2022-env §3.3 vs ahmed2019 §Temperature | Review: 30/27 °C raises catechins and polyphenols vs 3 of 4 studies: warmer → fewer catechins |
| TEMP → Caffeine | 0± | C | HT3 | liu2022-env §3.3 vs ahmed2019 §Temperature | Review: 30/27 °C raises caffeine vs Lee 2010: warm-grown green tea lower caffeine |
| TEMP → CsDREB17 expression | -0.5~ | B | F7 | liu2023 Fig 1I | Low temperature induces; size only in figure |
| TEMP → Photosynthesis (net rate / capacity) | 0± | C | S6 | decosta2007 | Pn at 17 °C = 21 % of 28 °C, but another study: Pn 37 % higher at 20 °C than at 30 °C |
| TEMP → Bud break / active flushing (opposite of dormancy) | +0.5~ | C | F4 | hao2017; decosta2007 | Winter dormancy when minimum < 13 °C for ≥ 6 weeks |
| TEMP → Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break) | 0± | A | FR1 | wang2021b Fig 3 vs kimura2021 Fig 7–9 | China: frost days −2.7 d per decade (p < 0.05). Japan: budburst advanced 0.33 d/yr, frost risk rose in hill gardens (50–300 m) |
| TEMP → Leafhopper pressure (population / feeding / survival) | +1 | C | B12 | kanu2025 Table 1 | Doubling time 8.7 d at 15 °C → 2.9 d at 30 °C (3×) |
| TEMP → Anthracnose / brown blight infection (Colletotrichum; mature leaves) | +0.5~ | B | FG9 | lu2018 Fig 4A/B | In vitro growth of C. camelliae rises from 15 °C to its 25 °C optimum (C. fructicola 25–30 °C); not disease in the field |
| TEMP → Shoot growth (rate / weight) | +0.75 | C | F3 | decosta2007 citing Stephens & Carr 1993 | Shoot cycle 95 → 65 d for +5 °C (rate log2 0.55) |
| HEAT → Theanine | -0.75 | A | HT1 | li2018-ht Fig 2 & 4 | 35 °C for 5 d: −36.2 % (log2 −0.65); −8 % after 1 d, −32 % by day 4; GS / GOGAT activity −44 % / −57 % |
| HEAT → Chlorophyll content | -0.5 | A | HT2 | seth2021 Fig 2D–F | 38 °C for 24 h: −33.7 % in the sensitive cultivar (log2 −0.59), −11.0 % in the tolerant one |
| HEAT → Photosynthesis (net rate / capacity) | -1 | C | S6 | decosta2007 citing Hadfield 1975 | Falls rapidly above 37 °C; zero at 42 °C |
| HEAT → Leafhopper pressure (population / feeding / survival) | -1 | C | B12 | kanu2025 Table 1 | Doubling 2.9 d (30 °C) → 6.9 d (35 °C) (log2 −1.26) |
| HEAT → Anthracnose / brown blight infection (Colletotrichum; mature leaves) | -1~ | B | FG9 | lu2018 Fig 4A/B | In vitro growth of C. camelliae arrested above 35 °C; C. fructicola arrested at 40 °C |
| HEAT → Blister blight infection (Exobasidium vexans; young shoot, field) | -1 | C | FG6 | sen2020 §6 | 32 °C lethal to basidiospores; sporulation stops at 35 °C. han2024: disease disappears in hot, dry August |
| CHILL → Free amino acids (total) | +0.5~ | B | FR5 | cheng2023 Fig 2D; liu2022-env §3.3 | Several amino acids ≥ 2× in the cold-tolerant cultivar only (arginine ×11.9 vs the sensitive one); review: total amino acids rise |
| CHILL → Theanine | 0± | C | FR5 | liu2022-env §3.3 & §4.2; zheng2016 Fig 7B | Theanine-pathway genes (GS, GOGAT) down under cold vs review claim that cold pre-treatment enhances umami |
| CHILL → Total catechins | -0.5? | C | FR5 | liu2022-env §3.3; zheng2016 Fig 7A | Review + genes: LAR down, catechins and total polyphenols lower |
| CHILL → Flavonol glycosides | +0.5? | C | FR5 | liu2022-env §3.3 | Review: glycosylation of quercetin and kaempferol up (UGT78A15 etc.) |
| CHILL → Anthocyanins | +0.5? | C | FR5 | liu2022-env §3.3; zheng2016 Fig 7A | Review + genes (DFR, LDOX, UFGT up): shoots turn purple |
| CHILL → Soluble sugars in the plucked shoot | +1 | B | FR5 | cheng2023 §2.2; liu2022-env §3.3 | Sucrose, trehalose, raffinose among metabolites up ≥ 2× (|FC| ≥ 2) after 14 d at 10/4 → 4/0 °C; review: starch broken down to sugars |
| CHILL → Terpene volatiles (floral / woody) | 0± | C | FR5 | zheng2016 §Results vs cheng2023 Introduction | Terpene-synthase genes up under cold (zheng2016) vs claim that leaf aroma compounds fall at low temperature (cheng2023 citing ref 8) |
| CHILL → Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break) | -0.75 | A | FR4 | cheng2023 Fig 1B/C | After 14 d acclimation, Fv/Fm after a −4 °C night +68.7 % in the tolerant cultivar (log2 0.76); electrolyte leakage ~50 % in unacclimated leaves, lower after acclimation |
| HUMID → Leafhopper pressure (population / feeding / survival) | +0.5? | C | B12 | kanu2025 §5.2 | Review claim: fecundity peaks at 80–90 % RH |
| HUMID → Anthracnose / brown blight infection (Colletotrichum; mature leaves) | +0.5? | C | FG9 | jeyaraj2023 Introduction; lu2018 Introduction | Review: spreads quickly in warm, humid weather; worse in southern China |
| HUMID → Blister blight infection (Exobasidium vexans; young shoot, field) | +1 | C | FG6 | sen2020 §6 citing Huysmans 1952 & de Weille 1959 | Spores need RH > 80 %; RH > 83 % for 10–14 days gives a moderate attack, 20–24 days a serious one (absolute threshold, judged strong) |
| DROUGHT → Free amino acids (total) | -0.5~ | A | DR2 | wang2016-dr Fig 2 | Sig. decrease; glutamate −8.6 %, proline +31 % (Table 2) |
| DROUGHT → Total polyphenols | 0± | A | DR1 | wang2016-dr Fig 2 vs gu2020 Fig 1; ahmed2019 | Severe PEG drought ↓; 96 h without water ↑; review 7 of 10 studies ↑ |
| DROUGHT → Theanine | -0.5 | A | DR2 | wang2016-dr Table 2; liu2022-env §3.2 | 30.2 → 24.0 mg/g in 5 d, −20.5 % (log2 −0.33). Review: mild drought ↑, moderate/severe ↓ |
| DROUGHT → Total catechins | 0± | A | DR1 | wang2016-dr Table 1 vs ahmed2014a Fig 3; ahmed2019 §Water stress | Severe PEG drought 5 d: 7 catechins −29.6 % (derived, log2 −0.51). Field spring drought: catechins up to 2× the monsoon crop. Review: 7 of 10 studies phenolics ↑; short drought ↑, extended ↓ |
| DROUGHT → EGCG | 0± | A | DR1 | wang2016-dr Table 1 vs ahmed2014a Fig 3; ahmed2014b Fig 4 | PEG 5 d: 59.8 → 36.5 mg/g, −39 % (−68 % at 2 d). Greenhouse water level: no effect. Field drought: higher than monsoon |
| DROUGHT → Flavonol glycosides | +0.5~ | A | DR3 | wang2016-dr Fig 2; gu2020 Fig 1; liu2022-env §3.2 | Total flavonoids sig. ↑ (FLS, FNS genes up); glycosylflavonoids ↑; sizes in figures |
| DROUGHT → Caffeine | 0± | A | DR1 | wang2016-dr Table 1; ahmed2014b Fig 3 vs ahmed2014a Fig 4; liu2022-env §3.2 | PEG drought −32 % (log2 −0.56); greenhouse low water lowest methylxanthines. Field: spring drought higher than monsoon. Review: mild ↑, severe ↓ |
| DROUGHT → Terpene volatiles (floral / woody) | 0± | C | DR4 | wu2025 §3.2.3 vs liu2022-env §3.2 | Review claims linalool/geraniol ↑ vs terpene synthases down and volatile terpenes ↓; Cao 2007 (via ahmed2019): most aroma compounds at 54 % field capacity |
| DROUGHT → Green-leaf volatiles (grassy) | +0.5? | C | DR4 | liu2022-env §3.2 | Review: LOX, HPL, ADH up; green-leaf and benzenoid volatiles ↑ |
| DROUGHT → Lignin | +0.5~ | B | DR3 | gu2020 Fig 1 | Lignin content ↑ after 96 h without water; size in figure |
| DROUGHT → Chlorophyll content | -0.5~ | A | DR2 | wang2016-dr Fig 1C | Decreased rapidly at 2 and 5 d; size in figure |
| DROUGHT → Photosynthesis (net rate / capacity) | -1 | C | — | decosta2007 citing Anandacoomaraswamy 1996 | Pmax 9.3 → 0.7 (susceptible), 6.5 → 2.3 (tolerant) |
| DROUGHT → Bud break / active flushing (opposite of dormancy) | -0.5? | C | F4 | decosta2007 | Water stress accumulates dormant buds |
| DROUGHT → Shoot growth (rate / weight) | -1 | C | F3 | decosta2007 citing Stephens & Carr 1993 | 3-leaf shoot 130 → 15 mm (also unfertilised); cycle 75 → 180 d |
| DROUGHT → Yield | -0.5 | C | DR5 | gu2020 Introduction | Drought cuts tea production 14–33 % and raises plant mortality 6–19 % (log2 −0.22 to −0.58) |
| RAIN → Total polyphenols | +0.5~ | A | DR6 | ahmed2014a Fig 5 | Total phenolics (Folin) and antioxidant activity ↑ while individual catechins ↓ |
| RAIN → Total catechins | -0.75 | A | DR6 | ahmed2014a Fig 3 & Discussion | Monsoon crop vs spring-drought crop: individual catechins up to 50 % lower (Yunnan, 1,800 m); ahmed2014b: more water lowered ECG, EGCG n.s. |
| RAIN → Caffeine | 0± | A | DR6 | ahmed2014a Fig 4 vs ahmed2014b Fig 3 | Field: methylxanthines up to 50 % lower after monsoon onset. Greenhouse: more water raised methylxanthines |
| RAIN → Bud break / active flushing (opposite of dormancy) | +0.5? | C | F4 | decosta2007 citing Fordham | Synchronised 'rush crop' |
| RAIN → Shoot growth (rate / weight) | +0.75 | A | DR6 | ahmed2014a Fig 2; ahmed2014b Fig 1 | Leaf length and weight up to +50 % (log2 0.58); greenhouse high water more new leaves |
| MONSOON → Yield | -0.25 | A | DR7 | boehm2016 Abstract | China 1980–2011: +1 % daily monsoon rain → −0.18 to −0.26 % yield; +1 % later retreat → −0.48 to −0.54 % (elasticities, judged weak per unit) |
| SHORT-DAY → Bud break / active flushing (opposite of dormancy) | -0.5~ | C | F4 | decosta2007; hao2017 | Threshold ≈ 11 h 15 min |
| SHORT-DAY → Shoot growth (rate / weight) | -0.5~ | C | F4 | decosta2007 | Growth depressed below ≈ 11 h |
| ALT → Free amino acids (total) | +0.5? | C | S12 | wu2025 §3.2.4 | Review claim |
| ALT → Theanine | 0 | A | TE3 | su2019 Table 1 | 1.00 vs 1.05 % (−4 %); minor amino acids (Val, Leu, Ile, Phe) lower at higher sites |
| ALT → Total catechins | 0± | A | TE3 | su2019 Table 1 vs wu2025 §3.2.4; ahmed2019 §Temperature | Lu an higher inner-mountain tea: 5 catechins +11 % (derived, 14.7 vs 13.2 %); Wei 2011 (via ahmed2019) more catechins at elevation; wu2025 review claims fewer |
| ALT → EGCG | +0.25 | A | TE3 | su2019 Table 1 | Inner (higher) vs outer mountain Lu an guapian: 9.28 vs 7.93 %, +17 % (log2 0.23) |
| ALT → Caffeine | -0.5? | C | S12 | wu2025 §3.2.4 | Review claim |
| ALT → Terpene volatiles (floral / woody) | +0.75 | A | S12 | wang2022-dancong Table 1 | Linalool 422 → 701 µg/g (×1.66, log2 0.73), geraniol ×1.24; 110 m vs 730 m, oolong |
| ALT → Hotrienol (formed in processing) | +1 | A | S12 | wang2022-dancong Table 1 | Hotrienol 1,100 → 2,664 µg/g (×2.42, log2 1.28); 110 m vs 730 m |
| ALT → Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break) | +1 | A | FR1 | wang2021b Fig 11 | Median spring-frost frequency rises from the lowest (< 100 m) to 68.4 % at 1,600 m (2003–2020) |
| ALT → Blister blight infection (Exobasidium vexans; young shoot, field) | +0.5? | C | FG6 | han2024 Results; chen2026-bb Introduction | Observed mainly above 1,000 m in Sichuan; worst outbreaks in high-elevation gardens of Guizhou, Sichuan, Yunnan |
| ALT → Shoot growth (rate / weight) | -0.5? | C | F3 | decosta2007 citing Squire 1993 | Slower extension, longer cycle |
| ALT → Yield | -0.5? | C | TE3 | hajiboland2017 §Requirements citing Carr & Stephens 1992 | Lower-elevation tea out-yields higher-elevation tea under good management |
| SUN-HRS → Blister blight infection (Exobasidium vexans; young shoot, field) | -1 | C | FG6 | sen2020 §6 & han2024 citing Visser 1961 | 3.5 h of sunshine per day over 5 days is enough to keep the disease at a satisfactory level (absolute threshold, judged strong) |
| SUN-HRS → Yield | +0.5 | A | DR7 | boehm2016 Abstract | −1 % solar radiation in the previous season → −0.55 to −0.86 % yield (elasticity, judged moderate) |
| LEAF-WET → Blister blight infection (Exobasidium vexans; young shoot, field) | +1 | C | FG6 | chaliha2021 §1.3; han2024 citing Visser 1961 & Baby 2002 | 11 h of leaf wetness is critical, maximum infection at 13 h (absolute threshold, judged strong) |
| SUMMER → Total polyphenols | +0.5~ | A | F10 | zhang2020 Fig 2D | Highest in summer for most cultivars |
| SUMMER → Theanine | 0± | A | F10 | zhang2020 Table 5 vs wu2025 | Summer lower in 3 cultivars, higher in 2, n.s. in 4; review says spring peak |
| SUMMER → Total catechins | +0.5? | C | F10 | wu2025 §3.2.5 | Review claim ('summer bitterness') |
| SUMMER → Caffeine | +0.5~ | A | F10 | zhang2020 Fig 2C | Summer > spring > fall in all 9 cultivars |
| SOIL-PH → Free amino acids (total) | +0.5~ | B | TE1 | zhang2025 Fig 4F | Pot trial, 5 Shizuoka tea soils pH 3.4–5.6: free amino acids highest in the pH 5.6 soil; cited Jia 2024: theanine rises with soil pH 3.3 → 5.3 |
| SOIL-PH → Total catechins | 0± | B | TE1 | zhang2025 Fig 4D & Discussion | 2nd harvest: catechins higher in the acid soils (pH 3.4–4.2); 1st harvest n.s. Cited Jia 2024: polyphenols rise with soil pH |
| SOIL-PH → Caffeine | 0± | B | TE1 | zhang2025 Fig 4E | 1st harvest: lower in acid soils; 2nd harvest: highest in the most acid soil |
| SOIL-PH → Terpene volatiles (floral / woody) | +0.5? | C | TE1 | zhang2025 Discussion citing Wang 2023 | Aroma characteristics decline as soil pH falls (claim) |
| SOIL-PH → Shoot growth (rate / weight) | 0± | C | TE1 | hajiboland2017 §Requirements; zhang2025 Fig 4B; ye2023 | ∩: optimum pH 4.5–5.6; pH 3.3 unsuitable; near-neutral soil (pH 6.4) gave the least new-leaf dry weight |
| SOIL-PH → Soil fertility (organic matter, available N and P) | +0.5~ | A | TE1 | ye2023 Fig 1; hajiboland2017 §Soil pH | Rhizosphere pH 3.29 → 4.74 → 5.32: organic matter, CEC, microbial biomass C and N, bacteria rise; nutrient availability rises with pH (P best at 5.5–7) |
| SOIL-FERT → Free amino acids (total) | +0.5 | A | TE2 | yang2022 Table S9 | Soil TN, TP, AN, AP vs leaf free amino acids r = 0.36–0.62 (Yunnan, 10 gardens) |
| SOIL-FERT → EGCG | -0.5 | A | TE2 | yang2022 Table S9 | Soil TN / AN / AP vs EGCG r = −0.45 to −0.61 |
| SOIL-FERT → Non-galloylated catechins (C / EC / EGC) | +0.5 | A | TE2 | yang2022 Table S9 & Table 1 | N and P positively correlated with EGC (r in the 0.36–0.62 range); fertile ancient gardens EGC ×1.67 |
| MONOCROP → Free amino acids (total) | -0.5~ | A | TE4 | arafat2020 Fig 2 | Plants on 15- and 30-year garden soils: total amino acids sig. lower than on 2-year soil; size in figure |
| MONOCROP → Total polyphenols | -0.5~ | A | TE4 | arafat2020 Fig 2C | Sig. lower in old-garden soils |
| MONOCROP → Theanine | -0.5~ | A | TE4 | arafat2020 Fig 2B | Sig. lower in old-garden soils |
| MONOCROP → Shoot growth (rate / weight) | -0.5~ | A | TE4 | arafat2020 Fig 1, Fig 3A, Table S1 | Weak growth, chlorosis; shorter sprouts, lower 100-bud weight; Pn and chlorophyll lower |
| MONOCROP → Soil pH (higher; tea range ~3.3–6.5) | -1 | C | TE4 | hajiboland2017 citing Wang 2010 | Soil pH −1.37, −1.62, −1.85 units after 13, 34, 54 years of tea vs unused land; 4.4 kmol H+/ha/yr in years 0–13 (absolute, judged strong) |
| N-FERT → Total polyphenols | -0.5? | C | — | wu2025 §3.1.1 | Review claim (N deficiency raises polyphenols) |
| N-FERT → Theanine | +0.5? | C | — | wu2025 §4.2 | Review claim |
| N-FERT → Chlorophyll content | +0.5? | C | — | decosta2007 citing Krishnapillai 1986 | Claim (N with K) |
| N-FERT → Leafhopper pressure (population / feeding / survival) | +0.5? | C | B12 | kanu2025 §5.4 | Review claim |
| PRUNE → Total catechins | +0.5? | C | F12 | wu2025 §4.3 | Review claim |
| PRUNE → Caffeine | +0.5? | C | F12 | wu2025 §4.3 | Review claim |
| PRUNE → Leafhopper pressure (population / feeding / survival) | -0.5? | C | B12 | kanu2025 §5.4 | Review claim |
| PRUNE → Blister blight infection (Exobasidium vexans; young shoot, field) | +0.5? | C | FG7 | chaliha2021 §1.3 | Review: severe incidence after pruning, from the flush of tender shoots |
| PLUCK → Bud break / active flushing (opposite of dormancy) | +0.5? | C | F1 | decosta2007 | Removes apical dominance |
| PLUCK → Blister blight infection (Exobasidium vexans; young shoot, field) | -0.5? | C | FG7 | sen2020 §7.1; chaliha2021 §1.4.1 | Review: hard plucking removes the tender tissue the fungus needs |
| PLK-INT → Shoot growth (rate / weight) | +1 | C | F1 | decosta2007 citing Tanton 1979 | 7 → 14 d doubles shoot biomass (log2 1.0) |
| INTERCROP → Free amino acids (total) | +1 | C | S12 | wu2025 §5 (ref 124) | +50–212 % |
| INTERCROP → Total catechins | +1 | C | S12 | wu2025 §5 (ref 124) | +92–242 %; soil N/P/K +41–230 % confounds |
| INTERCROP → Leaf / canopy temperature | -0.5 | C | S12 | wu2025 §5 (ref 124) | Canopy −5.5 °C (absolute change, judged moderate) |
| INTERCROP → Leafhopper pressure (population / feeding / survival) | -0.5? | C | B12 | wu2025 §4.1 | Review claim (more natural enemies) |
| INTERCROP → Blister blight infection (Exobasidium vexans; young shoot, field) | +0.5? | C | FG7 | sen2020 §7.1; chaliha2021 §1.3 | Review: shade trees are lopped at monsoon onset to let sun in and cut incidence. tibpromma2021 claims shade trees mitigate pests and diseases in general |
| LEGUME → Free amino acids (total) | +0.5 | A | TE5 | huang2022 Fig 2f | Soybean intercrop (period II): +20.7 % (log2 0.27); highest with vetch + Bacillus BM1 inoculation |
| LEGUME → Total polyphenols | -0.25 | A | TE5 | huang2022 Fig 2d | −11.6 % (log2 −0.18) |
| LEGUME → Caffeine | -0.5 | A | TE5 | huang2022 Fig 2e | −23.8 % (log2 −0.39) |
| LEGUME → Soil fertility (organic matter, available N and P) | +0.75 | A | TE5 | huang2022 Fig 2b/c | SOM +63.9 % (log2 0.71), total N +43.1 % (log2 0.52) |
| ORG-FERT → Free amino acids (total) | +0.5~ | A | TE5 | lin2019 Fig 1 | Long-term organic vs chemical fertiliser: amino acids sig. higher (Fujian white-tea garden) |
| ORG-FERT → Caffeine | -0.5~ | A | TE5 | lin2019 Fig 1 | Chemical fertiliser gave sig. more caffeine; polyphenols n.s. |
| ORG-FERT → Soil pH (higher; tea range ~3.3–6.5) | +0.5~ | A | TE5 | lin2019 Table 2 | Soil pH sig. higher under organic fertiliser; soil Cd, Pb, Cu and leaf Cd, Pb, As lower |
| FROST-PROT → Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break) | -0.5? | C | FR6 | xu2021 Discussion; kimura2021 §2.2 | Wind breaks the night-time inversion of radiation frost; fans are run below 3 °C |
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
| BUDBREAK → Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break) | +0.5? | C | FR1 | xu2021 Introduction; kimura2021 §1 | Buds lose cold hardiness after sprouting; frost risk index is weighted by % budburst |
| BUDBREAK → Soluble sugars in the bud | -0.5~ | B | F6 | tang2023 sugar figure | Glucose, sucrose, soluble sugars sig. lower at bud break |
| BUDBREAK → Shoot growth (rate / weight) | +0.25 | C | F1 | decosta2007 citing Wijeratne 1994 | Active shoot 10–18 % heavier than dormant (log2 0.19) |
| THICK → Leafhopper pressure (population / feeding / survival) | -0.5? | C | T2 | kanu2025 §6 | Review claim |
| FROST → Free amino acids (total) | -0.75? | C | FR2 | liu2022-env §3.3 citing li2018 | −5 °C: total amino acids 'decreased to as low as 39.5 %' (wording unclear whether of control); phenol : amino-acid ratio +86.3 % |
| FROST → Total polyphenols | +0.5? | C | FR2 | liu2022-env §3.3 citing li2018 | −5 °C freezing raised total polyphenols |
| FROST → Bud break / active flushing (opposite of dormancy) | -0.5? | C | FR3 | xu2021 Introduction | Frost stops bud germination, kills buds and delays the spring picking |
| FROST → Yield | -0.75 | A | FR3 | xu2021 Table 3 | County frost grade vs meteorological spring-tea yield r = −0.79 (Zhejiang) |
| FREE-AA → Leafhopper pressure (population / feeding / survival) | +0.5? | C | T2 | kanu2025 §6 | Review claim |
| POLYPHEN → Leafhopper pressure (population / feeding / survival) | -0.5? | C | T2 | kanu2025 §6 | Review claim |
| CATECH → Anthracnose / brown blight infection (Colletotrichum; mature leaves) | -0.5~ | B | FG11 | lu2018 Fig 3A | In vitro: catechins inhibit mycelial growth dose-dependently (100 % at 16 mg/ml); not tested in the leaf |
| ANTHO → Anthracnose / brown blight infection (Colletotrichum; mature leaves) | -0.5~ | A | FG11 | li2023 Fig 3c-e & Fig 5d/e | Pink-ring leaves carry less mycelium; overexpressing ANS/UGT/MYB113 shrinks lesions; anthocyanin-rich Zijuan more resistant; sizes in figures |
| CAFF → Anthracnose / brown blight infection (Colletotrichum; mature leaves) | -0.5~ | B | FG11 | lu2018 Fig 3B | In vitro: caffeine inhibits mycelial growth from 0.06 mg/ml; not tested in the leaf |
| ANTHRAC → EGCG | -0.75 | A | FG9 | li2023 Results; liu2023-cc Fig 6 | EGCG at 70 % of control in infected leaves (log2 −0.51); liu2023-cc: sig. lower in LJ43. wang2016 (via jeyaraj2023) found a rise in resistant young tissue with C. fructicola |
| ANTHRAC → Flavonol glycosides | +0.5~ | B | FG9 | li2023 Fig 3b | Higher inside and outside the pink ring than in uninfected leaves; size only in figure |
| ANTHRAC → Anthocyanins | +1 | A | FG9 | li2023 Fig 5a & Fig 3b | Cyanidin-3-O-galactoside ×29.9 from 3 to 6 dpi; ×122 in the pink ring vs the rest of the leaf |
| ANTHRAC → Caffeine | 0± | B | FG9 | li2023 Fig S10 vs jeyaraj2023 citing wang2016 | li2023: no induced increase (C. camelliae). wang2016: rise in resistant young tissue (C. fructicola) |
| ANTHRAC → Theobromine | -0.5~ | B | FG9 | li2023 Fig S10 | Peak area reduced; size only in figure |
| ANTHRAC → Jasmonic acid | +1 | A | FG9 | liu2023-cc Fig 6e; lu2020 Fig 7A | ×10.9 in susceptible LJ43 at 24 h (log2 3.4); lu2020: sig. rise at 72 h |
| ANTHRAC → Callose | +0.5~ | B | FG9 | lu2020 Fig 4 | Deposits at infection sites from 24 h (staining); size not quantified |
| ANTHRAC → Yield | -0.75 | C | FG9 | jeyaraj2023 citing Shi 2018 | C. fructicola 30–50 % loss with mass defoliation, Guangdong (log2 −0.51 to −1.0; 40 % used) |
| BLISTER → Free amino acids (total) | -0.5 | A | FG2 | han2024 Fig 6G; wan2023 Fig 4I | −24.7 % (log2 −0.41); wan2023 −20 % |
| BLISTER → Theanine | -0.5 | A | FG2 | wan2023 Fig 4J; han2024 Fig 6H | −22 % (log2 −0.36) |
| BLISTER → Total catechins | -0.5 | A | FG1 | han2024 Fig 6A; wan2023 Fig 4A | −23.9 % (log2 −0.39); wan2023 −23.0 % (same group and site, not independent) |
| BLISTER → EGCG | -0.75 | A | FG1 | han2024 Fig 6B | −35.4 % (log2 −0.63); ECG −57.9 %. zhang2024 review (citing Mur 2015) claims EGCG rises: conflict, measurement kept |
| BLISTER → Non-galloylated catechins (C / EC / EGC) | +0.5 | A | FG1 | han2024 Fig 6C/F; wan2023 Fig 4D | EGC +39.2 % (log2 0.48); EC −22.7 % in the same samples |
| BLISTER → Caffeine | -0.5 | A | FG1 | han2024 Fig 6D | −19.2 % (log2 −0.31) |
| BLISTER → Soluble sugars in the plucked shoot | +0.75 | A | FG3 | wan2023 Fig 4G; han2024 Fig 4C | wan2023 +77 % (log2 0.82); han2024 +132 % (log2 1.21) by GC-MS. Scored by the lower value |
| BLISTER → Green-leaf volatiles (grassy) | -1 | A | FG4 | wan2023 Fig 6B | (Z)-3-hexenyl acetate 11.3 → 3.22 µg/g, −72 % (log2 −1.81) |
| BLISTER → Total volatiles (overall aroma load) | -0.75 | A | FG4 | wan2023 Fig 5B | 79.3 → 46.3 µg/g, −42 % (log2 −0.78); 20 new trace compounds, all < 1 µg/g |
| BLISTER → Jasmonic acid | +0.5? | C | FG6 | zhang2024 Table 1 | Review: SA and JA rise after infection |
| BLISTER → Salicylic acid | +0.5? | C | FG6 | zhang2024 Table 1 | Review: SA and JA rise after infection |
| BLISTER → Yield | -0.75 | C | FG5 | sen2020 §1; chaliha2021 §1.3; han2024 Introduction | 33 % Sri Lanka, 50 % South India (unprotected), ~40 % global (log2 −0.58 to −1.0; 40 % used) |
| LEAFSPOT → Free amino acids (total) | -0.75 | A | FG8 | wan2023 Fig 4I | −43 % (log2 −0.81) |
| LEAFSPOT → Theanine | -1 | A | FG8 | wan2023 Fig 4J | −51 % (log2 −1.03) |
| LEAFSPOT → Total catechins | -0.25 | A | FG8 | wan2023 Fig 4A | −6.0 % (log2 −0.09) |
| LEAFSPOT → EGCG | -0.5~ | B | FG8 | wan2023 Fig 4B | Sig. lower than healthy (67.1 mg/g in diseased); healthy value only in figure |
| LEAFSPOT → Non-galloylated catechins (C / EC / EGC) | +0.75 | A | FG8 | wan2023 Fig 4D/E | EGC +49 % (log2 0.58); EC highest of all three groups |
| LEAFSPOT → Caffeine | -0.5~ | B | FG8 | wan2023 Fig 4F | Sig. lower than healthy and than blister blight; size only in figure |
| LEAFSPOT → Soluble sugars in the plucked shoot | +0.5 | A | FG8 | wan2023 Fig 4G | +24.4 % (log2 0.31) |
| LEAFSPOT → Terpene volatiles (floral / woody) | -0.75 | A | FG8 | wan2023 Fig 6B | Linalool 6.96 → 3.82 µg/g, −45 % (log2 −0.87) |
| LEAFSPOT → Total volatiles (overall aroma load) | -1 | A | FG8 | wan2023 Fig 5B | 79.3 → 29.3 µg/g, −63 % (log2 −1.44) |
| GREY-BLT → EGCG | +1 | A | FG10 | zheng2023 Table 1 & Fig 4 | Differential at 1, 3 and 6 dpi with |FC| > 2 (≥ 2×); wounded, inoculated mature leaves |
| GREY-BLT → Flavonol glycosides | -1 | A | FG10 | zheng2023 Fig 3 | 13 flavonol glycosides lower with |FC| > 2 |
| GREY-BLT → Caffeine | +1 | A | FG10 | zheng2023 Table 1 | Differential at 0–6 dpi with |FC| > 2 |
| GREY-BLT → Salicylic acid | +0.5? | C | FG10 | zhang2024 §2 | Review: SA and SA glucose ester induced |

---
54 causes × 43 effects, 227 filled cells. Generated by `scripts/build_matrix.py` from `nodes.csv` and `edges.csv`; edit those, not this file.
