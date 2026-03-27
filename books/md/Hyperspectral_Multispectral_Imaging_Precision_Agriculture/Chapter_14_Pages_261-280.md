# Pages 261-280

*Source: Hyperspectral & Multispectral Imaging for PA, pages 261-280*

Agronomy 2024, 14, 1309
Chlorophyll is one of the most important pigments in plants; in the process of photo-
synthesis, chlorophyll plays a crucial role in facilitating energy conversion and sustaining
the growth and development of plants. Furthermore, it acts as a protective and regulatory
agent in maintaining plant health, thereby aiding in plant adaptation to external environ-
mental conditions [4]. Romina et al. [5] used different kinds of chlorophyll instruments
to determine the nitrogen content in crops by measuring the chlorophyll content of sweet
peppers. Warlles et al. [6] utilized a portable chlorophyll meter for measuring the chloro-
phyll content in sorghum leaves; a signiﬁcant correlation between photosynthetic pigments
extracted in DMSO and leaf nitrogen content was determined. The above studies have
indicated that chlorophyll content can be used to predict crop nitrogen requirements, assess
crop photosynthetic capacity, and determine nutritional levels [7]. Accurate monitoring of
the chlorophyll content in winter wheat can help prevent soil and water pollution caused
by excessive fertilization [8]. The traditional method of measuring chlorophyll content
involves sampling in the ﬁeld and conducting measurements in indoor laboratories [9].
This method is not only time-consuming and labor-intensive, but also yields delayed and
unstable results, greatly limiting the accuracy and timeliness of agricultural decision mak-
ing [10]. In modern precision agriculture, efﬁcient and non-destructive monitoring of crop
growth status is vital [11]. Remote sensing technology, as a novel detection approach,
enables the real-time acquisition of various spectral information of land cover on a large
scale and has been widely applied in modern agricultural management [12].
With the advancement of hyperspectral remote sensing technology, leaf reﬂectance-
based hyperspectral remote sensing is increasingly applied in the estimation of the chloro-
phyll content [13]. Currently, feature parameters selected based on maximum or local
extreme values have been widely used as sensitive spectral variables for detecting the
chlorophyll content [14]. Yoder et al. [15] found that the absorption, scattering, and trans-
mission properties of chlorophyll in the visible light spectrum were more easily detectable
and quantiﬁable. Saberioon et al. [16] estimated the chlorophyll content in the canopy
layer at different growth stages using vegetation indices, achieving an estimation accuracy
of R2 up to 0.78. Yang et al. [17] separately utilized the Modiﬁed Soil Adjusted Vegeta-
tion Index 2 (MSAVI2) and spectral reﬂectance at 800 nm to establish chlorophyll content
estimation models, with a modeling accuracy of R2 reaching 0.88. However, during the
dynamic growth period, effectively removing the interference signals, especially random
and low-frequency signals, poses challenges and issues [18]. Previous studies have found
that wavelet transform can effectively utilize hyperspectral reﬂectance data by preserving
both global and local spectral information, facilitating a better analysis and interpretation
of the data. Additionally, wavelet transform exhibits remarkable denoising capabilities as
it can separate noise from signals at different scales or frequencies, effectively reducing
the distortions caused by noise to enhance the accuracy of hyperspectral reﬂectance [19].
Liu et al. [20] used hyperspectral data, coupled continuous wavelet transform with the RF
method, to construct a model for estimating the nitrogen content in summer corn, achieving
remote sensing estimation of the nitrogen content and improving the modeling accuracy.
Cheng et al. [21] studied continuous wavelet transform, utilizing spectral data from 265 leaf
samples of 47 plants to effectively estimate the water content in the samples, with an
accuracy as high as 75%. The aforementioned studies indicate that continuous wavelet
transform can be utilized to enhance the modeling results for chlorophyll content detection.
Spectral indices are linear or nonlinear combinations of different sensitive bands,
and compared with a single band, the hyperspectral vegetation indices constructed by
screening bands based on the unique spectral characteristics of green vegetation contain
more adequate crop growth information [22]. The correlation matrix method was used
to select the optimal spectral bands with a high correlation to winter wheat chlorophyll
content among all of the available bands [23]. Hyperspectral remote sensing technology has
a ﬁner division of spectra, which provides the possibility of selecting bands with a strong
correlation with chlorophyll content in all of the available spectral bands for the construction
of the optimal spectral index. The aim of this study is to investigate the correlation changes
254


---

Agronomy 2024, 14, 1309
of winter wheat chlorophyll content through the wavelet transformation of hyperspectral
reﬂectance and spectral index selection. Subsequently, scales with poor correlation will
be eliminated, and machine learning models will be employed to construct prediction
models for the winter wheat chlorophyll content. The study will explore the impact of
different scales and machine learning model combinations on the accuracy of chlorophyll
content prediction, aiming to identify the optimal prediction model. Our goal is to propose
a prediction model for monitoring the chlorophyll content during the growth process of
winter wheat, providing a more precise and rapid scientiﬁc basis for the development of
modern agriculture.
2. Materials and Methods
2.1. Overview of the Experimental Area and Experimental Design
This experiment was conducted in 2019 at the China Institute of Water-Saving Agri-
culture in Arid Areas, Northwest A&F University (34◦17′44′′ N, 108◦4′25′′ E). The study
area is a typical dryland agricultural region in northwest China, characterized by a warm
temperate monsoon semi-humid climate, with rainfall concentrated from July to Septem-
ber. The average annual precipitation is approximately 632 mm, with an evaporation of
1500 mm, and an average temperature of around 12.9 ◦C. The soil texture in the test area
is heavy loam, the ﬁeld water holding of the 0–100 cm section is 24%, and the withering
water content is 8.5%. The pH of 0–20 cm sampled soil was 8.14, organic matter 12.0 g/kg,
total nitrogen content 0.89 g/kg, total phosphorus 0.60 g/kg, total potassium 14.10 g/kg,
alkaline nitrogen 55.3 mg/kg, effective phosphorus 8.21 mg/kg, and rapid potassium
132 mg/kg. Four N application levels were set up: N1: 100 kg/hm2, N2: 160 kg/hm2, N3:
220 kg/hm2, and N4: 280 kg/hm2. Four fertilizer types were set up: urea (U), slow-release
fertilizers (SRF), UNS1 (ratio of U to SRF is 3/7), and UNS2 (ratio of U to SRF is 1/4). The
experiments were conducted with no application of nitrogen fertilizer, and the control
(CK) was used as a baseline. The experiment consisted of 17 treatments, each treatment
was repeated three times, and the randomized block arrangement (positioning design)
was adopted. The area of each plot was 7 m × 3 m = 21 m2 and the sowing density was
180 kg/hm2. There was a 2 m wide protected area around the experimental area and a
0.5 m wide isolation zone was set up between two adjacent plots. The experimental design
was based on that of Tang et al. [24].
2.2. Data Acquisition
2.2.1. Remote Sensing Data Acquisition of Winter Wheat Canopy
This experiment was conducted on 31 March 2019 and 3 April 2020, respectively, using
an ASD Field-Spec 3 back-mounted ﬁeld spectrometer (Analytical Spectral Devices, Inc.,
Boulder, CO, USA). The weather was clear and windless with sufﬁcient sunshine on the day
of data measurement, and the measurement time was from 11:00 a.m. to 13:00 p.m. Three
representative samples were selected for each plot, and nine spectral curves were collected
from each sample at a time, and the average value was used as the spectral reﬂectance of
the sample, with a total of 68 sets of data collected.
2.2.2. Winter Wheat Chlorophyll Content Acquisition
On the day of hyperspectral data collection, the winter wheat chlorophyll content data
were acquired using the Soil and Plant Analyzer Development (SPAD-502, Inc., San Fran-
cisco, CA, USA) method. Prior to the measurements, the SPAD instrument was calibrated
using leaf samples with a known chlorophyll content. The measurements were conducted
on a clear, sunny day with ample sunlight. In order to minimize the sampling contingency,
three random leaves were selected within each experimental plot for data collection, with
their mean value serving as the measured value for each experimental plot.
255


