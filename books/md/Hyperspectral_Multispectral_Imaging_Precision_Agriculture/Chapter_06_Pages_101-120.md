# Pages 101-120

*Source: Hyperspectral & Multispectral Imaging for PA, pages 101-120*

Agronomy 2023, 13, 1499
This paper focuses on the changes caused by the infection of the corn smut fungi and
their detectability using measurements based on the VIS-SWIR remote sensing technologies
with a multispectral camera system.
2. Materials and Methods
2.1. Study Area
The study site is located in the eastern part of Hungary, in Debrecen. A total of
16 plots were created in the experimental area of the University of Debrecen (47◦33′6.52′′ N.
21◦36′5.59′′ E). Two sweet maize and two forage maize hybrids (P 9025, ARMAGNAC)
and sweet maize (NOA, DESSERT R 73) were involved in the study, as shown in Figure 1.
The sowing date was the same for all four hybrids—29 April 2021. The soil has a pH of 7.46
and Arany’s plasticity index is 44. The total soil organic matter content was around 2.4%
in the topsoil (0–30 cm). The total amount of water in the 0–100 cm depth was measured
before the growing season began (8.3.2021). The average of the total water volume in the
wide examined proﬁle (0–100 cm) was 20.02 m/m%. The largest amount (23.42 m/m%) of
water was located between 10 and 40 cm depth. In the deeper region (50–100 cm) of the
soil, the moisture content was lower (18.6 m/m%) than the soil surface (0–50 cm). The soil
samples were dried at 105 Celsius degrees for 5 days in a drying chamber. The data in the
weather and soil condition database were measured and collected by the University’s own
weather station at the experiment site.
Figure 1. University of Debrecen, Böszörményi Street campus experimental station. Experiment
area: The plots are the same size, approximately 20 m2, with randomized placement. The size of the
experiment area is 400 m2. Speciﬁcally, 5 m long and 4 m wide. Row spacing is 75 cm, 5 rows in total,
17.5 cm spacing between plants within 1 plot, 142–143 plants sown per plot.
The artiﬁcial (Ustilago Maydis [DC.] Corda) infection was carried out with three dif-
ferent spore concentrations (spore numbers were 2500/mL, 5000/mL, 10,000/mL and
+non-infected control).
The temperature was higher than the average of the last 30 years (19.72 ◦C). The maxi-
mum temperature was higher than 30 ◦C 19 times between 15.05 and 15.07. Between 06.16
and 06.30, the maximum temperature was above 30 ◦C every day. The average humidity
was low in the middle part of the examination period. After the artiﬁcial inoculation of the
plants, the relative humidity was higher (70%) than the average of the two-month period
(Figures 2 and 3).
During the period of examination, the amount of precipitation was lower than the
average of the last 30 years (136.1 mm). The rainfall distribution was not equal between
15.05 and 15.07. The major part of the precipitation was concentrated in the ﬁrst and the
94


---

Agronomy 2023, 13, 1499
last part of the examined two months. The total amount of precipitation was 89.1 mm
(Figure 4).
 
Figure 2. Air humidity in 2021 at the experiment site.
 
Figure 3. Air temperature in 2021 at the experiment site.
 
Figure 4. Rainfall in 2021 at the experiment site.
95


---

Agronomy 2023, 13, 1499
The area was kept weed-free during the tests. Therefore, the values of different weed
species could not affect the values on the examined plots. The rows and row spacings were
kept clear, and the use of herbicides was avoided. Only mechanical tools were used in this
small area.
Three different levels of infection were carried out in the experiment. The plants were
treated with the fungus in the 4–5-leaf (V5) phenophase on the 3rd of June. A total of 2 mL
of spore suspension was injected into the part of the stem between the second and third
node with a mass injection device [27]. The plot IDs and the doses for each plot are shown
in Table 1. Cross-infection was not possible in the plots because the reproductive spores
of the fungus are formed much later in the vegetative phase, and we observed the earlier
stages when only chlorotic changes would appear, and the artiﬁcial infection was carried
out directly with a suspension produced from compatible fungal strains.
Table 1. The Location of plot IDs and infection levels.
Hybrid
Control
Low Dose
Medium Dose
High Dose
Dessert R 73
4
13
11
6
NOA
16
10
1
7
Armagnac
3
5
14
12
P 9025
9
15
8
2
Artiﬁcial infection was performed on 3 June 2021.
•
Low concentration: 2500 spores/mL
•
Medium concentration: 5000 spores/mL
•
High concentration: 10,000 spores/mL
2.2. Experimental Devices and Image Acquisition Methods
The test ﬁeld was monitored three times during the vegetation period.
The front and side overlap was 80%. The ﬂight altitude was 25 m, with a speed of
3 m/s and a ground sample distance (GSD) of 1.4 cm/px in every case. The total covered
area of the ﬂight mission was 0.12 ha and approx. 5 min. for each ﬂight. In order to ensure
repeatability, the recordings were always made between 10 am and 11 am. On all three
survey dates, the weather was clear and sunny. The capture mode was hover and capture
at point. Capture was used by the time interval. Agricultural UAV (drone): DJI Phantom
4 Multispectral RTK drone, which is equipped with a 6-camera Multispectral imaging
system 1 visible light and 5 monochrome sensors. FOV (Field of View): 62.7◦. Focal Length:
5.74 mm (35 mm format equivalent: 40 mm), autofocus set at ∞. Aperture: f/2.2 [30].
The camera can take 6 pictures simultaneously on 5 different channels. Band 1 is Red (R)
650 nm ± 16 nm, Band 2 is Green (G) 560 nm ± 16 nm, Band 3 is Blue (B) 450 nm ± 16 nm,
Band 4 is Red Edge (RE) 730 nm ± 16 nm and Band 5 is Near-Infra RED (NIR) and captures
at 840 nm ± 26 nm wavelengths. For each camera sensor, the effective pixels were 2.02 MP
(2.12 in total), and the cameras were equipped with a global shutter and a 3-axis gimbal
stabilizer [30]. The UAV control software used was DJ GS Pro on IOS with an iPad Mini.
WebODM, the software used in the analysis and evaluation process, is a free appli-
cation that was used for UAV image processing. Georeferenced maps, point clouds and
textured 3D models can be created from aerial photographs (WebODM) [31].
High-resolution orthomosaics were created from the ﬁeld captures (high-resolution
HR 2 cm/pixel). We used these orthomosaics for further QGIS analysis (The imagery was
orthorectiﬁed using WebODM). Orthophotos were taken on the 5 different channels (Red
R, Green G, Blue B, Near-infrared NIR, Red edge RE) on each survey date 7 days (10 June),
14 days (17 June) and 21 days (24 June) following the infection period.
The digitization footprint and sizes of the captured images are presented in Table 2
(raw image format and post-processed Tiff).
96


---

