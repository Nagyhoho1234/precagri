# Pages 341-360

*Source: PA Technology for Crop Farming, pages 341-360*

327
State of the Art and Future Requirements
high-performance control algorithms, and fast and finely adjustable actuators allow 
for this, and will also be able to improve further:
•	 In-machine unit optimization relating to previously collected site-spe-
cific preinformation from parallel tracks. Site-specific information may 
even come from spatial soil data or from inclination maps (Bishop and 
McBratney, 2002). This information may be used to optimize cleaning at 
the sieves in combine harvesters or to empower soil separation from root 
crops more intensively or more smoothly.
•	 Besides locally diverse variations in crop quality and even with an increas-
ing working width, the quality of the harvested crops may differ more 
widely. Therefore, because of product as well as of cost reasons, selective 
harvesting and on-the-go division of low- and high-quality composition 
such as protein or starch would be an option.
•	 When harvesting under wet conditions, soil compaction is a major issue in 
environment protection. Optimized tires or rubber belt undercarriages are 
a first option.
•	 However, one limitation may be that overcollection of material in the hop-
per or tank in relation to an on-the-go operation measured by soil moisture 
value may be seen.
•	 Also, the continuing growth of harvesting technology might be questioned. 
Unmanned followers—all in smaller size—are able to increase the overall 
performance of an operator and may even be easily adapted to different 
operating conditions such as field size, field shape, topography, and others, 
but will still be under manual control.
10.5  MACHINERY MANAGEMENT
Cost-efficient utilization of farm machinery requires time-critical logistics to guar-
antee that any needed equipment with an appropriate performance will be at the 
right location at the right time with no breakdown. While this requirement has lower 
importance on family farms with widely seen overcapacities, it is a “knock-out crite-
rion” in large-scale farming as well as in a contractor work organization.
10.5.1  Route Planning
Specialized very high-priced machinery tends to be increasingly used in cooperation 
as well as in so-called machinery rings or in most cases worldwide, by contractors. 
But independent from the organization, the main target is “to fulfill the required 
task in the right time,” which is very difficult in areas with identical or very similar 
conditions.
A good example of this may be “planting of sugar beet,” as planting has to be 
done as early as possible to achieve a long growing period. Also, beet will gain 
highest yields only in the best soils, which are typically found in a narrow area. 
Furthermore, there is no point of ripeness, which means beets should be in the soil 
  


---

328
Precision Agriculture Technology for Crop Farming
as long as possible. From a farmer’s business point of view, beet should grow as long 
as there is no frost, but from the sugar mill point of view, the request is to start as 
early as possible with processing to arrive at a long processing time with lowest costs 
per sugar unit. In other words, in a certain region, planting should be completed on 
one day and consequently all operations during the growing season will fit the same 
requirement, whereas any delay in any operation will lead to a decrease in profit and/
or quality.
In similar operations, only very detailed route planning in agreement with all the 
involved farmers, including different pricing, will be successful (Figure 10.15).
Any mission depends on
•	 Available georeferenced field data with additional field metadata according 
to the required process or, if “unknown,” specific GNNS-based field inven-
tory and recording of field metadata. In both cases, the field traffic situation 
with road condition and restrictions is additionally required.
•	 Job schedule or flow diagram based on farmer’s time preference, field sizes, 
in-field conditions, field-to-field distances, road conditions, working time 
per day, and many others.
•	 Single or multiple job execution, including either groups of similar machin-
ery or the machine executing the leading task together with required trans-
port units and associated facilities.
Several systems are available and used for optimization with highest possible 
precision in two different ways:
Growing area recording
Harvesting logistics
Take away logistics
Position
Position
Positioning (location, time)
Factory
Soil%
quantity
Vehicle
Unloading
time
Loader n
Sequence
Approach/exit road
Sequence
Sequence
Location
Quantities
Vehicles
Time and date
Sequence
Location
Field size
Part ﬁeld size
Time and date
Location
Harvested area
Harvested quantity
Loader 1
Route n
Communication
Local radio
Package radio
Others
Fleet management
GIS/DB
Planning
management
Delivery strategy
Route 1
Field record
Field size
Area
Location of damp
Starting point
Approach/exit
Field road
Biolope
Harvester
FIGURE 10.15  Route planning in sugar beet production.
  


---

329
State of the Art and Future Requirements
•	 Operator-driven systems (contractor, cooperation, and large-scale farm) 
focusing on the optimized utilization of the available equipment to fulfill 
all required field tasks in a limited time with as little as possible idle time 
and minimized timeliness costs.
•	 Processing industry driven to keep the plant running, for example, in sugar 
beet, sugarcane, vegetables, starch potatoes, and others.
Also, route planning systems for combinable crops are of great importance fol-
lowing the maturing of small grains on strictly planned routes from south to north 
first and repeating this way for corn harvesting later in the northern hemisphere or 
vice versa in the southern one. Great attention has to be given to the end of the period 
as, often, weather conditions become insecure and fast changing.
10.5.2  Process Monitoring
Existing sensors in the machinery with GNSS receivers and telecommunication 
equipment together with GIS and on-screen software allow for centralized or decen-
tralized real-time monitoring of any mechanized field work. Thus, at any time, 
machinery settings as well as the work progress can be observed. With well-adapted 
actions it will be possible to
•	 Confirm the instantaneous work situation being in a good fit with its 
machinery performance to the required field task and with the workflow in 
comparison with the previous established work schedule.
•	 Discover possible/necessary improvements in the machinery settings to 
gain more work progress and possibly compensate for a certain work flow 
delay.
•	 Be aware of an earlier fulfillment of the ongoing field operation with con-
sequences to the work schedule of the day, the worker, or the engaged 
machinery.
•	 Detect and document any misuse or wrong use by time and location espe-
cially when untrained or less trustworthy workers are engaged.
Related to transportation tasks on rough field roads and/or heavy loaded public 
roads, the monitoring of multiple transportation units mainly during harvest of a 
huge amount of biomass (e.g., silage, sugarcane, and sugar beet) provide benefits as
•	 Transport capacity in number of units can be easily adapted to the required 
task.
•	 Unexpected traffic situations can be compensated for by altered navigation 
or to extended transportation units.
•	 Any idle time of the harvesting unit(s) may be eliminated to fulfill the field 
task within the scheduled time.
In summary, process monitoring of machinery used in a single task, or associated 
to clusters of similar machinery, or in combination with transport units, gains benefit 
  


