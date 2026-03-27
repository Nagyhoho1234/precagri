# Using aerial photography to detect weed patches for site-specific weed control - perspectives and limitations

*Source: Precision Agriculture (Stafford & Werner), pages 272-279*

Using aerial photography to detect weed patches for site-specific
weed control - perspectives and limitations
A. Häusler and H. Nordmeyer
Federal Biological Research Centre for Agriculture and Forestry, Institute for Weed Research,
Messeweg 11-12, D-38104 Braunschweig, Germany
a.haeusler@bba.de
Abstract
Highly aggregated weeds were detected by low altitude aerial photography (colour and colour
infrared slide film) before weed control in crops grown in wide rows. Also weeds taller than the
crops were differentiated in aerial photos about three weeks before harvest. Nonetheless, airborne
remote sensing might only be of restricted use for weed detection for site-specific weed control
due to the limited detection of weed densities close to economic threshold levels and the
dependence on weather conditions. Because of the restricted availability of sensor-based solutions
for the near-ground detection of weeds, there is still a demand for optical weed discrimination
methods with high area coverage such as aerial remote sensing techniques.
Keywords: remote sensing, aerial photography, weed detection, weed distribution.
Introduction
Methods of site-specific weed control are characterised by spatially selective measures adapted to
the actual distribution of weeds. The applicability of these methods strongly depends on the spatial
distribution of weed populations and the availability of efficient weed detection methods. The
aggregated, or at least uneven, distribution of weed species which is pertinent to weed control on
agricultural fields has been confirmed in many studies (e. g. Dunker, 2002) and is generally
accepted. Considerable savings of herbicides when the spatial heterogeneity of weed populations
is taken into account has also been shown in several investigations (e. g. Nordmeyer & Häusler,
2000). However, the restricted availability of efficient weed detection methods has turned out to
be one of the limitations for site-specific weed control.
The use of remote sensing techniques might facilitate the implementation of site-specific weed
control in precision agriculture. The main advantages of these discrimination methods are the high
area covered by single images or scenes and the rapid measurement of the light reflectance
characteristics of plant surfaces.
The aim of this study was to investigate the suitability of mapping techniques based on low altitude
aerial photography for monitoring weeds in agricultural crops. The results were used to evaluate
the possibility of integrating airborne remote sensing data in site-specific weed control.
Materials and methods
Four fields in conventional agricultural use located close to Braunschweig, Northern Germany,
were chosen (Table 1). In the four years of investigation, typical crops of this region were grown
except for field R1 (1996). Low altitude aerial photography was carried out at early growth stages
of weeds and crops and some weeks before harvest (Table 2). Aerial photos (colour and colour
infrared slide (CIR) film) were taken from 359 to 870 m above ground level using conventional
cameras (6 by 6 cm (Colour) and 24 by 36 mm format (CIR)) mounted vertically in the floor of a
single-engined fixed wing aircraft. The aircraft was equipped with a Global Positioning System
Precision Agriculture
271


---

(GPS) for location of the fields. The overflights took place on days with stable weather conditions
and low cloud cover and at times corresponding to a solar altitude angle not lower than 35°.
The reference data on spatial distribution of weed populations (patch position, weed species
composition, weed densities, growth stages) were recorded by means of visual mapping shortly
before or after the date of flight using a Differential GPS (DGPS receivers: Gero GPSDL2, Leica
GS 50). Weed densities were determined for patch centres and selected positions at patch margins
by using a square frame (area: 0.1 m2). Those weed patches were included in the ground truth data
which could be obviously detected in aerial images because of a high weed biomass. In addition
to the DGPS-based mapping of the shapes of weed patches, monitoring of selected weed
populations with grid spacings of 5 by 5 m was carried out.
After scanning, geocoding and simple rectification of aerial photos with the geographical
information system (GIS) ArcView 2.0c (ESRI, 1994), the sizes of ground pixels in digitised
photos were between 0.18 and 0.85 m (Table 2). In some cases, only portions of the field were
covered by single photos caused by low elevations in order to guarantee a high spatial resolution.
Single photos of one field were then combined in one mosaic of aerial photos using artificial and
natural ground reference points. In these mosaics and prepared single images, training areas with
known weed distribution were selected for supervised classification. Image classification was
272
Precision Agriculture
Table 1. Characteristics of agricultural fields.
Field ha
Longitude
Latitude
Year
Crop
Sowing date
Plant densitya
A3
16
10°37’28”E
52°11’54”N
1996
sugar beet
18/04/1996
9
R1
23
11°04’03”E
52°39’22”N
1995
winter wheat
11-12/11/1994
320
1996
common flax
14/05/1996
300
S1
8
10°37’50”E
52°13’20”N
1995
sugar beet
24/04/1995
9
1997
sugar beet
22/04/1997
9
MB
9
10°58’46”E
52°12’60”N
2002
winter wheat
20/10/2001
320
a = plants m-2
Table 2. Characteristics of aerial imagery.
Field Date
Film 
Altitude above
Scale of
Ground resolution of
type
ground level [m]
aerial photo 
1: ...
slide [m]
digitised photo [m]
A3
21/05/1996 Colour
519
5,928a
0.12a
0.31a
R1
23/07/1995 Colour
566
6,201a
0.12a
0.23a
31/05/1996 Colour
870
11,244a
0.22a
0.56a
31/05/1996 CIR
870
17,485a
0.55a
0.85a
S1
20/05/1995 Colour
512
5,617a
0.11a
0.21a
30/05/1997 Colour
359
4,639
0.09
0.18
25/09/1997 Colour
359
6,057
0.12
0.24
25/09/1997 CIR
664
12,341
0.39
0.59
MB
13/07/2002 Colour
789
9,868
0.18
0.21
a = average scale or ground resolution respectively


