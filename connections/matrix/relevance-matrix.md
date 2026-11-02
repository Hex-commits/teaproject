# Relevance Matrix: What It Does to the Tea

The third level of the derivation:

1. [matrix.md](matrix.md): every cause → measured effect (compounds, physiology), from the papers.
2. [matrix-compact.md](matrix-compact.md): related effects merged.
3. **This file:** effects translated into what a drinker notices (taste, aroma, colour, caffeine) or a grower cares about (yield, pests).

**How the translation works.** Each measured compound gets an impact on each outcome, taken from sensory studies. The main measure is dose-over-threshold: how many times above the level people can taste or smell it the compound sits in a real infusion. Reconstitution tests (rebuilding a tea's taste from pure compounds) are also used. See the table "Which measured things actually matter". A cause's impact on an outcome combines all its routes through compounds. A route's direction is the product of its two steps, and it is high only when both steps are high. Routes in one direction keep the strongest size. With opposing routes the stronger direction wins at low size; on equal strength the direction with more routes wins; a full tie cancels. Disputed (`±`) steps count as none.

**Impact scale and markers** as in the detailed matrix (↑↑ high positive, ↑ low positive, 0 none, ↓ low negative, ↓↓ high negative; `~` size not reported, `?` claim or unmeasured impact, `±` sources disagree). The marker shows the *weakest* evidence along any route. `*` means different compounds push the outcome in opposite directions.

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

| Measured effect | Relevance | Drives (impact) | Basis |
|---|---|---|---|
| Aged / woody / stale aroma (methoxybenzenes, cedrol, linalool oxides) | **Key driver** | AGED ↑↑ | Same thing |
| Anthracnose / brown blight infection (Colletotrichum; mature leaves) | **Key driver** | PESTS ↑↑ | Same thing |
| Blister blight infection (Exobasidium vexans; young shoot, field) | **Key driver** | PESTS ↑↑ | Same thing |
| Browning / darkening of the infusion | **Key driver** | LIQ-COL ↓↓ | Browning replaces the yellow-green of a green tea infusion with brown |
| Caffeine | **Key driver** | BITTER ↑↑, ASTRINGE 0, ALERT ↑↑, CALM ↓~ | Caffeine alone reproduces 46–58 % of infusion bitterness; single largest bitter compound (threshold 500 µM, li2022); Caffeine solutions had very low astringency and did not change astringency when added to the astringent compounds; Caffeine drives the attention gains: 75 mg improved attention tasks and mood within 30 min (dodd2015); theanine + caffeine vs placebo SMD 0.20–0.71 on attention in hour 2, 'likely attributable to caffeine' (payne2025); Green tea with a third of the caffeine lowered salivary α-amylase 73.9 → 64.7 U/mL (−12 %) and improved sleep reports in middle-aged adults (unno2017-lcgt); morning α-amylase fell in elderly drinkers (unno2017-eld, n = 10); caffeine counteracts theanine (claim behind the CE/TA ratio, unno2025) |
| Chlorophyll content | **Key driver** | LEAF-COL ↑↑ | Chlorophyll + chlorophyllide vs brown breakdown products tracked the colour ranking of dry tea; infusion colour differed little |
| EGCG | **Key driver** | ASTRINGE ↑↑, BITTER ↑, CALM ↓? | Astringency dose-over-threshold 1.19–1.43; Bitterness dose-over-threshold 0.86–1.04; adds bitterness in mixture; EGCG counteracts theanine and arginine (claim behind the CE/TA ratio) |
| Flavonol glycosides | **Key driver** | ASTRINGE ↑↑, BITTER ↑ | Dose-over-threshold 1.2–5.9, the highest of all compounds measured ('velvety' astringency); Enhance caffeine bitterness |
| Free amino acids (total) | **Key driver** | UMAMI ↑↑, ASTRINGE ↓, PESTS ↑? | Main umami / 'fresh-brisk' factor; highest-amino-acid tea had highest umami; Umami vs astringency r = −0.56; amino acids buffer polyphenol astringency (phenol : amino-acid ratio); Amino-acid-rich leaves attract leafhoppers |
| Green-leaf volatiles (grassy) | **Key driver** | GRASSY ↑↑ | Leaf alcohol among the 'clean fragrance' odorants (high dilution factor) |
| Grey blight infection (Pestalotiopsis-like fungi; wounded mature leaves) | **Key driver** | PESTS ↑↑ | Same thing |
| Haze, tea cream and surface film (scum) | **Key driver** | CLARITY ↓↓ | Haze and film are the opposite of a clear liquor |
| Hotrienol (formed in processing) | **Key driver** | HONEY ↑↑ | Odour activity 10–24 ×; the honey note |
| Leafhopper pressure (population / feeding / survival) | **Key driver** | PESTS ↑↑ | Same thing |
| Shoot growth (rate / weight) | **Key driver** | YIELD ↑↑ | Yield = shoot number × shoot weight |
| Terpene volatiles (floral / woody) | **Key driver** | FLORAL ↑↑ | Linalool odour activity 1,900–3,200 ×; geraniol 18–23 ×; (E)-nerolidol 16–62 × |
| Theabrownins (dark brown polymers) | **Key driver** | BRIGHT ↓↓, ASTRINGE ↓? | Theaflavin index negatively correlated with theabrownins and total liquor colour (R² > 0.7): dull, dark liquor; Theabrownins negatively associated with bitterness and astringency; give the mellow taste (claim) |
| Theaflavins (orange, 'bright' black-tea pigment) | **Key driver** | BRIGHT ↑↑, ASTRINGE ↑? | Theaflavin index (10TFRB) vs liquor brightness R² > 0.7; theaflavins give the bright orange-gold liquor; Theaflavin digallate is astringent and adds 'strength' / briskness (claim) |
| Theanine | **Key driver** | UMAMI ↑↑?, SWEET ↑?, ALERT 0±, CALM ↑~ | Main sweet/umami compound (claim); > 60 % of free amino acids; Claimed sweet note; Theanine alone (≥50 mg) sped choice reaction time (SMD −0.35, payne2025) and visual reaction time (−15 ms; simple reaction time and Stroop n.s.; matyus2025); at tea-like doses (50 mg theanine + 75 mg caffeine) theanine cancelled caffeine's attention and mood gains (dodd2015); a single 100 mg dose showed no gain beyond the baseline gap (baba2021); 200 mg a day for 4 weeks: anxiety, depression and sleep scores improved within the theanine period, but not significantly vs placebo except sleep latency (hidese2019); 200 mg blunted the blood-pressure rise under a mental task and lowered tension-anxiety (yoto2012, n = 14); low-ratio matcha lowered anxiety vs a high-ratio matcha (unno2018-matcha, n = 39); relaxation and sleep evidence inconclusive (payne2025) |
| Thearubigins (red-brown black-tea pigment) | **Key driver** | BRIGHT ↓~, IRON ↓↓~ | More thearubigins → lower liquor lightness (TRs = 60.0 − 0.568 L); Black-tea tannins are mostly oxidised polymers (thearubigins); black tea inhibits iron absorption at least as much as green tea |
| Total catechins | **Key driver** | ASTRINGE ↑↑, BITTER ↑, IRON ↓± | Galloylated catechins dominate; catechins are 70–80 % of polyphenols; Catechins r > 0.5 with bitterness; Green tea with a meal: 12.1 → 8.9 %, n.s. (−26 %) |
| Total polyphenols | **Key driver** | ASTRINGE ↑↑, BITTER ↑, PESTS ↓?, IRON ↓↓ | Total polyphenols r > 0.5 with astringency; highest-polyphenol tea most astringent; Total polyphenols r > 0.5 with bitterness; Polyphenol-rich leaves deter leafhoppers; Black tea with a meal: iron absorption 18.2 → 7.1 % (150 mL) and 19.7 → 5.6 % (300 mL), −61 to −72 %; other single-meal studies −20 % to −90 % (delimont2017); a black-tea-based polyphenol supplement cut fractional absorption 5.21 → 3.01 % (−42 %, stable isotopes, buerkli2022) |
| Yield | **Key driver** | YIELD ↑↑ | Same thing |
| Anthocyanins | **Contributor** | LEAF-COL ↓? | Purple pigment masks green in young leaves |
| Bound aroma precursors (glycosides) | **Contributor** | FLORAL ↑? | Glycoside-bound linalool/benzyl alcohol, released during processing; size depends on processing |
| Bud break / active flushing (opposite of dormancy) | **Contributor** | YIELD ↑ | More active (non-dormant) shoots → more pluckable shoots |
| Callose | **Contributor** | PESTS ↓? | Seals stylet insertion sites |
| Diendiol I | **Contributor** | HONEY ↑? | Precursor that becomes hotrienol during processing |
| Glutathione | **Contributor** | UMAMI ↑~, ASTRINGE ↑~, BITTER ↑~ | Added at 40 µg/mL (×4–6 the 6–10 µg/mL of a 1:50 green-tea infusion): kokumi (thickness) and umami up; The same addition also raised astringency; The same addition also raised bitterness |
| Leaf thickness / toughness | **Contributor** | PESTS ↓? | Tough leaves are harder to pierce |
| Lignin | **Contributor** | PESTS ↓? | Physical barrier |
| Non-galloylated catechins (C / EC / EGC) | **Contributor** | ASTRINGE ↑, BITTER ↑? | EGC dose-over-threshold 0.52–0.69, EC 0.02–0.03: below threshold; Claimed to enhance bitterness |
| Soluble sugars in the plucked shoot | **Contributor** | SWEET ↑? | han2024 credits sugars for the sweeter taste of blister-blight tea (panel: 'strong sweetness'). zhong2023: soluble sugars in green tea sit below taste threshold. Derived: 44.7 mg/g × 3 g in 150 ml ≈ 0.9 g/l even at full extraction. Kept weak |
| Total volatiles (overall aroma load) | **Contributor** | FLORAL ↑?, GRASSY ↑? | Less total volatile load = weaker overall aroma; no odour-activity data for the lost compounds; The largest single loss in blister blight was (Z)-3-hexenyl acetate, a green-leaf note |
| α-farnesene | **Contributor** | FLORAL ↑? | Woody / sweet / floral descriptor; no odour-activity data |
| Theobromine | **Not perceptible: safe to ignore for quality** | BITTER 0± | Bitterness was fully reconstituted from caffeine + 6 polyphenols without theobromine (ye2025). But caffeine-free C. gymnogyna green tea (theobromine 2.2 %, no caffeine) was the most bitter of three wild-Camellia teas (zeng2022, 20 panelists); theobromine binds TAS2R bitter receptors (cited) |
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
| **Bitterness** | ↓~* | ↓? | ↑~ | ↑~* | ↓~± |  |  |  |  |  |  |  |  | 0?* |  |  | ↓± |  |  | ↓± | ↓~±* | 0± | 0?* | ↓~ | ↑± | ↓~±* |  | ↓↓± | 0~±* | ↓ | ↑ | ↓ | ↓~ | ↑? | ↑~± | 0± | ↑ | ↓↓ | ↓ | ↓ | ↓~* |  | ↓ | ↓ |  | 0 | ↓? | ↓~ | ↓ | ↓± | ↓ | ↓~ | ↓ | ↓~ | ↓~ | ↓?± | ↓ | ↓ | ↑~ | ↑↑~ | ↑~ | ↓?± | ↓?±* | ↑ | ↑ |  | ↓~ | ↓?* | ↑? | ↑ | ↑? | ↓± |  |  |  |  | ↓? | ↑~ |  | 0~±* | ↑* | ↓?* |  |  |
| **Astringency (drying / puckering)** | ↓~ | ↓ | ↑~ | ↑~* | ↓~ |  |  |  |  |  |  |  |  | ↓?* |  |  | ↓± |  |  | ↓± | ↓~±* | ↓~± | ↓* | 0~* | ↑↑± | ↓~±* |  | 0 | ↓~± | 0 | ↑* | ↓ | ↓~ | ↑? | ↑↑~± | ↑± | ↑↑ | 0* | ↓ | ↓↓ | ↓~ |  | ↓↓?± | ↓↓?± | ↑ | ↓ | ↓?* | ↓~ | ↓?* | ↓?±* | ↓* | ↓?* | ↓* | ↓~ | ↓~ | ↓↓± | ↓↓ | ↓ | ↑?* | ↑~ | 0~* | ↓~± | 0±* | 0 | ↑? | ↓~ | ↓~ | ↓?* | ↑? | ↑↑ | ↑? | ↓± |  |  |  |  | 0?* | ↑~ |  | ↓~±* | 0* | ↓* |  |  |
| **Umami / brothy freshness** | ↑? |  |  | ↓↓? |  |  |  |  |  |  |  |  | ↓↓? | ↑~± |  |  | 0?± |  |  | ↓? | ↑? | ↑~ | ↑ | ↓? | ↓ | ↑↑? |  |  | ↑? |  | ↑↑ | ↑ | ↑~ | ↓↓? | ↓↓? | ↓± | ↓? | ↓ | ↑↑? | ↓? | ↑± |  | 0 |  | ↓↓? | ↑ | ↑~ |  | ↓↓? | ↓↓ | ↓↓? | ↓↓ | ↓ |  |  |  |  |  | ↑~ | ↑? | ↑~ | ↓↓? |  |  |  | ↑~ |  | ↓? | ↓↓? |  | ↓↓? | 0?± |  |  |  |  |  |  |  |  |  | ↓↓? |  |  |
| **Sweetness** | ↑? |  |  | ↓? |  |  |  |  |  |  |  |  | ↓? | ↑?± |  |  | 0?± |  |  | ↓? | ↑? |  |  | ↓? | 0? | ↑? |  |  | ↑? |  |  |  |  | ↓? | ↓? | ↓?± | ↓? |  | ↑? | ↓? | 0?± |  |  |  | ↓? |  |  |  | ↓? | 0?± | ↓? |  |  |  |  |  |  |  | 0? | ↑? |  | ↓? |  |  |  |  | ↑~ | ↓? | ↓? |  |  | 0?± |  |  |  |  |  |  |  |  |  | 0?* |  |  |
| **Floral aroma** | ↑? |  |  | ↑? | ↑↑? | ↑? |  |  |  | ↑? |  |  |  | 0± |  |  | ↑↑ |  |  |  | 0± | ↑? |  |  |  |  |  |  |  |  |  |  |  |  | ↓~ | ↓± |  | ↓ |  |  | 0± | ↑ |  |  |  | ↓↓? | ↑? |  | ↓? |  |  | ↓↓ |  |  |  | 0?± | 0?± | 0?± | ↑? | 0?± |  |  |  | ↑? |  |  |  | ↓? |  |  |  |  |  |  |  |  |  |  |  |  |  | ↓↓? |  |  |
| **Honey / fruity note** |  |  |  |  | ↑? |  |  |  |  |  |  | ↑? |  |  |  |  | ↑↑ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0± |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Grassy / fresh-green aroma** |  |  |  |  | ↑ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0± |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0?± |  | ↑ |  |  |  |  |  |  |  | ↓? |  |  |  |  |  |  |  |  |  | 0?± | 0?± | ↓± | ↑? | 0?± |  |  |  | ↑? |  |  |  | ↑? |  |  |  |  |  |  |  |  |  |  |  |  |  | ↓↓? |  |  |
| **Aged / woody / stale aroma** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ↑↑ |  | ↑↑ | ↑ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Green colour of the leaf** | ↑~ | ↓~ | ↓? |  |  |  |  |  |  |  |  |  | ↓ | ↓? |  |  |  |  |  | ↑ | ↑~ |  |  |  |  | ↓↓ | ↓? |  | ↑~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ↓~ |  |  |  |  |  |  | ↓~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ↓? |  |  |  |  |
| **Green-yellow infusion (not brown)** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ↓ | ↓↓ |  | ↓↓~ |  |  |  | ↓↓ | ↓↓ |  | ↓ |  |  |  | ↑~ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Clarity of the infusion** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ↓↓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **Brightness of a black-tea liquor** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ↓↓~± | ↓~±* |  |  | ↑~ |  | ↓ | ↓↓± |  | ↓~ | ↓~ |  |  |  |  |  | ↑~* |  |  |  |  |  | 0~* |  |  |  |  |  |  |  |  |  |  |  | 0?* |  |  |  |  |  |  |  |
| **Alertness and attention (caffeine kick)** | ↑~± |  |  | 0~± |  |  |  |  |  |  |  |  | 0± | 0± |  |  | ↓± |  |  | 0?± | ↓↓± | 0± |  | 0~± | 0± | 0± |  | ↓↓ | ↑± | ↓ |  | ↓ | ↓~ | ↑?± | 0± | 0± | ↑± | ↓↓ | ↓± | 0~± | ↑± |  |  |  | 0± |  | 0 | ↓~ | 0± | 0± | 0± | 0 | ↓ |  |  | 0± |  |  | ↑± | ↑↑± | ↑~ | 0± | ↓↓ | ↑ | ↑ |  |  | ↓~± | 0± |  |  | 0± |  |  |  |  |  |  |  | 0± | ↑↑ | ↓± |  |  |
| **Calm / stress relief** | ↑?* | ↑? | ↓? | ↓? | ↑? |  |  |  |  |  |  |  | ↓~ | 0~± |  |  | ↑~± |  |  | ↓?± | ↑~± | 0~± | ↑? | ↓~ | 0?± | ↑?± |  | ↑~ | 0~* | ↑~ |  | ↑~ | ↑~ | ↓? | ↓?± | 0~± | ↓? | ↑~ | ↑~ | ↓~ | ↓~± |  | ↑? |  | ↓~ | 0? | ↑? | ↑~ | ↓~ | ↑?± | 0?* | ↑? | ↑? |  |  | ↑?± | ↑? |  | ↓~ | 0~* | ↓~ | ↓~± | ↑~± | ↓~ | ↓~ |  |  | ↑?* | ↓~ | ↓? |  | ↑?± |  |  |  |  | ↑? |  |  | ↑?± | ↓? | ↑?* |  |  |
| **Iron absorbed from a meal** | ↑~± | 0± | 0~± | 0~± | ↑~ |  |  |  |  |  |  |  |  | 0?± |  |  | 0± |  |  | 0± | ↓~± | 0± |  | ↑~ | 0± | ↑↑± |  |  | 0~± |  | 0± | ↑ |  | 0?± | ↓~± | 0± |  | ↑ |  | 0± | 0± |  | 0~±* | ↑~± |  |  |  | 0~± | 0± | ↑↑± | ↑ | 0~* | 0~* | 0~± | 0~± | 0± | 0± | 0± | ↓↓~± | ↓± | ↓~ | ↑~ | ↑ |  | ↓~ |  |  | 0?± | 0?± |  | ↓? |  |  |  |  |  | ↓? | ↓~ |  |  |  | 0± |  |  |
| **Yield** |  |  |  | ↓ |  |  | ↓? | ↓ |  |  | ↑~ |  |  |  |  | ↓ | ↓? | ↑ |  | ↑↑~ | ↑↑? | 0± |  | ↓~ |  |  |  |  | ↑ | 0* |  |  |  | ↑? |  |  |  |  |  | ↓↓ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ↓↓? |  |  |  |  |  |  |  | ↑ | ↓↓ |  | ↓↓ | ↑? | ↑ |
| **Pest & disease pressure** | ↑?* |  | ↓? | ↓? | 0± |  |  |  | ↓~ | ↓↓? |  |  | ↓↓~ | ↑? | ↑↑? |  | ↑?± | ↓↓ | ↑↑ | ↑↑~ | 0± | ↑? | ↑? | 0?* | ↓? | ↑? |  |  | ↑?± | ↓? | ↑?* | ↑? | ↑? | ↓?* | ↓? | ↓?± | ↓? | ↓?* | ↑? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ↓? | ↓? |  | ↓? | 0?± | ↑? | ↓~ | ↓~ | ↓~ | ↓? | ↓? |  | ↑?* | ↑↑ | ↑?* |  |  |

</div>

## In plain words

- **Shade (light reduced below ambient)**: less bitterness~ (mixed); less astringency (drying / puckering)~; more umami / brothy freshness?; more sweetness?; more floral aroma?; more green colour of the leaf~; more alertness and attention (caffeine kick)~±; more calm / stress relief? (mixed); more iron absorbed from a meal~±; more pest & disease pressure? (mixed).
- **Light above photosynthetic optimum**: less bitterness?; less astringency (drying / puckering); less green colour of the leaf~; more calm / stress relief?; iron absorbed from a meal: sources disagree.
- **UV-B exposure**: more bitterness~; more astringency (drying / puckering)~; less green colour of the leaf?; less calm / stress relief?; iron absorbed from a meal: sources disagree; less pest & disease pressure?.
- **Leafhopper feeding (~3 weeks)**: more bitterness~ (mixed); more astringency (drying / puckering)~ (mixed); much less umami / brothy freshness?; less sweetness?; more floral aroma?; alertness and attention (caffeine kick): sources disagree; less calm / stress relief?; iron absorbed from a meal: sources disagree; less yield; less pest & disease pressure?.
- **Leafhopper feeding & visible damage (days)**: less bitterness~±; less astringency (drying / puckering)~; much more floral aroma?; more honey / fruity note?; more grassy / fresh-green aroma; more calm / stress relief?; more iron absorbed from a meal~; pest & disease pressure: sources disagree.
- **Jasmonic acid**: more floral aroma?.
- **Abscisic acid**: less yield?.
- **CsDREB17 expression**: less yield.
- **Salicylic acid**: less pest & disease pressure~.
- **Defence elicitors (wounding; (E)-nerolidol vapour)**: more floral aroma?; much less pest & disease pressure?.
- **Growth hormones (zeatin; gibberellin)**: more yield~.
- **Floral / honey aroma (terpenes, diendiol I → hotrienol, bound precursors)**: more honey / fruity note?.
- **Heat stress (> 35 °C)**: much less umami / brothy freshness?; less sweetness?; less green colour of the leaf; alertness and attention (caffeine kick): sources disagree; less calm / stress relief~; much less pest & disease pressure~.
- **Chilling / cold acclimation (about 0–10 °C, no ice)**: bitterness roughly unchanged (opposing effects cancel); less astringency (drying / puckering)? (mixed); more umami / brothy freshness~±; more sweetness?±; floral aroma: sources disagree; less green colour of the leaf?; alertness and attention (caffeine kick): sources disagree; calm / stress relief: sources disagree; iron absorbed from a meal: sources disagree; more pest & disease pressure?.
- **Relative humidity (higher)**: much more pest & disease pressure?.
- **Heavy / prolonged monsoon rain (season total, late retreat)**: less yield.
- **Altitude (higher)**: less bitterness±; less astringency (drying / puckering)±; umami / brothy freshness: sources disagree; sweetness: sources disagree; much more floral aroma; much more honey / fruity note; less alertness and attention (caffeine kick)±; more calm / stress relief~±; iron absorbed from a meal: sources disagree; less yield?; more pest & disease pressure?±.
- **Sunshine hours (more; less cloud)**: more yield; much less pest & disease pressure.
- **Leaf wetness duration (longer)**: much more pest & disease pressure.
- **Warm temperature & long days (growing season; within ~12–30 °C)**: less bitterness±; less astringency (drying / puckering)±; less umami / brothy freshness?; less sweetness?; more green colour of the leaf; alertness and attention (caffeine kick): sources disagree; less calm / stress relief?±; iron absorbed from a meal: sources disagree; much more yield~; much more pest & disease pressure~.
- **Water supply (more; drought = less)**: less bitterness~± (mixed); less astringency (drying / puckering)~± (mixed); more umami / brothy freshness?; more sweetness?; floral aroma: sources disagree; grassy / fresh-green aroma: sources disagree; more green colour of the leaf~; much less alertness and attention (caffeine kick)±; more calm / stress relief~±; less iron absorbed from a meal~±; much more yield?; pest & disease pressure: sources disagree.
- **Soil pH (higher; tea range ~3.3–6.5)**: bitterness: sources disagree; less astringency (drying / puckering)~±; more umami / brothy freshness~; more floral aroma?; alertness and attention (caffeine kick): sources disagree; calm / stress relief: sources disagree; iron absorbed from a meal: sources disagree; yield: sources disagree; more pest & disease pressure?.
- **Soil fertility (organic matter, available N and P)**: bitterness roughly unchanged (opposing effects cancel); less astringency (drying / puckering) (mixed); more umami / brothy freshness; more calm / stress relief?; more pest & disease pressure?.
- **Years of continuous tea monoculture (soil sickness)**: less bitterness~; astringency (drying / puckering) roughly unchanged (opposing effects cancel); less umami / brothy freshness?; less sweetness?; alertness and attention (caffeine kick): sources disagree; less calm / stress relief~; more iron absorbed from a meal~; less yield~; pest & disease pressure roughly unchanged (opposing effects cancel).
- **Assam-type genotype (var. assamica, large leaf; vs China type / var. sinensis)**: more bitterness±; much more astringency (drying / puckering)±; less umami / brothy freshness; alertness and attention (caffeine kick): sources disagree; calm / stress relief: sources disagree; iron absorbed from a meal: sources disagree; less pest & disease pressure?.
- **Albino / yellow-leaf cultivar (chlorophyll-deficient shoots; vs green leaves)**: less bitterness~± (mixed); less astringency (drying / puckering)~± (mixed); much more umami / brothy freshness?; more sweetness?; much less green colour of the leaf; alertness and attention (caffeine kick): sources disagree; more calm / stress relief?±; much more iron absorbed from a meal±; more pest & disease pressure?.
- **Purple-leaf cultivar (anthocyanin-rich shoots)**: less green colour of the leaf?.
- **Theobromine-type genotype (caffeine-free relatives: cocoa tea, wild Camellia)**: much less bitterness±; much less alertness and attention (caffeine kick); more calm / stress relief~.
- **Nitrogen fertilisation (more)**: bitterness roughly unchanged (opposing effects cancel); less astringency (drying / puckering)~±; more umami / brothy freshness?; more sweetness?; more green colour of the leaf~; more alertness and attention (caffeine kick)±; calm / stress relief roughly unchanged (opposing effects cancel); iron absorbed from a meal: sources disagree; more yield; more pest & disease pressure?±.
- **Plucking interval (longer)**: less bitterness; less alertness and attention (caffeine kick); more calm / stress relief~; yield roughly unchanged (opposing effects cancel); less pest & disease pressure?.
- **Tree intercropping**: more bitterness; more astringency (drying / puckering) (mixed); much more umami / brothy freshness; iron absorbed from a meal: sources disagree; more pest & disease pressure? (mixed).
- **Legume intercropping / green manure (soybean, vetch)**: less bitterness; less astringency (drying / puckering); more umami / brothy freshness; less alertness and attention (caffeine kick); more calm / stress relief~; more iron absorbed from a meal; more pest & disease pressure?.
- **Organic instead of chemical fertiliser (long-term)**: less bitterness~; less astringency (drying / puckering)~; more umami / brothy freshness~; less alertness and attention (caffeine kick)~; more calm / stress relief~; more pest & disease pressure?.
- **Shoot removal (plucking; pruning)**: more bitterness?; more astringency (drying / puckering)?; much less umami / brothy freshness?; less sweetness?; more alertness and attention (caffeine kick)?±; less calm / stress relief?; iron absorbed from a meal: sources disagree; more yield?; less pest & disease pressure? (mixed).
- **Summer harvest (vs spring)**: more bitterness~±; much more astringency (drying / puckering)~±; much less umami / brothy freshness?; less sweetness?; less floral aroma~; alertness and attention (caffeine kick): sources disagree; less calm / stress relief?±; less iron absorbed from a meal~±; less pest & disease pressure?.
- **Autumn harvest (vs spring)**: bitterness: sources disagree; more astringency (drying / puckering)±; less umami / brothy freshness±; less sweetness?±; less floral aroma±; honey / fruity note: sources disagree; grassy / fresh-green aroma: sources disagree; alertness and attention (caffeine kick): sources disagree; calm / stress relief: sources disagree; iron absorbed from a meal: sources disagree; less pest & disease pressure?±.
- **Later pick within the spring flush (weeks after the first pluck)**: more bitterness; much more astringency (drying / puckering); less umami / brothy freshness?; less sweetness?; more alertness and attention (caffeine kick)±; less calm / stress relief?; less pest & disease pressure?.
- **Coarser plucking standard (bud + 3–4 leaves instead of bud + 1–2)**: much less bitterness; astringency (drying / puckering) roughly unchanged (opposing effects cancel); less umami / brothy freshness; less floral aroma; more grassy / fresh-green aroma; much less alertness and attention (caffeine kick); more calm / stress relief~; more iron absorbed from a meal; less pest & disease pressure? (mixed).
- **Stems (internodes) kept in the plucked leaf**: less bitterness; less astringency (drying / puckering); much more umami / brothy freshness?; more sweetness?; less alertness and attention (caffeine kick)±; more calm / stress relief~; more pest & disease pressure?.
- **Machine harvesting (non-selective cutter) instead of hand plucking**: less bitterness; much less astringency (drying / puckering); less umami / brothy freshness?; less sweetness?; alertness and attention (caffeine kick): sources disagree; less calm / stress relief~; iron absorbed from a meal: sources disagree; much less yield.
- **Withering degree / time (more moisture loss)**: less bitterness~ (mixed); less astringency (drying / puckering)~; more umami / brothy freshness±; sweetness: sources disagree; floral aroma: sources disagree; more alertness and attention (caffeine kick)±; less calm / stress relief~±; iron absorbed from a meal: sources disagree.
- **Sun or light withering (vs indoor)**: more floral aroma.
- **Oxidation extent in black-tea fermentation (longer, more oxygen)**: less bitterness; much less astringency (drying / puckering)?±; much less brightness of a black-tea liquor~±; more calm / stress relief?; iron absorbed from a meal roughly unchanged (opposing effects cancel).
- **Fermentation temperature (higher, ~20–35 °C)**: less bitterness; much less astringency (drying / puckering)?±; less brightness of a black-tea liquor~± (mixed); more iron absorbed from a meal~±.
- **Drying / firing (black tea)**: more astringency (drying / puckering); much less umami / brothy freshness?; less sweetness?; alertness and attention (caffeine kick): sources disagree; less calm / stress relief~.
- **Fixing (kill-green: pan, drum or steam heat)**: less astringency (drying / puckering); more umami / brothy freshness; much less floral aroma?; less grassy / fresh-green aroma?.
- **Tossing and resting (oolong zuoqing)**: less bitterness?; less astringency (drying / puckering)? (mixed); more umami / brothy freshness~; more floral aroma?; more brightness of a black-tea liquor~; more calm / stress relief?.
- **Yellowing (menhuang: damp-heat heaping of yellow tea)**: less bitterness~; less astringency (drying / puckering)~; less green colour of the leaf~; less alertness and attention (caffeine kick)~; more calm / stress relief~; iron absorbed from a meal: sources disagree.
- **Roasting (oolong re-firing over charcoal or in an oven)**: less bitterness; less astringency (drying / puckering)? (mixed); much less umami / brothy freshness?; less sweetness?; less floral aroma?; less green-yellow infusion (not brown); less brightness of a black-tea liquor; alertness and attention (caffeine kick): sources disagree; less calm / stress relief~; iron absorbed from a meal: sources disagree.
- **Microbial pile fermentation (wodui; ripe pu-erh and dark tea, ~30–60 days)**: less bitterness±; less astringency (drying / puckering)?± (mixed); much less umami / brothy freshness; sweetness: sources disagree; much more aged / woody / stale aroma; much less green-yellow infusion (not brown); much less brightness of a black-tea liquor±; alertness and attention (caffeine kick): sources disagree; more calm / stress relief?±; much more iron absorbed from a meal±.
- **Golden-flower fermentation of Fu brick tea (Eurotium / Aspergillus cristatum)**: less bitterness; less astringency (drying / puckering) (mixed); much less umami / brothy freshness?; less sweetness?; alertness and attention (caffeine kick): sources disagree; calm / stress relief roughly unchanged (opposing effects cancel); more iron absorbed from a meal.
- **Years of storage: raw pu-erh, white and other unfermented teas**: less bitterness~; less astringency (drying / puckering)? (mixed); much less umami / brothy freshness; much less floral aroma; much more aged / woody / stale aroma; much less green-yellow infusion (not brown)~; less brightness of a black-tea liquor~; more calm / stress relief?; iron absorbed from a meal roughly unchanged (opposing effects cancel).
- **Years of storage: ripe pu-erh and dark teas (already fermented)**: less bitterness; less astringency (drying / puckering) (mixed); less umami / brothy freshness; more aged / woody / stale aroma; less brightness of a black-tea liquor~; less alertness and attention (caffeine kick); more calm / stress relief?; iron absorbed from a meal roughly unchanged (opposing effects cancel).
- **Months on the shelf (green tea, sealed)**: less bitterness~; less astringency (drying / puckering)~; iron absorbed from a meal: sources disagree.
- **Warmer storage (green tea; room / 40 °C vs refrigerated / frozen)**: less bitterness~; less astringency (drying / puckering)~; less green colour of the leaf~; iron absorbed from a meal: sources disagree.
- **Brewing-water alkalinity / pH (bicarbonate)**: less bitterness?±; much less astringency (drying / puckering)±; floral aroma: sources disagree; grassy / fresh-green aroma: sources disagree; much less green-yellow infusion (not brown); alertness and attention (caffeine kick): sources disagree; more calm / stress relief?±; iron absorbed from a meal: sources disagree.
- **Brewing-water hardness and minerals (Ca, Mg, dissolved solids)**: less bitterness; much less astringency (drying / puckering); floral aroma: sources disagree; grassy / fresh-green aroma: sources disagree; much less green-yellow infusion (not brown); much less clarity of the infusion; more calm / stress relief?; iron absorbed from a meal: sources disagree.
- **Iron in brewing water**: less bitterness; less astringency (drying / puckering); floral aroma: sources disagree; less grassy / fresh-green aroma±; iron absorbed from a meal: sources disagree.
- **Brewing-water temperature (hotter; ~60–100 °C)**: more bitterness~; more astringency (drying / puckering)? (mixed); more umami / brothy freshness~; more floral aroma?; more grassy / fresh-green aroma?; less green-yellow infusion (not brown); more brightness of a black-tea liquor~ (mixed); more alertness and attention (caffeine kick)±; less calm / stress relief~; much less iron absorbed from a meal~±.
- **Steeping time (longer)**: much more bitterness~; more astringency (drying / puckering)~; more umami / brothy freshness?; more sweetness?; floral aroma: sources disagree; grassy / fresh-green aroma: sources disagree; much more alertness and attention (caffeine kick)±; calm / stress relief roughly unchanged (opposing effects cancel); less iron absorbed from a meal±.
- **Leaf-to-water ratio (more leaf per cup)**: more bitterness~; astringency (drying / puckering) roughly unchanged (opposing effects cancel); more umami / brothy freshness~; more alertness and attention (caffeine kick)~; less calm / stress relief~; less iron absorbed from a meal~.
- **Later infusions of the same leaves (re-steeping)**: less bitterness?±; less astringency (drying / puckering)~±; much less umami / brothy freshness?; less sweetness?; alertness and attention (caffeine kick): sources disagree; less calm / stress relief~±; more iron absorbed from a meal~.
- **Cold brewing (hours in cold water instead of a hot steep)**: less bitterness?± (mixed); astringency (drying / puckering) roughly unchanged (opposing effects cancel); more green-yellow infusion (not brown)~; much less alertness and attention (caffeine kick); more calm / stress relief~±; more iron absorbed from a meal.
- **Tea bag (broken leaf) instead of loose leaf**: more bitterness; more floral aroma?; more grassy / fresh-green aroma?; more alertness and attention (caffeine kick); less calm / stress relief~.
- **Chrome-steel instead of porcelain teapot**: more bitterness; more astringency (drying / puckering)?; brightness of a black-tea liquor roughly unchanged (opposing effects cancel); more alertness and attention (caffeine kick); less calm / stress relief~; less iron absorbed from a meal~.
- **Purple-clay (zisha / Yixing) teapot**: less astringency (drying / puckering)~; more umami / brothy freshness~.
- **Milk added to the tea (more milk per tea)**: less bitterness~; less astringency (drying / puckering)~; more sweetness~.
- **Leaf age (lower position on the shoot)**: less bitterness? (mixed); less astringency (drying / puckering)? (mixed); less umami / brothy freshness?; less sweetness?; less floral aroma?; more grassy / fresh-green aroma?; less alertness and attention (caffeine kick)~±; more calm / stress relief? (mixed); iron absorbed from a meal: sources disagree; less pest & disease pressure?.
- **Chlorophyll content**: more bitterness?; more astringency (drying / puckering)?; much less umami / brothy freshness?; less sweetness?; alertness and attention (caffeine kick): sources disagree; less calm / stress relief~; iron absorbed from a meal: sources disagree; less pest & disease pressure?.
- **Photosynthesis (net rate / capacity)**: more bitterness; much more astringency (drying / puckering); less calm / stress relief?.
- **Frost injury to buds and young leaves (Tmin ≲ 0–4 °C after bud break)**: more bitterness?; more astringency (drying / puckering)?; much less umami / brothy freshness?; less iron absorbed from a meal?; much less yield?; less pest & disease pressure?.
- **Tree age (old or ancient trees vs young bushes)**: less bitterness±; less astringency (drying / puckering)±; umami / brothy freshness: sources disagree; sweetness: sources disagree; alertness and attention (caffeine kick): sources disagree; more calm / stress relief?±; pest & disease pressure: sources disagree.
- **Theanine & free amino acids (umami / sweet)**: more pest & disease pressure?.
- **Catechins & polyphenols incl. EGCG (astringency)**: less pest & disease pressure~.
- **Flavonol glycosides & anthocyanins**: less pest & disease pressure~.
- **Caffeine & theobromine (bitterness)**: less pest & disease pressure~.
- **Physical & enzymatic defences (leaf toughness, lignin, wax, callose, PPO)**: less bitterness?; astringency (drying / puckering) roughly unchanged (opposing effects cancel); brightness of a black-tea liquor roughly unchanged (opposing effects cancel); more calm / stress relief?; less iron absorbed from a meal?; less pest & disease pressure?.
- **Leaf / canopy temperature**: more bitterness~; more astringency (drying / puckering)~; less iron absorbed from a meal~; less pest & disease pressure?.
- **Overwintering-leaf share of canopy photosynthesis**: more yield.
- **Anthracnose / brown blight infection (Colletotrichum; mature leaves)**: bitterness roughly unchanged (opposing effects cancel); less astringency (drying / puckering)~± (mixed); less green colour of the leaf?; alertness and attention (caffeine kick): sources disagree; more calm / stress relief?±; much less yield; more pest & disease pressure? (mixed).
- **Grey blight infection (Pestalotiopsis-like fungi; wounded mature leaves)**: more bitterness (mixed); astringency (drying / puckering) roughly unchanged (opposing effects cancel); much more alertness and attention (caffeine kick); less calm / stress relief?; much more pest & disease pressure.
- **Fungal disease of the young shoot, field (blister blight; small leaf spot)**: less bitterness? (mixed); less astringency (drying / puckering) (mixed); much less umami / brothy freshness?; sweetness roughly unchanged (opposing effects cancel); much less floral aroma?; much less grassy / fresh-green aroma?; less alertness and attention (caffeine kick)±; more calm / stress relief? (mixed); iron absorbed from a meal: sources disagree; much less yield; more pest & disease pressure? (mixed).
- **Soluble sugars in the bud**: more yield?.
- **Flushing & shoot growth (bud break, shoot growth, yield)**: more yield.

## Cell provenance

| Cause → Outcome | Result | Routes (cause → node, node → outcome) |
|---|---|---|
| SHADE → Bitterness | ↓~* | SHADE → Total catechins ↓~, then ↑; SHADE → EGCG ↓~, then ↑; SHADE → Total polyphenols ↓~, then ↑; SHADE → Flavonol glycosides ↓~, then ↑; SHADE → Caffeine ↑~, then ↑↑ |
| SHADE → Astringency (drying / puckering) | ↓~ | SHADE → Free amino acids (total) ↑~, then ↓; SHADE → Total catechins ↓~, then ↑↑; SHADE → EGCG ↓~, then ↑↑; SHADE → Total polyphenols ↓~, then ↑↑; SHADE → Flavonol glycosides ↓~, then ↑↑; SHADE → Caffeine ↑~, then 0 |
| SHADE → Umami / brothy freshness | ↑? | SHADE → Free amino acids (total) ↑~, then ↑↑; SHADE → Theanine ↑~, then ↑↑? |
| SHADE → Sweetness | ↑? | SHADE → Theanine ↑~, then ↑? |
| SHADE → Floral aroma | ↑? | SHADE → Bound aroma precursors (glycosides) ↑~, then ↑? |
| SHADE → Green colour of the leaf | ↑~ | SHADE → Chlorophyll content ↑~, then ↑↑ |
| SHADE → Alertness and attention (caffeine kick) | ↑~± | SHADE → Theanine ↑~, then 0±; SHADE → Caffeine ↑~, then ↑↑ |
| SHADE → Calm / stress relief | ↑?* | SHADE → Theanine ↑~, then ↑~; SHADE → EGCG ↓~, then ↓?; SHADE → Caffeine ↑~, then ↓~ |
| SHADE → Iron absorbed from a meal | ↑~± | SHADE → Total catechins ↓~, then ↓±; SHADE → Total polyphenols ↓~, then ↓↓ |
| SHADE → Pest & disease pressure | ↑?* | SHADE → Free amino acids (total) ↑~, then ↑?; SHADE → Total polyphenols ↓~, then ↓?; SHADE → Leafhopper pressure (population / feeding / survival) ↓?, then ↑↑ |
| HI-LIGHT → Bitterness | ↓? | HI-LIGHT → Total catechins ↓, then ↑; HI-LIGHT → EGCG ↓, then ↑; HI-LIGHT → Non-galloylated catechins (C / EC / EGC) ↓↓, then ↑? |
| HI-LIGHT → Astringency (drying / puckering) | ↓ | HI-LIGHT → Total catechins ↓, then ↑↑; HI-LIGHT → EGCG ↓, then ↑↑; HI-LIGHT → Non-galloylated catechins (C / EC / EGC) ↓↓, then ↑ |
| HI-LIGHT → Green colour of the leaf | ↓~ | HI-LIGHT → Chlorophyll content ↓~, then ↑↑ |
| HI-LIGHT → Calm / stress relief | ↑? | HI-LIGHT → EGCG ↓, then ↓? |
| HI-LIGHT → Iron absorbed from a meal | 0± | HI-LIGHT → Total catechins ↓, then ↓± |
| UV-B → Bitterness | ↑~ | UV-B → Total catechins ↑~, then ↑; UV-B → Flavonol glycosides ↑~, then ↑; UV-B → EGCG ↑~, then ↑ |
| UV-B → Astringency (drying / puckering) | ↑~ | UV-B → Total catechins ↑~, then ↑↑; UV-B → Flavonol glycosides ↑~, then ↑↑; UV-B → EGCG ↑~, then ↑↑ |
| UV-B → Green colour of the leaf | ↓? | UV-B → Anthocyanins ↑?, then ↓? |
| UV-B → Calm / stress relief | ↓? | UV-B → EGCG ↑~, then ↓? |
| UV-B → Iron absorbed from a meal | 0~± | UV-B → Total catechins ↑~, then ↓± |
| UV-B → Pest & disease pressure | ↓? | UV-B → Blister blight infection (Exobasidium vexans; young shoot, field) ↓?, then ↑↑ |
| LH-LONG → Bitterness | ↑~* | LH-LONG → Total catechins ↑~, then ↑; LH-LONG → EGCG ↑~, then ↑; LH-LONG → Glutathione ↓↓, then ↑~; LH-LONG → Caffeine 0, then ↑↑ |
| LH-LONG → Astringency (drying / puckering) | ↑~* | LH-LONG → Total catechins ↑~, then ↑↑; LH-LONG → EGCG ↑~, then ↑↑; LH-LONG → Free amino acids (total) ↓↓, then ↓; LH-LONG → Glutathione ↓↓, then ↑~; LH-LONG → Caffeine 0, then 0 |
| LH-LONG → Umami / brothy freshness | ↓↓? | LH-LONG → Free amino acids (total) ↓↓, then ↑↑; LH-LONG → Theanine ↓~, then ↑↑?; LH-LONG → Glutathione ↓↓, then ↑~ |
| LH-LONG → Sweetness | ↓? | LH-LONG → Theanine ↓~, then ↑? |
| LH-LONG → Floral aroma | ↑? | LH-LONG → Bound aroma precursors (glycosides) ↑~, then ↑? |
| LH-LONG → Alertness and attention (caffeine kick) | 0~± | LH-LONG → Theanine ↓~, then 0±; LH-LONG → Caffeine 0, then ↑↑ |
| LH-LONG → Calm / stress relief | ↓? | LH-LONG → EGCG ↑~, then ↓?; LH-LONG → Theanine ↓~, then ↑~; LH-LONG → Caffeine 0, then ↓~ |
| LH-LONG → Iron absorbed from a meal | 0~± | LH-LONG → Total catechins ↑~, then ↓± |
| LH-LONG → Yield | ↓ | LH-LONG → Yield ↓, then ↑↑ |
| LH-LONG → Pest & disease pressure | ↓? | LH-LONG → Free amino acids (total) ↓↓, then ↑?; LH-LONG → Leaf thickness / toughness ↑?, then ↓? |
| LH-DAYS → Bitterness | ↓~± | DAMAGE → Total polyphenols ↓~, then ↑; DAMAGE → EGCG ↓~, then ↑; DAMAGE → Theobromine ↓~, then 0± |
| LH-DAYS → Astringency (drying / puckering) | ↓~ | DAMAGE → Total polyphenols ↓~, then ↑↑; DAMAGE → EGCG ↓~, then ↑↑ |
| LH-DAYS → Floral aroma | ↑↑? | LH-SHORT → Terpene volatiles (floral / woody) ↑↑, then ↑↑; LH-SHORT → α-farnesene ↑↑, then ↑? |
| LH-DAYS → Honey / fruity note | ↑? | LH-SHORT → Diendiol I ↑↑, then ↑? |
| LH-DAYS → Grassy / fresh-green aroma | ↑ | DAMAGE → Green-leaf volatiles (grassy) ↑, then ↑↑ |
| LH-DAYS → Calm / stress relief | ↑? | DAMAGE → EGCG ↓~, then ↓? |
| LH-DAYS → Iron absorbed from a meal | ↑~ | DAMAGE → Total polyphenols ↓~, then ↓↓ |
| LH-DAYS → Pest & disease pressure | 0± | DAMAGE → Total polyphenols ↓~, then ↓?; LH-SHORT → Callose ↑~, then ↓? |
| JA → Floral aroma | ↑? | JA → α-farnesene ↑~, then ↑? |
| ABA → Yield | ↓? | ABA → Bud break / active flushing (opposite of dormancy) ↓?, then ↑ |
| DREB17 → Yield | ↓ | DREB17 → Bud break / active flushing (opposite of dormancy) ↓, then ↑ |
| SA → Pest & disease pressure | ↓~ | SA → Grey blight infection (Pestalotiopsis-like fungi; wounded mature leaves) ↓~, then ↑↑ |
| ELICIT → Floral aroma | ↑? | WOUND → α-farnesene ↑~, then ↑? |
| ELICIT → Pest & disease pressure | ↓↓? | NEROL → Callose ↑↑, then ↓?; NEROL → Lignin ↑, then ↓?; NEROL → Leafhopper pressure (population / feeding / survival) ↓↓, then ↑↑; NEROL → Anthracnose / brown blight infection (Colletotrichum; mature leaves) ↓↓, then ↑↑ |
| GROW-HORM → Yield | ↑~ | ZEATIN → Bud break / active flushing (opposite of dormancy) ↑~, then ↑; GA → Bud break / active flushing (opposite of dormancy) ↑?, then ↑ |
| AROMA → Honey / fruity note | ↑? | DIENDIOL → Hotrienol (formed in processing) ↑?, then ↑↑ |
| HEAT → Umami / brothy freshness | ↓↓? | HEAT → Theanine ↓↓, then ↑↑? |
| HEAT → Sweetness | ↓? | HEAT → Theanine ↓↓, then ↑? |
| HEAT → Green colour of the leaf | ↓ | HEAT → Chlorophyll content ↓, then ↑↑ |
| HEAT → Alertness and attention (caffeine kick) | 0± | HEAT → Theanine ↓↓, then 0± |
| HEAT → Calm / stress relief | ↓~ | HEAT → Theanine ↓↓, then ↑~ |
| HEAT → Pest & disease pressure | ↓↓~ | HEAT → Leafhopper pressure (population / feeding / survival) ↓↓, then ↑↑; HEAT → Anthracnose / brown blight infection (Colletotrichum; mature leaves) ↓↓~, then ↑↑; HEAT → Blister blight infection (Exobasidium vexans; young shoot, field) ↓↓, then ↑↑ |
| CHILL → Bitterness | 0?* | CHILL → Total catechins ↓?, then ↑; CHILL → Flavonol glycosides ↑?, then ↑ |
| CHILL → Astringency (drying / puckering) | ↓?* | CHILL → Free amino acids (total) ↑~, then ↓; CHILL → Total catechins ↓?, then ↑↑; CHILL → Flavonol glycosides ↑?, then ↑↑ |
| CHILL → Umami / brothy freshness | ↑~± | CHILL → Free amino acids (total) ↑~, then ↑↑; CHILL → Theanine ↓±, then ↑↑? |
| CHILL → Sweetness | ↑?± | CHILL → Soluble sugars in the plucked shoot ↑↑, then ↑?; CHILL → Theanine ↓±, then ↑? |
| CHILL → Floral aroma | 0± | CHILL → Terpene volatiles (floral / woody) 0±, then ↑↑ |
| CHILL → Green colour of the leaf | ↓? | CHILL → Anthocyanins ↑?, then ↓? |
| CHILL → Alertness and attention (caffeine kick) | 0± | CHILL → Theanine ↓±, then 0± |
| CHILL → Calm / stress relief | 0~± | CHILL → Theanine ↓±, then ↑~ |
| CHILL → Iron absorbed from a meal | 0?± | CHILL → Total catechins ↓?, then ↓± |
| CHILL → Pest & disease pressure | ↑? | CHILL → Free amino acids (total) ↑~, then ↑? |
| HUMID → Pest & disease pressure | ↑↑? | HUMID → Leafhopper pressure (population / feeding / survival) ↑?, then ↑↑; HUMID → Anthracnose / brown blight infection (Colletotrichum; mature leaves) ↑?, then ↑↑; HUMID → Blister blight infection (Exobasidium vexans; young shoot, field) ↑↑, then ↑↑ |
| MONSOON → Yield | ↓ | MONSOON → Yield ↓, then ↑↑ |
| ALT → Bitterness | ↓± | ALT → Total catechins ↓, then ↑; ALT → Caffeine ↓, then ↑↑; ALT → EGCG ↓±, then ↑ |
| ALT → Astringency (drying / puckering) | ↓± | ALT → Free amino acids (total) ↑±, then ↓; ALT → Total catechins ↓, then ↑↑; ALT → Caffeine ↓, then 0; ALT → EGCG ↓±, then ↑↑ |
| ALT → Umami / brothy freshness | 0?± | ALT → Free amino acids (total) ↑±, then ↑↑; ALT → Theanine ↓±, then ↑↑? |
| ALT → Sweetness | 0?± | ALT → Theanine ↓±, then ↑? |
| ALT → Floral aroma | ↑↑ | ALT → Terpene volatiles (floral / woody) ↑↑, then ↑↑ |
| ALT → Honey / fruity note | ↑↑ | ALT → Hotrienol (formed in processing) ↑↑, then ↑↑ |
| ALT → Alertness and attention (caffeine kick) | ↓± | ALT → Caffeine ↓, then ↑↑; ALT → Theanine ↓±, then 0± |
| ALT → Calm / stress relief | ↑~± | ALT → Caffeine ↓, then ↓~; ALT → EGCG ↓±, then ↓?; ALT → Theanine ↓±, then ↑~ |
| ALT → Iron absorbed from a meal | 0± | ALT → Total catechins ↓, then ↓± |
| ALT → Yield | ↓? | ALT → Shoot growth (rate / weight) ↓?, then ↑↑; ALT → Yield ↓?, then ↑↑ |
| ALT → Pest & disease pressure | ↑?± | ALT → Free amino acids (total) ↑±, then ↑?; ALT → Blister blight infection (Exobasidium vexans; young shoot, field) ↑?, then ↑↑ |
| SUN-HRS → Yield | ↑ | SUN-HRS → Yield ↑, then ↑↑ |
| SUN-HRS → Pest & disease pressure | ↓↓ | SUN-HRS → Blister blight infection (Exobasidium vexans; young shoot, field) ↓↓, then ↑↑ |
| LEAF-WET → Pest & disease pressure | ↑↑ | LEAF-WET → Blister blight infection (Exobasidium vexans; young shoot, field) ↑↑, then ↑↑ |
| WARM-LONG → Bitterness | ↓± | TEMP → Total catechins ↓, then ↑; TEMP → Caffeine ↓±, then ↑↑ |
| WARM-LONG → Astringency (drying / puckering) | ↓± | TEMP → Total catechins ↓, then ↑↑; TEMP → Caffeine ↓±, then 0 |
| WARM-LONG → Umami / brothy freshness | ↓? | TEMP → Theanine ↓?, then ↑↑? |
| WARM-LONG → Sweetness | ↓? | TEMP → Theanine ↓?, then ↑? |
| WARM-LONG → Green colour of the leaf | ↑ | SHORT-DAY (inverted) → Chlorophyll content ↓, then ↑↑ |
| WARM-LONG → Alertness and attention (caffeine kick) | 0?± | TEMP → Caffeine ↓±, then ↑↑; TEMP → Theanine ↓?, then 0± |
| WARM-LONG → Calm / stress relief | ↓?± | TEMP → Caffeine ↓±, then ↓~; TEMP → Theanine ↓?, then ↑~ |
| WARM-LONG → Iron absorbed from a meal | 0± | TEMP → Total catechins ↓, then ↓± |
| WARM-LONG → Yield | ↑↑~ | TEMP → Shoot growth (rate / weight) ↑↑, then ↑↑; TEMP → Bud break / active flushing (opposite of dormancy) ↑~, then ↑; SHORT-DAY (inverted) → Bud break / active flushing (opposite of dormancy) ↓, then ↑; SHORT-DAY (inverted) → Shoot growth (rate / weight) ↓~, then ↑↑ |
| WARM-LONG → Pest & disease pressure | ↑↑~ | TEMP → Leafhopper pressure (population / feeding / survival) ↑↑, then ↑↑; TEMP → Anthracnose / brown blight infection (Colletotrichum; mature leaves) ↑~, then ↑↑ |
| WATER → Bitterness | ↓~±* | DROUGHT (inverted) → Total catechins ↓±, then ↑; DROUGHT (inverted) → Caffeine ↓±, then ↑↑; DROUGHT (inverted) → Flavonol glycosides ↑~, then ↑; DROUGHT (inverted) → EGCG ↓±, then ↑; DROUGHT (inverted) → Total polyphenols 0±, then ↑; RAIN → Total catechins ↓↓, then ↑; RAIN → Caffeine ↓↓, then ↑↑; RAIN → Total polyphenols ↑~, then ↑ |
| WATER → Astringency (drying / puckering) | ↓~±* | DROUGHT (inverted) → Total catechins ↓±, then ↑↑; DROUGHT (inverted) → Caffeine ↓±, then 0; DROUGHT (inverted) → Flavonol glycosides ↑~, then ↑↑; DROUGHT (inverted) → EGCG ↓±, then ↑↑; DROUGHT (inverted) → Free amino acids (total) ↓~, then ↓; DROUGHT (inverted) → Total polyphenols 0±, then ↑↑; RAIN → Total catechins ↓↓, then ↑↑; RAIN → Caffeine ↓↓, then 0; RAIN → Total polyphenols ↑~, then ↑↑ |
| WATER → Umami / brothy freshness | ↑? | DROUGHT (inverted) → Theanine ↓, then ↑↑?; DROUGHT (inverted) → Free amino acids (total) ↓~, then ↑↑ |
| WATER → Sweetness | ↑? | DROUGHT (inverted) → Theanine ↓, then ↑? |
| WATER → Floral aroma | 0± | DROUGHT (inverted) → Terpene volatiles (floral / woody) ↓±, then ↑↑ |
| WATER → Grassy / fresh-green aroma | 0± | DROUGHT (inverted) → Green-leaf volatiles (grassy) ↓±, then ↑↑ |
| WATER → Green colour of the leaf | ↑~ | DROUGHT (inverted) → Chlorophyll content ↓~, then ↑↑ |
| WATER → Alertness and attention (caffeine kick) | ↓↓± | DROUGHT (inverted) → Theanine ↓, then 0±; DROUGHT (inverted) → Caffeine ↓±, then ↑↑; RAIN → Caffeine ↓↓, then ↑↑ |
| WATER → Calm / stress relief | ↑~± | DROUGHT (inverted) → Theanine ↓, then ↑~; DROUGHT (inverted) → Caffeine ↓±, then ↓~; DROUGHT (inverted) → EGCG ↓±, then ↓?; RAIN → Caffeine ↓↓, then ↓~ |
| WATER → Iron absorbed from a meal | ↓~± | DROUGHT (inverted) → Total catechins ↓±, then ↓±; DROUGHT (inverted) → Total polyphenols 0±, then ↓↓; RAIN → Total catechins ↓↓, then ↓±; RAIN → Total polyphenols ↑~, then ↓↓ |
| WATER → Yield | ↑↑? | DROUGHT (inverted) → Shoot growth (rate / weight) ↓↓, then ↑↑; DROUGHT (inverted) → Bud break / active flushing (opposite of dormancy) ↓?, then ↑; DROUGHT (inverted) → Yield ↓, then ↑↑; RAIN → Bud break / active flushing (opposite of dormancy) ↑?, then ↑; RAIN → Shoot growth (rate / weight) ↑↑, then ↑↑ |
| WATER → Pest & disease pressure | 0± | DROUGHT (inverted) → Free amino acids (total) ↓~, then ↑?; DROUGHT (inverted) → Total polyphenols 0±, then ↓?; DROUGHT (inverted) → Lignin ↑~, then ↓?; RAIN → Total polyphenols ↑~, then ↓? |
| SOIL-PH → Bitterness | 0± | SOIL-PH → Total catechins 0±, then ↑; SOIL-PH → Caffeine 0±, then ↑↑ |
| SOIL-PH → Astringency (drying / puckering) | ↓~± | SOIL-PH → Free amino acids (total) ↑~, then ↓; SOIL-PH → Total catechins 0±, then ↑↑; SOIL-PH → Caffeine 0±, then 0 |
| SOIL-PH → Umami / brothy freshness | ↑~ | SOIL-PH → Free amino acids (total) ↑~, then ↑↑ |
| SOIL-PH → Floral aroma | ↑? | SOIL-PH → Terpene volatiles (floral / woody) ↑?, then ↑↑ |
| SOIL-PH → Alertness and attention (caffeine kick) | 0± | SOIL-PH → Caffeine 0±, then ↑↑ |
| SOIL-PH → Calm / stress relief | 0~± | SOIL-PH → Caffeine 0±, then ↓~ |
| SOIL-PH → Iron absorbed from a meal | 0± | SOIL-PH → Total catechins 0±, then ↓± |
| SOIL-PH → Yield | 0± | SOIL-PH → Shoot growth (rate / weight) 0±, then ↑↑ |
| SOIL-PH → Pest & disease pressure | ↑? | SOIL-PH → Free amino acids (total) ↑~, then ↑? |
| SOIL-FERT → Bitterness | 0?* | SOIL-FERT → EGCG ↓, then ↑; SOIL-FERT → Non-galloylated catechins (C / EC / EGC) ↑, then ↑? |
| SOIL-FERT → Astringency (drying / puckering) | ↓* | SOIL-FERT → Free amino acids (total) ↑, then ↓; SOIL-FERT → EGCG ↓, then ↑↑; SOIL-FERT → Non-galloylated catechins (C / EC / EGC) ↑, then ↑ |
| SOIL-FERT → Umami / brothy freshness | ↑ | SOIL-FERT → Free amino acids (total) ↑, then ↑↑ |
| SOIL-FERT → Calm / stress relief | ↑? | SOIL-FERT → EGCG ↓, then ↓? |
| SOIL-FERT → Pest & disease pressure | ↑? | SOIL-FERT → Free amino acids (total) ↑, then ↑? |
| MONOCROP → Bitterness | ↓~ | MONOCROP → Total polyphenols ↓~, then ↑ |
| MONOCROP → Astringency (drying / puckering) | 0~* | MONOCROP → Free amino acids (total) ↓~, then ↓; MONOCROP → Total polyphenols ↓~, then ↑↑ |
| MONOCROP → Umami / brothy freshness | ↓? | MONOCROP → Free amino acids (total) ↓~, then ↑↑; MONOCROP → Theanine ↓~, then ↑↑? |
| MONOCROP → Sweetness | ↓? | MONOCROP → Theanine ↓~, then ↑? |
| MONOCROP → Alertness and attention (caffeine kick) | 0~± | MONOCROP → Theanine ↓~, then 0± |
| MONOCROP → Calm / stress relief | ↓~ | MONOCROP → Theanine ↓~, then ↑~ |
| MONOCROP → Iron absorbed from a meal | ↑~ | MONOCROP → Total polyphenols ↓~, then ↓↓ |
| MONOCROP → Yield | ↓~ | MONOCROP → Shoot growth (rate / weight) ↓~, then ↑↑ |
| MONOCROP → Pest & disease pressure | 0?* | MONOCROP → Free amino acids (total) ↓~, then ↑?; MONOCROP → Total polyphenols ↓~, then ↓? |
| ASSAMICA → Bitterness | ↑± | ASSAMICA → Total catechins ↑↑, then ↑; ASSAMICA → EGCG ↑±, then ↑; ASSAMICA → Non-galloylated catechins (C / EC / EGC) ↑±, then ↑?; ASSAMICA → Flavonol glycosides ↑↑, then ↑; ASSAMICA → Caffeine 0, then ↑↑; ASSAMICA → Theobromine ↑~, then 0± |
| ASSAMICA → Astringency (drying / puckering) | ↑↑± | ASSAMICA → Total catechins ↑↑, then ↑↑; ASSAMICA → EGCG ↑±, then ↑↑; ASSAMICA → Non-galloylated catechins (C / EC / EGC) ↑±, then ↑; ASSAMICA → Flavonol glycosides ↑↑, then ↑↑; ASSAMICA → Caffeine 0, then 0; ASSAMICA → Free amino acids (total) ↓, then ↓ |
| ASSAMICA → Umami / brothy freshness | ↓ | ASSAMICA → Theanine 0, then ↑↑?; ASSAMICA → Free amino acids (total) ↓, then ↑↑ |
| ASSAMICA → Sweetness | 0? | ASSAMICA → Theanine 0, then ↑? |
| ASSAMICA → Alertness and attention (caffeine kick) | 0± | ASSAMICA → Caffeine 0, then ↑↑; ASSAMICA → Theanine 0, then 0± |
| ASSAMICA → Calm / stress relief | 0?± | ASSAMICA → EGCG ↑±, then ↓?; ASSAMICA → Caffeine 0, then ↓~; ASSAMICA → Theanine 0, then ↑~ |
| ASSAMICA → Iron absorbed from a meal | 0± | ASSAMICA → Total catechins ↑↑, then ↓± |
| ASSAMICA → Pest & disease pressure | ↓? | ASSAMICA → Free amino acids (total) ↓, then ↑? |
| ALBINO → Bitterness | ↓~±* | ALBINO → Total catechins ↓↓, then ↑; ALBINO → EGCG ↓↓, then ↑; ALBINO → Total polyphenols ↓↓, then ↑; ALBINO → Caffeine ↓±, then ↑↑; ALBINO → Theobromine ↓↓, then 0±; ALBINO → Flavonol glycosides ↑↑~, then ↑ |
| ALBINO → Astringency (drying / puckering) | ↓~±* | ALBINO → Free amino acids (total) ↑↑, then ↓; ALBINO → Total catechins ↓↓, then ↑↑; ALBINO → EGCG ↓↓, then ↑↑; ALBINO → Total polyphenols ↓↓, then ↑↑; ALBINO → Caffeine ↓±, then 0; ALBINO → Flavonol glycosides ↑↑~, then ↑↑ |
| ALBINO → Umami / brothy freshness | ↑↑? | ALBINO → Theanine ↑↑, then ↑↑?; ALBINO → Free amino acids (total) ↑↑, then ↑↑ |
| ALBINO → Sweetness | ↑? | ALBINO → Theanine ↑↑, then ↑? |
| ALBINO → Green colour of the leaf | ↓↓ | ALBINO → Chlorophyll content ↓↓, then ↑↑ |
| ALBINO → Alertness and attention (caffeine kick) | 0± | ALBINO → Theanine ↑↑, then 0±; ALBINO → Caffeine ↓±, then ↑↑ |
| ALBINO → Calm / stress relief | ↑?± | ALBINO → Theanine ↑↑, then ↑~; ALBINO → EGCG ↓↓, then ↓?; ALBINO → Caffeine ↓±, then ↓~ |
| ALBINO → Iron absorbed from a meal | ↑↑± | ALBINO → Total catechins ↓↓, then ↓±; ALBINO → Total polyphenols ↓↓, then ↓↓ |
| ALBINO → Pest & disease pressure | ↑? | ALBINO → Free amino acids (total) ↑↑, then ↑?; ALBINO → Total polyphenols ↓↓, then ↓? |
| PURPLE → Green colour of the leaf | ↓? | PURPLE → Anthocyanins ↑↑, then ↓? |
| NO-CAF → Bitterness | ↓↓± | NO-CAF → Caffeine ↓↓, then ↑↑; NO-CAF → Theobromine ↑↑, then 0± |
| NO-CAF → Astringency (drying / puckering) | 0 | NO-CAF → Caffeine ↓↓, then 0 |
| NO-CAF → Alertness and attention (caffeine kick) | ↓↓ | NO-CAF → Caffeine ↓↓, then ↑↑ |
| NO-CAF → Calm / stress relief | ↑~ | NO-CAF → Caffeine ↓↓, then ↓~ |
| N-FERT → Bitterness | 0~±* | N-FERT → Total polyphenols 0±, then ↑; N-FERT → Total catechins ↓~, then ↑; N-FERT → Caffeine ↑, then ↑↑ |
| N-FERT → Astringency (drying / puckering) | ↓~± | N-FERT → Total polyphenols 0±, then ↑↑; N-FERT → Free amino acids (total) ↑, then ↓; N-FERT → Total catechins ↓~, then ↑↑; N-FERT → Caffeine ↑, then 0 |
| N-FERT → Umami / brothy freshness | ↑? | N-FERT → Theanine ↑, then ↑↑?; N-FERT → Free amino acids (total) ↑, then ↑↑ |
| N-FERT → Sweetness | ↑? | N-FERT → Theanine ↑, then ↑? |
| N-FERT → Green colour of the leaf | ↑~ | N-FERT → Chlorophyll content ↑~, then ↑↑ |
| N-FERT → Alertness and attention (caffeine kick) | ↑± | N-FERT → Theanine ↑, then 0±; N-FERT → Caffeine ↑, then ↑↑ |
| N-FERT → Calm / stress relief | 0~* | N-FERT → Theanine ↑, then ↑~; N-FERT → Caffeine ↑, then ↓~ |
| N-FERT → Iron absorbed from a meal | 0~± | N-FERT → Total polyphenols 0±, then ↓↓; N-FERT → Total catechins ↓~, then ↓± |
| N-FERT → Yield | ↑ | N-FERT → Yield ↑, then ↑↑ |
| N-FERT → Pest & disease pressure | ↑?± | N-FERT → Leafhopper pressure (population / feeding / survival) ↑?, then ↑↑; N-FERT → Total polyphenols 0±, then ↓?; N-FERT → Free amino acids (total) ↑, then ↑? |
| PLK-INT → Bitterness | ↓ | PLK-INT → Caffeine ↓, then ↑↑ |
| PLK-INT → Astringency (drying / puckering) | 0 | PLK-INT → Caffeine ↓, then 0 |
| PLK-INT → Alertness and attention (caffeine kick) | ↓ | PLK-INT → Caffeine ↓, then ↑↑ |
| PLK-INT → Calm / stress relief | ↑~ | PLK-INT → Caffeine ↓, then ↓~ |
| PLK-INT → Yield | 0* | PLK-INT → Shoot growth (rate / weight) ↑↑, then ↑↑; PLK-INT → Yield ↓↓, then ↑↑ |
| PLK-INT → Pest & disease pressure | ↓? | PLK-INT → Leaf thickness / toughness ↑↑, then ↓? |
| INTERCROP → Bitterness | ↑ | INTERCROP → Total catechins ↑↑, then ↑ |
| INTERCROP → Astringency (drying / puckering) | ↑* | INTERCROP → Free amino acids (total) ↑↑, then ↓; INTERCROP → Total catechins ↑↑, then ↑↑ |
| INTERCROP → Umami / brothy freshness | ↑↑ | INTERCROP → Free amino acids (total) ↑↑, then ↑↑ |
| INTERCROP → Iron absorbed from a meal | 0± | INTERCROP → Total catechins ↑↑, then ↓± |
| INTERCROP → Pest & disease pressure | ↑?* | INTERCROP → Free amino acids (total) ↑↑, then ↑?; INTERCROP → Leafhopper pressure (population / feeding / survival) ↓?, then ↑↑; INTERCROP → Blister blight infection (Exobasidium vexans; young shoot, field) ↑?, then ↑↑ |
| LEGUME → Bitterness | ↓ | LEGUME → Total polyphenols ↓, then ↑; LEGUME → Caffeine ↓, then ↑↑ |
| LEGUME → Astringency (drying / puckering) | ↓ | LEGUME → Free amino acids (total) ↑, then ↓; LEGUME → Total polyphenols ↓, then ↑↑; LEGUME → Caffeine ↓, then 0 |
| LEGUME → Umami / brothy freshness | ↑ | LEGUME → Free amino acids (total) ↑, then ↑↑ |
| LEGUME → Alertness and attention (caffeine kick) | ↓ | LEGUME → Caffeine ↓, then ↑↑ |
| LEGUME → Calm / stress relief | ↑~ | LEGUME → Caffeine ↓, then ↓~ |
| LEGUME → Iron absorbed from a meal | ↑ | LEGUME → Total polyphenols ↓, then ↓↓ |
| LEGUME → Pest & disease pressure | ↑? | LEGUME → Free amino acids (total) ↑, then ↑?; LEGUME → Total polyphenols ↓, then ↓? |
| ORG-FERT → Bitterness | ↓~ | ORG-FERT → Caffeine ↓~, then ↑↑ |
| ORG-FERT → Astringency (drying / puckering) | ↓~ | ORG-FERT → Free amino acids (total) ↑~, then ↓; ORG-FERT → Caffeine ↓~, then 0 |
| ORG-FERT → Umami / brothy freshness | ↑~ | ORG-FERT → Free amino acids (total) ↑~, then ↑↑ |
| ORG-FERT → Alertness and attention (caffeine kick) | ↓~ | ORG-FERT → Caffeine ↓~, then ↑↑ |
| ORG-FERT → Calm / stress relief | ↑~ | ORG-FERT → Caffeine ↓~, then ↓~ |
| ORG-FERT → Pest & disease pressure | ↑? | ORG-FERT → Free amino acids (total) ↑~, then ↑? |
| REMOVAL → Bitterness | ↑? | PRUNE → Total catechins ↑?, then ↑; PRUNE → Caffeine ↑?, then ↑↑; PRUNE → EGCG ↑, then ↑; PRUNE → Flavonol glycosides ↑~, then ↑ |
| REMOVAL → Astringency (drying / puckering) | ↑? | PRUNE → Total catechins ↑?, then ↑↑; PRUNE → Caffeine ↑?, then 0; PRUNE → Free amino acids (total) ↓↓, then ↓; PRUNE → EGCG ↑, then ↑↑; PRUNE → Flavonol glycosides ↑~, then ↑↑ |
| REMOVAL → Umami / brothy freshness | ↓↓? | PRUNE → Free amino acids (total) ↓↓, then ↑↑; PRUNE → Theanine ↓~, then ↑↑? |
| REMOVAL → Sweetness | ↓? | PRUNE → Theanine ↓~, then ↑? |
| REMOVAL → Alertness and attention (caffeine kick) | ↑?± | PRUNE → Caffeine ↑?, then ↑↑; PRUNE → Theanine ↓~, then 0± |
| REMOVAL → Calm / stress relief | ↓? | PRUNE → Caffeine ↑?, then ↓~; PRUNE → Theanine ↓~, then ↑~; PRUNE → EGCG ↑, then ↓? |
| REMOVAL → Iron absorbed from a meal | 0?± | PRUNE → Total catechins ↑?, then ↓± |
| REMOVAL → Yield | ↑? | PLUCK → Bud break / active flushing (opposite of dormancy) ↑?, then ↑; PRUNE → Yield ↑?, then ↑↑; PRUNE → Bud break / active flushing (opposite of dormancy) ↑~, then ↑ |
| REMOVAL → Pest & disease pressure | ↓?* | PRUNE → Leafhopper pressure (population / feeding / survival) ↓?, then ↑↑; PRUNE → Blister blight infection (Exobasidium vexans; young shoot, field) ↑?, then ↑↑; PRUNE → Free amino acids (total) ↓↓, then ↑?; PLUCK → Blister blight infection (Exobasidium vexans; young shoot, field) ↓?, then ↑↑ |
| SUMMER → Bitterness | ↑~± | SUMMER → Total catechins ↑, then ↑; SUMMER → EGCG ↑↑, then ↑; SUMMER → Total polyphenols ↑~, then ↑; SUMMER → Caffeine 0±, then ↑↑ |
| SUMMER → Astringency (drying / puckering) | ↑↑~± | SUMMER → Free amino acids (total) ↓, then ↓; SUMMER → Total catechins ↑, then ↑↑; SUMMER → EGCG ↑↑, then ↑↑; SUMMER → Total polyphenols ↑~, then ↑↑; SUMMER → Caffeine 0±, then 0 |
| SUMMER → Umami / brothy freshness | ↓↓? | SUMMER → Theanine ↓↓, then ↑↑?; SUMMER → Free amino acids (total) ↓, then ↑↑ |
| SUMMER → Sweetness | ↓? | SUMMER → Theanine ↓↓, then ↑? |
| SUMMER → Floral aroma | ↓~ | SUMMER → Terpene volatiles (floral / woody) ↓~, then ↑↑ |
| SUMMER → Alertness and attention (caffeine kick) | 0± | SUMMER → Theanine ↓↓, then 0±; SUMMER → Caffeine 0±, then ↑↑ |
| SUMMER → Calm / stress relief | ↓?± | SUMMER → Theanine ↓↓, then ↑~; SUMMER → EGCG ↑↑, then ↓?; SUMMER → Caffeine 0±, then ↓~ |
| SUMMER → Iron absorbed from a meal | ↓~± | SUMMER → Total catechins ↑, then ↓±; SUMMER → Total polyphenols ↑~, then ↓↓ |
| SUMMER → Pest & disease pressure | ↓? | SUMMER → Free amino acids (total) ↓, then ↑?; SUMMER → Total polyphenols ↑~, then ↓? |
| AUTUMN → Bitterness | 0± | AUTUMN → Caffeine ↑±, then ↑↑; AUTUMN → Total polyphenols ↑±, then ↑ |
| AUTUMN → Astringency (drying / puckering) | ↑± | AUTUMN → Free amino acids (total) ↓, then ↓; AUTUMN → Caffeine ↑±, then 0; AUTUMN → Total polyphenols ↑±, then ↑↑ |
| AUTUMN → Umami / brothy freshness | ↓± | AUTUMN → Theanine ↓±, then ↑↑?; AUTUMN → Free amino acids (total) ↓, then ↑↑ |
| AUTUMN → Sweetness | ↓?± | AUTUMN → Theanine ↓±, then ↑?; AUTUMN → Soluble sugars in the plucked shoot ↓, then ↑? |
| AUTUMN → Floral aroma | ↓± | AUTUMN → Terpene volatiles (floral / woody) ↓, then ↑↑; AUTUMN → Total volatiles (overall aroma load) 0±, then ↑? |
| AUTUMN → Honey / fruity note | 0± | AUTUMN → Hotrienol (formed in processing) 0±, then ↑↑ |
| AUTUMN → Grassy / fresh-green aroma | 0?± | AUTUMN → Total volatiles (overall aroma load) 0±, then ↑? |
| AUTUMN → Alertness and attention (caffeine kick) | 0± | AUTUMN → Theanine ↓±, then 0±; AUTUMN → Caffeine ↑±, then ↑↑ |
| AUTUMN → Calm / stress relief | 0~± | AUTUMN → Theanine ↓±, then ↑~; AUTUMN → Caffeine ↑±, then ↓~ |
| AUTUMN → Iron absorbed from a meal | 0± | AUTUMN → Total polyphenols ↑±, then ↓↓ |
| AUTUMN → Pest & disease pressure | ↓?± | AUTUMN → Free amino acids (total) ↓, then ↑?; AUTUMN → Total polyphenols ↑±, then ↓? |
| LATE-SPR → Bitterness | ↑ | LATE-SPR → EGCG ↑↑, then ↑; LATE-SPR → Caffeine ↑, then ↑↑ |
| LATE-SPR → Astringency (drying / puckering) | ↑↑ | LATE-SPR → Free amino acids (total) ↓, then ↓; LATE-SPR → EGCG ↑↑, then ↑↑; LATE-SPR → Caffeine ↑, then 0 |
| LATE-SPR → Umami / brothy freshness | ↓? | LATE-SPR → Free amino acids (total) ↓, then ↑↑; LATE-SPR → Theanine ↓~, then ↑↑? |
| LATE-SPR → Sweetness | ↓? | LATE-SPR → Theanine ↓~, then ↑? |
| LATE-SPR → Alertness and attention (caffeine kick) | ↑± | LATE-SPR → Caffeine ↑, then ↑↑; LATE-SPR → Theanine ↓~, then 0± |
| LATE-SPR → Calm / stress relief | ↓? | LATE-SPR → EGCG ↑↑, then ↓?; LATE-SPR → Caffeine ↑, then ↓~; LATE-SPR → Theanine ↓~, then ↑~ |
| LATE-SPR → Pest & disease pressure | ↓? | LATE-SPR → Free amino acids (total) ↓, then ↑? |
| COARSE → Bitterness | ↓↓ | COARSE → Caffeine ↓↓, then ↑↑; COARSE → Total polyphenols ↓, then ↑ |
| COARSE → Astringency (drying / puckering) | 0* | COARSE → Caffeine ↓↓, then 0; COARSE → Free amino acids (total) ↓, then ↓; COARSE → Total polyphenols ↓, then ↑↑ |
| COARSE → Umami / brothy freshness | ↓ | COARSE → Free amino acids (total) ↓, then ↑↑ |
| COARSE → Floral aroma | ↓ | COARSE → Terpene volatiles (floral / woody) ↓, then ↑↑ |
| COARSE → Grassy / fresh-green aroma | ↑ | COARSE → Green-leaf volatiles (grassy) ↑, then ↑↑ |
| COARSE → Alertness and attention (caffeine kick) | ↓↓ | COARSE → Caffeine ↓↓, then ↑↑ |
| COARSE → Calm / stress relief | ↑~ | COARSE → Caffeine ↓↓, then ↓~ |
| COARSE → Iron absorbed from a meal | ↑ | COARSE → Total polyphenols ↓, then ↓↓ |
| COARSE → Pest & disease pressure | ↓?* | COARSE → Leaf thickness / toughness ↑↑, then ↓?; COARSE → Free amino acids (total) ↓, then ↑?; COARSE → Total polyphenols ↓, then ↓? |
| STEMS → Bitterness | ↓ | STEMS → Caffeine ↓, then ↑↑ |
| STEMS → Astringency (drying / puckering) | ↓ | STEMS → Free amino acids (total) ↑↑, then ↓; STEMS → Caffeine ↓, then 0 |
| STEMS → Umami / brothy freshness | ↑↑? | STEMS → Theanine ↑↑, then ↑↑?; STEMS → Free amino acids (total) ↑↑, then ↑↑ |
| STEMS → Sweetness | ↑? | STEMS → Theanine ↑↑, then ↑? |
| STEMS → Alertness and attention (caffeine kick) | ↓± | STEMS → Theanine ↑↑, then 0±; STEMS → Caffeine ↓, then ↑↑ |
| STEMS → Calm / stress relief | ↑~ | STEMS → Theanine ↑↑, then ↑~; STEMS → Caffeine ↓, then ↓~ |
| STEMS → Pest & disease pressure | ↑? | STEMS → Free amino acids (total) ↑↑, then ↑? |
| MACHINE → Bitterness | ↓ | MACHINE → Total catechins ↓↓, then ↑; MACHINE → Flavonol glycosides ↓↓, then ↑ |
| MACHINE → Astringency (drying / puckering) | ↓↓ | MACHINE → Total catechins ↓↓, then ↑↑; MACHINE → Flavonol glycosides ↓↓, then ↑↑ |
| MACHINE → Umami / brothy freshness | ↓? | MACHINE → Theanine ↓~, then ↑↑? |
| MACHINE → Sweetness | ↓? | MACHINE → Theanine ↓~, then ↑? |
| MACHINE → Alertness and attention (caffeine kick) | 0~± | MACHINE → Theanine ↓~, then 0± |
| MACHINE → Calm / stress relief | ↓~ | MACHINE → Theanine ↓~, then ↑~ |
| MACHINE → Iron absorbed from a meal | 0± | MACHINE → Total catechins ↓↓, then ↓± |
| MACHINE → Yield | ↓↓ | MACHINE → Yield ↓↓, then ↑↑ |
| WITHER → Bitterness | ↓~* | WITHER → Total catechins ↓, then ↑; WITHER → Caffeine ↑, then ↑↑; WITHER → Flavonol glycosides ↓~, then ↑ |
| WITHER → Astringency (drying / puckering) | ↓~ | WITHER → Free amino acids (total) ↑, then ↓; WITHER → Total catechins ↓, then ↑↑; WITHER → Caffeine ↑, then 0; WITHER → Flavonol glycosides ↓~, then ↑↑ |
| WITHER → Umami / brothy freshness | ↑± | WITHER → Free amino acids (total) ↑, then ↑↑; WITHER → Theanine ↓±, then ↑↑? |
| WITHER → Sweetness | 0?± | WITHER → Theanine ↓±, then ↑? |
| WITHER → Floral aroma | 0± | WITHER → Terpene volatiles (floral / woody) ↑±, then ↑↑ |
| WITHER → Alertness and attention (caffeine kick) | ↑± | WITHER → Theanine ↓±, then 0±; WITHER → Caffeine ↑, then ↑↑ |
| WITHER → Calm / stress relief | ↓~± | WITHER → Theanine ↓±, then ↑~; WITHER → Caffeine ↑, then ↓~ |
| WITHER → Iron absorbed from a meal | 0± | WITHER → Total catechins ↓, then ↓± |
| SUN-WITHER → Floral aroma | ↑ | SUN-WITHER → Terpene volatiles (floral / woody) ↑, then ↑↑ |
| OXID → Bitterness | ↓ | OXID → Total polyphenols ↓↓, then ↑; OXID → Total catechins ↓↓, then ↑; OXID → Flavonol glycosides ↓, then ↑; OXID → EGCG ↓↓, then ↑ |
| OXID → Astringency (drying / puckering) | ↓↓?± | OXID → Total polyphenols ↓↓, then ↑↑; OXID → Total catechins ↓↓, then ↑↑; OXID → Flavonol glycosides ↓, then ↑↑; OXID → Theaflavins (orange, 'bright' black-tea pigment) 0±, then ↑?; OXID → Theabrownins (dark brown polymers) ↑↑~, then ↓?; OXID → Free amino acids (total) 0, then ↓; OXID → EGCG ↓↓, then ↑↑ |
| OXID → Umami / brothy freshness | 0 | OXID → Free amino acids (total) 0, then ↑↑ |
| OXID → Brightness of a black-tea liquor | ↓↓~± | OXID → Theaflavins (orange, 'bright' black-tea pigment) 0±, then ↑↑; OXID → Thearubigins (red-brown black-tea pigment) ↑↑~, then ↓~; OXID → Theabrownins (dark brown polymers) ↑↑~, then ↓↓ |
| OXID → Calm / stress relief | ↑? | OXID → EGCG ↓↓, then ↓? |
| OXID → Iron absorbed from a meal | 0~±* | OXID → Total polyphenols ↓↓, then ↓↓; OXID → Total catechins ↓↓, then ↓±; OXID → Thearubigins (red-brown black-tea pigment) ↑↑~, then ↓↓~ |
| FERM-TEMP → Bitterness | ↓ | FERM-TEMP → Total polyphenols ↓, then ↑; FERM-TEMP → Total catechins ↓↓, then ↑ |
| FERM-TEMP → Astringency (drying / puckering) | ↓↓?± | FERM-TEMP → Theaflavins (orange, 'bright' black-tea pigment) ↓↓, then ↑?; FERM-TEMP → Theabrownins (dark brown polymers) 0±, then ↓?; FERM-TEMP → Total polyphenols ↓, then ↑↑; FERM-TEMP → Total catechins ↓↓, then ↑↑ |
| FERM-TEMP → Brightness of a black-tea liquor | ↓~±* | FERM-TEMP → Theaflavins (orange, 'bright' black-tea pigment) ↓↓, then ↑↑; FERM-TEMP → Thearubigins (red-brown black-tea pigment) ↓, then ↓~; FERM-TEMP → Theabrownins (dark brown polymers) 0±, then ↓↓ |
| FERM-TEMP → Iron absorbed from a meal | ↑~± | FERM-TEMP → Thearubigins (red-brown black-tea pigment) ↓, then ↓↓~; FERM-TEMP → Total polyphenols ↓, then ↓↓; FERM-TEMP → Total catechins ↓↓, then ↓± |
| DRYING → Astringency (drying / puckering) | ↑ | DRYING → Free amino acids (total) ↓↓, then ↓ |
| DRYING → Umami / brothy freshness | ↓↓? | DRYING → Theanine ↓↓, then ↑↑?; DRYING → Free amino acids (total) ↓↓, then ↑↑ |
| DRYING → Sweetness | ↓? | DRYING → Theanine ↓↓, then ↑? |
| DRYING → Alertness and attention (caffeine kick) | 0± | DRYING → Theanine ↓↓, then 0± |
| DRYING → Calm / stress relief | ↓~ | DRYING → Theanine ↓↓, then ↑~ |
| FIX → Bitterness | 0 | FIX → EGCG 0, then ↑ |
| FIX → Astringency (drying / puckering) | ↓ | FIX → Free amino acids (total) ↑, then ↓; FIX → EGCG 0, then ↑↑ |
| FIX → Umami / brothy freshness | ↑ | FIX → Free amino acids (total) ↑, then ↑↑ |
| FIX → Floral aroma | ↓↓? | FIX → Total volatiles (overall aroma load) ↓↓, then ↑?; FIX → Terpene volatiles (floral / woody) ↓↓, then ↑↑ |
| FIX → Grassy / fresh-green aroma | ↓? | FIX → Total volatiles (overall aroma load) ↓↓, then ↑? |
| FIX → Calm / stress relief | 0? | FIX → EGCG 0, then ↓? |
| TOSS → Bitterness | ↓? | TOSS → EGCG ↓, then ↑; TOSS → Non-galloylated catechins (C / EC / EGC) ↓, then ↑?; TOSS → Caffeine 0, then ↑↑ |
| TOSS → Astringency (drying / puckering) | ↓?* | TOSS → EGCG ↓, then ↑↑; TOSS → Non-galloylated catechins (C / EC / EGC) ↓, then ↑; TOSS → Theaflavins (orange, 'bright' black-tea pigment) ↑~, then ↑?; TOSS → Free amino acids (total) ↑~, then ↓; TOSS → Caffeine 0, then 0 |
| TOSS → Umami / brothy freshness | ↑~ | TOSS → Free amino acids (total) ↑~, then ↑↑ |
| TOSS → Floral aroma | ↑? | TOSS → Terpene volatiles (floral / woody) ↑~, then ↑↑; TOSS → α-farnesene ↑~, then ↑? |
| TOSS → Brightness of a black-tea liquor | ↑~ | TOSS → Theaflavins (orange, 'bright' black-tea pigment) ↑~, then ↑↑ |
| TOSS → Alertness and attention (caffeine kick) | 0 | TOSS → Caffeine 0, then ↑↑ |
| TOSS → Calm / stress relief | ↑? | TOSS → EGCG ↓, then ↓?; TOSS → Caffeine 0, then ↓~ |
| YELLOW → Bitterness | ↓~ | YELLOW → Total catechins ↓~, then ↑; YELLOW → Flavonol glycosides ↓~, then ↑; YELLOW → Caffeine ↓~, then ↑↑ |
| YELLOW → Astringency (drying / puckering) | ↓~ | YELLOW → Total catechins ↓~, then ↑↑; YELLOW → Flavonol glycosides ↓~, then ↑↑; YELLOW → Caffeine ↓~, then 0 |
| YELLOW → Green colour of the leaf | ↓~ | YELLOW → Chlorophyll content ↓~, then ↑↑ |
| YELLOW → Alertness and attention (caffeine kick) | ↓~ | YELLOW → Caffeine ↓~, then ↑↑ |
| YELLOW → Calm / stress relief | ↑~ | YELLOW → Caffeine ↓~, then ↓~ |
| YELLOW → Iron absorbed from a meal | 0~± | YELLOW → Total catechins ↓~, then ↓± |
| ROAST → Bitterness | ↓ | ROAST → Total catechins ↓, then ↑; ROAST → Caffeine 0, then ↑↑ |
| ROAST → Astringency (drying / puckering) | ↓?* | ROAST → Free amino acids (total) ↓↓, then ↓; ROAST → Theaflavins (orange, 'bright' black-tea pigment) ↓, then ↑?; ROAST → Total catechins ↓, then ↑↑; ROAST → Caffeine 0, then 0 |
| ROAST → Umami / brothy freshness | ↓↓? | ROAST → Theanine ↓↓, then ↑↑?; ROAST → Free amino acids (total) ↓↓, then ↑↑ |
| ROAST → Sweetness | ↓? | ROAST → Theanine ↓↓, then ↑? |
| ROAST → Floral aroma | ↓? | ROAST → Terpene volatiles (floral / woody) ↓~, then ↑↑; ROAST → α-farnesene ↓↓~, then ↑? |
| ROAST → Green-yellow infusion (not brown) | ↓ | ROAST → Browning / darkening of the infusion ↑, then ↓↓ |
| ROAST → Brightness of a black-tea liquor | ↓ | ROAST → Theaflavins (orange, 'bright' black-tea pigment) ↓, then ↑↑ |
| ROAST → Alertness and attention (caffeine kick) | 0± | ROAST → Theanine ↓↓, then 0±; ROAST → Caffeine 0, then ↑↑ |
| ROAST → Calm / stress relief | ↓~ | ROAST → Theanine ↓↓, then ↑~; ROAST → Caffeine 0, then ↓~ |
| ROAST → Iron absorbed from a meal | 0± | ROAST → Total catechins ↓, then ↓± |
| PILE-FERM → Bitterness | ↓± | PILE-FERM → Total polyphenols ↓↓, then ↑; PILE-FERM → EGCG ↓↓, then ↑; PILE-FERM → Total catechins ↓↓, then ↑; PILE-FERM → Caffeine 0±, then ↑↑; PILE-FERM → Flavonol glycosides ↓, then ↑ |
| PILE-FERM → Astringency (drying / puckering) | ↓?±* | PILE-FERM → Total polyphenols ↓↓, then ↑↑; PILE-FERM → EGCG ↓↓, then ↑↑; PILE-FERM → Total catechins ↓↓, then ↑↑; PILE-FERM → Free amino acids (total) ↓↓, then ↓; PILE-FERM → Caffeine 0±, then 0; PILE-FERM → Theabrownins (dark brown polymers) ↑↑, then ↓?; PILE-FERM → Theaflavins (orange, 'bright' black-tea pigment) 0±, then ↑?; PILE-FERM → Flavonol glycosides ↓, then ↑↑ |
| PILE-FERM → Umami / brothy freshness | ↓↓ | PILE-FERM → Free amino acids (total) ↓↓, then ↑↑ |
| PILE-FERM → Sweetness | 0?± | PILE-FERM → Soluble sugars in the plucked shoot 0±, then ↑? |
| PILE-FERM → Aged / woody / stale aroma | ↑↑ | PILE-FERM → Aged / woody / stale aroma (methoxybenzenes, cedrol, linalool oxides) ↑↑, then ↑↑ |
| PILE-FERM → Green-yellow infusion (not brown) | ↓↓ | PILE-FERM → Browning / darkening of the infusion ↑↑, then ↓↓ |
| PILE-FERM → Brightness of a black-tea liquor | ↓↓± | PILE-FERM → Theabrownins (dark brown polymers) ↑↑, then ↓↓; PILE-FERM → Thearubigins (red-brown black-tea pigment) 0±, then ↓~; PILE-FERM → Theaflavins (orange, 'bright' black-tea pigment) 0±, then ↑↑ |
| PILE-FERM → Alertness and attention (caffeine kick) | 0± | PILE-FERM → Caffeine 0±, then ↑↑ |
| PILE-FERM → Calm / stress relief | ↑?± | PILE-FERM → EGCG ↓↓, then ↓?; PILE-FERM → Caffeine 0±, then ↓~ |
| PILE-FERM → Iron absorbed from a meal | ↑↑± | PILE-FERM → Total polyphenols ↓↓, then ↓↓; PILE-FERM → Total catechins ↓↓, then ↓±; PILE-FERM → Thearubigins (red-brown black-tea pigment) 0±, then ↓↓~ |
| FLOWERING → Bitterness | ↓ | FLOWERING → EGCG ↓↓, then ↑; FLOWERING → Total polyphenols ↓, then ↑; FLOWERING → Caffeine 0, then ↑↑ |
| FLOWERING → Astringency (drying / puckering) | ↓* | FLOWERING → EGCG ↓↓, then ↑↑; FLOWERING → Free amino acids (total) ↓↓, then ↓; FLOWERING → Total polyphenols ↓, then ↑↑; FLOWERING → Caffeine 0, then 0 |
| FLOWERING → Umami / brothy freshness | ↓↓? | FLOWERING → Theanine ↓↓, then ↑↑?; FLOWERING → Free amino acids (total) ↓↓, then ↑↑ |
| FLOWERING → Sweetness | ↓? | FLOWERING → Theanine ↓↓, then ↑? |
| FLOWERING → Alertness and attention (caffeine kick) | 0± | FLOWERING → Theanine ↓↓, then 0±; FLOWERING → Caffeine 0, then ↑↑ |
| FLOWERING → Calm / stress relief | 0?* | FLOWERING → EGCG ↓↓, then ↓?; FLOWERING → Theanine ↓↓, then ↑~; FLOWERING → Caffeine 0, then ↓~ |
| FLOWERING → Iron absorbed from a meal | ↑ | FLOWERING → Total polyphenols ↓, then ↓↓ |
| AGE-RAW → Bitterness | ↓~ | AGE-RAW → Total polyphenols ↓~, then ↑; AGE-RAW → EGCG ↓~, then ↑; AGE-RAW → Caffeine 0, then ↑↑ |
| AGE-RAW → Astringency (drying / puckering) | ↓?* | AGE-RAW → Free amino acids (total) ↓↓, then ↓; AGE-RAW → Total polyphenols ↓~, then ↑↑; AGE-RAW → EGCG ↓~, then ↑↑; AGE-RAW → Caffeine 0, then 0; AGE-RAW → Theabrownins (dark brown polymers) ↑~, then ↓? |
| AGE-RAW → Umami / brothy freshness | ↓↓ | AGE-RAW → Free amino acids (total) ↓↓, then ↑↑ |
| AGE-RAW → Floral aroma | ↓↓ | AGE-RAW → Terpene volatiles (floral / woody) ↓↓, then ↑↑ |
| AGE-RAW → Aged / woody / stale aroma | ↑↑ | AGE-RAW → Aged / woody / stale aroma (methoxybenzenes, cedrol, linalool oxides) ↑↑, then ↑↑ |
| AGE-RAW → Green-yellow infusion (not brown) | ↓↓~ | AGE-RAW → Browning / darkening of the infusion ↑↑~, then ↓↓ |
| AGE-RAW → Brightness of a black-tea liquor | ↓~ | AGE-RAW → Theabrownins (dark brown polymers) ↑~, then ↓↓; AGE-RAW → Thearubigins (red-brown black-tea pigment) ↑~, then ↓~ |
| AGE-RAW → Alertness and attention (caffeine kick) | 0 | AGE-RAW → Caffeine 0, then ↑↑ |
| AGE-RAW → Calm / stress relief | ↑? | AGE-RAW → EGCG ↓~, then ↓?; AGE-RAW → Caffeine 0, then ↓~ |
| AGE-RAW → Iron absorbed from a meal | 0~* | AGE-RAW → Total polyphenols ↓~, then ↓↓; AGE-RAW → Thearubigins (red-brown black-tea pigment) ↑~, then ↓↓~ |
| AGE-RIPE → Bitterness | ↓ | AGE-RIPE → Total polyphenols ↓↓, then ↑; AGE-RIPE → EGCG ↓↓, then ↑; AGE-RIPE → Caffeine ↓, then ↑↑ |
| AGE-RIPE → Astringency (drying / puckering) | ↓* | AGE-RIPE → Total polyphenols ↓↓, then ↑↑; AGE-RIPE → EGCG ↓↓, then ↑↑; AGE-RIPE → Free amino acids (total) ↓, then ↓; AGE-RIPE → Caffeine ↓, then 0; AGE-RIPE → Theabrownins (dark brown polymers) 0, then ↓? |
| AGE-RIPE → Umami / brothy freshness | ↓ | AGE-RIPE → Free amino acids (total) ↓, then ↑↑ |
| AGE-RIPE → Aged / woody / stale aroma | ↑ | AGE-RIPE → Aged / woody / stale aroma (methoxybenzenes, cedrol, linalool oxides) ↑, then ↑↑ |
| AGE-RIPE → Brightness of a black-tea liquor | ↓~ | AGE-RIPE → Thearubigins (red-brown black-tea pigment) ↑↑, then ↓~; AGE-RIPE → Theabrownins (dark brown polymers) 0, then ↓↓ |
| AGE-RIPE → Alertness and attention (caffeine kick) | ↓ | AGE-RIPE → Caffeine ↓, then ↑↑ |
| AGE-RIPE → Calm / stress relief | ↑? | AGE-RIPE → EGCG ↓↓, then ↓?; AGE-RIPE → Caffeine ↓, then ↓~ |
| AGE-RIPE → Iron absorbed from a meal | 0~* | AGE-RIPE → Total polyphenols ↓↓, then ↓↓; AGE-RIPE → Thearubigins (red-brown black-tea pigment) ↑↑, then ↓↓~ |
| SHELF → Bitterness | ↓~ | SHELF → Total catechins ↓~, then ↑ |
| SHELF → Astringency (drying / puckering) | ↓~ | SHELF → Total catechins ↓~, then ↑↑ |
| SHELF → Iron absorbed from a meal | 0~± | SHELF → Total catechins ↓~, then ↓± |
| STORE-T → Bitterness | ↓~ | STORE-T → Total catechins ↓~, then ↑ |
| STORE-T → Astringency (drying / puckering) | ↓~ | STORE-T → Total catechins ↓~, then ↑↑ |
| STORE-T → Green colour of the leaf | ↓~ | STORE-T → Chlorophyll content ↓~, then ↑↑ |
| STORE-T → Iron absorbed from a meal | 0~± | STORE-T → Total catechins ↓~, then ↓± |
| ALK-W → Bitterness | ↓?± | ALK-W → Total catechins ↓↓, then ↑; ALK-W → EGCG ↓↓, then ↑; ALK-W → Non-galloylated catechins (C / EC / EGC) ↓↓, then ↑?; ALK-W → Caffeine 0±, then ↑↑ |
| ALK-W → Astringency (drying / puckering) | ↓↓± | ALK-W → Total catechins ↓↓, then ↑↑; ALK-W → EGCG ↓↓, then ↑↑; ALK-W → Non-galloylated catechins (C / EC / EGC) ↓↓, then ↑; ALK-W → Caffeine 0±, then 0 |
| ALK-W → Floral aroma | 0?± | ALK-W → Total volatiles (overall aroma load) 0±, then ↑? |
| ALK-W → Grassy / fresh-green aroma | 0?± | ALK-W → Total volatiles (overall aroma load) 0±, then ↑? |
| ALK-W → Green-yellow infusion (not brown) | ↓↓ | ALK-W → Browning / darkening of the infusion ↑↑, then ↓↓ |
| ALK-W → Alertness and attention (caffeine kick) | 0± | ALK-W → Caffeine 0±, then ↑↑ |
| ALK-W → Calm / stress relief | ↑?± | ALK-W → EGCG ↓↓, then ↓?; ALK-W → Caffeine 0±, then ↓~ |
| ALK-W → Iron absorbed from a meal | 0± | ALK-W → Total catechins ↓↓, then ↓± |
| HARD-W → Bitterness | ↓ | HARD-W → EGCG ↓↓, then ↑; HARD-W → Total catechins ↓↓, then ↑ |
| HARD-W → Astringency (drying / puckering) | ↓↓ | HARD-W → EGCG ↓↓, then ↑↑; HARD-W → Total catechins ↓↓, then ↑↑ |
| HARD-W → Floral aroma | 0?± | HARD-W → Total volatiles (overall aroma load) 0±, then ↑? |
| HARD-W → Grassy / fresh-green aroma | 0?± | HARD-W → Total volatiles (overall aroma load) 0±, then ↑? |
| HARD-W → Green-yellow infusion (not brown) | ↓↓ | HARD-W → Browning / darkening of the infusion ↑↑, then ↓↓ |
| HARD-W → Clarity of the infusion | ↓↓ | HARD-W → Haze, tea cream and surface film (scum) ↑↑, then ↓↓ |
| HARD-W → Calm / stress relief | ↑? | HARD-W → EGCG ↓↓, then ↓? |
| HARD-W → Iron absorbed from a meal | 0± | HARD-W → Total catechins ↓↓, then ↓± |
| IRON-W → Bitterness | ↓ | IRON-W → Total catechins ↓, then ↑ |
| IRON-W → Astringency (drying / puckering) | ↓ | IRON-W → Total catechins ↓, then ↑↑ |
| IRON-W → Floral aroma | 0?± | IRON-W → Total volatiles (overall aroma load) 0±, then ↑? |
| IRON-W → Grassy / fresh-green aroma | ↓± | IRON-W → Total volatiles (overall aroma load) 0±, then ↑?; IRON-W → Green-leaf volatiles (grassy) ↓, then ↑↑ |
| IRON-W → Iron absorbed from a meal | 0± | IRON-W → Total catechins ↓, then ↓± |
| BREW-T → Bitterness | ↑~ | BREW-T → Caffeine ↑, then ↑↑; BREW-T → Total catechins ↑, then ↑; BREW-T → Total polyphenols ↑, then ↑; BREW-T → Flavonol glycosides ↑~, then ↑ |
| BREW-T → Astringency (drying / puckering) | ↑?* | BREW-T → Caffeine ↑, then 0; BREW-T → Total catechins ↑, then ↑↑; BREW-T → Total polyphenols ↑, then ↑↑; BREW-T → Theaflavins (orange, 'bright' black-tea pigment) ↑↑, then ↑?; BREW-T → Free amino acids (total) ↑~, then ↓; BREW-T → Flavonol glycosides ↑~, then ↑↑ |
| BREW-T → Umami / brothy freshness | ↑~ | BREW-T → Free amino acids (total) ↑~, then ↑↑; BREW-T → Theanine 0, then ↑↑? |
| BREW-T → Sweetness | 0? | BREW-T → Theanine 0, then ↑? |
| BREW-T → Floral aroma | ↑? | BREW-T → Total volatiles (overall aroma load) ↑~, then ↑? |
| BREW-T → Grassy / fresh-green aroma | ↑? | BREW-T → Total volatiles (overall aroma load) ↑~, then ↑? |
| BREW-T → Green-yellow infusion (not brown) | ↓ | BREW-T → Browning / darkening of the infusion ↑, then ↓↓ |
| BREW-T → Brightness of a black-tea liquor | ↑~* | BREW-T → Theaflavins (orange, 'bright' black-tea pigment) ↑↑, then ↑↑; BREW-T → Thearubigins (red-brown black-tea pigment) ↑↑, then ↓~ |
| BREW-T → Alertness and attention (caffeine kick) | ↑± | BREW-T → Caffeine ↑, then ↑↑; BREW-T → Theanine 0, then 0± |
| BREW-T → Calm / stress relief | ↓~ | BREW-T → Caffeine ↑, then ↓~; BREW-T → Theanine 0, then ↑~ |
| BREW-T → Iron absorbed from a meal | ↓↓~± | BREW-T → Total catechins ↑, then ↓±; BREW-T → Total polyphenols ↑, then ↓↓; BREW-T → Thearubigins (red-brown black-tea pigment) ↑↑, then ↓↓~ |
| STEEP → Bitterness | ↑↑~ | STEEP → Caffeine ↑↑, then ↑↑; STEEP → Total catechins ↑~, then ↑; STEEP → Total polyphenols ↑, then ↑ |
| STEEP → Astringency (drying / puckering) | ↑~ | STEEP → Caffeine ↑↑, then 0; STEEP → Total catechins ↑~, then ↑↑; STEEP → Total polyphenols ↑, then ↑↑ |
| STEEP → Umami / brothy freshness | ↑? | STEEP → Theanine ↑, then ↑↑? |
| STEEP → Sweetness | ↑? | STEEP → Theanine ↑, then ↑? |
| STEEP → Floral aroma | 0?± | STEEP → Total volatiles (overall aroma load) 0±, then ↑? |
| STEEP → Grassy / fresh-green aroma | 0?± | STEEP → Total volatiles (overall aroma load) 0±, then ↑? |
| STEEP → Alertness and attention (caffeine kick) | ↑↑± | STEEP → Caffeine ↑↑, then ↑↑; STEEP → Theanine ↑, then 0± |
| STEEP → Calm / stress relief | 0~* | STEEP → Caffeine ↑↑, then ↓~; STEEP → Theanine ↑, then ↑~ |
| STEEP → Iron absorbed from a meal | ↓± | STEEP → Total catechins ↑~, then ↓±; STEEP → Total polyphenols ↑, then ↓↓ |
| LEAF-RATIO → Bitterness | ↑~ | LEAF-RATIO → Total polyphenols ↑~, then ↑; LEAF-RATIO → Caffeine ↑~, then ↑↑ |
| LEAF-RATIO → Astringency (drying / puckering) | 0~* | LEAF-RATIO → Total polyphenols ↑~, then ↑↑; LEAF-RATIO → Caffeine ↑~, then 0; LEAF-RATIO → Free amino acids (total) ↑~, then ↓ |
| LEAF-RATIO → Umami / brothy freshness | ↑~ | LEAF-RATIO → Free amino acids (total) ↑~, then ↑↑ |
| LEAF-RATIO → Alertness and attention (caffeine kick) | ↑~ | LEAF-RATIO → Caffeine ↑~, then ↑↑ |
| LEAF-RATIO → Calm / stress relief | ↓~ | LEAF-RATIO → Caffeine ↑~, then ↓~ |
| LEAF-RATIO → Iron absorbed from a meal | ↓~ | LEAF-RATIO → Total polyphenols ↑~, then ↓↓ |
| RESTEEP → Bitterness | ↓?± | RESTEEP → Caffeine ↓±, then ↑↑; RESTEEP → Non-galloylated catechins (C / EC / EGC) ↓, then ↑?; RESTEEP → EGCG 0±, then ↑; RESTEEP → Total polyphenols ↓~, then ↑ |
| RESTEEP → Astringency (drying / puckering) | ↓~± | RESTEEP → Caffeine ↓±, then 0; RESTEEP → Non-galloylated catechins (C / EC / EGC) ↓, then ↑; RESTEEP → EGCG 0±, then ↑↑; RESTEEP → Total polyphenols ↓~, then ↑↑; RESTEEP → Free amino acids (total) 0, then ↓ |
| RESTEEP → Umami / brothy freshness | ↓↓? | RESTEEP → Theanine ↓↓, then ↑↑?; RESTEEP → Free amino acids (total) 0, then ↑↑ |
| RESTEEP → Sweetness | ↓? | RESTEEP → Theanine ↓↓, then ↑? |
| RESTEEP → Alertness and attention (caffeine kick) | 0± | RESTEEP → Caffeine ↓±, then ↑↑; RESTEEP → Theanine ↓↓, then 0± |
| RESTEEP → Calm / stress relief | ↓~± | RESTEEP → Caffeine ↓±, then ↓~; RESTEEP → Theanine ↓↓, then ↑~; RESTEEP → EGCG 0±, then ↓? |
| RESTEEP → Iron absorbed from a meal | ↑~ | RESTEEP → Total polyphenols ↓~, then ↓↓ |
| COLD-BREW → Bitterness | ↓?±* | COLD-BREW → Total polyphenols ↓, then ↑; COLD-BREW → Non-galloylated catechins (C / EC / EGC) ↑↑, then ↑?; COLD-BREW → EGCG ↓±, then ↑; COLD-BREW → Caffeine ↓↓, then ↑↑ |
| COLD-BREW → Astringency (drying / puckering) | 0±* | COLD-BREW → Total polyphenols ↓, then ↑↑; COLD-BREW → Non-galloylated catechins (C / EC / EGC) ↑↑, then ↑; COLD-BREW → EGCG ↓±, then ↑↑; COLD-BREW → Caffeine ↓↓, then 0 |
| COLD-BREW → Green-yellow infusion (not brown) | ↑~ | COLD-BREW → Browning / darkening of the infusion ↓~, then ↓↓ |
| COLD-BREW → Alertness and attention (caffeine kick) | ↓↓ | COLD-BREW → Caffeine ↓↓, then ↑↑ |
| COLD-BREW → Calm / stress relief | ↑~± | COLD-BREW → EGCG ↓±, then ↓?; COLD-BREW → Caffeine ↓↓, then ↓~ |
| COLD-BREW → Iron absorbed from a meal | ↑ | COLD-BREW → Total polyphenols ↓, then ↓↓ |
| BAG → Bitterness | ↑ | BAG → Caffeine ↑, then ↑↑ |
| BAG → Astringency (drying / puckering) | 0 | BAG → Caffeine ↑, then 0 |
| BAG → Floral aroma | ↑? | BAG → Total volatiles (overall aroma load) ↑~, then ↑? |
| BAG → Grassy / fresh-green aroma | ↑? | BAG → Total volatiles (overall aroma load) ↑~, then ↑? |
| BAG → Alertness and attention (caffeine kick) | ↑ | BAG → Caffeine ↑, then ↑↑ |
| BAG → Calm / stress relief | ↓~ | BAG → Caffeine ↑, then ↓~ |
| POT-STEEL → Bitterness | ↑ | POT-STEEL → Total polyphenols ↑, then ↑; POT-STEEL → Caffeine ↑, then ↑↑ |
| POT-STEEL → Astringency (drying / puckering) | ↑? | POT-STEEL → Total polyphenols ↑, then ↑↑; POT-STEEL → Caffeine ↑, then 0; POT-STEEL → Theaflavins (orange, 'bright' black-tea pigment) ↑, then ↑? |
| POT-STEEL → Brightness of a black-tea liquor | 0~* | POT-STEEL → Theaflavins (orange, 'bright' black-tea pigment) ↑, then ↑↑; POT-STEEL → Thearubigins (red-brown black-tea pigment) ↑, then ↓~ |
| POT-STEEL → Alertness and attention (caffeine kick) | ↑ | POT-STEEL → Caffeine ↑, then ↑↑ |
| POT-STEEL → Calm / stress relief | ↓~ | POT-STEEL → Caffeine ↑, then ↓~ |
| POT-STEEL → Iron absorbed from a meal | ↓~ | POT-STEEL → Total polyphenols ↑, then ↓↓; POT-STEEL → Thearubigins (red-brown black-tea pigment) ↑, then ↓↓~ |
| POT-CLAY → Astringency (drying / puckering) | ↓~ | POT-CLAY → Free amino acids (total) ↑~, then ↓ |
| POT-CLAY → Umami / brothy freshness | ↑~ | POT-CLAY → Free amino acids (total) ↑~, then ↑↑ |
| MILK → Bitterness | ↓~ | MILK → Milk added to the tea (more milk per tea) ↑↑, then ↓~ |
| MILK → Astringency (drying / puckering) | ↓~ | MILK → Milk added to the tea (more milk per tea) ↑↑, then ↓~ |
| MILK → Sweetness | ↑~ | MILK → Milk added to the tea (more milk per tea) ↑↑, then ↑~ |
| LEAF-AGE → Bitterness | ↓?* | LEAF-AGE → EGCG ↓~, then ↑; LEAF-AGE → Caffeine ↓~, then ↑↑; LEAF-AGE → Non-galloylated catechins (C / EC / EGC) ↑?, then ↑?; LEAF-AGE → Total catechins ↓?, then ↑ |
| LEAF-AGE → Astringency (drying / puckering) | ↓?* | LEAF-AGE → EGCG ↓~, then ↑↑; LEAF-AGE → Caffeine ↓~, then 0; LEAF-AGE → Non-galloylated catechins (C / EC / EGC) ↑?, then ↑; LEAF-AGE → Total catechins ↓?, then ↑↑ |
| LEAF-AGE → Umami / brothy freshness | ↓? | LEAF-AGE → Theanine ↓~, then ↑↑? |
| LEAF-AGE → Sweetness | ↓? | LEAF-AGE → Theanine ↓~, then ↑? |
| LEAF-AGE → Floral aroma | ↓? | LEAF-AGE → Terpene volatiles (floral / woody) ↓?, then ↑↑ |
| LEAF-AGE → Grassy / fresh-green aroma | ↑? | LEAF-AGE → Green-leaf volatiles (grassy) ↑?, then ↑↑ |
| LEAF-AGE → Alertness and attention (caffeine kick) | ↓~± | LEAF-AGE → Theanine ↓~, then 0±; LEAF-AGE → Caffeine ↓~, then ↑↑ |
| LEAF-AGE → Calm / stress relief | ↑?* | LEAF-AGE → Theanine ↓~, then ↑~; LEAF-AGE → EGCG ↓~, then ↓?; LEAF-AGE → Caffeine ↓~, then ↓~ |
| LEAF-AGE → Iron absorbed from a meal | 0?± | LEAF-AGE → Total catechins ↓?, then ↓± |
| LEAF-AGE → Pest & disease pressure | ↓? | LEAF-AGE → Lignin ↑~, then ↓? |
| CHL → Bitterness | ↑? | CHL → Total catechins ↑?, then ↑ |
| CHL → Astringency (drying / puckering) | ↑? | CHL → Free amino acids (total) ↓↓, then ↓; CHL → Total catechins ↑?, then ↑↑ |
| CHL → Umami / brothy freshness | ↓↓? | CHL → Free amino acids (total) ↓↓, then ↑↑; CHL → Theanine ↓↓, then ↑↑? |
| CHL → Sweetness | ↓? | CHL → Theanine ↓↓, then ↑? |
| CHL → Alertness and attention (caffeine kick) | 0± | CHL → Theanine ↓↓, then 0± |
| CHL → Calm / stress relief | ↓~ | CHL → Theanine ↓↓, then ↑~ |
| CHL → Iron absorbed from a meal | 0?± | CHL → Total catechins ↑?, then ↓± |
| CHL → Pest & disease pressure | ↓? | CHL → Free amino acids (total) ↓↓, then ↑? |
| PHOTOSYN → Bitterness | ↑ | PHOTOSYN → EGCG ↑↑, then ↑ |
| PHOTOSYN → Astringency (drying / puckering) | ↑↑ | PHOTOSYN → EGCG ↑↑, then ↑↑ |
| PHOTOSYN → Calm / stress relief | ↓? | PHOTOSYN → EGCG ↑↑, then ↓? |
| FROST → Bitterness | ↑? | FROST → Total polyphenols ↑?, then ↑ |
| FROST → Astringency (drying / puckering) | ↑? | FROST → Free amino acids (total) ↓↓?, then ↓; FROST → Total polyphenols ↑?, then ↑↑ |
| FROST → Umami / brothy freshness | ↓↓? | FROST → Free amino acids (total) ↓↓?, then ↑↑ |
| FROST → Iron absorbed from a meal | ↓? | FROST → Total polyphenols ↑?, then ↓↓ |
| FROST → Yield | ↓↓? | FROST → Yield ↓↓, then ↑↑; FROST → Bud break / active flushing (opposite of dormancy) ↓?, then ↑ |
| FROST → Pest & disease pressure | ↓? | FROST → Free amino acids (total) ↓↓?, then ↑?; FROST → Total polyphenols ↑?, then ↓? |
| TREE-AGE → Bitterness | ↓± | TREE-AGE → EGCG ↓, then ↑; TREE-AGE → Caffeine 0±, then ↑↑ |
| TREE-AGE → Astringency (drying / puckering) | ↓± | TREE-AGE → EGCG ↓, then ↑↑; TREE-AGE → Free amino acids (total) 0±, then ↓; TREE-AGE → Caffeine 0±, then 0 |
| TREE-AGE → Umami / brothy freshness | 0?± | TREE-AGE → Free amino acids (total) 0±, then ↑↑; TREE-AGE → Theanine 0±, then ↑↑? |
| TREE-AGE → Sweetness | 0?± | TREE-AGE → Theanine 0±, then ↑? |
| TREE-AGE → Alertness and attention (caffeine kick) | 0± | TREE-AGE → Theanine 0±, then 0±; TREE-AGE → Caffeine 0±, then ↑↑ |
| TREE-AGE → Calm / stress relief | ↑?± | TREE-AGE → EGCG ↓, then ↓?; TREE-AGE → Theanine 0±, then ↑~; TREE-AGE → Caffeine 0±, then ↓~ |
| TREE-AGE → Pest & disease pressure | 0?± | TREE-AGE → Free amino acids (total) 0±, then ↑? |
| AMINO → Pest & disease pressure | ↑? | FREE-AA → Leafhopper pressure (population / feeding / survival) ↑?, then ↑↑ |
| CATECHIN → Pest & disease pressure | ↓~ | POLYPHEN → Leafhopper pressure (population / feeding / survival) ↓?, then ↑↑; CATECH → Anthracnose / brown blight infection (Colletotrichum; mature leaves) ↓~, then ↑↑ |
| FLAV-GLY → Pest & disease pressure | ↓~ | ANTHO → Anthracnose / brown blight infection (Colletotrichum; mature leaves) ↓~, then ↑↑ |
| ALKALOID → Pest & disease pressure | ↓~ | CAFF → Anthracnose / brown blight infection (Colletotrichum; mature leaves) ↓~, then ↑↑ |
| DEFENCE → Bitterness | ↓? | PPO → EGCG ↓?, then ↑ |
| DEFENCE → Astringency (drying / puckering) | 0?* | PPO → EGCG ↓?, then ↑↑; PPO → Theaflavins (orange, 'bright' black-tea pigment) ↑?, then ↑? |
| DEFENCE → Brightness of a black-tea liquor | 0?* | PPO → Theaflavins (orange, 'bright' black-tea pigment) ↑?, then ↑↑; PPO → Thearubigins (red-brown black-tea pigment) ↑?, then ↓~ |
| DEFENCE → Calm / stress relief | ↑? | PPO → EGCG ↓?, then ↓? |
| DEFENCE → Iron absorbed from a meal | ↓? | PPO → Thearubigins (red-brown black-tea pigment) ↑?, then ↓↓~ |
| DEFENCE → Pest & disease pressure | ↓? | THICK → Leafhopper pressure (population / feeding / survival) ↓?, then ↑↑ |
| LEAF-TEMP → Bitterness | ↑~ | LEAF-TEMP → Total polyphenols ↑~, then ↑ |
| LEAF-TEMP → Astringency (drying / puckering) | ↑~ | LEAF-TEMP → Total polyphenols ↑~, then ↑↑ |
| LEAF-TEMP → Iron absorbed from a meal | ↓~ | LEAF-TEMP → Total polyphenols ↑~, then ↓↓ |
| LEAF-TEMP → Pest & disease pressure | ↓? | LEAF-TEMP → Total polyphenols ↑~, then ↓? |
| OLD-LEAF → Yield | ↑ | OLD-LEAF → Shoot growth (rate / weight) ↑, then ↑↑ |
| ANTHRAC → Bitterness | 0~±* | ANTHRAC → EGCG ↓↓, then ↑; ANTHRAC → Flavonol glycosides ↑~, then ↑; ANTHRAC → Caffeine 0±, then ↑↑; ANTHRAC → Theobromine ↓~, then 0± |
| ANTHRAC → Astringency (drying / puckering) | ↓~±* | ANTHRAC → EGCG ↓↓, then ↑↑; ANTHRAC → Flavonol glycosides ↑~, then ↑↑; ANTHRAC → Caffeine 0±, then 0 |
| ANTHRAC → Green colour of the leaf | ↓? | ANTHRAC → Anthocyanins ↑↑, then ↓? |
| ANTHRAC → Alertness and attention (caffeine kick) | 0± | ANTHRAC → Caffeine 0±, then ↑↑ |
| ANTHRAC → Calm / stress relief | ↑?± | ANTHRAC → EGCG ↓↓, then ↓?; ANTHRAC → Caffeine 0±, then ↓~ |
| ANTHRAC → Yield | ↓↓ | ANTHRAC → Yield ↓↓, then ↑↑ |
| ANTHRAC → Pest & disease pressure | ↑?* | ANTHRAC → Callose ↑~, then ↓?; ANTHRAC → Anthracnose / brown blight infection (Colletotrichum; mature leaves) ↑↑, then ↑↑ |
| GREY-BLT → Bitterness | ↑* | GREY-BLT → EGCG ↑↑, then ↑; GREY-BLT → Caffeine ↑↑, then ↑↑; GREY-BLT → Flavonol glycosides ↓↓, then ↑ |
| GREY-BLT → Astringency (drying / puckering) | 0* | GREY-BLT → EGCG ↑↑, then ↑↑; GREY-BLT → Caffeine ↑↑, then 0; GREY-BLT → Flavonol glycosides ↓↓, then ↑↑ |
| GREY-BLT → Alertness and attention (caffeine kick) | ↑↑ | GREY-BLT → Caffeine ↑↑, then ↑↑ |
| GREY-BLT → Calm / stress relief | ↓? | GREY-BLT → EGCG ↑↑, then ↓?; GREY-BLT → Caffeine ↑↑, then ↓~ |
| GREY-BLT → Pest & disease pressure | ↑↑ | GREY-BLT → Grey blight infection (Pestalotiopsis-like fungi; wounded mature leaves) ↑↑, then ↑↑ |
| SHOOT-DIS → Bitterness | ↓?* | BLISTER → Total catechins ↓, then ↑; BLISTER → EGCG ↓↓, then ↑; BLISTER → Non-galloylated catechins (C / EC / EGC) ↑, then ↑?; BLISTER → Caffeine ↓, then ↑↑; LEAFSPOT → Total catechins ↓, then ↑; LEAFSPOT → EGCG ↓~, then ↑; LEAFSPOT → Non-galloylated catechins (C / EC / EGC) ↑↑, then ↑?; LEAFSPOT → Caffeine ↓~, then ↑↑ |
| SHOOT-DIS → Astringency (drying / puckering) | ↓* | BLISTER → Total catechins ↓, then ↑↑; BLISTER → EGCG ↓↓, then ↑↑; BLISTER → Non-galloylated catechins (C / EC / EGC) ↑, then ↑; BLISTER → Caffeine ↓, then 0; BLISTER → Free amino acids (total) ↓, then ↓; LEAFSPOT → Total catechins ↓, then ↑↑; LEAFSPOT → EGCG ↓~, then ↑↑; LEAFSPOT → Non-galloylated catechins (C / EC / EGC) ↑↑, then ↑; LEAFSPOT → Caffeine ↓~, then 0; LEAFSPOT → Free amino acids (total) ↓↓, then ↓ |
| SHOOT-DIS → Umami / brothy freshness | ↓↓? | BLISTER → Free amino acids (total) ↓, then ↑↑; BLISTER → Theanine ↓, then ↑↑?; LEAFSPOT → Free amino acids (total) ↓↓, then ↑↑; LEAFSPOT → Theanine ↓↓, then ↑↑? |
| SHOOT-DIS → Sweetness | 0?* | BLISTER → Theanine ↓, then ↑?; BLISTER → Soluble sugars in the plucked shoot ↑↑, then ↑?; LEAFSPOT → Theanine ↓↓, then ↑?; LEAFSPOT → Soluble sugars in the plucked shoot ↑, then ↑? |
| SHOOT-DIS → Floral aroma | ↓↓? | BLISTER → Total volatiles (overall aroma load) ↓↓, then ↑?; LEAFSPOT → Total volatiles (overall aroma load) ↓↓, then ↑?; LEAFSPOT → Terpene volatiles (floral / woody) ↓↓, then ↑↑ |
| SHOOT-DIS → Grassy / fresh-green aroma | ↓↓? | BLISTER → Total volatiles (overall aroma load) ↓↓, then ↑?; BLISTER → Green-leaf volatiles (grassy) ↓↓, then ↑↑; LEAFSPOT → Total volatiles (overall aroma load) ↓↓, then ↑? |
| SHOOT-DIS → Alertness and attention (caffeine kick) | ↓± | BLISTER → Caffeine ↓, then ↑↑; BLISTER → Theanine ↓, then 0±; LEAFSPOT → Caffeine ↓~, then ↑↑; LEAFSPOT → Theanine ↓↓, then 0± |
| SHOOT-DIS → Calm / stress relief | ↑?* | BLISTER → EGCG ↓↓, then ↓?; BLISTER → Caffeine ↓, then ↓~; BLISTER → Theanine ↓, then ↑~; LEAFSPOT → EGCG ↓~, then ↓?; LEAFSPOT → Caffeine ↓~, then ↓~; LEAFSPOT → Theanine ↓↓, then ↑~ |
| SHOOT-DIS → Iron absorbed from a meal | 0± | BLISTER → Total catechins ↓, then ↓±; LEAFSPOT → Total catechins ↓, then ↓± |
| SHOOT-DIS → Yield | ↓↓ | BLISTER → Yield ↓↓, then ↑↑ |
| SHOOT-DIS → Pest & disease pressure | ↑?* | BLISTER → Free amino acids (total) ↓, then ↑?; BLISTER → Blister blight infection (Exobasidium vexans; young shoot, field) ↑↑, then ↑↑; LEAFSPOT → Free amino acids (total) ↓↓, then ↑?; LEAFSPOT → Small leaf spot infection (Didymella segeticola; young shoot, field) ↑↑, then ↑↑ |
| BUD-SUGAR → Yield | ↑? | BUD-SUGAR → Bud break / active flushing (opposite of dormancy) ↑?, then ↑ |
| GROWTH → Yield | ↑ | BUDBREAK → Shoot growth (rate / weight) ↑, then ↑↑ |

---
Generated by `scripts/relevance_matrix.py` from `edges.csv`, `groups.csv`, `outcomes.csv` and `relevance.csv`.
