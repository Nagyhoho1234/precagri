# Pages 121-140

*Source: PA Technology for Crop Farming, pages 121-140*

107
Control of Precision Agriculture Production
area can be varied to change the density of the sampled grid, which in turn changes 
the resolution of the georeferenced field map.
As most soil characteristics within a field are relatively stable over a reasonable 
time, soil property measurement could often be performed via georeferenced grid 
soil sampling and laboratory testing, or georeferenced real-time measurement using 
on-the-go sensors during field operations. Grid soil sampling and testing is often 
done by collecting a few soil samples using either a soil probe or simple hand tools 
within a predefined uniform grid overlaid on the field being sampled. The samples 
are normally sent to soil laboratories for analysis. This method requires time to com-
plete the process, and is commonly used to support making more profitable use of 
fertilizers and lime (Franzen and Peck, 1995). Georeferenced real-time measurement 
can use some electrical and optical sensors to measure soil properties, such as soil 
conductivity, texture, organic matter, moisture content, and nutrient and pH levels, 
and generate appropriate soil property maps (Heege, 2013). A number of successful 
applications for collecting soil property data have been reported, such as checking 
soil moisture for planting depth control (Norman et al., 1992), sampling soil nutrient 
levels for controlling variable-rate fertilization (Bermudez and Mallarino, 2007), 
and variable-rate injections of herbicides based on soil texture and organic matter 
content (Qiu et al., 1998).
While the spatial variation data of both soil properties and crop growth condi-
tions are collectable using different sensing technologies, such data are often not 
directly observable in estimating crop yield as there are many other factors, such as 
climate, diseases, insects, and weeds, which could affect it. One solution is to moni-
tor the spatial variation of the yield.
Introduced in early 1990s, yield monitoring is often the first step many farmers 
take in practicing PA. A yield monitor coupled with a GPS receiver on a harvester 
can measure crop yield data combining mass, moisture, area covered, and location 
being harvested to generate a yield map showing the spatial variability across a field. 
As one of the most valuable sources of spatial data for PA, yield maps can be used in 
evaluating the year-to-year variation of yield distribution within a field to find areas 
FIGURE 4.2  An example of a georeferenced sensing system installed on a mobile sprayer 
for implementing variable-rate application based on a georeferenced application map.
  


---

108
Precision Agriculture Technology for Crop Farming
with potentially high and low yields, which is essential for analyzing and identifying 
the limiting factors of spatially variable yield, and setting up realistic yield goals to 
vary inputs according to yield potentials in specific areas.
4.2.2  Temporal Sensing
Temporal measurement of spatial variability of crop growth information, such as 
color, density, and height, during different growing stages, contains essential infor-
mation indicating crop growth conditions and is more observable than soil properties 
in estimating yield. As crop growth conditions are spatially variable within a field, 
the temporal measurement could be treated as a series of spatial measurements over 
the same field during certain periods of the growing season for obtaining either crop 
stress or phenotyping information. Spectral image sensing also plays an important 
role in temporal sensing. The resolution for temporal measurement is specified as the 
measurement frequency of a specific location, often in days or sometime in weeks 
depending on the rate of change of the variable being measured.
Temporal measurement of crop stresses during the development stage could often 
provide important information for predicting crop yield, thus alerting farmers to take 
remedial measures to mitigate yield loss. There have been many promising develop-
ments in temporal sensing technologies capable of detecting crop stresses. One well-
studied technology is multispectral imagery sensing that collects light reflectance 
from some carefully selected spectral bands within the visible and NIR spectrums, 
which are sensitive to variables related to plant development and crop yield. NDVI 
has been widely adopted in measuring crop stresses during its development stage. 
Based on some extensive studies, Jackson and Huete (1991) suggested that when the 
NDVI value is between 0.30 and 1.00, it indicates the vegetation is most likely in 
healthy condition; when the value drops to between 0.10 and 0.30, it indicates the 
vegetation could be unhealthy or sparse; and when the value is close to zero or even 
negative, it often indicates there is no vegetation.
However, the capability of using NDVI to indicate healthy crop conditions based 
on Jackson and Huete’s classification may only be applicable within a limited win-
dow of the crop growth season. Quarmby et al. (1993) found that yield estimation of 
wheat, cotton, rice, and maize crops using NDVI data could be stabilized at 50–100 
days prior to harvest. Xiang and Tian (2011) have studied the temporal change of the 
NDVI readings of corn canopy within a 0.8-ha field in Central Illinois from 14 days 
after planting (DAP) to 122 DAP, and found that the NDVI for both fertilized and 
unfertilized crops began at very similar levels from below 0.2 before 25 DAP, and 
reached a level around 0.7 for both conditions around 31 DAP (V6 stage, defined as 
the corn growth stage of the collar of the 6th leaf being visible). A noticeable NDVI 
values disparity (greater than 0.1) was observed between fertilized and unfertilized 
crops after V7 stage, and then became close again around 58 DAP (VT stage, defined 
as the corn growth stage of the last branch of the tassel being completely visible). 
Figure 4.3 illustrates the NDVI variation corresponding to the DAP. This research 
verified an assumption that there exists an optimal window for using multispectral 
sensors to detect temporal changes of crop nitrogen stress by means of measuring 
some types of crop VIs such as NDVI.
  


---

