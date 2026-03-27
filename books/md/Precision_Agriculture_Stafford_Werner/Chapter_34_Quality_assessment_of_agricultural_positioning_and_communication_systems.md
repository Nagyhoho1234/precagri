# Quality assessment of agricultural positioning and communication systems

*Source: Precision Agriculture (Stafford & Werner), pages 206-211*

Quality assessment of agricultural positioning and
communication systems
M. Ehrl1, W. Stempfhuber2, H. Auernhammer1 and M. Demmel1
1Technische Universitaet Muenchen, Department of Bio Resources and Land Use Technology, Crop
Production Engineering, Am Staudengarten 2, 85354 Freising-Weihenstephan, Germany
2Technische Universitaet Muenchen, Institute of Geodesy, GIS and Land Management, Chair of
Geodesy, Arcisstrasse 21, 80290 Muenchen, Germany
markus.ehrl@wzw.tum.de
Abstract
The successful use of precision farming technology for automated data acquisition, site specific
farming, fleet management and field robots makes it necessary to have a detailed knowledge of
the quality of all equipment utilised. To acquire knowledge on this quality is the aim of the
investigation. Key technologies such as the positioning system or the standardised bus
communication are the main subjects. The delays and errors of these systems and their variance
indicate limiting factors and therefore allow formulation of improved design rules for future
precision farming developments.
Keywords: electronic control unit, GPS, LBS, ISOBUS
Introduction
Precision farming is becoming a more and more accepted form of crop production, helping to
achieve a sustainable, environmentally friendly agriculture. The objectives of site specific farming
are increasing yields, together with decreasing environmental impacts. Furthermore, growing
interest in automated data acquisition and information processing is going to form another
milestone towards improved farm management and overall traceability in agricultural food
production. The benefit and effectiveness of using precision farming techniques is highly
dependent on the capabilities of the technology utilised. The investigations reported here
concentrate on an overall quality assessment of precision farming equipment.
Major components such as the positioning system or the standardised CAN-based communication
are subjects of these investigations. The magnitude of delays and errors within the complete system
have a major influence on the acceptance and adoption of precision farming systems. Beyond this,
knowing the strengths and weaknesses of actual systems will be the basis for developing
enhanced precision farming equipment in future.
System analysis
Precision farming equipment consists of various components and tools, which jointly comprise the
system. Each single component is imperfect and has therefore certain influences on the overall
system capability. The first requirement was to analyse and split up the universal system into logical
and workable parts. Three main sections with several independent components and
interconnections were identified (Figure 1).
A personal computer (PC) with precision farming software represents the first section (Figure 1, left).
Farm specific data, preceding yield maps and other important information are stored and accessible
in an appropriate database. The generation of location-based jobs is subject to several sources of errors
such as algorithm impreciseness, which obviously influences the quality of the real application.
Precision Agriculture
205


---

