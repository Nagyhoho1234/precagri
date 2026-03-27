# Pages 241-260

*Source: Hyperspectral & Multispectral Imaging for PA, pages 241-260*

Agronomy 2024, 14, 1052
the impact of random noise [48]. RFR is a non-parametric regression method based on
the decision tree approach. RFR constructs multiple decision trees on different subsets
of the data, training models on each subset. By aggregating the predictions from all the
individual trees, RFR enhances the model’s accuracy and reduces the prediction error [49].
RFR exhibits stable performance even in the presence of noise, effectively managing issues
of information redundancy and overﬁtting. SVR is a non-linear regression model that oper-
ates on the principle of structural risk minimization. It seeks to ﬁnd the hyperplane that
maximizes the margin for feature variables by minimizing the cost function, resulting in a
model with strong robustness and generalizability [50]. GPR is a Bayesian non-parametric
method that performs regression by using a Gaussian process prior on the data. It also
provides posterior predictions, offering good generalizability and interpretability, making
it suitable for handling small datasets and non-linear problems [51]. The four machine
learning methods mentioned above were implemented using R language version 4.3.1 (R
Foundation, Vienna, Austria). In the study, the hyperparameters for each algorithm were
speciﬁed as follows. For PLSR, the number of components (ncomp) was set to a range
of 1–5. In RFR, the number of predictors randomly selected (mtry) was set to 3, and the
number of trees (ntrees) was set to 1000. For SVR with a Gaussian kernel, the standard
deviation (sigma) of the kernel function ranged from 0.01 with an increment of 0.01 up to
0.2. The regularization parameter (C) ranged from 0.01 with an increment of 0.1 up to 2.
GPR utilized a linear kernel for the regression task. To ensure the reproducibility of the
results, a random seed was set for the execution of the algorithms. Additionally, all the
aforementioned algorithms opted for data preprocessing through centering and scaling.
This study randomly divided the wheat LNC dataset from four critical growth stages
over two years (n = 288) into calibration and validation datasets. One-third of the data
were used to construct the LNC estimation model (Calibration, n = 96), and two-thirds
were used for model evaluation (Validation, n = 192). The study employed three statistical
metrics to evaluate the model performance, including coefﬁcient of determination (R2), Root
Mean Square Error (RMSE), and the Relative Prediction Deviation (RPD). R2 represents the
proportion of variance in the dependent variable that is explained by the model. It serves
as a general indicator of model performance. The closer the R2 value is to 1, the better
the correlation between predicted and actual values. The RMSE translates the squared
prediction errors into units that are consistent with the actual values, effectively reﬂecting
the discrepancies between predictions and reality. The RPD also evaluates the stability of
the model by reﬂecting the differences between predicted and actual values. A higher RPD
indicates smaller discrepancies between predictions and actual values, suggesting better
model stability. Additionally, the ﬂowchart from data acquisition to model construction
and evaluation is shown in Figure 3.
R2 = 1 −∑n
i=1(yi −ˆyi)2
∑n
i=1(yi −y)2
(1)
RMSE =

∑n
i=1(yi −ˆyi)2
n
(2)
RPD =
SD
RMSE
(3)
In the formulas, yi and ˆyi represent the observed and predicted values of LNC, re-
spectively, y is the mean of the observed LNC values, n is the sample size, and SD is the
standard deviation of the reference values.
234


---

Agronomy 2024, 14, 1052
 
Figure 3. Flow chart of wheat LNC estimation modelling method.
235


---

Agronomy 2024, 14, 1052
3. Results
3.1. Variations in Winter Wheat LNC
Figure 4 illustrates the distribution and variation of LNC across four critical growth
stages of winter wheat. From Jointing to Late ﬁlling, the mean values of each sample
gradually decrease, speciﬁcally Mean J-LF: 4.141, 2.888, 2.380, and 1.253, while the standard
deviation remains relatively stable, with a range of 0.668 to 0.831. The point density distri-
bution across the four key growth stages is not uniform, indicating signiﬁcant differences
in LNC at each stage, and a decreasing trend in LNC values.
Figure 4. Description of LNC for different growth stages of winter wheat, where J–LF stands for
Jointing, Booting, Early ﬁlling, and Late ﬁlling.
3.2. The Response of Spectral Information to Multiple Growth Stages LNC
3.2.1. Correlation between LNC and VIs at Multiple Growth Stages
The correlation analysis results between commonly used VIs and LNC are shown
in Figure 5. The correlation coefﬁcients between VIs and LNC vary signiﬁcantly across
different growth stages, with most VIs reaching their peak correlation at the Booting stage
and then gradually decreasing during the Early ﬁlling and Late ﬁlling stages (Figure 5a).
As indicated in Figure 5b, the VIs used in this study all show moderate correlations with
LNC across multiple growth stages of winter wheat (p < 0.05). Among them, TVI has the
strongest correlation (|r| = 0.593, p < 0.001), while GCVI has the weakest (|r| = 0.158,
p < 0.05). Integrating the correlations across different growth stages (Figure 5a), the overall
correlation of VIs with LNC smooths out the high and low values of correlation coefﬁcients
at each stage, reﬂecting the overall relationship between VIs and LNC across growth stages.
Additionally, since this study constructed six SFCID and six SFCIT, to facilitate subsequent
comparative analysis of the performance of commonly used VIs in LNC estimation across
multiple growth stages, the top six VIs with the strongest correlations were selected for
236


---

Agronomy 2024, 14, 1052
LNC modeling (Figure 5b); these are TVI, PSRI, MTCI, NPCI, BRI, and CI, with correlation
coefﬁcients (|r|) of 0.593, 0.588, 0.543, 0.523, 0.517, and 0.517, respectively.
3.2.2. Correlation between LNC and SFCIs at Multiple Growth Stages
Based on the spectral reﬂectance of winter wheat canopies, SFCIs sensitive to LNC
across multiple growth stages were constructed using the formulas from Table 4, which
include six SFCID and six SFCIT. The correlation analysis results between these SFCIs and
LNC during multiple growth stages of winter wheat are shown in Figure 6. To explore
the potential of SFCIs for estimating LNC across wheat’s multiple growth stages, the
SFCIs with the strongest correlation for each FCI treatment were selected for subsequent
modeling, resulting in a total of six SFCID and six SFCIT. Among the SFCID, the six with
the highest correlation with LNC across winter wheat’s multiple growth stages are SFCID1
(RE,R), SFCID2 (B,R), SFCID3 (R,RE), SFCID4 (R,B), SFCID5 (RE,R), and SFCID6 (B,R), with
correlation coefﬁcients (r) of 0.532, 0.652, −0.564, −0.598, 0.564, and 0.641, respectively.
Among the SFCIT, the six with the highest correlation with LNC are SFCIT1 (RE,R,NIR),
SFCIT2 (R,RE,B), SFCIT3 (RE,R,NIR), SFCIT4 (NIR,R,RE), SFCIT5(R,R,RE), and SFCIT6
(R,B,RE), with correlation coefﬁcients (r) of 0.780, −0.597, 0.713, −0.661, −0.564, and 0.663,
respectively. From Figure 6, it can be observed that SFCIT has a better correlation with LNC
across multiple growth stages of wheat compared to SFCID, and SFCIs constructed with
multiple spectral reﬂectance bands show a stronger association with wheat LNC.
 
Figure 5. Correlation between LNC and VIs across multiple growth stages. (a) Variation in correlation
at four growth stages. (b) Correlation analysis results across multiple growth stages. *** indicates
p < 0.001, ** indicates p < 0.01, and * indicates p < 0.05.
3.2.3. Estimating LNC of Winter Wheat across Multiple Growth Stages Using
Spectral Information
This study employed PLSR, RFR, SVR, and GPR algorithms to construct LNC esti-
mation models based on spectral information (VIs and SFCIs) extracted from MS imagery
of winter wheat canopies obtained by UAV. The validation statistics of the models are
presented in Table 5. According to Table 5, VIs provide better estimation accuracy for LNC
than SFCID, but overall, they perform lower than SFCIT. Combining VIs with SFCID and
SFCIT to construct LNC estimation models yields higher accuracy, with the RFR model
showing the best performance among the four machine learning algorithms, speciﬁcally
with an R2 = 0.738, RMSE = 0.653%, RPD = 1.952.
237


---

