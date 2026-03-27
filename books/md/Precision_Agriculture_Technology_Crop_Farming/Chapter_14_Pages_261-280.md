# Pages 261-280

*Source: PA Technology for Crop Farming, pages 261-280*

247
Precision Agriculture in China
	
3.	Flexibility and portability of the system structure. The sensor and control-
ler can set up the communication network in many ways. The networking 
mode between the hand-held and vehicle-mounted can be transformed into 
each other. The transmission distances can be up to hundreds of meters, 
which realized the real-time, continuous measurements of crops in the field. 
Furthermore, it increased the flexibility of the detector installation.
	
4.	The independence of the sunlight measuring unit. A sensor node was 
selected to measure the sunlight, and then the whole network shared the 
sunlight value. Under the premise of measurement precision, this type of 
design greatly reduced the cost of the system.
	
5.	Friendly operation platform. Using a personal digital assistant (PAD) as the 
controller of the system, and developing a visual interface for data acquisi-
tion, it was convenient and user-friendly, and easy for further development.
The newly designed system increased the optical channels and realized measured 
crop spectral characteristics on-the-go and in real time after being installed on an 
onboard mechanical structure (Zhong et al., 2013). Figure 8.18 shows the field test in 
Shaanxi Province. The distribution of chlorophyll content of wheat detected by the 
new system is shown in Figure 8.19.
8.3  APPLICATION OF IoT IN AGRICULTURE
The IoT is defined by the Chinese Academy of Information and Communication 
Technology (CAICT) as follows: “Internet of Things is an expanded application and 
a network extension of a communication network and the Internet. It uses sensing 
technology and intelligent equipment to perceive and recognize the physical world, 
and communicate through a network to compute, process, and mine data. It can 
FIGURE 8.18  Field test of the vehicle-mounted crop detection system.
  


---

248
Precision Agriculture Technology for Crop Farming
exchange information and create seamless links between human–things or thing–
things, thus to realize real-time control, precise management and scientific decisions 
of the physical world.” Based on this definition, it is concluded that the IoT is an 
integration of the WSN, microelectromechanical systems (MEMS), and the Internet. 
Figure 8.20 shows the structure of the IoT. Usually, it includes three layers: percep-
tion layer, network layer, and application layer. As the nerve endings of the IoT, the 
perception layer achieves the function of the acquisition, identification, and control 
of all necessary information through sensors, radio-frequency identification device 
(RFID) readers, cameras, GNSS modules, smart meters, mobile phones, IC cards, 
etc. It is mainly related to sensors, bar codes, RFID, audio and video codec, and 
GNSS technology. The network layer is the nerve center of the IOT, and is used to 
transmit information. It uses WSN, Wi-Fi (wireless fidelity), communications net-
works including the Internet, GPRS (general packet radio service) network, 3G or 
4G network, LAN (local area network such as IPV4 and IPV6), radio and television 
networks, and the next generation of broadcast networks). The application layer is the 
brain of the IoT, and can realize the data processing and application. The fields used 
in the application layer include enterprise resource planning, expert system, cloud 
computing, system integrate, industry application, agricultural application in crop 
cultivation, husbandry, aquaculture, greenhouses, etc. (Li, 2012).
Currently, Chinese agriculture is in the process of moving from traditional agri-
culture to modern agriculture, and the development of modern agriculture requires 
the support of information technologies during the production, sale, management, 
and service process. With the progress of the IoT, the development of modern 
FIGURE 8.19  (See color insert.) Distribution of chlorophyll content of wheat.
  


---

249
Precision Agriculture in China
agriculture has greater opportunity than ever before. Modern agriculture urgently 
requires the IoT to provide digital design, intelligent control, precise operation, and 
scientific management to agricultural elements in agricultural industries such as field 
planting, protected horticulture, livestock breeding, aquaculture, and agricultural 
logistics. Thus, it is possible to realize “overall perception, reliable transmission, and 
intelligent processing” for a variety of agriculture elements, and achieve the goal of 
high yield, high efficiency, ecological sustainability, and safety.
8.3.1  Key Technologies of Agricultural IoT
Figure 8.21 shows the structure of agricultural IoT. The perception layer involves 
all the factors in field information acquisition with advanced sensing technology. 
After information acquisition, the network layer connects the sensing equipment to 
the transmission network, which provides the path for the upload of sensing data. 
Through a wired or wireless communication network, information and data can 
interact and share in real time. In the application layer, agricultural information 
management and intelligent decisions can be made based on the knowledge pro-
vided by acquired agricultural information using intelligent computing and process-
ing. Owing to this, transmission and processing of agricultural data are other key 
technologies besides sensing technology.
WSN and mobile communication are two important technologies of agricultural 
information transmission. Since WSN is a self-organized wireless communication 
network system, it can deploy a large number of sensor nodes in the detection area 
and monitor and collect information about all the subjects in the detection area, and 
Network gateways
Network gateways
Application
integration
Cloud-
computing
DNS
Network
management
Web
service
IOT 
application
Private
network
Mobile communication network/Internet
Middleware
Application
layer
Network
layer
IC
Sensor
Actuator
RFID
QR code
Medical device
Auto
Mobile
PC
ED
Smart meter
Appliances
Perception
layer
GNSS
FIGURE 8.20  Structure of IoT.
  


