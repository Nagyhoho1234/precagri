# The use of radiative transfer models for remote sensing data assimilation in crop growth models

*Source: Precision Agriculture (Stafford & Werner), pages 36-41*

The use of radiative transfer models for remote sensing data
assimilation in crop growth models
Heike Bach1, Wolfram Mauser2 and Karl Schneider3
1VISTA Geowissenschaftliche Fernerkundung GmbH, Gabelsbergerstrasse 51, D-80333 Munich,
Germany
2Department for Earth and Environmental Sciences, University of Munich, Luisenstr.37, D-0333
Munich, Germany
3Institute for Geography, University of Cologne, Albertus Magnus Platz, D-50923 Köln, Germany
bach@vista-geo.de
Abstract
The raster based PROMET-V model calculates spatial distributions of crop growth, water, carbon
and nitrogen. The total leaf area index (LAI), the fraction of brown leaves in the canopy and surface
soil moisture, as modelled in PROMET-V, were used in conjunction with the radiative transfer
model GeoSAIL to model surface reflectance spectra of the main agricultural land use classes. By
minimising the difference between observed reflectance spectra derived from optical remote
sensing and the modelled surface reflectance spectra, the LAI, fraction of brown leaves and surface
soil moisture were estimated. PROMET-V is then re-initialised until retrieved and simulated LAI
match. This assimilation procedure leads to improved model results regarding biomass and yield.
Thus remote sensing supports the crop growth model to simulate the observed spatial variability
of the canopy. This information is can serve as important input to PA.
Keywords: Yield, PROMET-V, GeoSAIL, AVIS, imaging spectrometer
Introduction
Remote sensing allows the spatial mapping of vegetation parameters. Data from optical sensors are
most suitable for this task. Multispectral sensors (e.g. SPOT, LANDSAT-TM, IKONOS) are widely
used (Price 1993, Baret & Guyot 1991), but hyperspectral data with up to 256 spectral bands
provide the highest potential (Bach & Mauser 1997, Clevers 1994, Vane & Goetz 1993). With these
hyperspectral sensors information on leaf area, biomass, canopy structure, water, chlorophyll and
nitrogen content of the canopy can be retrieved using sophisticated models and software tools,
which are presently in a research and development stage (ESA 2001, Haboudane et al. 2002,
Oppelt 2002).
The spatial resolution of this information is determined by the specifications of the sensor type and
acquisition height (e.g. airborne, spaceborne). This resolution varies between 2 and 30m. It is
evident that maps of canopy parameters (e.g. biomass or chlorophyll content) can serve as valuable
information sources for precision agriculture (PA). If the spatial variability is mapped, agricultural
measures can be planned according to this information.
Despite the high potential, the application of remote sensing in PA is still in an early stage. Often
images acquired from airborne or spaceborne platforms are used only for simple interpretation of
the variability within a field. This interpretation depends very much on the knowledge of the
analyser and thus the results obtained are subjective. In some studies empirical regressions have
been developed, which describe the relationship between a spectral parameter (e.g. NDVI) and an
agricultural parameter (e.g. leaf area, yield, soil water status) (PreAgro, 2002). The nature of these
regressions is that they are empirical and are not transferable from one region to another and from
Precision Agriculture
35


---

