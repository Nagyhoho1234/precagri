# Pages 61-80

*Source: Hyperspectral & Multispectral Imaging for PA, pages 61-80*

Agronomy 2023, 13, 1003
models ranged from 0.006 to 0.190 s. The last group of models, with R2 scores ranging
from 0.668 to −0.567, included XGB, DT, RANSC, LGBM, SVM, Lasso, EN, LLAR, Dummy,
MLP, and KR. These models had the lowest R2 scores and the highest MAE, MSE, RMSE,
and RMLSE values, indicating that they produced the least accurate estimates of Fv/Fm.
The computation time for these models ranged from 0.004 to 0.298 s, with the KR model
having the longest computation time. Overall, the Huber model was the most accurate for
estimating Fv/Fm using multispectral vegetation indices.
Table 10. Accuracy assessment of different estimation models based on MS vegetation indices.
Model
MAE
MSE
RMSE
R2
RMLSE
MAPE
TT (s)
Huber
0.021
0.001
0.027
0.860
0.015
0.028
0.006
LR
0.022
0.001
0.027
0.860
0.015
0.029
0.316
Ridge
0.022
0.001
0.027
0.860
0.015
0.029
0.264
LAR
0.022
0.001
0.027
0.860
0.015
0.029
0.004
OMP
0.022
0.001
0.027
0.860
0.015
0.029
0.004
BR
0.022
0.001
0.027
0.860
0.015
0.029
0.004
ARD
0.022
0.001
0.027
0.860
0.015
0.029
0.006
TR
0.022
0.001
0.028
0.849
0.016
0.029
0.020
KNN
0.026
0.001
0.033
0.794
0.019
0.035
0.006
RF
0.032
0.001
0.038
0.737
0.022
0.043
0.054
Catboost
0.033
0.002
0.039
0.723
0.022
0.045
0.190
ADA
0.031
0.002
0.039
0.716
0.023
0.042
0.012
GBR
0.034
0.002
0.040
0.704
0.023
0.046
0.010
ET
0.034
0.002
0.041
0.695
0.023
0.046
0.044
PAR
0.035
0.002
0.041
0.684
0.023
0.046
0.006
XGB
0.036
0.002
0.042
0.668
0.024
0.049
0.132
DT
0.037
0.002
0.043
0.652
0.025
0.050
0.006
RANSC
0.035
0.003
0.047
0.546
0.027
0.049
0.006
LGMB
0.045
0.004
0.062
0.299
0.036
0.064
0.016
SVM
0.064
0.005
0.069
0.097
0.039
0.082
0.006
Lasso
0.058
0.006
0.076
−0.059
0.045
0.082
0.298
EN
0.058
0.006
0.076
−0.059
0.045
0.082
0.006
LLAR
0.058
0.006
0.076
−0.059
0.045
0.082
0.004
Dummy
0.058
0.006
0.076
−0.059
0.045
0.082
0.004
MLP
0.076
0.008
0.090
−0.567
0.052
0.101
0.016
KR
0.784
0.619
0.787
−113.552
0.528
1.024
0.006
3.6. Model Based on RGB and MS VIs Development and Evaluation
Table 11 presented an accuracy assessment of 26 machine learning models for the
estimation of vegetation indices (VIs) using both RGB and multispectral data. The ARD
and OMP models achieved the highest R2 accuracy scores of 0.868, followed closely by
the Ridge, LR, LAR, BR, and Huber models, all with R2 values of 0.858. The Tr model
obtained an R2 of 0.849, while RANSC, KNN, RF, ET, ADA, Catboost, and XGB models
had R2 values ranging from 0.830 to 0.723. The GBR and DT models had R2 values of
0.721 and 0.690, respectively. The PAR model had an R2 of 0.593, indicating lower accuracy
than the previous models. On the other hand, the LGMB, Lasso, EN, LLAR, and Dummy
models had negative R2 values, indicating poor accuracy. Moreover, the SVM and MLP
models had low R2 values of −0.073 and −0.292, respectively. The KR model had the worst
performance with high MAE, MSE, RMSE, and RMLSE values and a very low R2 value of
−118.159. In summary, the ARD and OMP models demonstrated the same highest accuracy
for estimating Fv/Fm using both MS and RGB data. However, the computation time of
OMP was found to be higher than that of ARD. Therefore, the optimal model is ARD.
54


---

Agronomy 2023, 13, 1003
Table 11. Accuracy assessment of different estimation models based on RGB and MS indices.
Model
MAE
MSE
RMSE
R2
RMLSE
MAPE
TT (s)
ARD
0.021
0.001
0.026
0.868
0.015
0.028
0.006
OMP
0.021
0.001
0.026
0.868
0.015
0.028
0.007
Ridge
0.022
0.001
0.027
0.858
0.015
0.029
0.006
LR
0.022
0.001
0.027
0.858
0.015
0.029
0.514
LAR
0.022
0.001
0.027
0.858
0.015
0.029
0.006
BR
0.022
0.001
0.027
0.858
0.015
0.029
0.006
Huber
0.022
0.001
0.027
0.857
0.016
0.029
0.006
TR
0.022
0.001
0.028
0.849
0.016
0.030
0.178
RANSC
0.024
0.001
0.030
0.830
0.017
0.032
0.010
KNN
0.023
0.001
0.030
0.826
0.017
0.031
0.006
RF
0.025
0.001
0.033
0.800
0.019
0.033
0.052
ET
0.025
0.001
0.034
0.785
0.020
0.033
0.050
ADA
0.027
0.001
0.036
0.756
0.021
0.037
0.020
Catboost
0.026
0.001
0.036
0.753
0.021
0.036
0.214
XGB
0.027
0.002
0.038
0.723
0.022
0.037
0.092
GBR
0.028
0.002
0.039
0.721
0.022
0.037
0.012
DT
0.032
0.002
0.041
0.690
0.024
0.043
0.006
PAR
0.039
0.002
0.047
0.593
0.027
0.051
0.006
LGBM
0.043
0.003
0.055
0.429
0.032
0.060
0.018
Lasso
0.058
0.006
0.076
−0.059
0.045
0.082
0.006
EN
0.058
0.006
0.076
−0.059
0.045
0.082
0.008
LLAR
0.058
0.006
0.076
−0.059
0.045
0.082
0.006
Dummy
0.058
0.006
0.076
−0.059
0.045
0.082
0.004
SVM
0.071
0.006
0.076
−0.073
0.043
0.092
0.006
MLP
0.063
0.008
0.082
−0.292
0.047
0.085
0.020
KR
0.799
0.646
0.803
−118.159
0.512
1.042
0.006
3.7. Hyperparameter Optimization of the Highest Accuracy Model in Three Modes
Table 12 and Figure 3 show the hyperparameter-optimized performance of the most
accurate machine learning models in three different image types (RGB, MS and MS + RGB).
The results show that the performance of these models varies according to the different
image types and data sets. Notably, the ARD model achieves the highest accuracy on the
test set of MS + RGB VIs mode (test set MAE = 0.019, MSE = 0.001, RMSE = 0.024, R2 =
0.925, RMSLE = 0.014 and MAPE = 0.026).
Table 12. Hyperparameter optimization of the highest accuracy model in three image types.
Image Type
Model
Dataset
MAE
MSE
RMSE
R2
RMLSE
MAPE
RGB
GBR
Training set
0.014
0.000
0.021
0.925
0.012
0.019
Test set
0.027
0.001
0.036
0.838
0.020
0.037
MS
Huber
Training set
0.021
0.001
0.027
0.878
0.015
0.028
Test set
0.018
0.001
0.025
0.920
0.014
0.024
MS + RGB
ARD
Training set
0.021
0.001
0.026
0.882
0.015
0.028
Test set
0.019
0.001
0.024
0.925
0.014
0.026
55


---

