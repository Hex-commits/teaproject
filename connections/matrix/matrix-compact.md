# Compact Cause → Effect Matrix

A condensed view of [matrix.md](matrix.md). Nodes that measure the same thing, or that the data shows moving together, are merged. Scale, markers and tiers are the same as in the detailed matrix. The detailed matrix remains the reference.

**Size:** 62 detailed nodes → 41 compact nodes; 29 causes × 21 effects, 93 filled cells.

**How cells were combined:** links landing in the same compact cell keep the best-evidenced value (measured > `~` > `?`, then tier A > B > C, then the larger magnitude). If members point in opposite directions, or any member was already `±`, the cell becomes `±`. Every compact cell lists its detailed links at the bottom.

## Column key (origins / causes)

| Code | Cause | Merged from |
|---|---|---|
| SHADE | Shade (light reduced below ambient) | — |
| HI-LIGHT | Light above photosynthetic optimum | — |
| UV-B | UV-B exposure | — |
| LH-LONG | Leafhopper feeding (~3 weeks) | — |
| LH-DAYS | Leafhopper feeding & visible damage (days) | Leafhopper feeding (≤ 4 days); Visible leaf damage (hopperburn) |
| JA | Jasmonic acid | — |
| ABA | Abscisic acid | — |
| DREB17 | CsDREB17 expression | — |
| ELICIT | Defence elicitors (wounding; (E)-nerolidol vapour) | Mechanical wounding; (E)-nerolidol exposure |
| GROW-HORM | Growth hormones (zeatin; gibberellin) | Zeatin (cytokinin); Gibberellin |
| FARNES | α-farnesene | — |
| HEAT | Heat stress (> 35 °C) | — |
| HUMID | Relative humidity (higher) | — |
| ALT | Altitude (higher) | — |
| SUMMER | Summer harvest (vs spring) | — |
| WARM-LONG | Warm temperature & long days (growing season; within ~12–30 °C) | Temperature (warmer; within ~12–30 °C); Short days (< ~11 h) (inverted) |
| WATER | Water supply (more; drought = less) | Drought / water deficit (inverted); Rain after a dry spell |
| N-FERT | Nitrogen fertilisation (more) | — |
| PLK-INT | Plucking interval (longer) | — |
| INTERCROP | Tree intercropping | — |
| REMOVAL | Shoot removal (plucking; pruning) | Pruning; Plucking (removing the shoot tip) |
| FLUSH | New flush growing over older leaves | — |
| LEAF-AGE | Leaf age (lower position on the shoot) | — |
| CHL | Chlorophyll content | — |
| PHOTOSYN | Photosynthesis (net rate / capacity) | — |
| AMINO | Theanine & free amino acids (umami / sweet) | Free amino acids (total); Theanine |
| CATECHIN | Catechins & polyphenols incl. EGCG (astringency) | Total polyphenols; Total catechins; EGCG |
| DEFENCE | Physical & enzymatic defences (leaf toughness, lignin, wax, callose, PPO) | Leaf thickness / toughness; Polyphenol oxidase activity; Callose; Lignin; Cuticular wax alkanes |
| GROWTH | Flushing & shoot growth (bud break, shoot growth, yield) | Bud break / active flushing (opposite of dormancy); Shoot growth (rate / weight); Yield |

## Compact matrix

Rows are effects, columns are causes. Blank = no link.

<div style="overflow-x:auto">

