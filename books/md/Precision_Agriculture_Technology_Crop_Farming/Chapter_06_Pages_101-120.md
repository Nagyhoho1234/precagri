# Pages 101-120

*Source: PA Technology for Crop Farming, pages 101-120*

87
Data Processing and Utilization in Precision Agriculture
the machine. Since GPS is usually used for navigation, the coordinate system of the pre-
scription map should be WGS-84 ­coordinates, which may require coordinate conversion.
3.3.1.1  Generation of the Soil Nutrition Map
3.3.1.1.1  Experiment and Data Collection
The automatic soil collection experiment was carried out on June 2007 at 
Xiaotangshan National Experiment Station for Precision Agriculture. The entire plot 
was divided into 20 × 20 m grids for sampling, with 950 sampling points arranged, 
using DGPS for the determination of sampling points. The ploughed layer was sam-
pled at a depth of 0–20 cm, which is most closely related to crop growth. At each 
sampling point, soil drilling was performed on four points on a concentric circle with 
a diameter of 10 m and at the center of the circle. The soil samples were air dried 
within 24 h after sampling, and then sieved for nutrition determination. Indicators of 
TN, organic matter (OM), available phosphorus (AP), and available potassium were 
measured (Cui et al., 2013).
3.3.1.1.2  Methods and Analysis
3.3.1.1.2.1    Spatial Structure Analysis of Soil Nutrition  Using geostatistical prin-
ciples, semivariance analysis was carried out on soil ­nutrition in 2007. The optimal 
model for each nutrient was obtained; the model parameters are shown in Table 3.10. 
For model validation, cross validation was performed. Root-mean-square standard-
ized (RMSS) was used as an indicator of goodness-of-fit. The closer the RMSS value 
to 1, the better the goodness-of-fit.
3.3.1.1.2.2    Soil Nutrition Interpolation  Based on the optimal semivariance 
model of soil nutrition, Kriging interpolation was employed to estimate the unmea-
sured data points and the map was plotted. Hence, a spatial variation map of the 
content of each nutrient in the open field was generated (Figure 3.17). In 2007, AP 
was higher in the south and northeast corner, with a gradual decrease toward the 
middle area. The content of AP was lower in the western area. The northeastern 
TABLE 3.10
Spatial Feature Values of Soil Properties
Soil Properties
Model
Sill Value 
(Co + C)
Nugget 
Value (Co)
Range (m)
Co/(Co + C) 
(%)
RMSS
Available phosphorus 
(mg kg−1)
Gaussian
23.6053
6.8053
830.4
28.83
1.0320
Available potassium 
(mg kg−1)
Gaussian
170.8587
77.8400
393.0
45.56
0.9392
Total nitrogen (%)
Gaussian
0.0001
0.00003
608.4
28.33
0.9880
Organic matter (%)
Gaussian
0.03815
0.010811
560.2
28.34
0.9984
Source:	 Cui, B. et al. 2013. Scientia Agricultura Sinica, 46(12):2471–2482. With permission.
  


---

88
Precision Agriculture Technology for Crop Farming
and southwestern areas had higher content of available potassium, with a decrease 
toward the middle area. TN had a similar spatial distribution pattern in the whole 
research area to OM. The areas high in TN were mainly in the northeast corner and 
in the south, with a gradual decrease toward the middle area. OM content was higher 
in the south and in the northeast, with a gradual decrease toward the middle area.
3.3.1.2  Generation of Crop Yield Distribution with a Combine Harvester
Crop yield is the result of agricultural production, and it serves as a reference for 
agricultural production decision making for the next year. Obtaining crop yield 
information for the plot and plotting the spatial distribution map of yield are the 
starting points of precision agriculture, and also the basis for reasonable input and 
for formulating management decisions. Accuracy of the yield map is closely related 
to the accuracy of the decision variable.
3.3.1.2.1  Experiments and Data Collection
A CASE IH 2366 combine harvester equipped with an AFS yield monitoring system 
was used to acquire the yield data for wheat at Xiaotangshan National Experiment 
Station for Precision Agriculture in June 2001 and 2002. In addressing the errors 
of yield data, yield information and records of harvest processes were utilized. The 
statistical characteristics and spatial distribution of yield data points were combined 
to identify and remove abnormal velocity data and yield fluctuations.
3.3.1.2.2  Comparison of Spatial Distribution Characteristics
The semivariance of spatial distribution of yield for 2001 and 2002 was calculated. 
Fitting was done with a spherical surface model, and parameters of the semivariance 
model were obtained (Table 3.11).
1–5
5–7
7–8
Available phosphorus
(mg · kg–1)
Available potassium
(mg · kg–1)
Total nitrogen (%)
Organic matter (%)
N
8–10
10–15
15–22
60–70
70–85
85–95
95–100
100–125
125–131
0.061–0.065
0.065–0.080
0.080–0.090
0.090–0.100
1.35–1.50
1.50–1.63
1.63–1.74
1.74–1.85
1.85–2.00
2.00–2.105
0.100–0.105
0.105–0.120
FIGURE 3.17  Kriging interpolation analysis of soil nutrition. (From Cui, B. et al. 2013. 
Scientia Agricultura Sinica, 46(12):2471–2482. With permission.)
  


---

89
Data Processing and Utilization in Precision Agriculture
Kriging interpolation was performed over the filtered yield data for 2001 and 
2002. The spatial distribution map (Figure 3.18) was generated with large variations 
in spatial distribution of yield. In the left figure (2001), the yields of plots A, B, and D 
were higher, and the variation was higher. The yields of plots F and G were lower and 
the variation was smaller. In the right figure (2002), yield showed a different spatial 
distribution pattern compared with 2001, especially for plots F and G.
3.3.1.3  Generation of a Yield Map Based on Remote Sensing
Crop yield data can be sampled and weighted in field. The essence of modeling yield 
per unit area is to treat remote sensing data as an input variable, so as to directly 
or indirectly represent the factors or parameters influencing the growth and yield 
of crops. The statistical model of the spectral index of yield is commonly used for 
TABLE 3.11
Parameters of the Semivariance Model with Yield Data for 2 Years 
(Spherical Surface Model)
Year
Nugget
Sill
N/S
Range
R2
2001
365802.30
543654.2
67.29%
28.163
0.9111
2002
265950.40
551857
48.19%
23.838
0.9871
Source:	 Chen, L.P. 2003. Theoretical and Experimental Studies on Variable-Rate Fertilization in 
Precision Farming. Doctorate dissertation of China Agriculture University. With 
permission.
752.91–1795.32
1795.32–2424.20
2424.20–2803.71
2803.71–3032.72
3032.72–3170.92
3170.92–3399.93
3399.93–3779.43
3779.43–4408.32
4408.32–5450.45
5450.45–7456.78
Yield kg/ha 
H
B
A
C
D
E
F
G
FIGURE 3.18  Spatial distribution maps of yield in each plot using filtered data. (Note: 
the left and right images are the yield maps of the same plot in 2001 and 2002, respec-
tively.) (From Chen, L.P. 2003. Theoretical and Experimental Studies on Variable-Rate 
Fertilization in Precision Farming. Doctorate dissertation of China Agriculture University. 
With permission.)
  