Agronomy 2023, 13, 1003
0.50
0.55
0.60
0.65
0.70
0.75
0.80
0.85
0.90
0.50
0.55
0.60
0.65
0.70
0.75
0.80
0.85
0.90
MS-Prediction value
Measured value
0.50
0.55
0.60
0.65
0.70
0.75
0.80
0.85
0.90
0.50
0.55
0.60
0.65
0.70
0.75
0.80
0.85
0.90
RGB-Prediction value
Measured value
0.50
0.55
0.60
0.65
0.70
0.75
0.80
0.85
0.90
0.50
0.55
0.60
0.65
0.70
0.75
0.80
0.85
0.90
MS+RGB-Prediction value
Measured value
Training set
Test set
Figure 3. Calibration and validation results of the highest accuracy model in MS, RGB, RGB + MS
data after hyperparameter optimization.
4. Discussion
Chlorophyll ﬂuorescence is a potent indicator of photosynthesis, where Fv/Fm serves
as a measure of the maximum photochemical efﬁciency of photosystem II in chloroplasts
and can be utilized as an indicator of plant health [75]. For many plant species, the optimal
Fv/Fm range is approximately between 0.79 and 0.84, with lower values indicating higher
plant stress [76]. The wheat ﬂowering period is a critical stage of growth and development,
as it signiﬁes the transition of wheat plants from vegetative to reproductive growth stages,
where the focus of growth shifts from leaves and roots to ﬂowers and seeds [77]. During
this period, wheat plants require signiﬁcant amounts of nutrients and energy to support
the normal development and maturation of ﬂowers and seeds [78]. Therefore, providing
sufﬁcient water and nutrients is crucial for wheat plants during the ﬂowering period. Stress
during this phase can signiﬁcantly affect the yield and quality of wheat [79]. Monitoring
Fv/Fm during the ﬂowering period is crucial in detecting stress and implementing timely
agricultural management practices to optimize wheat production and achieve high yields.
In this study, both multispectral vegetation indices and RGB vegetation indices were
found to be effective in estimating Fv/Fm values. The R2 of test set was 0.920 for multispec-
tral vegetation indices and 0.838 for RGB vegetation indices, indicating that the former had
a higher accuracy in estimating Fv/Fm values. Multispectral images acquired by UAVs can
provide information about the spectral reﬂectance of vegetation, which changes simultane-
ously in the canopy when stress occurs [80], and this can be used to estimate Fv/Fm. The
key idea of this approach is that Fv/Fm is related to the ﬂuorescence yield of photosystem
II, which in turn is related to the chlorophyll content of leaves. The chlorophyll content
can be estimated from the reﬂectance in the red and near-infrared (NIR) bands [81]. The
important spectral index MSAVI2 extracted from the multispectral estimation in this study
was calculated precisely from the red and NIR bands. In addition to multispectral images,
RGB images can also be used to estimate Fv/Fm values by color information. In general,
the color of plants changes when they are under stress, and although some color changes
are difﬁcult for the human eye to observe, color values can be quantiﬁed by computer
technology [82]. However, due to the lack of vegetation-sensitive red edge and infrared
bands, the RGB images do not provide enough spectral information, so the estimated
Fv/Fm is not as accurate as the MS images.
This study shows that the machine learning models have high accuracy and stability
and can effectively use RGB and MS data to estimate Fv/Fm, which is consistent with the
ﬁndings of other studies [83] using machine learning for remote sensing estimation. The
effects of different machine learning models and different types of vegetation indices on the
accuracy of Fv/Fm estimation are obvious. Firstly, different types of vegetation indices can
provide different information in estimating Fv/Fm, and different machine learning models
have different adaptation and ﬁtting ability to different datasets [84]. The MS + RGB model
exhibits superior accuracy compared to both the MS and RGB models in estimating Fv/Fm.
This suggests that the integration of RGB and MS data provides beneﬁts in enhancing
the accuracy of the estimation. Additionally, the ﬁndings suggest that utilizing multiple
56


---

Agronomy 2023, 13, 1003
data sources can enhance the accuracy of the model as compared to relying solely on
single-source data. These results are consistent with previous studies that have reported
improved accuracy in multi-source data estimation [85,86]. However, the improvement in
accuracy when combining (MS + RGB) is only marginally better than using MS alone in this
study. The ARD model cannot be quantiﬁed for the percentage contribution of RGB and
MS, so the random-forest-model-based feature importance assessment was implemented,
the result was shown in Figure 4. The importance of multispectral vegetation index in
the model was higher than that of RGB vegetation indices, and the RGB contributed less
valid information.
SIPI
VEG
ExR
0.0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
0.8
Importance
Features
Figure 4. Feature importance assessment based on random forest model.
Zhao et al. [7] developed two estimation models for Fv/Fm of potato leaves with test
set R2 of 0.807 and 0.822 and RMSE of 0.018 and 0.017, respectively. Yi et al. [8] developed a
generalized estimation model of Fv/Fm for poplar leaves and cherry leaves with R2 = 0.88.
In a study [9] estimating Fv/Fm in winter wheat, training set R2 = 0.50, RMSE = 0.012,
test set R2 = 0.55, RMSE = 0.014. In these previous estimation studies of Fv/Fm based
on hyperspectral, the highest R2 was of 0.88, and the highest accuracy combined model
without hyperparameter optimization in this study had R2 of 0.868, which shows that the
estimation accuracy of multispectral and RGB is not as good as hyperspectral. However,
Yang et al. [87] showed that hyperparameter optimization can be helpful in improving the
estimation accuracy of the model. In this study, the test set R2 of both the MS estimation
and the estimation of the MS and RGB combination reaches 0.92 after hyperparameter
optimization, indicating that the accuracy gap caused by the sensors can be narrowed
or even surpassed by algorithm optimization. Negative values of R2 were observed in
all three estimation models, which are usually uncommon, indicating that the prediction
results using the model are worse than the estimation results using the mean, because the
mean reﬂects the central tendency of the data, while the prediction results of the model
deviate more from the true value than the mean [88]. Notably, the performance of linear
regression (LR), ridge regression (Ridge), least angle regression (LAR), and orthogonal
matching pursuit (OMP) models was almost identical. Moreover, the reason for this was
that only MSAVI2 was screened in the multispectral vegetation indices and LR, Ridge, LAR,
and OMP are all linear models, indicating that different linear models may not have a
signiﬁcant effect on the accuracy of estimation when a single vegetation index was used as
a characteristic variable.
The present study has important practical implications for agriculture and environ-
mental monitoring. By demonstrating the feasibility of using UAV-based remote sensing to
estimate Fv/Fm in spring wheat, our research offers new opportunities for efﬁcient and
high-throughput monitoring of plant health and productivity. This can help to improve
crop management strategies, enhance yield and quality of agricultural products, and reduce
the environmental impact of farming practices. In addition, the integration of machine
57


---

Agronomy 2023, 13, 1003
learning methods with multispectral and RGB imagery can further enhance the accuracy
and reliability of Fv/Fm estimation, enabling more precise and targeted interventions in
crop management.
5. Conclusions
Integration of multiple machine learning methods with multispectral and RGB im-
agery acquired from UAV-based remote sensing can improve the accuracy and reliability
of Fv/Fm estimation in spring wheat during the ﬂowering stage. The important features
and the optimal Fv/Fm estimation models for different types remote sensing images were
different: with gradient boosting regressor (GBR) as the optimal estimation model for
RGB, the important features were RGBVI and ExR; with Huber as the optimal estimation
model for MS, the important feature was MSAVI2; and automatic relevance determination
(ARD) as the optimal estimation model for combination (MS + RGB), the important fea-
tures were SIPI, ExR, VEG. The highest accuracy was achieved using the ARD model for
estimating Fv/Fm with RGB + MS vegetation indices (Test set MAE = 0.019, MSE = 0.001,
RMSE = 0.024, R2 = 0.925, RMSLE = 0.014, MAPE = 0.026). Based on the results of this
study, there is great potential for the use of remote sensing and machine learning for
efﬁcient and sustainable plant health monitoring and management.
In conclusion, while the present study provides a valuable contribution to the use of
remote sensing and machine learning for estimating Fv/Fm in wheat during the ﬂowering
stage, there are several limitations. Firstly, the study was conducted at a single ecological
site over a two-year period, which may limit the generalizability of the ﬁndings to other
regions and ecosystems. Future studies conducted at multiple sites with varying environ-
mental conditions would provide a more comprehensive understanding of the applicability
of the proposed methods. Secondly, the study focused solely on the ﬂowering stage of
wheat growth, which is only one phase of the crop’s development. It is possible that the
performance of the proposed remote sensing and machine learning methods may differ
at other stages of wheat growth, such as germination, tillering, or grain ﬁlling. Further
research is needed to examine the feasibility and accuracy of the methods across multiple
growth stages. Thirdly, while the proposed methods show promise for estimating Fv/Fm in
wheat, it should be noted that these methods may not be directly applicable to other plant
species or crops. The optimal settings and parameters for remote sensing and machine
learning may vary depending on the physiological and structural characteristics of the
target plants. Future studies should explore the generalizability and adaptability of the
methods to other crops and plant species.
Author Contributions: Conceptualization, Q.W. and Y.Z.; methodology, Q.W.; software, M.X.; vali-
dation, Z.Z. and J.L.; formal analysis, Z.Z.; investigation, D.H.; resources, L.Y.; data curation, D.H.
and J.L; writing—original draft preparation, Q.W.; writing—review and editing, Y.Z.; visualization,
M.X.; supervision, Y.Z.; project administration, Y.Z.; funding acquisition, Y.Z. and M.X. All authors
have read and agreed to the published version of the manuscript.
Funding: This research was funded by Inner Mongolia “science and technology” action focus on
special “Yellow River Basin durum wheat industrialization capacity enhancement” (NMKJXM202201-
4); Inner Mongolia “science and technology” action focus on special “Research and Application of
Key Technologies for Production and Processing of Durum Wheat and Products in Hetao irrigation
area” (NMKJXM202111-3) and Inner Mongolia Natural Science Foundation of China “Research
on nitrogen nutrition diagnosis of spring wheat in Hetao irrigation area based on UAV mapping
technology” (2021MS03089).
Data Availability Statement: Not applicable.
Acknowledgments: We sincerely appreciate the assistance of the Wheat Research Institute of the
Inner Mongolia Bayannur Academy of Agriculture and Animal Science.
Conﬂicts of Interest: The authors declare no conﬂict of interest.
58


