# Error propagation in agricultural models

*Source: Precision Agriculture (Stafford & Werner), pages 560-567*

Error propagation in agricultural models
D. Purnomo1, R.J. Corner1 and M.L. Adams2
1Department of Spatial Sciences, Curtin University of Technology, PO Box U1987, Perth Western
Australia, 6845
2CSBP futurefarm PO Box 345, Kwinana, Western Australia 6167, Present address: Silverfox
Solutions 1B/1 Sarich Way Technology Park, Bentley, Western Australia 6102
R.Corner@curtin.edu.au
Abstract
Spatially distributed agricultural models rely for their operation on a number of value surfaces
representing their various input parameters. Each of these surfaces will contain some error, due in
part to the sampling and interpolation techniques used to generate the surfaces. The degree to which
those errors are propagated through the model, often with amplifying effects, depends on the
magnitude of the input errors and on the mathematical form of the model. This work investigates
the effects of sample spacing and interpolation on model input error and illustrates the effects of
propagation through a simple fertiliser recommendation model using sample spacing and
interpolation methods such as those that might be used in practice.
Keywords: crop models, interpolation, soil sampling, error propagation.
Introduction
When agricultural models are used to for tasks such as fertiliser requirement estimation the data
used in those will contain a degree of error. Some of this error is due to measurement techniques,
whilst other errors are due to the sampling interval and interpolation methods used to generate
surfaces from individual observations. The research reported here had two main objectives relating
to the propagation of error in agricultural models. The first was to determine the optimum data
density, interpolation method and methods of quantifying data error for field soil samples. The
second was to illustrate the effect of propagation of those errors through a typical model using
interpolated soil property surfaces.
Agricultural models
Uniform fertiliser application in a field is generally based on some form of recommendation, either
from experience or from the use of a simple extension tool such as a “Nitrogen Calculator” sourced
from a state or national Department of Agriculture. Both of these are forms of agricultural model.
The one based on experience is necessarily fuzzy whereas a Nitrogen Calculator is a parameterised
mathematical model. One set of values for a number of variables will be taken to represent the
whole field. The accuracy of the result of the calculation depends on two things; the errors
associated with the inputs and the effect of the mathematical function on the propagation of those
errors.
For precision agriculture, a spatially variable fertiliser recommendation rate is usually determined
by using a spatial version of a parameterised mathematical model. When such a model is
implemented in a raster GIS, using map algebra, then a large number of individual calculations are
carried out using the cell values of the various inputs. The data sources are essentially surfaces
represented by these cell values and may comprise data that have been acquired in a number of
ways. In particular they may have been sampled at a number of different spatial resolutions and
Precision Agriculture
559


---