---

90
Precision Agriculture Technology for Crop Farming
yield estimation based on remote sensing technology. The relevant experiments are 
designed as follows (Song et al., 2004).
3.3.1.3.1  Experiment and Data Collection
The experiment was conducted at the China National Experimental Station for 
Precision Agriculture in 2002. Three winter wheat cultivars, Jingdong 8, Jing 9428, 
and Zhongyou 9507 were planted in 48 small plots with areas of 30 × 32.4 m2. Wheat 
yield data were collected manually during the harvest season, within a sampling area 
of 5 × 5 m. In 2002, a push-broom hyperspectral image (PHI) sensor carried by a 
Yun-5 aircraft acquired data in three flights (April 18, May 17, and May 3). The 
height was 1000 m, and the ground resolution of subsatellite points was about 1 m.
The actual after-harvest yields were collected on a grid of 5 × 5 m in 48 subareas. 
Three PHI images of April 18, May 17, and May 3 were collected.
3.3.1.3.2  Construction of the Yield Estimation Model 
Using Remote Sensing Technology
NDVI and PRI are two widely used vegetation indices that are sensitive to crop 
growth conditions. Furthermore, in order to seek the widest variance parameters 
in the scene, principal components analysis (PCA) transformation and minimum 
noise fractionation (MNF) transformation are used for all spectrum bands and the 
first five components are kept for analysis. The transformation produces a new set of 
compound indices, each made of a linear combination of the original spectrum. The 
correlation coefficients reached 0.62 for PC1 and yield, −0.77 for yield and PC2, and 
0.87 for NDVI and yield. Then, yield prediction models in three growth stages were 
established and shown as follows (Equations 3.6 through 3.8):
	
Wheat yield
23 23
PHI
PC1
2422 4
386 (date
4/18/2
2)
2
=
+
=
.
*
_
.
.
:
0
0
00
R
	
(3.6)
	
Wheat yield
4735 7
PHI
NDVI
215 69
524 date 5/17/2
2
2
=
+
=
. *
_
.
.
(
:
)
R
0
00
	
(3.7)
	
Wheat yield
4156 8
PHI
NDVI
17
3
756 date 5/31/2
2
2
=
+
=
. *
_
.
.
(
:
)
00
0
00
R
	
(3.8)
3.3.1.3.3  Results of Yield Estimation Based on Remote 
Sensing and Actual Yield Measurement
Based on the three wheat yield models, within-field yield variability was mapped for 
the entire field (Figure 3.19a–c).
All three models were validated by the combine harvest yield data. Statistical 
analysis showed that R2 values of three models are 0.112, 0.108, and 0.129, corre-
sponding to correlation coefficients of 0.335, 0.328, and 0.360. This study demon-
strated the potential of using hyperspectral airborne remote sensing in the visible 
and NIR regions to predict winter wheat yield.
  


---

91
Data Processing and Utilization in Precision Agriculture
3.3.2  Method for Generating Management Zones
3.3.2.1  Extraction of Precision Agriculture Management 
Zone Based on Multiyear Yield Data
Two yield data processing software programs Yield Editor and Yield Check were 
employed for error treatment of yield data from 2001 to 2004. Given the variation in 
wheat varieties and abnormal factors (such as natural disasters), the wheat yield for 
the same plot may vary across the years. To remove interannual differences, the yield 
data for each point were normalized by dividing the measured value by the mean 
value (Chen, 2003). For the sake of partitioning, ordinary Kriging was employed to 
interpolate the yield data points in vector form on the surface of the grid. Ordinary 
Kriging interpolation consists of three steps, including calculation of the semivari-
ance of samples, establishment of the semivariance model, and spatial interpolation 
(Isaaks and Srivastava, 1989). For the calculation of the semivariance of samples, 
the minimum step length should be equal or close to the average sampling interval. 
This is recommended for obtaining reasonable semivariance. During the Kriging 
interpolation, the number of sampling points for single-point interpolation should be 
restricted to 10–20. Since the distance between the two sampling points in the direc-
tion of combine harvester movement is usually smaller than 4 m, the size of output 
pixels should be selected as 4 × 4 m during interpolation.
3.3.2.1.1  Generation of Management Zones
After a series of treatments (error treatment, normalization, and spatial interpola-
tion), the 4-year yield data were then subjected to a grid averaging operation, so as to 
obtain a synthetic yield grid map. In order to remove the isolated pixels or fragments 
from the partition map, square filtering windows with scales of 12, 20, 28, 36, 44, 52, 
(a)
(b)
(c)
(d)
Yield/kg/ha
>4200
3200–4200
1900–3200
<1900
FIGURE 3.19  Wheat yield estimation maps based on PHI hyperspectral data (image dates 
from a to c are April 18, May 17, and May 31, 2002, respectively; image d is a vector yield 
data map obtained from combine harvester data). (a) The yield map estimated by PHI image 
collected in April 18, 2002; (b, c) the yield maps estimated by PHI images collected in May 
17, 2002, and May 31, 2002, respectively; (d) the yield data map obtained from combine 
harvester. (From Song, X.Y. et al. 2004. IGARSS ‘04. Proceedings 2004 IEEE International, 
6:4080–4083. With permission.)
  


---

92
Precision Agriculture Technology for Crop Farming
and 60 m (equivalent to 3 × 3, 5 × 5, 7 × 7, 9 × 9, 11 × 11, 13 × 13, and 15 × 15 pixels) 
were used for mode filtering on the partition image with 4-m resolution. To further 
analyze the changes in partitions after filtering, statistical analysis was carried out 
on various indicators (intraplot variance, coefficient of variation, mean, spatial con-
sistency, and fragmentation degree) of the partition image (4, 12, 20, 28, 36, 44, 52, 
and 60 m). With comprehensive consideration of the indicators, a proper threshold 
was selected to generate the optimal partition map.
3.3.2.1.2  Analysis of Results
3.3.2.1.2.1    Changes in the Reduction Rate of Variance  The smaller the varia-
tion within the partition, the more convenient it is to implement uniform manage-
ment measures within the partition. The greater the variation reduction rate, the 
better. As the number of partitions increases, the variation reduction rates at vari-
ous scales tend to be consistent, all showing a gradual increasing trend. When the 
number of partitions increases to four, the variance reduction rate remains basically 
unchanged in spite of further increases in the number of partitions. This indicates 
that it is useless to divide the plot into more than four partitions. The appropriate 
number of partitions is four. For the same number of partitions, as the scale of the 
filtering window increases, the variance reduction rate gradually decreases, which 
is unfavorable for precision agriculture management. Hence, it is necessary to adopt 
other methods to determine the appropriate scale of the filtering window.
3.3.2.1.2.2    Significant Changes in Lag Differences  When the number of parti-
tions is four, the variance reduction rate decreases as the scale of the filtering window 
increases. This means that the intraplot variance gradually increases after filtering. 
As the scale continues to increase, the F value decreases. When the scale is 4–44 m, 
there is a significant difference between the partitions. At the scale of 4–28 m, the dif-
ference between partitions is highly significant. When the scale is further increased to 
52 and 60 m, the difference within the plot is no longer significant. Multicomparison 
between the partitions indicates that when the scale is 4–44 m, there is a highly sig-
nificant difference among the four partitions at various scales. This indicates that the 
scale of the filtering window should be no greater than 44 m.
3.3.2.1.2.3    Changes in the Mean, Standard Deviation, and Coefficient of 
Variation  As shown in Figure 3.20a, as the scale increases, the means of each 
partition remain unchanged (except that the mean of partition 1 with the lowest yield 
increases slightly). Accordingly, if the mean yield of each partition is used to calcu-
late the fertilization amount, the fertilizer requirement of the partition before and 
after filtering does not change. However, the standard deviation and coefficient of 
variation increase at larger scales, as shown in Figure 3.20b and c. This indicates 
that it is undesirable to implement the same management scheme within the same 
plot. A more appropriate scale of filtering window must be selected. As the scale 
increases, the proportion of the area of each partition also varies (Figure 3.20d).
3.3.2.1.2.4    Changes in Fragmentation Degree of the Partition Map  The land-
scape structure index quantitatively and intuitively reflects the differences between 
  