---

Agronomy 2023, 13, 1003
References
1.
Zhao, Z.; Li, M.; Wu, Q.; Zhang, Y. Effects of Different Soil Moisture-Holding Strategies on Growth Characteristics, Yield and
Quality of Winter-Seeded Spring Wheat. Agronomy 2022, 12, 2746. [CrossRef]
2.
Baker, N.R. Chlorophyll Fluorescence: A Probe of Photosynthesis In Vivo, Annu. Rev. Plant Biol. 2008, 59, 89–113. [CrossRef]
3.
Maxwell, K.; Johnson, G.N. Chlorophyll ﬂuorescence–A practical guide. J. Exp. Bot. 2000, 51, 659–668. [CrossRef]
4.
Baker, N.R.; Rosenquist, E. Applications of chlorophyll ﬂuorescence can improve crop production strategies: An examination of
future possibilities. J. Exp. Bot. 2004, 55, 1607–1621. [CrossRef]
5.
Genty, B.; Briantais, J.M.; Baker, N.R. The relationship between the quantum yield of photosynthetic electron transport and
quenching of chlorophyll ﬂuorescence. Biochim. Biophys. Acta (BBA)-Gen. Subj. 1989, 990, 87–92. [CrossRef]
6.
Sharma, D.K.; Andersen, S.B.; Ottosen, C.O.; Rosenqvist, E. Wheat cultivars selected for high Fv/Fm under heat stress maintain
high photosynthesis, total chlorophyll, stomatal conductance, transpiration and dry matter. Physiol. Plant. 2015, 153, 284–298.
[CrossRef]
7.
Zhao, R.; An, L.; Song, D.; Li, M.; Qiao, L.; Liu, N.; Sun, H. Detection of chlorophyll ﬂuorescence parameters of potato leaves
based on continuous wavelet transform and spectral analysis. Spectrochim. Acta A 2021, 259, 119768. [CrossRef]
8.
Yi, P.; Aoli, Z.; Tinge, Z.; Sheng, H.F.; Yan, G.; Yan, Q.T.; Ying, Z.; Kan, L. Using remotely sensed spectral reﬂectance to indicate
leaf photosynthetic efﬁciency derived from active ﬂuorescence measurements. J. Appl. Rem. Sens. 2017, 11, 026034. [CrossRef]
9.
Jia, M.; Li, D.; Colombo, R.; Wanlg, Y.; Wang, X.; Cheng, T.; Zhu, Y.; Yao, X.; Xu, C.; Ouer, G.; et al. Quantifying Chlorophyll
Fluorescence Parameters from Hyperspectral Reﬂectance at the Leaf Scale under Various Nitrogen Treatment Regimes in Winter
Wheat. Remote Sens. 2019, 11, 2838. [CrossRef]
10.
Liu, J.; Zhu, Y.; Tao, X.; Chen, X.; Li, X. Rapid prediction of winter wheat yield and nitrogen use efﬁciency using consumer-grade
unmanned aerial vehicles multispectral imagery. Front. Plant Sci. 2022, 13, 1032170. [CrossRef] [PubMed]
11.
Torres-Tello, J.W.; Ko, S. A novel approach to identify the spectral bands that predict moisture content in canola and wheat.
Biosyst. Eng. 2021, 210, 91–103. [CrossRef]
12.
Wu, Q.; Zhang, Y.; Zhao, Z.; Xie, M.; Hou, D. Estimation of Relative Chlorophyll Content in Spring Wheat Based on Multi-Temporal
UAV Remote Sensing. Agronomy 2023, 13, 211. [CrossRef]
13.
Wilke, N.; Siegmann, B.; Postma, J.A.; Muller, O.; Krieger, V.; Pude, R.; Rascher, U. Assessment of plant density for barley and
wheat using UAV multispectral imagery for high-throughput ﬁeld phenotyping. Comput. Electron. Agric. 2021, 189, 106380.
[CrossRef]
14.
Du, X.; Wan, L.; Cen, H.; Chen, S.; Zhu, J.; Wang, H.; He, Y. Multi-temporal monitoring of leaf area index of rice under different
nitrogen treatments using UAV images. Int. J. Precis. Agric. Aviat. 2020, 1, 11–18. [CrossRef]
15.
Maimaitijiang, M.; Sagan, V.; Sidike, P.; Daloye, A.M.; Erkbol, H.; Fritschi, F.B. Crop monitoring using satellite/UAV data fusion
and machine learning. Remote Sens. 2020, 12, 1357. [CrossRef]
16.
Meyer, G.E.; Neto, J.C. Veriﬁcation of color vegetation indices for automated crop imaging applications. Comput. Electron. Agric.
2008, 63, 282–293. [CrossRef]
17.
Woebbecke, D.M.; Meyer, G.E.; Von Bargen, K.; Mortensen, D.A. Color indices for weed identiﬁcation under various soil, residue,
and lighting conditions. Trans. ASAE 1995, 38, 259–269. [CrossRef]
18.
Vincent, L. Morphological grayscale reconstruction in image analysis: Applications and efﬁcient algorithms. IEEE Trans. Image
Process 1993, 2, 176–201. [CrossRef]
19.
Sellers, P.J.; Hall, F.G.; Nielsen, G.A. Vegetation/atmosphere transfer models. Adv. Space Res. 1987, 7, 149–159. [CrossRef]
20.
Hague, T.; Tillett, N.D.; Wheeler, H. Automated crop and weed monitoring in widely spaced cereals. Precis. Agric. 2006, 7, 21–32.
[CrossRef]
21.
Guijarro, M.; Pajares, G.; Riomoros, I.; Herrera, P.J.; Burgos-Artizzu, X.P.; Ribeiro, A. Automatic segmentation of relevant textures
in agricultural images. Comput. Electron. Agric. 2011, 75, 75–83. [CrossRef]
22.
Daughtry, C.S.T.; Walthall, C.L.; Kim, M.S.; De Colstoun, E.B.; McMurtrey, J.E. Estimating corn leaf chlorophyll concentration
from leaf and canopy reﬂectance. Remote Sens. Environ. 2000, 74, 229–239. [CrossRef]
23.
Tucker, C.J. Red and photographic infrared linear combinations for monitoring vegetation. Remote Sens. Environ. 1979, 8, 127–150.
[CrossRef]
24.
Kawashima, S. A new vegetation index for the monitoring of vegetation phenology and thermal stress. Int. J. Remote Sens. 2002,
23, 2003–2017. [CrossRef]
25.
Gitelson, A.A.; Kaufman, Y.J.; Stark, R.; Rundquist, D. Novel algorithms for remote estimation of vegetation fraction. Remote Sens.
Environ. 2002, 80, 76–87. [CrossRef]
26.
Wang, X.; Wang, M.; Wang, S.; Wu, Y. Extraction of vegetation information from visible unmanned aerial vehicle images. Trans.
Chin. Soc. Agric. Eng. 2015, 31, 152–159. [CrossRef]
27.
Saberioon, M.M.; Amin, M.S.M.; Anuar, A.R.; Gholizadeh, A. Assessment of rice leaf chlorophyll content using visible bands at
different growth stages at both the leaf and canopy scale. Int. J. Appl. Earth Obs. Geoinf. 2014, 32, 35–45. [CrossRef]
28.
Bendig, J.; Yu, K.; Aasen, H.; Bolten, A.; Bennertz, S.; Broscheit, J.; Gnyp, M.L.; Bareth, G. Combining UAV-based plant height
from crop surface models, visible, and near infrared vegetation indices for biomass monitoring in barley. Int. J. Appl. Earth Obs.
Geoinf. 2015, 39, 79–87. [CrossRef]
59


---

