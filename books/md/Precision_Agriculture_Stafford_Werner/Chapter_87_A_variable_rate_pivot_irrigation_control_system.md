# A variable rate pivot irrigation control system

*Source: Precision Agriculture (Stafford & Werner), pages 540-545*

A variable rate pivot irrigation control system
C. Perry1, S. Pocknee1 and O. Hansen2
1NESPAL, The University of Georgia, PO Box 748, Tifton GA 31793-0748 USA
2Farmscan, 6 Sarich Way, Bentley, Western Australia 6102
perrycd@tifton.uga.edu
Abstract
A Variable-Rate Irrigation (VRI) control system that enables a center pivot irrigation system (CP)
to supply water at rates relative to the needs of individual areas within fields was developed through
collaboration between the Farmscan group (Perth, Western Australia) and The University of
Georgia Precision Farming Team. The VRI system varies application rate by cycling sprinklers on
and off and by varying the CP travel speed. Desktop PC software is used to define application maps
which are loaded into the VRI controller. The VRI system uses GPS to determine pivot
position/angle of the CP mainline. Results from VRI system performance testing indicate good
correlation between actual and target application rates and also shows that sprinkler cycling on/off
does not alter the CP uniformity
Keywords: irrigation, variable rate, center pivot, uniformity, VRI
Introduction
Center pivot (CP) irrigation systems often apply a relatively uniform amount of water to an
inherently non-uniform environment. The non-uniform nature of a field may result from any
combination of factors such as irregularly shaped fields, overlapping CP systems, variable soil
types and topography, or multiple crops. The solution to sub-optimal application lies in matching
the field non-uniformity with an appropriate non-uniform CP application. The technology to do
this is known as variable-rate irrigation (VRI). Research projects dealing with spatially-variable
irrigation water application have been ongoing for a number of years (Sadler et al., 2000; Heerman
et al., 1999; Jordan et al., 1999; King and Kincaid, 1996; Evans and Harting, 1999). In each case,
the research team used a different method for accomplishing the variable water application.
However, most of these systems remain in the research phase.
The University of Georgia National Environmentally Sound Production Agriculture Laboratory
(NESPAL) Precision Agriculture Team, in cooperation with the Farmscan group (Perth, Western
Australia), has developed a prototype VRI system for differentially applying irrigation water to
match the precise needs of individual sub-field zones. The authors’original interest lay in varying
application rates from a precision crop production viewpoint. However, it became readily apparent
that a method for varying irrigation across a field could also lead to substantial water savings. The
NESPAL VRI system easily retrofits onto existing center pivot irrigation systems.
Materials and methods
The major components of the NESPAL VRI system are shown in Figure 1. The process for using
the VRI system is as follows:
1. Pivot information is entered into the desktop software;
2. Desired application rates are defined in the desktop software;
3. A control map is transferred from desktop PC to controller via data card;
4. The controller determines pivot angle via GPS;
Precision Agriculture
539


---

5. Based on the control map, the controller optimizes pivot speed and/or cycles sprinklers (and/or
end gun) to set application rate.
The Farmscan Irrigation ManagerTM software (Figure 2) provides for development of application
maps. The software allows multiple pivots to be defined and allows each pivot to have multiple
application maps defined. The software allows a pivot to be divided into wedges from 5 to 10
540
Precision Agriculture
Figure 1. Layout of variable rate control system.
Figure 2. Software for creating application maps.


---

