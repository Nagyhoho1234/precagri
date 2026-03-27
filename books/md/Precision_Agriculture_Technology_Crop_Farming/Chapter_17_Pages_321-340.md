# Pages 321-340

*Source: PA Technology for Crop Farming, pages 321-340*

307
State of the Art and Future Requirements
As a very rough assessment, it may be generalized that small- and medium-sized 
farms still work with on-farm systems as most of them have personal field-based 
knowledge and experience, whereas larger farms with more employees and less field-
based information prefer either contractors for fertilizing or plant protection, or rely 
more on the on-farm dominant machinery supplier.
10.3.1  Data Acquisition and Data Analysis
Automatic process data acquisition is mainly used to establish comprehensive field 
records and provide cost element data for bookkeeping (Steinberger, 2012). Data acqui-
sition systems differ widely and there is still no data definition standard (Table 10.4).
Data processing is going through a change. Smaller farms often retain special 
software packages with data history of cultivated fields tailored to simplified usage 
and with more or less no specialized analytical tools. By focusing on some methods 
of PA, improved software packages are used with a central database and with farm-
specific analytical tools (Daberkow and McBride, 2003). Very often, those systems 
are offered with the cooperation of tractor manufacturers and contractual partners to 
simplify data transfer from mobile technology to the farm database and the software 
tools at the farm.
Data storage in the cloud at this time is an exception, mainly owing to questions 
of data ownership and data security. Also, concerns related to financial data and 
financial information may be seen as an obstacle when using this more beneficial and 
more powerful data handling possibility.
TABLE 10.3
Data Handling Systems
System
Characteristics
Advantage
Disadvantage
On-farm
On-farm data storage
On-farm-specific 
software
Private data ownership
Preferred hardware
Specialized software
Being alone in
•	 Long-term data storage
•	 Hardware exchange
•	 Software update
Provider
(fertilizer, plant 
protection, 
contractor, etc.)
Data storage
Farm-related analyses 
and predictions
No on-farm infrastructure
Analyses be demand
Predictions by demand
Specialized on-farm services
Only provider-specific 
predictions
Data ownership?
Data security?
Manufacturer
Data storage
Remote machine 
analysis and service
No on-farm infrastructure
Improved machinery service 
and repair
Farm data contribute to 
machinery improvement
Only company related 
provider-specific 
predictions
Data ownership?
Data security?
Cloud
Offered by software 
companies and others
Data storage
Access of web-based 
apps and services
No on-farm infrastructure
Great choice in required apps
Ongoing development of new 
and more beneficial apps
Data ownership?
Data security?
  


---

308
Precision Agriculture Technology for Crop Farming
10.3.1.1  Soil Mapping
Although they were not seen as part of precision farming in the past, very detailed 
soil maps were established and have been available on-farm for field-related mea-
sures for a long time. The resolution of these solely analog documents differs from 
region to region and from country to country, and they are increasingly being offered 
at no charge.
Today, soil mapping systems identify soil type and soil nutrients. The former are 
mainly detected on-the-go using electromagnetic or electroconductivity sensors such 
as EM38® or Veris®, whereas soil nutrient data are mainly gathered through soil 
sampling technologies and associated chemical analysis (Friedman, 2005; Ladoni 
et al., 2010; Sinfield et al., 2010). Often, environmental laws determine the time 
intervals of soil nutrient examinations.
Soil type and soil nutrient data are mainly used to establish field-specific homo-
geneous fertilizing strategies according to the base nutrients (once in a growing 
season) and nitrogen fertilization, either once or multiple times, in a growing 
season.
10.3.1.2  Yield Mapping
The yield monitor, used in combine harvesters, was one of the first widely adopted 
precision farming technologies (Schueller et  al. 1985; Searcy et  al., 1989; Reyns 
et al., 2002). In yield monitors, data acquisition is carried out with specific sensors 
and processors. Signal processing at the combine is performed in a company-specific 
way. Nearly all high-performance harvesters are equipped with yield monitors using 
different sensor types depending on the harvested crop. In grain harvesting tech-
nologies as well as in forage harvesters, moisture sensors are also state of the art 
(Table 10.5).
Data transfer to the farm management system (FMS) and mapping software is 
part of the yield monitoring system. Mapping with GIS software mostly differenti-
ates yields into classes of one-metric ton and can be achieved by grid mapping or 
contour mapping (Figure 10.6).
TABLE 10.4
Process Data Acquisition Systems
System
Sensor Data
Data Transmission
Standard
Specialized implement 
controllers
Implement, location, time, 
throughput (as applied)
None
No
Multipurpose process 
controllers
Implement, location, time, 
throughput (as applied)
Chip card, USB
No
Tractor terminals
Tractor, location, time, implement 
(if ECU) throughput (as applied)
USB, radio
No
ISOBUS task 
controllers
Tractor, location, time, implement 
(if ECU) throughput (as applied)
USB, radio
Partly following 
ISO XML
Controllers at 
self-propelled vehicles
Vehicle, location, time, 
throughput (gathered/as applied)
Paper print, USB, 
radio
No
  


---