109
Control of Precision Agriculture Production
Temporal measurement of soil moisture dynamics with depth plays an important 
role in irrigated crop production to achieve effective irrigation control. Balenzano 
et al. (2011) investigated the potential of using satellite remote sensing data to map 
temporal changes of surface soil moisture content underneath crops, and found that 
soil moisture content could be retrieved during the whole growing season, with accu-
racies ranging between 5% and 6%. Based on their studies using a wireless soil mois-
ture sensing network to assess temporal stability patterns of soil moisture at different 
locations, Hedley and Yule (2009) found that the temporal stability of soil moisture 
could have substantial spatial variability from moderate to strong. A sensor network 
could provide the needed information to predict soil water status in different zones 
in the field to support automated variable-rate irrigation control in order to improve 
water use efficiency.
4.2.3  Making Data Observable
Measuring plant and soil properties continuously could gain an understanding of 
crop growth changes over time under different conditions. However, most of the data 
could not directly provide an indication of what the expected crop yield will be until 
being harvested (Lamb et al., 2008). To solve this problem, it is essential to make 
the collectable data observable. In PA management, observable data are defined as 
a measurement of yield-indicating crop growth conditions, which could provide 
an indication of expected yield, as a result of some field operations. Therefore, it 
is essential to obtain some observable data of a precision crop farming system for 
effectively controlling the process in the hope of getting the expected yield. One 
0.9
0.8
0.7
0.6
0.5
0.4
0.3
Crop canopy NDVI
0.2
0.1
0
0
20
40
60
80
Days after planting
100
120
140
Fertilized
Unfertilized
FIGURE 4.3  An example of temporal changes of canopy NDVI values for fertilized and 
unfertilized corn plants over a growth season. (Data courtesy of Dr. Haibo Xiang.)
  


---

110
Precision Agriculture Technology for Crop Farming
common way to extract the observable data from the collectable data is the use of 
some yield estimation model based on the collectable plant and/or soil property data.
The most directly observable data for managing precision crop production is the 
yield. Numerous research projects about getting such information accurately and in 
a timely manner have been reported. Yield monitoring on harvesters is probably the 
most direct measure of the crop yield, and many successful yield monitoring technol-
ogies have been developed and/or introduced (Arslan and Colvin, 1999; Thomasson 
and Sui, 2003; Price et al., 2011). However, because the data can only be obtained 
after the crop is harvested, from a production management point of view, these data 
are obtained too late to be observable. Different means of assessing or estimating 
the yield before the crop is harvested is essential to obtain the needed observability 
to support a timely management of the production process. Using remotely sensed 
imagery to estimate crop yield variability within a field has been widely studied, and 
much success reported (Quarmby et al., 1993; Uno et al., 2005; Yang et al., 2007).
The effectiveness of controlling precision crop production relies strongly on the 
capability of getting the observable data from a large volume of collected data, and 
then determining some appropriate actions in the hope of obtaining the expected 
yield. Field operations normally create a large volume of data as a typical yield moni-
tor would collect over 600 data points per hectare, each with several characteristics 
(latitude, longitude, yield, moisture, etc.). The rapidly increasing and overwhelming 
volume of recorded production-related data, plus the need for special skills and/or 
tools to analyze and interpret such data, makes it very difficult for farmers to effec-
tively make use of those collected data. This data-driven decision-making process 
in PA poses a number of data mining problems, and one of the fundamental ones is 
yield prediction. Creating some automatic means for predicting yield, based on these 
data, will help farmers remove a major obstacle to precision crop production, and 
thereby gain efficiency and economic benefits. Numerous efforts toward develop-
ing robust and trustworthy yield prediction tools, from classical regression-based 
approaches to machine learning-based neural networks modeling or support vector 
machines methods (Uno et al., 2005), have been undertaken. However, the ability to 
make a trustworthy yield prediction using those tools is still a big challenge due to 
the extreme conditional complexity induced by many factors, ranging from changes 
in climate patterns to individual differences among plants during growth season. 
A study of spatial and temporal variation yield data over a 5-year period of a com-
mercial field located in Central Illinois showed that the spatial variation of the yield 
could be presented in different patterns within a field over the years (Zhang and Han, 
2002). Randomly picking yield data from a few monitoring zones scattered over 
the field as presented in Figure 4.4, it is shown that the normalized yield in zones 5 
and 8 varied marginally with different patterns around the average yield of the year 
over the studied period. In comparison, the normalized yield at zones 1 and 4 were 
noticeably lower than the average, while zone 9 was always higher over the period.
The wide range of yield variation across zones and over time shows that yield 
responses to the management input did not result in a consistent outcome. Such poor 
robustness in yield responses may be attributed to numerous factors that will require 
further analysis to uncover. For example, an investigation of the effect of seasonal 
precipitation on yield revealed that the amount of winter precipitation correlated 
  


---

111
Control of Precision Agriculture Production
with the yield variation most noticeably compared with other seasons. Knowing 
what results to expect from inputs applied is one of the greatest challenges in mak-
ing the collected data observable.
In addition, as almost all field operations are performed using some type of 
machinery in motion, the machine drivers need actionable instructions, namely, 
ready-to-use commands, rather than some forms of raw or processed data to apply a 
controlled input in real time. For example, in performing variable-rate fertilization, 
what an applicator needs to know is how much a nozzle should be opened while the 
machine is traveling at a certain speed within a specific region in a field. Any other 
format of the information would induce some difficulties for the driver to effectively 
perform the work. Therefore, one of the basic requirements for a data-based deci-
sion-making process is the ability to extract actionable instruction from the collected 
data using a “transparent-to-user” method “on-the-go.”
4.3  CONTROL FOR PRECISION AGRICULTURE
As a data-intensive management system, precision crop production is a site-specific 
management concept that observes and responds to intrafield variations to optimize 
returns on resource inputs. Effective implementation of PA requires having a good 
understanding of how to control resource inputs effectively using a transdisciplinary 
approach. Like many control systems in industrial processes, control of agricultural 
production is also applied through obtaining and processing production data, mak-
ing operational decisions based on the processed data, and implementing the deci-
sion (Schueller, 2013). This section will focus on analyzing and discussing a few 
fundamental issues in making PA decisions.
A PA production management system shares many similar features in format 
with a control system. For example, in managing PA production, farmers often have 
1.4
1.2
1.0
0.8
0.6
0.4
Normalized yield
0.2
0.0
1
2
3
4
5
6
Zone number
7
8
9
10
FIGURE 4.4  An example of yield variation (normalized to the average yield of the year) 
over a 5-year period (bars from left to right represent data of 1996–2000) from 10 randomly 
picked zones within a commercial field in Central Illinois.
  


