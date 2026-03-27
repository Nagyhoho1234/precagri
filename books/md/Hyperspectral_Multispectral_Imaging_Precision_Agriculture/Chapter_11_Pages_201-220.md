# Pages 201-220

*Source: Hyperspectral & Multispectral Imaging for PA, pages 201-220*

Agronomy 2024, 14, 602
5%9,
079,
1'6,
'9,
5'9,
0&$5,
(9,
&,
7&$5,
6,3,
5$56
5$56F
365,
35,&,
*
%
+,B
+,B
&85
596,
í
í
í
í
í





&RUUHODWLRQ
69,V

í
5%9,
6WUXFWXUDO,QGLFHV
&KORURSK\OO
&DURWHQRLG
;DQWKRSK\OO
3ODQW6WUHVV
Figure 8. Correlation statistics between different SVIs and the extent of leaf blast disease.
To further screen the discriminative ability of each SVI in leaf blast detection, the
mutual information (MI) method, which is computationally small and highly interpretive,
was used to rank the feature validity. The value of MI can be interpreted as the amount of
information shared between the variables. The higher the value, the greater the interdepen-
dence between the two variables. Mutual information captures not only linear relationships
between variables but also nonlinear relationships. The MI values between different SVIs
and leaf blast disease levels were calculated, and the results are shown in Figure 9.
5%9,
079,
'9,
5'9,
0&$5,
(9,
&,
7&$5,
6,3,
35,&,
*
&85
596,









0,9DOXH
69,V

Figure 9. Results of MI values for 21 spectral vegetation indices.
194


---

Agronomy 2024, 14, 602
As seen from Figure 9, the 13 SVIs with good correlation had different responses to
the detection ability of leaf blast. From the overall determination results, eight SVIs had
good discriminatory power with MI values greater than 0.5. In contrast, six SVIs, RBVI,
MTVI-2, DVI753,665, RDVI, MCARI-2, and EVI, had signiﬁcant discriminatory ability with
MI values greater than 0.80. The RBVI had the highest MI value (MI = 1.00), indicating that
our proposed SVIs have a strong early discrimination ability for leaf blast. Therefore, this
study used the six SVIs above with signiﬁcant discriminatory ability for separate modeling
to determine the best SVIs for leaf blast detection.
3.3. Results and Analysis of Leaf Blast Detection Based on Stacking Integrated Learning Models
To validate the effectiveness of our proposed SVIs and screen for the best SVIs, a
stacking integrated learning leaf blast early detection model was constructed by combining
multiple machine learning models (training model for 2022 data, testing model for 2023
data). The modeling results are shown in Table 3.
Table 3. Stacking model detection results for different SVIs.
SVIs
A
M
S
UA
(%)
OA
(%)
Kappa
(%)
RBVI
A
73
0
0
100.0
95.9
93.8
M
5
67
1
91.8
S
0
3
70
95.9
PA (%)
93.6
95.7
98.6
EVI
A
72
1
0
98.6
93.6
90.4
M
4
64
5
87.7
S
0
4
69
94.5
PA (%)
94.7
92.8
93.2
RDVI
A
69
4
0
94.5
93.2
89.7
M
2
65
6
89.0
S
0
3
70
95.9
PA (%)
97.2
90.3
92.1
DVI753,665
A
71
2
0
97.3
91.3
87.0
M
9
59
5
80.8
S
0
3
70
95.9
PA (%)
88.8
92.2
93.3
MTVI-2
A
65
8
0
89.0
88.1
82.2
M
11
56
6
76.7
S
0
1
72
98.6
PA (%)
85.5
86.2
92.3
MCARI-2
A
65
8
0
89.0
87.7
81.5
M
11
56
6
76.7
S
0
2
71
97.3
PA (%)
85.5
84.9
92.3
Note: overall accuracy (OA); producer’s accuracy (PA); user’s accuracy (UA), asymptomatic (A); mild symptoms
(M); severe symptoms (S).
As can be seen in Table 3, all six SVIs after preliminary screening had good detection
accuracy, with an OA greater than 87.6% and Kappa greater than 81.5%. Compared with the
common SVIs (RDVI, etc.), the newly developed RBVI had the highest detection accuracy
with an OA and Kappa of 95.9% and 93.8%, respectively. Compared with the second-best
EVI, it had further improved leaf blast detection accuracy with a 2.3% improvement in
OA and 3.4% in Kappa. These results indicate that the proposed RBVI has good detection
accuracy in rice leaf blast detection and can better characterize leaf blast at different
disease levels.
In addition, a comparison of UA and PA for different disease levels is also shown in
Table 3. The results showed consistency with the overall detection accuracy. Compared
195


---

Agronomy 2024, 14, 602
with other SVIs, the precision of the RBVI in detecting UA and PA at different disease levels
was relatively good, especially showing that the RBVI had better sensitivity and speciﬁcity
on mild symptoms.
3.4. Comparison and Analysis of the Results of Leaf Blast Detection with Other Models
Based on the different SVIs, our models were compared and analyzed with AdaBoost,
SVM, RF, Lightgbm, and XgBoost models. The detection results of the RF, Lightgbm, and
XgBoost models are shown in Table S2, and the detection results of the AdaBoost and SVM
models are shown in Table 4. We selected the better two models (AdaBoost and SVM) from
ﬁve models, including AdaBoost, for further comparative analysis. The results show that
AdaBoost with SVM constructed based on the RBVI has the highest detection accuracy
from the perspective of different SVIs. Meanwhile, the modeling accuracy of the RBVI was
slightly higher than that of EVI, RDVI, and DVI753,665 and much higher than that of MTVI-2
and MCARI-2. This further indicates that the RBVI is signiﬁcantly sensitive to detecting
leaf blast and can characterize the disease more adequately. While analyzed from the
perspective of different models, better detection accuracy (OA > 85.8% and Kappa > 78.7%)
was achieved in both SVM and AdaBoost modeling. Among them, the SVM leaf blast
detection modeling with the RBVI had higher accuracy with an OA and Kappa of 95.4%
and 93.2%, respectively. However, compared with the stacking integrated learning model,
the detection accuracy of SVM still needs to be improved. Because of this, it can be seen in
the comparative analysis of different SVIs and different modeling approaches that the RBVI
can better characterize the disease characteristics of varying disease levels of rice early leaf
blast at the canopy scale. Using the stacking integrated learning model can help improve
the accuracy of early detection of rice leaf blast in the ﬁeld.
Table 4. AdaBoost and SVM model detection results for different SVIs.
Methods
SVIs
A
M
S
UA (%)
OA (%)
Kappa (%)
AdaBoost
RBVI
A
73
0
0
100.0
95.0
92.5
M
6
67
0
91.8
S
0
4
69
94.5
PA (%)
93.6
94.4
98.6
EVI
A
72
1
0
98.6
93.2
89.7
M
5
66
2
90.4
S
0
7
66
90.4
PA (%)
88.6
90.8
93.3
RDVI
A
71
2
0
97.3
91.8
87.7
M
7
60
6
82.2
S
0
3
70
95.9
PA (%)
91.0
92.3
92.1
DVI753,665
A
70
3
0
95.9
90.9
86.3
M
9
59
5
80.8
S
0
3
70
95.9
PA (%)
88.6
90.8
93.3
MTVI-2
A
61
12
0
83.6
87.2
80.8
M
8
62
3
84.9
S
0
5
68
93.2
PA (%)
88.4
78.5
95.8
MCARI-2
A
61
12
0
83.6
86.3
79.5
M
8
56
9
76.7
S
0
1
72
98.6
PA (%)
88.4
81.2
88.9
196


---

Agronomy 2024, 14, 602
Table 4. Cont.
Methods
SVIs
A
M
S
UA (%)
OA (%)
Kappa (%)
SVM
RBVI
A
73
0
0
100.0
95.4
93.2
M
5
67
1
91.8
S
0
4
69
94.5
PA (%)
88.4
78.4
90.8
EVI
A
70
3
0
95.9
93.2
89.7
M
4
65
4
89.0
S
0
4
69
94.5
PA (%)
94.6
90.3
94.5
RDVI
A
68
5
0
93.2
91.3
87.0
M
4
62
7
84.9
S
0
3
70
95.9
PA (%)
94.4
89.9
90.9
DVI753,665
A
69
4
0
94.5
90.4
85.6
M
8
59
6
80.8
S
0
3
70
95.9
PA (%)
89.6
89.4
92.1
MTVI-2
A
61
12
0
83.5
85.8
78.8
M
8
58
7
79.5
S
0
4
69
94.5
PA (%)
88.4
78.4
90.8
MCARI-2
A
61
12
0
83.5
85.8
78.8
M
8
58
7
79.5
S
0
4
69
94.5
PA (%)
88.4
78.4
90.8
Note: overall accuracy (OA); producer’s accuracy (PA); user’s accuracy (UA), asymptomatic (A); mild symptoms
(M); severe symptoms (S).
4. Discussion
Early detection of rice leaf blast is vital for scientiﬁc management and early control of
rice ﬁelds. In the existing research, most researchers have used spectroscopic technology to
carry out an in-depth analysis of early disease detection at the leaf scale of rice, explored
the spectral response mechanism and change rule of early disease stress on rice leaves, and
achieved better research results. However, this cannot be used and promoted on a large
scale outdoors. At the canopy scale, especially in low-altitude remote sensing, it has been
documented that using UAVs with spectral sensors for disease detection of crop diseases
has a high potential for application [39,40]. However, there is still inapplicability in the
early detection of diseases [41]. Therefore, in this study, a rice leaf blast spectral vegetation
index (RBVI) was proposed based on UAV hyperspectral remote sensing data to improve
the accuracy of early detection of rice leaf blast in the ﬁeld.
The high accuracy and separability of the RBVI are due to the structure of the spectral
vegetation index, the determination of spectral and differential spectral wavelengths, and
the weighting coefﬁcients. For the vegetation index structure, it has been shown in existing
studies that the use of three-wavelength or feature construction of SVIs can further improve
the ability of spectral detection of crops [42]. The reason is that, in general, compared
with two-wavelength vegetation indices, three-wavelength vegetation indices can obtain
richer crop information with better stability and accuracy—for example, plant senescence
reﬂectance index (PSRI) and healthy index (HI) for monitoring crop senescence and stress.
Also, how the three wavelengths are combined for computing is particularly important,
which is key to further improving the variability among different substances (different
disease levels). At the same time, this combination operation also needs to be determined
by combining the special spectral response change law of other detection substances. For
example, in this study, by analyzing the spectral response law of healthy, mildly infected,
197


---

Agronomy 2024, 14, 602
and severely infected rice leaf blast, it was concluded that in the red and near-infrared
spectral region, the spectral reﬂectance showed the change rule of increasing and decreasing
with the increase in disease level, respectively.
Moreover, after the spectral reﬂectance curve was processed by ﬁrst-order differentia-
tion, it showed a gradual decrease in differential spectral reﬂectance with increased disease
level in the red-edge region. It is the combination of the spectral response law and the use
of combinatorial operations that further highlights this variability. As for the determination
of the optimal spectral wavelength and differential spectral wavelength, it has been shown
in previous studies that the correlation between diseases and crops can show a speciﬁc
spectral response [43], and this response can be used for crop disease detection. And in
this study, Fisher’s discriminant analysis and exhaustive algorithm methods were used
to screen the spectral wavelengths and differential spectral wavelengths in the vegetation
index of RBVIs that were best correlated with different disease levels of leaf blast, respec-
tively. In this way, it was determined that the selected spectral wavelengths had a higher
correlation with the differential spectral wavelengths for leaf blast. Finally, based on the
training data, a ﬁtting analysis was performed by Fisher’s linear discriminant method to
determine the better weighting coefﬁcients in the RBVI, which were used to improve the
differentiability of the RBVI for early diseases.
To show the ability of the RBVI to detect leaf blast in canopy rice, we used JM dis-
tance [2] and the probability histogram [23] for further demonstration and comparative
analysis with EVI and MCARI-2. As shown in Table 5, EVI, MCARI-2, and RBVI were
distinguishable (JM distance > 1.0) among different leaf blast levels. Among them, our
proposed RBVI performed best. The JM distances between A and M and M and S were
greater than 1.5, which did not reach the best standard threshold for interclass separability
(JM distance > 1.8) but still had better separability than EVI and MCARI-2. Also, the low
interclass separability of neighboring disease levels was expected. The reason is a greater
similarity in the early spectral data of diseases acquired by UAV hyperspectral remote
sensing, especially between neighboring disease levels. And a better interclass separability
was presented between A and S with a JM distance of 2.0. Meanwhile, we constructed
a probability histogram to demonstrate more intuitively the discriminatory ability of the
EVI, MCARI-2, and RBVI in the early detection of leaf blast (Figure 10). It can be seen
that the probability distribution of the RBVI has less overlap between different leaf blast
levels, followed by the EVI, and the worst is MCARI-2. This indicates that the RBVI has
better discriminatory ability compared to the EVI and MCARI-2. Therefore, as a whole, the
proposed RBVI has a stronger discriminative ability for early leaf blast levels.
Table 5. JM distances for different leaf blast levels for RBVI, EVI, and MCARI-2.
SVIs
[A, M]
[A, S]
[M, S]
EVI
1.59
1.99
1.39
MCARI-2
1.03
1.93
1.37
RBVI
1.65
2.00
1.52
Note: JM distance between 0 and 1 indicates that SVI has interclass separability, JM distance between 1 and 1.8
means that SVI has some interclass separability, and JM distance between 1.8 and 2.0 suggests that SVI has good
interclass separability. A: asymptomatic, M: mild symptoms, S: severe symptoms.
Qualitative studies can generally be processed and analyzed using traditional statis-
tical analysis methods. However, UAV hyperspectral remote sensing for detecting rice
leaf blast in the ﬁeld is susceptible to the external environment and manual investigation
factors, so more complex processing and analyzing methods, such as machine learning
(ML) algorithms, are needed. Recently, ML algorithms have been successfully applied in
disease detection in various food crops, such as wheat, corn, peanut, and rice.
198


---

Agronomy 2024, 14, 602
 
 
 

















&HQWHURIWKHLQWHUYDO
5%9,














3UREDELOLW\
$V\PSWRPDWLF
0LOG6\PSWRPV
6HYHUH6\PSWRPV
$
$V\PSWRPDWLF
0LOG6\PSWRPV
6HYHUH6\PSWRPV

































3UREDELOLW\
&HQWHURIWKHLQWHUYDO
(9,
%
3UREDELOLW\
$V\PSWRPDWLF
0LOG6\PSWRPV
6HYHUH6\PSWRPV























&HQWHURIWKHLQWHUYDO
0&$5,
&
Figure 10. Histogram of the probability of different leaf blast levels for RBVI, EVI, and MCARI-2.
(A) Histogram of the probability of different leaf blast levels for RBVI. (B) Histogram of the probability
of different leaf blast levels for EVI. (C) Histogram of the probability of different leaf blast levels for
MCARI-2.
SVM is a more commonly used ML algorithm in qualitative research and is widely
used in disease detection. Compared to other classiﬁcation algorithms, SVM’s excellent
correctness rate is due to using the structural rather than empirical principle of risk-
minimizing induction [44]. However, in our study, SVM did not achieve the best disease
detection results, and the model accuracy was second only to the stacking integrated
model because SVM overly pursues the transformation of nonlinear classiﬁcation in low-
dimensional space into linear variety in the high-dimensional area, which drives the model
into overﬁtting [45]. As an iteratively optimized ML classiﬁcation algorithm, AdaBoost can
train different classiﬁers for the same training set and assemble these classiﬁers to form a
stronger ﬁnal classiﬁer [46]. However, this study found that AdaBoost is not the best ML
algorithm in remote sensing for detecting early leaf blast disease in rice. The possible reason
for this is the presence of the external environment (light, wind speed) on the hyperspectral
data acquired by UAV remote sensing, affecting AdaBoost’s modeling accuracy. Although
the overall detection accuracy of the SVM and AdaBoost models did not meet expectations,
the modeling results from different SVIs showed that our proposed RBVI could obtain
disease characteristics of varying leaf blast disease levels more accurately than other SVIs.
199


---

Agronomy 2024, 14, 602
At the same time, under certain circumstances, the use of unique ML algorithms (e.g.,
SVM) is more prone to the risk of overﬁtting phenomena [47]. Therefore, to solve this
problem, we use an integrated learning algorithm that fuses multiple ML algorithms to
obtain a strong learner with better detection results. In this study, ﬁve ML algorithms, such
as RF, SVM, AdaBoost, Lightgbm, and Xgboost, were used to construct a strong learner
based on the principle of stacking integration, and LDA was used as the ﬁnal classiﬁer of
the model. Previous studies reported stacking models in different research areas, such as
crop nutrition detection, image recognition, and medical treatment. At the same time, it
had not been used for crop disease detection. In our study, the stacking model achieved the
best detection accuracy compared to the SVM and AdaBoost models. The stacking model
constructed based on the RBVI obtained the highest early detection accuracy (95.9% for
OA and 93.8% for Kappa). The possible reason is that the organic stacking of multiple ML
algorithms can draw the advantages of different algorithms and improve the generalization
and accuracy of the model. It also shows that using stacking integrated learning for crop
disease detection is successful.
To show the performance of the RBVI with the stacking model in detecting early leaf
blast in rice in the ﬁeld, Figure 11 shows a graph of the results of leaf blast detection in
rice in the area at different times. Also, to highlight the effects of early disease detection,
the water bodies in the ﬁeld were deﬁned as the same color as the bare soil. As shown in
Figure 11a, we calibrated the degree of disease in the ground survey, with blue markers for
mild and other features for severe. Our comparative analysis revealed great consistency
between the areas of different disease levels of leaf blast detected by the RBVI stacking
model on 18 July 2023 and the areas of the ground survey. At the same time, the site of
leaf blast disease increased with increasing time of infection (without control), which is
consistent with the law of disease spread. The large area of disease in the lower right corner
of the image is due to the fact that this is the location of the water source of the ﬁeld, where
the disease occurs more severely due to the effects of water temperature and water ﬂow.
(a) 
(b) 
(c) 
(d) 
Figure 11. Graphs showing the results of early detection of rice leaf blast in the ﬁeld at different
times. (a) Original image; (b) classiﬁcation result on 18 July; (c) classiﬁcation result on 22 July;
(d) classiﬁcation result on 26 July.
In summary, the early detection models for rice leaf blast proposed in this study have
achieved relatively promising research results. However, here, we have to elaborate on
the study’s limitations. The UAV hyperspectral images were all chosen to be acquired
when the weather was clear and cloudless to reduce the interference of weather and other
external environments on the data and models. In addition, a single rice variety was used
for the experiment to more accurately assess the susceptibility of RBVI to leaf blast in the
ﬁeld. In our future research, we will consider acquiring UAV hyperspectral images from
multiple regions and in different weather environments to enhance the diversity of data
and thus further improve the model’s generalization ability. Meanwhile, combining rice
200


---

Agronomy 2024, 14, 602
growth environment information with remote sensing spectral information for research
prediction and forecasting of rice blast disease will also be the focus of our future research.
5. Conclusions
In this study, a leaf blast-speciﬁc vegetation index, RBVI, was developed by extracting
the information on the spectral reﬂectance of a rice canopy from hyperspectral images
acquired by UAV remote sensing to achieve qualitative detection of asymptomatic, mildly
symptomatic, and severely symptomatic leaf blast-infected rice in the ﬁeld. In order to
more signiﬁcantly highlight the characteristics of different disease levels of leaf blast, we
determined the index structure of the RBVI by combining the characteristics of spectral
reﬂectance variation with monotonicity analysis. Then, the best spectral features for
calculating the RBVI were screened by correlation analysis and exhaustive search to ensure
that the screened spectral features had better sensitivity and speciﬁcity for different disease
degrees of leaf blast. The results showed that the stacking model for early detection of leaf
blast constructed based on the RBVI had the highest detection accuracy, with an OA and
Kappa of 95.9% and 93.8%, respectively. The results were also slightly improved compared
to the SVM model constructed based on the RBVI with the AdaBoost model. In addition,
in order to further indicate the separability of the RBVI for leaf blast, JM distance and a
probability histogram were used for comparative analysis. The analysis results showed
that the RBVI had a stronger ability to discriminate and differentiate early leaf blast classes
compared to other SVIs. Therefore, combining the RBVI with the stacking model can help
to improve the detection accuracy of early leaf blast in the ﬁeld and detect the early signs
of rice blast in time. The application of this method can not only reduce the inﬂuence of
environmental factors such as light changes to a certain extent and improve the accuracy
of early detection of rice leaf blast in the ﬁeld, but it can also reduce the use of chemical
pesticides before the spread of the disease by early intervention, thus reducing the negative
impact on the environment.
Supplementary Materials: The following supporting information can be downloaded at: https:
//www.mdpi.com/article/10.3390/agronomy14030602/s1, Table S1: Spectral vegetation indices
used in this study and their formulations; Table S2: RF, Lightgbm and XgBoost model detection
results; Table S3: Stacking model parameter [48–59].
Author Contributions: D.Z.: methodology, software, validation, formal analysis, visualization,
investigation, data curation, resources, writing—original draft, writing—review and editing. Y.C.:
formal analysis, validation, data curation, investigation, resources. J.L. (Jinpeng Li): data curation,
software. Q.C.: data curation, software. J.L. (Jinxuan Li): data curation, visualization. F.G.: data
curation, investigation. T.X.: methodology, validation, investigation, funding acquisition, project
administration, supervision. S.F.: data curation, resources, validation, software. All authors have
read and agreed to the published version of the manuscript.
Funding: This research was supported by a grant from the Liaoning Province Applied Basic Research
Program Project (2023JH2/101300120) and the National Natural Science Foundation of China Youth
Program (32201652).
Data Availability Statement: The raw data supporting the conclusions of this article will be made
available by the authors on request.
Conﬂicts of Interest: The authors declare no conﬂict of interest.
References
1.
Tian, L.; Xue, B.; Wang, Z.; Li, D.; Yao, X.; Cao, Q.; Zhu, Y.; Cao, W.; Cheng, T. Spectroscopic detection of rice leaf blast infection
from asymptomatic to mild stages with integrated machine learning and feature selection. Remote Sens. Environ. 2021, 257, 112350.
[CrossRef]
2.
Feng, S.; Zhao, D.; Guan, Q.; Li, J.; Liu, Z.; Jin, Z.; Li, G.; Xu, T. A deep convolutional neural network-based wavelength selection
method for spectral characteristics of rice blast disease. Comput. Electron. Agric. 2022, 199, 107199. [CrossRef]
201


---

Agronomy 2024, 14, 602
3.
Deng, Y.W.; Zhai, K.R.; Xie, Z.; Yang, D.Y.; Zhu, X.D.; Liu, J.Z.; Wang, X.; Qin, P.; Yang, Y.Z.; Zhang, G.M.; et al. Epigenetic
regulation of antagonistic receptors confers rice blast resistance with yield balance. Science 2017, 355, 962–965. [CrossRef]
[PubMed]
4.
Tian, L.; Wang, Z.; Xue, B.; Li, D.; Zheng, H.; Yao, X.; Zhu, Y.; Cao, W.; Cheng, T. A disease-speciﬁc spectral index tracks
Magnaporthe oryzae infection in paddy rice from ground to space. Remote Sens. Environ. 2023, 285, 113384. [CrossRef]
5.
Samanta, S.; Nayak, S.; Dhua, U.; Mukherjee, A.K. Genotypic-phenotypic diversity and distinctiveness among Magnaporthe
grisea isolates from rice and weed Echinochloa colonum. J. Phytopathol. 2021, 169, 581–596. [CrossRef]
6.
Hutt, C.; Bolten, A.; Huging, H.; Bareth, G. UAV LiDAR Metrics for Monitoring Crop Height, Biomass and Nitrogen Uptake: A
Case Study on a Winter Wheat Field Trial. PFG-J. Photogramm. Remote Sens. Geoinf. Sci. 2023, 91, 65–76. [CrossRef]
7.
Yang, B.; Zhu, W.X.; Rezaei, E.E.; Li, J.; Sun, Z.G.; Zhang, J.Q. The Optimal Phenological Phase of Maize for Yield Prediction with
High-Frequency UAV Remote Sensing. Remote Sens. 2022, 14, 1559. [CrossRef]
8.
Zheng, Q.; Huang, W.J.; Cui, X.M.; Shi, Y.; Liu, L.Y. New Spectral Index for Detecting Wheat Yellow Rust Using Sentinel-2
Multispectral Imagery. Sensors 2018, 18, 868. [CrossRef]
9.
Gorlich, F.; Marks, E.; Mahlein, A.K.; Konig, K.; Lottes, P.; Stachniss, C. UAV-Based Classiﬁcation of Cercospora Leaf Spot Using
RGB Images. Drones 2021, 5, 34. [CrossRef]
10.
Barreto Alcantara, A.A.; Ispizua Yamati, F.R.; Varrelmann, M.; Paulus, S.; Mahlein, A.-K. Disease incidence and severity of
Cercospora leaf spot in sugar beet assessed by multispectral unmanned aerial images and machine learning. Plant Dis. 2022, 107,
188–200. [CrossRef]
11.
Sonobe, R.; Sugimoto, Y.; Kondo, R.; Seki, H.; Sugiyama, E.; Kiriiwa, Y.; Suzuki, K. Hyperspectral wavelength selection for
estimating chlorophyll content of muskmelon leaves. Eur. J. Remote Sens. 2021, 54, 512–523. [CrossRef]
12.
Lapajne, J.; Knapic, M.; Zibrat, U. Comparison of Selected Dimensionality Reduction Methods for Detection of Root-Knot
Nematode Infestations in Potato Tubers Using Hyperspectral Imaging. Sensors 2022, 22, 367. [CrossRef] [PubMed]
13.
Zhao, L.; Zeng, Y.; Liu, P.; He, G.J. Band Selection via Explanations From Convolutional Neural Networks. IEEE Access 2020, 8,
56000–56014. [CrossRef]
14.
Al-Saddik, H.; Simon, J.C.; Cointault, F. Assessment of the optimal spectral bands for designing a sensor for vineyard disease
detection: The case of “Flavescence doree”. Precis. Agric. 2019, 20, 398–422. [CrossRef]
15.
Pham, Q.T.; Liou, N.S. The development of on-line surface defect detection system for jujubes based on hyperspectral images.
Comput. Electron. Agric. 2022, 194, 106743. [CrossRef]
16.
Zhang, C.; Kovacs, J.M. The application of small unmanned aerial systems for precision agriculture: A review. Precis. Agric. 2012,
13, 693–712. [CrossRef]
17.
Yang, S.; Zhang, H.Q.; Fan, W.M. Characteristic wavelengths selection of rice spectrum based on adaptive sliding window
permutation entropy. Food Sci. Technol. 2022, 42, e38922. [CrossRef]
18.
Marang, I.J.; Filippi, P.; Weaver, T.B.; Evans, B.J.; Whelan, B.M.; Bishop, T.F.A.; Murad, M.O.F.; Al-Shammari, D.; Roth, G. Machine
Learning Optimised Hyperspectral Remote Sensing Retrieves Cotton Nitrogen Status. Remote Sens. 2021, 13, 1428. [CrossRef]
19.
Crusiol, L.G.T.; Sun, L.; Sun, Z.; Chen, R.Q.; Wu, Y.F.; Ma, J.C.; Song, C.X. In-Season Monitoring of Maize Leaf Water Content
Using Ground-Based and UAV-Based Hyperspectral Data. Sustainability 2022, 14, 9039. [CrossRef]
20.
Anderegg, J.; Hund, A.; Karisto, P.; Mikaberidze, A. In-Field Detection and Quantiﬁcation of Septoria Tritici Blotch in Diverse
Wheat Germplasm Using Spectral-Temporal Features. Front. Plant Sci. 2019, 10, 473679. [CrossRef]
21.
Domingues Franceschini, M.H.; Bartholomeus, H.; van Apeldoorn, D.; Suomalainen, J.; Kooistra, L. Intercomparison of Unmanned
Aerial Vehicle and Ground-Based Narrow Band Spectrometers Applied to Crop Trait Monitoring in Organic Potato Production
(vol 17, 1428, 2017). Sensors 2017, 17, 2265. [CrossRef] [PubMed]
22.
Abdulridha, J.; Ampatzidis, Y.; Kakarla, S.C.; Roberts, P. Detection of target spot and bacterial spot diseases in tomato using
UAV-based and benchtop-based hyperspectral imaging techniques. Precis. Agric. 2020, 21, 955–978. [CrossRef]
23.
Su, J.Y.; Liu, C.J.; Coombes, M.; Hu, X.P.; Wang, C.H.; Xu, X.M.; Li, Q.D.; Guo, L.; Chen, W.H. Wheat yellow rust monitoring by
learning from multispectral UAV aerial imagery. Comput. Electron. Agric. 2018, 155, 157–166. [CrossRef]
24.
Abdulridha, J.; Batuman, O.; Ampatzidis, Y. UAV-Based Remote Sensing Technique to Detect Citrus Canker Disease Utilizing
Hyperspectral Imaging and Machine Learning. Remote Sens. 2019, 11, 1373. [CrossRef]
25.
Huo, L.N.; Persson, H.J.; Lindberg, E. Early detection of forest stress from European spruce bark beetle attack, and a new
vegetation index: Normalized distance red & SWIR (NDRS). Remote Sens. Environ. 2021, 255, 112240. [CrossRef]
26.
Liu, L.Y.; Dong, Y.Y.; Huang, W.J.; Du, X.P.; Ren, B.Y.; Huang, L.S.; Zheng, Q.; Ma, H.Q. A Disease Index for Efﬁciently Detecting
Wheat Fusarium Head Blight Using Sentinel-2 Multispectral Imagery. IEEE Access 2020, 8, 52181–52191. [CrossRef]
27.
GBT 15790-2009; Rules of Investigation and Forecast of the Rice Blast. 2009. Available online: https://www.chinesestandard.net/
AMP/Related.amp.aspx/GBT15790-2009 (accessed on 16 February 2024).
28.
Zhao, D.X.; Feng, S.; Cao, Y.L.; Yu, F.H.; Guan, Q.; Li, J.P.; Zhang, G.S.; Xu, T.Y. Study on the Classiﬁcation Method of Rice Leaf
Blast Levels Based on Fusion Features and Adaptive-Weight Immune Particle Swarm Optimization Extreme Learning Machine
Algorithm. Front. Plant Sci. 2022, 13, 879668. [CrossRef] [PubMed]
29.
Guan, Q.; Song, K.; Feng, S.; Yu, F.H.; Xu, T.Y. Detection of Peanut Leaf Spot Disease Based on Leaf-, Plant-, and Field-Scale
Hyperspectral Reﬂectance. Remote Sens. 2022, 14, 4988. [CrossRef]
202


---

Agronomy 2024, 14, 602
30.
Lee, C.C.; Koo, V.C.; Lim, T.S.; Lee, Y.P.; Abidin, H. A multi-layer perceptron-based approach for early detection of BSR disease in
oil palm trees using hyperspectral images. Heliyon 2022, 8, e09252. [CrossRef]
31.
Huang, L.S.; Wu, Z.C.; Huang, W.J.; Ma, H.Q.; Zhao, J.L. Identiﬁcation of Fusarium Head Blight in Winter Wheat Ears Based on
Fisher’s Linear Discriminant Analysis and a Support Vector Machine. Appl. Sci. 2019, 9, 3894. [CrossRef]
32.
Ahmadi, P.; Muharam, F.M.; Ahmad, K.; Mansor, S.; Abu Seman, I. Early Detection of Ganoderma Basal Stem Rot of Oil Palms
Using Artiﬁcial Neural Network Spectral Analysis. Plant Dis. 2017, 101, 1009–1016. [CrossRef]
33.
Fisher, M.C.; Henk, D.A.; Briggs, C.J.; Brownstein, J.S.; Madoff, L.C.; McCraw, S.L.; Gurr, S.J. Emerging fungal threats to animal,
plant and ecosystem health. Nature 2012, 484, 186–194. [CrossRef]
34.
Ham, J.; Yangchi, C.; Crawford, M.M.; Ghosh, J. Investigation of the random forest framework for classiﬁcation of hyperspectral
data. IEEE Trans. Geosci. Remote Sens. 2005, 43, 492–501. [CrossRef]
35.
Platt, J. Sequential Minimal Optimization: A Fast Algorithm for Training Support Vector Machines. In Advances in Kernel
Methods-Support Vector Learning; MIT Press: Cambridge, MA, USA, 1998; Volume 208.
36.
Freund, Y.; Schapire, R.E. A Decision-Theoretic Generalization of On-Line Learning and an Application to Boosting. J. Comput.
Syst. Sci. 1997, 55, 119–139. [CrossRef]
37.
Meng, Q. LightGBM: A Highly Efﬁcient Gradient Boosting Decision Tree. In Proceedings of the 31st Conference on Neural
Information Processing Systems (NIPS 2017), Long Beach, CA, USA, 4–9 December 2017.
38.
Chen, T.Q.; Guestrin, C.; Assoc Comp, M. XGBoost: A Scalable Tree Boosting System. In Proceedings of the KDD’16: Proceedings
of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, San Francisco, CA, USA, 13–17
August 2016; pp. 785–794.
39.
Abdulridha, J.; Ampatzidis, Y.; Qureshi, J.; Roberts, P. Laboratory and UAV-Based Identiﬁcation and Classiﬁcation of Tomato
Yellow Leaf Curl, Bacterial Spot, and Target Spot Diseases in Tomato Utilizing Hyperspectral Imaging and Machine Learning.
Remote Sens. 2020, 12, 2732. [CrossRef]
40.
Zhang, H.; Huang, L.; Huang, W.; Dong, Y.; Weng, S.; Zhao, J.; Ma, H.; Liu, L. Detection of wheat Fusarium head blight using
UAV-based spectral and image feature fusion. Front. Plant Sci. 2022, 13, 1004427. [CrossRef]
41.
Guo, A.; Huang, W.; Dong, Y.; Ye, H.; Ma, H.; Liu, B.; Wu, W.; Ren, Y.; Ruan, C.; Geng, Y. Wheat Yellow Rust Detection Using
UAV-Based Hyperspectral Technology. Remote Sens. 2021, 13, 123. [CrossRef]
42.
Cao, Z.S.; Cheng, T.; Ma, X.; Tian, Y.C.; Zhu, Y.; Yao, X.; Chen, Q.; Liu, S.Y.; Guo, Z.Y.; Zhen, Q.M.; et al. A new three-band spectral
index for mitigating the saturation in the estimation of leaf area index in wheat. Int. J. Remote Sens. 2017, 38, 3865–3885. [CrossRef]
43.
Huang, W.; Guan, Q.; Luo, J.; Zhang, J.; Zhao, J.; Liang, D.; Huang, L.; Zhang, D. New Optimized Spectral Indices for Identifying
and Monitoring Winter Wheat Diseases. IEEE J. Sel. Top. Appl. Earth Obs. Remote Sens. 2014, 7, 2516–2524. [CrossRef]
44.
Hesami, M.; Naderi, R.; Tohidfar, M.; Yoosefzadeh-Najafabadi, M. Development of support vector machine-based model and
comparative analysis with artiﬁcial neural network for modeling the plant tissue culture procedures: Effect of plant growth
regulators on somatic embryogenesis of chrysanthemum, as a case study. Plant Methods 2020, 16, 112. [CrossRef] [PubMed]
45.
Guo, Y.; Wang, X.L.; Huang, Y.M.; Xu, L. Collaborative driving style classiﬁcation method enabled by majority voting ensemble
learning for enhancing classiﬁcation performance. PLoS ONE 2021, 16, e0254047. [CrossRef]
46.
Zhang, Q.W.; Wang, Z.C.; Duan, S.H.; Cao, B.Y.; Wu, Y.T.; Chen, J.; Zhang, H.B.; Wang, M. An Improved End-to-End Autoencoder
Based on Reinforcement Learning by Using Decision Tree for Optical Transceivers. Micromachines 2022, 13, 31. [CrossRef]
47.
Yeom, S.; Giacomelli, I.; Menaged, A.; Fredrikson, M.; Jha, S. Overﬁtting, robustness, and malicious algorithms: A study of
potential causes of privacy risk in machine learning. J. Comput. Secur. 2020, 28, 35–70. [CrossRef]
48.
Haboudane, D.; Miller, J.R.; Pattey, E.; Zarco-Tejada, P.J.; Strachan, I.B. Hyperspectral vegetation indices and novel algorithms for
predicting green LAI of crop canopies: Modeling and validation in the context of precision agriculture. Remote Sens. Environ.
2004, 90, 337–352. [CrossRef]
49.
Roujean, J.-L.; Breon, F.-M. Estimating PAR absorbed by vegetation from bidirectional reﬂectance measurements. Remote Sens.
Environ. 1995, 51, 375–384. [CrossRef]
50.
Liu, H.; Huete, A. A feedback based modiﬁcation of the NDVI to minimize canopy background and atmospheric noise. IEEE
Trans. Geosci. Remote Sens. 1995, 33, 457–465. [CrossRef]
51.
Haboudane, D.; Miller, J.R.; Tremblay, N.; Zarco-Tejada, P.J.; Dextraze, L. Integrated narrow-band vegetation indices for prediction
of crop chlorophyll content for application to precision agriculture. Remote Sens. Environ. 2002, 81, 416–426. [CrossRef]
52.
Penuelas, J.; Frederic, B.; Filella, I. Semi-empirical indices to assess carotenoids/chlorophyll A ratio from leaf spectral reﬂectances.
Photosynthetica 1995, 31, 221–230.
53.
Chappelle, E.; Kim, M.; McMurtrey, J. Ratio Analysis of Reﬂectance Spectra (RARS): An Algorithm for the Remote Estimation of
the Concentrations of Chlorophyll A, Chlorophyll B, and Carotenoids in Soybean Leaves. Remote Sens. Environ. 1992, 39, 239–247.
[CrossRef]
54.
Merzlyak, M.; Gitelson, A.; Chivkunova, O.; Rakitin, V. Non-destructive optical detection of pigment changes during leaf
senescence and fruit ripening. Physiol. Plant. 1999, 106, 135–141. [CrossRef]
55.
Garrity, S.; Bohrer, G.; Maurer, K.; Mueller, K.; Vogel, C.; Curtis, P. A comparison of multiple phenology data sources for estimating
seasonal transitions in deciduous forest carbon exchange. Agric. For. Meteorol. 2011, 151, 1741–1752. [CrossRef]
203


---

Agronomy 2024, 14, 602
56.
Calderón Madrid, R.; Navas Cortés, J.; Lucena, C.; Zarco-Tejada, P. High-resolution airborne hyperspectral and thermal imagery
for early detection of Verticillium wilt of olive using ﬂuorescence, temperature and narrow-band spectral indices. Remote Sens.
Environ. 2013, 139, 231–245. [CrossRef]
57.
Mahlein, A.K.; Rumpf, T.; Welke, P.; Dehne, H.W.; Plumer, L.; Steiner, U.; Oerke, E.C. Development of spectral indices for detecting
and identifying plant diseases. Remote Sens. Environ. 2013, 128, 21–30. [CrossRef]
58.
Zarco-Tejada, P.; Miller, J.; Mohammed, G.; Noland, T.; Sampson, P. Chlorophyll Fluorescence Effects on Vegetation Apparent
Reﬂectance: II. Laboratory and Airborne Canopy-Level Measurements with Hyperspectral Data. Remote Sens. Environ. 2000, 74,
596–608. [CrossRef]
59.
Merton, R.; Huntington, J. Early simulation results of the ARIES-1 satellite sensor for multi-temporal vegetation research derived
from AVIRIS. In Proceedings of the Eighth Annual JPL Airborne Earth Science Workshop, Pasadena, CA, USA, 8–14 February 1999.
Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
204


---

Citation: Zou, C.; Zhu, X.; Wang, F.;
Wu, J.; Wang, Y.-G. Rapeseed Seed
Coat Color Classiﬁcation Based on
the Visibility Graph Algorithm and
Hyperspectral Technique. Agronomy
2024, 14, 941. https://doi.org/
10.3390/agronomy14050941
Academic Editor: Giovanni Cabassi
Received: 27 March 2024
Revised: 22 April 2024
Accepted: 26 April 2024
Published: 30 April 2024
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
Rapeseed Seed Coat Color Classiﬁcation Based on the Visibility
Graph Algorithm and Hyperspectral Technique
Chaojun Zou 1,2, Xinghui Zhu 1,*, Fang Wang 3,*, Jinran Wu 4 and You-Gan Wang 5
1
College of Information and Intelligent Science and Technology, Hunan Agricultural University,
Changsha 410125, China; zouchaojun@stu.hunau.edu.cn
2
School of Economics and Management, Changsha Normal University, Changsha 410125, China
3
Key Laboratory of Intelligent Computing and Information Processing of Ministry of Education and Hunan
Key Laboratory for Computation and Simulation in Science and Engineering, Xiangtan University,
Xiangtan 411105, China
4
Institute for Positive Psychology and Education, Australian Catholic University,
Banyo, Brisbane 4014, Australia; ryan.wu@acu.edu.au
5
School of Mathematics and Physics, The University of Queensland, St Lucia, Brisbane 4067, Australia;
you-gan.wang@uq.edu.au
*
Correspondence: zhuxh@hunau.edu.cn (X.Z.); fwang4@xtu.edu.cn (F.W.)
Abstract: Information technology and statistical modeling have made signiﬁcant contributions to
smart agriculture. Machine vision and hyperspectral technologies, with their non-destructive and
real-time capabilities, have been extensively utilized in the non-destructive diagnosis and quality
monitoring of crops and seeds, becoming essential tools in traditional agriculture. This work applies
these techniques to address the color classiﬁcation of rapeseed, which is of great signiﬁcance in
the ﬁeld of rapeseed growth diagnosis research. To bridge the gap between machine vision and
hyperspectral technology, a framework is developed that includes seed color calibration, spectral
feature extraction and fusion, and the recognition modeling of three seed colors using four machine
learning methods. Three categories of rapeseed coat colors are calibrated based on visual perception
and vector-square distance methods. A fast-weighted visibility graph method is employed to map the
spectral reﬂectance sequences to complex networks, and ﬁve global network attributes are extracted
to fuse the full-band reﬂectance as model input. The experimental results demonstrate that the
classiﬁcation recognition rate of the fused feature reaches 0.943 under the XGBoost model, conﬁrming
the effectiveness of the network features as a complement to the spectral reﬂectance. The high
recognition accuracy and simple operation process of the framework support the further application
of hyperspectral technology to analyze the quality of rapeseed.
Keywords: hyperspectral reﬂectance; visibility graph algorithm; vector-square distance; color
classiﬁcation; machine learning
1. Introduction
Rape (Brassica napus L.) is a signiﬁcant and widely grown oilseed crop whose seeds,
known as rapeseed, are rich in fatty acids and proteins and serve as the raw material not
only of edible vegetable oils but also of premium-grade proteins for animal feed. In general,
yellow rapeseed has a thinner seed coat, a lower percentage of hulls, and a larger embryo
compared to other colors. Research indicates that rapeseeds with a more yellowish and
lighter color tend to have higher oil content, as well as higher levels of oleic and linoleic
acids, while also exhibiting higher protein content and lower ﬁber content [1,2]. Since
the color of the rapeseed coat is controlled by its corresponding gene, it has become an
important trait for breeding. Yellow-seeded Brassica napus is a hybridization of other
varieties [3,4]. Therefore, it is of great value economically and very meaningful for breeding
to identify rapeseed coat color and screen lighter yellow seeds.
Agronomy 2024, 14, 941. https://doi.org/10.3390/agronomy14050941
https://www.mdpi.com/journal/agronomy
205


---

Agronomy 2024, 14, 941
Some researchers have explored various methods for the color recognition of rapeseed
seeds. Usually, there are several types: (1) Artiﬁcial visual recognition. The classiﬁcation of
rapeseed seed coat color through manual observation or a magnifying glass. (2) The use
of instruments, including colorimeters, color analyzers, and other instruments to measure
and analyze colors [1]. (3) Spectral analysis methods. Using equipment such as spec-
trophotometers, near-infrared spectroscopy, and Fourier transform infrared photoacoustic
spectroscopy to obtain spectral reﬂectance information, based on the principle of color
formation and the relationship between spectra, spectral data are used to analyze or identify
colors [5–7]. (4) Digital image analysis methods. Obtain images using a digital camera
or scanner, and use computer image processing software or other specialized software
for recognition [8,9]. In addition, yellow seeds are identiﬁed with the help of chemical
solutions [10]. Among them, visual methods are simple and convenient but rely on experi-
ence, lack uniﬁed standards, and have signiﬁcant differences. The objective results with a
certain degree of accuracy using optical and spectral analysis techniques have low accuracy
in color segmentation due to resolution reasons. The popularity of digital devices has
made the digital image analysis of rapeseed color an efﬁcient and non-destructive method.
Hyperspectral imaging technology can simultaneously obtain spectral information from
multiple bands, providing richer spectral information (including images and data) and char-
acterizing the inherent features of substances. Due to its high resolution and comprehensive
spectrum, it has achieved successful applications in many ﬁelds such as agriculture, geol-
ogy, and environment [11,12], for example, the identiﬁcation of rapeseed varieties and the
prediction of oleic acid, protein, and other components by hyperspectral [13,14].
Different species have speciﬁc reﬂectance absorption characteristics at different wave-
lengths. In traditional hyperspectral analysis techniques, spectral indices derived from
the combination of spectral values in one or more bands are often used as research vari-
ables. In studying plant traits, some spectral vegetation indices have been proposed, such
as NDVI, RVI, and DVI, and have been widely applied in remote sensing ﬁelds such as
soil and water [15]. At the same time, some scholars have constructed spectral indices
related to color, including the anthocyanin index (ARI) [16], carotenoid reﬂectance index
(CRI) [17,18], red to green ratio index (RGRI) [19], chlorophyll absorption index (CARI) [20],
photochemical vegetation index (PRI) [21,22], and improved chlorophyll absorption ratio
index (MCARI) [23,24]. Although these studies have achieved certain results, extracting
single or multiple spectral indices as parameter variables can result in the loss of some
information from hyperspectral data, thereby limiting their effectiveness in identifying or
inverting species varieties or traits. High-dimensional spectra can be viewed as sequences
or curves, whose features will be hidden in their topological structures [25]. A complex
network is a powerful tool for studying sequence topology relationships, by mining the
inherent properties between objects and the entire system. Given the advantages of this
technology in mining spectral reﬂectance sequences, in this work, we attempt to explore
the topological feature of hyperspectral reﬂectance from the network angle and build a
bridge between RGB-based machine vision systems and hyperspectral signals to challenge
the rapeseed coat classiﬁcation, which is a difﬁcult task in traditional rapeseed growth
diagnose, as mentioned above.
In practice, our goal is to achieve the following objectives:
•
Using vector and angular distance formulations for color difference calculations in the
RGB color space to achieve color calibration.
•
Constructing complex networks of spectral reﬂectance by fast-weighted visibility
graph algorithm.
•
Establishing an intelligent model for rapeseed seed coat color classiﬁcation by combin-
ing hyperspectral technology and machine vision systems.
By utilizing complex networks and machine learning methods, the precise automatic
recognition of rapeseed seed coat color can be achieved, which provides a scientiﬁc basis
for further exploring the close relationship between rapeseed color and other physical
206


---

Agronomy 2024, 14, 941
properties, as well as oil content, fatty acid composition, breeding research, and industrial
quality optimization.
The rest of the paper is structured as follows: in Section 2, we describe the material
preparation, data acquisition, and methodology. Section 3 presents the experimental results.
We give discussions and conclusions in Sections 4 and 5, respectively.
2. Materials and Methods
2.1. Data Acquisition and Preprocessing
Two original varieties of Brassica napus seeds are employed in our study, namely,
Xiangyou 708 and Xiangyou 710, of high oleic acid rapeseed. They were cultivated in the
paddy ﬁelds of Yunyuan Experimental Base (28°23′ N, 112°93′ E) at Hunan Agricultural
University, Changsha City, Hunan Province in September 2020 and harvested in April
2021. The two varieties, having been cultivated for numerous years, which are widely
promoted in the Hunan province of China, serve as representative examples in our study.
The SOC710 portable hyperspectral imager (Spectral range: 380∼1091 nm; Resolution:
4.9458 nm; Spectral channels: 128; Sensor material: CCD; Spatial pixels: 520; Spatial
resolution (Avg. RMS spot radius): <40 microns; Manufacturer: Surface Optics Corporation
of the United States) and its darkroom system are used to collect the rapeseed hyperspectral
data. The sample collection process strictly follows the spectral collection speciﬁcations.
Rapeseeds are placed ﬂat (see Figure 1) in a transparent petri dish in a dark room with
a light source. The hyperspectral imager is placed in a small task box 370 mm vertically
above the rapeseed samples. On each seed’s surface, the SOC710 hyperspectral imager is
used to measure the spectral reﬂectance ﬁve times randomly in some regions of interest
(ROIs) and followed by an arithmetic averaging operation, which is as the reﬂectance of the
sample. Meanwhile, the image color information of the three primary colors (red, green,
and blue) of the samples is collected in the same ROIs. We ﬁnally obtained 282 samples in
all, including 282 hyperspectral reﬂectance data and the corresponding RGB values.
Since the noise is always hidden at the end of bands, we remove the two ends of bands
to obtain the reﬂectance from 400 nm to 1000 nm. Then, we perform linear interpolation
with a resampling interval of 1 nm, and thus 601 reﬂectance values are obtained for each
sample. The reﬂectance values characterized the physical (e.g., seed coat color) and chemical
(e.g., content of components such as fatty acids, proteins) traits of the different samples of
rapeseeds. The spectral curves are smoothed and ﬁltered using the convolutional (Savitzky–
Golay) smoothing method with noise reduction. Finally, the spectral data are normalized.
Figure 1. Rapeseed samples.
2.2. Framework of the Classiﬁcation Model
The traits of rapeseed offspring are often reﬂected in their seed coat color; therefore,
identifying and classifying seed coat color will help screen high-quality offspring for
breeding and cultivation. For example, the genetic improvement of yellow-seeded rapeseed
has garnered more attention than other color variations within the spectrum of rapeseed
due to its favorable characteristics such as reduced lignin content, elevated oil content,
and increased protein content.
As stated above, in traditional agriculture, relying on human eye recognition is inefﬁ-
cient and has a high error rate, which motivates us to develop an intelligent approach to
fulﬁll this task. In this work, modern tools, machine vision technology, and hyperspectral
technology are employed for our consideration. We aim to establish a bridge between
them. Our model framework is shown in Figure 2. In the following, we present the color
207


---

Agronomy 2024, 14, 941
calibration process by machine vision system (Section 2.3). Then, we introduce a tool that
prevails in the ﬁeld of time series analysis, the visibility graph algorithm, which is used to
extract hyperspectral intrinsic features (Section 2.4). Next, the four classiﬁers are introduced
brieﬂy in Section 2.5, which will be used to execute the classiﬁcation task. Finally, four
indicators are given in the Section 2.6 to evaluate the performance of the models.
Figure 2. Framework of recognition model based on the hyperspectral technology and complex
network analysis. The abbreviation “VG” means visible graph algorithm, and “W3C” refers to World
Wide Web Consortium.
2.3. Color Calibration
Color calibration is necessary for the task of seed color separation. It is often performed
by colorimeters, color cards, artiﬁcial vision, and machine vision systems. Ensuring deﬁnite
standards and processes is key to accurately comparing the color of rapeseed from different
batches. The RGB color space (which refers to red, green, and blue, respectively) is the
most commonly used color system in machine vision. In what follows, we introduce
vector-angular distance to fulﬁll the task of color calibration.
2.3.1. Vector-Angular Distance (VAD)
The Vector-Angular Distance (VAD) color difference equation is a method used to
quantify the difference between two colors in the RGB color space [26–28]. The VAD
equation [29] takes into account both the magnitude and the angular information of the
color vectors, as deﬁned by
dist =

S2r · wr · (r1 −r2)2 + S2g · wg · (g1 −g2)2 + S2
b · wb · (b1 −b2)2
(wr + wg + wb) · 2552
+ θ2 · Sθ · Sratio,
(1)
where wr, wg, and wb are the weights of the human eye’s sensitivity to changes in the red,
green, and blue components, respectively, with the range [0,1] (in this work, we took the
equality weight for them). Si, i = r, g, b denotes the importance of the R, G, and B color
channels, respectively, determined by
Si = min

3(i1 + i2)
r1 + r2 + g1 + g2 + b1 + b2
, 1

,
i = r, g, b.
(2)
208


---

Agronomy 2024, 14, 941
Subscripts 1 and 2 denote two different colors. θ is the normalized angle between two
color vectors in RGB space, given by
θ = 2
π · arccos
⎛
⎝
r1 · r2 + g1 · g2 + b1 · b2

(r2
1 + g2
1 + b2
1) · (r2
2 + g2
2 + b2
2)
⎞
⎠.
(3)
Sθ is the contribution of the three colors’ difference to the vector angle of two colors to
be compared, which is adjusted by θ under the importance of each channel
Sθ = Sθr + Sθg + Sθb,
(4)
and
Sθi =
|i1−i2|
i1+i2
|r1−r2|
r1+r2 + |g1−g2|
g1+g2 + |b1−b2|
b1+b2
· S2
i ,
i = r, g, b.
(5)
and
Sratio = max(r1, r2, g1, g2, b1, b2)
255
(6)
According to Equations (1)–(6), the RGB values are dynamically adjusted to compen-
sate for the inhomogeneity of the RGB system. Thus, the distance between each pair of
colors composed of RGB is obtained.
2.3.2. Rapeseed Seed Color Calibration
Comparing the rapeseed seed colors involved in our experimental as shown in Figure 1
with the standard and extended colors in the W3C (https://www.w3.org/wiki/CSS3
/Color/Extended_color_keywords, accessed on 19 October 2023), referring to the world
wide web consortium, an international organization tasked with developing web technol-
ogy standards, 14 colors in the families of yellow, orange, and brown, namely, dark gray,
red, brown, dark brown, tan, maroon, orange, dark orange, coral orange-red, green yellow,
yellow, light yellow, and golden, are selected as benchmarks for the calibration of seed color,
as shown in Figure 3. According to the VAD method presented in Section 2.3.1, the distance
between the RGB values of the 14 colors and those of our 282 samples is calculated. The cat-
egory with the closest distance is taken as the color category of the samples. It shows that
the 282 samples are categorized into three color categories of coral (75 samples, denoted as
Class 0), brown (20 samples, denoted as Class 1), and dark brown (187 samples, denoted as
Class 2), whose corresponding HSV systems are (0.0448, 0.6863, 1), (0.0000, 0.7455, 0.6471),
(0.0833, 0.6733, 0.3961), respectively. The HSV color model is a color space, also known as
the hexane model, where H stands for Hue, which describes the position of color in the
color spectrum; S stands for saturation, which describes the vividness of color; and V stands
for Value, which is the luminance value of the color, with higher values indicating lighter
colors and lower values referring to darker colors. From the corresponding HSV values, it
can be concluded that the coral category of rapeseed is the lightest in color, followed by
the brown category, and the darkest in color is the dark brown category of rapeseed; thus,
the coral category of rapeseed owns a higher oil content and is a target for breeding and
industrial screening. In this respect, the identiﬁcation of seed color plays an important role
in predicting oil content and breeding. Because the different methods of light absorption
and scattering will lead to different colors on the seed’s surface, spectral reﬂectance is
an ideal measure used to characterize the color of the seed. To verify this visually, we
lay the above three categories of samples into a three-dimensional space constructed by
the top three principal components with the highest contribution of spectral reﬂectance,
as shown in Figure 4. The samples of the three categories are separated basically, which
prompts us to further study the identiﬁcation model of the seed color separation by using
the hyperspectral feature. We also extract nine color indices, as listed in Table 1, which are
highly related to the visual inspection of the seed coat color.
209


---

Agronomy 2024, 14, 941
Figure 3. Color card with RGB values. Tips: * according to the rule of W3C css-system (https:
//www.w3.org/TR/css-color-3/#css-system, accessed on 19 October 2023), authors can customize
the color values according to the environmental needs, we add a new color card, namely, darkbrown,
RGB (101, 67, 33), with reference to color-hex (https://www.color-hex.com/color/654321, accessed
on 19 October 2023), that is closer to the real rapeseed seed coat color to the color card family.
400
500
600
700
800
900
1000
Band (nm)
0
0.2
0.4
0.6
0.8
1
1.2
1.4
Reflectance
coral
brown
darkbrown
20
PC1
15
0
8
PC2
10
6
1
4
PC3
2
0
2
Figure 4. Main panel is the average spectral reﬂectance of rapeseed samples of the three categories;
insert is the scatter plot in a 3-dimensional space constructed by the three principal components of
the spectral reﬂectance.
Table 1. Nine selected color indices.
Name
Abbreviation
Formula
Source
1
chlorophyll absorption ratio index
CARI
(R750 −R705)/(R750 + R705)
Ref. [17]
2
photochemical reﬂectance index
PRI
(R531 −R570)/(R531 + R570)
Ref. [22]
3
red ratio spectral index
RRSI
R705/R910
Ref. [30]
4
green ratio spectral index
GRSI
R582/R910
Ref. [30]
5
red difference spectral index
RDSI
R418 −R610
Ref. [30]
6
green difference spectral index
GDSI
R421 −R536
Ref. [30]
7
red normalized difference spectral index
RNDSI
(R646 −R995)/(R646 + R995)
Ref. [30]
8
green normalized difference spectral index
GNDSI
(R568 −R988)/(R568 + R988)
Ref. [30]
9
blue normalized difference spectral index
RNDSI
(R531 −R571)/(R531 + R571)
Ref. [30]
210


---

Agronomy 2024, 14, 941
2.4. Visibility Graph Algorithm
Spectral reﬂectance is the ratio of the reﬂected ﬂux of a ground object in a certain wave-
length band to the incident ﬂux in that band, which contains two aspects of information,
namely, the data value and the order of bands. The spectral data value is of importance
for characterizing the characteristics of ground objects. However, it only represents the
absolute reﬂection of light from different wavebands on an object, but cannot reﬂect the
difference in their reﬂectance at different bands. We need a tool to effectively capture the
difference in the reﬂectance among every band associated with their order. Here, we use an
idea of the visibility graph (VG) algorithm [31] to transform each spectral reﬂectance series
into a network ﬁrstly, where the network nodes are the bands and the link among them
refers to the relationship of the reﬂectance according to visibility rules. It has the advantage
of retaining the information on the reﬂectance values and the order of bands. Then, ﬁve
network global attributes are extracted to be used for the complements to the full-band
reﬂectance data value. Finally, the full-band reﬂectance and the net attributes are fused to
be used as features and input into the intelligent models for seed color identiﬁcation.
2.4.1. Introduction of Visibility Graph Algorithm
The VG algorithm was proposed to analyze time series from a higher dimensional view.
With the merit of operability without any assumptions, the algorithm was widely applied
in various ﬁelds [32–36]. The process of VG consists of two parts: ﬁrstly, the reﬂectance
values are arranged on the axes as a bar chart in sequential order; then, a line is drawn
at the top of the bar chart according to the visibility criterion. The visibility criterion is
deﬁned below:
xk < xj + (xi −xj) · tk −tj
ti −tj
,
∀k ∈(i, j),
(7)
where t and x denote the horizontal and vertical coordinates, respectively. (ti, xi) and (tj, xj)
are two points, and (tk, xk) is a arbitrary point between them. According to this criterion, it
determines whether there is a link between two given bands and thus yields a so-called VG
network. Using this criterion on the hyperspectral data can reﬂect the relative values of the
spectral reﬂectance between any two bands. To capture more accurate information on the
relative changes in reﬂectance between two bands, in this work, we consider a weight edge
connection based on the original criterion. The edge weight is deﬁned as the angle between
the line connecting the reﬂectance of two visible bands and the horizontal direction,
wij = 1
2arctan( xi −xj
ti −tj
),
(8)
where xi and xj are the two points that satisfy Equation (7). Accordingly, the weighted VG
networks can be constructed by using the weighted links.
The idea of VG is simple, and the corresponding VG network possesses the proprieties
of connectivity, anisotropy, and afﬁne invariance, which makes it inherit the intrinsic
structural characteristics of the original series. However, when examining the visibility
between every pair of points, it is necessary to judge the value of each point between them
by Equation (7), which leads to high time complexity. Therefore, in this work, we use a
fast conversion algorithm based on the partition strategy introduced by [37]. The main
idea is: ﬁrstly, divide the original bands into left and right segments at maximum value;
then, starting from the maximum point, examine the visibility by comparing the angle
between adjacent two bands (given by Equation (7)) and traverse each point of the left
and right bands, respectively, meanwhile, the weight is calculated by Equation (8); and
lastly, continue the above connection process recursively until the band on both sides is no
longer divisible. Accordingly, by mapping every band into network nodes and using the
fast-weighted VG algorithm, 282 spectral-weighted VG networks can be obtained.
211


---

Agronomy 2024, 14, 941
2.4.2. Network Global Attributes
Complex networks are characterized by simplicity intuition, and structural
robustness [38,39]. For each hyperspectral reﬂectance signal, its VG network G = (N, L, W),
N is the node set of all nodes with the number n; L is the set of all links with the number l;
and W is the set of weight values of all links, with the element wij given by Equation (8).
(i, j) is a link between nodes i and j with the weight wij, (i, j ∈N). The interpretation of
the spectral data can be achieved by extracting its corresponding VG network topological
properties. To this end, ﬁve global network attributes are employed for our consideration.
(1) Clustering coefﬁcient
The clustering coefﬁcient characterizes the connectivity of the neighboring nodes of
a node. The global clustering coefﬁcient can be deﬁned as the average of the clustering
coefﬁcients of all nodes, or it can be expressed as the ratio of three times the number of
all triangles in the network to the ratio of all connected triples in the network. The two
deﬁnitions are formally different and not exactly equivalent, and the second deﬁnition is
used in this study, given by
⟨CC⟩= 1
n
n
∑
i=1
∑j̸=k wij · wik · wjk
max
j
(wij) ∑j̸=k wij · wik
.
(9)
(2) Assortativity coefﬁcient
The assortativity coefﬁcient measures the degree of similarity or interconnectedness of
nodes in a network and provides a quantitative way to analyze the network’s similarity
and connectivity patterns [38]. Positive assortativity coefﬁcients indicate that nodes tend to
interconnect with other nodes with similar or the same strength, which means that nodes
with similar properties are more likely to form connections. The weighted assortativity
coefﬁcient was developed by [40], calculated by
γ =
l−1 ∑(i,j)∈L wij · kw
i · kw
j −[l−1 ∑(i,j)∈L wij · (kw
i + kw
j )/2]2
l−1 ∑(i,j)∈L wij · (kw2
i
+ kw2
j )/2 −[l−1 ∑(i,j)∈L wij · (kw
i + kw
j )/2]2 ,
(10)
where kw
i is the weighted degree of node i, calculated as kw
i = ∑j∈N wij.
(3) Global efﬁciency
Global efﬁciency describes the speed and efﬁciency of information transfer between
any two nodes in a network. Global efﬁciency can be calculated by the following steps: for
each pair of nodes in the network, calculate its shortest path length (shortest path length).
The shortest path length is the sum of the minimum number of edges or weights required
for a connection between two nodes. The reciprocal of all the shortest path lengths is added
and divided by the total number of nodes in the network minus 1. Here, the reciprocal
indicates that the shorter the distance of the path, the more efﬁcient it is. The ﬁnal result
obtained is the global efﬁciency. The weighted efﬁciency (denoted by E f f) is computed
using an auxiliary connection-length matrix related to the edge weight [38], determined by
E f f =
1
n(n −1) ∑
i∈N ∑
j∈N,j̸=i
(dw
ij)−1,
(11)
where dw
ij is the shortest weighted path length between nodes i and j computed by Dijk-
stra’s algorithm.
(4) Structural entropy
In information theory, entropy is used to measure the uncertainty of information.
Structural entropy, on the other hand, is used to measure the complexity of the structure
of a system. Network structural entropy is a measure of the structural complexity of
a network [41,42]. A higher structural entropy of a network indicates a more complex
structure, implying a more even or diverse distribution of node degree values within
the network. Conversely, a lower structural entropy suggests a simpler structure, with a
212


---

Agronomy 2024, 14, 941
more concentrated or uneven distribution of node degrees. Calculating network structural
entropy is a common method used to assess network complexity; it is based on the entropy
of node degree distribution [43,44], which is determined by
Ent = −
n
∑
i=1
Ii · lnIi,
where Ii is the importance of node i, deﬁned by Ii = ki/ ∑i∈N ki, and ki is the degree of node
i. In calculating the structural entropy of the network, we excluded nodes with degree 0.
The two extreme values are Entmax = lnn when all nodes in the network have the
same degree, where Ii = 1/n while Entmin = [ln4(n −1)]/2, when the network has a
highly skewed distribution of node degrees, with some nodes having very high degrees
and others having very low degrees, where I1 = 1/2 and Ij = 1/[2(n −1)] for j > 1.
To mitigate the inﬂuence of the network size n on the Ent, we can normalize Ent using the
following approach to ensure that 0 ≤NEnt ≤1:
NEnt =
Ent −Entmin
Entmax −Entmin
= −2 ∑n
i=1 Ii · lnIi −ln4(n −1)
2lnn −ln4(n −1)
(12)
(5) Graph density
Graph density [38] is the ratio between the number of actual edges and the number of
possible edges in a network and measures how closely the nodes in the network interact
with each other and the connectivity of the graph. The graph density ranges from 0 to 1.
When the graph density is close to 1, it means that the nodes in the network are very tightly
connected and are close to being fully connected. When the graph density is close to 0,
it means that the nodes in the network are very sparsely connected, and the correlation
between the nodes is weak. The graph density only considers the number of edges and
does not consider the edge weights, which are calculated as follows:
ρ =
2l
n(n −1).
(13)
We brieﬂy conclude how the VG network works for the hyperspectral feature extrac-
tion as follows: Firstly, each hyperspectral reﬂectance curve is mapped into the weighted
network according to the fast-weighted VG algorithm. Each network can be represented
by a weighted adjacency matrix. Then, the ﬁve network attributes are calculated by using
Equations (9)–(13) based on the weighted adjacency matrix, which is used to characterize
the topological structure of each reﬂectance curve. As mentioned above, the VG network
inherits the intrinsic structural features of the original sequence, reﬂecting the relationship
between the reﬂectance of different bands. It can be considered complementary to the
full-band reﬂectance values. It is important to note that the network attributes cannot
replace the reﬂectance in our model since the VG network properties reﬂect the relationship
between the reﬂectances (relative difference) among every band rather than the reﬂectance
information itself. Next, the ﬁve attributes are combined as the network feature. The fusion
feature of the full-band reﬂectance values and the network feature is input into the intelli-
gent models (see the next subsection) to implement the rapeseed color classiﬁcation task,
which is expected to achieve higher accuracy.
2.5. Classiﬁers
As a central task in supervised learning, classiﬁcation has received widespread atten-
tion in various scientiﬁc ﬁelds. Up to now, lots of excellent classiﬁcation models have been
proposed. In this work, four classiﬁers, namely, Logistic Regression (Logit-R), Support
Vector Machines (SVM), Random Forests (RF), and Extreme Gradient Boosting (XGBoost,
we use xgboost with version number 1.7.6 in Python with version number 3.8.13), are em-
ployed for rapeseed color classiﬁcation. Logit-R is a classical generalized linear regression
213
