# Satellite-based Positioning Systems for Precision Agriculture

*Source: Precision Agriculture Basics (Shannon), pages 30-40*

3
Creating the Global Navigation 
Satellite Systems (GNSS)
The Global Positioning System (GPS), when it 
became fully functional in the early 1990s, was imme-
diately adopted in agriculture because it had suffi  cient 
accuracy and the hardware could be completely con-
tained on a mobile vehicle. A plethora of machine 
technologies were quickly developed to utilize GPS 
technology for spatial management and machine con-
trol. As these machine technologies advanced from 
basic mapping to precision machine guidance and 
control, the need for greater accuracy increased.
As the precision of these positioning systems 
improved in response to consumer demand, the 
industry had to understand and address issues related 
to the diff erence between relative and absolute accu-
racy of the position information. In applications such 
as basic guidance technology in a single fi eld opera-
tion, accuracy relative to earlier collected points was 
suffi  cient to realize the benefi ts of the technology. 
However, as applications emerged requiring precision 
between multiple machines and receivers, absolute 
accuracy measured against a fi xed coordinate refer-
ence was needed. These emerging needs have led to 
University of kentucky, Biosystems and Agricultural Engineering Department, 128 Barnhart Building, 
Lexington, kY 40546-0276. *Corresponding author (tim.stombaugh@uky.edu)
doi:10.2134/precisionagbasics.2017.0036
Copyright © 2018. American Society of Agronomy, Crop Science Society of America, and Soil Science 
Society of America, 5585 Guilford Rd. Madison, WI 53711, USA. Precision Agriculture Basics. D.k. 
Shannon, D.E. Clay, and N.R. kitchen, (eds.).
Satellite-based 
Positioning Systems for 
Precision Agriculture
timothy Stombaugh*
Chapter Purpose
Global Navigation Satellite System (GNSS), which includes the global positioning system (GPS), is a 
core enabling Precision Agriculture technology used to indicate real-time position of a vehicle as it 
moves across a ﬁ eld. over the years, many different positioning technologies have been developed 
including placing mechanical furrow followers on vehicles, using dead reckoning, burying cables 
across a ﬁ eld, and placing radio frequency transponders at various locations around a ﬁ eld (Heraud 
and lange, 2009). However, many of these technologies lacked the accuracy necessary for common 
ﬁ eld applications, and were impractical because they required either extensive installation of perma-
nent equipment or systematic transfer of stationary equipment from one ﬁ eld to another. Gnss helps 
farmers overcome these limitations. in this chapter, readers are provided with a basic description of 
how GNSS technology works, the fundamental operating principles, common sources of error, and 
how different levels of accuracy are achieved through differential corrections.
Published online May 9, 2019


---

26
the development of a vast array of positioning devices 
with a wide variety of accuracy capabilities.
GPS is Part of GNSS
The U.S.–controlled GPS is not the only satel-
lite-based positioning system in existence; other 
public entities have developed or are developing 
similar satellite-based positioning systems. The 
most prominent functional system is GLONASS 
(Globalnaya 
Navigazionnaya 
Sputnikovaya 
Sistema), which is maintained by Russia. Addi-
tionally, the European Union, China, Japan, India, 
and others are in various stages of building sat-
ellite based positioning systems. Some systems 
have global coverage and others target specific 
geographic regions. Some systems can be used 
for basic position determination and others are 
intended to increase accuracy and/or reliability 
in other systems. In general, all of these systems 
operate on very similar principles, and use simi-
lar if not identical broadcast frequencies. Many 
higher-end positioning receivers utilize signals 
from multiple satellite positioning systems simul-
taneously. To more accurately represent this ever 
growing technology, the general term Global Nav-
igation Satellite Systems (GNSS) has been accepted 
to describe the collective group of satellite-based 
positioning systems.
Satellite Ranging
Most GNSS satellite systems consist of multiple sat-
ellites flying in middle earth orbit planes, which 
places them just over 20,000 km above the earth sur-
face. GPS, as an example, was originally comprised 
of 24 core satellites in six different orbital planes. In 
2011, the constellation was modified to be comprised 
of 27 core satellites (Fig. 3.1). Its satellites have an 
orbital period of approximately 12 h, which means 
that each satellite circles the earth twice in a 24-hour 
period. The constellation was designed so that at 
least four satellites would be visible from any point 
on the earth’s surface. Four satellites is the minimum 
required for complete position determination, but 
most receivers will utilize more than four satellite 
signals simultaneously if they are available.
Fig. 3.1. Location of GPS satellite orbital planes. 
Video 3.1. What is GNSS? 
http://bit.ly/what-is-GNSS