one scene to another. Changes of sensor characteristics and observation geometry can be reasons
for this.
To overcome this problem a new approach was developed that allows the evaluation of remote
sensing data in a quantitative way. The baseline idea is to use radiative transfer modelling to
understand the physical background of the signal measured by optical sensors and to assign plant
physiological parameters like leaf area, wet and dry biomass, chlorophyll and water content to
measured reflectance values. The radiometric calibration of the remote sensing data is a
prerequisite for this. Thus conventional aerial photographs are not sufficient. Instead digital
acquisitions are required. The retrieved plant physiological information is then assimilated in a crop
growth or plant production model in order to be able to model plant development with time and
to model parameters that can not directly be seen by remote sensing instruments, such as grain
yield.
Methodology
The methodology developed to use radiative transfer models for the assimilation of remote sensing
data in crop growth models consists of 2 steps as illustrated in Figure 1. First, the radiative models
convert the remotely sensed reflectance spectra into spatial fields of land surface variables (left
loop). In the next step, illustrated on the right side of Figure 1, they can be used as spatially
distributed inputs to the crop growth model. Using this approach, the application of remote sensing
data leads to an improved representation of within field spatial variability and more accurate crop
growth model results.
The radiative transfer model developed for this approach is called GeoSAIL (Bach et al., 2000).
It is a two-layer version of the canopy reflectance model SAIL (Verhoef, 1984) and incorporates
a submodel for the soil reflectance (Bach, 1995). In GeoSAIL brown leaves are separately
considered in order to mimic the vertical leaf colour gradient within a canopy. The spectral
36
Precision Agriculture
 
 
 
Optical RS 
images 
Calibration & 
atmospheric 
correction  
Canopy reflectance
modeling
GeoSAIL
GeoSAIL 
inversion
Adjust density / 
cutting date 
Crop growth  
model 
Geo- 
biophysical
maps
Observed 
reflectance  
spectrum 
Modelled 
reflectance  
spectrum 
Plausible ranges of 
Adjust LAI,
fraction brown,
soil moisture
Simulated 
total LAI
RS-retrieved 
total LAI
Meteo-data,
land use,
GIS-Info
biomass,
yield,
height,
... 
PROMET-V 
 
Figure 1. Methodology for the combination of an optical canopy reflectance model (GeoSAIL,
left) and a crop growth model (PROMET-V, right) for improved retrieval of bio-geophysical land
surface parameters.


---

information on the optical properties of the leaves (i.e. spectral reflectance and transmittance of
single leaves) is calculated using the PROSPECT model (Jaquemoud & Baret, 1990). By
combining the radiative transfer models PROSPECT and GeoSAIL, the major aspects related to
optical observation of vegetation and realistic modelling of directional canopy reflectance spectra
are taken into account. As a result the signal observed by a sensor is simulated. These simulations
can be performed for any optical sensor or acquisition scenario by adapting the sensor
characteristics in the model environment.
The raster based PROMET-V model (Schneider & Mauser, 2000) uses land use maps derived from
remote sensing data, spatially interpolated meteorological data (temperature, humidity, irradiance,
precipitation, wind), terrain information (elevation, slope, aspect), and soil texture to calculate
hourly values of water balance components and daily values of plant parameters (biomass, LAI,
height, etc.). Also the nitrogen cycle is calculated on a daily basis.
These two models (GeoSAIL and PROMET-V) are coupled in 2 feedback loops. In the first loop,
optical remote sensing images, e.g. Landsat Thematic Mapper and SPOT, are atmospherically
corrected to produce surface reflectance data. These are compared to simulated reflectances
provided by GeoSAIL. The input variables to GeoSAIL are varied until optical simulations and
observations correspond. The free variables that were adjusted in the model inversion procedure
were total LAI, fraction of brown leaves and soil moisture. Since multispectral sensors contain
optical reflectance data from only 4 to 6 spectral bands, the number of free variables also was kept
small (in this case 3). Hyperspectral data would provide a larger set of canopy variables. The model
inversion minimises the difference between observed and simulated reflectance spectra. Plausible
ranges of the retrieved plant parameters in the inversion were obtained from PROMET-V
simulations under extreme circumstances.
The derived spatial distribution of plant parameters are used in the second feedback loop (right side
of Figure 1). Here, one control parameter of the growth model PROMET-V was adjusted in order
to match the courses of LAI. For crops this was the plant density, and for grassland the cutting date.
All other inputs of the growth model were taken from local meteorological data, the land use and
standard agricultural practices. Results from this step are maps of higher level products, e.g. yield
or nitrogen leaching.
Results
Feedback between optical observations and the crop growth model considerably improved the
representation of the natural spatial variability of bio-physical variables computed by the crop
growth model PROMET-V. Figure 2 compares simulation results for grain yield in a test site in the
Upper Rhine Valley modelled without (left) and with (right) data assimilation using one
LANDSAT-TM image as input. The spatial details increase with the data assimilation of remote
sensing observations.
Since PROMET-V alone cannot account for variability of plant growth resulting from pests,
diseases, management differences or other random influences, the modelled vegetation growth for
one land use class is homogeneous for areas with homogeneous soil and meteorological conditions
(see left side of Figure 2). In contrast to the homogeneous model result, the measurements often
reveal a large amount of variability due to disease, pests or differences in farming practice, as can
be seen on the right side of Figure 2.
A quantitative comparison of measured and modelled grain yield for 19 test-fields is summarised
in Table 1. These results clearly show a considerable improvement of yield estimate as a result of
data assimilation of remote sensing data as opposed to modelling using standard literature values.
The average retrieved maize yield is close to ground based measurements when using data
assimilation. Also the standard deviation is well captured using the satellite images for the
characterisation of the spatial variability.
Precision Agriculture
37


