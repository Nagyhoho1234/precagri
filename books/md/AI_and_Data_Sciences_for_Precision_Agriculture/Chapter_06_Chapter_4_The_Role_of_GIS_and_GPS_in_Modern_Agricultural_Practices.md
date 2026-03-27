# Chapter 4: The Role of GIS and GPS in Modern Agricultural Practices

*Source: AI & Data Sciences for PA, pages 66-90*

59
© The Author(s), under exclusive license to Springer Nature Switzerland AG 2026
S. Fiaz et al. (eds.), Artificial Intelligence and Data Sciences for Precision 
Agriculture, https://doi.org/10.1007/978-3-032-12770-9_4
Chapter 4
The Role of GIS and GPS in Modern 
Agricultural Practices
Dwaram Mrudula, Vaibhav Bhagwan Pandit, Ch. Ravali, Sajid Fiaz 
, 
Aqil Tariq, and Sumanta Chatterjee
Abstract  Precision agriculture utilizes advanced technology to transform modern 
farming processes, resulting in greater sustainability and production. Precision 
farming technology, which includes Geographic Information Systems (GIS) and 
Global Positioning Systems (GPS), has considerably improved agricultural 
decision-­making by improving data-collecting precision and analytical capabilities. 
These Technologies give geographically referenced data, enabling farmers to anal-
yse field variability, optimize input consumption, and increase efficiency. This 
chapter evaluates how GIS and GPS technology integrate with remote sensing (RS) 
systems and Simultaneous Control and Management (SSCM) systems in present-­
day agricultural systems. The ability of GIS to perform spatial analysis computa-
tions helps display land attributes which allows agro-technological decision-making 
to be more informed. GPS applications in agriculture have transformed site-specific 
farming through precise position data for varied rate applications in seeding along-
side nutrient applications and chemical spraying. Extensive evaluations of 
D. Mrudula 
Department of Agronomy, School of Agriculture, SR University,  
Warangal, Telangana, India  
V. B. Pandit (*) · C. Ravali 
Department of Soil Science, School of Agriculture, SR University,  
Warangal, Telangana, India 
S. Fiaz 
Institute of Molecular Biology and Biotechnology, The University of Lahore,  
Lahore, Punjab, Pakistan 
A. Tariq 
Department of Wildlife, Fisheries and Aquaculture, Mississippi State University,  
Mississippi State, MS, USA 
S. Chatterjee 
Department of Environmental Science and Technology (ENST), 8127 Regents Drive, 
University of Maryland, College Park, MD, USA 
Department of Biological Sciences, Mississippi State University,  
Mississippi State, MS, USA


---

60
­site-­specific farming began in 1998 and continue to be performed for their ability to 
boost agricultural output with decreased environmental consequences. The chapter 
analyses modern farming-specific data structure and data types within agricultural 
information management systems throughout its examination of system architec-
ture. The combination of GIS and GPS technology allows farmers to reduce tradi-
tional agricultural risks, resulting in better crop management practices. Researchers 
face obstacles when trying to make precision agriculture data accessible and under-
standable to end-users as such challenges frequently cause both groups to misunder-
stand each other. This chapter includes a global introduction to GIS and GPS 
development for precision agriculture along with present applications that show 
their potential for farm management improvement. The chapter confirms how these 
technologies serve to transform agriculture through data-based systems that target 
specific locations while respecting environmental needs.
Keywords  Precision agriculture · Geographic information system (GIS) · Global 
positioning system (GPS) · Remote sensing (RS) · Site-specific farming · 
Agricultural information management
4.1  Introduction
Based on projected growth, the worldwide population will exceed 10.0 billion indi-
viduals by 2050 (Lutz et al., 1997). To fulfill growing population needs farmers 
combined with agricultural researchers increase their yield production levels. A 
farmer needs proper information resources to execute their tasks successfully 
through the development of operational plans (Karada et al., 2023). The emergence 
of precision farming took place because of the numerous technological advance-
ments throughout the twentieth century. Precision agriculture represents an approach 
that applies technological methods to control and understand spatial-temporal varia-
tions across agricultural processes to generate better production results together 
with environmental preservation (Pierce & Nowak, 1999). A precision farming sys-
tem succeeds when technology platforms combine into working systems that farm-
ers can operate through continuous sustainable practices at their sites. Precision 
agriculture technology received its main benefits from the integration of the Global 
Positioning System (GPS) with Geographic Information System (GIS), Remote 
Sensing and Variable Rate Technology (VRT), Site Specific Nutrient Management 
(SSNM) and Normalized Difference Vegetation Index (NDVI) and Bio-intensive 
farming and Real-Time Nitrogen Management and Nutrient Expert System and 
DRIS Approach (Tripathi et al., 2023) The agricultural sector currently acquires 
improved spatial-temporal production variability data through its advanced systems 
(Yousefi & Razdari, 2015). Remote sensing along with GIS technology has demon-
strated its effectiveness for delineating natural resources through macro and micro 
scale assessments. GIS together with Remote Sensing(RS) serves as a fundamental 
tool for executing farm practice implementation and farm practice monitoring 
D. Mrudula et al.


---

61
across broad farmlands. Field mapping through GPS devices allows farmers to 
access site-specific precise solutions for their problems whether the devices are 
mounted on smartphones or handheld devices (Sood et al., 2015). GIS and RS tech-
nology usage in agriculture continues to expand daily while applications such as 
Spatial Decision support systems (SDSS), yield estimation, food and security analy-
sis, Crop simulation models, Pest Management, Livestock mapping, and potential 
site identification represent the most frequently used examples. Modern require-
ments have developed a need for details sharing across the internet resulting in the 
replacement of stand-alone applications with web-based real-time applications. 
These applications offer users access to a spatial library that multiple users can ref-
erence while accessing the system. This methodology allows users to access infor-
mation easily which supports decision-making activities and the implementation of 
new precise farming strategies.
4.2  GIS
Geographic Information Systems (GIS) maintains a pivotal position in modern agri-
cultural transformation because of technological innovation. GIS systems allow 
farmers to gather map-based information that helps create better agricultural plan-
ning decisions through data collection followed by storage and analytical processes 
before visual presentation. A combination of GIS integration with satellite imagery, 
remote sensing, and precision agriculture techniques improved both productivity 
and resource management performance (Zhang & Kovacs, 2012;  Burrough  & 
McDonnell, 1998).
As computer-based tools GIS manages and analyses spatial data in combination 
with geographic data traits. GIS technology presents data as maps alongside 3D 
models to help farmers and researchers track land use and soil quality alongside 
crop health and irrigation needs (Longley et al., 2015).
4.2.1  Components of GIS
A GIS system is composed of crucial components which include the following:
	1.	 The hardware section contains computers together with GPS devices and remote 
sensing instruments which serve to store and process spatial data.
	2.	 GIS software operates through programs that transform agricultural data into 
maps and models by analyzing data for agricultural applications (e.g. 
ArcGIS, QGIS).
	3.	 Spatial elements consist of satellite images together with field maps and weather 
information data.
4  The Role of GIS and GPS in Modern Agricultural Practices


