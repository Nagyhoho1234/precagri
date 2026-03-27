# Chapter 13: The Potential of Remote Sensing in Modern Agriculture

*Source: AI & Data Sciences for PA, pages 277-299*

275
© The Author(s), under exclusive license to Springer Nature Switzerland AG 2026
S. Fiaz et al. (eds.), Artificial Intelligence and Data Sciences for Precision 
Agriculture, https://doi.org/10.1007/978-3-032-12770-9_13
Chapter 13
The Potential of Remote Sensing 
in Modern Agriculture
Waseem Ahmad, Muhammad Jamil, Bareera Jabbar, Faheem Ahmad, 
Syeda Laraib Bukhari, and Sabahat Jabeen
Abstract  Remote sensing (RS) has revolutionized modern agriculture by deliver-
ing timely, accurate, and scalable data to enhance decision-making in crop produc-
tion and land management. In this chapter, we provide a comprehensive overview 
of the applications of remote sensing in modern agriculture structured into four core 
domains: crop monitoring, precision agriculture, crop health assessment, land use 
and land management. Initially, we summarized the fundamental knowledge of 
remote sensing including types of sensors, platforms and principle followed by 
applications. In crop monitoring, we covered how unmanned air vehicles (UAVs) 
based sensors facilitate the tracking of crops growth stages, yield forecasting and 
spatiotemporal variability analysis. RS has enabled the precision agriculture to site 
specific interventions like variable rate input application, irrigation scheduling, and 
soil nutrient mapping. Research focused on enhanced field boundary detection, land 
cover classification, and sustainable resource planning has helped in land use and 
natural resource management. Crop health management harnesses RS in early  
disease outbreak detection, weed management, pest and disease surveillance. 
W. Ahmad 
IMPLANTEUS Graduate School, The Institute of Agrosciences, Environment and Health, 
Avignon University, Avignon, France 
M. Jamil (*) 
Department of Botany, The Islamia University of Bahawalpur, Bahawalpur, Pakistan
e-mail: muhammadjamil@iub.edu.pk 
B. Jabbar 
Department of Agriculture and Plant growing, Saken Seifullin Kazakh Agrotechnical 
Research University, Astana, Kazakhstan 
F. Ahmad 
Department of Artificial, The Islamia University of Bahawalpur, Bahawalpur, Pakistan 
S. L. Bukhari 
Department of Botany, University of Agriculture Faisalabad, Faisalabad, Pakistan 
S. Jabeen 
Department of Communication and Cyber Security, Bahauddin Zakariya University,  
Multan, Pakistan


---

276
Additionally, we have discussed how RS coupled with approaches and technologies 
like artificial intelligence (AI), machine learning (ML), big data, mobile apps and 
ground-based sensors enhances data utility. The chapter also addresses the limita-
tions, future opportunities and policy recommendations. This chapter provides a 
broader overview of the applications of RS in modern agriculture, offering recom-
mendations to support farmers and policy makers to promote sustainable agricul-
tural management.
Keywords  Remote sensing · UAVs · Precision agriculture · Big data · Artificial 
Intelligence · Machine learning
13.1  Introduction
Agriculture has been a cornerstone in thriving human civilization from centuries, 
providing essential resources like food, raw materials, and fuel. It supports global 
economy and responsible for feeding over eight billion peoples. The agriculture 
sector provide food to livestock which in turn thrive the rural economies by drafting 
power, natural fertilizers, and income through local markets. It also serves as a foun-
dational part in providing raw materials to agro-based industries such as food pro-
cessing, textile, leather, sugar, paper, and biofuel industries. Beyond the role of 
agriculture in economics, food and social sector, it is also closely linked to regulat-
ing ecological processes. Healthy agricultural system maintains key processes like 
water regulation, soil conservation, carbon sequestration and biodiversity conserva-
tion (Cárceles Rodríguez et al., 2022; Rehman et al., 2022; Shang & Xie, 2024). 
Unfortunately, the rising population growth, urban expansion and shifting dietary 
demands is putting the agriculture today under strain. The world population will rise 
up to 9.7 billion peoples by 2050 and will add more pressure to agriculture to sus-
tain livelihoods of such huge population (Wang et al., 2024). This increasing popu-
lation is mounting associated challenges like climate change, pollution, soil erosion 
etc. which is farmers are facing every day (Tal, 2025). Climate change is one of the 
biggest threats to agricultural productivity especially cereal crops (Ahmad et al., 
2024). Climate change is altering the rainfall pattern, increasing the risks of flood-
ing, drought, heatwaves which is severely the development and life cycle of crops in 
different regions of the world. The anthropogenic activities like greenhouse gas 
emission, deforestation, conventional farming practice and overuse of fertilizers is 
aiding in global warming and climacteric changes (Thakur et al., 2024). These chal-
lenges and uncertainties require a smarter approach, technologies and more sustain-
able practice to achieve our goals of food and sustainability in agriculture.
Modern Agriculture (MA) refers to the use of advanced technologies, scientific 
research and combination of innovative practices to increase resilience, 
W. Ahmad et al.


---

277
sustainability, efficiency and productivity. In the context of modern agriculture, we 
frequently use interchangeable terms such as “Digital agriculture”, “Precision agri-
culture”, “Climate smart agriculture”, “Sustainable agriculture”, “Agroecology”, 
“Digital farming”, “Information intensive agriculture”, “Agriculture 5.0”, “Arming 
by inch”, “Precision farming” etc. It’s not like traditional farming, which largely 
depends upon basic approaches, limited tools, seasonal knowledge, manual labour 
and observation. Modern agriculture (MA) integrates data driven decision making, 
automation, biotechnology and ecological monitoring to get higher output with lim-
ited resources. The broad horizon behind the modern agriculture (MA) is beyond 
the higher output. It aims to protect the natural resources, optimizing resource use 
(such as water, soil, and fertilizers), adapting to the changing environment, promot-
ing natural products (Biocontrol), taking care of livelihoods of farmers and reducing 
environmental impacts (Kremsa, 2021; Obaisi et al., 2022; Yang & Solangi, 2024). 
With the current increase in global population, modern agriculture plays a central 
role in ensuring food security and protecting natural ecosystems. Modern agricul-
tural system uses a variety of combination such as genetically improved crops, digi-
tal technologies (like sensors, drones, satellite imagery, mobile apps, machine 
learning, deep learning, artificial intelligence, IOT etc.), precision machinery and 
smart farming practices (Gebresenbet et  al., 2023; Mohamed et  al., 2021; Taha 
et al., 2025). These cutting-edge measures not only reduce the input costs but also 
increases the output of the farm by lowering the carbon foot prints on the environ-
ment. As a result, there is an increase in growing interest in adopting innovative 
technologies to have better insights from crop health management and overall moni-
toring. One of such technologies is remote sensing (RS), which is transforming 
agriculture at a very rapid rate.
Remote sensing(RS) is primary means of acquiring spatial data and a very broad 
term that covers many technological systems such as satellites, RPAs, GNSS, geo-
graphic information systems (GIS), big data analysis, the Internet of Things (IoT), 
the Internet of Everything (IoE), cloud computing, wireless sensors technologies 
(WST), decision support systems (DSS), and autonomous robots (Martos et al., 
2021). About 53 years ago a remarkable breakthrough occurred in remote sensing 
technology with the launch of Landsat-1 in 1972 (Wulder et al., 2019). With the 
growing applications of remote sensing, huge amount of research has been con-
ducted in the last few decades and still ongoing. Khanal et al. (2020) reported that 
during (2015–2019), the highest number of publications about the use of Remotely 
Piloted Aircraft Systems (RPAs) in agriculture belong to Europe (34%) followed 
by United states (20%) and China (11%) (Khanal et al., 2020). The primary work 
on RS technology deals with the reflection of light, absorption and diffusion form 
the plant leaves, which differs based on the pigment content, structure and thick-
ness of leaves in different plant species (Organization, W.  H., 2023). But the 
research in the last decade has been revolutionized as it has more focused on 
improving sensors technology, designing new algorithms and integration of artifi-
cial intelligence (Martos et  al., 2021). Agricultural remote sensing finds its 
13  The Potential of Remote Sensing in Modern Agriculture


---