---

93
Data Processing and Utilization in Precision Agriculture
partition maps at different window scales. As the scale increases, the patch density 
(PD) gradually decreases logarithmically. As shown in Figure 3.21a, the smaller 
the PD, the smaller the fragmentation degree of the partition will be, and hence the 
smaller the error of the decision variable with the partition as a unit. This is favorable 
for variable-rate operations in precision agriculture. The small patches are usually in 
isolated areas caused by the use of points with large deviations from adjacent points 
in terms of yield measurements for interpolation. Yield variation is induced by ran-
dom causes, so the actual yield distribution pattern cannot be revealed. Moreover, 
small patch areas make it inconvenient to carry out ­variable-rate operations.
It is evident from Figure 3.21 that as the scale increases, the total core area 
increases logarithmically. As the scale of the filtering window increases, the patches 
with smaller areas are smoothed out, and PD decreases. As a result, the uncertain 
0.6
0.7
0.8
0.9
1
1.1
1.2
Mean
0
0.02
0.04
0.06
0.08
0.1
0.12
(a)
(b)
STD
0
8
16 24 32 40 48 56 64
0
8
16 24 32 40 48 56 64
(c)
(d)
0
2
4
6
8
10
12
14
0
8 16 24 32 40 48 56 64
CV (%)
Scale (m)
0
10
20
30
40
50
60
0
8 16 24 32 40 48 56 64
Area proportion (%)
Scale (m)
Scale (m)
Scale (m)
Zone1
Zone2
Zone3
Zone4
FIGURE 3.20  (See color insert.) Changes in the mean, standard deviation, coefficient 
of variation, and proportion of area with scale for each partition. (a) Illustrates mean value 
changes with scale increasing for each partition; (b) illustrates standard deviation value 
changes with scale increasing for each partition; (c) illustrates coefficient of variation 
value changes with scale increasing for each partition; (d) illustrates area proportion (%) 
changes with scale increasing for each partition. (From Li, X. 2005. Research of Precision 
Agriculture Management Zone Generating Methods Based on ‘3S’ Technique. Doctorate 
dissertation of Beijing Normal University. With permission.)
  


---

94
Precision Agriculture Technology for Crop Farming
area caused by the random yield variation decreases, and the core area increases. 
This is especially favorable for variable-rate operations in precision agriculture. The 
core area refers to the central part remaining after subtraction of the buffer zone 
with a designated margin width. In landscape ecology, this buffer zone is the transi-
tion belt between two adjacent landscape elements, and it is called the ecotone. In 
precision agriculture, the core area is considered unstable because of errors in mea-
surement and interpolation. Obviously, the larger the designated margin width, the 
smaller the core area will be. Here, the cutting width (6 m) during yield acquisition 
by the combine harvester is the margin width. The core area of a patch is the area 
with stable yield potential. The size of the core area is the basis to judge whether a 
patch can be used as a unit for the implementation of one management prescription. 
For example, if the area of a patch is large enough to differentiate it from the adja-
cent patches, but the core area cannot meet the requirements of field operations (the 
diameter of core area is smaller than the cutting width), then the patch is not suitable 
for use as a decision-making unit and it has to be merged with adjacent patches.
The mean patch area can be a criterion for choosing the optimal scale. As shown 
in Figure 3.21c, the mean core area increases linearly with increasing scale. When the 
scale is smaller than 20 m, the mean core area of the patch is smaller than 0.05 ha. A 
large number of small patches are caused by random yield variation across the years. 
y = –4.286ln (x) + 19.481
R2 = 0.981
0
5
10
15
0
8
16
24
32
40
48
56
64
PD (no.ha)
Scale (m)
0
8
16 24 32 40 48 56 64
Scale (m)
0
8
16 24 32 40 48 56 64
Scale (m)
0
8
16
24
32
40
48
56
64
Scale (m)
y = 0.9842ln (x) – 0.2528
R2 = 0.9723
0
2
4
6
TCA (ha)
y = 0.0055x – 0.0285
R2 = 0.9791
0
0.2
0.4
MCA (ha)
y = 6.9516ln (x) + 66.51 
R2 = 0.9988
70
80
90
100
AI
(a)
(b)
(c)
(d)
FIGURE 3.21  Changes in the fragmentation index of the partition map with scale. (a) Patch 
density (PD), (b) total core area (TCA), (c) mean core area (MCA), and (d) aggregation index (AI). 
(From Li, X. 2005. Research of Precision Agriculture Management Zone Generating Methods 
Based on ‘3S’ Technique. Doctorate dissertation of Beijing Normal University. With permission.)
  


---

