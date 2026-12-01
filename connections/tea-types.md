# Tea Types: The Processing Route from Leaf to Green, White, Yellow, Oolong, Black and Dark Tea

One leaf can become any of the six Chinese tea types. li2023-six made all six from the same cultivar and found that each type is set by one **defining step**: fixing for green, long withering for white, yellowing for yellow, tossing for oolong, oxidation ("fermentation") for black and pile fermentation for dark tea. After that step the leaf is already chemically close to the finished tea.

What separates the types is the order of three events: **cell damage**, **oxidation by the leaf's own enzymes**, and **fixing**, the burst of heat that kills those enzymes.

- **Green tea** is fixed first, so its catechins survive. Fixing also drives off about three quarters of the fresh aroma (volatiles **−76 %**) and forms chestnut notes.
- **Yellow tea** is green tea kept warm and damp for 10–13 h after rolling. Heat and moisture, not enzymes, mellow it: catechins fall and sweetness peaks after about 10 h.
- **White tea** is never fixed or rolled. The living leaf dries slowly over 1–3 days (water 73 → 35 % in 30 h) and breaks down its own flavonol glycosides.
- **Oolong** is bruised on purpose. Three or four rounds of tossing, each followed by hours of rest, damage the leaf edges. The edges partly oxidise (about 10–60 %, depending on style), and the wound response releases the floral volatiles (nerolidol, indole, farnesene); jasmonic acid rises **×11**. Only then is the leaf fixed. Roasting afterwards trades floral aroma and theanine (**−52 to −81 %**) for roasted, sweet notes.
- **Black tea** is rolled or cut to break every cell, then left to oxidise: in Assam CTC tea **96 %** of the catechins were oxidised, mostly into theaflavins and thearubigins.
- **Dark tea and ripe pu-erh** are fixed and rolled, then piled wet so that microbes supply new enzymes. This is the largest change of all (EGCG **×0.02** in ripe pu-erh).

This theme follows up the Processing item in `Notes.md` ("what is special about oolong and so on"). Each chain follows one type step by step; every row says what one step hands to the next and how large the change is. The effects of single steps on the chemistry (withering degree, oxidation time, fermentation temperature, drying) are in [processing.md](processing.md), and pile fermentation and ageing are in [storage.md](storage.md). The routes are drawn as a graph in `process/` (see the README there). Only open-access sources were used. See [README.md](README.md) for the legend.

## At a glance

| # | Chain | Size of effect | What it means qualitatively |
|---|---|---|---|
| SIX1 | One leaf, six teas: each type is set by one defining step | EGCG loss by step in one cultivar (Mingke No. 1) on model routes: oxidation > pile fermentation (green tea re-wetted and piled 30 days) > tossing > long withering > yellowing > fixing (no change) | The later the fixing, and the more the cells are damaged before it, the less astringent and the more "made" the tea |
| GREEN1 | Spread → fix → roll → dry | **Strong** at fixing (volatiles −76 %); umami amino acids +31 to +72 % from fresh leaf to finished tea, freed as heat breaks down protein | Fixing keeps catechins and green colour but burns off most of the fresh aroma; chestnut and roasted notes form |
| WHITE1 | Long wither (30–72 h) → gentle dry | **Moderate** (water 73 → 35 % in 30 h; flavonol glycosides broken down) | No heat, no rolling: the living leaf mellows itself; floral and sweet, with more caffeine and less theanine than green tea |
| YELLOW1 | Green-tea route + yellowing (10–13 h, 45 °C, damp) | **Moderate** (catechins ↓; sweet taste peaks at 8.0/10 after 10 h) | Green tea made sweeter and mellower by damp heat; beyond ~10 h it turns stale ("over-oxidised") |
| OOLONG1 | Sun wither → toss and rest ×3–4 → fix → roll → dry | **Strong** (EGC −32 %, EGCG −15 %; jasmonic acid ×11; floral volatiles burst ~40 min after each tossing) | Controlled bruising gives partial oxidation (10–60 %) and wound-induced floral aroma |
| OOLONG2 | Roasting after drying (105–130 °C, hours) | **Strong** (theanine −52 to −81 %; theaflavins −20 to −29 %) | Floral freshness and umami traded for roasted, sweet-aftertaste, darker, less astringent tea |
| BLACK1 | Wither → roll / CTC → oxidise → dry | **Very strong** (catechins −96 %; theaflavins peak, then −13 to −36 %) | Full oxidation turns astringent catechins into orange-red pigments; timing sets brightness |
| DARK1 | Fix → roll → pile 12 h → dry → press | **Strong** (amino acids −48 %, sugars −44 %, polyphenols −32 %) | Microbes supply the enzymes the fixed leaf no longer has; the base for Fu, Hei and Hua bricks |
| PUERH1 | Raw pu-erh: fix → roll → sun-dry → press → age | **Moderate** over years (score 92 → 84 → 94) | Sun-dried maocha stays chemically "alive"; the change happens in storage (storage.md ST4) |
| PUERH2 | Ripe pu-erh: maocha → wet piling 30–60 days → dry → press | **Very strong** (EGCG ×0.02; theabrownins ×5) | Weeks of piling do what decades of ageing would; bitterness and astringency vanish (storage.md ST1–ST2) |