---

250
Precision Agriculture Technology for Crop Farming
then send this information to gateway nodes to conduct detection and tracking on 
targets within a complex specified range. It is easy to deploy and hard to destruct. 
Currently, in Agriculture WSN, ZigBee technology is widely used.
Researchers worldwide have been using WSN technology in field information 
acquisition. By combining ZigBee and GPRS wireless communication technology, 
NDVI data can be wirelessly transferred to a server thus making it possible to analyze 
crop growth and support field management. In order to meet the needs of measuring 
farmland environmental parameters, the monitoring system of soil temperature and 
moisture in farmland was developed. The system included a field wireless sensing 
network and a remote data center. Using a JN5121 wireless microprocessor as the 
core of the sensor nodes, the wireless sensing network was built based on ZigBee 
protocol. The gateway nodes were developed based on an ARM9 microprocessor 
embedded Linux system, which could realize data aggregation and remote data for-
warding using GRPS. The management system FieldNet was installed in the remote 
data center, which could monitor the real-time change and analyze spatial variation 
by using the implemented ESRI GIS ArcEngine Library. The design and develop-
ment of the system provided an effective tool for the research of spatiotemporal vari-
ability and irrigation decisions in PA.
With the improvement of agricultural IT, mobile communication technology 
has become an important tool in remote transmission of agricultural information. 
Figure 8.22 shows the structure of a wireless field acquisition system for soil mois-
ture based on GSM technology. It includes a fast positioning system (GNSS device), 
a GSM module, a terminal computer, and other communication equipment. The 
Integrated information
service of agricultural things network
Application
layer
Processing
layer
Transmission
layer
Sensing
layer
Standards and specifications
Integration and maintenance
Internet
WSN
Forecast
Intelligent
control
Intelligent
decision
Mobile
communication
network
Diagnostic
reasoning
Visual
information
processing
Agricultural
products
logistics
Aquaculture
Livestock
breeding
Horticulture
Field
planting
Sensors, RFID, GPS, RS, bar code
soil moisture, soil conductivity, water quality, PH, oxygen
content, meteorological information, biological
information, traceability of agricultural products, speed,
position, and ownership of agricultural machinery integrated
FIGURE 8.21  Structure of agricultural IoT.
  


---

251
Precision Agriculture in China
GNSS device can detect the position and moisture information of farmland, which 
will be sent to monitoring computer by text message through the GSM network. It 
is low-cost and reliable, and can also cover a wide range and transmit through an 
unlimited distance. It can provide an efficient solution for field information acquisi-
tion, transmission, and processing.
8.3.2  ​Agricultural IoT and Management 
Decision in Precision Agriculture
Management decisions based on agricultural information play an increasingly 
important role in agricultural modernization and digitization. Nanjing Agricultural 
University has developed an agricultural spatial information management and deci-
sion supporting system based on WebGIS (Liu et al., 2006). This system provided 
a great data management platform for PA information. Using a systematic approach 
and mathematical modeling techniques, a distributed network platform based on 
B/S structure was built, and a regional agricultural spatial information management 
and decision support system was designed and developed. Figure 8.23 shows the 
whole structure of the system. It included several subsystems such as Basic Map 
Operation, Data Query and Analysis, Cropping System Evaluation, Ecological 
Zoning, Potential Analysis, Precision Farming Management, Visual Outputs, and 
System Maintenance. It can perform the position query, topic query, and logical 
query, and can carry out the evaluation of climate adaptability, soil suitability, and 
comprehensive conditions. It can also conduct analysis on monoculture production 
potential and multicrop production potential.
In addition, the decision support system (DSS) of precision fertilization has also 
made great progress. An information system of soil and fertilizer was developed by 
the Chinese Academy of Agricultural Sciences (CAAS), which realized functions 
such as variation prediction of soil and fertilizers, expert system of soil and fertiliz-
ers, and output of agricultural maps. Based on this research, the National Engineering 
Research Center for Information Technology in Agriculture (NERCITA) has pro-
posed a DSS for precision fertilization. The overall structure of the system is shown 
in Figure 8.24. In order to solve the promotion and extension problems of precision 
fertilization software in China, this DSS was developed based on component-ori-
ented technology. It had distributed the tasks in precision fertilization into several 
different service units, which were mapped to corresponding service components. 
Furthermore, it had also provided a method how to develop a component-oriented 
Sensors
GNSS
Test equipment
RS-232
interface
GSM
communi-
cation
module
GSM
communi-
cation
module
Computer
FIGURE 8.22  Structure of wireless field information acquisition system.
  


---

