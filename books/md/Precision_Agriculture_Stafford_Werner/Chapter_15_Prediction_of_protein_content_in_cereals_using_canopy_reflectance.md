# Prediction of protein content in cereals using canopy reflectance

*Source: Precision Agriculture (Stafford & Werner), pages 90-95*

Prediction of protein content in cereals using canopy reflectance
Thomas Börjesson and Mats Söderström
Svenska Lantmännen, SE-531 87 Lidköping, Sweden
thomas.borjesson@lantmannen.se
Abstract
Within-field differences in protein content in cereals can be extensive and the pattern can vary
between years. If the differences could be taken into account at harvest, large benefits could be
foreseen for farmers, e.g. specific protein goals could be met with grain from some parts of a field
at least. In this investigation, calibration models were developed to predict protein content at
harvest based on reflection data collected from field trials in 2001 using a Hydro handheld sensor.
Models were developed for malting barley and milling wheat. The models were cross-validated and
validated with reflection data collected with a tractor-mounted Hydro N-Sensor in 2002 from
ordinary fields. The best results were obtained when reflection data collected at Zadoks stage 69
were used. For wheat, models for individual varieties were better than models including two
varieties and for barley, the addition of precipitation data improved the models. A model based on
data from Tarso wheat was the best model based on cross-validation of handheld sensor data. On
the other hand, when validating models with Hydro N-Sensor in ordinary fields, a malting barley
model performed better than the wheat model.
Keywords: cereals, protein, canopy reflectance, prognosis, prediction
Introduction
Within-field differences in protein contents of cereal crops can be extensive and the pattern
can vary between years (Stafford, 1999). It could be advantageous for farmers if these differences
were retained and kept separate at harvest, thus potentially avoiding underachievement of the
malting barley or milling wheat protein target for the whole lot.
To retain the differences, fields could be divided into management zones that are harvested
separately based on information collected during the growing season. Hansen et al. (2002) used
canopy reflectance at Zadoks stages 28 to 50 (Zadoks et al., 1974) to predict yield and protein
content in spring barley and winter wheat. The prediction of protein content was quite successful
in wheat but not in barley. The regression coefficient for the relationship between predicted and
measured protein content was quite high in wheat (r2 = 0.57) but lower in barley (r2 = 0.21). One
problem discussed by these authors is that environmental factors late in the growing season could
influence the protein content and that a later measurement might be beneficial. In an unpublished
Swedish study, ears were collected before harvest and analysed in the laboratory to investigate
whether such analyses could be used to predict the quality of the coming harvest. Analyses of
samples taken about 2 weeks before harvest gave a good indication of the protein content at harvest.
Canopy reflectance data collected with a CROPSCAN sensor (CROPSCAN Inc., USA) some time
after flowering of malting barley were also highly correlated with protein content at harvest,
provided data from different varieties were kept separate. The Hydro N-Sensor is today extensively
used in Sweden (20 000 ha in 2002) as a tool to provide information for spreading supplementary
N-fertilizers according to within-field differences in demand. The aim of the present study was to
investigate whether the equipment could also be used for prognosis purposes.
Precision Agriculture
89


---

