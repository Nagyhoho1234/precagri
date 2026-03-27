# MOSAIC: Crop yield prediction - compiling several years’ soil and remote sensing information

*Source: Precision Agriculture (Stafford & Werner), pages 724-731*

MOSAIC: Crop yield prediction - compiling several years’ soil
and remote sensing information
O. Wendroth1, K.C. Kersebaum2, H.I. Reuter1, A. Giebel3, N. Wypler1, M. Heisig3, J. Schwarz3 and
D.R. Nielsen4
1ZALF, Institute for Soil Landscape Research, Eberswalder Str. 84, 15374 Müncheberg, Germany
2ZALF, Institute for Landscape Systems Analysis, Eberswalder Str. 84, 15374 Müncheberg,
Germany
3ATB, Institute for Agricultural Engineering, Department 4, Engineering for Crop Production,
Max-Eyth-Allee 100, 14469 Potsdam, Germany
4University of California Davis, Dept. of Land, Air and Water Resources, Davis, CA 95616, USA
owendroth@zalf.de
Abstract
Predicting spatial crop yield based on underlying field processes remains an enigma in agricultural
management. The aim of this study was to evaluate the usefulness of a normalized difference
vegetation index (NDVI) derived from remote sensing for spatial crop yield prediction. The
prediction was achieved using an autoregressive state model based on normalized grain yield and
NDVI data. Comparison of several years’ results should indicate how stable derived sets of state-
space coefficients were, and if they could be applied for predictions. Transition coefficients were
estimated for four consecutive years (1997-2000) with different crops growing on the same field
site. Except for the last year, coefficients were relatively stable in time. A common model was used
for all years, and prediction accuracy of yields was approximately 1 t ha-1. This result indicates the
promising applicability of NDVI observations in combination with state-space models for crop
yield prediction.
Keywords: crop yield map, NDVI, state-space analysis, remote sensing.
Introduction
Understanding of spatial crop yield variability remains a key problem in soil and crop management.
There does not exist a unique relation between soil properties and crop yield for a specific year
nor is the spatial crop yield pattern stable throughout subsequent years (e.g., Stafford, 1999). Crop
status at different positions in the field integrates the effect of previous growing conditions.
Coincidence of different limiting and supporting conditions at different times cause the instability
of yield patterns over different years (Reuter and Wendroth, 2003). Nevertheless, a yield
expectation needs to be derived for optimum use of resources and especially application of nitrogen
fertilizer. Therefore, it is of interest, which state variables and analytical tools are applicable for
retrospective analysis and prediction of crop yield. Remotely sensed images of the vegetative
distribution across the field may be a promising opportunity for monitoring biomass development
across agricultural fields. Moreover, for yield prediction under farm conditions, it is important to
know whether transition coefficients derived from state-space analysis are valid over several years,
and if coefficients derived for one year’s data are valid for other years and even for other crops.
To answer this and related questions, the joint MOSAIC project for Precision Agriculture was
founded as a research platform by Suedzucker AG, where the above mentioned research
institutions conduct long-term studies to enhance understanding of spatial soil processes, biomass
production and nutrient dynamics under farm conditions.
Precision Agriculture
723


---

