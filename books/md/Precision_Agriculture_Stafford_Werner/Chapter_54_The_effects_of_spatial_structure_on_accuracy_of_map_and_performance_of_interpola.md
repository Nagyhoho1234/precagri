# The effects of spatial structure on accuracy of map and performance of interpolation methods

*Source: Precision Agriculture (Stafford & Werner), pages 330-335*

The effects of spatial structure on accuracy of map and
performance of interpolation methods
A. Kravchenko
Department of Crop and Soil Sciences, Michigan State University, East Lansing, MI 48824-1325
USA
kravche1@msu.edu
Abstract
The objective of this study was to evaluate the effect of the strength of spatial correlation in the
data on the performance of (i) grid soil sampling of different sampling density and (ii) two
interpolation procedures, ordinary point kriging and optimal inverse distance weighting (IDW).
Data sets with different spatial structures were simulated based on the soil sample data. For the
most dense grid data, kriging estimates for data with strong spatial structures were 60-70% more
accurate than those achieved by using a field average value. For data with medium and weak spatial
structures, interpolated estimates were 40-45 % and 12-18% more accurate than the field average,
respectively. Kriging with known variogram parameters performed significantly better than the
IDW. However, when a reliable sample variogram could not be obtained from the data but the
variogram parameters were determined from sample variograms, kriging was less precise than
IDW.
Keywords: soil mapping, grid size, kriging, inverse distance weighting.
Introduction
Accurate mapping of soil properties is a critical constituent of successful site-specific agriculture
(Rossel and McBratney, 1998). A substantial amount of research has been conducted regarding the
appropriate number of samples needed to characterize a central tendency of a soil property with
a specified degree of accuracy (Webster and Oliver, 1990). However, the number of samples needed
to obtain an accurate map has attracted much less attention. Typically, the larger the number of
samples, the more accurate the map of the soil property (e.g., Wollenhaupt et al., 1994; Mueller
et al., 2001). However, the cost of sample collection and analysis can quickly exceed any potential
benefits from applying site-specific management. Hence, when choosing the optimal number of
soil samples for mapping soil properties, the number of samples needs to be balanced with
sampling costs. Although the importance of spatial structure for accurate mapping is generally
recognized (e.g., Sadler et al., 1998), no quantitative information exists regarding the level of
mapping accuracy that can be achieved with a certain number of soil samples for soil properties
of certain spatial structures. Another factor that affects mapping accuracy is the interpolation
procedure used to convert discrete sample data into a continuous map. The two methods most
commonly used in agricultural practice are inverse distance weighting (IDW) and kriging (e.g.,
Franzen and Peck, 1995). A number of studies have compared the performance of these methods
in agricultural settings (Wollenhaupt et al., 1994; Gotway et al., 1996; Kravchenko and Bullock,
1999; Mueller et al., 2001). However, the results are rather inconclusive with some authors favoring
IDW and others kriging.
The objectives of the study are (i) to evaluate the effect of sampling density on mapping accuracy
of soil properties with diverse spatial structures, and (ii) to compare performance of IDW and
ordinary kriging for interpolating soil properties with diverse spatial structures.
Precision Agriculture
329


---

Materials and methods
As a starting data set for simulating grid data with various spatial structures, I used 256 soil
potassium content (K) measurements collected from a 20 ha agricultural field in central Illinois
on a regular 16x16 grid with a distance between sampling locations of approximately 30 m. Based
on the original 256 soil samples, data sets with three different spatial structures were simulated
using a simulated annealing procedure (Deutsch and Journel, 1998). The simulated annealing
algorithm produces a new data set with desired statistical or geostatistical characteristics based on
the original data. The simulated annealing procedure begins with creating an initial data set by
assigning a random value at each of the grid nodes of the simulated data set. The random values
are drawn from the population distribution of the soil property constructed based on the original
measured soil sample data of the 256 data points. Then, the variogram of the initial simulated data
set is calculated and compared with the variogram of the desired spatial structure. After that, the
initial data set is perturbed by drawing a new value for a randomly selected grid node, the
variogram for the perturbed data set is again calculated and compared with the desired variogram.
If the perturbed value leads to a closer correspondence between the observed and desired
variograms, it is retained, otherwise a new random value is drawn and the calculations and
comparisons are repeated. The process continues until a variogram of the perturbed data set closely
matches the desired spatial structure. In this study, each simulated data set consisted of 2209 data
points located on a 47x47 grid with 9.7 m distance between the grid points. The simulated data sets
were assumed to represent an exhaustively sampled field. The variogram nugget to sill (N/S) ratio
was used as a characteristic of the strength in spatial structure of the data. The three spatial structure
scenarios considered in the study were weak (0.6 N/S ), medium (0.3 N/S ), and strong spatial
structure (0.1 N/S ).
A spatial correlation range of 97 m was used in all the simulations. The range was selected as an
average correlation range for the observed soil properties in the studied field. It was determined
based on preliminary sample variograms calculated from the 256 original soil samples and was
consistent with the correlation ranges for soil properties reported in the literature (Kravchenko and
Bullock, 1999; Mueller et al., 2001).
From the exhaustive data set, I selected (i) grid data sets of different sizes that were used later for
mapping the soil property and, (ii) 100 test data sets which were used for checking accuracy of the
maps created based on the grid data sets, where each test data set consisted of 200 points randomly
selected from the exhaustive data set with grid points excluded. The grid sizes and the distances
between grid points for each grid size are shown in Table 1. Examples of the data sets are shown
in Figure 1.
The other factor affecting the accuracy of kriging is the quality of the variogram model. Two
scenarios of fitting variogram models to sample variograms were considered. In the first scenario,
kriging with known spatial structure (KK), I assumed that the true spatial structure of the data
distribution was known for grid data sets of all sizes, as obtained from the sample variograms of
the exhaustive data sets. In the second scenario, kriging with unknown spatial structure (KU), I
calculated sample variograms based on the grid data and obtained parameters by fitting the sample
variograms with the variogram models (Geostatistical Analyst, ESRI, 2000).
The goodness-of-prediction criterion G (Gotway et al., 1996) was used to check and compare the
map accuracies:
G = (1-MSE / MSEaverage)100%
(1)
where MSE is the mean square error calculated as a sum of squared differences between the actual
test data values and the map estimates and MSEaverage is the mean square error obtained from using
a field average value as an estimate for all test data.
330
Precision Agriculture


