# Pages 161-180

*Source: PA Technology for Crop Farming, pages 161-180*

147
Intelligent Agricultural Machinery and Field Robots
and with large topographical change. Numerous types of obstacles in the workspace 
are often unknown a priori and hard to classify. In addition, agricultural machinery 
is exposed to harsh environmental conditions, such as extreme weather, extreme 
temperature, dust, rain, and vibration. As such, operating agricultural machinery 
without human operators becomes extremely difficult. Agriculture has been one of 
the last industries to use robotics and intelligent machines mainly because of the lack 
of machine perception capabilities.
Machine vision is perhaps the most promising technology for agricultural percep-
tion applications because it can provide a vast amount of data at a relatively low cost. 
However, many challenges exist in the interpretation of these data. To derive shape 
information from images, the commonly accepted bottom-up framework developed 
by Marr (1982) is being challenged, as it has limitations in speed, accuracy, and 
resolution. A new approach, called purposive vision (Aloimonos, 1992), has been 
suggested. The purposive vision paradigm does not attempt to generate a complete, 
detailed, symbolic 3D model of the environment. Rather, it is task-oriented and 
focuses only on the parts of the environment relevant to its task. Purposive vision 
complements general machine vision techniques with domain-specific information. 
Collision avoidance for autonomous vehicle navigation is an appropriate applica-
tion of the purposive vision approach because precise obstacle shape description is 
unnecessary.
Future growth in machine vision is likely with smart camera technology. A smart 
camera is a stand-alone vision system with a built-in image sensor and processor. 
It is capable of extracting application-specific information from captured images, 
along with generating event descriptions or making decisions that are used in an 
intelligent and automated system (Belbachir, 2010). Stereo vision capabilities can 
also be built in the smart camera due to its processing power. Smart cameras have 
just recently become small and affordable enough to justify their use for agricultural 
machine automation. Several commercial applications of smart cameras in agricul-
tural machinery have already been developed.
Autonomous machines cannot be commercialized without proper safeguarding. 
Safe operation of agricultural machines is the single most critical requirement. Since 
no single type of perception sensor can meet all the requirements of agricultural 
operations, development of sensor fusion systems for machine perception will con-
tinue to be a major effort. Sensor fusion developments include not only the selection 
of multiple low-cost sensors, but also appropriate sensor fusion algorithms.
5.4  MACHINE HEALTH AWARENESS
With any machine, with or without intelligence, failures or breakdowns will occur. 
Thus, monitoring machine conditions may lead to preventative maintenance before 
a catastrophic failure occurs or corrective action after a malfunction has occurred. 
Because of increasingly higher-level complexity with automated machinery, it has 
become more difficult for human operators to detect faults. In addition, accompa-
nying machine automation may be lower-skill operators without the background 
knowledge to manually diagnose machine problems. Automation technology can 
also create conditions where the operator is more isolated from the working of the 
  


---

148
Precision Agriculture Technology for Crop Farming
machine, either by physical isolation (e.g., a more comfortable cab with climate con-
trol and more sound isolation) or by greater distraction as the operator’s attention 
has moved to other farm management tasks such as marketing produce or making 
decisions about input purchases.
As agricultural machinery becomes more automated, machine condition moni-
toring, along with fault detection and diagnosis, also needs to be more automated, 
although it can still have some reliance on human intervention when a human operator 
is present. For driverless, autonomous agricultural machines, machine intelligence 
to monitor machine health must be in place to produce machine health awareness 
with no human assistance—a considerable requirement for the development of these 
machines. Little attention has been given to the automation of condition monitor-
ing and fault detection system in agricultural machinery (Craessaerts et al., 2010; 
Khodabakhshian, 2013).
Machine health awareness requires a high degree of intelligence, perhaps higher 
than all other requirements for an intelligent machine. At the heart of machine health 
awareness are technologies often referred to as condition monitoring systems or fault 
detection and diagnosis systems. Condition monitoring is typically part of an overall 
maintenance strategy for a process, machine or machine system, which will involve 
a human manager. Condition monitoring uses signals from a machine acquired with 
sensors to provide some indication of the condition of machine components. Based 
on these signals and their changes over time, with some signal processing and pat-
tern recognition analysis, managers can make decisions about what maintenance 
interventions should be taken and when they should be scheduled.
As shown in Figure 5.4, implementing a machine health awareness system for an 
autonomous machine requires several layers of technology, which can be structured 
in a format similar to the intelligence machine framework presented in Section 5.1. 
For machine health awareness, there must first be a hardware layer consisting of sen-
sors that are measuring physical signals known to be related to machine component 
condition. Several sensing modes have been used for condition monitoring and will 
be described in greater detail below.
Machine health awareness
Decision
and action
Signal cleaning and processing
Sensor hardware
Fault diagnosis
Fault detection
FIGURE 5.4  Machine health awareness technology will require at least these five layers of 
technology as a part of any autonomous, driverless system.
  


---