Agronomy 2023, 13, 1003
29.
Huete, A.; Justice, C.; Liu, H. Development of vegetation and soil indices for MODIS-EOS. Remote Sens. Environ. 1994, 49, 224–234.
[CrossRef]
30.
Gitelson, A.A.; Merzlyak, M.N. Remote sensing of chlorophyll concentration in higher plant leaves. Adv. Space Res. 1998,
22, 689–692. [CrossRef]
31.
Gamon, J.A.; Surfus, J.S. Assessing leaf pigment content and activity with a reﬂectometer. New Phytol. 1999, 143, 105–117.
[CrossRef]
32.
Birth, G.S.; McVey, G.R. Measuring the color of growing turf with a reﬂectance spectrophotometer. Agron. J. 1968, 60, 640–643.
[CrossRef]
33.
Jasper, J.; Reusch, S.; Link, A. Active sensing of the N status of wheat using optimized wavelength combination: Impact of seed
rate, variety and growth stage. Precis. Agric. 2009, 9, 23–30. [CrossRef]
34.
Filella, I.; Penuelas, J. The red edge position and shape as indicators of plant chlorophyll content, biomass and hydric status. Int.
J. Remote Sens. 1994, 15, 1459–1470. [CrossRef]
35.
Qi, J.; Chehbouni, A.; Huete, A.R.; Kerr, Y.H.; Sorooshian, S. A modiﬁed soil adjusted vegetation index. Remote Sens. Environ.
1994, 48, 119–126. [CrossRef]
36.
Rondeaux, G.; Steven, M.; Baret, F. Optimization of soil-adjusted vegetation indices. Remote Sens. Environ. 1996, 55, 95–107.
[CrossRef]
37.
Xing, N.C.; Huang, W.J.; Xie, Q.Y.; Shi, Y.; Ye, H.C.; Dong, Y.Y.; Wu, M.Q.; Sun, G.; Jiao, Q.J. A Transformed Triangular Vegetation
Index for Estimating Winter Wheat Leaf Area Index. Remote Sens. 2019, 12, 16. [CrossRef]
38.
Sims, D.A.; Gamon, J.A. Relationships between leaf pigment content and spectral reﬂectance across a wide range of species, leaf
structures and developmental stages. Remote Sens. Environ. 2002, 81, 337–354. [CrossRef]
39.
Rouse, J.W.; Haas, R.H.; Schell, J.A.; Deering, D.W. Monitoring vegetation systems in the Great Plains with ERTS. NASA Spec.
Publ. 1973, 351, 309–317.
40.
Chen, J.M. Evaluation of vegetation indices and a modiﬁed simple ratio for boreal applications. Can. J. Remote Sens. 1996,
22, 229–242. [CrossRef]
41.
Huete, A.R. A soil-adjusted vegetation index (SAVI). Remote Sens. Environ. 1988, 25, 295–309. [CrossRef]
42.
Fitzgerald, G.; Rodriguez, D.; O’Leary, G. Measuring and predicting canopy nitrogen nutrition in wheat using a spectral
index—The canopy chlorophyll content index (CCCI). Field Crops Res. 2010, 116, 318–324. [CrossRef]
43.
Kimura, R.; Okada, S.; Miura, H.; Kamichika, M. Relationships among the leaf area index, moisture availability, and spectral
reﬂectance in an upland rice ﬁeld. Agric. Water Manag. 2004, 69, 83–100. [CrossRef]
44.
Verrelst, J.; Schaepman, M.E.; Koetz, B.; Kneubühler, M. Angular sensitivity analysis of vegetation indices derived from
CHRIS/PROBA data. Remote Sens. Environ. 2008, 112, 2341–2353. [CrossRef]
45.
Devadas, R.; Lamb, D.W.; Simpfendorfer, S.; Backhouse, D. Evaluating ten spectral vegetation indices for identifying rust infection
in individual wheat leaves. Precis. Agric. 2009, 10, 459–470. [CrossRef]
46.
Zha, Y.; Gao, J.; Ni, S. Use of normalized difference built-up index in automatically mapping urban areas from TM imagery. Int. J.
Remote Sens. 2003, 24, 583–594. [CrossRef]
47.
Ju, C.H.; Tian, Y.C.; Yao, X.; Cao, W.X.; Zhu, Y.; Hannaway, D. Estimating leaf chlorophyll content using red edge parameters.
Pedosphere 2010, 20, 633–644. [CrossRef]
48.
Clevers, J.G.P.W.; Gitelson, A.A. Remote estimation of crop and grass chlorophyll and nitrogen content using red-edge bands on
Sentinel-2 and -3. Int. J. Appl. Earth Obs. Geoinf. 2013, 23, 344–351. [CrossRef]
49.
Wu, C.Y.; Niu, Z.; Tang, Q.; Huang, W.J. Estimating chlorophyll content from hyperspectral vegetation indices: Modeling and
validation. Agric. For. Meteorol. 2008, 148, 1230–1241. [CrossRef]
50.
Drucker, H. Improving Regressors Using Boosting Techniques. In Proceedings of the Icml; Citeseer: Princeton, NJ, USA, 1997;
Volume 97, pp. 107–115.
51.
Mørup, M.; Hansen, L.K. Automatic relevance determination for multi-way models. J. Chemom. A J. Chemom. Soc. 2009,
23, 352–363. [CrossRef]
52.
MacKay, D.J.C. Bayesian interpolation. Neural Comput. 1992, 4, 415–447. [CrossRef]
53.
Prokhorenkova, L.; Gusev, G.; Vorobev, A.; Dorogush, A.V.; Gulin, A. CatBoost: Unbiased Boosting with Categorical Features.
Adv. Neural Inf. Process. Syst. 2018, 31, 6638–6648.
54.
Myles, A.J.; Feudale, R.N.; Liu, Y.; Woody, N.A.; Brown, S.D. An Introduction to Decision Tree Modeling. J. Chemom. A J. Chemom.
Soc. 2004, 18, 275–285. [CrossRef]
55.
Wilde, J. Identiﬁcation of multiple equation probit models with endogenous dummy regressors. Econ. Lett. 2000, 69, 309–312.
[CrossRef]
56.
Zou, H.; Hastie, T. Regularization and variable selection via the elastic net. J. R. Stat. Soc. Ser. B Stat. Methodol. 2005, 67, 301–320.
[CrossRef]
57.
Geurts, P.; Ernst, D.; Wehenkel, L. Extremely randomized trees. Mach. Learn. 2006, 63, 3–42. [CrossRef]
58.
Chen, T.; He, T.; Benesty, M.; Khotilovich, V.; Tang, Y.; Cho, H.; Chen, K.; Mitchell, R.; Cano, I.; Zhou, T.; et al. Xgboost: Extreme
Gradient Boosting. R Package Version 0.4-2. 2015, 1, 1–4.
59.
Friedman, J.H. Greedy function approximation: A gradient boosting machine. Ann. Stat. 2001, 29, 1189–1232. [CrossRef]
60.
Huber, P.J. Robust estimation of a location parameter. Ann. Math. Stat. 1964, 35, 73–101. [CrossRef]
60


---