278
applications from crop health monitoring to nutrient deficiency, yield estimation 
and irrigation period in a non-destructive, remote and synoptic manner. With the 
technological innovation, it has advanced the applications in a more precise way by 
integrating artificial intelligence and machine learning algorithms. The amplitude 
of information derived from RS technology is quite handful to support the modern 
agricultural system and will further refine it in near future to feed the rapidly grow-
ing world population.
In this chapter, we aimed to cover the comprehensive overview of the current 
application of remote sensing in modern agriculture and its potential in revolution-
izing the agriculture in near future. Firstly, we have given a brief introduction of the 
remote sensing technology, the basic principles, types of platforms and commonly 
used sensors. We have then explored its application in various aspects of modern 
agriculture like crop monitoring, precision agriculture, crop health management, 
land use and natural resource management. Moreover, we have also discussed the 
RS integrated with technologies and approaches like Artificial intelligence, Machine 
learning and mobile technology in increasing the precision and accessibility of this 
technology. We have discussed limitations. Future perspectives and policy recom-
mendations. By the end of this chapter, the reader would have a comprehensive 
understanding of how RS works, why is it so important in the context of modern 
agriculture and how we can harness to meet the food security and sustainability 
challenges of the twenty-first century.
13.2  Fundamentals of Remote Sensing
Remote Sensing is simply defined as the science of using electromagnetic radiation 
as a medium of interaction for identification of features of earth surface and estima-
tion their geo-biophysical characteristics (Navalgund et al., 2007). It is also defined 
as attaining the information related to object without having physical connection 
with it (Elachi & Van Zyl, 2021). The term ‘remote sensing’ was introduced in 1960 
but its application has a very long history. In 1600s, during the survey on celestial 
bodies, Galileo used optical enhancement (Thenkabail, 2015). The scope of remote 
sensing is increasing day by day and now it includes acoustical or sound energy 
which is transmitted underwater. With the introduction of these two forms of energy 
the common example of remote sensing data collection devices are human eye and 
ear. In modern agriculture, remote sensing delivers large scale data about the crop 
status, environmental condition and land use. Furthermore, it support informed 
decision for crop management, resource optimization and yield forecasting (Weiss 
et al., 2020).
W. Ahmad et al.


---

279
13.2.1  Woking Principle of RS and Types of Platforms 
for Collecting Data
Remote sensing operates on the principle of electromagnetic radiation interacting 
with objects. Sensors capture these interactions, and the data is analyzed to derive 
insights. To capture data, remote sensing rely on sensors, aircraft and drones (aerial 
vehicle, UAVs) which detect and record radiations emitted by Earth’s surface 
including electromagnetic radiation (heat, light) (Campbell & Wynne, 2011). The 
data which is collected is then analyzed and processed to bring out the information 
related to soil, vegetation, water and other agricultural variables (Wang et al., 2025). 
Different type of platforms is used for these measurements including satellites, air-
craft, hand- held sensors, drones and tractors. Measurements taken with hand-held 
sensors and tractors without involvement of reflected radiation is termed as proxi-
mal sensing (Mulla, 2013). These platforms contain various types of sensor (ther-
mal, multi-spectral, optical, microwave and hyper-spectral) and choice of sensor 
depends on their application for agricultural activity such as irrigation management, 
yield prediction and crop monitoring (Huang et al., 2018) (Table 13.1).
There are two forms of sensors based on their interaction with surface of earth: 
active and passive. Active remote sensors reflect their own radiation which inter-
acts with target object of study while passive remote sensors record reflected radia-
tion from objects and they record naturally occurring electromagnetic radiations 
(Kundu et al., 2021). For monitoring of soil moisture different satellites with active 
and passive microwave sensors have been launched. For instance, the advanced 
microwave scanning radiometer-earth observing system (AMSR-E), soil moisture 
active passive and sentinel-1 and soil moisture and ocean salinity (SMOS) (Babaeian 
et al., 2018). Active microwave sensors deliver higher spatial resolution in contrast 
to passive sensors they also experience measurement uncertainties caused by vege-
tative cover or canopy and roughness of land surface (Wagner et al., 2007).
Sensors offer different types of resolution including; spectral, temporal, spa-
tial and radiometric (Sundaresan et al., 2014). Spatial resolution of the sensor is 
basically the size of pixel that represents the area on the ground. Moreover, the sen-
sor with high spatial resolution shows small footprints and sensors with low spatial 
resolution have large footprints. Temporal resolution of sensor is related to sensor 
platform instead of sensor itself e.g. temporal resolution for satellite is the time to 
complete an orbit and visit again the same selected area. Spectral resolution 
Table 13.1  Comparison of Remote Sensing Platforms
Platform
Coverage
Resolution
Cost
Best use case
Satellite
Global
Moderate
Low (per hectare)
Regional crop monitoring
Drone (RPA)
Local
High
Medium–High
Field-level stress detection
Aircraft
Regional
High
High
Specialty crops or research
Hand held sensors
Local
High
Low
Specific trait analysis
13  The Potential of Remote Sensing in Modern Agriculture


---

280
indicates the number of bands recorded in given range of electromagnetic spectrum 
(John Nowatzki et al. 2004). Furthermore, to crop monitoring, spectral imaging has 
been widely used to harvest and post-harvest management systems for aiming grad-
ing and quality assurance together with evaluating their overall acceptance (Aviara 
et al., 2022).
13.2.2  Data Capturing, Processing and Analysis
Different types of data are collected by using remote sensing platforms to access 
unique information about agricultural fields. Remote sensors can be classified 
mainly into; imaging and non-imaging sensors. On the basis of their spectral char-
acteristics the imaging sensors further classified as thermal imaging sensors, opti-
cal imaging sensors and radar imaging sensors. Optical imaging sensors work 
with reflective and visible infrared (IR) ranges. A non-imaging sensor record a 
signal based on intensity of field of view, primarily as profile recorder (Zhu 
et al., 2018).
After collecting the desired data, it undergoes re-processing to evaluate its effi-
ciency for further analysis. The parameters taken into account are; atmospheric 
effects, geometric distortions and sensor noise. For satellite and aerial imagery the 
pre-processing of the data may include cloud masking, radiometric calibration and 
geometric correction (Huang et al., 2018). Modern solutions for storage of data are 
used to organize effectively remote sensing datasets i.e., cloud computing and big 
data frameworks. Proper handling of data supports smooth integration and analysis 
across multiple sources (Wang et al., 2025). In data processing useful information is 
extracted from images which involves assessment of plant health, calculation of 
vegetation indices (i.e., NDVI), monitoring moisture of soil and mapping crop 
types. To enhance the efficiency of extracted information advanced analytical tech-
niques e.g., artificial intelligence, machine learning and data fusion are combined 
with them (Wang et al., 2025).
The processed data is then combined with geographic information system (GIS) 
and other decision support systems. This integration enables the visualization of 
spatial patterns, development of useful recommendation for precision agriculture 
and generation of field maps for example targeted irrigation and application of vari-
able rate of fertilizer (Sishodia et al., 2020). Ultimately, the information derived 
from remote sensing data is utilized to make decision at different stages of crop 
production, harvesting, field preparation and planting management which is benefi-
cial to improve crop yield, optimize resource use and support sustainable agricul-
tural practices (Karthikeyan et al., 2020).
W. Ahmad et al.


---