149
Intelligent Agricultural Machinery and Field Robots
Second, the signals from the sensors must be cleaned to remove outliers and then 
processed to extract the features that are correlated to machine component condi-
tions. Next, fault detection applies automatic pattern recognition processes to deter-
mine if a fault has occurred in the system. Generally, this step involves finding a 
deviation from patterns associated with normal operation. Once a fault has been 
detected, it must be diagnosed to identify what the fault is and what might have 
caused it.
The last layer might be the most important for an autonomous machine, that is, 
to decide what action should be taken next and then execute it. Several possible 
actions can be taken when a fault occurs, including (1) initiate a graceful shut-
down and remain at current position, (2) stop operations and move to a designated 
location for maintenance, (3) stop operations, alert remote human supervisor for 
further instructions, or (4) continue operations, and send a warning message to 
human supervisor. Blackmore et al. (2002) identified six safety modes similar to 
those listed above.
Khodabakhshian (2013) surveyed the sensing modes found in the literature for 
machine condition monitoring and discussed those used for agricultural machines. 
Temperature measurement can be used to detect increased friction in bearings that 
are moving into a failure mode, but it is not typically applied to agricultural machines. 
Dynamic monitoring includes analysis of vibration signals or acoustic signals associ-
ated with rotating machines and relating vibration signatures to wear and machine 
life. While substantial work has been done in this area for rotating machinery in 
general, with ISO standards developed for it (ISO 13373-1:2001; ISO 17359:2003), 
not many efforts specifically for agricultural machinery have been reported. 
Exceptions include Heidarbeigi et al. (2009, 2010) who sought to diagnose faults in 
a Massey–Ferguson gearbox with the power spectral density of the vibration signals.
Another approach to condition monitoring is monitoring internal wear debris or 
particle contamination of oil. While light blockage particle sensors are available, they 
are typically not applied directly to off-road machines because of cost and robust-
ness limitations. Typically, this approach involves sampling oil from the machine 
being monitored and oil analysis done in a laboratory setting. This approach does not 
lend itself to automated machine health awareness. However, recent investigations 
into dielectric spectroscopic sensing technology for oil contaminants have produced 
an on-line sensor to be used continuously during machine operation (Kshetri et al., 
2014). This type of robust sensor technology could be applied to intelligent agricul-
tural machines.
Another promising approach to sensing the condition of a machine is to monitor 
machine performance variables, such as power consumption or hydraulic pressure, 
searching for anomalies in those dynamic variables. Craessaerts et al. (2010) took 
this approach applying self-organizing maps and neural networks to detect failures 
in a New Holland combine harvester.
The application of these technologies to intelligent agricultural machines has limi-
tations. They are more easily applied to rotating machinery such as planters, engines, 
and grain harvesters but not suitable to machines involving lateral motion or limited 
rotational motion. They are also better suited for more controlled machine operat-
ing environments found in factories rather than in fields. While some agricultural 
  


---

150
Precision Agriculture Technology for Crop Farming
machine monitoring technologies exist (e.g., planter monitors and combine yield 
monitors), development has focused typically on machine performance in affecting 
agronomic factors such as plant population or harvester crop loss. Little has been 
done to more broadly monitor agricultural machine health.
For autonomous operations, the correct operation of the implement must also 
be monitored. If anomalies occur, the machine must self-correct or transition to an 
appropriate fail-safe mode, and the remote operator must be notified to take further 
corrective action. A good example of this type of technology is planter monitors in 
which, if a seed tube is plugged, the planting operation must be stopped immediately 
and corrected.
New technologies may be on the horizon to more broadly monitor the health 
of agricultural machine implements. For example, the German auto supplier 
Continental AG (Hanover, Germany) recently introduced a surround view system, 
ASL360, to create a fully 360°, 3D bird’s-eye view of the vehicle and its surround-
ing local environment. The system consists of four fisheye cameras mounted on the 
front, rear, and sides of a vehicle and a special processor that stitches four images 
into a single 3D image. Although the system was originally intended for automotive 
applications such as assisted parking and safe maneuver, it can be easily adapted for 
agricultural applications (Continental AG, 2013).
5.5  MACHINE BEHAVIOR
5.5.1  Robotic Behavior
For a robot to be considered intelligent, it must exhibit behaviors similar to those 
observed of humans. Some of these behaviors include planning by determining the 
best plan of action to achieve a particular goal and supervision by monitoring the 
work environment and making modifications to the planned actions based on new 
information.
Blackmore et al. (2007a,b) promoted a structure for defining the behaviors field 
robots need to perform agricultural operations autonomously. At the highest level, a 
field operation is the action that a robot will carry out to meet the needs of a crops’ 
cultural practices. Within an operation, certain tasks must be carried out—either 
deterministic or reactive. Deterministic tasks can be planned before the operation 
starts, are goal-oriented to achieve the objective of the operation, and can be opti-
mized to best draw on the resources available. Reactive tasks are foreseen responses 
to uncertain situations that may occur during the operation. They are captured in 
terms of behaviors that the robot should do in response to new situations. For exam-
ple, when an unknown obstacle is perceived in the current path of the robot, the robot 
should behave according to the type of obstacle. If a tree is perceived in the path, 
the robot could alter its path to go around it. If an animal is detected in the path, the 
robot might wait until it moves away, or produce stimuli to scare the animal away, or 
stop and seek guidance from a human supervisor. An example deterministic task is 
field coverage where the robot covers a field by navigating through a predetermined 
coverage path. Several examples of intelligent machine behavior, including coverage 
path optimization research, are presented below.
  


---

