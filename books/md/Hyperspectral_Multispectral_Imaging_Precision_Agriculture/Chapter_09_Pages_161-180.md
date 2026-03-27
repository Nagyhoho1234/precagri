# Pages 161-180

*Source: Hyperspectral & Multispectral Imaging for PA, pages 161-180*

Agronomy 2023, 13, 2888
MRE = ∑n
i=1|x −y|
ny
(20)
where x denotes the predicted value, x denotes the mean of the predicted value, y denotes
the measured value, y denotes the mean of the measured value, and n denotes the number
of samples.
3. Results and Discussion
3.1. Correlation Analysis of Different Vegetation Indices with Combined Growth Indicators and
Single Growth Indicators
The Pearson signiﬁcance test was chosen to correlate the composite growth monitoring
indicators CGMICV, CGMICR, and the individual growth indicators that make up the
composite growth monitoring indicators with the eight vegetation indices in turn. The
correlations are shown in Table 2.
Table 2. The correlation of vegetation indices with growth indicators.
Vegetation Indices
LAI
SPAD
VH
CGMICV
CGMICR
GRVI
0.630 **
0.540 *
0.701 **
0.552 *
0.656 **
GOSAVI
0.652 **
0.567 **
0.704 **
0.575 **
0.674 **
VIopt
0.648 **
0.564 **
0.707 **
0.573 **
0.673 **
NDVI
0.776 **
0.590 *
0.735 **
0.605 **
0.704 **
GDVI
0.608 **
0.536 *
0.654 **
0.528 *
0.626 **
RVI
0.589 **
0.517 *
0.663 **
0.514 *
0.616 **
GNDVI
0.687 **
0.589 **
0.798 **
0.612 **
0.714 **
CCCI
0.630 **
0.601 **
0.743 **
0.616 **
0.710 **
Note: ** indicates a signiﬁcant correlation at the 0.01 level; * indicates a signiﬁcant correlation at the 0.05 level.
All the growth indicators showed a positive correlation with each vegetation index.
Comparing and analyzing the single growth indicators, the correlation between the growth
indicator VH and the vegetation index was the strongest. All of them were signiﬁcantly
correlated at the 0.01 level, and the correlation coefﬁcients r were all greater than 0.6. The
correlation between the SPAD indicator and the eight vegetation indices was generally low,
and the correlation with the vegetation index CCCI was the highest, reaching 0.601.
In constructing the comprehensive growth monitoring indicators, the correlation
between the comprehensive growth monitoring indicators CGMICV and CGMICR and the
vegetation index was generally lower than that of the VH indicators due to the simultaneous
consideration of the three single growth indicators and the assignment of weights to each of
them, with the lower correlation between the SPAD indicators and the vegetation index. For
the composite growth monitoring indicator CGMICV, the vegetation indices GOSAVI, VIopt,
NDVI, GNDVI, CCCI, and CGMICV were signiﬁcantly correlated at the 0.01 level, whereas
GRVI, GDVI, RVI, and CGMICV were signiﬁcantly correlated at the 0.05 level, and the
correlation coefﬁcients r were all greater than 0.5. For the comprehensive growth monitoring
indicator CGMICR, the correlation coefﬁcients between the eight selected vegetation indices
and CGMICR were all greater than 0.6, which is a strong correlation, and all of them were
signiﬁcantly correlated at the 0.01 level.
3.2. Construction and Testing of the CGMI Model for Comprehensive Growth
Monitoring Indicators
3.2.1. Construction and Testing of the CGMICV Monitoring Model
The PLSR and SSA-KELM algorithms combined with eight vegetation indices were
used for model construction and prediction analysis of the comprehensive growth mon-
itoring indicators CGMICV and CGMICR. The effect of the prediction model of CGMICV
built based on PLSR and SSA-KELM is shown in Table 3, and the linear ﬁtting comparison
between its predicted and measured values is shown in Figure 4.
154


---

Agronomy 2023, 13, 2888
Table 3. Comparison of results from CGMICV prediction models based on PLSR and SSA-KELM.
Algorithm Model
Training
Validate
R2
RMSE
R2
RMSE
PLSR
0.820
0.043
0.816
0.048
SSA-KELM
0.865
0.040
0.871
0.045
 
(a) 
(b) 
Figure 4. Relationship between predicted and measured values of the CGMICV models based on PLSR
and SSA-KELM: (a) PLSR-CGMICV predictive model; (b) SSA-KELM-CGMICV predictive model.
For the PLSR model, the R2 of the training set was 0.820, the RMSE was 0.043, the
validation set decreased by 0.004, the RMSE increased by 0.005 from the prediction set R2,
and the prediction effect decreased slightly. For the SSA-KELM model, the training set has
an R2 of 0.865 and an RMSE of 0.040, and the validation set has an increase of 0.006 and
an increase of 0.005 in the RMSE over the prediction set, with a small increase in accuracy
but an increased in prediction error. Overall, the SSA-KELM model increased the R2 of
the training set by 0.045 and decreased the RMSE by 0.003 compared to the PLSR model,
while the validation set increased the R2 by 0.055 and decreased the RMSE by 0.003. The
prediction of both the training set and validation set of the SSA-KELM model is better than
that of the PLSR model.
3.2.2. Construction and Testing of the CGMICR Monitoring Model
The prediction results of the CGMICR prediction model based on PLSR and SSA-KELM
are shown in Table 4, and the linear ﬁt comparison of its predicted and measured values is
shown in Figure 5.
Table 4. Comparison of results from CGMICR prediction models based on PLSR and SSA-KELM.
Algorithm Model
Training
Validate
R2
RMSE
R2
RMSE
PLSR
0.839
0.084
0.840
0.084
SSA-KELM
0.885
0.056
0.889
0.058
155


---

Agronomy 2023, 13, 2888
 
(a) 
(b) 
Figure 5. Relationship between predicted and measured values of the CGMICR models based on PLSR
and SSA-KELM: (a) PLSR-CGMICR predictive model; (b) SSA-KELM-CGMICR predictive model.
For the PLSR model, the RMSE was 0.084 for both the training and validation sets,
and the validation set had an increase of 0.001 in R2 over the training set, with essentially
the same prediction effect. For the SSA-KELM model, the R2 of the training set was 0.885,
the RMSE was 0.056, and the validation set had an increase of 0.004 in R2 and an increase
of 0.002 in RMSE compared to the training set, with a decreased in the ﬁtting effect but
a smaller overall difference. In summary, the model built by SSA-KELM increased R2
by 0.046 and decreased RMSE by 0.028 for the training set and increased R2 by 0.049 and
decreased RMSE by 0.026 for the validation set compared to the PLSR model. The prediction
effect of both training and validation sets of the SSA-KELM model is better than the
PLSR model.
Comparing and analyzing the comprehensive growth monitoring indicators CGMICV
and CGMICR, the prediction effect of the CGMICR model is better than that of the CGMICV
model because of the CRITIC weighting method, compared with the coefﬁcient of variation
method, not only takes into account the ﬂuctuation of each evaluation index, but also
involves the conﬂict between different indexes, and it can more realistically reﬂect the
crop’s growth situation.
3.3. Stability Analysis of the Comprehensive Growth Monitoring Indicator Model
When constructing a nonlinear model, the presence of multicollinearity among inde-
pendent variables can signiﬁcantly undermine the reliability of model testing and yield
unstable analytical outcomes. To assess the stability of the CGMI monitoring model, train-
ing and validation sets mirroring the modeling proportions were meticulously chosen.
Subsequently, the CGMICV and CGMICR regression models, constructed using PLSR and
SSA-KELM methodologies, respectively, underwent rigorous testing in 100 random runs.
The average mean relative error (MRE) across the 100 prediction results were calculated.
The results are shown in Figure 6.
The ﬂuctuation range of the average relative errors of the CGMICV models constructed
by different algorithms varies less, and the ﬂuctuation range of the average relative error
of the PLSR-CGMICV model is from 8.2% to 24.0%, with a median of 17.4% and a mean of
17.3%. The ﬂuctuation range of the average relative error of the SSA-KELM-CGMICV model
is from 6.5% to 22.1%, with a median of 12.7% and a mean of 12.9%. The overall average
relative error is smaller than PLSR-CGMICV, which indicates that the SSA-KELM-CGMICV
model is more stable.
156


