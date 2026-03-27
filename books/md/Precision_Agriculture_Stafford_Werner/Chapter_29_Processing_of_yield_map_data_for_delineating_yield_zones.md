# Processing of yield map data for delineating yield zones

*Source: Precision Agriculture (Stafford & Werner), pages 178-187*

Processing of yield map data for delineating yield zones
A. Dobermann, J.L. Ping, G.C. Simbahan and V.I. Adamchuk
University of Nebraska-Lincoln, Lincoln, NE 68583-0915, USA
adobermann2@unl.edu
Abstract
Yield maps reflect systematic and random sources of yield variation as well as numerous errors
caused by the harvest and mapping procedures used. A general framework for processing of multi-
year yield map data was developed to map spatially contiguous yield classes. Steps include raw data
screening, standardization, interpolation, classification, and post-classification spatial filtering. The
techniques developed allow more objective mapping of yield goal zones, which are an important
data layer in algorithms for prescribing variable rates of production inputs.
Keywords: yield data screening, yield mapping, spatial classification
Introduction
Yield mapping using combine-mounted yield monitors has become one of the most widely used
precision farming technologies. However, as more yield monitors are used and multiple-year yield
data are accumulated, there is increasing concern about how to process and interpret these data for
site-specific crop management (SSCM).
Yield monitor data contain systematic and random sources of measured yield variation, including
(i) more stable yield variability related to climate and soil-landscape features, (ii) variable
management-induced yield variability, and (iii) measurement errors associated with the yield
mapping process itself. Therefore, although a single-year yield map is useful for posterior
interpretation of possible causes of yield variation, it is of limited value for strategic site-specific
management decisions over medium to long-term periods. With multiple years of geo-referenced
yield data, repeating yield patterns and their natural causes can be separated from management-
or measurement-induced random yield variation in each year.
Variable-rate prescriptions of production inputs for SSCM are often based on algorithms that
include an estimate of the expected yield and the associated crop demand for nutrients and water.
However, no generally accepted procedures have been developed for creating yield goal maps for
SSCM. Setting a realistic yield goal must take into account the climatic-genetic site yield potential
as well as the past yield performance measured in the form of yield maps for a period of several
years, which reflects limitations due to water and nutrient supply.
The objective of this paper is to summarize recent research on developing procedures for
processing of yield map data, including raw data screening and interpolation of annual yield maps
as well as spatial classification of multi-year sequences of yield maps into classes of different yield
performance (Figure 1). Particular emphasis is given to an evaluation of methods for creating maps
of yield classes, which are likely to represent zones with different yield expectation within a field.
Screening and interpolation of yield data
Yield monitors are sensitive to changes in yield, but a time delay exists and the grain flow through
a combine resembles a diffusive process, which requires deconvolution (Arslan and Colvin, 2002a).
Deconvolution is typically done by applying combine-specific fixed lag times (as in most
commercial yield mapping software), although more complex models are likely to provide better
results (Whelan and McBratney, 2002).
Precision Agriculture
177


---

Following this, data must be screened to eliminate various types of common errors. Both errors
associated with the harvest process and those caused by random seasonal events should be filtered
out if the objective is to perform a multi-year analysis of yield patterns. We developed a data
cleaning algorithm and software, which screens for and deletes six types of erroneous values: (1)
header status up, (2) short segments and start/end pass delays for both headlands and stop-and-go
segments within the field (here: 8 s), (3) co-located yield records caused by GPS drift or
overlapping passes, (4) frequency distribution outliers of distance traveled, grain flow, and grain
moisture, (5) user-defined minimum and maximum yields, and (6) small patches or narrow strips
with extremely low or high yields.
Steps (1) to (4) remove errors associated with georeferencing, yield monitor operation, combine
movement, cutting width, grain flow and moisture sensing (Arslan and Colvin, 2002b; Blackmore
and Moore, 1999). In step (5), the user must provide an estimate of the expected yield range,
particularly the upper yield limit, which cannot exceed the known climatic-genetic site yield
potential. The latter can be simulated using validated crop simulation models. Step (6) removes
yield variability that often occurs in small patches or strips due to specific events such as planter
skips, poor crop establishment, non-uniform fertilizer application, herbicide damage, lodging, or
pest damage. A local neighborhood test is performed for each location following the movement of
the combine through the field. Using inverse distance interpolation, yield is estimated for a location
from all values within a moving window that includes the three preceding and three succeeding
yield records in the same swath as well as yield records within two times the swath width in
perpendicular direction of the combine movement. The 99% confidence interval of the estimate
is obtained. If the measured yield for the same location is outside this interval the data point is
discarded.
Figure 2 shows an example of how the cleaning algorithm improved the frequency distribution of
soybean yield data. The original yield monitor data in this study were of good quality, but the
frequency distribution was negatively skewed, including many zero values, but also some extreme
yields, which exceeded the known biological yield limit of about 7 t ha-1. The cleaning algorithm
removed 17% of the original yield monitor data and improved the frequency distribution of yield
to near-normal. As shown in the map (Figure 2), data removal mainly occurred near headlands, but
also around other stop-and-go segments within the field as well as locations dispersed throughout
178
Precision Agriculture
Yield monitor raw data
Deconvolution
Data screening
Processed raw data
Standardization
Interpolation
Classification
Yield maps: year 1, 2, …x
Maps of mean yield, SD, CV
Map of yield classes
Spatial filtering 
Revised map of yield classes
Interpretation
Map of yield goal zones
 
