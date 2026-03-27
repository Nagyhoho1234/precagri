# Developing a wireless LAN for high speed transfer of precision agriculture information

*Source: Precision Agriculture (Stafford & Werner), pages 400-405*

Developing a wireless LAN for high speed transfer of precision
agriculture information
James M. McKinion, Johnie N. Jenkins, Jeffrey L. Willers and John J. Read
USDA-ARS Genetics and Precision Agriculture Research Unit, P.O. Box 5367, Mississippi State,
MS 39762, USA
mckinion@ra.msstate.edu
Abstract
A wireless local area network (WLAN) was established on a commercial cotton farm to
demonstrate the application of off-the-shelf equipment to provide rapid, bidirectional data transfer
from the farm base station and application machinery such as combines, planter, pickers and spray
equipment. A coverage area of 500 ha was established using a base station and three repeater
stations. Bidirectional communication with the farm was established using the DirecWay satellite
Internet service. Application maps were transmitted directly to application equipment. NDVI maps
were transmitted to the farm via satellite. The WLAN used IEEE802.11b wireless equipment on
the 2.4 GHz ISM band.
Keywords: wireless, local area network, application maps, internet
Introduction
Using multispectral images, NDVI images and application maps is very high technology. This
requires the use of sophisticated and powerful software products such as ERDAS Imagine, ESRI
ArcView, Research Systems’ENVI, and SST Corp.’s SSToolbox. Powerful desktop computers with
a minimum of 256 MB of memory and 10’s of gigabytes of storage are used to process the images
to obtain the application maps used in multiple operations in precision agriculture: (1) variable rate
seeding, (2) variable rate fertilization, (3) variable rate irrigation, (4) variable rate plant growth
regulator application, (4) spatially variable insecticide application, and (5) variable rate herbicide
application. All of the operations with even fairly small cotton fields, involve data files which
consist of megabytes to gigabytes of data. The application maps themselves are not small, usually
a few megabytes in size per field.
As precision agriculture becomes a commercial operation in cotton, the typical grower will most
likely not deal with image collection, image processing, or evaluation of application maps
generated thereof. Instead, these processes will be handled by precision agriculture specialists who
have training in image analysis and the use of software systems mentioned above. It is important
that these personnel also have training in production agriculture so that they can readily
communicate with growers and agriculture consultants to whom they will deliver their products.
Most farm operations then will not have these personnel onsite. This means that a form of high
speed digital communication between the farmstead and the image analysis shop has to exist or the
time constraints between collection of image data, image analysis, assessing ground truth by the
farmer or consultant, and delivery of final application maps to the application machinery could
easily be exceeded.
As an example of what can happen on a large farming operation, in 2001 one and one-half hours
were required to collect and one and one-half hours were required to deliver PC cards which held
as-applied maps and application maps, respectively, to multiple machines spread out over 20
kilometers and 5000 ha.
Precision Agriculture
399


---

Analysis of the communications problem
Currently one of the solutions for data communications between rural farms and service providers
is the use of the telephone system and high speed modems. The physical limit of modem
technology using copper lines is 56 Kbps. The quality of local telephone lines, the central switching
systems, and the lines between the two switching systems governs the actual speed which the
modem can carry, often much less than the maximum speed. If the farm happens to be within 6,000
m of the local central switching system, in the near future access to DSL, digital subscriber line,
technology may be available which can operate at 1.5 Mbps bidirectionally. However, since most
farms are located further than 6,000 m from the local switching center, DSL is not an option, and
ISDN is not widely available. Currently there is only one commercial alternative to obtain high-
speed data communication economically, and that is the use of satellite technology.
To make the use of precision agriculture methodology available and transparent to the grower, there
needs to be a high speed data path from the grower’s farm to the service provider. Today, large data
or image files have to be hand carried from the image analyst to the farm, a significant time factor.
If this exceeds 1.44 Mbytes, either multiple diskettes have to be used or some other distribution
media such as CDROM or high density magnetis tape, which is at additional expense to the grower.
Typically image files range in the multi-megabyte size, making data transmission via telephone
modem impractical; first, by the length of transmission time required, and second, by the likelihood
of errors to occur in lengthy transmissions causing multiple retries. So, if hand carrying is
unacceptable because of travel time and media problems and if telephone modem is also
unacceptable, where can we turn? In the U.S. in the fall of 2000, high speed Internet access became
available in low cost equipment and service through Starband Communications, Inc. via the Dish
Network, Inc. fixed satellite system. A competitive satellite Internet access service is also available
from Direct TV, Inc., called DirecWay, which has comparable pricing and speeds available for both
residential and commercial use.
To test the capabilities of the satellite system, a subscription service was established and
equipment procured for the Paul Good Farm located in Noxubee County, MS, a research
cooperator. The satellite dish and two way low noise amplifier/transmitter and the transceiver box
cost approximately $500, including professional installation, which is mandatory. The monthly
subscription service is $90 which provides the user with a static IP address which is essential for
downloading images and maps from remote sites. The connection between the base computer and
the satellite transceiver is via a USB port. The minimum data transmission rates for the system are
500 Kbps downlink and 150 Kbps uplink. Actual downlink data rates have been observed, using
the systems monitoring software, exceeding 1,000 Kbps.
The second side of the communications bottleneck is the provision of local area network
capability for the entire farm. Since tractors, pickers, spray equipment, combines, and center pivot
irrigation systems move, this precludes the use of wired systems with maybe the exception of the
center pivot system. The solution to this problem was the possible use of wireless local area
network technology. In the US the Federal Communications Commission has set aside three bands
of frequencies in 1985 via Rule 15.247 (Code of Federal Regulations, 1985) for public use for
which no license is required (Geier, 2002). These are the 900 MHz and the 2.4 GHz ISM
(Industrial, Scientific and Medical) bands and the 5.8 GHz UNII (Ulicensed National Information
Infrastructure) band. Of these, the most advanced use is made of the 2.4 GHz band with the most
vendors offering competing equipment. We chose to use equipment manufactured by Alvarion:
(1)BreezeAccess II FHSS (frequency hopping spread spectrum) radios for the base station and
repeater stations and the receiving equipment on the tractors, combines, pickers and sprayers and
(2) BreezeCom DSSS (direct sequence spread spectrum) radios to service handheld PDA’s used
by the grower, consultant, and USDA researchers for collection of field and ground truth data. For
a detailed discussion of the capabilities and differences between FHSS radios and DSSS radios,
400
Precision Agriculture


