# Yield Monitoring and Mapping

*Source: Precision Agriculture Basics (Shannon), pages 67-81*

5
Commercially-Available Yield Monitors
Traditionally, crop yield was monitored very 
coarsely utilizing a volume or weight measure-
ment system when the commodity was delivered 
to the buyer. Examples would be a weighed wagon 
or truckload weighed on delivery. Over time, the 
measurement system has transitioned from volume 
to weight, with a yield monitor estimating fl ow of 
the commodity through a harvester, then merg-
ing this information with other sensor data such 
as GPS and moisture to compute yield. The accu-
racy of yield monitor systems that are commercially 
available continues to improve, while the variety of 
commercially available monitoring systems is also 
growing. Currently, commercially available systems 
are available for grains (corn, wheat, oats, soybeans; 
Franzen and Humburg, 2016; Luck and Fulton, 
2014), cott on (Andrade-Sanchez and Haun, 2013) 
and sugarcane (Magalhães and Cerri, 2007). These 
systems estimate yield as the crop is harvested and 
produce information that can be used to produce 
yield maps (Fig. 5.1). For many specialty crops, such 
as peanuts, potatoes, forages, and fruits, yield moni-
toring systems are being built and tested (Vellidis et 
al., 2001).  In addition, it is likely that in the future it 
may be possible to accurately estimate yields using 
J. Fulton, 212 Agricultural Engineering, 590 Woody Hayes Dr., The Ohio State University, Columbus, OH 
43210; E. Hawkins, College of Food, Agricultural, and Environmental Sciences, 2120 Fyffe Road, The 
Ohio State University, Columbus, OH 43210; R. Taylor, Biosystems and Agricultural Engineering, Okla-
homa State University, Stillwater, OK; A. Franzen, South Dakota State University, Agricultural and Biosys-
tems Engineering Dept., Brookings, SD 57007. *Corresponding author (fulton.20@osu.edu)
doi: 10.2134/precisionagbasics.2016.0089
Copyright © 2018. American Society of Agronomy, Crop Science Society of America, and Soil Science 
Society of America, 5585 Guilford Rd. Madison, WI 53711, USA. Precision Agriculture Basics. D.K. 
Shannon, D.E. Clay, and N.R. Kitchen (eds.).
Yield Monitoring and 
Mapping
John Fulton,* Elizabeth Hawkins, Randy Taylor, and Aaron Franzen
Chapter Purpose
Yield monitors provide the ability to not just estimate yield, but to identify the location in the ﬁ eld 
where yield is produced. Yield monitors provide information that is valuable for a multitude of 
management purposes, including estimating the amount of nutrients removed by the harvested 
crop, estimating proﬁ tability, developing management zones, and analyzing impacts of treat-
ments used in on-farm studies. These topics are discussed in associated chapters within this book. 
However, proper yield monitor calibration and maintenance is necessary to ensure that production 
and farm business assessments based on yield data are accurate and reliable. The purpose of this 
chapter is to provide background information on grain and cotton yield monitoring systems, guid-
ance on preparing to harvest a ﬁ eld, techniques to improve accuracy, details of the importance of 
cleaning yield monitor data, identifying potential errors in yield monitor data, and providing guid-
ance on using yield monitor data to improve ﬁ eld understanding.
Published online May 9, 2019


---

64
remote sensing techniques, new sensor technolo-
gies that are based on concepts discovered through 
high-throughput phenotyping research. Plant phe-
notype refers to the wide number of expressed 
traits in a plant. However, the concepts behind high-
throughput phenotyping are beyond the scope of 
this book. The chapter will discuss grain and cotton 
yield monitors with a focus on the types of sensors 
used to estimate yield and the data collected from 
these types of monitoring systems. Many of the 
concepts used in grain and cotton are transferable 
to specialty crop yield monitoring.
Grain Yield Monitors
A yield monitor estimate the mass of the har-
vested grain and assign it to the area from where 
it was harvested. However, the area is not a fixed 
value, and it is dependent on header width, and 
combine speed. The accuracy of the calculated 
yield is dependent on the calibration of the mois-
ture and mass or volume sensors, and accuracy of 
the differential global positioning system receiver 
(DGPS), moisture sensor (Fig. 5.2).
Yield Monitor Components
User Interface (In-cab Display)
The user interface (UI) provides a linkage 
between the farmer and the sensors. In many sit-
uations, the peripheral components are grouped 
together into a working system. The UI is usually 
located in the combine cab and it is used to: i) con-
vert the output from different sensors into data for 
storage, display, and later use; ii) provide the GNSS 
(also called GPS); iii) provide access to external stor-
age devices; iv) provide a display and keyboard 
Fig. 5.1. Yield monitor and yield map (courtesy Ohio State University).
Fig. 5.2. Basic components of a grain yield monitoring system (courtesy of the University of Kentucky). This illustration 
shows some of the standard and basic components required to properly operate a yield monitor system on a grain 
combine. These components will be similar on a cotton harvester, except there will be no moisture sensor. 


---