However, the vast amount of non-standard, manufacturer specific software makes a scientific
evaluation not reasonable today. Therefore, the software section is not considered within this project.
The tractor, representing the second section, is provided with essential precision farming
equipment (Figure 1, middle). Two key technologies deployed are the Global Positioning System
(GPS) and the communication bus based on Controller Area Network (CAN). On this bus, modern
tractors provide important sensor signals, such as speed, as broadcast messages, which conform
to the Agricultural Bus System standard DIN 9684 (LBS) or ISO 11783 (ISOBUS). The satellite
positioning system GPS, as well as the bus communication between the single components are
expected to have the most significant influence on precision farming quality at this system level.
The third logical unit comprises all parts related to the application (Figure 1, right). These are
usually the Electronic Control Unit (ECU) of the application implement (drill, planter, spreader,
sprayer) as well as interconnected sensors and actuators. Response times of various actuators and
control algorithms are considered to have primary influence on precision farming quality.
By means of system analysis, positioning and the communication amongst ECU’s were identified
as having major influence. Also, response times of actuators and their control algorithms are
essential quality parameters. This paper covers primarily the quality assessment of the positioning
system GPS, whereas actual work focuses on the assessment of the standardised communication
data bus (LBS, ISOBUS).
Positioning system quality
In the last decade, GPS has won the recognition of being the standard positioning system in
agriculture. For reasonable accuracy, the additional service DGPS is utilised. Considering
examinations about positioning quality, it is necessary to define the meaning of quality or quality
indicating factors in this context. In the past few years, several publications dealt with the use of
GPS and its capabilities in Precision Farming (Saunders et al., 1996). Here, the main influencing
quality factors have been emphasised as static accuracy, static stability, cold settling time, re-
establish settling time (satellite signal, differential signal), dynamic accuracy, dynamic stability and
dynamic repeatability. Today, technological advance, improved algorithms and the turning-off of
Selective Availability (SA - an intentional downgrade of signal preciseness) in May 2000 have
206
Precision Agriculture
Physical Communication Medium (CAN)
LBS Protocol (DIN 9684 / ISO 11783)
Tractor
Sensors
Online Sensors
(e.g. N-Sensor)
Positioning
Environment
ECU
Application
Sensors
Actuators
Command 
Transformation
Job Generation
- Yield Maps
- Expertise
- Know-How
- Tractor / Appl.
  Specific Data
- ...
Environment
PC / Palm / 
Software
Mobile Equipment 
Tractor
Mobile Equipment 
Application
Data
Recorder
Task
Controller
Terminal / 
User-Interface
 
Figure 1. System analysis and segmentation.


---

improved the capabilities of GPS enormously. Thus, some qualitative factors such as cold settling
time are no longer of that importance as they have been in the past. Another important factor, not
yet considered, is the latency of a receiver. Latency understands the time slice between receiving
satellites signals and starting to output the calculated position (e.g. on RS232). This certain time
slice can be converted into a distance error, depending on the speed of motion.
According to the requirements of Precision Farming and the growing interest in GPS based
guidance systems, the investigations were focused on the absolute positioning accuracy (static,
dynamic) as well as the latency of DGPS receivers. Taking relating publications into account (ION
STD, 1997), the method was to setup a highly accurate reference measurement system. For this
purpose, a position reference, a time reference and a real-time data recording and synchronisation
system were necessary and have been established and evaluated (Ehrl et al., 2002).
Geodetic measurement instrumentation differs considerably in measurement frequency, availability
and accuracy (Stempfhuber, W. 2001). Therefore, the position reference consisted of a Real Time
Kinematic DGPS (RTKDGPS) and a Terrestrial Positioning System (TPS). A specially equipped
GPS receiver delivered a Pulse Per Second (PPS) event, which served as precise time reference.
Both references fulfilled the required accuracy (position ± 3 cm, temporal resolution 1 ms).
The main work was the design of a PC based real-time (1 ms) data recording and synchronisation
system, which also served as interface for the various subsystems. The software was designed for
Windows NT/2000 Operating System (OS), where a programmable temporal resolution of 1 ms
is available.
The RTKDGPS receiver, the TPS system and the DGPS test receiver output their data via serial
port (RS232). The PPS event generated a square pulse, which can also be detected via RS232
interface. The final data recording and synchronisation system consisted of a PC based platform,
running Windows 2000 OS and using four serial ports.
Latency of receiver
A matter of particular interest was to evaluate the period that a certain receiver needs to calculate
and output position. This latency entails a position displacement, dependent of the speed of motion.
The latency of the tested receiver (Trimble AgGPS 132 with Omnistar DGPS correction service)
as well as the reference system (Leica SR530 in RTK configuration) in different configurations
and measurement modes are illustrated in Figure 2.
Precision Agriculture
207
 