---

please see Geier’s Wireless Lans (Geier, 2002).The BreezeAccess II radios were chosen because
of the range of coverage needed for the base station and the repeater stations to ensure all of the
600 contiguous hectares of the cooperator farm were in the wireless local area network. Since a
person using a PDA was not likely to venture further than 500 meters from his vehicle while
collecting data and/or information in the field, we chose to use the BreezeCom DSSS radios
because of expense.
A WLAN (wireless local area network) for the farm
Scientists and technicians in Genetics and Precision Agriculture Research Unit (GAPARU) worked
with personnel of Star-Net Communications, Inc. of Knoxville, TN, an engineering and sales
representative of Alvarion, Inc., in designing a wireless local area network system for the Paul
Good Farm of Noxubee County, MS, a research cooperator. The Good Farm has approximately 610
Precision Agriculture
401
Table 1. List and description of equipment used for implementation of the wireless local area
network. FH is for frequency hopping radios, and DS is for direct sequence radios.
Equipment Type
ESSID
IP Address Name
Location
Antenna Type
FH or DS DS Channel
• BreezeACCESS MSU-AirBA
10.0.0.15
MSU-15
Base Station
8 dBi Omni
FH
NA
II AU-E-BS
• BreezeNet 
MSU-AirDS
10.0.0.55
MSU-55
Base Station
8 dBi Omni
DS
6
DS.11- BU
• BreezeACCESS MSU-AirBA
10.0.0.10
MSU-10
Repeater 1
16 dBi Integrated 
FH
NA
II SU-A-BD
Directiional
• BreezeNet 
MSU-AirNet
10.0.0.50
MSU-50
Repeater 1
17.5 dBi Til-Tec 
FH
NA
Pro.11 AP-10D
Directional
• BreezeACCESS MSU-AirBA
10.0.0.11
MSU-11
Repeater 2
16 dBi Integrated FH
NA
II SU-A-BD
Directiional
• BreezeNet 
MSU-AirNet
10.0.0.51
MSU-51
Repeater 2
17.5 dBi Til-Tec FH
NA
Pro.11 AP-10D
Directional
• BreezeACCESS MSU-AirBA
10.0.0.12
MSU-12
Repeater 3
16 dBi Integrated FH
NA
II SU-A-BD
Directiional
• BreezeNet 
MSU-AirNet
10.0.0.52
MSU-52
Repeater 3
17.5 dBi Til-Tec FH
NA
Pro.11 AP-10D
Directional
• BreezeNet 
MSU-AirNet
10.0.0.53
MSU-53
Vehicle 1
8 Dbi Omni
FH
NA
Pro.11 SA-10
• BreezeNet 
MSU-AirNet
10.0.0.13
MSU-13
Vehicle 1
8 Dbi Omni
DS
6
DS.11-BU
• BreezeNet 
MSU-AirNet
10.0.0.54
MSU-54
Vehicle 2
8 Dbi Omni
FH
NA
Pro.11 SA-10
• BreezeNet 
MSU-AirNet
10.0.0.14
MSU-14
Vehicle 2
8 Dbi Omni
DS
6
DS.11-BU
• BreeseNet 
MSU-AirNet
10.0.0.56
MSU-56
Tractor 1
8 dBi Omni
FH
NA
Pro.11 SA-10
• BreeseNet 
MSU-AirNet
10.0.0.57
MSU-57
Tractor 1
8 dBi Omni
FH
NA
Pro.11 SA-10


