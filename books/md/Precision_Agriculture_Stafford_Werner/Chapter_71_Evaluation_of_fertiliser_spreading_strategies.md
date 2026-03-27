# Evaluation of fertiliser spreading strategies

*Source: Precision Agriculture (Stafford & Werner), pages 440-445*

Evaluation of fertiliser spreading strategies
A.T. Nieuwenhuizen, J.W. Hofstee, C. Lokhorst and J. Müller
Wageningen University and Research Centre, Mansholtlaan 10-12, 6708 PA  Wageningen, The
Netherlands
janwillem.hofstee@wur.nl
Abstract
The added value using crop status information from adjacent tramlines in fertiliser spreading was
investigated for both a centrifugal and pneumatic spreader. For this purpose, a simulation model
for virtual fertiliser spreading was developed. The research showed that there was no advantage
from using crop status information from adjacent tramlines. This was due to the fact that the
compound spread patterns were not able to approximate the crop requirement curve. The best
approximation was obtained when compound spread patterns had a shape that corresponded with
the crop requirement curve in both longitudinal and transverse directions.
Keywords: fertiliser application, simulation, N Sensor
Introduction
Arable farming is faced with increasing legislation on the environment. Fertiliser is usually
required for growing high quality crops. Therefore it is necessary to look for efficient fertilising
strategies. Out of this need, split application strategies have been developed. A new development
in precision farming is measuring the crop status in the tramlines during the growing season and
adjusting the amount of fertiliser to the local spatially variable crop requirements (Lokhorst and
Sonneveld, 2002). Goense (1997) has calculated the accuracy of fertiliser spreading in a case study.
Griepentrog et al. (2001) studied dead times between changing set points and spreading fertiliser.
The combination of accuracy of spreaders and complying with crop needs has not yet been
researched.
Most spreaders spread much wider than the tramline distance and affect the spread amount in the
adjacent tramlines. Therefore it can be questioned whether information from these tramlines should
be incorporated into the spreading decision of the present tramline. For this purpose a simulation
program was developed to simulate location specific fertilisation taking into account crop data
from adjacent tramlines.
The purpose of the evaluation of fertiliser spreading strategies was to investigate the value of
location specific crop data. This data is only valuable if fertiliser use is optimised with respect to
crop needs.
The research questions were:
1. What is the added value of using crop information from adjacent tramlines when spreading in
the current tramline?
2. What is the influence of the type of spreader (pneumatic or centrifugal) on the added value?
Materials and methods
The simulation program used a virtual field with a tramline distance of 24 m; headlands and the
sides of the field were not taken into account. Crop data was available per tramline at a sample
distance of 1 m and was obtained with a cab mounted Hydro N sensor unit (Agri Con, 2002) in a
potato crop. Crop data was linearly interpolated between the tramlines to create a map of crop
needs with a grid size of 1x1 m.
Precision Agriculture
439


---

