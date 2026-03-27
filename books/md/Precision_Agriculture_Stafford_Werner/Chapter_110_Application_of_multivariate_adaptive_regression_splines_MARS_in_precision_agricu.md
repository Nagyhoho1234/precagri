# Application of multivariate adaptive regression splines (MARS) in precision agriculture

*Source: Precision Agriculture (Stafford & Werner), pages 678-683*

Application of multivariate adaptive regression splines (MARS)
in precision agriculture
K.M. Turpin1, D.R. Lapen2, E.G. Gregorich2, G.C. Topp2, N.B. McLaughlin2,W.E. Curnoe3 and
M.J.L. Robin1
1Department of Earth Sciences, University of Ottawa, Ottawa, Ontario, Canada K1N 6N5
2Eastern Cereal and Oilseed Research Center, Agriculture and Agri-food Canada, Ottawa, Ontario,
Canada K1A 0C6
3Kemptville College, University of Guelph, Kemptville, Ontario, Canada K0G 1J0
kturp080@uottawa.ca
Abstract
Water quality is a major concern. Some agricultural practices can contribute to the degradation of
water quality, particularly when fertilizers are not used efficiently. In order to properly manage
nitrogen in corn production systems, the factors that govern yield must be identified. The
multivariate adaptive regression spline (MARS) automated regression data mining method was
used to determine the environmental factors that governed corn yield for cash and livestock
cropping systems on clay loam soils in eastern Ontario, Canada during low yielding conditions in
2000. Statistically important variables included post-harvest soil water content, cone penetration
resistance, and to a lesser degree, elevation and total mineral soil N (NH4
+ + NO3
-) in spring prior
to planting. The MARS approach was deemed an acceptable, although time consuming approach
for: identifying interactions between potentially yield governing variables/indicators, elucidating
potential cause-effect processes, and identifying areas where soil physical constraints were
potentially more important than soil nitrogen in governing yield.
Keywords: MARS, soil properties, corn yield
Introduction
Site-specific management of nitrogen requires understanding of interactions between crop
response, soil physical properties, and soil nutrients. It is recognized that high relative soil water
contents and soil strength for fine-textured soils in eastern Ontario can be problematic with respect
to corn yield. Higher relative water contents i) reduce the air-filled porosity and subsequently limit
the oxygen diffusion to roots; ii) augment the leaching of nutrients out of the root zone and iii)
increase losses to the atmosphere by denitrification and volatilization (Topp et al, 1997; Glin´ski
and Stepniewski, 1985). Soil compaction is associated with higher bulk densities, higher soil
strength, and lower pore volumes. As a result, these factors can reduce soil aeration, impede root
growth, and decrease water and nutrient use efficiency.
The primary objective of this study is to determine, using a regression-based data mining method,
Multivariate Adaptive Regression Splines (MARS), (Friedman, 1991; Salford Systems, 1999)
important interactions between corn grain yield, selected soil physical properties and soil nutrients
for cash and livestock corn cropping systems on clay loam soils in eastern Ontario for a low
yielding year. This paper also examines the capability for MARS to help identify potentially
important factors governing corn grain yield, and identify critical independent variable value
thresholds at which environmental correlations perhaps change or become important. Such
information augments interpretation of cropping system impacts on yields as well as helps to
spatially delineate areas in the field where soil physical properties may override the importance of
nitrogen in crop production.
Precision Agriculture
677


---