65
that can be used to monitor and control the devices 
associated with the yield monitor system; and v) 
provide real-time harvest information (Fig, 5.3). 
The user interface stores the collected information, 
and uses this information to calculate the yield esti-
mate. Yield is a function of mass collected over a 
measured area. Thus, the header width is used in 
combination with the speed of the harvester (or dis-
tance traveled based on speed from one yield point 
to the next) to determine area. The mass flow rate 
of the material flowing through the machine dur-
ing this same period is combined with the area and 
moisture content to estimate yield for each point in 
the field (Reese and Carlson, 2017). Accurate predic-
tions require the proper calibration of all sensors.
Differentially Corrected GNSS Receiver 
Information collected by the differentially cor-
rected global satellite navigation system (GNSS or 
DGPS) receivers are used to provide spatial loca-
tions as the harvester travels through the field. 
Differential correction is a technique used to 
improve the accuracy of the estimated locations. 
Differential correction uses a signal from a base 
station with a known location to correct the loca-
tions of the reported values. Typically, the GNSS 
receiver is mounted in the center of the vehicle 
on top of the cab. It is critical that proper machine 
measurements are entered into the user interface 
when prompted for the machine configuration 
offsets so that proper material handling and 
flow delay can be correctly calculated. The GNSS 
receiver can also be used as the ground speed 
sensor. Depending on the type of yield monitor 
installed and the harvester or combine manu-
facturer, it is sometimes easier to obtain ground 
speed from the GNSS. However, ground speed 
can also be obtained from either a radar speed sen-
sor or a wheel counter that may be available on the 
machine. The advantage of GNSS information or 
ground speed radar over a wheel rotation counter 
is that wheel slippage does not influence calcu-
lated speeds. Additional information on GNSS or 
GPS is available in chapter 3 (Stombaugh, 2017).
Mass Flow Sensors
Various methods have been developed to indi-
rectly estimate the mass of the material being 
harvested. The type of yield monitor employed is 
dependent on the type of crop harvested. The two 
main types of mass flow sensors can be characterized 
as those that quantify the impact force or those that 
quantify changes in volume. Impact-style sensors 
are commonly used for grain applications, whereas 
volume sensors are used for cotton. There are other 
types of yield monitors, but most are not available 
commercially. Typically dried grain products can 
take more mechanical handling than can more sen-
sitive, fleshy crops. Thus, an impact plate has little 
to no effect on the quality and condition of grain 
crops under favorable harvest conditions. Since a 
Fig. 5.3. Illustration of an in-cab yield monitor display pro-
viding both instantaneous grain yield plus creating a yield 
map on-the-go. Field summary data including average 
yield and grain moisture along with accumulated amount 
harvested (courtesy of Ohio State University).


---

66
crop such as cotton has so little mass per volume, an 
impact plate does not work very well for estimating 
its yield. An optical style volume sensor is a much 
better choice for a crop such as cotton.
Impact Plates
In many yield monitor systems, the grain weight 
or volume is measured by a mass flow sensor that 
consists of an impact plate positioned near the top 
of the clean grain elevator (Fig. 5.4, 5.5). The sensor 
measures the force generated as grain impacts the 
plate after it is accelerated off of the elevator conveyor 
paddle. That force is a function of the mass and 
velocity of the bulk material as it makes contact with 
the impact plate. Since the geometry of the elevator 
is known or can be measured, the grain velocity can 
be estimated from the elevator speed (measured by 
a sensor on the elevator) and the elevator geometry 
(distance from the top of the elevator, orientation of 
the impact plate and elevator, etc.).
Since yield monitors must translate the impact 
sensor readings into mass estimates, mass flow sen-
sors require regular calibration. Sensor calibration 
should be conducted during harvest preparation 
and different calibrations should be done for differ-
ent crops. Calibration is conducted by harvesting 
and weighing multiple loads of grain, then record-
ing the load weights in the yield monitor in-cab 
display. When calibrating this sensor, it is best to 
select a relatively uniform and level area of the 
field. Each load should contain at least 3000 pounds 
(1360 kg) of grain. In areas producing a 150 bu/acre 
corn crop (9.39 Mg/ha), this requires about 800 feet 
(274 m) of travel with an eight-row head, or 520 feet 
with a 12-row head. In this system, the rows are 30 
inches (76 cm) apart. A good calibration will expose 
the yield monitor to a wide range of yield condi-
tions that may be encountered. Each calibration 
load should represent an individual yield condition 
that will be associated with the mass flow sensor 
data. There are a variety of methods that could be 
used to collect calibration loads that simulate high, 
medium, and low yield conditions, including har-
vesting loads at varying speeds or with full and 
reduced header widths in constant-yield areas.
Calibrating the mass load sensor by collect-
ing harvest loads from high and low-yield areas 
is less desirable and should be avoided. The rec-
ommended number of calibration loads varies 
by manufacturer, but more calibration loads are 
generally better to optimally capture the range of 
conditions likely to be observed in the field. The 
loads should be collected during the same day and 
with weather conditions as uniform as possible. 
Details for several different calibration methods 
are provided by Franzen and Humburg (2016).
Measuring Volume with a Photoelectric Sensor
A photoelectric sensor estimates the volume of 
product that passes through a light beam. These 
sensors have two main components: a light emit-
ter and a light sensor. The emitter and sensor are 
mounted on opposite sides of the ducts or eleva-
tor that direct the product flow. The ratio of time 
that the light beam is broken versus unobstructed 
is related to the volume of the product. The light 
beam is interrupted when the harvested prod-
uct passes through the path between the emitter 
and the sensor. The timing of these interruptions 
Fig. 5.4. Typical installation of an impact sensor in 
the clean grain elevator housing (courtesy of the Uni-
versity of Kentucky).
Fig. 5.5. Example impact style grain mass flow sensor 
(courtesy of AgLeader).


---