252
Precision Agriculture Technology for Crop Farming
DSS of precision fertilization to meet personalized needs. Experiments showed that 
the component-oriented DSS of precision fertilization had great advantages in wide-
spread promotion and application.
8.3.3  ​Agricultural IoT and Field Information Acquisition
8.3.3.1  ​Soil Moisture Monitoring System in Farmland Based on IoT
In northern China, drought is still a problem in agriculture. In order to prevent spring 
drought from damaging the growth of winter wheat, it is necessary to use soil mois-
ture information to guide irrigation and prevent drought. There is a serious shortage 
Basic map
operation
Data query and
analysis
Cropping
system
evaluation
Ecological zoning
Potential analysis
Precision
farming
management
Visual outputs
System
maintenance
Data query
Data analysis
Adaptability
Combination of design
and optimization
Benefit analysis
Safety
Quality
Potential level
analysis
Productivity
evaluation
Space
difference
Management
prescriptions
Thematic map
Statistics
Data maintenance
Model
component
maintenance
Position query
Topic query
Logical query
Climate
adaptability
Soil suitability
Comprehensive
evaluation
Monoculture
production
potential
Multicrop
production
potential
Fertilization
Density
Deletions
Modification
Backup and
restoration
Agricultural spatial and temporal information management system (WGASMS)
FIGURE 8.23  Structure of field spatial information management and decision support system.
  


---

253
Precision Agriculture in China
of water resources in China and other problems such as low utilization rate of water 
resources. In this case, it is very important to improve water resource efficiency 
in PA. By adapting advanced communication and sensing technologies, a monitor-
ing system was constructed to realize accurate dynamic monitoring of agriculture 
water resources, thereby promoting scientific management and rational use of water 
resources.
A soil moisture monitoring system based on the IoT was constructed in Huaitai 
County, Shandong Province, China, as shown in Figure 8.25. WSN were constructed 
User interface
(a)
(b)
Internet
Management system
User
interface
Data
base
GPRS
module
Gateway
WSN
and
Internet
interface
Sink
node
RFID
and
high
gain
antenna
Sensor
interface
and
IRIS
module
Sensor
1
Sensor
n
Wireless sensor network (WSN)
Fixed node
MDB
GPRS
collector
Internet
Data query
exhibition
Fixed
node
Sensor
Gateway
Z
Z
Z
Z
Z
Z
Z
Z
Z
Z
Z
Z
Z
Z
Z
Z
GPRS
DTU
GPRS
DTU
Z
Z
S
S
S
S
S
S
S
S S
S
S
S
S
S
S
S
S
S
S
S
S
S
S
S
S
S
S
S
S
S
S
S
FIGURE 8.25  Soil moisture monitoring system based on IoT. (a) Structure. (b) Block diagram.
Base operating environment (operating systems, database systems, GIS, and GPS receiver module)
Enterprise data bus
Metadata
manager
Component
manager
Sampling
management
Fertilization
Page
component
3D
interface
User interface component
package
Service logic component package
FIGURE 8.24  Overall structure of precision fertilization decision support system.
  


---

