# Spatial dependence of soil samples and precision farming applications

*Source: Precision Agriculture (Stafford & Werner), pages 224-229*

Spatial dependence of soil samples and precision farming
applications
W. Gangloff1, R. Reich2, D. Westfall1 and R. Khosla1
1Department of Soil and Crop Sciences, Colorado State University, Fort Collins, CO 80523, USA
2Department of Forest Sciences, Colorado State University, Fort Collins, CO 80523, USA
billyg@agsci.colostate.edu
Abstract
Variable rate application maps are often based on a grid sampling approach. The main problems
associated with typical grid sampling are primarily due to the large separation distances between
sample locations. The objective of this study was to illustrate and quantify problems associated with
a grid sampling approach. Two fields were sampled on a 76 x 76 m coarse grid (CG), and a portion
of each field was sampled on a 15 x 15 m fine grid (FG). Kriging models for the CG data
performed poorly based on the G statistics. Based on evaluation of cumulative correlograms,
separation distance among samples is too large.
Keywords: spatial dependence, spatial, interpolation
Introduction
Maps for variable rate applications of agricultural inputs are often based on a grid sampling
approach. The limitations of this approach have been addressed in past research (Gotway et al,
1996; Hammond, 1992; Franzen & Peck, 1994). The main problems associated with this approach
are primarily due to the large distances between sample locations. This can result in data that are
spatially independent which precludes the proper application of interpolation techniques such as
kriging. Hence, this approach might produce spatial models and maps of questionable accuracy.
Materials and methods
We sampled two agricultural fields in 1997 and 1998. Field one was 71 ha and field two was 52
ha. Field one was sampled in 1997 and 1998, while field two was sampled only in 1997 (i.e. three
site years of data; two fields).
Each field was sampled using a standard coarse grid (CG) technique and the size of each grid cell
was 76 x 76 m (i.e. 0.58 ha) (Fleming et al, 2000). Sample locations were randomly located within
each cell and recorded with a differential global positioning system (DGPS). Soil samples were
collected from the 0 to 0.2 m surface zone and analyzed for phosphorus (P), potassium (K), organic
matter (OM), pH, nitrate-N (NO3-N), ammonium-N (NH4-N), and Zinc (Zn) using standard soil
testing procedures.
A 4.65 ha portion (i.e. 152 x 304 m) of each field was also sampled using a fine grid (FG) cell size
of 0.023 ha (i.e. 15 x 15 m). Sample locations were randomly located within each cell, recorded
with a DGPS, and soil samples were collected and analyzed as described above.
We used the Moran’s I statistic (I) to test for spatial autocorrelation among soil samples in the CG
data sets for each measured parameter (Moran, 1948). The Moran’s I statistic is analogous to a
weighted correlation coefficient between possible pairs of n observations (Czapleswski et al, 1994).
Moran’s I is a dimensionless statistic that usually ranges from -1 to 1. Larger absolute values of
Moran’s I indicate a strong autocorrelation (i.e. positive or negative), while a value of zero indicates
complete spatial independence among samples.
Precision Agriculture
223


---