---

## SIX1. One leaf, six teas

```
Fresh leaf ─┬─ spread ─ FIX ─ roll ─ dry ─────────────────────────────── green  (not oxidised)
            ├─ spread ─ FIX ─ roll ─ YELLOW (damp heat) ─ dry ─────────── yellow (lightly, without enzymes)
            ├─ WITHER 30–72 h ─ dry ───────────────────────────────────── white  (slightly)
            ├─ wither ─ TOSS + rest ×3–4 ─ fix ─ roll ─ dry (─ roast) ──── oolong (partly, 10–60 %)
            ├─ wither ─ roll / CTC ─ OXIDISE ─ dry ────────────────────── black  (fully)
            └─ fix ─ roll ─ (sun-dry) ─ PILE (microbes) ─ dry ─ press ──── dark / ripe pu-erh (post-fermented)
```

| Finding | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| Defining step per type (leaf after this step closest to the finished tea) | — | Green: fixing; yellow: yellowing; white: long withering; oolong: tossing; black: oxidation; dark: pile fermentation | Six types from one cultivar (Mingke No.1), model routes | li2023-six, Fig 1 |
| EGCG loss by the defining step | ↓ | Oxidation > pile fermentation > tossing > long withering > yellowing > fixing (no significant change in green tea) | same | li2023-six, Differential metabolites |
| Simple catechins and gallic acid | ↑ | Rise in the damp-heat steps (oxidation, pile fermentation, yellowing) as galloyl groups are cut off | same | li2023-six, Differential metabolites |
| Theanine and caffeine in the finished teas | — | Theanine highest in green and yellow, lowest in white; caffeine highest in white; oolong high in amino acids, low in caffeine | same | li2023-six, Table S3 |
| Panel descriptors | — | Green "freshness, slightly stimulating"; yellow "mellowish"; white "clean and sweet"; oolong "mellow and thick"; black "sweet mellow"; dark "mellowish", stale aroma | 5 professional tasters | li2023-six, Table 1 |

**Tier:** B (A for the routes and the panel).

---

## GREEN1. Green tea: spread → fix → roll → dry

```
Fresh shoot (73–78 % water)
  --[spread 4–6 h, ~20 °C]--> wilted leaf: volatiles −3 %, cis-jasmone ×1.8
  --[FIX: roller or pan 200–300 °C for 2–5 min, or steam 40–50 s]--> enzymes dead; catechins and green colour kept
        volatiles −76 % (linalool −89 %); umami amino acids +31 to +72 % (fresh leaf → finished tea)
  --[roll 40 min]--> twisted leaf: almost no chemical change (volatiles −1 %)
  --[shape and dry, 80–120 °C, to < 6 % water]--> green tea: volatiles +12 to +15 % while shaping, −9 % in final drying
```

| Transition: what the next step receives | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| Fresh shoot → spreading | — | 73–78 % water; enzymes active | Fresh shoots in three studies | deng2022-wt, Fig 1B; lin2016-shake, §3.1; deka2021, Methods |
| Spreading → fixing: wilted leaf | ↓ | Total volatiles −3 % (168 → 164 mg/L); cis-jasmone ×1.8 (1.8 → 3.3 mg/L); linalool −13 % | Xinyang Maojian, 4–6 h at ~20 °C, industrial line | yin2022-xm, Table 1 (derived) |
| Fixing → rolling: volatiles | ↓↓ | Total **−76 %** (164 → 39 mg/L); linalool −89 %; methyl salicylate −97 %; β-ocimene −95 %; (E)-nerolidol −40 % | Roller and hot-air fixing, 200 °C, 120 s | yin2022-xm, Table 1 (derived) |
| Fresh leaf → finished green tea, by fixing method: umami amino acids | ↑ | 14.96 → 19.66 (roller), 23.58 (steam + hot air), 25.77 (light-wave) mg/g (**+31 to +72 %**); heat breaks down protein | Straight-shaped green tea | xue2023, Table 1 |
| → EGCG | ≈ | No significant change across green-tea processing | Model route, 280 °C for 4–5 min | li2023-six, Differential metabolites |
| Steaming: breadth of change | — | 206 of 735 metabolites change at steaming (109 up, 97 down) vs 41 at rolling, 55 at shaping and 35 at drying; amino acids, phenolic and organic acids up; lipids down | Steamed green tea (Enshi), 40–50 s, steam at 3.8–4.0 MPa | gui2023-steam, §3.2 |
| Rolling → drying: twisted leaf | ≈ | Volatiles −1 %; the fewest metabolite changes of any step | Rolled 40 min | yin2022-xm, Table 1; gui2023-steam, §3.2 |
| Shaping and drying → green tea | ± | Volatiles +12 % (scattering, 86 °C) and +15 % (shaping, 115 °C), then −9 % (drying, 80 °C): net **−73 %** vs the fresh shoot; final water < 6 % | same | yin2022-xm, Table 1 (derived); gui2023-steam, §2.2 |
| Fixing method → aroma of the finished tea | — | Pan-fired green tea carries more β-myrcene, methyl salicylate, (E)-nerolidol, geraniol and methyl jasmonate than baked, steamed or sun-dried green tea; geraniol most abundant (484.8 µg/kg), trans-β-ionone the most potent. Sun-dried green tea has the most volatiles in total, steamed the least | 22 Chinese pan-fired teas vs 13 others | shi2022-pan, Figs 2C, 3 |

