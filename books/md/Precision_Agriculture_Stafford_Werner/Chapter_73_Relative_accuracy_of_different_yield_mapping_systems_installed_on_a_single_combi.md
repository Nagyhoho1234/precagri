# Relative accuracy of different yield mapping systems installed on a single combine harvester

*Source: Precision Agriculture (Stafford & Werner), pages 452-457*

Relative accuracy of different yield mapping systems installed on
a single combine harvester
P.O. Noack1, T. Muhr1 and M. Demmel2
1geo-konzept GmbH, Gut Wittenfeld, D-85111 Adelschlag, Germany
2 Technical University of Munich, Department of Bio Resources and Land Use Technology, Crop
Production Engineering,, Staudengarten 2, D-85350 Freising, Germany
pnoack@geo-konzept.de, markus.demmel@wzw.tum.de
Abstract
Yield mapping is becoming a common feature of combine harvesters. Thus good knowledge about
the accuracy of yield mapping systems is necessary for adequately interpreting yield maps,
especially when comparing yield maps generated from data collected with different yield
measurement systems.
Yield maps with different grid sizes generated from yield data that was collected with different
yield mapping systems fitted on one combine harvester have been compared on a grid-to-grid
basis. In order to compare the resulting yield maps, the differences between corresponding grid
values were analysed for their range and variation.
Keywords: yield mapping, accuracy
Introduction
Yield mapping is a tool which is frequently used in plant production systems and it is becoming
more popular. With farmers, farm cooperatives and contractors operating different kinds of
combines utilising different yield measurement systems, the comparability of yield data collected
with these yield measurement systems becomes an important issue. It is especially critical when
yield maps are generated from data collected with different yield measurement systems in different
years and these maps are combined.
Numerous research projects have investigated the accuracy of yield monitors. Auernhammer et al
(1993) compared results from yield monitors to those from a platform scale on the basis of 274
grain tank loads.They found the relative measuring accuracy to be about 1 % with a standard
variance of about 3 %. Al-Mahasneh and Colvin (2000) found that the correlation between
measurements of a yield sensor and an in-board electronic scale significantly increased with
harvest distance.
Previous investigations indicate that yield data collected with different yield measurement
systems may vary, especially when grain feed rates are low (Isensee, 2001). Noack et al (2001a,
2001b,) and Noack and Muhr (2002) reported that accumulating spatial data using Inverse Distance
interpolation helped to improve yield map comparability with increasing grid cell size having a
positive effect on correlations between grid cell values.
As part of the preagro integrated research project yield data collected with different yield
measurement systems on one combine harvester during the harvest campaign 2001 and 2002 have
been compared in order to
(a) further investigate the comparability of yield maps and
(b) verify the effect of H-Method filtering on yield data.
Precision Agriculture
451


---

Materials and methods
During the harvesting in 2001 and 2002, a MF 72 combine harvester equipped with Datavision
Flowcontrol and AgLeader 565 yield measurement systems both measuring the same grain flow
was operated on different fields of the Gut Wittenfeld farm in Bavaria, Germany (480 50’ N, 110
12’E). Both systems were fed with position data from the same GPS receiver (Trimble AgGPS 132
using OmniSTAR differential corrections). The Datavision system logged yield data at an interval
of 3 s, the Agleader was setup to log at 1 s intervals. The Agleader system uses an impact plate in
the grain elevator to determine the mass flow. The Datavision system determines the grain flow by
measuring the grain volume on the elevator paddels with a radiometrical device.
Yield data from both systems was filtered with the H-Method (Noack et al, 2001a) comparing yield
measurements in tracks with those from neighbouring tracks. Filtered and raw yield data from both
systems were used to generate yield maps with grid cell sizes between 5 and 50 m in 5 m steps
using Inverse Distance interpolation. For each grid size the search radius (1-, 1.5- and 2-fold of grid
cell size) and the power for the calculation of inverse distance (0, 1, 2) were varied. The calculations
produced 360 yield maps per field. The difference between the grid cell values at the same location
were calculated to compare the yield maps derived from raw data and from filtered data for both
yield measurement systems. 90 yield difference maps were generated for both filtered and raw data.
Finally, the average and standard deviation of differences between grid cell values and the Pearson
correlation coefficient between grid cell values were determined.
Results
Table 1 shows the average of mean yields and of standard deviations in grid cell values over all grid
sizes and inverse distance parameter variations for both filtered and raw data arranged by yield
measurement systems.
The comparison of mean yields generated from raw data revealed that the Datavision system tends
to indicate higher mean yields for high yielding fields (No 1,2,5,6) whereas mean yields for lower
yielding fields (No 3,4,7,8) were higher for the Agleader system. The differences between mean
yields generated from raw data were up to 20 %. The standard deviations of grid cell values was
substantially higher for the AgLeader system on all fields for both raw and filtered data.
Filtering removed about 50 % more data from AgLeader raw data files than from Datavision raw
data files and led to a decrease of standard deviations of grid cell values for the AgLeader system
for all fields. The standard deviations of grid cell values were not affected by filtering the raw data
files collected with the Datavision system. After filtering, the standard deviations of grid cell values
converged.
Table 2 shows the results of the comparison of raw and filtered yield maps from both systems and
statistical characteristics of the derived yield difference maps. The average correlation over all grid
sizes between the grid cell values of the two raw maps differed substantially between the fields
(0.41 - 0.90). Except for the field Allee, the correlation between the filtered yield maps was lower
than that between the raw yield maps. The relation between correlations and grid size was much
lower than reported by Muhr and Noack (2002) and some correlations were independent of grid
cell size.
The mean difference and the standard deviation of differences between grid cell values were
calculated for all yield difference maps. The average standard deviations of differences were higher
for the comparison between raw yield maps except for the field Wittenfeld. Also, the average of
standard deviations were higher for the comparison between raw yield maps (except field
Wittenfeld).
Filtering did not necessarily help to minimize the mean difference. However, in most cases the
standard deviation of differences was lower after filtering. The mean difference between the grid
452
Precision Agriculture


