# Hay and forage measurement for mapping

*Source: Precision Agriculture (Stafford & Werner), pages 380-385*

Hay and forage measurement for mapping
Seamus Maguire1, Richard J. Godwin1, David F. Smith2 and Michael J. O’Dogherty1
1Cranfield University, Silsoe, Bedfordshire, England. MK45 4DT
2AGCO Limited, Banner Lane, Coventry, England. CV4 9GF
s.m.maguire.s99@cranfield.ac.uk
Abstract
A Massey Ferguson 187 large square baler was instrumented with tension dynamometers in the
bale chute support chains and differential cantilever beams at the bale chute pivot positions to
facilitate measurement of bale weight. Weighing results from 12 wheat straw, 38 hay and 67 barley
straw bales are presented. The mean relative error in estimating wheat straw bale weight was -0.1%,
2.89% for the hay bales and 0.58% for the barley straw bales. An encoder was mounted onto the
star wheel of the baler as a method of measuring mass flow. Encoder data was well correlated with
wet mass flow rate (kg/s) for the hay (R2 = 0.98) and barley straw bales (R2 = 0.99). This analysis
may be of use in predicting bale weight if a common relationship could be determined for each crop
species, however, the relationship might alter with crop variety.
Keywords: bale, weighing, forage, yield measurement
Introduction
Hay and forage crops are essential for the support of ruminant animals during winter conditions
when grass growth and field conditions are unsuitable for grazing. High-density big square balers
are one method used for harvesting these crops. The objective of this project was to develop sensors
and data processing algorithms required to record the yield of crops at the time of baling, both on
a whole field and on a site-specific basis.
Shinners et al. (2000a) used parameters to predict dry mass flow rate of crop through a self-
propelled windrower which included the force on the conditioning roll springs, rise of the top
conditioning roll, impact force of the crop on the swath shield, platform hydraulic drive pressure,
conditioning roll speed and density of crop exiting the conditioning rolls. Other recent work to
record the yield from forage crops is summarised by Marcotte et al. (1999). Godwin et al. (1999)
described the use of an instrumented trailer to produce a yield map of a forage crop (mixed rye
grass). A mean crop yield of 32.8 t/ha was recorded (28% dry matter content) ranging from 26 to
35 t/ha.
Pritchard (1995) patented a method for electrically weighing bales on a mobile crop baler using
load cells on a bale receiving structure at the rear of the baler. Palmore (1998) described a
suspended bale chute device for indicating bale weight mechanically. Shinners et al. (2000b) stated
that dynamically weighing the bale on the bale chute would be a valuable part of a mass-flow
measurement system on a large square baler. Sauter et al. (2001) described a yield mapping method
for big square balers. The bale mass was weighed on an extended bale chute with a maximum error
of 7.5 % whilst in continuous operation. Wild and Auernhammer (1999) described a weighing
system for local yield monitoring of forage crops in round balers that was based on a load cell in
the drawbar coupling and strain gauges in the axle. When stopping the baler, errors of less than 1%
of bale weight were achieved. However, while the baler was moving, these errors increased to 10%
due to dynamic effects that caused spurious oscillations in the weight data. If bale weight is
determined on the baler then a method of proportioning this weight across the baled area needs to
be found in order to create a yield map. Yield maps of hay or forage crops would be useful in a site-
specific farm management strategy.
Precision Agriculture
379


---

