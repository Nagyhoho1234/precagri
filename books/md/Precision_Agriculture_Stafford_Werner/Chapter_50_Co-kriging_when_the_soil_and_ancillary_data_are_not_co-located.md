# Co-kriging when the soil and ancillary data are not co-located

*Source: Precision Agriculture (Stafford & Werner), pages 304-309*

Co-kriging when the soil and ancillary data are not co-located
R. Kerry and M.A. Oliver
Department of Soil Science, University of Reading, Reading, England RG6 6DW
asr99rk@reading.ac.uk
Abstract
Data such as digitized aerial photographs, electrical conductivity and yield are intensive and
relatively inexpensive to obtain compared with collecting soil data by sampling.  If such ancillary
data are co-regionalized with the soil data they should be suitable for co-kriging. The latter requires
that information for both variables is co-located at several locations; this is rarely so for soil and
ancillary data. To solve this problem, we have derived values for the ancillary variable at the soil
sampling locations by averaging the values within a radius of 15 m, taking the nearest-neighbour
value, kriging over 5 m blocks, and punctual kriging. The cross-variograms from these data with
clay content and also the pseudo cross-variogram were used to co-krige to validation points and
the root mean squared errors (RMSEs) were calculated. In general, the data averaged within 15m
and the punctually kriged values resulted in more accurate predictions. 
Keywords: co-kriging, aerial photographs, soil, cross-variogram, pseudo cross-variogram
Introduction
Site-specific management of land requires detailed information on the within-site variation of
several soil properties. Geostatistical methods provide reliable predictions at unsampled locations,
but they generally require more data than can be afforded in many surveys. If variograms of the
properties exist they can be used to guide future sampling to ensure that the data are spatially
dependent. Nevertheless, the soil data are likely to be sparse. If the soil properties of interest are
related to ancillary data, such as yield from a yield monitor, digital information from aerial
photographs or field-measured electrical conductivity, which are generally more intensive and less
expensive to obtain, they could be used to improve prediction.
The potential value of ancillary data to provide information on soil properties has long been
advocated in the precision agriculture literature (Blackmer et al., 1995; Mulla, 1997; Yang &
Anderson, 1999). The spatial patterns evident in ancillary and soil data suggest that they are often
related. Kerry & Oliver (2001) showed by a variogram analysis that data from aerial photographs
and electrical conductivity have similar ranges to each other and to some of the more permanent
soil properties. These relations suggest that such ancillary data should be suitable for improving
the spatial predictions of the more sparse soil properties. The co-regionalization between two
properties measured at different intensities, but at co-located sites, can be described by the cross-
variogram, which can be modelled to provide the parameters for co-kriging.
Co-regionalization analysis with ancillary data, however, is not straightforward because they are
rarely co-located with the soil data. Nevertheless, the distance between the locations of the two
types of data is usually small. Since the ancillary data are intensive and there is less unresolved
spatial variation (as seen in the smaller nugget variances of their variograms), the aim is to obtain
values at the soil sampling locations. We examine several methods of adjusting the data from an
aerial photograph to the same locations as percentage clay to compute cross-variograms, namely:
(a) an average of all values within a 15 m (half the sampling interval) radius, (b) the value at the
nearest point, (c) kriging over 5 m blocks, (d) punctual kriging, and (e) the pseudo cross-variogram.
Although Bishop and McBratney (2001) used ancillary data to improve the prediction of soil
Precision Agriculture
303


---

