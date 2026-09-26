# Compact Cause → Effect Matrix

A condensed view of [matrix.md](matrix.md). Nodes that measure the same thing, or that the data shows moving together, are merged. Scale, markers and tiers are the same as in the detailed matrix. The detailed matrix remains the reference.

**Size:** 78 detailed nodes → 57 compact nodes; 45 causes × 28 effects, 171 filled cells.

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
| CHILL | Chilling / cold acclimation (about 0–10 °C, no ice) | — |
| HUMID | Relative humidity (higher) | — |
| MONSOON | Heavy / prolonged monsoon rain (season total, late retreat) | — |
| ALT | Altitude (higher) | — |
| SUN-HRS | Sunshine hours (more; less cloud) | — |
| LEAF-WET | Leaf wetness duration (longer) | — |
| SUMMER | Summer harvest (vs spring) | — |
| WARM-LONG | Warm temperature & long days (growing season; within ~12–30 °C) | Temperature (warmer; within ~12–30 °C); Short days (< ~11 h) (inverted) |
| WATER | Water supply (more; drought = less) | Drought / water deficit (inverted); Rain after a dry spell |
| SOIL-PH | Soil pH (higher; tea range ~3.3–6.5) | — |
| SOIL-FERT | Soil fertility (organic matter, available N and P) | — |
| MONOCROP | Years of continuous tea monoculture (soil sickness) | — |
| N-FERT | Nitrogen fertilisation (more) | — |
| PLK-INT | Plucking interval (longer) | — |
| INTERCROP | Tree intercropping | — |
| LEGUME | Legume intercropping / green manure (soybean, vetch) | — |
| ORG-FERT | Organic instead of chemical fertiliser (long-term) | — |
| FROST-PROT | Frost protection (fans / wind machines) | — |
| REMOVAL | Shoot removal (plucking; pruning) | Pruning; Plucking (removing the shoot tip) |
| FLUSH | New flush growing over older leaves | — |
| LEAF-AGE | Leaf age (lower position on the shoot) | — |
| CHL | Chlorophyll content | — |
| PHOTOSYN | Photosynthesis (net rate / capacity) | — |
| FROST | Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break) | — |
| AMINO | Theanine & free amino acids (umami / sweet) | Free amino acids (total); Theanine |
| CATECHIN | Catechins & polyphenols incl. EGCG (astringency) | Total polyphenols; Total catechins; EGCG |
| FLAV-GLY | Flavonol glycosides & anthocyanins | Flavonol glycosides; Anthocyanins |
| ALKALOID | Caffeine & theobromine (bitterness) | Caffeine; Theobromine |
| DEFENCE | Physical & enzymatic defences (leaf toughness, lignin, wax, callose, PPO) | Leaf thickness / toughness; Polyphenol oxidase activity; Callose; Lignin; Cuticular wax alkanes |
| ANTHRAC | Anthracnose / brown blight infection (Colletotrichum; mature leaves) | — |
| GREY-BLT | Grey blight infection (Pestalotiopsis-like fungi; wounded mature leaves) | — |
| SHOOT-DIS | Fungal disease of the young shoot, field (blister blight; small leaf spot) | Blister blight infection (Exobasidium vexans; young shoot, field); Small leaf spot infection (Didymella segeticola; young shoot, field) |
| GROWTH | Flushing & shoot growth (bud break, shoot growth, yield) | Bud break / active flushing (opposite of dormancy); Shoot growth (rate / weight); Yield |

## Compact matrix

Rows are effects, columns are causes. Blank = no link.

<div style="overflow-x:auto">

