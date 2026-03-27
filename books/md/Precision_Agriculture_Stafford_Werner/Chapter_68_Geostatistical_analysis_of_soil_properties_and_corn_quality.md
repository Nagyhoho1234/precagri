# Geostatistical analysis of soil properties and corn quality

*Source: Precision Agriculture (Stafford & Werner), pages 418-425*

Geostatistical analysis of soil properties and corn quality
Y. Miao, P.C. Robert and D.J. Mulla
Department of Soil, Water, and Climate, University of Minnesota, St. Paul, MN 55108, USA
ymiao@soils.umn.edu
Abstract
This study used geostatistical methods to examine the spatial structures of soil properties and corn
quality parameters for the year 2000 in an Eastern Illinois corn field. It was found that soil
properties were either strongly or moderately correlated in space. Corn oil did not show any spatial
dependence, corn protein and starch of two Pioneer hybrids, 33G26 and 33Y18, showed either
strong or moderate spatial dependence. Spatial dependence of corn quality parameters were weaker
compared with soil properties, and their spatial structures were quality parameter- and hybrid-
specific. Attempts to use more intensively measured surrogate data (corn yield, relative elevation,
and soil electrical conductivity (EC)) and co-kriging to estimate spatial patterns of corn quality
parameters were not very successful with data from 2000 for this field.
Keywords: geostatistical analysis, soil properties, corn quality, co-kriging.
Introduction
Interest in using precision agriculture technologies to optimize both crop yield and quality has been
increasing in recent years. However, before this can be done, the spatial and temporal variability
of crop quality parameters and their site-specific relationships with soil and landscape
characteristics need to be clearly understood.
Corn (Zea mays L.) has more than 3,500 different uses (NCGA, 2002), and different uses have
different quality requirements. Whatever the specific quality requirements, best results for any
usage will require using corn with uniform and consistent quality for that purpose. Significant corn
quality variability has been found not only at regional and farm levels (Hurburg, 1994), but at field
and within-field levels as well (Hopkins, 2001). Within-field variability of corn oil, protein and
starch has been found to be related to soil properties, topography, electrical conductivity (EC), and
soil types.
Geostatistics has been used to study the spatial variability of crop quality parameters (Nugteren,
1999; Stewart et al., 2002). However, no study has compared the spatial structures of corn quality
parameters among different hybrids, which will influence corn quality sampling and spatial
estimation. The objectives of this study were to characterize the spatial structures of soil
properties and corn quality parameters (oil, protein and starch content), compare within-field
hybrid differences in spatial structures of corn quality, and to determine the feasibility of estimating
spatial patterns in corn oil, protein, and starch content using surrogate data and co-kriging.
Materials and methods
A 32.8 ha no-till field near Paris, eastern Illinois, was chosen for this study. This field is very flat,
with 4.57m difference in relative elevation. It is composed of two principal soil mapping units:
Flanagan silt loam in the west half, and Drummer silt clay loam in the east half of the field. It has
been in a corn-soybean [Glycine max (L.) Merr.] rotation for many years, and has been under no-
till since 1991. P and K fertilizers have been applied using variable-rate technology (VRT) since
1995, and yield has been monitored for the same period. N fertilizer (Anhydrous Ammonia) was
till-applied in the fall of 1999 with N-Serve at a constant rate of 181.4 kg/ha actual N. Two Pioneer
Precision Agriculture
417


---

