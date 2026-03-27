# Pages 181-200

*Source: Hyperspectral & Multispectral Imaging for PA, pages 181-200*

Agronomy 2024, 14, 184
Figure 7. (e1–e10): The correlation matrix of RI, DI, SAVI, TVI, mSR, mNDI, NDVI, TBI-1, TBI-2,
TBI-3, and soil moisture content under 2—order differential.
174


---

Agronomy 2024, 14, 184
Table 4. Preferred spectral index wavelength combinations under various differential orders.
Differential Order
Spectral Index
Correlation
Coefﬁcient
Position of
Wavelength (i, j)/(nm)
Optimal Spectral
Index Combination
0
DI
0.647 **
747, 745
DI, SAVI, TVI, mSR,
TBI-3
RI
0.411 **
717, 720
NDVI
0.412 **
717, 720
SAVI
0.589 **
717, 720
TVI
0.659 **
759, 670
mSR
0.619 **
719, 718
mNDI
0.447 **
719, 718
TBI-1
0.376 **
758, 759
TBI-2
0.368 **
757, 717
TBI-3
0.711 **
747, 745
0.5
DI
0.726 **
690, 720
RI, SAVI, TBI-3, mNDI,
NDVI
RI
0.651 **
737, 748
NDVI
0.698 **
745, 737
SAVI
0.731 **
748, 737
TVI
0.682 **
757, 692
mSR
0.653 **
719, 717
mNDI
0.690 **
717, 720
TBI-1
0.648 **
720, 753
TBI-2
0.668 **
753, 696
TBI-3
0.737 **
737, 748
1
DI
0.719 **
731, 721
DI, NDVI, TBI-3,
mNDI, TVI
RI
0.688 **
673, 726
NDVI
0.722 **
711, 734
SAVI
0.716 **
726, 673
TVI
0.722 **
737, 696
mSR
0.713 **
721, 720
mNDI
0.763 **
757, 681
TBI-1
0.700 **
729, 690
TBI-2
0.628 **
700, 724
TBI-3
0.719 **
673, 726
1.5
DI
0.721 **
726, 700
mNDI, TVI, TBI-1,
NDVI, TBI-3
RI
0.689 **
676, 738
NDVI
0.736 **
688, 729
SAVI
0.721 **
726, 700
TVI
0.726 **
754, 708
mSR
0.721 **
692, 726
mNDI
0.766 **
740, 696
TBI-1
0.737 **
726, 700
TBI-2
0.671 **
726, 677
TBI-3
0.722 **
726, 700
2
DI
0.685 **
700, 726
TVI, NDVI, TBI-1, mSR,
mNDI
RI
0.669 **
694, 746
NDVI
0.729 **
727, 682
SAVI
0.685 **
726, 700
TVI
0.703 **
723, 714
mSR
0.718 **
700, 726
mNDI
0.762 **
755, 720
TBI-1
0.736 **
759, 694
TBI-2
0.698 **
675, 676
TBI-3
0.687 **
747, 737
‘**’ indicates that the correlation is signiﬁcant at 0.01.
175


---

Agronomy 2024, 14, 184
Table 5. Comparison of model prediction accuracy evaluation under different differential order.
Differential
Order
Evaluating
Indicator
BPNN
RF
SVM
Training Sets
Validation Set
Training Sets
Validation Sets
Training Set
Validation Set
0
R2
0.629
0.652
0.714
0.722
0.642
0.679
RMSE (g/kg)
0.007
0.027
0.005
0.006
0.006
0.006
MRE (%)
4.31
4.477
3.467
4.622
3.903
4.565
0.5
R2
0.652
0.693
0.838
0.725
0.678
0.695
RMSE (g/kg)
0.007
0.031
0.005
0.005
0.008
0.007
MRE (%)
3.42
11.76
3.765
3.116
4.552
4.887
1
R2
0.794
0.707
0.842
0.737
0.799
0.719
RMSE (g/kg)
0.007
0.029
0.006
0.007
0.02
0.029
MRE (%)
4.428
5.471
3.164
4.831
4.444
6.4
1.5
R2
0.878
0.759
0.912
0.792
0.906
0.772
RMSE (g/kg)
0.006
0.027
0.005
0.004
0.02
0.027
MRE (%)
3.674
3.176
2.891
2.780
2.988
3.974
2
R2
0.863
0.745
0.889
0.762
0.867
0.757
RMSE (g/kg)
0.02
0.007
0.006
0.004
0.02
0.026
MRE (%)
3.918
5.189
2.448
2.542
2.838
5.574
4. Discussion
In this study, the differential transform method is introduced for processing vegetation
canopy spectra, providing an advantageous technique for analyzing reﬂectance spectra.
This approach effectively addresses the challenge of multicollinearity inherent in high-
dimensional spectral data [47,48]. The employment of differential transform technology
signiﬁcantly impacts peak extraction in ﬁnely detailed spectra, thereby enhancing sensi-
tivity to spectral features and curves. This method facilitates baseline correction [49,50],
thereby intensifying the correlation between hyperspectral reﬂectance and SMC, subse-
quently enhancing inversion model accuracy [32,51]. As depicted in Figure 8, the highest
accuracy is observed with 1.5-order processing. Consequently, the fractional order differen-
tial algorithm demonstrates superior capability in extracting SMC-relevant spectral data
from hyperspectral spectrometers when compared to integer-order derivatives. Never-
theless, with increasing differential orders, background noise gradually diminishes while
high-frequency noise progressively ampliﬁes. This phenomenon concurrently leads to a
reduction in potential sensitive information within reﬂectivity data, consequently lowering
the signal-to-noise ratio of spectral information, thereby affecting model accuracy [52].
Table 4 displays the model results, indicating that the accuracy of certain fractional differ-
ential models surpasses that of raw spectral data, as well as ﬁrst and second derivatives.
Notably, accurate prediction models often cannot be established solely with raw spectral
reﬂectance data. This underscores the foundational rationale behind employing spectral
preprocessing for robust spectral data analysis.
The optimal band combination algorithm effectively addresses wavelength interac-
tions within band combinations and handles the overlapping absorption of soil compo-
nents [53]. This method has found application in numerous studies [54,55]. In the context of
this study, ﬁve optimal spectral indices were selected from a pool of ten spectral indices. The
varying maximum R2 values derived from these optimal spectral indices under different
fractional order differential transformations (Table 4) reveal dissimilar correlations between
SMC and the spectral indexes. This disparity indicates variations in the ten spectral indices’
propensity to correlate with SMC. Within the 1.5-order reﬂectivity context, the mNDI index
excels, exhibiting a peak R2 value of 0.766. Selecting the ideal spectral index and processing
all spectral data are typically formidable tasks [23]. This underscores the advantage of
spectral index combinations. Additionally, the methodology enhances modeling accuracy
by extracting information-rich bands while eliminating irrelevant predictors, a contrast to
full-spectrum data. The optimal spectral indices, constructed through band screening across
the entire spectrum, encapsulate more meaningful information linked to SMC. Among the
50 spectral indices spanning 0–2 orders, 25 corresponding bands are positioned within the
176


---

