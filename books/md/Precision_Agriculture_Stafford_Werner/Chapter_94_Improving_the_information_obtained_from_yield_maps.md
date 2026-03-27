# Improving the information obtained from yield maps

*Source: Precision Agriculture (Stafford & Werner), pages 586-591*

Improving the information obtained from yield maps
A. Ribeiro1, M.C. Garcia-Alegre1, L. Navarrete2 and C. Fernandez-Quintanilla3
1Industrial Automation Institute, CSIC. N-III Km. 22.8. La Poveda, 28500 Arganda del Rey Madrid,
Spain
2Institute of Agriculture and Food Research of Madrid (IMIA). Finca “El Encin”. 28800 Alcalá de
Henares (Madrid), Spain
3Center for Environmental Sciences, CSIC, Serrano 115, 28006 Madrid, Spain
angela@iai.csic.es
Abstract
The accurate interpretation of yield maps is a major issue for adequate field management decision-
making processes. However, the variability in yield may be caused by quite different factors. In this
context, georeferenced visual information on weed abundance may be useful in the interpretation
process, especially when yield reduction is due to weed presence. This paper presents an
exploratory study to analyse the viability and the convenience of image acquisition at harvest for
a later weed evaluation process by an expert. The system developed consists of two tools. The first
one deals with the georeferenced acquisition of short duration videos in the field. The second one
visualises the spatial distribution of the video files recorded in the initial phase, and allows its
visualisation in order to evaluate and score weed infestation.
Keywords: video mapping, weed control, yield map interpretation.
Introduction
One of the foundations of precision agriculture depends on the ability to continuously monitor yield
during the harvest operation. Precision agriculture will be beneficial only if the information
provided increases the certainty of a decision making process. Yield monitoring combined with the
ability to establish a geographic reference for these data allows the producer to construct yields
maps and track the field performance from year to year. Yield maps supply much information to
investigate the sources of variation in crop yield. There are many examples which show how this
variation is related to some site attributes. In fact, the value of a yield map comes from its
interpretation since a yield map only documents the spatial distribution of crop yield, and not the
factors which are generating yield variation. A major difficulty in the interpretation of yield maps
is their ambiguity in assigning yield variation to an extremely wide range of possible causes. When
yield maps are evaluated, sources of yield variability are usually grouped into two types,
depending on whether the variability is due to producer management practices or to naturally
occurring variables. Among the naturally occurring variables, weed infestation is one of the major
factors that causes yield reduction. Consequently, information on weed distribution in fields can
be very valuable in yield map interpretation.
To date, several monitoring concepts have been used for weed detection. The discrete weed
mapping concept is the most common method used, involving the detection and counting of weeds
within a quadrat using grid spacing ranging from 1.8 to 50 m (Christensen et al., 1999; Rew &
Cousens, 2001). Since the cost of grid sampling is inversely proportional to the grid spacing
squared, it is very easy for sampling costs to exceed the value in herbicide savings as sampling
intensity increases. Continuous area sampling relies may rely on a) remotely sensed imagery, b)
ground-level automatic vision, or c) human vision. Airborne techniques provide the ultimate in
automatic weed detection. Brown et al. (1994) used a multi-spectral still video camera from a low
flying (500-700 m) aircraft and a ground based vehicle (10 m above ground) to detect patches of
Precision Agriculture
585


---