accuracies. For example, prior yield data may be sampled on a nominal 25 square metre cell whilst
soil information may come from much more widely spaced samples.
Although some covariance is to be expected between some of the properties and other data used
in agricultural models, in general most properties will vary at differing spatial frequencies.
Sampling at less than optimal spatial frequencies will introduce errors into the surfaces used.
Additional errors will be introduced into surface estimation by the use of inappropriate
interpolation techniques. These combined errors are then propagated and possibly amplified into
the fertiliser recommendation surfaces by the modelling process. This paper looks at determining
the appropriate sampling spacing for some properties at a particular location and then looks at the
effect of errors on a nitrogen recommendation model
The sampling interval used for any one data layer is governed by a number of considerations. These
are both scientific and practical in origin. Scientific considerations relate to the inherent spatial
variability of the parameters under consideration. Practical considerations relate mainly to the
economics of sample collection and analysis. Work has been done on the development of methods
to use ancillary data to guide the stratification of areas in order to minimise the number of samples
required. One such example is the Variance Quad-Tree method proposed by McBratney et. al.
(1999). Such methods however are not always available to the farmer and many would chose a
regular grid sampling scheme as being the conservative choice to ensure that the surface is
adequately represented
The model used
The agricultural model investigated in this work is an adapted version of the Seasonal Protein
Likelihoods and Tradeoffs model (SPLAT) (Adams et. al., 2000) which determines among other
things the nitrogen required to obtain maximum wheat yield.
SPLAT has been implemented as an ArcView routine using Avenue scripting. In its original form,
the routine determines the amount of urea required to achieve maximum wheat production. The
modified version, referred to here as MeSPLAT, adds the ability to determine the most economical
amount of urea required to achieve maximum profit. It also predicts the amount of wheat
production (with or without any additional urea), and quantifies the amount of error propagated
due to the model.
Inputs to MeSPLAT are a number of value surfaces, which represent the real world surfaces and
have generally been derived by sampling and interpolating point sample data. Associated with each
of these value surfaces is an error surface.
The sources of errors in surfaces
No measurement made is ever exact. In the process of representing a surface, errors may be
introduced into data by the use of poor quality equipment, inaccurate soil sampling, imprecise
analysis in the laboratory, poor data processing (spatially or non-spatially) and limitations of the
techniques used to create a representative surface. Considerable research has been conducted on
quantifying errors propagated in map algebra, such as First Order and Second Order Taylor Series
methods (Heuvelink, 1998).
Materials and methods
Experimental site location
The experimental work was carried out on a mixed cropping and livestock enterprise near Yuna
some 70 km inland from Geraldton on the West Australian coast. Yuna is part of the northern wheat
560
Precision Agriculture


---

belt, a narrow region between the Indian Ocean coast and the semi-desert inland. In this area,
rainfall is low to moderate, falling generally between March and September. Summer rainfall is
rare and temperatures range from 30°C-37°C. During winter the temperatures are mild, around
16°C-22°C (Thompson, 2002).
Determination of optimal spacing and error estimation techniques
In order to investigate the optimal spacing for soil property sampling at this location, an assumption
was made that an airborne gamma radiometric image can act as a surrogate for soil property variation.
This assumption is backed up by work such as Cook et. al. (1996) and Wilford et. al. (1996).
The gamma radiometric Thorium channel was used as a soil surrogate surface, and was sampled
at 25, 50, 100 and 200 m spacings. The sample was drawn from the area covered by a small (24
ha.) paddock that was about to be sown to wheat. In order to examine the spatial structure of the
data a variogram was generated from the 25m sampling. This is shown in Figure 1. At this density
there are 380 sample point in the paddock. This is regarded by most authorities as being an
adequate number of samples to generate a variogram.
From the variogram it can be seen that there is some spatial structure in the data at distances of up
to about 300m. The fitted model in Figure 1 is spherical and is shown for illustrative purposes only.
From this variogram it can be inferred that interpolation over distances up to about 300 m is
possible. However the large spread of points shows how weak the model fit is and suggests that
the use of a global model, such as this, for kriging would not be appropriate. Local interpolation
methods are to be preferred.
The point data from these sample drawings were re-interpolated into surfaces using the Spline and
Inverse Distance Weighting interpolation methods in ArcGIS. The resulting interpolated surfaces
were then compared with the actual thorium data and error surfaces were derived from the
difference. In a field measurement situation, this comparison would not be possible, so two
different techniques by which the error surface may be estimated were investigated. These first of
these techniques derived a set of point estimates of interpolation error by the use of cross-
validation. This procedure removes each point in turn from the input data set and re-interpolates
to predict the value at that point. The other technique, referred to here as simple differences, derives
a set of point estimates of error by subtracting the actual values at each input point from the
interpolated surface. The error points generated by this method for the IDW interpolator all have
a value of zero since IDW is an exact interpolator. These point estimates of error were interpolated
into the estimated error surfaces, which were then evaluated against the appropriate actual error
surface. This approach will smooth the error surface, so we will underestimate the impact of
prediction errors in subsequent analyses, but the objective of this paper is to indicate how errors
Precision Agriculture
561
 
Figure 1.Variogram for sampled thorium data.


---

