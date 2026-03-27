# Pages 1-20

*Source: Precision Agriculture Basics (Shannon), pages 1-20*

D. Kent Shannon, David E. Clay, and Newell R. Kitchen, 
editors
Published online May 9, 2019


---

Copyright © 2018 by American Society of Agronomy
	
	
           Crop Science Society of America
	
	
           Soil Science Society of America
All rights reserved. No part of this publication may be reproduced or transmitted without permission from 
the publisher.  
The views expressed in this publication represent those of the individual Editors and Authors. These 
views do not necessarily reflect endorsement by the Publisher(s). In addition, trade names are sometimes 
mentioned in this publication for the convenience of the reader. No endorsement of these products by the 
Publisher(s) is intended, nor is any criticism implied of similar products not mentioned.
American Society of Agronomy, Inc. 
Crop Science Society of America, Inc.
Soil Science Society of America, Inc.
5585 Guilford Rd. 
Madison, WI 53711-5801
agronomy.org • crops.org • soils.org
dl.sciencesocieties.org
societystore.org
ISBN: 978-0-89118-366-2 (print)
ISBN: 978-0-89118-367-9 (online)
doi:10.2134/precisionagbasics
Library of Congress Control Number: 2018932619
ACSESS publications
Cover image: The Earth Observatory, NASA
Printed in the United States of America.
Books and Multimedia Publishing Committee:
Shuyu Liu, Chair
Sally Logsdon
Xuejun Dong
Sangamesh Angadi
Limei Liu
David Fang
Girisha Ganjegunte
Srirama Krishna Reddy
David Myrold
C. Wayne Smith
Gurpal Toor
Danielle Lynch, Managing Editor


---

iii
Front matter
i
Chapter 1 - An Introduction to Precision Agriculture
D. Kent Shannon, David E. Clay, and Kenneth A. Sudduth
1
Chapter 2 - Understanding and Identify Variability
Newell R. Kitchen and S.A. Clay
13
Chapter 3 - Satellite-based Positioning Systems for Precision Agriculture
Timothy Stombaugh
25
Chapter 4 - Basics of Geographic Information System
Terry Brase
37
Chapter 5 - Yield Monitoring and Mapping
John P. Fulton, Elizabeth Hawkins, Randy Taylor, and Aaron Franzen
63
Chapter 6 - Soil Variability Measurement and Management
David W. Franzen
79
Chapter 7 - Pest Measurement and Management
Sharon A. Clay, B.W. French, and F.M. Mathew
93
Chapter 8 - Remote Sensing for Site-Specific Plant Management
Richard Ferguson and Donald Rundquist
103
Chapter 9 - Proximal Soil and Crop Sensing
Viacheslav Adamchuk, Wenjun Ji, Raphael Viscarra Rossel, Robin Gebbers, and Nicolas Trembley
119
Chapter 10 - Electronics and Control Systems
Aaron Franzen
141
Chapter 11 - Precision Variable Equipment
Ajay Sharda, Aaron Franzen, D.E. Clay, and Joe Luck
155
Chapter 12 - Precision Agriculture Data Management
John P. Fulton and Kaylee Port
169
Chapter 13  - On-Farm Replicated Strip Trials
Peter M. Kyveryga, Tristan A. Mueller, and Daren S. Mueller
189
Chapter 14 - Environmental Implications of Precision Agriculture
M. Joy M. Abit, D. Brian Arnall, and Steve B. Phillips
209
Chapter 15 - Economics of Precision Farming
Terry W. Griffin, Jordan M. Shockley, and Tyler B. Mark
221
Glossary
231
Index
259
Table of Contents


---

iv
D. Kent Shannon
University of Missouri Extension
Columbia, MO
David E. Clay
South Dakota State University
Agronomy, Horticulture, and Plant Science Dept.
Brookings, SD
Newell R. Kitchen
University of Missouri
Division of Plant Sciences
Columbia, MO
Kenneth A. Sudduth
USDA-ARS
Washington, D.C.
Sharon A. Clay
South Dakota State University
Agronomy, Horticulture, and Plant Science Dept.
Brookings, SD
Timothy Stombaugh
University of Kentucky
Biosystems and Agricultural Engineering Dept.
Lexington, KY
Terry Brase
West Hills Community College
Coalinga, CA
John Fulton
The Ohio State University
Agricultural Engineering Dept.
Columbus, OH
Elizabeth Hawkins
The Ohio State University
College of Food, Agricultural, and Environmental Sciences
Columbus, OH
Randy Taylor
Oklahoma State University
Biosystems and Agriculture Engineering Dept.
Stillwater, OK
A. Franzen
South Dakota State University
Agriculture and Biosystems Engineering Dept.
Brookings, SD
D.W. Franzen
North Dakota State University
Soil Science Dept.
Fargo, ND
B.W. French
USDA-ARS
NGIRL
Brookings, SD
F.M. Mathew
South Dakota State University
Plant Science Dept.
Brookings, SD
Richard Ferguson
University of Nebraska - Lincoln
Department of Agronomy of Horticulture
Lincoln, NE
Donald Runquist
University of Nebraska - Lincoln
School of Natural Resources
Lincoln, NE
Viacheslav Adamchuk
McGill University
Bioresource Engineering Dept.
Ste-Anne-de-Bellevue, QC
Wenjun Ji
Swedish University of Agricultural Sciences
Department of Soil and Environment
Skara, Sweden
Raphael Viscarra Rossell
Commonwealth Scientific and Industrial Research 
Organisation
Canberra, Australia
Contributors


---

v
Robin Gebbers
Leibniz-Institute for Agricultural Engineering 
and Bioeconomy
Department for Engineering for Crop Production
Potsdam, Germany
Nicholas Tremblay
Agriculture and Agri-Food Canada
Saint-Jean-sur-Richelieu, QC
Ajay Sharda
Kansas State University
Biological and Agricultural Engineering Dept.
Manhattan, KS
Joe Luck
University of Nebraska - Lincoln
Biological Systems Engineering Dept.
Kaylee Port
The Ohio State University
College of Food, Agricultural, and Environmental Sciences
Columbus, OH
Peter M. Kyveryga
Iowa Soybean Association
Analytics Department
Ankeny, IA
Tristan A. Mueller
BioConsortia, Inc.
Nevada, IA
Daren S. Mueller
Iowa State University
Plant Pathology Dept.
Ames, IA
M. Joy M. Abit
Visaya State University
Baybay City, Leyte, Philippines
D. Brian Arnall
Oklahoma State University
Dept. of Plant and Soil Sciences
Stillwater, OK
Steve B. Phillips
International Plant Nutrition Institute
Peachtree Corners, GA
Terry W. Griffin
Kansas State University
Dept. of Agricultural Economics
Manhattan, KS
Jordan M. Shockley
University of Kentucky
Department of Agricultural Economics
Lexington, KY
Tyler B. Mark
University of Kentucky
Department of Agricultural Economics
Lexington, KY