Agronomy 2024, 14, 184
red or near-infrared domains. As SMC considerably inﬂuences chlorophyll content, canopy
chlorophyll indirectly reﬂects SMC [11]. The red edge band exhibits robust chlorophyll
absorption and leaf reﬂection into the near-infrared, thus rendering it the fastest-growing
region in green plant reﬂectance and a pivotal indicator of plant physiological traits [52].
The red edge band accommodates over 80% of plant physiochemical parameters’ spectral
information [56]. Hierarchical differential processing not only ﬁlters background noise
but also preserves the red edge band’s capacity to describe plant physiochemical param-
eters. As such, the band combinations sieved under each differential order in this study
demonstrate a substantial correlation with SMC, primarily inhabiting the 670–760 nm range,
corroborating prior research outcomes [57].
In this study, the optimal spectral index combinations for each order were chosen as
input data, and three machine learning methods—SVM, RF and BPNN—were employed to
construct SMC prediction models. Among these methods, the RF-based SMC prediction
model exhibited the highest accuracy. This outcome underscores RF’s robust capability to
extract canopy chlorophyll-associated information from spectral reﬂectance data, conse-
quently enhancing SMC inversion accuracy. The robustness of the RF algorithm, marked
by its strong anti-interference and anti-overﬁtting attributes, alongside its high tolerance
to background noise and outliers, renders it particularly adept at addressing nonlinear
problems [58]. This conclusion aligns with the ﬁndings of Eyo et al. in their SMC inversion
study [59]. BPNN stands as one of the most extensively employed neural network architec-
tures. Through iterative adjustments of the network’s interneuron weights, the algorithm
minimizes the discrepancy between ﬁnal output and anticipated results [60]. Yet, the inher-
ent limitations of the BPNN algorithm, such as convergence into local extremes, weight
converging to local minima, and sluggish convergence speed, tend to impede the accuracy
and generalization capacity of neural network models [42]. In this study, the accuracy of
the BPNN model was inferior to that of RF. This discrepancy might have arisen from the
relatively limited sample size and the extensive model training iterations, contributing to
a reduction in model precision and generalization capability [44]. When compared to RF
and BPNN, the predictive efﬁcacy of the SVM model on SMC was less impressive. This
could potentially be attributed to SVM’s limited anti-interference capacity and constraints
stemming from parameter selection, including kernel functions and penalty factors [61].
Currently, substantial progress has been achieved in developing models for crop at-
tributes such as leaf area index (LAI), biomass, nitrogen content, and chlorophyll content
employing hyperspectral data [62–65]. However, the commonly employed ground-based
hyperspectral data can solely be collected at speciﬁc locations, limiting their widespread ap-
plication. The ﬁndings of this investigation reveal that optimal accuracy can be attained by
utilizing a 1.5-order optimal spectral index combination as input variables and employing
RF to construct a soil moisture content (SMC) prediction model. These ﬁndings necessi-
tate validation and reﬁnement through experimentation across varied regions, scales, and
crop varieties. Such extensive validation ensures the model’s adaptability and estimation
precision, serving as a foundation for SMC prediction through diverse remote sensing
techniques, including multispectral and UAV hyperspectral data. Furthermore, there exists
an avenue for exploring fractional differential transformation of hyperspectral reﬂectance.
This study employed a step size of 0.5 for fractional order differentiation, which may
result in relatively lower accuracy in processing high-spectral information and weaker
details in data handling compared to a smaller step size, with a relatively modest com-
pensatory effect. Additionally, the selection of a ﬁxed band in the construction of the
three-dimensional spectral index had a certain impact on modeling accuracy. This step lays
the groundwork for subsequent fractional order differentiation with a smaller step size.
Moreover, this study provides a scientiﬁc basis for the rapid and accurate determination of
soil moisture content during the crop growing season.
177


---

Agronomy 2024, 14, 184
Figure 8. Model evaluation results. (a1–a5) is the 0–2−order soil moisture content prediction model
constructed by the BPNN method; (b1–b5) are the results of the 0–2−order soil moisture content
prediction model constructed by the SVM method. (c1–c5) are the results of the 0–2−order soil
moisture content prediction model constructed by the RF method.
178


---

Agronomy 2024, 14, 184
5. Conclusions
In this study, the SMC at the ﬂowering stage was taken as the research object, and the
SMC and canopy hyperspectral reﬂectance data were measured. The original hyperspectral
reﬂectance data were processed by 0–2-order fractional differential, and the band-by-band
spectral index was calculated. The correlation matrix method was used to extract the
optimal wavelength combination for different order spectral index construction. Finally,
based on the optimal spectral index of each order and three machine learning models,
namely SVM, RF and BPNN, the SMC prediction model was constructed. The conclusions
are as follows:
(1)
Compared with the original hyperspectral reﬂectance data, the correlation between
the optimal spectral index of each order extracted after fractional differential transfor-
mation and SMC was signiﬁcantly improved. The average value of the correlation
coefﬁcient between each spectral index and SMC under the 1.5-order treatment was
0.380% higher than that of the original spectral index. Among them, mNDI showed
the highest correlation, with a correlation coefﬁcient of 0.766.
(2)
When the modeling method is the same, and the input variables are different, the
accuracy of the SMC prediction model is as follows: 1.5 order > 2.0 order > 1.0 order >
0.5 order > original order. When the input variables are the same and the modeling
method changes, the accuracy of the SMC prediction model is as follows: RF > SVM
> BPNN. A comprehensive comparison of the model’s evaluation indicators shows
that the 1.5-order differential and RF methods are the optimal differential order and
optimal model construction methods in this study, respectively. The R2 of the optimal
SMC estimation model modeling set and validation set are 0.912 and 0.792, the RMSE
is 0.00507 and 0.00393, and the MRE is 2.3901% and 2.3802%.
Author Contributions: W.L.: Methodology, Formal analysis, Writing—original draft, Visualization.
X.L. and Z.T.: Methodology, Software. X.W. and X.H.: Data curation, Writing—review and editing,
Formal analysis. Y.X.: Supervision, Writing—review and editing, Funding acquisition. M.C., Y.D.,
L.M., S.W., H.S., Y.Z. and Z.L.: Data curation. F.Z.: Supervision, Project administration. All authors
have read and agreed to the published version of the manuscript.
Funding: This work was supported by the National Natural Science Foundation of China: No. 52179045.
Data Availability Statement: Data are contained within the article.
Conﬂicts of Interest: The authors declare that they have no known competing ﬁnancial interests or
personal relationships that could have appeared to inﬂuence the work reported in this paper.
References
1.
Wu, F.; Geng, Y.; Zhang, Y.Q.; Ji, C.X.; Chen, Y.F.; Sun, L.; Xie, W.; Ali, T.; Fujita, T. Assessing sustainability of soybean supply in
China: Evidence from provincial production and trade data. J. Clean. Prod. 2020, 244, 119006. [CrossRef]
2.
Sfechis, S.; Vidican, R.; Rotar, I.; Stoian, V. Inﬂuence of mineral fertilization and zeolite on soybean productivity elements in
climatic conditions from ARDS Turda. Bull. Univ. Agric. Sci. Vet. Med. Cluj-Napoca Agric. 2014, 71, 108771. [CrossRef] [PubMed]
3.
Wu, Y.S.; Wang, E.L.; Gong, W.Z.; Xu, L.; Zhao, Z.G.; He, D.; Yang, F.; Wang, X.C.; Yong, T.W.; Liu, J.; et al. Soybean yield
variations and the potential of intercropping to increase production in China. Field Crops Res. 2023, 291, 108771. [CrossRef]
4.
Jirayucharoensak, R.; Khuenpet, K.; Jittanit, W.; Sirisansaneeyakul, S. Physical and chemical properties of powder produced from
spray drying of inulin component extracted from Jerusalem artichoke tuber powder. Dry. Technol. 2019, 37, 1215–1227. [CrossRef]
5.
Guo, S.; Xu, J. Development Status and Existing Problems of Soybean Food Industry in China. J. Food Sci. Technol. 2023, 41, 1–8.
[CrossRef]
6.
Liu, J.; Zhu, L.J.; Zhang, K.; Wang, X.M.; Wang, L.W.; Gao, X.N. Effects of Drought Stress/Rewatering on Photosynthetic
Characteristics and Yieldof Soybean at Different Growth Stages. Ecol. Environ. Sci. 2022, 31, 286–296. [CrossRef]
7.
Poudel, S.; Vennam, R.R.; Shrestha, A.; Reddy, K.R.; Wijewardane, N.K.; Reddy, K.N.; Bheemanahalli, R. Resilience of soybean
cultivars to drought stress during ﬂowering and early-seed setting stages. Sci. Rep. 2023, 13, 1277. [CrossRef]
8.
Li, S.N.; Zhang, L.; Ma, R.; Yan, M.; Tian, X.J. Improved ET assimilation through incorporating SMAP soil moisture observations
using a coupled process model: A study of U.S. arid and semiarid regions. J. Hydrol. 2020, 590, 125402. [CrossRef]
9.
Zhou, Q.W.; Zhu, A.X.; Yan, W.H.; Sun, Z.Y. Impacts of forestland vegetation restoration on soil moisture content in humid karst
region: A case study on a limestone slope. Ecol. Eng. 2022, 180, 106648. [CrossRef]
179


---