---

cell values of the raw data maps of field Seminar (2001, grid cell size 5 m, search radius 10 m, 2663
grid cells) was lower (0.14 tha-1) than the difference between the grid cell values of the filtered
maps (-0.47 tha-1, 2222 grid cells), but filtering led to a decrease in standard deviation from 1.31
tha-1 (raw data) to 0.67 tha-1 (filtered data).
Figure 1 shows the frequency of differences between grid cells. Filtered data is more evenly
distributed around its mean. The filter has mainly removed data where the Datavision system
measured higher yields than the AgLeader system.
Discussion
In the absence of an absolute measurement of yield the comparison between the yield maps
generated from yield data collected with the AgLeader and the Datavision yield measurement
systems cannot indicate whether one system is more accurate than the other.
However, the results indicate that the data collected with the two yield measurement systems differ
in reliability. This may be due to different sensitivity of the sensors to changes in grain flow. On
the other hand, it is known that yield monitors filter raw measurements to a different degree before
logging a value to memory. In this case, filtering prior to logging in the Datavision system would
Precision Agriculture
453
Table 1. Mean yield of grid cell values and standard deviation of grid cell values averaged over all
grid sizes for both yield measurement systems, filtered and raw data.
Raw
Filtered
No Field name
Year
Mean yield Standard 
Mean yield 
Standard 
percent 
(t ha-1)
deviation
(t ha-1)
deviation
filtered
Datavision flowcontrol
1
Seminar
2001
7.19
0.87
7.42
0.73
19.5%
2
Allee
2002
6.27
1.03
6.47
1.04
35.4%
3
Bahndamm unten
2002
3.89
0.64
3.99
0.66
34.4%
4
Lukas
2002
4.74
0.65
4.94
0.54
43.2%
5
Prielhof
2002
8.44
1.03
8.60
0.93
32.2%
6
Schlag1
2002
7.71
1.32
7.87
1.30
14.9%
7
Seminar
2002
3.30
0.55
3.44
0.52
29.3%
8
Wittenfeld
2002
6.79
2.07
7.01
2.15
19.0%
Total average
6.04
1.02
6.22
0.99
29.0%
AgLeader 565
1
Seminar
2001
6.87
1.76
7.86
0.97
38.0%
2
Allee
2002
5.74
1.19
6.24
0.87
45.2%
3
Bahndamm unten
2002
4.19
1.05
4.56
0.78
52.7%
4
Lukas
2002
5.29
1.13
6.23
0.72
51.6%
5
Prielhof
2002
6.74
1.52
7.85
0.77
39.0%
6
Schlag1
2002
6.87
1.78
7.55
1.18
33.3%
7
Seminar
2002
4.19
0.87
4.62
0.62
55.1%
8
Wittenfeld
2002
7.45
1.59
8.39
0.66
39.3%
Total average
5.02
1.36
6.66
0.82
44.0%


---

