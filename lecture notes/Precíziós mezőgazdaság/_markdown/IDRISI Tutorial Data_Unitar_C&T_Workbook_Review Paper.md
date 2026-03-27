# Review Paper

> Source: `IDRISI Tutorial Data\Unitar\C&T\Workbook\Review Paper.pdf`

---

<!-- Page 1 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             1 
 
CHANGE AND TIME SERIES 
ANALYSIS TECHNIQUES: 
A REVIEW 
 
J. Ronald Eastman 
INTRODUCTION 
 
Change implies not only a difference in land surface characteristics between 
two dates, but also that the difference is uncharacteristic of the normal 
variation that might be found from one time period to the next. Indeed, the 
word typically implies some permanence in the changed characteristic. Time 
series analysis concerns the examination of change over a sequence of 
images (rather than just two). It is used here to refer not only to the 
perception of trends in change but also to the description of characteristic 
values and the abstraction of anomalies. For example, an examination of 
deforestation between two dates would constitute an analysis of change 
while the search for evidence of global warming over the past half century 
would constitute time series analysis. It might seem then that the difference 
between change and time series analysis rests with whether the analysis 
concerns pairwise comparisons between images or multiple comparisons. 
The analytical approaches between the two are, however, often remarkably 
different. 
With remotely sensed and GIS images our analysis of change can be 
concerned with two basic types of data -- qualitative and quantitative. 
Qualitative data represent differences in kind while quantitative data 
represent differences in degree. Thus, for example, a land use map contains 
qualitative data while a digital elevation model (a map of topographic relief) 


<!-- Page 2 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             2 
contains quantitative data. With change and time series analysis, techniques 
will tend to differ depending upon whether the data are qualitative or 
quantitative in nature. Additionally they will vary according to whether 
pairwise (simple change) or multiple (time series) comparisons are being 
made. Accordingly, the discussion that follows is organized on this basis. 
PAIRWISE COMPARISON TECHNIQUES:  
QUANTITATIVE DATA 
With pairwise comparisons we are concerned with evidence of change 
between two dates. In each case, two stages are involved -- first, the 
expression of differences between the two dates and then a reclassification of 
those differences into two groups -- significant differences suggesting true 
change and insignificant differences that fall within an expected range of 
variability. This latter step is called "thresholding" (Singh, 1989, 990). 
IMAGE DIFFERENCING 
The simplest means of expressing the difference between two dates is to use 
a technique known as image differencing. With this, each cell in the output 
image is computed as the subtraction of the corresponding cell for one of the 
input images from the other (Figure 1). 
 
Image 1 
 
Image 2 
 
Difference 
 
97
89
84
92
88
86
5 
1 
-2 
93
82
79
- 
91
84
80
= 
2 
-2 
-1 
85
78
76
85
79
78
0 
-1 
-2 
Figure 1 
 
All raster systems provide some form of image subtraction, usually as part of 
a set of arithmetic operators. In IDRISI these operations are found within the 
OVERLAY module. 


<!-- Page 3 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             3 
The result from a differencing operation will be a continuum of difference 
values that may be either negative or positive in form with an expected value 
of 0 for cases of no change. But how much of a difference actually 
constitutes change? A histogram of difference values (using HISTO in 
IDRISI) typically produces a fairly symmetrical distribution with no obvious 
breaks to indicate a threshold of change. As a result, the usual approach is to 
assume that the distribution follows a normal distribution thus allowing a 
statistical definition for the threshold chosen. For example, the normal model 
indicates that 95% of all differences will fall within 1.96 standard deviations 
on either side of the mean (expected to be 0.0). Accordingly we might decide 
to use this value as a threshold to segregate the 2.5% of cases on each 
extreme of the distribution as those cases that represent true change (Figure 
2). 
 
 
There are no clear guidelines, however, on how to set thresholds. As little as 
a single standard deviation has been used in some studies (e.g., Quarmby, 
Townshend and Millington, 1987; Fung and LeDrew, 1988). Fung and 
LeDrew (1988) suggest the use of ground truth data as a means of assessing 
various thresholds. Using sites of known change and stability, various 
thresholds are tried to see how successfully they can distinguish between 
these change and no change areas. The threshold that best differentiates these 
areas is then used to classify the whole region.  
In their study, Fung and LeDrew (1988) found that the Kappa index of 
agreement produced the best means of assessing the accuracy with which a 
given threshold could distinguish between change and no change areas in 
their ground truth test. Kappa (Rosenfield and Fitzpatrick-Lins, 1986) is 
simply a measure of the proportion of test sites that are correctly classified 
(as change or no-change areas), corrected for chance agreement. To assess 
this, one initially sets up an error matrix in which the differenced-and-
Change
Change
Mean
Normal
Variation
Figure 2


<!-- Page 4 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             4 
thresholded classifications of change and no-change are tabulated against 
ground truth (Figure 3). The total number along the diagonal (combinations 
in which the classified value agrees with ground truth) are then compared to 
the total number of ground truth sites visited to get the basic accuracy figure. 
Kappa (κ) is then derived (see formula in Figure 3) by taking the proportion 
observed along the diagonal (po) minus the proportion expected to have 
arisen by chance (pe), divided by the largest possible agreement for the given 
marginal totals (1 - pe). The proportion expected to have arisen by chance is 
estimated by summing the product of the column and row marginal 
proportions for each category. Thus, for example, using the data in Figure 3, 
po = 0.89, pe = 0.61 and thus κ = 0.72.1 
 
 
 
 
Computed  
by 
Thresholding 
 
 
Change 
No-Change 
Total 
Actual 
Change 
12
4
16
on 
No-Change 
2
39
41
Ground 
Total 
14
43
57
 
 
 
 
 
Figure 3 
 
 
 
 
 
(
)
e
e
p
p
p
−
−
1
0
 
where: 
∑
=
=
c
i
ii
p
p
1
0
 and 
∑
=
=
c
i
e
p
pi
p
1
.
.
 
 
Separate error matrices and Kappa coefficients are derived for each of 
several threshold levels (for example, 1, 1.5, 2, 2.5 and 3 standard deviations 
on either side of the mean). The threshold level with the highest Kappa is 
                                                           
1Po= (12+39)/57 = 0.89 
  Pe=((14/57)∗(16/57))+((43/57)∗(41/57)) = 0.61 
  κ=(0.89-0.61)/(1.0-0.61) = 0.72 