Agronomy 2024, 14, 184
10.
Kelly, B.C.O.; Sivakumar, V. Water Content Determinations for Peat and Other Organic Soils Using the Oven-Drying Method.
Dry. Technol. 2014, 32, 631–643. [CrossRef]
11.
Crusiol, L.G.T.; Nanni, M.R.; Furlanetto, R.H.; Sibaldelli, R.N.R.; Sun, L.; Gonçalves, S.L.; Foloni, J.S.S.; Mertz-Henning, L.M.;
Nepomuceno, A.L.; Neumaier, N.; et al. Assessing the sensitive spectral bands for soybean water status monitoring and soil
moisture prediction using leaf-based hyperspectral reﬂectance. Agric. Water Manag. 2023, 277, 108089. [CrossRef]
12.
Zai, S.M.; Gao, Y.N.; Wu, F.; Chu, Y.C.; Liu, S.D. Rapid determination of soil moisture based on the principle of spectrophotometry.
Water Sav. Irrig. 2021, 1, 1–6.
13.
Cao, Q.; Song, X.D.; Wu, H.Y.; Zhang, G.L.; Yang, S.H. Determination of Basic Parameters of Soil Moisture by Using Ground-
Penetrating Radar Ground Wave Method in Red Soil Region of South China. Chin. J. Soil Sci. 2020, 51, 332–342.
14.
Zreda, M.; Shuttleworth, W.J.; Zeng, X.; Zweck, C.; Desilets, D.; Franz, T.; Rosolem, R. COSMOS: The cosmic-ray soil moisture
observing system. Hydrol. Earth Syst. Sci. 2012, 16, 4079–4099. [CrossRef]
15.
Medhat, M.E. Application of gamma-ray transmission method for study the properties of cultivated soil. Ann. Nucl. Energy 2012,
40, 53–59. [CrossRef]
16.
Dai, J.J.; Zhang, X.P.; Lv, D.Q.; Luo, Z.D.; He, X.G. Dynamics of Soil Water in Cinnamomum camphora Forest in the Red Soil Hilly
Region of South China. Res. Soil Water Conserv. 2019, 26, 123–131.
17.
Yang, C.C.H.; Yang, L.; Zhang, L.; Zhou, C.H. Soil organic matter mapping using INLA-SPDE with remote sensing based soil
moisture indices and Fourier transforms decomposed variables. Geoderma 2023, 437, 116571. [CrossRef]
18.
Feng, S.J.; Qiu, J.X.; Crow, W.T.; Mo, X.G.; Liu, S.X.; Wang, S.; Gao, L.; Wang, X.H.; Chen, S. Improved estimation of vegetation
water content and its impact on L-band soil moisture retrieval over cropland. J. Hydrol. 2023, 617, 129015. [CrossRef]
19.
Solgi, S.; Ahmadi, S.H.; Seidel, S.J. Remote sensing of canopy water status of the irrigated winter wheat ﬁelds and the paired
anomaly analyses on the spectral vegetation indices and grain yields. Agric. Water Manag. 2023, 280, 108226. [CrossRef]
20.
Li, W.; Li, D.; Liu, S.Y.; Baret, F.; Ma, Z.Y.; He, C.; Warner, T.A.; Guo, C.L.; Cheng, T.; Zhu, Y.; et al. RSARE: A physically-based
vegetation index for estimating wheat green LAI to mitigate the impact of leaf chlorophyll content and residue-soil background.
ISPRS J. Photogramm. Remote Sens. 2023, 200, 138–152. [CrossRef]
21.
Wen, P.F.; Meng, Y.; Gao, C.K.; Guan, X.K.; Wang, T.C.; Feng, W. Field Identiﬁcation of Drought Tolerant Wheat Genotypes Using
Canopy Vegetation Indices Instead of Plant Physiological and Biochemical Traits. SSRN Electron. J. 2022, 154, 110781. [CrossRef]
22.
Jahromi, M.N.; Zand-Parsa, S.; Razzaghi, F.; Jamshidi, S.; Didari, S.; Doosthosseini, A.; Pourghasemi, H.R. Developing machine
learning models for wheat yield prediction using ground-based data; satellite-based actual evapotranspiration and vegetation
indices. Eur. J. Agron. 2023, 146, 126820. [CrossRef]
23.
Gouvêa, D.S.; Marenco, R.A. Is a reduction in stomatal conductance the main strategy of Garcinia brasiliensis (Clusiaceae) to deal
with water stress? Theor. Exp. Plant Physiol. 2018, 30, 321–333. [CrossRef]
24.
Sobrino, J.A.; Franch, B.; Mattar, C.; Jiménez-Muñoz, J.C.; Corbari, C. A method to estimate soil moisture from Airborne
Hyperspectral Scanner (AHS) and ASTER data: Application to SEN2FLEX and SEN3EXP campaigns. Remote Sens. Environ. 2012,
117, 415–428. [CrossRef]
25.
Panigrahi, N.; Das, B.S. Canopy Spectral Reﬂectance as a Predictor of Soil Water Potential in Rice. Water Resour. Res. 2018, 54,
2544–2560. [CrossRef]
26.
He, L.; Liu, M.R.; Zhang, S.H.; Guan, H.W.; Wang, C.Y.; Feng, W.; Guo, T.C. Remote estimation of leaf water concentration in
winter wheat under different nitrogen treatments and plant growth stages. Precis. Agric. 2023, 24, 986–1013. [CrossRef]
27.
Gutierrez, M.; Reynolds, M.P.; Klatt, A.R. Association of water spectral indices with plant and soil water relations in contrasting
wheat genotypes. J. Exp. Bot. 2010, 61, 3291–3303. [CrossRef] [PubMed]
28.
Wei, Y.L.; Li, X.L.; He, Y. Generalisation of tea moisture content models based on VNIR spectra subjected to fractional differential
treatment. Biosyst. Eng. 2021, 205, 174–186. [CrossRef]
29.
Leyden, K.; Goodwine, B. Fractional-order system identiﬁcation for health monitoring. Nonlinear Dyn. 2018, 92, 1317–1334.
[CrossRef]
30.
Shiri, B.; Baleanu, D. System of fractional differential algebraic equations with applications. Chaos Soliton Fractals 2019, 120,
203–212. [CrossRef]
31.
Hong, Y.S.; Liu, Y.L.; Chen, Y.Y.; Liu, Y.F.; Yu, L.; Liu, Y.; Cheng, H. Application of fractional-order derivative in the quantitative
estimation of soil organic matter content through visible and near-infrared spectroscopy. Geoderma 2019, 337, 758–769. [CrossRef]
32.
Wang, Z.; Zhang, X.; Zhang, F.; Chan, N.W.; Kung, H.; Liu, S.H.; Deng, L.F. Estimation of soil salt content using machine learning
techniques based on remote-sensing fractional derivatives; a case study in the Ebinur Lake Wetland National Nature Reserve,
Northwest China. Ecol. Indic. 2020, 119, 106869. [CrossRef]
33.
Tang, Z.J.; Guo, J.J.; Xiang, Y.Z.; Lu, X.H.; Wang, Q.; Wang, H.D.; Cheng, M.H.; Wang, H.; Wang, X.; An, J.Q.; et al. Estimation
of Leaf Area Index and Above-Ground Biomass of Winter Wheat Based on Optimal Spectral Index. Agronomy 2022, 12, 1729.
[CrossRef]
34.
Wijata, A.M.; Foulon, M.-F.; Bobichon, Y.; Vitulli, R.; Celesti, M.; Camarero, R.; Di Cosimo, G.; Gascon, F.; Longépé, N.; Nieke, J.;
et al. Taking Artiﬁcial Intelligence Into Space Through Objective Selection of Hyperspectral Earth Observation Applications: To
bring the “brain” close to the “eyes” of satellite missions. IEEE Geosci. Remote Sens. Mag. 2023, 11, 10–39. [CrossRef]
35.
Sinhal, A.; Verma, B.A. Distribution Based Approach of Outlier Removal for Software Effort Data. Int. J. Comput. Appl. 2013, 74,
24–28. [CrossRef]
180


---