The set points for the spreader and the actual crop needs for nitrogen were derived from the crop
status measured by the Hydro N-sensor. The S1-output values of the Hydro N-sensor have a high
correlation with the N-content of the crop (Lokhorst and Sonneveld, 2002) and were used for
further calculations on the crop need and the set points. The calculation from measured crop status
(S1) to advised amount kg N/ha and actual crop need is shown in Figure 1. The minimum spread
amount is 10 kg N/ha and the maximum spread amount is 90 kg N/ha, regardless the S1-value.
Five scenarios were used to analyse the effect of using crop information from adjacent tramlines
on the final result. Scenario A1 spread a uniform amount of 50 kg N/ha on the field. The set point
of scenario A2 was a uniform amount that corresponded with the overall average crop need of the
field. Scenario B had a set point based on the crop status in the current tramline only. Scenario C
had a set point based on the average of the previous and the current tramline and finally the set
point of Scenario D was based on the average of the crop status in the previous, current and next
tramline. The characteristics of the centrifugal and pneumatic spreader are given in Table 1.
The relations between the measurement areas and the characteristics of the spread patterns are shown
diagrammatically in Figure 2. Data of the measurement area in front of the spreader (in driving
direction) was collected first. Then a set point was calculated for exactly that area. Depending on
the scenario set points of adjacent tramlines were also used. The set points for the areas were stored.
Proceeding one step (1 m) in driving direction new set points were calculated and fertiliser was
spread. When the centre of gravity of the spread pattern was above its corresponding measurement
area, that set point was retrieved from the stored data and fertilizer was spread.
440
Precision Agriculture
0
20
40
60
80
100
120
19
20
21
22
23
24
Sensor value N-sensor (S1), -
Amount nitrogen, kg/ha
Advised amount
Actual crop need
Figure 1. Relation between N sensor value (S1), corresponding crop need and advised amount
for top dressing decision in potatoes.
Table 1. Characteristics of the used spreaders.
Characteristic
Centrifugal
Pneumatic
Working width across tramline, m
24.0
24.0
CV, -
3.66
2.00
Spreading length along tramline, m
33.0
3.0
Spreading width across tramline, m
48.0
27.0


---

The amounts of fertiliser spread are calculated according to Equation 1. The indices are the same
as used in Figure 2.
[kg]
(1)
and:
Where:
[kg]
Precision Agriculture
441
Tramline 1
Tramline 3
Tramline 2
24 m
24 m
12 m
X-direction
P=1
P=3
P=2
Y-direction
(X,Y)
=
(24,0)
S
P
M
N
Spread pattern centrifugal spreader
Measurement area
centrifugal spreader
L
W
Centre of
gravity of
spread
pattern
Measurement area
pneumatic spreader
Centre of
gravity of
spread
pattern
Spread pattern pneumatic
Figure 2. Schematic reproduction of measurement areas in relation to the spread patterns.

=
=
=
=
=
P
p
p
D
s
s
s
p
n
m
y
x
Fr
SA
1
1
,
,
,
,
 
1
y ˆ
1
s
24
ˆ
1
p
+
=
+
+
=
+
x
 
X
EW
SP
SB
Fr
y
x
n
m
s
p
n
m
∆
⋅
⋅
⋅
=
,
,
,
,
,
100
 


---

