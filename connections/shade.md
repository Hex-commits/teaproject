# Shaded Leaves

See [README.md](README.md) for the legend.

**Background:** tea evolved as a rainforest understorey plant. Its whole photosynthetic machinery is shade-adapted. Maximum photosynthesis is only 2–14 µmol CO₂ m⁻² s⁻¹, against 20–40 for most tropical plants (decosta2007, "Photoinhibition and shade adaptation").

## At a glance

| # | Chain | Size of effect | What it means qualitatively |
|---|---|---|---|
| S1 | Shade → chlorophyll ↑, a/b ratio 3.5 → 2.5 in made tea | **Sig.** within 5 days | Darker, bluer-green leaves; greener infusion (matcha / gyokuro look); the low a/b ratio marks shade-grown tea |
| S2 | Shade → theanine, amino acids ↑ | **Sig.** within 5 days | More umami, brothy sweetness |
| S3 | Shade → catechins, flavonol glycosides ↓ | **Sig.** | Less bitter and astringent; smoother mouthfeel |
| S4 | Light → catechins hump-shaped in cuttings under chamber light (peak at 250, lower at 150 and 550 µmol m⁻² s⁻¹) | **Strong** (EGC +99 %) but **weak** for EGCG/total (+13–15 %), 250 vs 550 µmol m⁻² s⁻¹ | Under chamber light, the strongest and the weakest level both lowered catechins; field sun was not tested |
| S5 | Photosynthesis → EGCG | **Strong** relationship (R² ≈ 0.9) | Well-photosynthesising leaves make more of the main astringent/health catechin |
| S6 | Shade → less photoinhibition, leaves 10–12 °C cooler → photosynthesis stays near its 20–35 °C optimum | **Strong** | Healthier leaves in hot, sunny lowlands; unnecessary in cool highlands. Best at 30–40 % shade |
| S7 | Shade → caffeine ↑ | **Sig.** | Slightly more bitter and stimulating, partly offsetting S3 |
| S8 | Shade → aroma precursors ↑ | **Sig.** | More potential for fresh, floral, "seaweed" aroma after processing |
| S9 | Low-chlorophyll cultivars → theanine ↑, catechins ↓ | **Strong** (theanine ≥ 3 % in top cultivars) | Pale leaves taste like shaded tea without shading, but have weaker aroma |
| S10 | UV removed → catechins ↓ | **Sig.** | Part of shade's softening comes from cutting UV, not just light |
| S11 | New flush shades old leaves | **Strong** (light to ~10 %, photosynthesis −44 %) | Old leaves stop mattering by harvest; the flush feeds itself |
| S12 | Altitude, intercropping | **Strong** (review figures) | High gardens: sweeter, more aromatic, less bitter. Tree intercropping raised amino acids *and* catechins (richer soil confounds it), so fuller rather than milder |

---

## Your example chain, checked against the sources

```
Shaded plants --> more chlorophyll --> thicker leaves --> sweeter taste, more robust
```

| Link | Verdict | Evidence |
|---|---|---|
| Shade → more chlorophyll | **Supported** | S1 below (niu2025, xiang2025, xiang2021) |
| More chlorophyll → thicker leaves | **Not supported by anything read.** Probably reversed | No tea paper read measures thickness under shade. General plant physiology (Terashima 2001, *unread*, titled "Why are sun leaves thicker than shade leaves?") points the other way. See leaf-structure.md |
| → sweeter taste | **Supported, but by a different route**: shade raises theanine and lowers catechins (S2, S3). Leaf thickness plays no part | niu2025 |
| → more robust | **No evidence found.** Shade *does* cut photoinhibition and leaf temperature (S6), so it is less stressed under strong sun | decosta2007 |

A chain the sources do support:

```
Shade --> chlorophyll ↑ (darker green leaves)
      --> theanine & free amino acids ↑ ---\
      --> catechins ↓, flavonol glycosides ↓ -+--> less bitter/astringent, more umami/sweet ("sweeter")
      --> caffeine ↑ (more bitterness from this one)
```

---

## S1. Shade → chlorophyll ↑ → darker green leaves