**Tier:** A (B for the method comparison).

---

## WHITE1. White tea: long withering, then gentle drying

```
Fresh shoot (73 % water; Fuding Dahao, bud + 2 leaves)
  --[WITHER 30–72 h at 25 → 38 °C, 60–80 % RH, 2–3 cm layers; no fixing, no rolling]-->
        12 h: 66 % water, 26 % of the weight lost; 30 h: 35 % water, 65 % lost, leaf at 37 °C
        flavonol glycosides split into aglycones and sugars; total flavonoids peak at 12 h
  --[dry 60 °C, 1.5 h]--> white tea: fresh, floral, "clean and sweet"; more caffeine, less theanine than green tea
```

| Transition: what the next step receives | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| Fresh shoot → withering | — | 73.3 % water | Fuding Dahao, bud + 2 leaves | deng2022-wt, Fig 1B |
| Withering 12 h → further withering | ↓ | 65.9 % water; weight −26 %; leaf at 28.6 °C | 25 °C for 8 h, then 30 °C | deng2022-wt, Fig 1B |
| Withering 30 h → drying: water | ↓↓ | **34.9 %** water; weight −65.5 %; leaf at 36.7 °C | 38 °C for the last 6 h | deng2022-wt, Fig 1B |
| → flavonol glycosides | ↓ | Main glycosides fall while kaempferol, quercetin and myricetin aglycones rise (glycosidases, read as an antioxidant response); total flavonoids 41 → 54 mg/g at 12 h, +6.5 mg/g net at 30 h | same | deng2022-wt, Fig 2, Table S3 |
| → soluble sugars | ∪ | Fall in the first 12 h, back to the fresh level by the end | same | deng2022-wt, Fig 2D |
| → EGCG | ↓ | Falls, but less than in oolong, dark or black tea | 72 h at 25–28 °C | li2023-six, Differential metabolites |
| Sun vs indoor withering → floral terpenes | ↑ | Linalool, geraniol +17–18 %; panel more floral | Yunnan white tea | wu2022-wt (processing.md PR2) |
| Drying → white tea | — | The change happens in withering (72-h leaf ≈ finished tea); theophylline rises; theanine lowest and caffeine highest of the six types | 60 °C, 1.5 h | li2023-six, Fig 1F; Differential metabolites |

**Tier:** A (B for the glycosides and the six-type comparison).

---

## YELLOW1. Yellow tea: the green-tea route plus yellowing

```
Fresh shoot → spread 6 h → FIX (roller, 300 °C) → roll 25 min
  --[YELLOWING 13 h: leaf at 45 ± 2 °C, 37 ± 3 % leaf water, 80 ± 5 % RH]-->
        no enzymes left: oxidation and hydrolysis in damp heat
        catechins, flavonol glycosides, caffeine ↓; gallic acid ↑; sweet amino acids ↑ after 7.5 h
        umami and green aroma ↓; sweet taste and sweet aroma peak at 10 h; a stale, over-oxidised note after that
  --[dry 90 °C to < 6.5 % water]--> yellow tea: bright-yellow liquor, sweet, mellow
```

| Transition: what the next step receives | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| Rolling → yellowing: warm, moist leaf | — | 37 ± 3 % water, held at 45 ± 2 °C and 80 ± 5 % RH | Zhenong 113, national standard GB/T 39592-2020 | fan2022-yl, §4.1 |
| Yellowing → catechins | ↓ | From 208.9 mg/g at 0 h to the lowest level at 13 h | 0–13 h, 21 samples | fan2022-yl, Fig 2A |
| → flavonol glycosides, caffeine | ↓ | Both fall with yellowing time | same | fan2022-yl, Fig 2A |
| → free amino acids | ∪ | 33.21 → 28.45 mg/g at 7.5 h, then up (sweet alanine, threonine, serine, tyrosine) | same | fan2022-yl, §2.2 |
| → umami taste, green-tea aroma | ↓ | 8.67 and 8.83 (0–10 scale) at 0 h, falling with time | Trained panel | fan2022-yl, §2.1 |
| → sweet taste, sweet aroma | ∩ | Highest at 10 h (**8.00 and 9.00**), lower after; an "over-oxidation" aroma appears | same | fan2022-yl, §2.1 |
| → number of changed metabolites | ↑ | 2 (4 h) → 3 (8 h) → 5 (16 h) → 7 (24 h) → 12 (48 h); sweetness up, bitterness and astringency down with time | Yinghong No.9 | sun2024-gy, Influence of yellowing |
| → liquor colour | — | Bright yellow (green tea: orange), claimed to come from chlorophyll and carotenoid breakdown and some theaflavins in the damp heat | same | sun2024-gy, Taste review (citing Yu 2019) |
| Sealed yellowing → chlorophyll | ↓ | Chlorophylls lower and pheophytins higher than in green tea, more so at higher yellowing temperature; best tea at 60 °C, 70 % RH, 10 h | Pingyang Huangtang | wu2025-yt, Fig 2i–j |
| Drying → yellow tea | — | 90 °C for 30 min to < 6.5 % water | | fan2022-yl, §4.1 |