67
provides a method for determining the volumet-
ric flow of the product. On a grain combine, the 
photoelectric sensor measures the volume of grain 
contained on each paddle of the clean grain eleva-
tor (Fig. 5.6). On a cotton harvester, the sensor is 
located on the conveyance duct before the cotton 
passes into the basket on the harvester. On a grain 
combine, one drawback to optical volume sensors 
is that operation of the combine on a sloped por-
tion of the field causes grain to shift to one side or 
the other on the elevator paddle.
Using Microwave, Radiation, and Gamma (g) 
Rays to Estimate Volume
Microwave and radiation sensors work simi-
larly to a photoelectric sensor except that instead 
of a light source, they utilize microwaves and a g 
source, respectively. The microwave sensors are uti-
lized on John Deere cotton harvesters. This sensor 
is located on the cotton conveyance duct just behind 
the cab. The microwave mass-flow sensors transmit 
beams of microwave energy which illuminate the 
stream of flowing cotton, which is in turn detected 
by the same sensors. These sensors require a poly 
or plastic type of duct because metal would disrupt 
the microwaves. The amount of microwaves that 
are reflected back to the sensor increase with the 
amount of cotton that is passing through the duct.
Radiation sensors require a detector placed 
opposite of a radiation source (commonly g-ray) in 
a similar fashion to the optical sensor. The detec-
tor measures the attenuation of the radiation as 
grain flows between the source and detector. The 
presence of grain between the source and detector 
attenuates or diminishes the amplitude of the radia-
tion as it propagated from the source to the detector, 
providing a mass flow estimate. This attenuation 
is a stable function that correlates well with mass 
flow and it is independent of moisture content. Cur-
rently, the United States prohibits the use of these 
sensors due to the use of a radioactive source.
Volumetric-flow Sensing Alternatives
Volumetric flow can also be measured using a pad-
dle wheel grain flow sensor. While this method has 
not been incorporated into any of the commercially 
available combines in the United States, it provides 
viable options for measuring grain flow. Paddle 
wheel grain flow sensors are typically mounted at 
the base of the loading auger tank. They work by 
rotating at a controlled speed. For example, when the 
region between two adjacent paddles becomes filled, 
they rotate to expose the region between the next 
two adjacent paddles. The volume between adjacent 
paddles must be a known quantity, where total vol-
ume is the volume between paddles multiplied by 
the number of paddle revolutions. Grain volume is 
then determined by recording the number of paddle 
wheel revolutions.
Fig. 5.6. Illustration of the Precision Planting YieldSense 
grain property tool that measures and adjust for varia-
tions in varying properties (e.g., test weight) on-the-go.


---

68
Grain Moisture Sensor
Since most grain crops are sold on the wet 
basis, accurate estimation of grain moisture is 
important for accurately estimating grain yield. 
Equations and example calculations are available 
in Reese and Carlson (2017).
Step-by-step directions for measuring grain and 
hay moisture contents using sensors, ovens, and 
microwaves are available in Anderson and Grant 
(1993). For accurate estimates, product specific pro-
tocols should be followed. Anderson and Grant 
(1993) report that: i) different protocols must be fol-
lowed for different grains; ii) oven drying requires 
one to three days; and iii) calibrated grain moisture 
sensors should provide acceptable accuracy levels 
if protocols are followed.
Grain moisture content is generally calculated 
based on the dielectric properties of the harvested 
grain. The dielectric properties are related to the 
grain’s ability to store energy in an electrical field, 
which is directly related to grain moisture content. 
The sensors are often referred to as capacitance-based 
moisture sensors since capacitors also store energy in 
an electric field. The dielectric constant is measured 
using a calibrated capacitance sensor, from which the 
grain moisture content is calculated using known 
relationships. It should be noted that temperature has 
a direct effect on moisture sensing and therefore it 
must be measured in addition to the dielectric con-
stant. In most cases, a thermocouple is integrated into 
the capacitance moisture measuring device to mea-
sure grain temperature and compensate for grain 
temperature changes during harvest. The dielectric 
constant is a ratio of the capacitance of the material 
between two plates to that of the capacitance of air 
between two plates. Capacitance is determined by 
measuring the phase shift of an applied AC voltage 
and the current flow into the material between the 
two plates.
Most moisture sensing devices are placed either 
in the clean grain auger (fountain augers) or on the 
side of the clean grain elevator (Fig. 5.7). The most 
desirable location for the moisture sensor is on the 
side of the clean grain elevator due to mounting 
ease, easier access for maintenance, and the limited 
grain flow through the device since this configu-
ration only samples out of the elevator rather than 
measuring the entire grain stream (Fig. 5.8). Sensor 
mounting on the fountain auger requires removal 
of a portion of flighting and capacitance is mea-
sured between a fin and the auger tube.
To calibrate the moisture sensor, 4 to 6 samples 
of grain are collected from the hopper. These sam-
ples can be stored in a five-quart pail or large coffee 
can. The moisture content of these samples should 
be determined with a calibrated moisture meter. 
Enter the average of this moisture content value 
into the yield monitor display prior to entering the 
load weight for the calibration load.
Fig. 5.7. Illustration of a side Mounted Moisture Sensor for 
a grain combine (courtesy of the University of Kentucky).
Fig. 5.8. Example side mounted grain moisture sensor.


---