Materials and methods
During 2001, measurements in 6 malting barley and 6 milling wheat field trials at different
locations in Sweden were made with a handheld sensor from Hydro. Measurements were made at
Zadoks development stages 32 (malting barley only) 45, 69 and 87. Threevarieties of wheat
(Tarso,Kosack and Kris) and two barley varieties (Wikingett and Astoria) were used and two
(wheat) or three (barley) fertilization levels. These fertilization levels were not identical at all
locations for wheat. At three locations 145 kg and 190 kg N/ha were applied, at two locations 150
and 180 kg N/ha and at one location 150 and 200 kg N/ha. In the barley trials, the three levels were
always 70, 100 and 130 kg N/ha. In wheat the treatments were performed in duplicate at 3 locations
and 4 times in 3 locations. In the latter cases, only one variety was cultivated at each location. In
total 48 plots of wheat were measured. Each treatment was performed in duplicate, giving in total
72 plots of barley. The handheld equipment is similar to the tractor-mounted N-Sensor used for site-
specific spreading of nitrogen fertilizers and is designed for research purposes. Reflectance at 8
different wavelengths between 460 and 810 nm and 4 different preset quotients used for fertilizer
recommendation purposes, “IR/R”, “IR/G”, “Si1” and “Si2” were used as input data. IR/R is the
reflectance at 780 nm divided by the reflectance at 670 nm and IR/G is the quotient 780 nm/550
nm. Si1 and Si2 are preset wavelength quotients that can be logged from the standard Hydro N-
Sensor. Precipitation data were also collected from the field trial locations. Even if it was not
generally known how these quotients are estimated, it was of interest to include them in this work
due to the widespread practical use of the Hydro N-Sensor. In 2002, reflectance data were recorded
with a tractor-mounted Hydro N-Sensor from 3 malting barley and 3 milling wheat fields at
different locations in Sweden at approximately development stage 69. This equipment only
recorded the preset quotients “Si1” and “Si2”. Models were constructed based on the data collected
in 2001 using partial least squares (PLS) algorithms (Geladi & Kowalski, 1986; Höskuldsson,
1988). The programme used was SIMCA-P 9, Umetrics, Umeå, Sweden. The models were cross-
validated (leave-one-out) with the data collected in 2001 (Wold, 1978) and the ability to make
predictions for protein content at harvest using sensor data collected at different stages was
compared. A common way to evaluate predictions obtained from PLS models is to compare the
standard error of prediction (SEP), which is obtained from the programme and the standard
deviation of the reference data and the range in reference data. Two statistics were calculated: the
RPD value, which is the standard deviation of the reference data divided by the SEP and the RER
value, which is the range in the reference data divided by the SEP. The RPD should ideally be at
least 3 and the RER at least 10 (Williams and Sobering, 1996). In these models, all available data
were used. Models to be validated with the tractor-mounted sensor, on the other hand, were built
on the quotients “Si1” and “Si2” only. Management zones were constructed with different predicted
levels of protein content within the zones through export of data from the Hydro N-Sensor and
mapping in ArcGIS Geostatistical Analyst using ordinary kriging (Johnston et al., 2001).
Results and discussion
Cross-validations in 2001 showed that both for milling wheat and malting barley a measurement
just after heading, Zadoks stage 69, gave the best predictions, r2 = 0.49 for barley and 0.59 for
wheat (Figures 1 and 2).
Earlier or later measurements, i.e. at stages 45 and 87 respectively, resulted in worse predictions
both for barley and wheat. The regression coefficients were in these cases between 0.25 and 0.42.
Predictions using stage 69 were improved for barley by adding precipitation data for the three
summer months (Figure 3). For wheat, no such improvement was obtained, but variety-specific
models gave better results. With a model based on the variety Tarso alone, an r2 value of 0.76 was
obtained (Figure 4).
90
Precision Agriculture


---

Precision Agriculture
91
Figure 1. Observed and predicted protein contents in barley from 72 trial plots at 6 locations in
Sweden. Predicted values were generated with a cross-validated PLS-model based on
measurements with a Hydro handheld sensor at Zadoks stage 69.
Figure 2. Observed and predicted protein contents in wheat from 48 trial plots at 6 locations in
Sweden. Predicted values were generated with a cross-validated PLS-model based on
measurements with a Hydro handheld sensor at Zadoks stage 69.
9
10
11
12
13
14
15
9
10
11
12
13
14
15
Observed protein content (% of dw) 
r
2 = 0.49
9
10
11
12
13
14
15
9
10
11
12
13
14
15
Observed protein content (% of dw)
Predicted protein 
content (% of dw)
r2= 0.59
Figure 3. Observed and predicted protein contents in barley from 72 trial plots at 6 locations in
Sweden. Predicted values were generated with a cross-validated PLS-model based on
measurements with a Hydro handheld sensor at Zadoks stage 69 and precipitation data.
9
10
11
12
13
14
15
9
10
11
12
13
14
15
Observed protein contents (% of dw)
Predicted protein 
contents (% of dw)
r2 = 0.69