---

330
Precision Agriculture Technology for Crop Farming
through reduced idle time in the whole process as well as in any of the connected 
units. Also, unexpected situations can be easily seen, action can be immediately 
taken, and the total work can be undertaken in conformity with the work target and 
work schedule.
10.5.3  System Control
While route planning and process monitoring focus on “what should be done” and 
“what happens,” system control focuses on “how it should be done.” System control 
mainly concentrates on harvesting with a (large) fleet of harvesters, grain carts in 
the field, and a fleet of transport units. The most critical challenges occur while 
changing from one field or one harvest area to another. While the harvest has to be 
finished in a way so as not to run the whole fleet to an abrupt stop, the movement of 
the equipment has to be initiated and the harvesting of new fields has to be prepared 
and started in a way that the nonproductive time of all the equipment is minimized.
Still, this type of fleet management rests upon well-experienced human skills, but 
increasingly fundamental research and simulation is on-the-go and will soon come 
to the field level.
10.5.4  Remote Service
This section looks mainly at the machinery itself. Machinery manufacturers in par-
ticular show a very high interest in any solutions to problems or feedback with regard 
to their products. This can be achieved, first, by gathering field-level data according 
to a certain technology for further improvement and development, and second, by 
providing maintenance proactive services and repair, to avoid breakdown and idle 
time. The system approach is based on permanent or intermittent machinery data 
acquisition and transmission to a centralized database with access for manufactur-
ers, dealers, service providers, and also contractors and/or farmers (Figure 10.16).
A system such as that described above is required by advanced engineering at the 
manufacturer’s level as well as by service providers, as comprehensive and realistic 
field use data have not been available to
•	 Discover weak structure or design points in machines
•	 Provide the settings under different conditions
•	 Monitor different loads at specific in-machinery locations
•	 Analyze running time and load spectra
•	 Create more advanced maintenance information material and service 
instructions
•	 Develop improved and field-level designed replacement technology
On the other hand, farmers have some constraints when it comes to offering their 
process data to manufacturers, gaining no individual benefit and also considering 
data security concerns. Even when this system seems to be rewarding to all engaged 
parties, it is very difficult to bring it to the farm level with the required broad accep-
tance. There may be two steps to going forward.
  


---

331
State of the Art and Future Requirements
10.5.4.1  Service Hiring
If users are utilizing the machinery permanently at its maximum performance and 
are sure to have immediate service and/or repair after a breakdown, they may go into 
a special service lease contract. In this case, data are part of the contract and have 
to be transferred to the database without any restrictions. The disposition of the data 
will also be defined in the contract.
10.5.4.2  Machinery Hiring
Contractors may hire machinery mainly to get the most advanced technology and to 
avoid unexpected breakdowns through aging or wearing out. In the fulfillment of a 
contracted guaranteed operational readiness, data become part of the contract and 
can be obtained by the manufacturer or service provider to the extent and density 
required.
10.5.4.3  All-in-All
Only optimized machinery management guarantees the fulfillment of any task 
within time limits and with the required precision. As farmers predominantly tend 
to avoid risk, they often have overcapacities together with long years of experience in 
organization and utilization of the owned machinery. In contrast, contractors aim to 
get maximum performance out of their technology and normally operate with fleets 
of machines or integrated machinery systems. Besides long-term contracted clients, 
new clients with no historic information have to be served. Well-engineered manage-
ment tools are able to support, at the field level:
•	 Route planning with included optimization algorithms to fulfill any required 
task at the right place and right time with the required performance. More 
Information source oﬀered to diﬀerent users by agreement
Forms
Records
Internal information
External information
Dealer
Service technician
Machinery data
Manufacturer
service
data base
Phone calls
FIGURE 10.16  Remote service system with manufacturer service database. (Largely 
modified from Ahrends, O. 2003. Das Serviceformular—Ganzheitliche Umsetzung im 
Unternehmen. In: Eine gesamtheitliche Teleservice-Lösung für die Landmaschinenbranche, 
Kapitel 4: 39–53, CD-ROM, ISBN 3-00-011832-2. With permission.)
  


---

332
Precision Agriculture Technology for Crop Farming
specialized tools either assist contractors or concentrate more on the pro-
cessing industry, for example, in sugarcane processing, to keep the plant 
running.
•	 Real-time process monitoring to be well informed about ongoing tasks, 
to look into the machinery with adjusted settings, to be able to activate 
improvements through different communication systems.
Additional tools may be seen in research and testing related to optimized system 
control in interconnected tasks, for example, with harvesting and transport vehi-
cles. Different targets from minimized idle times, maximized task performance, 
and reduced soil compaction through cost minimization in virtual land consolida-
tion systems (transborder farming) can be observed. Those activities will gain more 
attention in emerging autonomous field operation systems.
Also, remote service systems can be seen in this context. Mainly driven by 
manufacturers, less breakdown time might be expected with faster and improved 
service and repair. Furthermore, field-level experience will lead to improved 
machinery design to better adjust next-generation developments to the needs of 
the farmer.
Machinery management was often not identified as an important section within 
precision farming. But as farm sizes, machinery sizes, and machinery performance 
grow, requirements in this area are increasing.
10.6  LABOR MANAGEMENT
Whatever is accomplished or will be accomplished in precision farming is related to 
labor, which means human beings. But human beings have different abilities, educa-
tion, and knowledge; they differ in age; they have different motivations; and what-
ever work they are doing, in time they get tired. On the other hand, precision farming 
means doing everything more precisely, even with the differences in human beings 
and even when human beings get tired. Precise work therefore calls for improved 
tools and more automation.
10.6.1  Tools and Implements
Worldwide, farms of less than 1 ha account for 72% and larger farms between 1 and 
2 ha account for 12% of all agricultural operations. Together, these 84% of all farms 
control only 12% of all agricultural land (Big Picture Agriculture, 2014) and culti-
vate the land mainly by hand and/or using animals. As in highly mechanized regions 
with highly sophisticated implements for precise work, better adapted tools could 
lead to more precise work under these conditions as well. The following examples 
may focus on tasks for plant production:
•	 A wheel-guided plow allows for precise working depth in comparison to 
plow draw bars carried on animal shoulders.
•	 Seeding with wheel-driven metering devices guarantees uniformly distrib-
uted seeds compared to hand spread seeding.
  