hybrids, 33G26 and 33Y18, were planted side-by-side (6 rows by 6 rows) on April 26, 2000, using
the Pioneer Split-Planter Comparison Method (Doerge and Gardner, 1998). Five corn ears of each
hybrid were hand-collected before harvest on a regular grid of about 47 x 66 m, and later analyzed
for total oil, protein and starch content using an INFRATEC® 1229 NIR Grain Analyzer (Perstorp
Analytical Inc., Silver Springs, MN). The grain quality parameters were reported on a dry-weight
basis. Corn yield data was obtained from an AgLeader yield monitor and filtered for extreme
values. Yield maps of both hybrids were generated using the inverse distance weighting (IDW)
interpolation method. Soil samples were collected after the 2000 harvest from all corn sampling
locations and analyzed by A&L Great Lakes Laboratories (Fort Wayne, IN) for different soil
properties. The field was also surveyed for topography with differential GPS, and EC with the
Geonics EM 38 instrument by Independent Field Management Inc. The data were collected at
about 6 x 20 meter scale.
Semi-variogram analysis was conducted using GS+ version 5.3a (Gamma Design Software,
Plainwell, MI). Kriging and co-kriging were conducted using the Geostatistical Analyst extension
in ArcGIS (ESRI, 2001). Isotropic models were fitted in all cases. Selection of semi-variogram
models was mainly based on Residual Sums of Squares (RSS), and correlation coefficient (R2)
(Robertson, 2000). A uniform lag interval was used and each lag generally had at least more than
30 data pairs. The class of spatial dependence was determined as the ratio of structural variance
C and sill (Robertson et al., 1997). Mean correlation distance (MCD) was developed by Han et al.
(1994) to estimate the upper limit of grid cell size for site-specific crop management (SSCM). It
is a more appropriate estimation of the distance at which soil or crop properties are highly related
(Solie et al., 1999). MCD was calculated using the following equation (Han et al., 1994):
(1)
where C0 is the nugget variance, C is the structural variance, and A is the effective range of spatial
dependence.
Results and discussion
Soil properties
Most soil properties displayed either strong or moderate spatial dependence (Table 1). The range
of spatial dependence varied from 113.4 to 357 m. MCD values varied from 38 to 104 m. They are
more accurate estimation of the ranges of spatial dependence, especially when nugget effects are
large. The semi-variogram models fitted were spherical or exponential (Table 1, Figures 1 - 3).
Corn quality parameters
Corn quality parameters showed weaker spatial dependence compared with soil properties. Corn
oil of both hybrids showed pure nugget effects (Table 2 and Figure 4). These may be caused by a
large measurement and sampling error, and/or micro-variability that could not be detected at the
scale of sampling used in this study. If no spatial structure can be detected by increasing the detail
or intensity of sampling, then the best estimator of variation would be the coefficient of variation
(CV). Corn protein of the two hybrids showed different spatial structures: Pioneer 33G26 showed
moderate spatial dependence, with a range of 334 m. Pioneer 33Y18 showed strong spatial
dependence, but the range was much shorter (93 m) (Table 2 and Figure 5). The MCD values were
also quite different. Corn starch of these two hybrids showed similar spatial structure: all had
418
Precision Agriculture
A
C
C
C
MCD
*
*
8
3
0 +
=
                                                            


---

Precision Agriculture
419
Table 1. Semi-variogram parameters of soil properties in the study field (2000).
Soil
C0
C0 +C
C/(C0+C)
A
MCD
R2
Model
Class
Property
(%)
(m)
(m)
OM
0.66
2.02
67.33
306.0
77.26
0.953
Spherical
M
P
34.1
265.9
87.18
156.0
51.00
0.891
Exponential
S
K
547
1467
62.71
180.9
42.54
0.958
Exponential
M
pH
0.085
0.174
51.15
357.0
68.48
0.956
Spherical
M
CEC
1.42
17.33
91.81
301.0
103.63
0.977
Spherical
S
S
0.115
0.976
88.22
113.4
37.52
0.731
Exponential
S
Note: C0: Nugget; C0+C: Sill; A: Range; M: Moderate Spatial Dependence; S: Strong Spatial
Dependence; R: Random or Pure Nugget Effect.
OM 
P 
70.
140.
210.
280.
0
150
300
450
600
Semivariance
Separation Distance (m)
0.00
0.71
1.42
2.13
0
92
183
275
367
458
550
Semivariance
Separation Distance (m)
OM
P
70.
140.
210.
280.
0
150
300
450
600
Semivariance
Separation Distance (m)
0.00
0.71
1.42
2.13
0
92
183
275
367
458
550
Semivariance
Separation Distance (m)
OM
P
Figure 1. Semi-variogram of soil organic matter (OM) (left) and soil P (right).
0
382
765
1147
1530
112
225
337
450
Semivariance
Separation Distance (m)
0
0.05
0.09
0.14
0.18
125
250
375
500
Semivariance
Separation Distance (m)
K
pH
0
382
765
1147
1530
112
225
337
450
Semivariance
Separation Distance (m)
0
0.05
0.09
0.14
0.18
125
250
375
500
Semivariance
Separation Distance (m)
K
pH
Figure 2. Semi-variogram of soil K (left) and soil pH (right).
0
4.6
9.2
13.7
18.3
150
300
450
600
Semivariance
Separation Distance (m)
0.27
0.54
0.82
1.09
0
113
225
338
450
Semivariance
Separation Distance (m)
CEC
S
0
4.6
9.2
13.7
18.3
150
300
450
600
Semivariance
Separation Distance (m)
0.27
0.54
0.82
1.09
0
113
225
338
450
Semivariance
Separation Distance (m)
CEC
S
Figure 3. Semi-variogram of soil CEC (left) and soil S (right).


