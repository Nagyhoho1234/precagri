# Precision Agriculture Lecture Book — Source Material Coverage Matrix

*Generated 2026-03-27*

## Source Materials Inventory

### Books (converted to MD in books/md/)
| ID | Short Name | Type | Pages | Quality | Year |
|----|-----------|------|-------|---------|------|
| B1 | AI & Data Sciences for PA | Edited volume (Springer) | 320 | Good | 2026 |
| B2 | Hyperspectral & Multispectral Imaging | MDPI Special Issue (15 papers) | 302 | Fair | 2023-24 |
| B3 | Precision Agriculture (Stafford & Werner) | Conference proceedings (4th ECPA, 118 papers) | 782 | Good | 2003 |
| B4 | PA Technology for Crop Farming (Zhang) | Edited volume (CRC Press) | 382 | Good | 2016 |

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
| L9 | Környezettechnológia | ~30 | HU | 1/5 | OFF-TOPIC |
| L10 | Öntözéstechnika | 2 | HU | 2/5 | Syllabus only |
| L11 | Vízrendezés | 5 | HU | 2/5 | Belvíz context |
| L12 | Mg vízgazd. tervezés | 2 | EN | 1/5 | Topic list only |

## Chapter-by-Chapter Coverage

### Part I: Foundations

#### Ch.1 — Why Precision Agriculture?
- **Coverage: OK (thin)**
- B1: Partial (Ch.1 AI for food security, Ch.8 intro)
- B3: Moderate (adoption papers from DE/DK/SI/CN, developing countries)
- B4: Partial (Ch.1 history of PA)
- **Gaps:** No single comprehensive "why PA" narrative. No economic argument. No European/Hungarian motivation.
- **Recommendation:** Need Srinivasan (2024) or Shannon et al. (2018)

#### Ch.2 — The Agricultural Landscape
- **Coverage: GAP**
- L2: Good on Carpathian Basin agroecology (Lecture 4)
- L11: Belvíz/inland water context
- B1: Ch.9 climate change impacts (tangential)
- **Gaps:** No soil science fundamentals, no crop biology, no landscape ecology
- **Recommendation:** Need Brady & Weil or similar soil/landscape textbook

#### Ch.3 — The Data Revolution in Farming
- **Coverage: Good**
- B1: Ch.2 (Data Science for PA), Ch.10 (Smart Farming)
- B3: Metadata standards, data management papers
- B4: Ch.3 (Data Processing), Ch.8 (IoT in China), Ch.10 (future data standards)
- **Gaps:** Missing modern cloud/edge computing, smartphone apps

### Part II: Sensing & Measurement

#### Ch.4 — Satellite & Aerial Remote Sensing
- **Coverage: EXCELLENT**
- B1: Ch.13 (Remote Sensing)
- B2: 10+ papers on UAV platforms, satellite imagery
- B3: 10+ papers on airborne imagery, radiative transfer
- B4: Ch.2, 3, 6, 8 (sensing, platforms)
- L2: Lectures 12-13 (satellite systems)
- L4: Raw spectral data (Nyírbátor)

#### Ch.5 — Hyperspectral & Multispectral Imaging
- **Coverage: EXCELLENT**
- B2: Core topic (vegetation indices, spectral analysis, classification)
- B3: 8+ papers on spectral methods
- B4: Ch.2, 3 (spectral analysis, NDVI)

#### Ch.6 — Proximal & In-Field Sensors
- **Coverage: Good**
- B3: 10+ papers (soil EC, pH, ion-selective, gamma radiometrics)
- B4: Ch.2 (optical sensors, soil conductivity)
- B1: Ch.8 (IoT sections), Ch.12 (soil moisture)
- L2: Lecture 2 (weather stations, lysimeters, radar)

#### Ch.7 — Positioning & Navigation
- **Coverage: OK**
- B1: Ch.4 (GIS/GPS basics)
- B3: 4 papers (GPS accuracy, geo-referencing)
- B4: Ch.4, 5 (GPS, guidance systems)
- **Gaps:** No RTK detail, no GNSS corrections, no auto-steer

### Part III: Soil & Water