| Link | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| 85 % black shade net → chlorophyll a & b | ↑ | Sig. (p < 0.05) | Field, 10-yr-old 'Lifeng', Hangzhou, **5 days** of shade at 1 bud + 1 leaf | niu2025, Fig. 1C |
| → chlorophyll a/b ratio | ↓ | Sig. | same | niu2025, Fig. 1C |
| Clear plastic film (little shade, blocks UV) → chlorophyll | ≠ | n.s. | same | niu2025, Fig. 1C |
| Lower light → pigments (Chl a, b, carotenoids) | ↑ | Low light > moderate > high; "greener leaves under low light" | 'Huangdan' cuttings, climate chamber, 150/250/350 µmol m⁻² s⁻¹ | xiang2025, Fig. 1A–B |
| 150 & 250 vs 450 & 550 µmol → pigments | ↑ | Sig. | 'Huangdan', phytotron | xiang2021, Fig. 2B |
| Shade-grown vs sun-grown made tea → chlorophyll a/b ratio | ↓ | **≈ 2.5** (matcha, gyokuro) vs **≈ 3.5** (other green teas), p < 0.05; matcha also had the most intact chlorophylls a and b | 6 commercial green teas, HPLC–MS² | herrera2022, Fig 2 |

**Tier:** A / B. The a/b ratio is used to authenticate matcha (herrera2022); no source links the ratio itself to colour or taste, so it stays a marker of shading. A lower a/b ratio means relatively more chlorophyll b, which harvests light. This is the classic shade-leaf adjustment.

---

## S2. Shade → theanine and free amino acids ↑ → umami / sweetness

```
Shade --> theanine-making genes (TS, GS, GOGAT, GDH) ↑ + theanine transporters (AAP1/2/4, root → shoot) ↑ --> theanine, Glu, Asp, Ser, Thr, Arg ↑ in the young shoot
```

| Link | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| 85 % shade → total free amino acids | ↑ | Sig. | as S1 | niu2025, Fig. 2 |
| 85 % shade → L-theanine (+ Asp, Thr, Ser, Glu, Leu, His, Lys, Arg) | ↑ | Sig. | as S1 | niu2025, Fig. S1 |
| Shade → theanine synthesis & AAP transporter genes | ↑ | Sig. (RNA-seq, qPCR) | as S1 | niu2025, §3.5 |
| Moderate light → lower phenol : amino acid ratio ("freshness") | ↓ ratio | Claimed | — | wu2025 §3.2.2 (C) |

**Mechanism dispute:** niu2025 argues the gain comes from *new synthesis and transport*. Chen 2017 (cited there) argued it comes from chloroplast proteins breaking down. The difference may be shade duration (5 days vs 2 weeks).
**Context:** theanine is made mainly in the roots and moved to young shoots (wu2025 §2.5; fu2024). It is > 60 % of free amino acids and 1–2 % of leaf dry weight (fan2024 §1).
**Tier:** B.

---

## S3. Shade → catechins and flavonol glycosides ↓ → less bitter and astringent

```
Shade --> light-signal genes UVR8, COP1, HY5, MYB12, MYB1 ↓ ; PIF3 ↑ --> repressors MYB4, MYB7 ↑ --> CHS, F3'H, DFR, LAR, ANS, ANR, SCPL mostly ↓ --> all 8 catechins ↓, total polyphenols ↓, flavonol glycosides ↓
```

| Link | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| 85 % shade → total polyphenols, 8 catechins, total catechins | ↓ | Sig. | as S1 | niu2025, Fig. 2 |
| Shade → quercetin, myricetin, kaempferol glycosides | ↓ | Sig. (metabolomics) | as S1 | niu2025, §3.3 |
| Flavonol glycosides → more caffeine bitterness | ↑ | Claimed (Scharbert & Hofmann 2005) | — | niu2025 |

**Taste logic (niu2025):** catechins and caffeine are bitter and astringent. Amino acids are umami. Removing catechins and flavonol glycosides while adding amino acids gives the milder, sweeter profile of shaded green tea.
**Tier:** B.

---

## S4. Light intensity → catechins: hump-shaped, not a straight line