Agronomy 2024, 14, 1052
Figure 6. Correlation analysis results between SFCIs and LNC. SFCID (a–f), SFCIT (g–l).
Table 5. Model validation statistics for estimating LNC across multiple growth stages of winter wheat
using spectral information.
Data Type
Number
Metrics
PLSR
RFR
SVR
GPR
VIs
6
R2
0.530
0.699
0.641
0.528
RMSE (%)
0.873
0.706
0.762
0.875
RPD
1.459
1.803
1.670
1.455
SFCID
6
R2
0.446
0.536
0.538
0.461
RMSE (%)
0.962
0.870
0.869
0.938
RPD
1.324
1.463
1.465
1.357
SFCIT
6
R2
0.661
0.694
0.668
0.655
RMSE (%)
0.744
0.704
0.737
0.748
RPD
1.711
1.808
1.727
1.702
VIS SFCID SFCIT
18
R2
0.671
0.738
0.696
0.682
RMSE (%)
0.733
0.653
0.703
0.721
RPD
1.737
1.952
1.813
1.768
Note: VIs represent Vegetation Indices, SFCID are SFCIs composed of two spectral bands, and SFCIT are SFCIs
composed of three spectral bands.
238


---

Agronomy 2024, 14, 1052
3.3. Multiple Growth Stage LNC Estimation Based on Texture Information
3.3.1. Correlation between LNC and Texture Metrics at Multiple Growth Stages
The study extracted Tm from the ﬁve bands of the multispectral (MS) imagery using
the Gray Level Co-occurrence Matrix (GLCM) and analyzed their correlation with LNC
across multiple growth stages of winter wheat, as shown in Figure 7. The correlation
coefﬁcients for the texture metrics across all bands are generally low, with none exceeding
0.5. Among them, the texture metric at the Near-infrared band (NIR.Con) shows the
highest correlation with LNC (r = 0.499). To enhance the precision of Tm in estimating LNC
across multiple growth stages and for comparative analysis with TFCIs (TFCID, TFCIT),
the study selected the six Tm with the highest correlation coefﬁcients for subsequent model
construction. These are NIR.Con, NIR.Dis, NIR.Var, RE.Hom, G.Cor, and RE.Dis, with
correlation coefﬁcients of 0.499, 0.487, 0.478, −0.464, −0.471, and 0.461, respectively.
 
Figure 7. Correlation analysis of Tm with LNC across multiple growth stages.
3.3.2. Correlation between LNC and TFCIs at Multiple Growth Stages
Based on MS imagery, Tm were extracted using the GLCM, and 12 TFCIs were con-
structed using the formulas from Table 4. The optimal TFCIs were selected for subsequent
modeling for each FCI treatment. Figure 8 presents the correlation results between TFCID,
TFCIT, and LNC across multiple growth stages of winter wheat. The numbers on each axis
correspond to the Tm for each band, speciﬁcally B: 1–8, G: 9–16, R: 17–24, RE: 25–32, and
NIR: 33–40, with the order of Tm for each band following the arrangement in Table 3.
From Figure 8, it can be observed that the TFCID with the highest correlation with
LNC across multiple growth stages of winter wheat are TFCID1 (NIR.Cor, RE.Cor), TFCID2
(R.Mea, B.Mea), TFCID3 (RE.Cor, NIR.Cor), TFCID4 (G.Cor, NIR.Dis), TFCID5 (NIR.Cor,
RE.Cor) and TFCID6 (NIR.Cor, RE.Cor), with correlation coefﬁcients of 0.616, −0.634,
−0.623, −0.586, −0.607, and 0.609, respectively. The six TFCIT with the highest correlation
are TFCIT1 (RE.Cor, NIR.Cor, B.Hom), TFCIT2 (RE.Mea, R.Mea, NIR.Mea), TFCIT3 (NIR.Var,
RE.Cor, NIR.Mea), TFCIT4 (B.Dis, RE.Con, G.Var), TFCIT5 (NIR.Mea, R.Mea, RE.Mea),
and TFCIT6 (G.Dis, B.Dis, RE.Con), with correlation coefﬁcients of −0.656, 0.688, 0.685,
239


---

Agronomy 2024, 14, 1052
0.668, −0.662, and 0.627, respectively. The TFCIs constructed in this study show higher
correlations with LNC across multiple growth stages compared to the individual Tm, and
the TFCIT generally have better correlations with LNC than the TFCID (Figures 7 and 8).
Figure 8. Correlation analysis results between TFCIs and LNC. TFCID (a–f), TFCIT (g–l).
3.3.3. Estimating LNC of Winter Wheat across Multiple Growth Stages Based on
Texture Information
This study constructs LNC estimation models across multiple growth stages of winter
wheat using texture information (Tm and TFCI) extracted from MS imagery of wheat
canopies obtained by UAV, employing PLSR, RFR, SVR, and GPR algorithms. Table 6
presents the statistical results of model validation. According to Table 6, compared to
traditional Tm, the TFCIs constructed in this study perform better in estimating LNC of
winter wheat, with the performance ranking as TFCIT > TFCID > Tm. The SVR model with
TFCIT as the input variable achieves the highest accuracy, with R2 = 0.626, RMSE = 0.785%,
and RPD = 1.621. When Tm and TFCIs are combined as input variables for LNC estimation
models, the model performance is signiﬁcantly enhanced, clearly surpassing models using
Tm and TFCIs individually. Furthermore, among the four machine learning algorithms,
the SVR model with texture information as the input variable consistently outperforms the
other three, with the highest accuracy achieved by the SVR model integrating Tm, TFCID,
and TFCIT, with speciﬁc metrics of R2 = 0.688, RMSE = 0.714%, and RPD = 1.783.
240


---

Agronomy 2024, 14, 1052
Table 6. Model validation statistics for estimating LNC across multiple growth stages of winter wheat
using texture information.
Data Type
Number
Metrics
PLSR
RFR
SVR
GPR
Tm
6
R2
0.350
0.319
0.391
0.355
RMSE (%)
1.035
1.054
1.006
1.030
RPD
1.230
1.208
1.266
1.237
TFCID
6
R2
0.556
0.542
0.560
0.556
RMSE (%)
0.854
0.874
0.864
0.852
RPD
1.492
1.457
1.474
1.495
TFCIT
6
R2
0.579
0.622
0.626
0.591
RMSE (%)
0.828
0.783
0.785
0.816
RPD
1.537
1.627
1.621
1.561
Tm TFCID TFCIT
18
R2
0.645
0.659
0.688
0.679
RMSE (%)
0.761
0.744
0.714
0.722
RPD
1.675
1.711
1.783
1.763
Note: Tm represents texture metrics, TFCID are TFCIs composed of two texture metrics, and TFCIT are TFCIs
composed of three texture metrics.
3.4. Combining the UAV-Based Spectral and Texture Information for Estimating LNC across
Multiple Growth Stages of Winter Wheat
Based on four different machine learning algorithms, LNC estimation models were
constructed (Table 7, Figure 9). The results indicate that the optimal model for estimating
LNC using spectral information is RFR, which outperforms the other three algorithms
with higher accuracy: R2 = 0.738, RMSE = 0.653%, RPD = 1.952. The best models for
estimating LNC using texture information and a combination of spectral and texture
information are both SVR, which shows superior performance compared to PLSR, RFR,
and GPR, with speciﬁc metrics of R2 = 0.786, RMSE = 0.589%, RPD = 2.162. From the
perspective of data types, it was found that the capability of estimating LNC based on
spectral information across all four machine learning algorithms is superior to that of
texture information. Moreover, combining spectral information with texture information
maximizes the estimation accuracy of LNC across multiple growth stages compared to
using either type of information alone.
Table 7. Performance evaluation of winter wheat estimation models based on combination of spectral
information and texture information.
Data Type
Number
Metrics
PLSR
RFR
SVR
GPR
Spectral information
(VIs SFCID SFCIT)
18
R2
0.671
0.738
0.696
0.682
RMSE (%)
0.733
0.653
0.703
0.721
RPD
1.737
1.952
1.813
1.768
Texture information
(Tm TFCID TFCIT)
18
R2
0.645
0.659
0.688
0.679
RMSE (%)
0.761
0.744
0.714
0.722
RPD
1.675
1.711
1.783
1.763
Spectral and texture
information
36
R2
0.747
0.783
0.786
0.775
RMSE (%)
0.638
0.596
0.589
0.604
RPD
1.995
2.139
2.162
2.108
This study, based on the optimal estimation model for LNC across multiple growth
stages (SVRval: R2 = 0.786, RMSE = 0.589%, and RPD = 2.162), outlined the feature impor-
tance of the model (Figure 10). The feature importance scale runs from 0 to 100, where
100 represents the most contributing feature, and 0 represents the least contributing feature.
SFCIT1 had the highest feature relevance, while RE.Dis had the least. The top ten most
important features are FCIs. We created a ranking chart of feature type relevance by fur-
ther integrating the signiﬁcance of various features by type and calculating the average
241


---

Agronomy 2024, 14, 1052
(Figure 11). Figure 11 illustrates that developed FCIs are more signiﬁcant than VIs and Tm.
The overall importance of feature types is as follows: SFCIT > TFCIT > SFCID > TFCID >
VIs > Tm, with SFCIT outperforming the rest.
 
Figure 9. Scatter plot of ﬁt for winter wheat LNC estimation model based on spectral and textural
information.
Figure 10. Feature importance of the optimal estimation model for LNC across multiple growth stages.
242