---

62
	4.	 Multiple users of GIS include analysts responsible for map creation and farmers 
and researchers who use GIS in their choice-making processes.
	5.	 Standardized techniques serve as well as algorithms function to analyze data 
(Tomlinson, 2013).
4.2.2  Data Sources and Types in GIS
4.2.2.1  Data Sources in GIS
Multiple sources of information serve as the basis for agricultural GIS applications.
•	 Satellite imagery
•	 Remote sensing data
•	 Field mapping data
•	 Drone-based imagery
•	 Weather data
•	 Soil samples and topographic maps.
4.2.2.2  Types of Data in GIS
4.2.2.2.1  Spatial Data
All information that possesses geographic elements belongs to the category of spa-
tial data. It includes:
Raster Data  A grid of cells or pixels forms the basis by which raster data depicts 
geographic elements. There are several examples of spatial data including satellite 
imaging, elevation datasets, and thermal measurement maps  (Burrough  & 
McDonnell, 1998).
Vector Data  Vector data systems show points and generate linear features and 
polygonal elements of geographic information. The vector data types include point 
features such as cities and linear features such as rivers with polygonal features 
representing administrative regions (Longley et  al., 2015;  Burrough  & 
McDonnell, 1998).
4.2.2.2.2  Attribute Data
The information describes spatial features. Contemporary use statistics together 
with land classification details and property ownership information serve as exam-
ples of this data category. Additional details about spatial data come from attribute 
data which include Soil type, Crop yield, Temperature, and Rainfall levels (Khan 
et al., 2020).
D. Mrudula et al.


---

63
4.2.2.2.3  Temporal Data
Temporal data effectively records continuous changes through time and applies to 
crop growth surveillance, climate assessment, and land quality evaluation (Zhao 
et al., 2019).
4.3  GIS Software and Tools Used in Agriculture
Processing and analyzing geospatial information require GIS software as its core 
element. Multiple tools in agriculture are most widely used to analyze geospatial 
data which is mentioned in Fig. 4.1.
4.3.1  ArcGIS
The agricultural sector mostly chiropractic with ArcGIS as its main Geographic 
Information System platform. It allows for:
•	 GIS demonstrates capabilities in creating land use and soil fertility maps.
•	 Crop health assessments through remote sensing remain a part of GIS  
operations.
•	 The program analyzes climate patterns and their agricultural effects (Esri, 2020).
Fig. 4.1  Software and tools of GIS
4  The Role of GIS and GPS in Modern Agricultural Practices


---

64
4.3.2  QGIS (Quantum GIS)
QGIS stands as an open-source GIS software that performs applications within two 
primary fields:
•	 Field mapping
•	 Soil and water analysis
•	 Precision agriculture (Steiniger & Hunter, 2013).
4.3.3  Google Earth Engine (GEE)
GEE utilizes a cloud platform to provide its users with satellite imagery and remote 
sensing information that assists in agricultural applications.
•	 Deforestation monitoring
•	 Water resource management
•	 Disaster risk assessment in agriculture (Gorelick et al., 2017).
4.3.4  AgLeader SMS
•	 AgLeader SMS enables agricultural GIS functions through its dedicated tool.
•	 The tool merges information about soil conditions and harvest results from agri-
cultural fields.
•	 Helps in precision farming decisions
•	 Through these systems users can achieve better application decisions for pesti-
cide and fertilizer needs (Patel et al., 2021).
4.3.5  Farm Works
The Farm Works software tool focuses on helping users manage their farms through 
planning functions. It assists with:
•	 Crop rotation planning
•	 Yield mapping
•	 Livestock monitoring (Jones et al., 2018).
D. Mrudula et al.


---

65
4.4  Applications of GIS in Agriculture
Modern agriculture depends heavily on GIS because this technology unites location 
data to create better management choices, smarter resource-sharing systems and 
more sustainable farming practices. These are the main areas where agricultural 
applications of GIS take place:
4.4.1  Precision Agriculture
Through precision agriculture and its site-specific crop management (SSCM) vari-
ant farmers use GIS to optimize the delivery of fertilization products and water 
supplies coupled with pest control procedures. It involves:
•	 Variable Rate Technology (VRT) takes benefit from GIS data analysis that evalu-
ates field areas to enable farmers to use materials exclusively in necessary loca-
tions (Gebbers & Adamchuk, 2010).
•	 Combine harvesters provide geospatial data which allows GIS software to create 
yield maps that reveal different productivity areas (Mulla, 2013).
•	 GPS-guided tractors and drones employ GIS for accurate machine navigation to 
minimize resource wastage and reduce repeated operations (Sharma et al., 2022).
4.4.2  Site-Specific Nutrient Management (SSNM)
The utilization of GIS technology enables Site-Specific Nutrient Management 
(SSNM) to reach its full potential through two features: soil nutrient mapping with 
its capability to optimize fertilizer use (Bhattacharya et al., 2022) and variable rate 
application (Bongiovanni & Lowenberg-Deboer, 2004). GIS technology facilitates 
several applications like helping in identification of deficient areas and optimizing 
precision irrigation processes while evaluating runoff effects (Zhang et al., 2002; 
Evans & Sadler, 2008; Esri, 2020) which is shown in Table 4.1. The combination of 
satellite data from Sentinel-2 and MODIS helps GIS systems enhance both effi-
ciency and agricultural sustainability.
4.4.3  Crop Monitoring and Yield Estimation
The combination of remote sensing along with field data through GIS systems per-
mits the assessment of crop development and yield forecasting.
4  The Role of GIS and GPS in Modern Agricultural Practices


---

66
Table 4.1  Role of GIS in Site-Specific Nutrient Management (SSNM)
Application
Description
Benefits
Challenges
Satellite data 
sources
References
Soil nutrient 
mapping
GIS integrates soil 
test data to create 
spatial nutrient 
maps for nitrogen 
(N), phosphorus 
(P), and potassium 
(K) levels
Enables 
targeted 
fertilizer 
application, 
reducing 
excess use
Requires 
frequent soil 
sampling for 
accuracy
Sentinel-2, 
Landsat, 
PRISMA
Bhattacharya 
et al. (2022) 
and Patel 
et al. (2021)
Variable rate 
fertilizer 
application 
(VRT)
GIS helps in 
applying 
fertilizers at 
varying rates 
across fields based 
on nutrient 
requirements
Reduces 
input costs 
and enhances 
soil fertility
High initial 
investment 
in precision 
farming 
equipment
UAV 
(Drones), 
MODIS, 
Sentinel-2
Bongiovanni 
and 
Lowenberg-­
Deboer 
(2004) and 
Pierce and 
Nowak 
(1999)
Remote 
Sensing for 
nutrient 
deficiency 
detection
GIS uses satellite 
imagery to 
identify crop 
nutrient stress 
based on spectral 
indices (NDVI, 
NDRE).
Early 
detection of 
deficiencies 
prevents 
yield loss.
Requires 
calibration 
with 
ground-truth 
data for 
accuracy.
MODIS, 
Sentinel-2, 
Hyperspectral 
Sensors
Zhang et al. 
(2002) and 
Gebbers and 
Adamchuk 
(2010)
Site-specific 
lime and 
gypsum 
application
GIS-based maps 
show soil pH and 
salinity variations 
to guide liming 
and gypsum 
application
Improves soil 
health and 
nutrient 
availability
Requires 
high-­
resolution 
spatial data 
for better 
precision
Landsat, 
PRISMA, 
UAV 
(Drones)
Singh et al. 
(2023) and 
Tomlinson 
(2013)
Crop yield 
monitoring 
and nutrient 
correlation
GIS correlates 
historical yield 
data with soil 
nutrient levels to 
optimize fertilizer 
recommendations
Enhances 
nutrient-use 
efficiency 
and 
site-specific 
management
Needs 
multiple 
years of 
yield and 
soil data for 
accurate 
predictions
UAV 
(Drones), 
MODIS, 
Landsat
Lal et al. 
(2020) and 
Mulla (2013)
Soil organic 
matter and 
carbon 
mapping
GIS integrates 
remote sensing 
data to assess soil 
organic carbon 
and organic matter 
levels
Helps in 
sustainable 
soil fertility 
management 
and carbon 
sequestration
Difficult to 
measure 
sub-surface 
organic 
content 
using remote 
sensing
MODIS, 
Sentinel-2, 
ECOSTRESS
Khan et al. 
(2020) and 
Jin et al. 
(2017)
(continued)
D. Mrudula et al.