Agronomy 2023, 13, 1003
61.
Zhang, M.-L.; Zhou, Z.-H. ML-KNN: A Lazy Learning Approach to Multi-Label Learning. Pattern Recognit. 2007, 40, 2038–2048.
[CrossRef]
62.
Durrant, S.D.; Bissell, J. Performance of kernel-based regression methods in the presence of outliers. J. Process Control 2010,
20, 959–967. [CrossRef]
63.
Efron, B.; Hastie, T.; Johnstone, I.; Tibshirani, R. Least angle regression. Ann. Stat. 2004, 32, 407–499. [CrossRef]
64.
Tibshirani, R. Regression shrinkage and selection via the lasso. J. R. Stat. Soc. Ser. B Stat. Methodol. 1996, 58, 267–288. [CrossRef]
65.
GuolinKe, Q.M.; Finley, T.; Wang, T.; Chen, W.; Ma, W.; Ye, Q.; Liu, T.-Y. Lightgbm: A Highly Efﬁcient Gradient Boosting Decision
Tree. Adv. Neural Inf. Process. Syst. 2017, 30, 52.
66.
Su, X.; Yan, X.; Tsai, C.-L. Linear Regression. Wiley Interdiscip. Rev. Comput. Stat. 2012, 4, 275–294. [CrossRef]
67.
Rumelhart, D.E.; Hinton, G.E.; Williams, R.J. Learning representations by back-propagating errors. Nature 1986, 323, 533–536.
[CrossRef]
68.
Tropp, J.A.; Gilbert, A.C. Signal Recovery from Random Measurements via Orthogonal Matching Pursuit. IEEE Trans. Inf. Theory
2007, 53, 4655–4666. [CrossRef]
69.
Crammer, K.; Dekel, O.; Keshet, J.; Shalev-Shwartz, S.; Singer, Y. Online passive-aggressive algorithms. J. Mach. Learn. Res. 2006,
7, 551–585.
70.
Breiman, L. Random forests. Mach. Learn. 2001, 45, 5–32. [CrossRef]
71.
Fischler, M.A.; Bolles, R.C. Random sample consensus: A paradigm for model ﬁtting with applications to image analysis and
automated cartography. Commun. ACM 1981, 24, 381–395. [CrossRef]
72.
Hoerl, A.E.; Kennard, R.W. Ridge regression: Biased estimation for nonorthogonal problems. Technometrics 1970, 12, 55–67.
[CrossRef]
73.
Drucker, H.; Burges, C.J.; Kaufman, L.; Smola, A.; Vapnik, V. Support Vector Regression Machines. Adv. Neural Inf. Process. Syst.
1996, 9, 155–161.
74.
Theil, H. A Rank-Invariant Method of Linear and Polynomial Regression Analysis. Indag. Math. 1950, 12, 173.
75.
Bolhar-Nordenkampf, H.R.; Long, S.P.; Baker, N.R.; Oquist, G.; Schreiber, U.L.E.G.; Lechner, E.G. Chlorophyll ﬂuorescence as a
probe of the photosynthetic competence of leaves in the ﬁeld: A review of current instrumentation. Funct. Ecol. 1989, 3, 497–514.
[CrossRef]
76.
Kalaji, H.M.; Schansker, G.; Brestic, M.; Bussotti, F.; Calatayud, A.; Ferroni, L. Frequently asked questions about chlorophyll
ﬂuorescence, the sequel. Photosynth. Res. 2017, 132, 13–66. [CrossRef] [PubMed]
77.
Acevedo, E.; Silva, P.; Silva, H. Wheat Growth and Physiology. Bread Wheat Improv. Prod. 2002, 30, 39–70.
78.
Shewry, P.R. Wheat. J. Exp. Bot. 2009, 60, 1537–1553. [CrossRef]
79.
Tilling, A.K.; O’Leary, G.J.; Ferwerda, J.G.; Jones, S.D.; Fitzgerald, G.J.; Rodriguez, D.; Belford, R. Remote Sensing of Nitrogen and
Water Stress in Wheat. Field Crops Res. 2007, 104, 77–85. [CrossRef]
80.
Guo, Y.; Chen, S.; Li, X.; Cunha, M.; Jayavelu, S.; Cammarano, D.; Fu, Y. Machine learning-based approaches for predicting SPAD
values of maize using multi-spectral images. Remote Sens. 2022, 14, 1337. [CrossRef]
81.
Zarco-Tejada, P.J.; Berni, J.A.; Suárez, L.; Sepulcre-Cantó, G.; Morales, F.; Miller, J.R. Imaging chlorophyll ﬂuorescence with an
airborne narrow-band multispectral camera for vegetation stress detection. Remote Sens. Environ. 2009, 113, 1262–1275. [CrossRef]
82.
Liu, Y.; Hatou, K.; Aihara, T.; Kurose, S.; Omasa, K. A robust vegetation index based on different UAV RGB images to estimate
SPAD values of naked barley leaves. Remote Sens. 2021, 13, 686. [CrossRef]
83.
Ahmad, S.; Kalra, A.; Stephen, H. Estimating soil moisture using remote sensing data: A machine learning approach. Adv. Water
Resour. 2010, 33, 69–80. [CrossRef]
84.
Korotcov, A.; Tkachenko, V.; Russo, D.P.; Ekins, S. Comparison of deep learning with multiple machine learning methods and
metrics using diverse drug discovery data sets. Mol. Pharmaceut. 2017, 14, 4462–4475. [CrossRef] [PubMed]
85.
Yuan, Y.; Wang, X.; Shi, M.; Wang, P. Performance comparison of RGB and multispectral vegetation indices based on machine
learning for estimating Hopea hainanensis SPAD values under different shade conditions. Front. Plant Sci. 2022, 13, 928953.
[CrossRef] [PubMed]
86.
Zhang, J. Multi-source remote sensing data fusion: Status and trends. Int. J. Image Data Fus. 2010, 1, 5–24. [CrossRef]
87.
Yang, L.; Shami, A. On hyperparameter optimization of machine learning algorithms: Theory and practice. Neurocomputing 2020,
415, 295–316. [CrossRef]
88.
Mittlböck, M. Calculating adjusted R2 measures for Poisson regression models. Comput. Meth. Prog. Biomed. 2002, 68, 205–214.
[CrossRef] [PubMed]
Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
61


---

Citation: Zheng, F.; Wang, X.; Ji, J.;
Ma, H.; Cui, H.; Shi, Y.; Zhao, S.
Synchronous Retrieval of LAI and
Cab from UAV Remote Sensing:
Development of Optimal Estimation
Inversion Framework. Agronomy
2023, 13, 1119. https://doi.org/
10.3390/agronomy13041119
Academic Editors: Jinling Zhao
and Chuanjian Wang
Received: 27 March 2023
Revised: 9 April 2023
Accepted: 12 April 2023
Published: 14 April 2023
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
Synchronous Retrieval of LAI and Cab from UAV Remote Sensing:
Development of Optimal Estimation Inversion Framework
Fengxun Zheng 1, Xiaofei Wang 1, Jiangtao Ji 1, Hao Ma 1,*, Hongwei Cui 1, Yi Shi 1 and Shaoshuai Zhao 2
1
College of Agricultural Equipment Engineering, Henan University of Science and Technology,
Luoyang 471023, China
2
Henan Modern Agricultural Big Data Industry Technology Research Institute Co., Ltd.,
Zhengzhou 450046, China
*
Correspondence: mahao@haust.edu.cn
Abstract: UAV (unmanned aerial vehicle) remote sensing provides the feasibility of high-throughput
phenotype nondestructive acquisition at the ﬁeld scale. However, accurate remote sensing of crop
physicochemical parameters from UAV optical measurements still needs to be further studied. For
this purpose, we put forward a crop phenotype inversion framework based on the optimal estimation
(OE) theory in this paper, originating from UAV low-altitude hyperspectral/multispectral data. The
newly developed uniﬁed linearized vector radiative transfer model (UNL-VRTM), combined with
the classical PROSAIL model, is used as the forward model, and the forward model was veriﬁed
by the wheat canopy reﬂectance data, collected using the FieldSpec Handheld in Qi County, Henan
Province. To test the self-consistency of the OE-based framework, we conducted forward simulations
for the UAV multispectral sensors (DJI P4 Multispectral) with different observation geometries and
aerosol loadings, and a total of 801 sets of validation data were obtained. In addition, parameter
sensitivity analysis and information content analysis were performed to determine the contribution
of crop parameters to the UAV measurements. Results showed that: (1) the forward model has a
strong coupling between vegetation canopy and atmosphere environment, and the modeling process
is reasonable. (2) The OE-based inversion framework can make full use of the available radiometric
spectral information and had good convergence and self-consistency. (3) The UAV multispectral
observations can support the synchronous retrieval of LAI (leaf area index) and Cab (chlorophyll a
and b content) based on the proposed algorithm. The proposed inversion framework is expected
to be a new way for phenotypic parameter extraction of crops in ﬁeld environments and had some
potential and feasibility for UAV remote sensing.
Keywords: crop population phenotype; optimal estimation inversion; unmanned aerial vehicle
(UAV); hyperspectral; multispectral
1. Introduction
Unmanned aerial vehicle (UAV) remote sensing has great potential in collecting
crop information [1,2]. Crop phenotype data can be retrieved from the hyperspectral or
multispectral sensors onboard UAVs. The phenotypic data can be further used for crop
breeding (seed screening, crop–environment interaction, etc.) [3–5] and ﬁeld management
(growth monitoring, yield estimation, pest and disease prediction, etc.) [6–8]. However,
it is still a great challenge to retrieve the crop physiological parameters from the optical
reﬂectance data [9].
For the inversion of crop parameters, currently, there are two main approaches: the
empirical model method and the physical model method [10,11].
The empirical method makes use of the crop-sensitive bands to construct spectral
indices [12–14]. Then, a regression model between phenotype parameters and spectral
indices can be established using a large number of measurements. Thus, the inversion
Agronomy 2023, 13, 1119. https://doi.org/10.3390/agronomy13041119
https://www.mdpi.com/journal/agronomy
62


---

