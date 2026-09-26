# Connections — Biological Themes

Correlation chains built from the papers in `sources/downloads/`. Every link names its source, where in the paper the evidence sits, and how big the effect is.

| File | Theme |
|---|---|
| [bug-bitten.md](bug-bitten.md) | Leafhopper feeding (bug-bitten leaves): aroma, chemistry, defence |
| [shade.md](shade.md) | Shaded leaves: pigments, taste compounds, photosynthesis |
| [leaf-structure.md](leaf-structure.md) | Thick leaves / leaf anatomy |
| [flush-order.md](flush-order.md) | Which parts flush first and last; bud dormancy; leaf-position chemistry |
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

## Open conflicts between sources

| Topic | Source A | Source B | Likely reason |
|---|---|---|---|
| Catechins after leafhopper feeding | ↓ EGCG, ↓ total polyphenols with damage (scott2020, 4 days) | ↑ flavanols incl. EGCG (zhao2020, 3 weeks) | Feeding duration; different measures of herbivory |
| Theanine after leafhopper feeding | ↓ with total amino acids −59 % (zhao2020, measured) | ↑ "boosts biosynthesis" (kanu2025, review claim, no data) | Trust the measurement; the review claim is unsupported |
| Season of peak theanine | Spring (wu2025, review) | Fall, in 7 of 9 cultivars in Mississippi (zhang2020) | Climate and cultivar; young plants in a non-traditional region |
| Catechins under light | Shade ↓ catechins (niu2025) | Moderate light (250) > high light (550) for catechins (xiang2021) | Response is hump-shaped: dropping from photoinhibiting light raises catechins, deep shade lowers them |
| Your example "shade → more chlorophyll → thicker leaves" | Shade → more chlorophyll: supported (niu2025, xiang2025) | Thicker leaves under shade: no tea source read supports it. Terashima 2001 (unread) is titled "Why are sun leaves thicker than shade leaves?" | Probably reversed; needs the unretrieved papers (see leaf-structure.md) |