281
13.3  Applications of Remote Sensing in Modern Agriculture
13.3.1  Crop Monitoring
Remote-sensing technology has major role in crop monitoring which positively 
affect farming practices. As compared to other traditional methods, remote sensing 
leverages computer-based technology to collect data on changes of crop biomass 
and different variables including; soil, crops and environments without having 
physical contact. Additionally, this tool provides accurate information for analyzing 
amount, time of irrigation and also determines crop temperature (Ahmad et al., 
2021). Estimation of crop status requires data on environmental parameters such as 
rainfall, air temperature, humidity and surface conditions like soil moisture and 
temperature. Satellite originated indices including Normalized Difference 
Vegetation Index (NDVI), Soil Adjusted Vegetation Index (SAVI), Water Deficit 
Index (WDI), Land Surface Water Index (LSWI), Temperature-Vegetation Dryness 
Index (TVDI), which assist in determining soil moisture status, crop development 
and ultimately crop yield (Ennouri & Kallel, 2019).
13.3.1.1  Crop Growth Monitoring
Monitoring of crop growth requires tracking the crop development across the entire 
growing season from germination towards maturity. Remote sensing mechanism 
particularly satellite-based sensors and UAV- mounted multi-spectral cameras give 
regular assessment of biomass accumulation, crop vigor and canopy structure 
(Abrahams et  al., 2023). Fundamental vegetation indices including NDVI 
(Normalized Difference Vegetation Index), SAVI (Soil Adjusted Vegetation Index) 
and EVI (Enhanced Vegetation Index) are generally used to detect abnormal growth 
pattern and measurement of green cover. These tools are actively beneficial for 
farmers in detection of stunted growth, poor germination and uneven crop emer-
gence. Time-series data promote this ability by allowing evaluation throughout the 
seasons and climatic conditions. Ultimately, this tool improves field uniformity and 
supports optimization of yield.
13.3.1.2  Crop Stress Detection
Different types of factors cause crop stress including, drought, salinity, nutrient 
deficiencies and temperature extremes. To minimize crop damage and protect crop 
yield early detection of stress is crucial. Remote sensing determines plant stress 
through thermal, hyperspectral and multispectral imaging. Thermal sensors indicate 
water stress caused due to reduced transpiration by detecting elevated canopy tem-
perature. Hyperspectral data observe nutrient deficiencies while multispectral sen-
sors diagnose changes in pigment concentration (i.e., chlorophyll). This level of 
13  The Potential of Remote Sensing in Modern Agriculture


---

282
precision empowers farmers to evaluate fertilization and irrigation parameters, 
improve crop resilience in context of varying climate and ultimately conserve 
resources.
13.3.1.3  Yield Estimation and Forecasting
Crop yield is linked with environmental factors, climatic conditions, diseases and 
other constraint. These factors influence stages of crop growth which ultimately 
affect crop production. Observation of crop growth and environmental parameters 
is performed by several tools and methods including, remote sensing, global posi-
tioning systems, ground observation and on-field surveying (Horie et al., 1992). 
Satellites and other remote sensing mechanism play vital role in monitoring the 
crop growth both spatially and temporally (Anastasiou et al., 2018). To understand 
response of crop towards environment monitoring of crop growth and yield is very 
important as it also gives idea to develop effective plans to manage field and also 
suggest best agronomic practices (Peng et al., 2019). Biomass and leaf area index 
are those parameters which indicate crop health and development (Zhou et al., 2016).
Data obtained from remote sensing on crop growth and biomass give valuable 
information about site specific properties (e.g., soils, topography), management and 
also about biotic and abiotic stressors (e.g., weeds, diseases, water and nutrient 
stress)(Campos et al., 2019). Remote sensing is commonly used to extract descrip-
tive indices like temperature condition index, normalized difference vegetation 
index (NDVI), Leaf area index (LAI) and enhanced vegetation index (da Silva et al., 
2017). This information is utilized for crop yield forecasting, detection of excessive 
soil wetness, evaluation of vegetation health & productivity, drought monitoring 
and quantifying weather impacts on vegetation (Quarmby et  al., 1993; Singh 
et al., 2003).
13.3.2  Precision Agriculture
Precision agriculture has played a key role in the global economy in recent years. 
Improved information and communication technology (ICT) and new sensing and 
driving technologies have been added to traditional agricultural management tech-
niques to help reduce these problems. Predicated on the idea of “producing more 
with less,” and with its advantages in crop quality, sustainability, profitability, pro-
ductivity, on-farm quality of life, food safety, and rural economic development, pre-
cision agriculture (PA) is the trailblazer that is revolutionizing farming practices 
(Bucci et al., 2018). Precise agriculture depicts a set-up of Information Technologies 
(IT) and is centered around creating prompt advantages by being aware of the cli-
mate (Yost et al., 2017). With the use of cutting-edge technologies, remote sensing 
is becoming more and more important in precision agriculture. It collects and 
W. Ahmad et al.


---

283
analyzes spectral and geographical data to help make well-informed decisions that 
maximize resource utilization, crop management, and soil health. Large-scale mon-
itoring of crop health, soil moisture, and vegetation indices like NDVI—which can 
reveal nutrient and water deficits as well as general plant health—is made possible 
by satellite photography, particularly from platforms like Landsat and Sentinel-2 
(Segarra, 2024; Xue & Su, 2017). These satellite-based remote sensing methods are 
crucial for large-scale agricultural production because they can anticipate yield 
potential and provide temporal insights on crop growth phases (Basso et al., 2016; 
Mulla, 2013). UAV-based sensing has been successful in managing specific crops 
and fields, with data showing potential to reduce input costs while boosting yield 
quality (Hunt Jr et al., 2010; Nebiker et al., 2008). For field-level precision, UAVs 
equipped with multispectral, thermal, or high-resolution cameras provide closer-
range, high-resolution data that helps detect pest infestations, diseases, and nutrient 
stress in real time (Phang et al., 2023). For instance, hyperspectral data has demon-
strated accuracy in early disease detection in crops like wheat and grapevines, pro-
viding a non-invasive method to identify issues before visual symptoms appear 
(Apan et al., 2004; Garcia-Ruiz et al., 2013). Hyperspectral imaging capture narrow 
spectral bands across the visible to infrared range which has advanced the detection 
of factors related to stress and plant health specifically stressors related to diseases 
or pest infestations and nutrient deficiencies (Mahlein et  al., 2013; Miao et  al., 
2024). Thermal imaging observes temperature fluctuations in soil and plant which 
provides more accurate technique of recognizing heat and water related stresses. 
This instrument also provides a key technique in water management for crops like 
corn, wheat and rice which aids in irrigation application. In precision agriculture, 
LiDAR (Light Detection and Ranging) technology has several benefits such as 
monitoring crop canopy structure, mapping field topography and analyzing soil ero-
sion risk due to its capacity to produce 3D models of terrain (Eitel et al., 2010). 
LiDAR technology is also helpful in managing water resources in crops like vine-
yards and paddy rice by effective drainage and irrigation planning. Ground-­based 
sensors deliver localized and real time information and detect environmental param-
eters including pH, temperature and soil moisture supplement aircraft and satellite 
data. The combination of artificial intelligence (AI) and machine learning in remote 
sensing is one of the advanced and growing field that enables the intricate examina-
tion of datasets from various sources. By upgrading the interpretation of remote 
sensing data, these techniques result in early disease diagnosis, improved resource 
allocation, more accurate prediction of agricultural output and growth in the context 
of precision agriculture.
13.3.3  Land Use and Natural Resource Management
Agricultural lands offers the majority of food supplies and play important role in 
ecosystem services by providing food, fuel and fiber (Viana et al., 2022). The differ-
ent components of the natural land unit including biotic, physical, environmental, 
13  The Potential of Remote Sensing in Modern Agriculture


---

284
social, infrastructural and economic as much as they are termed as land resources 
(Kumar, 2018). Remote sensing provides latest, secure and large scale knowledge 
about monitoring land use and land cover (LULC) changes (Kumar & Khan, 2021). 
Land use and land cover (LULC) change analyze the alteration and transformation 
of Earth’s land surface including changes in pattern of land use and transition of 
natural land cover into modification of landscapes caused by human. The monitor-
ing and assessment of LULC changes by operating remote sensing have made con-
siderable advancement over the years. In the terms of spatial resolution, temporal 
frequency, data acquisition and spectral coverage remote sensing is achieving prog-
ress which enables the more precise and detailed analysis of LULC dynamics 
(Mashala et al., 2023).
Modern classification techniques and high-resolution satellite imagery allow 
precise mapping and observation of changes in land cover, agricultural develop-
ment, evaluation of urban expansion and transformation in natural habitat with time. 
The combination of spatial analysis with remote sensing enables the assessment of 
changes caused by land use on water resources and ecosystem (Mashala et al., 2023; 
Sharma et al., 2024). The rate of irrigation and application time has crucial role in 
attaining the maximum crop growth, yield and decreasing water stress. Farmers 
used diverse range of irrigation management practices depending on some factors 
like water availability, knowledge of farmers, size of farm and some other parame-
ters (Uphoff, 2019; Pardossi et al., 2009).
Remote sensing is an important tool for monitoring of land degradation, defores-
tation and soil erosion. It also works to identify different parameters like mapping 
of degraded lands, quantification of forest loss and assessment of soil. For the char-
acterization of vegetation cover, monitoring of the extent of severity caused due to 
erosion and degradation of land several multi-spectral & hyper-spectral data is used 
(Kumar, 2021). This is helpful because it provide timely information about sustain-
able land management which is used for intervention and policy-making 
(Kumar, 2018).
13.3.4  Crop Health Management and Assessment
Crop health assessment and management is a critical component of sustainable agri-
culture, aiming to detect, diagnose, disease, weed management, pest and disease 
surveillance factors affecting crop productivity. Remote sensing technologies offer 
timely, non-destructive and large-scale tools to assess plant health through varia-
tions in spectral reflectance, especially in visible, near-infrared (NIR) and thermal 
bands. These tools help farmers and agronomists monitor crop stress, predict out-
breaks and implement site-specific interventions.
W. Ahmad et al.


