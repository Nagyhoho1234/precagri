# Estimating break-even cost to move from single to multiple soybean variety management within a field

*Source: Precision Agriculture (Stafford & Werner), pages 70-75*

Estimating break-even cost to move from single to multiple
soybean variety management within a field
W. D. Batchelor1, J.O. Paz1 and J.W. Jones2
1Agricultural and Biosystems Engineering, Iowa State University, Ames, IA 50011, USA
2University of Florida, Agricultural and Biological Engineering, Gainesville, FL 32611, USA
Abstract
In this study, a crop model was used to estimate the break-even cost of moving from single to
multiple soybean varieties within a field. The CROPGRO-Soybean model was calibrated to
accurately simulate 3 seasons of measured yield data in 0.2 ha grids within a 20 ha soybean field
in Iowa. Once calibrated, the model was run for all combinations of 70 varieties and 34 years of
historical weather. Prescription A was developed to estimate the average yield for a variable variety
prescription assuming a priori knowledge of future weather. Prescription B was developed to
estimate the average yield by selecting varieties that maximise yield in each grid over 34 seasons.
Prescription C was developed to estimate the average yield for a single “best” variety planted in
all grids and years, while prescription D represented the producer’s current single rate variety
practice. Prescription A produced higher yields (223 kg ha-1) than Prescriptions B (144 kg ha-1)
or C (115 kg ha-1) when compared to the current practice. Prescription B was found to be the most
viable option for farmers to use since a priori knowledge of weather is not available. However, the
difference between prescription B and C was only 29 kg ha-1, which indicates that planting the best
single variety across the field is nearly as good as a variable variety prescription.
Keywords: crop models, economics, variety, soybean
Introduction
The CROPGRO soybean growth model has proven to be a useful tool for identifying causes of
spatial yield variability in soybean fields in the Midwestern United States. Through data collection
and model analysis, researchers have verified that water stress is one of the leading contributors
to spatial yield variability within soybean fields (Paz et al, 1998, 2001a, 2001b, 2002; Fraisse et
al, 1999; Braga, 2000; Braga and Jones, 2000; Irmak et al, 2002; Basso et al., 2001). Producers
have little control over spatial water stress in non-irrigated fields. Several alternatives are
available to manage spatial water stress, including planting different varieties within the field,
altering seeding rates to conserve water in dry areas and using variable tillage practices within a
field. Producers in the Midwestern US are also interested in matching varieties to specific locations
in a field to capitalize on differences in variety response to water stress. Some producers have
implemented strip variety trials in their fields to determine where different varieties perform best.
One problem that exists is that the best variety for a particular location in a field depends upon the
weather that occurs during the season and the response of a variety to water stress. There is a risk
that a variety prescription applied at planting may not be the best prescription for the weather that
occurs during the season. Thus, risk analysis techniques must be used to develop variety
prescriptions. Process-oriented crop models can be useful for determining optimum variety
prescriptions that maximize return under uncertain weather information. This paper describes a
method to use the CROPGRO-Soybean model to develop optimum soybean variety prescriptions
and break-even cost for moving from single to variable varieties within a field. The method is
demonstrated for a 20-ha field in central Iowa.
Precision Agriculture
69


---