Methods and materials
The study site is located at a tile-drained field located near Winchester, Ontario, Canada (lat.
45o03’N, long. 75o21’W). The field is organized into eight plots four of which are under corn (plots
1, 2, 7 and 8). Plot 1 and 2 are under cash production (sold for cash), while plot 7 and 8 are under
livestock production (used for livestock feed). The crop rotations under cash and livestock
production consist of corn-corn-soybean-wheat and corn-corn-alfalfa-alfalfa respectively. In
2000, plot 1 and 8 were in 1st yr. corn and plot 2 and 7 were in 2nd yr. corn. A total of 155 kg ha-
1 of ammonium nitrate was applied to all cash and livestock plots in spring, except for plot 7, which
received liquid manure in the previous fall; this plot received approximately 78 kg ha-1 of mineral
ammonium nitrate. All plots were conventionally tilled (i.e., mouldboard plowing in the fall with
cultivation in the spring). There were 31 soil measurement sites spaced 10 m apart down the center
of the long axis of each plot. Soil cores (0-0.15 m depth, one at each site), taken three times during
2000 (pre-planting in spring, near 6 leaf stage, and post-harvest), provided, bulk density and total
soil N. Total organic carbon and soil texture were determined from soil samples collected during
previous years. Elevations were measured over the field using a real-time kinematic (RTK) GPS
approach. A 1m x 1m gridded DEM was produced from the GPS data. The DEM was used to
estimate global catchment area according to methods described by Martz and de Jong, (1988). Post-
harvest soil water content and cone penetration resistance (to 40 cm depth) were measured
simultaneously using the TerraPoint® instrument (Topp et al., 2001). Penetration values
(measurement every 0.25 cm vertically) were averaged for depth increments of 0 to 0.15 m
(cultivation layer) and 0.15 to 0.25 m (“plow pan” zone). The corn plots were harvested with a plot
combine fitted with a grain weighing system. The plot combine was stopped every 10 m and the
total yield (t ha-1) was integrated over the previous 10 m of travel.
MARS is a highly automated regression analysis tool that fits splines to different intervals of the
independent variables to build a predictive model for continuous or binary dependent data. MARS
finds the optimal independent variables to use, optimal values where variable relationships change
(knots), and dominant variable interactions. Basis functions are used as predictors in the model.
These basis functions facilitate blanking-out low contribution regions of a variable, and allow for
model contribution over relevant regions. The form of the basis function is either
(1)
where, x is the predictor variable, c is the knot (region where the behavior of the function changes).
A statistically optimal MARS model is selected in a two-stage process: firstly, MARS builds an
overly large model. Starting with a constant, MARS increases the size of the model by adding basis
functions (see Eq. 1) that improve the model the most. This procedure is repeated until it reaches
a user-specified maximum number of basis functions. For each forward step, every possible knot
location for every variable is tested. The improvement is measured by the reduction in mean
squared error. Afterwards MARS deletes basis functions one at a time in order of least contribution
to the model until all have been dropped. This deletion step protects the model from over-fitting
the data. Over the backwards knot deletion process, a series of models of the form:
(2)
of different complexity, are created (am = coefficient, Bm = basis function, y^ = regression line, M
= number of basis functions). The optimal statistical model is selected using the concept of
678
Precision Agriculture
otherwise,
c,
 x
