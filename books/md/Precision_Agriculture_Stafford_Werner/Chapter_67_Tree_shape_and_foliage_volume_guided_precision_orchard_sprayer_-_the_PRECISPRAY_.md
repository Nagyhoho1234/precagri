# Tree shape and foliage volume guided precision orchard sprayer - the PRECISPRAY FP5 project

*Source: Precision Agriculture (Stafford & Werner), pages 412-417*

Tree shape and foliage volume guided precision orchard sprayer -
the PRECISPRAY FP5 project
M. Meron1, J. Van de Zande2, R. Van Zuydam2, B. Heijne3, M. Shragai4, J. Liberman4, A.
Hetzroni5, P.G. Andersen6 and E. Shimborsky7
1MIGAL Galilee Technology Center, PO Box 831 Kiryat Shmona 11016, Israel
2IMAG, 3PPO, Wageningen-UR, The Netherlands
4APAC - NATAV, Tel Aviv, Israel
5Agricultural Engineering Dep’t. ARO, Bet Dagan Israel
6HARDI International, Taarup, Denmark
7GISha Systems, Jerusalem, Israel
meron@migal.co.il
Abstract
The PRECISPRAY project was initiated as part of the precision horticulture concept, to reduce
pesticide use by tree shape and volume specific precise application of agrochemicals. The spraying
system consists of: 1.) A light and affordable digital aerial photography system, providing
stereoscopic digital image sequences of the orchard. 2.) Digital photogrammetry program to
provide tree position and volume (TPV) maps of the orchard and contour lines to be followed by
the sprayer outlets. 3.) Variable rate segmented vertical boom cross flow sprayer with sliding arms,
capable of keeping the outlets in constant distance from the tree contour line and changing airflow
and spray volume according to the foliage volume in front of each outlet. 4.) Sprayer guidance and
control system which receives the spray order, controls the sprayer arms and outlets using RTK-
GPS location and returns actual execution feedback. 5.) Orchard management GIS as the
operational core of the system, containing the infrastructure, the TPV maps, a pest management
decision support system (DSS) and a two-way interface to the sprayer, issuing spray orders and
receiving feedback reports.
Keywords: precision horticulture, tree specific orchard management, tree position and volume
map, plant protection.
Introduction
The unit of production in an orchard is the individual tree. Tree variability, such as size and
productivity, may be in extremes in the same row, so tree specific management may yield tangible
savings and profits. However, managing all the trees individually is an impossible task without the
aid of information management tools. Adaptation of geographic information systems and variable
rate techniques to orchard management (“Precision Horticulture”) may cope with the variability
within the orchard, and enable tree specific treatment (Roberson 2000). Parts of such an
information system, the tracing of fruit from the tree to the end consumer, including treatment
history up to the time of harvest, are now requirements under ISO 1400. Site-specific spraying of
crop protection materials is one of the first and most beneficial economic and ecological
applications.
In current practice, volumes and dosages are scheduled to ensure good coverage, thus applying
excess spray to smaller trees (Manktelow and Praat 1998). Matching the volume of spray to the
actual foliage of each tree can significantly increase efficiency, saving money for the farmer and
reducing the pollutant load on the environment (Koch and Weisser 2000). Mist blower sprayers with
vertically segmented booms and manual valves to adjust spray volumes to tree heights are already
Precision Agriculture
411


---

commercially available. Manual operation of such sprayers have been introduced commercially,
and even substantial savings have been demonstrated, but they are seldom used because of the risks
of human failure in operation(Stover 2002). It was suggested by Van de Zande et al. (2002) that
minimal chemical use can be achieved by optimization of uniform spray deposits in the foliage, if
the air and spray outlets follow the foliage outlines at a constant distance, and the air and spray
parameters are adjusted to the foliage volume in front of them. Considerable progress has been
made lately in the development of IR and acoustic object sensors for actuating orchard sprayers,
which vary the output according to presence or absence of foliage in front of them. However, the
success of echo measurement devices, such as RADAR, SONAR and LIDAR, e.g. Balsari and
Tamagone (1997), was limited to the detection of the upper boundary of the rows and gaps between
the trees, because of the fuzzy nature of the foliage. An alternative method of evaluating tree shapes
and volumes in the orchard for sprayer control is photogrammetric aerial survey(Gagnon 1993;
Meron et al. 2000). The resulting Surface Elevation Model (SEM) can map tree position and
shapes. Such maps incorporated into a GIS based orchard management system, can be the core of
many other applications in Precision Horticulture, such as field scouting, infestation mapping and
pest control management, and other management functions beyond plant protection. Since timely
and inexpensive acquisition of TPV maps is essential, an efficient automated technique to acquire
SEM was required (Wang 1998; Shimborsky and Meron 2001; Tarp-Johansen 2002).
Variable rate sprayer controls are now commonplace. To follow tree contour lines, a fast response
centimeter precision guidance system is needed. The core of such a system, using real time
kinematic (RTK) GPS has already been developed. (Dijksterhuis and Van Zuydam 1998; Van
Zuydam 1999)
The PRECISPRAY project was initiated to build a GPS guided spray machine, capable of moving
the outlets individually along the contour lines of TPV maps, and adjusting air and spray
parameters, accordingly. This paper details the concept and general design.
Materials and methods
The concept of a tree contour following foliage volume-matching sprayer is demonstrated in Figure
1. The laterally moving arms follow at a constant distance from the tree contour lines at their
elevation from the ground, while air blast and spray amounts are regulated to match the foliage
volume in front of the outlets. Tree cross section for adjustment of spray and air blast volumes is
calculated by multiplying the contour distance from the row center with the outlet section vertical
interval and the advance velocity along the row. Spray volume is adjusted on the go by differential
actuation of three nozzles and air volume by actuation of a chocking plate.
412
Precision Agriculture
Figure 1.Schematic presentation of a tree contour following,foliage volume self adjusting,vertical
segmented boom mist blower sprayer.