---

Agronomy 2023, 13, 2888
 
(a) 
(b) 
Figure 6. Predictive effects of CGMI models constructed based on PLSR and SSA-KELM: (a) predic-
tion effects of CGMICV models; (b) prediction effects of CGMICR models.
The PLSR-CGMICR model’s average relative error ﬂuctuates from 6.8% to 20.0%, with
a median of 12.8% and a mean of 13.0%. The SSA-KELM-CGMICR model’s average relative
error ﬂuctuates from 2.7% to 11.9%, which is reduced compared to that of PLSR-CGMICR,
with a median of 7.2% and a mean of 7.1%, which likewise indicates the greater stability of
modeling using SSA-KELM.
3.4. Discussions
3.4.1. Comparative Analysis of the Predictive Effects of Different Growth Indicators
To verify the effect of the prediction model for the comprehensive growth monitoring
indicators, the prediction model was constructed using PLSR and SSA-KELM methods
for leaf area index (LAI), relative chlorophyll content (SPAD), and plant height (VH)
sequentially, and the results of the model prediction are shown in Table 5.
Table 5. Comparison of all growth indicator prediction models based on PLSR and SSA-KELM.
Growth Indicator
PLSR
SSA-KELM
LAI
0.821
0.906
SPAD
0.723
0.837
VH
0.834
0.902
CGMICV
0.820
0.865
CGMICR
0.839
0.885
For all growth indicators, the R2 of the SSA-KELM model is greater than that of the
PLSR model. Among all the models constructed using a single growth indicator, the
SSA-KELM-LAI model had the best prediction effect, with an R2 of 0.906, which is 8.5%
higher than that of PLSR-LAI. The R2 of the SSA-KELM-VH model is 0.902, which is 6.8%
higher than that predicted by PLSR-VH. The accuracy of the SSA-KELM-SPAD model is
low, and the R2 is 0837, which is 10.5% higher than that predicted by PLSR-VH. Among
all the models constructed using the comprehensive growth monitoring indicators, the
CGMICR monitoring model was better than the CGMICV monitoring model, with SSA-
KELM-CGMICR achieving the best monitoring effect (R2 = 0.885). The reason is that when
constructing the comprehensive growth monitoring indicators, the CRITIC weighting
method, compared with the coefﬁcient of variation method, not only takes into account
the inﬂuence of the volatility of the evaluation indicators on the weights but also involves
the conﬂicting nature between different indicators. Therefore, the weights of LAI and
157


---

Agronomy 2023, 13, 2888
VH are appropriately reduced, and the weight of SPAD is increased, which improved
the prediction effect of the constructed CGMICR model compared with that of CGMICV.
However, the sensitivity of SPAD to multispectral information is relatively weak in this
stage, and increasing the weights of SPAD also weakened the monitoring ability of CGMICR.
3.4.2. Stability Analysis of Predictive Models for Different Growth Indicators
The PLSR and SSA-KELM methods were used to test the regression model of a single
growth indicator for 100 random runs in sequence, and the average relative error (MRE)
of the 100 prediction results was counted and analyzed in comparison with the stability
of the CGMI monitoring model. Since the modeling effect of all indicators using the
PLSR algorithm is lower than the modeling effect of the SSA-KELM algorithm, only the
stability of SSA-KELM algorithm modeling is discussed this time. The stability results of
the predictive models constructed based on SSA-KELM for all the growth indicators are
shown in Table 6.
Table 6.
Stability comparison of all growth indicator prediction models constructed based
on SSA-KELM.
Growth Indicator
Error Fluctuation Range
Median Error
Mean Value of Error
CGMICV
6.5~22.1%
12.7%
12.9%
CGMICR
2.7~11.9%
7.2%
7.1%
LAI
9.7~42.5%
22%
23.4%
SPAD
1.3~5.9%
3.9%
3.8%
VH
4.8~22.2%
14.8%
14.6%
Compared with the monitoring models of single growth indicators constituting CGMI,
the stability of the CGMICV and CGMICR models is smaller than that of the SPAD model,
mainly because the error ﬂuctuation range of the LAI indicator is large, which leads to the
larger error ﬂuctuation range of CGMICV and CGMICR. The stability of the CGMICV and
CGMICR models was greater than that of the LAI and VH models because a single growth
indicator has limitations and can only simply reﬂect a certain physiological information
of the crop, which is essentially a ‘point’ of data and cannot uniformly reﬂect the overall
characteristics of the crop. Zhai LT et al. [41] inverted the nitrogen content, chlorophyll
content, and water content of winter wheat based on the PLSR model, the R2 of single index
inversion was 0.72, 0.31, 0.61, respectively, and the R2 of comprehensive index inversion
was 0.75. The results showed that the inversion effect of the comprehensive index model
was better than that of a single index, and the results of this study were similar to the present
study. In summary, compared with the single growth indicator, the comprehensive growth
monitoring indicator has a better prediction effect. Compared with the comprehensive
growth monitoring indicator CGMICV and CGMICR, the error ﬂuctuation range, median
error and mean value of the error of the CGMICR model are smaller than those of the
CGMICV model, which indicates that the comprehensive growth monitoring indicator
CGMICR has better stability.
However, this experiment only discussed the growth of maize at the jointing stage,
which is a more vigorous stage of maize growth and development, and also the stage of
low crop cover, which will have a certain impact on the results of the experiment. As the
growth cycle progresses, further research and analysis are needed to monitor the growth
of maize plants during different growth stages, such as the staminate stage, silking stage,
and grouting stage after the jointing stage, to achieve more accurate monitoring of maize
plant growth.
4. Conclusions
In the study, modeling prediction analysis of comprehensive summer maize growth
was conducted based on UAV multispectral image data, and the main conclusions are
as follows:
158


---