<!-- Page 5 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             5 
then judged to be the most effective in delineating areas of true change, and 
is thus used to create the final map. 
 
IMAGE RATIOING 
There are two methods that may be termed image ratioing, each with a 
specific purpose. The first method addresses the problem of scale in change 
analysis, i.e., does a certain magnitude of change always mean the same 
thing? The second method provides a way to mitigate the effects of 
topography when comparing satellite imagery from two different dates. 
THE SCALE OF CHANGE 
Simple image differencing treats all instances of a given quantity of change 
as equivalent. In some instances, differences need to be examined in a 
relative sense. For example, a difference of 5 units arising from pixels with 
values of 5 and 10 at times one and two, may not be equivalent to a 
difference of 5 between pixels with values of 95 and 100. For example, if the 
values represented vegetation biomass levels, the first case would represent a 
doubling of existing biomass while the second would be a fairly minor 
change in what was already a substantial level of vegetative cover. In these 
instances, a ratio can be undertaken between the two images (Figure 4). This 
is followed by the same thresholding process used with differencing. 
 
Image 1 
Image 2 
Ratio 
5 
9 
95
10
12
100
0.5 0.75 0.95
10
82
100
/ 
5 
87
95
= 
2 
0.94 1.05
12
95
108
14
98
106
0.86 0.97 1.02
Figure 4 
 
With a ratio operation, progressively more weight is given to differences the 
closer they are to zero. Thus in the example above, the ratio of 10 to 5 is 2.0 
while that of 100 to 95 is only 1.05. Again, the OVERLAY module in 
IDRISI provides this simple arithmetic operation. 


<!-- Page 6 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             6 
There are, however, three important considerations that must be examined in 
the use of this technique: 
1. 
The first concerns the value of zero. For the technique to be valid, the 
zero point must be a true zero and the measurement scale must be a 
ratio scale rather than an interval scale. A good example of this is 
temperature. Neither the Fahrenheit nor Celsius scales contain a true 
zero. For example a change from 10 to 20 degrees in either scale does 
not represent a doubling of temperature. Only the Kelvin temperature 
scale has a true zero. With the use of the ratio scale, the zero truly must 
be meaningful. 
2. 
The second concerns how to treat zeros numerically. Division by zero 
would normally result in an error condition. A common solution to this 
is to add some small amount to every value so that zeros can't occur. 
The important consideration is that adding a small increment (such as, 
for example, 0.01) will affect the ratios. A good procedure is to test the 
effects of this increment by evaluating its effects for the most extreme 
ratios that are expected. In IDRISI a second alternative is offered. 
Rather than having the program terminate in an error condition, the 
OVERLAY module in IDRISI solves the division by zero problem by 
having it yield one of three results. Dividing zero by zero yields a 1.0 
(i.e., no change), a positive number divided by zero yields positive 
infinity (represented by a very large real number as a best 
approximation) and a negative number divided by zero yields negative 
infinity. 
3. 
The third consideration with the ratio operation is that the numeric 
scale that results is neither symmetric nor linear. As a result, the 
thresholding process becomes difficult. For example, with ratios, the 
values 0.5 and 2.0 can be considered to mean the same thing. The 
former indicates that the value at time two is half that at time one while 
the latter indicates that the value at time two is twice that at time one. 
Clearly a value of 1.0 indicates no change. However, the distance from 
1 to 0.5 is not at all similar to that from 1 to 2. To alleviate this 
problem, a log transformation can be used. By taking the logarithms of 
ratios, the scale can be converted to one that is both symmetric and 
linear. In this example, the natural logs of 0.5, 1.0 and 2.0 are -0.693, 
0.0 and +0.693. The scale is now symmetric about 0. In addition, the 
scale is truly linear [since log(1/x) = -log(x)]. Therefore, a log ratio 
image can be thresholded using a normal distribution, and reclassified 
or stretched for display in a meaningful way. In IDRISI the log 
transformation is provided as part of the TRANSFORM module. 


<!-- Page 7 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             7 
 
MITIGATING TOPOGRAPHIC EFFECTS 
Another reason to use image ratioing is to mitigate the effects of topography 
when using satellite imagery. It is often difficult to compare imagery from 
two different dates because of changes in shadowing and illumination 
effects. This is particularly a problem in mountainous environments. If the 
time of year and/or time of day is different between the two satellite images, 
the sun angle will also be different, resulting in different patterns of 
illumination and shadow on the landscape. Using single-band change 
detection techniques may identify these ephemeral changes due to sun angle 
as true change areas, when in fact the land cover may not have changed at 
all. 
In this case, we take a different approach with ratioing. In the case of 
mitigating topographic effects, two bands for each date are ratioed, and the 
resulting two ratio images are compared. (For example, the green and red 
bands for time 1 are ratioed, and the green and red bands for time 2 are 
ratioed, then those results are compared.) Any of the pairwise comparison 
techniques might then be applied to these ratio images. The choice of which 
bands to ratio depends upon the characteristics of the land cover and the type 
of change you are most interested in identifying (Lillesand and Keifer, 1987, 
650-655). 
 
IMAGE REGRESSION 
In both the simple difference and the log-transformed ratio it has been 
assumed that a value of zero represents no change. It can happen, however, 
that it does not. With remotely sensed imagery, in addition to changes in sun 
angle, there may also be changes in atmospheric conditions between the two 
dates, and this will affect change analyses. For example, haze will have the 
effect of increasing reflectance fairly uniformly across spectral bands. If the 
two images being compared differ in their haze characteristics, data values 
that would otherwise have been identical will no longer be the same. 
A uniform difference between two images as a result of the data gathering 
process is known as an "offset". Generally, offset effects are not severe and 
can be corrected quite simply by computing the means of the two images and 
then subtracting the difference (offset) in order to equalize them before 
further analysis. However, a more severe problem occurs when atmospheric 
conditions or variations in the calibration of measuring instruments causes a 