---

Results and discussion
As expected, the mapping accuracy increased with the number of samples (Table 1). However, the
relationships between G values and the number of samples were different for data sets with
different spatial structures. For data sets with strong spatial structure, KK was more accurate than
the field average at all but the smallest grid size, i.e., the mean G values were significantly greater
than zero (P=0.01). For data sets with medium spatial structure, kriging was always more accurate
than the field average for grids with 49 to 529 grid points. For data sets with weak spatial structure
kriging was more accurate than the field average only at the two most intensive grids.
The range of G values obtained from 100 test data sets was surprisingly large supporting concerns
that a single test data set is not sufficient to draw conclusions regarding performance of sampling
schemes or interpolation methods.
The accuracy of kriging performance depends on accuracy of the spatial structure representation
by the sample variograms. The spatial structure was clearly seen in the variogram based on 529,
225, and 144 grid points, but it was poorly represented in the sample variograms calculated based
on 81, 64 and 49 points. Although 81 data points is formally sufficient for calculating a reliable
variogram, poor results at this grid size are most likely caused by the distance between the grid
points being equal to half of the spatial correlation range of the studied soil property. Grid sampling
schemes that can produce only a few points for the sample variogram at distances smaller than the
correlation range are notorious for poor representation of the data spatial structure. The importance
of not only the number of the grid points but also of the distance between grid points is supported
by the results of Shi et al. (2000). They observed G values as high as 28% for P interpolation with
just 30 grid samples. However, in their study the distance between the grid points (50 m) was less
than 1/3 of the spatial correlation range for P. Variogram deterioration occurred at even larger
numbers of grid points for data sets with a N/S ratio of 0.6, where the spatial structure often became
indistinguishable for data sets with as many as 225 grid points. Kriging with unknown spatial
structure (KU) for all N/S ratios performed similarly to KK at the four densest grids.
Optimal IDW performed as well as the KK for the grid with 259 points for all three N/S ratios
studied. There was a small but consistent advantage of using KK for all N/S ratios at grids with
approximately 144 grid points and less. Accuracy of KK was either higher than that or at least the
same as that of optimal IDW. For any grid size, IDW did not produce significantly higher G values
Precision Agriculture
331
(•) an exhaustive data set obtained by
simulated annealing from original soil
samples,
(•) grid samples used for creating interpolated
soil property maps,
(×) one of 100 test data sets consisting of 200
points randomly selected from the
exhaustive data set.
Figure 1. Example of the data sets used in the study.


---