---

67
Table 4.1  (continued)
Application
Description
Benefits
Challenges
Satellite data 
sources
References
Micronutrient 
deficiency 
assessment
GIS maps soil 
micronutrient 
variations (Zn, Fe, 
Mn, Cu) to guide 
fertilizer 
application
Supports 
balanced 
fertilization 
and prevents 
hidden 
hunger in 
crops
Requires 
site-specific 
calibration 
for different 
soil types
Sentinel-3, 
Hyperspectral 
Sensors
Gebbers and 
Adamchuk 
(2010) and 
Pierce and 
Nowak 
(1999)
Precision 
irrigation-­
nutrient 
management 
integration
GIS integrates soil 
moisture and 
nutrient maps to 
optimize 
fertigation 
(fertilizer + 
irrigation)
Reduces 
water and 
nutrient 
wastage, 
improving 
crop 
productivity
Requires 
high-tech 
sensors and 
automated 
irrigation 
systems
SMAP, 
Sentinel-1, 
UAV 
(Drones)
Evans and 
Sadler (2008) 
and IPCC 
(2021)
Nutrient 
runoff and 
environmental 
impact 
assessment
GIS identifies 
nutrient runoff 
hotspots to 
minimize 
pollution risks
Prevents 
excess 
fertilizer 
leaching into 
water bodies
Needs 
integration 
with 
hydrological 
models
SRTM, 
ASTER, 
MODIS
Esri (2020) 
and Sharma 
et al. (2022)
Decision 
support 
systems 
(DSS) for 
SSNM
GIS-based DSS 
provides farmers 
with real-time 
recommendations 
on nutrient 
application
Enhances 
decision-­
making for 
optimal 
nutrient use
Requires 
integration 
with IoT and 
farm 
management 
software
Google Earth 
Engine, UAV 
(Drones)
Patel et al. 
(2021) and 
Tomlinson 
(2013)
•	 Remote sensing satellites merge their multispectral and hyperspectral imagery 
with GIS software to create vegetation indices for health monitoring and stress 
detection (Jin et al., 2017).
•	 GIS uses soil moisture evaluation along with rainfall pattern analysis to discover 
drought-affected regions thus helping with proactive management (Lal 
et al., 2020).
•	 GIS spatial modeling enables prediction of pest outbreaks which lets farmers 
take focused pest management steps (García-Salazar et al., 2021).
4.4.4  Soil Health and Fertility Management
GIS supports sustainable soil management through its analysis of several factors 
including:
•	 GIS technology uses mapping to display soil qualities including pH measure-
ments alongside organic matter and nutrient tests to support targeted nutrient 
applications (Mishra et al., 2002; Mishra et al., 2006).
4  The Role of GIS and GPS in Modern Agricultural Practices


---

68
•	 A GIS-based Digital Elevation Model assessment of erosion potential leads to 
predictions of soil damage areas while offering suitable conservation techniques 
(Bhattacharya et al., 2022).
•	 Soil Moisture Monitoring uses satellite images and a Geographic Information 
System to analyze soil moisture levels which leads to improved irrigation plan-
ning (Khan et al., 2020) which is mentioned in Table 4.2.
4.4.5  Water Resource and Irrigation Management
Through GIS stakeholders achieve better water conservation and improved irriga-
tion efficiency because of the following elements:
•	 GIS uses data integration to combine meteorologic information with soil mois-
ture measurements with evapotranspiration data to enhance exact irrigation pro-
cedures thereby cutting down water loss (Jones et al., 2018).
•	 Through GIS technology researchers can map recharge zones as well as monitor 
groundwater levels and choose sites for rainwater harvesting locations 
(IPCC, 2021).
•	 GIS systems combine historical records and terrain inspection to build flood  
hazard assessments that guide proper drainage infrastructure planning (Patel 
et al., 2021).
4.4.6  Climate Change and Disaster Management
GIS serves as a fundamental tool that helps reduce risks affecting agricultural set-
tings due to climate change:
•	 GIS systems use climate models together with precipitation data to forecast 
drought areas which helps organizations develop disaster preparedness strategies 
(Esri, 2020).
•	 GIS-based simulation models through Cyclone and Storm Impact Analysis 
enable prediction of cyclone paths alongside agricultural damage estimation 
(Sharma et al., 2022).
•	 Through GIS technology operators can identify locations vulnerable to wildfire 
which allows them to lower potential agricultural and forestry system losses 
(Steiniger & Hunter, 2013).
D. Mrudula et al.


---