---

27
Each GNSS satellite transmits radio signals 
carrying digital information that is used to deter-
mine range or distance between the satellite and 
receiver. The signal frequencies of these trans-
missions vary slightly from system to system, but 
generally fall in the range from 1200 to 1600 MHz. 
Most satellites actually broadcast on several differ-
ent frequencies simultaneously.
There are two fundamental pieces of informa-
tion broadcast by each satellite: its ephemeris, and 
a timing code. The ephemeris can be simplisti-
cally described as the satellite’s orbital location. 
The timing code is used by the receiver to calculate 
the distance between the receiver and the satellite. 
The receivers compare an internally generated tim-
ing code with the identical timing code sent by the 
satellite to determine the time delay between the 
codes, which would be length of time for the sig-
nal to travel from the satellite to the receiver. These 
calculations must be very precise. Since the radio 
signals travel at the speed of light (2.99 × 108 m s-1 
or 186,000 miles s-1), the transmission time between 
satellites and receivers is less than 0.07 s. The poten-
tial for error is great since a miscalculation of one 
thousandth of a second would result in a distance 
error of over 300 km (186 miles).
A GNSS receiver uses the distance measurements 
between itself and multiple satellites to calculate 
its location and elevation using a mathematical 
technique called triangulation (Fig. 3.2). A precise 
distance measurement from one satellite will locate 
the receiver somewhere on a sphere surrounding 
that satellite. A second distance measurement to a 
second satellite will narrow the position to the inter-
section of the two spheres, which is a circle. A third 
measurement will further narrow the position pos-
sibilities to two points (the intersection of a circle and 
a sphere). It is often possible to deduce the correct 
point from those two using an algorithm that might 
look at the recent position history or the reasonable-
ness of the two solutions (one will often be nowhere 
near the surface of the earth). Information from the 
fourth satellite is needed to synchronize the timing 
codes generated by the satellites and the receiver. To 
optimize accuracy, most manufacturers implement 
hardware and software techniques that use as many 
satellite signals as possible.
Many GNSS receivers will actually compute 
and report a position with only 3 satellite signals 
available. Often they will display a message such 
as “2-D Position,” and the user must be aware that 
the position solution will have limited accuracy. 
The common technique to compute a 2-D position 
is to make an estimate of the vertical (altitude) com-
ponent of the solution based on the earth’s geoid 
height at the receiver’s approximate position. This 
mathematical constraint allows the receiver to com-
pute a close estimate of the horizontal position 
coordinates based on the limited satellite data.
GNSS Errors
The primary causes of GNSS position errors 
include clock, ephemeris, poor satellite configu-
ration, atmospheric interference, and multipath 
errors. Each of these are described below.
Clock
Clock errors result from the limited precision of 
the physical clocks contained with the receiver and 
exact synchronization between the receiver and 
satellite clocks. Compensation for clock limitations 
in receivers is part of the reason that a minimum of 
four satellite signals is needed to achieve a three-
dimensional position fix. More precise GNSS 
receivers will use higher quality, more expensive 
clock and timing measurement components.
Ephemeris Errors
Because the satellites are orbiting in gravitational 
fields, their positions and movements can be known 
and predicted quite accurately. Nevertheless, there 
still may be some errors in the ephemeris informa-
tion that is broadcast due to either miscalculation of 
the data or variations in the orbital path. Most GNSS 
systems utilize base stations placed strategically 
within their coverage area to monitor the status of 
GNSS satellites and update ephemeris information. 
They will also update information about the health 
Fig. 3.2. Illustration of triangulation position determina-
tion using one satellite (left), two satellites (center) and 3 
satellites (right).