---

285
13.3.4.1  Pest and Disease Surveillance
Remote sensing tracks and measures crop stress caused by both biological and envi-
ronmental factors. It aids in locating insect breeding areas to stop their spread and 
implement controls. Remote sensing evaluates insect-caused defoliation, spectral 
changes in leaves, and connects these to correlations and classifications (Franklin, 
2001). Researchers have applied remote sensing to map defoliation, describe pest 
damage patterns, and aid pest management decisions. Remote sensing efficiently 
and cost-effectively spots plants with pests or diseases. It detects and measures dis-
eases like Wheat Streak Mosaic in wheat using satellite images (Franklin, 2001).
Detection of crop pests and diseases via remote-sensing methods hinges on the 
concept that stresses from these factors disrupt photosynthesis and plant architec-
ture, influencing light absorption and modifying the plant’s reflectance pattern. 
Typically, vigorous plants exhibit greater reflectance in near-infrared wavelengths 
and lesser in visible wavelengths, whereas afflicted plants display a contrary trend. 
Remote sensing gauges alterations in electromagnetic radiation resulting from pest 
invasion, offering a more objective quantification of biological stresses compared to 
visual evaluations. This method repeatedly gathers sample data in a non-destructive 
and non-intrusive manner (Prabhakar et al., 2022).
13.3.4.2  Disease Outbreak Detection
Pathogens in crops are a widespread problem for farmers and those involved in 
agriculture, as outbreaks frequently result in severe outcomes like diminished har-
vests, inferior crop quality, and high production costs. Additionally, modern agricul-
tural landscape enables quick dissemination of pathogens across areas, emphasizing 
the necessity for resilient disease control tactics that adjust to shifting environmen-
tal and epidemiological circumstances (Reddy et al., 2024). Remote sensing repre-
sents several methods for rapid diseases detection and assessment (Usha & Singh, 
2013). Detectors are utilized for recording of various parts of electromagnetic spec-
trum. They detect changes in the plant caused by disease through subtle changes in 
plant physiology such as variations in chlorophyll content, canopy structure, and 
water stress. These detectors have different sensing capabilities and prices, with cost 
and sensing capacities possessing an inverse relationship (Tsouros et al., 2019). 
Researchers have analyzed UAV-based remote sensing to describe several objec-
tives of precision agriculture (PA) including harvest prediction, disease identifica-
tion and plant vitality (Tsouros et al., 2019). UAVs have turned into a preferred 
option among PA researchers due to their adaptability in returning to the field and 
their capacity to obtain high-detail images at significantly closer ranges to plants 
compared to other aerial imagery methods (Maes & Steppe, 2019).
13  The Potential of Remote Sensing in Modern Agriculture


---

286
13.3.4.3  Weed Management
Weeds are termed as unwanted plants that compete for water, nutrients, light, 
carbon dioxide and space which ultimately reduce crop yield. The primary 
sources of weeds are soil seed bank (Barbaś et al., 2020; Hasan et al., 2021; Mahé 
et al., 2021). Weed population shows spatial variation within crop type; therefore, 
mapping of weed infestations in annual crops helps in various ways like applica-
tion of site-­specific herbicide, designing management strategies and analyzing 
ecology of weeds (Smith & Blackshaw, 2003). Several convectional approaches 
are used for weed management including application of herbicide which is an 
inefficient practice that enhance the risk for off-site pesticide losses (Davis & 
Pradolin, 2016).
Remote sensing methods like thermal infrared (IR) sensors and light detection 
and ranging (LiDAR) technology has provided impressive results in measuring veg-
etation canopy, temperatures and heights to get the information about biomass, 
chlorophyll and nitrogen (N) contents (Berni et  al., 2009; Deng et  al., 2018; 
Maimaitijiang et al., 2017). Furthermore, remote sensing has been widely used in 
agricultural sector for detection and weeds mapping (Lamb & Brown, 2001; Moran 
et al., 1997; Thorp & Tian, 2004; Zwiggelaar, 1998). Partel et al. (2019) introduced 
a specific weed sprayer using deep learning neural network approach for ground-­
sensor based weed identification that give 71% application accuracy in experimen-
tal fields in Florida, USA (Partel et al., 2019). Although, these technologies are 
facing challenging situation for commercial adoption due to the advanced software 
involved in their application and technical processes (Hunter III et  al., 2020). 
Modern sensors (hyper-spectral, multi-spectral, RGB) and machine learning algo-
rithms can easily differentiate between crop and weed species, in fact they can iden-
tify herbicide-resistant weeds. For instance, UAV-based multi-spectral imaging and 
vegetation indices like WDVI NIR have attained high accuracy in distinguishing 
weeds from crops in rice field (Huang et al., 2018) (Fig. 13.1).
13.4  Remote and Integration of Technologies 
for Smart Agriculture
Remote sensing and emerging technologies support resilient, cost effective and sus-
tainable crop production in the agriculture. Remote sensing is the data acquisition 
regime related to terrestrial sensors, used by satellites, airplanes, or drones to create 
an image of the subject without physically touching or directly contacting them. 
These include real-time information on crop health, soil moisture availability, pest 
infestation under weather conditions-thus allowing farmers to make decisions from 
and based on this information.
W. Ahmad et al.


---

287
Fig. 13.1  Applications of remote sensing in modern agriculture, including crop monitoring, preci-
sion agriculture, and land management
13.4.1  Integration of Remote Sensing and AI: 
A Synergistic Approach
The integration of remote sensing and AI is transforming precision agriculture by 
combining spatial data with predictive analytics for real-time decision-making. 
Remote sensing offers a complete picture of the state of the field through multi-­
spectral imagery, thermal data and other spatial data, AI is the machine to interpret 
this data into actionable information (Alexopoulos et al., 2023). This integration is 
used for monitoring and decisions in real-time, with AI algorithms taking satellite 
or UAV data to anticipate crop stress, manage resources and even automated field 
interventions (Bilotta et al., 2023). For instance, AI can draw on the outputs from 
remote sensing to generate drought stress models or nutrient shortage models to 
help guide irrigation and fertilization decisions. AI can utilized remote sensing 
insights to map the data for hydric stress or mineral depletion to provide crop man-
agement guide about soil moisture application and nutrient application strategy. By 
13  The Potential of Remote Sensing in Modern Agriculture


---