---

Only the model based on Tarso wheat was in the region that would render it acceptable for routine
use (RPD = 2.63 and RER = 10.7). The coefficients for the model (Figure 5) showed that the
qoutients and the shorter wavelengths were those influencing the model the most.
Validations in 2002 were successful for barley, i.e. zones made from the different predicted protein
contents were in agreement with actual protein content in grain samples collected just before
harvest. An example from one of the fields is given in Figure 6. It can be seen that the predicted
level of protein was generally too low, but the within-field variability corresponded fairly well
between predicted and measured protein content.
In wheat, the prediction was only successful in one of the fields. In the rest, the results were
reversed, i.e. in zones with low predicted protein contents, high protein contents were encountered
and vice versa. The reason for this might be that 2002 was drier than 2001 and that maturing-related
colour changes, which started earlier in weak, high-protein parts of the fields, affected the
reflectance. At present, the models are not good enough for use in routine applications and should
be improved by adding more data. Besides data from field trials, data from ordinary fields should
also be included. The circumstances that led to reversed results in two wheat fields must also be
examined further.
92
Precision Agriculture
Figure 4. Observed and predicted protein contents in Tarso wheat from 28 trial plots at 5
locations in Sweden. Predicted values were generated with a cross-validated PLS-model based
on measurements with Hydro handheld sensor at Zadoks stage 69.
Figure 5.Coefficients for the variables in the PLS-equation used for prediction of protein content
in Tarso wheat.
9
10
11
12
13
14
15
9
10
11
12
13
14
15
Observed protein contents (% of dw)
Predicted protein 
content (% of dw)
r2 = 0.76
-0.15
-0.1
-0.05
0
0.05
0.1
0.15
IR/R 
IR/G 
Si1 
Si2 
R460 
R510 
R550 
R620 
R680 
R710 
R760 
R810 


---

Conclusions
This study showed that canopy reflectance in cereals at approximately Zadoks stage 69 can be a
valuable tool for prediction of within-field differences in protein content.
The method can be improved if data from the sensors are combined with data describing season-
specific environmental conditions. Variety-specific models also seem to be beneficial.
Models that are useful for ordinary tractor-mounted N-Sensor measurements could be developed
using data collected with a handheld sensor in field trials.
References
Geladi, P., and Kowalski, B.R. 1986. Partial least squares regression: A tutorial. Analytica Chimica Acta 185
1-17.
Hansen, P.M., Jörgensen, J.R. & Thomsen, A. 2002. Predicting grain yield and protein content in winter wheat
and spring barley using repeated canopy reflectance measurements and partial least squares regression.
Journal of Agricultural Science 138 1-12.
Höskuldsson, A. 1988. PLS regression methods. Journal of Chemometrics 2 211-228.
Precision Agriculture
93
Figure 6. Zones with different predicted protein content: below 9 %; 9-10 % and 10-11 %, in a
malting barley field and measured protein content in grain samples taken at different spots in the
field.


---

Johnston, K., Ver Hoef, J. M., Krivoruchko, K. & Lucas, N. 2001. Using Geostatistical Analyst. ESRI Inc.,
Redlands, California, 300 pp.
Stafford, J.V. 1999. An investigation into the within-field spatial variability of grain quality. In: Proceedings
of the 2nd European Conference on Precision Agriculture. ed. J V Stafford. Sheffield Academic Press,
Sheffield, UK, pp. 353-361.
Williams, P. & Sobering, D. 1996. How do we do it: a brief summary of the methods we use in developing near
infrared calibrations. In: Near Infrared Spectroscopy: The Future Waves. Eds. Davies, A.M. C. and
Williams, P. NIR Publications, Chichester, UK, Montreal, Canada, pp. 185-188.
Wold, S. 1978. Cross-validatory estimation of the number of components in factor and principal components
models. Technometrics 20 397-405.
Zadoks, J.C., Chang, T.T. and Konzak, C.F. 1974. A decimal code for the growth stages of cereals. Weed
Research 14 415-421.
94
Precision Agriculture
