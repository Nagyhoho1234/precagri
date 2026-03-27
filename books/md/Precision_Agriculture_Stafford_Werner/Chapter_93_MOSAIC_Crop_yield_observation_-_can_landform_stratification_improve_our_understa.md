# MOSAIC: Crop yield observation - can landform stratification improve our understanding of crop yield variability?

*Source: Precision Agriculture (Stafford & Werner), pages 580-585*

MOSAIC: Crop yield observation - can landform stratification
improve our understanding of crop yield variability?
H.I. Reuter1, O. Wendroth1, K.C. Kersebaum2 and J. Schwarz3
1Centre for Agricultural Landscape and Land Use Research, Department of Soil Landscape
Research, Eberswalder Str. 84, 15374 Muencheberg, Germany
2Centre for Agricultural Landscape and Land Use Research, Department of Landscape System
Analysis, Eberswalder Str. 84, 15374 Muencheberg, Germany
3Institute of Agricultural Engineering, Department 4 Engineering for Crop Production, Max-Eyth-
Allee 100, 14469 Potsdam, Germany
hreuter@zalf.de
Abstract
Understanding the variation in crop yield within fields is important for spatially variable
management. Our aim was to classify specific landform units (LF), and to identify their impact on
biomass development. A Digital Elevation Model was used to classify up to 11 landform units.
Crop Grain Yield was measured by harvesting at 192 sampling points for the years 1999-2001 at
the field site “Bei Lotte” in Luettewitz / Saxony. The patterns of yield were related to specific
landforms. Landform analysis proved to be helpful in explaining variation in grain yield at the
field.
Keywords: digital elevation model, landform, grain yield, relief unit, yield variability.
Introduction
Crop yields can vary considerably within the same field. Many fields are still typically managed
as one single unit with a single management being applied across a field, although it consists of
soils of varying texture classes, landforms, and nutrient contents. In order to manage fields
according to the demand of plants, one has to understand the reasons underlying yield variability.
This information would allow the implementation of management decisions. Research in North
America and in Europe has shown that in many cases, only a small fraction of a particular field
exhibits a temporally stable crop yield pattern (Blackmore (2000), Stafford et al. (1996), Bakhsh
et al. (2000)). For the field in this investigation, only 20% of the area yielded consistently (five
equal size classes) for the three years under investigation. This is not surprising, as the final grain
yield is determined by four crop components, which are influenced by the environmental
conditions prevailing throughout the growing season. These are the number of plants/m2, the
number of yielding spikes per plant, the number of kernels per spike and the average kernel mass.
The assumption is made that these four yield components are specifically influenced within
different landforms (LF), and each LF unit will reflect a characteristic yield development, based
on certain soil and meteorological conditions, as well as management history. Therefore, our
objective was to investigate whether the observed grain yield patterns are related to specific LF and
whether LFs might be helpful to explain yield variability at the field scale.
To answer this and related questions, the joint MOSAIC project for Precision Agriculture was
founded as a research platform by Suedzucker AG, where the above mentioned research
institutions conduct long-term studies to enhance the understanding of (I) the spatial and temporal
variability of soil and plant parameters and their interactions using soil, plant and remote sensing
information (see also Wendroth et al., 2003) and (II) approaches for a site-specific management
are developed, implemented and validated (Kersebaum et al., 2003).
Precision Agriculture
579


---