| Effect ↓ / Cause → | SHADE | HI-LIGHT | UV-B | LH-LONG | LH-DAYS | JA | ABA | DREB17 | ELICIT | GROW-HORM | FARNES | HEAT | HUMID | ALT | SUMMER | WARM-LONG | WATER | N-FERT | PLK-INT | INTERCROP | REMOVAL | FLUSH | LEAF-AGE | CHL | PHOTOSYN | AMINO | CATECHIN | DEFENCE | GROWTH |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **Non-galloylated catechins (C / EC / EGC)** |  | -0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |
| **Theanine & free amino acids (umami / sweet)** | +0.5~ |  |  | -1 |  |  |  |  |  |  |  | -0.5? |  | +0.5? | 0± |  | +0.5? | +0.5? |  | +1 |  |  | -0.5~ | -0.75? |  |  |  |  |  |
| **Catechins & polyphenols incl. EGCG (astringency)** | -0.5~ | -0.25 | +0.5~ | +0.5~ | -0.5~ |  |  |  |  |  |  |  |  | -0.5? | +0.5~ |  | +0.5? | -0.5? |  | +1 | +0.5? |  | -0.5~ | +0.5? | +1 |  |  |  |  |
| **Flavonol glycosides & anthocyanins** | -0.5~ |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  |  |  |  |  |  |  |  |  |  |  |
| **Caffeine & theobromine (bitterness)** | +0.5~ |  |  | 0 | -0.5~ |  |  |  |  |  |  |  |  | -0.5? | +0.5~ |  | +0.5? |  |  |  | +0.5? |  | -0.5~ |  |  |  |  |  |  |
| **α-farnesene** |  |  |  |  | +1 | +0.5~ |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Green-leaf volatiles (grassy)** |  |  |  |  | +0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |
| **Floral / honey aroma (terpenes, diendiol I → hotrienol, bound precursors)** | +0.5~ |  |  | +0.5~ | +1 |  |  |  |  |  |  |  |  | +1 |  |  | -0.5? |  |  |  |  |  | -0.5? |  |  |  |  |  |  |
| **Jasmonic acid** |  |  |  | 0 |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **CsDREB17 expression** |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Salicylic acid** |  |  |  | +0.5~ |  |  |  |  | 0 |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Glutathione** |  |  |  | -1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Physical & enzymatic defences (leaf toughness, lignin, wax, callose, PPO)** |  |  |  | +0.75 |  |  |  |  | +0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |
| **Chlorophyll a/b ratio** | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Leaf / canopy temperature** | -0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5 |  |  |  |  |  |  |  |  |  |
| **Overwintering-leaf share of canopy photosynthesis** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -1 |  |  |  |  |  |  |  |
| **Chlorophyll content** | +0.5~ | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |
| **Photosynthesis (net rate / capacity)** | +0.5~ | -1 |  |  |  |  |  |  |  |  |  | -1 |  |  |  | 0± | +1 |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |
| **Pest & disease pressure (leafhoppers; anthracnose)** | -0.5? |  |  |  |  |  |  |  | -0.75 |  |  | -1 | +0.5? |  |  | +1 |  | +0.5? |  | -0.5? | -0.5? |  |  |  |  | +0.5? | -0.5? | -0.5? |  |
| **Soluble sugars in the bud** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5~ |
| **Flushing & shoot growth (bud break, shoot growth, yield)** |  |  |  | -0.5 |  |  | 0± | -0.5 |  | +0.5~ |  |  |  | -0.5? |  | +0.75 | +1 |  | +1 |  | +0.5? |  |  |  |  |  |  |  |  |

</div>

## Row key (effects)