---

Agronomy 2024, 14, 1309
2.3. Hyperspectral Data Preprocessing
2.3.1. SG Smoothing Processing
In order to reduce (eliminate) the impact of background noise, baseline drift, and
stray light on the spectral reﬂectance curve, this study applied Savitzky–Golay convolution
smoothing to the original spectral data in Origin 2023 (Origin Lab, Northampton, MA,
USA). In order to effectively remove noise while maintaining the trend information in the
data, a second-degree polynomial with nine smoothing points was used for function ﬁtting
and noise ﬁltering [25].
2.3.2. Continuous Wavelet Transform
Wavelet transform is a mathematical tool used to analyze the local features of the
signals, images, or data [26]. By convolving the signal with different scales and wavelet
basis functions, we revealed the local features of the signal in time and frequency. Wavelet
transform included Continuous Wavelet Transform (CWT) and Discrete Wavelet Transform
(DWT), with CWT providing more shape and position information on the absorption
features in vegetation spectra [27]. Meanwhile, within the scale range of 21–210, a sufﬁcient
level of resolution could be guaranteed to capture subtle variations in the signal, while also
avoiding excessive reﬁnement that may lead to noise ampliﬁcation [28]. In this study, CWT
was chosen, and the code was executed in MATLAB R2023a (Math Works Inc., Natick,
MA, USA) to perform the wavelet transform and to obtain data at different transformation
scales. The calculation formula is as follows:
ψa,b(λ) =
1
√aψ(λ −b)
a
(1)
Wf (a, b) =
 +∞
−oo f (λ)ψa,b(λ)dλ
(2)
where f (λ) is the crown height spectral reﬂectance, λ is the spectral band in the range of
350~1830 nm, ψa,b(λ) is the wavelet basis function, a is scale factor, and b is the transla-
tion factor.
2.4. Selection and Construction of Spectral Index
To reduce noise and atmospheric interference and highlight speciﬁc spectral features,
seven spectral indices, as shown in (Table 1), were selected. Among them, the relationships
between RI and TVI with plant chlorophyll content and leaf area index were strong, but
sensitivity decreased in the dense vegetation, mSR and mNDI optimized the specular
reﬂectance effect of leaves and were more sensitive to leaf changes, DI, NDVI, and SAVI
could reﬂect the background inﬂuences of the plant canopy and eliminate some errors [29].
Table 1. Selection of spectral indices.
Select Index
Computing Formula
Literature Number
Ratio vegetation index (RI)
Ri/R .
J
[30]
Triangular vegetation index (TVI)
0.5[120(Ri −R550)
[30]
200(R .
J −R550)]
Modiﬁed red edge simple ratio (mSR)
(Ri −R455)/(R .
J −R455)
[30]
Modiﬁed normalized difference index (mNDI)
(Ri + R .
J −2R455)
[30]
Difference index (DI)
(Ri −R .
J)
[30]
Soil-adjusted vegetation index (SAVI)
(1 + 0.16)
(Ri−R.
J)
(Ri+R.
J+0.16)
[30]
Normalized difference vegetation index (NDVI)
(Ri −R .
J)/(Ri + R .
J)
[30]
256


---

Agronomy 2024, 14, 1309
2.5. Model Construction
Based on the ﬁeld experiments, a total of 68 samples of chlorophyll content and
hyperspectral data of winter wheat canopy were collected. In this study, various optimal
spectral index combinations were constructed as the input variables. Three machine
learning methods, SVM, RF, and GA-BP, were employed for modeling the regression
prediction of the chlorophyll content in winter wheat. After removing the outliers, two-
thirds of the data were randomly selected as the training dataset and one-third as the
validation dataset. The average of multiple predictions by the machine learning models
was taken as the ﬁnal model ﬁtting result in this experiment.
2.5.1. RF
RF is an ensemble learning method that utilizes multiple decision trees to perform
classiﬁcation and regression tasks. In RF, each decision tree is trained on a random subset
of the training dataset [31]. Moreover, for each decision tree, node splitting is also based
on a randomly selected subset of features, thereby enhancing the model’s generalization
ability and reducing the risk of overﬁtting. During the training–testing process within
the decision tree model, it is necessary to traverse each feature and method to effectively
determine the optimal number of decision trees. After multiple rounds of training and
error analysis, the number of decision trees in the RF model was determined to be 100.
RF derives the ﬁnal prediction by averaging or voting on the predictions from each
tree, thus effectively improving the accuracy and robustness of the model [32]. This
model typically excels in handling large-scale datasets, high-dimensional features, and
addressing missing data issues. RF models also offer good interpretability, providing
feature importance rankings that aid in understanding the impact of different features on
prediction outcomes.
2.5.2. SVM
SVM is a binary machine learning algorithm that utilizes Gaussian and polynomial
kernels as the base kernel functions, and it optimizes the weight coefﬁcients using the
gradient descent algorithm [33]. It exhibits excellent generalization ability and robustness,
without overﬁtting issues, and has been widely applied in pattern recognition, classiﬁcation,
and small-sample regression analysis [34]. Following the principle of minimizing the cross-
validation error, the penalty coefﬁcients C and γ of the SVM model in this study are set to
20 and 0.02, respectively.
2.5.3. GA-BP
GA-BP is a machine learning method that combines the genetic algorithm with the
neural network. In traditional BP neural networks, the weights and bias parameters are
updated by a gradient descent algorithm, but this leads to a weak model generalization
ability due to the possibility of falling into problems such as local minima or overﬁtting.
To solve these problems, genetic algorithms can be introduced into BP neural networks
to optimize the parameters of the neural networks for a better performance and generaliza-
tion ability. The genetic algorithm is an optimization algorithm that simulates the process
of biological evolution and searches for optimal solutions through operations such as selec-
tion, crossover, and mutation [35]. Combining the genetic algorithm with the BP neural
network encodes the weights and bias parameters of the neural network as chromosomes,
and these parameters are optimized by operations such as crossover and mutation of the
genetic algorithm to obtain a better neural network model. By using BP neural networks
optimized based on genetic algorithms, the performance and generalization ability of the
model can be effectively improved, and the problem of falling into local optimal solutions
can also be avoided.
257


---