69
Table 4.2  Application of GIS in Soil Health and Fertility Management
Application
Description
Benefits
Challenges
Satellite Data 
Sources
References
Soil mapping 
and 
classification
GIS is used to 
create soil maps 
that classify 
different soil 
types based on 
texture, 
composition, and 
fertility
Improves land 
management 
and crop 
selection
High-­
resolution 
mapping 
requires 
advanced 
satellite 
imagery and 
computing 
power
Landsat, 
Sentinel-2, 
MODIS
Khan et al. 
(2020) and 
Tomlinson 
(2013)
Soil nutrient 
analysis
GIS integrates 
data from soil 
tests to assess 
nutrient levels 
(Nitrogen, 
Phosphorus, 
Potassium) and 
guides site-­
specific fertilizer 
application
Reduces 
excessive 
fertilizer use 
and enhances 
crop yield
Requires 
frequent soil 
testing and 
accurate 
geospatial 
data
Sentinel-2, 
SMAP, 
PRISMA
Bhattacharya 
et al. (2022) 
and Patel 
et al. (2021)
Soil erosion 
risk 
assessment
GIS-based digital 
elevation models 
(DEM) are used 
to identify areas 
prone to soil 
erosion, helping 
in the 
implementation 
of conservation 
practices
Helps in 
implementing 
soil 
conservation 
techniques like 
terracing and 
contour 
farming
Accuracy 
depends on 
high-quality 
topographic 
data and 
DEM 
resolution
SRTM, 
ASTER, 
LIDAR
Bhattacharya 
et al. (2022) 
and Esri 
(2020)
Soil moisture 
monitoring
GIS combines 
satellite data with 
field observations 
to track soil 
moisture levels, 
improving 
irrigation 
management
Reduces water 
wastage and 
enhances 
irrigation 
efficiency
Limited 
real-time 
data in 
remote 
agricultural 
regions
SMAP, 
Sentinel-1, 
AMSR-E
Khan et al. 
(2020) and 
Evans and 
Sadler (2008)
Soil pH and 
salinity 
mapping
GIS techniques 
analyze the 
spatial 
distribution of 
soil pH and 
salinity to 
suggest 
corrective 
measures such as 
liming or gypsum 
application
Improves soil 
health and 
supports 
sustainable 
agriculture
Requires 
regular field 
validation 
for accurate 
mapping
MODIS, 
PRISMA, 
Landsat
Singh et al. 
(2023) and 
Zhang et al. 
(2002)
(continued)
4  The Role of GIS and GPS in Modern Agricultural Practices


---

70
Table 4.2  (continued)
Application
Description
Benefits
Challenges
Satellite Data 
Sources
References
Land 
suitability 
analysis
GIS evaluates 
soil properties for 
specific crop 
suitability, 
optimizing land 
use planning
Ensures 
efficient use of 
land resources 
and maximizes 
productivity
Requires 
integration 
of multiple 
datasets such 
as climate, 
soil, and 
topography
Landsat, 
Sentinel-2, 
MODIS
Gebbers and 
Adamchuk 
(2010) and 
Longley et al. 
(2015)
Soil carbon 
and organic 
matter 
analysis
GIS is applied to 
assess soil 
organic matter 
content and 
carbon 
sequestration 
potential for 
sustainable soil 
management
Helps in 
carbon credit 
assessments 
and 
sustainable 
farming 
practices
Remote 
sensing 
techniques 
have 
limitations 
in detecting 
subsurface 
organic 
matter
MODIS, 
ECOSTRESS, 
Sentinel-2
Lal et al. 
(2020) and 
Pierce and 
Nowak 
(1999)
Precision 
fertilizer 
application
GIS enables 
site-specific 
nutrient 
management by 
integrating soil 
test data with 
GPS-based 
application 
systems
Minimizes 
input costs and 
prevents 
over-­
application of 
fertilizers
Requires 
expensive 
precision 
farming 
equipment
Sentinel-2, 
UAV 
(Drones), 
MODIS
Bongiovanni 
and 
Lowenberg-­
Deboer 
(2004) and 
Patel et al. 
(2021)
Soil 
compaction 
analysis
GIS-based spatial 
analysis helps 
monitor soil 
compaction 
levels, guiding 
appropriate 
tillage practices
Reduces soil 
degradation 
and improves 
root 
penetration for 
better crop 
growth
Requires 
advanced 
remote 
sensing 
technology 
for 
large-scale 
assessment
Sentinel-1, 
UAV 
(Drones), 
LIDAR
Sharma et al. 
(2022) and 
Mulla (2013)
Drought-­
prone area 
identification
GIS integrates 
climate and soil 
moisture data to 
map drought-­
prone regions, 
aiding in water 
management 
strategies
Enhances 
drought 
preparedness 
and water 
conservation 
planning
Data 
availability 
issues in 
certain 
regions 
impact the 
accuracy of 
drought 
models
MODIS, 
SMAP, 
Sentinel-3
Jin et al. 
(2017) and 
IPCC (2021)
D. Mrudula et al.


---

71
4.4.7  Agricultural Land Use Planning and Management
Through its functionality, GIS enables the best possible planning of agricultural 
land uses.
•	 Zoning Agricultural Land involves a process of finding suitable crop regions by 
identifying areas fitted for specific farming produce according to soil features 
and environmental conditions (Tomlinson, 2013).
•	 Urban Agriculture Development: GIS maps available land for rooftop farming 
and vertical agriculture in cities (Longley et al., 2015).
•	 Through land degradation monitoring GIS provides tracking capabilities that 
direct reforestation program implementation.
4.4.8  Livestock Management and Pasture Monitoring
The adoption of GIS technology provides animal husbandry operations with 
improved productiveness while implementing sustainable practices.
•	 GIS tracks the health of grasses and other vegetation in pastoral grazing areas to 
maintain sound feeding environments for animals (García-Salazar et al., 2021).
•	 GIS with integrated GPS collar systems enables tracking of livestock movements 
to minimize losses while stopping herds from overgrazing (Mohanty et al., 2024).
•	 GIS-based epidemiological maps assist in disease outbreak surveillance to moni-
tor and stop disease transmission (Bhattacharya et al., 2022).
4.4.9  Supply Chain and Market Analysis
Through GIS capabilities agribusiness companies enhance their supply chain opera-
tions as well as market accessibility:
•	 Through crop harvest planning functions GIS identifies harvesting times and 
transportation routes which minimizes waste after harvest according to Patel 
et al. (2021).
•	 GIS systems conduct cold chain optimization by displaying storage sites and 
transportation paths to cut down spoilage risks for perishable agricultural prod-
ucts (IPCC, 2021).
•	 GIS integrates market price data and production trends to deliver valuable infor-
mation for product selling decisions to farmers (Jones et al., 2018).
4  The Role of GIS and GPS in Modern Agricultural Practices


---

72
4.5  Challenges of GIS in Agriculture
	 1.	 The implementation costs of GIS infrastructure along with satellite imagery 
and software and hardware expenses make it difficult for small or marginal 
farmers to acquire such systems.
	 2.	 Many farmers together with agricultural professionals face difficulties adopting 
GIS applications because their training levels remain incomplete in GIS 
applications.
	 3.	 Data integration problems occur when agricultural professionals need to unify 
satellite images alongside field survey results with weather reports because it 
demands complex software processing and platform interoperability.
	 4.	 Lack of proper internet networks and digital structures within rural and remote 
locations prevents immediate access to GIS applications.
	 5.	 The sharing of agricultural data between platforms triggers privacy and security 
problems regarding data rights alongside the possibility of misusing this data.
	 6.	 Some GIS datasets include free satellite imagery with limited resolution and 
old information that reduces the accuracy of decision-making.
	 7.	 Implementing GIS-based solutions throughout extensive regions proves diffi-
cult due to the high costs needed to invest in both infrastructures along with 
software applications.
	 8.	 Acceptance of external data sources poses challenges to GIS applications 
because it relies on third-party satellite providers who frequently set price rates 
for high-resolution imagery that affects user accessibility.
	 9.	 Remote sensing data quality utilized in GIS applications can be damaged by 
Environmental and Weather Constraints such as cloud cover during satellite 
imagery collection and extreme weather events as well as natural disasters.
	10.	 Regulatory and policy barriers present throughout some areas create challenges 