The aim of this study was to determine the spatial relation between four years of yield data for
different crops and respective Normalized Difference Vegetation Index (NDVI), determined in each
growing season. Autoregressive transition coefficients for crop yield and NDVI should be
quantified using state-space analysis. A unique set of autoregressive coefficients should be derived
and examined for its applicability for predicting yield in respective years.
Materials and methods
Field investigation
The field investigated is located in Luettewitz, southeastern Germany, and is part of a farm owned
by Suedzucker company. The average annual temperature and rainfall are 8.0 °C, and 662 mm,
respectively. The field size is approximately 19 ha, and the soil is classified as a Luvisol (Bailly
et al., 1998), consisting of loess-derived aeolian sediments. In the years from 1997 to 2000, peas,
winter wheat, spring barley and winter rye were grown, respectively. During the vegetation season
several weeks prior to harvest, an aerial photograph was taken and the NDVI was determined
according to Steven and Jaggard (1995). Grain yields of the respective crops were monitored using
a yield monitoring system. For each of the 192 sampling points shown in Figure 1, data were
processed (Jürschik et al., 1998) and aggregated around the grid point with a radius of 10 m. For
the year 1999, only hand harvested yield values taken from 0.5 m2 plots were available. The
distances between grid points in the northern and eastern direction were 27 m.
Theory
State-space analysis has been applied as an approach for autoregressive modelling of soil and crop
processes (e.g., Morkoc et al., 1985). The theory of this analytical tool has been described, e.g., by
Shumway (1988), and Nielsen and Wendroth (2003). Briefly, the state-space system consists of two
basic equations, the state equation, and the observation equation. The state vector xi at location i
is related to the same vector at the previous location i-1 via a matrix of transition or autoregression
coefficients. As the true state of a system cannot be observed but an observation is always
724
Precision Agriculture
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
N
100
0
100
200m
Figure 1. Scheme of the field “Bei Lotte” and position of the 192 sampling points. In the spatial
analysis, array of locations began in the upper left corner, went left-right, continued right-left in
the second row, and so on..


---

associated with some noise, the state equation is embedded in an observation equation. For further
details of the theory, see Shumway (1988). It has become evident that the numerical stability of
the solution of the system is improved if original data are transformed to normalized data with
respect to their mean and standard deviation using an equation given in Nielsen et al. (1999).
State-space analysis has frequently been applied to transect data (Morkoc et al., 1985) or for two-
dimensional data arrayed as a string (Nielsen et al., 1999). However, utilizing not only the
observation at the previous location but also at neighbouring locations may provide even better use
of available information. Hence, in our analysis of crop yield variability, we not only describe the
yield Yii at a certain location i as a function of Yii-1 and NDVIi-1 at the previous location i-1, but
also as a function of the northern and southern neighbours of the yield location as a third and fourth
variable in the state vector. The common form of the state equation with transition coefficients φ
and model error ω is:
(1)
Hence, the state-equation remains one-dimensional. However, it is common in time series
analysis or its adaptation to spatial data to even include observations from parallel rows (Nielsen
and Wendroth, 2003).
Results and discussion
Normalized grain yields measured in four subsequent years between 1997 and 2000 are presented
in Figure 2. They are consistent with results observed by others (e.g., Stafford, 1999) that yields
are not strongly correlated with each other, but differ in their spatial pattern in the respective years.
This result is illustrated in Table 1, showing the relatively low correlation coefficients between the
four years’ yield data sets.
The general temporal instability of spatial crop yield patterns explains why empirical description
of spatial crop yield distribution is not very successful if based on soil and other state variables that
are stable in time, such as soil textural properties (Wendroth et al., 2003). Without doubt, biomass
production is affected by the local soil conditions. However, interactions between the growth-
affecting causes exhibit different patterns of biomass production especially due to the specific
weather conditions and limiting factors that a crop stand experiences during the vegetation period.
Hence, a promising approach is to base prediction of local biomass production on state variables
that already integrate the history of a crop stand throughout its development up to the current state
(Li and Yost, 2000). Such integrative state variables may be indirect observations of the land surface
and vegetation status, e.g., NDVI, as these variables - assuming that they can be determined with
sufficient accuracy - manifest the individual biomass pattern in each year.
The linear relationship between yield and NDVI differs for the respective years (Figure 3).
Correlation coefficients for 1997, 1998, 1999, and 2000 are -0.21, 0.40, 0.00, and 0.32,
Precision Agriculture
725
i
south
north
i
i
i
NDVI
NDVI
NDVI
Yi
Yi
ω
φ
φ
φ
φ
+
+
+
+
=
−
−
4
3
1
2
1
1
 