Materials and methods
The field “Bei Lotte” of 19ha is nearby Luettewitz on a farm of the Suedzucker company,
southeastern Germany, in Saxony (51°7’ N, 13°14’ W). The soil is derived from loess and is
classified as a Luvisol.
A Digital Elevation Model (DEM) was obtained by air-borne laser scanning with a spatial
resolution of 1 m and a vertical accuracy of 0.15 cm. Elevation Data were resampled to a resolution
of 10 m x 10 m. The four relief parameters slope, profile curvature, planform curvature, and flow
accumulation area, were computed with the geographic information system (GIS) ArcInfo. The
published routines by Pennock and Corre (2001) were implemented as AML-scripts and used to
segment the landscape into eight LFs at a spatial resolution of 10 m. Additionally to the published
algorithm, planar areas were separated using a criterion of +/- 0.1 of profile curvature (Table 1).
In total, 11 LF’s were classified (Table 1).
The results are shown in the left part of Figure 1. Many local small occurrences of LFs are visible
due (I) to errors in the underlying raw data set, and (II) to the representation of local small
topographic features. These “misclassified” LFs, which were smaller than a given area threshold,
were smoothed out iteratively with a local filter.
Yield properties at “Bei Lotte” were measured for the years 1999-2001. Spring barley (Hordeum
vulgare, L.- Variety Scarlett) was planted on March 10, 1999 and harvested on August 10,1999 (651
mm precipitation in 1999); winter rye (Secale cereale, L.-Variety Avanti) was planted on
September 15, 1999 and harvested on August 04, 2000 (587 mm precipitation in the year 2000);
Avanti was planted again on September 19, 2000 and harvested on August 10, 2001 (662 mm
precipitation in 2001). Grain yield was obtained by hand harvesting 192 plots of 0.5-m2 size (2 x
0.25 m x 0.25 m). The harvested material was dried at air temperature, and analyzed for number
of spikes (NSpike), threshed with a Laboratory Thresher and cleaned from dust, straw particles and
weed seeds. Afterwards, dry mass of spikes in g/0.5 m2 (DM), the kernel mass in g, the number of
kernels (NKernel) and the thousand kernel mass in g/1000 kernels (TKM) were determined. The
number of kernel per spike (KSpike) was computed as Kspike = NKernel / NSpike.
580
Precision Agriculture
Table 1. Classification table for different landform elements (NA = Parameter not used in the
Classification for that LF).
Landform Elements
Slope Profile Curvature
Plan Curvature
Watershed area
Divergent Shoulder
DSH
>0
>0.1
>0.1
-
NA
Planar Shoulder
PSH
>0
>0.1
<0.1
>-0.1
NA
Convergent Shoulder
CSH
>0
>0.1
<-0.1
-
NA
Divergent BackSlope
DBS
>3.0
>-0.1
<0.1
>0.1
-
NA
Planar BackSlope
PBS
>3.0
>-0.1
<0.1
<0.1
>-0.1
NA
Convergent BackSlope CBS
>3.0
>-0.1
<0.1
<-0.1
-
NA
Divergent FootSlope
DFS
>0
<-0.1
>0.1
-
NA
Planar FootSlope
PFS
>0
<-0.1
<0.1
>-0.1
NA
Convergent FootSlope CFS
>0
<-0.1
<-0.1
-
NA
Low Catchment Level
LCL
<3.0
>-0.1
<0.1
NA
NA
<500m2
High Catchment Level HCL
<3.0
>-0.1
<0.1
NA
NA
>500m2


---

Results and discussion
Results of the DEM classification using the iterative filtering process are shown in Figure 1 right
for the four major LFs: Shoulder (SH), Backslope (BS), Footslope (FS) and LEVEL. The positions
of BS are in the southwest as well as in the northern part of the field, FS positions are mostly in
one strip in the northern part, which is partly surrounded by SH positions. The major LF is the
Level landform, which covers most of the field. The white dots represent the 192 sampling
locations, spaced at 27 m intervals. Generally, the field is fairly homogeneous with regard to soil
properties, with silt content of 80% (CV 3.7) in 0-30cm, 78.8% (CV 4.1) in 30-60 cm and 77.5%
(CV 5.6) in 60-90 cm (n=64). The mean mineralized Nitrogen (Nmin) content after harvest was 53
kg, 29 kg, and 34 kg for the top 0-30 cm soil layer in 1999, 2000 and 2001, respectively. Yield and
yield components were compared against elevation (see Li et al., 2001) and slope (see Yang et al.,
1998), but no relationships could be found.
Figure 2 shows the results of the yield and yield properties, with each of the six drawings showing
the result for the respective landform and the field mean for the given year.
The number of yielding spikes per m2 (NSpike) is the first yield component to develop in the
growing season (Figure 2 B). SH positions contain 60 NSpike in 1999 and 50 NSpike in 2000 more
than the field average. In contrast, NSpike were found to be highest at SH positions in 2001.
Additionally a slight increasing trend in NSpike can be found for the LF positions BS-FS-Level for
all three subsequent years (Figure 2 B). Differences in environmental conditions (e.g. precipitation)
might be the reason for the year-to-year variation in yield within each LF. Aufhammer (1973) state
that a reduction in NSpike could be attributed to (I) differences in growth response and (II) to soil
nutrients. However, plant nutrients are found to be sufficient across the field, at least residual
mineral nitrogen after harvest does not show any relation to the yield pattern. The observed
differences in growth response occur due to environmental conditions on different LFs, for example
various expositions to solar radiation or subsurface flow. Depressions like FSs might have been
waterlogged during the moist growing season of 2001 and so caused lack of oxygen in the root
zone. In contrast, plants grown on SH positions have suffered drought stress during the dry growing
season of 2000.
Precision Agriculture
581
DSH
PSH
CSH
DBS
PBS
CBS
DFS
PFS
CFS
LCL
HCL
Landforms (A)
Landforms (B)
BS
FS
LEVEL
SH
Contours
xz
Sample
xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz
xz xz xz xz
A)
xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz
xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz xz
xz xz xz xz
B)
N
0 100 200m
Figure 1. Classified Landforms for the field site “Bei Lotte” for a 10m x 10 m Laser Scan DEM.
The map (A) represents the raw classification results,whereas B shows only the major LFs after
the iterative filtering procedure.