and:
[kg/m2]
where:
x
= x-coordinate in the field, perpendicular to driving direction, m
y
= y-coordinate in the field, parallel to driving direction, m
m
= x-coordinate in the spread pattern, perpendicular to driving direction, m
n
= y-coordinate in the spread pattern, parallel to driving direction, m
p
= Index of current pass, in x-direction.
s
= Step in driving direction, in y-direction.
SAx,y
= Spread amount on the considered field area x,y (this is one square meter), kg
SPx,y
= Set point of the field area x,y of step s in pass p, kg/m2
L
= Length of the measurement area, this means -25% to +25% of the centre of gravity in
the driving direction of the spread pattern, m
W
= Width of the measurement area, this is the effective working width, m
L(W
= Surface area of measurement area (one measurement point per square meter). L(W is
also the number of measurements in one measurement area.
BAb,l
= The fertilising advise on point x,y derived from the sensor values, kg/ha
P
= Number of passes made over the area under consideration, mostly 1, in the case of
overlap 2.
D
= Length of the spread pattern in steps of one meter (in driving direction).
Frm,n,p,s= The fraction of the total deposited amount of fertiliser, that is distributed on the area
of the field x,y, during step s in pass p.
SBm,n
= Point in the two-dimensional spread pattern on point m,n (width, length) which
indicates the distribution in mass percent.
EW
= Effective working width of the spread pattern, m.
∆X
= Length of one step in the driving direction (1 m).
The different scenarios were evaluated using equation 2. The sum of squares of the difference
between crop need and spread amount of fertiliser was used to judge the quality of spreading. High
values of R indicate a poor approximation of the crop need. A low sum of squares indicates a good
approximation of the crop need.
[kg]
(2)
Where:
SA =
Spread amount on area x,y, kg
CN=
Crop need on area x,y, kg
442
Precision Agriculture
/ 2
2
,
/2
2
,
10000
W
L
l
y
b x
b l
L
W
l
y
b x
x y
BA
L W
SP
= +
= +
= −
= −








⋅








=


 
(
)
 
=
=
=
=
−
=
Y
y
y
X
x
x
y
x
y
x
CN
SA
R
1
1
2
,
,
 


---

Results
The results in Table 2 show that using crop information from adjacent tramlines for set point
calculation did not result in a better-applied rate. Scenario B that only took account of the crop
status of the current tramline, gave the best approximation of the crop need.
Discussion
Scenario B had a better result than Scenario A. This indicates that variable rate spreading is better
for approximating crop need than a uniform application. Figure 3 shows why scenario C and D did
not give a better result, in spite of using information from adjacent tramlines. The left part shows
the set point being calculated by taking the average of the current and the previous tramline. This
results in a set point for the third tramline lower than the crop need. Subsequently, the right part
of the figure shows poor approximation of the crop need by the spread amount of fertiliser in the
third tramline.
Scenario B had the best overall result with the centrifugal spreader. The expectation was that the
pneumatic spreader would have a better result, because of expected higher accuracy when
spreading at a variable rate. Figure 4 shows that it is obvious that the shape of the crop need and
the shape of the spread pattern make a combination that determines if the crop requirement curve
can be approached. Compound triangular shaped spread patterns of the centrifugal spreader are a
better able to approximate the crop need than compound spread patterns of the trapezium shaped
spread pattern of a pneumatic spreader. This is why scenario B has the best result with the
centrifugal spreader.
Precision Agriculture
443
Table 2. Results of evaluation with criterion R.
Scenario
Spreader
A1
A2
B
C
D
Centrifugal
0.2522
0.0704
0.0069
0.0225
0.0227
Pneumatic
0.2512
0.0714
0.0096
0.0149
0.0174
Figure 3. Pneumatic spread amount compared with crop need, set point and sensor value.


---

Scenario C and D had the best result with the pneumatic spreader. This is remarkable because C
and D took into account the adjacent tramlines for set point calculation; the expectation was that
a centrifugal spreader with a greater overlap should have a better result when using more crop
information.
Conclusions
It appeared that the added value of the crop status of the adjacent tramlines was negative because
of poor approximation of the crop requirement curve by the spread patterns based on using crop
status information from adjacent tramlines to calculate set points.
The type of the spreader influences the added value of crop information. The added spread patterns
of the centrifugal spreader gave the best approximation to the crop need curve used in this research.
The best approximation is obtained when the spread patterns have a shape that approximates the
shape of the crop need, both across and along the travel direction.
Acknowledgements
This paper is based on the MSc thesis research from A.T. Nieuwenhuizen. The research was done
at Wageningen University and Research Centre.
References
Agricon 2002 Hydro N sensor, Agri Con Precision Farming Company www.agricon.de 15-07-2002
Goense, D. 1997. The accuracy of farm machinery for precision agriculture: a case for fertilizer application.
Netherlands Journal of Agricultural Science 45 199-215
Griepentrog, H.-W., Persson, K. 2001. A model to determine the positional lag for fertiliser spreaders. In:
Precision Agriculture 2001: Proceedings of the 3rd European conference on precision agriculture, eds. S.
Blackmore and G. Grenier, Agro Montpellier, pp. 671-676
Lokhorst, C. and Sonneveld, C. 2002. N-sensor capabilities for monitoring N-application differences in time
in potatoes and sugar beets, VDI Berichte 1716, pp.115-120
444
Precision Agriculture
Figure 4. Centrifugal (left) and pneumatic (right) spread amounts compared with crop need.
