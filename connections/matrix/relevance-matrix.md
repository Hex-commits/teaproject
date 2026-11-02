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
| FLORAL | Floral aroma | drinker | More perfumed (linalool, geraniol, nerolidol); prized in oolongs |
| HONEY | Honey / fruity note | drinker | The honey note of bug-bitten teas such as Oriental Beauty (hotrienol) |
| GRASSY | Grassy / fresh-green aroma | drinker | Greener, 'clean' leafy smell; fresh in green tea, raw if excessive |
| AGED | Aged / woody / stale aroma | drinker | Woody, stale, camphor-herbal 'aged' note; prized in aged pu-erh and dark tea, a fault in green tea |
| LEAF-COL | Green colour of the leaf | drinker | Brighter, deeper green dry and infused leaf; valued in green tea (appearance 25 % of the grading score) |
| LIQ-COL | Green-yellow infusion (not brown) | drinker | Fresh green-yellow liquor; oxidation and browning turn it brown |
| CLARITY | Clarity of the infusion | drinker | Clear liquor; hard water gives haze, tea cream and a surface film |
| BRIGHT | Brightness of a black-tea liquor | drinker | Bright orange-red liquor (theaflavins) rather than dull brown |
| ALERT | Alertness and attention (caffeine kick) | drinker | Faster, more accurate attention and more alert mood for 1–2 h; caffeine does most of it |
| CALM | Calm / stress relief | drinker | More relaxed; claimed for theanine-rich, low-caffeine teas (e.g. gyokuro), evidence weak |
| IRON | Iron absorbed from a meal | drinker | More non-haem iron absorbed; tea drunk with a meal lowers it |
| YIELD | Yield | grower | More harvestable shoots |
| PESTS | Pest & disease pressure | grower | More crop loss (unless the goal is bug-bitten tea) |

## Which measured things actually matter

Every effect in the detailed matrix, ranked by how strongly it reaches something a drinker or grower notices.

| Measured effect | Relevance | Drives (weight) | Basis |
|---|---|---|---|
| Aged / woody / stale aroma (methoxybenzenes, cedrol, linalool oxides) | **Key driver** | AGED +1 | Same thing |
| Anthracnose / brown blight infection (Colletotrichum; mature leaves) | **Key driver** | PESTS +1 | Same thing |
| Blister blight infection (Exobasidium vexans; young shoot, field) | **Key driver** | PESTS +1 | Same thing |
| Browning / darkening of the infusion | **Key driver** | LIQ-COL -1 | Browning replaces the yellow-green of a green tea infusion with brown |
| Caffeine | **Key driver** | BITTER +1, ASTRINGE +0, ALERT +1, CALM -0.25~ | Caffeine alone reproduces 46–58 % of infusion bitterness; single largest bitter compound (threshold 500 µM, li2022); Caffeine solutions had very low astringency and did not change astringency when added to the astringent compounds; Caffeine drives the attention gains: 75 mg improved attention tasks and mood within 30 min (dodd2015); theanine + caffeine vs placebo SMD 0.20–0.71 on attention in hour 2, 'likely attributable to caffeine' (payne2025); Green tea with a third of the caffeine lowered salivary α-amylase 73.9 → 64.7 U/mL (−12 %) and improved sleep reports in middle-aged adults (unno2017-lcgt); morning α-amylase fell in elderly drinkers (unno2017-eld, n = 10); caffeine counteracts theanine (claim behind the CE/TA ratio, unno2025) |
| Chlorophyll content | **Key driver** | LEAF-COL +1 | Chlorophyll + chlorophyllide vs brown breakdown products tracked the colour ranking of dry tea; infusion colour differed little |
| EGCG | **Key driver** | ASTRINGE +0.75, BITTER +0.5, CALM -0.25? | Astringency dose-over-threshold 1.19–1.43; Bitterness dose-over-threshold 0.86–1.04; adds bitterness in mixture; EGCG counteracts theanine and arginine (claim behind the CE/TA ratio) |
| Flavonol glycosides | **Key driver** | ASTRINGE +1, BITTER +0.5 | Dose-over-threshold 1.2–5.9, the highest of all compounds measured ('velvety' astringency); Enhance caffeine bitterness |
| Free amino acids (total) | **Key driver** | UMAMI +1, ASTRINGE -0.25, PESTS +0.5? | Main umami / 'fresh-brisk' factor; highest-amino-acid tea had highest umami; Umami vs astringency r = −0.56; amino acids buffer polyphenol astringency (phenol : amino-acid ratio); Amino-acid-rich leaves attract leafhoppers |
| Green-leaf volatiles (grassy) | **Key driver** | GRASSY +0.75 | Leaf alcohol among the 'clean fragrance' odorants (high dilution factor) |
| Grey blight infection (Pestalotiopsis-like fungi; wounded mature leaves) | **Key driver** | PESTS +1 | Same thing |
| Haze, tea cream and surface film (scum) | **Key driver** | CLARITY -1 | Haze and film are the opposite of a clear liquor |
| Hotrienol (formed in processing) | **Key driver** | HONEY +0.75 | Odour activity 10–24 ×; the honey note |
| Leafhopper pressure (population / feeding / survival) | **Key driver** | PESTS +1 | Same thing |
| Shoot growth (rate / weight) | **Key driver** | YIELD +1 | Yield = shoot number × shoot weight |
| Terpene volatiles (floral / woody) | **Key driver** | FLORAL +1 | Linalool odour activity 1,900–3,200 ×; geraniol 18–23 ×; (E)-nerolidol 16–62 × |
| Theabrownins (dark brown polymers) | **Key driver** | BRIGHT -0.75, ASTRINGE -0.25? | Theaflavin index negatively correlated with theabrownins and total liquor colour (R² > 0.7): dull, dark liquor; Theabrownins negatively associated with bitterness and astringency; give the mellow taste (claim) |
| Theaflavins (orange, 'bright' black-tea pigment) | **Key driver** | BRIGHT +0.75, ASTRINGE +0.5? | Theaflavin index (10TFRB) vs liquor brightness R² > 0.7; theaflavins give the bright orange-gold liquor; Theaflavin digallate is astringent and adds 'strength' / briskness (claim) |
| Theanine | **Key driver** | UMAMI +0.75?, SWEET +0.25?, ALERT +0±, CALM +0.25~ | Main sweet/umami compound (claim); > 60 % of free amino acids; Claimed sweet note; Theanine alone (≥50 mg) sped choice reaction time (SMD −0.35, payne2025) and visual reaction time (−15 ms; simple reaction time and Stroop n.s.; matyus2025); at tea-like doses (50 mg theanine + 75 mg caffeine) theanine cancelled caffeine's attention and mood gains (dodd2015); a single 100 mg dose showed no gain beyond the baseline gap (baba2021); 200 mg a day for 4 weeks: anxiety, depression and sleep scores improved within the theanine period, but not significantly vs placebo except sleep latency (hidese2019); 200 mg blunted the blood-pressure rise under a mental task and lowered tension-anxiety (yoto2012, n = 14); low-ratio matcha lowered anxiety vs a high-ratio matcha (unno2018-matcha, n = 39); relaxation and sleep evidence inconclusive (payne2025) |
| Thearubigins (red-brown black-tea pigment) | **Key driver** | BRIGHT -0.5~, IRON -1~ | More thearubigins → lower liquor lightness (TRs = 60.0 − 0.568 L); Black-tea tannins are mostly oxidised polymers (thearubigins); black tea inhibits iron absorption at least as much as green tea |
| Total catechins | **Key driver** | ASTRINGE +0.75, BITTER +0.5, IRON -0.5± | Galloylated catechins dominate; catechins are 70–80 % of polyphenols; Catechins r > 0.5 with bitterness; Green tea with a meal: 12.1 → 8.9 %, n.s. (−26 %) |
| Total polyphenols | **Key driver** | ASTRINGE +0.75, BITTER +0.5, PESTS -0.5?, IRON -1 | Total polyphenols r > 0.5 with astringency; highest-polyphenol tea most astringent; Total polyphenols r > 0.5 with bitterness; Polyphenol-rich leaves deter leafhoppers; Black tea with a meal: iron absorption 18.2 → 7.1 % (150 mL) and 19.7 → 5.6 % (300 mL), −61 to −72 %; other single-meal studies −20 % to −90 % (delimont2017); a black-tea-based polyphenol supplement cut fractional absorption 5.21 → 3.01 % (−42 %, stable isotopes, buerkli2022) |
| Yield | **Key driver** | YIELD +1 | Same thing |
| Anthocyanins | **Contributor** | LEAF-COL -0.5? | Purple pigment masks green in young leaves |
| Bound aroma precursors (glycosides) | **Contributor** | FLORAL +0.5? | Glycoside-bound linalool/benzyl alcohol, released during processing; size depends on processing |
| Bud break / active flushing (opposite of dormancy) | **Contributor** | YIELD +0.5 | More active (non-dormant) shoots → more pluckable shoots |
| Callose | **Contributor** | PESTS -0.5? | Seals stylet insertion sites |
| Diendiol I | **Contributor** | HONEY +0.5? | Precursor that becomes hotrienol during processing |
| Leaf thickness / toughness | **Contributor** | PESTS -0.5? | Tough leaves are harder to pierce |
| Glutathione | **Minor** | UMAMI +0.25~, ASTRINGE +0.25~, BITTER +0.25~ | Added at 40 µg/mL (×4–6 the 6–10 µg/mL of a 1:50 green-tea infusion): kokumi (thickness) and umami up; The same addition also raised astringency; The same addition also raised bitterness |
| Lignin | **Minor** | PESTS -0.25? | Physical barrier |
| Non-galloylated catechins (C / EC / EGC) | **Minor** | ASTRINGE +0.25, BITTER +0.25? | EGC dose-over-threshold 0.52–0.69, EC 0.02–0.03: below threshold; Claimed to enhance bitterness |
| Soluble sugars in the plucked shoot | **Minor** | SWEET +0.25? | han2024 credits sugars for the sweeter taste of blister-blight tea (panel: 'strong sweetness'). zhong2023: soluble sugars in green tea sit below taste threshold. Derived: 44.7 mg/g × 3 g in 150 ml ≈ 0.9 g/l even at full extraction. Kept weak |
| Total volatiles (overall aroma load) | **Minor** | FLORAL +0.25?, GRASSY +0.25? | Less total volatile load = weaker overall aroma; no odour-activity data for the lost compounds; The largest single loss in blister blight was (Z)-3-hexenyl acetate, a green-leaf note |
| α-farnesene | **Minor** | FLORAL +0.25? | Woody / sweet / floral descriptor; no odour-activity data |
| Theobromine | **Not perceptible: safe to ignore for quality** | BITTER +0± | Bitterness was fully reconstituted from caffeine + 6 polyphenols without theobromine (ye2025). But caffeine-free C. gymnogyna green tea (theobromine 2.2 %, no caffeine) was the most bitter of three wild-Camellia teas (zeng2022, 20 panelists); theobromine binds TAS2R bitter receptors (cited) |
| Chlorophyll a/b ratio | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Coarser plucking standard (bud + 3–4 leaves instead of bud + 1–2) | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| CsDREB17 expression | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Cuticular wax alkanes | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break) | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Heat stress (> 35 °C) | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Jasmonic acid | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Leaf / canopy temperature | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Overwintering-leaf share of canopy photosynthesis | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Photosynthesis (net rate / capacity) | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Polyphenol oxidase activity | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Relative humidity (higher) | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Salicylic acid | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Soil fertility (organic matter, available N and P) | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Soil pH (higher; tea range ~3.3–6.5) | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Soluble sugars in the bud | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Stems (internodes) kept in the plucked leaf | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Temperature (warmer; within ~12–30 °C) | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Visible leaf damage (hopperburn) | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |
| Zeatin (cytokinin) | **Mechanism only: matters only through the nodes it changes** | — | Upstream step (signal, physiology or phenology) |

## Relevance matrix

Rows are outcomes, columns are causes (codes as in [matrix-compact.md](matrix-compact.md)). `*` = the cause pushes this outcome both ways through different compounds, and the net is small.

<div style="overflow-x:auto">