Agronomy 2023, 13, 1499
Table 2. The digitization footprint of the experiment.
Date
Overlap
Front/Side
GSD
Number of
Captured Channels
Size in Mb
(Raw)
Size in Mb
(Tiff)
7 DAI
80%
1.4 cm/px
6
1640
84.7
14 DAI
80%
1.4 cm/px
6
1250
97.1
21 DAI
80%
1.4 cm/px
6
1620
80.6
Quantum GIS 3.20 was used to create and evaluate the different vegetation index
(VI) maps (Figure 5). The vegetation index maps were prepared with the raster analysis
function and formulas shown in Table 3 (NDVI, NDRE, GNDVI, LCI and ENDVI).
 
Figure 5. Example of the maps that were created in QGIS 3.20 visualization. NDVI ﬁltered map HR
high resolution 2 cm/px containing only maize pixels separated from the background.
Table 3. Vegetation index formulas used in the study.
Abbrev.
Formula
Reference
NDVI
(RNIR −RRed)/(RNIR + RRed)
[32]
GNDVI
(RNIR −RGreen)/(RNIR + RGreen)
[33]
NDRE
(RNIR −RRedEdge)/(RNIR + RRedEdge)
[34]
LCI
(RNIR −RRedEdge)/(RNIR + RRed)
[35,36]
ENDVI
(RNIR + RGreen – 2 × RBlue)/(RNIR + RGreen + 2 × RBlue)
[37]
In each case, a mask ﬁle was created for extracting the maize pixels separated from
the background and values of the soils and shadow, i.e., only maize plant pixels were used
for further analysis.
Sample values were collected for all the vegetation index maps (ENDVI, LCI, NDRE, etc.)
based on the method shown in Figure 6. Each sample box was a 3 × 2.5 m rectangle
that covered a multipolygon shape ﬁle (Shp) area (NDVI sampling spot). Following the
principle of uniﬁcation, the sample values for each map were collected from the same area.
Guan S. et al. (2019) also collected the sample NDVI values with this method in their
experiment [38]. Using these data, statistical mean values were obtained in MS Excel.
Further statistical analyses were performed in R 4.1.2. [39] using the RStudio [40]
graphic interface and the “agricolae” [41] packages.
97


---

Agronomy 2023, 13, 1499
Figure 6. Sample data collection method. Placement of the experimental area and sampling boxes on
the plots, as well as the attribute table of average values from the zonal statistics (NDVI map).
The ﬁgures and graphs were created in MS Excel 2016. Based on the example of
Huzsvai [42], the repeated measures ANOVA (RMA) model was used to examine the effect
of the recording method, dates and infection level and their combined effect, as well as their
impact on the vegetation index value changes during the ﬁrst three weeks of the infection
period. The same model was used in each VI map in the case of NDVI, GNDVI, NDRE,
LCI and ENDVI and also for each hybrid.
3. Results
The symptoms were fully visible on the experiment ﬁeld by the third week. The
symptoms of the stem (tumors) and leaf corn smut infection were also identiﬁed, i.e., dis-
colored brown spots with a yellowish border, necrotic tissues and structural destruction
were visible on the surface of the leaves, as shown in Figure 7.
 
 
Figure 7. Appearance of visible symptoms (leaf symptom and stalk tumors of Ustilago maydis [DC.]
Corda) in the treated plots. Third week after infection (21 DAI).
The ﬁrst recordings were performed 1 week after infection (7 DAI), the second were
performed 14 days after infection (14 DAI) and the third were carried out 21 days (DAI)
after infection.
98


---

Agronomy 2023, 13, 1499
The forage maize hybrids P 9025 and Armagnac were more tolerant to the infection
than the sweet maize hybrids Dessert R 73 and NOA, as shown also via the symptoms in
the ﬁeld.
The Dessert R 73 results revealed three VIs with a signiﬁcant effect of the infection,
based on the values in Table 4.
Table 4. Signiﬁcant effect on the values of infection in different VIs in the case of the D73 hybrid.
Infection D73
Df
Sum Sq
Mean Sq
F Value
Pr (>F)
LCI
3
0.0030246
0.0010082
21,059
0.00138 **
NDVI
3
0.003874
0.0012913
7.927
0.0165 *
GNDVI
3
0.010228
0.003409
15.61
0.00307 **
Note: ** indicates that the infection had a signiﬁcant impact on the values at the 0.01 level; * indicates that the
impact was signiﬁcant at the 0.05 level.
3.1. Results of the Sweet Maize Hybrid Dessert R 73
As shown in the values of the Dessert R 73 hybrid in Table 4, in the case of three VI
NDVI, LC, and GNDVI of the ﬁve calculated indices, the infection affected the values at
various levels.
Based on Figure 8, the values of the control plot had the highest NDVI values at 0.3052,
and the values of the plot with a high spore concentration (High 10,000) were the lowest
at 0.2560.
 
0.23
0.24
0.25
0.26
0.27
0.28
0.29
0.3
0.31
Control
Low dose -
2500
Medium dose -
5000
High dose -
10000
0.305 - a
0.29 - a
0.288 - a
0.256* - b
Unit NDVI
Figure 8. Dessert R 73 Results of NDVI values. Lower case letters (a, b) show the signiﬁcant
differences among treatments based on the ANOVA test (p < 0.05). Asterisks mark signiﬁcant
differences compared to control. * p < 0.05.
The values of the low-dose plot were 0.2907 (Low 2500), and the values of the plot
treated with a medium dose (Medium 5000) showed an NDVI value of 0.2886.
The results of the control plot produced higher values than those of the Low 2500 and
Medium 5000 plots. However, they did not differ signiﬁcantly from each other, and all
three belong to Group (a). Based on the NDVI results, the control plot (a) is statistically
different from the High 10,000 values (b).
In the case of the high concentration dose 10,000 (b) plot, the NDVI values are lower
than both the two treatments and the uninfected control plot. The values of High 10,000 (b)
are signiﬁcantly different from the NDVI values of the other treated plots.
Based on Figure 9, the values of the control plot were the highest with a GNDVI value
of 0.2576, and the lowest GNDVI values of the plot with a high spore concentration (High
10,000) were 0.1813.
99


---

Agronomy 2023, 13, 1499
 
0.000
0.050
0.100
0.150
0.200
0.250
0.300
Control
Low dose -
2500
Medium
dose - 5000
High dose -
10000
0.270 - a
0.265 - a
0.225** - b
0.208** - b
Unit GNDVI
Figure 9. Dessert R 73 results of GNDVI values. Lower case letters (a, b) show the signiﬁcant
differences among treatments based on the ANOVA test (p < 0.05). Asterisks mark signiﬁcant
differences compared to control. ** p < 0.01. The values of the medium dose plot were 0.2095
(Medium 5000), and the values of the plot treated with a low dose (Low 2500) were 0.2400 GNDVI.
The results of the control plot showed higher GNDVI values than the Low 2500,
Medium 5000 and High 10,000 plots and were signiﬁcantly different from the Medium
5000 (b) and the High 10,000 (b). The Control (a) plot was not signiﬁcantly different from
Low 2500 (a).
In the case of the High 10,000 (b) plot, the GNDVI values were lower than both
the two treatments and the uninfected control plot. The values of High 10,000 (b) were
signiﬁcantly different from the GNDVI values of Low 2500 (a) and Control (a). The values of
the High 10,000 (b) plot were not signiﬁcantly different from those of the Medium 2500 (b).
Based on Figure 10, the values of the control plot were the highest with an LCI value
of 0.1102, and the values of the plot with a high spore concentration (High 10,000) showed
the lowest value of 0.07137.
 
