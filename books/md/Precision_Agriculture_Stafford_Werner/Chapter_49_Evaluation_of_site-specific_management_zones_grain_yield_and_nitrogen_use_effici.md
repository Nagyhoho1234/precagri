# Evaluation of site-specific management zones: grain yield and nitrogen use efficiency

*Source: Precision Agriculture (Stafford & Werner), pages 298-303*

Evaluation of site-specific management zones: grain yield and
nitrogen use efficiency
A. Hornung1, R. Khosla1, R. Reich2 and D. G. Westfall1
1Department of Soil & Crop Sciences, Colorado State University, Fort Collins, CO 80523, USA
2Department of Forest Sciences, Colorado State University, Fort Collins, CO 80523, USA
rkhosla@colostate.edu
Abstract
Recent research in precision agriculture has focused on the use of management zones for variable
application of crop inputs. We developed and evaluated a new technique, “site-specific
management zones” (SSMZ), of delineating production level management zones. This study
compared the new SSMZ technique with a commercially available soil color management zone
(SCMZ) technique, and investigated the optimum N-management strategy. The study was
conducted on a 28-ha irrigated continuous maize (Zea mays L.) field in Colorado, USA over two
years. The results indicate that the variable yield goal approach of managing N on existing SCMZ
technique was the most efficient way of managing N.
Keywords: management zones, grain yield, variable-rate nitrogen, irrigated maize.
Introduction
Recent research in the area of precision agriculture has focused on the use of management zones
as a more economical approach to define regions within a farm field for variable application of
crop inputs. Several studies have indicated that management zones could be used as an alternative
to grid soil sampling to develop nutrient maps for variable rate fertilizer applications (Khosla and
Alley, 1999; Khosla et al., 2002). Management zones are defined as sub-regions of a field that
express a homogenous combination of yield-limiting factors for which a single crop input is
appropriate to attain maximum efficiency of farm inputs (Doerge, 1999). The determination of a
sub-region of a field is difficult due to the complex combination of factors that may affect crop
yield.
Numerous management zone techniques have been identified and tested for their effectiveness in
developing prescription maps and managing variability. One technique that has been proposed
includes utilization of soil survey maps to define N management zones (Franzen et al., 2000).
Another technique for varying crop inputs within farm fields is using distinctions in topography
or landscape positions (Kravenko and Bullock, 2000). Likewise, an in-situ method utilizing the
application of electromagnetic induction to measure apparent soil electrical conductivity to
delineate management zones has been evaluated (Sudduth et al., 1998). In Colorado, Fleming et
al., (1999) evaluated the management zone techniques based on soil color reflectance, topography,
and the farmer’s past production experience. The technique evaluated by Fleming et al., (1999) is
now commercially available (Centrak’).
The use of yield monitor data has been questioned as an approach to delineate management zones.
Agricultural producers understand that yield monitoring in one of the most precise measures of in-
field variability. It accurately quantifies and identifies the low and high yield production areas in
the field. Unfortunately, practical application of yield mapping to identify zones has been limited
by spatial and temporal variation in measured crop yield (Huggins and Alderfer, 1995). Many
studies have demonstrated that yields are not consistent between years (Colvin et al, 1997; Lark
et al., 1998). Although the grain yield data layer by itself may not be a good parameter to delineate
Precision Agriculture
297


---

management zones, yield maps have been helpful in identifying generalized areas of low, medium,
and high yield productivity (Lark et al., 1998). Coupling the grain yield data layer with various
other stable soil physical and chemical properties may capture variability associated with both crop
and soil parameters. This new approach may result in delineation of more precise management
zones.
The objectives of this study were: (i) to compare the new site-specific management zones (SSMZ)
technique with a commercially available soil color management zone (SCMZ) technique, and (ii)
to determine the optimum N-management strategy within the technique that most accurately
describes the crop production parameters, grain yield, and nitrogen use efficiency.
Materials and methods
The study was conducted on a center-pivot sprinkler irrigated continuous maize field in
northeastern Colorado, USA in 2001 and 2002. Two techniques of delineating management zones
were used to identify areas of high, medium, and low-yield productivity in the field (Figure 1). The
GIS data layers used to delineate management zones based on new SSMZ technique were: multi-
spectral bare-soil imagery; soil organic matter; soil cation exchange capacity; soil texture (sand,
silt, and clay content); and previous year’s yield monitor map. Stepwise regression procedures were
used to select a set of bands (Red, Green, Blue, and Near Infra-red) from multi-spectral imagery
to describe the large-scale variability in field data. The errors associated with the regression
equations were modeled using binary regression trees.
A surface for each variable was generated using the regression equations and binary trees. The
residuals were assumed to be independent and identically distributed normal variates with mean
of zero and constant variance sigma2. The residuals were also assumed to be spatially independent.
Finally, productivity level management zones (high, medium and low-yield) were created using the
multivariate k-means clustering algorithm (Reich, 2000) using all GIS data layers. The
commercially available SCMZ technique utilized panchromatic bare-soil imagery, field
topography, and farmer’s past production experience as the three GIS data layers to delineate
management zones (Fleming et al., 1999; Khosla et al., 2002).
Six nitrogen management strategies were utilized to evaluate the two management zone techniques
in this study. Experimental strips were laid out spanning the length of the center-pivot sprinkler
irrigated field. The N management strategies were: uniform N application at (i) recommended rate
and (ii) 0.5x recommended rate; and variable N application based on (iii) grid soil sampling; (iv)
constant yield goal; (v) variable yield goal approach; and (vi) the control, 0 N application. Grid
soil sampling was done at 0.4ha grid using a non-aligned systematic random sampling design
298
Precision Agriculture
 
 
 
 
 
 
 
 
A 
B 
Figure 1. Two techniques of management zone delineation on 28 ha study site. A: SSMZ technique
and B: SCMZ technique. Low yield productivity = dark gray; Medium yield productivity = light
gray; High yield productivity = white.