---

112
Precision Agriculture Technology for Crop Farming
their expected outcomes in mind when planning and conducting the best possible 
operations in response to the situations they face to achieve their production goal. If 
comparing such a logic flow to a control system, they are almost identical in format.
To control a system requires having a set point for the expected output from the 
system being controlled, and using a controller to regulate the system operation at an 
optimal condition to obtain an output matching the set point. To implement PA pro-
duction, farmers must keep an expected yield in mind to determine the right amount 
of resource inputs for the situation in hope of getting the anticipated harvest based on 
their knowledge and experience. Lack of a systematic method for managing variable 
inputs to obtain predictable outputs remains a major obstacle to effectively adopt PA 
production (Robertson et al., 2012). One potential approach to solving this problem 
is to use control theory to formulate a systematic scheme for selecting inputs in pre-
cision crop production. Such an approach is similar to that of controller functioning 
in a control system.
4.3.1  Prescriptive Control
The theory behind control systems and the practices in managing precision crop 
production lays the foundation for formulating PA control schemes. The core prem-
ise of PA control is the variation of resource inputs to obtain the expected yield with 
minimal deviation. One of the major challenges in controlling such a process is that 
the actual yield is measurable only at harvest time. Therefore, the adoption of a pre-
scriptive control is the logical choice for this application.
Typically, a prescriptive control uses a yield prediction model, either mathemat-
ics-based or knowledge-based, to estimate the appropriate resource inputs needed to 
get the desired yield at the specific site in terms of the yield potential of this loca-
tion. Conventionally, farmers have a management strategy for their production. They 
manage resource inputs accordingly in the hope of achieving their production goal. 
Such resource input management strategy, often formed over years of experience on 
specific fields, constitutes the base of the prescription control. As the crop response 
to planned implementations will be disturbed by changes in climate conditions dur-
ing the growth season, it is often difficult to manage this type of production system 
and to have the final yield exactly match the expected production goal. Therefore, 
such a prescriptive management practice could be symbolized using a basic open-
loop control as the farmers conduct their field operations based only on their plans 
(or only on experience) as they can do very little to change the crop growth during 
the season. Using a block diagram presentation commonly used in control system 
modeling, a typical process of prescriptive crop production management could be 
represented as in Figure 4.5, with a transfer function expressed as follows:
	
Y
GY
D P
A
P
=
−
(
)
	
(4.1)
where YA is the yield from the production; G is the resource input management plan; 
P is the crop responses to the input; YP is the yield potential; and D is the climate 
and/or field condition disturbance.
  


---

113
Control of Precision Agriculture Production
This prescriptive control is very similar to gain scheduling control in control the-
ory, which is a practical approach for controlling nonlinear systems using a family of 
linear controllers adequate for different operating points of the system (Levine, 1995). 
Because precision agricultural systems are normally nonlinear, gain scheduling con-
trol could offer an effective means for handling the nonlinear feature. However, it 
may require some special processes to make the control scheme be practically usable 
in precision crop production. One such essential process could be the creation of an 
input management model based on the collected input–yield relationship using statis-
tical modeling methods. Owing to the complicity of the ecobiological process of crop 
growth, such input management models are normally empirical-based, which often do 
not intend to describe any physical or biological processes of the crop growth, but only 
attempt to represent the relationship between inputs and outputs using any expressible 
means. One of the unique issues in PA control is its extremely slow responses to the 
input, which are normally impossible to observe after days, or weeks, of the inputs 
being applied. The actual yield corresponding to a certain input could not be directly 
measured until after harvest, even though many of the collectable data could provide 
information indicating the attribution of the input(s).
The extremely slow and uncertain responses of yield to management input causes 
difficulty in implementing time-domain-based gain scheduling control in PA pro-
duction. We could apply the format of a gain scheduling control concept, but use a 
non-time-domain statistical input–output relationship to formulate the control law for 
the prescriptive control to make it suitable for PA applications. Figure 4.6 presents an 
example of the yield response of hybrid corn to the amount of nitrogen (N) obtained 
from a set of tests conducted at the Monsanto Water Utilization Learning Center at 
Gothenburg, Nebraska in 2010. From this figure, it shows that the yield of this par-
ticular type of hybrid corn responded largely to the first 135 kg ha−1 N applied, and the 
yield increases diminished quickly with additional N applications (Monsanto, 2010).
This first-order-like nitrogen-to-yield model to describe the crop growth response 
to nitrogen input could provide the base for PA decision making, and could be 
defined as the transfer function of nitrogen application rate to crop yield in a PA 
control system. When the transfer function of a system is identified, it offers a con-
venient method of using its inverse transfer function to design a controller for the 
system. In this example of variable-rate nitrogen management for controlling hybrid 
corn yield, the prescriptive controller could be designed using an inverse nitrogen-to-
yield model as illustrated in Figure 4.7 to determine the appropriate rate of nitrogen 
application for obtaining an expected yield.
Crop
yield, YA
Plant
growth (P)
Resource input
plan (G)
Yield
potential, YP
Climate/field condition
disturbance, D
+
–
FIGURE 4.5  A system block diagram of a basic open-loop prescription control system for 
PA production.
  


---

