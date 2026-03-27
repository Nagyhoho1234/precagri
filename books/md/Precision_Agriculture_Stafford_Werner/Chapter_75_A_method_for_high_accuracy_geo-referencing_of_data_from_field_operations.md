# A method for high accuracy geo-referencing of data from field operations

*Source: Precision Agriculture (Stafford & Werner), pages 464-469*

A method for high accuracy geo-referencing of data from field
operations
M. Nørremark, H.W. Griepentrog, H. Nielsen, B.S. Blackmore
The Royal Veterinary and Agricultural University, AgroTechnology Denmark
Email: mino@kvl.dk
Abstract
In this project, a real time kinematic Global Position System (RTKGPS) was used to provide high
accuracy field operation data. The deviations and errors of the RTKGPS when used in static and
dynamic modes were studied as well as the accuracy of RTK GPS in eastern Denmark (55 40 N,
12 18 E) during a 24-hour test. The project introduced a novel real time data acquisition system
and post-processing algorithms for improving positioning by merging RTKGPS data with vehicle
altitude.
Keywords: RTKGPS, accuracy, geo-referencing, seeding
Introduction
The availability of geo-referenced spatial data has opened new opportunities of crop management
in agriculture. To be able to geo-reference data, an appropriately accurate positioning system is
required. The highest accuracy is required for vehicle guidance along crop rows or controlling tools
for single plant treatments. For these operations, an accuracy of centimeter level is needed to
achieve the required operation objectives (Lee et al., 1999; Van Zuydam, 1999; Griepentrog et al.,
2003).
The objective of the project was to develop a methodology to log high accuracy position data to
enable a position to be mapped for each seed dropped from a sugar beet seeder. This geo-referenced
data was then used to find individual plants to allow individual treatments (Griepentrog &
Nørremark, 2001).
Materials and methods
The seeder used for this research project was a mechanical Kverneland/Accord Monopill S six-
row precision seeder for sugar beet sowing. An optical sensor was retrofitted to the bottom of each
seeder unit in order to detect individual seeds being dropped. The GPS antenna was fixed in the
middle of the toolbar at a height of 1.2 m. An inclinometer was attached to the antenna pole in order
to measure the two-dimensional inclination of pitch and roll. The performance of the seeder during
the field operation was the same as for a normal sowing operation.
One complete seeder unit - the rightmost - was substituted by an infrared light beam sensor (Figure
1). This extra light beam allowed checking and optimising the data logging system by using plastic
canes that were put at known positions and exactly on a North-South transect in the test field (cane
positions were manually measured with RTKGPS). While the data were logged during the seeding
operation, the canes also triggered a signal as a calibration measure. The data logging and
processing method could be verified more easily by comparing the true Northing positions of the
canes with the estimated positions.
Precision Agriculture
463


---

Positioning System
A complete RTKGPS system from Trimble was used. For the RTKGPS dynamic mode studies, a
6 m test bench was designed as a railway track. The GPS antenna was mounted on top of a small
vehicle designed for moving on the track without pitching and rolling. One test was done on a
North-South transect for measuring the Easting distance error, and another test on an East-West
transect for measuring the Northing distance error. For the studies of static accuracy of the
RTKGPS, a benchmark was used.
Results and discussion
Time synchronisation was based on NMEA messages of Universal Time Coordinated time (UTC
time), a 1 pulse per second (PPS) signal (both provided by the RTKGPS receiver), synchronised
with a hardware time in which was provided to each line of data sampled and stored within
DasyLab 4.0. The leading edge of the PPS coincides with the beginning of each UTC sec. Tests
of the acquisition system showed that each NMEA message of UTC is output 0.79 sec before the
corresponding PPS. By extracting 0.79 sec from the PPS hardware time and utilisation of nearest
neighbour interpolation procedures in MATLAB, it was possible to use the PPS data for
synchronising hardware time into UTC time. The procedure also generated a hardware/UTC time
table, which was used for intermediate time synchronisation for returning the UTC time for the
optical sensor readings.
The post-processing procedure in MATLAB included a control of GPS data and removal of GPS
outliers. The post-processing procedure also included a smoothing of each position using the time
as independent variable. The smoothing was done in variable and predefined intervals and by a
second order polynomial curve fitting. The data processing also included corrections for the
kinematic offset vectors illustrated in Figure 2.
Heading offset vectors for the longitudinal and transversal directions were determined individually
by linear regression on smoothed GPS data and UTC time. The number of positions for
calculating each heading offset vector was variable. The offset vectors for heading, pitch and roll
were used in the final interpolation of sensor positions.
The test results in Table 1 shows that both the data acquisition system and the data post-processing
procedures can provide a high accuracy geo-referencing of data logged when the seeder was in a
dynamic mode. The mean values for both speed showed positive values, most likely because of the
464
Precision Agriculture
Figure 1. One seeder unit replaced by an infrared light beam sensor.


---