0.000
0.020
0.040
0.060
0.080
0.100
0.120
Control
Low dose -
2500
Medium
dose - 5000
High dose -
10000
0.110 - a
0.105 - a
0.083** - b
0.071** -b 
Unit LCI
Figure 10. Dessert R 73 results of LCI values. Lower case letters (a, b) show the signiﬁcant differences
among treatments based on the ANOVA test (p < 0.05). Asterisks mark signiﬁcant differences
compared to control. ** p < 0.01.
The values of the medium dose plot were 0.08258 (Medium 5000), and the values of
the low dose treated plot (Low 2500) showed an LCI value of 0.1046.
100


---

Agronomy 2023, 13, 1499
The results of the control plot showed higher values than the Low 2500 and Medium
5000 plots and also the High 10,000 plot and were signiﬁcantly different from the Medium
5000 (b) and the High 10,000 (b). The Control (a) plot was not signiﬁcantly different from
the Low 2500 (a).
In the case of the High 10,000 (b) concentration plot, the LCI values were lower than
both the two treatments and the uninfected control plot. The values of High 10,000 (b) were
signiﬁcantly different from the LCI values of Low 2500 (a) and Control (a). The values of
the High 10,000 (b) plot were not signiﬁcantly different from those of the Medium 5000
concentration (b).
3.2. Results of the Sweet Maize Hybrid NOA
Based on Figure 11, the values of the control plot were the highest with an ENDVI
value of 0.335286, and the values of the plot with a high spore concentration (High 10,000)
showed the lowest value of 0.266592. The F value wad 9.173 for the ENDVI, and 11.78 for
the GNDV (Table 5).
 
0.000
0.050
0.100
0.150
0.200
0.250
0.300
0.350
Control
Low dose -
2500
Medium
dose - 5000
High dose -
10000
0.335 - a
0.296* - b
0.281* - b
0.267* - b
Unit ENDVI
Figure 11. NOA results of ENDVI values. Lower case letters (a, b) show the signiﬁcant differences
among treatments based on the ANOVA test (p < 0.05). Asterisks mark signiﬁcant differences
compared to control. * p < 0.05.
Table 5. Signiﬁcant effect on the values of infection in different VIs in the case of the hybrid NOA.
Infection NOA
Df
Sum Sq
Mean Sq
F Value
Pr (>F)
ENDVI
3
0.007891
0.002630
9.73
0.01167 *
GNDVI
3
0.008164
0.002721
11.78
0.00631 **
Note: ** indicates that the infection had a signiﬁcant impact on the values at the 0.01 level; * indicates that the
impact was signiﬁcant at the 0.05 level.
The values of the medium dose plot were 0.295733 (Medium 5000), and the values of
the low dose treated plot (Low 2500) showed an ENDVI value of 0.280846.
The results of the control plot showed higher values than the Low 2500 (b) and Medium
5000 (b) plots and the High 10,000 (b) plot and were signiﬁcantly different from these three.
In the case of the NOA ENDVI maps, the Medium 5000 (b) was higher than the Low
2500 (b) concentration plot values but was not signiﬁcantly different.
Based on Figure 12, the values of the control plot were the highest with a GNDVI
value of 0.269864, and the values of the plot with a high spore concentration (High 10,000)
showed the lowest value of 0.208266.
101


---

Agronomy 2023, 13, 1499
 
0.000
0.050
0.100
0.150
0.200
0.250
0.300
Control
Low dose -
2500
Medium
dose - 5000
High dose -
10000
0.258 - a
0.240 - a
0.209** - b
0.181** - b
Unit GNDVI
Figure 12. NOA results of GNDVI values. Lower case letters (a, b) show the signiﬁcant differences
among treatments based on the ANOVA test (p < 0.05). Asterisks mark signiﬁcant differences
compared to control. ** p < 0.01. The values of the medium dose plot were 0.225392 (Medium 5000),
and the values of the low dose treated plot (Low 2500) showed an ENDVI value of 0.265049.
The results of the control plot produced higher values than the Low 2500 (a) and
Medium 5000 (b) plots and the High 10,000 (b) plot and were signiﬁcantly different from
these two groups.
A summary of the results is shown in Table 6.
Table 6. Summary table of the results.
Infection D73
Control
Low Dose
Medium Dose
High Dose
Pr (>F)
LCI **
0.110 a
0.105 a
0.083 b
0.071 b
0.00138 **
NDVI *
0.305 a
0.290 a
0.288 a
0.256 b
0.0165 *
GNDVI **
0.270 a
0.265 a
0.225 b
0.208 b
0.00307 **
Infection
NOA
Control
Low Dose
Medium Dose
High Dose
Pr (>F)
ENDVI *
0.335 a
0.296 b
0.281 b
0.267 b
0.01167 *
GNDVI **
0.258 a
0.240 b
0.209 b
0.181 b
0.00631 **
Groups marked with different letters are signiﬁcantly different from each other. Alpha: 0.05 Signiﬁcant levels
* p < 0.05, ** p < 0.01—the marked results is had signiﬁcant effect).
4. Discussion
The basis of this VIS-SWIR remote sensing technology method lies in the spectral
response of plants under different stress factors. Crops that are affected by different diseases
show changes in water content, cell structure, pigment synthesis and colorization of the
green parts. In this study, four different hybrids were observed: two forage maize hybrids
(P 9025 and Armagnac) and two sweet maize hybrids (Dessert R 73 and NOA). In the
case of the forage maize hybrids, there were changes in the VI values, but no signiﬁcant
difference was detected between those indices. It is commonly known that forage maize
hybrids are much more resilient against smut fungus but are not fully resistant. In the case
of the sweet maize hybrid, previous studies showed that after 11 DACSI (days after corn
smut infection), the photosynthetic pigments in the plants were signiﬁcantly reduced [27].
Chlorosis is one of the most typical symptoms of corn smut fungus [22].
102


---

