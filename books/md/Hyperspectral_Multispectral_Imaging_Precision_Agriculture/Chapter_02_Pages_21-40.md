# Pages 21-40

*Source: Hyperspectral & Multispectral Imaging for PA, pages 21-40*

Agronomy 2023, 13, 211
learning algorithms in plant nutrition diagnosis [48,49], and it is important to identify the
best model for estimating SPAD at different stages of fertility in spring wheat after heading
stage. In this study, the optimal model was PLS at 7 and 14 days after heading, RF at 21 d
after heading, and Ada at 28 d after heading. The R2 of the training set of the Ada and RF
models at 7, 14, and 28 days was signiﬁcantly higher than that of the test set, and showed
a signiﬁcant overﬁtting phenomenon, probably due to the high autocorrelation among
the 26 vegetation indices of the input, which was inﬂuenced by the multicollinearity of
the input feature variables. The regression modeling method of PLSR converts a set of
highly correlated independent variables into a set of mutually independent, non-linearly
related principal component variables by extracting principal components in the process
of establishing regressions, which can effectively capture most of the information of the
original data and eliminate the covariance among vegetation indices, resulting in the best
estimation accuracy of all four models being obtained at 7 d and 14 d after sampling. In
the case of deep learning models, a large amount of diverse data is typically required for
model training in order to understand the relationship between data and estimates, and
the number of samples in this study was not sufﬁcient to support a deep learning network
with multiple hidden layers, leading to a low level of estimation accuracy for the DNN
model. However, the estimation accuracy (R2) for all four periods was found to be greater
than 0.677, indicating the strong potential for the DNN model to be used for estimation.
This ﬁnding is in line with the results of Liu et al. [50].
5. Conclusions
The optimal SPAD estimation models were different for the four periods after the
spring wheat heading stage, with PLS as the optimal model at 7 and 14 d after heading
stage, RF at 21 d after heading stage, and Ada at 28 d after heading stage, where the highest
accuracy was achieved by using the PLS model to estimate SPAD values at 14 d after
heading stage (training set R2 = 0.767, RMSE = 3.205, MAPE = 0.060, and test set R2 = 0.878,
RMSE = 2.405, MAPE = 0.045).
Further studies could include validation of the model’s performance on additional
datasets, assessment of its practical usefulness and potential adoption by farmers through
ﬁeld trials, integration with precision agriculture tools and technologies, such as drones
or sensors, and the optimization of fertilization and irrigation practices to improve wheat
yield and quality.
Author Contributions: Conceptualization, Q.W. and Y.Z.; methodology, Z.Z.; software, M.X.; vali-
dation, Z.Z. and Y.Z.; formal analysis, Z.Z.; investigation, D.H.; resources, M.X.; data curation, Z.Z.;
writing—original draft preparation, Q.W.; writing—review and editing, Y.Z.; visualization, Y.Z.;
supervision, Y.Z.; project administration, Y.Z.; funding acquisition, Y.Z. All authors have read and
agreed to the published version of the manuscript.
Funding: This research was funded by Inner Mongolia “science and technology” action focus on
special “Research and Application of Key Technologies for Production and Processing of Durum
Wheat and Products in Hetao irrigation area” (NMKJXM202111-3) and Inner Mongolia Natural
Science Foundation of China “Research on nitrogen nutrition diagnosis of spring wheat in Hetao
irrigation area based on UAV mapping technology” (2021MS03089).
Data Availability Statement: Not applicable.
Acknowledgments: We truly appreciate the assistance from the Wuyuan Agricultural Technology
Extension Center at Bayannur, Inner Mongolia, China.
Conﬂicts of Interest: The authors declare no conﬂict of interest.
14


---

Agronomy 2023, 13, 211
References
1.
Jiang, H.L.; Yang, H.; Chen, X.P.; Wang, S.D.; Li, X.K.; Liu, K.; Cen, Y. Research on Accuracy and Stability of Inversing Vegetation
Chlorophyll Content by Spectral Index Method. Spectrosc. Spectr. Anal. 2015, 35, 975–981.
2.
Yuan, Y.C.; Zhou, Y.; Song, Y.F.; Xu, Z.; Wang, K.J. Estimation Method of Wheat Canopy Chlorophyll Based on Information
Entropy Feature Selection. Trans. Chin. Soc. Agric. Mach. 2022, 53, 186–195.
3.
Liu, T.; Zhang, H.; Wang, Z.Y.; He, C.; Zhang, Q.G.; Jiao, Y.Z. Estimation of the leaf area index and chlorophyll content of wheat
using UAV multi-spectrum images. Trans. Chin. Soc. Agric. Eng. 2021, 37, 65–72.
4.
Deng, S.Q.; Zhao, Y.; Bai, X.Y.; Li, X.; Sun, Z.D.; Liang, J.; Sun, Z.H.; Cheng, S. Inversion of chlorophyll and leaf area index for
winter wheat based on UAV image segmentation. Trans. Chin. Soc. Agric. Eng. 2022, 38, 136–145.
5.
Yi, H.; Li, F.; Yang, H.B.; Li, Y. Estimation of canopy chlorophyll in potato based on UAV hyperspectral images. J. Plant Nutr.
Fertil. 2021, 27, 2184–2195.
6.
Ma, L.F.; Hu, N.Y.; Li, W.; Qin, W.L.; Huang, S.B.; Wang, Z.M.; Li, F.; Yu, K. Using multispectral drone data to monitor maize’s
response to various irrigation modes. J. Plant Nutr. Fertil. 2022, 28, 743–753.
7.
Li, Z.F.; Su, J.X.; Fei, C.; Li, Y.Y.; Liu, N.N.; Fan, H.; Chen, B. Estimation of chlorophyll content in sugar beet under drip irrigation
based on hyperspectral data. J. Agric. Resour. Environ. 2020, 37, 761–769.
8.
Zhou, M.G.; Shao, G.M.; Zhang, L.Y.; Liu, Z.K.; Han, W.T. Multi-spectral Inversion of SPAD Value of Winter Wheat Based on
Unmanned Aerial Vehicle Remote Sensing. Water Sav. Irrig. 2019, 9, 40–45.
9.
Wei, Q.; Zhang, B.Z.; Wei, Z.; Han, X.; Duan, C.F. Estimation of Canopy Chlorophyll Content in Winter Wheat by UAV
Multispectral Remote Sensing. J. Triticeae Crops 2020, 40, 365–372.
10.
Zhou, M.G.; Shao, G.M.; Zhang, L.Y.; Yao, X.M.; Han, W.T. Inversion of SPAD value of winter wheat by multispectral remote
sensing of unmanned aerial vehicles. Trans. Chin. Soc. Agric. Eng. 2020, 36, 125–133.
11.
Niu, Q.L.; Feng, H.K.; Zhou, X.G.; Zhu, J.Q.; Yong, B.B.; Li, H.Z. Combining UAV Visible Light and Multispectral Vegetation
Indices for Estimating SPAD Value of Winter Wheat. Trans. Chin. Soc. Agric. Mach. 2021, 52, 183–194.
12.
Mao, Z.H.; Deng, L.; Sun, J.; Zhang, A.W.; Chen, X.Y.; Zhao, Y. Research on the Application of UAV Multispectral Remote Sensing
in the Maize Chlorophyll Prediction. Spectrosc. Spectr. Anal. 2018, 38, 2923–2931.
13.
Han, W.T.; Peng, X.S.; Zhang, L.Y.; Niu, Y.X. Summer Maize Yield Estimation Based on Vegetation Index Derived from Multi-
temporal UAV Remote Sensing. Trans. Chin. Soc. Agric. Mach. 2020, 51, 148–155.
14.
Chen, Q.; Xu, H.G.; Cao, Y.B.; Duan, F.Y.; Chen, Z. Grain Yield Prediction of Winter Wheat Using Multi-temporal UAV Based on
Multispectral Vegetation Index. Trans. Chin. Soc. Agric. Mach. 2021, 52, 160–167.
15.
Zhou, X.; Zheng, H.B.; Xu, X.Q.; He, J.Y.; Ge, X.K.; Yao, X.; Cheng, T.; Zhu, Y.; Cao, W.X.; Tian, Y.C. Predicting grain yield in rice
using multi-temporal vegetation indices from UAV-based multispectral and digital imagery. ISPRS J. Photogramm. Remote Sens.
2017, 130, 246–255. [CrossRef]
16.
Huete, A.; Justice, C.; Liu, H. Development of vegetation and soil indices for MODIS-EOS. Remote Sens. Environ. 1994, 49, 224–234.
[CrossRef]
17.
Gitelson, A.A.; Merzlyak, M.N. Remote sensing of chlorophyll concentration in higher plant leaves. Adv. Space Res. 1998, 22,
689–692. [CrossRef]
18.
Gamon, J.A.; Surfus, J.S. Assessing leaf pigment content and activity with a reﬂectometer. New Phytol. 1999, 143, 105–117.
[CrossRef]
19.
Birth, G.S.; McVey, G.R. Measuring the color of growing turf with a reﬂectance spectrophotometer 1. Agron. J. 1968, 60, 640–643.
[CrossRef]
20.
Jasper, J.; Reusch, S.; Link, A. Active sensing of the N status of wheat using optimized wavelength combination: Impact of seed
rate, variety and growth stage. Precis. Agric. 2009, 9, 23–30.
21.
Filella, I.; Penuelas, J. The red edge position and shape as indicators of plant chlorophyll content, biomass and hydric status. Int.
J. Remote Sens. 1994, 15, 1459–1470. [CrossRef]
22.
Qi, J.; Chehbouni, A.; Huete, A.R.; Kerr, Y.H.; Sorooshian, S. A modiﬁed soil adjusted vegetation index. Remote Sens. Environ.
1994, 48, 119–126. [CrossRef]
23.
Rondeaux, G.; Steven, M.; Baret, F. Optimization of soil-adjusted vegetation indices. Remote Sens. Environ. 1996, 55, 95–107.
[CrossRef]
24.
Xing, N.C.; Huang, W.J.; Xie, Q.Y.; Shi, Y.; Ye, H.C.; Dong, Y.Y.; Wu, M.Q.; Sun, G.; Jiao, Q.J. A Transformed Triangular Vegetation
Index for Estimating Winter Wheat Leaf Area Index. Remote Sens. 2019, 12, 16. [CrossRef]
25.
Sims, D.A.; Gamon, J.A. Relationships between leaf pigment content and spectral reﬂectance across a wide range of species, leaf
structures and developmental stages. Remote Sens. Environ. 2002, 81, 337–354. [CrossRef]
26.
Chen, J.; Jönsson, P.; Tamura, M.; Gu, Z.H.; Matsushita, B.; Eklundh, L. A simple method for reconstructing a high-quality NDVI
time-series data set based on the Savitzky–Golay ﬁlter. Remote Sens. Environ. 2004, 91, 332–344. [CrossRef]
27.
Chen, J.M. Evaluation of vegetation indices and a modiﬁed simple ratio for boreal applications. Can. J. Remote Sens. 1996, 22,
229–242. [CrossRef]
28.
Huete, A.R. A soil-adjusted vegetation index (SAVI). Remote Sens. Environ. 1988, 25, 295–309. [CrossRef]
29.
Fitzgerald, G.; Rodriguez, D.; O’Leary, G. Measuring and predicting canopy nitrogen nutrition in wheat using a spectral
index—The canopy chlorophyll content index (CCCI). Field Crops Res. 2010, 116, 318–324. [CrossRef]
15