69
Fan Speed Sensor
On some harvesters such as cotton pickers, a fan 
speed sensor is also included in the yield monitor-
ing system. This sensor measures air speed through 
the duct. Data from this sensor improve the material 
flow rate calculations and help account for higher 
and lower volumes of material moving through 
the conveyance duct. Simply, this sensor becomes 
important to (e.g., cotton bolls) calculate the velocity 
of the material as it passes by the yield sensors.
Elevator Speed Sensor
The elevator speed is determined using a simple 
magnetic sensor on one of the separator shafts on the 
clean grain elevator. This sensor generates a square 
wave with a frequency that is proportional to the 
speed at which a ferrous block passes the magnetic 
pick-up. The clean grain elevator speed is utilized in 
some yield monitoring systems as part of the mass 
flow rate calibration. By monitoring the speed of a 
shaft directly coupled to the elevator drive, a simple 
ratio can be used to determine the frequency of the 
paddles passing the impact plate and it can be used 
for mass flow rate signal conditioning.
Header Position
Most yield monitoring systems use the position of 
the header (i.e., “down” during harvesting operations 
and “up” when turning) as the means to start and 
stop data collection. This is accomplished by adding a 
potentiometer or electronic switch to the feeder hous-
ing or header of the harvester, or by sensing activation 
of the header height control switch at the operator sta-
tion. A header position switch is critical because it tells 
the user interface to either collect or to not collect data. 
This sensor, in collaboration with a properly set start 
and stop delay, can reduce the collection of zero “yield 
data” points from being incorporated into the yield 
map for areas already harvested or no-crop areas. If 
the zero values were not removed during data clean-
ing, the inclusion of the zero yield points would reduce 
the average yield for the field. The additional area trav-
eled while the header is erroneously in the “down” 
position increases the estimated harvest area, which in 
turn reduces the yield estimate.
Yield Monitor Data Formats
When planning to use a yield monitor it is 
important to consider how the data will be stored 
and processed. Different yield monitor systems use 
different formats for storing the data. For example, 
Ag Leader may store the data using a .yld file for-
mat, whereas John Deere may use a .gsd format. 
Different formats may have different software 
requirements. Information on the different formats 
is available in Hawkins et al. (2017) and Fulton and 
Port (2018).
Yield Monitor Data
Once a yield monitor has been properly installed 
and calibrated, it allows producers to observe many 
parameters “on the go” during harvest. Instanta-
neous yield, average yield, mass flow rate through 
the combine, area harvested, and moisture content 
can all be displayed on the monitor with the touch 
of a button. Yield monitors also store a summary of 
this data for each load and field. These data sum-
maries can be downloaded via USB flash drive and 
transferred to an office computer. The exported 
summary files can be opened in spreadsheets for 
further data analysis. When the yield monitor is 
linked to a DGPS receiver, geographically refer-
enced data is available for download to the office 
computer. This data can be expanded and exported 
to several software packages.
The nature of the data recorded by the yield mon-
itor and how these data are related to the sensors 
should be considered. The following “Advanced” 
export data format is nearly universal:
ddd.dddddd,dd.dddddd,mm.mm,ttttttttt,n,lll,
www,cc.c,kk,ppppp,ssssss,Fnn:bbbbbbbb,Ln:b
bbbbbbb,ggggggggggg,sss, ppp,aaaa
where:
ddd.dddddd = longitude (degrees, + East and- 
West)
dd.dddddd = latitude (degrees, + North and- 
South)
mm.mm = grain mass flow (pounds per sec-
ond)
ttttttttt = GPS time (seconds)
n = cycle period (seconds)
lll = distance traveled in cycle period (inches)
www = effective swath width (inches)
cc.c = moisture content (percent wet basis)
kk = status (bits 0 thru 4- header down)
ppppp = pass number


---

70
ssssss = yield monitor serial number
Fnn:bbbbbbbb = field ID (number and name)
Lnn.bbbbbbbb = load ID (number and name)
ggggggggggg = grain type
sss = GPS status
ppp = positional dilution of precision (PDOP)
aaaa = altitude (feet)
A typical exported data string might look as follows:
-95.478086,40.270372,13.60,1445876045,1,77,420, 
9.3,33,3,212959,”F0:901”,”L0:CLARK”,”SOYBE
ANS”,7,0,872.5
It is obvious from the character string that soy-
beans is the grain being harvested in field 901 and 
that the operator has chosen “Clark” as a load ID. 
Not as obvious is the yield in bushels per acre. As 
one looks at the character string, it can be deter-
mined that 13.60 pounds (6.17 kg) of soybeans at a 
moisture content of 9.3% was harvested as the com-
bine traveled 77 inches in a one-second cycle (7.05 
km/hour). The effective combine header width was 
set by the operator at 420 inches (35 feet, 10.7 m). To 
arrive at the marketable yield in bushels per acre for 
this 1-s cycle, the mass flow rate of grain at a par-
ticular moisture content must be corrected to reflect 
marketable bushels. To accomplish this, the wet 
mass flow value must be multiplied by a ratio of 
moisture content differences,
mmarket = 100% – MCharvest ×mharvest
         100%– MCmarket
where mmarket is the corrected mass flow rate of 
grain in lb s-1, mharvest is the mass flow of moist grain 
at a moisture content of MCharvest (%). MCmarket rep-
resents the moisture content used as a basis for 
marketing, i.e., 13.0% for soybeans. Sample calcula-
tions are available in Reese and Carlson (2017).
14.13 lb/s = 100
9 3
100
13 0
%
. %
%
. % × 13.60 lb/s
Next, determine the yield on a per acre basis. 
To accomplish this, the corrected mass flow rate is 
multiplied by the data logging interval and then 
divided by the area harvested during the logging 
interval. The form of this calculation is:
Y m
t
d
w
market
sample
grain
 
 
r
where Y is the corrected yield (bushels per acre), 
tsample is the data logging interval (seconds), d is dis-
tance traveled in the data logging period (inches), w 
is the effective width of the combine header (inches), 
and rgrain is the mass density of a particular grain 
(pounds per bushel). Typical mass densities used for 
conversion from mass or weight to the volumetric 
measure of bushels and to marketable moisture are 
shown in Table 5.1. Substituting in the appropriate 
numbers and conversion factors results in:
45 7
14 13
77
1
.
.
bu/acre = 
 lb/s  1s
 in  420 in  60 lb/bu  44