Agronomy 2024, 14, 184
36.
Kumar, V.; Sharma, A.; Bhardwaj, R.; Thukral, A.K. Comparison of different reﬂectance indices for vegetation analysis using
Landsat-TM data. Remote Sens. Appl. Soc. Environ. 2018, 12, 70–77. [CrossRef]
37.
Liang, T.G.; Yang, S.X.; Feng, Q.S.; Liu, B.K.; Zhang, R.P.; Huang, X.D.; Xie, H.J. Multi-factor modeling of above-ground biomass in
alpine grassland: A case study in the Three-River Headwaters Region. China. Remote Sens. Environ. 2016, 186, 164–172. [CrossRef]
38.
Lao, C.C.; Chen, J.Y.; Zhang, Z.T.; Chen, Y.W.; Ma, Y.; Chen, H.R.; Gu, X.B.; Ning, J.F.; Jin, J.M.; Li, X.W. Predicting the contents of
soil salt and major water-soluble ions with fractional-order derivative spectral indices and variable selection. Comput. Electron.
Agric. 2021, 182, 106031. [CrossRef]
39.
Bala, M.; Singh, M. Non destructive estimation of total phenol and crude ﬁber content in intact seeds of rapeseed-mustard using
FTNIR. Ind. Crops Prod. 2013, 42, 357–362. [CrossRef]
40.
Wei, Y.; Bao, Y. Nondestructive Detection Method in Soybean Moisture Content Based on BP Neural Network. J. Agr. Mech. Res.
2007, 2, 126–129.
41.
Lin, H.; Liang, L.; Zhang, L.P.; Du, P. Wheat leaf area index inversion with hyperspectral remote sensing based on support vector
regression algorithm. Nongye Gongcheng Xuebao/Trans. Chin. Soc. Agric. Eng. 2013, 29, 139–146.
42.
Atteh, E. The Nature of Mathematics Education; The Issue of Learning Theories and Classroom Practice. Asian J. Educ. Soc. Stud.
2020, 10, 42–49. [CrossRef]
43.
Velis, C.A.; Wilson, D.C.; Gavish, Y.; Grimes, S.M.; Whiteman, A. Socio-economic development drives solid waste management
performance in cities: A global analysis using machine learning. Sci. Total Environ. 2023, 872, 161913. [CrossRef] [PubMed]
44.
Fang, K.N.; Wu, J.B.; Zhu, J.P.; Bang, C.N. A review of technologies on random forests. J. Stat. Inf. 2011, 26, 32–38. [CrossRef]
45.
Chen, D.S.; Zhang, F.; Tan, M.L.; Chan, N.W.; Shi, J.C.; Liu, C.J.; Wang, W.W. Improved Na+ estimation from hyperspectral data of
saline vegetation by machine learning. Comput. Electron. Agric. 2022, 196, 106862. [CrossRef]
46.
Liu, N.; Xing, Z.Z.; Zhao, R.M.; Qiao, L.; Li, M.N.; Liu, G.; Sun, H. Analysis of chlorophyll concentration in potato crop by
coupling continuous wavelet transform and spectral variable optimization. Remote Sens. 2020, 12, 2826. [CrossRef]
47.
Song, S.; Song, X.N.; Tejado, B.I. Adaptive projective synchronization for time-delayed fractional-order neural networks with
uncertain parameters and its application in secure communications. Trans. Inst. Meas. Control. 2018, 40, 3078–3087. [CrossRef]
48.
Guo, L.; Chen, Y.Y.; Shi, T.Z.; Zhao, C.; Liu, Y.L.; Wang, S.Q.; Zhang, H.T. Exploring the role of the spatial characteristics of visible
and near-infrared reﬂectance in predicting soil organic carbon density. ISPRS Int. J. Geo-Inf. 2017, 6, 308. [CrossRef]
49.
Zhang, Z.P.; Ding, J.L.; Wang, J.Z.; Ge, X.Y. Prediction of soil organic matter in northwestern China using fractional-order
derivative spectroscopy and modiﬁed normalized difference indices. Catena 2020, 185, 104257. [CrossRef]
50.
Zhang, Z.P.; Ding, J.L.; Zhu, C.M.; Wang, J.Z.; Ma, G.L.; Ge, X.Y.; Li, Z.S.; Han, L.J. Strategies for the efﬁcient estimation of
soil organic matter in salt-affected soils through Vis-NIR spectroscopy: Optimal band combination algorithm and spectral
degradation. Geoderma 2021, 382, 114729. [CrossRef]
51.
Hong, Y.S.; Guo, L.; Chen, S.C.; Linderman, M.; Mouazen, A.M.; Yu, L.; Chen, Y.Y.; Liu, Y.L.; Liu, Y.F.; Cheng, H.; et al. Exploring
the potential of airborne hyperspectral image for estimating topsoil organic carbon: Effects of fractional-order derivative and
optimal band combination algorithm. Geoderma 2020, 365, 114228. [CrossRef]
52.
Berger, K.; Verrelst, J.; Féret, J.B.; Wang, Z.H.; Wocher, M.; Strathmann, M.; Danner, M.; Mauser, W.; Hank, T. Crop nitrogen
monitoring: Recent progress and principal developments in the context of imaging spectroscopy missions. Remote Sens. Environ.
2020, 242, 111758. [CrossRef]
53.
Norris, C.E.; Quideau, S.A.; Landhäusser, S.M.; Drozdowski, B.; Hogg, K.E.; Oh, S.W. Assessing structural and functional
indicators of soil nitrogen availability in reclaimed forest ecosystems using15N-labelled aspen litter. Can. J. Soil Sci. 2018, 98,
357–368. [CrossRef]
54.
Taghizadeh-mehrjardi, R.; Toomanian, N.; Khavaninzadeh, A.R.; Jafari, A.; Triantaﬁlis, J. Predicting and mapping of soil particle-
size fractions with adaptive neuro-fuzzy inference and ant colony optimization in central Iran. Eur. J. Soil Sci. 2016, 67, 707–725.
[CrossRef]
55.
Li, X.H.; Li, J.G. Comparative Analysis for Grey Relation Estimation Models of Soil Organic Matter based on Hyperspectral Data.
IOP Conf. Ser. Earth Environ. Sci. 2021, 820, 012002. [CrossRef]
56.
Lu, J.S.; Eitel, J.U.H.; Engels, M.; Zhu, J.; Ma, Y.; Liao, F.; Zheng, H.B.; Wang, X.; Yao, X.; Cheng, T.; et al. Improving Unmanned
Aerial Vehicle (UAV) remote sensing of rice plant potassium accumulation by fusing spectral and textural information. Int. J.
Appl. Earth Obs. Geoinf. 2021, 104, 102592. [CrossRef]
57.
Luo, Y.; Lyu, M.-Z.; Chen, J.-B.; Spanos, P.D. Equation governing the probability density evolution of multi-dimensional linear
fractional differential systems subject to Gaussian white noise. Theor. Appl. Mech. Lett. 2023, 13, 100436. [CrossRef]
58.
Fu, Z.P.; Jiang, J.; Gao, Y.; Krienke, B.; Wang, M.; Zhong, K.T.; Cao, Q.; Tian, Y.C.; Zhu, Y.; Cao, W.X.; et al. Wheat growth
monitoring and yield estimation based on multi-rotor unmanned aerial vehicle. Remote Sens. 2020, 12, 508. [CrossRef]
59.
Eyo, E.U.; Abbey, S.J.; Lawrence, T.T.; Tetteh, F.K. Improved prediction of clay soil expansion using machine learning algorithms
and meta-heuristic dichotomous ensemble classiﬁers. Geosci. Front. 2022, 13, 101296. [CrossRef]
60.
Chen, Y.F.; Hou, F.H.; Dong, S.H.; Guo, L.Y.; Xia, T.Y.; He, G.Y. Reliability evaluation of corroded pipeline under combined
loadings based on back propagation neural network method. Ocean Eng. 2022, 262, 111910. [CrossRef]
61.
Dai, Y.M.; Zhao, P. A hybrid load forecasting model based on support vector machine with intelligent methods for feature
selection and parameter optimization. Appl. Energy 2020, 279, 115332. [CrossRef]
181


---

