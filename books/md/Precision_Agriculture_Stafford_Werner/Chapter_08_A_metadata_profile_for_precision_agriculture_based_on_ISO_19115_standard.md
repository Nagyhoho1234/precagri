# A metadata profile for precision agriculture based on ISO 19115 standard

*Source: Precision Agriculture (Stafford & Werner), pages 42-47*

A metadata profile for precision agriculture based on ISO 19115
standard
M. Backes, D. Dörschlag and L. Plümer
Institute for Cartography and Geoinformation, University of Bonn, Meckenheimer Allee 172, 53115
Bonn, Germany
backes@ikg.uni-bonn.de
Abstract
Precision Agriculture (PA) requires the accumulation of huge quantities of geospatial and object
related data. Different user groups are involved in this process: farmers, agricultural service
providers, as well as agronomists. They all need to collect or work with this kind of data. In order
to achieve sustainable data -management and -analysis, a higher-level information source for data
is required. The most sophisticated approach, ‘data about data’- or metadata - is regarded to be the
solution to the problem described above. Due to the diversity of users in the agricultural
community, a metadata standard is required that is public domain, popular, platform-independent
and flexible so that it can be adapted to PA. The standard complying with these requirements is the
ISO 19115-metadata standard, with its possibility of profile creation and hierarchical structure
composition. Using this standard reduces the expense of data survey and data administration to a
minimum. In this paper, a profile for PA, based on the ISO 19115 standard is proposed. Moreover,
a tool for creation and administration of metadata files, fulfilling the profile for PA, will be drafted.
Keywords: metadata, metadata profiles, ISO 19115, geoinformation, GIS
Introduction
As is generally known, gathering metadata is no novelty to science. Library card catalogues, book
reviews etc. have got a long tradition in supporting users to find the information they need by
means of metadata. Metadata is required to locate (find or discover useful data), evaluate (check
quality of data or possible restrictions in use), extract (order or download data) and employ (apply
and use data in e.g. GIS) the right data for the right purposes. By the use of metadata in connection
with catalogue services, data from other projects covering the same area of interest can be located.
This is a requirement for minimising the investment in data survey by avoiding redundant data
sampling or purchasing. In doing so, a minimum of data required for certain projects can be
achieved rapidly. Nevertheless, a bigger data basis may increase the quality of the analysis results.
Due to important analysis with many data samples from different sources, sometimes from all over
the world, the context of data should be explained in further detail. Research in PA sometimes
requires the gathering of large datasets from online catalogues (e.g. aerial photographs). However,
the most suitable information can be found much faster through the browsing of metadata (Bill &
Korduan, 2000). Especially at the start of new projects, the sustainable metadata gathering can be
advantageous as the study of spadework can be done without the support of former editors. To
achieve higher interoperability between datasets from different user groups, the standardisation of
communication is an indispensable requirement to access diverse data sources with different
geoinformation systems (GIS). Currently there are several standards for the description of
geospatial metadata. They exist at national and international level and are mostly incompatible with
each other (OGC, 2002). Table 1 shows the most common current standards for metadata.
Precision Agriculture
41


---