151
Intelligent Agricultural Machinery and Field Robots
5.5.2  Optimal Path Planning
With trends toward larger field sizes, lower-skilled operators of agricultural machin-
ery, and rapid automatic guidance systems adoption, automatic path planning will be 
an important farm management tool for optimizing field efficiencies and minimiz-
ing soil erosion. Field coverage is a deterministic task of an intelligent agricultural 
machine; path planning can be applied to both conventional agricultural machines 
with automatic guidance or to autonomous field robots (Oksanen and Visala, 2007, 
2009). The time and travel over field surfaces associated with field operations should 
be minimized within constraints associated with machine characteristics, field 
topography, and field operation-specifics characteristics. To achieve these goals, 
optimized coverage path planning algorithms are needed for both planar surfaces 
and fields with 3D terrain features.
5.5.2.1  Optimized Coverage Path Planning on 2D Planar Surface
Research has been done on coverage path planning of planar surfaces, but results 
have some limitations in being applied to agricultural fields. Fabret et al. (2001) 
framed the coverage path planning problem as a traveling salesman problem (TSP), 
and first chose a “steering edge” that provided the direction to guide successive 
swaths. In the field headland, characteristic points were then collected. Those points 
were connected by lines in the steering direction via an associated graph constructed 
by a TSP solver. It was not clear how the steering edge was chosen. Neural net-
works have also been applied to this problem (Yang and Luo, 2004). Their approach 
planned collision-free complete coverage robot paths. The collision-free requirement 
is of low importance, however, for agricultural field coverage planning. Turning cost 
at field edges were not investigated in approach, so it may have limited application 
in agriculture.
Field decomposition has potential to further improve the efficiency of field 
operations before determining the best path directions in fields, particularly those 
with irregular field boundaries. Field decomposition must take place simulta-
neously with the path direction search for cases where the field can be decom-
posed into several subregions that can reduce the whole field coverage time. The 
trapezoidal decomposition method has been investigated as an approach to field 
decomposition (Berg et al., 2000). First, a direction was chosen, and lines parallel 
to this direction were drawn through all the field boundary vertices. The field was 
then divided into trapezoids according to these lines. Choset and Pignon (1997) 
explored trapezoidal decomposition for coverage path planning. However, they 
were not clear about how the direction of the trapezoidal decomposition lines was 
determined and if these parallel lines led to the field decomposition that mini-
mized coverage costs.
Determining the best path direction is the main goal of coverage path planning. 
Whole fields can usually be covered by boustrophedon paths (straight parallel paths 
with alternating directions) parallel to the optimal coverage path direction for each 
given field. Several approaches to optimal path direction discovery have been inves-
tigated. Following the longest edge of the field is a simple strategy (Fabret et al., 
2001), but it is only suitable for fields with simple convex shapes such as a rectangles.
  


---

152
Precision Agriculture Technology for Crop Farming
Field boundary irregularities must be considered for general coverage path plan-
ning solutions. Oksanen and Visala (2009) explored greedy search algorithms to find 
coverage paths of planar (2D) field surfaces. Their search algorithm iteratively found 
the optimal trapezoidal field decomposition and path direction using a split and 
merge strategy (Figure 5.5). Optimal decomposition was not guaranteed, but they 
demonstrated the important of simultaneous decomposition and direction search 
needed to minimize headland turning cost.
Jin and Tang (2010) developed an algorithm that optimally decomposed planar 
fields and planned optimized operational patterns (Figure 5.6). Their algorithm used 
a geometric model that represented the coverage path planning problem. The objec-
tive function accounted for operational costs, including turning costs and resulted 
from analysis of different headland turns. To reduce the total turning cost, the num-
ber of turns is minimized and turns with high operational costs are avoided. Their 
path planner was applied to planar fields with complexity ranging from simple con-
vex shapes to irregular polygons with multiple obstacles. Their algorithm produced 
better solutions than farmers’ solutions and showed good potential to improve field 
equipment efficiency on planar fields.
FIGURE 5.5  A coverage path planning in planar field. (a) A top-down trapezoidal decom-
position algorithm. (b) A bottom-up approach using prediction and brute-force method. (From 
Oksanen, T. and A. Visala. 2009. Journal of Field Robotics, 26:651–668. With permission.)
FIGURE 5.6  Examples of an optimized coverage path planning algorithm based on a head-
land turning cost function and a divide-and-conquer strategy for 2D terrains, where the inner 
polygons indicate nontraversable obstacles. (From Jin, J. and L. Tang. 2006. Optimal Path 
Planning for Arable Farming, ASABE Paper Number 061158, ASABE, St. Joseph, MI, USA; 
Jin, J. and L. Tang. 2010. Transactions of the ASABE, 53:283–295. With permission.)
  


---

153
Intelligent Agricultural Machinery and Field Robots
5.5.2.2  Optimized Coverage Path Planning on 3D Terrain
More factors must be considered when optimizing the coverage path over terrain 
with 3D topographic features. The main factors are headland turning, soil erosion, 
and skipped area. Jin and Tang (2011) approached the problem by first developing an 
analytical 3D terrain model with B-splines surface fits to facilitate the computation 
of various path costs. They then analyzed different coverage costs on 3D terrains 
and developed methods to quantify soil erosion and curving path costs of particular 
coverage path solutions. Similar to the planar field approaches, they developed a ter-
rain decomposition and classification algorithm to divide a field into subregions with 
similar field attributes and comparatively smooth boundaries. The most appropriate 
path direction of each region minimized coverage cost.
A “seed curve” search algorithm was successfully developed and applied to sev-
eral practical farm fields with various topographic features (Figure 5.7). The 3D 
path planning algorithm performed better on 3D terrain fields compared to the 2D 
planning algorithm. In one field, the 3D planning algorithm generated a result with 
69.5% reduction in estimated soil loss as compared with that of the 2D algorithm. 
Typically, the skipped area was also much smaller.
5.5.3  Optimized Vehicle Routing
After optimal field decomposition and coverage path planning, the vehicle route, 
which is the sequence of an agricultural vehicle following individual paths, can 
FIGURE 5.7  (See color insert.) Examples of an optimized 3D coverage path planning 
algorithm for a 3D terrain where terraces and valleys exist. (From Jin, J. and L. Tang. 2011. 
Journal of Field Robotics, 28:424–440. With permission.)
  


---

