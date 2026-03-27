# Pest management module for tree-specific orchard management GIS as part of the PRECISPRAY project

*Source: Precision Agriculture (Stafford & Werner), pages 292-297*

Pest management module for tree-specific orchard management
GIS as part of the PRECISPRAY project
A. Hetzroni1, M. Meron2 and V. Fatiev2
1Agricultural Research Organization, Israel
2Migal, Israel
amots@volcani.agri.gov.il
Abstract
Precision Horticulture encompasses variable-rate application of agrochemicals, nutrients, and
water, according to the needs of each plant. The specific needs are due to spatial and physiological
variability and stress conditions. Plant specific information tied to a decision support would allow
adjustment of inputs and increase economical efficiency in a sustainable manner. Managing plant
specific information matches the Integrated Fruit Production philosophy and ISO 14000
requirements of traceability as part of quality assurance.
An Orchard Management GIS (OMGIS) was developed as part of the PRECISPRAY project that
is aiming to develop a precision spraying system for horticulture. This system serves as the
depository of the orchard infrastructure and inputs. It supports pest control decisions and issues
the spraying order for the precision sprayer.
Keywords: precision spray, pest control, information technology, crop management.
Introduction
Contemporary sustainable agriculture is governed by restrictions on chemicals and certain
production practices. There is an apparent need for increased precision in the use of agrochemicals
and documentation (Thysen, 2000).
Precision horticulture encompasses variable-rate application of agrochemicals, nutrients, and water,
according to specific needs of each individual plant. These needs include water and nutrient status,
pest and disease infestation, fruit growth, plant stress, economic, and horticultural considerations.
Spatial variability of trees in the orchard is due to stationary and dynamic parameters. Static
variables would be: yield potential, tree vigor, soil characteristics, foliage volume, and tree size
(Coelho and Filho, 1999; Meron et al., 2000). Dynamic variables would be: pest and disease
infestation or pest-control measures. Conventional applications of inputs are either aimed to
provide for the worst case which results with wasting in over-dose; or aiming to provide for the
average needs - thus reducing waste, but resulting in under-treating parts of the orchard.
Variable rate treatment of the orchard by matching applied input to tree-specific requirements could
increase economic efficiency (Balsari et al., 1997; Ruegg et al., 1999; Roberson, 2000; Molto et
al., 2001; Plant, 2001). For this, reliable information regarding the individual plant is needed
together with data-handling, decision system, and a suitable applicator.
Integrated Fruit Production and ISO 14000 application for fruit quality requires data-handling and
information archiving (Habib et al., 2001; Opara and Mazaud, 2001; Sonka, 2001; Wall et al., 2001;
Golan et al., 2002). Horticulture management systems should include the requirement to maintain
product records from tree to market as part of quality assurance, together with management of the
necessary information for precision horticulture. Commercial GIS (Geographical Information
System) packages exist, but the cost combined with the need to tailor a specific application that
fits into the specific needs hold up the spreading of this technology (Runquista et al., 2001).
Precision Agriculture
291


---

A horticultural management system should serve as a depository for storing and retrieving all
information related to farm infrastructure, activities and events from establishment to current state.
It should be capable of receiving field data and able to report according to protocols (e.g., ISO
14000 report schemes, sprayer control protocol etc.). The data accumulated in the management
system, in conjunction with decision support system, can be used to provide operational directives,
such as issuing spraying instructions.
This paper describes an Orchard Management GIS that was developed as part of the PRECISPRAY
project which aims to reduce pesticide usage by precisely applying agrochemicals to match the tree
shape and volume (Van de Zande et al., 2001; Meron et al., 2003).
Methodology
A modular scheme was implemented, using standard development tools and software packages.
Threads and protocols were developed between the different components. All modules consisted
of commonly used software packages. Scripts were written to support data transfer protocols
between the packages.
The Orchard Management GIS (OMGIS) has four modules (Figure 1):
•
Application;
•
Spatial analysis;
•
Database;
•
Data entry (scouting).
Data integrity and compatibility is maintained in each of the modules. Integrity among the modules
is maintained through carefully designed protocols.
The application module was based on Arcview GIS© 3.2. (ESRI, Redlands, CA) The graphical
interface, augmented with scripts written in the Avenue language (ESRI), provided the tools
necessary to maintain the GIS elements and as the main console for the other modules.
Spatial setup
Farms and plot entities were defined within the application module. These regions were
cartographically defined and modified from survey data or by overlaying aerial photographs. These
292
Precision Agriculture
Spatial analysis
(Surfer™)
Scouting Data Entry
(MS Excel™)
Application
(Avenue™)
Decision support
system (SQL server)
Figure 1. System layout depicting the independent components.