---

Agronomy 2024, 14, 1052
Figure 11. Importance of feature types in the optimal estimation model for LNC across multiple
growth stages.
4. Discussion
4.1. Response of Spectral Information to LNC across Multiple Growth Stages
Spectral information, a type of remote sensing data that reﬂect the growth status
of crops, and crop phenotypic information are closely associated [52]. VIs derived from
band operations moderately correlate with LNC because the spectral bands extracted from
multispectral images responded differently to LNC (Figure 5). In contrast to previous re-
search [14,53], our study’s correlation between NDVI and LNC is not optimal. In addition,
the results indicate that, like NDVI, GCVI, which represents the amount of chlorophyll and
nitrogen in crops, has the lowest correlation with LNC across multiple growth stages. This
may be related to the growth stages of winter wheat used in this study, where canopy het-
erogeneity across multiple growth stages affects the comprehensive performance of NDVI
and GCVI. NDVI and GCVI gradually increased during the Jointing and Booting stages
followed by a sharp decrease during the Early and Late ﬁlling stages. The UAV-obtained
canopy images of winter wheat at the Jointing stage are susceptible to soil background
effects, and the complex spectral mixing effect [8] may affect the NDVI and GCVI informa-
tion. The canopy growth variations during the Booting stage mask the background effects,
enhancing NDVI and GCVI accuracy. Previously, Su et al. [16] also demonstrated that the
spectral accuracy during the Booting stage is superior to other periods. However, NDVI
and GCVI information tends to become saturated in the Early and Late ﬁlling stages due to
the wheat canopy closure [54], decreasing their sensitivity to LNC.
Previous research has shown that speciﬁc feature combination algorithms can pro-
vide spectral information reﬂecting crop growth conditions [55]. This study used feature
combination formulas to construct indices sensitive to LNC across multiple growth stages.
The ﬁndings indicate that, under each SFCID treatment, the spectral indices with the best
correlation with LNC in various growth stages are primarily composed of the R and RE
bands and that, under each SFCIT treatment, the spectral features with the best correlation
are mainly composed of the R, RE, and NIR bands (Figure 6). Thus, information from the R,
RE, and NIR bands has the potential for estimating LNC across multiple growth stages. Ni-
trogen is a constituent of the chlorophyll molecule, a vital pigment in plant photosynthesis,
and variations in the nitrogen content in wheat leaves can affect the amount of chlorophyll
present. Chlorophyll is particularly sensitive to red light, as the pigment predominantly
243


---

Agronomy 2024, 14, 1052
absorbs it [13]. Thus, an increase in LNC may result in a lower reﬂectance in the red spectral
band, reducing the amount of red light reﬂected to the sensor from the plant surface. The
RE band represents a transitory zone in the plant’s spectral reﬂectance, characterized by a
sharp increase. The position of this “red edge” correlates with the chlorophyll content [19].
An increase in LNC usually causes the RE to shift towards longer wavelengths, as more
chlorophyll absorbs light in the red band and extends the decline in reﬂectance to longer
wavelengths. While chlorophyll hardly absorbs any light in the NIR spectrum, variations
in this band signiﬁcantly correlate with the internal structure and biochemical composition
of the plant leaves. The NIR band effectively represents crops’ health status since plant
cellular structure reﬂects a high percentage of the NIR spectrum [55].
In line with Fan et al.’s [56] ﬁndings, our investigation showed that SFCIT outperforms
SFCID in estimating LNC across multiple growth stages, providing a more accurate reﬂec-
tion of wheat LNC information (Figure 6). As wheat biochemical properties change over
time, complex canopy heterogeneity causes variations in spectral responses. Three-band
combinations respond better to these changes than two-band combinations, improving cor-
relation with LNC and the ability to estimate LNC. This also clariﬁes why LNC estimation
models constructed using VIs have better precision than SFCID but worse precision than
SFCIT (Table 5). Another important factor contributing to this diversity is the variations in
feature combination formulas. The study found that using the same band information but
different feature combination formulas has varying effects on mitigating the growth stage
effect. Zheng et al. [55] reported similar results when estimating LNC. The results indicate
that band information and feature combination formulas concurrently inﬂuence the ability
of SFCIs to estimate LNC across multiple growth stages.
Furthermore, with a correlation coefﬁcient of r = 0.780, the study preliminarily de-
termined that SFCIT1 (RE, R, NIR) is the most promising feature combination index for
estimating LNC across multiple growth stages. The formulas in Table 4 indicate that SFCIT1
(RE, R, NIR) is equivalent to an improved NDVI index (called the Modiﬁed Vegetation
Index, MVI), where the numerator changes from (NIR-R) in NDVI to (RE-R), while the
denominator stays the same. The correlation coefﬁcient (r) between SFCIT1 and wheat LNC
across multiple growth stages increased by 268% compared to NDVI.
MVI = (RE −R)/(NIR + R)
(4)
Using the RE band, which is sensitive to leaf chlorophyll [57], rather than the NIR
band, which is strongly reﬂected by leaves [13], capitalizes on the physiological fact that
nitrogen is a key component of chlorophyll and is closely linked to it. Additionally, the
RE band has a lower reﬂectance rate than the NIR band regarding vegetation spectral
characteristics. MVI showed a generally acceptable match and a favorable response to LNC
across wheat growth stages (Figure 12a). The MVI and LNC density curves exhibited a
similar pattern, gradually increasing and peaking when LNC was around 3 and MVI was
around 0.3, before declining. Figure 12b shows a poor match with scattered data points
between the NDVI and LNC across multiple growth stages. Moreover, the NDVI density
curve peaked between 0.8 and 1.0, exhibiting a state of hyper-aggregation in this range.
The canopy heterogeneity during the different growth stages of wheat might be responsible
for this. NDVI may reach saturation during the reproductive growth stage, when the
wheat canopy is closed, with minimal overall variation and diminished spectral sensitivity.
However, the FCIs in this study were developed based on a two-year dataset of wheat
LNC during the Jointing, Booting, Early ﬁlling and Late ﬁlling stages. Future work will
include validating their performance on other crops and agronomic indicators at different
experimental sites and attempting to reﬁne them into remote sensing indices with potential
for spatiotemporal transferability.
244


---

Agronomy 2024, 14, 1052
Figure 12. Scatter plot ﬁt of MVI and NDVI against wheat LNC across multiple growth stages:
(a) MVI-LNC, (b) NDVI-LNC.
In summary, the FCIs developed in this study consider both the vegetative and repro-
ductive growth stages, efﬁciently adapting to variations in LNC throughout wheat growth.
The Jointing, Booting, Early and Late ﬁlling stages of a two-year wheat LNC dataset were
the basis for developing these FCIs. Future work will verify their efﬁcacy on other crops
and agronomic indicators across diverse experimental sites and attempt to enhance them
into remote sensing indices capable of spatiotemporal transferability.
4.2. Contribution of Texture Information to LNC Estimation across Multiple Growth Stages
Texture, which reﬂects the spatial arrangement of crop canopy structure without
relying on brightness, is frequently combined with spectral information to construct crop in-
formation estimation models, improving model performance [58,59]. Our study (Figure 7)
supports the widely accepted notion that a weak correlation exists between Tm and agro-
nomic parameters [58]. Thus, developing reliable models for crop phenotypic estimation
using just Tm is challenging. This study used Tm to construct 12 sensitive TFCIs across four
growth stages of wheat. The ﬁndings indicate that NIR information is superior to other
bands in estimating LNC, as the six Tm with the highest correlation with LNC were primar-
ily found in the NIR band [13]. Guo et al. [60] discovered that Con had the highest accuracy
in extracting maize heading date. Liu et al. [23] demonstrated that Con outperformed
other Tm in estimating rice above-ground biomass (AGB). The study’s optimal TFCID and
TFCIT treatments primarily consisted of Mea, Cor, Con, and Dis. This is consistent with
Liu et al. [61], who identiﬁed Mea, Con, and Dis as essential parameters for estimating win-
ter wheat AGB. Mea and Cor are low-frequency information reﬂectors within the window
that depict internal information about the growth and development of winter wheat. They
show the parts of the plant growing quickly and consistently, documenting the develop-
mental variations in wheat at various growth stages. Con and Dis focus on high-frequency
information, demonstrated by Liu et al. [23] to help estimate crop information, such as the
degree of gray-level ﬂuctuations and the relationship between pixel distances and diagonal.
Sensitive Tm enhanced the response to LNC across multiple growth stages by employing
feature combination formulas, which reﬂected the changes in LNC over these times. In line
with Yang et al.’s [45] ﬁndings, our investigation discovered that all 12 TFCIs correlated
more with LNC than Tm. It could be attributed to the feature combination formulae high-
lighting crop canopy information by minimizing interference from soil background, solar
angle, terrain, and shadows after optimized band information [62,63]. Our study conﬁrms
245


