# Derivation of dry bulk density maps using a soil compaction model

*Source: Precision Agriculture (Stafford & Werner), pages 434-439*

Derivation of dry bulk density maps using a soil compaction model
A.M. Mouazen1 and H. Ramon2
1Department of Rural Engineering, Faculty of Agriculture, University of Aleppo, P.O. Box 12214,
Aleppo, Syria
2Department of Agro-Engineering and -Economics, Faculty of Agricultural and Applied Biological
Sciences, Kasteelpark Arenberg 30, B-3001 Heverlee, Belgium
amouazen@net.sy
Abstract
The measured draught of a subsoiler, used as a compaction sensor, was utilised to determine the
spatial variation in soil compaction of a sandy loam field (Arenic Cambisol). On the basis of a
numerical-statistical hybrid-modelling scheme, a simple model was developed to calculate the dry
bulk density indicating soil compaction as a function of the measured horizontal force, cutting
depth and moisture content. The model-based dry bulk density was underestimated by a mean error
of 14%. A comparison of measurement- and model-based dry bulk density maps indicated a similar
tendency of spatial variation in soil compaction, particularly positions of extremely compacted
zones.
Keywords: dry bulk density, draught, compaction, mapping, modelling.
Introduction
Some researchers have used penetrometers to map the variation in soil strength (Domsch and
Wendroth, 1997; Clark, 1999 & Castrignano et al., 2001) with results that were highly variable,
time consuming and often misleading under dry and cloddy soil conditions. A linear pressure
model was developed by Adamchuk et al. (2001) to map the spatial and vertical variation of soil
mechanical resistance of a vertical blade. A comparison between the measured and predicted
penetration resistance by utilising the linear pressure model developed showed high deviation. This
deviation was attributed to the dissimilarity of the definitions of soil resistance measured using the
two methods.
Tillage tool draught has often been used to predict the spatial variation of some soil variables in
addition to soil compaction. Gilbertsson (2001) used measurement of tine draught to predict the
soil clay content. Similarly, van Bergeijk et al. (2001) utilised measured draught of a mouldboard
plough to map soil type differences with a prediction error of 20%. This error could be attributed
to the spatial variation in soil compaction, which was not investigated. The measured implement
draught has also been related to soil compaction and yield (McLaughlin et al., 2001). However, it
is useless to consider draught as a direct indicator of soil compaction whilst ignoring the main
important variables for the estimation of soil compaction such as dry bulk density, moisture content
and depth.
Liu et al. (1996) developed a very well constructed real-time texture/compaction sensor. Their
draught sensor was accompanied with a dielectric based moisture content sensor, a radar gun, a
linear potentiometer to measure depth and a Trimble GPS unit. This technique depended upon data
collected from the field, and mean values of draught, moisture content and depth were taken into
consideration for the development of an equation to predict texture/compaction variation. These
mean values do not confirm that the estimated soil compaction at any point within the field is a
reflection of the measured parameters at that point. Therefore, site-specific detection of withinfield
soil compaction requires a mathematical model to provide a realistic relationship between soil
compaction and its contributory factors, together with the development of a reliable compaction
Precision Agriculture
433


---