309
State of the Art and Future Requirements
Grid mapping simply puts all available yield measurement values, according to 
their position, into a grid. Grid sizes may be a single or multiples of the working 
width of the combine or may be related to the working width of the application 
technologies, again as a single or in multiples. Yield measurement values are aver-
aged with their standard deviation to show the mean of a grid and the variation in it. 
Different colors represent yield zones with different colors in different yield monitor 
systems.
TABLE 10.5
Yield Monitors in Harvesting Technologies
Harvester
Sensor Type
Moisture Sensor
Relative Accuracy (%)
Grain
Impact, light barrier
Capacitive
5–10
Cotton
Light barrier
–
5–10
Forage
Feed roller displacement
Capacitive and NIR
5–15
Root crops
Weigh cells
–
5–10
Sugarcane
Weigh cells, roller 
displacement
–
5–15
Source:	 Demmel, M. 2007. Landtechnik, 62 SH: 270–271; Vellidis, G. et al. 2003. Applied 
Engineering in Agriculture, 19:259–272; Ehlert, D. 2002. Biosystems Engineering, 
83:47–53; Demmel, M. 2013. Site-specific recording of yields. In Heege, H.J. (Ed.), 
Precision in Crop Farming. Springer, Berlin, Germany, pp. 314–329; Molin, J.P. and 
L.A. Menegatti. 2004. Field-testing of a sugar cane yield monitor in Brazil. ASABE St. 
Joseph, MI, USA, Paper No. 041099. With permission.
3.0–3.5 t/ha
3.5–4.0 t/ha
4.0–4.5 t/ha
4.5–5.0 t/ha
5.0–5.5 t/ha
5.5–6.0 t/ha
6.0–6.5 t/ha
6.5–7.0 t/ha
7.0–7.5 t/ha
100 m
No location
Up to 4 t/ha
4–6 t/ha
6–8 t/ha
>8 t/ha
Grid size 24.24 m
Values/grid   7
Values total   2302
Selected   2285
FIGURE 10.6  Yield maps in contour shape (left) and grid shape (right).
  


---

310
Precision Agriculture Technology for Crop Farming
Contour mapping is based on geostatistical data processing operations and allows 
for very sophisticated yield differentiation. Research is ongoing to reduce or exclude 
measurement errors caused by neighborhood influences (up and back harvesting 
design) or by variations in the working velocities or interrupts in the work flow (Lyle 
et al., 2014).
Nevertheless, all mapping systems deal with unavoidable measurement errors 
caused at the field end by filling and emptying the material flow. Consequently, yield 
maps of small fields (short field length) show more faulty information compared to 
larger fields or plots.
In an overall assessment, it can be noticed that yield mapping is widely adopted 
at the farm level. First of all, it makes the main target of farming, the yield, and its 
variety, visible within the field and, in so doing, allows a more precise reaction for 
future growing seasons. As a first measurement procedure, it also provides existing 
knowledge and experience of the given yield performance of a field.
Taking those results into consideration, for example, a generated map of a field-
based nitrogen balance, will then offer more “true information” as well as a better 
understanding of the findings in the map (Figure 10.7).
Regarding fertilizing, the often established component, classification may be 
improved by differentiation related to the “mean yield” of the field. A first map 
may be divided into two classes with yield above and yield below the average. Most 
fields may better fit into a system with three yield classes, for example, ±10% around 
the average and classes above and below. Finally, a system with five classes, first 
with ±10% around the average, another two classes with 20% above and below the 
average class, and a further two classes above and below, may represent the in-field 
yield variations in an operation-oriented way. In this way, farm-specific strategies 
based on control and accuracy of the available fertilization technology will be able 
to precisely apply the required amount of nutrients in a site-specific manner.
Oberer Flachweiher
Unterer Flachweiher
200 m
Viehter Leiten
Remaining nitrogen
Less than 12.5%
12.5%–25.0%
25.0%–37.5%
More than 37.5%
Maximum            44%
Grid size             50 m
Values per grid       25
Total values        2302
Selected values  2285
FIGURE 10.7  Nitrogen residuals after uniform application. (From Scheyern “Flachfeld,” 
1991. With permission.)
  


---

311
State of the Art and Future Requirements
There are also many concerns against repeated yield monitoring:
•	 Yield maps generated from yield data of different manufacturers within a 
field or within a growing period may not be comparable as there is no stan-
dard in data harmonizing and data processing. Yield maps in this way are 
often colored pictures only.
•	 Repeated yield measurement is influenced by different weather conditions 
and by different crops in a crop rotation. Even with similar crop manage-
ment procedures, it is very difficult to analyze and interpret the results. 
Also, crops for which there is no current practical yield measurement tech-
nology available do have an important influence.
•	 Finally, data handling in the long term is difficult, especially on smaller 
farms with no specialists in data storage and retrieval.
10.3.1.3  Weather Monitoring
Crop farming depends on climate conditions in regard to field measures or to pro-
duced yield of a field. In the same way, weather conditions at a farm may vary widely, 
especially in regard to wind speed, with implications for pest management and in 
rainfall, with an impact on fertilization and nutrient movements in the soil. Also, 
any operation scheduling depends on weather conditions and forecasts (O’Neal et al., 
2004).
Larger farms as well as farms with a certain topographic differentiation of fields 
need more regional differentiated weather data obtained from their own weather 
stations. Standardized sensors with standardized signal processing algorithms allow 
the utilization of nearly all weather stations offered in the market. The data link 
can be either a wired interconnection or through radio communication to the FMS, 
where the first may cause problems due to lightning and thunderstorms, but offers 
independence through a parallel power supply.
Weather forecasting has improved during the last decades, by having the use of 
more powerful computers and more sophisticated models. The on-farm use of this 
information is often free of charge, while more detailed information needs specific 
contracts with suppliers or may be a free-of-cost amendment offered by other service 
providers or by leading agricultural machinery suppliers.
10.3.2  Administration
Farm management depends on or is increasingly influenced by laws and regulations 
formulated by legislation. Examples of restrictions in different parts of the world are
•	 Nitrogen restrictions, which allow a maximum amount per hectare docu-
mented through so-called farm-gate regimes. More diverse regulations 
already look to the field-gate and it might be expected that in the near future, 
together with improved site-specific technologies, the gate will come to the 
part-field.
•	 Use of prohibited agents, especially in pest protection scenarios.
  


---