Agronomy 2024, 14, 1309
2.6. Model Accuracy Validation
(1)
Evaluation indicators
The model ﬁtting results were evaluated using the root mean square error (RMSE),
coefﬁcient of determination (R2), and the mean relative error (MRE)—the higher the R2, the
higher the prediction accuracy of the model, and the smaller the RMSE and MRE, the more
stable the prediction performance of the model and the more concentrated the prediction
results [36].
(2)
Signiﬁcance analysis
By calculating the Pearson correlation coefﬁcient and referring to the signiﬁcance test
table for correlation coefﬁcients, for a sample size of 66, to achieve a highly signiﬁcant
correlation level (p < 0.01) and ensure the accuracy of estimating chlorophyll content, the
correlation coefﬁcient should exceed 0.310 [37].
3. Results
3.1. Correlation Analysis of Raw Hyperspectral Reﬂectance, Wavelet Transformed Hyperspectral
Reﬂectance, and Chlorophyll Content
Using the Mexican hat wavelet function as the basis function for continuous wavelet
transform (CWT), winter wheat hyperspectral data were decomposed to obtain the wavelet
energy coefﬁcients at different scales. To eliminate the inﬂuence of positive and nega-
tive correlations, the correlation coefﬁcient was squared to calculate the determination
coefﬁcient (R2). A noticeable improvement in the correlation between spectral data after
partial-scale CWT transformation and chlorophyll content in winter wheat was observed
compared with the original spectral reﬂectance data, as shown in Figure 1. Within small
scales, a peak in correlation between the wavelet-transformed spectral reﬂectance and
winter wheat chlorophyll content was observed near 750 nm. As the decomposition scale
increased, the correlation between wavelet-transformed spectral reﬂectance and winter
wheat chlorophyll content exhibited a trend of initially increasing and then decreasing. At
a decomposition scale of 26, the maximum correlation with chlorophyll content reached
0.738, representing an increase of 0.127 compared with the original spectral reﬂectance
correlation of 0.611.
Figure 1. Correlation between wavelet transformed hyperspectral reﬂectance and chlorophyll content
of winter wheat.
258


---

Agronomy 2024, 14, 1309
3.2. Construction of Spectral Indices and Extraction of Optimal Spectral Index Band Combinations
In order to more effectively utilize the information contained in the hyperspectral
reﬂectance data, spectral indices were ﬁrst calculated for each individual band of the
hyperspectral reﬂectance data that had undergone CWT processing. Subsequently, a corre-
lation analysis was conducted between these spectral indices and winter wheat chlorophyll
content using the correlation matrix method. The bands with the highest correlation coefﬁ-
cients, i and j, were selected to construct different spectral indices. Seven spectral indices
were then built, with the top ﬁve spectral indices showing the highest correlation with
winter wheat chlorophyll content selected as the optimal spectral index combination. A
correlation matrix plot was generated, as shown in Figures 2–4, where the color gradi-
ent from blue to red indicates the correlation between spectral indices and winter wheat
chlorophyll content, ranging from negative to positive correlations. Figures 2–4 depict the
correlation matrices between winter wheat chlorophyll content and hyperspectral vege-
tation indices obtained from wavelet transform at scales of 21 to 210. After undergoing
continuous wavelet transform processing, the calculated optimal spectral indices showed a
signiﬁcantly higher correlation with winter wheat chlorophyll content compared with the
original spectral data at certain scales. At the 26th scale, the average correlation coefﬁcient
between each optimal spectral index and winter wheat chlorophyll content was the highest
at 0.752. The optimal spectral index combination at this scale included RI, DI, SAVI, NDVI,
and mNDI. The optimal spectral index combinations for the rest of the transformed scales
and the corresponding bands are shown in Table 2.
Table 2. Optimal spectral index band combinations at different transformation scales.
Transformation
Scale
Spectral Index
Correlation Coefﬁcient
Optimal Spectral
Index Combination
0
RI
0.740
RI, DI, SAVI, NDVI,
mNDI
DI
0.865
SAVI
0.829
NDVI
0.731
TVI
0.134
mSR
0.368
mNDI
0.736
2
RI
0.745
RI, DI, SAVI, NDVI,
mNDI
DI
0.686
SAVI
0.684
NDVI
0.719
TVI
0.587
mSR
0.490
mNDI
0.718
4
RI
0.775
RI, DI, SAVI, NDVI,
mNDI
DI
0.765
SAVI
0.779
NDVI
0.738
TVI
0.587
mSR
0.458
mNDI
0.713
8
RI
0.805
RI, DI, SAVI, NDVI,
mNDI
DI
0.817
SAVI
0.815
NDVI
0.774
TVI
0.543
mSR
0.299
mNDI
0.794
259


---

Agronomy 2024, 14, 1309
Table 2. Cont.
Transformation
Scale
Spectral Index
Correlation Coefﬁcient
Optimal Spectral
Index Combination
16
RI
0.744
RI, DI, SAVI, NDVI,
mNDI
DI
0.816
SAVI
0.841
NDVI
0.752
TVI
0.448
mSR
0.745
mNDI
0.793
32
RI
0.764
RI, DI, SAVI, NDVI,
mNDI
DI
0.814
SAVI
0.845
NDVI
0.756
TVI
0.761
mSR
0.564
mNDI
0.759
64
RI
0.750
RI, DI, SAVI, NDVI,
mNDI
DI
0.816
SAVI
0.842
NDVI
0.749
TVI
0.668
mSR
0.690
mNDI
0.749
128
RI
0.715
RI, DI, SAVI, NDVI,
mNDI
DI
0.741
SAVI
0.755
NDVI
0.724
TVI
0.437
mSR
0.243
mNDI
0.703
256
RI
0.716
RI, DI, SAVI, NDVI,
mNDI
DI
0.563
SAVI
0.731
NDVI
0.760
TVI
0.400
mSR
0.022
mNDI
0.744
512
RI
0.758
RI, SAVI, NDVI, mSR,
mNDI
DI
0.571
SAVI
0.699
NDVI
0.759
TVI
0.124
mSR
0.674
mNDI
0.675
1024
RI
0.659
RI, SAVI, NDVI, mSR,
mNDI
DI
0.607
SAVI
0.655
NDVI
0.658
TVI
0.526
mSR
0.690
mNDI
0.692
260


---

Agronomy 2024, 14, 1309
Figure 2. Correlation matrix of spectral indices at different scales: (a1–a7), (b1–b7), (c1–c7), (d1–d7)
are the correlation of chlorophyll content screened by RI, DI, SAVI, NDVI, TVI, mSR, mNDI index of
original reﬂectance at original scale, 21 transform scale, 22 transform scale and 23 transform scale.
261


---

Agronomy 2024, 14, 1309
Figure 3. Correlation matrix of spectral indices at different scales: (a1–a7), (b1–b7), (c1–c7), (d1–d7)
are the correlation of chlorophyll content screened by RI, DI, SAVI, NDVI, TVI, mSR, mNDI index of
original reﬂectance at 24 transform scale, 25 transform scale, 26 transform scale and 27 transform scale.
262


---

Agronomy 2024, 14, 1309
Figure 4. Correlation matrix of spectral indices at different scales: (a1–a7), (b1–b7), (c1–c7) are the
correlation of chlorophyll content screened by RI, DI, SAVI, NDVI, TVI, mSR, mNDI index of original
reﬂectance at 28 transform scale, 29 transform scale and 210 transform scale.
3.3. Winter Wheat Chlorophyll Content Prediction Model Construction
With the increase in transformation scale, the correlation of spectral indices selected
after 27 transformations continued to decrease. The correlation between spectral reﬂectance
263