254
Precision Agriculture Technology for Crop Farming
to monitor the variation of soil moisture in a farmland using 6–10 monitoring nodes. 
The data of soil moisture content were integrated to a gateway node, and then uploaded 
to a web server (database) by using GPRS network or the Internet, dependant on 
the site’s condition. Thus, remote collection and monitoring of soil moisture were 
performed. The data can be browsed in a webpage (The Demonstration Platform of 
Huantai Precision Agriculture Information Management, http://www.htpa.cn/).
The Demonstration Platform of Huantai Precision Agriculture Information 
Management includes basic information management of farmland, soil moisture 
information acquisition and management, and video monitoring and information 
publication, which is shown in Figure 8.26. The basic information management 
module of the farmland is in charge of storage and maintenance of soil nutrition 
maps, precision fertilization information, and basic information such as area and 
facilities. The acquisition and management module of soil moisture information is 
in charge of management and analysis of the soil moisture data collected in real 
time by wireless sensor nodes. It can display information such as node number, data 
collecting time, and soil moisture data. Users can choose whether to display all the 
data or just the data from some particular sensors. The video monitoring module is 
in charge of monitoring the field environment. Users can adjust the focal length and 
tripod head of the camera.
8.3.3.2  ​Integrated Agricultural Information Monitoring and 
Precision Management System Based on IoT
In order to obtain real-time crop growth information to enable scientific decisions 
and management, CAU has developed and built the Zhunge’er Intelligent Agriculture 
Information Platform for the cooperation project with Zhunge’er County of Inner 
Mongolia, as shown in Figure 8.27. The platform used B/S mode and could collect 
and store the data of greenhouse temperature, humidity, light intensity, CO2 con-
centration, and video, and had the functions of data analysis and alarm output. The 
application experiment in Zhunge’er County showed the platform was stable, easy to 
use, structured, and managed data effectively.
The Zhunge’er Intelligent Agriculture Information Platform included “one plat-
form and four systems,” which were the intelligent agriculture information platform, 
(b)
(a)
FIGURE 8.26  Demonstration platform of Huantai precision agriculture information man-
agement. (a) Interface. (b) Video monitoring module.
  


---

255
Precision Agriculture in China
and the precision management system for field crop production, precision manage-
ment system for greenhouse, precision management system for animal production, 
and traceability system of agricultural products.
In the precision management system for greenhouse, for example, the subsystem of 
data acquisition and remote transmission consisted of several sensor nodes, gateway 
nodes, and relay routing nodes. The sensor nodes were connected with temperature, 
humidity, carbon dioxide, and light, which could be deployed at the center of differ-
ent greenhouses. Sensing data could be transmitted to the gateway node through the 
ZigBee wireless network, and were then sent to the local PC through serial commu-
nication. The stand-alone monitoring software also runs on this PC to receive data by 
scanning serial communication and furthermore processing and analyzing these data. 
The greenhouse administrator could check data in real time on this PC. The video cam-
era was connected to a local PC and server platform through the Internet, which was 
used to monitor crop growth and pest conditions. The server platform was designed 
based on B/S mode. Users can access web applications to manage or query monitoring 
data. Authorized users can watch the greenhouse monitoring video in real time.
8.3.4  ​Agricultural IoT and Agricultural Machinery Scheduling
With the rapid development of large-scale agricultural production in China, it is impor-
tant to execute rational allocation and effective scheduling of agricultural machinery 
resources to ensure the completion of agriculture production on time, and to improve the 
Easy access through multiterminal
Local management system
in breeding facility
Web service
and map
Field
GPRS/3G
GPRS/3G
network
Wired
network
Z
Z
Z
Z
Z
Z
Z
IoT application system
in Zhunge’er county
Local
monitor
Greenhouse
GPRS/
3G
GPRS/
3G
GPRS/
3G
GPRS/
3G
Z
Z
Z
Z
Field
information
management
system
Precision
breeding
Greenhouse
Traceable
system
Logistics
and market
information
FIGURE 8.27  Zhunge’er integrated agricultural information monitoring and precision 
management system based on IoT.
  


---

256
Precision Agriculture Technology for Crop Farming
utilization of agriculture machinery to avoid waste in resources and loss in agricultural 
production. By using GIS, GNSS, and wireless communication technology, agricultural 
machinery monitoring and scheduling based on agricultural IoT has been realized.
NERCITA has designed and developed an agricultural machinery scheduling 
system based on GPS, GPRS, and GIS technology (Li et al., 2008). As shown in 
Figure 8.28, the system consisted of a vehicle terminal base on PDA and agricultural 
machinery monitoring and dispatching center. The vehicle terminal can perform fast 
collection and real-time display of agricultural machinery information combined 
with GPS receiver, sensors, and MapX Mobile GIS component. The data collected 
were then sent to the data processing server through GPRS network in real time. 
The MapObjects component was used to develop the machinery management sys-
tem. According to the operation schedule, the management system could monitor 
the working status, dispatch, and track the historical information of the agricultural 
machinery. This system has provided a practical solution for remote information 
collection, real-time monitoring and effective scheduling of agricultural machinery 
(Wang et al., 2010; Wu et al., 2013).
The agricultural machinery monitoring and scheduling system contains three 
parts: the vehicle terminal, monitoring server, and user surveillance terminal.
	
1.	The vehicle terminal is a terminal device mounted on the agricultural vehi-
cle, which has an integrated GPS locating module, GPRS wireless commu-
nication module, center control module, and multiple sensors. It can acquire 
position data of agricultural machinery by the GPS module, and real-time 
condition data of agricultural machinery by a series of sensors such as fuel 
GPRS network
Central sever
TCP/IP
Backend database
TCP/IP
Te client monitoring
scheduling system
Te client monitoring
scheduling system
Te client monitoring
scheduling system
FIGURE 8.28  Agricultural machinery scheduling system based on GPS, GPRS, and GIS 
technology.
  


---

257
Precision Agriculture in China
cost sensor, signal sensor, and speed sensor. Finally, it can upload all these 
data to the monitoring server through the GPRS wireless network.
	
2.	The monitoring server consists of a vehicle terminal server, monitoring 
­terminal server, and database server. The vehicle terminal server is in 
charge of communicating with the vehicle terminal to receive data from 
different terminals and to store these data in the database in the ­scheduling 
center. It can also send scheduling commands and information to the vehicle 
terminal. The monitoring terminal server is in charge of interfacing with 
the client scheduling center, parsing and responding to the request from the 
clients, and extracting data from the database to clients. The database serv-
ers are in charge of storing and managing agricultural machinery data such 
as position, condition, and operating parameters. It will also regularly back 
up and dump historical data, which provide data support for the vehicle 
terminal server and monitoring terminal server.
	
3.	The clients surveillance terminal can provide real-time remote monitoring 
and processing of agricultural machinery production position and condi-
tion, visual display of agricultural machinery position on a digital map, data 
query and statistical analysis for agricultural machinery operation monitor-
ing data, and the release of agricultural machinery scheduling information 
to managers. The surveillance terminal can also post scheduling commands 
by telephone, thus realizing real-time scheduling of agricultural machinery.
In general, an agricultural machinery scheduling management system can provide 
real-time information of working conditions and positions to agricultural machinery 
management and agricultural cooperation organizations based on a GSM digital pub-
lic communication network, GPS, and GIS technology. The agricultural machinery 
scheduling system can suggest the optimal number and route for agricultural machin-
ery usage by analyzing information such as area and position of production according 
to tasks given by the manager. Meanwhile, the supportive module can examine the 
efficiency and fuel cost of historical production, to suggest the optimal operation of 
agricultural machinery. By processing the data uploaded by the vehicle terminal, the 
system can accurately obtain information such as real-time position and fuel cost. The 
current condition of agricultural machinery can be displayed in real time and tracked 
on the monitor. Statistical analysis of effective mileage of operation and fuel cost can 
be provided. Also, by providing the historical track of agricultural machinery, remote 
monitoring of production can be achieved, which can support the scheduling of pro-
duction, thus increasing the efficiency of agricultural machinery usage.
8.4  SYSTEM INTEGRATION AND APPLICATION 
OF PRECISION AGRICULTURE
8.4.1  ​Development and Application of Intelligent 
Agricultural Equipment
Information and communications technology (ICT) and computer technology have 
brought about a revolution in traditional agricultural machinery. By introducing 
  


---

258
Precision Agriculture Technology for Crop Farming
sensing and detection technology, automatic control technology, information acqui-
sition and fusion technology, machine vision technology, and field bus technology, 
agricultural machinery has partly or overall realized automation.
The studies on the automation system of agricultural machinery include sensors, 
actuating devices or units, data fusion and processing software, field bus, visualiza-
tion of monitoring interface and control software, and overall system performance 
and structure. In order to increase performance/price ratio of agricultural machinery, 
electronic, sensor, power, mechanical, computer, and intelligent control technologies 
were applied to the design, manufacture, and application of agricultural machines. 
Consequently, production efficiency was greatly improved. Especially with the 
development and extension of PA ideas or technologies, it promotes the development 
and application of intelligent agricultural equipment. Many fruitful results have been 
achieved in automatic navigation technology, variable operating control technology, 
vehicle-mounted agriculture operation technology, and agricultural robot technol-
ogy in agricultural machinery.
8.4.1.1  ​Application of VRT in Agricultural Machinery
The core of PA is variable agricultural resources management based on spatial and 
temporal variation. It is in accordance with the crop yield, environmental factors 
that affect crop growth, and growing requirements. Hence, variable-rate treatment 
(VRT) technology is the core of PA, while agricultural machines for VRT are impor-
tant and necessary (Wang et al., 2003).
VRT technology can be divided into two categories: map-based VRT and sensor-
based VRT. Thus, the variable targets are taken in two forms: previously generated 
electronic map and real-time decision data generated during machine movement.
For map-based VRT, a four-step procedure is needed to generate the prescrip-
tion map. The first step is obtaining the spatial and temporal variation information 
of a crop yield, soil parameters, etc. The second step includes establishing models 
on plant growth, environmental conditions, weather, germination rate, growth, and 
nutrient requirements. The third step involves generating the desired prescription 
map based on the previous comprehensive analysis by using GIS and DDS. The 
fourth step is implementing variable inputs in accordance with the prescription map 
by using corresponding VRT agricultural machinery.
NERCITA has developed a kind of variable fertilization machine matching with 
the domestic tractor. With the help of the GPS navigation system, it can realize vari-
able fertilization according to the prescription map designed in advance. The struc-
ture of the Geneva wheel was used as the fertilizer measuring device of the VRT 
machinery. By adjusting the rotation speed of the outside Geneva wheel, it can adjust 
the fertilizer quantity. The structure of the VRT fertilizing machine is shown in 
Figure 8.29.
After determining the soil fertilizer prescription based on the soil information of 
a field, the prescription map in the format of a .shp file was input into the AgGPS170 
computer by a TF card. A tractor mounted with receiving antennas received GPS 
signals and differential signals from the radio base station.
After processing the DGPS signals, the system software can determine the geo-
graphic location of the machinery. The AgGPS170 computer would put the on-site 
  


---

259
Precision Agriculture in China
fertilizer application rate from the prescription map into the fertilization controller 
through a data switch exchanger, and then, the fertilizer distributor controlled the 
hydraulic motor speed to achieve the goal of changing the fertilizer application quan-
tity. The start and stop of fertilizer distribution can also be compulsively controlled 
by the fertilization control switch in the driving cab, and the running of the tractor in 
the field is instructed through the guiding light signal.
The AgGPS170 computer will then display the next location coordinates of the 
tractor, and the fertilizer prescription data on the screen. The fertilizer was dis-
charged from eight rows of distributing wheels installed at the bottom of the fertil-
izer box, evenly scattered on the surface by the distributing plate, and then the back 
of the high-speed rotary tillage blade stirred the fertilizer into the soil.
8.4.1.2  Laser-Control Land Leveling System
In a cyclic process of farmland operation, land leveling is an important measure 
to improve irrigation quality and therefore plays an important role in PA (Jia et al., 
1997). It can effectively improve farmland management and seedbed conditions, 
and realize precision irrigation so as to achieve the purpose of water saving and 
increased production. As the world’s most advanced mode of land leveling, laser 
control technology has been widely used in Europe, America, and other developed 
countries in the early 1970s. In the last decade, developing countries such as India, 
Turkey, Pakistan, China, and others have also successively used laser technology and 
25
24
23
22
21
20
19
18
17
16
15
14
13
12
11
10
9
8
7
6
5
4
3
2
1
26
FIGURE 8.29  Variable rotary tillage and fertilizer machinery structure diagram. (1) 
Tractor. (2) Data exchanger. (3) AgGPS170 computer. (4) Guiding light bar. (5) Fertilization 
control switch. (6) Fertilization controller. (7) GPS-receiving antenna. (8) Radio-receiving 
antenna. (9) Junction box. (10) Branch box of power source. (11) GPS moving station. (12) 
Three-point suspension hitch. (13) Fertilizer can. (14) Transmission shaft sprocket. (15) 
Transmission chain. (16) Hydraulic motor. (17) Motor supporting structure. (18) Rotary till-
age side panel. (19) Rotary blade. (20) Subsoiler. (21) Gearbox. (22) Cardan shaft. (23) Oil 
return pipe. (24) Oil feed pipe. (25) Storage battery. (26) Speed measuring radar.
  


---

260
Precision Agriculture Technology for Crop Farming
achieved better economic benefit. Figure 8.30 shows the principle diagram of laser 
land leveling system (Li et al., 2007; Hu et al., 2009; Li and Zhao 2012).
Aiming at precision land leveling operation for dry fields in Northern China, 
China Agricultural University has developed a low-cost laser land leveling system as 
well as three-dimensional topography measurement system. The receiver of the sys-
tem adopted double optical filters, the controller utilized a fuzzy control algorithm, 
and the hydraulic system adopted a gear pump as the power output. Figure 8.31 
shows a land leveler in field operation. Equipped with a domestic JP300-type laser 
emitter, the system can work stably with high accuracy. The receiver has an accuracy 
of 3 mm, and the controller has good compatibility with both domestic and foreign 
hydraulic control valves (Lin, 2004; Zhao et al., 2008; Si et al., 2009; Li et al., 2012).
NERCITA has designed and developed a 3D-terrain rapid data acquisition sys-
tem based on all-terrain vehicle (ATV), which used high-precision RTK-GPS to 
1
2
3
4
7
6
5
FIGURE 8.30  Principle diagram of laser land leveling system. (1) Tractor. (2) Controller. (3) 
Hydraulic system. (4) Receiver. (5) Land-leveling bucket. (6) Datum plane. (7) Laser emitter.
FIGURE 8.31  Land leveler in operation.
  


---

261
Precision Agriculture in China
automatically measure 3D terrain data. The onboard computers can record real-
time 3D terrain data. Furthermore, auxiliary parallel navigation devices can direct 
the data acquisition vehicle to implement regional coverage measurement, as well 
as improve the quality and efficiency of data collection. Field measurement tests 
showed that the 3D terrain automatic data collection system based on ATVs had a 
good consistency with artificial RTK-GPS measurement, and the maximum average 
deviation was 3.54 cm, and the largest standard deviation was 2.48 cm (Liu, 2005; 
Lang et al., 2009; Meng et al., 2009).
South China Agricultural University has developed a laser land leveling system 
for paddy fields, which has made an important breakthrough and entered the stage 
of application. The research of the laser control system focused on the level control 
system of the bucket. Different sensors were used to detect the dip angle of the 
bucket, among which two ultrasonic sensors were adopted to measure the distance 
between both ends of the bucket and the surface of reference, and then calculated the 
dip angle using a triangle relationship. When tested on flat cement ground, the tilt 
angle measurement error of the level control system was less than 1.0°. Therefore, the 
paddy field leveling accuracy could be controlled within 3 cm. Figure 8.32 shows the 
operation of the laser land leveler in a paddy field.
8.4.2  ​Management Platform of Agricultural Information
The management platform of production-related data is the core of the PA man-
agement system. It is responsible for the input, processing, spatial, and temporal 
variation analysis of all farmland data and the formulation of correct farming and 
implementation plans. At present, the agricultural information management plat-
form for PA is usually created based on GIS software, such as ArcGIS, MapInfo, 
and SuperMap, or based on components of GIS for secondary development, such as 
ArcEngine and MapX. Except for general GIS functions, the platform also supports 
data interface related to PA, professional models, special analysis functions, etc.
FIGURE 8.32  Operation of the laser land leveler in paddy field.
  


---

262
Precision Agriculture Technology for Crop Farming
The database is the bas of the farmland information management platform, as 
shown in Figure 8.33. The data come from field measurement, local investigation, 
historical data, economic data, etc. According to the functions, it includes the fol-
lowing four parts:
	
1.	Farmland geographic information database
	
a.	 Used as a geographical background of varying resolution satellite 
image data, aviation image data
	
b.	 Using GPS data of the distribution of farmland infrastructure such as 
canals, wells, and place for crop drying
	
c.	 Using GPS data of farmland terrain, such as land distribution, and land 
type (cultivated land, garden land, forest land, grassland, etc.)
	
d.	 Distribution of GPS control units
Farmland geographic
information acquisition
Production basic
information acquisition
Environment information
acquisition
Crop information
acquisition
Geographic data
-infrastructure
-terrain
Production data
-crop variety
-sow area
-plant style
Environment data
-soil
-water resource
-meteorological 
Crop data
-seedling growth
-plant disease and
  insect pests
-production
Tematic map
-production
-soil parameter
-crop growth
Prescription map
-fertilization
 prescription
-spraying
 prescription
-irrigation
 prescription
Business strategy
-crop planted
-crop variety
-production data
Knowledge
model
Database
Farming management
method
-sow
-spraying
-cultivation
-irrigation
-fertilization -arable land
Data process analysis
Diagnose decision
Variable assignment
implementation
FIGURE 8.33  Process diagram of precision agriculture.
  


---

263
Precision Agriculture in China
	
2.	Basic database of production
	
a.	 Crop type, crop varieties, ecological adaptability, agronomic shape, 
resistance, quality, etc.
	
b.	 Sow area, planting method, production level, etc.
	
c.	 Fertilizer input, condition of irrigation, volume of pesticides, etc.
	
d.	 Food prices and market demand, price of seed, fertilizer, pesticide, etc.
	
3.	Environmental database
	
a.	 Soil parameter data: Soil type, soil profile, soil texture, soil bulk den-
sity, soil nutrient content, soil organic matter content, soil total nitrogen 
content, soil total phosphorus content, soil total potassium content, soil 
alkali solution nitrogen content, soil available phosphorus and available 
potassium content, soil trace element (boron, manganese, copper, zinc, 
etc.), soil moisture, soil permeability, field capacity data, etc.
	
b.	 Meteorological data: Daily sunshine duration, average temperature, air 
relative humidity, wind speed, precipitation, air pressure, etc.
	
c.	 Water resources data: Water quantity, water quality, etc.
	
4.	Crop information collection
	
a.	 Seedling growth data: High-resolution sensors are used in different 
crop growing periods to comprehensively monitor seedling growth sta-
tus. Spectrophotometer or multispectral camera can be used to monitor 
the chlorophyll density, and analyze the relationship with nutrients.
	
b.	 Disease, insect, weeds distribution data: The type, period, distribution, 
and scale of farmland crop diseases and insect pests can be recorded 
through analyzing the remote sensing data or portable GPS field 
inspections.
	
c.	 Production distribution data: When harvesting, a combine harvester 
with yield monitor can be used to record crop yield distribution in farm-
land. At the same time, the accumulated historical data can be used for 
comprehensive analysis.
To establish all the above databases, data collected through various forms, some 
historic and some real time, are needed. When establishing the platform, data acqui-
sition begins. After gradually accumulating data, databases such as geographic data, 
basic production data, and some parameters of soil and water resource data are cre-
ated. These data acquisition is not restricted by the crop growth season, with lower 
sampling frequency. However, real-time data need to be collected in the crop growth 
season, such as crop growth, plant disease, insect pests, distribution of production, 
soil moisture, soil nitrogen content, and meteorological data. It needs higher spatial 
and temporal resolution and more rapid detection technology support.
Generating a thematic map is the basic function of a GIS system, which is able to 
show the spatial distribution of attribute data. Therefore, after real-time data such as 
soil parameters and crop information are collected, the farmland information man-
agement platform can analyze the data for the thematic map and understand the 
status of crop growth and development.
  


---

264
Precision Agriculture Technology for Crop Farming
8.4.3  Diagnosis Decision-Making Expert System
Compared with traditional farming, precision farming can help to make better 
resource management decisions by utilizing various types of information. In order 
to make a full and accurate diagnosis-based decision in precision crop management, 
an expert system (ES) in the farmland information management platform is needed 
for intelligent diagnosis and decision making. ES can integrate the expert’s knowl-
edge and the crop growth model into the process of making a production decision 
scheme. It can make decisions according to the specific circumstances of each sam-
pling point. The decision scheme of the whole area could be calculated through 
computer interpolation. In this process, the knowledge of an expert can make the 
decisions more reasonable. Figures 8.34 and 8.35 illustrate the PA practices in wheat 
and corn production management with a decision-making ES.
A wheat production management ES provides a scientific basis for production 
targets (Bao and He, 2001; Chen et al., 2008). It can implement the production plan 
according to special software, and improve the foresight of scientific management. 
It can also forecast the wheat growth in good time, and adjust and control the pop-
ulation structure with the prediction, ideal plant type, and factors of wheat yield. 
Therefore, it can increase effective growth and accumulation. The ES can recom-
mend the varieties that are suitable for the region. The following can also be deter-
mined by the ES:
	
1.	Quantity of fertilizer, ratio of fertilizer elements, and fertilizing method 
according to soil fertility and yield target
	
2.	Reasonable planting density according to sowing time and fertility level
	
3.	Irrigation time and water volume according to the soil moisture content, 
weather, rainfall, and crop growing status
	
4.	Integrated system cultivation and management techniques according to the 
wheat growing process, population structure, and plant morphology
	
5.	Optimization of the management decision and practical scheme according 
to the local condition and crop growth information
A corn production management ES can set the proper field target based on local 
production conditions and the level of productivity. It can predict the growth of corn, 
adjust and control the group structure, and decide the ideal plant type and factors of 
the field. It can make decisions for different corn fields according to the requirements 
of different growth periods. The decisions include farm management technology 
such as planting farming technology, seed treatment, corn cropping systems before 
farming, crop varieties making full use of the resources of light and heat, reasonable 
density, seeding time, planting form, seeding method, seeding rate, seeding inspec-
tion, reseeding, replant, timely thinning, fix seeding, hoe weeding, and the use of 
growth regulators. According to the production targets, reasonable fertilization tech-
niques, water saving irrigation technology, and disease pest prevention and control 
technology are adopted. The reasonable harvest time and irrigation postharvest can 
be determined according to the corn growth indexes.
  


---

265
Precision Agriculture in China
Wheat production management
expert system
Meteorological condition forecast
Growth forecast model
Cultivation and
management consulting
Computer network
System maintanence
Results output
-Accumulated temperature forecast in different period
-Rainfall forecast in different period 
-The extreme minimum temperature in winter
-...       
-The seedling stage forecast                 
-The forecast in different growth period
-Population forecast before winter     -The highest population forecast  
-Tillering polarized forecast                   
-The number of sprout forecast              
-Dry grain weight forecast                     
-Maturity forecast        
Decisions before sowing
Maturity stage management
Plant disease and insect pests
prevention and control
Variety, sow period, density,
fertilization, land farming, arable
land management, etc.
Frozen water, add fertilizer, plow, etc.
Frozen water, add fertilizer, plow, etc.
Irrigation, fertilization, chemical control,
weeding, plant disease and insect pests
prevention and control, etc.
The time of irrigation and fertilization
during jointing stage, the amount of
fertilizer and irrigation, plant disease and
insect pests prevention and control, etc.
Add fertilization, irrigation, plant
disease and insect pests prevention and
control, etc.
Irrigation, plant disease and insect pests
prevention and control, etc.
The time of prevention and control, the
choice of dosage, the volume of dosage,
and specific operation method
Telephone dial-up Internet access, data transmission,
(basic data/solution)
Database, knowledge library, model library
File output, print output
Set target production
Benefit analysis
Material and human input, cost accounting, ratio analysis,
performance evaluation
Management before winter
Spring season management
Jointing stage management
Stand up season management
Flowering stage management
FIGURE 8.34  Wheat production management expert system.
  


---

266
Precision Agriculture Technology for Crop Farming
8.4.4  National Demonstration Base for Precision Agriculture in Beijing
As agricultural industrialization and modernization are fast developing, China 
has established several development and demonstration bases for PA to promote 
PA applications and make it become the incubator of new agricultural technolo-
gies as well as the new agricultural industry. These have propeled the introduction 
and absorption, research and development, and demonstration and application of PA 
technologies (Wang, 2011).
Since 2000, the National Development and Reform Commission of China and 
the Beijing Municipal Government invested together to establish the first National 
Demonstration Base for Precision Agriculture. Several large-scale demonstration 
bases of PA were constructed with a high level of mechanization and production in 
the northeast of China, Inner Mongolia, Xinjiang, etc. Here, we take two examples, 
one in Beijing and one in Heilongjiang, to introduce the application of practices 
related to PA as well as to provide a research overview.
Corn production management
expert system
Basic information management
Growth forecast model
Cultivation decision-making
management
Prevention and control of plant
disease and insect pests
System maintanence
Results output
-Basic information management
-Meteorological information management
-Soil information management
-Variety information management
-Plant disease, insect pests information management
-...
-Forecast in diﬀerent growth period
-Dry matter accumulated forecast
-Production forecast
Decisions before sowing 
Management before sowing
Management in growing
Management in harvest
According to user’s natural condition,
cultivation level, production in the last
three years, etc.
According to target production, soil
fertility, meteorological factors, etc.
According to target production, variety
feature, soil fertility, etc.
According to soil fertility,
meteorological factors, target
production, variety feature, etc.
According to target production, variety
feature, soil fertility, etc.
Calculate according to target
production, input costs, etc.
Target production
Choose variety
Planting form
Seeding rate
Fertilization
scheme
Beneﬁt analysis
Adjust production and fertilization
scheme according to diﬀerent target
Prepare soil, seed process, the use of
basic fertilization 
Management during the crop growing,
hoe weeding technology, plant disease
and insect pests, moisture management
Promote premature technology, real-
time harvest, arable land technology 
Prevention and treatment time, dosage form selection, drug dosage,
and speciﬁc operation method
Database, knowledge library, model library
File output, print output
FIGURE 8.35  Corn production management expert system.
  