than KK. At sparse grids (with fewer than 36 grid points and a distance between grid points greater
than 80 m) both KK and IDW had very small mean G values. However, KK produced positive
mean G values in almost all instances, while IDW had a number of negative values. This implies
that kriging should be preferred to IDW for grids with a relatively small number of samples if the
true shape of the spatial structure is known or can be obtained from previous sampling or auxiliary
information.
There was no consistent difference between performance of IDW and KU, except that for soil
properties with a N/S ratio of 0.1, KU performed somewhat better than IDW. Kriging with
unknown spatial structure was not possible for grids with 49 grid points and fewer. No matter how
carefully spatial structure is determined, KU performance still is not expected to be better than that
of KK. Although KK produced statistically significantly more accurate results than IDW in the
majority of cases, the magnitude of the differences was relatively small. Therefore, if the spatial
structure of the data is not known, IDW can be expected to produce results almost as accurate as
those of kriging.
Conclusions
This study demonstrated that the accuracy achieved in mapping soil properties strongly depends
on spatial structure. Soil properties with strong and medium spatial structure can be mapped
relatively accurately even with a small number of sample locations. Accurate maps of soil
properties with weak spatial structures could be obtained only with very intensive sampling. At
least several test data sets are needed for making decisive conclusions regarding either selection
of an optimal sampling scheme or performance of an interpolation procedure. When variogram
parameters are known from either previous sampling or auxiliary information kriging should be
preferred to IDW. However, IDW is recommended to be used for small data sets for which
variogram parameters are not known and for the data sets with large distances between the grid
points.
References
Deutsch, C.V., and Journel A.G.. 1998. GSLIB Geostatistical software library and user’s guide. Second edition.
Oxford university press. New York.
Franzen, D.W., and Peck T.R.. 1995. Field soil sampling density for variable rate fertilization. Journal of
Production Agriculture 8 568-574.
Gotway, C.A., Ferguson, R.B. Hergert, G.W. and Peterson T.A.. 1996. Comparisons of kriging and inverse-
distance methods for mapping soil parameters. Soil Science Society of America Journal 60 1237-1247.
Kravchenko, A., and Bullock D. G. 1999. A comparative study of interpolation methods for mapping soil
properties. Agronomy Journal 91 393-400.
Mueller, T.G., Pierce, F. J. Schabenberger, O. and Warncke D. D. 2001. Map quality for site-specific fertility
management. Soil Science Society of America Journal 65 1547-1558.
Rossel R.A.V., and McBratney A.B.. 1998. Soil chemical analytical accuracy and costs: implications from
precision agriculture. Australian Journal of Experimental Agriculture 38 (7) 765-775.
Sadler, E.J., Busscher, W.J. Bauer, P.J. and Karlen D.L. 1998. Spatial scale requirements for precision farming:
A case study in the southeastern USA. Agronomy Journal 90 191-197.
Shi, Z. , K.Wang., J.S. Bailey, C.Jordan, and A.J. Higgins. 2000. Sampling strategies for mapping soil
phosphorus and soil potassium distributions in cool temperate grassland. Precision Agriculture 2 347-357.
Webster, R., and M.A. Oliver. 1990. Statistical Methods in Soil and Land Resource Survey. Oxford
University Press, New York.
Wollenhaupt, N.C., R.P. Wolkowski, and M.K. Clayton. 1994. Mapping soil test phosphorus and 
potassium for variable-rate fertilizer application. Journal of Production Agriculture 7 441-448.
332
Precision Agriculture


---

Precision Agriculture
333
Table 1. G values for soil K content (a moderately variable soil property with CV=40 %). G values shown are the averages from the 100 test data
sets, standard deviations are shown in parenthesis.
Sample Distance 
Kriging
IDW
size
between 
grid points, with spatial structure known (KK)
with spatial structure unknown (KU)
m
N/S ratio
N/S ratio
N/S ratio
0.1
0.3
0.6
0.1
0.3
0.6
0.1
0.3
0.6
529
20
66.8(3.2)a1
45.0(4.8)a
13.4(4.5)a
66.6(3.7)a2
43.5(4.4)a
11.8(4.6)a
66.1(3.8)a1 a2
44.1(5.3)a a
12.9(4.9)a a
225
30
60.5(4.5)a
36.5(5.8)a
11.2(4.8)a
58.1(5.9)a
36.5(5.1)a
10.6(4.8)a
55.8(5.4)b b
35.8(5.1)a a
9.5(4.7)b a
144
40
56.2(3.9)a
28.1(5.8)a
7.6(3.8)a
56.4(4.2)a
27.6(5.7)a
6.7(3.6)a
52.9(4.4)b b
27.5(5.3)a a
6.2(4.0)b a
81
50
44.5(5.6)a
20.6(5.4)a
1.5(4.8)a
43.0(4.5)a
19.6(4.4)a
2.0(4.5)a
39.1(5.1)b b
14.4(6.0)b b
0.8(3.9)a a
64
60
36.0(5.0)a
18.2(4.7)a
3.2(3.3)a
31.4(4.2)a
17.7(4.0)a
2.4(3.7)a
31.1(6.5)b a
14.9(5.2)b b
1.3(3.3)b a
49
70
19.3(5.3)a
11.7(4.9)a
1.3(3.4)a
-0.2(2.9)a
9.2(4.9)a
0.3(1.9)a
17.7(5.8)b b3
8.9(4.4)b a
0.4(3.1)a a
36
80
13.8(5.2)a
8.0(4.4)a
0.3(3.4)a
-
-
-
10.2(4.8)b
5.1(4.2)b
-1.9(3.6)b
25
90
10.1(5.0)a
2.6(3.3)a
-0.8(2.5)a
-
-
-
5.9(3.4)b
0.5(4.1)b
-3.7(2.8)b
16
100
7.3(3.8)a
-0.7(2.7)a
0.1(1.3)a
-
-
-
3.9(3.0)b
-5.6(3.5)b
-4.0(2.8)b
9
110
3.0(3.1)a
7.7(2.2)a
0.5(1.1)a
-
-
-
-0.7(2.8)b
0.9(2.6)b
-6.4(3.3)b
1G values for KK and IDW of the same grid size and the same N/S ratio followed by the same letter are not significantly different (P=0.01)
2G values for KU and IDW of the same grid size and the same N/S ratio followed by the same letter are not significantly different (P=0.01)
3Bold font is used to highlight the cases when IDW was significantly better than KU (P=0.01).
