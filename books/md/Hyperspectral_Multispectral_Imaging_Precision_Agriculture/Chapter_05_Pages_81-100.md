# Pages 81-100

*Source: Hyperspectral & Multispectral Imaging for PA, pages 81-100*

Agronomy 2023, 13, 1119
deﬁned as a correlation range between the true value and the inversion value. The results
showed the ﬁnal model retrieval values were in good agreement with the real values.
Moreover, for the validation of the inﬂuence of different aerosol loads on the inversion
results, another case was also performed. The viewing geometries, including solar zenith
angle, view zenith angle, and relative azimuth angle, were 65◦, 0◦, and 120◦, respectively.
The state parameters varied by 50% themselves, with different aerosol AOD from 0.1 to 1.0,
a total of 130 datasets are obtained. Figure 10a,b show the scatterplots between the retrieval
results and the true value under different AODs.
 
 
(a) 
(b) 
Figure 10. Validation of the Cab and LAI with the OE-iteration method: (a) validation of the Cab
with the OE-iteration method against the true value under different AODs and (b) validation of the
LAI with the OE-iteration method against the true value under different AODs. The blue solid line,
dashed line, and orange solid line are the 1:1 line, error line, and ﬁt line, respectively. The error lines
of (a,b) are E = x ± 0.04x ± 0.08.and E = x ± 0.14x ± 0.08. The statistics of the linear ﬁtting result,
including slope, intercept, R2, and RMSE, are listed in the upper left corner of each scatter plot.
As seen in Figure 10a, the R2 value and RMSE for Cab were 0.9998 and 0.205, which
indicated the uncertainty of the retrieved Cab increased weakly with the varying aerosol
loading compared with Figure 9a. It can be seen from Figure 10b that the retrieved LAI
value is lower than the true value when the LAI is larger than 6. However, the validation
results were almost similar to Figure 9a,b, with the R2 values all larger than 0.99. The results
indicated that the developed inversion framework showed good performance regardless of
the varied aerosol-loading situation.
6. Discussion
The PROSAIL model is sensitive to crop parameters that have been well documented
in previous studies [21,40], and UAV-observed reﬂectance data can in turn promote LAI
and Cab retrieval. Nevertheless, solar radiation and atmospheric environment information
from UAV observation in physical models cannot be considered in general. Therefore,
the forward model by replacing the built-in surface BRDF model in UNL-VRTM with the
PROSAIL model was established in this study, which was calculated based on the optimal
estimation inversion framework to obtain crop parameters retrieved. The advantage of the
forward model is to achieve atmospheric correction during the radiation transfer process
and save the costs in human resources, materials, and time. As a result, compared with the
measured data collected by the FieldSpec Handheld, the physical transmission model from
solar radiation to the crop canopy, and then to the sensor is used as the UAV observation
system. Moreover, crop multiparameters retrieved from current inversion approaches
cannot be estimated synchronously. Such as LUTs and machine learning algorithms are not
74


---

Agronomy 2023, 13, 1119
suitable for multiparameter inversion [11,27]. Therefore, an optimal estimation inversion
algorithm from UAV remote sensing data was proposed, and we can obtain a statistical
estimate value of the state vector based on optimal estimation theory. The advantage of the
proposed inversion algorithm is that it can extract crop LAI and Cab synchronously from
UAV observation.
Based on the optimal estimation theory, we can ﬁnd the best solution in the continu-
ous state space. Theoretically, the inversion accuracy of crop parameters by the optimal
estimation method is higher than LUTs [58]. However, the optimal estimation algorithm
requires calculating forward transmission timely and achieves multiple iterations. Thus, it
took a lot of time to complete the inversion. After statistics, the average iteration times of
test datasets were about 14. We also need to improve the computational efﬁciency of the
inversion algorithm with a larger amount of data.
From the calculation process of the cost function and its gradient vector, it can be
seen that our optimal algorithm is related to a priori constraints and the observation data.
The algorithm test was carried out based on simulated data in our inversion framework.
Although we added noise to the simulated data, the uncertainty of the actual observation
data is more complex than the simulated data in fact. The accuracy of the inversion
result not only is affected by the uncertainty of observation data, but also depends on
prior constraint values (including nonstate parameters value, the initial value of the state
parameters, and their boundary conditions). The prior values are derived from historical
data statistics of the same period of crop parameters. Reasonable prior estimates and error
assumptions can constrain the inversion results to a relatively optimal range and further
speed up the iterative computation. Furthermore, we need to optimize the parameter of the
measured data and prior constraints and carry out the inversion veriﬁcation of the actual
observation data.
7. Conclusions
In this study, we used a physical model to establish a multiparameter inversion
framework for crop phenotypes based on optimal estimation inversion theory. Firstly, we
uniﬁed PROSAIL and UNL-VRTM models to achieve synchronous atmospheric correction.
Secondly, multiple phenotypic parameters inversion framework was established based
on the optimized estimation method with prior constraints. Then, the contribution of
parameters to the model was obtained by parameter sensitivity analysis, and the parameters
to be retrieved were determined according to the information content analysis method.
Finally, the optimized estimation inversion framework self-consistency test was performed,
and the model inversion values were validated against the true values under different
observation geometries and aerosol loadings. The results showed that the coefﬁcients
of determination (R2) between the inversion values and the true values were above 0.99,
indicating that UAV multispectral observations can support the inversion of LAI and Cab.
It also indicated that the inversion framework can make full use of the available radiation
spectral information and has good stability. The ﬁndings from this study suggest that
our proposed forward model has a strong coupling between vegetation reﬂectance and
atmosphere. Moreover, there were good convergence and consistency for the inversion
framework in obtaining inversion LAI and Cab. The optimal inversion framework for the
synchronous retrieval of crop phenotypic parameters is expected to be performed on actual
observation data in the future and can be applied to the monitoring of crop parameters in
the ﬁeld environment.
Author Contributions: Conceptualization, F.Z., J.J. and H.M.; methodology, F.Z. and X.W.; validation,
F.Z. and X.W.; formal analysis, F.Z. and J.J.; investigation, F.Z. and X.W.; resources, F.Z., X.W. and S.Z.;
data curation, F.Z. and X.W.; writing—original draft preparation, F.Z.; writing—review and editing,
F.Z., X.W. and H.C.; supervision, Y.S.; project administration, H.C., Y.S. and J.J.; funding acquisition,
J.J. and H.M. All authors have read and agreed to the published version of the manuscript.
75


---