sensor. Compaction sensors must be combined with several sensors to provide a basis for
improving interpretation of the parameters affecting soil compaction. The procedure to predict the
field compaction state, however, would utilise the mathematical model developed and the
affecting parameters measured.
This study aimed to map the spatial variation of soil compaction assessed as dry bulk density by
utilising a mathematical model and the relevant measured parameters, namely, moisture content,
sensor draught and depth.
Materials and methods
The 0.7 ha experimental field was located in the Zoutleeuw region, south east of Brussels,
Belgium. The soil type is an Arenic Cambisol, according to the FAO classification. The soil texture
over the field is homogeneous sandy loam soil (USDA Soil Classification) according to the
Belgium Soil Survey Department.
A commercially available COSMOS/DesignSTAR 1.0 finite element program was used to
perform the numerical analysis. Details about the finite element modelling of soil-subsoiler
interaction are available (Mouazen et al., 2003). One hundred and twenty six finite element
analyses were performed for various combinations of six gravimetric moisture contents (0.03, 0.07,
0.10, 0.13, 0.17 and 0.22 kg kg-1), dry bulk densities ranging from 1150 to 1820 kg m-3 and six
depths (0.10, 0.17, 0.22, 0.27, 0.32 and 0.37 m). Draught was calculated from the output of the
finite element analyses. A multiple linear regression analysis was performed on data obtained from
the finite element analyses to establish an equation that relates the dry bulk density to draught,
moisture content and depth:
(1)
where D is draught [kN], w is gravimetric moisture content [kg kg-1], d is cutting depth [m] and
ρd is dry bulk density [kg m-3].
An identical compaction sensor shape to the one used during finite element analysis was designed
and manufactured. It was a subsoiler composed of two parts; the chisel of 0.06 m width, and the
shank of 0.03 m width (Mouazen et al., 2003). This sensor was fixed to a frame, which was mounted
on the three-point hitch of a tractor. An extended octagonal load cell, similar to the load cell
developed by Godwin (1975) was used to measure draught. The electrical system, apart from the
load cell, consisted of several modules: a basic power supply, travel speed sensor, global positioning
system, signal conditioning system, amplifier and data acquisition system. The travel speed was
measured using a doppler radar (Dickey John DJRVSII). The sensor was mounted pointing
backwards to avoid the effects of stubble or grass movement after the measurement frame passed.
The accuracy of the sensor was tested in previous experiments and all errors were smaller than 2.5%.
Position, latitude and longitude, were determined with a Trimble AgGPS132 differential global
positioning system (DGPS). The antenna was mounted just above the sensor. The output signals of
draught, vertical force, moment from the three amplifiers together with the speed sensor signal and
the DGPS information were logged using a Pentium III 800 MHz laptop computer equipped with
a National Instruments DAQ-700 data acquisition card. Using the National Instruments Labview
programming language, custom-built data acquisition software was developed. The experiment was
carried out after harvesting Italian Ryegrass Lolium Multiflorum L.. The sensor was pulled in five
straight lines (I - V in Figure 1) with a constant low speed of 0.9 km h-1.
Draught was measured with the sensor tip at 0.15 m depth. Although, depth was controlled by
means of two wheels, it varied slightly due to unevenness of the soil surface. Therefore, it was
434
Precision Agriculture
3
2
4.
1673
9313
.
73
-
2136
.0
d
w
D
ȡd
+
=
 
 
 
 
 


---

measured manually every 10 m travel distance. Since the manual measurement of depth often
shows overestimation, a 0.02 m correction factor was subtracted from depth measurement. Core
samples were taken at the same positions where depth had been measured (10*10 m grid). One
sample was taken to a depth of 0.12 m from each position to determine the soil dry bulk density
and gravimetric moisture content, by means of oven drying. In order to calculate soil dry bulk
density, the measured values of depth, moisture content and draught were substituted into Eq. (2).
The ARCVIEW GIS 3.1 software was used to generate the different maps of dry bulk density for
a 10*10 m based grid.
Results and discussion
Results showed that the measurement- and model-based dry bulk density ranged from 1340 to 1751
kg m-3 and from 1270 to 1522 kg m-3, respectively. The variations in measured moisture content
ranged between 0.06 and 0.14 kg kg-1, whereas the variation in depth ranged between 0.08 and 0.15
m. A comparison of model-based and measurement-based dry bulk density maps shown in Figure
2 indicates a similar tendency of spatial variation in soil compaction, particularly for positions of
extremely compacted zones. The model-based dry bulk density underestimated the measurement-
based dry bulk density by a mean error of 14%.
Figure 3 shows the normal distribution of the prediction error. A significant bias term of 210 kg
m-3 and standard deviation of 40 kg m-3 were found. The relatively large bias term may be
attributed either to carrying out the field measurement under very dry conditions, considering one
core sample only during measurement of moisture content and dry bulk density and/or model
errors. Although, there is a relatively large bias between the model- and measurement-based dry
bulk density, the spatial distributions of both compactions were similar. Therefore, the methodology
adopted provides the farmer with quickly developed compaction maps that indicate positions of
extreme compacted zones. However, a correction factor of 14% in dry bulk density is advised to
obtain better estimation of the magnitude of soil compaction. By incorporating a correction factor
of 14%, and real-time measurement of moisture content with better control of depth could improve
the magnitude of dry bulk density predicted and spatial distribution of soil compaction.
On the basis of the approach adopted, compaction maps could be developed using the data obtained
from the compaction sensor after combine harvesting. The simultaneous development of the yield
and soil compaction maps might be highly beneficial for the judgement of the effects of soil
Precision Agriculture
435
50 m
136 m
x
y
Direction of movement
I
II
III
IV
V
50 m
136 m
x
y
Direction of movement
I
II
III
IV
V
I
II
III
IV
V
 
 
Figure 1. Sampling and map creation design based on 10*10 m grid.