288
developing hybrid monitoring system farmers can get deeper insights of their fields 
and to enhance sustainability can execute precision applications which results in 
minimized environmental impact by data powered food systems.
13.4.2  Role of Machine Learning and Big Data in Analyzing 
Large-Scale Information
Data driven agriculture including agricultural technology and smart crop manage-
ment being a cutting edge- discipline harnesses data- rich methodologies to opti-
mize farm efficiency and reduces ecological harm (Liakos et al., 2018). Innovations 
in satellite imaging, information and communication technology and social net-
working have accelerated the expansion of big data and machine learning in envi-
ronmental sciences having applications in weather prediction, risk reduction 
strategies and resource optimization (Liakos et al., 2018; Sun & Scanlon, 2019). 
Machine learning has been applied to address various agricultural challenges related 
to crops, livestock, water and soil. Applications include predicting yields, detecting 
diseases and weeds, assessing crop quality, identifying species, monitoring animal 
welfare and optimizing production (Liakos et al., 2018). The integration of data 
derived farming has revolutionized multiple areas of agriculture encompassing 
meteorology, farmland optimization, livestock studies, soil health monitoring, food 
stability, biodiversity conservation, precise farming and satellite imaging. 
Furthermore, it has facilitated the adoption of plant monitoring technologies for 
product shipment tracking hence improving supply chain efficiency. Big data ana-
lytics is enhanced by combining cutting- edge technologies like artificial intelli-
gence, cloud- based platforms, vegetation indices and remote sensing. Machine 
learning enables forecasting, grouping and identification. Image analysis is utilized 
when working with images obtained from satellites or other remote sensing tech-
nologies (Cravero & Sepúlveda, 2021).
13.4.3  Use of High-Resolution Satellites and Affordable UAVs
Satellite- based remote sensing has been studied for its applications in precession 
agriculture such as estimating leaf area, biomass production and crop residue map-
ping (McCabe et al., 2016). Remote sensing is continuously advanced by innova-
tions in high resolution satellite systems and drone integrated platforms making it 
more effective (Weiss et al., 2020). Unmanned aircraft systems (UAS) are robotic 
planes ranging from small drones to micro and nano aerial vehicles. These systems 
rely on an autopilot system to control the propulsion and navigation (Tahir 
et al., 2023).
W. Ahmad et al.


---

289
13.4.4  Ground-Based Sensors Complementing Remote Data
In precision agriculture ground based or proximal sensors have revolutionized farm-
ing by approaches involving in collecting data with the sensor in proximity or in 
direct contact with the feature (Pallottino et al., 2019). Currently, various proximal 
sensors can monitor multiple parameters related to plant water status, nutritional 
levels and health conditions. These sensors can be categorized into static proximal 
sensors, which stay fixed in the field and mobile proximal sensors, which are 
mounted on vehicles or robot (Babaeian et al., 2019). Proximal sensors in fields 
monitor climate and soil parameters. Weather stations track temperature, humidity, 
wind, precipitation and solar radiation. Soil sensors measure moisture, temperature, 
pH, nutrients and pollutants in real-time. This data optimizes crop management, 
combats stresses and boosts yields. A common use is irrigation management via 
estimating crop evapotranspiration (ETO) using the FAO-56 Penman-Monteith 
equation. This helps return water lost by evapotranspiration to plants based on farm 
strategy (Allen et al., 1998).
13.4.5  Mobile Apps and Decision-Support Tools for Farmers 
and Extension Workers
Agricultural extension education is vital for connecting scientific research with 
practical farming methods. Digital tools like smartphones, the internet, mobile advi-
sory services, e-learning platforms, and AI-driven decision support systems are rap-
idly spreading knowledge, even in remote areas. These innovations support precision 
agriculture by leveraging data analytics, satellite imagery and IoT devices to 
enhance crop production (Priya et  al., 2025). IoT minimizes climate impact by 
enabling real-time responses to issues like weed, pest, or disease detection and by 
monitoring weather and soil conditions. The development of Internet of Things 
(IoT) and Unmanned Aerial Vehicles (UAVs) has made sustainable smart farming 
achievable. In smart farming, IoT adds value to data through automatic processing, 
analysis, and access, facilitating data flow between devices like sensors, relays, and 
gateways. This leads to more cost-efficient and timely production and management 
in smart farms (Glaroudis et al., 2020).
13.5  Potential Challenges and Future Perspectives
Despite of shiny aspects of remote sensing in modern agriculture, several important 
barriers exist in the adoption. The utmost challenges include the high cost of tech-
nology and complex data processing limit accessibility, particularly for smallholder 
farmers in developing regions. Moreover, the advanced remote sensing systems, 
13  The Potential of Remote Sensing in Modern Agriculture


---

290
UAVs and hyperspectral imaging tools require a huge upfront investment. Besides 
the integration of AI, Big data, Machine learning and other emerging technologies 
still we require trained individuals, hardware, data analysis software, training costs 
may put out of the reach of relatively smaller agricultural operations. These barriers 
mainly restrict the access of this technology in developing countries regions or 
small farms.
Remote sensing is all about data processing so this presents new challenges. Vast 
amounts of data are generated by remote sensing in formats such as multispectral 
and hyperspectral imagery which requires sophisticated tools to process and ana-
lyze the data. These datasets are not easy to handle in existing agricultural system 
and also the processing algorithms are laborious. The analysis of remote sensing 
requires basic knowledge and expertise in remote sensing technology and agricul-
ture which are not available easily. However, these technical challenges are just half 
of the problem: Both infrastructure and accessibility concern also discourage people 
from adopting these technologies. More specifically, many rural areas, especially in 
developing countries, have poor infrastructure in terms of its internet connectivity, 
which is required for transmitting big datasets, or in reaching cloud-based platforms 
that can process and store the data. In addition, there is a lack of personnel ade-
quately trained to operate and maintain sophisticated remote sensing systems. But 
more likely, the farmers will not have the infrastructure or the expertise to use these 
technologies and so the possible benefits to improve agricultural practices and sus-
tainability based on those technologies will not be realized. To realize broader adop-
tion and to maximize the potential of remote sensing and AI in precision agriculture, 
these barriers need to be overcome.
There is a lot of promise for the future of remote sensing and AI in modern agri-
culture, especially as we see several emerging trends on the horizon that will define 
the future of agricultural technology. One of the biggest trends is how the algo-
rithms of AI will keep getting better with better deep learning that will, in turn, help 
with processing and interpreting the data better. These AI techniques are predicted 
to ramp up automation for tasks like crop monitoring, pest detection and yield pre-
diction. In addition, remote sensing technologies are becoming more and more min-
iaturized and more readily available, allowing farmers to obtain high quality data at 
a lower cost even in remote areas. These trends indicate that AI and remote sensing 
will be more seamlessly integrated, making adoption simpler and more intuitive, 
and providing more user-friendly tools for farmers.
To scale these technologies more broadly, the importance of policy and collabo-
ration should be realzied. The development of remote sensing and AI in agriculture 
needs to be supported by governments, research institutions and the private sectors 
with supportive policies. It also covers outlining data sharing frameworks, provid-
ing incentives for utilizing cutting edge technologies, and addressing data privacy 
and security regulatory implications. Bridging the financial gap for smaller farms 
could be helped by public private partnerships that would help to ensure the benefits 
of precision agriculture are more evenly distributed. Additionally, collaboration 
W. Ahmad et al.


---

291
between technology developers and farmers will allow the tools and solutions to 
meet the unique needs of the agricultural sector. Given this, the potential for remote 
sensing and AI to assist sustainable agriculture and food security is large. With the 
world’s population growing, we need more efficient, resource conscious farming 
practices. Just as we can use water, fertilizers and pesticides in optimal ways, mini-
mizing the impact on the environment, so can remote sensing and AI. These tech-
nologies will enable greater parcel ability as well as insight into crops, leading to 
reduced waste, greater productivity and, with food security on the line from climate 
change and other world issues, food security at stake. Additionally, these innova-
tions can help to support environmental sustainability by promoting activities that 
improve soil health, biodiversity and water conservation, and that increase the long-­
term agricultural resilience.
13.6  Policy Recommendations
Given the recent developments in remote sensing and AI technologies in modern 
agriculture, a number of key recommendations can inform researchers and practitio-
ners about how to best capitalize on these technologies. These include funding 
open-source AI tools, establishing data-sharing frameworks, and subsidizing train-
ing for farmers. It also includes to encourage researchers to focus on improving the 
integration of AI with remote sensing technologies, such that machine learning 
algorithms can be better adapted to handle the complex and diverse datasets that are 
produced by different sensors. Practitioners should adopt phased integration, start-
ing with targeted use cases like crop health monitoring, and collaborate with tech-
nology providers and governments for funding and support. The scalability and 
adaptability of AI models should be improved to deploy them easily across a variety 
of agricultural contexts, such as on large scale farms and smaller resource limited 
operations. In fact, interdisciplinary work is essential, as they must work with 
agronomists, engineers and data scientists, and others with respective expertise to 
create solutions that can be technologically cutting edge and application practical.
Adoption of a more phased, pragmatic strategy to technology integration is rec-
ommended for practitioners. At first, however, we recommend that practitioners 
start with smaller, more targeted use cases for remote sensing and AI, such as track-
ing crop health or adjusting irrigation. This makes it possible to gradually incorpo-
rate these technologies, reducing financial risk and allowing farmers to get used to 
the tools before they are used at greater scales. Additionally, practitioners need to 
put a great deal of effort into the continuous training and building their actual capac-
ity so that they can leverage AI and remote sensing tools in an efficient way. The 
adoption of these advanced technologies becomes easier due to partnerships with 
technology providers, universities and, government agencies to provide access to 
funding, training and technical support.
13  The Potential of Remote Sensing in Modern Agriculture


