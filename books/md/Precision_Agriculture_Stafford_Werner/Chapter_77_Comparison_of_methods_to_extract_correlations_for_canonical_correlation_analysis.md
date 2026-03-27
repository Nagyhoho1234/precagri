# Comparison of methods to extract correlations for canonical correlation analysis of cotton yields

*Source: Precision Agriculture (Stafford & Werner), pages 476-481*

Comparison of methods to extract correlations for canonical
correlation analysis of cotton yields
S.J. Officer1, R.J. Lascano2, J. Booker2 and S. Maas3
1Crop and Food Research, P.O. Box 4704, Christchurch, New Zealand
2Texas A&M University, 3810 4th Street, Lubbock, TX 79415, USA
3Texas Tech University, 3810 4th Street, Lubbock, TX 79415, USA
OfficerS@crop.cri.nz
Abstract
Efficient methods of identifying factors that generate yield patterns are important to the creation
of land management zones for precision agriculture (PA). Nugget variability was filtered from a
PA data set using kriging of the variables, codispersion coefficients and filtered structural
correlations. Filtering the nugget variability increased correlations between the variables, compared
to correlations derived from the raw data. The use of the raw and the filtered correlations in
canonical correlation analysis (CCA) found similar outputs. A suppressor variable was created by
CCA to describe a nonlinear relationship between two years of yield, and deep and shallow
electrical conductivity (EC). The relationship was interpreted in terms of soil type.
Keywords: correlation, electrical conductivity, factorial kriging, cotton lint yield.
Introduction
The development of efficient methods to identify the main factors generating the yield patterns is
an important step in the creation of land management zones for PA. Methods based on product-
moment correlations are often used, which describe the relationship between two variables over all
the spatial scales of the area examined. However, large variability at short distances may obscure
a meaningful relationship that exists over longer distances. The data-intensive and spatially
referenced nature of PA data sets allows the spatial dependence of the correlations to be derived
and the short-range (nugget) variability to be filtered out. Factorial kriging analysis has been used
to filter out short-range variability and identify longer scale relationships in a number of soil
science studies (Goovaerts and Webster, 1994; Doberman et al., 1995; Castrignano et al., 2000).
The technique may be useful to improve the relatively poor correlation relationships often obtained
between yield and other landscape factors at the whole field scale (Sudduth et al., 1996). A problem
with factorial kriging is that the method requires fitting nested models to a large set of variograms
and covarigrams according to complex rules. Empirical approximations that can filter out short-
range variability may be valuable to PA researchers. Kriging each variable to a relatively short
distance may achieve this. A second method is also developed in this study.
When sets of correlations have been derived, a multivariate analysis, such as canonical correlation
analysis, may be useful to summarize the information and provide further insight. Canonical
correlation analysis is a dimensionality reduction technique that is used to identify and measure
the association between two sets of attributes (Khattree and Naik, 2000). The technique may be
useful in PA to relate a set of variables describing yield patterns to a set of variables that describe
the soil conditions. In this study, the relationship between two years of cotton lint yield, deep and
shallow EC data was examined, using various methods to filter out short-range variability and CCA
to describe the relationship.
Precision Agriculture
475


---