Table 1.Pearson correlation coefficient matrix for crop yields measured in the experimental field
during subsequent years between 1997 and 2000.
Peas 1997
W.-Wheat 1998
S.-Barley 1999
W.-Rye 2000
Peas 1997
1.00
0.31
0.15
0.08
W.-Wheat 1998
1.00
0.14
0.14
S.-Barley 1999
1.00
0.10


---

respectively. Although the overall correlation yields low values, the local linkage between
observations is not reflected by correlation coefficients but becomes obvious in the following state-
space analysis.
726
Precision Agriculture
0
50
100
150
200
-0.5
0.0
0.5
1.0
1.5
Grain Yield, normalized
Peas 1997
Winter Wheat 1998
a
0
50
100
150
200
Position
-0.5
0.0
0.5
1.0
1.5
Spring Barley 1999
Winter Rye 2000
b
Figure 2. Spatial distribution of normalized grain yield of different crops grown in the
experimental field in four consecutive years (1997-2000).
0
50
100
150
200
-0.5
0.0
0.5
1.0
1.5
Grain Yield
NDVI
Peas 1997
a
0
50
100
150
200
Position
-0.5
0.0
0.5
1.0
1.5
Yield and NDVI, normalized
W. Rye 2000
b
Figure 3. Grain yield and NDVI observed in the experimental field. Data for two years (1997 and
2000) are shown as examples.


---

As an example, a state-space model for the grain yield of peas is shown in Figure 4. In the figure,
the respective state-equation is given. The respective transition coefficients have an empirical but
no physical meaning.
Notice, that in the analysis, zero-values have been entered for those positions, where no neighbors
to the north or to the south exist. In the analysis, these zero-values are treated as missing
observations and are estimated. The spatial yield estimation is satisfying, and the magnitude of
transition coefficients indicate the contributions of previous, northern and southern neighbors
relative to the position of interest.
Next, the magnitude of coefficients should be evaluated for different years. The resulting
equations are given in Table 2.
Transition coefficients for the years 1997 and 1998 are very similar for both peas and winter wheat.
The coefficients for the 1999 data can still be considered relatively similar. However, the state-
space estimation for the data of the year 2000 yields different coefficients than in the previous three
years (Table 2). This may be caused by the noisy process of the rye yield data exhibiting stronger
point-to-point fluctuations than yield data in the other years. Nevertheless, in the following
analysis, one set of equation parameters is applied in a general autoregressive prediction model.
The coefficients are employed in an ordinary autoregressive model without the stochastic
filtering step. In this analysis only for those locations could a yield value be estimated for which
a northern and southern neighbor existed (Figure 5).
For each row, an initial yield value had to be given. In those cases, where the first value in the row
was very low (probably due to a possible delay of the signal when the harvesting process begins
in a new row) the first two values of yield were assumed to be known. This assumption has to be
addressed in further studies. Here, our intention is, to i) evaluate the yield prediction based on
Precision Agriculture
727
0
50
100
150
200
Position
-0.5
0.0
0.5
1.0
1.5
Yield, normalized
Peas 1997
95% Conf. Int.
Yii = 0.77Yii-1 - 0.09NDVIi-1 + 0.17NDVInorth + 0.11NDVIsouth + ωi
Figure 4.State-space estimation of pea yield measured in 1997 based on previous yield and NDVI
observations and the neighboring NDVI observation in the northern and southern direction.
Table 2.Transition coefficients of four years’ grain yield estimation.
Yii-1
NDVIi-1
NDVInorth
NDVIsouth
Peas 1997
0.77
-0.09
0.17
0.11
W.Wheat 1998
0.72
-0.05
0.16
0.14
S. Barley 1999
0.88
0.01
0.08
0.01
W. Rye 2000
0.53
0.25
-0.23
0.42


---

