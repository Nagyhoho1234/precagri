# Selecting the optimum locations for soil investigations

*Source: Precision Agriculture (Stafford & Werner), pages 760-765*

Selecting the optimum locations for soil investigations
Hilde Monika Zimmermann1, Matthias Plöchl1, Christoph Luckhaus1 and Horst Domsch2
1Technology Assessment and Substance Cycles, Institute of Agricultural Engineering Bornim, Max-
Eyth-Allee 100, D-14469 Potsdam-Bornim, Germany
2Engineering for Crop Production Institute of Agricultural Engineering Bornim, Max-Eyth-Allee
100, D-14469 Potsdam-Bornim, Germany
mploechl@atb-potsdam.de
Abstract
A site selection algorithm has been developed/optimised, that identifies measurement sites which
are spatially representative of the entire survey area as well as suitable from a statistical point of
view. Electrical conductivity data (ECa) are measured by electromagnetic induction scanning. The
coverage of the whole field is obtained by Kriging interpolation and divided into clusters according
to the Ward Cluster algorithm. Locations are selected according to their even distribution across
the field and their ECa data conforming to a response surface design. The sampling sites selected
are spatially and statistically representative and well suited for point measurements and model
applications.
Keywords: response surface design, soil heterogeneity, soil moisture, electrical soil conductivity
(ECa); electromagnetic induction (EM-38)
Introduction
The acquisition of precise soil data, which are representative for the whole survey area of a field,
is a critical issue for many treatments such as precision application of irrigation, fertilisation or crop
spraying. Generally, substantial benefits can arise from access to and usage of reliable and
representative data. However, the acquisition of these data is difficult and/or expensive. This is
particularly true if the soil structure is highly variable and only a very limited number of samples
can be taken on one field. This is the case for irrigation scheduling if the use of costly soil sensors,
e.g. time domain reflectometric soil moisture probes, becomes necessary. In these cases it is
important, to be able to identify optimal measurement sites, which are representative for the whole
area. However, data of the soil structure heterogeneity are required to identify these optimum
locations.
The relatively easy to measure soil electrical conductivity is primarily a function of texture (clay
content), soil water content and salinity (McNeill, 1980). As salinity is low in Germany, electrical
soil conductivity is mainly a measure for clay and water content. Recent research on typical soils
of Brandenburg state (Germany) proved a relationship between electrical soil conductivity and
texture features of the soil, i.e. weighted clay and silt content, as well as soil textural class types
(Domsch & Giebel, 2001). For an area with a limited number of soil types it is possible to convert
the electrical soil conductivity parameter directly into a soil texture parameter.
Field scale monitoring of soil electrical conductivity has been considerably improved through the
use of electromagnetic induction survey instruments. Remote electromagnetic induction sensors,
such as the Geonics EM-31, EM-34, or EM-38, give depth-weighted ECa measurements, which are
affected by the soil moisture, the salinity distribution, and the soil structure throughout the soil
profile. Using these electromagnetic induction sensors, it is possible to conduct reconnaissance
surveys of soil electrical conductivity with high speed. This offers a low-cost method for collecting
soil data information and identifying spatial soil variability.
Precision Agriculture
759


---