---

28
Fig. 3.4. Example output from an online GNSS planning soft-
ware showing the expected number of satellites available 
(top) and various measures of DOP (bottom) for a 24-hour 
period in a given location for a receiver that would be utiliz-
ing both GPS and GLONASS satellites.
of each satellite indicating its expected reliability 
for position determination.
Satellite Configuration
Because most GNSS satellites are moving rela-
tive to the earth, the configuration of the satellite 
constellation overhead at any point in time can 
vary significantly. The accuracy of a triangulation 
computation can be greatly affected by the relative 
positions of the satellites being used. If all the sat-
ellites happen to be clumped close together at one 
location (Fig. 3a), the triangulation computation 
will not be as accurate as if the satellites are spread 
or distributed evenly above the horizon (Fig. 3.3b).
The configuration of the satellites at any point 
in time is quantified by the Dilution of Precision 
(DOP). Smaller DOP values mean better accuracy; 
a DOP value considered to be good would be less 
than two. The DOP calculations can be refined to 
give more specific indications of the Horizontal 
(HDOP), Vertical (VDOP), and Time (TDOP) dilu-
tions. Some GNSS receivers will directly report 
DOP so that users can make some assessment of 
potential quality of position computations. Other 
receivers will not report DOP specifically, but will 
combine DOP with other parameters to arrive at a 
distance estimate of position accuracy.
DOP can be predicted with orbital models. 
Some users needing utmost precision will plan to 
do field work during the times of the day when 
the satellites will be in the best configuration. A 
number of software tools are available to aid users 
in planning around variation in satellite constel-
lations. An example output from one software 
package (Fig. 3.4) shows how the number of visible 
satellites and DOP would vary in a 24-hour period 
on a particular day.
DOP can actually be affected somewhat by the 
user. Any object that blocks satellite transmissions 
can mask part of the sky and increase DOP. Oper-
ating in urban canyons (between tall buildings) 
is one common cause of DOP degradation. Satel-
lite transmissions will not travel well through the 
buildings, so the only part of the sky visible is the 
area between the buildings. In agriculture, operat-
ing along tree lines at the edge of fields is a common 
situation causing reduction in visible satellites and 
Fig. 3.3. Satellite configurations showing poor (a) and 
good (b) DOP.
Video 3.2. How accurate are GNSS receivers? 
http://bit.ly/accuracy-GNSS-receivers


---