Materials and methods
The Heck Home field located near Perry, Iowa was selected as the site for this study. In a previous
project, this field was used to study the effects of soil and pest interactions on yield variability (Paz
et al., 2001a). The 20-ha field was subdivided into 98 grids approximately 0.2 ha in size. Yield data
were collected in 1994, 1998 and 2000 using a yield monitor mounted on the farmer’s combine,
and relevant crop management information (e.g. plant population, fertilizer rate) were recorded.
Soil profile characteristics including soil texture and bulk density were available from the county
soil survey report and an order 1 soil survey, which is a more accurate soil survey made by a site
visit to the field, and includes more detailed soil sampling to distinguish soil boundaries.
In order to conduct this analysis, we used the baseline model calibration technique outlined by Paz
et al. (2001a) to calibrate the model to mimic historical yield variability in each grid over the 3-
year period. Model inputs including soybean cyst nematodes (SCN), weed density, soil properties
and daily weather data were measured or estimated from available data. Three model parameters
which could not be measured, effective tile drain spacing (FLDS), saturated hydraulic conductivity
(KSAT), and root hospitality (RHRF), were calibrated to minimize the root mean square error
(RMSE) between simulated and observed yields for each grid over the 3-seasons of data, resulting
in a unique set of parameters for each grid. The variety used for the calibration was a Maturity
Group II, which represented the current practices.
Genetic coefficients required for the crop model were derived in a previous study for 70 soybean
varieties grown in the midwestern US. The calibrated model was run for each variety and for 34
years of historical weather data (1966-1999) for each grid in the field to estimate the site-specific
yield response of each variety. This generated a unique simulated yield response for each grid,
variety and season that was stored in a database. The yield associated with each variety for each
year is Y(v)n
g, where: Y is in kg ha-1, v is the soybean variety (1, 2, ...,70), g is grid number (1, 2,
3, ...,98), and n is the weather year (1, 2,..., 34).
Prescription A was defined as planting the variety in each grid that maximizes simulated yield in
that grid for a particular year. Thus, a different variety could be selected for a grid in different years.
This allowed us to define the maximum potential yield for variable variety prescription if perfect
weather information is assumed before the season. From the database of simulated yield
responses, we determined the varieties for prescription A, VAn
g, that gave the maximum yield for
a specific grid (g) each year (n). The simulated yield associated with using variety VAn
g was defined
as YAn
g.
Prescription B was defined as planting the variety that maximizes the 34-year average simulated
yield in each grid. This prescription assumes no a priori knowledge of future weather for each
season and is based on the same level of knowledge about future weather that a producer must use
to make decisions. This allows us to define the yield associated with a variable variety prescription
that is based on typical producer knowledge at planting. From the database of simulated yield
response, we selected the variety that maximized the average yield over a 34-year period in each
grid (g) and defined it as VBg. The simulated yield for prescription B associated with using variety
VBg was defined as YAn
g for each grid (g) and year (n). Note that variety VBg is the same over all
years, but the simulated yield varies each year because of seasonal weather.
Prescription C was defined as planting the variety that maximizes the simulated field-level yield
over a 34-year period, which reflects the current producer single variety practice. The database was
searched to determine which variety, when planted in all grids, gave the highest 34-year yield when
averaged across all grids. The simulated yield associated with this prescription was defined as YCn
g
for each year (n). This defines the expected yield under current producer practices for each grid
and year. Note that the variety used in each grid and year is the same, but the simulated yield may
be different for each grid and year due to differences in soil properties and weather.
70
Precision Agriculture


---

Prescription D was defined as planting the same variety that the producer currently plants
uniformly across the field. The simulated yield associated with this prescription was defined as
YDn
g for year (n). The difference between prescription C and D reflects the yield difference due to
planting the best soybean variety uniformly across the field.
The average annual difference in simulated yield for different prescriptions was computed by
(1)
(2)
(3)
Where YDA-D is the average difference in yield between prescription A and D, YDB-D is the average
difference in yield between prescription B and D and YDC-D is the average difference in yield
between prescription C and D, 98 is the total number of grids (g) and 34 is the total number of years
(n). We then computed the value of the yield difference between different prescriptions for different
soybean prices by
(4)
(5)
(6)
where YD is the yield difference between prescriptions, t ha-1, A is area per grid, ha, and P is the
price of soybean in $ t-1. The term BEC, or break even cost, defines the maximum variable costs
(e.g. amortized cost of equipment) per hectare that a producer can spend to move from his current
practice (ie. Prescription D) to other prescription types for this field.
Results and discussion
The model was calibrated to minimize the RMSE between simulated and observed yield in each
grid in the field. Simulated yields were in good agreement with observed yields, with a RMSE of
348 kg ha-1 and a r2 of 0.72 (Figure 1). The relatively high r2 values and the small range of error
in yield prediction provide strong evidence for the model’s ability to capture spatial yield variability
due to water, weed and SCN stress. The soil properties derived for each grid in this analysis were
used for the remainder of the variety prescription analyses. One of the limiting assumptions in this
analysis is that the model, when calibrated for 3-seasons of spatial yield data, gives a reasonable
estimate of yield response over long-term simulation. Modellers often use this technique, but
further research needs to be conducted to validate this calibration procedure for independent
seasons, as long-term data become available.
Next, the model was run using all combinations of 34-years of weather data and genetic
coefficients for 70 soybean varieties. Prescription A resulted in unique prescription for each year
because varieties were chosen to maximize yield in each grid based on a priori knowledge of
seasonal weather.
Prescription B resulted in a single variable variety map (Figure 2) where the variety that
maximized the simulated yield in a grid over all 34 years of weather was selected as best for that
Precision Agriculture
71
(
)

