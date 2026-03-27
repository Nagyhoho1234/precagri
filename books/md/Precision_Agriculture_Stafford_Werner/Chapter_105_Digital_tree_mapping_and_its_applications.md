# Digital tree mapping and its applications

*Source: Precision Agriculture (Stafford & Werner), pages 646-651*

Digital tree mapping and its applications
E. Shimborsky
GISha Systems Ltd., 8a Horkania, Jerusalem 93305,Israel
gisha@inter.net.il
Abstract
The paper describes a horticultural application in which a spraying device is manoeuvring in an
orchard and is capable of adjusting spraying volumes in real time. Spraying volume adjustments
can be calculated by interpolating the device’s actual positioning data with pre-calculated three-
dimensional mapping data of orchard trees. Mapping data is obtained from digital aerial scans by
applying automated image processing and photogrammetric techniques. Results of a three-
dimensional digital modeling of orchard trees are presented and applications discussed. Three-
Dimensional surface analysis of digital models of orchard trees is used for preparing spraying
missions. Spraying nozzle positions are pre-calculated by placing nominal spraying routes in a
three-dimensional model of tree canopies. Methods for three-dimensional tree modeling and
automatic generation of nozzle trajectory routes will be discussed, and ground-testing results of
the EU PRECISPRAY project will be presented.
Keywords: orchard spraying, volume measurement, surface model, tree positioning, volume maps.
Introduction
The use of three-dimensional mapping data for guiding and controlling devices in agricultural
fields is considered to be one of the key elements in applying precision methods in orchards. In
the PRECISPRAY project, the ground application device consists of a variable rate segmented
vertical boom sprayer that has to manoeuvre between tree rows in an orchard. This spraying device
is capable of keeping its outlets at a constant distance from tree branches. In the PRECISPRAY
project, precision methods are based on collecting three-dimensional tree elevation data and
constructing three-dimensional surface models of positional and volumetric data (TPV maps). This
data, combined with collected pesticide location data, is used for determining optimal spatial
trajectories of sprayer outlets, relative to the orchard’s tree canopy (Meron et al, 2003). In order to
apply this process, tree elevation data must be collected and analysed frequently during the growing
and harvesting seasons. When a spraying order is issued by the orchard’s GIS management system,
boom segments trajectory routes are calculated by projecting two-dimensional spraying routes onto
the ground level of the three-dimensional orchard model. Next, the spraying device is virtually
placed over projected spraying routes and relative displacements of spraying outlets are calculated.
Spraying volumes are adjusted by evaluating canopy volumes of adjacent trees that are likely to
be sprayed. The processes of data acquisition, data modeling and data analysis are quite
complicated and can be elaborate, time-consuming procedures, unsuited for actual application.
Hence, in order to implement the project, automated data modeling technique had to be used. It is
the aim of this paper to describe these techniques.
Materials and methods
Basic methodologies and preliminary results of an automated digital TPV map generation from
aerial scans were presented at Shimborsky (2003). The methodologies presented therein were based
on applying image-processing techniques for automatic matching of tree patterns that were
extracted automatically from digital aerial stereo pairs. Tree elevation points were generated using
Precision Agriculture
645


---

