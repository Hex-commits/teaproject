# Thick Leaves / Leaf Structure

See [README.md](README.md) for the legend.

**Honest status:** this is the weakest theme. None of the downloaded papers measures leaf *thickness* directly. The papers that do (wijeratne2008 on long-term shade and tea anatomy, lili2025 on latitude, leaf structure and cold, chen2022 on matcha shading morphology, terashima2001 on sun vs shade leaves) are listed in `sources/index.md` as not retrieved. The chains below come from indirect evidence.

## At a glance

| # | Chain | Size of effect | What it means qualitatively |
|---|---|---|---|
| T1 | Leafhopper feeding → leaves thicken | **Claimed** (symptom) | Bug-bitten leaves feel stiffer and curl; part of "hopperburn" |
| T2 | Thin, tender, high-N leaves → more leafhoppers | **Claimed** (review) | Tough, thick, high-polyphenol cultivars are less bug-bitten |
| T3 | Leaf ageing → lignified, differentiated tissue; less theanine/EGCG/caffeine | **Sig.** (1st vs 3rd leaf) | Older leaves are tougher and blander: the reason plucking stops at 2–3 leaves |
| T4 | Tea leaf anatomy: thick wax, strong veins, stomata only underneath | Descriptive | Tea leaves are leathery by design; the underside is where gas (and insects) get in |
| T5 | Bigger, heavier leaves → heavier shoots (yield) | **Strong** between cultivars (shoot weight 2.6× range) | Large-leaf cultivars yield more. Leaf mass per area barely differs (≈ 17–20 mg/cm², derived) |
| T6 | Bigger, heavier shoots → less theaflavin in black tea | **Moderate** (r ≈ −0.5) | Chunky shoots make duller, less bright black tea liquor |
| T7 | Leaf angle follows origin (China erect / Assam flat) | Descriptive | Erect China-type leaves let light deeper into the bush; linked to higher yield |
| T8 | Stress → wax remodelled | **Moderate** (+44 % C29 alkanes) | Tougher surface after insect attack; pale cultivars also make more wax |
| T9 | Cold tolerance varies by cultivar | **Strong** (2 % to 35 % foliage damaged at −6 °C) | Georgian / Russian (Black Sea) cultivars survive frost far better. Thickness not measured |

---

## T1. Leafhopper feeding → leaf thickening

| Link | Dir. | Magnitude | Source |
|---|---|---|---|
| Hopperburn symptoms: yellowing, **thickening**, marginal necrosis, leaf drop | ↑ thickness | Claimed, no measurement | scott2020, Introduction (citing Backus 2005, Jin 2012) |
| Early symptoms: leaf curling, vein reddening, parching | — | Observed after 3 weeks | zhao2020, Methods & Introduction |

**Tier:** C. This is the only source link between "bug-bitten" and "thick leaves".

---

## T2. Leaf texture and chemistry → leafhopper preference

```
Soft, thin, tender leaf + high free amino acids / theanine + fast-growing cultivar --> more leafhoppers
Thick, tough leaf + high polyphenols / tannins + dense trichomes --> fewer leafhoppers
```

| Link | Dir. | Magnitude | Source |
|---|---|---|---|
| Thinner, softer leaves → easier to pierce → more infestation and egg-laying | ↑ | Claimed | kanu2025 §6, citing refs 36, 68 (C) |
| Thicker, tougher leaves → less preferred | ↓ | Claimed | kanu2025 §6 (C) |
| High theanine / free amino acids → more attractive | ↑ | Claimed | kanu2025 §6, citing refs 52, 72 (C) |
| High polyphenols / tannins → less feeding and egg-laying | ↓ | Claimed | kanu2025 §6 (C) |
| Higher trichome (hair) density ('cultivar No. 10') → less honeydew (less feeding) | ↓ | Claimed | kanu2025 §6, citing ref. 43 (C) |

**Tier:** C. Plausible but not measured in any paper read. **Cross-link:** shade (shade.md S2) and young flush (flush-order.md F9) both make leaves thinner-textured and richer in amino acids, which is exactly this profile.

---

## T3. Leaf age → tissue toughening and chemical dilution

```
1st leaf (young): undifferentiated mesophyll, catechin genes very active in mesophyll, little lignin
   --> 3rd leaf: palisade + spongy mesophyll formed, peroxidase (lignin) high in veins and epidermis
```

| Link | Dir. | Magnitude | Source |
|---|---|---|---|
| 1st → 3rd leaf: palisade and spongy mesophyll differentiate | structural | Single-cell trajectories | wang2022, Results (B) |
| 3rd leaf: peroxidase (lignin-building) high in vascular & epidermis; low in 1st leaf | ↑ with age | Sig. | wang2022, Fig. 6 (B) |
| Xylem, bundle sheath, epidermis: thick, lignin-rich walls | — | Histology | wang2022, Fig. 1h (B) |
| 1st vs 3rd leaf: theanine, EGCG, GCG, caffeine higher in 1st | ↓ with age | Sig. (figure) | wang2022, Fig. 1g (B) |
| Catechin genes concentrated in **mesophyll of young leaf**; flavonol genes in epidermis | — | scRNA-seq | wang2022, Fig. 6 (B) |

**Tier:** B. See flush-order.md F9 for the full leaf-position chemistry.

---

## T4. Tea leaf anatomy (baseline)

| Feature | Source |
|---|---|
| Well-developed secondary cell walls, strong vascular bundles, **thick wax layer** compared with herbaceous plants | wang2022, Introduction |
| Upper epidermis: pavement cells only. Lower epidermis: pavement cells, guard cells (stomata), non-glandular hairs. **Stomata and glandular hairs only on the underside** | wang2022, Results |
| Mesophyll (palisade + spongy) holds nearly all chloroplasts; epidermis and xylem have few | wang2022, Results |
| New enzyme in spongy mesophyll (UGT72B23) turns ECG into ECG-glucoside, which may soften astringency | wang2022, Fig. 7 |