95
Data Processing and Utilization in Precision Agriculture
They cannot accurately characterize the stable yield structure. However, when the 
spatial scale is 36 m, the mean core area of the patch increases to 0.16 ha, which is 
favorable for variable-rate operations.
As shown in Figure 3.21, as the scale increases, the concentration degree of the 
partition map increases. That is to say, there are fewer fragments or isolated pixels 
on the partition map. This is a favorable trend for precision agriculture management.
3.3.2.1.2.5    Changes in Spatial Consistency  As shown in Figure 3.22, when the 
scale of the filtering window increases from 12 to 36 m, Kappa varies in the range 
of 0.54–0.87. The partition map after filtering shows good spatial consistency with 
the original partition map. After filtering, the partition map reflects the general yield 
distribution pattern.
When the spatial scale is increased further, Kappa becomes smaller than 0.5. The 
partition map after filtering has poor consistency with the original partition map 
(4 m). This indicates that a filtering window of the proper size can effectively remove 
the random yield variation (small patches), and thus better reflect the spatial distribu-
tion pattern of yield. However, if the scale is excessive, some real yield variation may 
be smoothed out as well, and a stable yield structure cannot be characterized.
3.3.2.2  Extraction of Management Zones Based on the 
Spatial Contiguous Clustering Algorithm
Many data sources have been used for partitioning of precision agriculture regions 
(including elevation, slope, slope aspect, electric conductivity of soil, depth of top soil, 
36 m
44 m
52 m
60 m
4 m
12 m
20 m
28 m
N
Legend
Zone1
Zone2
Zone3
Zone4
FIGURE 3.22  (See color insert.) Partition map after filtering with different scales of window. 
(From Li, X. 2005. Research of Precision Agriculture Management Zone Generating Methods 
Based on ‘3S’ Technique. Doctorate dissertation of Beijing Normal University. With permission.)
  


---

96
Precision Agriculture Technology for Crop Farming
and yield). The existing methods are either monitoring-based or nonmonitoring-based 
classifications. However, only the attribute data of spatial units are considered during 
classification; the spatial distribution of units and the spatial dependence are neglected. 
As a result, there are many isolated units of fragments, making variable-rate operations 
inconvenient in precision agriculture. Based on the conventional K-mean algorithm, we 
introduce an approach involving the mutual dependence of positions of spatial units. 
The spatial contiguous K-means clustering algorithm (SC-KM) is proposed. High-
resolution images obtained with an OMIS at the Xiaotangshan National Experiment 
Station for Precision Agriculture were taken as the data source. The K-means and 
SC-KM algorithms were employed to extract the partitions based on the difference in 
growth status of wheat during periods with higher demand for fertilizer and water. The 
partitioning effects with the two algorithms were compared (Li, 2005).
3.3.2.2.1  Overview of the Study Area and Data Sources
The experiment was carried out at the Xiaotangshan National Experiment Station 
for Precision Agriculture. The planting area of winter wheat at the experimental 
base was about 39.2 ha. OMIS images were obtained by an airborne sensor on April 
26, 2001 (jointing stage). The OMIS system uses a linear sensor for imaging by 
optical mechanical scanning. The instantaneous field of view of the spectrometer 
was 3 mrad, and the total field of view was 70°. The visible/near-infrared, short- and 
medium-infrared, and thermal infrared bands (0.4–12.5 μm) were covered, includ-
ing 128 spectral ranges. The visible/near-infrared region (0.46–1.1 μm) had 64 spec-
tral ranges, with a spectral resolution of 10 nm. When the flight height was 1000 m, 
the resolution of subsatellite point was about 3 m. OMIS images showing the wheat 
plot with flat terrain and obvious variation in large field productivity were selected. 
This plot had an area of about 5 ha.
3.3.2.2.2  Selection of Management Zone Parameters
The NDVI is the most widely used index in remote sensing monitoring of crop 
growth. In this article, OMIS images after reflectance conversion were studied. Two 
ranges with central wavelengths of 789.2 and 675.8 nm were selected.
Because of differences in fertility and management measures, different partitions 
of the plot may differ in terms of the growth status of wheat. The variation (variance) 
over the entire plot without partitioning is the intraplot variation with the partition 
number being 1. With this variance as a reference (100%), the relative variances at dif-
ferent partition numbers were calculated. To select an appropriate partition number, it 
was necessary to determine a threshold for variance. When the partition number was 
five, the overall variance of the plot decreased to about 10% of the original. As the 
partition number increased further, the relative changes in variance were no longer 
significant. For this reason, a partition number of five was considered appropriate.
As shown in Figure 3.23, the aggregation with the SC-KM algorithm for each 
plot is consistently higher than with the K-M algorithm. There is less fragmentation 
than with the latter algorithm. This indicates that the SC-KM algorithm can greatly 
improve the aggregation and continuity of each plot by considering the spatial asso-
ciation of pixels. For these reasons, the SC-KM algorithm is suitable for open-field 
variable-rate operations.
  


---

97
Data Processing and Utilization in Precision Agriculture
3.3.2.3  Delineation of Agricultural Management 
Zones with Remotely Sensed Data
Remote sensing images can reflect the growth status of crops in real time, whereas 
the spectral reflectance of crops characterizes the growth status of crops. Moreover, 
the  growth status of crops is closely related to soil texture and soil nutrition. 
Hence, the monitoring of growth status and nutrition diagnosis of crops using remote 
sensing data and the partitioning of the plot are key components of variable-rate 
fertilization in modern precision agriculture.
3.3.2.3.1  Experiment and Data Collection
A field experiment at the National Experimental Station for Precision Agriculture 
of China was designed during the 2005–2006 winter wheat growing season (Song 
et al., 2009). Soil samples were taken, and levels of five crop nutrients, TN, nitrate 
nitrogen [NN], AP, extractable potassium [EP], and OM, were determined using 
standard laboratory procedures. Meanwhile, one scene of Quickbird imagery dur-
ing the heading stage of wheat was acquired and processed. Spectral parameters of 
OSAVI were extracted from the imagery. The winter wheat was sown on September 
29, 2005, with a row spacing of 15 cm. The wheat cultivar was Jingdong 8, which is 
one of the main winter wheat varieties in northern China. Base fertilizer was applied 
on September 27, 2005, and supplementary fertilizer was applied on April 22, 2006. 
A square plot (90 × 90 m) in the wheat field was selected as the soil sampling area.
3.3.2.3.2  Kriging of Crop Nutrients and Determining 
the Optimal Number of MZs
The spatial structure of soil AP and EK on April 4 and OM on June 16 was evalu-
ated by isotropic variogram models. The model types and their parameters were 
calculated and ordinary Kriging was applied to the three soil properties (AP, AK, 
and OM) and wheat yield (Figure 3.24).
The OSAVI and Kriged values of soil AP, EK, OM, and wheat yield were analyzed 
with the fuzzy K-means algorithm. To determine the optimal number of classes, the 
(a)
(b)
N
Legend
Legend
Zone1
Zone2
Zone3
Zone4
Zone5
Zone1
Zone2
Zone3
Zone4
Zone5
N
FIGURE 3.23  (See color insert.) (a) Partitioning results of the K-M algorithm. (b) 
Partitioning results of the SC-KM algorithm. (From Li, X. 2005. Research of Precision 
Agriculture Management Zone Generating Methods Based on ‘3S’ Technique. Doctorate 
dissertation of Beijing Normal University. With permission.)
  


---