| Outcome ↓ / Cause → | SHADE | HI-LIGHT | UV-B | LH-LONG | LH-DAYS | JA | ABA | DREB17 | SA | ELICIT | GROW-HORM | AROMA | HEAT | CHILL | HUMID | MONSOON | ALT | SUN-HRS | LEAF-WET | WARM-LONG | WATER | SOIL-PH | SOIL-FERT | MONOCROP | ASSAMICA | ALBINO | PURPLE | NO-CAF | N-FERT | PLK-INT | INTERCROP | LEGUME | ORG-FERT | REMOVAL | SUMMER | AUTUMN | LATE-SPR | COARSE | STEMS | MACHINE | WITHER | SUN-WITHER | OXID | FERM-TEMP | DRYING | FIX | TOSS | YELLOW | ROAST | PILE-FERM | FLOWERING | AGE-RAW | AGE-RIPE | SHELF | STORE-T | ALK-W | HARD-W | IRON-W | BREW-T | STEEP | LEAF-RATIO | RESTEEP | COLD-BREW | BAG | POT-STEEL | POT-CLAY | MILK | LEAF-AGE | CHL | PHOTOSYN | FROST | TREE-AGE | AMINO | CATECHIN | FLAV-GLY | ALKALOID | DEFENCE | LEAF-TEMP | OLD-LEAF | ANTHRAC | GREY-BLT | SHOOT-DIS | BUD-SUGAR | GROWTH |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **Bitterness** | -0.25~* | -0.5? | +0.5~ | +0.25~* | -0.5~± |  |  |  |  |  |  |  |  | 0?* |  |  | -0.75± |  |  | -0.25± | 0±* | 0± | -0.25? | -0.25~ | +0.75?± | -0.5~±* |  | -1± | 0~±* | -0.25 | +0.5 | -0.5 | -0.5~ | +0.75? | +0.75~± | +0.25± | +0.5 | -0.75 | -0.25 | -0.75 | 0~* |  | -0.75 | -0.5 |  | 0 | -0.25? | -0.5~ | -0.25 | -1± | -0.5 | -0.5~ | -0.75 | -0.25~ | -0.25~ | -0.75?± | -0.75 | -0.25 | +0.75~ | +0.75~ | +0.75~ | -0.75?± | -0.75?± | +0.5 | +0.25 |  | -0.5~ | -0.5? | +0.25? | +0.5 | +0.25? | -0.25± |  |  |  |  | -0.25? | +0.25~ |  | -0.25~±* | +0.5* | -0.75? |  |  |
| **Astringency (drying / puckering)** | -1~ | -0.5 | +0.75~ | +0.5~* | -0.5~ |  |  |  |  |  |  |  |  | 0?* |  |  | -0.5± |  |  | -0.25± | -0.25~±* | -0.25~± | -0.25 | -0.25~ | +1± | -0.25~±* |  | 0 | -0.5~± | 0 | +0.5* | -0.25 | -0.25~ | +0.75? | +0.75~± | +0.25± | +0.5 | -0.25 | -0.25 | -1 | -0.75~ |  | -1?± | -0.75?± | +0.25 | -0.25 | -0.25?* | -0.75~ | -0.25? | -0.75?±* | -0.5 | -0.5? | -0.75 | -0.5~ | -0.25~ | -1± | -1 | -0.25 | +0.75? | +0.5~ | +0.25~ | -0.5~± | -0.5± | 0 | +0.25? | 0~ | -0.5~ | -0.5? | +0.5? | +0.75 | +0.5? | -0.5± |  |  |  |  | -0.25?* | +0.25~ |  | 0~±* | -0.25* | -0.5* |  |  |
| **Umami / brothy freshness** | +0.75? |  |  | -1? |  |  |  |  |  |  |  |  | -0.5? | +0.25?± |  |  | 0?± |  |  | -0.5? | +0.75? | +0.5~ | +0.5 | -0.75? | -0.5 | +1? |  |  | +0.75? |  | +1 | +0.5 | +0.5~ | -0.75? | -0.75? | -0.75?± | -0.75? | -0.25 | +1? | -0.5? | +0.25?±* |  | 0 |  | -1? | +0.5 | +0.5~ |  | -1? | -1 | -1? | -0.75 | -0.5 |  |  |  |  |  | +0.25~ | +0.5? | +0.5~ | -0.5? |  |  |  | +0.25~ |  | -0.5? | -1? |  | -0.75? | 0?± |  |  |  |  |  |  |  |  |  | -1? |  |  |
| **Sweetness** | +0.25? |  |  | -0.25? |  |  |  |  |  |  |  |  | -0.25? | +0.25?± |  |  | 0?± |  |  | -0.25? | +0.25? |  |  | -0.25? | 0? | +0.25? |  |  | +0.25? |  |  |  |  | -0.25? | -0.25? | -0.25?± | -0.25? |  | +0.25? | -0.25? | -0.25?± |  |  |  | -0.25? |  |  |  | -0.25? | 0?± | -0.25? |  |  |  |  |  |  |  | 0? | +0.25? |  | -0.25? |  |  |  |  | +0.5~ | -0.25? | -0.25? |  |  | 0?± |  |  |  |  |  |  |  |  |  | -0.25? |  |  |
| **Floral aroma** | +0.25? |  |  | +0.25? | +1? | +0.25? |  |  |  | +0.25? |  |  |  | 0± |  |  | +0.75 |  |  |  | +0.25± | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  | -0.5~ | -0.5± |  | -0.5 |  |  | +0.5± | +0.25 |  |  |  | -1? | +0.5? |  | -0.75? |  |  | -0.75 |  |  |  | 0?± | 0?± | 0?± | +0.25? | 0?± |  |  |  | +0.25? |  |  |  | -0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.75? |  |  |
| **Honey / fruity note** |  |  |  |  | +0.5? |  |  |  |  |  |  | +0.5? |  |  |  |  | +0.75 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0± |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Grassy / fresh-green aroma** |  |  |  |  | +0.25 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +0.25± |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0?± |  | +0.25 |  |  |  |  |  |  |  | -0.25? |  |  |  |  |  |  |  |  |  | 0?± | 0?± | -0.5± | +0.25? | 0?± |  |  |  | +0.25? |  |  |  | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.75? |  |  |
| **Aged / woody / stale aroma** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | +1 |  | +1 | +0.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Green colour of the leaf** | +0.5~ | -0.5~ | -0.25? |  |  |  |  |  |  |  |  |  | -0.5 | -0.25? |  |  |  |  |  | +0.5 | +0.5~ |  |  |  |  | -1 | -0.5? |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5~ |  |  |  |  |  |  | -0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5? |  |  |  |  |
| **Green-yellow infusion (not brown)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.5 | -1 |  | -0.75~ |  |  |  | -1 | -0.75 |  | -0.5 |  |  |  | +0.5~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Clarity of the infusion** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Brightness of a black-tea liquor** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.75~± | -0.5~±* |  |  | +0.5~ |  | -0.5 | -0.75± |  | -0.5~ | -0.5~ |  |  |  |  |  | +0.25~* |  |  |  |  |  | 0~ |  |  |  |  |  |  |  |  |  |  |  | +0.25?* |  |  |  |  |  |  |  |
| **Alertness and attention (caffeine kick)** | +0.5~± |  |  | 0~± |  |  |  |  |  |  |  |  | 0± | 0± |  |  | -0.5± |  |  | -0.25± | 0± | 0± |  | 0~± | 0± | -0.5± |  | -1 | +0.25± | -0.25 |  | -0.5 | -0.5~ | +0.5?± | 0± | +0.25± | +0.25± | -0.75 | -0.25± | 0~± | +0.25± |  |  |  | 0± |  | 0 | -0.25~ | 0± | 0± | 0± | 0 | -0.25 |  |  | 0± |  |  | +0.5± | +0.75± | +0.5~ | -0.5± | -0.75 | +0.5 | +0.25 |  |  | -0.5~± | 0± |  |  | 0± |  |  |  |  |  |  |  | 0± | +1 | -0.5± |  |  |
| **Calm / stress relief** | 0? | 0? | -0.25? | -0.25? | +0.25? |  |  |  |  |  |  |  | -0.25~ | 0~± |  |  | 0?± |  |  | 0?± | +0.25~± | 0~± | +0.25? | -0.25~ | -0.25?± | +0.5?± |  | +0.25~ | 0~ | 0~ |  | +0.25~ | +0.25~ | -0.25? | -0.25?± | -0.25~± | -0.25? | +0.25~ | +0.25~ | -0.25~ | -0.25~± |  | +0.25? |  | -0.25~ | 0? | 0? | 0~ | -0.25~ | +0.25?± | 0? | +0.25? | +0.25? |  |  | +0.25?± | +0.25? |  | -0.25~ | 0~ | -0.25~ | 0~± | +0.25?± | -0.25~ | 0~ |  |  | 0? | -0.25~ | -0.25? |  | +0.25?± |  |  |  |  | +0.25? |  |  | +0.25?± | -0.5? | +0.25? |  |  |
| **Iron absorbed from a meal** | +0.75~± | +0.25± | -0.25~± | -0.25~± | +0.5~ |  |  |  |  |  |  |  |  | +0.25?± |  |  | +0.25± |  |  | +0.25± | -0.25±* | 0± |  | +0.5~ | -0.5± | +0.75± |  |  | +0.25~± |  | -0.5± | +0.25 |  | -0.25?± | -0.75~± | -0.25± |  | +0.25 |  | +0.5± | +0.25± |  | +0.25~±* | +0.75~± |  |  |  | +0.25~± | +0.25± | +1± | +0.25 | 0~* | -0.25~* | +0.25~± | +0.25~± | +0.5± | +0.5± | +0.25± | -1~± | -0.5~± | -0.5~ | +0.5~ | +0.5 |  | -0.5~ |  |  | +0.25?± | -0.25?± |  | -0.5? |  |  |  |  |  | -0.5? | -0.25~ |  |  |  | +0.25± |  |  |
| **Yield** |  |  |  | -0.5 |  |  | -0.25? | -0.25 |  |  | +0.25~ |  |  |  |  | -0.25 | -0.75? | +0.5 |  | +0.75~ | +1? | 0± |  | -0.5~ |  |  |  |  | +0.5 | +0.25* |  |  |  | +0.75? |  |  |  |  |  | -1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.75? |  |  |  |  |  |  |  | +0.25 | -0.75 |  | -0.75 | +0.25? | +0.25 |
| **Pest & disease pressure** | 0?* |  | -0.5? | -0.75? | 0± |  |  |  | -0.5~ | -1? |  |  | -1~ | +0.25? | +1? |  | +0.5?± | -1 | +1 | +1~ | 0± | +0.25? | +0.25? | 0?* | -0.25? | +0.5? |  |  | +0.75?± | -0.5? | +0.25?* | +0.25? | +0.25? | -0.5?* | -0.5? | -0.25?± | -0.25? | -0.25? | +0.5? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | -0.25? | -0.5? |  | -0.5? | 0?± | +0.5? | -0.5~ | -0.5~ | -0.5~ | -0.5? | -0.25? |  | +0.75?* | +1 | +0.75?* |  |  |

</div>

## In plain words

