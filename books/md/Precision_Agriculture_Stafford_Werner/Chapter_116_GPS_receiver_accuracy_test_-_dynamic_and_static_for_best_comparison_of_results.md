# GPS receiver accuracy test - dynamic and static for best comparison of results

*Source: Precision Agriculture (Stafford & Werner), pages 718-723*

GPS receiver accuracy test - dynamic and static for best
comparison of results
Cornelia Weltzien1, Patrick Noack2 and Krister Persson3
1Deutsche Landwirtschafts-Gesellschaft e.V. (DLG), Test Centre for Agricultural
Machinery,Lerchensteig 42, 14469 Potsdam, Germany
2geo-konzept, Gut Wittenfeld, 85111 Adelschlag, Germany
3Danish Institute of Agricultural Sciences (DIAS), Research Centre Bygholm, Shutjesvej 17, 8700
Horsens, Denmark
c .weltzien@dlg-frankfurt.de
Abstract
The accuracy of DGPS receiver performance in agricultural environments has been evaluated in
static and dynamic tests at the DLG Test centre for agricultural machinery in Groß-Umstadt,
Germany. The test set-up was designed to enable long term dynamic testing under repeatable
agricultural conditions. The results were used to group the receivers into different categories of
accuracy. They showed that shading, multi-path and noise/interference influence the performance
of each receiver differently. The results showed good performance for all systems tested. A dual
frequency receiver with high precision augmentation system was tested and showed decimetre level
accuracy.
Keywords: GPS, testing, accuracy, standard.
Introduction
GPS receivers have been widely tested (e.g. Saunders et al, 1996; Steinmayer et al, 1999;
Stombaugh et al 2002) As GPS performance is improved steadily and new dual frequency systems
are available, renewed testing was advised. Testing under field conditions as well as tests on
specific system performance have been executed before. The new test set-up focused on the overall
performance of GPS systems during a long term dynamic test under realistic agricultural
environments. A first goal was to reproduce the GPS performance which is achieved under
(difficult) field conditions on a test rig. In comparison to other test areas which were chosen to be
in the open and unobstructed, in this test an intended restraint was placed on the receiver
performance by shading from a porch roof close to the test rig. The set-up was chosen to achieve
comparable and widely applicable results.
Expert advice and a standard proposal for dynamic GPS testing (Stombaugh, 2002) as well as the
experience with in-field measurements during the preagro research project (Weltzien et al, 2002)
were the basis for developing a test procedure for static and dynamic accuracy of DGPS receivers
for agricultural application. This took into account the key variables that affect GPS performance:
•
Satellite constellation and geometry / atmospheric conditions
•
Multi-path and GPS interference / RF interference or noise
•
Quality of GPS components / receiver type / correction source
•
Filtering and smoothing algorithms / truncating of decimals
Materials and methods
The endurance test rig at the DLG test centre for agricultural machinery has been adapted for
dynamic GPS receiver testing. This automatic self-propelled test rig travels along a circular course
Precision Agriculture
717


---