---

1
Introduction
To some, precision agriculture is about grid 
sampling, yield maps, unmanned aerial vehicles, 
sensors, and applying variable rate treatments, 
whereas to others, it is about the decision-making 
process. No matt er how you defi ne it, precision 
agriculture is changing agriculture, and providing 
opportunities to reduce the impact of agriculture 
on the environment. Today, the impacts of preci-
sion agriculture can be seen around the globe.  
For some, precision agriculture uses technologies 
borne of the information age to create site-spe-
cifi c recommendations that account for natural 
and management-induced variation, whereas for 
others it accomplishes the same goals without 
information age technologies.  However, both of 
these systems uses information in an att empt to 
optimize the goods and services produced by the 
land. It is important to point out that precision agri-
culture technologies do not replace the farmer’s 
essential role in the decision process. The core ideas 
behind precision agriculture consist of improved 
management decisions, higher yields, and reduced 
agricultural impacts. 
Precision agriculture is often defi ned by the tech-
nologies, such as GPS (Global Positioning System), 
GIS (Geographic Information Systems), autosteer, 
yield monitors, and variable-rate fertilizer. Each of 
these topics are discussed in detail in Chapters 3, 4, 
5, and 11 (Brase, 2018; Fulton et al., 2018; Sharda et 
D.K. Shannon, University of Missouri Extension, Columbia, MO; D.E. Clay, South Dakota State University, 
Agronomy, Horticulture, and Plant Science, SAG214, Brookings, SD 57007; K.A. Sudduth, USDA-ARS, 
Washington, D.C. *Corresponding author (ShannonD@missouri.edu)
doi:10.2134/precisionagbasics.2016.0084
Copyright © 2018. American Society of Agronomy, Crop Science Society of America, and Soil Science 
Society of America, 5585 Guilford Rd. Madison, WI 53711, USA. Precision Agriculture Basics. D.K. 
Shannon, D.E. Clay, and N.R. Kitchen (eds.).
An Introduction to 
Precision Agriculture
D. Kent Shannon,* David E. Clay, and Kenneth A. Sudduth
Chapter Purpose
Precision agriculture is a technology that can be used to improve proﬁ tability while reducing the impact of 
agriculture on the environment. the goal of this chapter is to summarize topics to be discussed in more detail 
in the following chapters. Precision agriculture is based on the use of information and science-based deci-
sion tools to improve productivity and proﬁ tability. many farmers using precision farming rely on on-farm 
testing to ﬁ ne tune recommendations.
Video 1.1. What is precision agriculture?
http://bit.ly/what-is-precision-ag
Published online May 9, 2019


---

2
Fig. 1.2. An aerial photo showing differences in organic 
matter.
al., 2018). As important as these technologies are, it 
takes reflection to realize that the human decision-
making process is a key ingredient for precision 
farming success (Chapter 12, 15; Fulton and Port, 
2018; Griffin et al., 2018).
Precision farming distinguishes itself from tra-
ditional agriculture by managing portions of a 
field as opposed to the whole field, and ultimately 
the use of a systems-based approach that should 
optimize economic and environmental benefits 
(Chapters 14 and 15; Abit et al., 2018; Griffin et al., 
2018).  The use of precision agriculture has the 
potential to reduce costs, increase returns, and 
reduce environmental impacts. However, achiev-
ing these goals requires a substantial investment 
in technology and knowledge, which could pro-
duce adoption barriers (Fig. 1.1).  Switching from 
conventional management to precision agriculture 
should only be conducted after careful reflection.  
The Need for Precision Farming
The concept of treating small areas of a field 
as separate management units is not new, and 
has been used by farmers since the dawn of agri-
culture.  Different strategies have been used by 
different people.  In the United States, the soil 
land capability class system was developed to 
assess the risk of soil erosion.  This classification 
approach implied that land use was dependant on 
the site characteristics. Others have used different 
techniques.  For example, North America Native 
Americans reduced pest pressures and N stress 
by interseeding beans and squash between corn 
plants, whereas  homesteaders used crop rotations 
to increase yields and provide feed for livestock 
(Clay et al., 2017b).
In the 20th century, many farms became mecha-
nized, which provided an opportunity to increase 
the size of fields and farms.  In many areas, the 
idea of managing smaller-than-field-size units 
was abandoned in order to take advantage of the 
speed of large tractors and implements. By treat-
ing large areas the same, the farmer spent less time 
in the field and covered more acres per day. The 
advantages of increased productivity were per-
ceived to far outweigh any benefits from the labor 
intensive management of smaller, subfield units. 
Today, technology has reached a level that allows 
a farmer to measure, analyze, and deal with the 
in-field variability that was previously known to 
exist but was not manageable. Microprocessors, 
Fig. 1.1. Issues affecting adoption of precision agricul-
ture management.
Video 1.2. What are the greatest benefits of 
precision agriculture?
http://bit.ly/precision-ag-benefits


---