Agronomy 2023, 13, 1499
Garcia-Ruiz, F. et al. (2013) investigated HLB-infected citrus trees in Florida. They
used multispectral images for the detection and classiﬁcation. The study included seven
vegetation indices, and two indices used in this study (NDVI and GNDVI) were also
observed for plant pathogen diagnostic purposes.
Their results showed that the AIV (average index values) of the NDVI and GNDVI in
the case of HLB-infected trees were both lower than those of the healthy plants. HLB also
affected the leaf’s photosynthetic pigments, such as chlorophyll and carotenoids. Similar
results were observed in this study. In the case of the plots that were infected with the high
(10.000) concentration compared to the healthy plots, the average VI values of the infected
plots were signiﬁcantly lower [43].
De Castro et al. (2015) focused on the early detection of laurel wilt disease in avocado
plants. For the purpose of evaluation and analysis, multispectral images were taken, and
different VIs were calculated. Spectral data analysis showed signiﬁcant differences between
healthy and LW-infected plants in different infection stages. The GNDVI was an optimal
vegetation index for this type of survey based on their results [44].
Albetis J. et al. also used the NDVI and GNDVI in their study for the detection of
Flavescence dorée in red and white grapevine cultivars. The NDVI and GNDVI were also
important variables in their multivariate classiﬁcation and measuring methods [45].
Gennaro and S.F.D monitored grapevine leaf stripe disease (GLSD) with a multispectral
UAV. Their results showed that the GLSD grapevine disease affected the values of the NDVI
compared to the healthy plants. They also conﬁrmed that GLSD signiﬁcantly inﬂuenced
the NDVI values [46].
Abdulridha et al. extracted vegetation indices from hyperspectral images (UAV-based)
to detect tomato diseases. According to the authors, they were able to detect bacterial spots
in every stage of the disease development using NDVI (850) [47].
Based on the works of Kaur R. et al., the LCI (Leaf Chlorophyll Index) showed R2 = 0.73
regression with chlorophyll content in wheat [48]. In this experiment, in the case of the
Dessert R 73 hybrid, the LCI values were able to detect the effect of the corn smut infection,
Ustilago maydis [DC.] Corda. The plots that were treated with the highest 10.000 spore
concentration showed signiﬁcantly lower values than the healthy ones.
It was detected that the infection had an impact on the values during the infection
period. The ﬁeld was monitored on three different dates 7 days after the infection (7 DAI),
14 days after infection (14 DAI) and 21 days (21 DAI) after infection.
Orthomosaics were created in WebODM with a high spatial resolution (2 cm/pixel).
Using raster analysis, ﬁve different VIs were calculated (NDVI, GNDVI, ENDVI, NDRE
and LCI). Using Quantum GIS 3.20, in addition to creating maps, sample data were also
collected with the sample box method, i.e., a rectangle polygon shape ﬁle with the same
parameters for all the plots. After acquiring the zonal statistics from all the VI maps, a
database was created. Statistical analysis was performed in RStudio 4.1.2 [39] with the
RStudio [40] graphic interface using the “agricolae” [41] packages.
The ﬁgures and graphs were created in Microsoft Excel 2016. Based on the example of
Huzsvai [42], a repeated measures ANOVA (RMA) model was used to examine the effect of
the recording method and infection level and their combined effect, as well as their impact
on the vegetation index value changes.
In the case of the Dessert R 73 hybrid, three different VIs showed that the infection
had affected the obtained values, GNDVI, NDVI and LCI. These three VIs performed well
based on the study results.
In the case of the NOA sweet maize hybrid, two VIs showed the effect of the corn
smut infection (GNDVI and ENDVI).
5. Conclusions
The novelty of our study is that the obtained results show that the GNDVI showed
an outstanding performance in the case of the corn smut fungus Ustilago maydis [DC.]
Corda monitoring. It was shown that the infection had a signiﬁcant impact on the values
103


---

Agronomy 2023, 13, 1499
at the 0.01 ** level in the two sweet maize hybrids, NOA and Dessert R 73. The NDVI, LCI
and ENDVI also showed great results regarding tracking the pathogen Ustilago maydis
[DC.]. These two hybrids are very popular in the Hungarian sweet maize market, so all
research and economic studies are relevant for our producers and also for our researchers.
This method can be used to detect the changes in different VIs during the period of infection
with the modiﬁed RMA model. As the concentration was increased, the values became
lower in the plots treated with the fungi, and the dynamic changes were evident. With this
survey and sample collection method, the sample values from the VIs can be analyzed and
evaluated and can be adopted in every other culture. It is possible to investigate different
biotic or abiotic stressors on a ﬁeld scale. The results showed that the dynamics of the
values changed over time and were signiﬁcantly affected by the different infection levels,
i.e., ﬁeld validation is still required in every case, and the values of severity scales should
be determined after evaluation, depending on the culture, vegetation period and on-site
validation. In addition, using this multispectral device, which is available on the market,
experimental sites or ﬁelds can be observed in high quality.
Author Contributions: L.R. (László Radócz 1), data curation, writing of the manuscript and per-
forming measurements; C.B. and A.S. (Adrienn Széles), formal analysis, methodology and concep-
tualization; A.T. and E.H., writing—review and editing; L.R. (László Radócz 2). and P.R., formal
analysis; A.T., A.V. and A.S. (Atala Szabó), supervision and review and editing; Á.I., project adminis-
tration, corresponding author and review of the manuscript. All authors have read and agreed to the
published version of the manuscript.
Funding: Project no. TKP2021-NKTA-32 has been implemented with the support provided by the
Ministry of Innovation and Technology of Hungary from the National Research, Development and
Innovation Fund, ﬁnanced under the TKP2021-NKTA funding scheme.
Institutional Review Board Statement: Not applicable.
Informed Consent Statement: Not applicable.
Data Availability Statement: All the data supporting the conclusions of this article are included in
this article.
Conﬂicts of Interest: The authors declare no conﬂict of interest.
References
1.
Available online: https://www.ksh.hu/docs/hun/xftp/stattukor/vet/20210601/index.html (accessed on 25 January 2023).
2.
Széles, A.; Kovács, K.; Ferencsik, S. The effect of crop years and nitrogen basal and top dressing on the yield of different maize
genotypes and marginal revenue. Id˝ojárás/Q. J. Hung. Meteorol. Serv. 2019, 123, 265–278. [CrossRef]
3.
Széles, A.; Harsányi, E.; Kith, K.; Nagy, J. The effect of fertilisation and weather extremities caused by climate change on maize
(Zea mays L.) yield in Hungary. J. Agric. Food Dev. 2018, 4, 1–9. [CrossRef]
4.
Széles, A.; Ragán, P.; Nagy, J. Abiotic stress impacts caused by weather and nutrient replenishment on the yield of maize (Zea
mays L). Columella: J. Agric. Environ. Sci. 2017, 4, 39–44.
5.
Rácz, D.; Sz˝oke, L.; Tóth, B.; Kovács, B.; Horváth, É.; Zagyi, P.; Duzs, L.; Széles, A. Examination of the Productivity and
Physiological Responses of Maize (Zea mays L.) to Nitrapyrin and Foliar Fertilizer Treatments. Plants 2021, 10, 2426. [CrossRef]
6.
Oerke, E.C. Crop losses to pests. J. Agric. Sci. 2006, 144, 31–43. [CrossRef]
7.
Christensen, J.J. Corn Smut Caused by Ustilago Maydis; Monographs; American Phytopathology Society: Worcester, MA, USA,
1963; Volume 2.
8.
Cao, X.; Luo, Y.; Zhou, Y.; Duan, X.; Cheng, D. Detection of powdery mildew in two winter wheat cultivars using canopy
hyperspectral reﬂectance. Crop Prot. 2013, 45, 124–131. [CrossRef]
9.
Zhang, J.; Huang, Y.; Pu, R.; Gonzalez-Moreno, P.; Yuan, L.; Wu, K.; Huang, W. Monitoring plant diseases and pests through
remote sensing technology: A review. Comput. Electron. Agric. 2019, 165, 104943. [CrossRef]
10.
Su, J.; Liu, C.; Hu, X.; Xu, X.; Guo, L.; Chen, W.H. Spatio-temporal monitoring of wheat yellow rust using UAV multispectral
imagery. Comput. Electron. Agric. 2019, 167, 105035. [CrossRef]
11.
Su, J.; Liu, C.; Coombes, M.; Hu, X.; Wang, C.; Xu, X.; Chen, W.H. Wheat yellow rust monitoring by learning from multispectral
UAV aerial imagery. Comput. Electron. Agric. 2018, 155, 157–166. [CrossRef]
12.
Calou, V.B.C.; dos Santos Teixeira, A.; Moreira, L.C.J.; Lima, C.S.; de Oliveira, J.B.; de Oliveira, M.R.R. The use of UAVs in
monitoring yellow sigatoka in banana. Biosyst. Eng. 2020, 193, 115–125. [CrossRef]
104