---

ha of contiguous land area under cultivation. The WLAN provided coverage for 85% of the Good
Farm using the base station and three repeater stations (located on the southwest, northwest, and
northeast corners of the farm) broadcasting inward to the farm, and 100% coverage of the cotton
acreage with which we were working. The farm office was where the base-station radio equipment,
satellite Internet equipment, and computer workstation were located. The bidirectional satellite
Internet dish antenna was mounted on the roof of the farm office. A list of all the equipment used,
and the settings for the wireless local area network is presented in Table 1. Since radios which work
at the 2.4 GHz microwave range function strictly on a line-of-sight (LOS) basis, the base station
antenna array was placed on top of the highest structure at the farmstead. The base station used an
omni-directional antenna while the repeater stations used a high gain directional antenna to
communicate with the base station and a 180º sectorial antenna to provide actual radio coverage
for the farm.
While the base station was powered using available 110 VAC source at the farm office, two of the
repeater stations did not have 110 VAC for a power source. They were designed to use slow
discharge batteries for an overnight energy source and a solar panel array as a 12 VDC source
during the daytime. The solar array during the daytime had a sufficient surplus of energy to
recharge the battery and to supply the two radios concurrently. Two different DC voltages were
required for the radios. One required a 12 VDC source while the other requires 5 VDC supplied
through a 12 VDC to 5 VDC converter. All equipment mounted outside was contained in a NEMA
4 weatherproof metal box (a NEMA 4 box has a rubberized gasket which the door is bolted against
giving a waterproof seal and a dustproof seal).
Two types of systems were designed for mobile operations. Since many precision agriculture
operations involve the transference of application maps from the farm central computer (or via
satellite Internet from the image processing site) to the controller mounted in the cab of the
appropriate farm machinery, we undertook designing the first component of the WLAN that would
allow direct transfer to the computer controlling the variable rate equipment even while the
equipment was in motion and in use. Any variable rate controller system which can use a Windows
CE, 95, 98, 2000, or NT based computer with a RJ45 Internet port will work. An important feature
of the BreezeCom radio equipment is the capability to provide a continuous high speed data link
while in motion at speeds up to 80 kmh-1 with automatic transfer from cell to cell within the
coverage area. Thus, not only can we provide downloads of new, additional variable rate
application maps for fields as they are generated, we can also monitor in real-time the actual
application of materials to the field and equipment location and performance with suitable sensors
connected to the computer.
The second mobile system we designed is used to provide for communications to the consultant
and research staff while they are in the field conducting insect scouting operations. The equipment
was mounted in a NEMA 4 environment-proof box which resided in the scouting vehicle with two
magnetic mount antenna located on the roof of the vehicle. Power was supplied by the vehicle
battery to the radios and laptop computer via 12 VDC to 110 VAC inverter. The scout could
communicate bidirectionally to the farm central computer, his own computer located at his office
via the Internet or to the image analyst computer via the Internet by the WLAN. He could even
download or upload files while driving on the farm, saving time. As the scout exited the vehicle,
communication was maintained by using a ruggedized Windows CE PDA computer, such as the
IPAQ PDA. This computer was equipped with DSSS radio, a GPS sensor for navigation and spatial
registration of collected data, and GIS display software such as ESRI’s ArcPad 6.0. This
equipment array allowed the scout to use images which are spatially registered to navigate to sites
of interest to collect ground truth data to confirm the presence or absence of insect pests. This
collected data was position and time stamped. The scout could send this data at high speed, while
he was still in the field, back to the image analyst located remotely from the farm operation.
Furthermore, as the scout was walking back to his vehicle, he could begin downloading at high
402
Precision Agriculture


---

