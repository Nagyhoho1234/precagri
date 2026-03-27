# Development of an in-field controller for an agricultural bus-system based on open source program library lbs-lib

*Source: Precision Agriculture (Stafford & Werner), pages 516-521*

Development of an in-field controller for an agricultural bus-
system based on open source program library lbs-lib
R. Ostermeier, H. Auernhammer and M. Demmel
Technische Universitaet Muenchen, Department of Bio Resources and Land Use Technology, Crop
Production Engineering, Am Staudengarten 2, 85354 Freising-Weihenstephan, Germany
ralph.ostermeier@wzw.tum.de
Abstract
Current Agricultural BUS (Binary Units System)-systems (ISO 11783, DIN 9684) use primarily
the “mapping approach” for process control in mobile application systems for site specific plant
production. The “sensor approach” which is gaining in importance, is almost only implemented
on proprietary systems. There is currently no definition for the comprehensive “Real-time approach
with map overlay”. The new definition of an “In-field Controller”, a better integration of on-line
sensors and a modification of process data handling, enable modular and scalable process control
systems to be in compliance with Agricultural BUS-systems. The In-field Controller can
supervise, control and document in-field activities based on on-line sensor measurements,
overlay maps and include an expert system. The next task necessary will be, especially for spatially
variable fertilization, the formulation of knowledge and rules for the “mobile expert system”, which
must work in real-time. The Open Source program library LBS-Lib offers a suitable basis for the
realization and test of an In-field Controller.
Keywords: ISO 11783, DIN 9684, site specific fertilizer application, in-field controller, sensor
based fertilizer application, open source program
Introduction
Site specific plant production, e.g. spatially variable fertilization, is one main focus in precision
farming. Three different system approaches determine the process control in mobile application
systems. These are “mapping systems” (“mapping approach”), real-time sensor-actuator systems
(“sensor approach”) or the combination of both (“Real-time approach with map overlay”).
Positioning equipment (e.g. GPS) is used for the geographic reference for the mapping approach.
The input information is gathered automatically or manually. Based on this information, the desired
application maps are generated for field work such as site specific fertilization, plant protection,
seeding or irrigation. Real-time systems require neither positioning nor soft- and hardware for the
creation and processing of (application) maps. The required parameters are acquired with real-time
sensors and compared with set points. Thus, the application action is derived and immediately
executed. Both approaches have disadvantages depending on the system. Data which were
collected in the past (“mapping approach”) describe static conditions and therefore cannot show
the complete weather conditional variability within the growth period. The exclusive analysis of
the current sensor value does not take account of knowledge about the fundamental growth and
yield potential as well as environmental protection-specific restrictions on the particular field.
“Real-time approach with map overlay” combine the “sensor approach” with the “mapping
approach” and may overcome the disadvantages of both (Auernhammer, 2001). Implementation
of theoretical system approaches for process control has been done with individual on-board
computers. But with increasing system complexity, efficient distributed electronic systems such
as Agricultural BUS-systems (ISO 11783, DIN 9684) (Speckmann & Jahns, 1999) are more and
more gaining in importance. These systems make multiple use of tractor sensors, GPS with the
Precision Agriculture
515


---