---

Agronomy 2023, 13, 1499
13.
Ye, H.; Huang, W.; Huang, S.; Cui, B.; Dong, Y.; Guo, A.; Ren, Y.; Jin, Y. Recognition of banana fusarium wilt based on UAV remote
sensing. Remote Sens. 2020, 12, 938. [CrossRef]
14.
Sankaran, S.; Mishra, A.; Ehsani, R.; Davis, C. A review of advanced techniques for detecting plant diseases. Comput. Electron.
Agric. 2010, 72, 1–13. [CrossRef]
15.
Gómez Caro, S. Infection and Spread of Peronospora sparsa on Rosa sp. (Berk.). Ph.D. Thesis, Universitäts und Landesbibliothek
Bonn, Bonn, Germany, 2014.
16.
Oerke, E.C.; Froehling, P.; Steiner, U. Thermographic assessment of scab disease on apple leaves. Precis. Agric. 2011, 12, 699–715.
[CrossRef]
17.
Penuelas, J.; Filella, I. Visible and near-infrared reﬂectance techniques for diagnosing plant physiological status. Trends Plant Sci.
1998, 3, 151–156. [CrossRef]
18.
Sishodia, R.P.; Ray, R.L.; Singh, S.K. Applications of remote sensing in precision agriculture: A review. Remote Sens. 2020, 12, 3136.
[CrossRef]
19.
Polischuk, V.P.; Shadchina, T.M.; Kompanetz, T.I.; Bi, G.; Sozinov, A.L. Changes in reﬂectance spectrum characteristic of Nicotiana
debneyi plant under the inﬂuence of viral infection. Arch. Phytopathol. Plant Prot. 1997, 31, 115–119. [CrossRef]
20.
Kuska, M.; Wahabzada, M.; Leucker, M.; Dehne, H.W.; Kersting, K.; Oerke, E.C.; Steiner, U.; Mahlein, A.K. Hyperspectral
phenotyping on the microscopic scale: Towards automated characterization of plant-pathogen interactions. Plant Methods 2015,
11, 28. [CrossRef]
21.
Martinelli, F.; Scalenghe, R.; Davino, S.; Panno, S.; Scuderi, G.; Ruisi, P.; Villa, P.; Stroppiana, D.; Boschetti, M.; Goulart, L.R.; et al.
Advanced methods of plant disease detection. A review. Agron. Sustain. Dev. 2015, 35, 1–25. [CrossRef]
22.
Snetselaar, K.M.; Mims, C.W. Light and electron microscopy of Ustilago maydis hyphae in maize. Mycol. Res. 1994, 98, 347–355.
[CrossRef]
23.
Frommer, D.; Veres, S.; Radócz, L. Susceptibility of stem infected sweet corn hybrids to common smut disease. Acta Agrar. Debr.
2018, 74, 55–57. [CrossRef]
24.
Morrison, E.N.; Emery, R.J.N.; Saville, B.J. Fungal derived cytokinins are necessary for normal Ustilago maydis infection of maize.
Plant Pathol. 2017, 66, 726–742. [CrossRef]
25.
Mills, L.J.; Vanstaden, J. Extraction of cytokinins from maize, smut tumors of maize and Ustilago maydis cultures. Physiol. Plant
Pathol. 1978, 13, 73–80. [CrossRef]
26.
Turian, G.; Hamilton, R.H. Chemical detection of 3-indolylacetic acid in Ustilago zeae tumors. Biochim. Biophy. Acta 1960,
41, 148–150. [CrossRef] [PubMed]
27.
Sz˝oke, L.; Moloi, M.J.; Kovács, G.E.; Biró, G.; Radócz, L.; Hájos, M.T.; Kovács, B.; Rácz, D.; Danter, M.; Tóth, B. The application
of phytohormones as biostimulants in corn smut infected Hungarian sweet and fodder corn hybrids. Plants 2021, 10, 1822.
[CrossRef]
28.
Moura, R.M.; Pedrosa, E.M.; Guimarães, L.M. A rare syndrome of corn smut. Fitopatol. Bras. 2001, 26, 782. [CrossRef]
29.
Király, G.; Rizzo, G.; Tóth, J. Transition to Organic Farming: A Case from Hungary. Agronomy 2022, 12, 2435. [CrossRef]
30.
Available online: https://www.dji.com/hu/p4-multispectral/specs (accessed on 25 January 2023).
31.
Available online: https://opendronemap.org/webodm (accessed on 25 January 2023).
32.
Tucker, C.J. Red and photographic infrared linear combinations for monitoring vegetation. Remote Sens. Environ. 1979, 8, 127–150.
[CrossRef]
33.
Gitelson, A.A.; Merzlyak, M.N. Remote sensing of chlorophyll concentration in higher plant leaves. Adv. Space Res. 1998,
22, 689–692. [CrossRef]
34.
Barnes, E.M.; Clarke, T.R.; Richards, S.E.; Colaizzi, P.D.; Haberland, J.; Kostrzewski, M.; Waller, P.; Choi, C.; Riley, E.; Thompson, T.
Coincident detection of crop water stress, nitrogen status and canopy density using ground based multispectral data. In
Proceedings of the 5th International Conference on Precision Agriculture and Other Resource Management, Bloomington, MN,
USA, 16–19 July 2000.
35.
Datt, B. A new reﬂectance index for remote sensing of chlorophyll content in higher plants: Tests using Eucalyptus leaves. J.
Plant. Physiol. 1999, 154, 30–36. [CrossRef]
36.
Thenkabail, P.S.; Smith, R.B.; De Pauw, E. Hyperspectral vegetation indices and their relationships with agricultural crop
characteristics. Remote Sens. Environ. 2000, 71, 158–182. [CrossRef]
37.
Rasmussen, J.; Ntakos, G.; Nielsen, J.; Svensgaard, J.; Poulsen, R.N.; Christensen, S. Are vegetation indices derived from
consumer-grade cameras mounted on UAVs sufﬁciently reliable for assessing experimental plots? Eur. J. Agron. 2016, 74, 75–92.
[CrossRef]
38.
Guan, S.; Fukami, K.; Matsunaka, H.; Okami, M.; Tanaka, R.; Nakano, H.; Sakai, T.; Nakano, K.; Ohdan, H.; Takahashi, K.
Assessing correlation of high-resolution NDVI with fertilizer application level and yield of rice and wheat crops using small
UAVs. Remote Sens. 2019, 11, 112. [CrossRef]
39.
R Core Team. R: A Language and Environment for Statistical Computing; R Foundation for Statistical Computing: Vienna, Austria,
2022. Available online: http://www.R-project.org/ (accessed on 25 January 2023).
40.
RSTUDIO Team. RStudio: Integrated Development for R; RStudio, Inc.: Boston, MA, USA, 2022. Available online: http://www.
rstudio.com/ (accessed on 25 January 2023).
105