---

Agronomy 2023, 13, 211
30.
Kimura, R.; Okada, S.; Miura, H.; Kamichika, M. Relationships among the leaf area index, moisture availability, and spectral
reﬂectance in an upland rice ﬁeld. Agric. Water Manag. 2004, 69, 83–100. [CrossRef]
31.
Wu, C.Y.; Niu, Z.; Tang, Q.; Huang, W.J. Estimating chlorophyll content from hyperspectral vegetation indices: Modeling and
validation. Agric. For. Meteorol. 2008, 148, 1230–1241. [CrossRef]
32.
Devadas, R.; Lamb, D.W.; Simpfendorfer, S.; Backhouse, D. Evaluating ten spectral vegetation indices for identifying rust infection
in individual wheat leaves. Precis. Agric. 2009, 10, 459–470. [CrossRef]
33.
Zha, Y.; Gao, J.; Ni, S. Use of normalized difference built-up index in automatically mapping urban areas from TM imagery. Int. J.
Remote Sens. 2003, 24, 583–594. [CrossRef]
34.
Ju, C.H.; Tian, Y.C.; Yao, X.; Cao, W.X.; Zhu, Y.; Hannaway, D. Estimating leaf chlorophyll content using red edge parameters.
Pedosphere 2010, 20, 633–644. [CrossRef]
35.
Clevers, J.G.P.W.; Gitelson, A.A. Remote estimation of crop and grass chlorophyll and nitrogen content using red-edge bands on
Sentinel-2 and-3. Int. J. Appl. Earth Obs. Geoinf. 2013, 23, 344–351. [CrossRef]
36.
Verrelst, J.; Schaepman, M.E.; Koetz, B.; Kneubühler, M. Angular sensitivity analysis of vegetation indices derived from
CHRIS/PROBA data. Remote Sens. Environ. 2008, 112, 2341–2353. [CrossRef]
37.
Wang, W.; Cheng, Y.K.; Ren, Y.; Zhang, Z.H.; Geng, H.G. Prediction of Chlorophyll Content in Multi-Temporal Winter Wheat
Based on Multispectral and Machine Learning. Front. Plant Sci. 2022, 13, 896408. [CrossRef]
38.
Fu, Z.P.; Yu, S.S.; Zhang, J.Y.; Xi, H.; Gao, Y.; Lu, R.H.; Zheng, H.B.; Zhu, Y.; Cao, W.X.; Liu, X.J. Combining UAV multispectral
imagery and ecological factors to estimate leaf nitrogen and grain protein content of wheat. Eur. J. Agron. 2022, 132, 126405.
[CrossRef]
39.
Revill, A.; Florence, A.; MacArthur, A.; Hoad, S.P.; Rees, R.M.; Williams, M. The value of Sentinel-2 spectral bands for the
assessment of winter wheat growth and development. Remote Sens. 2019, 11, 2050. [CrossRef]
40.
Basso, B.; Cammarano, D.; De, V.P. Remotely sensed vegetation indices: Theory and applications for crop management. Riv. Ital.
Agrometeorol. 2004, 1, 36–53.
41.
El-Hendawy, S.E.; Hassan, W.M.; Al-Suhaibani, N.A.; Schmidhalter, U. Spectral assessment of drought tolerance indices and
grain yield in advanced spring wheat lines grown under full and limited water irrigation. Agric. Water Manag. 2017, 182, 1–12.
[CrossRef]
42.
Bowman, B.C.; Chen, J.; Zhang, J.; Wheeler, J.; Wang, Y.; Zhao, W.; Nayak, S.; Heslot, N.; Bockelman, H.; Bonman, J.M. Evaluating
grain yield in spring wheat with canopy spectral reﬂectance. Crop Sci. 2015, 55, 1881–1890. [CrossRef]
43.
Asner, G.P. Biophysical and biochemical sources of variability in canopy reﬂectance. Remote Sens. Environ. 1998, 64, 234–253.
[CrossRef]
44.
Ustin, S.L. Remote sensing of canopy chemistry. Proc. Natl. Acad. Sci. USA 2013, 110, 804–805. [CrossRef] [PubMed]
45.
Zheng, H.B.; Li, W.; Jiang, J.L.; Liu, Y.; Cheng, T.; Tian, Y.C.; Zhu, Y.; Cao, W.X.; Zhang, Y.; Yao, X. A comparative assessment of
different modeling algorithms for estimating leaf nitrogen content in winter wheat using multispectral images from an unmanned
aerial vehicle. Remote Sens. 2018, 10, 2026. [CrossRef]
46.
Kooistra, L.; Clevers, J.G.P.W. Estimating potato leaf chlorophyll content using ratio vegetation indices. Remote Sens. Lett. 2016, 7,
611–620. [CrossRef]
47.
Yuan, Y.; Wang, X.F.; Shi, M.M.; Wang, P. Performance comparison of RGB and multispectral vegetation indices based on machine
learning for estimating Hopea hainanensis SPAD values under different shade conditions. Front. Plant Sci. 2022, 13, 2615. [CrossRef]
48.
Peng, Y.; Fan, M.; Song, J.Y.; Cui, T.T.; Li, H. Assessment of plant species diversity based on hyperspectral indices at a ﬁne scale.
Sci. Rep. 2018, 8, 4776. [CrossRef]
49.
Peng, M.M.; Han, W.T.; Li, C.Q.; Huang, S.J. Improving the Spatial and Temporal Estimation of Maize Daytime Net Ecosystem
Carbon Exchange Variation Based on Unmanned Aerial Vehicle Multispectral Remote Sensing. IEEE J. Sel. Top. Appl. Earth Obs.
Remote Sens. 2021, 14, 10560–10570. [CrossRef]
50.
Liu, S.B.; Jin, X.L.; Nie, C.W.; Wang, S.Y.; Yu, X.; Cheng, M.H.; Shao, M.C.; Wang, Z.X.; Tuohuti, N.; Bai, Y.; et al. Estimating
leaf area index using unmanned aerial vehicle data: Shallow vs. deep machine learning algorithms. Plant Physiol. 2021, 187,
1551–1576. [CrossRef]
Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
16


