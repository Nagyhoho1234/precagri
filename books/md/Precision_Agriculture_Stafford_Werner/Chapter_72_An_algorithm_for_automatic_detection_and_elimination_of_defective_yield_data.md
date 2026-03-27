# An algorithm for automatic detection and elimination of defective yield data

*Source: Precision Agriculture (Stafford & Werner), pages 446-451*

An algorithm for automatic detection and elimination of
defective yield data
P.O. Noack1, T. Muhr1 and M. Demmel2
1geo-konzept GmbH, Gut Wittenfeld, D-85111 Adelschlag, Germany
2Technical University of Munich, Department of Bio Resources and Land Use Technology, Crop
Production Engineering,, Staudengarten 2, D-85350 Freising, Germany
pnoack@geo-konzept.de
Abstract
Yield measurement systems are not only extensively used to collect yield data in academic and
industrial research projects but they are also becoming common in crop production.
Yield sensors on combine harvesters are operating in harsh environments and are therefore
producing measurements that contain defective data. Also, the change of external parameters
influencing the grain flow (e.g. combine speed, lodged grain) will affect the quality of yield
measurements.
A complex of algorithms called the H-Method based on the identification of combine tracks and
the detection of their neighbourhood relations has been developed in order to detect and eliminate
erroneous yield measurements.
Keywords: yield mapping, error detection, filtering
Introduction
Yield maps generated from data collected with yield measurement systems are a very useful tool
in research projects and in crop production. They can provide information on the success of
management strategies as well revealing the impact of different treatments in field trials.
Furthermore, yield maps play an important role in precision farming and may be used as input for
the generation of application maps (e.g. herbicide, fertilizer).
Yield monitoring systems and their sensors are subject to harsh and changing environments. They
are therefore likely to produce erroneous yield measurements. The sources of error have been
described and classified by Blackmore and Marshall (1996).
Previous investigations by others have shown that yield monitoring systems determine yield with
an average accuracy of 1 to 3 % on a grain tank load basis (Auernhammer et al, 1993; Isensee and
Krippahl, 2001; PAMI 1999). However, these studies also revealed differences of up to 12 %
between the yield measurements from the yield monitoring systems and a scale weight.
Al-Mahasneh and Colvin (2000) used an in-board electronic scale to monitor the weight of the
grain tank while harvesting. They found that accumulating single yield measurements over 40 to
70 m helped to raise the correlation between the measurements from the yield monitor and the scale
weight from 0.75 to 0.95.
These results clearly indicate that single yield measurements cannot be regarded as being reliable.
Accumulating or averaging the data over time (or space) helps to improve the reliability of the
resulting value while reducing its spatial resolution. Several approaches have been made to filter
erroneous yield measurements in order to improve the quality of yield maps. Filters using fixed
or variable (based on the standard deviation) thresholds are a common method for filtering yield
data. This method is simplistic and may, depending on its settings, either remove correct
measurements or leave erroneous data points in the dataset.
Precision Agriculture
445


---

Blackmore ans Marshall (1996) suggested a potential mapping technique where yield data within
a known area is summated. While helping to remove crop width errors potential mapping is
sensitive to missing data. Beck et al (2001) reported that the TYME filter that they developed
successfully removed erroneous datapoints from yield data sets. It actually comprised of different
filters with a bitmap based overlap filter being one of the main components. This component again
is sensitive to missing data and GPS location errors.
Rands (1995) has presented an expert filter that combined thresholds for yield measurements with
thresholds for GPS quality data (DOP, number of satellites, speed, e.g.). With the removal of
selective availability DGPS positioning is much more reliable and errors in positioning are seldom
encountered now.
Thylen et al (2000) described a method which judges the reliability of yield data on the basis of
the mean and the variance of neighbouring yield data. The filter helped to decrease the nugget
variance of global semivariograms and increased the explained variance of yield.
Taylor et al (2000) used multi-purpose grid mapping (MPGM) for filtering yield data. The
coefficient of variance of yield and grain flow rates within grid cells determined whether the mean
or the median of yield data are assigned to the grid cell. MPGM proved to remove harvest width
errors effectively.
Over the last three years a filtering technique called the H-Method (Noack et al, 2001) has been
developed as part of the ‘preagro’ integrated project (www.preagro.de). It is based on the detection
of combine tracks and compares yield measurements between neighbouring tracks. It does not rely
on complete datasets and may even help to address problems related to different combines
harvesting one field. The H-Method has now been tested on various data sets and has substantially
improved the quality of the resulting yield maps.
Materials and methods
The H-Method has been coded in Microsoft Visual Basic 6.0. It is embedded in other code that
facilitates the import of different yield raw data files into Micosoft Access databases, clipping with
field boundaries in ESRI Shapefile format (www.esri.com) and coordinate conversion.
The algorithms are based on a minimum set of information. Apart from position and yield it only
requires date and time of recording. After the import procedure data is stored in chronological order
and processed step-by-step (Figure 1):
Step 1 (Preprocessing):
Several derived parameters are calculated for later use (heading, angular speed, floating average
of yield, local standard deviation of yield).
Step 2 (Track Recognition):
Track recognition is achieved by detecting changes in angular speed and heading. Tracks with less
than 10 data points are excluded from further processing. The track recognition part of the code
also determines the nearest tracks to the left and right hand side of every data point.
Step 3 (Filtering) :
The actual filtering is accomplished on the basis of the floating average yields (5 periods) and the
local standard deviations (5 periods) of the two nearest datapoints in the neighbouring tracks. Upper
and lower threshold values are calculated by adding a tolerance to the floating average yield. The
tolerance is a twice of the local standard deviation, limited to 30 % of the floating average yield.
Upper and lower threshold values are finally compared to the yield measurement in the track in
order to decide whether the measurement is to be deleted. Figure 2 illustrates the process of yield
measurements within a track and the threshold values over time.
446
Precision Agriculture