---

carried out with colour enhancement and selection tools of an image editing software. Due to
positioning errors caused by the limited accuracy of the DGPS and the rectification procedures,
the extracted weed patches were surrounded by individual buffer zones between 1.5 m and 10 m
depending on the calculated positioning errors. The component of the positioning error caused by
rectification was calculated by comparing the coordinates of ground reference points in mosaics,
not used for rectification, with its coordinates measured on-site by DGPS. The error component
due to DGPS positioning errors was derived from own investigations (Häusler, 2002). Finally, the
reference data were used to verify the extracted patches by simply overlaying both weed
distribution maps and identifying matching weed information with the GIS. For a detailed analysis,
treatment maps were created for selected fields based on positions of extracted weed patches and
reference data, respectively, which were then overlaid and finally analysed.
Results and discussion
The aggregated occurrence of mapped weed populations confirmed a strong potential for
spatially selective weed control (for a detailed analysis see Häusler, 2002). Furthermore, with low
altitude aerial photography, it was possible to detect patches of important weed species before weed
control in spring (May) until a maximum of four weeks after the sowing date of sugar beet (Table
3). In these early growth stages of the crop, the background information is dominated by the light
reflectance characteristics of the soil surface. In contrast to this, the detection of early growth stages
of weeds in winter cereals based on remotely sensed imagery did not succeed because of the rapid
development of the crop, the similar reflectance characteristics of weed and crop and insufficient
weed densities (results are not shown here). In this context, it must be stressed that only dominating
weed species with high abundance and/or advanced growth stages were successfully differentiated
in sugar beet.
For the detection of highly aggregated seedlings with up to 6 true leaves (BBCH 16) of the annual
grass weed Alopecurus myosuroides on the field A3 minimum densities of 200 plants m-2 were
necessary. The BBCH-scale is a uniform decimal code for growth stages of crops and weeds
(Meier, 2001). Due to higher plant cover at the stage of tillering (BBCH 21-29), the interpretation
of the aerial image of field S1 resulted in a lower minimum abundance of 80 plants m-2. The grass
weed Agropyron repens dominated large weed patches on fields A3 and R1 and was distinguishable
from the soil background. Because of the rapid establishment and different habit of this perennial
species, lower critical densities were determined than in the case of Alopecurus myosuroides (Table
3). The common flax of field R1 was not detectable in aerial images since it was sown only 17 days
before the flight.
Hanson et al. (1995) and Rew et al. (1999) investigated the detection of the annual grass weed
Avena spp. by means of airborne digital imagery in cereals sown a few weeks before the flight.
They reported on minimum densities of 20 plants m-2 for successful weed detection which differ
from our findings. One reason could be that only a small portion of the reference data of
Alopecurus myosuroides belongs to those low weed densities.
Also patches of the important perennial weed Cirsium arvense were extracted in aerial images of
field S1 taken in late May. The critical shoot density was 100 m-2 in 1995. Because of a later date
of flight and therefore advanced weed growth stages only about 50 Cirsium arvense shoots m-2
were determined in 1997 (Table 3).
The classification results for the mosaic of S1 (20 May 1995, Colour) and Cirsium arvense were
summarised in Table 4 to give an example for typical results of image classification. Basis of this
image classification was a comparison of treatment maps. The classes “treated” and “untreated”
comprise grid cells that were to be sprayed or not sprayed according to the treatment maps.
Treatment maps were created by overlaying weed distribution and grid cell maps and then marking
those cells black which cover or overlap extracted weed patches. Additionally, buffer zones of
Precision Agriculture
273