| Effect | Merged from |
|---|---|
| Non-galloylated catechins (C / EC / EGC) | — |
| Theanine & free amino acids (umami / sweet) | Free amino acids (total); Theanine |
| Catechins & polyphenols incl. EGCG (astringency) | Total polyphenols; Total catechins; EGCG |
| Flavonol glycosides & anthocyanins | Flavonol glycosides; Anthocyanins |
| Caffeine & theobromine (bitterness) | Caffeine; Theobromine |
| α-farnesene | — |
| Green-leaf volatiles (grassy) | — |
| Floral / honey aroma (terpenes, diendiol I → hotrienol, bound precursors) | Diendiol I; Terpene volatiles (floral / woody); Hotrienol (formed in processing); Bound aroma precursors (glycosides) |
| Jasmonic acid | — |
| CsDREB17 expression | — |
| Salicylic acid | — |
| Glutathione | — |
| Physical & enzymatic defences (leaf toughness, lignin, wax, callose, PPO) | Leaf thickness / toughness; Polyphenol oxidase activity; Callose; Lignin; Cuticular wax alkanes |
| Chlorophyll a/b ratio | — |
| Leaf / canopy temperature | — |
| Overwintering-leaf share of canopy photosynthesis | — |
| Chlorophyll content | — |
| Photosynthesis (net rate / capacity) | — |
| Pest & disease pressure (leafhoppers; anthracnose) | Leafhopper pressure (population / feeding / survival); Anthracnose infection |
| Soluble sugars in the bud | — |
| Flushing & shoot growth (bud break, shoot growth, yield) | Bud break / active flushing (opposite of dormancy); Shoot growth (rate / weight); Yield |

## Merge decisions

The search compared every pair of rows (and of columns) in the detailed matrix. It checked whether their scores point the same way across the causes (or effects) they share. `python3 scripts/compact_matrix.py --scan` reprints it. Each candidate also had to make sense as a single concept.

| Merge | Data check | Meaning check |
|---|---|---|
| EGCG + total catechins + total polyphenols | 4/4 and 2/2 shared links agree | Nested measures of the same astringent fraction |
| Theanine + free amino acids | 3/3 agree | Theanine is > 60 % of free amino acids |
| Bud break + shoot growth + yield | 3/3 agree | Successive stages of the same flush output |
| Terpenes + diendiol I + hotrienol + bound precursors | No shared conflicts | All are the floral / honey aroma pool |
| Leaf toughness + lignin + wax + callose + PPO | No shared conflicts | Physical and enzymatic barriers |
| Flavonol glycosides + anthocyanins; caffeine + theobromine | No shared conflicts | Same compound families / taste role |
| Leafhopper pressure + anthracnose | Same direction under nerolidol | Biotic pressure on the leaf |
| Leafhopper feeding (≤ 4 d) + visible damage | Same experiment | Two measures of the same short-term attack |
| Wounding + (E)-nerolidol | 2/2 agree | External triggers of the defence response |
| Zeatin + gibberellin | Both promote bud break | Growth hormones |
| Temperature + short days (inverted) | Opposite signs on bud break and growth, so they agree once inverted | Both are the seasonal "growing-season" signal |
| Drought (inverted) + rain after drought | Opposite on bud break, so they agree once inverted | One axis: water supply |
| Plucking + pruning | No shared conflicts | Removal of shoot tips |

**Kept apart although they look close:**

| Pair | Reason |
|---|---|
| Jasmonic acid vs salicylic acid | Shared causes move them differently (leafhoppers raise SA not JA; wounding and nerolidol raise JA not SA) |
| Non-galloylated vs total catechins | Opposite under excess light and leaf age |
| Chlorophyll vs chlorophyll a/b ratio | Opposite under shade |
| Shade vs tree intercropping | Opposite on catechins (intercropping confounded by richer soil) |
| Leafhopper ≤ 4 d vs ~3 weeks | Opposite on catechins |
| Temperature vs heat stress (> 35 °C) | Effects reverse past the threshold |
| Altitude vs drought (4/4 agree in the data) | Coincidental agreement; different mechanisms, so not merged |
| α-farnesene | Is a terpene, but also acts as an airborne defence signal; merging it into aroma would turn "α-farnesene → SA" into "aroma → SA" |
| ABA vs CsDREB17 | ABA's effect on bud break is itself contested (`±`); merging would spread that conflict |


## Absorbed links (both ends fell into the same group)