current position and time information and data output and input devices for management
possibilities. In addition, only one user terminal is required. By integrating additional sensors,
further “on-line available” information can be available to the system. Because site specific crop
management is only specified in the context of the “mapping approach” in ISO 11783 and DIN
9684, the integration of on-line sensor technology is neither defined nor standardized and
mechanisms for superposition of on-line sensor technology and “overlay maps” are just as little
known. Currently, only proprietary systems are implemented in Agricultural BUS-systems, if
realized at all.
It is the aim of this work to show, on the one hand, how ISO 11783 / DIN 9684 compliant “Real-
time approach with map overlay” could be implemented. On the other hand, this solution should
make it possible to individually adapt and scale process control by the user to the desired degree
of complexity (from manual control up to support by expert/decision support systems on the
mobile system).
Materials and methods
This aim requires an information technology engineering approach. The “V-Model” and the
prototype model (systems engineering) (Balzert, 1998) provide the basis. The design phase starts
with the definition of requirements, proceeds with the analysis of material and results in a concrete
system design. Validation and verification of system design is done by public scientific discussion
and implementation of a vertical prototype in the quality assurance phase. Material, which is used,
mainly covers the following four basic modules of information technology of application activities
in site specific crop management.
Derivation of local application setpoint
Basically, derivation can be carried out on two different ways. On the one hand, it is done
deterministically, based upon formulas or knowledge and rules, on the other hand stochastically.
Precision farming maps
In principle, maps are used as input information in decision support systems, as data storage and
as the output information of decision processes. The use of mapping is extensive and covers yield
mapping, weed mapping, soil mapping (e.g. soil sampling, EM38, AWC), surveying (e.g. borders,
obstacles, digital terrain models), remote sensing maps and application maps (fertilization, plant
protection, seeding). From the information technology point of view, maps are grid or vector
formatted data elements with temporal and spatial reference.
On-line sensor technology
The functionality of on-line sensor technology can go beyond just measurement and include the
generation of an application setpoint. The setpoint derivation is based on a difference comparison
of current sensor measurements with a predefined value. In summary, on-line sensor technology
is a source of process data (measurement values, setpoints). Content of the setpoints are the local
application setpoints, content of the measurement values are plant and soil parameters.
Agricultural BUS-systems (ISO 11783 / DIN 9684)
The standards ISO 11783 and DIN 9684 specify a serial communication system for safe, reliable
and compatible information exchange between the electronic units of tractor-implement
516
Precision Agriculture


---

combinations and data interchange with the stationary Farm Management Information System
(FMIS). According to the model for open communication systems, the OSI layer model, both
standards define Physical Layer, Data Link Layer, Network Layer and Application Layer (Stone
et al, 1999) and constitute the basis for system design.
Results and discussion
The implementation of “Real-time approach with map overlay” for ISO 11783 / DIN 9684 means
that parts of the FMIS-functionality, namely the derivation of setpoints, must be provided in the
Mobile Implement Control System (MICS) and on-line sensor technology that complies with the
standard must be integrated. The current definition of the Task Controller and of the data
interchange with the FMIS in the standard (reference) does not include this. The Task Controller
works on management tasks, i.e. the handling of predefined tasks. The solution of this problem is
either the upgrading of the fundamental definition of the Task Controller and the data interchange
with the FMIS or the choice of a more universal solution. For this purpose, an additional service
is defined, the “In-field Controller” (IFC), which can supervise and control the “In-field
activities”. The In-field Controller then would receive the starting signal and further organizational
task data from the Task Controller after task selection, receive or request the current position, derive
the local setpoint and send this setpoint to the implement controller. In a first step, the application
setpoint is generated for the “Real-time approach with map overlay” in a deterministic way by an
expert system. Besides setpoint generation, documentation of the local information is necessary,
as far as this is not done by the Task Controller. The functionality (requirements) of this In-field
Controller, in summary, is:
•
General specifications: ISO 11783 / DIN 9684 compliant
•
Import of input information: Set point curves, differentiated overlay maps which are time and
position referenced and expert knowledge
•
Data acquisition of several on-line real-time sensors
•
Derivation of local setpoints: Inclusion of expert knowledge and an expert system;
consideration of exclusion areas with a reduced or not permitted application rate, of section
widths of the field and border area, of driving on the same track repeatedly; smoothing for zone
transitions based on the map overlay
•
Documentation of local measurement values and setpoints
•
User interface: work and configuration menu, possibility of manual intervention
If an existing process control system for application shall be extended in an open, scalable way, it
is no longer suitable that one controller (Task Controller or on-line sensor technology) is the only
source for setpoint generation and the concept of a virtual point-to-point connection between the
Task Controller and the implement controller must be changed. Besides the Task Controller, on-
line sensor technology, In-field Controller and operator (via Virtual Terminal) can send different
application setpoints to the implement controller. The problem of competing setpoints for one and
the same control value, namely the application value, must be solved. Methods from the topic
“(networks of) autonomous agents” would make the handling of competing setpoints in
Agricultural BUS-systems (ISO 11783 / DIN 9684) possible. It is a decisive basic concept that
every single implement controller has “intelligence” to derive a solution from competing setpoints
with regard to their value and time of arrival. In addition to the necessity of a priority algorithm,
sending setpoint ranges instead of exact values, whenever possible, can facilitate effecting a
compromise for the finally executed control point.
Three key aspects emerge when the proposed system architecture is implemented (Figure 1) in ISO
11783 / DIN 9684:
Precision Agriculture
517


---