---

The H-Method has been tested with different datasets. The first dataset has been randomly chosen
from yield data collected during the preagro project. The field Bandstauden (7.34 ha, Zeilitzheim,
Bavaria, Germany) was harvested on 13 August 2001 using a Claas Lexion 430 with a Claas ACT
yield monitoring system (www.claas.com) mounted.
Furthermore, data collected with two different yield mapping systems (Datavision Flowcontrol II,
AgLeader 565) on one MF combine during the harvest campaign 2002 in Gut Wittenfeld (Bavaria,
Germany) were used in order to evaluate whether the yield filter helps to improve the comparability
of the yield maps generated from the data collected with the different systems. These results will
be presented in another paper in these Proceedings (Noack et al, 2003). Unfortunately, none of the
datasets were collected with a reference system logging the true grain flow or yield so that all
conclusions have to be drawn from descriptive statistics and the comparison of raw and filtered data.
Precision Agriculture
447
 
1.Preprocessing 
2. Track Recognition 
3. Filtering 
 
 
 
 
Figure 1. Steps in the process of yield data filtering.
0
1
2
3
4
5
6
7
8
9
10
1
7
13
19
25
31
37
43
49
55
61
67
73
79
85
91
97
103
data points
yld in t/ha
YLDT
LB
UB
Figure 2.Yield measurements along a track (YLDT) with lower and upper threshold (LB, UB
respectively) calculated from neighbouring tracks.


---

Results
Yield data from the field Bandstauden was filtered with the H-Method. 23 % (678) of the yield
measurements of the raw data file (2909) were deleted. Filtering raised the mean yield from 8.65
t/ha to 9.23 t/ha and diminished the standard deviation from 2.64 to 0.98.
Yield maps were generated from filtered and unfiltered data using the Inverse Distance method
(cellsize: 5m, search radius: 10m, power: 1). The standard deviations of all yield measurements
within the search radius were calculated in addition to estimating the yield itself. The yield map
generated from raw data consisted of 3170 grids (mean grid value 8.70 t/ha, standard deviation
1.61). Due to filtering, the yield map derived from filtered data contained less grid cells (3064;
mean grid value 9.16 t/ha, standard deviation 0.76). The mean standard deviation per grid cell was
more than twice for the raw yield map (1.46) in comparison to the filtered yield map (0.63).
Comparing grid values calculated from raw and filtered data revealed that 80 % of the grid values
differed less than 1 t/ha. Apart from that, most of the differences were in the range of 1 to 3 t/ha
with the majority of the grid values calculated from raw data being lower than those calculated from
filtered data.
Figure 3 shows maps of yield and its standard deviation within the search radius generated from
both raw and filtered data. The standard deviation map derived from raw data indicates several
spots within the field with standard deviations of 2 t/ha and more. These spots are almost
completely removed by filtering and, apart from some grid cells next to the field border, the filtered
yield map looks more sensible than the raw yield map.
448
Precision Agriculture
 
 
Raw Data 
Filtered Data 
Yield map (t/ha) 
Standard Deviation 
Figure 3.Yield maps (grid cell size:5m,Search Radius:10 m,Power:1) of field Bandstauden (2001)
and standard deviations of yield measurements used for the calculation of grid cell values