Agronomy 2023, 13, 1119
accuracy of the empirical method mainly depends on the spectral indices and the number
of samples [15–17]. Since the spectral indices are usually constructed from measurements at
several wavelengths, these methods can hardly make use of all the observation information.
Moreover, the application of the empirical model approach is limited [18–20].
The physical model method builds a forward model from the solar radiation to the
crop canopy, and then to the sensor [21,22]. Then, crop parameters can be obtained by
ﬁnding the minimum of the cost function. The cost function is usually a multivariable
nonlinear function and mathematical tool, which is constructed by model simulation
results and actual measurements, as the Least Squares method can be used to solve the
cost function [23,24]. However, the iterative process requires repeated forward model
calculation, which is time-consuming, and prior constraints are also required to avoid
falling into local optimality [25,26]. Look-up Tables (LUTs) are widely used to replace
the real-time calculation of the forward model, which can greatly reduce the computation
load [27,28]. However, LUTs are not suitable for multiparameter inversion because the size
of the LUT grows exponentially with the number of parameters.
At present, the physical models are rare for the UAV remote sensing of crop pa-
rameters. The PROSAIL model, widely used to simulate canopy reﬂectance from crop
physicochemical and structural parameters, does not consider solar radiation and atmo-
spheric environment yet [29,30]. The typical atmospheric radiative transfer models, such
as 6SV (Second Simulation of a Satellite Signal in the Solar Spectrum—vector) [31], MOD-
TRAN (moderate-resolution atmospheric transmission) [32], RT3 (the polarized radiative
transfer) [33], and UNL-VRTM [34], can be used for UAV remote sensing. However, the
inputs of these models do not include the crop phenotype parameters. The 6SV provides a
Python interface for PROSAIL but does not have open-source code [35].
On the one hand, most of the physical models do not realize the radiation transmission
from the atmosphere to the vegetation canopy [16], and atmospheric correction is a separate
process that needs to be performed. On the other hand, previous studies on crop parameter
inversion have focused on the establishment of spectral index and LUTs [11,27], and there
is limited information on inversion methods to extract crop multiparameters synchronously.
Therefore, this study considers the atmospheric composition during the establishment of
the forward model and evaluates the contribution of crop parameters to the forward model.
In addition, we propose an optimal inversion framework for the synchronous retrieval
of crop phenotypic parameters to solve the multiparameter inversion problem. The main
objectives include the following: (1) to construct a forward model by coupling the PROSAIL
model and UNL-VRTM model; (2) to analyze the sensitivity and information content of
the model to crop parameters and to determine retrieved parameters; (3) to use optimal
estimation theory and other techniques to ﬁnd the minimum of the cost function; and (4) to
establish and validate the optimal inversion framework for the synchronous retrieval of
crop phenotypic parameters.
In Section 1, we introduced two main approaches currently for the inversion of crop
parameters and the research purpose of this paper. The components of our forward coupling
model are described in Section 2, and we present the method for the synchronous retrieval
of multiparameters in Section 3. In Section 4, we performed the parameter sensitivity
analysis and information content analysis to determine the contribution of parameters
to the model. In Section 5, we veriﬁed the accuracy of the forward model and tested the
consistency of the inversion framework used to retrieve LAI and Cab. The discussion and
conclusion are in Sections 6 and 7, respectively.
2. Modeling of UAV Observations
For UAV remote sensing, the observation contains the contribution of atmospheric
scattering, absorption, and canopy reﬂection. The measured surface reﬂectance can be
described by the following equation [36,37]:
Rλ(μs, μv, φ) = T↓
λRcrop(μs, μv, φ)T↑
λ
(1)
63


---

Agronomy 2023, 13, 1119
where μs and μv are the cosine of the solar zenith angle (SZA) and cosine of the viewing
zenith angle (VZA), respectively; φ refers to the relative azimuth angle; λ denotes the
wavelength; T represents the atmospheric transfer term, which describes the contribution
of atmospheric gases and aerosols. The superscripts ↓and ↑represent the direction of
downwelling and upwelling, respectively. For low-altitude observation, the effect of the
atmosphere on upward transmission can be ignored. Rcrop is the canopy reﬂectance of the
crop, which is determined by the growth stage and status of the crop.
2.1. Atmospheric Radiative Transfer
To calculate the downward radiation term T↓
λ, the UNL-VRTM model is adopted,
which is an open-source atmospheric radiative transfer model [38,39]. The inputs of UNL-
VRTM include the atmospheric parameters (pressure, altitude, temperature, etc.), aerosol
parameters (the aerosol optical depth, particle size distribution, and complex refractive
indices), and observation geometries (solar zenith angle, viewing zenith angle, and relative
azimuth angle). The outputs of UNL-VRTM include not only the Stokes vector but also their
sensitivities (Jacobians) with respect to aerosol and surface model parameters. However, the
UNL-VRTM‘s built-in surface model is the kernel-driven BRDF (Bi-directional Reﬂectance
Distribution Function) model, and none of the BRDF kernels contains the phenotypic
parameters of the crop. Therefore, the UNL-VRTM model cannot be used directly as a
forward model for crop parameter inversion. The main input parameters of the UNL-VRTM
model are given in Table 1.
Table 1. Main input parameters of the UNL-VRTM model.
Parameter Types
Parameter Symbols
Parameter Description
Unit
Geometry
SZA
Solar zenith angle
Degrees (◦)
VZA
Viewing zenith angle
Degrees (◦)
SAA
Solar azimuthal angle
Degrees (◦)
VAA
Viewing azimuthal angle
Degrees (◦)
Atmosphere
Atmospheric type
The meteorological and air density proﬁle
–
Pressure
Surface pressure
hPa
Altitude
Surface altitude
m
Aerosol
AOD
Aerosol optical depth
–
Ri
Complex refractive index of aerosol
–
Proﬁle
The vertical proﬁle of aerosol
–
PSD
Aerosol particle size distribution
–
Surface
Lambertian
Lambertian surface reﬂectance
–
BRDF
Surface bidirectional reﬂectance
–
Spectra
Wavelength
Central wavelength of spectral channel
nm
FWHM
Full width at half maximum of spectral channel
nm
2.2. Crop Canopy Reﬂectance
The classic PROSAIL model is adopted to describe the contribution of crop canopy
Rcrop. The PROSAIL model, a fusion of PROSPECT (leaf reﬂectance and transmittance)
and SAIL (plant canopy reﬂectance), is widely used for quantitative inversion of vegetation
parameters [40,41]. PROSAIL provides the calculation of the spectral and directional re-
ﬂectance of the plant canopy [42]. However, the application of PROSAIL for crop parameter
inversion requires reﬂectance after atmospheric correction. Traditionally, atmospheric
correction is a separate process before inversion, executed by radiative transfer models,
such as 6S and RT3. The inputs of the PROSAIL model and the range of parameters are
given in Table 2.
64


---

Agronomy 2023, 13, 1119
Table 2. Main input parameters of the PROSAIL model.
Model
Parameter
Symbols
Parameter Description
Common Value
Search Range
Unit
PROSPECT
N
Leaf structure parameter
1.3
1.2~2.8
–
Cab
Chlorophyll a and b content
50
20~70
μg·cm−2
Car
Carotenoids content
8
6~12
μg·cm−2
Cw
Equivalent water thickness
0.004
0.004~0.05
cm
Cm
Leaf mass per unit leaf area
0.012
0.003~0.027
g·cm−2
SAIL
LAI
Leaf area index
1.4
1~7
–
ALA
Average leaf angle
15
0~90
Degrees (◦)
Hspot
Hot spot
0.01
0.01~1.0
–
Psoil
Soil coefﬁcient
0.1
0.1~1.0
–
2.3. The Coupling Model for Crop Parameter Inversion
2.3.1. Coupling of Models
For modeling the UAV observations, we replace the built-in surface BRDF (Bidirec-
tional Reﬂectance Distribution Function) model in UNL-VRTM with the PROSAIL model.
Then, the process of atmospheric correction and the process from the biochemical content
to the spectral reﬂectance are integrated into a uniﬁed model. The coupling model can be
speciﬁcally described by the following equation:
Mλ(μs, μv, φ) = U

λ, μs, μv, φ, xair, P

xcrop

(2)
where M denotes the coupling model, U represents the UNL-VRTM model, and P refers to
the PROSAIL model.
The xair and xcrop represent the atmospheric and crop
parameters, respectively.
The diagram of the coupling model is shown in Figure 1. The inputs of the cou-
pling model include the crop physiological parameters, canopy structure parameters, and
atmospheric parameters. The output of the coupling model is the intensity of radiation.
/$,$/$
WZK^WdDŽĚĞů
^/>DŽĚĞů
WZK^/>DŽĚĞů
1&DE&Z
&P&DU
ŝŶƚĞŶƐŝƚǇŽĨƚŚĞ
ƌĂĚŝĂƚŝŽŶ
hE>ͲsZdDDŽĚĞů
JDVDHURVROVFORXGV
O
O
ȡ Ĳ 
Y
V


ǃ ǃ
ȝ
ȝ
φ
Y
V


ǃ ǃ
ȝ
ȝ
φ
WƌŽƐƉĞĐƚн^Ăŝů
ĐŽƵƉůŝŶŐ
WƌŽƐĂŝůнhE>Ͳ
sZdDĐŽƵƉůŝŶŐ
KƵƚƉƵƚƌĞƐƵůƚƐ
ŽƵƉůŝŶŐ
/ŶƉƵƚ
KƵƚƉƵƚ
Figure 1. Diagram of the coupling model (where μs and μv are cosine of solar zenith angle and cosine
of view zenith angle, respectively, and φ is relative azimuth angle.)
The downwelling radiation after gas absorption, Rayleigh scattering, and aerosol
scattering, simulated by UNL-VRTM, is shown in Figure 2, in which the assumption of
65


---

