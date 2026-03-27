# A low cost platform for obtaining remote sensed imagery

*Source: Precision Agriculture (Stafford & Werner), pages 666-671*

A low cost platform for obtaining remote sensed imagery
T. Stombaugh1, A. Simpson1, J. Jacobs2 and T. Mueller3
1Biosystems and Agricultural Eng., 2Mechanical Eng., 3Agronomy, Univ. of Kentucky, 128
Barnhart Bldg., Lexington, KY 40546, USA
tss@uky.edu
Abstract
Remote Sensing (RS) is a tool that could help advance the application of spatial management
techniques in agriculture. Unfortunately, it is often difficult for managers to acquire images. This
project describes the development of a lightweight, low-cost platform for acquisition of RS images.
The platform was based on a remote controlled aircraft that could be easily transported, hand
launched, and retrieved in rugged terrain. The image acquisition equipment utilized small single
board video cameras as well as digital still cameras with near infrared optical filters.
Keywords: remote sensing, unmanned aerial vehicles, aerial images, RC airplanes
Introduction
Optimization of inputs, yield and quality of agricultural crops is becoming of greater importance
to all farmers. Agrios (1988) estimated that losses due to insects, diseases, weeds, fertility, water
problems, and other factors account for as much as 20 billion dollars annually in the United States
alone. To reduce these losses, farmers are relying increasingly on diagnostics and subsequent
recommendations from crop scouts or by diagnosing problems within the fields themselves. This
crop scouting is slow, laborious, expensive, and often inaccurate due to small sample size and the
limited training of personnel. Limited crop scouting efforts often result in unnecessary application
of resources over large areas, improper timing, misplaced applications, or unnecessary replications.
Remote sensing (RS) has shown promise as a tool to enhance crop scouting efforts. There are many
research studies that could be cited to illustrate potential applications of RS for agriculture. To give
a few examples, Thomasson et al. (2001) used RS images to determine soil properties; Wells et al.
(2001) used RS to determine soil moisture variation caused by compaction; Yang et al. (2001) were
able to monitor plant growth and health using RS images; GopalaPillai and Tian (1999) found
strong relationships between RS data and crop yield. These studies used combinations of visible
and near infrared (NIR) light for analysis.
Even though there is great potential for RS in agriculture, images have not been easy to obtain. The
primary sources for imagery have been satellite and aerial platforms. There are several different
satellite-based systems that will provide imagery. Most satellite images are good quality and
georeferenced so they can be loaded directly into geographic information system software.
Unfortunately, it is difficult to acquire detailed images at a desired time because satellite systems
have limited resolution, limited orbital periods, and they are adversely affected by cloud cover at
the time of image acquisition. Airplanes can be somewhat more flexible in scheduling than
satellites, and they can operate below higher-level clouds. Depending on the imaging equipment,
they can also have a very high resolution. However, professionally acquired aerial images are rather
expensive, and there is often a time delay between when the image was taken and when it is actually
made available to the producer.
Unmanned aerial vehicles (UAVs) have been proposed as an alternative to current RS methods
(Stephens et al., 2000). UAVs can be designed to carry payloads sufficient for specialized remote
sensing equipment. The ability of UAVs to fly at low altitudes increases image resolution and
quality and eliminates cloud interference problems experienced by satellites and aircraft.
Precision Agriculture
665


---

Additionally, UAVs do not require advanced scheduling, which means that images can be obtained
whenever a management opportunity exists. The use of digital imaging equipment in the UAV will
mean immediate availability of imagery.
UAVs have been used in a number of RS applications. Nyquist (1996) showed that UAVs can be
used to take high quality aerial photographs. Several researchers have developed completely
autonomous drones (UAVs) operated by on board computers (Ashley, 1996; Tirpak, 1997). The US
Department of Energy developed a UAV system to aid in the characterization and monitoring of
waste (Albers et al. 1996) and environmental sites (Nyquist, 1996). The U.S. military has been
making extensive use of UAVs for surveillance and reconnaissance (Tirpak, 1997). The major
limitation of these UAV systems is the high cost. Additionally, many of these systems are rather
large requiring significant runway space for takeoff and landing.
Objectives
The goal of this project was to demonstrate the use of inexpensive UAVs as tools for capturing high
resolution RS imagery for precision agriculture. This goal was achieved by completing two
interrelated tasks.
1. Design and test a UAV platform capable of carrying a RS imaging device.
2. Design and test a RS imaging system for a UAV platform.
To achieve the goal of a low cost RS system, sacrifices had to be made regarding image quality.
The ultimate RS system would provide a georeferenced high resolution image with little
geometric distortion and minimal optical anomalies; however, this would require payloads and
flight altitudes beyond the capabilities of low cost remotely controlled vehicles. Several cooperating
producers have made beneficial fiscal decisions after qualitative analysis of non-georeferenced
oblique aerial images. Therefore, system specifications were established to obtain imagery that
would allow qualitative spatial analysis of agricultural fields.
Several design and performance parameters were identified for the vehicle. The system had to be
easily transportable in common vehicles. Once delivered to the location, the air-borne system had
to be easily assembled, hand-launched, and operated in a variety of weather conditions. The
platform had to be simple enough to be operated by relatively unskilled operators and rugged
enough to withstand minor landing anomalies while protecting RS equipment. Upon retrieval, a
mechanism had to be in place that would allow immediate retrieval of images.
The images obtained with the system were to have resolutions of at least 0.5 to 1 m per pixel. The
field of view had to be sufficient so that images include field boundaries or other identifying marks
for orientation and image location. A field area of 20 ha (50 acres) was deemed sufficient for
typical local production systems. The entire system cost was to be less than $1500.
Results and discussion
UAV design
Two approaches to platform design were considered in this project. The first approach was to
design and build a unique UAV for this specific application. This approach, though it would
produce a near ideal UAV platform, proved to be very expensive and time consuming. Therefore,
investigators pursued a second approach, which was to modify an acceptable commercially
available remote controlled aircraft.
The UAV platform that was used in this project (Figure 1) was based on a Lanier Slo Comet kit
aircraft. The dihedral wing design coupled with two-surface (elevator and rudder) flight control
made this UAV very easy to fly. The fuselage, which was made from plywood reinforced ABS
666
Precision Agriculture