---

Citation: Jia, B.; Cheng, Z.; Wang, C.;
Zhao, J.; An, N. CA-BIT: A Change
Detection Method of Land Use in
Natural Reserves. Agronomy 2023, 13,
635. https://doi.org/10.3390/
agronomy13030635
Academic Editor: Francisco
Manzano Agugliaro
Received: 12 January 2023
Revised: 16 February 2023
Accepted: 18 February 2023
Published: 23 February 2023
Copyright:
© 2023 by the authors.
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
CA-BIT: A Change Detection Method of Land Use in Natural
Reserves
Bin Jia 1,2, Zhiyou Cheng 1,3, Chuanjian Wang 1,3,*, Jinling Zhao 1,3 and Ning An 1,2
1
National Engineering Research Center for Analysis and Application of Agro-Ecological Big Data,
Anhui University, Hefei 230601, China
2
School of Electronic Information Engineering, Anhui University, Hefei 230601, China
3
School of Internet, Anhui University, Hefei 230039, China
*
Correspondence: wcj_si@ahu.edu.cn
Abstract: Natural reserves play a leading role in safeguarding national ecological security. Remote
sensing change detection (CD) technology can identify the dynamic changes of land use and warn
of ecological risks in natural reserves in a timely manner, which can provide technical support for
the management of natural reserves. We propose a CD method (CA-BIT) based on the improved
bitemporal image transformer (BIT) model to realize the change detection of remote sensing data of
Anhui Natural Reserves in 2018 and 2021. Resnet34-CA is constructed through the combination of
Resnet34 and a coordinate attention mechanism to effectively extract high-level semantic features.
The BIT module is also used to efﬁciently enhance the original semantic features. Compared with the
overall accuracy of the existing deep learning-based CD methods, that of CA-BIT is 98.34% on the
natural protected area CD datasets and 99.05% on LEVIR_CD. Our method can effectively satisfy the
need of CD of different land categories such as construction land, farmland, and forest land.
Keywords: natural reserves; remote sensing; change detection; deep learning; residual attention
network; bitemporal image transformer
1. Introduction
Natural reserves are the core carrier of ecological construction and occupy the primary
position in safeguarding national ecological security. Anhui Province has implemented
the Guidance on Establishing a Natural Reserves System with National Parks as the
Mainstay [1] to build a natural reserves system with a reasonable layout, complete types,
and perfect functions [2]. The rapid development of industrialization and urbanization
has made the contradiction between ecological protection and economic development
increasingly prominent. The fragmentation of environmental patches caused by human
activities has greatly threatened biodiversity, which seriously affects the management,
protection effect, and healthy development of natural reserves in Anhui Province. A
large number of natural reserves with large area, wide distribution, complex geographical
environment, complicated construction projects, and few supervision staff are present in
Anhui Province. Timely detection and supervising of various illegal human activities in the
natural reserves are difﬁcult by traditional ground investigation means.
Remote sensing image change detection (CD) identiﬁes changes in the Earth’s surface
by analyzing satellite images acquired at different times over the same geographical area [3].
Remote sensing image CD technology has always been widely utilized to record and
monitor changes and maintain the sustainable development of the earth environment. At
present, remote sensing image CD is widely used in many ﬁelds, such as urbanization
detection [4], environmental monitoring [5–7], disaster assessment [8], and other ﬁelds.
The increasing popularity of high-resolution remote sensing images has expanded
the potential applications of CD in high-resolution bitemporal images. At present, a
deep convolutional neural network (DCNN) is successfully applied to high-resolution
Agronomy 2023, 13, 635. https://doi.org/10.3390/agronomy13030635
https://www.mdpi.com/journal/agronomy
17


---

Agronomy 2023, 13, 635
remote sensing image analysis and CD tasks due to its strong advanced feature extraction
capability [9]. The high-level semantic features of each temporal image are extracted on
a CNN-based structure [10–12], and the ﬁnal change map is generated by clustering or
a threshold-based classiﬁcation method. Obtaining contextual content over space and
time is critical to identifying associated changes in multi-time high-resolution images.
Thus, the latest CD models have been focused on increasing the receptive ﬁeld, which is
deﬁned as the size of the area in the input where the feature is generated. Therefore, a CD
model with stacked convolution layers [13,14] and the application of extended convolution
and attention mechanism [15] is proposed. Currently, squeeze and excitation (SE) [16],
the bottleneck attention module (BAM) [17], and convolutional block attention module
(CBAM) [18] are mainly used on the mobile network design. However, SE only considers
internal access information and ignores the importance of the spatial structure of the
target in vision. BAM and CBAM attempt to introduce positional information through
global pooling on the channels. However, this way can only capture local information
rather than obtaining long-range dependent information. By contrast, the coordinate
attention mechanism (CA) mechanism captures not only cross-channel information but
also orientation perception and position-sensitive information [19]. The attention-based
approach is effective in global information modeling but has difﬁculty relating remote
spatiotemporal details.
The recent success of transformers (i.e., nonlocal self-attention) in natural language
processing (NLP) has led researchers to apply transformers to various computer vision
tasks. Chen Hao et al. [20] used the bitemporal image transformer (BIT) module, which can
model the context information in token-based space–time, to enhance the original features.
However, they failed to efﬁciently extract high-level semantic features. Bandara et al. [21]
applied a layered transformer encoder (TE) with a lightweight MLP decoder to the CD task.
The multi-level differential features can be effectively combined, but the spatiotemporal
details cannot be efﬁciently linked.
In summary, we propose a CA-BIT model that combines the residual attention net-
work (ResNet34-CA) and BIT for land use CD in natural reserves. Unlike BIT, our CA-BIT
adds the CA to ResNet34 to improve image feature extraction and obtain better change
recognition results. The model can provide automatic CD technical support for the daily su-
pervision and environmental supervision of natural reserves. It is also important regarding
the timely warning of ecological risks of natural reserves in Anhui Province.
The remainder of the paper is organized as follows. In Section 2, the architectural
details of the proposed network are introduced. The study area, data, and experimental
environment conﬁguration are presented in Section 3. In Section 4, the proposed method
is compared with other different deep learning models, and the CD results are analyzed.
Some conclusions are presented in Section 5.
2. Network Model
2.1. CA-BIT Model Overview
The overall framework of the CA-BIT model is shown in Figure 1. First, the images T1
and T2 are input into the residual attention network (ResNet34-CA), and the feature map
Xi ∈RH×W×C(i ∈1, 2) is obtained for each image, where H, W, and C denote the height,
width, and channel size of the feature map, respectively. Next, the resulting feature map Xi
is fed into the BIT module to generate enhanced features Xi
T. Then, fusing the feature map
Xi yields the feature map Xi
new. The resulting feature map Xi
new is fed to the prediction part
to produce pixel-level predictions.
18