154
Precision Agriculture Technology for Crop Farming
be further optimized to minimize the distance traveled in headland turning and 
improve field efficiency when performing an agricultural operation. Bochtis et al. 
(2009) developed a mission planner based on an algorithmic approach where field 
coverage planning was transformed and formulated, as a vehicle routing problem 
(VRP), which was formulated as an integer programming problem. Through this 
approach, nonworking travel distance was reduced by up to 50% compared to the 
conventional nonoptimized method. They also incorporated different operational 
requirements and produced a different field pattern for each particular operation, 
which were optimal in nonworking travel distance (Figure 5.8).
5.5.4  Machine Coordination
Machine coordination is a reactive task behavior in which multiple machines work 
together to achieve a particular field operational goal, for example, on-the-go unload-
ing of a combine harvester into a grain cart. When the grain tank of a harvester is 
full, the harvester operator will call the tractor driver to position the tractor with 
grain cart alongside the moving harvester to unload the grain. While unloading, the 
harvester operator will still need to perform other normal tasks such as steering, 
changing travel speed, and adjusting machine settings. An intelligent harvesting sys-
tem will not only automate the tasks of each individual machine (e.g., auto-steering 
of the harvester and the tractor) but also coordinate the tasks between the machines 
(e.g., maintaining the same offset distance between the harvester and the tractor 
while unloading on-the-go). To reduce operator stress and errors, the coordinated 
operation of the harvester and tractor will also ensure proper positioning of the grain 
cart without reducing harvesting speed.
In recent years, several equipment manufacturers have commercialized guidance 
systems that allow a tractor-and-grain-cart unit to be driven without operator input 
Traditional pattern, Ω-turns
160
150
140
130
Northing (m)
120
110
100
80
90
100 110
Easting (m)
120
130
140
80
90
100
110
Easting (m)
120
130
140
150
140
130
Northing (m)
120
110
100
Optimal pattern, Ω-turns
FIGURE 5.8  Difference between traditional and optimized routes of a mowing operation. 
(Adapted from Bochtis, D.D., S.G. Vougioukas, and H.W. Griepentrog. 2009. Transactions of 
the ASABE, 52:1429–1440.)
  


---

155
Intelligent Agricultural Machinery and Field Robots
while unloading combines. One example is the Machine Sync product from John 
Deere (Figure 5.9; Deere, 2015). Machine Sync creates an in-field wireless network 
that can include 10 machines (combines and tractors with grain carts). When a com-
bine’s grain tank is full, a “ready-to-unload” signal is sent to the network, and one of 
the tractors in the network will be driven to the location alongside the combine based 
on its proximity to the combine to minimize the wait-time. The combine operator 
then automatically controls the tractor’s speed and location while unloading.
5.6  NAVIGATION AND MACHINE CONTROL TECHNOLOGIES
An important layer of any intelligent agricultural machine is the control layer, which 
uses knowledge from the machine perception layer, and controls physical machine 
actuators and power systems to achieve the machine behaviors required to meet field 
operation goals. In many respects, agricultural machine control is the most devel-
oped technology of all technology layers required for machine intelligence. Closed-
loop control systems have been a part of agricultural machines for many years, from 
sprayer rate controllers being introduced in the late 1970s, to automatic guidance 
being commercialized in the early 2000s. Recent years have seen an explosion of 
newly commercialized controller technology on agricultural machines. There is no 
reason to expect this trend to diminish in the near future. In this section, we will thus 
provide examples of control technology in agricultural machines.
5.6.1  Controls Background
Control systems automatically regulate machine output variables such as a motor 
shaft speed or actuator position in the presence of uncertainty and disturbances. 
FIGURE 5.9  John Deere’s Machine Sync that can synchronize the operation of com-
bines and tractors with grain carts for “on-the-go” harvesting. (Photo courtesy of Deere & 
Company.)
  


---

156
Precision Agriculture Technology for Crop Farming
Control systems can be open-loop, which means with knowledge of the system being 
controlled, called the plant, a control signal to a plant input will result in desired 
plant output without measurement of the output. However, if the actual plant changes 
from how it is represented in the plant model, the output will deviate from the desired 
output value. In addition, the output will be sensitive to disturbances to the system. 
Deviation from the desired output is called controller error.
Closed-loop control measures the plant output and compares it with the desired 
output. The difference between the two, the error signal, is then fed as input to the 
controller, which modifies and amplifies this input and provides a control input to 
the plant. The closed-loop technique overcomes plant model deficiencies and makes 
the overall system less sensitive to disturbances. Closed-loop control is necessary for 
most intelligent agricultural machine applications, because of limited fidelity in the 
plant models and because of the uncertain environment in which the system must 
operate with many disturbances.
However, often for agricultural applications, the loop is closed at the point where 
the plant output can continually be measured with available sensing technology. 
The relationship between the measured value and the final output must be cali-
brated and operated according to a calibration relationship. For example, droplet 
size controllers on sprayers measure nozzle pressure and provide a controller input 
to the system to affect the size of droplets. Nevertheless, droplet size is not mea-
sured directly because of the high cost of droplet size measurement equipment. 
Similarly, the application rate of dry fertilizer is not measured directly. Rather the 
speed of the fertilizer metering system is measured, fed back to the controller, and 
compared with the desired speed. Based on the calibration curve relating the meter 
speed to the application rate, the meter speed is controlled to provide the desired 
application rate. So this system is closed loop to the meter speed, but the application 
rate is actually running open loop.
There are many intelligent machine control examples in agriculture. van Straten 
and van Willigenburg (2006) provide an overview of control systems, including 
a classification of different control methods. The subsections below will provide 
examples as applied in the areas of vehicle navigation, boom section control, and 
implement control.
5.6.2  Navigation Control
The main goal of navigation controls is to automatically guide or steer a vehicle along 
a path and to minimize the error between the actual trajectory that the vehicle takes 
and the desired path. Automatic guidance of mobile agricultural field equipment 
improves the productivity of many field operations by improving field efficiency and 
reducing operator fatigue. The idea of automatically guiding vehicles is by no means 
new, and relevant literature can be found from several decades back (Grovum and 
Zoerb, 1970; Parish and Goering, 1970; Smith et al., 1985; Tillett, 1991; Stombaugh 
et al., 1999; Wilson, 2000; Hagras et al., 2002; Zhang and Qiu, 2004; Zhou et al., 
2008; Gomez-Gil et al., 2011; Tu, 2013). The advent of GPS in the early 1990s led 
to a flurry of research investigating the use of GPS as a positioning system for auto-
matic guidance (Larsen et al., 1994; Elkaim et al., 1997; Griepentrog et al., 2006; 
  


---

157
Intelligent Agricultural Machinery and Field Robots
Burks et al., 2013). Commercialization of GPS-based automatic guidance occurred 
in the first decade of this century, and was adopted very quickly to become one of 
the most highly adopted PA automation technologies.
A typical navigation controller design process involves modeling, simulation, 
implementation, and field test and tuning steps. Different navigation control algo-
rithms have been developed based on different vehicle models. The selection of a 
proper kinematic or dynamic model is the necessary first step in controller design, 
as it will greatly influence the computation in system identification, the order and 
complexity of the system, and the dynamic and steady-state performance of the 
derived navigation controller. Kinematic model-based controllers are more suitable 
for lower-speed vehicles—for example, under 4.5 m/s—since they cannot represent 
dynamic effects such as side slip (Karkee and Steward, 2010). Since the majority 
of farm field tractors are front-wheel steered, bicycle models were typically used 
to develop various closed-loop feedback control laws, among which proportional, 
integral, and differential (PID) controllers are the most common. Zhang and Qiu 
(2004) developed a dynamic path search algorithm for tractor navigation based on 
a bicycle model (Figure 5.10). They achieved a lateral offset error of less than 0.1 m 
on straight paths, but experienced a noticeable degradation of tracking accuracy on 
curved paths. Other vehicle models have also been used in tractor controller develop-
ment. Stombaugh et al. (1999) created a double-integrator transfer function to relate 
vehicle lateral deviation to steering angle. They developed a proportional controller 
to auto-steer a tractor at speeds up to 6.8 m/s with less than 16 cm of lateral path 
Xt
θ
Ψ
yt
Ff
Fx
Center of
sensor (CS)
X
Tz
Fy
Lf
Lr
Fr
Ls
L
CG
East
North
Y
V
β
FIGURE 5.10  Bicycle model of a tractor in field and tractor–body coordinates. (From 
Zhang, Q. and H. Qiu. 2004. Transactions of the ASAE, 47:639–646. With permission.)
  