---

Agronomy 2023, 13, 1499
41.
De Mendinburu, F.; Agricolae: Statistical Procedures for Agricultural Research. R Package Version 1. 3-5. 2021. Available online:
http://CRAN.R-project.org/package=agricolae (accessed on 25 January 2023).
42.
Huzsvai, L.; Balogh, P. Lineáris Modellek az R-ben. Seneca Books, Debrecen. 109–124. 2015. Available online: http://seneca-
books.hu/doc/Linearis_modellek.pdf (accessed on 25 January 2023).
43.
Garcia-Ruiz, F.; Sankaran, S.; Maja, J.M.; Lee, W.S.; Rasmussen, J.; Ehsani, R. Comparison of two aerial imaging platforms for
identiﬁcation of Huanglongbing-infected citrus trees. Comput. Electron. Agric. 2013, 91, 106–115. [CrossRef]
44.
De Castro, A.I.; Ehsani, R.; Ploetz, R.; Crane, J.H.; Abdulridha, J. Optimum spectral and geometric parameters for early detection
of laurel wilt disease in avocado. Remote Sens. Environ. 2015, 171, 33–44. [CrossRef]
45.
Albetis, J.; Duthoit, S.; Guttler, F.; Jacquin, A.; Goulard, M.; Poilvé, H.; Féret, J.-B.; Dedieu, G. Detection of Flavescence dorée
grapevine disease using unmanned aerial vehicle (UAV) multispectral imagery. Remote Sens. 2017, 9, 308. [CrossRef]
46.
Di Gennaro, S.F.; Battiston, E.; Di Marco, S.; Facini, O.; Matese, A.; Nocentini, M.; Palliotti, A.; Mugnai, L. Unmanned Aerial Vehicle
(UAV)-based remote sensing to monitor grapevine leaf stripe disease within a vineyard affected by esca complex. Phytopathol.
Mediterr. 2016, 55, 262–275.
47.
Abdulridha, J.; Ampatzidis, Y.; Kakarla, S.C.; Roberts, P. Detection of target spot and bacterial spot diseases in tomato using
UAV-based and benchtop-based hyperspectral imaging techniques. Precis. Agric. 2020, 21, 955–978. [CrossRef]
48.
Kaur, R.; Singh, B.; Singh, M.; Thind, S.K. Hyperspectral indices, correlation and regression models for estimating growth
parameters of wheat genotypes. J. Indian Soc. Remote Sens. 2015, 43, 551–558. [CrossRef]
Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
106


---

Citation: Zhang, R.; Cui, J.; Zhou, W.;
Zhang, D.; Dai, W.; Guo, H.; Zhao, S.
Estimation of the Total Soil Nitrogen
Based on a Differential Evolution
Algorithm from ZY1-02D
Hyperspectral Satellite Imagery.
Agronomy 2023, 13, 1842. https://
doi.org/10.3390/agronomy13071842
Academic Editors: Karsten Schmidt
and Peng Fu
Received: 2 June 2023
Revised: 8 July 2023
Accepted: 11 July 2023
Published: 12 July 2023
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
Estimation of the Total Soil Nitrogen Based on a Differential
Evolution Algorithm from ZY1-02D Hyperspectral
Satellite Imagery
Rongrong Zhang 1, Jian Cui 2,3, Wenge Zhou 1, Dujuan Zhang 4, Wenhao Dai 1, Hengliang Guo 4 and Shan Zhao 1,*
1
School of Geoscience and Technology, Zhengzhou University, Zhengzhou 450001, China;
202012562017389@gs.zzu.edu.cn (R.Z.); zhouge2022@gs.zzu.edu.cn (W.Z.);
202022562017409@gs.zzu.edu.cn (W.D.)
2
Henan Institute of Geological Survey, Zhengzhou 450001, China; 2021811@zzuli.edu.cn
3
National Engineering Laboratory Geological Remote Sensing Center for Remote Sensing Satellite Application,
Zhengzhou 450001, China
4
National Supercomputing Center in Zhengzhou, Zhengzhou University, Zhengzhou 450001, China;
duduzdj@zzu.edu.cn (D.Z.); guohen-gliang@zzu.edu.cn (H.G.)
*
Correspondence: zhaoshan4geo@zzu.edu.cn; Tel.: +86-1370-0875-423
Abstract: Precise fertilizer application in agriculture requires accurate and dependable measurements
of the soil total nitrogen (TN) concentration. Henan Province is one of the most important grain-
producing areas in China. In order to promote the development of precision agriculture in Henan
Province, this study took the high-standard basic farmland construction area in central Henan
Province as the research area. Using single-phase images acquired from the ZY1-02D satellite
hyperspectral sensor on 28 January 2021 (with a spatial resolution of 30 m × 30 m, a spectral range
that covered 400–2500 nm, and a revisit period of 3 days) for spectral reﬂectance transformation
and feature spectral band extraction. Based on multiple representation models, such as multiple
linear regression, partial least squares regression, and support vector machine (SVM), all bands,
feature bands, feature band combinations, and differential evolution (DE) algorithms were used
to extract the secondary characteristic variables of the combination of characteristic bands, which
were used as model inputs to estimate the content of TN in the study area. It was found that (1) the
spectral reﬂectance transformation could help to improve the accuracy of prediction by reducing
the interference from noise in the model, but the optimal spectral transformation method differed
between different models and even between the training and test sets of the same model; (2) the
estimation accuracy of the TN content model based on the minimum shrinkage and feature selection
operator of the feature band was usually better than that of the full band, the feature combination
band contained more effective information related to the TN content, and the combination of the DE
algorithm and the SVM model achieved a better estimation accuracy for secondary feature extraction
and TN content estimation of the feature combination band; and (3) ZY1-02D hyperspectral satellite
data have the potential for the dynamic and non-destructive monitoring of regional TN content.
Keywords: soil total nitrogen; ZY1-02D/AHSI hyperspectral; feature selection; model estimation
1. Introduction
Soil total nitrogen (TN) is a fundamental indicator of soil fertility and a critical factor in
plant growth and development [1,2]. The soil’s abundance of or deﬁciency in nitrogen will
directly impact crop growth and yield [3]. Therefore, the dynamic, large-scale, and accurate
estimation of TN content is a signiﬁcant measure that can be used to guide agricultural
ﬁeld fertilization schemes and crop growth status monitoring [4].
The traditional method for determining TN is to gather soil samples from different
sites for laboratory chemical analysis, after which the TN distribution is obtained using
Agronomy 2023, 13, 1842. https://doi.org/10.3390/agronomy13071842
https://www.mdpi.com/journal/agronomy
107


