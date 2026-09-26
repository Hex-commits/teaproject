# Relevance Matrix: What It Does to the Tea

The third level of the derivation:

1. [matrix.md](matrix.md): every cause → measured effect (compounds, physiology), from the papers.
2. [matrix-compact.md](matrix-compact.md): related effects merged.
3. **This file:** effects translated into what a drinker notices (taste, aroma, colour, caffeine) or a grower cares about (yield, pests).

**How the translation works.** Each measured compound gets a weight for each outcome, taken from sensory studies. The main measure is dose-over-threshold: how many times above the level people can taste or smell it the compound sits in a real infusion. Reconstitution tests (rebuilding a tea's taste from pure compounds) are also used. See the table "Which measured things actually matter". A cause's score for an outcome combines all its paths: cause → compound (from the matrix) × compound → outcome (weight). Same-direction paths add up with diminishing returns. Opposite paths subtract.

**Scale and markers** as in the detailed matrix (−1 … +1; `~` size not reported, `?` claim or unmeasured weight, `±` sources disagree). The marker shows the *weakest* evidence along any path. `*` means different compounds push the outcome in opposite directions.

**New sources for this level:** ye2025 (taste thresholds and reconstitution: bitterness/astringency), zhong2023 (e-tongue correlations; national grading weights: appearance 25 %, liquor colour 10 %, aroma 25 %, taste 30 %, infused leaf 10 %), li2022 (colour ↔ chlorophyll; caffeine taste threshold), wang2022-dancong (odour activity values; altitude). Full citations in `sources/index.md`.

## What people care about

| Code | Outcome | For | More of it means |
|---|---|---|---|
| BITTER | Bitterness | drinker | Harsher; wanted only in small amounts (green tea); part of 'brisk' strength |
| ASTRINGE | Astringency (drying / puckering) | drinker | Rougher, more drying; some gives body and 'briskness', too much is a fault |
| UMAMI | Umami / brothy freshness | drinker | Fresher, more savoury-sweet, 'mellow'; prized in shaded and spring teas |
| SWEET | Sweetness | drinker | Rounder, softer finish |
| FLORAL | Floral / honey aroma | drinker | More perfumed (linalool, geraniol) and honeyed (hotrienol); prized in oolongs and bug-bitten tea |
| GRASSY | Grassy / fresh-green aroma | drinker | Greener, 'clean' leafy smell; fresh in green tea, raw if excessive |
| COLOUR | Green colour of leaf and infusion | drinker | Brighter, deeper green dry leaf and infused leaf; valued in green tea (appearance 25 % of the grading score) |
| KICK | Caffeine kick | drinker | Stronger stimulant effect |
| YIELD | Yield | grower | More harvestable shoots |
| PESTS | Pest & disease pressure | grower | More crop loss (unless the goal is bug-bitten tea) |

## Which measured things actually matter

Every effect in the detailed matrix, ranked by how strongly it reaches something a drinker or grower notices.

| Measured effect | Relevance | Drives (weight) | Basis |
|---|---|---|---|
| Anthracnose / brown blight infection (Colletotrichum; mature leaves) | **Key driver** | PESTS +1 | Same thing |
| Blister blight infection (Exobasidium vexans; young shoot, field) | **Key driver** | PESTS +1 | Same thing |
| Caffeine | **Key driver** | BITTER +1, ASTRINGE +0, KICK +1 | Caffeine alone reproduces 46–58 % of infusion bitterness; single largest bitter compound (threshold 500 µM, li2022); Caffeine solutions had very low astringency and did not change astringency when added to the astringent compounds; Caffeine is the stimulant |
| Chlorophyll content | **Key driver** | COLOUR +1 | Chlorophyll + chlorophyllide vs brown breakdown products tracked the colour ranking of dry tea; infusion colour differed little |
| EGCG | **Key driver** | ASTRINGE +0.75, BITTER +0.5 | Astringency dose-over-threshold 1.19–1.43; Bitterness dose-over-threshold 0.86–1.04; adds bitterness in mixture |
| Flavonol glycosides | **Key driver** | ASTRINGE +1, BITTER +0.5 | Dose-over-threshold 1.2–5.9, the highest of all compounds measured ('velvety' astringency); Enhance caffeine bitterness |
| Free amino acids (total) | **Key driver** | UMAMI +1, ASTRINGE -0.25, PESTS +0.5? | Main umami / 'fresh-brisk' factor; highest-amino-acid tea had highest umami; Umami vs astringency r = −0.56; amino acids buffer polyphenol astringency (phenol : amino-acid ratio); Amino-acid-rich leaves attract leafhoppers |
| Green-leaf volatiles (grassy) | **Key driver** | GRASSY +0.75 | Leaf alcohol among the 'clean fragrance' odorants (high dilution factor) |
| Hotrienol (formed in processing) | **Key driver** | FLORAL +0.75 | Odour activity 10–24 ×; the honey note |
| Leafhopper pressure (population / feeding / survival) | **Key driver** | PESTS +1 | Same thing |
| Shoot growth (rate / weight) | **Key driver** | YIELD +1 | Yield = shoot number × shoot weight |
| Terpene volatiles (floral / woody) | **Key driver** | FLORAL +1 | Linalool odour activity 1,900–3,200 ×; geraniol 18–23 ×; (E)-nerolidol 16–62 × |
| Theanine | **Key driver** | UMAMI +0.75?, SWEET +0.25? | Main sweet/umami compound (claim); > 60 % of free amino acids; Claimed sweet note |
| Total catechins | **Key driver** | ASTRINGE +0.75, BITTER +0.5 | Galloylated catechins dominate; catechins are 70–80 % of polyphenols; Catechins r > 0.5 with bitterness |
| Total polyphenols | **Key driver** | ASTRINGE +0.75, BITTER +0.5, PESTS -0.5? | Total polyphenols r > 0.5 with astringency; highest-polyphenol tea most astringent; Total polyphenols r > 0.5 with bitterness; Polyphenol-rich leaves deter leafhoppers |
| Yield | **Key driver** | YIELD +1 | Same thing |
| Anthocyanins | **Contributor** | COLOUR -0.5? | Purple pigment masks green in young leaves |
| Bound aroma precursors (glycosides) | **Contributor** | FLORAL +0.5? | Glycoside-bound linalool/benzyl alcohol, released during processing; size depends on processing |
| Bud break / active flushing (opposite of dormancy) | **Contributor** | YIELD +0.5 | More active (non-dormant) shoots → more pluckable shoots |
| Callose | **Contributor** | PESTS -0.5? | Seals stylet insertion sites |
| Diendiol I | **Contributor** | FLORAL +0.5? | Precursor that becomes hotrienol during processing |
| Leaf thickness / toughness | **Contributor** | PESTS -0.5? | Tough leaves are harder to pierce |
| Lignin | **Minor** | PESTS -0.25? | Physical barrier |
| Non-galloylated catechins (C / EC / EGC) | **Minor** | ASTRINGE +0.25, BITTER +0.25? | EGC dose-over-threshold 0.52–0.69, EC 0.02–0.03: below threshold; Claimed to enhance bitterness |
| Soluble sugars in the plucked shoot | **Minor** | SWEET +0.25? | han2024 credits sugars for the sweeter taste of blister-blight tea (panel: 'strong sweetness'). zhong2023: soluble sugars in green tea sit below taste threshold. Derived: 44.7 mg/g × 3 g in 150 ml ≈ 0.9 g/l even at full extraction. Kept weak |
| Total volatiles (overall aroma load) | **Minor** | FLORAL +0.25?, GRASSY +0.25? | Less total volatile load = weaker overall aroma; no odour-activity data for the lost compounds; The largest single loss in blister blight was (Z)-3-hexenyl acetate, a green-leaf note |
| α-farnesene | **Minor** | FLORAL +0.25? | Woody / sweet / floral descriptor; no odour-activity data |
| Theobromine | **Not perceptible: safe to ignore for quality** | BITTER +0? | Bitterness was fully reconstituted from caffeine + 6 polyphenols without theobromine; no taste-threshold data found in the sources. Treated as not perceptible |
| Chlorophyll a/b ratio | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| CsDREB17 expression | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Cuticular wax alkanes | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break) | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Glutathione | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Jasmonic acid | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Leaf / canopy temperature | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Overwintering-leaf share of canopy photosynthesis | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Photosynthesis (net rate / capacity) | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Polyphenol oxidase activity | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Salicylic acid | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Soil fertility (organic matter, available N and P) | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Soil pH (higher; tea range ~3.3–6.5) | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Soluble sugars in the bud | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Visible leaf damage (hopperburn) | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |

