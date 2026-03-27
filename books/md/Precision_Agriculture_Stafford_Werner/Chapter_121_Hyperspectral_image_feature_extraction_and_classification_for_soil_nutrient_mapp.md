# Hyperspectral image feature extraction and classification for soil nutrient mapping

*Source: Precision Agriculture (Stafford & Werner), pages 752-759*

Hyperspectral image feature extraction and classification for soil
nutrient mapping
Haibo Yao, Lei Tian and Amy Kaleita
Illinois Laboratory for Agricultural Remote Sensing University of Illinois at Urbana Champaign,
1304 W Pennsylvania Avenue, Urbana, IL, 61801, USA
haiboyao@uiuc.edu
Abstract
Aerial hyperspectral images were used for soil nutrient mapping and the image processing results
were compared with the conventional field grid sampling and interpolation methods. A spatial low
pass filter was applied to the hyperspectral imagery for enhancing soil nutrient property class
separability. Image features were extracted from selective principal component transformed image
space. Results showed that the supervised image classification could be implemented on a feature
space with two features rather than on the original image space using all bands. It is concluded that
using hyperspectral imagery for phosphorous and organic matter mapping could be a better
approach than using the grid sampling and interpolation methods.
Keywords: soil nutrient mapping, aerial hyperspectral image, spatial interpolation, feature
extraction, selective principal component analysis.
Introduction
Soil nutrient management is important for crop production. Soil nutrients can be managed via
variable rate technology (VRT). Successful implementation of VRT relies on acquiring the
appropriate field nutrient information - particularly a soil nutrient map, upon which the application
prescription map can be generated. The traditional approach to soil nutrient mapping is soil grid
sampling, using sampling intervals such as 0.45 or 1.0 ha (IL, 2002). A soil nutrient map can then
be produced through spatial interpolation using the grid-sampled data. Although this approach is
widely used, results from the interpolation are affected by the interpolation methods, which include
inverse distance weighting and kriging method, among others. Because geostatistical interpolation
requires a large number of samples in close proximity to one another to build a robust
semivariogram model, the interpolated maps often do not properly represent the in-field variability
due to the relatively large sample interval. An alternative approach is dense sampling (Oliver and
Frogbrook, 1998), which is more accurate but probably with higher cost.
Remote sensing (RS) has shown its potential for many precision-farming applications because it
can provide detailed pixel-by-pixel spectral information. A general concept for utilizing remote
sensing techniques in soil nutrient mapping as recommended by Moran et al. (1997) can be stated
as “Measurements of soil and crop properties at sample sites combined with multispectral imagery
could produce accurate, timely maps of soil and crop characteristics for defining precision
management units”. Agricultural remote sensing uses surface reflectance information in the visible
and near infrared (NIR) range. Past studies have shown that there are different sensitive regions in
the electromagnetic spectrum for different soil nutrient properties. It was found (Thomasson et al.,
2001) that the spectral regions from 400 to 800 nm and from 950 to 1500 nm are sensitive to soil
nutrient composition. The soil property correlation with reflectance varied from one field to the
other. Palacios-Orueta and Ustin (1998) found that total iron and organic matter (OM) content were
the main factors affecting spectral shape and concluded that levels of iron and organic matter could
be identified from Advanced Visible/Infrared Imaging Spectrometer (AVIRIS) images. Although
Precision Agriculture
751


---