---

Agronomy 2024, 14, 1309
transformed from 28 to 210 and winter wheat chlorophyll content was lower than that
of the original spectral reﬂectance. Therefore, high-scale transformations were excluded
to select the optimal spectral index combination from scales 21 to 27 and winter wheat
chlorophyll content as the model input variables. SVM, GA-BP, and RF models were used to
construct the model estimating the winter wheat chlorophyll content, to comprehensively
evaluate the accuracy of the model from the aspects of R2, RMSE, and MRE, respectively. R2,
RMSE, and MRE aspects of the comprehensive evaluation of the model accuracy, different
modeling combinations for winter wheat chlorophyll content prediction results are shown
in Table 3 and Figures 5 and 6. The results showed that R2 of the winter wheat chlorophyll
content estimation model under different scales of continuous wavelet transform were 26,
23, 25, 22, 20, 24, and 27 in descending order; RMSE and MRE were 26, 23, 25, 22, 20, 24, and 27
in descending order; and RF, GA-BP, and SVM constructed by 26-scale continuous wavelet
transform spectral indices of winter wheat were used to predict the chlorophyll content
of the model in the validation set. The validation set R2 values of the chlorophyll content
prediction model for winter wheat were 0.858 and 0.859, respectively, both higher than 0.310
(p ≤0.01), indicating a highly signiﬁcant correlation level with better linear ﬁtting results.
Under the same scale transform processing, the training set and validation set accuracies
of the chlorophyll content prediction model of winter wheat constructed by the three
modeling methods, from largest to the smallest, were GA-BP, RF and SVM. In summary,
the 26-scale continuous wavelet transform and GA-BP model were the optimal scale and
the optimal model construction method in this study, and the modeling and validation
sets of the optimal winter wheat chlorophyll content prediction model constructed from
these models had R2 of 0.858 and 0.859, RMSE of 1.281 and 1.366, and MRE of 2.621% and
2.920%, respectively.
Table 3. Model accuracy analysis.
Transformation
Scale
Evaluation
Indicators
GA-BP
RF
SVM
Training Set
Validation Set
Training Set
Validation Set
Training Set
Validation Set
0
R2
0.686
0.667
0.659
0.641
0.635
0.626
RMSE
2.430
2.401
2.524
2.406
2.841
2.685
MRE/%
5.088
5.003
5.212
5.262
5.892
5.955
2
R2
0.626
0.613
0.581
0.575
0.564
0.556
RMSE
2.525
2.547
2.717
2.819
2.803
2.828
MRE/%
5.470
5.274
5.719
6.089
5.887
6.273
4
R2
0.691
0.690
0.671
0.659
0.654
0.562
RMSE
2.101
2.028
2.327
2.381
2.532
2.583
MRE/%
4.656
4.226
4.799
4.672
5.871
5.814
8
R2
0.804
0.798
0.773
0.779
0.738
0.736
RMSE
1.685
1.620
1.829
1.865
2.392
2.222
MRE/%
3.402
3.540
3.959
3.969
5.039
5.038
16
R2
0.661
0.656
0.630
0.621
0.619
0.610
RMSE
2.729
2.836
2.789
2.837
3.257
3.363
MRE/%
5.394
5.295
5.620
5.872
5.979
6.146
32
R2
0.789
0.788
0.765
0.758
0.731
0.733
RMSE
1.775
1.788
1.848
1.866
2.441
2.771
MRE/%
3.659
3.670
3.689
4.169
5.321
5.276
64
R2
0.858
0.859
0.803
0.809
0.777
0.779
RMSE
1.281
1.366
1.563
1.663
1.808
1.978
MRE/%
2.621
2.920
3.145
3.534
3.665
4.038
128
R2
0.665
0.652
0.621
0.619
0.613
0.609
RMSE
2.641
2.626
2.909
2.982
3.562
3.393
MRE/%
5.923
5.873
6.155
6.212
6.853
7.271
264


---

Agronomy 2024, 14, 1309
Figure 5. Modeling scatter plot. ((a–h) represents the GA-BP full-scale model, while (i–l) correspond
to the original scale, 21-scale, 22-scale, and 23-scale RF models).
265


---

Agronomy 2024, 14, 1309
Figure 6. Modeling scatter plot. ((a–d) correspond to the 24-scale, 25-scale, 26-scale, and 27-scale RF
models, while (e–l) represent the full-scale SVM model).
4. Discussion
Spectroscopic technology has shown great potential in monitoring crop growth and
physiological indicators through Ahmad et al.’s research [38]. Among them, hyperspectral
imaging, characterized by rich spectral information and strong band continuity, is com-
266


---

Agronomy 2024, 14, 1309
monly used for monitoring the crop chlorophyll content [39]. However, studies on the
construction of chlorophyll content inversion models using hyperspectral reﬂectance have
found that direct application of raw hyperspectral reﬂectance for chlorophyll content inver-
sion modeling in crops can be affected by the soil background interference, atmospheric
conditions, and lighting conditions; additionally, hyperspectral data contain a large number
of bands, requiring extensive work and a high cost for direct application [40]. This is
consistent with the research of Shu et al. [41], where the direct estimation of the chlorophyll
content through hyperspectral remote sensing often exhibits poor model accuracy. For this
reason, the introduction of continuous wavelet transform processing can decompose the
hyperspectral data signals into frequency components of different scales, remove the noise
in the data more easily, and at the same time identify the most informative features in the
hyperspectral data, which can help simplify the dataset and improve the training efﬁciency
and prediction accuracy of the model. In this study, the raw hyperspectral data were 21, 22,
23. . .. . . 210, ten scales of continuous wavelet transform, and we constructed an estimation
model of chlorophyll content of winter wheat under the 21~27 transform scales. With the
improvement in the transform scales, the spectral index and chlorophyll content, as well as
the model’s accuracy, showed an increasing and then decreasing trend, and the optimal
spectral index and chlorophyll content correlation under the 26-scale transform and the
accuracy of the estimation model constructed under the 26-scale transform were higher
than those in the other scales. This is consistent with the study by Li et al. [42], which found
that the correlation coefﬁcient was the highest at a scale of 6 using wavelet transform. This
may be due to the fact that the continuous wavelet transform at small scales ampliﬁed
subtle changes and noise, leading to loss or confusion of information; while at high scales,
it may cause excessive smoothing, leading to loss of details. This situation may prevent
the inversion model from accurately capturing the changes in chlorophyll content, thus
reducing the accuracy of the model.
Wang et al. [43]’ s research shows that the optimal spectral index constructed within
the full spectral range contained a richer set of effective information related to the winter
wheat chlorophyll content. The selected optimal spectral index combinations at various
scales were used as the input variables, and three machine learning methods, GA-BP, SVM
and RF, were employed to construct models for estimating the winter wheat chlorophyll
content [44]. Among the three machine learning methods, the model based on the GA-BP
method exhibited the highest accuracy for estimating the winter wheat chlorophyll content.
Shi et al. [45] showed the highest accuracy of inversion of chlorophyll content in winter
wheat using the GA-BP model, with an R2 of 0.952, which was consistent with the results
in this study. This indicates that the GA-BP method has a stronger capability to extract
chlorophyll content information from spectral reﬂectance data. This is attributed to the
integration of the genetic algorithm and back propagation neural network advantages
in the GA-BP algorithm, which help in selecting the most representative input features,
enhancing the model’s generalization ability and prediction accuracy, and enabling the
learning and capture of complex nonlinear relationships in the data. However, due to the
combination of two algorithms, GA-BP often requires more time to complete training and
may be constrained by the local optima, leading to suboptimal results. The prediction
accuracy of the RF method is slightly lower than that of the GA-BP method, which may
be due to the increased difference in the number of high and low content samples in
the sample, which may form the model’s preference for a certain category and affect the
overall accuracy. The SVM method had the lowest prediction accuracy, which can be
attributed to the high computational complexity of SVM algorithms when dealing with
high-dimensional feature spaces or large-scale datasets. This leads to long training times
and high memory consumption, and also increases the risk of overﬁtting the model.
Nowadays, modeling of the crop chlorophyll using hyperspectral data has achieved
good results in practical applications of the model. R2 can serve as a comprehensive evalu-
ation of the model’s predictive accuracy, providing a basis for accurate monitoring of the
crop conditions. Meanwhile, RMSE and MRE reﬂect the stability of the model, offering
267