Materials and methods
Deep (0-900 mm) and shallow (0-300 mm) in-situ EC values (Veris® technologies Model 3100
coulter-based sensor, Geoprobe® systems, Kansas) were collected from one pivot circle (400 m
radius), under cotton (Gossypium hirsutum L.) in west Texas (34o 2’ 50” N, 102o 2’ 25” W). Soil
EC is a measure of the conductivity of soil between one set of coulters transmitting a current, and
a second set. Soil clay and water content were expected to be the main influences on the spatial
EC patterns (Sudduth et al., 1999; Johnson et al., 2001). Cotton lint yield values were collected by
a yield monitor on a cotton stripper in 2000 and 2001. Data were combined using nearest neighbor
matching, with a maximum distance of 5 m (Table 1).
Product-moment correlations were found between the raw data values (Corr procedure in SAS,
SAS Institute, 2000). The EC and yield distributions were standardized to a Gaussian distribution
(mean 0, variance 1, frequency inversion method, ISATIS, Geovariances, France). Standardized
values of EC and yield were block kriged to a 20-m grid, using omni-directional variograms and
a combination of nugget and spherical models (Figure 1). The variance of the standardized error
between the true and estimated values ranged from 0.7 to 1.07 (robust when between -2.5 and 2.5)
(Bleines et al., 2001). Product-moment correlations were generated from the kriged values of each
grid node. Cross-variograms were calculated and a positive definite nugget model plus three nested
spherical models (ranges: 131-m, 232.37-m, 350.06-m) was fitted to the variograms and
crossvariograms. A codispersion coefficient, ρxy(h), where h is the separation distance, or lag, was
obtained from the sum of the b values (Equation 1).
(1)
where bm was the contribution of each function to the total semivariance for two variables x and y
at the appropriate range (m) (Goovaerts, 1997). A modified structural correlation, termed a Filtered
Structural Correlation (FSC) was derived from the codispersion coefficient approach (Equation 2),
(2)
where γx and γy are the semivariances of two variables x and y at lag (h), γxy is the cross-
semivariance at that lag, r is a common lag that includes all ranges, and n is the semivariance at
476
Precision Agriculture
Table 1. Descriptive statistics for deep and shallow EC values and cotton lint yields from Circle
26, Hale County, west Texas (number of points=5222).
Shallow EC (mS m-1) Deep EC (mS m-1)
2000 yield (kg ha-1) 2001 yield (kg ha-1)
Mean
4.74
13.47
1029.9
1214.5
Std dev
2.72
5.51
373.6
308.7
Skewness 2.59
0.79
-0.09
-0.85
Min 
1.49
3.28
120.5
94.9
Max
25.76
44.60
2125.4
2233.2
)
()
(
06
.
350
37
.
232
131
06
.
350
37
.
232
131
06
.
350
37
.
232
131
_
m
y
m
y
m
y
m
x
m
x
m
x
m
xy
m
xy
m
xy
removed
nugget
xy
b
b
b
b
b
b
b
b
b
+
+
+
+
+
+
=
ρ
 
 
)
(
)
(
))(
(
)
(
(
)
(
)
(
.
.
n
r
n
r
n
r
y
y
x
x
xy
xy
c
s
f
xy
γ
γ
γ
γ
γ
γ
ρ
−
−
−
=
  


---

zero distance (nugget variance). For a consistent comparison, the nugget semivariance was obtained
from the block kriging models and r was the longest range used in the modeling for the
codispersion coefficient. The FSC requires a modeled estimate of the nugget but otherwise avoids
the complex model fitting process required for the codispersion coefficient. The FSC can only be
an approximation because positive definiteness is not obtained.
Canonical correlation analysis was applied to all three sets of correlations, to characterize the
relationship between yield and the soil EC pattern (Cancorr procedure in SAS, SAS Institute,
2000). The analysis maximizes the correlation between two canonical variates that are each
constructed from a linear recombination of the two sets of attributes, in this case yield in 2000 and
2001 and deep and shallow EC. The structure of each variate was expressed in terms of the relative
contribution (standardized canonical coefficients) of each attribute to the variates. The correlations
between a canonical variate and the contributing attributes were also considered, to aid in the
interpretation of the structure of the variates (Khattree and Naik, 2000).
Results and discussion
All correlations between yield and EC were positive but the correlations where nugget variability
was filtered out were higher than the correlations derived from the raw data (Table 2). In particular,
the correlations between the two years of yield, and EC and yield, improved considerably. The
patterns of filtered correlations were all similar, indicating that the methods were comparable.
Canonical correlation analysis was applied to all four sets of correlations. All the CCA’s formed
one pair of canonical variates that had a relatively large and significant canonical correlation (Table
3). The canonical correlations were larger for the sets of filtered correlations. A second significant
Precision Agriculture
477
Figure 1.Standardized and blocked kriged (20-m grid) values of deep and shallow EC,and cotton
lint yield in 2000 and 2001.


---

pair formed in three cases but the canonical correlation was small so the second pair was discarded
as not contributing useful information and only the first pair was examined. For all CCA’s, both
cotton years contributed to the first yield variate, and both years were highly correlated to that
variate. The contribution of deep EC to the EC variate was always relatively large and positive,
reflecting positive correlations between yield and deep EC in both years. Shallow EC did not follow
this trend, even though deep and shallow EC were highly correlated. The correlation between
shallow EC and the two years of yield was positive, so that similar contributions from both deep
and shallow EC to the variate were predicted. Instead, the contribution of shallow EC to the
descriptor variate was large and negative, although the final correlation between shallow EC and
the descriptor variate was positive. The results indicated that a contrast had been formed between
the two measures of EC to describe the yield pattern. Shallow EC acted as a suppresser variable
to model a non-linear relationship between deep and shallow EC and yield.
The interpretation of all the CCA’s was that yields were relatively low where both deep and shallow
EC values were relatively low (Figure 1). Such areas appeared to be eroded areas of the Brownfield
fine sand (Loamy, mixed, thermic Arenic Aridic Paleustalfs). Yields were only moderate where both
deep and shallow EC values were relatively high, coinciding with a change to a Springer Loamy
Fine Sand (Coarse-loamy mixed thermic Udic Paleustalfs) in a depression. Increased water content
at the time of EC measurement in this area may have resulted in the relatively high EC values.
Cotton yields did not correspondingly increase in this area, perhaps because the wetter soils
478
Precision Agriculture
Table 2. Comparison of correlations between deep and shallow EC and lint yield in 2000 and
2001 derived by four different methods: (1) correlations between raw data values (2)
correlations after block kriging of each attribute (3) correlations derived from codispersion
coefficients, (4) filtered structural correlations. All correlations in (1) and (2) were highly
significant (p>0.0001), no significance available for (3) and (4).
Shallow EC
Deep EC
2000 yield 
2001 yield
(1) Correlations between raw data values (n = 5222)
Shallow EC
1.00
0.81
0.10
0.08
Deep EC
.
1.00
0.24
0.25
2000 Yield
.
.
1.00
0.27
2001 Yield
.
.
.
1.00
(2) Correlations between kriged variables (n = 1161)
Shallow EC
1.00
0.87
0.21
0.34
Deep EC
.
1.00
0.35
0.47
2000 Yield
.
.
1.00
0.54
2001 Yield
.
.
.
1.00
(3) Correlations derived from codispersion coefficients
Shallow EC
1.00
0.89
0.27
0.37
Deep EC
.
1.00
0.43
0.51
2000 Yield
.
.
1.00
0.55
2001 Yield
.
.
.
1.00
(4) Correlations derived from filtered structural correlations
Shallow EC
1.00
0.87
0.21
0.35
Deep EC
.
1.00
0.34
0.47
2000 Yield
.
.
1.00
0.46
2001 Yield
.
.
.
1.00


---

encouraged rank growth. Instead, yields were relatively high in areas where deep EC values were
relatively high, but the shallow EC values were in the medium range. Such areas corresponded to
the Amarillo Fine Sandy Loam (fine-loamy, mixed, thermic Aridic Paleustalfs) and the areas of the
Brownfield fine sand that were not eroded.
Shallow EC integrates the conductivity values of the top 300 mm of the profile, while deep EC
integrates the conductivity values down to about 900 mm (Sudduth et al., 1999). The contrast
between deep and shallow EC generated by CCA effectively contrasted the Ap horizon with the
clay content of the deeper profile. Higher yields were associated with soils where deep EC values
were relatively high, and shallow EC values were relatively low, indicating that a clay enriched layer
was present between 300 mm and 1 m. Water storage in clay-enriched subhorizons, may assist
growth under relatively dry conditions in these soil types. The effects of clayey underlying horizons
have previously been related to yield patterns (Karlen et al., 1990; Timlin et al., 1998; Kitchen et
al., 1999). Therefore, yields did not linearly increase as deep and shallow EC increased within the
field. Instead three distinct areas were present that were related to soil type; where deep and shallow
EC values were both relatively low and yields were low, where EC values were high but yields were
only moderate, and where deep EC was relatively high and the shallow EC values were in the
medium range and yields were relatively high.
Conclusions
Filtering nugget variability increased correlations in a PA data set, indicating that short-range
variability had obscured the longer-range correlations that existed. The three filtering methods
increased correlation to a similar extent, indicating that the methods were comparable, although
the calculation of FSC’s was the most rapid method. The use of the raw and the filtered correlations
Precision Agriculture
479
Table 3. Canonical correlation analysis of cotton yields in terms of deep and shallow EC using
four different methods: (1) raw data values (2) values after block kriging of each attribute (3)
correlations derived from codispersion coefficients, (4) filtered structural correlations. Results
show the canonical correlations,the standardized canonical coefficients (s.c.c) of the first variate
pair,and the correlation (R) between each first canonical variate and the contributing attributes.
(1) Raw data
(2) Block kriging
(3) Codispersion 
(4) FSC
Canonical correlations
First pair
0.40***
0.52***
0.59***
0.51***
Second pair
0.0005
0.08***
0.10***
0.09***
S.C.C.
R
S.C.C
R
S.C.C.
R
S.C.C.
R
First yield variate structure and correlations.
Yield 2000
0.57
0.76
0.36
0.77
0.48
0.84
0.38
0.73
Yield 2001
0.68
0.84
0.76
0.95
0.66
0.92
0.77
0.94
First EC variate structure and correlations.
Shallow EC
-1.07
0.27
-0.70
0.64
-0.89
0.63
-0.62
0.68
Deep EC
1.65
0.78
1.55
0.94
1.70
0.91
1.49
0.95
*, **, *** significance at the 0.05, 0.01 and 0.001 probability levels, respectively.


---

in CCA found similar outputs and interpretation indicating that, although the variability of the raw
data was high and the correlations lower, the use of the raw data was sufficient to identify the
relationship between yield and EC. Quantification of the relationship will require filtering of the
data. A suppressor variable was created by CCA from shallow EC to describe a nonlinear
relationship between yield and EC that had a strong relationship to the soil types. The
recombination of deep and shallow EC information by CCA was therefore a more effective
descriptor of the yield patterns than linear correlation alone.
Acknowledgements
The authors thank J. Brightbill for the data used in this study.
References
Bleines, C., J. Deraisme, F. Geffroy, N. Jeannée, S. Perseval, F. Rambert, D. Renard, and Y. Touffait. 2001.
ISATIS software manual, 3rd edition. Geovariances and Ecole Des Mines de Paris, France.
Castrignano, A., L. Giugliarini, P. Risaliti, N. Martinelli. 2000. Study of spatial relationships among some soil
physico-chemical properties of a field in central Italy using multivariate geostatistics. Geoderma 97 39-
60.
Dobermann, A., P. Goovaerts, T. George. 1995. Sources of soil variation in an acid Ultisol of the Philippines.
Geoderma 68 173-191.
Goovaerts, P. 1997. Geostatistics for natural resources evaluation. Oxford University Press. New York.
Goovaerts, P., and R. Webster. 1994. Scale-dependent correlation between topsoil copper and cobalt
concentrations in Scotland. European Journal of Soil Science 45 79-95.
Johnson, C.K., J.W. Doran, H.R. Duke, B.J. Wienhold, K.M. Eskridge, and J.F. Shanahan. 2001. Field-scale
electrical conductivity mapping for delineating soil condition. Soil Science Society of America Journal
65 1829-1837.
Karlen, D.L., E.J. Sadler, and W.J. Busscher. 1990. Crop yield variation associated with Coastal Plain soil map
units. Soil Science Society of America Journal 54 859-865.
Khattree, R., and D.N. Naik. 2000. Multivariate data reduction and discrimination with SAS software. SAS
Institute Inc. Cary, NC.
Kitchen, N.R., K.A. Sudduth, and S.T. Drummond. 1999. Soil electrical conductivity as a crop productivity
measure for claypan soils. Journal of Production Agriculture 12 607-617.
SAS Institute. 2000. SAS User’s Guide. Statistical Analysis System Institute, Inc., Cary, NC.
Sudduth, K.A., S.T. Drummond, S.J. Birrell, N.R. Kitchen. 1996. Analysis of spatial factors influencing crop
yield. In: Proceedings Third International Conference on Precision Agriculture, edited by P.C. Robert, R.H.
Rust and W.E. Larson, ASA, CSSA, SSSA, Madison, WI, USA, pp 129-140.
Sudduth, K.A., N.R. Kitchen, and S.T. Drummond. 1999. Soil conductivity sensing on claypan soils:
Comparison of electromagnetic induction and direct methods. In: Proceedings 4th International
Conference on Precision Agriculture, edited by P.C. Robert, R.H. Rust and W.E. Larson, ASA, CSSA,
SSSA, Madison, WI, USA, pp. 979-990.
Timlin, D.J., Ya. Pachepsky, V.A. Snyder, and R. B. Bryant. 1998. Spatial and temporal variability of corn grain
yield on a hillslope. Soil Science Society of America Journal 62 764-773.
480
Precision Agriculture