Agronomy 2023, 13, 2888
(1)
The comprehensive growth monitoring indicators CGMICV and CGMICR constructed
using the coefﬁcient of variation method and the CRITIC weighting method were both
positively correlated with the vegetation index. The correlation coefﬁcients between
CGMICR and the vegetation index were both greater than the correlation coefﬁcients
between CGMICV and CGMICR.
(2)
A comprehensive growth monitoring indicator model based on SSA-KELM was
established. For CGMICV, the model R2 was 0.871, and the RMSE was 0.045; for
CGMICR, the model R2 was 0.889, and the RMSE was 0.058, which shows that the
model built by SSA-KELM-CGMICR is more stable and more effective.
(3)
Based on the CGMICV and CGMICR monitoring models built by PLSR, the monitoring
effect of the PLSR-CGMICV model is lower than that of the PLSR-CGMICR model, and
both of them are lower than that of the model constructed by SSA-KELM. In summary,
the model constructed based on SSA-KELM has a better monitoring effect.
Author Contributions: Conceptualization, H.M., J.J. and H.C.; Methodology, H.M., X.L., H.C. and
N.L.; Software, X.L. and H.C.; Validation, H.M., X.L. and H.C.; Formal analysis, H.M., X.L. and H.C.;
Investigation, H.M. and X.L.; Resources, H.M., X.L. and N.L.; Data curation, H.M. and X.L.; Writing—
Original Draft Preparation, H.M.; Writing—Review and Editing, H.M., X.L. and H.C.; Visualization,
H.M.; Supervision, Y.S. and C.Y.; Project Administration, J.J., H.C. and Y.S.; Funding Acquisition, J.J.
and H.C. All authors have read and agreed to the published version of the manuscript.
Funding: Major Science and Technology Project of Henan Province (No. 221100110800), Longmen
Laboratory Major Projects (No. 231100220200); Postgraduate Education Reform Project of Henan
Province (No. 2021SJGLX138Y). The present research was supported by the 2020 Training Plan for
Young Backbone Teachers in Colleges and Universities of Henan Province (No. 2020GGJS075);
Henan Provincial University Science and Technology Innovation Talent Support Program (No.
23HASTIT020); Henan Provincial Science and Technology Research Project (No. 222102110067).
Data Availability Statement: The data that support the ﬁndings of this study are available on request
from the corresponding author.
Conﬂicts of Interest: Author Nana Li was employed by the company Caterpillar Mechanical Com-
ponents. The remaining authors declare that the research was conducted in the absence of any
commercial or ﬁnancial relationships that could be construed as a potential conﬂict of interest.
References
1.
Yu, Y.; Jiang, Z.H.; Wang, G.J.; Kattel, G.R.; Chuai, X.W.; Shang, Y.; Zou, Y.F.; Miao, L.J. Disintegrating the impact of climate
change on maize yield from human management practices in China. Agric. For. Meteorol. 2022, 327, 109235. [CrossRef]
2.
Sapkota, S.; Paudyal, D.R. Growth Monitoring and Yield Estimation of Maize Plant Using Unmanned Aerial Vehicle (UAV) in a
Hilly Region. Sensors 2023, 23, 5432. [CrossRef] [PubMed]
3.
Wang, X.Y.; Yang, H.; Li, X.X.; Zheng, Y.J.; Yan, H.J.; Li, N. Corn growth monitoring based on visible spectrum remote sensing by
unmanned aerial vehicle (UAV). Spectrosc. Spectr. Anal. 2021, 41, 265–270.
4.
Wu, B.F.; Zhang, F.; Liu, C.L.; Zhang, L.; Luo, Z.M. An integrated method for crop condition monitoring. J. Remote Sens. 2004, 8,
498–514.
5.
Li, Z.N. Study on indicators for remote sensing monitoring of winter wheat growth. Chin. Acad. Agric. Sci. 2010, 33, 74–82.
6.
Meng, J.H. Study on Indicators for Remote Sensing Monitoring of Crop Growth. Ph.D. Thesis, Graduate School of the Chinese
Academy of Sciences (Institute of Remote Sensing Applications), Beijing, China, 2006; pp. 1–12.
7.
Zhao, J.; Pan, F.J.; Xiao, X.; Hu, L.B.; Wang, X.L.; Yan, Y.; Zhang, S.L.; Tian, B.Q.; Yu, H.L.; Lan, Y.B. Summer Maize Growth
Estimation Based on Near-Surface Multi-Source Data. Agronomy 2023, 13, 532. [CrossRef]
8.
He, J.; Wang, L.G.; Guo, Y.; Zhang, Y.; Yang, X.Z.; Liu, T.; Zhang, H.L. Estimation of maize LAI based on multi-spectral remote
sensing by unmanned aerial vehicle (UAV). J. Big Data Agric. 2021, 3, 20–28.
9.
Ma, J.W.; Wang, L.J.; Chen, P.F. Comparing Different Methods for Wheat LAI Inversion Based on Hyperspectral Data. Agriculture
2022, 12, 1353. [CrossRef]
10.
Hang, Y.H.; Su, H.; Yu, Z.Y.; Liu, H.J.; Guan, H.X.; Kong, F.C. Estimation of Rice Leaf Area Index Combining Spectral and Textural
Characteristics and Coverage of Unmanned Aerial Vehicles. J. Agric. Eng. 2021, 37, 64–71.
11.
Tao, H.; Feng, H.; Xu, L.; Miao, M.; Long, H.; Yue, J.; Li, Z.; Yang, G.; Yang, X.; Fan, L. Estimation of crop growth parameters using
UAV-based hyperspectral remote sensing data. Sensors 2020, 20, 1296. [CrossRef]
12.
Trawczynski, C. Assessment of the nutrition of potato plants with nitrogen according to the NNI test and SPAD indicator. J. Elem.
2019, 24, 687–700. [CrossRef]
159


---