---

158
Precision Agriculture Technology for Crop Farming
tracking error. Other methods for designing navigation controller for agricultural 
vehicles include linearization followed by linear quadratic regulator (LQR) optimi-
zation (O’Connor et al., 1996; Thuilot et al., 2002), fuzzy logic, and neural network-
based approaches (Cho and Ki, 1999; Hagras et al., 1999; Ashraf et al., 2003; Zhou 
et al., 2008).
Like other nonholonomic nonlinear systems, agricultural robotic vehicles have 
system uncertainties and time-varying parameters, especially when working in off-
road environments.
External factors such as soil conditions also affect vehicle dynamic character-
istics. Both unpredictable internal perturbations and external disturbances create a 
great challenge. In their early work to develop a self-tuning navigation controller for 
farm tractors, Noh and Erbach (1993) used a variable forgetting factor in an adaptive 
steering controller based upon a minimum variance control strategy to cope with 
nonlinear time-varying dynamics. More recently, Gomez-Gil et al. (2011) developed 
two control laws: one for tracking straight lines and the other for tracking circular 
arcs. These control laws were shown to have global asymptotic stability with no 
singularity points.
4WS and 4WD designs provide maneuverability and traction control advantages 
to a field robot. Tu (2013) reported on the development of a 4WD/4WS vehicle, 
AgRover, and developed a sliding mode control-based robust navigation controller. 
A backstepping method was used to decompose the complex nonlinear system to 
lower-dimension subsystems that were controlled through pseudocontrol variables. 
When compared with the feedback linearization method (Kim and Oh, 1999; Wang 
and Yang, 2005), backstepping does not require an accurate model. Sliding mode 
control has robustness to parameter perturbations and external disturbances (Cheng 
et al., 2007), making it suitable for off-road environments. In Tu’s work, errors of 
0.08 and 0.13 m were observed for straight-line and curved trajectory tracking, 
respectively, in field tests (Figure 5.11).
–15
Xe
Ψe
Ψf
Ψ
Ye
–20
–25
–30
–35
–40
X (m)
(a)
(b)
Y (m)
–45
FIGURE 5.11  Robust navigation control of a small 4WD/4WS agricultural robotic vehicle. 
(a) AgRover; middle: coordinated four-wheel steering. (b) Tracking over a U-shaped path. 
(From Tu, X. 2013. Robust Navigation Control and Headland Turning Optimization of 
Agricultural Vehicles. Graduate thesis and dissertation. Iowa State University, Ames, Iowa, 
USA. With permission.)
  


---