<!-- Page 8 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             8 
change in the scaling of the measurement scale. For example, if a remote 
sensing detector goes out of calibration such that the range of values 
expressed for a given scene are compressed, the measurements will no 
longer be comparable to any previous set. A non-uniform difference of this 
type is known as a "gain" and can be observed as a difference in the variance 
of data values for a given scene from one date to the next. 
Differences in gain from one image to the next can cause serious problems 
for change detection analysis. In essence, data values that are subject to gain 
are no longer measured on the same scale as those without gain. As a result, 
comparisons using techniques such as differencing or ratioing may not be 
valid -- the data values on the two dates simply aren't being measured with 
the same instrument. 
A technique for the correction of both offset and gain is image regression. 
Image regression uses standard linear regression techniques to relate the 
values of pixels at corresponding locations between the two dates. In effect, 
with image regression the image at time two is considered to be a linear 
function of that at time one. If there were no offset and gain, the intercept 
would equal zero and the slope would equal 1 (Figure 5A). With offset, 
however, an intercept other than 0 will be found and with gain the slope will 
be different from 1 (Figure 5B). 
 
 
In IDRISI a regression module called REGRESS is provided so that one 
image can be expressed as the independent variable and the second as the 
dependent variable. The resulting coefficients of the regression equation are 
then used with the SCALAR module to produce a predicted image for time 
2. The actual and predicted images are then either differenced or ratioed to 
examine change, again with thresholding being used to separate true change 
Angle = 45
Y
offset
gain = difference
in slope from 1.0
Y
X
X
Angle <> 45
A
B
Slope = 1.0
Figure 5


<!-- Page 9 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             9 
from local variability. The logic used here is that the predicted image is what 
the time 1 image would have been like if the difference between time one 
and time two were simply a matter of offset and gain. Thus, it might be 
better to think about the predicted image for time two as really being an 
adjusted image for time one. 
Image regression is particularly effective as a preprocessing technique in 
change analysis. However, like most analytical techniques, it should not be 
used without question. The key issue is whether it is reasonable to expect 
that the two images should really have the same mean and variance. If the 
answer is yes, then the correction can be undertaken without concern. 
However, if it is not, then it should be avoided. For example, if two 
vegetation index images of a large region for the same season in different 
years were being compared, then image regression would provide a useful 
calibration. However, if two images only a month apart in the same year 
were being compared, it might not. The images might legitimately 
experience a shift in the overall level of vegetation and the variation in 
vegetation index values might differ significantly. To accommodate this, 
IDRISI also includes the ability to run the regression only for specifically 
designated areas (by defining a mask image indicating areas that should be 
evaluated). This allows one to evaluate the regression only for those areas 
where one can assume that little natural change would have occurred. If 
these areas do exhibit a significant offset and gain, then it is reasonable to 
expect that the effects are due to atmospheric or instrument errors, and 
should be corrected by this technique. 
The use of regression with spatial data is also subject to methodological 
errors. Geographic data tend to be highly autocorrelated (i.e., values close to 
one another in space tend to be very much like one another). This leads to 
two problems (see Johnston, 1980, 253-260; Wonnacott and Wonnacott, 
1970, 138; Yeates, 1974, 47-48). First, it may be difficult to achieve a 
representative sample of independent measurements. Second, the residuals 
from the regression may themselves be autocorrelated -- a clear violation of 
the assumptions of the regression model.  
In the former case we are particularly concerned with the apparent degrees of 
freedom from which a test of significance can be drawn. It is assumed that 
each of the measurements is independent of one another. However, the scale 
of the underlying process might be such that we have many related 
measurements in close proximity to one another. Consider a raster grid of 
data where each cell typically corresponds with the average field size of a 
given region. Doubling the resolution of this grid will quadruple the sample 
size. However, it is very likely that each of the four cells we would now 


<!-- Page 10 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             10 
expect in each field will be very much like one another. We have thus not 
added new information, but simply reused the same information. While our 
regression coefficients will be unbiased, our apparent degrees of freedom 
clearly overstate the actual case and the standard errors associated with 
regression coefficients will be artificially reduced. We thus run the risk of 
too readily reporting that a regression coefficient is significantly different 
from that expected (a Type I error). In the context of the use of regression for 
the analysis of systematic components in change, a solution to this problem 
might be as follows: 
a) 
test the amount of spatial autocorrelation in the independent variable at 
the most basic resolution available (in IDRISI this is provided by the 
AUTOCORR module). 
b) 
sample the data at a coarser resolution (using CONTRACT in IDRISI 
with the thinning option). 
c) 
repeat steps a) and b) for progressively coarser resolutions and graph 
the results by plotting the autocorrelation coefficient (Y) against the 
sampling scale (X). 
d) 
from an examination of the graph, choose a sampling scale at which it 
would appear that the sample cells are reasonably independent of one 
another. 
e) 
run the regression at this coarser scale and use the expressed degrees of 
freedom. 
With respect to the second problem, autocorrelation of the residuals, one 
does run the risk of bias in the regression coefficients if the area analyzed is 
too small. In the case illustrated here, the difference image after regression 
adjustment represents the residuals. If the pattern of residuals is quite varied, 
it is not likely that the coefficients will have been substantially affected. 
However, if only a very simple trend is evident (as might be found in the 
analysis of only a small region), significant bias may be present. 
From these two considerations of spatial autocorrelation, it would seem that 
in the case of the use of linear regression to assess and remove systematic 
atmospheric and instrument effects some broad generalizations could be 
made. First, the technique should probably only be applied to fairly broad 
geographic regions to reduce the likelihood of biased coefficients due to 
autocorrelated error terms. Second, it is probably wise to use only a 
subsample of the image for analysis -- either using areas where it is known 
that little change has occurred, or by sampling the image at a coarser 
resolution to ensure independence of the sample cells. 


<!-- Page 11 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             11 
  
CHANGE VECTOR ANALYSIS 
With all of the above techniques, we have been working with single images 
for each of the two dates. However, there are times when we have more than 
one data set for each date. In cases where all data sets are quantitative in 
character, an extension of simple differencing can be used called change 
vector analysis (Malila, 1980). With change vector analysis, the remotely 
sensed image bands for each date comprise a multidimensional space. Since 
each pixel has a location in this multi-band space, the difference between 
pixels on two dates can be expressed by their Euclidean distance (Figure 6). 
Additionally, the direction of this vector, typically expressed as an angle or 
azimuth, describes the type of change that has occurred. This is equivalent to 
what the positive or negative sign indicates in simple differencing. In fact, 
simple differencing is a special case of change vector analysis. 
In IDRISI the module DECOMP may be used to produce a force vector 
image pair of change magnitude and change direction when comparing two 
bands for each of two dates. The required input is difference images for each 
of the two bands. These may be created with OVERLAY and the subtraction 
option. The DECOMP output change difference image has the same unit of 
measurement as the input images (e.g., dn) and the direction image is govem 
as azimuths in degrees, clockwise from the positive Y axis. 
Commands similar to DECOMP are currently rare in commercially-available 
GIS. Without using DECOMP, and with many more steps, the calculation of 
change vector distance and direction images is possible with the use of 
commands common to most raster GIS.  
The distance or magnitude image is calculated using the Euclidean distance 
formula: 
 