98
Precision Agriculture Technology for Crop Farming
number of classes was increased by one at a time from two to six. To determine the 
optimal number of classes, the fuzziness performance index (FPI) and modified par-
tition entropy (MPE) were used. It was shown that the FPI and MPE had the same 
change in trend with an increase in cluster number, and the minimum FPI and MPE 
values were obtained with three clusters for the study area.
3.3.2.3.3  Management Zone Delineation and Evaluation
Based on the optimal number of classes, three MZ maps were generated using dif-
ferent data (e.g., soil, yield, and RS data). Figure 3.25 shows the resulting maps. The 
Kappa coefficient was then used to compare the homogeneity of the zones in the 
three different MZ maps. The results indicated that zones based on soil and yield 
(Figure 3.25a), and soil, yield, and RS data (Figure 3.25b) are the most similar; the 
1.72–1.84
1.61–1.72
1.49–1.61
1.84–1.96
1.96–2.08
2.08–2.20
Soil OM (%)
Soil AP (mg · kg–1) 
Soil EK (mg · kg–1)
4.28–5.02
5.02–5.76
5.76–6.50
6.50–7.24
7.24–7.98
7.98–8.73
115.01–129.16
129.16–143.31
143.31–157.46
157.46–171.61
171.61–185.76
185.76–199.91
0.31–0.40
0.40–0.45
0.45–0.50
0.50–0.55
0.55–0.60
0.60–0.71
OSAVI
Wheat yield (kg · ha–1)
3727.11–3994.78
3994.78–4262.34
4262.34–4529.90
4529.90–4797.47
4797.47–5065.02
5065.02–5332.58
FIGURE 3.24  The spatial structure of soil AP, EK, and wheat yield was evaluated by iso-
tropic variogram models. (From Song, X.Y. et al. 2009. Precision Agriculture, 10(6):471–487. 
With permission.)
Management zone
Management zone
Management zone
Map based on
soil yield and RS data
Map based on RS data
Map based on
soil and yield data
FIGURE 3.25  Maps of management zones generated by fuzzy K-means classification 
using different combinations of data (soil, yield, and OSAVI). (From Song, X.Y. et al. 2009. 
Precision Agriculture, 10(6):471–487. With permission.)
  


---

99
Data Processing and Utilization in Precision Agriculture
similarity between Figure 3.25a and c is the greatest with a Kappa coefficient of 
0.91. The Kappa coefficient based on comparison of the zones in Figure 3.25a and 
b was 0.16.
The statistical analyses indicated significant differences between the crop nutri-
ents and yield in each zone of the three maps. MZ 3 had the highest nutrient sta-
tus and potential crop productivity, whereas MZ 1 had the lowest. The results also 
showed that the coefficients of variation (CVs) for wheat yield decreased in the three 
zones for all maps.
REFERENCES
Brantley, S.T., J.C. Zinnert, and D.R. Young. 2002. Application of hyperspectral vegetation 
indices to detect variations in high leaf area index temperate shrub thicket canopies. 
Remote Sensing of Environment, 115(2):514–523.
Bremnerj, M. 1965. Total nitrogen: Macro-Kjeldahl method to include nitrate. In Black, 
C.A. (ed.), Methods of Soil Analysis. Part 2. Chemical and Microbiological Properties. 
Agron. Monogr. 9 ASA. Madison, WI, p. 1164.
Broge, N.H. and E. Leblanc. 2001. Comparing prediction power and stability of broadband 
and hyperspectral vegetation indices for estimation of green leaf area index and canopy 
chlorophyll density. Remote Sensing of Environment, 76(2):156–172.
Carter, G.A. 1991. Primary and secondary effects of water content on the spectral reflectance 
of leaves. American Journal of Botany, 78(7):916–924.
Carter, G.A. 1994. Ratios of leaf reflectances in narrow wavebands as indicators of plant 
stress. International Journal of Remote Sensing, 15(3):697–703.
Chen, L.P. 2003. Theoretical and Experimental Studies on Variable-Rate Fertilization in 
Precision Farming. Doctorate dissertation of China Agriculture University.
Chen, L.P., C.J. Zhao, X.X. Liu, and X.H. Du. 2002. Design and implementation of intel-
ligent decision support system for precision agriculture. Transactions of the CSAE, 
18(2):1145–1148.
Cui, B., J.H. Wang, W.D. Yang, W.J. Huang, J.H. Guo, X.Y. Song, and M.C. Feng. 2013. 
Analysis of temporal and spatial variation of soil properties on the winter wheat–sum-
mer maize rotation field. Scientia Agricultura Sinica, 46(12):2471–2482.
Danson, F.M. and S.E. Plummer. 1995. Red edge response to forest leaf area index. 
International Journal of Remote Sensing, 16:183–188.
Datt, B. 1994. Visible/near infrared reflectance and chlorophyll content in Eucalyptus leaves. 
International Journal of Remote Sensing, 20(14):2741–2759.
Dente, L., G. Satalino, F. Mattia, and M. Rinaldi. 2008. Assimilation of leaf area index derived 
from ASAR and MERIS data into CERES-Wheat model to map wheat yield. Remote 
Sensing of Environment, 112(4):1395–1407.
Dong, Y.Y., J.H. Wang, C.J. Li, Q. Wang, and W.J. Huang. 2012. Integration of ground obser-
vations and crop simulation model for crop leaf area index estimation. Advances in 
Intelligent and Soft Computing, 165:831–837.
Dorigo, W.A. 2012. Improving the robustness of cotton status characterisation by radia-
tive transfer model inversion of multi-angular CHRIS/PROBA data. IEEE JSTARS, 
5(1):18–29.
Evensen, G. 2003. The ensemble Kalman filter: Theoretical formulation and practical imple-
mentation. Ocean Dynamics, 53(4):343–367.
Fang, H.L. and S.L. Liang. 2003. Retrieving leaf area index with a neural network method: 
Simulation and validation. IEEE Transactions on Geoscience and Remote Sensing, 
41(9):2052–2062.
  


---

