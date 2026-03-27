# An n-tier system architecture for distributed agronomic registration applications based on Open Source components

*Source: Precision Agriculture (Stafford & Werner), pages 348-353*

An n-tier system architecture for distributed agronomic
registration applications based on Open Source components
G. Lemoine1 and P. van der Voet2
1European Commission, Joint Research Centre, IPSC-MARS, TP 266, I-21020 Ispra, Italy
2SYNOPTICS Integrated Remote Sensing and GIS Applications BV, PO Box 117, 6700 AC
Wageningen, the Netherlands
guido.lemoine@jrc.it
Abstract
Systematic registration of spatially and time-variant agronomic parameters is becoming a core
requirement both in European legislative frameworks as well as in a growing number of
specialised agronomic expert applications. Internet technology plays a key role in the replacement
of error-prone paper-based registration mechanisms through the provision of geo-positioning
applications on a variety of platforms communicating with a server infrastructure. A modern
client/server n-tier architecture, based on the Java 2 Enterprise Edition platform, which facilitates
the systematic storage of, and access to, agronomic “observables”, is described in this paper. A
prototype based on this architecture implemented with Open Source components is evaluated in
the context of the PLANT-Plus disease forecasting system for Phytophthora infestans in potatoes.
Results from tests of this system with a panel of growers in the Netherlands during the 2001
growing season are presented.
Keywords: client/server, standards, registration, open source, geo-information
Introduction
Modern agricultural management requires the frequent registration of a diverse set of location
specific observations, ranging in complexity from simple crop status reports to detailed soil and
plant sampling or disease diagnosis. Apart from their value as instant observables in a particular
context (e.g. management control, fertilizer recommendation, plant protection), these observables
have a considerable added value in expert models that operate at field or regional level (e.g. disease
prediction, yield forecasts, food safety assessment). This is particularly true if they can be
combined with regionalised variables, such as soil parameters, meteorological records and remote
sensing imagery. Currently, though, there are few efforts aimed at facilitating the standardised
collection of local and regional observables in such a manner that they can be easily made available
to support expert applications whose output quality rely on extensive observation data.
Registration of agronomic management practices, even in its simplest form, is often a burden to
non-experts and prone to introduction of numerous errors in the registration process. Replacement
of paper-based registration systems by networked geo-positioning and registration applications has
a twofold benefit: (1) data are captured immediately in digital format, which allow early stage rule-
based consistency checks, possibly resulting in feedback to the original supplier of the information
or to interested third parties and (2) binding of a registration server into a network of other thematic
data servers will accommodate novel agronomic applications that elaborate the various data
products in value-added information, which, in its turn, can be made accessible in the network.
This paper introduces the generic client/server architecture that is required to address each of the
two benefits outlined. After briefly outlining the functional components of the system, and the need
to adhere to certain standards, a prototype application is demonstrated that addresses mostly point
(1) in the above list. This prototype addresses the registration of Phytophthora infestans
Precision Agriculture
347


---

observations in potatoes, which are input to the PLANT-Plus disease forecasting system (Raatjes
et al, 2003). Evaluation results provided by PLANT-Plus users in the Netherlands during the 2001
growing season are analysed. In the discussion, future developments are briefly outlined.
Material and methods
Modern multi-layer (n-tier) client/server computer architecture has become the state-of-the-art
solution for facilitating distributed applications that rely on collaborative models of information
exchange. Adherence to the Model, View, Controller pattern (MVC, Stelting & Maassen, 2002)
prescribes the logical separation of the data (the Model) from the business or application logic (the
Controller) and the presentation logic (the View). In networked applications, the model tier is
typically implemented by a database or file server, the business and application logic by various
modules of the application tier and the presentation by the network (web) server tier.
Clients that access the MVC patterned server will bind with the relevant presentation server
modules in the View tier. Through its client-recognition mechanism, the View tier can decide on
serving the appropriate client applications, from simple text based interfaces (e.g. small mobile
devices) to full graphical user interfaces. At the same time, the logical structure of the server
remains sufficiently generic so that new application contexts, that address newly conceived ideas,
can be rapidly assembled.
The Java 2 Enterprise Edition (J2EE, Sun Microsystems, Inc., 2002) platform is ideally suited to
support modular n-tier systems with a full range of functional components. The J2EE is based on
the Java programming language, which provides additional application programming interfaces,
amongst others, for communication and elaborate graphical and image processing. J2EE modules
can be implemented as Open Source (OS) components, which are readily available in the public
domain. Use of Open Source J2EE components allows for low cost rapid prototyping and robust
medium scale application solutions. Example OS server components include the MySQL
(www.mysql.com), a popular relational database system for the implementation of the Model tier,
the JBOSS (www.jboss.org) application server to host the Controller tier and the Apache project’s
Tomcat web-server (jakarta.apache.org) which serves as the View tier. Alternatively, each of the
MVC tiers can be implemented with propriety software modules, depending on the scale of the
functional requirements of the application contexts.
A key issue in the actual component design is the adherence to open standards, especially with
respect to data formats and distributed services. The loosely coupled infrastructure of networked
data registration and data access services relies on effective exchange of information between
individual components. In the field of distributed geographical information systems, the
specifications defined by the OpenGIS consortium (www.opengis.org) are evolving as the de facto
standards that allow inter-operability between geospatial client/server applications which is
independent from the system architectures. Without going into further detail, the most relevant
standards for the prototype demonstrated in this paper are the so-called Web Map Service (WMS,
OpenGIS Consortium Inc., 2002a) and Web Feature Service (WFS, OpenGIS Consortium Inc.,
2002b) implementations.
The application context demonstrated with the prototype focuses on the input requirements of the
PLANT-Plus system. The dynamic disease forecasting model that forms the core of the spraying
advisory model requires, amongst others, the location of potato fields from participating growers
and the timely registration of crop growth information and observations on infections. In the
normal set-up, parcel locations are digitized from paper maps that are provided by the growers at
the start of the growing season. Crop growth parameters are provided by growers via fax or call-
in services and information on infections is registered by a dedicated network of professional
scouts. The prototype provides a complementary mapping mechanism for parcel locations and
allows on-line registration of the dynamic observations on growth and infection. Simple mapping
348
Precision Agriculture