159
Intelligent Agricultural Machinery and Field Robots
5.6.3  Sprayer Boom Section Control
A widely adopted control system application in PA is automatic section control, 
which ranks second only to automatic guidance technology in terms of its com-
mercial success. To implement section control, the width of a field sprayer boom 
is divided into multiple sections, with individual sections controlled in an on/off 
fashion. Currently, the smallest unit of section control is the individual nozzle, but 
in most cases, several adjacent nozzles will be grouped into the minimum controlled 
section resolution. Boom section control can enable more efficient spraying by reduc-
ing pass-to-pass overlap as well as preventing application to off-target areas. Each 
section is controlled independently of the rest of the system based on the section’s 
location within the field or canopy. These systems rely on a task computer to control 
the desired state of each section based on the section’s location within the field, taken 
from accompanying sensors and/or on-board maps.
Map-based boom section control systems are commonly used in row crops. GIS 
maps are the central components in this system, which contain no-spray zones 
determined by the operator prior to spraying, as well as a dynamically updated “as-
applied” history where product has been applied to the field. The task computer uses 
vehicle location and orientation from a GPS receiver to determine the location of 
each of the boom’s sections and decides if each boom section should be on or off. If 
the area under the boom has not yet been sprayed and is an acceptable spray location 
(within the defined boundaries), the section is turned on. If the area has already been 
sprayed or is outside the field boundaries, the section is turned off.
A main benefit of using the boom section control technology for a sprayer is the 
reduction in the chemical application overlap (Figure 5.12). As the sprayer enters the 
headland (Figure 5.12a), the sections (nozzles) are sequentially turned off from (a) to 
(b); when the sprayer exits the headland (Figure 5.12b), they are sequentially turned 
on from (a) to (b). The savings realized through the adoption of section control tech-
nology is mainly based on the number of control sections and the field shape (Luck 
et al., 2011a,b).
Luck et  al. (2010) found that automated section control of row crop spraying 
with a seven section resolution reduced overapplication from a 12.4% overlap with 
a manually controlled five section system to only 6.4%. Savings typically increase 
with increases in the number of control sections. The greatest potential occurs with 
irregularly shaped fields and with fields containing inclusions such as grassed water-
ways. Average savings by using boom section control were estimated at 5% for a 
typical size machine and field shape. Section control can also be used for planters in 
a similar fashion. As the size of modern agricultural equipment increases, section 
control becomes a more important part of PA.
Nevertheless, boom section control can lead to substantial dynamic variation 
in nozzle pressures and flow rates as sections are turned on and off. Sharda et al. 
(2010) showed over a 10% increase in nozzle flow rate during boom and nozzle sec-
tion control without rate control compensation. The nozzle pressure variations also 
occurred when exiting and reentering point rows, leading to overapplication when 
exiting point rows and underapplication during reentry (Sharda et al., 2011). Even 
with the integration of rate control with section control, the variation in application 
  


---

160
Precision Agriculture Technology for Crop Farming
rate remains an issue due to the slower response of the rate control system (on the 
order of seconds) as compared to that of a section control system (on the order of mil-
liseconds). New controller technologies, such as a feed-forward control system using 
boom pressure and flow-rate measurements, boom section states, and a boom model 
could reduce these application rate errors.
5.6.4  Implement Control
Implement control is also available so that the burden on the operator to control 
implement settings can be moved to automatic control. This reduces stress and 
fatigue on the operator and gives the operator freedom to take on more of a supervi-
sory role of the overall machinery system. In addition, implement control often leads 
to the reduction of errors in the field operation such as turning on or off the seeding 
at the wrong location and overlap of adjacent swaths or skips in chemical application. 
There are many implement control examples for field crop machines.
One good example is iTEC Pro, or intelligent Total Equipment Control, from John 
Deere (Figure 5.13). iTEC Pro is used for handsfree turns and implement control at 
headlands with a focus on optimizing implement field efficiency. The iTEC Pro inte-
grates AutoTrac automatic steering and implement management systems (IMS) on 
Boom sections
are automatically
actuated off as
the sprayer
enters the
headlands
Boom sections
are automatically
actuated on as
the sprayer exits
the headlands
FIGURE 5.12  Section control technology for a spray boom. (Courtesy of Luck, J.D., 
T.S. Stombaugh, and S.A. Shearer. 2011a. Basics of Automatic Section Control for Agri
cultural Sprayers. Available at http://www2.ca.uky.edu/agc/pubs/aen/aen102/aen102.pdf. 
Accessed on January 31, 2015. With permission.)
  


---

161
Intelligent Agricultural Machinery and Field Robots
certain tractors to control tractor speed, power-take-off (PTO) engagement, hydrau-
lic valve position, front and rear mounted implement height, and differential lock 
engagement during headland turns.
5.7  SYSTEM AND SOFTWARE ARCHITECTURE
In intelligent systems engineering, an architecture is a means for managing complex-
ity. Intelligent agricultural machines and field robots of necessity are complex sys-
tems comprised of various components and subsystems; many of which are complex 
systems themselves. Since individual humans and teams are limited in their time and 
resources, as well as their ability to keep track of details, they need a way to man-
age system complexity during development. The development of automatic guidance 
systems would be very slow, for example, if for each instance of development, the 
team would need to develop a new GPS receiver for that specific application. Rather, 
the complexity of a GPS receiver is physically encapsulated in the GPS package, the 
interface to the GPS is well defined through a common electrical connector, and the 
electrical signals conform to standardized communications protocols. The receiver 
accuracy can also be documented through measurements from standard test pro-
cedures and well-defined performance metrics. This principle of abstracting com-
plexity through encapsulation of components and clearly defined interfaces to the 
components is generally what is meant by the phrase “robotic system (or software) 
architecture.”
Intelligent agricultural machines require, to varying degrees, architecture for 
both hardware and software. Just thinking about the components required for a par-
ticular robotic application and how those components are connected to one another 
and are interacting with one another is an example of “architecture.” The potential 
is excellent for leveraging work across research teams through system architectures 
FIGURE 5.13  John Deere’s iTEC Pro for hands-free turns and implement control at head-
lands. (Photo courtesy of Deere & Company.)
  


---