114
Precision Agriculture Technology for Crop Farming
This basic open-loop prescriptive control approach is suitable for site-specific 
resource input management for minimizing the influences of soil property varia-
tion in a field to best attain the yield potential on a site. Being inherently limited 
by the inability to respond to the climate or other disturbance occurring during the 
plant growth season, a robust enhancement method based on multiple years of yield 
10,000
9000
8000
7000
6000
5000
0
50
100
150
Total N  (kg ha–1)
Yield (kg ha–1)
200
250
300
FIGURE 4.6  An example yield response model of a hybrid corn to a different nitrogen 
application rate based on the data published by Monsanto (2010).
300
250
200
150
100
50
0
5000
6000
7000
8000
Expected yield (kg ha–1)
Total N need (kg ha–1)
9000
10,000
FIGURE 4.7  An example of an inverse transfer function for determining N application rate 
to obtain an expected yield of corn.
  


---

115
Control of Precision Agriculture Production
history using some robust statistical analysis methods on the site has been applied 
in hope of minimizing such effect. Another improvement to the basic open-loop 
prescriptive control is to use the economically achievable yield potential of a zone, 
instead of reducing the variation between zones of high and low yield potentials, 
since the yield in some regions of a field could hardly reach the average yield of the 
field (as illustrated in zone 4 in Figure 4.4). Figure 4.8 shows the system block dia-
gram of such an enhanced open-loop prescriptive control.
Numerous studies have been reported in support of effective decision making for 
profitably managing variable-rate inputs. An example reported by Havlin and Heiniger 
(2009) is the development of a VRA decision support tool to help make precise deci-
sions for fertilizer inputs by determining the level of sufficiency of soil nutrient status 
at a specific location relative to the needed fertilizer input levels to obtain the potential 
maximum yield for corn, soybean, wheat, and cotton production in North Carolina.
4.3.2  Responsive Control
While the enhanced open-loop control offered a potential to have a more robust 
result by using on-spot yield potential determined by multiyear yield data, it is still 
unable to respond to any climate disturbance and other condition changes during the 
growth season. An enhancement capable of responding to such disturbances/changes 
in the decision-making process, or developing a responsive control scheme, is the 
logical next step. The assumption for this type of enhancement is that the difference 
in climate and/or field condition would require an adjustment to resource inputs for 
realizing the yield potential, and such climate/field condition changes could either 
be forecasted or measured. This type of enhancement is suitable for crops requiring 
most inputs to be applied at an early stage of, or even before, the growing season. 
Figure 4.9 illustrates a conceptual system block diagram for such a responsive con-
trol scheme. Its transfer function could then be expressed as follows:
	
Y
G Y
D P
A
A
P
= (
)
−
	
(4.2)
where GA is an optimal input management plan corresponding to the identified situ-
ation, and YP is the yield potential of the specific zone.
Crop
yield, YA
Plant
growth (P)
Resource input
plan (G)
Site-speciﬁc
yield potential, YP
Robust statistics
of site-speciﬁc
yield potential
Climate
disturbance, D
+
–
FIGURE 4.8  A system block diagram of an enhanced open-loop prescription control sys-
tem for precision crop production to achieve the yield potential of a specific site.
  


---

116
Precision Agriculture Technology for Crop Farming
The core of this enhancement would allow farmers to include either climate fore-
casts or the latest measurable site-specific field condition data into the resource man-
agement decision-making process by best utilizing the historic yield data in similar 
conditions to adjust the input(s) responsively to the situation. Mid- to late-vegeta-
tive growth-stage variable-rate nitrogen side-dress application is a good example 
of responsive control. Either based on the data obtained from in-season canopy 
reflectance sensing or from late spring soil nitrate tests, N-deficient crop plants will 
respond to additional nitrogen fertilizer being side-dress applied. It could potentially 
achieve higher yield efficiency with a smaller amount of total nitrogen fertilizer 
being applied if the amount of side-dressed fertilizer could be properly determined.
Differential spraying in weed control is another example of applying a respon-
sive control. As weeds are normally irregularly distributed in cereal crop fields, to 
achieve an operation goal of minimizing the use of herbicides, precision weed con-
trol management requires making responsive application decisions to differentiate 
the location and amount of herbicides to be sprayed corresponding to the detected 
weed quantity and distribution in the fields.
Another application of responsive control for crop production is in precision irri-
gation. For example, Goumopoulos et al. (2014) have developed a proactive closed-
loop irrigation control system using an adaptive decision-making layer, which 
employed a machine learning approach to determine significant thresholds of plant-
based parameters to optimize irrigation control in response to detected plant growth 
conditions.
4.3.3  Feedback Control
With advances in PA technology, different sensing technologies can provide farm-
ers with effective means of detecting crop growth indices which then can be used 
to estimate final yields and make necessary adjustments to inputs in response to the 
estimated yield (Shanahan et al., 2008). As this management practice could improve 
crop growth by modifying the resource application plan in the hope of getting the 
production output closer to the expected level, it can be considered a closed-loop 
feedback control. As previously pointed out, the control goal of precision crop pro-
duction is to achieve the yield potential of a site. Since the actual yield cannot be 
Crop
yield, YA
Plant
growth (P)
Alternative
resource input
plan (GA)
Site-specific
yield potential, YP
Robust statistics
of site-specific
yield potential
Climate or other
disturbance, D
Disturbance
forecasting or
measurement
+
–
FIGURE 4.9  A system block diagram of an enhanced climate/field condition responsive 
control system for PA production.
  


---

117
Control of Precision Agriculture Production
measured until it is harvested, it should be noted that in this closed-loop control sys-
tem, the feedback information to the controller is not the actual system output, but an 
estimated output based on collected data that indicates the state of crop growth. Such 
feedback contains inherent uncertainty in representing the actual output. Figure 4.10 
shows a block diagram of such a closed-loop feedback control scheme for sensor-
based PA production with its transfer function expressed as follows:
	
Y
G Y
Y
D P
A
P
E
=
−
−
[ (
)
]
	