312
Precision Agriculture Technology for Crop Farming
•	 Limited time intervals in conjunction with applications of manure to frozen 
soil or during times of no plant growth, which keep lateral flow and ground 
water contamination in check.
•	 Exclusion zones of natural resources such as waterways, surfaces with an 
inclination higher than a given threshold and restricted areas of nonarable 
land.
In all these examples, precise data acquisition without gaps and verifiable docu-
mentation have to be guaranteed.
10.3.3  On-Farm Research
Plant treatments by fertilizing, pest management, and irrigation mainly follow com-
mon models and/or adviser-created recommendations. While the former suggestions 
are based on universal references, the latter may be more related to real farm condi-
tions. Therefore, whenever local conditions should be integrated more intensively, 
on-farm research is crucial. Mainly focusing on fertilizing or pest management, dif-
ferent types of implementation can be chosen:
•	 Untreated windows are able to show the effect of any surrounding applica-
tions during fertilization or spraying.
•	 Strips with different application rates allow the evaluation of varying 
amounts or concentrations of agents.
•	 Small test plots with identical treatments and different varieties give genu-
ine information about the performance of a particular variety.
All-in-all, on-farm research needs precise treatment as well as precise and spe-
cific data acquisition. The outcome contributes mainly to the farm management itself 
with the focus on increasing profit. It also contributes to more precise fieldwork in 
homogeneous treatments during fertilizing, pest management, and irrigation, avoid-
ing over-applications as well as shortcomings resulting in reduced yields or in dan-
gerous infestation.
10.3.4  Quality Management
Farms tend to grow and farm work often is transferred from family workers or well-
trained farm workers to untrained laborers in full-time or part-time employment. 
Also, the transition of field work to contractors and/or machinery communities (joint 
ownership) is increasing, and in all these cases, monitoring will suffer.
More precise farm management, therefore, needs a well-defined work order and 
detailed data from any field activity, which might be included in existing field records 
or in quality management data pools (Kruize et al., 2013; Nawi et al., 2014).
10.3.4.1  Traceability and Good Agricultural Practices
When considering the farm management activities mentioned in this subchapter, it 
might become clear that high-quality data acquisition, together with application of 
  


---

313
State of the Art and Future Requirements
different methods, which is how PA is defined, are fundamental requirements for 
more precise farming.
Data storage, in the same way, is the second challenge. Agricultural data will 
become very valuable over time. This information requires sophisticated data man-
agement systems and long-term data storage tools with adoption of new storage 
devices and enhanced formats. Special attention therefore should be given to the 
ownership and safety of data.
Large gaps, however, remain in the documentation storage scenario. These are 
mainly related to nonsensor-based or nonautomated data acquisition processes:
•	 Worker identification in common and especially in regard to hazardous 
agents or implements
•	 Implements without electronics in tractor–implement combinations follow-
ing the ISOBUS
•	 Agents for seeding, planting, fertilizing, and plant protection
•	 Yield sensors in all of the used harvesting technologies
•	 Soil stress and soil compaction caused by field work under suboptimal con-
ditions or created by improper tires or tire inflation pressure or by too high 
axle loads (Demmel et al., 2008; Hemmat and Adamchuk, 2008)
Consequently, the data where failures will occur are generally manually acquired, 
as humans are never perfect:
•	 Forgotten in times of heavy workload or at the end of a long working day
•	 Wrong figures either as wrong or unclear reception or willfully done to hide 
the right ones
•	 No perception, regarding certain items such as soil damage or soil crouching
•	 Others
Finally, thorough data records document attempts to perform farm work more 
precisely, to fulfill community laws and regulations, to achieve the required quality 
items in field operations, and to trace products back to the field and plot, if required 
(see Chapter 9 of this book).
10.4  CROP MANAGEMENT
Advanced agricultural technology, new sensors, data processing, and powerful 
software systems may be seen as the key elements of site-specific crop production 
and crop management (Auernhammer and Schueller, 1999; Schueller, 2002). These 
elements were first driven by profit maximization, mainly focusing on yield and 
fertilization; today, environmental issues gain higher importance (Bongiovanni and 
Lowenberg-Deboer, 2004). In this way, the ideas and possibilities of this concept 
are provided to conventional as well as organic farming systems, even though in 
the latter precision farming is still not the mainstream and many constraints can be 
observed.
  


---