Agronomy 2023, 13, 2888
13.
Qiao, L.; Tang, W.J.; Gao, D.H.; Zhao, R.M.; An, L.L.; Li, M.Z.; Sun, H.; Song, D. UAV-based chlorophyll content estimation by
evaluating vegetation index responses under different crop coverages. Comput. Electron. Agric. 2022, 196, 106775. [CrossRef]
14.
Guo, Y.H.; Chen, S.Z.; Li, X.X.; Cunha, M.; Jayavelu, S.; Cammarano, D.; Fu, Y.S. Machine Learning-Based Approaches for
Predicting SPAD Values of Maize Using Multi-Spectral Images. Remote Sens. 2022, 14, 1337. [CrossRef]
15.
Gil-Docampo, M.L.; Arza-García, M.; Ortiz-Sanz, J.; Martínez-Rodríguez, S.; Marcos-Robles, J.L.; Sánchez-Sastre, L.F. Above-
ground biomass estimation of arable crops using UAV-based SfM photogrammetry. Geocarto International. 2020, 35, 687–699.
[CrossRef]
16.
Belton, D.; Helmholz, P.; Long, J.; Zerihun, A. Crop Height Monitoring Using a Consumer-Grade Camera and UAV Technology.
PFG-J. Photogramm. Remote Sens. Geoinf. Sci. 2019, 87, 249–262. [CrossRef]
17.
Bendig, J.; Yu, K.; Aasen, H.; Bolten, A.; Bennertz, S.; Broscheit, J.; Gnyp, M.L.; Bareth, G. Combining UAV-based plant height
from crop surface models, visible, and near-infrared vegetation indices for biomass monitoring in barley. Int. J. Appl. Earth Obs.
Geoinf. 2015, 39, 79–87. [CrossRef]
18.
Xu, Y.F. Parameter Inversion and Integrated Growth Monitoring of Winter Wheat Based on Multi-Spectral Remote Sensing by
Unmanned Aerial Vehicle (UAV). Master’s Thesis, Anhui University of Science and Technology, Huainan, China, 2022; pp. 39–52.
19.
Pei, H.J.; Feng, H.K.; Li, C.C.; Jin, X.L.; Li, Z.H.; Yang, G.J. Unmanned aerial remote sensing monitoring of winter wheat growth
based on comprehensive indicators. J. Agric. Eng. 2017, 33, 74–82.
20.
Ji, J.T.; Li, N.N.; Cui, H.W.; Li, Y.C.; Zhao, X.B.; Zhang, H.L.; Ma, H. Study on Monitoring SPAD Values for Multispatial Spatial
Vertical Scales of Summer Maize Based on UAV Multispectral Remote Sensing. Agriculture 2023, 13, 1004. [CrossRef]
21.
Brewer, K.; Clulow, A.; Sibanda, M.; Gokool, S.; Naiken, V.; Mabhaudhi, T. Predicting the Chlorophyll Content of Maize over
Phenotyping as a Proxy for Crop Health in Smallholder Farming Systems. Remote Sens. 2022, 14, 518. [CrossRef]
22.
Zhang, S.M.; Zhao, G.X.; Lang, K.; Su, B.W.; Chen, X.N.; Xi, X.; Zhang, H.B. Integrated Satellite, Unmanned Aerial Vehicle (UAV)
and Ground Inversion of the SPAD of Winter Wheat in the Reviving Stage. Sensors 2019, 19, 1485. [CrossRef]
23.
Zhang, X.; Tao, S.Y.; Zhang, M. Inversion of leaf area index of spring maize from FY-3B satellite based on LSTM algorithm. J. Jilin
Univ. 2022, 52, 2071–2080.
24.
Zhang, L.J.; Zhang, X. Weighted clustering method based on improved CRITIC method. Stat. Decis.-Mak. 2015, 22, 65–68.
25.
Zhou, Q.; Wang, J.J.; Huo, Z.Y.; Liu, C.; Wang, W.; Ding, L. UAV multispectral remote sensing estimation of SPAD values in wheat
canopy at different growth stages. Spectrosc. Spectr. Anal. 2023, 43, 1912–1920.
26.
Huang, W.; Guan, Q.; Luo, J.; Zhang, J.; Zhao, J.; Liang, D.; Huang, L.; Zhang, D. New optimized spectral indices for identifying
and monitoring winter wheat diseases. IEEE J. Sel. Top. Appl. Earth Obs. Remote Sens. 2014, 7, 2516–2524. [CrossRef]
27.
Hirooka, Y.; Homma, K.; Shiraiwa, T. Parameterization of the vertical distribution of leaf area index (LAI) in rice (Oryza sativa L.)
using a plant canopy analyzer. Sci. Rep. 2018, 8, 6387. [CrossRef]
28.
Marin, D.B.; Ferraz, G.A.E.S.; Guimarães, P.H.S.; Schwerz, F.; Santana, L.S.; Barbosa, B.D.S.; Barata, R.A.P.; Faria, R.D.; Dias, J.E.L.;
Conti, L.; et al. Remotely Piloted Aircraft and Random Forest in the Evaluation of the Spatial Variability of Foliar Nitrogen in
Coffee Crop. Remote Sens. 2021, 13, 1471. [CrossRef]
29.
Zhou, X.F.; Zhang, J.C.; Chen, D.M.; Huang, Y.B.; Kong, W.P.; Yuan, L.; Ye, H.C.; Huang, W.J. Assessment of leaf chlorophyll
content models for winter wheat using Landsat-8 multispectral remote sensing data. Remote Sens. 2020, 12, 2574. [CrossRef]
30.
Jiang, J.; Johansen, K.; Stanschewski, C.S.; Wellman, G.; Mousa, M.A.A.; Fiene, G.M.; Asiry, K.A.; Tester, M.; McCabe, M.F.
Phenotyping a diversity panel of quinoa using UAV-retrieved leaf area index, SPAD-based chlorophyll and a random forest
approach. Precis. Agric. 2022, 23, 961–983. [CrossRef]
31.
Motohka, T.; Nasahara, K.N.; Oguma, H.; Tsuchida, S. Applicability of Green-Red Vegetation Index for Remote Sensing of
Vegetation Phenology. Remote Sens. 2010, 2, 2369–2387. [CrossRef]
32.
Deng, L.; Mao, Z.H.; Li, X.J.; Hu, Z.W.; Duan, F.Z.; Yan, Y.N. UAV-based multispectral remote sensing for precision agriculture: A
comparison between different cameras. ISPRS J. Photogramm. Remote Sens. 2018, 146, 124–136. [CrossRef]
33.
Zhang, L.; Zhang, H.; Niu, Y.; Han, W. Mapping maize water stress based on UAV multispectral remote sensing. Remote Sens.
2019, 11, 605. [CrossRef]
34.
Shu, M.Y.; Fei, S.P.; Zhang, B.Y.; Yang, X.H.; Guo, Y.; Li, B.G.; Ma, Y.T. Application of UAV Multisensor Data and Ensemble
Approach for High-Throughput Estimation of Maize Phenotyping Traits. Plant Phenomics 2022, 2022, 11. [CrossRef]
35.
Zhao, L.; Zhao, X.; Li, Y.; Shi, Y.; Zhou, H.; Li, X.; Wang, X.; Xing, X. Applicability of hybrid bionic optimization models with
kernel-based extreme learning machine algorithm for predicting daily reference evapotranspiration: A case study in arid and
semiarid regions, China. Environ. Sci. Pollut. Res. Int. 2022, 30, 22396–22412. [CrossRef] [PubMed]
36.
Tao, Z.F.; Ge, L.L.; Chen, H.Y. A class of non-negative variable weight combination prediction methods based on sliding window.
Control. Decis.-Mak. 2020, 35, 1446–1452.
37.
Wu, Q.; Sun, H.; Li, M.Z.; Song, Y.Y.; Zhang, Y.E. Research on accurate segmentation and chlorophyll diagnosis method for
multispectral images of maize crops. Spectrosc. Spectr. Anal. 2015, 35, 178–183.
38.
Xie, P.; Wang, Z.H.; Xiao, B.; Cao, H.-l.; Huang, Y.; Su, W.-l. Hyperspectral quantitative inversion of soil selenium content based
on sCARS-PSO-SVM. Spectrosc. Spectr. Anal. 2023, 43, 3599–3606.
39.
Fu, H.Y.; Wang, W.; Lu, J.N.; Yue, Y.K.; Cui, G.X.; Yu, W. Estimation of ramie physicochemical property based on UAV multispectral
remote sensing and machine learning. Trans. Chin. Soc. Agric. Mach. 2023, 54, 194–200.
160


---

