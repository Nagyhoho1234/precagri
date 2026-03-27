# Appendix A: Practical Exercises

This appendix provides twenty hands-on exercises, one aligned with each chapter of the book. The exercises range from desktop GIS analysis and statistical interpretation to field data collection protocols and economic feasibility assessments. They are designed to reinforce the concepts discussed in the main text and to give students practical experience with the tools, data, and workflows that underpin modern precision agriculture.

Each exercise specifies an objective, the tools and data required, step-by-step instructions, and the expected deliverables. Many exercises use freely available software (QGIS, R, Python, Google Earth Engine) and open data sources listed in Appendix C. Where proprietary tools are referenced, open-source alternatives are noted.

---

## Exercise 1: Mapping the Case for Precision Agriculture

**Chapter Reference:** Chapter 1 — Why Precision Agriculture?

**Objective:** Quantify within-field yield variability to demonstrate why uniform management is suboptimal.

**Required Tools/Data:**
- QGIS (free, open-source)
- Sample yield monitor dataset (CSV with latitude, longitude, yield values — provided on the course platform or obtained from a university extension dataset, public research repository, or another yield-monitor data source)
- Spreadsheet software (Excel, LibreOffice Calc)

**Step-by-Step Instructions:**
1. Import the yield monitor CSV into QGIS as a delimited text layer, using the longitude and latitude columns for geometry.
2. Symbolize the points using a graduated color ramp based on the yield column. Classify into five quantile classes.
3. Calculate basic descriptive statistics for the yield column (mean, standard deviation, coefficient of variation, minimum, maximum) using the field calculator or by exporting to a spreadsheet.
4. Create a histogram of yield values in a spreadsheet or in R/Python.
5. Write a one-page summary (300--500 words) interpreting the spatial pattern. Where are the high-yield and low-yield zones? What might explain the pattern? How much yield (and revenue) is lost by applying a uniform management rate optimized for the field average?

**Expected Deliverables:**
- A styled yield point map exported as a PDF or image.
- A table of descriptive statistics.
- A histogram of yield distribution.
- A written interpretation (one page).

---

## Exercise 2: Characterizing Landscape Variability

**Chapter Reference:** Chapter 2 — The Agricultural Landscape

**Objective:** Use a digital elevation model (DEM) to derive topographic attributes that influence within-field variability.

**Required Tools/Data:**
- QGIS with SAGA or GRASS GIS processing provider
- A DEM tile covering an agricultural area (e.g., EU-DEM from Copernicus, SRTM from USGS, or DDM-5 for Hungary from FÖMI)
- Field boundary polygon (draw your own or use a MePAR parcel)

**Step-by-Step Instructions:**
1. Load the DEM into QGIS. Clip it to the field boundary using Raster > Extraction > Clip Raster by Mask Layer.
2. Derive slope (degrees) using SAGA > Terrain Analysis > Slope.
3. Derive aspect using the same toolbox.
4. Derive the Topographic Wetness Index (TWI) using SAGA > Terrain Analysis > SAGA Wetness Index.
5. Create a four-panel map layout showing elevation, slope, aspect, and TWI side by side, all clipped to the field boundary.
6. Identify zones where water is likely to accumulate (high TWI) and zones prone to erosion (steep slope). Annotate the map.

**Expected Deliverables:**
- A four-panel map layout (PDF or image).
- A brief written analysis (300 words) linking topographic attributes to expected agronomic variability.

---

## Exercise 3: Building a Farm Data Inventory

**Chapter Reference:** Chapter 3 — The Data Revolution in Farming

**Objective:** Catalog all data streams available on a real or hypothetical farm and assess their spatial, temporal, and thematic resolution.

**Required Tools/Data:**
- Spreadsheet software
- Access to a real farm's data (if available) or use the hypothetical farm description provided on the course platform