---

292
13.7  Conclusion
RS has revolutionized modern agriculture by enabling timely, precise, and large-­
scale monitoring of crop systems, supporting informed decision-making. Its inte-
gration into crop monitoring, precision agriculture, land use and management, and 
crop health assessment provide powerful tools for farmers and researchers. By har-
nessing satellite, UAV, and sensor-based data, stakeholders can enhance productiv-
ity, optimize resource use, and respond swiftly to environmental and biological 
stresses. As technology advances, the continued development and application of 
remote sensing will be vital for achieving sustainable and resilient agricultural 
systems.
References
Abrahams, M., Sibanda, M., Dube, T., Chimonyo, V. G., & Mabhaudhi, T. (2023). A systematic 
review of UAV applications for mapping neglected and underutilised crop species’ spatial dis-
tribution and health. Remote Sensing, 15(19), 4672.
Ahmad, U., Alvino, A., & Marino, S. (2021). A review of crop water stress assessment using 
remote sensing. Remote Sensing, 13(20), 4155.
Ahmad, W., Bibi, N., Sanwal, M., Ahmed, R., Jamil, M., Kalsoom, R., Arif, M., & Fahad, S. (2024). 
Cereal crops in the era of climate change: An overview. In S.  Fahad, S.  Saud, T.  Nawaz, 
L.  Gu, M.  Ahmad, & R.  Zhou (Eds.), Environment, climate, plant and vegetation growth 
(pp. 609–630). Springer Nature Switzerland. https://doi.org/10.1007/978-­3-­031-­69417-­2_21
Alexopoulos, A., Koutras, K., Ali, S.  B., Puccio, S., Carella, A., Ottaviano, R., & Kalogeras, 
A. (2023). Complementary use of ground-based proximal sensing and airborne/spaceborne 
remote sensing techniques in precision agriculture: A systematic review. Agronomy, 13(7), 1942.
Allen, R. G., Pereira, L. S., Raes, D., & Smith, M. (1998). Crop evapotranspiration-guidelines 
for computing crop water requirements-FAO irrigation and drainage paper 56. Fao, Rome, 
300(9), D05109.
Anastasiou, E., Balafoutis, A., Darra, N., Psiroukis, V., Biniari, A., Xanthopoulos, G., & Fountas, 
S. (2018). Satellite and proximal sensing to estimate the yield and quality of table grapes. 
Agriculture, 8(7), 94.
Apan, A., Held, A., Phinn, S., & Markley, J. (2004). Detecting sugarcane ‘orange rust’disease 
using EO-1 Hyperion hyperspectral imagery. International Journal of Remote Sensing, 25(2), 
489–498.
Aviara, N. A., Liberty, J. T., Olatunbosun, O. S., Shoyombo, H. A., & Oyeniyi, S. K. (2022). 
Potential application of hyperspectral imaging in food grain quality inspection, evaluation and 
control during bulk storage. Journal of Agriculture and Food Research, 8, 100288.
Babaeian, E., Sadeghi, M., Franz, T. E., Jones, S., & Tuller, M. (2018). Mapping soil moisture with 
the OPtical TRApezoid model (OPTRAM) based on long-term MODIS observations. Remote 
Sensing of Environment, 211, 425–440.
Babaeian, E., Sadeghi, M., Jones, S. B., Montzka, C., Vereecken, H., & Tuller, M. (2019). Ground, 
proximal, and satellite remote sensing of soil moisture. Reviews of Geophysics, 57(2), 530–616.
Barbaś, P., Sawicka, B., Marczak, B. K., & Pszczółkowski, P. (2020). Effect of mechanical and 
herbicide treatments on weed densities and biomass in two potato cultivars. Agriculture, 
10(10), 455.
Basso, B., Fiorentino, C., Cammarano, D., & Schulthess, U. (2016). Variable rate nitrogen fertil-
izer response in wheat using remote sensing. Precision Agriculture, 17(2), 168–182.
W. Ahmad et al.


---

293
Berni, J. A., Zarco-Tejada, P. J., Suárez, L., & Fereres, E. (2009). Thermal and narrowband mul-
tispectral remote sensing for vegetation monitoring from an unmanned aerial vehicle. IEEE 
Transactions on Geoscience and Remote Sensing, 47(3), 722–738.
Bilotta, G., Genovese, E., Citroni, R., Cotroneo, F., Meduri, G. M., & Barrile, V. (2023). Integration 
of an innovative atmospheric forecasting simulator and remote sensing data into a geographical 
information system in the frame of agriculture 4.0 concept. AgriEngineering, 5(3), 1280–1301.
Bucci, G., Bentivoglio, D., & Finco, A. (2018). Precision agriculture as a driver for sustainable 
farming systems: State of art in literature and research. CAL, 19(S1), 114–121.
Campbell, J. B., & Wynne, R. H. (2011). Introduction to remote sensing. Guilford press.
Campos, I., González-Gómez, L., Villodre, J., Calera, M., Campoy, J., Jiménez, N., Plaza, C., 
Sánchez-Prieto, S., & Calera, A. (2019). Mapping within-field variability in wheat yield and 
biomass using remote sensing vegetation indices. Precision Agriculture, 20, 214–236.
Cárceles Rodríguez, B., Durán-Zuazo, V. H., Soriano Rodríguez, M., García-Tejero, I. F., Gálvez 
Ruiz, B., & Cuadros Tavira, S. (2022). Conservation agriculture as a sustainable system for soil 
health: A review. Soil Systems, 6(4), 87.
Cravero, A., & Sepúlveda, S. (2021). Use and adaptations of machine learning in big data—
Applications in real cases in agriculture. Electronics, 10(5), 552.
da Silva, C. A., Nanni, M. R., Teodoro, P. E., & Silva, G. F. C. (2017). Vegetation indices for dis-
crimination of soybean areas: A new approach. Agronomy Journal, 109(4), 1331–1343.
Davis, A. M., & Pradolin, J. (2016). Precision herbicide application technologies to decrease herbi-
cide losses in furrow irrigation outflows in a northeastern Australian cropping system. Journal 
of Agricultural and Food Chemistry, 64(20), 4021–4028.
Deng, L., Mao, Z., Li, X., Hu, Z., Duan, F., & Yan, Y. (2018). UAV-based multispectral remote 
sensing for precision agriculture: A comparison between different cameras. ISPRS Journal of 
Photogrammetry and Remote Sensing, 146, 124–136.
Eitel, J. U., Vierling, L. A., & Long, D. S. (2010). Simultaneous measurements of plant structure 
and chlorophyll content in broadleaf saplings with a terrestrial laser scanner. Remote Sensing 
of Environment, 114(10), 2229–2237.
Elachi, C., & Van Zyl, J. J. (2021). Introduction to the physics and techniques of remote sensing. 
John Wiley & Sons.
Ennouri, K., & Kallel, A. (2019). Remote sensing: An advanced technique for crop condition 
assessment. Mathematical Problems in Engineering, 2019(1), 9404565.
Franklin, S. E. (2001). Remote sensing for sustainable forest management. CRC press.
Garcia-Ruiz, F., Sankaran, S., Maja, J.  M., Lee, W.  S., Rasmussen, J., & Ehsani, R. (2013). 
Comparison of two aerial imaging platforms for identification of Huanglongbing-infected cit-
rus trees. Computers and Electronics in Agriculture, 91, 106–115.
Gebresenbet, G., Bosona, T., Patterson, D., Persson, H., Fischer, B., Mandaluniz, N., Chirici, G., 
Zacepins, A., Komasilovs, V., & Pitulac, T. (2023). A concept for application of integrated digi-
tal technologies to enhance future smart agricultural systems. Smart Agricultural Technology, 
5, 100255.
Glaroudis, D., Iossifides, A., & Chatzimisios, P. (2020). Survey, comparison and research chal-
lenges of IoT application protocols for smart farming. Computer Networks, 168, 107037.
Hasan, M., Ahmad-Hamdani, M. S., Rosli, A. M., & Hamdan, H. (2021). Bioherbicides: An eco-­
friendly tool for sustainable weed management. Plants, 10(6), 1212.
Horie, T., Yajima, M., & Nakagawa, H. (1992). Yield forecasting. Agricultural Systems, 40(1–3), 
211–236.
Huang, Chen, Z.-X., Yu, T., Huang, X.-Z., & Gu, X.-F. (2018). Agricultural remote sensing big 
data: Management and applications. Journal of Integrative Agriculture, 17(9), 1915–1931. 
https://doi.org/10.1016/S2095-­3119(17)61859-­8
Hunt, E.  R., Jr., Hively, W.  D., Fujikawa, S.  J., Linden, D.  S., Daughtry, C.  S., & McCarty, 
G. W. (2010). Acquisition of NIR-green-blue digital photographs from unmanned aircraft for 
crop monitoring. Remote Sensing, 2(1), 290–305.
13  The Potential of Remote Sensing in Modern Agriculture