314
Precision Agriculture Technology for Crop Farming
Crop management covers the whole plant growing season with tillage at the 
beginning, and seeding or planting, followed by application measures of fertiliza-
tion, plant protection and irrigation, and, finally, with the harvesting of grown plants 
(Figure 10.8).
However, the use of precision farming technologies today differs widely in crop 
management activities.
10.4.1  Tillage
Although tillage has not been long in the focus of precision farming applications, a 
number of utilities have been applied to tillage measures, and spatial variable tillage 
(by intensity and depth) has been investigated and discussed.
GNSS-based automated guidance of tractors has the strongest influence on the 
optimization of tillage. Its main goal is to avoid overlapping or gaps. Different inves-
tigations have shown that overlapping can be reduced by 5%–10%, and the relative 
­figures increase with smaller working widths. Further, changed turning regimes—
wide U-turns with skipping passes instead of swallow tail turns—will reduce turning 
times by one-third. This increases the field efficiency on short fields and with small 
working width (small-scale farming). The possibility of combining automatic steering 
with headland automation of tractors increases these effects and reduces the workload.
Some investigations have tried to evaluate the effects of site-specific primary till-
age, varying the tillage depth according to soil type and soil moisture (Figure 10.9). 
While soil type does not change over time, soil moisture is a variable and, today, 
Expert knowledge
Soil map
Remote sensing
Management
analyses
mapping
Prediction
application maps
Location sensing
Plant protection
Input from air
Fertilization
Water
Soil
Mineral
fertilizer
Solid/liquid
manure
Seeding
planting
Soil nutrients
Weather
Yield
ISOBUS
NH4
Clay
Loam
Sand
FIGURE 10.8  Site-specific crop management in precision agriculture. (Adapted from 
Sommer, C. and H.-H. Voßhenrich. 2004. Managementsystem für den ortsspezifischen 
Pflanzenbau. Verbundprojekt pre agro, Darmstadt, Germany, Chap. 4: 121–150, CD-ROM 
43013, http://www.preagro.de/Veroeff/Liste.php3.)
  


---

315
State of the Art and Future Requirements
hard to measure on-the-go. Therefore, the adoption of site-specific tillage first needs 
reliable soil moisture sensors.
The rise of controlled traffic farming, a farming strategy concentrating all field 
traffic on permanent tracks and for the first time discussed in the 1980s, was facili-
tated by minimum till and no-till technology and the availability of automatic guid-
ance systems for agricultural machinery. Although it is an entire system, it will be 
mentioned here (Demmel et al., 2012a,b).
10.4.2  Seeding and Planting
From the very beginning, seeding and planting have been the processes with the 
highest requirement for precision. They constitute the fundamentals of a crop stand. 
Traditionally, markers have been used to accurately align passes while travelling the 
field. In advanced plant production systems, during seeding, track lines laid out by 
multiplying seeding implementation widths are established, matching the working 
width of the application technology. In manually guided seeding, those track lines 
show, in the average, overly narrow distances up to 8% of working width, and also 
show the higher overlapping caused by increasing slope.
Besides tillage, seeding and planting are increasingly being carried out with the 
assistance of GNSS guidance systems. This makes sense, with the increased work-
ing width of seeders and planters in both the rear-mounted and the trailed tractor 
Start
Yes
Yes
Yes
Yes
No
Shallow tillage operations
Erosion endangered
slope
Humus condition
insufficient
Hydromorph attributes
Clay concentration
<12%
No
No
No
Deep tillage operations
FIGURE 10.9  Algorithms of site-specific primary tillage. (Modified from Sommer, C. and 
H.-H. Voßhenrich. 2004. Soil cultivation and sowing. In KTBL (Ed.), Managementsystem für 
den ortsspezifischen Pflanzenbau. Verbundprojekt pre agro, Darmstadt, Germany, Chapter 4: 
121–150, CD-ROM 43013, http://www.preagro.de/Veroeff/Liste.php3.)
  


---

316
Precision Agriculture Technology for Crop Farming
implement configuration. Parallel passes with this technology will come to a preci-
sion of ±0.02–0.05 m in flat areas and under nonslippery soil conditions. Pass con-
nection errors are usually smaller with rear-mounted equipment, as the position of 
the location sensor is still close to the implement and might also be reduced in the 
tractor implement geometry stored in the ISOBUS controller.
With trailed seeding and planting combinations, the seeding/planting tools are a 
long distance from the tractor-mounted location sensor. Consequently, under unfavor-
able conditions, the pass-to-pass errors increase. An additional location sensor at the 
implement can optimize the guidance of the tractor to overcome this problem. Another 
possibility is a second active steering system with a GNSS receiver at the implement.
GNSS-based position location also allows for section control of seed drills or 
planters, a function that automatically switches the whole metering unit, or sections 
or single rows of a planter, on or off at the headland to avoid overlapping. This func-
tion not only reduces seed costs, it also improves plant growing in critical areas at the 
headlands and makes harvesting easier at the end of the season.
Based on soil type and topographic (three-dimensional) maps, farmers tend to 
vary plant density, especially during planting. Electronically controlled electric 
drives of the metering units of modern planters and seed drills make the adaptation 
of the seed rate to changing conditions in the field possible, either manually by the 
driver or based on maps. These technologies also allow for equal-distance planting 
in areas with a triangular or rectangular geography. In the future, weeding and even 
pest control may simply be taken over by small autonomous field robots working 
across the field or following weed spots. Even single plant husbandry would become 
possible in this planting design.
10.4.3  Application in Fertilization
Following local yield measurements in combine harvesters and georeferenced soil 
sampling, site-specific fertilization was a very quickly adopted implementation 
(Auernhammer et al., 1999). From a systematic point of view, there are three dif-
ferent approaches to master this new challenge and possibility (Auernhammer et al., 
1999), as shown in Figure 10.10.
10.4.3.1  Fertilizing by Balance
Based on local yield measurement from the previous harvest combined with soil 
nutrient sampling and analyses at the beginning of the vegetation, a highly reliable 
estimation of needed nutrients related to a nutrient balance can be achieved. It may 
be called “farming by balance” or, nowadays, “prescription farming.” Additionally, 
long-term information from the historic data of a field can be taken into estimation. 
But whatever decisions are taken, this concept mainly focuses on “one-treatment 
only” applications, as any changes within the growing season cannot, or can only 
be included with low reliability, into the final determination. This approach is deal-
ing with basic nutrients (P, K, Ca, etc.), one application of nitrogen only, the choice 
of the mostly beneficial crop variety, and the adjacent needed/preferred chemicals. 
Fertilizing operations then are based on application maps and appropriate applica-
tion implements.
  


---

317
State of the Art and Future Requirements
Application maps are typically grid-based. The grid size is limited by either the 
working width of the spreader (it makes no sense if narrower) or by the section width 
when section control is available. Application maps may follow definitions in an 
ISOBUS system or might be in a proprietary format related to the used spreader con-
troller. Application implements may be either spin spreaders or air spreaders, while 
spin spreaders usually have no section control units or a maximum of two section con-
trol units, and can deliver only one fertilizer type, either a single or a mixed nutrient 
agent, according to the required nutrient application. Control of the required distribu-
tion amount strictly follows the map and causes more rapid rather than smooth adjust-
ments. Highly precise dosing is possible when the controller takes care of the time of 
flight in relation to the distributed material, adjusting the required amount of output 
prior to the map-based boundary. Nonuniform driving speeds cause less precision.
Air spreaders support section control but still follow the above-stated principles in 
distribution. Additionally, there is an extra influence from curved application tracks. 
This curve may be integrated into the control algorithms if path planning informa-
tion is available to the application map. Otherwise, under- or over-application at the 
boom ends is unavoidable. Moreover, on-the-go nutrient mixing is an option avail-
able through a multibin design of the spreader (Peisl, 1993), shown in Figure 10.11.
10.4.3.2  Fertilizing by Growth
Whenever multiple applications deliver benefits, for example, avoiding overfertiliza-
tion and allowing a reaction to unforeseen weather conditions, the growth factor has 
to be included in application management. This is the case in nitrogen fertilizing and 
especially under humid conditions with unpredictable rainfall. Under these condi-
tions, the needed amount of fertilizer at a certain time results from the difference 
between the aspired growth target and the on-site growth situation.
Farming by growth
Farming by sustainability
Fertilization
Beginning of vegetation
Preceding crop
Farming by balance
Mapping approach
On-the-go
real-time approach with map overlay
On-the-go
real-time approach
Site-speciﬁc
reference
(limitations)
Mapping
software
Lab
Crop
Crop
N, resistance,
others
Crop
reference
Yield
target
Soil moisture
Growth ÷ target
comparision
Growth ÷ target
comparision
Crop
reference
(set points)
Yield
target
(goal)
Yield target
Mapping software
Lab
1
1
1
2
2
2
3
3
3
3
FIGURE 10.10  Theoretical approaches of site-specific fertilization.
  


---

318
Precision Agriculture Technology for Crop Farming
It is well known that the greenness of crops is an indication of the amount of 
chlorophyll and it is also well known that there is a very close correlation between 
chlorophyll content and nitrogen uptake, as chlorophyll mainly consists of nitro-
gen. Therefore, a greenness or chlorophyll sensor could give the needed information 
to determine the required amount of nitrogen derived from a standardized growth 
development curve of a specific variety with respect to the expected yield.
This type of precision fertilization is well adopted (Table 10.6), especially in 
Europe, with split nitrogen fertilizing strategies in three to four applications.
There are more than 1000 systems in operation in Europe (as of 2014) with an 
average field capacity per system of around 4,000 ha/year. The standard control pro-
cedure adds more nitrogen to those parts of the fields with lower biomass; this is 
often changed to the opposite for the last dressing. The majority of the systems take 
TABLE 10.6
Crop Growth Sensors in Nitrogen Fertilizing Systems
Sensor Type
Principle
Vegetation Index
Wavelength
Algorithm
Fertilizing System
Yara N-Sensor
Passive
S1, S2
Confidential
Yes
Online
Yara ALS
Active
S1
730, 760
Yes
Online
CropCircle 430
Active
NDVI, WDVI
630, 730, 780
No
Online
GreenSeeker
Active
NDVI
656, 774
No
Online
Isaria
Active
IRMI
Confidential
Yes
Online with map overlay
Source:	 Adapted from Maidl, F.-X., A. Spicker, and K.-J. Hülsbergen. 2014. LfL-Schriftenreihe Heft 7, 
Neue Techniken im Ackerbau, Hrsg.: G. Wendl. Bayerische Landesanstalt für Landwirtschaft, 
Freising, Germany, pp. 63–74 (ISSN 1611–4159).
Conveyor chain
Metering wheel
Mixing auger
Horizontal auger
Vertical auger
Blower
Air manifold
Nozzle
deﬂector
Boom pipe
Paddle
Pocket
Venturi
Distributor head
Micronutrient bin
Product
bins
Field map
Hydraulic
valves
Microprocessor
Impregnation
pump
FIGURE 10.11  Design of a truck-mounted multibin fertilizer air spreader.
  


---

319
State of the Art and Future Requirements
control of rear-mounted spin spreaders through proprietary data link interfaces. The 
sensors are typically mounted at the cabin roof of the tractor in a fixed position 
through the growing season with simplified cabling, and normally there is no loca-
tion sensor.
A more detailed assessment of the aims using those online systems delivers four 
different strategies (Leithold, 2014):
•	 Yield maximization in more than 50% of use with the risk and the accep-
tance of overfertilization and also with extended fertilizer costs.
•	 Quality optimization in about 30% improving the protein content.
•	 Crop harmonization in about 10% to get higher harvesting performance.
•	 Manual overcontrol in about 5% when soil properties are known or visible 
on-the-go.
Today, manufacturer-specific control algorithms cover the main cereal crops, 
including maize and rapeseed, and long-term investigations into their use with pota-
toes and other root crops have also started.
Wireless data transmission, integration into the ISOBUS standard, and the use of 
the ISOBUS user terminals (UT), follow the efforts using standardized electronic 
communication systems and allow a simple sensor movement to other tractor–
spreader combinations. Location sensing can be used with the ISOBUS to allow the 
generation of “as-applied maps” via the task controller (TC).
10.4.3.3  Fertilizing by Sustainability
Compared to manually controlled nitrogen application, any growth sensor replaces 
the “eye of a farmer” only where all his field experience and knowledge is side-
lined. In a sustainable system, therefore, the “farmer’s brain” must be included into 
the set-point definitions together with long-term spatial field data such as soil type, 
topography, local yields, soil resistance, rain fall, and others. This requires a sensor 
with a map-overlay system, which is able to make an adjustment of the growth sensor 
signals either given as a function of statistically well-confirmed dependencies or by 
well-established agronomical rules of interactions (Figure 10.12).
The final set point of the required local application can be derived through sensor 
fusion. When integrated into the ISOBUS standard, this technology could widely be 
used in mineral fertilizing as well as in organic fertilizing, pest management, and in 
seeding and planting (Ostermeier, 2013).
10.4.3.4  Organic Fertilization
Besides mineral fertilizing where farmers always try to make the most precise appli-
cation, organic fertilization remains in the background. This might be acceptable 
in manure spreading as this type of organic fertilizer may be seen as a soil agent 
improving the organic matter in the soil and contributing to the stabilizing of humus. 
But in conjunction with slurry, known as a rapid effective nitrogen fertilizer, it is 
inadmissible. Besides, the indispensable requirement of highly precise pass-to-pass 
operation using two different solutions can be seen at this time:
  


---

320
Precision Agriculture Technology for Crop Farming
•	 Uniform or even site-specific spreading of manure may be based on wagon 
platforms with weight sensors together with a variable hydraulic drive to feed 
the manure to the spreading unit according to the planned application rate. 
Either homogeneous or site-specific application may be addressed in this way.
•	 In slurry application, on-the-go measurement of the flow rate and the nitro-
gen content is essential. NIR sensors show good results (Reeves III and 
Van Kessel, 2000) and allow precise nitrogen application in the field, as is 
followed in the management of mineral nitrogen fertilizer. Also, P and K 
contents may be introduced into a more precise slurry application.
Again, also in organic fertilizing, location sensing is a must to be able to create 
“as-applied” maps for long-term improved field management.
10.4.3.5  All-in-All
Fertilization, especially site-specific nitrogen fertilization, can be seen as the most 
advanced precision farming technology at the field level today. Depending on given 
situations and related to nutrient requirements, “well predicted one application only” 
or “growth adjusted multiple” operations can respond precisely in a site-specific man-
ner to avoid overfertilization with leaching, as well as to avoid underapplication, which 
causes yield losses. Nevertheless, some problems at the farm level can still be seen:
•	 Prediction of fertilizer amounts often follows simple balance attempts where 
historical field data are neglected, or due to data handling, are not available.
+
Increasing amount
70
60
< 723.63
≥ 723.63
≥ 722.87
REIP_1
REIP_1
REIP_1
REIP_1
T_Force
T_Force
Yield_98
< 722.87
< 722.14
≥ 722.14
≥ 7.65
≥ 724.54
≥ 30.75
< 30.75
≥ 24.83
< 24.83
< 7.65
< 724.54
50
40
40
30
40
30
High reflection
Low reflection
+
+
+
+
+
+
+
–
–
–
–
–
–
–
REIP_1
T-Force
Yield_98
Red edge inflection point after 1st dressing → Present growing situation
Soil resistance measured in draft control during tillage → Soil type
Yield map from 1998 → Fertility
Required N-fertilization amount [kg/ha]
Decreasing amount
–
FIGURE 10.12  Decision tree formulating site-specific nitrogen requirement through 
data mining. (From Weigert, G. 2006. Data Mining und Wissensentdeckung im Precision 
Farming-Entwicklung von ökonomisch optimierten Entscheidungsregeln zur kleinräumi-
gen Stickstoff-Ausbringung. Dissertation: Technische Universität München, Professur für 
Unternehmensforschung und Informationsmanagement, Freising-Weihenstephan, Germany, 
http://mediatum.ub.tum.de/?id=603736. With permission.)
  


---

321
State of the Art and Future Requirements
•	 In multiple application strategies, growth sensors offer a high potential 
through real-time crop state measurement but are still restricted to cereals. 
Application algorithms cover selected plant varieties only and in most cases 
a calibration at the field is required.
•	 Application implements are able to guarantee highly precise dosing with 
section control. Precise pass-to-pass operation prevents overlapping, but 
in nonlinear field structures, under and over supply takes place when no 
pass planning information or true look-ahead direction sensor is part of the 
system.
•	 Application control based on application maps normally generates stepwise 
set-point adjustments with no smooth and therefore no natural transitions.
•	 Sensor fusion with historic field data in systems with growth sensors are 
still an exception.
•	 Data communication in tractor–spreader combinations often is proprietary 
and forces the farmer to stay with the established system, having no choice 
to replace either the tractor or the spreader without new problems and open 
questions.
10.4.4  Application in Plant Protection
Contrary to fertilization with a wide range of specific strategies to rate the neces-
sary amount of nutrients in relation to an established yield target, non-GMO plant 
protection measures can hardly be determined in advance. Treatments regularly take 
charge when monitoring shows an infestation greater than a defined threshold, or 
when spot-wise critical expansions of weeds, insects, or fungi are observed. In other 
words, plant protection either means monitoring in the first stage, or neglecting the 
given situation and following well-established recommendations with homogeneous 
whole-field treatments.
10.4.4.1  Monitoring
When farm and field sizes grow larger, thorough and accurate monitoring requires 
an exponentially increasing time when no dedicated aids or tools are available. Thus, 
comprehensive research activities have been carried out worldwide to close this gap, 
by looking for sensors and on-the-go weed detection methods on tractor–sprayer 
combinations or on autonomous vehicles or unmanned aerial vehicles (UAVs) (Thorp 
and Tian, 2004; Sankaran et al., 2010; Zhang and Kovacs, 2012; Pérez-Ruiz et al., 
2015). At the field level, however, few of these solutions can be found.
Besides governmental organized or extension-based plant monitoring activities 
covering all major crops and all important plant infestations, on-farm monitoring 
with sensors in combination with the sprayer is starting to be adopted:
•	 Tractor mounted or spray boom-located NIR-based growth sensors are used 
to detect local biomass and apply more agents in dense crop standings and 
in the opposite way during whole-field treatments.
•	 Also, tractor-front-mounted plant-density sensors are used to react in a 
similar way.
  


---

322
Precision Agriculture Technology for Crop Farming
10.4.4.2  Application
Owing to the development of powerful herbicides, fungicides, and insecticides, 
chemical plant protection has played and continues to play a key role in the develop-
ment of modern agricultural plant production. Application technology has followed 
this trend. Its performance was increased by wider spraying booms, larger solution 
tanks, and faster working speeds. Application rates have been dramatically reduced, 
increasing the requirements on a precise allocation. Electronics became the most 
appropriate technology and today they are integrated in nearly all sprayers in “devel-
oped” plant production regions.
Electric three-way or by-pass valves regulate the liquid flow in a closed-loop con-
trol system according to the required spray pressure with regard to nozzle type and 
application rate. Radar velocity sensors or speed data from GNSS receivers pro-
vide slip-free true ground speed information. Position data from GNSS receivers 
also allow for electronic section control based on application maps. Boom control 
requires more attention with wider spraying booms in rough and hilly fields as well 
as when working at higher speeds. In this case, high-performance sprayers include 
distance sensors in the boom sections to facilitate active hydraulic or electrical boom 
distance control, and active boom suspension.
With trailed sprayers and nonlinear field structures, sprayer wheels might destroy 
additional plants when no action is taken to guide the sprayer within the tractor 
path. Precision sprayer track-guidance measures tractor steering and actuates with 
adjusted guidance activities in the sprayer drawbar. But nevertheless, even with 
sprayer track control, curved passes result in under- and over-application at both 
boom ends if the pass direction is not integrated into the control algorithms and/
or driving speed is too high in relation to control time delay and nozzle adjustment 
time. An example is shown in Luck et al. (2011), where during spraying with a single 
nozzle control in irregular field shapes of a total of 185 ha, nearly 20 ha received less 
than 90% and nearly 13 ha more than 110% of the target rate.
And finally, as described above, NIR-based single nozzle control can become a 
part of the site-specific treatment that controls the output volume in accordance with 
the locally sensed crop biomass. Or the sensor signal can be used to create local 
overcontrol in accordance with predefined site-specific application set points.
10.4.4.3  Mechanical Weeding
In cereals, nearly half of the chemicals are used for weed control. From an envi-
ronment-friendly standpoint, most of the pesticides could be replaced by mechani-
cal weeding. On the one hand, vision-based implement guidance is available and 
mainly used in row crops or in cereals with wide row distances; typically, organic 
farmers use this technology more often than the conventional ones. On the other 
hand, GNSS-based RTK implement guidance is available. Both technologies allow 
for interrow weeding whereas in-row weeding still suffers.
10.4.4.4  All-in-All
In general, all of these electronic and sensor-based control prospects offer highest 
precision during application of chemicals at the field level. But in the future, these 
  


---

323
State of the Art and Future Requirements
treatments have to be improved by more localized information. Ongoing develop-
ment of in-field monitoring therefore is the key to environmentally sound plant pro-
tection measures with the following challenges:
•	 Any manual monitoring is time consuming and requires very special 
knowledge.
•	 Adapted sensor technologies related to a fast and clear identification of 
weeds, fungi, and insects are still not available.
•	 Autonomous air-based or land-based platforms for such sensors are not 
available or have problems in use at the farm level.
•	 Also, monitoring systems with cognitive capabilities to identify and main-
tain spots with different propagations in the right way may not be available 
today.
Further improvements in spray technology are required, such as
•	 Spray booms with a steady adjustment to the crop surface with no lateral 
and horizontal deviations even at higher driving speeds, on rough or hilly 
surfaces and also under nonlinear field conditions.
•	 Direct injection systems (Peisl et  al., 1992) with infestation-specific 
treatment.
•	 Integration into the monitoring equipment with site-specific or plant-spe-
cific handling of microagents and newly developed physical or electrical 
treatment possibilities.
And finally, more attention should be given to mechanical weeding in newly 
designed field cropping systems (Demmel et al., 1999) together with autonomous 
vehicles in interrow, in-row, and also at single plant surroundings (Slaughter et al., 
2008).
When taking all these different aspects into account, it might be concluded that, 
contrary to precision fertilization, future environmentally-friendly, sound, precise, 
site-specific or even plant-specific, plant protection is a long way off. And also, GMO 
crop farming in monocultures with specialized monoculture agents will not be able 
to overcome foreseeable problems.
10.4.5  Application in Irrigation
While just 15% of all arable land in the world is irrigated, this land generates nearly 
half of the value of all crops sold (UNESCO, 2007a). Worldwide agriculture (and 
horticulture) accounts for over 85% of water consumption (UNESCO, 2007b). It is 
expected that irrigated areas and water consumption will increase by 20% by 2025.
Irrigation systems can be divided into gravity-based (flooding furrows or entire 
fields) and pressure systems (sprinkler systems and drip irrigation). Worldwide, about 
94% of irrigated land is under gravity irrigation. In the United States, about 50% of 
the irrigated land is under gravity irrigation; the other 50% is irrigated by pressure 
systems. Owing to the fact that agricultural irrigation accounts for the largest part of 
  


---

324
Precision Agriculture Technology for Crop Farming
water consumption worldwide, different attempts have been made to increase water 
efficiency (Demmel et al., 2014). Based on the development and adoption of precision 
farming technologies in crop farming, ideas of precision irrigation and site-specific 
irrigation have also been discussed and investigated. Unfortunately, their application 
is limited to pressure irrigation systems. Two steps or levels can be distinguished, 
improved and automated irrigation control and site-specific irrigation.
10.4.5.1  Irrigation Monitoring and Control
In many cases, irrigation is controlled manually based on the experience of the 
farmer. Often, the applied amount of water is controlled only by the time the equip-
ment (pump and sprinklers) is running. In a first attempt, the installation and use 
of a water meter significantly improves the accuracy and efficiency of irrigation. 
Furthermore, systems have been developed, investigated, and evaluated that increase 
water efficiency by using simulation models based on the Penman–Monteith equa-
tion (extended by local weather data from small electronic on-farm weather stations) 
or soil moisture sensors (Noborio, 2001), or a combination of both (Figure 10.13).
The development of fast-reacting, low-maintenance, and low-cost soil moisture 
sensors is still in process due to the fact that it is difficult to combine all three fea-
tures. Besides, wireless networks are needed to cover the whole irrigation area with 
soil moisture sensors. In larger center-pivot or linear-move irrigation systems, these 
models are combined with ECUs for the pump, the valves, and the automation drive. 
Soil
water
tension at
8, 16, 24 in
Battery
volts,
life
07/19/2012 18:01:04,1,045AC2,2.92,85%,6.1,22.7,18.7,30.6,30.6,44.7,622
Temp. on
circuit board,
ambient,
soil
Node number
DR2-06
DR2-09
DR2-05
DR2-07
DR2-03
Gateway
DR2-01
DR2-02
DR2-04
DR2-08
DR2-10
DR2-11
DR2-12
07/19/2012 18:01:06,2,0459D5,2.98,88%,12.9,34.2,26.1,30.9,34.1,30.9,557
07/19/2012 18:01:09,3,0441D2,2.84,81%,73.4,26.4,64.3,30.1,27.9,30.3,567
07/19/2012 18:01:09,4,044231,2.84,81%,55,200,172.8,29.6,27,29,8,549
07/19/2012 18:01:10,5,045837,2.79,78%,34.9,124.7,76.2,29.8,29.8,29.8,510
07/19/2012 18:01:11,6,045834,2.83,81%,69.5,64.2,49.9,27.4,26.8,23.2,504
07/19/2012 18:01:12,7,04408A,2.87,83%,64.2,111.8,69,29.3,27.4,29.3,493
07/19/2012 18:01:12,8,044239,2.79,78%,51.8,101.3,77,29.5,27.5,30.2,507
07/19/2012 18:01:13,9,0441D1,2.83,81%,60.6,54.5,21.6,28.4,26.9,28.5,574
07/19/2012 18:01:13,10,045924,2.87,83%,84.2,116.5,71.3,29.7,28.1,29.9,533
FIGURE 10.13  (See color insert.) Irrigation soil sensor network. (From Vellidis, G. 2015. 
Irrigation sensor network. Personal communication on teaching material, January 14, 2015. 
With permission.)
  


---

325
State of the Art and Future Requirements
These control units include comprehensive monitoring and visualization functions 
that give the user instant information about the system, and the applied amount of 
water on the farm PC, or a smart phone, and also send an alarm if a malfunction is 
detected. The automation of center-pivot and large linear-move irrigation systems is 
characterized by continuous and intensive development.
10.4.5.2  Site-Specific Irrigation
Owing to the fact that soil heterogeneity also influences soil water balance and 
creates the need for irrigation, the observation of high soil heterogeneity within a 
center-pivot circle with a diameter of 400–500 m has been carried out and systems 
for spatial variable irrigation have been developed and investigated (Evans et al., 
2013). This technology, called “site-specific variable rate irrigation” (SS-VRI) has 
been commercially available for center-pivots for several years, but its adoption by 
producers has been on a very low level. It is expected that higher costs for irrigation 
water, water scarcity, and the implementation of economic incentives for compli-
ance with environmental or other regulations, will potentially provide the necessary 
incentives for much greater adoption of various advanced irrigation technologies.
10.4.6  Harvesting
All actions the farmer takes during the growing season are aimed at contributing to 
high yields, attaining the required quality, and delivering the outcome with marginal 
losses at the right time and at the lowest cost. To increase efficiency and to reduce 
costs, harvesting technology is increasing in size, tends to be very specific to the 
harvested crop, and becomes highly complex. To realize this progress in the field, 
there must be either higher qualified operators or more electronics and well-designed 
control capabilities with a high degree of automation. The increase in size and per-
formance, and extended control and automation can best be implemented with self-
propelled machinery concepts.
10.4.6.1  Guidance
Large harvesters enable highest performance when driven within the genuine work-
ing width or very precisely along given rows to avoid cutting losses or overlapping. 
Operators are challenged by this the whole day and sometimes even during the night, 
with no decrease in concentration.
Especially in row crops such as corn, silage maize, or sugar beet, mechanical row 
guidance sensors became standard equipment and are used more than 80% of the 
operation time. More recently, with the increasing header width of self-propelled 
combine harvesters, edge detectors were adopted to guide these machines along the 
edge of the standing crop with accuracy better than 10 cm. Similarly to row sensors, 
these sensors are also part of today’s harvesting technology and need no calibration 
and no additional infrastructure in the field (Figure 10.14).
Today, high-accuracy GNSS-based guidance systems (RTK) are used on harvest-
ing equipment as well. These guidance controls are not influenced by laying crops 
and also allow for skipping passes with reduced turning times and less soil compac-
tion at headlands.
  


---

326
Precision Agriculture Technology for Crop Farming
More precise work recently became possible by utilizing guidance systems in 
transport vehicles in silage maize harvest operations (Europe) and with grain carts 
unloaded on-the-go. Precise parallel speed adjustments of both vehicles in this case 
avoid material loss. Together with additional optical sensors measuring the filling 
situation an adjustment of the loading device (spout) always allows perfect loading 
of the transport unit.
10.4.6.2  Operation Control
Large-capacity harvesting machinery allows maximum performance and precise 
work with low losses only when internal process units are well adjusted (Schueller 
et al., 1986) and in harmony with their neighbors. Preprogrammed adjustment tools, 
mainly in combine harvesters, enable manually activated employment of the har-
vester related to the coming crop. Site-specific control improvements can then be 
stored over a period of time and used for future operations. More recently, these 
field-specific control adjustments have also been transferred in real time to combines 
from the same manufacturer and of the same type (members of a group or swarm in 
a leader–follower concept) through wireless communication.
Besides guidance systems that give more freedom to the driver and allow more 
time for machinery observation and control, constant material throughput with less 
variation is realized by so-called cruise control systems optimizing all separation 
and cleaning processes. This advancement can be seen as an important and helpful 
supplementary feature, either following a control strategy to get maximum through-
put under time restrictions, to optimize the output quality, or to minimize losses.
10.4.6.3  All-in-All
Never before has such huge and mainly self-propelled harvesting machinery 
done as comparable a job as it has done today. A wide range of different sensors, 
Self-propelled
forage harvester
Self-propelled
sugar beet harvester
Self-propelled
combine harvester
FIGURE 10.14  Row and edge guidance sensors in self-propelled harvesting machinery.
  