---

Agronomy 2023, 13, 635
Figure 1. Framework of the CA-BIT model. We ﬁrst use the image features extracted by the ResNet34-
CA backbone. Then, we enhance the image features by the BIT module and fuse the features. Finally,
our prediction part produces pixel-level predictions by feeding the computed the feature difference
images into a shallow CNN.
2.2. Residual Attention Network
The backbone part of this network is to extract the bitemporal image feature maps
through a ResNet34 network [22] combined with a CA residual module (Figure 2). We use
CA to build the CA residual module, which adds CA after two layers of 3 × 3 convolution
in the residual block structure. Then, we apply it to the ResNet34 network and construct it
as ResNet34-CA to better extract the high-level semantic feature maps.
Figure 2. CA residual module. The CA is inserted into the residual block. Note: “X Avg Pool” and “Y
Avg Pool” refer to 1D horizontal global pooling and 1D vertical global pooling, respectively.
2.3. Bitemporal Image Transformer
We refer to the BIT model [20], and feature fusion is added to the original BIT module.
The overall block diagram is shown in Figure 3. The high-level concept of change objects of
interest can be expressed in terms of several visual words, that is, semantic tokens. For this
purpose, we represent bitemporal images as several tokens and use a transformer encoder
19


---

Agronomy 2023, 13, 635
(TE) [23] to model the context in a compact token-based space–time. We then reﬁne the
original features through a transformer decoder (TD) and fuse the original features through
a jump connection, where the learned context-rich markers are fed back into the pixel space.
Figure 3. Bitemporal image transformer module and feature fusion.
The BIT learns a set of spatial attention (SA) maps by concentrating the feature map-
ping space into a set of features to obtain compact semantic tokens. Let X1, X2 ∈RHW×C
be the bitemporal feature graph of the input. Let T1, T2 ∈RL×C be two groups of tokens,
where L (L << HW) is the size of the set of vocabularies for the token.
For each pixel on the feature map X1, X2, we utilize a point-wise convolution to obtain
L semantic groups, and each group represents one semantic concept. Then, the Softmax
(Sof) function is used on the HW dimension of each semantic group to calculate the SA map.
The weighted average sum of the pixels in X1, X2 is calculated using the attention mapping
to obtain a compact set of vocabularies of size L, that is, semantic tokens T1, T2 ∈RL×C.
The formula is as follows:
T1 = (A1)
TX1 = (σ(φ(X1; W)))
TX1
(1)
T2 = (A2)
TX2 = (σ(φ(X2; W)))
TX2
(2)
where φ(·) indicates the point-wise convolution with the learnable kernel W ∈RC×L, and
σ(·) is the Sof function that normalizes each semantic group to obtain the attention map
A1, A2 ∈RHW×L. T1, T2 is calculated from the multiplication of A1, A2 and X1, X2.
20


---

Agronomy 2023, 13, 635
2.3.1. Transformer Encoder
After concatenating the two semantic token sets T1, T2 into one token set T ∈R2L×C,
we then model the context between these tokens with the TE part. The TE part can utilize
the global semantic relationships in token-based space–time to generate context-rich token
representations for each time. As shown on the left side of Figure 3, the token T is fed into
the TE part to obtain a new token set Tnew ∈R2L×C.
The TE part consists of multi-head self-attention (MSA) and multi-layer perceptron
(MLP) blocks. Different from the original transformer that uses the post-norm residual unit,
we use the validated ViT [24] pre-norm residual unit, that is, the normalized layer is added
before the MSA/MLP.
In each layer l, the self-attentive input is a triple (query Q, key K, and value V) that is
calculated from the input T(l−1) ∈R2L×C as follows:
Q = T(l−1)Wq
(3)
K = T(l−1)Wk
(4)
V = T(l−1)Wv
(5)
where Wl−1
q
, Wl−1
k
, Wl−1
v
∈RC×d are the three learnable parameters of the linear projection
layers, and d is the channel dimension of the three layers. An attention head is expressed as
Att(Q, K, V) = σ( QKT
√
d
)V
(6)
where σ(·) represents the Sof function running on the channel dimension.
The MSA block of the TE part executes multiple stand-alone attention heads in parallel,
and it connects the output and then projects it to obtain the ﬁnal value. The formula is
MSA

T(l−1)
= Concat(head1, · · ·, headh)WO
where headj = Att

T(l−1)Wq
j , T(l−1)Wk
j , T(l−1)Wv
j

(7)
where head is the number of attention heads, and Wq
j , Wk
j , Wv
j ∈RC×d,WO ∈Rhd×C repre-
sent the linear projection matrix.
The MLP block of the TE part is composed of two linear transformation layers, with
an activation of Gaussian error linear unit [25] in the middle. The dimension of input and
output is C, and the inner layer is 2C. The formula is
MLP

T(l−1)
= GELU

T(l−1)W1

W2
(8)
where W1 ∈RC×2C, W2 ∈R2C×C represent the linear projection matrix.
2.3.2. Transformer Decoder
A new token set Tnew ∈R2L×C is obtained from the TE part, split into two sets of
context-rich tokens T1
new, T2
new ∈RL×C, and input into the TD part composed of multi-head
cross-attention (MA) and MLP. The changes in interest are well revealed by the fact that
these context-rich markers contain compact high-level semantic information. Then, we
need to project the representation of the concept back into pixel space to obtain pixel-level
features. Given a series of features Xi(i = 1,2), the TD part utilizes the relationship between
each pixel and the set of tokens Ti
new to obtain the reﬁned features Xi
T.
21


---

Agronomy 2023, 13, 635
In MA, the keys and values are from the token set Ti
new, and the queries are from the
image feature Xi. In each layer l, the MA is formally deﬁned as
MA

Xi,(l−1), Ti
new

= Concat(head1, · · ·, headh)WO,
where headj = Att

Xi,(l−1)Wq
j , Ti
newWk
j , Ti
newWv
j

(9)
where Wq
j , Wk
j , Wv
j ∈RC×d, WO ∈Rhd×C represent the linear projection matrix, and head is
the number of attention heads.
The feature map Xi (i = 1,2) and reﬁned features Xi
T obtained from the TD part are
fused to obtain the feature map Xi
new.
Xi
new = FeatureXi + Xi
T
(10)
2.4. Prediction Part
The CA-BIT model extracts the resulting high-level semantic feature Xi
new, which uses
a very shallow FCN for change recognition. The predictor head generates the predicted
change probability map P ∈RH0×W0×2 (H0 and W0 are the height and width of the original
image, respectively) according to the feature map X1
new, X2
new, which is given by
P = σ(g(up(D))) = σ

g

up
X1
new −X2
new