---

294
Hunter, J.  E., III, Gannon, T.  W., Richardson, R.  J., Yelverton, F.  H., & Leon, R.  G. (2020). 
Integration of remote-weed mapping and an autonomous spraying unmanned aerial vehicle for 
site-specific weed management. Pest Management Science, 76(4), 1386–1392.
John Nowatzki, F., Andres, R., & Kyllo, K. (2004). Agricultural remote sensing basics. NDSU 
Extension service.
Karthikeyan, L., Chawla, I., & Mishra, A. K. (2020). A review of remote sensing applications in 
agriculture for food security: Crop growth and yield, irrigation, and crop losses. Journal of 
Hydrology, 586, 124905.
Khanal, S., Kc, K., Fulton, J. P., Shearer, S., & Ozkan, E. (2020). Remote sensing in agriculture—
Accomplishments, limitations, and opportunities. Remote Sensing, 12(22), 3783.
Kremsa, V. Š. (2021). Sustainable management of agricultural resources (agricultural crops and 
animals). In Sustainable resource management (pp. 99–145). Elsevier.
Kumar, S. (2018). Remote sensing for land resource monitoring and management. In Geospatial 
technologies in land resources mapping, monitoring and management (pp. 355–375). Springer.
Kumar, R. (2021). Advances in remote sensing for natural resource monitoring. India. In Advances 
in remote sensing for natural resource monitoring (pp. 389–404).
Kumar, S., & Khan, N. (2021). Application of remote sensing and GIS in land resource manage-
ment. Journal of Geography and Cartography, 4(2), 78–81.
Kundu, R., Dutta, D., Nanda, M. K., & Chakrabarty, A. (2021). Near real time monitoring of potato 
late blight disease severity using field based hyperspectral observation. Smart Agricultural 
Technology, 1, 100019.
Lamb, D., & Brown, R. B. (2001). Pa—Precision agriculture: Remote-sensing and mapping of 
weeds in crops. Journal of Agricultural Engineering Research, 78(2), 117–125.
Liakos, K. G., Busato, P., Moshou, D., Pearson, S., & Bochtis, D. (2018). Machine learning in 
agriculture: A review. Sensors, 18(8), 2674.
Maes, W. H., & Steppe, K. (2019). Perspectives for remote sensing with unmanned aerial vehicles 
in precision agriculture. Trends in Plant Science, 24(2), 152–164.
Mahé, I., Cordeau, S., Bohan, D. A., Derrouch, D., Dessaint, F., Millot, D., & Chauvel, B. (2021). 
Soil seedbank: Old methods for new challenges in agroecology? Annals of Applied Biology, 
178(1), 23–38.
Mahlein, A.-K., Rumpf, T., Welke, P., Dehne, H.-W., Plümer, L., Steiner, U., & Oerke, E.-C. (2013). 
Development of spectral indices for detecting and identifying plant diseases. Remote Sensing 
of Environment, 128, 21–30.
Maimaitijiang, M., Ghulam, A., Sidike, P., Hartling, S., Maimaitiyiming, M., Peterson, K., 
Shavers, E., Fishman, J., Peterson, J., & Kadam, S. (2017). Unmanned Aerial System (UAS)-
based phenotyping of soybean using multi-sensor data fusion and extreme learning machine. 
ISPRS Journal of Photogrammetry and Remote Sensing, 134, 43–58.
Martos, V., Ahmad, A., Cartujo, P., & Ordoñez, J. (2021). Ensuring agricultural sustainability 
through remote sensing in the era of agriculture 5.0. Applied Sciences, 11(13), 5911.
Mashala, M. J., Dube, T., Mudereri, B. T., Ayisi, K. K., & Ramudzuli, M. R. (2023). A systematic 
review on advancements in remote sensing for assessing and monitoring land use and land 
cover changes impacts on surface water resources in semi-arid tropical environments. Remote 
Sensing, 15(16), 3926.
McCabe, M. F., Houborg, R., & Lucieer, A. (2016). High-resolution sensing for precision agri-
culture: From earth-observing satellites to unmanned aerial vehicles. SPIE Proceedings, 
9998, 999811.
Miao, Y., Mulla, D. J., & Huang, Y. (2024). Remote sensing for precision agriculture. In Remote 
Sensing Handbook, Volume III (pp. 229–254). CRC Press.
Mohamed, E.  S., Belal, A., Abd-Elmabod, S.  K., El-Shirbeny, M.  A., Gad, A., & Zahran, 
M. B. (2021). Smart farming for improving agricultural management. The Egyptian Journal of 
Remote Sensing and Space Sciences, 24(3), 971–981.
Moran, M. S., Inoue, Y., & Barnes, E. (1997). Opportunities and limitations for image-based remote 
sensing in precision crop management. Remote Sensing of Environment, 61(3), 319–346.
W. Ahmad et al.


---

