# Connections — Biological Themes (incl. Fungal Disease, Frost, Drought, Heat and Terroir), Brewing Water, Cultivar, Harvest, Processing, Tea Types, Famous Teas, Storage and the Drinker

Correlation chains built from the papers in `sources/downloads/`. Every link names its source, where in the paper the evidence sits, and how big the effect is.

| File | Theme |
|---|---|
| [bug-bitten.md](bug-bitten.md) | Leafhopper feeding (bug-bitten leaves): aroma, chemistry, defence |
| [shade.md](shade.md) | Shaded leaves: pigments, taste compounds, photosynthesis |
| [leaf-structure.md](leaf-structure.md) | Thick leaves / leaf anatomy |
| [flush-order.md](flush-order.md) | Which parts flush first and last; bud dormancy; leaf-position chemistry |
| [frost-cold.md](frost-cold.md) | Frost and cold: spring frost on new buds, cold acclimation, winter freeze, frost risk under warming |
| [drought-heat.md](drought-heat.md) | Drought, heat and climate extremes: mild vs severe drought, monsoon dilution, heat and theanine, yield |
| [terroir.md](terroir.md) | Terroir: soil pH and fertility, soil sickness, soil-building practices, altitude, UV-B, ancient gardens (with a wine comparison) |
| [fungal-disease.md](fungal-disease.md) | Fungal disease: blister blight and small leaf spot (young shoot, field); anthracnose and grey blight (mature leaf, lab); weather and garden practice |
| [water.md](water.md) | Brewing water: hardness, alkalinity, minerals and iron; catechin loss, browning, haze and film, aroma optimum, consumer panels |
| [brewing.md](brewing.md) | Brewing beyond water: water temperature, steep time, leaf-to-water ratio, re-steeping, cold brew, tea bags and pour order, teapot material (steel, porcelain, tin, purple clay), milk |
| [cultivar.md](cultivar.md) | Cultivar and genetics: Assam vs China type, albino and yellow cultivars, purple tea, caffeine-free relatives, cultivar spread in the cup |
| [harvest.md](harvest.md) | Harvest decisions: spring vs summer vs autumn, first pickings, plucking standard and stems, hand vs machine, plucking interval, ancient trees and unpruned bushes |
| [processing.md](processing.md) | Processing: withering degree and light, oxidation extent and temperature (theaflavins, thearubigins, theabrownins), fixing and drying |
| [tea-types.md](tea-types.md) | Tea types: the route of each type step by step (green, white, yellow, oolong light and roasted, black, dark, raw and ripe pu-erh), with what each step hands to the next; what is special about oolong |
| [famous-teas.md](famous-teas.md) | Famous teas: 37 named teas (Longjing, gyokuro, matcha, Silver Needle, Tieguanyin, Phoenix Dancong and Ya Shi Xiang, Oriental Beauty, Da Hong Pao, Keemun, Lapsang Souchong, Fu brick, Liupao…) matched to their tea type, with what makes each special |
| [drinker.md](drinker.md) | Effects on the drinker: caffeine and theanine on attention, calm and sleep; theanine per cup; tea polyphenols and iron absorption |
| [storage.md](storage.md) | Storage, ageing and microbes: pile fermentation of ripe pu-erh and dark tea, Fu brick golden-flower fungus, ageing of raw and ripe pu-erh, white tea, aged aroma, green tea on the shelf |
| [findings.csv](findings.csv) | All findings from every theme file in one table (summary, evidence-link and conflict rows); regenerate with `python3 scripts/export_findings.py` |
| [graph/README.md](graph/README.md) | Evidence graph: canonical vocabulary, one edge per claim per document (contradictions as parallel edges), GraphML for networkx / Neo4j. Explorable map, boxed by topic: https://claude.ai/artifact/C192pV7fpcyX2M3U1CXPmh |
| [process/README.md](process/README.md) | Process graph: steps, teas and route arrows (what each step hands on) as CSV and GraphML. Process map: https://claude.ai/artifact/QzCHzwPY4gaDtbhUGQhkK7 |
| [matrix/matrix.md](matrix/matrix.md) | Cause × effect matrix of all links, scored −1…+1 (also `matrix.csv`) |
| [matrix/matrix-compact.md](matrix/matrix-compact.md) | Compacted matrix: related nodes merged (rules in `matrix/groups.csv`) |
| [matrix/relevance-matrix.md](matrix/relevance-matrix.md) | Relevance level: what each cause does to taste, aroma, colour, caffeine, yield and pests |

## How to read a chain

```
Cause --[direction, magnitude]--> Effect --[...]--> Effect
```

Each link then has a row with:

