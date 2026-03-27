# Part 1: Data collection and analysis

*Source: Advances in PLF (Berckmans), pages 26-207*

Part 1
Data collection and analysis


---

http://dx.doi.org/10.19103/AS.2021.0090.01
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Chapter 1
Developments in on-animal sensors 
for monitoring livestock
Mark Trotter, CQUniversity Institute for Future Farming Systems, Australia; Derek Bailey, New 
Mexico State University, USA; and Jaime Manning, Caitlin Evans, Diogo Costa, Elle Fogarty 
and Anita Chang, CQ University Institute for Future Farming Systems, Australia
	 1	
Introduction
	 2	
Components of an on-animal sensor system
	 3	
Form factor and deployment mode
	 4	
Sensors
	 5	
Energy management for on-animal sensors
	 6	
Communication and data transfer
	 7	
Data management, reduction and analysis
	 8	
Applications of on-animal sensors
	 9	
Future trends
	10	
References
1 Introduction
Since the very beginning of animal domestication, humans have sought to 
understand several key attributes of the livestock under their care. Very simply, 
these questions can be summarised as: Where are they (location)? What are 
they doing or experiencing (behaviour)? Are they in a biological state that will 
meet my needs in terms of the purpose for which I manage them (state)?
Traditionally, these attributes have been discerned by closely watching the 
animals, in some cases through almost constant human association (e.g. early 
shepherding practices) or through observations undertaken at critical times 
(e.g. dairy farmers observing their cows as they are moved into the milking 
parlour). This resolution of monitoring, aligned with the highly trained eye of the 
manager, meant that any problems or challenges to the health and productivity 
of individual animals could be quickly identified and ameliorated.
Unfortunately, the same degree of intensity in monitoring is no longer 
achievable in modern livestock production systems, particularly in remote and 
extensive areas, as the costs of labour preclude the ability to have trained staff 


---

﻿Developments in on-animal sensors for monitoring livestock
4
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
monitoring animals at similar temporal resolutions. While much has changed 
in terms of the characteristics of modern animal production compared to 
early subsistence husbandry, modern livestock managers still seek the same 
information as their historic counterparts: location, behaviour and state. 
Given the ever-increasing pressure to reduce costs (particularly time) and the 
decreasing skill of farm labourers to interpret animal behaviour, producers 
are increasingly turning to automated remote monitoring systems to provide 
this key information. Sensors have been developed for a variety of purposes 
and come in many shapes, sizes and means of interaction with an animal. 
Sensors can be broadly divided into two categories: on-animal sensors (OASs) 
– which are attached to, or inserted into, the animal in some manner and which 
are the focus of this chapter – and off-animal sensors, which collect data by 
observing the animal without maintaining a permanent attachment. Off-animal 
sensors include systems that automatically weigh, collect imagery or record 
vocalisations of livestock. Off-animal sensors provide valuable information, and 
a brief discussion of the benefits of integration between the two platforms is 
provided in the applications section (Section 8).
One clear benefit of OASs over off-animal systems is that the former collect 
information wherever the animal is located. While it is true that some off-animal 
imaging systems can monitor animals almost constantly in confined areas (e.g. 
cattle feedlots and pig barns), OASs provide the unique capability of being able 
to monitor individual livestock in larger areas and more extensive landscapes. 
As a result, the animal is monitored 24 hours a day and 7 days a week. It is 
this feature that has proven to be one of the key strengths of these systems, 
as this degree of intense monitoring could never be achieved using human 
labour. Most livestock are essentially herbivorous prey animals, which have 
evolved to hide signs of pain and weakness when observed. It is this tendency 
for resilience that makes detecting health and welfare problems, through 
occasional human inspection, a challenge (McLennan, 2018). OASs provide an 
opportunity to overcome this challenge as they allow for changes in location 
and movement to be detected while the animal goes about its daily activity 
without interference. This provides insights that have never been available to 
animal managers. Remotely detecting the location of an animal also provides 
an additional key benefit of enabling the animal to be easily found. This simple 
application is valuable, especially in extensive rangeland systems, where simply 
finding livestock is a time-consuming and expensive process.
OASs are not the product of the digital age; they have been used, at least 
in a rudimentary form, for centuries. The simple cow bell collar (Fig. 1) could 
be described as the earliest version of a remote animal monitoring device. The 
gentle ringing of the bell as the animal walks enables a manager to remotely 
locate the animal in difficult landscapes (usually terrain or vegetation related). 
The sound provided by the bell also provides a clue as to the behaviour of 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in on-animal sensors for monitoring livestock﻿
5
an animal; a rapidly ringing bell indicates that the cow is running, either from 
a predator or from the manager as they attempt to round up the herd. While 
the cow bell can be considered the original OASs, the digital revolution has 
delivered a range of new sensor platforms that have significantly advanced 
this concept. The development of sensors has primarily been driven by other 
industries, particularly the mobile phone and human wearable platforms. At 
first glance, it appears a simple translation to take the technology in a FitBit™ 
and attach it to a cow; however, in reality, there are a number of challenges that 
make on-animal sensing a far more complex problem.
The objective of this chapter is to provide the reader with a broad 
understanding of how OASs work, how they are deployed, how data from them 
are managed and what the data can be used for. It will also provide insights 
into the challenges of developing and deploying these devices in commercial 
livestock management operations.
2 Components of an on-animal sensor system
OASs systems have four broad functional components: (1) the device, which is 
attached to the animal and collects data; (2) the communication system, which 
transfers the data off the device; (3) the data handling and analytical system, 
which turns raw data into meaningful information; and (4) the data visualisation 
platform, which presents the information to the end user to enable decision 
making (Fig. 2). However, not all on-animal systems follow this simple linear 
Figure 1 The ‘original’ on-animal sensor, a bell on a cow in the Italian Alps North of Torino 
and a current commercially developed GNSS tracking collar, the Smart Paddock Blue 
Bell™. The original cow bell provides the livestock manager with the ability to remotely 
detect the location of the animal using an audible signal. The new technology enables the 
producer to remotely locate the cow using their smart phone. While digital technologies 
are transforming the livestock sector, the principle of on-animal sensing has been used 
for centuries (photo: Bailey and Wolchyn).


---

﻿Developments in on-animal sensors for monitoring livestock
6
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
model. Some systems undertake preliminary processing or data reduction on 
the device while others incorporate a warning system on the device itself, such 
as a flashing light, to signal an issue with an individual animal. These design 
specifications are dictated by the specific application and environment in which 
the system is deployed.
The on-animal device usually consists of several key components: the 
sensor technology that detects the desired attribute (common sensors include 
accelerometers, Global Navigation Satellite Systems (GNSS) and proximity 
loggers); a power source that may include either an energy storage system 
or energy harvesting system or more commonly both; a transmitting and 
potentially receiving radio to communicate the data with a receiver; data 
storage and/or processing capability; and the packaging that contains all the 
elements, protects them from the external environment and attaches the entire 
system to the animal.
3 Form factor and deployment mode
Key challenges in the deployment of OASs include attaching the device to 
the animal (i.e. form factor) and keeping it attached (i.e. device retention). 
For some species this is relatively easy, and for others the development of an 
industry-acceptable form factor remains a considerable challenge. There have 
been numerous options explored over the years, from the traditional collar-
borne sensor systems to more novel subcutaneous implantable sensors. A full 
discussion of the various deployment modes follows.
3.1 Leg sensors
Sensors have been deployed on the legs of dairy cattle for over 40 years, initially 
as a research tool (Kiddy, 1977) and subsequently as commercially available 
systems. The earliest leg deployed sensors were simple pedometers, and 
Figure 2  Components of an on-animal sensor system. It is worth noting that not all 
systems follow this simple design. Many undertake data reduction or preliminary analysis 
on the device, some even providing alerts (e.g. a coloured light may flash to indicate a 
problem).


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in on-animal sensors for monitoring livestock﻿
7
although modern leg-borne systems mostly use accelerometer technology they 
provide similar data as these original devices. The deployment of leg sensors 
on commercial dairy cows is made relatively easy by several key features in 
how these animals are managed, including the regular movement of animals 
through the milking parlour, safe access to the leg of an animal by the manager 
(often at working height), familiarity of animals with being handled around this 
area (as milking apparatus are put on and taken off regularly) and the generally 
quiet temperament of dairy cattle. Similar accessibility and temperament 
features of horses have enabled their use in a research context (DuBois et al., 
2015). However, the deployment of leg-borne sensors on other large livestock 
species (e.g. beef cattle) is more problematic in a commercial context as animals 
are not as well habituated to humans in handling, although they have been 
used for research purposes (Ungar et al., 2018). The deployment of leg-borne 
sensors on smaller production animals (sheep and goats) has been reported in 
a research context (Champion et al., 1997; Barwick et al., 2018b); there are no 
examples of commercial systems using this mode of deployment.
3.2 Collar sensors
Collars provide a relatively simple attachment mode and, as discussed 
previously, have been used by producers for centuries with bells attached. One 
of the key benefits of a collar sensor is that the animal can support a much 
larger device weight compared to other deployment modes (particularly when 
compared to ear tags). Wildlife researchers suggest a maximum collar mass of 
no more than 5% of the animal’s body weight (Cuthill, 1991), which for most 
production animals equates to a large potential collar weight. In practice, most 
collar-based livestock monitoring systems weigh much less than this, and 
research suggests that this deployment mode has little impact on the natural 
behaviour of grazing cattle (Manning et al., 2017a,b) and sheep (Hulbert 
et al., 1998). There are numerous collar-borne sensors currently available on 
the market, with most of them being targeted at the dairy industry for the 
detection of oestrus (e.g. Allflex SCR, Cow Monitor and Moocall). Most of these 
systems involve an accelerometer sensor (Kamphuis et al., 2012), although 
the integration of audio sensing has been evaluated (Reith and Hoy, 2012). 
At present, collars remain the only viable means of deploying virtual fencing 
systems that are currently being developed by numerous commercial entities.
3.3 Headstall or halter sensors
The headstall or halter is a slightly more complex version of a collar-based 
attachment enabling sensors to be placed in locations that are not accessible 
by other means, particularly over the nose and under the jaw. This allows 


---

﻿Developments in on-animal sensors for monitoring livestock
8
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
for more specific head movements to be captured, including bite rate or 
rumination. While these systems have been used in a research context (Rahman 
et al., 2018), they are not common in commercial animal production systems 
(Benaissa et al., 2019). The headstall or halter sensors are the only widely 
commercialised applications that have been developed for monitoring horses 
with the primary aim of detecting parturition (e.g. Smart Halter).
3.4 Ear tag sensors
Since researchers first began using OASs there has been significant interest in 
the development of an ear tag-based form factor. This has been based on the 
perceived likelihood that industry acceptance will be greater using this type of 
device, and although there is no published evidence for this, it is a reasonable 
assumption (Schleppe et al., 2009; Barwick et al., 2018b). Most livestock 
managers are familiar with the application of ear tags as they have been used for 
individual animal identification purposes for decades. In some countries (e.g. 
Australia and New Zealand) electronic Radio Frequency Identification Device 
(RFID) ear tags are used as part of regulated animal traceability schemes. In 
addition, the application of ear tags to large livestock is a relatively safe process 
compared to collars and leg tags, which require animals to be restrained and/
or for the manager to work closely around the animal. While there is still some 
risk to the handler, the application of an ear tag is generally considered safer 
than other options.
One of the key challenges with ear tag monitoring devices is the weight 
limit that is imposed by the combination of the small pin attachment and the 
relatively soft tissue of the animal’s ear. This area of research remains one that 
has largely been unexplored in any systematic fashion, although several case 
studies have reported the results of various ear tag weights. Currently, most 
commercial ear tag sensors weigh less than 40 g; for example the Smartbow 
weighs 35 g (Schweinzer et al., 2019), and the CowManager Sensor weighs 
32 g (Zambelis et al., 2019). However, ear tag sensors as heavy as 227 g have 
been deployed on cattle (Schleppe et al., 2009) but have had to be removed 
after a short period of time. Heavier tags likely have a higher risk of negatively 
impacting animal welfare as a result of reduced wound healing and/or a lower 
tag retention. Commercial developers have explored several solutions to this 
problem including dual/multiple pin attachments and modified tag designs. 
While the long-term goal must be to reduce the weight of the tag, these design 
modifications may provide a reliable solution in the short term. A key gap in the 
literature exists around the maximum weight that can be sustained by different 
livestock species in different conditions and using different pin configurations 
and tag designs. This information would be of value to commercial developers 
seeking to balance functionality against retention.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in on-animal sensors for monitoring livestock﻿
9
3.5 Tail or tail-head sensors
Tail or tail-head-mounted sensors have been developed both as research tools 
(Krieger et al., 2018; Miller et al., 2020) and for commercial use (e.g. Moocall). 
These sensors are primarily designed for short-term deployment to detect 
calving behaviours (Mac, 2017). While the focus of tail deployed sensors has 
predominantly been on dairy cattle, this form of attachment could be valuable 
in other large ruminants (e.g. beef cattle), as the tail is usually readily and safely 
accessible. The challenge with long-term use of tail-head-mounted sensors 
would be in finding a means of attachment that both was reliable and did not 
eventually restrict blood flow around the tail itself.
3.6 ‘In-animal’ sensors
In addition to the range of wearable technologies (OASs) reviewed earlier, 
there are a number of devices designed to be deployed internally, such as 
within the digestive system or subcutaneously.
3.6.1 Intra-ruminal devices
Rumen bolus sensors or intra-ruminal devices have been used in a research 
context for many years (Mottram et al., 2008). Once administered, these 
devices sit in the reticulum or adjacent to the junction between the rumen 
and the reticulum (Koltes et al., 2018). Most rumen sensors record pH (Dijkstra 
et al., 2020), temperature (Ipema et al., 2008) and/or more recently, movements 
through accelerometers (Hamilton et al., 2019). Despite being widely reported 
in research, the uptake of these sensors in a commercial context remains 
limited in comparison to other OASs (Knight, 2020a,b). Rumen bolus sensors 
are highly influenced by the feed and water ingested by the animal (Bewley 
and Schutz, 2010), and while this may be a challenge in terms of detecting 
some characteristics (e.g. seeking to measure core body temperature), it 
may provide valuable insights into other applications (e.g. understanding 
fodder characteristics or detecting drinking behaviours). Recent research has 
suggested that simple analytical processes can be developed to enable data 
from a rumen bolus to be related to core body temperature (Lees et al., 2019).
3.6.2 Intra-vaginal implants
These sensors are placed in the reproductive tract, most commonly in the 
vagina, and have been primarily used for detecting body temperature (Burdick 
et al., 2012). This form factor provides one of the few opportunities for reliably 
measuring core body temperature. The challenge with the use of vaginal 


---

﻿Developments in on-animal sensors for monitoring livestock
10
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
implants is that they are usually expelled during parturition, a regular process 
for most production animals. This process has been leveraged to provide alerts 
to this event, with several devices having been developed that transmit radio 
signals after expulsion to alert to calving events (Chung et al., 2020).
3.6.3 Tympanic sensors
Tympanic or ear canal sensors have been developed to provide data on livestock 
body temperature. They consist of an ear tag with a probe that extends down 
the ear canal with a temperature sensor attached to the end. Conceptually, 
this is an ideal place to source data related to the core body temperature of 
livestock; however, several issues have been reported, including difficulty in 
correctly fitting the tag and subsequent displacement of the probe out of the 
ear canal (McCorkell et al., 2014).
3.6.4 Implantable sensors
Some small sensors have been developed that can be surgically implanted (Lee 
et al., 2016) or more simply injected (Chung et al., 2020). Most of these sensors 
have been used to collect animal body temperature data; however, there is 
an increasing interest in their use to monitor a range of other characteristics 
such as heart rate and metabolites (Neethirajan, 2017). These systems hold 
obvious value in measuring actual body temperature, which may aid in the 
detection of diseases. As with other in-animal sensors, implantable sensors 
have the advantage of higher retention as there is no external component that 
can be pulled out by being caught on structures in the field. The downside of 
implantable sensors is the invasiveness of implantation and the need to have 
small devices capable of long-term deployment. There is also some concern 
about the technology entering the food chain, if not successfully removed 
during the processing of meat-producing animals.
3.7 Novel deployment modes
In addition to the more commonly reported device types described above, 
some more novel strategies have been explored for sensor deployment. Glue 
on patches has been tested for monitoring bull mating activity (Abell et al., 
2017). This particular device could prove valuable for monitoring bulls during 
the breeding season as other methods (collars and ear tags) are likely to be 
damaged if bulls interact aggressively. Other novel deployment options include 
horn attachments (where the animals have horns) and hair clip attachments 
(where an animal has a fleece or hair coat long enough); however, there is no 
evidence of these being formally evaluated in the literature.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in on-animal sensors for monitoring livestock﻿
11
4 Sensors
There is an obvious and inextricable relationship between the shape and 
attachment of the device and the type of sensor being used to collect the data 
of interest. While there have been many different sensors explored for use in 
monitoring animals, there are a handful that are now regularly used and have 
undergone considerable refinement in their application to livestock. They 
can be very broadly categorised into the different types of data they provide: 
location, activity and movement, and physiological.
4.1 Location sensors
These sensors provide information on either the absolute or relative location 
of an animal. Absolute location relates to an animal’s geographic position 
and is most commonly referenced as latitude or longitude or may also be 
represented as X and Y (and sometimes Z) coordinates. Relative location data 
provide information on an animal’s position relative to features of interest (e.g. 
water point) or other animals.
4.1.1 Global Navigation Satellite Systems
The geo-location technologies that use the network of space-borne satellites 
to provide positional information are collectively known as Global Navigation 
Satellite Systems (GNSSs). There are many national and collaborative 
multinational versions of these technologies; the most commonly referenced 
is the USA-controlled Global Positioning System (GPS). GNSS uses the radio 
signals broadcasted by the network of satellites to geolocate the receiver 
in a process known as trilateration. GNSS has been widely used in livestock 
research (Swain et al., 2011) and is increasingly being used as part of 
commercial animal monitoring systems. While GNSS can provide valuable 
data in most terrestrial environments, one of its key limitations is its current 
level of power consumption, which is relatively high compared to other 
sensors.
4.1.2 Local radio signal-based positioning
Another common form of radio-based location involves the use of OASs which 
emit a signal which is then detected by receivers enabling the location of the 
animal to be calculated. In these systems, the receivers are usually stationary 
antennas positioned in such a way as to optimise the signal reception and 
enable the calculation of the animal’s location through either time of flight 
or signal strength (Hindermann et al., 2020). There are several examples in 


---

﻿Developments in on-animal sensors for monitoring livestock
12
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
the literature of these systems applied to both intensive animal production 
systems (Wolfger et al., 2017) and extensive grazing environments (Menzies 
et al., 2016).
4.1.3 Location by proximity
While some systems are designed to provide an exact and absolute estimate 
of location, simpler technologies have been developed that provide the 
position of an animal relative to another animal or landscape feature. Most of 
these systems have been developed using a radio signal, with the majority of 
modern devices employing the Bluetooth radio protocol. The sensors usually 
consist of both an emitter and receiver and log a ‘contact’ when they come 
into range of each other. The number of contacts logged between individual 
animals is considered to relate to the amount of time they spend with each 
other. This technology has been used to explore social relationships between 
individual animals for a variety of applications, from parturition detection to 
more complex assessments of social structure (Swain and Bishop-Hurley, 2007; 
Paganoni et al., 2020).
4.2 Activity and movement sensors
Some of the earliest sensors used in livestock research consisted of simple 
activity meters or vibration recording devices (Stobbs, 1970). These simple 
devices enabled researchers to autonomously record and understand the 
behavioural patterns of animals. Since this time, the ability to collect high-
resolution movement and activity data has been refined considerably with the 
development of digital systems that can detect a range of movement types and 
record large amounts of high-frequency data.
4.2.1 Inertia Monitoring Units
Inertia Monitoring Units (IMUs) are a combination of different individual 
sensor systems (an accelerometer, gyroscope and magnetometer). Each 
sensor provides a unique piece of data that enables the calculation of an 
animal’s movement patterns and intensity, and when used in conjunction with 
one another, the animal’s movement path and trajectory can be determined 
through a process of dead reckoning. The accelerometer provides a measure 
of the moving force in three directions (for triaxial accelerometers with X, Y 
and Z axes). The gyrometer measures the sensor’s angular velocity by using the 
earth’s gravitational force to determine orientation. Finally, the magnetometer 
provides the direction or bearing of the sensor orientation in relation to the 
earth’s magnetic fields.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in on-animal sensors for monitoring livestock﻿
13
4.2.2 Accelerometer
There is only limited use of IMUs within current OAS systems. Most systems simply 
use data from the accelerometers (without the gyroscope and magnetometer) 
to monitor movement and then translate this into activities of interest. 
Accelerometer data can be collected at a very high temporal resolution and is 
considered to have a relatively low power consumption. These devices are now 
commonly available at affordable prices and are probably the most universally 
applied sensor within livestock sensor systems. One of the key challenges with 
accelerometers is dealing with the large volume of data. Even simple off-the-
shelf systems can record data at over 500 Hz (500 times a second) across three 
perpendicular axes (X, Y and Z). In most cases, researchers and commercial 
developers reduce this data either by sampling at lower frequencies, combining 
multiple axes into a single measure or creating features that summarise data 
across a defined period of time (e.g. 5 s to 5 min), referred to as an epoch.
The data from accelerometer sensors can be used to detect a range of 
common or aberrant behaviours. Accelerometers have been used to distinguish 
between grazing or feeding, standing, walking and lying behaviours (Diosdado 
et al., 2015; Alvarenga et al., 2016; Barwick et al., 2018b; Fogarty et al., 2020). A 
more subtle behaviour, in terms of the movement of the animal, is rumination, 
a highly valuable behaviour in terms of understanding an animal’s health and 
welfare. Many commercial systems in the dairy industry can detect and quantify 
rumination with variable results in independent tests (Wolfger et al., 2015; Pereira 
et al., 2018). Reports of scientific instruments successfully detecting rumination 
in the literature have been largely isolated to headstall or collar deployments 
(Shen et al., 2020; Tamura et al., 2020), although it has been reported that 
rumen-based accelerometers have also been successful (Hamilton et al., 2019).
Probably the most widely used applications for such sensor systems in 
a commercial context are collars and ear tags for the detection of oestrus 
events to improve the timing of artificial insemination. This application relies 
on accelerometer sensors to detect the increased activity associated with 
an oestrus event in dairy cows (Roelofs and Van Erp-van der Kooij, 2018). 
Accelerometers have also been used to detect specific behaviours associated 
with unusual behavioural activities that might provide opportunities for 
management intervention such as parturition events (Smith et al., 2020), 
disease-related behaviours (Tobin et al., 2020) and heat stress events (Davison 
et al., 2020).
4.3 Physiological sensors
There are a range of sensors that have been developed to monitor the 
physiological characteristics of livestock. Perhaps the simplest characteristic to 


---

﻿Developments in on-animal sensors for monitoring livestock
14
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
measure, and one of most interest to the livestock industry to date, is body 
temperature. There are numerous examples of internal sensors such as rumen 
boluses, rectal or vaginal implants being used to provide measures of body 
temperature (Koltes et al., 2018; Lees et al., 2019; Baida et al., 2021). There 
is some conjecture around the interpretation of each deployment mode’s 
data in relation to what it actually measures, whether core body or peripheral 
temperature (Godyń et al., 2019). Two types of ear tag sensors have been 
developed for commercial use. The first involves an ear-tag-mounted sensor 
with a probe that is placed in the ear canal (McCorkell et al., 2014), and the 
second is mounted on the ear and measures the ear surface temperature 
(Koltes et al., 2018). While the collection of ear surface temperature is likely to 
be the easiest and less intrusive of all systems, the relationship between ear 
surface temperature and core body temperature remains poorly understood. 
Subcutaneous temperature sensors have been used in some animals (Koltes 
et al., 2018); however, their widespread application remains limited most likely 
due to concerns around meat contamination should the device inadvertently 
enter the food chain.
Rumen pH is a physiological characteristic that has been extensively 
explored using reticulorumen devices. The primary target for these devices 
has been the detection of acidosis in cattle, a metabolic disorder commonly 
associated with high concentrate diets. While many systems have been 
developed within this research domain, their extension as widespread 
commercial tools remains limited as the pH sensor itself has a limited lifespan 
within the rumen (Hamilton et al., 2019).
One other key physiological sensor type of interest is that which measures 
the heart rate. Several systems have been explored to provide heart rate data 
ranging from electrocardiography (ECG) to photoplethysmography (PPG) 
techniques that are used in modern fitness trackers (Nie et al., 2020). For 
animals in extensive grazing environments, the adaption of these systems to 
an on-animal sensor will likely be necessary. In comparison, intensive livestock 
industries may benefit from heart rate monitor systems adapted to off-
animal sensor systems (e.g. cameras). Heart rate data is of significant interest 
to livestock researchers for a range of reasons, from monitoring welfare to 
understanding the energetics of grazing animals (Laister et al., 2011; Kovács 
et al., 2014). However, its development for commercial situations remains 
isolated to applications within the equine industry where temporary fitment of 
electrodes can be achieved.
4.4 Audio sensors
Audio sensing systems have been explored in the context of off-animal 
deployment modes primarily for the intensive animal industries. In this situation, 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in on-animal sensors for monitoring livestock﻿
15
they have been applied to detect a range of sounds associated with abnormal 
or disease states (Chung et al., 2013; Huang et al., 2019). The development of 
audio sensing in an on-animal form factor remains limited. This is likely due to 
higher levels of processing power required to handle high volumes of audio 
data and the infrequent vocalisations of interest (Bishop et al., 2019). Audio 
sensing could potentially enable the measurement of ingestive behaviours 
and feed intake at pasture (Galli et al., 2006; Sheng et al., 2020), predation 
detection (from alert vocalisations) and mother/offspring interactions. However, 
a significant body of development work remains before these can be realised 
in a commercial context.
4.5 Future sensors that warrant further investigation
There are a handful of sensor systems in development in other industries that 
could have applications within the livestock sector and are worth considering. 
Implantable devices that monitor blood chemistry and metabolites are rapidly 
evolving and have primarily been used in human medicine (Yang, 2018). While 
this technology could provide key insights into stress-related responses of 
animals as a means to improve animal management, the need for surgical 
implantation, high initial costs and challenges around energy management 
may limit short-term adoption in a commercial context. However, it is likely that 
these sensor systems will provide key insights for animal scientists in a research 
context.
5 Energy management for on-animal sensors
Powering on-animal sensor systems remains one of the key challenges for 
developers. The general increase in energy density of storage systems, 
improvements in energy harvesting technologies, along with the reduction in 
power utilisation of sensor systems have resulted in smaller form factor systems 
being achieved. However, there is still room for improvement in this area, 
including two key issues that need to be considered in energy management, 
the storage of energy and where relevant the recharging of this storage system.
5.1 Energy storage
Most on-animal sensor systems integrate an energy storage system. This 
commonly takes the form of a battery that can hold energy (in some form of 
chemistry) for a long period of time and gradually supply it to the sensor system. 
There are some sensor systems reportedly being developed using capacitors 
(where the energy is stored as an electric field as opposed to the chemical 
energy in batteries). Systems reliant on batteries are of two types: rechargeable 


---

﻿Developments in on-animal sensors for monitoring livestock
16
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
(secondary) and non-rechargeable (primary). Many research devices (Trotter 
et al., 2010) and some commercial systems reportedly use primary batteries 
due to their high energy density, where recharging is considered unviable. 
Rechargeable batteries are probably the most widely used system across all 
current commercial and research-grade OAS systems. Within this category, the 
most commonly used chemistry is that based on Lithium, the lightest weight, 
most energy-dense and affordable option.
5.2 Energy harvesting
Recharging batteries or harvesting energy for the direct operation of OASs 
remains another key challenge for the livestock industry. A handful of different 
technologies have been evaluated, including kinetic motion harvesting and 
inductive coupling. However, the only realistic option at this stage appears to be 
the collection of solar radiation using photo-voltaic (PV) technology. All current 
commercial on-animal sensor systems that have an energy harvesting system 
use PV technology (e.g. CeresTag), with small solar panels (PV cells) placed 
on the tag or collar. The use of PV systems on ear tags remains challenging as 
the available area is necessarily smaller and the placement of the tag on the 
ear can cause problems with an orientation towards the sun. Most early ear 
tag sensor systems were developed with the idea of having the device facing 
forward (inside the ear); however, this can result in shading of the tag, which 
reduces energy harvest. PV energy harvest on collars appears a viable option 
as a larger surface area of PV cells can be deployed when compared to ear 
tags.
A key issue with the use of PV energy harvesting is that animals will actively 
seek shade during the hottest parts of the day, which compromises the amount 
of solar energy that can be harvested during these optimal radiation times. 
One alternative for energy harvesting, as previously mentioned, is inductive 
coupling which is thought to provide a feasible option for intensively managed 
animals that can be restrained in a small space (Minnaert et al., 2018).
6 Communication and data transfer
There are several means of retrieving the data from the on-animal sensor, ranging 
from simple manual downloading to real-time radio telecommunications. 
Manual downloading of sensors has been used for many years in the context 
of research and is still used today for the collection of very high-resolution data 
where the transfer would be problematic due to the volume of information 
collected. Data transfer systems can be broadly classified by the distance over 
which they transmit, from short-range local to longer-range terrestrial and 
satellite systems.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in on-animal sensors for monitoring livestock﻿
17
6.1 Short-range terrestrial radio options
There are a number of commercially available systems that use short-range 
radio connections, particularly the Bluetooth, Wi-Fi and Zigbee standards. The 
limitation with these systems is that the animal must be located within the range 
of the receiving antenna. This varies according to the individual platform but is 
generally limited to distances less than 150 m. While useful in some intensive 
livestock industries, these systems pose limitations for use in extensively grazed 
livestock. Despite this, many systems still use short-range terrestrial radio and rely 
either on the animal returning to a common point (e.g. water trough) or as part 
of a network of connected nodes distributed across the landscape. The latter is 
known as a wireless sensor network and consists of a series of nodes that initially 
collect and then ‘hop’ the data using a series of short-range receivers/transmitters 
(Huircán et al., 2010). Short-range radio systems are likely to remain valuable 
options for the intensive livestock industries as the lower power consumption 
and reduced infrastructure costs make them more feasible in these situations.
6.2 Longer-range terrestrial radio options
For animals in extensive grazing systems, longer-range radio connectivity is 
considered more ideal. Generally, these systems work up to a range of 10–20 km, 
but this varies considerably depending on the specific radio system and the 
terrain in which it is deployed. There are a number of radio protocols that have 
been used in this context, but the most common is the Low-power Long-range 
Wide Area Network (LoRaWAN, commonly shortened to LoRa). LoRa radio 
connectivity has been used in many of the current commercially available 
on-animal sensor systems (e.g. Moovement, Smart Paddock and Cattle Watch); 
however, the objective assessment of these systems remains lacking in the 
literature. Other similar radio protocols such as the proprietary Sigfox platform 
have also been used for communications, but with less wide application.
6.3 Satellite-based radio options
While satellite communication has been frequently used in a research context, 
its application in commercial systems has been limited. Some systems use 
satellites to transfer data to the cloud once it is collected from the field (using a 
LoRa system). Recent trials with direct to low earth orbit satellite communication 
from an ear tag have been successful (Bishop-Hurley, 2021) and are currently 
used in at least one commercial system (CeresTag).
6.4 Hybrid communication systems
Some systems have been proposed and developed which integrate different 
components of various communication platforms to form an optimal solution. 


---

﻿Developments in on-animal sensors for monitoring livestock
18
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Perhaps the most common is the use of short-range communication ear tags 
(deployed on many animals) with a single animal carrying a collar that acts as 
a mobile gateway. This system allows for the deployment of a large number 
of low-cost and low-energy usage devices with short-range data transfer, 
combined with a small number of higher-cost, higher-energy usage devices 
that handle data transfer over a long range.
7 Data management, reduction and analysis
The management of data and analysis is dealt with in detail elsewhere in this 
book; however, it is worthwhile discussing the relationship between sensor type, 
energy management, communications and the challenge of data processing and 
analysis. The volume of data produced by sensors varies greatly and is sometimes 
limited by the energy demand. For example, GNSS has relatively large power 
consumption and as a result many devices are programmed to collect location 
data sparingly. Conversely, accelerometer sensors have a relatively low power 
usage and, consequently, are frequently run continuously and at a sub-second 
rate. In terms of data production, GNSS consequently produces only a small 
amount of data while the accelerometer produces large volumes. For those 
sensors that produce large volumes of data, a common strategy is to reduce it 
by summarising the data over a period of time. In the case of accelerometers, 
a number of ‘features’ are often calculated. These features range from simple 
summations of the three axes over time (e.g. signal magnitude area) to more 
complex algorithms (e.g. energy and entropy). This on-device algorithm 
computation is commonly referred to as edge computing (Hu et al., 2016), and 
the summarised output can be more efficiently communicated as the volume of 
data is reduced compared to the original raw data.
8 Applications of on-animal sensors
Although other chapters in this book deal with specific applications of OASs, 
it is worthwhile exploring and summarising the broad range of uses reported 
within the various livestock industries. When OASs were first applied, it was 
primarily undertaken in the context of research with the purpose of providing 
data to answer scientific questions. As the focus shifted to application on-farm, 
many new applications of OASs have been both reported and proposed.
8.1 Applications in the intensive small animal industries (pigs 
and poultry)
For the intensive industries, particularly those where animals are raised in 
concentrated housed systems, the potential for OASs might not be as great as 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in on-animal sensors for monitoring livestock﻿
19
in other industries. Given the number of animals per unit area, other monitoring 
systems, particularly off-animal systems (cameras, image analysis and audio 
sensing), may be a more efficient means of collecting the required information.
Accelerometer sensors have been used to classify a range of pig behaviours 
including parturition-related activities (Thompson et al., 2019). While collars 
have been used to detect different behaviours (Escalante et al., 2013), their 
practical use outside of research remains questionable. Applications in the pig 
industry have focussed on disease and welfare detection (Chapa et al., 2020). 
Although reports of on-animal sensors deployed in commercial pig systems 
can be found in the literature (e.g. ear tag, Chapa et al., 2020), there are no 
known industry-ready systems available for this species.
The use of OASs in chicken, turkey, duck and other avian species has been 
limited to more novel research applications such as using small RFID-based 
monitoring systems to detect nest use, feeding and range use (Li et al., 2020). 
Much of the sensor-based research in this sector has used off-animal sensors 
with a particular focus on image analysis and audio monitoring (Rowe et al., 
2019).
8.2 Applications in the intensive large animal industries 
(housed dairy and beef feedlots)
The use of OASs in intensive large animal industries represents the most 
mature commercial market of on-animal sensor technology. There are several 
key drivers of this: first, the individual animals are often higher in value, making 
it more economically feasible; second, the data transfer requires less power as 
the reading antennas can be placed close to the animals. This means a smaller 
device can be developed as large power sources are not required.
Intensive dairy producers currently use OASs, including ear tag, collar 
and leg-borne sensors to detect oestrus and improve the timing of artificial 
insemination (Roelofs and Van Erp-van der Kooij, 2018). Maltz (2020) provides 
a good review and discussion of the success of sensors used for oestrus 
detection in the dairy industry. Other applications in the dairy industry include 
the detection of diseases such as mastitis, lameness, metritis and metabolic 
disorders (Rutten et al., 2013). The current challenge is that these issues are 
generally not exclusively detected and identified but rather a general alert 
to aberrant behaviour is provided, requiring investigation by the manager to 
determine a final diagnosis (Eckelkamp, 2019). Further discussion around the 
use of OASs in the dairy industry can be found in Michie et al. (2020) and Knight 
(2020a,b).
While the use of OASs in intensive beef feedlots is less developed, several 
studies have demonstrated the ability of OASs to detect key health issues. 
One of the main targets has been the detection of Bovine Respiratory Disease 


---

﻿Developments in on-animal sensors for monitoring livestock
20
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
(BRD). Although the results of studies using sensors to detect BRD have been 
mixed (McCorkell et al., 2014), there is a growing belief that this disease can be 
effectively detected using OASs (Marchesini et al., 2018). As of yet, there has 
not been widespread uptake of sensors in this industry, possibly due to the cost 
of the systems available.
8.3 On-animal sensors in the extensive animal industries
The development of OASs in large-scale extensive grazing systems is in its 
infancy. One of the key limitations is the challenge of achieving low power 
radio communication across the large landscapes common in grazing 
production systems. These large landscapes often come with other challenges, 
including variation in topography and environment. Despite these challenges, 
there are many systems currently in development or in the early stages of 
commercialisation.
There have been numerous applications proposed for OASs in the grazing 
sector in both research and commercial contexts. It is worth noting that there 
are differences between the applications developed for research purposes and 
those being developed for use by producers in the day-to-day management 
of their livestock. This often causes confusion amongst commercial developers 
and producers as the promotion of research applications appears irrelevant to 
commercial livestock managers.
8.3.1 Cattle
In the context of research, there have been ample studies using OASs in 
extensive beef cattle research (Swain et al., 2011; Bailey et al., 2018). These 
have focussed on quantifying the various behaviours of grazing cattle (Guo 
et al., 2009; Hamilton et al., 2019; Sprinkle et al., 2020) and then using this data 
to answer broader research questions around: landscape utilisation (Ganskopp 
and Bohnert, 2009), the impact of imposed treatments (Bailey et al., 2008), 
effect of pasture availability (Manning et al., 2017a,b), behavioural changes 
caused by naturally occurring events (Laporte et al., 2010) or even complex 
relationships between genetics and animal behaviour (Bailey et al., 2015).
The application of sensors as a management tool for producers has 
been less well explored. There are examples of specific applications being 
developed to monitor some key animal behaviours that would prove useful for 
bull-mounting activity (Abell et al., 2017), infectious disease detection (Tobin 
et al., 2020), drinking behaviour (Williams et al., 2020) and feeding behaviour 
as animals become nutritionally challenged (Roberts et al., 2015). However, 
producer surveys (Trotter et al., 2018) suggest that there may be many more 
ways in which these systems could bring value to the beef sector including the 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in on-animal sensors for monitoring livestock﻿
21
location of animals to improve the efficiency of mustering, detection of calving, 
prevention of stock theft, predation detection, monitoring for plant toxicity 
issues, assisting in feed supplementation decisions and genetic matching of 
cows and calves.
8.3.2 Sheep and goats
The use of OASs for smaller ruminants has largely focussed on research 
applications with the development of commercial systems for sheep and 
goats limited. Like cattle, there are numerous reports of sensors being used 
to classify the normal behaviours (e.g. grazing, lying, standing, walking and 
ruminating) of small ruminants (Umstatter et al., 2008; Giovanetti et al., 2017; 
Fogarty et al., 2018; Mansbridge et al., 2018; Sakai et al., 2019). More complex 
research applications have included the exploration of energy expenditure 
while grazing (Animut et al., 2005), parent and offspring interactions (Broster 
et al., 2012), spatial landscape utilisation (Freire et al., 2012; Akasbi et al., 2013) 
and response to climatic challenges (Thomas et al., 2008). Further insights into 
the development of sensor systems for small ruminants can be found in the 
review by Caja et al. (2020).
In the context of developing sensor systems for producers to use, there 
has been a number of studies exploring key issues such as the detection of 
lambing events (Dobos et al., 2014), infectious disease detection (Falzon et al., 
2013), oestrus detection (Fogarty et al., 2015), predation detection (Manning 
et al., 2014), identification of lameness (Barwick et al., 2018a) and prediction 
of intake at pasture (Giovanetti et al., 2020). The survey undertaken by Trotter 
et al. (2018) indicated a range of other applications useful to sheep producers 
including general welfare monitoring, detection of stock theft, genetic matching 
of ewes and lambs, timing of grazing rotations and ensuring the animals have 
access to drinking water. As these technologies become commercially viable, it 
is almost certain that producers will find a range of other applications and uses 
that will bring value to extensively grazed sheep and goats.
9 Future trends
At a technical level, there are several innovations in the development of specific 
sensors and the way in which data are managed that will likely bring significant 
value to both researchers and ultimately the industry as OASs evolve.
The development of sensors that focus on more specific and measurable 
behaviours, physiological characteristics and/or metabolites will obviously 
continue to leverage the development in human-related research. Some of the 
emerging technologies of particular interest include the direct measurement 
of the heart rate, which has many applications from energetics research 


---

﻿Developments in on-animal sensors for monitoring livestock
22
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
for improved production efficiency (Brosh et al., 2006) to stress and welfare 
assessment (Nie et al., 2020). Another key suite of sensors that will continue 
to evolve are those capable of directly monitoring the metabolic state of 
animals either directly or by inference. While implantable technologies 
remain a challenge for the livestock industries because of potential food chain 
contamination, the value of the data provided by these systems will keep them 
in consideration in the future.
One of the key future trends of livestock sensing systems will be the 
integration of data from multiple sensor systems to provide the key information 
being sought by both researchers and producers. There are some early 
examples of different types of on-animal sensor data being integrated 
including multiple site deployments of accelerometers (Thompson et al., 2019), 
integration of GNSS and magnetometer sensors (Guo et al., 2009), GNSS with 
accelerometer data (Brennan et al., 2021) and the integration of location data 
and accelerometer sensors for dairy cattle (Benaissa et al., 2020). In terms of 
detecting and diagnosing key behaviours or events in livestock, the integration 
of data from OASs with data from off-animal sensors will likely expand in the 
future. Some early examples of this research include where: OASs have been 
integrated with a range of milk characteristics, feed and water intake and body 
weight to detect mastitis and lameness in dairy cattle (Post et al., 2020); and 
GNSS, accelerometer and weather data were integrated to detect lambing 
events in sheep (Fogarty et al., 2021).
As the technical development of OASs will undoubtedly continue, their 
use will also expand. There are several key applications that are emerging 
drivers of this sector. The use of these devices is being explored by regulatory 
agencies seeking to monitor the location, behaviour and state of livestock. 
There are several government agencies already using RFID systems to 
monitor the movement of animals for biosecurity and market integrity. The 
potential to improve the functionality of these systems to more complex 
systems including GNSS and/or accelerometer is obvious; however, the path 
to realising widespread adoption remains challenging. Another key driver of 
this technology is product authentication. There are now numerous livestock 
products sold under a marketing claim ranging from ‘grass-fed’ to enhanced 
welfare management. On-animal sensor systems provide an opportunity to 
validate these market claims, particularly for those relating to animal welfare 
(Fogarty et al., 2019; Chapa et al., 2020; Maroto Molina et al., 2020; Manning 
et al., 2021) and are likely to see significant research and development into the 
future.
As OASs transform from research tools into readily available and affordable 
systems for livestock producers, there is likely to be a significant increase in 
the adoption of these systems. Already, there is a widespread utilisation in the 
intensive and high-value animal industries, particularly dairy. As these systems 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in on-animal sensors for monitoring livestock﻿
23
become cheaper and able to work across larger and more varied landscapes, 
they will almost certainly become more attractive to producers in all animal 
industries, firstly for beef cattle and then smaller ruminants. However, the 
timelines for likely adoption will always be limited by the technical feasibility 
of systems and the benefits brought to the producer. The economic benefits 
of OASs remain largely unexplored. Systems may have several applications 
improving financial benefits through a number of cost savings and/or 
productivity increases, making the economic analysis of benefits complex. In 
addition, there are many non-financial benefits of these systems. Numerous 
producers, having been exposed to the concept of OASs and the real-time data 
they provide, commented that there is a significant component of increased 
‘peace of mind’ of knowing where their animals are and that they are in a 
satisfactory state.
The potential for OASs to transform the livestock industries is enormous. 
However, the research community and commercial technology developers 
need to concentrate their efforts on understanding what data and information 
are required by commercial producers to improve farm decision making and 
provide the benefits that these systems promise. The industry has evolved 
in many ways since we first started using cow bells, and this new generation 
technologies are the key to further revolution.
10 References
Abell, K. M., Theurer, M. E., Larson, R. L., White, B. J., Hardin, D. K. and Randle, R. F. 
2017. Predicting bull behavior events in a multiple-sire pasture with video analysis, 
accelerometers, and classification algorithms. Computers and Electronics in 
Agriculture 136:221–227.
Akasbi, Z., Oldeland, J., Dengler, J. and Finckh, M. 2013. Analysis of GPS trajectories 
to assess goat grazing pattern and intensity in Southern Morocco. The Rangeland 
Journal 34(4):415–427.
Alvarenga, F. A. P., Borges, I., Palkovič, L., Rodina, J., Oddy, V. H. and Dobos, R. C. 2016. 
Using a three-axis accelerometer to identify and classify sheep behaviour at pasture. 
Applied Animal Behaviour Science 181:91–99.
Animut, G., Goetsch, A. L., Aiken, G. E., Puchala, R., Detweiler, G., Krehbiel, C. R., Merkel, 
R. C., Sahlu, T., Dawson, L. J., Johnson, Z. B. and Gipson, T. A. 2005. Grazing behavior 
and energy expenditure by sheep and goats co-grazing grass/forb pastures at three 
stocking rates. Small Ruminant Research 59(2–3):191–201.
Baida, B. E. L., Swinbourne, A. M., Barwick, J., Leu, S. T. and van Wettere, W. H. 2021. 
Technologies for the automated collection of heat stress data in sheep. Animal 
Biotelemetry 9(1):1–15.
Bailey, D. W., Lunt, S., Lipka, A., Thomas, M. G., Medrano, J. F., Cánovas, A., Rincon, G., 
Stephenson, M. B. and Jensen, D. 2015. Genetic influences on cattle grazing 
distribution: association of genetic markers with terrain use in cattle. Rangeland 
Ecology and Management 68(2):142–149.


---

﻿Developments in on-animal sensors for monitoring livestock
24
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Bailey, D. W., Trotter, M. G., Knight, C. W. and Thomas, M. G. 2018. Use of GPS tracking 
collars and accelerometers for rangeland livestock production research. Translational 
Animal Science 2(1):81–88.
Bailey, D. W., VanWagoner, H. C., Weinmeister, R. and Jensen, D. 2008. Comparison of low 
moisture blocks and salt for manipulating grazing patterns of beef cows. Journal of 
Animal Science 86(5):1271–1277.
Barwick, J., Lamb, D., Dobos, R., Schneider, D., Welch, M. and Trotter, M. 2018a. Predicting 
lameness in sheep activity using tri-axial acceleration signals. Animals: An Open 
Access Journal from MDPI 8(1):12.
Barwick, J., Lamb, D. W., Dobos, R., Welch, M. and Trotter, M. 2018b. Categorising sheep 
activity using a tri-axial accelerometer. Computers and Electronics in Agriculture 
145:289–297.
Benaissa, S., Tuyttens, F. A. M., Plets, D., Cattrysse, H., Martens, L., Vandaele, L., Joseph, 
W. and Sonck, B. 2019. Classification of ingestive-related cow behaviours using 
RumiWatch halter and neck-mounted accelerometers. Applied Animal Behaviour 
Science 211:9–16.
Benaissa, S., Tuyttens, F. A. M., Plets, D., Trogh, J., Martens, L., Vandaele, L., Joseph, W. 
and Sonck, B. 2020. Calving and estrus detection in dairy cattle using a combination 
of indoor localization and accelerometer sensors. Computers and Electronics in 
Agriculture 168:105153.
Bewley, J. M. and Schutz, M. M. 2010. Recent studies using a reticular bolus system for 
monitoring dairy cattle core body temperature. In: Proceedings of the First North 
Annuaire Conference, Precision Dairy Management, Toronto, Canada, pp. 218–219.
Bishop, J. C., Falzon, G., Trotter, M., Kwan, P. and Meek, P. D. 2019. Livestock vocalisation 
classification in farm soundscapes. Computers and Electronics in Agriculture 
162:531–542.
Bishop-Hurley, G. 2021. Preliminary test results of a sensor ear tag with satellite radio 
communication - CSIRO Australia. In: Trotter, M. (Ed.). Rockhampton.
Brennan, J., Johnson, P. and Olson, K. 2021. Classifying season long livestock grazing 
behavior with the use of a low-cost GPS and accelerometer. Computers and 
Electronics in Agriculture 181:105957.
Brosh, A., Henkin, Z., Ungar, E. D., Dolev, A., Orlov, A., Yehuda, Y. and Aharoni, Y. 2006. 
Energy cost of cows’ grazing activity: Use of the heart rate method and the 
Global Positioning System for direct field estimation. Journal of Animal Science 
84(7):1951–1967.
Broster, J. C., Rathbone, D. P., Robertson, S. M., King, B. J. and Friend, M. A. 2012. Ewe 
movement and ewe-lamb contact levels in shelter are greater at higher stocking 
rates. Animal Production Science 52(7):502–506.
Burdick, N. C., Carroll, J. A., Dailey, J. W., Randel, R. D., Falkenberg, S. M. and Schmidt, T. 
B. 2012. Development of a self-contained, indwelling vaginal temperature probe for 
use in cattle research. Journal of Thermal Biology 37(4):339–343.
Caja, G., Castro-Costa, A., Salama, A. A. K., Oliver, J., Baratta, M., Ferrer, C. and Knight, C. 
H. 2020. Sensing solutions for improving the performance, health and wellbeing of 
small ruminants. Journal of Dairy Research 87(S1):34–46.
Champion, R. A., Rutter, S. M. and Penning, P. D. 1997. An automatic system to monitor 
lying, standing and walking behaviour of grazing animals. Applied Animal Behaviour 
Science 54(4):291–305. doi: 10.1016/S0168-1591(96)01210-5.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in on-animal sensors for monitoring livestock﻿
25
Chapa, J. M., Maschat, K., Iwersen, M., Baumgartner, J. and Drillich, M. 2020. Accelerometer 
systems as tools for health and welfare assessment in cattle and pigs–A review. 
Behavioural Processes 181:104262.
Chung, H., Li, J., Kim, Y., Van Os, J. M. C., Brounts, S. H. and Choi, C. Y. 2020. Using 
implantable biosensors and wearable scanners to monitor dairy cattle’s core body 
temperature in real-time. Computers and Electronics in Agriculture 174:105453.
Chung, Y., Oh, S., Lee, J., Park, D., Chang, H. H. and Kim, S. 2013. Automatic detection and 
recognition of pig wasting diseases using sound data in audio surveillance systems. 
Sensors 13(10):12929–12942.
Cuthill, I. 1991. Field experiments in animal behaviour: Methods and ethics. Animal 
Behaviour 42(6):1007–1014.
Davison, C., Michie, C., Hamilton, A., Tachtatzis, C., Andonovic, I. and Gilroy, M. 2020. 
Detecting heat stress in dairy cattle using neck-mounted activity collars. Agriculture 
10(6):210.
Dijkstra, J., Van Gastelen, S., Dieho, K., Nichols, K. and Bannink, A. 2020. Review: Rumen 
sensors: Data and interpretation for key rumen metabolic processes. Animal: An 
International Journal of Animal Bioscience 14(S1):s176–s186.
Diosdado, J. A. V., Barker, Z. E., Hodges, H. R., Amory, J. R., Croft, D. P., Bell, N. J. and 
Codling, E. A. 2015. Classification of behaviour in housed dairy cows using an 
accelerometer-based activity monitoring system. Animal Biotelemetry 3(1):15.
Dobos, R. C., Dickson, S., Bailey, D. W. and Trotter, M. G. 2014. The use of GNSS technology 
to identify lambing behaviour in pregnant grazing Merino ewes. Animal Production 
Science 54(10):1722–1727.
DuBois, C., Zakrajsek, E., Haley, D. B. and Merkies, K. 2015. Validation of triaxial 
accelerometers to measure the lying behaviour of adult domestic horses. Animal: 
An International Journal of Animal Bioscience 9(1):110–114. doi: 10.1017/
S175173111400247X.
Eckelkamp, E. A. 2019. Invited review: Current state of wearable precision dairy 
technologies in disease detection. Applied Animal Science 35(2):209–220.
Escalante, H. J., Rodriguez, S. V., Cordero, J., Kristensen, A. R. and Cornou, C. 2013. Sow-
activity classification from acceleration patterns: A machine learning approach. 
Computers and Electronics in Agriculture 93:17–26.
Falzon, G., Schneider, D., Trotter, M. and Lamb, D. W. 2013. Correlating movement 
patterns of merino sheep to faecal egg counts using global positioning 
system tracking collars and functional data analysis. Small Ruminant Research 
111(1):171–174.
Fogarty, E. S., Manning, J. K., Trotter, M. G., Schneider, D. A., Thomson, P. C., Bush, R. D. and 
Cronin, G. M. 2015. GNSS technology and its application for improved reproductive 
management in extensive sheep systems. Animal Production Science 55(10):1272–
1280. doi: 10.1071/AN14032.
Fogarty, E., Swain, D., Cronin, G. and Trotter, M. 2019. A systematic review of the potential 
uses of on-animal sensors to monitor the welfare of sheep evaluated using the Five 
Domains Model as a framework. Animal Welfare 28(4):407–420.
Fogarty, E. S., Swain, D. L., Cronin, G. and Trotter, M. 2018. Autonomous on-animal sensors 
in sheep research: A systematic review. Computers and Electronics in Agriculture 
150:245–256.
Fogarty, E. S., Swain, D. L., Cronin, G. M., Moraes, L. E., Bailey, D. W. and Trotter, M. 2021. 
Developing a simulated online model that integrates GNSS, accelerometer and 


---

﻿Developments in on-animal sensors for monitoring livestock
26
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
weather data to detect parturition events in grazing sheep: A machine learning 
approach. Animals: An Open Access Journal from MDPI 11(2):303.
Fogarty, E. S., Swain, D. L., Cronin, G. M., Moraes, L. E. and Trotter, M. 2020. Behaviour 
classification of extensively grazed sheep using machine learning. Computers and 
Electronics in Agriculture 169:105175.
Freire, R., Swain, D. L. and Friend, M. A. 2012. Spatial distribution patterns of sheep 
following manipulation of feeding motivation and food availability. Animal: An 
International Journal of Animal Bioscience 6(5):846–851.
Galli, J. R., Cangiano, C. A., Demment, M. W. and Laca, E. A. 2006. Acoustic monitoring 
of chewing and intake of fresh and dry forages in steers. Animal Feed Science and 
Technology 128(1–2):14–30.
Ganskopp, D. C. and Bohnert, D. W. 2009. Landscape nutritional patterns and 
cattle distribution in rangeland pastures. Applied Animal Behaviour Science 
116(2–4):110–119.
Giovanetti, V., Cossu, R., Molle, G., Acciaro, M., Mameli, M., Cabiddu, A., Serra, M. G., 
Manca, C., Rassu, S. P. G., Decandia, M. and Dimauro, C. 2020. Prediction of bite 
number and herbage intake by an accelerometer-based system in dairy sheep 
exposed to different forages during short-term grazing tests. Computers and 
Electronics in Agriculture 175:105582.
Giovanetti, V., Decandia, M., Molle, G., Acciaro, M., Mameli, M., Cabiddu, A., Cossu, R., 
Serra, M. G., Manca, C., Rassu, S. P. G. and Dimauro, C. 2017. Automatic classification 
system for grazing, ruminating and resting behaviour of dairy sheep using a tri-axial 
accelerometer. Livestock Science 196:42–48.
Godyń, D., Herbut, P. and Angrecka, S. 2019. Measurements of peripheral and deep body 
temperature in cattle–A review. Journal of Thermal Biology 79:42–49.
Guo, Y., Poulton, G., Corke, P., Bishop-Hurley, G. J., Wark, T. and Swain, D. L. 2009. Using 
accelerometer, high sample rate GPS and magnetometer data to develop a cattle 
movement and behaviour model. Ecological Modelling 220(17):2068–2075.
Hamilton, A. W., Davison, C., Tachtatzis, C., Andonovic, I., Michie, C., Ferguson, H. J., 
Somerville, L. and Jonsson, N. N. 2019. Identification of the rumination in cattle 
using support vector machines with motion-sensitive bolus sensors. Sensors 
19(5):1165.
Hindermann, P., Nüesch, S., Früh, D., Rüst, A. and Gygax, L. 2020. High precision real-time 
location estimates in a real-life barn environment using a commercial ultra wideband 
chip. Computers and Electronics in Agriculture 170:105250.
Hu, W., Gao, Y., Ha, K., Wang, J., Amos, B., Chen, Z., Pillai, P. and Satyanarayanan, M. 2016. 
Quantifying the impact of edge computing on mobile applications. In: Proceedings 
of the 7th ACM SIGOPS Asia-Pacific Workshop on Systems, p. 1–8.
Huang, J., Wang, W. and Zhang, T. 2019. Method for detecting avian influenza disease of 
chickens based on sound analysis. Biosystems Engineering 180:16–24.
Huircán, J. I., Muñoz, C., Young, H., Von Dossow, L., Bustos, J., Vivallo, G. and Toneatti, 
M. 2010. ZigBee-based wireless sensor network localization for cattle monitoring 
in grazing fields. Computers and Electronics in Agriculture 74(2):258–264. doi: 
10.1016/j.compag.2010.08.014.
Hulbert, I. A. R., Wyllie, J. T. B., Waterhouse, A., French, J. and McNulty, D. 1998. A note on 
the circadian rhythm and feeding behaviour of sheep fitted with a lightweight GPS 
collar. Applied Animal Behaviour Science 60(4):359–364.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in on-animal sensors for monitoring livestock﻿
27
Ipema, A. H., Goense, D., Hogewerf, P. H., Houwers, H. W. J. and Van Roest, H. 2008. Pilot 
study to monitor body temperature of dairy cows with a rumen bolus. Computers 
and Electronics in Agriculture 64(1):49–52.
Kamphuis, C., DelaRue, B., Burke, C. R. and Jago, J. 2012. Field evaluation of 2 collar-
mounted activity meters for detecting cows in estrus on a large pasture-grazed dairy 
farm. Journal of Dairy Science 95(6):3045–3056.
Kiddy, C. A. 1977. Variation in physical activity as an indication of estrus in dairy cows. 
Journal of Dairy Science 60(2):235–243.
Knight, C. H. 2020a. DairyCare ‘blueprint for action’: Husbandry for wellbeing. Journal of 
Dairy Research 87(S1):1–8.
Knight, C. H. 2020b. Review: Sensor techniques in ruminants: More than fitness trackers. 
Animal: An International Journal of Animal Bioscience 14(S1):s187–s195.
Koltes, J. E., Koltes, D. A., Mote, B. E., Tucker, J. and Hubbell, D. S. III. 2018. Automated 
collection of heat stress data in livestock: New technologies and opportunities. 
Translational Animal Science 2(3):319–323.
Kovács, L., Jurkovich, V., Bakony, M., Szenci, O., Póti, P. and Tozser, J. 2014. Welfare 
implication of measuring heart rate and heart rate variability in dairy cattle: Literature 
review and conclusions for future research. Animal: An International Journal of 
Animal Bioscience 8(2):316–330.
Krieger, S., Sattlecker, G., Kickinger, F., Auer, W., Drillich, M. and Iwersen, M. 2018. 
Prediction of calving in dairy cows using a tail-mounted tri-axial accelerometer: A 
pilot study. Biosystems Engineering 173:79–84.
Laister, S., Stockinger, B., Regner, A.-M., Zenger, K., Knierim, U. and Winckler, C. 2011. 
Social licking in dairy cattle—Effects on heart rate in performers and receivers. 
Applied Animal Behaviour Science 130(3–4):81–90.
Laporte, I., Muhly, T. B., Pitt, J. A., Alexander, M. and Musiani, M. 2010. Effects of wolves on 
elk and cattle behaviors: Implications for livestock production and wolf conservation. 
PLoS ONE 5(8):e11954.
Lee, Y., Bok, J. D., Lee, H. J., Lee, H. G., Kim, D., Lee, I., Kang, S. K. and Choi, Y. J. 2016. 
Body temperature monitoring using subcutaneously implanted thermo-loggers 
from holstein steers. Asian-Australasian Journal of Animal Sciences 29(2):299–306.
Lees, A. M., Sejian, V., Lees, J. C., Sullivan, M. L., Lisle, A. T. and Gaughan, J. B. 2019. 
Evaluating rumen temperature as an estimate of core body temperature in 
Angus feedlot cattle during summer. International Journal of Biometeorology 
63(7):939–947.
Li, N., Ren, Z., Li, D. and Zeng, L. 2020. Review: Automated techniques for monitoring 
the behaviour and welfare of broilers and laying hens: Towards the goal of 
precision livestock farming. Animal: An International Journal of Animal Bioscience 
14(3):617–625.
Mac, S. 2017. Evaluating the Ability to Detect Calving Time in Dairy Cattle Using a Precision 
Technology That Monitors Tail Movement.Available at: https://digitalcommons​
.murraystate​.edu​/postersatthecapitol​/2018​/UK​/5/,
Maltz, E. 2020. Individual dairy cow management: Achievements, obstacles and 
prospects. Journal of Dairy Research 87(2):145–157.
Manning, J., Cronin, G., González, L., Hall, E., Merchant, A. and Ingram, L. 2017a. The 
behavioural responses of beef cattle (Bos taurus) to declining pasture availability 
and the use of GNSS technology to determine grazing preference. Agriculture 
7(5):45.


---

﻿Developments in on-animal sensors for monitoring livestock
28
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Manning, J., Power, D. and Cosby, A. 2021. Legal complexities of animal welfare in 
Australia: do on-animal sensors offer a future option? Animals: An Open Access 
Journal from MDPI 11(1):91.
Manning, J. K., Cronin, G. M., González, L. A., Hall, E. J. S., Merchant, A. and Ingram, L. J. 
2017b. The effects of global navigation satellite system (GNSS) collars on cattle (Bos 
taurus) behaviour. Applied Animal Behaviour Science 187:54–59.
Manning, J. K., Fogarty, E. S., Trotter, M. G., Schneider, D. A., Thomson, P. C., Bush, R. 
D. and Cronin, G. M. 2014. A pilot study into the use of global navigation satellite 
system technology to quantify the behavioural responses of sheep during simulated 
dog predation events. Animal Production Science 54(10):1676–1681. doi: 10.1071/
AN14221.
Mansbridge, N., Mitsch, J., Bollard, N., Ellis, K., Miguel-Pacheco, G. G., Dottorini, T. and 
Kaler, J. 2018. Feature selection and comparison of machine learning algorithms in 
classification of grazing and rumination behaviour in sheep. Sensors 18(10):3532.
Marchesini, G., Mottaran, D., Contiero, B., Schiavon, E., Segato, S., Garbin, E., Tenti, S. 
and Andrighetto, I. 2018. Use of rumination and activity data as health status and 
performance indicators in beef cattle during the early fattening period. Veterinary 
Journal 231:41–47.
Maroto Molina, F., Pérez Marín, C. C., Molina Moreno, L., Agüera Buendía, E. I. and 
Pérez Marín, D. C. 2020. Welfare Quality® for dairy cows: Towards a sensor-based 
assessment. Journal of Dairy Research 87(S1):28–33.
McCorkell, R., Wynne-Edwards, K., Windeyer, C., Schaefer, A. and UCVM Class of 2013 
2014. Limited efficacy of Fever Tag® temperature sensing ear tags in calves with 
naturally occurring bovine respiratory disease or induced bovine viral diarrhea virus 
infection. The Canadian Veterinary Journal 55(7):688–690.
McLennan, K. M. 2018. Why pain is still a welfare issue for farm animals, and how facial 
expression could be the answer. Agriculture 8(8):127.
Menzies, D., Patison, K. P., Fox, D. R. and Swain, D. L. 2016. A scoping study to assess 
the precision of an automated radiolocation animal tracking system. Computers and 
Electronics in Agriculture 124:175–183.
Michie, C., Andonovic, I., Davison, C., Hamilton, A., Tachtatzis, C., Jonsson, N., Duthie, C. 
A., Bowen, J. and Gilroy, M. 2020. The Internet of Things enhancing animal welfare 
and farm operational efficiency. Journal of Dairy Research 87(S1):20–27.
Miller, G. A., Mitchell, M., Barker, Z. E., Giebel, K., Codling, E. A., Amory, J. R., Michie, 
C., Davison, C., Tachtatzis, C., Andonovic, I. and Duthie, C. A. 2020. Using animal-
mounted sensor technology and machine learning to predict time-to-calving 
in beef and dairy cows. Animal: An International Journal of Animal Bioscience 
14(6):1304–1312.
Minnaert, B., Thoen, B., Plets, D., Joseph, W. and Stevens, N. 2018. Wireless energy 
transfer by means of inductive coupling for dairy cow health monitoring. Computers 
and Electronics in Agriculture 152:101–108.
Mottram, T., Lowe, J., McGowan, M. and Phillips, N. 2008. Technical note: A wireless 
telemetric method of monitoring clinical acidosis in dairy cows. Computers and 
Electronics in Agriculture 64(1):45–48.
Neethirajan, S. 2017. Recent advances in wearable sensors for animal health management. 
Sensing and Bio-Sensing Research 12:15–29.
Nie, L., Berckmans, D., Wang, C. and Li, B. 2020. Is continuous heart rate monitoring of 
livestock a dream or is it realistic? A review. Sensors 20(8):2291.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in on-animal sensors for monitoring livestock﻿
29
Paganoni, B., Macleay, C., van Burgel, A. and Thompson, A. 2020. Proximity sensors fitted 
to ewes and rams during joining can indicate the birth date of lambs. Computers 
and Electronics in Agriculture 170:105249.
Pereira, G. M., Heins, B. J. and Endres, M. I. 2018. Technical note: Validation of an ear-
tag accelerometer sensor to determine rumination, eating, and activity behaviors of 
grazing dairy cattle. Journal of Dairy Science 101(3):2492–2495.
Post, C., Rietz, C., Büscher, W. and Müller, U. 2020. Using sensor data to detect lameness 
and mastitis treatment events in dairy cows: A comparison of classification models. 
Sensors 20(14):3863.
Rahman, A., Smith, D. V., Little, B., Ingham, A. B., Greenwood, P. L. and Bishop-Hurley, 
G. J. 2018. Cattle behaviour classification from collar, halter, and ear tag sensors. 
Information Processing in Agriculture 5(1):124–133.
Reith, S. and Hoy, S. 2012. Relationship between daily rumination time and estrus of dairy 
cows. Journal of Dairy Science 95(11):6416–6420.
Roberts, J., Trotter, M., Schneider, D., Lamb, D., Hinch, G. and Dobos, R. 2015. Daily 
grazing time of free-ranging cattle as an indicator of available feed. In: Proceedings 
of the 7th European Conference on Precision Livestock Farming.
Roelofs, J. and Van Erp-van der Kooij, E. 2018. Estrus detection tools and their 
applicability in cattle: Recent and perspectival situation. Animal Reproduction 
12(3):498–504.
Rowe, E., Dawkins, M. S. and Gebhardt-Henrich, S. G. 2019. A systematic review of precision 
livestock farming in the poultry sector: is technology focussed on improving bird 
welfare? Animals: An Open Access Journal from MDPI 9(9):614.
Rutten, C. J., Velthuis, A. G. J., Steeneveld, W. and Hogeveen, H. 2013. Invited review: 
sensors to support health management on dairy farms. Journal of Dairy Science 
96(4):1928–1952.
Sakai, K., Oishi, K., Miwa, M., Kumagai, H. and Hirooka, H. 2019. Behavior classification of 
goats using 9-axis multi sensors: The effect of imbalanced datasets on classification 
performance. Computers and Electronics in Agriculture 166:105027.
Schleppe, J. B., Lachapelle, G., Booker, C. W. and Pittman, T. 2009. Challenges in the 
design of a GNSS ear tag for feedlot cattle. Computers and Electronics in Agriculture 
70(1):84–95.
Schweinzer, V., Gusterer, E., Kanz, P., Krieger, S., Süss, D., Lidauer, L., Berger, A., Kickinger, 
F., Öhlschuster, M., Auer, W., Drillich, M. and Iwersen, M. 2019. Evaluation of an ear-
attached accelerometer for detecting estrus events in indoor housed dairy cows. 
Theriogenology 130:19–25.
Shen, W., Cheng, F., Zhang, Y., Wei, X., Fu, Q. and Zhang, Y. 2020. Automatic recognition of 
ingestive-related behaviors of dairy cows based on triaxial acceleration. Information 
Processing in Agriculture 7(3):427–443.
Sheng, H., Zhang, S., Zuo, L., Duan, G., Zhang, H., Okinda, C., Shen, M., Chen, K., Lu, M. 
and Norton, T. 2020. Construction of sheep forage intake estimation models based 
on sound analysis. Biosystems Engineering 192:144–158.
Smith, D., McNally, J., Little, B., Ingham, A. and Schmoelzl, S. 2020. Automatic detection 
of parturition in pregnant ewes using a three-axis accelerometer. Computers and 
Electronics in Agriculture 173:105392.
Sprinkle, J. E., Sagers, J. K., Hall, J. B., Ellison, M. J., Yelich, J. V., Brennan, J. R., Taylor, 
J. B. and Lamb, J. B. 2020. Predicting cattle grazing behavior on rangeland using 
accelerometers. Rangeland Ecology and Management 76:157–170.


---

﻿Developments in on-animal sensors for monitoring livestock
30
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Stobbs, T. 1970. Automatic measurement of grazing time by dairy cows on tropical grass 
and legume pastures. Tropical Grasslands 4(3):237–244.
Swain, D. L. and Bishop-Hurley, G. J. 2007. Using contact logging devices to explore 
animal affiliations: Quantifying cow–calf interactions. Applied Animal Behaviour 
Science 102(1–2):1–11.
Swain, D. L., Friend, M. A., Bishop-Hurley, G. J., Handcock, R. N. and Wark, T. 2011. Tracking 
livestock using global positioning systems–Are we still lost? Animal Production 
Science 51(3):167–175.
Tamura, T., Chida, Y. and Okada, K. 2020. Short communication: Detection of mastication 
speed during rumination in cattle using 3-axis, neck-mounted accelerometers and 
fast Fourier transfer algorithm. Journal of Dairy Science 103(8):7180–7187.
Thomas, D. T., Wilmot, M. G., Alchin, M. and Masters, D. G. 2008. Preliminary indications 
that Merino sheep graze different areas on cooler days in the Southern Rangelands 
of Western Australia. Australian Journal of Experimental Agriculture 48(7):889–892.
Thompson, R. J., Matthews, S., Plötz, T. and Kyriazakis, I. 2019. Freedom to lie: how 
farrowing environment affects sow lying behaviour assessment using inertial 
sensors. Computers and Electronics in Agriculture 157:549–557.
Tobin, C., Bailey, D. W., Trotter, M. G. and O’Connor, L. 2020. Sensor based disease 
detection: A case study using accelerometers to recognize symptoms of Bovine 
Ephemeral Fever. Computers and Electronics in Agriculture 175:105605.
Trotter, M., Cosby, A., Manning, J., Thomson, M., Trotter, T., Graz, P., Fogarty, E., Lobb, 
A. and Smart, A. 2018. Demonstrating the Value of Animal Location and Behaviour 
Data in the Red Meat Value Chain. Meat and Livestock Australia Limited. Available 
at: https://www​.mla​.com.
Trotter, M. G., Lamb, D. W., Hinch, G. N. and Guppy, C. N. 2010. Global navigation satellite 
systems (GNSS) livestock tracking: System development and data interpretation. 
Animal Production Science 50(5):616–623.
Umstatter, C., Waterhouse, A. and Holland, J. P. 2008. An automated sensor-based method 
of simple behavioural classification of sheep in extensive systems. Computers and 
Electronics in Agriculture 64(1):19–26.
Ungar, E. D., Nevo, Y., Baram, H. and Arieli, A. 2018. Evaluation of the IceTag leg sensor 
and its derivative models to predict behaviour, using beef cattle on rangeland. 
Journal of Neuroscience Methods 300:127–137.
Williams, L. R., Moore, S. T., Bishop-Hurley, G. J. and Swain, D. L. 2020. A sensor-based 
solution to monitor grazing cattle drinking behaviour and water intake. Computers 
and Electronics in Agriculture 168:105141.
Wolfger, B., Jones, B. W., Orsel, K. and Bewley, J. M. 2017. Technical note: Evaluation 
of an ear-attached real-time location monitoring system. Journal of Dairy Science 
100(3):2219–2224.
Wolfger, B., Timsit, E., Pajor, E. A., Cook, N., Barkema, H. W. and Orsel, K. 2015. Technical 
note: Accuracy of an ear tag-attached accelerometer to monitor rumination and 
feeding behavior in feedlot cattle. Journal of Animal Science 93(6):3164–3168.
Yang, G.-Z. 2018. Implantable Sensors and Systems: From Theory to Practice. Springer, 
Cham.
Zambelis, A., Wolfe, T. and Vasseur, E. 2019. Technical note: Validation of an ear-tag 
accelerometer to identify feeding and activity behaviors of tiestall-housed dairy 
cattle. Journal of Dairy Science 102(5):4536–4540.


---

http://dx.doi.org/10.19103/AS.2021.0090.02
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Chapter 2
Developments in thermal imaging 
techniques to assess livestock health
A. L. Schaefer and N. J. Cook, University of Alberta, Canada
	 1	
Introduction
	 2	
The use of thermal imaging techniques to monitor animal health
	 3	
Accounting for ambient conditions
	 4	
The use of infrared thermography for animal health monitoring
	 5	
The development of infrared thermography technologies
	 6	
Improving diagnostic accuracy
	 7	
Case study: using infrared thermography to identify bovine respiratory 
disease 
	 8	
Conclusions
	 9	
Future trends in research
	10	
Where to look for further information
	11	
References
1 Introduction
As described by O’Brian et al. (2019), precision livestock farming (PLF) is the 
use of advanced technologies to optimize the contribution of each animal in 
achieving production and other objectives. Astill et al. (2020) define PLF as ‘a 
system of farming that optimizes the care and attention that farmed animals 
receive by monitoring animals in real time, ideally resulting in individual 
animal monitoring or at the smallest unit that can be managed’. However, it is 
important to be aware of the importance of monitoring the wider environment 
in which livestock are farmed. Some livestock species such as poultry are very 
sensitive to environmental conditions, particularly ambient temperature (AT) 
and humidity. Infrared (IR) cameras can measure the radiated temperature of a 
poultry flock which can reflect environmental conditions in the barn, as well as 
potential signs of disease in one or more birds or could indicate behavioural 
changes such as clustering activity in pigs that are indicative of disease. It is 
possible, for example, to monitor a whole flock of broiler poultry with a few 
cameras placed on the ceiling of the barn and from the distribution of animals, 


---

﻿Developments in thermal imaging techniques
32
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
determine the position of malfunctioning waterers (Kashiha et al., 2013). A 
broader view, therefore, is that PLF encompasses the close monitoring not 
just of individual animals but groups of animals, the environment and housing 
infrastructure, as well as the integration of these data sources into real-time, 
predictive models of animal health and well-being that continually evolve to 
meet changing conditions (Aerts et al., 2003; Wouters et al 1990).
Using PLF techniques allows farmers or producers to deliver quantitative or 
qualitative improvements in livestock productivity through improved health. Larger 
herd sizes and intensive livestock production practices indicate a greater need for 
automated, high throughput, accurate, real-time, non-invasive and cost-effective 
technologies for monitoring livestock performance and health (Barkema et al., 
2015). PLF requires a regular flow of high-quality data for effective bio-surveillance 
(Gates et al., 2015; Nasirahmadi et al., 2017). As described by Halachmi and 
Guarino (2016), there are many examples of precision farming tools utilized in 
animal agriculture, including electronic milkers, oestrus detectors, rumination tags, 
robot milkers and feed intake monitors. These tools include the use of technologies 
such as infrared thermography (IRT) (Kastberger and Stachl, 2003).
The panel responsible for animal welfare at the European Food Safety 
Authority (AHAW, 2012) has highlighted the importance of on-farm animal-
based measures (ABM) to assess animal health and welfare. In the case of 
poultry, for example, they stated: ‘There is a need for more systematic flock 
monitoring and surveillance programmes in the broiler industry’. In terms of the 
pig industry they noted that ‘in monitoring and surveillance systems some ABM 
may be useful, not only because they can indicate current welfare problems in 
the herd, but because they can also serve as a tool for early detection of findings 
that may indicate a potential, future, negative situation’. In response to these 
concerns, there has been significant research on developing PLF technologies 
specifically for monitoring animal health and welfare. Landmark precision 
farming work in image and auditory analysis has been reported by Sankur et al. 
(1992), Jahns (2006) and Song et al. (2008). Behavioural ethograms and micro-
behaviour signals as well as devices such as accelerometers have been used 
to identify animals with health issues (Bench and Schaefer, 2012; Stewart et al., 
2017). The use of automated facial aspect, kinematic assessment and visible 
wave cameras has proven effective in the identification of health and emotional 
states (Proctor and Carder, 2015; Lambert and Carder, 2019; de Olivier and 
Keeling, 2018; Guesgen and Bench, 2017).
2 The use of thermal imaging techniques to monitor 
animal health
The treatment of a health condition in an animal is almost always preceded 
by a diagnostic assessment. While the technology used for that assessment 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in thermal imaging techniques﻿
33
has changed over time, the use of a thermal biometric measurement has 
remained one of the cornerstones for assessing health in both humans and 
livestock. As described by Hodge (1987), the use of heat signals to identify 
medical problems dates back to at least 400 bc during the time of Hippocrates 
and the Greeks. Measurement of core body temperature is fundamental to the 
veterinary practice for the identification of febrile diseases in animals. Body 
temperature is particularly sensitive to change and closely related to functions 
such as nutrition, reproduction, activity, stress and disease (Sellier et al., 2014). 
The measurement of body surface temperature by techniques such as infrared 
thermography can be used in the detection of disease. There may be a febrile 
response to a systemic infection such as PRRS in pigs (Hu et al., 2013) or a 
localized response to inflammation such as footpad dermatitis in laying hens 
(Jacob et al., 2016) and turkeys (Moe et al., 2018a,b). Feather loss in laying hens 
has several causes, including disease, and is easily detected by IRT due to the 
loss of insulation indicated by temperature (Cook et al., 2006; Zhao et al., 2013).
Sellier et  al. (2014) provide an excellent review of contact and non-
contact methods for measuring animal temperature. Contact sensors have 
been developed to minimize the amount of interaction with human handlers, 
including sensors that can be placed in orifices (e.g. rectum, vagina, ear or 
gastrointestinal tract (GIT)) or implanted subcutaneously or intramuscularly. 
There are, however, serious limitations to the use of contact methods of 
measurement. These devices require additional hardware such as an antenna 
to obtain or transmit data. Retrieval of such devices is also a major problem 
in meat-producing animals because they must either be free of such devices 
prior to slaughter or such devices must be retrieved in the slaughter line which, 
with 1200 pig carcasses per hour in a slaughter line, for example, is potentially 
unsafe and impractical.
An alternative is to measure body surface temperature by non-contact 
methods such as IRT. The surface temperature can provide vital information 
about the physiological state of the animal and, together with the environmental 
context, can be predictive of important biological states such as disease, stress 
and pain. Many papers have compared radiated surface temperature to core 
body temperature, usually in an attempt to validate surface temperature as a 
proxy for core temperature. However, it is a mistake to conflate surface and core 
body temperatures since the surface temperature is at least partly a function 
of thermoregulatory processes to regulate core temperature and is influenced 
by micro-environmental variables such as air velocity as a vector. The radiated 
temperature often exhibits a characteristic biphasic response to infection 
that potentially provides an early warning of infection prior to the diagnostic 
limitations imposed by measuring core body temperature.
Thermal imaging cameras detect radiation in the long-IR range (approx. 
9000–14 000 nm) of the electromagnetic spectrum. They map the temperature 


---

﻿Developments in thermal imaging techniques
34
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
of each of the camera’s pixels to produce a thermogram, that is, a temperature 
map of the surface of an object. There are many parameters and other factors 
that need to be defined in order to obtain thermal images from which useful 
data can be obtained. Typical examples include emissivity, distance and angle 
of the camera to object, exposure time, full or partial frame images, background 
IR radiation, AT and humidity and solar loading. In PLF, the exact parameters will 
depend on the species and housing environment. Other factors that affect IRT 
measurements are the performance characteristics of the camera, for example, 
accuracy, sensitivity, resolution and sampling frequency. The more expensive 
IR cameras have a greater resolution but to what extent this improves decision 
making based on temperature measurements will depend on the circumstances. 
The latest multispectral cameras are capable of imaging in 3D and can express 
surface temperature as a function of surface area. This promises to be a significant 
advance in the interpretation of thermal responses to febrile disease.
Monitoring a potentially large number of individual animals using 
techniques such as thermal imaging technology is a challenge. Though based 
on a relatively small number of animals, Bloch et al. (2019) have demonstrated 
that relatively inexpensive, low-resolution IR cameras can be placed in a feed 
box that can capture thermal images of the heads of poultry broiler birds when 
they take a meal. Cook et al. (2014) have shown that monitoring the temperature 
of an individual pig is possible from cameras placed in an automated feed 
station. Given the current costs of IRT cameras, sentinel feed-boxes equipped 
with IR cameras could be distributed around a barn to obtain a representative 
assessment of the entire flock or herd.
In terms of accuracy of measurement, it is relatively easy to account for 
constraints such as emissivity, reflected IR radiation or camera performance. 
These factors can be accurately measured and algorithms in imaging analysis 
software used to account for them. Much more difficult to control are the 
physiological processes and micro-environmental influences that confound 
the interpretation of surface temperature of living animals. Of the many 
factors that affect thermoregulation, the most common are environment, feed 
consumption, stress, pain, disease, oestrus, pregnancy, parturition and lactation. 
Measurement of radiated temperature can be used to detect and monitor each 
of these biological states.
Homeothermic animals attempt through various physiological processes 
to maintain a relatively constant core body temperature in the face of often 
widely fluctuating ATs. Since animals thermoregulate in response to their 
environment, changes in environmental conditions often result in changes in 
animal temperature. They regulate their body temperature via physiological 
processes that are very specific to different livestock species. Perhaps the most 
important process is by regulating blood flow to the periphery or to specific 
anatomical sites, for example, ears or legs. Factors that affect metabolism also 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in thermal imaging techniques﻿
35
have an impact on an animal’s surface temperature. Consumption of food, in 
terms of amount and composition, results in a feeding heat increment. Body 
temperature also follows a circadian rhythm. Responses to one physiological 
variable can also confound interpretation of the reaction to a different variable. 
As an example, it is sometimes necessary to restrain an animal in order 
to obtain an IR image. However, the act of restraint is likely to be a stressful 
experience that initiates a stress response, including an increase in radiated 
temperature. The act of obtaining the image thus confounds the interpretation 
of the temperature from the image. Much of the research on IRT has addressed 
ways of accounting for these variables to achieve an accurate assessment of an 
animal’s state of health.
3 Accounting for ambient conditions
As noted previously, an automated disease detection system based on 
radiated temperature measurement by IRT must take into account the animal’s 
thermoregulatory response to changing environmental conditions. It is possible 
to input data on AT in either the camera settings or the image analysis software 
to correct the accuracy of the camera for AT. However, this only corrects for 
the camera performance. It does not account for thermoregulatory responses 
of the animals to the environment. Ambient air temperature is known, for 
example, to affect pig surface radiated temperature, and reported correlations 
vary between r = 0.44 and 0.91 depending mainly on three factors: the surface 
area within the image used for extracting temperature measurements, the size 
of the animals, and the ambient conditions (Soerensen and Pedersen, 2015). 
The first two factors can be the same if the entire surface area of the animal is 
used to obtain temperature measurements.
Some of the earliest work on this relationship reported a correlation 
between AT and the mean body surface temperature (MBST) of pigs of 
r  =  0.97. This relationship is described by a linear regression equation 
(MBST = 0.4 × AT + 24.82°C) used to adjust the pig’s temperature for ambient 
conditions (Loughmiller et al., 2001). Based on this formula, subsequent work 
by Loughmiller et al. (2005) adjusted the pig temperature by ± 0.4°C for every 
1°C in AT above or below 20°C. This equation was based on the average MBST 
derived from four pigs housed in an environmental chamber. The relationship 
for individual animals was not presented, and no explanation was given for 
using 20°C as the pivotal temperature to make the adjustments.
The precise relationship between the AT and the pig’s radiated temperature 
should be calculated for individual animals since each animal responds 
differently to environmental conditions. In addition, this relationship depends 
not only on the factors noted previously but also on the physiological state 
of the animal, that is, healthy, diseased, stress, pain, etc. Consequently, the 


---

﻿Developments in thermal imaging techniques
36
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
relationship of the animal’s radiated temperature to the ambient conditions is 
unique for each animal in each situation. Moreover, an animal is a time-varying 
system; the response to a specific situation will not always be the same. That 
is why we call living organisms ‘CITD systems’: complex, individually different, 
time-varying and dynamic (Berckmans, 2006).
It is not possible to obtain the relationship between the ambient and 
radiated temperature of individual animals from group imaging. Nevertheless, 
in a group setting, conditions that impact the relationship between the animal’s 
radiated temperature and environmental conditions are continually changing, 
for example, time of day and spatial distribution and the same relationship can 
be described for groups. It is, therefore, important to establish the relationship 
between AT and the animal’s radiated temperature for the specific conditions 
under which the thermal images were recorded, that is, it is not sufficient to 
simply take the equation described by Loughmiller et  al. (2001, 2005) and 
apply to any group of pigs.
The relationship between AT and radiated temperature of the animals 
is linear within the thermal neutral zone of the animals and recording time-
matched ambient and radiated temperatures is, therefore, important to 
establish this relationship. Regression analysis provides a simple linear equation 
that describes the relationship between ambient and radiated temperatures, 
and, for any given AT, it is, therefore, simple to calculate the expected radiated 
temperature. The difference between the expected radiated temperature 
and the observed radiated temperature is termed the ‘residual radiated 
temperature.’ The residual radiated temperature is a novel variable that has 
been shown to be a better indicator of a febrile reaction to stimulation than the 
uncorrected observed radiated temperature (Cook et al., CJAS, 2021).
Ambient temperatures are recorded for the purposes of correcting camera 
inaccuracy and consequently, there are usually far fewer recordings of AT than 
there are of images. A possible alternative for recording matching ambient 
and animal temperatures is to use the background radiated temperature in the 
image as a proxy for AT. Based on a segmentation algorithm that sets a threshold 
value separating the animals from the background (Fig. 7), the average 
temperature below the threshold temperature is a measure of the background 
radiated temperature and correlates well with AT. Thus, the background 
radiated temperature in the image could be used to define the relationship 
between the observed animal temperature with the background radiated 
temperature to obtain the residual radiated temperature. It may, therefore, be 
possible to adjust for thermoregulation to environmental conditions from the 
IR image rather than establishing a separate means of obtaining the AT. The 
calculation of residual radiated temperature, whether for individual animals 
or groups, is an example of an empirical, linear model of the relationship 
between radiated surface temperature and ambient air temperature. More 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in thermal imaging techniques﻿
37
sophisticated modelling of this relationship using machine learning algorithms 
gives a much better prediction of animal temperature (Gorczyca et al., 2018). 
However it is achieved, accounting for environmental conditions is an essential 
component of an automated disease detection system.
4 The use of infrared thermography for animal health 
monitoring
As noted previously, one of the primary reasons IRT has proven useful in the 
identification of inflammation and disease states is that the development of 
fever is almost always a concomitant result of the disease. As described by 
Schaefer and Cook (2013), IRT can be effective at identifying the presence of 
a fever or other temperature variation related to the disease. There are many 
good reviews describing the use of IRT technology in the identification of health 
risks. The original congress proceedings on thermography were published in 
1975 by Aerts et al. (1975) describing numerous clinical applications in both 
humans and animals. More recent reviews relating to beef and dairy animals 
include the use of IRT for the non-invasive identification of health issues in cattle 
as well as other ruminant species such as sheep and goats (Kunc and Knizkova, 
2012; Schaefer and Cook, 2013; Cook and Schaefer, 2013; Rekant et al., 2017).
Health issues relating to beef and dairy animals identified using IRT include:
	•
microbial infections such as bovine respiratory disease complex (BRDC) 
(Johnson and Dunbar, 2011; Schaefer and Cook, 2013; Hoffmann et al., 
2016; Rekant et al., 2017);
	•
lameness (Alsaaod and Buescher, 2012; Alsaaod et al., 2015; Rekant et al., 
2017; Byrne et al., 2019; LokeshBabu et al., 2018; Orman and Endres, 
2016; Novotna et al., 2019); and
	•
mastitis (Hovinen et al., 2008; Polat et al., 2010; Poikalainen et al., 2012 ; 
Metzner et al., 2014, 2015; Pampariene et al., 2016; Sathiyabarathi et al., 
2016; Rekant et al., 2017).
In addition to these applications, IRT has also been demonstrated to identify 
other conditions of interest in dairy and beef animals including:
	•
neonatal calf diarrhoea (NCD) (Lowe et al., 2018);
	•
foot and mouth infection (Rainwater-Lovett et al., 2009; Gloster et al., 
2011; Rekant et al., 2017);
	•
rabies (Rekant et al., 2017);
	•
bluetongue (Rekant et al., 2017);
	•
metabolic diseases (MacMillan et al., 2019);


---

﻿Developments in thermal imaging techniques
38
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
	•
injection site lesions (Maharjan et al., 2018);
	•
local injuries (Nikkhah, 2015; Ferreira et al., 2019; Rekant et al., 2017);
	•
stress (Montanholi et al., 2013; Jerem et al., 2019; Cuthbertson et al., 2020);
	•
heat stress (Unruh et al., 2017) and cold stress(Collier et al., 2003);
	•
fever (Schaefer et al., 2018a); and
	•
pain (Casa-Alvaradoa et al., 2019).
A more recent development reported by Baes and Schenkel (2020) is the use 
of PLF data on animal health status to establish these phenotypic health traits 
for use by geneticists in the development of estimated breeding values (EBVs).
5 The development of infrared thermography 
technologies
To be effective, thermal technology used in PLF must adhere to standardized 
operating procedures (SOPs). These include defining parameters such as 
image distance, angle, focus, image number (Okada et al., 2013; Church et al., 
2013; Cook et al., 2016; Racewicz et al., 2018; Scoley et al., 2019), image site 
contamination (Golzarian et al., 2017) and, in particular, the normalization 
of environmental conditions (Schaefer et al., 2018b). Early research and 
development were based on hand-held thermal systems with varying degrees 
of camera resolution and sophistication of data management systems. There 
has been significant evolution in technology from platforms such as the AGEMA 
782 (Fig. 1) to greater use of automation for more efficient precision farming 
tools (Stewart et al. 2015). Examples of the development of IRT into automated 
precision farming tools in beef and dairy animals can be seen in Figs 1–3. 
As an example, Schaefer et al. (2012) utilized an automated radio frequency 
identification (RFID) tag-driven IR system to assist in the identification of beef 
calves at risk of BRDC (Figs 2 and 3). Likewise, the company Agricam (www.
agricam.SE) located in Sweden has developed an automated scanning system 
to assist with the identification of mastitis in dairy cattle.
Further development involved the integration of thermography with 
other technologies to improve sensitivity and accuracy (Galen and Gambino, 
1975). Examples include combining IRT with macro and micro behaviour 
measurements to improve prediction of BRD (Table 1) (Bench and Schaefer, 
2012, 2017; Hoffmann et al., 2016) and the combined use of movement 
pedometers and IRT for improved identification of animals with respiratory and 
GIT infections (Stewart et al., 2017).
One area of improvement has been the shift from spot radiometers to 
high-resolution thermal anatomical profiles to account for the fact that a 
disease state often demonstrates a different thermal complexity or pattern 
on an anatomical area such as a face. A thermal anatomical profile can better 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in thermal imaging techniques﻿
39
identify facial hot spots linked to a disease and is easier to combine with other 
technologies (Jaddoa et al., 2019; Scoley et al., 2019; Lowe et al., 2020). A 
thermal pattern profile is also more accurate for the identification of animals at 
risk of a disease compared to using a single-pixel or low-resolution scan device. 
The early identification of infected individuals (several days before clinical 
signs become apparent) using these techniques enables early quarantine and 
reduces subsequent infection of other animals (Fig. 4 and Table 2) (Schaefer 
et al., 2004, 2007, 2012).
Further development in the past few years is the emergence of 
multispectral 3D and 4D camera systems (Guarino et al. 2018). Whilst a 2D 
IR image can show a maximum temperature or mean temperature for an 
animal profile, a 3D thermal profile can identify biological signals such as 
vasodilation or vasoconstriction in specific areas of interest such as nasal or 
Figure 1 Public Works Canada engineer (Edmonton) Garry Desroches collecting non-
automated hand-held infrared (IR) image on a beef animal with an AGA FLIR Agema 
model 782. Circa 1985. R and D studies in transport stress (Schaefer et al., 1988).


---

﻿Developments in thermal imaging techniques
40
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Figure 2 Automated capture of cattle infrared (IR) images for bovine respiratory disease 
(BRD) study. The system utilized an radio frequency identification (RFID) panel reader and 
a forward-looking infrared (FLIR) S60 camera interconnected to a laptop computer. Data 
storage was on a site hard drive. The camera rotated between view windows on water 
bowl (Schaefer et al., 2007, 2012). Circa 2005. Image from Lacombe Research Centre, 
Alberta, Canada.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in thermal imaging techniques﻿
41
Figure 3 Automated capture of cattle infrared (IR) images for bovine respiratory disease 
(BRD) study. The system utilized an radio frequency identification (RFID) panel reader 
and a forward-looking infrared (FLIR) A315 GIGE camera interconnected to a high speed 
laptop with CAT5 Ethernet link to internet. Cloud data storage (Schaefer et al., 2018b). 
Circa 2015. Image from Olds College, Olds Alberta, Canada.


---

﻿Developments in thermal imaging techniques
42
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Table 1 Positive predictive value (PPV), negative predictive value (NPV) and test efficiency (E) 
for bovine respiratory disease complex (BRDC) detection when combining infrared and micro-
behavioural scan systems. Data represents values 4–6 days pre-clinical BRD (From Schaefer 
et al., 2012)
Test System
PPV (%)
NPV (%)
E (%)
Clinical score
70.4
44.6
55
IRT + behaviour
85
83
84
Figure 4 (a) Verified true negative (TN) for bovine respiratory disease complex (BRDC). 
34.6°C Tmax Delta T 22.8°C. (b) Verified true positive (TP) for BRDC. 36.1°C Tmax Delta 
T 17°C.
Table 2 Correlation between IRT values and verified health status for true positive (TP) animals. 
Comparison of a thermal pattern profile including kinematic and micro-behavioural detail 
compared to single point scans for typical anatomical sites such as an eye or skin sight
Day
Parameter
R-value
Symptom and treatment day 
Thermal profile 
0.93
Eye Tmax
0.86
Skin Tmax
0.59
Symptom and treatment day-1
Thermal profile 
0.74
Eye Tmax
0.58
Skin Tmax
0.56
Symptom and treatment day-2
Thermal profile 
0.92
Eye Tmax
0.57
Skin Tmax
0.02
Symptom and treatment day-3
Thermal profile 
0.84
Eye Tmax
0.51
Skin Tmax
0.14


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in thermal imaging techniques﻿
43
udders. Incorporating a 4D image system adds a time series component to 
the assessment, providing information, for example, on ‘fidgeting’ behaviour 
that increases during a bout of respiratory disease (Bench and Schaefer, 2012, 
2017). The addition of 4D time components could previously only be added by 
incorporating movement analysis with technologies such as Noldus Ethovision 
XT® (info​@noldus​​.nl) or Tracktor® (a python-based program: https​:/​/gi​thub.​
com​/v​ivekh​sridh​ar​/tr​actor​).
Whilst these technologies have been available in other sectors for some 
years, it has only been recently known that certain technological and economic 
preconditions have existed to allow its application in the livestock sector. 
Preconditions include the following:
	
1	 Until recently, IRT cameras were too expensive for image capture and 
too slow to provide a real-time image stream. 
	
2	 The computer processing required for real-time analysis has only 
become cost-effective in the last 5 years (thanks in part to advances in 
the gaming industry).
	
3	 Whilst 1 GB Ethernet speed was available in 1998, 1 GB routers and 
switches were not commonplace until about 2010.
	
4	 For many rural farms in North America and elsewhere, high-speed 
internet access is becoming a reality only recently. High-speed internet 
is important because it solves the problem of data transfer to remote 
servers for rapid/real-time analysis and storage. 
	
5	 Computer applications to solve animal motion problems taking 
advantage of an image stream of up to 60 images per sec are just 
being developed. For example, forward-looking infrared (FLIR) cameras 
released their GigE software development kit only 5 years ago. This has 
enabled the analysis of real-time problems. 
	
6	 Until recently, veterinary practitioners have not been familiar with IRT 
technology. 
A further set of conditions required for the development of IRT as a precision 
farming tool is the integration of IRT technology into farm management 
practices. For this to happen, the following must occur:
	
1	 IRT applications must be integrated into existing data management 
systems and software at the farm. For example, it may not be enough 
to know the immediate temperature of the animal and to make an 
evaluation of whether it is normal. It would be more valuable to have a 
system that evaluates the temperature, compares it to a threshold value 
or a herd average or, better yet, the animal’s recent past temperature 


---

﻿Developments in thermal imaging techniques
44
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
profile. This requires real-time access to the database storing the 
animal’s temperature records, including environmental climatic 
information. 
	
2	 Applications must be commercially viable and show a positive benefit/
cost ratio.
	
3	 IRT applications must fit in with existing precision farming applications 
such as milking robots, weighing stations and bio-surveillance systems. 
	
4	 Storing data on the ‘cloud’ provides access to sophisticated analysis 
techniques such as expert systems, statistical trend analysis and other 
data mining applications.
The future potential of IRT used in precision farming is excellent. Computers 
are now powerful enough to allow cost-efficient processing of IRT images. 
Small image acquisition devices are becoming more economical. Hard-wired 
Ethernet networks are also more than adequate for speed, and performance 
and will be complemented by the advent of 5G Wi-Fi networks and satellite-
based high-speed internet services. The emergence of commercial farm 
processing systems and databases will allow for IRT integration. The introduction 
of multi-spectrum cameras (see e.g. Fig. 5) means that data can be processed 
locally and integrated into cloud-based data systems. Such systems can, for 
example, already provide 3D images of animals and incorporate other time 
motion and micro-behaviour observations. This allows for the development of 
algorithms that can determine whether the animal may be at risk of a health 
issue. Developments in big data in PLF are discussed by Wolfert et al. (2017) 
and Astill et al. (2020).
6 Improving diagnostic accuracy
There are essentially two methods of obtaining the radiated temperature of 
animals, either as individuals or as a group of animals in a pen. It is technically 
easier but less diagnostically helpful to obtain radiated temperature 
measurements on groups of animals such as pigs in a pen or broiler birds on 
the floor of a barn. This type of image provides temperature information on 
the group as a whole and is able to detect the presence of a febrile disease 
when only a few of the animals exhibit a febrile response. Unfortunately, group 
imaging is not yet able to inform the producer which of those animals are 
exhibiting a febrile response, but only informs that there is a potential problem 
in the pen or barn. Advances in imaging technology, particularly 3D imaging, 
may be able to identify individual animals from their body size and shape. The 
accuracy of identification using 3D imaging has yet to be reported. Currently, 
diagnostics based on group imaging is best achieved using the maximum 
animal temperature as the diagnostic variable because it would only require 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in thermal imaging techniques﻿
45
Figure 5 Images of the multi-spectral cameras (figure provided by Biondi Engineering).


---

﻿Developments in thermal imaging techniques
46
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
one animal in a group to develop a febrile response for it to be the warmest 
animal, that is, the highest maximum temperature in the group.
Cook et al. (2014) tested this hypothesis using vaccination to elicit a febrile 
response and an IR camera fitted with a wide-angle lens to cover a pen of 26 
weaner pigs, with differing numbers of animals vaccinated in each replication 
of the experiment to represent a range of prevalence of symptoms. An increase 
in the mean maximum temperature of 0.14°C for the group was noted when < 
10% of the pigs were vaccinated (Fig. 6). At a prevalence of approximately 70%, 
the average difference in the group mean for the maximum pig temperature 
between pre- and post-vaccination days reached 0.8°C. Some animals 
exhibited a much greater response than others. The average temperature of a 
group of pigs is much less diagnostically relevant because the febrile reaction 
of one pig is subsumed by the average temperature of the group. Of course, 
the more animals within the group that exhibit a febrile response, the more 
diagnostically relevant the average group temperature becomes.
A problem with group imaging is that much of the temperature information 
from the image is obtained from everything in the image that is not the animals, 
that is, walls, floor, etc. (Fig. 7a and b). In order to overcome it and obtain 
temperature information on the animals separate from the background, it is 
necessary to apply a segmentation algorithm to the images. Segmentation 
algorithms decompose the IR images based on various temperature parameters. 
The choice of the algorithm determines the temperature range and this can 
include the entire temperature range of the animal or a more narrow range. 
In group imaging of pigs (Cook et al., 2014, 2018), an algorithm by Parker 
(1997) identified the peaks in temperature distribution within the image and 
from these selected the lowest temperature between the two warmest peaks. 
Applying the lowest temperature between the warmest peaks as a threshold in 
0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
0.8
0.9
7.14
8.33
14.26 17.39 33.33 41.67
48
54.17
66.7
70.83
Prevalence (%)
Temperature Difference (℃)
Figure 6  The effect of vaccination prevalence on the differences in daily average 
maximum pig temperature between control and treatment days 24 h apart.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in thermal imaging techniques﻿
47
the image analysis software isolates the animals from the background (Fig. 7c 
and d). A similar effect using a different algorithm is described by Zaninelli et al. 
(2017) to identify individual laying hens in an aviary system.
The spatial organization and (by extension) activity of weaner pigs based 
on a passive IR sensor is reported by Besteiro et al. (2018). Isolating the pigs 
from the background can be used to count clustering activity which is important 
because group temperature depends to some extent on clustering activity 
(Fig. 8). Clustering activity can be a behavioural component of the febrile 
response. The more the clustering activity, the higher the radiated temperature. 
There are two consequences to this observation. Firstly, it would be relatively 
easy to reject images in which there was more than one cluster, thereby reducing 
the variation in the group temperature measurements. Secondly, clustering 
behaviour is in itself indicative of disease since it is an adaptive response to 
infection. Another aspect of group imaging is that it is relatively easy to observe 
Figure 7 Infrared (IR) image of a group of pigs and the temperature distributions before 
and after the application of a threshold temperature of 37°C derived from a segmentation 
algorithm (a) infrared image of pigs in pen, (b) temperature distribution of image, (c) 
infrared image above a threshold temperature of 37°C, (d) temperature distribution of 
the pigs. In Figs (a) and (b) A = pigs, B = reflected radiated temperature, C = pen wall, 
D = floor (Cook et al., 2014, 2018).


---

﻿Developments in thermal imaging techniques
48
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
the growth of the group in terms of the area of the image occupied by the 
animals. Figure 9 shows the growth curves of two groups of piglets fed diets 
with and without in-feed antibiotics. Those animals receiving in-feed antibiotics 
exhibit higher radiated temperatures than those on an antibiotic-free diet. IR 
imaging can thus be used to obtain thermal (radiated temperature), behavioural 
(clustering activity) and physiological (growth rate) data simultaneously on the 
same animals in the same images.
The more common approach to disease detection is to obtain radiometric 
images on individual animals. Individual animal measurements are technically 
more difficult than group imaging by virtue of the fact that animals must be 
identifiable when the images are recorded. The most common method is to 
install a camera at a water or feed station and capture images when the animal 
visits the station (Schofield et al., 2002). Such a system requires a method of 
automatically identifying an animal. This is usually achieved using RFID tags or 
transponders. In a swine unit, for example, pigs carry half-duplex RFID tags in 
their ear, often associated with a commercial feeding system. When a pig enters 
the feeding system, a unique 15-digit identifier is detected by a transceiver and 
transmits the ID number to a computer. Manufacturers of automated feeder or 
waterer systems should permit access of the IR camera system to the unique 
NB: Daily average mean image temperatures between Clusters not sharing the same
numbers, and daily average maximum image temperatures between Clusters not sharing
the same letters were statistically different (p < 0.05).
34
34.5
35
35.5
36
36.5
37
37.5
38
38.5
1
2
3
4
5
6
7
Temperature (ºC)
Cluster Score Distributions
A
B
C
D
E
F
F
1
1
2
2
3
4
4
Cluster Mean Temp
Cluster Max Temp
Figure 8  Mean average and maximum pig temperatures by cluster scores. NB: daily 
average mean image temperatures between clusters not sharing the same numbers, 
and daily average maximum image temperatures between clusters not sharing the same 
letters were statistically different (P < 0.05).


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in thermal imaging techniques﻿
49
identifiers of the RFID system. However, this is not yet the case as it requires 
installing a separate antenna to detect the ID of an animal in the feeding system 
and to signal the image capture software to start recording images.
Animals can lose RFID tags in interactions with the infrastructure of the pen 
or during aggressive interactions with cohorts. RFID tags come at a cost that 
some producers find difficult to manage given the vagaries in the market prices 
of animals such as pigs. Fitting animals with RFID tags is labour-intensive and 
often painful for the animals. For these reasons, the identification of animals 
such as pigs using facial recognition software has gained attention in recent 
years (Hansen et al., 2018). The application of facial recognition stems from 
software aimed at categorizing facial expression in relation to emotional states. 
McLennan et al. (2019) for example in a review on the use of facial recognition 
software to identify pain in mammals. Facial recognition can not only identify 
emotional states in animals but can also identify the animals themselves. 
However, the technology is far from perfect and the accuracy of the facial 
recognition software can vary considerably. Marsot et al. (2020) reported an 
accuracy of 83% out of 320 images, whereas Hansen et al. (2018) reported an 
accuracy of 96.7% out of 1553 images. In either case, the accuracy of the facial 
recognition software is still inadequate for routine application in a commercial 
barn. However, it not only shows the potential of combining facial recognition 
software with high-resolution IR cameras to measure facial temperature but 
also identifies the animal from the same IR image.
Feeding systems are often linked to a weighing scale, and the weight of 
the animal is recorded each time it enters the feeding system. Several variables 
10
15
20
25
30
35
40
45
50
0
5
10
15
20
25
30
Area of Image (%)
Days in Nursery (n)
Medicated
Non-medicated
Figure 9 Relationships between the percentage areas of image occupied by the pigs and 
the number of days in the nursery pen for medicated and non-medicated groups (Cook 
et al., 2018).


---

﻿Developments in thermal imaging techniques
50
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
are thus measured each time the animal enters the feeding system, including 
feed consumption, feeding duration, feeding frequency, animal weight and 
radiant temperature. The positioning of the camera dictates the anatomic 
location of the imaging. For pigs, the easiest location is to set the camera 
above the feeder and obtain images of the dorsal surface. As demonstrated 
by Bloch et al. (2019), a thermal camera could be placed in the feed box of 
poultry to obtain images of the head. Spurious images must be automatically 
identified and eliminated from further analysis, including getting two animals 
in the system at the same time (Fig. 10). Methods of automatically eliminating 
spurious images are generally based on the size and distribution of the animal’s 
temperature. Thus, if only the head is captured in the image, this will represent 
a relatively small number of pixels compared to a full dorsal image and can be 
automatically excluded from further analysis based on size. It is more difficult 
to automatically identify images in which there are two animals. One approach 
is to look at the distribution of temperature within the image and, if there is a 
bi-phasic distribution in temperature above the threshold, there is likely to be 
two pigs in the image and it can be rejected.
7 Case study: using infrared thermography to identify 
bovine respiratory disease
The technical development and engineering of 3D cameras have been 
progressing for some years. A number of companies have recently produced 
a stereo vision camera that combines a broad spectrum IR camera with a 
red-green-blue (RGB) visual range camera. In 2018, for example, Alpha 
Phenomics produced a multi-spectral camera which includes a visual range 
camera, a multi-point laser data cloud camera and an IR broad range camera 
(Fig. 5) (www​.AlphaPhenomics​.com). In addition, because of a comparatively 
rapid image capture speed, this scan system can also collect time-sensitive 
Figure 10 (a) Infrared image of two pigs in the automated feeding system. (b) Temperature 
distribution of two pigs.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in thermal imaging techniques﻿
51
behavioural images (adding the fourth dimension of time). The following 
example illustrates the potential of this technology in monitoring animal 
health.
Bovine respiratory disease is an important disease in cattle and is mostly 
caused by a virus infection, especially of the upper respiratory tract, affecting 
significant numbers of animals globally. By the time conventional clinical scores 
(symptoms) are observed, the animal is often well into the course of the disease, 
making it more difficult to treat and potentially spreading the infection to the 
rest of the herd. If producers could accurately identify animals as true positive 
(TP) or true negative (TN) at an earlier stage, they could target subsequent 
treatment and quarantine measures more effectively.
In a recent study, multiple sourced, comingled and recently transported 
calves were brought into the animal facility at the Lacombe Research Centre 
operated by Agriculture and Agri-Food Canada in Alberta where the animals 
were studied daily with a non-invasive automated IRT camera system (Fig. 2). 
The cattle were also monitored daily for clinical scores as well as via lab tests 
including serology, haematology, cortisol, acute phase proteins and core body 
temperature (Schaefer et al., 2012). IRT images of the animal’s face along the 
cranial-median plane (side of the face) were collected at 50 Hz or 50 images 
per second. The animals were classed as TP or TN based on a ‘gold standard’ 
scoring system developed in concert with veterinary pathologists. Statistical 
analysis was undertaken using a conventional stats package (MedCalc, 
Statistics for Biomedical Research: MedCalc® Statistical Software Version 19.5.3 
(MedCalc Software Ltd, Ostend, Belgium; https://www​.medcalc​.org).
The thermal profile was collected from each animal. This comprised the 
summed composite of an individual animal’s maximum eye temperature + 
the SD or measure of dispersion for that temperature + a landmarked skin 
mean temperature on the cheek + difference (delta T) between the max eye 
temperature and the skin site + a residual as well as a facial aspect difference 
in the ear position. These measures identified (from a single image) biometric 
values for a region of interest known to show early disease detection (the 
orbital area), plus a demonstration of thermal symmetry change (the difference 
between the orbital area and the cheek), as well as an ethological disposition 
change (ear angle), again known to show a predisposition to a disease or stress 
state. This profile contrasts with a single thermal pixel temperature point from 
a hand-held thermal radiometer. This data is illustrated in Table 2 and shows 
the thermal profile had an r-value or correlation coefficient with known TP or 
TN health status of r = 0.93 at P < 0.01. This shows the advantage of using a 
thermal profile plus a 3D facial aspect value (ears at different degrees vertical) 
in contrast to a single temperature measurement.
The days animals were identified by a veterinarian as symptomatic, ill or 
treated were referred to as a ‘pull day’ (PD), symptom or treatment day. The 


---

﻿Developments in thermal imaging techniques
52
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
group of animals contained 14 animals with a comparatively high prevalence 
of BRD. There were nine calves demonstrating a TP condition and five with a TN 
condition. The correlation r-values for the thermal profile were comparatively 
high for 1 day (PD-1), 2 days before (PD-2) and 3 days before (PD-3) before the 
animals were pulled (PD-1 r = 0.7, PD-2 r = 0.9 and PD-3 r = 0.8) compared to 
the other single trait thermal parameters. This thermal image profile approach 
was both a more accurate representation of health status than a single measure 
and allowed earlier identification of symptomatic animals. As this study shows, 
IRT clearly has significant utility as a PLF tool in the identification of animals at 
risk. An automated, non-invasive, internet-enabled 3D/4D scan station is being 
developed which would incorporate a thermal profile plus other biometrics 
such as a micro-behaviour and or facial aspect measurement. This system could 
serve as a rapid screening technology based on parallel testing. This approach 
could augment subsequent testing using ELISA or other pathogen testing 
techniques.
8 Conclusions
The potential application of IRT in disease detection is well known. However, 
its application in farms is yet to become an established practice. Advances in 
camera design, software development, automated animal ID, cloud computing, 
machine learning and artificial intelligence are presently converging to promote 
the incorporation of thermal cameras into PLF.
In the systems discussed previously, IR imaging is either a continuous 
process in which images are recorded at pre-defined intervals, or the images 
are recorded of individual animals each time the animal uses a facility in the 
pen such as a feeder or drinking station. In either case, multiple images can 
be collected for individual animals. The temperature of any one IR image 
can be compared to the history of temperature recordings for that animal or 
group. A typical example might be continuous minute-by-minute imaging of 
animals, from which is derived the running average temperature over a defined 
period, such as the last hour or day. This can be compared to the previous 
average temperature for that time of day or daily average. Deviations from past 
temperature would indicate a problem for that animal or group. In theory, a 
non-normal reduction in temperature might indicate early signs of illness prior 
to the onset of a febrile response and observation of clinical symptoms. The 
drop in surface temperature as an infected animal develops a febrile response 
may be the first diagnostic temperature-based sign of infection. Detecting a 
drop in surface temperature against a backdrop of environmental effects or 
circadian rhythm is challenging. However, as the core body temperature rises, 
so does the animal’s surface temperature, and this is probably detectable 
against the background of normal radiated temperature. Critical factors in 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in thermal imaging techniques﻿
53
this system are multiple measurements, the ability to make rapid comparisons 
among temperature variables across time and the correction for environmental 
effects.
9 Future trends in research
Considering humans have only been aware of the infrared component of 
the electromagnetic spectrum for about 200 years, there has already been 
significant development and utility found in infrared technology. The detection 
equipment is currently much more robust, user-friendly and affordable than 
ever. Perhaps equally important is the fact that computer platforms and 
internet systems for data capture and management are also equal to the task 
of managing large data files and images in real-time, which is a fundamental 
requirement for precision agriculture. The combination of reliable camera 
systems with the computer and internet-assisted management of data is now 
emerging in automated systems rather than simply handheld systems. These 
developments have thus converged to a point where the automated use of 
infrared systems in animal agriculture is now becoming a reality. The next point 
of evolution of this technology will thus be to continue to empirically validate 
the applications with large-scale commercial herds and flocks. Such information 
generated with these technological systems will become a valuable part of any 
blockchain technology.
10 Where to look for further information
In addition to the reference list provided with the chapter, the following are 
useful information sites:
	
1	 For an historical perspective regarding infrared thermography. 
Thermography. 1975. History of infrared use in Animals. Ed. by Aarts, N. 
J. M., Gautherie, M. and Ring, E. F. J. S. Karger. N. Y. Proceedings of the 
1st European Congress on Thermography. 
	
2	 Teaching Text Reference. Thermography. Current status and advances 
in Livestock animals and in veterinary medicine. 2013. Ed. by Luzi, F., 
Mitchell, M., Costa, L. N. and Redaelli, V. Brescia Foundation. Brescia Via 
Istria. Italy. 
	
3	 Training Modules. FLIR Comp. Infrared Training Center: Itc​-canada​@flir​
.com. See training modules plus level 1, 2 and 3 training courses. 
	
4	 International Proceedings. ECPA. International Society of Precision 
Agriculture website: www​.ispag​.org. Links to many articles on the use of 
infrared thermography in precision farming. 


---

﻿Developments in thermal imaging techniques
54
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
	
5	 Classic Engineering Text. Infrared Imaging Systems Analysis. 1988. 
Shumaker, D. L., Wood, J. and Thacker, C. R. DCS Corporation. 
Alexandria, Virginia. Environmental Research Institute of Michigan 
Infrared Information Analysis Centre. 
11 References
Aerts, J.-M., Wathes, C. M. and Berckmans, D. 2003. Dynamic data-based modelling of 
heat production and growth of broiler chickens: development of an integrated 
management system. Biosystems Engineering 84(3): 257–266. 
Aerts, N. J. M., Gautherie, M. and Ring, E. F. J. 1975. Thermography. Proceedings of the 
First European Congress on Thermography. Amsterdam. 1974. S. Karger. Basel. 
Alsaaod, M. and Buescher, W. 2012. Detection of hoof lesions using digital infrared 
thermography in dairy cows. Journal of Dairy Science 95(2): 735–742. 
Alsaaod, M., Schaefer, A. L., Büscher, W. and Steiner, A. 2015. The role of infrared 
thermography as a non-invasive tool for the detection of lameness in cattle. Sensors 
15(6): 14513–14525. 
Astill, J., Dara, R. A., Fraser, E. D. G., Roberts, B. and Sharif, S. 2020. Smart poultry 
management: smart sensors, big data, and the internet of things. Computers and 
Electronics in Agriculture 170, 105291:1–8.
Baes, C. and Schenkel, F. 2020. The future of phenomics. Animal Frontiers 10(2 April):  
1–5.
Barkema, H. W., von Keyserlingk, M. A. G., Kastelic, J. P., Lam, T. J. G. M., Luby, C., Roy, J. 
P., LeBlanc, S. J., Keefe, G. P. and Kelton, D. F. 2015. The importance of economies of 
scale and automation effects in the dairy industry. Journal of Dairy Science 98(11): 
7426–7445.
Bench, C. J. and Schaefer, A. L. 2012. The use of a behavioural biometric in combination 
with infrared thermography for early detection of bovine respiratory disease in a 
spontaneous model. International Society of Animal Ethology, Proceedings. Banff, 
AB, Canada. 
Bench, C. J. and Schaefer, A. 2017. Apparatus and method for using infrared thermography 
and behaviour information for identification of biologically important states in 
animals. USA Patent. US9565837B2.
Berckmans, D. 2006. Automatic on-line monitoring of animals by precision livestock 
farming. P 287–294. In: Livestock Production and Society Geers, R. and Madec, F. (Eds) 
Wageningen Academic Publishers. 220, 6700 A. E. Wageningen. The Netherlands. 
Besteiro, R., Arango, T., Rodríguez, M. R., Fernández, M. D. and Velo, R. 2018. Estimation of 
patterns in weaned piglets’ activity using spectral analysis. Biosystems Engineering 
173: 85–92.
Bloch, V., Barchilon, N., Halachmi, I. and Druyan, S. 2019. Automatic broiler temperature 
measuring by thermal camera. Biosystems Engineering 199: 127–134. DOI: 
10.1016/j.biosystemseng.2019.08.011.
Byrne, D. T., Berry, D. P., Esmonde, H., McGovern, F., Creighton, P. and McHugh, N. 2019. 
Infrared thermography as a tool to detect hoof lesions in sheep. Translational Animal 
Science 3(1): 577–588.
Casas-Alvaradoa, A., Mota-Rojasb, D., Hernández-Ávalosc, I., Mora-Medinad, P., Olmos-
Hernándeze, A., Verduzco-Mendozae, A. and Martínez Burnes, J. 2019. Advances in 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in thermal imaging techniques﻿
55
infrared thermography: surgical aspects, vascular changes and pain 2 monitoring 
in veterinary medicine thermal biology. International Journal of Life Sciences and 
Applied Sciences 1(1): 58–69. 
Church, J. S., Hegadoren, P. R., Paetkau, M. J., Miller, C. C., Regev-Shoshani, G., Schaefer, 
A. L. and Schwartzkopf-Genswein, K. S. 2013. Influence of environmental factors on 
infrared eye temperature measurements in cattle. Research in Veterinary Science 
96(1): 220–226.
Collier, R. J., Coppola, C. and Wolfgram, A. 2003. Novel approaches for the alleviation of 
climatic stress in farm animals. P 61–71. In: Interactions between Climate and Animal 
Production Lacetta, N., Bermabucci, U., Khalifa, H. H., Ronchi, B. and Nardone, A. (Eds) 
Book Series EAAP European Association for Animal Production Technical Series. 
Waganingen Academic Publisher. 220. 6700 E. E. Wageningen. The Netherlands.
Cook, N. J., Bench, C. J., Liu, T., Chabot, B. and Schaefer, A. L. 2018. The automated 
analysis of clustering behaviour of piglets from thermal images in response to 
immune challenge by vaccination. Animal: An International Journal of Animal 
Bioscience 12(1): 122–133.
Cook, N. J., Chabot, B., Liu, T., Bench, C. J. and Schaefer, A. L. 2014. Infrared thermography 
detects febrile and behavioural responses to vaccination of weaned piglets. Animal: 
An International Journal of Animal Bioscience 9(2): 339–346.
Cook, N. J., Chabot, B., Liu, T., Froehlich, D. and Juàrez, M. 2021. Radiated temperature of 
weaned piglets and the response to in-feed antibiotics with correction for ambient 
conditions. Canadian Journal of Animal Science 101(2): 318–328.
Cook, N. J. and Schaefer, A. L. 2013. Infrared thermography and disease surveillance. P 
79–92. In: Thermography: Current Status and Advances in Livestock Animals and in 
Veterinary Medicine Luzi, F., Mitchell, M., Costa, L. N. and Redaelli, V. (Eds). Brescia 
Foundation. 3/b -25125, Brescia. Italy.
Cook, N. J., Smykot, A. B., Holm, D. E., Fasenko, G. and Church, J. S. 2006. Assessing 
feather cover of laying hens by infrared thermography. Journal of Applied Poultry 
Research 15(2): 274–279.
Cook, N. J., Timsit, E., Colyn, J., Chabot, B., Liu, T., Wolfger, B. and Schaefer, A. 2016. 
Assessing consistency in radiated thermal output of beef steers by infrared 
thermography journal of imaging. Journal of Imaging 2(21): 1–17. 
Cuthbertson, H., Tarrb, G., Loudonc, K., Lomaxa, S., Whited, P., McGreevyd, P., 
Polkinghornee, R. and Gonzáleza, L. A. 2020. Using infrared thermography on farm 
of origin to predict meat quality and physiological response in cattle (Bos taurus) 
exposed to transport and marketing. Meat Science 169: 108173.
de Olivier, D. and Keeling, L. J. 2018. Routine activities and emotion in the life of dairy 
cows: integrating body language into an affective state framework. PLoS ONE 13(5): 
1–16. 
European Food Safety Authority, EFSA 2012. Statement on the use of animal‐based 
measures to assess the welfare of animals, EFSA Panel on Animal Health and Welfare 
(AHAW). EFSA Journal 10(6). DOI: 10.2903/j.efsa.2012.2767.
Ferreira, C. A., Jeune, S. S., Rayburn, M. C. and Chigerwe, M. 2019. Thermographic 
evaluation of primary closure and second intention healing in dairy calves. Veterinary 
Surgery: VS 48(5): 878–884. 
Galen, R. S. and Gambino, S. R. 1975. Beyond Normality: The Predictive Value and 
Efficiency of Medical Diagnoses. J. Wiley: New York. 


---

﻿Developments in thermal imaging techniques
56
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Gates, M. C., Holmstrom, L. K., Biggers, K. E. and Beckham, T. R. 2015. Integrating novel 
data streams to support bio-surveillance in commercial livestock production systems 
in developed countries: challenges and opportunities. Frontiers in Public Health 3: 
1–13.
Gloster, J., Ebert, K., Gubbins, S., Bashiruddin, J. and Paton, D. J. 2011. Normal variation 
in thermal radiated temperature in cattle: implications for foot-and-mouth disease 
detection. BMC (Biomedcentral). Veterinary Research 7: 73. 
Golzarian, M. R., Soltanali, H., Doosti Irani, O. and Ebrahimi, S. H. 2017. Possibility of early 
detection of bovine mastitis in dairy cows using thermal images processing. Iranian 
Journal of Applied Animal Science 4(7): 549–557. 
Gorczyca, M. T., Milan, H. F. M., Maia, A. S. C. and Gebremedhin, K. G. 2018. Machine 
learning algorithms to predict core, skin, and hair-coat temperatures of piglets. 
Computers and Electronics in Agriculture 151: 286–294.
Guarino, P. A., Sartori, M. L. and Francesco, M. 2018. A feasibility study on the use of a 
structured light depth-camera for three-dimensional body measurements of dairy 
cows in free-stall barns. Sensors 18(Issue. 3): 673.
Guesgen, M. J. and Bench, C. J. 2017. What can kinematics tell us about the affective 
states of animals? Animal Welfare 26(4): 383–397. 
Halachmi, I. and Guarino, M. 2016. Precision livestock farming: a per animal approach 
using advanced monitoring technologies. Animal: An International Journal of 
Animal Bioscience 10(9): 1482–1483. 
Hansen, M. F., Smith, M. L., Smith, L. N., Salter, M. G., Baxter, E. M., Farish, M. and Grieve, 
B. 2018. Towards on-farm pig face recognition using convolutional neural networks. 
Computers in Industry 98: 145–152.
Hodge, S. Jr. 1987. Thermography and Personal Injury Litigation (vol. P71). Hoboken, NJ: 
John Wiley and Sons. 
Hoffmann, G., Schmidt, M. and Ammon, C. 2016. First investigations to refine video-based 
infrared thermography as a non-invasive tool to monitor the body temperature of 
calves. Animal: An International Journal of Animal Bioscience 10(9): 1542–1546.
Hovinen, M., Siivonen, J., Taponen, S., Hänninen, L., Pastell, M., Aisla, A. M. and Pyörälä, 
S. 2008. Detection of clinical mastitis with the help of a thermal camera. Journal of 
Dairy Science 91(12): 4592–4598.
Hu, S. P., Zhang, Z., Liu, Y. G., Tian, Z. J., Wu, D. L., Cai, X. H. and He, X. J. 2013. Pathogenicity 
and distribution of highly pathogenic porcine reproductive and respiratory 
syndrome virus in pigs. Transboundary and Emerging Diseases 60(4): 351–359.
Jacob, F. G., Baracho, M. dos S., Nääs, I. de A., Souza, R. and Salgado, D. D. 2016. The 
use of infrared thermography in the identification of pododermatitis in broilers. 
Engenharia Agrícola 36(2): 253–259.
Jaddoa, M. A., Al-Jumaily, A. A., Gonzalez, L. A. and Cuthbertson, H. 2019. Automatic 
temperature measurement for hot spots in face region of cattle using infrared 
thermography. ICINCO 2019: 23.
Jahns, G. 2006. Automatic identification of farm animals utterances—animal call—
recognition. Landbauforschung Volkenrode 56(1–2): 31–37. 
Jerem, P., Jenni-Eiermann, S., McKeegan, D., McCafferty, D. J. and Nager, R. G. 2019. 
Eye region surface temperature dynamics during 2 acute stress relate to baseline 
glucocorticoids independently of environmental conditions. Physiology and 
Behavior 210: 112627.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in thermal imaging techniques﻿
57
Johnson, S. R. and Dunbar, M. R. 2011. FLIR technical series application note for research 
& science infrared thermography: its use and application for detecting infectious 
diseases in wildlife and domestic animals. FLIR Technical Bulletin. 
Kashiha, M., Pluk, A., Bahr, C., Vranken, E. and Berckmans, D. 2013. Development of 
an early warning system for a broiler house using computer vision. Biosystems 
Engineering 116(1): 36–45.
Kastberger, G. and Stachl, R. 2003. Infrared imaging technology and biological 
applications. Behavior Research Methods, Instruments, and Computers: A Journal of 
the Psychonomic Society, Inc 35(3): 429–439.
Kunc, P. and Knizkova, I. 2012. The use of infrared thermography in livestock production 
and veterinary field. P 85–101. In: Infrared Thermography Recent Advances and 
Future Trends Meola, C. (Ed). Europe Soest, The Netherlands: Bentham Sci Pubs. 
Lambert, H. and Carder, G. 2019. Positive and negative emotions in dairy cows: can ear 
postures be used as a measure. Behavioural Processes 158: 172–180. 
LokeshBabu, D. S., Jeyakumar, S., Vasant, P. J., Sathiyabarathi, M., Manimaran, A., 
Kumaresan, A., Pushpadass, H. A., Sivaram, M., Ramesha, K. P., Kataktalware, M. 
A. and Siddaramanna 2018. Monitoring foot surface temperature using infrared 
thermal imaging for assessment of hoof health status in cattle: a review. Journal of 
Thermal Biology 78: 10–21. 
Loughmiller, J. A., Spire, M. F., Dritz, S. S., Fenwick, B. W., Hosni, M. H. and Hogge, S. B. 
2001. Relationship between mean body surface temperature measured by use of 
infrared thermography and ambient temperature in clinically normal pigs and pigs 
inoculated with Actinobacillus pleuropneumoniae. American Journal of Veterinary 
Research 62(5): 676–681.
Loughmiller, J. A., Spire, M. F., Tokach, M. D., Dritz, S. S., Nelssen, J. L., Goodband, R. D. and 
Hogge, S. B. 2005. An evaluation of differences in mean body surface temperature 
with infrared thermography in growing pigs fed different dietary energy intake and 
concentration. Journal of Applied Animal Research 28(2): 73–80.
Lowe, G., Mc Cane, B., Sutherland, M., Waas, J., Schaefer ,A., Cox, N. and Stewart, M. 2020. 
Automated collection and analysis of infrared thermograms for measuring eye and 
cheek temperatures in calves. Animals: An Open Access Journal from MDPI 10(2): 
2–15.
Lowe, G. L., Sutherland, M. A., Waas, J. R., Schaefer, A. L., Cox, N. R. and Stewart, M. 2018. 
Physiological and behavioral responses as indicators for early disease detection in 
dairy calves. Journal of Dairy Science 102(6): 5389–5402. 
MacMillan, K., Cook, N. J. and Colazo, M. G. 2019. Evaluation of infrared thermography 
to identify illness in transition cows. WCDS Advances in Dairy Technology 31: 332.
Maharjan, D., Rodas-González, A., Tanner, A. R., Kennedy, V. C., Kirsch, J. D., Gaspers, 
J., Negrin-Pereira, N., Fontoura, A. B. P., Bauer, M. L., Swanson, K. C., Reynolds, L. 
P., Stokka, G., Ward, A. K., Dahlen, C. R., Neville, B., Wittenberg, K., McGeough, E., 
Vonnahme, K. A., Schaefer, A. L., López-Campos, O., Aalhus, J. L. and Ominski, K. 
H. 2018. Impact of needle-free injection devoice on injection site tissue damage in 
beef sub—primals. ASAS. Proceedings 2018 Vancouver. 
Marsot, M., Mei, J., Shan, X., Ye, L., Feng, P., Yan, X., Li, C. and Zhao, Y. 2020. An adaptive 
pig face recognition approach using convolutional neural networks. Computers and 
Electronics in Agriculture 173 1–10.
McLennan, K. M., Miller, A. L., Dalla Costa, E., Stucke, D., Corke, M. J., Broom, D. M. 
and Leach, M. C. 2019. Conceptual and methodological issues relating to pain 


---

﻿Developments in thermal imaging techniques
58
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
assessment in mammals: the development and utilisation of pain facial expression 
scales. Applied Animal Behaviour Science 217: 1–15.
Metzner, M., Sauter-Louis, C., Seemueller, A., Petzl, W. and Klee, W. 2014. Infrared 
thermography of the udder surface of dairy cattle: characteristics, methods and 
correlation with rectal temperature. Veterinary Journal 199(1): 57–62. 
Metzner, M., Sauter-Louis, C., Seemuellor, A., Petzl, W. and Zerbe, H. 2015. Infrared 
thermptgraphy of the udder after experimentally induced Escherichia coli mastitis 
in cows. Veterinary Journal 204(3): 360–362. 
Moe, R. O., Bohlin, J., Flø, A., Vasdal, G., Erlandsen, H., Guneriussen, E., Sjökvist, E. C. 
and Stubsjøen, S. M. 2018a. Effects of subclinical footpad dermatitis and emotional 
arousal on surface foot temperature recorded with infrared thermography in turkey 
toms (Meleagris gallopavo). Poultry Science 97(7): 2249–2257.
Moe, R. O., Flø, A., Bohlin, J., Vasdal, G., Erlandsen, H., Guneriussen, E., Sjökvist, E. C. 
and Stubsjøen, S. M. 2018b. Experimental factors affecting the within- and between-
individual variation of plantar foot surface temperatures in turkeys (Meleagris 
gallopovo) recorded with infrared thermography. Infrared Physics and Technology 
92: 381–386.
Montanholi, Y. R., Palme, R., Haas, L. S., Swanson, K. C., Vander Voort, G. and Miller, S. 
P. 2013. On the relationships between glucocorticoids and feed efficiency in beef 
cattle. Livestock Science 155(1): 130–136. 
Nasirahmadi, A., Edwards, S. A. and Sturm, B. 2017. Implementation of machine vision for 
detecting behaviour of cattle and pigs. Livestock Science 202: 25–38. 
Nikkhah, A. 2015. Infrared thermography as a prognostic livestock agrotechnology: a 
critique. Agrotechnology 04(1): 1.
Novotna, I., Langova, L. and Havlicek, Z. 2019. Risk factors and detection of lameness 
using infrared thermography in dairy cows—a review. Annals of Animal Science 
19(3): 563–578.
O’Brian, B., Hennessy, D. and Shalloo, L. 2019. Editorial. Precision Livestock Farming. 9th 
European Conference on Precision Farming. P7. Cork, Ireland. 26–29 August 2019. 
ISBN 978-1-84170-654-2. 
Okada, K., Takemura, K. and Sato, S. 2013. Investigation of various essential factors for 
optimum infrared thermography. Journal of Veterinary Medical Science 75(10): 
1349–1353.
Orman, A. and Endres, M. I. 2016. Use of thermal imaging for identification of foot 
lesions in dairy cattle. Acta Agriculturae Scandinavica, Section A—Animal Science 
66(1): 1–7.
Pampariene, I., Veikutis, V., Oberauskas, V., Zymantiene, J., Zelvyte, R., Stankevicius, A., 
Marciulionyte, D. and Palevicius, P. 2016. Thermography based inflammation moni-
toring of udder state in dairy cows: sensitivity and diagnostic priorities comparing 
with routine California mastitis test. Journal of Vibroengineering 18(1): 511–521. 
Parker, J. R. 1997. Algorithms for Image Processing and Computer Vision. New York: Wiley 
Computer Pub.
Poikalainen, V., Praks, J., Veermäe, I. and Estonian, E. K. 2012. Infrared temperature 
patterns of cow’s body as an indicator for health control at precision cattle farming. 
Agronomy Research Biosystem Engineering Special Issue 1: 187–194. 
Polat, B., Colak, A., Cengiz, M., Yanmaz, L. E., Oral, H., Bastan, A., Kaya, S. and Hayirli, A. 
2010. Sensitivity and specificity of infrared thermography in detection of subclinical 
mastitis in dairy cows. Journal of Dairy Science 93(8): 3525–3532. 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in thermal imaging techniques﻿
59
Proctor, H. S. and Carder, G. 2015. Measuring positive emotions in cows. Do visible eye 
whites tell us anything. Physiology and Behavior 147: 1–6. 
Racewicz, P., Sobek, J., Majewski, M. and Różańska-Zawieja, J. 2018. The use of thermal 
imaging measurements in dairy cow herds. Scientific Annals of Polish Society of 
Animal Production 14(1): 55–69. 
Rainwater-Lovett, K., Pacheco, J. M., Packer, C. and Rodriguez, L. L. 2009. Detection of 
foot-and-mouth disease virus infected cattle using infrared thermography. Veterinary 
Journal 180(3): 317–324.
Rekant, S. I., Lyons, M. A., Pacheco, J. M., Arzt, J. and Rodriguez, L. L. 2017. Veterinary 
applications of infrared thermography. American Journal of Veterinary Research 
77(1): 98–107. 
Sankur, B., Barendregt, W., Ince, C. and Bruining, H. A. 1992. Analysis of respiratory 
sounds induced ARDS in pigs. P 2537–2538. In: Proceedings of the Annual 
International Conference of the IEEE Engineering in Medicine and Biology Society 
(vol. 14). PTS 1–7 Morucci, J. P., Plonsey, R., Coatrieux, J. L. and Laxminarayan, S. 
(Eds). 
Sathiyabarathi, M., Jeyakumar, S., Manimaran, A., Jayaprakash, G., Pushpadass, H. A., 
Sivaram, M., Ramesha, K. P., Das, D. N., Kataktalware, M. A., Prakash, M. A. and Kumar, 
R. D. 2016. Infrared thermography: a potential noninvasive tool to monitor udder 
health status in dairy cows. Veterinary World 9(10): 1075–1081. 
Schaefer, A. L. and Cook, N. J. 2013. Heat generation and the role of infrared thermography 
in pathological conditions. P 69–78. In: Thermography: Current Status and Advances 
in Livestock Animals and in Veterinary Medicine Luzi, F., Mitchell, M., Costa, L. N. and 
Redaelli, V. (Eds.). Brescia: Brescia Foundation.
Schaefer, A. L., Cook, N. J., Bench, C., Chabot, J. B., Colyn, J., Liu, T., Okine, E. K., Stewart, 
M. and Webster, J. R. 2012. The non-invasive and automated detection of bovine 
respiratory disease onset in receiver calves using infrared thermography. Research 
in Veterinary Science 93(2): 928–935. 
Schaefer, A. L., Cook, N. J., Church, J. S., Basarab, J., Perry, B., Miller, C. and Tong, A. K. W. 
2007. The use of infrared thermography as an early indicator of bovine respiratory 
disease complex in calves. Research in Veterinary Science 83(3): 376–384.
Schaefer, A. L., Cook, N., Tessaro, S. V., Deregt, D., Desroches, G., Dubeski, P. L., Tong, A. K. 
W. and Godson, D. L. 2004. Early detection and prediction of infection using infrared 
thermography. Canadian Journal of Animal Science 84(1): 73–80.
Schaefer, A. L., Genho, D., Clisdell, R., von Gaza, H., Desroches, G., Heimer, L., Pelech, G., 
Grumpelt, B. and Paterson, R. 2018a. The automated and real time use of infrared 
thermography in the detection and correction of DFD and fevers in cattle. American 
Society of Animal Science Proceeding. Vancouver. 
Schaefer, A. L., Ominski, K., Thompson, S., Crow, G., Bench, C., Colyn, J., Rodas-Gonzalez, 
A., Maharjan, D., Bollum, R., Cook, N. J., Basarab, J. and von Gaza, H. 2018b. Energy 
utilization in cattle with steady state and non-steady state methods: the importance 
of thermal neutrality. Heliyon 4(10): e00843: 1–22.
Schaefer, A. L., Jones, S. D. M., Tong, A. K. W. and Vincent, B. C. 1988. The effects of fasting 
and transportation on beef cattle. 1. Acid-base-electrolyte balance and infrared heat 
loss of beef cattle. Livestock Production Science 20: 15–24. 
Schofield, C. P., Whittemore, C. T., Green, D. M. and Pascual, M. D. 2002. The determination 
of beginning and end-of-period live weights of growing pigs. Journal of the Science 
of Food and Agriculture 82(14): 1672–1675. 


---

﻿Developments in thermal imaging techniques
60
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Scoley, G. E., Gordon, A. W. and Morrison, S. J. 2019. Use of thermal imaging in dairy 
calves: exploring the repeatability and accuracy of measures taken from different 
anatomical regions. Translational Animal Science 3(1): 564–576.
Sellier, N., Guettier, E. and Staub, C. 2014. A review of methods to measure animal body 
temperature in precision farming. American Journal of Agricultural Science and 
Technology 2(2): 74–99.
Soerensen, D. D. and Pedersen, L. J. 2015. Infrared skin temperature measurements for 
monitoring health in pigs: a review. Acta Veterinaria Scandinavica 57(1): 5.
Song, X. Y., Leroy, T., Vranken, E., Maertens, W., Sonck, B. and Berckmans, D. 2008. 
Automatic detection of lameness in dairy cattle—vision based trackway analysis in 
cow’s locomotion. Computers and Electronics in Agriculture 64(1): 39–44. 
Stewart, M., Schaefer, A. L., Sutherland, M. A. and Wilson, M. T. 2015. Automated 
applications of infrared thermography for disease detection in cattle. Proceedings P 
711–717. In: 7th European Conference on Precision Farming Sept. 2015 M. Guarino 
and D. Berckmans (Eds). Milan, Italy.
Stewart, M., Wilson, M. T., Schaefer, A. L., Huddart, F. and Sutherland, M. A. 2017. The use 
of infrared thermography and accelerometers for remote monitoring of dairy cow 
health and welfare. Journal of Dairy Science 100(5): 3893–3901. 
Unruh, E. M., Theurer, M. E., White, B. J., Larson, R. L., Drouillard, J. S. and Schrag, N. 
2017. Evaluation of infrared thermography as a diagnostic tool to predict heat stress 
events in feedlot cattle. American Journal of Veterinary Research 78(7): 771–777.
Wolfert, S., Ge, L., Verdouw, C. and Bogaardt, M.-J. 2017. Big data in smart farming—a 
review. Agricultural Systems 153: 69–80.
Wouters, P. R., Geers, R., Parduyns, G., Goossens, K., Truyen, B., Goedseels, V. and Van der 
Stuyft, E. 1990. Image-analysis parameters as inputs for automatic environmental 
temperature control in piglet houses. Computers and Electronics in Agriculture 5(3): 
233–246. 
Zaninelli, M., Redaelli, V., Luzi, F., Bontempo, V., Dell’Orto, V. and Savoini, G. 2017. A 
monitoring system for laying hens that uses a detection sensor based on infrared 
technology and image pattern recognition. Sensors 17(6): 1195.
Zhao, Y., Xin, H. and Dong, B. 2013. Use of infrared thermography to assess laying-hen 
feather coverage. Poultry Science 92(2): 295–302.


---

http://dx.doi.org/10.19103/AS.2021.0090.03
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Chapter 3
Developments in acoustic techniques 
to assess livestock health
Erik Vranken, SoundTalks NV, Belgium and KU Leuven M3-BIORES – Measure, Model & 
Manage Bioresponses, Belgium; Daniel Berckmans, KU Leuven M3-BIORES - Measure, Model 
& Manage Bioresponses and BioRICS NV, Belgium; and Wim Buyens and Dries Berckmans, 
SoundTalks NV, Belgium
	 1	
Introduction
	 2	
Animal vocalizations and sounds produced
	 3	
Sound recording, features and digital signal processing
	 4	
Sound applications for monitoring of pigs
	 5	
Sound applications for monitoring poultry
	 6	
Sound applications for monitoring cattle
	 7	
From science to practical applications
	 8	
Status of the current sound applications for pigs, poultry and cattle
	 9	
Conclusion
	10	
Where to look for further information
	11	
References
1 Introduction
In the past two decades, an increasing amount of research has been elaborated 
in the field of precision livestock farming (PLF). PLF systems aim to offer a real-
time monitoring and management system that focuses on improving the lives 
of the animals by warning when problems arise so that the farmer may take 
immediate action. Continuous, fully automatic monitoring and improvement 
of animal health and welfare, product yields and environmental impacts 
become possible. Precision Livestock Farming assumes that continuous direct 
monitoring or observation of animals will enable farmers to detect and control 
the health and welfare status of their animals at any given time.
Nowadays, farmers can use modern technologies to measure different 
parameters on the farm, such as indoor climate, feed and water consumption, 
ventilation and heating/cooling inputs, but few of the tools available to date 


---

﻿Developments in acoustic techniques to assess livestock health
62
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
have focussed on the most important participant in the production process, the 
animal (Berckmans, 2014).
Sound analysis is a convenient method for automatic continuous recording 
of animal responses: it is non-invasive to the animal, as microphones measuring 
the sound can be mounted within the animal house without causing additional 
stress to the animal. Compared to image analysis, a single sound monitor 
covers a bigger area in the house, monitors more animals and is not influenced 
by light conditions. In the past decades, a lot of attention has been given to 
measuring and analyzing animal vocalizations and other environmental 
sounds, but so far most of the applications are mainly based on experiments 
at laboratory scale or research farms and the ones that use field measurements 
often lack scientific validation. Only a few systems have been commercialized 
yet.
In this chapter, we give an overview of sound monitoring and its 
applications for different livestock species (pigs, poultry and cattle) while 
performing a critical review on the status of the current technological 
developments.
2 Animal vocalizations and sounds produced
The majority of livestock sounds were initially recorded in common environmental 
conditions (e.g. in a livestock building) and were focussed mainly on evaluating 
the behaviour or health status of the animals (e.g. feeding, social conﬂict, 
respiratory diseases, etc.). On the other hand, laboratory experiments under 
well-controlled conditions were used to uncover the meaning of the observed 
sounds. For example, it has been revealed that an increased vocalization rate of 
pigs and calves is indicative of the excitement and their degree of fearfulness 
to novelty and social separation (Fraser, 1974; Von Borell and Ladewig, 1992).
There is a continuous search for new methodical approaches allowing more 
exact description and interpretation of animal vocalizations. These approaches 
range from periodic vocal-fold vibration to completely atonal turbulent noise. 
Between these states, non-linear dynamics appear in the sounds. It has been 
hypothesized that an increased appearance of non-linear phenomena is 
correlated with a worsened condition of an animal or with the effort that was 
put on the vocalization production (Manteuffel et al., 2004).
It can be stated that the applications to localize and monitor the health 
and well-being of livestock animals are feasible with sound analysis. For each 
application, the main effort is to develop an algorithm for automatic detection 
of sound events and then associate these specific sound events to health, 
distress and abnormal behaviour. However, the analysis of animal-produced 
sounds is still in an initial phase and a very limited number of technologies have 
been commercialized yet with installations in the field.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in acoustic techniques to assess livestock health﻿
63
3 Sound recording, features and digital signal 
processing
Sound analysis is a valid method for automatic continuous recording of animal 
variables that is non-invasive to the animal, as the microphones measuring the 
sound can be mounted within the animal house without causing additional 
stress to the animal. Within the PLF research field and sound analysis, quite a 
lot of attention has been given for measuring the animal vocalizations.
The first step in the sound analysis is the acquisition of the raw sound data 
(i.e. the input data). Sound is recorded and saved in blocks for a certain time, 
which can easily be adapted. For recording the sounds, the sampling frequency 
can also be adapted and the most optimal position for mounting the microphone 
should be explored. This includes the height of the microphone and the relative 
position from the walls and disruptive sound sources (e.g. ventilation). The 
sound data also needs pre-processing, which is a sound analysis procedure to 
separate the clear sound sources, also called ‘foreground sounds’ (e.g. animal 
vocalizations and knocking sounds), from specific interfering noises, also called 
‘background noises’ (e.g. noise from fan and heaters).
After completing data collection and removal of the background noises, 
the next step is to extract meaningful information from the signal. This process 
is commonly termed ‘audio feature extraction’. This can be carried out in the 
time domain, but most algorithms focus on the time–frequency domain. To 
transform a signal from the time domain to the frequency domain, a discrete 
Fourier transform is often used. This Fourier transform breaks down a signal 
into several different sinusoidal functions, each with its own frequency, phase 
and amplitude values. When a signal is converted to the frequency domain, it 
is possible to extract several acoustic features, such as Mel frequency cepstrum 
coefficients (MFCCs), which gained considerable attention because of their 
success in human speech recognition algorithms.
To distinguish various types or individual characteristics of animal 
vocalizations, the following procedures have been applied:
	
1	 Standard statistical methods (e.g. ANOVA, t-test, Wilcoxon test) if few 
selected features (e.g. fundamental frequency, duration and rate) are 
sufﬁcient for discrimination.
	
2	 Complex statistical methods to compare groups of features (e.g. 
correlation analysis, discriminant analysis and cluster analysis) if the 
complex quality of a call, described by a set of features, is important 
(Schrader and Hammerschmidt, 1997).
	
3	 Neural Networks (NN) allow applications in noisy environments because 
they tolerate variations of a trained feature set (Schön et al., 2001., 
Chedad et al., 2001).


---

﻿Developments in acoustic techniques to assess livestock health
64
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
	
4	 Hidden Markov Models (HMM) allow an arbitrary number of different 
vocalizations to be classiﬁed, but this demands a speciﬁc HMM for each 
type of vocalization. A given utterance is then attributed to the best-
ﬁtting HMM (Jahns et al., 1997a,b).
Recent trends in sound classification have implemented a variety of deep 
learning methods. A simple definition of deep learning refers to supervised 
and unsupervised machine learning algorithms that carry out a variety of tasks 
(such as classification, data generation, translation and prediction) using very 
large datasets (big data) and large neutral networks.
4 Sound applications for monitoring of pigs
Pig vocalizations are an important sound with valuable information for the farmer. 
For instance, high-frequency calls of pigs have already been linked to stressful 
situations (Manteuffel et al., 2004). Several studies on piglet vocalizations and 
sounds in stressful situations have focussed on analysing high-frequency calls 
caused by castration practices (White et al., 1995; Weary et al., 1998; Puppe 
et al., 2003), cold stress (Hillmann et al., 2004) or heat stress (Ferrari et al., 
2013a). Other examples are screams due to the crushing of piglets (Illmann 
et al., 2013) or manipulation of animals with an electric shock (Düpjan et al., 
2008). Several other studies conducted analyses on three pig sound events: 
screaming, squealing and grunting (Marx et al., 2003; Von Borell et al., 2009).
Moreover, animal sounds such as coughs could be linked to respiratory 
diseases and thus to the animal health status (Van Hirtum and Berckmans, 2003; 
Silva et al., 2008). A study of Berckmans Jr. et al. (2015) showed that a detection 
tool could give warnings 2 weeks earlier, compared to a situation where the 
pigs were observed by the farmer and the veterinarian. In addition to the cough 
detection, Van Hirtum and Berckmans (2002), Exadaktylos et al. (2008a,b) and 
Ferrari et al. (2008a,b) showed that it is possible to decipher cough between 
healthy and sick pigs.
Characterization of temporal and spatial patterns of clinical respiratory 
episodes in growing pigs using continuous pig cough monitoring was used to 
calculate an algorithm-based respiratory distress index. This technology was 
commercialized by SoundTalks NV, Belgium (Polson et al., 2018).
To conclude, continuous automated analysis of pig sounds can be useful 
for assessing the animal’s condition in terms of welfare and health status.
5 Sound applications for monitoring poultry
The first research on chicken was focusing on the effect of sounds on chicken 
or chicken embryos (Stadelman, 1958). Only 20 years later research started on 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in acoustic techniques to assess livestock health﻿
65
sound produced by chicken (Brackenbury, 1978). It lasted till 1994 before the 
research was done on the meaning of the sound produced by birds (Marler and 
Evans, 1996).
Chicken vocalizations have been shown to have specific patterns when 
the chicks are exposed to cold stress (Bugden and Evans, 1999). The thermal 
comfort of chicks has been shown to have links with the amplitude and 
frequency of calls (Moura et al., 2008a).
Also, chicken vocalizations are directly linked to other stressors. In an 
experimental design, it was demonstrated that distress calls of chickens were 
mediated by isolation (Feltenstein et al., 2002). In another study, a method 
has been developed that could be used for stress monitoring of a flock. The 
method was based on multiparametric sound analysis (Mair et al., 2001).
It also has been presented in the literature that different types of poultry 
calls, such as distress or happy calls, could be identified based on their frequency 
characteristics (Marx et al., 2001; Ghesquire et al., 2002). Also, attempts were 
made to automatically classify these calls and relate them to animal welfare 
(Pereira et al., 2011).
Furthermore, in relation to respiratory diseases in chickens, which are 
commonly observed in poultry flocks, several studies have used sound analysis 
as a detection method. One clinical sign often observed when respiratory 
diseases occur is sneezing, for example, Newcastle disease (Austic and Nesheim, 
1990), respiratory disease complex (McMullin, 2004), infectious bronchitis 
(McMullin, 2004; Ignjatović and Sapats, 2000) and avian influenza (Spickler, 
2015). In a recent study at KU Leuven, an algorithm enabled the monitoring 
of the number of sneezes in an experimental group of broilers (Carpentier 
et al., 2019). This work represents the first step towards the development of an 
automated sound-based monitoring system for poultry health.
However, the potential of the use of microphones in poultry is not limited 
to automatic recording of vocalizations but can, for example, also be used to 
measure growth rate (Fontana et al., 2015) and very accurate real feed uptake 
by broilers using the pecking sound (Aydin et al., 2014). The unique feature 
in the latter case is that a sound detection system was defined based on a 
sound sensor attached to the feeder pan. In this way, it was possible to perform 
and analyse sound measurements in real time in a fully non-invasive, but still 
automated, manner during the full growth process of this group of animals.
6 Sound applications for monitoring cattle
Several authors have tried to describe and classify the occurrence of different 
forms of vocalization in cattle using spectrographic methods (Kiley, 1972; Hall 
et al., 1988). Kiley (1972) identiﬁed six different calls occurring as a part of a 
continuum rather than as discrete calls. Also, the communicative functions of 


---

﻿Developments in acoustic techniques to assess livestock health
66
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
the vocalization in cattle were investigated, for example, the mother calls by 
calves (Barfield et al., 1994; Marchant-Forde et al., 2002). Jahns et al. (1997a) 
developed a method to identify cattle by sound analysis. With increasing 
interest in measures of welfare, the study of vocalizations of cattle is in progress. 
Watts and Stookey (2000) have studied the vocal behaviour of cattle as a 
potentially useful indicator of their physiological and psychological state. But 
communicative function and the causes of the vocal behaviour are rather poorly 
understood (Watts and Stookey, 2000), and a considerable individual variability 
in vocal response may complicate a clear evaluation concerning welfare (Watts 
and Stookey, 2001).
It has also been suggested that the scoring of vocalization can be used as 
a very simple indicator for handling equipment problems in slaughter plants 
(Grandin, 1998, 2001). The hot-iron branding of calves obviously causes severe 
pain and results in high-pitch vocalizations. It has also been demonstrated that 
both cows and calves vocalize in response to separation (Weary and Chua, 2000; 
Flower and Weary, 2001; Watts and Stookey, 2001; Marchant-Forde et al., 2002). 
Brief periods of social isolation in unfamiliar surroundings seem to be stressful 
to cows as indicated by an increased incidence of high-frequency vocalization 
and paralleled by activation of the hypothalamic–pituitary–adrenocortical axis 
(Rushen et al., 1999). Cow vocalizations after separation were able to release 
cardiac responses in calves (Marchant-Forde et al., 2002) indicating that also 
the perception of conspeciﬁc vocalizations could affect their welfare. Moreover, 
Thomas et al. (2001) demonstrated that some variations in the vocal response 
of calves to weaning and separation (e.g. an increase of incidence and 
fundamental frequency) were also correlated to milk deprivation. This indicates 
that vocal utterances of calves can include information on general needs like 
feed and distressing housing.
Green et  al. (2017) provided an excellent review of the evolution of 
cattle vocal communication, as well as an overview of how these vocalizations 
relate to various welfare contexts. They separated cattle vocalization functions 
according to individuality of vocalizations, vocal recognition, calf separation, 
social isolation, oestrus, feeding and painful husbandry procedures. As known 
for all living organisms, individual differences also play a role in cattle. Cattle 
calls contain information on individuality due to high levels of inter-cow 
variability in the acoustic characteristic of their vocalizations. This allows for 
each animal to be identified by the ‘uniqueness’ of their call (Padilla de la Torre 
et al., 2016; Watts and Stookey, 2001). Cattle are herd animals, and isolation 
from their conspecifics results in physiological changes in the animal such as 
increased heart rate, salivary cortisol, urination and defaecation rates and an 
increase in vocal responses (Muller and Schrader, 2005). Green et al. (2017) 
could create a database of audio recordings of different cattle vocalizations 
and their related contexts. It was suggested that different machine learning 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in acoustic techniques to assess livestock health﻿
67
algorithms could potentially be trained using labelled datasets in order to 
identify the vocalization, and thus the context in which it occurred. Cattle 
cough sounds have been classified using labelled data from a variety of 
recordings, which were identified by a human labeller using a combination 
of audio and visual scoring (Vandermeulen et al., 2016). They labelled a total 
of 205 min of sounds, resulting in 285 labelled calf coughs. They extracted 
features by calculating the Fast Fourier Transformations (FFT) of the incoming 
audio, removing the background noise and reducing the resolution in the 
spectrograms by summing the frequencies into 12 separate bands. They 
also calculated the duration of the cough. An example-based classifier was 
used to compare the rough reduced spectrogram of incoming audio with the 
reduced spectrogram of the labelled data. This was achieved by calculating 
the Euclidean distance between the two rough spectrograms. The lower the 
distance, the more it resembled its corresponding spectrogram. This research 
achieved a 98% specificity rate (true negatives) and 52% sensitivity rate (true 
positive). Despite the low sensitivity, the algorithm was still able to detect 
increased periods of coughing, allowing farmers to administer treatment for the 
respiratory disorder. Cattle grazing sounds have also been analysed in order to 
determine the relationship between behaviour and acoustics measurements 
with herbage dry matter intake (Galli et al., 2018). This was achieved by 
attaching microphones and cameras to a cow’s forehead and exposing the 
cattle to different treatments which include varied plant species, two different 
plant heights, increasing the herbage mass and the number of bites it takes to 
finish (10–30). The sounds were analysed by extracting the energy flux density 
from the sounds. It was found that energy flux density related linearly to dry 
matter intake.
It can be concluded that sound processing techniques and complex 
statistical methods can help to analyse speciﬁc calls or call features of 
cattle. Thus, the state of an animal can be evaluated, or individuals may be 
discriminated (Jahns et al., 1997a; Ikeda and Ishii, 2001).
Deﬁnite solutions or systems, however, are apparently not yet commercially 
available.
7 From science to practical applications
Although interesting results have been obtained in the above-mentioned 
publications and citations, most of the research was mainly based on 
experiments in controlled environments, research farms or lab conditions. Still 
today, too many researchers are repeating work that has been published already 
some time ago, all in lab conditions. The extension towards the monitoring 
of vocalizations and other sounds in commercial farms is not straightforward 
and needs substantial investigational activities, such as validation against gold 


---

﻿Developments in acoustic techniques to assess livestock health
68
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
standards and accurate labelling in different conditions (house dimensions and 
types, building materials, type of animals, environmental noises etc.).
The European Commission has funded several research projects in 
PLF (e.g. BRIGHTANIMAL, BIOBUSINESS, ALL-SMART-PIGS, EU-PLF and 
SMARTAGRIHUBS). These projects have demonstrated that PLF (1) can indeed 
stay operational 24/7 in commercial farms and (2) has a significant potential to 
automate the continuous measurement of key indicators on farm using modern 
technologies such as image analysis, sound analysis and novel sensors. From 
the outcome of these projects, it became clear that sound analysis is a very 
interesting technology for groups of animals with the advantage that the 
animals are not touched or influenced by the technology while measurements 
can be done continuously, also during dark periods and from a relatively great 
distance with an only limited number of sensors for a high number of animals.
A commercial product needs a combination of hardware, working in a 
reliable way within the harsh environment of a livestock house, complying with 
certain technical and safety standards in combination with software, a good 
user interface, a backup solution to store data, an auto-restart function in case 
of power failure, manual and help functions, installers who can install and 
service the product, and so on.
SoundTalks NV (Belgium), a spinoff of KU Leuven and the University of 
Milan was one of the first companies that developed a commercial product 
(‘Pig Cough Monitor’) that was successfully introduced in 2012.
From literature and expertise in running and past research projects, 
we know that the analysis and interpretation of sounds collected in pig and 
poultry farms is a powerful tool when studying the behaviour, welfare, health 
and production performance of the animals. Deviations from optimal sound 
patterns can be detected by continuous automated monitoring and used by 
animal caretakers to decide on actions to be taken.
Moreover, to design robust algorithms for monitoring the health and 
welfare of piglets, more (labelled) data need to be collected with more recent 
(reliable) hardware, such as ‘SOMO Gen 2’ (Sound Monitor Generation 2, 
SoundTalks NV).
With the first version of the ‘Pig Cough Monitor’, SoundTalks was active 
in several EU and regional research projects, where the potential for practical 
implementation at farm level was evaluated:
	•
In the EU-projects ‘ALL-SMART-PIGS’ and ‘EU-PLF’, the technical and 
economic viability of PLF technologies in European pig farming was 
tested and demonstrated in commercial livestock houses. Living lab 
infrastructure was established for bringing innovative PLF technologies to 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in acoustic techniques to assess livestock health﻿
69
two Hungarian, two Spanish, two Dutch, two French, one Italian and one 
North Irish pig farmers. In the EU-PLF project, SoundTalks also installed 
Sound Monitors in five broiler farms, ten pig farms and one cattle research 
farm, distributed over in total 12 European countries.
	•
Demonstration project ‘PLF’ in Belgium, in which health monitoring of 
fattening pigs through sound monitoring with established sound algorithms 
was done, with the purpose of training farmers and demonstrating PLF 
technology in ten Belgium farms.
	•
EU-project ‘LESSAntibiotics’: Its aim was to work towards the reduction 
of the use of antimicrobial compounds and avoid antimicrobial 
resistance in the food chain by combining novel developed feed 
additives and sound technology for health monitoring of piglets. 
First attempts were made to track coughs, sneezes and activities 
automatically with newly developed sound algorithms, but the 
performance was not yet optimal.
The expertise who developed these projects clearly showed and demonstrated 
(1) that sound monitoring as a PLF technology can work 24/7 in commercial 
farms and (2) that keeping such systems running is challenging due to the 
complexity of animal responses in developing early warning tools and the 
need to extend the application to other animal sounds and other species such 
as poultry. But all the projects showed and convinced the researchers and the 
companies about the high potential of the technology.
8 Status of the current sound applications for pigs, 
poultry and cattle
In Tables 1, 2 and 3, an overview of the most relevant sound applications for 
pigs, poultry and cattle based on a screening of relevant scientific literature on 
sound monitoring is given. The screening was done in Web of Science with key 
words ‘sound’ or ‘sound analysis’ in combination with ‘pig or swine’, ‘poultry 
or chicken’ and ‘cattle or beef’. For each of the applications, the status of the 
development is indicated at different levels (listed below) in the tables:
	
1	 Animal species;
	
2	 Sound application;
	
3	 Scale;
	
4	 Validated;
	
5	 Commercially available;
	
6	 Summary.


---

﻿Developments in acoustic techniques to assess livestock health
70
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Table 1 Relevant publications on pigs’ sounds
Citation
Animal 
species
Sound 
application
Scale
Validated
Commercially 
available
Summary
General noise levels
Da Silva et al. 
(2012)
Five piglets
General dB 
level
Lab experiment
No
No
Assess the influence of environmental variables (e.g. 
temp and RH) on sound level emitted by piglets and 
quantify the sound bands using dB compared to 
thermal comfort (= comfort condition – alert condition – 
thermal stress condition).
Wegner et al. 
(2019)
Pigs
General dB 
level
214 conventional 
commercial 
farms (Germany)
Unknown
Unknown
Reveal the noise status in the pig’s environment. Overall 
noise level and evaluate the suitability of noise as an 
animal welfare indicator (e.g. noise analysis with age, 
feed, floors, and air systems). No statistical association 
between animal health (aggression) factors and noise 
levels. 
Damasceno 
et al. (2019)
Piglets
General 
dB level 
distribution
Experimental 
farm (Brazil)
No
No
Evaluate welfare and spatial distribution of noise levels 
in swine nursery: first 3 weeks of life. Climate conditions 
were evaluated. The ambience condition inside the bay 
of the nursery does NOT provide comfort to piglets. 
Stress-related vocalizations
Schrader and 
Todt (1998)
Pigs
Vocalizations 
& stress
Laboratory 
conditions 
(Germany)
No 
No
Vocalizations = reliable cues for particular endocrine 
stress responses? (By analysing blood samples & 
analysing recordings of vocalizations and non-vocal 
activities.) Four types of vocalizations were detected 
within two treatments. Possible effects of central stress 
reactions on both control of vocalization and activation 
of endocrine stress responses.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in acoustic techniques to assess livestock health﻿
71
Schön et al. 
(2001)
Piglets, pigs, 
sows
Stress 
screams, 
grunts, 
nursing grunts
Unknown
Unknown 
No
Development of a procedure that allows 
characterization, classification, and visualization of 
cluster structures of stress calls. Used to discriminate 
individual piglets by their scream characteristics and to 
classify stress calls versus other calls/background noise.
Schön et al. 
(2004)
Pigs
Levels of 
stress calls
Research 
institute and 
practical farming
Unknown
No ‘as a 
stand-alone 
device’ 
‘STREMODO’ 
‘present 
development 
stage’ 
Development of a system to monitor and record levels 
of stress calls (indicates duration and intensity of stress 
screaming).
Moura et al. 
(2008b)
Piglets
Vocalizations 
(stressful and 
non-stressful 
situations)
Commercial 
swine farm
Yes 
(commercial 
swine farm)
No
Development of software (using Delphi 5) to monitor 
and analyse distinct sounds correlating the noise 
response with levels of stress for assessing welfare. 
Borell et al. 
(2009)
Piglets
Grunting, 
squealing and 
screaming
Unknown
Yes (open-
field study)
Unknown
Classification of three different classes of piglet 
vocalizations: grunting, squealing and screaming. 
Group-farrowing versus single-farrowing system differ 
for duration, energy & relative maximum levels.
Ferrari et al. 
(2013a)
Piglets
Vocalizations
Experimental 
farm
No
No
Determine whether heat stress induces specific 
vocalizations in piglets and how these vocalizations 
acoustically differ from normal vocalizations. Frequency, 
duration and amplitude showed clear differences.
Cough/respiratory disease/air quality
Moshou et al. 
(2001)
Pigs
Cough
Laboratory 
conditions
No 
No
Build an intelligent alarm system used for the early 
detection of coughs. New approach to distinguish 
coughs from grunts, metal clanging, etc. (neural 
network). 
(Continued)


---

﻿Developments in acoustic techniques to assess livestock health
72
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Van Hirtum 
and Berckmans 
(2003)
Six piglets
Cough
Laboratory 
conditions
No 
No
Acoustic indicator for appearance/absence of coughing 
based on time and frequency characteristics of sounds. 
Positive cough recognition of 92% and misclassification 
of 21%.
Aerts et al. 
(2005)
Ten pigs
Coughs 
(labelling)
Experimental 
farm (Belgium)
No
No
Give an overview of the attained results in cough 
recognition and define a methodology to label 
cough data. Underestimations of up to 94% in the 
number of coughs when labelling in an audio-visual 
way. Differences were found for different observers. 
Additional research is needed.
Silva et al. 
(2008)
Pigs
Cough 
(localization)
Unknown (‘a pig 
stable in Milan’) 
‘Stable in field 
condition’
Yes
No
Proposing an algorithm for localizing cough sounds by 
using the difference in arrival time of a sound signal 
between different microphones. -> Visualizing spread of 
respiratory diseases.
Ferrariet al. 
(2008a)
Pigs
Cough 
(distinguish 
between 
symptomatic 
or non-
symptomatic)
Field and 
laboratory 
conditions
No
No
To describe the acoustic features of cough sounds from 
a lung infection and compare these with healthy cough 
sounds. Sick animals -> Lower root mean square error, 
lower peak frequency, longer duration and shorter 
intervals between coughing.
Exadaktylos 
et al. (2008b)
Pigs
Cough (sick & 
localization)
Laboratory 
conditions and 
field conditions 
(‘a pig stable in 
Milan’)
No
No
Automated online recognition and localization of sick 
coughs. Autoregression analysis for the sound signal. 
Correct identification ratio between 73% and 93%.
Citation
Animal 
species
Sound 
application
Scale
Validated
Commercially 
available
Summary
Table 1 (Continued)


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in acoustic techniques to assess livestock health﻿
73
Exadaktylos 
et al. (2008a)
Pigs
Coughs 
Laboratory 
conditions
No
No
Extend existing cough identification methods and 
propose a real-time algorithm for identifying sick 
coughs. (Based on frequency domain characteristics of 
the signal, improved procedure to extract the reference 
-> speed up diagnosis and treatment.) Eighty-five per 
cent overall correct classification ratio with 82% sick 
cough correctly identified.
Ferrari et al. 
(2008b)
Pigs
Cough 
(frequencies & 
duration)
Two intensive 
pig farms
No
No
Compare acoustic features (peak frequency and 
duration) of cough sounds (infectious versus healthy). 
Infected animals -> Considerably lower peak frequency 
and longer mean duration -> can be used in an 
algorithm-based alarm system. 
Silva et al. 
(2009)
Pigs
Coughs
Unknown
No
No
Assess if the dynamics in the energy envelope of coughs 
are related to pathological conditions of the respiratory 
system. Time constant (duration) is significantly higher 
for the decay of coughs from sick pigs (Pasteurella 
multocida) compared to non-infected pigs.
Ferrari et al. 
(2009)
Pigs
Coughs (peak 
frequency and 
duration)
Laboratory and 
field conditions
No
No
To improve labelling of coughs giving physic features to 
specific sounds. In the next step, these characteristics are 
the input for an automated alarm (algorithm for cough 
detection). A distinction (sound) between pathological 
and healthy cough can be made (sick cough = lower 
peak frequency, longer duration of cough).
Gutierrez et al. 
(2010)
36 pigs
Cough
Commercial farm No
Unknown
Classifying the different porcine wasting diseases 
through sound analysis (differences in acoustic 
footprints of coughs in PCV2, PRRS, MH infected pigs 
versus normal cough). Normal cough = highest pitch 
level, MH = highest intensity, all coughs statistically 
different from each other. No statistical difference 
regarding the duration of cough.
(Continued)


---

﻿Developments in acoustic techniques to assess livestock health
74
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Ferrari et al. 
(2013b)
Pigs
Cough
Unknown
Unknown
Unknown
A summary on how sound analysis may be used for 
intensive piggeries health monitoring: comparing the 
acoustic features (peak frequency, duration of sound, 
energy envelope and time constant) of different types 
of cough sounds, analysing their acoustic features and 
how they may be used in an algorithm-based alarm 
system to automatically identify cough sounds and 
provide farmers with an early warning about the health 
status of their herds.
Berckmans et al. 
(2015)
Pigs
Cough
Ten fattening 
pig farms across 
Europe
Yes
Yes
To present an example of a successful sound-based 
PLF product (the respiratory distress monitor) and to 
encourage the reader to consider performing sound-
based PLF research in the future. The effectiveness of 
the monitor as an early warning is shown by discussion 
of five different use cases.
Polson et al. 
(2018)
Pigs
Cough
Commercial 
wean-to-finish 
farm (2400 pigs)
Yes
Yes
To characterize the temporal and spatial patterns 
of clinical episodes of swine respiratory diseases of 
growing pigs under large-scale commercial production 
conditions using a continuous audio monitoring system.
Polson et al. 
(n.d.)
Pigs
Cough
Three 
commercial 
wean-to-finish 
farms (1200 to 
2400 pigs)
Yes
Yes
To evaluate the optimal placement and configuration of 
a continuous sound monitoring system in large airspace 
buildings in the United States containing growing 
pigs to enable both a high sensitivity for detection 
and establishing directionality of clinical respiratory 
episodes.
Citation
Animal 
species
Sound 
application
Scale
Validated
Commercially 
available
Summary
Table 1 (Continued)


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in acoustic techniques to assess livestock health﻿
75
Zhuang et al. 
(2019)
Guinea pig
Coughs
Lab experiment
Unknown
Unknown
To validate a novel recording/analysis system that 
automatically counts coughs and differentiates cough 
patterns.
Wang et al. 
(2019)
84 pigs 
(weaners)
Coughs
Commercial farm 
(China)
No
No/unknown
Identify the relationship between sounds and air quality. 
Power spectral density significantly differed in sounds 
under different air qualities. The developed algorithm 
has an average recognition rate of 95%.
Pain-related vocalizations
Marx et al. 
(2003)
70 piglets
Grunt, squeal, 
scream
Commercial farm 
(Germany)
No 
No
Classify vocalizations during castration and assess 
alterations in vocalizations under local anaesthesia 
(multiparametric call analysis). Three types = grunt, 
squeal and scream. Without anaesthesia = double the 
number of screams (screams from castration= lower 
peak and main frequency than squeals).
Schön et al. 
(2006)
19 male 
piglets
Screams
Unknown
Unknown
Unknown
To examine various parameters of the vocalization 
of piglets during the three phases of the castration 
process. High frequency calls detected by STREMODO.
Vandermeulen 
et al. (2015)
27 grower 
pigs
Screams
Experimental 
farm (BE 
Merelbeke)
No
No
Understanding which sound features (formant structure, 
power, frequency content, variability and duration) 
define a scream -> a method to detect screams was 
developed. Seventy-two per cent sensitivity, 91% 
specificity and 83% precision.
Emotional state/human manipulation/nursing sounds
Blackshaw et al. 
(1996)
Piglet/sow
Nursing 
sounds
Veterinary 
Science Farm 
(Australia)
No
No
Characterize individual nursing sounds using Canary 
1.2 Software (spectrogram, auditory features) (min, max, 
main frequency, length, gap and volume). -> sows can 
be distinguished by their vocalizations.
(Continued)


---

﻿Developments in acoustic techniques to assess livestock health
76
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Marchant et al. 
(2001)
67 gilts 
Single grunts, 
single squeals 
and rapidly 
repeated 
grunts
Unknown
No
No
Categorize and ascribe the function of vocalizations 
during a standard human approach test. Behaviour and 
sound were recorded -> 3 types of calls: single grunts 
(investigatory behavior/contact call), single squeals 
(higher level of arousal) and rapidly repeated grunts 
(greeting/threat function) (all three in short and long 
types).
Maigrot et al. 
(2018)
19 wild 
boars
Observations 
+ recordings 
of grunts, 
screams and 
squeal
Wildlife park 
(Switzerland)
Unknown
Unknown
Investigating the vocal expression (energy quartiles, 
duration and formants) of emotional valence in wild 
boars. Wild boars can vocally express their emotional 
states. Could be used to tell something about their 
welfare. (Grunts = positive situation, squeal and scream 
= negative situation).
Citation
Animal 
species
Sound 
application
Scale
Validated
Commercially 
available
Summary
Table 1 (Continued)


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in acoustic techniques to assess livestock health﻿
77
Table 2 Relevant publications on poultry sounds
Reference
Animal 
species
Sound 
application
Scale
Validated
Commercially 
available
Summary
Health monitoring
Sadeghi et al. 
(2015)
Ross 
chickens
Vocalization
University
Yes 
(validation 
of network 
and classifier 
structure)
no
Clostridium perfringens type A (intestinal) detection 
through vocalization. Classification accuracy was 66.6% 
and 100% for days 16 and 22; i.e. two and eight days 
after the disease, respectively. The vocalization of 
infected chickens presented lower sound intensity than 
healthy ones but presented higher frequency within the 
main low-frequency range. Vocalization of the infected 
birds was less uniform and more dispersed than that 
of the healthy ones. the neural network was able to 
differentiate vocalization samples of healthy chickens 
from those of unhealthy ones with 100% accuracy
Banakar et al. 
(2016)
Ross 
308 chickens
Sound signals 
in frequency 
and time–
frequency 
domains,
Agricultural 
School (Tehran)
No
no
An intelligent device for diagnosing avian respiratory 
diseases. Newcastle disease, Bronchitis Virus & 
Avian Influenza. Sound signals = frequency and 
time–frequency domains. 41.35% and 83.33% or 
91.15% accuracy. Main aim of this study = develop 
AI methodology based on signal processing. -> 
Developed an electronic device
Huang et al. 
(2019)
Leghorn 
chicken
Sound 
for avian 
influenza virus 
Experimental 
setups (Belgium)
? (Four-
fold cross 
validation)
no
Audio analysis-based detection methods for avian 
influenza as early as possible. Accuracy rate between 
84% and 90%. (Endpoint detection used) 80% is 
detected in 22 h after inoculation.
(Continued)


---

﻿Developments in acoustic techniques to assess livestock health
78
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Carpentier et al. 
(2019)
Broilers
Sneezing 
Experimental 
setups (China)
No
no
Developing an algorithm to monitor chicken sneezing 
sounds (sneezing is a key clinical sign for respiratory 
diseases) (where lots of birds are active and multiple 
noise sources). In an experimental group, dataset 
contained only 0.24% sneezes and they were classified 
with sensitivity 66.7% and 88.4% precision.
Mahdavian et al. 
(2020)
Ross and 
Cobb
Sick <> non 
sick calls
Standard 
(commercial 
poultry farming 
protocol)
No
no
A report on the successful application of some of the 
features involved in extracting healthy and non-healthy 
birds’ calls from their sound signals. Vocal phrases 
were extracted using the presented algorithm. Error 
increased when age and onset of illness increased. 
Detection accuracy was calculated at 95% for healthy 
young birds and 72% for nonhealthy birds. (focus 
points were genotype, gender and health condition) 
(increasing age -> decrease voice activity and call 
energy).
Stress vocalizations
Marx et al. 
(2001)
White 
Leghorn 
chicks
Distress calls, 
short peeps, 
warblers, 
pleasure 
notes
Laboratory 
conditions
No
No
91.20% of the recorded vocalizations = Distress calls 
(44%), short peeps (22%), warblers (19%), pleasure 
notes (6%) and 9% undefined. Single isolated animals 
showed the highest total vocalization. Vocalization 
is strongly dependent on social contacts. Different 
degrees of social deficits find their expression 
in discrete changes in pattern and elements of 
vocalization.
Reference
Animal 
species
Sound 
application
Scale
Validated
Commercially 
available
Summary
Table 2 (Continued)


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in acoustic techniques to assess livestock health﻿
79
Lee et al. (2015) Laying hens
Vocalization
Commercial farm 
(South Korea)
Yes 
(classification 
model was 
validated)
No
The detection and classification module detects the 
stress from changes in the sound and classifies it into 
subsidiary sound types, such as physical stress from 
changes in temperature and mental stress from fear. 
The accuracy in detecting stress approached 96.2%, 
and the classification model was validated, confirming 
that the average classification accuracy was 96.7% and 
that its recall and precision measures were satisfactory. 
Abnormal vocalizations
Du et al. (2018)
Laying hens
Abnormal 
vocalizations
Laboratory tests 
and small group 
tests (China)
No (but 
they did do 
small group 
tests to 
evaluate the 
algorithm)
No
The system (sound source localization) had an accuracy 
of 74.7% in laboratory tests and 73.6% in small poultry 
group tests for different area sound recognition. Flocks 
produced an average of 40 sounds per bird during 
feeding time in small group tests. Each normal chicken 
produced more than 53 sounds during the daytime 
(noon to 6:00 pm) (also more random vocalizations 
during the day than during night) and less than one 
sound at night (11:00 pm–3:00 am). Particularly, the 
flock made significantly more sounds while undergoing 
stress or suffering from starvation.
Liu et al. (2020)
Broilers
Abnormal 
sounds 
(cough and 
snore) and 
interfering 
sounds
Commercial farm 
(China)
? (HMM were 
trained and 
compared)
No
The developed recognition algorithm provided 
average accuracy so it can be used for respiratory 
assessment. Results are affected by noise interference 
(fan noise), quality of sound sample and algorithm. 
Also, age, weight and type of bird also have an effect.
(Continued)


---

﻿Developments in acoustic techniques to assess livestock health
80
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Growth
Fontana et al. 
(2017)
Broilers
Vocalizations 
~ weight
Intensive broiler 
farm
This is the validation study 
(‘the aim of this study was 
to identify and validate 
a model that describes 
the growth rate of broiler 
chickens based on the 
peak frequency of their 
vocalizations and to 
explore the possibility to 
develop a tool capable of 
automatically detecting 
the growth of the chickens 
based on the frequency of 
their vocalizations during the 
production cycle.’)
Aim of this study: identify and validate a model that 
describes the growth rate based on the peak frequency 
of their vocalizations and to explore the possibility to 
develop a tool automatically detecting growth of the 
chickens based on the frequency of vocalizations. No 
significant difference is shown between expected and 
observed weights along the entire production cycles 
-> weight can be predicted with a function of peak 
frequency (the more the animals grow, the lower the 
PFs and the higher the noise of fans and feeding lines).
Fontana et al. 
(2015)
Broilers
Vocalizations 
~ weight
Indoor reared 
broiler farm (UK)
No
No (This is 
the basis 
for a further 
development 
of an 
automated 
growth 
monitoring 
tool)
Analysing sound recordings (peak frequency) -> 
significant correlation between frequencies of 
vocalizations and weight of broilers; the more they 
grow the lower the frequency of the sound emitted. 
The R2 indicates that the model accounts for 98% of 
the variation in peak frequency. This method may be 
used as an early warning system.
Reference
Animal 
species
Sound 
application
Scale
Validated
Commercially 
available
Summary
Table 2 (Continued)


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in acoustic techniques to assess livestock health﻿
81
Feed consumption
Aydin et al. 
(2014)
Broilers
Individual 
pecking 
sounds 
Three laboratory 
experiments 
Yes (feed 
intake of 
broilers was 
calculated 
and used for 
the validation 
of the 
proposed 
algorithm)
No
An algorithm was developed to detect individual 
pecking sounds of broiler chickens. Relation between 
pecking sounds and the amount of feed intake and 
uptake were investigated. Ninety-three per cent of the 
pecking sounds were correctly identiﬁed by algorithm, 
whereas 7% of the identiﬁcation results were false 
positives. In addition to the high relation, 90% of feed 
intake was correctly monitored using sound analysis. 
This has the potential to be used as a tool to monitor 
the feed intake of chickens. The correlation among 
feed uptake, feed intake and number of peckings was 
calculated and a linear correlation was found among 
these three variables. Applying the method under ﬁeld 
conditions will probably reveal problems about the 
accuracy of the algorithm and different types of feed 
can affect the sounds generated by birds.
Aydin and 
Berckmans 
(2016)
Broilers
Pecking 
sounds (feed 
uptake)
Laboratory 
testing
No
No
Short-term feeding behaviours (meal size, meal 
duration, meals per day and feeding rate) of broilers 
at group level. Microphone at feeder + camera at top 
of feeding pen + weighing system -> relationship 
between feeding behaviours by algorithm and 
by weighing scale and camera -> strong positive 
correlation. Accuracy between 89–95%. Only for 
39-day-old Ross-308 broilers, not tested for other 
factors.


---

﻿Developments in acoustic techniques to assess livestock health
82
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Table 3 Relevant publications on cattle sounds
Citation
Animal 
species
Sound 
application
Scale
Validated
Commercially 
available
Summary
Health monitoring
Vandermeulen 
et al. (2016)
Calf
Cough
Research centre 
(AGRIC, Grange) 
(62 calves)
No
No
Develop an automated calf cough monitor as an early 
warning for BRD. A sound analysis algorithm was 
developed: 50.3% sensitivity, 99.2% specificity and 
87.5% precision.
Carpentier et al. 
(2018)
Calf
Cough
Experimental 
farm (Ireland) (35 
calves)
No
No
Algorithm development for detection of coughing 
sounds in calf house. Algorithm precision of more than 
80% for five out of seven cases and 53.8–66.6% for two 
of the seven cases (false positives). Sensitivity = 41.4% 
and general precision of 94.2%?? The robustness of 
algorithms seems to be confirmed.
Volkmann et al. 
(2019)
Holsteins
Footfall sound 
(lame <> non 
lame)
Free-stall barn
No
No
Develop a system for automated diagnosis of claw 
lesions by analysing footfall sounds. (Standard 
deviation of volume = force of the cow’s footsteps/gait 
pattern).
Grazing/feed consumption
Clapham et al. 
(2011)
Fteers or 
heifers
Grazing
University farm 
(USA)
Yes 
(calibration 
and 
validation of 
automated 
bite 
detection)
Unknown
Acoustic recording and analysis system to 
automatically detect, classify and quantify injective 
events in free-grazing cattle (to estimate forage intake). 
(By using microphone).


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in acoustic techniques to assess livestock health﻿
83
Deniz et al. 
(2017)
Lactating 
cows
Ruminating 
and grazing
Laboratory 
environment + 
field experiment 
(Argentina)
Unknown
Unknown 
(protected 
under the 
international 
patent 
application)
An electronic system for real-time monitoring 
of feeding patterns in dairy cows. (Based on an 
embedded circuit with the algorithm) sound analysis + 
GPS tracker + long operation time. Classification: 78% 
(not tested for robustness yet).
Vanrell et al. 
(2018)
Grazing 
cattle
Foraging 
behaviour
Dairy facility 
in the Kellogg 
Biological 
Station 
(Michigan State 
University)
No
No
Algorithm proposed for long-term analysis of foraging 
behaviour (grazing and rumination bouts and 
resting bouts) 0.962, 0.891, 0.935 for segmentation, 
rumination classification, grazing classification and a 
narrow error distribution -> can be used in practical 
applications but needs lots more testing.
Behaviour-related vocalizations
Meen et al. 
(2015)
Holstein
linking 
vocalization 
and behaviour
high production 
dairy farm (the 
Netherlands)
No
No
Determine if there is a correlation between cattle 
vocalizations and cattle behaviour. (Done by using 
camera and sound.) Significant difference in mean max 
frequencies (Hz) of different behaviours.


---

﻿Developments in acoustic techniques to assess livestock health
84
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
8.1 Overview
Reviewed papers that mentioned sound monitoring for pigs, poultry and 
cattle:
Species
# Papers
# Commercial scale
# Validated
# Commercially available
Pigs
32
16
5
4
Poultry
13
6
5
1
Cattle
7
4
0
0
9 Conclusion
This chapter was an effort to show the status of developments in acoustic 
techniques to assess livestock welfare and health. We can conclude that 
automated and continuous sound analysis is a very interesting technique 
to be used for livestock monitoring. Some of the advantages are as follows: 
relatively low cost and reliability of the sound monitoring devices in the harsh 
environment of livestock houses, no light is required, a limited amount of 
sensors can monitor a high number of animals and several functionalities can 
be selected from the sound produced by animals as shown in the chapter. At 
the same time, we have noted that most developments, testing and validations 
are so far only done in laboratory or research environments. The big challenge 
is to bring the technology in an accurate, reliable and affordable way to the 
farm, and not many companies are successful in realizing this product and 
service. This will take the required time, but the shown examples in this chapter 
are only the tip of the iceberg of the huge potential that animals sound analysis 
has in near future.
10 Where to look for further information
10.1 Review articles
	•
Review: Precision livestock farming: building ‘digital representations’ to 
bring the animals closer to the farmer. Anima l(2019),13:12, pp 3009–3017 
© The Animal Consortium 2019 https://doi​.org​/10​.1017​/S17​5173​1119​
0019​9X3009.
	•
Editorial: Precision livestock farming: a ‘per animal’ approach using 
advanced monitoring technologies. https://doi​.org​/10​.1017​/S1751731116 
001142.
	•
Digital Livestock Farming. https://doi​.org​/10​.1016​/j​.sbsr​.2021​.100408.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in acoustic techniques to assess livestock health﻿
85
10.2 Websites
	•
M3-BIORES KULeuven: https://www​.biw​.kuleuven​.be​/biosyst​/a2h​/m3​-biores.
	•
SoundTalks NV: https://www​.soundtalks​.com/.
	•
EAAP: European Federation of Animal Science: https://www​.eaap​.org/.
	•
VetmedUni PLF Hub: https://www​.vetmeduni​.ac​.at​/plf​-hub.
	•
Wageningen Livestock Research: https://www​.wur​.nl​/en​/Research​-Results​
/Research​-Institutes​/livestock​-research​.htm.
	•
ILVO: https://ilvo​.vlaanderen​.be​/en​/dossiers​/precision​-livestock​-farming.
10.3 Journals
	•
Animal: The international journal of animal Bioscience. https://www​
.journals​.elsevier​.com​/animal.
	•
COMPAG: Computers and electronics in agriculture. https://www​.journals​
.elsevier​.com​/computers​-and​-electronics​-in​-agriculture.
	•
Frontiers in Animal Science: https://www​.frontiersin​.org​/journals​/animal​
-science​/sections​/precision​-livestock​-farming.
10.4 Conferences
	•
ECPLF: European Conference on Precision Livestock Farming.
	•
PDC: International Conference on Precision Dairy Farming.
10.5 International research projects
	•
Bright Farm by Precision Livestock Farming: https://cordis​.europa​.eu​/
project​/id​/311825​/reporting.
	•
SmartAgriHubs: https://www​.smartagrihubs​.eu/.
	•
ICT-Agri-Food network (ERA-NET Cofund): https://ictagrifood​.eu/.
	•
Healthy Livestock: https://healthylivestock​.net/.
	•
Livestock sense: https://livestocksense​.eu​/livestocksense​-the​-applicability​
-of​-digital​-technologies​-in​-livestock​-farming/.
11 References
Aerts, J.-M., Jans, P., Halloy, D., Gustin, P. and Berckmans, D. (2005). Labeling of cough 
data from pigs for on-line disease monitoring by sound analysis. Transactions of the 
ASAE 48(1), 351–354. https://doi​.org​/10​.13031​/2013​.17948.
Austic, R. E. and Nesheim, M. C. (1990). Poultry Production (13th edn.). Philadelphia: Lea 
& Febiger.


---

﻿Developments in acoustic techniques to assess livestock health
86
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Aydin, A., Bahr, C., Viazzi, S., Exadaktylos, V., Buyse, J. and Berckmans, D. (2014). A novel 
method to automatically measure the feed intake of broiler chickens by sound 
technology. Computers and Electronics in Agriculture 101, 17–23. https://doi​.org​/10​
.1016​/j​.compag​.2013​.11​.012.
Aydin, A. and Berckmans, D. (2016). Using sound technology to automatically detect the 
short-term feeding behaviours of broiler chickens. Computers and Electronics in 
Agriculture 121, 25–31. https://doi​.org​/10​.1016​/j​.compag​.2015​.11​.010.
Banakar, A., Sadeghi, M. and Shushtari, A. (2016). An intelligent device for diagnosing 
avian diseases: Newcastle, infectious bronchitis, avian influenza. Computers and 
Electronics in Agriculture 127, 744–753. https://doi​.org​/10​.1016​/j​.compag​.2016​.08​
.006.
Barfield, C. H., Tang-Martinez, Z., and Trainer, J. M. (1994). Domestic calves (Bos taurus) 
recognize their own mothers by auditory cues. Ethology 97(4), 257–264.
Berckmans, D. (2014). Precision livestock farming technologies for welfare management 
in intensive livestock systems. Revue Scientifique et Technique 33(1), 189–196.
Berckmans, D., Hemeryck, M., Berckmans, D., Vranken, E. and van Waterschoot, T. (2015). 
Animal sound… talks! Real-time sound analysis for health monitoring in livestock – 
SoundTalks. In: Proceedings of the Animal Environment and Welfare (pp. 215–222). 
Available 
at: 
https://www​.soundtalks​.com​/paper​/animal​-sound​-talks​-real​-time​
-sound​-analysis​-for​-health​-monitoring​-in​-livestock​?fbclid​=IwA​R0BF​m3RV​VP9b​
rQaq​79G8​iCPe​mZT7​DOmb​BrcD​8kPNsa3​-o2T​_tarn5dO550.
Blackshaw, J. K., Jones, D. N. and Thomas, F. J. (1996). Vocal individuality during suckling 
in the intensively housed domestic pig. Applied Animal Behaviour Science 50(1), 
33–41. https://doi​.org​/10​.1016​/0168​-1591(96)01074-X.
Borell, E., Bünger, B., Schmidt, T. and Horn, T. (2009). Vocal-type classification as a tool to 
identify stress in piglets under on-farm conditions. Animal Welfare 18(4). Available 
at: https://www​.researchgate​.net​/publication​/263484246​_Vocal​-type​_classification​
_as​_a​_tool​_to​_identify​_stress​_in​_piglets​_under​_on​-farm​_conditions.
Brackenbury, J. H. (1978). Respiratory mechanics of sound production in chickens and 
Geese. Journal of Experimental Biology 72(1), 229–250.
Bugden, S. C. and Evans, R. M. (1999). The development of vocal thermoregulatory 
response to temperature in embryos of the domestic chicken. Wilson Bulletin 
111(2), 188–194.
Carpentier, L., Berckmans, D., Youssef, A., Berckmans, D., van Waterschoot, T., Johnston, 
D., Ferguson, N., Earley, B., Fontana, I., Tullo, E., Guarino, M., Vranken, E. and Norton, 
T. (2018). Automatic cough detection for bovine respiratory disease in a calf house. 
Biosystems Engineering 173, 45–56. https://doi​.org​/10​.1016​/j​.biosystemseng​.2018​
.06​.018.
Carpentier, L., Vranken, E., Berckmans, D., Paeshuyse, J. and Norton, T. (2019). 
Development of sound-based poultry health monitoring tool for automated sneeze 
detection. Computers and Electronics in Agriculture 162, 573–581. https://doi​.org​
/10​.1016​/j​.compag​.2019​.05​.013.
Chedad, A., Moshou, D., Aerts, J. M., Van Hirtum, A., Ramon, H. and Berckmans, D. 
(2001). Recognition system for pig cough based on probabilistic neural networks. 
Agricultural Engineering Research 79(4), 449–457.
Clapham, W. M., Fedders, J. M., Beeman, K. and Neel, J. P. S. (2011). Acoustic monitoring 
system to quantify ingestive behavior of free-grazing cattle. Computers and 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in acoustic techniques to assess livestock health﻿
87
Electronics in Agriculture 76(1), 96–104. https://doi​.org​/10​.1016​/j​.compag​.2011​.01​
.009.
Da Silva, M. K. O., Borges, G., Menegale, V. L. D. C. and Da Silva, I. J. O. (2012). Effect of 
environmental conditions on sound levels emitted by piglets. Engenharia Agrícola 
32(3), 435–445.
Damasceno, F. A., Oliveira, C. E. A., Ferraz, G. AeS., Nascimento, J. A. Cd, Saraz, J. A. O. 
and Brandão, L. F. (2019). Welfare and spatial distribution of noise levels in swine 
nursery. Revista Brasileira de Engenharia Agrícola e Ambiental 23(3), 196–202.
Deniz, N. N., Chelotti, J. O., Galli, J. R., Planisich, A. M., Larripa, M. J., Leonardo Rufiner, H. 
and Giovanini, L. L. (2017). Embedded system for real-time monitoring of foraging 
behavior of grazing cattle using acoustic signals. Computers and Electronics in 
Agriculture 138, 167–174. https://doi​.org​/10​.1016​/j​.compag​.2017​.04​.024.
Du, X., Lao, F. and Teng, G. (2018). A sound source localisation analytical method for 
monitoring the abnormal night vocalisations of poultry. Sensors 18(9), 14. https://
doi​.org​/10​.3390​/s18092906.
Düpjan, S., Schön, P.-C., Puppe, B., Tuchscherer, A. and Manteuffel, G. (2008). Differential 
vocal responses to physical and mental stressors in domestic pigs (Sus scrofa). 
Applied Animal Behaviour Science 114(1–2), 105–115.
Exadaktylos, V., Silva, M., Aerts, J.-M., Taylor, C. J. and Berckmans, D. (2008a). Real-time 
recognition of sick pig cough sounds. Computers and Electronics in Agriculture 
63(2), 207–214. https://doi​.org​/10​.1016​/j​.compag​.2008​.02​.010.
Exadaktylos, V., Silva, M., Ferrari, S., Guarino, M., Taylor, C. J., Aerts, J. M. and Berckmans, 
D. (2008b). Time-series analysis for online recognition and localization of sick pig 
(Sus scrofa) cough sounds. The Journal of the Acoustical Society of America 124(6), 
3803–3809. https://doi​.org​/10​.1121​/1​.2998780.
Feltenstein, M. W., Ford, N. G., Freeman, K. B. and Sufka, K. J. (2002). Dissociation of stress 
behaviors in the chick social-separation-stress procedure. Physiology and Behavior 
75(5), 675–679.
Ferrari, S., Costa, A. and Guarino, M. (2013a). Heat stress assessment by swine related 
vocalizations. Livestock Science 151, 29–34. https://doi​.org​/10​.1016​/j​.livsci​.2012​
.10​.013.
Ferrari, S., Silva, M., Exadaktylos, V., Berckmans, D. and Guarino, M. (2013b). The sound 
makes the difference: The utility of real time sound analysis for health monitoring in 
pigs. In: Aland, A. and Banhazi, T. (Eds) Livestock Housing: Modern Management to 
Ensure Optimal Health and Welfare of Farm Animals (pp. 407–417). https://doi​.org​
/10.3920/978-90-8686-771-4 (eISBN: 978-90-8686-771-4 | ISBN: 978-90-8686-217-7).
Ferrari, S., Silva, M., Guarino, M., Aerts, J. M. and Berckmans, D. (2008a). Cough sound 
analysis to identify respiratory infection in pigs. Computers and Electronics in 
Agriculture 64(2), 318–325. https://doi​.org​/10​.1016​/j​.compag​.2008​.07​.003.
Ferrari, S., Silva, M., Guarino, M. and Berckmans, D. (2008b). Analysis of cough sounds 
for diagnosis of respiratory infections in intensive pig farming. Transactions of the 
ASABE 51(3), 1051–1055. https://doi​.org​/10​.13031​/2013​.24524.
Ferrari, S., Silva, M., Sala, V., Berckmans, D. and Guarino, M. (2009). Bioacoustics: A tool for 
diagnosis of respiratory pathologies in pig farms. Journal of Agricultural Engineering 
40(1), 7. https://doi​.org​/10​.4081​/jae​.2009​.1​.7.
Flower, F. C. and Weary, D. M. (2001). Effects of early separation on the dairy cow and calf: 
2. Separation at 1 day and 2 weeks after birth. Applied Animal Behaviour Science 
70(4), 275–284.


---

﻿Developments in acoustic techniques to assess livestock health
88
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Fontana, I., Tullo, E., Butterworth, A. and Guarino, M. (2015). An innovative approach 
to predict the growth in intensive poultry farming. Computers and Electronics in 
Agriculture 119, 178–183. https://doi​.org​/10​.1016​/j​.compag​.2015​.10​.001.
Fontana, I., Tullo, E., Carpentier, L., Berckmans, D., Butterworth, A., Vranken, E., Norton, 
T., Berckmans, D. and Guarino, M. (2017). Sound analysis to model weight of broiler 
chickens. Poultry Science 96(11), 3938–3943. https://doi​.org​/10​.3382​/ps​/pex215.
Fraser, D. (1974). The vocalizations and other behaviour of growing pigs in an “open field” 
test. Applied Animal Ethology 1(1), 3–16.
Galli, J. R., Cangiano,C. A., Pece, M. A., Larripa, M. J., Milone, D. H., Utsumi, S. A. and Laca, 
E. A., Utsumi, S. A. and Laca, E. A. (2018). Monitoring and assessment of ingestive 
chewing sounds for prediction of herbage intake rate in grazing cattle. Animal 12(5), 
973–982. https://doi​.org​/10​.1017​/S1751731117002415.
Ghesquire, K., Van Hirtum, A., Buyse, J. and Berckmans, D. (2002). Non-invasive 
quantification of stress in the laying hen: A vocalization analysis approach. 
Mededelingen 
Faculteit 
Landbouwkundige 
en 
Toegepaste 
Biologische 
Wetenschappen Universiteit Gent 67(4), 55–58.
Grandin, T. (1998). The feasibility of using vocalization scoring as an indicator of 
poor welfare during cattle slaughter. Applied Animal Behaviour Science 56(2–4), 
121–128.
Grandin, T. (2001). Cattle vocalizations are associated with handling and equipment 
problems at beef slaughter plants. Applied Animal Behaviour Science 71(3), 
191–201.
Green, A. C., Johnston, I. N. and Clark, C. E. F. (2017). Invited review: The evolution of 
cattle bioacoustics and application for advanced dairy systems. Animal 12(6), 1250–
1259. https://doi​.org​/10​.1017​/S1751731117002646.
Gutierrez, W. M., Kim, S., Kim, D. H., Yeon, S. C. and Chang, H. H. (2010). Classification of 
porcine wasting diseases using sound analysis. Asian-Australasian Journal of Animal 
Sciences 23(8), 1096–1104. https://doi​.org​/10​.5713​/ajas​.2010​.90483.
Hall, S. J. G., Vince, M. A., Shillito Walser, E. and Garson, P. J. (1988). Vocalisations of the 
chillingham cattle. Behaviour 104(1–2), 78–104.
Hillmann, E., Mayer, C., Schön, P. C., Puppe, B. and Schrader,L. (2004). Vocalisation of 
domestic pigs (Sus scrofa domestica) as an indicator for their adaptation toward 
ambient temperatures. Applied Animal Behaviour Science 89(3–4), 195–206.
Huang, J., Wang, W. and Zhang, T. (2019). Method for detecting avian influenza disease of 
chickens based on sound analysis. Biosystems Engineering 180, 16–24.
Ignjatović, J. and Sapats, S. (2000). Avian infectious bronchitis virus. Revue Scientifique et 
Technique 19(2), 493–508. http://doi​.org​/10​.20506​/rst​.19​.2​.1228.
Ikeda, Y. and Ishii, Y. (2001). Characteristics of cow’s voices in time and frequency domains 
for recognition. Agriculture Biosystem Engineering 2, 15–23.
Illmann, G., Hammerschmidt, K., Špinka, M. and Tallet, C. (2013). Calling by domestic 
piglets during simulated crushing and isolation: A signal of need? PLoS ONE 8(12), 
e83529. https://doi​.org​/10​.1371​/journal​.pone​.0083529.
Jahns, G., Kowalczyk, W. and Walter, K. (1997a). An application of sound processing 
techniques for determining condition of cows. In: Domañski, M. and Stasiñski, R. 
(Eds) Proceedings of the Fourth International Workshop on Systems, Signals and 
Image Processing (pp. 105–108), Poznan, Poland.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in acoustic techniques to assess livestock health﻿
89
Jahns, G., Kowalczyk, W. and Walter, K. (1997b). Sound analysis to recognize different 
animals. IFAC Proceedings Volumes. In: Munack, A. and Tantau, H. J. (Eds) 
Proceedings of the 3rd IFAC Workshop on Mathematical and Control Applications in 
Agriculture and Horticulture: Mathematical and Control Applications in Agriculture 
and Horticulture 30(26), 169–173.
Kiley, M. (1972). The vocalizations of ungulates, their causation and function. Zeitschriftfür 
Tierpsychologie 31(2), 171–222.
Lee, J., Noh, B., Jang, S., Park, D., Chung, Y. and Chang, H. H. (2015). Stress detection and 
classification of laying hens by sound analysis. Asian-Australasian Journal of Animal 
Sciences 28(4), 592–598. https://doi​.org​/10​.5713​/ajas​.14​.0654.
Liu, L., Li, B., Zhao, R., Yao, W., Shen, M. and Yang, J. (2020). A novel method for broiler 
abnormal sound detection using WMFCC and HMM. Journal of Sensors 2020, 1–7. 
https://doi​.org​/10​.1155​/2020​/2985478.
Mahdavian, A., Minaei, S., Yang, C., Almasganj, F., Rahimi, S. and Marchetto, P. M. (2020). 
Ability evaluation of a voice activity detection algorithm in bioacoustics: A case study 
on poultry calls. Computers and Electronics in Agriculture 168,, 105100. https://doi​
.org​/10​.1016​/j​.compag​.2019​.105100.
Maigrot, A. L., Hillmann, E. and Briefer, E. F. (2018). Encoding of emotional valence in 
wild boar (Sus scrofa) calls. Animals: An Open Access Journal from MDPI 8(6), 1–15. 
https://doi​.org​/10​.3390​/ani8060085.
Mair, J., Marx, G., Petersen, J. and Mennicken, L. (2001). Development of multi parametric 
sound analysis parameters as welfare indicator in chicken flocks. Proceedings of the 
International Seminar on Modal Analysis 3, 1523–1528.
Manteuffel, G.,Puppe, B. and Schon, P. C. (2004). Vocalization of farm animals as a measure 
of welfare. Applied Animal Behaviour Science 88(1–2), 163–182.
Marchant, J. N., Whittaker, X. and Broom, D. M. (2001). Vocalisations of the adult female 
domestic pig during a standard human approach test and their relationships with 
behavioural and heart rate measures. Applied Animal Behaviour Science 72(1), 23–
39. https://doi​.org​/10​.1016​/S0168​-1591(00)00190-8.
Marchant-Forde, J. N., Marchant-Forde, R. M. and Weary, D. M. (2002). Responses of dairy 
cows and calves to each other’s vocalisations after early separation. Applied Animal 
Behaviour Science 78(1), 19–28.
Marler, P. and Evans, C. (1996). Bird calls: Just emotional displays or something more? 
Ibis 138(1), 26–33.
Marx, G., Horn, T., Thielebein, J., Knubel, B. and Von Borell, E. (2003). Analysis of pain-
related vocalization in young pigs. Journal of Sound and Vibration 266(3), 687–698. 
https://doi​.org​/10​.1016​/S0022​-460X(03)00594-7.
Marx, G., Leppelt, J. and Ellendorff, F. (2001). Vocalisation in chicks (Gallus gallus dom.) 
during stepwise social isolation. Applied Animal Behaviour Science 75(1), 61–74. 
https://doi​.org​/10​.1016​/S0168​-1591(01)00180-0.
McMullin, P. (2004). A Pocket Guide to Poultry Health and Disease. Sheffield.
Meen, G. H., Schellekens, M. A., Slegers, M. H. M., Leenders, N. L. G., van Erp-van der 
Kooij, E. and Noldus, L. P. J. J. (2015). Sound analysis in dairy cattle vocalisation as a 
potential welfare monitor. Computers and Electronics in Agriculture 118, 111–115. 
https://doi​.org​/10​.1016​/j​.compag​.2015​.08​.028.


---

﻿Developments in acoustic techniques to assess livestock health
90
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Moshou, D., Chedad, A., Van Hirtum, A., De Baerdemaeker, J., Berckmans, D. and Ramon, 
H. (2001). Neural recognition system for swine cough. Mathematics and Computers 
in Simulation 56(4–5), 475–487. https://doi​.org​/10​.1016​/S0378​-4754(01)00316-0.
Moura, D. J., Nääs, IdA., Alves, E. CdS., Carvalho, T. M. Rd, Vale, M. Md. and Lima, K. A. Od. 
(2008a). Noise analysis to evaluate chick thermal comfort. Scientia Agricola 65(4), 
438–443.
Moura, D. J., Silva, W. T., Naas, I. A., Tolón, Y. A., Lima, K. A. O. and Vale, M. M. (2008b). Real 
time computer stress monitoring of piglets using vocalization analysis. Computers and 
Electronics in Agriculture 64(1), 11–18. https://doi​.org​/10​.1016​/j​.compag​.2008​.05​.008.
Muller, R. and Schrader, L. (2005). Behavioural consistency during social separation and 
personality in dairy cows. Behaviour 142(9–10), 1289–1306. https://doi​.org​/10​.1163​
/156853905774539346.
Padilla de la Torre, M., Briefer, E. F., Ochocki, B. M., McElligott, A. G. and Reader, T. (2016). 
Mother-offspring recognition via contact calls in cattle (Bos taurus). Animal Behaviour 
114, 147–154. https://doi​.org​/10​.1016​/j​.anbehav​.2016​.02​.004.
Pereira, E. M., Naas, I. A. and Jacob, F. C. (2011). Using vocalization pattern to assess 
broiler’s well-being. In: Lokhorst, K. and Berckmans, D. (Eds) Precision Livestock 
Farming, July 2011, Prague, Czech Republic (Vol. 11, pp. 11–14).
Polson, D. D., Playter, S., Berckmans, D., Cui, Z. Y., Quinn, B., Genzow, M. and Duran, O. 
(2018). Characterization of temporal and spatial patterns of clinical respiratory 
episodes in growing pigs using continuous sound monitoring and an algorithm-
based respiratory distress index – SoundTalks. In: The 15th International Symposium of 
Veterinary Epidemiology and Economics. Available at: https://www​.soundtalks​.com​
/paper​/characterization​-of​-temporal​-and​-spatial​-patterns​-of​-clinical​-respiratory​
-episodes​-in​-growing​-pigs​-using​-continuous​-sound​-monitoring​-and​-an​-algorithm​
-based​-respiratory​-distress​-index/​?fbclid​=IwA​R0IN​0Y1I​EUn7​eNfh​x5my​kzI6SKvf.
Puppe, B., Schön, P. C., Tuchscherer, A. and Manteuffel, G. (2003). The influence of 
domestic piglets’ (Sus scrofa) age and test experience on the preference for the 
replayed maternal nursing vocalisation in a modified open-field test. Acta Ethologica 
5(2), 123–129.
Rushen, J., Boissy, A., Terlouw, E. M. C. and De Passillé, A. M. B. (1999). Opioid peptides 
and behavioural and physiological responses of dairy cows to social isolation in 
unfamiliar surroundings. Journal of Animal Science 77(11), 2918–2924.
Sadeghi, M., Banakar, A., Khazaee, M. and Soleimani, M. (2015). An intelligent procedure 
for the detection and classification of chickens infected by Clostridium perfringens 
based on their vocalization. Revista Brasileira de Ciência Avícola 17(4), 537–544.
Schön, P. C., Puppe, B. and Manteuffel, G. (2001). Linear prediction coding analysis and 
self-organizing feature map as tools to classify stress calls of domestic pigs (Sus 
scrofa). The Journal of the Acoustical Society of America 110(3 Pt 1), 1425–1431. 
https://doi​.org​/10​.1121​/1​.1388003.
Schön, P. C., Puppe, B. and Manteuffel, G. (2004). Automated recording of stress 
vocalisations as a tool to document impaired welfare in pigs. Animal Welfare 13, 
105–110.
Schön, P. C., Puppe, B., Tuchscherer, A. and Manteuffel, G. (2006). Changes of the 
vocalization during the castration of the domestic pig are indicators of pain. 
Zuchtungskunde 78, 44–54. Available at: https://www​.researchgate​.net​/publication​


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Developments in acoustic techniques to assess livestock health﻿
91
/285936176​_Changes​_of​_the​_vocalization​_during​_the​_castration​_of​_the​_
domestic​_pig​_are​_indicators​_of​_pain.
Schrader, L. and Hammerschmidt, K. (1997). Computer-aided analysis of acoustic 
parameters in animal vocalisation: A multi-parametric approach. Bioacoustics 7(4), 
247–265.
Schrader, L. and Todt, D. (1998). Vocal quality is correlated with levels of stress hormones 
in domestic pigs lars. Ethology 105, 859–876.
Silva, M., Exadaktylos, V., Ferrari, S., Guarino, M., Aerts, J. M. and Berckmans, D. (2009). 
The influence of respiratory disease on the energy envelope dynamics of pig cough 
sounds. Computers and Electronics in Agriculture 69(1), 80–85. https://doi​.org​/10​
.1016​/j​.compag​.2009​.07​.002.
Silva, M., Ferrari, S., Costa, A., Aerts, J.-M., Guarino, M. and Berckmans, D. (2008). Cough 
localization for the detection of respiratory diseases in pig houses. Computers and 
Electronics in Agriculture 64(2), 286–292. https://doi​.org​/10​.1016​/j​.compag​.2008​
.05​.024.
Spickler, A. R. (2015). Avian Influenza: Technical factsheet. Available at: https://www​.cfsph​
.iastate​.edu​/Factsheets​/pdfs​/highly​_pathogenic​_avian​_influenza​.pdf.
Stadelman, W. J. (1958). The effect of sounds of varying intensity on hatchability of 
chicken egg. Poultry Science 37(1), 166–169.
Thomas, T. J., Weary, D. M. and Appleby, M. C. (2001). Newborn and 5-week-old calves 
vocalize in response to milk deprivation. Applied Animal Behaviour Science 74(3), 
165–173.
Van Hirtum, A. and Berckmans, D. (2002). Assessing the sound of cough towards vocality. 
Medical Engineering and Physics 24(7–8), 535–540.
Van Hirtum, A. and Berckmans, D. (2003). Fuzzy approach for improved recognition of 
citric acid induced piglet coughing from continuous registration. Journal of Sound 
and Vibration 266(3), 677–686. https://doi​.org​/10​.1016​/S0022​-460X(03)00593-5.
Vandermeulen, J., Bahr, C., Johnston, D., Earley, B., Tullo, E., Fontana, I., Guarino, M., 
Exadaktylos, V. and Berckmans, D. (2016). Early recognition of bovine respiratory 
disease in calves using automated continuous monitoring of cough sounds. 
Computers and Electronics in Agriculture 129, 15–26. https://doi​.org​/10​.1016​/j​
.compag​.2016​.07​.014.
Vandermeulen, J., Bahr, C., Tullo, E., Fontana, I., Ott, S., Kashiha, M., Guarino, M., Moons, 
C. P., Tuyttens, F. A., Niewold, T. A. and Berckmans, D. (2015). Discerning pig screams 
in production environments. PLoS ONE 10(4), e0123111. https://doi​.org​/10​.1371​/
journal​.pone​.0123111.
Vanrell, S. R., Chelotti, J. O., Galli, J. R., Utsumi, S. A., Giovanini, L. L., Rufiner, H. L. and 
Milone, D. H. (2018). A regularity-based algorithm for identifying grazing and 
rumination bouts from acoustic signals in grazing cattle. Computers and Electronics 
in Agriculture 151, 392–402. https://doi​.org​/10​.1016​/j​.compag​.2018​.06​.021.
Volkmann, N., Kulig, B. and Kemper, N. (2019). Using the footfall sound of dairy cows 
for detecting claw lesions. Animals: An Open Access Journal From MDPI 9(3), 11. 
https://doi​.org​/10​.3390​/ani9030078.
Von Borell, E., Bünger, B., Schmidt, T. and Horn, T. (2009). Vocal-type classification as 
a tool to identify stress in piglets under on-farm conditions. Animal Welfare 18, 
407–416.


---

﻿Developments in acoustic techniques to assess livestock health
92
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Von Borell, E. and Ladewig, J. (1992). Relationship between behaviour and adrenocortical 
response pattern in domestic pigs. Applied Animal Behaviour Science 34(3), 
195–206.
Wang, X., Zhao, X., He, Y. and Wang, K. (2019). Cough sound analysis to assess air quality 
in commercial weaner barns. Computers and Electronics in Agriculture 160, 8–13. 
https://doi​.org​/10​.1016​/j​.compag​.2019​.03​.001.
Watts, J. M. and Stookey, J. M. (2000). Vocal behaviour in cattle: The animal’s commentary 
on its biological processes and welfare. Applied Animal Behaviour Science 67(1–2), 
15–33.
Watts, J. M. and Stookey, J. M. (2001). The propensity of cattle to vocalise during handling 
and isolation is affected by phenotype. Applied Animal Behaviour Science 74(2), 
81–95.
Weary, D. M., Braithwaith, L. A. and Fraser, D. (1998). Vocal response to pain in piglets. 
Applied Animal Behaviour Science 56(2–4), 161–172.
Weary, D. M. and Chua, B. (2000). Effects of early separation on the dairy cow and calf. 1. 
Separation at 6 h, 1 day and 4 days after birth. Applied Animal Behaviour Science 
69(3), 177–188.
Wegner, B., Spiekermeier, I., Nienhoff, H., Große-Kleimann, J., Rohn, K., Meyer, H., Plate, 
H., Gerhardy, H., Kreienbrock, L., grosse Beilage, E., Kemper, N. and Fels, M. (2019). 
Status quo analysis of noise levels in pig fattening units in Germany. Livestock 
Science 230, 103847. https://doi​.org​/10​.1016​/j​.livsci​.2019​.103847.
White, R. G., DeShazer, J. A., Tressler, C. J., Borcher, G. M., Davey, S., Waninge, A., Parkhurst, 
A. M., Milanuk, M. J. and Clemens, E. T. (1995). Vocalization and physiological 
response of pigs during castration with or without a local anesthetic. Journal of 
Animal Science 73(2), 381–386.
Zhuang, J., Zhao, L., Gao, X. and Xu, F. (2019). An advanced recording and analysis system 
for the differentiation of guinea pig cough responses to citric acid and prostaglandin 
E2 in real time. PLoS ONE 14(5), e0217366. https://doi​.org​/10​.1371​/journal​.pone​
.0217366.


---

http://dx.doi.org/10.19103/AS.2021.0090.04
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Chapter 4
Machine vision techniques to monitor  
behaviour and health in precision  
livestock farming
C. Arcidiacono and S. M. C. Porto, University of Catania, Italy
	 1	
Introduction
	 2	
Devices for data acquisition in computer vision–based systems
	 3	
Animal species and tasks analysed in computer vision systems for 
precision livestock farming
	 4	
Key elements of computer vision–based systems: initialisation
	 5	
Key elements of computer vision–based systems: tracking – image 
segmentation
	 6	
Key elements of computer vision–based systems: tracking – video object 
segmentation
	 7	
Key elements of computer vision–based systems: feature extraction
	 8	
Key elements of computer vision–based systems: pose estimation and 
behaviour recognition
	 9	
Case studies of precision livestock farming applications based on 
traditional computer vision techniques
	10	
Advances in computer vision techniques: deep learning
	11	
Case studies of precision livestock farming applications based on deep 
learning techniques
	12	
Conclusion
	13	
References
1 Introduction
Automated visual analysis of livestock in the farm environment has developed 
rapidly to overcome the limitations of traditional human-based procedures 
[1–4]. Direct observation of the herd – even by skilled operators – suffers from a 
number of problems, including:


---

﻿Machine vision techniques to monitor behaviour and health
94
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
	•
those related to the presence of the observer, which may affect and thus 
modify animal behaviour; and
	•
challenges in the visual recognition of animal behaviour, which is time 
consuming and subject to variability of interpretation and human error.
To avoid these problems, automated monitoring of livestock animals has been 
used for various tasks such as:
	•
monitoring an animal’s health status;
	•
early detection of diseases;
	•
welfare assessment;
	•
observation of behaviour; and
	•
animal identification.
All of these tasks aim at reducing the need for human intervention and 
improving the efficiency of livestock management. Monitoring systems 
have evolved with developments in technology, such as the development 
of increasingly precise and miniaturised internet of things (IoT) sensors and 
devices. The emergence of artificial intelligence and big data techniques 
has made it possible to analyse large amounts of data from IoT devices and 
cameras.
The advantages of computer vision (CV)-based systems over other 
sensor-based systems relate to their non-invasive nature. They do not require 
devices to be fitted on animals, do not obstruct animal movement and are not 
vulnerable to damage by animals. They are also independent of any constraints 
that usually result from the way physical devices are mounted on an animal. The 
typical vision tasks include [5]:
	•
recognition of environments and objects;
	•
motion and pose assessment; and
	•
behaviour analysis.
A variety of techniques have been developed to achieve these objectives. This 
chapter reviews advances in CV-based technologies for precision livestock 
farming. It also reviews how automation in image analysis can promote smart 
management of livestock housing. The chapter discusses the main devices for 
data acquisition in CV-based systems and the range of tasks that CV techniques 
can perform. It reviews key steps such as initialisation, tracking, pose detection 
and recognition. The chapter includes illustrative case studies of precision 
livestock farming (PLF) applications based on existing CV techniques. The chapter 
concludes by reviewing the recent advances in CV techniques, including cases 
based on artificial neural network (ANN) techniques, and future challenges.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Machine vision techniques to monitor behaviour and health﻿
95
2 Devices for data acquisition in computer vision–based 
systems
A fundamental activity in all CV techniques is data acquisition. The choice of 
hardware depends on a number of conditions, including:
	•
the environment to be filmed;
	•
the animal species to be monitored;
	•
the task to be performed;
	•
the location of the cameras; and
	•
the micro-environmental variables (e.g. light conditions and dust levels).
In the case of pigs, for example, a view from above is preferred, while for 
dairy cattle, a side view is quite often used. However, in side-view images, the 
background in the image is not stable, which is considered a disadvantage. As 
a result, even an easy-to-calculate feature from a side view (e.g. the back arch 
of a cow) is better undertaken using an additional top-view image due to the 
stable background [6].
The hardware used in CV systems is based on 2D and 3D cameras. Two-
dimensional cameras are cheaper and can provide high-resolution images. 
However, 2D cameras are vulnerable to poor image quality in conditions of low 
light or excessive brightness. This is a significant problem in livestock buildings, 
which are subject to wide variations in light conditions. They are also vulnerable 
to occlusions caused, for example, by dirt, insects or deterioration of the 
camera’s protective glass. This is the case in livestock environments where dust 
from feed, corrosive gases from livestock manure emissions, mud, flies etc. are 
likely to damage the hardware components. Although much more expensive 
than 2D cameras, and thus less used in commercial barns, 3D cameras have 
significant advantages as they are less affected by changes in brightness and 
occlusions and can work in darker environments.
A key feature in measuring depth is separation of the animal’s shape 
from the background for image segmentation. The kind of camera capable of 
handling this is currently used in research studies for estimating the weight of 
large animals and for pose detection. Recent studies [7, 8] have investigated 
the use of Kinect sensors using input devices for motion detection, developed 
in 2010 by Microsoft, for gaming. The Kinect sensor is composed of RGB 
cameras, infrared projectors and detectors for map depth through either 
structured light or time-of-flight calculations, and a microphone array. Specific 
software and artificial intelligence perform real-time gesture, speech and body 
skeletal recognition. Kinect has found unexpected application in scientific and 
commercial applications (e.g. in robotics, medicine and health care), as the 
Kinect sensor is cheaper and has proved more robust than other depth-sensing 


---

﻿Machine vision techniques to monitor behaviour and health
96
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
technology applications. It has been shown that a 3D camera capturing top-
view images in a livestock setting has a high level of accuracy compared to a 
2D camera capturing side-view images [9]. Single-frame photographic images 
and video images are profoundly different types of data. While the former 
are static, video images are dynamic, particularly in analysing the action of a 
subject. Tasks such as pose estimation, object tracking or movement require 
the use of video equipment. Working with video equipment requires higher 
computational power and costs more compared to working with single-frame 
images.
3 Animal species and tasks analysed in computer vision 
systems for precision livestock farming
Most research applying CV techniques has been focused on three animal 
species: pigs, poultry and dairy cattle. Different animals show different 
behavioural characteristics, and above all, very different physical characteristics. 
This affects the choice of hardware and software solutions in CV systems. The 
positioning of cameras also depends on the target species, and different tasks 
are associated with different species of animals.  The tasks generally addressed 
by CV techniques are:
	
1	 Reproduction and mounting detection: Tasks related to reproduction 
include the identification of optimal time for artificial insemination, 
oestrus detection [10], and identifying difficulties in calving [11, 12] 
that might require human assistance. Mounting detection is important 
because such intimate, continuous and intense interactions between 
animals can generate serious health problems such as bruises, fractures, 
lameness or psychological distress. This makes it important to detect 
and intervene in such behaviour if it becomes dangerous and causes 
health issues and economic losses [13].
	
2	 Lameness and movement tracking: Lameness is usually a manifestation 
of pain in animals. A lame animal moving with an irregular gait could 
be affected by a serious disease, making early detection of lameness 
necessary for the detection of conditions that could seriously compromise 
the health of the animal. Computer vision techniques can be critical, as 
the human eye may not detect gait characteristics indicating lameness 
until a disease is at a more advanced stage and becomes more difficult 
to treat [7, 9, 12, 14–18].
	
3	 Daily management and health monitoring: These tasks include 
identification [19–22], water consumption monitoring [23], nutrition 
monitoring [22] and other activities related to animal welfare monitoring 
[24].


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Machine vision techniques to monitor behaviour and health﻿
97
	
4	 Detection of aggressive behaviour: The timely identification of 
aggressive behaviours is an important goal, considering both the 
economic aspects and the animal’s health. One of the most analysed 
aspects of aggressive behaviour concerns pigs. Pigs are hierarchical 
animals, and the practice of mixing animals, carried out in intensive 
farming, favours aggressive interactions within the groups – that last 
until hierarchical dominance is established in the groups. Tail biting, for 
instance, has been extensively studied since this behaviour can result in 
infection, welfare and reproduction problems [25, 26].
	
5	 Weight estimation: Estimating the weight of animals is a key aspect of 
monitoring their health status. This activity is challenging if managed 
manually, especially for large animals such as pigs. Computer vision 
techniques can speed up the whole process and allow regular measurement 
[8, 18, 27–29].
These tasks affect the way a CV-based system is constructed.
4 Key elements of computer vision–based systems: 
initialisation
The fundamental steps (Fig. 1) for the construction of a system based on 
artificial vision include [30]:
	•
initialisation;
	•
tracking;
	•
pose estimation; and
	•
recognition.
These steps are based on developing a CV system to capture human movement 
but can form the basis for a CV-based system for precision livestock farming 
Figure 1 Computer vision system, ‘A Survey of Computer Vision-Based Human Motion 
Capture’ [30].


---

﻿Machine vision techniques to monitor behaviour and health
98
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
tasks. These steps are discussed in this and the following sections, starting with 
initialisation.
The initialisation phase includes all the preliminary actions needed for the 
system to be able to capture livestock activity, including hardware and software 
modifications. In terms of hardware, initialisation includes the calibration of 
devices used to acquire data. Calibration involves parameters such as contrast, 
exposure, the position of the camera, distance to the subject and the type of 
lens [31] needed to optimise image quality. This type of activity is generally 
carried out offline. Software initialisation involves calibration of software 
parameters to correctly perform tasks such as tracking (segmentation), pose 
estimation and recognition. There are two fundamental aspects of software 
calibration:
	•
the initial pose of a subject; and
	•
the model representing the subject.
If necessary, stitching is carried out, that is, the images acquired by several 
cameras or mirror images from one camera are combined, essentially creating 
a composite set of images of the subject in three-dimensional form.
5 Key elements of computer vision–based systems: 
tracking – image segmentation
The tracking phase is fundamental for the development of a CV system. 
It involves defining the relationships between the subject and the frames 
(individual images). The tracking phase is usually divided into three phases:
	
1	 Segmentation;
	
2	 Feature extraction; and
	
3	 Object tracking.
Tracking the movements of animals cannot be performed if the input data (which 
can be an image or a video) are not first segmented. Segmentation makes it 
possible to divide the initial data into parts, making it possible to distinguish the 
various objects in the scene. After segmentation, object detection is required to 
locate and distinguish individual objects in the scene or the environment under 
investigation. After object localisation, feature extraction is carried out with 
the aim of identifying the fundamental characteristics of the objects which will 
be used in the next phases. Finally, it may be necessary to track the identified 
object between consecutive frames (this is essential if, for instance, the task 
requires tracing movement). Unlike the segmentation and extraction phases 
which are essential, tracking is only required for movement-related tasks.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Machine vision techniques to monitor behaviour and health﻿
99
Segmentation is a fundamental element in any pattern recognition and 
CV. It aims to separate the object or subject of interest from the background. 
In this case, we want to separate the animal from all surrounding objects or 
subjects (e.g. humans). Researchers have recently invested a lot of time and 
effort in the problem of image/video data segmentation. The development of 
increasingly efficient segmentation techniques has had a significant impact on 
new algorithms for the recognition of patterns and applications.
There are two types of segmentation:
	•
semantic segmentation; and
	•
instance segmentation.
Semantic segmentation is a technique that detects, for each pixel, the category 
of objects to which it belongs. Besides performing the same function as 
semantic segmentation, instance segmentation identifies, for each pixel, the 
instance of the object to which it belongs. Instance segmentation basically 
differentiates two objects belonging to the same category. Brief descriptions 
of the different segmentation approaches for images and videos are discussed 
in this and the following sections, as well as related segmentation techniques 
specific to videos and camera images.
Image segmentation is used to segment parts sharing similar visual 
and semantic features or attributes to isolate objects of interest from the 
background. Multiple image segmentation techniques have been proposed, 
dividing images into multiple parts based on certain image characteristics 
such as pixel intensity value, colour, texture etc. Image segmentation can be 
categorized into:
	•
local segmentation, which affects a specific portion or region of the image; 
and
	•
global segmentation, in which segmentation is applied to the entire image.
The type of image to be segmented and the task to be performed are basic 
elements in choosing the segmentation method to be used. The level of detail 
at which the segmentation is performed depends on the objectives of the 
system. In some situations, it may be sufficient to isolate objects belonging to 
the same category from the background. In other cases, it may be necessary 
to distinguish between objects belonging to the same class. The accuracy of 
the segmentation determines the success or failure of subsequent computer 
analysis.
In general, image segmentation approaches can be based on two 
properties: discontinuity and similarity. It is possible to distinguish two 
categories [32, 33] (Fig. 2):


---

﻿Machine vision techniques to monitor behaviour and health
100
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
	•
The first category is characterized by segmentation based on the 
‘discontinuities’ in images; that is, the ‘segments’ or regions are 
distinguished based on discontinuities. The image is generally segmented 
based on ‘abrupt changes’ in intensity. This category includes methods 
performing edge-based detection. These methods assume that the 
boundaries and edges of regions are closely related, as there is often a 
sharp adjustment in intensity at regional boundaries.
	•
The second category is characterized by segmentation based on the 
‘similarity’ between the regions. This category includes thresholding 
techniques, region-based techniques (e.g. region growing, region 
splitting and merging) and clustering techniques.
5.1 Edge-based segmentation
Discontinuity-based segmentation methods measure abrupt local changes 
in the intensity of the images represented in greyscale, for example, changes 
in terms of brightness, colour and structure. These methods are called edge- 
or boundary-based methods. Image segmentation methods for detecting 
discontinuities belong to the category of boundary-based methods. The types of 
image features of interest are isolated edges, lines and points. Edge pixels are the 
pixels where the intensity function of the image changes abruptly, while the edge 
segments are sets of connected edge pixels. Edge detectors are used to identify 
edge pixels. As an example, the grey level in the edge between two adjacent 
regions is not continuous, which means this discontinuity can be identified by 
using differential operators. The best-known first-order differential operators are 
the Prewitt operator, Roberts operator and Sobel operator, while second-order 
(non-linear) operators are the Laplacian, Kirsch, and Wallis operators.
5.2 Thresholding techniques
The threshold-based segmentation method is the simplest method of image 
segmentation and one of the most common segmentation methods. This 
Figure 2 Typical segmentation techniques (a) thresholding, (b) edge-based segmentation 
and (c) region-based segmentation [67].


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Machine vision techniques to monitor behaviour and health﻿
101
method relies on a clip layer (or threshold value) to transform a greyscale image 
into a binary image. The key to this method is to identify the most suitable 
threshold value (or values when multiple levels are selected). Thresholds can 
be local or global, depending on the specific context. The application of a 
global threshold involves a division of the image into two macro-regions:
	•
the region that includes the target; and
	•
the background.
In contrast, the use of local thresholds divides the image into multiple target 
regions and backgrounds. An example of threshold identification is the Otsu 
method, which selects an optimal threshold at a global level by maximising the 
interclass variance. The underlying assumption of this method is that only two 
classes are known and can be discriminated according to the intensity values of 
their pixels. This method is based on image histograms. The intraclass variance 
is defined as the weighted sum of the variances of the two classes. The weight 
represents the probability that the two classes are separated by the threshold 
t and by the σ2 variance; hence, minimising intraclass variance maximises 
interclass variance. The other threshold identification methods are:
	•
entropy-based threshold segmentation;
	•
the minimum error method;
	•
the co-occurrence matrix method;
	•
the moment preserving method;
	•
the simple statistical method;
	•
the probability relaxation method; and
	•
the fuzzy set method.
Threshold-based segmentation methods are widely used since they are based 
on simple calculations, reducing computational cost and increasing speed. 
Threshold-based methods are particularly efficient when the target and the 
background have high contrast. However, in many real applications, there is 
seldom a substantial difference between target and background, making 
this approach less feasible. Examples of PLF applications using thresholding 
techniques have been reported by several authors [13, 20, 23].
5.3 Region-based techniques
While threshold-based techniques distinguish regions based on discontinuities 
or colour properties, region-based techniques determine regions directly. The 
most important region-based techniques are region growing, region merging 
and spitting:


---

﻿Machine vision techniques to monitor behaviour and health
102
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
	•
Region growing: This technique groups pixels or sub-regions into 
increasingly larger regions (hence the term ‘growing’). Sub-regions or pixels 
can be aggregated only if they meet established criteria. The whole process 
starts from a set of points defined as ‘seeds.’ The surrounding pixels are 
then added – if they have characteristics similar to the seed – to form large 
regions. If the seed is not available a priori for each pixel, a set of known 
properties is calculated and used to assign the pixels belonging to the 
neighbourhood of the seeds to the regions. The criteria used to verify the 
similarity are based on the particular task and image. Drawbacks include the 
decision about when to stop the growing process; or the lack of connectivity, 
in some cases, which could generate meaningless segmentations.
	•
Region splitting and merging: These techniques are also part of the region-
based macro category and represent an alternative to region-growing 
techniques. The basic principle involves the subdivision of an image into a 
set of arbitrary but disjoint regions and then merging or separating them 
into regions that satisfy specific segmentation conditions.
5.4 Clustering techniques
These segmentation methods segment images into partitions (or clusters), 
that is, pixels with similar characteristics are considered to belong to the same 
cluster. Clustering methods can be divided into two types:
	•
hierarchical methods; and
	•
partition-based methods.
While the former are based on the concept of tree hierarchies, the latter 
generally start with random partitions that are iteratively refined.
The main clustering-based image segmentation algorithms are k-means, 
fuzzy c-means clustering and expectation maximization (EM). An example of a 
PLF application using clustering techniques is described in Zhuang et al. [34].
6 Key elements of computer vision–based systems: 
tracking – video object segmentation
Segmentation and tracking of video objects/subjects are two fundamental 
activities in the field of CV and their issues are closely related. The task of 
object segmentation involves subdivision of the pixels in a video frame into 
two subsets:
	•
the foreground target; and
	•
the background region.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Machine vision techniques to monitor behaviour and health﻿
103
The object-segmentation mask, which is necessary for the recognition of the 
behaviour of the target objects, is then generated. Object tracking aims at 
determining the exact position of the target object in the video and generates 
a bounding box, which identifies the object in the scene by spatially delimiting 
the object in the scene. Generally, video object segmentation is represented by 
the acronym VOS, while the video object has the acronym VOT. A taxonomy of 
VOS and tracking has been proposed by Yao et al. [35]. They divided the VOS 
and tracking methods into five categories:
	•
unsupervised tracking;
	•
semi-supervised tracking;
	•
interactive tracking;
	•
weakly supervised tracking; and
	•
segmentation-based tracking.
In precision livestock farming, the most used methods are the unsupervised 
tracking techniques, particularly the background subtraction and point 
trajectory methods. Unsupervised VOS methods do not require user input. It is 
assumed that the objects to be segmented and traced appear frequently in the 
images or have different appearance times on the scene.
6.1 Background subtraction [35]
One of the most common approaches to segmenting objects is through 
background modelling/subtraction techniques. Background subtraction 
techniques are unsupervised VOS techniques and, as previously mentioned, 
do not need any input (annotation) from the user. The goal of background 
subtraction techniques is to extract the foreground objects for each video 
frame by estimating a scene model without target objects and a background 
model (Fig. 3). Background subtraction thus consists of two fundamental steps:
	•
construction of the background model (i.e. representation of the scene); and
	•
a search for deviations intended as moving objects for each frame with 
respect to the background.
These techniques are based on the key assumption that the background 
is static. However, this is not always applicable in real scenarios when, as in 
livestock housing, there are often changes in light intensity, lighted and shadow 
regions and brightness which the background may change. There are several 
approaches to background subtraction:
	•
Frame difference: To extract a moving object, this method uses pixel 
differences between consecutive frames. The advantage of the method 


---

﻿Machine vision techniques to monitor behaviour and health
104
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
is that it is adaptable to a dynamic environment, typical of videos where 
there are moving objects. The disadvantage is that episodes showing 
holes may occur inside moving objects.
	•
Reference image: This method only works well in some particular speed 
and frame rate conditions. Background estimation is done only in the first 
frame. The frames observed are then compared with the background. 
This comparison involves subtraction between pixels. For each pixel 
of the frames obtained, it takes the value of the pixel and subtracts the 
corresponding pixel (in the same position) of the background image. 
Subsequently, the value obtained from this subtraction is compared with 
a threshold (Th). Choosing the wrong threshold may not give reliable 
results; if the scene movement speed is high, a high threshold is needed.
	•
Gaussian Mixture Model (GMM): This is a method for dynamic 
backgrounds. It is widely used because it can manage periodic and 
gradual lighting changes. The main disadvantages of this method are that 
it is not tolerant to sudden changes in brightness and irregular background 
movements. Being a parametric model, the performance also depends 
on the parameters selected. In GMM, the values of a particular pixel over 
time are modelled with a mixture of Gaussian distributions. The model 
assumes that pixel values belong to the background if there is no Gaussian 
distribution that can include them. In this case, they are considered as the 
Figure 3 Background subtraction in ‘Automatic detection of mounting behaviours among 
pigs using image analysis’ [13].


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Machine vision techniques to monitor behaviour and health﻿
105
foreground [36]. Over the years, several variations of this method have 
been proposed.
Examples of PLF studies using background subtraction techniques are reported 
by several authors [13, 15, 37–39].
6.2 Point trajectory [35]
These methods perform segmentation by analysing movement over a fairly 
long period. The movement is analysed over a long period and is represented 
by precise trajectories. These methods generate punctual trajectories which are 
grouped in a matrix. The clustering trajectory is used to perform segmentation 
on the video.
Optical flow segmentation is based on movement. It uses the characteristics 
of flow to detect independently moving objects even in the presence of camera 
motion. Optical flow is a dense field displacement vector used to define the 
pixels of each region. To obtain good results with these methods, it is necessary 
that the brightness remains constant and that movements do not change 
drastically as time varies; that is, the variation between consecutive frames is 
very small. These methods are computationally more complex and costly and 
are sensitive to noise. Examples of PLF studies using optical flow have been 
provided by a number of authors [40, 41].
7 Key elements of computer vision–based systems: 
feature extraction
Feature extraction is one of the most important operations, as it consists of 
extracting the distinctive characteristics of an image. In CV, the term ‘feature’ is 
generally used to refer to visual characteristics or elements in images or videos 
which are distinguishable and discriminative of objects and their parts. For 
instance, a uniform white patch would not be described as a ‘feature,’ as it is 
not specific to any single object, while a circular shape may represent a useful 
feature in identifying an object such as a car since it has wheels. Features are 
classified into:
	•
general features; and
	•
domain-specific features.
While domain-specific features depend on the task required, general features 
are independent of the task. In videos and images, the most important general 
features are colour, shape, texture and motion. General and specific domain 
features can be evaluated at different levels:


---

﻿Machine vision techniques to monitor behaviour and health
106
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
	•
low level: that is, the pixel;
	•
intermediate level: that is, portions of images; and
	•
high level: that is, the image is considered in its entirety.
7.1 Colour features [42]
Colour is a very important general feature. In an image, it is defined based 
on colour spaces (e.g. RGB and LUV). The most frequently used method for 
the extraction of colour features is the colour histogram, which shows the 
distribution of colour. This method is not affected by the rotations, translations, 
viewing angle and dimensions of the image considered. Other methods are 
colour correlogram, colour coherence vector, Zernike chromaticity distribution 
moments and colour moments [43].
7.2 Texture features [42]
While pixels are used to extract colour features, pixel groups are used for 
texture features. Texture contains very important information for recognition 
as it describes the physical composition of a surface with homogeneous 
properties. Feature textures are classified into:
	•
spatial feature textures, and
	•
spectral feature textures.
While spatial feature textures are extracted by carrying out operations directly 
on the image pixels, the latter are calculated in the frequency domain. It is 
necessary to transform the image in the frequency domain and then perform 
the calculations for extraction. The most used extraction methods are:
	•
first-order statistics: third moment, smoothness, uniformity, mean, standard 
deviation and entropy;
	•
grey level co-occurrence matrix;
	•
local binary pattern and variants [44];
	•
Gabor filter (transform-based) [44];
	•
wavelet (transform-based); and
	•
Fourier approaches (transform-based).
7.3 Shape features [42, 45]
One of the most important features in the recognition and identification of 
objects is shape. Extraction of shape features can be carried out by considering 
the whole object or the boundary. Extraction techniques for shape features 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Machine vision techniques to monitor behaviour and health﻿
107
are divided into region-based and contour-based techniques. It is not always 
easy to describe the shape of an object due to noise, camera occlusion and 
distortions. According to Yang et al. [45], the most used methods are:
	•
One-dimensional function for shape representation: These approaches 
capture the perceptual feature of the shape; these methods are also 
called ‘shape signature.’ The shape is represented by the one-dimensional 
function acquired from information from the extracted boundary. Shape 
signatures are not affected by rotations and translations but are sensitive 
to even minor noise and variations in the boundaries of shapes. A shape 
signature includes features such as major axis, minor axis, diameter, 
centroid distance function, area function and contour curvature.
	•
Polygonal approximation: With this kind of approach, the shape boundary 
is ‘decomposed’ into line segments; that is, the shape is approximated by 
polygons. Polygonal approximation is a simple method to approximate 
the shape and boundaries, unaffected by translations, rotations and scale 
variations, and able to reduce noise. One of the methods in this category 
is the distance threshold method.
	•
Region moments: These methods, based on the concept of mechanical 
moments defined in physics, make it possible to analyse boundaries and 
regions. One of the methods in this category is the Zernike moments 
method [46].
	•
Shape transforms domains: This method involves the transformation of the 
image in the frequency domain, i.e. the outline of the shape or the region is 
projected into another domain and then the shape is described based on 
its frequency. Methods based on transforms are unaffected by translations, 
rotations and scale variations. However, they are affected by affine 
transformations and noise, and they require a high-to-medium computing 
power to run. Methods include Fourier descriptors and wavelet transforms.
Other techniques usually used for shape features extraction in PLF are the 
following:
	•
Hough transform [34, 47];
	•
Canny operator [47];
	•
Laplace operator;
	•
active shape algorithm [48]; and
	•
ellipse fitting [20, 23, 28, 34].
7.4 Motion features
The selection of motion features depends on the proposed task. For instance, 
when it comes to motion recognition, in addition to colour, texture and shape, 


---

﻿Machine vision techniques to monitor behaviour and health
108
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
it is also important to consider features capable of describing movement 
characteristics. Optical flow is commonly used in motion-based segmentation 
and tracking applications (as described in the discussion on segmentation). 
Optical flow involves a dense field of displacement vectors defining the 
translation of each pixel in a region. Computing optical flow assumes that the 
brightness of corresponding pixels remains constant in consecutive frames. 
In precision livestock applications, some methods have been used to extract 
features directly from optical flow vectors, such as modified angular histograms 
[41, 49] and Doane’s formula [50]. Another method used for motion feature 
extraction is the motion history image [25]. This is a static image model that 
compresses temporal movement information. The intensity of the pixels is a 
function of the history of the movement in a certain position; that is, the brighter 
values indicate a more recent movement. Therefore, with a single image, it is 
possible to predict the moving parts in the video.
7.5 Object tracking
The goal of object tracking is to find the trajectory of movement and identify 
the position of an object between the frames of a video. Object tracking 
involves activities such as detecting moving objects, classifying objects and 
tracking objects frame by frame. Figure 3 shows steps in a video analysis flow. 
Object detection is the identification of objects from a video frame. This is very 
common in precision livestock farming where there is often a need to identify 
livestock between the video frames. Feature selection and extraction are 
required to classify objects. After an object has been detected and classified, it 
is possible to track its movement.
There are three main object-tracking methods [51] (Fig. 4):
	•
point tracking;
	•
kernel tracking; and
	•
silhouette tracking.
7.5.1 Point tracking
In point tracking, the detected objects are represented by points across frames. 
Generally, tracking is performed by evaluating the state of points in terms of 
position and motion, frame by frame. Tracking is complicated by occlusions, 
misdetections and other suboptimal conditions. Point tracking methods 
are divided into deterministic and statistical methods. In precision livestock 
farming, the most common methods for object tracking are:
	•
Kalman filters; and
	•
particle filters.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Machine vision techniques to monitor behaviour and health﻿
109
Both are statistical methods for point tracking. The Kalman filter is a single-
object state estimation procedure. It involves two key steps: prediction 
and correction of the system state. The Kalman filter method is precise and 
reliable, and less affected by occlusions, but is limited by the assumption 
that the state variables must be normally distributed. It is only possible 
to apply the Kalman filter for tracking objects with linear movements or 
movements with small variations in terms of direction and speed. The 
particle filter method does not require normally distributed state variables. 
Both techniques assume a single measurement each time, meaning it is only 
possible to estimate the state of one object. There are several approaches 
to estimate the state of multiple objects with Kalman and particle filters [52]. 
Figure 4  Steps for object detection and tracking from ‘A Survey on Moving Object 
Tracking Using Image Processing’ [51].


---

﻿Machine vision techniques to monitor behaviour and health
110
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Examples of PLF studies using point tracking approaches are reported by 
several authors [53, 54].
7.5.2 Kernel tracking
In kernel tracking, the detected objects can be represented across frames by 
geometric forms (e.g. rectangles and ellipses). Generally, object motion is 
tracked in parametric forms such as translation, conformal, affine or the dense 
flow fields computed in subsequent frames [52]. A common method is the 
mean-shift filter.
7.5.3 Silhouette tracking
An alternative technique is silhouette tracking. Since locating objects with 
simple geometric shapes may not always be practicable in the real world, 
this method focuses on an accurate description of the shape of the object. It 
locates the region of the object in each frame, with the help of an object model 
obtained from previous frames.
8 Key elements of computer vision–based systems: pose 
estimation and behaviour recognition
Pose estimation refers to the process of detecting key points from the target 
object and approximating their postures based on known geometric shapes. 
Pose estimation can be used after object tracking or it can be part of the 
tracking phase. There are many levels of accuracy in the estimation of the pose, 
depending on the task. While a rough estimate (information on the head or on 
the centre of mass of the body) may be sufficient in some applications, in others, 
it may be necessary to have more precise information (e.g. the orientation and 
the width) or to have this information for specific parts of the body (e.g. head or 
limbs). Pose estimation is an important stage to understand the behaviour of an 
object. For instance, it is possible to detect lameness or other health problems. 
Traditional human-based methods for pose estimation have been used for 
livestock [55]. The most famous of these approaches are the pictorial structure 
model and loopy structured model.
The behaviour recognition phase consists of the classification of behaviours 
based on movement data acquired in the previous steps. The main algorithms 
used are:
	•
Support vector machine (SVM): this is a supervised learning model. Input 
data must be annotated for training. The SVM uses binary classifications by 
assigning new examples to one of two classes. SVMs use a non-probabilistic 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Machine vision techniques to monitor behaviour and health﻿
111
linear binary classifier. It is possible to perform non-linear classifications 
using the kernel method, in which the inputs are mapped into a multi-
dimensional feature space [34, 44, 56].
	•
Viola–Jones [4, 57]
	•
Linear discriminant analysis [25]
	•
Transfer functions [23, 28]
	•
Principal component analysis [44]
9 Case studies of precision livestock farming applications 
based on traditional computer vision techniques
Most of the existing research studies in precision livestock farming have made 
use of traditional CV techniques. A selection of case studies in the literature 
are reported here with the aim of highlighting the CV methods used and the 
objectives achieved.
Kashiha et al. [23] monitored water consumption in growing pigs using 
CV techniques. The purpose of the study was to quantify water use and relate 
it to the drinking behaviour of the pigs. After collecting the data, image 
segmentation was undertaken by binarising the image to eliminate the 
background using threshold-based methods. The extraction of the animal’s 
body was carried out using the ellipse method. After extraction, the body was 
analysed, with a specific focus on the head. The posture and position of the pigs 
were key features. The estimate of water use was achieved by using a transfer  
function.
Kashiha et al. [20] investigated the feasibility of CV techniques to identify 
marked pigs in a pen and to analyse their behaviour. The pigs were marked 
with paint patterns. The image was binarised to eliminate the background. 
Binarisation was performed by filtering the image through a 2D low-pass filter. 
A global threshold was calculated with the Otsu method, then a morphological 
closure operator was used to remove small objects from the image. Extraction 
of the pig bodies was carried out by ellipse fitting. The extraction of patterns 
was performed in the same way as localization. Fourier description was used to 
describe the characteristics of the patterns.
Nasirahmadi et  al. [13] studied automatic mounting detection between 
pigs using image analysis. A background subtraction method was used to 
extract the objects of interest from the scene. The greyscale images were 
binarised using the Otsu method, thus establishing a global threshold. Small 
objects were eliminated by applying a morphological closing operator. Ellipse 
fitting was used to locate the body of each pig.
Viazzi et  al. [25] assessed the monitoring of aggressive behaviour in a 
group of pigs. Spatial and temporal movements were described by the Motion 
History Image. The average intensity of movement and occupancy index 


---

﻿Machine vision techniques to monitor behaviour and health
112
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
features were extracted from the segmented region and classified by linear 
discriminant analysis.
Porto et  al. [57] modelled detectors for analysing cow lying, feeding 
and standing behaviours from top-view panoramic images. Detectors were 
modelled and validated through a methodology based on the Viola–Jones 
algorithm. Detectors were able to calculate the Cow Lying Index, Cow Feeding 
Index and Cow Standing Index with real-time detection of behavioural changes. 
A multi-camera video recording system was used to obtain top-view panoramic 
images. No image-enhancement techniques were required in the training and 
execution phases.
Kashiha et al. [28] investigated a system to estimate individual pig weight 
to assess pig growth and weight variation. Two steps were used to extract 
the outline of the body area. Pigs were first localized and segmented using 
an ellipse fitting algorithm; then, to maximise correlation to body weight 
(BW), the head and neck were separated. Pigs were marked for identification 
to estimate individual pig weight. Weight estimation was made by using a 
transfer function.
Gronskyte et  al. [41] analysed the movement of pigs through video 
recordings at a slaughterhouse by using statistical analysis of optical flow (OF) 
patterns. Optical flow vectors used modified angular histograms to detect and 
locate stationary pigs.
Huang et  al. [44] investigated the identification of group-housed pigs. 
The images of individual pigs were extracted with an adaptive method from 
the top-view videos to avoid occlusions. Gabor features (obtained with Gabor 
filters) and local binary pattern features were combined. Principal component 
analysis (PCA) was used to reduce the features extracted, while a support vector 
machine (SVM) was used for pig identification (Fig. 5).
10 Advances in computer vision techniques: 
deep learning
Recent research in the field of precision livestock farming has increasingly 
focused on deep learning techniques (DL). Deep learning is a subfield of 
machine learning (ML) and is based on ANN. The number of studies using 
Figure 5 Method proposed for ‘Identification of group-housed pigs based on Gabor and 
local binary pattern features’ [44].


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Machine vision techniques to monitor behaviour and health﻿
113
methods based on ANN has steadily increased. These techniques are gradually 
starting to replace the traditional CV techniques described earlier.
In the field of computer vision, DL techniques have shown a clear 
improvement in terms of performance and accuracy. Among the many 
advantages of DL techniques is that it is no longer necessary to define the 
features and perform operations for ‘engineering of the features,’ as neural 
networks (NN) are able to learn features from the analysis of a dataset. The 
phases described earlier – segmentation, object tracking, features extraction, 
pose estimation and behaviour recognition – can be carried out using models 
based on ANN (Fig. 6).
There are three typologies of learning:
	•
Supervised: this method uses labelled data (annotations) as model 
data input or a label that summarises the nature of the specific data. 
Classification tasks are addressed through supervised approaches, since 
the model can compare a predicted class with the true class that is known 
from the label of each data available. Although the supervised approach is 
very effective, its application is limited if labels are not available.
	•
Unsupervised: this method uses non-labelled data as model input. An 
unsupervised machine-learning algorithm reclassifies and organises data 
input based on common features to make statistical predictions on future 
outputs. Since data input does not contain any preliminary information, 
the algorithm is called upon to create ‘knowledge discovery,’ that is, new 
knowledge. Without labelling, the reliability of the unsupervised approach 
cannot be assessed because the model output cannot be compared with 
labelled data. The unsupervised approach is applied to extraction of not-
yet-known information rather than in a classification task.
	•
Semi-supervised: this approach can be defined as a ‘hybrid’ between 
the previous two approaches, since, in the training phase, the dataset is 
Figure 6 Typical flow chart with traditional techniques (a), and flow chart with the use of 
deep learning techniques (b). Cattle image from [62].


---

﻿Machine vision techniques to monitor behaviour and health
114
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
composed of a small set of labelled data and a bigger set of unlabelled 
data. This approach is useful when the available tagged data are not 
sufficient for a high-performing model.
As previously stated, DL techniques are based on the use of NNs. As 
demonstrated by George Cybenko’s ‘Universal Approximation’ theorem 
(1989), they can be defined as universal approximators of continuous 
functions. Neural networks draw inspiration from the way the mammalian 
brain processes information and learns. Unlike mammalian neurons, however, 
information propagates in ANNs in a predetermined direction and the number 
of connections between neurons is defined. The basic architecture of a deep 
NN can be synthesized into: an input layer, a hidden layer and an output layer.
The main types of deep neural networks are:
	•
Feedforward neural networks: In this kind of NN, connections between 
nodes do not form loops, that is, nodes and connections form an acyclic 
graph. The most famous feedforward NN are convolutional neural 
networks (CNNs). These are currently used in CV for segmentation, object 
tracking, classification, pose estimation etc. CNNs assume that the inputs 
are images. Unlike other types of networks, the layers of a convolutional 
network have neurons arranged in the three dimensions, typical of an 
image: width, height and depth. Neurons in a convolutional network 
receive inputs and perform scalar products on them, using weights that 
are learned during training; then, a non-linearity function is applied to the 
result produced. The application of a non-linearity function is required 
because it adds non-linearity to the network and limits the output. This 
allows the network to learn complex patterns in the data. A particular 
feature is the convolution layer, where input is divided into many small 
parts and a filter called a kernel is superimposed on them. It is then 
possible to extract features or the fundamental characteristics of the 
image from each portion of the input. Each input portion is processed in 
the same way since connections between neurons are local and shared. 
Finally, the information is propagated to the following layers in the form 
of a feature map. There are a number of examples of PLF studies using 
CNNs [22, 58].
	•
Recurrent neural networks: These are a type of NN that, unlike others, 
contain feedback cycles within the network. The output provided in some 
layers becomes the input for the same layer or for lower layers. This 
interconnection between the various levels makes it possible to maintain 
a ‘state memory.’ Recurrent neural networks (RNNs), by giving a temporal 
sequence as input, make it possible to model dynamic temporal behaviour. 
Given information at time t, it is possible to ‘predict’ what will happen at 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Machine vision techniques to monitor behaviour and health﻿
115
the instant of time (t+1). While CNNs are designed to handle images, and 
therefore model space, RNNs are suitable for modelling time. RNNs allow 
working with sequences of arbitrary length, unlike CNNs that have input 
layers with a predefined size. Recurring networks are now used in natural 
language processing, sentiment analysis and automatic translation. There 
are various examples of PLF research using RNNs [59, 60].
The advantages and disadvantages of DL approaches have been compared to 
traditional CV techniques in the study by Mahony et al. [61].
11 Case studies of precision livestock farming applications 
based on deep learning techniques
This section includes a selection of learning-based case studies developed for 
livestock systems to highlight the specific features of the particular application.
Qiao et al. [62] developed a method for semantic segmentation of cattle 
images based on Mask R-CNN and a method for contour line extraction. Mask 
R-CNN is a framework that makes it possible to perform semantic segmentation 
on images. The approach involved the extraction of ‘key’ frames (containing 
images where the animal moves, changes posture or behaviour) and image 
improvements to reduce the influence of shadows and lighting. The result 
obtained with Mask R-CNN were compared with the results obtained by using 
other frameworks for learning-based segmentation, such as Deep Mask and 
Sharp Mask. Segmentation is not influenced by the colour of the animal’s coat 
or posture.
Shen et al. [63] described a method for the identification of cattle based 
on convolutional networks. Whole images of cattle were used to train the 
convolutional network. To suppress background noise and ‘interference’ 
from different cattle, the images were inputted to the YOLO object detection 
model in order to correctly locate each cattle in real time. A fine-tuned AlexNet 
convolutional network was then used for identification.
Achour et al. [22] assessed real-time image analysis for automatic biometric 
identification and monitoring of dairy cow feeding behaviour on a commercial 
farm. Different models based on CNNs were developed. They were trained to 
identify cows, check the availability of food in the feeder and identify its type. 
The region of interest used was the top of the head. The acquired images were 
selected by a specially developed algorithm based on motion detection and 
background subtraction. A similarity index of consecutive images was also 
computed.
Qiao et al. [21] developed a DL-based framework to identify beef cattle 
by using CNNs and long-short-term memory networks. The CNN selected was 
Inception-V3, pretrained on ImageNet. It was used to extract features from a 


---

﻿Machine vision techniques to monitor behaviour and health
116
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
rear-view cattle video dataset. After being extracted, the features were used as 
input of a long short-term memory network to capture temporal information.
Liu et al. [26] developed a CV-based approach to automatically identify 
and locate tail biting in group-housed pigs. The method used a tracking-by-
detection algorithm to extract the individual pig’s motion patterns in a group 
of pigs to associate detection (bounding box) across frames. The CNNs and 
recurrent NNs were then jointly used to extract spatial and temporal features to 
detect tail-biting behaviour. A fine-tuned single-shot detector (SSD) was used 
for object detection, since it works in real time.
Zhang et al. [64] have assessed a detection algorithm for monitoring real-
time sow behaviour, specifically drinking, urination and mounting. The algorithm 
included three stages: image pre-processing, a MobileNet classification and an 
SSD detection network. While VGG16 is used for classification, these authors 
chose MobileNet because it uses a deep separable convolution layer that is 
able to obtain similar results to VGG16  in a shorter time. The SSD detector 
was selected for its capability of simultaneously detecting and classifying to 
improve speed and accuracy.
Xu et al. [65] used a Mask R-CNN pipeline to process RGB images captured 
by a quadcopter to detect and count grazing cattle. The counting from Mask 
R-CNN was compared with other methods such as Faster R-CNN, Yolo-v3 and 
SSD.
Zheng et al. [66] have suggested a DL detector for automatic recognition 
of lactating sow postures using depth images. Faster R-CNN was used to detect 
and classify sow posture.
12 Conclusion
This chapter has described several CV techniques and their applications to 
precision livestock farming. Computer vision techniques allow continuous, 
automatic and non-invasive monitoring of livestock without the need for human 
operators. As suggested by the European Animal Welfare Quality Project, this 
reduces the risk of disease transmission and offers more objective animal-
based measurement. Computer vision techniques make it possible to detect 
small changes in typical patterns of movements and behaviours which indicate 
potential health and welfare issues. Traditional computer vision techniques have 
been supplemented by recent advances in deep learning, improving output 
speed and quality. The use of graphics processing units (GPU), for instance, 
has allowed many operations to be performed in parallel, improving efficiency. 
Despite remarkable progress, there are still many challenges facing precision 
livestock farming. For instance, precise identification of livestock within the 
barn remains a problem when uneven lighting conditions or high variability 
during the day result in suboptimal or unstable levels of floor lighting, thus 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Machine vision techniques to monitor behaviour and health﻿
117
causing difficulties in background segmentation and feature extraction. Other 
improvements should focus on monitoring and tracking of large groups of 
animals since the high performance achieved for small groups is not always 
possible for larger groups. There is a need to improve both accuracy and 
precision as well as usability in commercial settings, that is, to design smart 
and low-cost systems usable in harsh environments such as livestock buildings.
13 References
	 1. 	 Gregor, G. and Scholz, A. Evaluation of intramuscular fat-content in the longissimus-
dorsi muscle by video image-analysis and discussion of objectives in pig breeding, 
Archiv fur Tierzucht-Archives of Animal Breeding 36(13–4), 383–395 1993.
	 2. 	 Velasco, H., Aligué, F. J. L., Orellana, C. G., Macías, M. and Sotoca, M. I. A. Application 
of ANN techniques to automated identification of bovine livestock, chez IWANN 1 
1999.
	 3. 	 Muller, R. and Schrader, L. A new method to measure behavioural activity levels in 
dairy cows, Applied Animal Behaviour Science 83(4), 247–258 2003.
	 4. 	 Porto, S. M. C., Arcidiacono, C., Anguzza, U. and Cascone, G. A computer vision-
based system for the automatic detection of lying behaviour of dairy cows in free-
stall barns, Biosystems Engineering 115(2), 184–194 2013.
	 5. 	 Vanhoof, F., Sluyts, H., Paulussen, J., Berchmans, D. and Bloemen, H. Evaluation of 
a biomonitor based on the phototactic behavior of daphnia-magna using infrared 
detection and digital image-processing, Water Science and Technology 110, 79–86 
1994.
	 6. 	 Van Hertem, T., Schlageter Tello, A., Viazzi, S., Steensels, M., Bahr, C., Bites Romanini, 
C. E. B., Lokhorst, K., Maltz, E., Halachmi, I. and Berckmans, D. Implementation of 
an automatic 3D vision monitor for dairy cow locomotion in a commercial farm, 
Biosystems Engineering 173, 166–175 2018.
	 7. 	 Stavrakakis, S., Li, W., Guy, J. H., Morgan, G., Ushaw, G., Johnson, G. R. and Edwards, 
S. A. Validity of the Microsoft Kinect sensor for assessment of normal walking 
patterns in pigs, Computers and Electronics in Agriculture 117, 1–7 2015.
	 8. 	 Kongsro, J. Estimation of pig weight using a Microsoft Kinect prototype imaging 
system, Computers and Electronics in Agriculture 109, 32–35 2014.
	 9. 	 Viazzi, S., Bahr, C., Van Hertem, T., Schlageter-Tello, A., Romanini, C. E. B., Halachmi, 
I., Lokhorst, C. and Berckmans, D. Comparison of a three-dimensional and two-
dimensional camera system for automated measurement of back posture in dairy 
cows, Computers and Electronics in Agriculture 100, 139–147 2014.
	10. 	 Tsai, D.-M. and Huang, C.-Y. A motion and image analysis method for automatic 
detection of estrus and mating behavior in cattle, Computers and Electronics in 
Agriculture 104, 25–31 2014.
	11. 	 Cangar, Ö., Leroy, T., Guarino, M., Vranken, E., Fallon, R., Lenehan, J., Mee, J. and 
Berckmans, D. Model-based calving monitor using real time image analysis. 
Precision Livestock Farming 2007–Papers Presented at the 3rd European Conference 
on Precision Livestock Farming, pp. 291–298.
	12. 	 Cangar, Ö., Leroy, T., Guarino, M., Vranken, E., Fallon, R., Lenehan, J., Mee, J. and 
Berckmans, D. Automatic real-time monitoring of locomotion and posture behaviour 


---

﻿Machine vision techniques to monitor behaviour and health
118
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
of pregnant cows prior to calving using online image analysis, Computers and 
Electronics in Agriculture 64(1), 53–60 2008.
	13. 	 Nasirahmadi, A., Hensel, O., Edwards, S. A. and Sturm, B. Automatic detection of 
mounting behaviours among pigs using image analysis, Computers and Electronics 
in Agriculture 124, 295–302 2016.
	14. 	 Poursaberi, A., Bahr, C., Pluk, A., Van Nuffel, A. and Berckmans, D. Real-time automatic 
lameness detection based on back posture extraction in dairy cattle: shape analysis 
of cow with image processing techniques, Computers and Electronics in Agriculture 
74(1), 110–119 2010.
	15. 	 Ahrendt, P., Gregersen, T. and Karstoft, H. Development of a real-time computer 
vision system for tracking loose-housed pigs, Computers and Electronics in 
Agriculture 76(2), 169–174 2011.
	16. 	 Viazzi, S., Bahr, C., Schlageter-Tello, A., Van Hertem, T., Romanini, C. E. B., Pluk, A., 
Halachmi, I., Lokhorst, C. and Berckmans, D. Analysis of individual classification of 
lameness using automatic measurement of back posture in dairy cattle, Journal of 
Dairy Science 96(1), 257–266 2013.
	17. 	 Nasirahmadi, A., Richter, U., Hensel, O., Edwards, S. and Sturm, B. Using machine 
vision for investigation of changes in pig group lying patterns, Computers and 
Electronics in Agriculture 119, 184–190 2015.
	18. 	 Hansen, M. F., Smith, M. L., Smith, L. N., Abdul Jabbar, K. and Forbes, D. Automated 
monitoring of dairy cow body condition, mobility and weight using a single 3D 
video capture device, Computers in Industry 98, 14–22 2018.
	19. 	 Hyeon, T. K., Ikeda, Y. and Hong, L. C. The identification of Japanese black cattle by 
their faces, Asian-Australasian Journal of Animal Sciences 18(6), 868–872 2005.
	20. 	 Kashiha, M., Bahr, C., Ott, S., Moons, C. P. H., Niewold, T. A., Ödberg, F. O. and 
Berckmans, D. Automatic identification of marked pigs in a pen using image pattern 
recognition, Computers and Electronics in Agriculture 93, 111–120 2013.
	21. 	 Qiao, Y., Su, D., Kong, H., Sukkarieh, S., Lomax, S. and Clark, C. Individual cattle 
identification using a deep learning based framework, IFAC-PapersOnLine 52(30), 
318–323 2019.
	22. 	 Achour, B., Belkadi, M., Filali, I., Laghrouche, M. and Lahdir, M. Image analysis for 
individual identification and feeding behaviour monitoring of dairy cows based on 
Convolutional Neural Networks (CNN), Biosystems Engineering 198, 31–49 2020.
	23. 	 Kashiha, M., Bahr, C., Haredasht, S. A., Ott, S., Moons, C. P. H., Niewold, T. A., Ödberg, 
F. O. and Berckmans, D. The automatic monitoring of pigs water use by cameras, 
Computers and Electronics in Agriculture 90, 164–169 2013.
	24. 	 Tullo, E., Fontana, I., Gottardo, D., Sloth, K. H. and Guarino, M. Technical note: 
validation of a commercial system for the continuous and automated monitoring of 
dairy cow activity, Journal of Dairy Science 99(9), 7489–7494 2016.
	25. 	 Viazzi, S., Ismayilova, G., Oczak, M., Sonoda, L. T., Fels, M., Guarino, M., Vranken, E., 
Hartung, J., Bahr, C. B. and Berckmans, D. Image feature extraction for classification 
of aggressive interactions among pigs, Computers and Electronics in Agriculture 
104, 57–62 2014.
	26. 	 Liu, D., Oczak, M., Maschat, K., Baumgartner, J., Pletzer, B., He, D. and Norton, T. A 
computer vision-based method for spatial-temporal action recognition of tail-biting 
behaviour in group-housed pigs, Biosystems Engineering 195, 27–41 2020.
	27. 	 Schofield, C. P. Evaluation of image analysis as a means of estimating the weight of 
pigs, Journal of Agricultural Engineering Research 47, 287–296 1990.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Machine vision techniques to monitor behaviour and health﻿
119
	28. 	 Kashiha, M., Bahr, C., Ott, S., Moons, C. P. H., Niewold, T. A., Ödberg, F. O. and 
Berckmans, D. Automatic weight estimation of individual pigs using image analysis, 
Computers and Electronics in Agriculture 107, 38–44 2014.
	29. 	 Lu, M., Norton, T., Youssef, A., Radojkovic, N., Peña Fernández, A. and Berckmans, D.  
Extracting body surface dimensions from top-view images of pigs, International 
Journal of Agricultural and Biological Engineering 11(5), 182–191 2018.
	30. 	 Moeslund, B. and Granum, E. A survey of computer vision-based human 
motion capture, Computer Vision and Image Understanding 81(13), 231–268  
2001.
	31. 	 Tillett, R., McFarlane, N., Wu, J., Schofield, C., Ju, X. and Siebert, J. Extracting 
morphological data from 3D images of pigs, chez Proceedings of the International 
Conference on Agricultural Engineering, AgEng, Leuven, Belgium 2004.
	32. 	 Gonzalez, R. C. and Woods, R. E. Digital, Image Processing, Pearson 2008.
	33. 	 Kaur, D. and Kaur, Y. Various image segmentation techniques: a review, International 
Journal of Computer Science and Mobile Computing 3(15), 809–814 2014.
	34. 	 Zhuang, X., Bi, M., Guo, J., Wu, S. and Zhang, T. Development of an early warning 
algorithm to detect sick broilers, Computers and Electronics in Agriculture 144, 102–
113 2018.
	35. 	 Yao, H., Lian, D., Cao, Y., Wu, Y. and Zhou, T. Predicting academic performance for 
college students, ACM Transactions on Intelligent Systems and Technology 10(3), 
1–21 2019.
	36. 	 Goyal, K. and Singhai, J. Review of background subtraction methods using Gaussian 
mixture model for video surveillance systems, Artificial Intelligence Review 50(2), 
241–259 2018.
	37. 	 Van Hertem, T., Alchanatis, V., Antler, A., Maltz, E., Halachmi, I., Schlageter-Tello, 
A., Lokhorst, C., Viazzi, S., Romanini, C. E. B., Pluk, A., Bahr, C. and Berckmans, D. 
Comparison of segmentation algorithms for cow contour extraction from natural 
barn background in side view images, Computers and Electronics in Agriculture 91, 
65–74 2013.
	38. 	 Chung, Y., Kim, H., Lee, H., Park, D., Jeon, T. and Chang, H. A cost-effective pigsty 
monitoring system based on a video sensor, KSII Transactions on Internet and 
Information Systems (TIIS) 4(14), 1481–1498 2014.
	39. 	 Pluk, A., Bahr, C., Poursaberi, A., Maertens, W., Van Nuffel, A. and Berckmans, 
D. Automatic measurement of touch and release angles of the fetlock joint for 
lameness detection in dairy cattle using vision techniques, Journal of Dairy Science 
95(4), 1738–1748 2012.
	40. 	 Dawkins, M. S., Lee, H., Waitt, C. D. and Roberts, S. J. Optical flow patterns in broiler 
chicken flocks as automated measures of behaviour and gait, Applied Animal 
Behaviour Science 119(3–4), 203–209 2009.
	41. 	 Gronskyte, R., Clemmensen, L. H., Hviid, M. S. and Kulahci, M. Monitoring pig 
movement at the slaughterhouse using optical flow and modified angular 
histograms, Biosystems Engineering 141, 19–30 2016.
	42. 	 Salau, A. O. and Jain, S. Feature extraction: a survey of the types, techniques, 
applications International Conference on Signal Processing and Communication 
(ICSC), pp. 158–164 2019.
	43. 	 Zhu, W., Guo, Y., Jiao, P., Ma, C. and Chen, C. Recognition and drinking behaviour 
analysis of individual pigs based on machine vision, Livestock Science 205, 129–136 
2017.


---

﻿Machine vision techniques to monitor behaviour and health
120
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
	44. 	 Huang, W., Zhu, W., Ma, C., Guo, Y. and Chen, C. Identification of group-housed 
pigs based on Gabor and Local Binary Pattern features, Biosystems Engineering 166, 
90–100 2018.
	45. 	 Yang, M., Kpalma, K. and Ronsin, J. Shape-based invariant feature extraction for 
object recognition, Intelligent Systems Reference Library 29, 255–314 2012.
	46. 	 Zhu, W., Zhu, Y., Li, X. and Yuan, D. The posture recognition of pigs based on Zernike 
moments and support vector machines, chez 2015 10th International Conference on 
Intelligent Systems and Knowledge Engineering (ISKE) 2015.
	47. 	 Baek, H., Chung, Y., Ju, M., Chung, Y. and Park, D. Segmentation of group-housed 
pigs using concave points and edge information, 2017 19th International Conference 
on Advanced Communication Technology (ICACT), pp. 563–565 2017.
	48. 	 Velasco, H. M. G., Orellana, C. J. G., Aliguè, F. J. L., Macías, M. M. and Caballero, 
R. G. Segmentation of bovine livestock images using GA and ASM in a two-step 
approach, International Journal of Pattern Recognition and Artificial Intelligence 
17(4), 601–616 2003.
	49. 	 Fernández-Carrión, E., Martínez-Avilés, M., Ivorra, B., Martínez-López, B., Ramos, Á. 
M. and Sánchez-Vizcaíno, J. M. Motion-based video monitoring for early detection 
of livestock diseases: the case of African swine fever, PLoS ONE 12(9), e0183793 
2017.
	50. 	 Chen, C., Zhu, W., Ma, C., Guo, Y., Huang, W. and Ruan, C. Image motion feature 
extraction for recognition of aggressive behaviors among group-housed pigs, 
Computers and Electronics in Agriculture 142, 380–387 2017.
	51. 	 Balaji, S. R. and Karthikeyan, S. A survey on moving object tracking using image 
processing, 11th International Conference on Intelligent Systems and Control (ISCO), 
pp. 469–474 2017.
	52. 	 Alper, Y., Omar, J. and Sha, M. Object tracking: a survey, ACM Computing Surveys 38 
2006.
	53. 	 Fujii, T., Yokoi, H., Tada, T., Suzuki, K. and Tsukamoto, K. Poultry tracking system with 
camera using particle filters, chez 2008 IEEE International Conference on Robotics 
and Biomimetics, Bangkok, Thailand, pp. 1888–1893 2009.
	54. 	 Wang, K., Zhu, D., Guo, H., Ma, Q., Su, W. and Su, Y. Automated calculation of 
heart girth measurement in pigs using body surface point clouds, Computers and 
Electronics in Agriculture 156, 565–573 2019.
	55. 	 Brünger, J., Gentz, M., Traulsen, I. and Koch, R. Panoptic segmentation of individual 
pigs for posture recognition, Sensors 20(13) 2020.
	56. 	 Weixing, Z. and Jin, Z. Identification of abnormal gait of pigs based on video analysis, 
chez 2010 Third International Symposium on Knowledge Acquisition and Modeling, 
pp. 394–397 2010.
	57. 	 Porto, S. M. C., Arcidiacono, C., Anguzza, U. and Cascone, G. The automatic detection 
of dairy cow feeding and standing behaviours in free-stall barns by a computer 
vision-based system, Biosystems Engineering 133, 46–55 2015.
	58. 	 Hansen, M. E., Smith, M. L., Smith, L. N., Salter, M. G., Baxter, E. M., Farish, M. and Grieve, 
B. Towards on-farm pig face recognition using convolutional neural networks, 
Computers in Industry, Web of Science, View ResearcherID 98, 145–152  
2018.
	59. 	 Maloy, H., Aamodt, A. and Misimi, E. A spatio-temporal recurrent network for salmon 
feeding action recognition from underwater videos in aquaculture, Computers and 
Electronics in Agriculture 167 2019.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Machine vision techniques to monitor behaviour and health﻿
121
	60. 	 Qiao, Y., Su, D., Kong, H., Lomax, S. S. and Clark, C. BiLSTM-based individual cattle 
identification for automated precision livestock farming, chez 2020 IEEE 16th 
International Conference on Automation Science and Engineering (CASE), Hong 
Kong 2020.
	61. 	 Mahony, N. O., Campbell, S., Carvalho, A. and Harapanahalli, S. Deep learning vs. 
traditional computer vision. Science and Information Conference, pp. 128–144 2019.
	62. 	 Qiao, Y., Sukkarieh, S. and Truman, M. Cattle segmentation and contour extraction 
based on mask R-CNN for PLF, Computers and Electronics in Agriculture 165, 
104958 2019.
	63. 	 Shen, W., Hu, H., Dai, B., Wei, X., Sun, J., Jiang, L. and Sun, Y. Individual identification 
of dairy cows based on convolutional neural networks, Multimedia Tools and 
Applications 79(21–22), 14711–14724 2020.
	64. 	 Zhang, Y., Cai, J., Xiao, D., Li, Z. and Xiong, B. Real-time sow behavior detection based 
on deep learning, Computers and Electronics in Agriculture 163, 104884 2019.
	65. 	 Xu, B., Wang, W., Falzon, G., Kwan, P., Guo, L., Chen, G., Tait, A. and Schneider, 
D. Automated cattle counting using Mask R-CNN in quadcopter vision system, 
Computers and Electronics in Agriculture 171, 105300 2020.
	66. 	 Zheng, C., Zhu, X., Yang, X., Wang, L., Tu, S. and Xue, Y. Automatic recognition of 
lactating sow postures from depth images by deep learning detector, Computers 
and Electronics in Agriculture 147, 51–63 2018.
	67. 	 Sun, D.-W. Inspecting pizza topping percentage and distribution by a computer 
vision method, Journal of Food Engineering 44(4), 245–249 2000.


---

http://dx.doi.org/10.19103/AS.2021.0090.05
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Chapter 5
Developments in activity and 
location technologies for monitoring 
cattle movement and behaviour
N. A. Lyons, NSW Department of Primary Industries, Australia; and S. Lomax, The University of 
Sydney, Australia
	 1	
Introduction
	 2	
Activity and location technologies
	 3	
Adoption of activity and location technologies
	 4	
Integration of technology into the farm system and industry
	 5	
Future trends in research and development
	 6	
Conclusions
	 7	
References
1 Introduction
Livestock industries across most regions throughout the world have undergone 
a process of significant consolidation, with the number of farms decreasing and 
average farm and herd size increasing. For example, since 1990 the number 
of dairy farms in Australia and New Zealand has reduced by 67% and 24%, 
respectively, and the average herd size has increased by around 160% and 
175%, respectively (Dairy Australia, 2020; Livestock Improvement Corporation 
Limited and DairyNZ Limited, 2020). The same trend with varying intensity has 
also been observed in Argentina and the United States (Lazzarini et al., 2019; 
USDA-NASS, 2013). A greater average herd size and a greater reliance on 
employed labour, together with the difficulty of attracting and retaining skilled 
labour, means that monitoring and managing individual animals has become 
more complex. When we consider this alongside the growing consumer 
demand for transparency in production systems, the significant challenge of 
optimising and tracking animal production, health and welfare into the future 
will require continuous innovation, which can be alleviated with technological 
advancements.


---

﻿Application of technologies to monitor activity and location
124
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
The behaviour and location of an animal can provide important information 
as to its health and well-being and enable more accurate decision-making 
around animal management. It can aid in the day-to-day running of farming 
operations by providing early alerts, as well as generating key indicators for 
either individual or herd performance regardless of the scale of operation 
(Eastwood et al., 2016). Traditionally, the collection of this information has relied 
on human observation, which limits the extent, objectivity and detail of data 
collected. The development and adoption of a range of technologies enabling 
automated measurement and reporting of individual animal behaviour and 
location have led to exponential changes in farmers’ understanding of animal’s 
status, and in turn in the way, animals are managed on-farm. In recent decades, 
advancements in the capability and functionality of technology (mainly driven by 
developments in other industries such as health, processing, mining or military 
that are then adapted for livestock production and agriculture), coupled with 
a relative decrease in cost, make the potential value proposition for greater 
adoption of technology on-farm and at an industry level much more appealing.
The incorporation of technology on-farm should not be driven by a desire 
to completely replace human management but rather aim to complement 
or enhance the underlying management skills, intuition and experience 
currently present within the operation, with objective, systematic, routinely 
collected metrics that can enable earlier, data-driven management decisions 
to drive profitability. The aim is, however, to reduce or even eliminate systems 
or processes that are either labour intensive, repetitive, time consuming or 
subjective. An example of this is the increased adoption of robotic milking 
systems on dairy farms that has taken place in most dairy-producing regions 
since they were first introduced in the early 1990s (de Koning, 2011). Robotic 
milking technology replaces the need for human labour dedicated to the 
repetitive task of milking cows, which therefore creates time for farm managers 
to better monitor, manage and evolve their business. This is particularly 
important when considering that the milk harvesting procedure itself can 
account for over 50% of labour time on a dairy farm (O’Brien et al., 2007). This 
can also aid in diversifying farm enterprises which in turn can have positive 
impacts on buffering environmental and industry challenges such as managing 
the impact of climate variability, the pressures around the social licence to 
operate and the rise of input costs.
Bewley and Russell (2010) defines precision dairy farming as ‘the use 
of technologies to measure physiological, behavioral, and production 
indicators on individual animals to improve management strategies and 
farm performance’. It has also been described as ‘the use of information and 
communication technologies for improved control of fine-scale animal and 
physical resource variability to optimise economic, social, and environmental 
dairy farm performance’ (Eastwood et al., 2012), whereas some other authors 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Application of technologies to monitor activity and location﻿
125
include the concept of ‘real-time monitoring and managing system for farmers’ 
(Berckmans, 2017).
Across the wide range of technological innovations currently available, 
this chapter will focus particularly on the applications and advancements in 
technologies for monitoring dairy and beef cattle activity and location, though 
we recognise there is a growing field of application to other livestock species, 
including pigs, poultry and sheep. Here we review the range of options for 
monitoring cattle location and activity and highlight the application of these 
technologies rather than the technical aspects or algorithms behind them. 
Additionally, the focus will be placed on the research, development and 
adoption of these technologies from the authors’ experience in the Australian 
context.
2 Activity and location technologies
2.1 Why measure activity and location?
Animal-based indicators provide specific information about an individual 
or group of animals that can be used to assess animal productivity, health 
and welfare and to optimise management. Sensors that support health 
management on dairy farms were grouped into four levels in a review by 
Rutten et al. (2013): ‘(I) techniques that measure something about the cow (e.g. 
activity); (II) interpretations that summarize changes in the sensor data (e.g. 
increase in activity) to produce information about the cow’s status (e.g. estrus); 
(III) integration of information where sensor information is supplemented 
with other information (e.g. economic information) to produce advice (e.g. 
whether to inseminate a cow or not); and (IV) the farmer makes a decision or 
the sensor system makes the decision autonomously (e.g. the inseminator is 
called)’. Additionally, Rutten et al. (2013) mentioned that most fertility sensors 
(automated detection of oestrus, primarily using activity as the lead indicator) 
reached level II, whereas most of the locomotion ones (weight distribution or 
walking behaviour and activity) remained on level I. These same levels could 
apply to many other sensors currently available and to many other applications 
other than health management.
Both activity and location can have either a direct, level I, or an indirect, 
level II, application (Rutten et al., 2013). The direct measurement relates to 
either the location of an animal within an allocated area on the farm or the 
postural changes and physical movements of an animal over a given period of 
time. Traditionally, direct visual observation of animal behaviour, activity and 
location has been used in both research and production contexts. However, 
this is both time consuming and labour intensive, with the key limitation of 
omitting continuous data through time; it is simply not feasible or practical to 


---

﻿Application of technologies to monitor activity and location
126
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
do so, particularly as herd sizes continue to increase. The increasing availability 
of simple technologies to provide real-time, remote data on animal activity and 
location provides the opportunity to better manage individual animals within 
a herd and make data-driven decisions. The development and application of 
technologies to collect individual animal data are exponentially increasing. In 
dairy research alone, the number of journal publications (in English) has grown 
in the past 20 years from an average of 4 per year (2001–2010) to 12 per year 
(2011–2020) (search carried out in Scopus using keywords activity or location 
and dairy in the title of the article).
Herd-based measures are useful for larger-scale decision-making, 
such as grazing management. But decisions made on the individual level, 
accounting for variability between and within individuals, can optimise both 
farm profitability and animal well-being. Here lies one of the greatest potential 
value propositions between traditional and technology-driven approaches to 
animal monitoring. Many commercially available sensors work by ‘learning’ the 
normal or routine patterns in the behaviour of individual animals within certain 
contexts and then use this information to detect variations from this pattern to 
predict periods of reduced or compromised health or welfare. This accounts for 
individual differences in both the way animals respond to their environment and 
the effects of genotype, phenotype, age, parity, liveweight or body condition 
score, when determining the type and severity of the event. Indeed, there is a 
growing interest in the ‘digital phenotype’ of animals (Cerri et al., 2021) that can 
only be unlocked through the access to libraries of individual animal data and 
the internet of things (IoT).
Activity incorporates the movement, posture or behaviour of an animal. 
Within the literature to date, the most reported application of activity monitoring 
in dairy systems is to detect oestrus or reproductive events objectively and 
remotely (Aungier et al., 2012; Beauchemin, 2018; Chanvallon et al., 2014; 
Chapa et al., 2020; Kamphuis et al., 2012). Reproductive success, particularly 
in a dairy context, is limited by the ability to accurately and timely detect 
oestrus to enable artificial insemination or natural joining. Traditionally, oestrus 
detection has relied on visual observation of mounting behaviour in cows 
which is limited due to the variable duration and intensity of oestrus in modern 
dairy cows and the impact on labour of increasing herd size. This was replaced 
with simple technologies, including tail strips which change colour when a cow 
is mounted by a conspecific; however, this still requires visual monitoring. Cows 
in oestrous have shown to have an increase in activity and/or a decrease in 
daily lying time (Mayo et al., 2019). In many cases, software algorithms can also 
suggest an optimal breeding time, where conception is more likely to occur. 
Over the years, activity has branched out to focus on other reproductive, health 
and feeding applications. It has been used to detect or predict calving (Rutten 
et al., 2017; Clark et al., 2015) and to detect, predict or avoid health events 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Application of technologies to monitor activity and location﻿
127
(Chapa et al., 2020; Smith et al., 2015), such as displaced abomasum (Talukder 
et al., 2015). Lying time can be a strong predictor of health events, where an 
increase has been linked to incidences of lameness and a decrease as an 
indicator of mastitis (Tucker et al., 2021). Some of these sensors also monitor 
and track rumination (the regurgitation of partially digested plant material 
from the rumen to enable the further breakdown of the cellulose components 
through chewing), feeding, drinking and social behaviour. Some studies have 
even highlighted the potential to use rumination and activity, through the 
development of a health score index, to identify cows with metabolic and 
digestive disorders, mastitis caused by E. coli and cows with severe cases of 
metritis (Stangaferro et al., 2016a,b,c).
Deviations from normal behaviour profiles are increasingly being used as 
a measure of negative welfare and to assess the impact of management and 
the environment on individual animals (Chapa et al., 2020). Such data can then 
be used objectively to ensure that layout and housing designs meet animal 
needs related to behaviour and welfare (Shepley et al., 2020). These sensors 
can also be used for early detection and intervention of production-related 
physiological challenges, including heat stress in dairy (Bar et al., 2019; Ramón-
Moragues et al., 2021) and feedlot cattle (Islam et al., 2020).
Despite most applications being on mature milking cows, there have been 
some recent studies of its usefulness in calves (Costa et al., 2021). This includes 
its application, with some degree of effectiveness, for early detection of neonatal 
calf diarrhoea (Lowe et al., 2019) as well as to either indicate (Duthie et al., 
2021), detect (Borghart et al., 2021) or evaluate recovery following treatment 
for bovine respiratory diseases (Cantor et al., 2022).
On the other hand, knowing an animal’s location within both indoor 
and outdoor farming systems has been used to understand cows’ use or 
preference of different areas, enrichment or bedding materials, feed or even 
social interactions (Frost et al., 1997). Location provides information on the time 
budget of an animal, which in turn can be used to inform health, welfare and 
management. For example, cows and heifers have different preferences for 
their environment at calving (indoors vs. on pasture) (Edwards et al., 2020), and 
when provided access to an outdoor open area, cows use it more, particularly 
during the night (Smid et al., 2020). By exploring the location, variables related 
to movement or activity can sometimes also be calculated. In robotic milking 
systems, location systems are also used to find a cow that must be fetched and 
manually herded to the robot, given her milking interval has exceeded a certain 
threshold. Location has also been used as a proxy for other things, for example, 
time spent in the feed alley as a proxy for feeding time. In more extensive 
production systems, knowing animal location can provide an understanding 
of the interaction between the animal and the environment and its grazing 
behaviour and enable more accurate herding for management purposes 


---

﻿Application of technologies to monitor activity and location
128
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
(Swain et al., 2011). Tracking animal movement can provide information on 
distances travelled, which in turn enables decision-making around nutritional 
requirements (McGavin et al., 2018). A recent review by Aquilani et al. (2022) 
also mentioned the potential use of location technologies to monitor the theft 
of animals.
2.2 Type of devices?
There are a wide range of technologies available for measuring and monitoring 
activity and location in livestock, with the most common approaches being 
the use of triaxial accelerometers (activity) and GPS (location). Broadly, these 
technologies can be classified into ‘on-animal’ and ‘off-animal’ monitoring 
devices.
2.2.1 On-animal devices
A recent review by Halachmi et al. (2019) showed that wearable technologies 
still dominate the market of sensors for livestock production. In cattle, the 
most common behaviours that are monitored are steps and rumination. These 
repetitive, rhythmic actions are easy to classify in the raw data derived from 
wearable sensors. Further, rumination is an essential behaviour that can be 
used as an early indicator of reduced health or welfare (Marchesini et al., 2018). 
Other ways of quantifying behaviours associated with jaw and head movement 
to detect rumination with a good level of precision include a noseband halter 
with an in-built pressure system (Steinmetz et al., 2020).
Activity is mainly determined through sensors placed on the cows’ 
ears, legs or neck that have embedded pedometers, activity meters or 
triaxial accelerometers. The majority of literature and commercially available 
technology is based on the use of accelerometers, predominantly triaxial 
accelerometers. These measure changes in acceleration and force that enable 
the determination of movement and orientation (Chapa et al., 2020). Simply, 
these can be used to measure the time an animal spends lying or standing, 
which can be indicative of pain or discomfort (Brown et al., 2015; Marti et al., 
2018; Theurer et al., 2012), reduced health (Borchers et al., 2016; Costa et al., 
2021) or good welfare (Chapa et al., 2020). In more complex logging intervals, 
accelerometers with on-board algorithms can provide information on an 
animal’s time budget such as rumination, eating and activity (Molfino et al., 
2017).
As discussed previously, in dairy systems, collar-based devices are 
routinely used to monitor oestrus and provide health alerts. This works well 
within these systems as animals are normally being monitored and handled 
twice daily (during milking) and therefore any issues with fit, battery or data 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Application of technologies to monitor activity and location﻿
129
logging can be easily identified and addressed then. When evaluating the 
extension into beef systems, the limitation of collar-based devices is the 
reduced handling of animals, the extensive nature of some of these systems 
(where animals might be several kilometres away from the farmer and go for 
weeks or months without direct contact with farm team) and the requirement 
for the fitting of the device to a growing animal. Here we see the value of ear 
tag devices, which are becoming increasingly available as technology allows 
for smaller-sized components at a cheaper price. The simpler the technology, 
the better in regard to battery life; therefore there is an emergence of studies 
evaluating the use of accelerometer-based ear tags for livestock monitoring 
(Bikker et al., 2014; Borchers et al., 2016; Costa et al., 2021; Krieger et al., 
2019; Pereira et al., 2018; Reiter et al., 2018; Islam et al., 2020). In addition to 
monitoring health and welfare, the data from these systems can be used to 
identify individual animal variations, which can enable the selection of more 
resilient phenotypes in the future (Islam et al., 2020). This may become essential 
as we face the challenges of a changing climate and the impact on extensive 
and outdoor systems. The advantage of such technology allows for simple 
fitting to a juvenile animal and the continuous monitoring of behaviour and 
activity through time. Future developments in battery life, data transfer (with 
the growth of LoRaWAN® networks) and on-board algorithms will enhance 
applications of this technology to revolutionise individual animal monitoring. 
Although most of these sensors are non-invasive, there still are boluses and 
implants available that can monitor some of these behaviours.
The location of animals is normally determined using GPS, low-frequency 
or ultra-wideband RFID, radar–radio signals or through triangulation with fixed 
placed routers/antennas/receivers (Wang et al., 2018; Vázquez Diosdado et al., 
2018; Halachmi et al., 2019). GPS is generally more viable for pasture-based and 
extensive systems, whereas triangulation is generally simpler and cheaper, and 
sometimes more accurate, and therefore better for indoor systems. Bluetooth 
Low Energy (BLE) provides a low-cost system for locating cows within a dairy 
barn (Bloch and Pastell, 2020).
Tracking of animal behaviour was historically used in wildlife research, with 
extension into grazing animal behaviour research (Swain et al., 2011). Swain 
et al. (2011) provide a detailed review of the history of GPS for animal tracking 
and its applications for livestock production and research, demonstrating 
an exponential rise in the past two decades in the use of GPS. However, this 
technology is limited by battery, data transmission capacity and cost. With a shift 
in focus to the IoT systems, integration of GPS with other simpler technologies 
such as Bluetooth can achieve similar outcomes in herd monitoring (Maroto-
Molina et al., 2019).
There are other forms of technology that incorporate GPS such as 
virtual fencing. Virtual fencing aims to replace fixed or physical fencing with 


---

﻿Application of technologies to monitor activity and location
130
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
animal-mounted devices that control animal movement and location through 
the delivery of cues or stimuli which the animal learns through associative 
learning. Conceptually speaking, virtual fencing works by training animals to 
associate non-visual stimuli (sounds, vibrations) with aversive stimuli (usually 
an electric pulse) to remain within or excluded from specific areas. There have 
been many approaches to developing virtual fencing systems over the past two 
decades (Anderson, 2007; Anderson et al., 2014) including the use of buried 
wires or lasers which trigger an electric pulse or aversive sound signal when 
an animal crosses a boundary. Most recently, research has focused on the use 
of pre-commercial neckbands (eShepherd, Agersens Melbourne Australia) for 
the control of beef and dairy cattle in extensive and intensive grazing scenarios. 
These animal-mounted neckbands use GPS to set a perimeter around an 
exclusion or inclusion area and deliver an audio cue to warn an animal when it 
is approaching a boundary. If the animal continues forward into the exclusion 
area, an aversive electric pulse is delivered, with the aim of training the animal 
to respond to the audio cue alone. The technology has been successfully used 
to contain (Campbell et al., 2017b), move (Campbell et al., 2017a) or exclude 
grazing beef cattle from riparian zones (Campbell et al., 2018). Further, dairy 
cattle can be trained to the technology (Colusso et al., 2020), and grazing dairy 
cattle can be contained in pasture allocations using virtual fencing (Lomax 
et al., 2019; Langworthy et al., 2021; Verdon et al., 2021). Animal location is 
central to the success of this technology; however, currently, the drift and error 
with GPS have implications for groups of cattle on highly controlled pasture 
allocations which can have implications for adequate feed provision and animal 
welfare. Furthermore, future integration of activity sensors, such as a triaxial 
accelerometer, would improve the understanding of the impact on cattle 
behaviour and therefore animal welfare (Lee et al., 2018). This integration is yet 
to be commercially successful, and delivering products that provide a complete 
package for on-animal monitoring, while overcoming the limitations of battery 
life and on-board data storage, is a key area of research and development.
As shown, to date, in the writing of this chapter, the key limitation to 
wearable GPS devices in commercial settings remains to be the issue of 
battery life. GPS devices require significant energy to enable communication 
with a satellite and the relay of information back to the device to pinpoint the 
animal’s relative location in space. This can take between seconds and minutes 
depending on the environment (e.g. buildings, tree cover) and the weather 
(cloud cover). Currently, there are no commercially available devices that 
operate on renewable energy (e.g. solar); therefore there is a requirement for 
the replacement of batteries at regular intervals that preclude the technology 
from being widely used at larger scales or in more extensive environments 
where animals are not handled often. As technology develops and solar 
batteries and cells become smaller, this challenge may be overcome. In the 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Application of technologies to monitor activity and location﻿
131
interim, there is a growing focus on novel approaches to monitoring animal 
location using off-animal devices.
2.2.2 Off-animal devices
Off-animal systems that use video or sensors (such as laser, LiDAR or RGB 
cameras) that are either fixed around the farm or mounted on the unmanned 
ground or aerial vehicles are an area of peak technological development 
in livestock agriculture (Tamas et al., 2019; Clark et al., 2014; Chen et al., 
2018). Applications of these sensors include animal tracking, identification, 
measurement/weighing and health recording, with the capacity to monitor 
individual animals continuously. For example, object gait tracking using 
Time of Flight sensors that create two-dimensional near-infrared images can 
be used to automate lameness detection in dairy cows (Gardenier et al., 
2018). Current limitations to deployment in extensive environments limit 
the use of indoor or fixed housing systems (dairy, pig production, poultry). 
Advanced machine learning using convoluted neural networking (CNN) 
means that the use of still images can be applied to cattle tracking and 
augmentation in more extensive environments (Qiao et al., 2020; Li et al., 
2021). Advancement in the technology underpinning imagery collected 
from satellites, manned aircraft and unmanned aircraft systems (UASs) is 
enabling high-resolution animal detection, even with commercial satellites 
(Wang et al., 2019). With the integration of machine learning techniques, 
automated detection and recognition at the species-specific level is going 
to be possible in the near future (Wang et al., 2019). From an economic point 
of view, these technologies could have a greater value proposition than 
on-animal devices, with the potential to cover large numbers of individuals 
in short periods of time without the need to handle animals. Technological 
developments will mean that off-animal sensors will be available at scale, 
where for example one camera could ‘monitor’ a large group of animals, 
which will reduce the cost below that of individual on-animal sensors. This 
will depend on the use or location of these off-animal systems. For example, 
farmers would only need one camera at the exit of a dairy shed to monitor 
the herd for lameness detection (Gardenier et al., 2018), given all cows will 
walk past it typically twice a day. Whereas they might need several cameras 
if monitoring feeding behaviour across different feeding areas or housing 
barns on one property, unless the camera is mounted on some type of 
ground or aerial vehicle.
Although off-animal devices offer a potentially greater value proposition, 
particularly from a cost perspective, fewer technologies currently available fall 
in this category in comparison to on-animal sensors, both for cattle as well as 
other livestock species (Aquilani et al., 2022).


---

﻿Application of technologies to monitor activity and location
132
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
2.3 Data transfer
As shown in Fig. 1, most of these systems transmit data from the sensor, 
through an antenna or receiver, to a central controller and then to a computer 
software or dashboard on a handheld device. The raw measurement would 
be equivalent to what is observed in the level I sensors in Rutten et al. (2013). 
These measurements typically need to be analysed through models, equations, 
algorithms and settings to produce valuable information or insight. This is 
typically achieved by comparing the individual observations with a baseline for 
that particular animal as well as with animals in either the same group or within 
the same farm. When deviations are observed, either absolute or relative, 
and a certain threshold is exceeded (again this is a configuration setting that 
determines the accuracy of these sensors – that can and should be adjusted in 
each installation) an alarm is triggered. Information is usually shown in counts 
(such as steps, posture, time, proportion, bouts, visits or proportion of time doing 
a particular activity) or as an index (usually proprietary with little understanding 
of what lies behind it). Farmers can also typically create a series of reports and 
graphs that display this information. This insight would be equivalent to what 
is observed in the level II sensors in Rutten et al. (2013). The farmer then needs 
to attend to this animal or animals in order to correctly determine the type of 
intervention required.
2.4 Availability of technology
The marketplace of cattle monitoring technologies is very complex. Often 
products are the same but are provided to farmers under different brand names 
dependent on the distributor or global location (Stachowicz and Umstatter, 
2020). Some products have a spectrum of optional functionalities, and each 
technology tends to have its own software and two-way transfer of data between 
different brands is not a given (may occur automatically, manually or not at all).
Figure 1 TechKISS Topic: Activity Meters, the smart parts (Harris Park Group, 2019).


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Application of technologies to monitor activity and location﻿
133
The TechKISS project (Harris Park Group, 2019) was supported by the NSW 
Dairy Industry Fund (NSW Department of Primary Industries, NSW, Australia) 
and explored how dairy farmers were adopting technologies that assisted with 
day-to-day animal health and management tasks. The project aimed to identify 
and share the key things that led to success – how farms achieve the outcomes 
they want. The target technologies were electronic cow ID, in-line milk metering 
and analysis, automatic drafting, automatic feeding systems, activity meters 
and the relevant linking software. The first objective of the TechKISS project was 
to conduct a desktop audit of these target technologies in consultation with 
major equipment providers to create the TechMatrix. This is a list of products 
available in Australia with an outline of the main characteristics of each. It is 
presented in the same format as the EU 4D4F TechWarehouse (Innovation for 
Agriculture, 2019). The TechMatrix (Harris Park Group, 2019) included about 80 
products from 20 manufacturers. Looking at activity meters alone, there were 
13 companies that offered 17 products. This example related to technologies 
available in Australia is expected to be very similar to what could be seen in 
other markets or even within other technologies currently available. The 4D4F 
TechWarehouse (Innovation for Agriculture, 2019) had 17 companies offering 
28 heat detection systems and 11 companies offering 11 location systems.
In Table 1 we have summarised some of the key commercially available 
systems for monitoring cattle activity and/or location and their applications for 
farmers. More detailed systematic reviews have been conducted (Stygar et al., 
2021; Stachowicz and Umstatter, 2020, 2021) demonstrating the wide range 
of technologies available globally for use in livestock monitoring. Additionally, 
Table 1 highlights a lack of robust scientific validation of technologies and 
their applications. A review by Stygar et al. (2021) highlighted that a greater 
proportion of technologies that included an accelerometer (typical of on-animal 
activity-type sensors) had been validated, in comparison to cameras, load cells 
or other sensors (typical of off-animal type sensors). Indeed, Stygar et al. (2021) 
found that only 30% of accelerometer-based sensors available on the market 
had validation records, and only 18% of all currently retailed sensors had been 
externally validated. Validation should be conducted independently of the 
company developing the technology. In most cases, this occurs in research 
or commercial settings (Pereira et al., 2021), with sensitivity and specificity 
impacted by multiple factors, the main one being the definition of the golden 
standard. For example, when wanting to identify oestrus in dairy cattle, the 
measurements are usually compared against visual observations of cattle 
standing to be mounted, but they can also be compared against the outcome of 
ultrasound technology or from monitoring of hormonal profile in either blood 
or milk. All of these will have a different impact on the sensitivity and specificity 
of the technology. Other factors include the number of test animals, adequate 
placement of sensor (ensuring it is properly fit/installed but also assigned to 


---

﻿Application of technologies to monitor activity and location
134
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Table 1 Commercially available wearable activity and location technologies and their applications for farmers
Technology
Sensor capabilities
Commercial applications
Target animal
Citations 
Moovement1 GPS 
GPS, LoRa communication, 
NFC (rather than RFID) 
tag for data exchange and 
accelerometer in an ear tag
Tracking cattle location
Dairy/beef
NA
Moovement1 Bluetooth 
Bluetooth, LoRa 
communication ear tag
Monitor cattle activity/ location by cattle 
check-in at water or feed points or other 
points of interest
Dairy/beef
NA
CowManager/Sensoor
Accelerometer ear tag 
mounted sensor
Monitor cattle movement including 
feeding, rumination, rest and activity. 
Oestrus detection, herd health and 
nutrition
Dairy 
Bikker et al. (2014), 
Borchers et al. (2016), 
Pereira et al. (2018), 
Wolfger et al. (2015), 
Zambelis et al. (2019)
Allflex SensehubTM, 3(formerly 
Heatime HR LD by SCR)
Accelerometer ear or neck tag
Monitor rumination, eating and activity. 
Commercial oestrus and health alerts for 
dairy and beef herds; non-commercial 
heat stress monitoring in feedlot cattle
Dairy, beef
Islam et al. (2020, 2021a), 
Merenda et al. (2019, 
2020)
SmaXtec4 
pH meter and/or 
accelerometer in a rumen 
bolus
Monitor feeding, drinking and 
rumination activity for detection of 
health and metabolic conditions, oestrus 
heat stress and calving; pH monitoring 
allows for early detection of ruminal 
acidosis and ration optimisation
Dairy
Klevenhusen et al. (2014)
Smartbow5 
Accelerometer ear tag
Monitor rumination behaviour for 
detection of health and oestrus 
Dairy
Borchers et al. (2016), 
Reiter et al. (2018)


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Application of technologies to monitor activity and location﻿
135
MooMonitor6
Accelerometer collar
Monitor rumination, feeding, activity and 
rest behaviour; oestrus detection and 
health monitoring
Dairy
Werner et al. (2019), 
Moore et al. (2021)
Ceres Tag7
GPS and accelerometer 
in an ear tag with satellite 
connectivity
Activity and location monitoring; 
mortality and high activity alerts for 
remote cattle monitoring; cattle theft; 
data and software integration
Beef
NA
1https://www​.moovement​.com​.au​/products
2https://www​.cowmanager​.com
3https://www​.allflex​.global​/na​/product​_cat​/livestock​-monitoring/
4https://smaxtec​.com
5https://www​.smartbow​.com
6https://www​.dairymaster​.com​/products​/moomonitor/
7https://www​.cerestag​.com/


---

﻿Application of technologies to monitor activity and location
136
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
the right animal in the herd management software), appropriate recording/
observation of behaviour of interest, settings and thresholds in the software, 
cow/farm or management-related factors and farmer interpretation of alerts 
(Rutten et al., 2013; Elischer et al., 2013; Hendriks et al., 2020). Therefore, there 
is a critical need for technologies to be validated by trusted external research 
partners, on different animals, herds and settings to ensure their potential 
application.
Furthermore, not all sensors are available in every country, but with well over 
100 sensors available for livestock monitoring available commercially (Stygar 
et al., 2021), it is evident that purchasing decisions can be extremely challenging 
for farmers. This further raises the need for data integration and consultancy to 
enable efficient selection for on-farm purposes, which may address issues with 
adoption and uptake. In order for value to be generated from the adoption of 
technology, it is critical that raw measurements of variables are transformed 
into relevant information and insights for farmers. If this does not occur, farmers 
are usually left with a huge amount of data that becomes overwhelming and 
farmers stop utilising the system, causing a lower level of satisfaction with the 
technology. It is therefore not surprising that farmers express a higher degree 
of satisfaction with automation technologies, such as cup removers or drafting 
systems, in comparison to data-capturing technologies given the former are 
less operator-dependent, whereas the latter relies on the interpretation of data 
and decisions to be made by the farmer (Dela Rue et al., 2020).
3 Adoption of activity and location technologies
In general adoption has lagged behind the development of most technologies 
currently available. It is evident that this could be linked to farmer perception 
of value, with clear limitations to data processing, the integration between 
different technologies and the presentation of results effectively to enable 
decision-making (Shalloo et al., 2018; Borchers and Bewley, 2015). Factors 
such as uncertainty, lack of understanding of available options, observation 
of what peers are or are not doing, technology’s capabilities and reliability, 
cost, unclear value proposition, ease of use, skills, timing, integration to other 
farm technologies and management practices, and local service and support 
explain to some degree the lower levels of adoption observed across many 
technologies (Steeneveld et al., 2017; Eastwood and Renwick, 2020; Borchers 
and Bewley, 2015; Eckelkamp, 2019; Jago et al., 2013; Lovarelli et al., 2020).
Adoption curves vary for different technologies and across dairy-producing 
regions, though generally adoption of sensors on-farm is low (Rutten et al., 
2018). In a 2013 survey by Borchers and Bewley (2015) that included responses 
from 109 farmers across the US, 21% of them had technologies that detected 
standing oestrus, and 8.3% either animal position and location or lying and 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Application of technologies to monitor activity and location﻿
137
standing behaviour technologies. In that same survey standing oestrus and 
cow activity were rated within the most useful parameters, whereas animal 
position and location were rated among the least useful. In a 2014 survey 
of reproduction management on Canadian dairy farms, the adoption of 
automated oestrus detection systems represented 28% of herds, but this figure 
varied according to the region and housing system (Cerri et al., 2021; Denis-
Robichaud et al., 2016). In an Australian survey conducted in 2014 (Beggs 
et al., 2015) assessing relationships between herd size and known or proposed 
risk factors for adverse animal welfare outcomes, larger herd sizes were more 
likely to use pedometers or activity meters. This contradicted the findings of a 
later survey conducted in 2015 evaluating current and intended technology 
investments on almost 200 Australian dairy farms (Gargiulo et al., 2018), which 
showed that although in general larger farms adopted more technology, farm 
size had no impact on the adoption of automatic oestrus detection systems 
(average 7% of surveyed farms). This last survey also demonstrated that there 
were no significant differences between either farm sizes or roles in the dairy 
industry (farmer or service provider) on perception towards future adoption of 
this same technology. That same survey indicated there was general optimism 
as to the future role of technology on-farm, with almost 80% of farmers expected 
an increasing adoption of automatic oestrus detection systems, which actually 
made it the technology with the highest expected adoption (followed by 
automatic sorting gates and automated mastitis detection tools with a 75% and 
66% expected adoption, respectively). In 2018, the TechKISS project (Harris 
Park Group, 2019) aimed to understand on-farm adoption and adaptation of 
different target technologies. Twenty-six percent of farms surveyed (gathered 
through 102 responses to a survey and 39 individual interviews) used activity 
meters, particularly larger farms (13% of farms with less than 300 cows, 39% 
of farms with 301–700 cows and 83% of farms with more than 701 cows). 
These were mostly installed over the previous 2 years, were predominantly 
accelerometer-based collars, purchased with the aim of simplifying and 
improving oestrus detection as well as providing cow health alerts. Satisfaction 
with this technology was high, with most responders agreeing with ‘accurately 
identifies cows’, ‘does everything we want’ and ‘made a significant difference to 
farm business’. Rutten et al. (2018) evaluated adoption by modelling investment 
decisions and net present value (NPV). Perceived value is impacted by the rate 
of technological progress; thus uncertainty in future sensor performance and 
the availability of support in decision-making were highlighted as important 
drivers in the decision to invest in sensor technology now or in the future 
(Rutten et al., 2018).
Another consideration is that the adoption of most of these technologies 
is scalable, which means farmers can decide to purchase less of them at the 
beginning, only for some animals, and go on to purchase more later on as they 


---

﻿Application of technologies to monitor activity and location
138
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
gain confidence or see the benefit in it. This means that they can choose to use 
them on certain animals during a period of time (activity meters, for example, to 
detect oestrus on cows, and once pregnancy is confirmed they can then move 
the sensor onto another animal; or use it on the same animal until it is culled or 
dies). Some of these technologies offer multiple functionalities that in time can 
either be turned on or off or added through hardware and software upgrades.
While it is generally accepted that precision technologies for monitoring 
livestock will improve farm efficiency and productivity, detailed studies on 
the economic sustainability of technology adoption are yet to be conducted. 
Lovarelli et al. (2020) highlight the need for Life Cycle Assessment (LCA), Life 
Cycle Cost (LCC) and Social Life Cycle Assessment (SLCA) methods which 
would contribute to policy approaches that may incentivise and improve the 
ease of adoption.
4 Integration of technology into the farm system and 
industry
There is a vast amount of data collected from monitoring technologies; however, 
utilisation of this data is sub-optimal, given the limitation of methods and systems 
for data integration and processing (Stygar et al., 2021). Most research to date 
has focused on individual technologies that in most cases measure one or only 
a few variables and not on integration with other technologies, the farming 
system itself or the value it might bring to the whole supply chain. However, the 
integration of activity and location sensors with other on-farm sensors would 
improve the accuracy of predictions of certain events. For example, activity 
has effectively been used in combination with the expected calving date to 
predict the start of calving (Rutten et al., 2017). In another study, lameness was 
detected with a high level of accuracy when the output of a neck-mounted 
accelerometer that gathered behavioural metrics was combined with parity, 
days in milk, milk production and liveweight (Borghart et al., 2021). A recent 
review by Cerri et al. (2021) also highlighted that combining measurements 
within one system is potentially a better alternative rather than combining 
measurements from different sensors.
Future progress on the usefulness of sensor technologies will be based 
on their integration in decision support software that brings together data 
produced or captured by different devices and sensors and is coupled with a 
powerful data analytics tool. This will allow farmers to make better use of data to 
improve on-farm decisions, leading to enhanced productivity and profitability. 
The integration of data on animal performance and behaviour with other 
on-farm data such as feed quality or environmental factors is possible through 
the use of the internet of thing (IoT) solutions using cloud-based data exchange 
(Michie et al., 2020). Michie et al. (2020) demonstrated the impact that decision 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Application of technologies to monitor activity and location﻿
139
support tools can have on operational efficiency in dairy systems by integrating 
data using cloud-based systems to significantly improve oestrus and disease 
detection and feed efficiency. By combining data from milk conductivity meters 
with collar-derived rumination and feeding behaviour, detection of mastitis 
was significantly improved, with 90% of cases detected as effectively as close 
clinical observations (Michie et al., 2020). Borghart et  al. (2021) facilitated 
early lameness detection by scoring cows as being either sound (locomotion 
score 1) or unsound (locomotion scores 2 to 5) by combining data from an 
accelerometer with other production and animal data.
There are also a lot of potential opportunities to integrate data from 
different farms to gain a better understanding of variability within and across 
farms. This could enable not only benchmarking between farms but also the 
development of decision support systems that integrate different data from 
different farms and, through statistical analysis and models, enable a better 
understanding of drivers of system performance but also help farmers optimise 
certain parameters on-farm. This has recently been shown to be possible and 
effective and well-received by farmers, with data generated from multiple 
commercial farms operating robotic milking systems and the development of a 
novel decision support system (Gargiulo et al., 2022).
Anecdotally, farmers have highlighted the need for greater awareness 
across the whole industry and supply chain of the potential applications 
and challenges associated with these technologies. Engagement of service 
providers and farm consultants with the target technologies appears to be 
relatively low. Although most believe technology is the way to go, they find 
it difficult to access data from herd management software, as they are faced 
with multiple software packages and versions, each requiring a different 
approach. Furthermore, obtaining reliable, insightful and practical data that 
farmers can act upon with a low level of false negatives and false positives (high 
specificity and sensitivity) is key for farmers to continue using and relying on 
the technology as a tool to enable better decision-making on-farm. This limits 
their use of data to provide advice. To date, no one appears to be leading a 
commercial opportunity to provide independent advice about either selection, 
investment or management of technology or data on-farm.
5 Future trends in research and development
Further development of all these technologies continues and is still warranted, 
particularly in the areas of size, durability, longevity and data transfer (Costa 
et al., 2021; Rutten et al., 2013). Most importantly is the development of 
advanced data analytics and the continuous refinement of algorithms that 
lead to faster and more accurate prediction of biologically relevant events 
(Eckelkamp, 2019). Machine learning techniques can identify patterns in data 


---

﻿Application of technologies to monitor activity and location
140
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
that the human eye and brain cannot easily or timely recognise. This has led to 
the emergence of a vastly multi-disciplinary approach to agriculture in the past 
decade, increasingly integrating engineering, computer and data scientists.
Additionally, off-animal monitoring through commercial satellite or sensors 
mounted on unmanned ground or aerial vehicles (UAV) offer the potential to 
integrate the measurement of non-animal variables on-farm such as pasture 
condition (Tamas et al., 2019) to provide a whole-systems approach to livestock 
monitoring. Other on-farm management tasks such as herding animals to 
the dairy (Clark et al., 2014) or identifying and spraying weeds and fertilising 
paddocks (Islam et al., 2021b) can be incorporated. Other technologies such 
as wearable or implantable biosensors that provide detailed information on 
an animal’s physiological state are also expected to be further developed and 
adopted on-farm (Neethirajan, 2017).
Farmers will continue to adopt sensors, robotics and automation that will 
replace or enhance many of the management skills, tasks and decisions on-farm 
(Britt et al., 2018). This will also impact the type and nature of work done by farm 
consultants and service providers that will have to adapt their service offering 
and business model to remain relevant. Additionally, we should expect to see a 
shift in the type and application of technology, some of which are currently being 
observed already. For example, from on-animal to off-animal sensors; from the 
use on milking cows to include calves, heifers and dry cows; from sensors that 
measure one single variable to those that measure – and integrate – multiple 
variables; from measuring variables to suggesting or implementing changes 
or interventions autonomously wherever possible (with boundaries defined 
by the farm manager); from stand-alone technology to integrated technology; 
from monitoring cows primarily during or around milking to monitoring cows 
24/7; from detecting events to predicting events to preventing events; and 
from monitoring or optimising production traits to monitoring and tracking 
environmental and animal welfare traits. Many of these things are strongly 
aligned with the four levels of sensors as described by Rutten et al. (2013).
Most importantly, growing demand from consumers for transparency and 
provenance in their food sources continues to drive technological adoption 
across the livestock production industries to enable objective, quantifiable 
best practices. For this to be an effective tool we need to see improvements in 
data flowing from the farm to the consumer through the whole supply chain, 
incorporating social research to meet the needs of consumers. This in turn can 
lead to more profitable and sustainable production systems in the future.
6 Conclusions
Monitoring animal location and activity provides important information to 
both producers and consumers as to the productivity, health and welfare 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Application of technologies to monitor activity and location﻿
141
of livestock under various production environments. The vast range of 
technologies available is becoming more affordable and accurate as 
technology exponentially improves. This will drive adoption on-farm, which 
will enable systems for early detection and intervention to prevent disease, 
make timely management decisions and benchmark animal welfare on-farm. 
The use of all these technologies also has the potential to improve farmer well-
being by reducing time spent on repetitive tasks and providing opportunities 
for innovation and diversification that will increase efficiency and profitability. 
There are risks with rapid technological developments, however, as with 
increasing amounts of data available, the requirement for more efficient 
data processing and packaging to enable targeted decision-making is 
essential. Yet there is still work to be done in the validation, integration 
and cost-benefit or value proposition of many of these technologies. The 
accelerated development and adoption of these technologies also present 
opportunities for the emergence of new employment opportunities in data 
translation consultancy. The rise of off-animal sensing technologies presents 
the greatest potential for animal monitoring, as this will preclude the need 
for individualised devices. In turn, this can improve the environmental impact 
of farming systems, while making technology more accessible to producers 
across all regions of the world.
7 References
Anderson, D. M. (2007). Virtual fencing – past, present and future. Rangeland Journal 
29(1): 65–78.
Anderson, D. M., Estell, R. E., Holechek, J. L., Ivey, S. and Smith, G. B. (2014). Virtual herding 
for flexible livestock management – a review. Rangeland Journal 36(3): 205–221.
Aquilani, C., Confessore, A., Bozzi, R., Sirtori, F. and Pugliese, C. (2022). Review: precision 
livestock farming technologies in pasture-based livestock systems. Animal 16(1): 
100429.
Aungier, S. P. M., Roche, J. F., Sheehy, M. and Crowe, M. A. (2012). Effects of management 
and health on the use of activity monitoring for estrus detection in dairy cows. 
Journal of Dairy Science 95(5): 2452–2466.
Bar, D., Kaim, M., Flamenbaum, I., Hanochi, B. and Toaff-Rosenstein, R. L. (2019). Technical 
note: accelerometer-based recording of heavy breathing in lactating and dry cows 
as an automated measure of heat load. Journal of Dairy Science 102(4): 3480–3486.
Beauchemin, K. A. (2018). Invited review: current perspectives on eating and rumination 
activity in dairy cows. Journal of Dairy Science 101(6): 4762–4784.
Beggs, D. S., Fisher, A. D., Jongman, E. C. and Hemsworth, P. E. (2015). A survey of 
Australian dairy farmers to investigate animal welfare risks associated with increasing 
scale of production. Journal of Dairy Science 98(8): 5330–5338.
Berckmans, D. (2017). General introduction to precision livestock farming. Animal 
Frontiers 7(1): 6–11.
Bewley, J. M. and Russell, A. (2010). Reasons for slow adoption rates of precision dairy 
farming technologies: evidence from a producer survey. In: Proceedings of the 


---

﻿Application of technologies to monitor activity and location
142
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
first North American conference on precision dairy management, Toronto, Canada, 
2–5 March 2010, pp. 30–31. Available at http://precisiondairy​.com​/proceedings​/
s1bewley​.pdf (accessed 24 May 2022).
Bikker, J. P., van Laar, H., Rump, P., Doorenbos, J., van Meurs, K., Griffioen, G. M. and 
Dijkstra, J. (2014). Technical note: evaluation of an ear-attached movement sensor 
to record cow feeding behavior and activity. Journal of Dairy Science 97(5): 
2974–2979.
Bloch, V. and Pastell, M. (2020). Monitoring of cow location in a barn by an open-source, 
low-cost, low-energy bluetooth tag system. Sensors (Basel, Switzerland) 20(14): 
3841.
Borchers, M. R. and Bewley, J. M. (2015). An assessment of producer precision dairy 
farming technology use, prepurchase considerations, and usefulness. Journal of 
Dairy Science 98(6): 4198–4205. DOI: 10.3168/jds.2014-8963.
Borchers, M. R., Chang, Y. M., Tsai, I. C., Wadsworth, B. A. and Bewley, J. M. (2016). A 
validation of technologies monitoring dairy cow feeding, ruminating, and lying 
behaviors. Journal of Dairy Science 99(9): 7458–7466.
Borghart, G. M., O’Grady, L. E. and Somers, J. R. (2021). Prediction of lameness using 
automatically recorded activity, behavior and production data in post-parturient 
Irish dairy cows. Irish Veterinary Journal 74(1): 4.
Britt, J. H., Cushman, R. A., Dechow, C. D., Dobson, H., Humblot, P., Hutjens, M. F., Jones, 
G. A., Ruegg, P. S., Sheldon, I. M. and Stevenson, J. S. (2018). Invited review: learning 
from the future—a vision for dairy farms and cows in 2067. Journal of Dairy Science 
101(5): 3722–3741.
Brown, A. C., Powell, J. G., Kegley, E. B., Gadberry, M. S., Reynolds, J. L., Hughes, H. D., 
Carroll, J. A., Burdick Sanchez, N. C., Thaxton, Y. V., Backes, E. A. and Richeson, J. 
T. (2015). Effect of castration timing and oral meloxicam administration on growth 
performance, inflammation, behavior, and carcass quality of beef calves. Journal of 
Animal Science 93(5): 2460–2470.
Campbell, D. L. M., Haynes, S. J., Lea, J. M., Farrer, W. J. and Lee, C. (2018). Temporary 
exclusion of cattle from a riparian zone using virtual fencing technology. Animals 
9(1): 5.
Campbell, D. L. M., Lea, J. M., Farrer, W. J., Haynes, S. J. and Lee, C. (2017a). Tech-savvy 
beef cattle? How heifers respond to moving virtual fence lines. Animals 7(9): 72.
Campbell, D. L. M., Lea, J. M., Haynes, S. J., Farrer, W. J., Leigh-Lancaster, C. J. and 
Lee, C. (2017b). Virtual fencing of cattle using an automated collar in a feed 
attractant trial. Applied Animal Behaviour Science 200: 71–77. DOI: 10.1016/j.
applanim.2017.12.002.
Cantor, M. C., Renaud, D. L., Neave, H. W. and Costa, J. H. C. (2022). Feeding behavior 
and activity levels are associated with recovery status in dairy calves treated with 
antimicrobials for Bovine Respiratory Disease. Scientific Reports (Nature Publisher 
Group) 12(1): 4854.
Cerri, R. L. A., Burnett, T. A., Madureira, A. M. L., Silper, B. F., Denis-Robichaud, J., LeBlanc, 
S., Cooke, R. F. and Vasconcelos, J. L. M. (2021). Symposium review: linking activity-
sensor data and physiology to improve dairy cow fertility. Journal of Dairy Science 
104(1): 1220–1231.
Chanvallon, A., Coyral-Castel, S., Gatien, J., Lamy, J. M., Ribaud, D., Allain, C., Clément, 
P. and Salvetti, P. (2014). Comparison of three devices for the automated detection 
of estrus in dairy cows. Theriogenology 82(5): 734–741.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Application of technologies to monitor activity and location﻿
143
Chapa, J. M., Maschat, K., Iwersen, M., Baumgartner, J. and Drillich, M. (2020). 
Accelerometer systems as tools for health and welfare assessment in cattle and pigs 
– a review. Behavioural Processes 181: 104262.
Chen, Y., He, D. and Song, H. (2018). Automatic monitoring method of cow ruminant 
behavior based on spatio-temporal context learning. International Journal of 
Agricultural and Biological Engineering 11(4): 179–185.
Clark, C. E. F., Garcia, S. C., Kerrisk, K. L., Underwood, J. P., Nieto, J. I., Calleija, M. S., 
Sukkarieh, S., Cronin, G. M. (2014). Herding cows with a robot: the behavioral 
response of dairy cows to an unmanned ground vehicle. 2014 ADSA-ASAS-CSAS 
Joint Annual Meeting, USA.
Clark, C. E. F., Lyons, N. A., Millapan, L., Talukder, S., Cronin, G. M., Kerrisk, K. L. and Garcia, 
S. C. (2015). Rumination and activity levels as predictors of calving for dairy cows. 
Animal 9(4): 691–695.
Colusso, P. I., Clark, C. E. F. and Lomax, S. (2020). Should dairy cattle be trained to a virtual 
fence system as individuals or in groups? Animals 10(10): 1767.
Costa, J. H. C., Cantor, M. C. and Neave, H. W. (2021). Symposium review: precision 
technologies for dairy calves and management applications. Journal of Dairy 
Science 104(1): 1203–1219.
Dairy Australia (2020). Dairy Australia. In: Focus 2020. The Australian Dairy Industry. Dairy 
Australia Limited, 2020, Victoria.
de Koning, K. (2011). Automatic milking: common practice on over 10,000 dairy farms 
worldwide. Dairy Research Foundation Symposium 2011. The University of Sydney, 
Camden, Australia, 14–31.
Dela Rue, B. T., Eastwood, C. R., Edwards, J. P. and Cuthbert, S. (2020). New Zealand dairy 
farmers preference investments in automation technology over decision-support 
technology. Animal Production Science 60(1): 133–137.
Denis-Robichaud, J., Cerri, R. L. A., Jones-Bitton, A. and LeBlanc, S. J. (2016). Survey 
of reproduction management on Canadian dairy farms. Journal of Dairy Science 
99(11): 9339–9351.
Duthie, C. A., Bowen, J. M., Bell, D. J., Miller, G. A., Mason, C. and Haskell, M. J. (2021). 
Feeding behaviour and activity as early indicators of disease in pre-weaned dairy 
calves. Animal 15(3): 100150.
Eastwood, C. R., Chapman, D. F. and Paine, M. S. (2012). Networks of practice for 
co-construction of agricultural decision support systems: case studies of precision 
dairy farms in Australia. Agricultural Systems 108: 10–18.
Eastwood, C. R., Jago, J. G., Edwards, J. P. and Burke, J. K. (2016). Getting the most out of 
advanced farm management technologies: roles of technology suppliers and dairy 
industry organisations in supporting precision dairy farmers. Animal Production 
Science 56(10): 1752–1760.
Eastwood, C. R. and Renwick, A. (2020). Innovation uncertainty impacts the adoption of 
smarter farming approaches. Frontiers in Sustainable Food Systems 4. Available at: 
https://www​.frontiersin​.org​/articles​/10​.3389​/fsufs​.2020​.00024​/full.
Eckelkamp, E. A. (2019). Invited review: current state of wearable precision dairy 
technologies in disease detection. Applied Animal Science 35(2): 209–220.
Edwards, E. M., Krawczel, P. D., Dann, H. M., Schneider, L. G., Whitlock, B. and Proudfoot, K. 
L. (2020). Calving location preference and changes in lying and exploratory behavior 
of preparturient dairy cattle with access to pasture. Journal of Dairy Science 103(6): 
5455–5465.


---

﻿Application of technologies to monitor activity and location
144
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Elischer, M. F., Arceo, M. E., Karcher, E. L. and Siegford, J. M. (2013). Validating the accuracy 
of activity and rumination monitor data from dairy cows housed in a pasture-based 
automatic milking system. Journal of Dairy Science 96(10): 6412–6422.
Frost, A. R., Schofield, C. P., Beulah, S. A., Mottram, T. T., Lines, J. A. and Wathes, C. M. 
(1997). A review of livestock monitoring and the need for integrated systems. 
Computers and Electronics in Agriculture 17(2): 139–159.
Gardenier, J. S., Underwood, J. P. and Clark, C. E. F. (2018). Object detection for cattle gait 
tracking. 2018 IEEE International Conference on Robotics and Automation (ICRA), 
pp. 2206–2213.
Gargiulo, J. I., Eastwood, C. R., Garcia, S. C. and Lyons, N. A. (2018). Dairy farmers with 
larger herd sizes adopt more precision dairy technologies. Journal of Dairy Science 
101(6): 5466–5473.
Gargiulo, J. I., Lyons, N. A., Clark, C. E. F. and Garcia, S. C. (2022). The AMS integrated 
management model: a decision-support system for automatic milking systems. 
Computers and Electronics in Agriculture 196: 106904.
Halachmi, I., Guarino, M., Bewley, J. and Pastell, M. (2019). Smart animal agriculture: 
application of real-time sensors to improve animal well-being and production. In: 
Lewin H. A. and Roberts R. M. (Eds) Annual Review of Animal Biosciences, Vol. 7, pp. 
403–425. Available at: https://www​.annualreviews​.org​/doi​/abs​/10​.1146​/annurev​
-animal​-020518​-114851​?journalCode​=animal.
Harris Park Group (2019). TechKISS topic: activity meters. Available at: https://www​
.harrisparkgroup​.com​.au​/wp​-content​/uploads​/2019​/12​/TechKISS​-Topic​-Activity​
-Meters​-2019​.pdf (accessed 30 March 2021).
Hendriks, S. J., Phyn, C. V. C., Huzzey, J. M., Mueller, K. R., Turner, S. A., Donaghy, D. J. and 
Roche, J. R. (2020). Graduate student literature review: evaluating the appropriate 
use of wearable accelerometers in research to monitor lying behaviors of dairy 
cows. Journal of Dairy Science 103(12): 12140–12157.
Innovation for Agriculture (2019). 4D4F technology warehouse. Available at: https://www​
.4d4f​.eu​/content​/technology​-warehouse (accessed 24 May 2022).
Islam, M. A., Lomax, S., Doughty, A. K., Islam, M. R. and Clark, C. E. F. (2020). Automated 
monitoring of panting for feedlot cattle: sensor system accuracy and individual 
variability. Animals 10(9): 1518.
Islam, M. A., Lomax, S., Doughty, A. K., Islam, M. R. and Clark, C. E. F. (2021a). Timing 
of eating during transition impacts feedlot cattle diet and liveweight gain. Animal 
15(3): 100137.
Islam, N. M. M., Rashid, M. M., Pasandideh, F., Ray, B., Moore, S. and Kadel, R. (2021b). A 
review of applications and communication technologies for internet of things (IoT) 
and unmanned aerial vehicle (UAV) based sustainable smart farming. Sustainability 
13(4): 1821.
Jago, J., Eastwood, C., Kerrisk, K. and Yule, I. (2013). Precision dairy farming in Australasia: 
adoption, risks and opportunities. Animal Production Science 53(9): 907–916.
Kamphuis, C., DelaRue, B., Burke, C. R. and Jago, J. (2012). Field evaluation of 2 collar-
mounted activity meters for detecting cows in estrus on a large pasture-grazed dairy 
farm. Journal of Dairy Science 95(6): 3045–3056.
Klevenhusen, F., Pourazad, P., Wetzels, S. U., Qumar, M., Khol-Parisini, A. and Zebeli, Q. 
(2014). Technical note: evaluation of a real-time wireless pH measurement system 
relative to intraruminal differences of digesta in dairy cattle. Journal of Animal 
Science 92(12): 5635–5639.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Application of technologies to monitor activity and location﻿
145
Krieger, S., Oczak, M., Lidauer, L., Berger, A., Kickinger, F., Öhlschuster, M., Auer, W., 
Drillich, M. and Iwersen, M. (2019). An ear-attached accelerometer as an on-farm 
device to predict the onset of calving in dairy cows. Biosystems Engineering 184: 
190–199.
Langworthy, A. D., Verdon, M., Freeman, M. J., Corkrey, R., Hills, J. L. and Rawnsley, R. 
P. (2021). Virtual fencing technology to intensively graze lactating dairy cattle I: 
technology efficacy and pasture utilization. Journal of Dairy Science 104(6): 7071–
7083. DOI: 10.3168/jds.2020-19796.
Lazzarini, B., Baudracco, J., Tuñon, G., Gastaldi, L., Lyons, N., Quattrochi, H. and Lopez-
Villalobos, N. (2019). Review: milk production from dairy cows in Argentina: current 
state and perspectives for the future. Applied Animal Science 35(4): 426–432.
Lee, C., Colditz, I. G. and Campbell, D. L. M. (2018). A framework to assess the impact of 
new animal management technologies on welfare: a case study of virtual fencing. 
Frontiers in Veterinary Science 5: 187.
Li, G., Huang, Y., Chen, Z., Chesser, G. D., Purswell, J. L., Linhoss, J. and Zhao, Y. (2021). 
Practices and applications of convolutional neural network-based computer vision 
systems in animal farming: a review. Sensors 21(4): 1492.
Livestock Improvement Corporation Limited and DairyNZ Limited (2020). New Zealand 
dairy statistics 2019–20. Available at: https://www​.dairynz​.co​.nz​/media​/5794073​/nz​
-dairy​-statistics​-2019​-20​-dnz​.pdf.
Lomax, S., Colusso, P. and Clark, C. E. F. (2019). Does virtual fencing work for grazing dairy 
cattle? Animals 9(7): 429.
Lovarelli, D., Bacenetti, J. and Guarino, M. (2020). A review on dairy cattle farming: is 
precision livestock farming the compromise for an environmental, economic and 
social sustainable production? Journal of Cleaner Production 262: 121409.
Lowe, G. L., Sutherland, M. A., Waas, J. R., Schaefer, A. L., Cox, N. R. and Stewart, M. (2019). 
Physiological and behavioral responses as indicators for early disease detection in 
dairy calves. Journal of Dairy Science 102(6): 5389–5402.
Marchesini, G., Mottaran, D., Contiero, B., Schiavon, E., Segato, S., Garbin, E., Tenti, S. 
and Andrighetto, I. (2018). Use of rumination and activity data as health status 
and performance indicators in beef cattle during the early fattening period. The 
Veterinary Journal 231: 41–47.
Maroto-Molina, F., Navarro-García, J., Príncipe-Aguirre, K., Gómez-Maqueda, I., Guerrero-
Ginel, J. E., Garrido-Varo, A. and Pérez-Marín, D. C. (2019). A low-cost IoT-based 
system to monitor the location of a whole herd. Sensors (Basel, Switzerland) 19(10): 
2298.
Marti, S., Melendez, D. M., Pajor, E. A., Moya, D., Gellatly, D., Janzen, E. D. and Schwartzkopf-
Genswein, K. S. (2018). Effect of a single dose of subcutaneous meloxicam prior 
to band or knife castration in 1-wk-old beef calves: II. Inflammatory response and 
healing. Journal of Animal Science 96(10): 4136–4148.
Mayo, L. M., Silvia, W. J., Ray, D. L., Jones, B. W., Stone, A. E., Tsai, I. C., Clark, J. D., 
Bewley, J. M. and Heersche, G. (2019). Automated estrous detection using multiple 
commercial precision dairy monitoring technologies in synchronized dairy cows. 
Journal of Dairy Science 102(3): 2645–2656.
McGavin, S. L., Bishop-Hurley, G. J., Charmley, E., Greenwood, P. L. and Callaghan, 
M. J. (2018). Effect of GPS sample interval and paddock size on estimates of 
distance travelled by grazing cattle in rangeland, Australia. The Rangeland 
Journal 40(1): 55.


---

﻿Application of technologies to monitor activity and location
146
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Merenda, V. R., Figueiredo, C. C., González, T. D. and Chebel, R. C. (2020). Technical note: 
validation of a system for monitoring individual behavior of Holstein cows. Journal 
of Dairy Science 103(8): 7425–7430.
Merenda, V. R., Marques, O., Miller-Cushon, E. K., Dilorenzo, N., Laporta, J. and Chebel, R. 
C. (2019). Technical note: validation of a system for monitoring individual behavior 
in beef heifers. Journal of Animal Science 97(12): 4732–4736.
Michie, C., Andonovic, I., Davison, C., Hamilton, A., Tachtatzis, C., Jonsson, N., Duthie, C. 
A., Bowen, J. and Gilroy, M. (2020). The Internet of things enhancing animal welfare 
and farm operational efficiency. Journal of Dairy Research 87(Suppl. 1): 20–27.
Molfino, J., Clark, C. E. F., Kerrisk, K. L. and García, S. C. (2017). Evaluation of an activity and 
rumination monitor in dairy cattle grazing two types of forages. Animal Production 
Science 57(7): 1557–1562.
Moore, S. G., Aublet, V. and Butler, S. T. (2021). Monitoring estrous activity in pasture-
based dairy cows. Theriogenology 160: 90–94.
Neethirajan, S. (2017). Recent advances in wearable sensors for animal health 
management. Sensing and Bio-Sensing Research 12: 15–29.
O'Brien, B., Gleeson, D., O'Donovan, K., Ruane, D., Kinsella, J., Mee, J. F., Boyle, L. and 
McNamara, J. (2007). Labour efficiency on-farm.Teagasc, End of Project Report 5193, 
pp. 1–37.
Pereira, G. M., Heins, B. J. and Endres, M. I. (2018). Technical note: validation of an ear-
tag accelerometer sensor to determine rumination, eating, and activity behaviors of 
grazing dairy cattle. Journal of Dairy Science 101(3): 2492–2495.
Pereira, G. M., Sharpe, K. T. and Heins, B. J. (2021). Evaluation of the RumiWatch system as 
a benchmark to monitor feeding and locomotion behaviors of grazing dairy cows. 
Journal of Dairy Science 104(3): 3736–3750.
Qiao, Y., Su, D., Kong, H., Sukkarieh, S., Lomax, S. and Clark, C. (2020). Data augmentation 
for deep learning based cattle segmentation in precision livestock farming 2020 
IEEE 16th International Conference on Automation Science and Engineering (CASE), 
pp. 979–984.
Ramón-Moragues, A., Carulla, P., Mínguez, C., Villagrá, A. and Estellés, F. (2021). Dairy 
cows activity under heat stress: a case study in Spain. Animals 11(8): 2305.
Reiter, S., Sattlecker, G., Lidauer, L., Kickinger, F., Öhlschuster, M., Auer, W., Schweinzer, V., 
Klein-Jöbstl, D., Drillich, M. and Iwersen, M. (2018). Evaluation of an ear-tag-based 
accelerometer for monitoring rumination in dairy cows. Journal of Dairy Science 
101(4): 3398–3411.
Rutten, C. J., Kamphuis, C., Hogeveen, H., Huijps, K., Nielen, M. and Steeneveld, W. (2017). 
Sensor data on cow activity, rumination, and ear temperature improve prediction of the 
start of calving in dairy cows. Computers and Electronics in Agriculture 132: 108–118.
Rutten, C. J., Steeneveld, W., Lansink, A. G. J. M. and Hogeveen, H. (2018). Delaying 
investments in sensor technology: the rationality of dairy farmers’ investment 
decisions illustrated within the framework of real options theory. Journal of Dairy 
Science 101(8): 7650–7660.
Rutten, C. J., Velthuis, A. G. J., Steeneveld, W. and Hogeveen, H. (2013). Invited review: 
sensors to support health management on dairy farms. Journal of Dairy Science 
96(4): 1928–1952.
Shalloo, L., O’Donovan, M., Leso, L., Werner, J., Ruelle, E., Geoghegan, A., Delaby, L. 
and O’Leary, N. (2018). Review: grass-based dairy systems, data and precision 
technologies. Animal 12(s2): s262–s271.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Application of technologies to monitor activity and location﻿
147
Shepley, E., Lensink, J., Leruste, H. and Vasseur, E. (2020). The effect of free-stall versus 
strawyard housing and access to pasture on dairy cow locomotor activity and time 
budget. Applied Animal Behaviour Science 224: 104928.
Smid, A. M. C., Weary, D. M. and von Keyserlingk, M. A. G. (2020). Effect of outdoor open 
pack space allowance on the behavior of freestall-housed dairy cows. Journal of 
Dairy Science 103(4): 3422–3430.
Smith, J. L., Vanzant, E. S., Carter, C. N. and Jackson, C. B. (2015). Discrimination of healthy 
versus sick steers by means of continuous remote monitoring of animal activity. 
American Journal of Veterinary Research 76(8): 739–744.
Stachowicz, J. and Umstatter, C. (2020). Overview of commercially available digital 
systems in animal husbandry. Agroscope Transfer 294: 1–28.
Stachowicz, J. and Umstatter, C. (2021). Do we automatically detect health- or general 
welfare-related issues? A framework. Proceedings of the Royal Society B: Biological 
Sciences 288(1950): 20210190.
Stangaferro, M. L., Wijma, R., Caixeta, L. S., Al-Abri, M. A. and Giordano, J. O. (2016a). Use 
of rumination and activity monitoring for the identification of dairy cows with health 
disorders: Part I. Metabolic and digestive disorders. Journal of Dairy Science 99(9): 
7395–7410.
Stangaferro, M. L., Wijma, R., Caixeta, L. S., Al-Abri, M. A. and Giordano, J. O. (2016b). Use 
of rumination and activity monitoring for the identification of dairy cows with health 
disorders: Part II. Mastitis. Journal of Dairy Science 99(9): 7411–7421.
Stangaferro, M. L., Wijma, R., Caixeta, L. S., Al-Abri, M. A. and Giordano, J. O. (2016c). Use 
of rumination and activity monitoring for the identification of dairy cows with health 
disorders: Part III. Metritis. Journal of Dairy Science 99(9): 7422–7433.
Steeneveld, W., Rutten, C. J., Oude Lansink, A. G. J. M. and Hogeveen, H. (2017). Why not 
investing in sensors is logical for dairy farmers. Precision Livestock Farming 2017 – 
Papers Presented at the 8th European Conference on Precision Livestock Farming, 
ECPLF 2017, 55–65.
Steinmetz, M., von Soosten, D., Hummel, J., Meyer, U. and Dänicke, S. (2020). Validation 
of the RumiWatch Converter V0.7.4.5 classification accuracy for the automatic 
monitoring of behavioural characteristics in dairy cows. Archives of Animal Nutrition 
74(2): 164–172.
Stygar, A. H., Gómez, Y., Berteselli, G. V., Dalla Costa, E., Canali, E., Niemi, J. K., Llonch, P. 
and Pastell, M. (2021). A systematic review on commercially available and validated 
sensor technologies for welfare assessment of dairy cattle. Frontiers in Veterinary 
Science 8: 634338.
Swain, D. L., Friend, M. A., Bishop-Hurley, G. J., Handcock, R. N. and Wark, T. (2011). 
Tracking livestock using global positioning systems – are we still lost? Animal 
Production Science 51(3): 167–175.
Talukder, S., Kerrisk, K. L., Clark, C. E. F., Garcia, S. C. and Celi, P. (2015). Rumination 
patterns, locomotion activity and milk yield for a dairy cow diagnosed with a left 
displaced abomasum. New Zealand Veterinary Journal 63(3): 180–181.
Tamas, J., Kiss, N. É., Riczu, P., Gálya, B., Budayné-Bódi, E., Gross, M. and Nagy, A. (2019). 
Application of lidar technology in cattle grazing areas. Natural Resources and 
Sustainable Development 9(2): 106–112.
Theurer, M. E., White, B. J., Coetzee, J. F., Edwards, L. N., Mosher, R. A. and Cull, C. A. (2012). 
Assessment of behavioral changes associated with oral meloxicam administration at 


---

﻿Application of technologies to monitor activity and location
148
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
time of dehorning in calves using a remote triangulation device and accelerometers. 
BMC Veterinary Research 8: 48.
Tucker, C. B., Jensen, M. B., de Passillé, A. M., Hänninen, L. and Rushen, J. (2021). Invited 
review: lying time and the welfare of dairy cows. Journal of Dairy Science 104(1): 
20–46.
USDA-NASS (2013). Milk cows: number of operations by year, US.
Vázquez Diosdado, J. A., Barker, Z. E., Hodges, H. R., Amory, J. R., Croft, D. P., Bell, N. J. and 
Codling, E. A. (2018). Space-use patterns highlight behavioural differences linked 
to lameness, parity, and days in milk in barn-housed dairy cows. PLoS ONE 13(12): 
e0208424.
Verdon, M., Langworthy, A. and Rawnsley, R. (2021). Virtual fencing technology to 
intensively graze lactating dairy cattle II: Effects on cow welfare and behavior. 
Journal of Dairy Science 104(6): 7084–7094. DOI: 10.3168/jds.2020-19797.
Wang, D., Shao, Q. and Yue, H. (2019). Surveying wild animals from satellites, manned 
aircraft and unmanned aerial systems (UASs): a review. Remote Sensing 11(11): 
1308.
Wang, J., He, Z., Zheng, G., Gao, S. and Zhao, K. (2018). Development and validation 
of an ensemble classifier for real-time recognition of cow behavior patterns from 
accelerometer data and location data. PLoS ONE 13(9): e0203546.
Werner, J., Umstatter, C., Leso, L., Kennedy, E., Geoghegan, A., Shalloo, L., Schick, M. 
and O’Brien, B. (2019). Evaluation and application potential of an accelerometer-
based collar device for measuring grazing behavior of dairy cows. Animal 13(9): 
2070–2079.
Wolfger, B., Timsit, E., Pajor, E. A., Cook, N., Barkema, H. W. and Orsel, K. (2015). Technical 
note: accuracy of an ear tag-attached accelerometer to monitor rumination and 
feeding behavior in feedlot cattle. Journal of Animal Science 93(6): 3164–3168.
Zambelis, A., Wolfe, T. and Vasseur, E. (2019). Technical note: validation of an ear-tag 
accelerometer to identify feeding and activity behaviors of tiestall-housed dairy 
cattle. Journal of Dairy Science 102(5): 4536–4540.


---

http://dx.doi.org/10.19103/AS.2021.0090.06
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Chapter 6
Developments in data analysis for  
decision-making in precision livestock  
farming systems
Elaine van Erp-van der Kooij, HAS University of Applied Sciences, The Netherlands
	 1	
Introduction
	 2	
Data science and data mining
	 3	
Machine learning
	 4	
Conclusion and future trends
	 5	
Where to look for further information
	 6	
Acknowledgements
	 7	
References
1 Introduction
1.1 Big data in smart farming
Because smart machines and sensors have entered many farms, farm data 
grow in quantity and scope, leading to more data-driven farming decisions. In 
Precision Livestock Farming, data streams are growing to 25 images per second, 
20 000 sound samples per second or 250 accelerometer samples per second. 
Smart farming is impelled by developments in the Internet of Things and 
cloud computing. Precision livestock farming (PLF) is based on individual 
animal data, considering the in-herd variability, and taking into account the 
context, the situation and real-time events. Smart farming systems offer real-
time assistance to the farmer, alerting the farmer in time to take actions in case 
of changes in operational or animal conditions (e.g. climate or disease alerts). 
Smart devices can be aware of their environment by using built-in sensors, and 
are increasingly capable of performing autonomous actions, but the farmer 
will always be involved in the process. Machines are increasingly capable of 
making decisions based on data, but they are not ‘intelligent’ yet, in the sense 
that they can deal with new or trying situations. So far, PLF might offer support 
in process decisions, while the farmer takes the business decisions (Rutten 
et al., 2013).


---

﻿Data science applications in precision livestock farming
150
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Smart machines use their sensors to measure data in their environment, 
that is used for the machines’ behaviour. This ranges from relatively simple 
feedback mechanisms, such as the ventilation and heating system, to deep 
learning algorithms that predict disease outbreaks or a calving event. These 
data, sometimes combined with external data sources such as weather 
data, add up to large data sets: sometimes too large or complex to be 
handled by traditional data processing applications, especially when audio, 
video, photographs and structured data are combined and the speed of 
data acquisition is very large. Big data require new techniques to reveal the 
information from such large data sets: that is where Data Mining and Data 
Science comes in (Wolfert et al., 2017). However, also for smaller data sets, 
data mining techniques are a useful tool. 
1.2 From business understanding to data understanding
There are large benefits from basing company decisions on data instead of gut 
feeling or experience. In a study on how data-driven decision-making affects 
firm performance, it was concluded that the more data a firm uses, the more 
productive it is. More use of data also leads to a higher return on assets, return 
on equity, asset utilization and market value (Brynjolfsson et al., 2011). However, 
it is essential to first start with a business question, and not to start looking at 
the randomly available data to see what it will bring. A target has to be defined. 
For every company that aims to apply data science, the first step in any 
process is always defining the problem. What is the business problem that data 
science needs to solve? Only if the business question is understood completely, 
we can proceed to the data understanding. Business questions that can be 
answered using data science for a livestock farm could be: 
	•
Who is the most profitable (group of) animal(s)?
This question can be answered relatively simply, using a database query. 
We can select the animal or group of animals with the highest milk yield or 
growth rate, or with the best feed conversion. 
	•
Is there a difference between the more profitable and the average animals? 
This question requires a statistical analysis. Can we find differences 
between groups of animals? 
	•
Who are these profitable animals, can we characterize them? 
This question can be approached in two ways. First, we can perform 
a database query, using summary statistics to find the characteristics of 
the high- and average- (or low-)performing animals. But we can also do a 
deeper analysis, using pattern recognition techniques. What characteristics 
differentiate productive animals from less productive animals? 
	•
Which young animals will develop into a high-producing animal? 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Data science applications in precision livestock farming﻿
151
This requires more advanced techniques, where we use historical data 
to find relations, build a prediction model, and apply that model to new 
data to predict profitability (Provost and Fawcett, 2013). We might find 
relations between birth weight of piglets and growth rate in the fattening 
period, and use that to predict growth rates for new litters in the farrowing 
pen.
Before we can begin with modelling, we must understand the available 
data and possibly prepare it. This process can be divided in successive 
stages. First, we evaluate what data we have, and we perform the necessary 
data preparation. What are the data sources? Do we have enough accurate 
data or should extra data be acquired? Do the data have to be cleaned, or 
matched, or otherwise prepared? Beware of ‘leaks’ in the data: sometimes 
there is information on the target in the data set, that is not available when 
the decision must be made (Provost and Fawcett, 2013). An example is a data 
set with known oestrus lengths, from which we want to predict the optimal 
insemination moment. Oestrus length is only known when an oestrous 
event has finished, so this parameter cannot be used to predict the optimal 
insemination moment in that oestrus. In this stage, or even before this stage, a 
data architecture had to be built, storing data in a logical and structured way, 
for example, in a data warehouse. In this chapter we will not go further into 
the process of data acquisition and data storage, but focus on the data mining 
process. 
Next comes the modelling stage, where data science techniques are used 
to find relations between the target and the parameters in the data set. Results 
from this analysis are models or algorithms, for example, to predict an event or 
to classify an animal. If the model is a regression model or a decision tree, this 
can be done using a query. Making use of standard query language (SQL) or 
graphical user interface (GUI), subsets or statistics can be requested from a data 
set (Provost and Fawcett, 2013). For example, when a relation has been found 
between high activity on day-1 and calving moment, we can write a query in 
SQL selecting the cows from the data set showing high activity on day-1 and 
alert the farmer; those cows have a higher chance of calving the next day than 
the other cows in the herd.
2 Data science and data mining
Data mining is defined as the extraction of knowledge from data, based on 
the principles of data science. Data-driven decision-making is based on 
discoveries in the data, and is especially useful for decisions that must be taken 
repeatedly. Even a small increase in decision-making accuracy from data can 
improve decisions. 


---

﻿Data science applications in precision livestock farming
152
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
There are a few fundamental concepts in data science. 
	
1	 Extracting useful knowledge from data to solve business problems can 
be done systematically. There are standards, described in the Cross 
Industry Standard Process for Data Mining (CRISP-DM). 
	
2	 Information technology can be used to find informative descriptive 
attributes1 (variables, factors) of entities of interest (individuals or 
groups). For example, we can use information technology to find 
relations between behaviour and disease occurrence of individual 
animals.
	
3	 If your model is based too much on the specific characteristics of the 
training data, there is a risk of ‘overfitting’; you might find relations that 
are only valid for this specific data set. The solution is using a test data 
set with data that are independent of the training data. 
	
4	 Data mining solutions and evaluating results involves thinking about 
the context in which they will be used. You have to ask yourself if the 
knowledge you have gained from the data is useful knowledge, and if 
the solution will lead to better decisions.
Several techniques can be used in the Data mining process. The most used are 
classification and regression, and to a lesser degree clustering. An overview is 
given is in Table 1 (Provost and Fawcett, 2013). Data science techniques can 
be used for supervised or unsupervised modelling. In a supervised learning 
model, the algorithm learns on a labelled data set, providing an answer key that 
the algorithm can use to evaluate its accuracy on training data. An unsupervised 
model, in contrast, provides unlabelled data that the algorithm tries to make 
sense of by extracting features and patterns (Salian, 2018).
In this chapter, we will explain relevant techniques in data mining that are 
being applied most in livestock research: classification, regression and clustering. 
The difference between supervised and unsupervised modelling is explained 
further, as well as how to fit the model to the data and how to evaluate the model. 
3 Machine learning
Machine learning is the application and science of algorithms that make 
sense of data. It has evolved as a subfield of artificial intelligence (AI) involving 
self-learning algorithms that turn data into information, with the aim to make 
predictions. Machine learning is a more efficient way to make prediction models 
from the knowledge that is hidden in the data, than the way we used to do that: 
1 Some authors also use the term ‘features’: a feature is a specified attribute, for example, when the attribute is ‘breed’, 
then the feature is ‘Holstein Friesian’ for dairy cows.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Data science applications in precision livestock farming﻿
153
with people manually building models based on rules that were derived from 
large data sets, which took a lot of time and effort (Raschka and Mirjalili, 2019).
Machine learning can be categorized in supervised and unsupervised 
modelling or learning. As explained above, in a supervised learning model, a 
labelled data set is used to train the model. In an unsupervised model, unlabelled 
data are used to find features and patterns. So, if there is a target for grouping 
Table 1 An overview of data mining techniques for supervised and unsupervised learning 
(Provost and Fawcett, 2013)
Technique
Description
Application example
Supervised/
unsupervised
Classification
Determining 
whether an 
individual belongs 
to a certain group 
or cluster; used for 
prediction
Lameness prediction, or oestrus 
detection; target variable is 
binomial 
supervised
Regression
Estimating the 
numeric value of 
a parameter in 
an equation that 
connects variables
Yield prediction; target variable 
is numeric
supervised
Similarity matching Identifying similar 
individuals
Prediction; target variable can be 
binomial or numeric
supervised/
unsupervised
Clustering
Grouping 
individuals based 
on similarities
Exploration of data with no target unsupervised
Co-occurrence 
grouping
Finding associations 
between 
individuals, based 
on events or 
transactions
In marketing: ‘what others also 
bought’
unsupervised
Profiling
Describing 
behaviour 
Descriptive statistics such as daily 
activity patterns of individual 
animals, eating or lying time of 
the herd, and so on
unsupervised
Link prediction
Predicting the 
connection 
between data items
In social networking; determining 
social connections and 
interactions in a herd or flock
supervised/
unsupervised
Data reduction
Reducing a (big) 
data set without 
losing critical 
information
Reducing data by combining 
different behaviours or choosing 
specific animal features for the 
analysis 
supervised/
unsupervised
Causal modelling
Determining what 
events influence 
other events
Finding relations between health 
events on a farm
supervised


---

﻿Data science applications in precision livestock farming
154
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
your data, and there is a labelled data set, the process is supervised. This is the 
case when you want to use a certain data mining technique to predict an event: 
the event is your target, and the process is supervised. Accurate labelling of 
animal data is a challenging and time-consuming process (Rutten et al., 2013; 
Nilsson et al., 2015). If there is no target, but you are just interested in whether 
the individuals fall into different groups, than the process is unsupervised. 
Clustering or grouping based on similarities is an unsupervised process, which 
will or will not be meaningful (Caruana and Niculescu-Mizil, 2006). 
3.1 Supervised learning
For supervised learning, labelled data sets are needed. Supervised means that 
the input data should contain a number of known output signals, called labels 
(Raschka and Mirjalili, 2019). Labelling gives detailed context information that 
allows to create features in relation to the target that has been set. For livestock, 
this would mean, for example, an activity data set from a cow herd, with sensor 
data from accelerometers of individual cows and with known individual calving 
dates and times. 
3.1.1 Classifying objects and predicting events
Mechanistic models have served traditionally as causal pathway analysis and 
decision-support tools in animal production, but these models need many 
accurate inputs and values of parameters in the models, user training and 
accuracy and precision of on-farm predictions. Data-driven modelling methods 
such as machine learning and deep learning use patterns in data to accurately 
predict events (forecasting) or to classify objects (Ellis et al., 2020). 
If you feed the labelled training data to a machine learning algorithm, a 
predictive model can be fitted that can make predictions on new data sets. 
Following the example of calving data for cows, we can use the activity data 
with the correctly labelled calving events to predict whether in a new data 
set, certain activity patterns will predict calving in individual cows. This is an 
example of a classification task. Another subcategory of supervised learning is 
regression, with a continuous outcome value instead of a binary value (Raschka 
and Mirjalili, 2019). Another example of supervised learning is classifying 
objects. This is interesting when animal species or even individuals can be 
recognized. Counting of animals, distribution of animals in a farm or a pen, 
and monitoring of individual behavioural patterns become possible with this 
technique. 
In the current PLF systems, sensors monitor animal behaviour and 
algorithms detect deviations of certain behaviours; when deviations exceed a 
certain threshold, an alert goes to the farmer. For example, when for a dairy 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Data science applications in precision livestock farming﻿
155
cow the eating time or rumination time differs from an expected value (a fixed 
threshold, or a prediction based on herd or individual cow data), the farmer 
is alerted. He can then check on this specific cow. For these algorithms, well-
known statistical techniques have been used, such as regression models, to 
determine the relation between, in this case, disease and activity. However, 
more companies are using machine learning techniques to analyse the same 
activity data, detecting anomalies in the behaviours and link them to disease 
or other events in the animal’s life. With these techniques, predictions can be 
made. Events that are interesting to predict in livestock production are for 
example occurrence of disease, oestrus or birth. For this, labelled data are 
needed. When predicting disease from activity data, labelled data sets are 
needed with known disease events and activity data from the same animals. In 
that way, a training set can be selected, the model can be trained to recognize 
patterns in the activity data associated with disease, and in a new data set, 
disease can be predicted. 
3.1.2 Predictive modelling and decision trees
One of the most used techniques in predictive modelling is supervised 
segmentation using tree induction (Caruana and Niculescu-Mizil, 2006). In 
this process a predictive model is built based on supervised data mining. The 
predictive model is a formula for estimating the value of a target. This formula 
can be a statement or ‘rule’, a mathematical formula, or a hybrid of both. The 
supervised data mining model can be a classification model (or class-probability 
estimation model), or a regression model. The outcome of this model is used to 
build the predictive model or formula (Provost and Fawcett, 2013). 
Formulas in supervised segmentation or tree induction are based on the 
purity measure or entropy of the segmentation. In information theory, the 
entropy of a random variable is the average level of information, surprise, or 
uncertainty in the variable’s possible outcome. For example, flipping a coin has 
a probability p of landing on heads and of 1-p of landing on tails: the maximum 
surprise is for p=0.5, which is an unbiased coin (Shannon, 1948). Entropy, used 
for discrete variables, is similar to variance or standard deviation, used for 
continuous variables. Supervised segmentation is based on the idea that the data 
population consists of a group of entities (individuals) with different variables and 
a mixed target variable. The aim of the segmentation is to find features (specified 
attributes or variables) that divide the population into groups that are less impure 
in their target value. The measure for this impurity is entropy: the more mixed 
(‘impure’) a group is with regard to the target variable, the higher the entropy. 
For example, a group of cows with different individual characteristics, and that 
are either healthy or lame, can be divided into segments of cows based on these 
individual characteristics; in these segments, there will be a more uniform value 


---

﻿Data science applications in precision livestock farming
156
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
of the target, for example, in one segment most cows are lame, in the other, most 
cows are healthy. If this is the case, then the purity in each segment is higher 
and the entropy is lower than in the total herd. The splitting criterion for the 
segments is the information gain (IG), which is the difference between entropy 
of the total data set minus weighted average of entropy in the segments (Provost 
and Fawcett, 2013). See textbox for a numeric example. 
Numeric example
Entropy can be calculated with the following formula: 
Entropy (S) = −p1 log2 (p1) −p2 log2 (p2)− …. −pi log2 (pi)	
where p is the probability of property i within the data set. 
When we have 100 cows, of which half is lame, the entropy of the 
herd is
−[0.5*log2(0.5) + 0.5*log2(0.5)] = −[0.5*(−1)+0.5*(−1)]=1	
When we divide the herd into segments with high and low milk yield, 
and in these groups we see a different ratio of lame and healthy cows, 
we can calculate the entropy in each group that results from the 
segmentation. If the high-producing group consists of 50 cows and of 
these cows 35 are lame (p=35/50=0.7), while in the group of 50 low-
producing cows only 15 are lame (p=15/50=0.3), we can calculate the 
new entropies. 
Entropy of high producing group: −[0.7*log2(0.7) + 0.3*log(0.3)] = 0.88
Entropy of low producing group: −[0.3*log2(0.3) + 0.7*log(0.7)] = 0.88
Information gain (IG) = 1 − [0.5*0.88 + 0.5*0.88] = 0.12
When we have continuous variables instead of discrete variables, we cannot use 
entropy to calculate information gain by splitting the data set into segments. 
For a continuous target variable, variance is used as a measure for impurity. If a 
subset of data has almost no variation in target value, than the impurity is low 
and the variance is close to zero. When the variance is high, and target values 
in the subset differ greatly, then the variance is close to 1. Instead of looking 
for IG, we are now looking for a reduction in variance. The best segmentation 
is when the weighted average variance reduction is highest. This means that 
we have found the variables with the best correlation with the target variable.
Tree structures can be used to build models dividing data into meaningful 
segments, thus finding the best predictors for values of the target variable. 
We can simply use the model to classify the entities (animals) into the different 
groups, this is a classification tree, or we can predict the probability of belonging 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Data science applications in precision livestock farming﻿
157
to a certain group: for discrete variables this is a probability estimation tree, 
for continuous variables this is a decision tree (Provost and Fawcett, 2013). 
Trees are understandable and easy to explain, and therefore widely used in 
the application of data science, for example in classification of behaviours from 
accelerometer data (Berckmans, 2017), analysing multi-sensor data from sheep 
(di Virgilio et al., 2018), identifying broiler breeder behaviour (Pereira et al., 
2013), classifying stress vocalizations in piglets (da Silva Cordeiro et al., 2013; 
Cordeiro et al., 2018) and predicting probability of becoming ill in dairy cows 
(Halachmi, 2015). In Fig. 1, an example of a classification tree is shown.
The outcome of the tree can be translated into a set of rules to select 
animals at risk from the database. This would look like the following, where 
Age=Age (in years) of the cow, Milk Yield=Milk Yield per day (in kilogrammes) 
and Walking Time=Total walking time per day (in hours):
IF (Age>2) AND (Milk Yield>25) AND (Walking Time<AverageWT) THEN 
CLASS = LAME;
IF (Age>2) AND (Milk Yield>25) AND (Walking Time>AverageWT) THEN 
CLASS = HEALTHY;
IF (Age>2) AND (Milk Yield<25) THEN CLASS = HEALTHY;
and so on.
The probability in each class can be estimated by using instance counts: a 
frequency-based estimate of the class membership probability is the number 
of positive instances divided by the total instances in the segment. If 25 of the 
50 cows with age >2 are lame, the probability estimate is 25/50 = 0.5. For small 
numbers per group, a correction needs to be done. Most used is the Laplace 
correction. If n=the number of positive instances and m=the number of negative 
walking time
<average
lame
milk yield 
>25
walking time 
>average
healthy
age>2
milk yield
<25
healthy
herd
lying time 
<average
healthy
age<2
lying time 
>average
lame
Figure 1 Decision tree for predicting lameness in dairy cows using fictional data.


---

﻿Data science applications in precision livestock farming
158
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
instances, then the probability estimate is n/(n+m); with the Laplace correction, 
the probability estimate is (n+1)/(n+m+2) (Provost and Fawcett, 2013). 
3.1.3 Fitting a model to data
One way of finding a model for the target variable with the descriptive attributes 
is building a supervised segmentation model or tree structure. Another way 
of dividing your data into meaningful segments is using a structure that is 
described by a function or equation of continuous variables. The values of 
parameters can be chosen based on domain knowledge or on Information 
Gain of Variance Reduction techniques, as described earlier. In this case, the 
data scientist decides what structure to use and which attributes: the goal is 
finding a model that fits the data best. This is called ‘parameter learning’ or 
‘parametric modelling’. Many data mining procedures use this framework, and 
most use linear models. A well-known example in the scientific world is linear 
regression. With these linear models, predictions can be made about unknown 
binary values, the likelihood of events or an unknown numeric value (Provost 
and Fawcett, 2013).
Classification can be done via a mathematical function. It might be that the 
combination of two attributes predicts a target value very well. An example for 
prediction lameness with two attributes, the variables milk yield and lying time, 
is shown in Fig. 2. In this example, lame cows will be found in the upper right 
0
5
10
15
20
0
5
10
15
20
25
30
35
40
45
Lying time
Milk yield
H
L
L
L
H
H
H
H
H
H
L
L
L
Figure 2 Example of segmentation of a group of cows with binary target lameness: lame 
(L) or healthy (H), using a linear function of lying time (in hours/day) and milk yield (in 
kilogrammes/day).


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Data science applications in precision livestock farming﻿
159
segment, and the linear function of the attributes lying time and milk yield can 
separate lame cows from healthy ones. 
The function of the line can be written as Lying time = −(15/40)*Milk yield 
+ 15, or as:
	
f x( ) = -
-
+
1
15
40
15
*
*
Lying time
Milk yield
	
We can use this equation to write the classification function, if we want to 
predict lameness: 
	
Class
Healthy if
Lying time
Milk yield
Lameif
x( ) =
-
-
+
>
-
1
15
40
15
0
1
*
*
*
*
Lying time
Milk yield
-
+
£
ì
í
ïï
î
ï
ï
15
40
15
0
	
The weights of the equation can be interpreted as the importance of each 
parameter, if the variables are normalized to the same range. The data mining 
will ‘fit’ this parameterized model to a particular data set and find a good set 
of weights for the variables. Therefore we have to optimize the object function. 
Choosing the weights of the linear equation can be based on linear regression 
(Montgomery et al., 2012), logistic regression (Hosmer and Lemeshow, 2013) 
or support vector machines (Statnikov et al., 2011). These are different ways of 
fitting a linear model to data. 
We can use linear discriminant function (Flury, 2013) to classify instances, or 
to estimate the class membership probability. In some cases, only a rank order 
is needed for the instances, of how likely it is that they belong to a certain class. 
This ranking results naturally from the output of the discriminant function. The 
most uncertainty about which class an instance belongs, is near the decision 
boundary, when ƒ(x) is close to zero; the uncertainty is low when an instance is 
far from the boundary, with ƒ(x) being large. In the example above, when ƒ(x) 
= – 1*Lying time - (15/40)*Milk yield + 15 is large and positive, the probability 
of that cow being healthy is high. 
Measuring how well a model fits the training data, you can give a penalty 
for each wrongly classified data point, termed ‘loss’. Loss functions (Lin, 2002) 
determine how much penalty should be assigned to an instance based on the 
error in the model’s predicted value. Support vector machines use ‘hinge loss’ 
(Statnikov et al., 2011); hinge loss is only positive for instances on the wrong 
side of the boundary and beyond the margin. Loss increases linearly with the 
distance from the margin. Zero-one loss assigns zero for a correct and one for 
an incorrect decision. Squared error is a loss function based on the square of 
the distance from the boundary. This is used for numeric value prediction as in 


---

﻿Data science applications in precision livestock farming
160
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
regression, but that can misjudge points far on the correct side of the decision 
boundary, and therefore adjusted measures have been created (Provost and 
Fawcett, 2013). 
For numeric target variables, linear regression is a powerful tool to optimize 
the model’s fit to the data. That is done by minimizing the difference between 
the value of the estimated data by the model and the true values of the training 
data. Standard linear regression procedures do this by minimizing the sum or 
means of the squares of the error: the ‘linear least squares’ regression or the 
‘total linear least squares’ regression in which errors are assumed to exist on 
both variables in x and y axis. 
An example of a linear regression model predicting foot pad lesions in 
broilers is explained here. In this study (van Erp-van der Kooij et al., 2020b) 
foot pad lesions were manually scored in six groups of broilers between day 
17 and day 38 of age. The data set was simplified to mean percentage of foot 
pad lesions per day, per group. Per measuring day, birds were divided into 
three weight classes: average weight birds, light birds (average minus 10% or 
below) and heavy birds (average plus 10% and above). A repeated measured 
analysis (Generalized Estimating Equations in SPSS 24)(Greasly, 2007) gave the 
following output (Table 2). 
The Goodness of Fit of this model is reported in the output as well, with the 
‘Quasi-likelihood under Independence Model Criterion (QIC)’ (Montgomery 
et al., 2012). This can be used to choose between two correlation structures, 
given a set of model terms. The structure that obtains the smaller QIC is 
‘better’ according to this criterion. The second criterion that is reported is the 
Corrected Quasi-likelihood under Independence Model Criterion (QICC). This 
can be used to choose between two sets of model terms, given a correlation 
structure. The model that obtains the smaller QICC is ‘better’ according to this 
criterion. 
We can use this output to make a model per weight class to predict the 
percentage of foot pad lesions during the production round. 
For weight class = 1 (light birds):
	
%
.
.
.
*
foot padlesions
productionday
= -
+
+
10 19
3 35
0 414
	
For weight class = 2 (average birds): 
	
%
.
.
.
*
foot padlesions
productionday
= -
+
+
10 19
2 629
0 414
	
For weight class = 3 (heavy birds): 
	
%
.
.
*
foot padlesions
productionday
= -
+
10 19
0 414
	


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Data science applications in precision livestock farming﻿
161
Table 2 Output of a linear regression model for foot pad lesions with variables weight class and production day measured in 200 broilers. Number of birds 
per class was calculated for every measuring day, with an average of 55 heavy birds (ranging 46–67), 98 average weight birds (range 86–108) and 48 light 
birds (range 43–54)
Parameter estimates
95% Wald confidence interval
Hypothesis test
Parameter
B
Std. error
Lower
Upper
Wald chi-square
df
Sig.
Intercept
−10.19
3.0695
−16.206
−4.174
11.021
1
0.001
Weight class=1, light
3.350
1.0475
1.297
5.403
10.229
1
0.001
Weight class=2, average
2.629
1.6516
−0.609
5.866
2.533
1
0.111
Weight class=3, heavy
0a
.
.
.
.
.
.
Production day
0.414
0.1175
0.183
0.644
12.383
1
0.000
Dependent variable: foot pad lesions.
Model: intercept, weight class, production day.
a Set to zero because this parameter is redundant.


---

﻿Data science applications in precision livestock farming
162
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
In the graphs the original data (Fig. 3a) and the predictions (Fig. 3b) are shown. 
From Figs. 3a and 3b it is clearly visible that this model might not be the 
best predictor for foot pad lesions in broilers. Only two variables are used 
and a simple model was built. Using more variables in the model, adding 
interactions and higher-order functions might improve the model, making 
better predictions. 
0.0
2.0
4.0
6.0
8.0
10.0
12.0
14.0
16.0
18.0
17
20
24
27
31
34
38
foot pad lesions (%)
Age (days)
light
average
heavy
–4
–2
0
2
4
6
8
10
17
20
24
27
31
34
38
Estimated foot pad lesions (%)
Age (days)
(a)
(b)
light
average
heavy
Figure 3 (a) Foot pad lesion percentage in 200 light, average and heavy broilers between 
17 and 38 days of age. (b) Estimates of foot pad lesion percentage based on a linear 
regression model with factors such as age and weight (light, average and heavy).


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Data science applications in precision livestock farming﻿
163
For binary or class target variables, class probability estimation and logistic 
regression techniques can be used to fit the model to the data. The odds of 
an event is the ratio between the probability of the event occurring to the 
probability of the even not occurring. The logarithm of the odds can be modelled 
with a logistic regression model. For probability estimation, logistic regression 
uses the same linear model as the linear discriminants for classification of the 
linear regression for numeric target value estimation. The output of the logistic 
regression model is the log-odds of belonging to a certain class. Log-odds can 
be translated directly into the class membership probability.
If the odds of an event (x) happening are the probability of an event 
happening (p+) divided by the probability of an event not happening (1−p+), 
than the odds can be written as:
	
Odds =
( )
-
( )
(
)
+
+
p
x
p
x
1
	
And the log-odds linear function as: 
	
log
p
x
p
x
f x
w
w x
w x
+
+
( )
(
)
-
( )
(
)
= ( ) =
+
+
+
1
0
1 1
2
2
	
where wi are the variables. The estimated probability of class membership can 
thus be solved:
	
p
x
e
f x
+
- ( )
( ) =
+
(
)

1
1
	
This is the logistic function. The function is a sigmoid curve, with probabilities 
between 0 and 1, and the decision boundary being the line at 0.5: the 
probability of a coin toss (odds of 50/50). When using this equation to 
separate cows that are lame or healthy, the likelihood that a certain labelled 
example belongs to the correct class with parameters w, is calculated with the  
function: 
	
g x w
p
x
x
L
p
x
x
H
,
(
) =
( )
= (
)
-
( )
=
(
)
ì
íï
îï
+
+
if
lame
if
healthy
1
	
We can sum the g values for a labelled data set, for different models; the model 
that gives the highest sum of g values is the model with the best set of weight, 
or the highest likelihood. This is the maximum likelihood model: giving the 
highest probabilities to the positive examples and the lowest probabilities to 
the negative examples. If we apply this technique to a data set with labelled 
instances (lame or healthy) and other parameters such as milk yield, age, 


---

﻿Data science applications in precision livestock farming
164
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
activity and lying time, the intercept and the weights derived from the logistic 
regression model can be used to predict lameness in the data set. The accuracy 
of the model is the percentage of instances that the model classifies correctly, 
and is often used to compare models. However, a better accuracy does not 
always determine the better model – this is explained further in paragraph 3.1.5. 
A linear classifier such as logistic regression can use decision boundaries 
of any direction or orientation, while a classification tree is a classifier that 
segments the instance space recursively. It is not easy to determine in advance 
which will give a better match to your data set. A consideration might be that 
logistic regression can be difficult to understand for people not schooled in 
statistics, while decision trees are far more understandable for people without 
a strong mathematical background (Provost and Fawcett, 2013). 
3.1.4 Support vector machines, non-linear functions and neural  
networks
Support vector machines (SVM) are linear discriminants. SVM’s classify instances 
based on a linear function of the attributes. Instead of separating the data into 
segments using a line, a wide bar is used to segment the data; after the widest 
bar has been identified, the linear discriminant is the line through the centre of 
the bar. To find the best fit for this line, the margin around the linear discriminant 
is maximized. In several studies, classifiers based on SVM are used to develop 
models, for example, to identify behavioural patterns in cattle (Behmann et al., 
2016), to classify vocalizations in laying hens (Du et al., 2020), to develop a 
segmentation algorithm to detect sick broilers from posture data (Zhuang et al., 
2018) or to classify vocalisations in sheep, cattle and dogs (Bishop et al., 2019). 
Non-linear support vector machines are a systematic way of adding more 
complex terms and fitting a linear function to them. Support vector machines 
have a ‘kernel function’ which maps the original attributes (variables) to some 
other feature space. Then a linear model is fitted to this new feature space. 
A non-linear vector machine can have a polynomial kernel, which means 
that higher-order feature combinations can be considered, such as squared 
variables or products of variables. These algorithms, used to find relations 
(clusters, rankings, classifications, correlations), are also known as kernel 
methods (Hofmann et al., 2008). A kernel is a similarity function over pairs of 
data points. 
Neural networks also implement complex non-linear numeric function, 
represented as a ‘stack’ of models. The lower layer is the set of original variables, 
above that are a series of models, each one building on the results of the layer 
below. The target labels for training are only defined for the last or upper layer. 
The stack of models can be seen as a large numeric function that can be optimized 
to find the best parameters. Neural networks are used for classification and 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Data science applications in precision livestock farming﻿
165
regression, but also for other data mining tasks such as clustering, time series 
analysis and profiling (Provost and Fawcett, 2013). Examples of applying neural 
networks are weight prediction in broilers (Zhuang et al., 2018), sound analysis 
in dairy cows, turkeys or broilers (Ikeda and Ishii, 2008; Liu et al., 2018a; Du 
et al., 2020), estimating height of heifers (Nir et al., 2018), aggression detection 
in pigs (Oczak et al., 2014) and predicting lameness in sows (Halachmi, 2015). 
An appealing example of using neural networks is individual animal 
identification or facial recognition, which is developed for several livestock 
species (Hansen et al., 2018; Liu et al., 2018b). In these analyses, usually 
neural networks are used, building several layers to identify animals, starting 
with recognizing an object or animal, going through several layers of feature 
extraction towards a final layer where all individuals are recognized. Although 
most of the time it is not known exactly what happens in the different layers, 
it might be explained as follows. We start with pictures from faces. In the first 
layer, pixels are recognized, then, contrasts and edges, followed by shapes 
such as curves or circles; next come attributes that combine shapes, such as 
nose, mouth and eyes, and finally, specific combinations of these attributes are 
recognized as faces (Fig. 4).
An example of using neural networks in facial recognition is applied in pain 
recognition in sheep. In this study, sheep faces and expressions are recognized 
using neural networks, classifying healthy sheep and sheep that are in pain 
(McLennan and Mahmoud, 2019). In several steps in the process, first sheep 
faces are detected from photographs, than features in the faces, and finally 
sheep in pain versus healthy sheep are distinguished (Fig. 5).
Figure 4 Layers of the neural network in facial recognition (Akagi, 2014).


---

﻿Data science applications in precision livestock farming
166
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
3.1.5 Overfitting
Models are built based on training data, with the purpose to apply to new data, 
independent from the population that the data set came from: generalization 
is the aim. If a model is built to fit the training data exactly, chances are that 
they will not generalize. This is called overfitting. Evaluation of a model cannot 
be done on the training data. For testing a model, usually ‘holdout data’ are 
used. These are data with known target variables, which are concealed for the 
model, also called a ‘test set’. Comparing the predicted target values with the 
true target values gives an estimate of the generalization performance of the 
model. 
Using a tree induction procedure to build a model with too many branches 
and pure leaves (segments with only class A or class B), we will end up with a 
perfectly accurate model, correctly assigning each instance to a class. However, 
this model will probably not perform very well on a test set. If the tree model is 
too big, with too many nodes, it overfits. This means it will perform very well on 
the training set, but not well on the test set, because it is tuned too specifically 
to the training set. During the tree induction process, as the decision tree grows 
in complexity, performance of the model on the training data will increase with 
every step. Performance on the test data will increase at first, but as the model 
Figure 5 Detecting painful expressions in sheep using neural networks (McLennan and 
Mahmoud, 2019).


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Data science applications in precision livestock farming﻿
167
becomes more complex, performance on the test data will first stabilize and 
then decrease. The best model (tree size) is where performance on the test set 
stabilizes and not decreases. 
Overfitting in linear models occurs when the models become too large or 
complicated, with too many variables. Simple real-time models may perform 
better than complicated neural networks. In a PhD study on behaviour in pigs it 
was concluded that using simple real-time models to monitor complex animal 
behaviour gave good results, while it was impossible to estimate parameters 
in real-time in complex models with many parameters. Models with fewer 
parameters are more flexible in real-time PLF applications where they must 
adapt to time-varying behaviour of individuals (Oczak, 2018). In a PhD study on 
optimizing broiler production, accuracies with neural networks were not high 
and the author concluded that to improve the models, data reduction should 
be applied (Johansen, 2019).
The tendency to add extra variables such as squared original variables 
or ratios between original variables induces the risk of overfitting. If the 
dimensionality is increased, eventually you can find a perfect fit for your training 
data. Cross-validation is used to prevent the network from overfitting to the 
training data by validating its performance on separate test data (Haykin, 2004). 
The holdout method is the simplest cross-validation method and performs 
a single split of training and testing data (Devroye and Wagner, 1979). This 
holdout technique can be used to decide when the number of variables in 
the model and the complexity is optimal. This attribute selection can be done 
manually or by using the automatic feature selection option.
A more sophisticated way to evaluate your model than splitting your data 
into one training and one holdout or test set, is cross-validation. Cross-validation 
performs multiple splits of the data sets and computes the estimates of the 
performance of the model over all data. Cross-validation splits the labelled data 
set usually into 5 or 10 partitions or folds. Training and testing is performed on 
each set of test and training data. From these results, the average and standard 
deviation of the performance estimates can be calculated. However, one must 
be careful, since often the folds do not contain independent data and it is wise 
to test the model on data from a different case (e.g. livestock house) with the 
same process.
With more training data, the performance of a model increases, up to a 
certain point. A plot of the performance relative to the training data is called 
a learning curve. Learning curves typically start steep, with the model finding 
the most apparent patterns in the data set, but flatten out when more data 
cannot increase the accuracy anymore. Learning curves can be used to decide 
whether it is worthwhile to invest in acquiring more data to improve the  
model. 


---

﻿Data science applications in precision livestock farming
168
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Avoiding overfitting in tree induction can be done in two ways. Strategies 
are:
	
1	 Stop the decision tree before it gets too large
This can be done by agreeing on a fixed minimal number of instances 
in each segment or ‘leaf’. This way, we avoid making decisions based on 
very small numbers of instances, since they tend to be inaccurate. The 
number to use can be based on experience, or on a statistical technique. 
We can use a threshold value (e.g. 5%) based on a hypothesis test on 
the probability that the observed difference in Information Gain is due 
to chance. 
	
2	 Allow the tree to become too large, then reduce the size and complexity 
(‘pruning’) 
Removing branches from too large trees can be done based on 
accuracy. Branches can be replaced with leaves when this does not 
decrease accuracy.
A general method to avoid overfitting is to split the training data set into a 
sub-training set and a validation set. The sub-training set is used to build the 
model with the optimal complexity, and the validation set is used to validate the 
model, estimating generalized performance. This can also be done using cross-
validation: the procedure is then called nested cross-validation. Different sets 
of variables can be tested this way, using the data to choose the complexity and 
pick the best model. Examples of selection procedures are sequential forward 
selection (SFS) (Marcano-Cedeño et al., 2010) and sequential backward 
elimination (Reeves and Zhe, 1999) of variables. These procedures either start 
with a simple model with one feature, using nested holdout procedure to 
pick the best model, then adding features until the accuracy of classification 
no longer improves (SFS), or work the other way around, starting with a large 
model and eliminating features one by one until there is a loss of performance 
by eliminating a variable. 
Avoiding models to become too complex can be done with a procedure 
called regularization, which is actually a combination of optimizing fit of the 
model and the simplicity. In regularization, a penalty for complexity is given 
to each model. A regularized model has an extra term with a weight λ that is 
representing the importance of the penalty. Cross-validation on subsets of 
training data can determine λ, and this can be used to learn the regularized 
model on the complete training data set. Optimizing the parameter values this 
way is known as grid search (Provost and Fawcett, 2013). 
Several methods to avoid overfitting can be found in livestock research: using 
multi-stage SVM, using boosted regression trees, or using k-fold cross-validation 
to automatically prune the tree model (Berckmans, 2017; Du et al., 2020). 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Data science applications in precision livestock farming﻿
169
3.1.6 Similarity and clusters
If two animals are similar in some ways, then they often share other 
characteristics. Data mining procedures are often based on grouping 
individuals by similarity. Similarity can be used to classification and regression, 
which is supervised segmentation. In livestock research, similarity is mostly 
used in studies based on vision techniques, such as facial recognition in pigs 
(Hansen et al., 2018), estimating height and body mass in heifers (Nir et al., 
2018), but also comparing sound patterns (Fontana et al., 2016; Bishop et al., 
2019)
A measure for similarity is the distance within a mathematical space. If we 
visualize data in a two-dimensional space, the distance between data points can 
be represented by a vector. The Euclidean distance can be computed, which is 
the overall distance between the data points, by computing the distances (d) of 
the individual dimensions. 
	
Euclideandistance =
-
(
) +
-
(
) +
+
-
(
)
d
d
d
d
d
d
A
B
A
B
n A
n B
1
1
2
2
2
2
2
,
,
,
,
,
,

	
This distance can be used to compare the similarity of one pair to that of 
another pair of data points. The most similar instances are called the nearest 
neighbours. 
Using similarity for predictive modelling is done by, for each new instance, 
using the training set to find similar instances. The target value of the new 
instance is predicted based on the nearest neighbours’ target values. For this, a 
combining function is used (Provost and Fawcett, 2013). 
An example of classification of cows using nearest neighbours is given in 
the text box below. 
From a data set of cows with the characteristics age, milk yield and 
activity level and a binary target variable ‘lame’, we want to predict 
whether a new cow, Saskia 27, is likely to be lame or healthy.
Cow
Age 
(years)
Milk yield 
(kilogrammes)
Activity 
level*
Lame
Distance from 
Saskia 27
Saskia 27
3
25
100
?
0
Saskia 25
4
20
85
Yes
15.8
Nora 2
3
23
87
Yes
13.2
Nora 15
3
35
100
No
10.0
Liesbeth 4
5
27
90
No
10.4
Carla 1
5
22
105
No
6.2
*from accelerometer data – no unit.


---

﻿Data science applications in precision livestock farming
170
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
The distance for each cow from Saskia 27 can be computed with the 
formula for Euclidean distance. For Saskia 25 this distance is:
 
4
3
20
25
85 100
251
15 8
2
2
2
-
(
) +
-
(
) +
-
(
) =
=
. ; 
the other distances are calculated accordingly. If we want to use these 
distances to predict lameness for Saskia 27, the nearest neighbours 
are Nora 15, Liesbeth 4 and Carla 1. These cows are not lame, so the 
prediction for Saskia 27 based on the nearest neighbours would be 
‘healthy’. 
Note: the scale of the variables should be roughly in the same range: 
in this example, it might be problematic that age is in a much smaller 
range than milk yield and activity level. We could use age in months 
instead. Otherwise, the distance metric would consider a 1-year age 
difference as significant as 1 kg difference in milk yield.
Nearest neighbours can also be used to estimate the probability of class 
membership. Probability estimates can be made from the ratio of target values 
within the group of nearest neighbours. Usually, more nearest neighbours than 
just the three from the examples are used, or a correction is made for small 
samples. Nearest neighbour algorithms are referred to as k-NN where k is the 
number of nearest neighbours: in the example, this would be 3-NN. In a k-NN 
classification model, the k is a measure for complexity. If we use k = n, which 
means all the neighbours in the data set are used, we will have a simple model. 
A model using k = 1, will be more complex, defining each training example in 
its own class. 1-NN models strongly overfit and will predict perfectly on training 
data; however, they can also perform reasonably well on other data, using 
the single most similar training example. Choosing the best number for k can 
be done with similar techniques as to avoid overfitting: using nested cross-
validation or other nested holdout testing on the training set for different values 
of k. The one that gives the best performance will be the chosen k, and this 
value will be used to build a k-NN model from the entire training set.
Using nearest neighbours for prediction can be done in a similar way as 
using it for classification. If we use the same data set as in the example above, 
we can predict milk yield for Saskia 27 using the average (28) or the median 
(27) of the milk production of her nearest neighbours2.
Using not only the nearest neighbours but all data in the set, scaled by 
similarity, we can predict the target probability. A numeric example is in the text 
box below. 
In the Table below, neighbours are ordered by their distance from 
Saskia 27. For weight of similarity, the following formula is used: 
2 The variable milk yield is not used to determine the nearest neighbours, in this case


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Data science applications in precision livestock farming﻿
171
	
similarity weight = 1
2
d
	
 
The contributions are the proportion of the weight, adding up to 1. For 
Carla 1, this is calculated as: 
	
Contribution =
+
+
+
+
0 026015
0 026015
0 010000
0 009246
0 005739
0
.
.
.
.
.
.
.
004006
0 474
(
)
=
	
 
For the other cows, contributions are calculated accordingly. 
Cow
Distance
Similarity 
weight
Contribution
Lame
Carla 1
6.2
0.026015
0.474
No
Nora 15
10.0
0.010000
0.182
No
Liesbeth 4
10.4
0.009246
0.168
No
Nora 2
13.2
0.005739
0.104
Yes
Saskia 25
15.8
0.004006
0.073
Yes
Summing the contributions for the positive and negative classes 
gives a probability estimate for Saskia 27: 0.18 for lame and 0.82 for  
healthy. 
This weighted scoring procedure for classification can also be applied to 
regression and class probability estimation. 
3.2 Unsupervised segmentation
If we are interested in finding groups of similar animals, without a specified 
target, unsupervised segmentation or clustering can be used. Clustering 
is an application of similarity. The aim is finding groups of animals in which 
the animals are similar, while between groups the animals are not that similar. 
Such exploratory data analysis can lead to useful and maybe even profitable 
discoveries. In the clustering process, it is necessary that variables are normalized 
to the same range, to give the same importance to all variables (Virmani et al., 
2015). Clustering techniques are used in studies of social networks in dairy 
cows (Boyland et al., 2016) or in behavioural studies based on location data 
(Halachmi, 2015; Meunier et al., 2018). 
Two methods of clustering are described in this chapter: hierarchical 
clustering and clustering around centroids. 


---

﻿Data science applications in precision livestock farming
172
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
3.2.1 Hierarchical clustering
In hierarchical clustering, n data points are grouped based upon (Euclidean) 
distance. The number of clusters ranges from 1, containing all data points, to 
n, with each data point being its own cluster. In the process, you start with n 
clusters, combining data points one by one based on distance. On each level, 
there is a different number of clusters, growing from few clusters with many 
data points to many clusters with few data points. Next, a dendrogram can be 
visualized. In the example (Fig. 6) this is illustrated for a group of 30 cows that 
are clustered based on the average Euclidian distance of the variables average 
Body Condition Score (BCS) from 2 measurements, where 2 = very thin and 4 
= rather fat, and lactation stage, where 1 = early lactation (0–120 days), 2 = mid 
lactation (120–200 days) and 3 = late lactation (200–300+ days) (van Erp-van 
der Kooij et al., 2020a). 
The number of clusters must be chosen by the researcher, depending 
on the goal of the study and the interpretation. A visual representation of the 
groups is shown in Fig. 7 for three (Fig. 7a) and six (Fig. 7b) clusters. 
Many examples of clustering are found in biology (Benigni and Giuliani, 
1994), with an appealing visualization in a study on the faecal resistome in 
slaughter pigs and broilers (Munk et al., 2018), visualizing acquired resistance 
gene pools in different countries.
Figure 6  Dendrogram of 30 cows (cow ID 0 to 29) clustered according to average 
Euclidian distance, based on BCS and lactation stage.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Data science applications in precision livestock farming﻿
173
3.2.2 Clustering around centroids 
While hierarchical clustering focusses on the similarities between the individuals 
and how they are linked together, clustering can also be done around 
centroids, focussing on the clusters themselves. Each cluster has a central point 
or centroid, the geometric centre of each group of instances. 
Figure 7 (a) Clustering of 30 cows, based on BCS and lactation stage, with three clusters. 
(b) Clustering of 30 cows, based on BCS and lactation stage, with six clusters.


---

﻿Data science applications in precision livestock farming
174
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
k-means is the most used method for clustering based on centroids. In this 
algorithm the means are the centroids, calculated as the averages of the values 
for each dimension for the individuals in the cluster. The centroid is the average 
of the values for each feature of each example in the cluster. The k in k-means 
is the desired number of clusters. If the analyst has specified four clusters, then 
the algorithm would calculate the values of the four centroids and which of the 
data points belong to each of those clusters. This is also referred to as nearest-
neighbour clustering: each cluster contains those data points that are nearest 
to its centroid. 
The method of finding the clusters in a k-means algorithm starts with 
creating k cluster centres, randomly or chosen by the analyst. Clusters are formed 
around these cluster centres. Next, the centre is recalculated based on the data 
appoints around it. This is an iterative process which runs until the centroids 
no longer shift, or the process is stopped manually. The best clustering can be 
found by calculating the distortion, a numeric value based on the differences 
between each data point in a cluster and it centroid. The formula is: 
	
distortion =
-
(
) +
-
(
) +
-
(
)
{
}
å
x
c
x
c
x
c
i
1
2
2
2
2

	
with x1-xi being the data points and c the centroid. The lower the distortion, the 
better the clustering. 
To understand the clustering, it can be helpful to give names to the clusters. 
These cluster names can be derived from the characteristics of individuals in the 
cluster, pointing out what makes them similar, or emphasizing the differences 
with other clusters. 
Clustering or unsupervised segmenting of data is a form of data exploration 
without having a pre-specified target, a process or business problem. Sometimes 
the goal of the data mining is to explore the data, with only a vague notion of 
what the process or business problem is. This might lead to unexpected, useful 
findings, but it might also lead to no result at all and a waste of time. It is important 
that this risk is understood beforehand, to avoid disappointment. Again the 
familiarity of the modeller with the process or business is very important since 
modelling just numbers rarely generates real contributions.
3.3 Evaluation of models
It is important to assess the outcome of the data mining process and to 
determine whether the target was achieved. There are several evaluation 
metrics and techniques to determine the ‘success’ of the data mining process 
(Caruana and Niculescu-Mizil, 2006). 
For evaluation of binary classification models, classification accuracy can 
be used. Accuracy is defined as the number of correct decisions: 


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Data science applications in precision livestock farming﻿
175
	
accuracy
correct decisions
total decisions
error rate
=
= -
#
#
1
	
 
This metric is easy to measure, but simplistic, and has some drawbacks. When 
dealing with a model involving n classes, the number of actual and predicted 
classes can be shown in a n * n matrix, which is the confusion matrix. In a confusion 
matrix you can see what classes are ‘confused’ for other classes. Well-known terms 
from the field of epidemiology are the false positives (negative instances classified 
as positive) and the false negatives (positive instances classified as negative). 
When we have small numbers in certain classes, for example, a rare disease that 
we want to detect, using accuracy as a measure for model performance is not 
valid. When the prevalence of a rare disease is 1% and the model predicts every 
individual to be healthy, the accuracy of the model will be 99% but it will not reach 
your goal, which is detecting the sick individual. Another problem with accuracy 
is that when your model is tested on a selected data set, where the prevalence 
differs from the original population, the accuracy is different for the selected data 
set than for the whole population. Yet another problem when using accuracy as a 
measure for performance of classification models is that false positives and false 
negatives are treated as equally important. In real life, a missed diagnosis might 
be much worse than a healthy individual being unnecessarily checked and false 
positives will stop people of using the algorithm.
For regression models, often the R2, the mean square error (MSE) or the 
root mean square error (RMSE) is reported as a measure for how well the model 
performs. This is a good measure for numeric outcomes, but for classification 
predictions, this is not always the best metric to use: these metrics are not 
always meaningful or well thought out. It might be better to work with expected 
values. The expected value is the weighted average of the possible outcome 
values (v(oi)), where the weight is the probability of that outcome (p(oi)):
	
Expected value = ( )
( ) + (
)
(
) +
+ ( )
( )
p o
v o
p o
v o
p o
v o
i
i
1
1
2
2
*
*

*


	
With known costs for the different outcomes, we can calculate the expected 
value of the decision, and from that, derive a decision rule. This is illustrated for 
the example of lameness prediction. 
Assuming we want to evaluate the prediction model for lameness. 
If the cow is predicted to be lame, and the farmer acts on that 
assumption, there are two possibilities: (1) she is indeed lame, and she 
is treated. Let’s assume this will cost a fictional amount of 10 euro per 
treatment and it will save 100 euros in sickness costs for the cow, such 
as decreased milk yield, other health issues, veterinary costs and so 
on. The net benefit of the treatment is 90 euros. The other possibility is 
(2) she is not lame. This will cost you 10 euros for the treatment. If we 


---

﻿Data science applications in precision livestock farming
176
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
want to know whether we will make a profit by believing the prediction 
and acting on it, we calculate whether the expected value is greater 
than zero, depending on the probability (p) of the outcomes L (lame) 
and the value (v) of that outcome:
	
p
x
v
p
x
v
L
L
L
L
( )
+
-
( )
éë
ùû
>
*
*
1
0	
The decision rule is then: act upon the model prediction when:
	
p
x
L( ) > 0 1
. 	
Or in words: treat the cow when the probability of lameness is higher 
than 0.1.
There are more sophisticated ways to evaluate the classification models 
using aggregations of expected values and the confusion matrix. Correct 
classifications correspond with the benefits while false positives and false 
negatives correspond with the costs of the model-based decisions. This way, a 
cost-benefit analysis can be carried out. For these calculations, usually, external 
information from process knowledge is needed. 
For model evaluation, the area under the ROC curve can be used (Hanley 
and McNeil, 1982). The ROC or receiving operating curve is the true positive rate 
(TP) or sensitivity plotted against the false positive rate or 100 – specificity (Fig. 8). 
Figure 8 ROC curve (www​.medcalc​.org).


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Data science applications in precision livestock farming﻿
177
The area under the ROC Curve, usually abbreviated to AUC, is a good summary 
statistic for how well the classifier model predicts a true positive. The AUC varies 
from 0 to 1, with 0.5 meaning the classifier is equal to randomness and does not 
distinguish between positive and negative, and 1 being a perfect classifier.
4 Conclusion and future trends
Today, more and more businesses gather data from many different processes, 
store it, analyse it and use the results to support or make data-driven decisions. 
In livestock farming huge amounts of data are generated from sensors, images 
and sound devices collected from (individual) animals. This year over 65 billion 
animals will be slaughtered to fulfil the worldwide demand for animal products. 
Data mining and analyses have been discovered as a useful tool in making 
farming more efficient, detecting problems in an early stage so that the farmer 
is able to prevent losses due to poor animal welfare or events such as sick or 
badly performing animals. More advanced techniques are used to store data as 
well as analyse them – large data sets have become less of a problem to analyse, 
and process or business questions are being translated to data problems that 
can be solved with data mining techniques. Dashboards with visualized data 
are built to show farmers the welfare, the health and the performance of their 
animals, and apps are developed to alert farmers if something is wrong or 
needs to be checked in the farm. What’s next?
4.1 Building data warehouses
As more and more data are being gathered on the farm, the need for on-farm 
storage systems is growing. Farmers want to see the data combined into one 
system and visualized in a dashboard, which shows the situation on the farm. 
This means that data from different sources must be combined and stored into 
one system. Data warehouses or other systems to store or combine data can be 
built by any software company; some have specialized into building systems 
for livestock, other have built a system that combines data but functions not as a 
data warehouse but as a data hub, channelling data but not bringing it actually 
in one place. Some companies are specializing in Blockchain systems for the 
AgriFood sector.
4.2 Combining data from different sources
As more and more data are available for analyses, they are combined and 
data from more than one source are used to build prediction models. For 
example, where the first animal-mounted sensors in dairy farming were simple 
accelerometers counting steps, translating this into oestrous detection, nowadays 


---

﻿Data science applications in precision livestock farming
178
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
the accelerometers have become more advanced as are the algorithms behind 
it, translating results into several different behaviours, monitoring health as well 
as fertility. Activity information is combined with management data and in some 
cases body temperature to determine health status of the cow. 
4.3 Using more advanced data mining techniques to analyse  
big data
When at first mainly regression models were used to determine relations 
between features calculated from animal data and a target variable such as 
oestrus or disease, now more advanced techniques such as neural networks 
and support vector machines are used. Unsupervised learning models are used 
in studies in social networks of animals with the use of automatic location data; 
image-, sound- and sensor data can be analysed with data mining techniques, 
and those studies can be done with more animals, faster and with less or no 
manual or audio-visual observations. 
4.4 Sound and vision analysis
Very promising is using sound systems to monitor animals, looking for 
deviations in behavioural patterns – individual (dairy cows, sows) or per 
group (fattening pigs, broilers, laying hens); analysing sound and vision with 
supervised learning methods, using historical data sets to train models and 
using the algorithms to predict disease or stress in the animals. For pigs, a 
cough detection system is already on the market, and new systems are being 
developed for pigs and poultry. Using vision systems to recognize animals and 
behaviours with the use of machine learning techniques, is also upcoming; 
again with the aim to monitor health or stress of animals by monitoring 
behavioural patterns in individuals or groups of animals. Several companies 
have systems on the market, claiming to be able to monitor animals using 
cameras and smart software; examples are monitoring systems for dairy cows 
and for fattening pigs. 
The more advanced data mining techniques make these vision and sound 
analyses possible, including the developments of apps to label sound and 
vision data in a more efficient, reliable and less time-consuming way.
5 Where to look for further information
A standard introduction to the subject is:
	•
Provost, F. and Fawcett, T. (2013). ‘Data Science for Business – What You 
Need to Know About Data Mining and Data-Analytic Thinking’. United 
States of America, O’Reilly Media Inc., 386 pp.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Data science applications in precision livestock farming﻿
179
There are many courses on data science, varying from beginner to advanced, 
cheap or expensive, short or long. A good platform to learn data science online 
is:https://www​.datacamp​.com. Here you can do short, online beginner and 
advanced courses in R, Python and SQL. Free virtual classrooms are available 
for universities. More intensive data science training can be followed at the 
Jheronimus Academy of Data Science (JADS) in Den Bosch, the Netherlands, 
for example ‘An introduction to Data Science’, a 7-week program to learn the 
basics of data science:
https://www​.jads​.nl. 
Key journals in this field are:
	•
Computers and Electronics in Agriculture.
	•
Biosystems Engineering.
There are a few key conferences in the field of Precision Livestock Farming. 
Interesting ones are: 
	•
Measuring Behavior (MB) is a conference held every two years, focused on 
methods, tools and techniques for the study of behavior in humans and 
animals. Many applications of (sensor) technology and data analysis are 
discussed and presented. https://measuring behavior​.o​rg.
	•
The European Conference on Precision Livestock Farming (ECPLF) is held 
every two years and focuses on the application of precision technologies 
in livestock production systems. https://www​.eaplf​.eu.
6 Acknowledgements
Many thanks to Diane de Jong, Joshi van Berlo, Larissa van de Klundert and 
Wilbert van Ettekoven for providing livestock data; to Martijn van Erp for 
performing a cluster analysis in Python; and to Pieter Rambags and Tim Hanssen 
for proofreading. 
7 References
Akagi, D. (2014). A primer on deep learning, Data Robot. Available at: https​:/​/ww​w​.dat​
arobo​t​.com​/blog​/a​-pr​imer-​on​-de​ep​-le​arnin​g/.
Behmann, J., Hendriksen, K., Müller, U., Büscher, W. and Plümer, L. (2016). Support Vector 
machine and duration-aware conditional random field for identification of spatio-
temporal activity patterns by combined indoor positioning and heart rate sensors, 
GeoInformatica 20(4), 693–714. doi: 10.1007/s10707-016-0260-3.
Benigni, R. and Giuliani, A. (1994). Quantitative modeling and biology: the multivariate 
approach, American Journal of Physiology 266(5 Pt 2), R1697–R1704. doi: 10.1152/
ajpregu.1994.266.5.R1697.


---

﻿Data science applications in precision livestock farming
180
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Berckmans, D. (2017). Precision livestock farming (PLF). In: Berckmans, D. and Keita, 
A. (Eds), Precision Livestock Farming 2017. Nantes, France, p. 1. doi: 10.1016/j.
compag.2007.09.002.
Bishop, J. C., Falzon, G., Trotter, M., Kwan, P. and Meek, P. D. (2019). Livestock vocalisation 
classification in farm soundscapes, Computers and Electronics in Agriculture 162, 
531–542. doi: 10.1016/j.compag.2019.04.020.
Boyland, N. K., Mlynski, D. T., James, R., Brent, L. J. N. and Croft, D. P. (2016). The social network 
structure of a dynamic group of dairy cows: From individual to group level patterns, 
Applied Animal Behaviour Science 174, 1–10. doi: 10.1016/j.applanim.2015.11.016.
Brynjolfsson, E., Hitt, L. and Kim, H. (2011). Strength in numbers: how does data-
driven decision-making affect firm performance?. In: International Conference on 
Information Systems 2011, ICIS 2011, 1, pp. 541–558.
Caruana, R. and Niculescu-Mizil, A. (2006). An empirical comparison of supervised 
learning algorithms, ACM International Conference Proceeding Series 148, 161–168. 
doi: 10.1145/1143844.1143865.
Cordeiro, A. F. d. S., Nääs, I. d. A., da Silva Leitão, F., de Almeida, A. C. M. and de Moura, 
D. J. (2018). Use of vocalisation to identify sex, age, and distress in pig production, 
Biosystems Engineering 173(April), 57–63. doi: 10.1016/j.biosystemseng.2018 
.03.007.
da Silva Cordeiro, A. F., de Alencar Nääs, I., Oliveira, S. R., Violaro, F., de Almeida, A. C. 
and Neves, D. P. (2013). Understanding vocalization might help to assess stressful 
conditions in piglets, Animals 3(3), 923–934. doi: 10.3390/ani3030923.
Devroye, L. and Wagner, T. (1979). Distribution-free performance bounds for potential 
function rules, IEEE Transactions on Information Theory 25(5), 601–604. doi: 10.1109/
TIT.1979.1056087.
di Virgilio, A., Morales, J. M., Lambertucci, S. A., Shepard, E. L. C. and Wilson, R. P. (2018). 
Multi-dimensional Precision Livestock Farming: A potential toolbox for sustainable 
rangeland management, PeerJ 5, 1–23. doi: 10.7717/peerj.4867.
Du, X., Carpentier, L., Teng, G., Liu, M., Wang, C. and Norton, T. (2020). Assessment of 
laying hens’ thermal comfort using sound technology, Sensors 20(2), 1–14. doi: 
10.3390/s20020473.
Ellis, J. L., Jacobs, M., Dijkstra, J., van Laar, H., Cant, J. P., Tulpan, D. and Ferguson, N. 
(2020). Review: synergy between mechanistic modelling and data-driven models 
for modern animal production systems in the era of big data, Animal 14, s223–s237. 
doi: 10.1017/S1751731120000312.
Flury, B. (2013). A First Course in Multivariate Statistics. New York: Springer Science & 
Business Media.
Fontana, I., Tullo, E., Scrase, A. and Butterworth, A. (2016). Vocalisation sound pattern 
identification in young broiler chickens, Animal: An International Journal of Animal 
Bioscience 10(9), 1567–1574. doi: 10.1017/S1751731115001408.
Greasly, P. (2007). Quantitative Data Analysis Using SPSS. UK: McGraw-Hill Education.
Halachmi, I. (2015). Precision Livestock Farming 2015, Precision Livestock Farming. 
Wageningen: Wageningen Academic Publishers.
Hanley, J. A. and McNeil, B. J. (1982). The meaning and use of the area under a receiver 
operating characteristic (ROC) curve, Radiology 143(1), 29–36.
Hansen, M. F., Smith, M. L., Smith, L. N., Salter, M. G., Baxter, E. M., Farish, M. and Grieve, B. 
(2018). Towards on-farm pig face recognition using convolutional neural networks, 
Computers in Industry 98, 145–152. doi: 10.1016/j.compind.2018.02.016.


---

© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Data science applications in precision livestock farming﻿
181
Haykin, S. (2004). Neural Networks. New York: Prentice Hall.
Hofmann, T., Schölkopf, B. and Smola, A. J. (2008). Kernel methods in machine learning, 
Annals of Statistics 36(3), 1171–1220. doi: 10.1214/009053607000000677.
Hosmer, D. W. and Lemeshow, S. (2013). Applied Logistic Regression Analysis, 
Applied Logistic Regression Analysis. New York: John Wiley & Sons. doi: 
10.4135/9781412983433.
Ikeda, Y. and Ishii, Y. (2008). Recognition of two psychological conditions of a single cow 
by her voice, Computers and Electronics in Agriculture 62(1), 67–72. doi: 10.1016/j.
compag.2007.08.012.
Johansen, S. V. (2019). Automated Optimization of Broiler Production. Aalborg, Denmark: 
Aalborg Universitet.
Lin, Y. (2002). A note on margin-based loss functions in classification, Statistics and 
Probability Letters 68(1), 73–82.
Liu, L., Ni, J. Q., Li, Y., Erasmus, M., Stevenson, R. and Shen, M. (2018a). Assessment of 
heat stress in turkeys using animal vocalization analysis. In: ASABE 2018 Annual 
International Meeting, pp. 1–7. doi: 10.13031/aim.201801743.
Liu, L. S., Ni, J., Zhao, R., Shen, M., He, C. and Lu, M. (2018b). Design and test of a 
low-power acceleration sensor with Bluetooth Low Energy on ear tags for sow 
behaviour monitoring, Biosystems Engineering 176, 162–171. doi: 10.1016/j.
biosystemseng.2018.10.011.
Marcano-Cedeño, A., Quintanilla-Domínguez, J., Cortina-Januchs, M. G. and Andina, 
D. (2010). Feature selection using sequential forward selection and classification 
applying artificial metaplasticity neural network. In: IECON Proceedings (Industrial 
Electronics Conference), pp. 2845–2850. doi: 10.1109/IECON.2010.5675075.
McLennan, K. and Mahmoud, M. (2019). Development of an automated pain facial 
expression detection system for sheep (Ovis aries), Animals 9(4), 1–7. doi: 10.3390/
ani9040196.
Meunier, B., Pradel, P., Sloth, K. H., Cirié, C., Delval, E., Mialon, M. M. and Veissier, I. 
(2018). Image analysis to refine measurements of dairy cow behaviour from a 
real-time location system, Biosystems Engineering 173, 32–44. doi: 10.1016/j.
biosystemseng.2017.08.019.
Montgomery, D. C., Peck, E. and Vining, G. G. (2012). Introduction to Linear Regression 
Analysis (4th edn.). New York: John Wiley & Sons.
Munk, P., Knudsen, B. E., Lukjancenko, O., Duarte, A. S. R., Van Gompel, L., Luiken, R. E. 
C., Smit, L. A. M., Schmitt, H., Garcia, A. D., Hansen, R. B., Petersen, T. N., Bossers, 
A., Ruppé, E., EFFORT Group, Lund, O., Hald, T., Pamp, S. J., Vigre, H., Heederik, D., 
Wagenaar, J. A., Mevius, D. and Aarestrup, F. M. (2018). Abundance and diversity of 
the fecal resistome in slaughter pigs and broilers in nine European countries, Nature 
Microbiology 3(8), 898–908.
Nilsson, M., Herlin, A. H., Ardö, H., Guzhva, O., Åström, K. and Bergsten, C. (2015). 
Development of automatic surveillance of animal behaviour and welfare using 
image analysis and machine learned segmentation technique, Animal: An 
International Journal of Animal Bioscience 9(11), 1859–1865. doi: 10.1017/
S1751731115001342.
Nir, O., Parmet, Y., Werner, D., Adin, G. and Halachmi, I. (2018). 3D Computer-vision system 
for automatically estimating heifer height and body mass, Biosystems Engineering 
173, 4–10. doi: 10.1016/j.biosystemseng.2017.11.014.


---

﻿Data science applications in precision livestock farming
182
© Burleigh Dodds Science Publishing Limited, 2022. All rights reserved.
Oczak, M. (2018). Precision Livestock Farming for Sows and Weaner Pigs. Leuven, Belgium: 
KU Leuven.
Oczak, M., Viazzi, S., Ismayilova, G., Sonoda, L. T., Roulston, N., Fels, M., Bahr, C., Hartung, 
J., Guarino, M., Berckmans, D. and Vranken, E. (2014). Classification of aggressive 
behaviour in pigs by activity index and multilayer feed forward neural network, 
Biosystems Engineering 119, 89–97. doi: 10.1016/j.biosystemseng.2014.01.005.
Pereira, D. F., Miyamoto, B. C. B., Maia, G. D. N., Tatiana Sales, G., Magalhães, M. M. and 
Gates, R. S. (2013). Machine vision to identify broiler breeder behavior, Computers 
and Electronics in Agriculture 99, 194–199. doi: 10.1016/j.compag.2013.09.012.
Provost, F. and Fawcett, T. (2013). Data Science for Business (1st edn.). Edited by Loukides, 
M. and Blanchette, M. Sebastopol, CA: O’Reilly Media Inc.
Raschka, S. and Mirjalili, V. (2019). Python Machine Learning (3rd edn.). Birmingham, UK: 
Packt Publishing Ltd.
Reeves, S. J. and Zhe, Z. (1999). Sequential algorithms for observation selection, IEEE 
Transactions on Signal Processing 47(1), 123–132. doi: 10.1109/78.738245.
Rutten, C. J., Velthuis, A. G. J., Steeneveld, W. and Hogeveen, H. (2013). Invited review: 
sensors to support health management on dairy farms, Journal of Dairy Science 
96(4), 1928–1952. doi: 10.3168/jds.2012-6107.
Salian, I. (2018). What’s the Difference between Supervised, Unsupervised, Semi-
Supervised and Reinforcement Learning?, NVIDIA. Available at: https​:/​/bl​ogs​.n​vidia​
.com/​blog/​2018/​​08​/02​/supe​rvise​d​-uns​uperv​​is​ed-​learn​ing.
Shannon, C. E. (1948). A mathematical theory of communication, Journal of Bell System 
Technology 27(3), 379–423; 623–656.
Statnikov, A., Aliferis, C. F., Hardin, D. P. and Guyon, I. (2011). A Gentle Introduction to 
Support Vector Machines in Biomedicine. Singapore: World Scientific Publishing Co.
van Erp-van der Kooij, E., van de Klundert, L., Ettekoven, W. and van Erp, M. J. (2020a). 
Study on body condition score, lactation stage and lameness in dairy cows. 
Unpublished raw data.
van Erp-Van Der Kooij, E., de Jong, D. and van Berlo, J. (2020b). Study on foot pad lesions 
and weight in broilers. Unpublished raw data.
Virmani, D., Taneja, S. and Malhotra, G. (2015). Normalization based K means clustering 
algorithm. International Journal of Advanced Engineering Research and Science, 
submitted, pp. 1–5. Available at: http://arxiv​.org​/abs​/1503​.00900.
Wolfert, S., Ge, L., Verdouw, C. and Bogaardt, M. (2017). Big data in smart farming—a 
review, Agricultural Systems 153, 69–80. doi: 10.1016/j.agsy.2017.01.023.
Zhuang, X., Bi, M., Guo, J., Wu, S. and Zhang, T. (2018). Development of an early warning 
algorithm to detect sick broilers, Computers and Electronics in Agriculture 144, 102–
113. doi: 10.1016/j.compag.2017.11.032.