Agronomy 2023, 13, 2888
40.
Liu, T.; Zhang, H.; Wang, Z.Y.; He, C.; Zhang, Q.G.; Jiao, Y.Z. Estimation of leaf area index and chlorophyll content in wheat using
unmanned aerial vehicle multispectral estimation. J. Agric. Eng. 2021, 37, 65–72.
41.
Zhai, L.T.; Wei, F.Y.; Feng, H.K.; Li, C.C.; Yang, G.J. Winter wheat growth monitoring based on integrated indicators. Jiangsu Agric.
Sci. 2020, 48, 244–249.
Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
161


---

Citation: Li, W.; Xiang, Y.; Liu, X.;
Tang, Z.; Wang, X.; Huang, X.; Shi, H.;
Chen, M.; Duan, Y.; Ma, L.; et al.
Estimation of Soil Moisture Content
Based on Fractional Differential and
Optimal Spectral Index. Agronomy
2024, 14, 184. https://doi.org/
10.3390/agronomy14010184
Academic Editor: Peng Fu
Received: 14 December 2023
Revised: 31 December 2023
Accepted: 11 January 2024
Published: 15 January 2024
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
Estimation of Soil Moisture Content Based on Fractional
Differential and Optimal Spectral Index
Wangyang Li, Youzhen Xiang *, Xiaochi Liu, Zijun Tang, Xin Wang, Xiangyang Huang, Hongzhao Shi,
Mingjie Chen, Yujie Duan, Liaoyuan Ma, Shiyun Wang, Yifang Zhao, Zhijun Li and Fucang Zhang
The Key Laboratory of Agricultural Soil and Water Engineering in Arid Areas, Ministry of China,
Northwest A&F University, Xianyang 712100, China; lwy1222@nwafu.edu.cn (W.L.);
2023055903@nwsuaf.edu.cn (X.L.); tangzijun@nwsuaf.edu.cn (Z.T.); wx123@nwsuaf.edu.cn (X.W.);
2023055900@nwsuaf.edu.cn (X.H.); shihongzhao7@nwafu.edu.cn (H.S.); 2023012631@nwafu.edu.cn (M.C.);
2023012614@nwafu.edu.cn (Y.D.); 2023012608@nwafu.edu.cn (L.M.); wsydyxhs2023@nwafu.edu.cn (S.W.);
2023012616zyf@nwafu.edu.cn (Y.Z.); lizhij@nwsuaf.edu.cn (Z.L.); zhangfc@nwsuaf.edu.cn (F.Z.)
* Correspondence: youzhenxiang@nwsuaf.edu.cn
Abstract: Applying hyperspectral remote sensing technology to the prediction of soil moisture
content (SMC) during the growth stage of soybean emerges as an effective approach, imperative for
advancing the development of modern precision agriculture. This investigation focuses on SMC
during the ﬂowering stage under varying nitrogen application levels and ﬁlm mulching treatments.
The soybean canopy’s original hyperspectral data, acquired at the ﬂowering stage, underwent 0–2-
order differential transformation (with a step size of 0.5). Five spectral indices exhibiting the highest
correlation with SMC were identiﬁed as optimal inputs. Three machine learning methods, namely
support vector machine (SVM), random forest (RF), and back propagation neural network (BPNN),
were employed to formulate the SMC prediction model. The results indicate the following: (1) The
correlation between the optimal spectral index of each order, obtained after fractional differential
transformation, and SMC signiﬁcantly improved compared to the original hyperspectral reﬂectance
data. The average correlation coefﬁcient between each spectral index and SMC under the 1.5-order
treatment was 0.380% higher than that of the original spectral index, with mNDI showing the highest
correlation coefﬁcient at 0.766. (2) In instances of utilizing the same modeling method with different
input variables, the SMC prediction model’s accuracy follows the order: 1.5 order > 2.0 order > 1.0
order > 0.5 order > original order. Conversely, with consistent input variables and a change in the
modeling method, the accuracy order becomes RF > SVM > BPNN. When comprehensively assessing
model evaluation indicators, the 1.5-order differential method and RF method emerge as the preferred
order differential method and model construction method, respectively. The R2 for the optimal SMC
estimation model in the modeling set and validation set were 0.912 and 0.792, RMSEs were 0.005
and 0.004, and MREs were 2.390% and 2.380%, respectively. This study lays the groundwork for
future applications of hyperspectral remote sensing technology in developing soil moisture content
estimation models for various crop growth stages and sparks discussions on enhancing the accuracy
of these different soil moisture content estimation models.
Keywords: soybean; hyperspectrum; fractional order differentiation; optimal spectral index; soil
moisture content
1. Introduction
Soybean is one of the most essential oil products in the world agricultural trade [1].
China, a signiﬁcant soybean producer, has consistently ranked fourth globally in total
output in recent years [2]. In the past, China was one of the major consumers of soybean;
China used to purchase around 62% of the soybean that was traded internationally, and
only 14.3% of its soybean consumption was self-sufﬁcient. The self-sufﬁciency rate of
soybean is less than 15%, which strains the global food supply [3]. The production and
Agronomy 2024, 14, 184. https://doi.org/10.3390/agronomy14010184
https://www.mdpi.com/journal/agronomy
162


---