---

functionality is provided as feedback to the growers. Additional objectives of the prototype testing
include the use of LANDSAT 7 satellite data for parcel localization with the WMS component of
the system and dynamic map generation with the WFS component.
A total of 15 PLANT-Plus users agreed to participate in the testing of the system. These growers
were all from the North-Eastern part of the Netherlands, which comprises a traditional starch potato
growing area. The participants were asked to comment on the core functionality of the system and
evaluate its ease of use in comparison to the traditional registration system. Additionally,
agricultural college students were asked to reflect on the system’s potential in similar application
contexts.
Results and discussion
An impression of the client-side of the prototype is given in Figure 1. Access to the system is
controlled through the user ID. The server’s authentication rules allow visualization only for user-
registered (private) data and the background satellite image, map features and information on
infections, which are considered public data. This was a key issue that needed to be addressed very
early in the experiment, as selected participants signaled their strong reservation to reveal user-
registered information to others.
The client consists of a simple JavaScript-based mapping tool, which provides zooming and
panning functionality for localization in the image, together with a form-based interface for
registering parcel details and dynamic observations. Newly registered parcels are painted as circles
Precision Agriculture
349
Figure 1.An annotated screenshot of the JavaScript interactive browser interface of the Dutch
language prototype.The image panel on the left (1) is a clickable satellite image fraction onto
which registered potato field centroids and Phytophthora outbreaks are mapped. Some
topographical features are overlaid.At (2) standard zoom and pan functions are accessible.Form
elements at (3) list the relevant geographical information and at (4) the attributes related to
selected potato fields or infection outbreaks.The lower part at (5) links to menu and logout
pages and list logging information.The original interface is in colour.


---

