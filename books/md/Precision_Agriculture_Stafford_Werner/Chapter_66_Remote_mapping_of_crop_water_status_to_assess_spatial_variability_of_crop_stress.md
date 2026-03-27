# Remote mapping of crop water status to assess spatial variability of crop stress

*Source: Precision Agriculture (Stafford & Werner), pages 406-411*

Remote mapping of crop water status to assess spatial variability
of crop stress
M. Meron1, J. Tsipris1 and D. Charitt2
1MIGAL Galilee Technology Center, PO Box 831 Kiryat Shmona 11016, Israel
2Agrosense LTD, PO Box 409, Kiryat Shmona 11013, Israel
meron@migal.co.il
Abstract
Spatial variability of crop water status and irrigation demand is usually very large. Where the
spreading system enables variable rate application of water, a crop water status map is necessary
as a blueprint to match irrigation to site-specific crop water demand. Aerial thermal remote sensing
can provide such maps in sufficient detail and with timely delivery. The classical Crop Water Stress
Index (CWSI) concept, as an interpreter of canopy temperatures, had difficulty separating relevant
crop temperatures from the background and normalization to environmental conditions. The new
approach presented here relies on better temperature separation by high-resolution thermal imagery
and use of artificial reference surfaces (ARS) for CWSI normalization. Digital crop water stress
maps were generated on cotton and vineyards around Griffith NSW, Australia, using georeferenced
thermal imagery and ground based artificial reference surfaces to normalize CWSI. The spatial
distribution of the stress levels from the maps corresponded well with ground based observations
by the farm operators and irrigation history. Numeric quantification of stress levels was provided
to support section wise decisions in spatially variable irrigation scheduling.
Keywords: CWSI, thermal imaging, irrigation scheduling, site specific irrigation
Introduction
Spatial variability of crop water status and irrigation demands may vary by a factor of two between
dry and wet extremes because of the combination of natural soil variability, man and machinery
induced crop variability and the water spreading system non-uniformity (Warrick and Gardner
1983). In conventional irrigation scheduling, all the variability is accounted for in the “efficiency
factor” tailored usually to the driest part of the field, resulting in large water losses (e.g
(Mantovani et al. 1995). Scheduling to the mean of the field will result in partial over and under
watering, with corresponding yield reduction in the dry areas and water logging in the wet areas.
Where the spreading system supports variable rate application of water, such as in center pivots
or drip irrigation, crop water status maps provide a blueprint for variable irrigation to match local
crop water demand. Thus, detailed mapping of the crop water status before irrigation, with
quantification of the stress levels and the corresponding crop area, are the basis for the operation
of such systems.
The Crop Water Stress Index (CWSI) (Jackson et al. 1981) paradigm, as was formulated and
applied originally, between “well watered Baseline” and “total stress” temperatures, normalized
against vapor pressure deficit, failed for two reasons: 1. poor separation of relevant crop canopy
temperatures from the general leaf population and from the soil background by hand held or high
altitude flown radiometers, mixing them together into one analysis element, 2. normalization of
CWSI is much more complicated under changing atmospheric conditions, then using vapor
pressure deficit (VPD) alone (Jackson et al. 1988). The new approach presented here relies on
better temperature separation and employment of artificial reference surfaces (ARS) for CWSI
calculation.
Precision Agriculture
405


---

Low altitude, high-resolution thermal scans were have been shown to be a direct means to
differentiate within crop canopy temperature populations and against background soil temperatures
(Meron 1987), enabling scans from nadir angles. Natural reference surfaces, such as well watered
crop sections, to serve as well watered references for CWSI normalization have been proposed by
Clawson et al. (1989); Wanjura and Upchurch (2000). Meron, Tsipris and Fuchs (unpublished
report to the Ministry of Science, Israel 1994) used dry and wet ARS with known reflectance and
aerodynamic attributes, and reformulated CWSI to theoretical minima and maxima as 0 and 1
values by reformulation of the energy balance equation. In a similar approach, greased and wetted
single leaf references were used by (Jones 1999). From a practical standpoint, the ARS method
seems the most suited for large-scale aerial application, as it provides flexible deployment and
reproducible surfaces.
After initial tests in Israel in 2000, the concept was tested at full field scale in the Griffith NSW
area in Australia in the 2001/2 season on cotton and vineyards, and some of the results are
presented here.
Materials and methods
FLIR SC3000 thermal scanner, integrated into the “SPECTRA-VIEW®” system (Airborne Data
Systems, Wabaso MN., USA), was airborne on a Cessna 172 aircraft. A scanning height of 100 m
provided frame footprints of 32x24 m with 0.1 m pixel resolution. The test fields were covered in
non-overlapping 32 m wide swaths with pictures taken at 40 m linear intervals. Several ARS were
deployed in the scanned fields, instrumented with local IR sensors and automatic meteorological
stations. Aerial and ground data were time and geo-referenced and compiled into a single database.
Relevant crop canopy temperatures (Tcanopy) were extracted as a single value from each frame by
pixel histogram separation. Tmax and Tmin were calculated from ground measured ARS and
meteorological data by a proprietary algorithm (US and PCT patents pending) according to the
basic CWSI formula:
CWSI = (Tcanopy - Tmin) / (Tmax - Tmin)
(1)
Where Tmax and Tmin are theoretical upper and lower canopy temperature limits under ambient
conditions, derived by reformulation of the surface energy balance equation, after Jackson et al.
(1981). In order to expedite processing, and to cover gaps between the frames, CWSI values were
calculated for the center point of each 32x24 m frame, and stress maps were generated by kriging
interpolation using the SURFER (Golden Software, Golden CO.) mapping program.
On each flight day, 1,000 hectares of flood and drip irrigated cotton were scanned near Hillston
NSW, or a 10 ha flood irrigated and a 100 ha drip-irrigated vineyard at Hanwood, near Griffith
NSW. Ground truth verification was by leaf water potential (LWP) measurements in the 10 ha
Hanwood vineyard, and by comparing irrigation scheduling information with the farm
management at the other locations.
Results and discussion
On the CWSI maps of the large commercial cotton field (Figure 1) it is possible to clearly
distinguish ongoing irrigation (upper part of A), recently irrigated sections with low CWSI (B, F,
G), and high CWSI stressed sections right before irrigation (D, E, A bottom half) of the flood-
irrigated parts.
We compared Section D stress maps with maps of leveling performed two years before, and the
stress levels corresponded well with the “shaved”, low water holding capacity parts which were
more stressed, and the filled parts, holding more water which were less stressed. In the lateral move
406
Precision Agriculture


---

irrigated section, the location of the machine was clearly seen, as well as the movement direction,
where the irrigated side (C1, C2) was slightly less stressed than cotton in front of the machine (C3,
C4). As irrigation was applied daily, in small amounts, at a fast forward-and-back travel mode along
a 3000 m path, the stress difference between irrigations was small indeed. The drip-irrigated parts
(H, I) were more stressed as expected from drip. The farm manager purposely under irrigated the
drip sections to hasten maturation. A few midday LWP measurements of 1.6 - 1.8 MPa taken in
this field corresponded to this CWSI range.
Two subsequent scans at the drip irrigated Hanwood vineyard are shown in Figure 2. While the
stress levels on most of the field decreased between irrigations, section F suffered severe stress and
section B was less irrigated. At sections A and B, stress levels were low in the first scan, despite
similar irrigation schedules to most of the vineyard. These sections were trained to narrow and tall
hedgerows, in contrast to the near full cover trellises in the rest of the vineyard. They, thus,
projected much less transpirating surfaces and so retained more water in the soil.
At the flood-irrigated vineyard in Hanwood (Figure 3.), the first scan was before irrigation, in
stressed conditions. The stress map shows the typical crop stress pattern for flood irrigation: The
“tail”, end of water run side, (to the right) is the most stressed, as irrigation is curtailed, since no
“tail water” is allowed into the drain, and mid-field is the least stressed, as soaking time is larger
Precision Agriculture
407
Lateral Move
A
B
C1
C2
C3
C4
D
E
F
G
0.0
0.2
0.4
0.6
0.8
1.0
CWSI
H
I
Drip sections
Meter
0
200 400 600 800 1000
Figure 1. CWSI map of cotton field at Hillston NSW, Jan. 2002 (A-I Section labels).


---

408
Precision Agriculture
  
0
200
400
600
800
1000
CWSI
0.0
0.2
0.4
0.6
0.8
1.0
14 Jan
24 Jan
A
B
C
D
E
F
G
H
I
J
K
L
A
B
C
D
E
F
G
H
I
J
K
L
Figure 2.Two subsequent CWSI scan maps of a drip-irrigated vineyard at Hanwood NSW.
 
Jan 14 after irrigation
Jan 10 before irrigation
LWP locations, scaled to magnitutde (MPa)
LWP locations, scaled to magnitutde (MPa)
0
100
200
0.0
0.2
0.4
0.6
0.8
1.0
CWSI
Figure 3. CWSI difference between two subsequent scans, Hanwood NSW 2002.


---

at the middle. Stress levels after irrigation are much lower, however the head-tail patterns remain
even the field is slope-leveled.
Midday leaf water potentials were measured on the flight days at 11 locations, in adjacent rows,
with differing irrigation history. High CWSI was generally associated with high LWP. More critical
evaluation became difficult because of problems locating the exact measurement points on the
aerials, so LWP values could be matched only to CWSI derived from the interpolated grids, not
from the original picture, thus distorting the relation, especially at the borders between pairs of
different irrigation history.
CWSI maps are useful for visualization of the crop water status spatial distribution. For irrigation
scheduling, quantified data are needed to support decisions for each irrigation unit. Using the
underlying digital database, two examples are shown: 1. Means and SD of CWSI per field sections
from the Hillston scan provide stress levels and corresponding spread statistics (Figure 4, top). That
allows scheduling to a target or boundary CWSI value. 2. Classification of stress levels from well
watered (WW) to severe stress (LS - MS - SS) and calculation of stress level distribution (Figure
4, bottom). Both methods indicate stress situation in sections A (non irrigated part) and E,
difference of stress levels ahead (C3, C4) and behind (C1, C2) the lateral move, and low stress in
B, F, and G sections.
Conclusion
Digital crop water stress maps were generated on cotton and vineyards around Griffith NSW,
Australia, using georeferenced thermal imagery and ground based artificial reference surfaces to
normalize CWSI. The spatial distribution of the stress levels from the maps corresponded well with
ground based observations of the farm operators and irrigation history. . Numeric quantification
Precision Agriculture
409
CWSI
0.0
0.2
0.4
0.6
0.8
A
B
C1
C2
C3
C4
D
E
F
G
Sections
WW
LS
MS
SS
0%
25%
50%
75%
100%
A
B
C1
C2
C3
C4
D
E
F
G
SS
HS
LS
WW
Figure 4. Quantified analysis of Hillston 18/1 scan: Distribution statistics and stress level
classification (top) and stress level classes distribution in sub-plots.


---

of provided stress levels may support sub-field unit wise decisions in spatially variable irrigation
scheduling.
Acknowledgements
The work was partly funded by a grant from the Chief Scientist Office of the Ministry of Trade
and Commerce, Israel. Results provided by courtesy of Agrosense LTD., Kiryat Shmona, Israel.
References
Clawson, K. L., R. D. Jackson and P. J. Pinter 1989. Evaluating plant water stress with canopy temperature
differences. Agronomy Journal 81 858-863.
Jackson, R. D., S. B. Idso, R. J. Reginato and P. J. Pinter 1981. Canopy temperature as a crop water stress
indicator. Water Resources Research 17 1133-1138.
Jackson, R. D., W. P. Kustas and B. J. Choudhury 1988. A reexamination of the crop water stress index.
Irrigation Science 9 309-317.
Jones, H. G. 1999. Use of thermography for quantitative studies of spatial and temporal variation of stomatal
conductance over leaf surfaces. Plant Cell Environment 22 1043-1055.
Mantovani, E. C., F. J. Villalobos, F. Orgaz and E. Fereres 1995. Modeling the effects of sprinkler irrigation
uniformity on crop yield. Agriculture Water Management 27 243-257.
Meron, M. 1987. Measurement of cotton leaf temperatures with imaging IR radiometer. International
conference on measurement of soil and plant water status. Utah State University, July 1987 Vol. I 111-113.
Wanjura, D. F. and D. R. Upchurch 2000. Canopy Temperature Characterizations of Corn and Cotton Water
Status. Transactions of American Society of Agricultural Engineers 43 867-875.
Warrick, A. W. and W. R. Gardner 1983. Crop yield as affected by spatial variations of soil and irrigation. Water
Resources Research 19 181-186.
410
Precision Agriculture