may propagate through recommendation models. Better estimates of error can be obtained using
simulation or non-linear kriging techniques. However, these techniques require a greater number
of sample points than would have been practical to collect in an experiment that was designed to
approximate on-farm conditions.
Extension of SPLAT model
The SPLAT model determines the amount of nitrogen required, above that currently available, to
increase wheat production to the maximum achievable production. It requires, as input data, the
maximum achievable yield, previous lupin yield, organic matter (percent) and gravel content
(percent). The model has been extended to include a profit maximization routine and to propagate
estimated errors in the input data through to error estimates for the various outputs. The modified
model is referred to as MeSPLAT and a schematic diagram of its operation is shown in Figure 2.
The profit maximisation routine adopted for this work incorporates expected selling price of grain,
cost of fertiliser and its application, but does not include fixed costs such as loans on land etc.
MeSPLAT also requires surfaces of maximum achievable wheat yield and prior lupin production
as input. In this work, prior lupin data was available direct from yield monitor information whilst
the achievable yield data was derived from prior yield information covering a number of years and
from climatic predictions using a French and Schultz model. This is a development of the approach
used by the Achiever software (Corner and Adams, 2000). Full details of the extension of the model
are available in Purnomo (2002).
Field work
Field sampling was carried out at the 100m spacing determined to be optimum and the results sent
to the CSBP laboratories in Perth for analysis. Thirty-eight soil samples were taken from a 24 ha
paddock in early May 2002. The sampling and analysis techniques used were those that would be
used for any commercial analysis of soil samples by a grower. A discussion of these methods can
be found in Adams et al. (1999). It should be noted that a sample spacing of 100m considerably
562
Precision Agriculture
 
int
er
pol
ate
Value  
Surfaces   
Error  
Surfaces 
  
Nitrogen 
Available
Profit   
Maximisation 
Comm. Lab. 
Analysis
Soil  
Sampling 
Maximum 
Urea Required 
and 
Propagated 
error 
Nitrogen  
Recommend 
Pre dicted  
Yield an d  
Propagated 
error  
Urea 
Recommend 
and 
Propagated 
error 
Maximum  
Profit a nd  
Propagated  
error  
Point Data
Predicted 
Minimum 
Yield and 
Propagated 
error  
MeSPLAT  
PreProcess   
MeSPLAT 
 
Figure 2. Schematic representation of MeSPLAT.


---

greater than would be economically acceptable to most farmers in relatively low production area
such as the northern wheatbelt.
Data processing
The values for organic carbon content and gravel content were provided in point data format. The
data were then interpolated into surfaces using the spline interpolation method. The error surfaces
were created from the cross validation values given by the interpolation, these methods of
producing value and error surfaces having been determined as the most accurate. For full details,
see results below.
The input surfaces (i.e. maximum achievable yield, prior lupin production, organic carbon content
and gravel content) were fed into the MeSPLAT model to produce a set of results: the predicted
minimum wheat production, the predicted wheat production (when using the amount of urea
recommended), the maximum amount of urea required, the recommended urea required and
maximum profit. Each of these surfaces was accompanied by a surface representing errors
propagated by the function used to create it.
Results and discussion
Determination of optimal spacing and error estimation techniques
Table 1 shows the results of the comparisons between the different interpolation methods for a
range of sample size drawings. From 25 m to 100 m, a doubling of the sample spacing produces
little increase in the RMS value of the differences. However, moving from 100m to 200m
effectively doubles the magnitude of the difference in RMS values. For all spacings, spline
interpolation consistently provides the best result. Consequently, a spacing of 100m and spline
interpolation were chosen as the techniques for parameterising the test model.
Table 2 shows the RMS values for comparisons between different methods of error estimation and
the actual error surface. This shows that for the optimum spacing of 100m, cross validation values
provided the best error estimation method.
Propagation of error through the model
The mean recommendation for urea required for maximum profit was 121 kg/ha. However, the
mean error associated with this is +/- 76 kg/ha or some 62% of the recommended application. The
sensitivity of the model was investigated, by perturbation of surface error values, to determine
which individual input data errors were predominant. The model was shown to be particularly
sensitive to (ferruginous) gravel. Further details are available in Purnomo (2002)
Precision Agriculture
563
Table 1. Root mean square values of the difference between actual (Thorium) surface and
interpolated surface.
Grid
Spline
IDW
25 m
0.905
0.899
50 m
0.924
1.286
100 m
1.109
2.044
200 m
2.074
2.626


