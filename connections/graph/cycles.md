# Feedback loops in the evidence graph: source-by-source validation

Checked 2026-09-29 against the downloaded papers (full text, not the matrix summaries). The graph has **30 cycles** once "no effect" edges are left out. Four had been counted only because a zero-sign edge closed them (e.g. leafhopper feeding → caffeine, "no significant change"). The 30 reduce to **10 distinct mechanisms** plus **16 compositions** that mix insect and fungal links. The computed grade of every cycle is in `audit.md`; this file gives the verdict after reading the sources.

**Scale used for "degree":** the magnitude each paper reports for each link, plus the evidence type. Evidence types, from strongest to weakest: measured in the tea plant (with gene manipulation, or plain); figure only; in vitro; review, cited claim or model assumption; inference.

## Verdicts

| # | Loop | Sign | Verdict | Weakest link |
|---|---|---|---|---|
| L1 | Anthracnose ↔ anthocyanins | balancing | **Supported**: both directions measured in tea leaves, same pathogen, same paper | Resistance side sized only in figures |
| L2 | Leafhopper feeding ↔ amino acids / theanine | balancing | **Half supported**: the depletion is measured; the attraction is a between-cultivar review claim | free amino acids → leafhoppers (review) |
| L3 | Leafhopper feeding ↔ callose | balancing | **Half supported**: induction measured (figure); deterrence is a mechanism from other plants | callose → leafhoppers (cited mechanism) |
| L4 | Leafhopper feeding ↔ catechins / polyphenols | **depends on duration**: reinforcing at 4 days, balancing at 3 weeks | **Weak and contested** | polyphenols → leafhoppers (review); the 3-week rise is contested |
| L5 | Leafhopper feeding ↔ leaf thickness | balancing | **Weak**: neither direction measured in tea | both links |
| L6 | Bud break ↔ frost injury | balancing | **Real but qualitative**: a within-season sequence, not a repeating loop | both are introduction claims / a model assumption |
| L7 | Caffeine ↔ anthracnose | disputed | **Not established**: depends on the fungal species, and the induction side is second-hand | caffeine → anthracnose (in vitro); induction only via a review |
| L8 | Catechins (EGCG) ↔ anthracnose | reinforcing | **Not supported in the leaf**: infection lowers EGCG (measured), but catechins' antifungal effect is in vitro only and contradicted as a resistance factor | catechins → anthracnose (in vitro) |
| L9 | Theobromine → caffeine → anthracnose → theobromine | reinforcing | **Not supported**: the middle link is contradicted (theobromine fell, caffeine did not) | caffeine → anthracnose (in vitro) |
| L10 | Short-term damage → PPO → EGCG ↓ → leafhoppers | reinforcing | **Weak**: two of the links are claims | damage → PPO (cited claim) |
| — | 16 cycles that mix leafhopper and fungal links | mixed | **Not real loops**: composed from separate systems; no source describes a fungus–insect interaction through the tea plant | always a review claim |

**Only one loop (L1) is demonstrated in both directions. Three (L2, L3, L6) are plausible, with one direction measured or physiologically established. The rest are weak, conditional, contradicted, or artefacts of joining separate studies.**

---

## L1. Anthracnose ↔ anthocyanins (phytoalexin loop): supported

| Link | Evidence (what the paper says) | Degree | Source |
|---|---|---|---|
| Infection → anthocyanins ↑ | A red "pink ring" forms around the lesion; cyanidin-3-O-galactoside is **122×** (delphinidin-3-O-galactoside 18.3×) higher in the ring than in the rest of the leaf. Anthocyanin genes are induced 7.8–42× at 6 days (CsANSa 24.3×, CsMYB113 12.5×). The trigger is local phosphate deficiency; JA, SA and ET sprays did not produce the ring | Strong, measured | li2023, Results, Fig 3–5 |
| Anthocyanins → less anthracnose | Transient overexpression of CsF3Ha, CsANSa, CsUGT78A15, CsUGT75L43 and CsMYB113 in susceptible Longjing 43 made the ring form earlier and **reduced lesion area**. Antisense silencing in resistant Zhongcha 108 **enlarged** lesions. Anthocyanin-rich Zijuan (**393.6×** cyanidin-3-O-galactoside vs Longjing 43) had smaller lesions | Direction measured in tea leaves with gene manipulation; size only in figures | li2023, Fig 3c–e, Fig 5d–e |

**Scope:** *Colletotrichum camelliae*, detached / attached leaves of Zhongcha 108, Longjing 43 and Zijuan, over 3–6 days, and local (the ring). **Degree:** a strong induction feeds back on the lesion size it came from, a local, days-long balancing loop. It is the best-documented loop in the graph.

---

## L2. Leafhopper feeding ↔ free amino acids / theanine: half supported