Latency [ms] 
Visible Satellites [n]
4 
5 
6
7
8
9 
10
0 
20 
40 
60 
80 
100 
120 
140 
160 
180 
200 
Trimble AgGPS 132, GPS (PV-Filter off)
Trimble AgGPS 132, DGPS (PV-Filter off)
Trimble AgGPS 132, GPS (PV-Filter on)
Trimble AgGPS 132, DGPS (PV-Filter on)
Leica SR530, Firmware 2.03
Leica SR530, Firmware 3.0
Figure 2. Receiver latency depending on number of satellites.


---

The number of satellites used for position calculation has a major influence on the latency. For
increasing satellite number, the algorithm has to solve more and more unknowns, resulting in
extended computational periods (latency). Considering only latency, it is faster and therefore better
to calculate position with only a minimum of 4 satellites. On the other hand, the accuracy of the
position calculated with the maximum number of satellites in view increases because of additional
information and / or a better geometry of the satellites.
The activation of filter algorithms for smoothed position output always lead to a discrete offset.
Another general observation was that firmware updates generally resulted in increasing latency,
presumably because of more sophisticated algorithms.
In contrast to the mid-range and high-end receivers, a low cost Garmin Etrex (2 Hz) receiver did
not deliver any comparable results. The latency was in the range of 20 - 45 ms with no correlation
between latency and number of satellites. A possible explanation is the implementation of a
relatively simple position calculation algorithm, which does not account any more than 4
satellites, even if there are more in view.
An additional time slice originates in the transmission of the data string, which is not accounted
in Figure 2. Most receivers allow the output of one or more NMEA 0183 conform data strings,
containing various information. The time for the transmission of a complete data frame can be
calculated by the number of numeric characters and the transmission bitrate.
Position accuracy
Static and dynamic investigations of the TPS and RTKDGPS reference measurement system
yielded an absolute accuracy of better than ± 3 cm. Prerequisite for this precision is the
calibration of both systems for dynamic measurements (Stempfhuber et al., 2001). The potential
of the measurement system is absolute sufficient for all intended investigations.
The absolute position variance of the receiver tested (Trimble AgGPS 132 with Omnistar DGPS
correction) was in the range of ± 3.5 m, whereas 4.7 % of 13500 recorded points were within a two-
dimensional (horizontal plane) offset of 0- 0.5 m (Figure 3, bottom). 47.1 % were within 0.5 - 1.0
m and 42.3 % within 1.0 - 1.5 m. This results in 51.8 % of better than 1.0 m accuracy, 94.1 % better
than 1.5 m and 99.5 % better than 2.0 m. The offset between measured and real position changes
within the mentioned range due to changing satellite constellation, shadowing effects or
atmospheric conditions. Also receiver adjustments like minimal satellite elevation, minimal
azimuth or filter algorithms have great influence on positioning performance.
Looking at Figure 3 (centre), the number of satellites in view varied between 4 and 8 satellites, but
without any correlation of the position offset to a rising number of satellites. Also, no correlation
was found for the horizontal dilution of precision (HDOP) value (Figure 3, top) to the position
offset or the number of satellites. This is against all expectations, because especially the Dilution
of Precision values (HDOP, PDOP, VDOP) are provided to allow a judgement of the position
quality. It is quite possible that the quality of the differential signal causes this discrepancy, which
needs to be verified by additional measurements.
The vector illustration in Figure 4 delivers additionally to the offset the direction of the error. Here,
only one turn over is exemplary shown, whereas the complete data set (13.500 points) allows a
further insight into the change of error direction.
It can be noticed, that the error vector can change its direction within the range of 300 data points
(5 minutes) to the total opposite direction. It seems that changes in error direction occur more or
less random, but potential reasons can be found e.g. in a changing number of satellites. These
influences are smoothed and filtered by the receiver and therefore hard to identify as source. When
considering the direction error from a guidance system point of view, only the fraction normal to
the ideal driving direction needs to be considered. Thus, an offset of several meters (but in driving
direction) will not influence the systems performance.
208
Precision Agriculture