Band 2
Band 1
Time 1
Time 2
Figure 6


<!-- Page 12 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             12 
(
)
(
)
2
1
2
2
1
2
Y
Y
X
X
D
−
+
−
=
 
  
If there are more than two bands, the equation is simply extended as 
necessary.  
Creating a change direction image without using DECOMP is more complex 
and will depend on the commands available. Before beginning this step, it is 
important to decide where the zero point for measuring the change angles 
will be, and how angles will be measured. This is somewhat arbitrary, but 
the tools being used will normally suggest a scheme. Again, the difference 
images are used as input.  
In this case, the formula is: 
(
)
(
)





−
−
=
1
2
1
2
arctan
X
X
Y
Y
Angle
 
Note that if the arctangent is calculated on a single image, it will be 
necessary to adjust the direction values to differentiate between angles 
representing two positive change differences and those representing two 
negative change differences because both yield a positive result. Similarly, 
the angles in the remaining two quadrants must be differentiated. 
(DECOMP, which requires separate images for the X and Y components, 
avoids this problem.) 
The direction of change image can be used to examine different types of 
change. For example, if the red and near-infrared bands are examined, 
vegetation growth areas will exhibit a different direction of change than 
areas undergoing harvest. In the former case, infrared reflectance will likely 
increase (because of an increase in the canopy effect and a decreased 
presence of soil background) with a corresponding decrease in red 
reflectance (because of an increase in chlorophyll). The latter case will vary 
depending upon whether the harvest is replaced with coverage of chaff (dead 
vegetation) or bare soil. In the case where dead vegetation results, the 
infrared reflectance will increase somewhat (due to collapse of the mesophyll 
layer) while the red reflectance will increase dramatically (because of a loss 
of active chlorophyll). Figure 7 illustrates this difference in change angle. 


<!-- Page 13 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             13 
An image of the angular direction of change may only be produced when 
working with two bands of data for two dates. When working with more than 
two bands, information about the direction of change may be found by 
producing a change direction category image, showing the combination of 
positive or negative change in each band. This, combined with a change 
magnitude image and good knowledge of the process being studied may 
allow for the identification of areas that have undergone key change events. 
Stoffle and Halmo, eds. (1991) provides a good example of this approach. In 
this study change vector analysis was used with the three visible bands of 
TM satellite imagery for two dates in order to identify areas where specific 
change events occurred in a coastal area of The Dominican Republic.  
As with other change analysis techniques, thresholding may be used in 
Change Vector Analysis to separate significant change from normal 
variation. In this case thresholding must be approached differently than 
described earlier, however, since the lower portion of the distribution 
represents small changes (which may not be of interest) and the upper 
portion represents larger changes. (Contrast this with the two-tailed 
distributions discussed earlier.)  
Thresholding based on the change direction image depends upon they types 
of change that are of interest. If the analyst is interested only in changes of 
certain types, represented by a certain range of angles, these angles could be 
isolated in the image using a simple reclassification operation. This image, 
combined with the thresholded distance image in an OVERLAY multiply 
operation would yield an image of significant change areas. Again, ground 
truthing may be used to identify distance thresholds and change angles of 
interest. 
Harvest
Growth
Red Reflectance
Infrared Reflectance
Figure 7


<!-- Page 14 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             14 
PAIRWISE COMPARISON TECHNIQUES: 
QUALITATIVE DATA 
CROSSCLASSIFICATION 
For qualitative data, the fundamental procedure used to compare two images 
is crossclassification. Crossclassification calculates the logical AND of all 
possible combinations of categories on two maps. In the case where the two 
maps represent the same information categories on two dates, interest 
focuses on whether areas fall into the same class on the two dates or whether 
a change to a new class has occurred. This can be summarized with a 
crosstabulation matrix -- a table that records the number of raster cells that 
fall within each possible combination of classes on the two dates (Figure 8). 
 
 
Date 1 
 
 
Wetland 
Cropland Rangeland
Forest 
Total 
 
Wetland
2842 
3 
4 
0 
2849 
 
Cropland
1 
31874 
596 
0 
32471 
Date 2 
Rangeland
2 
1063 
72487 
23 
73575 
 
Forest
0 
8742 
328 
53221 
62291 
 
Total
2845 
41682 
73415 
53244 171186
 
 
 
Figure 8 
 
Analysis of a crosstabulation table (also known as an error matrix in another 
context) focuses on the elements along the diagonal as compared with the 
off-diagonal elements. Diagonal entries tabulate all cells that did not change 
their class from the first date to the second. Off-diagonal elements then 
represent change. 


<!-- Page 15 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             15 
In IDRISI, the CROSSTAB module produces a crosstabulation table as well 
as a crosscorrelation image that maps these various combinations. Since the 
no-change elements fall along the diagonal of the matrix, it is a fairly simple 
matter to reclassify (using RECLASS or ASSIGN) the crosscorrelation 
image to produce a Boolean image (one containing only zeros and ones) in 
which the change elements are assigned a value of one and the non-change 
elements are assigned a zero. Additionally, the CROSSTAB routine outputs 
several measures of association between the images -- a Chi Square statistic, 
Cramer's V correlation coefficient (Ott, Larson and Mendenhall, 1983) and 
the Kappa Index of Agreement (Rosenfield and Fitzpatrick-Lins, 1986; 
Carstensen, 1987).  
This latter index is particularly important, and has been described in some 
detail earlier in the paper in reference to its use in determining optimal 
change thresholds. Kappa ranges in value from -1 to 1 indicating the degree 
of agreement between the images, having adjusted for chance agreement. If 
the two images are in perfect agreement (no change occurred) then the value 
of Kappa is 1 (Figure 9a). If one image is completely different from the other 
(no pixel has the same value from time 1 to time 2), then Kappa is -1 (figure 
9b). If all the change that occurred could be accounted for by chance, then 
Kappa is 0 (Figure 9c).  
 