- **Direction**: ↑ increases, ↓ decreases, ∩ hump-shaped (peaks at an intermediate level), ≠ no significant effect.
- **Magnitude**: the number from the paper when it gives one. Otherwise one of the grades below.
- **Conditions**: cultivar, setting (field / pot / growth chamber), dose, duration. An effect size only holds under these conditions.
- **Source**: citation key (full citations at the bottom of each file and in `sources/index.md`) plus the location in the paper.

### Magnitude grades (used when no number is available)

| Grade | Meaning |
|---|---|
| **Strong** | > 50 % change, or a multi-fold change |
| **Moderate** | 15–50 % change |
| **Weak** | < 15 % change, or explains < 15 % of variation |
| **Sig.** | Statistically significant, but the size is only shown in a figure, not in the text |
| **n.s.** | Tested, not significant |
| **Claimed** | Stated in a review without data in that paper |

Numbers marked **(derived)** were calculated by me from values the paper reports (e.g. e^(ln difference), or dry weight ÷ area). They are not stated in the paper.

### Evidence tiers

| Tier | Meaning |
|---|---|
| **A** | Primary experiment on *C. sinensis*, effect size in the text or tables |
| **B** | Primary experiment on *C. sinensis*, effect only shown in figures or as significance |
| **C** | Review summarising other studies (cite the original when possible) |
| **D** | Inference across papers, or not from tea |

## Cross-theme links worth knowing

1. **Shade and bug-bitten tea pull in opposite directions.** Shade raises theanine and lowers catechins (shade.md S2–S3). Leafhoppers lower free amino acids by 59 % (bug-bitten.md B6). Leafhoppers also reportedly avoid shade (B12). A shaded garden is likely a poor bug-bitten garden. (Tier D)
2. **Thin, tender, high-amino-acid leaves attract leafhoppers.** This is the same profile shade and early flush produce (leaf-structure.md T2, flush-order.md F9). (Tier C/D)
3. **The new flush shades the old leaves.** Overwintering leaves turn into shade leaves as the first flush grows over them (flush-order.md F8, shade.md S11). (Tier A)
4. **Chlorophyll and theanine are not a simple cause-and-effect pair.** Shade raises both. Albino and yellow cultivars have *less* chlorophyll and *more* theanine (shade.md S9). Both are responses to light and nitrogen balance, not steps in one chain. (Tier C/D)
5. **Shade and blister blight pull against each other.** Shade raises theanine, but overcast, humid, shaded gardens favour blister blight, which lowers theanine by 22 % (fungal-disease.md FG6, FG2). Planters lop shade trees at monsoon onset to cut the disease. (Tier C/D)
6. **Pruning is a trade-off between pests and disease.** It reduces leafhoppers but the tender flush it triggers invites blister blight (bug-bitten.md B12, fungal-disease.md FG7). (Tier C)
7. **Field vs lab flips catechins for fungi too.** Field blister blight lowers EGCG by 35 %, while grey blight in the lab raises it within a day (fungal-disease.md FG1, FG10). (Tier D)
8. **Dry spring, best tea; wet monsoon, cheapest tea.** A mild drought concentrates catechins and caffeine; monsoon rain dilutes them by up to 50 % and halves the price (drought-heat.md DR1, DR6). The same rain brings blister blight (fungal-disease.md FG6). (Tier A/C)
9. **Warming brings buds forward faster than it removes frosts.** Frost risk to the first flush rose in Japanese hill gardens even as frost days fell in China (frost-cold.md FR7). (Tier A)
10. **Nitrogen links soil, shade and taste.** Fertile soil (r up to 0.62), legumes (+21 %) and shade all raise amino acids and lower EGCG, as nitrogen does in wine grapes (terroir.md TE2, TE5; shade.md S2). (Tier A/D)
11. **Hard water can erase what the garden built.** Gains in EGCG from shade or cultivar are lost in the cup: alkaline, mineral-rich water leaves ×2–5 less EGCG and browns green tea within minutes to hours (water.md WA1–WA2). (Tier A/D)
12. **Albino cultivars are genetic shade.** They reach the shade profile (theanine ×2.8, EGCG −47 %) without a shade cloth, and shade turns light-sensitive ones green again (cultivar.md CV2; shade.md S2, S9). (Tier A/D)
13. **Summer loses theanine to heat.** Summer leaf has ×0.55 theanine; heat at 35 °C alone cuts it by 36 %, and August canopies reach 39–40 °C (harvest.md HV1; drought-heat.md HT1). (Tier A/D)
14. **Shade only adds umami in spring.** Heavy shade raised amino acids by 38 % in April but lowered them by 25 % in August (harvest.md HV1; shade.md). (Tier A)
15. **Stems carry theanine from root to bud.** Roots store up to 6 % theanine over winter; stems hold ×2–7 the theanine of leaves, so keeping them in the pluck raises umami (harvest.md HV3, HV6; flush-order.md F5). (Tier A)
16. **"Ancient tree" quality is partly pruning and soil.** Leaving bushes unpruned for 11 years raised amino acids by 53 % (harvest.md HV10); ancient gardens also have richer soil (terroir.md TE7). (Tier A/D)
17. **Theanine is made in the field and lost in the factory.** Shade and albino cultivars raise theanine ×1.3–2.8; black-tea processing removes 63 % of it, most in drying (processing.md PR5; cultivar.md CV2; shade.md S2). (Tier A/D)
18. **Only shaded tea reaches the trial doses.** Theanine trials use 100–200 mg (7–20 ordinary cups), but one 60 mL gyokuro gives ~170 mg, the product of shade and first-flush leaf (drinker.md DRINK3; shade.md S2). (Tier A/D)
19. **Ageing is a hump, and caffeine survives it.** Raw pu-erh dipped at 3–5 years and peaked at 9; ripe pu-erh balanced at ~15 years; Kejia green tea was better at 10 than at 20 years. Caffeine barely changed in fermentation or ageing (storage.md ST2, ST4–ST5). (Tier A)
20. **Sweeter because less bitter, a third time.** Fermented and aged pu-erh is tasted as clearly sweeter although sugars move inconsistently, like blister-blight tea and tap-water green tea (storage.md ST2; fungal-disease.md FG3; water.md WA6). (Tier D)
21. **Oolong tossing copies the leafhopper.** Both wound the leaf, raise jasmonic acid (×10.7 in oolong) and release (E)-nerolidol, α-farnesene and indole; Oriental Beauty combines the two (bug-bitten.md; tea-types.md OOLONG1). (Tier A/C)
22. **Heat after fixing costs umami in every type.** Black-tea drying removes 45 % of the theanine, oolong roasting 52–81 %; a high-theanine shaded or albino leaf keeps its advantage only as green or white tea (processing.md PR5; tea-types.md OOLONG2; shade.md; cultivar.md CV2). (Tier A/D)
23. **Fixing decides what survives.** Green, yellow and dark tea are fixed before oxidation and keep their catechins; black tea is fixed last and loses most of them, 96 % in Assam CTC tea (tea-types.md SIX1, BLACK1). (Tier A)
24. **"Duck Shit" smells of honey.** Ya Shi Xiang's top volatile is hotrienol (22.8 %), the honey compound that leafhopper bites induce in Oriental Beauty (famous-teas.md FAMOUS3; bug-bitten.md B2). (Tier A/C)
25. **Famous teas are factors with names.** Gyokuro and matcha are shade (theanine ×4.8 in authentic matcha), Anji Bai Cha is an albino cultivar, Oriental Beauty is leafhopper feeding, Laocong Shuixian is tree age, Dong Ding and Da Hong Pao are roasting (famous-teas.md). (Tier A/C)