Agronomy 2023, 13, 1119
Funding: This research was funded by the Key specialized research and development breakthrough
in Henan province (No. 222102110105; No. 222102110215); Major science and technology project of
Henan Province (No. 221100110800); the Key Scientiﬁc Research Projects of Colleges and Universities
in Henan Province (No. 21A416003).
Data Availability Statement: Not applicable.
Acknowledgments: We are very grateful to Jun Wang and Xiaoguang Xu for the UNL-VRTM
radiative transfer code. The data and Fortran codes used for the forward simulations are available on
the UNL-VRTM website (http://www.unl-vrtm.org, accessed on 23 March 2021). We acknowledge
the L-BFGS-B software package developed by Ciyou Zhu, Jorge Nocedal, and Richard Byrd.
Conﬂicts of Interest: The authors declare no conﬂict of interest.
References
1.
Yang, G.J.; Liu, J.G.; Zhao, C.J.; Li, Z.H.; Huang, Y.B.; Yu, H.Y.; Xu, B.; Yang, X.D.; Zhu, D.M.; Zhang, X.Y.; et al. Unmanned
aerial vehicle remote sensing for ﬁeld-based crop phenotyping: Current status and perspectives. Front. Plant Sci. 2017, 8, 1111.
[CrossRef] [PubMed]
2.
Zhang, H.D.; Wang, L.Q.; Tian, T.; Yin, J.H. A review of unmanned aerial vehicle low-altitude remote sensing (uav-lars) use in
agricultural monitoring in China. Remote Sens. 2021, 13, 1221. [CrossRef]
3.
Tattaris, M.; Reynolds, M.P.; Chapman, S.C. A direct comparison of remote sensing approaches for high-throughput phenotyping
in plant breeding. Front. Plant Sci. 2016, 7, 1131. [CrossRef]
4.
Haghighattalab, A.; Perez, L.G.; Mondal, S.; Singh, D.; Schinstock, D.; Rutkoski, J.; Ortiz-Monasterio, I.; Singh, R.P.; Goodin, D.;
Poland, J. Application of unmanned aerial systems for high throughput phenotyping of large wheat breeding nurseries. Plant
Methods 2016, 12, 35. [CrossRef] [PubMed]
5.
Gracia-Romero, A.; Kefauver, S.C.; Fernandez-Gallego, J.A.; Vergara-Diaz, O.; Nieto-Taladriz, M.T.; Araus, J.L. UAV and ground
image-based phenotyping: A proof of concept with durum wheat. Remote Sens. 2019, 11, 1244. [CrossRef]
6.
Tao, H.L.; Feng, H.K.; Xu, L.J.; Miao, M.K.; Long, H.L.; Yue, J.B.; Li, Z.H.; Yang, G.J.; Yang, X.D.; Fan, L.L. Estimation of crop
growth parameters using UAV-based hyperspectral remote sensing data. Sensors 2020, 20, 1296. [CrossRef]
7.
Feng, A.J.; Zhou, J.F.; Vories, E.D.; Sudduth, K.A.; Zhang, M.N. Yield estimation in cotton using UAV-based multi-sensor imagery.
Biosyst. Eng. 2020, 193, 101–114. [CrossRef]
8.
Ma, C.Y.; Liu, M.X.; Ding, F.; Li, C.C.; Cui, Y.Q.; Chen, W.N.; Wang, Y.L. Wheat growth monitoring and yield estimation based on
remote sensing data assimilation into the SAFY crop growth model. Sci. Rep. 2022, 12, 5473. [CrossRef]
9.
Velusamy, P.; Rajendran, S.; Mahendran, R.K.; Naseer, S.; Shaﬁq, M.; Choi, J.G. Unmanned aerial vehicles (UAV) in precision
agriculture: Applications and challenges. Energies 2022, 15, 217. [CrossRef]
10.
Liu, K.; Zhou, Q.B.; Wu, W.B.; Tian, X.; Tang, H.J. Estimating the crop leaf area index using hyperspectral remote sensing. J. Integr.
Agric. 2016, 15, 475–491. [CrossRef]
11.
Darvishzadeh, R.; Atzberger, C.; Skidmore, A.; Schlerf, M. Mapping grassland leaf area index with airborne hyperspectral
imagery: A comparison study of statistical approaches and inversion of radiative transfer models. ISPRS J. Photogramm. Remote
Sens. 2011, 66, 894–906. [CrossRef]
12.
Liang, L.; Huang, T.; Di, L.P.; Geng, D.; Di, G.; Yan, J.; Wang, S.G.; Wang, L.J.; Li, L.; Chen, B.Q.; et al. Inﬂuence of different
bandwidths on LAI estimation using vegetation indices. IEEE J. Sel. Top. Appl. Earth Obs. Remote Sens. 2020, 13, 1494–1502.
[CrossRef]
13.
Viña, A.; Gitelson, A.A.; Nguy-Robertson, A.L.; Peng, Y. Comparison of different vegetation indices for the remote assessment of
green leaf area index of crops. Remote Sens. Environ. 2011, 115, 3468–3478. [CrossRef]
14.
Yu, K.; Lenz-Wiedemann, V.; Chen, X.P.; Bareth, G. Estimating leaf chlorophyll of barley at different growth stages using spectral
indices to reduce soil background and canopy structure effects. ISPRS J. Photogramm. Remote Sens. 2014, 97, 58–77. [CrossRef]
15.
Lin, H.; Liang, L.; Zhang, L.P.; Du, P.J. Wheat leaf area index inversion with hyperspectral remote sensing based on support
vector regression algorithm. Trans. Chin. Soc. Agric. Eng. 2013, 29, 139–146.
16.
Liang, L.; Di, L.P.; Zhang, L.P.; Deng, M.X.; Qin, Z.H.; Zhao, S.H.; Lin, H. Estimation of crop LAI using hyperspectral vegetation
indices and a hybrid inversion method. Remote Sens. Environ. 2015, 165, 123–134. [CrossRef]
17.
Verrelst, J.; Muñoz, J.; Alonso, L.; Delegido, J.; Rivera, J.P.; Camps-Valls, G.; Moreno, J. Machine learning regression algorithms for
biophysical parameter retrieval: Opportunities for sentinel-2 and -3. Remote Sens. Environ. 2012, 118, 127–139. [CrossRef]
18.
Lu, X.P.; Wang, X.X.; Zhang, X.J.; Wang, J.; Yang, Z.N. Winter wheat leaf area index inversion by the genetic algorithms neural
network model based on SAR data. Int. J. Digit. Earth 2022, 15, 362–380. [CrossRef]
19.
Saddik, A.; Latif, R.; Elhoseny, M.; El Ouardi, A. Real-time evaluation of different indexes in precision agriculture using a
heterogeneous embedded system. Sustain. Comput. Inform. Syst. 2021, 30, 100506. [CrossRef]
20.
Saddik, A.; Latif, R.; El Ouardi, A.; Alghamdi, M.I.; Elhoseny, M. Improving Sustainable Vegetation Indices Processing on
Low-Cost Architectures. Sustainability 2022, 14, 2521. [CrossRef]
76


---

Agronomy 2023, 13, 1119
21.
Duan, S.B.; Li, Z.L.; Wu, H.; Tang, B.H.; Ma, L.L.; Zhao, E.Y.; Li, C.R. Inversion of the PROSAIL model to estimate leaf area index
of maize, potato, and sunﬂower ﬁelds from unmanned aerial vehicle hyperspectral data. Int. J. Appl. Earth Obs. Geoinf. 2014,
26, 12–20. [CrossRef]
22.
Upreti, D.; Huang, W.J.; Kong, W.P.; Pascucci, S.; Pignatti, S.; Zhou, X.F.; Ye, H.C.; Casa, R. A comparison of hybrid machine
learning algorithms for the retrieval of wheat biophysical variables from sentinel-2. Remote Sens. 2019, 11, 481. [CrossRef]
23.
Rivera, J.P.; Verrelst, J.; Leonenko, G.; Moreno, J. Multiple cost functions and regularization options for improved retrieval of leaf
chlorophyll content and LAI through Inversion of the PROSAIL Model. Remote Sens. 2013, 5, 3280–3304. [CrossRef]
24.
He, W.; Yang, H.; Pan, J.J.; Xu, P.P. Exploring Optimal Design of Look-Up Table for PROSAIL Model Inversion with Multi-Angle
MODIS Data. In Proceedings of the Land Surface Remote Sensing, Kyoto, Japan, 21 November 2012; SPIE: Bellingham, WA, USA,
2012; Volume 8524, pp. 327–339.
25.
Richter, K.; Hank, T.B.; Vuolo, F.; Mauser, W.; D’Urso, G. Optimal exploitation of the sentinel-2 spectral capabilities for crop leaf
area index mapping. Remote Sens. 2012, 4, 561–582. [CrossRef]
26.
Sun, J.; Wang, L.; Shi, S.; Li, Z.H.; Yang, J.; Gong, W.; Wang, S.Q.; Tagesson, T. Leaf pigment retrieval using the PROSAIL model:
Inﬂuence of uncertainty in prior canopy-structure information. Crop J. 2022, 10, 1251–1263. [CrossRef]
27.
Miraglio, T.; Adeline, K.; Huesca, M.; Ustin, S.; Briottet, X. Joint use of PROSAIL and DART for fast LUT building: Application to
gap fraction and leaf biochemistry estimations over sparse oak stands. Remote Sens. 2020, 12, 2925. [CrossRef]
28.
Darvishzadeh, R.; Matkan, A.A.; Ahangar, A.D. Inversion of a radiative transfer model for estimation of rice canopy chlorophyll
content using a lookup-table approach. IEEE J. Sel. Top. Appl. Earth Obs. Remote Sens. 2012, 5, 1222–1230. [CrossRef]
29.
Sun, B.; Wang, C.F.; Yang, C.H.; Xu, B.D.; Zhou, G.S.; Li, X.Y.; Xie, J.; Xu, S.J.; Liu, B.; Zhang, J.; et al. Retrieval of rapeseed leaf area
index using the PROSAIL model with canopy coverage derived from UAV images as a correction parameter. Int. J. Appl. Earth
Obs. Geoinf. 2021, 102, 102373. [CrossRef]
30.
Berger, K.; Atzberger, C.; Danner, M.; D’Urso, G.; Mauser, W.; Vuolo, F.; Hank, T. Evaluation of the PROSAIL model capabilities
for future hyperspectral model environments: A review study. Remote Sens. 2018, 10, 85. [CrossRef]
31.
Bassani, C.; Sterckx, S. Calibration of satellite low radiance by AERONET-OC products and 6SV model. Remote Sens. 2021, 13, 781.
[CrossRef]
32.
Rosas, J.; Houborg, R.; McCabe, M.F. Sensitivity of Landsat 8 surface temperature estimates to atmospheric proﬁle data: A study
using MODTRAN in dryland irrigated systems. Remote Sens. 2017, 9, 988. [CrossRef]
33.
Shang, H.; Chen, L.; Breon, F.M.; Letu, H.; Li, S.; Wang, Z.; Su, L. Impact of cloud horizontal inhomogeneity and directional
sampling on the retrieval of cloud droplet size by the POLDER instrument. Atmos. Meas. Tech. 2015, 8, 4931–4945. [CrossRef]
34.
Zheng, F.X. Aerosol Multi-Parameter Optimal Retrieval from Multi-Angle Polarization Satellite Data; University of Chinese Academy
of Sciences: Beijing, China, 2019.
35.
Gómez-Dans, J.L.; Lewis, P.E.; Disney, M. Efﬁcient emulation of radiative transfer codes using gaussian processes and application
to land surface parameter inferences. Remote Sens. 2016, 8, 119. [CrossRef]
36.
Mishchenko, M.I.; Travis, L.D.; Lacis, A.A. Scattering, Absorption, and Emission of Light by Small Particles; Cambridge University
Press: Cambridge, UK, 2002.
37.
Kaufman, Y.J.; Tanré, D.; Gordon, H.R.; Nakajima, T.; Lenoble, J.; Frouin, R.; Grassl, H.; Herman, B.M.; King, M.D.; Teillet, P.M.
Passive remote sensing of tropospheric aerosol and atmospheric correction for the aerosol effect. J. Geophys. Res. Atmos. 1997,
102, 16815–16830. [CrossRef]
38.
Hou, W.; Li, Z.; Wang, J.; Xu, X.; Goloub, P.; Qie, L. Improving remote sensing of aerosol microphysical properties by near-infrared
polarimetric measurements over vegetated land: Information content analysis. J. Geophys. Res. Atmos. 2018, 123, 2215–2243.
[CrossRef]
39.
Wang, J.; Xu, X.G.; Ding, S.G.; Zeng, J.; Spurr, R.; Liu, X.; Chance, K.; Mishchenko, M. A numerical testbed for remote sensing of
aerosols, and its demonstration for evaluating retrieval synergy from a geostationary satellite constellation of GEO-CAPE and
GOES-R. J. Quant. Spectrosc. Radiat. Transf. 2014, 146, 510–528. [CrossRef]
40.
Adeluyi, O.; Harris, A.; Verrelst, J.; Foster, T.; Clay, G.D. Estimating the phenological dynamics of irrigated rice leaf area index
using the combination of PROSAIL and gaussian process regression. Int. J. Appl. Earth Obs. Geoinf. 2021, 102, 102454. [CrossRef]
41.
Jacquemoud, S.; Verhoef, W.; Baret, F.; Bacour, C.; Zarco-Tejada, P.J.; Asner, G.P.; François, C.; Ustin, S.L. PROSPECT+SAIL models:
A review of use for vegetation characterization. Remote Sens. Environ. 2009, 113, S56–S66. [CrossRef]
42.
Tripathi, R.; Sahoo, R.N.; Sehgal, V.K.; Tomar, R.K.; Chakraborty, D.; Nagarajan, S. Inversion of PROSAIL model for retrieval of
plant biophysical parameters. J. Indian Soc. Remote Sens. 2012, 40, 19–28. [CrossRef]
43.
Hou, W.; Wang, J.; Xu, X.; Reid, J.S.; Han, D. An algorithm for hyperspectral remote sensing of aerosols: 1. Development of
theoretical framework. J. Quant. Spectrosc. Radiat. Transf. 2016, 178 (Suppl. C), 400–415. [CrossRef]
44.
Zheng, F.X.; Li, Z.Q.; Hou, W.Z.; Qie, L.L.; Zhang, C. Aerosol retrieval study from multiangle polarimetric satellite data based on
optimal estimation method. J. Appl. Remote Sens. 2020, 14, 014516. [CrossRef]
45.
Zheng, F.X.; Hou, W.Z.; Li, Z.Q. Improvement of Aerosol Fine Mode Fraction Retrieval from Skylight Measurements by Degree of
Linear Polarization: Information Content Analysis. In Proceedings of the AOPC 2020: Optical Spectroscopy and Imaging; and
Biomedical Optics, Beijing, China, 5 November 2020; SPIE: Bellingham, WA, USA, 2020; Volume 11566, p. 1156602.
46.
Spurr, R.; Wang, J.; Zeng, J.; Mishchenko, M.I. Linearized T-matrix and Mie scattering computations. J. Quant. Spectrosc. Radiat.
Transf. 2012, 113, 425–439. [CrossRef]
77


---

Agronomy 2023, 13, 1119
47.
Combal, B.; Baret, F.; Weiss, M.; Trubuil, A.; Macé, D.; Pragnère, A.; Myneni, R.; Knyazikhin, Y.; Wang, L. Retrieval of canopy
biophysical variables from bidirectional reﬂectance. Remote Sens. Environ. 2003, 84, 1–15. [CrossRef]
48.
Dubovik, O.; Herman, M.; Holdak, A.; Lapyonok, T.; Tanré, D.; Deuzé, J.L.; Ducos, F.; Sinyuk, A.; Lopatin, A. Statistically
optimized inversion algorithm for enhanced retrieval of aerosol properties from spectral multi-angle polarimetric satellite
observations. Atmos. Meas. Tech. 2011, 4, 975–1018. [CrossRef]
49.
Wu, L.; Hasekamp, O.; Van Diedenhoven, B.; Cairns, B. Aerosol retrieval from multiangle, multispectral photopolarimetric
measurements: Importance of spectral range and angular resolution. Atmos. Meas. Tech. 2015, 8, 2625–2638. [CrossRef]
50.
Xu, X.G.; Wang, J. Retrieval of aerosol microphysical properties from AERONET photopolarimetric measurements: 1. Information
content analysis. J. Geophys. Res. Atmos. 2015, 120, 7059–7078. [CrossRef]
51.
Byrd, R.H.; Lu, P.H.; Nocedal, J.; Zhu, C.Y. A limited memory algorithm for bound constrained optimization. SIAM J. Sci. Comput.
1995, 16, 1190–1208. [CrossRef]
52.
Xiao, Y.H.; Zhang, H.C. Modiﬁed subspace limited memory BFGS algorithm for large-scale bound constrained optimization.
J. Comput. Appl. Math. 2008, 222, 429–439. [CrossRef]
53.
Su, W.; Wu, J.Y.; Wang, X.S.; Xie, Z.X.; Zhang, Y.; Tao, W.C.; Jin, T. Retrieving corn canopy leaf area index based on sentinel-2
image and PROSAIL model parameter calibration. Spectrosc. Spectr. Anal. 2021, 41, 1891–1897.
54.
Jia, J.Q. Study on the Inversion Method of Leaf Area Index of Summer Maize at Different Growth Stages Based on GF-2 Satellite.
Northwest University: Kirkland, WA, USA, 2018.
55.
Wan, L.; Zhang, J.F.; Dong, X.Y.; Du, X.Y.; Zhu, J.P.; Sun, D.W.; Liu, Y.F.; He, Y.; Cen, H.Y. Unmanned aerial vehicle-based ﬁeld
phenotyping of crop biomass using growth traits retrieved from PROSAIL model. Comput. Electron. Agric. 2021, 187, 106304.
[CrossRef]
56.
Hou, W.Z.; Wang, J.; Xu, X.G.; Reid, J.S. An algorithm for hyperspectral remote sensing of aerosols: 2. Information content
analysis for aerosol parameters and principal components of surface spectra. J. Quant. Spectrosc. Radiat. Transf. 2017, 192 (Suppl.
C), 14–29. [CrossRef]
57.
Wang, G.A.; Mi, H.T.; Deng, T.H.; Li, Y.N.; Li, L.X. Calculation of the change range of the sun high angle and the azimuth of
sunrise and sunset in one year. Meteorol. Environ. Sci. 2007, 30, 161–164.
58.
Jeong, U.; Kim, J.; Ahn, C.; Torres, O.; Liu, X.; Bhartia, P.K.; Spurr, R.J.; Haffner, D.; Chance, K.; Holben, B.N. An optimal-
estimation-based aerosol retrieval algorithm using OMI near-UV observations. Atmos. Chem. Phys. 2016, 16, 177–193. [CrossRef]
Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
78


---

Citation: Zhao, J.; Li, Z.; Lei, Y.;
Huang, L. Application of UAV RGB
Images and Improved PSPNet
Network to the Identiﬁcation of
Wheat Lodging Areas. Agronomy
2023, 13, 1309. https://doi.org/
10.3390/agronomy13051309
Academic Editor: Yanbo Huang
Received: 13 March 2023
Revised: 27 April 2023
Accepted: 5 May 2023
Published: 6 May 2023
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
Application of UAV RGB Images and Improved PSPNet
Network to the Identiﬁcation of Wheat Lodging Areas
Jinling Zhao 1, Zheng Li 2, Yu Lei 1,* and Linsheng Huang 1
1
National Engineering Research Center for Analysis and Application of Agro-Ecological Big Data, Anhui
University, Hefei 230601, China
2
School of Electronic and Information Engineering, Anhui University, Hefei 230601, China
*
Correspondence: leiyu@ahu.edu.cn
Abstract: As one of the main disasters that limit the formation of wheat yield and affect the quality of
wheat, lodging poses a great threat to safety production. Therefore, an improved PSPNet (Pyramid
Scene Parsing Network) integrating the Normalization-based Attention Module (NAM) (NAM-
PSPNet) was applied to the high-deﬁnition UAV RGB images of wheat lodging areas at the grain-
ﬁlling stage and maturity stage with the height of 20 m and 40 m. First, based on the PSPNet network,
the lightweight neural network MobileNetV2 was used to replace ResNet as the feature extraction
backbone network. The deep separable convolution was used to replace the standard convolution
to reduce the amount of model parameters and calculations and then improve the extraction speed.
Secondly, the pyramid pool structure of multi-dimensional feature fusion was constructed to obtain
more detailed features of UAV images and improve accuracy. Then, the extracted feature map was
processed by the NAM to identify the less signiﬁcant features and compress the model to reduce the
calculation. The U-Net, SegNet and DeepLabv3+ were selected as the comparison models. The results
show that the extraction effect at the height of 20 m and the maturity stage is the best. For the NAM-
PSPNet, the MPA (Mean Pixel Accuracy), MIoU (Mean Intersection over Union), Precision, Accuracy
and Recall is, respectively, 89.32%, 89.32%, 94.95%, 94.30% and 95.43% which are signiﬁcantly better
than the comparison models. It is concluded that NAM-PSPNet has better extraction performance for
wheat lodging areas which can provide the decisionmaking basis for severity estimation, yield loss
assessment, agricultural operation, etc.
Keywords: unmanned aerial vehicle; wheat lodging areas; PSPNet; deep learning; normalization-
based attention module
1. Introduction
Wheat is one of the most important food crops and plays a vital role in determining
global food security. In 2017, the global wheat output was 753 million tons, and the planting
area was 221 million hectares. With the growth of the global population, the wheat output
needs to increase by more than 70% by 2050 to ensure food security [1]. As one of the three
major food crops in the world, wheat is an important source of phytochemicals, such as
starch, protein, vitamins, and dietary ﬁber [2]. Lodging is a problem in wheat production
which limits grain yield for a long time [3]. The use of plant growth regulators can to
some extent prevent wheat lodging but natural factors, such as sudden strong winds, frost,
pests, and diseases as well as human factors, such as improper fertilization, can also cause
wheat lodging which can affect wheat yield and quality. A large number of stem lodging
destroyed the normal canopy structure of crops, resulting in the degradation of crop canopy,
and the reduction of photosynthetic activity and mechanized harvesting efﬁciency led to the
loss of grain yield. Therefore, accurately extracting the lodging areas after wheat lodging
has important signiﬁcance for wheat variety screening, yield loss assessment, and guidance
for agricultural insurance.
Agronomy 2023, 13, 1309. https://doi.org/10.3390/agronomy13051309
https://www.mdpi.com/journal/agronomy
79


---

Agronomy 2023, 13, 1309
In addition, based on the lodging areas, farmers can be guided to take timely reme-
dial measures to minimize losses. The traditional lodging monitoring method requires
investigators to use rulers, GPS, and other tools to conduct ﬁeld investigations to obtain in-
formation about the location and area of the lodging crops. The efﬁciency is low, especially
for irregular lodging areas, which cannot be accurately measured. Traditional methods
of identifying the wheat lodging areas and location rely heavily on the ground manual
measurement evaluation and random sampling [4], the agricultural management person-
nel are required to conduct measurement and sampling analysis in the ﬁeld to quantify
the percentage of lodging and the severity of lodging. Generally, it is necessary to carry
out preliminary disaster assessment, comprehensive investigation, and review sampling
assessment to complete the assessment of the degree of crop lodging damage. The larger
the soil area involved, the longer the time required [5], unable to meet the actual needs of
large-scale land collapse disaster assessment [6], and in the process of artiﬁcial evaluation,
wheat cannot be replanted, and even in the process of ﬁeld measurement, it may cause
secondary damage to crops. In addition, the wheat lodging area is manually demarcated
by agricultural management personnel which is highly subjective and often controversial.
With the rapid development of remote sensing technology, advanced technologies, such as
satellite remote sensing and unmanned aerial vehicle remote sensing, are more and more
widely used in crop phenotype monitoring [7]. Remote sensing technology can quickly
obtain image information and spatial information of large-scale farmland and has been
widely used in crop lodging monitoring in recent years [8]. Researchers used satellite
remote sensing data as data source, combined with machine learning and depth school
algorithm to extract crop lodging areas. Dai et al. [9] used the multi-parameter information
in Sentinel-1SAR image and ﬁeld lodging samples to identify rice lodging caused by heavy
rainfall and strong wind and constructed a decision tree model to extract the rice lodging
area. The results showed that the overall accuracy of extracting the lodging rice area
was 84.38%; Sun et al. [10] carried out experiments using Sentine-2A satellite images and
proposed a remote sensing winter wheat extraction method based on medium-resolution
image object-oriented and in-depth learning which proved the feasibility and effectiveness
of object-oriented classiﬁcation method in extracting winter wheat planting area, and the
precision of this method reached 93.1%. In order to realize deep learning and large-scale
monitoring of wheat lodging, Tang et al. [11] proposed a semantic segmentation network
model called pyramid transposed convolution network (PTCNet). Using GF-2 (Gaofen 2)
satellite data as the data source, the intersection of F1 score of PTCNet and wheat lodging
extraction reached 85.31% and 74.38%, respectively, which is superior to SegNet, FPN and
other networks.
In recent years, with the development of UAV (Unmanned Aerial Vehicle) remote
sensing technology, it has been widely used in precision agriculture because of its conve-
nient operation, low cost, fast speed, high spatial and temporal resolution and the ability to
observe in a large area. With its advantages of ﬂexible operation, adjustable ﬂight height
and low cost, UAVs can obtain high-frequency, multi-altitude and high-precision image
data and play an important role in wheat lodging monitoring and evaluation. At present,
the monitoring and extraction of wheat lodging areas are mostly based on single growth
stage or single-height UAV images, and the multi-scale and multi-temporal features of
multi-height and multi-growth period images are not fully integrated which limits the fur-
ther improvement of extraction accuracy. The emergence of new remote sensing technology
based on unmanned aerial vehicle platform has been favored by remote sensing workers,
and agricultural workers are more hopeful about its application prospects of agricultural
remote sensing [12]. UAV remote sensing has made some achievements in the ﬁeld of
intelligent agriculture. In order to improve the accuracy of lodging recognition under
complex ﬁeld conditions, Guan et al. [13] selected maize ﬁelds with different growth stages
as the study area used UAV to obtain maize images, established the data set of lodging and
non-lodging and proposed an effective and fast feature screening method (AIC method).
After feature screening, BLRC (binary logical regression classiﬁcation), MLC (Maximum
80


---

Agronomy 2023, 13, 1309
Likelihood Classiﬁcation) and RFC (Random Forest Classiﬁcation) distinguish lodging and
non-lodging maize based on the selected features. The results show that the proposed
screening method has a good extraction effect. Zhang et al. [14] applied nitrogen fertilizer
at different levels to induce different lodging conditions in the wheat ﬁeld and used UAV to
obtain RGB and multispectral images of different wheat growth stages. Based on these two
types of images, a new method combining migration learning and DeepLabv3+ network is
proposed to extract the lodging areas of different wheat growth stages and obtain better
extraction results. In order to explore the evaluation of maize lodging disaster, Zheng
et al. [15] used the full convolution segmentation network of deep learning technology to
extract the maize lodging area, and the score of the network test set reached more than 90%.
Mardanisamani et al. [16] proposed a DCNN network for lodging classiﬁcation using rape
and wheat. Through migration learning, the classic deep learning network was used to
pre-train the lodging model of crops. The ﬁnal training results were compared with VGG,
AlexNet, ResNet and other networks. The results showed that the proposed network was
more suitable for lodging classiﬁcation. Yang et al. [17] proposed a mobile U-Net model
that combines lightweight neural network with depth separable convolution and U-Net
model to overcome the problems of low wheat recognition accuracy and poor real-time
performance, using UAV to obtain RGB images to build data sets. The proposed model
is superior to FCN and U-Net classic network in segmentation accuracy and processing
speed. Varela et al. [18] collected time series multispectral UAV imagery and compared
the performance of 2D-CNN and 3D-CNN architectures to estimate lodging detection and
severity in sorghum. The result shows that integration of spatial and spectral features with
3D-CNN architecture is helpful to improve assessment of lodging severity.
However, most of the current research focuses on the remote sensing image of a single
crop growth period or a single height. In order to dynamically monitor the wheat lodging
areas and explore the impact of the depth learning network in a multi-dimensional way,
this research collects the UAV-based RGB images of wheat lodging areas of two growth
periods and ﬂight heights as the data source, and makes three improvements on the basis
of the Pyramid Scene Parsing Network (PSPNet) network and NAM (Normalization-based
Attention Module): (1) Fusing the lightweight neural network and introducing the residual
connection; (2) Constructing a pyramid pool structure of multi-dimensional feature fusion;
and (3) Introducing the NAM attention module. The extraction performance of NAM-
PSPNet network for wheat lodging areas are comparatively analyzed and discussed.
2. Materials and Methods
2.1. Study Area
The research area is located in Guohe Farm, Lujiang County, Hefei City, Anhui
Province. It is located in the middle of Anhui Province, between the Yangtze River and
Huaihe River, and the west wing of the Yangtze River Delta, between 30◦56′–32◦33′ N,
116◦40′–117◦58′ E (Figure 1). It is in the subtropical warm monsoon climate zone. The
annual climate characteristics are: four distinct seasons, mild climate, moderate rainfall,
annual average rainfall of 992 mm, average temperature of 13–20 ◦C, suitable for wheat
growth. Wheat is one of the main crops planted in this area. The wheat variety (Ningmai
13) was sown in October 2020 and belongs to the winter wheat. In addition to basic culti-
vation, it also carries out management in the process of wheat growth, such as weeding,
fertilization, pest control, etc.
81


---

Agronomy 2023, 13, 1309
Figure 1. Geographical location of Guohe Farm, Lujiang County, Hefei City, Anhui Province, China.
2.2. Data Acquisition and Preprocessing
(1)
Acquisition of UAV images. The wheat lodging was collected at the wheat grain-ﬁlling
stage on 4 May 2021 and the mature stage on 24 May 2021. The ﬂight platform is
DJI Phantom 4 pro, and the image acquisition equipment is shown in Figure 2. The
onboard RGB sensor, including red, green and blue bands, captures images with red,
blue and green spectral channels with a resolution of 5472 × 3648 pixels. The ﬂight
altitude of UAV is set to 20 m and 40 m. Before the UAV ﬂight, the DJI GS Pro software
was used to plan the route, ﬁrst select the ﬂight area of the farm, set the ﬂight altitude
of 20 m and 40 m, the ﬂight speed of 2 m/s and 4 m/s, the heading overlap of 85%,
the side overlap of 85% and the shooting mode is set to take photos at equal time
intervals. After all parameters are set, the UAV wheat data will be obtained. The day
of shooting is sunny and breezy which meets the requirements of UAV ﬂight and
remote sensing data acquisition.
ȱ
Figure 2. The picture of DJI Phantom 4 pro for collecting UAV images.
(2)
Data annotation. The obtained UAV wheat image during the grain-ﬁlling period
includes two kinds of data at the height of 20 m and 40 m, and the size of the original
wheat lodging image collected is 5472 × 3648 and 8049 × 5486, respectively. Due to
hardware constraints and adaptation to subsequent deep learning training, the images
are uniformly cropped to the same size. The obtained UAV image has high spatial
82


---

Agronomy 2023, 13, 1309
accuracy and can clearly see the lodging information of wheat. Therefore, Expert
Visual Interpretation (EVI) is selected to obtain the landmark data of real lodging
areas. LabelMe [19] is selected as the annotation software to manually label the data
which is an open annotation tool created by MIT Computer Science and Artiﬁcial
Intelligence Laboratory (MIT CSAIL). It is a JavaScript annotation tool for online
image annotation. Compared with traditional image annotation tools, its advantage
is that we can use it anywhere. In addition, it can also help label images without
installing or copying large data sets in the computer. According to this software,
real ground lodging information can be obtained. The lodging areas were marked in
LabelMe to generate a JSON ﬁle which was then converted to a PNG format image
for deep learning network training preparation. As shown in Figure 3, the red areas
represent the lodging areas and the black represents the non-lodging areas.
Figure 3.
(a) Original map and label map of wheat during grain-ﬁlling period of 20 m UAV,
(b) Original map and label map of wheat during grain-ﬁlling period of 40 m UAV, (c) Original
map and label map of mature wheat of 20 m UAV, (d) Original map and label map of mature wheat
of 40 m UAV.
3. Methodology
3.1. Technical Workﬂow
The ﬂow chart of the research method for extraction of wheat lodging area is shown in
Figure 4. First, UAV-based RGB images of wheat lodging areas at different growth stages
and ﬂight heights are collected. Secondly, the VOC format dataset was produced. Then, the
UAV data are trained by using the NAM-PSPNet network and traditional split network
83


---

Agronomy 2023, 13, 1309
method; Finally, the lodging areas of wheat were extracted, and the results were compared
and analyzed with the U-net, SegNet and DeeplabV3+.
ȱ
Figure 4. Technical roadmap of the study.
3.2. NAM Attention Module
NAM is based on the standardized attention module which is an efficient and lightweight
attention mechanism. It adopts the same integration mode as the Convolutional Block
Attention Module (CBAM) [20] and redesigns the channel and spatial attention sub-module,
mainly to improve efﬁciency by suppressing less signiﬁcant features. Recognition of
less signiﬁcant features is the key compressing the model, thus reducing the amount of
computation. The NAM [21] module uses the weight factor to improve the attention
mechanism, uses the scale factor of the batch to standardize, uses the standard deviation to
express the importance of the weight and identiﬁes the less signiﬁcant features. The NAM
structure diagram is shown in Figure 5.
Figure 5. Structure of NAM attention module.
3.3. Structure of the NAM-PSPNet
PSPNet was proposed by Zhao et al. [22] to develop global context information through
context aggregation based on different regions. In this paper, taking the PSPNet network
framework as the main body, the following improvements are made as shown in Figure 6:
84


---

Agronomy 2023, 13, 1309
ȱ
Figure 6. Structure diagram of the NAM-PSPNet network.
(1)
The lightweight neural network MobileNetV2 is used to replace ResNet as the feature
extraction backbone network, MobileNetV2 is used as the backbone feature extraction
network and the deep separable convolution is used to replace the standard convolu-
tion. That is, the deep separable convolution with a step of one is used at the beginning
and end of the feature extraction network, and the deep separable convolution with a
step of 2 is used for three consecutive times in the middle layer. Reduce the amount of
model parameters and calculation and improve the segmentation speed. The residual
connection is introduced to extract the features that may be ignored by the original
PSPNet.
(2)
Construct a pyramid pool structure of multi-dimensional feature fusion. Using the
method of U-Net [23] multi-dimensional feature cascade for reference, the multi-scale
feature is further extracted.
(3)
Add the NAM attention module to recognize the less obvious features, so as to
compress the model, reduce the calculation and improve the segmentation accuracy.
4. Training of NAM-PSPNet and Evaluation Metrics
4.1. Image-Label Datasets
Establish the data set of wheat lodging for dynamic monitoring of wheat lodging
area and the dataset of the impact of different scales on wheat lodging area extraction:
First of all, the wheat images taken by UAV are screened, and the images with the same
proportion of wheat lodging and no lodging, the images without image distortion caused
by the interference of natural factors during the acquisition process, and the images with
moderate exposure and good image quality are screened; Secondly, in order to more
effectively increase the diversity of the data set, improve the robustness of the segmentation
model and avoid the over-ﬁtting phenomenon of the model due to insufﬁcient data volume
in the training process, the expansion of the data set for each group of image data is realized
through the expansion methods of ﬂipping, rotating, brightness and contrast enhancement;
Then, the original image of the UAV and the corresponding tag image are clipped using
the sliding window method, and the size of each sliding window is set to 256 × 256; that is,
the size of the ﬁnal training image is 256 pixels × 256 pixels; Finally, the original map and
label map of the UAV at the height of 20 m and 40 m in the wheat grain-ﬁlling stage and
mature stage are made into a VOC format dataset. The data is divided into training sets
and test sets according to the ratio of 7:3, and the training set is divided into training and
training veriﬁcation parts according to the ratio of 8:2. Store the randomly selected data set
85


---

Agronomy 2023, 13, 1309
with the corresponding proportion in the ImageSets folder as a txt ﬁle, store the original
image data and label data in the JPEGImages and SegmentationClass folders, respectively.
4.2. Model Training
The model training is based on the Windows10 operating system. The selected pro-
gramming language is Python 3.9 programming language. At the same time, the Python
in-depth learning framework is adopted, and TensorFlow is used as the back end. It
runs under the Intel Xeon Gold 6248R processor, 192Gb memory, NVIDIA Quadro P4000
graphics card and GPU (CUDA 10.0) environment. The NAM-PSPNet model is trained
to determine the parameters in the training process and initialize the parameters of the
NAM-PSPNe model. The images and labels of the training set of UAV wheat image data of
different growth periods and different heights are input into the NAM-PSPNe model, and
ﬁnally the wheat lodging area is predicted. The parameters of all models in the training
paper are shown in Table 1.
Table 1. Network model training parameter conﬁguration.
Parameter
Value
Batch_size
32
Learning_rate
5 × 10−3
Input_shape
256 × 256
Num_classes
2
Epoch
150
The LOSS used in training consists of two parts: Cross Entropy Loss and Dice Loss.
Cross Entropy Loss is the common cross entropy loss. It is used when the semantic
segmentation platform uses Softmax to classify pixels. Dice loss takes the evaluation index
of semantic segmentation as the loss. Dice coefﬁcient is a set similarity measurement
function which is usually used to calculate the similarity of two samples, and the value
range is within the scope of [0, 1].
The calculation formula is expressed as:
s = 2|X∩Y|
|X| + |Y|
(1)
where X and Y represent the predicted result and the true result, respectively, and the Dice
coefﬁcient is the product of the predicted result and the true result plus two, divided by
the predicted result plus the true result. Its value is between zero and one. The larger the
predicted result is, the greater the coincidence between the predicted result and the actual
result is. The bigger the Dice coefﬁcient is, the better. If it is a loss, the smaller the better; so
make Dice loss = 1 −Dice, you can use loss as the loss of semantic segmentation.
4.3. Evaluation Metrics
The evaluation indicators of wheat lodging area extraction used here are the MPA
(Mean Pixel Accuracy), MIoU (Mean Intersection over Union), Accuracy, Precision and
Recall. The extraction results of wheat lodging can be divided into TP is the lodging
feature of correct detection, TN is the non-lodging feature of correct detection, FP is the
non-lodging feature of false detection as lodging feature and FN is the lodging feature of
wheat that is false detection as non-lodging feature.
MPA is the average value of the ratio of correctly classiﬁed pixel points and all pixel
points in the two categories of lodging and non-lodging.
MPA =
1
k + 1 ×
k
∑
i=0
pii
k
∑
j=0
pij
(2)
86


---

Agronomy 2023, 13, 1309
where k represents the number of categories, pii represents the number of pixels that are
correctly classiﬁed and pij represents the number of pixels that belong to class i but are
predicted to be class j.
MIoU calculates the intersection ratio between the real lodging of the tag and the
lodging predicted by the system.
MIoU =
1
k + 1
k
∑
i=0
TP
TP + FN + FP
(3)
where k represents the number of categories. The MIoU reﬂects the coincidence degree
between the predicted image and the real image. The closer the ratio is, the higher the
degree of coincidence is and the higher the quality of semantic segmentation is.
Accuracy is used to evaluate the global accuracy of the model.
Accuracy =
TP + TN
TP + TN + FP + FN
(4)
Precision represents the proportion of the number of pixels correctly extracted as the
wheat lodging area in the image to be tested.
Precision =
TP
TP + FP
(5)
Recall is the proportion of all wheat pixels in the test set that are correctly recognized
as wheat lodging area pixels.
Recall =
TP
TP + FN
(6)
4.4. Comparison Models
In order to dynamically monitor the wheat lodging area and analyze the extraction of
wheat lodging area from different scale data, the data sets of 20 m grain-ﬁlling wheat, 20 m
mature wheat, 40 m grain-ﬁlling wheat and 40 m mature wheat were input into the network
training. U-Net, SegNet and DeepLabv3+ are classic models in semantic segmentation
networks. These three models were selected as comparative experimental models. At the
end of the model training, the optimal training weight is obtained to predict the wheat
lodging area.
5. Results and Discussion
In order to dynamically monitor the lodging status of wheat, the wheat lodging area
was extracted from the UAV images of the 20 m wheat grain ﬁlling stage and the mature
stage. The four extraction models of U-Net, SegNet, DeepLabv3+ and NAM-PSPNet are
used. The four deep-learning network models all use the training set, veriﬁcation set and
test set made of the same wheat ﬁeld lodging data. The results obtained are shown in
Table 2, showing the wheat lodging extraction results of different deep learning networks.
Table 2. Extraction effect evaluation.
Approach
Growth Period
MPA (%)
MioU (%)
Accuracy (%)
Precision (%)
Recall (%)
U-Net
Grain-ﬁlling
84.19
72.91
89.95
84.46
79.52
Maturity
90.79
83.81
91.60
91.58
92.77
SegNet
Grain-ﬁlling
81.88
71.25
85.33
82.48
76.83
Maturity
83.84
72.70
89.29
83.22
77.59
DeepLabv3+
Grain-ﬁlling
88.87
81.81
91.66
85.36
80.55
Maturity
91.44
84.07
92.01
86.43
81.40
NAM-PSPNet
Grain-ﬁlling
93.73
88.96
94.12
93.78
94.82
Maturity
94.62
89.32
94.95
94.30
95.43
87


---

Agronomy 2023, 13, 1309
It can be seen from the table that the MPA and MIoU values of U-Net reached 84.19%
and 72.91%, respectively, the MPA and MIoU values of SegNet reached 81.88% and 71.25%.
The MPA and MIoU values of DeepLabv3+ reached 88.87% and 81.81%, and the MPA and
MIoU values of NAM-PSPNet reached 93.73% and 88.96%, respectively, in the extraction
of wheat lodging areas using the four deep learning models. The NAM-PSPNet network
is superior to the other three networks in the extraction of lodging data during the grout-
ing period and also shows better results in the accuracy, precision and recall evaluation
indicators. The extraction effect obtained by inputting the data of wheat maturity into the
network training can be obtained. Because the lodging of wheat at maturity is easier to
distinguish and the lodging texture feature is easier to predict by network learning, the
data extraction result of wheat maturity is better than that of the data at grain-ﬁlling stage.
The extraction results of wheat lodging data at different growth stages show that the
extraction effect of wheat lodging at the mature stage is better than that at the grain-ﬁlling
stage. In order to explore the extraction of multi-scale wheat lodging areas in different
spatial dimensions, the data of UAV wheat heights of 20 m and 40 m are used as input. The
effects of different spatial scales on the extraction of wheat lodging were discussed using
the data of mature wheat at two heights. Different deep learning networks are trained, and
MPA and MIoU are used as evaluation indicators. The results are shown in Table 3.
Table 3. Evaluation and comparison among the NAM-PSPNet and other methods.
Flight Altitude
Evaluation Metrics
U-Net
SegNet
DeepLabv3+
NAM-PSPNet
20 m
MPA (%)
90.79
81.88
91.44
94.62
MIoU (%)
83.81
71.25
84.07
89.32
40 m
MPA (%)
89.65
83.49
89.81
94.35
MIoU (%)
82.64
72.19
81.18
88.96
The four deep-learning models can be used to extract the lodging of wheat at different
heights. It can be seen that the extraction effect of the lodging data of the 20 m wheat
UAV is better than that of the 40 m wheat UAV. Therefore, the lodging area prediction is
performed for the 20 m mature UAV data, and the lodging area prediction diagram is shown
in Figure 7. It can be seen from the prediction diagram that the edges of some prediction
results in the U-Net network prediction diagram are too angular; The prediction results of
the SegNet network, although the overall results are in good agreement with the label chart,
have some prediction errors and less prediction; The prediction results of DeepLabv3+
network also have some wrong predictions and few predictions; The prediction results of
NAM-PSPNet network are closest to the sample label data. By comparison and analysis, it
can be concluded that NAM-PSPNet is superior to the other three networks in the extraction
of the lodging area of UAV wheat data at different heights.
The analysis above demonstrates that wheat is more susceptible to damage during
the process from the grain-ﬁlling stage to the maturity stage. Extracting information on
the overwhelmed areas of wheat during this stage can provide a dynamic understanding
of the overall damage situation which can offer timely warnings to local farmers, reduce
their losses, ensure food security and be of great signiﬁcance for guiding agricultural insur-
ance. Using UAV images of different scales to extract fallen wheat areas and integrating
multi-scale and multi-temporal characteristics of different heights and fertility stages, this
provides relevant experience for the development of smart agriculture.
To evaluate the effectiveness of the proposed method in this paper, we compared the
wheat inversion region extraction results of the original PSPNet and NAM-PSPNet using
mature wheat at 20 m and 40 m heights as the dataset for this experiment. The experimental
results are presented in Table 4.
88


---

Agronomy 2023, 13, 1309
Figure 7. UAV wheat original map, label map and network prediction map.
Table 4. Evaluation and comparison between PSPNet and NAM-PSPNet.
Flight Altitude
Evaluation Metrics
PSPNet
NAM-PSPNet
20 m
MPA (%)
92.15
94.62
MIoU (%)
85.33
89.32
40 m
MPA (%)
92.07
94.35
MIoU (%)
85.28
88.96
Based on the experimental results, it is evident that PSPNet achieved an MPA of 92.15%
and an MIoU of 85.33% in the extraction of wheat inversion region at 20 m maturity which
were 2.47% and 3.99% lower than those of NAM-PSPNet, respectively. Similarly, in the
extraction of wheat inversion region at 40 m maturity, PSPNet achieved an MPA and MIoU
of 92.07% and 85.28%, respectively, which were 2.28% and 3.68% lower than those of NAM-
PSPNet. These ﬁndings demonstrate the effectiveness and superiority of NAM-PSPNet
in wheat inversion region extraction. In our study, the UAV-based RGB images of wheat
lodging areas at different growth stages and heights are used as the research object. Based
on the NAM-PSPNet model, a better extraction effect is obtained for wheat lodging areas.
Compared with the Ref. [4], which uses an improved U-Net network for rice lodging area
extraction from UAV RGB and multi-spectral images, although better extraction results
are obtained, multiple heights and growth stages of images are not integrated, limiting
the accuracy improvement. The Ref. [14] combined transfer learning with DeepLabv3+ to
extract wheat lodging, but the accuracy still needs improvement compared to our study.
The proposed method in this study provides a relevant reference for the agricultural UAV
remote sensing ﬁeld and offers a related experience for those engaged in remote sensing
image processing.
6. Conclusions
The application prospect of UAV low altitude remote sensing in intelligent agriculture
is very broad. Extraction of the wheat lodging areas via UAV-based RGB images is also one
89


---

Agronomy 2023, 13, 1309
of the most critical research topics in agricultural remote sensing research. With the change
of wheat growth period, the extraction of wheat lodging area can show the change of wheat
lodging trend to agricultural technicians in time, so that agricultural technicians can take
remedial measures in time and reduce losses. In this paper, DJI Phantom 4 pro is used to
obtain the RGB images of UAV wheat at the height of 20 m and 40 m at the grain-ﬁlling
stage and maturity stage and to produce the UAV wheat lodging data sets at different
growth stages and different heights. In our study, the NAM-PSPNet network is proposed to
monitor the dynamic wheat lodging areas, and the images of wheat lodging area extracted
from different scale data is also discussed. It can be seen from the comparison experiment
that the extraction effect of the proposed model is better, and the evaluation index is better
than other comparison algorithms. In the experimental design, the acquired data sets have
errors in the process of manual annotation. Future research should explore the networks
with stronger network fault tolerance and the use of semi-supervised methods to improve
extraction accuracy and deal with more complex application scenarios.
Author Contributions: Y.L. and L.H. conceived and designed the experiments; J.Z. and Z.L. per-
formed the experiments; J.Z. analyzed the data; J.Z., Z.L., Y.L. and L.H. wrote the paper. All authors
have read and agreed to the published version of the manuscript.
Funding: This research was funded by the Industry–University Collaborative Education Project of
Ministry of Education (220606353282640), Provincial Quality Engineering Project of Anhui Provin-
cial Department of Education (2021jyxm0060), Natural Science Foundation of Anhui Province
(2008085MF184), National Natural Science Foundation of China (31971789) and Science and Technol-
ogy Major Project of Anhui Province (202003a06020016).
Data Availability Statement: Not applicable.
Conﬂicts of Interest: The authors declare no conﬂict of interest.
References
1.
Zhang, H.-J.; Li, T.; Liu, H.-W.; Mai, C.-Y.; Yu, G.-J.; Li, H.-L.; Yu, L.-Q.; Meng, L.-Z.; Jian, D.-W.; Yang, L.; et al. Genetic progress in
stem lodging resistance of the dominant wheat cultivars adapted to Yellow-Huai River Valleys winter wheat zone in China since
1964. J. Integr. Agric. 2020, 19, 438–448. [CrossRef]
2.
Shewry, P.R.; Hey, S.J. The contribution of wheat to human diet and health. Food Energy Secur. 2015, 4, 178–202. [CrossRef]
[PubMed]
3.
Shah, L.; Yahya, M.; Shah, S.M.A.; Nadeem, M.; Ali, A.; Ali, A.; Wang, J.; Riaz, M.W.; Rehman, S.; Wu, W.; et al. Improving
lodging resistance: Using wheat and rice as classical examples. Int. J. Mol. Sci. 2019, 20, 4211. [CrossRef] [PubMed]
4.
Zhao, X.; Yuan, Y.; Song, M.; Ding, Y.; Lin, F.; Liang, D.; Zhang, D. Use of unmanned aerial vehicle imagery and deep learning
unet to extract rice lodging. Sensors 2019, 19, 3859. [CrossRef] [PubMed]
5.
Yang, M.D.; Boubin, J.G.; Tsai, H.P.; Tseng, H.H.; Hsu, Y.C.; Stewart, C.C. Adaptive autonomous UAV scouting for rice lodging
assessment using edge computing with deep learning EDANet. Comput. Electron. Agric. 2020, 179, 105817. [CrossRef]
6.
Liu, T.; Li, R.; Zhong, X.; Jiang, M.; Jin, X.; Zhou, P.; Liu, S.; Sun, C.; Guo, W. Estimates of rice lodging using indices derived from
UAV visible and thermal infrared images. Agric. For. Meteorol. 2018, 252, 144–154. [CrossRef]
7.
Burkart, A.; Aasen, H.; Alonso, L.; Menz, G.; Bareth, G.; Rascher, U. Angular dependency of hyperspectral measurements over
wheat characterized by a novel UAV based goniometer. Remote Sens. 2015, 7, 725–746. [CrossRef]
8.
Li, Z.; Chen, Z.; Ren, G.; Li, Z.; Wang, X. Estimation of maize lodging area based on Worldview-2 image. Trans. Chin. Soc. Agric.
Eng. 2016, 32, 1–5.
9.
Dai, X.; Chen, S.; Jia, K.; Jiang, H.; Sun, Y.; Li, D.; Zheng, Q.; Huang, J. A decision-tree approach to identifying paddy rice lodging
with multiple pieces of polarization information derived from Sentinel-1. Remote Sens. 2022, 15, 240. [CrossRef]
10.
Sun, Y.; Liu, P.; Zhang, Y.; Song, C.; Zhang, D.; Ma, X. Extraction of winter wheat planting area in Weifang based on Sentinel-2A
remote sensing image. J. Chin. Agric. Mech. 2022, 43, 98–105.
11.
Tang, Z.; Sun, Y.; Wan, G.; Zhang, K.; Shi, H.; Zhao, Y.; Chen, S.; Zhang, X. Winter wheat lodging area extraction using deep
learning with GaoFen-2 satellite imagery. Remote Sens. 2022, 14, 4887. [CrossRef]
12.
Gao, L.; Yang, G.; Yu, H.; Xu, B.; Zhao, X.; Dong, J.; Ma, Y. Winter Wheat Leaf Area Index Retrieval Based on UAV Hyperspectral
Remote Sensing. Trans. Chin. Soc. Agric. Eng. 2016, 32, 113–120.
13.
Tang, Z.; Sun, Y.; Wan, G.; Zhang, K.; Shi, H.; Zhao, Y.; Chen, S.; Zhang, X. A quantitative monitoring method for determining
Maize lodging in different growth stages. Remote Sens. 2020, 12, 3149.
14.
Zhang, D.; Ding, Y.; Chen, P.; Zhang, X.; Pan, Z.; Liang, D. Automatic extraction of wheat lodging area based on transfer learning
method and deeplabv3+ network. Comput. Electron. Agric. 2020, 179, 105845. [CrossRef]
90


---

Agronomy 2023, 13, 1309
15.
Zheng, E.G.; Tian, Y.F.; Chen, T. Region extraction of corn lodging in UAV images based on deep learning. J. Henan Agric. Sci.
2018, 47, 155–160.
16.
Mardanisamani, S.; Maleki, F.; Kassani, S.H.; Rajapaksa, S.; Duddu, H.; Wang, M.; Shirtliffe, S.; Ryu, S.; Josuttes, A.; Zhang, T.;
et al. Crop lodging prediction from UAV-acquired images of wheat and canola using a DCNN augmented with handcrafted
texture features. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops, Long
Beach, CA, USA, 16–20 June 2019.
17.
Yang, B.; Zhu, Y.; Zhou, S. Accurate wheat lodging extraction from multi-channel UAV images using a lightweight network
model. Sensors 2021, 21, 6826. [CrossRef] [PubMed]
18.
Varela, S.; Pederson, T.L.; Leakey, A.D.B. Implementing spatio-temporal 3D-convolution neural networks and UAV time series
imagery to better predict lodging damage in sorghum. Remote Sens. 2022, 14, 733. [CrossRef]
19.
Torralba, A.; Russell, B.C.; Yuen, J. LabelMe: Online image annotation and applications. Proc. IEEE 2010, 98, 1467–1484. [CrossRef]
20.
Woo, S.; Park, J.; Lee, J.Y.; Kweon, I.S. Cbam: Convolutional block attention module. In Proceedings of the European Conference
on Computer Vision (ECCV), Munich, Germany, 8–14 September 2018; pp. 3–19.
21.
Liu, Y.; Shao, Z.; Teng, Y.; Hoffmann, N. NAM: Normalization-based attention module. arXiv 2021, arXiv:2111.12419.
22.
Zhao, H.; Shi, J.; Qi, X.; Wang, X.; Jia, J. Pyramid scene parsing network. In Proceedings of the IEEE Conference on Computer
Vision and Pattern Recognition, Honolulu, HI, USA, 21–26 July 2017; pp. 2881–2890.
23.
Ronneberger, O.; Fischer, P.; Brox, T. U-net: Convolutional networks for biomedical image segmentation. In Medical Image
Computing and Computer-Assisted Intervention–MICCAI 2015: 18th International Conference, Munich, Germany, 5–9 October 2015;
Proceedings, Part III 18; Springer International Publishing: Cham, Switzerland, 2015; pp. 234–241.
Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
91


---

Citation: Radócz, L.; Szabó, A.;
Tamás, A.; Illés, Á.; Bojtor, C.; Ragán,
P.; Vad, A.; Széles, A.; Harsányi, E.;
Radócz, L. Investigation of the
Detectability of Corn Smut Fungus
(Ustilago maydis DC. Corda) Infection
Based on UAV Multispectral
Technology. Agronomy 2023, 13, 1499.
https://doi.org/10.3390/
agronomy13061499
Academic Editors: Jinling Zhao and
Chuanjian Wang
Received: 11 May 2023
Revised: 24 May 2023
Accepted: 26 May 2023
Published: 30 May 2023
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
Investigation of the Detectability of Corn Smut Fungus
(Ustilago maydis DC. Corda) Infection Based on UAV
Multispectral Technology
László Radócz 1, Atala Szabó 1, András Tamás 1, Árpád Illés 1,*, Csaba Bojtor 1, Péter Ragán 1, Attila Vad 2,
Adrienn Széles 1, Endre Harsányi 1 and László Radócz 3
1
Institute of Land Use, Engineering and Precision Farming Technology, Faculty of Agricultural and Food
Sciences and Environmental Management, University of Debrecen, H-4032 Debrecen, Hungary;
szelesa@agr.unideb.hu (A.S.)
2
Institutes for Agricultural Research and Educational Farm (IAREF), Farm and Regional Research Institutes of
Debrecen (RID), Experimental Station of Látókép, University of Debrecen, H-4032 Debrecen, Hungary
3
Institute of Plant Protection, Faculty of Agricultural and Food Sciences and Environmental Management,
University of Debrecen, H-4032 Debrecen, Hungary
*
Correspondence: illes.arpad@agr.unideb.hu
Abstract: Corn smut fungus (Ustilago maydis [DC.] Corda) is a globally widespread pathogen affecting
both forage and sweet maize hybrids, with higher signiﬁcance in sweet maize. Remote sensing
technologies demonstrated favorable results for disease monitoring on the ﬁeld scale. The study
focused on the changes in vegetation index (VI) values inﬂuenced by the pathogen. In this study,
four hybrids, two forage maize and two sweet maize hybrids were examined. Artiﬁcial infection was
carried out at three different doses: a low (2500 sporidium number/mL), medium (5000 sporidium
number/mL) and high dose (10,000 sporidium number/mL) with a non-infected control plot for each
hybrid. The experimental plots were monitored using a multispectral UAV sensor of ﬁve monochrome
channels on three different dates, i.e., 7, 14 and 21 days after infection. Five different indices (NDVI,
GNDVI, ENDVI, LCI, and NDRE) were determined in Quantum GIS 3.20. The obtained results
demonstrated that the infection had a signiﬁcant effect on the VI values in sweet maize hybrids.
A high-dose infection in the Dessert R 73 hybrid resulted in signiﬁcantly lower values compared
to the non-infected hybrids in three indices (NDVI, LCI and GNDVI). In the case of the NOA
hybrids, GNDVI and ENDVI were able to show signiﬁcant differences between the values of the
infection levels.
Keywords: corn smut fungus; disease monitoring; multispectral imaging; remote sensing
1. Introduction
Maize is one of the most important crops in Hungarian agriculture. In 2021, the maize
production area in Hungary was 1,076,061 ha (hectares) [1,2], which is almost one-quarter
of the Hungarian arable land. Therefore, experiments and various tests related to maize
can potentially be decisive, not only from a scientiﬁc aspect but also from an economic
point of view. In order to carry out a complex ﬁeld examination of maize, it is essential to
evaluate the optimal level of weather conditions, agrotechnics, sowing time and applied
fertilizer [3,4]. The nutrient supply and, more speciﬁcally, the amount and quality of
nitrogen used are of key importance during plant production [5]. Plant pests can cause
signiﬁcant yield losses; therefore, the planning and implementation of appropriate plant
protection procedures is one of the most important factors in plant management [6]. One of
the most widespread and well-known pathogens of cultivated maize is the corn smut
fungus Ustilago Maydis [DC.] CORDA [7]. Pathogens and pests can also cause various
symptoms in plants. Changes may appear in the plant tissues, such as the deformation and
Agronomy 2023, 13, 1499. https://doi.org/10.3390/agronomy13061499
https://www.mdpi.com/journal/agronomy
92


---

Agronomy 2023, 13, 1499
discoloration of the leaves, the formation of necrotic spots and the drying and bending of
the plants [8].
Remote sensing can be used to monitor and detect various symptoms, especially in
the case of diseases and pests causing decreased leaf chlorophyll (Chl) and carotenoid (Car)
content, mainly caused by viral, bacterial and fungal infections [9].
Agricultural UAVs (Unmanned Aerial Vehicles) provide new opportunities for pathogen
assessment in precision farming [10,11]. These devices can be used in the appropriate
environmental conditions [12], making it possible to collect large amounts of data in a
cost-effective way [13]. Remote sensing technologies can be divided into three main groups
in terms of the observation and detection of plant diseases and pests [9].
The ﬁrst group includes spectral systems based on VIS-SWIR visible light and near-
infrared (e.g., Multispectral, Hyperspectral, RGB and NDVI-NDRE) cameras [14].
The second group involves ﬂuorescent and thermal systems, which are based on
different thermal cameras (Thermal Imaging Cameras). This method is also suitable for
the presymptom detection of pathogens. For example, Gómez (2014) observed changes
in rose leaves 5 days after Peronospora sparsa infection, before they even produced visible
symptoms [15]. Furthermore, it is also possible to detect apple tree scab, Venturia inequalis,
before its symptoms appear on the crop [16].
The third is SAR (Synthetic Aperture Radar) LiDAR Light Detection and Ranging
Laser-based Remote Sensing in Hungarian. Using these methods, morphological and
structural changes mainly caused by pathogenic and harmful organisms can be moni-
tored [9]. Currently, the most common vegetation index is the NDVI (chlorophyll content,
biomass, etc.) [17]. The vegetation index (NDVI, GNDVI, NDRE, etc.) values clearly show
the health status of the observed plant population since the reﬂectance of the leaves in the
visible spectrum (400–700 nm) is low due to the absorbed photosynthetic pigments (mainly
chlorophylls and carotenoids) [17]. The reﬂectance of a plant in a state of stress increases,
which can be easily detected with the appropriate tools, sensor systems and instruments.
If the chlorophyll content of a leaf decreases, it can absorb less light, meaning that the
reﬂectance increases in the visible spectra, for example on channel RED, but decreases in the
near-infrared NIR [18]. Polischuk et al. (1997) performed measurements based on spectral
reﬂectance for the early diagnosis of disease symptoms. In the case of Nicotiana debneyi
plants, 10 days after artiﬁcial infection with tomato mosaic tobamovirus, the reﬂectance of
the leaves decreased (chlorophyll content (Chl) reduction). However, visually detectable
symptoms were observed only 2 weeks after the infection [19]. For example, Kuska (2015)
examined the development of powdery mildew with a hyperspectral camera, also based
on spectral reﬂectance. Changes were detected on the leaf surface already on the fourth
day after infection before the symptoms on the leaves became visible [20]. A plant under
stressful conditions (caused by different biotic or abiotic stressors) reacts with defense
mechanisms, such as a decrease in the leaf area index (LAI), a change in the chlorophyll
content, or a change in the surface temperature. Thus, the spectral changes that occur differ
from the values of healthy, stress-free vegetation [21].
The symptoms of corn smut disease caused by the fungus Ustilago maydis [DC.] Corda,
which is involved in this study, can affect all parts of the maize plant, including the stem,
leaf, cob and crest, and it can also reduce the chlorophyll content [22].
At ﬁrst, pigment destruction and a yellowish color appear, followed by tissue destruc-
tion and the appearance of necrotic spots (leaf color changes) [23,24].
It is important to mention that the pathogen has also an effect on increasing different
plant hormones, such as AUXIN and CYTOKININ, [25,26], and also plant stress hormones,
which are expressed due to the infection, such as APX, MDA, SOD and POD, are higher
in corn smut infected (CSI) plants [27]. The spread and importance of the disease are
enhanced by the global warming trend, as it prefers dry, warm conditions [28], which are
increasingly typical in Hungary and Central Europe as a region [29].
93