3
sensors, and other electronic technologies are the 
tools available to help all farmers reach this goal. 
The description of these technologies and their 
implementation is the focus of this textbook.
The condition driving the adoption of precision 
farming is variability. Variability can be separated 
into spatial and temporal components. Spatial 
variability is the variation in crop, soil, and envi-
ronmental characteristics over distance and depth. 
Temporal variability is the variation in crop, soil, 
and environmental characteristics over time. Vari-
ability can be seen in yield, soil fertility, moisture 
content, soil texture, topography, plant vigor, and 
pest populations. Both spatial and temporal vari-
ability are discussed in this manual.
Some soil-related characteristics, like soil tex-
ture, are very stable, changing very little over time 
(Fig. 1.2 for example). Other characteristics, such as 
nitrate levels, soil moisture content and soil organic 
matter content can contain substantial amounts of 
spatial and temporal variability. In Fig. 1.2, light 
colored soils have low organic matter contents and 
dark colored soils have high organic matter con-
tents. Precision farming involves collecting soil 
and crop samples to gain information about this 
variability. Variability influences many decisions, 
including what, how, and when to sample. Sam-
pling methods differ in terms of the expense in 
collecting samples and in sample analysis. Sam-
pling frequency requirements can affect the way 
in which the farmer manages money, labor, and 
time. Some crop production inputs can be varied 
based on maps generated from sampling data col-
lected months, or even years prior to application. 
Limestone applied to address soil pH variability 
is one example of such an input. However, other 
inputs such as N fertilization are a function of N 
mineralization that are dependent on soil temper-
atures and moisture contents that vary rapidly. If 
a characteristic changes rapidly, it is logical to use 
equipment that senses and responds to this vari-
ability in  “real-time,”.
Whole-field management approaches ignore 
variability in soil-related characteristics and seek to 
make applications of crop production inputs in a 
uniform manner. In fact, not too long ago, farmers 
viewed application controllers that allowed them to 
maintain constant application rates across the field 
as “state of the art”. Constant-rate applications were 
often based on whole field information. For exam-
ple, a single composite soil sample is collected from 
a field, from which the whole field fertilizer rec-
ommendations are developed. However, by using 
whole-field single rate fertilizer recommendations 
there are large areas where fertilizer is under-applied 
and large areas where it is over-applied. With today’s 
technologies, farmers can do a better job of manag-
ing inputs (which can make a large differenge in the 
profitability of the crop). 
Economics is among the most important factors 
affecting the transition from whole-field to site-spe-
cific crop management. Precision farming can affect 
both input costs and crop production revenue by:
• Increasing yields with the same level of 
inputs, simply redistributed
• Targeting inputs to where they are needed
• Improving crop quality
Achieving these goals, requires that the farmer 
identify appropriate goals and strategies. Seri-
ous questions that farmers should  answer before 
adopting precision farming include:
Fig. 1.3. A multibin variable-rate fertilizer applicator 
body. Courtesy of Stahly. http://www.stahly.com/prod-
ucts/systems/L4000Gmultibin_spreader.htm
Video 1.3. How do I get started with precision agriculture?
http://bit.ly/get-started-precision-ag


---

4
• How do crop, soil, and environmental char-
acteristics vary spatially and temporally?
• Does this variation affect crop yield and/or 
crop quality?
• Can this variability be managed profitably?
• What are the short- and long-term goals?
• Do I have the resources to implement preci-
sion agriculture?
Agronomic Inputs
Fertilizers
Each year the world’s farmers apply over 185 mil-
lion tons of nitrogen (N), phosphorous (P), and 
potassium (K) fertilizers to their fields. In the 
United States, 97 percent of all acres planted to corn 
receive nitrogen fertilizer. For a typical Midwest-
ern corn grower, fertilizer accounts for about one 
third of total cash production expenses. Therefore, 
the ability to better manage input costs can have a 
significant impact on profitability. It is well known 
that nutrient deficiencies can reduce crop growth 
and lower crop quality. However, the overapplica-
tion of fertilizers can also reduce wheat yields and 
sucrose content in sugar beets (Lamb et al., 2001).
It is desirable to apply the right source of fertil-
izer in the right place at the right application rate 
and at the right time, as determined through agro-
nomic analysis. This is known as the 4Rs approach 
to nutrient management. To date, the majority of 
variable-rate application adoption has taken place 
in the area of fertilizer application. Applicators 
on the market today can apply a variety of differ-
ent combinations of fertilizer products across the 
field. Combinations can be changed “on-the-go” as 
the applicator travels across the field (Fig. 1.3). The 
machine operator simply maintains a travel speed 
and drives an appropriate pattern through the field. 
The applicator prompts the operator to change speed 
if necessary and can have a guidance system which 
prompts the driver to the right or to the left. Some 
guidance systems, even control vehicle steering. 
With guidance systems, it is possible to maintain 
accurate swaths as the unit moves through the field 
at speeds of 15 miles per hour or more.
Pesticides
Each year in the United States, farmers spend 
over $12 billion on the purchase and application 
of agricultural chemicals, herbicides, insecticides, 
and fungicides. Ninety-eight percent of all acres 
planted to corn and soybeans receive herbicide 
applications. Improper application of pesticides 
can have negative effects during the crop growing 
season and well beyond. If application rates are too 
low, pest control is poor. If application rates are too 
high, pesticides can be toxic to the crop, can carry 
over to future growing seasons, and can end up in 
ground or surface water. Variable-rate application 
of pesticides is relatively new, and may save sig-
nificant sums of money and reduce the potential 
for crop and environmental damage. There have 
been reports of variable-rate technologies reduc-
ing application rates by 50 percent and more. One 
can easily imagine if a pesticide is sprayed only on 
weed targets in a field instead of being broadcast 
on all plants and between rows of plants, a signifi-
cant amount of pesticide can be saved.
Seeds
The great increases in crop production in the United 
States during the 20th century can be attributed, at 
least in part, to the development and widespread use 
of high-yielding cultivars. In the 1900s, one United 
States farm worker produced enough food and fiber 
for eight people. Along with the use of chemical fer-
tilizers, pesticides, and improved field machinery, 
ever-improving crop varieties now enable a single 
American farmer to provide food and fiber for well 
over 140 people. Genetic improvements have been 
linked to improved water use efficiency, development 
of transgenic crops, and the creation plant cultivars 
that allows fertilizer rates to be increased (Clay et al., 
2014; Lee et al., 2014). The technology now exists to 
accurately place seeds and to vary the cultivar and 
seeding rates to match the pests and yield potential. 
Precision Farming Tools
In order to gather and use information effectively, 
it is important for anyone considering precision 
farming to be familiar with the technological tools 
available. These tools include hardware, software 
and recommended practices. The summaries of 
these topics are provided below.
Global Navigation Satellite Systems 
(GNSS)/Global Positioning System (GPS)
Today, Global Navigation Satellite Systems satel-
lites broadcast signals allowing GNSS receivers 
to calculate their position on the earth. Prior to 


---