## Relevance matrix

Rows are outcomes, columns are causes (codes as in [matrix-compact.md](matrix-compact.md)). `*` = the cause pushes this outcome both ways through different compounds, and the net is small.

<div style="overflow-x:auto">

| Outcome ↓ / Cause → | SHADE | HI-LIGHT | UV-B | LH-LONG | LH-DAYS | JA | ABA | DREB17 | ELICIT | GROW-HORM | AROMA | HEAT | CHILL | HUMID | MONSOON | ALT | SUN-HRS | LEAF-WET | SUMMER | WARM-LONG | WATER | SOIL-PH | SOIL-FERT | MONOCROP | N-FERT | PLK-INT | INTERCROP | LEGUME | ORG-FERT | REMOVAL | LEAF-AGE | CHL | PHOTOSYN | FROST | AMINO | CATECHIN | FLAV-GLY | ALKALOID | DEFENCE | ANTHRAC | GREY-BLT | SHOOT-DIS | GROWTH |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **Bitterness** | -0.25~* | -0.5? | +0.5~ | +0.5~ | -0.5~ |  |  |  |  |  |  |  | 0?* |  |  | -0.5?± |  |  | +0.75? | 0± | -0.25~±* | 0± | -0.25? | -0.25~ | -0.25? |  | +0.5 | -0.5 | -0.5~ | +0.75? | -0.5? | +0.25? | +0.5 | +0.25? |  |  |  |  |  | -0.25~±* | +0.5* | -0.75? |  |
| **Astringency (drying / puckering)** | -1~ | -0.5 | +0.75~ | +0.75~ | -0.5~ |  |  |  |  |  |  |  | 0?* |  |  | 0?± |  |  | +0.5? | 0± | -0.5~±* | -0.25~± | -0.25 | -0.25~ | -0.5? |  | +0.5* | -0.25 | -0.25~ | +0.5? | -0.5? | +0.5? | +0.75 | +0.5? |  |  |  |  |  | 0~±* | -0.25* | -0.5* |  |
| **Umami / brothy freshness** | +0.75? |  |  | -1? |  |  |  |  |  |  |  | -0.5? | +0.5~± |  |  | +0.5? |  |  | 0?± | -0.5? | +0.75? | +0.5~ | +0.5 | -0.75? | +0.5? |  | +1 | +0.5 | +0.5~ |  | -0.5? | -1? |  | -0.75? |  |  |  |  |  |  |  | -1? |  |
| **Sweetness** | +0.25? |  |  | -0.25? |  |  |  |  |  |  |  | -0.25? | +0.25?± |  |  | 0? |  |  | 0?± | -0.25? | +0.25? |  |  | -0.25? | +0.25? |  |  |  |  |  | -0.25? | -0.25? |  |  |  |  |  |  |  |  |  | -0.25? |  |
| **Floral / honey aroma** | +0.25? |  |  | +0.25? | +1? | +0.25? |  |  | +0.25? |  | +0.5? |  | 0± |  |  | +1 |  |  |  |  | 0± | +0.5? |  |  |  |  |  |  |  |  | -0.5? |  |  |  |  |  |  |  |  |  |  | -0.75? |  |
| **Grassy / fresh-green aroma** |  |  |  |  | +0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  |  |  |  |  |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  | -0.75? |  |
| **Green colour of leaf and infusion** | +0.5~ | -0.5~ | -0.25? |  |  |  |  |  |  |  |  | -0.5 | -0.25? |  |  |  |  |  |  |  | +0.5~ |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  |  |
| **Caffeine kick** | +0.5~ |  |  | 0 |  |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  | +0.5~ | 0± | 0± | 0± |  |  |  |  |  | -0.5 | -0.5~ | +0.5? | -0.5~ |  |  |  |  |  |  |  |  | 0± | +1 | -0.5 |  |
| **Yield** |  |  |  | -0.5 |  |  | 0± | -0.25 |  | +0.25~ |  |  |  |  | -0.25 | -0.75? | +0.5 |  |  | +0.75~ | +1? | 0± |  | -0.5~ |  | +1 |  |  |  | +0.25? |  |  |  | -0.75? |  |  |  |  |  | -0.75 |  | -0.75 | +0.25 |
| **Pest & disease pressure** | 0?* |  | -0.5? | -0.75? | +0.25? |  |  |  | -1? |  |  | -1~ | +0.25? | +1? |  | +0.75? | -1 | +1 | -0.25? | +1~ | 0± | +0.25? | +0.25? | 0?* | +0.75? |  | +0.25?* | +0.25? | +0.25? | -0.5?* | -0.25? | -0.5? |  | -0.5? | +0.5? | -0.5~ | -0.5~ | -0.5~ | -0.5? | +0.75?* | +1 | +0.75?* |  |

</div>

## In plain words