speed the next GIS field image he would scout, again saving time. As this data was transmitted
from the scout’s hand held computer, it could be archived on the laptop in the cab, it could be
archived at the farm central computer, it could be archived at the scout’s home office computer,
and finally it could be archived at the image analyst’s office computer, since all were connected
to the WLAN and/or the Internet.
One of the computer controllers that we tested in 2002 is the ZYNX controller supplied by Micro-
Trak Systems, Inc. The ZYNX is a Windows 98 based computer which connects to all industry
variable rate controllers currently in use. The front of the ZYNX computer has a touch sensitive
screen for input. The rear of the ZYNX computer has one RJ-45 ethernet LAN port, and one
CANBUS port. The ethernet port allows for direct connection to the WLAN radio. Since the Zynx
controller is a Windows 98 computer, drivers already exist which facilitate communication via the
WLAN. Thus, precision application maps can readily be downloaded into the computer from the
base station computer or more remotely from the developer of the application map via the Internet,
wherever that person is physically located, totally obviating the need to generate application maps
on PC cards and hand carrying these cards to the machine controller. For smaller farms this may
not seem important, but for the larger commercial farms this capability may mean the difference
between meeting time critical applications within the allocated deadline time frame or having to
start the entire process over again because the parameters have changed so much. An example is
the early season application of a spatially variable insecticide for insect control. We have shown
that by using NDVI maps for developing a spatially variable application map, with ground truthing,
insect control in cotton can be obtained by using as little as 40% of the materials used in
conventional blanket spray applications. However, this holds true only if the spatially variable spray
is applied, maximally, within 24 hours from the time the multispectral image was acquired. This
time can be extended to 48 hours and the spray will still be effective. After 48 the biological
parameters will have changed too much to rely on control from the delayed spatially variable
application. In our experience on commercial farms we have seen as much as three hours per day
being needed to hand carry PC cards by highly trained personnel to multiple machines spread
across the landscape. Three hours is a significant percentage of the initial 24-hour optimum
application interval, which could be totally voided with a WLAN approach.
GAPARU personnel are also involved in developing software to facilitate the automation of the
movement of information to and from the farm. One choice that was made was the use of FTP
server software on the farm base computer. This software will provide secure communications to
and from the farm. Remote users can easily download developed scouting maps and application
maps to the base computer by providing appropriate username and password. All of the farm’s
operational data and information which the grower considers private will be protected from
potential hackers. FTP server software (Texas Imperial Software WFTPD) provides a very secure
firewall to dissuade unauthorized access to the internal system.
Conclusion and discussion
The computer hardware, WLAN hardware, and software as discussed above have been deployed
and tested on the Paul Good Farm in Noxubee County, MS. To provide coverage for 500 ha, the
base station, three repeater stations (two with solar panel arrays for power), antennae, two tractor
radios, and two vehicle radios and associated digital switches cost approximately $25,000. This
equipment was purchased in the spring of 2001, and the cost has begun to decrease dramatically
in 2003 with some of the radios now available at 50% of the 2001 price.
All systems functioned within their specified published parameters. The down data rate for the
DirecWay satellite Internet modem consistently ranged from 600 -700 Kbps for the Residential
Service. We do expect that the Business Basic Service will meet or exceed these rates. The FHSS
radio links which cover the entire farm delivered a user data rate of 2 Mbps. While the DSSS radios
Precision Agriculture
403


---

were capable of operating at 11 Mbps, the network throttled this down to the FHSS limitation of
2 Mbps to and from the base station computer. We successfully demonstrated and tested the
capabilty of communication with handheld PDAs equipped with DSSS radios. Not only could we
transfer files to and from the PDAs while standing out in the field, but we could also access the
Internet to any viable address. Data rates to and from the PDAs via the Internet of course were
throttled to the limitations of the satellite modem which were approximately 500 Kbps down and
75-150 Kbps up, which provided a very acceptable response with minimal waits. While computer
knowledgeable personnel will have not problems in moving data and information with this system,
our future goal is the development of software to make the system more transparent, easier to use,
intuitive for computer novices. This goal follows Moore’s recommendation (Moore, 1992) to make
high technology more acceptable to mainstream users.
An additional repeater station will be added to the southeast corner of the Good Farm to provide
100% coverage for the entire area. Currently 80% of the acreage is covered with three repeater
stations. The northwest repeater station was moved approximately 1500 meters north to provide
WLAN coverage for four commercial catfish ponds in a future research effort. The Paul Good
residence, the son’s residence and the son-in-law’s residence were provided Internet and WLAN
access using DSSS point-to-point links with distances of 150 m, 3500 m, and 10,000 m,
respectively from the base station. This access provides them the capability to monitor operations
remotely from their residences and to have Internet access.
Acknowledgements
The authors wish to acknowledge the help and valuable assistance of Mr. Kimber Gourley (ARS
technician), Mr. Wendell Ladner (ARS technician)and Mr. Whitt Clark (student worker) without
whom this project could not have succeeded as well.
References
Code of Federal Regulations. 1985. Title 47, Chapter I, Subchapter A, Part 15, Subpart C, Section 15.247.
Geier, Jim. 2002. Wireless LANs. Sams Publishing, Indianapolis, IN. p 345.
Moore, Geoffrey A. 1999. Crossing the Chasm: Marketing and Selling to High-Tech Products to Mainstream
Customers. Harper Collins Publishers, New York, NY, p227.
404
Precision Agriculture