Figure 1. Proposed flowchart for post-processing of yield monitor data.


---

the entire area. This included locations at which spikes or sudden drops in yield occurred due to
localized management problems or sudden shifts in combine speed.
To eliminate yield variation caused by different crops or cultivars, cleaned data must then be
standardized (Figure 1) by dividing each record by the average of the corresponding cultivar and/or
crop for a given field and year. The resulting yields are the relative yield percentage (Blackmore,
2000) and indicate how the yield at each point differs relative to the mean of the field. Normalized
point yield data should be interpolated to a grid using techniques such as ordinary kriging (Minasny
et al., 2002). This results in relative yield maps for each site-year, which can be further
summarized by computing maps of the mean relative yield across all years measured, its standard
deviation (SD), and the coefficient of variation (CV) for each grid cell.
Due to the high spatial density of yield monitor data, differences between yield maps derived with
interpolation methods such as inverse distance or ordinary kriging tend to be small. However,
spatially dense secondary information such as multi-spectral remotely sensed images can
significantly improve the quality of interpolated yield maps. Figure 3 shows an example of this for
the same data shown in Figure 2.
Precision Agriculture
179
Frequency
Yield t/ha
0
1
2
3
4
5
6
7
0.00
0.04
0.08
0.12
Number of Data 26522
mean   3.38
std. dev.   1.03
coef. of var   0.30
maximum 19.12
upper quartile   3.94
median   3.55
lower quartile   3.16
minimum   0.00
 
 
 
Figure 2.Effect of applying a yield data screening algorithm on the frequency distribution of soybean
yield (t ha-1) mapped with a yield monitor in a 65-ha field at Mead,Nebraska.Top left:yield monitor
raw data.Top right: screened data. Bottom: map of data points deleted (x, y axes in m).


---

Both ordinary kriging (Figure 3) and inverse distance interpolation (not shown) produced similar
yield maps, with a root mean square error (RMSE) of 0.330 t ha-1 (RMSE was based on cross-
validation of predicted vs. hand-harvested yields at 24 locations). A multispectral IKONOS (Space
Imaging, Inc.) satellite image was obtained near physiological maturity of soybean. “Green”
Normalized Difference Vegetation Index (Gitelson et al., 1996) was highly correlated with hand-
harvest yields at 24 locations sampled (r = 0.67, P<0.001) and used as a secondary variable to map
soybean yield. Different procedures for utilizing secondary information in yield mapping were
evaluated. Simple kriging with local means, also known as regression kriging (Goovaerts, 1997),
produced the best results. The resulting yield map appeared “sharpened” and showed more detail
than the map produced with ordinary kriging. Utilizing the satellite image decreased the RMSE
to 0.267 t ha-1, which represents a 19% relative improvement over yield estimates obtained with
ordinary kriging. Regression kriging with the satellite image decreased yield map errors associated
with inaccurate geo-referencing and grain flow delay correction of the yield monitor output and
also allowed better prediction in areas where data had been removed by the screening algorithm
(Figure 2).
Spatial classification of yield variability
Interpretation and classification of multiple-year yield maps often involves empirical criteria for
deciding on how many yield classes should be formed. Blackmore (2000), for example, proposed
an empirical classification in which the sample mean and the CV were used to classify yield into
a few categories such as high-yielding and stable, low-yielding and stable, and unstable. Lark and
Stafford (1998) used fuzzy k-means clustering for pattern recognition in multiple-year yield maps.
Most classification methods have not been evaluated widely using statistical criteria that express
how well spatial and temporal yield variability are accounted for. We compared different
procedures for classifying multiple continuous yield maps into categories of different yield and its
variability among years. Because the results obtained were similar at two sites studied, only one
site is discussed below.
Yield monitor data were collected for five years in a center-pivot irrigated maize-soybean
production field (62.7 ha) near Clay Center, Nebraska. Raw data were adjusted using a grain flow
delay of 12 s, erroneous records were filtered out as described above, and normalized point yield
data were interpolated to a 4 m x 4 m grid using point kriging. This resulted in interpolated yield
180
Precision Agriculture
 
   
 
