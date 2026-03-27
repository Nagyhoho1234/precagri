# Automatic operation planning for GPS-guided machinery

*Source: Precision Agriculture (Stafford & Werner), pages 658-665*

Automatic operation planning for GPS-guided machinery
A. Stoll
University of Hohenheim, Institute of Agricultural Engineering (440), 70593 Stuttgart, Germany
stoll@uni-hohenheim.de
Abstract
Automatic control of steering, power train or implements of agricultural machines is a state-of-the-
art development. However, suitable principles describing the target values of the automatic
functions are not yet fully investigated. A path planning method for field covering tasks was
developed for GPS-guided machines. In order to calculate guidance paths, different kinds of a
priori data are processed. The data can be divided into machine specific and field specific data and
into the operation strategy (e.g. shortest driving distance, high area capacity). The headland is
extended to neighbouring areas which are not restricted. Thereby, turnings can be carried out
outside the field. The paths could be created by dividing the field into suitable sub-areas. The
harvest sequence could be determined by evaluating the headlands of the sub-areas and the
machine kinematics.
Keywords: automatic guidance, automatic path planning, field covering operation
Introduction
Agricultural machines have to perform their tasks quickly, precisely, economically and reliably.
Electronic control facilities aim to fulfil these requirements. On the one hand, they are necessary
to perform site-specific field operations. On the other hand, they can help to utilise the machine’s
capacity better than with manual use. Mainly steering, power train and implements are considered
for electronic control. Automatic control of at least one of these functional units is state-of-the-art.
Even fully automated machines have already been developed. Different problems accompany this
development. It is not sufficient that a machine can carry out functions automatically. There is also
the demand of a suitable operation plan describing the target values of the automatic functions. Map
based control functions for several site-specific applications can already be calculated with
standardised algorithms. However, suitable and general planning systems for the driving functions
such as steering and speed are still lacking. Glasmacher (2002) presented a commercial planning
software for autonomous machines. All paths and tasks of the autonomous machine are determined
manually with this software. Several features of this software support the user during the planning
process. In several cases, manual planning systems are not satisfactory for efficiently creating
operation plans. An automatic route planning systems for an automated tractor was presented by
Matsuo et al. (2002). They developed an operation software consisting of a teaching and a planning
module. The teaching module was used to recognize the field geometry and to log operational data
during manual operation along the field border. The path planning module generated automatically
paths according to the teaching data. Various field operations were possible. However, only
rectangular fields were considered. Han and Zhang (2001) provided an overview of a map-based
technology used for the integration of different task values of autonomous tractors. A concept for
a route planning system for agricultural machines is described by Diekhans (1998). Planning of
target values for steering and speed which were based on recorded data of a previous machine has
been investigated by Stoll and Kutzbach (2002). Numerous research projects have considered route
planning for service robots acting in indoor environments, e.g. (Hofner, 1998). However, these
methods can only be applied conditionally to agricultural machines.
Precision Agriculture
657


---

Materials and methods
The Hohenheim Institute of Agricultural Engineering has started a project dealing with operation
planning methods for fully automated agricultural machines. In contrast to the presented
approaches, the aim of this project is to develop and investigate automatic path planning where all
paths and control values can be generated automatically. The manual part of planning is confined
to defining the kind of operation, the technical equipment and the field. The planning algorithms
consider mainly self-propelled harvesters because autonomous guidance has been developed and
investigated for this kind of machine (Stoll and Kutzbach, 2000a; Stoll and Kutzbach, 2000b). A
self-propelled forage harvester has been used as a test bed. The control concept of the machine is
shown in Figure 1. Steering, speed and implements could be controlled by the navigation system.
The driving course and the driving speed were measured by the RTK-GPS positioning unit and
were fed back to the navigation system. The implements were controlled in an open loop. All
automatic functions could be interrupted by the user for safety reasons. At the moment, the operator
remains on the harvester but further developments in Hohenheim will consider remote controlled
interrupts, for example by an operator of a manually driven tractor in the vicinity of the
automatically guided forage harvester.
Planning methods - general aspects
In order to calculate guidance paths for a GPS-guided machine, different kinds of a-priori data are
processed. The data can be divided into machine specific data, field specific data and into the
description of the operation strategy. Field specific data contain the field’s border and obstacles
inside the field. Neighbouring areas of the field are also considered. Attributes are attached to
fields, neighbouring areas and obstacles in order to describe these objects adequately for path
planning. At the moment, terrain relief is not considered. The fields can be divided into
operational zones, in transient and non-transient turning areas (e.g. green corridors or a harvested
neighbouring field) and in restricted zones (e.g. street, obstacle, etc). Machine specific data contain
the technological restrictions such as geometry, steering and power train properties as well as the
setting data of the implements. The operation strategy defines the optimisation criteria such as
shortest driving distance or high area capacity.
658
Precision Agriculture
Automatic path
planning
Position-
ing unit
Navigation
system
Closed loop 
steering 
control
Speed 
control
Implement
 control
Vehicle
Manual 
interrupt and 
supervision
Figure 1. Control concept of the automatically guided machine.