---

333
State of the Art and Future Requirements
•	 Fertilizing with any equipment driven by a wheel with material-adjusted 
dosing facilities minimizes fertilizer input with uniform distribution.
•	 Plant protection with hand-operated backpack sprayers will apply chemi-
cals more precisely than hand-powdering.
•	 Finger knife mowers cut laterally more precisely than reaping hooks.
•	 Rotating mechanical threshing devices achieve better grain separation than 
flails.
Besides more precise work, all of these examples offer higher performance and 
often reduce failures, losses, and workload.
10.6.2  Guidance Systems
Modern agriculture is dominated by self-propelled machines such as tractors with 
implements, combine harvesters, and sprayers. All of them allow higher speeds, 
increased working width, and higher performance with more engine power. But they 
all have to be guided by drivers, often through long days as well as at night, in dust, 
fog, and often in very slippery soil surface conditions. So, any type of automation in 
guidance is very welcome to lighten the load for human beings and to allow a con-
stant output of steering accuracy through a full working day. Available systems used 
on the farm level depend on the working situation (Table 10.7).
10.6.2.1  Mechanical Systems
Furrow guidance evolved first. Besides unsuccessful work with plows to increase 
working speed, the main focus was given to tractor rear-mounted interrow cultivators 
TABLE 10.7
Guidance Systems
Sensing Type
System
Machinery
Acceptance at Field Level
Mechanical 
sensors
Furrow guidance
Plow
Interrow cultivator
No
Row guidance
Maize choppers
Sugar beet harvesters
More than 80%
Optical 
sensors
Camera row guidance
Tractor
Interrow cultivator
Less, mainly in special 
crops and in horticulture
Laser edge guidance
Combine harvester
More than 80% of large 
harvesters
GNSS 
systems
Parallel swathing
Tractor–implement combination
Add-on
Steering assistance
Tractor–implement combination
Self-propelled harvesters
Add-on
Auto-steering
Tractor–implement combination
Self-propelled harvesters
High
Auto-steering and 
headland management
Tractor with mounted (front, 
rear) or trailed implements
Low
  


---

334
Precision Agriculture Technology for Crop Farming
to dispense with the cultivator guide. During planting, a v-shaped plate or a mole-
blade established, in a simple way, the guidance furrow; a guidance plate at the inter-
row cultivator followed and did a good job if there was no disturbance of the guiding 
furrow by rain, soil movement, etc. As no high-quality guidance was possible at all 
and upcoming tool carriers with interaxle-mounted cultivators could be used by the 
driver alone, furrow guidance systems never gained acceptance at the field level.
While in-field established furrows never guarantee robust conditions, strong-stem 
plants such as maize can do this. So, with a well-adjusted sensor, application guid-
ance of harvesters along the rows became possible and offered freedom to the driver 
for either more supervision of the technique, for improving the work quality or to 
allow more accurate control of the material delivery into a parallel transport unit. 
A very high acceptance of this guidance system describes the benefit of both, the 
precise work with the higher performance of the harvester and the optimized loading 
of transport units.
10.6.2.2  Optical Systems
Camera-based systems still suffer as highly precise guidance is difficult in creating 
a robust centerline from one or more parallel crop rows independent from wind dis-
turbances in higher crops, by differences in the growth habitat, or by deficiencies in 
one or all the rows. Furthermore, changing illumination caused by the altitude of the 
sun as well as shadows, dust, and fog may create problems.
Laser-based edge guidance in combine harvesters is well accepted on the field 
level. The main reasons from a labor point of view may be seen in fast and simple 
oversteering in special situations or in laying crops, and in more freedom for accu-
rate control of the increasing complexity and increase in size of modern combine 
harvesters.
10.6.2.3  Satellite Systems
Today, GNNS-based guidance systems show a fast rising adoption rate due to their 
high accuracy independent from field conditions, time of day, and other influences. 
Besides direct integration into new machinery, many retrofitting systems are avail-
able and well accepted mainly in tractors. In-field usage is focused on parallel track-
ing following an A–B line in a linear or nonlinear shape. The overall usage in the 
field can be seen in three different types:
•	 Driver-assisted use refers to parallel tracking along linear A–B lines 
whereas unshaped areas as well as headlands are manually guided.
•	 Auto-steering means parallel tracking all over the field but not at the 
headlands.
•	 Extended auto-steering integrates headland management systems. Until now 
it is restricted to U-turns but can include down (up) shift, hitch, and hydrau-
lic functions and power-take-off (PTO) engagement, and disengagement.
10.6.2.4  Overall Assessment
Today, the utilization of guidance systems is the most applied precision farming 
technology worldwide. Also, it might be expected that this trend will continue, very 
  


---

335
State of the Art and Future Requirements
soon covering all larger tractors and all self-propelled agricultural machinery. Also, 
the trend to GNNS-based systems will continue.
From a labor point of view, all available systems offer secure handling with sim-
ple actuation and manual oversteering. Huge benefits may be seen in a formidable 
reduction of workload and a corresponding increase in comfort.
But headland management systems in small- and medium-scale farming systems 
with tractor–implement combinations are still challenging. More simplified systems 
should be used whenever possible to reduce the risk of accidents and damage when 
turning. However, manual management might be welcome in the field to break the 
monotony of auto-steering in long fields with less variations and low monitor and 
control requests.
10.6.3  Leader–Follower Systems
Auto-steering opens the door to driverless vehicles, at least inside fields, if a certain 
kind of observation and fast time intervention is possible. In a first and simple solu-
tion, this can be realized in a system where a manned leading vehicle is either fol-
lowed by or following an unmanned one (Figure 10.17).
There may be two different solutions:
•	 The follower is of the same type. Through wireless communication, it takes 
over all settings from the leader. It may also be monitored in the reverse 
way by the leading driver who would also be able to immediately stop the 
follower in the event something went wrong.
•	 The follower is of a different type with a different duty such as a chaser bin 
working together with the combine and the transport unit. In this case, it is 
simple to call the follower to the best position, overloading in parallel pass. 
Later, the follower may go autonomously to the storage unit to unload and 
FIGURE 10.17  Visionary leader–follower system for consecutive tillage and seeding where 
the leader carries out the most challenging task.
  


