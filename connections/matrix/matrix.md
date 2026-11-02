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
| **±** | Sources disagree | Scored 0 downstream; a value beside the ± is the side the evidence leans to (verdicts in `connections/graph/conflicts.md`) |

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
| SA | Salicylic acid | signal |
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
| SOIL-PH | Soil pH (higher; tea range ~3.3–6.5) | soil |
| SOIL-FERT | Soil fertility (organic matter, available N and P) | soil |
| MONOCROP | Years of continuous tea monoculture (soil sickness) | soil |
| ASSAMICA | Assam-type genotype (var. assamica, large leaf; vs China type / var. sinensis) | genotype |
| ALBINO | Albino / yellow-leaf cultivar (chlorophyll-deficient shoots; vs green leaves) | genotype |
| PURPLE | Purple-leaf cultivar (anthocyanin-rich shoots) | genotype |
| NO-CAF | Theobromine-type genotype (caffeine-free relatives: cocoa tea, wild Camellia) | genotype |
| N-FERT | Nitrogen fertilisation (more) | management |
| PRUNE | Pruning | management |
| PLUCK | Plucking (removing the shoot tip) | management |
| PLK-INT | Plucking interval (longer) | management |
| INTERCROP | Tree intercropping | management |
| LEGUME | Legume intercropping / green manure (soybean, vetch) | management |
| ORG-FERT | Organic instead of chemical fertiliser (long-term) | management |
| FROST-PROT | Frost protection (fans / wind machines) | management |
| SUMMER | Summer harvest (vs spring) | harvest |
| AUTUMN | Autumn harvest (vs spring) | harvest |
| LATE-SPR | Later pick within the spring flush (weeks after the first pluck) | harvest |
| COARSE | Coarser plucking standard (bud + 3–4 leaves instead of bud + 1–2) | harvest |
| STEMS | Stems (internodes) kept in the plucked leaf | harvest |
| MACHINE | Machine harvesting (non-selective cutter) instead of hand plucking | harvest |
| WITHER | Withering degree / time (more moisture loss) | processing |
| SUN-WITHER | Sun or light withering (vs indoor) | processing |
| OXID | Oxidation extent in black-tea fermentation (longer, more oxygen) | processing |
| FERM-TEMP | Fermentation temperature (higher, ~20–35 °C) | processing |
| DRYING | Drying / firing (black tea) | processing |
| FIX | Fixing (kill-green: pan, drum or steam heat) | processing |
| TOSS | Tossing and resting (oolong zuoqing) | processing |
| YELLOW | Yellowing (menhuang: damp-heat heaping of yellow tea) | processing |
| ROAST | Roasting (oolong re-firing over charcoal or in an oven) | processing |
| PILE-FERM | Microbial pile fermentation (wodui; ripe pu-erh and dark tea, ~30–60 days) | storage |
| FLOWERING | Golden-flower fermentation of Fu brick tea (Eurotium / Aspergillus cristatum) | storage |
| AGE-RAW | Years of storage: raw pu-erh, white and other unfermented teas | storage |
| AGE-RIPE | Years of storage: ripe pu-erh and dark teas (already fermented) | storage |
| SHELF | Months on the shelf (green tea, sealed) | storage |
| STORE-T | Warmer storage (green tea; room / 40 °C vs refrigerated / frozen) | storage |
| ALK-W | Brewing-water alkalinity / pH (bicarbonate) | brewing |
| HARD-W | Brewing-water hardness and minerals (Ca, Mg, dissolved solids) | brewing |
| IRON-W | Iron in brewing water | brewing |
| BREW-T | Brewing-water temperature (hotter; ~60–100 °C) | brewing |
| STEEP | Steeping time (longer) | brewing |
| LEAF-RATIO | Leaf-to-water ratio (more leaf per cup) | brewing |
| RESTEEP | Later infusions of the same leaves (re-steeping) | brewing |
| COLD-BREW | Cold brewing (hours in cold water instead of a hot steep) | brewing |
| BAG | Tea bag (broken leaf) instead of loose leaf | brewing |
| POT-STEEL | Chrome-steel instead of porcelain teapot | brewing |
| POT-CLAY | Purple-clay (zisha / Yixing) teapot | brewing |
| FLUSH | New flush growing over older leaves | plant-state |
| LEAF-AGE | Leaf age (lower position on the shoot) | plant-state |
| CHL | Chlorophyll content | plant-state |
| PHOTOSYN | Photosynthesis (net rate / capacity) | plant-state |
| BUDBREAK | Bud break / active flushing (opposite of dormancy) | plant-state |
| THICK | Leaf thickness / toughness | plant-state |
| FROST | Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break) | plant-state |
| TREE-AGE | Tree age (old or ancient trees vs young bushes) | plant-state |
| FREE-AA | Free amino acids (total) | taste |
| POLYPHEN | Total polyphenols | taste |
| CATECH | Total catechins | taste |
| ANTHO | Anthocyanins | taste |
| CAFF | Caffeine | taste |
| PPO | Polyphenol oxidase activity | defence |
| LEAF-TEMP | Leaf / canopy temperature | physiology |
| OLD-LEAF | Overwintering-leaf share of canopy photosynthesis | physiology |
| ANTHRAC | Anthracnose / brown blight infection (Colletotrichum; mature leaves) | pest |
| BLISTER | Blister blight infection (Exobasidium vexans; young shoot, field) | pest |
| LEAFSPOT | Small leaf spot infection (Didymella segeticola; young shoot, field) | pest |
| GREY-BLT | Grey blight infection (Pestalotiopsis-like fungi; wounded mature leaves) | pest |
| BUD-SUGAR | Soluble sugars in the bud | phenology |

## Matrix

Rows are effects, columns are causes. Blank = no link found in the sources read.

<div style="overflow-x:auto">