---

Agronomy 2024, 14, 1309
relatively concentrated prediction results and providing a scientiﬁc basis for precision
agriculture development [46]. But, currently, there are still many technical limitations, such
as insufﬁcient depth mining of spectral data information. In addition, because the perfor-
mance of machine learning models is affected by the number of samples, parameter tuning,
data quality, and other factors, there may be problems such as overﬁtting or underﬁt-
ting [47]. To address the above problems, future research can try to improve the monitoring
and estimation of crop chlorophyll content by evaluating the deep learning model for
hyperspectral data analysis and designing the network structure [48], loss function [49],
and training algorithm that are suitable for the characteristics of the ﬁeld [50], as well as
continuously optimizing and improving the machine learning model. These methods can
more effectively utilize the information of hyperspectral data to enhance the understanding
of the relationship between crop growth physiological state and chlorophyll content, and
provide a reference for the use of multisource remote sensing such as hyperspectral to
predict the chlorophyll content of winter wheat at the pulling stage with further exploration
of hyperspectral reﬂectance continuous wavelet transform.
5. Conclusions
After performing continuous wavelet transform on the hyperspectral reﬂectance data,
the correlation between the selected spectral indices and winter wheat chlorophyll content
showed a signiﬁcant improvement. When the modeling method was the same, but the
input combinations differed, the predictive model accuracies ranked as follows: 26, 23, 25,
22, 20, 24, and 27. On the other hand, when the input combinations were the same but
the modeling methods varied, the predictive model accuracies ranked as follows: GA-BP,
RF, and SVM. By considering various evaluation metrics, it was identiﬁed that the scale
variation of 26 and the GA-BP method were the optimal transformation scale and modeling
approach in this study. The predictive models constructed based on these parameters
exhibited R2 values of 0.858 and 0.859, RMSE values of 1.281 and 1.366, and MRE values of
2.621% and 2.920% for the training and validation sets, respectively.
Author Contributions: Data curation: X.L., Z.T. and Z.L.; Investigation: Z.T., X.H. and H.S.; Method-
ology: T.S., W.Y., S.C. and G.C.; Project administration: X.L.; Resources: Y.X. and F.Z.; Software: Z.T.
and X.L.; Supervision: F.Z., Z.L. and Y.X.; Visualization: Z.L. and Y.X.; Writing—original draft: X.L.;
Writing—review and editing: X.L. and Y.X. All authors have read and agreed to the published version
of the manuscript.
Funding: This study was supported by the National Natural Science Foundation of China (No. 52179045).
Data Availability Statement: Data are contained within the article.
Conﬂicts of Interest: The authors declare no conﬂicts of interest.
References
1.
Feng, Y.; Chen, B.; Liu, W.; Xue, X.; Liu, T.; Zhu, L.; Xing, H. Winter Wheat Mapping in Shandong Province of China with
Multi-Temporal Sentinel-2Images. Appl. Sci. 2024, 14, 3940. [CrossRef]
2.
Wang, F.; He, Z.; Sayre, K.; Li, S.; Si, J.; Feng, B.; Kong, L. Wheat cropping systems and technologies in China. Field Crop. Red.
2009, 111, 181–188. [CrossRef]
3.
Coventry, D.R.; Gupta, R.K.; Yadav, A.; Poswal, R.S.; Chhokar, R.S.; Sharma, R.K.; Yadav, V.K.; Gill, S.C.; Kumar, A.; Mehta, A.;
et al. Wheat quality and productivity as affected by varieties and sowing time in Haryana, India. Field Crop. Res. 2011, 123,
214–225. [CrossRef]
4.
Tang, Z.; Lu, J.; Xiang, Y.; Shi, H.; Sun, T.; Zhang, W.; Wang, H.; Zhang, X.; Li, Z.; Zhang, F. Farmland mulching and optimized
irrigation increase water productivity and seed yield by regulating functional parameters of soybean (Glycine max L.) leaves.
Agric. Water Manag. 2024, 298, 108875. [CrossRef]
5.
de Souza, R.; Peña-Fleitas, M.T.; Thompson, R.B.; Gallardo, M.; Grasso, R.; Padilla, F.M. The Use of Chlorophyll Meters to Assess
Crop N Status and Derivation of Sufﬁciency Values for Sweet Pepper. Sensors 2019, 19, 2949. [CrossRef]
6.
Xavier, W.D.; Castoldi, G.; Cavalcante, T.J.; Rodrigues, C.R.; Trindade, P.R.; Luiz, I.A.; Damin, V. Portable Chlorophyll Meter
for Indirect Evaluation of Photosynthetic Pigments and Nitrogen Content in Sweet Sorghum. Sugar Tech. 2021, 23, 560–570.
[CrossRef]
268


---