---

336
Precision Agriculture Technology for Crop Farming
be waiting for the next call. Again, the leading driver takes care of the fol-
lower, but as distances will be larger, unexpected disturbances may occur 
with unforeseeable situations.
In comparison, a leader–follower system of identical type might be simpler, but 
has not been realized so far as
•	 Moving vehicles must have a driver on-board by the Vienna Agreement 
Law from 1948.
•	 Secure communication links do not exist (spies, hackers, etc.).
•	 Typical agricultural machinery is of high mass and of high power, so any 
uncontrollable situations would be hazardous especially when close to pub-
lic roads or urban locations.
•	 Instead of less trained drivers on auto-steered vehicles, well-trained high-
cost specialists would be required.
10.6.4  Field Robots
Leader–follower systems would be able to reduce the labor requirement at the field 
level by about 50% for one follower and more for multiple followers. The use of field 
robots could reduce the labor requirement to 10%–20% of the nonrobotic situation 
depending on the required service and field monitoring tasks and the number of 
robots. But nevertheless, field robots are moving vehicles and may not be allowed by 
law. Even if laws and regulations change, two more questions will arise:
•	 Who wants to take over the overall responsibility of running large and massive 
autonomous vehicles at the field level with more or less no human attendants?
•	 What might be the most appropriate target when only small autonomous 
vehicles are the solution for the mechanization of tomorrow?
From this point of view, a very clear answer can only focus on the circumstances 
related to the required operations in different fields (Tables 10.8 and 10.9).
Assuming that all of the most important pros and cons are considered, a threefold 
answer or prospect may be derived:
•	 There is no expectation to use large and massive autonomous field robots in 
the near future mainly owing to safety and responsibility reasons.
•	 Small autonomous field robots do not fit the high power requirements and 
also cannot carry large amounts.
•	 Small autonomous field robots equipped with specialized sensor applica-
tions or with very specific application tools requiring only easy-to-transport 
enhancements may be the first accepted solution at the field level.
10.6.4.1  All-in-All
Labor management is one of the most important activities in any business, including 
agriculture. Besides reduction in time consumption and in workload, more precise 
  


---

337
State of the Art and Future Requirements
TABLE 10.9
Small Autonomous Field Robots with Pros and Cons to the Required Tasks
Task
Pros
Cons
Tillage
Reduced soil compaction
Most site-specific adaption in variable 
tillage effects
Minimized headland need
Minimized timeliness costs by 
prepreparation
Required power increases mass of the 
vehicle
Less overall capacity
Management and maintenance of 
“herds” asks for highly qualified people
Seeding and 
planting
Enlarged working time 24 h/day
Minimized headland need
Less payload required
No auto-refilling in small fields required
Less overall capacity
Management and maintenance of 
“herds” asks for highly qualified people
“Herd supply” in refilling is challenging
Application of 
fertilizers and 
chemicals
Enlarged working time 24 h/day
Minimized headland need
No auto-refilling in small fields required
Less overall capacity
Management and maintenance of 
“herds” asks for highly qualified people
“Herd supply” in refilling is challenging
Harvesting
Extended working time related to crop 
and soil conditions
Minimized headland need
Possible selective harvesting in 
low-mass row crops
Less overall capacity
Management and maintenance of 
“herds” asks for highly qualified people
Auto-unload is challenging
TABLE 10.8
Large Autonomous Field Robots with Pros and Cons to the Required Tasks
Task
Pros
Cons
Tillage
Increased working time 24 h/day
Immediately preparing field 
conditions to directly following 
seeding or planting
No timeliness costs and minimized 
weather influences
Potential hazardous incidents
Reduced site-specific interactions
Relatively high soil compaction
Large headland for trouble-free turnings
Possible high timeliness costs through 
rainfall-stopped prepreparation
Seeding and 
planting
Increased working time 24 h/day
Potential hazardous incidents
Reduced site-specific interactions
Auto-refilling is challenging
Application of 
fertilizers and 
chemicals
Extended working time related to 
best wind and humidity conditions
No exposure of operator to 
chemical agents
Potential hazardous incidents by vehicle 
or by agents
Reduced site-specific interactions
Auto-refilling is challenging
Harvesting
Extended working time related to 
crop and soil conditions
Potential hazardous incidents
Reduced site-specific interactions in 
laying crops
Auto-unload is challenging
  


---

338
Precision Agriculture Technology for Crop Farming
task fulfillment at the field level is challenging for sustainable land use in future. In 
this way:
•	 Auto-guidance in whatever shape is the most promising technology in labor 
management and will increase in numbers with nearly no restrictions.
•	 An increase in productivity may be seen in the use of leader–follower sys-
tems enabling agricultural equipment of smaller size.
•	 Small autonomous field robots may first come to the field level in field 
scouting, monitoring, and in conducting very specific treatments at the 
plant level.
In the future, miniaturization will continue and bring field robots to flowering 
plants and finally to larger-stem-sized plants (Figure 10.18).
10.7  FUTURE REQUIREMENTS
After more than 20 years of precision farming, the utilization at the farm level is 
still small compared to the huge potential in today’s information-based land use 
(Auernhammer, 2011). While larger farms and farms with partial or major usage of 
contractor work progress, smaller and mid-sized farms are having problems in the 
switchover from familiar mechanical machinery to electronics-controlled equipment 
Robotics in
agricultural farms
Medium and Large
Robots (2015)*
Mini-Robots
(2015)
Micro-Robots
(2020)
Nano-Robots
(2030)
Are working within the
plant to improve health
Expected to be
at farm level
Are working at the plant
to improve health and
growth
Are working around
plants from seed to
harvest or in front of
heavy self-driven units
Are working as half or
fully autonomous
machine systems at
scalable productivity
Future vision
First ideas and
applications known
Singular solutions exist;
handling of large
masses in short time is
limited
Technology available;
first applications as
leader–follower systems
in research (e.g., FENDT
guide)
FIGURE 10.18  Expected field-robot development and usage in agriculture. (Adapted 
from Auernhammer, H. 2011. Twenty years of precision agriculture—More questions than 
answers? In ACPA2011, The 4th Asian Conference on Precision Agriculture, July 4–7, 2011, 
Tokachi Plaza, Obihiro, Hokkaido, Japan, CD-ROM, Keynote No. 4: 1–6.)
  