(4.3)
where YE is the estimated yield based on the sensed crop growth condition.
In control theory, system response is used to describe how a system is responding 
to the changes in inputs and/or disturbances to the system and making an estimation 
of system output based on some measurable parameters. A set of time behaviors, such 
as delay time, rise time, peak time, settling time, overshoot, and steady-state error, 
is commonly used to determine a response. Figure 4.11 shows typical responses of 
system output to a change in set point for both the first- and second-order (with a 
high damping ratio) systems. The two curves in the figure demonstrate how systems 
respond to a change in the control set point and approach its final value within a 
finite period of time. A first-order system normally responds to the input slowly 
to gradually reach a stabilized output. In comparison, a second-order system often 
responds to the set point change at a much faster rate but will overshoot before the 
output is stabilized. However, owing to the biological nature of crop production, the 
time behavior in PA control is quite different from many industrial controls. From 
knowledge of agronomy, we know that the yield corresponding to the amount of 
fertilizer input exhibits a similar behavior to a first-order system with regard to the 
input amount (not time) domain. Such behavior implies that the yield control could 
be achieved through analyzing the system behavior similar to a first-order system 
and creating a system response constant analogous to the time constant in a time-
domain system for predicting yield responses to resource inputs. Meanwhile, for 
Crop
yield, YA
Plant
growth (P)
Input
management
plan (G)
Site-speciﬁc
yield
potential, YP
Robust statistics
of site-speciﬁc
yield potential
Climate or other
disturbance, D
+
+
–
–
Yield
estimation
(YE)
Crop
sensing (C)
FIGURE 4.10  A system block diagram of a closed-loop feedback control system for preci-
sion crop production.
  


---

118
Precision Agriculture Technology for Crop Farming
many field operation controls, such as canopy reflectance sensing-based side-dress 
nitrogen application to correct crop N stress, the crop responses to resource inputs 
are often presented similar to those of a second-order system with a large damping 
ratio in the time domain just as shown in Figure 4.11.
As many unexpected disturbances originated from a natural production environ-
ment may draw the output away from the desired set point, a study on how to effec-
tively reduce the influence of those disturbances is a particularly important research 
goal for agricultural system controls.
While a PA control shares many features similar in format to industrial control 
systems, there are some unique ones that are not commonly seen in industrial con-
trols due to the biological nature of crop production. One of the essential differences 
between PA systems and industrial control systems is that some of the inputs to a 
precision crop production system could improve crop growth only within limited 
time windows or under a few states (Ogunlela et al., 1982; Johnson et al., 1996). 
Unlike industrial control systems, the lack of a systematic method for varying the 
inputs to obtain desirable outputs remains another major obstacle, preventing preci-
sion crop production from being effectively adopted (Zhang et al., 2002; Jochinke 
et al., 2007; Robertson et al., 2012).
Another major difference in PA control is the uncertain response of adjusting 
input(s) to the output. The foundation of PA is built on an idea of applying the right 
amount of inputs at the right time in the right place in the hope of obtaining an 
expected output, which is similar to conventional industrial control in theory. As 
illustrated in Figure 4.6, some empirical models can be used to describe such rela-
tionships between input and output. However, such a regression model can only pro-
vide some information supporting an uncertain estimate of the yield as it is normally 
formulated based on collected data from previous seasons, and the predicted yield 
Second-order system
Y(t)
t
First-order system
Set
point
FIGURE 4.11  An example of a dynamic response of system output to a set point. The solid 
line is the response from a second-order system and the double dashed line represents a first-
order system.
  


---

119
Control of Precision Agriculture Production
response is not a tie behavior. These are some of the major obstacles for farmers in 
effectively managing their precision crop production since the collected data during 
the crop growth season is not directly useful as feedback to support making control 
decisions. One essential requirement for making feedback control of precision crop 
production manageable is making the collected data observable.
In adopting control theory in PA management, researchers have started to apply 
state-space modeling to understand and explain the spatial correlation of crop and 
soil in the hope of gaining a more reliable prediction of yield (Wendroth et al., 1992; 
Timm et al., 2000). In state-space analysis, observability is a measure of the abil-
ity to tell what is going on inside the system and whether the desired output could 
be obtained from the system through observing system behaviors. Formally, a sys-
tem is said to be observable if its current state can be determined in finite time in 
terms of only its outputs. If a system is not observable, the current values of some 
state variables cannot be determined by the sensed output data. This implies that 
the controller cannot adjust those parameters to an appropriate level to obtain the 
desired output. Referring to control of crop production systems, this observability 
is reflected in the relationship between collectable crop growth data and the yield. 
To attain such observability is a practical challenge in effectively controlling crop 
production since the yield is not measurable until harvested (Lamb et al., 2008). The 
good news is that it is technically possible to detect the crop growth condition dur-
ing its growing season using certain types of crop sensors. Figure 4.12 illustrates an 
example of visually detectable difference in corn plant growth conditions randomly 
FIGURE 4.12  An example of visually detectable growth condition differences among corn 
plants randomly found in a commercial corn field in the Midwest Corn Belt of the United 
States. The noticeably smaller plants could lead to a distinguishable lower yield.
  


---