---

Agronomy 2024, 14, 1052
the feasibility of optimizing Tm using feature combination formulas, providing a practical
approach to enhance Tm’s responsiveness to LNC. Sarker et al. [64] also suggested that
texture information processed by formulas could improve the estimation accuracy of forest
biomass. Furthermore, the study indicated that TFCIT had a higher correlation with LNC
than both Tm and TFCID. In contrast to TFCID and Tm, TFCIT provides an extra dimension
of texture information [45], capturing the changes in wheat LNC over time in more detail
and further boosting the responsiveness to LNC.
4.3. The Signiﬁcance of Combining Spectral and Texture Information
We found that the precision of LNC models constructed by combining spectral and
texture information was higher than when using either spectral or texture information alone
(Table 7), which is similar to the ﬁndings of Freitas et al. [25] and Zhang et al. [65] regarding
other physiological and biochemical parameters. Spectral and texture information reﬂect
different aspects of LNC changes, and integrating data from multiple feature types into a
more comprehensive feature set can enhance the performance of predictive models and
increase their interpretability [26]. However, spectral and texture information integration
does not always result in improved model performance. Using ﬁve machine learning algo-
rithms and two ensemble learning algorithms, Shu et al. [66] estimated corn leaf area index,
fresh weight, and dry weight. They discovered that the combined spectral and texture
information decreased the estimation accuracy, with texture information demonstrating
higher estimation capability than spectral information. Liu et al. [23] found that integrating
spectral and texture information for estimating rice AGB did not improve model precision.
Multiple factors inﬂuence this phenomenon. (1) Different experimental settings directly
affect the precision of spectral or texture information acquisition, and incorporating less
precise data into the model may diminish model accuracy [67]. In particular, distinct crop
types and varieties may result in variations in canopy structure [68], which can alter the
correlation between spectral and texture information and crop physiological and biochem-
ical parameters. All of this could have an impact on the accuracy of estimation models.
Different crop planting directions [69] and different UAV data acquisition times [70] can
cause different canopy shadows in remote sensing images, while different crop planting
densities [71] directly affect canopy structure arrangement. Climate conditions [72], sensor
types [66], image resolution [73], crop growth stages [74], and different UAV ﬂight alti-
tudes [75] also affect the precision of spectral and texture information. (2) Machine learning
algorithms, also referred to as “black box” models, differ in the precision of the models
they construct [76]. By changing the model input variables, feature selection, a critical
step in machine learning algorithms, can directly affect the precision of estimation models.
Multiple-feature models are not always stable, and Liu et al. [77] found that the number
of variables in a model does not always equate to its performance. Overlapping features
can cause data redundancy, reducing model performance. Zhou et al. [67] discovered
that combining agronomic practice information (API) with spectral and texture features to
estimate rice yield decreased model precision. The contribution and mutual inﬂuence of
multiple feature characteristics affect the performance of models that incorporate spectral
and texture information. However, this study aimed to explore the potential of feature
combination formulas in estimating LNC across multiple growth stages, and thus, feature
selection was not a priority. The study selected features using the standard Pearson correla-
tion analysis method, focusing primarily on the response capability of spectral and texture
information to LNC while neglecting the mutual inﬂuence of features within the estimation
model. Future work will explore the relationship between feature interactions and model
performance to improve accuracy.
In summary, the signiﬁcance of combining spectral and texture information in this
work lies in the ability to estimate wheat LNC more accurately and reliably. Spectral
information reveals the biochemical and physiological state of crops [19], while texture
information reﬂects the spatial arrangement and structural characteristics of the crop
canopy [23]. Integrating these two data types allows the model to better account for
246


---

Agronomy 2024, 14, 1052
the complex relationships between crop growth, canopy structure, and environmental
factors [78], leading to more precise estimation of crop traits. This integrated approach
leverages the strengths of both spectral and texture analyses, resulting in a more detailed
understanding of crop health and nutritional status [71]. Spectral indices may be affected
by factors such as soil background and crop canopy, and including texture information can
mitigate these effects. On the other hand, texture information can reveal additional insights
about the canopy’s microstructure that spectral information alone may not capture [23].
This integrated method can lead to more effective crop management strategies, optimized
fertilization, and higher crop yields and quality. It also encourages the development of
more powerful remote sensing tools for precision agriculture, enabling farmers to make
informed decisions based on comprehensive and accurate data.
4.4. The Comparability of Various Machine Learning Algorithms in Estimating LNC
Different machine learning algorithms are suited to different environments due to their
inherent limitations. In particular, the PLSR algorithm is sensitive to outliers, affecting the
model’s stability and predictive power [79]. In addition, inappropriate selection of model
parameters (number of components, regularization parameters) might reduce estimation
performance. While the RFR algorithm reduces the risk of overﬁtting based on individual
trees, it can still occur with high-dimensional datasets [79,80]. The SVR algorithm requires
the storage of support vectors, which can be memory-intensive for large datasets. Moreover,
SVR operations require considerable time and computational resources [71]. Selecting an
appropriate kernel function for GPR can be challenging since different kernel functions
may be suitable for various data types. However, there are no universal guidelines for
determining the optimal kernel function. Furthermore, GPR’s performance on large-scale
datasets is relatively average, since its computational complexity rises with the number
of data points [81]. This study used four machine learning algorithms, PLSR, RFR, SVR,
and GPR, to construct LNC estimation models for multiple growth stages of wheat. We
discovered that the optimal algorithm for estimating LNC across multiple wheat growth
stages seems to depend on the data type, which is consistent with the conclusions of
Yu et al. [82] that the effectiveness of RFR and SVR models in estimating wheat N content is
related to the type of imagery. Despite diverse feature input conditions, the RFR algorithm
demonstrated high robustness in LNC estimation models using spectral information,
with high R2, RPD, and low RMSE. The model utilizing VIs + SFCID + SFCIT as input
variables had the highest precision, with R2 = 0.738, RMSE = 0.653%, and RPD = 1.952.
Li et al. [71] conﬁrmed the stability of the RFR algorithm in monitoring the crop nitrogen
nutritional status, using the RFR algorithm combined with spectral information to construct
a nitrogen monitoring model for wheat, with speciﬁc performance indicators of R2 = 0.74,
RMSE = 4.59 mg g−1, and RPD = 1.25. Compared to this, the RFR model in this study
showed a similar R2 but a signiﬁcantly higher RPD, which may be related to the features
included in the model.
The accuracy of LNC estimation may be improved by integrating SFCID and SFCIT,
which can reﬂect crop LNC information [71]. The results of this study indicate that the
RFR algorithm is better suited for estimating LNC using spectral information, owing to
improved model performance and stability. The SVR algorithm outperformed PLSR, RFR,
and GPR in constructing wheat LNC estimation models based on texture information.
Among the four feature input sets of texture information, SVR consistently had the highest
R2, RPD, and the smallest RMSE, (R2 = 0.688, RMSE = 0.714%, and RPD = 1.783). This
precision is lower than that of the SPAD estimation model constructed by Xie et al. [83] using
the SVR algorithm combined with texture features based on the Litchi Fruit Growth Period
but higher than the model built using the combination of the Litchi Fruit Growth Period
and the Autumn Shoot Period. Models based on a single growth period are more robust, as
they do not have to account for the impact of canopy heterogeneity across multiple growth
stages on model estimation, further demonstrating the potential of the TFCIs developed in
this study for LNC estimation. When integrated with texture information, the SVR model
247


---