Agronomy 2024, 14, 184
62.
Croft, H.; Arabian, J.; Chen, J.M.; Shang, J.L.; Liu, J.G. Mapping within-ﬁeld leaf chlorophyll content in agricultural crops for
nitrogen management using Landsat-8 imagery. Precis. Agric. 2020, 21, 856–880. [CrossRef]
63.
Raya-Sereno, M.D.; Ortiz-Monasterio, J.I.; Alonso-Ayuso, M.; Rodrigues, F.A.; Rodríguez, A.A.; González-Perez, L.; Quemada, M.
High-resolution airborne hyperspectral imagery for assessing yield; biomass; grain N concentration; and N output in spring
wheat. Remote Sens. 2021, 13, 1373. [CrossRef]
64.
Moharana, S.; Dutta, S. Spatial variability of chlorophyll and nitrogen content of rice from hyperspectral imagery. ISPRS J.
Photogramm. Remote Sens. 2016, 122, 17–29. [CrossRef]
65.
Wang, C.Y.; Fu, J.X.; Yao, K.; Xue, K.; Xu, K.X.; Pang, X. Acridine-based ﬂuorescence chemosensors for selective sensing of Fe3+
and Ni2+ ions. Spectrochim. Acta-Part A Mol. Biomol. Spectrosc. 2018, 199, 403–411. [CrossRef]
Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
182


---

Citation: Zhao, D.; Cao, Y.; Li, J.; Cao,
Q.; Li, J.; Guo, F.; Feng, S.; Xu, T. Early
Detection of Rice Leaf Blast Disease
Using Unmanned Aerial Vehicle
Remote Sensing: A Novel Approach
Integrating a New Spectral
Vegetation Index and Machine
Learning. Agronomy 2024, 14, 602.
https://doi.org/10.3390/
agronomy14030602
Academic Editor: Yanbo Huang
Received: 17 February 2024
Revised: 8 March 2024
Accepted: 15 March 2024
Published: 17 March 2024
Copyright:
© 2024 by the authors.
Licensee MDPI, Basel, Switzerland.
This article is an open access article
distributed
under
the
terms
and
conditions of the Creative Commons
Attribution (CC BY) license (https://
creativecommons.org/licenses/by/
4.0/).
agronomy
Article
Early Detection of Rice Leaf Blast Disease Using Unmanned
Aerial Vehicle Remote Sensing: A Novel Approach Integrating
a New Spectral Vegetation Index and Machine Learning
Dongxue Zhao 1, Yingli Cao 1,2, Jinpeng Li 1, Qiang Cao 1, Jinxuan Li 1, Fuxu Guo 1, Shuai Feng 1,2 and Tongyu Xu 1,2,*
1
College of Information and Electrical Engineering, Shenyang Agricultural University,
Shenyang 110866, China; zhaodx@stu.syau.edu.cn (D.Z.); caoyingli@syau.edu.cn (Y.C.);
lijipeng@stu.syau.edu.cn (J.L.); caoqiang@stu.syau.edu.cn (Q.C.); lijinxuan@stu.syau.edu.cn (J.L.);
guofuxu@stu.syau.edu.cn (F.G.); fengshuai@syau.edu.cn (S.F.)
2
Liaoning Key Laboratory of Intelligent Agricultural Technology, Shenyang 110866, China
*
Correspondence: xutongyu@syau.edu.cn
Abstract: Leaf blast is recognized as one of the most devastating diseases affecting rice production
in the world, seriously threatening rice yield. Therefore, early detection of leaf blast is extremely
important to limit the spread and propagation of the disease. In this study, a leaf blast-speciﬁc spectral
vegetation index RBVI = 9.78(R816 −R724) −2.08(ρ736/R724) was designed to qualitatively detect
the level of leaf blast disease in the canopy of a ﬁeld and to improve the accuracy of early detection of
leaf blast by remote sensing by unmanned aerial vehicle. Stacking integrated learning, AdaBoost,
and SVM were used to compare and analyze the performance of the RBVI and traditional vegetation
index for early detection of leaf blast. The results showed that the stacking model constructed based
on the RBVI spectral index had the highest detection accuracy (OA: 95.9%, Kappa: 93.8%). Compared
to stacking, the detection accuracy of the SVM and AdaBoost models constructed based on the RBVI
is slightly degraded. Compared with conventional SVIs, the RBVI had higher accuracy in its ability
to qualitatively detect leaf blast in the ﬁeld. The leaf blast-speciﬁc spectral index RBVI proposed in
this study can more effectively improve the accuracy of UAV remote sensing for early detection of
rice leaf blast in the ﬁeld and make up for the shortcomings of UAV hyperspectral detection, which is
susceptible to interference by environmental factors. The results of this study can provide a simple
and effective method for ﬁeld management and timely control of the disease.
Keywords: rice; leaf blast; UAV remote sensing; hyperspectral; spectral vegetation index
1. Introduction
Rice is one of the most important food crops in the world and is the main food
ration for nearly half of the world’s population [1,2]. However, with the change in global
climate, the outbreak of rice diseases has been exacerbated by the frequent occurrence
of abnormal weather, such as typhoons and heavy rains. Leaf blast, caused by the rice
blast fungus, is considered the most infectious and destructive fungal disease in the major
rice-growing regions of the world [3]. Under cloudy and rainy weather conditions, leaf
blast can break out throughout rice’s growth and development period and spread quickly,
and pathogenicity is strong. At the same time, leaf blast disease develops in rice leaves,
causing serious damage to leaf tissue cells, reducing photosynthesis in rice plants, and
affecting rice growth and development. Disease fungi can form conidia between 10 and
35 ◦C (25–28 ◦C is optimal) and spread rapidly between plants by air and water currents,
invading rice plants and spreading to neighboring cell tissues, causing disease in rice
plants [4]. Under normal circumstances, leaf blast reduces rice yield by 10–30%. And under
favorable climatic conditions, it will lead to 90–100% yield loss in rice [5]. In addition to
causing yield loss, leaf blast can also jeopardize the natural environment. The application
Agronomy 2024, 14, 602. https://doi.org/10.3390/agronomy14030602
https://www.mdpi.com/journal/agronomy
183


---

Agronomy 2024, 14, 602
of deleterious agents after leaf blast is the main measure to control the further spread of the
disease. However, excessive or indiscriminate application of disease control agents will
not only lead to plant damage but also more likely to lead to the pollution of the natural
environment (e.g., water and soil) in the ﬁeld, and the misuse of agents will also increase
the production cost of farmers. Therefore, there is an urgent need for a rapid, efﬁcient, and
large-scale detection tool for the precise detection and control of rice leaf blast.
Accurate early detection of diseases in the ﬁeld environment is an important measure
to prevent and control large-scale outbreaks of rice leaf blast, as well as a key link to
reducing the abuse of pharmaceuticals and avoiding environmental pollution. Up to now,
the early detection of crop diseases has been mainly carried out by visual hand inspection.
This method relies heavily on experienced plant protection staff to conduct visual ﬁeld site
inspections or ﬁeld sampling. This method has high accuracy and reliability. However,
it needs to consume a lot of human and material resources. Another method with high
accuracy is the biochemical detection (polymerase chain reaction) method. However, this in-
house method requires more specialized knowledge and sophisticated testing instruments.
It is difﬁcult to meet the current requirements for efﬁcient and accurate early detection
and control of rice diseases. At the same time, both of these methods suffer from the
inability to detect large crop areas rapidly. In recent years, many researchers have gradually
favored remote sensing technology as an emerging crop detection technology [6,7]. At the
same time, the technology is one of the few detection means that can rapidly obtain crop
growth and development information over a large area [8]. Many studies have shown that
remote sensing technology has good potential for application in several crop information
detection ﬁelds, such as crop nutrition detection, growth detection, and disease detection.
In disease detection, hyperspectral remote sensing technology can effectively distinguish
crop diseases due to its rich narrowband and high resolution to obtain subtle changes
in crop physiological and biochemical characteristics caused by various stresses [9,10].
However, although hyperspectral remote sensing data have shown great advantages in
disease detection, the large number of narrow bands and spectral information in the data
bring more redundant feature information for the use of the data. On the other hand, the
high cost of hyperspectral instrumentation has also greatly limited the popularization and
application of this technology.
Data dimension reduction is the main way of hyperspectral data processing and the
key to obtaining effective disease features. Existing data downscaling methods can be
categorized into feature compression, feature wavelength screening, and vegetation indices
(VIs) extraction. Feature compression can compress, and dimension reduction reduces
the dimensionality of the original spectral data and decreases the inﬂuence of invalid
information [11,12]. However, this method destroys the physical properties of the original
spectra to some extent during the linear or nonlinear compression process. At the same
time, the practicality of data compression may be limited by the method’s computerized
system (the original spectral data still need to be acquired during the application process),
which greatly restricts its practical popularization and application for crop disease detection
at different scales [2,13]. Different from feature compression, to extract disease feature
information, feature wavelength screening does not change the original spectral data
and only screens a few or dozens of spectral wavelength data containing the main key
disease features from the original spectral data, which reduces the data dimensionality
and has strong interpretability [14,15]. However, the inﬂuence of various factors, such as
lighting conditions, results in a large instability of spectral feature wavelengths, affecting
the reliability and generalization ability of the detection model. At the same time, more
methods do not consider the inter-band correlation in the screening process, resulting in
the introduction of useless features or the omission of important information [16,17].
In recent years, as an effective tool capable of characterizing physiological and bio-
chemical changes in crops, spectral vegetation indices (SVIs) have gained more and more
researchers’ attention and studies in crop detection [18,19]. Compared with spectral feature
wavelength screening, SVIs can improve the sensitivity of the information contained in
184