Time 1 (referent)
Time 2
a
b
c
 K = 1.0
 K = -1.0
 K = 0.0
Figure 9 (after Carstensen, 1987)


<!-- Page 16 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             16 
Because of the adjustment for chance agreement, Kappa yields a different 
value from the overall proportional agreement calculated by dividing the 
diagonal total by the overall total. For example, in Figure 9c, the proportion 
agreement would be .50, since half the values did not change, while Kappa 
in that case is 0. In a more realistic example, Kappa for the crosstabulation 
matrix in Figure 8 is 0.904, while the overall proportion agreement is 0.937.  
Typically Kappa is evaluated as an index for the agreement between the 
images as a whole. However, it can also be evaluated on a per-category basis 
(see Monserud, 1990; Rosenfield and Fitzpatrick-Lins, 1986). In this case it 
expresses the degree to which a particular category agrees between two 
dates. Per-category Kappa may be determined using the following equation: 
i
i
i
i
i
ii
i
p
p
p
p
p
p
.
.
.
.
.
−
−
=
κ
 
  where: 
Pii = Proportion of entire image in which category i agrees for both dates 
Pi. = Proportion of entire image in class i in reference image 
P.i = Proportion of entire image in class i in non-reference image 
 
In IDRISI this per-category Kappa tabulation can be used to quickly gain an 
appreciation of which categories are the major ones affected by a change in 
land cover, and the nature of that change. Two per-category listings are 
provided by using each of the images as the standard reference image to 
which the other is compared. The results are not identical.  
An example will help illustrate the use of Kappa. Using the crosstabulation 
matrix of Figure 8, the per-category Kappa can be calculated for each 
category using the above formula, once using Date 1 as the referent and 
again using Date 2 as the referent. The results are given in Figure 10.2
                                                           
2For example, K for the wetland category, using Date 1 as the referent, may be calculated as follows: 
((2842/171186)-(2845/171186)*(2849/171186))/((2845/171186)-(2845/171186)*(2849/171186))= 0.9989 


<!-- Page 17 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             17 
 
               
          Per-Category Kappa 
 
Date 1 Referent
Date 2 Referent
Wetland
0.9989 
0.9975 
Cropland
0.7096 
0.9757 
Rangeland
0.9778 
0.9741 
Forest
0.9993 
0.7887 
 
 
 
         Figure 10 
 
 
 
Examining the wetland category in Figure 10, we see that the per-category 
Kappa is very high (nearly 1.0) and quite similar using either referent. This 
indicates that this category has changed very little between Date 1 and Date 
2. Referring back to Figure 8, this interpretation is verified by examining the 
actual cell counts. Of the 2845 cells identified as wetland on Date 1, only 3 
changed to a different category on Date 2. Similarly, of the 2849 cells 
identified as wetland on Date 2, only 7 had not originally been identified as 
wetland on Date 1. 
The cropland category provides quite a different example. The per-category 
Kappa for this landcover type is quite dissimilar, depending upon which date 
is used as the referent. Using Date 1 as the referent, Kappa is 0.7096, 
indicating that there is considerable disagreement between the two images. 
Of the cells that were identified as cropland on Date 1, a significant number 
have changed to a different category on Date 2. Looking at Figure 8, we see 
that many cells originally mapped as cropland were later mapped as forest 
and rangeland, with a few also changing to wetland. Using Date 2 as the 
referent, Kappa for cropland is 0.9757, indicating good agreement between 
the two dates. This means that most of the cells mapped as cropland on Date 
2 were also cropland on Date 1. 
In a similar manner, the forest category Kappa figures may be interpreted. 
The Kappa values indicate that little deforestation (change from forest to 
another category) took place between Date 1 and Date 2 (nearly perfect 
agreement, K=0.9993), but that a significant amount of afforestation (change 
from another category to forest) occurred (K=0.7887). Examining Figure 8, 
we see that of 53,244 forest cells on Date 1, only 23 have a different 


<!-- Page 18 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             18 
classification on Date 2, but 8742 cropland cells and 328 rangeland cells 
have changed to forest on Date 2. 
The Kappa statistics show that while this area maintained a fairly stable 
overall landcover pattern between the two dates (overall K=0.904), the major 
change that did occur was the conversion of cropland (and, secondarily, 
rangeland) to forest.  
In summary, Kappa may be used whenever the categories on two maps have 
the same meaning. It is a measure of agreement that corrects for chance 
agreement. The overall Kappa statistic provides an index of agreement 
between the two images as a whole, thus giving an indication of the overall 
amount of change that has taken place, while the per-category Kappa values 
may be used to analyze the amount and type of change each specific category 
has undergone.  
 
MULTIPLE IMAGE COMPARISONS 
 
While techniques appear to be quite rich for the pairwise comparison of 
images, far fewer methods exist for cases where much larger time series data 
are being examined. Here we are concerned with a whole sequence of 
images and the ability to examine trends in environmental change or the 
abstraction of significant anomalies from the general trend. 
 
IMAGE DEVIATION 
The first technique we will discuss is image deviation. With image deviation, 
it is assumed that change areas are identified by contrast to a long-term 
average or characteristic condition. Given such a characteristic image, the 
deviation of any particular time from this long-term average can then be 
assessed by simple differencing. One possibility would be to produce a mean 
image (i.e., a simple average) over the whole series (using the OVERLAY 
and SCALAR operations in IDRISI in a macro file). This would then allow 
change for any specific image to be evaluated by subtracting it from the 
mean. 


<!-- Page 19 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             19 
As an alternative to the mean image, the first component from Principal 
Components Analysis3 (using the module named PCA in IDRISI) could be 
used. When a series of single band images that differ only in time are 
supplied to Principal Components Analysis, the first component represents a 
weighted sum of these images. Several studies have indicated that this first 
component appears to provide an integrated or "characteristic" or "typical" 
image over the series (Townshend, Goff and Tucker, 1985; Lodwick, 1979). 
For use as a characteristic image, however, it is necessary to convert the 
units back to their original range. For unstandardized components (where the 
transformation is based on the variance/covariance matrix) this can be 
achieved by dividing each pixel by the sum of the eigenvector elements in 
the transformation matrix. The result is thus a weighted average of the 
original bands that can be used, like the simple mean image, as a 
characteristic image from which any individual image can be subtracted to 
examine how it departs from the norm. 
 