```
Light: 150 --> 250 (max) --> 350 --> 450 --> 550 (min) µmol m⁻² s⁻¹
Catechins:  lower    HIGHEST    high     lower    LOWEST
```

| Link (250 vs 550 µmol) | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| EGC | ↑ | **+98.9 %** | 'Huangdan' 1-yr cuttings, phytotron, same temperature/humidity | xiang2021, Results & Fig. 1 |
| Total non-esterified catechins | ↑ | **+74.7 %** | same | xiang2021 |
| Gallic acid | ↑ | **+16.2 %** | same | xiang2021 |
| EGCG | ↑ | **+14.5 %** | same | xiang2021 |
| Total catechins | ↑ | **+13.0 %** | same | xiang2021 |
| 150 µmol (lowest) vs 250 | ↓ | Lower (figure) | same | xiang2021, Fig. 1 |

**Meaning:** "shade lowers catechins" (S3) is true relative to the optimum. But when light is so strong that photosynthesis is inhibited (550 here), moderate shading *raises* catechins. At 150 µmol, buds also turned more purple (anthocyanins drawing off catechin building blocks).
**Tier:** A.

---

## S5. Light → photosynthetic capacity → carbon supply → EGCG

```
Light (optimal) --> photosystem genes (psbA–D, GLK1) ↑ --> net photosynthesis ↑ --> carbon (PEP) + catechin genes ↑ --> EGC + gallic acid --[SCPL]--> EGCG
```

| Link | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| 250 vs 550 µmol → net photosynthesis | ↑ | **+130.5 %** | as S4 | xiang2021, Fig. 2 |
| → transpiration | ↑ | **+53.9 %** | as S4 | xiang2021 |
| → electron transport rate | ↑ | **+8.1 %** | as S4 | xiang2021 |
| Photosynthetic capacity ↔ EGCG | + | Surface-model **R² = 91.2 %**; multiple regression R² > 70 %; ROC accuracy 81 % | 'Huangdan', climate chamber, 15–35 °C, 40–90 % air humidity, light 150–350 | xiang2025, Fig. 3 |
| Photosynthesis ↔ esterified vs non-esterified catechins | opposite signs | Correlation | same | xiang2025, §Correlation |

**Tier:** A (xiang2021), B (xiang2025). Both use young cuttings in chambers, not field bushes.

---

## S6. Shade → less photoinhibition, cooler leaves (why tea tolerates / likes partial shade)

| Link | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| Shade (150) vs full light (650 µmol PAR) → photosynthesis, stomatal opening, quantum yield | ↑ | "Consistently higher" | 5-month seedlings, cabinets | decosta2007, citing Mohotti 2000 |
| Light > **1,400–1,500 µmol** → photoinhibition | ↓ | Onset threshold | Field | decosta2007, citing Smith 1993, Mohotti & Lawlor 2002 |
| Nitrogen ≥ 375 kg N/ha/yr → no photoinhibition up to 2,000 µmol | protective | — | Field | decosta2007 |
| Shade → midday leaf temperature | ↓ | **−10 to −12 °C** | Drought-susceptible clone | decosta2007, citing Gee 1982 |
| Full-sun leaf temperature vs air | ↑ | **+2 to +12 °C** | Field | decosta2007 |
| Optimum shade level | ∩ | **30–40 %** (≤ 600 m, humid Sri Lanka); ~35 % at 1,400 m | Field survey | decosta2007, citing Gamage 2007 |
| Shade in cool highlands (Kenya) | — | "Not considered necessary" | — | decosta2007 |
| Shade at low temperature → protects chlorophyll and Fv/Fm | protective | Claimed | — | xiang2025, Discussion |
| Leaf temperature → photosynthesis | ∩, ↓ above the optimum | Maximum at **30–35 °C** (NE India), falls fast beyond **37 °C**, zero at **42 °C**; 37 % higher at 20 °C in the morning than at 30 °C in the afternoon; optimum 20–30 °C in irrigated tea, −0.053 µmol m⁻² s⁻¹ per °C above it | Field and chamber | decosta2007, citing Hadfield 1975, Mohotti & Lawlor 2002, Smith 1993 |
| Leaf temperature ~ phenolics, flavonoids, tannins | co-vary (+) | p ≤ 0.01; r values only in the supplement | 22 cultivars × 3 seasons, maintenance leaves, Kurseong (Darjeeling), one randomised garden | hazra2021, Fig 3 (association, not a mechanism) |