| Link | Evidence | Degree | Source |
|---|---|---|---|
| Leafhoppers → more feeding | More insects feed more (bug-bitten.md B12 treats numbers as the driver of bug-bitten intensity) | Definitional assumption | graph `implies` edge |
| 3-week feeding → amino acids ↓ | Total amino acids **−59 %**; theanine, glutamate, aspartate and serine all fell; glutathione near the detection limit | Strong, measured | zhao2020, Fig 2, Table S3 |
| Amino acids → more leafhoppers | "Cultivars with high concentrations of free amino acids, especially theanine, are more appealing to leafhoppers" (citing refs 52, 72) | Review claim, **between cultivars** | kanu2025 §6 |

**Verdict:** the loop *would* be balancing (feeding strips the amino acids that attract feeding). Only the first half is measured in the same plants. The second half compares cultivars. No study in the sources tests whether leafhoppers avoid plants they have already depleted. **Degree:** −59 % on one side, unknown on the other.

---

## L3. Leafhopper feeding ↔ callose: half supported

| Link | Evidence | Degree | Source |
|---|---|---|---|
| Leafhoppers (12 h, 15 adults per plant) → callose ↑ | "(E)-Nerolidol also increased the basal and TLH-induced callose contents" | Measured, figure only (Fig 8c) | chen2020 |
| Callose → fewer leafhoppers | "Callose sealing also prevents sucking herbivores from ingesting sap at sites where the stylet is inserted" (cited from other plants) | Cited mechanism | chen2020, Discussion |

Indirect support: plants primed with (E)-nerolidol (more callose, PPO, lignin and JA together) had fewer leafhopper visits, fewer eggs, nymph survival of **66.2 %** and honeydew **−42.9 %** (chen2020, Fig 8). Callose's own share of that effect is not separated. **Verdict:** a plausible balancing loop. The induction is measured in tea; the deterrence is inferred.

---

## L4. Leafhopper feeding ↔ catechins / polyphenols: weak, and the sign depends on duration

| Link | Evidence | Degree | Source |
|---|---|---|---|
| 4-day feeding → damage → EGCG, polyphenols ↓ | ln(damage) vs total polyphenols p = 0.035; EGCG and theobromine decline linearly | Measured (A), size in figures | scott2020, Fig 4–5 |
| 3-week feeding → flavanols ↑ | EGCG, EGC, ECG, EC and methylated forms "drastically increased" (heatmap) | Figure only, and **contested**: zhao2020 itself cites Liao 2019, where catechins were not significantly altered | zhao2020, Fig 2 |
| Polyphenols → fewer leafhoppers | "Cultivars with higher amounts of polyphenols, tannins … tend to be less susceptible" (refs 11, 60, 73) | Review claim, between cultivars | kanu2025 §6 |

**Verdict:** at 4 days the loop would be **reinforcing** (damage lowers polyphenols, making leaves more acceptable). At 3 weeks it would be **balancing** (feeding raises flavanols). Both versions close through the same between-cultivar review claim, and the 3-week rise is disputed. Neither is established.

---

## L5. Leafhopper feeding ↔ leaf thickness: weak

"Thickening of leaves" is listed among hopperburn symptoms in scott2020's introduction, not measured. "Cultivars with thicker, tougher leaves are less preferred" (kanu2025 §6) has no primary tea data in the sentence. **Verdict:** no measured link in either direction.

---

## L6. Bud break ↔ frost injury: real, but qualitative and sequential

| Link | Evidence | Degree | Source |
|---|---|---|---|
| Bud break → more frost injury | "The frost resistance ability of tea trees decreases after the sprouting of tea buds" (xu2021, Introduction). kimura2021's frost-risk index weights cold by % budburst, based on the finding that cold hardiness falls during bud development in tea (Kimura et al., cited). Its result (frost risk up in hill gardens because budburst advanced faster than warming) depends on this link | Established physiology; used as a model assumption | xu2021; kimura2021 |
| Frost injury → less / later bud break | "Frost damage … stops the germination of tea buds, causes bud death, and delays the picking period" | Introduction claim; no magnitude | xu2021 |

**Verdict:** true as a within-season sequence (early budburst → exposure → frost → dead or delayed buds). It is a balancing interaction in time, not a repeating cycle, and none of the sources give its size.

---

## L7. Caffeine ↔ anthracnose: not established (depends on the fungal species)

