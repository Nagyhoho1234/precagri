# Appendix D: Software Guide

This appendix provides an overview of software tools commonly used in precision agriculture research, education, and practice. Tools are organized by category, and for each entry the name, type (open-source or commercial), URL, key features, and relevance to specific book chapters are noted.

---

## Geographic Information Systems (GIS)

### QGIS

- **Type:** Open-source (free)
- **URL:** https://qgis.org/
- **Key Features:** Full-featured desktop GIS with vector and raster analysis, map composition, geoprocessing toolbox, plugin ecosystem (>1,000 plugins), support for all major spatial data formats, built-in connections to WMS/WFS services, integration with GRASS GIS and SAGA processing providers.
- **Relevance:** Used throughout this book (Chapters 2, 4--13, 20 and Appendix A exercises). QGIS is the recommended GIS for all practical exercises. Its cost-free availability makes it accessible to students and small-scale farmers alike.

### ArcGIS Pro

- **Type:** Commercial (Esri)
- **URL:** https://www.esri.com/en-us/arcgis/products/arcgis-pro/
- **Key Features:** Industry-standard desktop GIS with advanced geoprocessing, 3D visualization, spatial statistics, image classification, deep learning integration, and seamless connection to ArcGIS Online cloud services. Extensive tool library and documentation.
- **Relevance:** Chapters 2, 4, 8, 11, 13, 14. Widely used in commercial precision agriculture and by government agencies. University site licenses are common. Open-source alternatives (QGIS) cover most functionality needed for this book.

### ArcGIS Online / ArcGIS Enterprise

- **Type:** Commercial (Esri), cloud-based
- **URL:** https://www.arcgis.com/
- **Key Features:** Cloud-hosted GIS platform for publishing, sharing, and analyzing spatial data via web maps and apps. Story Maps, Dashboards, and Field Maps support collaborative farm data management.
- **Relevance:** Chapters 14, 16. Useful for sharing prescription maps and field data across a team.

---

## Remote Sensing and Image Processing

### SNAP (Sentinel Application Platform)

- **Type:** Open-source (free, ESA)
- **URL:** https://step.esa.int/main/download/snap-download/
- **Key Features:** Purpose-built for processing Sentinel-1 (radar), Sentinel-2 (optical), and Sentinel-3 data. Includes atmospheric correction (Sen2Cor), radiometric calibration, band math, classification tools, time-series analysis, and graph-based batch processing.
- **Relevance:** Chapters 4, 5, 12. The primary tool for working with Sentinel satellite data in this book.

### Google Earth Engine (GEE)

- **Type:** Commercial platform with limited no-cost access for some noncommercial, research, education, and nonprofit uses (Google)
- **URL:** https://earthengine.google.com/
- **Key Features:** Cloud-based platform for planetary-scale geospatial analysis. JavaScript and Python APIs for scripting. Access to petabytes of satellite imagery (Sentinel, Landsat, MODIS), climate data, and land cover products. No local data storage or processing power required.
- **Relevance:** Chapters 4, 5, 12, 15, 19. Ideal for time-series vegetation monitoring, large-area classification, and educational demonstrations without hardware constraints.

### Orfeo ToolBox (OTB)

- **Type:** Open-source (free, CNES)
- **URL:** https://www.orfeo-toolbox.org/
- **Key Features:** A library of image processing algorithms for remote sensing, including orthorectification, pansharpening, segmentation, classification (SVM, Random Forest), and change detection. Can be used standalone or as a QGIS plugin.
- **Relevance:** Chapters 4, 5, 15. An alternative to SNAP for advanced image classification workflows.

### ENVI

- **Type:** Commercial (L3Harris Geospatial)
- **URL:** https://www.l3harrisgeospatial.com/Software-Technology/ENVI
- **Key Features:** Professional remote sensing software with spectral analysis, classification, change detection, atmospheric correction, and hyperspectral processing tools.
- **Relevance:** Chapter 5. Widely used in hyperspectral research. Open-source alternatives (SNAP, OTB, Python with spectral libraries) are sufficient for most exercises in this book.

### Agisoft Metashape