Materials and methods
The Massey Ferguson 187 large baler (0.8 x 1.2 x 2.5 m bales) was equipped with a roller bale
chute. The following measures were taken to instrument the bale chute. Chute bale weight was
determined from measuring the tension force in the bale chute support chains using Strainstall Ltd.
(Cowes, Isle of Wight, UK) tension dynamometers (rated at 20kN) and the reaction force at the
pivot point using differential cantilever beams (Figures 1 & 2). Differential cantilever beams were
selected so as to eliminate the moment effect of the bale as it slides off the bale chute. These were
designed to minimise disrupting the current bale chute attachment. To accommodate the beams the
pivot position was moved 160 mm away from the rear of the baler. The parameters presented in
Figure 1 were used to estimate the bale weight WB. The bale chute weighing method has benefit
over the system proposed by Wild and Auernhammer (1999) as the bale mass is large compared
to that of the chute, whereas in their case the bale mass was small in comparison to that of the baler.
To indicate mass flow rate a 1000 pulse per revolution Hengstler GmbH (Aldingen, Germany) RI58
quadrature encoder was used to monitor rotation of the star wheel on the baler. A quadrature
encoder allowed the true number of pulses in one direction to be recorded; therefore as the plunger
ram pressure was released from the bale, clockwise movement of the star wheel did not influence
the count for that bale. The signal from the encoder was decoded using a Computerboards
PCMCIA card (PCM-QUAD 02), and encoder count was reset using a switch on the needles of the
baler. The average pulse count per second was calculated for each bale and this should be correlated
to the wet mass flow rate in kilograms per second. Mass flow rate was determined by dividing bale
weight by the time taken to form the bale (Shinners et al 2000b).
380
Precision Agriculture
Where:
Where:
WB
Weight of the bale
T
Tension force in bale chute support chains
R
Pivot point reaction force
WP
Weight of the platform (bale chute)
b
Height of the bale
l
Length of the bale chute
d
Distance from pivot to attachment point of support chains
α
Angle of the bale chute to the horizontal
φ
Angle between the support chains and the bale chute
Figure 1. Bale chute model.


---

Initially to investigate bale weight variation within each field, the weight of bales in four fields of
barley straw, Cottage, Avenue, Rainbow and Horse Meadow were collected. Bale weight was
determined using a modified ‘bale grab’ device with a single tension dynamometer that gave a
digital readout for recording, Figure 3. Preliminary field-testing of the weighing system was
performed using wheat straw from Footpath field during 2001. The hay field, Dane Lane, was used
for the early field tests of 2002 as well as further straw tests using Willow field of barley. The data
from these two fields was also used for the mass flow rate analysis.
Results and discussion
The variation in bale weight within four fields of barley straw is presented in Table 1. The mean
bale weight varies considerably between fields and by inspection of the standard deviation the
variation within fields is sufficient to require individual bale weights for accurate yield
determination.
Precision Agriculture
381
(a)
(b)
Figure 2.Bale chute transducers,(a) differential cantilevers,(b) Strainstall tension dynamometers.
(a)
(b)
Figure 3. Bale weighing with (a) ‘bale grab’ using (b) tension dynamometer.


---

The errors between actual and chute bale weight from 3 different fields are presented in Table 2.
Dane Lane field had an undulating ‘ridge and furrow’surface, which may have increased error by
altering the angle of the bale chute (assumed to be constant). This ridge and furrow field has an
undulating surface with wavelength of approximately 8 m and amplitude of 0.3 m (giving ±4o
slopes). A sensitivity analysis was conducted to find the effect of altering the angle of the bale chute
to the horizontal on bale weight estimation. It was found that a ±1o change produced a ±3% error.
Hence it is likely that the larger errors associated with the hay bales are due to the ±4o slopes from
the ridge and furrow field surface. Measuring bale chute angle in real-time for inclusion in a
weighing algorithm could significantly reduce these errors.
A regression comparing actual versus chute bale weight was performed; the result is presented in
Figure 4. 3 points at (0,0) were added to the regression to represent three “no load” conditions for
the system prior to data collection in each field. The regression in Figure 4 indicates a y-axis
intercept of -18.56 kg. Using a t-test it was concluded that this intercept was not significantly
different from zero, which is expected from the inclusion of the “zero” output for the three no load
conditions. This is the worst case scenario as experience would tell us that the system returned to
zero each time for a no load case.
The data in Figure 4 is randomly spread above and below the fitted line indicating random error.
Using the weighing system in a flat field, such as Willow in 2002, individual bale weight can be
predicted to within 6% and the field total estimated to within ±0.5%. This was an improvement
from Footpath field (2001) due to better data recording and analysis techniques.
382
Precision Agriculture
Table 1. Bale weight variation from four fields of barley straw baled during 2001.
Field
No. of 
Mean bale 
Standard 
95% Confidence 
bales, n
weight (kg)
deviation, s (kg)
Interval of mean (kg)1
Cottage
88
263.25
9.46
261.27-265.23
Avenue
72
279.36
21.34
274.43-284.29
Rainbow
70
289.86
24.40
284.14-295.57
Horse Meadow
31
335.42
15.04
330.13-340.71
1Mean bale weight 
n
s
×
±
96
.1
 