for the adoption of GIS in agriculture by restricting geospatial data collection 
and usage.
4.6  GPS (Global Positioning System)
The Global Positioning System (GPS) functions as a satellite navigation system that 
generates spatiotemporal data across the entire surface of the Earth. The United 
States Department of Defense developed GPS in the 1970s and completed its full 
operational status in 1993 which now serves various civilian functions such as agri-
culture combined with surveying and navigation and mapping applications 
(Hofmann-Wellenhof et al., 2008). The system delivers persistent real-time precise 
position information which multiple sectors need including aviation engineering 
alongside maritime operations as well as personal location assistance and scientific 
investigation.
D. Mrudula et al.


---

73
Fig. 4.2  Working Principles of GPS
4.6.1  Working Principles of GPS
Trilateration determines the receiver position by using signals that come from mul-
tiple satellites within the GPS. The operation of GPS operates through the following 
main features which is mentioned in Fig. 4.2.
4.6.1.1  Satellite Constellation
The GPS relies on at least 24 operating satellites which orbit Earth from six various 
planes positioned at 20,200 km above the surface. The satellites maintain a constant 
transmission of data that provides their current position details and timing informa-
tie (Kaplan & Hegarty, 2005). At each point on Earth at any time four satellites 
ought to be visible for GPS use.
4.6.1.2  Signal Transmission and Reception
Every satellite broadcasts encoded radio waves utilizing frequencies including L1, 
L2 and L5. These signals include:
•	 Pseudorandom Code: A unique identifier for each satellite.
•	 Ephemeris Data: Information about the satellite’s precise orbit and health status.
•	 Almanac Data: General information about all GPS satellites and their orbits.
4  The Role of GIS and GPS in Modern Agricultural Practices


---

74
A GPS receiver detects satellite signals which enables distance computation by ana-
lyzing the signal transmission to reception time delay (Parkinson & Spilker, 1996). 
A GPS device determines its location relative to satellites through radio wave speed 
constancy which enables it to calculate its position relative to each satellite.
4.6.1.3  Trilateration for Positioning
The precise determination of GPS location requires signals from at least four satel-
lites to be received by a GPS receiver.
	1.	 The very first satellite enables the establishment of a probable location.
	2.	 The second and third satellites refine the position.
	3.	 A fourth GPS satellite engages in timing error correction operations that improve 
precision. (Mishra & Nagarajan, 2011).
4.6.1.4  Error Corrections
Three significant error factors including ionospheric and atmospheric delays in 
addition to satellite clock errors and signal multipath interference affect GPS accu-
racy. The accuracy of GPS positioning improves when Real-Time Kinematic (RTK) 
GPS and Differential GPS (DGPS) work together through ground-based reference 
stations (Leick, 2015). The system no longer applies any restrictions through 
Selective Availability (SA) controls that were employed to diminish civilian preci-
sion before 2000 when it was discontinued in favor of enabling better public 
GPS use.
4.6.2  GPS-Enabled Equipment and Devices
The implementation of GPS technology within different equipment along with 
devices has introduced radical transformations to multiple industrial sectors. Main 
GPS-enabled equipment consists of several important devices:
4.6.2.1  Handheld GPS Devices
Outdoor navigation and surveying as well as geocaching operations utilize handheld 
GPS receivers which include models from Garmin and Magellan (El-Rabbany, 
2002). Handheld GPS receivers provide users with top accuracy levels and portabil-
ity benefits that prove useful for hikers along with surveyors and emergency 
response workers.
D. Mrudula et al.


---

75
4.6.2.2  GPS in Smartphones and Wearables
Current smartphone technology and wearable devices apply Assisted GPS (A-GPS) 
functionality which improves location precision through a combination of satellite 
data with mobile network signals and wireless connectivity (Dardari et al., 2015). 
The popular technology companies Apple, Samsung, and Fitbit enable GPS capa-
bilities in their products for users to track fitness goals and access navigation while 
also providing emergency location features.
4.6.2.3  GPS in Agriculture (Precision Farming)
The GPS technology serves precision agriculture by enabling automated tractor 
guidance and field mapping as well as variable rate technology applications (Zhang 
et  al., 2002). Weather conditions allow farmers to make better decisions about 
resource allocation and develop successful operations that maximize yield and min-
imize expenses.
4.6.2.4  GPS in Transportation
GPS enhances transportation operations as a necessity for vehicle navigation and 
fleet management and aviation services. Advanced driver-assistance systems 
(ADAS) rely on GPS data for performing routes more efficiently while preventing 
accidents according to Schiller and Voisard (2008). Both maritime and aviation 
industry sectors utilize GPS to perform safe navigation operations which result in 
improved operational efficiency together with enhanced safety.
4.6.2.5  GPS in Surveying and Mapping
The main purpose of high-precision GPS receivers is to execute geodetic surveying 
and create precise land parcel maps. RTK GPS systems reach a precision standard 
of centimeters which makes them optimal tools for infrastructure projects and 
cadastral mapping and urban planning applications (Grewal et al., 2001). Surveyors 
employ GPS technology for boundary determination, topographic mapping, and 
construction site analysis.
4.6.3  Accuracy and Precision in Location-Based Applications
GPS accuracy and precision stand on three main variables how satellites align with 
one another and how well the atmosphere performs and the quality of receiving 
equipment.
4  The Role of GIS and GPS in Modern Agricultural Practices


---

76
4.6.3.1  Factors Affecting GPS Accuracy
•	 The way satellites position themselves in space determines the exactness with 
which devices can determine locations.
•	 Signal delays occur because of two main atmosphere-related issues called iono-
spheric delays and atmospheric delays.
•	 GPS signals reflect from architectural frameworks and structures thus causing 
positioning errors in a phenomenon known as multipath effects.
•	 Receiver Clock Errors consist of timing errors which occur when receivers main-
tain different levels of synchronization with satellites (Hofmann-Wellenhof 
et al., 2008).
4.6.3.2  Methods for Improving GPS Accuracy
•	 Differential GPS (DGPS) enables positioning corrections through ground-based 
reference stations which produces errors less than one meter.
•	 The signaling technology of RTK GPS achieves high-quality positioning mea-
surements with centimeter-level precision through carrier-phase correction 
methods.
•	 The Wide Area Augmentation System (WAAS) functions as a satellite-based 
enhancement system to advance GPS precision particularly for aviation 
requirements.
•	 Using Multiple Satellite Systems mentioned as GLONASS Galileo and BeiDou 
together with Multi-Constellation GNSS results in improved accuracy and sys-
tem reliability (Kaplan & Hegarty, 2005).
4.6.4  Applications of GPS in Agriculture
4.6.4.1  Precision Farming
GPS mapping technologies allow farmers to optimize input usage because they cre-
ate field maps which enhance the application of fertilizers pesticides and water. The 
utilization of GPS results in improved resource utilization efficiency as well as 
increased productivity (Zhang et al., 2002).
4.6.4.2  Automated Tractor Guidance
The combination of GPS-based steering systems makes operations more efficient 
by avoiding double work while preventing unnecessary input consumption. 
Automated tractor steering systems use GPS technology to produce neat rows and 
thus reduce both soil compression and fuel expenses (Auernhammer, 2001).
D. Mrudula et al.


