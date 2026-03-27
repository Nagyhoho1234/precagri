# Precision Agriculture Lecture Book — Source Material Coverage Matrix

*Updated 2026-03-27*

## Source Materials Inventory

### Books (converted to MD in books/md/)
| ID | Short Name | Type | Pages | Quality | Year |
|----|-----------|------|-------|---------|------|
| B1 | AI & Data Sciences for PA (Fiaz et al.) | Edited volume (Springer) | 320 | Good | 2026 |
| B2 | Hyperspectral & Multispectral Imaging (Zhao) | MDPI Special Issue (15 papers) | 302 | Fair | 2023-24 |
| B3 | Precision Agriculture (Stafford & Werner) | Conference proceedings (4th ECPA, 118 papers) | 782 | Good | 2003 |
| B4 | PA Technology for Crop Farming (Zhang) | Edited volume (CRC Press) | 382 | Good | 2016 |
| B5 | Precision Agriculture Basics (Shannon et al.) | Textbook (ASA/CSSA/SSSA) | 265 | Good | 2018 |
| B6 | PA for Sustainability (Oliver & Bishop) | Edited volume (Routledge) | 302 | Good | 2013 |
| B7 | Advances in PLF (Berckmans et al.) | Edited volume (Burleigh Dodds) | 443 | Good | 2022 |
| B8 | Precíziós MG helyzetkép (Vértesy, MATE) | Working paper (MATE Press) | 62 | Good | 2023 |

### Lecture Notes (in lecture notes/*/\_markdown/)
| ID | Short Name | Files | Language | Quality | Best For |
|----|-----------|-------|----------|---------|----------|
| L1 | Precíziós mezőgazdaság | 48 | HU/EN | 2/5 | Soil, Water (GIS labs) |
| L2 | Precíziós vízgazdálkodás | 23 | HU | 3/5 | Water/Irrigation |
| L3 | Hidroinformatika II | 48 | HU/EN | 2/5 | Soil, Water (GIS labs) |
| L4 | Remote sensing 2023 | 6 | HU/EN | 2/5 | Raw spectral data |
| L5 | Vízgazdálkodás műszaki alapjai | 26 | HU | 4/5 | Soil water, Irrigation |
| L6 | Sprinkler irrigation design | 4 | EN/HU | 4/5 | Irrigation design |
| L7 | Drought & excess water | 23 | EN | 3/5 | ET, Infiltration |
| L8 | Agricultural eng./PA | 4 | EN | 2/5 | Syllabus only |
| L9 | Környezettechnológia | ~30 | HU | 1/5 | OFF-TOPIC — skip |
| L10 | Öntözéstechnika | 2 | HU | 2/5 | Syllabus only |
| L11 | Vízrendezés | 5 | HU | 2/5 | Belvíz context |
| L12 | Mg vízgazd. tervezés | 2 | EN | 1/5 | Topic list only |

## Chapter-by-Chapter Coverage

### Part I: Foundations

#### Ch.1 — Why Precision Agriculture?
- **Coverage: EXCELLENT**
- B5: Ch.2 (Introduction to PA — definitions, history, motivation) **5/5**
- B6: Ch.1-3 (overview, food security, developing world) **5/5**
- B1: Partial (Ch.1 AI for food security, Ch.8 intro)
- B3: Moderate (adoption papers from DE/DK/SI/CN, developing countries)
- B4: Partial (Ch.1 history of PA)

#### Ch.2 — The Agricultural Landscape
- **Coverage: GOOD**
- B6: Ch.1/8 (soil variability as landscape driver, within-field variation) **4/5**
- B5: Ch.3 (Understanding and Identifying Variability) **4/5**
- L2: Lecture 4 (Carpathian Basin agroecology)
- L11: Belvíz/inland water context
- **Minor gap:** No dedicated pedology/crop biology fundamentals

#### Ch.3 — The Data Revolution in Farming
- **Coverage: GOOD**
- B5: Ch.5 (GIS basics), Ch.13 (PA Data Management) **3/5**
- B1: Ch.2 (Data Science for PA), Ch.10 (Smart Farming)
- B3: Metadata standards, data management papers
- B4: Ch.3 (Data Processing), Ch.8 (IoT in China), Ch.10 (future data standards)