The point autocorrelation coefficient (Ii) was also determined for each soil property at each sample
location. This statistic can be used to identify outliers, extreme data or local anomalies (Reich et
al, 1994). The point autocorrelation coefficient is calculated by decomposing the Moran’s I statistic
to obtain the relative contribution of each sample point to the overall Moran’s I statistic. Areas with
large (positive or negative) point autocorrelation statistics surrounded by areas with small
statistics indicate a local anomaly, or a possible outlier.
Data collected from the CG were used to compute empirical variograms. Variogram functions
describe how spatial continuity or spatial interdependence among soil samples changes as a
function of separation distance and direction. Gaussian, exponential, and spherical variogram
models were fitted to the empirical variograms using the Spatial Library developed by Reich &
Davis, (1998) in S-Plus. The optimum model was selected as the model that minimized the Akaike’s
Information Criteria (AIC) The selected models were used with soils data to predict values by
kriging. Cross-validation was used to determine the effectiveness of the models in terms of the
‘goodness-of-prediction’statistic (G) (Agterberg, 1984; Guisan & Zimmermann, 2000; Schloeder
et al, 2001). The G-statistic is a measure of how effective a prediction might be relative to that
which could have been derived by the sample mean (Agterberg, 1984).
Correlograms were constructed with the data from the FG. A total of 18 lag intervals were used
to construct the correlograms and the maximum separation distance used in the construction of
correlograms was 162 m.
Cumulative correlograms were computed with data from the FG. The cumulative correlogram
provides an objective measure of the spatial scale-of-pattern under investigation. As before total
of 18 lag intervals were used with a maximum distance was 162 m. This technique is similar to
Greig-Smith’s (1952) method of pattern analysis based on the use of contiguous quadrats for
measuring aggregation.
Results and discussion
The median separation distance among soil sample locations for the three fields ranged from 70
to 75 m which corresponded well with the grid size of the CG (i.e. 76 x 76 m). Minimum separation
distances ranged from 19 to 32 m and the maxima ranged from 78 to 86 m.
All properties measured for all fields on the CG, except P for field 2, showed significant spatial
autocorrelation based on Moran’s I statistic. These results suggest the data sets can be modeled
spatially.
Gaussian variogram models minimized the AIC for the soil parameters used and results are
summarized in Table 1. The range value for most models was less than 75 m. These results suggest
spatial dependence at small scales is not being captured since median sample separation distances
are greater than 70 m. In contrast to results from Moran’s I analysis, these results suggest that
interpolation using the CG data would not accurately reflect the spatial variation of the soil
properties because of the large separation distances among sample locations.
The G-statistic values for the spatial models ranged from -0.03 to 0.50 and were generally small.
Properties with small G-statistics suggest the spatial dependence is not being captured or
described with the CG sampling approach. Again, this seems counter-intuitive given the results of
spatial autocorrelation analysis with the Moran’s I statistic.
A partial explanation for the poor results may be gleaned by examining the point autocorrelation
statistics (Ii). Distribution of Ii across field 2, for P appeared relatively small and randomly
distributed. Results from Moran’s I analysis confirm this (i.e. p-value = 0.35; no significant
autocorrelation) (Figure 1). However, distributions of Ii across field 1 for P do not appear random
and it appears that the west edge of the field is contributing largely to the overall I statistic (Figure
2). Larger values of Ii are desirable for spatial models, but areas with large (positive or negative)
224
Precision Agriculture


---

Precision Agriculture
225
Table 1. Summary of variogram model parameters. Gaussian model used for all variables.
Field
Year
Variable
Nugget
Sill1
Range
standard error
m
1
1997
P
36
205
210
14.3
1
1997
K
0
1445
10
38.0
1
1997
OM
0
0
16
0.2
1
1997
pH
0
0
60
0.2
1
1997
NO3-N
0
14
116
3.8
1
1997
NH4-N
0
2
79
1.4
1
1997
Zn
0
1
92
1.0
2
1997
P
0
23
94
4.8
2
1997
K
26
1336
101
36.5
2
1997
OM
0
0
50
0.1
2
1997
pH
0
0
102
0.1
2
1997
NO3-N
1
16
116
4.0
2
1997
NH4-N
0
1
21
0.8
2
1997
Zn
0
0
77
0.4
1
1998
P
0
42
0
6.5
1
1998
K
0
2149
17
46.4
1
1998
OM
0
0
15
0.2
1
1998
pH
0
0
15
0.2
1
1998
NO3-N
0
61
17
7.8
1
1998
NH4-N
0
2
15
1.2
1
1998
Zn
0
1
47
0.9
1All sill values were greater than 0, however, sill values <0.1 were designated as 0 for rounding
purposes.
4464400
4464600
4464800
4465000
4465200
4465400
4465600
581800 582000 582200 582400 582600 582800 583000
UTM coordinates (easting)
UTM coordinates (northing)
Overall Moran's I = 0.084446
p-value = <0.001 
Figure 1.Spatial distribution of point autocorrelation statistic (Ii) for P.Magnitude of partial value
is indicated by area of circle. Negative values are open circles. Field 2, 1997.