---

Contour-parallel or path-parallel guidance
Guiding paths can be designed in parallel to the field’s contour or in parallel to the paths. Path-
parallel paths are designed according to one segment of the field’s bordering polygon. If the longest
segment is chosen, the number of turns is minimised. It does not matter which method is used if it
is possible to guide the machine in the field without repeated passes. This can be shown with a
rectangular sample field with ideal turns (turning radius r = 0), Figure 2. The driving distance is 70
units in both cases. However, no turnings with r = 0 can be realised with a commonly steered
machine. Therefore, the real turning capabilities of the machine define the driving method and the
final driving route, respectively. In general, only the turnings are responsible for the course
optimisation regarding shortest distance and highest area capacity. Path parallel guidance is assumed
in the following sections. It is the major driving method in agriculture. In contrast to contour-parallel
guidance, all turnings can be carried out at the boundary (headland) of the field. Therefore, the main
agricultural production area of the field is prevented from damaging turnings.
Planning step 1: Determination of the headland and the main operation area
The planning procedure starts by selecting the field to be harvested in a geographic database. The
field is represented by a closed polygon. Additionally, it has to be clarified, if there are obstacles
or other restricted areas. Plane fields are assumed in the following.
A neighbouring test is done for each segment of the polygon. It is tested, if it is possible to pass
the area outside the field. Turnings and therefore areas of increased soil compaction can be moved
outside the field by this means. Consequently, this contributes to an optimisation regarding soil
protection. Attributes describing the trafficability are necessary for this test. If no attributes are
available, the zone is assumed to be impassable. After the neighbouring test, the headland area can
be dimensioned according to the turning capabilities of the machine, Figure 3.
Planning step 2: Main working direction, division in sub-areas
The main working direction is determined by the longest segment of the headland polygon. Then,
paths are designed in parallel to this segment with a spacing according to the working width.
Always the last path creates a new polygon together with the headland polygon. The new polygon
encloses the remaining area which is still left for operation. When the number of vertexes of this
polygon changes, a shape modification of the remaining area is indicated. Again, the longest
segment of this polygon is determined. If the working direction changes, the last path completes
a sub-area, Figure 4.
Precision Agriculture
659
 
Figure 2. a) Contour / b) path parallel guidance paths.


---

Planning step 3: Combination of sub-areas with two common headland edges
After determining all sub-areas, it has to be tested if they can be combined to larger units. Common
headland edges of adjacent sub-areas are required for a combination of sub-areas. If adjacent sub-
areas only have one common headland edge, they are not combined.
Planning step 4: First determination of the operation sequence
The operation sequence of the sub-areas is determined by the position of the headland edges. A
headland edge is a border of two adjacent sub-areas if the edge is inside the main operation area.
In such a case, the sub-area with internal headland edge has to be harvested after the neighbouring
area. The operation sequence is partly calculated with this method. However, the overall operation
sequence of all sub-areas is not yet completely fixed. To complete the sequence the turning
capabilities and the number of tracks of the sub-areas have to be considered.
Planning step 5: Simultaneous operation of sub-areas with one common headland edge
The turning capabilities depend on the machine’s geometry defined by the minimal turning radius
r and the effective working width bieff. The 180°-turn is common for path parallel guidance. The
660
Precision Agriculture
 
Figure 3. Field to be harvested with bordering areas.
 
Figure 4. Separation in sub-areas, determination of the main working direction.


---

turning path consists of two 90° arcs and a linking straight line (Figure 5a). The machine can
directly head for the next adjacent track if equation 1 is fulfilled:
(1)
However, one or more tracks have to be skipped if equation 2 is fulfilled:
(2)
The number of skipped tracks can be calculated with the track interval iw. iw is the next larger
integer of iw’.
(3)
The next adjacent track can be headed for although equation (2) is fulfilled if a compressed 180°-
turn is used. The linking straight line is then passed in reverse gear (Figure 5b).
Sub-areas can be operated consecutively if equation (1) is fulfilled. According to the optimisation
criteria, it has to be checked in the case of equation (2) whether the common or the compressed
180°-turn can be applied. If the compressed 180°-turning path is best, all sub-areas can be also
operated consecutively. If the common 180°-turning with an interval iw > 1 is best, it has to be
checked if two sub-areas with one common headland edge can be operated simultaneously. In such
a case, the machine changes the sub-areas at the common headland edge (iw + 1) times. Between
two changes of sub-areas, an even number of tracks have to be driven. Otherwise, the machine
cannot change the sub-areas at the common headland edge. The number of tracks to be driven
before the first and after the last change of sub-area can be even or odd. If these conditions can be
fulfilled, two adjacent sub-areas with one common headland edge can be operated simultaneously.
If not, they have to be operated consecutively.
Planning step 6: Evaluation of possible driving routes
At this level, the operation sequence of all sub-areas is fixed. However, there are several solutions
for turnings if the operation interval is iw > 1. The interval has to be changed sometimes to other
values in order to hit all tracks. This is discussed in Stoll and Kutzbach (2001). In order to chose
the optimal route, all turning solutions have to be evaluated according to the optimisation criteria.
As stated above, the driving route can only be optimised by the turnings. Therefore, it is sufficient
to regard the driving distance or respectively the driving time of all turnings. The required distance
dturn and time tturn for a turning can be related to the operation interval iw:
Precision Agriculture
661
2
eff
ib
r ≤
2
eff
ib
r >
eff
i
w
b
r
i
⋅
=
′
2
Figure 5. 180°-turning path a) non compressed, b) compressed.