at a user defined speed and is pivoted in the centre of the circle (‘circuit’). The radius of the receiver
path is 21.9 m. The circuit centre and reference points A-D (Figure 1) have been surveyed with a
Trimble 4000ssi GPS system (cm accuracy, reference system ERTS89). The antennas were placed
on a 1 m by 2 m metal plate lined up along the travel path at ca. 0.25 m offsets. The six receivers
were tested simultaneously. Data was logged for 24 hours at 1Hz in three repetitions. The
measurements were executed between May 2002 and June 2002.
During the dynamic test, the speed was constant at 2.3 m/s. The test hall porch roof in the southwest
of the course is 4 m high, the edge touches the circumference of the circuit tangentially, causing
shading of signals at each pass. This is limitation was designed to further test the receiver
performance. For the static test, the test rig was positioned at the reference point ‘B’ (accurately
surveyed to +/- 2 cm).
At the reference points (A-D Figure 1), an angle bar is fixed to the ground. On each pass, the signal
from an approximating sensor fixed to the test rig was recorded as a marker by the Trimble 4000ssi
reference receiver. Knowing the position of the reference points and the exact passing time, the true
test rig position was calculated for each full second. Using the UTC time from the NMEA / GGA
string from the GPS receiver, the different data sets were synchronised. All datasets were recorded
in geographic WGS84 polar co-ordinates and transformed to Cartesian X (Easting) / Y (Northing)
co-ordinates. For the data corrected by satellite based systems an offset was applied to transform from
the International Reference Frame 2001 (ITRF01) to the European Reference System (ETRS89).
The six receivers in the test were:
I.
Garmin ‘GPS Mouse’, 12 channel GPS receiver, GPS standalone (external Differential
correction possible). 15 m RMS specified static accuracy.
II.
Trimble AgGPS132, 12 channel DGPS receiver, GPS standalone (Differential corrections
disabled). 10 m estimated static accuracy.
III. geo-kombi 12 B plus, 12 channel, DGPS receiver, ALF Long Wave Radio differential
correction signal. 1 m horizontal 95% specified static accuracy.
IV. Leica G50, 12 channel, DGPS receiver, Landstar L-Band satellite differential correction
signal. < 1 m specified static accuracy.
V.
Trimble AgGPS114, 12 channel DGPS receiver, Omnistar L-Band satellite differential
correction signal. < 1 m specified static accuracy.
VI. Omnistar HP 8200, dual frequency receiver, Omnistar HP wide area dual frequency GPS
Augmentation Service . 10 cm demonstrated static accuracy.
718
Precision Agriculture
N
C 
A
D
Base 
Stationary 
Tests 
B
Figure 1.Aerial view of the test area, reference points A-D, track diameter 44 m, test hall porch
roof 4 m height. Stationary Tests at point B.


---

The ‘specified accuracy’ is the value provided by the manufacturer, test procedure or the
statistical measure is not always mentioned.
Data analysis
Per definition accuracy is a measure of correctness for the given position according to a true
position (absolute) or a local truth (relative). Variability is the spread of positions in space about
the mean of the data (relative) (Stombaugh 2002).
For this test relative as well as absolute accuracy were calculated for all data. The formulas from
Table 1 were used to calculate the metric deviation at each point separate for X and Y direction.
From those values the horizontal deviation at each point was derived. The results of horizontal
deviation were grouped in 0.1 m error classes and a cumulative distribution was created (Figure
3). In Table 3, the values for ‘measured distribution’ are taken from the cumulative distribution
(Figure 3).
As the shading of the porch roof is a periodical strain on the GPS performance the dynamic results
of some receivers didn’t show a normal distribution. Data reduction was needed in order to calculate
the standard deviation and the mean square position error. This was executed applying the “3s-rule”
which means that all values greater than three times the standard deviation have been deleted.
The data analysis was executed for the full 24h not discriminating between the time of the day. The
DOP was different for each receiver and varying during the time of day and the 3 dates. Mean DOP
was < 1.5 (GPS standalone <1.2 / Dual frequency < 2.7) The mean number of satellites was 8
ranging from 4 to 12.
Precision Agriculture
719
Table 1.Statistical measures used for the evaluation of the GPS data.Wübbena and Bagge (1995),
Sachs (1999).
Statistical 
Description
Formula
Confidence Dimension
Measure
Absolute 
Root mean square 
68.3%
1 d
rms sabs
error or empirical 
standard deviation 
easting or northing
Relative 
Standard deviation of 
68.3%
1 D
RMS Serror ,
error easting, northing 
crosstrack 
or radius (crosstrack 
error
error)
MSPE or 
Mean square position 
63 - 68 %
2 D
dRMS
Error or distance RMS
(according to Rayleigh error model, simplification)
CEP
Circular error probable CEP = 0.59•(SN+SE)
50%
2 D
CEP95
95% confidence CEP
CEP95 = 2.08•CEP
95%
2 D
CEP99
99% confidence CEP
CEP99 = 2.58•CEP
99%
2 D
Applied 
UTC = GPS -13s 
Reference system ITRF01 to ERTS89 ∆R = 27 cm
offsets:
1
1
2
−
= 
=
N
Dev
s
N
i
i
abs
 