=
=
−
−
=
98
1
34
1
34
*
98
1
g
n
g
n
g
n
D
A
YD
YA
YD
  
(
)

=
=
−
−
=
98
1
34
1
34
*
98
1
g
n
g
n
g
n
D
B
YD
YB
YD
  
(
)

=
=
−
−
=
98
1
34
1
34
*
98
1
g
n
g
n
g
n
D
C
YD
YC
YD
  
P
A
YD
BEC
D
A
D
A
*
*
−
−
=
                    
P
A
YD
BEC
D
B
D
B
*
*
−
−
=
 
 
 
P
A
YD
BEC
D
C
D
C
*
*
−
−
=
 
 
 


---

grid. Figure 2 shows the resulting population prescription following Prescription B. Of the 70
varieties tested, only 6 varieties were found to maximize the 34-year average simulated yield in any
grid in this field. The Dwight variety was selected in 52 grids, followed by variety 395 (19 grids),
Trisoy 3252 (13 grids), Dyna-Gro 3395 (11 grids), K-3333+ (2 grids) and TS 315 (1 grid),
respectively.
The difference in average yield between prescription A and D (YDA-D) indicates that if perfect
information about weather is known each year, and the variety that maximizes yield for each year
is planted in each grid, the increase in yield over the current producer practice is 223 kg ha-1. This
72
Precision Agriculture
y = 0.8128x + 625.94
r2 = 0.72
RMSE = 347 kg ha-1 
0
500
1000
1500
2000
2500
3000
3500
4000
4500
0
500
1000
1500
2000
2500
3000
3500
4000
4500
Measured Yield (kg ha-1)
Predicted Yield (kg ha
-1)
Figure 1. Simulated and observed yield calibrated for 1994, 1998 and 2000.
 
100 m
Dwight
395
Trisoy 3252
Dyna-Gro 3395
K-3333+
TS 315
N
Figure 2. Variety prescription that maximised 34-year average simulated yield in each grid
(Prescription B).


---

defines the maximum yield benefit that variable variety prescriptions could deliver if perfect
information about future weather is known. The difference in yield between prescription B and D
(YDB-D) was 144 kg ha-1, which represents the largest increase in yield over current producer
practice without a priori knowledge of future weather, which is always the case. The difference
between prescriptions C and D (YDC-D) was 115 kg ha-1, which indicates the simulated yield
increase that would occur if the producer planted the best variety for the field.
Equations 4-6 can be used to compute the break-even cost which is the maximum amount the
producer can spend to collect information and obtain equipment to move from his current single
rate practice (prescription D) to variable rate management. Figure 3 shows the break-even cost of
moving from the producers’ current practice (prescription D) to prescriptions A, B, and C. The
maximum economic benefit for variable varieties is defined by prescription A (Figure 3). For a
soybean value of $250 t-1, the producer could expect to make approximately $55 ha-1 over his
current practice when following prescription A over D. This defines the maximum benefit the
producer could expect from variable varieties in this field if he always had the best variety in each
grid to maximize yield under a priori knowledge of the weather for a season. Realistically,
prescription B defines the expected increase in net return the producer can expect since a priori
knowledge of weather is not possible. For soybeans valued at $250 t-1, this results in an increase
of approximately $32 ha-1 over his current practice (prescription D). Finally, prescription C
demonstrates the increase the producer could expect if he planted the best variety in his field. For
soybeans valued at $250 t-1, this results in an increase of approximately $22 ha-1 over his current
practice (prescription D).
The difference between prescription C and D (Figure 3) suggests that the producer can obtain
significant economic gains by simply planting a better variety in a uniform manner each season.
The difference between prescription B and C indicate that the maximum amount the producer can
afford to spend in collecting information and obtaining equipment to make a variable variety
decision is approximately $10 ha-1. The majority of the value of moving from a single to multiple
varieties in this field is dependent upon a priori knowledge of future weather, which is not
achievable, as evidenced by the difference in prescription B and D.
Precision Agriculture
73
$0
$10
$20
$30
$40
$50
$60
$70
$80
$175
$200
$225
$250
$275
$300
$325
Soybean price, $ t-1
Break-even fixed cost, $ ha
-1
Prescription A
Prescription B
Prescription C
Figure 3. Break-even cost for different management scenarios compared to prescription D.