properties by regression kriging and other methods they did not consider how to obtain ancillary
values at the same locations as those of the soil.
Methods
The study site is a 15.27 ha arable field on the Chalk Ridgeway, Berkshire, England with a south
facing slope that is steep in places. Samples of the topsoil were obtained in February and March
2000 at the nodes of a 30 m grid. Six cores of soil were taken within 1 m of each node and bulked.
Percentages of sand (> 63 µm ), silt (2- 63 µm) and clay (<2 µm) were then determined from the
air-dry < 2 mm fraction by laser granulometry.
A true-colour aerial photograph of the bare soil taken in August 1991 was scanned at a resolution
of 75 dpi which resulted in a ground pixel size of 3.4 m (Jensen, 1996). The image was geo-
corrected to British Ordnance Survey coordinates using ground control points from a DGPS survey
of the field boundary. Digital numbers for blue, green and red wavelengths were then extracted for
further analysis.
Geostatistical analysis
Experimental variograms were computed for clay and the three wavebands. That for the blue
waveband was the most similar to the variogram of clay so the blue reflectances were selected for
co-kriging (see Webster and Oliver, 2001 pp. 193-217 for the theory). To compute cross-
variograms, values for the blue waveband were derived from the 3.4 m grid to coincide with the
nodes of the 30 m grid where clay content had been measured by the methods (a-d) described in
the introduction The pseudo cross-variogram was also computed (Clark et al.,1989; Myers 1991);
this was done on standardized data. 
The clay data on the 30 m grid were sub-sampled to a 60 m grid, and the sampling points removed
(three quarters of the original points) were retained for validation. Cross-variograms were
computed from clay and each type of derived reflectance data (a-d) and by the pseudo cross-
variogram. The model parameters of the cross-variograms were used together with the clay data
on the 60 m grid and the blue reflectances on the 30 m grid to punctually co-krige clay content at
the validation sites. The ranges of the variograms were similar and the average range was used as
the maximum extent of the kriging neighbourhood for all analyses. The same model parameters
were also used with clay (60 m grid) and blue reflectances for the 30 m grid together with the
original blue data for the whole field to co-krige clay to validation points.  The auto-variogram of
clay (30 m grid) was used with the values of clay on the 60 m grid to predict at the validation sites
by auto-kriging. The co-kriged and auto-kriged predictions at the validation points were compared
with the original values and the root mean squared errors (RMSE) were computed.
Results and discussion
The maps of topsoil clay content and blue reflectance have similar patterns of variation (Figure 1
a and b); soil with a large clay content generally occurs in the areas with large blue reflectance
values (dark coloured areas in Figure 1b). The variograms for clay content and blue reflectance
(Figure 1 c and d) also have similar ranges, 77m and 87 m, respectively, showing that the spatial
structures for the two variables have similar extents. These observations suggest that these data are
probably co-regionalized, and that the more intensive data (blue reflectances on a 3.4 m grid) could
improve the predictions of clay content (measured on a 30 m grid) by co-kriging.
304
Precision Agriculture


---

Table 1 shows that when blue reflectance data is extracted by different methods the characteristics
of variation in the data alter. Figure 2 shows the experimental cross-variograms (symbols), models
(fine lines), and the hulls of perfect positive and negative correlation (bold lines) for the various
sources of the 30 m blue reflectance data and the pseudo cross-variogram. Those for the average
Precision Agriculture
305
 (b)
(d)
0
10
20
30
40
0
30
60
90
120
150
Lag Distance (m)
semi-variance (%)
0
100
200
300
400
0
30
60
90
120
150
Lag Distance (m)
semi-variance (DN)
a
b
c
d
Figure 1. Maps and variograms of: clay content (a and c, respectively) and blue reflectance (b and
d, respectively).
Table 1.Summary statistics for Blue Reflectance Data (a) original 3.4m grid,(b) 30 m grid (b) 30m
and 3.4 m grids.
Data
Mean
Min.
Max.
Range
Variance
Standard
Skew
deviation
(a) Original
147.9
59
213
154
432.3
20.79
-0.37
(b) Average30m
148.6
104.3
187.4
83.1
275.0
16.58
-0.22
Nearest value30m
107.9
79.0
149.0
70.0
287.4
16.95
0.48
Block kriging30m
145.2
84.1
183.7
99.6
378.2
19.45
-0.43
Punctual kriging30m
145.4
80.7
185.0
104.2
396.7
19.92
-0.51
(c) Averageall
147.9
59
213
154
431.0
20.76
-0.37
Nearest valueall
147.6
59
213
154
441.0
21.00
0.38
Block krigingall
147.9
59
213
154
429.9
20.74
-0.36
Punctual krigingall
147.9
59
213
154
432.0
20.79
-0.37