---

The system consists of five major components (Figure 2), developed by the cooperating partners
of the PRECISPRAY consortium.
1. A light and affordable digital aerial photography system. It provides high-resolution
stereoscopic digital image sequences of the orchard, developed by APAC-NATAV Israel (NTB).
It consists of a 2000x1500 pixels digital camera, vertically mounted over an opening in the floor
of a Cessna 170 class light aircraft. The onboard computer runs the GPS oriented flight path
program, directs the operator, triggers the camera and stores the image sequences. A sample
pair is shown in Figure 3.
2. Digital photogrammetry system. The program built by GISha Systems, Israel, provides tree
position and volume (TPV) maps of the orchard. Detailed description is given in companion
paper (Shimborsky 2003) and a former presentation at 3ECPA (Shimborsky and Meron 2001).
Briefly, after the basic image matching procedures, the program generates a digital surface
Precision Agriculture
413
Digital 
photogrammetry 
Aerial Survey 
Stereo pairs 
Orchard
Management
GIS
TPV map 
Infestation map 
Spray Order 
Guidance
Mechanics
Sprayer
Feedback 
Figure 2. Block diagram of the PRECISPRAY tree size and foliage volume adjusted spray system.
Figure 3. Stereo-pair aerial photoof a mixed plantation orchard. (Neot Mordehay, Israel 2002).


---

model of the foliage, flattens the topography, so the orchard floor is at zero elevation, and
creates tree contour lines, in corresponding intervals to the sprayer outlet heights (Figure 4).
3. Variable rate segmented vertical boom cross flow sprayer with sliding arms, capable of keeping
the outlets in constant distance from the tree contour line and changing airflow and spray
volume according to the foliage volume in front of each outlet (Figure 1.). HARDI
International, Denmark, are developing the basic sprayer hardware, in cooperation with IMAG
Wageningen. The variable rate air and spray outlets and the sliding arm mechanics are built by
IMAG on a conventional HARDI orchard sprayer.
4. The heart of the sprayer, developed by IMAG, Wageningen, is the guidance and control system
based on Van Zuydam (1999). A centimeter precision RTK-GPS locates the sprayer in the row,
calculates the distance to the tree contours, calculates the foliage volume from the distance to
the contours, and actuates the sliding mechanism, and the air and spray regulation. The input
into the system is the “Spraying Order”, a digital interface file downloaded from the Orchard
management GIS (OM-GIS). The system records the actual execution and stores it in a
feedback file to be uploaded into the OM-GIS.
5. The operational core of the system, is the OM-GIS, developed by MIGAL and the ARO, Israel,
detailed in a companion presentation (Hetzroni et al. 2003). It provides the user interface, and
it is the depository of the information. Briefly, the static part includes base maps, layers of the
farm infrastructure, and sporadic updates of TPV maps. The management part holds a pest
management decision support system (DSS) where infestation maps are generated from
scouting and trap data as a basis for spraying decisions. The “Spraying Order” is issued in
hardcopy to the operator and statutory agencies, and in digital form to the sprayer guidance
system. It receives and stores the feedback report from the sprayer.
The vital system interfaces: TPV->OM GIS, and OM GIS -> Guidance System (the “Spraying
Order”), are developed in cooperation between GISha, ARO, MIGAL and IMAG.
Other components of the project are:
•
Definition of the design parameters to achieve optimal spray deposition. At the initiation stage,
a cooperative effort of IMAG, the PPO, and Dr. H. Koch from the LPP, Mainz, Germany,
including specific field and laboratory tests, yielded the definitions. (Van de Zande et al. 2001;
Van de Zande et al. 2002).
•
An artificial tree row was constructed in the IMAG spray laboratory from plastic foliage
elements to adjust and train the contour following sliding arms and to evaluate resulting spray
deposit patterns.
•
Verification of TPV maps with ground truth measurements Tree shapes and volumes were
measured in selected row sections within the aerial survey area, using the light interception
method (Meron et al. 2000). They are compared with the same sections on the corresponding
TPV maps.
•
Evaluation of the spraying system performance by conventional spray deposit detection
methods..
414
Precision Agriculture
Figure 4.TPV map of two rows in an apple grove (Axes on metric scale).