---

Discussion
The H-Method having been designed to remove erroneous yield measurements from raw yield
datasets has deleted a substantial number of data points from the file under investigation. The
filtered map looks more sensible than the map generated from raw data.
However, the absence of reference systems in this trial makes it hard to prove whether the
datapoints deleted were in fact erroneous or not. The decrease in the standard deviation of yield is
an expected effect when filtering data of any kind and does not necessarily prove the removal of
errors.
On the other hand, yield standard deviations of more than 2 t/ha within a range of 10 m in the raw
standard deviation map strongly indicate that the filtered map is more authentic.
Conclusions
The decrease of yield standard deviation in small grid cells indicates that the H-Method helps to
remove errors from raw yield datasets. Yield maps generated from filtered data had low yielding
spots suspect to being caused by erroneous yield measurements removed.
It is however unclear whether correct yield measurements are deleted as well. Further investigations
with reference systems will have to be undertaken in order to be able to improve and evaluate the
algorithms.
Acknowledgements
The preagro project (www.preagro.de) was funded by BMBF (German Federal Ministry for
Education and Research) and managed by ZALF (Zentrum für Agrar- und Landnutzungsforschung,
Muencheberg, Germany; www.zalf.de).
References
Al-Mahasneh, M.A., Colvin, T.S. 2000. Verification of Yield Monitor Performance for On-the-go
Measurement of Yield with an In-board Electronic Scale. Transactions of the ASAE 43(4) 801-807.
Auernhammer, H., Muhr, K., Rottmeier, J., Wild, K. 1993. Yield measurements on combine harvesters. ASAE
Paper No. 931506. ASAE, St. Joseph, MI, USA.
Beck, A.D., Searcy, S.W., Roades, J.P. 2001. Yield data filtering techniques for improved map accuracy. Applied
Engineering in Agriculture 17(4) 423-431
Blackmore, S., Marshall, C. 1996. Yield Mapping; Errors and Algorithms. In : Robert, P.C., Rust, A.H., Larson,
W.E. (eds). Proceedings of the 3rd International Conference on Precision Agriculture, ASA/CSSA/SSSA.
Madison, WI, USA. 403-415.
Isensee,E., Krippahl, S. 2001. Online-Vergleich von Ertragsmesssystemen im Mähdrescher (Online
comparison of yield measurement systems). Landtechnik, KTBL (ed), 4, 274-275.
Noack, P.O., Muhr, T., Demmel, M. 2001. Long term studies on determination and elimination of errors
occurring during the process of georeferenced yield data collection on combine harvesters. In: Proceedings
of the 3rd European Conference on Precision Agriculture. Grenier, G., Blackmore, S. (eds). agro
Montpellier, 2, 833-837.
Noack, P.O., Muhr, T., Demmel, M. 2003. Relative accuracy of different yield mapping systems installed on
a single combine harvester. In: Proceedings of the 4th European Conference on Precision Agriculture, ed.
J V Stafford, Wageningen Academic Publishers, The Netherlands.
PAMI. 1999. A Comparison of Three Popular Yield Monitors & GPS Receivers, PAMI Research Update 745,
Prairie Agricultural Machinery Institute , P.O. Box 1900, Humboldt, Saskatchewan, Canada SOK 2AO.
Precision Agriculture
449


---

Rands, M. 1995. The Development of an Expert Filter to improve the Quality of Yield Data. Unpublished
Masters thesis. Silsoe College, Department of Agricultural and Environmental Engineering, Cranfield
University, UK.
Taylor, R.K., Kastens, D.L., Kastens, T.L. 2000. Creating yield maps from yield monitor data using multi-
purpose grid mapping (MPGM). In: Proceedings of the 5th International Conference on Precision
Agriculture and Other Precision Resources Management. Robert, P.C., R.H. Rust, W.E. Larson (eds.).
ASA/CSSA/SSSA, Madison, Wisconsin, USA - CDROM.
Thylen, L., Algerbo, P.A., Giebel, A. 2000. An expert filter removing erroneous yield data. In: Proceedings
of the 5th International Conference on Precision Agriculture and Other Precision Resources Management.
Robert, P.C., R.H. Rust, W.E. Larson (eds.). ASA/CSSA/SSSA, Madison, Wisconsin, USA - CDROM.
450
Precision Agriculture