degrees “wide” (either full or partial circle) with up to 48 control zones radially along the
wedge/pivot. The number and size of the control zones is determined by features/anomalies in the
field to be managed and by the installation of valve control hardware. Once a pivot and its irrigation
control zones have been defined, a pie-shaped grid is displayed (divided into sections
corresponding to the defined control zones). Using a legend of application rates (0 to 200%) the
user selects a rate from the legend with the mouse and then “paints” each control zone of the map
with an application rate. The resultant map (Figure 2) is then copied to a PCMCIA SRAM memory
card and uploaded to the master controller. At the present time, the water application map is a static
map created with the aid of the farmer’s knowledge of the field, aerial images of soil and/or crops,
soil maps, yield maps, etc. The user must account for the control map possibly having higher
resolution than can be practically accomplished with the actual sprinkler arrangement on the pivot.
The VRI control system was installed on a NESPAL research pivot during February, 2001. Fifteen
sprinkler banks or groups were configured to contain 2, 3, or 4 sprinklers so as to provide
approximately 15 m zones, each controlled by an addressable “node. The nodes were grouped and
placed in four weather-proof enclosures located on the wheeled support structures for the pivot. Flow
uniformity was maintained by installing 103 kPa pressure regulators at each sprinkler. The sprinkler
banks were configured in small segments to provide fine control resolution. The banks could be
combined if coarser control was desired. The relatively small banks also allowed for system testing
with multiple control zones and associated hardware (air lines, solenoids, nodes, etc.).
To verify the variable-rate functionality and that the pivot’s sprinkler uniformity was not adversely
impacted by the addition of VRI controls, a series of application tests, each repeated three times,
were performed on the NESPAL pivot. The first test involved operating the pivot with VRI engaged
but all sprinklers at 100% cycle time for 100% application rate. In effect, this test produced a
baseline uniformity of the pivot. The second test instructed the VRI control system to operate all
sprinklers at 50% cycle time to produce 50% application rate. The third test consisted of setting
various target application cycle times and rates along the pivot (see Table 1).
Catch cups (9.1 cm diameter plastic drinking cups) were attached to wooden dowel rods via a
plastic ring. The cup/rod assemblies were placed at 1.5 m intervals radially along the mainline,
Precision Agriculture
541
Table 1. Results of variable rate tests on NESPAL center pivot.
Section
Zones
Cups1
Target 
Target 
Mean 
% Diff.
St. Dev.
CV
Uniform2
rate
amount amount
1
1-2
10
0
0
n/a
n/a
n/a
n/a
n/a
2
3-4
10
100
61.2
n/a
n/a
n/a
n/a
n/a
3
5-6
10
20
12.2
10.3
-15.6
1.72
0.167
86-86
4
7-8
10
80
48.9
49.2
0.6
3.98
0.081
94-94
5
9-10
10
50
30.6
29.7
-2.9
2.48
0.083
95-95
6
11
4
0
0
2.6
n/a
n/a
n/a
n/a
7
12
4
100
61.2
57.3
-6.4
n/a
n/a
n/a
8
13
4
20
12.2
16.0
-31.1
n/a
n/a
n/a
9
14
3
80
48.9
48.8
-0.2
n/a
n/a
n/a
10
15
4
50
30.6
32.0
4.6
n/a
n/a
n/a
1Three cups at beginning of a zone and 3 cups at end of a zone (or zones) were not used in the
analysis.
2The first uniformity number is CU by Christansen method, second is by Heerman and Hein
(ASAE Standard S436.1).


---

beginning 9.1 m from the pivot’s center point (Figure 3). The cups rested on the rods approximately
45 cm above the soil surface. The catch cups were deep enough to prevent most water drops from
splashing out of the container. The pivot was operated at 11% speed timer setting, corresponding
to an end tower travel speed of approximately 0.57 m/min. During the three repetitions, the pivot
was operated twice in the “forward” direction and once on the “reverse” direction. During the
uniformity testing, speed control was not engaged as the pivot travel speed was kept constant. As
the system passed completely over catch cups, the collected water was measured in a graduated
cylinder. This test is similar but does not fully conform to the ASAE Standard S436.1 for testing
uniformity of center pivot irrigation systems.
Results and discussion
The results of the 100% and 50% application rate tests are shown in Figure 4. The 100% data
provided a “normal” or baseline application amount to which other application rates could be
compared. The amount of irrigation water collected in each cup was used to determine coefficients
of uniformity (CU) by the Christiansen Method and the Heermann and Hein Method (ASAE
Standard S436.1). For the 100% test, the Christiansen CU was 89% and the Heerman and Hein CU
was 87%. The 50% test produced a Christiansen CU of 89% and a Heerman and Hein CU of 88%.
These CU’s indicate a uniform application for both rates.
The mean application for the 100% test was 61.2 ml with standard deviation (SD) of 5.9 and a
coefficient of variation (CV) of 0.096. The 61.2 ml value became the baseline for further
comparisons. The mean application for the 50% test was 28.4 ml with SD of 4.2 and CV of 0.148.
This mean differed from the expected mean (30.6) by 7.1%. A single sample t-test was used to
compare the 50% data to the assumed expected/known rate of 30.6 (50% of 61.2), and indicated
a significant difference between the 50% mean and the known rate. This could be attributed to
application losses that often occur in center pivot irrigation systems and which have a greater effect
at lower irrigation rates.
The results of the variable rate testing are shown in Figure 5 and Table 1. The mean application
amount and percent differences were determined for each control section except sections 1 and 2.
All of section 1 and most of section 2 were located within the first span of the pivot. The uniformity
542
Precision Agriculture
Figure 3.Application testing with catch cups.


