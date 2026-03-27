# Basics of a Geographic Information System

*Source: Precision Agriculture Basics (Shannon), pages 41-66*

4
components of a GIS
Data Layers
A data layer is a geographic representation of a 
specifi ed type of object. All real-world objects can 
be mapped as a feature within a data layer. The 
word “object” is a term that refers to real world 
physical things or identifi able actions. The word 
“feature” is a term that refers to the representation 
of an object on a map.
For example, in agriculture a fi eld boundary is 
an important object because it defi nes outer borders 
of the production area (Fig. 4.1). Each boundary 
object would be represented by a polygon feature 
displaying the shape of a fi eld. An example data 
layer might be all the fi eld boundaries for a specifi c 
grower. A data layer can contain one fi eld bound-
ary or thousands of fi eld boundaries, but the data 
layer would not include any other type of object 
except for fi eld boundaries.
Another important object in agriculture is tile 
lines, which would be represented by lines show-
ing the direction and length. Soil sample locations 
would be an example of georeferenced action. Soil 
sample locations are not objects, but are physi-
cal locations at which some action took place and 
therefore can be a point feature on a map.
These three examples are listed because features 
in a data layer are represented by either a point, 
line or polygon. Displaying all three of the example 
data layers together in a GIS creates a digital map. 
A data layer has two components: a map compo-
nent and an att ribute table. 
Map Component
The map component made up of the point, line 
,and polygon features that represent objects in the 
real world. Point features represent those objects 
in which the location alone is needed; lines repre-
sent those objects which the location and length is 
T. Brase, West Hills Community College, Coalinga, CA 93210-1399. * Corresponding author (terry@
brasegis.com).
doi: 10.2134/precisionagbasics.2016.0119
Copyright © 2018. American Society of Agronomy, Crop Science Society of America, and Soil Science 
Society of America, 5585 Guilford Rd. Madison, WI 53711, USA. Precision Agriculture Basics. D.K. 
Shannon, D.E. Clay, and N.R. Kitchen (eds.)
Basics of a Geographic 
Information System
Terry Brase*
chapter Purpose
Geographic Information Systems (GIS) is a broad-encompassing term used for software that has 
the capacity to conduct analysis and create maps using geospatial information (i.e. data that has 
a known geographic location). Geographic Information Systems has been around since the 1960s 
but was a well-kept secret, used mainly by large corporations or research institutions. It did not 
become a mainstream technology until the Global Positioning System (GPS) became available in 
the early 1990s. the combining of the GIS, GPS, and variable-rate equipment technologies pro-
vided growers the opportunity to display maps and apply variable-rate treatments. the purpose 
of this chapter is to provide the components of GIS, functions of GIS, qualities of GIS, and strength 
and weaknesses of different systems.
Published online May 9, 2019


---

38
needed; and polygons are used to represent objects 
in which location and area are needed (Fig. 4.2). 
It is possible that an object could be represented 
by any of the three types of features depending 
on its use. Using an orchard as an example, each 
tree could be represented by points, rows of trees 
could be represented by lines, or blocks of trees as 
polygons. The selection is up to the person creat-
ing the layer and will be based on the type of data 
collected and how best to visualize the informatio.
One of the most important aspects of the map 
component is that each data layer is georeferenced 
so they align with other data layers. The topology 
or map geometry of a data layer allows each part 
of the data layer to have a known location, which 
allows the aligning of the data layers.
Attribute Table Component
Attributes are those characteristics of interest or 
concern for a specified data layer. These attributes are 
in the form of data values that have been collected for 
objects in the real world and need to be associated 
to a feature on a map. The attribute table is an orga-
nized matrix within the data layer for the purpose 
of storing this data. In most GIS programs, it can be 
displayed as a database record sheet or a spreadsheet 
with rows and columns. Each row within the matrix 
stores attributes (or characteristics) of a specific fea-
ture and may be known as a “record”. Attributes are 
stored in columns within the matrix and commonly 
known as a “field”. A cell is the intersection of a col-
umn and a row and represents one piece of attribute 
data for a specific feature.
Figure 4.3 is a data layer of counties within the 
state of Colorado. Shown is a map of the counties 
(the feature) and the underlying attribute table. 
There is one selected feature in the map that is 
highlighted in blue; the record for that county is 
also highlighted in blue within the attribute table.
Figure 4.4 is a close-up of the attribute table in which 
you can see the highlighted row. This highlighted row 
is the record for the highlighted county and includes 
county data for each  attribute.
Each column represents an attribute or charac-
teristic of the county (Fig. 4.5). Column “Name1” 
is the name of each county. Another column is 
“households” which is the numbers of house-
holds in that county. An attribute table can have 
hundreds or thousands of attribute columns, 
limited only by the data collection and entry pro-
cess. Attribute tables that rely on manual entry 
(somebody typing in the information) are usually 
smaller than attribute tables created by automated 
data collection (like in a yield monitor).
Attribute values are usually defined by the type 
of data that it is. The most common types of data 
are: numerical, text, date, and true or false. Numeri-
cal data refers to real numbers (those that are used 
in calculations). Phone numbers are an example 
of text since they are not appropriate to include in 
mathematical formulas. Date data can range from 
year to specific day to a specific time stamp. True 
or False refers to data in which there is only two 
choices: on or off, yes or no, true or false, etc.
Functions of a GIS
The attribute table and map components of a GIS 
allow for several important functions that make it 
valuable for users. Most GIS programs will have 
these functions, and this ability is a defining char-
acteristic of an effective program.
Display of Data
 The most basic function of a GIS is the display 
of data layers, aligning them together to make a 
Fig. 4.1.  In a GIS the real world is modeled (or mapped) with 
a series of data layers.  Each data layer represents one type 
of real world object.  (Source: Henrico.us Geographic Infor-
mation Systems)
Fig. 4.2. This example map of a lake, uses points to represent 
locations of wells; line to represent the length and location of 
streams; and a polygon to represent the area and location 
of a lake.   


---

39
map. Each data layer has properties and settings 
that allow the features to be symbolized differ-
ently and labeled. Buttons and tools within the 
map view allow the user to “zoom in” or “pan” to 
make the map dynamic and interactive.
Storage of Data
Data is stored within the attribute table of each 
data layer. This data was collected using auto-
mated sensors or added to the table using the GIS 
editing. This allows a GIS to store thousands of 
data values for unlimited map features.
Retrieval of Data
 Access to data values for each attribute of each 
data layer feature is a key function of a GIS. It is 
important to point out that these data sets can be 
huge, and there needs to a method of viewing infor-
mation from a specified spatial region or attribute 
range. Retrieval of data is often referred to as query.
Fig. 4.3.  Each of the purple polygon features in this data layer represents a county in the state of Colorado. This is 
the map component of the GIS. The matrix of rows and columns is the table component of the GIS.  Each row holds 
information about one of the features.  The county that is highlighted in the table is also highlighted on the map. 
(Source: Brase ArcGIS)
Fig. 4.4.  The row that is highlighted is for the county of Boulder, which had a population in 1990 of 225339.  Pop1990 is an 
“attribute”; 225339 is an “attribute value”.   (Source: Brase ArcGIS)


---

40
Manipulation of Data
 The data as it is entered into the database 
may not be in a form that is ready to use or that 
is functional for analysis. Data often needs to be 
manipulated for accuracy and usability.
Analysis of Data
Once the data has been retrieved and manip-
ulated, advanced functions are used to analyze 
the data. This function summarizes, combines, 
compares, and establishes relationships between 
layers of data.
Presentation of Data
This function is different than the “Display of 
Data” which creates a map. Presentation of data 
creates a layout which makes use of multiple maps, 
charts, and narratives to create a unique and pro-
fessional interpretation of the data.
 