---

Without data assimilation no significant correlation between measured and simulated grain yield
was obtained for the 19 fields considered. However, with data assimilation the coefficient of
determination for grain yield increases to a significant value of 0.61. For dry biomass a
coefficient of determination of 0.87 was reached with data assimilation across all 3 investigated
test sites, as can be seen from Figure 3. Since these test sites are geographically dispersed across
Central Europe, the transferability of the methodology could be shown.
38
Precision Agriculture
 
Figure 2. Comparison of model results on plant production using standard GIS map layers as
input to PROMET-V (left side) and after data assimilation of one LANDSAT-TM image (right side)
according to Figure 1.This example shows a test site in the Upper Rhine Valley with maize,wheat
and barley as dominant crops.
Table 1. PROMET-V model results with and without data assimilation of remotely sensed LAI-
values compared with measurements of grain yield for maize on 19 fields in the Upper Rhine
Valley.
Description
Measured
With data assimilation
Without data assimilation
Average grain yield
9.1 t/ha
8.7 t/ha
7.5 t/ha
Standard deviation
1.7 t/h
1.4 t/ha
0.3 t/ha
Coef. of determ. R2
-
0.61
not significant


---

Conclusions
The assimilation of multispectral data in a crop growth model proved to be valuable to capture
spatial variability and to allow a proper process representation in the growth model. The
application of hyperspectral data would allow the estimation of nitrogen- and chlorophyll-content
of the canopy, as was demonstrated for wheat and maize by Oppelt (2002). This additional
information could help to better simulate the fertilisation and nitrogen cycle in the crop growth
model. Research will be undertaken in this respect. Commercial airborne sensors to provide the
required data already exist, e.g. AVIS (www.gtco.de).
The next step to follow is to use the information provided by the coupled remote sensing / growth
models approach in PA. In order to achieve this, further development is necessary. A close
collaboration with agricultural specialists is required for this.
For practical applications in PA, the costs of remote sensing data and image processing required
is an interesting question. The nature of remote sensing acquisitions (that cover large areas) and
the complex nature of the methodology described will restrict the cost-efficient application to larger
areas (e.g. several thousands of hectares). Otherwise the costs per ha would be too high. It can
however be expected that costs for data and service will reduce step by step with progress of
development.
Acknowledgement
The results presented here were funded in the ESA Contract GeoBIRD Ref.: 12950/98/NL/ GD.
The contribution of Wout Verhoef in the development of the radiative transfer model GeoSAIL is
gratefully acknowledged. Finally, the authors like to thank the anonymous reviewers for
improvements.
Precision Agriculture
39
 