| Effect ↓ / Cause → | SHADE | HI-LIGHT | UV-B | LH-SHORT | LH-LONG | DAMAGE | WOUND | NEROL | JA | ABA | ZEATIN | GA | DREB17 | SA | FARNES | DIENDIOL | TEMP | HEAT | CHILL | HUMID | DROUGHT | RAIN | MONSOON | SHORT-DAY | ALT | SUN-HRS | LEAF-WET | SOIL-PH | SOIL-FERT | MONOCROP | ASSAMICA | ALBINO | PURPLE | NO-CAF | N-FERT | PRUNE | PLUCK | PLK-INT | INTERCROP | LEGUME | ORG-FERT | FROST-PROT | SUMMER | AUTUMN | LATE-SPR | COARSE | STEMS | MACHINE | WITHER | SUN-WITHER | OXID | FERM-TEMP | DRYING | FIX | TOSS | YELLOW | ROAST | PILE-FERM | FLOWERING | AGE-RAW | AGE-RIPE | SHELF | STORE-T | ALK-W | HARD-W | IRON-W | BREW-T | STEEP | LEAF-RATIO | RESTEEP | COLD-BREW | BAG | POT-STEEL | POT-CLAY | FLUSH | LEAF-AGE | CHL | PHOTOSYN | BUDBREAK | THICK | FROST | TREE-AGE | FREE-AA | POLYPHEN | CATECH | ANTHO | CAFF | PPO | LEAF-TEMP | OLD-LEAF | ANTHRAC | BLISTER | LEAFSPOT | GREY-BLT | BUD-SUGAR |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **Free amino acids (total)** | +0.5~ |  |  |  | -1 |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  | -0.5~ |  |  |  | +0.25± |  |  | +0.5~ | +0.5 | -0.5~ | -0.5 | +0.75 |  |  | +0.5 | -0.75 |  |  | +1 | +0.5 | +0.5~ |  | -0.5 | -0.5 | -0.5 | -0.25 | +0.75 |  | +0.5 |  | 0 |  | -0.75 | +0.5 | +0.5~ |  | -0.75 | -1 | -0.75 | -0.75 | -0.5 |  |  |  |  |  | +0.25~ |  | +0.5~ | 0 |  |  |  | +0.25~ |  |  | -0.75 |  |  |  | -0.75? | 0± |  |  |  |  |  |  |  |  |  | -0.5 | -0.75 |  |  |
| **Total polyphenols** | -0.5~ |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0± | +0.5~ |  |  |  |  |  |  |  | -0.5~ |  | -0.75 |  |  | 0± |  |  |  |  | -0.25 |  |  | +0.5~ | +0.25± |  | -0.25 |  |  |  |  | -0.75 | -0.5 |  |  |  |  |  | -1 | -0.25 | -0.5~ | -0.75 |  |  |  |  |  | +0.5 | +0.25 | +0.5~ | -0.5~ | -0.5 |  | +0.25 |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  | +0.25~ |  |  |  |  |  |  |
| **Theanine** | +0.5~ |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  | -0.5? | -0.75 | -0.25± |  | -0.5 |  |  |  | -0.25± |  |  |  |  | -0.5~ | 0 | +1 |  |  | +0.5 | -0.5~ |  |  |  |  |  |  | -0.75 | -0.5± | -0.5~ |  | +1 | -0.5~ | -0.5± |  |  |  | -0.75 |  |  |  | -1 |  | -0.75 |  |  |  |  |  |  |  | 0 | +0.5 |  | -0.75 |  |  |  |  |  | -0.5~ | -0.75 |  |  |  |  | 0± |  |  |  |  |  |  |  |  |  | -0.5 | -1 |  |  |
| **Total catechins** | -0.5~ | -0.25 | +0.5~ |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  | -0.25 |  | -0.5? |  | -0.5± | -0.75 |  |  | -0.5 |  |  | 0± |  |  | +0.75 | -0.75 |  |  | -0.5~ | +0.5? |  |  | +1 |  |  |  | +0.5 |  |  |  |  | -1 | -0.25 |  | -1 | -0.75 |  |  |  | -0.5~ | -0.25 | -1 |  |  |  | -0.5~ | -0.25~ | -1 | -1 | -0.25 | +0.5 | +0.5~ |  |  |  |  |  |  |  | -0.5? | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5 | -0.25 |  |  |
| **EGCG** | -0.5~ | -0.25 | +0.5~ |  | +0.5~ | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5± |  |  |  | -0.25± |  |  |  | -0.5 |  | +0.5± | -0.75 |  |  |  | +0.5 |  |  |  |  |  |  | +0.75 |  | +0.75 |  |  |  |  |  | -1 |  |  | 0 | -0.25 |  |  | -1 | -0.75 | -0.5~ | -0.75 |  |  | -1 | -1 |  |  |  |  | 0± | -0.5± |  |  |  |  | -0.5~ |  | +1 |  |  |  | -0.5 |  |  |  |  |  | -0.5? |  |  | -0.75 | -0.75 | -0.5~ | +1 |  |
| **Non-galloylated catechins (C / EC / EGC)** |  | -0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5 |  | +0.5± |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5 |  |  |  |  |  |  |  |  | -1 |  |  |  |  |  | -0.5 | +0.75 |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5 | +0.75 |  |  |
| **Flavonol glycosides** | -0.5~ |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  | +0.5~ |  |  |  |  |  |  |  |  |  | +0.75 | +0.75~ |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  | -0.75 | -0.5~ |  | -0.25 |  |  |  |  | -0.5~ |  | -0.25 |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  | -1 |  |
| **Anthocyanins** |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +1 |  |  |  |  |
| **Caffeine** | +0.5~ |  |  |  | 0 |  |  |  |  |  |  |  |  |  |  |  | -0.25± |  |  |  | -0.5± | -0.75 |  |  | -0.5 |  |  | 0± |  |  | 0 | -0.5± |  | -1 | +0.25 | +0.5? |  | -0.25 |  | -0.5 | -0.5~ |  | 0± | +0.25± | +0.25 | -0.75 | -0.25 |  | +0.25 |  |  |  |  |  | 0 | -0.25~ | 0 | 0± | 0 | 0 | -0.25 |  |  | 0± |  |  | +0.5 | +0.75 | +0.5~ | -0.5± | -0.75 | +0.5 | +0.25 |  |  | -0.5~ |  |  |  |  |  | 0± |  |  |  |  |  |  |  |  | 0± | -0.5 | -0.5~ | +1 |  |
| **Soluble sugars in the plucked shoot** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  | 0± |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.75 | +0.5 |  |  |
| **Theobromine** |  |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ | -1 |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5~ |  |  |  |  |
| **Theaflavins (orange, 'bright' black-tea pigment)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0± | -1 |  |  | +0.5~ |  | -0.5 | 0± |  |  |  |  |  |  |  |  | +0.75 |  |  |  |  |  | +0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |
| **Thearubigins (red-brown black-tea pigment)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.75~ | -0.5 |  |  |  |  |  | 0± |  | +0.5~ | +1 |  |  |  |  |  | +0.75 |  |  |  |  |  | +0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |
| **Theabrownins (dark brown polymers)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.75~ | 0± |  |  |  |  |  | +1 |  | +0.5~ | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **α-farnesene** |  |  |  | +1 |  |  | +0.5~ |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  | -1~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Diendiol I** |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Terpene volatiles (floral / woody)** |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0± |  | -0.25± |  |  |  | +0.75 |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5~ | -0.5 |  | -0.5 |  |  | +0.5± | +0.25 |  |  |  | -1 | +0.5~ |  | -0.5~ |  |  | -0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.75 |  |  |
| **Hotrienol (formed in processing)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0± |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Green-leaf volatiles (grassy)** |  |  |  |  |  | +0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.25± |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5 |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -1 |  |  |  |
| **Bound aroma precursors (glycosides)** | +0.5~ |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Total volatiles (overall aroma load)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0± |  |  |  |  |  |  |  |  |  | -1 |  |  |  |  |  |  |  |  |  | 0± | 0± | 0± | +0.5~ | 0± |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.75 | -1 |  |  |
| **Aged / woody / stale aroma (methoxybenzenes, cedrol, linalool oxides)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +1 |  | +1 | +0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Browning / darkening of the infusion** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5 | +1 |  | +0.75~ |  |  |  | +1 | +0.75 |  | +0.5 |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Haze, tea cream and surface film (scum)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Jasmonic acid** |  |  |  |  | 0 |  | +0.5~ | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +1 | +0.5? |  |  |  |
| **Zeatin (cytokinin)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **CsDREB17 expression** |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Salicylic acid** |  |  |  |  | +0.5~ |  | 0 | 0 |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  | +0.75 |  |
| **Glutathione** |  |  |  |  | -1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Polyphenol oxidase activity** |  |  |  |  |  | +0.5? |  | +0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Callose** |  |  |  | +0.5~ |  |  |  | +0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |
| **Lignin** |  |  |  |  |  |  |  | +0.5 |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Cuticular wax alkanes** |  |  |  |  | +0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Chlorophyll a/b ratio** | -0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Leaf / canopy temperature** | -0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Overwintering-leaf share of canopy photosynthesis** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Chlorophyll content** | +0.5~ | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5 |  |  | -0.5~ |  |  | -0.5 |  |  |  |  |  |  |  | -1 |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5~ |  |  |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Photosynthesis (net rate / capacity)** | +0.5~ | -1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0± | -1 |  |  | -1 |  |  | -0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  |  |  |  |  |
| **Bud break / active flushing (opposite of dormancy)** |  |  |  |  |  |  |  |  |  | -0.5? | +0.5~ | +0.5? | -0.5 |  |  |  | +0.5~ |  |  |  | -0.5? | +0.5? |  | -0.5 |  |  |  |  |  |  |  |  |  |  |  | +0.5~ | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |
| **Leaf thickness / toughness** |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.75 |  |  |  |  |  |  |  | +0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0± |  | -0.75 |  |  |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Visible leaf damage (hopperburn)** |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Leafhopper pressure (population / feeding / survival)** | -0.5? |  |  |  |  |  |  | -0.75 |  |  |  |  |  |  |  |  | +1 | -1 |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? | -0.5? |  |  | -0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  | +0.5? | -0.5? |  |  |  |  |  |  |  |  |  |  |  |
| **Anthracnose / brown blight infection (Colletotrichum; mature leaves)** |  |  |  |  |  |  |  | -0.75 |  |  |  |  |  |  |  |  | +0.5~ | -1~ |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5~ | -0.5~ | -0.5~ |  |  |  |  |  |  |  |  |
| **Blister blight infection (Exobasidium vexans; young shoot, field)** |  |  | -0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -1 |  | +1 |  |  |  |  | +0.5? | -1 | +1 |  |  |  |  |  |  |  |  | +0.5? | -0.5? |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Grey blight infection (Pestalotiopsis-like fungi; wounded mature leaves)** |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Soluble sugars in the bud** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Shoot growth (rate / weight)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.75 |  |  |  | -1 | +0.75 |  | -0.5~ | -0.5? |  |  | 0± |  | -0.5~ |  |  |  |  |  |  |  | +1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.25 |  |  |  |  |  |  |  |  |  |  | +0.25 |  |  |  |  |  |
| **Yield** |  |  |  |  | -0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5 |  | -0.25 |  | -0.5? | +0.5 |  |  |  |  |  |  |  |  | +0.5 | +0.5? |  | -0.75 |  |  |  |  |  |  |  |  |  | -1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.75 |  |  |  |  |  |  |  |  |  | -0.75 | -0.75 |  |  |  |
| **Temperature (warmer; within ~12–30 °C)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Heat stress (> 35 °C)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Relative humidity (higher)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.25? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Soil pH (higher; tea range ~3.3–6.5)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -1 |  |  |  |  | -0.5 |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Soil fertility (organic matter, available N and P)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  | +0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Coarser plucking standard (bud + 3–4 leaves instead of bud + 1–2)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Stems (internodes) kept in the plucked leaf** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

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
| SHADE → Chlorophyll a/b ratio | -0.5 | A | S1 | niu2025 Fig 1C; herrera2022 Fig 2 | Made tea: a/b ≈ 2.5 in shade-grown matcha and gyokuro vs ≈ 3.5 in other green teas (−29 %, log2 −0.49); field: sig. lower after 5 days of 85 % shade (niu2025) |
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
| LH-SHORT → Callose | +0.5~ | B | B11 | chen2020 Fig 8c | Leafhopper infestation (15 adults per plant, leaves taken after 12 h) induced callose ('basal and TLH-induced callose contents'); (E)-nerolidol raised it further; size only in the figure |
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
| DAMAGE → Polyphenol oxidase activity | +0.5? | C | B5 | scott2020 citing Liao 2019 | Damage raises polyphenol oxidase activity, which oxidises catechins to theaflavins and thearubigins (claimed) |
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
| ABA → Bud break / active flushing (opposite of dormancy) | -0.5? | C | F6 | hao2017 Introduction; tang2023 Fig 8 & Discussion | Literature: ABA is high in dormant buds and holds them dormant (hao2017, cited). tang2023: ABA content rose at bud break while ABA-signalling genes were down-regulated; sprouting tracked the zeatin:ABA ratio, not ABA content |
| ZEATIN → Bud break / active flushing (opposite of dormancy) | +0.5~ | B | F6 | tang2023 Fig 8 | Sig. higher in bud-break buds |
| GA → Bud break / active flushing (opposite of dormancy) | +0.5? | C | F6 | tang2023 & hao2017 | Claimed (GA3 releases dormant buds) |
| DREB17 → Bud break / active flushing (opposite of dormancy) | -0.5 | A | F7 | liu2023 | QTL explains 16.4 % of flush timing (r ≈ 0.40); higher in late cultivars |
| SA → Grey blight infection (Pestalotiopsis-like fungi; wounded mature leaves) | -0.5~ | B | FG10 | hu2022-ugt Fig 4 | CsUGT87E7-silenced leaves held less SA and SA glucose ester after infection and grew larger lesions at 4 and 7 dpi; size in figure |
| FARNES → Salicylic acid | +0.5~ | B | B10 | wang2019 Fig 6 | In neighbouring undamaged leaves; size only in figure |
| DIENDIOL → Hotrienol (formed in processing) | +0.5? | C | B2 | scott2020 citing Kawakami 1995 & Cho 2007 | Conversion during processing, claimed |
| TEMP → Theanine | -0.5? | C | HT1 | liu2022-env §3.3; li2018-ht Introduction | Review: 30/27 °C lowers theanine; spring tea highest, declines as it warms |
| TEMP → Total catechins | -0.25 | A | HT3 | zhang2014-sh Table 2; ahmed2019 §Temperature vs liu2022-env §3.3 | 2–4 °C cooler under the same 80 % shade: catechin ×1.14, EC ×1.08, EGCG ×1.05, GCG ×1.04, so warmer leaves carry 4–12 % less; flavonol glycosides go the other way (zhang2014-sh, Longjing 43, summer). 3 of 4 studies: warmer → fewer catechins (ahmed2019). Review: 30/27 °C for 2 d raises catechins and polyphenols (liu2022-env) |
| TEMP → Caffeine | -0.25± | A | HT3 | zhang2014-sh Table 2; ahmed2019 §Temperature vs liu2022-env §3.3 | 2–4 °C cooler under the same shade: caffeine ×1.03, so warmer about −3 % (zhang2014-sh). Lee 2010 (via ahmed2019): warm-grown green tea lower caffeine. Review: 30/27 °C raises caffeine (liu2022-env) |
| TEMP → CsDREB17 expression | -0.5~ | B | F7 | liu2023 Fig 1I | Low temperature induces; size only in figure |
| TEMP → Photosynthesis (net rate / capacity) | 0± | C | S6 | decosta2007 | Pn at 17 °C = 21 % of 28 °C, but another study: Pn 37 % higher at 20 °C than at 30 °C |
| TEMP → Bud break / active flushing (opposite of dormancy) | +0.5~ | C | F4 | hao2017; decosta2007; kimura2021 Fig 8 | Winter dormancy when minimum < 13 °C for ≥ 6 weeks; in a phenology model run on 1981–2020 temperatures, initial budburst advanced 0.18–0.33 d/yr in Japanese tea areas (kimura2021) |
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
| CHILL → Free amino acids (total) | +0.5~ | B | FR5 | cheng2023 Fig 2D; samarina2020 Fig 5; liu2022-env §3.3 | Several amino acids ≥ 2× in the cold-tolerant cultivar only (arginine ×11.9 vs the sensitive one, cheng2023); 0 to +2 °C for 7 d: Ser, Leu, Val, Gly, Thr, Met ×3.2–5.3 in the frost-tolerant cultivar, Ser and Met ×3.3–4.0 in the sensitive one (samarina2020; theanine not measured); review: total amino acids rise |
| CHILL → Theanine | -0.25± | C | FR5 | zheng2016 Fig 7B; wang2025-th §3.1 vs liu2022-env §3.3 & §4.2 | Theanine-pathway genes mixed under cold: GS down, ADC up (zheng2016). Review: theanine synthesis works best at 15–25 °C; low temperature raises CsFd-GOGAT and lowers theanine, and root-to-bud transport is weakest in winter (wang2025-th). Review claim: cold pre-treatment enhances umami (liu2022-env) |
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
| DROUGHT → Total catechins | -0.5± | A | DR1 | wang2016-dr Table 1 vs ahmed2019 §Water stress | Severe PEG drought 5 d: 7 catechins −29.6 % (derived, log2 −0.51). Review: 7 of 10 studies phenolics ↑; short drought ↑, extended ↓. The field spring-drought crop (up to 2× the monsoon crop, ahmed2014a) is scored on rain_after_drought |
| DROUGHT → EGCG | -0.5± | A | DR1 | wang2016-dr Table 1 vs ahmed2014b Fig 4 | PEG 5 d: 59.8 → 36.5 mg/g, −39 % (−68 % at 2 d). Greenhouse low water (6 weeks): no effect. The field spring-drought crop (ahmed2014a) is scored on rain_after_drought |
| DROUGHT → Flavonol glycosides | +0.5~ | A | DR3 | wang2016-dr Fig 2; gu2020 Fig 1; liu2022-env §3.2 | Total flavonoids sig. ↑ (FLS, FNS genes up); glycosylflavonoids ↑; sizes in figures |
| DROUGHT → Caffeine | -0.5± | A | DR1 | wang2016-dr Table 1; ahmed2014b Fig 3 vs liu2022-env §3.2 | PEG drought −32 % (log2 −0.56); greenhouse low water (4–8 % soil moisture, 6 weeks) lowest methylxanthines. Review: mild ↑, severe ↓. The field spring-drought crop (ahmed2014a) is scored on rain_after_drought |
| DROUGHT → Terpene volatiles (floral / woody) | -0.25± | A | DR4 | liu2024-md Table 1; liu2022-env §3.2 vs wu2025 §3.2.3 | Mild field drought (20 d without irrigation, soil water 55 %): linalool OAV −50 % (Fuding Dabai) and −5 % (Wuniuzao), geraniol −3 % and −24 %, sesquiterpenes down, linalool oxides up (liu2024-md, fresh leaves). Review: terpene synthases down, volatile terpenes ↓ (liu2022-env). Review claim: linalool, geraniol ↑ (wu2025); Cao 2007 (via ahmed2019): most aroma compounds at 54 % field capacity |
| DROUGHT → Green-leaf volatiles (grassy) | -0.25± | A | DR4 | liu2024-md Table 1 vs liu2022-env §3.2 | Mild field drought: (Z)-3-hexenol OAV 1.7 → not detected (Fuding Dabai), (Z)-3-hexenyl acetate 1.6 → 0.25 (Wuniuzao); green and grassy notes weaker, only 2-hexenal higher (liu2024-md, fresh leaves). Review: LOX, HPL, ADH up; green-leaf and benzenoid volatiles ↑ (liu2022-env) |
| DROUGHT → Lignin | +0.5~ | B | DR3 | gu2020 Fig 1 | Lignin content ↑ after 96 h without water; size in figure |
| DROUGHT → Chlorophyll content | -0.5~ | A | DR2 | wang2016-dr Fig 1C | Decreased rapidly at 2 and 5 d; size in figure |
| DROUGHT → Photosynthesis (net rate / capacity) | -1 | C | — | decosta2007 citing Anandacoomaraswamy 1996 | Pmax 9.3 → 0.7 (susceptible), 6.5 → 2.3 (tolerant) |
| DROUGHT → Bud break / active flushing (opposite of dormancy) | -0.5? | C | F4 | decosta2007 | Water stress accumulates dormant buds |
| DROUGHT → Shoot growth (rate / weight) | -1 | C | F3 | decosta2007 citing Stephens & Carr 1993 | 3-leaf shoot 130 → 15 mm (also unfertilised); cycle 75 → 180 d |
| DROUGHT → Yield | -0.5 | C | DR5 | gu2020 Introduction | Drought cuts tea production 14–33 % and raises plant mortality 6–19 % (log2 −0.22 to −0.58) |
| RAIN → Total polyphenols | +0.5~ | A | DR6 | ahmed2014a Fig 5 | Total phenolics (Folin) and antioxidant activity ↑ while individual catechins ↓ |
| RAIN → Total catechins | -0.75 | A | DR6 | ahmed2014a Fig 3 & Discussion | Monsoon crop vs spring-drought crop: individual catechins up to 50 % lower (Yunnan, 1,800 m) |
| RAIN → Caffeine | -0.75 | A | DR6 | ahmed2014a Fig 4 | Field: methylxanthines up to 50 % lower after monsoon onset, as the leaves grow fast (dilution). The greenhouse water-level study (ahmed2014b) is scored on drought |
| RAIN → Bud break / active flushing (opposite of dormancy) | +0.5? | C | F4 | decosta2007 citing Fordham | Synchronised 'rush crop' |
| RAIN → Shoot growth (rate / weight) | +0.75 | A | DR6 | ahmed2014a Fig 2 | Leaf length and weight up to +50 % (log2 0.58). The greenhouse water-level study (ahmed2014b) is scored on drought |
| MONSOON → Yield | -0.25 | A | DR7 | boehm2016 Abstract | China 1980–2011: +1 % daily monsoon rain → −0.18 to −0.26 % yield; +1 % later retreat → −0.48 to −0.54 % (elasticities, judged weak per unit) |
| SHORT-DAY → Chlorophyll content | -0.5 | A | F4 | hu2024-photo Table 2 | Chlorophyll a + b 0.699 vs 0.838 mg/g FW at 12 vs 16 h (−17 %, log2 −0.26) |
| SHORT-DAY → Photosynthesis (net rate / capacity) | -0.5 | A | F4 | hu2024-photo Fig 2C | Net photosynthesis 20.7 % higher at 16 h than at 12 h days (log2 −0.27 for the shorter day) |
| SHORT-DAY → Bud break / active flushing (opposite of dormancy) | -0.5 | A | F4 | hu2024-photo Table 1; decosta2007; hao2017 | 12 h vs 16 h days: first leaf 16 vs 12 days after the start (rate −25 %, log2 −0.42), albino 'HuangKui' seedlings, constant PPFD; threshold claim ≈ 11 h 15 min |
| SHORT-DAY → Shoot growth (rate / weight) | -0.5~ | C | F4 | decosta2007 | Growth depressed below ≈ 11 h |
| ALT → Free amino acids (total) | +0.25± | A | TE3 | chen2026-lsy Fig S2 vs wu2025 §3.2.4 | Lushan first pick: 25.4, 39.4 and 33.4 mg/g at low, mid and high altitude (peak at 600–800 m; +32 % at the top); second pick 31.7, 32.3 and 27.0 mg/g (−15 % at the top) (chen2026-lsy). Review claim: more amino acids at altitude (wu2025) |
| ALT → Theanine | -0.25± | A | TE3 | ren2025-alt Fig 4A vs su2019 Table 1 | −58 % at 623 vs 396 m in Fenghuang Dancong; the authors tie it to lower soil potassium at the top (ren2025-alt). Lu'an: 1.00 vs 1.05 % (−4 %); minor amino acids (Val, Leu, Ile, Phe) lower at higher sites (su2019) |
| ALT → Total catechins | -0.5 | A | TE3 | chen2014-alt Table 1; ren2025-alt Fig 4A; chen2026-lsy Fig 3; wu2025 §3.2.4 vs su2019 Table 1; ahmed2019 §Temperature | Taiwan oolong, one cultivar, 170 → 1,600 m: infusion catechins 5.12 → 2.58 mM (−50 %; −35 % from 200 to 1,300 m) (chen2014-alt). Fenghuang Dancong at 396, 518 and 623 m: highest at 518 m, lowest at 623 m (ren2025-alt). Lushan first pick: fall from 100–300 to 1,000–1,200 m; second pick peaks at 600–800 m (chen2026-lsy). Review: fewer at altitude (wu2025). Lu'an inner-mountain tea +11 % (su2019); Wei 2011 (via ahmed2019) more at elevation |
| ALT → EGCG | -0.25± | A | TE3 | chen2014-alt Table 1 vs su2019 Table 1; ren2025-alt Fig 4A | Taiwan oolong 170 → 1,600 m: EGCG 1.92 → 0.67 mM (−65 %), and less galloylation (chen2014-alt). Inner (higher) vs outer mountain Lu'an guapian: 9.28 vs 7.93 %, +17 % (su2019). Fenghuang Dancong 396–623 m: no significant change (ren2025-alt) |
| ALT → Caffeine | -0.5 | A | TE3 | ren2025-alt Fig 4A; chen2026-lsy Fig 3; wu2025 §3.2.4 | −24.8 % at 623 vs 396 m (Fenghuang Dancong, ren2025-alt); falls with altitude in the Lushan first pick, peaks at 600–800 m in the second (chen2026-lsy); review claim (wu2025) |
| ALT → Terpene volatiles (floral / woody) | +0.75 | A | S12 | wang2022-dancong Table 1 | Linalool 422 → 701 µg/g (×1.66, log2 0.73), geraniol ×1.24; 110 m vs 730 m, oolong |
| ALT → Hotrienol (formed in processing) | +1 | A | S12 | wang2022-dancong Table 1 | Hotrienol 1,100 → 2,664 µg/g (×2.42, log2 1.28); 110 m vs 730 m |
| ALT → Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break) | +1 | A | FR1 | wang2021b Fig 11 | Median spring-frost frequency rises from the lowest (< 100 m) to 68.4 % at 1,600 m (2003–2020) |
| ALT → Blister blight infection (Exobasidium vexans; young shoot, field) | +0.5? | C | FG6 | han2024 Results; chen2026-bb Introduction | Observed mainly above 1,000 m in Sichuan; worst outbreaks in high-elevation gardens of Guizhou, Sichuan, Yunnan |
| ALT → Shoot growth (rate / weight) | -0.5? | C | F3 | decosta2007 citing Squire 1993 | Slower extension, longer cycle |
| ALT → Yield | -0.5? | C | TE3 | hajiboland2017 §Requirements citing Carr & Stephens 1992 | Lower-elevation tea out-yields higher-elevation tea under good management |
| SUN-HRS → Blister blight infection (Exobasidium vexans; young shoot, field) | -1 | C | FG6 | sen2020 §6 & han2024 citing Visser 1961 | 3.5 h of sunshine per day over 5 days is enough to keep the disease at a satisfactory level (absolute threshold, judged strong) |
| SUN-HRS → Yield | +0.5 | A | DR7 | boehm2016 Abstract | −1 % solar radiation in the previous season → −0.55 to −0.86 % yield (elasticity, judged moderate) |
| LEAF-WET → Blister blight infection (Exobasidium vexans; young shoot, field) | +1 | C | FG6 | chaliha2021 §1.3; han2024 citing Visser 1961 & Baby 2002 | 11 h of leaf wetness is critical, maximum infection at 13 h (absolute threshold, judged strong) |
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
| ASSAMICA → Free amino acids (total) | -0.5 | A | CV1 | huang2023 Table 1 | Arg 1.21 vs 1.70, Gln 1.80 vs 3.29 mg/g lower in var. assamica; sum of five main amino acids −16 % (derived) |
| ASSAMICA → Theanine | 0 | A | CV1 | huang2023 Table 1 | var. sinensis 13.90 vs var. assamica 12.33 mg/g, n.s. (339 accessions, two years) |
| ASSAMICA → Total catechins | +0.75 | A | CV1 | sabhapondit2012 Table 1 | Same garden (Tocklai, Assam): Assam type 231 vs China type 157 mg/g (+47 %), Cambod 202; yu2020 also higher C, EC, ECG in var. assamica |
| ASSAMICA → EGCG | +0.5± | A | CV1 | sabhapondit2012 Table 1 vs yu2020 §Metabolite signatures | Assam type ~127 vs China type ~84 mg/g (+51 %, derived) in one garden; yu2020 (136 Chinese accessions): EGCG 'stable among groups' |
| ASSAMICA → Non-galloylated catechins (C / EC / EGC) | +0.5± | A | CV1 | yu2020 Table 3 vs sabhapondit2012 Table 1 | var. assamica: catechin ×6, EC ×2, GC ×2.3 (yu2020); EGC higher in var. sinensis (yu2020) but ×1.9 higher in Assam type (sabhapondit2012) |
| ASSAMICA → Flavonol glycosides | +0.75 | A | CV1 | yu2020 Table 3 | Rutin ×4–8, quercetin 3-O-glucoside ×2.5–6, kaempferol rutinoside ×2.5–9 in var. assamica (136 accessions). Older reports cited by sabhapondit2012 (§1, refs 17–18) say these glycosides are absent or in traces in Assam type; not measured there |
| ASSAMICA → Caffeine | 0 | A | CV1 | yu2020 Fig 4f | No significant difference among the five genetic groups; caffeine is fixed by domestication |
| ASSAMICA → Theobromine | +0.5~ | B | CV1 | yu2020 Fig 4c | Enriched in the var. assamica group (heatmap), similar in group 2 |
| ALBINO → Free amino acids (total) | +0.75 | A | CV2 | li2019-xx Table 1 | 67.43 vs 38.74 mg/g (×1.74); polyphenol : amino-acid ratio 2.41 vs 7.31 |
| ALBINO → Total polyphenols | -0.75 | A | CV2 | li2019-xx Table 1 | 162.16 vs 283.04 mg/g (−43 %) |
| ALBINO → Theanine | +1 | A | CV2 | li2019-xx Table 1 | Xiaoxueya albino leaf 23.38 vs green leaf 8.40 mg/g (×2.8); higher also in Zhonghuang 2, Yu-Jin-Xiang, Anji Baicha (figures). Albino 3rd vs green 2nd leaf of the same shoot |
| ALBINO → Total catechins | -0.75 | A | CV2 | li2019-xx Table 1 | 94.71 vs 151.34 mg/g (−37 %); lower also in Yu-Jin-Xiang and Zhonghuang 2 (figures) |
| ALBINO → EGCG | -0.75 | A | CV2 | li2019-xx Table 1 | 47.13 vs 89.55 mg/g (−47 %); ECG 8.44 vs 19.79; non-galloylated catechins no clear trend |
| ALBINO → Flavonol glycosides | +0.75~ | B | CV2 | liu2017 Fig 2 | Quercetin 'tremendously higher' in pale Yu-Jin-Xiang leaves than in green Shu-Cha-Zao; flux diverted from catechins to flavonols |
| ALBINO → Caffeine | -0.5± | A | CV2 | li2019-xx Table 1 vs liu2017 Fig 2 | Xiaoxueya 24.34 vs 34.29 mg/g (−29 %); Yu-Jin-Xiang: caffeine unchanged vs green cultivar |
| ALBINO → Theobromine | -1 | A | CV2 | li2019-xx Table 1 | 0.61 vs 1.80 mg/g (×0.34) |
| ALBINO → Chlorophyll content | -1 | A | CV2 | wang2014-ch §Results, Fig 1C | Yellow cultivar Zhonghuang 2: chlorophyll a ~14 %, b ~20 % of green Longjing 43; li2019-xx, liu2017, li2016-ab the same direction |
| PURPLE → Anthocyanins | +1 | A | CV3 | hu2020 Table 3 | Purple hybrid B-2: 1,315 µg/g FW total anthocyanins (12 compounds), highest of five lines; the purple colour is anthocyanin |
| NO-CAF → Caffeine | -1 | A | CV4 | ying2023 Fig 1a; zeng2022 Table 3 | 26 of 32 C. ptilophylla plants had no caffeine; C. gymnogyna 0 %, C. sinensis var. pubilimba 0.15 % mean, vs 2–5 % in ordinary tea |
| NO-CAF → Theobromine | +1 | A | CV4 | ying2023 Fig 1a; zeng2022 Table 3 | Theobromine 27–61 mg/g in caffeine-free C. ptilophylla vs 2.4–4.3 mg/g in C. sinensis (cited); > 90 % of purine alkaloids in wild relatives |
| N-FERT → Free amino acids (total) | +0.5 | A | TE8 | chen2021-ltn Table 3; cai2024-n §3.2.3 | Total free amino acids ×2.3 at 225 and ×3.1 at 450 kg N/ha after 10 years (chen2021-ltn); one autumn +13 to +21 % (cai2024-n). Scored by the field-season gain |
| N-FERT → Total polyphenols | 0± | A | TE8 | benti2022 Table 1; cai2024-n §3.1.3 & §3.2.3; wu2025 §3.1.1 | ∩: +6 % at 300 kg N/ha across 5 clones (benti2022, r = 0.39); +7 % summer and +15 % autumn, lower again at 450 kg N/ha (cai2024-n); review claim that N deficiency raises polyphenols (wu2025) |
| N-FERT → Theanine | +0.5 | A | TE8 | chen2021-ltn Table 3; cai2024-n §3.2.4; wu2025 §4.2 | 10 years in a nitrogen-poor soil: ×2.25 at 225 and ×3.0 at 450 kg N/ha (chen2021-ltn); one autumn +21 to +36 % (cai2024-n), summer −7.5 %; review claim (wu2025). Scored by the field-season gain |
| N-FERT → Total catechins | -0.5~ | B | TE8 | chen2021-ltn Fig 3A | Total catechins, EGCG, ECG, GC and C fell step by step from 0 to 450 kg N/ha; EC, EGC, CG unchanged; phenol–ammonia ratio −51 to −78 %. One season: −3 to +10 % (cai2024-n) |
| N-FERT → Caffeine | +0.25 | A | TE8 | benti2022 Table 2 | +24 % at 300 kg N/ha across 5 clones (log2 0.31; r = 0.58); scored down: one season −5 to +7 % (cai2024-n), no change after 10 years (chen2021-ltn) |
| N-FERT → Chlorophyll content | +0.5~ | B | TE8 | chen2021-ltn Fig 1A; decosta2007 citing Krishnapillai 1986 | Chlorophyll a and b sig. higher at 225 and 450 kg N/ha after 10 years (figure); one season +7 % in summer, −7 % in autumn (cai2024-n); claim (N with K) |
| N-FERT → Leafhopper pressure (population / feeding / survival) | +0.5? | C | B12 | kanu2025 §5.4 | Review claim |
| N-FERT → Yield | +0.5 | A | TE8 | dufitumukiza2020 Table 1; cai2024-n §3.1.1 & §3.2.1; chen2021-ltn Tables 1–2 | 0 → 300 kg N/ha over 8 years: +35 to +54 % at Kitabi, little response on Mulindi peat (dufitumukiza2020); one season +10 to +35 % summer, +59 to +104 % autumn (cai2024-n); pools in a N-poor soil ×4.4 in spring (chen2021-ltn) |
| N-FERT → Soil pH (higher; tea range ~3.3–6.5) | -0.5 | A | TE8 | ombori2020 Table 3 | 0 → 300 kg N/ha: topsoil pH 4.19 → 3.82 (−0.37 units, mean of 7 East African sites; absolute change, judged moderate) |
| PRUNE → Free amino acids (total) | -0.75 | A | HV10 | li2022-unprune §3.2 | Pruned 7.22 vs unpruned 11.05 mg/g (×0.65, log2 −0.61); same plantations, 11 years apart in management |
| PRUNE → Theanine | -0.5~ | A | HV10 | li2022-unprune Fig 3A | Theanine significantly higher in unpruned trees; size in figure |
| PRUNE → Total catechins | +0.5? | C | F12 | wu2025 §4.3 | Review claim |
| PRUNE → EGCG | +0.5 | A | HV10 | li2022-unprune §3.2 | Pruned 21.6–24.5 vs unpruned 17.7–19.6 mg/g (≈ +23 %, derived) |
| PRUNE → Flavonol glycosides | +0.5~ | B | HV10 | li2022-unprune Fig 6B | 27 flavonoids incl. kaempferol and flavone glycosides > 2-fold higher in pruned bushes (relative MS) |
| PRUNE → Caffeine | +0.5? | C | F12 | wu2025 §4.3 | Review claim |
| PRUNE → Zeatin (cytokinin) | +0.5~ | B | F12 | zhang2021-ipt Fig 5B–E | trans-Zeatin and its riboside sig. higher in internode, stem node and axillary bud 8 days after pruning; size in figure |
| PRUNE → Bud break / active flushing (opposite of dormancy) | +0.5~ | B | F12 | zhang2021-ipt Fig 5A | The axillary bud below the cut grew out within 16 days (cv. LJ43, second pruning); size in figure |
| PRUNE → Leafhopper pressure (population / feeding / survival) | -0.5? | C | B12 | kanu2025 §5.4 | Review claim |
| PRUNE → Blister blight infection (Exobasidium vexans; young shoot, field) | +0.5? | C | FG7 | chaliha2021 §1.3 | Review: severe incidence after pruning, from the flush of tender shoots |
| PRUNE → Yield | +0.5? | C | HV10 | li2022-unprune Introduction | Claim: yield falls once bushes are left to grow into trees, while price rises |
| PLUCK → Bud break / active flushing (opposite of dormancy) | +0.5? | C | F1 | decosta2007 | Removes apical dominance |
| PLUCK → Blister blight infection (Exobasidium vexans; young shoot, field) | -0.5? | C | FG7 | sen2020 §7.1; chaliha2021 §1.4.1 | Review: hard plucking removes the tender tissue the fungus needs |
| PLK-INT → Caffeine | -0.25 | C | HV8 | aaqil2023 Table 2 | 5 → 11 day rounds: 4.4 → 3.81 % (−13 %); tasters 'very good' → 'fair' |
| PLK-INT → Leaf thickness / toughness | +0.75 | C | HV8 | aaqil2023 Table 2 | Crude fibre 6.7 → 10.15 % (log2 0.60) |
| PLK-INT → Shoot growth (rate / weight) | +1 | C | F1 | decosta2007 citing Tanton 1979 | 7 → 14 d doubles shoot biomass (log2 1.0) |
| PLK-INT → Yield | -0.75 | A | HV8 | dufitumukiza2020 Table 1 & Fig 3 | 7 → 21-day rounds over 8 years, clone TRFK 6/8, no N: 2,272 → 1,368 kg made tea/ha at Kitabi (−40 %, log2 −0.73), 1,649 → 957 at Mulindi (−42 %); significant every year |
| INTERCROP → Free amino acids (total) | +1 | C | S12 | wu2025 §5 (ref 124) | +50–212 % |
| INTERCROP → Total catechins | +1 | C | S12 | wu2025 §5 (ref 124) | +92–242 %; soil N/P/K +41–230 % confounds |
| INTERCROP → Leaf / canopy temperature | -0.5 | C | S12 | wu2025 §5 (ref 124) | Canopy −5.5 °C (absolute change, judged moderate) |
| INTERCROP → Leafhopper pressure (population / feeding / survival) | -0.5? | C | B12 | wu2025 §4.1 | Review claim (more natural enemies) |
| INTERCROP → Blister blight infection (Exobasidium vexans; young shoot, field) | +0.5? | C | FG7 | sen2020 §7.1; chaliha2021 §1.3 | Review: shade trees are lopped at monsoon onset to let sun in and cut incidence. tibpromma2021 claims shade trees mitigate pests and diseases in general |
| INTERCROP → Temperature (warmer; within ~12–30 °C) | -0.5? | C | S12 | wu2025 §5 citing ref. 124 | Tea–forest intercropping (medium density): canopy −5.5 °C |
| INTERCROP → Relative humidity (higher) | +0.25? | C | S12 | wu2025 §5 citing ref. 124 | Canopy humidity +6.6 % |
| LEGUME → Free amino acids (total) | +0.5 | A | TE5 | huang2022 Fig 2f | Soybean intercrop (period II): +20.7 % (log2 0.27); highest with vetch + Bacillus BM1 inoculation |
| LEGUME → Total polyphenols | -0.25 | A | TE5 | huang2022 Fig 2d | −11.6 % (log2 −0.18) |
| LEGUME → Caffeine | -0.5 | A | TE5 | huang2022 Fig 2e | −23.8 % (log2 −0.39) |
| LEGUME → Soil fertility (organic matter, available N and P) | +0.75 | A | TE5 | huang2022 Fig 2b/c | SOM +63.9 % (log2 0.71), total N +43.1 % (log2 0.52) |
| ORG-FERT → Free amino acids (total) | +0.5~ | A | TE5 | lin2019 Fig 1 | Long-term organic vs chemical fertiliser: amino acids sig. higher (Fujian white-tea garden) |
| ORG-FERT → Caffeine | -0.5~ | A | TE5 | lin2019 Fig 1 | Chemical fertiliser gave sig. more caffeine; polyphenols n.s. |
| ORG-FERT → Soil pH (higher; tea range ~3.3–6.5) | +0.5~ | A | TE5 | lin2019 Table 2 | Soil pH sig. higher under organic fertiliser; soil Cd, Pb, Cu and leaf Cd, Pb, As lower |
| FROST-PROT → Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break) | -0.5? | C | FR6 | xu2021 Discussion; kimura2021 §2.2 | Wind breaks the night-time inversion of radiation frost; fans are run below 3 °C. A wind machine raised the canopy top by 1.6–2.0 °C within 20 m on a −3.3 °C night (sun2020-fan); injury not measured |
| SUMMER → Free amino acids (total) | -0.5 | A | HV1 | zhu2023 Table 2; liu2023-yh9 Table S2; ye2022 Table 1 | Fresh leaf ×0.69 (zhu2023); −9 % in 42 paired commercial black teas (liu2023-yh9); ns to −8 % (ye2022) |
| SUMMER → Total polyphenols | +0.5~ | A | HV1 | zhang2020 Fig 2D; liu2023-yh9 Table S2 | Highest in summer for most Mississippi cultivars; +11 % in 42 paired black teas (higher in 26 of 42) |
| SUMMER → Theanine | -0.75 | A | HV1 | gong2020 Fig 6b; zhu2023 Tables 1–2; zhang2020 Table 5 | Spring → summer ×0.56 (gong2020, Xinyang, HPLC) and ×0.55 (zhu2023, derived: theanine share × total amino acids). Exception: Mississippi, 9 cultivars mixed (zhang2020) |
| SUMMER → Total catechins | +0.5 | A | HV1 | gong2020 Fig 4b; zhu2023 Table 2; liu2023-yh9 Table S3 | ×1.34 (gong2020), ×1.54 (zhu2023), ×1.28 in 42 paired black teas (liu2023-yh9) |
| SUMMER → EGCG | +0.75 | A | HV1 | gong2020 Fig 4b | 98 → 140 mg/g, ×1.42 (log2 0.51) |
| SUMMER → Caffeine | 0± | A | HV1 | zhang2020 Fig 2C; ye2022 Table 1 vs gong2020 Fig 5b; liu2023-yh9 Table S3 | Up in all 9 Mississippi cultivars (zhang2020) and +13 to +33 % in Guangdong black tea (ye2022); no change in Xinyang (gong2020); −10 % in 42 paired commercial black teas (liu2023-yh9) |
| SUMMER → Terpene volatiles (floral / woody) | -0.5~ | B | HV4 | wang2022-hl Table 2 | Geraniol not detected in summer (0.43 % in spring), phenethyl alcohol 6.9 → 1.3 %, β-ionone lowest; relative peak areas only. Summer aroma scored lowest |
| SUMMER → Heat stress (> 35 °C) | +0.75 | B | HV1 | zhu2023 | August canopy 39–40 °C from 10:00 to 14:00 (Hefei), inside the heat-stress range (> 35 °C); see harvest.md cross-link 1 |
| AUTUMN → Free amino acids (total) | -0.5 | A | HV2 | yin2022 Table 1; huang2025 Table 2; zhang2022-wt Fig 3B | −7 % (Xinyang Maojian green tea, 4 dates per season); −16 % and −33 % (Sichuan white buds; 'autumn' = August); lower in Sep–Oct white peony and Shou Mei in three years (zhang2022-wt) |
| AUTUMN → Total polyphenols | +0.25± | A | HV2 | huang2025 Table 2 vs zhang2022-wt Fig 3D | +28 % and +31 % (two cultivars; August, huang2025). Lower in Sep–Oct white teas in three years (zhang2022-wt) |
| AUTUMN → Theanine | -0.5± | A | HV2 | gong2020 Fig 6b vs zhang2020 Table 5 | 114 → 12 mg/g (×0.10) in Xinyang, where September shoots were coarse (gong2020); but fall was the theanine peak in 7 of 9 cultivars in Mississippi (zhang2020) |
| AUTUMN → Caffeine | +0.25± | A | HV2 | huang2025 Table 2; yin2022 Table 1 vs zhang2022-wt Fig 3C | +35 % and +32 % (white buds; 'autumn' = August, huang2025); +4 % (green tea, Sep–Oct, yin2022). Lower in autumn (Sep–Oct) white peony and Shou Mei in three years (zhang2022-wt) |
| AUTUMN → Soluble sugars in the plucked shoot | -0.5 | A | HV2 | huang2025 Table 2 | Soluble sugar −28 % and −19 % (log2 −0.48, −0.30) |
| AUTUMN → Terpene volatiles (floral / woody) | -0.5 | A | HV4 | yin2022 Table 2; huang2025 Table 3 | Geraniol −57 % (yin2022) and halved (huang2025); (Z)-jasmone ×0.13–0.24; linalool unchanged in both |
| AUTUMN → Hotrienol (formed in processing) | 0± | B | HV4 | zheng2025 Fig 1C vs wang2022-hl Table 2 | Higher in spring Tieguanyin (zheng2025) but ×11 in autumn Laoshan green tea (relative %, wang2022-hl) |
| AUTUMN → Total volatiles (overall aroma load) | 0± | B | HV4 | huang2025 Fig 3 vs zheng2025 §2.4; wang2022-hl | −25 to −31 % in autumn white tea (huang2025) but higher in autumn Tieguanyin (266 products, zheng2025) and more alcohols in autumn Laoshan green tea (wang2022-hl) |
| LATE-SPR → Free amino acids (total) | -0.5 | A | HV3 | yin2022 §3.1 | 24 Mar → 20 Apr: 2.01 → 1.66 % (−17 %, log2 −0.28) |
| LATE-SPR → Theanine | -0.5~ | B | HV3 | li2019-th Fig 5B | Bud theanine peaks around 23 March and falls by 13 April in most of 13 cultivars; late-sprouting cultivars still rising; size in figure |
| LATE-SPR → EGCG | +0.75 | A | HV3 | yin2022 §3.1 | 4.53 → 6.79 % (+50 %, log2 0.58) |
| LATE-SPR → Caffeine | +0.25 | A | HV3 | yin2022 §3.1 | 3.32 → 3.74 % (+13 %) |
| COARSE → Free amino acids (total) | -0.25 | A | HV6 | liu2026-tender Fig 2D; hu2026 Fig 1C | Bud + 2 vs bud + 1 leaf: −11 % (liu2026-tender); −6 %, ns (hu2026) |
| COARSE → Total polyphenols | -0.25 | A | HV6 | hu2026 Fig 1A; liu2026-tender Fig 2E | Bud + 2 vs bud + 1 leaf: −13 % (hu2026), −19 % (liu2026-tender) |
| COARSE → Caffeine | -0.75 | C | HV6 | aaqil2023 Table 2; hu2026 Fig 1I; wu2023-kucha Table 2 | Bud + 2 → bud + 4 leaves: 2.11 → 1.29 % (×0.61, review table of Kenyan data). Primary: 1 → 2 leaves −16 % (hu2026); bud → 4th leaf −25 % (wu2023-kucha) |
| COARSE → Terpene volatiles (floral / woody) | -0.5 | C | HV6 | aaqil2023 Table 2 | Floral Group II volatiles (linalool, geraniol) 6.94 → 5.06 (−27 %) from bud + 2 to bud + 4 leaves |
| COARSE → Green-leaf volatiles (grassy) | +0.25 | C | HV6 | aaqil2023 Table 2 | Grassy Group I volatiles 4.63 → 5.23 (+13 %); flavour index 1.50 → 0.97 |
| COARSE → Leaf thickness / toughness | +0.75 | C | HV6 | aaqil2023 Table 2 | Crude fibre 10.2 → 14.9 % (log2 0.54) |
| STEMS → Free amino acids (total) | +0.75 | A | HV6 | paiva2020 Table 5 | With stem 43.8 vs 22.4 mg/g (×1.95, log2 0.96) |
| STEMS → Theanine | +1 | A | HV6 | paiva2020 Table 5; wu2023-kucha Table 2 | Stem 17.0 vs leaves 2.3–2.7 mg/g; bud + 2 leaves + stem 10.6 vs 2.7 mg/g without (×3.9) (paiva2020). Stem 28.1 vs leaves 11–14 mg/g (wu2023-kucha) |
| STEMS → Caffeine | -0.25 | A | HV6 | huang2024-stem Table 2; zhang2022-stem Fig 4; wu2023-kucha Table 2 vs paiva2020 Table 2 | Large-leaf yellow tea: stems 15.6 vs leaves 31.2 mg/g, so the whole tea has 26.9 mg/g against 31.2 for leaves alone (−14 %) (huang2024-stem). Stems lower than leaves in Lu'an Guapian (zhang2022-stem) and the poorest part in Jianghua Kucha, 21.2 mg/g (wu2023-kucha). Outlier: stem 51.5 mg/g, the richest part (paiva2020, Azores) |
| MACHINE → Theanine | -0.5~ | B | HV7 | zhou2024-mech Fig 4A | Among the top-10 sensory markers, lower in low-grade products; size not given |
| MACHINE → Total catechins | -1 | B | HV7 | zhou2024-mech §2.1; aaqil2023 Table 1 | Catechins among metabolites ≥ 50 % lower in 53 machine- vs 132 hand-picked Tieguanyin (relative MS; same site, same 5 days). Hand-held shears only −1 to −3 % (aaqil2023, citing Ravichandran 1998) |
| MACHINE → Flavonol glycosides | -0.75 | B | HV7 | zhou2024-mech Fig 4B | Quercetin, kaempferol and myricetin glycosides and rutin ≥ 1.5-fold lower; the top markers of the sensory decline |
| MACHINE → Overwintering-leaf share of canopy photosynthesis | -0.5~ | B | HV7 | pathiranage2023 Table 1 | Cutters take maintenance foliage: coarse leaf 7–15 % of the machine crop vs 0.01 % by hand |
| MACHINE → Yield | -1 | A | HV7 | pathiranage2019 Table 2; pathiranage2023 Table 1 | Motorised harvester vs hand plucking: 5,143 → 1,910 kg made tea/ha/yr (−63 %, log2 −1.43; pathiranage2019); three harvesters −46 to −54 % over one year (pathiranage2023) |
| MACHINE → Coarser plucking standard (bud + 3–4 leaves instead of bud + 1–2) | +0.5? | C | HV7 | liu2026-pick | Reciprocating cutters take broken shoots and old leaves with the tip (review) |
| MACHINE → Stems (internodes) kept in the plucked leaf | +0.5? | C | HV7 | liu2026-pick | Cutters take stems with the leaf (review) |
| WITHER → Free amino acids (total) | +0.5 | A | PR1 | chen2020-wi Table 1; shan2023 Table 1 | Black tea: sum of free amino acids 10.9 → 14.4 mg/g after withering (+32 %, derived); Phe ×39, Leu ×34, Ile ×27 from protein breakdown. Green tea: 3.19 → 3.72 % at 70 % moisture (+17 %) |
| WITHER → Theanine | -0.5± | A | PR1 | chen2020-wi Table 1; cheng2022-wrky Fig 4; wang2022-wo Fig 5 vs shan2023 Table 2 | Water loss drives theanine hydrolysis: 24 h withering 13.9 → 6.4 mg/g (−54 %), unchanged in shoots kept in water (cheng2022-wrky, Longjing 43); black tea 6.87 → 5.28 mg/g (−23 %, chen2020-wi); lower after solar than after indoor withering (wang2022-wo, oolong). Brief green-tea spreading (Longjing, 0.5 → 11.5 h): ×1.16 (shan2023) |
| WITHER → Total catechins | -0.25 | A | PR1 | ntezimana2021 Table S2 (text) | 13.47 → 11.69 mg/g from 4 to 12 h withering (−13 %); green tea: no clear change (shan2023) |
| WITHER → Flavonol glycosides | -0.5~ | B | PR1 | deng2022-wt Fig 2; Table S3 | White tea, 30 h: main flavonoid glycosides fall while their aglycones rise (glycosidases) |
| WITHER → Caffeine | +0.25 | A | PR1 | deka2021 Fig 5 | +3 to +18 % during withering (76–78 → 68–70 % water); ×1.09–1.27 by the finished black tea |
| WITHER → Terpene volatiles (floral / woody) | +0.5± | A | PR1 | ntezimana2021 Table 3; wu2023-sw Table 1 | ∩: linalool 2.20 → 3.55 µg/g at 10 h (+61 %), then 2.53 at 12 h; sun-withered black tea best at 66–69 % moisture. Quality scores also ∩ (81.3 → 86.9 → 84.6) |
| SUN-WITHER → Terpene volatiles (floral / woody) | +0.25 | A | PR2 | wu2022-wt Table 1 | White tea, sun vs indoor withering: linalool 9.5 → 11.1, geraniol 30.0 → 35.3 (+17–18 %); flavour-dilution factor ×4; panel: more floral |
| OXID → Free amino acids (total) | 0 | A | PR3 | jiang2025 §3.3; chen2020-wi Table 1 | Oxygen treatment: 3.03 vs 2.97 %, n.s.; normal fermentation −13 % (13.4 → 11.7 mg/g, derived) |
| OXID → Total polyphenols | -0.75 | A | PR3 | jiang2025 §3.3 | Extra oxygen 0 → 3 h during fermentation: tea polyphenols 12.52 → 6.72 % (−46 %) |
| OXID → Total catechins | -1 | A | PR3 | deka2021 Fig 3; chen2023-ox; jiang2025 | CTC black tea: total catechins −96 % from fresh leaf to black tea (deka2021); catechins oxidise with first-order kinetics, k 0.15–0.49 (GCG, GC, EGC fastest); oxygen-limited (k vs O2 R² > 0.95) |
| OXID → EGCG | -1 | A | PR3 | deka2021 Fig 3 | EGCG −97 % from fresh leaf to black tea; −78 to −91 % from CTC to 40 min of fermentation |
| OXID → Flavonol glycosides | -0.25 | A | PR3 | chen2023-ox §3 | Flavonol glycosides mostly oxidise far slower (rutin k 0.04, quercetin-3-glucoside 0.02 vs catechins 0.15–0.49), so they carry through into black tea |
| OXID → Theaflavins (orange, 'bright' black-tea pigment) | 0± | B | PR3 | zhu2022-fe Fig 4a; jiang2025 Fig 5; deka2021 Fig 4a | ∩: theaflavins peak after ~3.5 h (25 °C) and then fall as they convert to thearubigins and theabrownins; extra oxygen raised them; CTC: peak at 20 min, then −13 to −36 % by 40 min (deka2021) |
| OXID → Thearubigins (red-brown black-tea pigment) | +0.75~ | B | PR3 | jiang2025 Fig 5; zhu2022-fe Fig 4b | Most pronounced increase with oxygen; keep rising through fermentation at 25–30 °C |
| OXID → Theabrownins (dark brown polymers) | +0.75~ | B | PR3 | zhu2022-fe Fig 4c; jiang2025 Fig 5 | Rise through fermentation, fastest at 35 °C |
| FERM-TEMP → Total polyphenols | -0.5 | A | PR4 | li2024-ft Table 1 | 9.24 → 7.30 % (−21 %) |
| FERM-TEMP → Total catechins | -0.75 | A | PR4 | li2024-ft Table 1 | 2.19 → 1.44 % (−34 %) |
| FERM-TEMP → Theaflavins (orange, 'bright' black-tea pigment) | -1 | A | PR4 | li2024-ft Table 1 | 20 → 30 °C: 0.31 → 0.13 % (−58 %); also lower at 35 °C late in fermentation (zhu2022-fe) |
| FERM-TEMP → Thearubigins (red-brown black-tea pigment) | -0.5 | A | PR4 | li2024-ft Table 1 | 7.14 → 5.30 % (−26 %) |
| FERM-TEMP → Theabrownins (dark brown polymers) | 0± | A | PR4 | li2024-ft Table 1 vs zhu2022-fe Fig 4c | 7.36 vs 7.36 %, unchanged 20–30 °C (li2024-ft); rise faster at 35 °C (zhu2022-fe) |
| DRYING → Free amino acids (total) | -0.75 | A | PR5 | chen2020-wi Table 1 | Black tea: 11.7 → 6.8 mg/g (−42 %, derived); amino acids consumed by Maillard / Strecker reactions |
| DRYING → Theanine | -0.75 | A | PR5 | chen2020-wi Table 1 | Black tea: 4.62 → 2.56 mg/g (−45 %) in the drying step; fresh leaf → black tea −63 % |
| FIX → Free amino acids (total) | +0.5 | A | GREEN1 | xue2023 Table 1; gui2023-steam §3.2 | Umami amino acids 14.96 → 19.66 (roller), 23.58 (steam + hot air), 25.77 mg/g (light-wave) (+31 to +72 %); steaming raised most amino acids and peptides (gui2023-steam) |
| FIX → EGCG | 0 | B | SIX1 | li2023-six Differential metabolites | EGCG did not change significantly through green-tea processing, whose defining step is fixing: the enzymes die before catechins can oxidise |
| FIX → Terpene volatiles (floral / woody) | -1 | A | GREEN1 | yin2022-xm Table 1 | Linalool 39,634 → 4,265 µg/L (−89 %), β-ocimene −95 %, (E)-nerolidol −40 % in the fixing step (200 °C, 120 s) |
| FIX → Total volatiles (overall aroma load) | -1 | A | GREEN1 | yin2022-xm Table 1 | Xinyang Maojian: 163,857 → 38,960 µg/L across the fixing step (−76 %, derived); green tea keeps 27 % of the shoot's volatiles overall |
| TOSS → Free amino acids (total) | +0.5~ | B | OOLONG1 | li2024-tgy Fig 4; hu2023-jgy Fig 6C | Protein-derived amino acids climb to a peak just before fixing (valine, serine, threonine); glutamate falls |
| TOSS → EGCG | -0.25 | A | OOLONG1 | lin2016-shake Table 1 | EGCG +17.4 % in the fresh leaf relative to the end of the tossing phase → −15 % (derived); dips after each shaking, recovers during the rest |
| TOSS → Non-galloylated catechins (C / EC / EGC) | -0.5 | A | OOLONG1 | lin2016-shake Table 1 | EGC +47.2 % in the fresh leaf relative to the end → −32 %; EC −4 % (derived) |
| TOSS → Caffeine | 0 | A | OOLONG1 | hu2023-jgy Alkaloids | Caffeine, theobromine and theophylline: no significant change through oolong processing |
| TOSS → Theaflavins (orange, 'bright' black-tea pigment) | +0.5~ | B | OOLONG1 | li2024-tgy Fig 4; hu2023-jgy Other compounds | Rise after the 1st tossing, peak at the 3rd, then fall during the long rest and fixing |
| TOSS → α-farnesene | +0.5~ | B | OOLONG1 | zheng2022-wound Fig 1C | α-Farnesene rises sharply ~40 min after wounding (turnover), with indole, ocimene and (E)-nerolidol |
| TOSS → Terpene volatiles (floral / woody) | +0.5~ | B | OOLONG1 | lin2016-shake Fig 5; zheng2022-wound Fig 1C | Floral alcohols (geraniol, linalool and oxides) above the fresh-leaf level at the end of tossing; ocimene, (E)-nerolidol and α-farnesene burst ~40 min after each wounding |
| TOSS → Jasmonic acid | +1 | A | OOLONG1 | hu2023-jgy Organic acids | Jasmonic acid ×10.7 and dihydrojasmonic acid ×40.2 vs fresh leaf; peak at the 3rd tossing |
| YELLOW → Total catechins | -0.5~ | B | YELLOW1 | fan2022-yl Fig 2A; li2023-six | From 208.9 mg/g at 0 h to the lowest level after 13 h (figure); EGCG fell in yellowing in the six-type model |
| YELLOW → Flavonol glycosides | -0.5~ | B | YELLOW1 | fan2022-yl Fig 2A | Flavones and flavonol glycosides 10.59 mg/g at 0 h, falling with yellowing time (figure) |
| YELLOW → Caffeine | -0.25~ | B | YELLOW1 | fan2022-yl Fig 2A | Alkaloids 42.43 mg/g at 0 h, falling with yellowing time (figure) |
| YELLOW → Chlorophyll content | -0.5~ | B | YELLOW1 | wu2025-yt Fig 2i–j; sun2024-gy (citing Yu 2019) | Sealed yellowing (Pingyang Huangtang): chlorophylls lower and pheophytins higher than in green tea, more so at higher yellowing temperature (HPLC, figure); the bright-yellow liquor is attributed to this breakdown |
| ROAST → Free amino acids (total) | -0.75 | A | OOLONG2 | liu2021-wuyi Tables 1 and 3 | HPLC total −35 to −64 %; ninhydrin −18 to −32 %; umami aspartate, glutamate and theanine −34 to −65 % |
| ROAST → Theanine | -1 | A | OOLONG2 | liu2021-wuyi Table 3; cao2021-roast Table 1 | −52 to −80 % from light to moderate or full roast (e.g. 5.49 → 1.08 mg/g); 3.73 → 0.72 mg/g (−81 %) in 1 h at 130 °C |
| ROAST → Total catechins | -0.25 | A | OOLONG2 | liu2021-wuyi Table 2; cao2021-roast Table 1 | Total catechins 13–17 % below the peak at full roast; EGC −15 % while GC +61 % (cao2021-roast) |
| ROAST → Caffeine | 0 | A | OOLONG2 | liu2021-wuyi Table 1; cao2021-roast Table 1 | Within ±20 % (highest at moderate roast); 24.6–25.5 mg/g, n.s. (cao2021-roast) |
| ROAST → Theaflavins (orange, 'bright' black-tea pigment) | -0.5 | A | OOLONG2 | liu2021-wuyi Table 1 | Full roast keeps 71–80 % of the light-roast level (−20 to −29 %) |
| ROAST → α-farnesene | -1~ | B | OOLONG2 | cao2021-roast Fig S1 | α-Farnesene undetectable after 1 h at 130 °C (unchanged at 105 °C) |
| ROAST → Terpene volatiles (floral / woody) | -0.5~ | B | OOLONG2 | cao2021-roast Fig S1; sheibani2016 Table 1 | Unchanged at 105 °C; at 130 °C (E)-nerolidol falls sharply and α-farnesene disappears; 120 °C for 6 h cut nerolidol and geraniol |
| ROAST → Browning / darkening of the infusion | +0.5 | A | OOLONG2 | cao2021-roast Fig 2B; liu2021-wuyi | Infusion L* r = −0.95, a* r = 0.999 with roasting time; yellowish → reddish from Maillard products (tea pigments unchanged) |
| PILE-FERM → Free amino acids (total) | -1 | A | ST1 | ma2017-ss Table 1; chen2026-rp; li2018-dark Fig 1 | 2.52 → 0.62 % (×0.25); decreased in all four lines of chen2026-rp; primary dark tea −48 % in 12 h of piling (li2018-dark) |
| PILE-FERM → Total polyphenols | -1 | A | ST1 | ma2017-ss Table 1; wang2023-pe Fig 2; li2018-dark Fig 1 | 37.9 → 10.6 % in 35 days (×0.28, ma2017-ss); 21.6 → 10.6 % in 36 days (×0.49, wang2023-pe); primary dark tea −32 % in 12 h (li2018-dark) |
| PILE-FERM → Total catechins | -1 | A | ST1 | ma2017-ss Table 1; chen2026-rp Table S1 | All catechins to trace levels; EGC and EC rise briefly (day 7) from hydrolysis of galloylated catechins, then fall |
| PILE-FERM → EGCG | -1 | A | ST1 | ma2017-ss Table 1 | 59.7 → 1.0 mg/g (×0.02); ECG 39.6 → 0.6 mg/g; decreased in all four lines of chen2026-rp |
| PILE-FERM → Flavonol glycosides | -0.25 | A | ST1 | li2018-dark Fig 1 | Total flavonoids −19 % in 12 h of piling (primary dark tea) |
| PILE-FERM → Caffeine | 0± | A | ST1 | ma2017-ss Table 1 vs wang2023-pe Fig 2; chen2026-rp | No change (28.5 → 30.5 mg/g, ma2017-ss) vs significant decrease (wang2023-pe); variable between lines (chen2026-rp) |
| PILE-FERM → Soluble sugars in the plucked shoot | 0± | A | ST1 | wang2023-pe Fig 2 vs chen2026-rp; li2018-dark Fig 1 | 3.5 → 7.6 % (×2.2; fungal cellulases and pectinases, wang2023-pe) vs consumed by microbes in all four lines (chen2026-rp); −44 % in 12 h of primary dark-tea piling (li2018-dark) |
| PILE-FERM → Theaflavins (orange, 'bright' black-tea pigment) | 0± | A | ST1 | ma2017-ss Table 1; wang2023-pe vs chen2026-rp | ∩ over pile time: 0.35 → 0.53 % at day 7 → 0.22 % at day 35 (ma2017-ss); lower at the end (wang2023-pe); higher at the end in all four factory lines (chen2026-rp) |
| PILE-FERM → Thearubigins (red-brown black-tea pigment) | 0± | A | ST1 | ma2017-ss Table 1; wang2023-pe vs chen2026-rp | ∩ over pile time: 7.0 → 7.8 % at day 7 → 2.7 % at day 35 (ma2017-ss); lower at the end (wang2023-pe); higher at the end in all four lines (chen2026-rp) |
| PILE-FERM → Theabrownins (dark brown polymers) | +1 | A | ST1 | ma2017-ss Table 1; wang2023-pe Fig 2 | 3.2 → 15.1 % (×4.7, ma2017-ss); 2.1 → 12.3 % (×5.8, wang2023-pe) |
| PILE-FERM → Aged / woody / stale aroma (methoxybenzenes, cedrol, linalool oxides) | +1 | B | ST2 | yang2025-pf Fig 1A; wang2023-pe Fig 1A | Clean fragrance → musty (10–30 days) → sweet, aged, mellow (50–60 days); fresh → 'stale' aroma (panels) |
| PILE-FERM → Browning / darkening of the infusion | +1 | A | ST2 | yang2025-pf Fig 1B–D; wang2023-pe Fig 1C | Liquor L* 92.7 → 53.4, a* 0.6 → 39.5 over 60 days: yellow-green → red-brown |
| FLOWERING → Free amino acids (total) | -0.75 | A | ST3 | ma2026-fu Fig 1h | −38 %; all 19 amino acids lower |
| FLOWERING → Total polyphenols | -0.25 | A | ST3 | ma2026-fu Fig 1 | −13 % |
| FLOWERING → Theanine | -0.75 | A | ST3 | ma2026-fu Fig 1i | 0.49 → 0.26 % (−47 %) |
| FLOWERING → EGCG | -0.75 | A | ST3 | ma2026-fu Fig 1g | 2.54 → 1.34 % (−47 %), 10 paired factory samples; all 8 catechins down |
| FLOWERING → Caffeine | 0 | A | ST3 | ma2026-fu Fig 1 | No significant change |
| AGE-RAW → Free amino acids (total) | -0.75 | A | ST4 | zhou2025-wt Table 3; ma2025-aa Table S2 | White tea 6 yr vs new: 4.54 vs 7.24 % (−37 %); raw pu-erh: significant fall (P < 0.01) |
| AGE-RAW → Total polyphenols | -0.5~ | B | ST4 | ma2025-aa Table S2; xu2025-raw Fig S1; zhou2025-wt Table 3 | Steady fall over 1–10+ years (raw pu-erh); −12 % in 6-yr white tea |
| AGE-RAW → EGCG | -0.5~ | B | ST4 | ma2025-aa Table S2; xu2025-raw Fig S1 | Galloylated catechins fall; CG and GCG rise (epimerisation) |
| AGE-RAW → Caffeine | 0 | A | ST4 | ma2025-aa Table S2; zhou2025-wt Table 3 | Unchanged (raw pu-erh, P > 0.05; white tea 4.96 vs 5.01 %) |
| AGE-RAW → Thearubigins (red-brown black-tea pigment) | +0.5~ | B | ST4 | xu2025-raw Fig S1 | Rise with storage years |
| AGE-RAW → Theabrownins (dark brown polymers) | +0.5~ | B | ST4 | xu2025-raw Fig S1 | Theaflavins, thearubigins and theabrownins rise steadily over 10 years |
| AGE-RAW → Terpene volatiles (floral / woody) | -0.75 | A | ST6 | zhou2025-wt Table 1; xu2025-raw Table S4; ma2025-aa Fig 1B | Linalool 676 → 255 µg/kg (−62 %, 6-yr white tea); linalool OAV 41,900 → 26,100–29,100 (raw pu-erh); floral QDA down (P < 0.01) |
| AGE-RAW → Aged / woody / stale aroma (methoxybenzenes, cedrol, linalool oxides) | +1 | A | ST6 | ma2025-aa Fig 1B & 5F; wang2022-cw Fig 2C; xu2025-raw Table 2 | Woody, herbal, smoky QDA up (P < 0.01); 18 compounds recombined into the aged note; compressed white tea stale after 3 yr |
| AGE-RAW → Browning / darkening of the infusion | +0.75~ | B | ST4 | xu2025-raw Table 2; ma2025-aa | Liquor yellow-green → yellow → orange after 7+ years |
| AGE-RIPE → Free amino acids (total) | -0.5 | A | ST5 | bo2026-9y Table 2; zheng2026-ra Table S2 | 0.55 → 0.40 % (−27 %); 1980s samples 1.39 % vs 1.69 % at 10–15 yr; umami 5.0 → 2.5 |
| AGE-RIPE → Total polyphenols | -0.75 | A | ST5 | bo2026-9y Table 2; zheng2026-ra | 7.71 → 4.41 % over 1 → 9 yr (×0.57); hump peaking at 10–15 yr in zheng2026-ra |
| AGE-RIPE → EGCG | -0.75 | A | ST5 | bo2026-9y Table 2 | 0.43 → 0.27 mg/g (log2 −0.67); ECG 0.52 → 0.33 |
| AGE-RIPE → Caffeine | -0.25 | A | ST5 | zheng2026-ra; bo2026-9y Table 2 | 4.15 → 3.29 % from 2 yr to the 1980s (−21 %); ≈ stable over 1–9 yr (bo2026-9y) |
| AGE-RIPE → Thearubigins (red-brown black-tea pigment) | +1 | A | ST5 | bo2026-9y Table 2 | 2.17 → 6.10 % (×2.8) |
| AGE-RIPE → Theabrownins (dark brown polymers) | 0 | A | ST5 | bo2026-9y Table 2 | Stable at ~14 % over 9 years |
| AGE-RIPE → Aged / woody / stale aroma (methoxybenzenes, cedrol, linalool oxides) | +0.5 | B | ST6 | bo2026-9y Table 3; li2026-rs Table 1 | 1,2,3-trimethoxybenzene ROAV 11.6 → 15.8; cedrol (woody) rises; stale aroma 'purifies' |
| SHELF → Total catechins | -0.5~ | B | ST7 | li2024-hs Fig 2 | Significant fall in the first 90 days at 4 °C and 25 °C in sealed foil (figure); the paper reports only the spread of all samples (187 to 74–85 mg/g), not the mean change; caffeine stable |
| STORE-T → Total catechins | -0.25~ | B | ST7 | li2024-hs Fig 2; zhao2024-gt Fig 2 | Lower at 25 °C than at 4 °C (figure; the lowest samples were 74 vs 85 mg/g); EC, ECG, GCG lower at 40 °C, EGCG not (zhao2024-gt) |
| STORE-T → Chlorophyll content | -0.5~ | B | ST7 | zhao2024-gt Abstract & §3.1 | Only tea kept at −20 °C retained its emerald colour after 12 months |
| ALK-W → Total catechins | -1 | A | WA1 | cabrera2021 Fig 3 & 5 | Very hard (pH 8.3, 338 ppm CaCO3) vs very soft water: 164.6 → 67.5 mg/cup (×2.4 lower, log2 −1.29); bicarbonate alone reproduces the EGC/EGCG loss, Ca/Mg salts alone do not |
| ALK-W → EGCG | -1 | A | WA1 | cabrera2021 Fig 3 & 5b; ma2024 Table S2–S3 | EGCG ×3.2 lower in very hard water; ~2 mg EGCG and 3 mg EGC lost per hour per cup by autoxidation; oolong EGCG vs boiled-water pH r = −0.951 |
| ALK-W → Non-galloylated catechins (C / EC / EGC) | -1 | A | WA1 | cabrera2021 Fig 3 | EGC ×3.1 lower (EC ×1.4); GC and C unchanged |
| ALK-W → Caffeine | 0± | A | WA1 | cabrera2021 Fig 3 & 5a | One brand ×1.4 lower in very hard water; two brands unchanged; bicarbonate alone slightly raised caffeine extraction |
| ALK-W → Total volatiles (overall aroma load) | 0± | B | WA4 | bai2023 Fig 6C | ∩: aroma lowest at pH 4.5 (121.9 mg/L), rising to a maximum at pH 6.5, lower again at 7.5 |
| ALK-W → Browning / darkening of the infusion | +1 | A | WA2 | cabrera2021 Fig 2 & 4; ma2024 Fig 2D | Green tea turns yellow-green → dark brown once tea pH > 6.3 and hardness > 42 ppm; oolong lightness L* vs water pH r = −0.911 |
| HARD-W → Total catechins | -1 | A | WA1 | ma2024 Table 1 | Light-scented Tieguanyin: 288 → 100 mg/L (×2.9 lower) with high-mineral water (300 µS/cm, pH > 7.5) |
| HARD-W → EGCG | -1 | A | WA1 | franks2019 Fig 2; ma2024 Table 1 | Tap water (Ca 53.6, Mg 9.5 mg/L) ~half the EGCG of bottled or deionised water (log2 ≈ −1); high-mineral water: oolong EGCG 131 → 27 mg/L (−79 %); EGCG vs conductivity r = −0.997 |
| HARD-W → Total volatiles (overall aroma load) | 0± | A | WA4 | bai2023 Fig 5–6; ma2024 Fig 4B; sanchez2020 | ∩: Ca up to 30 mg/L raised aroma 192.7 → 297.5 mg/L (+54 %), above it fell; very mineral water lowest (32 vs 87 mg/L); moderate waters best, pure water −32 %; hardness had the smallest effect of all brewing factors (sanchez2020) |
| HARD-W → Browning / darkening of the infusion | +0.75 | A | WA2 | franks2019 Fig 1; ma2024 Fig 2D; bai2023 Fig 4B | Tap water: lower L* (darker) in green and black tea; oolong L* vs conductivity r = −0.978 |
| HARD-W → Haze, tea cream and surface film (scum) | +1 | A | WA3 | franks2019 Fig 1B; giacomin2023; ma2024 §3.3.2 | Tap-water green tea ~145 NTU more turbid (black ~80 NTU); Ca > 40 mg/L precipitates with oxalate; hard water gives brittle surface films |
| IRON-W → Total catechins | -0.25 | A | WA5 | gao2021-fe Table 2 | 4 µM Fe²⁺ during 40 min at 100 °C vs heat alone: total catechins 1,050 → 998 µg/mL (−5 %), EGCG 582 → 561 (−4 %) |
| IRON-W → Green-leaf volatiles (grassy) | -0.5 | A | WA5 | gao2021-fe Table 5; bai2023 & ma2024 citing Gao 2021 | 4 µM Fe²⁺ (0.22 mg/L) during 40 min at 100 °C vs heat alone: (Z)-3-hexenyl hexanoate and butanoate −38 %, trans-3-hexenol −18 %; 11 mostly green volatiles fell further |
| IRON-W → Total volatiles (overall aroma load) | 0± | B | WA5 | bai2023 Fig 6A | ∩: Fe3+ 0.1 mg/L gave the most aroma; 0.2–0.4 mg/L progressively less; more kinds of volatiles with Fe |
| BREW-T → Free amino acids (total) | +0.25~ | B | BREW1 | deng2025-lj Fig 2C; cao2022-tgy Fig 2 | Rise with temperature but less than catechins and caffeine; the umami amino acids' share falls (aspartic acid −43 %, theanine −25 %, 70 → 100 °C) |
| BREW-T → Total polyphenols | +0.5 | A | BREW1 | cho2026-tk Table 2 | 75 → 95 °C: 4.1 → 5.3 % (+29 %); Turkish black tea, 4 brands |
| BREW-T → Theanine | 0 | A | BREW1 | ayakdas2025 Table 4 | 80 vs 100 °C: green tea 13 vs 12 and 17 vs 16 mg per 200 mL after 2 and 5 min |
| BREW-T → Total catechins | +0.5 | A | BREW1 | deng2025-lj Fig 2; cheng2023-hw Fig 2; cao2022-tgy Fig 2 | 70 → 100 °C: +51 % in standard Longjing (deng2025-lj); 25 → 100 °C: catechins and caffeine ×3–10, 90 °C close to 100 °C (cheng2023-hw); temperature raised catechin extraction in Tieguanyin (cao2022-tgy) |
| BREW-T → Flavonol glycosides | +0.5~ | B | BREW1 | deng2025-lj Fig 2G | Hotter water leached flavonols and flavonol / flavone glycosides faster (relative LC-MS) |
| BREW-T → Caffeine | +0.5 | A | BREW1 | deng2025-lj Fig 2; cho2026-tk Table 2; ayakdas2025 Table 3 | 70 → 100 °C: +60 % in standard Longjing (deng2025-lj); 75 → 95 °C: 1.7 → 2.2 % (+29 %) in Turkish black tea (cho2026-tk); 80 → 100 °C: +20 to +50 % after 2 min, little difference after 10 min (ayakdas2025) |
| BREW-T → Theaflavins (orange, 'bright' black-tea pigment) | +0.75 | A | BREW1 | cho2026-tk Table 2 | 75 → 95 °C: 0.10 → 0.16 % (+60 %) |
| BREW-T → Thearubigins (red-brown black-tea pigment) | +0.75 | A | BREW1 | cho2026-tk Table 2 | 75 → 95 °C: 12.8 → 19.6 % (+53 %) |
| BREW-T → Total volatiles (overall aroma load) | +0.5~ | B | BREW1 | sanchez2020 Fig 1; zheng2026-top Fig 3 | 60 → 80 °C: faster and higher aroma extraction (black tea headspace); 85 °C gave the richest aroma of the temperatures tested (green tea) |
| BREW-T → Browning / darkening of the infusion | +0.5 | A | BREW1 | cho2026-tk Table 2; deng2025-lj Fig 1A | Total colour in the brew 2.8 → 4.3 % (75 → 95 °C); Longjing lightest at 70 °C |
| STEEP → Total polyphenols | +0.25 | A | BREW2 | cho2026-tk Table 2 | 15 → 20 min: 4.4 → 4.9 % (+11 %) |
| STEEP → Theanine | +0.5 | A | BREW2 | ayakdas2025 Table 4 | 2 → 5 min: 13 → 17 mg per 200 mL (+31 %, green tea, 80 °C); no further rise at 10 min |
| STEEP → Total catechins | +0.5~ | B | BREW2 | cheng2023-hw Fig 4 | At 100 °C yields rise up to 60–120 min; after 120 min most catechins degrade (gallic acid, EGC and caffeine excepted) |
| STEEP → Caffeine | +0.75 | A | BREW2 | ayakdas2025 Table 3; cho2026-tk Table 2 | 2 → 5 min: +53 % (black) and +70 % (green), loose leaf; 5 → 10 min: +12 to +13 %; 15 vs 20 min in Turkish brewing: no difference |
| STEEP → Total volatiles (overall aroma load) | 0± | B | BREW2 | sun2022-rta Fig 1 | ∩ above the cup: headspace volatiles rise from 1 to 3 min and fall by 5 min, while volatiles in the infusion keep rising; 2–3 min gives the most aroma |
| LEAF-RATIO → Free amino acids (total) | +0.5~ | B | BREW3 | cao2022-tgy Fig 2c | Water/tea 44 → 16 mL/g: amino acids up (figure) |
| LEAF-RATIO → Total polyphenols | +0.5~ | B | BREW3 | cao2022-tgy Fig 2b | Water/tea 44 → 16 mL/g: ratio was the strongest of the three brewing factors (ratio > temperature > time) |
| LEAF-RATIO → Caffeine | +0.5~ | B | BREW3 | cao2022-tgy Fig 2d | Water/tea 44 → 16 mL/g: caffeine yield and concentration up (figure) |
| RESTEEP → Free amino acids (total) | 0 | B | BREW4 | zhang2020-dhp Fig 3; cao2022-tgy Fig 2a | Extracted steadily: no significant differences across infusions, above 0.2 % to about the 8th of 14 short infusions |
| RESTEEP → Total polyphenols | -0.5~ | B | BREW4 | zhang2020-dhp Fig 3; zhang2026-gt3 Fig 2 | Fall after the 2nd to 4th infusion; in Dahongpao they stay above 0.5 % for about 6 short infusions in lesser rock teas, longer in Zhengyan tea |
| RESTEEP → Theanine | -0.75 | A | BREW4 | zimmermann2025 Fig 1; zhang2026-gt3 Fig 2 | 2nd vs 1st: 58 % (median; in some teas the 1st had twice as much; zimmermann2025); theanine fell from the 1st to the 3rd infusion (zhang2026-gt3) |
| RESTEEP → EGCG | 0± | A | BREW4 | zimmermann2025 Fig 1 vs zhang2026-gt3 Fig 2E | 2nd vs 1st: 106 % (median; ECG 96 %) (zimmermann2025); ∩: highest in the 2nd of three infusions (zhang2026-gt3) |
| RESTEEP → Non-galloylated catechins (C / EC / EGC) | -0.5 | A | BREW4 | zimmermann2025 Fig 1 | 2nd vs 1st: EGC 72 %, EC 73 % (medians) |
| RESTEEP → Caffeine | -0.5± | A | BREW4 | zimmermann2025 Fig 1; zhang2020-dhp Fig 3 vs cao2022-tgy Fig 2a; zhang2026-gt3 Fig 2 | 2nd vs 1st infusion: 83 % (median of 17 green teas, label instructions; zimmermann2025); about 70 % of the caffeine is out in the first 3 of 14 short infusions and almost none after the 5th (zhang2020-dhp); ∩ in short gongfu steeps, where the 2nd infusion is the richest (cao2022-tgy; zhang2026-gt3) |
| COLD-BREW → Total polyphenols | -0.5 | A | BREW5 | carloni2023 Table 2 | 4–6 °C for 16 h vs 95–100 °C for 5 min: green 8.5 vs 10.2 mM GAE (−17 %), white 4.4 vs 5.5 (−20 %), black 2.5 vs 3.8 (−34 %) |
| COLD-BREW → EGCG | -0.5± | A | BREW5 | unno2024-ceta Table 5 vs orita2023 Fig 3 | 4 °C for 15 h vs 80 °C for 1 min: EGCG 30 % of the hot extraction per gram of leaf (unno2024-ceta); 25 °C for 24 h vs 90 °C for 90 s: galloylated catechins 1.57 vs 1.36 g/100 g leaf (+15 %) (orita2023) |
| COLD-BREW → Non-galloylated catechins (C / EC / EGC) | +0.75 | A | BREW5 | orita2023 Fig 3 | 25 °C for 24 h vs 90 °C for 90 s: free catechins 2.83 vs 1.57 g/100 g leaf (+80 %); total catechins 4.36 vs 2.97 (+47 %) |
| COLD-BREW → Caffeine | -0.75 | A | BREW5 | unno2024-ceta Table 5; cao2022-tgy Discussion | 4 °C for 15 h vs 80 °C for 1 min: 44 % of the caffeine per gram of leaf (unno2024-ceta); claim that caffeine is the compound most sensitive to temperature (cao2022-tgy) |
| COLD-BREW → Browning / darkening of the infusion | -0.5~ | B | BREW5 | liu2021-tw Fig 1 | Cold infusions (6 h) paler and milder than hot ones, most of all for heavily oxidised oolong and black tea (108 consumers) |
| BAG → Caffeine | +0.5 | A | BREW6 | ayakdas2025 Table 3 | Black tea, cup-size bag vs loose leaf: 20 vs 15 (2 min), 30 vs 23 (5 min), 38 vs 26 mg per 200 mL (10 min), +30 to +46 %; green tea +30 to +90 %; teapot bags lowest |
| BAG → Total volatiles (overall aroma load) | +0.5~ | B | BREW6 | sanchez2020 Fig 1 | Broken leaves release aroma faster than full leaves, mainly in the first minutes |
| POT-STEEL → Total polyphenols | +0.25 | A | BREW7 | cho2026-tk Table 2 | Chrome-steel vs porcelain double teapot: 5.0 vs 4.4 % (+14 %) |
| POT-STEEL → Caffeine | +0.25 | A | BREW7 | cho2026-tk Table 2 | 2.0 vs 1.8 % (+11 %) |
| POT-STEEL → Theaflavins (orange, 'bright' black-tea pigment) | +0.25 | A | BREW7 | cho2026-tk Table 2 | 0.14 vs 0.12 % (+17 %) |
| POT-STEEL → Thearubigins (red-brown black-tea pigment) | +0.25 | A | BREW7 | cho2026-tk Table 2 | 17.5 vs 15.3 % (+14 %) |
| POT-CLAY → Free amino acids (total) | +0.25~ | B | BREW7 | guo2024-ut Fig 8–9 | Purple clay vs tin, glass, pottery and porcelain: associated with glutamic acid, theanine, GABA and sugars in oolong and dark tea and away from bitter compounds (PCA, one pot per material) |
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
| CHL → Free amino acids (total) | -0.75 | A | S9 | fan2024 §3.1; huang2023 Fig 2B | Across cultivars only; albino set: Arg, Asp, Glu, theanine vs total chlorophyll r < −0.8 (huang2023) |
| CHL → Theanine | -0.75 | A | S9 | fan2024 §3.1; huang2023 Fig 2B | Across cultivars only; albino set: theanine, Arg, Asp, Glu vs chlorophyll r < −0.8 (huang2023) |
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
| TREE-AGE → Free amino acids (total) | 0± | A | HV9 | yang2022 Table 1 vs yue2022 Fig 1; zhang2026 | +22 % in ancient vs modern gardens (yang2022); −24 % in one cultivar and no change in another at 40 vs 7 yr (yue2022); hump peaking at 10 yr (zhang2026) |
| TREE-AGE → Theanine | 0± | B | HV9 | long2024; wei2026 vs shi2025; yue2022 | Highest in 1,000-yr-tree black tea (long2024), higher in forest tea (wei2026, relative); lower in 80- and 800-yr wild trees (shi2025); −40 % / +9 % in two cultivars (yue2022) |
| TREE-AGE → EGCG | -0.5 | A | HV9 | yang2022 Table 2; chen2024-age | Ancient (> 100 yr) vs modern garden −16 % (yang2022); lower in 60- vs 5-yr bushes (chen2024-age, relative). Opposite in wild C. tachangensis (shi2025) |
| TREE-AGE → Caffeine | 0± | A | HV9 | yang2022 Table 1; fang2025-at Fig 5 vs long2024 Table 1; zhang2026 Fig 1 | −19 % in 1,000-yr vs decades-old tree black tea (long2024, one lot each) vs +6 % in ancient gardens (yang2022) and +9 % in ancient-tree vs 'Qiancha 1' white tea, 46.7 vs 42.7 mg/g (fang2025-at; genotype differs); hump peaking at 20 yr in one cultivar over 5–40 yr (zhang2026) |
| FREE-AA → Leafhopper pressure (population / feeding / survival) | +0.5? | C | T2 | kanu2025 §6 | Review claim |
| POLYPHEN → Leafhopper pressure (population / feeding / survival) | -0.5? | C | T2 | kanu2025 §6 | Review claim |
| CATECH → Anthracnose / brown blight infection (Colletotrichum; mature leaves) | -0.5~ | B | FG11 | lu2018 Fig 3A | In vitro: catechins inhibit mycelial growth dose-dependently (100 % at 16 mg/ml); not tested in the leaf |
| ANTHO → Anthracnose / brown blight infection (Colletotrichum; mature leaves) | -0.5~ | A | FG11 | li2023 Fig 3c-e & Fig 5d/e | Pink-ring leaves carry less mycelium; overexpressing ANS/UGT/MYB113 shrinks lesions; anthocyanin-rich Zijuan more resistant; sizes in figures |
| CAFF → Anthracnose / brown blight infection (Colletotrichum; mature leaves) | -0.5~ | B | FG11 | lu2018 Fig 3B | In vitro: caffeine inhibits mycelial growth from 0.06 mg/ml; not tested in the leaf |
| PPO → EGCG | -0.5? | C | B5 | scott2020 (chain B5) | PPO oxidises EGCG and the other catechins; seen as EGCG ↓ with damage (scott2020 Fig 5) |
| PPO → Theaflavins (orange, 'bright' black-tea pigment) | +0.5? | C | B5 | scott2020 citing Liao 2019 | PPO turns catechins into theaflavins (claimed; the black-tea mechanism, processing.md PR3) |
| PPO → Thearubigins (red-brown black-tea pigment) | +0.5? | C | B5 | scott2020 citing Liao 2019 | Oxidation products polymerise to brown thearubigins (claimed) |
| LEAF-TEMP → Total polyphenols | +0.25~ | B | S6 | hazra2021 Fig 3 | 22 cultivars × 3 seasons: leaf temperature co-varied with phenolics, flavonoids and tannins (p ≤ 0.01) |
| LEAF-TEMP → Photosynthesis (net rate / capacity) | -0.5? | C | S6 | decosta2007 citing Hadfield 1975, Mohotti & Lawlor 2002 and Smith 1993 | Above the optimum: maximum at 20–35 °C, falls fast beyond 37 °C, zero at 42 °C; sunlit leaves run 2–12 °C above air |
| OLD-LEAF → Shoot growth (rate / weight) | +0.25 | A | F8 | pathiranage2019 Table 3 | Cutting 15 maintenance leaves per bush per fortnight: shoot density 215 → 190 (−12 %), shoot weight 0.83 → 0.75 g (−10 %); overwintering leaves supply the first flush (okano1996, claim) |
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
| GREY-BLT → Salicylic acid | +0.75 | A | FG10 | hu2022-ugt Fig 1D; zhang2024 §2 | SA ×1.7–2.6 in infected vs water-inoculated plants (log2 0.77–1.38, scored by the lower); review: SA and SA glucose ester induced |
| BUD-SUGAR → Bud break / active flushing (opposite of dormancy) | +0.5? | C | F6 | tang2023 Discussion; okano1996 Introduction | Claim: sugar reserves built up before sprouting fuel the transition and are spent at bud break; reserves serve mainly as respiratory substrate (Hakamata & Sakai, cited in okano1996) |

---
95 causes × 56 effects, 444 filled cells. Generated by `scripts/build_matrix.py` from `nodes.csv` and `edges.csv`; edit those, not this file.