Agronomy 2024, 14, 184
quality of soybeans hold a crucial strategic role in constructing a modern product with
distinct Chinese characteristics. Soybean output and quality directly impact China’s food
security level [4]. The developmental condition of soybeans during the ﬂowering stage
signiﬁcantly affects their subsequent reproductive growth and ultimate yield formation. A
soil moisture content (SMC) that is too high or too low will directly affect the ﬂowering
quality of soybean, thus affecting the yield and quality of soybean [5,6]. A scientiﬁc and
efﬁcient acquisition of SMC is signiﬁcant for growth status evaluation and yield prediction
of soybean at the ﬂowering stage [7].
SMC plays a crucial role in the creation, alteration, and utilization of surface water
resources [8]. SMC stands as a crucial indicator for assessing crop soil drought conditions,
while also serving as a pivotal determinant of crop yield and overall crop quality [9]. Moni-
toring soil moisture holds substantial signiﬁcance in advancing water-efﬁcient irrigation
practices and optimizing water resource utilization [5]. Many conventional drying methods
of determining SMC persist, as the drying method is characterized by its high precision and
accuracy [10]. Notably, it has been formally adopted as both a national and international
standard. Nevertheless, in situ methodologies for measuring SMC face difﬁculties in consis-
tently attaining continuous observations and require considerable time and labor [11]. Zai
Songmei’s research has revealed the feasibility of using a spectrophotometer to determine
soil moisture content, providing evidence for the rapid assessment of soil moisture content
through soil spectral characteristics [12]. Cao Qi’s study found that the radar ground
wave method can accurately invert soil volumetric water content, but inversion accuracy is
inﬂuenced by land use types [13]. Gamma-ray transmission methods have been precisely
employed in the study of agricultural soil properties [14]. A study by Medhat discovered
that the gamma-ray transmission method, utilizing a portable cadmium telluride detector,
offers practical, cost-effective, nondestructive, and rapid analytical advantages in mea-
suring soil density and volumetric water content. However, it places high demands on
instrument accuracy [15,16].
Researchers have utilized remote sensing data to explore the intricate relationship
between soil spectral properties and moisture levels [17]. However, the direct evaluation
of soil moisture through remote sensing technology necessitates extensive ﬁeld sampling
periods. Hence, the trend towards indirect SMC detection, established by relating crop
reﬂectance to soil moisture, is on the rise. The direct link between reﬂectance and vegetation
water content forms the cornerstone of SMC monitoring techniques [18]. Numerous
studies have underscored the reﬂectance–water content relationship across various crops,
wheat included [19–22]. Additionally, Gouvea et al. [23] probed the impact of soil water
stress on physiological traits like photosynthesis, stomatal conductance, transpiration, and
CO2 levels in soybean plants. Thus, the utilization of remote sensing technology and its
correlation with crop canopy reﬂectance provides a viable avenue for SMC monitoring.
While numerous studies have investigated the derivation of crop water status via
spectral measurements, the direct assessment of SMC through crop reﬂectance remains
relatively rare. Sobrino et al. [24] estimated soil moisture content across diverse crops
and growth stages using both airborne hyperspectral scanners (AHSs) and satellite im-
agery. Panigrahi and Das employed ground-based hyperspectral measurements to simulate
soil water potential in paddy ﬁelds during multiple growth stages [25]. However, the
effectiveness of soil moisture prediction models utilizing canopy spectral data can be im-
peded by factors such as canopy structure, leaf area, angles, positions, shadows, and soil
backgrounds [26,27]. These complexities hinder the establishment of a robust quantita-
tive relationship between soil moisture and canopy reﬂectance, consequently limiting the
generalizability of developed models when applied to novel agricultural regions [28].
Certain researchers have leveraged the integer differential transformation method to
preprocess raw hyperspectral reﬂectance data, thus attenuating background noise to some
degree and bolstering modeling precision [29]. Nevertheless, it is worth noting that the
application of ﬁrst-order, second-order, and even higher-order integer-order differential
transformation techniques, while dampening background noise, has been observed to
163


---

Agronomy 2024, 14, 184
disregard the continuity and gradient of spectral information, ultimately leading to a loss
of spectral characteristics [30,31]. This scenario prompts the emergence of fractional differ-
ential transform, a mathematical extension of the integer-order differential approach. This
novel approach holds the capability to accentuate subtle shifts within spectral information,
enhancing weaker spectral features and amplifying the signal-to-noise ratio inherent in
spectral reﬂectance [32]. Tang et al. [33] demonstrated the estimation of soil salinity through
a machine learning framework grounded in remote sensing fractional derivative. Despite
these advancements, limited research has been dedicated to investigating the nuanced
connection between crop canopy reﬂectance and soil moisture subsequent to fractional
differential transformation.
This study investigates the ﬂowering stage SMC across various nitrogen application
rates and ﬁlm mulching treatments. The original hyperspectral reﬂectance data underwent
fractional differential transformation of 0–2 orders with a step size of 0.5. Employing the
correlation matrix method, spectral bands exhibiting the highest correlation with SMC
within the 350 to 1830 nm range were identiﬁed, leading to the construction of ﬁve sets
of 25 optimal spectral indices. Building upon this foundation, a predictive model for
ﬂowering SMC was established using support vector machine (SVM), random forest (RF),
and back propagation neural network (BPNN) algorithms. This study further scrutinized
the inﬂuence of diverse differential orders and machine learning methods on the predictive
accuracy of the SMC model. By doing so, this investigation aims to furnish a theoretical
framework that contributes to a more precise and rapid determination of ﬂowering SMC.
It also provides a theoretical basis for artiﬁcial intelligence applications to quickly and
accurately analyze large-scale hyperspectral satellite remote sensing information [34].
2. Materials and Methods
2.1. Research Area and Test Design
In this study, a two-year (2021–2022) soybean ﬁeld experiment was conducted at the
Institute of Water-Saving Agriculture (34◦18′ N, 108◦24′ E, 524.7 m a.s.l.) within the Key
Laboratory of Agricultural Water and Soil Engineering of the Ministry of Education at
Northwest A & F University (Figure 1). The mean maximum temperature for June to
October 2021 was 30.3 ◦C, with a minimum of 20.0 ◦C, while in 2022, it was 31.3 ◦C and
21.2 ◦C, respectively. Precipitation during the sowing period in 2021 and 2022 was 432.6 mm
and 279.5 mm, respectively. In comparison to the 30-year average rainfall of 345 mm during
the soybean season (1991–2020), 2021 was categorized as a wet year, whereas 2022 was
considered a dry year.
 
Figure 1. Study area.
In this experiment, three nitrogen application levels were set: N1: 60 kg/hm2, N2:
120 kg/hm2, N3: 180 kg/hm2. Four mulching treatments were also set: NM: no mulching
164


---

Agronomy 2024, 14, 184
treatment, SM: straw mulching, FM: agricultural ﬁlm mulching, SFM: straw + agricultural
ﬁlm mulching. The straw mulching amount was 6000 kg/hm2. The FM and SFM treatments
were carried out by ridging and covering the ﬁlm side. Two ridges with a width of 40 cm
and a height of 25 cm were raised in the experimental plot, and the ridge surface was
covered with a 60 cm wide plastic ﬁlm. Soybeans were sown at 5 cm on the ﬁlm side with a
row spacing of 50 cm. This study designed 12 treatments, 2 replicates, and a total of 24 plots.
The experimental plot area was 2.5 m × 6 m = 15 m2. Slow-release nitrogen fertilizer (SNF),
potassium fertilizer (K2O, 30 kg/hm2), and phosphorus fertilizer (P2O5, 30 kg/hm2) were
applied as base fertilizer before sowing. The soybean variety used in the experiment was
Shanning 17. It was sown on 17 June 2021 and 9 June 2022 and harvested on 30 September
2021 and 28 September 2022, respectively. The soybean ﬂowering periods were 28 July
2021–24 August 2021 and 23 July 2022–20 August 2022, respectively. There were no obvious
diseases and insect pests during the soybean growth period. The experimental scheme
design of this study is shown in Table 1.
Table 1. Test scheme design.
SFM
NM
SFM
SM
SM
FM
N1
N3
N2
N3
N2
N1
NM
SFM
SM
FM
FM
NM
N1
N3
N1
N3
N2
N1
SFM
SFM
SFM
NM
NM
FM
N2
N1
N3
N3
N2
N3
SM
SM
SM
NM
FM
FM
N2
N1
N3
N2
N2
N1
2.2. Measurements and Methods
2.2.1. Data Acquisition
This study used the most basic drying method to measure SMC during the soybean
ﬂowering period (6 August 2021 and 10 August 2022) in the two-year experiment. At the
same time, the spectral data were collected. The weather was sunny, and the light was
stable. During the ﬂowering period of soybean, soil samples were taken from the middle of
two plants, at a position of 15 cm from each plant and at a horizontal position in the middle
of bare land. Soil samples were taken at intervals of 20 cm in each soil layer from 0 cm
to 60 cm of soil depth. The soil samples were mixed thoroughly and dried in an oven at
105 ◦C for 8 h to determine SMC. In this study, six sites were randomly selected in each plot
during the ﬂowering period of soybean to determine soil moisture content. The mean value
of the six sampling points was the soil moisture content of the plot for a total of 24 plots,
and the corresponding hyperspectral remote sensing information was obtained at the same
time. A total of 48 groups of SMC and hyperspectral reﬂectance samples were obtained
and tested in the two-year experiment (Table 2).
Table 2. Statistics of soil moisture content of soybean at ﬂowering stage.
Statistical Indicators
Soil Moisture Content
Sample Size
48.00
Maximum Value
0.16
Minimum Value
0.11
Mean Value
0.08
Standard Deviation
0.01
Coefﬁcient of Variation/%
12.5
165