---

maps allow spatial visualization of farm and plot border lines (Figure 2). In addition, information
such as address, phone numbers, and links can also be included. The plots are defined as entities
associated with and contained inside a farm, with attributes such as alias, crop, year of planting,
and between and in row spacing. Each plot consists of rows with assigned attributes such as row
number, crop variety, tree spacing within row, and total number of trees. Rows are automatically
generated using start and end points, total number and spacing, and are confined within a plot.
These can be altered by adding and cropping rows. The individual trees, which are automatically
generated within rows, have an attribute to indicate whether they actually exist. This attribute can
be altered when a tree is eliminated or replanted (Figure 3). Similarly, farm, plot and row attributes
are editable.
Precision Agriculture
293
 
 
Figure 2. General view of a farm with sub-plots.
 
Figure 3. Subplots: showing row (thin lines), trees (empty circles) and missing trees (full circle).


---

Pest scouting
Scouting sites (traps) are associated with a tree and can be defined only in its proximity. Attributes
that are associated with each trap vary according to the related pest. As a demonstration, attributes
associated with a scouting traps for pear psylla (Cacopsylla Bidens) include record date and
location as well as count of eggs in flower buds, count of nymphs in sepals, contamination of new
buds, count of adults in traps and further data (Figure 4). Scouting sites are defined in the
application module; they can be edited and deleted.
Pest scouting data was imported via an electronic form (Excel(tm), Microsoft Corporation,
Redmond, WA). Form generation is done in the main application module of OMGIS using Visual
Basic code (VBA) and macros. Once the form is generated it is independent of the application. The
form is filled and edited within its native application (Excel(tm)). Upon completion, the data that
it contains, is imported and integrated as part of the OMGIS. Scouting data can also be exported
back to an Excel worksheet as tabular data, or aggregated in a form of a pivot table.
Pest infestation maps, that depict spatial distribution of pests, are generated via an external program
(Surfer(tm) by Golden Software Inc. Golden, CO). Visual Basic scripts are implemented to control
the output. Contour maps are created using kriging interpolation (point, linear, slope=1, angle=0,
ratio=1) (Figure 5).
Spraying instruction
A major task of the OMGIS is to generate instructions for agro-chemical application. The decision
whether to perform the agro-chemical application is assisted by a decision support system
maintained by a SQL database. The supporting information includes information such as list of
agrochemicals and a database of approved application formulae against different pests, application
thresholds and methods, etc. The decision support module is not yet completed.
Spraying instructions are issued in several different modes. The instruction could be in a form of
printed spray order; or as a digital instruction set (the “spray order”) to be downloaded into the
applicator control. The level of details vary from general instruction that includes amount of
chemical to apply per plot; to the detailed rigorous instruction-set of the instantaneous amount to
be applied and distance to target at the specific point in space where the applicator is located.
294
Precision Agriculture
 
Figure 4. Plots showing trees with traps and trap capture data.


---

Discussion
The OMGIS is being exercised on an experimental horticultural farm. The farm and plots were
mapped. Partial aerial photographic coverage was available for this farm. Pest scouting data was
frequently collected and recorded via electronic form by a collaborating entomologist. Distribution
maps of pest infestation were generated and were used to support human decision concerning
pesticide application. The application module, at present, is maintained by the developing team at
Migal (Galilee Technology Center). Spraying orders are generated as a test bench, not yet as a
routine.
GIS systems, although common, are not used extensively. Operating a GIS database often requires
an expensively trained team. Such crew might not be available for direct handling of the farm
management. Therefore, although the application component is centered on a core of a GIS
application, a variety of packages, were harnessed to build the OMGIS. The software approach that
was implemented is taking advantage of different, widely used, commercial packages. Versatility,
ease of use, licensing costs, development expenditure, and quality of the output are some of the
criteria that determine the choice components that will eventually comprise the OMGIS.
Conclusions
Due the complexity of managing a GIS, breaking the application into modules enables distribution
of the application to simple and familiar utility programs, mainly data collection, that work
independent of the OMGIS. Correspondence between the applications is easily tailored via scripts,
thus reducing development and maintenance costs.
In this concept the core system such as spatial data and pest knowledge databases can be
maintained and serviced in regional or national service centers by trained personnel. Immediate
applications such as spatial data related to the farm, scouting forms, reporting and communication
to a chemical applicator can clearly be operated locally at the farm level.
Acknowledgements
We thank Dr. Reuveni, H. for advising and data collection. This project was funded by the
European commission, 5th framework program: Quality of Life and Management of Living
Resources, Contract No: QLRT-199-1630
Precision Agriculture
295
Figure 5. Infestation map of Cacopsylla Bidens nymphs in pear flowers.