the sensitive spectral region is valuable for soil nutrient identification and mapping using RS
image, the quest for such sensitive region remains a major task in RS research.
With advances in sensor technology in the past decade, the introduction of hyperspectral remote
sensing imagery (HRSI) to agriculture provides new opportunities for field level information
extraction, as well as for identifying sensitive regions (or significant bands in HRSI). Hyperspectral
imagery has many narrow bands, normally with a bandwidth of one to several nanometers, in the
same wavelength range as a conventional multispectral image (Richard and Jia, 1999). However,
an increase in the number of wavebands may not necessarily increase result accuracy due to the
high band-to-band correlation of HRSI. The huge data volume of HRSI can cause interpretation
problem such as the Hughes phenomenon (Hughes, 1968), which describes how the classification
accuracy decreases as data dimension increases when the number of training samples is limited.
When applying a supervised approach for soil nutrient property mapping, there are four issues
related to classification accuracy (Raudys and Pikelis, 1980). These issues, class separability,
training sample size, dimensionality, and classifier type, are common among all supervised
classification problems. For a given problem such as soil nutrient classification, limitation of
training sample size always exists due to the finite number of soil samples. Methods for
supervised classification based on estimation of training class statistics are limited to several
options such as the maximum likelihood (ML) classification method. When using HRSI for soil
nutrient classification, with the training sample size and classifier unchanged, it would be
advantageous to reduce the HRSI data dimension and increase training class separability in order
to increase classification accuracy.
Class separability can be represented by class statistical distance such as Bhattacharyya distance
(BD) and Jeffries-Matusita distance (Richard and Jia, 1999). For HRSI class separability
enhancement, Hsieh (1998) proposed the use of a spatial low pass filter (LPF). For dimension
reduction, the highly correlated HRSI neighboring image bands must be considered. It is possible
to do dimension reduction and feature extraction at the same time through data transformation such
as principal component transformation. Yao and Tian (2003) proposed an algorithm to do
selective principal component analysis based on genetic algorithms (GA-SPCA). The algorithm can
identify the significant image bands, reduce dimension, and extract image features in a cascade
two-step process.
The objective of this paper was to use aerial HRSI for soil nutrient zone mapping and significant
bands identification. The nutrient properties were potassium (K), organic matter, the Bray P1 for
the plant-available soil phosphorus (P1), and soil pH property. All these nutrient properties are
relatively stable in the field over years. Results using the HRSI based approach were also compared
with the interpolation based method.
Materials and methods
This study used two fields from the US Midwest region. One was the Gvillo field in Missouri
(2000) and the other was the Grein field in Illinois (2002) (Figure 1). The Gvillo field was 14.2
ha under soybean/corn rotation. The Grein field was 5 ha with the past two years in corn
production. Soil samples were taken in the early spring. A 25 m grid was used for both fields.
Details of the samplings are listed in Table1. For each field, all the sample numbers were randomly
mixed before lab analysis in order to avoid any systematic errors in analysis. The data was then split
into training and validation data sets for each field. The training data set simulated a 0.56 ha
sampling schema with a 75 m grid (Figure 1). All the other data was used as validation data.
ArcView was used to store all the data.
Based on the Illinois Agronomy Handbook (2002), differences of pH 0.2, P1 of 10, and K of 30
are reasonable to designate separate treatment. To quantify the training data, each nutrient property
within the training data was divided into three classes, representing low, medium, and high nutrient
752
Precision Agriculture


---

content. In addition to the required levels, an even distribution of samples for each class was also
considered for class definition (Table 2).
There were two aerial hyperspectral images acquired over bare soil for the two fields using the
RDACS/H3 pushbroom sensor from NASA/ITD Spectral Visions (Mao, 2000). The image
spectral range was from 471 to 826 nm. The Grein field had 60 bands with 6 nm spectral and 0.5
m spatial resolution. The Gvillo field had 120 bands with 3 nm spectral and 1 m spatial resolution.
All images were pre-processed and calibrated to apparent reflectance using ENVI (2000) with the
same procedure outlined in Yao et. al (2002). The procedure included image geometric distortion
correction, georeferencing, sensor noise calculation, and illumination calibration. Georeferencing
used the UTM coordinate system and the root-mean-square registration error was 1.09 and 3.09
pixels for the Grein and Gvillo field respectively.
Hyperspectral image feature extraction and classification
A low pass filter with 3 m and 5 m window size was applied to the Grein and Gvillo field
respectively for enhancing training class separability. The GA-SPCA algorithm was used for image
Precision Agriculture
753
 
 
a. Gvillo Field 
 
b. Grein field 
Figure1.Experiment field and soil sampling schema with training and validation data set indicated.
The plus sign is for training and the dot sign is for validation.
Table 1. Soil sampling details for the two fields.
Field
Num. samples
Sample size (m)
Num. cores
Train
Validation
GPS accuracy
Gvillo
202
1.0
8
19
183
Sub-meter
Grein
77
1.0
5
12
65
Centimeter
Table 2. Soil nutrient class range definition for the two fields.
Field
Gvillo
Grein
Class
Low
Medium
High
Low
Medium
High
K
0-200
200-240
240-400
0-230
230-260
260-400
OM
0-2.2
2.2-2.8
2.8-4
0-2.7
2.7-3
3-4
P1
0-30
30-45
45-120
0-24
24-38
38-50
pH
0-6.2
6.2-6.5
6.5-7.5
0-6.1
6.1-6.4
6.4-7


---