- **Type:** Commercial
- **URL:** https://www.agisoft.com/
- **Key Features:** Photogrammetric processing of drone imagery: generates orthomosaics, digital surface models, point clouds, and 3D models from overlapping photographs. Supports multispectral and thermal imagery.
- **Relevance:** Chapters 4, 12. Used for processing drone survey data into analysis-ready orthomosaics. Open alternative: OpenDroneMap.

### OpenDroneMap (ODM) / WebODM

- **Type:** Open-source (free)
- **URL:** https://www.opendronemap.org/
- **Key Features:** Processes drone imagery into orthomosaics, DEMs, and point clouds. WebODM provides a web-based interface. Supports multispectral data.
- **Relevance:** Chapters 4, 12. A free alternative to Metashape for drone data processing.

---

## Crop Modeling and Simulation

### DSSAT (Decision Support System for Agrotechnology Transfer)

- **Type:** Open-source (free, registration required)
- **URL:** https://dssat.net/
- **Key Features:** A suite of crop simulation models (CERES-Wheat, CERES-Maize, CROPGRO, and others) that simulate growth, development, and yield as a function of weather, soil, genetics, and management. Includes tools for seasonal analysis, climate change impact studies, and nitrogen management optimization.
- **Relevance:** Chapters 9, 10, 16, 19. Widely used in agricultural research for yield prediction, irrigation planning, and fertilizer optimization.

### APSIM (Agricultural Production Systems sIMulator)

- **Type:** Open-source (free)
- **URL:** https://www.apsim.info/
- **Key Features:** A modular modeling framework for simulating cropping systems, including soil water balance, nitrogen cycling, crop growth, and management rules. Strong support for crop rotation and intercropping simulations.
- **Relevance:** Chapters 9, 10, 16. Particularly strong for systems-level analysis and long-term sustainability questions.

### AquaCrop

- **Type:** Free (FAO)
- **URL:** https://www.fao.org/aquacrop/
- **Key Features:** A water-driven crop model developed by FAO to simulate yield response to water. Requires minimal input data (climate, soil, crop, management). Excellent for irrigation scheduling and drought impact assessment.
- **Relevance:** Chapter 9. Recommended for the water balance exercise (Exercise 9) and for exploring irrigation scenarios in water-limited environments.

### CROPWAT

- **Type:** Free (FAO)
- **URL:** https://www.fao.org/land-water/databases-and-software/cropwat/
- **Key Features:** A decision support tool for irrigation planning. Calculates reference evapotranspiration (ET0), crop water requirements, and irrigation schedules based on soil, climate, and crop data. Based on FAO Irrigation and Drainage Paper 56 methodology.
- **Relevance:** Chapter 9. A simpler alternative to AquaCrop for basic irrigation scheduling and ET calculation.

### WOFOST

- **Type:** Open-source (free, Wageningen University)
- **URL:** https://www.wur.nl/en/research-results/research-institutes/environmental-research/facilities-tools/software-models-and-databases/wofost.htm
- **Key Features:** A mechanistic crop growth simulation model used extensively in European crop monitoring (MARS bulletins) and in the CGMS framework for yield forecasting.
- **Relevance:** Chapters 16, 19. Relevant for understanding EU-scale crop monitoring and forecasting systems.

---

## Statistical Analysis and Data Science

### R

- **Type:** Open-source (free)
- **URL:** https://www.r-project.org/
- **Key Features:** A programming language and environment for statistical computing. Extensive package ecosystem for spatial analysis (sf, terra, stars), geostatistics (gstat, geoR), machine learning (caret, tidymodels, ranger), data visualization (ggplot2), and reproducible research (R Markdown, Quarto).
- **Relevance:** Chapters 8, 13, 14, 15, 17, 18 and Appendix A exercises. R is one of the two primary data analysis languages used in this book.
- **Key Packages for PA:**
  - `sf` — Simple features for spatial vector data
  - `terra` / `stars` — Raster data handling
  - `gstat` — Geostatistics (variograms, kriging)
  - `ranger` — Fast Random Forest implementation
  - `ggplot2` — Data visualization
  - `tidyverse` — Data wrangling (dplyr, tidyr, readr)

### Python

