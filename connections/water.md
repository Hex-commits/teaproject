# Brewing Water: Hardness, Alkalinity, Minerals and Iron

The last step of tea processing happens in the kitchen. The same leaf brewed in two different waters can give two different cups, and the effect is largest for green tea. The brief in `Notes.md` proposed two chains:

- "High magnesium → sweeter tea": **partly supported, but not through magnesium itself.** Mineral-rich water extracts about half the EGCG, and a less bitter green tea is tasted as sweeter. No open-access study isolates magnesium.
- "Harder water with iron → darker tea": **the darkening is well supported**, driven mainly by alkalinity (bicarbonate) and minerals that let catechins oxidise to brown pigments. **The iron part is not measured** in any open-access source; the only iron data concern aroma.

Only open-access sources were used. See [README.md](README.md) for the legend.

## At a glance

| # | Chain | Size of effect | What it means qualitatively |
|---|---|---|---|
| WA1 | Hard / alkaline / mineral-rich water → catechins ↓ (×2.4–2.9), EGCG ↓ (×2–5) | **Strong** | Green and oolong teas come out much less bitter and astringent, and also thinner and flatter |
| WA2 | Alkalinity and minerals → browning | **Strong** | Green tea turns from yellow-green to brown within minutes to hours |
| WA3 | Tap water → haze (green tea +145 NTU, black tea +80 NTU vs bottled or deionised) and a surface film of polyphenol–ion complexes | **Strong** | Cloudy liquor and the shiny "scum"; on green tea the film is most visible in soft to moderate water and brittle in hard water |
| WA4 | Minerals and pH → aroma: best at moderate levels | **∩ (hump)** | Very pure water and very mineral water both give weaker aroma; about 30 mg/L calcium and pH ~6.5 did best |
| WA5 | Iron → aroma (hump), fewer green notes (claim) | **Sig.** / claimed | A trace of iron slightly raised aroma; more lowered it. No colour data |
| WA6 | Consumers: tap-water green tea less bitter, sweeter, better liked | **Sig.** (103 panelists) | Purified water gives the "healthier" cup (2× EGCG) but a more bitter one |

---

## WA1. Hard water → fewer catechins in the cup

```
Bicarbonate (alkalinity) --[pH ↑]--> autoxidation of EGC and EGCG (the gallyl catechins) --> lost to brown polymers
Ca²⁺, Mg²⁺, dissolved solids --[↓ extraction]--> catechins stay in the leaf (Ca binds pectin in cell walls)
   --> EGCG in the cup ×2 to ×5 lower --> much less bitterness and astringency
```

| Link | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| Very hard vs very soft water → total catechins | ↓ | 164.6 → 67.5 mg/cup, **×2.4 lower** | Synthetic freshwater 21–338 ppm CaCO₃ (pH 7.2–8.3); US green tea bags, 70 °C, 3 min | cabrera2021, Fig 3 |
| → EGCG, EGC | ↓ | **×3.2**, **×3.1** lower | same | cabrera2021, Fig 3 |
| → ECG, EC | ↓ | ×1.7, ×1.4 lower | same | cabrera2021, Fig 3 |
| → GC, C | ≈ | unchanged | same | cabrera2021 |
| Bicarbonate alone (pH 7.4) vs Ca/Mg salts alone (pH 5.5) | — | Bicarbonate reproduces the EGC/EGCG loss and browning; salts alone do not brown and only slightly lower extraction | same | cabrera2021, Fig 4–5 |
| Decay in the cup | ↓ | About **3 mg EGC and 2 mg EGCG lost per hour** per cup in very hard water | same | cabrera2021, Fig 5b |
| Tap vs bottled or deionised water → EGCG | ↓ | **About half** (log2 ≈ −1) | Ithaca tap water: Ca 53.6, Mg 9.5, Na 20.9 mg/L vs bottled Ca 8.0, Mg 1.4; Zhejiang green tea, 80 °C, 3 min | franks2019, Fig 2, Table 1 |
| High-mineral water → oolong catechins | ↓ | Light-scented Tieguanyin 288 → 100 mg/L (**×2.9**); EGCG 131 → 27 mg/L (**−79 %**) | Fiji mineral water (300 µS/cm, pH > 7.5) vs pure, spring and natural water; 1:50, boiling, 6 min | ma2024, Table 1 |
| Water pH and conductivity vs EGCG | r < 0 | **r = −0.951** (boiled pH), **−0.997** (conductivity) | same | ma2024 |
| Black tea EGCG | ≈ | No difference with water type (little EGCG left after oxidation) | same as franks2019 | franks2019, Fig 2C |

**Tier:** A.

---

## WA2. Hard water → darker, browner tea