Qualities of a Geographic  
Information System
Robust is a term to describe the number of func-
tions and capabilities within the software. Some GIS 
software programs concentrate on mapping, while 
others concentrate on data management. In preci-
sion farming it is important to select a program that 
meets your immediate and projected needs. A truly 
robust GIS will have hundreds of tools for editing, 
manipulating, and analyzing data.
Intuitiveness is a term that describes how easy 
the interface of the GIS is to operate by the user. 
This includes the icons, processes, and the layout. 
The more intuitive a GIS is, the more natural it is 
for the user to learn and use.
Scalability of a software refers to the multiple 
levels that software has to meet the various needs 
of users. Some users will be strictly viewing spa-
tial data, while other users will be doing advanced 
analytics. For the person viewing data, a robust GIS 
might be overwhelming and many tools would be 
unused. For the person wanting to do advanced ana-
lytical, a basic GIS would not have the capabilities 
needed by the user. Several GIS companies allows 
the purchase of several levels of their software. For 
example, ESRI (a major GIS company) offers: Arc-
GIS Basic, ArcGIS Standard, and ArcGIS Advanced, 
depending on the level of need of the user.
Using Geographic Information Systems to 
Solve Problems
Geographic Information Systems have become a 
broad set of software that ranges from simple map-
ping software to advanced analytical software. It 
Fig. 4.5.  The map and table are interconnected. Basi-
cally the table is providing information about the map 
features. The spatial data in the map is tied to the attri-
butes in the table (Source: http://www.geog.ucsb.edu/).
Fig. 4.6.  Mapquest is a GIS with a specific function, determining route.  The user is allowed to set some parameters which results 
in a listing of roads to get to final destinations.  Many of these examples of GIS are similar in appearance; a map view window 
with a panel for displaying the list of data layers and settings (Source: MapQuest).


---

41
has become common and almost transparent for 
people using applications that include a GIS with-
out realizing it. Some examples are listed here.
Mapquest is an online service for finding 
addresses and calculating route directions (Fig. 4.6). 
It uses data layers of roads, interstate exits, county 
and state boundaries, aerial imagery, and points of 
interest to create a map. Each data layer has many 
attributes; for example the road data layer includes, 
speed limits, one way traffic, and street names 
that is used for calculating route and time to des-
tinations. Points of interest have attributes of name, 
type of point, and contact information so the user 
can search for useful stops, such as a gas station 
on the route. This is an example of a very narrowly 
focused GIS without a wide range of functions.
Google Earth is an online service that can map 
data layers on a 3-D surface of earth imagery (Fig. 
4.7). It has the flexibility to add and view a selec-
tion of preloaded data layers, and it also allows the 
user to add their own data layers using a format 
known as.kmz. Its main value is its accessibility 
and ease of use for the general public.
ArcGIS is a commercial GIS (Fig. 4.8) which is 
used for mapping and analytical functions in the 
health, agriculture, emergency services, weather 
and/or climate industries. It holds a major mar-
ket share for worldwide GIS use and is considered 
as one of the most robust GIS available. It accepts 
many different types and unlimited number of 
data layers. It has hundreds of tools that can be 
used to manipulate and analyze data layers. If 
there is not a tool available for a specific analysis, 
it allows a user to create their own tools using a 
programming language called Python.
SMS Advanced is a precision agricultural GIS that 
has many of the same features and functions of a 
commercial GIS, but has tools focused on agricultural 
applications (Fig. 4.9). In comparing SMS to ArcGIS, 
SMS automatically calculates acres for field polygon 
features, whereas ArcGIS requires the use of a specific 
tool. SMS will average several years of yield data with 
the click of a single button, whereas ArcGIS requires 
multiple steps and tools. However, overall SMS has a 
limited number of analytical tools compared to ArcGIS.
Mapping and Geography
A large part of precision farming is the use of 
digital mapping. Understanding mapping and 
geodesy is fundamental to the analysis and inter-
pretation of georeferenced spatial data.
Mapping
Maps are models of the real world. Real world 
objects are represented on a map using various 
points, lines, or polygon shape features (Fig. 4.10). 
A legend is used to identify what each represents. 
Color can also represent different characteristics 
or attributes.
Real world objects that are commonly repre-
sented by points are cities, trees, or buildings. 
Fig. 4.7.  This is a base image of the Midwest United States in Google Earth.  Viewing this reference map as a 3D topographi-
cal map is also possible  (Source: Google Earth).


---

42
Point features show only location of an object; it 
does not show length or area.
Real world objects that are commonly repre-
sented by lines are streets, tile lines, or streams. 
Line features show only the location and length of 
an object, but does not show area.
Real world objects that are commonly repre-
sented by polygons are cities, field boundaries, 
or plots. Polygon features show the location and 
area of an object.
The choice of how an object is represented on 
a map is dependent on the purpose of the map. 
Using Fig. 4.11a as an example, trees are dis-
played as points. At the degree of detail of the 
map, the purpose is only to show the location of 
the trees. In Fig. 4.11b trees are displayed as poly-
gons because the purpose is to show the relative 
size of each tree.
Fig. 4.8.  ArcGIS is a very advanced GIS with many tools and 
multiple applications.  The graphic shows a map of a water-
shed within a national park (ESRI).
Fig. 4.9.  Shown in this SMS map is a yield map with a legend 
of yield values on the right.  On the upper left is a listing all 
data layers available to the user  (AgLeader).
Fig. 4.10.  A map should model the real world.  It is not meant 
to look like the real world, but rather it uses drawn features 
to represent objects in the real world.  The graphic on left is 
a map that uses point, line and polygon features to represent 
objects (Creative Commons Attribution-Share Alike 3.0).
Fig. 4.11. A. This example of a map shows the detail of a har-
bor.  Polygons are used to represent land areas and ownership 
plats, with lines to represent streets.  Within the area enclosed 
by the red square is a park which uses points to represent trees. 
Points were used because the size of trees was not important 
in this map, only the location.    (Source: Brase ArcGIS ) B. This 
map of the inset shows more detail of the park.  In this map, 
the trees are represented by polygons in order to show rela-
tive size differences.   


---

43
Characteristics of Geographic 
Information System Maps
The accuracy of the maps is dependent on the 
creator and the method of creating the mapped fea-
tures. Specific map concepts that define the quality 
and accuracy of the map include “paper vs. digital, 
georeferencing, resolution, and data formats.
Paper versus Digital Maps
“Hard Copy” is used to reference printed mate-
rials or resources that a person can touch and 
hold. Examples are paper maps (Fig. 4.12), atlases, 
or paper road maps.
“Digital” refers to data, materials, resources and 
other things that are in an electronic format used 
in a computer. Digital maps (Fig. 4.13) are viewable 
and created on a computer. Digital maps are flex-
ible and dynamic, with the user determining how 
the map is displayed, the scale, and the specific 
features that are included in the map. GIS can be 
used in analysis and manipulation of digital maps 
which make them very powerful tools.
Georeferencing
Georeferencing is the process of associating 
geographic coordinates to a digital map so that it 
aligned properly “to the world” (Fig. 4.14). Georefer-
encing allows two different digital maps to properly 
align with each other (Fig. 4.15). Not all digital maps 
are georeferenced. However most maps in preci-
sion agriculture have been created with GPS which 
calculates coordinates as the data is being collected 
and are therefore georeferenced. Georeferencing is 
a key concept that underlies all GIS functions.
Resolution
In paper maps, the amount of detail is often 
defined by the scale. In digital maps, when dis-
cussing the amount of detail, “resolution” is 
commonly used. Resolution is a computer term for 
detail and can be applied in many different ways 
to digital maps. Several types of resolution are 
introduced here, with a more detailed description 
after additional concepts GIS have been covered.
Thematic Resolution is the detail with which 
attribute data is categorized for display.
Spatial Resolution is the detail with which the 
features within a map are created.
Temporal Resolution is the detail with which a 
series of map data has been created over time.
Fig. 4.12.  A paper map is static and cannot be manipulated 
other than physically such as stick pins   (Source: https://flic.
kr/p/aDSYZf).
Fig. 4.13.  A digital map can be manipulated including the 
user’s choice of features and displaying it in different the-
matic colors or as the map on the left in 3-D (ESRI).
Fig. 4.14.  A digital GIS map is made up of many data 
layers.  Each layer contains one type of feature.  Georefer-
encing is what allows each layer to be stacked up on top of 
each other in its proper space.  Another way of saying this 
is that they are aligned to their proper spot in the world  (By 
United States Geological Survey [Public domain], via Wiki-
media Commons).
Fig. 4.15.  Shown is a digital map laid on top of an aerial 
image.  Notice how they align perfectly.  This is because both 
layers are georeferenced and so are aligned   (Upper Mid-
west Environmental Sciences Center - U.S. Geological Survey).


---

44
Data Formats: Vector or Raster
The previous section discussed the two compo-
nents of a GIS, the map and the table. Data layers 
used within a GIS will have  locational data (where 
an object is located and provides the georeferenc-
ing for the map) and attribute data (characteristics 
of the object for the table). Data formats refer to 
how the locational and attribute data is stored and 
displayed. Vector and raster are two types of data 
layers that are used in precision farming.
Vector
Vector data formats use “vertices” (plural of 
“vertex”) and “segments” to create points, lines, 
and polygons to represent objects.
Each of the types of features (Fig. 4.15) discussed 
previously are made up of vertices and segments 
(Fig. 4.16). Points are only vertices with no segments 
since they only show location. Lines are made up 
of at least two vertices and a segment connecting 
the vertices. Polygons are made up of at least three 
vertices and segments connecting them to create 
an enclosed area. This is important because it is 
the vertices that include the coordinate positions 
that make the feature georeferenced.
A vector data layer is a group of features of the 
same type. A digital soil type map, such as shown 
in Fig. 4.17, contains many polygons, each repre-
senting a specified soil type. Many GIS will have 
a default or proprietary file format for the data 
layer. Each will have their own structure for how 
the map and attribute data is stored within the file.
The structure is important since attribute tables 
can be quite huge; yield monitor data layers com-
monly have 20,000 records and 30+ columns 
meaning they consist of 600,000 data values.
Data collected with GPS from a field will be in a 
vector data format. Global Positioning System will 
be part of a datalogger that saves the GPS generated 
coordinates as they are calculated, as well as attri-
bute data. Each GPS generated location becomes a 
vertex within the logging file and can be imported 
into most GIS programs as a data layer.
Raster
Raster data format stores data in a grid, a series of 
rows and columns that form grid cells (also known 
as pixels) (Fig. 4.18). Each grid cell represents a spe-
cific area in the real world. Rasters are sometimes 
referred to as a “surface” because most rasters rep-
resent a surface area with grid cells. Each pixel has 
locational data and has ONE attribute value. This is 
much different than vector which can store many 
attribute values for a feature.
The area that each grid cell (pixel) represents is 
specified and referred to as grid cell size. A grid 
cell size of 1 m means that each cell represents an 
area in the real world of 1 m × 1 m. A grid cell size 
of 60 m represents an area of 60 m × 60 m. Loca-
tional and attribute values are typically measured 
at the centroid, or middle, of the grid cell.
Fig. 4.16.  Vertex are points and segments are the lines that 
connect them. Together they are used as “connect the dots” 
to create lines and polygons.  (resources.esri.com)
Fig. 4.17.  This soil type map is an example of a vector data 
layer made up of polygons. An advantage of a vector data 
layer is that each feature in the data layer has an unlimited 
number of attributes and attribute values that can be stored 
in the table (Source: www.agleader.com).
Fig. 4.18.  A raster is made up of pixels, each pixel has one 
value which is symbolized by a color.  Instead of an attri-
bute table, one data value is stored in the grid cell  (Source: 
courses.washington.edu).


---

45
Raster can be broadly categorized into two 
types: raster image and raster grid. Raster images 
(Fig. 4.19) are georeferenced digital photographs. 
The main characteristic of a raster image is that 
the one attribute associated with each pixel is a 
color value. There are various systems that pro-
vide a specific color with a number value. For 
example a 256 color grayscale uses numbers from 
0 to 255 to indicate ranges of color from white (0) 
to black (255). A value within a pixel of 124 would 
make that pixel display as a shade of gray. Indi-
vidually, pixels of black, white or gray don’t look 
like much, but when looking at several thousand 
pixels together they create an image.
Raster grids have only one value per pixel, like a 
raster image. But unlike a raster image, that value is 
an attribute value and not just a color. The attribute 
value is typically a continuous value that represents 
elevation (Fig. 4.20), yield, nutrients, or distance to a 
specific objects. Though some of these values could 
be represented in a vector format, they work better as 
a raster because they cover an entire land area. The 
other advantage of a raster is that each grid cell (pixel) 
in a layer aligns with the respective grid cell (pixel) in 
other layers. This allows analysis through all layers.
As an example, we will use a raster elevation 
data layer. Each pixel represents a specific area 
and the value within a pixel represents the eleva-
tion of that area. If the pixel value is 124.763, that is 
the elevation for the area represented by the pixel.
Raster images are usually created using a cam-
era or sensor to capture light reflectance. Raster 
grids are usually created using GIS analysis. As an 
example, interpolation is an analysis tool that uses 
a vector point data layer to create a raster grid sur-
face. There will be several examples of tools that 
create raster grids in a following section.
Raster data layers store locational data in slightly 
different ways. One common method is to store 
locational data in an associated file called a “world 
file”. This world file is a simple text file that iden-
tifies the coordinates of the upper left-most pixel 
and the grid cell size. This information allows any 
software using the image to determine the coordi-
nate location of any pixel within the image. There 
are also several types of raster images that embed 
the locational data into the image file ending the 
need to have an additional associated file.
Scale
Unless your map is the same size as the real 
world, which would be very impractical, a map 
needs to have a scale (Fig. 4.21). Scale comes as a 
ratio of “map distance” to “real world distance”. A 
common map scale is 1:24,000. Any measurement 
unit can be applied to the ratio, for example centi-
meters. A scale of 1:2500 would mean that 1 cm on 
the map is equal to 2500 cm in the real world. But 
we can also use feet, which means that 1 foot on 
the map equals 2500 feet in the real world.
Since maps are model representation of space or 
area in the real world, scales are needed to provide 
the linkage to the real world. However, for the major-
ity of users it is difficult to use the “1:250000” scale 
format to determine size of the map. Most people 
find it much easier to use a converted scale on a map 
as opposed to the actual scale (Fig. 4.22). A converted 
scale, shows a bar that is 1” or 2” long and then indi-
cates how many miles (converted from inches) that is 
on the map. The map may be a 1:24000 scale but the 
scale bar will read 1” equals 1320 Feet. This typically 
Fig. 4.19.  An image raster is made up of pixels, each 
pixel has one value which is related to a color.  Put-
ting all of the pixels together creates the image.  When 
viewed closely, you can see the individual pixels.
The image raster to the left shows features of an agricul-
tural field.  The image to the right shows the individual 
grids at an unappropriately close zoom level, making it 
difficult to see the image (Source: Google Earth).
Fig. 4.20.  A grid raster is made up of grid cells.  Each grid cell 
has one value related to the data being mapped.  The raster to 
the left is a digital elevation model so each grid cell contains an 
elevation value (File:Rex, NC LiDAR DEM of Carolina bays.jpg).


---

46
is easier to understand because most people won’t 
recognize how many inches are between two towns.
Datums, Projections, and 
Spatial References
Geography and mapping the world accurately is 
a very precise science. There are four-year college 
degrees focusing on the creation of accurate maps. 
Though it is not necessary that a precision farm-
ing specialist become a geographer, they should 
at least understand basic map concepts. The main 
issue in making maps is that we are dealing with 
the earth which is a sphere, and nobody wants 
to carry a globe in their back pocket. Instead, the 
globe is modeled by creating a map of it on a fl at 
piece of paper, which is very diffi  cult to do. Think 
of wrapping some type of ball in paper. Or peeling 
an orange and keeping it in one piece then fl att en-
ing it. There is no good way of create an accurate 
fl at map from a spherical surface (Fig. 4.23).
Projection is the process of transforming a 
spherical earth unto a fl at surface map. A fl at map 
of a sphere will always contain distortions. Either 
the direction, shape of an object, or a calculated 
area of an object will be incorrect.
As an example, compare Greenland to the 
continental United States on a globe (Fig. 4.24). 
Greenland is about a third of the size of the United 
States on a globe. Now look at Greenland com-
pared to the continental United States on most fl at 
paper maps (a UTM map works well) and it looks 
to be the same size. Anything close to the north or 
south poles will be stretched out of size to accom-
modate the fl at map.
Projection is more of a geographic or cartographic 
technical issue that is most likely somebody else’s 
responsibility. However, in your role as a precision 
Fig. 4.21.  These three examples of scale show the same 
stream.  The far left is considered small scale (1/100000).  
The far right graphic shows only area C but in larger 
scale (1/25000) or in other words larger detail.  (Source: 
mygeoskills.wordpress.com).
Fig. 4.22.  These are two examples of a scale bar.  The top 
one shows the scale at 1:62500 and a converted scale of 1 
inch to 1 mile. The converted scale is easier for people to use 
to convert a map measurement (inches) to real world measure 
(miles).  (Source: forestry.sfasu.edu).
Fig. 4.23.  Trying to project a round sphere onto a fl at sur-
face is diffi cult and will always result in some type of error. 
Geographers have developed several ways of doing this 
including a conical or cylindrical.  There will always be some 
type of distortion.   (Source: healthcybermap.org). 
Fig. 4.24.  The view of the globe on the left shows a more realistic 
view of North America.  Greenland and Canada do not look as large 
as the map shown on the right.  The further north a polygon feature 
is, the more it will be distorted to look larger  (Globe: CC0 Public 
Domain,  Mercator: Creative Commons Attribution-Share Alike 3.0).
Video 4.1. What are map projections and why are they 
important? http://bit.ly/map-projections-important


---

47
farming specialist, you need to recognize that these 
distortions were created when the map was built. 
If you notice that a map is distorted, the shape of 
the field is not correct, or fields are not in the correct 
position compared to a road, you need to bring this 
to the attention of somebody that specializes in digi-
tal maps. Fixing these problems is a function of GIS, 
but are beyond the scope of this chapter.
Coordinates
To define a specific location on a map, coordi-
nates are needed. Coordinates are usually based 
on horizontal and vertical grids with a starting ref-
erence line from which regularly spaced lines are 
measured from. On most state road maps, letters 
are used for the horizontal grid, and numbers for 
the vertical grid, resulting in a coordinate like K7 
to find a specific town or object. The most impor-
tant thing to remember about coordinates is that 
they are always paired: one for a vertical measure 
and one for a horizontal location.
A common example of a coordinate system is the 
Geographic Coordinate System (GCS), also known 
as latitude and longitude. Geographic Coordinate 
System was originally designed by Ptolomy in 
the 300 AD, and is still used today. The equator is 
the reference line for latitudinal lines which run 
east and west; they measure how far a location is 
north or south of the equator (Fig. 4.25). The Prime 
Meridian (runs through Greenwich, England) is 
the reference line for longitudinal lines which run 
north and south; they measure how far a location is 
east or west of the Prime Meridian.
A small but important concept to understand is that 
latitude and longitude lines do NOT measure distance. 
The lines are actually the number of degrees from the 
center of the earth to the equator. For example 45 lati-
tude represents a location that is a 45 angle from the 
center of the earth to the equator. The North Pole is 
90 degree latitude because it is a 90 angle with the 
equator. Since latitude and longitude lines are degrees 
of angle and not a linear distance, it is more difficult to 
calculate field perimeters and area.
Because the approximate distance between 
each degree of latitude is 60 miles, a more precise 
method of identifying a location is needed. Each 
degree can be divided into 60 min and each minute 
can be divided into 60 s (Fig. 4.26). The seconds can 
be in a decimal format which provides precision, 
if needed, down to a centimeter. An example of a 
geographic coordinate at a high level of precision 
would be 34 47’ 23.5467”N, 110 21’ 31.9387”W. 
Note that proper coordinate convention has lati-
tude listed before longitude and use N or S, E or W 
to denote the hemisphere of the location (or alter-
natively + for N or E and– for S or W). Geographic 
Coordinate System coordinates may also use a 
format called Decimal Degrees (DD) that uses dec-
imals instead of minutes and seconds to provide 
precision. An example of a geographic coordinate 
in DD would be 34.7837877, -110.3345876.
There are other coordinate systems such as the 
UTM (Universal Transverse Mercator) which is 
based on a grid system placed over the flattened 
map of the world. Each grid having its own set of 
coordinates (Fig. 4.27). Universal Transverse Mer-
cator coordinates are known as “Northings” and 
“Eastings” and are actually linear measures (meters) 
from each grid’s starting reference line. Coordinates 
in linear measure are much easier to follow for navi-
gation and to calculate distance of area (Fig. 4.28).
Most precision agriculture equipment and soft-
ware can convert between the two coordinate 
Fig. 4.25.  The sphere represents the globe with two reference 
lines: the equator dividing the north hemisphere and south 
hemisphere; and the Prime Meridian (PM) dividing the east 
hemisphere from the west hemisphere.  These reference lines 
represent the starting point for latitude (equator) and longi-
tude (PM) Any coordinate north of the equator has a positive 
value; anything south of the equator has a negative value. 
Anything east of the PM has a positive value; anything west of 
the PM has a negative value.  (Wikimedia Commons)
Fig. 4.26. To calculate a latitude, the angle between the line 
from the equator to the center of earth and the line from the 
location to the center of the earth needs to be determined.  Lati-
tude and longitude are basically the angle from the center of 
the earth.  The example point location is a 60 degree angle 
east of the PM.  The latitude is 53 degrees, 30 minutes, and 30 
seconds north of the equator.  Using minutes and seconds allow 
a more specific location.  (Source: www.geo.hunter.cuny.edu  )


---

48
systems relatively easily, so users can use either sys-
tem. The precision farming specialist that will be 
using maps and GPS equipment on a regular basis 
should become familiar with the range of coordi-
nate values in their areas. For example, a precision 
farming specialist working around the Red Deer, 
AB area should recognize that the GCS latitude and 
longitude is approximately 67.5, -104.6 and that 
the UTM is D14 64 456 234, 23 142 345. This allows 
the specialist to recognize coordinates that are in 
GCS vs. UTM and also to recognize that the coordi-
nates are in the approximately correct position.
A datum is the mathematic formula used by 
geographers to define the shape of the earth. Differ-
ent versions of this formula offer refinement of the 
shape and thus changes position of the equator and 
prime meridian as reference lines. Any changes to 
the location of the equator will produce different lat-
itude values and changes to the prime meridian will 
produce different longitude values for the same loca-
tion. A datum commonly used in North America is 
(NAD) 27. This datum was developed in 1927 and it 
is commonly used in USGS maps. Other common 
datums include NAD83, WGS84, and ITRF00. The 
center of the earth is the center point for the WGS84 
and NAD84 ellipsoids, and as more is learned, the 
models are adjusted. In the United States, most GPS 
when purchased are factory set to WGS84.
GIS for Precision Farming
Precision farming is a decision making process 
that encompasses data collection, data analysis, 
and interpretation of data. GIS has a part in all 
three of these processes.
Data Collection
Precision agriculture requires both GIS and GPS, 
which some may call GNSS, to collect and display 
georeferenced data. In agriculture, a basic list of data 
layers commonly collected includes:
Field boundary Vector polygon
Soil type
Vector polygon
Soil samples
Vector points
Pest scouting
Vector points, lines, and polygons
As-applied
Vector polygons and raster
Field coverage
Vector polygons and raster
Abnormal
Vector points
Field image
Raster image
Field NDVI
Raster grid
There are of course hundreds of other data layers 
that could also be included. Geographic Informa-
tion Systems help the user to store all collected data 
and then identify those specific data layers which 
can be used for further analysis to solve problems 
or address management issues.
Data Analysis
If the end result of the Data Collection process step 
is data, and the end result of Data Analysis is informa-
tion. Data Analysis is needed to summarize, organize 
and convert data into information. The tools listed in 
this section are not by any means the complete list of 
analytical tools, but is a starting point. Knowing how 
these tools work will also allow the user to use other 
tools. Resolution is a key concept in analysis.
Thematic resolution is the detail with which data 
is categorized for display. Thematic maps are those 
that categorize and symbolize data to help create a 
visual map of differences and variability within the 
map features. Most maps in precision agriculture 
are thematic. The more categories data is separated 
Fig. 4.27.  This world map of UTM grids show how the earth 
is divided into columns and rows.  Each grid serves as its own 
coordinate system.  Northings and Eastings are calculated for 
each grid  (Source: Wikimedia Commons).
Fig. 4.28.  The location of the arrow shown in this field 
is provided using three different formats of coordinates. 
(GCS = Lat, Long / UTM = Easting, Northing) GCS 
(Decimal Degrees) = 52.074310˚ lat., -108.318007 ˚ 
long.GCS (Degrees, Minutes, Seconds (DMS) 52˚  4’ 
27.5160”N lat., 108˚  19’ 4.8252”W long. UTM = 6 
837 798.89,  5 772 697.61 (Source: Google Earth).


---

49
into, the higher the thematic resolution (Fig. 4.29). 
However, there is a limit to the number of catego-
ries that are useful. Visually it is diffi  cult to make 
sense of 20 or more categories. Having only two or 
three categories does not provide enough informa-
tion. Typically data that has been separated into fi ve 
to seven categories is easiest to interpret.
Spatial Resolution is the detail with which a 
map is created. In a vector map, it is evidenced by 
how close together or how many vertexes there are 
in feature. The more vertexes the more detail can 
be displayed in the feature.
Pixel Resolution would be the equivalent to spa-
tial resolution but is more applicable to a raster 
data layer. In a raster, grid cells or pixels make up 
the surface of a raster data layer. Each pixel has one 
data value and has one color to symbolize that att ri-
bute value. A grid cell size of one meter means that 
the grid cell represents an area that is one meter by 
one meter. The smaller the grid cell size, the more 
detail that is possible (Fig. 4.30). A grid cell size of 
30 m will not display objects or areas that are less 
than 30 m. One pixel that has a 30 by 30 m resolu-
tion, contains 900 pixels that have the dimensions 
of one meter by one meter.
Pixel resolution is an important consideration 
when creating maps. Mapping specialists must 
balance the need for detail at high resolution with 
the cost and capability to act on that information. 
For example, would one meter resolution be useful 
if the width of the application equipment is 90 m?
Temporal Resolution is the detail based on 
time. Temporal resolution is often used when doc-
umenting changing factors or events. One example 
of a factor is the extent and magnitude of pest 
problems. Scouting of pests in a fi eld is done on 
regular intervals. If this interval is a relatively short 
period of time resulting in weekly scouting maps, 
this would be considered a high temporal reso-
lution. If the interval between scouting trip were 
monthly, this would be considered a low temporal 
resolution. Temporal resolution is also applicable 
to satellites which have specifi ed revisit times (Fig. 
4.31). Revisit time refers to the time in which a sat-
ellite returns to the same point on earth to capture 
an image. Images from satellites that have a short 
revisit time (24 h) result in daily images (high tem-
poral resolution) compared with satellites with a 
16-d revisit time (low temporal resolution).
Fig. 4.29. This graphic demonstrates a vector polygon map 
with a low thematic resolution. Polygons could be assigned 
additional attributes to differentiate them in more detail 
(Source: Wikimedia Commons)
Fig. 4.30.  This graphic demonstrates the effect of different 
pixel resolution on how an object is displayed in a raster.  The 
smaller the pixel size, the more detail the feature has (Source: 
webhelp.esri.com).
Fig. 4.31.  This graphic shows a comparison of spatial resolution 
and temporal resolution and the impact it has on different fi eld of 
study within remote sensing. The Y axis showing temporal analysis 
indicates the interval of data collection (Source: geog.ucsb.edu).
Video 4.2. What are some important GIS layers in pre-
cision agriculture? http://bit.ly/important-GIS


---

50
Classifying Data Layers
Computers view the data differently than 
humans; computers can process millions of raw 
numerical data points for some analytical purpose. 
For humans to properly interpret data, it needs 
to be classified and visualized. A thematic map 
is a map that has features colored or symbolized 
to visually show differences. A common example 
of a thematic map is shown in Fig. 4.32, a map of 
Canadian provinces in which each province is a 
different color. This is done by changing the clas-
sification or symbology properties of a data layer. 
Categories are created for a specified attribute of 
a data layer and then each category is assigned a 
color to help visualize data for people.
There are several approaches that can be taken 
when creating a thematic classification. One approach 
is to use classification based on standardized catego-
ries such as pH soil test results. pH values within a 
soil test lab report are classified into Very High, High, 
Optimum, Adequate, Low, and Very Low levels.
The second approach is use personal preferences. 
This means that the user decides on how to break 
the data into categories. Some software allows users 
to select classification based on standard deviations 
or quartile values. Usually it is more realistic in agri-
culture to set classification based on standardized 
categories, as personal preferences or software clas-
sifications are rarely meaningful.
Regardless of the approach, the number of cat-
egories needs to be considered. With fewer than 
three categories, there is little separation between 
the data or categories. With any more than seven 
categories, it becomes difficult to visualize the data.
Categories are defined by its lowest value, its 
highest value, and break values between each cat-
egory. Break values are the numbers at which one 
category ends and the next category starts. If cat-
egories are defined by standard categories, break 
values are set based on those respective values; if 
by personal preference, user sets break point.
Crop yields are an example of a data layer that 
have no standard categories because of the differences 
between regions and local definitions for a high corn 
yield. High yield for corn grain in Texas may be con-
sidered a low yield in Iowa. Using break values that 
are too low will result in more yield values categorized 
as “high”, which will make the yield map look really 
good. Using break values that are too high will result 
in more yield points in the low category; which will 
make the yield map look really bad. (Fig. 4.33)
Editing and Auditing Data
Editing and auditing is required to ensure accu-
racy. Most precision agricultural GIS programs 
allow editing using two different approaches. The 
first approach is to edit the map topology and the 
associated attribute data. The map topology refers 
Fig. 4.32.  This is a thematic map of the United States in which each 
province is given a different color.  In GIS this is called “symbology” 
and it helps the user to visualize the data.  (Source; Wikipedia)
Fig. 4.33. These two maps are two different visualization of 
the SAME yield data layer.  The yield values have been cat-
egorized in two different ways, resulting in two different maps 
(Source: Brase, Kirkwood Community College; ArcGIS).


---

51
to the coordinates that are associated with the 
point, lines, and polygons of a data layer. The attri-
bute data refers to the columns for each attribute 
and the actual data for each feature.
The map topology is edited by moving the indi-
vidual vertexes to correct position. A valid question 
is: What is the correct position? The easy answer is 
to use an aerial image (Fig. 4.34). If the vector poly-
gon does not match up with the aerial image of 
the same area, it is assumed that the image is cor-
rect. However, it is possible that the image could 
also be georeferenced incorrectly. The image can 
be checked by comparing it with another image or 
known reference points.
The second approach is to edit the map based on 
other features. This is commonly done using a clip 
tool. This is useful for clipping information from 
one data layer based on a second layer (sometimes 
referred to as a “cookie cutter”). A common exam-
ple is the clipping of soil type data. Digital soil type 
maps come as a full county or possibly a township. 
Using a field boundary as a cookie cutter allows a 
user to reduce the size of the data set.
Joining Data
There may be cases in which the data you have 
is aspatial; in other words there is no map feature 
that the data is associated with. Aspatial data can 
be thought of as a simple spreadsheet; useful data 
but not mappable as is.
It is possible to join aspatial data to a spatial data 
layer with a tool called Table Join. The first require-
ment is that the spatial data layer table must be 
appropriate for the aspatial data. For example, if the 
aspatial data is soil type attributes, it would NOT 
be appropriate to join it to a spatial field boundary. 
The aspatial soil type data would be appropriate 
for a spatial soil type data layer.
The aspatial data table is known as the “Source” 
table (since it is the source of the data) and the spa-
tial data table is known as the “Destination” table 
(where it is going).
The second requirement is that there must be one 
matching attribute between the aspatial and the 
spatial data layers. For example a spatial data table 
of soil types includes a column with the identify-
ing name of each soil type. The aspatial table with 
additional attributes needs to have a column with 
the same identifying name (Fig. 4.35). If there are no 
matching columns, the two tables cannot be joined.
Using the table join tool, the source and des-
tination tables must be identified along with the 
common matching columns. The tool then matches 
each record in the source table with the appropriate 
matching record in the destination table and adds 
the attribute values to it. After the join is completed, 
each map feature has all attributes from both tables.
There is also a spatial join which joins two spa-
tial tables(Fig. 4.36). This is useful in cases where 
there are attributes in a point data layer that would 
be more useful in a polygon data layer; or vice versa. 
The join is not based on a matching attribute col-
umn like in a table join, but rather is based on spatial 
Fig. 4.34.  The blue polygon (vector) represents a field bound-
ary being compared to the raster image for accuracy. Any 
accuracies can be corrected by editing the vertexes(Source: 
ESRI ArcGIS).
Fig. 4.35.  The top left table is aspatial with no loca-
tion data. The top right table is spatial with location 
data.  After joining, the data in the aspatial table is now 
included in the spatial table.
Joining requires a column in each table with matching 
data.  Those two columns are highlighted in the graphic 
(Source: resources.esri.com).
Fig. 4.36.  In this example of a spatial join the attributes of the 
polygon (soil type data) to each point (soil sample points) that 
is within the respective polygon. This is known as a Polygon to 
Point spatial join  (Source: http://geography.vt.edu/).


---

52
location. If a polygon data layer (source) is being 
joined to a point (destination), all of the attributes of 
the polygon in which the point is located is joined 
to the point attributes. If two point layers are being 
joined, all of the attributes from the source point 
layer are joined to the closest destination point layer. 
The spatial join tool is a little more difficult to use, but 
is a powerful technique for preparing data for analysis.
Query
Queries are a retrieval tool used to ask a question 
(Fig. 4.37). For example a user might want to know 
the maize yield points that were over 200 bushels 
per acre (12.5 Mg/ha) and were less than 15.5% mois-
ture. The two attributes and criteria would be yield 
greater than 200 and moisture less than 15.5%.
A spatial query allows the user to select a feature 
or group of features based on its location in relation 
to some other feature (Fig. 4.38). For example, the user 
may be interested in selecting all of the yield points 
within a field that are within a certain distance of a 
waterway. Or possibly the user may be interested in 
selecting all yield points within a specified soil type. 
These selections are all based on location.
An advanced query allows the user to combine table 
and spatial queries to ask questions based on attribute 
and location. An example would be selecting yield 
points that are over 250 bushels per acre (15.6 Mg/ha) 
that are within an area treated with a new fertilizer.
Writing these queries are very valuable skills, but 
can be difficult. The user needs to identify whether 
the query is an attribute (search is based on attribute 
within the GIS table) or spatial (search is based on 
location within the GIS map) query. The user must 
also determine the criteria level for the query.
Fig. 4.37.  A Select by Attribute tool allows a user to identify 
any attribute to query and then set the criteria for selection  
(Source: ESRI ArcGIS).
Fig. 4.38.  The Select by Location tool in ArcGIS allows you 
to identify the features that you want to query based on 
adjacency or distance to other features. Adjacency refers to 
proximity of objects or raster grid cells next to each other. 
(Source: ESRI ArcGIS )
Fig. 4.39.  A statistical summary can be displayed for any 
attribute or queried data set, which can be useful for inter-
preting data.  (Source: ArcGIS)
Fig. 4.40.  This is an example of a correlation matrix using a 
joined yield and soil nutrient table.  This takes each attribute 
within a data layer’s table and calculates a correlation value. 
(Source: ArcGIS)
Video 4.3. How does GIS aid management decisions? 
http://bit.ly/GIS-management


---

53
Statistical Summaries
Most precision agriculture GIS programs have the 
capacity to average and summarize data. In ArcGIS, 
once a group of features are selected a right mouse 
click on an attribute will open a menu. One of the 
menu choices is a Statistical Summary which will cal-
culate the Sum, Mean, Standard Deviation, Maximum 
value, and Minimum value (Fig. 4.39). This is valuable 
information when combined with a query. The user 
can easily compare the statistics between the entire 
data set and a selected subset. For example a statistical 
summary of all yield points may show an average of 
245 bushels per acre, whereas a subset of yield points 
from a specific variety in a section of field with a low 
pH shows an average of 201 bushels per acre.
Some GIS software will calculate a correlation 
matrix. The correlation coefficient can range from -1 
to 1. Negative values indicate that there is a negative 
relationship between the two variables. It is important 
to note that correlation coefficients, which are often 
reported as r values, do not show cause and effect. 
In Fig. 4.40 below, the correlation coefficient between 
yield and the Mg level was 0.31. This value suggests 
that Mg concentration is related to yield, however, it 
does not confirm that adding Mg will increase yield.
Field calculator
The term “field calculator” does not refer to an 
agricultural field, but rather a tool within a GIS for 
completing calculations using attribute fields in a GIS 
table (Fig. 4.41). Field calculators extend the capability 
of the GIS to use attributes to calculate new data. A 
field calculator allows the user to create a formula by 
selecting the attributes, any constants, and the math-
ematical operators. Since much of the data stored in 
attribute tables is raw and collected in the process of 
planting, harvesting, or scouting, there is likely valu-
able information that can be calculated (Fig. 4.42).
Standardization (Normalization)
In agriculture, we often try to compare two or more 
different treatments. Determining treatment differ-
ences generally involves determining the yield of 
treated and untreated zones. Trying to analyze yields 
between two crops is difficult because a value that is 
considered high in one crop may be considered as low 
in a different crop. Standardization allows the user to 
put data into comparable scales. Sample standardiza-
tion examples are available in Clay et al., (2017a).
One approach to standardize yield data is to 
divide each yield value by the field average and 
then multiply the fraction by 100%. The result is 
an average yield of 100; any yield less than average 
will be below 100 and any yield above the average 
will be greater than 100. Further it can be said that a 
standardized yield value of 94 means that the yield 
point was 6% lower than average and a yield value 
of 121 was 21% higher than average. This allows 
a direct comparison between the standardized 
yields for soybeans and corn. Another approach 
to standardize yields are to divide the yield val-
ues by the maximum yield in the field. Using the 
approach, the relative yields will range from 0 to 1. 
Fig. 4.41.  Attribute fields are listed in the “Fields” window; 
mathematical functions available for calculations; and opera-
tions available are buttons.  The formula is built within the 
bottom window.  Advanced scripts can also be used that allow 
for great flexibility.  (Source: ArcGIS)
Fig. 4.42. This is an example of two new attributes that were 
calculated using field calculator.  Attributes of costs, and area 
were used to determine per unit costs and total costs.  With 
this tool a grower can do numerous financial and production 
calculations.  (Source: ArcGIS)


---

54
Scripts
All software is made up of instructions written 
in code using a programming language. Software 
programs come with most of the tools needed by the 
average user. However, for those users that under-
stand programming, additional tools can be created.
Scripts are short sections of programming code 
that will complete one specific task. Usually the soft-
ware has a specific method for entering and applying 
a script. One common method used in a commercial 
GIS is to add programming code to a special window, 
which when run, will complete a specific task.
Scripts are used to convert data from one format to 
another or to use a mathematical equation to trans-
form the information.
Converting to Raster
A raster is a regular pattern of grid cells with one 
data value. A vector is a group of points, lines, or poly-
gon objects that have an underlying table with many 
data values. A raster has a distinct advantage of hav-
ing grid cells that represent an entire surface. Because 
raster is the preference of many GIS experts, there are 
specific tools to convert vector data layers into a raster.
Convert to Grid
A tool is used to convert information in a vector 
polygon structure into a raster format. An example 
is the conversion of a vector soil type data layer into 
a raster grid. The process begins with setting the 
grid cell size. Selecting smaller grid cells requires 
more storage, but results in higher resolution. The 
user must also select the one attribute from the vec-
tor attribute table that will populate each raster grid 
cell. The GIS then converts the vector polygon to 
a grid surface and transfers the selected attribute 
value from each polygon to matching grid cell that it 
aligns with (Fig. 4.43). The end result is a regular grid 
pattern that looks similar to the vector polygons.
Interpolation
 This is an extremely useful tool that is widely 
used in agriculture. Its main purpose is to convert 
vector point data to a raster grid.
Interpolation is a mathematical function used to 
calculate an estimated value for an unknown point 
using two or more known points (Fig. 4.44).
It should be noted that the algorithms used to 
calculate values for each grid cell are much more 
complicated than a simple averaging or estimation. 
Instead of a straight line relationship, there are two- or 
Fig. 4.43.  The map in the upper left is a vector soil type 
data layer. There are 6 different polygons, each repre-
senting a different soil type. Each of the polygons have 
multiple attributes in its table. After the Convert to Grid 
tool is used, the raster grid looks similar to the original 
vector layer.  In the closeup, the individual grid cells can 
be seen  (Source: ArcGIS).
Fig. 4.44.  The input for interpolation is vector point data. 
These points could be soil sample points with nutrient test 
results, elevation points, yield points, or pest counts.
Point data will always have gaps and irregular spaces. 
Interpolation creates a regular set of grid cells which can 
be analyzed (Source: resources.esri.com).
Fig. 4.45.  Interpolated nutrient and yield maps are common in 
precision agriculture.  They allow for raster analysis techniques 
and visualization of patterns better than point data.  They also 
have the effect of smoothing the data (Source: ESRI ArcGIS).


---

55
three-dimensional relationships. There are different 
methods of interpolations, each will give a slightly 
different result. Most methods use a concept called 
autocorrelation, which theorizes that points close 
together will be more similar than points at a distance.
Interpolations are commonly used to create nutri-
ent maps from soil sampling test results (Fig. 4.45). 
As an example, after soil sampling and the joining 
of the soil test results to the original vector sampling 
points, each of the points in the data layer includes 
a pH as well as many other nutrient attributes. Dur-
ing the interpolation process, each raster grid cell is 
targeted one at a time; the 12 (a common default and 
can be changed) closest sample points to the targeted 
grids cell are used within the selected interpolation 
method to calculate a pH for that grid cell and then 
each grid cell in order until the entire extent has a 
pH value estimated. Additional information on 
interpolation is available in Hatfield (2017).
Reclassification
When doing an analysis, there is often more than 
one factor or attribute that needs to be used within a cal-
culation. Reclassification converts the data to discrete 
categories, which is necessary when using GIS analysis 
techniques such as the raster calculator (Fig. 4.46).
One example would be to reclassify elevation. 
Elevation is a continuous type of data. In our hypo-
thetical raster data set, the low value is 756.3453 and 
the high value is 802.4532, with an infinite number 
of values between these values. These values can be 
classified into four categories by setting break values 
in the following way: 756 to 768; 768 to 781; 781 to 792; 
and 792 to 803. The difference between classification 
and reclassification is that in reclassification each cat-
egory has an integer value assigned to it. Now instead 
of dealing with an infinite number of values, we have 
four integer values. Calculations, comparisons, and 
interpretations become much easier.
Raster Calculator
Users need to recognize that any feature or grid cell 
that is in a digital map has attribute data that can be 
manipulated, edited, queried, or analyzed. Two valu-
able tools for processing information are the field 
calculator and the raster calculator. The field calcula-
tor is used to create mathematical formulas using the 
many attributes as variables. The raster calculator (Fig. 
4.47), since there is only one attribute value within cells 
of a raster data layer, is used to create mathematical 
formulas using one or more raster data layers.
A raster calculator provides a lot of flexibility 
and new data values that can be created. There 
are several analysis techniques and interpretative 
maps valuable as decision making tools that make 
extensive use of the raster calculator.
Temporal Change
Temporal changes can be assessed using a raster 
calculator. This is commonly used with yield, but it 
can be used with any raster data layer that changes 
from year to year.
To create a temporal changed yield map, two to 
three yield maps from consecutive years are needed. 
The data should be standardized (discussed in pre-
vious section) and interpolated to create a raster grid 
data layer (Fig. 4.48). Each raster grid cell will con-
tain a standardized yield value. Each raster grid cell 
will align with another grid cell for another year 
that represents the same area. The user will create a 
formula in the raster calculator by which the value 
in the first year is subtracted from the value in the 
second year. The result is a raster grid layer that con-
tains the yield differences. If this value is positive, 
the yield increased for the area represented by that 
Fig. 4.46. Reclassification is different than Classification. 
The map on the left has been classified; that is all the data 
values have been placed into categories and symbolized 
with a color. The map on the right has been reclassified; 
the values have been categorized and symbolized, but 
also changed to integer type of data. Integer data is 
needed for some further analysis tools. (Source: ArcGIS)
Fig. 4.47.  The raster calculator looks similar to the field calcu-
lator, however it lists all raster data layers that are available 
for calculations instead of a vector layer’s attributes. Within 
the expression area, an infinite number of formulas can be 
written to analyze and interpret data.  (Source: ArcGIS)


---

56
grid cell. If this value is negative, the yield decreased 
for the area represented by that grid cell.
Temporal change is only a first step that pro-
vides additional information; further analysis is 
needed for interpretation and decision making.
Image Classification
Images are composed of the reflectance of various 
visible light wavelengths captured by a camera. Multi-
spectral images used in precision agriculture typically 
include wavelengths other than just visible light (such 
as infrared) captured by sensors. When multispectral 
imagery is available, whether downloaded or pur-
chased, it is usually in a composite format. This means 
that the image file actually contains at least four bands 
of images: commonly blue, red, green and near infra-
red. It could contain many more, possible hundreds.
Most image software have three “channels” 
(Red, Green, and Blue) to display the bands. Think 
of these channels as colored ink cartridges from 
your printer. They work together to create millions 
of colors by mixing them in various amounts (Fig. 
4.49). Bands are assigned to these channels to cre-
ate different images. For natural color images, the 
red band is assigned to the Red channel, green 
band to Green channel, and blue to Blue.
For a false-color Infrared image, the red band is 
assigned to the Green channel, the green band to 
the Blue channel; and the near infrared to the Red 
Channel. It is common practice to number the bands; 
in the example just given blue band is 1, green is 2, 
red is 3 and NIR is 4. A natural color image is known 
then as a 3–2-1 following the order the bands are 
displayed in the RGB channels. A false color image 
would be known as a 4–3-2 (Fig. 4.50).
Since each band has known unique reflec-
tance properties (Fig. 4.51), band combinations 
can be used to display specific characteristics of 
the earth’s surface. Composite images with more 
than four bands allow even a greater number of 
band combinations for specific uses. Assessment of 
water quality is commonly done with a 7–4-2 band 
combination, where seven is a far-range infrared, 
four is near infrared, and two is green. Researchers 
know of many band combinations for specific use 
in assessing earth surface areas, but there are many 
more that are being researched and tested.
An example of a reflectance property that can 
be useful in GIS analysis is the use of infrared 
in plant science. Because infrared reflects from 
healthy plant tissue at a higher percentage than 
Fig. 4.49. Many devices that deal with color images use either 
RGB (red, green, blue) or CYM (Cyan, Yellow, Magenta) sys-
tems.  These base colors can be mixed to create many other 
colors.  GIS uses RGB system as channels to display color 
images (Source: TeXample.net).
Fig. 4.50. This is the tool used to assign bands from an image 
to channels in a GIS.  This combination would be known as 
a 412: Band 4 (NIR) in the red channel; Band 1 (Blue) in the 
green channel; and Band 2 (Green) in the blue channel.  This 
would create a false color image (Source:  ArcGIS).
Fig. 4.51. This graph compares the spectral signature of 5 
different types of trees compared to a row crop plant.  Light 
reflects differently off of each object and a sensor would 
capture this reflectance. Notice the high reflectance rate for 
infrared and the difference in its reflectance for the different 
objects.  This is why infrared is used to identify objects in imag-
ery   (Source: Wikimedia Commons).
Fig. 4.48.  After standardizing yield values for different crops 
or different years and interpolating the yield points, raster 
calculator can be used to find percent of yield change for 
each grid cell over time.  (Source: ArcGIS)


---

57
from stressed it can used to differentiate between 
healthy and unhealthy plants (Fig. 4.52). Additional 
information and linked calculations are available 
in Ferguson et al., (2017), Ferguson and Rundquist 
(2018), and Adamchuk et al., (2018).
Band Math
Software can be used to determine the relation-
ships between the electromagnetic bands. These 
relationships are often referred to as indexes (Fer-
guson and Rundquist, 2018).
A very common use of a Band Math tool is to 
create an index called NDVI (Normalized Differen-
tial Vegetative Index). The NDVI formula is:
NDVI
NIR Red
NIR Red

This formula is based on the fact that red light is 
absorbed by vigorously growing plants, and infra-
red is reflected from healthy plants. The result is a 
number between +1 (healthy, vigorous, growing 
plants) and -1 (non-plant tissue). This formula is 
created using the Band Math calculator and then 
applied to every pixel in the image to generate an 
NDVI value for each pixel (Fig. 4.53). The end result 
is an image of a field showing variability in vigor 
(Fig. 4.54).
Interpretation of Analysis
Interpretation and implementations are the last 
steps in precision agriculture. Geographic Information 
Systems software, through enhanced visualization, 
allows users to enhance their understanding of prob-
lems and hopefully improve decisions. It is important 
to point out that GIS does not fix data problems and 
that the value of the resulting maps and analysis are 
only as good as the input data. Decisions are ulti-
mately made by the grower or agronomist that has 
an intimate knowledge of the field. Stability and aver-
age maps can help visualize the problem.
Stability Map
A stability map helps identify areas of a field that 
produce a stable and unstable yields based on changes 
in yield from year to year. Knowing those areas 
which are historically and consistently high yielding 
allows the grower to make decisions on seeding rates, 
cultivars, fertilizers, and pesticides. Alternatively, iden-
tifying areas with unstable yields can be just as useful.
There are many different approaches to assess 
temporal variability or stability. There is precision 
Fig. 4.53. Similar to the field and raster calculators, band math 
calculators will have options for functions, operators, and most 
importantly bands.  Multispectral imagery comes as a compos-
ite image with 4 or more bands (example graphic has 6 bands) 
which are used to create formulas and indexes (Source: ENVI).
Fig. 4.54. This is an example of an NDVI.  Vigorous and 
healthy plants with NDVI values of +1 are symbolized as dark 
green; low vigor, unhealthy plants with NDVI values closer to 
-1 are symbolized as dark red (Source: ESRI ArcGIS).
Fig. 4.55.  The green areas of this map are those areas that have been 
consistent in yield values (could be high or low). The red areas have 
shown a lot of difference in yield from year to year.  This was created 
by subtracting yields between four different years and then adding the 
absolute value of those three layers together  (Source: ArcGIS).
Fig. 4.52.  Even more useful is the use of infrared sensors for 
identifying plant health and vigor. Notice the differences in 
reflectance values for infrared and red   (Source: micasense.com).


---

58
agriculture software that can create a stability map, 
or most commercial GIS can be used to create a sta-
bility map. A basic understanding of how a stability 
map is created can assist in the validity of use.
The value of a stability map improves with the 
amount information analyzed. Temporal change 
can be calculated with as little as two years. How-
ever, to calculate variability, multiple years are 
needed. If the field contains multiple crops, the 
data needs to be standardized and interpolated to 
create a set of raster yield data layers.
Methods for finding yearly yield differences 
on a pixel by pixel basis will vary. Subtracting 
adjacent year’s yield to find differences and cal-
culating standard deviations are two methods. 
Either method can be used to identify areas with 
extreme changes in yield to identify areas of insta-
bility or minimal changes in yield to identify areas 
of stability (Fig. 4.55). Examples for accomplishing 
this task are available in Clay et al. (2017b).
Besides stability, for agronomic purposes, we also 
want to identify areas that are historically high yielding. 
The best statistic to do this is a simple average, which 
can be done in raster calculator by adding together the 
four original yield maps and dividing by four. Since the 
four maps are standardized this will be a true average 
and will show those areas that were higher than aver-
age and those that were lower than average (Fig. 4.56).
Combining the stability and average maps pro-
duces a map that identifies areas that are stable and 
high yielding. Because these two maps are in differ-
ent units, they need to be reclassified to create discrete 
integer values that can be added together. This result-
ing map will have four basic zones: historically high 
and stable, historically high and unstable, stable 
areas, historically low, and unstable areas (Fig. 4.57). 
Management of these four zones will vary, but most 
agronomists set higher seeding nutrient rates on the 
first and second categories assuming that these areas 
have the most potential for high yields. Low seed-
ing rates are used on the last category assuming that 
these areas have a low yield potential.
Statistical Analysis
There are many factors that can impact yield: 
crop rotation, soil types, tillage practices, fertiliza-
tion, seed, and irrigation, among others. How do 
we sort through those factors that have an impact 
and those that do not? Statistical analysis can help 
define interrelationships between the parameters 
in the data set, or determine if two treatments are 
different. One example is to calculate if there is a 
significant difference between yield values of two or 
more different treatments in the field. Examples of 
how to conduct on-farm experiments and the asso-
ciated statistical analysis are available in Kyveryga 
et al. (2018), Hatfield (2017), and Clay et al. 2017b).
To calculate a significant difference, yield val-
ues need to be separated by treatment area. (Fig 
4.58). The yield values for each defined treatment 
or control areas are compared within a test of sig-
nificance. The process creates a test statistic which 
can be compared to determine if the differences 
between the treatments are “significant”.
As an example, a yield difference of three bushels 
might be considered different, but only a test of signifi-
cance can determine if that three bushels is statistically 
different. The test statistic determines if the difference 
is actual and repeatable or is it due to random error 
and would not occur again if the trial was repeated. 
Net Profit Analysis
Net profits are the bottom line of the grower. 
Additional information for determining profitabil-
ity and the cost of production are available in Fausti 
Fig. 4.56.  The green areas of this map are those areas that 
have a high average yield. The red areas are those areas that 
have a low average yield.    (Source: Brase, ArcGIS)
Fig. 4.57.  Combining the average yield and stability map creates 
a map that shows stable and consistently high yielding areas. This 
can be interpreted as areas that have higher potential yield and 
product applied at a higher rate.  (Sorce: Brase  ArcGIS)


---

59
and Wang (2017) and Griffin et al. (2018). Yield maps 
provide information necessary to calculate total 
income. If costs were consistent through the field, 
there would not be a difference from the yield map. 
But with variable rate application and other preci-
sion agriculture tools, costs are not consistent across 
the field. A net profit map combines both income 
and expense maps to show which areas of the field 
are actually profitable. To demonstrate a net profit 
map a hypothetical example will be used.
First the data will be converted to raster, which 
allows a pixel by pixel comparison for all attributes. 
It also allows the user to select whatever resolution is 
desired: high resolution at one meter or higher; or low 
resolution to match the application equipment. Inter-
polation and conversion to raster tools, discussed 
previously, will be used to convert point and polygon 
to raster grid. A raster calculator can be used to con-
vert a yield map to a profit map. If it is assumed that 
each grid has identical costs, then the raster income 
map will look the same as the yield map.
If each grid has different costs, then a different 
approach needs be followed. For example, if vari-
able-rate treatments were applied, then costs for 
each grid need to be calculated.
Using the raster calculator, the seed cost grid, the fer-
tilizer grid, and other cost grids are added together to 
create the expense data layer. This is subtracted from 
the income data layer resulting in net profit. Each grid 
cell will have taken into account the yield from that area 
and the specific seed and fertilizer costs from that same 
area. Grid cells from the higher rate and more expensive 
seed application areas will have a slightly higher cost, 
but hopefully also a slightly higher income.
In addition, a raster calculator could be used to 
calculate the return on investment.
Zones
Zones are those areas of the field that are more 
similar than the areas around it. Defining homoge-
nous areas as zones serves as an alternative method 
to defining subfield areas as opposed to grid. By 
reason, this makes more sense than randomly 
marking off a square grid and trying to manage it 
differently than the grids around it. Areas within 
the grid may be quite different because of natural 
variability. In precision farming, a management 
zone expresses a relatively homogeneous combina-
tion of yield limiting factors for which a treatment 
can be applied to manage the problem. A more 
Fig. 4.59.  Several methods exist to create zones, which are 
homogenous areas.  The green areas in this map have been 
identified as being more similar for specified factors than the 
yellow or red areas.  Therefore similar and unique manage-
ment decisions can be made for those areas (Source: ArcGIS).
Fig. 4.60.  This generic zonal statistics graph shows the averages 
for seven different zones.   If each zone represents a homogenous 
area, then an average for that area can show differences for 
decision making.  This does not show significant differences, but 
it can determine where differences may exist (Source: ArcGIS).
Fig. 4.58.  Shown here is a yield map of three areas of a field 
on which a product was applied at three different rates (14 
oz, 10.5 oz, 0 oz).  All of the yield points for each of the appli-
cation rates were queried and selected for analysis. A test of 
significance was used to determine if there were differences 
between the three areas (Source: ArcGIS).


---

60
complete discussion of management zones and 
how to define them is available in Clay et al. (2017a).
Besides management considerations, zones can 
also be used for data interpretation. Zonal statis-
tics can be used to show differences between zonal 
areas for a variety of independent variables (Figs. 
4.59 and 4.60).
A key question about zones is how they are created. 
Geographic Information Systems can be used to cre-
ate these zones through a range of approaches. One 
widely used technique is to use soil maps to define the 
zone boundaries. Other approaches use spatial and 
temporal yield data, remote sensing, elevation, and 
electrical conductivity to define the zone boundaries.
Once zones have been created, they are used 
for variable-rate fertilization, choosing cultivars, 
selecting seeding rates, and various other pro-
duction decisions. The use of zones for these 
applications require an understanding of how to 
convert agronomic information into a decision.
Zonal statistics is a tool used by some commer-
cial GIS programs that can be used to assess the 
effectiveness of the management zones. A common 
feature of this tool is that it separates and averages 
data for each zone. As an example, zonal statistics 
can be used to average the yield for each manage-
ment zone. If a specific seed variety was planted 
across several zones, this tool can be used to deter-
mine how each variety performed in each zone.
Zonal statistics can also use any attribute or data 
layer that can be reclassified into zones for further anal-
ysis. For example, yield can be used to create zones. This 
is useful to average the inputs applied to each yield zone 
or identify attributes of the high yield zone areas.
Farm Management 
Information Systems
The geospatial analysis of data is one aspect of pro-
duction agriculture. Many other functions and aspects 
of farming and agriculture, such as financial account-
ing and management, are realities ,and though they 
are peripheral to GIS, they are related as part of the 
management of farms and ag businesses. As preci-
sion farming and GIS has grown, so have the software 
solutions to these other aspects, collectively known as 
Farm Management Information Systems (FMIS).
Most FMIS are usually not considered mapping 
software but fill a role in which they are used in 
conjunction with GIS to support financial or pro-
duction aspects of a business. One source of FMIS 
are companies that offer precision agriculture ser-
vices and have developed a FMIS to support these 
services of their employees to clients and customers, 
and may possibly extend its use to other entities.
Alternatively there are software companies that have 
developed a FMIS as the core of their business. They do 
not use it themselves but market it to companies that 
offer agricultural services for use with their clients.
The hundreds of FMIS that have been developed 
can be classified by functions which include:
• Production recordkeeping
• Financial recordkeeping
• Data transfer
• Data field collection
• Communication
• Work scheduling
• Sales support
• Field sales support
• Quality assurance
• Product traceability
• Inventory
• Field operation
• Prescription
• Commodity marketing support
Every FMIS has a combination of these functions; 
some will have one specific function while others 
may have most of the functions on the list. One issue 
that many growers and managers have difficulty 
with is clearly defining their needs and then selecting 
a software program that meets those needs. When 
selecting software programs, it is important to note 
that software programs can overstate their capacity.
It should be noted again that a FMIS cannot be 
classified as a GIS, many do include mapping func-
tions or support GIS functions.
Some examples of FMIS include E4 Corp Intel-
ligence, GEOSYS, and PowWow. These programs 
are discussed below.
E4 Crop Intelligence
 This software is used by consultants, coopera-
tives, and growers for communication, data transfer, 
and workflow functions. The program includes a 
mapping component so that all data is attributed to 


---

61
a field. Workflow includes communications between 
the grower and the consultant to create a crop plan 
that includes all field operations, communication 
with the cooperative for scheduling of applications, 
and communications with the vendors for pricing 
and purchase of all crop products. For soil and tissue 
sampling, it contains the capcity to schedule sam-
pling, calculate prescriptions, and share laboratory 
results between all parties. 
GEOSYS
 This imagery analysis software supports the use 
of satellite imagery to manage fields, maintain and 
monitor fields, create NDVI, and create variable-rate 
prescriptions. GEOSYS purchases imagery from a vari-
ety of satellite sources. The software includes a mapping 
component that identifies and clips imagery for a grow-
er’s fields on a regular basis, possibly daily if cloud-free 
or partial cloud-free data is available. The software then 
calculates NDVI, comparing it to previous NDVI val-
ues to determine changes to the crop health of the field 
and providing the grower with notices of concerns for 
further investigation. The software will also create vari-
able-rate application maps based on NDVI, crop history, 
and other pertinent information.
PowWow
 This software is used for management of water 
and electrical usage in irrigation systems. The 
system monitors the usage providing notices (via 
internet or cellular) of spikes or peaks that can be 
managed for more efficiency.
Private vs. Professional Analysis
There is a relationship between the grower and 
the professionals, such as consultants, mapping spe-
cialists, agronomists, or co-op personnel for making 
production decisions. This relationship is defined by 
how the decision is made: does the grower make the 
decision based on input by the consultant, or does the 
consultant make the decision with the final approval 
of the grower? As GIS has grown, decisions are 
increasingly based on analysis using a GIS program.
Private analysis refers to a grower or person 
within their support group completing the analysis.
Some growers would rather complete and control 
the analysis themselves for various reasons including:
• That they are concerned about data owner-
ship. This is a sensitive topic among growers 
who believe that entities with access to their 
data could use it to their own detriment. They 
would prefer to maintain their own data and 
not share it with professionals.
• That they are concerned about the cost of 
professional analysis. Professionals often charge 
a per acre fee that they may not be willing to pay.
• That they enjoy the process.
• That they do not trust professionals that are from 
same entity that are marketing agricultural prod-
ucts. These growers are concerned that the analysis 
will result in the recommendation for purchase of 
materials and crop inputs which the entities sell. 
The analysis becomes a sales tool as opposed to be-
ing a tool for improving the production efficiency.
Producers may also choose to hire professionals 
for several reasons, including:
• That they do not understand GIS.
• That they respect the professional integrity 
and knowledge of their service provider.
• A professional GIS and/or agronomic team 
may have the capacity to help the farmer over-
come yield barriers.
Additional considerations in the question of pri-
vate vs. professional analysis include:
• Software and technology typically becomes 
easier to use over time and more mainstream.
• Additional software and application are 
being developed.
• An increasing number of agriculturally-
educated GIS specialists may be hired by the 
growers to do private analysis.
Summary
Geographic Information System is a comprehen-
sive geospatial tool that works with other geospatial 
and precision farming tools to collect, store, orga-
nize, edit, analyze, and interpret spatial data. With 
proper usage a user can create map products that can 
help a precision farming grower make a decision.
Acknowledgments
Support for this document was provided by David 
Clay, Kent Shannon, Precision Farming Systems commu-
nity in the American Society of Agronomy, International 
Plant Nutrition Institute, International Society of Precision 
Agriculture, and the USDA-AFRI Higher Education Grant 
(2014-04572). The author of the paper does not endorse the 


---

62
use of a commercial product over another. The use of trade 
names is used for the convenience of the reader.
Study Questions
1. Describe in your own words the characteris-
tics of the two components of a GIS: Map 
and Attribute Table.
2. Several examples of GIS are provided within this 
chapter. Find and research two GIS not listed 
and describe their characteristics and functions.
3. In mapping a fenceline around a field, it is most 
appropriately done as a line feature. Discuss 
if you agree or disagree with this statement 
and provide justification for your position.
4. An example of an attribute data is zip code 
such as 93210. What type of data is this? 
Explain your answer.
5. Using a paper map, determine the GCS and 
UTM coordinates of your current position. 
Confirm with GPS or your instructor.
6. Though the chapter lists several examples 
of agricultural data layers, there are many 
other specific examples. List 5 other spe-
cific data layers that could be collected for 
an agricultural field.
7. Explain the difference between the GIS tools’ 
“field calculator” and “raster calculator”.
8. A grower wants to know economic justifica-
tion for using a new soil amendment prod-
uct. What data would be needed and how 
could a GIS be used to determine this?
9. Research examples of FMIS that provide: a) 
sales support; b) communication; and c) qual-
ity assurance. Give a brief description of each.
Additional resources
Adamchuk, V., W. Ji, R. Viscarra, R. Gebbers, and N. 
Trembley. 2018. Proximal soil and crop sensing. In: D.K. 
Shannon, D.E. Clay, and N.R. Kitchen, editors, Precision 
agriculture basics. ASA, CSSA, SSSA, Madison, WI.
Brase, T.A. 2006. Precision agriculture. Thomson 
Learning, Delmar Learning, Clifton Park, NY. 
Chang, K.-T. 2008. Introduction to Geographic Infor-
mation Systems, McGraw-Hill, New York. 
Clay, D.E., N.R. Kitchen, E. Byamukama, and S.A. 
Bruggeman. 2017a. Calculations supporting man-
agement zones.  In: D.E. Clay,  S.A. Clay, and S.A. 
Bruggeman, editors, Practical mathematics for pre-
cision farming. ASA, CSSA, SSSA, Madison, WI. 
Clay, D.E., G. Hatfield, and S.A. Clay. 2017b. An introduc-
tion to experimental design. In: D.E. Clay,  S.A. Clay, 
and S.A. Bruggeman, editors, Practical mathematics for 
precision farming. ASA, CSSA, SSSA, Madison, WI. 
Fausti, S., and T. Wang. 2017. Cost of crop production. 
In: D.E. Clay, S.A. Clay, and S.A Bruggeman, edi-
tors, Practical mathematics for precision farming. 
ASA, CSSA, SSSA, Madison, WI. 
Ferguson, R.B., J.D. Luck, and R. Stevens. 2017. De-
veloping prescriptive soil nutrient maps. In: D.E. 
Clay,  S.A. Clay, and S.A. Bruggeman, editors, 
Practical mathematics for precision farming. ASA, 
CSSA, SSSA, Madison, WI. 
Ferguson, R.B. and D. Rundquist. 2018. Remote sensing 
for site-specific crop management. In: D.K. Shan-
non, D.E. Clay, and N.R. Kitchen, editors, Precision 
agriculture basics. ASA, CSSA, SSSA, Madison, WI.
Griffin, T.W., J.M. Shockley, and T.B. Mark. 2018. Eco-
nomics of precision agriculture. In: D.K. Shannon, 
D.E. Clay, and N.R. Kitchen, editors, Precision 
agriculture basics, ASA, CSSA, SSSA, Madison, WI.
Hatfield, G. 2017. Spatial statistics. In: D.E. Clay,  S.A. Clay, 
and S.A. Bruggeman, editors, Practical mathematics for 
precision farming. ASA, CSSA, SSSA, Madison, WI. 
Korte, G.B. 2001. The GIS book. Onward Press, Thom-
son Learning, Albany, NY. 
Kyveryga, P.M., T.A. Mueller, and D.S. Mueller. 2018. 
On-farm replicated strip trials. In: D.K. Shannon, 
D.E. Clay, and N.R. Kitchen, editors, Precision ag-
riculture basics. ASA, CSSA, SSSA, Madison, WI.
Wade, T. 2006. A to Z GIS. ESRI Press, Redlands, CA. 