29
poorer accuracy. Placing a GNSS antenna on top of a 
combine cab near a metal grain bin extension panel 
would also block satellite visibility in part of the sky.
Atmospheric Interference
As radio waves enter the earth’s atmosphere, they 
can be bent or refracted much the same way light 
is refracted when it passes through a water surface 
(Fig. 3.5). Their speed can also be altered by the iono-
sphere. If the radio waves are bent, they will have 
to travel a longer path to get from the satellite to the 
receiver thereby causing error in range measure-
ment. The atmosphere has a greater effect on the 
transmission path from satellites lower on the hori-
zon. To counteract this interference, many receivers 
ignore or mask satellites that are located below a cer-
tain angle above the horizon. On more sophisticated 
GNSS receivers, this mask angle is user selectable. 
Typical values for a mask angle range from 8° to 14° 
above the horizon. The tradeoff with masking low 
satellites is that fewer satellites are available, and the 
DOP is increased because the available satellites are 
bunched closer to the top of the sky.
Another way to compensate for ionospheric effects 
on signal transmission is to utilize multiple broad-
cast frequencies. Most GNSS systems broadcast 
similar navigation codes on more than one frequency 
simultaneously. The different frequency signals will 
behave predictably different when they pass through 
ionosphere. Algorithms in the receivers can use the 
differences in the signals to reduce errors.
Multipath
Multipath errors occur when the same radio 
signal is received at two different times. This will 
happen when the radio signal bounces off of some 
object. For example, a GNSS transmission could 
come straight to the receiver and also bounce off of 
a building causing the same signal to arrive at the 
receiver a short time after the initial receipt (Fig. 3.6). 
Multipath errors can cause significant problems 
with GNSS receivers especially when operating 
around objects that reflect radio waves such as metal 
buildings and bodies of water. Placing the receiver 
antenna near any metallic objects could increase the 
chances of multipath. Manufacturers effectively use 
choke rings in antennas and other hardware and 
software filtering techniques to minimize the effects 
of multipath errors, but the user should still be care-
ful to scrutinize GNSS information when operating 
in places where multipath is a potential.
Differential GNSS
To achieve higher position accuracy, nearly all 
GNSS receivers utilize some form of Differential 
GNSS (DGNSS) correction. A DGNSS system will 
include at least one stationary base station that is 
placed at a known location (Fig. 3.7). An oversimpli-
fied explanation of DGNSS functionality would be 
that the base station computes the errors between 
the GNSS-indicated solution and the known loca-
tion of its antenna. This error information is 
transmitted to the rover GNSS receiver, which uses 
it to adjust its calculated position. The correction 
information is generally much more sophisticated 
than a simple directional (X, Y, Z) correction. Dif-
ferential correction signals contain information 
that can be used to correct the data transmitted by 
each individual GNSS satellite; therefore, achiev-
able accuracy is directly affected by the baseline 
separation between the rover and the base station.
The best accuracy is achieved by using a DGNSS 
technique called Real Time Kinematic (RTK) GNSS. 
In contrast to other systems that use only the code 
data broadcast by the satellites to determine posi-
tion, RTK systems also utilize information about 
the carrier frequency of the satellite radio sig-
nal. Essentially, the receiver counts the number of 
wavelengths of the carrier signal between the satel-
lite and receiver, which is subsequently converted 
to a distance. One challenge for RTK receivers is 
to determine the initial number of wavelengths to 
each visible satellite. Because of this, RTK systems 
often require longer initial acquisition times before 
they converge to expected accuracy. Once the initial 
determination is made, the receivers can maintain a 
lock and continuously calculate distances. Though 
Video 3.3. What is differential correction?
http://bit.ly/differential-correction


---

30
technology advances are allowing equipment 
to become smaller, RTK receivers are generally 
physically larger units that require more power to 
accomplish the necessary computations.
Sources of DGNSS Corrections
There are a number of differential correction 
services that are available. The differences between 
these services are the location and number of base 
station receiver(s), and the data delivery method.
The base station hardware on a DGNSS sys-
tem could be as simple as a single GNSS receiver 
that is accessed by one or a number of different 
rover receivers. Single base station RTK systems 
are still somewhat common in agricultural and 
construction applications. They will have limited 
geographic relevance because the rover has to be 
relatively close to the base station, but they will 
generally achieve higher accuracy.
A wider geographic coverage can be achieved by a 
DGNSS system if RTK–level accuracy is not needed. 
A number of DGNSS corrections systems exist that 
are maintained by a variety of either private or public 
entities. They generally consist of an array of inde-
pendent base stations spaced as wide as possible to 
minimize equipment cost while still providing com-
plete coverage at some minimum expected accuracy 
level. In these systems, the rover generally utilizes 
information from the closest base station.
A recent innovation in DGNSS incorporates 
intelligent communication between the base sta-
tions within a DGNSS network. The most precise 
of these base station networks actually require 
some two-way communication between the rover 
and base station. The rover sends its approximate 
location to the network. The base station system 
then uses data from several different base stations 
near the rover to create a unique differential correc-
tion solution for the rover’s location. This solution 
is sometimes referred to as a virtual reference sta-
tion solution, and it allows system developers to 
install fewer GNSS base stations while still achiev-
ing a high level of corrected accuracy.
Many U.S. states have established networks of 
RTK base station receivers. Most of these are reg-
istered under the CORS (Continuously Operating 
Reference Station) program, which is a base sta-
tion certification program administered by the 
National Geodetic Survey (NGS). For a GNSS ref-
erence station to be registered as a CORS base 
station, it must adhere to a set of standards govern-
ing the construction, location, and maintenance 
of the station. Just because a reference station is 
registered as a CORS station does not automat-
ically dictate that it is part of an intelligent base 
station network. Most states do, however, utilize 
the CORS stations in a network and provide public 
access to that network.
Communication of differential correction infor-
mation between base stations and rovers can be 
accomplished in several ways. A simple way is to 
establish a terrestrial-based radio frequency (RF) 
link. Historically, one of the first broad coverage 
augmentation services was developed and main-
tained by the United States Coast Guard (USCG). 
It consisted of a number of DGNSS reference sta-
tions and land-based towers with RF transmitters 
that broadcasted correction information. Some 
GNSS receivers at that time were manufactured 
with the capability of receiving both the satellite 
and USCG radio transmissions, or users could 
purchase a separate correction radio receiver and 
connect it to their GNSS receiver to incorporate 
the differential correction. This network was only 
useful near navigable bodies of water. It was used 
heavily in agriculture, but is no longer supported 
and has become obsolete.
Fig. 3.5. Illustration of atmospheric effects on radio signals.
Fig. 3.6. Illustration of multipath errors in GNSS 
transmissions.