various weed species in a maize field. Lamb et al. (1999) used airborne video system to map
patches of wild oat (Avena spp.) in a field of seedling triticale; however, at this early stage, the
presence of this weed was difficult to detect until it was at a relatively high density (>17 plants 
m-2). Optoelectronic sensors and digital image analysis systems have been used for automatic
ground discrimination of weed seedling population in cereal crops (Gerhards et al., 2002).
However, the operational complexity and the cost of these systems are likely to be high. In human
vision methods, maps are usually created by an observer assessing weed occurrence while crossing
the field in a predetermined swath width with a data logger connected to a DGPS system (Stafford
et al., 1995; Rew et al, 1996, 1997; Colliver et al 1996, Luschei et al., 2001; Van Wychen et al.,
2002). Discrimination between weeds and crops can be simplified by sampling the fields at
flowering, when weed growth penetrates the crop canopy and its flowering structures can be
distinguished from those of the crop. Rew et al. (1996) tested a semi-automated system that relied
on visual recognition of quackgrass (Elytrigia repens) spikes from a high-clearance vehicle
travelling the crop tramlines at harvest time. Other species such as wild oat (Avena fatua) and
blackgrass (Alopecurus myosuroides) were mapped using a similar procedure (Rew et al., 1997).
Although these systems generated excellent maps they required an additional field operation. A
more practical approach would be to map weeds during the harvest operation to reduce sampling
costs. The driver of a harvester can switch a logger on and off manually when the header passes
through a patch of weeds (Colliver et al., 1996). Barroso et. al. (2001) indicate that GPS
georreferencing of weed location from the combine, and evaluation of weed density by a visual
observation is a relatively cheap and reliable method for weed map generation. More recently, Van
Wychen et al. (2002) have compared the accuracy and cost effectiveness of various GPS-assisted
wild oat mapping in cereal crops. The accuracy of wild oat panicle maps from the combine at harvest
ranged from 65.8 to 90.0% among the six site-years tested. These values were higher than those
obtained with seedling maps. The study concludes that using this type of sampling method for site
specific herbicide application can be profitable over a herbicide application to the entire field.
Visual information could be easily integrated into the yield interpretation process, providing a
useful tool in this process. However, this method has some drawbacks. Humans, with their real time
visual inspection, tend to adapt their behaviour in scoring weed density according to their previous
observations, particularly when they are not experts in this task. In other words, if they have to score
weed density in a 0-3 scale, they may begin scoring as two a density that would be finally
categorised as three, specially if the field has low weed infestion and is very large. Another problem
in large fields is the visual stress, mainly if there are not pauses in the harvest operation.
Consequently, the automatic acquisition of visual information would be a useful process in
Precision Agriculture. Weed presence/abundance maps have three types of uses 1) they may
contribute to explain observed differences in crop yields; 2) based on these data it may be possible
to determine an Opportunity Index (Oc) to predict the potential for SSWM in each individual field
(Pringle et al., in press); and 3) based on these data it may be possible to construct “prescription”
maps that allow for the use of variable herbicide dose in areas of the field with different weed
pressure (Heisel et al., 1997; Luschei et al., 2001).
Based on previous considerations the present work aims to integrate digital video and DGPS
technologies to help in the analysis of yield maps from the weed presence perspective. The system
implemented works in two stages: first, to automatically acquire georeferenced short video files
(real time acquisition subsystem); second, in the office, to visualise the recorded images for weed
density evaluation purposes (off line visualisation subsystem).
Material and methods
The field subsystem runs in any conventional PC and integrates the operation of two devices: a
digital video camera and a GPS receiver with differential correction. All of them were installed in
586
Precision Agriculture


---

a conventional harvester. The Personal Computer was a Fujitsu Stylistic 2300SM pen tablet, a high-
performance pen based computer with a Windows 98 operating system. The microprocessor is a
233 MHz Pentium® MMXTM. The computer is specially designed to work outdoors and has a
colour Transflective (CTF) SVGA LCD display measuring 8.4”. The digital camera was a Sony
DCR-PC110/110E with 1,070,000 pixels CCD with a video resolution of up to 520 horizontal
lines. The Megapixel CCD also provides very good still image quality (1152 x 864 pixels). The
camera has a i.LINK (IEEE 1394) that allows high speed bi-directional digital exchange with other
devices equipped with i.LINK digital-to-digital connection. This connection allowed for the
transfer of large amounts of audio and video information at high-speed without any loss in quality.
Finally, the Global Positioning System (GPS) was a 3100LR12 from Omnistar. It is a 12-channel
GPS, with a L-Band differential receiver, both housed within a single unit. The DGPS receiver is
supplied with a combined GPS and Omnistar antenna for signal reception. Position accuracy is
typically less than 1 m. The connection to the computer is via a standard RS-232C serial port. In
contrast with the acquisition subsystem that requires the integration of the specialised equipment,
the visualisation subsystem runs in any conventional personal computer.
Description of the system and first experiments
The acquisition and visualisation subsystems were developed in Visual Basic. The main functional
characteristics will be explained through the description of its operation on the first experience.
The system was tested in July of 2002 in a winter barley field located in Alcalá de Henares
(Madrid) infested with sterile wild oats (Avena sterilis). The selected conditions were the worst,
due to both the weed species and crop canopy similarity and the lighting conditions as the
experiment was carried out at noon. We were interested in knowing the behaviour of the system
under very adverse conditions for determining the viability of a real aid system and for developing
a system with minimal restrictions. A scheme of the system functionality is displayed in figure 1
Field subsystem
The video camera and the PC were interconnected through an i.LINK device that has a transfer rate
up to 400 Mbits/sec, via a 5 m cable. A neutral filter was mounted on the Carl Zeiss camera
objective and the whole camera was wrapped with a special plastic to be protected from both dust
and impacts. A two degrees of freedom platform supported the video camera on the harvester. Two
locations on the harvester could be used to locate the pan/tilt platform. The first one, the edge of
Precision Agriculture
587
DGP
Video 
Camera 
PC
Georeference
d files .avi
Figure 1.The developed system functionality.