5
2010, positioning information relied only on the 
United States GPS satellites (Chapter 3; Stom-
baugh, 2018). Today, GNSS includes GPS and the 
Russian GLONASS satellites. The GNSS infor-
mation is provided in real time, meaning that 
continuous position information is provided while 
in motion. Having precise location information at 
any time, allows soil and crop measurements to be 
mapped. GNSS receivers, either carried to the field 
or mounted on implements, allow users to return 
to specific locations to sample or treat those areas. 
Global Navigation Satellite System satellites provide 
information that allows for the precise application 
of pesticides, lime and fertilizers to problem areas. 
Accuracy is an important consideration when 
purchasing and utilizing GNSS. The Global 
Navigation Satellite System by itself provides a hor-
izontal (XY) accuracy of about 30 feet. However, 
this accuracy level is generally not acceptable for 
many precision agriculture applications.  Accuracy 
can be improved with differential correction. In the 
United States, WAAS (Wide-Area Augmentation 
System) provides free differential correction infor-
mation that improves accuracy to approximately 3 
ft. Similar systems are available in other areas of the 
world. Higher levels of accuracy can be achieved by 
using real-time kinematic (RTK) correction. High 
accuracy is critical for auto-guidance systems and 
topographic surveying. When purchasing a GNSS 
receiver or guidance system, the type of differential 
correction and availability relative to the intended 
area of use should be considered.
Yield Monitoring and Mapping
Grain yield monitors continuously measure and 
record the flow of grain in the clean-grain elevator 
of a combine (Fig. 1.4, Chapter 5; Fulton et al., 2018). 
When linked with a GPS receiver, yield monitors 
provide the data necessary for producing yield 
maps. Yield measurements are essential for mak-
ing sound management decisions. However, soil, 
landscape and other environmental factors also 
need to be considered when interpreting these 
maps. Examining yield maps from several years 
and including data from extreme weather years 
helps to determine if the observed yield level is due 
Fig. 1.4. GPS-equipped yield mapping combine. Courtesy of Kurt Lawton, Content Director, Corn and Soybean 
Digest. http://www.cornandsoybeandigest.com/node/12922/gallery?slide=19
Video 1.4. International precision agriculture: from oxen 
to precision leveling.
http://bit.ly/international-precision-ag


---