---

(Farm GPS™). One composite soil sample consisting of eight cores was acquired from each grid
cell. Soil samples were analyzed for NO3
--N, O.M., texture, and CEC from a commercial soil
testing laboratory. Recommended N rates for uniform N application were determined based on
Mortvedt et al., (1996) N recommendation algorithm for calculation of N fertilizer applications:
N rate (lbs/ac) =35+(1.2*EY)-(8*soil ppm NO3
-)-(0.14*EY*OM)-(other N credits)
(1)
where EY is expected yield (bu/ac), OM is organic matter (%), and other N credit refers to previous
leguminous crop, past manure application, etc. Maize grain was harvested using a GPS-equipped
yield monitoring system. Grain yield data were cleaned for errors and were averaged using a 5 pixel
sliding average to minimize the variability in grain yield data due to lag errors (Pierce, et al., 1997).
Grain yield data were sub-sampled using a sample size of n=40 within each management zone.
Bootstrapping was used to obtain grain yield variance estimate for each management zone (Efron
and Tibshirani, 1993). For objective 1, a two-tailed t-test was used to test the significant
difference in performance of management zone techniques SCMZ and SSMZ. For objective 2,
nested analysis of variance was used to identify the relationship between N-rate applications.
Apparent N-use-efficiencies (ANUE) were calculated for each N management strategy as ANUE
= yield of the fertilized plot (kg ha-1) ÷ quantity of N applied (kg ha-1) (Khosla et al., 2002).
Results and discussion
The study site was responsive to N applications in both years (Figure 2). The grain yields varied
from as low as 9.8 to as high as 15.5 Mg ha-1 over two years. The N response curve shows that in
2001 the highest grain yield of 11.7 Mg ha-1 was much lower than the highest grain yield of 15.5
Mg ha-1 observed in year 2002 (Figure 2). This could be attributed to a hailstorm event that
occurred during the late reproductive stage of the maize crop in 2001. However, the N-response
curves for both years followed a similar trend. They reached a highest grain yield point and started
to show signs of negative response to higher application of N-rates.
The grain-yield differences observed in each productivity zone (high, medium, and low) for various
N management strategies under the two management zone delineation techniques are presented in
Table 1. A positive number indicates that technique 1 (SCMZ) had a higher grain yield response
for that particular zone and corresponding treatment as compared to the new SSMZ technique. For
both years, technique 1 (SCMZ) was more effective in managing variability of the 28 ha study site.
Compared to the new SSMZ technique, SCMZ in 2001 was more effective in identifying areas of
high and medium productivities, while in 2002, it identified areas of high and low productivities
more effectively. This shift in identification of areas of various productivities from 2001 to 2002
Precision Agriculture
299
 
 
 
 
 
 
 
 
 
 
y = -0.0002x2 + 0.0304x + 9.7499
R2 = 0.6007
9.50
10.50
11.50
12.50
0
50
100
150
N-rate (kg/ha)
Grain Yield (Mg/ha)
y = -7E-05x
2 + 0.0354x + 10.745
R
2 = 0.8034
10.00
12.00
14.00
16.00
0
50
100
150
200
250
N-rate (kg/ha)
Grain Yield (Mg/ha)
A 
B
Figure 2. Maize grain yield response to applied N on 28 ha study site.A. 2001 and B. 2002.


---

