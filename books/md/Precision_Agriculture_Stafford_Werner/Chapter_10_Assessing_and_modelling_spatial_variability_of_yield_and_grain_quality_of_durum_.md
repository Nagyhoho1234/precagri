# Assessing and modelling spatial variability of yield and grain quality of durum wheat under extreme dry conditions

*Source: Precision Agriculture (Stafford & Werner), pages 54-61*

Assessing and modelling spatial variability of yield and grain
quality of durum wheat under extreme dry conditions
B. Basso1, P. De Vita2, F. Basso1, A.S. De Franchi1, R. Faraone Mennella1, M. Pisante3, F. Nigro4
and N. Di Fonzo4
1Dipartimento di Produzione Vegetale, Unìversità degli Studi della Basilicata, Potenza, Italy
2Enea, National Institute for Innovative Technology, Energy and Environment, C.R. Trisaia,
Rotondella (Mt), Italy
3Dipartimento di Scienze degli Alimenti, Università degli Studi di Teramo, Mosciano S.Angelo (TE),
Italy
4MIPAF, Istituto Sperimentale per la Cerealicoltura, Foggia, Italy
basso@unibas.it
Abstract
The objectives of this study were: i) to assess causes of yield variability at field scale; ii) to
understand water stress effects on grain yield and quality, iii) to spatially validate the CERES-
Wheat crop model.
A regular grid-sampling scheme (25 m) was imposed on the field to select points of measurements.
Soil physical and chemical properties were measured on each grid point for the soil profile (0-90
cm) with depth increments of 15 cm. Measurements on plant density and difference in emergence
were recorded for the entire field. Plant canopy reflectance was also determined using NDVI with
a hand-held multi-spectral radiometer.  Due to a severe drought that occurred at different
phenological stages, soil water had a major effect on the yield. Durum wheat yield ranged from
0.1 to 2.2 t ha-1. Protein content was also variable throughout the field ranging from 12% in areas
of higher yield to 23% in areas of lower yield. The CERES-Wheat crop simulation model was
applied on each selected point. The model was able to closely simulate the yield with a RMSE of
0.48 t ha-1.
Keywords: Yield Variability, Durum Wheat, CERES-Wheat crop model, NDVI, Water Stress
Introduction
Spatial variation in soil water and nitrogen are often the causes of crop yield spatial variability due
to their influence on the uniformity of plant stand at emergence and for in-season stresses. Natural
and acquired variability in production capacity or potential within a field causes uniform
agronomic management practices for the field to be correct in some parts and inappropriate in
others. To achieve the ultimate goal of sustainable cropping systems, variability must be
considered both in space and time because the factors influencing crop yield have different spatial
and temporal behaviour.
Process oriented crop simulation models, such as the CERES model (Ritchie et.al, 1985), have the
capability to integrate the effects of temporal and multiple stress interactions on crop growth
processes under different environmental and management conditions. The number of costly, multi-
treatment, multi-location, time-consuming field trials can be substantially reduced by crop
simulation as crop models can quantify the magnitude and variability in response to various
management strategies and weather scenarios. The strength of these models is their ability to
account for stress on plant growth each day during the season; however, these models were
designed for homogeneous areas. Results from each homogeneous area can then be aggregated at
the field level for analysis. Point-based management inputs include planting date, row spacing,
Precision Agriculture
53


---