---

The number of kernels (NKernel) is the second yield property that is developed over time. It showed
decreased values at SH positions in 1999 and 2000, whereas in 2001 the largest NKernel was
observed (Figure 2 D). Further on, Figure 2 E give a first impression of the grain yield
development based on the NKernel and NSpike. In 1999 and 2000 SH positions show the largest
number of kernels per spike (KSpike), additionally for FS the least is found in 2000. In contrast,
during the relatively wet year 2001 the largest KSpike was at the FS positions and the smallest at the
SH positions.
582
Precision Agriculture
S B F L A
6.4
6.5
6.6
6.7
6.8
6.9
Yield in t/ha
S B F L A
10.00
10.25
10.50
10.75
11.00
11.25
11.50
S B F L A
10.00
10.25
10.50
10.75
11.00
11.25
11.50
A
S B F L A
860
880
900
920
940
960
980
Number of Spikes per m2
S B F L A
580
600
620
640
660
680
S B F L A
520
540
560
580
600
B
S B F L A
0.70
0.72
0.74
0.76
0.78
0.80
Yield per Spike in g
S B F L A
1.65
1.70
1.75
1.80
1.85
S B F L A
1.80
1.85
1.90
1.95
2.00
C
 
S B F L A
16000
16500
17000
17500
Number of Kernels
S B F L A
20500
21000
21500
22000
22500
S B F L A
13000
13500
14000
14500
15000
15500
D
S B F L A
1999
17.5
18.0
18.5
19.0
19.5
Kernel per Spike
S B F L A
2000
33.5
34.0
34.5
35.0
35.5
36.0
36.5
37.0
37.5
S B F L A
2001
25.0
25.5
26.0
26.5
27.0
27.5
28.0
28.5
E
 
S B F L A
1999
39.6
39.8
40.0
40.2
40.4
40.6
40.8
41.0
41.2
41.4
TKM in g/1000 kernels
S B F L A
2000
39.8
40.0
40.2
40.4
40.6
40.8
S B F L A
2001
32.0
32.5
33.0
33.5
34.0
34.5
35.0
F
Figure 2.Yield in t/ha (A) and the yield properties Number of Spikes/m2 (B),Yield per Spike in g
(C), Number of Kernels per m2 (D), Number of Kernels per spike (E) and TKM (F) for the field
site “Bei Lotte” for the landforms Shoulder (S, n = 17), Backslope (B, n = 49), Footslope (F, n =
16), Level (L, n = 110) and the whole field (A, n = 192). Shadings represent areas as in Figure 1.


---

The third yield component - the TKM, provides a snapshot of the environmental conditions at the
time of the kernel filling phase (Figure 2 F). Spring Barley at SH positions in 1999 yielded
approximately 1g more TKM than on other LFs. In the year 2000 only small differences in TKM
were found across LFs, in contrast to the decrease of 1.5g at FSs compared to all other LFs in 2001.
A decrease in TKM is reported due to increasing NSpike by Darwinkel (1980), as well as due to a
prolonged time of dryness by Roth et al. (1988). Such results were found in 1999 with an increase
in TKM together with a decrease in NSpike at SH positions (see Figure 2 F +B). However, results
for SH positions in 2000 showed no increase, even if NSpike was decreased again. Additionally, TKM
was reduced at FS in the moist year 2001, indicating stress during the grain filling period (Entz
and Fowler, 1998). As soil moisture after harvest was evenly distributed across all LF (data not
shown), differences are probably due to the observed lodging.
Yield per Spike is another yield component (Figure 2 C). A more homogeneous distribution across
all LFs can be seen, indicating a high potential of plant compensation. Generally, SH positions in
1999 and 2000 show the largest values for that variables, whereas FS position in 2001 show less
yield per spike.
Finally, all yield components discussed so far are combined in the yield itself (Figure 2 A). In the
moist year 2001 SH positions exceeded all other LFs by 0.75 t/ha probably due to the most
favourable growing conditions. In contrast in the dry year 2000, SH positions suffered during the
growing season, yielding approximately 0.75 t/ha less than the field average. The year 1999 showed
an interesting phenomenon for the observed yield at the SH position. Although KSpike and NSpike
were least during the development of the spring barley, the plants compensate this deficiency with
an increase in TKM during the grain filling phase, so that any differences in grain yield were small
(see Figure 2 D, B, F). Hence a similar grain yield was reached as that on FS positions.
Generally, if weather conditions could be predicted (see Stone et al., 1996) a manager could choose
activities at certain LFs: (I) seeding a specific grain variety adapted to the expected weather
(Ciha,1982), (II) irrigating (Roth et al., 1980), (III) distributing nitrogen fertilizer spatially
accordingly to LFs to support or limit the yield development (Pennock et al., 2001), and (IV)
distributing grow retardants spatially accordingly to LFs to enhance or limit the yield development.
Conclusions
Single yield components reacted differently over three years and for different LFs. Plants
compensated to some extent differences in yield development using various yield components.
However, LFs proved helpful to explain yield variability. Especially important were the number of
NSpike as a determining yield factor sometimes limiting in this loess landscape. Further research
has to investigate how seeds, irrigation, fertilizer and grow retardants can be applied at landforms
to enhance or limit yield development.
Acknowledgements
The technical assistance of Norbert Wypler (ZALF Muencheberg) and Michael Heisig (ATB
Potsdam) is greatly appreciated. Support of this study by German Research Foundation (DFG,
Bonn), Suedzucker, Agrocom, and Amazonen-Werke is acknowledged. The AML relief analysis
codes can be obtained from the author or from http://arcscripts.esri.com/
References
Aufhammer, W. 1973. Untersuchungen zur Ertragsbildung und ihrer Beeinflussbarkeit durch physiologisch
wirksame Substanzen bei der Sommergerste.(Investigations for yield development and influence of
physiological substances on spring barley) University of Bonn.
Precision Agriculture
583