100
Precision Agriculture Technology for Crop Farming
Filella, I. and J. Penuelas. 1994. The red edge position and shape as indicators of plant chlo-
rophyll content, biomass and hydric status. International Journal of Remote Sensing, 
15:1459–1470.
Fox, H., G.W. Roth, K.V. Iversen, and W.P. Piekielek. 1989. Soil and tissue nitrate tests com-
pared for predicting soil nitrogen availability to corn. Agronomy Journal, 81:971–974.
Gao, B.-C. and A.F.H. Goetz. 1995. Retrieval of equivalent water thickness and information 
related to biochemical components of vegetation canopies from AVIRIS data. Remote 
Sensing of Environment, 52:155–162.
Hinzman, L.D., M.E. Bauer, and C.S.T. Daughtry. 1986. Effects of nitrogen fertilization on 
growth and reflectance characteristics of winter wheat. Remote Sensing of Environment, 
19:47–61.
Huang, W.J., Z.J. Wang, L.S. Huang, D.W. Lamb, Z.H. Ma, J.C. Zhang, J.H. Wang, and C.J. 
Zhao. 2011. Estimation of vertical distribution of chlorophyll concentration by bidirec-
tional canopy reflectance spectra in winter wheat. Precision Agriculture, 12(2):165–178.
Hunt Jr., R.E., P.C. Doraiswamya, J.E. McMurtrey, C.S.T. Daughtry, E.M. Perry, and B. 
Akhmedov. 2013. A visible band index for remote sensing leaf chlorophyll content at the 
canopy scale. International Journal of Applied Earth Observation and Geoinformation, 
21:103–112.
Isaaks, E.H. and R.M. Srivastava. 1989. Applied Geostatistics. New York: Oxford University 
Press.
Jackson, R.D. and C.E. Ezra. 1985. Spectral response of cotton to suddenly induced water 
stress. International Journal of Remote Sensing, 6:177–185.
Jacquemoud, S., S.L. Ustin, J. Verdebout, G. Schmuck, G. Reoli, and B. Hosgood. 1996. 
Estimating leaf biochemistry using the PROSPECT leaf optical properties model. 
Remote Sensing of Environment, 56:194–202.
Jin, X.L., X.G. Xu, X.Y. Song, Z.H. Li, J.H. Wang, and W.S. Guo. 2013. Estimation of leaf 
water content in winter wheat using grey relational analysis–partial least squares model-
ing with hyperspectral data. Agronomy Journal, 105:1385–1392.
Kalacska, M., A. Sanchez-Azofeifa, T. Caelli, B. Rivard, and B. Boerlage. 2005. Estimating 
leaf area index from satellite imagery using Bayesian networks. IEEE Transactions on 
Geoscience and Remote Sensing, 43(8):1866–1873.
Kalman, R.E. 1960. A new approach to linear filtering and prediction problems. Transactions 
of the ASME—Journal of Basic Engineering, 82-D:35–45.
Kar, G., H.N. Verma, and R. Singh. 2006. Effect of winter crop and supplementary irrigation 
on crop yield, water us efﬁciency and proﬁtability in rainfed rice based on cropping 
system of eastern India. Agricultural Water Management, 79:280–292.
Lamb, D.W., M. Steyn-Ross, P. Schaare, M.M. Hanna, W. Silvester, and A. Steyn-Ross. 2002. 
Estimating leaf nitrogen concentration in ryegrass (Lolium spp.) pasture using the chlo-
rophyll red-edge: Theoretical modelling and experimental observations. International 
Journal of Remote Sensing, 23:3619–3648.
Larscheid, G., B.S. Blackmore, and M. Moore. 1997. Management decisions based on yield 
map. In Stafford, J.V. (ed.), Precision Agriculture’97. Silsoe: BIOS Scientific Publishers 
Ltd., pp. 895–903.
Li, H.L., C.J. Zhao, W.J. Huang, and G.J. Yang. 2013. Non-uniform vertical nitrogen distribu-
tion within plant canopy and its estimation by remote sensing: A review. Field Crops 
Research, 142:75–84.
Li, X. 2005. Research of Precision Agriculture Management Zone Generating Methods Based 
on ‘3S’ Technique. Doctorate dissertation of Beijing Normal University.
Liao, Q.H., C.J. Zhao, G.J. Yang, C. Coburn, J.H. Wang, D.Y. Zhang, and Z.J. Wang. 2013. 
Estimation of leaf area index by using multi-angular hyperspectral imaging data based 
on the two-layer canopy reflectance model. Intelligent Automation & Soft Computing, 
19(3):295–304.
  


---

101
Data Processing and Utilization in Precision Agriculture
Liu, L.Y. 2002. Hyperspectral Remote Sensing Application in Precision Agriculture. Post-
doctoral research report of Institute of Remote Sensing Applications, Chinese Academy 
of Sciences.
Liu, L.Y., J.H. Wang, W.J. Huang, and C.J. Zha. 2004. Estimating winter wheat plant 
water content using red edge parameters. International Journal of Remote Sensing, 
25(17):3331–3342.
Lu, J.L. 1994. Plant Nutrition (first volume). Beijing, China: Beijing Agricultural University 
Press (continuing China Agricultural University Press).
Manivel, L. and R.J. Weaver. 1974. Biometrics correlations between leaf area and length mea-
surements of ‘Grenache’ grape leaves. HortScience, 9:27–28.
Marshall, J.K. 1968. Methods for leaf area measurement of large and small leaf samples. 
Photosynthetica, 2:41–47.
McKee, G.W. 1964. A coefficient for computing leaf area in hybrid corn. Agronomy Journal, 
56:240–241.
McKinney, G. 1941. Absorption of light by chlorophyll solutions. Journal of Biological 
Chemistry, 140:315–322.
Minolta Camera Co. Ltd. 1989. Chlorophyll Meter SPAD-502 Instructional Manual. Minolta, 
Osaka, Japan.
Moran, M.S. 1997. Opportunities and limitations for image-based remote sensing in precision 
crop management. Remote Sensing of Environment, 61:319–346.
Penuelas, J., I. Filella, C. Biel, L. Serrano, and R. Save. 1993. The reflectance at the 950–
970 nm region as an indicator of plant water status. International Journal of Remote 
Sensing, 14:1887–1905.
Penuelas, J., J. Pinol, and R. Ogaya. 1997. Estimation of plant water concentration by the 
reflectance water index WI (R900/R970). International Journal of Remote Sensing, 
18:2869–2872.
Qin, J., S. Liang, X. Li, and J. Wang. 2008. Development of the adjoint model of a canopy 
radiative transfer model for sensitivity study and inversion of leaf area index. IEEE 
Transactions on Geoscience and Remote Sensing, 46(7):2028–2037.
Richter, K., C. Atzberger, F. Vuolo, and G. D’Urso. 2011. Evaluation of sentinel-2 spectral 
sampling for radiative transfer model based LAI estimation of wheat, sugar beet, and 
maize. IEEE JSTARS, 4(2):458–464.
Sabater, J.M., C. Rudiger, J.C. Calvet, N. Fritz, L. Jarlan, and Y. Kerr. 2008. Joint assimilation 
of surface soil moisture and LAI observations into a land surface model. Agricultural 
and Forest Meteorology, 148(8–9):1362–1373.
Serrano, L., I. Filella, and J. Peñuelas. 2000. Remote sensing of biomass and yield of winter 
wheat under different nitrogen supplies. Crop Science, 40:723–731.
Shadchina, T.M., V.V. Dmitrtrieva, and V.V. Morgoun. 1998. Interrelation between nitrogen 
status of the plants, leaf chlorophyll and grain yield in various winter wheat cultivars. 
Acta Agronimica Hungarica, 46:25–34.
Smith, J.A. 1993. Lai inversion using a back-propagation neural network trained with a 
multiple scattering model. IEEE Transactions on Geoscience and Remote Sensing, 
31(5):1102–1106.
Song, X.Y., J.H. Wang, W.J. Huang, L.Y. Liu, and R.L. Pu. 2009. The delineation of agri-
cultural management zones with high resolution remotely sensed data. Precision 
Agriculture, 10(6):471–487.
Song, X.Y., J.H. Wang, L.Y. Liu, X.Z. Xue, and C.J. Zhao. 2004. Use of airborne hyper spectral 
image data to assess winter wheat yield. Geoscience and Remote Sensing Symposium, 
2004. IGARSS ‘04. Proceedings 2004 IEEE International, 6:4080–4083.
Thorp, K.R., D.J. Hunsaker, and A.N. French. 2010. Assimilating leaf area index estimates 
from remote sensing into the simulations of a cropping systems model. Transactions of 
the ASABE, 53(1):251–262.
  