In 2002, the ISO 19115 was adopted as the final draft international standard (FDIS) by 27 nations
and organisations. The adoption as international standard (IS) is scheduled for May 2003 by the
International Organisation for Standardisation (ISO) Technical Committee 211. In the future, it is
likely that various efforts to collect and administer geospatial metadata will be based on this
standard. For example, GIS software producers such as ESRI have already integrated the new ISO
19115 standard into their geoinformation systems, or have at least provided an option to adopt it.
Modern agriculture also accumulates vast quantities of geodata, but so far the commonly used
metadata standard for this application is the Content Standard for Digital Geospatial Metadata
(CSDGM) standard from the Federal Geographic Data Committee (FGDC). The potential of the
new ISO 19115 metadata standard for the application in PA is discussed in this paper and its
advantages are pointed out. From the geodata- and software producer’s point of view, there will be
a necessity to assimilate the standard into their systems. They will provide conversion filters for
the currently used metadata files to guarantee sustainability and the support for an easy transfer
of older metadata into the new standard. One compelling reason for this is that organisations such
as the Open GIS Consortium (OGC), the American National Standards Institute (ANSI) and the
Comité Européen de Normalisation (CEN) will work on the ISO 19115 standard in preference to
proprietary metadata projects. The objective of this paper is to introduce a PA profile conforming
to ISO 19115-metadata standard and drafting a tool to administer such data.
Specification of an ISO 19115 conforming Precision Agriculture profile
The final draft international standard (FDIS) of the ISO 19115 issued 17 November 2002 was the
initial idea for this paper. A profile for the application in PA was worked out. The required core
elements for the metadata profile presented for PA have been extracted form information
gathered in interviews within scientific working groups having PA background and the experiences
of the authors according to PA related geodata (Table 2). However, the PA profile presented is not
supposed to be understood as a final result, but as a strong and kind of state-of-the-art basis for
discussions.
Based on the PA profile and the ISO 19115 metadata standard, an Extensible Markup Language
(XML) schema definition file (according to the up-to-date XML schema available form the W3-
Consortium) (W3C-Consortium, 2003) was created. This Extensible Schema Definition (XSD) file
42
Precision Agriculture
Table 1. Metadata standards for geodata.*
Organisation
Standard
Scope
Year of publication
Federal Geographic 
FGDC-STD-001-1998 
USA / Global
1998**
Data Committee (FGDC)
(CSGDM)
Open GIS Consortium 
Abstract Specification,
Global
1999***
(OGC)
Topic 11: Metadata V.4
Comité Européen de 
CEN / TC 287 Env 12657
Europe
1999***
Normalisation (CEN)
Dublin Core**** (DC)
DC Metadata
Europe
1998
* This table is not exhaustive; there are several more proprietary standards available
** Harmonizing activities with the ISO TC / 211 19115 committee since 1997
*** The project was abandoned in favour of the ISO 19115 initiative
**** Not for use in geodata only / The geodata project of Dublin Core was abandoned in 
favour of the CEN initiative


---

provides parsing abilities to the tool for validation purposes and for the aim of generating new
metadata profile files which conform to ISO 19115. They will be saved in XML file format. As
mentioned earlier, ISO 19115 provides the possibility to create user group oriented profiles. For
the special requirements of the PA community, a specific profile was derived from the ISO 19115
(Table 3). The profile presented contains the core elements that were considered to be appropriate
for PA. The core elements mentioned belong to three usage indicators of ISO 19115. There are
mandatory elements provided (M), required in every possible metadata profile conforming to ISO
19115. The conditional elements (C) are mandatory, if certain conditions described in the standard
appear. For instance, the metadata language element is mandatory if the language is not defined
by the encoding, it is optional otherwise. Additionally there are optional (O) elements to be filled
out. To meet all demands of this PA profile, all core elements are mandatory.
Implementation of the PA profile
In this context a tool - MetaFARMER- was programmed to read XSD files containing the profile
for generating and administrating metadata files in conformation with ISO 19115. Basically,
MetaFARMER consists of a form to enter the required metadata. Furthermore, optional (O)
elements can be hidden in that form and the validation of the existing files can be realized. Besides,
it is platform-independent which is a relevant point when using MetaFARMER in non-MS
Windows environments. Moreover, it can integrate further profiles or even further standards based
on XSD, so validation checks with other standards are possible without leaving to any
complications. The programming work for MetaFARMER to gather user oriented, ISO 19115
conforming metadata was done in a JAVA 2 environment, using the Sun Microsystems Software
Development Kit (SDK) 1.4.1_01. JAVA is an platform independent programming language. It was
developed by Sun Microsystems and has recently become very popular in the Internet. Nowadays
it is also supported by software producers such as Microsoft and Borland and it is available for free.
Precision Agriculture
43
Table 2.Proposal for important elements for a PA profile based on ISO 19115 metadata standard.
Administration information:
•
Detailed contact information (Information on persons, subgroups, participant institutions,
working groups, etc.)
•
Maintenance information
•
Privacy / issues (Triple A [Access,Authorisation,Authentication])
Data related information:
•
Abstract / general description of: data / metadata / distribution
•
Information concerning the producer of data
•
Date of birth of data
•
Data format
•
Abbreviations and units
Spatial information:
•
Coordinate system, projection information
Extended (Expert) information:
•
Gathering methods etc. (e.g. sensors used)
•
Software package used / Software required to use data