**Tier:** A for the panel, B for the chemistry (figures), C for the colour mechanism.

---

## OOLONG1. Oolong: controlled bruising, then fixing

```
Fresh shoot (bud + 3–4 leaves; 73 % water)
  --[sun wither 30 min (28–32 °C), then indoors 1–3 h]--> soft leaf; water loss and UV start the stress response
  --[TOSS in a drum (3–33 min) + REST (1.5–11 h), 3–4 rounds, 6–18 h in all, ~20 °C, 60 % RH]-->
        each tossing bruises the leaf edges: catechins dip right after (PPO up), recover during the rest
        genes switch on within 10 min; indole, (E)-nerolidol, α-farnesene, ocimene burst ~40 min later
        by the end: water 73 → 63 %; EGC −32 %, EGCG −15 %; theaflavins at their peak;
        jasmonic acid ×11; free fatty acids up; amino acids still climbing
  --[FIX 3–8 min at 260–270 °C]--> oxidation stopped at 10–60 % (by style); for Tieguanyin the largest single change
  --[roll: balls (Tieguanyin) or twists (Wuyi)]--> [dry 65–120 °C]--> light oolong: floral, golden-yellow liquor
```

| Transition: what the next step receives | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| Fresh shoot → withering | — | 72.97 % water | Taiwan oolong, bud + 3 leaves | lin2016-shake, §3.1 |
| Withering → tossing: soft leaf | — | Sun 30 min, then indoors 1 h (Tieguanyin); indoors 3 h (Jinguanyin) | Anxi, Fujian | li2024-tgy, Methods; hu2023-jgy, Table 1 |
| Each tossing → catechins | ↓ then ↑ | EC, ECG, EGC and EGCG fall after every shaking and recover during the 1.5–2 h rest | 3 batches, 2 cultivars | lin2016-shake, Figs 3–4 |
| Tossing phase, start → end: catechins | ↓ | EGC **−32 %**, EGCG −15 %, EC −4 %, ECG ≈ | same | lin2016-shake, Table 1 (derived) |
| → water | ↓ | 72.97 → 63.19 % | same | lin2016-shake, §3.1 |
| → floral volatiles | ↑ | Geraniol, linalool and its oxides, phenylethyl alcohol above the fresh-leaf level at the end; trans-β-ocimene, indole and 3-hexenyl hexanoate rise after the 2nd–3rd shaking; grassy aldehydes move the other way | 'Chin-Hsin-Dah-Pang' | lin2016-shake, Fig 5 |
| Why the leaf rests after tossing | ↑ | Transcription bursts within 10 min of wounding; indole, α-farnesene, ocimene and (E)-nerolidol rise "explosively" about 40 min later | Tieguanyin, 11 time points over 220 min | zheng2022-wound, Fig 1C |
| → jasmonic acid (wound signal) | ↑↑ | **×10.7** vs fresh leaf (dihydrojasmonic acid ×40.2); peak at the 3rd tossing | Jinguanyin | hu2023-jgy, Organic acids |
| → free fatty acids | ↑ | 25 of 26 changed fatty acids rise at the 3rd tossing (lipid breakdown supplies aroma precursors) | same | hu2023-jgy, Lipids |
| → theaflavins | ∩ | Rise after the 1st tossing, peak at the 3rd, fall during the long rest and fixing | Tieguanyin and Jinguanyin | li2024-tgy, Fig 4; hu2023-jgy, Other compounds |
| → amino acids | ↑ | Protein-derived amino acids climb to a peak just before fixing, then fall in the heat | same | li2024-tgy, Fig 4; hu2023-jgy, Fig 6C |
| → caffeine | ≈ | No significant change through oolong processing | Jinguanyin | hu2023-jgy, Alkaloids |
| Where the change happens | — | 257 metabolites change between the 2nd and 3rd tossing, 206 in the last rest and 175 at fixing and drying, vs ~100 per early step | same | hu2023-jgy, Fig 4A |
| Tossing → fixing: oxidation degree | — | About **10–60 %** by style: Baozhong ~10 %, Dongding 15–25 %, Oriental Beauty 60–80 % | Taiwan styles (claim) | sheibani2016, Introduction |
| Fixing → rolling: fixed leaf | ↓ | Amino acids and theaflavins start to fall; flavonol 3-O-glycosides fall while apigenin C-glycosides rise; for Tieguanyin the largest change of the whole route | 270 °C, 3 min | li2024-tgy, Fig 3C; hu2023-jgy, Flavonoids |
| Drying → light oolong | — | Golden-yellow bright liquor, sweet floral-fruity aroma, mellow; Tieguanyin's "Yin rhyme" comes from the cultivar (theanine ×9 in the fresh leaf vs Jinguanyin), not from the route | 65 °C | li2024-tgy, Table 1; hu2023-jgy, Table 2 |

**Tier:** A (Table 1 of lin2016-shake; numbers in text), B (figures), C (oxidation ranges).

---

## OOLONG2. Roasting oolong