CHANGE VECTOR ANALYSIS 
The second multiple-image comparison technique is a variant of Change 
Vector Analysis. As noted above, Change Vector Analysis is used to 
compare multi-band data. In the context of multiple image sets, the 
technique can also be used to express the difference between two time series 
of single band data. For example, in an attempt to characterize the change in 
vegetation biomass levels between two years, Kajiwara and Tateishi (1990) 
used the 12 monthly NDVI (normalized difference vegetation index) images 
for each year as 12 bands describing temporal response patterns. The 
distance component of the change vector was then evaluated by taking the 
square root of the sum of the squared differences between each pair of 
monthly images for the two years. Tateishi (1990, personal communication) 
has indicated, however, that there would appear to be a strong correlation 
between the variability in the phenomenon measured and the distance 
component of the change vector. For example, with NDVI (normalized 
difference vegetation index) data, the tropics tend to show more change 
purely because they are more variable. 
This relationship between variability and the distance component of the 
change vector is related to the problem of temporal registration. It is easily 
recognized that very strong spatial registration is needed between images in 
order for corresponding pixels to match up in the change analysis procedure. 
                                                           
3For a general treatment of Principal Components Analysis, see Johnston, 1980. 


<!-- Page 20 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             20 
However, many of these techniques are also sensitive to how well pixels 
correspond in time. The problem here is that chronological time does not 
necessarily match developmental time for the phenomenon being measured. 
If, for example, the rainy season comes a month late one year a whole 
sequence of months will then be out of synchronization with respect to the 
growing cycle compared to a more normal year. This will then show up in 
the distance component as a substantial change. However, it is not a change 
per se, but rather a mismatch in the growth cycle between the two years. 
The problem of temporal registration is a significant one that has not 
received much attention. As noted in Beller et al (1991), the ability to 
interpolate between existing images in order to produce new images in 
temporal register with a second series may be an important step. With most 
systems, the math operators such as OVERLAY and SCALAR in IDRISI can 
undertake this operation. However, the issue of registration is far more 
complex and requires the use of control data from a variety of images to 
rubber sheet one time series to another -- in a manner directly analogous to 
rubber sheet transformation in spatial registration. In this manner two series 
could be registered on the basis, for example, of seasonal growth stages 
rather than calendar months. At present, no such capabilities exist in a GIS. 
One possibility (albeit a poor substitute) in the above example would be to 
produce the standardized first principal component for each of the years 
(using the 12 monthly images as the raw data in each case). The first 
component shows the "typical" response regardless of when it happened 
within the year (the chronological ordering is thus irrelevant). The two first 
component images can then be differenced and thresholded to examine 
change. In some initial tests by this author, the procedure showed 
considerable promise with a dramatic reduction in the incidence of change 
elements in highly variable areas. However, the complete scrambling of 
temporal sequence within each series may not be desirable in other instances 
and does not adequately substitute for a true temporal registration process. 
 
TIME SEQUENCING AND PROFILES 
Multi-Temporal Change Vector Analysis points to the need to be able to 
examine how features change continuously over time. Two visual 
approaches to this problem are time sequencing and time profiling.  
Time sequencing allows multiple images in a time series to be displayed one 
after the other by successive overlays, like a movie loop. The display system 
is supplied a time series file which simply lists a sequence of images and the 
amount of time to pause between the successive display of each.  


<!-- Page 21 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             21 
For an examination of trends over time, an extension of the PROFILE 
routine provides a graph of changes over time as well as space. An image is 
created of up to 15 sites that should be monitored. It then takes a time series 
file listing a sequence of images to be analyzed and graphs out the changes in 
the variable being measured for all sites over that period. After viewing, the 
profile data can then be saved for further analysis. For example, the profiles 
from several yearly time sequences (by month) might need to be compared. 
The profile data for each year could then be loaded into a spreadsheet 
program to produce a comparative graph. Similarly, one might wish to 
examine profiles from several sites over a particular time series for evidence 
of systematic trends over time. This can be achieved by saving the profile 
data and subsequently moving them to a statistical analysis program for 
further examination. 
The issue of identifying trends highlights the fact that Geographic 
Information Systems are not well developed for the analysis of change. One 
might complain that it is a nuisance to have to move data to a statistical 
analysis package for investigations of this nature. However, the issue is more 
profound than that. Our concern is with the ability to analyze trends over 
time in spatial data. The trend is more likely to be considered of significance 
only if it shows spatial coherence in addition to temporal coherence. 
Traditional statistical packages, however, do not account for spatial pattern. 
It is in this context that Beller (1991) uses the notion of a temporal event. A 
spatial/temporal event is one that has both spatial and temporal extent. Its 
discovery is thus likely to take the form of a pattern recognition problem 
involving both spatial and temporal data (Beller, 1991, 770). The use of 
simple profiles, however, does not satisfy this need. 
 
PRINCIPAL COMPONENTS ANALYSIS 
None of the techniques discussed so far actually allows one to abstract 
change from a time series as a whole -- i.e., to take the series as a group and 
inquire about the major changes that occurred during that period. Principal 
Components Analysis, however, does suggest a method. 
In a series of studies conducted in Australia (e.g., Lodwick, 1979; Byrne and 
Crapper, 1980; Richardson and Milne, 1983), change in multi-temporal 
imagery between two dates was examined using Principal Components. In 
these studies it was found that change elements tended to appear in the minor 
components. In these cases, however, the Principal Components are working 
with variation from two sources -- spectral variance and temporal variance. 
What happens when only temporal variance is involved? Townshend, Goff 