**Tier:** C (a review of primary field studies).

---

## S7. Shade → caffeine ↑

| Link | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| 85 % shade and plastic film → caffeine | ↑ | Sig. | as S1 | niu2025, Fig. 2 |
| → caffeine genes (NMT, TCS) | ↑ | Sig. | as S1 | niu2025, §3.5 |

**Tier:** B. This one works against "less bitter". The net taste effect of shade still reads as milder in niu2025.

---

## S8. Shade → aroma precursors ↑

| Link | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| 85 % shade → linalool-3,6-oxide primeveroside, cis-3-hexenyl primeveroside | ↑ | Sig. | as S1 | niu2025, §3.3 |
| → lipids and oxylipins (e.g. 13-hydroperoxylinoleic acid) | ↑ | Sig. | as S1 | niu2025, Fig. S3B |
| Drought + 80 % shade before harvest → AOX gene ×65, NCED ×300 → 18 aroma compounds (benzyl alcohol, linalool, β-ionone) | ↑ | Strong | Summer tea | wu2025 §5, citing ref. 96 (C) |

---

## S9. Low-chlorophyll cultivars as a natural comparison

Albino and yellow cultivars (Anji Baicha / White Leaf No. 1 whitens in *cold*; Huangjinya yellows in *strong light*) have **less** chlorophyll and **more** theanine. Under shade, chlorophyll and theanine **both rise**. So chlorophyll does not cause theanine. They are separate responses.

| Link | Dir. | Magnitude | Source |
|---|---|---|---|
| Less chlorophyll → total free amino acids (mainly theanine, Glu, Gln, Asp) | ↑ | "Much higher" in most varieties (exceptions: Huangjinju, Baijiguan) | fan2024 §3.1 (C) |
| Reason 1: chlorophyll synthesis uses glutamate; less chlorophyll → less N used → N stored as theanine | — | Hypothesis (NH₄⁺ also higher) | fan2024 §3.1 (C) |
| Reason 2: chloroplast / protein breakdown releases amino acids | — | Hypothesis | fan2024 §3.1 (C) |
| Less photosynthesis → less carbon → catechins (esp. EGC, EGCG) | ↓ | Albino branches of normal plants have fewer catechins despite unchanged genes | fan2024 §3.2 (C) |
| Theanine threshold of "high-theanine" germplasm | — | ≥ 3.0 % (Anji White, White Leaf No. 1, Golden Bud…) | wu2025, Table 1 (C) |
| Cultivar × shade: yellow 'Yujinxiang' has more theanine than 'Shuchazao' unshaded, but less under shade | interaction | — | fan2024, citing ref. 33 (C) |

---

## S10. UV removal (not shade) → catechins ↓

| Link | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| Clear plastic film (UV-B filtered, warmer, more humid) → C, EC, EGCG, ECG, total catechins | ↓ | Sig. | as S1 | niu2025, §3.2 |
| → amino acids | ↑ | Sig. | as S1 | niu2025 |
| Intense light / UV-B → FLS ↑ → flavonol glycosides ↑ → more bitter; ECGT ↓ → fewer esterified catechins | ↑/↓ | Claimed | — | wu2025 §3.2.2 (C) |
| Blue light (200 µmol) → catechins, anthocyanins ↑; red light → umami amino acids ↑ | ↑ | Claimed | — | wu2025 §3.2.2 (C) |

**Meaning:** part of what shade nets do is cut UV. UV is a separate trigger for catechins. **Tier:** B / C.

---

## S11. The new flush shades the old leaves

| Link | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| First-flush growth → light reaching overwintering leaves | ↓ | 100 % → **50 %** (shoots 10 cm) → **~10 %** (plucking, 15 cm) | 'Okumidori', Shizuoka, Apr 15 – May 18 | okano1996, Fig. 1 |
| → overwintering-leaf max photosynthesis | ↓ | 270 → 170 → 150 µmol O₂ dm⁻² h⁻¹ (**−44 %**, derived) | same | okano1996, Fig. 2 |
| → light saturation point | ↓ | 100 → 50 → 30 klx ("features of shade-leaves") | same | okano1996, Fig. 2 |