| Transition: what the next step receives | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| Dry oolong → roasting | — | Charcoal or oven at 105–130 °C for 1–5 h or more; water 1–7 % → ~1 % | Wuyi rock tea, 4 cultivars × 3 roast levels; Tieguanyin at 105 °C for 1/3/5 h, then 130 °C for 1 h | liu2021-wuyi, Table 1; cao2021-roast, Materials |
| Roasting → theanine | ↓↓ | **−52 to −80 %** from light to full roast (e.g. 5.49 → 1.08 mg/g); 3.73 → 0.72 mg/g (**−81 %**) in one hour at 130 °C | same | liu2021-wuyi, Table 3; cao2021-roast, Table 1 |
| → total free amino acids | ↓ | −35 to −64 % (HPLC), −18 to −32 % (ninhydrin); the umami amino acids (aspartate, glutamate, theanine) go fastest (−34 to −65 %) | same | liu2021-wuyi, Tables 1, 3 |
| → theaflavins | ↓ | Full roast keeps 71–80 % of the light-roast level (**−20 to −29 %**) | same | liu2021-wuyi, Table 1 |
| → catechins | ↓ | Total −13 to −17 % below the peak; EGC 35.7 → 30.4 mg/g (−15 %) while GC 2.7 → 4.3 (+61 %) and gallic acid ×1.7 | same | liu2021-wuyi, Table 2; cao2021-roast, Table 1 |
| → caffeine, thearubigins, theabrownins | ≈ | Caffeine within ±20 % (highest at moderate roast); pigments unchanged | same | liu2021-wuyi, Table 1; cao2021-roast, Table 1 |
| → floral volatiles | ↓ | Unchanged at 105 °C; at 130 °C (E)-nerolidol and indole fall sharply and α-farnesene disappears; 6 h at 120 °C cut nerolidol, geraniol and indole | same; Jin Xuan oolong, 120 °C for 6 h | cao2021-roast, Fig S1; sheibani2016, Table 1 |
| → roasted volatiles | ↑ | Pyrazines, pyrroles and furans (Maillard reaction, caramelisation); theanine–catechin adducts (N-ethyl-2-pyrrolidinone flavan-3-ols) at 130 °C | Tieguanyin | cao2021-roast, Fig 5 |
| → taste | — | Astringency ↓, sweet aftertaste ↑, bitterness unchanged; the polyphenol / amino-acid ratio rises (less fresh and brisk) | Panels | cao2021-roast, Fig 1; liu2021-wuyi, Fig 1 |
| → liquor colour | ↑ | Darker with roasting time (L* r = −0.95, a* r = 0.999); yellowish → reddish from Maillard products, not tea pigments | same | cao2021-roast, Fig 2B; liu2021-wuyi, Table 3 text |

**Tier:** A.

---

## BLACK1. Black tea: wither → roll → oxidise → dry

```
Fresh shoot (76–78 % water)
  --[wither 12–18 h to 60–70 % water]--> flaccid leaf: amino acids +32 %, caffeine +3 to +18 %, theanine −23 %
  --[roll 15–90 min (orthodox), or CTC for broken grades]--> cells ruptured: catechins meet polyphenol oxidase
  --[oxidise 1–6 h at 28–30 °C, 90–95 % RH]--> catechins −96 % (EGCG −97 %);
        theaflavins peak (20 min in CTC, ~3.5 h in orthodox) and then fall 13–36 %; thearubigins and theabrownins keep rising
  --[dry 120 °C, then 90 °C]--> black tea: enzymes stopped; theanine −45 % in this step
```

| Transition: what the next step receives | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| Fresh shoot → withering | — | 76–78 % water | 8 Assam cultivars | deka2021, Methods |
| Withering → rolling: flaccid leaf | ↓ | 68–70 % water after 16–18 h (60 % after 16 h at 28 °C in Congou) | CTC; Congou | deka2021, Methods; ye2021-dry, §2.2 |
| → free amino acids | ↑ | 10.9 → 14.4 mg/g (**+32 %**; phenylalanine ×39) | Black tea | chen2020-wi, Table 1 (processing.md PR1) |
| → caffeine | ↑ | **+3 to +18 %** in withering (×1.09–1.27 by the end) | 8 cultivars | deka2021, Fig 5 |
| → theanine | ↓ | 6.87 → 5.28 mg/g (−23 %) | Black tea | chen2020-wi, Table 1 (PR1) |
| Rolling / CTC → oxidation: ruptured leaf | ↑ | Theaflavins form "very rapidly" once CTC starts; caffeine also rises in rolling and CTC | same | deka2021, Results |
| Oxidation → drying: catechins | ↓↓ | Total catechins **−96 %**, EGCG −97 %, ECG −89 % (fresh → black tea); EGCG −78 to −91 % within 40 min of fermentation | 60 min at 30 °C, 95 % RH | deka2021, Fig 3 |
| → total polyphenols | ↓ | −26 to −37 % | same | deka2021, Fig 3a |
| → theaflavins | ∩ | Peak at 20 min, then −13 to −36 % by 40 min (CTC); peak after ~3.5 h in orthodox Congou | CTC; Yunnan Congou | deka2021, Fig 4a; zhu2022-fe (PR4) |
| Drying → black tea | ↓ | Theanine 4.62 → 2.56 mg/g (−45 %) in this step | Black tea | chen2020-wi, Table 1 (PR5) |
| Drying method | — | Hot air (120 °C, then 90 °C) vs hot roller (135 °C): polyphenols 13.3 vs 9.1 %, theaflavins 0.40 vs 0.35 %, theabrownins 9.4 vs 7.7 %; panel 89.0 vs 87.1 (hot air sweeter and more floral, roller more fruity) | Yihong Congou | ye2021-dry, Tables 1, 3 |