---

plastic, was large enough to carry imaging equipment. The plastic-covered Styrofoam wings were
reinforced with a plywood spar. The main wing span was increased from the original kit length of
190 cm to 250 cm to increase payload capacity, decrease minimum air speed, and stabilize the
platform. Carbon fiber tape was added to the bottom of the wings to prevent failure due to the
increased length.
The UAV was powered by a Jeti Phasor 30/3 brushless electric motor with a 12-cell, 2400ma hr
NiCd battery pack. Electric power was chosen over glow-fueled engines for several reasons. One
energy source could be used to power the UAV as well as the RS equipment thereby decreasing
overall platform weight. The motor could be shut off in flight to reduce vibration while collecting
images, then restarted reliably. Also, there was no image interference from exhaust smoke. The
disadvantage of electric power was limited flight duration.
RS equipment design
Several different imaging equipment options were explored to achieve the desired image quality.
One option was to utilize specialized multispectral cameras to obtain scientific RS images.
Unfortunately, these devices were relatively heavy and expensive. The goal to develop an
inexpensive platform as well as weight restrictions for the airborne platform precluded the use of
this equipment.
Another option for RS equipment was to use a small single board camera and a wireless video
transmitter to transmit live video images to a ground station. The video could be captured with a
video recorder, and still images could be extracted from the video recording. This extremely
lightweight system was tested on the UAV platform to obtain aerial visible images (Figure 2). There
were several drawbacks to this approach. First, the resolution of the single board camera was too
low to obtain the desired image quality. The highest resolution of a readily available single board
camera is 540 TV lines, which is less than the 1 Mega pixels needed to achieve the desired spatial
resolution and field of view. Second, the camera optics caused severe image distortion and intensity
graduation from the center to outside of image. Third, the motion of the UAV coupled with the
relatively slow shutter speed of the camera caused the image to be fuzzy. Finally, the wireless video
link was susceptible to electromagnetic interference causing further image quality degradation.
We believe that the best option for RS equipment is to use consumer digital still cameras. These
cameras can have ample resolutions to achieve desired image spatial resolution and field view, and
they have on-board data storage thereby eliminating data quality degradation caused by the wireless
Precision Agriculture
667
Figure 1. UAV platform developed at the university of Kentucky.


---

video link. A wireless video link can be utilized solely to help the ground crew position the UAV
and frame the photograph. Though digital cameras are heavier than board cameras, there are
relatively inexpensive, lightweight cameras commercially available. The cameras can be made even
lighter by removing unnecessary components such as the flash, case, and LCD screen and by
powering the camera from the UAV power thereby eliminating camera batteries.
A Nikon Coolpix 800 digital camera was installed in the UAV platform. The camera was triggered
with a servo using an unused channel on the RC radio. Images collected with this RS platform
(Figure 3) showed that the system was capable of obtaining clear, high resolution aerial image of
farm fields. The largest field of view that has been obtained with the UAV platform was about 4
668
Precision Agriculture
Figure 2. Image captured from VHS recording of board camera transmission.Area represented
is approximately 0.5 ha (1.3 acre).
 
Figure 3.Gray-scale rendering of visible light image collected with a digital camera from UAV.Area
represented is approximately 3 ha (7 acres).


---