---

339
State of the Art and Future Requirements
owing to the need for additional investments and specific knowledge, plus a certain 
mistrust of data acquisition, data storage, information management, and communi-
cation (Tey and Brindal, 2012).
Another reason may be in the transition of precision farming to the farm level. 
From both the research and the advisory angle, fertilization in site-specific farm-
ing only gained dominance with the expectation of making everything simpler, eas-
ier, and more profitable. As this happened when basic nutrients were addressed, it 
opened more questions than answers in nitrogen application measures. In this case, 
no answer or sometimes too many answers were available with regard to the best 
nutrition management:
•	 How should the most beneficial yield maps be established?
•	 How should management zones be defined?
•	 Should more nitrogen be used at the more fertile zones or should the oppo-
site occur?
•	 Should on-the-go growth sensors and straightforward online control of the 
spreader follow integrated algorithms only?
•	 Do yield map-based measures influence plant protection?
•	 What is the overall value of year-by-year yield mapping?
There are many other open questions with no reliable, unreliable, or more philo-
sophical answers. In other words, farmers, and in particular pioneering farmers, still 
stand alone and lose interest, motivation, and enthusiasm.
10.7.1  Big Data Challenge
Any type of site-specific farming means “information-driven farming.” Farming in 
this context means data generation, data exploration, data modeling, and, finally, 
data-based operation control (Nash et al., 2009). In other words, precision farming 
approaches the big data challenge, and earlier precision farming models as seen in 
Figure 10.8 together with the above-defined situation “farmer left alone” approach 
the model of tomorrow (Figure 10.19).
Data of field operations will soon go to the cloud. Web services will then need to 
ensure that required data explorations or data modeling always use the newest, most 
advanced, and well-tested scientific algorithms. Farm management itself will evolve 
to the use of apps with twofold aims:
•	 Any financial data will still reside at the farm management system remain-
ing as safe and limited-accessibility information.
•	 Field operation measures derived from big data will go in a timely manner 
from the cloud to in-field precision farming technology, and in parallel for 
safe documentation to the farm management system.
But all this will only become a reality in the future if big data in the cloud may 
be stored and handled in a highly secure way with farm-given access permission and 
with contractual and financial agreements to any data user.
  


---

340
Precision Agriculture Technology for Crop Farming
10.7.2  Models
In today’s precision farming practice, existing models are mainly used, evaluated, 
and approved under homogeneous conditions in conventional farming systems. 
In the future, there is a big need for well-adapted new models related to the inho-
mogeneities of different farming types, given farm situations, farm-related rules and 
laws, and other factors (Table 10.10).
All these models may also be more detailed and subdivided into very specific 
farming systems. Feedback of any information on human overcontrol during opera-
tions or other influences or unexpected occasions into the cloud is essential. This 
allows for learning processes with more and better adjustments to the real world.
10.7.3  Automation
While site-specific farming suffers at small- and mid-sized farms in contrast to the 
overwhelming acceptance of guidance systems also in these farm types, farmers 
demonstrate a preference for more and higher automation. In future, auto-steering 
will be an internal application in tractors and self-propelled machines, and auto-
mation will integrate the whole tractor–implement combination. Control will move 
from the tractor to the implement in tractor implement management (TIM), as imple-
ments do the job, know the best conditions, and tell the tractor to react in a well-
adapted manner. This will become possible if
•	 Communication between tractor and implement follows well-accepted stan-
dards open to any manufacturer, and specifically to small- and medium-sized 
producers. Safety control is a must; in this case to clearly avoid inappropriate 
breakdowns and also to allow dedicated maintenance and repair.
Expert knowledge
Soil map
Yield
Weather Soil nutrients Seeding
planting
Soil
Water
Solid/liquid
manure
Fertilization
Plant protection
Web-services (Apps)
Farm and labor
management
Extension service
Bookkeeping
service
Farm management
service
Soil service
Weather service
Other services
Application service
Process data
service
Fleet management
service (logistics)
Mineral
fertilizer
ISOBUS
Remote sensing
Location sensing
“Big data”
Clay
Loam
Sand
FIGURE 10.19  Cloud-based big data in precision cloud farming.
  


---