Integration and definition of an In-field Controller
The implementation of the In-field Controller with its complete functionality requires a clear
network identity as a basis of a system compliant participation in the Agricultural BUS-system and
the ability for process data interchange as well as a standardized data interchange with the FMIS.
In ISO 11783, network identity can be ensured by a “Device Class”- and “Function”- definition
for an In-field Controller according to the “naming structure (NAME)”. The classification of the
“Address Configuration Type” with “self-configurable Address” permits a straightforward address
allocation. The definition of the “ECU type” with “Standard” and the “Industry Group” assignment
with “Agricultural and Forestry equipment” is obvious. The In-field Controller must be able to
exchange the following data types with the FMIS: Set point curves and functions, “overlay maps”,
(update of) expert knowledge and the documentation data. After completion of standardization
work on the “File Server”, the data transmission could be performed via this service. Further
specifications must be made with respect to data structure and interchange format. As far as
possible, definitions of data interchange between Task Controller and FMIS should be inherited
and adapted. Since, with the In-field Controller, a part of the FMIS is relocated on the MICS, it
seems appropriate to take into account possible existing standardization for data interchange
between different FMISs. “Overlay maps” demand basic GIS functionality. It must be possible to
exchange data in grid format or vector format provided with spatial and temporal references.
Support of a 2D-system is necessary, a 3D-system is desirable. Both ISO 11783-10 and DIN 9684-
5 have integrated the grid (“Grid”) and the vector format (“Polygon”). Starting from a newly
defined basic data object “Map” the necessary extension can be made for “overlay maps” according
to the schemes of “TreatmentZone”, “ProcessDataSetpoint” and “ProductSetpoint”. However it is
important to cancel restriction to just setpoints. The temporal reference is only given for tasks,
comments and data logging values in ISO 11783 and DIN 9684, so it must be extended to cover
“maps”. For documentation, the definiton in ISO 11783-10 and DIN9684-5 for data logging
(“DataLogValue”) can be used almost without modification. With regard to data structure for data
interchange of expert knowledge, the question arises, how far the knowledge can be treated as a
stand-alone unit and can be transferred or whether the upgrade of the “mobile expert system” must
be executed by the diagnostics and maintenance functionality (perhaps proprietary).
518
Precision Agriculture
ISO 11783  
DIN 9684 
FMIS 
File Server 
GPS 
NMEA 2000 
Task 
Controller 
In-field 
Controller 
Virtual 
Terminal 
Tractor 
ECU 
On-line Sensor 
Plant Parameter 
On-line Sensor 
Soil Parameter 
Implement 
Controller 
Figure 1.“Real-time approach with map overlay”-„“ ISO 11783 / DIN 9684 compliant.


---

Integration of on-line sensor technology
Analogously to the In-field Controller, the integration of on-line sensor technology requires a clear
network identity as well as the identification of on-line sensor process data as elements of the
“Mobile Data Element Dictionary” (ISO 11783-11 / DIN 9684-5). Network identity can be ensured
according to the “naming structure (NAME)”. On-line sensors can be source and sink for all four
process data types. The identity of the process data is given by the entry in the Data Dictionary.
Unfortunately, only 16 implement types with one accompanying matrix table each with 16x16 data
objects are defined. Definition of identical on-line sensor technology process data in reference to
different implements types (e.g. tractor, fertilization, seeding etc.) would inevitably lead to data
redundancy and thus, possibly to difficulties in data consistency. As already indicated in the current
ISO standard draft (and in DIN 9684), on-line sensor technology should be identified as
“implement types” of their own. At the moment, vacant space in the INST/WERT matrix table of
the implement type “basic attributes” is reserved for weather data, soil and plant attributes. Because
the vacant space of this matrix table is already very limited, the use of the „Reserved Bit” in data
byte 1 of the process data telegram definition should, however, be taken into consideration for a
second set of implement types. This would offer a potential of further 16x16x16 Data Dictionary
elements. For DIN 9684 this is equivalent to the definition of a new “LIS” list.
Modification of the mode of operation with process data
The previous definition of process data must be adapted to the handling of competing setpoints
with regard to their value and time of arrival at the receiver. A “setpoint range” should be attached
to the existing definition of exact-, minimum- and maximum- setpoints. An extended protocol for
request, allocation, information, confirmation and rejection of setpoints must also be established.
This is reached by a protocol specification in the data bytes-part of the process data telegram with
function classes and parameter values (cf. “Virtual terminal”, COMMAND and PARAMETER)
and an alternative number representation. The suggestion for modification of process data
definition (ISO WG1 N275) would allow a new specification based on its 1 byte long “Command”-
word. This solution would not “offend” the 4 bytes for number representation. To be able to use
and implement these new possibilities of process data structure, implement controllers must
comprise more “stand-alone intelligence”. The user must be able to select priority ranking by
means of a configuration menu of the implement controller.
Realization and test of an In-field Controller for ISO 11783 / DIN 9684
The theoretical considerations will be practically realized and checked for feasibility in a test stand,
especially for a process control system based on on-line sensor technology and “map overlay” for
intensive nitrogen fertilization within the IKB-Duernast integrated research project (Auernhammer
et al, 1999). The Open Source program library LBS-Lib (Spangler et al, 2001) will be used and
enables a fast implementation of complete ISO 11783 / DIN 9684 - framework for the In-field
Controller. In doing so, this implementation automatically incorporates all the advantages of Open
Source solutions with their widest possible availability (Clabby, 2003).
Conclusion
With the definition of an In-field Controller, the implementation of “Real-time approach with map
overlay” in the context of Agricultural BUS-systems (ISO 11783 / DIN9684) can be made in an
open, standardized and scalable way. However current standards must be extended by definition
of an In-field Controller, a better integration of on-line sensor technology and a modification of
Precision Agriculture
519