---

## T5. Leaf size and weight → yield (between cultivars)

| Cultivar ('Mississippi' trial) | Leaf area (cm²) | Dry wt/leaf (g) | Leaf mass per area (mg/cm², **derived**) | Shoot wt (g / 100 shoots) |
|---|---|---|---|---|
| BL1 | 13.11 | 0.22 | 16.8 | 35.5 |
| Small Leaf | 16.62 | 0.28 | 16.8 | 28.9 |
| Black Sea | 19.66 | 0.37 | 18.8 | 29.2 |
| BL2 | 20.74 | 0.37 | 17.8 | 38.5 |
| var. assamica | 20.85 | 0.38 | 18.2 | 43.7 |
| Sochi | 22.92 | 0.42 | 18.3 | 40.0 |
| Christine's Choice | 23.88 | 0.44 | 18.4 | 48.3 |
| Dave's Fave | 26.07 | 0.52 | 19.9 | 63.4 |
| Large Leaf | 29.43 | 0.58 | 19.7 | 74.6 |

Source: zhang2020, Table 3 (young field plants, Poplarville, Mississippi, 2018). Leaf mass per area (dry weight per area) is a common *proxy* for thickness/density. It ranges only ≈ 17–20 mg/cm², while leaf area more than doubles. So the big differences are in leaf **size**, not thickness.

| Link | Dir. | Magnitude | Source |
|---|---|---|---|
| Leaf size & weight ↔ yield | + | Claimed correlation | zhang2020, Discussion, citing Karthigeyan 2008 (C) |
| Net photosynthesis between cultivars | ≠ | 5.5–11.5 µmol m⁻² s⁻¹, n.s. | zhang2020, Table 4 (A) |

---

## T6. Shoot size → black-tea brightness (Bangladesh clones)

| Link | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| Theaflavin (TF) ↔ shoot fresh weight | − | r ≈ **−0.56** | 5 clones, Sylhet, black tea | chy2022, correlation section |
| TF ↔ shoot dry weight | − | r ≈ **−0.48** | same | chy2022 |
| TF ↔ leaf breadth | − | r ≈ **−0.62** | same | chy2022 |
| Caffeine ↔ shoot maturity | − | Claimed | — | chy2022, Discussion |

**Qualitative:** theaflavins give black tea its bright, brisk, orange-gold liquor. Broader leaves and heavier shoots went with less of it across these clones. Only 5 clones, so treat as indicative. **Tier:** B.

---

## T7. Leaf angle and posture

| Link | Source |
|---|---|
| China-type (var. *sinensis*): semi-erect leaves, evolved in open high-light habitats. Assam-type: horizontal leaves, evolved in shade | decosta2007, "Influence of canopy architecture" (C) |
| Erect leaves → light penetrates deeper, less self-shading → higher yield (or more shoots per area) | decosta2007, citing Tanton 1979 (C) |
| Leaf angle classes: erectophile < 50°, oligophile 50–70°, planophile > 70° | chy2022 (B) |

---

## T8. Wax and surface

| Link | Dir. | Magnitude | Source |
|---|---|---|---|
| Leafhopper feeding → C29 alkanes | ↑ | **+43.6 %** | zhao2020 (A); see bug-bitten.md B8 |
| Albino / yellow cultivars → epidermal wax | ↑ | Sig. ('Huangjinshuixian') | fan2024 §3.3 (C) |
| UV-B → HY5 → wax synthesis ↑ (Arabidopsis) | ↑ | — | fan2024 §3.3 (D) |

---

## T9. Cold damage by cultivar (thickness not measured)

| Link | Magnitude | Conditions | Source |
|---|---|---|---|
| ~1 week below −6 °C → foliage damaged | **34.7 %** ('Christine's Choice') vs **2.1 %** ('Sochi') | Mississippi, Jan 2018 | zhang2020, Table 2 (A) |
| Minimum −3.5 °C → damage | < 10 % all cultivars | Jan 2019 | zhang2020 (A) |
| Cold damage acts like pinching (breaks apical dominance) | Plant growth +66 % next spring ('Christine's Choice') | — | zhang2020, Discussion (B) |

**Next step:** lili2025 (latitude → leaf structure → cold resistance) is the paper to fetch for a thickness–cold link.

---

## Sources

- **scott2020**, **zhao2020**, **kanu2025**: see bug-bitten.md.
- **wang2022**: Wang, Q., et al. (2022). Single-cell transcriptome atlas reveals developmental trajectories and a novel metabolic pathway of catechin esters in tea leaves. *Plant Biotechnology Journal*, *20*(11), 2089–2106. https://doi.org/10.1111/pbi.13891
- **zhang2020**: Zhang, Q., Li, T., Wang, Q., LeCompte, J., Harkess, R. L., & Bi, G. (2020). Screening tea cultivars for novel climates: Plant growth and leaf quality of *Camellia sinensis* cultivars grown in Mississippi, United States. *Frontiers in Plant Science*, *11*, 280. https://doi.org/10.3389/fpls.2020.00280
- **chy2022**: Chy, H. M. R., Islam, A. F. M. S., Saha, J. K., Tabassum, R., Aziz, M. A., & Monshi, F. I. (2022). Evaluation of morphological traits and biochemical parameters of tea (*Camellia sinensis*) genotypes for the quality and yields. *Tropical Agricultural Research and Extension*, *25*(2), 120. https://doi.org/10.4038/tare.v25i2.5577
- **decosta2007**, **fan2024**: see shade.md.

Full author lists are in [sources/index.md](../sources/index.md).