---

Agronomy 2024, 14, 602
spectra through speciﬁc relational expressions and, to a certain extent, can reduce the im-
pact of environmental factors, such as changes in illumination, with better stability [20,21].
It has been shown that SVIs have good potential for application in crop disease detection.
For example, Abdulridha et al. [22] successfully detected and differentiated target spot
and bacterial spot in tomatoes by constructing vegetation indices and concluded that the
photochemical reﬂectance index (PRI) and chlorophyll index (CHl green) were effective
in differentiating between the two tomato diseases under indoor and outdoor conditions.
Su et al. [23] studied and analyzed winter wheat yellow rust using UAV multispectral
imagery and concluded that ratio vegetation index (RVI), normalized difference vegetation
index (NDVI), and optimized soil adjusted vegetation index (OSAVI) are the best SVIs for
distinguishing between healthy and diseased plants. It was also shown that NIR and red
wavelengths are the best spectral regions for detecting the disease. Abdulridha et al. [24]
detected canker-infected citrus by UAV hyperspectral remote sensing, and comparative
analysis concluded that the anthocyanin reﬂectance index (ARI) and transform chlorophyll
absorption in reﬂectance index (TCARI) were the most promising vegetation indices for
detecting canker-infected citrus among the 31 available vegetation indices. However, based
on the fact that common conventional SVIs, although having variable responses to crop
physiological and biochemical properties, are unable to characterize the speciﬁc spectral re-
sponses of host–pathogen interactions, they cannot quantitatively or qualitatively describe
the response mechanism to a particular kind of disease, which, in turn, leads to a large error
in large-area disease detection [4,25,26]. Therefore, developing speciﬁc SVIs applicable to a
certain crop disease can be expected to quantify the disease detection process. And it can
effectively simplify the spectral sensor.
In view of this, this study used UAV hyperspectral remote sensing to acquire hyper-
spectral images of rice leaf blast at different disease levels, including healthy, mild, and
severe, under ﬁeld conditions to analyze the variability of spectral responses to leaf blast
infection at different disease levels and to develop targeted speciﬁc SVIs to improve the
accuracy of remote sensing detection of rice diseases.
2. Materials and Methods
2.1. Experimental Setup
The rice leaf blast experiment was conducted in 2021–2022 at the experimental base of
Shenyang Agricultural University in Haicheng City, Liaoning Province (122◦43′32.39′′ N,
40◦58′42.24′′ E), as shown in Figure 1. The area shown in the test plot belongs to the
temperate monsoon climate zone, with an average annual temperature of 10.4 ◦C, rainfall
of 721.3 mm, mild temperature, abundant rainfall, and a climate suitable for crop growth.
Artiﬁcial dyeing test plot (2021): the test plot area was 0.39 hm2, and Shennong 9816,
which is sensitive to leaf blast, was selected as the test variety. Rice transplanting occurred
on 25 May 2021 at a planting density of 30 cm × 17 cm, and nitrogen, phosphorus, and
potash fertilizers were applied according to the local fertilization standards, which were 89,
40, and 53 kg/hm2, respectively. Leaf blast fungi cultivated indoors were mixed with water
in a certain proportion to conﬁgure a spore suspension at a concentration of 9 mg/100 mL,
and an artiﬁcial disease test was conducted at 5:00 p.m. on 6 July. In the ﬁeld, the conﬁgured
suspension was sprayed evenly onto the rice leaves until the rest spread over the leaves.
Meanwhile, to promote rice disease, moist black plastic bags were used to wrap the rice
until they were removed at 7 a.m. on the second day. We used manual spraying of disease
control agents for prevention and control to prevent and control the disease in healthy rice
plots, and other ﬁeld management was normal. Five days after inoculation with the disease
(11 July), rice in the inoculated area showed symptoms of leaf blast. With the assistance of
plant protection staff, we began canopy hyperspectral image collection and ground survey
of the extent of the disease.
Natural incidence area (2022): the test plot area was 0.39 hm2, and the planting
rice variety was Yanfeng 47, producing a density of 30 cm × 20 cm. On 12 July 2022,
185


---

Agronomy 2024, 14, 602
under the detection of the plant protection staff, the ﬁeld appeared to have a leaf blast
disease infestation.
Figure 1. Rice leaf blast test plot.
2.2. Data Acquisition
2.2.1. UAV Hyperspectral Remote Sensing Data Acquisition
A GaiaSky-mini2-VN hyperspectral imager from Sichuan Shuangli Hepu, China, was
used to acquire hyperspectral images of rice at critical fertility stages (nodulation and pre-
sprouting) in the ﬁeld canopy using an M600 PRO six-rotor UAV from DJI, China (Figure 2).
The spectral range is 400–1000 nm, with a resolution of 3.5 nm and a pixel pitch of 4.54 μm.
The ﬂight altitude of the UAV in the experiment was set at 100 m, and the hyperspectral
image data acquisition was carried out when the weather was clear and cloudless. At the
same time, data acquisition was concentrated between 11 a.m. and 1 p.m. to reduce the
inﬂuence of external factors such as weather and lighting conditions. A black-and-white
standard version of the hyperspectral imager must be calibrated before each acquisition of
hyperspectral images.
Meanwhile, the calibrated whiteboard was arranged next to the rice ﬁeld and pho-
tographed along with the area during the UAV ﬂight to be used for atmospheric correction
later. After hyperspectral image acquisition, each pixel point in the hyperspectral image
was labeled using the classical normalized vegetation index (NDVI) to distinguish between
the vegetation index region and non-vegetation region (water, soil, etc.), which served
to remove the effect of water, soil, etc., on the extraction of the spectral reﬂectance of the
vegetation. We used ENVI 5.3 software to create regions of interest (ROIs) in the healthy
and diseased areas, and the mean value of the spectral reﬂectance of the pixels occupied by
rice in each ROI was used as the spectral reﬂectance for that degree of disease. At the same
time, the spectral reﬂectance using the SG smoothing method removed the effect of noise
due to the environment, instrumentation, etc.
186


---

Agronomy 2024, 14, 602
P
Red marker is the disease level indicator
Yellow marker is ROI
&RPSXWHU
Average spectral reflectance
UAV hyperspectral imaging system
Figure 2. UAV hyperspectral remote sensing data acquisition.
2.2.2. Ground Truth Data Survey
To obtain the disease levels of rice leaf blast in the canopy of the ﬁeld, during the
survey, we marked the survey area of early leaf blast in the ﬁeld by GPS positioning and
ﬁeld markers (e.g., the marked area in Figure 2). Thirty rice leaves were randomly selected
from different plants in the surveyed area. The surveyed leaves were evaluated for the
level of disease by visual survey (classiﬁed into leaf disease levels of 0–5 based on the
percentage of diseased spot areas on the leaves). Then, according to the “GTB 15790-2009
rules of investigation and forecast of the rice blast [27]”, the rice leaf disease level and the
number of leaves with different levels in the region were counted, and the disease index
(DI) was calculated. The formula of DI is shown below.
DI = ∑n xi × Di
n × DM
,
(1)
where xi is the number of diseases at all levels of rice leaves in the disease investigation
area, Di is the representative value of disease degree at all levels, n investigates the total
number of rice leaves, and DM is a representative value of the highest level of disease.
At the same time, we classiﬁed the disease level of leaf blast at the canopy scale
according to the Chinese standard (GTB 15790-2009) [27] based on the disease index
obtained from the calculation, and the speciﬁc disease level classiﬁcation is shown in
Table 1.
Table 1. Classiﬁcation of disease level of rice leaf blast.
Rank
Disease Severity
Disease Index
A
Asymptomatic
DI = 0
M
Mild symptoms
0 < DI < 10
S
Severe symptoms
10 < DI < 30
Ultimately, to ensure the validity and balance of the data for different disease levels,
we obtained 720 data entries for the two years 2021 and 2022 (501 acquired in 2021 and
219 in 2022). Data on 167 asymptomatic, mild, and severe symptoms of infestation were
obtained in 2021, respectively. And the data of 73 asymptomatic, mild, and severe symptom
infestations were obtained in 2022, respectively.
187