---

the cutting bar, took advantage of the fact that wild oat panicles usually grow above the crop
canopy. Therefore, wild oats can be detected by the colour contrast between them and the
background sky. Although this position forces the camera to be reoriented whenever the harvester
changes its direction, this difficulty could be overcome by incorporating a servo to the pan/tilt
platform controlled by the on-board PC.
However, this position was rejected considering the large amount of dust in this location and the
likely effect on the definition of recorded images. Finally, the digital video camera was located over
the cutting bar looking ahead, as shown in figure 1. In this position, it is not necessary to reorient
the camera at each change in the harvester direction and it is better protected from the dust. The
main disadvantage at this location was a lower contrast between wild oats and the crop in the
images. The georeferenced videos were gathered simultaneously to the harvest operation according
to a sampling plan. The application implemented allows the user to previously define the sampling
plan. Moreover, users can define plans with different sampling strategies, such as grid or random.
The data sent by the DGPS receiver in the field are processed by a program that detects each
sampling point and records a short video to the on-board PC together with its GPS location. The
duration of the video depends on the speed of the harvester, the size of each grid cell and the
percentage of cells that the user wants to record with the video. Assuming a harvester constant
speed, the duration of the video t can be expressed as a function of the length to be explored la and
the harvester speed v:
t = la/v
(1)
In the current application, the video files were acquired at field locations following a grid model
where the area of each cell was approximately 6 (the header width) by 12 m. As the harvester speed
was 5.5 Km/h and the video files last 3 seconds, each short video file was composed of 75 images
(25 frames per second) and each digital image corresponds to a field area of 6 by 4.5 m., under
the assumption of constant speed. In some of the recorded videos, a few frames were lost as the
computer had not enough processing speed to simultaneously read and process the information
coming from the DGPS and the video camera. In contrast, the DGPS signal is never lost. In
consequence, it is planned to use a higher processing speed for the on board portable PC. The new
Pen Computer (Fujitsu Stylistic 3400TM), which integrates a 400 MHz Intel Pentium® III
microprocessor will be on board the harvester in the next campaign.
Visualisation subsystem
The recorded videos can be visualised later on by an expert and/or a farmer to jointly estimate weed
abundance. At this stage, videos appear as small icons in a map and users can click on them for
visualisation purposes. Once the video has been selected, its image sequence can be continually
repeated until a decision on weed abundance or on any other parameter is obtained. The short
length of the videos allows for this repetitive operation. The expert can numerically rate weed
abundance assessing later the relationship between weed abundance and a lower yield, if a yield
map is available. This data management process greatly improves the design of an effective and
selective plan for weed control. Lastly, it is important to remark that the effort in the development
of the acquisition system has been mainly directed to the integration of all subsystems on the
harvester to record the video images in parallel to the harvesting operation with minimum
disturbance to the harvester operation.
588
Precision Agriculture


---