| Effect ↓ / Cause → | SHADE | HI-LIGHT | UV-B | LH-LONG | LH-DAYS | JA | ABA | DREB17 | ELICIT | GROW-HORM | FARNES | HEAT | CHILL | HUMID | MONSOON | ALT | SUN-HRS | LEAF-WET | SUMMER | WARM-LONG | WATER | SOIL-PH | SOIL-FERT | MONOCROP | N-FERT | PLK-INT | INTERCROP | LEGUME | ORG-FERT | FROST-PROT | REMOVAL | FLUSH | LEAF-AGE | CHL | PHOTOSYN | FROST | AMINO | CATECHIN | FLAV-GLY | ALKALOID | DEFENCE | ANTHRAC | GREY-BLT | SHOOT-DIS | GROWTH |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **Non-galloylated catechins (C / EC / EGC)** |  | -0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5 |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  | +0.75 |  |
| **Soluble sugars in the plucked shoot** |  |  |  |  |  |  |  |  |  |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.75 |  |
| **Theanine & free amino acids (umami / sweet)** | +0.5~ |  |  | -1 |  |  |  |  |  |  |  | -0.75 | 0± |  |  | +0.5? |  |  | 0± | -0.5? | +0.5 | +0.5~ | +0.5 | -0.5~ | +0.5? |  | +1 | +0.5 | +0.5~ |  |  |  | -0.5~ | -0.75? |  | -0.75? |  |  |  |  |  |  |  | -1 |  |
| **Catechins & polyphenols incl. EGCG (astringency)** | -0.5~ | -0.25 | +0.5~ | +0.5~ | -0.5~ |  |  |  |  |  |  |  | -0.5? |  |  | 0± |  |  | +0.5~ | 0± | 0± | 0± | -0.5 | -0.5~ | -0.5? |  | +1 | -0.25 |  |  | +0.5? |  | -0.5~ | +0.5? | +1 | +0.5? |  |  |  |  |  | -0.75 | +1 | -0.75 |  |
| **Flavonol glycosides & anthocyanins** | -0.5~ |  | +0.5~ |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +1 | -1 |  |  |
| **Caffeine & theobromine (bitterness)** | +0.5~ |  |  | 0 | -0.5~ |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  | +0.5~ | 0± | 0± | 0± |  |  |  |  |  | -0.5 | -0.5~ |  | +0.5? |  | -0.5~ |  |  |  |  |  |  |  |  | 0± | +1 | -0.5 |  |
| **α-farnesene** |  |  |  |  | +1 | +0.5~ |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Green-leaf volatiles (grassy)** |  |  |  |  | +0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  | -1 |  |
| **Total volatiles (overall aroma load)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -1 |  |
| **Floral / honey aroma (terpenes, diendiol I → hotrienol, bound precursors)** | +0.5~ |  |  | +0.5~ | +1 |  |  |  |  |  |  |  | 0± |  |  | +1 |  |  |  |  | 0± | +0.5? |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  |  |  |  |  |  |  |  |  | -0.75 |  |
| **Jasmonic acid** |  |  |  | 0 |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +1 |  | +0.5? |  |
| **CsDREB17 expression** |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Salicylic acid** |  |  |  | +0.5~ |  |  |  |  | 0 |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? | +0.5? |  |
| **Glutathione** |  |  |  | -1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Physical & enzymatic defences (leaf toughness, lignin, wax, callose, PPO)** |  |  |  | +0.75 |  |  |  |  | +0.75 |  |  |  |  |  |  |  |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |
| **Chlorophyll a/b ratio** | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Leaf / canopy temperature** | -0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Overwintering-leaf share of canopy photosynthesis** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -1 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Chlorophyll content** | +0.5~ | -0.5~ |  |  |  |  |  |  |  |  |  | -0.5 |  |  |  |  |  |  |  |  | +0.5~ |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Photosynthesis (net rate / capacity)** | +0.5~ | -1 |  |  |  |  |  |  |  |  |  | -1 |  |  |  |  |  |  |  | 0± | +1 |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |
| **Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break)** |  |  |  |  |  |  |  |  |  |  |  |  | -0.75 |  |  | +1 |  |  |  | 0± |  |  |  |  |  |  |  |  |  | -0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |
| **Leafhopper pressure (population / feeding / survival)** | -0.5? |  |  |  |  |  |  |  | -0.75 |  |  | -1 |  | +0.5? |  |  |  |  |  | +1 |  |  |  |  | +0.5? |  | -0.5? |  |  |  | -0.5? |  |  |  |  |  | +0.5? | -0.5? |  |  | -0.5? |  |  |  |  |
| **Anthracnose / brown blight infection (Colletotrichum; mature leaves)** |  |  |  |  |  |  |  |  | -0.75 |  |  | -1~ |  | +0.5? |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5~ | -0.5~ | -0.5~ |  |  |  |  |  |
| **Fungal disease of the young shoot, field (blister blight; small leaf spot)** |  |  | -0.5? |  |  |  |  |  |  |  |  | -1 |  | +1 |  | +0.5? | -1 | +1 |  |  |  |  |  |  |  |  | +0.5? |  |  |  | 0± |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Soluble sugars in the bud** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5~ |
| **Flushing & shoot growth (bud break, shoot growth, yield)** |  |  |  | -0.5 |  |  | 0± | -0.5 |  | +0.5~ |  |  |  |  | -0.25 | -0.5? | +0.5 |  |  | +0.75 | +0.75 | 0± |  | -0.5~ |  | +1 |  |  |  |  | +0.5? |  |  |  |  | -0.75 |  |  |  |  |  | -0.75 |  | -0.75 |  |
| **Soil pH (higher; tea range ~3.3–6.5)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -1 |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Soil fertility (organic matter, available N and P)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  | +0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