---

Agronomy 2024, 14, 602
2.3. Experimental Methods
2.3.1. Constructing the Leaf Blast Spectral Vegetation Index
SVIs can provide spectral reﬂectance changes caused by stress infestation in a highly
intuitive and interpretable expression. Therefore, this study developed a leaf blast SVIS
based on healthy, light, and heavy canopy-scale rice leaf blast spectral data to provide
theoretical support for detecting early rice leaf blast in the ﬁeld. In this study, the develop-
ment of rice leaf blast SVIs at the low-altitude canopy scale consisted of three main steps:
determining the leaf blast-sensitive spectral region, designing a computational expression
for leaf blast SVIs, and screening optimal spectral features and analyzing the detection
performance of SVIs.
First, we analyzed spectral data for different disease levels of leaf blast. As shown in
Figure 3, under disease infestation, the average spectral reﬂectance curves of rice canopies
with varying levels of disease showed some changes, and the spectral reﬂectance curves
showed a ﬂattening trend, especially in the red-edge region and near-infrared region. In
the red-edge region, the slopes of the spectral reﬂectance curves of different degrees of
disease showed a reduced performance compared to the healthy spectrum (Figure 3B). In
the near-infrared region, on the other hand, the spectral reﬂectance gradually decreased as
the degree of disease increased. As elaborated by Zhao et al. [28], due to the infestation
of the disease, the cellular structure of the canopy leaves is damaged, multiple reﬂectance
is reduced, the content of biochemical components such as chlorophyll is reduced, and
anisotropy is not obvious, which in turn contributes to the signiﬁcant changes in the
spectra. The red-light region showed an opposite trend compared to the near-infrared
region. As the degree of disease increases, the reﬂectance values in the red-light region
show an increasing trend. At the same time, the change in the red-light region contributes
to the gradual ﬂattening of the spectral curve. Therefore, in the subsequent determination
of the computational expressions and screening of the optimal spectral features of the
SVIs of leaf blast, we mainly analyze the comparison from the red-light, red-edge, and
near-infrared regions. At the same time, a comparative analysis of the spectral reﬂectance
of different disease levels based on the spectral coefﬁcient of variation (CV) showed that
the CV for asymptomatic, mild, and severe symptoms was 0.1176, 0.1072, and 0.1045,
respectively (the CVs for the different disease levels were all less than 0.15). The results
show a variability in spectral reﬂectance for different disease levels and that the spectral
reﬂectance is relatively stable.
 
 














5HIOHFWDQFH
:DYHOHQJWKQP
$V\PSWRPDWLF
0LOGV\PSWRPV
6HYHUHV\PSWRPV
$







í
í
í






'HUVSHFWUDOUHIOHFWDQFH
:DYHOHQJWKQP
$V\PSWRPDWLF
0LOGV\PSWRPV
6HYHUHV\PSWRPV
%
Figure 3. Variation of spectral reﬂectance and differential spectral reﬂectance for different disease
levels. (A) Spectral reﬂectance. (B) Differential spectral reﬂectance.
188


---

Agronomy 2024, 14, 602
Secondly, it can be seen from the above analysis of the changes in spectral reﬂectance
of different disease levels that there is a signiﬁcant difference between the visible region
(390–760 nm) and the near-infrared region (760–1000 nm) in the hyperspectral spectrum of
crop canopies. The spectral reﬂectance shows a trend of ﬁrst low and then high changes,
respectively. Because of the strong absorption in the visible region and high reﬂection in the
near-infrared region, crop spectra are often used to enhance or characterize the implied crop
information by performing various linear or nonlinear combinations of ratios, differences,
normalization, etc., to form signiﬁcant contrasts. Examples include difference vegetation
index (DVI) and ratio vegetation index (RVI). DVI and RVI showed a gradual decrease with
the increase in disease level. The reason for this is that when the leaf blast fungus interacts
with rice, the color change at the spot with the disruption of the cellular structure leads to
an increase in the reﬂectance in the red band and a decrease in the spectral reﬂectance in the
near-infrared band [29]. As for the normalized vegetation index (NDVI), it can effectively
reﬂect the health and growth of crops. In disease detection, NDVI can effectively detect
the late symptoms of crop diseases, but the effect is not obvious for the early signs of
diseases [30].
Meanwhile, in addition to the above combinations, spectral differential transformation
processing is often used for the construction of SVIs, and spectral differentiation can
signiﬁcantly increase the feature differentiation between different disease levels in the
red-edge region (680–760 nm), especially at the early stage of disease development [31,32].
The SVIs developed in this study were designed to detect rice leaf blast at different disease
levels qualitatively. Hence, a combination of wavelength difference, wavelength ratio, and
spectral differential transformations seems appropriate. We also performed normalized
ratios for any two wavelengths, but the correlation with disease degree was poor.
Finally, combining the above analyses, we found that RNIR and ρRed−edge had the
same trend for different disease levels, while RNIR showed the opposite. At the same
time, the two trends mentioned above can increase with the increase in disease severity
(Red, Red-edge, and NIR represent the spectral wavelengths in the red, red-edge, and near-
infrared regions, respectively; R and ρ represent the spectral reﬂectance and differential
spectral reﬂectance, respectively). Therefore, from the above trends, we can conclude that
as the severity of the disease advances, the value of RNIR −RRed will gradually decrease,
showing a monotonically reducing change. Similarly,
ρRed−edge
RRed
will have lower rates than
healthy samples as the level of disease increases. Meanwhile, since the theoretical value of
hyperspectral reﬂectance obtained by UAV hyperspectral remote sensing is between 0 and 1
(the hyperspectral reﬂectance in this study is between 0 and 0.6), there is an inconspicuous
phenomenon of the degree of change in the values of RNIR −RRed and
ρRed−edge
RRed
between
health and mild symptoms, which can result in overlapping portions of the symptoms
between health and mild symptoms. Therefore, we used the coefﬁcient method to adjust
the weight coefﬁcient relationship between RNIR −RRed and
ρRed−edge
RRed
, which in turn further
improves the sensitivity and variability of vegetation indices to leaf blast disease infestation.
Therefore, based on the above forms of combining SVIs and the spectral response
laws of different disease degrees, we constructed one leaf blast-speciﬁc SVI to increase the
variability of the spectra of varying disease degrees, as shown in Equation (2). (α and β are
the weighting coefﬁcients).
RBVI = α(RNIR −RRed) + β
ρRed−edge
RRed
(2)
To improve the robustness and transferability of the SVIs proposed in this study,
we used Fisher’s discriminant analysis to screen the optimal and differential spectral
wavelengths in the RBVI, respectively. The Fisher discriminant analysis method determines
the differential spectral wavelengths with better separability. This method can classify
points in high dimensional space by selecting the optimal direction and projecting them into
low dimensional space, ensuring that the selected features have large interclass differences
and small intraclass variations [33]. Meanwhile, an exhaustive algorithm was used to
189


---