| Detailed link | Value | Why it disappears |
|---|---|---|
| Bud break / active flushing (opposite of dormancy) → Shoot growth (rate / weight) | +0.25 | Internal to one compact node; kept in the detailed matrix |
| Leafhopper feeding (≤ 4 days) → Visible leaf damage (hopperburn) | +1 | Internal to one compact node; kept in the detailed matrix |
| Diendiol I → Hotrienol (formed in processing) | +0.5? | Internal to one compact node; kept in the detailed matrix |

## Compact cell provenance

| Compact cell | Result | Detailed links combined |
|---|---|---|
| SHADE → Theanine & free amino acids (umami / sweet) | +0.5~ | SHADE → Free amino acids (total): +0.5~; SHADE → Theanine: +0.5~ |
| SHADE → Catechins & polyphenols incl. EGCG (astringency) | -0.5~ | SHADE → Total catechins: -0.5~; SHADE → EGCG: -0.5~; SHADE → Total polyphenols: -0.5~ |
| SHADE → Flavonol glycosides & anthocyanins | -0.5~ | SHADE → Flavonol glycosides: -0.5~ |
| SHADE → Caffeine & theobromine (bitterness) | +0.5~ | SHADE → Caffeine: +0.5~ |
| SHADE → Floral / honey aroma (terpenes, diendiol I → hotrienol, bound precursors) | +0.5~ | SHADE → Bound aroma precursors (glycosides): +0.5~ |
| SHADE → Chlorophyll a/b ratio | -0.5~ | SHADE → Chlorophyll a/b ratio: -0.5~ |
| SHADE → Leaf / canopy temperature | -0.75 | SHADE → Leaf / canopy temperature: -0.75 |
| SHADE → Chlorophyll content | +0.5~ | SHADE → Chlorophyll content: +0.5~ |
| SHADE → Photosynthesis (net rate / capacity) | +0.5~ | SHADE → Photosynthesis (net rate / capacity): +0.5~ |
| SHADE → Pest & disease pressure (leafhoppers; anthracnose) | -0.5? | SHADE → Leafhopper pressure (population / feeding / survival): -0.5? |
| HI-LIGHT → Non-galloylated catechins (C / EC / EGC) | -0.75 | HI-LIGHT → Non-galloylated catechins (C / EC / EGC): -0.75 |
| HI-LIGHT → Catechins & polyphenols incl. EGCG (astringency) | -0.25 | HI-LIGHT → Total catechins: -0.25; HI-LIGHT → EGCG: -0.25 |
| HI-LIGHT → Chlorophyll content | -0.5~ | HI-LIGHT → Chlorophyll content: -0.5~ |
| HI-LIGHT → Photosynthesis (net rate / capacity) | -1 | HI-LIGHT → Photosynthesis (net rate / capacity): -1 |
| UV-B → Catechins & polyphenols incl. EGCG (astringency) | +0.5~ | UV-B → Total catechins: +0.5~ |
| UV-B → Flavonol glycosides & anthocyanins | +0.5? | UV-B → Flavonol glycosides: +0.5?; UV-B → Anthocyanins: +0.5? |
| LH-LONG → Theanine & free amino acids (umami / sweet) | -1 | LH-LONG → Free amino acids (total): -1; LH-LONG → Theanine: -0.5~ |
| LH-LONG → Catechins & polyphenols incl. EGCG (astringency) | +0.5~ | LH-LONG → Total catechins: +0.5~; LH-LONG → EGCG: +0.5~ |
| LH-LONG → Caffeine & theobromine (bitterness) | 0 | LH-LONG → Caffeine: 0 |
| LH-LONG → Floral / honey aroma (terpenes, diendiol I → hotrienol, bound precursors) | +0.5~ | LH-LONG → Bound aroma precursors (glycosides): +0.5~ |
| LH-LONG → Jasmonic acid | 0 | LH-LONG → Jasmonic acid: 0 |
| LH-LONG → Salicylic acid | +0.5~ | LH-LONG → Salicylic acid: +0.5~ |
| LH-LONG → Glutathione | -1 | LH-LONG → Glutathione: -1 |
| LH-LONG → Physical & enzymatic defences (leaf toughness, lignin, wax, callose, PPO) | +0.75 | LH-LONG → Cuticular wax alkanes: +0.75; LH-LONG → Leaf thickness / toughness: +0.5? |
| LH-LONG → Flushing & shoot growth (bud break, shoot growth, yield) | -0.5 | LH-LONG → Yield: -0.5 |
| LH-DAYS → Catechins & polyphenols incl. EGCG (astringency) | -0.5~ | DAMAGE → Total polyphenols: -0.5~; DAMAGE → EGCG: -0.5~ |
| LH-DAYS → Caffeine & theobromine (bitterness) | -0.5~ | DAMAGE → Theobromine: -0.5~ |
| LH-DAYS → α-farnesene | +1 | LH-SHORT → α-farnesene: +1 |
| LH-DAYS → Green-leaf volatiles (grassy) | +0.25 | DAMAGE → Green-leaf volatiles (grassy): +0.25 |
| LH-DAYS → Floral / honey aroma (terpenes, diendiol I → hotrienol, bound precursors) | +1 | LH-SHORT → Terpene volatiles (floral / woody): +1; LH-SHORT → Diendiol I: +1 |
| JA → α-farnesene | +0.5~ | JA → α-farnesene: +0.5~ |
| ABA → CsDREB17 expression | +0.5~ | ABA → CsDREB17 expression: +0.5~ |
| ABA → Flushing & shoot growth (bud break, shoot growth, yield) | 0± | ABA → Bud break / active flushing (opposite of dormancy): 0± |
| DREB17 → Flushing & shoot growth (bud break, shoot growth, yield) | -0.5 | DREB17 → Bud break / active flushing (opposite of dormancy): -0.5 |
| ELICIT → α-farnesene | +0.5~ | WOUND → α-farnesene: +0.5~ |
| ELICIT → Jasmonic acid | +0.5~ | WOUND → Jasmonic acid: +0.5~; NEROL → Jasmonic acid: +0.5~ |
| ELICIT → Salicylic acid | 0 | WOUND → Salicylic acid: 0; NEROL → Salicylic acid: 0 |
| ELICIT → Physical & enzymatic defences (leaf toughness, lignin, wax, callose, PPO) | +0.75 | NEROL → Polyphenol oxidase activity: +0.75; NEROL → Callose: +0.75; NEROL → Lignin: +0.5 |
| ELICIT → Pest & disease pressure (leafhoppers; anthracnose) | -0.75 | NEROL → Leafhopper pressure (population / feeding / survival): -0.75; NEROL → Anthracnose infection: -0.75 |
| GROW-HORM → Flushing & shoot growth (bud break, shoot growth, yield) | +0.5~ | ZEATIN → Bud break / active flushing (opposite of dormancy): +0.5~; GA → Bud break / active flushing (opposite of dormancy): +0.5? |
| FARNES → Salicylic acid | +0.5~ | FARNES → Salicylic acid: +0.5~ |
| HEAT → Theanine & free amino acids (umami / sweet) | -0.5? | HEAT → Theanine: -0.5? |
| HEAT → Photosynthesis (net rate / capacity) | -1 | HEAT → Photosynthesis (net rate / capacity): -1 |
| HEAT → Pest & disease pressure (leafhoppers; anthracnose) | -1 | HEAT → Leafhopper pressure (population / feeding / survival): -1 |
| HUMID → Pest & disease pressure (leafhoppers; anthracnose) | +0.5? | HUMID → Leafhopper pressure (population / feeding / survival): +0.5? |
| ALT → Theanine & free amino acids (umami / sweet) | +0.5? | ALT → Free amino acids (total): +0.5? |
| ALT → Catechins & polyphenols incl. EGCG (astringency) | -0.5? | ALT → Total catechins: -0.5? |
| ALT → Caffeine & theobromine (bitterness) | -0.5? | ALT → Caffeine: -0.5? |
| ALT → Floral / honey aroma (terpenes, diendiol I → hotrienol, bound precursors) | +1 | ALT → Terpene volatiles (floral / woody): +0.75; ALT → Hotrienol (formed in processing): +1 |
| ALT → Flushing & shoot growth (bud break, shoot growth, yield) | -0.5? | ALT → Shoot growth (rate / weight): -0.5? |
| SUMMER → Theanine & free amino acids (umami / sweet) | 0± | SUMMER → Theanine: 0± |
| SUMMER → Catechins & polyphenols incl. EGCG (astringency) | +0.5~ | SUMMER → Total catechins: +0.5?; SUMMER → Total polyphenols: +0.5~ |
| SUMMER → Caffeine & theobromine (bitterness) | +0.5~ | SUMMER → Caffeine: +0.5~ |
| WARM-LONG → CsDREB17 expression | -0.5~ | TEMP → CsDREB17 expression: -0.5~ |
| WARM-LONG → Photosynthesis (net rate / capacity) | 0± | TEMP → Photosynthesis (net rate / capacity): 0± |
| WARM-LONG → Pest & disease pressure (leafhoppers; anthracnose) | +1 | TEMP → Leafhopper pressure (population / feeding / survival): +1 |
| WARM-LONG → Flushing & shoot growth (bud break, shoot growth, yield) | +0.75 | TEMP → Shoot growth (rate / weight): +0.75; TEMP → Bud break / active flushing (opposite of dormancy): +0.5~; SHORT-DAY → Bud break / active flushing (opposite of dormancy): -0.5~ (sign flipped); SHORT-DAY → Shoot growth (rate / weight): -0.5~ (sign flipped) |
| WATER → Theanine & free amino acids (umami / sweet) | +0.5? | DROUGHT → Theanine: -0.5? (sign flipped) |
| WATER → Catechins & polyphenols incl. EGCG (astringency) | +0.5? | DROUGHT → Total catechins: -0.5? (sign flipped) |
| WATER → Flavonol glycosides & anthocyanins | -0.5? | DROUGHT → Flavonol glycosides: +0.5? (sign flipped) |
| WATER → Caffeine & theobromine (bitterness) | +0.5? | DROUGHT → Caffeine: -0.5? (sign flipped) |
| WATER → Floral / honey aroma (terpenes, diendiol I → hotrienol, bound precursors) | -0.5? | DROUGHT → Terpene volatiles (floral / woody): +0.5? (sign flipped) |
| WATER → Photosynthesis (net rate / capacity) | +1 | DROUGHT → Photosynthesis (net rate / capacity): -1 (sign flipped) |
| WATER → Flushing & shoot growth (bud break, shoot growth, yield) | +1 | DROUGHT → Shoot growth (rate / weight): -1 (sign flipped); DROUGHT → Bud break / active flushing (opposite of dormancy): -0.5? (sign flipped); RAIN → Bud break / active flushing (opposite of dormancy): +0.5? |
| N-FERT → Theanine & free amino acids (umami / sweet) | +0.5? | N-FERT → Theanine: +0.5? |
| N-FERT → Catechins & polyphenols incl. EGCG (astringency) | -0.5? | N-FERT → Total polyphenols: -0.5? |
| N-FERT → Chlorophyll content | +0.5? | N-FERT → Chlorophyll content: +0.5? |
| N-FERT → Pest & disease pressure (leafhoppers; anthracnose) | +0.5? | N-FERT → Leafhopper pressure (population / feeding / survival): +0.5? |
| PLK-INT → Flushing & shoot growth (bud break, shoot growth, yield) | +1 | PLK-INT → Shoot growth (rate / weight): +1 |
| INTERCROP → Theanine & free amino acids (umami / sweet) | +1 | INTERCROP → Free amino acids (total): +1 |
| INTERCROP → Catechins & polyphenols incl. EGCG (astringency) | +1 | INTERCROP → Total catechins: +1 |
| INTERCROP → Leaf / canopy temperature | -0.5 | INTERCROP → Leaf / canopy temperature: -0.5 |
| INTERCROP → Pest & disease pressure (leafhoppers; anthracnose) | -0.5? | INTERCROP → Leafhopper pressure (population / feeding / survival): -0.5? |
| REMOVAL → Catechins & polyphenols incl. EGCG (astringency) | +0.5? | PRUNE → Total catechins: +0.5? |
| REMOVAL → Caffeine & theobromine (bitterness) | +0.5? | PRUNE → Caffeine: +0.5? |
| REMOVAL → Pest & disease pressure (leafhoppers; anthracnose) | -0.5? | PRUNE → Leafhopper pressure (population / feeding / survival): -0.5? |
| REMOVAL → Flushing & shoot growth (bud break, shoot growth, yield) | +0.5? | PLUCK → Bud break / active flushing (opposite of dormancy): +0.5? |
| FLUSH → Overwintering-leaf share of canopy photosynthesis | -1 | FLUSH → Overwintering-leaf share of canopy photosynthesis: -1 |
| LEAF-AGE → Non-galloylated catechins (C / EC / EGC) | +0.5? | LEAF-AGE → Non-galloylated catechins (C / EC / EGC): +0.5? |
| LEAF-AGE → Theanine & free amino acids (umami / sweet) | -0.5~ | LEAF-AGE → Theanine: -0.5~ |
| LEAF-AGE → Catechins & polyphenols incl. EGCG (astringency) | -0.5~ | LEAF-AGE → EGCG: -0.5~; LEAF-AGE → Total catechins: -0.5? |
| LEAF-AGE → Caffeine & theobromine (bitterness) | -0.5~ | LEAF-AGE → Caffeine: -0.5~ |
| LEAF-AGE → Green-leaf volatiles (grassy) | +0.5? | LEAF-AGE → Green-leaf volatiles (grassy): +0.5? |
| LEAF-AGE → Floral / honey aroma (terpenes, diendiol I → hotrienol, bound precursors) | -0.5? | LEAF-AGE → Terpene volatiles (floral / woody): -0.5? |
| LEAF-AGE → Physical & enzymatic defences (leaf toughness, lignin, wax, callose, PPO) | +0.5~ | LEAF-AGE → Lignin: +0.5~ |
| LEAF-AGE → Photosynthesis (net rate / capacity) | +0.5~ | LEAF-AGE → Photosynthesis (net rate / capacity): +0.5~ |
| CHL → Theanine & free amino acids (umami / sweet) | -0.75? | CHL → Free amino acids (total): -0.75?; CHL → Theanine: -0.75? |
| CHL → Catechins & polyphenols incl. EGCG (astringency) | +0.5? | CHL → Total catechins: +0.5? |
| PHOTOSYN → Catechins & polyphenols incl. EGCG (astringency) | +1 | PHOTOSYN → EGCG: +1 |
| AMINO → Pest & disease pressure (leafhoppers; anthracnose) | +0.5? | FREE-AA → Leafhopper pressure (population / feeding / survival): +0.5? |
| CATECHIN → Pest & disease pressure (leafhoppers; anthracnose) | -0.5? | POLYPHEN → Leafhopper pressure (population / feeding / survival): -0.5? |
| DEFENCE → Pest & disease pressure (leafhoppers; anthracnose) | -0.5? | THICK → Leafhopper pressure (population / feeding / survival): -0.5? |
| GROWTH → Soluble sugars in the bud | -0.5~ | BUDBREAK → Soluble sugars in the bud: -0.5~ |

---
Generated by `scripts/compact_matrix.py` from `nodes.csv`, `edges.csv` and `groups.csv`.