---

References
Balsari, P., Tamagnone, M. 1997. An automatic spray control for airblast sprayers: first results. In: Precision
agriculture ‘97, Proceedings of the 1st European Conference on Precision Agriculture, ed. Stafford, J. V.,
Bios Scientific Publishers Ltd; Oxford; UK. 619-626.
Coelho, R. D. and Filho, M. A. C. 1999. Tensiometer readings and spatial variability applied to precision micro-
irrigation (citrus orchard). ASAE Paper No. 992214, American Society of Agricultural Engineers; St
Joseph, MI, USA.
Golan, E., Krissoff, B. and Kuchler, F. 2002. Traceability for food marketing & food safety: what’s the next
step? Agricultural outlook 288 21-25.
Habib, R., Nesme, T., Plenet, D., Lescourret, F., Hertog-MLATM and MacKay, B. R. 2001. Data modelling
for database design in apple production monitoring systems for a Producer Organization. In: Proceedings
of the Second International Symposium on Applications of Modelling as an Innovative Technology in the
Agri- Chain, Model-IT 2001, Ed., Palmerston North, New Zealand, Acta-Horticulturae. 467-482.
Meron, M., Cohen, S. and Melman, G. 2000. Tree shape and volume measurement by light interception and
aerial photogrammetry. Transactions of the American Society of Agricultural Engineering 43 475-481.
Meron, M., Van de Zande, J., R., Van Zuydam, R. P., Shragai, M., Liberman, J., Hetzroni, A., Andersen, P. G.
and Shimborsky, E. 2003. Tree shape and foliage volume guided precision orchard sprayer - the
PRECISPRAY, FP5 project. In: Proceedings of the 4th European Conference on Precision Agriculture, eds.
J V Stafford et al, Wageningen Academic Publishers, The Netherlands.
Molto, E., Martin, B. and Gutierrez, A. 2001. Pesticide loss reduction by automatic adaptation of spraying on
globular trees. Journal of agricultural engineering research 78(1) 35-41.
Opara, L. U. and Mazaud, F. 2001. Food traceability from field to plate. Outlook on Agriculture 30(4) 239-
247.
Plant, R. E. 2001. Site-specific management: the application of information technology to crop production.
Computer and Electronics in Agriculture 30(1-3) 2-29.
Roberson, G. T. 2000. Precision agriculture technology for horticultural crop production. Horticultural
Technology 10(3) 448-451.
Ruegg, J., Siegfried, W., Holliger, E., Viret, O. and Raisigl, U. 1999. Adaptation of spray volume as well as
dosage of pesticides to the tree row volume for pome and stone fruit. Obst und Weinbau 135(12) 1-12.
Runquista, S., Zhang, N. and Taylorb, R. K. 2001. Development of a field-level geographic information
system. Computers and Electronics in Agriculture 31(2) 201-209.
Sonka, S. 2001. Information technology aspects of identity preservation. Canadian Journal of Agricultural
Economics 49(1) 1-18.
Thysen, I. 2000. Agriculture in the information society. Journal of agricultural engineering research 76(3) 297-
303.
Van de Zande, J. C., Meron, M., Koch, H., Heijne, B., Shimborsky, E., Andersen, P. G., Shragai, M. and
Hetzroni, A. 2001. Tree shape and foliage volume map guided precision orchard sprayer: PRECISPRAY.
VI Workshop on “Spray Application Techniques in Fruit Growing”, Ed., Leuven, Belgium. 19.
Wall, E., Weersink, A. and Swanton, C. 2001. Agriculture and ISO 14000. Food Policy 26(1) 35-48.
296
Precision Agriculture