**Tier:** A.

---

## DARK1. Dark tea: fix → roll → pile → dry → press

```
Mature leaf (bud + 3–6 leaves), sprinkled with water
  --[FIX 280–320 °C]--> [roll twice]--> [PILE 1.1 m high, ~28 °C, 12 h]-->
        microbes (Cyberlindnera yeast, Aspergillus; Klebsiella, Lactobacillus) supply polyphenol oxidase, cellulase, pectinase
        amino acids −48 %, soluble sugars −44 %, polyphenols −32 %, flavonoids −19 %
  --[dry 120–130 °C, or in the sun]--> primary dark tea --[press]--> Fu, Hei and Hua bricks, Qianliang (Fu bricks then "flower": storage.md ST3)
```

| Transition: what the next step receives | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| Fresh leaf → fixing | — | Mature leaves (bud + 3–6 leaves) sprinkled with water, fixed at 280–320 °C, rolled twice | Anhua, Hunan (standard DB43/T660-2011) | li2018-dark, Methods |
| Rolling → piling: rolled leaf | — | ~930 kg piled 1.1 m high at ~28 °C | same | li2018-dark, Methods |
| Piling 12 h → drying: amino acids | ↓↓ | **−48 %** (from the 6-h stage on) | 3 batches, 0–12 h | li2018-dark, Fig 1 |
| → soluble sugars | ↓ | Slight rise at 3 h, then **−44 %** | same | li2018-dark, Fig 1 |
| → tea polyphenols, flavonoids | ↓ | −32 % and −19 % (sharp fall after 9 h) | same | li2018-dark, Fig 1 |
| → enzymes | ↑ | Polyphenol oxidase 0 → 0.92 U (6 h); cellulase and pectinase 0 → ~0.2 U (3 h), all from microbes; the leaf's own peroxidase −75 % | same | li2018-dark, Fig 2 |
| Piling in the six-type model | — | Green tea re-wetted from 6.2 to 29.9 % water and piled 30 days: the pile-fermented leaf ≈ the finished dark tea | Model route | li2023-six, Figs 1C, 3C |
| Drying → pressing | — | 120–130 °C twice, or sun; pressed into Fu, Hei or Hua brick or Qianliang tea | | li2018-dark, Introduction, Methods |

**Tier:** A (B for the six-type model).

---

## PUERH1. Raw pu-erh: fix → roll → sun-dry → press → age

```
Large-leaf shoot --[spread, fix, roll]--> --[SUN-DRY about a day: > 60 % → < 10 % water]--> maocha (sun-dried green tea)
  --[press into cakes]--> --[AGE for years]--> raw pu-erh: harsh → awkward (years 3–5) → mellow and sweet (year 9)
```

| Transition: what the next step receives | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| Rolling → sun drying: rolled leaf | — | Large-leaf shoots, spread in the sun; moisture tested every 2 h | 100 batches, Simao, Yunnan | chen2022-sun, Methods |
| Sun drying → maocha | ↓ | From > 60 % to < 10 % water; air humidity, radiation and UV set the rate and the final quality | same | chen2022-sun, Results |
| Sun drying as the defining step | — | "The most crucial step and the basis for distinguishing raw pu-erh from other teas" | Claim (citing Lv 2013) | chen2022-sun, Introduction |
| Pressing and ageing → raw pu-erh | ∪ then ↑ | Score 92 (year 1) → **84** (year 4) → **94** (year 9); catechins and amino acids fall, theaflavins, thearubigins and theabrownins rise, caffeine unchanged | Vintages of one producer; warehouse samples | storage.md ST4 (xu2025-raw; ma2025-aa) |

**Tier:** B (C for the claim).

---

## PUERH2. Ripe pu-erh: maocha → wet piling → dry → press

```
Maocha + water (to ~20–40 %) --[pile ~1 m, 40–60 °C, turned every ~10 days, 30–60 days]-->
   EGCG ×0.02, polyphenols ×0.3–0.5, amino acids ×0.25, theabrownins ×4.7–5.8; caffeine ≈
   astringency 8 → 0, sweetness 0 → 6; liquor yellow-green → red-brown; "stale", then aged aroma
--[dry, press]--> ripe pu-erh
```

| Transition: what the next step receives | Dir. | Magnitude | Conditions | Source |
|---|---|---|---|---|
| Sun drying → piling: re-wetted maocha | — | Re-wetted to ~20–40 % water, piled ~1 m high, 40–60 °C inside | Yunnan industrial piles | storage.md ST1 (ma2017-ss; wang2023-pe) |
| Piling → drying: catechins, pigments | ↓↓ / ↑↑ | EGCG 59.7 → 1.0 mg/g (×0.02); polyphenols ×0.28–0.49; amino acids ×0.25; theabrownins ×4.7–5.8; caffeine ≈ | 35–36 days | storage.md ST1 (ma2017-ss; wang2023-pe) |
| → taste and colour | — | Astringency 8 → 0, sweetness 0 → 6 (0–10); score 85 → 82 (day 20) → 96 (day 60); liquor L* 92.7 → 53.4 | 60 days | storage.md ST2 (yang2025-pf) |