Figure 3. Maps of soybean yield (t ha-1) in a 65-ha field at Mead, Nebraska interpolated to 4 m x
4 m grid size. Left: ordinary kriging of screened yield monitor data. Right: simple kriging of local
means, utilizing yield monitor data in combination with a satellite image (4-m resolution) obtained
at physiological maturity.


---

maps for each year as well as maps of the 5-year mean relative yield, its SD, and the CV. Several
empirical as well as hierarchical (Ward’s method) and nonhierarchical (k-means, fuzzy k-means,
ISODATA) clustering techniques were evaluated. Cluster analysis was performed for combinations
of three different sets of input data and class numbers ranging from 3 to 8. Input data were either
mean relative yield (univariate classification), mean yield and its SD (bivariate classification), or
all individual years of yield maps (multivariate classification, Figure 4). To compare the
effectiveness of the different methods in explaining the yield variance in each year j, we used the
complement of the relative variance (Webster and Oliver, 1990):
(1)
where SW
2 is the within-class variance and ST
2 is the total variance, both estimated by post-
classification analysis of variance for a particular year j. An RVj value was computed for each
individual yield map year and an average value (RVc) was computed across years. An ideal
classification method would have a RVc close to 1 and a small range of the RVj among individual
years. Landscape pattern metrics (McGarigal and Marks, 1995) were computed to quantify the
fragmentation of the yield classes maps.
Cluster analysis was superior to defining yield classes empirically. If used with the optimal choice
of input data and number of classes, yield classes established by cluster analysis techniques
accounted for more than 60 to 65% of the spatio-temporal yield variability observed at both sites
(Figure 4). For comparison, empirical yield classification procedures evaluated in our study
resulted in RVc values of 0.40 to 0.50. The advantage of empirical classification methods is their
simplicity and the ability to establish criteria based on expert knowledge. However, due to the
limited number of classes used (three to four), these methods did not allow more detailed
differentiation of the higher yielding, most profitable field areas.
The RVc did not increase significantly by increasing the number of classes beyond six or seven.
Univariate cluster analysis of mean relative yield or bivariate classification of mean and standard
deviation generally produced more consistent results than multivariate yield classification based
on individual years of yield data (Figure 4). Compared to other methods, fuzzy k-means clustering
was most sensitive to both the choice of input data and the number of classes selected (Figure 4).
Irrespective of the method chosen, yield classification based on 4 m x 4 m cells resulted in spatially
fragmented classes, including much noise such as single pixels or small patches embedded within
Precision Agriculture
181
2
2 /
1
T
W
j
s
s
RV
−
=
  
 
 
 
 
Number of yield classes
3
4
5
6
7
8
3
4
5
6
7
8
RVc
0.2
0.3
0.4
0.5
0.6
0.7
Mean yield
Mean yield and SD
All years
Data source:
(a)
(b)
Figure 4.Average yield variability accounted for by the classification of multi-year yield map data
(RVc) as a function of data sources used and the number of classes selected. Results are shown
for one site in Nebraska. (a): hierarchical cluster analysis using Ward’s methods; (b): non-
hierarchical fuzzy-k-means cluster analysis.


---