could be attributed to the dynamic nature of the new SSMZ technique. The new technique
incorporates last year’s yield map as one of the GIS data layers in the delineation process.
Based on 2 years of data in this study, the newer technique (SSMZ) of delineating management
zone was in-conclusive in its ability to delineate productivity level management zones. This could
be attributed to the unsupervised process of delineating management zones, such that all GIS data
layers were weighted equally. The resulting management zone map did not always reflect the
generalized zones observed in last year’s yield map as suggested by Lark et al. (1998). Developing
a mechanism of allocating appropriate weight to each GIS data layer may alleviate this fallacy.
Table 2 presents grain yield and apparent N use-efficiencies (ANUE) observed for all N
management strategies. For both years, the management zone approaches (i.e., CYG, and VYG)
were equally or more productive in terms of grain yield compared to grid sampling based and
uniform N strategies. For both 2001 and 2002, the ANUE values were the best for the VYG N
application strategy. Values of ANUE of 202 and 131 for the 0.5 x recommended N-rate strategy
did not achieve the highest grain yield and therefore was not the most efficient N management
strategy. As anticipated, the VYG spatially optimized the N requirements of the crop based on each
productivity level zone.
Conclusion
The existing soil color management zone (SCMZ) technique was found to be more effective in
managing variability compared to the new site-specific management zone (SSMZ) technique on
our study site. The variable yield goal approach of applying N was found to be the most efficient
way of managing nitrogen in this study. The SCMZ technique successfully identified high and
medium, or high and low productivity areas in this 2-year study. Incorporating last year’s yield map
300
Precision Agriculture
Table 1. Grain yield differences in Mg ha-1 between two techniques of management zone
delineations (SCMZ-SSMZ) for 2001 and 2002.
Management zone
CYG1
VYG1
Recommended
1/2 Recommended
Control2
Year 2001
High
-0.06
0.82*
0.38*
0.63*
0.50
Medium
0.50*
-0.25*
0.13
--
0.44*
Low
-0.50*
-0.63*
-0.38
-0.25
-0.44
Year 2002
High
-0.18
0.03
1.56*
--
--
Medium
-0.90*
-0.31
-0.82*
--
--
Low
0.32
0.96*
0.82*
--
--
1The CYG treatment refers to a constant expected yield goal for all three zones, thereby
receiving low and high N rates for the high and low productivity zones.The VYG treatment refers
to a variable expected yield goals for all three zones, thereby receiving high and low N rates for
the high and low productivity zones.
2Grid soil sampling based N strategy was not used for evaluating the effectiveness of the two
management zone delineation techniques.Uniform strategies were included to identify the ability
of the zones themselves to differentiate grain yield into low, medium, and high-yield.
--Indicates data not available
* Indicates significant difference at 0.05 level.


---

Precision Agriculture
301
Table 2. Nitrogen management strategies, corresponding N application rates, grain yield, and
apparent N-use-efficiency (ANUE) for 2001 and 2002.
N management 
N Rate Range 
Weighted N Rate1
Weighted Yield1
ANUE2
treatment
(kg N ha-1)
(kg N ha-1)
(Mg ha-1)
Management Zone Technique I (SCMZ); 2001
CYG3
61 - 66
63
11.09a
175
VYG3
15 - 89
51
10.94ab
215
Grid Sampling
109 - 149
133
10.97ab
83
Recommended
102
102
10.96ab
107
1/2 Recommended
50
50
10.62b
212
Control
0
0
10.29c
N/A
Management Zone Technique II (SSMZ); 2001
CYG3
48 - 86
67
11.13a
166
VYG3
41 - 71
57
10.91ab
192
Grid Sampling
109 - 149
133
10.97ab
83
Recommended
102
102
10.75b
105
1/2 Recommended
50
50
10.10c
202
Control
0
0
9.82c
N/A
Management Zone Technique I (SCMZ); 2002
CYG3
187 - 212
196
14.81a
76
VYG3
143 - 186
166
14.80a
89
Grid Sampling
0 - 232
192
13.78c
72
Recommended
202
202
14.56b
72
1/2 Recommended
101
101
13.25d
131
Control
0
0
10.82e
N/A
Management Zone Technique II (SSMZ); 2002
CYG3
194 - 208
201
15.21a
76
VYG3
140 - 194
177
14.90a
84
Grid Sampling
0 - 232
192
13.78c
72
Recommended
202
202
14.23b
70
1/2 Recommended
101
101
13.25d
131
Control
0
0
10.82e
N/A
1Weighted mean N rate and yield values were based on the proportion of high,medium,and low
management zone areas delineated for the entire field. The grid sampling mean N rate was
weighted according to discrete N rate areas within the experimental strip.
2The apparent nitrogen use efficiency (ANUE) of the applied N fertilizer was estimated as (yield
of the fertilized plot, kg ha-1) ÷ (quantity of N applied, kg ha-1).
3The CYG treatment refers to a constant expected yield goal for all three zones, thereby
receiving low and high N rates for the high and low productivity zones.The VYG treatment refers
to a variable expected yield goals for all three zones, thereby receiving high and low N rates for
the high and low productivity zones.
Within a column, different letters are significantly different at the 0.05 level using Bonferroni’s
method of adjusting for multiple comparisons (Kuehl, 2000).