<!-- Page 22 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             22 
and Tucker (1985) used such a procedure with multi-temporal NDVI 
vegetation index images of Africa but used it to explore the underlying 
dimensionality (i.e., the major factors in NDVI) of the imagery rather than 
change. 
In a series of experiments conducted by this author, Principal Components 
Analysis was used to examine change in both real and simulated data sets 
(Eastman, 1992). In the first case, a year of monthly NDVI images for Africa 
(1988) was analyzed using the standardized Principal Components option in 
IDRISI. Standardized Principal Components (Singh and Harrison, 1985) 
compute the eigenvalues and eigenvectors from the correlation matrix rather 
than variance-covariance matrix. The effect is to give each image equal 
weight regardless of inherent differences in variability (Lodwick, 1979, 
1130). In this case, the first component produced a characteristic vegetation 
index integrated over the entire year. The second component then produced 
the first change component. This is logical since the greatest variability is 
that which is geographically related. The second component has to be 
orthogonal to the typical vegetation index image. Thus, it logically displays 
that which is atypical -- i.e., change. In this case the second component was 
negatively correlated with December through May and positively correlated 
with June through November. Clearly it describes the winter-summer 
dichotomy. The third component was negatively correlated with the months 
of March through July and positively correlated with August through 
February. Therefore, the third component describes spring and fall.  
One of the key elements in the above analysis is that the loadings 
(correlations) of the components with the original images show strong 
temporal coherence. Indeed, as was raised in the discussion of trend analysis 
from profiles, it might be argued that any change needs to show both spatial 
and temporal coherence in order for it to be judged as change rather than 
inconsequential variation. Coherence refers to the tendency of a change to 
persist over time and space. In both the second and third components, strong 
coherence was noted since the negative and positive loadings were clustered 
into 6-month groups. Remaining components, as it turned out, did not show 
much coherence -- small negative and positive loadings followed one 
another in seemingly random order. As a result, it was interpreted that no 
further substantial changes were in evidence in the data. 
To understand better how to interpret these components, a series of 
experiments was then conducted using simulated data. A single image was 
duplicated six times. Then a different random variation was added to each 
with a mean of 0 and a standard deviation of 1. Then systematic change 
elements were added such that three dry areas were made wetter (thus adding 


<!-- Page 23 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             23 
to the NDVI values) and three wet areas were made drier (these areas were 
on-screen digitized to create polygons of data that were overlayed using the 
add option in OVERLAY). In the standardized Principal Components 
Analysis, the first component uncovered an excellent rendition of the 
original underlying image. The second component identified all systematic 
change areas while the third component provided additional information 
about the change in these regions. The remaining components only contained 
the random noise. Actually, all components contained some noise, but in the 
case of the minor components only noise was described -- the 
"characteristic" NDVI had been described by the first component while 
systematic change elements had been described by components 2 and 3. 
Two studies were subsequently conducted using longer time series. A new 
IDRISI module named TSA (for Time Series Analysis) was developed to 
allow an input time series of up to 84 images for Standardized Principal 
Components Analysis.4 In the first of these studies, a 36-month series (Jan. 
1986 - Dec. 1988) of generalized monthly NDVI data for Africa was 
analyzed using TSA (Eastman and Fulk, 1993a). It was found that, as in 
earlier studies, the first component image illustrated the characteristic NDVI 
over the 3-year period while later images illustrated change elements in the 
order of (area-weighted) importance. Components 2-4 illustrated seasonal 
change elements. Components 5 and 6 were very interesting and illustrated 
change elements originating from changes in the orbit of the satellite system 
itself. Components 7 and 8 clearly illustrated the rainfall anomalies 
associated with the El Niño/Southern Oscillation warm phase of 1987. (A 
similar study is presented as an exercise in the exercises section.) 
The second study used global data sets of 60- and 36-month sequences 
(Eastman and Fulk, 1993b). The results of this study were similar to those of 
earlier studies. Some important points drawn from the global study were: 
v The technique is useful not only in uncovering latent anomalies in the 
data, but also in screening for defects in the data. In this study, the PCA 
technique highlighted a registration problem that was not evident in the raw 
images. 
v The results are area-weighted. Hence small effects that cover large areas 
may come out in earlier components than very large effects that cover a 
small area. In addition, this observation points to the importance of using 
data that has been projected using an equal area projection. 
                                                           
4 The TSA module of Idrisi32 works with time series of up to 255 images. 


<!-- Page 24 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             24 
v The analysis of the results is facilitated if the input data are restricted to 
the area of interest. In other words, if one is looking for regional change 
events, it is better to use a regional dataset than a global dataset. 
 
The nice feature of Principal Components Analysis is that the series of 
images can be examined as a whole and change can be investigated in a 
progressive manner from most to least significant. Additionally, the 
correlations (loadings) of individual images with each component then can 
be used to help interpret when the change occurred. Further research 
continues, but the technique has been demonstrated to be very useful for the 
abstraction of change from time series. 
CONCLUSIONS 
 
Given that little research has been conducted so far on the use of GIS as a 
change analysis tool, these techniques represent only an initial inventory. A 
number of important problems remain.  
First, many of these techniques rely upon thresholding as a means of 
separating true change from minor variation. There are no clear guidelines, 
however, on how these thresholds should be set.  
Second, while it is clear that all of these techniques require highly accurate 
geometric registration, the issue of temporal registration remains to be 
adequately researched. Some variables, such as vegetation index (NDVI) 
data, are highly dependent on short-term climatic conditions. As a result, 
slight differences in the onset of rains, for example, can lead to a false 
detection of change. Multi-temporal Change Vector Analysis is particularly 
sensitive to this since it is based on a corresponding set of time slices over 
the two periods in question. If these time slices have no relation to 
seasonality it is highly likely that the areas identified as having significant 
change are simply those which experience the greatest variability in climatic 
regime.  
Third, there is a broad lack of techniques that can address the issue of 
spatial/temporal events and their coherence in both space and time. 
Temporal trend analysis, for example, relies heavily on standard statistical 
techniques that make no explicit recognition of spatial coherence. In many 


<!-- Page 25 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             25 
respects, the problem is more akin to pattern recognition and will require the 
development of specialized classification techniques.  
Finally, we can see from this review that while a variety of techniques exist 
for the analysis of pairwise comparisons, there are not as many procedures 
for abstraction from time series as a whole. Principal Components Analysis 
does provide some intriguing possibilities, but this is still a new avenue of 
inquiry. There are clearly, then, substantial areas for further research in 
change and time series analysis. 
 


<!-- Page 26 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             26 
REFERENCES 
 
