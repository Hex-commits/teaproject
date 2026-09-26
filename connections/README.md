# Connections — Biological Themes (incl. Fungal Disease, Frost, Drought, Heat and Terroir)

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

## Open conflicts between sources

| Topic | Source A | Source B | Likely reason |
|---|---|---|---|
| Catechins after leafhopper feeding | ↓ EGCG, ↓ total polyphenols with damage (scott2020, 4 days) | ↑ flavanols incl. EGCG (zhao2020, 3 weeks) | Feeding duration; different measures of herbivory |
| Theanine after leafhopper feeding | ↓ with total amino acids −59 % (zhao2020, measured) | ↑ "boosts biosynthesis" (kanu2025, review claim, no data) | Trust the measurement; the review claim is unsupported |
| Season of peak theanine | Spring (wu2025, review) | Fall, in 7 of 9 cultivars in Mississippi (zhang2020) | Climate and cultivar; young plants in a non-traditional region |
| Catechins under light | Shade ↓ catechins (niu2025) | Moderate light (250) > high light (550) for catechins (xiang2021) | Response is hump-shaped: dropping from photoinhibiting light raises catechins, deep shade lowers them |
| Taste of blister-blight tea | Sweeter, less bitter (han2024 panel) | "Obvious bitter" made tea (older studies cited in han2024) | Processing and infection stage; sugars likely below taste threshold (zhong2023) |
| Drought → catechins, caffeine | ↓ 30–39 % (wang2016-dr, severe lab drought) | ↑ up to 2× (ahmed2014a, field spring drought) | Mild vs severe drought |
| Frost risk under warming | Frost days −2.7 d/decade (wang2021b, China) | Frost risk ↑ in hill gardens (kimura2021, Japan) | Earlier bud break |
| Altitude → catechins | ↓ (wu2025, review) | ↑ +11 % (su2019, Lu'an) | Altitude confounded with temperature, soil and cultivar |
| Old gardens | Soil sickness, fewer amino acids (arafat2020, 15–30 yr, intensive) | Richer soil, more amino acids (yang2022, > 100 yr, natural) | Management, not age |
| EGCG under blister blight | −35 % (han2024, field) | ↑ (zhang2024 review citing Mur 2015) | Infection stage; Mur 2015 paywalled |
| Your example "shade → more chlorophyll → thicker leaves" | Shade → more chlorophyll: supported (niu2025, xiang2025) | Thicker leaves under shade: no tea source read supports it. Terashima 2001 (unread) is titled "Why are sun leaves thicker than shade leaves?" | Probably reversed; needs the unretrieved papers (see leaf-structure.md) |