NDVI, and ii) to identify whether a common model is valid for different crops and years, and
whether a prediction in spring time becomes possible.
The prediction results for each of the investigated crops and years are shown in Figure 5. These
predictions are based on normalized data. Average prediction error for peas (1997), winter wheat
(1998), spring barley (1999) and winter rye (2000) was 0.26, 0.23, 0.25, and 0.24, respectively. If
normalized yields are back-calculated to yield data, the average prediction error for the four crops
was 0.93, 0.73, 1.87, and 0.68 t ha-1, respectively.
Conclusions
For the field site investigated, relatively similar transition coefficients were obtained for the first
three years and a different set of coefficients was gained for the fourth year. However, prediction
quality was promising for all years using a common model. Although NDVI is a promising state
variable, we conclude that more emphasis needs to be made regarding the quality of remotely
sensed vegetation status.
Acknowledgements
Funding of this project by German Research Foundation, Suedzucker AG, Agrocom., and
Amazonen-Werke is gratefully acknowledged.
728
Precision Agriculture
0
50
100
150
200
-0.5
0.0
0.5
1.0
1.5
Grain Yield measured
Yield estimated with common model
Peas 1997
a
0
50
100
150
200
Position
-0.5
0.0
0.5
1.0
1.5
Yield and NDVI, normalized
W. Rye 2000
b
Common model for all years:
Yii = 0.77Yii-1 - 0.09NDVIi-1 + 0.17NDVInorth + 0.11NDVIsouth + ωi
Figure 5.Autoregressive prediction of grain yield for different crops and different years based on
NDVI.All predictions are based on the common model equation shown in b.


---

References
Bailly, F., Mueller, K., Nieder, R., and Schön, H.G. 1998. World Reference Base for Soil Resources. FAO,
World Soil Resources Reports 84, Rome 1998, German Translation, Technical University of
Braunschweig.
Jürschik, P., Giebel, A., and Wendroth, O. 1998. Verarbeiten von Ertragsdaten aus Mähdreschern. (Processing
of yield data obtained from combine harvesters) VDI-Berichte:215-221.
Li, M. and Yost, R.S. 2000. Management-oriented modeling: optimizing nitrogen management with artificial
intelligence. Agricultural Systems 65 1-27.
Morkoc, F., Biggar, J.W., Nielsen, D.R. and Rolston, D.E. 1985. Analysis of soil water content and
temperature using state-space approach. Soil Science Society of America Journal 49 798-803.
Nielsen, D.R., Wendroth, O. and Pierce, F.J. 1999. Emerging concepts for solving the enigma of precision
farming research. In: Robert, P.C., R.H. Rust, and W.E. Larson (Eds.), Proceedings of the 4th International
Conference on Precision Agriculture, ASA/CSSA/SSSA, Madison, WI, USA. p. 303-318.
Nielsen, D.R. and Wendroth, O. 2003. Spatial and temporal statistics - Sampling field, soils and their
vegetation. Catena, Reiskirchen, Germany.
Reuter, H.I., Wendroth, O., 2003. MOSAIC: Crop Yield Observation - Can landform stratification improve
our understanding of crop yield variability? In: Proceedings of the 4th European Conference on Precision
Agriculture, ed. J V Stafford, Wageningen Academic Publishers, The Netherlands.
Shumway, R.H. 1988. Applied statistical time series analysis. Prentice-Hall, Englewood Cliffs, New Jersey.
Stafford, J.V. 1999. An investigation into the within-field spatial variability of grain yield quality. In: Stafford,
J.V. (Ed.), Precision Agriculture, Proceedings of the 2nd European. Conference on Precision Agriculture,
Sheffield Academic Press, Sheffield, UK, pp. 353-361.
Steven, M.D., and Jaggard, K.W. 1995. Advances in crop monitoring by remote sensing. In: F.M. Danson and
S.E. Plummer (eds.), Advances in environmental remote sensing. Wiley, New York, USA, pp. 143-156.
Wendroth, O., Reuter, H.I., and Kersebaum, K.C., 2003. Predicting yield of barley across a landscape: a state-
space modelling approach. Journal of Hydrology 272 250-263.
Precision Agriculture
729