Agronomy 2024, 14, 1309
7.
Tang, Z.; Wang, X.; Xiang, Y.; Liang, J.; Guo, J.; Li, W.; Lu, J.; Du, R.; Li, Z.; Zhang, F. Application of hyperspectral technology for
leaf function monitoring and nitrogen nutrient diagnosis in soybean (Glycine max L.) production systems on the Loess Plateau of
China. Eur. J. Agron. 2024, 154, 127098. [CrossRef]
8.
Zhang, J.; Han, W.; Huang, L.; Zhang, Z.; Ma, Y.; Hu, Y. Leaf chlorophyll content estimation of winter wheat based on visible and
near-infrared sensors. Sensors. 2016, 16, 437. [CrossRef]
9.
Steele, M.R.; Gitelson, A.A.; Rundquist, D.C. A comparison of two techniques for nondestructive measurement of chlorophyll
content in grapevine leaves. Agron. J. 2008, 100, 779–782. [CrossRef]
10.
Fountas, S.; Wulfsohn, D.; Blackmore, B.; Jacobsen, H.; Pedersen, S. A model of decision-making and information ﬂows for
information-intensive agriculture. Agr Syst. 2006, 87, 192–210. [CrossRef]
11.
Tang, Z.; Zhang, W.; Xiang, Y.; Liu, X.; Wang, X.; Shi, H.; Li, Z.; Zhang, F. Monitoring of Soil Moisture Content of Winter Oilseed
Rape (Brassica napus L.) Based on Hyperspectral and Machine Learning Models. J. Soil Sci. Plant Nutr. 2024, 24, 1250–1260.
[CrossRef]
12.
Tang, Z.; Xiang, Y.; Zhang, W.; Wang, X.; Zhang, F.; Chen, J. Research on potato (Solanum tuberosum L.) nitrogen nutrition diagnosis
based on hyperspectral data. Agron. J. 2024, 116, 531–541. [CrossRef]
13.
Sampson, P.H.; Zarco-Tejada, P.J.; Mohammed, G.H.; Miller, J.R.; Noland, T.L. Hyperspectral remote sensing of forest condition:
Estimating chlorophyll content in tolerant hardwoods. Forest Sci. 2003, 49, 381–391. [CrossRef]
14.
Gitelson, A.A.; Gritz, Y.; Merzlyak, M.N. Relationships between leaf chlorophyll content and spectral reﬂectance and algorithms
for non-destructive chlorophyll assessment in higher plant leaves. J. Plant Physiol. 2003, 160, 271–282. [CrossRef] [PubMed]
15.
Yoder, B.J.; Pettigrew-Crosby, R.E. Predicting nitrogen and chlorophyll content and concentrations from reﬂectance spectra
(400–2500 nm) at leaf and canopy scales. Remote Sens. Environ. 1995, 53, 199–211. [CrossRef]
16.
Saberioon, M.; Amin, M.; Anuar, A.; Gholizadeh, A.; Wayayok, A.; Khairunniza-Bejo, S. Assessment of rice leaf chlorophyll
content using visible bands at different growth stages at both the leaf and canopy scale. Int. J. Appl. Earth Obs. 2014, 32, 35–45.
[CrossRef]
17.
Yang, F.; Fan, Y.M.; Li, J.L.; Qian, Y.R.; Wang, Y.; Zhang, J. Hyperspectral data estimated rice and wheat leaf area index and
chlorophyll density. Trans. Chin. Soc. Agric. Eng. 2010, 26, 237–243, (In Chinese with English Abstract). [CrossRef]
18.
Briggs, F.H.; Bell, J.F.; Kesteven, M.J. Removing radio interference from contaminated astronomical spectra using an independent
reference signal and closure relations. J. Korean Astron. Soc. 2000, 120, 3351. [CrossRef]
19.
Nie, P.; Guo, Y.; Lou, B.; Yang, C.; Cao, L.; Pan, W. Tool wear monitoring based on scSE-ResNet-50-TSCNN model integrating
machine vision and force signals. Meas. Sci. Technol. 2024, 35, 086117. [CrossRef]
20.
Liu, D.D.; Nie, R.J.; Xu, X.B. Nitrogen estimation model for summer maize based on continuous wavelet transform and RF
algorithm. Barley Cereal Sci. 2019, 36, 42–46, (In Chinese with English Abstract). [CrossRef]
21.
Cheng, T.; Rivard, B.; Sánchez-Azofeifa, A. Spectroscopic determination of leaf water content using continuous wavelet analysis.
Remote Sens. Environ. 2010, 115, 659–670. [CrossRef]
22.
Bauer, M.E. Spectral inputs to crop identiﬁcation and condition assessment. Proc. IEEE 1985, 73, 1071–1085. [CrossRef]
23.
Xu, M.; Liu, R.; Chen, J.M.; Liu, Y.; Shang, R.; Ju, W.; Wu, C.; Huang, W. Retrieving leaf chlorophyll content using a matrix-based
vegetation index combination approach. Remote Sens. Environ. 2019, 224, 60–73. [CrossRef]
24.
Tang, Z.; Guo, J.; Xiang, Y.; Lu, X.; Wang, Q.; Wang, H.; Cheng, M.; Wang, H.; Wang, X.; An, J.; et al. Estimation of leaf area index
and above-ground biomass of winter wheat based on optimal spectral index. Agronomy 2022, 12, 1729. [CrossRef]
25.
Higdon, D. A process-convolution approach to modelling temperatures in the North Atlantic Ocean. Envioron. Ecol. Stat. 1998, 5,
173–190. [CrossRef]
26.
Lawton, W. Applications of complex valued wavelet transforms to subband decomposition. IEEE Trans. Signal Process. 1993, 41,
3566–3568. [CrossRef]
27.
Heil, C.E.; Walnut, D.F. Continuous and discrete wavelet transforms. Siam Rev. 1989, 31, 628–666. [CrossRef]
28.
Rivera, J.P.; Verrelst, J.; Delegido, J.; Veroustraete, F.; Moreno, J. On the Semi-Automatic Retrieval of Biophysical Parameters Based
on Spectral Index Optimization. Remote Sens. 2014, 6, 4927–4951. [CrossRef]
29.
Tran, T.V.; Reef, R.; Zhu, X. A review of spectral indices for mangrove remote sensing. Remote Sens. 2022, 14, 4868. [CrossRef]
30.
Liu, C.; Hu, Z.; Islam, A.T.; Kong, R.; Yu, L.; Wang, Y.; Chen, S.; Zhang, X. Hyperspectral characteristics and inversion model
estimation of winter wheat under different elevated CO2 concentrations. Int J. Remote Sens. 2021, 42, 1035–1053. [CrossRef]
31.
Xu, G.; Liu, M.; Jiang, Z.; Söffker, D.; Shen, W. Bearing Fault Diagnosis Method Based on Deep Convolutional Neural Network
and Random Forest Ensemble Learning. Sensors 2019, 19, 1088. [CrossRef]
32.
Shi, K.; Qiao, Y.; Zhao, W.; Wang, Q.; Liu, M.; Lu, Z. An improved random forest model of short-term wind-power forecasting to
enhance accuracy, efﬁciency, and robustness. Wind Energy 2018, 21, 1383–1394. [CrossRef]
33.
Marjanovi´c, M.; Kovaˇcevi´c, M.; Bajat, B.; Voženílek, V. Landslide susceptibility assessment using SVM machine learning algorithm.
Eng. Geol. 2011, 123, 225–234. [CrossRef]
34.
Zeng, W.; Jia, J.; Zheng, Z.; Xie, C.; Guo, L. A comparison study: Support vector machines for binary classiﬁcation in machine
learning. In Proceedings of the 2011 4th International Conference on Biomedical Engineering and Informatics (BMEI), Shanghai,
China, 15–17 October 2011; IEEE: Piscataway, NJ, USA, 2011; Volume 3, pp. 1621–1625. [CrossRef]
35.
Unger, R.; Moult, J. Genetic algorithms for protein folding simulations. J. Mol. Biol. 1993, 231, 75–81. [CrossRef] [PubMed]
269


---