---

data and the pseudo cross-variogram show the strongest co-regionalization; the cross-variograms
are closest to the hull of perfect positive correlation.
Table 2 gives the RMSEs for auto- and co-kriging using clay on the 60 m grid to krige to the
validation points. The RMSEs for co-kriging with the 30 m blue reflectance values are smaller than
that for auto-kriging, showing that co-kriging has improved the accuracy of the predictions by
between 3.8 % (nearest value) and 20.3 % (average). The RMSE30ms for the average reflectance
within 15 m and the pseudo cross-variogram were the smallest as we should expect from the strong
co-regionalization. Table 2 shows that when all the blue reflectance data, together with the 30 m
data, were used for co-kriging the RMSEalls are larger than that for auto-kriging. The RMSEall
306
Precision Agriculture
(a) 
(b) 
(c) 
                 (d) 
(e) 
-120
-90
-60
-30
0
30
60
90
120
0
50
100
150
Lag distance (m)
cross-variance
-120
-90
-60
-30
0
30
60
90
120
0
50
100
150
Lag distance (m)
cross-variance
-120
-90
-60
-30
0
30
60
90
120
0
50
100
150
Lag distance (m)
cross-variance
-120
-90
-60
-30
0
30
60
90
120
0
50
100
150
Lag distance (m)
cross-variance
-1
-0.8
-0.6
-0.4
-0.2
0
0.2
0.4
0.6
0.8
1
0
50
100
150
Lag distance (m)
cross-variance
Figure 2.Experimental and model cross-variograms computed using:(a) average within 15 m,(b)
nearest value, (c) block kriged and (d) punctually kriged data, and (e) pseudo cross-variogram.
Table 2. Root mean squared errors (RMSEs).
Method used for prediction
RMSE (% dag kg-1)
Auto-kriging
5.58
Co-kriging:
RMSE30m (%dag kg-1)
RMSEall(%dag kg-1)
Average
4.45
6.28
Nearest value
5.37
7.77
Block kKriging
5.23
7.01
Punctual Kkriging
5.09
5.93
Pseudo -cross- variogram
4.62
6.11


---

value for punctually kriged data is the smallest, but that for the average within 15 m and the pseudo
cross-variogram are similar. Co-kriging was repeated using the same cross-variograms but after
removing the blue data that was co-located with soil data. Although this reduced the RMSEs for
each method, they were still larger than that for auto-kriging.
To examine possible causes for the larger RMSEs above, the average and punctually kriged
methods were used to derive blue reflectance values on 5 m and 10 m grids. From these data,
subsets on a 30 m grid were extracted that were co-located with the soil sampling points. Cross-
variograms were computed for the 30 m data extracted from the 5 m and 10 m grids. In addition,
pseudo cross-variograms were computed for the same data. The parameters for these cross-
variograms were used to punctually co-krige to the validation points. The RMSEs for the 5 m data
and both pseudo cross-variograms were still larger than that for auto-kriging. However, the RMSEs,
5.20 % and 5.41 %, for the average and punctually kriged data, respectively from the 10 m data
were smaller than that for auto-kriging, 5.58 %. The cross-variogram for the 10 m average data is
shown in Figure 3a. Finally, the parameters from the average 10 m cross-variogram were used to
block co-krige using the 30 m clay data. The map of these predictions (Figure 3b) shows more
detail in the variation of clay content than the auto-kriged map (Figure 1a). RMSEs suggest that
co-kriging in this way results only in a 6.8 % improvement in predictions on average over auto-
kriging.
Conclusions
Maps and variograms of clay content and blue reflectance data suggest that co-regionalization
among the variables is likely at this site. All methods used to compute cross-variograms and to co-
krige gave smaller RMSEs than that for auto-kriging with data on the 30 m grid. However, when
all the reflectance data were used to co-krige all methods resulted in larger RMSEs than auto-
kriging. In both cases the cross-variograms from the average and punctually kriged data, and the
pseudo cross-variogram resulted in smaller RMSEs than those based on the nearest value and block
kriging. Summary statistics for each data set (Table 1) showed that the range of values and
variances for the 30 m reflectance data were smaller than for the full data and suggested that auto-
kriging outperformed co-kriging when the derived 30 m data and that for the whole field were used
because the latter are more noisy, but the cross-variogram which is used for co-kriging is based on
the former. The data derived on a 10 m grid by averaging and punctual kriging and sub-sampled
to a 30 m grid resulted in the smallest RMSE and these data were used for mapping.
Precision Agriculture
307
(a) 
(b)
 