larger areas. The clustering procedures focused on maximizing the variance between classes and
minimizing the variance within classes, without constraints to form spatially contiguous patches
that are large enough for management. Maps of a yield goal for SSCM should, however, display
larger, spatially contiguous areas, which reflect major and consistent differences in attainable yield,
not noise introduced by annual factors and artifacts in a yield map.
We evaluated two approaches for creating maps of spatially more contiguous yield classes (Ping
and Dobermann, 2003). In the first approach (PCI), grid cell size was increased from 4, 8, 16, 32,
to 64 m by kriging performed prior to the classification. In the second approach, post-classification
filtering (PCF), cluster analysis was conducted on the smallest grid size (4 m), but the classification
result was post-processed by applying image processing techniques with square window sizes
equivalent to 8, 16, 32, and 64 m. Spatial filtering involved a sequence of Focal Analysis, Clump,
and Eliminate functions (Erdas Inc., 1999).
In general, RVc decreased as interpolation grid sizes or spatial filtering window sizes increased,
but the decrease in the PCI procedure was more severe than in the PCF aggregation method (Figure
5). To maintain a high RVc of about 0.6 required a cell size of about 16 m with PCI as compared
to a 32 to 64 m filtering window size with PCF. In precision farming studies, square grid sizes used
to create interpolated yield maps are often in the 10 m to 50 m range (Lark and Stafford, 1998;
Taylor et al., 2001). However, choosing a coarse resolution (>16 m) for yield interpolation prior
to spatial classification (PCI) resulted in more biased aggregated data sets, maps that did not
accurately depict yield patterns, significant decline of RVc (Figure 5), loss of resolution around
sharp yield transitions, and poorer agreement with the original map (Figure 6 left and center). For
example, using a kriging grid size of 64 m x 64 m increased the estimated values near the field
edges by combining areas with higher yield with poor-yielding areas, which mainly represented
end rows (headlands) or zones with insufficient irrigation.
In contrast to PCI, applying image-processing techniques such as the PCF algorithm to small-cell
maps of yield classes created by cluster analysis of mean relative yields greatly improved the
quality of the final yield classes map. Post-classification spatial filtering removed map
fragmentation and map unit contamination due to erroneous data, thereby creating maps of yield
classes that were composed of contiguous map units (Figure 6 right). The original map resolution
was maintained, little loss of the yield variability accounted for occurred (Figure 5), and high
182
Precision Agriculture
Interpolated cell size (m)
0
8
16
24
32
40
48
56
64
RVc
0.45
0.50
0.55
0.60
0.65
FUZ: y = 0.62-0.0019x, R2=0.999
WAR: y = 0.61-0.0016x, R2=0.991 
Spatial filtering window size (m)
0
8
16
24
32
40
48
56
64
FUZ: y = 0.62-0.0008x, R2=0.999 
WAR: y = 0.61-0.0006x, R2=0.989 
(a)
(b)
Figure 5.Effect of different spatial aggregation techniques on the average yield variance accounted
for by the classification (RVc, %/100). (a): mean relative yield was first interpolated to maps of
different grid cell size, then classified using hierarchical cluster analysis (WAR) or fuzzy k-means
clustering (FUZ). (b): mean relative yield was interpolated to 4 m x 4 m grid cell size, classified
using hierarchical cluster analysis (WAR) or fuzzy k-means clustering (FUZ), and the resulting
yield classes were then spatially filtered using different window sizes ranging from 8 m to 64 m.


---

spatial agreement with the original 4-m map was maintained. Average relative yields were
significantly different among classes (Table 1), indicating that good separation of yield zones was
achieved.
Conclusions
Spatial variation in crop yield data is mainly a function of indigenous variation in soil productivity,
field management, and measurement error. If the latter is small and mostly random, only a few
Precision Agriculture
183
 
    
 
Figure 6. Effect of different spatial aggregation techniques on patterns of yield classes. Left: six
yield classes (dark: low; light: high) created by cluster analysis of mean relative yield (4 m x 4 m
grid before classification, RVc=0.61, 837 patches, mean patch size 0.075 ha). Middle: cluster
analysis of mean relative yield that had been interpolated to 64 m x 64 m (RVc=0.50,24 patches,
mean patch size 2.61 ha). Right: cluster analysis of mean relative yield interpolated to 4 m x 4 m
followed by post-classification filtering with a window size of 64 m (RVc=0.57, 19 patches, mean
patch size 3.30 ha).
Table 1. Effect of post-classification filtering with 64-m window size on the mean relative yield,
standard deviation (SD), coefficient of variation (CV, %), and the proportional area (% of whole
field) of yield classes. Different letters show significant differences of the means of yield classes
based on Duncan’s multiple range test.
Relative yield classes
Mean
SD
CV
Area
Original yield classes
6
1.08 A
0.03
3.0
32.2
(Figure 6, left)
5
1.03 B
0.02
2.0
28.0
4
0.99 C
0.02
2.3
19.6
3
0.91 D
0.04
3.9
10.9
2
0.75 E
0.05
7.3
6.5
1
0.56 F
0.07
12.2
2.8
Spatially filtered yield classes
6
1.08 A
0.04
3.6
30.3
(Figure 6, right)
5
1.03 B
0.03
3.4
34.7
4
0.99 C
0.04
4.0
16.2
3
0.91 D
0.05
5.5
9.6
2
0.75 E
0.07
10.0
6.7
1
0.57 F
0.08
14.4
2.5


---