---

31
Terrestrial RF links are still common with RTK 
systems on farms and construction sites where the 
baseline distances are relatively short. They will 
commonly use a lower-powered spread spectrum 
radio set to establish the data link between the 
base station(s) and rover(s). The challenge with the 
lower-powered RF links is radio coverage, espe-
cially in areas where terrain or other obstacles 
hamper line-of-sight transmission of radio sig-
nals. This problem can be reduced by using higher 
powered radios; however, these typically require 
FCC licensing.
To overcome the coverage challenges with 
terrestrial RF links, many current diff erential cor-
rection systems utilize communication satellites 
to relay correction information from the base sta-
tion network to the GNSS receivers. These systems 
are often referred to as Satellite Based Augmen-
tation Systems (SBAS). Traditionally, SBAS were 
designed for broader coverage with accuracies less 
than would be achievable with more dense base 
station networks. Some newer systems are being 
designed to achieve higher accuracies in certain 
limited geographic areas.
The most common SBAS in the United States 
is called the Wide Area Augmentation System 
(WAAS). It was developed by the Federal Avia-
tion Administration to add redundancy to GPS 
solutions. Signals from WAAS satellites are freely 
available and are broadcast on the same fre-
quencies as fundamental GPS signals; therefore, 
no additional antennas or tuned receivers are 
needed to receive WAAS corrections. Because of 
this, nearly all GPS-based devices operating in 
the United States use WAAS to improve accuracy. 
Depending on the hardware capabilities, accura-
cies as good as 1 m or slightly bett er are achievable 
with WAAS corrections. Similar augmentation 
systems are available in other areas, for exam-
ple EGNOS in Europe, MSAS in Japan, GAGAN 
in India, SDCM in Russia, SNAS in China, and 
SACCSA in South/Central America.
Some newer DGNSS systems utilize cellular 
communications for data transfer between base 
station networks and rover receivers. The correc-
tion information is essentially streamed from the 
base station network onto a web interface. The 
rover then accesses the data stream through a 
cellular web connection. The link could be estab-
lished with a cell phone tethered in some way to 
the rover receiver. More commonly, a dedicated 
cellular modem, either integral to the GNSS 
receiver or contained within a separate hardware 
unit, is used to establish the link. These dedicated 
cellular modems can have more powerful receiv-
ers and antennas than cellular phones resulting in 
bett er cellular reception. Cellular-based correction 
systems are reliant on availability of cellular cov-
erage in the operating area.
GNSS Accuracy
There is a wide variety of GNSS receivers avail-
able with varying levels of accuracy. Some people 
have used general accuracy levels to categorize 
diff erent classes of receivers, e.g., low-cost, sub-
meter, decimeter, or RTK. The low-cost category 
would include the simplest handheld GNSS equip-
ment as well as cell phones with GNSS receivers. 
These devices, which typically have accuracies 
no bett er than about 3 m, have been shown to be 
useful for basic agricultural tasks such as scout-
ing, soil sampling, and fi eld area determination. 
Sub-meter receivers, as the name implies, will pro-
vide accuracy to less than a meter and are useful 
for mapping, yield monitoring, and even some 
basic guidance functions with larger machinery. 
Fig. 3.7. Illustrations of local area (left) and wide area 
(right) DGNSS systems.