Agronomy 2024, 14, 602
arbitrarily combine the spectral wavelengths in the visible and near-infrared regions to
screen the spectral wavelengths with the best correlation. To determine the ability of the
proposed RBVI to detect diseases, we analyzed the proposed RBVI in comparison with
conventional SVIs (shown in Table S1).
2.3.2. Stacking Integrated Learning Detection Models
The stacking integrated learning model consists of a base learner and a meta-learner,
which combine multiple base learner models and a meta-learner to obtain a strong learner
with high stability and accuracy. To improve the accuracy of UAV hyperspectral remote
sensing for detecting rice leaf blast, each base learner applies its machine learning algorithm
to process the training data separately. Then, multiple machine learning algorithms are
fused according to the stacking integrated learning fusion strategy to obtain a strong learner
with a better detection effect, as shown in Figure 4. At the same time, stacking integrated
learning can gather the advantages of individual machine learning algorithms and make
up for the shortcomings of some algorithms in terms of accuracy and stability, improving
the robustness and generalization of the detection model. Given this, we choose ﬁve
detection models, including random forest (RF) [34], support vector machine (SVM) [35],
AdaBoost [36], Lightgbm [37], and Xgboost [38], which have strong learning ability and
good generalization, as the base learners. The selection of simple and stable machine
learning algorithms for the meta-learner can effectively improve the accuracy of disease
detection to avoid the risk of overﬁtting, so we chose linear discriminant analysis (LDA) as
the meta-learner. At the same time, the combination of the prediction results of all base
learners was used to train the meta-learner, and the model results of the meta-learner were
used as the ﬁnal detection results and compared and analyzed with the RF, SVM, AdaBoost,
Lightgbm, and XgBoost models.
 
Figure 4. Stacking model structure.
The speciﬁc steps of the algorithm are as follows: (1) the original data are divided
into training and test sets; (2) each base learner is trained and learned using 5-fold cross-
validation, and the prediction results are used as the training set for the meta-learner;
(3) the divided test set is input into the base learner for testing, and the test results are
averaged as the new test set; (4) the newly constructed training and test sets are inputted
into the meta-learner for training, and the obtained test results are the ﬁnal test results.
190


---

Agronomy 2024, 14, 602
2.3.3. Evaluation Indicators
To evaluate the accuracy of the constructed model, overall accuracy (OA), Kappa
coefﬁcient, user’s accuracy (UA), and producer’s accuracy (PA) were used as the evaluation
metrics of the model (As shown in Table 2). The above metrics were calculated based on
true positive (TP), true negative (TN), false positive (FP), and false negative (FN) values.
The speciﬁc calculation formula is as follows:
OA =
TP + TN
TP + TN + FP + FN
(3)
pe =
m
∑
i=1
(TPi + FNi)(TPi + FPi)
N2
(4)
Kappa = OA −pe
1 −pe
(5)
Table 2. Deﬁnition of the confusion matrix.
Positive
Negative
UA (%)
Positive
True Positive (TP)
False Negative (FN)
TP/(TP + FN) × 100%
Negative
False Positive (FP)
True Negative (TN)
TN/(TN + FP) × 100%
PA (%)
TP/(TP + FP) × 100%
TN/(TN + FN) × 100%
3. Results and Analysis
3.1. Construction of a New Spectral Vegetation Index
The process of determining the red wavelengths, near-infrared wavelengths, and
red-edge wavelengths of the differential spectra in the newly constructed RBVI can be
divided into three steps. First, Fisher discriminant analysis is used to determine the
separability of each wavelength in the ﬁrst-order differential spectrum to ﬁlter the best
ρRed−edge, as shown in Figure 5. In Figure 5A, we can tentatively determine that the
ﬁrst-order differential spectra of different disease levels have signiﬁcant variability in the
720–750 nm interval. However, from Figure 5A, we cannot determine exactly the spectral
wavelength corresponding to the peaks with the best separability. The reason is that the
average ﬁrst-order differential spectroscopy curves of different disease levels can only
present rough features and not characterize all curve features. Therefore, the ﬁrst-order
differential spectra were statistically analyzed using Fisher discriminant analysis to screen
the optimal ﬁrst-order differential spectral wavelengths. As shown in Figure 5B, the Fisher
discriminant analysis was modeled over the entire differential spectral region to obtain the
weighting coefﬁcients at every other differential spectral wavelength. The results show that
the weighting coefﬁcient curves of all differential spectral wavelengths are highly similar
to the average differential spectral curves, especially in the red-edge and near-infrared
regions. Among them, the highest peak value is presented at 736 nm in the red-edge region
(Fisher score = 1). Therefore, ρ736 was determined to have the best separability and was
screened as the best feature of the differential spectrum for calculating the RBVI.
Secondly, an exhaustive algorithm was used to determine the optimal wavelength
combinations of RRed and RNIR in the ranges of 620–760 nm and 760–1000 nm, respectively,
to obtain SVIs that are sensitive to leaf blast at different disease levels, as shown in Figure 6.
As can be seen in Figure 6, the sum of RNIR −RRed and
ρRed−edge
RRed
constructed from
RRed and RNIR acquired in the spectral ranges of 698–756 nm vs. 760–1000 nm had a high
correlation with the degree of disease (correlation: 0.8138–0.930). The highest correlation
was achieved when RRed and RNIR were chosen as 724 nm and 816 nm, respectively, with
a correlation of 0.9257. At the same time, to further validate and select 724 nm and 816 nm,
respectively, for the separability in recognizing different disease levels of leaf blast, we
constructed the LDA model by using the exhaustive method in the red and near-infrared
regions to judge the best wavelength selection, as shown in Figure 7. We obtained high
191


---

Agronomy 2024, 14, 602
accuracy (OA > 88.75%) in recognizing leaf blast in the ﬁeld with different disease levels
by obtaining RNIR and RNIR in the 710–747 nm and 760–865 nm range, respectively. The
best detection accuracy (OA = 92.22%) was obtained when RNIR and RNIR were chosen as
724 nm and 816 nm, respectively. After verifying all possible spectral wavelengths, RNIR
and RNIR were determined to be 724 nm and 816 nm, respectively.
 







í
í
í



















)LUVWRUGHUGHULYDWLYHUHIOHFWDQFHYDOXH
:DYHOHQJWKQP
$V\PSWRPDWLF
0LOGV\PSWRPV
6HYHUHV\PSWRPV
$
)LVKHUVFRUH
:DYHOHQJWKQP
)LVKHUVFRUH
QP)LVKHUVFRUH 
%
Figure 5. First-order differential spectra with Fisher weighting coefﬁcients. (A) Differential spectral
reﬂectance. (B) The Fisher score for differential spectral wavelengths of 400–1000 nm.


           








:DYHOHQJWKQP
:DYHOHQJWKQP









&RUUHODWLRQ
Figure 6. Contour map of the correlation between RBVI and different disease levels.
192


---

Agronomy 2024, 14, 602


           








:DYHOHQJWKQP
:DYHOHQJWKQP









$FFXUDF\
Figure 7. Contour maps visualizing the separability of the red and near-infrared spectral regions at
different disease levels.
Finally, we determined the weight coefﬁcients by ﬁtting Fisher’s linear discriminant to
the training dataset. We concluded that the RBVI achieved the best correlation (correlation:
0.9381) when α and β were 9.78 and −2.08, respectively. The RBVI was ﬁnally determined,
as shown in Equation (6).
RBVI = 9.78(R816 −R724) −2.08 ρ736
R724
(6)
3.2. Comparative Analysis of RBVI and Traditional SVIs
To preliminarily verify the validity of the SVIs proposed in this study, we ﬁrst con-
ducted a comparative analysis of 20 SVIs (including the SVIs proposed in this study) using
Spearman’s correlation analysis, and the results are shown in Figure 8. As a whole, dif-
ferent types of SVIs showed large variability in their correlation with disease levels. A
portion of SVIs showed strong correlations with disease levels, such as MTVI-2, DVI753,665,
RDVI, MCARI-2, EVI, G, and our proposed RBVI. These seven SVIs were signiﬁcantly
correlated with disease class at the 0.01 level (|R|: 0.80–0.94). Among them, our proposed
RBVI showed better correlations of −0.9381. In contrast, six SVIs, such as CI, TCARI, and
PRI × CI, showed strong correlations (|R|: 0.50–0.72) with the disease levels, and the rest
of the SVIs showed poor correlations (|R|: 0.09–0.50). Therefore, it was concluded that
the existing 13 SVIs and the RBVI proposed in this study have a good correlation with the
severity of leaf blast and have a high application value for remote sensing detection of
leaf blast.
193