162
Precision Agriculture Technology for Crop Farming
that can be shared, standardized, and distributed so that different researchers can 
build on the efforts of others. These architectures can be proprietary so that develop-
ment teams within a company can work together more effectively and can internally 
manage complexity. Architectures can also be open and public to facilitate more 
rapid development across development teams, as well as to facilitate the intercon-
nectivity of components and subsystems available on the market.
Many examples of robot system architectures exist. Kramer and Scheutz (2007) 
surveyed nine open-source robotic development environments, or system architec-
tures, for mobile robots, and evaluated their usability and impact on robotics develop-
ment. Jensen et al. (2014) surveyed available robotic system architectures, including 
CARMEN, CLARAty, Microsoft Robotics Developer Studio, Orca, Orocos, Player, 
and ROS. They also found examples of lesser-known architectures, which may be more 
relevant to agricultural robots, including Agriture, Agroamara, AMOR, Mobotware, 
SAFAR, and Stanley. Of these, four architectures, CARMEN, Agroamara, Mobotware, 
and SAFAR, had field trials for agricultural applications. However, open-source avail-
ability was limited and only Mobotware had been recently updated.
While different architectures may focus on different aspects of robotic systems, 
they tend to provide the means for (1) modularizing tasks for processes that are impor-
tant to a functioning robot, (2) defining messaging systems and protocols for interpro-
cess communication, and (3) defining operations that must occur across distributed 
processes. Several illustrative system architectures portray key features of architec-
tural thinking that is needed for present and future intelligent agricultural machines.
In early efforts to promote architectural thinking about agricultural robots, 
Blackmore et al. (2002) proposed a conceptual system architecture for autonomous 
tractors that consisted of a set of objects or agents that have well-defined narrow 
interfaces between them. The two types of agents are processes and databases. A pro-
cess carries out tasks to achieve a goal. Nine processes were defined and described: 
Coordinator, Supervisor, Mode Changer, Route Plan Generator, Detailed Route 
Plan Generator, Multiple Object Tracking, Object Classifier, Self-Awareness, and 
Hardware Abstraction Layer (Figure 5.14). Three databases were defined (Tractor, 
Implement, and GIS) and are used to store and retrieve data about the machine and 
its operational context.
Coordinator
Fleet optimization
Context assessment
(message based)
HAL
Fault diagnosis
DRPG
Fault diagnosis
object avoidance
RPG
Fault diagnosis
route optimization
Implement
Fault diagnosis
task
Self awareness
Fault diagnosis
self classification
Object tracking
Fault diagnosis
object classification
Fault diagnosis
(message based)
Mode changer
Vehicle behavior
FIGURE 5.14  A conceptual system architecture for an autonomous tractor, which consists 
of 10 encapsulated processes, databases, and interprocess messaging. (From Blackmore, B.S., 
S. Fountas, and H. Have. 2002. Proposed system architecture to enable behavioral control of 
an autonomous tractor. In Zhang, Q. (ed.), Automation Technology for Off-Road Equipment: 
Proceedings of the 2002 Conference, St. Joseph, MI, USA: ASAE. With permission.)
  


---

163
Intelligent Agricultural Machinery and Field Robots
Hierarchical relationships existed between the processes. The Coordinator pro-
cess, for example, would reside on a computer in the farm office, and would facilitate 
the human farm manager to provide high-level operational directives to the robot 
(e.g., check nutrient status of corn in field 1 for 3 days) and provide robot status 
feedback to the farm manager. The Supervisor process would be hosted on the trac-
tor, and would relay messages from the Coordinator to manage lower-level process. 
While there was no reported implementation in Blackmore et al. (2002), the thought 
behind the architecture specifically for a tractor was useful and similar structures are 
observed in later architectures for intelligent agricultural machines.
Torrie et  al. (2002) described the Joint Architecture for Unmanned Ground 
Systems (JAUGS) Domain Model, which was in active development at that time, 
and highlighted some implementations of JAUGS in agriculture, including John 
Deere’s Autonomous Orchard Tractor and Autonomous Gator. Torrie et al. stated 
that JAUGS was primarily a standard messaging architecture to enable components 
to communicate to one another in a standard manner. Thus, as long as different com-
ponents (i.e., controllers, user interfaces, and sensors) comply with the standard, they 
are able to communicate without problems.
Later, JAUGS was changed to JAUS to be more generally applied to all types 
of unmanned vehicles. In 2005, JAUS transitioned to be a Society of Automotive 
Engineers standard developed under its aerospace standards division. Rowe and 
Wagner (2008) provided a clear description of the JAUS standard. The standard 
has two parts, the domain model that describes the goals for JAUS and the refer-
ence architecture that specifies an architecture framework, a message format, and a 
standard message set. They described how they used JAUS in an implementation that 
was their organization’s entry into the DARPA 2007 Urban Challenge.
The Robotics Operating System (ROS; Open Source Robotics Foundation) is an 
open-source robotic operating system developed at the messaging layer to provide an 
interface for passing messages between processes running on different host comput-
ing platforms that make up the computer hardware architecture of a robot. ROS also 
provides a broad set of libraries and tools useful for robotics development. These 
resources have grown out of the experience of the ROS community. Libraries include 
(1) standard robot message definitions, (2) the transform library for managing coor-
dinate transform data, (3) a robot description language for describing and modeling 
a robot, (4) means for collecting diagnostics about the state of the robot, and (5) 
packages for common robotics problem such as pose estimation, localization, and 
mobile navigation. One tool is for 3D visualization of sensor data types and another 
for developing graphical interfaces for a robot. ROS also includes integration with 
other open-source projects, including the robot simulator, Gazebo, the well-known 
computer vision library, OpenCV, pointcloudlibrary—for processing 3D data and 
depth images, and the motion planning library, MoveIt! (Quigley et al., 2009; ROS.
org, 2015). While ROS is general and not specifically tailored to any specific applica-
tion, it does have applicability to intelligent agricultural machines and can be used as 
a part of larger system architectures for agricultural machines.
Jensen et  al. (2014) describe the development of a robotic software systems 
architecture called FroboMind intended to assist in the development of field 
robots for PA tasks (Figure 5.15). The authors make a case that, although there are 
  


---