Byrne, G.F., and Crapper, P.F., (1980) "Land Cover Change Detection by 
Principal Component Analysis of Multitemporal MSS Data: The 
Presence of Clouds", Proceedings, 14th International Symposium on 
Remote Sensing of the Environment, Vol. 3, 1375-1382. 
Beller, A., Giblin, T., Le, K.V., Litz, S., Kittel, T., and Schimel, D. (1991) 
"A Temporal GIS Prototype for Global Change Research", 
Proceedings, GIS/LIS '91, 752-765. 
Beller, A., (1991) "Spatial/Temporal Events in GIS", Proceedings, GIS/LIS 
'91, 752-765. 
Carstensen, L.W., (1987) "A Measure of Similarity for Cellular Maps", The 
American Cartographer, 14, 4, 345-358. 
Eastman, J.R., (1992) "Time Series Map Analysis Using Standardized 
Principal Components", ASPRS/ACSM/RT 92 Technical Papers, 
Volume 1: Global Change and Education, August 3-8, Washington, 
D.C., pp. 195-204. 
Eastman, J.R., and Fulk, M.A., (1993a) "Long Sequence Time Series 
Evaluation 
using 
Standardized 
Principal 
Components", 
Photogrammetric Engineering and Remote Sensing, 59, 8, 1307-
1312. 
Eastman, J.R., and Fulk, M.A., (1993b) "Time Series Analysis of Remotely 
Sensed 
Data 
Using 
Standardized 
Principal 
Components", 
Proceedings, 25th International Symposium on Remote Sensing and 
Global Environmental Change, April 4-8, Graz, Austria. 
Fung, T., and LeDrew, E., (1988) "The Determination of Optimal Threshold 
Levels for Change Detection Using Various Accuracy Indices", 
Photogrammetric Engineering and Remote Sensing, 54, 10, 1449-
1454. 
Jensen, S.K., and Waltz, F.A., (1979) "Principal Components Analysis and 
Canonical Analysis in Remote Sensing", Proceedings of the 
American Society of Photogrammetry, 45, 337-348. 
Johnston, R.J., (1980) Multivariate Statistical Analysis in Geography, (New 
York: Longman). 


<!-- Page 27 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             27 
Justice, C.O., (1986) ed. Monitoring the Grasslands of Semi-Arid Africa 
using NOAA-AVHRR Data, special issue of the International Journal 
of Remote Sensing, 7,11,1383-1622. 
Kajiwara, K., and Tateishi, R., (1990) "Integration of Satellite Data and 
Geographic Data for Global Land Cover Analysis", Proceedings, 
ISPRS Commission IV, Tsukuba Japan, 221-229. 
Kineman, J.J., Clark, D.M., and Croze, H., (1990) "Data Integration and 
modelling for global change: An international experiment", 
Proceedings of the International Conference and Workshop on 
Global Natural Resource Monitoring and Assessments: Preparing 
for the 21st Century, Venice, Italy Sept. 24-30, 1989, (Bethesda, 
Maryland, Am. Soc. Photogrammetry and Remote Sensing), 2, 660-
669. 
Langran, G., (1989) "A review of temporal database research and its use in 
GIS applications", Int. J. Geographical Information Systems, 3, 3, 
215- 232. 
Lillesand, T., and Keifer, R., (1987) Remote Sensing and Image 
Interpretation, (New York: John Wiley & Sons). 
Lodwick, G.D., (1979) "Measuring Ecological Changes in Multitemporal 
Landsat Data Using Principal Components", Proceedings, 13th 
International Symposium on Remote Sensing of the Environment, 
Vol. 2, 1131-1141. 
Malila, W.A., (1980) "Change Vector Analysis: An Approach for Detecting 
Forest Changes with Landsat", Proceedings, 6th Annual Symposium 
on Machine Processing of Remotely Sensed Data, Purdue University, 
326-335. 
Monserud, R.A., (1990) "Methods for Comparing Global Vegetation Maps", 
IIASA Working Paper, WP-90-40, IIASA, Laxenburg, Austria.  
Ott, L., Larson, R.F., and Mendenhall, W., (1983) Statistics: A Tool for the 
Social Sciences, (Boston: Duxbury Press). 
Quarmby, N.A., Townshend, J.R.G., and Millington, A.C., (1987) "Change 
detection algorithms for monitoring sediment transport in south-
central Tunisia", in Advances in Digital Image Processing, (Remote 
Sensing Society, Univ. of Nottingham: Nottingham, UK), 174-183. 
Richardson, A.J., and Milne, A.K., (1983) "Mapping Fire Burns and 
Vegetation Regeneration using Principal Components Analysis", 
Proceedings, IGARSS '83, San Francisco, 51-56. 


<!-- Page 28 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             28 
Rosenfield, G.H., and Fitzpatrick-Lins, K., (1986) "A Coefficient of 
Agreement as a Measure of Thematic Classification Accuracy", 
Photogrammetric Engineering and Remote Sensing, 52, 2, 223-227. 
Singh, A., (1989) "Digital Change Detection Techniques using Remotely 
Sensed Data", International Journal of Remote Sensing, 989-1003. 
Singh, A., and Harrison, A., (1985) "Standardized Principal Components", 
International Journal of Remote Sensing, 6, 6, 883-896. 
Stoffle, R., and D. Halmo, eds. (1991) Satellite Monitoring of Coastal 
Marine Ecosystems: A Case from the Dominican Republic. (Saginaw 
Michigan: Consortium for Integrated Earth Science Information 
Network (CIESIN)). 
Tateishi, R., and K. Kajiwara, (1992) "Global Land Cover Monitoring by 
AVHRR NDVI Data",  Earth Environment, 7,  4-14. 
Townshend, J.R.G., Goff, T.E., and Tucker, C.J., (1985) "Multitemporal 
Dimensionality of Images of Normalized Difference Vegetation 
Index at Continental Scales", IEEE Transactions on Geoscience and 
Remote Sensing, GE-23, 6, 888-895. 
WMO, (1984), The Global Climate System: A Critical Review of the Climate 
System 
During 
1982-1984, 
(Geneva: 
World 
Meteorological 
Organization). 
-------, (1987), The Global Climate System: Autumn 1984 - Spring 1986,  
(Geneva: World Meteorological Organization). 
-------, (1989), The Global Climate System: Climate Syste Monitoring, June 
1986 
- 
November 
1988, 
(Geneva: 
World 
Meteorological 
Organization). 
Wonnacott, R.J., and Wonnacott, T.H., (1970) Econometrics, (New York: 
Wiley). 
Yeates, M., (1974) An Introduction to Quantitative Analysis in Geography, 
(New York: McGraw Hill). 