## Open conflicts between sources

Every disagreement in the evidence graph now has a verdict in [graph/conflicts.md](graph/conflicts.md): **resolved** (a misread or misplaced claim, corrected), **leaning** (the weight of evidence points one way; scored), **range** (the sign depends on dose, time or level), **context** (it depends on the setting), **weak** (one side is only a claim, genes or a model) or **genuine** (unexplained). Range, context, weak and genuine pairs stay ± in the matrix, so the cup model scores them 0.

| Topic | Source A | Source B | Likely reason |
|---|---|---|---|
| Catechins after leafhopper feeding | ↓ EGCG, ↓ total polyphenols with damage (scott2020, 4 days) | ↑ flavanols incl. EGCG (zhao2020, 3 weeks) | Feeding duration; different measures of herbivory |
| Theanine after leafhopper feeding | ↓ with total amino acids −59 % (zhao2020, measured) | ↑ "boosts biosynthesis" (kanu2025, review claim, no data) | Trust the measurement; the review claim is unsupported |
| Season of peak theanine | Spring: summer ×0.55–0.56 (gong2020, zhu2023, HPLC); spring peak around late March (li2019-th); autumn ×0.10 (gong2020) | Fall, in 7 of 9 cultivars in Mississippi (zhang2020) | **Spring vs summer settled** (harvest.md HV1). Spring vs autumn: **context**, leaning spring in every Chinese series; climate, and how coarse the autumn shoot is (HV2) |
| Summer → caffeine | Up (zhang2020; ye2022 +13 to +33 %) | −10 % in 42 paired commercial black teas (liu2023-yh9); no change (gong2020) | **Genuine:** perhaps cultivar or black-tea processing of commercial samples; no further open-access study found |
| Autumn → aroma | Fewer floral compounds, −25 to −31 % total volatiles (huang2025, yin2022) | More volatiles, higher aroma score in autumn Tieguanyin (zheng2025) | **Context:** tea type; oolong making from dry-season leaf |
| Autumn → caffeine, polyphenols | +32 to +35 % caffeine in August white buds (huang2025) | Lower in Sep–Oct white teas (zhang2022-wt) | **Context:** the month of the "autumn" pick |
| Coarse plucking → bitterness | Derived: less bitter (caffeine ×0.6, aaqil2023) | Panels: bud + 2 more bitter and astringent than bud + 1 (liu2026-tender, hu2026) | Polyphenols peak in bud + 1–2; aroma and theaflavin losses drive the tasters' marks |
| Machine harvesting | ≥ 50 % metabolite losses, 66 % low grade (zhou2024-mech, reciprocating cutter) | −1 to −3 % catechins with hand-held shears (aaqil2023, citing 1998) | Selectivity of the tool, not mechanisation as such |
| Tree age → amino acids, theanine, caffeine | Higher (yang2022 +22 %; long2024; wei2026); caffeine +6 to +9 % (yang2022, fang2025-at) | Lower (shi2025, another species; yue2022 −40 % in one cultivar); caffeine −19 % (long2024); hump at 10–20 yr (zhang2026) | **Context:** age tangled with genotype, pruning, soil and altitude |
| Catechins under light | Shade ↓ catechins (niu2025) | Moderate light (250) > high light (550) for catechins (xiang2021) | Response is hump-shaped: dropping from photoinhibiting light raises catechins, deep shade lowers them |
| Taste of blister-blight tea | Sweeter, less bitter (han2024 panel) | "Obvious bitter" made tea (older studies cited in han2024) | Processing and infection stage; sugars likely below taste threshold (zhong2023) |
| Drought → catechins, caffeine | ↓ 30–39 % (wang2016-dr, severe lab drought); least caffeine at low water (ahmed2014b) | ↑ up to 2× in the field spring crop vs the monsoon crop (ahmed2014a) | **Range:** mild vs severe. ahmed2014a and ahmed2014b had each been counted on both the drought and the rain edge; each now sits on the edge that matches its contrast |
| Frost risk under warming | Frost days −2.7 d/decade (wang2021b, China) | Frost risk ↑ in hill gardens (kimura2021, Japan) | **Context:** earlier bud break; region and elevation decide |
| Altitude → catechins | −50 % over 170–1,600 m (chen2014-alt); lowest at the top (ren2025-alt, chen2026-lsy); wu2025 (review) | ↑ +11 % (su2019, Lu'an); mid-elevation peaks (ren2025-alt; chen2026-lsy, second pick) | **Leaning ↓** (scored −0.5): over > 1,000 m catechins fall; over a few hundred metres they can peak |
| Old gardens | Soil sickness, fewer amino acids (arafat2020, 15–30 yr, intensive) | Richer soil, more amino acids (yang2022, > 100 yr, natural) | Management, not age |
| EGCG under blister blight | −35 % (han2024, field) | ↑ (zhang2024 review citing Mur 2015) | Infection stage; Mur 2015 paywalled |
| Your example "shade → more chlorophyll → thicker leaves" | Shade → more chlorophyll: supported (niu2025, xiang2025) | Thicker leaves under shade: no tea source read supports it. Terashima 2001 (unread) is titled "Why are sun leaves thicker than shade leaves?" | Probably reversed; needs the unretrieved papers (see leaf-structure.md) |
| Mineral water → bitterness | Less bitter, sweeter, flatter (franks2019 and ma2024 panels) | More bitter and astringent (bai2023, electronic tongue) | Human panels vs sensors; salts register on the sensors |
| Mineral water → infusion colour | Darker (franks2019, ma2024) | Brightest of 5 waters (bai2023) | "Mineral water" varies widely in composition |
| Your example "high Mg → sweeter" | Sweeter with mineral-rich tap water (franks2019 panel), via about half the EGCG | High Ca lowers sweetness and freshness (Yin 2014, cited in bai2023) | No open-access study isolates Mg; the sweetness comes from less bitterness |
| EGCG, Assam vs China type | +51 % (sabhapondit2012, one Indian garden) | No difference (yu2020, 136 Chinese accessions) | **Context:** Indian Assam clones vs Chinese var. assamica; one site vs many |
| Theobromine and bitterness | Not needed to explain bitterness (ye2025) | Caffeine-free wild tea was the most bitter (zeng2022) | **Context:** theobromine matters only when it is abundant and caffeine absent; other bitter compounds in wild relatives |
| Your example "var. sinensis vs var. assamica" | Assam type: +47 % catechins, flavonol glycosides ×2.5–9 (sabhapondit2012, yu2020) | No difference in caffeine or theanine (yu2020, huang2023) | The difference is in flavonoids, not in caffeine |
| Your example "hard water + iron → darker" | Darker with alkaline, mineral-rich water (cabrera2021, ma2024; r = −0.91 to −0.98) | Iron and colour: no open-access data | The darkening is real; the iron part is unverified |
| Theanine during withering | −23 % (chen2020-wi, black tea); −54 % in 24 h, none in shoots kept in water (cheng2022-wrky) | ×1.16 (shan2023, short green-tea spread) | **Context**, leaning ↓: water loss drives the breakdown |
| Withering → better tea | Expert score +5.6 points (ntezimana2021) | Consumers: no difference (same study) | Trained vs untrained tasters |
| Your example "oxidation → briskness" | Theaflavins give liquor brightness (zhu2022-fe, R² > 0.7) | Theaflavin taste only a cited claim (li2023-six) | No open-access taste threshold |
| Theanine + caffeine at tea doses | Better attention (payne2025, ~82 + 89 mg) | Theanine cancels caffeine's gains (dodd2015, 50 + 75 mg) | **Context:** dose, ratio, small samples |
| Tea → iron | −61 to −72 % absorption with black tea in one meal (delimont2017) | Ferritin only −10 to −15 % at ≥ 3 cups/day, deficiency n.s. (nanri2023) | Adaptation; tea often drunk between meals |
| Pile fermentation → soluble sugars | ×2.2 (wang2023-pe) | Down in all four lines (chen2026-rp) | **Context:** fungal cell-wall enzymes release sugar; microbes consume it |
| Pile fermentation → theaflavins, thearubigins | Rise, then fall: peak at day 7 (ma2017-ss); lower at the end (wang2023-pe) | Higher at the end in four lines (chen2026-rp) | **Range (time):** they turn into theabrownins as the pile runs on |
| Stems → caffeine | Richest part of the shoot (paiva2020, Azores) | About half the leaf level (huang2024-stem, zhang2022-stem, wu2023-kucha) | **Leaning ↓:** keeping stems lowers the made tea's caffeine by 14 % (huang2024-stem) |
| Warmth → catechins | ↑ at 30/27 °C for 2 days (liu2022-env, review) | −4 to −12 % for +2–4 °C at equal light (zhang2014-sh); 3 of 4 studies ↓ (ahmed2019) | **Leaning ↓:** summer's catechin rise is light, not heat |
| Drought → aroma | Linalool, geraniol ↑ (wu2025, review) | Linalool −5 to −50 %, green notes ↓, linalool oxides ↑ after a mild field drought (liu2024-md) | **Context**, leaning ↓: the terpene mix shifts; cultivars differ tenfold |
| ABA and bud break | ABA holds buds dormant (hao2017, cited) | More ABA in bursting buds (tang2023) | **Resolved:** tang2023 measured ABA content while ABA signalling was switched off; sprouting tracked the zeatin:ABA ratio |
| Flavonol glycosides in Assam type | ×2.5–9 higher (yu2020) | Absent (older work cited in sabhapondit2012) | **Resolved:** only yu2020 measured them; the cited claim is no longer scored |
| Ripe pu-erh ageing → bitterness | Falls (bo2026-9y, zheng2026-ra panels) | Rises at 10–15 yr (li2026-rs, electronic tongue) | Panel vs sensor |
| Is older tea better? | Scores rise to 9 yr (raw) and 15–30 yr (ripe) | Dip at 3–5 yr (xu2025-raw); Kejia worse at 20 than 10 yr (wu2026-kj); umami lost after 15 yr | Ageing follows a hump |
| Where oolong's taste forms | Tossing (li2023-six; hu2023-jgy) | Fixing, in Tieguanyin (li2024-tgy) | Cultivar: Tieguanyin reacts more to heat, Jinguanyin to tossing |
| Sweetness after roasting oolong | Panel: sweet aftertaste rises (cao2021-roast) | Derived cup effect: less sweet (low negative), because amino acids are destroyed | Roast products (gallic acid, Maillard compounds) are not in the compound weights |
| Ya Shi Xiang's aroma family | Huangzhixiang (gardenia) | Xingrenxiang (almond) | The same paper states both (zheng2024-dc) |