1
43560
1
2
2
2
 in
ft
 
ft
acre
Thus, for the previously exported yield data string, 
the average marketable yield for this logging interval 
is 45.7 bushels per acre. The reported yield has been 
corrected to a marketable volume of grain per acre.
Cotton Yield Monitors
The two primary types of sensors used in cotton 
yield monitors are optical and microwave. Each 
of these systems work similarly with the primary 
difference being the type of energy (e.g., optical 
versus low-energy microwave) used to measure 
the amount of cotton flowing through the duct-
work on a cotton picker. Components of the yield 
monitor will include at minimum:
1. GNSS receiver using differential correction 
(which was previously was called a GPS receiv-
er),
2. In-cab display,
3. Header height sensor,
4. Ground speed sensor if not using the GNSS for 
speed measurements, and
5. Flow sensor mounted on the duct.
Table 5.1. The weight (e.g. test weight) and moisture con-
tent of a standard bushel of different grain crops.
Crop
Weight
Specified 
Moisture 
Content 
Weight at 
0% moisture 
content
lb/bu
%
lb
Corn
56
15.5
47.32
Soybean
60
13.0
52.20
Wheat
60
13.5
51.90
Barley
48
14.5
41.04
Oat
32
14.0
27.52
Rye
56
14.0
48.16


---

71
The combination of these components allows 
yield estimates to be computed and reported as 
pounds per acre (weight per area) of seed cotton 
(e.g., cotton bolls without seeds removed). Addi-
tional calculations of cotton yield include lint yield 
in pounds per acre computed by determining the 
turnout percentage (percent lint remaining once 
after the cotton seeds have been removed during 
the ginning process). Turnout percentage is a con-
stant value inputted into the in-cab display setup 
and a value typically between 38% and 42%. The 
operator has the ability to manually adjust the 
turnout percentage via the in-cab display based on 
understanding the cotton variety and ginning pro-
cess. Further, some farmers and their consultants 
prefer yield to be computed as bales per acre rep-
resenting the number of ginned bales of lint cotton 
per acre. Nominally, a bale of lint cotton weighs 
480 lb (218 kg), but again, the operator can adjust 
accordingly within the display to the local bale 
weight for his operation.
Similar to other harvesters, cotton pickers manu-
factured for the North American market have yield 
monitoring technology embedded into them (Fig. 5.9, 
Fig. 5.9. Sensors used to measure yield on a cotton picker 
(Markinos et al., 2005).
Fig. 5.10. Illustration of an optical sensor array mea-
suring cotton within the duct carrying cotton from the 
spindles to the basket. The output or detection of cotton 
is converted to a yield estimate (Markinos et al., 2005).
Fig. 5.11. Illustration of microwave technology measuring 
cotton in the plastic duct work carrying cotton from the 
spindles to the basket (courtesy of John Deere).
Video 5.1. How does a cotton yield monitoring system work?
http://bit.ly/cotton-yield-monitoring
Video 5.2. How do cotton yield maps aid in making decisions? 
http://bit.ly/cotton-yield-maps


---

72
5.10, 5.11). As an example, all John Deere Cotton Picker 
and/or Baler models come equipped with yield moni-
toring capabilities. Cotton yield monitoring systems 
require calibration that involves harvesting a basket 
of cotton, weighing it, and then inputting this data 
into the in-cab display. Flow rate and type of plant 
cultivar needs to be considered during calibration.
Preparing to Harvest a Field
To minimize errors with a grain yield monitor col-
lection system, the following steps are recommended:
1. Inspect your clean grain elevator chain for 
wear and make sure the mass flow sensor and 
associated impact plate are in good shape and 
clean,
2. Inspect all wiring harnesses for any wear or 
damage. If needed, securely attach any loose wir-
ing to prevent damage,
3. Clean and inspect the moisture sensor,
4. Check the yield monitor display for any errors and 
wires for rodent damage. Check the data card and pre-
load fields names and hybrids,
5. Check for any firmware updates for various 
components including the in-cab display,
6. Review the owner’s manual as a refresh on 
operation and calibration, and
7. Calibrate the sensors.
Variables that Influence Yield Estimates
• Crop type (e.g., corn, soybean, wheat, etc.)
• Grain moisture
• Grain density and/or test weight
• Harvester roll and pitch (gyro or other 
inertial sensors)
• Calibration (two-point versus multi-
point versus automated calibration pro-
vided by a few current systems). Figure 
Fig. 5.12. Mass flow sensor response is nonlinear with the 
illustration showing the difference between a two-point 
and multi-point calibration procedure (courtesy of Luck 
and Fulton, 2014).
Video 5.3. Pre-harvest equipment check.
http://bit.ly/pre-harvest-equipment
Video 5.4. Calibration and harvesting system check.
http://bit.ly/calibration-and-harvesting


---