fertilizer and irrigation applications, population and genetic traits. Some studies have had limited
success using this approach. For instance, Sadler et al. (2000) examined the sensitivity of the
CERES-Maize model to different soil and management inputs, and evaluated the suitability of the
model for application to site-specific agriculture in the Southeastern USA Coastal Plain region.
However, other studies have shown that when proper procedures are in place to estimate spatially
variable soil properties, the DSSAT models can adequately estimate resulting spatial yield
variability (Paz et al., 1998; Irmak et al., 2001; Cora et al., 1999; Fraisse et al., 2001). .The question
naturally arises as to whether these models (CROPGRO-Soybean and CERES-Maize) can give
accurate predictions of yield if all inputs are measured. This question was explored for soybeans
by Basso et al. (2001) and for maize by Braga (2000). They ran the models for each grid point
without any calibration and compared predicted and measured final yield. They found that the error
in predicted yield decreased as the level of measured inputs increased for each grid point. Basso
et al., (2001) reported an average RMSE of 198 kg ha-1 for the 52 grid points simulated using
measured inputs for soybeans, while Braga (2000) reported an average RMSE of 501 kg ha-1 for
43 grid points for maize.
Batchelor et al., (2002), proposed various strategies for analysing spatial and temporal yield
variability under different environmental conditions
Recent advances in the resolution and availability of remote sensing imagery, coupled with a
decrease in its associated costs, have allowed the collection of timely information on soil and crop
variability by examining spatial and temporal patterns of vegetation indices. Such information can
be used to derive inputs for crop models (Basso et al., 2001, Moran et al., 1997).
The objectives of this study were: i) to assess causes of yield variability at field scale; ii) to
understand water stress effects on grain yield and quality, iii) to spatially validate CERES-Wheat
crop model.
Materials and methods
Site description and data collection
A field-scale experiment was carried out on durum wheat at the Experimental Institute for Cereal
Research located in Foggia (41° 28’, 15° 32’, 75 m a. s.l.). The 3 ha field selected a predominant
clay-loam soil with calcareous area well defined. A datalogger was installed to collect daily weather
data on solar radiation, minimum, maximum temperature and precipitation, which are required as
model input.
A regular grid-sampling scheme (25 m) was imposed on the field to select 28 locations. For each
28 locations, 3 additional points were further selected at 1, 3, and 5 m from the grid point adding
to a total of 84 sampling points. Soil physical (bulk density, sand %, silt % and clay %) and
chemical (pH, Total N, P, K, Total and Active limestone, Organic C) properties were measured on
sampling points for the soil profile (0-90 cm) with depth increments of 15 cm. Soil water content
was measured every fortnight for the soil profile using the gravimetric method. Spectral
measurements were made with a handheld multi-spectral radiometer MSR5 (Cropscan Inc.). The
NDVI was calculated using narrow-band values as follows:
NDVI = (R900 - R680)/(R900 + R680)
(1)
where R is the reflectance and the sub-index is the wavelength (nm). The rather small number of
samples collected throughout the season was sufficient to allow the identification of zones of
similar reflectance within the field where the model was executed.
54
Precision Agriculture


---

Agronomic management
The field was planted on December 1 with Durum Wheat (Triticum Durum Desf.) cv. Adamello,
in 17 cm rows at a seeding rate of 450 seeds m-2. Fertilizer and herbicide applications were
performed following standard recommendations for the area of study. Fertilizer (18-46 N-P2O5)
was broadcast before sowing at 200 kg ha-1 and the trials were side dressed at tillering with 52 kg
N ha-1. Weeds were controlled with post-emergence herbicides using appropriate chemicals.
Grain yield and grain quality were determined by harvesting triplicate subplots (5 square meter
each) around each grid point. The grains were weighed and analysed for protein content (% dry
matter) using the Kjeldahl method. Grain moisture was obtained after harvest on a sub-sample from
each harvested area. Measurements taken on each grid point were interpolated using punctual
kriging technique available in GS + Version 5.1 (Gamma Design Software, 1999).
Crop simulations
The model used for the simulating durum wheat grain yield was CERES- Wheat (Ritchie et al.
1985). CERES Wheat is a process oriented model that simulates plant responses to environmental
conditions (soil and weather), genetics and management strategies. The upper and lower limit of
soil water availability required by the model was determined using a pedotransfer function based
on soil texture (Ritchie et al., 1999). Potential extractable soil water (PESW) was determined by
subtracting the lower limit of plant water availability from upper limit for each soil layer and
integrating it for the entire profile. The model performance was evaluated using the Root Mean
Square Error (RMSE):
(2)
where yi are the measurements, yˆithe predictions, and n is the number of comparisons.
Wheat yield was simulated using inputs varying from field averages to spatially variable inputs.
The model was executed on each grid point and on zones of similar reflectance.
Results and discussions
Field measurements
Above average temperatures in December coupled with extremely dry weather condition, caused
the crop emergence and plant population to be highly variable in space and time (Figure 1). Plant
population varied from 360 to 480 plants m-2. The area with a lower potential extractable soil water
(Figure 2) emerged on December 20th while the rest of the field emergence occurred on January
3rd. These differences were due to the different soil water content at planting (Figure 3a, b). Soil
water content varied highly both in space and time. Soil water content was initially higher in the
area where the crop emerged first (figure 3a). This area was characterized by high active and total
limestone content as well as a lower clay percentage compared to the rest of the field. Seed emerged
earlier here due to a better seed-soil contact, a crucial condition for good seed germination (Wuest
et al., 1999). After the first big rain that occurred in January, the presence of calcareous and lower
field capacity caused this area to have a lower soil water content (Figure 3b). Figure 4a shows the
soil water content change for the soil layer 0-15 cm that occurred between Feb. 3 and Jan 26. The
negative values demonstrate a higher water uptake by the crop in the area where the crop emerged
earlier. The area that emerged later showed a negative soil water content change between March
Precision Agriculture
55
(
)
2
/
1
1
2
ˆ
1