- **Shade (light reduced below ambient)**: slightly less bitterness~ (mixed); much less astringency (drying / puckering)~; clearly more umami / brothy freshness?; slightly more sweetness?; slightly more floral / honey aroma?; somewhat more green colour of leaf and infusion~; somewhat more caffeine kick~; pest & disease pressure roughly unchanged (opposing effects cancel).
- **Light above photosynthetic optimum**: somewhat less bitterness?; somewhat less astringency (drying / puckering); somewhat less green colour of leaf and infusion~.
- **UV-B exposure**: somewhat more bitterness~; clearly more astringency (drying / puckering)~; slightly less green colour of leaf and infusion?; somewhat less pest & disease pressure?.
- **Leafhopper feeding (~3 weeks)**: somewhat more bitterness~; clearly more astringency (drying / puckering)~; much less umami / brothy freshness?; slightly less sweetness?; slightly more floral / honey aroma?; somewhat less yield; clearly less pest & disease pressure?.
- **Leafhopper feeding & visible damage (days)**: somewhat less bitterness~; somewhat less astringency (drying / puckering)~; much more floral / honey aroma?; slightly more grassy / fresh-green aroma; slightly more pest & disease pressure?.
- **Jasmonic acid**: slightly more floral / honey aroma?.
- **Abscisic acid**: yield: sources disagree.
- **CsDREB17 expression**: slightly less yield.
- **Defence elicitors (wounding; (E)-nerolidol vapour)**: slightly more floral / honey aroma?; much less pest & disease pressure?.
- **Growth hormones (zeatin; gibberellin)**: slightly more yield~.
- **Floral / honey aroma (terpenes, diendiol I → hotrienol, bound precursors)**: somewhat more floral / honey aroma?.
- **Heat stress (> 35 °C)**: somewhat less umami / brothy freshness?; slightly less sweetness?; somewhat less green colour of leaf and infusion; much less pest & disease pressure~.
- **Chilling / cold acclimation (about 0–10 °C, no ice)**: bitterness roughly unchanged (opposing effects cancel); astringency (drying / puckering) roughly unchanged (opposing effects cancel); somewhat more umami / brothy freshness~±; slightly more sweetness?±; floral / honey aroma: sources disagree; slightly less green colour of leaf and infusion?; slightly more pest & disease pressure?.
- **Relative humidity (higher)**: much more pest & disease pressure?.
- **Heavy / prolonged monsoon rain (season total, late retreat)**: slightly less yield.
- **Altitude (higher)**: somewhat less bitterness?±; astringency (drying / puckering): sources disagree; somewhat more umami / brothy freshness?; much more floral / honey aroma; somewhat less caffeine kick?; clearly less yield?; clearly more pest & disease pressure?.
- **Sunshine hours (more; less cloud)**: somewhat more yield; much less pest & disease pressure.
- **Leaf wetness duration (longer)**: much more pest & disease pressure.
- **Summer harvest (vs spring)**: clearly more bitterness?; somewhat more astringency (drying / puckering)?; umami / brothy freshness: sources disagree; sweetness: sources disagree; somewhat more caffeine kick~; slightly less pest & disease pressure?.
- **Warm temperature & long days (growing season; within ~12–30 °C)**: bitterness: sources disagree; astringency (drying / puckering): sources disagree; somewhat less umami / brothy freshness?; slightly less sweetness?; caffeine kick: sources disagree; clearly more yield~; much more pest & disease pressure~.
- **Water supply (more; drought = less)**: slightly less bitterness~± (mixed); somewhat less astringency (drying / puckering)~± (mixed); clearly more umami / brothy freshness?; slightly more sweetness?; floral / honey aroma: sources disagree; somewhat less grassy / fresh-green aroma?; somewhat more green colour of leaf and infusion~; caffeine kick: sources disagree; much more yield?; pest & disease pressure: sources disagree.
- **Soil pH (higher; tea range ~3.3–6.5)**: bitterness: sources disagree; slightly less astringency (drying / puckering)~±; somewhat more umami / brothy freshness~; somewhat more floral / honey aroma?; caffeine kick: sources disagree; yield: sources disagree; slightly more pest & disease pressure?.
- **Soil fertility (organic matter, available N and P)**: slightly less bitterness?; slightly less astringency (drying / puckering); somewhat more umami / brothy freshness; slightly more pest & disease pressure?.
- **Years of continuous tea monoculture (soil sickness)**: slightly less bitterness~; slightly less astringency (drying / puckering)~; clearly less umami / brothy freshness?; slightly less sweetness?; somewhat less yield~; pest & disease pressure roughly unchanged (opposing effects cancel).
- **Nitrogen fertilisation (more)**: slightly less bitterness?; somewhat less astringency (drying / puckering)?; somewhat more umami / brothy freshness?; slightly more sweetness?; somewhat more green colour of leaf and infusion?; clearly more pest & disease pressure?.
- **Plucking interval (longer)**: much more yield.
- **Tree intercropping**: somewhat more bitterness; somewhat more astringency (drying / puckering) (mixed); much more umami / brothy freshness; slightly more pest & disease pressure? (mixed).
- **Legume intercropping / green manure (soybean, vetch)**: somewhat less bitterness; slightly less astringency (drying / puckering); somewhat more umami / brothy freshness; somewhat less caffeine kick; slightly more pest & disease pressure?.
- **Organic instead of chemical fertiliser (long-term)**: somewhat less bitterness~; slightly less astringency (drying / puckering)~; somewhat more umami / brothy freshness~; somewhat less caffeine kick~; slightly more pest & disease pressure?.
- **Shoot removal (plucking; pruning)**: clearly more bitterness?; somewhat more astringency (drying / puckering)?; somewhat more caffeine kick?; slightly more yield?; somewhat less pest & disease pressure? (mixed).
- **Leaf age (lower position on the shoot)**: somewhat less bitterness?; somewhat less astringency (drying / puckering)?; somewhat less umami / brothy freshness?; slightly less sweetness?; somewhat less floral / honey aroma?; somewhat more grassy / fresh-green aroma?; somewhat less caffeine kick~; slightly less pest & disease pressure?.
- **Chlorophyll content**: slightly more bitterness?; somewhat more astringency (drying / puckering)?; much less umami / brothy freshness?; slightly less sweetness?; somewhat less pest & disease pressure?.
- **Photosynthesis (net rate / capacity)**: somewhat more bitterness; clearly more astringency (drying / puckering).
- **Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break)**: slightly more bitterness?; somewhat more astringency (drying / puckering)?; clearly less umami / brothy freshness?; clearly less yield?; somewhat less pest & disease pressure?.
- **Theanine & free amino acids (umami / sweet)**: somewhat more pest & disease pressure?.
- **Catechins & polyphenols incl. EGCG (astringency)**: somewhat less pest & disease pressure~.
- **Flavonol glycosides & anthocyanins**: somewhat less pest & disease pressure~.
- **Caffeine & theobromine (bitterness)**: somewhat less pest & disease pressure~.
- **Physical & enzymatic defences (leaf toughness, lignin, wax, callose, PPO)**: somewhat less pest & disease pressure?.
- **Anthracnose / brown blight infection (Colletotrichum; mature leaves)**: slightly less bitterness~± (mixed); astringency (drying / puckering) roughly unchanged (opposing effects cancel); somewhat less green colour of leaf and infusion?; caffeine kick: sources disagree; clearly less yield; clearly more pest & disease pressure? (mixed).
- **Grey blight infection (Pestalotiopsis-like fungi; wounded mature leaves)**: somewhat more bitterness (mixed); slightly less astringency (drying / puckering) (mixed); much more caffeine kick; much more pest & disease pressure.
- **Fungal disease of the young shoot, field (blister blight; small leaf spot)**: clearly less bitterness?; somewhat less astringency (drying / puckering) (mixed); much less umami / brothy freshness?; slightly less sweetness?; clearly less floral / honey aroma?; clearly less grassy / fresh-green aroma?; somewhat less caffeine kick; clearly less yield; clearly more pest & disease pressure? (mixed).
- **Flushing & shoot growth (bud break, shoot growth, yield)**: slightly more yield.