Agronomy 2024, 14, 1052
constructed in this study outperformed the model that only used Tm as an input variable
alone (Table 6).
Interestingly, with the combined spectral and texture information dataset, the SVR
algorithm performed well in constructing LNC estimation models utilizing texture infor-
mation, presumably because half of the feature information was present. These results are
consistent with the ﬁndings of Zhu et al. [84], who used vegetation indices and texture fea-
tures in conjunction with machine learning algorithms to construct a wheat scab-monitoring
model and found that the SVR algorithm had the highest model accuracy. This could be
because the SVR algorithm, which applies the structural risk minimization principle [85],
performs better at predicting LNC across various growth stages than RFR since it can
manage the non-linear mapping relationship between texture information and LNC.
4.5. Limitations and Future Research Perspectives
The study entailed a two-year ﬁeld trial of winter wheat with three high-yielding
varieties and four nitrogen gradients, using feature combination formulas to construct
SFCIs and TFCIs sensitive to LNC at several growth stages. Integrating these indices with
four machine learning algorithms yielded better LNC estimation across growth stages,
which can be improved further. With the rapid development of sensor technology, the
fusion of multi-source remote sensing data can enhance the accuracy of crop nitrogen
status estimation [71]. Future research will investigate using several sensors (such as
RGB, hyperspectral, and LiDAR) for collaborative observation to improve LNC estimation
performance in winter wheat. The remote sensing platform used in this study is relatively
unique, and the limits of UAV working hours and ﬂight altitude restrict its application
potential on a large regional scale. The consistent development of satellite remote sensing
technology provides a solid foundation for large-scale agricultural surveillance. Future
studies will incorporate satellite remote sensing platforms and determine how to integrate
the advantages of various remote sensing platforms. In addition, our research identiﬁed a
vegetation index, MVI, with the potential to estimate LNC across multiple growth stages.
It would be interesting to test its performance in the future for other agronomic parameters,
such as LAI and AGB. Although this study achieved adequate precision in estimating LNC
across multiple growth stages using two years of trial data, the single trial location limits
its generalizability, and future work will test the model’s transferability across different
trial sites.
The integration of spectral and texture information to enhance LNC estimation accu-
racy in winter wheat across several growth stages still has limitations, primarily due to two
factors. First, soil noise signiﬁcantly impacts the early growth stages of wheat. When UAVs
acquire remote sensing data during the early growth stages, the exposed soil background
increases sensor noise, lowering sensor precision [86]. Second, after wheat heading, UAV
imagery consists predominantly of leaves, spikes, and a small amount of soil, and the
complex spectral mixing reduces spectral sensitivity [16]. Therefore, future research will
focus on using various sensor signal-processing algorithms or removing soil background
pixels to minimize the impact of soil background. We would also employ mixed spectral
decomposition techniques to eliminate the effects of spectral mixing in the later growth
stages, thereby enhancing model accuracy.
5. Conclusions
This study used multispectral remote sensing data to constructed feature combination
indices (FCIs) sensitive to LNC across multiple growth stages based on multispectral
remote sensing data and compared the performance of spectral and texture information
in building LNC estimation models using four machine learning algorithms: PLSR, RFR,
SVR, and GPR. It also examined the potential of estimating LNC by combining spectral
and texture information. The results indicate that the combination of Red, Red edge, and
Near-infrared bands has a high potential for estimating LNC across multiple growth stages,
effectively capturing wheat’s developmental changes over time. Texture metrics such as
248


---

Agronomy 2024, 14, 1052
Mea, Cor, Con, and Dis are highly sensitive to wheat LNC while showing modest resilience
to canopy heterogeneity across various growth stages. The SFCIs and TFCIs constructed
using feature combination formulas signiﬁcantly improved the response to LNC across
growth stages. With a correlation coefﬁcient increase of 268%, a preliminary ﬁnding of
a vegetation index, MVI, demonstrated signiﬁcant improvement over NDVI, correcting
the over-saturation concerns of NDVI in time-series analysis and displaying outstanding
potential for LNC estimation. In addition, spectral information performed better than
textural information in estimating LNC across multiple growth stages. Integrating spectral
and texture information increased LNC estimation performance across growth stages,
with the SVR algorithm achieving the highest precision (R2 = 0.786, RMSE = 0.589%, and
RPD = 2.162). Our study has made it possible to precisely monitor LNC over multiple crop
growth stages, providing scientiﬁc guidance for more accurate ﬁeld nitrogen fertilization
management and reﬁned crop nutrition management.
Author Contributions: Conceptualization, X.S. and X.L.; Methodology, X.S., J.L. (Jun Li), W.W.
(Weiqiang Wang) and Y.S.; Software, X.S., H.Y. and Y.Z.; Validation, Y.Z.; Formal analysis, Y.N. and
W.W. (Wenhui Wang); Investigation, Q.M.; Resources, X.S.; Data curation, Y.N., H.Y., J.L. (Jun Li),
W.W. (Weiqiang Wang) and Y.S.; Writing—original draft, X.S.; Writing—review & editing, X.S., Y.Z.,
Q.M., J.L. (Jikai Liu), W.W. (Wenhui Wang) and X.L.; Visualization, Y.Z.; Supervision, Q.M., J.L.
(Jikai Liu) and X.L.; Project administration, J.L. (Jikai Liu) and X.L.; Funding acquisition, J.L. (Jikai
Liu), W.W. (Wenhui Wang) and X.L. All authors have read and agreed to the published version of
the manuscript.
Funding: This research was funded by Scientiﬁc research projects in higher education institutions
of Anhui Province (no. 2023AH051855; 2022AH051623); Anhui Province Crop Intelligent Planting
and Processing Technology Engineering Research Center Open Research Project (no. ZHKF03);
Natural Science Foundation of Hebei Province (no. C2023408010); Scientiﬁc research projects in
higher education institutions of Hebei Province (no. QN2024158).
Data Availability Statement: The data presented in this study are available on request from the
corresponding author due to the need for follow-up studies.
Conﬂicts of Interest: The authors declare no conﬂicts of interest.
References
1.
Edae, E.A.; Byrne, P.F.; Haley, S.D.; Lopes, M.S.; Reynolds, M.P. Genome-wide association mapping of yield and yield components
of spring wheat under contrasting moisture regimes. Theor. Appl. Genet. 2014, 127, 791–807. [CrossRef] [PubMed]
2.
Ma, F.; Xu, Y.; Wang, R.; Tong, Y.; Zhang, A.; Liu, D.; An, D. Identiﬁcation of major QTLs for yield-related traits with improved
genetic map in wheat. Front. Plant Sci. 2023, 14, 1138696. [CrossRef] [PubMed]
3.
Hansen, P.M.; Schjoerring, J.K. Reﬂectance measurement of canopy biomass and nitrogen status in wheat crops using normalized
difference vegetation indices and partial least squares regression. Remote Sens. Environ. 2003, 86, 542–553. [CrossRef]
4.
Lu, N.; Wu, Y.; Zheng, H.; Yao, X.; Zhu, Y.; Cao, W.; Cheng, T. An assessment of multi-view spectral information from UAV-based
color-infrared images for improved estimation of nitrogen nutrition status in winter wheat. Precis. Agric. 2022, 23, 1653–1674.
[CrossRef]
5.
Tan, C.; Guo, W.; Wang, J. Predicting grain protein content of winter wheat based on landsat TM images and leaf nitrogen Content.
In Proceedings of the 2011 International Conference on Remote Sensing, Environment and Transportation Engineering, Nanjing,
China, 24–26 June 2011; IEEE: Piscataway, NJ, USA, 2011; pp. 5165–5168. [CrossRef]
6.
Ma, X.; Chen, P.; Jin, X. Predicting wheat leaf nitrogen content by combining deep multitask learning and a mechanistic model
using UAV hyperspectral images. Remote Sens. 2022, 14, 6334. [CrossRef]
7.
Zhu, Y.; Liu, J.; Tao, X.; Su, X.; Li, W.; Zha, H.; Wu, W.; Li, X. A Three-Dimensional Conceptual Model for Estimating the
Above-Ground Biomass of Winter Wheat Using Digital and Multispectral Unmanned Aerial Vehicle Images at Various Growth
Stages. Remote Sens. 2023, 15, 3332. [CrossRef]
8.
Wang, W.; Zheng, H.; Wu, Y.; Yao, X.; Zhu, Y.; Cao, W.; Cheng, T. An assessment of background removal approaches for improved
estimation of rice leaf nitrogen concentration with unmanned aerial vehicle multispectral imagery at various observation times.
Field Crop. Res. 2022, 283, 108543. [CrossRef]
9.
Mutanga, O.; Adam, E.; Adjorlolo, C.; Abdel-Rahman, E.M. Evaluating the robustness of models developed from ﬁeld spectral
data in predicting African grass foliar nitrogen concentration using WorldView-2 image as an independent test dataset. Int. J.
Appl. Earth Obs. Geoinf. 2015, 34, 178–187. [CrossRef]
249


---