---

Ii surrounded by areas with small Ii indicate a local anomaly, or a possible outlier. Similar spatial
anomalies were also apparent for the variables pH, NH4-N, and Zn.
Correlograms were constructed for all properties used in this analysis but only the results from
NH4-N are displayed in Figure 3. Correlogram results are difficult to summarize, and in this study
values for Moran’s I, which were used to construct correlograms, fluctuated from positive to
negative without any succinctly descriptive trends. Because of this lack of compactness the
remaining properties are not displayed although similar fluctuating Moran’s I values were the norm
with most of the properties in this study.
An alternative tool to the correlogram is the cumulative correlogram. Cumulative correlograms
were computed for all properties used in this study, however, only NH4-N and OM results are
displayed in figures 4 and 5. One of the most important features of the cumulative correlogram is
the maximum I value (Imax). The Imax value for almost all variables on all fields occurs at a lag
distance of 20-30 m (i.e. hmax). This indicates that the maximum spatial autocorrelation among
samples occurs at separation distances in this range. The mean percent reduction in spatial
autocorrelation for h = 70 m (i.e. median separation distance for the three fields) was 58% (median
= 64%). When h = 100 m (i.e. the standard, commercial grid design), the mean percent reduction
226
Precision Agriculture
4461200
4461400
4461600
4461800
4462000
4462200
589000
589200
589400
589600
589800
590000
UTM coordinates (easting)
UTM coordinates (northing)
Overall Moran's I = -0.000427
p-value = 0.353 
Figure 2.Spatial distribution of point autocorrelation statistic (Ii) for P.Magnitude of partial value
is indicated by area of circle. Negative values are open circles. Field 1, 1997.
-0.10
-0.05
0.00
0.05
0.10
0.15
0.20
0.25
0
25
50
75
100
125
150
175
Separation distance (m)
rho(I )
Figure 3. Standard correlogram for NH4-N, Field 1, 1998.Triangles indicate bins with significant
spatial autocorrelation (i.e. p-value <0.05).


---

in spatial autocorrelation is 73% (median = 76%). In practical terms, these results suggest standard
sampling procedures used to develop variable rate application maps are not adequate to determine
the spatial dependence necessary to properly model soil properties.
Summary and conclusions
Soil samples from the CG had significant spatial autocorrelation for all variables, except P, based
on the Moran’s I statistic. However, based on G-statistics, the variogram models did not perform
well. At least two factors are contributing to this poor performance. First, based on evaluation of
the partial Moran’s I statistic (Ii), it appears some sample locations might be anomalous and these
influence the overall value of the Moran’s I statistic.
Precision Agriculture
227
-0.1
0
0.1
0.2
0.3
0.4
0.5
0.6
0
25
50
75
100
125
150
175
h  (m)
rho(I )
Figure 4. Cumulative correlogram for NH4-N. Dashed line indicates 95% confidence interval.
Solid horizontal line is the expected rho(I) under the null hypothesis of complete spatial
randomness. Field 1, 1998.
-0.1
0.1
0.3
0.5
0.7
0.9
1.1
0
25
50
75
100
125
150
175
h  (m)
rho(I )
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
Figure 5. Cumulative correlogram for OM. Dashed line indicates 95% confidence interval. Solid
horizontal line is the expected rho(I) under the null hypothesis of complete spatial randomness.
Field 1, 1998.


---