| Link | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| Alkalinity → browning | ↑ | Green tea goes yellow-green → dark brown; starts once tea pH > **6.3** and hardness > **42 ppm** CaCO₃ | as WA1 | cabrera2021, Fig 2 |
| Boiling raises water pH | ↑ | **+0.5 to +1.0** pH units (CO₂ lost); +0.78 on average | — | cabrera2021, Table 3; ma2024 |
| Water pH / conductivity → infusion lightness L* | ↓ | **r = −0.911** / **−0.978** | Tieguanyin oolong | ma2024 |
| Tap water → darker green and black tea | ↓ L* | Sig.; panelists saw the colour differences | as WA1 | franks2019, Fig 1 |
| Mineral water vs tap water (Hefei) | mixed | Mineral water gave the *brightest* green tea, tap water the darkest | 5 Chinese waters | bai2023, Fig 4B |

**Iron:** no open-access study measured iron and infusion colour. Iron–polyphenol complexes are known chemistry, but in this project the "iron → darker" link stays **unverified**.
**Tier:** A.

---

## WA3. Tap water → haze and surface film (scum)

| Link | Magnitude | Source |
|---|---|---|
| Tap water → turbidity | Green tea about **+145 NTU**, black tea about **+80 NTU** vs bottled or deionised | franks2019, Fig 1B |
| Ca²⁺ > 40 mg/L precipitates with oxalic acid → turbid tea | Threshold (cited Xu 2013) | ma2024 §3.3.2 |
| Tea film (scum) | Polyphenols complexed with ions from tap water; green tea forms more visible films in soft/moderate water; hard water makes green-tea films **brittle** (break at strains an order of magnitude lower); black-tea film ~**20 nm** thick at all hardnesses; rooibos forms none; milk β-casein makes the film more resilient | giacomin2023 |

**Tier:** A.

---

## WA4. Aroma: moderate minerals are best

| Link | Magnitude | Conditions | Source |
|---|---|---|---|
| Ca²⁺ 0 → 30 mg/L → total aroma | 192.7 → **297.5 mg/L (+54 %)**; lower again above 30 | Green tea, CaCl₂ added to distilled water | bai2023, Fig 6B |
| Water pH 4.5 → 6.5 → 7.5 | Aroma lowest at 4.5 (121.9 mg/L), highest at 6.5, lower at 7.5 | same | bai2023, Fig 6C |
| Very mineral water (Ca 63 mg/L) vs natural drinking water | 32.2 vs 86.7 mg/L (**−63 %**) | 5 commercial waters | bai2023, Fig 5 |
| Oolong: natural water vs pure water | 316.7 vs 215.7 µg/L (pure water **−32 %**); floral nerolidol, benzeneacetaldehyde, ionones highest in moderate waters | 4 waters | ma2024, Fig 4B |
| Hardness 105 vs 252 ppm CaCO₃ | The **smallest** effect of all brewing factors (temperature and leaf size mattered more); only visible at 2 min | Black tea, PTR-ToF-MS headspace | sanchez2020 |

**Tier:** A.

---

## WA5. Iron

| Link | Magnitude | Source |
|---|---|---|
| Fe³⁺ 0.1 mg/L → total aroma | Highest of all Fe levels; 0.2–0.4 mg/L progressively lower; more kinds of volatiles appear | bai2023, Fig 6A |
| Fe²⁺ → loss of green, grassy volatiles | Claimed (Gao 2021, cited) | bai2023; ma2024 |
| 2–4 µM Fe²⁺ (0.11–0.22 mg/L, below the 0.3 mg/L drinking-water limit) + 40 min at 100 °C → aroma score | 7.0 → 6.5 → **5.5** ('slightly dull' → 'dull'); without catechins Fe²⁺ had no effect | gao2021-fe, Tables 1, 3 (heat sterilisation of a 1:100 green-tea infusion) |
| → green volatiles vs heat alone | (Z)-3-hexenyl hexanoate 1.27 → 0.79 and butanoate 1.22 → 0.76 (**−38 %**); trans-3-hexenol −18 %; 11 volatiles, mostly green, fell further; 9 new ones (fruity, minty, woody) appeared | gao2021-fe, Table 5 |
| → catechins vs heat alone | Total 1,050 → 998 µg/mL (**−5 %**); EGCG 582 → 561 (−4 %); H₂O₂ rose with Fe²⁺ | gao2021-fe, Table 2, Fig 2 |
| Iron in typical waters | 0.05 mg/L in all three waters tested | franks2019, Table 1 |

Mechanism (gao2021-fe): Fe²⁺ speeds catechin breakdown, which makes H₂O₂; Fe²⁺ and H₂O₂ together (Fenton chemistry) destroy aroma compounds.
**Cup relevance:** low for a freshly brewed cup (minutes, not 40 min at 100 °C); high for bottled tea and for tea kept hot.
**Tier:** A / B / C.

---

## WA6. What drinkers noticed