---

Agronomy 2024, 14, 184
This study selected the original hyperspectral information under the SFMN3, SMN3,
FMN3, and NMN3 treatments and plotted its spectral characteristic curves, as shown in
Figure 2.
Figure 2. Hyperspectral reﬂectance characteristic curve graph.
2.2.2. Spectral Data Acquisition of Soybean Crown Height
This study collected the hyperspectral reﬂectance data of soybean canopy in the
experimental area from 10:40 a.m. to 1:00 p.m. on 6 August 2021 and 10 August 2022,
respectively. During this period, the light was sufﬁcient, the spectral information was
measured, and the error was small. The hyperspectral measurement instrument for the
experiment was the Field Spec4 visibl/near-infrared portable ground object hyperspectral
spectrometer produced by the American company ASD (Analytical Spectral Devices, Inc.,
Boulder, CO, USA). The instrument’s band range is 350~1830 nm. The spectral resolution
of 350~1000 nm is 3 nm, and the sampling interval is 1.4 nm. The 1000~1830 nm resolution
is 10 nm, and the sampling interval is 2 nm. The instrument automatically interpolates the
sampling data to 1 nm interval output, and the ﬁeld of view is 25◦.
Prior to obtaining hyperspectral data, the spectrometer underwent preheating and op-
timization, with the reference plate test and comparison completed within 1 min. Following
the acquisition of hyperspectral reﬂectance data for the initial test area, reference plate cor-
rection was conducted before acquiring hyperspectral reﬂectance data for the subsequent
test area. In each experimental plot, a crop canopy with balanced growth was selected. The
testers held a spectral sensor probe and collected data vertically downwards 75 cm from
the top of the crop canopy. A total of 10 hyperspectral reﬂectance data were collected and
recorded each time. According to the ‘3σ’ principle [33], each plot’s ﬁnal hyperspectral
reﬂectance data were used as the average value of the remaining spectral bands.
2.2.3. Soil Moisture Content Data Collection
In this study, the most basic drying method was used to determine the SMC in the ﬁeld.
Three sites were randomly selected in 48 experimental plots to collect soil samples. After
166


---

Agronomy 2024, 14, 184
drying, the mean value was calculated as the measured value of each experimental ﬁeld,
and the data were collected on the day of hyperspectral reﬂectance data image acquisition.
2.3. Spectral Data Processing
In this study, the Savitzky–Golay (SG) smoothing method was used to denoise the
spectral data. The G-L fractional differential algorithm executed a 0–2-order (step size 0.5)
fractional differential transformation on the hyperspectral reﬂectance data. This algorithm
has the capability to extend the conventional integer order differential to any order differ-
ential, enabling a more comprehensive representation of nuanced changes and overall data
information. The formula for the α-order differential of hyperspectral reﬂectance data in
this experiment is as follows [29]:
dα f (x)
dxα
≈f (x) + (−α) f (x −1) + (−α)(−α + 1)
2
f (x −2) + ... +
Γ(−α + 1)
n!Γ(−α + n1) f (x −n)
(1)
In the formula, x is the value of the corresponding point; α is the fractional differential
order; Γ is the Gamma function; and n is the difference between the upper and lower limits
of differentiation. The order is 0, indicating no preprocessing.
Spectral data preprocessing and spectral index calculation were completed in MAT-
LAB2021 (MathWorks, Inc., Natick, MA, USA), and Origin2021 (Origin Lab Corp., Northamp-
ton, MA, USA) was used for graphic drawing.
2.4. Selection and Construction of Spectral Index
In this study, 10 spectral indices were selected. The ratio vegetation index (RI) and
triangular vegetation index (TVI) have a strong correlation with chlorophyll content and
LAI of plants, but when vegetation is dense, their sensitivity will be reduced [33]. The
modiﬁed simple ratio (mSR) and modiﬁed normalized difference index (mNDI) can op-
timize the specular emission effect of leaves and are sensitive to changes in leaves [35].
The difference vegetation index (DI), normalized difference vegetation index (NDVI), and
soil-adjusted vegetation index (SAVI) can reﬂect the background inﬂuence of the plant
canopy and eliminate some radiation errors [36,37]. The correlation between the three-band
index (TBI-1, TBI-2, TBI-3) and SMC is more stable [38]. The speciﬁc spectral index formula
is shown in Table 3.
Table 3. Spectral index and construction formula.
Select Index
Computing Formula
Reference
RI
Ri/Rj
[33]
TVI
0.5

120(Ri −R550) −200

Rj −R550