---

Conclusions
Many producers in the Midwestern US are interested in determining if they can capitalize on yield
variability within fields by matching varieties to specific locations within the field. This study
utilized a crop growth modelling approach to estimate how much the producer could afford to
spend to move from single to multiple varieties within a field. This study showed that if this
producer had a priori knowledge of future weather, he could dramatically increase his profits
(assuming variable costs were low) in moving from single to multiple varieties in this field.
However, since a priori knowledge of future weather is not available, the economics of moving from
single to multiple varieties may return approximately $10 ha-1 over planting the best variety for the
field. Given the cost of multiple variety planters (approximately $40,000), it may be in the best
interest of the producer to follow prescription C, or find the best variety for the entire field and
plant it uniformly. One of the limiting assumptions in this analysis is that the model, when
calibrated for 3-seasons of spatial yield data, gives a reasonable estimate of yield response over
long-term simulation. Modellers often use this technique, but further research needs to be
conducted to validate this calibration procedure for independent seasons, as long-term data become
available.
Acknowledgements
This project was funded by the North Central Soybean Research Program and the Iowa Soybean
Promotion Board.
References
Basso, B., J.T. Ritchie, F.J. Pierce, R.P. Braga, and J.W. Jones. 2001. Spatial validation of crop models for
precision agriculture. Agricultural Systems 68(2) 97-112.
Braga, R.N. 2000. Predicting the spatial pattern of grain yield under water limiting conditions. Ph.D.
Dissertation, University of Florida, Gainesville, FL.
Braga, R.P. and J.W. Jones. 2000. Interaction among soil-water, plant population, soil depth, texture, crop
growth, yield components, terrain attributes and impacts of spatial yield pattern of corn. In: Proceedings
(on CD-ROM). of the Fifth International Conference on Precision Agriculture. P.C. Robert, R.H. Rust and
W.E. Larson, editors. ASA, CSSA, SSSA, Madison, WI, USA.
Fraisse, C.W., K.A. Sudduth, and N.R. Kitchen. 1999. Evaluation of crop models to simulate site-specific crop
development and yield. In: Proceedings of the Fourth International Conference on Precision Agriculture.
P.C. Robert, R.H. Rust and W.E. Larson, editors. ASA, CSSA, SSSA, Madison, WI, USA. pp. 1297-1308.
Irmak, A., J.W. Jones, W. D. Batchelor and J. O. Paz. 2002. Linking Multiple Layers of Information for
Diagnosing Causes of Spatial Yield Variability in Soybean. Transactions of the American Society of
Agricultural Engineers 45(3) 839-849
Paz, J.O., W.D. Batchelor, T.S. Colvin, S.D. Logsdon, T.C. Kaspar, and D.L. Karlen. 1998. Analysis of water
stress effects causing spatial yield variability in soybeans. Transactions of the American Society of
Agricultural Engineers 41(5) 1527-1534.
Paz, J.O., W.D. Batchelor, G.L. Tylka and R.G. Hartzler. 2001a. A modeling approach to quantify the effects
of spatial soybean yield limiting factors. Transactions of the American Society of Agricultural Engineers
44(5) 1329-1334.
Paz, J.O., W.D. Batchelor and G.L. Tylka. 2001b. Method to use crop growth models to estimate potential return
for variable-rate management in soybeans. Transactions of the American Society of Agricultural
Engineers 44(5) 1335-1341
Paz, J.O., W.D. Batchelor and D. Bullock. 2002. Procedure to use a crop model to identify water-stressed areas
in soybean fields using on-farm data. Applied Engineering in Agriculture 18(5) 643-646.
74
Precision Agriculture
