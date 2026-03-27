# Pages 121-140

*Source: Hyperspectral & Multispectral Imaging for PA, pages 121-140*

Agronomy 2023, 13, 1842
where c1, c2, and c3 are random numbers; Z is a scaling factor; and G is the index of
individual mutation generations.
(c)
Crossover operation: the mutated individuals are subject to the crossover operation
shown in formula eight:
Ui,j(G + 1) =
Wi,j(G + 1)
if rand (0, 1) ≤CR
xi,j(G)
otherwise
(8)
where CR is the crossover probability.
(d)
The operation for selecting the next generation of individuals is shown in Equation (9):
Xi(G + 1)=
Ui(G + 1)
if (Ui(G + 1) ≤f(X i(G))
Xi
otherwise
(9)
where f is the objective function.
2.4.3. Construction and Evaluation of the TN Content Estimation Model
The TN content was used as the dependent variable in this research, and the indepen-
dent variables were the spectral band reﬂectance values of various forms. Three models,
namely, MLR, PLSR, and SVM, were used to describe the relationship between the spectral
data and TN content. The models’ speciﬁc characteristics are listed below.
MLR is a type of regression analysis where the dependent variable is predicted or
estimated using a combination of several independent factors. MLR is also widely used as
a classical prediction model for predicting soil information content [41,42]. The MLR model
has the beneﬁt of being straightforward to construct and simple to apply when compared
with other models. However, the MLR model cannot produce a precise forecast of the
target variables when there is a non-linear connection between the independent factors and
the target variables.
PLSR is a popular multivariate statistical technique for forecasting soil element content
using hyperspectral data [43,44], which can address the issue of spectral band covariance.
The PLSR approach compares several dependent variables to numerous independent
variables in a multivariate statistical regression modeling setting. Principal component
analysis, traditional correlation analysis, and multiple linear regression analysis are the
three fundamental analytical methods combined in PLSR.
The SVM algorithm is a supervised machine learning model that employs non-linear
mapping to map data in a high-dimensional data feature space. In a high-dimensional
feature space, this enables the formulation of appropriate linear regression characteristics
between the independent and dependent variables [45], enabling ﬁtting in the higher-
dimensional space and the subsequent return to the initial space. The core of the SVM
regression model lies in the selection of the kernel function. In this study, several kernel
functions’ model prediction capabilities were analyzed before settling on the radial basis
function (RBF). The SVM is widely used in the prediction of soil component composi-
tion using spectral data due to its high stability and generalization in solving non-linear
issues [13,46].
The coefﬁcient of determination (R2), the mean absolute error (MAE), and the root
mean square error (RMSE) were used to evaluate the accuracy of the prediction model.
Lower MAE and RMSE values and higher R2 values correspond to more precise model
estimation [47].
Studies have shown that the d-factor can be used to evaluate the uncertainty of an
estimation model [19,48]. The degree of uncertainty of an estimation model is proportional
to the calculated value of the d-factor; that is, the degree of uncertainty of the estimated
model will increase with the increase in the calculated value of the d-factor, and the d-factor
calculation formula is as follows:
dr = 1
m
m
∑
i=1
(PUi −PLi)
(10)
114


---

Agronomy 2023, 13, 1842
d −factor = dr
σP
(11)
where m is the sample number; PUi and PLi are upper and lower conﬁdence limits, respec-
tively; dr is the average distance between the upper and lower conﬁdence limits; and σP is
the standard deviation of the measured value of TN.
3. Results
3.1. Statistical Description of the TN Content of the Sampling Points
The 595 soil samples in this study were used, and for the train_test_split module in
the Python programming language the random_state parameter was set to 15, and the soil
samples were randomly divided into training and test sets at a ratio of 4:1. The numbers of
training set and test set samples were 476 and 119, respectively, and the sample distribution
of the training set and test set is shown in Figure 1c. The statistics of the samples that were
taken are shown in Table 2.
Table 2. Results of the statistical description of the TN content.
Set
N
Max
(g/kg)
Min
(g/kg)
Mean
(g/kg)
SD
(g/kg)
CV
Whole set
595
1.80
0.37
1.01
0.22
0.22
Training set
476
1.80
0.37
1.01
0.22
0.22
Test set
119
1.71
0.43
1.02
0.24
0.23
3.2. TN Content Spectral Features Analysis and Spectral Transformation Processing
3.2.1. Spectral Features Analysis of TN Content
The ZY1-02D/AHSI hyperspectral reﬂectance spectral patterns of soil samples in the
research area with various TN contents are shown in Figure 4. The distribution of the
spectral reﬂectance curves for the various content levels followed a similar pattern, as
shown by the original reﬂectance curves in Figure 4a. The spectral reﬂectance had two
absorption peaks in the wavelength ranges 1100–1400 nm and 1750–2000 nm. According
to pertinent research, the primary cause of the absorption peaks at 1100–1400 nm and
1750–2000 nm in soil water is hydroxide ions [49]. Generally, the soil reﬂectance values
decrease as the TN content increases.
3.2.2. Spectral Transformation Processing
As can be seen in Figure 4b, the overall trend of the inverse reﬂectance spectral curve
was the opposite of the original reﬂectance spectral curve, with a distinct reﬂection peak in
the 1750–2000 nm wavelength range. Although the reﬂectance trough between 1750 and
2000 nm was also evident in the case of the natural logarithm of the reﬂectance (Figure 4c),
the reﬂectivity curve was comparable with that of the original reﬂectance. Compared with
the original reﬂectance, the inverse reﬂectance and natural logarithm of the reﬂectance
showed a ﬂattening out of the reﬂectance values in the wavelength range, except for the
reﬂectance and absorption peaks that were highlighted at speciﬁc wavelengths, which
helped to reduce noise-enhancing characteristic spectral variables. Figure 4d shows the
ﬁrst-order derivative reﬂectance spectral proﬁle, which had more pronounced absorption
peaks at 1100 nm, 1850 nm, and 1950 nm and distinct reﬂection peaks at 1150 nm, 1380 nm,
and 2000 nm compared with the three other kinds of reﬂectance values.
115


---

Agronomy 2023, 13, 1842
 
Figure 4. Spectral reﬂectance proﬁles for different TN contents: (a) original reﬂectance, (b) inverse
reﬂectance, (c) natural logarithm of the reﬂectance, and (d) ﬁrst-order derivative reﬂectance.
3.3. Selection of TN Spectral Characteristics
The LASSO algorithm was used to select the TN spectral bands based on the original
and transformed reﬂectance readings. It can be seen from the results of the LASSO feature
band selection in Figure 5 and Table 3 that the bands were much more distinctive for the
original reﬂectance (OR) and ﬁrst-order derivative reﬂectance (FDR) than for the inverse
reﬂectance (IR) and natural logarithm of the reﬂectance (NLR). The main reason for this
phenomenon was that the IR and NLR had prominent reﬂection and absorption peaks at
speciﬁc wavelengths compared with the OR and FDR, and they had reﬂectance values that
differed signiﬁcantly from those in the other wavelength ranges. Therefore, the bands at
the reﬂection and absorption peaks of IR and NLR were given larger coefﬁcients when
performing feature selection and were retained as feature variables, while the coefﬁcients in
other wavelength ranges were compressed to zero and excluded. The OR and FDR bands
were evenly distributed between 400 and 2500 nm, while the IR and NLR bands were more
concentrated, with most of the bands in the 400–700 nm and 1500–2000 nm wavelength
ranges. The number of bands chosen for the LASSO feature is shown in Table 3 as n.
116


---

Agronomy 2023, 13, 1842
 
Figure 5. LASSO algorithm TN feature band selection results: (a) OR–LASSO, (b) IR–LASSO,
(c) NLR–LASSO, and (d) FDR–LASSO.
Table 3. LASSO algorithm TN feature band selection results.
Reﬂectance Representation
n
Wavelengths (nm)
OR
77
396–405, 439–227, 542, 577, 619, 696–705, 756–774, 791, 808,
842, 894, 920, 945–954, 988–997, 1014–1073, 1123–1139, 1190,
1224, 1308, 1341–1442, 1493, 1526, 1594, 1644–1678, 1711–1745,
1779, 1812–1880, 1930–1981, 2014–2048, 2081–2098,
2132–2199, 2267, 2300–2401, 2450–2501
IR
17
395–404, 422, 447, 697, 1526, 1778–1795, 1845–1880, 1929–1947,
1998, 2451, 2484–2501
NLR
19
404, 422, 447, 697, 757, 1375, 1425, 1526, 1594, 1644,
1845–1880, 1930–1947, 2048, 2199, 2484–2501
FDR
141
404–430, 447–490, 524–559, 576–628, 645–705, 722–1106,
1139–1173, 1207–1274, 1307–1324, 1357–1594, 1627, 1660–1795,
1828–2132, 2165–2199, 2233–2317, 2350–2501
Total
254
3.4. TN Content Model Estimation Results
3.4.1. Results of All Bands Based on the Individual Spectral Reﬂectance Transformation
MLR, PLSR, and SVM estimation models were formulated using the TN content as
the dependent variable, and all bands of the four spectral transformations were used as
independent variables. Table 4 presents the estimation results (OR, IR, NLR, and FDR
in the table indicate the original, inverse, natural logarithmic, and ﬁrst-order derivative
117


---

Agronomy 2023, 13, 1842
reﬂectances for all bands, respectively). MLR’s training set accuracy was higher than that
of PLSR and the SVM; however, its performance on the test set model was sub-par. The
SVM model’s prediction accuracy was better for both the training and test sets than that of
PLSR, except in the case of ﬁrst-order derivative reﬂectance. The test set performance of the
SVM in terms of R2 ranged from 0.45 to 0.59, the MAE ranged from 0.11 to 0.13 g/kg, and
the RMSE ranged from 0.15 to 0.17 g/kg. SVM was the best model for estimating the TN
content based on all bands after combining the data from the training and test set models.
Table 4. Estimation results of the TN content for all bands based on individual spectral reﬂectance
transformations.
Model
Reﬂectance
Training Set
Test Set
R2
MAE (g/kg)
RMSE (g/kg)
R2
MAE (g/kg)
RMSE (g/kg)
MLR
OR
0.68
0.10
0.13
0.29
0.15
0.19
IR
0.69
0.10
0.12
0.22
0.16
0.20
NLR
0.69
0.10
0.12
0.28
0.15
0.19
FDR
0.68
0.10
0.13
0.27
0.16
0.20
PLSR
OR
0.51
0.12
0.16
0.54
0.12
0.16
IR
0.54
0.12
0.15
0.55
0.12
0.15
NLR
0.53
0.12
0.15
0.54
0.12
0.16
FDR
0.50
0.12
0.16
0.47
0.13
0.17
SVM
OR
0.60
0.10
0.14
0.59
0.11
0.15
IR
0.61
0.10
0.14
0.58
0.11
0.15
NLR
0.61
0.10
0.14
0.58
0.11
0.15
FDR
0.58
0.10
0.14
0.45
0.13
0.17
The MLR model had the best results when the natural logarithm of the reﬂectance
was used as the independent variable. The PLSR model with the natural logarithm of
reﬂectance and inverse reﬂectance as inputs showed varying degrees of improvement in
estimation accuracy compared with the original reﬂectance, with the natural logarithm of
the reﬂectance having the best predictive power. OR–SVM was the best combination of
models for the TN content estimation for all bands based on individual spectral reﬂectance
conversions (Figure 6): R2 was 0.59, the MAE was 0.11 g/kg, and the RMSE was 0.15 g/kg
for the test set.
 
Figure 6. Scatter plots of measured and predicted TN contents based on individual spectral reﬂectance
conversions of the best estimation model for all bands: (a) OR–SVM training set model; (b) OR–SVM
test set model.
118


---

Agronomy 2023, 13, 1842
3.4.2. Results of the LASSO Feature Selection Based on the Individual Spectral
Reﬂectance Transformations
Table 5 displays the results of the TN content estimate models’ predictions, which
utilized feature bands chosen with LASSO from the various spectral reﬂectance transforma-
tions. The outcomes of the training set models demonstrate that MLR and SVM had greater
prediction accuracies than PLSR. The R2 value of the MLR training set models ranged from
0.53 to 0.67, and higher R2 values corresponded to lower MAE and RMSE values. The
training set R2 value for the SVM varied from 0.54 to 0.62, and the lowest values of MAE
and RMSE were 0.10 and 0.14 g/kg, respectively. According to the outcomes of the test set
models, the SVM model made the best predictions, followed by the PLSR and MLR models.
The R2 of the SVM for the test set ranged from 0.47 to 0.61, the MAE ranged from 0.11 to
0.13 g/kg, and the RMSE ranged from 0.14 to 0.17 g/kg. Combining the training and test
set model results, the SVM was the optimal model for TN content estimation based on the
LASSO feature selection.
Table 5. Estimation results of the TN content based on the LASSO feature selection.
Model
Reﬂectance
Training Set
Test Set
R2
MAE (g/kg)
RMSE (g/kg)
R2
MAE (g/kg)
RMSE (g/kg)
LASSO–MLR
OR
0.62
0.11
0.14
0.49
0.13
0.16
IR
0.53
0.12
0.15
0.56
0.12
0.15
NLR
0.54
0.12
0.15
0.55
0.12
0.15
FDR
0.67
0.10
0.13
0.32
0.15
0.19
LASSO–PLSR
OR
0.55
0.12
0.15
0.54
0.12
0.16
IR
0.52
0.12
0.15
0.57
0.12
0.15
NLR
0.53
0.12
0.15
0.55
0.12
0.15
FDR
0.51
0.12
0.16
0.48
0.13
0.17
LASSO–SVM
OR
0.58
0.11
0.14
0.61
0.11
0.14
IR
0.54
0.12
0.15
0.56
0.12
0.15
NLR
0.62
0.10
0.14
0.58
0.11
0.15
FDR
0.57
0.11
0.15
0.47
0.13
0.17
A comparison of the different spectral reﬂectance transformations revealed that the in-
verse reﬂectance and natural logarithm of reﬂectance were the best inputs for the MLR and
PLSR, respectively. With the SVM models, the natural logarithm of reﬂectance performed
best in the training set, whereas OR performed best in the test set. OR–LASSO–SVM
was, overall, the optimal model combination for LASSO feature selection to estimate
TN content (Figure 7), with test set model metrics of R2 = 0.61, MAE = 0.11 g/kg, and
RMSE = 0.14 g/kg.
3.4.3. LASSO-Selected Spectral Band Combinations for the Four Spectral
Reﬂectance Transformations
The four groups of LASSO characteristic bands of spectral reﬂectance transformation
were combined as the input variables of the TN content prediction model. Table 6 displays
the outcomes of the model estimations of TN content based on attributes collected from
band combinations chosen by LASSO. The LBC–MLR training set model achieved better
TN content estimation, with an R2 of 0.80; nevertheless, when compared with the other
models, the test set model did not perform as well (LBC: LASSO-selected spectral band
combination). In terms of the test set accuracy, the LBC–PLSR and LBC–SVM models both
outperformed the LBC–MLR, with the LBC–SVM model outperforming the LBC–PLSR
model in terms of prediction outcomes. The LBC–SVM model, with test set model metrics
of R2 = 0.57, MAE = 0.12 g/kg, and RMSE = 0.15 g/kg, was the best model for TN content
estimation among the LASSO-selected feature band combinations. The scatter plots of the
LBC–SVM model’s TN content measurements ﬁtted to the predicted values are shown
in Figure 8.
119


---

Agronomy 2023, 13, 1842
 
Figure 7. Scatter plots of the measured and predicted values of the best estimation model for TN
content based on the LASSO feature selection: (a) OR–LASSO–SVM training set model; (b) OR–
LASSO–SVM test set model.
Table 6. Estimation results of the TN content model based on the LBC.
Model
Training Set
Test Set
R2
MAE (g/kg)
RMSE (g/kg)
R2
MAE (g/kg)
RMSE (g/kg)
LBC–MLR
0.80
0.08
0.10
0.23
0.19
0.24
LBC–PLSR
0.52
0.12
0.15
0.54
0.12
0.16
LBC–SVM
0.65
0.10
0.13
0.57
0.12
0.15
 
Figure 8. Scatter plots of the measured and predicted values of the best estimation model for TN
content based on the LBC: (a) LBC–SVM training set model; (b) LBC–SVM test set model.
3.4.4. DE Secondary Feature Selection from LASSO-Selected Spectral Band Combinations
Based on Four Spectral Reﬂectance Transformations
In this research, secondary feature selection from the LBC was carried out using the DE
algorithm in combination with a prediction model. For the DE algorithm, 100 individuals
were used and 1500 iterations were performed. In Table 7, the outcomes of the LBC–DE
quadratic feature selection are displayed. LBC–DE–MLR was used to pick 98 variables,
120


---

Agronomy 2023, 13, 1842
LBC–DE–PLSR to select 61 variables, and LBC–DE–SVM to select 50 variables. N in Table 7
is the number of variables extracted.
Table 7. DE feature selection results for the LBC.
Reﬂectance
MLR
N
PLSR
N
SVM
N
Representation
Wavelengths (nm)
Wavelengths (nm)
Wavelengths (nm)
OR
404, 542, 576, 619, 765–774,
33
705, 757, 1880, 2132
4
447, 954, 1139, 1308, 1341,
11
791, 954, 1023, 1056, 1139,
1375, 1425, 1812, 2317,
1190, 1308, 1442, 1526, 1644,
2451
1745, 1812–1845, 1880, 1930-
1947, 1981, 2031–2048, 2082-
2098, 2183–2199, 2267, 2301,
2451
IR
396, 697, 1526, 1795, 1880,
7
1526, 1880, 1930–1947, 2451,
7
404, 422, 1795, 1862, 2484,
6
1998, 2501
2484–2501
2501
NLR
697, 757, 1425, 1526, 1880,
9
422, 1526, 1593, 1880, 1947
5
404, 4222, 1644, 1880, 1947
5
1930, 2199, 2484–2501
FDR
413, 490, 551–559, 594–628,
49
413, 447–456, 551–559, 576-
45
482, 525, 594–602, 619, 622,
28
654–662, 679–688, 722–731,
602, 619, 757, 808–842, 877,
679–688, 705, 748, 834,
757, 834, 851, 868–877, 894,
894, 928, 946, 980, 1073,
877–885, 1073, 1089, 1224,
1073–1089, 1156–1173, 1257,
1139, 1173, 1277, 1241, 1375,
1526, 1745, 1778–1795, 1880,
1375, 1442–1476, 1526, 1678-
1442, 1510–1526, 1678, 1728,
1930, 2098, 2183, 2233,
1728, 1762, 1795, 1947–1981,
1829–1846, 1880, 1930–1947,
2301, 2501
2048, 2081, 2199, 2267,
1981, 2048–2098, 2132, 2183,
2367–2417, 2451
2367
Total
98
61
50
The LBC–DE–SVM model had an excellent ability to predict the TN content; its training
set metrics were R2 = 0.85, MAE = 0.08 g/kg, and RMSE = 0.09 g/kg, while the correspond-
ing values for the test set were R2 = 0.72, MAE = 0.08 g/kg, and RMSE = 0.12 g/kg (Table 8).
The LBC–DE–MLR and LBC–DE–PLSR models were comparable in predictive ability but
inferior to the LBC–DE–SVM model. The LBC–DE–SVM was the best model for TN content
estimation based on the LBC–DE quadratic feature selection (Figure 9). Moreover, com-
pared with Figure 6, Figure 7 Figure 8, the ﬁtted scatter plots of both the training set and test
set models in Figure 9 were closer to the 1:1 line. The results show that the LBC-DE-SVM
model had a better TN content estimation ability than the other models.
Table 8. TN content model estimation results based on LBC–DE.
Model
Training Set
Test Set
R2
MAE (g/kg)
RMSE (g/kg)
R2
MAE (g/kg)
RMSE (g/kg)
LBC–DE–MLR
0.64
0.10
0.13
0.65
0.10
0.14
LBC–DE–PLSR
0.57
0.11
0.15
0.60
0.11
0.14
LBC–DE–SVM
0.85
0.08
0.09
0.72
0.08
0.12
121


---

Agronomy 2023, 13, 1842
 
Figure 9. Scatter plot of the measured and predicted values of the best estimation model for TN
content based on LBC–DE: (a) LBC–DE–SVM training set model; (b) LBC–DE–SVM test set model.
4. Discussion
4.1. Role of Spectral Reﬂectance Transformation Processing
In modeling the soil elemental content using hyperspectral data, an essential step
is the mathematical transformation of the data. Spectral reﬂectance transformation can
help to increase the precision of the prediction by lowering the interference from noise
in the model [50,51]. In this study, the inverse reﬂectance and the natural logarithm of
the reﬂectance enhanced the reﬂection peaks between 1750 and 2500 nm, and the ﬁrst-
order derivative reﬂectance transformation highlighted the absorption peaks at 1100 nm,
1850 nm, and 1950 nm and the reﬂection peaks at 1150 nm, 1380 nm, and 2000 nm. How-
ever, research demonstrated that not all spectral transformation techniques can produce
outcomes superior to those obtained using the original data [16]. Regarding this, it should
be mentioned that the best spectrum transformation varied depending on the model and
even had an impact on how well a model performed on both the training and test sets.
Using the prediction outcomes of the SVM model for LASSO feature selection based on
the individual spectral reﬂectance change as an illustration, the training set model had the
best accuracy when the natural logarithm of the reﬂectance spectral data was used as the
input, but the test set model with the best estimation capability was that utilizing original
reﬂectance spectral data. As a result, in this research, DE secondary feature extraction and
modeling of the LASSO feature selection band combination (LBC) were carried out for the
four spectral reﬂectance transforms in order to completely utilize the spectral reﬂectance
transformation and to improve the prediction accuracy. Compared with the individual
spectral reﬂectance, the accuracy of all models based on the LBC–DE quadratic feature
selection was improved to different degrees, according to the model results (Table 8). This
shows that the LASSO feature band combination data contained more essential informa-
tion than the individual LASSO feature bands, and extracting this information from the
combined spectra for model estimation could improve the models’ predictive power.
4.2. The Role of Spectral Feature Extraction
Research demonstrated that using feature bands for modeling soil elemental content
can lower the dimensionality of the data, make the prediction process simpler, and enhance
the prediction outcomes [52,53]. Moreover, in the quantitative inversion of lake water depth
and lake mineral content based on multispectral satellite remote sensing data, some scholars
used the reﬂectance transformation combination data and the data after feature extraction
as input variables for model estimation and achieved good estimation results [54–56].
122


---

Agronomy 2023, 13, 1842
Therefore, in this study, the LASSO algorithm was ﬁrst used to screen the TN-predicting
feature variables from the individual spectral reﬂectance representations to formulate
a prediction model. Then, the DE algorithm was used to perform secondary feature
selection and TN content estimation for the LASSO feature spectral band combination
(LBC). The results from this study’s test set model demonstrate that (see Figure 10), except
for individual models, the LASSO-feature-selection-based estimation models had higher
accuracies than the all-bands-based models (best R2 value using LASSO feature selection:
0.61; best R2 value of models using all bands: 0.59). This was mainly because the LASSO
feature selection method could extract the characteristic spectral bands of TN according to
the subtle relationship between TN and spectral reﬂectance and then achieve the purpose
of eliminating redundant spectral variables and estimating the accuracy using the model.
The model prediction results based on LBC–DE were noticeably superior to those based on
the LBC, as shown in Figure 9 (best R2 value for LBC–DE: 0.72; best R2 value for LBC: 0.57).
This implies that the LBC contained a signiﬁcant amount of redundant information. The
DE technique eliminated non-essential variables and retained valuable information, which
enhanced the model’s estimation capacity.
 
Figure 10. Comparison of the accuracy of the test set models: (a) R2, (b) MAE, and (c) RMSE.
4.3. Estimated Model Comparison and Best Model TN Content Mapping
According to the comparison of the estimation accuracy and uncertainty evaluation
indicators (Table 9) of the MLR, PLSR, and SVM models, the estimation accuracy of the SVM
model was better than that of the MLR and PLSR models, and for the uncertainty calculation
123


---

Agronomy 2023, 13, 1842
of the SVM model training set and test set, the index d-factor value was comparable with
the MLR and PLSR models. Overall, the SVM model had a better estimation ability for TN
content. An SVM is a machine learning model used for solving non-linear problems [13,44]
and can accurately estimate TN content and capture the link between TN content and
complex spectral data. According to this study’s ﬁndings, the accuracy of the SVM model
was increased when the DE technique was applied to extract the feature variables from the
LBC. The LBC–DE–SVM model was the best TN content estimation model in this study. As
a result, the LBC–DE–SVM model was utilized to calculate the TN content of the research
region’s farming regions (Figure 11). There was a total of 692,389 image elements in the
arable area of the study area, i.e., a total of 62,311.894 hectares of arable land, and the
estimated map raster occupied 45.813 MB of memory per hectare. The TN concentration
ranged from 0.57 to 1.52 g/kg in the study region, with a trend of being higher in the west
and lower in the east.
Table 9. Calculation value of the estimated model d-factor.
Model
Training Set
Test Set
Model
Training Set
Test Set
OR–MLR
0.014
0.032
FDR–LASSO–MLR
0.014
0.033
IR–MLR
0.014
0.034
OR–LASSO–PLSR
0.013
0.029
NLR–MLR
0.014
0.033
IR–LASSO–PLSR
0.012
0.028
FDR–MLR
0.014
0.033
NLR–LASSO–PLSR
0.012
0.028
OR–PLSR
0.012
0.027
FDR–LASSO–PLSR
0.012
0.025
IR–PLSR
0.012
0.028
OR–LASSO–SVM
0.012
0.027
NLR–PLSR
0.012
0.028
IR–LASSO–SVM
0.012
0.027
FDR–PLSR
0.012
0.025
NLR–LASSO–SVM
0.013
0.028
OR–SVM
0.012
0.028
FDR–LASSO–SVM
0.010
0.021
IR–SVM
0.012
0.028
LBC–MLR
0.015
0.041
NLR–SVM
0.012
0.028
LBC–PLSR
0.012
0.028
FDR–SVM
0.010
0.021
LBC–SVM
0.012
0.025
OR–LASSO–MLR
0.013
0.031
LBC–DE–MLR
0.014
0.031
IR–LASSO–MLR
0.012
0.027
LBC–DE–PLSR
0.013
0.028
NLR–LASSO–MLR
0.013
0.028
LBC–DE–SVM
0.015
0.030
 
Figure 11. Map of the best model (LBC–DE–SVM) for estimating the TN content in the agricultural
areas of the study area: (a) agricultural distribution in the study area and (b) spatial distribution of
the TN content.
5. Conclusions
In this work, the ZY1-02D/AHSI hyperspectral satellite’s remote sensing data and
the measured soil sample data were used to estimate the TN concentration in the study
region. In order to achieve an efﬁcient and precise estimation of the TN content, the inverse
124


---

Agronomy 2023, 13, 1842
reﬂectance, natural logarithm of the reﬂectance, and ﬁrst-order derivative reﬂectance
were selected for the transformation of the original reﬂectance remote sensing data. The
LASSO method was used to select the feature bands for the four sets of spectral reﬂectance
transformations, and the combination of the DE algorithm and the prediction model was
proposed to conduct secondary feature extraction and model estimation of the TN content
for the LASSO feature band combination (LBC). The key conclusions that can be made
include the following:
(1)
The transformation of the spectral reﬂectance data can highlight some of the enhanced
spectral information. However, the best spectral data pre-processing methods for
different estimation models differ, where even the optimal spectral transformation
methods for the training and test sets of the same model are different. Suitable spectral
reﬂectance transformation methods can be selected for different prediction models in
the TN content estimation studies in other regions to improve the estimation accuracy.
(2)
Using the LASSO method for feature variable selection for full-band data not only
reduced the spectral data redundancy and simpliﬁed the model but also improved
the estimation accuracy of the model. Compared with individual spectral reﬂectance
data, the LBC contained more valid spectral information and concentrated a large
amount of noise information. This study used a combination of the DE algorithm and
the prediction model to extract feature variables from the LBC, which can achieve the
purpose of retaining valid information in the LBC and eliminating invalid information
and can provide a reference for future research in making full use of the spectral
reﬂectance transform and feature data for TN content estimation.
(3)
Compared with ground-based hyperspectral data and airborne hyperspectral data,
ZY1-02D/AHSI hyperspectral satellite image data have the advantages of wide image
coverage, the automatic acquisition of hyperspectral remote sensing image data, and a
short return cycle, and thus, it can enable the dynamic, rapid, and large area estimation
of TN content.
Although the present study achieved satisfactory TN estimation in the central agricul-
tural region of Henan Province, there were still some shortcomings, and further studies are
needed to improve the existing results. On the one hand, there is a need for long-time-series
monitoring of TN content based on the ZY1-02D hyperspectral data; in this study, only a
single period of hyperspectral image data was used to establish a relationship with the soil
total nitrogen content for the estimation study, and a study of the change in TN content over
time and its correspondence with the change in spectral reﬂectance values of the images
in different periods was missing. Therefore, to achieve long-time-series monitoring of TN
content, there is still a need to further investigate the variation pattern of TN content in
a long time series, as well as the correspondence between TN content and image spectral
data in a long time series. On the other hand, this study was an estimation study based only
on the relationship between spectral data and TN content, while TN levels in agricultural
areas may be affected by the soil’s physical and chemical properties, the temperature, the
amount of moisture, the fertilizer application, and other factors. Therefore, various factors
related to the TN content should be added to the estimation model in subsequent studies
to improve the reliability of the model estimation.
Author Contributions: Writing—review and editing, R.Z. and J.C.; validation, W.Z.; methodology,
D.Z.; data curation, W.D.; conceptualization, H.G.; project administration, S.Z. All authors have read
and agreed to the published version of the manuscript.
Funding: This research was funded by Major Science and Technology Special Projects in Henan Province
(221100210600), Major Science and Technology Special Projects in Henan Province (201400211000), Major
Science and Technology Special Projects in Henan Province (201400210100), and the Science and
Technology Tackling Plan of Henan Province (222102320220).
Data Availability Statement: Not applicable.
Conﬂicts of Interest: The authors declare no conﬂict of interest.
125


---

Agronomy 2023, 13, 1842
References
1.
Li, H.; Wang, J.; Zhang, J.; Liu, T.; Acquah, G.E.; Yuan, H. Combining Variable Selection and Multiple Linear Regression for Soil
Organic Matter and Total Nitrogen Estimation by DRIFT-MIR Spectroscopy. Agronomy 2022, 12, 638. [CrossRef]
2.
Otto, R.; Castro, S.A.Q.; Mariano, E.; Castro, S.G.Q.; Franco, H.C.J.; Trivelin, P.C.O. Nitrogen Use Efﬁciency for Sugarcane-Biofuel
Production: What Is Next? BioEnergy Res. 2016, 9, 1272–1289. [CrossRef]
3.
Kaushal, S.S.; Lewis, W.M., Jr.; McCutchan, J.H., Jr. Land Use Change and Nitrogen Enrichment of A Rocky Mountain Watershed.
Ecol. Appl. 2006, 16, 299–312. [CrossRef]
4.
Peng, Y.; Wang, L.; Zhao, L.; Liu, Z.; Lin, C.; Hu, Y.; Liu, L. Estimation of Soil Nutrient Content Using Hyperspectral Data.
Agriculture 2021, 11, 1129. [CrossRef]
5.
Bao, Y.; Meng, X.; Ustin, S.; Wang, X.; Zhang, X.; Liu, H.; Tang, H. Vis-SWIR spectral prediction model for soil organic matter with
different grouping strategies. CATENA 2020, 195, 104703. [CrossRef]
6.
Kuang, B.; Mouazen, A.M. Non-biased prediction of soil organic carbon and total nitrogen with vis–NIR spectroscopy, as affected
by soil moisture content and texture. Biosyst. Eng. 2013, 114, 249–258. [CrossRef]
7.
Sun, H.; Zhao, Z.; Zhao, J.; Chen, W. Inversion of Topsoil Organic Matter Content by Hyperspectral Remote Sensing of Zhuhai-1.
Remote Sens. Inf. 2020, 35, 40–46. [CrossRef]
8.
Wang, Y.; Zhang, X.; Sun, W.; Wang, J.; Ding, S.; Liu, S. Effects of hyperspectral data with different spectral resolutions on the
estimation of soil heavy metal content: From ground-based and airborne data to satellite-simulated data. Sci. Total Environ. 2022,
838, 156129. [CrossRef]
9.
Yin, F.; Wu, M.; Liu, L.; Zhu, Y.; Feng, J.; Yin, D.; Yin, C.; Yin, C. Predicting the abundance of copper in soil using reﬂectance
spectroscopy and GF5 hyperspectral imagery. Int. J. Appl. Earth Obs. Geoinf. 2021, 102, 102420. [CrossRef]
10.
Liu, Y.; Sun, D.; Han, B.; Zhu, H.; Liu, S.; Yuan, J. Development of Advanced Visible and Short-wave Infrared Hyperspectral
Imager Onboard ZY-1-02D Satellite. Spacecr. Eng. 2020, 29, 85–92. [CrossRef]
11.
Shang, K.; Gu, H.; Yang, Y. Inversion of Total Copper Content in Mining Soils with Different Spectral Pretreatment Techniques
Using AHSI/ZY1-02D Data. In Proceedings of the 2021 IEEE International Geoscience and Remote Sensing Symposium IGARSS
2021, Brussels, Belgium, 11–16 July 2021; pp. 6461–6464. [CrossRef]
12.
Yang, Y.; Shang, K.; Xiao, C.; Wang, C.; Tang, H. Spectral Index for Mapping Topsoil Organic Matter Content Based on ZY1-02D
Satellite Hyperspectral Data in Jiangsu Province, China. ISPRS Int. J. Geo-Inf. 2022, 11, 111. [CrossRef]
13.
Meng, X.; Bao, Y.; Liu, J.; Liu, H.; Zhang, X.; Zhang, Y.; Wang, P.; Tang, H.; Kong, F. Regional soil organic carbon prediction model
based on a discrete wavelet analysis of hyperspectral satellite data. Int. J. Appl. Earth Obs. Geoinf. 2020, 89, 102111. [CrossRef]
14.
Zhang, Y.; Li, M.; Zheng, L.; Qin, Q.; Lee, W.S. Spectral features extraction for estimation of soil total nitrogen content based on
modiﬁed ant colony optimization algorithm. Geoderma 2019, 333, 23–34. [CrossRef]
15.
Rossel, R.A.V.; Cattle, S.R.; Ortega, A.; Fouad, Y. In situ measurements of soil colour, mineral composition and clay content by
vis–NIR spectroscopy. Geoderma 2009, 150, 253–266. [CrossRef]
16.
Xie, S.; Ding, F.; Chen, S.; Wang, X.; Li, Y.; Ma, K. Prediction of soil organic matter content based on characteristic band selection
method. Spectrochim. Acta Part A Mol. Biomol. Spectrosc. 2022, 273, 120949. [CrossRef]
17.
Shen, L.; Gao, M.; Yan, J.; Li, Z.; Leng, P.; Yang, Q.; Duan, S. Hyperspectral Estimation of Soil Organic Matter Content using
Different Spectral Preprocessing Techniques and PLSR Method. Remote Sens. 2020, 12, 1206. [CrossRef]
18.
Liu, J.; Dong, Z.; Xia, J.; Wang, H.; Meng, T.; Zhang, R.; Han, J.; Wang, N.; Xie, J. Estimation of soil organic matter content based
on CARS algorithm coupled with random forest. Spectrochim. Acta Part A Mol. Biomol. Spectrosc. 2021, 258, 119823. [CrossRef]
[PubMed]
19.
Yu, Q.; Yao, T.; Lu, H.; Feng, W.; Xue, Y.; Liu, B. Improving estimation of soil organic matter content by combining Landsat 8 OLI
images and environmental data: A case study in the river valley of the southern Qinghai-Tibet Plateau. Comput. Electron. Agric.
2021, 185, 106144. [CrossRef]
20.
Vašát, R.; Kodešová, R.; Klement, A.; Bor˚uvka, L. Simple but efﬁcient signal pre-processing in soil organic carbon spectroscopic
estimation. Geoderma 2017, 298, 46–53. [CrossRef]
21.
Zhang, Z.; Ding, J.; Zhu, C.; Wang, J. Combination of efﬁcient signal pre-processing and optimal band combination algorithm
to predict soil organic matter through visible and near-infrared spectra. Spectrochim. Acta Part A Mol. Biomol. Spectrosc. 2020,
240, 118553. [CrossRef]
22.
Gao, L.; Zhu, X.; Han, Z.; Wang, L.; Zhao, G.; Jiang, Y. Spectroscopy-Based Soil Organic Matter Estimation in Brown Forest Soil
Areas of the Shandong Peninsula, China. Pedosphere 2019, 29, 810–818. [CrossRef]
23.
Leardi, R. Application of genetic algorithm-PLS for feature selection in spectral data sets. J. Chemom. 2000, 14, 643–655. [CrossRef]
24.
Zhang, Y.; Chen, W.; Tang, Z.; Gu, J.; Mo, L.; Chen, H. Application of Interval Partial Least Squares with Differential Evolution
Algorithm in Wavelength Selection of Near Infrared Spectroscopy for Fishmeal. FENXI CESHI XUEBAO J. Instrum. Anal. 2020,
39, 1392–1397. [CrossRef]
25.
Cao, F.; Yang, Z.; Ren, J.; Jiang, M.; Ling, W. Linear vs. Nonlinear Extreme Learning Machine for Spectral-Spatial Classiﬁcation of
Hyperspectral Images. Sensors 2017, 17, 2603. [CrossRef] [PubMed]
26.
Kooistra, L.; Wehrens, R.; Leuven, R.S.E.W.; Buydens, L.M.C. Possibilities of visible–near-infrared spectroscopy for the assessment
of soil contamination in river ﬂoodplains. Anal. Chim. Acta 2001, 446, 97–105. [CrossRef]
126


---

Agronomy 2023, 13, 1842
27.
Zhang, S.; Shen, Q.; Nie, C.; Huang, Y.; Wang, J.; Hu, Q.; Ding, X.; Zhou, Y.; Chen, Y. Hyperspectral inversion of heavy metal
content in reclaimed soil from a mining wasteland based on different spectral transformation and modeling methods. Spectrochim.
Acta Part A Mol. Biomol. Spectrosc. 2019, 211, 393–400. [CrossRef]
28.
Zhao, H.; Liu, P.; Qiao, B.; Wu, K. The Spatial Distribution and Prediction of Soil Heavy Metals Based on Measured Samples and
Multi-Spectral Images in Tai Lake of China. Land 2021, 10, 1227. [CrossRef]
29.
Kinoshita, R.; Roupsard, O.; Chevallier, T.; Albrecht, A.; Taugourdeau, S.; Ahmed, Z.; van Es, H.M. Large topsoil organic carbon
variability is controlled by Andisol properties and effectively assessed by VNIR spectroscopy in a coffee agroforestry system of
Costa Rica. Geoderma 2016, 262, 254–265. [CrossRef]
30.
Mouazen, A.M.; Kuang, B.; De Baerdemaeker, J.; Ramon, H. Comparison among principal component, partial least squares and
back propagation neural network analyses for accuracy of measurement of selected soil properties with visible and near infrared
spectroscopy. Geoderma 2010, 158, 23–31. [CrossRef]
31.
Xu, S.; Zhao, Y.; Wang, M.; Shi, X. Comparison of multivariate methods for estimating selected soil properties from intact soil
cores of paddy ﬁelds by Vis–NIR spectroscopy. Geoderma 2018, 310, 29–43. [CrossRef]
32.
Rossel, R.A.V.; Behrens, T. Using data mining to model and interpret soil diffuse reﬂectance spectra. Geoderma 2010, 158, 46–54.
[CrossRef]
33.
Xu, Z.; Chen, S.; Zhu, B.; Chen, L.; Ye, Y.; Lu, P. Evaluating the Capability of Satellite Hyperspectral Imager, the ZY1–02D, for
Topsoil Nitrogen Content Estimation and Mapping of Farmlands in Black Soil Area, China. Remote Sens. 2022, 14, 1008. [CrossRef]
34.
Gao, F.; Chen, S.; Du, X.; Zhou, X.; Wang, X. FOSS Kjeltec 8400 Automatic Kjeldahl Nitrogen Determinator for Determination of
Total Nitrogen in Soil. Tianjin Agric. Sci. 2022, 28, 76–80. [CrossRef]
35.
Zhang, Q.; Zhang, H.; Liu, W.; Zhao, S. Inversion of heavy metals content with hyperspectral reﬂectance in soil of well-facilitied
capital farmland construction areas. Trans. Chin. Soc. Agric. Eng. 2017, 33, 230–239. [CrossRef]
36.
Petropoulos, G.P.; Arvanitis, K.; Sigrimis, N. Hyperion hyperspectral imagery analysis combined with machine learning classiﬁers
for land use/cover mapping. Expert Syst. Appl. 2012, 39, 3800–3809. [CrossRef]
37.
Sorol, N.; Arancibia, E.; Bortolato, S.A.; Olivieri, A.C. Visible/near infrared-partial least-squares analysis of Brix in sugar cane
juice. Chemom. Intell. Lab. Syst. 2010, 102, 100–109. [CrossRef]
38.
Tibshirani, R. Regression Shrinkage and Selection via the Lasso. J. R. Stat. Soc. Ser. B 1996, 58, 267–288. [CrossRef]
39.
Storn, R. On the usage of differential evolution for function optimization. In Proceedings of the North American Fuzzy Information
Processing, Berkeley, CA, USA, 19–22 June 1996. [CrossRef]
40.
Chattopadhyay, S.; Mishra, S.; Goswami, S. Feature Selection Using Differential Evolution with Binary Mutation Scheme; IEEE:
Durgapur, India, 2016. [CrossRef]
41.
Minhoni, R.T.D.A.; Scudiero, E.; Zaccaria, D.; Saad, J.C.C. Multitemporal satellite imagery analysis for soil organic carbon
assessment in an agricultural farm in southeastern Brazil. Sci. Total Environ. 2021, 784, 147216. [CrossRef] [PubMed]
42.
Wang, F.; Shi, Z.; Biswas, A.; Yang, S.; Ding, J. Multi-algorithm comparison for predicting soil salinity. Geoderma 2020, 365, 114211.
[CrossRef]
43.
Demattê, J.A.M.; Ramirez-Lopez, L.; Marques, K.P.P.; Rodella, A.A. Chemometric soil analysis on the determination of speciﬁc
bands for the detection of magnesium and potassium by spectroscopy. Geoderma 2017, 288, 8–22. [CrossRef]
44.
Jakab, G.; Rieder, Á.; Vancsik, A.V.; Szalai, Z. Soil organic matter characterisation by photometric indices or photon correlation
spectroscopy: Are they comparable? Hung. Geogr. Bull. 2018, 67, 109–120. [CrossRef]
45.
Smola, A.; Scholkopf, B. A tutorial on support vector regression. Stat. Comput. 2004, 14, 199–222. [CrossRef]
46.
Peng, X.; Shi, T.; Song, A.; Chen, Y.; Gao, W. Estimating Soil Organic Carbon Using VIS/NIR Spectroscopy with SVMR and SPA
Methods. Remote Sens. 2014, 6, 2699–2717. [CrossRef]
47.
Wang, X.; Zhang, F.; Kung, H.; Johnson, V.C. New methods for improving the remote sensing estimation of soil organic matter
content (SOMC) in the Ebinur Lake Wetland National Nature Reserve (ELWNNR) in northwest China. Remote Sens. Environ.
2018, 218, 104–118. [CrossRef]
48.
Guo, H.; Zhang, R.; Dai, W.; Zhou, X.; Zhang, D.; Yang, Y.; Cui, J. Mapping Soil Organic Matter Content Based on Feature Band
Selection with ZY1-02D Hyperspectral Satellite Data in the Agricultural Region. Agronomy 2022, 12, 2111. [CrossRef]
49.
Zornoza, R.; Guerrero, C.; Mataix-Solera, J.; Scow, K.M.; Arcenegui, V.; Mataix-Beneyto, J. Near infrared spectroscopy for
determination of various physical, chemical and biochemical properties in Mediterranean soils. Soil Biol. Biochem. 2008, 40,
1923–1930. [CrossRef]
50.
Buddenbaum, H.; Steffens, M. The Effects of Spectral Pretreatments on Chemometric Analyses of Soil Proﬁles Using Laboratory
Imaging Spectroscopy. Appl. Environ. Soil Sci. 2012, 2012, 274903. [CrossRef]
51.
Li, B.; Xie, W. Adaptive fractional differential approach and its application to medical image enhancement. Comput. Electr. Eng.
2015, 45, 324–335. [CrossRef]
52.
Mehmood, T.; Liland, K.H.; Snipen, L.; Sæbø, S. A review of variable selection methods in Partial Least Squares Regression.
Chemom. Intell. Lab. Syst. 2012, 118, 62–69. [CrossRef]
53.
Vohland, M.; Ludwig, M.; Thiele-Bruhn, S.; Ludwig, B. Quantiﬁcation of Soil Properties with Hyperspectral Data: Selecting
Spectral Variables with Different Methods to Improve Accuracies and Analyze Prediction Mechanisms. Remote Sens. 2017, 9, 1103.
[CrossRef]
127


---

Agronomy 2023, 13, 1842
54.
Yang, H.; Ju, J.; Guo, H.; Qiao, B.; Nie, B.; Zhu, L. Bathymetric Inversion and Mapping of Two Shallow Lakes Using Sentinel-2
Imagery and Bathymetry Data in the Central Tibetan Plateau. IEEE J. Sel. Top. Appl. Earth Obs. Remote Sens. 2022, 15, 4279–4296.
[CrossRef]
55.
Yang, H.; Guo, H.; Dai, W.; Nie, B.; Qiao, B.; Zhu, L. Bathymetric mapping and estimation of water storage in a shallow lake using
a remote sensing inversion method based on machine learning. Int. J. Digit. Earth 2022, 15, 789–812. [CrossRef]
56.
Guo, H.; Dai, W.; Zhang, R.; Zhang, D.; Qiao, B.; Zhang, G.; Zhao, S.; Shang, J. Mineral content estimation for salt lakes on the
Tibetan plateau based on the genetic algorithm-based feature selection method using Sentinel-2 imagery: A case study of the
Bieruoze Co and Guopu Co lakes. Front. Earth Sci. 2023, 11, 1118118. [CrossRef]
Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
128


---

Citation: Zhang, M.; Xue, Y.; Zhan, Y.;
Zhao, J. Semi-Supervised Semantic
Segmentation-Based Remote Sensing
Identiﬁcation Method for Winter
Wheat Planting Area Extraction.
Agronomy 2023, 13, 2868.
https://doi.org/10.3390/
agronomy13122868
Academic Editor: Mario Cunha
Received: 27 October 2023
Revised: 19 November 2023
Accepted: 20 November 2023
Published: 22 November 2023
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
Semi-Supervised Semantic Segmentation-Based Remote
Sensing Identiﬁcation Method for Winter Wheat Planting
Area Extraction
Mingmei Zhang 1, Yongan Xue 2, Yuanyuan Zhan 3 and Jinling Zhao 3,*
1
Department of Geological and Surveying Engineering, Shanxi Institute of Energy, Jinzhong 030600, China;
zhangmm@sxie.edu.cn
2
College of Mining Engineering, Taiyuan University of Technology, Taiyuan 030024, China;
xueyongan@tyut.edu.cn
3
National Engineering Research Center for Agro-Ecological Big Data Analysis & Application,
Anhui University, Hefei 230601, China; p20201094@stu.ahu.edu.cn
*
Correspondence: zhaojl@ahu.edu.cn
Abstract: To address the cost issue associated with pixel-level image annotation in fully supervised
semantic segmentation, a method based on semi-supervised semantic segmentation is proposed for
extracting winter wheat planting areas. This approach utilizes self-training with pseudo-labels to
learn from a small set of images with pixel-level annotations and a large set of unlabeled images,
thereby achieving the extraction. In the constructed initial dataset, a random sampling strategy is
employed to select 1/16, 1/8, 1/4, and 1/2 proportions of labeled data. Furthermore, in conjunction
with the concept of consistency regularization, strong data augmentation techniques are applied
to the unlabeled images, surpassing classical methods such as cropping and rotation to construct a
semi-supervised model. This effectively alleviates overﬁtting caused by noisy labels. By comparing
the prediction results of different proportions of labeled data using SegNet, DeepLabv3+, and U-Net,
it is determined that the U-Net network model yields the best extraction performance. Moreover, the
evaluation metrics MPA and MIoU demonstrate varying degrees of improvement for semi-supervised
semantic segmentation compared to fully supervised semantic segmentation. Notably, the U-Net
model trained with 1/16 labeled data outperforms the models trained with 1/8, 1/4, and 1/2 labeled
data, achieving MPA and MIoU scores of 81.63%, 73.31%, 82.50%, and 76.01%, respectively. This
method provides valuable insights for extracting winter wheat planting areas in scenarios with
limited labeled data.
Keywords: semi-supervised classiﬁcation; sematic segmentation; winter wheat; self-training;
data augmentation
1. Introduction
Semantic segmentation is a fundamental task in the ﬁeld of computer vision, and
it has made signiﬁcant progress in many application areas [1–3]. Fully supervised se-
mantic segmentation learns to assign pixel-level semantic labels by generalizing from a
large number of densely annotated images. Despite rapid progress, the cost of manually
annotating pixels is much higher compared to other visual tasks such as image classiﬁca-
tion and object detection. Reliable pixel-wise segmentation annotations are typically only
available for a few classes and images, making fully supervised semantic segmentation
challenging for tasks involving diverse objects. To further simplify the process of acquiring
high-quality data, semi-supervised semantic segmentation has been proposed, which learns
models from a small number of labeled images and a large number of unlabeled images
to achieve the ﬁnal segmentation goal. Many researchers have applied semi-supervised
semantic segmentation to crop extraction. Casado-García et al. [4] used a pseudo-label
Agronomy 2023, 13, 2868. https://doi.org/10.3390/agronomy13122868
https://www.mdpi.com/journal/agronomy
129


---

Agronomy 2023, 13, 2868
semi-supervised learning method combined with a semantic segmentation network to
segment natural color images of vineyards captured by cameras for plant yield monitoring.
Zheng et al. [5] improved segmentation accuracy with a small number of labeled data by
using a semi-supervised adversarial semantic segmentation network for building extraction
on three different resolution datasets (WBD, MBD, and GID). Mukhtar et al. [6] proposed
a semi-supervised method based on cross-consistency for semantic segmentation of RGB
images captured by drones and further counted the extracted plant clusters, providing
insights for studying other crops (such as rice and maize) using a small number of labeled
images. In the ﬁeld of semi-supervised semantic segmentation, two widely used forms of
semi-supervised methods are entropy minimization and consistency regularization [7].
Self-training [8,9], also known as self-supervised learning, is a semi-supervised learning
technique where a model iteratively generates pseudo-labels for unlabeled data and then
uses these pseudo-labeled samples to retrain itself. It aims to improve the model’s accuracy
by iteratively refining its own predictions, often by considering high-confidence predictions
as pseudo-labels. Zhu et al. [10] achieved optimal performance with less supervision using
the self-training semi-supervised method on the Cityscape, CamVid, and KITTI datasets.
Feng et al. [11] proposed a dynamic self-training and class-balanced curriculum algorithm for
semi-supervised semantic segmentation. They achieved robustness to pseudo-label noise in
self-training by weighting the pixel-wise loss based on predicted confidences and providing a
pseudo-label curriculum to gradually label all unlabeled data, demonstrating good perfor-
mance on PASCAL VOC 2012 and Cityscapes. Zoph et al. [12] compared self-training with
ImageNet pre-training and revealed the universality and flexibility of self-training. These
studies serve as typical examples of self-training methods. However, this approach also has
certain limitations. If the teacher model trained based on labeled data contains errors, it can
lead to erroneous results in the subsequent student model.
Recently, methods based on consistency regularization have been proposed, which
rely on the fact that unlabeled and labeled data share the same distribution. Therefore, these
methods aim to train models that have consistent and reliable predictions for both labeled
and unlabeled data. One widely researched approach is to use different unlabeled images
under different transformations as inputs to the model and enforce consistency loss on the
predicted masks. In consistency regularization methods [13,14], consistency is enhanced by
augmenting input images, feature representations, and networks to ensure consistency with
various perturbations, such as input perturbations, which involve perturbing unlabeled
data [15,16]. Based on the clustering assumption, data points with different class labels are
separated from each other, while similar data points have similar outputs. Therefore, if
an unlabeled data point is perturbed and consistency constraints are enforced on the pre-
dicted masks of the perturbed images, the predicted results should not change signiﬁcantly.
Common transformations include data augmentation techniques such as adding noise,
cropping, and scaling [17], as well as methods like CutMix [18] and ClassMix [19]. These
form the basis of consistency-based methods and many self-supervised learning methods,
all of which focus on leveraging unlabeled data. For example, the Π-model parameterizes
input samples with different noises and adds a regularization term to reduce the differ-
ence between the outputs of the perturbed samples and the original inputs. Temporal
ensembling [20] and mean teacher [21] involve ensemble learning, using exponentially
moving average (EMA) weights to improve the quality of labels for perturbed samples.
CCT (cross-consistency training) [22] is a semi-supervised semantic segmentation method
based on cross-consistency, which applies perturbations to the input of the encoder instead
of directly perturbing the input, exploring the application of perturbations at different net-
work layers in the segmentation network. Interpolation consistency training (ICT) achieves
a modiﬁcation in the perturbation method by using a mixture with another unlabeled
sample instead of adding random noise, which is considered more effective in dealing with
low-margin unlabeled points. Berthelot et al. [23] further propose sharpening artiﬁcial
labels for unlabeled data and using MixUp to mix labeled and unlabeled data.
130


---

Agronomy 2023, 13, 2868
Generative adversarial networks (GANs) are generally utilized for tasks related to
generative modeling, where they generate data that are similar to the training data. They
indirectly might beneﬁt semi-supervised learning but not as a direct supervision signal, are
not easy to optimize, and may encounter mode collapse issues [24]. Pseudo-labeling [25]
is a combination of entropy minimization and consistency regularization, which relies on
the assumption that pseudo-labels generated by a teacher model can beneﬁt the training
of a new model. FixMatch [26] achieves consistency training by applying strong data
augmentation (Cutout, CTAugment, and RandAugment) to the unlabeled loss and input
for pseudo-label generation, encouraging the outputs of two augmented inputs to remain
consistent. As an extension of FixMatch, PseudoSeg [27] uses weak and strong augmen-
tations on an unlabeled image and uses the predictions of the weakly augmented image
as pseudo-labels for the strongly augmented image. This method generates pseudo-labels
using only the image itself.
In conclusion, semi-supervised learning offers a signiﬁcant reduction in the annotation
process, resulting in resource savings in terms of manpower and materials. Nevertheless,
it can be found that the performance of these semi-supervised semantic methods can be
limited by the quality and quantity of the labeled data available. Inaccurate or inconsis-
tent annotations can hinder the learning process and result in suboptimal segmentation
performance. In addition, some methods may require complex architectures or training
procedures, which can make them computationally expensive and difﬁcult to implement
in real-world applications. It is necessary to reduce the reliance of segmentation methods
on high-quality pseudo-labels while simultaneously minimizing the number of iterative
rounds required to generate such labels. Currently, most related studies have focused
on publicly available datasets, with limited research on remote sensing crop extraction.
This paper aims to extract winter wheat planting areas using a semi-supervised semantic
segmentation method that combines entropy minimization and consistency regularization.
The proposed approach utilizes a deep learning semantic segmentation network to achieve
the desired results. By eliminating the need to ﬁlter high-quality pseudo-labels and gener-
ating them only once for unannotated images, signiﬁcant reductions in training time can
be achieved.
2. Materials and Methods
2.1. Study Area
The selected study area (Figure 1) is Zhengding County and Zengcun Town, Gaocheng
District, Shijiazhuang City, Hebei Province, China, located at approximately 37◦51′~38◦18′ N,
114◦39′~114◦59′ E. The study area has a temperate semi-humid to semi-arid continental
monsoon climate, with distinct seasons in most regions. The annual average temperature is
12.9 ◦C, and the annual average precipitation is 550 mm. Cultivated land is the predominant
land use type in this region, with winter wheat being one of the major food crops.
2.2. Data Preprocessing and Label Generation
Based on the phenological characteristics of winter wheat, during the grain filling stage,
its growth is more advanced compared to other crops, which are either not yet sown or have
just been sown. At this stage, there is a significant difference between winter wheat and
other land cover types, enabling the high-precision segmentation and extraction of wheat
planting areas. Therefore, in this study, remote sensing imagery data were acquired during the
milk-ripe stage of winter wheat, around mid-to-late May. A Landsat-8 OLI (operational land
imager) image was acquired, and data preprocessing was also performed. After finishing the
geometric and radiometric corrections, the image fusion with 15 m panchromatic and 30 m
multispectral bands was carried out using the high-pass filtering fusion.
Subsequently, the labeled data were generated using the preprocessed image. Firstly,
the remote sensing imagery was opened using ArcGIS Desktop 10.8 software. The wheat
area was delineated on the original image, and a vector was generated to create labels
in PNG format. In the labels, wheat areas were represented by white color with a pixel
131


---

Agronomy 2023, 13, 2868
value of 1, while non-wheat areas (background) were represented by black color with a
pixel value of 0. Simultaneously, the original remote sensing imagery was saved as JPG
format output. Both the original imagery data and label data were randomly cropped to
256 × 256 pixels. The ﬁle names of the original imagery data corresponded to the label
data. Data augmentation operations were performed, including rotation, mirror operations,
brightness adjustment, and adding noises (Gaussian noise, salt and pepper noise).
Figure 1. Geographical location of the study area.
2.3. Data Augmentation
Self-training, relying on an initial model trained with labeled data, does not attempt
to address the negative impact of noisy pseudo-labels and is not well-suited for the sparse
labeling mechanism in semi-supervised learning. Speciﬁcally, when iteratively overﬁtting
to incorrect supervision, errors in pseudo-labels accumulate and signiﬁcantly degrade the
performance of the student model. Additionally, in this self-learning process, the introduced
information during training is insufﬁcient, resulting in a severe coupling problem between
the teacher model and the retrained student model. As the predicted pseudo-labels in
the second stage may still contain a considerable amount of noise, directly retraining on
these images and labels containing noise can easily lead to overﬁtting to the noisy labels.
Speciﬁcally, the student model is forced to learn the pseudo-labels from the teacher model
in a supervised manner during retraining. However, due to the same network structure
and similar initialization of the teacher and student models, they tend to make similar true
and false predictions on unlabeled images, making it difﬁcult for the student model to
learn additional information beyond minimizing entropy during training.
To address the above issues, namely overﬁtting to noisy labels and the prediction
coupling between the student and teacher models, data augmentation is applied to the
unlabeled images during the retraining stage to propose more challenging optimization ob-
jectives for the student model. Data augmentation is an effective regularization technique,
with basic strategies such as random ﬂipping and cropping commonly used in training
visual models. Classic augmentation perturbations, such as cropping, scaling, and rotation,
were also used on the original images in the data set construction, and these basic pertur-
bations as weak data augmentation are difﬁcult to confuse output categories. Therefore,
stronger and more diverse augmentations were used on the unlabeled images in semi-
supervised semantic segmentation. Color transformation data augmentation was used,
including Grayscale, Colorjitter, Blur, and RandomInvert, as well as spatial transformation
using Cutout [28] (Figure 2).
132


---

Agronomy 2023, 13, 2868
Figure 2. Comparison of different data augmentation methods: (a) Original image; (b) Grayscale;
(c) Colorjitter; (d) Blur; (e) RandomInvert; and (f) Cutout.
2.4. Experimental Environment and Parameter Setting
The experimental setup consisted of an Intel Xeon Gold 6248R processor, 192 GB of
memory, an NVIDIA Quadro P4000 graphics card, and the GPU acceleration library CUDA
10.0 with the PyTorch deep learning framework. For model training, the SGD optimizer
was chosen as the parameter optimizer, with a base learning rate of 0.001, 80 training
iterations, and a step size of 8. Weak data augmentation techniques, such as rotation,
mirroring, and noise addition, were applied as discussed in the previous section. Strong
data augmentation techniques on unlabeled images were implemented with the following
settings: Grayscale random probability p was set to 0.5; Colorjitter had brightness, contrast,
and saturation values of 0.5 and a hue value of 0.25; Blur had a sigma value range of
(0.1, 2.0); RandomInvert had a random probability p of 0.5; and Cutout had a size value
range of (0.02, 0.4).
2.5. Methodology
2.5.1. Entropy Minimization
Entropy minimization [29] is an effective semi-supervised approach for achieving
clustering assumptions, as it encourages more conﬁdent predictions for unlabeled data
by forcing the classiﬁer to make low-entropy predictions. Under the assumption that
the majority of data points are far from the decision boundary, this method prevents the
decision boundary of the network from being close to the data points; otherwise, it would
be forced to produce less reliable predictions. This approach can be achieved by adding a
loss term for predictions, as follows:
L = −
c
∑
k=1
fθ(x)k log fθ(x)k
(1)
where k is the number of classes and fθ(x)k is the model’s conﬁdence in predicting whether
x belongs to class k. The sum of conﬁdence for all classes is 1, meaning that when the
prediction value for one class is close to 1, the prediction values for other classes are close
to 0, resulting in minimized entropy.
Self-training is a form of entropy minimization in semi-supervised learning. Its main
idea is to collect both labeled and unlabeled data, but only use the labeled data to train an
initial teacher model. This model is then used to construct pseudo-labels for the unlabeled
data, which are combined with the labeled data for joint training to obtain a new student
133