[33]
DI
Ri −Rj
[36]
NDVI
Ri −Rj/Ri + Rj
[36]
SAVI
(1 + 0.16)
Ri−Rj
Ri+Rj+0.16
[37]
mSR
Ri −R455/Rj −R455
[35]
mNDI
Ri −Ri/Rj + Rj −2R455
[35]
TBI-1
R1400/(R i + Rj

[38]
TBI-2
(R 1400 −Ri) /(R 1400 + Rj

[38]
TBI-3
(R 1400 −Ri) −(R λ1 −Rj

[38]
Ri (i = 1, 2, 3) is reﬂectance at any band; Rj (j = 1, 2, 3) is reﬂectance at any band; R455 and R1400 are hyperspectral
reﬂectance at 455 nm and 1400 nm wavelengths.
2.5. Model Construction
In this research study, the most effective combination of spectral indices of various
orders served as the input variable, and three machine learning techniques, namely BPNN,
SVM, and RF, were employed for modeling and predicting SMC during the ﬂowering stage.
167


---

Agronomy 2024, 14, 184
The training-set-to-validation-set ratio was set at 2:1, and the ﬁnal model ﬁtting result in
this experiment was determined by averaging multiple prediction ﬁtting outcomes from
the machine learning models.
BPNN is a multi-layer network that propagates forward according to error and is
mostly used to solve difﬁcult nonlinear problems [39]. The optimal BPNN combination
forecasting model uses m prediction methods to obtain the predicted results as the input of
the network and the actual historical data value as the network’s output. The weights of
various prediction methods in the prediction are obtained according to the self-learning of
the network [40].
SVM is a binary classiﬁcation machine learning algorithm utilizing a Gaussian kernel
and polynomial kernel as the foundational kernel function. The weight coefﬁcient is opti-
mized using a gradient descent algorithm. SVM demonstrates an excellent generalization
ability and robustness, without the issue of overﬁtting. Its widespread applications include
pattern recognition, classiﬁcation, and small-sample regression analysis, guided by the
principle of minimizing cross-validation error [41,42].
RF is a composite model founded on the ‘Bagging’ model. Due to its simplicity and
convenience, it ﬁnds extensive application in diverse regression and prediction challenges.
As the RF model employs weighted averages of each tree’s results to attain the ﬁnal output,
its implementation involves constructing numerous decision trees. The model builds a set
of decision trees through the exchange and alteration of covariates to enhance prediction
performance [43,44]. This study determined the number of decision trees in the RF model
to be 100 after multiple training and error analyses.
2.6. Data Processing
(1)
Model evaluation index
The model ﬁtting results were evaluated by a determination coefﬁcient (R2), root mean
square error (RMSE), and mean relative error (MRE) [45,46]. The closer R2 is to 1, the higher
the model’s prediction accuracy is. The smaller the MRE, the more stable the performance
of the model and the more concentrated the prediction results. The calculation formula is
as follows:
R2 = ∑n
i=1( ˆyi −y)2
∑n
i=1(yi −y)2
(2)
RMSE =

∑n
i=1(yi −y)2
n
(3)
MRE = 1
n∑
n
i=1
| ˆyi −yi|
yi
× 100%
(4)
In the formula, ˆyi is model prediction; yi is actual sample value; y is average; and n is
number of samples.
(2)
Signiﬁcance test
Concerning the autocorrelation coefﬁcient test table, when the degree of freedom (i.e.,
sample size) is 48 and the correlation coefﬁcient is greater than 0.361, it reaches an extremely
signiﬁcant correlation level (p < 0.01). When the degree of freedom is 32 and the correlation
coefﬁcient value is greater than 0.436, it reaches an extremely signiﬁcant correlation level
(p < 0.01). When the degree of freedom is 16 and the correlation coefﬁcient is greater than
0.590, it reaches an extremely signiﬁcant correlation level (p < 0.01).
3. Results and Analysis
3.1. Spectral Index Construction and Optimal Spectral Index Band Combination Extraction
To maximize the utilization of information within hyperspectral reﬂectance data, this
study selected 10 representative spectral indices. Firstly, the spectral indices of all bands of
hyperspectral reﬂectance after 0–2-order fractional differential treatment were calculated by
168


---

Agronomy 2024, 14, 184
band-by-band spectral indices. Then, the correlation matrix method was used to analyze
the correlation between spectral indices and SMC. The i and j wavelengths with the largest
correlation coefﬁcient were used to construct different-order spectral indices. From the
set of ten spectral indices, ﬁve with the strongest correlation to SMC were chosen to form
the optimal spectral index combination. The correlation matrix diagram, depicted below,
illustrates the correlation between the spectral indexes and SMC, ranging from a high
negative correlation in blue to a high positive correlation in red.
Figures 3–7 show the correlation matrix diagrams of 0–2-order fractional differential
hyperspectral spectral indexes and SMC after fractional differential treatment. The correla-
tion of SMC with each order spectral index is greater than 0.361 (p < 0.01), reaching a very
signiﬁcant correlation level, indicating that the 10 spectral indexes selected in this study
can be used to predict SMC at the ﬂowering stage. The average values of the correlation
coefﬁcients between the 0–2-order spectral index and SMC were 0.523, 0.688, 0.728, 0.721,
and 0.718, respectively. The correlation between the optimal spectral index and SMC
calculated by the fractional differential treatment was signiﬁcantly improved compared
with the original spectral index. Under the 1.5-order differential treatment, the highest
correlation coefﬁcient with SMC was mNDI, the correlation coefﬁcient value was 0.763, and
the wavelength combination coordinate was (740, 696). The correlation coefﬁcient values of
each spectral index and SMC ranked from high to low are mNDI > TBI-1 > NDVI > TVI >
TBI-3 > DI = SAVI = mSR > RI > TBI-2. From the aforementioned ten spectral indices, ﬁve,
namely mNDI, TBI-1, NDVI, TVI, and TBI-3, exhibiting the highest correlation coefﬁcients,
were chosen to compose the optimal spectral index combinations. The associated bands,
(740, 696), (726, 700), (688, 729), (754, 708), and (726, 700), were identiﬁed as the optimal
spectral index band combinations. Table 4 displays the corresponding bands for both
the remaining fractional differential optimal spectral index combination and the optimal
spectral index combination.
3.2. Construction and Comparison of Soil Moisture Content Prediction Model
The optimal spectral index combination of each order was used as the independent
variable, and SMC was used as the response variable. SVM, RF, and BPNN were used
to construct the SMC estimation model of the soybean ﬂowering stage. The accuracy of
the model was comprehensively evaluated in terms of three aspects, namely R2, RMSE,
and MRE. The prediction results of different modeling methods for SMC are shown in
Table 5. The results show that the R2 of each SMC estimation model under different order
differential transformation treatments is 1.5 order > 2 order > 1 order > 0.5 order > 0 order.
The MRE performance of each model is 1.5 order < 2 order < 1 order < 0.5 order < 0 order.
The RMSEs of the validation set of each model of 1.5 order are 0.01977, 0.00507, and 0.00579,
which are smaller than the corresponding models of other orders. The validation set R2 of
the SVM, RF, and BPNN prediction models of SMC constructed by a 1.5-order differential
spectral index are 0.90576, 0.91233, and 0.87778, respectively, which are higher than 0.539,
reaching a very signiﬁcant correlation level and having an excellent linear ﬁtting effect.
Under the same order differential transformation processing, the accuracy of the modeling
set and veriﬁcation set of the SMC estimation model constructed by the three modeling
methods is as follows: RF > SVM > BPNN. Under each order differential treatment, the
validation set R2 of the SMC prediction model based on RF was 0.025–0.287 higher than
that of SVM and GA-BP. The MRE decreased by 11.17–45.81%. In summary, the 1.5-order
differential treatment and the RF model are the optimal differential order and the optimal
model in this study, respectively. The R2 of the modeling set and the veriﬁcation set of the
optimal SMC estimation model are 0.912 and 0.792, and the RMSEs are 0.912 and 0.792,
respectively.
169


---

Agronomy 2024, 14, 184
Figure 3. (a1–a10): The correlation matrix of RI, DI, SAVI, TVI, mSR, mNDI, NDVI, TBI-1, TBI-2,
TBI-3, and soil moisture content under 0—order differential.
170


---

Agronomy 2024, 14, 184
Figure 4. (b1–b10): The correlation matrix of RI, DI, SAVI, TVI, mSR, mNDI, NDVI, TBI-1, TBI-2,
TBI-3, and soil moisture content under 0.5—order differential.
171


---

Agronomy 2024, 14, 184
Figure 5. (c1–c10): The correlation matrix of RI, DI, SAVI, TVI, mSR, mNDI, NDVI, TBI-1, TBI-2,
TBI-3, and soil moisture content under 1—order differential.
172


---

Agronomy 2024, 14, 184
Figure 6. (d1–d10): The correlation matrix of RI, DI, SAVI, TVI, mSR, mNDI, NDVI, TBI-1, TBI-2,
TBI-3, and soil moisture content under 1.5—order differential.
173