164
Precision Agriculture Technology for Crop Farming
several examples of agricultural robots in the literature, the complexity of soft-
ware required for autonomous systems in agriculture makes it progressively dif-
ficult for individual research groups to make progress, and greater collaboration is 
needed. They propose that a software architecture designed for field robots doing 
PA tasks will enable field experiments and more efficient reuse of existing work 
across projects.
FroboMind has a four-part structure, which from lowest to highest level include 
operating system, middleware, architecture, and components. The Linux operating 
system Ubuntu was chosen because of its large distribution and long-term support. 
ROS was used for the middleware, the software that connects software components 
or mediates between software applications, to define the internal communication 
structure between processes.
The FroboMind architecture level consists of four modules, which are perception 
(consisting of sensing and processing submodules), decision making (consisting of 
mission planning and behavior), action (consisting of executing and controlling), and 
safety modules, all of which are encompassing the layered framework introduced 
at the beginning of this chapter. At the component level, the software components, 
written in C++ or Python, are implemented as ROS packages. FroboMind is open 
source and has been used in the development of several agricultural robots. It is not 
a hard real-time system, but its “soft” real-time performance appears to be sufficient 
for agricultural robotics applications. Jensen et al. (2014) observed relatively rapid 
External
Decision making
Action
Safety
Perception
Platform
executers
Implement
executers
Implement
controllers
Platform
controllers
Mission
description
HMI
Mission
planner
Monitors
Behaviors
Plans
Commands
Safety
Signals
Watchdog
Fault
diagnosis
Incident
handler
Data
Information
Knowledge
Implement
processing
Implement
feedback
Platform
feedback
Global
sensing
Local
sensing
Object
detection
Localization
and mapping
Platform
processing
Local
environment
Global
reference
Platform
Implement
Robot
Environment
Active
behavior
Decisions
Shared
knowledge
A priori
knowledge
FIGURE 5.15  The FroboMind architecture layer consists of perception, decision making, 
and action layers along with a separate safety module. (From Jensen, K. et al., 2014. Robotics, 
3:207–234. With permission.)
  


---

165
Intelligent Agricultural Machinery and Field Robots
development of a new application using FroboMind in an experiment. A high level of 
software reuse was observed across several robotic implementations.
Robotics software system architectures provide services that are needed for 
future intelligent agricultural machine behavior. For small field robots, a common 
limitation is the low work rate associated with them. To overcome this limitation, 
multiple robots will need to operate collaboratively to meet agricultural timeliness 
requirements. Such an application requiring multiple vehicle coordination will thus 
need a distributed software architecture such as that provided by ROS. ROS enables 
the development of systems consisting of a number of processes running on different 
hosts, and potentially on different robots. These processes communicate on a peer-
to-peer network and via wireless links such as IEEE 802.11.
With a multiple vehicle team focusing on completion of a field operation, vehicle 
coordination will be required. Thus, system architectures are needed to provide the 
middleware required for vehicle coordination. In this scheme, it is important that 
each robot can flexibly assume different roles. For example, one robot might need 
to become a follower of another robot, or next become a leader of all local follow-
ers, or be a follower of one robot and the leader of another. For this flexibility, the 
system architecture will need to provide the means for a role manager in each robot 
to assemble the correct processes and messages needed to act out the current role 
of that vehicle. To facilitate these interactions, publish–subscribe middleware can 
be used. This middleware enables processes to publish messages into the commu-
nication channel without directly sending them to specific receivers. Subscribers, 
or the receivers of messages, can filter the messages they need and ignore the rest 
(Matteucci, 2003). This capability, along with peer-to-peer networking, provides a 
kind of flexible network structure in which any robot can be a leader or follower 
and robots can come in and out of system, with an ongoing scheme for discovering 
which robots are available to complete the field operation and real-time knowledge 
of each robot’s progress. While there may be a process providing overall coordina-
tion of the completion of the field operation, work by individual robots can be carried 
out in a flexible manner. Additionally, remote procedure calls, as enabled in ROS, 
for example, enable one process to call a function in another process, which also is 
a powerful tool in distributed systems like those associated with mobile field robots.
In summary, robotic software system architectures provide the means for han-
dling complexity through well-defined processes and messaging, as well as higher-
level features, such as those described above. These architectures also promote 
reusability, which enables research and development teams to build on one another’s 
work and move toward more intelligence embedded into agricultural machines.
5.8  AUTONOMOUS VEHICLES AND FIELD ROBOTS
5.8.1  Small Field Robots in Research
Several examples of small field robots are covered in the literature. By studying the 
designs of these robots, insight can be gained into what machine forms might emerge 
as future field robots. Earlier agricultural field robots were typically designed for a 
specific purpose such as automated weeding or field data collection. More recently, 
  


---

166
Precision Agriculture Technology for Crop Farming
field robots have been designed for more general field operations. The following are 
some examples of field robots.
Blasco et al. (2002) describe the development in Spain of a robot for weed control 
with a high-voltage electrode that eliminated weeds through electrical discharges. 
The electrode end-effector was positioned to the location of the weed plant by the use 
of a HEXA parallel linkage structure. Most of the work focused on machine vision 
perception for locating plants in images. In similar work, Astrand and Baerveldt 
(2002) reported on a robot developed in Sweden for the purpose of mechanical 
weeding in sugar beet. The robot had the capability to navigate along crop rows with 
a machine vision sensor and to distinguish between crop plants and weeds.
Bak and Jakobsen (2004) described the development of a 4WS/4WD robot 
designed to sense and map weed populations in row crops. The robot was guided 
along crop rows with a machine vision perception system. The robot’s line tracking 
performance was reported. Bakker et al. (2010a,b) also reported on a small robot 
developed at Wageningen University in the Netherlands. A well-documented design 
process resulted in a 4WS/4WD robot powered by a 31.3-kW diesel engine and 
propelled by hydraulic transmission (Figure 5.16). The robot was designed to be a 
research platform for intrarow mechanical weeding for sugar beet. Development of 
a navigation controller for the robot was reported, but no work about weed detection 
and mechanical weeder control could be found.
The BoniRob is a field robot developed jointly by Hochscule Osnabrück, Germany 
and Amazone and Robert Bosch companies (Bangert et al., 2014; Figure 5.17). The 
BoniRob was developed for plant phenotyping, but is also a reusable platform for dif-
ferent application modules such as mechanical weed control and precision spraying. 
FIGURE 5.16  A weeding robot developed at Wageningen University. (From Bakker, T., 
J. Bontsema, and J. Müller. 2010a. Journal of Terramechanics, 47:63–73. With permission.)
  