---

Conclusion
Attention needs to be paid to the accuracy of input data when using agricultural models to calculate
spatially variable fertiliser recommendations. Soil sampling techniques and interpolation methods
need careful selection. Sampling methods frequently underestimate gravel content, yet they appear
to be the primary sources of errors, at least for this model.. Similarly, estimation of achievable yield
is critical. This parameter is largely based on climatic predictions which are generally of dubious
accuracy.
Acknowledgements
The work reported here formed part of a study funded by a Curtin University small Linkage Grant.
The Industry linkage partner was CSBP Wesfarmers.
References
Adams, M. L., Cook, S. E. and Bowden, J. W. 2000. Using Yield Maps and Intensive Soil Sampling to Improve
Nitrogen Fertiliser Recommendations From A Deterministic Model in the Western Australian Wheatbelt.
Australian Journal of Experimental Agriculture, Vol. 40, No. 7, pp. 959-968.
Cook, S. E., Corner, R. J., Groves, P. R. and Grealish, G. J. 1996. Use of Airborne Gamma Radiometric Data
for Soil Mapping. Australian Journal of Soil Research. Vol. 34, pp. 183 -194.
564
Precision Agriculture
Table 2.Root mean square of the difference between temporary error surfaces and interpolated
error surface.
Simple difference
Cross validation
Grid
Spline
IDW
Spline
IDW
25 m
0.945
0.899
0.905
0.947
50 m
0.961
1.286
0.944
1.522
100 m
1.494
2.044
1.122
2.044
200 m
3.453
2.626
2.688
4.573
Table 3. Results of propagating errors through the model.
Value Surfaces
Error Surfaces
Parameter 
Min
Max
Mean
SD
Min
Max
Mean
SD
Max urea required
0.00
493.3
224.8
86.30
29.19
455.8
82.35
44.167
Urea recommended
0.00
367.6
121.3
75.55
23.38
454.3
76.48
45.461
Predicted min yield
0.88
4.85
2.96
0.87
0.03
6.09
0.53
0.512
Predicted yield
2.23
5.51
3.64
0.69
0.00
0.03
0.004
0.002
Maximum profit
333.5
894.9
593.5
120.2
0.01
0.53
0.03
0.039


---

Corner, R. J. and Adams, M. L. 2000. Achiever: A GIS based achievable yield and fertiliser recommendation
system for precision agriculture. Crop Updates, WA Department of Agriculture. Perth. Western Australia.
http://www.agric.wa.gov.au/cropupdates/2000/cereals/Corner.htm
Heuvelink, G. B. M. 1998. Error Propagation in Environmental Modelling with GIS, Taylor & Francis,
London, 144 pp.
McBratney, A. B., Whelan, B. M., Walvoort, D. J. J., and Minasny, B. A purposive sampling scheme for
precision agriculture. In Stafford, J. V. (Ed.) Precision Agriculture ‘99. Proceedings of the 2nd European
Conference of Precision Agriculture, Odense, Denmark, pp 101 - 110.
Purnomo, D. 2002. Error propagation in an Agricultural model. Unpublished MSc dissertation, Department
of Spatial Sciences, Curtin University. Perth. Western Australia.
Thompson, M. 2002. Northern Wheat Belt: Western Australia, http://geology.cr.usgs.gov/pub/open-file-
reports/ofr-99-0016/index.html
Wilford, J. R., Bierwirth, P. N., and Craig, M. A. 1996. Application of Airborne Gamma-Ray Spectrometry in
Soil/Regolith Mapping and Applied Geomorphology, Australian Geological Survey Organisation Journal,
17 201 - 216.
Precision Agriculture
565