−
=

=
n
i
i
i
y
y
n
RMSE
  
 
 


---

56
Precision Agriculture
Figure 1. Plant population (plant m-2).
Figure 2. Plant extractable soil water (ratio).
                                                meter            
4590600 4590650 4590700 4590750 4590800 4590850
0.112
0.116
0.12
0.124
0.128
0.132
0.136
0.14
 
  
 
 
 
 
 
 
 
 
 
 
 
 
                                                          
meter                                                         
4590550 4590600 4590650 4590700 4590750 4590800 4590850
542150
542200
542250
542300
542350
542400
542450
3-1
3-1
3-1
3-1
3-1
3-1
3-1
3-1
3-1
3-1
3-1
3-1
3-1
3-1
3-1
3-1
3-1
3-1
20-12
20-12
20-12
20-12
3-1
3-1
3-1
20-12
3-1
3-1
360
380
400
420
440
460
480
 
                                                        
                                                              meter             (a)                                                                 meter                 (b)        
4590600 4590650 4590700 4590750 4590800 4590850
22.5
25.5
28.5
31.5
4590600 4590650 4590700 4590750 4590800 4590850
542200
542250
542300
542350
542400
542450
11.5
12.5
13.5
14.5
15.5
16.5
17.5
18.5
Figure 3.Volumetric soil water content (layer 0-15 cm) a.Dec 1, 2000, b.Jan 26, 2001.


---

23 -April 10 (Figure 4b) compared to area that had an early emergence. Crop growth and
development were highly influenced by limited water supply throughout the season.
Figure 5 shows an NDVI map calculated from spectral measurements carried out April 6, 2001.
The NDVI values varied from 0.69 in the area with higher biomass and earlier emergence, to 0.53
in the area that emerged later. Grain quality analysis showed a spatial variability of grain protein
that varied from 12% to 26% (Figure 6). The areas of high protein content corresponded to the low
yielding areas. Wheat yield was very low and spatially variable across the field. Yield ranged from
0.1 ton ha-1 to 2.2 ton ha-1(Figure 7a). The spatial distribution of yield was consistent with other
field measurements (soil water, biomass, plant population) and by the remote sensing image that
showed high reflectance in the high yielding area.
Precision Agriculture
57
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
                                                                      meter           (a)                                                                       meter        (b)    
4590600 4590650 4590700 4590750 4590800 4590850
542200
542250
542300
542350
542400
542450
4590600 4590650 4590700 4590750 4590800 4590850
-8
-6
-4
-2
0
-3.5
-1.5
0.5
2.5
4.5
Figure 4. Soil water content change (0-15 cm) a. February 3 - Jan 26,2001; b.April 10 - March
23,2001.
 
 
 
 
 
 
 
 
 
 
 
 
 
 
                                                        meter                                                  
4590600 4590650 4590700 4590750 4590800 4590850
542200
542250
542300
542350
542400
542450
0.53
0.57
0.61
0.65
0.69
Figure 5. NDVI map taken on April, 6, 2001.


---

Crop simulations
Error in yield prediction decreased as the level of input details increased. Inputs level varied from
average simulated initial condition and target plant population to measured initial condition and
effective plant population. When site-specific soil and plant input were used in the simulation runs,
the model was able to closely predict the yield. The RMSE was 0.4 t ha-1. When the model was
used to simulate the areas selected using NDVI, the RMSE for the model performance was 0.2 t
ha-1.
The model overestimated protein content for all the points by 15% compared to the measured
values. Data on soil water content simulation is not shown here, but the model was able to closely
predict the soil water for each point and date with a RMSE for the integrated soil profile of 8%.
58
Precision Agriculture
                                  meter            