---

32
Historically, there was a separate distinct group of 
receivers, referred to as decimeter receivers, which 
provided decimeter or better accuracy. These 
receivers used unique correction techniques that 
required very long acquisition and convergence 
times. As solution algorithms and technologies 
have improved, the performance of decimeter 
receivers has become more like RTK receivers. The 
RTK classification is the most accurate group of 
GNSS equipment that have accuracies measured 
to a few centimeters.
A key factor affecting the accuracy of the dif-
ferent classes of GNSS receivers is the differential 
correction signal, and particularly the distance 
between the base station and rover. A typical accu-
racy specification for an RTK system, for example, 
might give a fundamental accuracy followed by its 
degradation rate in ppm. An example specification 
might look like 2 cm + 5 ppm. This receiver would 
be expected to have a positional accuracy of 2 cm 
when the receiver is very close to the base station. 
The degradation specification refers to the base-
line distance or distance between the rover and 
base station and is interpreted as a loss of the spec-
ified number units of accuracy for every million 
units of separation. In the example above, the deg-
radation specification of 5 ppm is interpreted to 
mean that the 2-cm fundamental accuracy would 
degrade by 5 cm for every million centimeters or 
10 km of distance between the rover and base sta-
tion. Typical RTK systems degrade in accuracy by 
about 1 cm for every 10 km (1 inch for every 15 
miles) of baseline separation.
Though many consumers and manufactur-
ers prefer to use rather general terminology 
and simplified numeric indicators to describe 
GNSS accuracy, the quantification and specifica-
tion of accuracy is a complicated process. There 
are several aspects of GNSS accuracy critical for 
agricultural operations that make quantification 
difficult. One aspect is absolute versus relative 
performance. A receiver with a good relative 
accuracy would exhibit consistent position deter-
mination relative to earlier position solutions from 
that same receiver. That receiver might be very 
adequate for providing position solutions for vehi-
cle guidance systems if the end result was simply 
to reduce the amount of overlaps and skips in a 
single field operation. If, however, it would be 
desirable to use multiple machines in the same 
field, or overlay data from one field operation with 
another, the lack of absolute accuracy could cause 
significant spatial offsets between the field oper-
ations or map layers. The absolute accuracy of a 
receiver is a quantification of the position devia-
tion from some established reference frame. A 
high absolute accuracy would ensure that mul-
tiple machines working in the same field would 
be able to follow the same path, and that multiple 
data layers would overlay correctly without geo-
graphic offset.
Another critical aspect of GNSS position quality 
is short-term versus long-term accuracy. Because 
most GNSS satellite constellations are constantly 
changing, GNSS position measurements tend to 
drift with time. Consequently, position measure-
ments taken within a shorter time will tend to be 
more precise than points collected over extended 
Fig. 3.8. Example of dynamic GNSS performance from 
a receiver traveling clockwise on a serpentine track that 
shows incorrect indication of overshoot on corners.
Video 3.4. What accuracy do I need? 
http://bit.ly/what-accuraccy-do-I-need


---