---

moderate spatial dependence, and were best described with a spherical model. Only ranges were
different, with Pioneer 33G26 having longer range and MCD than 33Y18 (Table 2 and Figure 6).
These results suggest that appropriate corn quality sampling density is quality parameter- and
hybrid-specific.
420
Precision Agriculture
Table 2. Semi-variogram parameters of corn quality in the study site (2000).
Corn Quality Hybrid
C0
C0 +C
C/(C0+C) 
A
MCD
R2
Model
Class
(%)
m
m
Oil
33G26
--
--
--
--
--
--
--
R
33Y18
--
--
--
--
--
--
--
R
Protein
33G26
0.0659
0.1328
50.38
334
63.1
0.84
Spherical M
33Y18
0.0011
0.1312
99.16
93
34.6
0.71
Spherical S
Starch
33G26
0.1738
0.3846
54.81
563
115.7
0.96
Spherical M
33Y18
0.1936
0.4592
57.84
365
79.2
0.96
Spherical M
 
 
0.01
0.02
0.03
0.04
0
125
250
375
500
Semivariance
Separation Distance (m)
Oil, 33G26
Oil, 33Y18
0.01
0.02
0.03
0.04
0
125
250
375
500
Semivariance
Separation Distance (m)
Oil, 33G26
Oil, 33Y18
Figure 4. Semi-variogram of corn oil in the study site(33G26 (left) and 33Y18 (right), 2000).
 
0.03
0.06
0.10
0.14
0
138
275
412
550
Semivariance
Separation Distance (m)
0.00
0.04
0.07
0.11
0.14
0
138
275
412
550
Semivariance
Separation Distance (m)
Protein, 33G26
Protein, 33Y18
0.03
0.06
0.10
0.14
0
138
275
412
550
Semivariance
Separation Distance (m)
0.00
0.04
0.07
0.11
0.14
0
138
275
412
550
Semivariance
Separation Distance (m)
Protein, 33G26
Protein, 33Y18
Figure 5.Semi-variogram of corn protein in the study site (33G26 (left) and 33Y18 (right),2000).
0.1
0.2
0.3
0.4
0
150
300
450
600
Semivariance
Separation Distance (m)
0.12
0.24
0.36
0.48
0
125
250
375
500
Semivariance
Separation Distance (m)
Starch, 33G26
Starch, 33Y18
0.1
0.2
0.3
0.4
0
150
300
450
600
Semivariance
Separation Distance (m)
0.12
0.24
0.36
0.48
0
125
250
375
500
Semivariance
Separation Distance (m)
Starch, 33G26
Starch, 33Y18
Figure 6. Semi-variogram of corn starch in the study site (33G26 (left) and 33Y18 (right), 2000).


---

Co-kriging analysis
On-the-go grain quality sensors have been developed (Reyns et al., 2002). However, corn quality
sensors are still not commonly used in the field. Quality sampling is done manually. To reduce the
cost of sampling, and/or improve the accuracy of corn quality estimation, it is necessary to
incorporate cheaper, easier and more intensively measured data in the estimation. Co-kriging is a
popular technique for this purpose. Corn yield monitoring has been one of the most commonly
used precision agricultural technologies in the U.S., so it is very desirable to use corn yield data
and co-kriging to estimate corn quality. Other more intensively measured variables include relative
elevation, and electrical conductivity (EC).
Co-kriging, to work well, requires a strong correlation between the primary variable and the more
intensively measured variable. Correlation analysis did not detect any significant correlation
between corn quality parameters and yield. Soil EC was significantly correlated with all the quality
parameters of both hybrids except for oil of 33Y18. The field is very flat, with a difference in
relative elevation of 4.57m, so relative elevation is not significantly correlated with quality
parameters in general (Table 3). It was also found that EC was more strongly correlated with corn
quality parameters of 33G26 than 33Y18.
Corn protein of 33G26 had the most significant correlation coefficient with EC, so it was chosen
for the co-kriging analysis. Compared with the kriged protein map, the map produced with co-
kriging showed a little more detail (Figure 7), and some improvements in accuracy. Improvements
are judged based on a standardized mean closer to zero, a smaller root-mean-square (RMS)
prediction error, an average prediction standard error closer to RMS prediction error, and a
standardized RMS prediction error closer to 1 (Johnston et al., 2001). Cross-validation analysis
showed that co-kriging had smaller RMS prediction errors than kriging, but did not show any
improvements in other aspects (Table 4). These results suggest that co-kriging is not much more
accurate than kriging in this field.
Summary and conclusions
Spatial structures of soil properties and corn quality parameters from an Eastern Illinois corn field
were examined in this study. In general, corn quality parameters had weaker spatial dependence
than soil properties. Ranges of spatial dependence varied with quality parameters and hybrids,
suggesting that optimum sampling density may need to be hybrid-specific. Corn protein and starch
generally showed good spatial structures, while corn oil did not. Attempts to use surrogate data
(corn yield, relative elevation and soil EC) and co-kriging to estimate spatial patterns in corn
worked well with EC, but the resulting map was not much more accurate than that produced with
kriging. The utility of co-kriging relative to kriging may improve, however, if the sampling density
of corn quality parameters was diminished.
Precision Agriculture
421
Table 3. Correlations between corn quality and relative elevation and soil EC, 2000.
Corn Quality
Relative Elevation
EC (EM 38)
Yield
33G26
33Y18
33G26
33Y18
33G26
33Y18
Oil (%)
0.23
-0.33
Protein (%)
-0.36
-0.22
Starch (%)
0.3
0.27
Note: Only significant correlation coefficients (p < 0.05) are listed.