ha (10 acres), which was less than the desired area of 20 ha (50 acres). The desired field of view
could be achieved by using a wide angle converter lens on the camera and by flying the plane
higher as operator skill increases.
Some digital still cameras can also be used to obtain NIR images. The CCD (charge-coupled
device) sensing elements used by most camera manufacturers are sensitive to NIR light. Some
higher-quality cameras utilize filters to prevent NIR wavelengths from entering the camera. Other
cameras rely on software compensation or increased sensitivity to red, green, and blue information
to eliminate NIR input. On these cameras, it is possible to obtain NIR images by placing an optical
filter that blocks visible light in front of the lens. This technique was demonstrated using a Nikon
Coolpix 800 digital camera carried in an aircraft (Figure 4).
System summary
The cost and airborne weight of each component of the UAV system is summarized in Table 1. The
system performance and cost met the specifications outlined earlier. The 2400 mA hr battery pack
Precision Agriculture
669
Table 1. UAV RS system component cost and airborne weight.
Component
Airborne weight
Airborne weight
Component cost
(g)
(lb)
(U.S. Dollars)
Plane (Kit)
1950
4.29
70
Motor and Propeller
267.4
0.59
140
Motor Controller
51.5
0.11
100
Battery
737.4
1.63
100
Radio and Servos
58
0.13
125
Camera
268.6
0.64
300
Wireless Video System
66.9
0.15
200
Total 
3400
7.5
1035
 
Figure 4. NIR image obtained with digital still camera and NIR optical filter. Field area is
approximately 36 ha (90 acres).


---

provided flight durations of approximately 10-20 minutes depending on flight pattern, weather
conditions, and operator skill. An on-board GPS receiver revealed that flight altitudes of 250 m
(820 ft) are possible with this platform operated by a relatively unskilled operator.
Image utilization
As mentioned earlier, the images obtained by this platform were not intended to rival the quality
of a georeferenced satellite or aerial image; however, there is tremendous management value in
these ungeoreferenced images. An aerial view of a field can reveal problems and patterns that
cannot be easily seen from the ground. As an example, the field image in Figure 4 revealed an area
of insufficient crop density in the lower-left corner of the field. This part of the field was not visible
from any access roads and the manager was not aware of this problem. This image was collected
in mid-season. Comparison of the NIR and visible images of the same field revealed that the plant
vigor was relatively uniform across the entire field indicating that the plant density was not a
current problem, but had actually been caused by some event earlier in the growing season.
Detailed scouting in this part of the field revealed that the problem was caused by an insect
infestation just after crop emergence, and that the insects were no longer present.
Conclusions
The UAV-based RS system developed in this project was used to successfully collect aerial visible
and NIR field images. The system easily met cost and operational constraints. The images collected
with the system met resolution constraints, but further refinement will be necessary to achieve the
desired field of view. Images from the system can be useful for identifying problems within a field
that may not be visible or noticeable from the ground.
References
Agrios, G. N. 1988. Plant Pathology, 3ed. Academinc Press, Inc., San Diego, CA. pp. 20-30.
Albers, B.J., J.E. Nyquist and C.B. Purdy. 1996. The department of Energy’s Use of Airborne Remotely Piloted
Vehicles for Environmental Management. 23rdAnnual AUVSI Symposium and Exhibition. Orlando, FL., USA
Ashley, S. 1996. Robotic spy planes peer over the horizon. Mechanical Engineering. 118(3) 85-89.
GopalaPillai, S. and L. Tian. 1999. In-field variability detection and spatial yield modeling for corn using
digital aerial imaging. Transactions of the ASAE 42(6) 1911-1920.
Nyquist, J.E. 1996. Applications of low cost radio-controlled airplanes to environmental restoration at Oak
Ridge National Laboratory. 23rd Annual AUVSI Symposium and Exhibition. Orlando, FL., USA
Stephens, G.L., R.G. Ellingson, J. Vitko Jr, W. Bolton, T.P. Tooman, F.P.J. Valero, P. Minnis, P. Pilewkie, G.S.
Phipps, S. Sekelsky, J.R. Carswell, S.D. Miller, A. Benedetti, R.B. McCoy, R.F. McCoy Jr, A. Lederbuhr
and R. Bambha. 2000. The Department of Energy’s Atmospheric Radiation Measurement (ARM)
Unmanned Aerospace Vehicle (UAV) Program. Bulletin of the American Meteorological Society 81(12)
2915-2937.
Thomasson, J.A., R. Sui, M.S. Cos, and A. Al-Rajehy. 2001. Soil reflectance sensing for determining soil
properties in precision agriculture. Transactions of the ASAE 44(6) 1445-1453.
Tirpak, J.A. 1997. The robotic air force. Air Force Magazine 80(9) 70-74.
Wells, L. G., T. S. Stombaugh, and S. A. Shearer. 2001. Application and assessment of precision deep tillage.
ASAE Paper No. 011032. ASAE, St. Joseph, MI, USA
Yang, C., J.M. Bradford and C.L. Wiegand. 2001. Airborne multispectral imagery for mapping variable growing
conditions and yields of cotton, grain sorghum, and corn. Transactions of the ASAE 44(6) 1983-1994.
670
Precision Agriculture