(11)
where D ∈RH×W×C is the element absolute subtraction value of two feature maps. Up-
sampling is conducted for up : RH×W×C →RH0×W0×C , and the classiﬁer is changed to
g : RH0×W0×C →RH0×W0×2 . σ(·) represents the Sof function.
2.5. Loss Function
In the training phase, the network parameters are optimized by minimizing the cross-
entropy loss. The loss function is formally deﬁned as
L =
1
H0 × W0
H,W
∑
h=1,w=1
l(Phw, Yhw)
(12)
where l(Phw, y) = −log(Phwy) is the cross-entropy loss, and Phw is the label of the pixel at
the position (h,w).
3. Data and Experiments
3.1. Study Area and Data Sources
3.1.1. Overview of the Study Area
Anhui is a provincial administrative region of the People’s Republic of China, which is
located in the Yangtze River Delta region of East China (114◦54′—119◦37′, 29◦41′—34◦38′),
with a total area of 140,100 km2. The province has established more than 300 protected
nature areas at various levels, including nature reserves, geological parks, scenic spots,
forest parks, and wetland parks. These areas play an important role in the conservation
of biodiversity and protection of natural heritage, which improve ecological environment
quality and maintain ecological security.
3.1.2. Experimental Data
The experimental data come from the satellite remote sensing detection project of
human activities in natural reserves in Anhui Province, including the high-resolution
remote sensing images and the human activity vector database of natural reserves in
Anhui Province. The data comprise the high-resolution remote sensing image of Beijing
No. 2 acquired in 2018 with a spatial resolution of 1 m and the high-resolution remote
sensing image of Gaojing No. 1 acquired in 2021 with a spatial resolution of 0.5 m. Owing
22


---

Agronomy 2023, 13, 635
to the huge amount of data, the study sample area is reasonably selected according to
the distribution of the change type, and the data contain 685,703,168 pixels. The map of
Wanfoshan–Longhekou Reservoir (Wanfo Lake) in Shucheng County, Lu’an City, Anhui
Province is synthesized using high-resolution data and made by ArcGIS10.4 software. It is
shown in Figure 4, and the red box is the sample area (Figure 5).
Figure 4. Wanfoshan–Longhekou Reservoir (Wanfo Lake) Scenic Area in Shucheng County, Lu’an
City, Anhui Province (Beijing No. 2).
Figure 5. Data of sample area.
23


---

Agronomy 2023, 13, 635
The reference basis of land use types in natural reserves in Anhui Province is the
Technical Speciﬁcation for Remote Sensing Monitoring of Human Activities in natural
reserves (HJ1156-2021). Considering the actual needs of the Anhui natural satellite remote
sensing detection project, 10 different classes are distinguished (mineral resources devel-
opment, industrial development, energy development, tourism development, transport
development, aquaculture development, agricultural development, settlements and other
activities, forest management, and engineering construction). Then, by adjusting the change
map spot of natural reserves, two types of label data for the change/no change in natural
reserves are made, in which the numbers of changed and unchanged pixels are 26,316,288
and 659,386,879, respectively. The remote sensing images and label data are trimmed to
a size of 256 pixels × 256 pixels with no overlap, and they are randomly divided into the
training set, test set, and validation set in a ratio of 7:2:1, with 7322, 2092, and 1046 pairs of
data blocks, respectively.
We also conduct experiments on another public CD dataset. The LEarning, VIsion and
Remote sensing CD (LEVIR_CD) is a large-scale public building CD dataset. It contains
637 ultra-high-resolution (VHR, 0.5 m/pixel) Google Earth image patches on a size of
1024 pixels × 1024 pixels. Owing to GPU memory capacity limitations, we cut the image
into small blocks of a size of 256 pixels × 256 pixels with no overlap and randomly divide
the dataset (train, test, and validation). Therefore, we obtain 7120, 2048, and 1024 pairs of
blocks for train, test, and validation, respectively.
3.2. Experimental Environment Conﬁguration and Evaluation Indicators
3.2.1. Experimental Environment Conﬁguration
Our proposed model uses PyTorch as a deep learning framework and uses JetBrains
PyCharm 2020 as the development platform; the development language is Python3.8, and
all models are trained and tested on computers conﬁgured as Intel Core (TM) i7-10700K
CPU and NVIDIA GeForce GTX 3080 Ti graphics cards. The same experimental parameters
are utilized in the experiments, including momentum (0.99), weight decay (0.0005), batch
size (8), running epochs (200), and initial learning (0.01). The gradient descent optimization
method used for the optimization model is stochastic gradient descent [26]. The data
enhancement strategy includes random ﬂipping, rotating, and Gaussian blur while loading
the image pairs. For simplicity, the best model validated after each training phase is used
to evaluate the test set.
3.2.2. Evaluating Indicator
We use the accuracy of the evaluation index precision, recall, harmonized mean of
precision and recall (F1), intersection ratio (IoU), and overall accuracy (OA) to evaluate the
accuracy for quantifying the effect of the evaluation model. The calculation formula of the
evaluation index is
precision =
TP
TP + FP
(13)
recall =
TP
TP + FN
(14)
F1 =
2
recall−1 + precision−1
(15)
IoU =
TP
TP + FN + FP
(16)
OA =
TP + TN
TP + TN + FN + FP
(17)
where TP, TN, FP, and FN express the number of true positive, true negative, false-positive,
and false-negative, respectively.
24


---

Agronomy 2023, 13, 635
4. Experimental Results and Analysis
Six models, namely, full convolutional Siamese difference (FC-Siam-Di), full convolu-
tional Siamese connection (FC-Siam-Conc), dual-task constrained deep Siamese convolution
network (DTCDSCN), ResNet34_CA network, BIT, and transformer-based Siam network
(ChangeFormer), are selected for comparison to verify the conﬁdence of our CD model.
We use our natural reserve CD dataset and the LEVIR_CD to verify the above-mentioned
CD network.
The results of the accuracy evaluation of the various methods are shown in Table 1.
The sample area is analyzed qualitatively to show the results of the CD task more intuitively.
Figure 6 illustrates the CD results of the sample areas of the natural reserves. Figure 6a
shows the results of visual interpretation of reference changes based on high-resolution
remote sensing imagery. Figure 7 illustrates the CD results of the public building CD
dataset LEVIR_CD.
Table 1. Evaluation of CD accuracy under different methods.
Method
Natural Reserve CD
LEVIR_CD
Precision
Recall
F1
IoU
OA
Precision
Recall
F1
IoU
OA
FC-Siam-
Conc
37.25
64.76
47.3
30.98
96.02
91.99
76.77
83.69
71.96
98.49
FC-Siam-Di
39.18
50.8
44.24
28.41
96.47
89.53
83.31
86.31
75.92
98.67
ResNet34-CA
43.55
44.68
44.11
28.29
96.87
86.13
80.63
83.29
71.36
98.35
BIT
69.37
41.55
51.97
35.11
97.20
89.24
89.37
89.31
80.68
98.92
DTCDSCN
52.30
73.3
61.04
43.93
97.42
88.53
86.83
87.67
78.05
98.77
ChangeFormer
68.55
53.89
60.34
43.21
98.04
92.05
88.80
90.40
82.48
99.04
CA-BIT
74.61
60.32
66.71
50.05
98.34
92.30
88.72
90.48
82.61
99.05
Note: All values are reported as a percentage (%). Black in bold indicates the best, and blue in bold is the second.
Figure 6. CD results under different methods (sample area).
25


---

Agronomy 2023, 13, 635
Figure 7. CD results under different methods (LEVIR_CD).
As observed from the comparison effect of Figure 6 and Table 1 in the natural reserves
CD dataset, the early full convolution of Siamese (difference and connection) network
changes has the lowest detection accuracy. The results of the change identiﬁcation can
only roughly extract the approximate extent of the change, but it is difﬁcult to obtain
detailed results of the change of real geographical entities. The ResNet34-CA network with
attention mechanism added to the residual network increases the receiving domain but
fails to effectively connect the dual time characteristics, which results in low accuracy, and
large blocks of change areas are under-judged in change recognition. The BIT network
adds a multi-layer transformer after the CNN, and it models the context information in
token-based space–time to enhance the original semantic features. However, it ignores the
effective extraction of high-level semantic features of the image. Obtaining good boundaries
is difﬁcult due to the dramatically changing areas (Figure 6e); the F1 is 0.5197 and the IoU
is 0.3511. DTCDSCN uses a multi-scale feature connectivity approach to increase channel
attention and SA in the deep Siamese FCN, which results in more distinguished features
and higher CD accuracy. There is a clear edge proﬁle and also some misjudgements in
the change recognition. The transformer-based Siamese network ChangeFormer uses a
hierarchical TE and a simple MLP decoder to effectively utilize the dual-temporal image
multi-level differential features to achieve high overall accuracy, delicately extract areas of
change, and obtain good boundaries. The CD accuracy of the CA-BIT algorithm is the best
26