---

102
Precision Agriculture Technology for Crop Farming
Wang, D.W., J.D. Wang, and S.L. Liang. 2010. Retrieving crop leaf area index by assimilation 
of MODIS data into a crop growth model. Science China Earth Sciences, 53(5):721–730.
Wang, F.M., J.F. Huang, and Z.H. Lou. 2011. A comparison of three methods for estimating 
leaf area index of paddy rice from optimal hyperspectral bands. Precision Agriculture, 
12(3):439–447.
Wang, Z., J. Wang, L. Liu, W. Huang, C. Zhao, and Y. Lu. 2005. Estimation of nitrogen defi-
ciency at middle and bottom layers of winter wheat canopy by using ground measured 
canopy reflectance. Communications in Soil Science and Plant Analysis, 36:2289–2302.
Wang, Z., J. Wang, L. Liu, W. Huang, C. Zhao, and C. Wang. 2004. Prediction of grain protein 
content in winter wheat (Triticum aestivum L.) using plant pigment ratio (PPR). Field 
Crops Research, 90:311–321.
Wang, Z.J. 2004. Prediction of Canopy Nitrogen Distribution and Grain Quality Using 
Remote Sensing in Winter Wheat (Triticum aestivum L.). PhD thesis, Beijing, China: 
China Agricultural University, College of Agriculture and Biotechnology.
Woods, R.F., D.R. Betters, and E.W. Mogren. 1982. Understory herbage production as a 
function of Rocky Mountain aspen stand density. Journal of Range Management, 
35:380–381.
Wu, J., D. Wang, C.J. Rosen, and M.E. Bauer. 2007. Comparison of petiole nitrate concentra-
tions, SPAD chlorophyll readings, and QuickBird satellite imagery in detecting nitrogen 
status of potato canopies. Field Crops Research, 101:96–103.
Xiao, Z.Q., S.L. Liang, J.D. Wang, J.L. Song, and X.Y. Wu. 2009. A temporally integrated 
inversion method for estimating leaf area index from MODIS data. IEEE Transactions 
on Geoscience and Remote Sensing, 47(8):2536–2545.
Zhang, D., T. Li, L. Jiang, Y. Shao, W. Guo, P. Liu, and C. Li. 2012. Effect of exogenous nitric 
oxide on photosynthetic physiology in winter and spring wheat varieties after anthesis. 
Ecology and Environmental Science, 21:231–236.
Zhao, C., J. Wang, W. Huang, and T. Guo. 2011. Early detection of canopy nitrogen defi-
ciency in winter wheat (Triticum aestivum L.) based on hyperspectral measurement of 
canopy chlorophyll status. New Zealand Journal of Crop and Horticultural Science, 
39(4):251–262.
Zhao, C.J. 2009. Precision Agriculture Research and Practice. Beijing: Science Press.
Zhao, C.J., W.J. Huang, J.H. Wang, L.Y. Liu, X.Y. Song, Z.H. Ma, and C.J. Li. 2006. Extracting 
winter wheat chlorophyll concentration vertical distribution based on bidirectional can-
opy reflected spectrum. Transactions of the CSAE, 22(6):104–109.
Zhao, C.J., Z.J. Wang, J.H. Wang, and W.J. Huang. 2012. Relationships of leaf nitrogen con-
centration and canopy nitrogen density with spectral features parameters and narrow-
band spectral indices calculated from field winter wheat (Triticum aestivum L.) spectra. 
International Journal of Remote Sensing, 33(11):3472–3491.
  


---

103
4 Control of Precision 
Agriculture Production
Qin Zhang
4.1  INTRODUCTION
Precision agriculture (PA) is a farming management method that allows farmers to 
optimize their resource inputs to achieve their production potential in response to 
observed inter- and intrafield variability in soil properties and crop growth condi-
tions. Motivated by the potential that PA technology can offer, farmers in the United 
States and other parts of the world have adopted it as a management strategy to bring 
data from multiple sources to assist decisions associated with crop production (Batte 
and Arnholt, 2003). However, owing to the biological and environmental complexity 
involved in crop production, farmers had difficulty incorporating their collected data 
into management practices to improve their production making them more profitable 
and sustainable. Many farmers now ask the question, “What do I do with the data?” 
after a few years of data collection (Carter, 2012). Such a shortcoming left a gap 
between the promises of PA technology and the tangible results the farmers have 
realized.
Precision crop production normally includes a course of action from measuring 
soil properties, observing crop growth conditions, selecting adequate resource inputs 
CONTENTS
4.1	
Introduction................................................................................................... 103
4.2	
Sensing for Precision Agriculture.................................................................. 105
4.2.1	 Spatial Sensing.................................................................................. 105
4.2.2	 Temporal Sensing..............................................................................108
4.2.3	 Making Data Observable...................................................................109
4.3	
Control for Precision Agriculture.................................................................. 111
4.3.1	 Prescriptive Control........................................................................... 112
4.3.2	 Responsive Control............................................................................ 115
4.3.3	 Feedback Control............................................................................... 116
4.4	
Precision Agriculture Implementation.......................................................... 121
4.4.1	 Planning and Planting........................................................................122
4.4.2	 Variable-Rate Applications................................................................123
4.4.3	 Pest and Weed Control......................................................................125
4.4.4	 Harvest Automation...........................................................................126
4.5	
Summary and Discussion..............................................................................127
References...............................................................................................................128


---

104
Precision Agriculture Technology for Crop Farming
based on field variations, and performing the required actions to deliver the right 
amount of selected input to the right location at the right time. The relationship 
between these elements in a PA system can be represented using a block diagram 
(Figure 4.1). This block diagram shows that decisions for PA processes are made 
based on observed crop variability, and applying adequate resource or cultivation 
actions, which could improve crop growth and therefore realize yield potential.
As represented by the block diagram, a PA process is very similar in format to 
the process of many industrial controls: it is concerned with understanding and con-
trolling resource inputs in order to achieve a best possible return on inputs. Ideally, 
to control such a process effectively, gaining a comprehensive understanding of the 
responses of crop growth to resource inputs is required. However, the spatial and 
temporal variability of crop growth makes the task of “gaining a comprehensive 
understanding” very challenging. Such insufficient understanding originates from 
the transdisciplinary nature of implementing a precision crop production, as the 
understanding and controlling of such a production involves crop and soil sciences, 
engineering, and economics. Without finding a satisfactory solution to solve this 
problem, we will have to consider the control of a poorly understood system in preci-
sion crop production.
Gaining an understanding of responses of crop growth to resource inputs in a 
precision crop production process is similar to figuring out the dynamic behaviors of 
a system responding to corrections in control systems engineering. A typical control 
system uses sensors to monitor the performance and collect measured data of the per-
formance of the system being controlled. Those measurements are then used to give 
feedback to the controller to make corrections, normally derived by mathematical 
modeling of the system, toward obtaining a desired performance. Similarly, preci-
sion crop production processes also use sensors to collect relevant crop growth data, 
and use the collected data to support making resource input decisions with respect 
to the goal of optimizing returns on inputs. While similar in format, a precision crop 
production process does present some noticeable differences from a conventional 
control system, and the most significant one could be its spatial variability, that is, 
optimizing the resource inputs based on crop yield potential at different locations 
within a field that forms the basis of PA (Pierce and Nowak, 1999). To cope with 
spatial variability in field, an automatic data gathering and storing method (Schueller 
and Bae, 1987) has been invented allowing PA practitioners to overlay field topog-
raphy, soil fertility, and crop yield data in the form of a georeference map. Another 
major difference from a conventional control system is the less systematic nature of 
Yield
potential
Decision
making
Resource
input
Crop
growth
Crop
yield
Crop
observation
FIGURE 4.1  Representation of a typical PA system using a system block diagram.
  