341
State of the Art and Future Requirements
•	 Communication between tractor and implement relays in the response of 
a so-called full-liner, where both machines come from the same manufac-
turer. Safety and responsibility in this solution will be clearly defined.
Tractor and implement(s) may then be seen as an integrated self-propelled unit. 
Adjusted settings given from implements to the tractor will be stop and go, left–right 
steering, forward speed adoption, PTO-revolution adjustment, hitch position chang-
ing, and flow control at auxiliary hydraulic valves.
Automation may also spread across field machinery, including cloud settings 
into the loop either related to a task operation or in real time during job execution. 
Automation in this case will evolve to the Internet of agricultural utilities.
10.7.4  Sustainability
As precision farming in whatever shape, type, and application is used at the farm 
level, it is always interacting with land and nature. But more often, it is primarily 
used to increase profit, accepting negative or even harmful and long-lasting impacts 
on nature, such as overfertilization with increased leaching, wasting of scarcely 
available water, and reducing number of crops in the rotation; or, far worse, going 
into monoculture crops.
TABLE 10.10
Models in a Big Data Environment
Model
Related to
Main Influences
Nutrient balance
Application in only 
one operation
Yield map, soil map, soil nutrient map, cultivated 
variety, expected rainfall, etc.
Nutrient 
optimization
Multiapplication in 
multiple operations
Yield map, soil map, soil nutrient map, cultivated 
variety, expected rainfall, economic evaluation, etc.
Irrigation
Dry land farming
Soil type, inclination, cultivated variety, crop status, 
weather data, etc.
Soil fertility
Humus
Crop rotation, soil type, climate parameters, 
topography, tillage regime, working depth and 
working intensity, humus enrichment target, etc.
Soil compaction
Large-scale machinery 
usage
Type of machinery, soil moisture, tires and tire 
inflation, path planning, yields, yield moisture, etc.
Task quality
Contractor work and 
nonfamily workers
Task order, task documentation, settings, on-the-go 
measured task parameters, worker identification, etc.
Field size 
optimization
Transborder farming
Crop rotation, soil map, soil nutrient map, 
topography, yield targets, roads and logistics, etc.
Organic farming
Organic farming
Crop rotation, humus content, infiltration, distance to 
conventional field plots, etc.
Hillside farming
Upland farming
Topography, plot length, tillage system, crop rotation, 
residual coverage
Consumer-focused 
farming
Good agricultural 
practice
Data availability and compatibility along the food 
chain
  


---

342
Precision Agriculture Technology for Crop Farming
For tomorrow, whatever term will be used instead of the well-known term of 
today, precision farming should be more than profit driven; it should move to sustain-
able agriculture in the right manner. Therefore, besides the dominating economic 
prospects and expectations, the ecological and the social implications should also be 
integrated targets:
•	 First of all, site-specific data in detail as well as from history should be part 
of any model and field operation.
•	 Major attention should also be given to crop rotation, including cover crops 
and their positive effects on soil fertility, plant growth and reduction, and 
suppression of weeds, plant diseases, and insects.
•	 Under more arid climate conditions, irrigation should focus on minimum 
consumption of water together with the most adapted plant varieties, 
whereas under more humid conditions, the reduction of soil compaction 
and soil erosion should be the dominant target.
•	 In all plant protection systems, the use of chemicals should be reduced or 
even eliminated, creating systems with physical weed control and with 
spatial or single plant-related highly specified plant protection measures or 
organic agents.
•	 Finally, most crop production will go in some way or another to the con-
sumer. Traceability creates trust in the produce and allows secure seek-
backs when problems occur.
With all these facets, it is clear that PA means more than site-specific application. 
PA means sustainable agriculture with no equivalent alternative in either conven-
tional or in organic farming systems.
REFERENCES
Ahrends, O. 2003. Das Serviceformular—Ganzheitliche Umsetzung im Unternehmen. In: 
Eine gesamtheitliche Teleservice-Lösung für die Landmaschinenbranche, Kapitel 4: 
39–53, CD-ROM (ISBN 3-00-011832-2).
Auernhammer, H. 1989. The German Standard for Electronical Tractor Implement Data 
Communication. In Sagaspe, J.P. and A. Villeger (Eds.), AGROTIQUE 89, Proceedings 
of the Second International Conference, September 26–28, 1989, Bordeaux, France, pp. 
395–402 (ISBN 2-87717-012-8).
Auernhammer, H., Ed. 1994. GPS in agriculture. Computers and Electronics in Agriculture, 
11, No. 1, Special Issue (ISSN 0168-1699).
Auernhammer, H. 1999. Precision farming for the site-specific fertilization. Zeitschrift für 
Agrarinformatik, 3:58–67.
Auernhammer, H. 2011. Twenty years of precision agriculture—More questions than answers? 
In ACPA2011, The 4th Asian Conference on Precision Agriculture, July 4–7, 2011, 
Tokachi Plaza, Obihiro, Hokkaido, Japan, CD-ROM, Keynote No. 4: 1–6.
Auernhammer, H., M. Demmel, F.X. Maidl, U. Schmidhalter, T. Schneider, and P. Wagner. 
1999. An on-farm communication system for precision farming with nitrogen real-time 
application. ASAE St. Joseph, MI, USA, Paper No. 991150 (http://mediatum.ub.tum.
de/?ID=1238205).
Auernhammer, H. and J. Frisch, Eds. 1993. Landwirtschaftliches BUS-System LBS 
(Agricultural BUS-System LBS). KTBL-Schriftenvertrieb im Landwirtschaftsverlag 
  


---