### Part II: Sensing & Measurement

#### Ch.4 — Satellite & Aerial Remote Sensing
- **Coverage: EXCELLENT**
- B5: Ch.9 (Remote Sensing for Site-Specific Crop Management) **5/5**
- B6: Ch.5 (Remote sensing applications) **4/5**
- B1: Ch.13 (Remote Sensing)
- B2: 10+ papers on UAV platforms, satellite imagery
- B3: 10+ papers on airborne imagery, radiative transfer
- B4: Ch.2, 3, 6, 8 (sensing, platforms)
- L2: Lectures 12-13 (satellite systems)
- L4: Raw spectral data (Nyírbátor)

#### Ch.5 — Hyperspectral & Multispectral Imaging
- **Coverage: EXCELLENT**
- B2: Core topic (vegetation indices, spectral analysis, classification) **5/5**
- B3: 8+ papers on spectral methods
- B4: Ch.2, 3 (spectral analysis, NDVI)

#### Ch.6 — Proximal & In-Field Sensors
- **Coverage: EXCELLENT**
- B5: Ch.10 (Proximal Soil and Plant Sensing) **5/5**
- B6: Ch.6 (Proximal soil sensing — ECa, pH, gamma-ray, vis-NIR) **5/5**
- B7: Ch.1 (On-animal sensors) **4/5**
- B3: 10+ papers (soil EC, pH, ion-selective, gamma radiometrics)
- B4: Ch.2 (optical sensors, soil conductivity)
- L2: Lecture 2 (weather stations, lysimeters, radar)

#### Ch.7 — Positioning & Navigation
- **Coverage: GOOD**
- B5: Ch.4 (Satellite-based Positioning Systems for PA) **5/5**
- B7: Ch.5 (GNSS/GPS for cattle tracking), Ch.13 (virtual fencing) **3/5**
- B1: Ch.4 (GIS/GPS basics)
- B3: 4 papers (GPS accuracy, geo-referencing)
- B4: Ch.4, 5 (GPS, guidance systems)

### Part III: Soil & Water

#### Ch.8 — Understanding Soil Variability
- **Coverage: EXCELLENT**
- B5: Ch.7 (Soil Variability and Fertility Management) **5/5**
- B6: Ch.1, 4, 8, CS1 (variograms, kriging, management zones) **5/5**
- B3: 10+ papers (soil sensing, conductivity, spatial analysis)
- B4: Ch.1, 3, 4 (soil mapping, management zones)
- L1/L3: Soil mapping exercises (kriging, chemistry, physics)
- L5: Soil water properties, pF curves

#### Ch.9 — Water Management & Irrigation
- **Coverage: EXCELLENT (strongest chapter)**
- B6: Ch.10 (Site-specific irrigation water management) **4/5**
- B1: Ch.12 (Smart Irrigation)
- B3: 4 papers (VR irrigation, crop water stress)
- L1/L3: CROPWAT, SWAT, CU/DU
- L2: Core topic (12+ files on precision water management)
- L5: Soil water, drainage, irrigation design (4/5 quality)
- L6: Sprinkler design theory + worked problems (4/5 quality)
- L7: ET, infiltration, AquaCrop

#### Ch.10 — Nutrient Management
- **Coverage: GOOD**
- B5: Ch.7 (Fertility Management) **4/5**
- B6: Ch.4, CS4 (VRT potassium, cotton NPK) **3/5**
- B3: 12+ papers (VR N fertilization, site-specific lime, nutrient mapping)
- B4: Ch.4, 6 (VRT fertilization, N sensing)
- L1/L3: Soil nutrient maps (P2O5, K2O, NO3)
- B2: Moderate (chlorophyll, nitrogen estimation)

### Part IV: Crop Management

#### Ch.11 — Variable Rate Technology
- **Coverage: EXCELLENT**
- B5: Ch.12 (Precision Variable Equipment) **5/5**
- B6: Ch.4, 8, 9 (VR fertilizer, management zones, VR herbicide) **3/5**
- B3: 10+ papers (VR fertilizer, herbicide, seeding)
- B4: Ch.4, 6, 10 (core VRT topic)