120
Precision Agriculture Technology for Crop Farming
captured in a commercial corn field in the Midwest corn belt of the United States. 
While there is still a lot of uncertainty, the noticeably smaller plants often lead to a 
measurably lower yield.
One method to improve observability is the use of data fusion, a process of inte-
grating multiple data sources to obtain a more accurate and robust estimation of crop 
yield. A study based on remote sensing data from 37 fields in Texas showed that it 
could improve the average yield estimation from about 30% underestimation using 
only the raw satellite imaging data to a 2% overestimate after using three state vari-
ables (stage of crop development, green leaf area index, and aboveground dry mass) 
(Maas, 1988). In a study on the spatial dependence between crop yield, effective soil 
N and N2 fixation, Wendroth et al. (1992) proved that it was possible to use a state-
space approach to determine spatial variability of yields from local field observations.
Another major challenge in practicing PA is the uncertain responses of adjust-
ing inputs(s) to the output. While PA requires employing a responsive management 
strategy based on detailed, site-specific information, it also requires determining 
how much of the observed yield variability was caused by natural variation in yields, 
how much by variations in management practices, and thereby to determine what 
management practices are most appropriate for what conditions, both edaphic and 
climatic, in a management zone. To solve this problem, a study on the controllabil-
ity of precision crop production systems is essential. As the collectable data from 
the production process is often indirect measurement of factors that could affect the 
final yield, we can use two definitions of controllability: state controllability and 
output controllability. The former describes the ability of an external input to change 
the internal state of a system from any initial state to any other final state in a finite 
time interval; and the latter defines the ability to change the output. As a precision 
crop production system is often not directly observable with regard to the yield, but 
observable in terms of the crop growth condition (plant growing status) or crop yield 
potential (soil fertility status), the controllability in precision crop production typi-
cally means the state controllability if not specifically notified. Many variable-rate 
resource input decisions are made based on crop growth condition or yield potential, 
which is a state variable rather than the production output.
One essential assumption for variable-rate-based site-specific crop production is 
that it could attain a higher crop yield by varying the resource(s) input to bring crop 
everywhere in a field to its yield potential (McKinion et al., 2001). However, such 
an assumption does not always lead to the best solution in practice. Based on an 
extensive study, Peng et al. (2010) found that there was no correlation between grain 
yield and total N input in rice production in China, and that such poor correlation 
could be attributed to many factors, including location, season, variety, pest damage, 
and other crop management practices. Raun et al. (2011) investigated the relation-
ship between grain yield and its response to N in long-term wheat and corn experi-
ments, and also found no clear relationship between response to N and grain yield. 
Upon further study, they found that both yield and response to N were consistently 
independent of one another. As both affect the demand for fertilizer N, estimates of 
both should be combined to calculate realistic in-season N rates. As N management 
is a common practice in realizing state controllability, such findings present a chal-
lenge to understand whether state controllability is sufficient for PA management or 
  


---

121
Control of Precision Agriculture Production
a study on output controllability is essential to advancing PA. Control system theory 
has proven that a state controllable system is not necessarily output controllable, and 
vice versa. Numerous reports have been published on predicting grain yield based on 
crop growth conditions (Diker and Bausch, 2003; Wendroth et al., 2003; Tremblay 
et al., 2010). Such research offers a method for utilizing the controllable crop grow-
ing state to achieve the controllability on final yield.
A common precision crop production practice that many farmers are following 
today is first collecting yield maps of their fields during harvest, and then utilizing 
these maps combined with other relevant information, such as weather data, to make 
field management decisions for implementing variable-rate preplant fertilizer appli-
cations, precision planting, and/or postplanting fertilizer applications (McKinion 
et al., 2010). However, the use of yield maps in making accurate decisions on pro-
duction management for the next season is always difficult due to many mitigating 
factors (Kaspar et al., 2003). Research revealed that the standard deviation for crop 
yield at different parts of a field under the same management practice could surpass 
20%, with the possibility of the yield from one zone being less than 60% of the yield 
from a neighboring zone (Zhang and Han, 2002). Such inconsistency in final yield 
adds another layer of complexity to PA, the lack of robustness in agricultural system 
control under the same management actions.
Crop fields often vary between and within themselves in landscape position, ter-
rain attributes, erosion class, and soil properties (Stone et al., 1985). Such frequent 
and random variations, along with uncertain weather changes, play a major role in 
affecting the lack of robustness in controlling precision crop production. A success-
ful precision agricultural control system should be observable, controllable, and 
robust. However, this is difficult due to the uncertainty inherent to crop produc-
tion, often entering an agricultural control system through uncertain states caused 
by spatial or temporal variation and actions constrained by technical or economic 
difficulties (Adams et al., 2000). This presents challenges to creating robust agricul-
tural control systems. For example, some transient spatial factors, such as insect or 
disease pathogen spreading, planter or applicator malfunctions, and measurement 
error in yield monitoring, can substantially affect the yield or yield observation in 
specific areas in 1 year but not every year (Colvin et al., 1997; Lark et al., 1997). How 
to robustly manage an uncertain crop production system with unknown dynamics 
subject to unknown disturbances is still the key problem a precision agricultural 
control system needs to solve.
4.4  PRECISION AGRICULTURE IMPLEMENTATION
Another essential element in controlling a PA process is the reliable implementa-
tion of planned field operations as any management plans will never result in any 
effectiveness unless such plans are accurately implemented. A typical field crop 
production process normally includes some or all the following operations: plan-
ning, planting, resource input management (often implemented in the forms of either 
VRAs or targeted applications), and harvest. To provide farmers with reliable tools 
to effectively implement those operations, many automated technologies have been 
developed in the past few decades.
  


---