---

77
4.6.4.3  Yield Monitoring and Mapping
The GPS-based yield monitoring system analyzes crop yield information from vari-
ous field areas to enable farmers in developing effective planting and fertilizer plans 
(Pierce & Nowak, 1999).
4.6.4.4  Variable Rate Technology (VRT)
GPS supports the delivery of specific fertilizer amounts along with pesticide appli-
cations and seed quantities through field-specific variability measurement. The uti-
lization of GPS technology optimizes resource investments and maximizes 
agricultural return potential according to Bongiovanni and Lowenberg-Deboer 
(2004). The research into bulk material handling systems demonstrates the need for 
equipment parameter optimization which leads to improved operational perfor-
mance together with diminished energy utilization. Material flow direction depends 
on the rotary valve’s 2.13  kg/s discharge rate at 100  rpm speed which together 
ensure continuous feeding of subsequent processing units. A centrifugal turbo 
blower functions as the pneumatic force provider to transport materials through its 
delivery of 2.70 kPa total pressure capacity and 0.36 m3/s volumetric air flow rate at 
2466 rpm. The designed screw conveyor handles bulk fertilizers at 11.70 kg/s while 
using 3.902 kW of power to perform its mass discharge function. The fertilizer bin 
serves to unload materials through a 40-degree angle of repose and stores 1.20 tons 
of material effectively. The optimal adjustment of these controlling elements pro-
duces better operational results which decreases equipment deterioration and 
increases material transport effectiveness within fertilizer handling systems (Ishola 
et al., 2013).
Components
Parameters
Specifications
Rotary valve
Discharge rate
2.13 kg/s
Speed
100 rpm
Centrifugal turbo blower
Total pressure capacity
2.70 kPa
Volumetric air flow rate
0.36 m3/s
Speed
2466 rpm
Power required
3.27 kW
Screw conveyor
Mass discharge rate
11.70 kg/s
Power required
3.902 kW
Fertilizer bin
Angle of repose
400
Capacity
1.20 tons
4.6.4.5  Soil Sampling and Field Mapping
GPS enables researchers to acquire soil samples with precision therefore enabling 
better crop management and optimized resource utilization (Gebbers & 
Adamchuk, 2010).
4  The Role of GIS and GPS in Modern Agricultural Practices


---

78
4.6.4.6  Livestock Tracking
The combination of GPS technology with tracking devices assists farmers in moni-
toring how livestock roam their pastures and maintain health while tracking grazing 
activities effectively (Trotter et al., 2010).
4.6.4.7  Irrigation Management
GPS-based information helps farmers create efficient irrigation routines while also 
revealing moisture patterns and distributing water correctly throughout their agri-
cultural land (Evans & Sadler, 2008).
4.6.4.8  Farm Machinery Tracking
The implementation of GPS systems enables equipment-related performance track-
ing and usage tracking as well as maintenance issue detection to enhance opera-
tional performance.
4.6.5  Challenges in GPS Technology
	1.	 GPS signals experience weak reception and jamming problems because they 
face blocking interference from both natural and artificial elements along with 
electronic jamming.
	2.	 The reflections of GPS signals from buildings as well as water bodies and other 
construction structures result in  location estimation errors known as 
Multipath Errors.
	3.	 Atmospheric Delays occur because changes in ionospheric and tropospheric 
conditions create delays that reduce GPS system accuracy.
	4.	 The GPS signals struggle to reach locations inside buildings and those located 
under the earth’s surface or deep forest regions.
	5.	 The positioning accuracy diminishes when satellites have poor arrangements and 
when positioning signals are blocked by urban structures or mountainous terrain.
	6.	 The continuous operation of GPS on smartphones along with wearable devices 
rapidly reduces their battery power due to sustained usage.
	7.	 Security and spoofing threats exist because cyber attacks target GPS location 
data to commit acts of fraud.
	8.	 The dependency on external infrastructure becomes an issue since GPS opera-
tions require support from ground control stations for satellite maintenance 
alongside substantial maintenance costs.
	9.	 Large-scale GPS tracking of users generates privacy and ethical problems about 
how organizations handle location-based data.
D. Mrudula et al.


---

79
4.7  Integration of GIS and GPS
The integration of Geographic Information Systems (GIS) with Global Positioning 
Systems (GPS), spatial data, remote sensing (RS), and advanced analytical tools has 
resulted in significant improvements in agricultural and environmental decision-­
making practices. The combination of these technological elements enables the cre-
ation of an intelligent Spatial Decision Support System (SDSS) that serves both 
policy planners and farmers working on intricate spatial matters such as pest super-
vision with disease outbreak management and irrigation methods and fertilization 
techniques. Each system within DSSAT and InfoCrop within Traditional Decision 
Support Systems allows policymakers to enhance agricultural practice through sim-
ulations of fertilizer use combined with irrigated scheduling and seed planting peri-
ods for improved crop outcomes (Yang et al., 2003). Additional capabilities emerge 
from linking GIS with DSS through an advanced SDSS that provides users access 
to overlay spatial thematic data layers and enables identification of different agro-­
ecological regions followed by improved productivity through better input param-
eter adjustments including fertilizer dosage and crop variety selection.
The integration of GIS and RS technology proves essential for agricultural moni-
toring while helping to detect shortcomings which include both nutritional and 
water resources and insect-related causes. The precision agricultural operations of 
targeted pesticide application combined with growing operations and harvest tasks 
become possible through field-specific data collection by GPS-enabled sensors. The 
use of GIS and RS methods for mapping disease clusters enables the development 
of early warning systems along with prediction models to lower agricultural damage 
by foreseeing possible outbreak patterns. GIS combines soil sample records from 
nation-level and state-level to analyze spatial data through geospatial methods that 
create interpolated maps of soil information. Precision agriculture benefits from this 
information to make better decisions regarding crop selection along with input man-
agement practices and yield forecasting methods.
Geographic Information Systems assists Himachal Pradesh farmers who practice 
rain-fed agriculture by identifying suitable irrigation sites through mapping the 
natural slopes for building water conservation structures like tanks and rain collec-
tion systems. Multispectral and hyperspectral remote sensing data allows research-
ers to gain valuable knowledge about crop health and soil conditions and stress 
patterns which leads to advanced approaches for precise fertilizer and pesticide 
usage (Barnes & Baker, 2000; Barroso et al., 2008; Hinzman et al., 1986; Lelong 
et al., 1998; Pal & Mather, 2003; Singh et al., 2007; Tilling et al., 2007). By creating 
climatic grids and Digital Elevation Models (DEM) the technology supports the 
detection of optimal growth conditions for agricultural purposes. The changing pat-
terns of apple cultivation zones indicate environmental modifications while GIS 
offers solutions to discover suitable locations for horticultural production.
Real-time data collection during road and irrigation network and natural features 
mapping is enabled by mobile mapping technology which unites aerial photography 
with GPS and GIS (Cooper & Cross, 1995; Everitt et al., 1996; Kane & Ryan, 
1998). Agricultural planning receives benefits from GPS-based mapping that helps 
4  The Role of GIS and GPS in Modern Agricultural Practices