---

usually one cell were added before and after each spraying area (main direction of field travelling:
North-South). Finally, every grid cell (5 m x 11.70 m) of the treatment map (Figure 1 A) derived
from the extracted weed information of aerial photos (Figure 1 C) was compared with the
corresponding grid cell of the treatment map (Figure 1 B) based on the ground truth data on
Cirsium arvense (Figure 1 D). The treatment map mentioned last was used for site-specific weed
control of Cirsium arvense in sugar beet on 13 June 1995. The different percentages for each class
were calculated by summing up the area of corresponding grid cells.
274
Precision Agriculture
Table 3.Growth stages and minimum abundance of weeds dominating weed patches which were
detected in early crop growth stages (only colour slide film).
Field
Date of flight
Weed
Weed
Weed
Crop
species
BBCHa
abundancesb
BBCHa
A3
21/05/1996
Alopecurus myosuroides
12-16
≥200 plants
12-14
S1
30/05/1997
Alopecurus myosuroides
21-32
≥80 plants
12-14
A3
21/05/1996
Agropyron repens
13-16
≥160 shoots
12-14
R1
31/05/1996
Agropyron repens
13-32
≥40 shoots
12-19
S1
20/05/1995
Cirsium arvense
11-31
≥100 shoots
12-14
S1
30/05/1997
Cirsium arvense
11-32
≥50 shoots 
12-14
a = Uniform decimal code for growth stages of crops and weeds (Meier, 2001)
b = Counts m-2
Table 4. Classification results for the mosaic of S1 (20 May 1995, Colour) and Cirsium arvense.
The area for each class was calculated by adding the areas of the single treatment units (= grid
cell: 5 m x 11.70 m) that belong to the corresponding class according to the comparison of
treatment maps. (For further details see text and Figure 1.)
Areasa of different classes [m2]:
Classified data
treated
untreated
row total
Reference data
treated
16,938
21,175
38,113
untreated
10,177
32,556
42,733
column total
27,115
53,732
80,846
Rightly and wrongly classified portions of classes [%]:
Right
wrong
treated
44.4
55.6
untreated
76.2
23.8
Accuracy [%]:
Producer’s
User’s 
Overall
Accuracy
accuracy
map accuracy
treated
44.4
62.5
61.2
untreated
76.2
60.6
a = without treatment of field margin


---

Even though the percentage for the correctly classified portion of the class with untreated cells was
quite high (76.2%) the overall map accuracy amounted to only 61.2%. The correctly classified
portions of the reference data are especially interesting for the one who does the classification and
is therefore also named producer’s accuracy (Table 4). In contrast to this, it is important to know
for the user of these classification results which portion of the classified data is true. This so called
user’s accuracy differs little for both classes and amounted to only 60%.
Weed detection by aerial photography was also possible in the late growth stages of crops and
weeds (Table 5). The weed species Galium aparine, Cirsium arvense and Apera spica-venti which
were taller and/or of different colour than the crop were differentiated in aerial photos about three
weeks before harvest. But again high weed densities were necessary for successful weed detection
by airborne remote sensing which was confirmed by Tottman et al. (1988) and Lamb & Weedon
(1998).
Conclusions
It may be concluded that low altitude aerial photography can be used for assessing highly
aggregated infestations of certain weed species. But the results also indicate that, if information
on the weed distribution for the present weed control decision should be derived from aerial photos,
Precision Agriculture
275
A
B
C
D
Figure 1.Comparison of treatment maps for site-specific weed control of Cirsium arvense in sugar
beet derived from aerial photos (A, S1, 20 May 1995, Colour, black grid cell = cell to be treated)
and from ground truth data on Cirsium arvense distribution (B).The underlying weed distribution
data are shown separately in C (extracted weed information of digitised aerial photos) and D
(ground truth data on Cirsium arvense distribution).