- **Type:** Open-source (free)
- **URL:** https://www.python.org/
- **Key Features:** A general-purpose programming language with rich libraries for data science, geospatial analysis, machine learning, and automation. Broadly adopted in both academia and industry.
- **Relevance:** Chapters 14, 15, 18, 19 and Appendix A exercises. Python is the other primary data analysis language used in this book, and the language of choice for machine learning and data pipeline construction.
- **Key Libraries for PA:**
  - `pandas` / `geopandas` — Tabular and spatial data manipulation
  - `rasterio` / `rioxarray` — Raster I/O
  - `scikit-learn` — Machine learning (classification, regression, clustering)
  - `scikit-gstat` — Geostatistics
  - `matplotlib` / `seaborn` — Visualization
  - `tensorflow` / `pytorch` — Deep learning
  - `xarray` — Multi-dimensional array data (satellite time series)
  - `earthengine-api` — Google Earth Engine Python client

### RStudio / Posit

- **Type:** Open-source IDE (free edition available)
- **URL:** https://posit.co/products/open-source/rstudio/
- **Key Features:** An integrated development environment for R (and Python) with code editing, visualization, debugging, and R Markdown / Quarto document authoring.
- **Relevance:** All chapters using R. Recommended as the IDE for R-based exercises.

### Jupyter Notebook / JupyterLab

- **Type:** Open-source (free)
- **URL:** https://jupyter.org/
- **Key Features:** An interactive computing environment supporting Python, R, and other languages. Notebooks combine code, text, and visualizations in a single document, ideal for reproducible analysis and teaching.
- **Relevance:** Chapters 14, 15 and Appendix A exercises. Recommended for Python-based exercises.

---

## Farm Management Software

### John Deere Operations Center

- **Type:** Commercial (free for John Deere equipment owners)
- **URL:** https://operationscenter.deere.com/
- **Key Features:** Cloud-based farm management platform. Uploads and visualizes yield maps, as-applied maps, soil data, and satellite imagery. Creates prescription maps, manages machine assignments, and supports data sharing with agronomists.
- **Relevance:** Chapters 11, 13, 14, 16. Represents the integrated OEM farm management platform model.

### Climate FieldView (Bayer)

- **Type:** Commercial (tiered pricing)
- **URL:** https://climate.com/
- **Key Features:** Digital farming platform with satellite imagery, field health maps, yield analysis, variable-rate seeding prescriptions, and data analytics. Supports data import from most major equipment brands.
- **Relevance:** Chapters 11, 13, 16, 17. One of the most widely adopted commercial digital agriculture platforms.

### Ag Leader SMS (Spatial Management Software)

- **Type:** Commercial
- **URL:** https://www.agleader.com/farm-management/sms-software/
- **Key Features:** Desktop software for importing, cleaning, analyzing, and mapping yield data, soil data, and as-applied data. Creates variable-rate prescriptions and supports all major data formats (shapefile, ISOXML, Ag Leader proprietary).
- **Relevance:** Chapters 11, 13, 14. A well-established tool for yield data cleaning and prescription map creation.

### NEXT Farming (FarmFacts)

- **Type:** Commercial
- **URL:** https://www.nextfarming.de/en/
- **Key Features:** A European-focused farm management platform with field record-keeping, nutrient planning, variable-rate prescriptions, and compliance documentation for CAP requirements. Supports ISOBUS.
- **Relevance:** Chapters 11, 14, 16, 17. Particularly relevant for European farms navigating CAP requirements and cross-compliance.

### FarmHack / OpenAg

- **Type:** Open-source community
- **URL:** https://farmhack.org/
- **Key Features:** A community-driven platform sharing open-source farm tool designs, data standards, and DIY precision agriculture solutions.
- **Relevance:** Chapter 19. Illustrates the open-source and maker movements in agricultural technology.

---

## Precision Irrigation Design

### IrriCAD

- **Type:** Commercial
- **URL:** https://www.irricad.com/
- **Key Features:** CAD-based irrigation design software for drip, sprinkler, and micro-irrigation systems. Performs hydraulic calculations, pipe sizing, emitter selection, and system layout optimization.
- **Relevance:** Chapter 9. The industry-standard tool for designing precision irrigation systems.

### EPANET

- **Type:** Free (US EPA)
- **URL:** https://www.epa.gov/water-research/epanet
- **Key Features:** Hydraulic modeling software for water distribution networks. While designed for municipal systems, it can be adapted for farm irrigation network analysis, including pressure distribution and flow simulation.
- **Relevance:** Chapter 9. Useful for advanced hydraulic analysis of complex irrigation networks.