years of yield map data are required for a reliable yield classification. How consistent yield patterns
are depends on the site characteristics and crop management. Measures such as irrigation can
significantly reduce the inter-annual yield variation. In our studies, irrigation caused distinct yield
differences as compared to non-irrigated field areas such as pivot corners (Figure 5), and the
temporal variability within the irrigated area was small. In rainfed agriculture, yield variability
from year to year may be larger so that classification procedures may require a longer time series
of yield maps to accurately predict expected yields and their probabilities.
Yield data screening is necessary to improve the quality of yield maps. The algorithm proposed
worked well under our conditions and should be tested more widely. There is significant potential
for improving the accuracy of interpolated yield maps by utilizing spatially dense secondary
information such as remote sensing. Hierarchical and non-hierarchical clustering methods
performed better than empirical methods for classifying multi-year yield maps. We recommend
using mean relative yield of a sequence of yield maps as the data source for yield classification
for which differences among clustering methods were found to be small. For most sites, six yield
classes appear to provide sufficient resolution of the spatio-temporal yield variability observed.
Post-classification filtering is recommended to create spatially contiguous maps of yield classes
with little loss of the yield variability accounted for. Depending on the nature of yield variation,
how much loss of information is acceptable, and how large the desired yield zones should be, we
recommend that window sizes for spatial filtering of yield maps should be in the 30 m to 60 m
range.
The procedures described here have been exclusively used for preparation and interpretation of
yield maps. Inclusion of other data layers that affect yield (soil, topography, etc.) is needed for
making management decisions.
Acknowledgements
We thank Lyle VonSpreckelsen and Mark Schroeder for providing the yield monitor data used in
this study. This material is based on research supported by the USDA-CSREES/NASA program
on Application of Geospatial and Precision Technologies (AGPT, Grant No. 2001-52103-11303)
and the U.S. Department of Energy: a) EPSCoR program, Grant No. DE-FG-02-00ER45827 and
b) Office of Science, Biological and Environmental Research Program (BER), Grant No. DE-
FG03-00ER62996.
References
Arslan, S. and Colvin, T.S., 2002a. An evaluation of the response of yield monitors and combines to varying
yields. Precision Agriculture 3 107-122.
Arslan, S. and Colvin, T.S., 2002b. Grain yield mapping: yield sensing, yield reconstruction, and errors.
Precision Agriculture 3 135-154.
Blackmore, S., 2000. The interpretation of trends from multiple yield maps. Computers and. Electronics in
Agriculture 26 37-51.
Blackmore, S. and Moore, M., 1999. Remedial correction of yield map data. Precision Agriculture 1 53-66.
Erdas Inc., 1999. Field guide. Erdas, Atlanta, GA., USA
Gitelson, A.A., Kaufman, Y. and Merzlyak, M.N., 1996. Use of a green channel in remote sensing of global
vegetation from EOS-MODIS. Remote Sensing Environment 58 289-298.
Goovaerts, P., 1997. Geostatistics for natural resources evaluation. Oxford University Press, New York.
Lark, R.M. and Stafford, J.V., 1998. Information on within-field variability from sequences of yield maps:
multivariate classification as a first step of interpretation. Nutrient Cycling in Agroecosystems 50 277-
281.
184
Precision Agriculture


---

McGarigal, K. and Marks, B.J., 1995. FRAGSTATS: spatial pattern analysis program for quantifying landscape
structure. Gen. tech. rep. PNW-GTR-351. USDA, Forest Service, Pacific Northwest Research Station,
Portland, OR.,USA
Minasny, 
B., 
McBratney, 
A.B. 
and 
Whelan, 
B.M., 
2002. 
VESPER 
version 
1.5.
http://www.usyd.edu.au/su/agric/acpa. Australian Centre for Precision Agriculture, The University of
Sydney, Sydney.
Ping, J.L. and Dobermann, A., 2003. Creating spatially contiguous yield classes for site-specific management.
Agronomy Journal 95 (in press)
Taylor, R.K., Kluitenberg, G.J., Schrock, M.D., Zhang, N., Schmidt, J.P. and Havlin, J.L., 2001. Using yield
monitor data to determine spatial crop production potential. Transactions American Society of Agricultural
Engineers 44 1409-1414.
Webster, R. and Oliver, M.A., 1990. Statistical methods in soil and land resource survey. Oxford University
Press, Oxford, New York.
Whelan, B.M. and McBratney, A.B., 2002. A parametric transfer function for grain-flow within a conventional
combine harvester. Precision Agriculture 3 123-134.
Precision Agriculture
185