## Cell provenance

| Cause → Outcome | Result | Paths (cause → node × weight) |
|---|---|---|
| SHADE → Bitterness | -0.25~* | SHADE → Total catechins -0.5~ × +0.5; SHADE → EGCG -0.5~ × +0.5; SHADE → Total polyphenols -0.5~ × +0.5; SHADE → Flavonol glycosides -0.5~ × +0.5; SHADE → Caffeine +0.5~ × +1 |
| SHADE → Astringency (drying / puckering) | -1~ | SHADE → Free amino acids (total) +0.5~ × -0.25; SHADE → Total catechins -0.5~ × +0.75; SHADE → EGCG -0.5~ × +0.75; SHADE → Total polyphenols -0.5~ × +0.75; SHADE → Flavonol glycosides -0.5~ × +1; SHADE → Caffeine +0.5~ × +0 |
| SHADE → Umami / brothy freshness | +0.75? | SHADE → Free amino acids (total) +0.5~ × +1; SHADE → Theanine +0.5~ × +0.75? |
| SHADE → Sweetness | +0.25? | SHADE → Theanine +0.5~ × +0.25? |
| SHADE → Floral / honey aroma | +0.25? | SHADE → Bound aroma precursors (glycosides) +0.5~ × +0.5? |
| SHADE → Green colour of leaf and infusion | +0.5~ | SHADE → Chlorophyll content +0.5~ × +1 |
| SHADE → Caffeine kick | +0.5~ | SHADE → Caffeine +0.5~ × +1 |
| SHADE → Pest & disease pressure | 0?* | SHADE → Free amino acids (total) +0.5~ × +0.5?; SHADE → Total polyphenols -0.5~ × -0.5?; SHADE → Leafhopper pressure (population / feeding / survival) -0.5? × +1 |
| HI-LIGHT → Bitterness | -0.5? | HI-LIGHT → Total catechins -0.25 × +0.5; HI-LIGHT → EGCG -0.25 × +0.5; HI-LIGHT → Non-galloylated catechins (C / EC / EGC) -0.75 × +0.25? |
| HI-LIGHT → Astringency (drying / puckering) | -0.5 | HI-LIGHT → Total catechins -0.25 × +0.75; HI-LIGHT → EGCG -0.25 × +0.75; HI-LIGHT → Non-galloylated catechins (C / EC / EGC) -0.75 × +0.25 |
| HI-LIGHT → Green colour of leaf and infusion | -0.5~ | HI-LIGHT → Chlorophyll content -0.5~ × +1 |
| UV-B → Bitterness | +0.5~ | UV-B → Total catechins +0.5~ × +0.5; UV-B → Flavonol glycosides +0.5~ × +0.5; UV-B → EGCG +0.5~ × +0.5 |
| UV-B → Astringency (drying / puckering) | +0.75~ | UV-B → Total catechins +0.5~ × +0.75; UV-B → Flavonol glycosides +0.5~ × +1; UV-B → EGCG +0.5~ × +0.75 |
| UV-B → Green colour of leaf and infusion | -0.25? | UV-B → Anthocyanins +0.5? × -0.5? |
| UV-B → Pest & disease pressure | -0.5? | UV-B → Blister blight infection (Exobasidium vexans; young shoot, field) -0.5? × +1 |
| LH-LONG → Bitterness | +0.5~ | LH-LONG → Total catechins +0.5~ × +0.5; LH-LONG → EGCG +0.5~ × +0.5; LH-LONG → Caffeine 0 × +1 |
| LH-LONG → Astringency (drying / puckering) | +0.75~ | LH-LONG → Total catechins +0.5~ × +0.75; LH-LONG → EGCG +0.5~ × +0.75; LH-LONG → Free amino acids (total) -1 × -0.25; LH-LONG → Caffeine 0 × +0 |
| LH-LONG → Umami / brothy freshness | -1? | LH-LONG → Free amino acids (total) -1 × +1; LH-LONG → Theanine -0.5~ × +0.75? |
| LH-LONG → Sweetness | -0.25? | LH-LONG → Theanine -0.5~ × +0.25? |
| LH-LONG → Floral / honey aroma | +0.25? | LH-LONG → Bound aroma precursors (glycosides) +0.5~ × +0.5? |
| LH-LONG → Caffeine kick | 0 | LH-LONG → Caffeine 0 × +1 |
| LH-LONG → Yield | -0.5 | LH-LONG → Yield -0.5 × +1 |
| LH-LONG → Pest & disease pressure | -0.75? | LH-LONG → Free amino acids (total) -1 × +0.5?; LH-LONG → Leaf thickness / toughness +0.5? × -0.5? |
| LH-DAYS → Bitterness | -0.5~ | DAMAGE → Total polyphenols -0.5~ × +0.5; DAMAGE → EGCG -0.5~ × +0.5; DAMAGE → Theobromine -0.5~ × +0? |
| LH-DAYS → Astringency (drying / puckering) | -0.5~ | DAMAGE → Total polyphenols -0.5~ × +0.75; DAMAGE → EGCG -0.5~ × +0.75 |
| LH-DAYS → Floral / honey aroma | +1? | LH-SHORT → Terpene volatiles (floral / woody) +1 × +1; LH-SHORT → α-farnesene +1 × +0.25?; LH-SHORT → Diendiol I +1 × +0.5? |
| LH-DAYS → Grassy / fresh-green aroma | +0.25 | DAMAGE → Green-leaf volatiles (grassy) +0.25 × +0.75 |
| LH-DAYS → Pest & disease pressure | +0.25? | DAMAGE → Total polyphenols -0.5~ × -0.5? |
| JA → Floral / honey aroma | +0.25? | JA → α-farnesene +0.5~ × +0.25? |
| ABA → Yield | 0± | ABA → Bud break / active flushing (opposite of dormancy) 0± × +0.5 |
| DREB17 → Yield | -0.25 | DREB17 → Bud break / active flushing (opposite of dormancy) -0.5 × +0.5 |
| ELICIT → Floral / honey aroma | +0.25? | WOUND → α-farnesene +0.5~ × +0.25? |
| ELICIT → Pest & disease pressure | -1? | NEROL → Callose +0.75 × -0.5?; NEROL → Lignin +0.5 × -0.25?; NEROL → Leafhopper pressure (population / feeding / survival) -0.75 × +1; NEROL → Anthracnose / brown blight infection (Colletotrichum; mature leaves) -0.75 × +1 |
| GROW-HORM → Yield | +0.25~ | ZEATIN → Bud break / active flushing (opposite of dormancy) +0.5~ × +0.5; GA → Bud break / active flushing (opposite of dormancy) +0.5? × +0.5 |
| AROMA → Floral / honey aroma | +0.5? | DIENDIOL → Hotrienol (formed in processing) +0.5? × +0.75 |
| HEAT → Umami / brothy freshness | -0.5? | HEAT → Theanine -0.75 × +0.75? |
| HEAT → Sweetness | -0.25? | HEAT → Theanine -0.75 × +0.25? |
| HEAT → Green colour of leaf and infusion | -0.5 | HEAT → Chlorophyll content -0.5 × +1 |
| HEAT → Pest & disease pressure | -1~ | HEAT → Leafhopper pressure (population / feeding / survival) -1 × +1; HEAT → Anthracnose / brown blight infection (Colletotrichum; mature leaves) -1~ × +1; HEAT → Blister blight infection (Exobasidium vexans; young shoot, field) -1 × +1 |
| CHILL → Bitterness | 0?* | CHILL → Total catechins -0.5? × +0.5; CHILL → Flavonol glycosides +0.5? × +0.5 |
| CHILL → Astringency (drying / puckering) | 0?* | CHILL → Free amino acids (total) +0.5~ × -0.25; CHILL → Total catechins -0.5? × +0.75; CHILL → Flavonol glycosides +0.5? × +1 |
| CHILL → Umami / brothy freshness | +0.5~± | CHILL → Free amino acids (total) +0.5~ × +1; CHILL → Theanine 0± × +0.75? |
| CHILL → Sweetness | +0.25?± | CHILL → Soluble sugars in the plucked shoot +1 × +0.25?; CHILL → Theanine 0± × +0.25? |
| CHILL → Floral / honey aroma | 0± | CHILL → Terpene volatiles (floral / woody) 0± × +1 |
| CHILL → Green colour of leaf and infusion | -0.25? | CHILL → Anthocyanins +0.5? × -0.5? |
| CHILL → Pest & disease pressure | +0.25? | CHILL → Free amino acids (total) +0.5~ × +0.5? |
| HUMID → Pest & disease pressure | +1? | HUMID → Leafhopper pressure (population / feeding / survival) +0.5? × +1; HUMID → Anthracnose / brown blight infection (Colletotrichum; mature leaves) +0.5? × +1; HUMID → Blister blight infection (Exobasidium vexans; young shoot, field) +1 × +1 |
| MONSOON → Yield | -0.25 | MONSOON → Yield -0.25 × +1 |
| ALT → Bitterness | -0.5?± | ALT → Total catechins 0± × +0.5; ALT → Caffeine -0.5? × +1; ALT → EGCG +0.25 × +0.5 |
| ALT → Astringency (drying / puckering) | 0?± | ALT → Free amino acids (total) +0.5? × -0.25; ALT → Total catechins 0± × +0.75; ALT → Caffeine -0.5? × +0; ALT → EGCG +0.25 × +0.75 |
| ALT → Umami / brothy freshness | +0.5? | ALT → Free amino acids (total) +0.5? × +1; ALT → Theanine 0 × +0.75? |
| ALT → Sweetness | 0? | ALT → Theanine 0 × +0.25? |
| ALT → Floral / honey aroma | +1 | ALT → Terpene volatiles (floral / woody) +0.75 × +1; ALT → Hotrienol (formed in processing) +1 × +0.75 |
| ALT → Caffeine kick | -0.5? | ALT → Caffeine -0.5? × +1 |
| ALT → Yield | -0.75? | ALT → Shoot growth (rate / weight) -0.5? × +1; ALT → Yield -0.5? × +1 |
| ALT → Pest & disease pressure | +0.75? | ALT → Free amino acids (total) +0.5? × +0.5?; ALT → Blister blight infection (Exobasidium vexans; young shoot, field) +0.5? × +1 |
| SUN-HRS → Yield | +0.5 | SUN-HRS → Yield +0.5 × +1 |
| SUN-HRS → Pest & disease pressure | -1 | SUN-HRS → Blister blight infection (Exobasidium vexans; young shoot, field) -1 × +1 |
| LEAF-WET → Pest & disease pressure | +1 | LEAF-WET → Blister blight infection (Exobasidium vexans; young shoot, field) +1 × +1 |
| SUMMER → Bitterness | +0.75? | SUMMER → Total catechins +0.5? × +0.5; SUMMER → Total polyphenols +0.5~ × +0.5; SUMMER → Caffeine +0.5~ × +1 |
| SUMMER → Astringency (drying / puckering) | +0.5? | SUMMER → Total catechins +0.5? × +0.75; SUMMER → Total polyphenols +0.5~ × +0.75; SUMMER → Caffeine +0.5~ × +0 |
| SUMMER → Umami / brothy freshness | 0?± | SUMMER → Theanine 0± × +0.75? |
| SUMMER → Sweetness | 0?± | SUMMER → Theanine 0± × +0.25? |
| SUMMER → Caffeine kick | +0.5~ | SUMMER → Caffeine +0.5~ × +1 |
| SUMMER → Pest & disease pressure | -0.25? | SUMMER → Total polyphenols +0.5~ × -0.5? |
| WARM-LONG → Bitterness | 0± | TEMP → Total catechins 0± × +0.5; TEMP → Caffeine 0± × +1 |
| WARM-LONG → Astringency (drying / puckering) | 0± | TEMP → Total catechins 0± × +0.75; TEMP → Caffeine 0± × +0 |
| WARM-LONG → Umami / brothy freshness | -0.5? | TEMP → Theanine -0.5? × +0.75? |
| WARM-LONG → Sweetness | -0.25? | TEMP → Theanine -0.5? × +0.25? |
| WARM-LONG → Caffeine kick | 0± | TEMP → Caffeine 0± × +1 |
| WARM-LONG → Yield | +0.75~ | TEMP → Shoot growth (rate / weight) +0.75 × +1; TEMP → Bud break / active flushing (opposite of dormancy) +0.5~ × +0.5; SHORT-DAY (inverted) → Bud break / active flushing (opposite of dormancy) -0.5~ × +0.5; SHORT-DAY (inverted) → Shoot growth (rate / weight) -0.5~ × +1 |
| WARM-LONG → Pest & disease pressure | +1~ | TEMP → Leafhopper pressure (population / feeding / survival) +1 × +1; TEMP → Anthracnose / brown blight infection (Colletotrichum; mature leaves) +0.5~ × +1 |
| WATER → Bitterness | -0.25~±* | DROUGHT (inverted) → Total catechins 0± × +0.5; DROUGHT (inverted) → Caffeine 0± × +1; DROUGHT (inverted) → Flavonol glycosides +0.5~ × +0.5; DROUGHT (inverted) → EGCG 0± × +0.5; DROUGHT (inverted) → Total polyphenols 0± × +0.5; RAIN → Total catechins -0.75 × +0.5; RAIN → Caffeine 0± × +1; RAIN → Total polyphenols +0.5~ × +0.5 |
| WATER → Astringency (drying / puckering) | -0.5~±* | DROUGHT (inverted) → Total catechins 0± × +0.75; DROUGHT (inverted) → Caffeine 0± × +0; DROUGHT (inverted) → Flavonol glycosides +0.5~ × +1; DROUGHT (inverted) → EGCG 0± × +0.75; DROUGHT (inverted) → Free amino acids (total) -0.5~ × -0.25; DROUGHT (inverted) → Total polyphenols 0± × +0.75; RAIN → Total catechins -0.75 × +0.75; RAIN → Caffeine 0± × +0; RAIN → Total polyphenols +0.5~ × +0.75 |
| WATER → Umami / brothy freshness | +0.75? | DROUGHT (inverted) → Theanine -0.5 × +0.75?; DROUGHT (inverted) → Free amino acids (total) -0.5~ × +1 |
| WATER → Sweetness | +0.25? | DROUGHT (inverted) → Theanine -0.5 × +0.25? |
| WATER → Floral / honey aroma | 0± | DROUGHT (inverted) → Terpene volatiles (floral / woody) 0± × +1 |
| WATER → Grassy / fresh-green aroma | -0.5? | DROUGHT (inverted) → Green-leaf volatiles (grassy) +0.5? × +0.75 |
| WATER → Green colour of leaf and infusion | +0.5~ | DROUGHT (inverted) → Chlorophyll content -0.5~ × +1 |
| WATER → Caffeine kick | 0± | DROUGHT (inverted) → Caffeine 0± × +1; RAIN → Caffeine 0± × +1 |
| WATER → Yield | +1? | DROUGHT (inverted) → Shoot growth (rate / weight) -1 × +1; DROUGHT (inverted) → Bud break / active flushing (opposite of dormancy) -0.5? × +0.5; DROUGHT (inverted) → Yield -0.5 × +1; RAIN → Bud break / active flushing (opposite of dormancy) +0.5? × +0.5; RAIN → Shoot growth (rate / weight) +0.75 × +1 |
| WATER → Pest & disease pressure | 0± | DROUGHT (inverted) → Free amino acids (total) -0.5~ × +0.5?; DROUGHT (inverted) → Total polyphenols 0± × -0.5?; DROUGHT (inverted) → Lignin +0.5~ × -0.25?; RAIN → Total polyphenols +0.5~ × -0.5? |
| SOIL-PH → Bitterness | 0± | SOIL-PH → Total catechins 0± × +0.5; SOIL-PH → Caffeine 0± × +1 |
| SOIL-PH → Astringency (drying / puckering) | -0.25~± | SOIL-PH → Free amino acids (total) +0.5~ × -0.25; SOIL-PH → Total catechins 0± × +0.75; SOIL-PH → Caffeine 0± × +0 |
| SOIL-PH → Umami / brothy freshness | +0.5~ | SOIL-PH → Free amino acids (total) +0.5~ × +1 |
| SOIL-PH → Floral / honey aroma | +0.5? | SOIL-PH → Terpene volatiles (floral / woody) +0.5? × +1 |
| SOIL-PH → Caffeine kick | 0± | SOIL-PH → Caffeine 0± × +1 |
| SOIL-PH → Yield | 0± | SOIL-PH → Shoot growth (rate / weight) 0± × +1 |
| SOIL-PH → Pest & disease pressure | +0.25? | SOIL-PH → Free amino acids (total) +0.5~ × +0.5? |
| SOIL-FERT → Bitterness | -0.25? | SOIL-FERT → EGCG -0.5 × +0.5; SOIL-FERT → Non-galloylated catechins (C / EC / EGC) +0.5 × +0.25? |
| SOIL-FERT → Astringency (drying / puckering) | -0.25 | SOIL-FERT → Free amino acids (total) +0.5 × -0.25; SOIL-FERT → EGCG -0.5 × +0.75; SOIL-FERT → Non-galloylated catechins (C / EC / EGC) +0.5 × +0.25 |
| SOIL-FERT → Umami / brothy freshness | +0.5 | SOIL-FERT → Free amino acids (total) +0.5 × +1 |
| SOIL-FERT → Pest & disease pressure | +0.25? | SOIL-FERT → Free amino acids (total) +0.5 × +0.5? |
| MONOCROP → Bitterness | -0.25~ | MONOCROP → Total polyphenols -0.5~ × +0.5 |
| MONOCROP → Astringency (drying / puckering) | -0.25~ | MONOCROP → Free amino acids (total) -0.5~ × -0.25; MONOCROP → Total polyphenols -0.5~ × +0.75 |
| MONOCROP → Umami / brothy freshness | -0.75? | MONOCROP → Free amino acids (total) -0.5~ × +1; MONOCROP → Theanine -0.5~ × +0.75? |
| MONOCROP → Sweetness | -0.25? | MONOCROP → Theanine -0.5~ × +0.25? |
| MONOCROP → Yield | -0.5~ | MONOCROP → Shoot growth (rate / weight) -0.5~ × +1 |
| MONOCROP → Pest & disease pressure | 0?* | MONOCROP → Free amino acids (total) -0.5~ × +0.5?; MONOCROP → Total polyphenols -0.5~ × -0.5? |
| N-FERT → Bitterness | -0.25? | N-FERT → Total polyphenols -0.5? × +0.5 |
| N-FERT → Astringency (drying / puckering) | -0.5? | N-FERT → Total polyphenols -0.5? × +0.75 |
| N-FERT → Umami / brothy freshness | +0.5? | N-FERT → Theanine +0.5? × +0.75? |
| N-FERT → Sweetness | +0.25? | N-FERT → Theanine +0.5? × +0.25? |
| N-FERT → Green colour of leaf and infusion | +0.5? | N-FERT → Chlorophyll content +0.5? × +1 |
| N-FERT → Pest & disease pressure | +0.75? | N-FERT → Leafhopper pressure (population / feeding / survival) +0.5? × +1; N-FERT → Total polyphenols -0.5? × -0.5? |
| PLK-INT → Yield | +1 | PLK-INT → Shoot growth (rate / weight) +1 × +1 |
| INTERCROP → Bitterness | +0.5 | INTERCROP → Total catechins +1 × +0.5 |
| INTERCROP → Astringency (drying / puckering) | +0.5* | INTERCROP → Free amino acids (total) +1 × -0.25; INTERCROP → Total catechins +1 × +0.75 |
| INTERCROP → Umami / brothy freshness | +1 | INTERCROP → Free amino acids (total) +1 × +1 |
| INTERCROP → Pest & disease pressure | +0.25?* | INTERCROP → Free amino acids (total) +1 × +0.5?; INTERCROP → Leafhopper pressure (population / feeding / survival) -0.5? × +1; INTERCROP → Blister blight infection (Exobasidium vexans; young shoot, field) +0.5? × +1 |
| LEGUME → Bitterness | -0.5 | LEGUME → Total polyphenols -0.25 × +0.5; LEGUME → Caffeine -0.5 × +1 |
| LEGUME → Astringency (drying / puckering) | -0.25 | LEGUME → Free amino acids (total) +0.5 × -0.25; LEGUME → Total polyphenols -0.25 × +0.75; LEGUME → Caffeine -0.5 × +0 |
| LEGUME → Umami / brothy freshness | +0.5 | LEGUME → Free amino acids (total) +0.5 × +1 |
| LEGUME → Caffeine kick | -0.5 | LEGUME → Caffeine -0.5 × +1 |
| LEGUME → Pest & disease pressure | +0.25? | LEGUME → Free amino acids (total) +0.5 × +0.5?; LEGUME → Total polyphenols -0.25 × -0.5? |
| ORG-FERT → Bitterness | -0.5~ | ORG-FERT → Caffeine -0.5~ × +1 |
| ORG-FERT → Astringency (drying / puckering) | -0.25~ | ORG-FERT → Free amino acids (total) +0.5~ × -0.25; ORG-FERT → Caffeine -0.5~ × +0 |
| ORG-FERT → Umami / brothy freshness | +0.5~ | ORG-FERT → Free amino acids (total) +0.5~ × +1 |
| ORG-FERT → Caffeine kick | -0.5~ | ORG-FERT → Caffeine -0.5~ × +1 |
| ORG-FERT → Pest & disease pressure | +0.25? | ORG-FERT → Free amino acids (total) +0.5~ × +0.5? |
| REMOVAL → Bitterness | +0.75? | PRUNE → Total catechins +0.5? × +0.5; PRUNE → Caffeine +0.5? × +1 |
| REMOVAL → Astringency (drying / puckering) | +0.5? | PRUNE → Total catechins +0.5? × +0.75; PRUNE → Caffeine +0.5? × +0 |
| REMOVAL → Caffeine kick | +0.5? | PRUNE → Caffeine +0.5? × +1 |
| REMOVAL → Yield | +0.25? | PLUCK → Bud break / active flushing (opposite of dormancy) +0.5? × +0.5 |
| REMOVAL → Pest & disease pressure | -0.5?* | PRUNE → Leafhopper pressure (population / feeding / survival) -0.5? × +1; PRUNE → Blister blight infection (Exobasidium vexans; young shoot, field) +0.5? × +1; PLUCK → Blister blight infection (Exobasidium vexans; young shoot, field) -0.5? × +1 |
| LEAF-AGE → Bitterness | -0.5? | LEAF-AGE → EGCG -0.5~ × +0.5; LEAF-AGE → Caffeine -0.5~ × +1; LEAF-AGE → Non-galloylated catechins (C / EC / EGC) +0.5? × +0.25?; LEAF-AGE → Total catechins -0.5? × +0.5 |
| LEAF-AGE → Astringency (drying / puckering) | -0.5? | LEAF-AGE → EGCG -0.5~ × +0.75; LEAF-AGE → Caffeine -0.5~ × +0; LEAF-AGE → Non-galloylated catechins (C / EC / EGC) +0.5? × +0.25; LEAF-AGE → Total catechins -0.5? × +0.75 |
| LEAF-AGE → Umami / brothy freshness | -0.5? | LEAF-AGE → Theanine -0.5~ × +0.75? |
| LEAF-AGE → Sweetness | -0.25? | LEAF-AGE → Theanine -0.5~ × +0.25? |
| LEAF-AGE → Floral / honey aroma | -0.5? | LEAF-AGE → Terpene volatiles (floral / woody) -0.5? × +1 |
| LEAF-AGE → Grassy / fresh-green aroma | +0.5? | LEAF-AGE → Green-leaf volatiles (grassy) +0.5? × +0.75 |
| LEAF-AGE → Caffeine kick | -0.5~ | LEAF-AGE → Caffeine -0.5~ × +1 |
| LEAF-AGE → Pest & disease pressure | -0.25? | LEAF-AGE → Lignin +0.5~ × -0.25? |
| CHL → Bitterness | +0.25? | CHL → Total catechins +0.5? × +0.5 |
| CHL → Astringency (drying / puckering) | +0.5? | CHL → Free amino acids (total) -0.75? × -0.25; CHL → Total catechins +0.5? × +0.75 |
| CHL → Umami / brothy freshness | -1? | CHL → Free amino acids (total) -0.75? × +1; CHL → Theanine -0.75? × +0.75? |
| CHL → Sweetness | -0.25? | CHL → Theanine -0.75? × +0.25? |
| CHL → Pest & disease pressure | -0.5? | CHL → Free amino acids (total) -0.75? × +0.5? |
| PHOTOSYN → Bitterness | +0.5 | PHOTOSYN → EGCG +1 × +0.5 |
| PHOTOSYN → Astringency (drying / puckering) | +0.75 | PHOTOSYN → EGCG +1 × +0.75 |
| FROST → Bitterness | +0.25? | FROST → Total polyphenols +0.5? × +0.5 |
| FROST → Astringency (drying / puckering) | +0.5? | FROST → Free amino acids (total) -0.75? × -0.25; FROST → Total polyphenols +0.5? × +0.75 |
| FROST → Umami / brothy freshness | -0.75? | FROST → Free amino acids (total) -0.75? × +1 |
| FROST → Yield | -0.75? | FROST → Yield -0.75 × +1; FROST → Bud break / active flushing (opposite of dormancy) -0.5? × +0.5 |
| FROST → Pest & disease pressure | -0.5? | FROST → Free amino acids (total) -0.75? × +0.5?; FROST → Total polyphenols +0.5? × -0.5? |
| AMINO → Pest & disease pressure | +0.5? | FREE-AA → Leafhopper pressure (population / feeding / survival) +0.5? × +1 |
| CATECHIN → Pest & disease pressure | -0.5~ | POLYPHEN → Leafhopper pressure (population / feeding / survival) -0.5? × +1; CATECH → Anthracnose / brown blight infection (Colletotrichum; mature leaves) -0.5~ × +1 |
| FLAV-GLY → Pest & disease pressure | -0.5~ | ANTHO → Anthracnose / brown blight infection (Colletotrichum; mature leaves) -0.5~ × +1 |
| ALKALOID → Pest & disease pressure | -0.5~ | CAFF → Anthracnose / brown blight infection (Colletotrichum; mature leaves) -0.5~ × +1 |
| DEFENCE → Pest & disease pressure | -0.5? | THICK → Leafhopper pressure (population / feeding / survival) -0.5? × +1 |
| ANTHRAC → Bitterness | -0.25~±* | ANTHRAC → EGCG -0.75 × +0.5; ANTHRAC → Flavonol glycosides +0.5~ × +0.5; ANTHRAC → Caffeine 0± × +1; ANTHRAC → Theobromine -0.5~ × +0? |
| ANTHRAC → Astringency (drying / puckering) | 0~±* | ANTHRAC → EGCG -0.75 × +0.75; ANTHRAC → Flavonol glycosides +0.5~ × +1; ANTHRAC → Caffeine 0± × +0 |
| ANTHRAC → Green colour of leaf and infusion | -0.5? | ANTHRAC → Anthocyanins +1 × -0.5? |
| ANTHRAC → Caffeine kick | 0± | ANTHRAC → Caffeine 0± × +1 |
| ANTHRAC → Yield | -0.75 | ANTHRAC → Yield -0.75 × +1 |
| ANTHRAC → Pest & disease pressure | +0.75?* | ANTHRAC → Callose +0.5~ × -0.5?; ANTHRAC → Anthracnose / brown blight infection (Colletotrichum; mature leaves) +1 × +1 |
| GREY-BLT → Bitterness | +0.5* | GREY-BLT → EGCG +1 × +0.5; GREY-BLT → Caffeine +1 × +1; GREY-BLT → Flavonol glycosides -1 × +0.5 |
| GREY-BLT → Astringency (drying / puckering) | -0.25* | GREY-BLT → EGCG +1 × +0.75; GREY-BLT → Caffeine +1 × +0; GREY-BLT → Flavonol glycosides -1 × +1 |
| GREY-BLT → Caffeine kick | +1 | GREY-BLT → Caffeine +1 × +1 |
| GREY-BLT → Pest & disease pressure | +1 | GREY-BLT → Grey blight infection (Pestalotiopsis-like fungi; wounded mature leaves) +1 × +1 |
| SHOOT-DIS → Bitterness | -0.75? | BLISTER → Total catechins -0.5 × +0.5; BLISTER → EGCG -0.75 × +0.5; BLISTER → Non-galloylated catechins (C / EC / EGC) +0.5 × +0.25?; BLISTER → Caffeine -0.5 × +1; LEAFSPOT → Total catechins -0.25 × +0.5; LEAFSPOT → EGCG -0.5~ × +0.5; LEAFSPOT → Non-galloylated catechins (C / EC / EGC) +0.75 × +0.25?; LEAFSPOT → Caffeine -0.5~ × +1 |
| SHOOT-DIS → Astringency (drying / puckering) | -0.5* | BLISTER → Total catechins -0.5 × +0.75; BLISTER → EGCG -0.75 × +0.75; BLISTER → Non-galloylated catechins (C / EC / EGC) +0.5 × +0.25; BLISTER → Caffeine -0.5 × +0; BLISTER → Free amino acids (total) -0.5 × -0.25; LEAFSPOT → Total catechins -0.25 × +0.75; LEAFSPOT → EGCG -0.5~ × +0.75; LEAFSPOT → Non-galloylated catechins (C / EC / EGC) +0.75 × +0.25; LEAFSPOT → Caffeine -0.5~ × +0; LEAFSPOT → Free amino acids (total) -0.75 × -0.25 |
| SHOOT-DIS → Umami / brothy freshness | -1? | BLISTER → Free amino acids (total) -0.5 × +1; BLISTER → Theanine -0.5 × +0.75?; LEAFSPOT → Free amino acids (total) -0.75 × +1; LEAFSPOT → Theanine -1 × +0.75? |
| SHOOT-DIS → Sweetness | -0.25? | BLISTER → Theanine -0.5 × +0.25?; BLISTER → Soluble sugars in the plucked shoot +0.75 × +0.25?; LEAFSPOT → Theanine -1 × +0.25?; LEAFSPOT → Soluble sugars in the plucked shoot +0.5 × +0.25? |
| SHOOT-DIS → Floral / honey aroma | -0.75? | BLISTER → Total volatiles (overall aroma load) -0.75 × +0.25?; LEAFSPOT → Total volatiles (overall aroma load) -1 × +0.25?; LEAFSPOT → Terpene volatiles (floral / woody) -0.75 × +1 |
| SHOOT-DIS → Grassy / fresh-green aroma | -0.75? | BLISTER → Total volatiles (overall aroma load) -0.75 × +0.25?; BLISTER → Green-leaf volatiles (grassy) -1 × +0.75; LEAFSPOT → Total volatiles (overall aroma load) -1 × +0.25? |
| SHOOT-DIS → Caffeine kick | -0.5 | BLISTER → Caffeine -0.5 × +1; LEAFSPOT → Caffeine -0.5~ × +1 |
| SHOOT-DIS → Yield | -0.75 | BLISTER → Yield -0.75 × +1 |
| SHOOT-DIS → Pest & disease pressure | +0.75?* | BLISTER → Free amino acids (total) -0.5 × +0.5?; BLISTER → Blister blight infection (Exobasidium vexans; young shoot, field) +1 × +1; LEAFSPOT → Free amino acids (total) -0.75 × +0.5?; LEAFSPOT → Small leaf spot infection (Didymella segeticola; young shoot, field) +1 × +1 |
| GROWTH → Yield | +0.25 | BUDBREAK → Shoot growth (rate / weight) +0.25 × +1 |

---
Generated by `scripts/relevance_matrix.py` from `edges.csv`, `groups.csv`, `outcomes.csv` and `relevance.csv`.