In this paper, an efficient spatial sampling algorithm, based on ECa survey data, is described that
is suitable for identification and estimation of measurement sites. The sampling algorithm includes
kriging interpolation, cluster analysis, response surface designs, principal components analysis and
an algebraic formula for measuring the spatial uniformity of a set of points distributed within a two-
dimensional region.
Material and methods
First step: EM-38 measurements.
In early April, a sledge with the EM-38 and a DGPS was pulled along the tram lines and the
readings from the vertical dipole mode of operation stored on a notebook PC. Additionally, the soil
temperature to a depth of 50 cm was measured at various points of the field. An important
prerequisite for these EM-38 measurements is that the water tensions should be at field capacity.
The distance between adjacent tracks was approximately 28 m, but a distance of up to 40 m
between the tracks was tolerable to create a valid survey. Within the tracks, the measuring point
distance varied between 1 and 8 m (average of 3 m), in accordance to the recording speed of one
point per second and a maximum speed of the sledge of 8 m per second. The readings provided
depth-weighted ECa measurements down to a depth of approximately 1.5 m. The soil temperatures
measured were used to correct the apparent electrical conductivity ECa for a temperature of 25°C
according to a function of Durlesser (1999).
Second step: Kriging.
Interpolation via ordinary point kriging (Davis, 1986; Oliver & Webster, 1990) provided a regular
mesh of interpolated data points across the field with a mesh size of 5 m (400 data points per ha).
Third step: Cluster analysis.
Clustering sorts a set of objects into groups (clusters) of objects which resemble each other with
respect to the variables. In this case, the interpolated ECa values were assumed as variables and
clustered via the hierarchical cluster analysis method according to Ward (Deichsel & Trampisch,
1985). The number of clusters was selected between 3 and 6 providing a map of clusters of the field
numbered in ascending order (from 1 to 6) according to their average ECa value. A cluster value
c can be calculated for each original EM-38 measurement location, using the number i, the median
medi, and the range ri of the cluster, and the ECa value measured at the location:
(1)
Each point of the original data set is then defined by its cluster value and its physical location inside
its cluster.
Fourth step: Principal components analysis.
ECa values, spatial distances to the nearest cluster border and cluster values of the original EM-
38 measurements were centered, scaled and transformed by a principal components analysis1. The
principal components are considered to be statistically independent (orthogonal, de-correlated).
760
Precision Agriculture
(
)
i
i
a
r
med
EC
i
c
−
+
=
. 
1 Principal component analysis routine is based on the available tools of MatLab of the MathWorks Inc. Natick,
MA 01760 (USA).


---

Fifth step: Forming a Pseudo Response Surface (PSR) design.
In an experimental setting, where all the design variables are controllable, response surface designs
represent an effective (model based) sampling strategy (Box & Draper, 1987), i.e. the response
surface design determines at what (x1, x2) design variable levels samples should be observed at, if
only a total of n samples can be collected. The minimum number of required samples will increase
as either the expected order of the regression model or the total number of design variables
increases. In the present study, a central composite surface design of second-order was chosen,
determining the design variable levels of nine samples.
However, in a typical survey, the potential design variables will rarely be statistically independent.
Therefore, to ensure the statistical independence of the design variables, the orthogonal data of the
first two principal components were taken as input to the response surface design instead of the
original data. The principal component data were centered (to a mean of zero) and scaled (i.e.
divided by the standard deviation). They were compared to the design levels of the response surface
design and data points near the design levels were selected. Of these, the set was chosen whose sites
were best distributed in the spatial area of the original field. The optimality criterion was to
minimise the following algebraic equation, describing the spatial uniformity of a set of points
distributed within a two-dimensional region (Lesch et al., 1995):
(2)
AD = Average Distance. N = Number of survey sites. Ψ = subset of survey sites of size n, n<N,
chosen by PRS design. di, i=1-N, is the physical distance from the ith survey site to the nearest site
in the PRS set.
Using this, sampling sites are selected that are distributed in a fairly uniform manner across the
entire field and whose principal component scores are close to the coordinates of the central
composite surface design. Actually, for any given sampling design of size n, this type of survey grid
will minimize both the maximum and the average distance between a prediction point and the
nearest survey point. The observed mean levels of the observations should be approximately equal
to the population means.
Results and discussion
Several fields in the south of Brandenburg state (Germany) were measured with EM-38 during
April 2002. The results presented here concentrate on one of these fields.
The soil water content levels were assumed to be approximately constant across the field at field
capacity. The survey data set consisted of 4547 readings. After interpolation via kriging (Figure
1), the ECa values were grouped in 5 clusters (Figure 2) by a cluster analysis according to Ward.
The initial field ECa data were validated to exclude faulty data or inappropriate site locations, since
bad instrument data can occur during rapid field survey operations. EM-38 readings can be
seriously distorted if small metallic objects are buried near the sample site. Therefore questionable
data and unsuitable sample sites were removed from the survey data, e.g. sites, which were located
in one cluster but displayed ECa values of another cluster. Sample sites close to or on a cluster
border were discarded as well.
The principal components analysis resulted in three principal components; the first two
components explained a variability of 99% (67.1% by the first principal component, 31.9% by the
second principal component). The first principal component was dominated by the ECa value and
the cluster value, the second component was mainly related to the distance of the sample site to
the cluster border.
Precision Agriculture
761
( ) (
) 
=
⋅
=
N
i
id
N
AD
1
1
ψ
.  