Agronomy 2024, 14, 1052
10.
Song, D.; Gao, D.; Sun, H.; Qiao, L.; Zhao, R.; Tang, W.; Li, M. Chlorophyll content estimation based on cascade spectral
optimizations of interval and wavelength characteristics. Comput. Electron. Agric. 2021, 189, 106413. [CrossRef]
11.
Eitel, J.; Long, D.S.; Gessler, P.E.; Smith, A. Using in-situ measurements to evaluate the new RapidEye™satellite series for
prediction of wheat nitrogen status. Int. J. Remote Sens. 2007, 28, 4183–4190. [CrossRef]
12.
Huang, S.; Miao, Y.; Yuan, F.; Gnyp, M.L.; Yao, Y.; Cao, Q.; Wang, H.; Lenz-Wiedemann, V.I.; Bareth, G. Potential of RapidEye and
WorldView-2 satellite data for improving rice nitrogen status monitoring at different growth stages. Remote Sens. 2017, 9, 227.
[CrossRef]
13.
Gao, D.; Qiao, L.; An, L.; Zhao, R.; Sun, H.; Li, M.; Tang, W.; Wang, N. Estimation of spectral responses and chlorophyll based on
growth stage effects explored by machine learning methods. Crop J. 2022, 10, 1292–1302. [CrossRef]
14.
Xu, S.; Xu, X.; Zhu, Q.; Meng, Y.; Yang, G.; Feng, H.; Yang, M.; Zhu, Q.; Xue, H.; Wang, B. Monitoring leaf nitrogen content in rice
based on information fusion of multi-sensor imagery from UAV. Precis. Agric. 2023, 1–23. [CrossRef]
15.
Walter, J.; Edwards, J.; McDonald, G.; Kuchel, H. Photogrammetry for the estimation of wheat biomass and harvest index. Field
Crop. Res. 2018, 216, 165–174. [CrossRef]
16.
Su, X.; Wang, J.; Ding, L.; Lu, J.; Zhang, J.; Yao, X.; Cheng, T.; Zhu, Y.; Cao, W.; Tian, Y. Grain yield prediction using multi-temporal
UAV-based multispectral vegetation indices and endmember abundance in rice. Field Crop. Res. 2023, 299, 108992. [CrossRef]
17.
Yin, C.; Lv, X.; Zhang, L.; Ma, L.; Wang, H.; Zhang, L.; Zhang, Z. Hyperspectral UAV images at different altitudes for monitoring
the leaf nitrogen content in cotton crops. Remote Sens. 2022, 14, 2576. [CrossRef]
18.
Ten Harkel, J.; Bartholomeus, H.; Kooistra, L. Biomass and crop height estimation of different crops using UAV-based LiDAR.
Remote Sens. 2019, 12, 17. [CrossRef]
19.
Yao, X.; Zhu, Y.; Tian, Y.; Feng, W.; Cao, W. Exploring hyperspectral bands and estimation indices for leaf nitrogen accumulation
in wheat. Int. J. Appl. Earth Obs. Geoinf. 2010, 12, 89–100. [CrossRef]
20.
Yang, H.; Hu, Y.; Zheng, Z.; Qiao, Y.; Zhang, K.; Guo, T.; Chen, J. Estimation of Potato Chlorophyll Content from UAV Multispectral
Images with Stacking Ensemble Algorithm. Agronomy 2022, 12, 2318. [CrossRef]
21.
Fan, Y.; Feng, H.; Yue, J.; Jin, X.; Liu, Y.; Chen, R.; Bian, M.; Ma, Y.; Song, X.; Yang, G. Using an optimized texture index to monitor
the nitrogen content of potato plants over multiple growth stages. Comput. Electron. Agric. 2023, 212, 108147. [CrossRef]
22.
Jay, S.; Gorretta, N.; Morel, J.; Maupas, F.; Bendoula, R.; Rabatel, G.; Dutartre, D.; Comar, A.; Baret, F. Estimating leaf chlorophyll
content in sugar beet canopies using millimeter-to centimeter-scale reﬂectance imagery. Remote Sens. Environ. 2017, 198, 173–186.
[CrossRef]
23.
Liu, J.; Zhu, Y.; Song, L.; Su, X.; Li, J.; Zheng, J.; Zhu, X.; Ren, L.; Wang, W.; Li, X. Optimizing window size and directional
parameters of GLCM texture features for estimating rice AGB based on UAVs multispectral imagery. Front. Plant Sci. 2023,
14, 1284235. [CrossRef]
24.
Fu, Y.; Yang, G.; Song, X.; Li, Z.; Xu, X.; Feng, H.; Zhao, C. Improved estimation of winter wheat aboveground biomass using
multiscale textures extracted from UAV-based digital images and hyperspectral feature analysis. Remote Sens. 2021, 13, 581.
[CrossRef]
25.
Freitas, R.G.; Pereira, F.R.; Dos Reis, A.A.; Magalhães, P.S.; Figueiredo, G.K.; Do Amaral, L.R. Estimating pasture aboveground
biomass under an integrated crop-livestock system based on spectral and texture measures derived from UAV images. Comput.
Electron. Agric. 2022, 198, 107122. [CrossRef]
26.
Li, Z.; Zhou, X.; Cheng, Q.; Fei, S.; Chen, Z. A Machine-Learning Model Based on the Fusion of Spectral and Textural Features
from UAV Multi-Sensors to Analyse the Total Nitrogen Content in Winter Wheat. Remote Sens. 2023, 15, 2152. [CrossRef]
27.
Rouse, J.W.; Haas, R.H.; Schell, J.A.; Deering, D.W. Monitoring vegetation systems in the Great Plains with ERTS. Nasa Spec. Publ.
1974, 351, 309.
28.
Birth, G.S.; McVey, G.R. Measuring the color of growing turf with a reﬂectance spectrophotometer 1. Agron. J. 1968, 60, 640–643.
[CrossRef]
29.
Inoue, Y.; Sakaiya, E.; Zhu, Y.; Takahashi, W. Diagnostic mapping of canopy nitrogen content in rice based on hyperspectral
measurements. Remote Sens. Environ. 2012, 126, 210–221. [CrossRef]
30.
Yuan, W.; Meng, Y.; Li, Y.; Ji, Z.; Kong, Q.; Gao, R.; Su, Z. Research on rice leaf area index estimation based on fusion of texture
and spectral information. Comput. Electron. Agric. 2023, 211, 108016. [CrossRef]
31.
Di Gennaro, S.F.; Toscano, P.; Gatti, M.; Poni, S.; Berton, A.; Matese, A. Spectral comparison of UAV-Based hyper and multispectral
cameras for precision viticulture. Remote Sens. 2022, 14, 449. [CrossRef]
32.
Kumar, S.; Gautam, G.; Saha, S.K. Hyperspectral remote sensing data derived spectral indices in characterizing salt-affected soils:
A case study of Indo-Gangetic plains of India. Environ. Earth Sci. 2015, 73, 3299–3308. [CrossRef]
33.
Peñuelas, J.; Gamon, J.A.; Fredeen, A.L.; Merino, J.; Field, C.B. Reﬂectance indices associated with physiological changes in
nitrogen-and water-limited sunﬂower leaves. Remote Sens. Environ. 1994, 48, 135–146. [CrossRef]
34.
Gitelson, A.A.; Viña, A.; Arkebauer, T.J.; Rundquist, D.C.; Keydan, G.; Leavitt, B. Remote estimation of leaf area index and green
leaf biomass in maize canopies. Geophys. Res. Lett. 2003, 30. [CrossRef]
35.
Zhou, L.; He, H.; Sun, X.; Zhang, L.; Yu, G.; Ren, X.; Wang, J.; Zhao, F. Modeling winter wheat phenology and carbon dioxide
ﬂuxes at the ecosystem scale based on digital photography and eddy covariance data. Ecol. Inform. 2013, 18, 69–78. [CrossRef]
36.
Broge, N.H.; Leblanc, E. Comparing prediction power and stability of broadband and hyperspectral vegetation indices for
estimation of green leaf area index and canopy chlorophyll density. Remote Sens. Environ. 2001, 76, 156–172. [CrossRef]
250


---