---

dturn = π . r + |iw . bi eff - 2 . r|
(4)
tturn = 2 . tstop + 4 . tacc + tconst
(5)
The turning time tturn consists of a temporary stop tstop of the machine if a change in the driving
direction is necessary. Additionally the time tacc is considered for retarding and accelerating with
aturn at a change of the driving direction. Finally, the time tconst during drive with constant speed
vturn is also considered.
(6)
(7)
(8)
Planning step 7: Guidance paths for the headland
The guidance paths for the headland area are computed in the last step of the path planning
procedure. The paths are contour-parallel according to the headland polygon.
Results
The path planning algorithms were applied to a meadow which should be mowed with an
automatically controlled machine. An effective working width of 2.9 m and a turning radius of 5.5
m were assumed. Figure 6 shows the evaluation of 180°-turns. Required driving time and distance
were calculated with equation (4) and (5). The interval was iw = 4 according to equation (3). Time
and distance are minimal at this interval. The overall turning distance needed for the field operation
is calculated and evaluated. The optimal route is determined by a sorting procedure.
662
Precision Agriculture



≥
⋅
−
⋅
<
⋅
−
⋅
=
0
)
2
(
0
0
)
2
(
r
b
i
if
r
b
i
if
t
t
eff
i
w
eff
i
w
stop
stop




=
>
=
0
0
0
stop
stop
turn
turn
acc
t
if
t
if
a
v
t
turn
acc
turn
turn
const
v
t
a
d
t
2
2
⋅
⋅
−
=
 
Figure 6. Required distance and time for a 180°-turn.


---

Figure 7 shows the meadow (ca. 120 m x 80 m) divided into headland and 6 sub-areas. The
guidance paths are only shown in the vicinity of the obstacle and of the starting point. All
neighbouring areas are impassable except for farm track 1. The harvest sequence corresponds to
the sub-area numbering. Sub-area 3 and 4 could be combined due to common headland edges.
Conclusion
A path planning method has been developed for field covering tasks in order to provide target
values for auto-guided machines. The paths could be created by dividing the field into suitable sub-
areas. The harvest sequence could be determined by evaluating the headlands of the sub-areas and
the machine kinematics. The method has to be evaluated with different field shapes, machine types
and different optimisation criteria in further investigations. Also terrain relief should be considered
in future. 
References
Diekhans, N. 1998. Route planning system for agricultural work machines (Routenplanungssystem für
landwirtschaftliche Arbeitsfahrzeuge). Offenlegungsschrift DE 196 29 618 A1, Deutsches Patentamt.
Han, S. and Zhang, Q. 2001. Map-based control functions for autonomous tractors. ASAE Paper No. 01-1191,
American Society of Agricultural Engineers, St Joseph, MI, USA.
Hofner, Ch. 1998. Automatic path planning and vehicle guidance for mobile robots for area-wide operation
tasks (Automatische Kurspalnung und Fahrzeugführung für mobile Roboter bei flächendeckenden
Arbeiten). Dissertation TU München, Pro Universitate Verlag.
Glasmacher, H. 2002. AGRO NAV(c) Plan - Software for planning and evaluation of the path and work of field
robots. In: Proceedings of the Conference on Automation Technology for Off-Road Equipment. ed. Q.
Zhang, American Society of Agricultural Engineers Publication Number 701P0502, pp. 405-411.
Matsuo, Y., Yamamoto, S. and Yukumoto, O. 2002. Development of tilling robot and operation software. In:
Proceedings of the Conference on Automation Technology for Off-Road Equipment. Ed. Q. Zhang,
American Society of Agricultural Engineers Publication Number 701P0502, pp. 184-189.
Stoll, A. and Kutzbach, H.D. 2000a. Automatic steering with Real Time Kinematic GPS. AgEng Conference,
Warwick, UK, AgEng-Paper No. 00-PA-027.
Stoll, A. and Kutzbach, H.D. 2000b. GPS guidance of agricultural vehicles (Führung von Landmaschinen mit
GPS). VDI-MEG Conference Agricultural Engineering, Münster, Germany, pp. 331-336.
Precision Agriculture
663
 
Figure 7. Path planning for an automatic mower.


---

Stoll, A. and Kutzbach, H.D. 2001. Path planning for automatically guided forage harvesters. ASAE Paper No.
01-1197. American Society of Agricultural Engineers, St Joseph, MI, USA.
Stoll, A. and Kutzbach, H.D. 2002. Automated path planning for GPS-guided harvesters. AgEng Conference,
Budapest, Hungary, AgEng-Paper No. 02-AE-006.
664
Precision Agriculture