#### Ch.12 — Crop Health Monitoring & Protection
- **Coverage: EXCELLENT**
- B5: Ch.8 (Pest Measurement and Management) **4/5**
- B6: Ch.9 (Precision weed management) **3/5**
- B1: Ch.3 (Pest/Disease), Ch.7 (Phenotyping), Ch.9 (Climate/Pathogens)
- B2: Rice blast, corn smut, wheat lodging detection
- B3: 10+ papers (weed detection, disease, pest management)
- B4: Ch.2, 6 (disease detection, weed sensing)

#### Ch.13 — Yield Monitoring & Mapping
- **Coverage: EXCELLENT**
- B5: Ch.6 (Yield Monitoring and Mapping) **5/5**
- B3: 8 papers (yield maps, zone delineation, data cleaning)
- B4: Ch.4, 8, 10 (yield monitors, yield map analysis)
- L2: Lectures 12-13 (yield estimation from RS)

### Part V: Data & Intelligence

#### Ch.14 — Data Pipelines & Management
- **Coverage: GOOD**
- B5: Ch.13 (PA Data Management) **4/5**
- B7: Ch.1, 6 (PLF data management, ML for decisions) **3/5**
- B4: Ch.3, 10 (data handling, standards, cloud)
- B3: 5-6 papers (metadata, interoperability, GIS)
- B1: Ch.2, Ch.14 (data governance)

#### Ch.15 — AI & Machine Learning in Agriculture
- **Coverage: GOOD**
- B1: Ch.1, 5, 11 (strong — multiple chapters on ML) **4/5**
- B2: U-Net, PSPNet, SVM, RF, XGBoost extensively **4/5**
- B7: Ch.4, 6 (deep learning for vision, ML for PLF) **3/5**
- B3: 5 papers (neural nets, data mining — dated)
- **Minor gap:** Missing modern LLM/foundation model applications

#### Ch.16 — Decision Support Systems
- **Coverage: OK**
- B5: Ch.14 (On-Farm Replicated Strip Trials) **3/5**
- B6: Ch.4, 12 (decision-making under uncertainty, optimization) **2/5**
- B3: 5 papers (decision rules, optimization)
- L7: AquaCrop, CropWat mentioned
- **Gap:** No systematic DSS architecture treatment — supplement with domain knowledge

### Part VI: Broader Context

#### Ch.17 — Economics of Precision Agriculture
- **Coverage: EXCELLENT**
- B5: Ch.16 (Economics of Precision Farming) **5/5**
- B6: Ch.11 (Economics of PA — adoption barriers, cost-benefit, risk) **5/5**
- B8: Hungarian PA market economics, adoption data **4/5**
- B3: 6-7 papers (adoption surveys from DE/DK/SI/CN)

#### Ch.18 — Precision Livestock & Beyond
- **Coverage: EXCELLENT**
- B7: Entire book (13 chapters — sensors, health, reproduction, housing, feeding, milking, grazing) **5/5**
- **Minor gap:** Aquaculture, genomics, PLF economics — supplement with domain knowledge

#### Ch.19 — The Future
- **Coverage: OK**
- B4: Ch.10 (future requirements — good but dated 2016)
- B1: Ch.10 (smart farming trends)
- B7: Per-chapter future trends sections
- B8: Hungarian autonomous machinery, drones outlook
- **Action:** Supplement with current domain knowledge on robotics, digital twins, AI

#### Ch.20 — Hungarian Case Studies
- **Coverage: GOOD**
- B8: Dedicated Hungarian PA report (market, technology, economics) **4/5**
- L2: Lecture 4 (Carpathian Basin agroecology, Debrecen)
- L1/L3: Nyírbátor climate/soil data, Tokaj GIS, Duna-Tisza groundwater
- L4: Nyírbátor corn spectral data
- L11: Belvíz/inland water context
- **Action:** Enrich with own research + Hungarian journal references

## Summary

| Coverage Level | Chapters |
|---|---|
| **EXCELLENT** (multiple deep sources) | 1, 4, 5, 6, 8, 9, 11, 12, 13, 17, 18 |
| **GOOD** (adequate sources) | 2, 3, 7, 10, 14, 15, 20 |
| **OK** (workable, supplement needed) | 16, 19 |
| **GAP** | None |