---

80
accurately place trees as well as land parcels and water sources for establishing 
sustainable land management practices. The combined use of GPS and GIS within 
infrastructure development enables mapping of road networks and vehicle tracking 
alongside prompt database modification. Mobile mapping technology advancement 
reduces time and cost required to collect geospatial data which in turn facilitates 
better decisions about agriculture and disaster response and environmental protec-
tion (Novak, 1993; Li, 1997). Workers in the field of policy together with farmers 
can enhance resource utilization and agricultural production rates by implementing 
data-based strategies that also decrease agricultural threats with the help of GIS 
along with GPS and RS.
4.8  Conclusion
Geographic Information Systems (GIS) combined with Global Positioning Systems 
(GPS) led to a transformation in agricultural procedures that established precision 
agriculture as a mainstream practice. The tools enable farmers to conduct data-­
based decision-making which leads to optimized resource management results in 
better production and environmental protection. GIS technology delivers powerful 
spatial analytics software that helps farmers monitor their land features in addition 
to soil health and crop conditions and water reservoirs. Through its precise position 
data services GPS enables farmers to implement specific applications like variable 
rate applications, automated tractor steering along with yield monitoring. Through 
their integration with RS and advanced analytical tools GPS and GIS develop a 
strong system for precision agriculture. Real-time data collection combines with 
crop monitoring and yield prediction functions in addition to resource management 
efficiency through this integrated system. The ability of farmers to handle field spa-
tial and temporal differences through improved crop management allows them to 
minimize wasted inputs while practicing sustainable farming effectively. These 
technologies require challenges for their widespread acceptance. High implementa-
tion expenses coupled with limited training levels, data unification complications 
and restricted internet connectivity in rural sections make widespread adoption dif-
ficult to achieve. Data privacy issues coupled with security concerns and quality 
matters about remote sensing data create additional implementation hurdles. The 
substantial opportunities that GIS and GPS technologies provide to agriculture 
exceed their construction barriers in solving worldwide food security problems as 
well as supporting climate adaptation and protecting natural resources. Modern 
agriculture requires GIS and GPS tools as essential components that lead the trans-
formation to better productive farming systems with enhanced efficiency and sus-
tainability outcomes. Additional processing improvements in geographic 
information systems and global positioning systems technologies will merge them 
with advanced systems to improve agricultural decision-making processes which 
will guarantee food security and environmental sustainability for the increasing 
global population.
D. Mrudula et al.


---

81
References
Auernhammer, H. (2001). Precision farming—The environmental challenge. Computers and 
Electronics in Agriculture, 30(1–3), 31–43. https://doi.org/10.1016/S0168-­1699(00)00153-­8
Barnes, E. M., & Baker, M. G. (2000). Multispectral data for monitoring soil moisture status and 
crop condition. Remote Sensing of Environment, 71(2), 233–242.
Barroso, J., Guérif, M., & MacDonald, R. B. (2008). Monitoring wheat nitrogen status from hyper-
spectral reflectance data: Effect of water stress on prediction algorithms. Remote Sensing of 
Environment, 112(3), 1086–1102.
Bhattacharya, B., Mukherjee, A., & Sarkar, D. (2022). Digital elevation model-based soil ero-
sion risk assessment for conservation planning. Journal of Environmental Management, 307, 
114567. https://doi.org/10.1016/j.jenvman.2022.114567
Bongiovanni, R., & Lowenberg-Deboer, J. (2004). Precision agriculture and sustainability. 
Precision Agriculture, 5(4), 359–387. https://doi.org/10.1023/B:PRAG.0000040806.39604.aa
Burrough, P. A., & McDonnell, R. A. (1998). Principles of geographical information systems. 
Oxford University Press.
Cooper, M. A., & Cross, P. A. (1995). Dynamic positioning and navigation using GPS and GIS. In 
Proceedings of the 1995 international symposium on GPS (pp. 214–220).
Dardari, D., Falletti, E., & Luise, M. (2015). Satellite and terrestrial radio positioning techniques: 
A signal processing perspective. Academic.
El-Rabbany, A. (2002). Introduction to GPS: The global positioning system. Artech House.
Esri. (2020). GIS in agriculture: Applications and advancements. https://www.esri.com/.
Evans, R. G., & Sadler, E. J. (2008). Methods and technologies to improve the efficiency of water 
use. Water Resources Research, 44(W00E04). https://doi.org/10.1029/2007WR006200
Everitt, J. H., Escobar, D. E., & Davis, M. R. (1996). Reflectance and image characteristics of 
black mangrove (Avicennia germinans). Environmental Monitoring and Assessment, 41(3), 
251–267.
García-Salazar, J. A., Acosta-Gallegos, J. A., & Ramírez-Vallejo, P. (2021). GIS spatial modeling 
for pest outbreak predictions in agriculture. Agricultural Systems, 192, 103182. https://doi.
org/10.1016/j.agsy.2021.103182
Gebbers, R., & Adamchuk, V. I. (2010). Precision agriculture and food security. Science, 327(5967), 
828–831. https://doi.org/10.1126/science.1183899
Gorelick, N., Hancher, M., Dixon, M., Ilyushchenko, S., Thau, D., & Moore, R. (2017). Google 
earth engine: Planetary-scale geospatial analysis for everyone. Remote Sensing of Environment, 
202, 18–27. https://doi.org/10.1016/j.rse.2017.06.031
Grewal, M. S., Weill, L. R., & Andrews, A. P. (2001). Global positioning systems, inertial naviga-
tion, and integration. Wiley.
Hinzman, L. D., Kane, D. L., Gieck, R. E., & Everett, K. R. (1986). Hydrologic and thermal prop-
erties of the active layer in the Alaskan Arctic. Cold Regions Science and Technology, 13(3), 
195–202.
Hofmann-Wellenhof, B., Lichtenegger, H., & Collins, J. (2008). Global positioning system: 
Theory and practice. Springer.
IPCC (2021) Climate change and water management in agriculture. https://www.ipcc.ch/.
Ishola, T. A., Yahya, A., Shariff, A. M., & Aziz, S. A. (2013). An RFID-based variable rate technol-
ogy fertilizer applicator for tree crops. Journal of Applied Sciences, 13(3), 409–415.
Jin, X., Kumar, L., Li, Z., Feng, H., Xu, X., Yang, G., & Wang, J. (2017). A review of data assimila-
tion of remote sensing and crop models. European Journal of Agronomy, 92, 141–152. https://
doi.org/10.1016/j.eja.2017.11.002
Jones, J.  W., Hoogenboom, G., Porter, C.  H., Boote, K.  J., Batchelor, W.  D., Hunt, L.  A., & 
Wilkens, P. W. (2018). The DSSAT cropping system model. European Journal of Agronomy, 
100, 23–31. https://doi.org/10.1016/j.eja.2017.08.003
Kane, R., & Ryan, B. (1998). Utilizing GPS and aerial imagery for precise mapping of tree popula-
tions. Journal of Forestry Research, 25(1), 45–52.
4  The Role of GIS and GPS in Modern Agricultural Practices