Agronomy 2024, 14, 1309
36.
Chicco, D.; Warrens, M.J.; Jurman, G. The coefﬁcient of determination R-squared is more informative than SMAPE, MAE, MAPE,
MSE and RMSE in regression analysis evaluation. Peerj Comput. Sci. 2021, 7, e623. [CrossRef] [PubMed]
37.
Meng, X.L.; Rosenthal, R.; Rubin, D.B. Comparing correlated correlation coefﬁcients. Phychol Bull. 1992, 111, 172. [CrossRef]
38.
Ahmad, U.; Nasirahmadi, A.; Hensel, O.; Marino, S. Technology and Data Fusion Methods to Enhance Site-Speciﬁc Crop
Monitoring. Agronomy 2022, 12, 555. [CrossRef]
39.
Haboudane, D.; Tremblay, N.; Miller, J.R.; Vigneault, P. Remote estimation of crop chlorophyll content using spectral indices
derived from hyperspectral data. IEEE Trans. Geosci. Remote. 2008, 46, 423–437. [CrossRef]
40.
Berger, K.; Machwitz, M.; Kycko, M.; Kefauver, S.C.; Van Wittenberghe, S.; Gerhards, M.; Verrelst, J.; Atzberger, C.; van der Tol, C.;
Damm, A.; et al. Multi-sensor spectral synergies for crop stress detection and monitoring in the optical domain: A review. Remote
Sens. Environ. 2022, 280, 113198. [CrossRef]
41.
Shu, M.; Zuo, J.; Shen, M.; Yin, P.; Wang, M.; Yang, X.; Tang, J.; Li, B.; Ma, Y. Improving the estimation accuracy of SPAD values
for maize leaves by removing UAV hyperspectral image backgrounds. Int. J. Remote Sens. 2021, 42, 5862–5881. [CrossRef]
42.
Li, C.H.; Shi, J.J.; Ma, C.Y.; Cui, Y.Q. Estimation of winter wheat chlorophyll content based on wavelet transform and fractional
differential. Trans. Chin. Soc. Agric. Mach. 2021, 52, 172–182, (In Chinese with English Abstract). [CrossRef]
43.
Wang, T.; Gao, M.; Cao, C.; You, J.; Zhang, X.; Shen, L. Winter wheat chlorophyll content retrieval based on machine learning
using in situ hyperspectral data. Comput. Electron. Agric. 2022, 193, 106728. [CrossRef]
44.
Chen, X.; Li, F.; Shi, B.; Fan, K.; Li, Z.; Chang, Q. Estimation of winter wheat canopy chlorophyll content based on canopy spectral
transformation and machine learning method. Agronomy 2023, 13, 783. [CrossRef]
45.
Shi, M.; Jing, X.; Shi, X.L. Inversion of winter wheat chlorophyll content based on hyperspectral and GA-BP neural network
model. Jiangsu J. Agric. Sci. 2022, 50, 56–62. (In Chinese with English Abstract) [CrossRef]
46.
Fu, Z.; Jiang, J.; Gao, Y.; Krienke, B.; Wang, M.; Zhong, K.; Cao, Q.; Tian, Y.; Zhu, Y.; Cao, W.; et al. Wheat Growth Monitoring and
Yield Estimation based on Multi-Rotor Unmanned Aerial Vehicle. Remote Sens. 2020, 12, 508. [CrossRef]
47.
Sehra, S.; Flores, D.; Montañez, G.D. Undecidability of underﬁtting in learning algorithms. In Proceedings of the 2021 2nd
International Conference on Computing and Data Science (CDS), Stanford, CA, USA, 28–29 January 2021; IEEE: Piscataway, NJ,
USA, 2021; pp. 591–594. [CrossRef]
48.
Lan, B.; Zhou, X.; Yang, N.; Sun, S. Spectral radius is a better metric than weighted NODF to detect network nestedness: Linking
species coexistence to network structure using a plant–larval sawﬂy bipartite. Food Webs 2023, 36, e00303. [CrossRef]
49.
Zhu, Z.; Song, J.; He, S.; Liu, J.J.R.; Lam, H.-K. Event-Triggered Disturbance Rejection Control for Brain-Actuated Mobile Robot:
An SSA-Optimized Sliding Mode Approach. IEEE-AMSE Trans. Mechatron. 2024, 1–12. [CrossRef]
50.
Reda, R.; Saffaj, T.; Ilham, B.; Saidi, O.; Issam, K.; Brahim, L.; El Hadrami, E.M. A comparative study between a new method
and other machine learning algorithms for soil organic carbon and total nitrogen prediction using near infrared spectroscopy.
Chemom. Intell. Lab. Syst. 2019, 195, 103873. [CrossRef]
Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
270


---

Citation: Hongo, C.; Isono, S.; Sigit,
G.; Tamura, E. Efﬁcient Damage
Assessment of Rice Bacterial Leaf
Blight Disease in Agricultural
Insurance Using UAV Data.
Agronomy 2024, 14, 1328.
https://doi.org/
10.3390/agronomy14061328
Academic Editors: Jinling Zhao and
Chuanjian Wang
Received: 31 March 2024
Revised: 6 June 2024
Accepted: 14 June 2024
Published: 19 June 2024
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
Efﬁcient Damage Assessment of Rice Bacterial Leaf Blight
Disease in Agricultural Insurance Using UAV Data
Chiharu Hongo 1,*, Shun Isono 2, Gunardi Sigit 3 and Eisaku Tamura 1
1
Center for Environmental Remote Sensing, Chiba University, Chiba 277-2835, Japan
2
NHK (Japan Broadcasting Corporation), Osaka 540-8501, Japan
3
Provincial Ofﬁce of Food Crops and Horticulture of West Java Province, Bandung 40133, Indonesia;
gunsigit@yahoo.com
*
Correspondence: hongo@faculty.chiba-u.jp
Abstract: In Indonesia, where the agricultural insurance system has been in full operation since 2016,
a new damage assessment estimation formula for rice diseases was created through integrating the
current damage assessment method and unmanned aerial vehicle (UAV) multispectral remote sensing
data to improve the efﬁciency and precision of damage assessment work performed for the payments
of insurance claims. The new method can quickly and efﬁciently output objective assessment results.
In this study, UAV images and bacterial leaf blight (BLB) rice damage assessment data were acquired
during the rainy and dry seasons of 2021 and 2022 in West Java, Indonesia, where serious BLB damage
occurs every year. The six-level BLB score (0, 1, 3, 5, 7, and 9) and damage intensity calculated from
the score were used as the BLB damage assessment data. The relationship between normalized UAV
data, normalized difference vegetation index (NDVI), and BLB score showed signiﬁcant correlations
at the 1% level. The analysis of damage intensities and UAV data for paddy plots in all cropping
seasons showed high correlation coefﬁcients with the normalized red band, normalized near-infrared
band, and NDVI, similar to the results of the BLB score analysis. However, for paddy plots with
damage intensities of 70% or higher, the biased numbering of the BLB score data may have affected
the evaluation results. Therefore, we conducted an analysis using an average of 1090 survey points
for each BLB score and conﬁrmed a strong relationship, with correlation coefﬁcients exceeding 0.9 for
the normalized red band, normalized near-infrared band, and NDVI. Through comparing the time
required by the current assessment method with that required by the assessment method integrating
UAV data, it was demonstrated that the evaluation time was reduced by more than 60% on average.
We are able to propose a new assessment method for the Indonesian government to achieve complete
objective enumeration.
Keywords: food security; remote sensing; agricultural insurance; pest and diseases
1. Introduction
Climate change is expected to expose humankind to various risks in the future. The
Sixth Assessment Report released by the Intergovernmental Panel on Climate Change
(IPCC) in August 2021 lists food security as a major threat [1]. Diseases, insects, droughts,
and ﬂoods caused by extreme weather and other factors can damage crops and require
considerable labor and costs to recover farmland and plant the next crop [2–4]. Farmers
with insecure economic foundations are forced to leave their farms, which further threatens
food security.
Serious damage is expected to occur primarily in developing countries, where a variety
of policies have been proposed. In Indonesia, where rice is the primary crop [5], a farmer
protection and empowerment law was enacted in 2013 [6]. As a result, an agricultural
insurance system was launched in 2016, under which the government paid compensation
for damage to rice paddies caused by pests, diseases, drought, and ﬂoods [7–9]. The
Agronomy 2024, 14, 1328. https://doi.org/10.3390/agronomy14061328
https://www.mdpi.com/journal/agronomy
271