---

low altitude aerial photography is only of restricted use due to the small time window at the
beginning of the vegetation period and the dependence on weather conditions. If economic
threshold levels for weed control are to be considered, it has to be taken into account that these
tolerable weed densities are often low which in all probability, following the results presented, are
difficult to detect by the remote sensing techniques used. Furthermore, when extrapolating the
results to other image acquisition and analysis procedures especially digital imagery, it has to be
taken into account that only aerial photography and one specific image treatment were used.
Because of the restricted availability of sensor-based solutions for the near-ground detection of
weeds there is still a demand for optical weed discrimination methods with high area coverage such
as aerial remote sensing techniques. They can possibly be used as part of a hybrid weed detection
concept with elements of the online and mapping approach for identification of field areas with
special weed problems in order to reduce the expenditure for weed mapping. The interest in remote
sensing could be enhanced if, in the near future, digital low-cost remote sensing systems are
introduced and are used for sensing other parameters such as soil or crop characterisation as well
as for sensing of weeds.
Acknowledgements
Funding by the German Federal Environmental Foundation (Deutsche Bundesstiftung Umwelt) is
gratefully acknowledged.
References
Dunker, M. 2002. Erfassung und Modellierung der kleinräumigen Unkrautverteilung auf Ackerflächen in
Abhängigkeit von der Bodenvariabilität (Assessment and modelling of weed distribution on arable fields
in connection with soil variability). Dissertation, Technical University of Braunschweig, 149 pp.
ESRI 1994. ArcView 2.0c. Environmental Systems Research Institute Inc., New York.
Hanson, L. D., Robert, P. C. and Bauer, M. 1995. Mapping wild oats infestations using digital imagery for site-
specific management. In: Proceedings of Site-Specific Management for Agricultural Systems, 2nd
International Conference, Ed. P. C. Robert, R. H. Rust and W. E. Larson, ASA, CSSA, SSSA, Madison,
WI, USA, pp. 495-503.
Häusler, A. 2002. Herbologische und verfahrenstechnische Grundlagen einer teilflächenspezifischen
Unkrautbekämpfung (Herbological and technical bases of site-specific weed control).
Gartenbautechnische Informationen, Heft 55. Dissertation, University of Hanover, 237 pp.
Lamb, D. W. and Weedon, M. 1998. Evaluating the accuracy of mapping weeds in fallow fields using airborne
digital imaging. Panicum effusum in oilseed rape stubble. Weed Research 38 443-451.
276
Precision Agriculture
Table 5. Growth stages and minimum abundance of weeds dominating weed patches that were
detected in late crop growth stages.
Field
Date of 
Film
Weed
Weed
Weed
Crop
flight
type
species
BBCHa
abundancesb
BBCHa
R1
23/07/1995
Colour
Galium aparine
79-83
≥100 plants
87-89
S1
25/09/1997
CIR
Cirsium arvense
89-90
≥40 shoots
42-44
MB
13/07/2002
Colour
Apera spica-venti
89-90
≥70 plants
83-85
a = Uniform decimal code for growth stages of crops and weeds (Meier, 2001)
b = Counts m-2


---

Meier, U. 2001 (Ed.). Growth stages of mono- and dicotyledonous plants - BBCH Monograph. Federal
Biological Research Centre for Agriculture and Forestry (http://www.bba.de/veroeff/bbch/bbcheng.pdf).
Nordmeyer, H. and Häusler, A. 2000. Erfahrungen zur teilflächenspezifischen Unkrautbekämpfung in einem
Praxisbetrieb (Experiences on site-specific weed control in agricultural practice). Zeitschrift für
Pflanzenkrankheiten und Pflanzenschutz, Sonderheft XVII 195-205.
Rew, L. J., Lamb, D. W., Weedon, M., Lucas, J. L., Medd, R. W. and Lemerle, D. 1999. Evaluating airborne
multispectral imagery for detecting wild oats in a seedling triticale crop. In: Precision Agriculture ‘99 Part
1, Proceedings of the 2nd European Conference on Precision Agriculture, Ed. J. V. Stafford, Sheffield
Academic Press, Sheffield, UK, pp. 265-274.
Tottman, D. R., Sparks,T. H. and Orson, J. H. 1988.A comparision of methods for assessing the control of
Galium aparine cleavers in winter wheat.Aspects of Applied Biology 18 27-36.
Precision Agriculture
277