343
State of the Art and Future Requirements
GmbH, Münster-Hiltrup, Germany, Arbeitspapier 196 (ISBN 3-7843-1841-X, http://
mediatum.ub.tum.de/?id=683691).
Auernhammer, H. and T. Muhr. 1991. GPS in a basic rule for environment protection in agri-
culture. In Proceedings of the 1991 Symposium “Automated Agriculture for the 21st 
Century”, December 16–17, 1991, Chicago, Illinois, USA, ASAE St. Joseph, MI, USA, 
pp. 394–402 (ISBN 0-92935-521-0).
Auernhammer, H. and J.K. Schueller. 1999. Precision agriculture. In CIGR-Handbook of 
Agricultural Engineering. Vol. III: Plant Production Engineering. ASAE St. Joseph, 
MI, USA, pp. 598–616.
Big Picture Agriculture. 2014. Statistics on Global Family Farm Size—Shares of Farms, By 
Land Size Class. Available at http://www.bigpictureagriculture.com/category/farm-sta-
tistics, accessed on January 27, 2015.
Bishop, T.F.A. and A.B. McBratney. 2002. Creating field extent digital elevation models for 
precision agriculture. Precision Agriculture, 3:37–46.
Bongiovanni, R. and J. Lowenberg-Deboer. 2004. Precision agriculture and sustainability. 
Precision Agriculture, 5:359–387.
BOSCH. 1987. CAN—Controller Area Network. Stuttgart, Germany.
Daberkow, S.G. and W.D. McBride. 2003. Farm and operator characteristics affecting the 
awareness and adoption of precision agriculture technologies in the US. Precision 
Agriculture, 4:163–177.
Demmel, M. 2007. Mass flow and yield measurements in harvesting machines. In Landtechnik, 
62 SH: 270–271.
Demmel, M. 2013. Site-specific recording of yields. In Heege, H.J. (Ed.), Precision in Crop 
Farming. Springer, Berlin, Germany, pp. 314–329.
Demmel, M., H. Auernhammer, G. Kormann, and M. Peterreins. 1999. First results of investi-
gations with narrow row equal space planting of corn for silage. ASAE St. Joseph, MI, 
USA, Paper No. 997051 (http://mediatum.ub.tum.de/?ID=1238206).
Demmel, M., R. Brandhuber, and R. Geischeder. 2008. Effects of heavy agricultural machines 
for sugar beet harvesting on soil physical properties. ASABE St. Joseph, MI, USA, 
Paper No. 084719.
Demmel, M., R. Brandhuber, and H. Kirchmeier. 2012a. Strip Tillage for corn and sugar 
beet—results of a three year investigation on three locations. CIGR/AgEng Conference, 
July 6–10, 2012, Barcelona, Spain, Paper No. 1990.
Demmel M., R. Brandhuber, H. Kirchmeier, M. Mueller, and M. Marx. 2012b. Controlled 
traffic farming in Germany—Technical and organizational realization and first results. 
CIGR/AgEng Conference, July 6–10, 2012, Barcelona, Spain, Paper No. 1987.
Demmel, M., S. Kupke, R. Brandhuber, B. Blumental, M. Marx, A. Kellermann, and M. 
Mueller. 2014. Drip irrigation for potatoes in rain fed agriculture—Evaluation of drip 
tape/drip line position and irrigation control strategies. AgEng Conference, July 6–10, 
2014, Zurich, Switzerland, Paper No. C0174.
DIN 9684/2-5 1997. Landmaschinen und Traktoren—Schnittstellen zur Signalübertragung. 
Beuth Verlag, Berlin.
dlz Spezial 1990. Elektronik für Profis (A publication of the research and development pro-
gram “Introduction of Electronics into Farm Field Work”). Landwirtschafts Verlag, 
München, Germany (ISSN 0340-787X, http://mediatum.ub.tum.de/?id=683796).
Ehlert, D. 2002. Advanced throughput measurement in forage harvesters. Biosystems 
Engineering, 83:47–53.
Evans, R.G., J. LaRue, K.C. Stone, and B.C. King. 2013. Adoption of site-specific variable 
rate sprinkler irrigation. Publication from USDA-ARS/UNL Faculty. Paper No. 1245 
(http://digitalcommons.unl.edu/usdaarsfacpub/1245).
Friedman, S.P. 2005. Soil properties influencing apparent electrical conductivity: A review. 
Computers and Electronics in Agriculture, 46:45–70.
  


---

344
Precision Agriculture Technology for Crop Farming
Gorsek, E.J. 1983. Grain sensor using a piezoelectric element. United States Patent Application, 
US 4401909 A.
Göhlich, H. 1978. Pflanzenschutztechnik 1978. Landtechnik, 33:310–312.
Heiser, J. and W. Kobald. 1979. Einrichtung zur Hubwerksregelung. German Patent 
Application, DE 2731164 C2.
Hemmat, A. and V.I. Adamchuk. 2008. Sensor systems for measuring soil compaction: Review 
and analysis. Computers and Electronics in Agriculture, 63:89–103.
International Organization for Standardization. 2009. ISO 11783 Tractors and machinery for 
agriculture and forestry—Serial control and communications data network, Parts 1–14, 
Geneva, Switzerland.
Kruize, J.W., R.M. Robbemond, H. Scholten, J. Wolfert, and A.J.M. Beulens. 2013. Improving 
arable farm enterprise integration—Review of existing technologies and practices from 
a farmer’s perspective. Computers and Electronics in Agriculture, 96:75–89.
Ladoni, M., H.A. Bahrami, S.K. Alavipanah, and A.A. Norouzi. 2010. Estimating soil organic 
carbon from soil reflectance: A review. Precision Agriculture, 11:82–99.
Leithold, P. 2014. Use of YARA-N-Sensors. Personal information, September 19, 2014.
Luck, J.D., S.K. Pitla, R.S. Zandonadi, M.P. Sama, and S.A. Shearer. 2011. Estimating off-
rate pesticide application errors resulting from agricultural sprayer turning movements. 
Precision Agriculture, 12:534–545.
Lyle, G., B.A. Bryan, and B. Ostendorf. 2014. Post-processing methods to eliminate errone-
ous grain yield measurements: Review and directions for future development. Precision 
Agriculture, 15:377–402.
Maidl, F.-X., A. Spicker, and K.-J. Hülsbergen. 2014. Mit Sensoren Bestände besser führen? 
In LfL-Schriftenreihe Heft 7, Neue Techniken im Ackerbau, Hrsg.: G. Wendl. Bayerische 
Landesanstalt für Landwirtschaft, Freising, Germany, pp. 63–74 (ISSN 1611–4159).
Molin, J.P. and L.A. Menegatti. 2004. Field-testing of a sugar cane yield monitor in Brazil. 
ASABE St. Joseph, MI, USA, Paper No. 041099.
Nash, E., P. Korduan, and R. Bill. 2009. Applications of open geospatial web services preci-
sion agriculture: A review. Precision Agriculture, 10:546–560.
Nawi, N.M., G. Chen, and T. Jensen, 2014. In-field measurement and sampling technolo-
gies for monitoring quality in the sugarcane industry: A review. Precision Agriculture, 
15:684–703.
Noborio, K. 2001. Measurement of soil water content and electrical conductivity by 
time domain reflectometry: A review. Computers and Electronics in Agriculture, 
31:213–237.
O’Neal, M., J.R. Frankenberger, D.R. Ess, and J.M. Lowenberg-Deboer. 2004. Profitability of 
on-farm precipitation data for nitrogen management based on crop simulation. Precision 
Agriculture, 5:153–178.
Ostermeier, R. 2013. Data Fusion in einem mobilen landtechnischen BUS-System für die Real-
time Prozessführung in sensorgestützten Düngesystemen). Dissertation: Technische 
Universität München, Lehrstuhl für Agrarsystemtechnik, Freising-Weihenstephan, 
Germany (http://mediatum.ub.tum.de/?ID=1113617).
Peisl, S. 1993. Technische Entwicklung und verfahrenstechnische Einordnung eines Gerätes 
zur mobilen Herstellung von Mineraldüngermischungen mit variablen Nährstoffanteilen 
(Mehrkammerdüngerstreuer). Dissertation: Technische Universität München, Institut 
für Landtechnik, Freising-Weihenstephan, Germany (ISBN 3-7843-1908-4, http://
mediatum.ub.tum.de/?ID=984249).
Peisl, S., M. Estler, and H. Auernhammer. 1992. Direkteinspeisung von Pflanzenschutzmitteln—
Ein systemvergleich. PSP, 4:24–27.
Pérez-Ruiz, M., P. Gonzalez-de-Santos, A. Ribeiro, C. Fernandez-Quintanilla, A. Peruzzi, M. 
Vieri, S. Tomic, and J. Agüera. 2015. Highlights and preliminary results for autonomous 
crop protection. Computers and Electronics in Agriculture, 110:150–161.
  


---

345
State of the Art and Future Requirements
Reeves III, J.B. and J.S. Van Kessel. 2000. Near-infrared spectroscopic determination of 
carbon, total nitrogen, and ammonium-N in dairy manure. Journal of Dairy Science, 
83:1829–1836.
Reyns, P., B. Missotten, H. Ramon, and J. De Baerdemaeker. 2002. A review of combine sen-
sors for precision farming. Precision Agriculture, 3:169–182.
Ryder, J.P. and S. Victor. 1966. Electronic seed monitor. United States Patent Application, US 
3527928 A
Sankaran, S., A. Mishra, R. Ehsani, and C. Davis. 2010. A review of advanced techniques for 
detecting plant diseases. Computers and Electronics in Agriculture, 72:1–13.
Schueller, J.K. 2002. Advanced Mechanical and Mechatronic Engineering Technologies and 
their Potential Implementation on Mobile Agricultural Equipment. ASAE St. Joseph, 
MI, USA, Paper No. 021064.
Schueller, J.K., M.P. Mailander, and G.W. Krutz. 1985. Combine feedrate sensors. Transactions 
of the ASABE, 28:0002–0005.
Schueller, J.K., R.M. Slusher, and S.M. Morgan. 1986. An expert system with speech syn-
thesis for troubleshooting grain combine performance. Transactions of the ASABE, 
29:342–344.
Searcy, S.W., J.K. Schueller, Y.A. Bae, S.C. Borgelt, and B.A. Stout. 1989. Mapping of spa-
tially variable yield during grain combining. Transactions of the ASABE, 32:826–829.
Sinfield, J.V., D. Fagerman, and O. Colic. 2010. Evaluation of sensing technologies for on-
the-go detection of macro-nutrients in cultivated soils. Computers and Electronics in 
Agriculture, 70:1–18.
Slaughter, D.C., D.K. Giles, and D. Downey. 2008. Autonomous robotic weed control sys-
tems: A review. Computers and Electronics in Agriculture, 61:63–78.
Sommer, C. and H.-H. Voßhenrich. 2004. Soil cultivation and sowing. In KTBL (Ed.), 
Managementsystem für den ortsspezifischen Pflanzenbau. Verbundprojekt pre agro, 
Darmstadt, Germany, Chapter 4: 121–150, CD-ROM 43013 (http://www.preagro.de/
Veroeff/Liste.php3).
Steinberger, G. 2012. Methodische Untersuchungen zur Integration automatisch erfasster Prozess­
daten von mobilen Arbeitsmaschinen in ein Informationsmanagementsystem “Precision 
Farming”. Dissertation: Technische Universität München, Lehrstuhl für Agrarsystem­
technik, Freising-Weihenstephan, Germany (http://mediatum.ub.tum.de/?ID=1096419).
Stone, M.L. 2011. ISO 11783 Part 10 Task controller and management information 
­system  data  interchange. ASABE AET. http://www.shieldedpair.net/downloads/
ISO%2011783%20Part%2010.pdf
Stone, M.L., D.M. Kee, C.W. Formwalt, and R.K. Benneweis 1999. ISO 11783: An electronic 
communications protocol for agricultural equipment. ASAE St. Joseph, MI, USA.
Tey, Y.S. and M. Brindal. 2012. Factors influencing the adoption of precision agricultural tech-
nologies: A review for policy implications. Precision Agriculture, 13:713–730.
Thorp, K.R. and L.F. Tian. 2004. A review on remote sensing of weeds in agriculture. Precision 
Agriculture, 5:477–508.
UNESCO. 2007a. Summary of the Monograph. World Water Resources at the Beginning of the 
21st Century, Prepared in the framework of IHP UNESCO, 1999. www.espejo.unesco.
org.uy/summary/html, accessed on October 09, 2007.
UNESCO. 2007b. Water Use in the World: Present Situation/Future Needs, 2000. www.
unesco.org/science/waterday2000/water_use_in_the_world.htm, accessed on October 
09, 2007.
Vellidis, G. 2015. Irrigation sensor network. Personal communication on teaching material, 
January 14, 2015.
Vellidis, G., C.D. Perry, G.C. Rains, D.L. Thomas, N. Wells, and C.K. Kvien. 2003. 
Simulataneous assessment of cotton yield monitor. Applied Engineering in Agriculture, 
19:259–272.
  


---

346
Precision Agriculture Technology for Crop Farming
Weigert, G. 2006. Data Mining und Wissensentdeckung im Precision Farming-Entwicklung 
von ökonomisch optimierten Entscheidungsregeln zur kleinräumigen Stickstoff-
Ausbringung. 
Dissertation: 
Technische 
Universität 
München, 
Professur 
für 
Unternehmensforschung und Informationsmanagement, Freising-Weihenstephan, 
Germany (http://mediatum.ub.tum.de/?id=603736).
Zhang, C. and J.M. Kovacs. 2012. The application of small unmanned aerial systems for preci-
sion agriculture: A review. Precision Agriculture, 13:693–712.
  