---

Acknowledgements
This project was funded by Cargill Crop Nutrition, Cargill Dry Corn Ingredients, and Pioneer Hi-
Bred International, Inc. The cooperation from the Barkley Farm is highly appreciated.
References
Doerge, T.A., and Gardner, D.L. 1998. On-farm testing using the adjacent strip comparison method. In: P.C.
Robert, R. H. Rust, and W. E. Larson (eds.) Precision Agriculture: Proceedings of the 4th International
Conference, ASA/CSSA/SSSA, Madison, WI, USA, pp. 603-609.
Environmental Systems Research Institute (ESRI). 2001. ArcGIS Geostatiscal Analyst. ESRI, Redlands, CA,
USA.
Han, S., Goering, C.E., and Cahn, M.D. 1994. Cell size selection for site-specific crop management.
Transactions of the ASAE. 37(1) 19-26.
Hopkins, A.T. 2001. Relationship between grain quality and soil-landscape factors. M.S. thesis. Univ. of
Minnesota, St. Paul, MN, USA.
Hurburg, C. R., Jr. 1994. Corn quality patterns in U.S. markets. Applied Engineering in Agriculture 10(4) 515-
521.
422
Precision Agriculture
Table 4. Comparison of prediction errors of kriging and co-kriging.
Prediction Errors
Kriging
Co-kriging
Mean
-0.0000704
-0.002289
Root-Mean-Square
0.3194
0.3189
Average Standard Error
0.3192
0.3139
Mean Standardized
0.0009099
-0.005599
Root-Mean-Square Standardized
1.002
1.018
Figure 7.Comparison of corn proteins maps (33G26) produced using kriging (left) and co-kriging
with EC (right).


---

Johnston, K., Ver Hoef, J.M., Krivoruchko, K., and Lucas, N. 2001. Using ArcGIS Geostatistical Analyst.
ESRI, 380 New York Street, Redlands, CA92373-8100, USA.
National Corn Growers Association (NCGA). 2002. Education: Frequently asked questions.
http://www.ncga.com/education/main/FAQ.html.
Nugteren, A. A. 1999. Corn grain quality as affected by soil properties, management, and landscape.
Usefulness and feasibility of high accuracy digital elevation models for precision agriculture. M.S. thesis.
Univ. of Minnesota, St. Paul, MN, USA.
Rynes, P., Missotten, B., Ramon, H. and De Baerdemaeker, J. 2002. A review of combine sensors for precision
farming. Precision Agriculture 3(2) 169-182.
Robertson, G.P., Klingensmith, K.M., Klug, M.J., Paul, E.A., Crum, J.R., and Ellis, B.G. 1997. Soil resources,
microbial activity, and primary production across an agricultural ecosystem. Ecological Applications 7(1)
158-170.
Robertson, G.P. 2000. GS+ User’s Guide Version 5. Gamma Design Software, Plainwell, Michigan, USA.
Solie, J.B., Raun, W. R., and Stone, M. L. 1999. Submeter spatial variability of selected soil and bermudagrass
production variables. Soil Science Society of America Journal 63 1724-1733.
Stewart, C.M., McBratney, A.B., Skerritt, J.H. 2002. Site-specific Durum wheat quality and its relationship
to soil properties in a single field in northern New South Wales. Precision Agriculture 3(2) 155-168.
Precision Agriculture
423