dimension reduction and feature extraction. The extracted features were principal component (PC)
image bands and were later used in ML classification for developing soil nutrient maps. The soil
training data was used in the above process. Image block sizes of 2 by 2 m and 5 by 5 m were used
at each sampling location for the Grein and Gvillo field respectively. For each block, all the pixels
within the block were averaged.
The GA-SPCA algorithm used selective principal component analysis that transformed only a
subset of the original image bands into PC bands. Each band subset was evaluated to see if it
included the most significant bands for a given soil nutrient property. Genetic algorithms were used
for the best bands selection. The transformation is given in Eq. 1.
DNspc = Hs x DNs
(1)
where DNs is the selected original image bands. DNspc is the transformed PC bands. Hs is the
transformation eigenvector. Feature selection was based on the low pass filtered Bhatta-charyya
distance (Eq. 2) in the PC image space, which was also the GA fitness function.
(2)
where f is the LPF window size; mi and mj are training class mean; Σi and Σj are the training class
covariance. For each soil nutrient property, two PC bands with the largest BD were extracted as
features for later ML supervised classification. All the above procedures were programmed and
done in ENVI/IDL (2000).
Block interpolation of soil nutrient. (Competing method)
The training data was also used to generate nutrient maps using the interpolation approach, which
was the current standard recommendation (IL, 2002). Because it was difficult to build a
semivariogram model for kriging, the inverse distance weighting (IDW) method was used for
interpolation. The interpolation was done in blocks with the block size equal to the image
processing block size. This is an interpolation and average process. For example, for a 2 by 2 m
block, 4 points were interpolated and averaged because the soil sample size was 1 m2. The block
IDW process was done in SURFER.
Result evaluation
The classification results were initially evaluated using type I classification errors with the
validation data. The type I error represents the probability of misclassification for a given nutrient
level, equal to the number of misclassifications divided by the true total population of that class.
Furthermore, each of the above methods classified the field into three-level zones for every nutrient
property. For each zone, the mean and standard deviation (STDEV) for the validation points within
the zone were calculated and compared.
Results and discussion
Table 3 shows the Grein field result. The overall validation data classification error of organic
matter and phosphorous is slightly less using the image-based approach than using the IDW
method. For the zone statistics, the mean class values indicate class can be adequately divided into
three levels for phosphorous, and pH for VRT implementation using hyperspectral imagery.
754
Precision Agriculture








Σ
Σ
Σ
+
Σ
+
−