0
500
1000
1500
2000
2500
from GeoSAIL / Promet-V interface
Retrieved dry biomass [g/m²]
0
500
1000
1500
2000
250
Measured dry biomass [g/m²]
Y = 6.85 + 0.98 X
R² = 0.87  RMS=234 g/m²
Figure 3.Verification of the retrieved dry biomass and grain yield of maize using data assimilation
based on 10 remote sensing observations (LANDSAT-TM and SPOT) in three test sites in
Central Europe (Upper Rhine Valley, Upper Bavaria, Flevoland).
0
20
40
60
80
100
120
using RS feedback from 23 Aug 95
Simulated Grain Yield [dt/ha]
0
20
40
60
80
100
120
Measured Grain Yield [dt/ha]
Y = 26.4 + 0.66 X
R² = 0.63  RMS = 8.8 dt/ha


---

References
Bach, H., Mauser, W. 1997. Improvement of plant parameter estimations with hyperspectral data compared
to multispectral data”; Remote Sensing of Vegetation and Sea, SPIE 2959, 59-67.
Bach, H. 1995. Die Bestimmung hydrologischer und landwirtschaftlicher Oberflächenparameter aus
hyperspektralen Fernerkundungsdaten, (The determination of hydrological and agricultural land surface
parameters from hyperspectral remote sensing data.) Münchener Geographische Abhandlungen 21 175
p.
Bach, H., Verhoef, W., Schneider, K. 2000. Coupling remote sensing observation models and a growth model
for improved retrieval of (geo)biophysical information from optical remote sensing data. Remote
Sensing for Agriculture, Ecosystems and Hydrology, SPIE 4171 1-11.
Baret, F., Guyot, G., (1991): Potential and limits of vegetation indices for LAI and APAR assessment. Remote
Sensing of Environment 35 161 - 173.
Clevers, J. 1994. Imaging Spectrometry in Agriculture II - Plant Vitality and Yield Indicator, Imaging
Spectrometry as a tool for environmental observations, Hill, J. & Megier, J (eds.), ECSC, EEC,EAEC,
Brüssels und Luxemburg, 193-220 .
ESA, 2001. SPECTRA Surface Processes and Ecosystem Change Through Response Analysis. ESA-SP-
1257(5), 80 p.
Haboudane, D., Miller, J., Tremblay, N., Zarco-Tejada, P.J., Dextraze, L. 2002. Integration of Hyperspectral
Vegetation Indices for Prediction of Crop Chlorophyll Content for Application to Precision Agriculture.
Remote Sensing of Environment 81 416-426.
Jacquemoud, S., Baret, F. 1990. PROSPECT: A model of leaf optical properties spectra”, Remote Sensing of
Environment 34 75-91.
Oppelt, N. 2002. Monitoring of plant chlorophyll and nitrogen status using the airborne imaging spectrometer
AVIS. 
Dissertation, 
Ludwig-Maximilians-Universität. 
http://edoc.ub.uni-
muenchen.de/archive/00000354/01/Oppelt_Natascha.pdf.
Preagro 2002, Zwischenbericht zum Statusseminar in Bonn, www.preagro.de
Price, J. C., 1993. Estimating leaf area index from satellite data. IEEE Transactions on Geoscience and Remote
Sensing 31 (3) 727 - 734.
Schneider K., Mauser W. 2000. Using Remote Sensing Data to Model Water, Carbon and Nitrogen Fluxes with
PROMET-V. Remote Sensing for Agriculture, Ecosystems and Hydrology, SPIE 4171 12-23.
Vane, G., Goetz, A.F.H. 1993. Terrestrial Imaging Spectrometry: Current Status, Future Trends. Remote
Sensing of Environment 44 117-126.
Verhoef, W. 1984. Light scattering by leaf layers with application to canopy reflectance modeling: the SAIL
model. Remote Sensing of Environment 16 125-141.
40
Precision Agriculture