- **Shade (light reduced below ambient)**: slightly less bitterness~ (mixed); much less astringency (drying / puckering)~; clearly more umami / brothy freshness?; slightly more sweetness?; slightly more floral aroma?; somewhat more green colour of the leaf~; somewhat more alertness and attention (caffeine kick)~±; clearly more iron absorbed from a meal~±; pest & disease pressure roughly unchanged (opposing effects cancel).
- **Light above photosynthetic optimum**: somewhat less bitterness?; somewhat less astringency (drying / puckering); somewhat less green colour of the leaf~; slightly more iron absorbed from a meal±.
- **UV-B exposure**: somewhat more bitterness~; clearly more astringency (drying / puckering)~; slightly less green colour of the leaf?; slightly less calm / stress relief?; slightly less iron absorbed from a meal~±; somewhat less pest & disease pressure?.
- **Leafhopper feeding (~3 weeks)**: slightly more bitterness~ (mixed); somewhat more astringency (drying / puckering)~ (mixed); much less umami / brothy freshness?; slightly less sweetness?; slightly more floral aroma?; alertness and attention (caffeine kick): sources disagree; slightly less calm / stress relief?; slightly less iron absorbed from a meal~±; somewhat less yield; clearly less pest & disease pressure?.
- **Leafhopper feeding & visible damage (days)**: somewhat less bitterness~±; somewhat less astringency (drying / puckering)~; much more floral aroma?; somewhat more honey / fruity note?; slightly more grassy / fresh-green aroma; slightly more calm / stress relief?; somewhat more iron absorbed from a meal~; pest & disease pressure: sources disagree.
- **Jasmonic acid**: slightly more floral aroma?.
- **Abscisic acid**: slightly less yield?.
- **CsDREB17 expression**: slightly less yield.
- **Salicylic acid**: somewhat less pest & disease pressure~.
- **Defence elicitors (wounding; (E)-nerolidol vapour)**: slightly more floral aroma?; much less pest & disease pressure?.
- **Growth hormones (zeatin; gibberellin)**: slightly more yield~.
- **Floral / honey aroma (terpenes, diendiol I → hotrienol, bound precursors)**: somewhat more honey / fruity note?.
- **Heat stress (> 35 °C)**: somewhat less umami / brothy freshness?; slightly less sweetness?; somewhat less green colour of the leaf; alertness and attention (caffeine kick): sources disagree; slightly less calm / stress relief~; much less pest & disease pressure~.
- **Chilling / cold acclimation (about 0–10 °C, no ice)**: bitterness roughly unchanged (opposing effects cancel); astringency (drying / puckering) roughly unchanged (opposing effects cancel); slightly more umami / brothy freshness?±; slightly more sweetness?±; floral aroma: sources disagree; slightly less green colour of the leaf?; alertness and attention (caffeine kick): sources disagree; calm / stress relief: sources disagree; slightly more iron absorbed from a meal?±; slightly more pest & disease pressure?.
- **Relative humidity (higher)**: much more pest & disease pressure?.
- **Heavy / prolonged monsoon rain (season total, late retreat)**: slightly less yield.
- **Altitude (higher)**: clearly less bitterness±; somewhat less astringency (drying / puckering)±; umami / brothy freshness: sources disagree; sweetness: sources disagree; clearly more floral aroma; clearly more honey / fruity note; somewhat less alertness and attention (caffeine kick)±; calm / stress relief: sources disagree; slightly more iron absorbed from a meal±; clearly less yield?; somewhat more pest & disease pressure?±.
- **Sunshine hours (more; less cloud)**: somewhat more yield; much less pest & disease pressure.
- **Leaf wetness duration (longer)**: much more pest & disease pressure.
- **Warm temperature & long days (growing season; within ~12–30 °C)**: slightly less bitterness±; slightly less astringency (drying / puckering)±; somewhat less umami / brothy freshness?; slightly less sweetness?; somewhat more green colour of the leaf; slightly less alertness and attention (caffeine kick)±; calm / stress relief: sources disagree; slightly more iron absorbed from a meal±; clearly more yield~; much more pest & disease pressure~.
- **Water supply (more; drought = less)**: bitterness roughly unchanged (opposing effects cancel); slightly less astringency (drying / puckering)~± (mixed); clearly more umami / brothy freshness?; slightly more sweetness?; slightly more floral aroma±; slightly more grassy / fresh-green aroma±; somewhat more green colour of the leaf~; alertness and attention (caffeine kick): sources disagree; slightly more calm / stress relief~±; slightly less iron absorbed from a meal± (mixed); much more yield?; pest & disease pressure: sources disagree.
- **Soil pH (higher; tea range ~3.3–6.5)**: bitterness: sources disagree; slightly less astringency (drying / puckering)~±; somewhat more umami / brothy freshness~; somewhat more floral aroma?; alertness and attention (caffeine kick): sources disagree; calm / stress relief: sources disagree; iron absorbed from a meal: sources disagree; yield: sources disagree; slightly more pest & disease pressure?.
- **Soil fertility (organic matter, available N and P)**: slightly less bitterness?; slightly less astringency (drying / puckering); somewhat more umami / brothy freshness; slightly more calm / stress relief?; slightly more pest & disease pressure?.
- **Years of continuous tea monoculture (soil sickness)**: slightly less bitterness~; slightly less astringency (drying / puckering)~; clearly less umami / brothy freshness?; slightly less sweetness?; alertness and attention (caffeine kick): sources disagree; slightly less calm / stress relief~; somewhat more iron absorbed from a meal~; somewhat less yield~; pest & disease pressure roughly unchanged (opposing effects cancel).
- **Assam-type genotype (var. assamica, large leaf; vs China type / var. sinensis)**: clearly more bitterness?±; much more astringency (drying / puckering)±; somewhat less umami / brothy freshness; alertness and attention (caffeine kick): sources disagree; slightly less calm / stress relief?±; somewhat less iron absorbed from a meal±; slightly less pest & disease pressure?.
- **Albino / yellow-leaf cultivar (chlorophyll-deficient shoots; vs green leaves)**: somewhat less bitterness~± (mixed); slightly less astringency (drying / puckering)~± (mixed); much more umami / brothy freshness?; slightly more sweetness?; much less green colour of the leaf; somewhat less alertness and attention (caffeine kick)±; somewhat more calm / stress relief?±; clearly more iron absorbed from a meal±; somewhat more pest & disease pressure?.
- **Purple-leaf cultivar (anthocyanin-rich shoots)**: somewhat less green colour of the leaf?.
- **Theobromine-type genotype (caffeine-free relatives: cocoa tea, wild Camellia)**: much less bitterness±; much less alertness and attention (caffeine kick); slightly more calm / stress relief~.
- **Nitrogen fertilisation (more)**: bitterness roughly unchanged (opposing effects cancel); somewhat less astringency (drying / puckering)~±; clearly more umami / brothy freshness?; slightly more sweetness?; somewhat more green colour of the leaf~; slightly more alertness and attention (caffeine kick)±; slightly more iron absorbed from a meal~±; somewhat more yield; clearly more pest & disease pressure?±.
- **Plucking interval (longer)**: slightly less bitterness; slightly less alertness and attention (caffeine kick); slightly more yield (mixed); somewhat less pest & disease pressure?.
- **Tree intercropping**: somewhat more bitterness; somewhat more astringency (drying / puckering) (mixed); much more umami / brothy freshness; somewhat less iron absorbed from a meal±; slightly more pest & disease pressure? (mixed).
- **Legume intercropping / green manure (soybean, vetch)**: somewhat less bitterness; slightly less astringency (drying / puckering); somewhat more umami / brothy freshness; somewhat less alertness and attention (caffeine kick); slightly more calm / stress relief~; slightly more iron absorbed from a meal; slightly more pest & disease pressure?.
- **Organic instead of chemical fertiliser (long-term)**: somewhat less bitterness~; slightly less astringency (drying / puckering)~; somewhat more umami / brothy freshness~; somewhat less alertness and attention (caffeine kick)~; slightly more calm / stress relief~; slightly more pest & disease pressure?.
- **Shoot removal (plucking; pruning)**: clearly more bitterness?; clearly more astringency (drying / puckering)?; clearly less umami / brothy freshness?; slightly less sweetness?; somewhat more alertness and attention (caffeine kick)?±; slightly less calm / stress relief?; slightly less iron absorbed from a meal?±; clearly more yield?; somewhat less pest & disease pressure? (mixed).
- **Summer harvest (vs spring)**: clearly more bitterness~±; clearly more astringency (drying / puckering)~±; clearly less umami / brothy freshness?; slightly less sweetness?; somewhat less floral aroma~; alertness and attention (caffeine kick): sources disagree; slightly less calm / stress relief?±; clearly less iron absorbed from a meal~±; somewhat less pest & disease pressure?.
- **Autumn harvest (vs spring)**: slightly more bitterness±; slightly more astringency (drying / puckering)±; clearly less umami / brothy freshness?±; slightly less sweetness?±; somewhat less floral aroma±; honey / fruity note: sources disagree; grassy / fresh-green aroma: sources disagree; slightly more alertness and attention (caffeine kick)±; slightly less calm / stress relief~±; slightly less iron absorbed from a meal±; slightly less pest & disease pressure?±.
- **Later pick within the spring flush (weeks after the first pluck)**: somewhat more bitterness; somewhat more astringency (drying / puckering); clearly less umami / brothy freshness?; slightly less sweetness?; slightly more alertness and attention (caffeine kick)±; slightly less calm / stress relief?; slightly less pest & disease pressure?.
- **Coarser plucking standard (bud + 3–4 leaves instead of bud + 1–2)**: clearly less bitterness; slightly less astringency (drying / puckering); slightly less umami / brothy freshness; somewhat less floral aroma; slightly more grassy / fresh-green aroma; clearly less alertness and attention (caffeine kick); slightly more calm / stress relief~; slightly more iron absorbed from a meal; slightly less pest & disease pressure?.
- **Stems (internodes) kept in the plucked leaf**: slightly less bitterness; slightly less astringency (drying / puckering); much more umami / brothy freshness?; slightly more sweetness?; slightly less alertness and attention (caffeine kick)±; slightly more calm / stress relief~; somewhat more pest & disease pressure?.
- **Machine harvesting (non-selective cutter) instead of hand plucking**: clearly less bitterness; much less astringency (drying / puckering); somewhat less umami / brothy freshness?; slightly less sweetness?; alertness and attention (caffeine kick): sources disagree; slightly less calm / stress relief~; somewhat more iron absorbed from a meal±; much less yield.
- **Withering degree / time (more moisture loss)**: bitterness roughly unchanged (opposing effects cancel); clearly less astringency (drying / puckering)~; slightly more umami / brothy freshness?± (mixed); slightly less sweetness?±; somewhat more floral aroma±; slightly more alertness and attention (caffeine kick)±; slightly less calm / stress relief~±; slightly more iron absorbed from a meal±.
- **Sun or light withering (vs indoor)**: slightly more floral aroma.
- **Oxidation extent in black-tea fermentation (longer, more oxygen)**: clearly less bitterness; much less astringency (drying / puckering)?±; clearly less brightness of a black-tea liquor~±; slightly more calm / stress relief?; slightly more iron absorbed from a meal~± (mixed).
- **Fermentation temperature (higher, ~20–35 °C)**: somewhat less bitterness; clearly less astringency (drying / puckering)?±; somewhat less brightness of a black-tea liquor~± (mixed); clearly more iron absorbed from a meal~±.
- **Drying / firing (black tea)**: slightly more astringency (drying / puckering); much less umami / brothy freshness?; slightly less sweetness?; alertness and attention (caffeine kick): sources disagree; slightly less calm / stress relief~.
- **Fixing (kill-green: pan, drum or steam heat)**: slightly less astringency (drying / puckering); somewhat more umami / brothy freshness; much less floral aroma?; slightly less grassy / fresh-green aroma?.
- **Tossing and resting (oolong zuoqing)**: slightly less bitterness?; slightly less astringency (drying / puckering)? (mixed); somewhat more umami / brothy freshness~; somewhat more floral aroma?; somewhat more brightness of a black-tea liquor~.
- **Yellowing (menhuang: damp-heat heaping of yellow tea)**: somewhat less bitterness~; clearly less astringency (drying / puckering)~; somewhat less green colour of the leaf~; slightly less alertness and attention (caffeine kick)~; slightly more iron absorbed from a meal~±.
- **Roasting (oolong re-firing over charcoal or in an oven)**: slightly less bitterness; slightly less astringency (drying / puckering)?; much less umami / brothy freshness?; slightly less sweetness?; clearly less floral aroma?; somewhat less green-yellow infusion (not brown); somewhat less brightness of a black-tea liquor; alertness and attention (caffeine kick): sources disagree; slightly less calm / stress relief~; slightly more iron absorbed from a meal±.
- **Microbial pile fermentation (wodui; ripe pu-erh and dark tea, ~30–60 days)**: much less bitterness±; clearly less astringency (drying / puckering)?± (mixed); much less umami / brothy freshness; sweetness: sources disagree; much more aged / woody / stale aroma; much less green-yellow infusion (not brown); clearly less brightness of a black-tea liquor±; alertness and attention (caffeine kick): sources disagree; slightly more calm / stress relief?±; much more iron absorbed from a meal±.
- **Golden-flower fermentation of Fu brick tea (Eurotium / Aspergillus cristatum)**: somewhat less bitterness; somewhat less astringency (drying / puckering); much less umami / brothy freshness?; slightly less sweetness?; alertness and attention (caffeine kick): sources disagree; slightly more iron absorbed from a meal.
- **Years of storage: raw pu-erh, white and other unfermented teas**: somewhat less bitterness~; somewhat less astringency (drying / puckering)?; clearly less umami / brothy freshness; clearly less floral aroma; much more aged / woody / stale aroma; clearly less green-yellow infusion (not brown)~; somewhat less brightness of a black-tea liquor~; slightly more calm / stress relief?; iron absorbed from a meal roughly unchanged (opposing effects cancel).
- **Years of storage: ripe pu-erh and dark teas (already fermented)**: clearly less bitterness; clearly less astringency (drying / puckering); somewhat less umami / brothy freshness; somewhat more aged / woody / stale aroma; somewhat less brightness of a black-tea liquor~; slightly less alertness and attention (caffeine kick); slightly more calm / stress relief?; slightly less iron absorbed from a meal~ (mixed).
- **Months on the shelf (green tea, sealed)**: slightly less bitterness~; somewhat less astringency (drying / puckering)~; slightly more iron absorbed from a meal~±.
- **Warmer storage (green tea; room / 40 °C vs refrigerated / frozen)**: slightly less bitterness~; slightly less astringency (drying / puckering)~; somewhat less green colour of the leaf~; slightly more iron absorbed from a meal~±.
- **Brewing-water alkalinity / pH (bicarbonate)**: clearly less bitterness?±; much less astringency (drying / puckering)±; floral aroma: sources disagree; grassy / fresh-green aroma: sources disagree; much less green-yellow infusion (not brown); alertness and attention (caffeine kick): sources disagree; slightly more calm / stress relief?±; somewhat more iron absorbed from a meal±.
- **Brewing-water hardness and minerals (Ca, Mg, dissolved solids)**: clearly less bitterness; much less astringency (drying / puckering); floral aroma: sources disagree; grassy / fresh-green aroma: sources disagree; clearly less green-yellow infusion (not brown); much less clarity of the infusion; slightly more calm / stress relief?; somewhat more iron absorbed from a meal±.
- **Iron in brewing water**: slightly less bitterness; slightly less astringency (drying / puckering); floral aroma: sources disagree; somewhat less grassy / fresh-green aroma±; slightly more iron absorbed from a meal±.
- **Brewing-water temperature (hotter; ~60–100 °C)**: clearly more bitterness~; clearly more astringency (drying / puckering)?; slightly more umami / brothy freshness~; slightly more floral aroma?; slightly more grassy / fresh-green aroma?; somewhat less green-yellow infusion (not brown); slightly more brightness of a black-tea liquor~ (mixed); somewhat more alertness and attention (caffeine kick)±; slightly less calm / stress relief~; much less iron absorbed from a meal~±.
- **Steeping time (longer)**: clearly more bitterness~; somewhat more astringency (drying / puckering)~; somewhat more umami / brothy freshness?; slightly more sweetness?; floral aroma: sources disagree; grassy / fresh-green aroma: sources disagree; clearly more alertness and attention (caffeine kick)±; somewhat less iron absorbed from a meal~±.
- **Leaf-to-water ratio (more leaf per cup)**: clearly more bitterness~; slightly more astringency (drying / puckering)~; somewhat more umami / brothy freshness~; somewhat more alertness and attention (caffeine kick)~; slightly less calm / stress relief~; somewhat less iron absorbed from a meal~.
- **Later infusions of the same leaves (re-steeping)**: clearly less bitterness?±; somewhat less astringency (drying / puckering)~±; somewhat less umami / brothy freshness?; slightly less sweetness?; somewhat less alertness and attention (caffeine kick)±; calm / stress relief: sources disagree; somewhat more iron absorbed from a meal~.
- **Cold brewing (hours in cold water instead of a hot steep)**: clearly less bitterness?±; somewhat less astringency (drying / puckering)±; somewhat more green-yellow infusion (not brown)~; clearly less alertness and attention (caffeine kick); slightly more calm / stress relief?±; somewhat more iron absorbed from a meal.
- **Tea bag (broken leaf) instead of loose leaf**: somewhat more bitterness; slightly more floral aroma?; slightly more grassy / fresh-green aroma?; somewhat more alertness and attention (caffeine kick); slightly less calm / stress relief~.
- **Chrome-steel instead of porcelain teapot**: slightly more bitterness; slightly more astringency (drying / puckering)?; slightly more alertness and attention (caffeine kick); somewhat less iron absorbed from a meal~.
- **Purple-clay (zisha / Yixing) teapot**: slightly more umami / brothy freshness~.
- **Milk added to the tea (more milk per tea)**: somewhat less bitterness~; somewhat less astringency (drying / puckering)~; somewhat more sweetness~.
- **Leaf age (lower position on the shoot)**: somewhat less bitterness?; somewhat less astringency (drying / puckering)?; somewhat less umami / brothy freshness?; slightly less sweetness?; somewhat less floral aroma?; somewhat more grassy / fresh-green aroma?; somewhat less alertness and attention (caffeine kick)~±; slightly more iron absorbed from a meal?±; slightly less pest & disease pressure?.
- **Chlorophyll content**: slightly more bitterness?; somewhat more astringency (drying / puckering)?; much less umami / brothy freshness?; slightly less sweetness?; alertness and attention (caffeine kick): sources disagree; slightly less calm / stress relief~; slightly less iron absorbed from a meal?±; somewhat less pest & disease pressure?.
- **Photosynthesis (net rate / capacity)**: somewhat more bitterness; clearly more astringency (drying / puckering); slightly less calm / stress relief?.
- **Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break)**: slightly more bitterness?; somewhat more astringency (drying / puckering)?; clearly less umami / brothy freshness?; somewhat less iron absorbed from a meal?; clearly less yield?; somewhat less pest & disease pressure?.
- **Tree age (old or ancient trees vs young bushes)**: slightly less bitterness±; somewhat less astringency (drying / puckering)±; umami / brothy freshness: sources disagree; sweetness: sources disagree; alertness and attention (caffeine kick): sources disagree; slightly more calm / stress relief?±; pest & disease pressure: sources disagree.
- **Theanine & free amino acids (umami / sweet)**: somewhat more pest & disease pressure?.
- **Catechins & polyphenols incl. EGCG (astringency)**: somewhat less pest & disease pressure~.
- **Flavonol glycosides & anthocyanins**: somewhat less pest & disease pressure~.
- **Caffeine & theobromine (bitterness)**: somewhat less pest & disease pressure~.
- **Physical & enzymatic defences (leaf toughness, lignin, wax, callose, PPO)**: slightly less bitterness?; slightly less astringency (drying / puckering)? (mixed); slightly more brightness of a black-tea liquor? (mixed); slightly more calm / stress relief?; somewhat less iron absorbed from a meal?; somewhat less pest & disease pressure?.
- **Leaf / canopy temperature**: slightly more bitterness~; slightly more astringency (drying / puckering)~; slightly less iron absorbed from a meal~; slightly less pest & disease pressure?.
- **Overwintering-leaf share of canopy photosynthesis**: slightly more yield.
- **Anthracnose / brown blight infection (Colletotrichum; mature leaves)**: slightly less bitterness~± (mixed); astringency (drying / puckering) roughly unchanged (opposing effects cancel); somewhat less green colour of the leaf?; alertness and attention (caffeine kick): sources disagree; slightly more calm / stress relief?±; clearly less yield; clearly more pest & disease pressure? (mixed).
- **Grey blight infection (Pestalotiopsis-like fungi; wounded mature leaves)**: somewhat more bitterness (mixed); slightly less astringency (drying / puckering) (mixed); much more alertness and attention (caffeine kick); somewhat less calm / stress relief?; much more pest & disease pressure.
- **Fungal disease of the young shoot, field (blister blight; small leaf spot)**: clearly less bitterness?; somewhat less astringency (drying / puckering) (mixed); much less umami / brothy freshness?; slightly less sweetness?; clearly less floral aroma?; clearly less grassy / fresh-green aroma?; somewhat less alertness and attention (caffeine kick)±; slightly more calm / stress relief?; slightly more iron absorbed from a meal±; clearly less yield; clearly more pest & disease pressure? (mixed).
- **Soluble sugars in the bud**: slightly more yield?.
- **Flushing & shoot growth (bud break, shoot growth, yield)**: slightly more yield.

## Cell provenance