---

762
Precision Agriculture
Figure 1. Map of apparent electrical soil conductivity ECa (in mS/m) after kriging interpolation.
 
Figure 2. Map of apparent electrical soil conductivity ECa (in mS/m) clustered in 5 classes.


---

Figure 3 displays a plot of the first two principal components of the reduced data set of 860 sites
remaining, after being centered and scaled. Only one outlier was detected (more than 4 units away
from the bivariate principal component means, regard the solid circle of radius 4). But since it just
marginally exceeded the 4-unit threshold, this point remained in the survey data.
Precision Agriculture
763
 
Figure 3.Plot of principal component data overlaid on a second-order central composite design,
with optimal pseudo response surface sites circled.
 
Figure 4. Plot of sample sites in the field displaying good spatial uniformity.


---

The bivariate principal components plot of Figure 3 is overlaid with the chosen second-order
central composite design. It consists of nine points (squares), with four axial points (dotted circle
of radius 1.96), four cube points at (±1.13, ±1.13) (dotted square) and one center point. Circled
points mark the pseudo response surface sites, which were selected after correction according to
the spatial distribution uniformity algorithm.
In Figure 4, the physical locations are identified corresponding to sample sites in the field selected
by the pseudo response surface design. These sites are statistically representative and display
sufficient spatial uniformity.
The developed algorithm is a model-based non-random strategy to identify sampling sites. By
employing response surface design techniques in conjunction with spatial uniformity criteria, it
significantly increases the probability of choosing sampling sites, which are well balanced in both
a spatial and a statistical sense. Additionally, the number of sampling sites is greatly reduced in
comparison to random sampling designs.
Conclusion
A sampling site selection algorithm has been described incorporating both model-based and spatial
selection criteria. The algorithm uses a response surface design to select subsets of appropriate sites
for soil sampling and then iteratively selects sites from these subsets to produce a final
measurement set with a spatially uniform sampling pattern. The number of soil samples can be
minimized while still retaining prediction accuracy inherent in statistical sampling techniques,
hence facilitating an assessment methodology that can be applied in a rapid, practical and cost-
effective manner.
Acknowledgements
We would like to thank the scientists at US Water Conservation Laboratory, Phoenix, Arizona,
USA, providing helpful and valuable suggestions. The work reported is funded by the German
Ministry of Science and Research (Grant no. 0339992).
References
Box, G. E. P., Draper, N. R. 1987. Empirical Model-Building and Response Surfaces. John Wiley & Sons, New
York.
Davis, J.C. 1986. Statistics and Data Analysis in Geology, second edition. John Wiley & Sons, New York.
Deichsel, G, Trampisch, H. J. 1985. Clusteranalyse und Diskriminanzanalyse. ‘cluster analysis and
discriminant analysis.’ Gustav Fischer Verlag, Stuttgart and New York.
Domsch H., Giebel, A. 2001. Electrical conductivity of soils typical for the state of Brandenburg in Germany.
In: Grenier, G. and Blackmore, S. (eds): Proceedings of the 3rd European Conference on Precision
Agriculture, Montpellier, France, 1 373-378.
Durlesser, H. 1999. Bestimmung der Variation bodenphysikalischer Parameter in Raum und Zeit mit
elektromagnetischen Induktionsverfahren. ‘Determination of spatial and temporal variations of physical
soil parameters using electromagnetic induction methods.’ (FAM-Bericht Bd. 35). Shaker, Aachen.
Lesch, S.M., Strauss, D.J., Rhoades, J.D. 1995. Spatial prediction of soil salinity using electromagnetic
induction techniques 2. An efficient spatial sampling algorithm suitable for multiple linear regression
model identification and estimation. Water Resources Research 31 387-398.
McNeill, J.D. 1980. Electrometric terrain conductivity measurement at low induction numbers. Technical Note
TN-6. Geonics Ltd. Canada.
Oliver, M.A., Webster, R 1990. Kriging: a method of interpolation for geographical information system.
International Journal of Geographical Information Systems 4 313-332.
764
Precision Agriculture