---

with other soil GIS data layers was not advantageous to further improving the delineation of
production level management zones.
References
Centrak. Software for delineating soil color based management zones. Centennial Ag Fertilizer Dealer, Kersey,
CO. USA.
Colvin, T.S., K.B. Jaynes, D.L. Karlen, D.A. Laird, and J.R. Ambuel. 1997. Yield variability within a central
Iowa field. Transactions of American Society of Agricultural Engineers 40(4) 883-889.
Doerge, T. 1999. Defining management zones for precision farming. Crop Insights 8(21) 1-5.
Efron, B., and R.J. Tibshirani. 1993. An introduction to the bootstrap. Chapman and Hall Publishers, New York,
NY. 436p.
Fleming, K.L., D.G. Westfall, D.W. Wiens, L.E. Rothe, J.E. Cipra, D.F. Heermann. 1999. Evaluating farmer
developed management zone maps for precision farming. In: P.C. Robert, R.H. Rust, and W.E. Larson
(eds.) Proceedings 4th International Conference on Precision Agriculture. ASA, CSSA, and SSA,
Madison, WI., USA p. 335-343
Franzen, D.W., A.D. Halvorson, and V.L. Hofman. 2000. Management zones for soil N and P levels in the
Northern Great Plains. In: P.C. Robert, R.H. Rust, and W.E. Larson (eds.). Proceedings 5th International
Conference on Precision agriculture, ASA, CSSA, and SSA, Madison, WI., USA. CD-ROM.
Huggins, D.R., and R.D. Alderfer. 1995. Yield variability within a long-term corn management study:
implications for precision farming. In: P.C. Robert, R.H. Rust, and W.E. Larson (eds.) Site-specific
management for agricultural systems. Proceedings of the 2nd International Conference. ASA, CSSA, and
SSSA Madison, WI., USA. p. 417-426.
Khosla, R., and M.M. Alley. 1999. Soil-Specific Nitrogen Management on Mid-Atlantic Coastal Plain Soils.
Better Crops with Plant Food. 83(3) 6-7.
Khosla, R., K. Fleming, J.A. Delgado, T. Shaver, and D.G. Westfall. 2002. Use of Site Specific Management
Zones to Improve Nitrogen Management for Precision Agriculture. Journal of Soil and Water
Conservation. 57 (6) 513-518.
Lark, R. M.; Bolam, H. C. ; Stafford, J.V. 1998. Using yield maps to regionalise fields into potential
management units. In: P.C. Robert, R.H. Rust, and W.E. Larson (eds.) Proceedings of the 4th International
Conference on Precision Agriculture. ASA, CSSA, SSSA, Madison, WI, USA, pp. 225-238
Kravenko, A.N., and D.G. Bullock. 2000. Correlation of corn and soybean grain yield with topography and
soil properties. Agronomy Journal 92 75-83.
Kuehl, R.O. 2000. Design of Experiments: Statistical Principles of Research Design and Analysis. 2nd edition.
Duxbury Press at Brooks/Cole Publishing Company. Pacific Grove, CA 93950 USA.
Mortvedt, J.J., D.G. Westfall, and R.L. Croissant. 1996. Fertilizer suggestions for corn. Colorado State
University Cooperative Extension, Service in Action. No. 0.538. Published by Colorado State University,
USA.
Pierce, F.J., N.W. Anderson, T. S. Colvin, J.K. Schueller, D.S. Hamburg, and N.B. McLaughlin. 1997. Yield
Mapping. In: F.J. Pierce and E.J. Sadler (eds). The State of Site Specific Management for Agriculture.
American Society of Agronomy, Madison, WI., USA 211-243.
Reich, R.M. 2000. Introduction to spatial statistical modeling of natural resources. University Text. Colorado
State University. Fort Collins. USA.
Sudduth, K.A., N.R. Kitchen, and S.T. Drummond. 1998. Soil conductivity sensing on claypan soil:
comparison of electromagnetic induction and direct methods. In: P.C. Robert, R.H. Rust, and W.E. Larson
(eds.) Precision agriculture. Proceedings of the 4th International Conference, ASA, CSSA, and SSA,
Madison, WI., USA. 979-990.
302
Precision Agriculture