---

the process data specification in order to handle competitive setpoints. The Open Source program
library LBS-Lib offers a modern approach for implementation of an In-field Controller. Dealing
with the topic “mobile expert system” will be a necessary next task. From the application oriented
(agricultural) view, definition of the expert knowledge, rules and overlay algorithms (especially for
nitrogen fertilization) is the main focus. For this the interdisciplinary cooperation of different
departments in the IKB Duernast project is of great importance. The information technological
challenge is the derivation of the real-time requirements for the process control and finding an
expert system architecture which fulfills the real-time requirements and is suitable for the acquired
knowledge and rules.
Acknowledgement
This work is part of the integrated research project “Information Systems Precision Farming
Duernast” IKB Duernast (http://ikb.weihenstephan.de) which is financially promoted by the
“German Research Council DFG”.
References
Auernhammer, H., Demmel, M., Maidl, F.X., Schmidhalter, U., Schneider, T., Wagner, P. 1999. An On-Farm
Communication System for Precision Farming with Nitrogen Real-Time Application. ASAE-Paper No.
991150. American Society of Agricultural Engineers, St. Joseph, MI, USA.
Auernhammer, H. 2001. Precision farming - the enviromental challenge. Computers and Electronics in
Agriculture 30 31-42.
Balzert, H. 1998. Lehrbuch der Software-Technik (Textbook of software engineering). Spektrum
Akademischer Verlag, Heidelberg, Berlin, pp. 101-119.
Clabby, J. 2003. Report: Linux - Enterprise Ready? In: Research Library, Bloor Research Ltd., Bletchley,
Buckinghamshire, UK.
DIN - Deutsches Institut für Normung: Schnittstellen zur Signalübertragung, DIN 9684 Teil 2 bis Teil 5
(Interfaces for signal transfer, DIN 9684 Part 2 to Part 5). Beuth Verlag, Berlin.
ISO 11783 - International Organization for Standardization: Tractors, machinery for agriculture and forestry
- Serial control and communication data network. Part 1 to 11.
Speckmann, H., Jahns, G. 1999. Development and application of an agricultural BUS for data transfer.
Computers and Electronics in Agriculture 23(3) 219-237.
Spangler, A., Auernhammer, H., Demmel, M. 2001. Stimulating use of open communication standards in
agriculture (DIN 9684 and ISO 11783) with capable Open Source Program Library as possible reference
implementation. In: Proceedings of the 3rd European Conference on Precision Agriculture, eds. G. Grenier,
S. Blackmore, agro Montpellier, Vol 2, pp. 719-724.
Stone, M.L., McKee K.D., Formwalt, C.W., Benneweis, R.K. 1999. ISO 11783: An Electronic
Communications Protocol for Agricultural Equipment. Distinguished Lecture #23, Publication Number
913C1798, American Society of Agricultural Engineers, St. Joseph, MI, USA.
520
Precision Agriculture