---

Precision Agriculture
209
 
 
4
6
7
8
Satellites [n] 
9
5
Distribution [%] 
0 
0.5 
1 
1.5
2
2.5
3
3.5 
4 
0
1.0
1.5
2.0
3.0
Time [h]
Offset [m] 
2.5
0.5
4.7
42.3
5.4
0.4
0.1
47.1
0
2
3
4
HDOP [n] 
1
5
 
Figure 3.Dynamic measurements whilst ploughing (Freising/Germany,28.10.2002):HDOP of test
receiver (top),Number of satellites used for position calculation (centre),Offset and distribution
(X-Y plane) of tested system vs. reference (bottom).
 
0 
5 
10
15
20
25
0
2
4
6
8
10
12
14
Trimble AgGps 132 (Omnistar DGPS) vs. Leica SR 530 (RTKDGPS) 
East - West (normalised) [m]
North - South (normalised) [m] 
RTK (left) 
reference
RTK (right) 
reference
calculated 
reference position
measured 
position 
1.00 m 
1.00 m 
RTK 
(left) 
RTK 
(right) 
Test 
receiver 
Antenna position 
 
Figure 4. Offset vector of Trimble AgGps132 (DGPS) vs. 2x Leica SR 530 RTKDGPS whilst
turning.Top view of tractor and relating antenna positions (top-left).


---

Conclusions
The successful use of precision farming technology for automated data acquisition, site specific
farming, fleet management and field robots makes it necessary to have a detailed knowledge of
the accuracy of all equipment utilised. Two key technologies, GPS and LBS / ISOBUS
communication have been identified as playing a major role. Therefore, a system to investigate the
performance of GPS receivers has been developed. The measurement system is able to quantify
absolute position errors as well as calculation times and offsets. Several receivers have been
investigated and in further proceeding, new receiver hardware and firmware will be tested in the
same manner for generating comparable findings.
The quality assessment of data bus communication in agricultural bus systems (LBS, ISOBUS)
is the second main field of work. The LBS protocol is realised within the LBSlib, whereas current
work focuses on the development of ISOBUS conform code and a specific simulation and
evaluation software.
Expected results are a universal evaluation of important precision farming equipment, allowing
identification of limiting factors and formulation of general design rules for a new and higher
accurate generation of agricultural control systems.
Acknowledgement
This project is part of the FAM research project and sponsored by the German Bundesministerium
fuer Bildung und Forschung (BMBF).
References
Ehrl, M., Demmel, M., Auernhammer, H., Stempfhuber, W. V., Maurer, W. 2002. Spatio-Temporal Quality of
Precision Farming Applications. ASAE Paper No. 023084. ASAE, St Joseph, MI, USA.
Institute of Navigation Standards. 1997. ION STD 101, Recommended test Procedures for GPS Receivers.
Alexandria, VA:ION.
Saunders, S. P., Larscheid, G., Blackmoore, B. S. and Stafford, J. 1996. A method for direct comparison of
Differential Global Positioning Systems suitable for Precision Farming. In: Proceedings of the 3rd
International Conference on Precision Agriculture, eds. PC Robert, RH Rust and WE Larson. ASA, CSSA,
SSSA, Madison, WI, USA. p. 663.
Stempfhuber, W. and Maurer, W. 2001. Leistungsmerkmale von zielverfolgenden Tachymetern bei
dynamischen Applikationen. In: DVW-Schriftenreihe 42/2001, Qualitaetsmanagement in der
geodaetischen Messtechnik, 189-205. Wittwer Verlag. Stuttgart, Germany.
Stempfhuber, W. 2001. System Calibration in Precision Farming. In: Optical 3-D Measurement Techniques
V, 366-376. Gruen and Kahmen, eds. Vienna, Austria: FIG Commission 5 and 6, IAG Special Commission
4, ISPRS Commission 5.
210
Precision Agriculture