if
0
,
)
(
>


 −
=
−
+
c
x
c
x
 
or  
otherwise,
c,
 x
if
0
,
)
(
<


 −
=
−
+
x
c
x
c
 

=
∧
=
M
m
m
m
x
B
a
y
1
)
(
 


---

Generalized Cross-Validation (GCV). An optimal statistical model can be defined as one with the
lowest GCV measure. A penalty (degrees of freedom (df) charged per basis function) is used to
disadvantage the increased variance associated with increasing model complexity. The penalty is
determined by a genuine cross-validation procedure.
For this study, MARS models were generated by systematically changing the model settings. These
user-defined settings delineate the extent of model formulation and offer constraints on the
conservatism of final model complexity and interpretability. The maximum number of basis
functions (MBF) allowed for the forward step was set to 60. The choice of a large MBF setting is
justified by the fact that the MBF must be large enough in order to capture “true” models. To ensure
that the number of interactions allowed (MI) was adequate to produce a faithful representation of
the data, two and three-way interactions models were evaluated. The MI that produced the lowest
GCV model was considered to represent the optimal number of interactions for the analysis. The
minimum number of observations between the knots (mK) was set to zero in order to build a locally
accurate model. While holding constant “appropriate” user-defined MARS parameters, basis
functions and interactions were also assessed for physical meaning via inputting various
combinations of predictor variables.
The variables used for MARS computation are described in Table 1. Yield is the dependent variable
while the others are independent variables. THETA is a post-harvest measure, which was
effectively considered independent of crop water uptake. The elevation ranged from 0.394 m to
0.668 m relative to a reference point.
Results and discussion
A Student’s t-Test analysis revealed that there were significant differences in mean yield between
the plots (except between plot 7 and 8) (0.05 level); thus cropping system may have been formative
with respect to yield. The MARS model selected to predict YIELD has the form
Y = 6476.286 - 5823.638 · BF12 - 180.969 · BF13,
(3)
where BF1=(THETA-28.4)+, BF4=(0.53-ELEV)+, BF12=BF4·(3.6-TOTALNSP)+, and
BF13=BF1·(PR0_15-0.59) (see Figure 1). The maximum number of interactions between the
Precision Agriculture
679
Table 1.Variable descriptions.
Variable
Note
YIELD
Final corn grain yield (kg ha-1)
TOTALNSP
Total residual mineral N in the spring (kg ha-1)
SPRBD
Spring bulk density (0-15 cm depth) (g cm-3)
FALBD
Fall bulk density (0-15 cm depth) (g cm-3)
ELEV
Relative elevation (m)
GCAT
Number of cells in DEM contributing overland flow to a DEM cell
PR0_15
Average cone penetration resistance (0 to 15 cm depth) (MPa)
PR15_25
Average cone penetration resistance (15 to 25 cm depth) (MPa)
THETA
Fall (post-harvest) soil water content (0-15 cm depth) (% vol.)
OC99
Organic carbon (g cm-3)
TEXT
Coded: 1=clay loam; 2=silt loam


---

variables allowed for the forward step was set to 2, as it produced a faithful representation of the
data and a lower GCV model then MI of 3. The model that was selected revealed physically
meaningful and parsimonious interactions, had a low relative GCV score, and was statistically
credible with respect to cross-validation. The coefficient of determination was, however, modest
(R2 = 0.42).
Interaction surface plots of variables used in the model are presented in Figure 2 and 3. These plots
graphically reflect operative basis functions in the model. The knots for THETA, ELEV
TOTALNSP, and PR0_15 are 28.4 % vol., 0.53 m, 3.6 kg N ha-1 and 0.59 MPa respectively. The
PR0_15 knot is what is conventionally called a “pseudo” knot and corresponds to the smallest
observed value of the predictor. The functional relationships between corn yield and the
independent variables of the selected model were present throughout most of the model
development process suggesting stable associations.
As demonstrated by the interaction surfaces (Figures 2 and 3), highest yields occur where THETA
<28.4 % vol., ELEV >0.53 m, TOTALNSP >3.6 kg N ha-1 and where PR0_15 values were
relatively lower. These findings are also confirmed by the correlations presented in Table 2, which
indicate functional relationships between YIELD and the predictor variables from the optimal
680
Precision Agriculture
4
4.5
5
5.5
6
6.5
7
7.5
0
30
60
90
120
Site
Estimated and observed 
yield (t ha-1)
YIELD
ESTIMATE
Figure 1. Observed and estimated (MARS model) yield for year 2000.
 
Figure 2.Interaction surface (cubic fit) between contribution (yield (kg ha-1)),THETA (% vol.) and
PR0_15 (MPa).


---

MARS model. The variable importance, as determined by MARS for the selected model,
suggests that the soil water content and cone penetration resistance are more important statistically
than elevation and total soil N in spring in predicting yield. It was expected that soil water content
would be an important variable in predicting corn yield given the cool wet conditions experienced
during 2000. Consistent with the Figure 2, the optimal relative corn yield occurred where THETA
values were low regardless of PR0_15. The interaction between THETA and PR0_15 activates at
THETA values greater than 28.4 % vol. The lower corn yield values are located in areas in the field
where THETA and PR0_15 are both high. The post-harvest snapshot measurements of THETA and
PR0_15 adequately mapped the general crop-independent moisture and dominant soil penetration
resistance patterns. TOTALNSP and ELEV also interact with yield as shown on Figure 3. The areas
with lower elevation may be wetter sites where nitrogen losses due to denitrification and/or
leaching are potentially greatest, resulting in lower yields.
In this study, water content and cone penetration resistance were inferred to be important crop
limiting factors. This contention is reinforced by MARS analyses using plant establishment as the
dependent variable. It was found that plant establishment interacts with THETA and PR0_15 in a
manner similar to that for yield. Thus, yield losses were attributed in part to plant emergence
failure, likely resulting from aeration problems. Hence, the addition of fertilizer in areas where soil
Precision Agriculture
681
Table 2. Spearman rank correlations of yield vs. variables included in MARS model.
ELEV
TOTALNSP
THETA
PR0_15
All data
0.17
0.37
-0.47
-0.23
Knot-based
0.51
0.36
-0.53
-0.30
Note for selected knot-based correlations:
• ELEV vs.YIELD for values of ELEV smaller than the threshold value of 0.53 m
• TOTALNSP vs.YIELD for values of TOTALNSP smaller than the threshold value of 3.6 kg ha-
1 for sites where ELEV is less than 0.53 m
• THETA vs.YIELD for values of THETA larger than the threshold value of 28.4 % vol.
• PR0_15 vs.YIELD for values of PR0_15 larger than the threshold value of 0.59 MPa for sites
where THETA is over 28.4 % vol.
Figure 3. Interaction surface (cubic fit) between contribution (yield (kg ha-1)),TOTALNSP (kg 
ha-1) and ELEV (m).


---

physical factors critically govern plant establishment, might not offset potential yield losses.
Threshold values identified by means of MARS for PR0_15 and THETA could potentially be used
to help define side-dress N management zones for cool-wet conditions. Although speculative at this
point, the study revealed that the amount of total soil mineral nitrogen present in the spring must
be high enough to promote higher yields but that higher values of mineral soil nitrogen are
associated with sampling locations with intrinsically lower water contents and soil strengths.
Conclusion
Using MARS, corn grain yield was found to depend on soil water content, cone penetration
resistance, elevation, and spring total mineral soil N. The relationships between YIELD and both
THETA and PR0_15 are negative and the relationships between YIELD and both TOTALNSP and
ELEV are positive. Nevertheless, there was clear differences between livestock and cash crop
system yields at the 0.05 level. However, inter-plot variability was likely due to environmental
relationships identified using MARS data mining methods. This study is an exploratory first step
towards identifying the relative role of management, soil physical factors, and soil N on final yield.
The MARS data mining technique is adept at handling data of mixed type, deals well with missing
values, produces relatively transparent final models (for complex interactions), has the ability to
deal with irrelevant inputs, and has a good predictive power. Like most learning-based data mining
procedures, there is a fair degree of automation in error estimation and degrees of freedom. MARS
is highly flexible and has the ability to detect complex non-linear relationships that hide in high-
dimensional data. Nonetheless, identification of stable, parsimonious, and physically meaningful
results requires testing of user defined modelling factors such as MBF, MI, and mK, as well as
systematic inclusion/deletion of the various input variables. Certainly, MARS, in this study,
demonstrated to be an adequate heuristic tool.
Acknowledgement
Funding for this project was provided by Agriculture and Agri-Food Canada’s Eastern Cereal and
Oilseed Research Centre (ECORC) and a grant from the Ontario Corn Producer Association.
Thanks to Mark Edwards and Bryan Dow for technical support.
References
Friedman, J. H. 1991. Invited paper: Multivariate adaptive regression splines. The Annals of Statistics 19 1-
141.
Glin´ski, J. and Stepniewski, W. 1985. Soil Aeration and Its Role for Plants. Boca Raton, Florida: CRC Press
Inc,. 229 p.
Martz, L.W. and de Jong, E., 1988. Catch: a FORTRAN program for measuring catchment area from digital
elevation model. Computers and Geosciences 14 (5) 627-640.
Salford Systems, 1999. MARS: User Guide. Salford Systems, San Diego, CA.
Topp G.C., Reynolds W.D., Cook F. J., Kirby J.M., Carter M.R. 1997. Physical attributes of soil quality. In:
Gregorich E G, Carter M R, Eds., Soil quality for crop production and ecosystem health. Amsterdam, The
Netherlands: Elsevier Science,: 21-58.
Topp, G.C., D.R. Lapen, G.D. Young and M. Edwards. 2001. Evaluation of shaft-mounted TDT readings in
disturbed and undisturbed media. In: C.H. Dowding, ed., Proceedings of TDR2001 - Second Symposium
and Workshop on Time Domain Reflectometry for Innovative Geotechnical Applications. Infrastructure
Technology Institute, Northwestern University, Evanston, IL, USA. CD-ROM format.
http://www.iti.northwestern.edu/tdr/tdr2001/proceedings/.
682
Precision Agriculture
