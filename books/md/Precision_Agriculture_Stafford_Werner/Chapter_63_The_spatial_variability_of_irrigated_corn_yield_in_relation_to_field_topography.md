# The spatial variability of irrigated corn yield in relation to field topography

*Source: Precision Agriculture (Stafford & Werner), pages 386-393*

The spatial variability of irrigated corn yield in relation to field
topography
J.R. Marques da Silva1 and C. Alexandre2
1Universidade de Évora, Dep. Engenharia Rural- P.O. Box 94 - 7002-554 Évora, Portugal
2Universidade de Évora, Dep. Geociências - P.O. Box 94 - 7002-554 Évora, Portugal
jmsilva@uevora.pt
Abstract
Corn yield and topography were sampled at two different sites, A and B, with an area of 26 ha and
24 ha respectively, on a single plot of irrigated cropland. The aim of the study was to determine
the relationship between corn yield and field topography. The study was carried out in the Alentejo
region of Portugal. Corn yield was measured with a combine harvester fitted with a grain-flow
sensor and positioned by means of the Global Positioning System (GPS). The geo-statistical
analysis of these data showed that spatial variability in corn yields differed not only from site to
site on a single plot of land but also from one area to another at a given site. The geo-statistical
range of influence on corn yields for the two sites ranged from 74 m to 280 m. Regression analysis
indicated that computed topographic attributes such as Moore’s wetness index and contributing or
upslope areas had significantly influenced corn yield. These topographic attributes accounted for
only 28% of variability in corn yield for the two sites, however 48% of yield variability was
explained when the analysis was restricted to a given range of yield data. These results point to the
importance of topography in influencing irrigated corn yield.
Keywords: spatial variability, topography, yield, GIS, GPS.
Introduction
A number of researchers, such as Braga (2000), Bakhsh et al. (2000) and Lamb et al. (1997), have
attempted to increase our understanding of the factors which limit crop yield, but most have
encountered difficulties in the interpretation of the results of studies carried out, either due to the
lack of consistency of results over a series of years, or because various combinations of soil
properties have not explained the observed yield variations. Meanwhile, Yang et al. (1998), showed
by regression analysis that topographic attributes such as altitude, slope and direction have
significant effects on wheat yields. Such information on spatio-temporal crop variability and its
relationship to topographic features is potentially useful for site-specific crop management.
The Alentejo region of Portugal, located approximately between Lisbon and Algarve, is
characterised by hot dry summers and the only way of growing corn is by means of irrigation. The
topography is generally undulated, and in many areas complex, making the use of a center pivot
spray irrigation system difficult. Problems of the spatial variation of irrigated corn yields using
center pivot irrigation are mostly concerned with the difficulty in managing these irrigation
systems in the presence of complex topography rather than different spatial soil characteristics or
production technology.
When this irrigation equipment is operated, there is an increase in the rate of application along the
span from the centre, or core, to the end, which leads to increased flow and erosion problems as
the span length increases. Associated with these high application rates is a high level of kinetic
energy caused by the impact of droplets of water on the soil, which leads to the formation of a crust,
reduction in infiltration (Thompson & James, 1985), and increased run-off and erosion. Sharma
Precision Agriculture
385


---

et al. (1991) showed that the detachment of soil, the first stage in crust formation, increases with
an increase in the kinetic energy of water droplets.
The main aim of this study was to evaluate the spatial variability of spray-irrigated corn yield in
the presence of complex topography. Our working hypothesis was that the variability of yield is
mainly due to topography, which influence the behaviour of water in the soil. This study addressed
the two following questions. What variations in topography best explain the spatial variability of
corn yield? Which of these variables are associated with irrigation management?
Materials and methods
The study was carried out in Terena, near Alandroal, 80 km east of Évora. The experimental data
was collected in the parcel Folhinha inside of the farm Pigeiro.
A Trimble RTK / PP - 4700” GPS survey-grade receiver was used to carry out a topographical
survey of the irrigated area (Figure 1); sampling density was 5 m in the row and 15 m in the inter-
row (Figure 1). The planimetric and altimetric error of this system was less than 0.02 m and 0.04
m, respectively.
A grid-based digital elevation model (DEM) with 1-m resolution was constructed by importing the
point elevation data obtained from the topographic survey to ArcView software (ESRI, 1999). With
the point data a irregular network of triangles (TIN) was calculated. This vector information is
converted into a raster DEM by using the grid-based geographic analysis module “Spatial Analyst
v1.1” (ESRI, 1999).
Using ArcView the following topographic attributes were calculated from the DEM: the local slope
gradient (S), Specific catchment’s area (SCa), and Moore’s wetness index (Moore et al., 1993a).
386
Precision Agriculture
Figure 1.Topography of study zone showing sites at which soil monoliths were sampled.


---