---

Agronomy 2023, 13, 635
overall with an OA of 0.9834, an F1 of 0.6671, and an IoU of 0.5005, and obtains detailed,
realistic results of changes in geographical entities.
Table 1 shows that the present model still achieves better CD accuracy in the
LEVIR_CD public datasets than the latest ChangeFormer networks.
As shown in
Figure 7, compared with the detailed performance in the red box, the present model can
better express the small ground material changes, which further proves its effectiveness
and feasibility.
In conclusion, the CA-BIT method can be used in nature reserve CD datasets. This
model can effectively exert the advantages of high-resolution data to enrich spatial in-
formation. It can also obtain good CD results by extracting the semantic features and
enhancing bitemporal features. The proposed model has achieved a relatively good CD
effect compared with other methods. However, it also needs to be improved in the actual
application of human activity detection in natural reserves.
5. Conclusions
Natural reserves have many change categories, and the number of change samples
is much smaller than unchanged samples. To address these problems, we propose a
remote sensing image CD model CA-BIT that combines ResNet34-CA and BIT. The CA-BIT
model not only effectively extracts the global semantic features but also models the context
information in token-based space–time to enhance the original semantic features. As a
result, it reveals the changes in interest in the presence of dual-temporal images. In the
natural conservation area CD datasets, the CA-BIT model works better than other recent
deep learning-based models. The CA-BIT model still has better applicability and robustness
in the public CD dataset LEVIR_CD.
Author Contributions: Conceptualization, B.J., Z.C. and C.W.; methodology, B.J., Z.C. and C.W.; formal
analysis, C.W. and J.Z.; data curation, C.W.; writing—original draft preparation, B.J.; writing—review
and editing, Z.C., J.Z. and N.A.; visualization, N.A.; supervision, Z.C. and C.W.; funding acquisition,
C.W. and N.A. All authors have read and agreed to the published version of the manuscript.
Funding: This research was funded by the Natural Science Foundation of China (31971789), the
Excellent Scientiﬁc Research and Innovation Team (2022AH010005), and the National Key Research
and Development Project (2017YFB050420).
Institutional Review Board Statement: Not applicable.
Informed Consent Statement: Not applicable.
Data Availability Statement: https://justchenhao.github.io/LEVIR/ (accessed on 10 January 2023).
Acknowledgments: We thank all editors and reviewers for their valuable comments and suggestions,
which improved this manuscript.
Conﬂicts of Interest: The authors declare no conﬂict of interest.
References
1.
Authorless, Guiding Opinions on the Establishment of a Nature Reserve System with National Parks as the Mainstay, issued by
the State Ofﬁce of the Central Government, Green China. 2019; pp. 26–32. Available online: http://www.gov.cn/zhengce/2019-0
6/26/content_5403497.htm (accessed on 10 January 2023).
2.
Yang, Z.; Guo, S.; Lin, S.; Xu, Q. Analysis of the quantity type and spatial overlap of natural reserves in Guangdong Province. For.
Environ. Sci. 2021, 37, 54–60. [CrossRef]
3.
Singh, A. Review Article Digital change detection techniques using remotely-sensed data. Int. J. Remote Sens. 1989, 10, 989–1003.
[CrossRef]
4.
Huang, X.; Zhang, L.; Zhu, T. Building Change Detection from Multitemporal High-Resolution Remotely Sensed Images Based
on a Morphological Building Index. IEEE J. Sel. Top. Appl. Earth Obs. Remote Sens. 2013, 7, 105–115. [CrossRef]
5.
Chen, C.-F.; Son, N.-T.; Chang, N.-B.; Chen, C.-R.; Chang, L.-Y.; Valdez, M.; Centeno, G.; Thompson, C.A.; Aceituno, J.L. Multi-
Decadal Mangrove Forest Change Detection and Prediction in Honduras, Central America, with Landsat Imagery and a Markov
Chain Model. Remote Sens. 2013, 5, 6408–6426. [CrossRef]
6.
Fang, J.; Zhigang, Y.; Shengcai, G.; Qihu, X.; Yingqin, L.; Yali, S. Remote sensing monitoring of human activities in Guangdong
Province in national natural reserves based on high-resolution images. Guangdong For. Sci. Technol. 2022, 2, 038.
27


---

Agronomy 2023, 13, 635
7.
Zhai, P.; Li, S.; Hu, Y. Object-oriented land cover change detection of collaborative optical and radar remote sensing data. J. Agric.
Engineer. 2021, 37, 216–224.
8.
Brunner, D.; Lemoine, G.; Bruzzone, L. Earthquake Damage Assessment of Buildings Using VHR Optical and SAR Imagery. IEEE
Trans. Geosci. Remote Sens. 2010, 48, 2403–2420. [CrossRef]
9.
Shi, W.; Zhang, M.; Zhang, R.; Chen, S.; Zhan, Z. Change Detection Based on Artiﬁcial Intelligence: State-of-the-Art and
Challenges. Remote Sens. 2020, 12, 1688. [CrossRef]
10.
Daudt, R.C.; Le Saux, B.; Boulch, A. Fully Convolutional Siamese Networks for Change Detection. In Proceedings of the 2018
25th IEEE International Conference on Image Processing (ICIP), Athens, Greece, 7–10 October 2018; pp. 4063–4067. [CrossRef]
11.
El Amin, A.M.; Liu, Q.; Wang, Y. Zoom out CNNs features for optical remote sensing change detection. In Proceedings of the 2017
2nd International Conference on Image, Vision and Computing (ICIVC), Chengdu, China, 2–4 June 2017; pp. 812–817. [CrossRef]
12.
Lei, T.; Zhang, Y.; Lv, Z.; Li, S.; Liu, S.; Nandi, A.K. Landslide Inventory Mapping From Bitemporal Images Using Deep
Convolutional Neural Networks. IEEE Geosci. Remote Sens. Lett. 2019, 16, 982–986. [CrossRef]
13.
Chen, J.; Yuan, Z.; Peng, J.; Chen, L.; Huang, H.; Zhu, J.; Liu, Y.; Li, H. DASNet: Dual Attentive Fully Convolutional Siamese
Networks for Change Detection in High-Resolution Satellite Images. IEEE J. Sel. Top. Appl. Earth Obs. Remote Sens. 2021, 14,
1194–1206. [CrossRef]
14.
Chen, H.; Shi, Z. A Spatial-Temporal Attention-Based Method and a New Dataset for Remote Sensing Image Change Detection.
Remote Sens. 2020, 12, 1662. [CrossRef]
15.
Liu, Y.; Pang, C.; Zhan, Z.; Zhang, X.; Yang, X. Building Change Detection for Remote Sensing Images Using a Dual-Task
Constrained Deep Siamese Convolutional Network Model. IEEE Geosci. Remote Sens. Lett. 2020, 18, 811–815. [CrossRef]
16.
Hu, J.; Shen, L.; Albanie, S.; Sun, G. Squeeze-and-Excitation Networks. IEEE Trans. Pattern Anal. Mach. Intell. 2019, 42, 2011–2023.
[CrossRef]
17.
Park, J.; Woo, S.; Lee, J.-Y.; Kweon, I.S. BAM: Bottleneck Attention Module. arXiv 2018, arXiv:1807.06514.
18.
Woo, S.; Park, J.; Lee, J.-Y.; Kweon, I.S. CBAM: Convolutional block attention module. In Proceedings of the European Conference
on Computer Vision, Munich, Germany, 8–14 September 2018. [CrossRef]
19.
Hou, Q.; Zhou, D.; Feng, J. Coordinate Attention for Efﬁcient Mobile Network Design. arXiv 2021, arXiv:2103.02907.
20.
Chen, H.; Qi, Z.; Shi, Z. Remote Sensing Image Change Detection with Transformers. IEEE Trans. Geosci. Remote Sens. 2021, 60,
1–14. [CrossRef]
21.
Bandara, W.G.C.; Patel, V.M. A Transformer-Based Siamese Network for Change Detection. arXiv 2022, arXiv:2201.01293.
22.
He, K.; Zhang, X.; Ren, S.; Sun, J. Deep residual learning for image recognition. In Proceedings of the IEEE Computer Society
Conference on Computer Vision and Pattern Recognition (CVPR), Las Vegas, NV, USA, 27–30 June 2016; pp. 770–778. [CrossRef]
23.
Vaswani, A.; Shazeer, N.; Parmar, N.; Jones, L.; Gomez, A.; Kaiser, L.; Polosukhin, I. Attention Is All You Need. arXiv 2017,
arXiv:1706.03762.
24.
Dosovitskiy, A.; Beyer, L.; Kolesnikov, A.; Weissenborn, D.; Zhai, X.; Unterthiner, T.; Dehghani, M.; Minderer, M.; Heigold, G.;
Gelly, S.; et al. An Image is Worth 16 × 16 Words: Transformers for Image Recognition at Scale. arXiv 2020, arXiv:2010.11929.
28