**Tier:** A. See flush-order.md F8.

---

## S12. Related environmental gradients (review level)

| Factor | Effect | Source (tier) |
|---|---|---|
| Higher altitude | Amino acids & aroma ↑; catechins & caffeine ↓ (chloroplast proteases ClpP3/DegP2 ↑; DFR, ANS, ANR ↓; MYB4 ↑). Measured: catechins and caffeine fall toward the top, amino acids inconsistent (terroir.md TE3) | wu2025 §3.2.4 (C) |
| Tea–forest intercropping (medium density) | Canopy **−5.5 °C**, humidity **+6.6 %**, soil N/P/K **+41–230 %** → free amino acids **+50–212 %**, catechins **+92–242 %** vs monoculture | wu2025 §5, citing ref. 124 (C). The soil changes confound the shade effect |
| Shade on leafhoppers | Fewer leafhoppers | kanu2025 §5.4 (C); see bug-bitten.md B12 |

---

## Sources

- **niu2025**: Niu, X., et al. (2025). Multi-omics analysis reveals the regulatory mechanism of shading on quality-related metabolites in *Camellia sinensis* cv. Lifeng. *Food Chemistry: Molecular Sciences*, *11*, 100314. https://doi.org/10.1016/j.fochms.2025.100314
- **xiang2021**: Xiang, P., et al. (2021). Light control of catechin accumulation is mediated by photosynthetic capacity in tea plant (*Camellia sinensis*). *BMC Plant Biology*, *21*(1), 478. https://doi.org/10.1186/s12870-021-03260-7
- **xiang2025**: Xiang, P., et al. (2025). Response of photosynthetic capacity to ecological factors and its relationship with EGCG biosynthesis of tea plant (*Camellia sinensis*). *BMC Plant Biology*, *25*(1), 199. https://doi.org/10.1186/s12870-025-06106-8
- **herrera2022**: Herrera, M., Viera, I., & Roca, M. (2022). HPLC–MS² analysis of chlorophylls in green teas establishes differences among varieties. *Molecules*, *27*(19), 6171. https://doi.org/10.3390/molecules27196171
- **hazra2021**: Hazra, A., Saha, S., Dasgupta, N., Kumar, R., Sengupta, C., & Das, S. (2021). Ecophysiological traits differentially modulate secondary metabolite accumulation and antioxidant properties of tea plant [*Camellia sinensis* (L.) O. Kuntze]. *Scientific Reports*, *11*(1), 2795. https://doi.org/10.1038/s41598-021-82454-3
- **fan2024**: Fan, Y. G., et al. (2024). Multi-omics research accelerates the clarification of the formation mechanism and the influence of leaf color variation in tea (*Camellia sinensis*) plants. *Plants*, *13*(3), 426. https://doi.org/10.3390/plants13030426
- **wu2025**: Wu, T., et al. (2025). Influencing factors and regulatory mechanisms of fresh tea leaf quality: A review. *Foods*, *14*(18), 3268. https://doi.org/10.3390/foods14183268
- **decosta2007**: De Costa, W. A. J. M., Mohotti, A. J., & Wijeratne, M. A. (2007). Ecophysiology of tea. *Brazilian Journal of Plant Physiology*, *19*(4), 299–332. https://doi.org/10.1590/S1677-04202007000400005
- **okano1996**: Okano, K., Matsuo, K., Hirose, D., & Tatsumi, J. (1996). Photosynthesis and productive structure of mature tea (*Camellia sinensis* L.) bush during growth of the first flush. *Japanese Journal of Crop Science*, *65*(1), 108–113. https://doi.org/10.1626/jcs.65.108
- **fu2024**: Fu, M., et al. (2024). Visualization of metabolite distribution based on MALDI–mass spectrometry imaging of tea seedlings (*Camellia sinensis*). *Horticulture Research*, *11*(10), uhae218. https://doi.org/10.1093/hr/uhae218
- **kanu2025**: see bug-bitten.md.

Full author lists are in [sources/index.md](../sources/index.md).