---

Agronomy 2024, 14, 1328
current damage assessment method in Indonesia involves selecting only three paddy plots
from the terminal irrigation area, which includes approximately 50–300 plots, and having
an assessor called a pest observer visually assess the damage to 10 rice plants on the
diagonal of one paddy plot. The average damage to the entire damaged area is calculated
based on the evaluation of 30 rice plants. In Indonesia, an objective evaluation method
acceptable to insurance subscribers is required because the results of the visual damage
evaluation method may differ between assessors [10,11]. Recently, there has been a growing
expectation to build more robust and efﬁcient methods for detecting paddy rice diseases
using machine and deep learning, as automated approaches to detect leaf diseases can help
farmers detect diseases with or without human intervention [12–15].
Promptness is especially important when operating insurance programs in Southeast
Asia. A prolonged evaluation time can lead to further losses, such as missing the next
rice-planting season. Indonesia has wet and dry seasons, and two or three rice crops per
year are commonly grown in two or three cropping seasons. Damaged paddy ﬁelds must be
maintained in their current state until damage assessors complete their evaluation; however,
the limited number of assessors limits their ability to quickly produce damage assessment
results. Therefore, we have improved the current evaluation method to construct a new
damage assessment method that can efﬁciently and quickly evaluate damage and output
objective evaluation results.
Bacterial leaf blight (BLB) is a serious disease that occurs annually in West Java,
Indonesia, where this study was conducted. Although resistant rice varieties have been
cultivated and chemicals are sprayed to ensure stable rice production, the occurrence of
BLB damage has not ended and a policy to protect farmers through agricultural insurance
has been adopted. The key to agricultural insurance is objective, prompt, and inexpensive
damage assessment, and remote sensing technology is expected to be utilized for its
advantages, such as wide-area information, immediacy, and objectivity [16]. Research has
already been conducted in Indonesia using satellite data to estimate paddy rice production,
the transplanting dates of rice crops, and to assess drought damage [17–20], and it has been
reported that satellite remote sensing data can be applied even in Indonesia, where the area
of a single paddy ﬁeld is small. Meanwhile, remote sensing data has been acquired using
satellites, aircraft, helicopters, and unmanned aerial vehicles, although satellite remote
sensing data has limitations in understanding in-ﬁeld variability, such as in precision
agriculture [21]. Among these platforms, multirotor drones are the most promising for
smart farming [22], and there is a need to develop a damage assessment method using
unmanned aerial vehicle (UAV) remote sensing for assessment of disease damage.
Previous studies on crop diseases using remote sensing data have reported that the
sensitivity of near-infrared and short-wavelength infrared reﬂectance to the degree of BLB
infection is high [23] and that the difference in reﬂectance between healthy and BLB-infected
rice plants is pronounced in the 770–860 nm and 920–1050 nm wavelength ranges [24].
UAV imagery analysis in rice paddies in Bali, Indonesia, conﬁrmed that vegetation indices,
normalized difference vegetation index (NDVI), enhanced vegetation index (EVI), and
normalized difference red edge (NDRE) had a strong linear correlation with BLB damage
intensity [25]. Studies using aircraft and UAV observation data have evaluated the severity
of BLB, rice blast, and rice spot disease [26–28]. Studies have also reported examining crop
growth monitoring using an RGB camera on a UAV, from a low-cost perspective [29,30].
Studies using satellite observation data to detect crop diseases have included the detection
of rice blast, rice sesame leaf blight, and yellow rust [31,32]. Studies using multispectral
data from LISS-IV satellite observations to detect rice stress caused by BLB at the regional
level [33] and a study evaluating the correlation between BLB damage severity and spectral
indices from Sentinel-2 data have also been reported [34–36]. These reports show that
reﬂectance data in the visible and near-infrared regions and vegetation indices calculated
from reﬂectance are useful for understanding BLB and other diseases.
Therefore, this study reports a precise assessment of BLB damage using UAV multi-
spectral remote sensing data in West Java, Indonesia, where serious BLB damage occurs
272


---

Agronomy 2024, 14, 1328
annually, and examines the feasibility of reducing the damage assessment time via inte-
grating current assessment methods and UAV data to create a new damage assessment
estimation formula.
2. Materials and Methods
2.1. Study Area
The target area for this study was the Cihea Irrigation District (6◦50′ S, 107◦16′ E) in the
northeastern part of Cihea, Cianjur Province, West Java, Republic of Indonesia (Figure 1a).
This area is located just below the equator and has a tropical climate throughout the year,
with a dry season from April to October and a rainy season from November to March. In
this study, both dry and rainy season cropping from 2021 to 2022 were considered.
 
 
(a) 
(b) 
Figure 1. Study area; (a) Cihea Irrigation District, (b) 250-hectare test area with irrigation block name.
The target area was a large irrigated district of approximately 8000 ha. Severe damage
occurred annually over a wide area because the BLB bacteria that developed at one location
were carried downstream by irrigation water and spread over the entire area. In addition,
the shape and size of the ﬁelds were not uniform, and each irrigated area was characterized
by a mixture of ﬁelds at different growth stages owing to different planting times. In
this study, the 250 ha irrigated area shown in Figure 1b was set as a test site, and several
irrigated areas where BLB had occurred were selected for investigation. The rice variety
grown in both years was Inpari 32, and the soil type in the area was identiﬁed as Inceptisol
based on our previous soil auger and soil cross-sectional surveys [17].
2.2. Characteristics of the Target Disease; Bacterial Leaf Blight Disease of Rice
BLB is a disease caused by Xanthomonas oryzae pv. Studies on bacteriophages have
shown that bacteria are transported through the ﬂow of irrigation water. The disease
has been conﬁrmed to occur in rice-growing regions worldwide, including tropical and
temperate Asia, West Africa, and Central and South America [37,38]. Breeding disease-
resistant varieties is an effective and economical method for controlling BLB [39]. Resistant
varieties have been introduced to the study area in recent years; however, disease outbreaks
remain uncontrolled.
The disease symptoms of BLB include yellowing at the leaf margins, yellow irregular
spots, or blotches that gradually expand and merge into wavy lesions that turn yellowish
white or white and then turn grayish white and die at the tip of the leaf [40]. The border
273