Agronomy 2023, 13, 1119
Lambertian surface is adopted, and the surface reﬂectance is set to 0.2. Moreover, urban
aerosol types are selected and different aerosol loadings, of which the AOD (Aerosol optical
depth) changes from 0.2 to 1.0, are considered.
Figure 2. Forward simulation of different atmospheric aerosols by UNL-VRTM.
It can be seen from Figure 2 that the radiation gradually increased with the increase
in AOD on the whole, mainly caused by aerosol scattering. However, the radiation is
nearly equal regardless of the AOD in the near-infrared bands (such as 1320–1410 nm and
1800–2200 nm). For the intensity of radiation, it is found that the contribution of AOD has
about a 3.0–20% difference with the increase in AOD, indicating that the value of AOD is
an important input variable of the UNL-VRTM model.
Based on the values listed in Table 2, the spectral reﬂectance between 400 nm and
2500 nm, simulated by the PROSAIL model and the coupling model, is shown in Figure 3.
Figure 3. The spectral reﬂectance simulated by PROSAIL and the coupling model.
From Figure 3, the reﬂectance of the coupling model is smaller than the vegetation
canopy reﬂectance simulated by the PROSAIL model at all spectral wavelengths. The de-
crease in reﬂectance at wavelengths larger than 750 nm is mainly due to aerosol absorption,
and in the blue spectrum (400–450 nm) it is because of the contribution of Rayleigh scatter-
ing. Taking into account solar radiation, the spectral reﬂectance near 1400 and 1900 nm was
equal to zero because incident and reﬂected energy are almost reduced by water vapor and
carbon dioxide, which indicated that the forward model has a strong coupling between
vegetation canopy and atmosphere environment.
66


---

Agronomy 2023, 13, 1119
2.3.2. Calculation of Jacobians
The outputs of UNL-VRTM provide the Jacobians of the measurements with respect
to the surface reﬂectance. However, in the inversion framework, the Jacobians of the
measurements with respect to the crop phenotype parameter (xcrop) are required. The
Jacobian matrix determines the direction of convergence and the step size when solving
the cost function [43]. According to the chain rule of derivative, the sensitivity transfer
process of the observation vector Y to the crop parameter xcrop is expressed by the following
equation [44–46]:
J =
∂Y
∂xcrop
= ∂U
∂P
∂P
∂xcrop
(3)
where ∂U
∂P is the Jacobian of the observation with respect to the canopy reﬂectance, and
∂P
∂xcrop is the Jacobian of the canopy reﬂectance with respect to the crop parameters, which
can be calculated by the ﬁnite difference method.
3. Method for the Synchronous Retrieval of LAI and Cab
Inversion is usually deﬁned as determining the state vector by observation vector. A
complex UAV observation system can be represented by the simple mathematical model
as follows:
Y = M(xa, xb) + ϵ
(4)
where Y denotes the UAV observation vector and M denotes the forward model. ϵ is an error
term including uncertainties in measurements and forward model. xa is the state vector that
contains crop parameters to be retrieved, and the choice of state vector depends on which
parameter contains more information in the observation data. xb represents other parameters.
The reverse solution of Equation (4) is the inversion process of crop parameters.
Assuming that the observed vector can constrain the solution of the above equation, then
theoretically xa can be obtained when Y is given. For the UAV observation vector, due to
insufﬁcient effective observation information, it is often difﬁcult to constrain the reverse
solution process of the above equation. The state vector xa is usually not unique, and we
can obtain a statistical estimate value of xa because of the error term ϵ.
Based on the optimal estimation theory, the inversion of crop parameters can be re-
garded as ﬁnding the minimum of the cost function. In most cases, it is an ill-posed problem
to ﬁnd the accurate value of the phenotypic parameters [47]. The a priori knowledge of
crop parameters should be introduced into the inversion as a constraint term. Then, the
cost function O(x) is composed of two terms: the measurement term and a priori constraint
term. M is always a nonlinear function for UAV remote sensing, thus solving the optimal
solution of Equation (4) needs multiple iterations. The corresponding cost function in the
p’th iteration of the state vector is expressed as follows [48,49].
O

xp
a

= 1
2[Y −Mp]TS−1
y [Y −Mp] + 1
2γ

xp
a −xpri
T
S−1
pri

xp
a −xpri

(5)
where M denotes the simulation results of the forward model at the p’th iteration. Sy is the
error covariance matrix, which indicates the measurement uncertainty. Lagrange multiplier
γ is a regularization parameter deﬁned following the work of Xu et al. [50]. xp
a represents
the state vector of the p’th iteration. xpri and Spri describe the a priori estimate and the error
covariance matrix of the state vector, respectively.
Generally, ﬁnding the minimum value of O(x) is a nonlinear problem and needs the
gradient vector of O(x), which can be further expressed as ∇
∇O

xp
a

= JTS−1
y [Y −Mp] + γS−1
pri

xp
a −xpri

(6)
where ∇refers to the gradient operator, and J denotes the Jacobian matrix.
67


---

Agronomy 2023, 13, 1119
Based on multiple iterations, the state vector at the p + 1′th iteration can be described as:
xp+1
a
= xp
a −αpHp∇O

xp
a
T
(7)
where H is the inverse matrix of the Hessian matrix constructed with successive gradient
vectors in the quasi-Newton method, and αp is the step factor of the iteration.
The ﬂow chart of the inversion framework is shown in Figure 4. The inputs of the in-
version framework include a priori knowledge (prior estimates, upper and lower bounds),
the cost function, and its gradient. Firstly, the observation vector Y consists of the hyper-
spectral or multispectral radiometric measurements carried by the UAV platform, and
the observation error covariance matrix Sy was constructed by a given observation error.
At the same time, the parameters to be retrieved and a priori estimates xpri should be
determined. The error covariance matrix Spri is constructed according to the uncertain-
ties of a priori estimation. After that, the cost function can be established according to
Equation (5). To ﬁnd the minimum value of O(x), the quasi-Newton method implemented
by the L-BFGS-B code was introduced. The L-BFGS-B algorithm is a highly effective tool in
bounded minimization problems [51,52]. Finally, the optimal estimation of the state vector
is considered to be found, if the following Equation (8) is satisﬁed. Otherwise, the state
vector continues to be updated until the termination condition is satisﬁed. In other words,
the crop parameters are retrieved.
			xp+1
a
−xp
a
			