**Tier:** A.

---

## Cross-theme links

1. **Oolong tossing copies the leafhopper.** Both wound the leaf, raise jasmonic acid and release (E)-nerolidol, α-farnesene and indole (bug-bitten.md; OOLONG1). Oriental Beauty is the extreme case: leafhopper-bitten leaves, then heavy oxidation (60–80 %). (Tier A/C)
2. **Fixing decides what survives.** Green, yellow and dark tea keep their catechins into the finished leaf because fixing comes early (SIX1); black tea loses most of them because it comes last (96 % in Assam CTC tea; BLACK1; processing.md PR3). (Tier A)
3. **Heat after fixing costs umami everywhere.** Drying black tea removes 45 % of the theanine (processing.md PR5) and roasting oolong 52–81 % (OOLONG2). A high-theanine shaded or albino leaf (shade.md; cultivar.md CV2) keeps its advantage only as green or white tea. (Tier A/D)
4. **Damp heat, with and without microbes.** Yellowing and pile fermentation both keep a fixed leaf warm and wet. Yellowing lowers catechins moderately in 13 h; microbial piling takes EGCG to ×0.02 in 35 days (YELLOW1; PUERH2). (Tier A/B)
5. **White tea withers like a slow black tea.** Both lose water with living cells, and both raise caffeine during withering (+3 to +18 %, BLACK1; white tea has the most caffeine of the six types, SIX1). White tea is never rolled, so its catechins escape oxidation. (Tier A/B)

---

## Open conflicts between sources

| Topic | Source A | Source B | Likely reason |
|---|---|---|---|
| Where oolong's taste forms | Tossing: the tossed leaf is closest to the finished tea (li2023-six); most metabolites change at the 3rd tossing (hu2023-jgy) | Fixing: the largest change is before vs after fixing in Tieguanyin (li2024-tgy) | Cultivar: Tieguanyin reacts more to heat, Jinguanyin to tossing |
| Grassy aldehydes during tossing | Fall overall: "shaking … decreased the grassy odor" | Rise right after each shaking | Short-term vs overall trend, both in lin2016-shake |
| Soluble sugars in pile fermentation | Rise ×2.2 (wang2023-pe) | Fall −44 % in 12 h (li2018-dark), and in all four lines of chen2026-rp | Pile length and microbes: early fungal cellulases free sugars, later microbes consume them (storage.md) |
| Floral volatiles in roasting | Unchanged at 105 °C for 1–5 h (cao2021-roast) | Down after 120 °C for 6 h (sheibani2016) and at 130 °C (cao2021-roast) | A temperature threshold between 105 and 120 °C |
| Sweetness after roasting | Tasting panels: sweet aftertaste rises with roasting (cao2021-roast) | The cup effect derived from compounds (report, level ③): less sweet (low negative), because roasting destroys the sweet and umami amino acids | The panel's sweetness comes from roast products (gallic acid ×1.7, Maillard compounds) that the compound weights do not cover |

---

## Not retrieved

All sources used were downloaded. Found but not used: see [sources/index.md](../sources/index.md) section 16.

---

## Sources