---

## Specialized Precision Agriculture Tools

### ISARIA / xarvio SCOUTING (BASF Digital Farming)

- **Type:** Commercial
- **URL:** https://www.xarvio.com/
- **Key Features:** Satellite-based field monitoring, biomass maps, application maps for nitrogen and growth regulators, and automated scouting recommendations.
- **Relevance:** Chapters 10, 12, 16. An example of a commercial decision support service integrated with agrochemical recommendations.

### Solvi

- **Type:** Commercial
- **URL:** https://www.solvi.ag/
- **Key Features:** Cloud-based analytics platform for drone and satellite imagery. Automated index calculation, plant counting, weed detection, and prescription map generation.
- **Relevance:** Chapters 4, 12. Simplifies the processing pipeline from drone imagery to actionable maps.

### Pix4Dfields

- **Type:** Commercial
- **URL:** https://www.pix4d.com/product/pix4dfields
- **Key Features:** Purpose-built for agricultural drone mapping. Processes multispectral drone imagery into orthomosaics, index maps, and application/prescription maps. Simple interface designed for agronomists rather than photogrammetry specialists.
- **Relevance:** Chapters 4, 12. A user-friendly commercial option for drone-based crop monitoring.

---

## Geospatial Libraries and APIs

### GDAL/OGR

- **Type:** Open-source (free)
- **URL:** https://gdal.org/
- **Key Features:** The foundational library for reading, writing, and transforming raster (GDAL) and vector (OGR) geospatial data formats. Underpins QGIS, R spatial packages, Python rasterio/geopandas, and virtually all open-source GIS software.
- **Relevance:** Chapters 14, 15. Essential for data pipeline construction and format conversion.

### PostGIS

- **Type:** Open-source (free)
- **URL:** https://postgis.net/
- **Key Features:** A spatial extension for the PostgreSQL database, enabling storage, querying, and analysis of geospatial data using SQL. Supports vector, raster, and topology.
- **Relevance:** Chapter 14. Relevant for enterprise-scale farm data management and spatial queries.

### GeoServer

- **Type:** Open-source (free)
- **URL:** https://geoserver.org/
- **Key Features:** A Java-based server for sharing geospatial data via OGC standards (WMS, WFS, WCS). Enables web-based map viewing and data distribution.
- **Relevance:** Chapter 14. Useful for building web-based farm data portals and sharing maps with collaborators.

---

## Summary Table

| Software | Category | Type | OS | Primary Chapters |
|---|---|---|---|---|
| QGIS | GIS | Open-source | Win/Mac/Linux | 2, 4--13, 20 |
| ArcGIS Pro | GIS | Commercial | Windows | 2, 4, 8, 11, 13, 14 |
| SNAP | Remote Sensing | Open-source | Win/Mac/Linux | 4, 5, 12 |
| Google Earth Engine | Remote Sensing / Cloud | Free (research) | Web | 4, 5, 12, 15, 19 |
| OpenDroneMap | Photogrammetry | Open-source | Win/Mac/Linux | 4, 12 |
| Agisoft Metashape | Photogrammetry | Commercial | Win/Mac/Linux | 4, 12 |
| DSSAT | Crop Modeling | Open-source | Windows | 9, 10, 16, 19 |
| APSIM | Crop Modeling | Open-source | Win/Mac/Linux | 9, 10, 16 |
| AquaCrop | Crop Modeling | Free (FAO) | Windows | 9 |
| CROPWAT | Irrigation Planning | Free (FAO) | Windows | 9 |
| R | Statistics / Data Science | Open-source | Win/Mac/Linux | 8, 13--15, 17, 18 |
| Python | Data Science / ML | Open-source | Win/Mac/Linux | 14, 15, 18, 19 |
| John Deere Ops Center | Farm Management | Commercial | Web | 11, 13, 14, 16 |
| Climate FieldView | Farm Management | Commercial | Web/Mobile | 11, 13, 16, 17 |
| Ag Leader SMS | Farm Management | Commercial | Windows | 11, 13, 14 |
| IrriCAD | Irrigation Design | Commercial | Windows | 9 |
| GDAL/OGR | Geospatial Library | Open-source | Win/Mac/Linux | 14, 15 |
| PostGIS | Spatial Database | Open-source | Win/Mac/Linux | 14 |