73
5.12 shows the impact of using a two-point 
calibration approach when compared to a 
multiple point calibration technique. In the 
two-point calibration, the mass flow can 
be overestimated at the points between 
the calibration values. This problem can 
be avoided by including multiple points 
in the calibration curve. Multiple point 
calibration requires additional points with 
different flow rates. The advantage of 
multiple point calibration is improved ac-
curacy and the disadvantage is increased 
time required to conduct the calibration.
Cleaning Yield Monitor Data
Yield monitors create files containing large amounts 
of spatial information including, the type of monitor, 
longitude, latitude, field name, object ID, Track, Swath 
Width, Distance, Elevation, Header Switch Status, 
GPS Differential Status, Time, Y and X Offset, Mate-
rial Flow rate, harvester speed, productivity (acre/hr), 
grain moisture content, type of crop harvested, and 
date. As described earlier this data is compiled to pro-
duce a yield map. However, prior to the use of the data, 
the erroneous data must be removed. Erroneous data 
is collected when the combine slows down or speeds 
up, as well as in the end rows. For example, if 10 bush-
els of grain moves from the grain auger trough by the 
clean grain elevator, and the combine covers 0.1 acre, 
then the yield is 100 bu/acre. However, if the same 
grain is transferred but the combine slows down and 
only covers 0.005 acres, then the calculated yield is 
2000 bu/acre. The 2000 bu/acre is not correct and needs 
to be removed from the data sets. This process is often 
referred to as cleaning. One of the problems with yield 
monitor data is that the actual and estimated values 
may not match due to one or multiple error sources 
not being accounted for. An example of this problem, 
shown in Fig. 5.13, is the time delay required for grain 
to move from the header to the mass flow sensor, as 
well as the time required for the threshing unit to 
clean grain harvested at the end of a field pass. Step-
by-step examples for cleaning yield monitor data is 
available in Khosla and Flynn (2008). Cleaning of yield 
data to remove or correctly adjust yield estimates is 
critical especially if using these data within field ana-
lytical tools and prescriptive agriculture processes as 
described in Luck and Fulton (2015)
Improving Accuracy of Yield  
Monitor Data
The following provides protocols for improving 
yield data estimates. This list is not fully compre-
hensive but does highlight common causes of 
yield estimate errors.
1. Using old calibration data: Systematic errors 
are produced by using old calibration data. With 
time, calibrations can change due to machine 
wear or sensor output drift. To minimize these er-
Fig. 5.13. Actual and measured yield data collected from a field.
Video 5.5. Poor yield data = poor decisions.
http://bit.ly/poor-yield-data
Video 5.6. Post-harvest yield data cleaning.
http://bit.ly/post-harvest-yield


---

74
rors, routine calibration is recommended.
2. Calibration loads do not span the flow rates: 
When calibrating the yield monitor system, it is 
important to calibrate the system for the full range 
of expected values.
3. Poor calibration of the moisture, temperature, 
and speed sensors: Poor calibration of these sen-
sors results in incorrect estimates. Accurate esti-
mates require a properly calibrated temperature 
sensor. If the ground speed estimates are not cor-
rect, the reported values may be inaccurate.
4. Inaccurate setting of the number of rows. The opera-
tor must correctly identify the swath width of the com-
bine. Not identifying the swatch width correctly results 
in areas where yield estimates may appear either too 
low or too high.
5. Sudden Ground speed changes: Rapid changes 
in the combine speed can result in erroneous yield 
estimates. In areas where the speed is increasing 
yields will be underestimated, while yields will be 
overestimated in areas where speeds are decreasing,
6. Wear of the flighting in the clean grain eleva-
tor: As the flighting wears, the ejection speed of the 
grain leaving the elevator declines, which reduc-
es the estimated yields. Recalibration of the mass 
flow sensor reduces this error. If the auger flight-
ing is replaced, recalibrate the mass flow sensor.
7. Changing speed setting on the clean grain el-
evator: If the speed settings on the clean 
grain elevator are changed, it is important 
to recalibrate the mass flow sensor.
8. Buildup of plant residue or other debris 
on the sensor plate: With operation, there is 
often a buildup of residue or debris on the 
sensor plate. This can result in overestima-
tion of yield. This problem can be reduced 
by recalibration, and it is often greater in soy-
beans than corn. Additional information for 
avoiding errors in during harvest are avail-
able in Luck and Fulton (2014).
Using and Understanding Yield  
Monitor Data
Every field contains variability that can-
not be changed and variability that must 
be managed (Kitchen and Clay, 2017). Geo-
graphic information systems (GIS) can be 
used to identify the linkages between dif-
ferent landscape positions and crop yield (Braise, 
2017). For example, landscape position and ter-
rain characteristics cannot be changed, whereas 
the seeding rate at the different positions can be 
changed (Fig. 5.14). In many situations, the yield 
limiting factors are linked. For example, water 
stress or poor drainage can result in yield losses 
due to nutrient deficiency or increased insect pre-
dation (Hansen et al., 2013). Based on yield monitor 
data, the farm manager has the opportunity to 
implement precision treatments that will enhance 
yields and profitability in these areas.
Yield monitor data can be used for many dif-
ferent applications including diagnosing crop 
production problems, assessing the effectiveness 
of a wide range of inputs, selecting varieties or 
hybrids, conducting on-farm studies, conducting 
Fig. 5.14. A yield map superimposed on an elevation map. The 
low maize yields in the summit/shoulder positions cannot be elim-
inated, but the magnitude of the differences can be reduced 
(Courtesy South Dakota State University).
Video 5.7. Why does yield mapping need special attention? 
http://bit.ly/yield-mapping-attention


---