- **li2023-six**, **xue2023**, **chen2020-wi**, **zhu2022-fe**, **wu2022-wt**: see processing.md.
- **ma2017-ss**, **wang2023-pe**, **yang2025-pf**, **xu2025-raw**, **ma2025-aa**: see storage.md.
- **gui2023-steam**: Gui, A., Gao, S., Zheng, P., Feng, Z., Liu, P., Ye, F., Wang, S., Xue, J., Xiang, J., Ni, D., & Yin, J. (2023). Dynamic Changes in Non-Volatile Components during Steamed Green Tea Manufacturing Based on Widely Targeted Metabolomic Analysis. *Foods*, *12*(7), 1551. https://doi.org/10.3390/foods12071551
- **yin2022-xm**: Yin, P., Wang, J. J., Kong, Y. S., Zhu, Y., Zhang, J. W., Liu, H., Wang, X., Guo, G. Y., Wang, G. M., & Liu, Z. H. (2022). Dynamic Changes of Volatile Compounds during the Xinyang Maojian Green Tea Manufacturing at an Industrial Scale. *Foods*, *11*(17), 2682. https://doi.org/10.3390/foods11172682
- **shi2022-pan**: Shi, Y., Zhu, Y., Ma, W., Lin, Z., & Lv, H. (2022). Characterisation of the volatile compounds profile of Chinese pan-fried green tea in comparison with baked green tea, steamed green tea, and sun-dried green tea using approaches of molecular sensory science. *Current Research in Food Science*, *5*, 1098-1107. https://doi.org/10.1016/j.crfs.2022.06.012
- **deng2022-wt**: Deng, X., Shang, H., Chen, J., Wu, J., Wang, T., Wang, Y., Zhu, C., & Sun, W. (2022). Metabolomics Combined with Proteomics Provide a Novel Interpretation of the Changes in Flavonoid Glycosides during White Tea Processing. *Foods*, *11*(9), 1226. https://doi.org/10.3390/foods11091226
- **sun2024-gy**: Sun, L., Wen, S., Zhang, S., Li, Q., Cao, J., Chen, R., Chen, Z., Zhang, Z., Li, Z., Li, Q., Lai, Z., & Sun, S. (2024). Study on flavor quality formation in green and yellow tea processing by means of UPLC-MS approach. *Food Chemistry: X*, *22*, 101342. https://doi.org/10.1016/j.fochx.2024.101342
- **fan2022-yl**: Fan, F. Y., Zhou, S. J., Qian, H., Zong, B. Z., Huang, C. S., Zhu, R. L., Guo, H. W., & Gong, S. Y. (2022). Effect of Yellowing Duration on the Chemical Profile of Yellow Tea and the Associations with Sensory Traits. *Molecules*, *27*(3), 940. https://doi.org/10.3390/molecules27030940
- **hu2023-jgy**: Hu, Q., Zheng, Y., Yang, Y., Ni, Z. X., Chen, B., Wu, Z., Huang, H., Wu, Q., Zhou, Z. w., Gao, S., Lai, Z., Lin, H., & Sun, Y. (2023). Widely targeted metabolomics analysis reveals the formation of nonvolatile flavor qualities during oolong tea manufacturing: a case study of Jinguanyin. *Frontiers in Nutrition*, *10*, 1283960. https://doi.org/10.3389/fnut.2023.1283960
- **li2024-tgy**: Li, Q., Hu, Q., Ou, X., He, J., Yu, X., Hao, Y., Zheng, Y., & Sun, Y. (2024). Insights into "Yin Rhyme": Analysis of nonvolatile components in Tieguanyin oolong tea during the manufacturing process. *Food Chemistry: X*, *23*, 101729. https://doi.org/10.1016/j.fochx.2024.101729
- **lin2016-shake**: Lin, S. Y., Lo, L. C., Chen, I. Z., & Chen, P. A. (2016). Effect of shaking process on correlations between catechins and volatiles in oolong tea. *Journal of Food and Drug Analysis*, *24*(3), 500-507. https://doi.org/10.1016/j.jfda.2016.01.011
- **zheng2022-wound**: Zheng, Y., Hu, Q., Yang, Y., Wu, Z., Wu, L., Wang, P., Deng, H., Ye, N., & Sun, Y. (2022). Architecture and Dynamics of the Wounding-Induced Gene Regulatory Network During the Oolong Tea Manufacturing Process (Camellia sinensis). *Frontiers in Plant Science*, *12*, 788469. https://doi.org/10.3389/fpls.2021.788469
- **sheibani2016**: Sheibani, E., Duncan, S. E., Kuhn, D. D., Dietrich, A. M., Newkirk, J. J., & O'Keefe, S. F. (2016). Changes in flavor volatile composition of oolong tea after panning during tea processing. *Food Science & Nutrition*, *4*(3), 456-468. https://doi.org/10.1002/fsn3.307
- **cao2021-roast**: Cao, Q. Q., Fu, Y. Q., Wang, J. Q., Zhang, L., Wang, F., Yin, J. F., & Xu, Y. Q. (2021). Sensory and chemical characteristics of Tieguanyin oolong tea after roasting. *Food Chemistry: X*, *12*, 100178. https://doi.org/10.1016/j.fochx.2021.100178
- **liu2021-wuyi**: Liu, X., Liu, Y., Li, P., Yang, J., Wang, F., Kim, E., Wu, Y., He, P., Li, B., & Tu, Y. (2021). Chemical characterization of Wuyi rock tea with different roasting degrees and their discrimination based on volatile profiles. *RSC Advances*, *11*(20), 12074-12085. https://doi.org/10.1039/d0ra09703a
- **deka2021**: Deka, H., Sarmah, P. P., Devi, A., Tamuly, P., & Karak, T. (2021). Changes in major catechins, caffeine, and antioxidant activity during CTC processing of black tea from North East India. *RSC Advances*, *11*(19), 11457-11467. https://doi.org/10.1039/d0ra09529j
- **ye2021-dry**: Ye, F., Qiao, X., Gui, A., Wang, S., Liu, P., Wang, X., Teng, J., Zheng, L., Feng, L., Han, H., Gao, S., & Zheng, P. (2021). Metabolomics Provides A Novel Interpretation of the Changes in Main Compounds during Black Tea Processing through Different Drying Methods. *Molecules*, *26*(21), 6739. https://doi.org/10.3390/molecules26216739
- **li2018-dark**: Li, Q., Chai, S., Li, Y., Huang, J., Luo, Y., Xiao, L., & Liu, Z. (2018). Biochemical Components Associated With Microbial Community Shift During the Pile-Fermentation of Primary Dark Tea. *Frontiers in Microbiology*, *9*, 1509. https://doi.org/10.3389/fmicb.2018.01509
- **chen2022-sun**: Chen, C., Zhang, W., Shan, Z., Zhang, C., Dong, T., Feng, Z., & Wang, C. (2022). Moisture contents and product quality prediction of Pu‐erh tea in sun‐drying process with image information and environmental parameters. *Food Science & Nutrition*, *10*(4), 1021-1038. https://doi.org/10.1002/fsn3.2699

Full author lists are in [sources/index.md](../sources/index.md).