---

105
Control of Precision Agriculture Production
temporal crop data as it is subjected to numerous natural disturbances. The use of 
multiyear datasets could help to stabilize the temporal variability of PA data (Kaspar 
et al., 2003).
The spatial and temporal variability of field data could result from a number of 
factors, from the agriculturally important climatic states (such as drought, flooding, 
hail, and other extreme weather), soil properties (such as texture, organic and inor-
ganic matter, moisture content, electrical conductivity, pH, and nitrogen levels), to 
crop growth conditions (such as water, nitrogen, or disease stress). A PA production 
system aims at precisely applying adequate amounts of selected resources in terms 
of accurate agriculturally important information.
One practical method of determining appropriate resource inputs in response to 
such field variability in the PA process is the control approach: measuring system 
parameters to determine the yield potential, controlling the resource inputs to reach 
the yield potential, and implementing a variable-rate application (VRA) to deliver 
the right amount of selected inputs precisely to target locations. This chapter will 
discuss the sensing, control, and implementation characteristics and solutions suit-
able for precision crop production practices.
4.2  SENSING FOR PRECISION AGRICULTURE
As in any control system, sensing in a PA system plays an important role in gaining 
an understanding of crop growth responses to soil properties and resource inputs, 
and providing an indication of production outcome. However, the inherent spatial 
and temporal variability in the PA process is attributed to the fact that much of 
the collectable data are not directly observable, namely, some measured data are 
unable to provide a direct indication on production outcome (Zhang et al., 2013). 
This section will discuss the technologies and methods commonly used in spatial 
and temporal sensing, the information spatial and temporal data could bring in, and 
the challenge for making such data observable in controlling a precision crop pro-
duction system.
4.2.1  Spatial Sensing
The measurement of the spatial variability of crop growth affected by soil properties 
within a field is one of the fundamental tasks in PA. Some of the soil properties, such 
as soil type, topography, past usage, and organic matter content, may be unchanged 
or have very little change over a considerably long period of time; thus, one mea-
surement could provide such spatial variability information for years. In compari-
son, the variability of some other soil properties, such as soil nitrogen and moisture 
content, could change rapidly and requires real-time or near-real-time measurement 
(Hummel et al., 1996).
Defined as a mechanism for detecting a gradient in which the property is com-
pared at different points within and/or between fields, spatial sensing is commonly 
used in PA for gathering such information. In terms of the methods for obtaining the 
data of interest, spatial sensing can be classified into categories of remote sensing 
and georeferenced sensing.
  


---

106
Precision Agriculture Technology for Crop Farming
Remote sensing, a technology for detecting and measuring reflected and emitted 
electromagnetic radiation from a distance, was quickly adopted in PA in the 1980s, 
and initially focused on limited wavelengths in a few visible and near-infrared (NIR) 
bands and then expanded to a much broader range from ultraviolet to microwave, and 
with different spatial resolution using satellite, aerial, or ground vehicle-mounted 
sensors to meet different requirements for PA management (Mulla, 2013). There are 
two categories of electromagnetic radiation sensors, namely, nonimaging (e.g., spec-
troradiometers) and imaging (e.g., spectrum cameras), available for PA applications. 
Spectroradiometers are devices designed to measure the spectral power distribution 
of a source often used in georeferenced sensing, and spectrum cameras are devices 
designed to acquire a spectrally resolved image of an object or scene often used in 
satellite-, aerial-, and ground vehicle-based remote sensing.
A remotely acquired spectrally resolved image carries two forms of resolution: 
the spectral resolution and the spatial resolution, with the former solely determined 
by the sensor design and the latter able to be changed by the distance between the 
sensor and the scene. The spectral resolution is specified by the number of spectral 
bands in which the sensor can collect reflected radiance. Both the high-resolution 
hyperspectral camera (up to 220 bands) and the low-resolution multispectral cameras 
(as low as 3 bands) covering visible to NIR spectrum of reflected radiations are com-
monly used in PA remote sensing. The spatial resolution is specified by the pixel size 
of spectral images covering the field surface. Constrained by current sensor technol-
ogy, remotely sensed spectral images can only offer either a high spatial resolution 
associated with a low spectral resolution or vice versa.
It is noted that in acquiring spectral images for PA use, the number of bands for 
a sensor is not the only important aspect of spectral resolution; the position of those 
bands in the electromagnetic spectrum is equally, if not more, important. For example, 
one widely used crop sensing method in PA application is the use of a multispectral 
CCD (charge-coupled device) camera to measure the NIR and red bands of crop can-
opy reflectance to calculate a normalized difference vegetation index (NDVI). This 
NDVI could provide a quick determination of vegetated areas and a simple estimation 
of plant growth conditions (Rouse et al., 1973). However, the soil reflectance from 
low-density canopy areas and the insensitivity to leaf chlorophyll content change in 
high-density canopy areas would affect the validity of NDVI data for indicating crop 
conditions (Thenkabail et al., 2000). Various studies for formulating different veg-
etation indices (VIs) and other sensing enhancement methods using different bands 
have been investigated, and researchers found that the use of right combinations of 
different bands could improve the accuracy and robustness of the data collected for 
measuring crop nutrition (Noh et al., 2006), diseases or pests (Prabhakar et al., 2011), 
weeds (Tang et al., 2000), and water stresses (Méndez-Barroso et al., 2008).
Another common method for obtaining spatial data for precision crop production 
is georeferenced sensing, which could be applied to both soil and crop sensing. In 
georeferenced sensing, sensors are often coupled with a global positioning system 
(GPS) to generate field maps of measured parameters. Figure 4.2 shows an example 
of such a sensing system installed on a mobile sprayer for implementing VRA based 
on a georeferenced application map. Depending on the spacing between passes, 
travel speed, and measurement/sampling frequency, the number of sensed points per 
  
