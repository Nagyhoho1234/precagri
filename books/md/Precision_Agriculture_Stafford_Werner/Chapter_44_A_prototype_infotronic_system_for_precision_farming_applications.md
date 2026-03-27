# A prototype infotronic system for precision farming applications

*Source: Precision Agriculture (Stafford & Werner), pages 266-271*

A prototype infotronic system for precision farming applications
L.S. Guo and Q. Zhang
University of Illinois at Urbana-Champaign, Urbana, IL, 61801, USA
qzhang@sugar.age.uiuc.edu
Abstract
This paper introduces a conceptual infotronic system, integrating an on-machinery sensing unit
with an in-office data processing unit via a wireless data link. This system was demonstrated in
agricultural machinery navigation applications. The on-machinery unit acquires in-field data, the
in-office unit processes the data, and the wireless data link connects two units in real-time. Field
tests showed that the prototype infotronic system could manage information at a sampling rate of
50 Hz and a data communication rate of 2 Mbit/s. Infotronics technology provides a potential for
real-time information management to support various precision farming operations, such as sensor-
based nitrogen management.
Keywords: infotronics, data integration, field measurement, wireless data link, GPS, WLAN.
Introduction
Precision farming technology allows producers to adapt field operations to variations in crop and
soil conditions to realize an optimal production. For instance, it can apply fertilizers at different rates
based on need which can not only increase the yield, but more importantly can theoretically reduce
the amount of fertilizer input for reducing nitrate pollution and increasing profitability to farmers.
One of the major challenges in practising precision farming is how to effectively utilize production
information to support operational decision-making in the field. McBratney & Whelan (1995)
proposed a conceptual real-time information-decision-action system, which integrated data
acquisition, decision-making and implementation, for site-specific crop production management.
Skotnikov & Robert (1996) proposed an integrated system for site-specific crop management
(SSCM) by including a computer with external I/O boards, various field sensors, and a decision
support system. Demmel et al (2002) developed an automated data acquisition system with GPS and
an agricultural bus system for agricultural machinery uses. The determination of the machinery
position in the field is essential for practising precision farming (van Bergeijk et al, 1998).
The work reported in this paper is the development of a conceptual infotronic system and a sensor-
based real-time information management system for supporting agricultural machinery operating
in the field. The word “infotronics” is defined as the integration of information technology,
artificial intelligence, and machinery electronics. The infotronic system links agricultural
machinery in the field with a stationary service station via a wireless data link, which makes it
capable of collecting and processing production data to support in-field decision-making and real-
time implementation. This infotronic system will be applicable to many precision farming
operations, such as in-field navigation of agricultural machinery and sensor-based nitrogen
management. This paper represents the development of a prototype infotronic system to support
in-field navigation for a John Deere 4×2 Gator. This prototype infotronic system is capable of
monitoring Gator postures in the field, transmitting the data to an in-office computer to create
appropriate navigation signals, and delivering those signals back to the Gator for real-time
implementation via a wireless data link. By adding a crop health sensor to this system, it could
assess crop nitrogen stress along with the machinery position information to determine the optimal
nitrogen application rate for specific locations by incorporating real-time data with historic data
(Kim et al., 2000).
Precision Agriculture
265


---

System design and prototype development
Architectural Design of the Infotronic System
The prototype infotronic system for agricultural machinery navigation consists of three major
components: a vehicle posture sensing unit, a remote stationary data processing unit, and a wireless
data link. Figure 1 shows the architecture of the system.
The sensing unit consists of a PC computer with two data acquisition boards (National Instruments
PCI-6052E card and a National Instruments PCI-232/4 card), an integrated Fiber Optical
Gyroscope based inertial measurement unit with three accelerometers and three gyroscopes in three
orthogonal axes to measure both the acceleration and angular rate of the frame (FOG IMU,
developed in house), a real-time kinematic differential GPS (RTK-DGPS) receiver (Trimble
MS750 dual-frequency receiver), and a GMH Engineering DRS1000 radar speed sensor. The
sensing unit measures machinery posture parameters, including acceleration and attitude at 50 Hz
with respect to the body co-ordinate of the machinery, and a global position at 5 Hz in reference
to the geodetic co-ordinate.
The remote stationary data processing unit is an in-office computer with data fusion and data-to-
information conversion tools, including ArcView for GPS data processing and MATLAB
programs for data filtering and fusion. ArcView can transform the data from a geodetic co-ordinate
into a field co-ordinate and present the machinery position in the field co-ordinate. MATLAB
programs perform coordinate transformation from the machinery co-ordinate to the field co-
ordinate, data filtering, data fusion and path optimization.
266
Precision Agriculture
Figure 1.Architecture of infotronic system for supporting field-vehicle navigation.