This index is given by W=ln(SCa/S), where SCa is the specific catchment’s area (m2m-1) and S the
slope angle (degrees). For this index it is assumed that SCa is proportional to the discharge per unit
width and that steady-state conditions prevail. The Wetness index is a hydrologically based
compound index and has been used to characterize the spatial distribution of zones of surface
saturation and soil water content in landscapes (Moore et al., 1988, 1993b). One of the applications
of upslope or contributing area is for the prediction of the location of ephemeral gullies (Thorne
et al. 1987, Moore et al. 1988). Moore at al. (1988) state that ephemeral gullies can be formed
when: SCa.S > 18 and ln(SCa/S) > 6.8. For grid structures the specific catchment’s area can be
obtained by dividing the catchment’s area of the cell by the effective contour length.
A CASE combine harvester with mass flow sensor and GPS receiver was used for obtaining site-
specific measurements of grain yield and grain moisture at harvest. Yield data were collected
within a single irrigated field at two different sites: A and B (Figure 1). The number of recorded
observations measured 1,111 in site A and 777 in site B.
At sites A and B, topographical variables were analysed with reference to yield at 109 points in site
A and 102 points in site B. Analysis was carried out based on the coordinate of the sample point
and with circle radii of 5, 10, 25 and 50 metres around the sample point. A database was thus
constructed with minimum, maximum, range and average values for the following variables: yield,
percentage gradient, specific catchment’s area and Moore’s wetness index for each circle
considered (Table 1). In order to resize the variables, these were normalised, taking into account
the following equation: Vn=(Vi-Va)/Vs, where Vn is the normalised variable, Vi the variable value
that we want to normalise, Va the variable average and Vs the variable standard deviation.
Results and discussion
One of the first steps involved the detection of the presence of, and if necessary the elimination
of, yield correlation with position (Desmet, 1997). A spatial quadratic regression shows that at sites
Precision Agriculture
387
Table 1.Variables database.
Main Variable
Circular radii 
Variables in the database (min-minimum value;
around sample max-maximum value; rag-range; ave-average value)
point (m)
5
Pmin5, Pmax5, Prag5, Pave5
Yield, P (t ha-1)
10
Pmin10, Pmax10, Prag10, Pave10
25
Pmin25, Pmax25, Prag25, Pave25
50
Pmin50, Pmax50, Prag50, Pave50
5
Dmin5, Dmax5, Drag5, Dave5
Slope gradient, S (%)
10
Dmin10, Dmax10, Drag10, Dave10
25
Dmin25, Dmax25, Drag25, Dave25
50
Dmin50, Dmax50, Drag50, Dave50
5
SCamin5, SCamax5, SCarag5, SCaave5
Specific catchment’s
10
SCamin10, SCamax10, SCarag10, SCaave10
area, SCa (m2 m-1)
25
SCamin25, SCamax25, SCarag25, SCaave25
50
SCamin50, SCamax50, SCarag50, SCaave50
5
Wmin5,Wmax5,Wrag5,Wave5
Moore’s wetness index,
10
Wmin10,Wmax10,Wrag10,Wave10
W
25
Wmin25,Wmax25,Wrag25,Wave25
50
Wmin50,Wmax50,Wrag50,Wave50


---

A and B 10.8 and 11.7% of the variance in yield can be explained by the effect of spatial location.
Due to the fact that this autocorrelation is very low, geo-statistical analysis of raw yield data was
carried out, otherwise the analysis of regression equation residuals would have had to be carried
out because the random variability in yield observations would have hidden the spatial continuity
of the variable (Galant & Wilson, 2000).
The geo-statistical range of correlation ranged from 170 m to 280 m at site A, with a direction of
higher continuity between data points of 136º and from 74 m to 133 m at site B, with a direction of
higher continuity between data points of 45º. Two variogram models were adjusted to the empirical
variograms obtained, a sphere variogram model for site A and a power variogram model for site B.
The final stage consisted in creating a yield surface by interpolation with a resolution of 1 m, using
a kriging estimator (Figure 2).
An attempt was made initially to carry out multivariate analysis between absolute yield data and
variables specific catchment’s area, SCa, Moore’s wetness index, W and percentage slope, S, but
this was not very successful because the highest coefficient of multiple determination (R2) obtained
was 28% (P<0.05).
At site A, wetness index (W) is the variable that correlates best with average yield, and this
correlation is positive (Table 2). Specific catchment’s area (SCa) and slope (S) correlate negatively
with yield. In our opinion, it is reasonable that S should correlate negatively with yield due to the
fact that in the areas in which S is highest, water is likely to run off, especially since the irrigation
system is capable of a rate of delivery exceeding the soil infiltration capacity. With this type of
irrigation system the relationship between SCa and yield depends on soil available moisture for
plants. Under drought conditions, yield will rise as SCa increases because the opportunity of
getting runoff water from the upper positions is higher; for the same reason, if there is water in
excess, yield will fall as SCa increases. By definition, the spatial distribution of the wetness index
388
Precision Agriculture
Figure 2.Yield surfaces at sites A and B.


---