| Link | Evidence | Degree | Source |
|---|---|---|---|
| Caffeine → less fungus | In agar, caffeine inhibits mycelium from 0.06 mg/mL, **more strongly on the weak pathogen *C. fructicola* than on the aggressive *C. camelliae*** | In vitro | lu2018, Fig 3B |
| | Caffeine sprayed on leaves induced JA-dependent defence against *C. gloeosporioides*; elevated CO₂ lowered caffeine and raised susceptibility (Li 2016; Jeyaraj 2021) | Review of studies not retrieved | jeyaraj2023 |
| Anthracnose → caffeine | *C. camelliae*: "caffeine content … did not increase with fungal infestation"; the authors conclude caffeine is **not** a phytoalexin in tea | Measured | li2023, Fig S10 |
| | *C. fructicola*: caffeine "induced in resistant tissues" (Wang 2016) | Second-hand (Wang 2016 not retrieved) | jeyaraj2023 |

**Verdict:** there is no single pathogen for which both directions are measured in the sources. For the main pathogen (*C. camelliae*) the induction side is measured as **absent**. The loop is at most a possibility for *C. fructicola*, based on second-hand reports. The `anthracnose` node lumps several *Colletotrichum* species. The pathogen is now recorded as the scope of each claim.

---

## L8. Catechins (EGCG) ↔ anthracnose: not supported in the leaf

| Link | Evidence | Degree | Source |
|---|---|---|---|
| Infection → EGCG ↓ | EGCG only **70 %** of control; EGCG and EGC showed minimal induction | Measured | li2023 |
| | EGCG significantly lower in infected Longjing 43; partly restored with the ΔCcCp1 mutant | Measured | liu2023-cc |
| Catechins → less fungus | Agar tests: inhibition rises with dose, **100 % at 16 mg/mL**; activity fell after 2 days; *C. camelliae* less sensitive than *C. fructicola* | In vitro | lu2018, Fig 3A |
| Counter-evidence | Resistant Zijuan has **0.79×** the catechins of susceptible Longjing 43; li2023 identifies anthocyanin-galactosides, "among various polyphenols", as the phytoalexins | Measured | li2023 |

**Verdict:** the loop as drawn is reinforcing (infection depletes EGCG, weakening a defence). But the defence half is only shown in agar and does not track resistance between cultivars. **The first link is solid (−30 %). The loop is not supported.** The catechins → anthracnose edge stays in the graph, labelled `in vitro`.

---

## L9. Theobromine → caffeine → anthracnose → theobromine: not supported

Theobromine is caffeine's direct precursor (TCS converts it; yu2020, jeyaraj2023), and infection lowered the theobromine peak (li2023, Fig S10). But li2023 measured caffeine as **unchanged**, so the drop in theobromine did not become a drop in caffeine. The link back to the fungus is in vitro only (L7). **Verdict:** the middle of the loop is contradicted by the same study.

---

## L10. Short-term damage → PPO → EGCG ↓ → leafhoppers: weak

Damage → PPO activity and PPO → theaflavins / thearubigins are cited claims (scott2020 citing Liao 2019). The measured part is damage → EGCG ↓ (scott2020). The loop closes through the polyphenols → leafhoppers review claim (L4). **Verdict:** weak; it adds a mechanism to L4 but no new evidence.

---

## The 16 mixed insect–fungal cycles: not real loops

Every one combines fungus-induced changes (callose, anthocyanins, flavonol glycosides; li2023, lu2020) with "compound → fewer leafhoppers" review claims (kanu2025, chen2020 Discussion), leafhopper-induced catechin changes (zhao2020, scott2020) and "catechins / caffeine inhibit the fungus" (lu2018, in vitro). Each link is sourced, but they come from separate experiments on separate organisms. **None of the sources studies an interaction between anthracnose and leafhoppers through the tea plant.** These are paths the graph can compose, not feedback that anyone has observed. `audit.md` flags them automatically.

---

## What changed in the graph as a result

- **"No effect" edges** (sign 0 on every claim) no longer count as connections in cycles, paths or reachability. They are 16 pairs, e.g. leafhopper feeding → caffeine.
- **Second-hand citations** ("citing X", "via X") are no longer counted as separate documents: wang2016 on anthracnose → caffeine, and li2018 on the two frost-injury chemistry edges.
- **Evidence type and scope on claims.** `evidence_type` is now recorded on every claim (in vitro, measured in the plant, gene manipulation, review or cited claim, model assumption, …), and each cycle-edge claim carries its scope (pathogen species, feeding duration, between-cultivar comparison), set in `claim_overrides.csv`.
- **Leafhopper edges.** Added leafhopper infestation (12 h) → callose (chen2020, Fig 8c), a measured link that was missing, and leafhopper numbers → short-term feeding (the B12 reasoning, alongside long-term feeding).
- **Cycle grading.** `audit.md` grades every cycle by its weakest link and flags insect–fungal compositions.

## Open questions the sources cannot answer

- Do leafhoppers avoid tea plants they have already fed on (the within-plant half of L2–L5)?
- Do catechins limit *C. camelliae* inside the leaf, where they are stored in vacuoles?
- How large is the frost ↔ budburst interaction in the field?