an automated photogrammetric triangulation scheme. The resulting three-dimensional data
sequence (which has an irregular sampling pattern) has to be further processed in order to generate
a three-dimensional geometric surface.
Three-dimensional modelling of orchard trees
Advanced three-dimensional modelling and storing techniques have been employed for generating
and updating TPV surface models of orchard trees. These techniques are based on employing a
dynamic three-dimensional grid cell storage model with a variable mesh cell size. Random tree-
elevation data, processed from the digital aerial scans, is interpolated into variable mesh cell size
storage, where grid cell (Geo-Cell) mesh sizes are dynamically adjusted (i.e. a finer grid mesh is
generated where elevation points are dense). The system enables three-dimensional data storing,
calculating of three-dimensional triangular faces and setting up a continuous three-dimensional
surface model. Once tree elevation points are interpolated into the model, a three-dimensional
geometric surface model of orchard trees is constructed automatically. Each Geo-Cell is connected
to its neighbour cells by a multi-linked hierarchial data-structuring model.
Spraying trajectory simulations.
Given a preplanned spraying route along tree rows in an orchard, the first step is to project it onto
the orchard model’s ground level. The next step is to calculate the surrounding surface elements
(which are virtual tree models) facing towards the sprayer’s nozzle outlets. This calculation process
is purely geometric. Once the sprayer’s position vector and the normal vectors of its nozzle outlets
are given, the resulting canopy surface that is likely to be sprayed is calculated by performing a
three-dimensional geometric projection. As will be shown in the next section, this is the major tool
adopted by the PRECISPRAY spraying system for controlling precise spraying.
Three-dimensional orchard views.
Once the Geo-Cell surface model is constructed, contour lines and three-dimensional views can
be generated directly by processing geo-cell information. The aerial scans, originally used for
generating tree-elevation points, can now be geometrically attached to the Geo-Cell model, using
the positional and spatial orientations of the cameras. The latter are known from the
photogrammetric process.
Considering the fact that the contour lines tool is limited in its capability to present three-
dimensional information, a more advanced tool was suggested in order to improve data quality
inspection and to assist spraying mission planning sessions. Since aerial scans are attached to the
Geo-Cell geometric model, one can link aerial photo graphic image pixels to the Geo-cell model
by finding the intersections of the lines connecting image pixels and the aerial camera perspective
centre with Geo-Cell elements of the orchard model. Given a new three-dimensional virtual view,
a synthetic image can be generated by projecting original aerial scan graphic image pixels back
onto the new image plan. Thus, after completing the TPV generation process, a sequence of
synthetic orchard image views can be generated, out of which treetops and branches can be
simulated. One can even construct an image sequence of a “flight through” the orchard tree rows
to examine virtual spraying mission rehearsals.
The left hand side of Figure 1 shows an original vertical aerial scan of a portion of an orchard. The
right hand side shows a synthetic, highly oblique image that was generated by the TPV mapping
system from the original scan, based on the same area.
646
Precision Agriculture


---

Geometric data such as contour lines and Geo-Cell faces can now be projected back from the Geo-
Cell model onto the aerial scan image plans (see Figure 3). This tool was found to be very useful
in quality assurance processes for TPV data.
Results and discussion
As noted earlier, the PRECISPRAY spraying device consists of a variable rate segmented vertical
boom sprayer that has to manoeuvre between tree rows of an orchard. This sprayer device is capable
of keeping its outlets at a constant distance from tree canopies. The PRECISPRAY project is based
on mission planning, i.e. tree shapes are calculated in advance, using digital aerial scans and the
TPV mapping data. Nominal Spraying routes are calculated by the Orchard GIS Management
System (Maron M. et al, 2003) and are transferred to the TPV Geo_Cell system. By applying the
three-dimensional spraying trajectory simulation algorithm, nominal spraying routes are positioned
on the ground level of the orchard model. For each spraying outlet, the horizontal distances to the
surrounding tree row models are calculated. The results consist of distance contour lines (parallel
to the ground). These contour lines are forwarded to the sprayer’s controller, which uses them in
order to perform a real time calculation of the sprayer’s boom section horizontal movements and
to adjust spraying volumes. Boom section horizontal movements are adjusted by interpolating real
time GPS data and the pre-calculated distance contour lines. Spraying volumes are estimated by
using the digital model for evaluating volumes of tree canopies that are likely to be sprayed. This
information is interpolated in real time using positional information obtained by an attached DGPS
system (Meron et al,2003).
Initial pretest results.
Ground testing of the entire PRECISPRAY system will be performed on the PO Zetten
experimental orchard in the Netherlands. A pre-test of the aerial scanning system, the TPV
generation system and its interface with the PRECISPRAY sprayer controller was conducted in
September 2002. Aerial scans were performed by NTB Macabim IL using a Nikon D1X digital
electro-optic CCD camera with a 60 mm lens. The camera was mounted on a light aircraft. Flight
paths were about 1000-1500 feet above ground. Image geometric scales were about 1:4000.
WGS84 measurements of ground control points were taken by the IMAG RTK-DGPS system with
Precision Agriculture
647
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
4 m
Figure 1.A perspective synthetic view of orchard tree rows (right) generated from an original
aerial scan (left) and a TPV map of an orchard.