**Step-by-Step Instructions:**
1. List every data source available on the farm (e.g., yield monitor, soil samples, weather station, satellite imagery subscriptions, soil electrical conductivity maps, as-applied maps, drone flights, scouting reports).
2. For each data source, record: data type (raster/vector/tabular), spatial resolution or sampling density, temporal frequency, file format, storage location, and estimated annual data volume.
3. Classify each source into one of the categories from Chapter 3: remote sensing, proximal sensing, manual observation, machine-generated, or external/third-party.
4. Identify gaps: which agronomically important variables (e.g., soil organic carbon, pest pressure, microclimate) are not currently measured?
5. Propose three additions to the data infrastructure, ranked by expected cost-benefit ratio, with brief justifications.

**Expected Deliverables:**
- A completed data inventory spreadsheet.
- A one-page gap analysis and recommendation memo.

---

## Exercise 4: Satellite Image Acquisition and NDVI Calculation

**Chapter Reference:** Chapter 4 — Satellite and Aerial Remote Sensing

**Objective:** Download a Sentinel-2 satellite image, calculate NDVI, and interpret the result for an agricultural field.

**Required Tools/Data:**
- Copernicus Browser (https://browser.dataspace.copernicus.eu/) or Google Earth Engine
- QGIS with the Semi-Automatic Classification Plugin (SCP) or SNAP (ESA)
- A field boundary polygon

**Step-by-Step Instructions:**
1. Navigate to the Copernicus Browser. Search for Sentinel-2 Level-2A (atmospherically corrected) imagery over your area of interest during the growing season. Select an image with less than 10% cloud cover.
2. Download the B04 (Red) and B08 (NIR) bands at 10 m resolution.
3. Load both bands into QGIS. Use the Raster Calculator to compute NDVI: (B08 − B04) / (B08 + B04).
4. Clip the NDVI raster to your field boundary.
5. Apply a green-to-brown color ramp (e.g., RdYlGn). Classify into five equal-interval classes.
6. Overlay the field boundary. Add a north arrow, scale bar, and legend. Export the map.
7. Repeat steps 1--6 for a second date (e.g., early vs. late growing season) and compare the two NDVI maps.

**Expected Deliverables:**
- Two NDVI maps (early and late season) exported as images or PDFs.
- A 300-word interpretation comparing the two dates and identifying areas of concern (low NDVI, unexpected patterns).

---

## Exercise 5: Spectral Analysis of Crop Stress

**Chapter Reference:** Chapter 5 — Hyperspectral and Multispectral Imaging

**Objective:** Calculate and compare multiple vegetation indices from a multispectral image to assess different dimensions of crop status.

**Required Tools/Data:**
- A Sentinel-2 Level-2A image (all 13 bands) or a sample hyperspectral dataset
- QGIS or SNAP
- Spreadsheet or R/Python for plotting

**Step-by-Step Instructions:**
1. Load the Sentinel-2 image into QGIS or SNAP.
2. Calculate the following indices using the raster calculator or Band Maths:
   - NDVI = (B08 − B04) / (B08 + B04) — general vegetation vigor.
   - NDRE = (B08 − B05) / (B08 + B05) — chlorophyll/nitrogen status (Red Edge).
   - NDMI = (B08 − B11) / (B08 + B11) — moisture stress.
   - EVI = 2.5 × (B08 − B04) / (B08 + 6 × B04 − 7.5 × B02 + 1) — enhanced vegetation index.
3. Clip all four index rasters to the field boundary.
4. Sample 20--30 random points within the field. Extract the four index values at each point.
5. Create a scatterplot matrix (NDVI vs. NDRE, NDVI vs. NDMI, NDRE vs. NDMI, etc.) in R, Python, or a spreadsheet.
6. Identify points where the indices disagree (e.g., high NDVI but low NDMI, suggesting vigorous but water-stressed vegetation). Mark these on the map.

**Expected Deliverables:**
- Four index maps (one per index) in a single layout.
- A scatterplot matrix.
- A 400-word interpretation discussing what each index reveals and where they diverge.

---

## Exercise 6: Interpreting Proximal Sensor Data

**Chapter Reference:** Chapter 6 — Proximal and In-Field Sensors

**Objective:** Process and map an apparent electrical conductivity (ECa) dataset collected with a mobile soil sensor.

**Required Tools/Data:**
- QGIS
- Sample ECa dataset (CSV with coordinates, shallow ECa, and deep ECa values — provided on the course platform or simulated)
- Optionally: R or Python with gstat or scikit-learn for interpolation

**Step-by-Step Instructions:**
1. Import the ECa CSV into QGIS as a point layer.
2. Clean the data: remove points with ECa values below 0 or above a physically plausible threshold (e.g., > 150 mS/m for non-saline soils). Remove duplicate coordinates.
3. Symbolize the shallow ECa and deep ECa as two separate graduated point maps.
4. Interpolate both layers to continuous rasters using Inverse Distance Weighting (IDW) in QGIS (Processing > Interpolation > IDW) or ordinary kriging in R.
5. Compare the shallow and deep ECa maps. Where do they agree? Where do they diverge? What soil properties might explain the patterns (e.g., clay content, moisture, salinity)?
6. Overlay a soil type boundary map (if available) and assess how well the ECa patterns align with mapped soil units.

**Expected Deliverables:**
- Two interpolated ECa maps (shallow and deep) in a single layout.
- A 400-word interpretation linking ECa patterns to probable soil properties.

---

## Exercise 7: GNSS Data Quality Assessment

**Chapter Reference:** Chapter 7 — Positioning and Navigation

**Objective:** Evaluate the positional accuracy of a GNSS receiver under different correction modes and environments.

**Required Tools/Data:**
- A GNSS receiver capable of logging raw positions (even a smartphone with a GPS logging app such as GPSTest or Geo++ RINEX Logger)
- QGIS
- A known reference point (e.g., a survey benchmark, a corner of a building visible on high-resolution imagery)

**Step-by-Step Instructions:**
1. Stand at the reference point and log positions for 5 minutes at 1 Hz (i.e., collect ~300 fixes). If possible, repeat with different correction modes (standalone, SBAS/EGNOS, RTK if available).
2. Export the logged positions as a CSV (latitude, longitude, altitude, fix type, HDOP).
3. Import into QGIS. Reproject to a local projected CRS (e.g., EOV/EPSG:23700 for Hungary, or UTM).
4. Calculate the offset of each logged point from the known reference coordinates. Compute mean error, standard deviation, CEP50 (circular error probable at 50%), and CEP95.
5. Plot the scatter of positions around the reference point. Color-code by fix type or HDOP.
6. If multiple correction modes were tested, compare their accuracy statistics in a table.

**Expected Deliverables:**
- A scatter plot of logged positions around the reference point.
- A table of accuracy statistics by correction mode.
- A 300-word discussion of how correction mode and HDOP affect positional accuracy and what this means for precision agriculture applications (e.g., auto-steering, soil sampling, boundary mapping).

---

## Exercise 8: Soil Sampling Design and Geostatistical Analysis

**Chapter Reference:** Chapter 8 — Understanding Soil Variability

**Objective:** Design a soil sampling scheme, perform semivariogram analysis, and create a kriged nutrient map.

**Required Tools/Data:**
- QGIS
- R with the gstat and sp (or sf and stars) packages, or Python with scikit-gstat and scikit-learn
- A soil nutrient dataset (e.g., phosphorus or potassium values at known coordinates — provided on the course platform or from a public soil survey)
- A field boundary polygon

**Step-by-Step Instructions:**
1. Load the field boundary into QGIS. Generate a grid-based sampling design at 50 m spacing using Vector > Research Tools > Regular Points. Then generate a second design using stratified random sampling (use a management zone or ECa map to define strata). Compare the two designs visually.
2. Import the existing soil nutrient dataset. Plot the sample points in QGIS, symbolized by nutrient concentration.
3. In R (or Python), fit an empirical semivariogram to the nutrient data. Identify the nugget, sill, and range. Fit a theoretical model (spherical, exponential, or Gaussian).
4. Perform ordinary kriging to produce a continuous predicted surface and a kriging variance (uncertainty) surface.
5. Export both surfaces to GeoTIFF. Load them into QGIS and style them with appropriate color ramps.
6. Delineate management zones by classifying the kriged surface into three classes (low, medium, high nutrient status).

**Expected Deliverables:**
- A map comparing grid and stratified random sampling designs.
- A semivariogram plot with fitted model and annotated parameters.
- A kriged nutrient map and a kriging variance map.
- A management zone map derived from the kriged surface.
- A 500-word report discussing the spatial structure of the nutrient, the quality of the kriging prediction, and how the management zones could be used to guide variable-rate fertilization.

---

## Exercise 9: Irrigation Scheduling with the Water Balance Method

**Chapter Reference:** Chapter 9 — Water Management and Irrigation

**Objective:** Build a simple daily soil water balance model to determine when and how much to irrigate.

**Required Tools/Data:**
- Spreadsheet software (Excel or LibreOffice Calc) or R/Python
- Daily weather data for a growing season (temperature, precipitation, reference ET or data to compute it — available from OMSZ for Hungary, or from NASA POWER globally)
- Crop coefficient (Kc) curve for a crop of your choice (values in FAO Irrigation and Drainage Paper 56, available free online)
- Soil water-holding capacity parameters (field capacity, wilting point, root zone depth — estimate from soil texture using a pedotransfer function or table)

**Step-by-Step Instructions:**
1. Set up a daily spreadsheet with columns: Date, Tmax, Tmin, Precipitation, ET0 (reference evapotranspiration), Kc, ETc (= ET0 × Kc), Effective Rainfall, Soil Water Content, Irrigation.
2. Compute ET0 using the Hargreaves equation (or use pre-computed values from NASA POWER).
3. Initialize soil water content at field capacity on Day 1.
4. For each subsequent day: new soil water = previous day's water + effective rainfall − ETc. If soil water drops below the management allowed depletion (MAD, typically 50% of available water), trigger an irrigation event that refills to field capacity.
5. Plot soil water content over the season, with horizontal lines for field capacity, MAD threshold, and wilting point. Mark irrigation events.
6. Summarize: total number of irrigation events, total irrigation depth (mm), total ETc, irrigation efficiency (ETc / total water applied including rain).

**Expected Deliverables:**
- A completed daily water balance spreadsheet.
- A time-series chart of soil water content with irrigation events marked.
- A summary table of seasonal water use statistics.
- A 300-word interpretation: was the irrigation scheduling reasonable? How would it change in a drier or wetter year?

---

## Exercise 10: Variable-Rate Fertilizer Prescription Map

**Chapter Reference:** Chapter 10 — Nutrient Management

**Objective:** Create a variable-rate nitrogen prescription map using a yield goal approach and soil test data.

**Required Tools/Data:**
- QGIS
- Management zone map (from Exercise 8 or provided)
- Soil test results (nitrogen or nitrate-N) by zone
- Yield goal for the target crop (e.g., 8 t/ha winter wheat)
- Nitrogen recommendation algorithm (e.g., the mass balance approach: N_rate = (Yield_goal × N_uptake_per_ton − Soil_N_supply − Other_credits) / Fertilizer_efficiency)

**Step-by-Step Instructions:**
1. Load the management zone map into QGIS.
2. Join the soil test results to the zone polygons (by zone ID).
3. In the attribute table, add a new column and calculate the recommended N rate for each zone using the mass balance formula. Use realistic parameter values (e.g., N uptake = 25 kg N per ton of wheat grain, fertilizer efficiency = 0.7).
4. Symbolize the zones by recommended N rate using a sequential color ramp (light = low rate, dark = high rate).
5. Calculate the total fertilizer cost for: (a) the uniform field-average rate and (b) the variable-rate prescription. Compute the difference in cost and the difference in environmental N surplus.
6. Export the prescription map in a format compatible with a VRT controller (e.g., shapefile with a RATE column, or an ISOXML task file if tools permit).

**Expected Deliverables:**
- A variable-rate N prescription map (PDF/image).
- A comparison table: uniform vs. variable-rate total N applied, cost, and estimated surplus.
- A 300-word discussion of the agronomic and environmental benefits of the variable-rate approach.

---

## Exercise 11: Simulating a VRT Application

**Chapter Reference:** Chapter 11 — Variable Rate Technology

**Objective:** Simulate a variable-rate seeding operation and evaluate how well the as-applied map matches the prescription.

**Required Tools/Data:**
- QGIS
- A prescription map (shapefile with target seeding rates by zone — from Exercise 10, adapted for seeding, or provided)
- A simulated as-applied map (CSV or shapefile representing what the planter actually applied — provided on the course platform, or generated by adding random noise to the prescription)

**Step-by-Step Instructions:**
1. Load both the prescription map and the as-applied map into QGIS.
2. If the as-applied data is point-based, interpolate it to a raster using IDW.
3. Use the Raster Calculator to compute the difference map: As-Applied minus Prescription.
4. Classify the difference map into categories: under-applied (< −10%), within tolerance (−10% to +10%), over-applied (> +10%).
5. Calculate the percentage of the field area in each category.
6. Identify spatial patterns in the error: does the controller overshoot at zone boundaries? Does it lag behind when transitioning from a high rate to a low rate?

**Expected Deliverables:**
- A side-by-side map of prescription vs. as-applied rates.
- A difference map classified into under/within/over categories.
- A summary table with area percentages in each category.
- A 300-word analysis of VRT controller performance and suggestions for improvement (e.g., increasing lookahead distance, using higher-resolution zones).

---

## Exercise 12: Detecting Crop Stress from Drone Imagery

**Chapter Reference:** Chapter 12 — Crop Health Monitoring and Protection

**Objective:** Use high-resolution drone imagery to detect and map zones of crop stress, and propose a site-specific treatment plan.

**Required Tools/Data:**
- QGIS
- A multispectral drone orthomosaic (GeoTIFF with at least Red, Green, Blue, NIR bands — provided on the course platform or from OpenDroneMap sample datasets)
- Field boundary polygon

**Step-by-Step Instructions:**
1. Load the orthomosaic into QGIS. Visually inspect it in true color (RGB) and false color (NIR-R-G) composites.
2. Calculate NDVI and, if a Red Edge band is available, NDRE.
3. Apply an unsupervised classification (K-Means clustering with 4--5 classes) to the NDVI raster using the Semi-Automatic Classification Plugin or Processing toolbox.
4. Interpret the classes: which likely represent healthy crop, mild stress, severe stress, bare soil, and non-crop features (e.g., wheel tracks, headlands)?
5. Convert the "severe stress" class to a polygon. This polygon represents the zone that would receive a targeted scouting visit or a site-specific pesticide application.
6. Calculate the area of the stress zone as a percentage of the total field area. Estimate the pesticide savings compared to a whole-field broadcast application.

**Expected Deliverables:**
- An NDVI map derived from drone imagery.
- A classified stress map with legend.
- A polygon delineating the treatment zone.
- A 400-word report including pesticide savings estimate and a recommended scouting/treatment plan.

---

## Exercise 13: Yield Map Cleaning and Multi-Year Analysis

**Chapter Reference:** Chapter 13 — Yield Monitoring and Mapping

**Objective:** Clean a raw yield monitor dataset, identify and remove common errors, and perform a multi-year yield stability analysis.

**Required Tools/Data:**
- QGIS
- R or Python (with tidyverse/pandas and sf/geopandas)
- Raw yield monitor datasets for the same field across 3+ years (provided on the course platform or from public sources such as the Iowa Soybean Association's On-Farm Network)

**Step-by-Step Instructions:**
1. Import the raw yield data for Year 1 into QGIS. Identify visually obvious errors: points at field edges (combine header delay), points with zero or impossibly high yield, clusters near field entry/exit points.
2. In R or Python, apply a systematic cleaning protocol:
   a. Remove points with yield = 0 or yield > (mean + 3 × SD).
   b. Remove points with grain moisture outside a plausible range.
   c. Remove points within a buffer (e.g., 15 m) of the field boundary (header engagement/disengagement artifacts).
   d. Remove points with speed < 1 km/h or speed > (mean + 2 × SD).
   e. Apply a local spatial outlier filter (e.g., flag points whose yield deviates by more than 2 SD from the mean of their 8 nearest neighbors).
3. Repeat for all available years. Interpolate each cleaned dataset to a common raster grid (e.g., 10 m resolution) using IDW or kriging.
4. Compute a multi-year mean yield raster and a coefficient of variation (CV) raster.
5. Classify the field into four quadrants: (1) high mean / low CV (consistently productive), (2) high mean / high CV (variable but often productive), (3) low mean / low CV (consistently poor), (4) low mean / high CV (unstable and poor).

**Expected Deliverables:**
- A before/after comparison of raw vs. cleaned yield maps for one year.
- A multi-year mean yield map and a CV map.
- A four-quadrant stability classification map.
- A 500-word report interpreting the stability zones and recommending management strategies for each.

---

## Exercise 14: Building a Simple Data Pipeline

**Chapter Reference:** Chapter 14 — Data Pipelines and Management

**Objective:** Automate the ingestion, cleaning, and storage of farm sensor data using a scripted pipeline.

**Required Tools/Data:**
- Python 3 with pandas, geopandas, and sqlalchemy (or R equivalent)
- Sample sensor data files (CSVs representing yield monitor output, soil sensor logs, weather station records — provided on the course platform)
- SQLite or DuckDB (lightweight, no server required)

**Step-by-Step Instructions:**
1. Create a project folder structure: `raw/`, `cleaned/`, `database/`, `scripts/`.
2. Write a Python script (`ingest.py`) that:
   a. Reads all CSV files from the `raw/` folder.
   b. Standardizes column names (lowercase, underscores, consistent units).
   c. Parses dates into ISO 8601 format.
   d. Reprojects coordinates to a common CRS (e.g., WGS84 / EPSG:4326 or EOV / EPSG:23700).
   e. Applies basic quality filters (remove nulls, out-of-range values).
   f. Writes cleaned data to the `cleaned/` folder as GeoParquet or CSV.
   g. Inserts records into a SQLite database with appropriate tables (one per data type).
3. Run the pipeline on the sample data.
4. Verify the results by querying the database (e.g., SELECT COUNT(*), AVG(yield) FROM yield_data WHERE year = 2024).
5. Write a metadata log (automatically generated by the script) recording: input file, number of raw records, number of records after cleaning, timestamp.

**Expected Deliverables:**
- The `ingest.py` script (well-commented).
- A populated SQLite database.
- A metadata log.
- A 300-word reflection on the challenges of data standardization and what would change at farm scale with dozens of data sources.

---

## Exercise 15: Training a Crop Classifier with Machine Learning

**Chapter Reference:** Chapter 15 — Artificial Intelligence and Machine Learning in Agriculture

**Objective:** Train a supervised classification model to distinguish crop types from satellite imagery.

**Required Tools/Data:**
- Python with scikit-learn, rasterio (or rioxarray), geopandas, and matplotlib
- A multi-band Sentinel-2 image covering an agricultural landscape
- Training polygons for at least 3 crop types (e.g., wheat, maize, sunflower) — digitize in QGIS from visual interpretation or use the MePAR (Hungarian LPIS) crop declaration layer if available

**Step-by-Step Instructions:**
1. Load the Sentinel-2 image and the training polygons into Python.
2. Extract pixel values from all bands within each training polygon. Label each pixel with the corresponding crop type.
3. Split the dataset into 70% training and 30% test sets (stratified by crop type).
4. Train a Random Forest classifier (n_estimators = 200) on the training set.
5. Evaluate on the test set: compute the confusion matrix, overall accuracy, and per-class F1 scores.
6. Apply the trained model to the full image to produce a classified crop type map.
7. Visualize the map with a categorical color scheme.
8. Experiment: retrain with fewer bands (e.g., only RGB) and compare accuracy. How much does the NIR and Red Edge bands contribute?

**Expected Deliverables:**
- A confusion matrix and accuracy report.
- A classified crop type map (image or GeoTIFF).
- A comparison table: accuracy with all bands vs. RGB only.
- A 400-word discussion of model performance, likely sources of error, and how the classifier could be improved (more training data, temporal features, etc.).

---

## Exercise 16: Evaluating a Decision Support Scenario

**Chapter Reference:** Chapter 16 — Decision Support Systems

**Objective:** Use a simple decision support framework to evaluate whether to apply a fungicide based on sensor data, weather forecasts, and economic thresholds.

**Required Tools/Data:**
- Spreadsheet software or R/Python
- Scenario data (provided): crop stage, recent weather (temperature, humidity, leaf wetness duration), NDVI anomaly from the latest satellite pass, fungicide cost per hectare, expected yield loss if disease is left untreated, crop market price

**Step-by-Step Instructions:**
1. Review the scenario description and input data.
2. Build a decision tree (on paper or in a flowchart tool) with the following nodes:
   - Is the crop at a susceptible growth stage? (Yes → continue; No → do not spray.)
   - Have weather conditions favored infection? (Leaf wetness > 6 hours and temperature 15--25 °C for 3+ consecutive days?) (Yes → continue; No → monitor.)
   - Does the NDVI anomaly map show localized stress? (Yes → consider targeted spray; No → consider whole-field or skip.)
   - Is the expected economic benefit (avoided yield loss × price) greater than the spray cost? (Yes → spray; No → accept the risk.)
3. Apply the decision tree to three different scenarios (provided) and record the recommended action for each.
4. Perform a sensitivity analysis: at what crop price does the spray decision flip from "spray" to "do not spray"?
5. Discuss the limitations of this simplified framework compared to a commercial DSS.

**Expected Deliverables:**
- A decision tree diagram.
- A table showing recommended actions for each scenario.
- A break-even crop price calculation.
- A 400-word critical discussion of the decision framework.

---

## Exercise 17: Cost-Benefit Analysis of Precision Agriculture Adoption

**Chapter Reference:** Chapter 17 — Economics of Precision Agriculture

**Objective:** Conduct a five-year cost-benefit analysis for a hypothetical farm considering the adoption of variable-rate fertilization technology.

**Required Tools/Data:**
- Spreadsheet software
- Cost data (provided or estimated): VRT-capable spreader upgrade cost, annual prescription map service fee, additional soil sampling costs, RTK subscription, GPS receiver
- Benefit data: expected fertilizer savings (5--15%), expected yield increase from optimized nutrition (2--8%), reduced environmental compliance risk (qualitative)

**Step-by-Step Instructions:**
1. Define the farm scenario: crop, area (e.g., 200 ha winter wheat), current uniform N rate, current yield, fertilizer price, grain price.
2. Build a five-year cash flow spreadsheet with rows for each cost item (investment, annual operating costs) and each benefit item (fertilizer savings, yield gain, potential subsidy or carbon credit).
3. Calculate the Net Present Value (NPV) using a discount rate of 5%.
4. Calculate the payback period (the year in which cumulative net benefits first exceed cumulative costs).
5. Perform a sensitivity analysis: vary fertilizer price (±30%), grain price (±30%), and yield response (±50%) independently. Present results as a tornado chart or table.
6. Discuss non-monetary benefits (environmental, data accumulation, compliance) qualitatively.

**Expected Deliverables:**
- A five-year cash flow spreadsheet.
- NPV and payback period.
- A sensitivity analysis table or tornado chart.
- A 500-word investment memo recommending or advising against adoption, with stated assumptions and caveats.

---

## Exercise 18: Precision Livestock Data Interpretation

**Chapter Reference:** Chapter 18 — Precision Livestock and Beyond

**Objective:** Analyze accelerometer and milk yield data from a dairy herd to detect estrus events and health anomalies.

**Required Tools/Data:**
- R or Python with pandas and matplotlib
- Sample dataset (provided on the course platform): daily records for 50 cows over 60 days, including milk yield (kg/day), activity index (arbitrary units from a neck-mounted accelerometer), rumination time (minutes/day), and a health event log

**Step-by-Step Instructions:**
1. Load the dataset. Compute the herd-level daily mean and standard deviation for milk yield, activity, and rumination.
2. For each cow, compute a daily deviation from the herd mean (z-score) for each variable.
3. Flag days where activity z-score > 2 (possible estrus) or milk yield z-score < −2 (possible health issue).
4. Cross-reference the flagged days with the health event log. Calculate sensitivity (proportion of true events detected) and specificity (proportion of non-events correctly classified as normal).
5. Plot a time-series for one cow showing milk yield, activity, and rumination over the 60 days, with flagged events marked.
6. Discuss how a commercial PLF system would improve on this simple z-score approach (e.g., by incorporating individual baselines, multi-variable models, or machine learning).

**Expected Deliverables:**
- A flagged-event summary table.
- Sensitivity and specificity calculations.
- A multi-panel time-series plot for one cow.
- A 400-word discussion of the strengths and limitations of simple threshold-based detection.

---

## Exercise 19: Technology Foresight — Scenario Planning

**Chapter Reference:** Chapter 19 — The Future of Precision Agriculture

**Objective:** Develop three plausible future scenarios for precision agriculture in 2040 and assess their implications for farm management, policy, and education.

**Required Tools/Data:**
- No software required; this is a structured analytical exercise
- Background reading: Chapter 19 and at least two additional sources (e.g., FAO reports, EU Farm to Fork Strategy, recent review papers on agricultural robotics or AI)

**Step-by-Step Instructions:**
1. Identify two key uncertainties that will shape the future of precision agriculture (e.g., "pace of autonomous robotics adoption" and "degree of regulatory support for data-driven farming"). Place them on two axes to create a 2×2 scenario matrix.
2. Develop three of the four quadrant scenarios (the fourth may be implausible). For each scenario, write a 300-word narrative describing the state of agriculture in 2040 under those conditions.
3. For each scenario, identify:
   - The dominant technologies in use.
   - The role of the farmer (manager, operator, or data analyst?).
   - The main policy challenges.
   - The skills that agricultural graduates will need.
4. Synthesize the three scenarios into a set of "robust strategies" — actions that are beneficial regardless of which scenario unfolds.

**Expected Deliverables:**
- A 2×2 scenario matrix diagram.
- Three scenario narratives (300 words each).
- A synthesis of robust strategies (one page).
- A brief reflection (200 words) on what this exercise reveals about the limits of prediction and the value of adaptive planning.

---

## Exercise 20: Hungarian Precision Agriculture Case Study Analysis

**Chapter Reference:** Chapter 20 — Precision Agriculture in Hungary — Case Studies and Perspectives

**Objective:** Investigate the current state of precision agriculture adoption in a Hungarian context using publicly available data and, if possible, a farm visit or interview.

**Required Tools/Data:**
- Internet access for research (MePAR viewer, Hungarian Central Statistical Office / KSH, MATE research publications, EU CAP Strategic Plan for Hungary)
- QGIS (optional, for mapping)
- Interview template (provided on the course platform)

**Step-by-Step Instructions:**
1. Select a Hungarian county (megye) or micro-region (kistérség).
2. Gather publicly available data on: farm size distribution, dominant crops, irrigation infrastructure, internet/mobile coverage, and any reported precision agriculture adoption statistics.
3. If possible, conduct a structured interview (in person, by phone, or by video call) with a farmer, agronomist, or agricultural advisor in the region. Use the provided interview template covering: technologies in use, perceived benefits and barriers, data management practices, training needs, and policy support.
4. Using MePAR (https://mepar.mvh.gov.hu/) or the FÖMI geoportal, create a map of the selected region showing field parcels, soil types (if available), and any relevant infrastructure.
5. Write a 1000-word case study report structured as follows:
   - Regional agricultural profile.
   - Current state of PA adoption (based on data and interview).
   - Key barriers (cost, knowledge, infrastructure, fragmentation).
   - Opportunities (EU subsidies, knowledge transfer, cooperatives).
   - Recommendations for accelerating adoption.

**Expected Deliverables:**
- A regional map (if GIS exercise is included).
- Interview notes or summary (if conducted).
- A 1000-word case study report.
- A one-slide summary suitable for a 3-minute class presentation.