---

Agronomy 2023, 13, 635
25.
Hendrycks, D.; Gimpel, K. Gaussian Error Linear Units (GELUs). arXiv 2016. [CrossRef]
26.
Robbins, H.; Monro, S. A Stochastic Approximation Method. Ann. Math. Stat. 1951, 22, 400–407. [CrossRef]
Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
29


---

Citation: Zhang, S.; Ban, X.; Xiao, T.;
Huang, L.; Zhao, J.; Huang, W.; Liang,
D. Identiﬁcation of Soybean Planting
Areas Combining Fused Gaofen-1
Image Data and U-Net Model.
Agronomy 2023, 13, 863. https://
doi.org/10.3390/agronomy13030863
Academic Editor: Camilla Dibari
Received: 17 January 2023
Revised: 7 March 2023
Accepted: 13 March 2023
Published: 15 March 2023
Copyright:
© 2023 by the authors.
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
Identiﬁcation of Soybean Planting Areas Combining Fused
Gaofen-1 Image Data and U-Net Model
Sijia Zhang 1, Xuyang Ban 2, Tian Xiao 2, Linsheng Huang 2, Jinling Zhao 2,*, Wenjiang Huang 3
and Dong Liang 2,*
1
School of Internet, Anhui University, Hefei 230039, China
2
National Engineering Research Center for Analysis and Application of Agro-Ecological Big Data,
Anhui University, Hefei 230601, China
3
Key Laboratory of Digital Earth Science, Aerospace Information Research Institute, Chinese Academy of
Sciences, Beijing 100094, China
*
Correspondence: zhaojl@ahu.edu.cn (J.Z.); dliang@ahu.edu.cn (D.L.)
Abstract: It is of great signiﬁcance to accurately identify soybean planting areas for ensuring agri-
cultural and industrial production. High-resolution satellite remotely sensed imagery has greatly
facilitated the effective extraction of soybean planting areas but novel methods are required to further
improve the identiﬁcation accuracy. Two typical planting areas of Linhu Town and Baili Town in
Northern Anhui Province, China, were selected to explore the accurate extraction method. The 10 m
multispectral and 2 m panchromatic Gaofen-1 (GF-1) image data were ﬁrst fused to produce training,
test, and validation data sets after the min–max standardization and data augmentation. The deep
learning U-Net model was then adopted to perform the accurate extraction of soybean planting
areas. Two vital inﬂuencing factors on the accuracies of the U-Net model, including cropping size
and training epoch, were compared and discussed. Speciﬁcally, three cropping sizes of 128 × 128,
256 × 256, and 512 × 512 px, and 20, 40, 60, 80, and 100 training epochs were compared to optimally
determine the values of the two parameters. To verify the extraction effect of the U-Net model,
comparison experiments were also conducted based on the SegNet and DeepLabv3+. The results
show that U-Net achieves the highest Accuracy of 92.31% with a Mean Intersection over Union (mIoU)
of 81.35%, which is higher than SegNet with an improvement of nearly 4% in Accuracy and 10% on
mIoU. In addition, the mIoU has been also improved by 8.89% compared with DeepLabv3+. This
study provides an effective and easily operated approach to accurately derive soybean planting areas
from satellite images.
Keywords: remote sensing; data augmentation; parameter optimization; planting area extraction;
deep learning
1. Introduction
Soybean (Glycine max (L.) Merr.) is one of the most important oil-bearing crops around
the world. It is also one of China’s major food crops, which can be used to provide valuable
oil and protein constituents for both humans and livestock. The largest production areas are
in China’s three northeastern provinces [1]. To make a decision on the cultivation and trade
of soybean, it is highly important to ﬁgure out the planting areas and spatial distribution.
Traditional methods mainly rely on manual measurement and statistical sampling to
achieve statistical data, which are time-consuming, susceptible to subjective judgment,
labor-intensive, etc. The advancement of earth-observing techniques has greatly improved
the monitoring and extraction of crop planting and growth information, especially at a
large spatial scale. Remote sensing (RS) technology can provide spatial, spectral, and
temporal information of soybean, with macroscopic and dynamic characteristics. When RS
technology is applied to the monitoring of soybean, the speciﬁc properties and features can
be derived from various sensors.
Agronomy 2023, 13, 863. https://doi.org/10.3390/agronomy13030863
https://www.mdpi.com/journal/agronomy
30


---