small inclination of the test area. Test results from a seeding trial are shown in Figure 3. Figure 3
shows the deviation between true plant positions (true plant positions were measured with
RTKGPS) and estimated seed positions, calculated as estimated seed positions minus true plant
positions. Figure 3 A and B are both based on the same raw data, only including (A) or excluding
(B) the inclination data in the processing method in MATLAB.
Figure 3 B shows that the seeder was pitching towards the direction of driving. By including the
inclination data (Figure 3 A), the pitching effect was removed, and the mean deviation between true
plant and estimated seed positions were reduced by approximately 60%.
Precision Agriculture
465
Z
Transversal direction [m]
[m]
α
α
α
Point of rotation
Seed drop 
position
Distance
toolbar
GPS antenna
Inclination = α
ROLL
α
α
α
Point of rotation
Seed drop 
position
Distance 
toolbar
Driving direction
GPS antenna
Inclination = α
PITCH
Z
Longitudinal direction [m]
[m]
N
E [m]
[m]
GPS antenna
Optical Sensor
Offset Vector
Global Positions
YAW
Figure 2. Kinematic models and offset vectors. Z: Height.
Table 1.Test results from driving with the infrared sensor shown in Figure 1 along a row of canes
placed exactly on a North-South transect. Number of samples: 150.
Direction 
Speed 
Longitudinal Mean deviation [m]
Std. error
of driving
[m/s]
(True cane position - estimated cane position)
[m]
North
0.55
0.0118
0.0114
1.55
0.0123
0.0114
South
0.55
0.0118
0.0121
1.55
0.0202
0.0119
 
 
 
 
 
 
 
 
 
 
 
 
 
-0.10
-0.05
0.00
0.05
0.10
-0.10
-0.05
0.00
0.05
0.10
Driving North,                     
Mean Deviation x/y = 0.0157 m,
Std. error = 0.0076 m
Driving South,                      
Mean Deviation x/y = 0,0173 m,
Std. error = 0.0080 m
[m]
[m]
¨y
¨x
A
-0.10
-0.05
0.00
0.05
0.10
-0.10
-0.05
0.00
0.05
0.10
Driving North,                     
Mean Deviation x/y = 0.0370 m,
Std. error = 0.0093 m
Driving South,                      
Mean Deviation x/y = 0,0537 m,
Std. error = 0.0159 m
[m]
[m]
¨y
¨x
B
Figure 3.Test results at driving speed of 0.55 m/s and seed spacing of 0.202 m (~ seeding disc
with same speed as driving speed). ∆y: deviation in longitudinal direction (~direction of driving).
∆x: deviation in transversal direction.


---

RTK-GPS Tests
The 24-hour RTKGPS static test was done to reveal the system repeatability and behaviour for
different number of visible satellites. Positions were logged at 1 sec. intervals for 24 hours. The
RTK-GPS dynamic test was done to reveal the system repeatability in dynamic mode. Table 2
summarise the test results.
The availability of 7 satellites or more were observed at 43% of the transmitted positions during
the 24-hour test. The dynamic test showed difference between Northing distance error and Easting
distance error, most likely because of the different number of visible satellites.
Conclusions
The instrumentation and methodology developed in this project enabled very precise geo-
referencing of seeds from field operations with a seeder. The position deviations measured between
true plant positions and estimated seed positions showed that the seeder altitude have large
influence on the overall accuracy. By including the inclination data the mean deviation between
true plant and estimated seed positions were reduced by approximately 60%. The test results of the
seeder showed that the overall accuracy of geo-referencing seeds from dynamic mode of the seeder
is acceptable to ensure an accurate targeting of treatments to or around individual plants. The
position deviations measured when testing the accuracy of RTKGPS under field conditions
(dynamic mode) showed that low number of visible satellites (≤5) will decrease the overall
accuracy of geo-referencing seeds from field operations with the seeder.
Acknowledgements
We acknowledge Kverneland company supporting us with their expertise and for providing the
precision seeder Monopill. We also thank ‘Forskning for Økologisk Jordbrug’(FØJO) for funding
the project.
466
Precision Agriculture
Table 2. Circular error probable (CEP), two-distance root mean square (2DRMS) values, and
statistics for GPS modes and different number of visible satellites (Leva et al.,1996,Van Diggelen,
1998).
GPS mode
Static test 
Dynamic test 
(average of 5 repetitions)
(No. of visible satellites)
Direction
4
5
6
7
8
9
Northing 
Easting 
(6-8 sat.)
(5 sat.)
No. of samples
436
600
600
600
600
600
Mean HDOP
2.34
2.16
1.9
1.16
1.3
1.11
2.1
2.5
CEP [mm]
1400
860
894
316
707
781
578
1204
2DRMS [mm]
882
1043
1091
702
929
728
Horizontal mean 1444
867
919
347
700
782
622
1300
deviation [mm]
Std. error [mm]
380
405
242
188
331
222
416
880


---

References
Griepentrog, H.W. and Nørremark, M. 2001. Bestandesführung mittels kartierter Pflanzenpositionen (Crop
management with mapped plant positions). In: Proceedings VDI Conference on Agricultural Engineering
Hannover, pp. 285-290. VDI Publisher, Düsseldorf.
Griepentrog, H.W.; Nørremark, M.; Nielsen, H. and Blackmore, S. 2003. Individual plant care in cropping
systems. In: Proceedings of the 4th European Conference on Precision Agriculture, ed. J V Stafford,
Wageningen Academic Publishers, The Netherlands.
Lee, W.S.; Slaughter, D.C. and Giles, D.K. 1999. Robotic weed control system for tomatoes. Precision
Agriculture 1 95-113.
Leva, J.L.; de Haag, M.U. and Van Dyke, K. 1996. Performance of standalone GPS. In:
Understanding GPS Principles and Applications, ed. E.D. Kaplan, Artech House Inc., Norwood, USA, 237-
319.
Van Diggelen, F. 1998. GPS accuracy: Lies, damn lies, and statistics. GPS World, 9 (1) 41-45
Van Zuydam, R. 1999. A driver’s steering aid for an agricultural implement, based on an electronic map and
real time kinematic DGPS. Computers and Electronics in Agriculture 24 (3) 153-163.
Precision Agriculture
467