122
Precision Agriculture Technology for Crop Farming
4.4.1  Planning and Planting
Effective PA management begins with planning. An appropriate site-specific pro-
duction plan based on soil property and yield potential plays a vital role in practicing 
precision crop production. Farmers have doubts about investing in precision agricul-
tural technologies because of their inability to directly apply the collected data as 
feedback for improved management practices. While this remains one of the biggest 
obstacles for farmers to gain the promised benefits, a transformation of a long-term 
yield-map dataset into profit maps based on economic thresholds for profitability at 
different zones could help create a profitable site-specific management plan (Massey 
et al., 2008). This method uses actual input costs, crop prices, published custom rates 
for field operations, and region-specific land rental prices to transform yield maps 
into profitability maps, which could map yield into profitability metrics for differ-
ent management options to support farmers in planning a profitable precision crop 
production.
After a production plan is made, it needs to be implemented precisely following 
the implementation plan, and sometimes also requires having the capability of adapt-
ing to scenario changes by modifying or changing some specific actions during field 
operation. In the preplanting to planting process, there are a few typical field opera-
tions that could be controlled precisely in implementation. Normally, the first field 
operation in crop production is field preparation. A zone tillage, a form of modified 
deep tillage in which only narrow strips are tilled, requires positioning the plows 
precisely to target strips to agitate the soil to reduce soil compaction and improve 
soil internal drainage. To achieve precise tillage depth control, both an auto-steering 
system and a tillage depth control system would be required. An auto-steering sys-
tem could accurately guide a tractor following the target strips to achieve improved 
operation efficiency, accuracy, and speed, therefore gaining financial benefits from 
practicing precision zone tillage. Using an automated tillage depth control system, 
the plows could automatically follow a predetermined tillage control plan to adjust 
the tillage depth. Xie et al. (2013) have developed a depth control system capable 
of adjusting tillage depth from −100 to −200 mm within a 3.5 s response time and 
with ±8 mm depth control accuracy. Wells et al. (2005) verified that deep tillage in 
general could result in a yield improvement for corn, soybean, and wheat compared 
to those receiving no deep tillage. The use of an RTK-DGPS-guided auto-steering 
system could accurately navigate a tractor to perform controlled-traffic farming by 
traveling only on a few fixed traffic lanes in a field to create nontrafficked cropping 
zones with optimum soil structure. In addition, the auto-steering function has dra-
matically improved operator comfort by those who have adopted this technology.
Planting or seeding is another critical operation in precision crop production. It 
requires putting the exact number of seeds or seedlings precisely at the right place, 
and is implemented using machines in modern mechanized agricultural productions. 
Precision planting or seeding often requires having an accurate control of the num-
ber, as well as the location and depth of seeds or seedlings being planted. Numerous 
commercial products of planters and seeders capable of attaining the required 
seeding/planting numbers and depth accuracy are available in today’s market. One 
addition to improve the position accuracy is the increasing adoption of GPS-based 
  


---

123
Control of Precision Agriculture Production
auto-steer technology for those planters/seeders. As it could help to reduce overlap 
and eliminate skips, and therefore could result in a reduction of input costs for labor, 
seeds, and fuel, the auto-steer planting or seeding technology has been praised by 
farmers as the most effective PA technology. Based on Deere & Co., a high-accuracy 
auto-steering system could reduce overlap by up to 90% through accurate and repeat-
able guidance in both curved and straight tracks in crop fields (Deere & Co., 2013).
Yuan et al. (2011) have developed a variable seeding–fertilizing planter suitable 
for no-tillage cultivation practices to realize yield potential. This precise seeding 
and fertilizing system could adjust the seeding distance and control the amount of 
fertilizer being applied in terms of a predeveloped seeding and fertilizing plan (or 
prescription), supported by a GPS. In adjusting the seeding space, a seed releasing 
mechanism was automatically controlled according to the planned seeding rate and 
the detected planter traveling speed at the location. Meanwhile, a predetermined 
amount of fertilizer would be applied according to a prescription using an automatic 
variable-rate applicator. Yuan’s prototype could control the seeding space from 10 
to 20 cm with a maximum error of 4.5%. Variable-rate fertilization accuracy was 
within ±3.3%.
4.4.2  Variable-Rate Applications
Another critical PA operation is VRA of fertilizers, herbicides, or pesticides. Much 
success has been reported in developing applicators capable of implementing VRAs 
based on predetermined plans. While the specific designs could vary from one 
machine to another, the core element of variable-rate technology (VRT) normally 
involves an integrated sensor and rate controller system. The sensor system often 
includes a GPS receiver and is typically used to provide georeferenced information 
for setting the site-specific set points for rate controllers to deliver different rates of 
agrochemicals to the location. Most existing commercially available applicators use 
either pulse width modulated (PWM) actuated fixed orifice nozzles (PWM applicator) 
or fast close (FC) valve controlled variable orifice nozzles (FC applicator) to imple-
ment the VRT applications. A study of the response time of those designs showed that 
the PWM applicator resulted in a slightly faster response time than the FC applicator, 
but the latter could maintain a more stable flow rate and pressure with less applica-
tion error either under sensor-based or map-based controls (Bennur and Taylor, 2010).
Applying the right amount of fertilizer in response to detected crop nutrient stress 
on-the-go is one of the primary implementation mechanisms in precision crop pro-
duction. An on-the-go crop nutrient stress sensing system capable of self-calibrating 
to environment changes could provide the necessary machine intelligence to support 
more trustworthy intelligent variable-rate fertilization. Figure 4.13 shows an example 
of sensor-based intelligent applicator. In this intelligent machine, a model-based yield 
potential estimator based on sensed crop nitrogen stress using an applicator-mounted 
multispectral imaging sensor was used to determine the application rate (Noh et al., 
2006). A core element in this intelligent machine is the self-calibration system capa-
ble of automatically calibrating the detected crop canopy reflectance according to the 
current light conditions to remove all soil background and over/underexposure can-
opy surfaces for a more consistent measure of canopy reflectance (Noh et al., 2005).
  


---