6
to management or climate.  When used properly, 
yield information provides important feedback 
in determining the effects of fertilizer, lime, seed, 
pesticides and cultural practices including drain-
age, irrigation, and tillage.
Soil Sampling and Variable-Rate 
Fertilizer Application
In the U.S. Midwest, the recommended soil sam-
pling procedure is to randomly collect 15 to 20 soil  
samples from portions of fields that are no more 
than 20 acres in size  (Chapter 6; Franzen, 2018). 
The resulting composite soil sample is subse-
quently sent to a laboratory to be tested (Clay et al. 
(2017a). Crop advisors make fertilizer application 
recommendations from the soil test information 
for the 10- to 20-acre area (Chang et al., 2017). Grid 
soil sampling uses the same principles of soil sam-
pling, but may increase the number of samples 
collected from 1 to 10 (Chapter 6; Franzen, 2018). 
Based on the soil test results, an application map 
is created   (Fig. 1.5), which subsequently is loaded 
into a computer mounted in a variable-rate fertil-
izer spreader (Ferguson et al., 2017). 
Remote Sensing
Remote sensing is collection of data from a dis-
tance. Data sensors can be hand-held or  mounted 
on a satellite or manned or unmanned aircraft  
(Ferguson et al., 2017). Plant stress related to mois-
ture, nutrients, and compaction, crop diseases, 
and other plant health concerns are often easily 
detected in remotely sensed images. Images pro-
vide in-season information that can be used to 
improve crop profitability. This topic is discussed 
in Chapters 8 and 9 (Ferguson and Rundquist, 
2018; Adamchuk et al., 2018). It is important to 
remember that remote sensing should be vali-
dated with crop scouting reports.
Geographic Information Systems
Geographic information systems (GIS) are com-
puter hardware and software systems, that use 
feature attributes and location data to produce 
maps (Brase, 2018). An important function of an 
agricultural GIS is to store layers of information, 
such as yields, soil survey maps, remotely sensed 
data, crop scouting reports and soil nutrient levels 
(Fulton and Port, 2018). Georeferenced data can be 
displayed in the GIS, adding a visual perspective 
for interpretation. In addition to data storage and 
display, the GIS can be used to evaluate present 
and alternative management practices by combin-
ing and manipulating data layers to produce an 
analysis of management scenarios.
Fig. 1.5. A variable-rate fertilizer prescription map based on grid soil sampling values...


---

7
Data Management
The adoption of precision agriculture requires 
the joint development of management skills and 
pertinent information databases (Fulton and Port, 
2018). Effectively using data requires that the 
appropriate information was collected and that 
the manager  has clear business objectives. . Effec-
tive data management requires an entrepreneurial 
attitude toward education, experimentation, and 
data interpretation.
Identifying a Precision Agriculture 
Service Provider
Farmers should consider the availability of custom 
services when making decisions about adopting 
precision agriculture technologies. Agricultural 
service providers  offer a variety of precision agri-
culture services. By distributing capital costs for 
specialized equipment,  farmers can increase the 
efficiency of precision agriculture activities.
Common services provided by service provid-
ers include intensive soil sampling, mapping, and 
variable rate applications of fertilizer and lime. 
Equipment required for these operations includes 
a vehicle equipped with a GPS receiver and a field 
computer for soil sampling, a computer with an 
agricultural GIS and a variable-rate applicator for 
fertilizers and lime. Purchasing this equipment 
and learning the necessary skills is a significant 
up-front cost that can be prohibitive for many 
farmers.
Agricultural service providers must identify a 
group of committed customers to justify purchas-
ing the equipment and allocating human resources 
to offer these services. Once a service provider is 
established, precision agriculture activities tend to 
center around the service providers. For this reason, 
adopters of precision farming practices often are 
found in clusters surrounding the service provider.
Additional Precision Farming Tools
Precision farming technologies can be used in all 
aspects of the crop production cycle. Technology 
is available to improve soil property sampling, 
tillage, planting, fertilizing, spraying, crop scout-
ing, harvesting, and even basic machine functions 
Fig. 1.6. Illustration of automatic section control tech-
nology. Courtesy of Raven Industries, Inc. http://
ravenprecision.com/assets/users/photo-gallery/15_
accuboom-illustration.png
Fig. 1.7. Grain yields for five years (left, top to bottom: 1, 2, 3, 4, 5). Higher yielding areas are indicated by the color blue 
and lower yield areas are indicated by the color red. Courtesy of USDA-ARS Cropping Systems and Water Quality Research, 
Columbia, MO.
Video 1.5. What are the barriers to precision agricul-
ture adoption?  http://bit.ly/barriers-precision-ag


---

8
Fig. 1.8. Standardized yield map for five years of yields on a scale from 0 to 100. Courtesy of USDA-ARS Cropping 
Systems and Water Quality Research, Columbia, MO.
Fig. 1.9. Soil test phosphorous, potassium, and pH for a central Missouri farm. Courtesy of USDA-ARS Cropping Sys-
tems and Water Quality Research, Columbia, MO.
such as guidance. In addition, to improving the 
effectiveness of crop production operations, it is 
now possible to use precision farming technolo-
gies to accurately document field operations. 
Equipment Guidance and Control
Global Positioning System–based guidance sys-
tems are used in many agricultural operations. 
These systems are particularly useful in apply-
ing pesticides, lime, and fertilizers and in tracking 
wide planters and/or drills or large grain-harvest-
ing platforms. These guidance tools can replace 
foam for sprayers and planter and/or drill-disk 
markers for making parallel swaths across a field. 
GPS-based guidance helps reduce skips and over-
laps. In addition, this technology has the potential 
to safeguard water quality and implement con-
trolled traffic.  Applying variable rate treatments 
is also based on automatic section control tech-
nology (Fig. 1.6), that turns application equipment 
OFF in areas not requiring treatment and ON in 
areas that require treatment.  
Documenting Field Operations
GPS receivers provide accurate position and time 
information on a continuous basis during crop 
production operations. This information can be 
collected and combined with planter and applica-
tor sensor data to produce site- and time-specific 
record of input applications. This data can then be 
used to create an as-applied map for any and all 
crop production inputs. The same type of record 


---

9
can record field operations such as tillage. Such 
records can assist farmers in documenting com-
pliance with environmental regulations and the 
location of crop chemical and/or manure applica-
tions. The information can also be used in human 
and equipment resource assessment. 
Wireless devices now permit field operation 
information to be viewed beyond the field bound-
ary. Machines equipped with GPS and cellular 
communication hardware can communicate their 
status to owners or managers who might be miles 
away. Such information can be used to monitor 
machine condition and diagnose any mechani-
cal problems so that repairs can be made quickly. 
Wireless technologies also allow for transfer of a 
variety of data back to the office or service provider.
Precision Farming Management Examples
Every farm presents a unique management puzzle 
that may require on-farm research to help cre-
ate a profitable precision management program. 
Because, only some of the tools described above 
will be useful for a given problem, we recommend 
that an incremental approach be considered. For 
Fig. 1.10. Aerial photograph, soil pH, and 5-year average grain yields for central Missouri farm. Courtesy of USDA-
ARS Cropping Systems and Water Quality Research, Columbia, MO.
Fig. 1.11. Depth of topsoil in inches and five-year normalized yield for a central Missouri Farm (Courtesy of USDA-
ARS Cropping Systems and Water Quality Research, Columbia, MO).


---

10
example, if the goal is to implement precision her-
bicide applications, grid sampling the field for soil 
nutrient levels may not be needed.  
The following example, highlights information 
that can be collected if the purpose is to identify the 
yield limiting factor.  This field is located in central 
Missouri.  Yield monitor data was collected from 
this field for 5 years (Fig. 1.7).  In Years 1, 3, and 5 
corn was grown and in Years 2 and 4 soybeans were 
grown.  For all field, the yields were standardized 
so that they ranged from 0 to 100% (Fig 1.8).  Sample 
calculations for this process are available in Clay et 
al. (2017c).  
When inspecting these maps, notice the rela-
tive yield patterns for the five years changed from 
year to year.  However the standardized yield map 
reveals two areas of high yield. One area was in 
the north-central part of the field, and the other 
extended from the western to eastern boundary in 
the southern one-third of the field. 
In many fields, soil nutrients and yields may 
follow different patterns.  In this field, there are rel-
atively low  soil test values in the northern portion 
of the field (Fig. 1.9). In addition, soil pH values were 
higher (near neutral) in south central and along 
the southern edge of the field.  The well-defined 
boundary of the high pH area and the observa-
tion that they appear to follow the direction of field 
management suggests that this is a consequence of 
management rather than natural soil variability.
Strong evidence for management causing the pH 
patterns is shown in Fig. 1.10 where a photograph 
taken in 1962 showed that the field, now managed 
as a single unit, was previously broken into smaller 
fields. Two farmsteads were located in the south-
western corner and south-central edge of the field, 
and the southern part of the field was a pasture. The 
rest of the area was divided into three fields that 
were managed separately. The previous landowner 
confirmed that lime was applied to the three fields 
separately. A reasonable explanation for the high 
pH area is that more lime was applied on the field 
adjacent to the farmstead and/or pasture area than 
was applied to the fields farther north. The higher 
pH along the far southern edge was likely caused 
by limestone dust blown from the gravel road that 
appears in the 1962 aerial photograph. An obvious 
corrective measure is to lime the other parts of the 
field to raise the pH of those areas.
However, correlation between yield and a soil 
parameter is not certain proof of causation, so pH 
may not be the cause of higher yields. Certainly, 
additional factors besides soil pH affected yield. 
The soil pH map does not spatially correspond to 
the area of high yield extending from the north-
western corner of the map to the north-central 
portion. Unlike the pH-affected area, this feature 
does appear to be a natural soil-related feature. It 
corresponds with the drainage channel that is vis-
ible in the aerial photograph. 
In most situations, understanding yield vari-
ability requires some local knowledge about the 
soils.  In the example highlighted in Figs. 1.8, 1.9, 
and 1.10, the soils are generally classified as clay-
pan soils, which have an abrupt increase in clay 
between the surface soil and the claypan. This 
claypan layer restricts water movement and root 
growth. In years when water limits plant growth 
there is a close relationship between the depth of 
the topsoil overlaying the claypan and yield.  In 
Fig. 1.11, a map of topsoil depth is shown alongside 
the five-year standardized yield map. The topsoil 
depth information was collected with a soil elec-
trical conductivity (EC) sensing instrument. The 
sensing unit actually measures the ability of the 
soil to conduct electricity, where clays conduct 
electricity better than soils comprised of less clay. 
Electrical conductivity sensors are also sensitive 
to changes on soil water content and salt concen-
trations.  For this claypan soil, EC was used to 
identify areas with shallow topsoil.  
Figure 1.11 shows the area of deepest topsoil 
is along the drainage channel and this area also 
includes some of the higher-yielding portions 
of the field. When all of the maps are combined, 
it become apparent that the topsoil depth was a 
major factor limiting yield.  Once the critical fac-
tors limiting yield are understood, management 
practices designed to optimize the resources used 
to produce the crop can be designed.  For an exam-
ple in Missouri, nitrogen is applied in accordance 
to predicted plant needs by estimating the yield 
goal for a field. Because yield goal (potential pro-
ductivity) is closely related to topsoil depth, a map 
of topsoil depth can be used to manage variable-
rate application of nitrogen.
Summary
Precision agriculture provides the opportunity to 
more effectively use fertilizers, pesticides, tillage, 
and irrigation water, which can lead to greater crop 
yield and (or) quality and reduced impacts on the 


---

11
environment. However, achieving these goals is the 
product of hard work and often requires the use of on-
farm research (Chapter 13, Kyveryga et al., 2018) and 
analysis to create appropriate solutions (Chapter 13, 
Kyveryga et al., 2018).  When using precision farming, 
it is important to determine the positive and negative 
aspects of what you want to accomplish. It is easier 
to be successful when the goals are well defined.  For 
example, I want to reduce the over-application of her-
bicides to headlands.  
Precision agriculture can address both economic 
and environmental issues that surrounds produc-
tion agriculture today. It is clear, that many farmers 
are at a point where they could benefit from pre-
cision management. Methodologies continue to 
be developed regarding the cost-effectiveness and 
the most effective ways to use today’s technologi-
cal tools, but the concept of “doing the right thing 
in the right place at the right time” has a strong 
intuitive appeal. Ultimately, the success of preci-
sion agriculture depends largely on how well and 
how quickly the knowledge needed to guide the 
new technologies can be realized.
The remaining chapters of this book provide an 
introduction and discussion of the major technol-
ogies and techniques used in precision farming. 
Additional information on precision agriculture is 
available in this and an associated text book (Clay et 
al., 2017b), as well as Davis et al. (1998), Ess and Mor-
gan (2003), Grisso et al. (2009), Rains and Thomas 
(2009), and Stombaugh et al. (2001).
Questions
1. In this chapter, it was discussed that preci-
sion agriculture has the potential to affect 
crop production input costs and revenues. 
What are two site-specific management 
strategies that can be implemented with 
the goal of increasing profit?
2. What are the three questions a farmer must 
answer before adopting precision farming?
3. What are six primary tools of 
precision farming? 
4. Define spatial variability.
5. Define temporal variability.
6.  Develop a strategy to determine the yield 
limiting factor.
Acknowledgements
Support for this document was provided by Univer-
sity of Missouri, Precision Farming Systems community 
in the American Society of Agronomy, International 
Society of Precision Agriculture, and the USDA-AFRI 
Higher Education Grant (2014-04572).
References and Additional Information
Abit, M.J.M., D.B. Arnall, and S.B. Phillips. 2018. En-
vironmental applications of precision agriculture. 
In:  D.K. Shannon, D.E. Clay, and N.R. Kitchen, 
editors, Precision agriculture basics. ASA, CSSA, 
SSSA, Madison, WI.
Adamchuk, V., W. Ji, R. Viscarra Rossel, R. Gebbers, 
and N. Trembley. 2018. Chapter 9: Soil and crop 
sensing.  In: K. Shannon, D.E. Clay, and N.R. 
Kitchen, editors, Precision agriculture basics. ASA, 
CSSA, SSSA, Madison, WI. 
Brase, T. 2018. Chapter 4: Geographic information 
systems (GIS). In: K. Shannon, D.E. Clay, and 
N.R. Kitchen, editors. Precision agriculture basics. 
ASA, CSSA, SSSA, Madison, WI.
Chang, J., D.E. Clay, B. Arnall, and G. Reicks. 2017. 
Chapter 10: Essential plant nutrients, fertilizer 
sources, and application rate calculations. In: D.E. 
Clay, S.A. Clay, and S.A. Bruggeman, editors, 
Practical mathematics for precision farming. ASA, 
CSSA, SSSA, Madison, WI. 
Clay, D.E., C. Robinson, and T.M. DeSutter. 2017a. 
Chapter 6: Understanding soil testing for preci-
sion farming. In: D.E. Clay, S.A. Clay, and S.A. 
Bruggeman, editors, Practical mathematics for 
precision farming. American Society of Agrono-
my, Madison, WI. 
Clay, D.E., S.A. Clay, K.D. Reitsma, B.H. Dunn, A.J. 
Video 1.6. How can precision agriculture methods be 
adapted globally? http://bit.ly/precision-ag-global


---

12
Smart, C.G. Carlson, D. Horvath, and J.L. Stone. 
2014. Does the conversion of grasslands to row 
crop production in semi-arid areas threaten 
global food security? Glob. Food Secur. 3:22–30. 
doi:10.1016/j.gfs.2013.12.002
Clay, D.E., S.A. Clay, T.M. DeSutter,  and C. Reese. 
2017b. From plows, horses, and harnesses to pre-
cision technologies in the north American Great 
Plains. Oxford research encyclopedia of environ-
mental science, Oxford, England. doi:10.1093/
acrefore/9780199389414.013.196
Clay, D.E., N.R. Kitchen, E. Byamukama, and S.A. Brug-
geman. 2017c.  Chapter 7: Calculations supporting 
management zones.  In: D.E. Clay, S.A. Clay, and 
S.A. Bruggeman, editors, Practical mathematics for 
precision farming.  ASA, CSSA, SSSA, Madison WI.
Davis, G., W. Casady, and R. Massey. 1998. Precision 
agriculture: An introduction. WQ-450. Coopera-
tive Extension, University of Missouri and Lin-
coln University, St. Louis, MO. http://extension.
missouri.edu/p/wq450 (verified 3 Oct. 2017). 
Ess, D., and M. Morgan. 2003. Chapter 1–An Intro-
duction to Precision Farming. In: The precision 
farming guide for agriculturalists. Agricultural 
Primer Series, John Deere Publishing, One John 
Deere Place, Moline, IL. 
Ferguson, R., and D. Rundquist. 2018. Remote sensing 
for site-specific crop management. In: D.K. Shan-
non, D.E. Clay, and N.R. Kitchen, editors, Precision 
agriculture basics. ASA, CSSA, SSSA, Madison, WI.
Ferguson, R., J.D. Luck, and R. Stevens. 2017. Chapter 
9: Developing prescriptive soil nutrient maps. 
In: D.E. Clay, S.A. Clay, and S.A. Bruggeman, 
Practical mathematics for precision farming. ASA, 
CSSA, SSSA, M   adison, WI. 
Franzen, D. 2018. Chapter 6: Soil variability measure-
ment and management. In: D.K. Shannon,  D.E. 
Clay and N.R. Kitchen, editors, Precision agricul-
ture basics. ASA, CSSA, SSSA, Madison, WI. 
Fulton, J., and K. Port. 2018. Chapter 12: Precision 
agriculture data management. In: D.K. Shannon, 
D.E. Clay and N.R. Kitchen, editors,. Precision ag-
riculture basics. ASA, CSSA, SSSA, Madison, WI. 
Fulton, J., E. Hawkins, R. Taylor, and A. Frazen. 2018. 
Yield monitoring and mapping. In: D.K. Shannon, 
D.E. Clay, and N.R. Kitchen, editors, Precision ag-
riculture basics. ASA, CSSA, SSSA, Madison, WI.
Griffin, T.W., J.M. Shockley, and T.B. Mark. 2018. Eco-
nomics of precision farming. In: D.K. Shannon, 
D.E. Clay, and N.R. Kitchen, editors, Precision ag-
riculture basics. ASA, CSSA, SSSA, Madison, WI.
Grisso, R., M. Alley, P. McClellan, D. Brann, and S. 
Donohue. 2009. Precision farming: A comprehensive 
approach. Virginia Cooperative Extension, Virginia 
Tech, and Virginia State University, 442-500. http://
pubs.ext.vt.edu/442/442-500/442-500.html
Kyveryga, P.M., T.A. Mueller, and D.S. Mueller. 2018. 
On-farm replicated strip trials. In: D.K. Shannon, 
D.E. Clay, and N.R. Kitchen, editors, Precision ag-
riculture basics. ASA, CSSA, SSSA, Madison, WI.
Lamb, J.A., A.L. Sims, L.J. Smith, and G.W. Rehm. 
2001. Fertilizing sugar beets in Minnesota and 
North Dakota. FO -07715-C. University of Minne-
sota Extension, , St Paul, MN. 
Lee, S., D.E. Clay, and S.A. Clay. 2014. Impact of herbi-
cide tolerant crops on soil health and sustainable 
agriculture crop production. In: D.D. Songstad, J.L. 
Hatfield, and D.T. Tomes, editors, Convergence of 
food security, energy security, and sustainable ag-
riculture. Springer, Berlin, Heidelberg, Germany. 
p. 211–236. doi:10.1007/978-3-642-55262-5_10
Rains, G.C., and D.L. Thomas. 2009. Precision farm-
ing: An introduction. Bulletin 1186.  Cooperative 
Extension Service, University of Georgia, Athens, 
GA. http://athenaeum.libs.uga.edu/bitstream/han-
dle/10724/12223/B1186.pdf (verified 3 Oct. 2017). 
Sharda, A., A. Franzen, D.E. Clay, and J. Luck. 2018. 
Precision variable equipment. In: D.K. Shannon, 
D.E. Clay, and N.R. Kitchen, editors, Precision ag-
riculture basics, ASA, CSSA, SSSA, Madison, WI.
Stombaugh, T. 2017. Chapter 3: Positioning systems-
GPS/GNSS. In: K. Shannon, D.E. Clay, and N.R. 
Kitchen, editors, Precision agriculture basics. 
ASA, CSSA, SSSA, Madison, WI. 
Stombaugh, T.S., T.G. Mueller, S.A. Shearer, C.R. Dil-
lon, and G.T. Henson. 2001. Guideline for adopt-
ing precision agricultural practices. PA-2. Coop-
erative Extension Service, University of Kentucky, 
Lexington, KY. http://www2.ca.uky.edu/agcomm/
pubs/pa/pa2/pa2.pdf (verified 3 Oct. 2017). 


---

2
Spatial Variability
Spatial variability refers to quantitative or quali-
tative diff erences found when comparing two or 
more locations. Spatial variation can be observed 
when looking across a landscape and detecting 
changes in surface features. The most dramatic 
spatial variation can be seen when scanning areas 
that include fl at plains, to foothills, to mountain-
tops. Spatial variability can result from many 
causes, including management or natural factors. 
For example, management-induced variability 
can result from splitt ing a fi eld for diff erent uses 
or from applying manure unevenly. Natural vari-
ations result because of dynamics in the fi ve soil 
forming factors: parent material, topography, time, 
biological activity, and vegetation.
Spatial variation in single or multiple feature 
can be represented on a map. For example, a top-
ographical map shows the spatial variation of 
elevation, which is a quantitative feature. A fi eld 
map showing diff erent hybrids planted in diff erent 
areas within a fi eld is an example of a qualitative 
feature. Sometimes variation exists but it is not 
so obvious. For example, even in the fl att est of 
landscapes, such as the Red River Valley fi elds of 
North Dakota, small variations (an inch or less) in 
topography can result in diff erences in soil parent 
material, drainage patt erns, nitrogen denitrifi cation 
N.R. Kitchen, USDA-ARS, 243 Agricultural Engineering Building, University of Missouri, Columbia, MO; S.A. 
Clay, Department of Agronomy, Horticulture, and Plant Science, South Dakota State University, Brookings, SD. 
* Corresponding author (sharon.clay@sdstate.edu).
doi:10.2134/precisionagbasics.2016.0033
Copyright © 2018. American Society of Agronomy, Crop Science Society of America, and Soil Science Society of 
America, 5585 Guilford Rd. Madison, WI 53711, USA. Precision Agriculture Basics. D.K. Shannon, D.E. Clay, and 
N.R. Kitchen (eds.).
Understanding and 
Identifying Variability
Newell R. Kitchen and Sharon A. Clay*
Chapter Purpose
In precision farming, variability is the measure of dissimilarity or difference in soil, crops, man-
agement, pests, varieties, yields, elevation, soil water and soil nutrients in space and time across 
a ﬁ eld. The ﬁ rst step in managing variability is understanding the root causes and extent. If little 
variability exists, the use of variable rate technology will have a minimal ability to improve 
yields. If variability is high, then the opposite is true. Therefore, key goals in precision farming 
is the ability to identify spatial and temporal variability and then tailor the appropriate manage-
ment to that variability. The purpose of this chapter is to help describe sources of variability 
typically found in crop production systems. It includes descriptions and examples of both spatial 
and temporal variability, and contrasts biotic versus abiotic factors. Included are explanations 
of how weather and soil interact to create variability. Variability in crop production ﬁ elds also is 
inﬂ uenced by management, such as through increased erosion, compaction, rotations, and uneven 
application of fertilizer, lime, manure and irrigation. By managing for variability with precision 
farming, farmers can increase proﬁ tability and improve environmental services.
Published online May 9, 2019


---

14
rates, salt accumulation, and other properties that 
greatly influence agronomic production decisions 
(Franzen, 2007). Recognizing the differences in 
properties that occur over the landscape may aid 
in the precision management of subfield areas.
Measuring and mapping spatial variabil-
ity 
increased 
exponentially 
when 
position 
coordinates quickly and inexpensively could 
be determined using Global Positioning System 
(GPS) technologies (Chapter 3, Stombaugh, 2017). 
The breakthrough technology provided was the 
means to implement knowledge that has been 
known for nearly a century (Linsley and Bauer, 
1929). When crop, pest, or soil parameters are 
measured and recorded in association with GPS 
coordinates, it is referred to as being georeferenced 
data because it has spatial context. These types 
of data are then typically processed by software 
designed to analyze spatial relationships, often 
called geospatial analysis or spatial analysis, from 
which maps can be rendered (Chapter 4, Brase, 
2017). Software programs used to analyze, man-
age, and create maps are referred to as Geographic 
Information Systems (GIS).
Temporal Variability
Temporal variability is the change that occurs over 
time. The change may have a short timeframe (e.g., 
nitrification of applied fertilizer, ammonia volatiliza-
tion, C sequestration, or gully formation after a single 
large rainfall event) or a very long timeframe [e.g., gla-
cial melt or a change in soil texture (e.g., from sand 
to clay)]. Temporal variability in agricultural systems 
applies to many different biophysical objects and pro-
cesses, including plants, animals, insects, microbes, 
soil, weather, agrichemicals, and water. Without an 
understanding of these processes, it is not possible to 
anticipate future events. For example, plant nutrient 
availability can have high temporal variability, such 
as with lower soil P and K soil test values when sam-
pled in the fall than when sampled in the spring.
The period of time and scale of interest that 
needs to be examined depends on the specific 
biophysical property being tracked and how that 
measurement will help inform future manage-
ment decisions. For example, calculating growing 
degree day information (GDD) within a single 
season can be used to monitor day-to-day plant 
growth or pest emergence, be used to make com-
parisons across years, or provide estimates on 
weed or insect emergence, or disease outbreaks. 
Hourly measurements of humidity and tempera-
ture, however, may be needed to examine disease 
development. Tracking measurements such as 
rainfall, snowpack, and hail damage can be used 
to define the impact of weather on a single crop; 
but when examined over many years, these mea-
surements help define climate variability trends.
Addressing Temporal and 
Spatial Variability
Concurrent variations in space and time define 
some of the greatest challenges, and therefore 
opportunities, for agriculture. Thus, being able to 
identify spatial and temporal variability is funda-
mental for improving food production. Precision 
farming is often defined as tailoring management 
to match spatial and temporal variability of fields.
If weather were the same each year and crop 
fields were uniform (i.e., the opposite of variable), 
one would expect uniform yields across all the till-
able acres, whether it be high, low, or somewhere 
in-between. If crop yields were uniform within fields 
and across years, there may be no need to vary man-
agement. Uniformity in soil and weather is what you 
have when growing plants in a greenhouse using a 
well-mixed potting soil. However, people with no 
or little agricultural background observe that plants 
grow differently across a field and over time. It is het-
erogeneous not homogeneous; variability is reality. 
As such, variability is the starting point for precision 
agriculture and its management.
Success of precision farming practices is most 
often evaluated by comparing variable-rate tech-
nologies against uniform farming practices. For 
Video 
2.1. 
What 
is 
the 
difference 
between 
spatial 
and 
temporal 
variability?   
http://bit.ly/spatial-temporal-variability


---

15
example, variable seeding rates can be compared 
with fixed seeding rates or variable N rates can be 
compared with fixed N. As precision agriculture 
becomes more widely adopted, the new standard 
to judge the performance of newer precision agri-
culture strategies will be against the older, less 
precise methods. In other words, today’s preci-
sion farming likely will be the standard for which 
tomorrow’s precision farming will be compared. 
As information, new technologies, and better pre-
cision applications become developed, variability 
is exploited for improved agricultural outcomes.
Complexity of Variability
Some may wonder why precision farming seems 
complex. The need to work with a complex system 
is captured in the description given in Chapter 1, 
(Shannon et al., 2017) where crop yield was illus-
trated as a function of Genetics, Environment, 
and Management (G × E × M). The interactions 
among these components are where complex-
ity begins. Added complexity arises when spatial 
and temporal variations are included within the 
Environment component of this expression, or 
when the seeding rate or cultivar is varied across 
the field. As such, one might express spatial (S) 
and temporal (T) effects as subcomponents to “E” 
so that the expression now becomes G × EST × M. 
Narratively, this expression may be stated as fol-
lows: “Plant growth and yield is the result of crop 
type and hybrid and/or variety planted (G), influ-
enced by unique environments defined by time 
and location combinations (e.g., soil texture, soil 
organic matter, landscape slope, landscape curva-
ture, rainfall amount and intensity, temperature, 
radiation) (EST), but modified by crop manage-
ment practices (e.g., tillage, fertilization, planting 
date, weed control, cover crops) (M).” The number 
of unique plant growth outcomes when combina-
tions of spatial and temporal factors are included 
becomes astronomical. This is why the ability to 
predict yield and what the optimal management 
decisions are for crop production at any given time 
and place is so complex. Precision farming explores 
and addresses the yield-impacting interactions of 
the G × EST × M function. When precision farming 
is implemented, you might think of the expression 
being modified so that Genetic and Management 
choices vary in response to the spatial and tempo-
ral variation in Environment. When such is done, 
the expression becomes GST × EST × MST.
Abiotic and Biotic Stresses Induce 
Variability
Abiotic stress is the negative impact of nonliving 
factors on an organism. Abiotic factors include envi-
ronmental weather conditions such as temperature 
(e.g., freezing or extreme heat), wind, and water (e.g., 
flooding, hail, snow, and drought). Other abiotic 
factors include some soil properties or conditions 
that can result in stress to organisms and limit crop 
growth. Examples include high or low pH, excess 
salt, poor fertility, low organic matter, soil texture 
modifying the plant-available water capacity, and 
soil compaction. The occurrence of some abiotic 
stresses may be relatively constant. For example, 
deserts may be hot and dry for years, with rainfall 
occurring infrequently. Other abiotic stresses may 
be infrequent, such as very heavy rainfall events 
(e.g., 100-yr rainfalls) or extended months or years 
with very little rainfall (e.g., the Dust Bowl in the 
1930s in the U.S. Great Plains). Some abiotic stress 
conditions may be regular, predictable, and man-
ageable. Potential water stress in summit positions 
of a field can be managed with a lower plant popu-
lation. Soils with low native soil N can be amended 
with N fertilizer or manure. Varying soil acidity 
within fields can be variably limed.
Biotic stress to crops is caused by living organisms, 
and they are often referred to as pests. Agricultural pests 
are unwanted organisms that reduce crop yields, crop 
quality, or are detrimental to the agricultural enterprise. 
Biotic stresses include pathogens (viruses, fungi, and 
bacteria), plants (weeds), insects, nematodes, and verte-
brate animals (ground squirrels, mice, birds, deer, etc.). 
Because biotic stresses are living organisms, they, along 
with the crop plant are impacted by abiotic stress. The 
biotic stress vectors are affected by abiotic stresses due to 
weather variability.
Video 2.2. What is G × E × M?
http://bit.ly/GxExM