Table 2. Mean errors between actual and chute bale weight.
Field Name/Year Crop
No. of bales
Mean relative Mean absolute Max 
Field 
error 1 (%)
error 2 (%)
error (%)
error3 (%)
Footpath/2001
Wheat 12
-0.10
4.50
10.69
-0.07
Dane Lane/2002 Hay
38
2.89
5.18
-17.22
3.26
Willow/2002
Barley 67
0.58
1.90
5.80
0.44
1Mean calculated by taking into account positives and negatives.
2Ignoring positives and negatives.
3Error between actual total weight of bales and estimated total weight.


---

From the encoder data relating to bales from Dane Lane and Willow fields the average pulse count
per second was well correlated with wet mass flow rate (kg/s) for hay (R2 = 0.98) and barley straw
bales (R2 = 0.99), Figure 5.
In both cases the crop was dry, in a suitable condition for baling and baling speed averaged 9 km/h.
If these relationships are accurate for each crop, then the encoder data could be used to predict bale
weight. By using crop moisture content to calculate dry mass flow rate a ‘true’ relationship valid
for each type of crop may be determined. However different varieties of the same crop may not
follow a single relationship.
Conclusions
A bale weighing solution for large square balers has been developed, as individual bale weights are
required for accurate yield determination. The mean relative error in predicting bale weight in a
Precision Agriculture
383
(R2 = 0.970     Estimated = 1.07*Actual - 18.56)
0
100
200
300
400
500
600
Actual Bale Weight (kg)
0
100
200
300
400
500
600
Chute Bale Weight (kg)
Hay
Barley & Wheat Straw
Figure 4.Regression of bale weighing data (all fields) with 95% confidence intervals for the fitted
line (----) and prediction (–.–).
R2 = 0.99
R2 = 0.98
0
5
10
15
20
25
30
0
1
2
3
4
5
6
7
Wet Mass Flow Rate (kg/s)
Average Pulse Count/s
Barley
Hay
Figure 5. Mass flow rate results from hay (Dane Lane) and barley bales (Willow).


---

wheat crop was -0.10%, 2.89% in hay and 0.58% in barley straw. In most fields weighing bales
on the bale chute will indicate individual bale weight to within 6% and produce a field total to
within ±0.5%. Using data from an encoder mounted on the star wheel of the baler resulted in good
correlation between the average pulse count per second and wet mass flow rate (kg/s) for hay (R2
=0.98) and barley straw bales (R2 = 0.99). This method could be used to indicate bale weight if a
dry mass flow rate relationship could be established for each crop. Bale weight can be accurately
determined on the move; a method to sub-proportion this weight across the field is required to
produce precise yield maps of the baled crop.
Acknowledgements
The authors would like to thank AGCO for their support of this project, the technical staff of
Cranfield University at Silsoe and farmers Michael Maskell, John Wisson and Richard
Buckingham of Wilstead, Bedfordshire for the use of their fields and crops.
References
Godwin R.J., Wheeler P.N., O’Dogherty M.J., Watt C.D., Richards T. (1999) Cumulative mass determination
for yield maps of non-grain crops. Computers and Electronics in Agriculture, 23 85-101.
Marcotte D., Savoie P., Martel H. and Thériault R. (1999) Precision agriculture for hay and forage crops: a
review of sensors and potential applications. Paper No. 991049. American Society of Agricultural
Engineers, St. Joseph, MI, USA.
Palmore D. (1998) Mobile bale weighing device. United States Patent No. 5,811,739. US Patent Office,
Washington, DC.
Pritchard G.E. (1995) Apparatus and method for electrically weighing bales on a mobile crop baler. United
States Patent No. 5,384,436. US Patent Office, Washington, DC.
Sauter G.J., Kirchmeier H. and Neuhauser H. (2001) Yield mapping with big square balers. Landtechnik, 56
24-25.
Shinners K.J., Barnett N.G. and Schlesser W.M. (2000a) Measuring mass-flow-rate on forage cutting
equipment. Paper No. 001036. American Society of Agricultural Engineers, St. Joseph, MI, USA.
Shinners K.J., Barnett N.G. and Schlesser W.M. (2000b) Measuring mass-flow-rate and moisture on a large
square baler. Paper No. 001037. American Society of Agricultural Engineers, St. Joseph, MI, USA.
Wild K. and Auernhammer H. (1999) A weighing system for local yield monitoring of forage crops in round
balers. Computers and Electronics in Agriculture, 23 119-132.
384
Precision Agriculture