Agronomy 2024, 14, 1052
37.
Blackburn, G.A. Spectral indices for estimating photosynthetic pigment concentrations: A test using senescent tree leaves. Int. J.
Remote Sens. 1998, 19, 657–675. [CrossRef]
38.
Hunt, E.R.; Cavigelli, M.; Daughtry, C.S.; Mcmurtrey, J.E.; Walthall, C.L. Evaluation of digital photography from model aircraft
for remote sensing of crop biomass and nitrogen status. Precis. Agric. 2005, 6, 359–378. [CrossRef]
39.
Dash, J.; Curran, P.J.; Tallis, M.J.; Llewellyn, G.M.; Taylor, G.; Snoeij, P. Validating the MERIS Terrestrial Chlorophyll Index (MTCI)
with ground chlorophyll content data at MERIS spatial resolution. Int. J. Remote Sens. 2010, 31, 5513–5532. [CrossRef]
40.
Hassan, M.A.; Yang, M.; Rasheed, A.; Jin, X.; Xia, X.; Xiao, Y.; He, Z. Time-series multispectral indices from unmanned aerial
vehicle imagery reveal senescence rate in bread wheat. Remote Sens. 2018, 10, 809. [CrossRef]
41.
Zhou, M.; Zheng, H.; He, C.; Liu, P.; Awan, G.M.; Wang, X.; Cheng, T.; Zhu, Y.; Cao, W.; Yao, X. Wheat phenology detection with
the methodology of classiﬁcation based on the time-series UAV images. Field Crop. Res. 2023, 292, 108798. [CrossRef]
42.
Richardson, A.J.; Everitt, J.H. Using spectral vegetation indices to estimate rangeland productivity. Geocarto Int. 1992, 7, 63–69.
[CrossRef]
43.
Chen, J.M. Evaluation of vegetation indices and a modiﬁed simple ratio for boreal applications. Can. J. Remote Sens. 1996, 22,
229–242. [CrossRef]
44.
Huete, A.R. A soil-adjusted vegetation index (SAVI). Remote Sens. Environ. 1988, 25, 295–309. [CrossRef]
45.
Yang, N.; Zhang, Z.; Zhang, J.; Guo, Y.; Yang, X.; Yu, G.; Bai, X.; Chen, J.; Chen, Y.; Shi, L. Improving estimation of maize leaf area
index by combining of UAV-based multispectral and thermal infrared data: The potential of new texture index. Comput. Electron.
Agric. 2023, 214, 108294. [CrossRef]
46.
Tian, Y.C.; Yao, X.; Yang, J.; Cao, W.X.; Hannaway, D.B.; Zhu, Y. Assessing newly developed and published vegetation indices for
estimating rice leaf nitrogen concentration with ground-and space-based hyperspectral reﬂectance. Field Crop. Res. 2011, 120,
299–310. [CrossRef]
47.
Chappelle, E.W.; Kim, M.S.; McMurtrey III, J.E. Ratio analysis of reﬂectance spectra (RARS): An algorithm for the remote
estimation of the concentrations of chlorophyll a, chlorophyll b, and carotenoids in soybean leaves. Remote Sens. Environ. 1992, 39,
239–247. [CrossRef]
48.
Herrmann, I.; Pimstein, A.; Karnieli, A.; Cohen, Y.; Alchanatis, V.; Bonﬁl, D.J. LAI assessment of wheat and potato crops by
VENμS and Sentinel-2 bands. Remote Sens. Environ. 2011, 115, 2141–2151. [CrossRef]
49.
Yu, N.; Li, L.; Schmitz, N.; Tian, L.F.; Greenberg, J.A.; Diers, B.W. Development of methods to improve soybean yield estimation
and predict plant maturity with an unmanned aerial vehicle based platform. Remote Sens. Environ. 2016, 187, 91–101. [CrossRef]
50.
Wu, Z.; Luo, J.; Rao, K.; Lin, H.; Song, X. Estimation of wheat kernel moisture content based on hyperspectral reﬂectance and
satellite multispectral imagery. Int. J. Appl. Earth Obs. Geoinf. 2024, 126, 103597. [CrossRef]
51.
Sun, A.Y.; Wang, D.; Xu, X. Monthly streamﬂow forecasting using Gaussian process regression. J. Hydrol. 2014, 511, 72–81.
[CrossRef]
52.
Duan, B.; Liu, Y.; Gong, Y.; Peng, Y.; Wu, X.; Zhu, R.; Fang, S. Remote estimation of rice LAI based on Fourier spectrum texture
from UAV image. Plant Methods 2019, 15, 1–12. [CrossRef]
53.
Chen, X.; Li, F.; Shi, B.; Chang, Q. Estimation of Winter Wheat Plant Nitrogen Concentration from UAV Hyperspectral Remote
Sensing Combined with Machine Learning Methods. Remote Sens. 2023, 15, 2831. [CrossRef]
54.
Carlson, T.N.; Ripley, D.A. On the relation between NDVI, fractional vegetation cover, and leaf area index. Remote Sens. Environ.
1997, 62, 241–252. [CrossRef]
55.
Zheng, H.; Li, W.; Jiang, J.; Liu, Y.; Cheng, T.; Tian, Y.; Zhu, Y.; Cao, W.; Zhang, Y.; Yao, X. A comparative assessment of different
modeling algorithms for estimating leaf nitrogen content in winter wheat using multispectral images from an unmanned aerial
vehicle. Remote Sens. 2018, 10, 2026. [CrossRef]
56.
Fan, Y.; Feng, H.; Yue, J.; Liu, Y.; Jin, X.; Xu, X.; Song, X.; Ma, Y.; Yang, G. Comparison of Different Dimensional Spectral Indices
for Estimating Nitrogen Content of Potato Plants over Multiple Growth Periods. Remote Sens. 2023, 15, 602. [CrossRef]
57.
Jiang, J.; Johansen, K.; Stanschewski, C.S.; Wellman, G.; Mousa, M.A.; Fiene, G.M.; Asiry, K.A.; Tester, M.; McCabe, M.F.
Phenotyping a diversity panel of quinoa using UAV-retrieved leaf area index, SPAD-based chlorophyll and a random forest
approach. Precis. Agric. 2022, 23, 961–983. [CrossRef]
58.
Zhang, J.; Qiu, X.; Wu, Y.; Zhu, Y.; Cao, Q.; Liu, X.; Cao, W. Combining texture, color, and vegetation indices from ﬁxed-wing UAS
imagery to estimate wheat growth parameters using multivariate regression methods. Comput. Electron. Agric. 2021, 185, 106138.
[CrossRef]
59.
Liu, Y.; Feng, H.; Yue, J.; Fan, Y.; Bian, M.; Ma, Y.; Jin, X.; Song, X.; Yang, G. Estimating potato above-ground biomass by using
integrated unmanned aerial system-based optical, structural, and textural canopy measurements. Comput. Electron. Agric. 2023,
213, 108229. [CrossRef]
60.
Guo, Y.; Fu, Y.H.; Chen, S.; Bryant, C.R.; Li, X.; Senthilnath, J.; Sun, H.; Wang, S.; Wu, Z.; de Beurs, K. Integrating spectral and
textural information for identifying the tasseling date of summer maize using UAV based RGB images. Int. J. Appl. Earth Obs.
Geoinf. 2021, 102, 102435. [CrossRef]
61.
Liu, Y.; Liu, S.; Li, J.; Guo, X.; Wang, S.; Lu, J. Estimating biomass of winter oilseed rape using vegetation indices and texture
metrics derived from UAV multispectral images. Comput. Electron. Agric. 2019, 166, 105026. [CrossRef]
62.
Tucker, C.J. Red and photographic infrared linear combinations for monitoring vegetation. Remote Sens. Environ. 1979, 8, 127–150.
[CrossRef]
251


---