33
time periods. Because of this, many manufactur-
ers will quote a short term accuracy performance 
parameter often called “pass-to-pass” accuracy. 
This is typically based on a 15-min relative accu-
racy performance. For many receivers, the long 
term accuracy is approximately three times larger 
than the short term “pass-to-pass” accuracy.
Static and dynamic accuracy impact GNSS 
position quality. A relatively simple way of speci-
fying the accuracy of a GNSS system is to use data 
collected over a period of time with the receiver 
antenna placed on a known stationary bench-
mark. This static accuracy is not always indicative 
of the accuracy achievable while the receiver is 
moving. Solution algorithms and data filtering 
tuned to improve static accuracy and stability 
can introduce positional errors when the receiver 
is moving. As an example, positional filtering in 
the receiver’s solution algorithm could cause the 
receiver to indicate excessive overshoot during a 
corner maneuver (Fig. 3.8).
Because there are many ways to measure and 
evaluate GNSS receiver accuracy, it can be difficult 
to directly compare systems offered by different 
manufacturers. This inconsistency can lead to 
misconceptions as receivers with similar specified 
accuracies that are based on different statistical 
inferences could have quite different performance. 
Van Diggelen (1998) in an article in GPS World 
magazine showed the complexities involved in 
statistical reporting methods and explained ways 
that different specifications could be converted to 
allow equitable comparison. Fortunately, as the 
industry has matured and standards have been 
developed, there has been more consistency in 
GNSS accuracy reporting.
Standards
A number of standards have been developed 
to help bring consistency to GNSS accuracy test-
ing and reporting. The overarching goal of these 
standards was to provide a means for consumers 
to compare the expected performance of different 
GNSS receivers in conditions typically found in 
agricultural fields. A standard developed by the 
Institute of Navigation (Institute of Navigation 
Standards, 1997) outlined detailed procedures for 
performing static tests and a standardized way to 
report findings of those tests. This standard is no 
longer updated and maintained by ION, but its 
content provided the basis for a set of international 
standards maintained by the International Stan-
dards Organization (International Standards 
Organization, 2010 and 2012). These standards 
specify common terminology, test procedures, and 
reporting methodology for the dynamic perfor-
mance of GNSS receivers and automatic guidance 
systems.
There are a number of significant challenges 
faced when assessing the accuracy of GNSS 
equipment. Because satellite constellations are 
constantly changing, GNSS performance is tem-
porally variable. The major GNSS constellations 
nearly repeat every 12 h, and come even closer to a 
complete repeated cycle every 24 h. The standards 
take this into account, and specify appropriate 
testing times and durations based on celestial 
cycles.
The location of the receiver on the earth can 
also affect achievable accuracy. The satellite orbital 
planes do not cross the polar regions of the earth. 
This means that a receiver located closer to the 
poles will not see satellites in the polar direction. 
This phenomena can be illustrated by a plot of satel-
lite paths relative to a point on the earth’s northern 
hemisphere (Fig. 3.9). Referring back to discussions 
about satellite configurations and DOP, this lack of 
satellite dispersion can cause accuracy to degrade 
at higher latitudes. It also causes the errors in the 
north-south direction to be larger than in the east-
west direction. Rather than differentiate this in 
performance in specifications, the standards call 
for an amalgamation of all horizontal errors into a 
single accuracy specification. Most manufacturers 
follow the standard recommendations by quoting 
a single number for horizontal accuracy.
Fig. 3.9. Plot of satellite paths on a particular day as 
viewed vertically from a point on the northern hemi-
sphere of the earth.


---