---

Results
The system development is near accomplished: The lightweight digital aerial survey equipment is
now in its second generation, very near in performance to the 0.05 m required spatial resolution.
The resulting orchard contours were improved accordingly (Figure 5 and (Shimborsky 2003)),
however critical comparisons of the contours from the same row section by four independent
methods are still under way.
The work on the sliding tree contour following arms, and the guiding electronics is practically
finished. Figure 6 shows the development test bench and the artificial tree in the spray laboratory
at IMAG. The sprayer is now assembled and scheduled for field-testing in April 2004.
The interfaces are defined, and the first batch of spray order has already been downloaded into the
sprayer. However, the final procedures to integrate the TPV generation process and the sprayer
contour generation into the OM GIS are still to be finalized in the last year of the project.
Precision Agriculture
415
 
Figure 5. SEM contours superimposed on aerial photo. Neot Mordehay 2002.
 
Figure 6. Sprayer development test bench at IMAG, 2002.


---

Conclusion
The PRECISPRAY project has already showed that the technology to build a tree size and volume
following variable rate sprayer does exist, and the building of such a sprayer is feasible. A critical
mass in the technology capabilities was reached to allow prototype creation. Fine-tuning of the
sprayer performance in the field holds further challenges.
Acknowledgement
This study was funded as a part of the EU FP5 project “PRECISPRAY” (No.QLKS-CT_1999-
01630).
References
Balsari, P. and Tamagone, M. 1997. An automatic spray control for airblast sprayer: First results. In:
Proceedings of the 1st European Conference on Precision Agriculture, Ed. J V Stafford, BIOS Scientific
Publishers, Oxford, UK
Dijksterhuis, H. L. and Van Zuydam, R. P. 1998. Centimeter-precision guidance of moving implements in the
open field: a simulation based on GPS measurements. Computers and Electronics in Agriculture 20 185-197.
Gagnon, P. A. 1993. Evaluation of a soft-copy photogrammetry system for tree-plot measurements. Canadian
Journal of Forest Research 23 1781-1785.
Hetzroni, A., Meron, M. and Fatiev, V. 2003. Pest management module for tree-specific orchard management
GIS as part of the PRECISPRAY project. In: Proceedings of the 4th European Conference on Precision
Agriculture, ed. J V Stafford, Wageningen Academic Publishers, The Netherlands.
Koch, H. and Weisser, P. 2000. Sensor Equipped Orchard Spraying-Efficiency, Savings and Drift Reduction.
Aspects of Applied Biology 57 357-362.
Manktelow, D. W. L. and Praat, J. P. 1998. The tree-row-volume spraying system and its potential use in New
Zealand. In: Proceedings of 50th New Zealand Plant Protection Society Conference, New Zealand 119-124.
Meron, M., Cohen, S. and Melman, G. 2000. Tree shape and volume measurement by light interception and
aerial photogrammetry. Transactions of ASAE 43(2) 475-481.
Roberson, G. T. 2000. Precision agriculture technology for horticultural crop production. Horticulture
Technology 10(3) 448-451.
Shimborsky, E. 2003. Digital tree shape mapping and its applications. In: Proceedings of the 4th European
Conference on Precision Agriculture, ed. J V Stafford, Wageningen Academic Publishers, The Netherlands.
Shimborsky, E. and Meron, M. 2001. Automatic acquisition of tree shapes and foliage volume maps of tree
orchards. In: eds. G. Grenier and S. Blackmore, Proceedings of the 3rd European Conference on Precision
Agriculture, Agro Montpellier, France 313-318,.
Stover, E. 2002 Sensor-Controlled Spray Systems for Florida Citrus Horticultural Sciences Dept, Florida
Cooperative Extension Service, IFAS, U. of Florida, Report No. HS-872
Tarp-Johansen, M. J. 2002. Automatic stem mapping in three dimensions by template matching from aerial
photographs. Scandinavian Journal of Forest Research 17(4) 359-368.
Van de Zande, J., Barendregt, A. Michielsen, J. M. G. P. and Stallinga, H. 2002. Effect of sprayer settings on
spray distribution and drift potential when spraying dwarf apple trees. ASAE Annual International
Meeting/ CIGR XVth World Congress. 2002, ASAE Paper no. 021036. ASAE, St Joseph, MI, USA.
Van de Zande, J., Porskamp, H.A.J. and Michielsen, J.M.G.P. 2001. Effect of the spray distribution set-up of a cross-
flow fan orchard sprayer on the spray deposition in a flat surface and in a tree. Parasitica 57(1-2-3) 87-97.
Van Zuydam, R. 1999. A driver’s steering aid for an agricultural implement, based on an electronic map and
Real Time Kinematic DGPS. Computers and Electronics in Agriculture 24 153-163.
Wang, Y. N. 1998. Principles and applications of structural image matching. ISPRS-J Photogrammetry and
Remote Sensing 53(3) 154-165.
416
Precision Agriculture