-120
-90
-60
-30
0
30
60
90
120
0
50
100
150
Lag distance (m)
cross-variance
Figure 3. (a) Cross-variogram of and (b) co-kriged map of clay content using the average blue
reflectance data within a radius of 5 m on a 10 m grid.


---

This study has shown a possible solution for moderately improving prediction with intensive
ancillary data when they are not co-located. The ideas described here need to be validated at other
sites and with different kinds of ancillary data. The results suggest that the data derived from the
average values and punctual kriging are the most suitable for improving the accuracy of
predictions. Clearly, taking advantage of intensive ancillary data to improve predictions of more
sparse soil data by co-kriging is not straightforward, but it is feasible. The approach outlined here
could be used to derive data for other interpolation methods like regression kriging which might
result in larger improvements in predictions when the spatial relationship between two variables
is not linear.
Acknowledgements
We thank Mr P. King (Farm Manager, Yattendon Estates) for his help, Professor R. Webster,
Rothamsted, and Mr B. Ingram for the use of computer programs, and the University of Reading
and the Fertiliser Manufacturers’Association for supporting this research.
References
Bishop, T.F.A and McBratney, A.B. 2001. A comparison of prediction methods for the creation of field-extent
soil property maps. Geoderma 103 149-160.
Blackmer, T.M., Schepers, J.S., and Meyer, G.E. 1995. Remote sensing to detect nitrogen deficiency in corn.
In: Proceedings of Site-Specific Management for Agricultural Systems. Proceedings of the 2nd
International Conference, eds. P.C. Robert, R.H. Rust, and W.E. Larson, ASA, CSSA, SSSA, Madison,
pp. 505-512.
Clark, I., Basinger, K.L. and Harper, W.V. 1989. MUCK - A novel approach to co-kriging. In: Proceedings of
the Conference on Geostatistical, Sensitivity, and Uncertainty: Methods for Ground-Water Flow and
Radiometric Transport Modeling, ed. B. E. Buxton, Batelle Press, Columbus, USA pp. 473-494.
Jensen, J.R. 1996. Introductory Digital Image Processing. A remote sensing perspective, Prentice Hall, Upper
Saddle River, New Jersey., 318 pp.
Kerry, R. and Oliver, M.A. 2001 Comparing spatial structures in soil properties and ancillary data by using
variograms. In: ECPA 2001, Proceedings of the 3rd European Conference on Precision Agriculture, Vol.
1. eds. G. Grenier and S. Blackmore, Agro Montpellier, France, pp. 413-418.
Mulla, D.J. 1997. Geostatistics, remote sensing and precision farming. In: Precision Agriculture: Spatial and
Temporal Variability of Environmental Quality, eds. J.V. Lake, G.R. Bock and J.A. Goode, John Wiley and
Sons Ltd., Chichester, England, pp. 100-119.
Myers, D.E. 1991. Pseudo-cross variograms, positive-definiteness, and co-kriging. Mathematical Geology 23
805-816.
Webster, R., and Oliver, M.A. 2001. Geostatistics for Environmental Scientists, J. Wiley & Sons, Chichester,
271 pp.
Yang, C., and Anderson, G.L. 1999. Airborne videography to identify spatial plant growth variability in grain
sorghum. Precision Agriculture 1 67-79.
308
Precision Agriculture