75
profitability assessments, and identifying man-
agement zones (Clay et al., 2017; Kyveryga, 2017). 
However, a yield monitor map only provides infor-
mation about yield, and the map itself cannot 
identify the yield impacting factors. The power of 
the yield map is obtained by combining multiple 
types of data together. For example, by combing a 
yield map with a scouting map, or by superimpos-
ing a yield map on an elevation map. For the field 
shown in Fig. 5.14, subsequent research showed that 
yields were reduced by water stress in the upland 
location (Mishra et al., 2008). In a different study, 
Hansen et al. (2013) combined gene expression 
with yield and elevation maps. This work showed 
that, in response to increasing water stress, maize 
downregulated nutrient uptake and the ability of 
the plant to respond to pests.
When using yield monitor and associated data 
layers you are trying to make decisions into the 
future by looking backward. This requires that 
the data be archived in a safe location. Informa-
tion on data management is available in Fulton 
and Port (2018). It is also important to recognize 
that the order in which data is collected is poten-
tially valuable, as the harvester moves sequentially 
across the field. Lines of yield data that are adjacent 
or nearby in the collected sequence of data points 
can be used to further correct or clean the data set. 
For this reason, it is best to retain all of the data 
for future analysis, even if erroneous or anomalous 
points are removed during cleaning.
Displaying Data
Printing yield maps can be a first step to evaluat-
ing field production and spatial variability within 
a field for the year. Making notes about production 
factors influencing yield is important and should 
be considered during the post-harvest analysis. 
For example, did the pesticides work, was enough 
fertilizer applied, and was an appropriate cultivar 
planted. A positive aspect about diagnosing crop 
production problems with yield maps is that it 
can be used to quickly document trends and iden-
tify ways to improve management practices in the 
future. Some companies provide previous yield 
and profitability maps as tools for improving pre-
scriptions for the upcoming growing season. These 
types of digital tools help combine production and 
business information together.
These maps are created with geographic infor-
mation systems (GIS) and farm management 
information software (FMIS). However, the impor-
tant item to keep in mind is that maps are visual 
representations of numbers. Thus we must con-
sider the limitations of visualizing data. This 
includes the appropriate range values, the num-
ber of ranges, and color scheme. The range values 
should be based on agronomic principle and man-
agement style. The number of ranges and range 
values will determine how the variability appears 
in a map. Generally, five to seven ranges are all that 
can be visually discerned. Fewer ranges make it 
difficult to visualize existing variability. Range val-
ues can be set using multiple methods, including:
• Equal Points
• Natural Break
• Even Intervals
• Predefined Crop
• Standard Deviation
• Percent of Average
Each method has its merits, but the practitio-
ner must decide the best way to display data that 
will assist decision-making. For example, if a 
manager would not make a change for less than 
10 bushels per acre (0.626 Mg/ha), then it makes 
no sense to create yield ranges less than that. The 
last item to consider in making maps is the color 
scheme. While every person may have preferences, 
a popular scheme is green-yellow-red with green 
representing high yield and red as low. Again, the 
color selection will determine what is visualized 
and interpreted from a yield map. Braise (2017) 
provides additional information about creating 
maps with GIS.
Creating Nutrient Removal Maps
While it may be somewhat challenging, yield 
data can be used to estimate nutrient removal (Clay 
et al., 2016, 2017). Every pound of grain removed 
contains nutrients such as nitrogen, phospho-
rus, potassium and micronutrients. Though the 
exact levels of these nutrients in the grain may 
be unknown, they can be estimated. Using yield 
monitor data and estimates of nutrient levels in the 
grain, one can create nutrient removal maps. These 
in turn can become a component of a variable-rate 
fertilizer recommendation. The use of nutrient 
removal maps is becoming common practice by 
precision service providers.


---

76
Creating Management Zones
In precision farming, a management zone is 
a sub-field area that expresses a relatively homo-
geneous combination of yield limiting factors. 
Management zones can be based on data collected 
by a yield monitor (Clay et al., 2017). The manage-
ment zone concept can be used for a wide variety of 
problems including selecting hybrids or varieties, 
determining seeding rates, and building treatment 
maps for nutrient and pest problems. Different 
problems (e.g., fertility, weeds, diseases or insect 
infestations) may require different management 
zones. An example for converting yield monitor 
data into management zones is outlined by Clay 
et al. (2017). However, management zone develop-
ment can be local in nature so data layers including 
yield maps should be evaluated to create zones that 
are applicable to a production area. Profit maps can 
also be created based on annual yield maps depict-
ing areas of profit or less across a field. Conducting 
a multi-year analysis can identify parts of a field or 
the fields on whole that lose money with current 
practices. Once identified, alternative management 
can be considered in these areas to turn them from 
loss to profit. Information for calculating the cost of 
production is available in Fausti and Wang (2017).
Data Storage
There are certainly many options for creating 
and storing digital data. Archiving and backing up 
yield monitor data is an important best management 
practice for data management. Cloud storage is com-
mon to help organize and store yield monitor data. 
It is recommended to store and backup a copy of the 
display data (e.g., data directly from the display) plac-
ing in a folder that indicated year and type of data so 
easily accessible in the future. This backup become 
important as one uses different precision agriculture 
services since most prefer starting with yield data 
directly from the monitor and not data that has been 
processed through a GIS and FMIS package. This 
represents a key best management practice for farm 
data. Additional information on data management 
and digital agriculture is available in Chapter 10.
Summary
Yield monitors are a critical component of precision 
management. The types and capacity of these sys-
tems increase manually. Accurate yield monitor data 
requires the maintenance and calibration of the com-
ponent parts. Data collected from yield monitors can 
be used for a wide variety of purposes, including cre-
ating management zones and nutrient removal maps. 
Acknowledgments
This chapter was developed with partial funding 
support from the USDA-AFRI Higher Education grant 
(2014-04572).
Study Questions
1. What sensors need to be calibrated when pre-
paring to harvest a field?
2. What factors influence calibration constants?
3. You harvest a 50,000 lb of corn from a field containing 
at 22% moisture. How many pounds and bushels of corn 
do you have at 15.5% moisture?
4. What will happen to the yield monitor data 
when the combine slows down? What happens 
when the combine speeds up?
5. Why does yield monitor data need to be cleaned?
References
Anderson, B., and R. Grant. 1993. G93-1168 Moisture 
testing of grain, hay, and silage. Extension paper 
1312. University of Nebraska, Lincoln, NE. 
Andrade-Sanchex, P., and J.T. Haun. 2013. Yield mon-
itoring technology for irrigated cotton and grains 
in Arizona: Hardware and software solutions. AX 
1596. University of Arizona, Tucson, AZ. 
Braise, T. 2017. Chapter 4: Geographic information sys-
tems (GIS). In: K. Shannon and D.E. Clay, editors, 
Precision agriculture basics. ASA, Madison, WI. 
Clay, D.E., G. Reicks, J. Chang, T. Kharel, and S.A.H. 
Bruggeman. 2016. Assessing a fertilizer program: 
Short and long-term approaches. In: A. Chatterjee 
and D. Clay, editors, Soil fertility management in 
agroecosystems. ASA, CSSA, SSSA, Madison, WI. 
Clay, D.E., N.R. Kitchen, E. Byamukama, and S. Brug-
geman. 2017. Chapter 7: Calculations supporting 
management zones. In: D.E. Clay, S.A. Clay, and S. 
Bruggeman, editors, Practical mathematics for pre-
cision farming. ASA. CSSA, SSSA, Madison, WI. 
Clay, D.E., T.A. Brase, and G. Reicks. 2017. Mathemat-
ics of latitude and longitude. In: D.E. Clay, S.A. 
Clay, and S.A. Bruggeman, editors, Practical math-
ematics for precision farming. ASA, CSSA, SSSA, 
Madison, WI.
Hansen, S., S.A. Clay, D.E. Clay, C.G. Carlson, G. 
Reicks, J. Jarachi, and D. Horvath. 2013. Land-