---

82
Kaplan, E.  D., & Hegarty, C. (2005). Understanding GPS: Principles and applications. 
Artech House.
Karada, M. S., Bajpai, R., Singh, M., Singh, A. K., Agnihotri, D., & Singh, B. K. (2023). A review 
on advances in agriculture and agroforestry with GPS and GIS. International Journal of Plant 
& Soil Science, 35(6), 150–160.
Khan, S., Abbas, A., & Rana, T. (2020). Soil moisture assessment using GIS techniques. 
Environmental Earth Sciences, 79, 431. https://doi.org/10.1007/s12665-­020-­09149-­5
Lal, R., Reicosky, D. C., & Hanson, J. D. (2020). Evolution of the soil carbon pool for environ-
mental sustainability. In Advances in agronomy (Vol. 162, pp. 1–32). https://doi.org/10.1016/
bs.agron.2020.03.001
Leick, A. (2015). GPS satellite surveying. Wiley.
Lelong, C. C. D., Pinet, P. C., & Poilvé, H. (1998). Hyperspectral imaging for the assessment of 
wheat nitrogen status. Remote Sensing of Environment, 66(2), 179–193.
Li, R. (1997). Mobile mapping—An emerging technology for spatial data acquisition. 
Photogrammetric Engineering and Remote Sensing, 63(9), 1085–1092.
Longley, P. A., Goodchild, M. F., Maguire, D. J., & Rhind, D. W. (2015). Geographic information 
systems and science. Wiley.
Lutz, W., Sanderson, W., & Scherbov, S. (1997). Doubling of world population unlikely. Nature, 
387, 803–805.
Mishra, S. S., & Nagarajan, R. (2011). Spatio-temporal drought assessment in Tel river basin 
using standardized precipitation index (SPI) and GIS. Geomatics, Natural Hazards and Risk, 
2(1), 79–93.
Mishra, G. N., Mishra, U. K., & Sahu, S. K. (2002). Macro and micronutrient status of the soils 
of Orissa. IFFCO.
Mishra, G. N., Rout, K. K., & Sahu, S. K. (2006). Nutrient status of soils of Orissa. In G. N. Mitra 
(Ed.), Nutrient management of crops in soils of Orissa (pp. 19–44).
Mohanty, A. K., Rao, T. K., Harisha, K. S., Agme, R., Gogoi, C., & Velu, C. M. (2024). IoT 
applications for livestock management and health monitoring in modern farming. Educational 
Administration: Theory and Practice, 30(4), 2141–2153.
Mulla, D. J. (2013). Twenty-five years of remote sensing in precision agriculture: Key advances 
and remaining knowledge gaps. Biosystems Engineering, 114(4), 358–371. https://doi.
org/10.1016/j.biosystemseng.2012.08.009
Novak, K. (1993). Mobile mapping and geographic information systems integration. Geocarto 
International, 8(4), 5–15.
Pal, M., & Mather, P. M. (2003). An assessment of the effectiveness of decision tree methods for 
land cover classification. Remote Sensing of Environment, 86(4), 554–565.
Parkinson, B. W., & Spilker, J. J. (1996). Progress in astronautics and aeronautics: global posi-
tioning system: Theory and applications (Vol. 164). American Institute of Aeronautics and 
Astronautics.
Patel, R., Sharma, M., & Verma, S. (2021). Challenges in GIS adoption for sustainable agriculture. 
International Journal of Precision Agriculture, 5(2), 89–103.
Pierce, F. J., & Nowak, P. (1999). Precision farming and environmental benefits. Journal of Soil 
and Water Conservation, 54(2), 131–137.
Schiller, J., & Voisard, A. (2008). Location-based services. Morgan Kaufmann.
Sharma, M., Ghosh, S., & Patel, R. (2022). GPS-guided tractors for sustainable farming. 
Agricultural Engineering Today, 46(1), 12–23.
Singh, R. P., Roy, S., & Kogan, F. (2007). Vegetation and temperature condition indices from 
NOAA AVHRR data for drought monitoring over India. International Journal of Remote 
Sensing, 24(22), 4393–4402.
Singh, M. S., Bajpai, R., Agnihotri, D., & Singh, B. K. (2023). Advances in agriculture and agro-
forestry with GPS and GIS. International Journal of Plant & Soil Science, 35(6), 150–160.
Sood, K., Singh, S., Rana, R. S., Rana, A., Kalia, V., & Kaushal, A. (2015, October). Application 
of GIS in precision agriculture. Paper presented as lead lecture in national seminar on Precision 
Farming Technologies for High Himalayas (pp. 04–05).
D. Mrudula et al.


---

83
Steiniger, S., & Hunter, A.  J. S. (2013). The use of GIS in agricultural decision support sys-
tems. Computers and Electronics in Agriculture, 96, 63–74. https://doi.org/10.1016/j.
compag.2013.04.015
Tilling, A. K., O’Leary, G. J., & McCaskill, M. R. (2007). Remote sensing of nitrogen status in 
wheat crops. Remote Sensing of Environment, 110(2), 157–166.
Tomlinson, R. (2013). Thinking about GIS: Geographic information system planning for manag-
ers. ESRI Press.
Tripathi, K. S., Gautam, K., Dwivedi, S., & Pandey, C. S. (2023). Precision agriculture: Need, 
components, opportunities, steps and constraints in Indian agriculture. In Modern agronomy-­
theory and practices (p. 19). Navi Publications.
Trotter, M.  G., Lamb, D.  W., Hinch, G.  N., & Guppy, C.  N. (2010). GPS tracking of live-
stock: Benefits and challenges. Animal Production Science, 50(9), 616–621. https://doi.
org/10.1071/AN09154
Yang, C., Everitt, J. H., & Bradford, J. M. (2003). Hyperspectral remote sensing for site-specific 
management in agriculture. Journal of Precision Agriculture, 4(4), 351–362.
Yousefi, M. R., & Razdari, A. M. (2015). Application of GIS and GPS in precision agriculture (a 
review). International Journal of Advanced Biological and Biomedical Research, 3(1), 7–9.
Zhang, N., Wang, M., & Wang, N. (2002). Precision agriculture—A worldwide overview. 
Computers and Electronics in Agriculture, 36(2–3), 113–132. https://doi.org/10.1016/
S0168-­1699(02)00100-­7
Zhang, C., and Kovacs, J.M. (2012). The application of small unmanned aerial systems for pre-
cision agriculture: a review. Precision Agriculture, 13 (693–712). https://doi.org/10.1007/
s11119-­012-­9274-­5
Zhao, Y., Liu, Z., & Lin, W. (2019). Temporal GIS data for crop monitoring. Journal of 
Environmental Informatics, 34(3), 54–67. https://doi.org/10.3808/jei.201900399
4  The Role of GIS and GPS in Modern Agricultural Practices