---

The wireless data link is composed of a wireless local area network (WLAN) card (Nokia
C020/C021 WLAN card) on the mobile computer, a WLAN access point (Nokia A021 wireless
hub) at the service station, and Microsoft NetMeeting software. This data link transmits machinery
posture data from the sensing unit to the data processing unit and the navigation signals from the
data processing unit to the implementation unit at 2 Mbit/s. The effective wireless communication
radius is >300 m without an outdoor antenna and >30,000 m with a high-gain directional antenna
and a signal amplifier. The stationary service station was constructed and deployed at the
Agricultural Engineering Research Farm of the University of Illinois at Urbana-Champaign, USA.
Functions of WLAN data link
A WLAN data link was used to support data communications between on-machinery and in-office
systems. The main functions include real-time data sharing/virtual display and sensing-decision-
implementation networking. Data sharing and virtual display function would allow the in-office
system to remotely monitor the mobile system operation and allow the mobile system to check the
decision making process before implementation in the field.
The WLAN data link system is compliant with IEEE 802.11 (IEEE, 1999) which defines a wireless
data communication between remote stations based on Carrier-Sense Multiple Access (CSMA).
The 802.11 standard specifies a common medium access control (MAC) Layer, which builds up
interfacing with TCP/IP and provides a variety of functions that support the operation of WLAN.
Often viewed as the “brains” of the network, the 802.11 MAC Layer employs an 802.11 Physical
(PHY) Layer to perform the tasks of carrier sensing, transmission, and receiving of 802.11 frames.
The CSMA protocol allows for options of request to send (RTS), clear-to-send (CTS), data and
acknowledge (ACK) transmission frames for wireless data communication. The RTS frame
includes the destination and the length of message. The receiving station issues a CTS frame which
echoes the senders’ address and the NAV. After the data frame is received, an ACK frame is sent
back verifying a successful data transmission.
System functions and algorithms
The main function of the on-machinery sensing unit for navigation infotronic system is to acquire
machinery posture data. RTK-DGPS and IMU were respectively used to measure machinery
position and attitude data in real time. The raw data obtained from the GPS receivers were 
the latitude (λ), longitude (φ), and altitude (h) in the geodetic co-ordinate defined in WGS-84
(World Geodetic System 1984). The raw data obtained from the IMU were Euler angles
(roll, pitch, yaw), accelerations 
, and angular rate
in vehicle co-ordinate.
Before performing data fusion, it is necessary first to transfer the machinery position data from
geodetic co-ordinates to the earth center earth-fixed co-ordinates (ECEF). The data in the ECEF
co-ordinates were then transformed to the field co-ordinates, which is a north-east-down (NED)
co-ordinate defined as the tangent to a fixed point on the surface of the earth. Similarly, the data
obtained from the IMU in machinery co-ordinate should also be transformed to the field co-
ordinates.
After all the sensed data has been transformed into a common co-ordinate system, the data
processing unit needs to perform a data fusion to get accurate real-time machinery posture
information. As stated earlier, the IMU provides the machinery attitude information at a rate of 50
Hz while the GPS provides positions update at 5 Hz. To integrate data with different sampling
frequencies or, even worse, with part of the data missing or not available or with significant latency,
a Kalman filter based fusion algorithm (Guo et al, 2002) was used in this prototype infotronic
system for navigation applications.
T
z
y
x
b
]
,
,
[
ω
ω
ω
=
Ȧ
T
y
y
x
b
A
A
A
]
,
,
[
=
A
T]
,
,
[
ψ
θ
φ
=
ȥ
Precision Agriculture
267


---

The direct GPS-IMU fusion algorithm developed for this system was based on a position-velocity-
attitude (PVA) model to represent vehicle position, velocity and attitude information. The Kalman
filter uses a high updating rate of IMU sampling frequency to incorporate the low rate GPS signals
through propagating estimated positions between readings from the GPS receiver. A three-
dimensional continuous machinery state dynamic model was developed as the base model of the
Kalman filter:
(1)
where: Pn, Vn and 
are the position, velocity and attitude vectors in field co-ordinate; Ab and
ωb are acceleration and angular rate vectors in machinery co-ordinate; u is a unity white-noise
vector; G is a rectangular matrix whose elements may be time-varying; and E(
) is an Euler angle
differential equation matrix. The details of fusion algorithm development have been reported in a
separate article (Guo et al, 2002).
Test results
The prototype infotronic system was validated with agricultural machinery navigation in the
Agricultural Engineering Research Farm at the University of Illinois at Urbana-Champaign, USA.
The mobile unit could reliably send sensed data to the in-office system and receive the returning
navigation signals at 50 Hz sampling frequency with a message intensity up to 2 Mbit/s with a 3.2
km radius. Both the in-office unit and the on-vehicle unit could display the raw sensed data and
the processed data virtually in real-time as shown in Figure 2. This feature would provide managers
in the central office access to monitor the in-field operation of a remote agricultural machinery and
to solve problems in real-time. It will also allow the operators on the moving vehicle to review their
performance during the operation which would allow them to improve their operation.
Figure 3 presents the actual in-field navigation results supported by this infotronic navigation
system. Different navigation algorithms, RTK-DGPS, fusion of GPS and IMU, and human
navigation (actual path), were investigated in this validation test. When the GPS signal was
available (top, left and right sides of the path in Figure 3), both the RTK-DGPS navigation (cross)
ȥ
 
ȥ
 
268
Precision Agriculture
Gu
Ȧ
A
0
ȥ
E
0
0
0
C
0
0
0
I
ȥ
V
P
0
0
0
0
0
0
0
I
0
ȥ
V
P
+




















+




















=










b
b
n
b
n
n
n
n
)
(
2



       
(a) A shared display of the mobile system
(b) Shared display of the in-office system
Figure 2. Shared displays between mobile and in-office systems.


---

and the fusion path (dotted line) matched the human navigation (solid line) very well. When the
GPS signal was blocked (bottom side of the path), the performance of GPS based navigation was
degraded or not available. As the comparison shows, the fusion-based navigation could estimate
vehicle position based on IMU readings to provide a satisfactory navigation performance.
Conclusions
This paper introduces a conceptual infotronic system to support information management for
precision farming operations. A prototype of infotronic system was developed and tested in
agricultural machinery in-field navigation applications. Validation test results indicate that the
prototype infotronic system could achieve human-like performance in field navigation when the
availability of a GPS signal is guaranteed. With a temporary outage of the GPS signal, the multi-
sensor fusion based infotronic system could still provide acceptable in-field navigation
performance with the support of real-time position information estimation. This validation test also
verified that a sensing-implementation loop frequency of 50 Hz with a message intensity of 2
Mbit/s was sufficient to support a human-like automated navigation of an agricultural vehicle in
performing field operations. Apart from the navigation application, the infotronic system
technology can be used to support other precision farming operations, such as sensor-based
nitrogen management and variable-rate nitrogen side-dress operations.
Acknowledgements
This research was supported by USDA Hatch Funds (ILLU-10-0306) and Illinois Council on Food
and Agricultural Research (99SI-36-1A). All support is gratefully acknowledged.
Precision Agriculture
269
Figure 3. Comparison of fusion, RTK-DGPS and actual path.


---

References
Van Bergeijk, J., D. Goense, K.J. Keesman, L. Speelman. 1998. Digital filter to integrate global positioning
system and dead reckoning, Journal of Agricultural Engineering Research, 70(2) 135-143.
Demmel, M.R., M. Ehrl, M. Rothmund, A. Spangler, H. Auernhammer. 2002. Automated process data
acquisition with GPS and standardized communication - The basis for agricultural production traceability.
ASAE Paper: 02-3013, ASAE, St. Joseph, MI, USA.
Kim, Y., J.F. Reid, Q. Zhang, and A.C. Hansen. 2000. Infotronic decision-making for a field crop sensing
system in precision agriculture. In: Shibusawa, S., M. Monta, and H. Murase (eds.), Bio-Robotics II, IFAC,
Osaka, Japan, pp. 289-294.
Guo, L.S., Q. Zhang, S. Han. 2002. Position estimate of off-road vehicles using a low-cost GPS and IMU.
ASAE Paper: 02-1157, ASAE, St. Joseph, MI, USA.
IEEE. 1999. IEEE Standard for Information Technology - Part 11: Wireless LAN Medium Access Control and
Physical Layer Specifications. IEEE, New York, NY, USA.
McBratney, A.B., B.M. Whelan. 1995. Continuous models of soil variation for continuous soil husbandry. In:
Robert, P.C., R.H. Rust, W.E. Larson (eds.). Proc. Site-Specific Management for Agricultural Systems,
ASA/CSSA/SSSA, Madison, Wisconsin, USA, pp. 325-338.
Skotnikov, A., P. Robert. 1996. Site-specific crop management - a system approach. In: Robert, P.C., R.H. Rust,
W.E. Larson (eds.). Proc. 3rd International Conference on Precision Agriculture, ASA/CSSA/SSSA,
Madison, Wisconsin, USA, pp.1145-1152.
270
Precision Agriculture