---

Bakhsh, A., Jaynes, D.B., Colvin, T.S., and Kanwar, R.S. 2000. Spatio-temporal analysis of yield variability
for a corn-soybean field in Iowa. Transactions of the American Society of Agriculture Engineers 43(1) 31-
38.
Blackmore, S. 2000. The interpretation of trends from multiple yield maps. Computers and Electronics in
Agriculture 26(1) 37-51.
Ciha, A.J. 1982. Slope position and grain yield of soft white winter wheat. Agronomy Journal 76 193-196.
Darwinkel, A. 1980. Ear development and formation of grain yield in winter wheat. Netherlands Journal of
Agricultural Science 28 156-163.
Entz, M.H. and Fowler, D.B. 1998. Critical stress periods affecting productivity of no-till winter wheat in
western Canada. Agronomy Journal 80 987-992.
Kersebaum, K.C., Lorenz, K., Reuter, H.I., Wendroth, O., Giebel, A., Schwarz, J. 2003. Site specific nitrogen
fertilisation recommendations based on simulation. In: Proceedings of the 4th European Conference on
Precision Agriculture, ed. J V Stafford, Wageningen Academic Publishers, The Netherlands.
Li, H., Lascano, R.J., Booker, J., Wilson, L.T., and Bronson, K.F. 2001. Cotton lint variability in a
heterogeneous soil at a landscape scale. Soil & Tillage Research 58 245-258.
Pennock, D., Walley, F., Solohub, M., Si, B., and Hnatowich, G. 2001. Topographically controlled yield
response of Canola to nitrogen fertilizer. Soil Science Society of America Journal 65(6) 1838-1845.
Pennock,D.J. and Corre,M.D. 2001. Development and application of landform segmentation procedures. Soil
& Tillage Research 58 151-162.
Roth, D., Bergmann, H., Paul, R., John, K., and Autorenkollektiv. 1988. Naturwissenschaftliche Grundlagen
und Lösungen für eine hohe Ertragswirksamkeit des natürlichen Wasserdargebotes und von Zusatzwasser
in der Pflanzenproduktion.(Natural science basis and solutions for a high yield effectiveness of natural
water resources and irrigation water for plant production.) 26/5. Berlin, Institut für Landwirtschaftliche
Information und Dokumentation Berlin.
Roth, D., Kachel, K., Teichardt, R., Schwarz, K., and Berger, W. 1980. Ergebnisse und empfehlungen zur
beregnung von schwarzerdestandorten. (Results and recommendations for irrigation on tschernozem
locations) Berlin, Akademie der Landwirtschaftswissenschaften der DDR. pp.33-45.
Stafford, J.V., Ambler, B., Lark, R.M., and Catt, J. 1996. Mapping and interpreting the yield variation in cereal
crops. Computers and Electronics in Agriculture 14(2/3) 101-119.
Stone, R.C., Hammer, G.L., and Marcussen, T. 1996. Prediction of global rainfall probabilities using phases
of the southern oscillation index. Nature 384 252-255.
Wendroth, O., Kersebaum, K.C., Reuter, H.I., Giebel, A., Wypler, N., Heisig, M., Schwarz, J., and Nielsen,D.R.
2003. MOSAIC: Crop yield prediction - compiling several years’soil and remote sensing information. In:
Proceedings of the 4th European Conference on Precision Agriculture, ed. J V Stafford, Wageningen
Academic Publishers, The Netherlands.
Yang, C., Peterson, C.L., Shropshire, G.J., and Otawa, T. 1998. Spatial variability of field topography and wheat
yield in the Palouse region of the Pacific Northwest. Transactions of the American Society of Agriculture
Engineers 41(1) 17-27.
584
Precision Agriculture