295
Mulla, D. J. (2013). Twenty five years of remote sensing in precision agriculture: Key advances 
and remaining knowledge gaps. Biosystems Engineering, 114(4), 358–371.
Navalgund, R. R., Jayaraman, V., & Roy, P. (2007). Remote sensing applications: An overview. 
Current Science, 1747–1766.
Nebiker, S., Annen, A., Scherrer, M., & Oesch, D. (2008). A light-weight multispectral sensor for 
micro UAV—Opportunities for very high resolution airborne remote sensing. The International 
Archives of the Photogrammetry, Remote Sensing and Spatial Information Sciences, 37(B1), 
1193–1200.
Obaisi, A., Adegbeye, M., Elghandour, M. M., Barbabosa-Pliego, A., & Salem, A. (2022). Natural 
resource management and sustainable agriculture. In Handbook of climate change mitigation 
and adaptation (pp. 2577–2613). Springer.
Organization, W. H. (2023). Evaluation of certain contaminants in food: Ninety-third report of the 
joint fao/who expert committee on food additives. World Health Organization.
Pallottino, F., Antonucci, F., Costa, C., Bisaglia, C., Figorilli, S., & Menesatti, P. (2019). 
Optoelectronic proximal sensing vehicle-mounted technologies in precision agriculture: A 
review. Computers and Electronics in Agriculture, 162, 859–873.
Pardossi, A., Incrocci, L., Incrocci, G., Malorgio, F., Battista, P., Bacci, L., Rapi, B., Marzialetti, 
P., Hemming, J., & Balendonck, J. (2009). Root zone sensors for irrigation management in 
intensive agriculture. Sensors, 9(4), 2809–2835.
Partel, V., Kakarla, S. C., & Ampatzidis, Y. (2019). Development and evaluation of a low-cost and 
smart technology for precision weed management utilizing artificial intelligence. Computers 
and Electronics in Agriculture, 157, 339–350.
Peng, Y., Zhu, T. e., Li, Y., Dai, C., Fang, S., Gong, Y., Wu, X., Zhu, R., & Liu, K. (2019). Remote 
prediction of yield based on LAI estimation in oilseed rape under different planting methods 
and nitrogen fertilizer applications. Agricultural and Forest Meteorology, 271, 116–125.
Phang, S. K., Chiang, T. H. A., Happonen, A., & Chang, M. M. L. (2023). From satellite to UAV-­
based remote sensing: A review on precision agriculture. IEEE Access, 11, 127057–127076.
Prabhakar, M., Thirupathi, M., & Mani, M. (2022). Principles and application of remote sensing in 
crop pest management. In Trends in Horticultural Entomology (pp. 157–183).
Priya, N. K., Patil, S. S., Vishwakarma, S. K., Saikanth, D., Mishra, I., Tripathi, S., Pathak, A. K., 
& Shastri, S. (2025). Digital innovations in extension education: A review of emerging tech-
nologies and their impact on agricultural knowledge dissemination. Journal of Experimental 
Agriculture International, 47(5), 408–423.
Quarmby, N., Milnes, M., Hindle, T., & Silleos, N. (1993). The use of multi-temporal NDVI mea-
surements from AVHRR data for crop yield estimation and prediction. International Journal of 
Remote Sensing, 14(2), 199–210.
Reddy, C. A., Oraon, S., Bharti, S. D., Yadav, A. K., & Hazarika, S. (2024). Advancing disease 
management in agriculture: A review of plant pathology techniques. Plant Science Archives, 
9, 16–18.
Rehman, A., Farooq, M., Lee, D.-J., & Siddique, K. H. (2022). Sustainable agricultural prac-
tices for food security and ecosystem services. Environmental Science and Pollution Research, 
29(56), 84076–84095.
Segarra, J. (2024). Satellite imagery in precision agriculture. In P.  M. Priyadarshan, 
S. M. Jain, S. Penna, & J. M. Al-Khayri (Eds.), Digital agriculture: A solution for sustain-
able food and nutritional security (pp. 325–340). Springer International Publishing. https://doi.
org/10.1007/978-­3-­031-­43548-­5_10
Shang, M., & Xie, J. (2024). Agricultural sustainable development: Soil, water resources, biodi-
versity, climate change, and technological innovation. Advances in Resources Research, 4(2), 
181–204.
Sharma, S., Beslity, J. O., Rustad, L., Shelby, L. J., Manos, P. T., Khanal, P., Reinmann, A. B., & 
Khanal, C. (2024). Remote sensing and GIS in natural resource management: Comparing tools 
and emphasizing the importance of in-situ data. Remote Sensing, 16(22), 4161.
13  The Potential of Remote Sensing in Modern Agriculture


---

296
Singh, R. P., Roy, S., & Kogan, F. (2003). Vegetation and temperature condition indices from 
NOAA AVHRR data for drought monitoring over India. International Journal of Remote 
Sensing, 24(22), 4393–4402.
Sishodia, R. P., Ray, R. L., & Singh, S. K. (2020). Applications of remote sensing in precision 
agriculture: A review. Remote Sensing, 12(19), 3136.
Smith, A. M., & Blackshaw, R. E. (2003). Weed–crop discrimination using remote sensing: A 
detached leaf experiment. Weed Technology, 17(4), 811–820.
Sun, A.  Y., & Scanlon, B.  R. (2019). How can Big Data and machine learning benefit envi-
ronment and water management: A survey of methods, applications, and future directions. 
Environmental Research Letters, 14(7), 073001.
Sundaresan, J., Santosh, K., Déri, A., Roggema, R., & Singh, R. (2014). Geospatial technologies 
and climate change. Springer.
Taha, M. F., Mao, H., Zhang, Z., Elmasry, G., Awad, M. A., Abdalla, A., Mousa, S., Elwakeel, 
A. E., & Elsherbiny, O. (2025). Emerging technologies for precision crop management towards 
agriculture 5.0: A comprehensive overview. Agriculture, 15(6), 582.
Tahir, M. N., Lan, Y., Zhang, Y., Wenjiang, H., Wang, Y., & Naqvi, S. M. Z. A. (2023). Application 
of unmanned aerial vehicles in precision agriculture. In Precision agriculture (pp. 55–70). 
Elsevier.
Tal, A. (2025). The environmental impacts of overpopulation. Encyclopedia, 5(2), 45.
Thakur, A., Kumari, D., & Kumar, P. (2024). Climate change and agriculture: Assessing the rela-
tionship between agricultural practices, greenhouse gas emissions, and climate change. In A 
comprehensive exploration of soil, water, and air pollution in agriculture (p. 155).
Thenkabail, P. S. (2015). Remote sensing of water resources, disasters, and urban studies (1st ed.). 
CRC Press. https://doi.org/10.1201/b19321
Thorp, K., & Tian, L. (2004). A review on remote sensing of weeds in agriculture. Precision 
Agriculture, 5(5), 477–508.
Tsouros, D. C., Bibi, S., & Sarigiannidis, P. G. (2019). A review on UAV-based applications for 
precision agriculture. Information (Basel), 10(11), 349.
Uphoff, N. (2019). Improving international irrigation management with farmer participation: 
Getting the process right. Routledge.
Usha, K., & Singh, B. (2013). Potential applications of remote sensing in horticulture—A review. 
Scientia Horticulturae, 153, 71–83.
Viana, C. M., Freire, D., Abrantes, P., Rocha, J., & Pereira, P. (2022). Agricultural land systems 
importance for supporting food security and sustainable development goals: A systematic 
review. Science of the Total Environment, 806, 150718.
Wagner, W., Blöschl, G., Pampaloni, P., Calvet, J.-C., Bizzarri, B., Wigneron, J.-P., & Kerr, 
Y. (2007). Operational readiness of microwave remote sensing of soil moisture for hydrologic 
applications. Hydrology Research, 38(1), 1–20.
Wang, J., Wang, Y., Li, G., & Qi, Z. (2024). Integration of remote sensing and machine learning for 
precision agriculture: A comprehensive perspective on applications. Agronomy, 14(9), 1975.
Wang, X., Zeng, H., Yang, X., Shu, J., Wu, Q., Que, Y., Yang, X., Yi, X., Khalil, I., & Zomaya, 
A.  Y. (2025). Remote sensing revolutionizing agriculture: Toward a new frontier. Future 
Generation Computer Systems, 166, 107691.
Weiss, M., Jacob, F., & Duveiller, G. (2020). Remote sensing for agricultural applications: A meta-­
review. Remote Sensing of Environment, 236, 111402.
Wulder, M. A., Loveland, T. R., Roy, D. P., Crawford, C. J., Masek, J. G., Woodcock, C. E., Allen, 
R. G., Anderson, M. C., Belward, A. S., & Cohen, W. B. (2019). Current status of Landsat pro-
gram, science, and applications. Remote Sensing of Environment, 225, 127–147.
Xue, J., & Su, B. (2017). Significant remote sensing vegetation indices: A review of developments 
and applications. Journal of Sensors, 2017(1), 1353691.
Yang, Z., & Solangi, Y. A. (2024). Analyzing the relationship between natural resource manage-
ment, environmental protection, and agricultural economics for sustainable development in 
China. Journal of Cleaner Production, 450, 141862.
W. Ahmad et al.


---

297
Yost, M., Kitchen, N., Sudduth, K., Sadler, E., Drummond, S., & Volkmann, M. (2017). Long-term 
impact of a precision agriculture system on grain crop production. Precision Agriculture, 18(5), 
823–842.
Zhou, L., Chen, N., Chen, Z., & Xing, C. (2016). ROSCC: An efficient remote sensing observation-­
sharing method based on cloud computing for soil moisture mapping in precision agriculture. 
IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing, 9(12), 
5588–5598.
Zhu, L., Suomalainen, J., Liu, J., Hyyppä, J., Kaartinen, H., & Haggren, H. (2018). A review: 
Remote sensing sensors. In Multi-purposeful application of geospatial data (Vol. 19, 
pp. 19–42).
Zwiggelaar, R. (1998). A review of spectral properties of plants and their potential use for crop/
weed discrimination in row-crops. Crop Protection, 17(3), 189–206.
13  The Potential of Remote Sensing in Modern Agriculture