4590600 4590650 4590700 4590750 4590800 4590850
12
16
20
24
Figure 6. Grain protein content (% d. m).
 
  
 
 
 
 
 
 
 
 
 
 
 
 
 
                                                         meter                                                                                                   meter            
4590600 4590650 4590700 4590750 4590800 4590850
542200
542250
542300
542350
542400
542450
0
0.6
1.2
1.8
2.4
0
0.6
1.2
1.8
2.4
4590600 4590650 4590700 4590750 4590800 4590850
Figure 7.Yield map t ha-1 (left: Measured; right: Simulated).


---

Conclusion
Severe water stress occurred throughout the season causing the wheat yield to be very low and
spatially variable across the field. Soil water content also varied spatially and temporally. The
variability in wheat plant population and initial soil water content across the field provided
validation of the plant population and initial condition effects on yield predicted by the CERES-
Wheat model. The model was able to closely predict the yield across the field when the correct
inputs were used, confirming great potential for use in yield map interpretation.
Reference
Basso, B., Ritchie, J.T., Pierce, F.J., Jones, J.W., Braga, R.N. 2001. Spatial validation of crop models for
precision agriculture. Agricultural Systems 68 97-112.
Batchelor, W.D., Basso, B., Paz, O.J. 2002. Examples of strategies to analyze spatial and temporal yield
variability using crop models. European Journal of Agronomy 18 141-158.
Braga, R.N. 2000. Predicting the spatial pattern of corn yield under water limiting conditions. Ph.D.
Dissertation. University of Florida. Gainesville, FL. USA.
Cora, J.E., F.J. Pierce, B. Basso, and J.T. Ritchie. 1999. Simulation of within-field variability of corn yield with
Ceres-Maize model. In: P.C. Robert, R.H. Rust, and W.E. Larson (ed.), Precision Agriculture, ASA-CSSA-
SSSA, Madison, Wisconsin, USA. pp. 1309-1319.
Fraisse, C.W., K.A. Sudduth and N.R. Kitchen. 2001. Calibration of the CERES-Maize model for simulating
site-specific crop development and yield on claypan soils. Applied Engineering in Agriculture 17(4) 547-
556.
Gamma Design Software, 1999. Gs+: geostatistics for the environmental sciences. Version 3.5. Gamma Design
Software, Plainwell, MI, USA p.44,.
Irmak, A., J.W. Jones, W.D. Batchelor and J.O. Paz. 2001. Estimating spatially variable soil properties for
application of crop models in precision agriculture. Transaction of the ASAE 44(5) 1343-1353.
Moran, M.S., Inoue, Y., Barnes., E.M. 1997. Opportunities and limitations for image- based remote sensing
in precision crop management. Remote Sensing of the Environment 61 319-346.
Paz, J.O., W.D. Batchelor, T.S. Colvin, S.D. Logsdon, T.C. Kaspar, and D.L. Karlen.1998. Analysis of water
stress effects causing spatial yield variability in soybeans. Transactions of the ASAE 41(5) 1527-1534.
Ritchie, J.T. 1998. Cereal growth and development. In: G.Y. Tsuji, G.Hoogenboom, and P.K. Thornton (eds.),
Understanding 
Options 
for 
Agricultural 
Production, 
Kluwer 
in 
cooperation 
with
ICASA,Dordrecht/Boston/London. pp. 41-54.
Ritchie, J.T., Gerakis, A., Suleiman, A. 1999. Simple Model To Estimate Field- Measured Soil Water Limits.
Transaction ASAE 42 1609-1614.
Sadler, E. J., B. K. Gerwig, D. E. Evans, W. J. Busscher, and P. J. Bauer. 2000. Site-specific modeling of corn
yield in the SE Coastal Plain. Agricultural Systems 64(3) 189-207.
Wuest, S.B., Albrecht, S. L., Skirvin, K. W. 1999. Vapor Transport vs. Seed-Soil Contact in Wheat
Germination. Agronomy Journal 91 783-787.
Precision Agriculture
59