---

Agronomy 2023, 13, 1842
spatial interpolation. In order to guarantee the precision of the interpolation results, this
method frequently calls for collecting numerous soil samples, which is time-consuming and
invasive [5,6]. Recent research has demonstrated that satellite-based hyperspectral images
offer excellent spectral and spatial resolution, enabling dynamic, effective, and precise
predictions of soil components [7–9]. The ZY1-02D satellite carries the Advanced Hyper
Spectral Imager (AHSI), which can acquire 166 bands of different wavelengths between
400 and 2500 nm (covering visible to shortwave infrared), with an image strip width of
60 km [10]. Recent research has demonstrated that the ZY1-02D/AHSI satellite, China’s
ﬁrst hyperspectral satellite for civil usage, has promising application possibilities, and
images obtained using the AHSI sensor can be used to estimate the component composition
of the soil [11,12].
Hyperspectral data are rich in spectral information that may be used to identify
changes in soil characteristics and offer precise estimations of the elemental content in
the soil [9,12,13]. However, there are several problems with using hyperspectral data to
estimate soil nutrient contents, such as the fact that unprocessed original hyperspectral
data typically contain a lot of redundant spectral information because they have a lot of
spectral channels with high spectral resolution [14]. The recent research on hyperspectral-
based soil content estimation has mainly included the processing of spectral data through
reﬂectance transformation, spectrum feature selection, and the formulation of estimation
models. Reﬂectance transformation processing can enhance feature bands and facilitate
the rejection of noise [15]. Therefore, choosing an appropriate reﬂectance transformation
technique is crucial in guaranteeing the model’s precision [16].
Studies have shown that spectral data transformation methods, such as the inverse
reﬂectance [17], natural logarithm of the reﬂectance [18], and ﬁrst-order derivative re-
ﬂectance [19], can enhance the characteristic bands and improve model accuracy [20,21].
In addition, some scholars have studied spectral information and found that the selection
of an appropriate spectral feature band can reduce data redundancy, simplify the model,
improve model accuracy, and lead to better estimation results [22,23]. Spectral feature
extraction has been carried out using methods such as the differential evolutionary (DE)
technique and the least absolute shrinkage and selection operator (LASSO) [4,24]. However,
most studies on the extraction of characteristic bands of soil composition information are
based on original spectral data or single spectral transformation data without considering
the application potential of characteristic spectral combination data in soil composition
information model estimation. Currently, machine learning models, such as support vec-
tor machines (SVMs), back propagation neural networks, and random forests [25–28], as
well as linear models, such as multiple linear regression (MLR) and partial least squares
regression (PLSR) [29–31], are commonly used to estimate the soil component content.
Scholars demonstrated that SVM models produce more precise predictions than the RF
and PLSR models [32], and the SVM model has good stability and versatility in solving
nonlinear problems.
However, the current hyperspectral data used for TN content estimation are mainly
based on hyperspectral data obtained by laboratories and ground platforms [33], and there
is still a lack of research on TN content estimation methods based on satellite platform
hyperspectral data, especially the new ZY1-02D hyperspectral data. Summarizing the pre-
vious research results, this study established a set of TN content estimation processes and
methods based on ZY1-02D hyperspectral remote sensing data from spectral reﬂectance
transformation processing, spectral band selection, and model construction methods. In
order to make full use of the computational spectral data obtained by spectral reﬂectance
transformation and feature selection, this study also proposed the use of characteristic
spectral combination data for the estimation of TN content. Additionally, this study aimed
to tackle the problem of possible redundant information in the characteristic spectral
combination data, and proposed performing secondary feature selection on the character-
istic spectral combination data to remove invalid variables and improve the accuracy of
model estimation.
108


---

Agronomy 2023, 13, 1842
In this work, by comparing previous studies, the ZY1-02D hyperspectral data were
transformed using four widely used techniques: the original reﬂectance, the inverse re-
ﬂectance, the natural logarithm of the reﬂectance, and the ﬁrst-order derivative reﬂectance.
The LASSO technique was used to extract the primary spectral characteristics for individual
spectral reﬂectance transform data, and a ﬁrst attempt was made at secondary feature
extraction using the DE algorithm for LASSO feature spectral band combination data.
Finally, based on the chosen characteristics, the MLR, PLSR, and SVM models were used
to estimate the TN content based on the selected characteristics, and the best model was
selected to map the TN content. These were the key goals: (1) to investigate the best spectral
reﬂectance transformation methods for different models; (2) to compare the estimation of
all bands of a single spectral reﬂectance transformation with the LASSO feature bands;
and (3) to investigate the model estimate capabilities of secondary feature selection for a
combination of LASSO feature bands using the DE technique.
2. Materials and Methods
2.1. Study Area
In this study, the construction area of high-standard basic farmland in central Henan
Province, China, which is located between 34◦16′ and 34◦40′ N and 113◦20′ and 113◦54′ E
(Figure 1), was used as the study area. The terrain is relatively elevated in the east, with
hills in the center and mountains in the west, and with elevations ranging from 78 to 787 m.
The area is one of the major grain-producing areas in Henan Province, with an average
annual temperature of 14.4 ◦C and a mild monsoon environment. The primary crops grown
there are soybeans, maize, and wheat.
2.2. Soil Sample Acquisition and TN Content Determination
Using the ﬁve-point sampling technique (collect soil samples at the center and four
corners of a rectangular area of 30 m × 30 m and mix the ﬁve samples evenly as the
ﬁnal collected soil sample), 595 soil samples were gathered at depths of 0–20 cm in the
research area in March 2021 and their positions were recorded (Figure 1c). The soil samples
were sieved to remove crop roots, gravel, and other contaminants and allowed to dry in
a chamber, and then the total nitrogen content of the soil samples was determined using
an automatic Kjeldahl nitrogen analyzer [34]. At the same time, the amounts of heavy
metals (cadmium, mercury, arsenic, lead, chromium, copper, nickel, and zinc) and other
soil nutrients (organic matter, total phosphorus, total potassium, and pH value) in the soil
samples were also determined.
2.3. ZY1-02D/AHSI Remote Sensing Image Collection and Pre-Processing
Soil sampling was conducted in March 2021, which is when winter wheat was the
dominant crop in the study area. This is the time when young winter wheat seedlings
turn green and begin to grow. Considering the inﬂuence of the soil sampling time and
clouds on the image quality, hyperspectral remote sensing images acquired by the ZY1-
02D/AHSI sensor on 28 January 2021 (Figure 1c) were the closest high-quality images to
the soil sampling time, and they were taken at a time when wheat and other crops were
growing slowly in winter and the plants were short and did not cover the ground. The
soil surface reﬂectance obtained with hyperspectral satellites during this period was less
affected by crops and was similar to the spectral reﬂectance of bare soil; therefore, this
study was based on the images from this period for the estimation of TN content in the
study area. The ZY1-02D/AHSI sensor’s parameters are listed in Table 1. The satellite
operated in a Sun-synchronous orbit and acquired hyperspectral images in 166 spectral
channels over a swath width of 60 km. The spectrum range covered was between 400 and
2500 nm. The resulting images comprised 90 channels between 1055 and 2500 nm with
a resolution of 20 nm and 76 spectral channels between 400 and 1040 nm with a spectral
resolution of 10 nm.
109