---

1-cm rms positional accuracy and 10-cm rms hight accuracy. The initial WGS84 coordinates were
converted to the ECEF system, which is a Cartesian Earth Centred Earth Fixed coordinate system.
Automated photogrammetric air triangulation of aerial scans and tree elevation point generation,
was conducted by the GISha automated photogrammetric system. Automated calculations of tree
elevation points, generated from digital aerial scans, were performed by a dual processor
workstation. Results were transferred to the TPV Geo_Cell server, where data were gathered and
TPV surface maps were constructed. In the final stage, spraying trajectories of the PRECISPRAY
sprayer’s boom sections based on a nominal spraying route were generated. Finally, the resulting
spraying paths were converted to the PRECISPRAY sprayer controller format.
Figure 2 shows a WGS84 contour map with 0.5 m height levels spacing of the pre-test area of the
PO-Zetten experimental orchard based on a TPV map generated from pre-test aerial scans. In
Figure 3 contour line overlays are projected on the original aerial scan with height levels spacing
of 20 cm. Figure 4 shows a simulation of pre-test spraying trajectories of the PRECISPRAY boom
segment sprayer. The trajectories were generated by the PRECISPRAY TPV system from the pre-
test spraying routes that were obtained from the PRECISPRAY GIS management system. Each
curve in figure 4 represents a spatial trajectory of a sprayer segment. In all, there are five spraying
segments on each side of the sprayer, mounted with height range of 35 cm (black contour) up to
235 cm (white contour) above ground. Nominal pre-test spraying routes were sampled at 10 cm
intervals.
It can be observed from Figure 4 that basically, the simulated spraying trajectories manage to follow
tree canopies, covering even treetops. Few discrepancies are still present and are due to sampling
errors. A study of error analysis is still in the preparation stage at the time this paper is published.
648
Precision Agriculture
 
 
 
 
 
 
  
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
Figure 2.Tree shape WGS84 coordinates contour map, Zetten experimental orchard.


---

Precision Agriculture
649
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
4 m
Figure 3.Tree shape contour line overlays projected onto an aerial scan, Zetten
Experimental orchard.
4 m
Figure 4.Spraying routes and spraying distance contour lines projected onto an aerial scan of the
PO, Zetten experimental orchard (darker contours are of lower height level).


---

Conclusions
While being still at its initial experimental stage, three-dimensional automated generation of
orchard tree locations and volume maps was found to be feasible and applicable. The system found
to be very efficient and cost effective. It seems that combining and processing image scans and
photogrammetric data in order to produce tree models can be more effective then using alternative
methods such as laser scanning. This is primarily because tree canopy features can be analysed
directly using image scans and thus, tree modeling can be made more accurately. Future systems
can benefit from future advances both in electro-optics and computer technologies, which can
ensure better accuracy and improved performance. Three-dimensional orchard tree modeling
should also be improved, so as to be able to account for the irregular nature of tree canopies. The
current system is capable of detecting treetops and branches automatically, however tree modeling
is still based on a regular variable mesh Geo-cell system. A constrained TIN model (Triangular
Irregular Network) based on tree elevation points sampled along tree branches will ensure better
approximations of tree canopy volumes, thus increasing the precision of the PRECISPRAY project
spraying system.
Acknowledgements
This study was funded as a part of the EU FP5 -project “PRECISPRAY” (No.QLKS-CT_1999-
01630).
References
Meron, M., Van de Zande J., Van Zuydam R., Heijne B., Shragai M., Liberman J., Hetzroni A. and Shimborsky
E. 2003. Tree shape and foliage volume guided precision orchard sprayer - the PRECISPRAY FP5 project.
In: Proceedings of the 4th European Conference on Precision Agriculture, ed. J V Stafford, Wageningen
Academic Publishers, The Netherlands.
Shimborsky, E. and Meron, M (2001). Automatic acquisition of tree shapes and foliage volume maps of tree
orchards. In: Proceedings of 3rd European Conference on Precision Agriculture, eds. G Grenier & S
Blackmore, agro Montpellier, France, pp 313-318
650
Precision Agriculture
