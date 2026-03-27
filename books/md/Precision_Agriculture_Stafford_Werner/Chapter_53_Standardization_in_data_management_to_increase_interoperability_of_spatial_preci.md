# Standardization in data management to increase interoperability of spatial precision agriculture data

*Source: Precision Agriculture (Stafford & Werner), pages 324-329*

Standardization in data management to increase
interoperability of spatial precision agriculture data
P. Korduan
Institute for Geodesy and Geo-Informatics, University of Rostock, Justus-von-Liebig-Weg 6, 18059
Rostock, Germany
peter.korduan@auf.uni-rostock.de
Abstract
This paper describes a method to standardize metadata for precision agriculture by using the
Content Standard for Digital Geospatial Metadata. An Internet based utility for collecting, changing
and providing metadata elements will be presented. Interested parties can download the extension
files and metadata examples for their own data management. Finally, a precision agriculture profile
was developed and will be provided as a data type definition to validate metadata files in extensible
markup language. The development of standardized and easy to use metadata elements should
improve the interoperability between precision agricultural software products and support
automated data retrieval and exchange mechanism.
Keywords: metadata, standardization, content standard for digital geospatial metadata, extensible
markup language, geographic information system.
Introduction
Metadata are data about data. They include data about availability of data, the fitness for use, the
access to acquire and the transfer of data. Metadata will be necessary for monitoring the use of data
resources, faster information access, less redundancy, application independence, data sharing
among applications, combining multiple data sets. In precision agriculture, many costly data sets
are produced. To maintain the investigation in this geospatial data, a common set of terminology
and definitions for documentation with metadata needs to be established. Even in precision
agriculture the amount of different types of data from different disciplines makes the use of meta
data necessary. The data in precision agriculture are very heterogeneous. In the German research
project Preagro (http://www.preagro.de), where a management system for precision agriculture to
increase the efficiency of farming and promote its environmental compatibility was developed,
more than 60 types of data sets occurred in almost 40 different formats.
Currently in practise, metadata are used infrequently. But effective data management has a high
potential to save cost in precision agriculture process. The registration of metadata is for the first
a time intensive process and an additional expense, but they can be partial captured automatically
and with increasing amount of data cost intensive manpower for searching, access, converting and
manage data can be saved. Beside are all components to handle meta data available as free software
products. Metadata are the presupposition for automated data processing. Furthermore metadata
advance the interoperability between software products and actors in the supply chain of plant
production and metadata help to accomplish the increasing demands for traceability through the
market. Based on research within the Preagro-project, a metadata model for an internet based meta
information system was developed. More than 50 scientists, 9 farmers and service providers from
different regions of Germany worked together to gather information on precision agriculture. The
collected data sets were described by metadata, stored in a database and provided in a meta
information system. The metadata elements were adapted to the wide spread metadata standard
Content Standard for Geospatial Metadata (http://www.fgdc.gov/metadata/csdgm) (CSDGM),
Precision Agriculture
323


---

(FGDC, 1998). The extended version will be presented as a precision agriculture profile, the so-
called Preagro-profile.
This paper describes the preconditions and methods for the development of a metadata model to
adapt and extend the CSDGM. The major results are compiled in a first draft of a Preagro-profile,
a service for further development of metadata elements, dynamically created extension files for
meta data capturing tools like Tkme (http://geology.usgs.gov/tools/metadata/tools/doc/tkme.html)
of the United States Geological Survey (USGS) and additionally thousands of metadata example
files in corresponding eXtensible Markup Language (XML) format.
Preconditions and methods
In the Preagro-project, more than 6500 spatial data sets from different categories and various
spatial and temporal expansion has been collected. To make it shareable a central internet-based
information system was designed and implemented. The geospatial data from the categories soil,
plant, yield, economy, ecology, geographic base maps and remote sensing were collected by
different scientists, sent to the server at the Institute of Geodesy and Geo-Informatics and described
with a set of uniform metadata. These metadata sets were the base for data retrieval, presentation
of search results, protection of data access and the capability for direct download of data packets.
It is possible to get information about new or changed data sets, also data subscription services and
the viewing of selected data sets in a Geo-Informationsystem (GIS) viewer.
The core of the developed database model is shown in figure 1. In this metadata model, a data set
is the central entity. This means, that a data set is the item that will be described with metadata. A
data set consists of one or more software depended files, e.g. *.shp, *.shx, *.dbf for ArcView, a
commonly used format from the Environmental Systems Research Institute (ESRI). All data sets
have spatial, semantic, temporal and personal relationships. In the developed relational database
model all this relations was bundled in the table meta space. Spatial metadata components describe
to which regions, farms or fields a data set belongs to. The semantic of data sets was described with
names for data categories and data types. Examples for temporal metadata are the time of
capturing, processing or archiving data. Personal relation was used for example to store metadata
about who has captured, processed or archived data. 1:1, 1:n and n:m indicate the different forms
324
Precision Agriculture
Informationsystem (GIS) viewer. 
 
 
 
Figure 1. Part of the relational metadatabase model in Preagro-project.


---

of relationships. One data set can occur more than one times in the meta space-table, e.g. to
combine the data set with more than one field. Each relationship has a coordinate in this meta space
(Bill & Korduan, 2000; Korduan, 2001). From there, a range in the meta space could be defined,
e.g. to allow or deny access to data. Defined terms from different levels of detail can be selected
in forms to query data sets in the meta database via an internet browser. Therefore the following
types of limitations are provided:
•
Category, type, format and creator of the data set
•
Region, farm, field and type of the field, projection of the coordinate system
•
Date, type of date, topicality, subscription
•
Format of result presentation.
However, the database format depends upon the application. Applications that will use the data
source must have knowledge of how to access it. Therefore, an existing and expandable standard
should be used (Korduan & Bill, 2002). Such a metadata standard is the CSDGM (FGDC, 1998).
Some metadata from the Preagro data model could be adapted to CSDGM metadata elements
directly. Extensions were created for metadata elements that have no equivalence in the standard.
In fact, it applies to the specific semantics of the metadata elements. Therefore, a new compound
element Preagro_categories was created. The hierarchical structure cover the elements such as
categories, data types and subtypes of data sets. To each of them, an adequate set of parameters and
attribute definitions were assigned. Parameters are metadata elements to describe the entire data
set. The attribute definition can be applied to define and validate the alphanumerical part of the
geospatial data. Therefor the name, type, domain, unit and description of the data was been defined.
Precision Agriculture
325
 
Figure 2. Example of the hierarchical schema to extend the profile in the compound element
Preagro_categories.


---

The most important parameters and attributes are mandatory; the others optional. In figure 2 an
example with new created metadata elements is shown. The first box includes data categories.
Some parameters for the data category applications are shown in the second box. Attributes for
applications was shown in the third box of the first row. The left box in the second row include the
data_types, which are in this case the application_types. For this level of metadata also specific
parameter for each type will be provided, in the example for N-fertilization. The right box include
examples of N-fertilization-attributes. The lowest level of metadata are for sub_types, in the
example for the tree different applications of N-fertilization. Sub_types have also meta data to
describe the parameter of the entirely data set and separate meta data to describe the attributes of
the specific data set.
Therewith all semantic metadata from the database in Preagro has been assigned to the CSDGM
in a standardized form. For export to XML-files, a server site PHP-script (http://www.php.net) was
developed. Additional to the metadata elements from Preagro, a set of data descriptors from the draft
for the LBS standard part 5 (LBS, 1998) which is based on the Agricultural Interchange Syntax
(ADIS) (http://www.iso.ch/iso/en/CatalogueDetailPage.CatalogueDetail?CSNUMBER=3247) (ISO
11787, 1995) was adapted.
About 6500 XML-files are stored in a directory and ready for querying or as examples for the
different types of data sets. The metadata elements and their structure are stored in a MySQL
(http://www.mysql.com) database and can be used through the service on the internet page of
precision agriculture network activity (http//www.preagro.de/Netzwerk). The service covers the
presentation of metadata elements for more than 100 types of data that occur in precision
agriculture. Metadata descriptions in German and English will be provided. Furthermore a Data
Type Definition (DTD), an extension file for Tkme and a metadata profile for CSDGM will be
generated dynamically from the actual set of metadata elements in the database. Suggestions to
extend or change the set of metadata are welcome and will be integrated.
Results
The research yielded the following results:
•
A German version of the CSDGM
•
A profile for precision agriculture metadata in English and German language
•
A XML-DTD conforming to the CSDGM precision agriculture profile
•
A dynamic service for metadata presentation, collection and editing
•
A Tkme extension file for direct usage in practise
•
Thousands of examples for more than 100 types of precision agriculture data
Discussion
CSDGM and the ISO/DIS 19115 (http://www.anzlic.org.au/asdi/metaiso.htm) (ANZLIC, 2002) are
important, worldwide standardization activities. The ISO standard should also be considered for
the development of a precision agriculture profile, but this standard is currently just a draft.
Moreover, the standard is more complicated and more difficult to implement than the CSDGM
(Huber, 2001). Similar tools and GIS that use this standard are hard to find. However, in the future,
the ISO/DIS 19115 will be the leading standard. The Open GIS Consortium
(http://www.opengis.org) already took the ISO Standard over as topic 11 in their abstract
specifications. If the ISO/DIS 19115 standard reaches its final status, there will be no problem to
convert CSDGM metadata documents to this standard. The FGDC is currently working on a profile
to adapt the CSDGM to the ISO/DIS elements.
The activities that were described in this paper are not a regular standardization process, but rather
a method to prepare regular standardization activity through the information community in
326
Precision Agriculture


---

precision agriculture. The profile developed cannot be considered to be complete, but it is a good
basis to use metadata elements to describe precision agriculture data in practice. Especially the
extension file for Tkme enables farmers to create metadata files with precision agriculture metadata
elements.
It would be ideal to make metadata available in many different formats to meet the needs of a great
amount of users. But the number is limited because financial constraints, technical reasons and
complexity of maintaining multiple formats. The dynamism in software development is yet another
reason to use standards and keeping content and layout as much as possible. The eXtensible
Markup Language is such a language in that content and layout can be defined independently.
XML-Tags are used to define the structure of content. This allows software to access the documents
in a meaningful way by using content information.
The XML-metadata files do not yet represent a meta information system, but they have all
conditions to support it. They are computer-readable. The documents can be stored in databases.
The use of eXtensible Style Language (XSL) makes it possible to present the metadata in a clear
and readable form for instance in the browser readable Hypertext Markup Language (HTML). With
eXtensible Style Language Transformation (XSLT) metadata documents can be translated in to
other standards or versions of standards. Another advantage in the use of XML metadata
documents is the existence of standardized query languages. XQuery (www.w3c.org), for
example, is a draft of the W3C at the moment, but is powerful because both full text search and
queries with consideration of document structure can be realised (Klettke & Meyer, 2002). With
the CSDGM Preagro-profile and the related XML Data Type Definition, all prerequisites are given
to establish a meta information system for precision agriculture data. The idea presented in this
article is to develop a methodology to collect metadata elements and to provide actual working
drafts for standards. It is also interesting to mention that the metadata elements can be used
immediately after definition.
Conclusions
A CSDGM profile for precision agriculture metadata was developed. The metadata elements are
stored in a database from which the documentation can be automatically generated for the web.
Interested parties can download the metadata documents and extension files to use for their own
data management in research projects and in practise. The development described in this paper
enables a broader application of standardized metadata for precision agriculture.
Acknowledgements
The research is part of the R&D project Preagro, funded by the BMB+F contract no. 0339740. The
author gratefully acknowledge this financial grant.
References
ANZLIC 2002. International Metadata Standard ISO/DIS 19115, Internet, Australia New Zealand Land
Information Council
Bill, R., Korduan, P. 2000. Meta information and management system for precision agriculture. In:
Proceedings of the 2nd International Symposium on New Technologies for Environmental Monitoring and
Agro-Applications, Agroenviron 2000, Trakya University Publications No 29, Tekirdag, Turkey, pp. 83-
91
FGDC 1998. FGDC-STD-001-1998, http://www.fgdc.gov/metadata/contstan.html
Huber, U. 2001. Metadaten in der Geo-Informatik, (Meta data in the geo-informatic), Fortbildungsseminar
Geoinformationssysteme, TU-München.
Precision Agriculture
327


---

Klettke, M., Meyer, H. 2002. XML & Datenbanken - Konzepte, Sprachen und Systeme, (XML & databases
- concepts, languages and systems). dpunkt.verlag Heidelberg, Germany
Korduan, P. 2001. Internet based meta information system and data storage service for Precision Agriculture,
In: Book of abstracts, 3rd European Conference on Precision Agriculture, edited by G. Grenier, S.
Blackmore, Montpellier, France, pp. 40-41
Korduan, P. & Bill, R. 2002. Adaption und Nutzung des Metadatenstandards CSDGM für Precision
Agriculture GIS, (Adaption and use of the meta data standard CSDGM for Precision Agriculture GIS).
In: Angewandte Geographische Informationsverarbeitung XIV - Beiträge zum AGIT-Symposium
Salzburg, Wichmann Verlag, Heidelberg, Germany, pp. 276-285
LBS 1998. LBS-Dokumentation, Version 2.0 - Kapitel IV Auftragsbearbeitung und Datenübertragung zum
Management-Informations-System, (Agricultural BUS System (LBS) documentation, Version 2.0 -
Chapter IV Order processing and data transfer to the management information system).
ISO 11787, 1995. Machinery for agriculture and forestry - Data interchange between management computer
and process computers - Data interchange syntax. http://www.iso.ch
328
Precision Agriculture