---

44
Precision Agriculture
Table 3. Core elements of ISO 19115 conforming profile for use in PA environment.
Location of the Element in ISO 19115 :
(Class.MemberVariable > Variable type (as it is a class) ...)
Abbreviations used:
Usage indicators:
(M) = Mandatory elements, (C) = Conditional elements, (O) = Optional elements;
Package identifier (its normative Reference):
MD_ = Metadata (ISO 19115) , CI_ = Citation (ISO 19115), EX_ = Extent (ISO 19115)
Dataset title [Name of dataset; e.g. pa.shp] (M) 
(MD_Metadata.identificationInfo > 
MD_Identification.citation >  
CI_Citation.title) 
Keywords to the dataset [e.g. weeds, patch sprayer 
etc.] (O) 
(MD_Metadata.identificationInfo > 
MD_Identification.descriptiveKeywords > 
MD_Keywords.keyword) 
Abstract describing the dataset [e.g. This dataset 
describes the borders of field No. 8] (M)  
(MD_Metadata.identificationInfo > 
MD_Identification.abstract) 
Dataset responsible party [Persons, Organisations, 
etc responsible for the creation of this dataset] (O)  
(MD_Metadata.identificationInfo > 
MD_DataIdentification.pointOfContact > 
CI_ResponsibleParty) 
Dataset reference date [e.g. published 15 June 2003] 
(M) 
(MD_Metadata.identificationInfo > 
MD_Identification.citation > CI_Citation.date) 
Environmental Description [Software, OS etc. used] 
(O) 
(MD_Metadata.identificationInfo > 
MD_DataIdentification.environmentDescription) 
Dataset topic category [default value in ISO 19115 = 
farming] (M) 
(MD_Metadata.identificationInfo > 
MD_DataIdentification.topicCategory) 
Progress of Data [codelist: e.g. completed, planned 
etc.] (O) 
(MD_Metadata.identificationInfo > 
MD_Identification.status > MD_ProgressCode) 
Data language [language(s) used in the dataset] (M) 
(MD_Metadata.identificationInfo > 
MD_DataIdentification.language) 
Maintenance Information [Information about the 
scope and frequency of updating] (O) 
(MD_Metadata.metadataMaintainance > 
MD_MaintenanceInformation. 
maintenanceAndUpdateFrequency) 
Metadata point of contact [Communication contact] 
(M)  
(MD_Metadata.contact > CI_ResponsibleParty) 
Distributor Contact Information [Distributors 
information] (O) 
(MD_Metadata.distributionInfo > 
MD_Distribution.distributor > MD_Distributor) 
Metadata date stamp [date that the metadata was 
created] (M)  
(MD_Metadata.dateStamp) 
Distribution format [e.g. ISO 9660 / cdRom] (O) 
(MD_Metadata.distributionInfo > 
MD_Distribution.distributionFormat > 
MD_Format.name and MD_Format.version 
Geographic location of the dataset (by four 
coordinates or by geographic identifier) (C) 
(MD_Metadata.identificationInfo > 
MD_DataIdentification.extent > EX_Extent > 
EX_GeographicBoundingBox or 
EX_GeographicDescription) 
Reference System [e.g. Transverse Mercator] (O) 
(MD_Metadata.referenceSystemInfo > 
MD_ReferenceSystem) 
Data character set [e.g. utf8] (C) 
(MD_Metadata.identificationInfo > 
MD_DataIdentification.characterSet) 
Spatial representation type [e.g. grid / vector] (O) 
(MD_Metadata.identificationInfo > 
MD_DataIdentification.spatialRepresentationType) 
Metadata language [language used for documenting 
metadata] (C)  
(MD_Metadata.language) 
On-line resource [e.g. http://www.ecpa-berlin.org] (O)
(MD_Metadata.distributionInfo > MD_Distribution > 
MD_DigitalTransferOption.onLine > 
CI_OnlineResource) 
Metadata character set [Coding standard e.g. uft8] 
(C) 
(MD_Metadata.characterSet) 
Constraint Information [codelist: e.g. restricted] (O)
(MD_Metadata.metadataConstraints > MD_Constraints 
Other Constrains (C)  
(MD_Metadata > 
MD_LegalConstraints.otherConstraints) 
 


---

Discussion
Regarding the survey and administration of geodata, a development towards an international
standardisation of metadata has taken place. The global players in geoinformation systems and
geoinformation science have already come to terms with common and forthcoming standards for
geospatial metadata. For example the market leader in geoinformation systems, ESRI, provides an
ISO 19115 Wizard (ISO-Wizard) in its catalogue system ArcCatalog (ESRI, 2002). Unfortunately,
the validation of metadata conforming to ISO 19115 standard has not yet been implemented. The
metadata files are still validated by the Document Type Definition (DTD) of the Content Standard
for Digital Geospatial Metadata (CSDGM) by the FGDC. Meanwhile many organisations such as
the ANSI or the CEN as well as the OGC have stopped working on their own proprietary
standardisation initiatives in favour of a combined effort with ISO. It is still uncertain whether the
scope of the presented PA metadata profile is large enough to solve the major metadata problems
for PA. However, for now PA users have got a basic profile for ISO 19115 meeting their
requirements, and a simple tool to produce adequate metadata. The elements in the standard
regarding data quality aspects were left out in this consideration because of the complexity of
geodetic and geoinformation related expert knowledge required to complete these particular
elements. As privacy issues may play an important role for some users, this topic has been
integrated into the core profile as well (Table 1, Table 2). Metadata could be the basis for access
control of e.g. Web Feature Servers (WFS) or Web Mapping Services (WMS), because they will
be able to identify the requested datasets restrictions by its metadata. Nevertheless copyright
violations cannot be prevented by metadata itself. Once data is handed over to third party users,
direct publication control is also handed over. As pointed out in Figure 1, the ISO 19115 standard
enables user groups to define extended metadata elements for their profiles in order to meet their
requirements best. Creating extended elements is a powerful possibility to adapt the metadata
standard to special interests and focuses. This ability was not needed for the profile presented, but
may be necessary to integrate interests that have not yet been considered.
Precision Agriculture
45
ISO-19115 Metadata 
(Comprehensive  
metadata profile) 
Extended metadata
ISO-19115 Metadata  
(Core metadata  
components) 
Profile for PA
Figure 1. Metadata community profile and extended metadata (modified according to ISO FDIS
1377).


---

Conclusions
Within precision agriculture, metadata-containing geodata is collected. The metadata profile
provided in this paper, for metadata according to PA, matches the expectations of the shortly
available ISO 19115 metadata standard. The profile created will provide a possibility for the PA
community to create metadata files according to its requirements in a simple and sustainable way.
The presented tool for entering metadata information (MetaFARMER) fits the standard in a flexible
way. Future adoption or extension of the profile presented is possible.
Acknowledgements
We would like to thank Udo Quadt for his support.
References
Bill, R., Korduan, P. 2000. Meta Information and Management System for Precision Agriculture. In:
Proceedings Agroenviron 2000, Tekirdag/Turkey, pp. 83-91.
Environmental Systems Research Institute, Inc. (ESRI). 2003. [http://www.esri.com/metadata]
Federal Geographic Data Committee (FGDC). 1998. FGDC-STD-001-1998, Content Standard for Geospatial
Metadata (CSDGM).
International Organisation for Standardisation (ISO). 2002. ISO/TC 211 GeographicInformation / Geomatics,
FDIS 19115 N 1377.
Open 
GIS 
Consortium 
(OGC). 
2002. 
OGC´s 
Role 
in 
the 
Spatial 
Standards 
World.
[http://www.opengis.org/datasheets/20010225.TS.Stds.htm]
World 
Wide 
Web 
Consortium 
(W3C). 
2003. 
XML 
schema 
working 
group.
[http://www.w3c.org/XML/Schema].
46
Precision Agriculture