124
Precision Agriculture Technology for Crop Farming
One of the fundamental requirements for VRA is the dose accuracy. However, 
there are a few factors that could make it difficult to achieve accurate dosage in field 
operations. For example, an uneven dose could result from some undesired sprayer 
boom vibrations of the extra-wide boom (Figure 4.14) caused by the sprayer travel-
ing on uneven ground surface at different speeds or under different wind effects. 
Based on a study reported by Langenakens et al. (1995), the spray deposit could 
vary between 0% and 1000% induced by vertical boom vibrations and between 20% 
and 600% from the horizontal ones, which would lead to greatly reduced spray effi-
ciency, and therefore reduced yield. The control of undesired sprayer boom vibra-
tions is therefore essential for achieving precise VRA. Tahmasebi et al. (2012) have 
designed an iterative learning active force control for an active suspension system of 
spray boom, and reported having the potential to improve undesired vibration under 
given parameters and conditions.
Yet another technical challenge originates from the uneven amount of chemi-
cals at individual nozzles across an individual applicator. An unconfirmed applicator 
operator’s observations indicated that the difference in injected anhydrous ammonia 
could be over 50% of the norm between the nozzles on the same applicator, which 
could be caused by an imperfectly designed distribution manifold. To have sufficient 
FIGURE 4.13  An example of an intelligent variable-rate applicator. The machine-mount 
crop sensing system is capable of self-calibrating to natural lighting conditions.
Jolting
Yawing
Rolling
FIGURE 4.14  A few scenarios of unwanted sprayer boom vibrations or waving. (Data cour-
tesy of Professor J. De Baerdemaeker.)
  


---

125
Control of Precision Agriculture Production
nitrates in the field, it is not uncommon for farmers to apply up to 20%–30% more 
fertilizer than necessary to compensate for this uneven application. An improved 
controllability of the ammonia application rate could effectively reduce the con-
sumption of nitrogen fertilizer and consequently reduce nitrate leaching.
A precision irrigation system is commercially available now. The system allows 
spatially variable delivery of water and fertilizers to different zones in a field. One 
example of such a system was a microsprinkler system with individually addressable 
nodes developed by Coates et al. (2006) for tree fruit orchard use. One microsprin-
kler node, assembled with a standard microsprinkler emitter, a latching solenoid 
valve, and a control circuit, was installed at each tree in the orchard, and a drip line 
controller was used to store the irrigation schedule and issued commands to indi-
vidual nodes. A master computer allowed remote access to the drip line controller 
using a wireless modem to update the schedule and monitor the implementation. The 
delivery of prescribed variable-rate water and fertilizer was implemented by operat-
ing the emitters for different durations at individual nodes.
4.4.3  Pest and Weed Control
Accurate target pest control using target sprayers is a promising pest management 
method for precision horticulture production, especially for control of some specific 
pests in tree fruit/grape production. For example, control over cutworms, a primary 
pest in vineyards, could be accomplished using traditional broadcasting application 
methods, which could use a conventional canopy sprayer, or by a targeted barrier 
application, which requires using a robotic self-targeting sprayer. Kang et al. (2011) 
have developed a robotic target sprayer for vineyard pest control (Figure 4.15). This 
sprayer integrated an efficient target recognition system and a rapid and precision 
sprayer control system to ensure an adequate coverage of pesticide on grape trunks 
for effectively repelling climbing cutworms to attain the crop protection goal. Field 
efficiency tests revealed that a targeted application in a robotic precision operation 
FIGURE 4.15  A robotic target sprayer for vineyard pest control. It can use less than 10% 
of pesticides to achieve similar efficacy with certain pest control compared to conventional 
broadcast applications.
  


---

126
Precision Agriculture Technology for Crop Farming
could reduce pesticide usage 90% or more compared with a traditional broadcasting 
application and achieve a similar efficacy.
Precise weed management using target sprayers is another promising method for 
reducing labor dependency, decreasing chemical inputs, improving food safety, and 
lowering production costs for many crops, especially for vegetable crops. Supported 
by auto-guidance technologies, an auto-tracked tractor could run a cultivator closer 
to the crop row within a centimeter precision to achieve a high speed and high effi-
cacy in interrow (between crop rows) weed control (Han et al., 2002). As precise 
mechanical weed management also requires effective intrarow (within the crop row) 
weed control, and intrarow weeds are in general much more difficult to eliminate 
mechanically than the interrow weed due to their proximity to the crop rows, great 
effort has been directed to developing practical automated or robotic solutions for 
precise inter- and intrarow weed control. Such an effort requires bringing in exper-
tise in plant sciences, engineering, and economics together to address the challenge.
A few core technical barriers to effective target application exist: a robust real-
time sensing technology capable of detecting and mapping weeds and differentiat-
ing them from crops; a high-speed and high-accuracy weeding mechanism capable 
of removing both inter- and intrarow weeds. Numerous research projects focused 
on developing aforementioned core technologies have been initiated in the past few 
decades. Tang et al. (2000), among a few early researchers in this field, had studied 
the use of machine vision-based weed detection technology for applications in out-
door environments, and successfully developed a supervised color image segmenta-
tion method usable for field weed detection under natural lighting conditions of both 
sunny and cloudy days. Today, a few weeding robot products are becoming com-
mercially available. For example, a research team from the University of Southern 
Denmark has been working with their manufacturer partners to convert their 
research outcomes to a commercial product for a field weeding robot by integrating 
control systems, tractive mechanism, and weeding tools in one mobile platform, and 
had made it available to farmers performing more environmentally friendly crop 
production (Jensen, 2013).
4.4.4  Harvest Automation
Harvest automation, from site-specific yield monitoring, operation management, and 
machine control to selectively harvest, is an essential operation in control of agri-
cultural production. Since it was introduced in the early 1990s, yield monitoring has 
become a standard automation function for modern agriculture, and a large selec-
tion of yield monitors can be purchased either from the combine manufacturer or an 
independent yield monitor manufacturing company. A yield monitor, consisting of 
at least a grain flow sensor, a grain moisture sensor, and a GPS receiver, is simply 
an electronic data collection system for harvesters collecting yield data at a spe-
cific location. Collected georeferenced yield data are used either to build field yield 
maps for a given year or yield frequency maps over multiple years. As such spatial-
temporal variation maps could be predictive of yield potential, yield monitoring and 
mapping is considered the starting point for implementing precision crop production 
management.
  