---

Agronomy 2023, 13, 1842
 
Figure 1. Maps of the research site. (a) Map of China, where the blue area is Henan Province;
(b) map of Henan Province; (c) hyperspectral ZY1-02D/AHSI image of the research area, together
with the locations of the soil sampling sites (in this study, only the reﬂectance data of satellite images
in cultivated areas were extracted for experimentation, excluding buildings and other areas).
Table 1. Device parameters of ZY1-02D/AHSI.
Items
Parameters
Date of launch
12 September 2019
Spectral bands
76 (VNIR), 90 (SWIR)
Spectral range (nm)
400–2500
Spectral resolution (nm)
10 (VNIR), 20 (SWIR)
Spatial resolution (m)
30
Swath width (km)
60
Revisit cycle (d)
3
The images were pre-processed to improve their quality and reduce the effects caused
by weather and atmospheric factors. The images were radiometrically and atmospherically
corrected and orthorectiﬁed using ENVI v5.3. Subsequently, to determine the reﬂectance
110


---

Agronomy 2023, 13, 1842
value of the hyperspectral pictures corresponding to the coordinates of the soil sampling
location, ArcGIS v10.5 was utilized. In this study, three spectral bands that overlap with
VNIR and SWIR and four bands near 1400 nm and 1900 nm that are strongly inﬂuenced by
atmospheric water absorption (two bands near 1400 nm: B100 and B101 at 1391.65 nm and
1408.49 nm, and two bands near 1900 nm: B130 and B131 at 1896.11 nm and 1912.97 nm)
were used, for a total of 159 experimental spectral bands.
2.4. Methodology
In this study, the TN estimation using satellite hyperspectral imagery consisted of the
following three main steps: (1) data acquisition and pre-processing, as well as preparation
of soil sampling points and remote sensing image data (as described in Sections 2.2 and 2.3
above); (2) data processing, spectral reﬂectance transformation, and feature extraction;
(3) and TN content model estimation and mapping. The experimental approach for this
investigation is shown in a ﬂow chart in Figure 2.
Figure 2. Flow chart of the experimental steps.
111


---

Agronomy 2023, 13, 1842
2.4.1. Spectral Reﬂectance Transformation
To identify the sensitive links between TN content and spectral reﬂectance and em-
phasize distinctive spectral bands, it is crucial to transform the spectral data. In this study,
the inverse reﬂectance (IR), the natural logarithm of the reﬂectance (NLR), and the ﬁrst-
order derivative reﬂectance (FDR) were used to transform the original reﬂectance (OR)
values. Spectral transformation processing can increase spectral sensitivity and aid in
increasing models’ predictive ability [35]. The equations for the different transformations
are shown below:
IR(λi) = 1
λi
(1)
NLR(λi)= LnR(λi)
(2)
FDR(λi) = R(λi+1) −R(λi−1)
2Δλ
(3)
where λi−1, λi, and λi+1 are the wavelengths of band i and its adjacent bands; Δλ indicates
the interval between two adjacent wavelengths; IR(λi) is the inverse reﬂectance of wave-
length λi; NLR(λi) is the natural logarithmic reﬂectance of wavelength λi; and FDR(λi) is
the ﬁrst-order derivative reﬂectance of wavelength λi.
2.4.2. Selection of Spectral Feature Variables
According to previous research, the identiﬁcation of distinctive spectral characteristics
is one of the key techniques for estimating the concentration of soil components using
hyperspectral data [36,37]. It is essential to choose the proper feature variables in order to
ensure the precision of the model estimation. TN content and spectral reﬂectance values
have a complicated, non-linear relationship. Thus, in this work, the TN content feature
bands were selected using non-linear algorithms (LASSO and DE). The LASSO algorithm
was used for the initial feature selection of the above four sets of spectral reﬂectance data.
Then, the DE algorithm combined with a predictive model was used to perform secondary
feature selection from the feature band combinations selected using LASSO. The LASSO
and DE algorithms were implemented using Python 3.8 and are described below.
LASSO is a paradigm-based algorithm in which a 1-paradigm regularization penalty
term was introduced on top of the ordinary least squares function to constrain the resid-
ual sum of squares [38], which could successfully reduce the dimensionality of the data
and resolve sparsity issues with high-dimensional data. To carry out feature selection,
the estimation was compressed using a penalty function that compressed the regression
coefﬁcients. The coefﬁcients of the less-sensitive variables were adjusted to zero when
the total absolute value of the regression coefﬁcients was less than a speciﬁc value. The
following is a mathematical deﬁnition of the LASSO algorithm.
argmin
ϱ
⎧
⎨
⎩
n
∑
i=1

pi −
m
∑
j=1
hijXj
2⎫
⎬
⎭
subject to
m
∑
j=1
Xj
 ≤ε
(4)
where the numbers n and m denote the samples and variables, respectively; the indepen-
dent and dependent variables for each sample are denoted by hij and pi; and ε and Xj are
the critical and speciﬁc gravity values.
The DE method, which is a global optimization approach, was initially put forward
by R. Storn and K. Price [39]. It is extensively utilized in many domains because of its
straightforward structure, implementation, quick convergence, and robustness. Some
academics have also employed the method for feature variable selection [40]. The DE
algorithm is a population-based heuristic search algorithm. Its fundamental premise is
112


---

Agronomy 2023, 13, 1842
to produce candidates for selection through individual variations within a population,
followed by crossover and selection operations to accomplish population evolution. In
order to advance to the next generation and determine the optimal model variable selection,
the DE algorithm goes through an evolutionary process, which is depicted in Figure 3 and
comprises mutation, crossover, and selection processes.
Figure 3. DE algorithm’s ﬂow chart.
Some of the expressions for the calculation of the DE algorithm are shown below:
(a)
Initializing the population: M individuals, each made up of an n-dimensional vec-
tor, are created uniformly and randomly in the solution space. The vector and the
j-th dimensional value assigned to the i-th individual, respectively, are given in
Equations (5) and (6):
Xi(0) = (xi,1(0), xi,2(0), xi,3(0), . . . ,xi,n(0))
i = 1, 2, 3, . . . , M
(5)
Xi,j(0) = Lj_min + rand(0, 1)

Lj_max −Lj_min

i = 1, 2, 3, . . . , M;j = 1, 2, 3 . . . , n
(6)
where Xi(0) is the i-th individual; j denotes the j-th dimension; M denotes the popula-
tion size parameter; n denotes the optimization dimension; Lj_min and Lj_max are the
lower and upper bounds of the j-th dimension, respectively; and rand(0, 1) denotes a
random number on the interval [0, 1].
(b)
Mutation operation: The DE algorithm implements an individual mutation operation
through a difference strategy. Equation (7) shows the vector mutation operation for
each individual:
Wi(G + 1) = Xc1(G)+Z(Xc2(G) −Xc3(G))
(7)
113