A second factor contributing to poor performance is that separation distance among samples is too
large to capture small-scale variation. Based on results from FG analysis with cumulative
correlograms, maximum scale of dependence is 20 to 30 m. However, the CG data had median
separation distances of 70 to 75 m. Range distance on the variogram, relative to minimum median
separation distance for samples, is another indicator of the spatial dependence or of a data set.
Ranges for the data were 0 to 210 m and the majority had ranges less than 100 m. These results
suggest spatial modeling of the properties of interest is precluded due to a lack of necessary spatial
dependence among samples.
Standard correlograms were not effective for elucidating scales of autocorrelation (i.e. scales-of-
pattern). The correlation statistic, ρ(I), fluctuated from negative to positive values without any
discernible pattern and was not a useful tool. Cumulative correlograms were effective for
elucidating the scales-of-pattern and were easily interpreted. Unlike the correlogram and the
variogram, which describe correlation or variation at specific lag intervals (e.g. 0-10 m, 10-20 m),
cumulative correlograms summarize autocorrelation within increasingly larger areas of association
(e.g. <10 m, <20 m, <30 m). This method lends itself well to the analysis of soil patterns.
In most situations sampling soils on 100 x 100 m grids will result in independent data. These data
sets can be ‘modeled’ with most spatial software, but results will be questionable and will not
identify the variability that occurs in fields. When data exist or when time and money allow, the
cumulative correlogram is a valuable tool for describing soil patterns. It will also be desirable to
investigate alternative sampling designs for developing application maps.
References
Agterberg, F.P. 1984. Trend surface analysis. In: G.L. Gaile and C.J. Willmott (eds.) Spatial statistics and
models. Reidel, Dordrecht, The Netherlands.
Czaplewski, R.L., R.M. Reich, and W.A. Bechtold. 1994. Spatial autocorrelation in growth of undisturbed
natural pine stands across Georgia. Forest Science 40 314-328.
Fleming, K.L., D.G. Westfall, D.M. Wiens, and M.C. Brodahl. 2000. Evaluating farmer defined management
zone maps for variable rate fertilizer application. Precision Agriculture. 2 201-205.
Franzen, D.W., and T.R. Peck. 1994. Sampling for site specific management. In: P.C. Robert, R.H. Rust and
W.E. Larson (eds.) Proceedings of the 2nd international conference on site-specific management for
agricultural systems. ASA/CSSA/SSSA, Madison, WI, USA. pp. 535-551.
Gotway, C.A., R.B. Ferguson, and G.W. Hergert. 1996. The effects of mapping scale on variable rate fertilizer
recommendations for corn. In: P.C. Robert, R.H. Rust and W.E. Larson (eds.) Proceedings of the 3rd
international conference on site-specific management for agricultural systems. ASA/CSSA/SSSA,
Madison, WI, USA. pp. 321-330.
Greig-Smith, P. 1952. The use of random and contiguous quadrats in the study of the structure of plant
communities. Annals of Botany 16 293-316.
Guisan, A., and N.E. Zimmermann. 2000. Predictive habitat distribution models in ecology. Ecological
Modeling 135147-186.
Hammond, M.W. 1992. Cost analysis of variable fertility management of phosphorus and potassium for potato
production in central Washington. In: P.C. Robert, R.H. Rust and W.E. Larson (eds.) Soil specific crop
management. ASA/CSSA/SSSA, Madison, WI, USA. pp. 213-228.
Moran, P.A.P. 1948. The interpretation of statistical maps. Journal of the Royal Statistical Society 10 243-251.
Reich, R.M., and R.A. Davis. 1998. On-line spatial library for the S-PLUS statistical software package. Colo.
State. Univ., Fort Collins, CO, USA.
Reich, R.M., R.L. Czaplewski, and W.A. Bechtold. 1994. Spatial cross-correlation of undisturbed, natural
shortleaf pine stands in northern Georgia. Environmental and Ecological Statistics 1 201-217.
Schloeder, C.A., N.E. Zimmerman, and M.J. Jacobs. 2001. Comparison of methods for interpolating soil
properties using limited data. Soil Science Society of America Journal 65 470-479.
228
Precision Agriculture