---

of application from sprinklers in this span is usually poor and unavoidable due to nozzle size
limitations. By design, irrigation sprinklers are sized and spaced to overlap adjacent sprinklers to
improve uniformity. To eliminate this overlap from skewing the statistics for a particular section,
three data points (cups) at the beginning of a section and three at the end of a section were excluded.
Precision Agriculture
543
Figure 4. Results of NESPAL pivot 100% and 50% testing.
Figure 5. Results of NESPAL variable rate testing.


---

As expected, errors were greater for sections with low target application amounts. Sections 3, 4 and
5 were large enough to allow calculation of CU values and were each quite uniform. The grey line
in Figure 5 depicting target application is slightly inclined due to the line joining the target value
for adjacent sprinklers.
Conclusions
The results of the application tests indicated that the NESPAL pivot application was uniform in
non-VRI mode. Similarly, when all sprinklers were set to 50%, the application was again uniform,
showing that the VRI system’s cycling of sprinklers on/off to vary application rate did not alter the
uniformity. Normal irrigation losses likely prevented the system from more closely matching the
target application (50% of normal). The third series of tests mimicked a variable-rate scenario and
the VRI system was able to achieve target application amounts fairly well, especially at higher rates.
However, these tests measured variations in application only along the pivot mainline. The authors
plan to conduct additional studies to evaluate circumferential variations in application.
Reducing agricultural water use normally results in decreased production and lower economic
returns. Using technologies like VRI, which supply the correct amount of water for crop needs,
there is the opportunity to both save water and increase yields. Additional work is required to verify
and document these savings as well as yield enhancements.
References
ASAE Standards. 1998. S436.1. Test procedure for determining the uniformity of water distribution of center
pivot and lateral move irrigation machines equipped with spray or sprinkler nozzles. ASAE, St. Joseph,
MI, USA.
Evans, G.W., and Harting, G.B. 1999. Precision irrigation with center pivot systems on potatoes. In:
Proceedings American Society Civil Engineers International Water Resources Engineering Conference.
August 8-11. Seattle, WA.
Heermann, D.F., Hoeting, J. and Duke, H.R.. 1999. Interdisciplinary irrigated precision farming research. In:
Proceedings 2nd European Conference on Precision Agriculture, Ed. J V Stafford. Sheffield Academic
Press, Sheffield, UK pp. 121-130.
Jordan, R.W., Duke, H.R., Heermann, D.F. and Buchleiter, G.W. 1999. Spatial variability of water application
and percolation under center pivot irrigation. In: Proceedings 2nd European Conference on Precision
Agriculture, Ed. J V Stafford. Sheffield Academic Press, Sheffield, UK. pp. 739-748.
King, B.A, and Kincaid, D.C.. 1996. Variable flow sprinkler for site-specific water and nutrient management.
ASAE Paper No. 962074. American Society of Agricultural Engineers, St. Joseph, MI, USA
King, B.A., McCann, I.R. Eberlein, C.V. and Stark, J.C. 1999. Computer control system for spatially varied
water and chemical application studies with continuous-move irrigation systems. Computers and
Electronics in Agriculture. 24 177-194.
Sadler, E.J., Evans, R.G. Buchleiter, G.W. King, B.A. and Camp, C.R. 2000. Design Considerations for Site
Specific Irrigation. In: Eds. Evans, R.G., B.L. Benham, and T.P. Trooien. Proceedings of the 4th Decenial
National Irrigation Symposium. American Society of Agricultural Engineers. St Joseph, MI, USA. pp.
304-315.
544
Precision Agriculture