Σ
+
Σ
−
=
−
2
/
1
2
/
1
1
2
/)
(
ln
2
1
)
(
2
)
(
8
1
j
i
j
i
j
i
j
i
t
j
i
m
m
m
m
f
BD
 i, j = 1,2,3 


---

Organic matter can only be divided into 2 classes with class mean within the low and medium
ranges defined in Table 2. The class standard deviation of phosphorous, organic matter, and low
pH class using hyperspectral imagery is less than that using IDW. For the Gvillo field (Table 4),
phosphorous classification error is less using hyperspectral imagery and the class of phosphorous
can also be differentiated. Organic matter can be narrowly divided into three classes. Although all
three class means are in the defined medium range (Table 2), the result is better than using IDW.
The low organic matter, low, and high phosphorous has less standard deviation than that from IDW.
The overall results suggested hyperspectral imagery would be more appropriate for organic matter
and phosphorous estimation and mapping than conventional IDW.
Figure 2 shows the selected bands from SPCA for Grein organic matter and phosphorous. It can
be seen that for organic matter, the significant bands are in the blue/green edge, from middle green
to middle red, and several NIR bands. Bands significant to phosphorous are 2 bands in blue, 3 in
green, 1 in red, and 5 in NIR. The selected bands for Gvillo share some similarity with Grein. The
selected phosphorous bands are similar, which are also spread across the wavelength range. The
selected organic matter bands for Gvillo are in the blue/green edge, red, and NIR.
Precision Agriculture
755
Table 3.Grein field,overall validation data Type I classification error (α) and zone statistics:mean
(standard deviation).
Grein 
IDW Interpolation
HSRI with GA-SPCA
Class
Low
Medium
High
α
Low
Medium
High
α
K
220 (14)
263 (39)
263 (29)
.54
244 (26)
265 (35)
261 (32)
.62
OM
N/A
2.8 (.27)
3.1 (.29)
.38
2.7 (.22)
2.7 (.22)
3.2 (.26)
.35
P1
25 (16)
34 (19)
44 (29)
.51
22 (6)
32 (16)
42 (10)
.46
pH
5.9(.26)
6.2 (.22)
6.4 (.12)
.38
5.7 (.25)
6.1 (.25)
6.3 (.18)
.55
Table 4.Gvillo field,overall validation data Type I classification error (α) and zone statistics:mean
(standard deviation).
Gvillo 
IDW Interpolation
HSRI with GA-SPCA
Class
Low
Medium
High
α
Low
Medium
High
α
K
217 (43)
232 (47)
318 (63)
.44
250 (58)
232 (50)
292 (74)
.55
OM
2.2 (.32)
2.6 (.34)
2.5 (.32)
.45
2.4 (.31)
2.5 (.38)
2.7 (.34)
.58
P1
27 (16)
37 (19)
50 (29)
.53
27 (13)
38 (21)
50 (20)
.44
pH
6.4 (.35)
6.4 (.42)
6.8 (.38)
.27
6.6 (.41)
6.8 (.31)
6.7 (.44)
.45


---

Conclusions
This paper explored using aerial hyperspectral imagery for soil nutrient mapping. To classify the
high dimensionality hyperspectral imagery, techniques for increasing soil nutrient property class
separability, dimension reduction, and feature extraction were used. The image-based result was
compared with the conventional inverse distance weighting interpolation method. Results showed
that using the hyperspectral imagery for phosphorous and organic matter mapping could be a better
approach than using the interpolation approach. The selected bands for each of the two properties,
while different for the two fields, are similar.
Acknowledgement
This material is based upon work supported by the Illinois Council for Food and Agricultural
Research under Award number IDACF 01-DS-3-1 AE and the University of Illinois. Any
opinions, findings, and conclusions or recommendations expressed in this publication are those of
the author(s) and do not necessarily reflect the views of the University of Illinois. The use of trade
names is only intended to provide specific information to the reader, and does not constitute
endorsement by the University of Illinois. The authors also would like to thank NASA/ITD Spectral
Visions Midwest for providing remote sensing image data.
References
ENVI, 2000. The Environment for Visualizing Images, User’s Guide. Research System Inc. Boulder, Colorado,
USA.
Hsieh, P.-F. 1998. Classification of high dimensional data. Ph.D. thesis, Purdue University, West Lafayette,
Indiana, USA.
Hughes, G. F. 1968. On the mean accuracy of statistical pattern recognition. IEEE Transactions on
Information Theory 14 55 - 63.
IL. 2002. Illinois Agronomy Handbook. University of Illinois at Urbana-Champaign, Urbana, IL, USA.
Mao, C. 2000. Hyperspectral focal plane scanning - an innovative approach to airborne and laboratory
pushbroom hyperspectral imaging. In: 2nd International Conference on Geospatial Information in
Agriculture and Forestry. Lake Buena Vista, Florida, USA. 1 424-428.
Moran, M., Inoue, Y., Barnes, E. M. 1997. Opportunities and limitations for image-based remote sensing in
precision crop management. Remote Sensing of Environment. 61(3) 319-346.
756
Precision Agriculture
0.1
400
500
600
700
800
900
Wavelength (nm)
P1
O
M
All
Figure 2.GA-SPCA selected significant bands for organic matter and phosphorous of Grein field.


---

Oliver, M. A., Frogbrook, Z. L. 1998. Sampling to estimate soil nutrients for precision agriculture.
Proceedings of the International Fertiliser Society. PO Box 4. York. YO32 5YS. UK. 417 36.
Palacios-Orueta, A., Ustin, S. L. 1998. Remote sensing of soil properties in the Santa Monica mountains I.
spectral analysis. Remote Sensing of Environment. 65(2) 170-183.
Raudys, S., Pikelis, V. 1980. On dimensionality, sample size, classification error, and complexity of
classification algorithm in pattern recognition. IEEE Transactions on Pattern Analysis and Machine
Intelligence PAMI-2 (2), 242 - 252.
Richard, J. A. and Jia, X. 1999. Remote Sensing Digital Image Analysis: An Introduction, 3rd ed. Berlin
Heidelberg, Germany, Springer-Verlag.
Thomasson, J. A., Sui, R., Cox, M. S., Al-Rajehy, A. 2001. Soil reflectance sensing for determining soil
properties in precision agriculture. Transactions of ASAE 44(6) 1445-1453.
Yao, H., Tian, L., Kaleita, A., Paulsen, M., and Singer, M. 2002. Using aerial hyperspectral imagery for various
crop growth information extraction. ASAE Paper No. 021076. ASAE, St. Joseph, MI, USA.
Yao, H., Tian, L. 2003. A genetic algorithm-based selective principal component analysis (GA-SPCA) method
for high dimensional data feature extraction. Accepted for publication in IEEE Transactions on
Geoscience and Remote Sensing.
Precision Agriculture
757