---

77
scape features impacts on soil available water, 
corn biomass, and gene expression during the 
late vegetative growth stage. Plant Genome 6:1–9. 
doi:10.3835/plantgenome2012.11.0029
Hawkins, E., J. Fulton, and K. Port. 2017. Tips for cali-
brating grain yield monitors-maximizing value of 
your yield data. ANR-81. Ohio State University, 
Columbus, OH.
Fausti, S., and T. Wang. 2017. Cost of crop production. 
Chapter 12. In: D.E. Clay, S.A. Clay, and S. Brug-
geman, editors, Practical mathematics for preci-
sion farming. ASA, Madison, WI.
Franzen, A., and D. Humburg. 2016. Chapter 50: 
Calibrating yield monitors. In: D.E. Clay, C.G. 
Carlson, S.A. Clay, and E. Byamukama, editors, 
iGROW corn: Best management practices. South 
Dakota State University, Brookings, SD. 
Fulton, J., and K. Port. 2018. Chapter 10: Precision ag-
ricultural data management. In: K. Shannon and 
D.E. Clay, editors, Precision agriculture basics. 
ASA, CSSA, SSSA, Madison, WI. 
Luck, J., and J. Fulton. 2014. Best management practices 
for collecting accurate yield data and avoiding er-
rors during harvest. EC2004. Univ. Nebraska Exten-
sion. Lincoln, NE. http://extensionpublications.unl.
edu/assets/pdf/ec2004.pdf (verified 28 Nov. 2017) 
Luck, J.P., and J.P. Fulton. 2015. Improving yield map qual-
ity by reducing errors through yield data post process-
ing. EC 5005. University of Nebraska, Lincoln, NE. 
Khosla, R., and B. Flynn. 2008. Understanding and 
cleaning yield monitor data. In: S. Logsdon, D.E. 
Clay, D. Moore, and T. Tsegaye, editors, Soil science: 
Step-by-step field analysis. SSSA, Madison, WI. 
Kitchen, N., and S.A. Clay. 2017. Understanding and 
identifying variability. In: K. Shannon, D.E. Clay, 
and N. Kitchen, editors. Precision agriculture 
basics. ASA, Madison, WI. 
Kyveryga, P. 2017. On-farm trials. In: K. Shannon, 
D.E. Clay and N. Kitchen, editors. Precision agri-
culture basics. ASA, Madison WI. 
Magalhães, P.S.G., and D.G.P. Cerri. 2007. Yield moni-
toring of sugar cane. Biosystems Eng. 96(1):1–6. 
doi:10.1016/j.biosystemseng.2006.10.002
Markinos, A.T., T.A. Gemtos, D. Pateras, L. Toulios, G. 
Zerva, and M. Papaeconomou. 2005. The influ-
ence of cotton variety in the calibration factor of a 
cotton yield monitor. Oper. Res. 5(1):165–176.
Mishra, U., D.E. Clay, T. Trooien, K. Dalsted, 
D.D. Malo, and C.G. Carlson. 2008. Assess-
ing the value of using a remote sensing based 
evaportranspiration map in site-specific 
management. J. Plant Nutr. 31:1188–1202. 
doi:10.1080/01904160802134491
Reese, C.L., and C.G. Carlson. 2017. Understanding 
grain moisture percentages and nutrient contents 
for precision grain management In: D.E. Clay, 
S.A. Clay, and S. Bruggeman, Practical math-
ematics for precision farming. ASA, CSSA, SSSA, 
Madison, WI. doi:10.2134/practicalmath2017.0030
Stombaugh, T. 2017. Chapter 3: Satellite-based posi-
tioning system for precision agriculture. K. Shan-
non, D.E. Clay, and N. Kitchen, editors, Precision 
agriculture basics. ASA, Madison, WI. 
Vellidis, G., C.B. Perry, J.S. Durrence, D.L. Thomas, 
R.W. Hill, C.K. Kvien, T.K. Hamrita, and G. Rains. 
2001. The peanut yield monitoring system. Trans. 
ASAE 44:775–785. 