2 ≤Threshold
(8)
where ∥∥2 denotes the L2 paradigm, and the superscript p refers to the p’th iteration.
<HV
VWDWHYHFWRU
xD
2WKHUSDUDPHWHUV
)RUZDUGPRGHO
3URVDLO81/9570
6LPXODWLRQYHFWRU M
-DFRELDQ0DWUL[ J
TXDVL1HZWRQ
PHWKRG
,QYHUVLRQUHVXOWV
%RXQGDU\
&RQGLWLRQV
1R
8SGDWHVWDWH
YHFWRU
$SULRULHVWLPDWLRQ
xSUL
HUURUFRYDULDQFHPDWUL[ 
SSUL
2EVHUYDWLRQYHFWRU
Y
HUURUFRYDULDQFHPDWUL[
S\
FRVWIXQFWLRQOx
JUDGLHQWYHFWRU׏Ox
:KHWKHUWKHFRQYHUJHQFHFRQGLWLRQ
LVVDWLVILHG
Figure 4. The optimization inversion ﬂow chart based on iteration.
4. Model Analysis for UAV Multispectral Measurements
4.1. The Sensitivity of the Model to Crop Parameters
The multispectral sensor is widely used in the agricultural ﬁeld because of its price
advantage. In this paper, the band settings of UAV (P4 Multispectral, SZ DJI Technology Co.,
Ltd., Shenzhen, China) were adopted, as a case study, for sensitivity analysis of the model
68


---

Agronomy 2023, 13, 1119
to crop parameters. The UAV is equipped with a multispectral camera with the central
wavelength of 450, 560, 650, 730, and 840 nm. The band settings of UAV multispectral
sensors are given in Table 3.
Table 3. The multispectral bands of UAV.
Band
Center Wavelength/nm
Bandwidth
Band1-Blue
450
16
Band2-Green
560
16
Band3-Red
650
16
Band4-RedEdge
730
16
Band5-NIR
840
26
Obviously, it is difﬁcult to obtain all the crop parameters from the limited channels
of the multispectral sensor. Thus, we must ﬁgure out exactly which parameter can be
retrieved. To solve this problem, ﬁrstly, we calculate the inﬂuence of each parameter change
on the model output reﬂectance. The simulation results are shown in Figure 5, in which
we assumed that the input parameters were independent in the coupling model. For each
of the parameters, the reﬂectance is calculated by ﬁxing other parameter values listed in
Tables 1 and 2.
(a)
(b) 
(c) 
(d) 
(e) 
(f) 


(g) 
(h) 
(i)  
Figure 5. Spectral response under different input parameter values. (a–d) are the different reﬂectance
changes of physicochemical parameters Cab, Cw, Cm and LAI, respectively. (e,f) are the difference
reﬂectance changes of structure parameter N and geometry parameter ALA, respectively. (g–i) are
the difference reﬂectance changes of parameters Car, Hspot and Psoil, respectively.
69


---

Agronomy 2023, 13, 1119
From Figure 5, we can see that the Cab yields a strong contribution to green band,
and a weak inﬂuence to red-edge band, and the reﬂectance gradually decreases with
the increase in Cab. It is due to the weak absorption of chlorophyll on the green band.
The Cw and Cm reﬂect the accumulation of water and dry matter during wheat growth,
respectively. However, the simulation shows that the sensor is insensitive to Cw in all the
channels, and the same is true for the Car parameter on the visible band. The changes of
Cm and LAI are well reﬂected in the reﬂectance of NIR band, while their contributions
are opposite. Parameters related to the structure or geometry, such as the (ALA), leaf
structural parameter (N), and Hspot, affect the measurement of all bands. Usually, these
parameters are considered as nonstate quantities, using an empirical value with a given
error during the inversion. The Psoil represents the proportion of bare soil and vegetation
cover; therefore, the increase in Psoil means the enhancement of contribution from the bare
soil surface. From Figure 5i, the reﬂectance of each band increases with the increase in Psoil,
since the reﬂectance of bare soil has little difference at each wavelength. These results were
consistent with the previous research [53–55].
4.2. Parameters Information Content Analysis
Furthermore, the information of each parameter contained in the multispectral ob-
servation is quantiﬁed using the degrees of freedom of the signal (DFS) [56]. The DFS
is deﬁned as the partial derivative of the posterior estimate values with respect to state
parameters and can be calculated by the following equation:
∂ˆx
∂x =

JTS−1
ObsJ + S−1
pri
−1
JTS−1
ObsJ
(9)
Ideally, the state vector can be completely determined by measurements, that is, all the
parameters can be obtained for observation data. In this case, the amount of information
for each parameter is equal to 1 and the sum of the information of all parameters is equal
to the number of parameters. However, subject to observation and systematic errors, the
DFS is always less than 1 for each parameter. Therefore, the signal degrees of freedom can
characterize the ability of observations and models to invert parameters. The closer the
parameter‘s DFS is to 1, the more adequate information the observation contains about
that parameter.
To study the contribution of the phenotypic parameters to observation, Figure 6a
shows the variation of all parameters information obtained by different wavelengths’ obser-
vation; in other words, the number of parameters can be retrieved from single wavelength
observation. In order to describe the observation capabilities of the P4 multispectral UAV,
we carried the forward simulation of multispectral bands. Finally, the DFS of each pa-
rameter is calculated according to the information content analysis method, as shown in
Figure 6b.
From Figure 6a, the total DFS of different wavelengths between 400 and 1200 nm is less
than 1, which indicated that the single-band observation has insufﬁcient retrieval ability
for multiple parameters. It is because the single band cannot obtain sufﬁcient information.
From Figure 6b, (1) the DFS of LAI, Cab, and N were 0.83, 0.71, and 0.58, respectively,
signiﬁcantly higher than Cm (DFS = 0.2). It indicated that the observation contains more
effective information on these parameters and can further be better extracted. (2) The
DFS of ALA, Car, and Psoil were lower than 0.2, indicating that these parameters are
difﬁcult to be retrieved by multispectral observation and can be used as a priori value in
the inversion framework.
70


---

Agronomy 2023, 13, 1119
 
(a) 
(b) 
Figure 6. The DFS of crop parameters: (a) the DFS of different wavelengths for all parameters and
(b) the DFS of ﬁve bands for each parameter.
4.3. Setting of State Vectors and Boundary Conditions
For crop phenotype parameters inversion, we assumed that the observation error does
not vary with wavelength and observation geometry in this paper. The state and nonstate
vectors of the crop phenotype parameters are composed of the following equations:

xa = [Cab, LAI]T
xb = [N, Car, Cw, Cm, ALA, hspot, psoil]T
(10)
The boundary range of the state vector determines the interval range for ﬁnding the
optimal solution. The prior estimation is based on the historical data statistics of the same
period of crop parameters. The values of the nonstate vector come from the empirical
values of the fertility period and sensitivity analysis results, which provide some auxiliary
constraints for the optimal solution. In this paper, the boundary conditions for the LAI
were (0.5, 7) and for Cab were (20, 70).
5. Results
5.1. Validation of the Forward Model
The study area is a national high-standard farmland of 5000 hm2 in Qixian County,
Henan Province (114.17◦E, 35.6◦N), where winter wheat was cultivated annually from
October to June, approximately. The region has a warm temperate humid monsoon climate
with warm and rainy summer and cold and dry winter. The measured data were derived
from the FieldSpec Handheld (a handheld geophysical spectrometer, Analytica Spectra
Devices, Inc., Boulder, CO, USA). The spectral range of the measuring instrument is
325~1075 nm, and the spectral resolution was 3 nm at wavelengths 325~700 nm. We
collected the test data on 4 March 2021 at about 12:00 when the solar light intensity was
stable and the weather was clear and cloudless. The measurement results can represent the
true reﬂectance of the vegetation canopy because the instrument is closer to the target and
less inﬂuenced by aerosols and water vapor. Figure 7 compares the results between the
simulated data at a solar zenith angle of 5◦and the measured data at a sampling test point.
71


---

Agronomy 2023, 13, 1119
 
Figure 7. Comparison of simulated values and ground truth values.
It can be seen from Figure 7 that the simulated values of band 3 and band 4 were
lower than the ground-measured values. However, the error between the measured and
simulated reﬂectance at the sampling point was within 2%. The results indicated that the
simulation of crop reﬂectance can be achieved by the coupled model from solar radiation
to vegetation, further reﬂecting that the forward modeling process is reasonable.
5.2. Retrieval Demonstration and Self-Consistency Tests
Self-consistency tests following the inversion framework are conducted. Firstly, for-
ward simulation datasets are obtained by the coupling model according to the bands of
P4 multispectral UAV. The input parameters varied by 10% themselves. The observation
geometries are adopted for the yearly solar altitude variation at mid-latitudes in the north-
ern hemisphere [57], in which the solar zenith angle varies from 10◦to 60◦, view zenith
angle and relative azimuth are both 0◦. Secondly, to simulate the measurement error, we
also added the 5% Gaussian noise to the simulation results. Finally, we obtained a total of
671 sets of validation data.
Figure 8a,b show the iterative process of apparent reflectance and the convergence of cost
function for Cab = 63, LAI = 1.3, and the solar zenith angle of 15◦in the optimized inversion.
The red solid line represents the measured results from the forward model simulation.
As shown in Figure 8a, the model simulated value gradually approaches the obser-
vations with the increase in iteration times, and the best ﬁt has been achieved through
the OE algorithm at the 14th iteration. The ﬁtting residual error is used to describe the
difference between the observation and simulated values. In Figure 8a, the residual error
of the last iteration is only 0.023%, and the average residual error of all simulated data is
0.3% after statistics. From Figure 8b, the cost function changes rapidly from the second to
the ﬁfth iteration and gradually approached a minimum value after the eighth iteration.
The minimum value is determined by the observation error and the error in the radiation
transfer and coupling process between the vegetation canopy and the atmosphere. After
statistics, the average iteration times of test datasets were about 14 when the cost function
reaches the minimum value. The details of the inversion process indicated that the optimal
estimation inversion algorithm can realize the dynamic adjustment of inversion parameters
and had good convergence in obtaining the retrieval results.
A comparison is summarized in Figure 9 between the inversion values reconstructed
from the optimized inversion framework and the true value used in the dataset. The
coefﬁcient of determination (R2) and root-mean-square error (RMSE) are used to verify the
consistency of the optimized algorithm. A larger R2 and a smaller RMSE indicate the higher
accuracy of the forward model and the better consistency of the inversion framework.
72


---

Agronomy 2023, 13, 1119
The retrieved Cab and LAI synchronously under different observation geometries were
compared to the true value as shown in Figure 9a,b.
 
 
(a) 
(b) 
Figure 8. Retrieval process demonstration: (a) the illustration of the iterative process for reﬂectance
based on the coupling model and (b) the description of the convergence process for the cost function.
 
 
(a) 
(b) 
Figure 9. Validation of the Cab and LAI with the OE-iteration method: (a) validation of the Cab with
the OE-iteration method against the true value under different observation geometries and (b) vali-
dation of the LAI with the OE-iteration method against the true value under different observation
geometries. The blue solid line, dashed line, and orange solid line are the 1:1 line, error line, and
ﬁt line, respectively. The error lines of (a,b) are E = x ± 0.02x ± 0.08 and E = x ± 0.08x ± 0.08. The
statistics of the linear ﬁtting result, including slope, intercept, R2, and RMSE, are listed in the upper
left corner of each scatter plot.
As seen in Figure 9a, the R2 value for Cab was 0.9999, while the RMSE was 0.1007,
which indicated that the Cab had good retrieval results. Similarly, the veriﬁcation results of
LAI were consistent with Cab. Meanwhile, it is worth noting that the slopes of the ﬁt lines
were all close to 1. With the variation of solar zenith angle, the error lines of Cab and LAI
were within E = x ± 0.02x ± 0.08 and E = x ± 0.08x ± 0.08, respectively. The error line is
73