---

436
Precision Agriculture
Figure 2. Comparison of model-based and measurement-based dry bulk density maps. Top:
Model-based dry bulk density; bottom: Measurement-based dry bulk density.
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
0
100
200
300
400
0
5
10
15
20
25
Precentage [%]
Dry bulk density error [kg m-3] 
0
100
200
300
400
0
5
10
15
20
25
Precentage [%]
Dry bulk density error [kg m-3] 
Figure 3. The normal distribution of the prediction error of dry bulk density.


---

compaction on yield. The compaction maps would be useful for site specific application of selected
tillage systems.
Conclusions
Results indicated that the measurement-based dry bulk density ranged from 1340 to 1751 kg m-3,
whereas the model-based dry bulk density ranged from 1270 to 1522 kg m-3. The model-based dry
bulk density was underestimated by a mean error of 14%. A significant bias term of 210 kg m-3
of dry bulk density and standard deviation of 40 kg m-3 were found. A comparison of measurement-
and model-based dry bulk density maps indicated similar patterns of spatial variation in soil
compaction, particularly with regard to positions of extremely compacted zones. This could provide
the farmer with quickly developed and relatively cheap compaction maps, illustrating clearly the
positions of extreme soil compaction zones. Incorporating a correction factor of 14% with the real-
time measurement of moisture content with a better control of depth might be helpful to improve
the predicted magnitude of dry bulk density and spatial distribution of soil compaction. However,
the methodology adopted in study is applicable in fields with a uniform sandy loam soil.
References
Adamchuk, V. I., Morgan, M. T. and Sumali, H. 2001. Mapping of spatial and vertical variation of
mechanical resistance using a linear pressure model. ASAE Annual International Meeting, Sacramento,
California, USA, Paper No 01-1019.
Castrignano, A., Maiorana, M., Fornaro, F. and Lopez, N. 2001. Mapping spatial and temporal variability of
cone resistance data in an Italian field cropped to durum wheat. Proceedings of the 3rd European
Conference on Precision Agriculture, edited by G. Grenier and S. Blackmore, agro Montpellier,
Montpellier, France, pp. 355-360.
Clark, R. L. 1999. Soil strength variability within fields. Proceedings of the 2nd European Conference on
Precision Agriculture, edited by J.V. Stafford, Sheffield Academic Publishers, Sheffield, UK, pp. 201-210.
Domsch, H. and Wendroth, O. 1997. On-site diagnosis of soil structure for site specific management.
Proceedings of the 1st European Conference on Precision Agriculture, edited by J.V. Stafford, BIOS
Scientific Publishers Ltd, Oxford, UK, pp. 95-101.
Gilbertsson, M. 2001. On-the-go sensors measuring differences in soil parameters - a comparsion between a
conductivity sensor and a draft force sensor. Proceedings of the 3rd European Conference on Precision
Agriculture, edited by G. Grenier and S. Blackmore, agro Montpellier, Montpellier, France, pp. 383-388.
Godwin, R. J. 1975. An extended octagonal ring transducer for use in tillage studies. Journal of Agricultural
Engineering Research 20 347-367.
Liu, W., Upadhyaya, S. K., Kataoka, T. and Shibusawa, S. 1996. Development of a texture/soil compaction
sensor. Proceedings of the 3rd International Conference on Precision Agriculture, edited by P.C. Robert,
R.H. Rust and W.E. Larson, American Society of Agronomy, Crop Science Society of America and Soil
Science Society of America, Wisconsin, USA, pp. 617-630.
McLaughlin, N. B., Lapen, D. R., Topp, G. C., Hayhoe, H. N. and Gregorich, E. G. 2001. Spatial associations
between mouldboard plow draft, management practice, and corn grain yield. Proceedings of the 3rd
European Conference on Precision Agriculture, edited by G. Grenier and S. Blackmore, agro Montpellier,
Montpellier, France, pp. 383-388.
Mouazen, A. M., Ramon, H., and De Baerdemaeker, J. 2003. Modelling compaction from online measurement
of soil properties and sensor draught. Precision Agriculture Journal (due to be published in 4 (2)).
van Bergeijk, J., Goense, D. and Speelman, L. 2001. Soil tillage resistance as a tool to map soil type
differences. Journal of Agricultural Engineering Research 79 371-387.
Precision Agriculture
437