| Finding | Source |
|---|---|
| 103 regular tea drinkers: green tea in tap water rated **far less bitter**, **sweeter** and **better liked** than in bottled or deionised water; no difference in astringency, sourness or vegetal note | franks2019, Fig 4 |
| Black tea: no difference in liking or taste; tap water tasted **earthier** | franks2019, Fig 3 |
| Tieguanyin: mountain-spring and natural water scored most mellow, brisk, sweet-aftertaste; high-mineral water "flat taste, turbid aroma" | ma2024, Fig 2A (6 trained panelists) |
| Electronic tongue: green tea in mineral water gave **higher** sourness, bitterness, astringency, umami and saltiness sensor responses | bai2023, Fig 4A |

**Why tap water tastes sweeter:** less EGCG means less bitterness, and bitterness suppresses sweetness in a mixture (franks2019). This is the same mechanism the project found for blister-blight tea (fungal-disease.md FG3): sweetness shows when bitterness drops, even without more sugar.

---

## Cross-theme links

1. **Water can undo terroir.** A garden or cultivar that doubles EGCG (shade.md, terroir.md) can lose that difference in one hard-water brew: alkaline water removes ×2–5 of the EGCG in the cup (WA1). (Tier D)
2. **The browning chemistry is the same as in black-tea processing.** Oxidation of EGC and EGCG to brown polymers happens in the fermenting leaf (processing) and, without enzymes, in an alkaline cup (WA2). (Tier C)
3. **Aroma is a hump again.** Like temperature (drought-heat.md) and soil pH (terroir.md), water minerals and pH have an optimum in the middle (WA4). (Tier D)

---

## Open conflicts between sources

| Topic | Source A | Source B | Likely reason |
|---|---|---|---|
| Mineral water → bitterness | Less bitter, flatter (franks2019 panel; ma2024 panel; catechins ↓) | Higher bitterness and astringency sensor responses (bai2023, e-tongue) | E-tongue vs human panels; salts can register on bitterness sensors |
| Water type → catechins | Lower with tap / mineral water (cabrera2021, franks2019, ma2024) | Higher EGCG with alkaline tap water (Zhou et al., cited in cabrera2021) | Water composition differs by region; extraction vs degradation balance |
| Ca²⁺ → caffeine and EGCG extraction | Rise with Ca (Yin 2014, cited in bai2023) | Fall with hardness (cabrera2021) | Instant-tea model vs leaf brewing |
| Mineral water → colour | Darker (franks2019, ma2024) | Brightest (bai2023, Chinese mineral water) | Which waters count as "mineral" differ widely |

---

## Not retrieved

- **dlugaszek2024** (*European Food Research and Technology*, open access, Springer blocked): elemental composition of green tea infusions by brewing method.

---

## Sources

- **cabrera2021**: Cabrera, M., Taher, F., Llantada, A., Do, Q., Sapp, T., & Sommerhalter, M. (2021). Effect of Water Hardness on Catechin and Caffeine Content in Green Tea Infusions. *Molecules*, *26*(12), 3485. https://doi.org/10.3390/molecules26123485
- **franks2019**: Franks, M., Lawrence, P., Abbaspourrad, A., & Dando, R. (2019). The Influence of Water Composition on Flavor and Nutrient Extraction in Green and Black Tea. *Nutrients*, *11*(1), 80. https://doi.org/10.3390/nu11010080
- **bai2023**: Bai, F., Chen, G., Niu, H., Zhu, H., Huang, Y., Zhao, M., Hou, R., Peng, C., Li, H., Wan, X., & Cai, H. (2023). The types of brewing water affect tea infusion flavor by changing the tea mineral dissolution. *Food Chemistry: X*, *18*, 100681. https://doi.org/10.1016/j.fochx.2023.100681
- **ma2024**: Ma, Y. Y., Wang, J. Q., Gao, Y., Cao, Q. Q., Wang, F., Chen, J. X., Feng, Z. H., Yin, J. F., & Xu, Y. Q. (2024). Effect of the type of brewing water on the sensory and physicochemical properties of light-scented and strong-scented Tieguanyin oolong teas. *Food Chemistry: X*, *21*, 101099. https://doi.org/10.1016/j.fochx.2023.101099
- **sanchez2020**: Sánchez‐López, J. A., Yener, S., Smrke, S., Märk, T. D., Bonn, G., Zimmermann, R., Biasioli, F., & Yeretzian, C. (2020). Extraction kinetics of tea aroma compounds as a function brewing temperature, leaf size and water hardness. *Flavour and Fragrance Journal*, *35*(4), 365-375. https://doi.org/10.1002/ffj.3571
- **gao2021-fe**: Gao, Y., Wang, J. Q., Chen, J. X., Wang, F., Chen, G. S., Yin, J. F., & Xu, Y. Q. (2021). Effect of ferrous ion on heat-induced aroma deterioration of green tea infusion. *Molecules*, *26*(14), 4255. https://doi.org/10.3390/molecules26144255
- **giacomin2023**: Giacomin, C. E., Chen, R. Y., Hack, E., & Fischer, P. (2023). Tea film formation in artificial tap water. *Soft Matter*, *19*(31), 5967-5977. https://doi.org/10.1039/d3sm00169e