Agronomy 2023, 13, 863
With the development of satellite RS technology, RS images have gradually become a
main data source for extracting crop planting information. RS technology has been widely
used with soybean crops including estimating the planting areas [2], yield estimation [3],
growth monitoring [4], detection and classiﬁcation of diseases and insect pests [5], etc.
It is obvious that a precise understanding of soybean planting areas and their geograph-
ical distribution is the prerequisite for various applications. In most previous studies,
single-source RS images have been adopted to extract soybean planting areas, mainly in-
cluding the MODerate Resolution Imaging Spectroradiometer (MODIS) series of satellites
of Gaofen, Landsat, and Sentinel. Chang et al. [6] applied a 500-meter time-sequential
composite MODIS to estimate corn and soybean areas for the dominant production areas
of the USA by taking advantage of low spatial and high temporal resolution MODIS data.
Huang et al. [7] identiﬁed the corn and soybean cropping areas using the random forest
(RF) classiﬁer and multi-temporal 16-meter-resolution GF-1 Wide Field of View (WFV)
imagery. Zhong et al. [8] developed an innovative phenology-based classiﬁcation method
to map corn and soybean via over 100 Landsat TM and ETM+ images. Multiple sets of
input variables and RF classiﬁers were jointly used to achieve accuracies higher than 88%.
Zhu et al. [9] integrated multi-temporal Sentinel-1/2 microwave and optical multispectral
data to map the spatial distribution of soybean through a stepwise hierarchical extraction
strategy. The RF proved to be superior to a Back-Propagation Neural Network (BPNN) and
Support Vector Machine (SVM). It can be found that multitemporal features of satellite im-
agery are mainly used to identify soybean information. The overall accuracies are generally
lower than 90%.
In recent years, the rapid development of Unmanned Aerial Vehicles (UAV) has
provided higher-resolution remote sensing imagery for soybean monitoring. Ran ¯delovi´c
et al. [10] adopted the vegetation indices (VIs) derived from three-channel UAV images
of Red, Green, and Blue (RGB) bands to predict soybean plant density. In addition to
commonly used machine learning algorithms, some Convolutional Neural Networks
(CNN)-based methods have been also used in accurately extracting soybean planting
areas. CNN consist of three layers, a convolutional layer, a max pooling layer, and a
fully connected layer, which can greatly improve the classiﬁcation accuracy of single or
multiple objects by learning deep features. Habibi et al. [11] used the You Only Look Once
version 3 (YOLOv3) object detection algorithm to accurately measure actual soybean plant
density, showing higher accuracy than the partial least squares and RF methods. Yang
et al. [12] collected RGB and multispectral images using a quad-rotor UAV and employed
the U-Net model to improve the soybean recognition accuracy. The results show that the
accuracy of the U-Net was the best when compared with DeepLabv3+, RF, and SVM. In
comparison, with centimeter-level spatial resolution UAV imagery, the spatial resolution
has been improved from a hundred-meter to sub-meter resolution for spaceborne satellites.
The improvement in spatial resolution has facilitated the use of deep learning algorithms
to improve the extraction accuracies of crop planting areas [13].
There are several inﬂuencing factors on the extraction of soybean planting areas, such
as RS images, classiﬁers, planting structure, and the area of the study space, etc. Soybean
and corn are the two crops that are generally misclassiﬁed during their growing seasons.
Both crops show similar spectral and textural features at the initial growth stages but the
indicative features can be explored in their middle and late growth seasons [14]. It is highly
necessary to ﬁnd the discriminative features between soybean and corn using remote-
sensing technology. The selection of imaging time for RS images is essential for accurately
identifying soybean planting areas. In addition to the RS images, classiﬁers are also factors
affecting accuracy. For example, the Simple Non-Iterative Clustering segmentation method
and the Continuous Naive Bayes classiﬁer were used to map the soybeans and corn in
Paraná state, Brazil, with a minimum global accuracy of 90% [15]. Xu et al. [16] developed a
deep learning approach, named DeepCropMapping (DCM), to dynamically map corn and
soybean. The DCM model signiﬁcantly outperformed the Transformer, RF, and Multilayer
Perceptron (MLP) methods. To improve the monitoring and classiﬁcation performance,
31


---

Agronomy 2023, 13, 863
multitemporal and multispectral RS data are generally input into the classiﬁers [17]. It is
inevitable that high computing power is required to generate a large number of training
samples for obtaining reliable and accurate performance. To increase work efﬁciency
in practice, it is signiﬁcant to map the soybean in a relatively short time. In this study,
a 2-meter-resolution fused GF-1 image with the appropriate imaging time was used to
identify soybean plating areas via the CNN-based U-Net model. The model is composed
of a contracting path and an expansive path, in which the U-shaped architecture and skip
connections are the outstanding features [18]. It is simple, efﬁcient, easy to understand,
and customizable.
Our highlights for this study are: (1) Fusing the 8-meter multispectral and 2-meter
panchromatic GF-1 satellite images to assist in the production of high-quality training
samples. (2) Using the intelligible and certiﬁed U-Net model to identify soybean planting
areas. (3) Comparing and discussing the two crucial parameters, image cropping size
and training epoch, which greatly affect the accuracy of the U-Net model to ﬁnd out the
optimal values. The main objective of this study was to optimally determine a U-Net
model for accurately extracting soybean planting areas, with the best cropping sizes and
training epochs based on high-resolution GF-1 fused imagery. An additional objective was
to validate the accuracy of the model by comparing the SegNet and DeepLabv3+. The two
networks are mainstream CNN architectures for image segmentation, which have been
usually adopted as comparison models.
2. Materials and Methods
2.1. Study Area
The study area was located in Guoyang County, spanning from 33◦27′ to 33◦47′ N
and 115◦53′ to 116◦33′ E, Bozhou City, Northern Anhui Province, China (Figure 1). The
soybean planting area reached 71,086.67 ha in 2022. Linhu Town and Biaoli Town were
selected as the study areas, which are important soybean planting areas in Guoyang County.
The two towns have ﬂat terrain and four distinct seasons, with an annual rainfall of about
800 mm. A warm–temperate semi-humid monsoon climate and sufﬁcient sunlight are
beneﬁcial to the growth of crops such as soybean, wheat, maize, etc.
 
Figure 1. Geographic locations of Biaoli Town and Linhu Town, Guoyang County, Bozhou City,
Anhui Province, China.
32


---

Agronomy 2023, 13, 863
2.2. Growth Stages of Soybean
Growth stages of soybeans are divided into vegetative growth stages and reproductive
growth stages. There are distinctive spectral and spatial characteristics for soybeans at
different stages. In addition, other crops (e.g., corn, sorghum, cotton) may also show similar
characteristics to soybeans, which causes trouble in accurately identifying soybean planting
areas. It is highly important to ﬁgure out the phenological stages for selecting appropriate
remote-sensing images [4]. When applying remote-sensing technology to the classiﬁcation
of soybeans, it is vital for ﬁnding out the optimal imagery. In this study area, soybeans
are generally sown in mid-to-late June and harvested in late September or early October
(Table 1).
Table 1. Primary soybean growth stages in the study area.
Month
June
July
August
September
October
Mid-
Late
Early
Mid-
Late
Early
Mid-
Late
Early
Mid-
Late
Early
Mid-
Phenological
stage
Sowing
Third node
Blooming
Seedling
emergence
Side branch
Podding
Maturity
2.3. Data Sources and Preprocessing
The GF-1 optical satellite was launched on 26 April 2013, which is the ﬁrst satellite of
the China High-resolution Earth Observation System (CHEOS). The satellite has broken
through key technologies of high spatial resolution, combination of multispectral and wide
coverage, etc., which was widely used in various ﬁelds (e.g., modern agriculture, disaster
prevention and reduction, resource and environment monitoring) [19–21]. According to
Table 1 and the optimal temporal selection for identifying soybeans [15], GF-1 satellite
images (Table 2) with 2-meter multispectral and 8-meter panchromatic spectral bands
were acquired on 18 August 2019 at blooming and podding stages of soybean. The in situ
experiments were also simultaneously carried out to collect the ground truth data. More
speciﬁcally, the samples were randomly selected in a large soybean ﬁeld and positioned
using a sub-meter GeoXH2008 handheld GPS receiver (Trimble, Westminster, CO, USA).
The positioned samples were then overlayed on the GF-1 imagery to select training datasets.
The radiometric correction and orthorectiﬁcation were ﬁrst carried out, and then the
NNDiffuse Pan Sharpening algorithm, proposed by the Rochester Institute of Technology
(RIT), was used to generate a 2-meter resolution fused image in ENVI (The Environment
for Visualizing Images, Exelis Visual Information Solutions, Inc., Broomﬁeld, CO, USA)
5.3 software.
Table 2. Technical parameters of payloads for GF-1 satellite.
Band
Number
Band Name
Spectral
Range (μm)
Spatial
Resolution (m)
Revisit
Cycle
Swath
(km)
P
Panchromatic
0.45–0.90
2
4 days
60
(Two
cameras)
B1
Blue
0.45–0.52
8
B2
Green
0.52–0.59
B3
Red
0.63–0.69
B4
NIR
0.77–0.89
2.4. Dataset Production
(1)
Image cropping
For a satellite remote sensing image, the size and data volume are much larger than a
picture photographed by a handheld camera. When a complete image is directly input into a
classiﬁer, especially for a CNN-based method, the computing capacity is generally incapable
of supporting the complex and interactive algorithms for a computer. In addition, the target
objects of soybeans are randomly distributed in a remote-sensing image. Consequently, the
33