Agronomy 2024, 14, 1052
63.
Huete, A.R.; Jackson, R.D.; Post, D.F. Spectral response of a plant canopy with different soil backgrounds. Remote Sens. Environ.
1985, 17, 37–53. [CrossRef]
64.
Sarker, L.R.; Nichol, J.E. Improved forest biomass estimates using ALOS AVNIR-2 texture indices. Remote Sens. Environ. 2011, 115,
968–977. [CrossRef]
65.
Zhang, X.; Zhang, K.; Sun, Y.; Zhao, Y.; Zhuang, H.; Ban, W.; Chen, Y.; Fu, E.; Chen, S.; Liu, J. Combining spectral and texture
features of UAS-based multispectral images for maize leaf area index estimation. Remote Sens. 2022, 14, 331. [CrossRef]
66.
Shu, M.; Fei, S.; Zhang, B.; Yang, X.; Guo, Y.; Li, B.; Ma, Y. Application of UAV multisensor data and ensemble approach for
high-throughput estimation of maize phenotyping traits. Plant Phenomics 2022. [CrossRef]
67.
Zhou, L.; Meng, R.; Yu, X.; Liao, Y.; Huang, Z.; Lü, Z.; Xu, B.; Yang, G.; Peng, S.; Xu, L. Improved Yield Prediction of Ratoon Rice
Using Unmanned Aerial Vehicle-Based Multi-Temporal Feature Method. Rice Sci. 2023, 30, 247–256. [CrossRef]
68.
Guan, S.; Fukami, K.; Matsunaka, H.; Okami, M.; Tanaka, R.; Nakano, H.; Sakai, T.; Nakano, K.; Ohdan, H.; Takahashi, K.
Assessing correlation of high-resolution NDVI with fertilizer application level and yield of rice and wheat crops using small
UAVs. Remote Sens. 2019, 11, 112. [CrossRef]
69.
Meggio, F.; Zarco-Tejada, P.J.; Miller, J.R.; Martín, P.; González, M.R.; Berjón, A. Row orientation and viewing geometry effects on
row-structured vine crops for chlorophyll content estimation. Can. J. Remote Sens. 2008, 34, 220–234. [CrossRef]
70.
Li, D.; Chen, J.M.; Zhang, X.; Yan, Y.; Zhu, J.; Zheng, H.; Zhou, K.; Yao, X.; Tian, Y.; Zhu, Y. Improved estimation of leaf chlorophyll
content of row crops from canopy reﬂectance spectra through minimizing canopy structural effects and optimizing off-noon
observation time. Remote Sens. Environ. 2020, 248, 111985. [CrossRef]
71.
Li, R.; Wang, D.; Zhu, B.; Liu, T.; Sun, C.; Zhang, Z. Estimation of nitrogen content in wheat using indices derived from RGB and
thermal infrared imaging. Field Crop. Res. 2022, 289, 108735. [CrossRef]
72.
Duan, B.; Fang, S.; Gong, Y.; Peng, Y.; Wu, X.; Zhu, R. Remote estimation of grain yield based on UAV data in different rice
cultivars under contrasting climatic zone. Field Crop. Res. 2021, 267, 108148. [CrossRef]
73.
Liu, Y.; Feng, H.; Yue, J.; Jin, X.; Li, Z.; Yang, G. Estimation of potato above-ground biomass based on unmanned aerial vehicle
red-green-blue images with different texture features and crop height. Front. Plant Sci. 2022, 13, 938216. [CrossRef] [PubMed]
74.
Wu, Q.; Zhang, Y.; Zhao, Z.; Xie, M.; Hou, D. Estimation of Relative Chlorophyll Content in Spring Wheat Based on Multi-Temporal
UAV Remote Sensing. Agronomy 2023, 13, 211. [CrossRef]
75.
Yin, Q.; Zhang, Y.; Li, W.; Wang, J.; Wang, W.; Ahmad, I.; Zhou, G.; Huo, Z. Estimation of Winter Wheat SPAD Values Based on
UAV Multispectral Remote Sensing. Remote Sens. 2023, 15, 3595. [CrossRef]
76.
Xiong, J.; Lin, C.; Cao, Z.; Hu, M.; Xue, K.; Chen, X.; Ma, R. Development of remote sensing algorithm for total phosphorus
concentration in eutrophic lakes: Conventional or machine learning? Water Res. 2022, 215, 118213. [CrossRef] [PubMed]
77.
Liu, J.; Zhu, Y.; Tao, X.; Chen, X.; Li, X. Rapid prediction of winter wheat yield and nitrogen use efﬁciency using consumer-grade
unmanned aerial vehicles multispectral imagery. Front. Plant Sci. 2022, 13, 1032170. [CrossRef] [PubMed]
78.
Xu, T.; Wang, F.; Shi, Z.; Xie, L.; Yao, X. Dynamic estimation of rice aboveground biomass based on spectral and spatial information
extracted from hyperspectral remote sensing images at different combinations of growth stages. ISPRS-J. Photogramm. Remote
Sens. 2023, 202, 169–183. [CrossRef]
79.
Metz, M.; Abdelghafour, F.; Roger, J.; Lesnoff, M. A novel robust PLS regression method inspired from boosting principles:
RoBoost-PLSR. Anal. Chim. Acta. 2021, 1179, 338823. [CrossRef] [PubMed]
80.
Li, Z.; Chen, Z.; Cheng, Q.; Duan, F.; Sui, R.; Huang, X.; Xu, H. UAV-based hyperspectral and ensemble machine learning for
predicting yield in winter wheat. Agronomy 2022, 12, 202. [CrossRef]
81.
Pan, Y.; Zeng, X.; Xu, H.; Sun, Y.; Wang, D.; Wu, J. Evaluation of Gaussian process regression kernel functions for improving
groundwater prediction. J. Hydrol. 2021, 603, 126960. [CrossRef]
82.
Yu, J.; Wang, J.; Leblon, B.; Song, Y. Nitrogen estimation for wheat using UAV-based and satellite multispectral imagery,
topographic metrics, leaf area index, plant height, soil moisture, and machine learning methods. Nitrogen 2021, 3, 1–25. [CrossRef]
83.
Xie, J.; Wang, J.; Chen, Y.; Gao, P.; Yin, H.; Chen, S.; Sun, D.; Wang, W.; Mo, H.; Shen, J. Estimating the SPAD of Litchi in the
Growth Period and Autumn Shoot Period Based on UAV Multi-Spectrum. Remote Sens. 2023, 15, 5767. [CrossRef]
84.
Zhu, W.; Feng, Z.; Dai, S.; Zhang, P.; Wei, X. Using UAV multispectral remote sensing with appropriate spatial resolution and
machine learning to monitor wheat scab. Agriculture 2022, 12, 1785. [CrossRef]
85.
Camps-Valls, G.; Bruzzone, L.; Rojo-Álvarez, J.L.; Melgani, F. Robust support vector regression for biophysical variable estimation
from remotely sensed images. IEEE Geosci. Remote Sens. Lett. 2006, 3, 339–343. [CrossRef]
86.
Xu, X.; Fan, L.; Li, Z.; Meng, Y.; Feng, H.; Yang, H.; Xu, B. Estimating leaf nitrogen content in corn based on information fusion of
multiple-sensor imagery from UAV. Remote Sens. 2021, 13, 340. [CrossRef]
Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
252


---

Citation: Liu, X.; Li, Z.; Xiang, Y.;
Tang, Z.; Huang, X.; Shi, H.; Sun, T.;
Yang, W.; Cui, S.; Chen, G.; et al.
Estimation of Winter Wheat
Chlorophyll Content Based on
Wavelet Transform and the Optimal
Spectral Index. Agronomy 2024, 14,
1309. https://doi.org/10.3390/
agronomy14061309
Academic Editor: Anatoly Gitelson
Received: 28 May 2024
Revised: 12 June 2024
Accepted: 15 June 2024
Published: 17 June 2024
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
Estimation of Winter Wheat Chlorophyll Content Based on
Wavelet Transform and the Optimal Spectral Index
Xiaochi Liu 1,2, Zhijun Li 1,2,*, Youzhen Xiang 1,2,*, Zijun Tang 1,2, Xiangyang Huang 1,2, Hongzhao Shi 1,2,
Tao Sun 1,2, Wanli Yang 1,2, Shihao Cui 1,2, Guofu Chen 1,2 and Fucang Zhang 1,2
1
Key Laboratory of Agricultural Soil and Water Engineering in Arid and Semiarid Areas of Ministry of
Education, Northwest A&F University, Yangling, Xianyang 712100, China; 2023055903@nwafu.edu.cn (X.L.);
tangzijun@nwsuaf.edu.cn (Z.T.); 2023055900@nwsuaf.edu.cn (X.H.); shihongzhao7@nwsuaf.edu.cn (H.S.);
2021050986@nwsuaf.edu.cn (T.S.); 2022012387@nwsuaf.edu.cn (W.Y.); 2022012353@nwsuaf.edu.cn (S.C.);
2022012367@nwsuaf.edu.cn (G.C.); zhangfc@nwsuaf.edu.cn (F.Z.)
2
Institute of Water–Saving Agriculture in Arid Areas of China, Northwest A&F University, Yangling,
Xianyang 712100, China
*
Correspondence: lizhij@nwsuaf.edu.cn (Z.L.); youzhenxiang@nwsuaf.edu.cn (Y.X.)
Abstract: Hyperspectral remote sensing technology plays a vital role in advancing modern precision
agriculture due to its non-destructive and efﬁcient nature. To achieve accurate monitoring of winter
wheat chlorophyll content, this study utilized 68 sets of chlorophyll content data and hyperspec-
tral measurements collected during the jointing stage of winter wheat over two consecutive years
(2019–2020), under various fertilization types and nitrogen application levels. Continuous wavelet
transform was applied to transform the original reﬂectance, ranging from 21 to 210, and the correlation
matrix method was utilized to identify the spectral index at each scale, with the highest correlation
to winter wheat chlorophyll content as the optimal spectral index combination input. Subsequently,
winter wheat chlorophyll content prediction models were developed using three machine learning
methods: random forest (RF), support vector machine (SVM), and a genetic algorithm-optimized
backpropagation neural network (GA-BP). The results indicate that the spectral data processed
through continuous wavelet transform at seven scales, from 21 to 27, show the highest correlation
with winter wheat chlorophyll content at a scale of 26, with a correlation coefﬁcient of 0.738, compared
with the correlation of 0.611 of the original reﬂectance, and the accuracy is improved by 20.7%. The
average highest correlation value between the spectral index at scale 26 and winter wheat chlorophyll
content is 0.752. As the scale of wavelet transform increases, the correlation between the spectral
index and winter wheat chlorophyll content and the accuracy of the predictive model show a trend of
ﬁrst increasing and then decreasing. The optimal input variables for predicting winter wheat chloro-
phyll content and the best machine learning method are the spectral data at a scale of 26 processing
combined with the GA-BP model. The optimal predictive model has a validation set coefﬁcient of
determination (R2) of 0.859, root mean square error (RMSE) of 1.366, and mean relative error (MRE)
of 2.920%. The results show that the prediction model can provide a technical basis for improving the
hyperspectral inversion accuracy of winter wheat chlorophyll and modern precision agriculture.
Keywords: winter wheat; chlorophyll content; hyperspectral; wavelet transform; optimal spectral index
1. Introduction
As an important food crop in China, the planting area and yield of winter wheat play
a central role China [1]. However, the planting technology of winter wheat in some areas is
relatively lagging behind, and this lack of modern planting management technology and
equipment affects the yield and quality [2]. Therefore, it is of great strategic signiﬁcance to
strengthen the quality of domestic wheat planting and increase the yield to ensure national
food security [3].
Agronomy 2024, 14, 1309. https://doi.org/10.3390/agronomy14061309
https://www.mdpi.com/journal/agronomy
253