454
Precision Agriculture
Table 2. Correlation between grid cell values of yield maps generated from data collected with
Datavision and AgLeader for both filtered and raw data averaged over all grid sizes. Standard
deviation of mean differences and mean of standard deviation of differences between grid cell
values.
Correlation
Yield difference (t ha-1)
Standard deviation 
Mean of 
of difference
standard deviation
No Fieldname
year
raw
filtered
Raw
filtered
raw
filtered
1
Seminar
2001
0.86
0.82
0.22
0.04
1.09
0.55
2
Allee
2002
0.69
0.80
0.08
0.03
0.89
0.63
3
Bahndamm unten
2002
0.41
0.36
0.12
0.06
0.99
0.82
4
Lukas
2002
0.72
0.69
0.13
0.04
0.82
0.53
5
Prielhof
2002
0.85
0.71
0.17
0.04
0.84
0.58
6
Schlag1
2002
0.90
0.85
0.07
0.09
0.82
0.70
7
Seminar
2002
0.65
0.74
0.07
0.02
0.67
0.43
8
Wittenfeld
2002
0.68
0.52
0.15
0.18
1.54
1.91
Total average
0.72
0.69
0.13
0.06
0.96
0.77
0%
2%
4%
6%
8%
10%
12%
-4.0
-3.5
-3.0
-2.5
-2.0
-1.5
-1.0
-0.5
0.0
0.5
1.0
1.5
2.0
2.5
3.0
3.5
4.0
yield difference in t/ha
percentage of values
Raw
Filtered
Figure 1.Frequency of yield differences of grid cells (Datavision - Agleader, field Seminar, 2001, 5
m grid).


---

explain the differences in variation of mean yield and standard deviation as well as the standard
deviation being stable after filtering with the H-Method. The latter is therefore considered more
likely than the Datavision sensor being less sensitive changes in grain flow.
The correlation between the raw and the filtered yield maps varied substantially between the fields
investigated for both filtered and unfiltered data. With the smoothing effect of filtering prior to
logging in the Datavision system the yield in low yielding spots may be overestimated. This would
result in extending the range of values and in the correlation coefficients decreasing substantially.
The average standard deviations of yield differences were substantially diminished by filtering in
yield maps from 6 out of 8 fields (average decrease: 180 %). The average of standard deviation of
yield differences even decreased in 7 out of 8 cases (average decrease:40 %). This indicates that
filtering helped to improve the comparability of yield maps. The increased stability of differences
after filtering does not mean that filtering reduced the difference itself. Systematic differences
between the yield measurements may always occur and is due mainly to missing or wrong
calibration of the sensors. The Datavision system indicating higher mean yields on high yielding
fields and lower mean yields on low yielding fields may also be due to calibration. Yield sensors
should be calibrated at different grain flow rates.
Conclusions
The yield measurement systems investigated here log data with different qualities with respect to
reliability. The AgLeader system seems to be more sensitive to rapid changes in yield than the
Datavision system. On the other hand, it is more likely to produce erroneous measurements.
Filtering yield data with the H-Method helped to remove erroneous measurements collected with
the AgLeader system and improved the relative comparability of yield maps generated with filtered
data from the two yield measurement systems.
Regular calibration of sensors and sensible operation of combine harvesters are prerequisites for
the improvement in the comparability of yield maps generated from yield data collected with
different yield mapping systems.
Acknowledgements
The preagro project (www.preagro.de) was funded by BMBF (German Federal Ministry for
Education and Research) and managed by ZALF (Zentrum für Agrar- und Landnutzungsforschung,
Muencheberg, Germany; www.zalf.de).
References
Al-Mahasneh, M.A., Colvin, T.S. 2000. Verification of Yield Monitor Performance for On-the-go
Measurement of Yield with an In-board Electronic Scale. In: Transactions of the ASAE, 43(4), 801-807.
Auernhammer, H., Muhr, K., Rottmeier, J., Wild, K. 1993. Yield Measurements on Combine Harvesters. ASAE
Paper No. 931506. ASAE, St. Joseph, MI, USA.
Isensee,E., Krippahl, S. 2001. Online-Vergleich von Ertragsmesssystemen im Mähdrescher (Online
comparison of yield measurement systems). Landtechnik, KTBL (ed) 4 274-275.
Muhr, T., Noack, P. 2002. Aufbereitung von Ertragsdaten (Preparation of yield maps). In : Precision
Agriculture, Herausforderung an Integrative Forschung, Entwicklung und Anwendung in der Praxis.
Werner, A., Jarfe, A. (eds). KTBL Sonderveröffentlichung 038. ISBN 3-9808279-0-9.
Noack, P.O., Muhr, T., Demmel, M. 2001a. Long term studies on determination and elimination of errors
occurring during the process of georeferenced yield data collection on combine harvesters. In: Proceedings
of the 3rd European Conference on Precision Agriculture. Grenier, G., Blackmore, S. (eds). agro
Montpellier 2 833-837.
Precision Agriculture
455


---

Noack, P.O., Muhr, T., Demmel, M. 2001b. Langzeitstudie zur Bestimmung von Fehlern während der
georeferenzierten Erfassung von Ertragsdaten auf Mähdreschern (Long term studies on determination and
elimination of errors occurring during the process of georeferenced yield data collection on combine
harvesters). Tagung Landtechnik 2001, VDI -Berichte 1636, 243 - 247.
456
Precision Agriculture