on the map, and information for selected parcels in the map is displayed in the form. The same
applies to infections, which are displayed as red squares in the map, which size reflects the severity
of the infection. Selecting an infection feature lists the relevant observation data in the form. All
registration data is streamed to the server, where it is stored in the database, and re-sent to the client
as part of the refreshed display. Other functionality relates to updating of the information, such as
editing and deleting of registered data.
The server-side WMS and WFS provide the client with tailor made image and feature output for
display. The WMS compiles the requested image, at the correct resolution, from a tiled version of
the resampled geo-corrected LANDSAT image. Zooming levels are set to correspond to 6.25 - 50
m pixel size. The feature output is controlled by scale settings which are stored, together with the
original features, in the data base. This ensures that large-scale features are only displayed at the
appropriate zoom level. At login, users are automatically centered over their postal code centroid.
The overall impression of the users at the end of the testing phase was very positive. The evaluation
of this reaction must take into account that all participants are experienced users of the PLANT-
Plus service, and tend to have foreword looking attitudes with respect to incorporation of new
technology in farming practices. Testers had relatively little difficulty with the mapping interface
for the localization of individual parcels, depending on the level of detail provided at the relevant
zoom levels. Simple geographical feature display, such as place names and major infrastructure
were generally sufficient for guidance. This is of particular interest, as a LANDSAT 7 image has
only moderate spatial resolution, but is currently the most economic satellite remote sensing
imagery available (at approximately 0.05 €/km2). For PLANT-Plus, approximate parcel location,
together with parcel size, is sufficient to guide scouts to parcels for inspections.
Interesting feedback from participants is their suggestion to register many more parameters than
those for which the client interface was designed. Actual spraying doses and timing, fertilizer
management information and parcel information for regulatory requirements are most frequently
mentioned. Comments received from the agricultural college panel point to parallel use of the
system approach in other crops, and address a number of technical performance aspects. Some of
these are outside the scope of the PLANT-Plus requirements, but point rather to a general farm
management software framework to be hosted in a client/server set-up. A solution of this kind is
well within the scope of the architecture presented, and will be the subject of future work.
A final demonstration of the relative success of the prototype were spontaneous requests from
private farmers in other parts of the Netherlands to participate in the test. To serve these requests,
the system was expanded with two additional regions in the south-western (Zeeland) and southern
cross-border area of the Netherlands and providing the same functionality.
In parallel developments, the use of more advance clients was already tested within the context of
parcel registration for CAP area-aid applications (Lemoine, 2000). Our work is currently
progressing along two lines: (1) the porting of client functionality to mobile GPS-supported clients,
effectively allowing real-time registration in situ and (2) the elaboration of the server-side
implementation with more advanced Open Source components. The latter focuses on the use of
spatial data bases (e.g. PostgreSQL, www.postgresql.org), serving of large scale ortho-imagery and
the incorporation of transaction management and secure data access.
More advanced aspects of the use of the n-tier architecture can be easily envisioned with the system
approach presented. It is relatively simple to expand, for instance, the PLANT-Plus set-up to
integrate actual information in the forecasting module and provide the advice directly on-line.
Within the context of CAP area-aid application, important progress is being made by EU Member
States in on-line registration and control systems that follow the same system architecture. Most
of the emphasis in those cases is focused on security issues and scalability. In precision farming,
the architecture can address the current lack of systematic archiving and exchange of outputs from
precision farming observations, such as input application and yield maps (Spangler et al, 2001).
350
Precision Agriculture


---

Standardised access to and re-use of these data bear particular relevance to evolving certification
schemes for food quality programmes.
At a regional scale, there is ample scope for detailed measurement and modeling applications that
are based on integration of terrain and environmental information (e.g. nutrient flow models, bio-
diversity mapping, agro-physiological networks, etc.). Deployment of the system architecture in
a number of thematic applications is currently being discussed.
Conclusions
We have successfully tested the use of advanced web-based registration services in a practical
agronomic context, with active participation of end-users. The results have been encouraging
further activities.
Increasing attention to food quality management, environmental monitoring and agricultural
logistics are likely to push towards the widespread use of distributed client/server architecture in
agronomy. A fundamental understanding of the main issues at stake (e.g. privacy, costing, user
response, value adding services) is therefore crucial. A pragmatic system approach, involving the
use of Open Source software, as presented in this paper can benefit functional system design,
address issues like scale problems, and probe the initial user acceptance in a straightforward
manner.
Acknowledgement
Java and J2EE are registered trademarks of SUN Microsystems Inc. The prototype development
and testing was carried out under JRC contract 17353-2000 with funding from the 2001 JRC
Innovation Competition Award. The authors wish to thank P. Raatjes and J. Hadders of DACOM,
Emmen, the Netherlands for their support with the PLANT-Plus system and participating growers
for their critical assessment of the prototype.
References
Lemoine, G. 2000. An interactive image and vector data server: Landsat 7 ETM+ case, Eurimage ETM+
Workshop, Frascati, Italy, 11-12 May 2000, http://mars.jrc.it/nsam/ii/etmserver.html
OpenGIS Consortium Inc., 2002a. Web Map Service Implementation Specification, OGC Document 01-
068r3, Version 1.1.1, 82 p. (http://www.opengis.org).
OpenGIS Consortium Inc., 2002b. Web Feature Service Implementation Specification, OGC Document 02-
058, Version 1.0.0, 105 p. (http://www.opengis.org).
Raatjes, P., Hadders, J, Martin, D., and Hinds, H., 2003. PLANT-Plus: Turn-key solution for disease forecasting
and irrigation management, in: Proceedings of the 3rd International Potato Modelling Conference,
Dundee, United Kingdom, 3-5 March 2003 (in press).
Spangler, A., Auernhammer, H., Demmel, M., 2001. Stimulating use of open communication standards in
agriculture (DIN9684 and ISO11783) with capable open source program library as possible reference
implementation. In: Proceedings of the 3rd European Conference on Precision Agriculture, edited by S.
Blackmore and G. Grenier, agro Montpellier, Montpellier, France, pp. 719-724.
Stelting, S., and Maassen, O., 2002. Applied Java Patterns, Prentice Hall, New York.
Sun Microsystems, Inc., 2002. Java 2 platform, Enterprise Edition, http://java.sun.com/j2ee/
Precision Agriculture
351