| Cause → Outcome | Result | Paths (cause → node × weight) |
|---|---|---|
| SHADE → Bitterness | -0.25~* | SHADE → Total catechins -0.5~ × +0.5; SHADE → EGCG -0.5~ × +0.5; SHADE → Total polyphenols -0.5~ × +0.5; SHADE → Flavonol glycosides -0.5~ × +0.5; SHADE → Caffeine +0.5~ × +1 |
| SHADE → Astringency (drying / puckering) | -1~ | SHADE → Free amino acids (total) +0.5~ × -0.25; SHADE → Total catechins -0.5~ × +0.75; SHADE → EGCG -0.5~ × +0.75; SHADE → Total polyphenols -0.5~ × +0.75; SHADE → Flavonol glycosides -0.5~ × +1; SHADE → Caffeine +0.5~ × +0 |
| SHADE → Umami / brothy freshness | +0.75? | SHADE → Free amino acids (total) +0.5~ × +1; SHADE → Theanine +0.5~ × +0.75? |
| SHADE → Sweetness | +0.25? | SHADE → Theanine +0.5~ × +0.25? |
| SHADE → Floral aroma | +0.25? | SHADE → Bound aroma precursors (glycosides) +0.5~ × +0.5? |
| SHADE → Green colour of the leaf | +0.5~ | SHADE → Chlorophyll content +0.5~ × +1 |
| SHADE → Alertness and attention (caffeine kick) | +0.5~± | SHADE → Theanine +0.5~ × +0±; SHADE → Caffeine +0.5~ × +1 |
| SHADE → Calm / stress relief | 0? | SHADE → Theanine +0.5~ × +0.25~; SHADE → EGCG -0.5~ × -0.25?; SHADE → Caffeine +0.5~ × -0.25~ |
| SHADE → Iron absorbed from a meal | +0.75~± | SHADE → Total catechins -0.5~ × -0.5±; SHADE → Total polyphenols -0.5~ × -1 |
| SHADE → Pest & disease pressure | 0?* | SHADE → Free amino acids (total) +0.5~ × +0.5?; SHADE → Total polyphenols -0.5~ × -0.5?; SHADE → Leafhopper pressure (population / feeding / survival) -0.5? × +1 |
| HI-LIGHT → Bitterness | -0.5? | HI-LIGHT → Total catechins -0.25 × +0.5; HI-LIGHT → EGCG -0.25 × +0.5; HI-LIGHT → Non-galloylated catechins (C / EC / EGC) -0.75 × +0.25? |
| HI-LIGHT → Astringency (drying / puckering) | -0.5 | HI-LIGHT → Total catechins -0.25 × +0.75; HI-LIGHT → EGCG -0.25 × +0.75; HI-LIGHT → Non-galloylated catechins (C / EC / EGC) -0.75 × +0.25 |
| HI-LIGHT → Green colour of the leaf | -0.5~ | HI-LIGHT → Chlorophyll content -0.5~ × +1 |
| HI-LIGHT → Calm / stress relief | 0? | HI-LIGHT → EGCG -0.25 × -0.25? |
| HI-LIGHT → Iron absorbed from a meal | +0.25± | HI-LIGHT → Total catechins -0.25 × -0.5± |
| UV-B → Bitterness | +0.5~ | UV-B → Total catechins +0.5~ × +0.5; UV-B → Flavonol glycosides +0.5~ × +0.5; UV-B → EGCG +0.5~ × +0.5 |
| UV-B → Astringency (drying / puckering) | +0.75~ | UV-B → Total catechins +0.5~ × +0.75; UV-B → Flavonol glycosides +0.5~ × +1; UV-B → EGCG +0.5~ × +0.75 |
| UV-B → Green colour of the leaf | -0.25? | UV-B → Anthocyanins +0.5? × -0.5? |
| UV-B → Calm / stress relief | -0.25? | UV-B → EGCG +0.5~ × -0.25? |
| UV-B → Iron absorbed from a meal | -0.25~± | UV-B → Total catechins +0.5~ × -0.5± |
| UV-B → Pest & disease pressure | -0.5? | UV-B → Blister blight infection (Exobasidium vexans; young shoot, field) -0.5? × +1 |
| LH-LONG → Bitterness | +0.25~* | LH-LONG → Total catechins +0.5~ × +0.5; LH-LONG → EGCG +0.5~ × +0.5; LH-LONG → Glutathione -1 × +0.25~; LH-LONG → Caffeine 0 × +1 |
| LH-LONG → Astringency (drying / puckering) | +0.5~* | LH-LONG → Total catechins +0.5~ × +0.75; LH-LONG → EGCG +0.5~ × +0.75; LH-LONG → Free amino acids (total) -1 × -0.25; LH-LONG → Glutathione -1 × +0.25~; LH-LONG → Caffeine 0 × +0 |
| LH-LONG → Umami / brothy freshness | -1? | LH-LONG → Free amino acids (total) -1 × +1; LH-LONG → Theanine -0.5~ × +0.75?; LH-LONG → Glutathione -1 × +0.25~ |
| LH-LONG → Sweetness | -0.25? | LH-LONG → Theanine -0.5~ × +0.25? |
| LH-LONG → Floral aroma | +0.25? | LH-LONG → Bound aroma precursors (glycosides) +0.5~ × +0.5? |
| LH-LONG → Alertness and attention (caffeine kick) | 0~± | LH-LONG → Theanine -0.5~ × +0±; LH-LONG → Caffeine 0 × +1 |
| LH-LONG → Calm / stress relief | -0.25? | LH-LONG → EGCG +0.5~ × -0.25?; LH-LONG → Theanine -0.5~ × +0.25~; LH-LONG → Caffeine 0 × -0.25~ |
| LH-LONG → Iron absorbed from a meal | -0.25~± | LH-LONG → Total catechins +0.5~ × -0.5± |
| LH-LONG → Yield | -0.5 | LH-LONG → Yield -0.5 × +1 |
| LH-LONG → Pest & disease pressure | -0.75? | LH-LONG → Free amino acids (total) -1 × +0.5?; LH-LONG → Leaf thickness / toughness +0.5? × -0.5? |
| LH-DAYS → Bitterness | -0.5~± | DAMAGE → Total polyphenols -0.5~ × +0.5; DAMAGE → EGCG -0.5~ × +0.5; DAMAGE → Theobromine -0.5~ × +0± |
| LH-DAYS → Astringency (drying / puckering) | -0.5~ | DAMAGE → Total polyphenols -0.5~ × +0.75; DAMAGE → EGCG -0.5~ × +0.75 |
| LH-DAYS → Floral aroma | +1? | LH-SHORT → Terpene volatiles (floral / woody) +1 × +1; LH-SHORT → α-farnesene +1 × +0.25? |
| LH-DAYS → Honey / fruity note | +0.5? | LH-SHORT → Diendiol I +1 × +0.5? |
| LH-DAYS → Grassy / fresh-green aroma | +0.25 | DAMAGE → Green-leaf volatiles (grassy) +0.25 × +0.75 |
| LH-DAYS → Calm / stress relief | +0.25? | DAMAGE → EGCG -0.5~ × -0.25? |
| LH-DAYS → Iron absorbed from a meal | +0.5~ | DAMAGE → Total polyphenols -0.5~ × -1 |
| LH-DAYS → Pest & disease pressure | 0± | DAMAGE → Total polyphenols -0.5~ × -0.5?; LH-SHORT → Callose +0.5~ × -0.5? |
| JA → Floral aroma | +0.25? | JA → α-farnesene +0.5~ × +0.25? |
| ABA → Yield | -0.25? | ABA → Bud break / active flushing (opposite of dormancy) -0.5? × +0.5 |
| DREB17 → Yield | -0.25 | DREB17 → Bud break / active flushing (opposite of dormancy) -0.5 × +0.5 |
| SA → Pest & disease pressure | -0.5~ | SA → Grey blight infection (Pestalotiopsis-like fungi; wounded mature leaves) -0.5~ × +1 |
| ELICIT → Floral aroma | +0.25? | WOUND → α-farnesene +0.5~ × +0.25? |
| ELICIT → Pest & disease pressure | -1? | NEROL → Callose +0.75 × -0.5?; NEROL → Lignin +0.5 × -0.25?; NEROL → Leafhopper pressure (population / feeding / survival) -0.75 × +1; NEROL → Anthracnose / brown blight infection (Colletotrichum; mature leaves) -0.75 × +1 |
| GROW-HORM → Yield | +0.25~ | ZEATIN → Bud break / active flushing (opposite of dormancy) +0.5~ × +0.5; GA → Bud break / active flushing (opposite of dormancy) +0.5? × +0.5 |
| AROMA → Honey / fruity note | +0.5? | DIENDIOL → Hotrienol (formed in processing) +0.5? × +0.75 |
| HEAT → Umami / brothy freshness | -0.5? | HEAT → Theanine -0.75 × +0.75? |
| HEAT → Sweetness | -0.25? | HEAT → Theanine -0.75 × +0.25? |
| HEAT → Green colour of the leaf | -0.5 | HEAT → Chlorophyll content -0.5 × +1 |
| HEAT → Alertness and attention (caffeine kick) | 0± | HEAT → Theanine -0.75 × +0± |
| HEAT → Calm / stress relief | -0.25~ | HEAT → Theanine -0.75 × +0.25~ |
| HEAT → Pest & disease pressure | -1~ | HEAT → Leafhopper pressure (population / feeding / survival) -1 × +1; HEAT → Anthracnose / brown blight infection (Colletotrichum; mature leaves) -1~ × +1; HEAT → Blister blight infection (Exobasidium vexans; young shoot, field) -1 × +1 |
| CHILL → Bitterness | 0?* | CHILL → Total catechins -0.5? × +0.5; CHILL → Flavonol glycosides +0.5? × +0.5 |
| CHILL → Astringency (drying / puckering) | 0?* | CHILL → Free amino acids (total) +0.5~ × -0.25; CHILL → Total catechins -0.5? × +0.75; CHILL → Flavonol glycosides +0.5? × +1 |
| CHILL → Umami / brothy freshness | +0.25?± | CHILL → Free amino acids (total) +0.5~ × +1; CHILL → Theanine -0.25± × +0.75? |
| CHILL → Sweetness | +0.25?± | CHILL → Soluble sugars in the plucked shoot +1 × +0.25?; CHILL → Theanine -0.25± × +0.25? |
| CHILL → Floral aroma | 0± | CHILL → Terpene volatiles (floral / woody) 0± × +1 |
| CHILL → Green colour of the leaf | -0.25? | CHILL → Anthocyanins +0.5? × -0.5? |
| CHILL → Alertness and attention (caffeine kick) | 0± | CHILL → Theanine -0.25± × +0± |
| CHILL → Calm / stress relief | 0~± | CHILL → Theanine -0.25± × +0.25~ |
| CHILL → Iron absorbed from a meal | +0.25?± | CHILL → Total catechins -0.5? × -0.5± |
| CHILL → Pest & disease pressure | +0.25? | CHILL → Free amino acids (total) +0.5~ × +0.5? |
| HUMID → Pest & disease pressure | +1? | HUMID → Leafhopper pressure (population / feeding / survival) +0.5? × +1; HUMID → Anthracnose / brown blight infection (Colletotrichum; mature leaves) +0.5? × +1; HUMID → Blister blight infection (Exobasidium vexans; young shoot, field) +1 × +1 |
| MONSOON → Yield | -0.25 | MONSOON → Yield -0.25 × +1 |
| ALT → Bitterness | -0.75± | ALT → Total catechins -0.5 × +0.5; ALT → Caffeine -0.5 × +1; ALT → EGCG -0.25± × +0.5 |
| ALT → Astringency (drying / puckering) | -0.5± | ALT → Free amino acids (total) +0.25± × -0.25; ALT → Total catechins -0.5 × +0.75; ALT → Caffeine -0.5 × +0; ALT → EGCG -0.25± × +0.75 |
| ALT → Umami / brothy freshness | 0?± | ALT → Free amino acids (total) +0.25± × +1; ALT → Theanine -0.25± × +0.75? |
| ALT → Sweetness | 0?± | ALT → Theanine -0.25± × +0.25? |
| ALT → Floral aroma | +0.75 | ALT → Terpene volatiles (floral / woody) +0.75 × +1 |
| ALT → Honey / fruity note | +0.75 | ALT → Hotrienol (formed in processing) +1 × +0.75 |
| ALT → Alertness and attention (caffeine kick) | -0.5± | ALT → Caffeine -0.5 × +1; ALT → Theanine -0.25± × +0± |
| ALT → Calm / stress relief | 0?± | ALT → Caffeine -0.5 × -0.25~; ALT → EGCG -0.25± × -0.25?; ALT → Theanine -0.25± × +0.25~ |
| ALT → Iron absorbed from a meal | +0.25± | ALT → Total catechins -0.5 × -0.5± |
| ALT → Yield | -0.75? | ALT → Shoot growth (rate / weight) -0.5? × +1; ALT → Yield -0.5? × +1 |
| ALT → Pest & disease pressure | +0.5?± | ALT → Free amino acids (total) +0.25± × +0.5?; ALT → Blister blight infection (Exobasidium vexans; young shoot, field) +0.5? × +1 |
| SUN-HRS → Yield | +0.5 | SUN-HRS → Yield +0.5 × +1 |
| SUN-HRS → Pest & disease pressure | -1 | SUN-HRS → Blister blight infection (Exobasidium vexans; young shoot, field) -1 × +1 |
| LEAF-WET → Pest & disease pressure | +1 | LEAF-WET → Blister blight infection (Exobasidium vexans; young shoot, field) +1 × +1 |
| WARM-LONG → Bitterness | -0.25± | TEMP → Total catechins -0.25 × +0.5; TEMP → Caffeine -0.25± × +1 |
| WARM-LONG → Astringency (drying / puckering) | -0.25± | TEMP → Total catechins -0.25 × +0.75; TEMP → Caffeine -0.25± × +0 |
| WARM-LONG → Umami / brothy freshness | -0.5? | TEMP → Theanine -0.5? × +0.75? |
| WARM-LONG → Sweetness | -0.25? | TEMP → Theanine -0.5? × +0.25? |
| WARM-LONG → Green colour of the leaf | +0.5 | SHORT-DAY (inverted) → Chlorophyll content -0.5 × +1 |
| WARM-LONG → Alertness and attention (caffeine kick) | -0.25± | TEMP → Caffeine -0.25± × +1; TEMP → Theanine -0.5? × +0± |
| WARM-LONG → Calm / stress relief | 0?± | TEMP → Caffeine -0.25± × -0.25~; TEMP → Theanine -0.5? × +0.25~ |
| WARM-LONG → Iron absorbed from a meal | +0.25± | TEMP → Total catechins -0.25 × -0.5± |
| WARM-LONG → Yield | +0.75~ | TEMP → Shoot growth (rate / weight) +0.75 × +1; TEMP → Bud break / active flushing (opposite of dormancy) +0.5~ × +0.5; SHORT-DAY (inverted) → Bud break / active flushing (opposite of dormancy) -0.5 × +0.5; SHORT-DAY (inverted) → Shoot growth (rate / weight) -0.5~ × +1 |
| WARM-LONG → Pest & disease pressure | +1~ | TEMP → Leafhopper pressure (population / feeding / survival) +1 × +1; TEMP → Anthracnose / brown blight infection (Colletotrichum; mature leaves) +0.5~ × +1 |
| WATER → Bitterness | 0±* | DROUGHT (inverted) → Total catechins -0.5± × +0.5; DROUGHT (inverted) → Caffeine -0.5± × +1; DROUGHT (inverted) → Flavonol glycosides +0.5~ × +0.5; DROUGHT (inverted) → EGCG -0.5± × +0.5; DROUGHT (inverted) → Total polyphenols 0± × +0.5; RAIN → Total catechins -0.75 × +0.5; RAIN → Caffeine -0.75 × +1; RAIN → Total polyphenols +0.5~ × +0.5 |
| WATER → Astringency (drying / puckering) | -0.25~±* | DROUGHT (inverted) → Total catechins -0.5± × +0.75; DROUGHT (inverted) → Caffeine -0.5± × +0; DROUGHT (inverted) → Flavonol glycosides +0.5~ × +1; DROUGHT (inverted) → EGCG -0.5± × +0.75; DROUGHT (inverted) → Free amino acids (total) -0.5~ × -0.25; DROUGHT (inverted) → Total polyphenols 0± × +0.75; RAIN → Total catechins -0.75 × +0.75; RAIN → Caffeine -0.75 × +0; RAIN → Total polyphenols +0.5~ × +0.75 |
| WATER → Umami / brothy freshness | +0.75? | DROUGHT (inverted) → Theanine -0.5 × +0.75?; DROUGHT (inverted) → Free amino acids (total) -0.5~ × +1 |
| WATER → Sweetness | +0.25? | DROUGHT (inverted) → Theanine -0.5 × +0.25? |
| WATER → Floral aroma | +0.25± | DROUGHT (inverted) → Terpene volatiles (floral / woody) -0.25± × +1 |
| WATER → Grassy / fresh-green aroma | +0.25± | DROUGHT (inverted) → Green-leaf volatiles (grassy) -0.25± × +0.75 |
| WATER → Green colour of the leaf | +0.5~ | DROUGHT (inverted) → Chlorophyll content -0.5~ × +1 |
| WATER → Alertness and attention (caffeine kick) | 0± | DROUGHT (inverted) → Theanine -0.5 × +0±; DROUGHT (inverted) → Caffeine -0.5± × +1; RAIN → Caffeine -0.75 × +1 |
| WATER → Calm / stress relief | +0.25~± | DROUGHT (inverted) → Theanine -0.5 × +0.25~; DROUGHT (inverted) → Caffeine -0.5± × -0.25~; DROUGHT (inverted) → EGCG -0.5± × -0.25?; RAIN → Caffeine -0.75 × -0.25~ |
| WATER → Iron absorbed from a meal | -0.25±* | DROUGHT (inverted) → Total catechins -0.5± × -0.5±; DROUGHT (inverted) → Total polyphenols 0± × -1; RAIN → Total catechins -0.75 × -0.5±; RAIN → Total polyphenols +0.5~ × -1 |
| WATER → Yield | +1? | DROUGHT (inverted) → Shoot growth (rate / weight) -1 × +1; DROUGHT (inverted) → Bud break / active flushing (opposite of dormancy) -0.5? × +0.5; DROUGHT (inverted) → Yield -0.5 × +1; RAIN → Bud break / active flushing (opposite of dormancy) +0.5? × +0.5; RAIN → Shoot growth (rate / weight) +0.75 × +1 |
| WATER → Pest & disease pressure | 0± | DROUGHT (inverted) → Free amino acids (total) -0.5~ × +0.5?; DROUGHT (inverted) → Total polyphenols 0± × -0.5?; DROUGHT (inverted) → Lignin +0.5~ × -0.25?; RAIN → Total polyphenols +0.5~ × -0.5? |
| SOIL-PH → Bitterness | 0± | SOIL-PH → Total catechins 0± × +0.5; SOIL-PH → Caffeine 0± × +1 |
| SOIL-PH → Astringency (drying / puckering) | -0.25~± | SOIL-PH → Free amino acids (total) +0.5~ × -0.25; SOIL-PH → Total catechins 0± × +0.75; SOIL-PH → Caffeine 0± × +0 |
| SOIL-PH → Umami / brothy freshness | +0.5~ | SOIL-PH → Free amino acids (total) +0.5~ × +1 |
| SOIL-PH → Floral aroma | +0.5? | SOIL-PH → Terpene volatiles (floral / woody) +0.5? × +1 |
| SOIL-PH → Alertness and attention (caffeine kick) | 0± | SOIL-PH → Caffeine 0± × +1 |
| SOIL-PH → Calm / stress relief | 0~± | SOIL-PH → Caffeine 0± × -0.25~ |
| SOIL-PH → Iron absorbed from a meal | 0± | SOIL-PH → Total catechins 0± × -0.5± |
| SOIL-PH → Yield | 0± | SOIL-PH → Shoot growth (rate / weight) 0± × +1 |
| SOIL-PH → Pest & disease pressure | +0.25? | SOIL-PH → Free amino acids (total) +0.5~ × +0.5? |
| SOIL-FERT → Bitterness | -0.25? | SOIL-FERT → EGCG -0.5 × +0.5; SOIL-FERT → Non-galloylated catechins (C / EC / EGC) +0.5 × +0.25? |
| SOIL-FERT → Astringency (drying / puckering) | -0.25 | SOIL-FERT → Free amino acids (total) +0.5 × -0.25; SOIL-FERT → EGCG -0.5 × +0.75; SOIL-FERT → Non-galloylated catechins (C / EC / EGC) +0.5 × +0.25 |
| SOIL-FERT → Umami / brothy freshness | +0.5 | SOIL-FERT → Free amino acids (total) +0.5 × +1 |
| SOIL-FERT → Calm / stress relief | +0.25? | SOIL-FERT → EGCG -0.5 × -0.25? |
| SOIL-FERT → Pest & disease pressure | +0.25? | SOIL-FERT → Free amino acids (total) +0.5 × +0.5? |
| MONOCROP → Bitterness | -0.25~ | MONOCROP → Total polyphenols -0.5~ × +0.5 |
| MONOCROP → Astringency (drying / puckering) | -0.25~ | MONOCROP → Free amino acids (total) -0.5~ × -0.25; MONOCROP → Total polyphenols -0.5~ × +0.75 |
| MONOCROP → Umami / brothy freshness | -0.75? | MONOCROP → Free amino acids (total) -0.5~ × +1; MONOCROP → Theanine -0.5~ × +0.75? |
| MONOCROP → Sweetness | -0.25? | MONOCROP → Theanine -0.5~ × +0.25? |
| MONOCROP → Alertness and attention (caffeine kick) | 0~± | MONOCROP → Theanine -0.5~ × +0± |
| MONOCROP → Calm / stress relief | -0.25~ | MONOCROP → Theanine -0.5~ × +0.25~ |
| MONOCROP → Iron absorbed from a meal | +0.5~ | MONOCROP → Total polyphenols -0.5~ × -1 |
| MONOCROP → Yield | -0.5~ | MONOCROP → Shoot growth (rate / weight) -0.5~ × +1 |
| MONOCROP → Pest & disease pressure | 0?* | MONOCROP → Free amino acids (total) -0.5~ × +0.5?; MONOCROP → Total polyphenols -0.5~ × -0.5? |
| ASSAMICA → Bitterness | +0.75?± | ASSAMICA → Total catechins +0.75 × +0.5; ASSAMICA → EGCG +0.5± × +0.5; ASSAMICA → Non-galloylated catechins (C / EC / EGC) +0.5± × +0.25?; ASSAMICA → Flavonol glycosides +0.75 × +0.5; ASSAMICA → Caffeine 0 × +1; ASSAMICA → Theobromine +0.5~ × +0± |
| ASSAMICA → Astringency (drying / puckering) | +1± | ASSAMICA → Total catechins +0.75 × +0.75; ASSAMICA → EGCG +0.5± × +0.75; ASSAMICA → Non-galloylated catechins (C / EC / EGC) +0.5± × +0.25; ASSAMICA → Flavonol glycosides +0.75 × +1; ASSAMICA → Caffeine 0 × +0; ASSAMICA → Free amino acids (total) -0.5 × -0.25 |
| ASSAMICA → Umami / brothy freshness | -0.5 | ASSAMICA → Theanine 0 × +0.75?; ASSAMICA → Free amino acids (total) -0.5 × +1 |
| ASSAMICA → Sweetness | 0? | ASSAMICA → Theanine 0 × +0.25? |
| ASSAMICA → Alertness and attention (caffeine kick) | 0± | ASSAMICA → Caffeine 0 × +1; ASSAMICA → Theanine 0 × +0± |
| ASSAMICA → Calm / stress relief | -0.25?± | ASSAMICA → EGCG +0.5± × -0.25?; ASSAMICA → Caffeine 0 × -0.25~; ASSAMICA → Theanine 0 × +0.25~ |
| ASSAMICA → Iron absorbed from a meal | -0.5± | ASSAMICA → Total catechins +0.75 × -0.5± |
| ASSAMICA → Pest & disease pressure | -0.25? | ASSAMICA → Free amino acids (total) -0.5 × +0.5? |
| ALBINO → Bitterness | -0.5~±* | ALBINO → Total catechins -0.75 × +0.5; ALBINO → EGCG -0.75 × +0.5; ALBINO → Total polyphenols -0.75 × +0.5; ALBINO → Caffeine -0.5± × +1; ALBINO → Theobromine -1 × +0±; ALBINO → Flavonol glycosides +0.75~ × +0.5 |
| ALBINO → Astringency (drying / puckering) | -0.25~±* | ALBINO → Free amino acids (total) +0.75 × -0.25; ALBINO → Total catechins -0.75 × +0.75; ALBINO → EGCG -0.75 × +0.75; ALBINO → Total polyphenols -0.75 × +0.75; ALBINO → Caffeine -0.5± × +0; ALBINO → Flavonol glycosides +0.75~ × +1 |
| ALBINO → Umami / brothy freshness | +1? | ALBINO → Theanine +1 × +0.75?; ALBINO → Free amino acids (total) +0.75 × +1 |
| ALBINO → Sweetness | +0.25? | ALBINO → Theanine +1 × +0.25? |
| ALBINO → Green colour of the leaf | -1 | ALBINO → Chlorophyll content -1 × +1 |
| ALBINO → Alertness and attention (caffeine kick) | -0.5± | ALBINO → Theanine +1 × +0±; ALBINO → Caffeine -0.5± × +1 |
| ALBINO → Calm / stress relief | +0.5?± | ALBINO → Theanine +1 × +0.25~; ALBINO → EGCG -0.75 × -0.25?; ALBINO → Caffeine -0.5± × -0.25~ |
| ALBINO → Iron absorbed from a meal | +0.75± | ALBINO → Total catechins -0.75 × -0.5±; ALBINO → Total polyphenols -0.75 × -1 |
| ALBINO → Pest & disease pressure | +0.5? | ALBINO → Free amino acids (total) +0.75 × +0.5?; ALBINO → Total polyphenols -0.75 × -0.5? |
| PURPLE → Green colour of the leaf | -0.5? | PURPLE → Anthocyanins +1 × -0.5? |
| NO-CAF → Bitterness | -1± | NO-CAF → Caffeine -1 × +1; NO-CAF → Theobromine +1 × +0± |
| NO-CAF → Astringency (drying / puckering) | 0 | NO-CAF → Caffeine -1 × +0 |
| NO-CAF → Alertness and attention (caffeine kick) | -1 | NO-CAF → Caffeine -1 × +1 |
| NO-CAF → Calm / stress relief | +0.25~ | NO-CAF → Caffeine -1 × -0.25~ |
| N-FERT → Bitterness | 0~±* | N-FERT → Total polyphenols 0± × +0.5; N-FERT → Total catechins -0.5~ × +0.5; N-FERT → Caffeine +0.25 × +1 |
| N-FERT → Astringency (drying / puckering) | -0.5~± | N-FERT → Total polyphenols 0± × +0.75; N-FERT → Free amino acids (total) +0.5 × -0.25; N-FERT → Total catechins -0.5~ × +0.75; N-FERT → Caffeine +0.25 × +0 |
| N-FERT → Umami / brothy freshness | +0.75? | N-FERT → Theanine +0.5 × +0.75?; N-FERT → Free amino acids (total) +0.5 × +1 |
| N-FERT → Sweetness | +0.25? | N-FERT → Theanine +0.5 × +0.25? |
| N-FERT → Green colour of the leaf | +0.5~ | N-FERT → Chlorophyll content +0.5~ × +1 |
| N-FERT → Alertness and attention (caffeine kick) | +0.25± | N-FERT → Theanine +0.5 × +0±; N-FERT → Caffeine +0.25 × +1 |
| N-FERT → Calm / stress relief | 0~ | N-FERT → Theanine +0.5 × +0.25~; N-FERT → Caffeine +0.25 × -0.25~ |
| N-FERT → Iron absorbed from a meal | +0.25~± | N-FERT → Total polyphenols 0± × -1; N-FERT → Total catechins -0.5~ × -0.5± |
| N-FERT → Yield | +0.5 | N-FERT → Yield +0.5 × +1 |
| N-FERT → Pest & disease pressure | +0.75?± | N-FERT → Leafhopper pressure (population / feeding / survival) +0.5? × +1; N-FERT → Total polyphenols 0± × -0.5?; N-FERT → Free amino acids (total) +0.5 × +0.5? |
| PLK-INT → Bitterness | -0.25 | PLK-INT → Caffeine -0.25 × +1 |
| PLK-INT → Astringency (drying / puckering) | 0 | PLK-INT → Caffeine -0.25 × +0 |
| PLK-INT → Alertness and attention (caffeine kick) | -0.25 | PLK-INT → Caffeine -0.25 × +1 |
| PLK-INT → Calm / stress relief | 0~ | PLK-INT → Caffeine -0.25 × -0.25~ |
| PLK-INT → Yield | +0.25* | PLK-INT → Shoot growth (rate / weight) +1 × +1; PLK-INT → Yield -0.75 × +1 |
| PLK-INT → Pest & disease pressure | -0.5? | PLK-INT → Leaf thickness / toughness +0.75 × -0.5? |
| INTERCROP → Bitterness | +0.5 | INTERCROP → Total catechins +1 × +0.5 |
| INTERCROP → Astringency (drying / puckering) | +0.5* | INTERCROP → Free amino acids (total) +1 × -0.25; INTERCROP → Total catechins +1 × +0.75 |
| INTERCROP → Umami / brothy freshness | +1 | INTERCROP → Free amino acids (total) +1 × +1 |
| INTERCROP → Iron absorbed from a meal | -0.5± | INTERCROP → Total catechins +1 × -0.5± |
| INTERCROP → Pest & disease pressure | +0.25?* | INTERCROP → Free amino acids (total) +1 × +0.5?; INTERCROP → Leafhopper pressure (population / feeding / survival) -0.5? × +1; INTERCROP → Blister blight infection (Exobasidium vexans; young shoot, field) +0.5? × +1 |
| LEGUME → Bitterness | -0.5 | LEGUME → Total polyphenols -0.25 × +0.5; LEGUME → Caffeine -0.5 × +1 |
| LEGUME → Astringency (drying / puckering) | -0.25 | LEGUME → Free amino acids (total) +0.5 × -0.25; LEGUME → Total polyphenols -0.25 × +0.75; LEGUME → Caffeine -0.5 × +0 |
| LEGUME → Umami / brothy freshness | +0.5 | LEGUME → Free amino acids (total) +0.5 × +1 |
| LEGUME → Alertness and attention (caffeine kick) | -0.5 | LEGUME → Caffeine -0.5 × +1 |
| LEGUME → Calm / stress relief | +0.25~ | LEGUME → Caffeine -0.5 × -0.25~ |
| LEGUME → Iron absorbed from a meal | +0.25 | LEGUME → Total polyphenols -0.25 × -1 |
| LEGUME → Pest & disease pressure | +0.25? | LEGUME → Free amino acids (total) +0.5 × +0.5?; LEGUME → Total polyphenols -0.25 × -0.5? |
| ORG-FERT → Bitterness | -0.5~ | ORG-FERT → Caffeine -0.5~ × +1 |
| ORG-FERT → Astringency (drying / puckering) | -0.25~ | ORG-FERT → Free amino acids (total) +0.5~ × -0.25; ORG-FERT → Caffeine -0.5~ × +0 |
| ORG-FERT → Umami / brothy freshness | +0.5~ | ORG-FERT → Free amino acids (total) +0.5~ × +1 |
| ORG-FERT → Alertness and attention (caffeine kick) | -0.5~ | ORG-FERT → Caffeine -0.5~ × +1 |
| ORG-FERT → Calm / stress relief | +0.25~ | ORG-FERT → Caffeine -0.5~ × -0.25~ |
| ORG-FERT → Pest & disease pressure | +0.25? | ORG-FERT → Free amino acids (total) +0.5~ × +0.5? |
| REMOVAL → Bitterness | +0.75? | PRUNE → Total catechins +0.5? × +0.5; PRUNE → Caffeine +0.5? × +1; PRUNE → EGCG +0.5 × +0.5; PRUNE → Flavonol glycosides +0.5~ × +0.5 |
| REMOVAL → Astringency (drying / puckering) | +0.75? | PRUNE → Total catechins +0.5? × +0.75; PRUNE → Caffeine +0.5? × +0; PRUNE → Free amino acids (total) -0.75 × -0.25; PRUNE → EGCG +0.5 × +0.75; PRUNE → Flavonol glycosides +0.5~ × +1 |
| REMOVAL → Umami / brothy freshness | -0.75? | PRUNE → Free amino acids (total) -0.75 × +1; PRUNE → Theanine -0.5~ × +0.75? |
| REMOVAL → Sweetness | -0.25? | PRUNE → Theanine -0.5~ × +0.25? |
| REMOVAL → Alertness and attention (caffeine kick) | +0.5?± | PRUNE → Caffeine +0.5? × +1; PRUNE → Theanine -0.5~ × +0± |
| REMOVAL → Calm / stress relief | -0.25? | PRUNE → Caffeine +0.5? × -0.25~; PRUNE → Theanine -0.5~ × +0.25~; PRUNE → EGCG +0.5 × -0.25? |
| REMOVAL → Iron absorbed from a meal | -0.25?± | PRUNE → Total catechins +0.5? × -0.5± |
| REMOVAL → Yield | +0.75? | PLUCK → Bud break / active flushing (opposite of dormancy) +0.5? × +0.5; PRUNE → Yield +0.5? × +1; PRUNE → Bud break / active flushing (opposite of dormancy) +0.5~ × +0.5 |
| REMOVAL → Pest & disease pressure | -0.5?* | PRUNE → Leafhopper pressure (population / feeding / survival) -0.5? × +1; PRUNE → Blister blight infection (Exobasidium vexans; young shoot, field) +0.5? × +1; PRUNE → Free amino acids (total) -0.75 × +0.5?; PLUCK → Blister blight infection (Exobasidium vexans; young shoot, field) -0.5? × +1 |
| SUMMER → Bitterness | +0.75~± | SUMMER → Total catechins +0.5 × +0.5; SUMMER → EGCG +0.75 × +0.5; SUMMER → Total polyphenols +0.5~ × +0.5; SUMMER → Caffeine 0± × +1 |
| SUMMER → Astringency (drying / puckering) | +0.75~± | SUMMER → Free amino acids (total) -0.5 × -0.25; SUMMER → Total catechins +0.5 × +0.75; SUMMER → EGCG +0.75 × +0.75; SUMMER → Total polyphenols +0.5~ × +0.75; SUMMER → Caffeine 0± × +0 |
| SUMMER → Umami / brothy freshness | -0.75? | SUMMER → Theanine -0.75 × +0.75?; SUMMER → Free amino acids (total) -0.5 × +1 |
| SUMMER → Sweetness | -0.25? | SUMMER → Theanine -0.75 × +0.25? |
| SUMMER → Floral aroma | -0.5~ | SUMMER → Terpene volatiles (floral / woody) -0.5~ × +1 |
| SUMMER → Alertness and attention (caffeine kick) | 0± | SUMMER → Theanine -0.75 × +0±; SUMMER → Caffeine 0± × +1 |
| SUMMER → Calm / stress relief | -0.25?± | SUMMER → Theanine -0.75 × +0.25~; SUMMER → EGCG +0.75 × -0.25?; SUMMER → Caffeine 0± × -0.25~ |
| SUMMER → Iron absorbed from a meal | -0.75~± | SUMMER → Total catechins +0.5 × -0.5±; SUMMER → Total polyphenols +0.5~ × -1 |
| SUMMER → Pest & disease pressure | -0.5? | SUMMER → Free amino acids (total) -0.5 × +0.5?; SUMMER → Total polyphenols +0.5~ × -0.5? |
| AUTUMN → Bitterness | +0.25± | AUTUMN → Caffeine +0.25± × +1; AUTUMN → Total polyphenols +0.25± × +0.5 |
| AUTUMN → Astringency (drying / puckering) | +0.25± | AUTUMN → Free amino acids (total) -0.5 × -0.25; AUTUMN → Caffeine +0.25± × +0; AUTUMN → Total polyphenols +0.25± × +0.75 |
| AUTUMN → Umami / brothy freshness | -0.75?± | AUTUMN → Theanine -0.5± × +0.75?; AUTUMN → Free amino acids (total) -0.5 × +1 |
| AUTUMN → Sweetness | -0.25?± | AUTUMN → Theanine -0.5± × +0.25?; AUTUMN → Soluble sugars in the plucked shoot -0.5 × +0.25? |
| AUTUMN → Floral aroma | -0.5± | AUTUMN → Terpene volatiles (floral / woody) -0.5 × +1; AUTUMN → Total volatiles (overall aroma load) 0± × +0.25? |
| AUTUMN → Honey / fruity note | 0± | AUTUMN → Hotrienol (formed in processing) 0± × +0.75 |
| AUTUMN → Grassy / fresh-green aroma | 0?± | AUTUMN → Total volatiles (overall aroma load) 0± × +0.25? |
| AUTUMN → Alertness and attention (caffeine kick) | +0.25± | AUTUMN → Theanine -0.5± × +0±; AUTUMN → Caffeine +0.25± × +1 |
| AUTUMN → Calm / stress relief | -0.25~± | AUTUMN → Theanine -0.5± × +0.25~; AUTUMN → Caffeine +0.25± × -0.25~ |
| AUTUMN → Iron absorbed from a meal | -0.25± | AUTUMN → Total polyphenols +0.25± × -1 |
| AUTUMN → Pest & disease pressure | -0.25?± | AUTUMN → Free amino acids (total) -0.5 × +0.5?; AUTUMN → Total polyphenols +0.25± × -0.5? |
| LATE-SPR → Bitterness | +0.5 | LATE-SPR → EGCG +0.75 × +0.5; LATE-SPR → Caffeine +0.25 × +1 |
| LATE-SPR → Astringency (drying / puckering) | +0.5 | LATE-SPR → Free amino acids (total) -0.5 × -0.25; LATE-SPR → EGCG +0.75 × +0.75; LATE-SPR → Caffeine +0.25 × +0 |
| LATE-SPR → Umami / brothy freshness | -0.75? | LATE-SPR → Free amino acids (total) -0.5 × +1; LATE-SPR → Theanine -0.5~ × +0.75? |
| LATE-SPR → Sweetness | -0.25? | LATE-SPR → Theanine -0.5~ × +0.25? |
| LATE-SPR → Alertness and attention (caffeine kick) | +0.25± | LATE-SPR → Caffeine +0.25 × +1; LATE-SPR → Theanine -0.5~ × +0± |
| LATE-SPR → Calm / stress relief | -0.25? | LATE-SPR → EGCG +0.75 × -0.25?; LATE-SPR → Caffeine +0.25 × -0.25~; LATE-SPR → Theanine -0.5~ × +0.25~ |
| LATE-SPR → Pest & disease pressure | -0.25? | LATE-SPR → Free amino acids (total) -0.5 × +0.5? |
| COARSE → Bitterness | -0.75 | COARSE → Caffeine -0.75 × +1; COARSE → Total polyphenols -0.25 × +0.5 |
| COARSE → Astringency (drying / puckering) | -0.25 | COARSE → Caffeine -0.75 × +0; COARSE → Free amino acids (total) -0.25 × -0.25; COARSE → Total polyphenols -0.25 × +0.75 |
| COARSE → Umami / brothy freshness | -0.25 | COARSE → Free amino acids (total) -0.25 × +1 |
| COARSE → Floral aroma | -0.5 | COARSE → Terpene volatiles (floral / woody) -0.5 × +1 |
| COARSE → Grassy / fresh-green aroma | +0.25 | COARSE → Green-leaf volatiles (grassy) +0.25 × +0.75 |
| COARSE → Alertness and attention (caffeine kick) | -0.75 | COARSE → Caffeine -0.75 × +1 |
| COARSE → Calm / stress relief | +0.25~ | COARSE → Caffeine -0.75 × -0.25~ |
| COARSE → Iron absorbed from a meal | +0.25 | COARSE → Total polyphenols -0.25 × -1 |
| COARSE → Pest & disease pressure | -0.25? | COARSE → Leaf thickness / toughness +0.75 × -0.5?; COARSE → Free amino acids (total) -0.25 × +0.5?; COARSE → Total polyphenols -0.25 × -0.5? |
| STEMS → Bitterness | -0.25 | STEMS → Caffeine -0.25 × +1 |
| STEMS → Astringency (drying / puckering) | -0.25 | STEMS → Free amino acids (total) +0.75 × -0.25; STEMS → Caffeine -0.25 × +0 |
| STEMS → Umami / brothy freshness | +1? | STEMS → Theanine +1 × +0.75?; STEMS → Free amino acids (total) +0.75 × +1 |
| STEMS → Sweetness | +0.25? | STEMS → Theanine +1 × +0.25? |
| STEMS → Alertness and attention (caffeine kick) | -0.25± | STEMS → Theanine +1 × +0±; STEMS → Caffeine -0.25 × +1 |
| STEMS → Calm / stress relief | +0.25~ | STEMS → Theanine +1 × +0.25~; STEMS → Caffeine -0.25 × -0.25~ |
| STEMS → Pest & disease pressure | +0.5? | STEMS → Free amino acids (total) +0.75 × +0.5? |
| MACHINE → Bitterness | -0.75 | MACHINE → Total catechins -1 × +0.5; MACHINE → Flavonol glycosides -0.75 × +0.5 |
| MACHINE → Astringency (drying / puckering) | -1 | MACHINE → Total catechins -1 × +0.75; MACHINE → Flavonol glycosides -0.75 × +1 |
| MACHINE → Umami / brothy freshness | -0.5? | MACHINE → Theanine -0.5~ × +0.75? |
| MACHINE → Sweetness | -0.25? | MACHINE → Theanine -0.5~ × +0.25? |
| MACHINE → Alertness and attention (caffeine kick) | 0~± | MACHINE → Theanine -0.5~ × +0± |
| MACHINE → Calm / stress relief | -0.25~ | MACHINE → Theanine -0.5~ × +0.25~ |
| MACHINE → Iron absorbed from a meal | +0.5± | MACHINE → Total catechins -1 × -0.5± |
| MACHINE → Yield | -1 | MACHINE → Yield -1 × +1 |
| WITHER → Bitterness | 0~* | WITHER → Total catechins -0.25 × +0.5; WITHER → Caffeine +0.25 × +1; WITHER → Flavonol glycosides -0.5~ × +0.5 |
| WITHER → Astringency (drying / puckering) | -0.75~ | WITHER → Free amino acids (total) +0.5 × -0.25; WITHER → Total catechins -0.25 × +0.75; WITHER → Caffeine +0.25 × +0; WITHER → Flavonol glycosides -0.5~ × +1 |
| WITHER → Umami / brothy freshness | +0.25?±* | WITHER → Free amino acids (total) +0.5 × +1; WITHER → Theanine -0.5± × +0.75? |
| WITHER → Sweetness | -0.25?± | WITHER → Theanine -0.5± × +0.25? |
| WITHER → Floral aroma | +0.5± | WITHER → Terpene volatiles (floral / woody) +0.5± × +1 |
| WITHER → Alertness and attention (caffeine kick) | +0.25± | WITHER → Theanine -0.5± × +0±; WITHER → Caffeine +0.25 × +1 |
| WITHER → Calm / stress relief | -0.25~± | WITHER → Theanine -0.5± × +0.25~; WITHER → Caffeine +0.25 × -0.25~ |
| WITHER → Iron absorbed from a meal | +0.25± | WITHER → Total catechins -0.25 × -0.5± |
| SUN-WITHER → Floral aroma | +0.25 | SUN-WITHER → Terpene volatiles (floral / woody) +0.25 × +1 |
| OXID → Bitterness | -0.75 | OXID → Total polyphenols -0.75 × +0.5; OXID → Total catechins -1 × +0.5; OXID → Flavonol glycosides -0.25 × +0.5; OXID → EGCG -1 × +0.5 |
| OXID → Astringency (drying / puckering) | -1?± | OXID → Total polyphenols -0.75 × +0.75; OXID → Total catechins -1 × +0.75; OXID → Flavonol glycosides -0.25 × +1; OXID → Theaflavins (orange, 'bright' black-tea pigment) 0± × +0.5?; OXID → Theabrownins (dark brown polymers) +0.75~ × -0.25?; OXID → Free amino acids (total) 0 × -0.25; OXID → EGCG -1 × +0.75 |
| OXID → Umami / brothy freshness | 0 | OXID → Free amino acids (total) 0 × +1 |
| OXID → Brightness of a black-tea liquor | -0.75~± | OXID → Theaflavins (orange, 'bright' black-tea pigment) 0± × +0.75; OXID → Thearubigins (red-brown black-tea pigment) +0.75~ × -0.5~; OXID → Theabrownins (dark brown polymers) +0.75~ × -0.75 |
| OXID → Calm / stress relief | +0.25? | OXID → EGCG -1 × -0.25? |
| OXID → Iron absorbed from a meal | +0.25~±* | OXID → Total polyphenols -0.75 × -1; OXID → Total catechins -1 × -0.5±; OXID → Thearubigins (red-brown black-tea pigment) +0.75~ × -1~ |
| FERM-TEMP → Bitterness | -0.5 | FERM-TEMP → Total polyphenols -0.5 × +0.5; FERM-TEMP → Total catechins -0.75 × +0.5 |
| FERM-TEMP → Astringency (drying / puckering) | -0.75?± | FERM-TEMP → Theaflavins (orange, 'bright' black-tea pigment) -1 × +0.5?; FERM-TEMP → Theabrownins (dark brown polymers) 0± × -0.25?; FERM-TEMP → Total polyphenols -0.5 × +0.75; FERM-TEMP → Total catechins -0.75 × +0.75 |
| FERM-TEMP → Brightness of a black-tea liquor | -0.5~±* | FERM-TEMP → Theaflavins (orange, 'bright' black-tea pigment) -1 × +0.75; FERM-TEMP → Thearubigins (red-brown black-tea pigment) -0.5 × -0.5~; FERM-TEMP → Theabrownins (dark brown polymers) 0± × -0.75 |
| FERM-TEMP → Iron absorbed from a meal | +0.75~± | FERM-TEMP → Thearubigins (red-brown black-tea pigment) -0.5 × -1~; FERM-TEMP → Total polyphenols -0.5 × -1; FERM-TEMP → Total catechins -0.75 × -0.5± |
| DRYING → Astringency (drying / puckering) | +0.25 | DRYING → Free amino acids (total) -0.75 × -0.25 |
| DRYING → Umami / brothy freshness | -1? | DRYING → Theanine -0.75 × +0.75?; DRYING → Free amino acids (total) -0.75 × +1 |
| DRYING → Sweetness | -0.25? | DRYING → Theanine -0.75 × +0.25? |
| DRYING → Alertness and attention (caffeine kick) | 0± | DRYING → Theanine -0.75 × +0± |
| DRYING → Calm / stress relief | -0.25~ | DRYING → Theanine -0.75 × +0.25~ |
| FIX → Bitterness | 0 | FIX → EGCG 0 × +0.5 |
| FIX → Astringency (drying / puckering) | -0.25 | FIX → Free amino acids (total) +0.5 × -0.25; FIX → EGCG 0 × +0.75 |
| FIX → Umami / brothy freshness | +0.5 | FIX → Free amino acids (total) +0.5 × +1 |
| FIX → Floral aroma | -1? | FIX → Total volatiles (overall aroma load) -1 × +0.25?; FIX → Terpene volatiles (floral / woody) -1 × +1 |
| FIX → Grassy / fresh-green aroma | -0.25? | FIX → Total volatiles (overall aroma load) -1 × +0.25? |
| FIX → Calm / stress relief | 0? | FIX → EGCG 0 × -0.25? |
| TOSS → Bitterness | -0.25? | TOSS → EGCG -0.25 × +0.5; TOSS → Non-galloylated catechins (C / EC / EGC) -0.5 × +0.25?; TOSS → Caffeine 0 × +1 |
| TOSS → Astringency (drying / puckering) | -0.25?* | TOSS → EGCG -0.25 × +0.75; TOSS → Non-galloylated catechins (C / EC / EGC) -0.5 × +0.25; TOSS → Theaflavins (orange, 'bright' black-tea pigment) +0.5~ × +0.5?; TOSS → Free amino acids (total) +0.5~ × -0.25; TOSS → Caffeine 0 × +0 |
| TOSS → Umami / brothy freshness | +0.5~ | TOSS → Free amino acids (total) +0.5~ × +1 |
| TOSS → Floral aroma | +0.5? | TOSS → Terpene volatiles (floral / woody) +0.5~ × +1; TOSS → α-farnesene +0.5~ × +0.25? |
| TOSS → Brightness of a black-tea liquor | +0.5~ | TOSS → Theaflavins (orange, 'bright' black-tea pigment) +0.5~ × +0.75 |
| TOSS → Alertness and attention (caffeine kick) | 0 | TOSS → Caffeine 0 × +1 |
| TOSS → Calm / stress relief | 0? | TOSS → EGCG -0.25 × -0.25?; TOSS → Caffeine 0 × -0.25~ |
| YELLOW → Bitterness | -0.5~ | YELLOW → Total catechins -0.5~ × +0.5; YELLOW → Flavonol glycosides -0.5~ × +0.5; YELLOW → Caffeine -0.25~ × +1 |
| YELLOW → Astringency (drying / puckering) | -0.75~ | YELLOW → Total catechins -0.5~ × +0.75; YELLOW → Flavonol glycosides -0.5~ × +1; YELLOW → Caffeine -0.25~ × +0 |
| YELLOW → Green colour of the leaf | -0.5~ | YELLOW → Chlorophyll content -0.5~ × +1 |
| YELLOW → Alertness and attention (caffeine kick) | -0.25~ | YELLOW → Caffeine -0.25~ × +1 |
| YELLOW → Calm / stress relief | 0~ | YELLOW → Caffeine -0.25~ × -0.25~ |
| YELLOW → Iron absorbed from a meal | +0.25~± | YELLOW → Total catechins -0.5~ × -0.5± |
| ROAST → Bitterness | -0.25 | ROAST → Total catechins -0.25 × +0.5; ROAST → Caffeine 0 × +1 |
| ROAST → Astringency (drying / puckering) | -0.25? | ROAST → Free amino acids (total) -0.75 × -0.25; ROAST → Theaflavins (orange, 'bright' black-tea pigment) -0.5 × +0.5?; ROAST → Total catechins -0.25 × +0.75; ROAST → Caffeine 0 × +0 |
| ROAST → Umami / brothy freshness | -1? | ROAST → Theanine -1 × +0.75?; ROAST → Free amino acids (total) -0.75 × +1 |
| ROAST → Sweetness | -0.25? | ROAST → Theanine -1 × +0.25? |
| ROAST → Floral aroma | -0.75? | ROAST → Terpene volatiles (floral / woody) -0.5~ × +1; ROAST → α-farnesene -1~ × +0.25? |
| ROAST → Green-yellow infusion (not brown) | -0.5 | ROAST → Browning / darkening of the infusion +0.5 × -1 |
| ROAST → Brightness of a black-tea liquor | -0.5 | ROAST → Theaflavins (orange, 'bright' black-tea pigment) -0.5 × +0.75 |
| ROAST → Alertness and attention (caffeine kick) | 0± | ROAST → Theanine -1 × +0±; ROAST → Caffeine 0 × +1 |
| ROAST → Calm / stress relief | -0.25~ | ROAST → Theanine -1 × +0.25~; ROAST → Caffeine 0 × -0.25~ |
| ROAST → Iron absorbed from a meal | +0.25± | ROAST → Total catechins -0.25 × -0.5± |
| PILE-FERM → Bitterness | -1± | PILE-FERM → Total polyphenols -1 × +0.5; PILE-FERM → EGCG -1 × +0.5; PILE-FERM → Total catechins -1 × +0.5; PILE-FERM → Caffeine 0± × +1; PILE-FERM → Flavonol glycosides -0.25 × +0.5 |
| PILE-FERM → Astringency (drying / puckering) | -0.75?±* | PILE-FERM → Total polyphenols -1 × +0.75; PILE-FERM → EGCG -1 × +0.75; PILE-FERM → Total catechins -1 × +0.75; PILE-FERM → Free amino acids (total) -1 × -0.25; PILE-FERM → Caffeine 0± × +0; PILE-FERM → Theabrownins (dark brown polymers) +1 × -0.25?; PILE-FERM → Theaflavins (orange, 'bright' black-tea pigment) 0± × +0.5?; PILE-FERM → Flavonol glycosides -0.25 × +1 |
| PILE-FERM → Umami / brothy freshness | -1 | PILE-FERM → Free amino acids (total) -1 × +1 |
| PILE-FERM → Sweetness | 0?± | PILE-FERM → Soluble sugars in the plucked shoot 0± × +0.25? |
| PILE-FERM → Aged / woody / stale aroma | +1 | PILE-FERM → Aged / woody / stale aroma (methoxybenzenes, cedrol, linalool oxides) +1 × +1 |
| PILE-FERM → Green-yellow infusion (not brown) | -1 | PILE-FERM → Browning / darkening of the infusion +1 × -1 |
| PILE-FERM → Brightness of a black-tea liquor | -0.75± | PILE-FERM → Theabrownins (dark brown polymers) +1 × -0.75; PILE-FERM → Thearubigins (red-brown black-tea pigment) 0± × -0.5~; PILE-FERM → Theaflavins (orange, 'bright' black-tea pigment) 0± × +0.75 |
| PILE-FERM → Alertness and attention (caffeine kick) | 0± | PILE-FERM → Caffeine 0± × +1 |
| PILE-FERM → Calm / stress relief | +0.25?± | PILE-FERM → EGCG -1 × -0.25?; PILE-FERM → Caffeine 0± × -0.25~ |
| PILE-FERM → Iron absorbed from a meal | +1± | PILE-FERM → Total polyphenols -1 × -1; PILE-FERM → Total catechins -1 × -0.5±; PILE-FERM → Thearubigins (red-brown black-tea pigment) 0± × -1~ |
| FLOWERING → Bitterness | -0.5 | FLOWERING → EGCG -0.75 × +0.5; FLOWERING → Total polyphenols -0.25 × +0.5; FLOWERING → Caffeine 0 × +1 |
| FLOWERING → Astringency (drying / puckering) | -0.5 | FLOWERING → EGCG -0.75 × +0.75; FLOWERING → Free amino acids (total) -0.75 × -0.25; FLOWERING → Total polyphenols -0.25 × +0.75; FLOWERING → Caffeine 0 × +0 |
| FLOWERING → Umami / brothy freshness | -1? | FLOWERING → Theanine -0.75 × +0.75?; FLOWERING → Free amino acids (total) -0.75 × +1 |
| FLOWERING → Sweetness | -0.25? | FLOWERING → Theanine -0.75 × +0.25? |
| FLOWERING → Alertness and attention (caffeine kick) | 0± | FLOWERING → Theanine -0.75 × +0±; FLOWERING → Caffeine 0 × +1 |
| FLOWERING → Calm / stress relief | 0? | FLOWERING → EGCG -0.75 × -0.25?; FLOWERING → Theanine -0.75 × +0.25~; FLOWERING → Caffeine 0 × -0.25~ |
| FLOWERING → Iron absorbed from a meal | +0.25 | FLOWERING → Total polyphenols -0.25 × -1 |
| AGE-RAW → Bitterness | -0.5~ | AGE-RAW → Total polyphenols -0.5~ × +0.5; AGE-RAW → EGCG -0.5~ × +0.5; AGE-RAW → Caffeine 0 × +1 |
| AGE-RAW → Astringency (drying / puckering) | -0.5? | AGE-RAW → Free amino acids (total) -0.75 × -0.25; AGE-RAW → Total polyphenols -0.5~ × +0.75; AGE-RAW → EGCG -0.5~ × +0.75; AGE-RAW → Caffeine 0 × +0; AGE-RAW → Theabrownins (dark brown polymers) +0.5~ × -0.25? |
| AGE-RAW → Umami / brothy freshness | -0.75 | AGE-RAW → Free amino acids (total) -0.75 × +1 |
| AGE-RAW → Floral aroma | -0.75 | AGE-RAW → Terpene volatiles (floral / woody) -0.75 × +1 |
| AGE-RAW → Aged / woody / stale aroma | +1 | AGE-RAW → Aged / woody / stale aroma (methoxybenzenes, cedrol, linalool oxides) +1 × +1 |
| AGE-RAW → Green-yellow infusion (not brown) | -0.75~ | AGE-RAW → Browning / darkening of the infusion +0.75~ × -1 |
| AGE-RAW → Brightness of a black-tea liquor | -0.5~ | AGE-RAW → Theabrownins (dark brown polymers) +0.5~ × -0.75; AGE-RAW → Thearubigins (red-brown black-tea pigment) +0.5~ × -0.5~ |
| AGE-RAW → Alertness and attention (caffeine kick) | 0 | AGE-RAW → Caffeine 0 × +1 |
| AGE-RAW → Calm / stress relief | +0.25? | AGE-RAW → EGCG -0.5~ × -0.25?; AGE-RAW → Caffeine 0 × -0.25~ |
| AGE-RAW → Iron absorbed from a meal | 0~* | AGE-RAW → Total polyphenols -0.5~ × -1; AGE-RAW → Thearubigins (red-brown black-tea pigment) +0.5~ × -1~ |
| AGE-RIPE → Bitterness | -0.75 | AGE-RIPE → Total polyphenols -0.75 × +0.5; AGE-RIPE → EGCG -0.75 × +0.5; AGE-RIPE → Caffeine -0.25 × +1 |
| AGE-RIPE → Astringency (drying / puckering) | -0.75 | AGE-RIPE → Total polyphenols -0.75 × +0.75; AGE-RIPE → EGCG -0.75 × +0.75; AGE-RIPE → Free amino acids (total) -0.5 × -0.25; AGE-RIPE → Caffeine -0.25 × +0; AGE-RIPE → Theabrownins (dark brown polymers) 0 × -0.25? |
| AGE-RIPE → Umami / brothy freshness | -0.5 | AGE-RIPE → Free amino acids (total) -0.5 × +1 |
| AGE-RIPE → Aged / woody / stale aroma | +0.5 | AGE-RIPE → Aged / woody / stale aroma (methoxybenzenes, cedrol, linalool oxides) +0.5 × +1 |
| AGE-RIPE → Brightness of a black-tea liquor | -0.5~ | AGE-RIPE → Thearubigins (red-brown black-tea pigment) +1 × -0.5~; AGE-RIPE → Theabrownins (dark brown polymers) 0 × -0.75 |
| AGE-RIPE → Alertness and attention (caffeine kick) | -0.25 | AGE-RIPE → Caffeine -0.25 × +1 |
| AGE-RIPE → Calm / stress relief | +0.25? | AGE-RIPE → EGCG -0.75 × -0.25?; AGE-RIPE → Caffeine -0.25 × -0.25~ |
| AGE-RIPE → Iron absorbed from a meal | -0.25~* | AGE-RIPE → Total polyphenols -0.75 × -1; AGE-RIPE → Thearubigins (red-brown black-tea pigment) +1 × -1~ |
| SHELF → Bitterness | -0.25~ | SHELF → Total catechins -0.5~ × +0.5 |
| SHELF → Astringency (drying / puckering) | -0.5~ | SHELF → Total catechins -0.5~ × +0.75 |
| SHELF → Iron absorbed from a meal | +0.25~± | SHELF → Total catechins -0.5~ × -0.5± |
| STORE-T → Bitterness | -0.25~ | STORE-T → Total catechins -0.25~ × +0.5 |
| STORE-T → Astringency (drying / puckering) | -0.25~ | STORE-T → Total catechins -0.25~ × +0.75 |
| STORE-T → Green colour of the leaf | -0.5~ | STORE-T → Chlorophyll content -0.5~ × +1 |
| STORE-T → Iron absorbed from a meal | +0.25~± | STORE-T → Total catechins -0.25~ × -0.5± |
| ALK-W → Bitterness | -0.75?± | ALK-W → Total catechins -1 × +0.5; ALK-W → EGCG -1 × +0.5; ALK-W → Non-galloylated catechins (C / EC / EGC) -1 × +0.25?; ALK-W → Caffeine 0± × +1 |
| ALK-W → Astringency (drying / puckering) | -1± | ALK-W → Total catechins -1 × +0.75; ALK-W → EGCG -1 × +0.75; ALK-W → Non-galloylated catechins (C / EC / EGC) -1 × +0.25; ALK-W → Caffeine 0± × +0 |
| ALK-W → Floral aroma | 0?± | ALK-W → Total volatiles (overall aroma load) 0± × +0.25? |
| ALK-W → Grassy / fresh-green aroma | 0?± | ALK-W → Total volatiles (overall aroma load) 0± × +0.25? |
| ALK-W → Green-yellow infusion (not brown) | -1 | ALK-W → Browning / darkening of the infusion +1 × -1 |
| ALK-W → Alertness and attention (caffeine kick) | 0± | ALK-W → Caffeine 0± × +1 |
| ALK-W → Calm / stress relief | +0.25?± | ALK-W → EGCG -1 × -0.25?; ALK-W → Caffeine 0± × -0.25~ |
| ALK-W → Iron absorbed from a meal | +0.5± | ALK-W → Total catechins -1 × -0.5± |
| HARD-W → Bitterness | -0.75 | HARD-W → EGCG -1 × +0.5; HARD-W → Total catechins -1 × +0.5 |
| HARD-W → Astringency (drying / puckering) | -1 | HARD-W → EGCG -1 × +0.75; HARD-W → Total catechins -1 × +0.75 |
| HARD-W → Floral aroma | 0?± | HARD-W → Total volatiles (overall aroma load) 0± × +0.25? |
| HARD-W → Grassy / fresh-green aroma | 0?± | HARD-W → Total volatiles (overall aroma load) 0± × +0.25? |
| HARD-W → Green-yellow infusion (not brown) | -0.75 | HARD-W → Browning / darkening of the infusion +0.75 × -1 |
| HARD-W → Clarity of the infusion | -1 | HARD-W → Haze, tea cream and surface film (scum) +1 × -1 |
| HARD-W → Calm / stress relief | +0.25? | HARD-W → EGCG -1 × -0.25? |
| HARD-W → Iron absorbed from a meal | +0.5± | HARD-W → Total catechins -1 × -0.5± |
| IRON-W → Bitterness | -0.25 | IRON-W → Total catechins -0.25 × +0.5 |
| IRON-W → Astringency (drying / puckering) | -0.25 | IRON-W → Total catechins -0.25 × +0.75 |
| IRON-W → Floral aroma | 0?± | IRON-W → Total volatiles (overall aroma load) 0± × +0.25? |
| IRON-W → Grassy / fresh-green aroma | -0.5± | IRON-W → Total volatiles (overall aroma load) 0± × +0.25?; IRON-W → Green-leaf volatiles (grassy) -0.5 × +0.75 |
| IRON-W → Iron absorbed from a meal | +0.25± | IRON-W → Total catechins -0.25 × -0.5± |
| BREW-T → Bitterness | +0.75~ | BREW-T → Caffeine +0.5 × +1; BREW-T → Total catechins +0.5 × +0.5; BREW-T → Total polyphenols +0.5 × +0.5; BREW-T → Flavonol glycosides +0.5~ × +0.5 |
| BREW-T → Astringency (drying / puckering) | +0.75? | BREW-T → Caffeine +0.5 × +0; BREW-T → Total catechins +0.5 × +0.75; BREW-T → Total polyphenols +0.5 × +0.75; BREW-T → Theaflavins (orange, 'bright' black-tea pigment) +0.75 × +0.5?; BREW-T → Free amino acids (total) +0.25~ × -0.25; BREW-T → Flavonol glycosides +0.5~ × +1 |
| BREW-T → Umami / brothy freshness | +0.25~ | BREW-T → Free amino acids (total) +0.25~ × +1; BREW-T → Theanine 0 × +0.75? |
| BREW-T → Sweetness | 0? | BREW-T → Theanine 0 × +0.25? |
| BREW-T → Floral aroma | +0.25? | BREW-T → Total volatiles (overall aroma load) +0.5~ × +0.25? |
| BREW-T → Grassy / fresh-green aroma | +0.25? | BREW-T → Total volatiles (overall aroma load) +0.5~ × +0.25? |
| BREW-T → Green-yellow infusion (not brown) | -0.5 | BREW-T → Browning / darkening of the infusion +0.5 × -1 |
| BREW-T → Brightness of a black-tea liquor | +0.25~* | BREW-T → Theaflavins (orange, 'bright' black-tea pigment) +0.75 × +0.75; BREW-T → Thearubigins (red-brown black-tea pigment) +0.75 × -0.5~ |
| BREW-T → Alertness and attention (caffeine kick) | +0.5± | BREW-T → Caffeine +0.5 × +1; BREW-T → Theanine 0 × +0± |
| BREW-T → Calm / stress relief | -0.25~ | BREW-T → Caffeine +0.5 × -0.25~; BREW-T → Theanine 0 × +0.25~ |
| BREW-T → Iron absorbed from a meal | -1~± | BREW-T → Total catechins +0.5 × -0.5±; BREW-T → Total polyphenols +0.5 × -1; BREW-T → Thearubigins (red-brown black-tea pigment) +0.75 × -1~ |
| STEEP → Bitterness | +0.75~ | STEEP → Caffeine +0.75 × +1; STEEP → Total catechins +0.5~ × +0.5; STEEP → Total polyphenols +0.25 × +0.5 |
| STEEP → Astringency (drying / puckering) | +0.5~ | STEEP → Caffeine +0.75 × +0; STEEP → Total catechins +0.5~ × +0.75; STEEP → Total polyphenols +0.25 × +0.75 |
| STEEP → Umami / brothy freshness | +0.5? | STEEP → Theanine +0.5 × +0.75? |
| STEEP → Sweetness | +0.25? | STEEP → Theanine +0.5 × +0.25? |
| STEEP → Floral aroma | 0?± | STEEP → Total volatiles (overall aroma load) 0± × +0.25? |
| STEEP → Grassy / fresh-green aroma | 0?± | STEEP → Total volatiles (overall aroma load) 0± × +0.25? |
| STEEP → Alertness and attention (caffeine kick) | +0.75± | STEEP → Caffeine +0.75 × +1; STEEP → Theanine +0.5 × +0± |
| STEEP → Calm / stress relief | 0~ | STEEP → Caffeine +0.75 × -0.25~; STEEP → Theanine +0.5 × +0.25~ |
| STEEP → Iron absorbed from a meal | -0.5~± | STEEP → Total catechins +0.5~ × -0.5±; STEEP → Total polyphenols +0.25 × -1 |
| LEAF-RATIO → Bitterness | +0.75~ | LEAF-RATIO → Total polyphenols +0.5~ × +0.5; LEAF-RATIO → Caffeine +0.5~ × +1 |
| LEAF-RATIO → Astringency (drying / puckering) | +0.25~ | LEAF-RATIO → Total polyphenols +0.5~ × +0.75; LEAF-RATIO → Caffeine +0.5~ × +0; LEAF-RATIO → Free amino acids (total) +0.5~ × -0.25 |
| LEAF-RATIO → Umami / brothy freshness | +0.5~ | LEAF-RATIO → Free amino acids (total) +0.5~ × +1 |
| LEAF-RATIO → Alertness and attention (caffeine kick) | +0.5~ | LEAF-RATIO → Caffeine +0.5~ × +1 |
| LEAF-RATIO → Calm / stress relief | -0.25~ | LEAF-RATIO → Caffeine +0.5~ × -0.25~ |
| LEAF-RATIO → Iron absorbed from a meal | -0.5~ | LEAF-RATIO → Total polyphenols +0.5~ × -1 |
| RESTEEP → Bitterness | -0.75?± | RESTEEP → Caffeine -0.5± × +1; RESTEEP → Non-galloylated catechins (C / EC / EGC) -0.5 × +0.25?; RESTEEP → EGCG 0± × +0.5; RESTEEP → Total polyphenols -0.5~ × +0.5 |
| RESTEEP → Astringency (drying / puckering) | -0.5~± | RESTEEP → Caffeine -0.5± × +0; RESTEEP → Non-galloylated catechins (C / EC / EGC) -0.5 × +0.25; RESTEEP → EGCG 0± × +0.75; RESTEEP → Total polyphenols -0.5~ × +0.75; RESTEEP → Free amino acids (total) 0 × -0.25 |
| RESTEEP → Umami / brothy freshness | -0.5? | RESTEEP → Theanine -0.75 × +0.75?; RESTEEP → Free amino acids (total) 0 × +1 |
| RESTEEP → Sweetness | -0.25? | RESTEEP → Theanine -0.75 × +0.25? |
| RESTEEP → Alertness and attention (caffeine kick) | -0.5± | RESTEEP → Caffeine -0.5± × +1; RESTEEP → Theanine -0.75 × +0± |
| RESTEEP → Calm / stress relief | 0~± | RESTEEP → Caffeine -0.5± × -0.25~; RESTEEP → Theanine -0.75 × +0.25~; RESTEEP → EGCG 0± × -0.25? |
| RESTEEP → Iron absorbed from a meal | +0.5~ | RESTEEP → Total polyphenols -0.5~ × -1 |
| COLD-BREW → Bitterness | -0.75?± | COLD-BREW → Total polyphenols -0.5 × +0.5; COLD-BREW → Non-galloylated catechins (C / EC / EGC) +0.75 × +0.25?; COLD-BREW → EGCG -0.5± × +0.5; COLD-BREW → Caffeine -0.75 × +1 |
| COLD-BREW → Astringency (drying / puckering) | -0.5± | COLD-BREW → Total polyphenols -0.5 × +0.75; COLD-BREW → Non-galloylated catechins (C / EC / EGC) +0.75 × +0.25; COLD-BREW → EGCG -0.5± × +0.75; COLD-BREW → Caffeine -0.75 × +0 |
| COLD-BREW → Green-yellow infusion (not brown) | +0.5~ | COLD-BREW → Browning / darkening of the infusion -0.5~ × -1 |
| COLD-BREW → Alertness and attention (caffeine kick) | -0.75 | COLD-BREW → Caffeine -0.75 × +1 |
| COLD-BREW → Calm / stress relief | +0.25?± | COLD-BREW → EGCG -0.5± × -0.25?; COLD-BREW → Caffeine -0.75 × -0.25~ |
| COLD-BREW → Iron absorbed from a meal | +0.5 | COLD-BREW → Total polyphenols -0.5 × -1 |
| BAG → Bitterness | +0.5 | BAG → Caffeine +0.5 × +1 |
| BAG → Astringency (drying / puckering) | 0 | BAG → Caffeine +0.5 × +0 |
| BAG → Floral aroma | +0.25? | BAG → Total volatiles (overall aroma load) +0.5~ × +0.25? |
| BAG → Grassy / fresh-green aroma | +0.25? | BAG → Total volatiles (overall aroma load) +0.5~ × +0.25? |
| BAG → Alertness and attention (caffeine kick) | +0.5 | BAG → Caffeine +0.5 × +1 |
| BAG → Calm / stress relief | -0.25~ | BAG → Caffeine +0.5 × -0.25~ |
| POT-STEEL → Bitterness | +0.25 | POT-STEEL → Total polyphenols +0.25 × +0.5; POT-STEEL → Caffeine +0.25 × +1 |
| POT-STEEL → Astringency (drying / puckering) | +0.25? | POT-STEEL → Total polyphenols +0.25 × +0.75; POT-STEEL → Caffeine +0.25 × +0; POT-STEEL → Theaflavins (orange, 'bright' black-tea pigment) +0.25 × +0.5? |
| POT-STEEL → Brightness of a black-tea liquor | 0~ | POT-STEEL → Theaflavins (orange, 'bright' black-tea pigment) +0.25 × +0.75; POT-STEEL → Thearubigins (red-brown black-tea pigment) +0.25 × -0.5~ |
| POT-STEEL → Alertness and attention (caffeine kick) | +0.25 | POT-STEEL → Caffeine +0.25 × +1 |
| POT-STEEL → Calm / stress relief | 0~ | POT-STEEL → Caffeine +0.25 × -0.25~ |
| POT-STEEL → Iron absorbed from a meal | -0.5~ | POT-STEEL → Total polyphenols +0.25 × -1; POT-STEEL → Thearubigins (red-brown black-tea pigment) +0.25 × -1~ |
| POT-CLAY → Astringency (drying / puckering) | 0~ | POT-CLAY → Free amino acids (total) +0.25~ × -0.25 |
| POT-CLAY → Umami / brothy freshness | +0.25~ | POT-CLAY → Free amino acids (total) +0.25~ × +1 |
| MILK → Bitterness | -0.5~ | MILK → Milk added to the tea (more milk per tea) +1 × -0.5~ |
| MILK → Astringency (drying / puckering) | -0.5~ | MILK → Milk added to the tea (more milk per tea) +1 × -0.5~ |
| MILK → Sweetness | +0.5~ | MILK → Milk added to the tea (more milk per tea) +1 × +0.5~ |
| LEAF-AGE → Bitterness | -0.5? | LEAF-AGE → EGCG -0.5~ × +0.5; LEAF-AGE → Caffeine -0.5~ × +1; LEAF-AGE → Non-galloylated catechins (C / EC / EGC) +0.5? × +0.25?; LEAF-AGE → Total catechins -0.5? × +0.5 |
| LEAF-AGE → Astringency (drying / puckering) | -0.5? | LEAF-AGE → EGCG -0.5~ × +0.75; LEAF-AGE → Caffeine -0.5~ × +0; LEAF-AGE → Non-galloylated catechins (C / EC / EGC) +0.5? × +0.25; LEAF-AGE → Total catechins -0.5? × +0.75 |
| LEAF-AGE → Umami / brothy freshness | -0.5? | LEAF-AGE → Theanine -0.5~ × +0.75? |
| LEAF-AGE → Sweetness | -0.25? | LEAF-AGE → Theanine -0.5~ × +0.25? |
| LEAF-AGE → Floral aroma | -0.5? | LEAF-AGE → Terpene volatiles (floral / woody) -0.5? × +1 |
| LEAF-AGE → Grassy / fresh-green aroma | +0.5? | LEAF-AGE → Green-leaf volatiles (grassy) +0.5? × +0.75 |
| LEAF-AGE → Alertness and attention (caffeine kick) | -0.5~± | LEAF-AGE → Theanine -0.5~ × +0±; LEAF-AGE → Caffeine -0.5~ × +1 |
| LEAF-AGE → Calm / stress relief | 0? | LEAF-AGE → Theanine -0.5~ × +0.25~; LEAF-AGE → EGCG -0.5~ × -0.25?; LEAF-AGE → Caffeine -0.5~ × -0.25~ |
| LEAF-AGE → Iron absorbed from a meal | +0.25?± | LEAF-AGE → Total catechins -0.5? × -0.5± |
| LEAF-AGE → Pest & disease pressure | -0.25? | LEAF-AGE → Lignin +0.5~ × -0.25? |
| CHL → Bitterness | +0.25? | CHL → Total catechins +0.5? × +0.5 |
| CHL → Astringency (drying / puckering) | +0.5? | CHL → Free amino acids (total) -0.75 × -0.25; CHL → Total catechins +0.5? × +0.75 |
| CHL → Umami / brothy freshness | -1? | CHL → Free amino acids (total) -0.75 × +1; CHL → Theanine -0.75 × +0.75? |
| CHL → Sweetness | -0.25? | CHL → Theanine -0.75 × +0.25? |
| CHL → Alertness and attention (caffeine kick) | 0± | CHL → Theanine -0.75 × +0± |
| CHL → Calm / stress relief | -0.25~ | CHL → Theanine -0.75 × +0.25~ |
| CHL → Iron absorbed from a meal | -0.25?± | CHL → Total catechins +0.5? × -0.5± |
| CHL → Pest & disease pressure | -0.5? | CHL → Free amino acids (total) -0.75 × +0.5? |
| PHOTOSYN → Bitterness | +0.5 | PHOTOSYN → EGCG +1 × +0.5 |
| PHOTOSYN → Astringency (drying / puckering) | +0.75 | PHOTOSYN → EGCG +1 × +0.75 |
| PHOTOSYN → Calm / stress relief | -0.25? | PHOTOSYN → EGCG +1 × -0.25? |
| FROST → Bitterness | +0.25? | FROST → Total polyphenols +0.5? × +0.5 |
| FROST → Astringency (drying / puckering) | +0.5? | FROST → Free amino acids (total) -0.75? × -0.25; FROST → Total polyphenols +0.5? × +0.75 |
| FROST → Umami / brothy freshness | -0.75? | FROST → Free amino acids (total) -0.75? × +1 |
| FROST → Iron absorbed from a meal | -0.5? | FROST → Total polyphenols +0.5? × -1 |
| FROST → Yield | -0.75? | FROST → Yield -0.75 × +1; FROST → Bud break / active flushing (opposite of dormancy) -0.5? × +0.5 |
| FROST → Pest & disease pressure | -0.5? | FROST → Free amino acids (total) -0.75? × +0.5?; FROST → Total polyphenols +0.5? × -0.5? |
| TREE-AGE → Bitterness | -0.25± | TREE-AGE → EGCG -0.5 × +0.5; TREE-AGE → Caffeine 0± × +1 |
| TREE-AGE → Astringency (drying / puckering) | -0.5± | TREE-AGE → EGCG -0.5 × +0.75; TREE-AGE → Free amino acids (total) 0± × -0.25; TREE-AGE → Caffeine 0± × +0 |
| TREE-AGE → Umami / brothy freshness | 0?± | TREE-AGE → Free amino acids (total) 0± × +1; TREE-AGE → Theanine 0± × +0.75? |
| TREE-AGE → Sweetness | 0?± | TREE-AGE → Theanine 0± × +0.25? |
| TREE-AGE → Alertness and attention (caffeine kick) | 0± | TREE-AGE → Theanine 0± × +0±; TREE-AGE → Caffeine 0± × +1 |
| TREE-AGE → Calm / stress relief | +0.25?± | TREE-AGE → EGCG -0.5 × -0.25?; TREE-AGE → Theanine 0± × +0.25~; TREE-AGE → Caffeine 0± × -0.25~ |
| TREE-AGE → Pest & disease pressure | 0?± | TREE-AGE → Free amino acids (total) 0± × +0.5? |
| AMINO → Pest & disease pressure | +0.5? | FREE-AA → Leafhopper pressure (population / feeding / survival) +0.5? × +1 |
| CATECHIN → Pest & disease pressure | -0.5~ | POLYPHEN → Leafhopper pressure (population / feeding / survival) -0.5? × +1; CATECH → Anthracnose / brown blight infection (Colletotrichum; mature leaves) -0.5~ × +1 |
| FLAV-GLY → Pest & disease pressure | -0.5~ | ANTHO → Anthracnose / brown blight infection (Colletotrichum; mature leaves) -0.5~ × +1 |
| ALKALOID → Pest & disease pressure | -0.5~ | CAFF → Anthracnose / brown blight infection (Colletotrichum; mature leaves) -0.5~ × +1 |
| DEFENCE → Bitterness | -0.25? | PPO → EGCG -0.5? × +0.5 |
| DEFENCE → Astringency (drying / puckering) | -0.25?* | PPO → EGCG -0.5? × +0.75; PPO → Theaflavins (orange, 'bright' black-tea pigment) +0.5? × +0.5? |
| DEFENCE → Brightness of a black-tea liquor | +0.25?* | PPO → Theaflavins (orange, 'bright' black-tea pigment) +0.5? × +0.75; PPO → Thearubigins (red-brown black-tea pigment) +0.5? × -0.5~ |
| DEFENCE → Calm / stress relief | +0.25? | PPO → EGCG -0.5? × -0.25? |
| DEFENCE → Iron absorbed from a meal | -0.5? | PPO → Thearubigins (red-brown black-tea pigment) +0.5? × -1~ |
| DEFENCE → Pest & disease pressure | -0.5? | THICK → Leafhopper pressure (population / feeding / survival) -0.5? × +1 |
| LEAF-TEMP → Bitterness | +0.25~ | LEAF-TEMP → Total polyphenols +0.25~ × +0.5 |
| LEAF-TEMP → Astringency (drying / puckering) | +0.25~ | LEAF-TEMP → Total polyphenols +0.25~ × +0.75 |
| LEAF-TEMP → Iron absorbed from a meal | -0.25~ | LEAF-TEMP → Total polyphenols +0.25~ × -1 |
| LEAF-TEMP → Pest & disease pressure | -0.25? | LEAF-TEMP → Total polyphenols +0.25~ × -0.5? |
| OLD-LEAF → Yield | +0.25 | OLD-LEAF → Shoot growth (rate / weight) +0.25 × +1 |
| ANTHRAC → Bitterness | -0.25~±* | ANTHRAC → EGCG -0.75 × +0.5; ANTHRAC → Flavonol glycosides +0.5~ × +0.5; ANTHRAC → Caffeine 0± × +1; ANTHRAC → Theobromine -0.5~ × +0± |
| ANTHRAC → Astringency (drying / puckering) | 0~±* | ANTHRAC → EGCG -0.75 × +0.75; ANTHRAC → Flavonol glycosides +0.5~ × +1; ANTHRAC → Caffeine 0± × +0 |
| ANTHRAC → Green colour of the leaf | -0.5? | ANTHRAC → Anthocyanins +1 × -0.5? |
| ANTHRAC → Alertness and attention (caffeine kick) | 0± | ANTHRAC → Caffeine 0± × +1 |
| ANTHRAC → Calm / stress relief | +0.25?± | ANTHRAC → EGCG -0.75 × -0.25?; ANTHRAC → Caffeine 0± × -0.25~ |
| ANTHRAC → Yield | -0.75 | ANTHRAC → Yield -0.75 × +1 |
| ANTHRAC → Pest & disease pressure | +0.75?* | ANTHRAC → Callose +0.5~ × -0.5?; ANTHRAC → Anthracnose / brown blight infection (Colletotrichum; mature leaves) +1 × +1 |
| GREY-BLT → Bitterness | +0.5* | GREY-BLT → EGCG +1 × +0.5; GREY-BLT → Caffeine +1 × +1; GREY-BLT → Flavonol glycosides -1 × +0.5 |
| GREY-BLT → Astringency (drying / puckering) | -0.25* | GREY-BLT → EGCG +1 × +0.75; GREY-BLT → Caffeine +1 × +0; GREY-BLT → Flavonol glycosides -1 × +1 |
| GREY-BLT → Alertness and attention (caffeine kick) | +1 | GREY-BLT → Caffeine +1 × +1 |
| GREY-BLT → Calm / stress relief | -0.5? | GREY-BLT → EGCG +1 × -0.25?; GREY-BLT → Caffeine +1 × -0.25~ |
| GREY-BLT → Pest & disease pressure | +1 | GREY-BLT → Grey blight infection (Pestalotiopsis-like fungi; wounded mature leaves) +1 × +1 |
| SHOOT-DIS → Bitterness | -0.75? | BLISTER → Total catechins -0.5 × +0.5; BLISTER → EGCG -0.75 × +0.5; BLISTER → Non-galloylated catechins (C / EC / EGC) +0.5 × +0.25?; BLISTER → Caffeine -0.5 × +1; LEAFSPOT → Total catechins -0.25 × +0.5; LEAFSPOT → EGCG -0.5~ × +0.5; LEAFSPOT → Non-galloylated catechins (C / EC / EGC) +0.75 × +0.25?; LEAFSPOT → Caffeine -0.5~ × +1 |
| SHOOT-DIS → Astringency (drying / puckering) | -0.5* | BLISTER → Total catechins -0.5 × +0.75; BLISTER → EGCG -0.75 × +0.75; BLISTER → Non-galloylated catechins (C / EC / EGC) +0.5 × +0.25; BLISTER → Caffeine -0.5 × +0; BLISTER → Free amino acids (total) -0.5 × -0.25; LEAFSPOT → Total catechins -0.25 × +0.75; LEAFSPOT → EGCG -0.5~ × +0.75; LEAFSPOT → Non-galloylated catechins (C / EC / EGC) +0.75 × +0.25; LEAFSPOT → Caffeine -0.5~ × +0; LEAFSPOT → Free amino acids (total) -0.75 × -0.25 |
| SHOOT-DIS → Umami / brothy freshness | -1? | BLISTER → Free amino acids (total) -0.5 × +1; BLISTER → Theanine -0.5 × +0.75?; LEAFSPOT → Free amino acids (total) -0.75 × +1; LEAFSPOT → Theanine -1 × +0.75? |
| SHOOT-DIS → Sweetness | -0.25? | BLISTER → Theanine -0.5 × +0.25?; BLISTER → Soluble sugars in the plucked shoot +0.75 × +0.25?; LEAFSPOT → Theanine -1 × +0.25?; LEAFSPOT → Soluble sugars in the plucked shoot +0.5 × +0.25? |
| SHOOT-DIS → Floral aroma | -0.75? | BLISTER → Total volatiles (overall aroma load) -0.75 × +0.25?; LEAFSPOT → Total volatiles (overall aroma load) -1 × +0.25?; LEAFSPOT → Terpene volatiles (floral / woody) -0.75 × +1 |
| SHOOT-DIS → Grassy / fresh-green aroma | -0.75? | BLISTER → Total volatiles (overall aroma load) -0.75 × +0.25?; BLISTER → Green-leaf volatiles (grassy) -1 × +0.75; LEAFSPOT → Total volatiles (overall aroma load) -1 × +0.25? |
| SHOOT-DIS → Alertness and attention (caffeine kick) | -0.5± | BLISTER → Caffeine -0.5 × +1; BLISTER → Theanine -0.5 × +0±; LEAFSPOT → Caffeine -0.5~ × +1; LEAFSPOT → Theanine -1 × +0± |
| SHOOT-DIS → Calm / stress relief | +0.25? | BLISTER → EGCG -0.75 × -0.25?; BLISTER → Caffeine -0.5 × -0.25~; BLISTER → Theanine -0.5 × +0.25~; LEAFSPOT → EGCG -0.5~ × -0.25?; LEAFSPOT → Caffeine -0.5~ × -0.25~; LEAFSPOT → Theanine -1 × +0.25~ |
| SHOOT-DIS → Iron absorbed from a meal | +0.25± | BLISTER → Total catechins -0.5 × -0.5±; LEAFSPOT → Total catechins -0.25 × -0.5± |
| SHOOT-DIS → Yield | -0.75 | BLISTER → Yield -0.75 × +1 |
| SHOOT-DIS → Pest & disease pressure | +0.75?* | BLISTER → Free amino acids (total) -0.5 × +0.5?; BLISTER → Blister blight infection (Exobasidium vexans; young shoot, field) +1 × +1; LEAFSPOT → Free amino acids (total) -0.75 × +0.5?; LEAFSPOT → Small leaf spot infection (Didymella segeticola; young shoot, field) +1 × +1 |
| BUD-SUGAR → Yield | +0.25? | BUD-SUGAR → Bud break / active flushing (opposite of dormancy) +0.5? × +0.5 |
| GROWTH → Yield | +0.25 | BUDBREAK → Shoot growth (rate / weight) +0.25 × +1 |

---
Generated by `scripts/relevance_matrix.py` from `edges.csv`, `groups.csv`, `outcomes.csv` and `relevance.csv`.