#### Ch.8 — Understanding Soil Variability
- **Coverage: Good**
- B3: 10+ papers (soil sensing, conductivity, spatial analysis, kriging)
- B4: Ch.1, 3, 4 (soil mapping, management zones)
- L1/L3: Soil mapping exercises (kriging, chemistry, physics)
- L5: Soil water properties, pF curves
- **Gaps:** Missing pedology fundamentals

#### Ch.9 — Water Management & Irrigation
- **Coverage: EXCELLENT (strongest chapter)**
- B1: Ch.12 (Smart Irrigation)
- B3: 4 papers (VR irrigation, crop water stress)
- L1/L3: CROPWAT, SWAT, CU/DU
- L2: Core topic (12+ files on precision water management)
- L5: Soil water, drainage, irrigation design (4/5 quality)
- L6: Sprinkler design theory + worked problems (4/5 quality)
- L7: ET, infiltration, AquaCrop

#### Ch.10 — Nutrient Management
- **Coverage: Good**
- B3: 12+ papers (VR N fertilization, site-specific lime, nutrient mapping)
- B4: Ch.4, 6 (VRT fertilization, N sensing)
- L1/L3: Soil nutrient maps (P2O5, K2O, NO3)
- B2: Moderate (chlorophyll, nitrogen estimation)

### Part IV: Crop Management

#### Ch.11 — Variable Rate Technology
- **Coverage: Good**
- B3: 10+ papers (VR fertilizer, herbicide, seeding)
- B4: Ch.4, 6, 10 (core VRT topic)
- B1: Weak mentions only

#### Ch.12 — Crop Health Monitoring & Protection
- **Coverage: EXCELLENT**
- B1: Ch.3 (Pest/Disease), Ch.7 (Phenotyping), Ch.9 (Climate/Pathogens)
- B2: Rice blast, corn smut, wheat lodging detection
- B3: 10+ papers (weed detection, disease, pest management)
- B4: Ch.2, 6 (disease detection, weed sensing)

#### Ch.13 — Yield Monitoring & Mapping
- **Coverage: Good**
- B3: 8 papers (yield maps, zone delineation, data cleaning)
- B4: Ch.4, 8, 10 (yield monitors, yield map analysis)
- L2: Lectures 12-13 (yield estimation from RS)

### Part V: Data & Intelligence

#### Ch.14 — Data Pipelines & Management
- **Coverage: Good**
- B4: Ch.3, 10 (data handling, standards, cloud)
- B3: 5-6 papers (metadata, interoperability, GIS)
- B1: Ch.2, Ch.14 (data governance)

#### Ch.15 — AI & Machine Learning in Agriculture
- **Coverage: Good**
- B1: Ch.1, 5, 11 (strong — multiple chapters with overlap)
- B2: U-Net, PSPNet, SVM, RF, XGBoost extensively
- B3: 5 papers (neural nets, data mining — dated)
- **Gaps:** Missing modern LLM/foundation model applications

#### Ch.16 — Decision Support Systems
- **Coverage: OK (thin)**
- B3: 5 papers (decision rules, optimization)
- B4: Ch.3 briefly
- L7: AquaCrop, CropWat mentioned
- **Gaps:** No systematic DSS architecture treatment

### Part VI: Broader Context

#### Ch.17 — Economics of Precision Agriculture
- **Coverage: WEAK**
- B3: 6-7 papers (adoption surveys from DE/DK/SI/CN)
- B4: Minimal
- **Gaps:** No cost-benefit analysis, no ROI framework, no adoption barriers
- **Recommendation:** Need Shannon et al. (2018) or Stafford (2019)

#### Ch.18 — Precision Livestock & Beyond
- **Coverage: GAP (zero)**
- No source material from any book or lecture notes
- **Recommendation:** Need Berckmans & Guarino (2017)

#### Ch.19 — The Future
- **Coverage: OK**
- B4: Ch.10 (future requirements — good but dated 2016)
- B1: Ch.10 (smart farming trends)
- **Gaps:** Missing robotics, autonomous systems, digital twins, modern cloud/AI

#### Ch.20 — Hungarian Case Studies
- **Coverage: GAP (no dedicated source)**
- Scattered Hungarian data: Nyírbátor climate/soil, Tokaj GIS, Duna-Tisza groundwater, Carpathian Basin agroecology
- L2: Lecture 4 (agroecology), L11 (belvíz)
- **Action:** Compile from own research + Hungarian ag journals