</div>

## Row key (effects)

| Effect | Merged from |
|---|---|
| Non-galloylated catechins (C / EC / EGC) | — |
| Soluble sugars in the plucked shoot | — |
| Theanine & free amino acids (umami / sweet) | Free amino acids (total); Theanine |
| Catechins & polyphenols incl. EGCG (astringency) | Total polyphenols; Total catechins; EGCG |
| Flavonol glycosides & anthocyanins | Flavonol glycosides; Anthocyanins |
| Caffeine & theobromine (bitterness) | Caffeine; Theobromine |
| α-farnesene | — |
| Green-leaf volatiles (grassy) | — |
| Total volatiles (overall aroma load) | — |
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
| Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break) | — |
| Leafhopper pressure (population / feeding / survival) | — |
| Anthracnose / brown blight infection (Colletotrichum; mature leaves) | — |
| Fungal disease of the young shoot, field (blister blight; small leaf spot) | Blister blight infection (Exobasidium vexans; young shoot, field); Small leaf spot infection (Didymella segeticola; young shoot, field) |
| Soluble sugars in the bud | — |
| Flushing & shoot growth (bud break, shoot growth, yield) | Bud break / active flushing (opposite of dormancy); Shoot growth (rate / weight); Yield |
| Soil pH (higher; tea range ~3.3–6.5) | — |
| Soil fertility (organic matter, available N and P) | — |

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
| SHADE → Leafhopper pressure (population / feeding / survival) | -0.5? | SHADE → Leafhopper pressure (population / feeding / survival): -0.5? |
| HI-LIGHT → Non-galloylated catechins (C / EC / EGC) | -0.75 | HI-LIGHT → Non-galloylated catechins (C / EC / EGC): -0.75 |
| HI-LIGHT → Catechins & polyphenols incl. EGCG (astringency) | -0.25 | HI-LIGHT → Total catechins: -0.25; HI-LIGHT → EGCG: -0.25 |
| HI-LIGHT → Chlorophyll content | -0.5~ | HI-LIGHT → Chlorophyll content: -0.5~ |
| HI-LIGHT → Photosynthesis (net rate / capacity) | -1 | HI-LIGHT → Photosynthesis (net rate / capacity): -1 |
| UV-B → Catechins & polyphenols incl. EGCG (astringency) | +0.5~ | UV-B → Total catechins: +0.5~; UV-B → EGCG: +0.5~ |
| UV-B → Flavonol glycosides & anthocyanins | +0.5~ | UV-B → Flavonol glycosides: +0.5~; UV-B → Anthocyanins: +0.5? |
| UV-B → Fungal disease of the young shoot, field (blister blight; small leaf spot) | -0.5? | UV-B → Blister blight infection (Exobasidium vexans; young shoot, field): -0.5? |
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
| ELICIT → Leafhopper pressure (population / feeding / survival) | -0.75 | NEROL → Leafhopper pressure (population / feeding / survival): -0.75 |
| ELICIT → Anthracnose / brown blight infection (Colletotrichum; mature leaves) | -0.75 | NEROL → Anthracnose / brown blight infection (Colletotrichum; mature leaves): -0.75 |
| GROW-HORM → Flushing & shoot growth (bud break, shoot growth, yield) | +0.5~ | ZEATIN → Bud break / active flushing (opposite of dormancy): +0.5~; GA → Bud break / active flushing (opposite of dormancy): +0.5? |
| FARNES → Salicylic acid | +0.5~ | FARNES → Salicylic acid: +0.5~ |
| HEAT → Theanine & free amino acids (umami / sweet) | -0.75 | HEAT → Theanine: -0.75 |
| HEAT → Chlorophyll content | -0.5 | HEAT → Chlorophyll content: -0.5 |
| HEAT → Photosynthesis (net rate / capacity) | -1 | HEAT → Photosynthesis (net rate / capacity): -1 |
| HEAT → Leafhopper pressure (population / feeding / survival) | -1 | HEAT → Leafhopper pressure (population / feeding / survival): -1 |
| HEAT → Anthracnose / brown blight infection (Colletotrichum; mature leaves) | -1~ | HEAT → Anthracnose / brown blight infection (Colletotrichum; mature leaves): -1~ |
| HEAT → Fungal disease of the young shoot, field (blister blight; small leaf spot) | -1 | HEAT → Blister blight infection (Exobasidium vexans; young shoot, field): -1 |
| CHILL → Soluble sugars in the plucked shoot | +1 | CHILL → Soluble sugars in the plucked shoot: +1 |
| CHILL → Theanine & free amino acids (umami / sweet) | 0± | CHILL → Free amino acids (total): +0.5~; CHILL → Theanine: 0± |
| CHILL → Catechins & polyphenols incl. EGCG (astringency) | -0.5? | CHILL → Total catechins: -0.5? |
| CHILL → Flavonol glycosides & anthocyanins | +0.5? | CHILL → Anthocyanins: +0.5?; CHILL → Flavonol glycosides: +0.5? |
| CHILL → Floral / honey aroma (terpenes, diendiol I → hotrienol, bound precursors) | 0± | CHILL → Terpene volatiles (floral / woody): 0± |
| CHILL → Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break) | -0.75 | CHILL → Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break): -0.75 |
| HUMID → Leafhopper pressure (population / feeding / survival) | +0.5? | HUMID → Leafhopper pressure (population / feeding / survival): +0.5? |
| HUMID → Anthracnose / brown blight infection (Colletotrichum; mature leaves) | +0.5? | HUMID → Anthracnose / brown blight infection (Colletotrichum; mature leaves): +0.5? |
| HUMID → Fungal disease of the young shoot, field (blister blight; small leaf spot) | +1 | HUMID → Blister blight infection (Exobasidium vexans; young shoot, field): +1 |
| MONSOON → Flushing & shoot growth (bud break, shoot growth, yield) | -0.25 | MONSOON → Yield: -0.25 |
| ALT → Theanine & free amino acids (umami / sweet) | +0.5? | ALT → Free amino acids (total): +0.5?; ALT → Theanine: 0 |
| ALT → Catechins & polyphenols incl. EGCG (astringency) | 0± | ALT → Total catechins: 0±; ALT → EGCG: +0.25 |
| ALT → Caffeine & theobromine (bitterness) | -0.5? | ALT → Caffeine: -0.5? |
| ALT → Floral / honey aroma (terpenes, diendiol I → hotrienol, bound precursors) | +1 | ALT → Terpene volatiles (floral / woody): +0.75; ALT → Hotrienol (formed in processing): +1 |
| ALT → Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break) | +1 | ALT → Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break): +1 |
| ALT → Fungal disease of the young shoot, field (blister blight; small leaf spot) | +0.5? | ALT → Blister blight infection (Exobasidium vexans; young shoot, field): +0.5? |
| ALT → Flushing & shoot growth (bud break, shoot growth, yield) | -0.5? | ALT → Shoot growth (rate / weight): -0.5?; ALT → Yield: -0.5? |
| SUN-HRS → Fungal disease of the young shoot, field (blister blight; small leaf spot) | -1 | SUN-HRS → Blister blight infection (Exobasidium vexans; young shoot, field): -1 |
| SUN-HRS → Flushing & shoot growth (bud break, shoot growth, yield) | +0.5 | SUN-HRS → Yield: +0.5 |
| LEAF-WET → Fungal disease of the young shoot, field (blister blight; small leaf spot) | +1 | LEAF-WET → Blister blight infection (Exobasidium vexans; young shoot, field): +1 |
| SUMMER → Theanine & free amino acids (umami / sweet) | 0± | SUMMER → Theanine: 0± |
| SUMMER → Catechins & polyphenols incl. EGCG (astringency) | +0.5~ | SUMMER → Total catechins: +0.5?; SUMMER → Total polyphenols: +0.5~ |
| SUMMER → Caffeine & theobromine (bitterness) | +0.5~ | SUMMER → Caffeine: +0.5~ |
| WARM-LONG → Theanine & free amino acids (umami / sweet) | -0.5? | TEMP → Theanine: -0.5? |
| WARM-LONG → Catechins & polyphenols incl. EGCG (astringency) | 0± | TEMP → Total catechins: 0± |
| WARM-LONG → Caffeine & theobromine (bitterness) | 0± | TEMP → Caffeine: 0± |
| WARM-LONG → CsDREB17 expression | -0.5~ | TEMP → CsDREB17 expression: -0.5~ |
| WARM-LONG → Photosynthesis (net rate / capacity) | 0± | TEMP → Photosynthesis (net rate / capacity): 0± |
| WARM-LONG → Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break) | 0± | TEMP → Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break): 0± |
| WARM-LONG → Leafhopper pressure (population / feeding / survival) | +1 | TEMP → Leafhopper pressure (population / feeding / survival): +1 |
| WARM-LONG → Anthracnose / brown blight infection (Colletotrichum; mature leaves) | +0.5~ | TEMP → Anthracnose / brown blight infection (Colletotrichum; mature leaves): +0.5~ |
| WARM-LONG → Flushing & shoot growth (bud break, shoot growth, yield) | +0.75 | TEMP → Shoot growth (rate / weight): +0.75; TEMP → Bud break / active flushing (opposite of dormancy): +0.5~; SHORT-DAY → Bud break / active flushing (opposite of dormancy): -0.5~ (sign flipped); SHORT-DAY → Shoot growth (rate / weight): -0.5~ (sign flipped) |
| WATER → Theanine & free amino acids (umami / sweet) | +0.5 | DROUGHT → Theanine: -0.5 (sign flipped); DROUGHT → Free amino acids (total): -0.5~ (sign flipped) |
| WATER → Catechins & polyphenols incl. EGCG (astringency) | 0± | DROUGHT → Total catechins: 0± (sign flipped); DROUGHT → EGCG: 0± (sign flipped); DROUGHT → Total polyphenols: 0± (sign flipped); RAIN → Total catechins: -0.75; RAIN → Total polyphenols: +0.5~ |
| WATER → Flavonol glycosides & anthocyanins | -0.5~ | DROUGHT → Flavonol glycosides: +0.5~ (sign flipped) |
| WATER → Caffeine & theobromine (bitterness) | 0± | DROUGHT → Caffeine: 0± (sign flipped); RAIN → Caffeine: 0± |
| WATER → Green-leaf volatiles (grassy) | -0.5? | DROUGHT → Green-leaf volatiles (grassy): +0.5? (sign flipped) |
| WATER → Floral / honey aroma (terpenes, diendiol I → hotrienol, bound precursors) | 0± | DROUGHT → Terpene volatiles (floral / woody): 0± (sign flipped) |
| WATER → Physical & enzymatic defences (leaf toughness, lignin, wax, callose, PPO) | -0.5~ | DROUGHT → Lignin: +0.5~ (sign flipped) |
| WATER → Chlorophyll content | +0.5~ | DROUGHT → Chlorophyll content: -0.5~ (sign flipped) |
| WATER → Photosynthesis (net rate / capacity) | +1 | DROUGHT → Photosynthesis (net rate / capacity): -1 (sign flipped) |
| WATER → Flushing & shoot growth (bud break, shoot growth, yield) | +0.75 | DROUGHT → Shoot growth (rate / weight): -1 (sign flipped); DROUGHT → Bud break / active flushing (opposite of dormancy): -0.5? (sign flipped); RAIN → Bud break / active flushing (opposite of dormancy): +0.5?; DROUGHT → Yield: -0.5 (sign flipped); RAIN → Shoot growth (rate / weight): +0.75 |
| SOIL-PH → Theanine & free amino acids (umami / sweet) | +0.5~ | SOIL-PH → Free amino acids (total): +0.5~ |
| SOIL-PH → Catechins & polyphenols incl. EGCG (astringency) | 0± | SOIL-PH → Total catechins: 0± |
| SOIL-PH → Caffeine & theobromine (bitterness) | 0± | SOIL-PH → Caffeine: 0± |
| SOIL-PH → Floral / honey aroma (terpenes, diendiol I → hotrienol, bound precursors) | +0.5? | SOIL-PH → Terpene volatiles (floral / woody): +0.5? |
| SOIL-PH → Flushing & shoot growth (bud break, shoot growth, yield) | 0± | SOIL-PH → Shoot growth (rate / weight): 0± |
| SOIL-PH → Soil fertility (organic matter, available N and P) | +0.5~ | SOIL-PH → Soil fertility (organic matter, available N and P): +0.5~ |
| SOIL-FERT → Non-galloylated catechins (C / EC / EGC) | +0.5 | SOIL-FERT → Non-galloylated catechins (C / EC / EGC): +0.5 |
| SOIL-FERT → Theanine & free amino acids (umami / sweet) | +0.5 | SOIL-FERT → Free amino acids (total): +0.5 |
| SOIL-FERT → Catechins & polyphenols incl. EGCG (astringency) | -0.5 | SOIL-FERT → EGCG: -0.5 |
| MONOCROP → Theanine & free amino acids (umami / sweet) | -0.5~ | MONOCROP → Free amino acids (total): -0.5~; MONOCROP → Theanine: -0.5~ |
| MONOCROP → Catechins & polyphenols incl. EGCG (astringency) | -0.5~ | MONOCROP → Total polyphenols: -0.5~ |
| MONOCROP → Flushing & shoot growth (bud break, shoot growth, yield) | -0.5~ | MONOCROP → Shoot growth (rate / weight): -0.5~ |
| MONOCROP → Soil pH (higher; tea range ~3.3–6.5) | -1 | MONOCROP → Soil pH (higher; tea range ~3.3–6.5): -1 |
| N-FERT → Theanine & free amino acids (umami / sweet) | +0.5? | N-FERT → Theanine: +0.5? |
| N-FERT → Catechins & polyphenols incl. EGCG (astringency) | -0.5? | N-FERT → Total polyphenols: -0.5? |
| N-FERT → Chlorophyll content | +0.5? | N-FERT → Chlorophyll content: +0.5? |
| N-FERT → Leafhopper pressure (population / feeding / survival) | +0.5? | N-FERT → Leafhopper pressure (population / feeding / survival): +0.5? |
| PLK-INT → Flushing & shoot growth (bud break, shoot growth, yield) | +1 | PLK-INT → Shoot growth (rate / weight): +1 |
| INTERCROP → Theanine & free amino acids (umami / sweet) | +1 | INTERCROP → Free amino acids (total): +1 |
| INTERCROP → Catechins & polyphenols incl. EGCG (astringency) | +1 | INTERCROP → Total catechins: +1 |
| INTERCROP → Leaf / canopy temperature | -0.5 | INTERCROP → Leaf / canopy temperature: -0.5 |
| INTERCROP → Leafhopper pressure (population / feeding / survival) | -0.5? | INTERCROP → Leafhopper pressure (population / feeding / survival): -0.5? |
| INTERCROP → Fungal disease of the young shoot, field (blister blight; small leaf spot) | +0.5? | INTERCROP → Blister blight infection (Exobasidium vexans; young shoot, field): +0.5? |
| LEGUME → Theanine & free amino acids (umami / sweet) | +0.5 | LEGUME → Free amino acids (total): +0.5 |
| LEGUME → Catechins & polyphenols incl. EGCG (astringency) | -0.25 | LEGUME → Total polyphenols: -0.25 |
| LEGUME → Caffeine & theobromine (bitterness) | -0.5 | LEGUME → Caffeine: -0.5 |
| LEGUME → Soil fertility (organic matter, available N and P) | +0.75 | LEGUME → Soil fertility (organic matter, available N and P): +0.75 |
| ORG-FERT → Theanine & free amino acids (umami / sweet) | +0.5~ | ORG-FERT → Free amino acids (total): +0.5~ |
| ORG-FERT → Caffeine & theobromine (bitterness) | -0.5~ | ORG-FERT → Caffeine: -0.5~ |
| ORG-FERT → Soil pH (higher; tea range ~3.3–6.5) | +0.5~ | ORG-FERT → Soil pH (higher; tea range ~3.3–6.5): +0.5~ |
| FROST-PROT → Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break) | -0.5? | FROST-PROT → Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break): -0.5? |
| REMOVAL → Catechins & polyphenols incl. EGCG (astringency) | +0.5? | PRUNE → Total catechins: +0.5? |
| REMOVAL → Caffeine & theobromine (bitterness) | +0.5? | PRUNE → Caffeine: +0.5? |
| REMOVAL → Leafhopper pressure (population / feeding / survival) | -0.5? | PRUNE → Leafhopper pressure (population / feeding / survival): -0.5? |
| REMOVAL → Fungal disease of the young shoot, field (blister blight; small leaf spot) | 0± | PRUNE → Blister blight infection (Exobasidium vexans; young shoot, field): +0.5?; PLUCK → Blister blight infection (Exobasidium vexans; young shoot, field): -0.5? |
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
| FROST → Theanine & free amino acids (umami / sweet) | -0.75? | FROST → Free amino acids (total): -0.75? |
| FROST → Catechins & polyphenols incl. EGCG (astringency) | +0.5? | FROST → Total polyphenols: +0.5? |
| FROST → Flushing & shoot growth (bud break, shoot growth, yield) | -0.75 | FROST → Yield: -0.75; FROST → Bud break / active flushing (opposite of dormancy): -0.5? |
| AMINO → Leafhopper pressure (population / feeding / survival) | +0.5? | FREE-AA → Leafhopper pressure (population / feeding / survival): +0.5? |
| CATECHIN → Leafhopper pressure (population / feeding / survival) | -0.5? | POLYPHEN → Leafhopper pressure (population / feeding / survival): -0.5? |
| CATECHIN → Anthracnose / brown blight infection (Colletotrichum; mature leaves) | -0.5~ | CATECH → Anthracnose / brown blight infection (Colletotrichum; mature leaves): -0.5~ |
| FLAV-GLY → Anthracnose / brown blight infection (Colletotrichum; mature leaves) | -0.5~ | ANTHO → Anthracnose / brown blight infection (Colletotrichum; mature leaves): -0.5~ |
| ALKALOID → Anthracnose / brown blight infection (Colletotrichum; mature leaves) | -0.5~ | CAFF → Anthracnose / brown blight infection (Colletotrichum; mature leaves): -0.5~ |
| DEFENCE → Leafhopper pressure (population / feeding / survival) | -0.5? | THICK → Leafhopper pressure (population / feeding / survival): -0.5? |
| ANTHRAC → Catechins & polyphenols incl. EGCG (astringency) | -0.75 | ANTHRAC → EGCG: -0.75 |
| ANTHRAC → Flavonol glycosides & anthocyanins | +1 | ANTHRAC → Anthocyanins: +1; ANTHRAC → Flavonol glycosides: +0.5~ |
| ANTHRAC → Caffeine & theobromine (bitterness) | 0± | ANTHRAC → Caffeine: 0±; ANTHRAC → Theobromine: -0.5~ |
| ANTHRAC → Jasmonic acid | +1 | ANTHRAC → Jasmonic acid: +1 |
| ANTHRAC → Physical & enzymatic defences (leaf toughness, lignin, wax, callose, PPO) | +0.5~ | ANTHRAC → Callose: +0.5~ |
| ANTHRAC → Flushing & shoot growth (bud break, shoot growth, yield) | -0.75 | ANTHRAC → Yield: -0.75 |
| GREY-BLT → Catechins & polyphenols incl. EGCG (astringency) | +1 | GREY-BLT → EGCG: +1 |
| GREY-BLT → Flavonol glycosides & anthocyanins | -1 | GREY-BLT → Flavonol glycosides: -1 |
| GREY-BLT → Caffeine & theobromine (bitterness) | +1 | GREY-BLT → Caffeine: +1 |
| GREY-BLT → Salicylic acid | +0.5? | GREY-BLT → Salicylic acid: +0.5? |
| SHOOT-DIS → Non-galloylated catechins (C / EC / EGC) | +0.75 | BLISTER → Non-galloylated catechins (C / EC / EGC): +0.5; LEAFSPOT → Non-galloylated catechins (C / EC / EGC): +0.75 |
| SHOOT-DIS → Soluble sugars in the plucked shoot | +0.75 | BLISTER → Soluble sugars in the plucked shoot: +0.75; LEAFSPOT → Soluble sugars in the plucked shoot: +0.5 |
| SHOOT-DIS → Theanine & free amino acids (umami / sweet) | -1 | BLISTER → Free amino acids (total): -0.5; BLISTER → Theanine: -0.5; LEAFSPOT → Free amino acids (total): -0.75; LEAFSPOT → Theanine: -1 |
| SHOOT-DIS → Catechins & polyphenols incl. EGCG (astringency) | -0.75 | BLISTER → Total catechins: -0.5; BLISTER → EGCG: -0.75; LEAFSPOT → Total catechins: -0.25; LEAFSPOT → EGCG: -0.5~ |
| SHOOT-DIS → Caffeine & theobromine (bitterness) | -0.5 | BLISTER → Caffeine: -0.5; LEAFSPOT → Caffeine: -0.5~ |
| SHOOT-DIS → Green-leaf volatiles (grassy) | -1 | BLISTER → Green-leaf volatiles (grassy): -1 |
| SHOOT-DIS → Total volatiles (overall aroma load) | -1 | BLISTER → Total volatiles (overall aroma load): -0.75; LEAFSPOT → Total volatiles (overall aroma load): -1 |
| SHOOT-DIS → Floral / honey aroma (terpenes, diendiol I → hotrienol, bound precursors) | -0.75 | LEAFSPOT → Terpene volatiles (floral / woody): -0.75 |
| SHOOT-DIS → Jasmonic acid | +0.5? | BLISTER → Jasmonic acid: +0.5? |
| SHOOT-DIS → Salicylic acid | +0.5? | BLISTER → Salicylic acid: +0.5? |
| SHOOT-DIS → Flushing & shoot growth (bud break, shoot growth, yield) | -0.75 | BLISTER → Yield: -0.75 |
| GROWTH → Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break) | +0.5? | BUDBREAK → Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break): +0.5? |
| GROWTH → Soluble sugars in the bud | -0.5~ | BUDBREAK → Soluble sugars in the bud: -0.5~ |

---
Generated by `scripts/compact_matrix.py` from `nodes.csv`, `edges.csv` and `groups.csv`.