34
In addition to the horizontal directionality of 
GNSS errors, the vertical error is generally larger 
than the amalgamated horizontal errors. This is 
caused by the triangulation calculation based on 
satellites located at high-altitudes. Because many 
agricultural operations do not rely on the verti-
cal component of positions, manufacturers often 
choose to specify horizontal and vertical accura-
cies separately.
Future Direction of GNSS
Early in the implementation of precision agri-
culture techniques, manufacturer innovations in 
GNSS technology were focused on improving the 
accuracy of the equipment. Real-time Kinematic 
technology became able to achieve a practical 
limit of horizontal accuracies within two centime-
ters. More recent development efforts are focused 
on innovations such as new ways to deliver high 
accuracy corrections to broader areas and to 
decrease solution convergence times. Also, man-
ufacturers are investigating technologies that 
will reduce the physical size and power require-
ments of receivers.
There are also changes happening within 
GNSS systems themselves. In GPS, for example, 
new broadcast codes and frequencies are being 
implemented as new satellites are inserted into 
the constellation to replace failing equipment. 
When properly utilized, these new transmissions 
will improve the accuracy achievable by lower 
accuracy receivers and will improve reception in 
environments that hamper satellite transmissions 
such as under tree canopies and inside buildings.
Summary
Global Navigation Satellite System (GNSS) 
is a core-enabling precision agriculture tech-
nology that allows receivers mounted on field 
equipment to acquire real-time position infor-
mation as it moves across a field. In short, GNSS 
technology has become a staple in modern agri-
culture. With time, the accuracy of the systems 
has improved and the number of satellites trans-
mitting information has increased. The accuracy 
and reliability of this system has matured to the 
point that it is being considered for use in agri-
culture as standard component for field scouting, 
soil sampling, applying variable rate fertilizers 
and pesticides, and vehicle guidance.
Study Questions
1. What is the minimum number of satellite 
signals needed for a GNSS receiver to 
compute a three-dimensional position? 
Explain.
2. Use internet resources to explore the sta-
tus of the GPS constellation and report 
the total number of satellites currently 
functional in the constellation, how 
many have L2C capabilities, and how 
many broadcast the L5 codes.
3. Use internet resources to explore the 
CORS stations in your state. Print a state 
map showing all of the locations. For 
the one closest to your location, find out 
where it is and when it was established.
4. A farmer wants to purchase an RTK GNSS 
system for a farm. The base station 
antenna will be placed on the top of a 
centrally located grain bins. If the accu-
racy of the RTK GNSS system is 1.5 cm 
+ 4 ppm, what is the accuracy at a field 
located 35 km away?
5. For a particular date and location, use a 
constellation modeling tool to plot the 
availability of GPS and GNSS satellites 
and the DOP values. Are there particu-
lar times of the day that would be really 
good or potentially bad for GNSS work?
6. Explain how absolute and relative accu-
racy of GNSS receivers would affect their 
use in machine guidance applications.
7. Why would an accuracy test for a GNSS 
receiver that lasted for one hour not be 
a good indication of the performance of 
the receiver?
8. A farmer has a field that is bordered on one 
side by a large manufacturing facility that 
is in a three-story metal-clad building. 
Why might their GNSS equipment per-
form poorly near that edge of the field?
9. A GPS satellite is at an altitude of 
20,100 km directly above a receiver. Cal-
culate how many wavelengths of the L1 
and L2 GPS frequencies there would be 
between the satellite and the receiver.


---

35
10. A farmer in Canada is getting ready to 
plant a field that is perfectly square and 
nearly completely flat with a GNSS–
based autosteer system. Which direction 
(N–S or E–W) should they plant the field 
to get the best guidance accuracy? Ex-
plain your reasoning.
Acknowledgments
Support for this document was provided by the 
USDA-AFRI Higher Education Grant (2014-04572).
References and Additional Resources
Heraud, J.A., and A.F. Lange. 2009. Agricultural auto-
matic vehicle guidance from horses to GPS: How 
we got here, and where we are going. ASABE 
Distinguished Lecture Series 28:1–67.
Institute of Navigation Standards. 1997. ION STD 101. 
Recommended test procedures for GPS receivers. 
Institute of Navigation Standards, Alexandria, VA.
International Organization for Standardization. 2010. 
Tractors and machinery for agriculture and forest-
ry–Test procedures for positioning and guidance 
systems in agriculture–Part 1: Dynamic testing of 
satellite-based positioning devices. ISO-12188-1. 
International Organization for Standardization.
International Organization for Standardization. 2012. 
Tractors and machinery for agriculture and forest-
ry–Test procedures for positioning and guidance 
systems in agriculture–Part 2: Testing of satellite-
based auto-guidance systems during straight and 
level travel. ISO-12188-2. International Organiza-
tion for Standardization.
Van Diggelen, F. 1998. GPS accuracy: Lies, damn lies, 
and statistics. GPS World (January):41–45.