(W) that characterizes water flow paths also shows the potential for differences in soil available
water within complex landscapes. In addition, W will also vary by infiltration capacity which is a
function of soil type and intensity of irrigation. At site A, Wmin50 gave the highest correlation with
average yield accounting for 47.5% of the variation in Pave50 (Table 2).
At site B, topography accounts for only 20% of the variation in Pave50 (Table 2) thus suggesting
that non-topographical factors could also affect yield at this site.
When a joint analysis of the two sites, A and B, was carried out, it was found that multiple coefficient
of determination, R2, for the two sites taken together are lower than the highest R2 considered in
isolation. Here, topography accounts for only 28% of the variation in Pave50 (Table 2).
Values of the Wave50 <5.2 correspond with areas in which values of Pave50 are least (Figure 3). This
indicates that the W index could provide an excellent index for diagnosis of low yielding areas
negatively affected by a lack of moisture. In contrast, SCa may provide a useful index for identifying
areas that experience low yields due to problems of excess water created by surface run-off from
higher areas (Figure 4). In this case, SCaave50 values above 200 m at site A and above 1,000 m at
site B could indicate areas in which yield is negatively affected by problems of excess water.
Precision Agriculture
389
Table 2. Intercept and slope terms, and multiple coefficient of determination (R2) for multiple
regression models predicting yield (P) from wetness index (W), slope (S), and specific
catchment’s area (SCa) .
Pave50 =
Intercept at origin
Wmin50
Srag50
SCaave50
R2
Site A
0.0
+0.6893
-
-
0.47
Site B
0.3060
+0.2700
-0.1099
-0.001067
0.20
Site A+B
0.1820
+0.4980
-
-0.000741
0.28
- denotes not significant at 5% level of probability.
Figure 3. Superposition of Wave50, lower and upper at 5.2, on surfaces Pave50 at sites A and B.


---

Conclusion
Some problems connected with low yields of irrigated crops may be due to topographic
complexity and the type of irrigation system used. With centre pivot spray irrigation systems, the
Wave50 index was shown to be useful for the identification of field areas in which low yields may
be due to a lack of water. At the same time, SCa was found to be useful for the identification of
field areas in which low yields are due to excess water and consequent drainage problems.
Acknowledgment
The research reported on this paper was conducted with financial support from the PO-AGRO
research program (project AGRO 350)
References
Bakhsh, A., Jaynes, D. B., Colvin, T. S. and Kanwar, R. S., 2000. Spatio-temporal analysis of yield variability
for a corn-soybean field in Iowa. Transactions of the American Society of Agricultural Engineers 43 (1)
31-38
Braga, R. P., 2000. Predicting the spatial pattern of grain yield under water limiting conditions. PhD dissert.
Gainsville, Fla.: University of Florida.
Desmet, J., 1997. Effects of interpolation errors on the analysis of DEMs. Earth Surface Processes and
Landforms, 22 563-580.
ESRI (1999); ArcView. Environmental Systems Research, Institute, Inc.
Gallant, J. C. and Wilson, J. P., 2000. Primary topographic attributes. Terrain analysis. Principles and
applications, Wilson, J. P. and Gallant, J. C. (eds.), Wiley & Sons, 51-85
Lamb, J. A., Dowdy, R. H., Anderson, J. L. and Rehm, G. W. 1997. Spatial and temporal stability of corn yields.
Journal of Production Agriculture 10 (3) 410-414.
390
Precision Agriculture
Figure 4. Superposition of SCaave50 on Pave50 surfaces at sites A and B.


---

Moore, I. D., Burch, G. L. and MacKenzie, D. H., 1988. Topographic effects on the distribution of surface soil
water and the location of ephemeral gullies. Transactions of the American Society of Agricultural
Engineers, 31(4) 1098-1107.
Moore, I. D., Gessler, P. E., Nielsen, G. A. and Peterson, G. A. 1993a. Soil attribute prediction using terrain
analysis. Soil Science Society of America Journal 57 443-452.
Moore, I.D., Turner, A.K., Wilson, J.P., Jensen, S.K. and Band, L.E. 1993b. GIS and land surface-subsurface
process modelling . In: Goodchild, M.F. et al. (Ed.). Environmental modelling and GIS. Oxford Univ.
Press, Oxford, England.
Sharma, P.P., Gupta, S.C. and Rawls, W.J. 1991. Soil detachment by single raindrops of varying kinetic energy.
Soil Science Society of America Journal, 55 301-307.
Thompson, A.L. and James, L.G. 1985. Water droplet impact and its effect on infiltration. Transactions of the
American Society of Agricultural Engineers, 28 (5) 1506-1510.
Thorne, C. R., Zevenbergen, L. W., Burt, T. P. and Butcher, D. P., 1987. Terrain analysis for quantitative
description of zero-order basins. In: Erosion and Sedimentation in the Pacific Rim, Proc. of the Corvallis
Symposium, IAHS Publ. No. 165, 121-130
Yang, C., Peterson, C. L., Shropshire, G. J. and Otawa, T. 1998. Spatial variability of field topography and
wheat yield in the Palouse Region of the Pacific Northwest. Transactions of the American Society of
Agricultural Engineers 41 (1) 17-27.
Precision Agriculture
391