Further work
This first stage has shown the technical viability of the proposed system. The video resolution is
not a crucial problem, but future work will seek to increase the image quality with the aim of 1) a
better “off line” identification of all types of weeds and 2) the definition of an infestation index
through “off line” automatic image processing (García-Pérez et al. 2001). Other aspects that should
be explored in the future are: 1) using different types of filters to highlight structures in the image
and to find the maximum contrast between the foreground and the background and 2) testing of
different positioning of the camera on the harvester.
Conclusions
The development of open and friendly software tools to incorporate non-expensive and related
sources of information improves the accuracy of the decision-making processes. Yield maps are a
valuable source for the definition of strategies to efficiently implement management practices.
However, the interpretation of the yield maps is not easy due to the large number of factors that
can be involved in yield determination. The system here presented has been developed to explore
the utility and viability of automatically acquiring georeferenced visual information in the field at
harvest time. This information can be used later on both for the interpretation process of the yield
map and the generation of a weed map. The application does not require any control or
surveillance from the harvester operator and videos are automatically acquired by the processing
system on board (a laptop PC). The system replaces the human expert evaluation of weed
infestation, in real time from the harvester, thus reducing the human stress and fatigue associated
with this task. The proposed design is useful with any other crop/weed situation, as it is independent
on the weed being above the main crop canopy. The system has been demonstrated under adverse
conditions as with a high degree of similarity between weed and crop canopy and in extreme
illumination conditions.
Acknowledgement
The authors wish to thank Domingo Guinea and Eugenio Villanueva for their constant support in
both the design of visual systems and the installation of the camera pan/tilt platform, and the
Spanish Science and Technology Commission for funding this research through the research
Projects AGF1999-1125-C03-03 and AGL2002-04468-C03-01.
References
Barroso, J., Ruiz, D., Fernandez-Quintanilla C., Ribeiro A., and Diaz B. 2001. Comparison of various sampling
methodologies for site specific sterile wild oat (Avena Sterilis) management. In: Proceedings of the 3rd
European Conference on Precision Agriculture, G. Grenier and S. Blackmore (eds.), agro Montpellier,
France. pp. 575-580.
Christensen, S., Nordbo, E., Heisel, T. & Walter, A.M. 1999 Overview of developments in precision weed
management, issues of interest and future directions being considered in Europe. In “Precision weed
management in crops and pastures”, R.W. Medd and J.E. Pratley, eds. pp. 3-13. CRC for Weed
Management Systems, Adelaide.
Colliver, C.T., B.D. Maxwell, D.A. Tyler, D.W. Roberts and D.S. Long. 1996. Georeferencing wild oat
infestations in small grains: accuracy and efficiency of three weed survey techniques. In: Proceedings 3rd
International Conference on Precision Agriculture, P.C. Roberts, R.H. Rust and W.E. Larson (eds.), ASA-
CSSA-SSSA, Madison, WI, USA. pp. 453-463.
Precision Agriculture
589


---

García-Pérez, M.C. García-Alegre, J. Marchant, T. Hague. 2001 Dynamic threshold selection for image
segmentation based upon a performance criterion. In: Proceedings of the 3rd European Conference on
Precision Agriculture, G. Grenier and S. Blackmore (eds.), agro Montpellier, France, pp. 193-198.
Gerhards, R., Sokefeld, M. & Christensen, S. 2002 Automatic weed detection systems and decision-making
for patch spraying. 12th EWRS (European Weed Research Society) Symposium 2002, Wageningen, pp.
394-395.
Heisel, T., Christensen, S. Walter, A.M. 1997. Validation of weed patch spraying in spring barly-preliminary
trial. In: Proceedings of the 1st European Conference on Precision Agriculture, J.V. Stafford (ed.), BIOS
Scientific Publishers, Oxford, UK vol. 2, pp. 879-886.
Lamb, D.W., Weedon, M.M. & Rew, L.J. 1999 Evaluating the accuracy of mapping weeds in seedling crops
using airborne digital imaging: Avena spp. in seedling triticale. Weed Research 39 481-492.
Luschei E.C., Van Wychen L.R., Maxwell B.D., Bussan A.J., Buschena D. & Goodman D. 2001 Implementing
and conducting on-farm weed research with the use of GPS. Weed Science 49 536-542.
Pringle M.J., Mcbratney A.B., Whelan B. M.& Taylor J.A. A preliminary approach to assessing the
opportunity for site-specific crop management in a field, using yield monitor data. Agricultural Systems
(in press).
Rew L.J., Miller P.C.H. & Paice M.E.R.1997. The importance of patch mapping resolution for sprayer control.
Aspects of Applied Biology 48 49-55.
Rew L.J. & Cousens R.D. 2001. Spatial distribution of weeds in arable crops: Are current sampling and
analytical methods appropriate? Weed Research 41 1-18.
Rew, L.J. & Cousens, R.D. 1999 What do we know about the spatial distribution of arable weeds?. In “Precision
weed management in crops and pastures”. R.W. Medd and J.E. Pratley, eds. CRC for Weed Management
Systems, Adelaide, pp. 20-26.
Rew, L.J., Cussans, G.W., Mugglestone, M.A. & Miller, P.C.H. 1996 A technique for mapping the spatial
distribution of Elymus repens, with estimates of the potential reduction in herbicide usage from patch
spraying. Weed Research 36 283-292.
Stafford, J.V., Le Bars, J.M & Ambler, B. 1995 A hand held data logger with integral GPS for producing weed
maps by field walking. Computers and Electronics in Agriculture 9 235-248.
Van Wychen, L.R., Luschei, E.C., Bussan, A.J. & Maxwell, B.D.(2002). Accuracy and cost effectiveness of
GPS-Assisted wild oat mapping in spring cereal crops. Weed Science 50 120-129.
590
Precision Agriculture