(
)
)1
(
1
2
1
2
−




−
⋅
=


=
=
N
N
Dev
Dev
N
s
N
i
N
i
i
i
Error
)
(
2
2
E
N
P
s
s
s
+
=


---

Results and discussion
The results showed clear distinctions between the different types of receivers. The specification is
met for all receivers. The difference in the static accuracy between GPS standalone with Trimble
AgGPS132 (1.5 m) and the Garmin Mouse (3.4 m) is mainly caused by filtering of the AgGPS,
both values are very good for GPS standalone solutions. (Figure 4)
720
Precision Agriculture
0%
10%
20%
30%
40%
50%
60%
70%
80%
90%
100%
0.1
0.6
1.1
1.6
2.1
2.6
3.1
3.6
4.1
4.6
5.1
5.6
6.1
6.6
7.1
7.6
8.1
8.6
9.1
9.6
Errorclasses [m]
Abundance (Count / Class) [%]
Trimble AgGPS114 DGPS Omnistar
Trimble AgGPS132 GPS
Garmin Maus GPS
geo-kombi 12B plus DGPS LW 
Leica GS50 DGPS Thales 
Omnistar HP dual frequency
 
Figure 3. Cumulative distribution of the dynamic horizontal deviation, absolute accuracy
compared to the reference (Absolute DevR).
0.0
0.5
1.0
1.5
2.0
2.5
3.0
3.5
Omnistar HP
Trimble
Ag114
Omnistar
Leica GS50
Thales
geo-kombi
LW
Trimble
Ag132 GPS 
Garmin
Maus
Deviation [m]
Static Absolute
DevR             68 %
Dynamic Absolut
DevR             68 %
Static Horizontal
Mean Error
Dynamic Mean
Horizontal Error
Dynamic
Crosstrack Error
 
gure 4. Test results comparing static vs. dynamic measurements: horizontal absolu
Figure 4.Test results comparing static vs. dynamic measurements: horizontal absolute accuracy
(68% confidence), mean error or BIAS (58% confidence) and the cross track error (dynamic
measurements only, 68% confidence).


---

Also due to filtering, dynamic accuracy was better than static accuracy especially for the Garmin
receiver. For the Omnistar HP, the static accuracy was better. However, signal loss during dynamic
testing due to shading and lengthy re-initialisation times reduced the accuracy.
The dynamic test results showed numerous outliers especially for the Trimble AgGPS114. Reasons
for the outliers were interference phenomena because of insufficient antenna offsets (25 cm) and
multi-path. Outliers of this magnitude, have not been seen during extended in-field testing
(Weltzien 2002). Outliers were deleted from the data set in order to achieve a normal distribution.
Robust statistical measures should be considered for a future test standard. (Resnik and Bill, 2000)
Data from the Omnistar HP and the Trimble AgGPS114 needed more data reduction (Table 2).
There is a trade-off between high GPS accuracy and continuous operation.
As GPS accuracy is a function of several parameters including location, time and date all numeric
results hold true for the specific time, date and test location only. Useful test results for
Precision Agriculture
721
Table 2. Comparison of measured distribution and calculated statistical measures.
Measured distribution of dynamic 
Statistical measures of dynamic 
absolute horizontal deviation [m]
absolute horizontal deviation [m]
Receiver
Count
50 % 68 % 95 %
98 %
Data Red CEP MSPE 
CEP CEP 
[%]
50%
63 - 68 % 95%
99%
Omnistar HP
228220 0.2
0.3
1.3
2.6
5.1
0.3
0.4
0.7
0.8
Trimble Ag114 Omnistar 229807 0.3
0.4
1.1
7.6
3.8
0.4
0.4
0.7
0.9
Leica Thales
229284 0.4
0.5
1.2
1.6
1.1
0.5
0.6
1.1
1.3
GeoKombi LW
229860 0.7
0.9
2.1
3
0.6
0.9
1.1
1.9
2.3
Trimble Ag132 GPS
229890 1.8
2.4
4.7
6.1
0.5
2.0
2.5
4.2
5.2
Garmin Mouse
229889 2.2
2.9
5.7
6.7
0.5
2.3
2.9
4.8
6.0
Table 3. Classes of receiver performance (modified from Buick 2002). Measured accuracy for
each receiver is the dynamic or static absolute horizontal accuracy (the higher value).
Class
Class 0
Class I
Class II
Class III
Class IV
GPS-System
GPS
DGPS
DGPS
Dual frequency GPS
RTK GPS
Recommended
Navigation,Logistic,
Yield mapping,
Guidance during
Automated vehicle,
Survey,,
applications
Crop scouting,
Rate control,
Rate control,tillage,
Guidance row-crop
Field Robotics
Sampling
field boundary
broad-acre planting
applications
single plant position
Correction 
-
Radio beacons 
As Class I and:
Wide area services
Dedicated base or
source
or SPAS
L-Band satellite
for decimeter GPS
Virtual Ref.System
Specified accuracy
~ 10 m
1-5 m
< 1m
10 - 30 cm
< 5cm
Price receiver ≥
200,-€
1000,-€
2500,-€
6000,-€
30000,-€
Receiver /
Garmin GPS Mouse
GeoKombi 12B plus Trimble AgGPS114
Omnistar HP /
Accuracy tested
standalone / 3.5 m
LW DGPS / 0.9 m
Omnistar / 0.6 m
0.3 m
Receiver /
Trimble AgGPS132
Accuracy Class II
Leica GS 50 Thales
Accuracy tested
Standalone / 2.5 m
System Class I
Landstar / 0.6 m


---

agricultural applications at different locations are needed in order to give recommendations. For
this reason, the classification system, rather than a numerical measure of receiver performance, was
adopted from Buick (2002), (Table 3).
Conclusions
Static and dynamic tests of DGPS accuracy in the agricultural environment are necessary. In order
to produce comparable accuracy measures at different locations, a common test standard is needed.
With the set-up described above, it was possible to reliably determine useful accuracy measures.
The test environment at the DLG is realistic for agricultural applications. The results using the
classification system are useful for users and advisors. The new generation of dual frequency
receivers is capable of decimetre accuracy.
Acknowledgements
The authors like to thank the companies who joined in the test. Special thanks goes to Trimble who
provided the reference receiver system and geo-konzept for extended support.
References
Buick, R. 2002. Personal Communication.
Resnik, B., Bill, R. 2000. Vermessungskunde für den Planungs-, Bau- und Umweltbereich (Science of
Surveying for Planning, Construction and Environment), Wichmann Verlag
Sachs, L. 1999. Angewandte Statistik (Applied Statistics), 9. überarbeitete Auflage, Springer-Verlag
Saunders, S., Larscheid, G., Blackmore, S., Stafford, J. 1996. A Method for Direct Comparison of Differential
Global Positioning Systems Suitable for Precision Farming, In: Proceedings of the 3rd International
Conference on Precision Agriculture, eds. P. C. Robert, R. H. Rust, and W. E. Larson, ASA-CSSA-SSSA,
Madison, WI, USA. pp. 663-674
Steinmayer, T., Auernhammer, H., Demmel, M. 1999. Genauigkeitsanalysen zum einsatz von DGPS bei
Feldarbeiten (Accuracy Analysis on DGPS Applications During Fieldwork), Landtechnik 4 212-213
Stombaugh, T., Shearer, S.A., Fulton J. M., Ehsani, R. 2002. Elements of a Dynamic GPS Test Standard, ASAE
Paper Number: 021150, American Society of Agricultural Engineers, St Joseph, MI, USA.
Weltzien, C., Chappuis, V. A., Kromer, K.-H., Persson, K., Resnik, B., Schmittmann, O. 2002.
Technikbetreuung und -vergleich. (Technical support and Evaluation) In: Werner, A. Jarfe, A. [Eds.].
Precision Agriculture: Herausforderung an integrative Forschung, Entwicklung und Anwendung (PA:
Challenge to Integrated Research, Development and Application), KTBL-Sonderveröffentlichung 038, pp.
163-168.
Wübbena, G., Bagge, A., 1995. Präzises DGPS in Echtzeit für Vermessung und GIS-Anwendungen (Precise
Real Time DGPS for Survey and GIS Applications). DVW-Praxisseminar DGPS-Anwendungen,
Hamburg, Sept.
722
Precision Agriculture
