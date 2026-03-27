# PART 2 Techniques

*Source: PA for Sustainability (Oliver & Bishop), pages 78-151*

Part 2
Techniques


---

This page intentionally left blank


---

4 Rational management decisions 
from uncertain spatial data
Ben P. Marchant, A. Gordon Dailey and 
Richard Webster
Introduction
Precision agriculture (PA) attempts to vary efficiently the management of 
farming in a manner that accounts for the inherent spatial variation of the land. 
For example, when deciding on the quantity of fertilizer to apply across a farm, 
a farmer might consider the amount of nutrient that is available from other 
sources, the soil type, the efficiency of nutrient uptake by the crop and whether 
other factors such as weather or disease are likely to limit the yield. If these 
factors vary within the farm then the optimal nutrient additions are likely to 
vary. If farmers know accurately the spatial variation of such factors then they 
might use PA techniques to decide how to manage their land locally.
Farmers wishing to vary their management within individual fields to maxi-
mize their profit or minimize damage to the environment need to understand 
how their crops respond to applications of fertilizer and to know how the soil 
itself, and in particular its most relevant properties, varies within their fields. 
The yield responses of a crop to fertilizer might be investigated through field 
trials which lead to mathematical models. Knowledge of the spatial variation 
within fields might come from the farmers’ experience or from instruments such 
as electrical conductivity meters that sense the soil at short intervals. There are 
as yet no sensors that can measure nutrient concentrations cheaply in this way, 
though Viscarra Rossel et al. (2005) have devised a machine for measuring the 
soil’s pH on the run in the field. So the utility of data from these sensors depends 
on farmers’ or their advisers’ knowing how the sensor data relate to nutrient 
status and to measurements of sparse samples of soil in the laboratory. More 
often only data from sparse sampling of the soil are available, and so they must 
be interpolated to all sites where farmers wish to make management decisions. 
Usually farmers want maps, and inevitably the interpolated values from which 
they are made will be sources of uncertainty. Farmers should therefore be able to 
quantify and account for this uncertainty when they make their decisions. 
Geostatistical methods and in particular kriging have become popular for 
mapping from sparse data. The reasons are several: the interpolated values are 
unbiased, they have minimum variance and that variance can also be estimated 
and so express the uncertainty of the interpolated predictions. The standard 
geostatistical methods are now widely available to precision farmers and their 


---

62 Marchant, Dailey and Webster
advisers. They are described in comprehensive textbooks such as those by 
Goovaerts (1997), Chilès and Delfiner (2012), Olea (1999) and webster and 
Oliver (2007). They are available in software such as GenStat (Payne, 2011) 
and GSLIB (Deutsch and Journel, 1998), geoR (Ribeiro and Diggle, 2001) and 
ArcGIS (ESRI, 2011). Some packages process data fairly automatically at the 
press of a few buttons on menus, and practitioners are tempted to trust naïvely 
the output. Practitioners should therefore be aware that there are circum-
stances in which the default geostatistical models are unsuitable and give rise 
to misleading results. For example, they often assume implicitly that the statis-
tical distributions of the variables of interest are Gaussian (normal), whereas 
the concentrations of plant nutrients are often more or less strongly positively 
skewed with distributions that are approximately lognormal.
The interpretation and use of spatial information can be further compli-
cated by a disparity between the spatial scales over which (i) soil properties are 
observed, (ii) crucial processes are understood and (iii) management decisions 
are made. The soil’s properties might be measured on single cores of, say, 7.5 cm 
diameter; alternatively they might be measured on bulked material from several 
such cores from a wider area, which we refer to as the sample’s support. Our 
understanding of the relation between available nutrients in the soil and crop 
yield might be based on experiments with plots of 10 m2 and larger on which 
responses are recorded. The scale over which applications of fertilizer can be 
varied might be limited by farming technology or the physical dimensions of 
machinery. If the variable of interest has an approximately Gaussian distribution 
one can change the support from the point of measurement to larger blocks and 
know that the errors are themselves Gaussian. The methods are well known. 
Changing the support for non-Gaussian properties is more problematic, and 
solutions are still being sought (Paul and Cressie, 2011).
In this chapter we examine methods for quantifying the uncertainty of spatial 
predictions of variables that are not Gaussian. we also discuss strategies to present 
this information over several spatial scales and how to decide on management in 
the presence of such uncertain information. we discuss these matters in relation 
to the management of soil potassium (K) in an arable system. we describe what 
we assume to be an accurate mathematical model of the yield response of the 
arable crop to K fertilizer. we use geostatistical methods to predict the available 
K prior to the application of fertilizer at scales that a farmer would want and the 
uncertainty of these predictions. Finally, we devise a framework within which 
the uncertain spatial information can be combined with our understanding to 
lead to rational and cost-effective applications of fertilizer. Although we focus on 
the mapping of soil properties, one can use the same approaches when analysing 
spatial observations of other types such as pest or weed populations.
A case study: selecting variable inputs of potassium, K, 
on Broom’s Barn Farm
The general principles outlined above can all be illustrated by data from the 
survey of Broom’s Barn Farm in eastern England made in 1960. In that survey 


---

Rational management decisions 63
J. A. P. Marsh and S. N. Adams measured the exchangeable potassium, K+, of the 
topsoil (0–23 cm) at 434 places at 40-m intervals on a square grid (Figure 4.1). 
Each measurement was made on a bulked sample of 25 cores collected from a 16 
m × 16 m square. The support of the data was thus a quadrat of this size. The 
data were first analysed geostatistically by webster and McBratney (1987), and 
they have been used since in several more advanced studies and in the text by 
webster and Oliver (2007) to illustrate methods. Cressie (2006) also used the 
data to demonstrate an algorithm for block kriging lognormal variables.
In this chapter we examine some of the complexities that can arise when 
spatial data of this kind are analysed. we show how to predict from point or 
punctual data a variable in blocks of the size a farmer would want for precise 
application of fertilizer when the variable is not Gaussian. we therefore follow 
Cressie (2006). we treat each observation as if it were punctual, and we krige to 
predict over 24 m × 24 m management units, 24 m being the width of a standard 
modern fertilizer spreader. The concentration of K+ was originally measured in 
mg litre−1. we convert the measurements to mg kg−1 by assuming the soil has a 
bulk density of 1 kg litre−1.
1400
1200
1000
800
600
400
200
0
0
200
400
Northings m
Eastings m
600
800
Figure 4.1 Sampling locations at Broom’s Barn Farm.


---

64 Marchant, Dailey and Webster
Again for present purposes we assume that the survey was made to enable 
a farmer to decide how much K fertilizer to apply for a crop of winter wheat 
to maximize profit in the next season. we assume also that we have a thor-
ough understanding of the relations between crop yield, the concentration of 
exchangeable K+ in the soil and additions of fertilizer at the 24-m scale. So if in 
each management unit the exchangeable K+ concentration were known exactly 
then the optimal amount of fertilizer to add could be calculated. However, the 
concentrations of K+ in the management units must be predicted from the data, 
and we want to account for the uncertainty of these predictions.
A model of the yield response of arable crops to fertilizer potassium
Our understanding of the relationships between the amounts of exchangeable 
K+ in the soil, the K added to the soil in fertilizer, the yield response of arable 
crops to this K and the profitability in British arable fields is derived from 
existing knowledge that was reviewed by Marchant et al. (2012). Johnston and 
Goulding (1990) observed the accumulation of K in the soil after fertilizer had 
been added. They found that for each 1 kg of K added in fertilizer, 0.34 kg was 
later detected in the soil as exchangeable K+. we assume that at Broom’s Barn 
this additional K was contained in the top 30 cm of soil. Therefore addition of 
fertilizer at a rate of 1 kg K ha−1 leads to an increase in the concentration in this 
layer of 0.34 × 0.3 = 0.11 mg kg−1. Thus the total K available after addition of a 
quantity Kf is
Ka = K + 0.11Kf , 
(4.1)
where K is the initial concentration of exchangeable potassium in the soil.
Johnston and Goulding (1988) and Milford and Johnston (2007) did seven 
experiments on the yield response of crops to added K. Marchant et al. (2012) 
fitted a single yield response curve to the results of these experiments. The curve 
had the form
Yield = Yieldt {1 + B(C Ka)}, 
(4.2)
where Yieldt denotes the target yield and B and C are model parameters. The 
yield response from each experiment was normalized such that the target yield 
was 8.8 t ha−1. The fitted parameter values were B = –2.01 and C = 0.96. we 
assume a typical wheat price Wp of £150 t−1 and that the price of K 2O fertilizer 
is £0.54 kg−1 (Nix, 2011). This corresponds to a price of £0.65 kg−1 of K which 
we denote Kp. Therefore the profit margin per ha from wheat can be approxi-
mated by
P = Wp × Yield – KpKf . 
(4.3)
Thus, if the concentration of exchangeable K+ is known for a particular manage-
ment zone then the amount of fertilizer to add, Kf, can be optimized to 


---

Rational management decisions 65
maximize the profit. For example, Figure 4.2 plots the profit against added 
fertilizer when prior to fertilization the concentration of exchangeable K+ is 
20 mg kg−1.
Geostatistical analysis
we need to predict the average concentration of K+ within each 24 m × 24 m 
block and the uncertainty attached to it. This is standard procedure, for which 
you can find full details in webster and McBratney (1987) and webster and 
Oliver (2007).
Geostatistical methods acknowledge that variables are often spatially corre-
lated, that is, measurements made a small distance apart are more likely to be 
similar than more distant measurements. we assume that the variable of interest, 
which we denote z(x) at a place x is a realization of an intrinsically stationary 
random function Z(x). This function has constant mean and the variogram,
γ(h) = ½E[{Z(x) – Z(x + h)}2], 
(4.4)
is independent of the absolute location x. Here, γ(h) is a function of h, the lag 
separating two observations. The variogram describes the spatial correlation of 
the variable which we assume to follow the same model throughout the field. 
550
500
450
400
350
300
250
200
150
100
50
0
0
100
200
300
400
500
Added K / kg ha–1
Proﬁt / £ ha–1
Figure 4.2 Graph of profit against K (kg ha−1) additions for an initial K+ concentra-
tion of 20 mg kg−1.


---

66 Marchant, Dailey and Webster
In general the variogram can depend on both the distance and direction of 
h. Strictly, the form of the distribution of Z(x) is immaterial, but the analysis 
is more efficient if one can assume that the distribution is Gaussian because 
then all higher-order moments of the distribution can be determined from the 
mean and variance, and, as we shall see, it is easier to interpret spatial predic-
tions. webster and McBratney (1987) found that the data from Broom’s Barn 
were strongly positively skewed (Figure 4.3a) and took logarithms to stabilize 
the variances, that is, they computed z(x) = log10K(x) where K is the observed 
concentration of exchangeable K+. This transformation approximately normal-
ized the data (Figure 4.3b), and the skewness coefficient decreased from 2.04 
to 0.39.
webster and McBratney (1987) estimated the variogram from the observed 
data by the method of moments, for which the formula is
γ (h) = 
{z(xi) – z(xi + h)}2
1
2m(h)
ˆ
∑ i=1
m(h)
, 
(4.5)
where z(xi) and  z(xi + h) are the values of z at places xi and xi + h and m(h) 
is the number of such pairs separated by h. They considered whether the vari-
ogram varied according to the direction of the lag vector. They found only small 
differences in the different directions and therefore treated the lag as a scalar 
in distance only, so that h = |h|, and we do the same here. Figure 4.4 shows 
estimates of γ(h) for h = 40, 80, … , 520 m, which constitute the experimental 
variogram.
For prediction and simulation we need to express the variogram as a math-
ematical function. Such a function must ensure that the predictions do not have 
negative variances. There are several popular admissible or authorized ones, and 
these can be found in the standard texts. webster and McBratney (1987) fitted 
120
100
80
60
40
20
0
80
60
40
20
0
20
0
40
60
1.0
1.2
1.4
1.6
1.8
        2.0 
80
100
K+/mg per litre
log10(K+)
(a)
(b)
Frequency
Figure 4.3 Histograms of (a) K+(mg l−1) and (b) log10(K+) with fitted distribution 
function.


---

Rational management decisions 67
several of these to their experimental variogram by weighted least squares with 
weights proportional to m(h). They found that the best fit (Figure 4.4) resulted 
from a nested spherical and nugget model: 
γ (h) = 





(     )



c0 + c1
3h
2a
c0 + c1
0
if h > a
if 0 < h ≤ a
if h = 0
1
2
–
h
a
3
, 
(4.6)
where c0 is the nugget variance, that is, the intercept on the ordinate, c1 is the 
variance of the autocorrelated component and α is the range of the variogram. 
The fitted parameter values were c0 = 0.0048, c1 = 0.01519 and a = 439.2 m.
Having estimated the variogram, webster and McBratney (1987) predicted 
z(x) = log10K(x) across the farm by ordinary kriging as the weighted sum of n 
observations:
Ẑ(x0) = Σn
i=1 λi z(xi), 
(4.7)
where Ẑ(x0) is the predicted value at unobserved site x0, and the λi are the kriging 
weights. The kriging weights sum to 1 to ensure that the predictor is unbiased, 
that is:
E[Ẑ(x0) – Z(x0)] = 0, 
(4.8)
Figure 4.4 Spherical variogram model (continuous line) fitted to point estimates 
(dots) of the variogram of log10(K+) by the method of moments.
0.025
0.020
0.015
0.010
0.005
0
Lag distance/m
0
100
200
300
400
500
Variance


---

68 Marchant, Dailey and Webster
and they are selected to minimize the kriging variance
σˆ 2(x0) + E[{Ẑ(x0) – Z(x0)}2]. 
(4.9)
The weights are largest for observations close to the sample points, and the 
variogram determines how quickly weights decrease with increasing distance 
between an observation and the target site. One can include all of the N 
observations in the weighted sum (n = N), but it is often advisable to reduce the 
number to around n = 20. This reduces the computational load and it usually 
avoids instability in the inversion of the variance matrix, below.
The kriging weights are determined from the matrix equation
λ = A–1b, 
(4.10)
where
γ (x1,x1)     γ (x1,x2)    …    γ (x1,xn)
γ (x2,x1)     γ (x2,x2)    …    γ (x2,xn)
…
…
1
A =
λ =
and b =
1
1
γ (xn,x1)     γ (xn,x2)    …    γ (xn,xn)
…
γ (x1,x0)
γ (x2,x0)
γ (xn,x0)
      1
…
…
…
λ1
λ2
λn
ψ(x0)
…
, 
(4.11)
Here ψ(x0) is a Lagrange multiplier which is introduced to minimize the kriging 
variance.
As above, one reason that kriging is favoured over other methods of interpola-
tion is that it not only minimizes the variance of predictions but also provides 
a measure of the uncertainty of each estimate. This measure is the prediction 
variance or kriging variance:
σˆ 2(x0) = bTλ. 
(4.12)
Since we have assumed that the distribution of Z is Gaussian, our prediction at 
site x0 has a Gaussian probability density function (pdf) with mean Zˆ(x0) and 
variance σ2(x0). From this pdf one can calculate any specified confidence limit for 
Z(x0) or calculate the probability that Z(x0) exceeds a critical threshold.
The spatial variation of log10(K+) across the farm is evident from a map of 
kriged predictions (Figure 4.5a). For example, in the north of the farm concen-
trations are relatively small, whereas further south they are much larger. The map 
of kriging variances (Figure 4.5b) follows a more regular pattern. Notice how 


---

Rational management decisions 69
the kriging variances are controlled by the sampling configuration. The kriging 
variance is zero at sample points, and it increases away from these locations. It 
is largest on the boundaries of the farm because there are no data beyond them. 
The kriging variance at a site is independent of the kriged prediction at the same 
site. This is because the formula for the kriging variance does not include the 
values of the observations.
Back-transformation of kriged predictions
The map of predicted log10(K+) gives some indication of the variation of the 
amounts of K in the soil of the farm. The predictions could be easier for the 
farmer to understand if they were back-transformed and expressed in the 
original units. At the observation locations z = log10(K+) is known exactly and 
the kriging variance is zero. Hence the prediction at these sites can be back-
transformed by the inverse of the log10 transform, which is 10z. Such a simple 
back-transformation is biased if the kriging variance is greater than zero because 
the pdf of the predicted K concentration is not symmetric. webster and Oliver 
(2007) noted that in this situation the back-transformation for a punctual 
prediction is
Kෞ(x0) = exp{Ẑ(x0) × ln 10 + 0.5σˆ 2(x0) × (ln 10) – ψ (x0) × (ln 10)}. 
(4.13)
1.7
1.6
1.5
1.4
1.3
1.2
0.085
0.084
0.083
0.082
0.081
0.08
(b)
(a)
Figure 4.5 (a) Kriged prediction of log10(K+) across Broom’s Barn Farm and 
(b) corresponding kriging standard deviation.


---

70 Marchant, Dailey and Webster
Transforming the ordinary prediction variance of Kෞ(x0) is more complex, and is 
perhaps best estimated by an alternative approach.
Let us consider a specific location within the farm, say the site 952.5 m 
north and 192.5 m east of the origin of Figure 4.1. The kriged prediction of 
z = log10(K+) there is 1.1739. If we simply inverted the transformation without 
taking the uncertainty of the prediction into account then our predicted concen-
tration would be 14.92 mg kg−1. However, the kriging variance of the prediction 
is 0.0066 and the Lagrange multiplier is −1.2 × 10−6. Hence, from Equation 
(4.13), Kෞ(x0) = 15.19 mg kg−1. Our alternative approach simulates a large number 
of plausible realizations of z(x0). Since we have assumed that Z(x) is a Gaussian 
random function we know that the distribution of these realizations will be 
Gaussian with mean Ẑ(x0) and variance σˆ 2(x0). Such a distribution can be gener-
ated easily by numerical software packages.
The familiar bell-shaped curve of such a set of simulated realizations of the 
Gaussian distribution is plotted for our specified site in Figure 4.6a. Each of 
these realizations of z(x0)  corresponds to a realization of K(x0) = 10z(x0). The histo-
gram that results (Figure 4.6b) is no longer symmetric. The mean or variance 
of Kෞ(x0) can be determined from the mean or variance of the set of realizations 
of 10z(x0).
At the location considered above, the mean calculated by this method 
is 15.19 mg kg−1, the same as that from Equation (4.13), and the variance is 
8.24 (mg kg−1)2. One can determine the probability that any specified threshold 
is exceeded or any specified confidence limit for the prediction. The method can 
be used to back-transform predictions after any transformation provided that the 
inverse of the transform is known.
The map of predicted exchangeable K+ following this back transformation is 
shown in Figure 4.7a. Its basic pattern is similar to that of the map of log10(K+). 
However, the pattern of the prediction variance has changed greatly. The predic-
tion variance now increases with the predicted K+. This is because for skewed 
distributions, large predictions are more uncertain than small ones. One must 
recognize this when using such predictions to decide how much fertilizer to 
apply.
300
200
100
0
0.8
1
1.2
z(xo)
K(xo)
1.4
1.6
0
10
20
30
Frequency
300
200
100
0
(b)
(a)
Figure 4.6 (a) Histogram of kriged prediction of log10(K+) at coordinates (952.5 m, 
192.5 m) and (b) corresponding histogram for K+.


---

Rational management decisions 71
Validation
Geostatistical practitioners assume that the spatial variation of a variable can be 
described by a fairly simple model. In the model described above we assume that 
the observations of log10(K+) are a realization of a multivariate Gaussian distribu-
tion and that the mean and variogram of this distribution do not vary across the 
region. Such assumptions are not always plausible. For example, the variogram 
of Z might vary from one soil type to another, or the distribution of Z might 
resemble some other parametric model.
Before the results of a geostatistical analysis are accepted the assumed models 
should be validated. Validation requires either that some observations are held 
in reserve and not used in the estimation of the variogram and kriging or that 
additional observations are made for the validation. Predictions are made at the 
sites of these validation data, and the consistency of these predictions with the 
actual observations is tested. If data are plentiful or extra data readily obtained 
then validation is a good test of the model because it guards against over-fitting. 
This is where too detailed a model is fitted to data so that the model matches 
the variation of the data well but predicts poorly at independent validation sites.
where the costs of individual measurements are large, surveyors might be 
unable to afford separate validation data. In these circumstances cross-validation 
may be used to confirm that the assumed model is appropriate. The model is 
fitted to all of the measurements, and then one datum, z(xi) say, is removed and 
the remaining data are used to predict Ẑ(xi). The process is repeated for all N 
observations and then quantities such as the mean error (ME),
40
35
30
25
20
15
8
7
6
5
4
3
(b)
(a)
Figure 4.7 (a) Kriged prediction of K+(mg kg−1) across Broom’s Barn Farm and 
(b) corresponding kriging standard deviation.


---

72 Marchant, Dailey and Webster
1
N ∑ i=1
n
ME = 
{z(xi) – Z(xi)}
ˆ
, 
(4.14)
the mean squared error (MSE),
1
N ∑ i=1
n
MSE = 
{z(xi) – Z(xi)}2
ˆ
, 
(4.15)
and the standardized squared prediction error at each and every site,
{z(xi) – Z(xi)}2
ˆ
θi = 
ˆ σ2(xi) 
, 
(4.16)
are calculated. The mean of θ = (θ1, θ2, … , θN) is called the mean square devia-
tion ratio, abbreviated to MSDR.
Kriging is an unbiased predictor, so if the chosen model is indeed appropriate 
then the ME should be close to zero. As we also choose the kriging weights to 
minimize the variances the MSE should also be minimal. Further, if the vari-
ogram model is accurate then the expected square error should be equal to the 
kriging variance, and the mean of θ should be 1. This is a fairly weak diagnostic 
since it is often possible to ensure that the mean of θ is close to 1 through 
careful selection of the variogram parameters even when the assumed model 
is not appropriate. If the MSDR = 1 then the kriging variances are unbiased 
predictors of the squared errors across the region. It is still possible, however, 
that the kriging variances are poor measures of the uncertainty at individual 
sites. For example, if the data contain a few outliers then inappropriate models 
often under-estimate the uncertainty at the sites where they occur but compen-
sate by over-estimating the uncertainty elsewhere. This situation can be identi-
fied through calculation of the median of θ. If the property is a realization of a 
Gaussian distribution then the median of θ should be 0.45. A median less than 
0.45 suggests that some observations are too far removed from the main body of 
the data to be realized by the fitted model.
Some cross-validation results for the Broom’s Barn data are listed in Table 4.1. 
we initially compare a fitted model in which we assume that K has a Gaussian 
distribution with one in which K is a realization of a lognormal one. Both 
models have small MEs, and the MSE of the lognormal variable is approximately 
3 per cent less than for the Gaussian model. This is a fairly small improvement 
and illustrates how insensitive a kriged prediction tends to be to the fitted model. 
The kriging variance is much more sensitive to the model and hence a much 
larger improvement in the median of θ is observed. we discuss the results for the 
Box–Cox distribution later.


---

Rational management decisions 73
Block predictions
Equations (4.10)–(4.12) lead to predictions of a variable on areas or supports 
the same size as the supports on which the original observations are made, that 
is, they are punctual. Farmers have to treat larger blocks, and with modern 
machinery these are at least 24 m across, and so we want to predict conditions of 
these larger blocks. If the variable is Gaussian then the punctual equations can 
be easily generalized to a block B. Equations (4.10)–(4.11) are unaltered except 
that the vector b becomes 
b =
ˉ
ˉ
ˉγ (x1,B)
γ (x2,B)
γ (xN,B)
      1
…
, 
(4.17)
where γ¯(xi,B) is the average semi-variance between the ith sampling point and 
block B. The kriging variance becomes
σˆ 2(B) = bTλ – γ¯(B,B), 
(4.18)
where the additional term γ¯(B,B) is the average semi-variance between points 
within block B, that is, the within-block variance.
Paul and Cressie (2011) note that block kriging introduces a complication for 
skewed properties. The kriged estimates are still unbiased, but because values 
from the upper tail of the distribution have a large effect on the expected block, 
the kriging variances cannot be readily back-transformed. Paul and Cressie use 
formulae for the kriged prediction and kriging variance of a lognormal random 
variable. This formula does not generalize to other non-Gaussian distributions, 
however, and even if the distribution of the punctual observations is lognormal it 
is not necessarily clear what the nature of the distribution will be across a block.
These difficulties can be overcome by simulation. we use our estimated vari-
ogram for z(x) = log10(K+) to simulate values of z at 1,000 evenly dispersed posi-
tions within each 24 km ×  24 km block of the farm. Each simulated value can 
then be back-transformed to a concentration as 10z , and then these values can be 
averaged to give the mean for that block. If this process is repeated many times, 
say 5,000, then a histogram of the block mean can be formed.
Table 4.1 Cross-validation results for spatial models of the Broom’s Barn K data 
with three assumed distribution functions
Distribution
ME/mg kg−1
MSE/(mg kg−1)2 Mean of θ
Median of θ
Gaussian
−0.04
47.41
1.16
0.21
Lognormal
−0.16
45.93
1.03
0.31
Box–Cox
−0.05
43.95
1.01
0.36


---

74 Marchant, Dailey and Webster
we note that within each of the 5,000 realizations the 1,000 values of z(x) in 
the block will be correlated. Therefore, a simulation algorithm that can account 
for this correlation must be used. we generated values by the standard LU simu-
lation, details of which can be found in GSLIB (Deutsch and Journel, 1998) and 
in the texts by Goovaerts (1997) and webster and Oliver (2007). These realiza-
tions can be conditioned on existing observations of the variable, and we do this 
for the Broom’s Barn example.
The mean and variance of the block means for Broom’s Barn Farm are mapped 
in Figure 4.8a and b. The pattern of variation reflects the punctual estimates, but 
the variances (Figure 4.8b) are smaller since these predictions are averaged over a 
larger support and, also, the nugget variance disappears from the kriging variances.
Rational decision-making
we have described how geostatistical methods can be used to create histograms 
of average exchangeable K+ across each 24 m × 24 m block on Broom’s Barn 
Farm. The histograms reflect the uncertainty of the predictions. This is the scale 
at which our understanding of yield and profit response to added K is valid. 
Therefore the final step in our decision-making is to determine the optimal addi-
tion of fertilizer for each block. Figure 4.2 shows the profit plotted against the 
amount of added K when the initial concentration of K+ is known. Rather than 
assume that the initial concentration of exchangeable K+ is known, however, 
we calculate the profit for each element of the histogram and assume that the 
expected profit is equal to the average of these profits.
40
35
30
25
20
15
3.5
3.0
2.5
2.0
1.5
1.0
(b)
(a)
Figure 4.8 Mean (a) and standard deviation (b) of average K+ within 24 m2 blocks 
at Broom’s Barn Farm.


---

Rational management decisions 75
Figure 4.9 shows two examples of this procedure. At both locations the distri-
bution of K+ concentrations is slightly skewed. In the block corresponding to 
the left-hand graphs, the predicted concentrations of K+ are fairly small, and an 
addition of more than 400 kg ha−1 is required. In the other block the K+ is more 
concentrated and only 200 kg ha–1 is required. The optimal additions across the 
farm are mapped in Figure 4.10.
Potential extensions to the decision-making framework
The illustration above simplifies the farm management system, of course. For 
this reason the optimal additions of fertilizer might not accord with the indus-
try’s recommendations. The illustration is based on the assumption that the 
single objective of the system is to maximize the expected profit over the next 
season, and it uses a simple mathematical model of the relations between the 
nutrient stock in the soil, the added fertilizer and yield.
Rather than adding the amount of fertilizer to maximize the expected profit 
the manager might wish to include other factors such as the potential for leaching 
of surplus nutrient. The manager might also wish to account for the nutrient 
stock expected to remain in the soil after harvest. Even if profitability is the 
manager’s primary objective, there might still be more appropriate descriptors 
Figure 4.9 
(a) and (b) Exemplar histograms of simulated predictions of K+(mg kg−1) 
over 24 km2 blocks and (c) and (d) corresponding graphs of profit against 
added K.
400
300
200
100
0
600
400
200
0
20
Added K / mg kg–1
Added K / mg kg–1
K / mg kg–1
K / mg kg–1
30
40
50
60
5
0
100
200
300
400
500
0
100
200
300
400
500
10
15
20
(a)
(b)
(c)
(d)
25
Frequency
Proﬁt / £ ha–1
Frequency
Proﬁt / £ ha–1
300
200
100
0
300
200
100
0


---

76 Marchant, Dailey and Webster
of profitability than the mean. For example, the continued viability of the enter-
prise might be achieved only if a certain amount of profit is achieved every year, 
and therefore the manager’s objective function should be expressed in terms of 
the probability that this threshold on the profit is exceeded.
The mathematical models of the system could be expanded to include other 
uncertain factors such as weather or other spatially varying properties of the 
farm such as elevation. Leaf-area index measured remotely or electrical conduc-
tivity of the soil could also be incorporated.
If one understands how these additional factors affect crop performance one 
could incorporate them into one’s decision-making. It would still be possible to 
simulate thousands of realizations of the potential outcomes of the management 
practices and to select the optimal strategy.
we have devoted much of our attention to the statistical analysis of spatially 
varying properties. we could improve the predictions resulting from such 
analyses by using some recent innovations in geostatistics. we briefly describe 
below two kinds of innovation, namely model-based geostatistics and optimized 
sample designs. The full details of these methods are beyond the scope of this 
chapter, but readers can consult the works we cite.
Model-based geostatistics
we estimated variograms by the method of moments, Equation (4.5). This 
approach requires the practitioner to make decisions that can influence the 
Figure 4.10 Optimal additions of K(kg ha−1) to Broom’s Barn Farm.
420
400
380
360
340
320
300
280
260
240
220
200


---

Rational management decisions 77
estimated model. For example, he or she must choose the lag distances over 
which the experimental variogram is estimated and the weights allocated to each 
estimated semi-variance when fitting the model. An alternative approach known 
as ‘model-based geostatistics’ (Lark et al., 2006) does not require these decisions. 
Instead one selects the values of the variogram model to maximize an expression 
of the likelihood that the observed data would have occurred according to the 
model. Lark et al. (2006) assumed that the property of interest is a realization of 
a multivariate Gaussian distribution, but Marchant et al. (2011) have shown how 
the approach can be extended to fit models with other distributions.
we used the approach of Marchant et al. (2011) to fit a model with a Gaussian 
Box–Cox distribution to the data on K+ at Broom’s Barn. If a variable z is a reali-
zation of this distribution then after the transformation,
zc – 1
log(z) if c = 0
z* = 
c
if c ≠ 0



, 
(4.19)
z* is also a realization of a Gaussian distribution and c is a parameter. This 
distribution is often used for skewed variables because the inclusion of the addi-
tional parameter c means that one has more flexibility to select a distribution that 
matches the observed data. Table 4.1 lists the cross-validation statistics when 
this model is fitted to the Broom’s Barn data. Both the MSE and median of θ 
improve, that is, the MSE is smaller and the median of θ is closer to 0.45, on 
those from the lognormal model fitted by the method of moments.
Sample design
The sample design for the survey at Broom’s Barn is a regular square grid. It is 
easy to locate sampling points on a square grid in the field, and the grid ensures 
that the observations are evenly spread across the region. One might expect 
such a grid to be optimal, therefore. However, as Burgess et al. (1981) showed, 
a regular triangular grid is somewhat better. More importantly, sampling needs 
to be intensified near boundaries to achieve optimality.
Van Groenigen et al. (1999) adapted the method of spatial simulated annealing 
(SSA) to optimize the location of observations in a sample design. Spatial simu-
lated annealing is a numerical algorithm that efficiently experiments with different 
sample designs to find the optimal one according to some criterion prescribed by 
the user. If the variogram of a property is specified then SSA can be used to select 
the sample design that has the smallest average kriging variance across a region. 
we use this method to optimize a 75-point survey of z(x) = log10K(x) at Broom’s 
Barn Farm (Figure 4.11a). The design approximates a triangular grid, but more 
intense sampling occurs close to the boundaries of the farm. In practice the vari-
ogram would not be known at the beginning, but expert knowledge and previous 
studies of the property might permit one to use an approximate variogram.
we have mentioned two reasons why a regular square grid is not quite optimal. 
There is, however, a more important reason why such a grid is not optimal if 


---

78 Marchant, Dailey and Webster
one has to estimate the variogram before kriging. It is that the optimal grid 
for kriging does not provide information about the variation over distances less 
than the grid interval, and that information is needed to obtain accurate esti-
mates of the variogram at those distances for kriging. This is recognized in prac-
tice. Some surveyors add points between grid nodes on their grids (see webster, 
2008; webster and Lark, 2013, for examples); others add nested random samples 
at some grid nodes, for example Atteia et al. (1994). Marchant and Lark (2007) 
extended the SSA algorithm to select sample designs that minimized the total 
error in a geostatistical survey. This total error includes uncertainty because of 
both variogram estimation and kriging. A 75-point sample design for Broom’s 
Barn optimized by this method is shown in Figure 4.11b. The design still has 
good spatial coverage, but it includes seven close pairs of observations to allow 
the short-range variation to be quantified.
The requirement to know the variogram prior to sampling and the compu-
tational requirements of the SSA algorithm when N is large mean that it is not 
always feasible to optimize the sample design. Nevertheless, a design in which 
most of the sampling points lie at the nodes of a regular grid will be efficient. 
The practitioner could choose either a square or triangular grid depending on 
whether to maximize efficiency or make location in the field easy. Adding further 
observations close to grid nodes should enable the practitioner to estimate the 
variogram effectively.
35
30
25
20
15
10
5
0
35
30
25
20
15
10
5
0
Northings / m
Northings / m
0
(a)
(b)
5
10
15
20
0
5
10
15
20
Eastings / m
Eastings / m
Figure 4.11 Optimized 75 observation sample designs for (a) kriging and (b) vari-
ogram estimation and kriging of log10(K+) across Broom’s Barn Farm.


---

Rational management decisions 79
There remains the question of how many observations are required for a 
survey. Some rules of thumb have been suggested. webster and Oliver (1992) 
recommended at least 100 observations on a square grid to estimate the vari-
ogram. Fewer observations could suffice if some close pairs are included in 
the design. Kerry et al. (2010) considered the most efficient grid-spacing for 
kriging if the variogram were known. Their suggested rule of thumb was that 
the grid-spacing should be less than half the distance over which the variable 
is spatially correlated. If sampling is intensified then the rate of decrease in the 
average kriging variance tails off. Of course, the variogram is not known when 
the sample scheme is designed. Therefore an a priori estimate of the variogram 
range is required to follow this suggestion. This could be based on previous 
experience of mapping the same soil property in similar environments. Some 
close pairs of observations additional to the grid would be required to ensure 
that the actual variogram was estimated adequately. In particular, the design 
should be such that semi-variances can be estimated accurately at 5 to 10 lag 
distances between zero and the expected range of the variogram, that is, over 
the increasing part of the curve. These values should enable the practitioner to 
model the variogram reasonably well.
The required sampling intensity will depend on the variability itself, the 
purpose of the survey and the required accuracy. Marchant et al. (2012) devel-
oped a framework to determine the sampling required to estimate the mean 
nutrient status of arable fields cost-effectively. where this is not feasible, the 
sample size might be determined by a combination of financial constraints and 
previous experience. 
Discussion
we have described a framework within which models and the results of geosta-
tistical analyses can be combined to make decisions that take into account uncer-
tain information. we have described fairly simple modifications to standard 
geostatistical methods so that punctual predictions of soil properties with non-
Gaussian distributions can be made and somewhat more elaborate procedures 
for predictions on larger blocks. The methods are based on the assumption that 
the type of non-Gaussian distribution is known. It is important that the fitted 
models are validated to confirm that the assumed distribution is plausible. Our 
case study emphasizes the benefits of geostatistics to quantify the uncertainty of 
the predictions.
The decision-making framework is based on the maximization of a profit func-
tion, and we considered a simple system. A major challenge will be to develop 
cost functions for more complex systems. In particular, the farming system 
might need to achieve more than one goal. The goal might be to maximize 
profitability subject to constraints on the amount of nutrient that is expected to 
be leached from the soil. This will require more detailed process modelling and 
a method of weighing these competing goals against one another. 
Both the process and geostatistical models can be expanded to include other 
sources of information such as measurements at close intervals from remote 


---

80 Marchant, Dailey and Webster
sensors or detailed elevation maps. Further experimentation might be required for 
this information to be included in process models. If the information is correlated 
with nutrient concentrations then the maps of these can be improved by quantifi-
cation of these spatial correlations with a linear mixed model (Lark et al., 2006). 
New innovations will almost certainly improve the predictions that result from 
geostatistical analyses. Model-based methods can lead to models that fit the 
observations better than traditional methods based on the method of moments, 
particularly if a wider class of non-Gaussian models is used. As we have shown, 
one can use spatial simulated annealing to optimize designs. However, the 
method requires prior knowledge of the variogram and can take a long time 
to compute. An adequate design can be achieved through the addition of five 
or six close pairs to a regular grid. we note that despite these innovations, the 
cross-validation statistics suggest that our non-Gaussian models do not fit the K+ 
data perfectly at Broom’s Barn. Expert judgement is required to determine if the 
models are adequate. If not, further generalizations of the non-Gaussian spatial 
model will be required.
Acknowledgements
The research described in this chapter was funded by the Biotechnology and 
Biological Sciences Research Council (BBSRC) and the Home-Grown Cereals 
Authority (HGCA). The authors are grateful for the advice received from Dr 
Murray Lark.
References
Atteia, O., webster, R. and Dubois, J.-P. (1994) ‘Geostatistical analysis of soil 
contamination in the Swiss Jura’, Environmental Pollution, 86, 315–27.
Burgess, T. M., webster, R. and McBratney, A. B. (1981) ‘Optimal interpolation and 
isarithmic mapping of soil properties’, Journal of Soil Science, 32, 643–54.
Chilès, J.-P. and Delfiner, P. (2012) Geostatistics: Modeling Spatial Uncertainty, 2nd 
edn, Hoboken, NJ: John wiley & Sons.
Cressie, N. (2006) ‘Block kriging for lognormal spatial processes’, Mathematical 
Geology, 38, 413–52.
Deutsch, C. V. and Journel, A. G. (1998) GSLIB Geostatistical Software Library and 
User’s Guide, 2nd edn, New York: Oxford University Press.
ESRI (2011) ArcGIS Desktop, Release 10, Redlands, CA: Environmental Systems 
Research Institute.
Goovaerts, P. (1997) Geostatistics for Natural Resources Evaluation, New York: 
Oxford University Press.
Johnston, A. E. and Goulding, K. w. T. (1988) ‘Rational potassium manuring for 
arable cropping systems’, Journal of the Science of Food and Agriculture, 46, 1–11.
Johnston, A. E. and Goulding, K. w. T. (1990) ‘The use of plant and soil anal-
yses to predict the potassium supplying capacity of soil’, in Proceedings of 22nd 
Colloquium of the International Potash Institute, Bern: International Potash 
Institute, pp. 177–204. Available online at <http://www.ipipotash.org/udocs/
development_of_k_fertilizer_recommendations.pdf> (accessed May 2013).


---

Rational management decisions 81
Kerry, R., Oliver, M. A. and Frogbrook, z. L. (2010) ‘Sampling in precision agricul-
ture’, in M. A. Oliver (ed.) Geostatistical Applications for Precision Agriculture, 
Dordrecht: Springer, pp. 35–63.
Lark, R. M., Cullis, B. R. and welham, S. J. (2006) ‘On optimal prediction of soil 
properties in the presence of spatial trend: the empirical best linear unbiased 
predictor (E-BLUP) with REML’, European Journal of Soil Science, 57, 787–99.
Marchant, B. P. and Lark, R. M. (2007) ‘Optimized sample schemes for geostatis-
tical surveys’, Mathematical Geology, 39, 113–34.
Marchant, B. P., Saby, N. P. A., Jolivet, C. C., Arrouays, D. and Lark, R. M. (2011) 
‘Spatial prediction of soil properties with copulas’, Geoderma, 162, 327–34.
Marchant, B. P., Dailey, A. G. and Lark, R. M. (2012) Cost-Effective Sampling 
Strategies for Soil Management, Project Report 485, Stoneleigh, Kenilworth, UK: 
Home-Grown Cereals Authority.
Milford, G. F. J. and Johnston A. E. (2007) ‘Potassium and nitrogen interactions 
in crop’, in Proceedings 61, Leek, UK: International Fertiliser Society, pp. 1–22.
Nix, J. (2011) Farm Management Pocketbook 2012, Melton Mowbray, UK: Agro 
Business Consultants.
Olea, R. A. (1999) Geostatistics for Engineers and Earth Scientists, Boston: Kluwer 
Academic Publishers.
Paul, R. and Cressie, N. (2011) ‘Lognormal block kriging for contaminated soil’, 
European Journal of Soil Science, 62, 337–45.
Payne, R. w. (ed.) (2011) The Guide to GenStat Release 13. Part 2: Statistics, Hemel 
Hempstead, UK: VSN International.
Ribeiro Jr., P. J. and Diggle, P. J. (2001) ‘geoR: a package for geostatistical analysis’, 
R-News, 1.2, 15–18.
Van Groenigen, J. w., Siderius, w. and Stein, A. (1999) ‘Constrained optimisation 
of soil sampling for minimisation of the kriging variance’, Geoderma, 87, 239–59. 
Viscarra Rossel, R. A., Gilbertson, M., Thylen, L., Hansen, O., McVey, S. and 
McBratney, A. B. (2005) ‘Field measurements of soil pH and lime require-
ment using an on-the-go measurement system’, in J. V. Stafford (ed.) Precision 
Agriculture 05, wageningen: wageningen Academic Publishers, pp. 511–20.
webster, R. (2008) El muestreo en los estudios del suelo, Coyoacán, Mexico City: 
Universidad Nacional Autónoma de México.
webster, R. and Lark, R. M. (2013) Field Sampling for Environmental Science and 
Management, Abingdon, UK: Routledge.
webster, R. and McBratney, A. B. (1987) ‘Mapping soil fertility at Broom’s Barn by 
simple kriging’, Journal of the Science of Food and Agriculture, 38, 97–115.
webster, R. and Oliver, M. A. (1992) ‘Sample adequately to estimate variograms of 
soil properties’, Journal of Soil Science, 43, 177–92.
webster, R. and Oliver, M. A. (2007) Geostatistics for Environmental Scientists, 2nd 
edn, Chichester, UK: John wiley & Sons.


---

5 Applications of remote sensing 
in precision agriculture for 
sustainable production
Paul G. Carter and Stephen L. Young
Introduction
Precision farming incorporates the key elements of geo-technology (one of the 
mega-technologies of the twenty-first century) in an integrated farm-manage-
ment programme. Key components of geo-technology include global positioning 
systems (GPS), geographical information systems (GIS), remote sensing data, 
data-collection devices and variable-rate controllers or robotics. Remote sensing 
(data and data-collection devices) provides elements critical to the success of the 
technology-rich management system. The information derived is analysed in a 
systems approach and used to provide economic sustainability for the production 
of food and fibre while preserving the environment.
Remote sensing is an extensive science that has experienced explosive growth 
in all areas of society and has advanced from basic science to include many 
commercial hardware and software applications. Remote sensing has been 
defined as the art and science of obtaining information about an object (target) 
without being in physical contact with that object and separated from it by 
some distance (Figure 5.1) (Lillesand and Kiefer, 1994). This distance might be 
many miles, as in spacecraft platforms, or a few microns, as with some handheld 
devices and equipment-mounted sensors. This chapter will provide a discussion 
of remote sensing technology tools currently in use in agriculture and provide 
an overview of their application in precision agriculture (PA). It is not possible 
in these few pages to present an extensive and in-depth review of the science and 
all of the possible applications. The focus of this chapter will therefore be on 
basic concepts and the applications of satellite, aircraft and other imagery in PA. 
The presentation and discussion of proximal sensors are addressed in Chapters 
6 and 8 of this book.
Historical information
An extensive history of remote sensing is documented in the Manual of Remote 
Sensing, vol. I, published in 1975 by the American Society of Photogrammetry. 
Jensen (2005) also lists a detailed historical account showing continuous periods 
of remote sensing development.


---

Applications of remote sensing 83
Remote sensing, as understood today, began in the form of photographic 
observations in the 1800s with the development of photography. Early photo-
graphs of the landscape were taken from platforms including balloons, kites 
and even pigeons. The first aerial photograph was taken in 1858 by Gaspard-
Félix Tournachon (later known as ‘Nadar’) from a tethered balloon at a 
great risk to life. Exactly 30 years later, Arthur Batut took the first aerial 
photographs using a kite as the aerial platform. In 1903, Julius Neubranner 
designed and patented a breast-mounted aerial camera, weighing 70 g, for 
use on carrier pigeons. The camera took automatic exposures at 30-second 
intervals along the flight line flown by a pigeon. Although faster than balloons 
they were not always reliable in following their flight paths. About this same 
time, the successful flight of heavier-than-air aircraft added another avail-
able aerial platform. From then until the early 1960s, the aerial photograph 
remained the single standard tool for depicting the Earth’s surface from a 
vertical or oblique perspective.
By the mid 1900s, space-flight Earth observations became the next platform 
for photographing the Earth’s surface. ‘Remote sensing’ as a term was first applied 
to the science in 1960 by Evelyn Pruitt of the US Office of Naval Research 
(Cracknell and Hayes, 2007, p. 12). It is now commonly used to describe the 
science and the art of observing and measuring objects on the Earth’s surface.
Satellite
Built-up area
Paved road
Bare soil
Grass
Water
Forest
Atmosphere
Sun
Incident
solar radiation
Reﬂected
solar radiation
Figure 5.1 Sun’s radiation energy reflected and captured with a passive remote 
sensing system and recorded for later processing and analysis. © NASA, 
USA.


---

84 Carter and Young
In the USA, Earth observation from space began with the National 
Aeronautics and Space Administration (NASA) programme with the launch of 
V-2 rockets acquired from Germany in 1946 after world war II. At the same 
time, Russia was also experimenting with rockets and Earth observations. 
These rockets contained cameras that recorded still and moving images while 
the rockets ascended. The first US Earth observation satellite to reach orbit, 
TIROS 1, was launched in 1960 and was followed by many other TIROS mete-
orological satellites. The first of eight Earth land-observing satellites (ERTS-1) 
in that programme was launched in 1972, later renamed Landsat 1. The Landsat 
programme was born and continues to provide seamless data for the surface of 
the Earth.
Since the development of space vehicles, Earth observing platforms have been 
used by the governments of Russia, the United States of America, Canada, 
Europe, India, Germany, Brazil and Argentina, to name a few. More recently, 
private commercial enterprises such as SPOT Image, DigitalGlobe, GeoEye and 
RapidEye AG have developed specialized satellites for high-resolution imaging 
of the Earth’s surface.
Remote sensing in agriculture began in the 1930s following the camera and 
film technology advances developed during world war I. Agricultural applica-
tions quickly became of interest as a possible method to monitor and quantify 
crop production and crop health with the application of colour infrared (CIR) 
and later the near-infrared (NIR) technology. At this time, a focus of much 
research was on the ability to discriminate one crop from another based on 
reflectance.
Examples of this research effort are the Large Area Crop Inventory Experiment 
(LACIE), Agriculture and Resources Inventory Surveys through Aerospace 
Remote Sensing (AgRISTARS) and Crop Identification Technology Assessment 
for Remote Sensing (CITARS) programme of field experiments (Bauer, 1985). A 
particular project of interest in the USA included the Corn Blight watch (CBw) 
experiment in 1971 (Bauer, 1985), which used an aircraft-mounted multispec-
tral sensor using 12 individual spectral wavelength band sensors between 400 
and 1,000 nm to track a crop disease. This project was the first evidence that 
the presence and progression of an agricultural crop disease could be moni-
tored using aerial sensor data. Following this pioneering work, other projects 
were initiated that focused on specific characteristics, such as soil reflectance and 
geologic components.
From a traditional perspective, remote sensing is viewed by many as simply a 
tool for displaying satellite and aircraft data as imagery. In fact, on the contrary, 
remote sensing and related technology have continued to advance beyond just 
satellite and aerial imagery to additional and more user-friendly tools, such as 
handheld and vehicle-mounted chlorophyll greenness meters and plant thermal 
scanning sensors. The use of the range of specific wavelengths in the visible, 
near-infrared and thermal spectra is a particularly striking development.
The first groups to use data generated by remote sensing extensively were 
those associated with land, atmosphere, ocean, communication, navigation 
and support systems. Today, there are very few groups and individuals who do 


---

Applications of remote sensing 85
not use remote sensing data in some way. Farmers are one of the many groups 
working in the earth and environmental sciences that use the data from remote 
sensing. Crop consultants and agronomists that have expertise in remote sensing 
technology usually assist them. The objectives are to increase efficiency in the 
use of labour and other inputs such as fertilizers and water to optimize produc-
tion costs, scout fields for disease and pest outbreaks, and to manage overall 
production operations better.
Remote sensing is commonly discussed in terms of four types of resolution. 
These include spatial, spectral, temporal and radiometric resolution. Spatial 
resolution refers to the image pixel size in terms of the ground surface it repre-
sents and is usually referred to in terms of metres. Radiometric resolution is the 
measure of the emitted energy that the sensor can detect or the sensitivity of 
the radiation measurements. Radiometric resolution is affected by the size of 
the spatial resolution and has an inverse relationship with the spatial resolution. 
Spectral resolution is the width of the wavebands that the sensor is designed to 
detect or the ability to discriminate fine spectral differences and is measured in 
nanometres (nm). Trade-offs must be made between spatial, spectral and radio-
metric resolutions as each one affects the others in its ability to discriminate 
fine measurements. The fourth is temporal resolution, which is the frequency of 
measurements or overpasses by the sensor or scanner.
The use of multispectral or hyperspectral satellite and aerial imagery has 
proved to be of great benefit to PA because it records many spectral wavelengths 
ranging from the visible (350 to 700 nm), to the near infrared (NIR) (700 to 
1,000 nm) and to the short-wave infrared (SwIR) (1,000 to 2,500 nm) reflec-
tance (Figure 5.2). with remote sensing, conditions in an entire field can be 
observed and recorded quickly using imagery and the data are available for later 
analysis at relatively little cost. The spatial and temporal variation in landscape, 
soil and crops can be assessed instantly and over large scales to allow for analysis 
and corrective measures to be applied in seemingly real time.
Introduction to vegetation and soil indices
The use of remote sensing, beyond just visual observation, requires processes 
that record and analyse data in a systematic framework. This is typically done 
with the assistance of computers and software, as the computations can be 
complicated and lengthy without such tools. The processed data can then be 
applied to relatively simple tasks, such as applications and monitoring activities 
of precision agriculture, and to more complicated decision-making processes 
such as controlling variable-rate fertilizer applications or seeding rates. Early 
applications of remote sensing to PA involved the use of imagery to monitor 
vegetation development, plant stress levels and irrigation water management. 
The recording of these data is based on variation in colour intensity, texture and 
patterns.
Since the advent of digital image data, scientists have worked to extract 
vegetation and other Earth surface information from remotely sensed data by 
analysing the reflectance digital numbers. Much of this effort has been applied 


---

86 Carter and Young
to developing vegetation indices that help to detect changes in vegetation over 
time. Jensen (2005) defined these as dimensionless, radiometric measures that 
function as indicators of relative abundance and activity of green vegetation, 
often including leaf-area index, percentage green cover, chlorophyll content, 
green biomass and absorbed photosynthetically active radiation. There are many 
(more than 20) indices in use today and a select few are listed in Table 5.1.
Running et al. (1994) and Huete and Justice (1999) stated that a vegetation 
index should maximize sensitivity to plant biophysical parameters, normalize 
or model external effects (such as sun angle), normalize internal effects (canopy 
background) and be coupled to some specific measurable biophysical param-
eter such as biomass as part of the validation effort and quality control. Indices 
are categorized as simple ratio and orthogonal transformations and were devel-
oped to reduce ‘noise’ from the data, introduce corrections for atmosphere and 
normalize results.
Through the development of indices and ratios such as the vegetation index 
(VI), normalized difference vegetation index (NDVI), enhanced vegetation 
index (EVI), greenness vegetation index (GVI) and the soil-adjusted vegetation 
index (SAVI), it is now possible to compare and treat separate areas within fields 
quantitatively.
with the aid of stereo-plotters and more recently GPS, photographs and 
digital imagery of an area can be measured and boundaries defined for a wide 
range of landscapes. For agriculture, many applications have been developed 
400
600
800
1000 1200
1
0.9
0.8
0.7
0.6
0.5
0.4
0.3
0.2
0.1
0
Reﬂectance
Wavelength (nm)
1400 1600 1800 2000 2200 2400
Pinto beans
Alfalfa
Wheat stubble
Grass
Potatoes
Direct
Corn
Soya beans
Healthy sugar beets
Sunﬂowers
Figure 5.2 Remote sensing data showing the range of the visible and near-infrared 
electromagnetic energy curves for different agricultural crops. © NASA, 
USA.


---

Applications of remote sensing 87
that include variable-rate seeding and fertilizer applications, crop yield mapping, 
weed mapping and management, historical mapping (e.g. former fence lines, 
building sites and roadways), soil-management zones and insurance assessments 
of crop damage.
Types of remote sensing systems
Remote sensing systems can be grouped into two types, either passive or active, 
based on the energy source. Passive remote sensing systems do not have their 
own light energy source; they detect naturally occurring energy radiation that 
is reflected and or emitted from the target surface. Examples of passive sensor 
types (Table 5.2) range from cameras that take simple pictures to the more 
complicated hyperspectral sensors or thermal image scanner that can detect heat.
Passive systems can sense low-level microwave radiation given off by all objects 
in the natural environment. For all reflected energy, this can take place only 
during the time when the sun is illuminating the Earth. Only thermal energy 
available from the sun and naturally emitting surfaces (thermal infrared) can be 
detected by day or night, as long as there are sufficient amounts of energy to be 
detected. Some well-known examples of satellite systems that have operated for 
a considerable time are Landsat and SPOT.
An active remote sensing system provides its own source of energy. It is a 
system that measures the energy emanating from the target from which a signal 
was directed and then reflected back to the sensor. Active sensors then transmit 
Table 5.1 List of basic vegetation indices for the study of vegetation ground cover
Index
Equation
Applications
Vegetation index 
(VI)
NIR / RED
Healthy plants, 
amount of green 
biomass and 
chlorophyll content
Greenness 
vegetation index
(GVI)
− (0.2848*BLUE) − (0.2435*GREEN) 
− (0.5436*RED) + (0.7243*NIR) + 
(0.0840*Mid IR) − (0.1800*Mid IR)
For making greater 
distinctions between 
vegetation
Normalized 
difference 
vegetation index 
(NDVI)
(NIR − RED) / (NIR + RED)
Most commonly 
used ratio, used for 
detection of plant 
chlorophyll content, 
amount of green 
biomass
Green normalized 
difference 
vegetation index 
(GNDVI)
(NIR − GREEN) / (NIR + GREEN)
Predictor of forage 
biomass and or 
forage N uptake
Soil-adjusted 
vegetation index 
(SAVI)
(NIR − RED) (1 + L) / (NIR + RED + 
L), where L is correction factor from 0 
to 1, usually 0.5
Reduce the effect 
of soil background 
reflectance


---

88 Carter and Young
short bursts or ‘pulses’ of electromagnetic energy in the direction of the target 
and record the origin and strength of the backscatter received from objects 
within the system’s field of view. For example, the Radarsat-1 synthetic aperture 
radar (SAR) system has an antenna that beams pulses of electromagnetic energy 
toward its target. A major advantage of active sensors is their ability to obtain 
measurements at any time, regardless of the time of day, season or amount of 
natural illumination (e.g. cloud cover).
Active sensors can be used for examining wavelengths that are not sufficiently 
provided by the sun, such as microwave, or to control better the way that a target 
is illuminated. A disadvantage of these systems is that they require a significant 
amount of energy to reflect adequate levels for measurement. Examples of other 
active sensors (Table 5.3) are the laser fluorosensor and SAR. Finally, the use of 
radar or LiDAR is becoming increasingly popular for a range of applications, 
including measurements of topography, plant canopy architecture and similar 
geographical categories.
In a brief review of the current literature, active systems used for plant canopy 
measurements range from maize and wheat to higher-value crops, such as sugar 
beet and broccoli. Several active systems are available and can be purchased 
as complete packages or individual original equipment manufacturer (OEM) 
components that require assembly by the user. Some systems are robust and can 
make very precise measurements, whereas others need further refining. The cost 
of a commercial system varies depending on features selected, intended applica-
tion and complexity of design.
Table 5.2 NASA Earth Observatory (2011) list of passive sensors
Sensor type
Description
Radiometer
Measures the intensity of electromagnetic radiation in a 
band of wavelengths in the spectrum; identified by the 
portion of the spectrum covered (e.g. visible, infrared 
or microwave).
Imaging radiometer
Radiometer with mechanical or electronic scanning 
capabilities to provide a two-dimensional array of pixels 
from which an image may be produced.
Spectrometer
Detects, measures and analyses the spectral content 
of the incident electromagnetic radiation and uses 
gratings or prisms to disperse the radiation for spectral 
discrimination.
Spectroradiometer
Measures the intensity of radiation in multiple 
wavelength bands (i.e. multispectral and hyperspectral) 
and is designed for the remote sensing of specific 
properties (e.g. sea surface temperature, cloud 
characteristics, ocean colour, vegetation, trace chemical 
species in the atmosphere, and so on).


---

Applications of remote sensing 89
Precision agriculture: applications of remote sensing
Since the early development of remote sensing technology, there have been 
many applications for agriculture. Some have proved to be effective, whereas 
others have failed to succeed in assisting farmers to solve problems and make 
management decisions. Historically, remote sensing images generated for crop-
ping systems were often used as a visual tool and were not related to real-time 
field observations or locations. The field location of the area in question often 
involved a certain amount of guesswork at best. In these early applications, 
a more accurate use of the images was achieved by processing or ‘digitizing’ 
the data, which allowed close measurement at a discrete location for an item 
of interest. Digitizing was not an easy task and required considerable equip-
ment, expertise and time. Later, the development of GPS made the use of image 
data easier and reduced the need for specialized equipment and highly trained 
personnel. The application of GPS to remote sensing significantly improved the 
usability of data and the technology.
Johannsen and Carter (2000) identified areas of potential applications 
of remote sensing for commercial farming. Some of the topics include crop 
inventory and yield prediction, crop stress, crop injury detection, vegetation 
change and mapping soil properties. Soil investigations, surveys and mapping 
can use remotely sensed images. They include three different approaches: the 
effects of soil properties on reflectance or image response, the influence of soil 
surface conditions on the response and the use of imagery for mapping soil 
patterns. Management zones can be derived as they can define logical bounda-
ries for farming activities (see Chapter 8 of this book). The USDA’s National 
Table 5.3 NASA Earth Observatory (2011) list of active sensors
Sensor type
Description
Radar (radio detection 
and ranging)
Transmitter operating at either radio or microwave 
frequencies with emitter and receiver that measures 
time of arrival of reflected radiation from distant 
objects. Distance to object determined based on speed 
of light. 
Scatterometer 
High frequency microwave radar designed specifically 
to measure backscattered radiation (e.g. maps of 
surface wind speed and direction over ocean surfaces). 
LiDAR (light detection 
and ranging)
Transmission of a light pulse or laser (light 
amplification by stimulated emission of radiation) 
to a receiver with sensitive detectors to measure the 
reflected light. Speed of light used to calculate the 
distance travelled and common for atmospheric 
profiles of aerosols, clouds and other constituents of 
the atmosphere. 
Laser altimeter 
Used by LiDAR to measure height of instrument 
platform above a surface; common for determining 
topography of many natural and man-made surfaces 


---

90 Carter and Young
Agricultural Statistical Service (NASS) and the Foreign Agricultural Service 
(FAS) explored the use of remote sensing images for crop identification, inven-
tory of planted crops and inventory of potential harvest quantities (wade et al., 
1994). Current crop inventories are based on image vegetation indices such as 
NDVI. Crop stress or injury, a condition within the crop field that is different 
from what was planned, might include water stress, hail, chemical damage, weed 
patches, diseases and nutrient deficiencies. Imagery has been used to determine 
the extent of the damage for insurance assessment purposes.
For most agriculturally based groups and even individual growers, certain 
remote sensing applications have become well used, whereas others have yet to 
be widely adopted. This is probably due to the acceptance or understanding of 
the technology, how difficult it is to incorporate into current equipment and 
farming activities and the availability of commercial vendor-trained personnel. 
To be widely adopted, the technology needs to be financially feasible, simple to 
incorporate, easy to operate and supported by trained service technicians who 
can resolve issues arising during operation.
Recently, many remote sensing applications have been used to map certain 
aspects of a field (e.g. drainage-tile lines, historical fence lines and building loca-
tions, rock outcrops and weed patches) and in some cases to make assessments for 
regulatory management of government programmes (Johannsen et al., 1999). 
As an example, farmers report the number of planted or seeded hectares in a field 
to the farm programme agency. The area reported can be verified with the aid 
of the aerial or satellite image using computer software such as ArcGIS. Specific 
applications of remote sensing to agricultural cropping systems include detailed 
soil mapping and crop scouting, variable-rate applications (seed and fertilizer), 
precision application of crop protection products, weed mapping, crop disease 
tracking and treatment, and crop insurance injury assessments.
In Columbia County, washington, USA, a dryland wheat farmer who is also 
a pilot (Carter, pers. comm.) uses remote sensing (digital camera) to photograph 
many of the farm’s fields each year to help develop farm management plans for 
the coming year. He sometimes assists his neighbours by recording aerial images 
and providing some interpretation for them. He uses data to track many aspects 
of his and his neighbours’ cropping system, such as expanding or contracting 
weed patches, outbreaks or ‘hot spots’ of crop diseases such as wheat stripe rust, 
changing soil conditions for variable-rate nitrogen applications, directed soil 
sampling and planning for other miscellaneous activities (e.g. on-farm research 
plot locations). His efforts have had a direct impact on the improved manage-
ment of over 10,000 ha in the Palouse region, which is known for its high risk of 
soil erosion and intensive wheat production.
Soil sampling by management zones
Following the adoption of GPS, soil sampling on a grid became popular, but the 
ability to aggregate samples based on common soil properties was still lacking. A 
more thorough assessment of field variability through the application of remote 
sensing imagery has led to targeted or zone sampling based on soil and vegetation 


---

Applications of remote sensing 91
spectral and spatial properties within the field (Mallarino and wittry, 2001). 
The process of developing zones may incorporate other technologies such as the 
use of field equipment (electromagnetic sensors and other instrumentation – see 
Chapter 8 of this book) for real-time identification of fertility, wet and dry areas 
and soil types such as sand and clay. The integration of data through the seam-
less, on-the-go assessment and recording process of the newest farm implements 
has vastly improved management capabilities of growers. Further information 
related to these sensors and PA applications can be found in Chapter 6 of this 
book. The combination of these data with remote sensing can provide a better 
directed system of sampling the soil based on production capability zones in a 
field. This has led to more efficient use of time and resources (Mallarino and 
wittry, 2001) and is likely to make crop production more sustainable. The soil 
sampler (agronomist or grower) can reduce the number of samples and the time 
to collect them.
Variable-rate applications
The collection of site-specific data in real time has created a distinct advan-
tage that has allowed growers to respond to crop needs and design dynamic 
management strategies. Previously, the broad (and sometimes excessive) applica-
tion of inputs (e.g. pesticides and fertilizers) limited management opportunities. 
The extra inputs added to crop production not only reduce profitability, but 
the sustainability of an agroecosystem. In particular, variable-rate application 
technology (Figure 5.3) provides growers with an alternative to make real-time 
decisions in their management operations. Variable-rate applications can be used 
for seeding, fertilizer applications and weed control. The strategy is to maximize 
the effectiveness and efficiency of inputs based on characteristics of specific and 
DGPS
antenna
Controller
Display and
processor
Variable-rate application
Yield and soil data
Variable-rate drive
Reference books
Farm records
Data card or
wireless transfer
Central map generation
Figure 5.3 Example of how image data are used in a system for variable-rate applica-
tion. © Paul G. Carter.


---

92 Carter and Young
discrete locations in the field. For example, in areas of low capability, fewer seeds 
and fertilizer are applied, whereas in areas of greater potential farmers apply 
more seed and fertilizer to maximize production.
Variable-rate application is the practice of responding to crop needs based on 
field conditions. Fields that have been remotely sensed and the yield mapped 
with NIR will have fewer uncertainties and consequently a grower can make 
informed decisions allowing more planning and a better response to produc-
tion capability. In addition, growers can implement new approaches, such as 
variable-rate technology, without disrupting their entire system. when variable-
rate application is combined with existing technology and remotely sensed field 
information, the efficiency and sustainability of today’s farm is significantly 
improved and the load on the environment is reduced.
Scouting agricultural fields
Specific applications of remote sensing, either passive or active, to agriculture 
have been increasingly common over the past decade. The ability to scout and 
map fields with handheld or tractor- (or other equipment) mounted units or 
using satellite and aircraft imagery has significantly advanced the utility of the 
technology and the management of time spent in the field. Previously, farmers 
or consultants walked fields recording data on paper notepads. Although this is 
still done, more frequently growers are doing several activities simultaneously 
from either the cab of a combine or tractor or while driving an all-terrain vehicle 
(ATV) to a field edge and recording or downloading field data from automated 
devices that can track conditions such as soil moisture, plant nutrient stresses 
and pest thresholds.
Current field crop scouting includes the use of remote sensing image data, 
made possible by the combination of GPS technology and small handheld elec-
tronic devices, such as personal digital assistants (PDAs). For the field scout, the 
ability to have a geo-referenced digital image uploaded to a PDA with GPS capa-
bilities and the necessary software is greatly advancing how they work within 
various spatial and temporal scales. This technology allows the agronomist 
or field scout to identify anomalies within an image and then be able to walk 
directly to that anomaly within the field. Prior to this modern advancement, field 
scouting was conducted by walking in a designated pattern to identify abnormal 
crop conditions. The inadequacy of this earlier approach is the inability to view 
the entire field and hence miss certain anomalies or crop conditions.
The current remote sensing technologies that are allowing growers to direct 
scouting efforts in their fields are also making it possible to develop application 
maps. By annotating field observations on a remote sensing image, an applica-
tion map can be generated for the precise use of fertilizers, herbicides, fungi-
cides or other management tools. The geo-referenced map can be uploaded to 
application equipment that treats only marked areas and leaves the other areas 
untreated.
Other available technology can classify images (using computer software) into 
zones based on the levels of NDVI reflectance (see Chapter 8). These maps can 


---

Applications of remote sensing 93
then be used to apply treatments to protect and increase production efficiently in 
cropping systems. Yang and Anderson (1996) used remote sensing to determine 
vegetation responses and to help define management zones in an agricultural 
field. The management zones were also used as an aid to soil sampling (directed 
soil sampling) as well as to define field boundaries.
Disease management
In cropping systems, disease from insects, pathogens and other infectious 
organisms can become a serious problem. In some cases, disease development 
on crop plants occurs rapidly and results in entire fields incurring injury to 
various degrees. For example, navy beans often develop white mould during 
critical periods of the season and, therefore, are typically sprayed with fungi-
cides as a routine practice. when remote sensing is used, areas of high NDVI 
reflectance from the bean canopy correlate with greater biomass accumulation, 
which is a preferred location for moulds and other fungi to become established. 
Case study (1) below describes how a grower can evaluate the crop condition at 
a specific growth stage with an NDVI map of the field and apply fungicides on 
only those areas that have a high risk of infection.
It has been reported that fungicide applications in many cropping systems have 
been reduced by more than 20 per cent using remote sensing imagery. This is 
often the case for fields of winter wheat that are susceptible to stripe rust fungus 
in the Pacific Northwest region of the USA (Carter, pers. obs.). By inspecting 
anomalies in remotely sensed imagery, locations of rust can be identified within 
certain fields and then targeted for application. This process of analysis, identifi-
cation and targeted treatment can result in a significant reduction in the amount 
of overall area that receives treatment, reducing costs and total volume of fungi-
cide applied. Reduced chemical applications mean less material that the envi-
ronment (plants and soils) must degrade to neutralize their impact on natural 
systems. The environment is a constantly changing state of everything living and 
dead, and these chemicals may have some adverse long-term effects. The benefits 
of targeted applications are both economic and environmental.
In high-value crops (e.g. broccoli, strawberries and parsley), growers use 
imagery data to determine when to apply materials to protect their crops. The 
practice of making applications at discrete temporal and spatial scales allows for 
real-time response, reduction in inputs and maximizing an ‘as needed’ basis for 
operations.
Estimating crop yield
A significant application of remote sensing in agricultural systems is for the 
prediction and measurement of crop production. Yield measurements are essen-
tial in the process of sound management decisions and it is beneficial to analyse 
multiple years of data to reduce the effects of non-management influences. 
In fields where airborne imagery is available, crop assessments are made with 
NIR reflectance, which can then be correlated to biomass for estimating yields 


---

94 Carter and Young
(Doraiswamy et al., 2003). Although some ground-truth scouting is required to 
verify yield estimates, this has been developed into a real-time application, which 
has been used for many years in the most progressive farming operations. It is 
rising in popularity as a result of the ease and accuracy of estimating crop yields 
over a broad area that it brings.
The USDA’s National Agricultural Statistics Service (NASS) and the Foreign 
Agricultural Service (FAS) have explored the use of remotely sensed images for 
crop identification and inventory of areas planted and estimation of potential 
harvest yields (wade et al., 1994). To be able to ascertain the potential produc-
tion for food grains for given areas provides the opportunity to meet the needs 
of the population more readily through transportation from areas of excess 
supply to areas of great need. For grain crops, images near the time of flowering 
(e.g. flag leaf emergence in wheat) are optimal for yield forecasting, whereas 
later stages of vegetative biomass development are difficult to decipher from the 
inflorescence. For other plants, such as soya beans, more accurate yield predic-
tions may be obtained later in the growing season because of easily recognizable 
vegetative development that contributes to biomass for estimating yield.
Current methods of yield prediction are based on vegetation indices such as 
the NDVI. These indices combine image information from near-infrared and 
visible red bands into ratios that normalize or create a uniform measure of field 
variability. At the scale of farm and field, remotely sensed images subjected to 
NDVI analysis have been used to estimate yield variation prior to harvest. when 
compared to actual measurements, estimated yield maps are quite accurate.
Case studies: farming for sustainability and 
environmental benefit
Case study 1. Reduced fungicide application to crops
The use of Landsat satellite imagery for the application of fungicides to 
control white mould in navy beans reduced the area of fungicide application 
by 30 per cent. Navy bean plants are at risk of a condition called white mould 
when the biomass is greatest. Areas of less biomass or smaller plant popula-
tions are much less likely to develop this condition. By using the remote sensing 
image data (Figure 5.4a) and developing an NDVI of the field, the areas lacking 
sufficient biomass to sustain the crop infection were verified using ground inves-
tigations. The NDVI of the field provided the tool to develop a variable-rate 
application map (Figure 5.4b). This map provided a ‘spray/no spray’ indication 
that could be loaded into the spray computer to control when to turn nozzles 
on and off. This provided a saving of 30 per cent of chemical cost (US$972) and 
reduced the chemical load to the environment.
Case study 2. Assessing water damage of a sunflower crop
weather is one of the greatest concerns in relation to crop damage for farmers, 
for example hail, flood, drought and wind. water damage is one of the leading 


---

Applications of remote sensing 95
causes of crop production losses. Insurance companies in the past often assessed 
the loss to the entire field even though the damage was variable. Remote sensing 
imagery was used on fields of sunflowers to determine the extent of water damage 
resulting from heavy rainfall in a Minnesota (USA) field. Based on the NDVI 
of the biomass for five fields, it was determined that 8 per cent of the fields were 
drowned out (total loss), 9 per cent heavily damaged and 17 per cent moderately 
damaged. Figure 5.5 provides an example of one of the observed fields. The 
NDVI image was classified into four zones (levels of vegetation biomass) and 
labelled as drowned out, low vegetation, medium vegetation and high vegetation 
or no damage. The remainder of the fields in the area were considered undam-
aged and not reported in the totals. By using the imagery, it was possible to 
assess the damage completely. Payments could be assigned more accurately based 
on zones of damage.
Case study 3. Chemical off-target application damage to a sugar 
beet crop
Crop desiccants are often used for certain crops to reduce the time interval 
until harvest and the impact of weeds at harvest time. Applications are normally 
applied by aircraft as ground-based equipment cannot be used in the standing 
crop. A crop desiccant was used on a potato field and applied by a fixed-wing 
aeroplane. The weather conditions seemed favourable, but drift caused the chem-
ical to damage a neighbouring sugar beet crop. Although the field appeared to 
sustain considerable damage, it was determined, on the basis of visual inspection 
guided by image NDVI analysis, that 31 per cent of the field received more than 
50 per cent damage but that the remainder of the crop was unaffected. The insur-
ance company settled the payment claim to the satisfaction of all involved based 
upon the image analysis. This could have been an expensive settlement had it 
gone to litigation. Neighbours were happy and no additional costs were incurred.
Figure 5.4 Landsat image data (NIR) providing vegetation reflectance (a) and a 
classified image of the reflectance with thresholds for spray/no spray 
decision-making (b). © Paul G. Carter.
(a)
(b)


---

96 Carter and Young
Case study 4. Management of weeds in crop or fallow fields
Prior to chemical weed-control methods, entire crop and fallow fields were tilled 
or cultivated several times a year to control or manage weeds. with the advent 
of chemical weed controls, the use of tillage equipment was reduced but appli-
cations of chemicals replaced them. Both methods are detrimental to the soil, 
crop and environment, but the newer tools helped farmers to be more efficient 
and therefore sustainable at least for the short term. By including remote sensing 
technologies weed patches can be mapped and targeted, so reducing the chem-
ical applications. Scientists have documented that weed patches are fairly stable 
over time and space (Izquierdo et al., 2009), allowing for targeted management.
Remote sensing imagery was used to map the weed patches and target chem-
ical applications of a 67-ha wheat field. Since it has been determined that weed 
patches are stable over time, an application map was developed for spraying and 
managing the weeds. This application map reduced the total amount of the 
field where chemicals were applied. As a result, 35 per cent of the field was 
Drowned out (0.0 ac.)
Low (2.7 ac.)
Medium (13.0 ac.)
High (174.7 ac.)
Figure 5.5 Landsat NIR image data of one field classified into four zones of vegeta-
tion for water damage assessment. The categories of drowned out, low, 
medium and high refer to the vegetation biomass of the classified NDVI 
image. © Paul G. Carter.


---

Applications of remote sensing 97
not sprayed, thereby reducing the amount of chemical applied by 35 per cent 
with a saving of US$685 in chemical costs as well as reducing effects on the 
environment. Although this method did not control all of the weeds present, it 
was determined that what remained did not contribute to any yield losses. The 
‘escapes’ were noted and added to the maps for the following year’s application 
plan. This is not only good for the environment but also the economics of the 
farm by reducing costs. By using remote sensing imagery, farming and the envi-
ronment can be more sustainable.
Summary and conclusions
Precision farming technology is a tremendous tool for increasing production 
efficiencies, increasing input return on investment (ROI), providing overall 
economic sustainability for continued food production and contributing to 
environmental stability. Many farmers and landowners have long tried to be 
good stewards of the land, concerned about conservation and sustainability, but 
also understanding the need to be economically sound for continued produc-
tion. They have adopted soil-stewardship principles and devices as new tools and 
concepts have been developed and advanced, respectively. Unfortunately, the 
success of producing an abundant supply of food using some of these methods 
has come at a cost of increased risk to the environment. Nevertheless, producers 
continue to learn and adopt new methods in an effort to increase production to 
sustain a rapidly growing population, while reducing risk to and protecting our 
precious environment.
Technology has made sustainable crop production more of a reality, but we are 
not there yet. Being able to make targeted applications in response to crop needs 
reduces waste and allows cropping systems to move closer to individual plant 
management. Managing at the plant scale could be the way to higher yields, 
greater returns and less error in application timing and rates. Nevertheless, new 
technology has a price, both in the purchase cost of technology and in time 
investment for technology education. The critical challenge for the industry is the 
adoption of new, untested technology while continuing to increase production.
with new technology there is a requirement for some type of support to make 
sure its operation and performance are up to the standard. The bottleneck in 
advancing technology in cropping systems is user familiarity of capabilities, under-
standing operational principles, integration of dissimilar hardware and software 
systems and multiple data-layer management. Growers have a responsibility to 
learn how to use advanced technology and understand the application and value 
of the data. A whole new field of opportunity exists for the technology-aware 
crop consultant or equipment provider who can operate (or program) computers, 
provide information technology support and integrate technology systems, while 
understanding crop growth and development (agronomic principles). This is the 
next generation of cropping systems and managers of these cropping systems.
In an effort to feed and clothe a projected 9–12 billion people by 2050, adop-
tion of precision technology in farming systems and crop management methods 
will need to continue. Newer and better production systems that are reliable, 


---

98 Carter and Young
easily integrated and incorporate multiple data layers will be a critical component 
in achieving an abundant and safe supply of food for future generations.
References
Bauer, M. E. (1985) ‘Spectral inputs to crop identification and condition assess-
ment’, Proceedings of IEEE, 73, 1071–85.
Cracknell, A. P. and Hayes, L. w. B. (2007) Introduction to Remote Sensing, New 
York: Taylor & Francis.
Doraiswamy, P. C., Moulin, S., Cook, P. w. and Stern, A. (2003) ‘Crop yield assess-
ment from remote sensing’, Photogrammetric Engineering and Remote Sensing, 
69, 665–74.
Huete, A. and Justice, C. (1999) MODIS Vegetation Index (MOD 13) Algorithm 
Theoretical Basis Document, Greenbelt, MD: NASA Godard Space Flight Center. 
Available online at <http://modis.gsfc.nasa.gov/data/dataprod/dataproducts.
php?MOD_NUMBER=13> (accessed January 2013). 
Izquierdo, J., Blanco-Moreno, J. M. Chamorro, L., Recasens, J. and Sans, F. X. 
(2009) ‘Spatial distribution and temporal stability of Prostrate Knotweed 
(Polygonum aviculare) and Corn Poppy (Papaver rhoeas) seed bank in a cereal 
field’, Weed Science, 57, 505–11.
Jensen, J. R. (2005) Introductory Digital Image Processing, 3rd edn, Upper Saddle 
River, NJ: Prentice-Hall.
Johannsen, C. J. and Carter, P. G. (2000) ‘Remote sensing in agriculture’, in 
Precision Farming Profitability, west Lafayette, IN: Purdue University, 
pp. 82–7. Available online at <http://www.agriculture.purdue.edu/ssmc/
PPBookunprotected/precision_farming2.htm> (accessed January 2013).
Johannsen, C. J., Carter, P. G., Morris, D. K., Erickson, B. J. and Ross, K. (1999) 
Potential Applications of Remote Sensing, Site Specific Management Guidelines 
SSMG-22, Norcross, GA: International Plant Nutrition Institute.
Lillesand, T. M. and Keifer, R. w. (eds) (1994) Remote Sensing and Image 
Interpretation, 3rd edn, New York: John wiley & Sons, Inc.
Mallarino, A. P. and wittry, D. (2001) Management Zones Soil Sampling: A Better 
Alternative to Grid Soil Type Sampling?, Extension Bulletin, Ames, IA: Iowa State 
University. Available online at <http://www.agronext.iastate.edu/soilfertility/
info/ICM_2001_zoneSampling_Publ.pdf> (accessed May 2013).
NASA Earth Observatory (2011) ‘Remote sensing’. Available online at <http://
earthobservatory.nasa.gov/Features/RemoteSensing/remote_08.php> (accessed 
September, 2011).
Running, S. w., Justice, C. O., Solomonson, V., Hall, D., Barker, J., Kaufman, Y. J., 
Strahler, A. H., Huete, A. R., Muller, J. P., Vanderbilt, V., wan, z. M., Teillet P. and 
Carneggie, D. (1994) ‘Terrestrial remote sensing science and algorithms planned 
for EOS/MODIS’, International Journal of Remote Sensing, 15, 3587–620.
wade, G., Mueller, R., Cook, P. and Doraiswamy, P. (1994) ‘AVHRR map prod-
ucts for crop condition assessment: a geographic information system approach’, 
Photogrammetric Engineering and Remote Sensing, 60, 1145–50.
Yang, C. and Anderson, G. L. (1996) ‘Determining within-field management zones 
for grain sorghum using aerial videography’, in Proceedings of the 26th Symposium 
on Remote Sensing of Environment, 25–29 March 1996, Vancouver, BC, Canada, 
Kanata, ON, Canada: Canadian Aeronautic and Space Institute, pp. 606–11.


---

6 Proximal soil sensing
Raphael A. Viscarra Rossel and 
Viacheslav I. Adamchuk
Introduction
Precision agriculture (PA) needs detailed information on the spatial variation of 
soil properties to achieve its goals of economic and environmental sustainability. 
To characterize soil spatial variation, many soil samples at fine spatial resolu-
tions need to be collected and analysed. The spatial resolution might need to be 
closer to that of data collected with yield monitors. Conventional soil sampling 
is usually sparse; farmers often take only one sample per hectare. The sampling 
is generally based on a grid or some type of random sampling, but it often does 
not adequately represent the variation present in the field. Furthermore, samples 
have to be analysed at a later stage in a laboratory using conventional methods 
that are often slow and expensive. Proximal soil sensing (PSS) provides a prac-
tical solution to overcome these problems.
Proximal soil sensing refers to the use of field-based sensors to obtain 
signals from the soil when the sensor’s detector is in contact with or close to 
(within 2 m) the soil (Viscarra Rossel and McBratney, 1998; Viscarra Rossel et 
al., 2011). The sensors provide information on physical measures that can be 
related to the soil and its properties. This definition precludes remote sensing 
(see Chapter 5) and also laboratory measurements of soil properties on prepared 
samples with benchtop instruments. It is generally acknowledged, however, that 
the development of many proximal soil sensors starts in the laboratory, and that 
some (e.g. visible–near-infrared sensors) use calibrations derived from laboratory 
measurements. The rationale for using proximal soil sensors is that, although 
their results may not be as accurate as for conventional laboratory analysis per 
individual measurement, they facilitate the collection of soil data using cheaper, 
simpler and less labour-intensive techniques, which as an ensemble are very 
informative (Viscarra Rossel et al., 2011). Moreover, the measurements are made 
at field conditions, they are taken from the surface or within the soil profile and 
information is produced almost instantly. Therefore, PSS offers advantages that 
cannot be achieved by remote sensing or destructive sampling and laboratory 
analyses.
Proximal soil sensors are described by how they measure and operate, the 
source of their energy and the inference used in the measurement of the target 
soil property. Figure 6.1 summarizes the possibilities.


---

100 Viscarra Rossel and Adamchuk
For instance, a proximal soil sensor is said to be invasive if during measure-
ment there is sensor-to-soil contact, otherwise it is non-invasive. If measure-
ments are invasive then the sensors may be further described as in situ (i.e. the 
measurements are made within the soil) or ex situ (i.e. the measurements are 
made on excavated soil, e.g. measurements on soil cores). Proximal soil sensors 
may be described as being mobile, in which case they measure soil proper-
ties while moving or ‘on-the-go’ (Adamchuk et al., 2004a), or they may be 
stationary, whereby measurements are made in a fixed position and possibly at 
different depths. A proximal soil sensor that produces its own energy from an 
artificial source for its measurements is said to be active. It is passive if it uses 
naturally occurring radiation from the sun or earth. If the measurement of the 
target soil property is based on a physical process, then the proximal soil sensor 
is said to be direct, but when the measurement is of a proxy and inference is with 
a pedotransfer function, then the proximal soil sensor is indirect. For example, 
measurements with a resistivity proximal soil sensor that uses coulters inserted 
into the ground (e.g. VERIS, MUCEP, AARP) are invasive and in situ, the 
sensor uses an active source of energy, it has mobile operation and, depending 
on the soil property, inference might be either direct (e.g. electrical conduc-
tivity) or indirect (e.g. clay content). Measurements of an extracted soil core 
with a portable X-ray fluorescence proximal soil sensor might be, depending on 
the measurement setup, invasive and ex situ or non-invasive. The sensor uses an 
active source of energy, it has stationary operation and inference might be either 
direct or indirect. Measurements with a γ-radiometer are non-invasive, they use 
a passive source (naturally occurring radioisotopes of Cs, K, U, Th), operation is 
often mobile, although stationary measurements are also possible, and inference 
is mostly indirect.
The decision of where to measure using proximal soil sensors will depend on 
whether the proximal sensor is described as direct or indirect and stationary 
MEASUREMENT
 
ENERGY
 
OPERATION
 
INFERENCE
 
P R O X I M A L  S O I L  S E N S I N G 
non-invasive
invasive
ex situ 
in situ 
active 
passive 
mobile 
stationary 
indirect 
direct 
Figure 6.1 Categorization of proximal soil sensors. Proximal soil sensors may be 
described by their measurement as: invasive and in situ or ex situ, or 
non-invasive, their energy source as active or passive, their operation as 
stationary or mobile and their method for inferring soil properties as 
direct or indirect.
Source: from Viscarra Rossel et al., 2011.


---

Proximal soil sensing 101
or mobile. If the sensor measures the target soil property directly and at fixed 
locations, the sampling problem will be the same as conventional spatial soil 
sampling because it requires optimization of the geographical extent of the meas-
urements. If the sensor measurements are direct and are made with a mobile, 
on-the-go system, then the sampling problem might relate to the frequency (or 
resolution) of the measurements so as to optimize the amount of information 
collected. If the measurements are made indirectly, a calibration will need to 
be developed (using the sensor’s measurements and soil samples collected and 
analysed in the laboratory) to predict the target property from the sensor meas-
urements. In this case, a calibration sampling design that optimizes coverage of 
property (or feature) space will be required. Ideally, the sampling should also 
cover geographic space so that landscape position and other location-induced 
phenomena are included in the calibrations. De Gruijter et al. (2010) describe 
geographical and property space sampling with proximal soil sensors for fine-
resolution soil mapping, and Adamchuk et al. (2011a) compare designs for 
mobile PSS that consider geographic and property space, field boundaries and 
other transition zones.
In this chapter, we provide a description of technologies that might be used 
for PSS to aid precision agriculture and illustrate the use of several in two case 
studies.
Proximal soil sensors
Here we describe some of the currently available technologies for PSS and follow 
the framework that uses the electromagnetic (EM) spectrum (Figure 6.2) for 
doing so (Viscarra Rossel et al., 2011). The rationale for using the EM spectrum 
as the framework is that proximal soil sensors can measure the soil’s ability to 
accumulate and conduct electrical charge; to absorb, reflect, and or emit EM 
energy; to release ions and to resist mechanical distortion.
Gamma rays
Gamma rays contain a very large amount of energy and are the most penetrating 
radiation from natural or man-made sources. Gamma-ray spectrometers measure 
the distribution of the intensity of γ radiation versus the energy of each photon. 
The sensors may be either active or passive. Active γ-ray sensors use a radioactive 
source (e.g. 137Cs) to emit photons of energy that can then be detected using a 
γ-ray spectrometer. Passive γ-ray sensors measure the energy of photons emitted 
from naturally occurring radioactive isotopes of the element from which they 
originate. Passive γ-ray sensors have been used for mapping soil properties in PA 
(e.g. Viscarra Rossel et al., 2007).
Inelastic neutron scattering relies on the detection of γ-rays that are emitted 
following the capture and re-emission of fast neutrons as the sample is bombarded 
with neutrons from a pulsed neutron generator. The emitted γ-rays are charac-
teristic of the excited nuclide, and the γ-rays’ intensity is directly related to the 
elemental content of the sample. The detectors are the same as those used in 


---

102 Viscarra Rossel and Adamchuk
Figure 6.2 The electromagnetic (EM) spectrum.
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
LONDON: 
Ufefulnrfs 
Ufefulnrfs 
Ufefulnrfs 
Ufefulnrfs 


---

Proximal soil sensing 103
γ-ray spectroscopy. wielopolski et al. (2008) proposed it for the measurement of 
soil carbon and other elements.
X-rays
The two primary X-ray techniques for PSS are: X-ray fluorescence (XRF) and 
diffractometry (XRD). XRF relies on the fluorescence at specific energies of 
atoms that are excited when irradiated with X-rays. Detection of the specific 
fluorescent photons enables the qualitative and quantitative analysis of the 
elements in a sample. XRF spectroscopy has been used in the laboratory for 
many years and particularly for environmental analysis. XRD is a non-destruc-
tive technique used to acquire detailed information on the mineral composi-
tion of the soil. The use of portable XRD systems and research prototypes is 
starting to appear in the literature (Gianoncelli et al., 2008). Sarrazin et al. 
(2005) describe the development and testing of a portable combined XRD and 
XRF system that can be used in the field. There is potential for the use of 
these sensors in PA, for example to measure total elemental concentrations and 
mineralogy, which might then be used to derive pedotransfer functions to esti-
mate the nutrient status of soil.
Ultraviolet, visible and infrared spectra
Interest in the use of reflectance spectroscopy with ultraviolet, visible, near- 
and mid-infrared ranges to measure soil properties is widespread because the 
techniques are rapid, relatively inexpensive, need only a small amount of sample 
preparation, are non-destructive, require no hazardous chemicals and several 
soil properties can be measured from a single scan. The use of ultraviolet radia-
tion for PSS has not been reported, but it has been used in combination with 
visible or infrared spectra to estimate soil attributes. Ultraviolet and visible 
spectra have been used to characterize inorganic species, such as iron oxides 
(Schwertmann and Taylor, 1989). There is a vast amount of literature on the use 
of visible–near-infrared (vis–NIR) and mid-infrared (mid-IR) spectra for soil 
analysis (e.g. Stenberg et al., 2010) and, increasingly, on the use of these tech-
niques for PSS (e.g. Ben-Dor et al., 2008; Christy, 2008; Reeves et al., 2010; 
Viscarra Rossel et al., 2009; waiser et al., 2007). The mid-IR contains more 
information on soil mineral and organic composition than the vis–NIR, and its 
multivariate calibrations are generally more robust. The reason for this is that 
the fundamental molecular vibrations of soil components occur in the mid-IR, 
whereas only their overtones and combinations are detected in the NIR. Hence 
soil NIR spectra display fewer and much broader absorption features compared 
to mid-IR spectra.
Laser-induced breakdown spectroscopy (LIBS) uses an optically focused 
short-pulsed laser to heat the surface of the soil sample to the point of volatiliza-
tion and ablation. This results in the generation of a high-temperature plasma 
on the surface of the sample. The plasma forms over a limited area so that only 
a very small amount of sample is measured during each event. As it cools, the 


---

104 Viscarra Rossel and Adamchuk
excited atomic, ionic and molecular fragments produced in the plasma emit radi-
ation characteristic of the elemental composition within the volatilized material. 
A spectrometer capable of resolving spectra in the range 200–900 nm is used 
to detect the emitted radiation. LIBS has been used for elemental analysis in 
geochemical exploration (e.g. Mosier-Boss et al., 2002), for the analysis of soil 
carbon (e.g. Cremers et al., 2001) and of other elements (Hilbk-Kortenbruck et 
al., 2001).
Microwaves
Microwave sensors are more commonly used in remote sensing, but proximal 
sensors have been constructed for measuring soil water (e.g. whalley, 1991). 
These sensors measure either changes in the emissivity of the soil or changes in 
microwave attenuation caused by changes in water content. This dependence of 
the soil’s emissivity on its water content is due to the large contrast between the 
dielectric properties of free water (k′ = 80), dry soil (k′ = 2–5 depending on its 
bulk density) and air (k′ = 1). As the water content of a soil increases, its dielec-
tric constant (k′) and attenuation increase, and changes in soil emissivity are 
produced. Therefore, microwave sensors measure the thermal radiation emitted 
by the soil, which is generated within the volume of the soil and is dependent on 
the water content (i.e. dielectric properties) and temperature of the soil.
Radiowaves
There are a number of proximal soil sensors that use radiowaves. For instance, 
well-established methods such as time domain reflectometry (TDR) and 
frequency domain reflectometry (FDR) (capacitance or electrical impedance 
sensors) rely on the dielectric properties of soils, that is, their permittivity, to 
measure water content. Noborio (2001) provides a good overview of the use of 
TDR for the measurement of soil water content and electrical conductivity, while 
Dean et al. (1987) describe FDR methods. Liu et al. (1996), Andrade-Sanchez 
et al. (2007) and Adamchuk et al. (2009) evaluated a dielectric-based moisture 
sensor for PA by incorporating the sensor into a nylon block attached to an 
instrumented tine.
Nuclear magnetic resonance (NMR) was used by Paetzold et al. (1985) to 
measure soil water content with a tractor-mounted NMR instrument, which 
detected and measured the NMR signal from the hydrogen in water. The 
researchers were able to measure soil water content at depths of 38, 51 and 
63 mm. Their findings suggest that the NMR signal is a linear function of volu-
metric water content and is not affected by clay mineralogy, soil organic matter 
or texture.
Ground-penetrating radar (GPR) uses the transmission and reflection of high-
frequency (106–109 Hz) EM waves in the soil using transmitter and receiver 
antennae that can be moved across the soil surface. The primary control on the 
transmission and reflection of the EM energy is the dielectric constant. Because 
of the large contrast between the dielectric constants of water, air and minerals, 


---

Proximal soil sensing 105
GPR can be used to measure variations in soil water content (e.g. Lambot et al., 
2004). The GPR measurements are non-invasive and the sensors can measure 
soil water content of relatively large volumes of soil. The resolution of GPR 
images can be varied through the use of different antennae frequencies. Typically, 
higher frequencies increase the resolution at the expense of depth of penetration. 
Daniels et al. (1988) describe the fundamental principles of GPR. Knight (2001) 
provides an overview of GPR in environmental applications and Huisman et al. 
(2003) review its use for soil water determinations.
Electromagnetic induction (EMI) is a highly adaptable non-invasive tech-
nique that measures the apparent electrical conductivity of soil (ECa). The 
instruments commonly have a transmitter and a receiver. Using a varying 
magnetic field of relatively low frequency (kHz), the technique induces currents 
in the ground in a way that ensures their amplitude is linearly related to the 
conductivity of the soil. The magnitude of these currents is determined by 
measuring the magnetic field that they generate; McNeill (1980) provides a 
good account. EMI has been used extensively in mapping soil since De Jong 
et al. (1979) first reported it. It has been particularly useful for mapping saline 
soil (Rhoades, 1993) and for PA (Corwin and Lesch, 2003). Because most soil 
and rock minerals are very good insulators, the electrical conductivity sensed 
by an EMI unit is electrolytic and it takes place through the pore water system. 
Therefore, the shape, size and connectivity of the pore system; water content; 
concentration of dissolved electrolytes in the soil water; temperature and phase 
of the pore water; and amount and composition of colloids all contribute 
to the signal. while clay content, electrical conductivity of the soil solution 
and water content are often recognized as the controlling factors that must 
be accounted for when calibrating EMI measurements, it is not that simple. 
It is the pore system and its contents rather than the clay content per se that 
should be considered. The bulk density of the soil should also be considered 
because it determines total porosity. Clay soil in most cropping areas usually 
has a substantial cation exchange capacity, CEC, and cations in solution are in 
equilibrium with the charged clay surface – these cations also contribute to the 
electrolyte concentration. Finally, colloids – particularly those associated with 
organic matter – may also contribute to the measured conductivity.
Magnetic, gravity and seismic sensors
Magnetic sensors, or magnetometers, measure variations in the strength of the 
Earth’s magnetic field and the data reflect the spatial distribution of the gradient 
in the magnetic field near the surface. Magnetization of naturally occurring 
materials and rocks is determined by the quantity of magnetic minerals and by 
the strength and direction of the permanent magnetization carried by those 
minerals. Typically, magnetics has been used for the detection of geological 
bodies. However, there is increasing use of the technique for near-surface 
applications, for example, for mapping field drainage for hydrologic model-
ling (Rogers et al., 2005), to provide a better understanding of soil genesis and 
formation (Mathe and Leveque, 2003), to detect anthropogenic pollution of the 


---

106 Viscarra Rossel and Adamchuk
topsoil and for rapid identification and mapping of soil heavy metal contami-
nation (Jordanovaa et al., 2008). Similarly, there is good potential to use the 
technique in PA.
Gravity data can be collected using gravimeters (or gravitometers) and provide 
information on the local gravitational field. There are two types of gravimeter: 
relative and absolute. A relative gravimeter measures relative differences in the 
vertical component of the Earth’s gravitational field based on variations in 
the extension of an internal spring in the gravimeter. The technique has typi-
cally been used to determine the subsurface configuration of structural basins, 
aquifer thickness and geological composition. An absolute gravimeter measures 
the acceleration of free fall of a control mass. Absolute gravimetry can be used to 
measure mass water balances at regional or local scales (Nabighian et al., 2005).
Seismic reflection methods are sensitive to the speed of propagation of various 
kinds of elastic waves. The elastic properties and mass density of the medium in 
which the waves travel control the velocity of the waves and can be used to infer 
properties of the Earth’s subsurface. Reflection seismology is used in exploration 
for hydrocarbons, coal, ores, minerals and geothermal energy. It is also used for 
basic research into the nature and origin of rocks that make up the Earth’s crust, 
and can be used in near-surface applications for engineering, groundwater and 
environmental survey (Harry et al., 2005).
Electrical resistivity and induced polarization
Electrical resistivity (ER) can be used to determine the resistivity distribution of 
the measured soil volume. This can be done through either galvanic contact or 
capacitive coupling techniques. Galvanic contact-based measurements of ER usually 
require four electrodes: two to inject the current (current electrodes) and two to 
measure the resulting potential difference (potential electrodes). The ER of the soil 
is determined from this and measurements of the apparent electrical conductivity 
(ECa) are possible because resistivity is the reciprocal of conductivity. The soil prop-
erties that affect measurements of soil with EMI instruments also affect resistivity 
measurements. Samouëlian et al. (2005) review the use of ER in soil science.
Induced polarization (IP) is essentially an extension of the four-electrode 
resistivity technique. It operates by first injecting an electric current between a 
current electrode pair and the resulting voltage induced in the soil is measured 
between a potential electrode pair. However, IP captures both the charge loss 
(conduction) and the charge storage (polarization) characteristics of the soil.
Ion-sensitive electrodes (ISEs) and ion-sensitive field effect 
transistors (ISFETs)
Ion-sensitive electrodes (ISEs) are potentiometric sensors that use ion-selective 
membranes to measure the concentration of the target species. Ion-sensitive 
electrodes for measuring soil pH and many useful soil nutrients (nitrate, sodium, 
potassium, calcium) are commercially available and phosphate-selective elec-
trodes for soil phosphorus are also being developed (Kim et al., 2007).


---

Proximal soil sensing 107
Ion-sensitive field effect transistors (ISFETs) combine ISE technology with 
that of the field effect transistor (FET). Key advantages of pH ISFETs over 
standard glass pH electrodes are their small size, increased durability, fast 
response and the ability to mass produce them using microelectronic manu-
facturing techniques. They have been used for proximal sensing of soil pH 
(Viscarra Rossel and walter, 2004) and lime requirement (Viscarra Rossel et 
al., 2005). The ISFETs can be chemically modified by depositing membrane 
layers on the oxide surface of the FET to produce CHEMFETs selective for 
other ionic species. CHEMFETs selective for nitrate, calcium and potassium 
have been developed and evaluated for use in soil nutrient sensing (Artigas et al., 
2001; Birrell and Hummel, 2001).
Metal electrodes are also being explored for PSS applications to address a need 
for increased physical durability. Antimony electrodes are being researched as 
a durable alternative to glass electrodes in direct contact soil pH measurement 
(Adamchuk and Lund, 2008; Viscarra Rossel and McBratney, 1997). Kim et al. 
(2007) explored the use of cobalt rod-based ISEs for measuring soil phosphates.
Mechanical sensors
Another family of proximal soil sensors quantifies soil properties by measuring 
the mechanical interaction between the sensor and the soil (Hemmat and 
Adamchuk, 2008). Although there are no widely used commercial systems, a 
number of prototypes are being developed and include mechanical, acoustic and 
fluid permeability sensors.
Soil strength, or mechanical resistance to failure, has been widely used to 
estimate the degree of soil compaction. Soil compaction and soil strength can 
be measured using tine-based sensors (e.g. Hayhoe et al., 2002). A method 
to determine soil physical properties using specific draft measurements was 
proposed by van Bergeijk et al. (2001). Penetration resistance of soil is rela-
tively easy to measure and is governed by several soil properties, including shear 
strength, compressibility and friction between the soil and the metal. Numerous 
tip-based penetrometers have been developed including the standardized verti-
cally operating cone penetrometer and other single- and multiple-tip horizontal 
and vertical soil impedance sensors. while a vertically operated sensor provides 
the conventional means for measuring soil strength, horizontally operated tip-
based sensors have been used for mobile, on-the-go sensing.
Liu et al. (1993) tested an acoustic method for determining soil texture. A 
shank with a rough surface and hollow cavity was equipped with a microphone 
that recorded the sound produced through the interaction of soil and shank. The 
frequency of the resulting sound was used to distinguish different types of soil. In a 
system developed by Tekeste et al. (2002), sound waves were used to detect compac-
tion layers. A small microphone installed inside a horizontal cone attached to a tine 
was pulled through the soil. The amplitude of sound in a selected frequency range 
was compared to the cone index obtained at different depths in the soil profile. 
The instrument could successfully detect a prepared hard pan at a particular depth; 
however, the authors needed to account for background noise in both studies.


---

108 Viscarra Rossel and Adamchuk
Multisensor systems
Each of the sensing technologies described above has strengths and weaknesses 
and there is no one single sensor that can measure all soil properties. Therefore, 
before designing an experiment with proximal soil sensors, the selection of a 
complementary set of sensors to measure the required suite of soil properties 
is important. Integrating multiple proximal soil sensors into a single multi-
sensor platform can provide a number of operational benefits over single-sensor 
systems, such as more robust operational performance, improved confidence 
as independent measurements are made on the same soil, extended attribute 
coverage and increased dimensionality of the measurement space (e.g. different 
sensors measure various portions of the EM spectrum).
Case study: sensing soil pH
Among different practices for applying agricultural inputs according to local needs, 
variable-rate liming is one of the most promising technologies (Bongiovanni and 
Lowenberg-DeBoer, 2000). However, the quality of variable-rate lime prescrip-
tion maps remains one of the main considerations when it comes to non-uniform 
treatments of fields with spatially variable soil acidity (Bianchini and Mallarino, 
2002). The most widespread practice used to prescribe variable-rate liming in 
the USA, for instance, has been grid sampling. Typically, one sample analysed 
by a laboratory represents at least 1 ha of land. As one sample per hectare can be 
insensitive to short-range soil variability, researchers have explored opportunities 
to map soil pH and lime requirement economically at a finer resolution (Viscarra 
Rossel et al., 2005). As an alternative, on-the-go soil sensors offer the potential 
to increase the number of samples taken at a relatively low cost.
Based on the experience gained during the early development of a field proto-
type system for mapping soil nitrate content and pH (Loreto and Morgan, 1996), 
a follow-up research study was undertaken to investigate the applicability of flat-
surface combination ion-selective electrodes (ISEs) to measure soil pH on moist soil 
samples directly (Adamchuk et al., 2005). The initial results showed good correlation 
with conventional laboratory measurements (r² > 0.92), and a prototype automated 
system for mapping soil pH on-the-go was developed and tested by Adamchuk et 
al. (1999). A commercial implement that uses this approach was developed (Veris® 
Mobile Sensing Platform, Veris Technologies, Inc., Salina, Kansas, USA). while 
being pulled across a field, the system collects a core of soil at a predefined depth and 
brings it into direct contact with two moist ISEs used to conduct the measurements. 
As soon as electrode measurements become stable, the next sample is being collected 
and the electrodes are rinsed with water. This sensor (Figure 6.3) can be operated 
at 8 km h−1 using 20-m transects (distance between passes) while conducting meas-
urements every 10 s, which results in more than 20 measurements per hectare. The 
complete system is typically equipped with additional sensors, such as apparent soil 
electrical conductivity (ECa) and optical soil reflectance (not shown in Figure 6.3) 
sensors as well as an RTK-level (Real Time Kinematic) global navigation satellite 
system (GNSS) receiver for mapping field elevation.


---

Proximal soil sensing 109
Adamchuk et al. (2007) showed that soil pH maps produced from data 
collected by on-the-go sensing are more accurate than those obtained using 
traditional grid-sampling methods. An agroeconomic analysis of automated soil 
pH mapping has shown that higher resolution maps (even with relatively low 
accuracy of individual measurements) can reduce overall errors considerably and 
result in potentially greater profitability with variable-rate liming (Adamchuk et 
al., 2004b). Adamchuk et al. (2011b) have further evaluated the accuracy of lime 
prescription maps obtained using different mapping techniques. Several maps 
obtained for one production site used in this study are shown in Figure 6.4.
The 57.7-ha field (Figure 6.4) has relatively large variability. From the south-
east corner to the northwest corner of the field the land is high and the soil 
comprises Belfore, Belfore-Moody and Nora-Moody silty clay loams. In the 
northeast and southwest corners are low-lying Judson silt loams, which are less 
well drained than the soil of the higher ground. The sloping interfaces in the 
northeast comprise Moody silty clay loams and Nora silt loams and in the south-
west, eroded Crofton silt loams. The poorly drained lower reaches of the field 
contrast sharply with the higher centre band of the field. All the soil in the field 
is classified as prime farmland or farmland of statewide importance, with the 
exception of the Crofton silt loams. The typical soil pH of the upper 20 cm is 6.5 
for Belfore, Belfore-Moody, Moody, Judson and Nora soil types. Nora-Moody 
silty clay loams on the extreme eastern edge of the field have a typical pH of 6.7 
in the top 20 cm, whereas in the Crofton soil it is 7.9.
Acidity in the soil can be thought of as having two forms: active and reserve. 
Active acidity consists of free-moving hydrogen ions, which bond quickly with 
Figure 6.3 Veris® Mobile Sensor Platform.
the Identity of Arithmetic and 
the Identity of Arithmetic and 
the Identity of Arithmetic and 


---

110 Viscarra Rossel and Adamchuk
any available bases. Reserve acidity consists of hydrogen ions, which are bound 
only loosely. when the active acidity is neutralized with a base, the loosely bound 
hydrogen ions break their bonds and become active, preserving an acid equi-
librium. Since a simple (water) pH measurement relates only to active acidity, 
more information is needed to determine a soil’s lime requirement. when using 
on-the-go sensing, this is accomplished through multiple linear regressions that 
rely on combining sensor-based soil pH measurement and topsoil apparent elec-
trical conductivity to predict buffer pH, which essentially relates to the lime 
requirement. Guided soil sampling and data analysis is an important part of 
the overall sensor calibration and validation practice (Adamchuk et al., 2011a). 
Viscarra Rossel et al. (2005) in their prototype on-the-go sensing system made 
measurements of a lime requirement buffer to derive estimates of lime require-
ment directly to obtain a target pH.
Although this site represents a case with a reasonable correspondence between 
sensor-based and grid-based soil pH maps as well as between water and buffer 
soil pH, field locations with the greatest discrepancy between the maps revealed 
over 5 Mg ha−1 lime prescription error as a result of the lack of sampling density. 
There is marked loss of detail with the sparse sampling. when using validation 
samples, the mean absolute error was over 0.5 Mg ha−1 for grid-based mapping 
Figure 6.4 Maps of an agricultural field obtained using the sensing system shown in 
Figure 6.3: (a) ECa, (b) elevation, (c) pH and (d) soil pH map produced 
from 1-ha square grid field sampling.
&c. 
To which is 
&c. 
To which is 
&c. 
To which is 
&c. 
To which is 
&c. 
To which is 
&c. 
To which is 
S 
S 
S 
S 


---

Proximal soil sensing 111
and 1.7 Mg ha−1 for uniform field treatment. Sensor-based mapping, on the other 
hand, produced a mean absolute error of 0.4 Mg ha−1. In addition to variable-
rate liming, both elevation and apparent soil electrical conductivity maps have 
been used for additional interpretation of field heterogeneity related to water and 
nutrient storage capacity, which typically (without irrigation) result in variable-
rate seed and fertilizer management.
Case study: mapping soil organic carbon with a 
multisensor system
In this case study we demonstrate the use of a mobile multisensor system (MSS) 
equipped with an EM-38 (Geonics Limited, Mississauga, Ontario, Canada), a 
γ-radiometer RS700 (Radiation Solutions, Ontario, Canada) and a real-time 
kinematic global positioning system together with measurements of visible–
near-infrared spectra with a portable spectrometer (Analytical Spectral Devices, 
Boulder, Colorado, USA) at selected sampling locations to map soil organic 
carbon of the 0–5 cm layer. The study site is located at CSRIO’s Ginninderra 
experimental farm in the Australian Capital Territory. It is around 400 ha 
and is used commercially and for experimental research. The MSS is shown in 
Figure 6.5a. It was driven at around 3 m s−1 and data from the EM-38 and γ-ray 
sensors were recorded together with geographic position and elevation with the 
RTK-GPS at a frequency of 1 Hz. The EM-38 measured inphase and conduc-
tivity at two depths, 0–50 cm and 0–100 cm, whereas the γ-radiometer measures 
512 channels of information from which the four regions of interest, total dose, 
potassium, uranium and thorium, are calculated. The locations of the fine-reso-
lution sensor measurements are shown in Figure 6.5b.
The sensor data were analysed by deriving histograms and calculating the 
correlations between them. we removed outliers and other spurious data before 
further analysis. The uranium and thorium channels from the γ-ray sensor were 
filtered with a moving average to improve the signal to noise ratio. Variograms 
for the sensor data were derived and used for interpolation by using ordinary 
kriging (webster and Oliver, 2001) on to a 5-m grid. The digital elevation map 
was used to derive terrain derivatives such as slope, aspect and plan curvature. 
The resulting maps are shown in Figure 6.6. They were used to design the soil 
sampling and as covariates for the mapping of soil organic carbon.
γ-radiometer
(a)
EM-38
Logger
RTK GPS
(b)
Figure 6.5 
(a) Mobile multisensor system (MMS) equipped with a γ-radiometer, a 
real-time kinematic global positioning system and an electromagnetic 
induction sensor and (b) sample of the sensor data collected by the system.


---

112 Viscarra Rossel and Adamchuk
A sampling design that helps with the calibration of soil sensors and also 
provides good spatial coverage was used to select 20 sampling sites (Figure 6.7a). 
At each location, soil was collected from the 0–5 cm layer, air-dried, crushed and 
measured with a portable vis–NIR spectrometer (Analytical Spectral Devices, 
Boulder, Colorado). The Australian vis–NIR spectroscopic database (Viscarra 
Rossel and webster, 2012) was used to estimate soil organic carbon content 
from the 20 spectra (Figure 6.7b). The average soil organic carbon content of 
the 20 estimates was 1.33 per cent, their standard deviation was 0.92 per cent 
and the data ranged from 0.21 to 2.98 per cent.
0.0 5.7 11.3 17.0 22.7
–180 –90  –0  90  180
–36  –18   –0   17  35
583 600 617 634 651
6 159 312 465 616
2   26   49   73   97
2  36  75  111 148
10 110 227 335 444
31  66 102  137  173
9.5 13.6 17.6 21.9 26.0 14.4 20.3 26.2 32.2 39.1
301 572 754 905 1116
Slope /%
Aspect/deg
Plan curvature
Inphas ½m/ppt
Inphase 1m/ppt
Conductivity
½m/mS m–1
Conductivity
1m/mS m–1
Total dose/counts s–1
Potassium/counts s–1 Uranium/counts s–1
Thorium/counts s–1
Figure 6.6 Interpolated maps of the sensor data collected by the mobile multisensor 
system (MMS) and derived terrain attributes.
0.97 1.47 1.96 2.46 2.96
1200 1600
2400
2000
800
400
Wavelength /nm
Soil organic carbon /%
Reﬂectance
1
0.8
0.6
0.4
0.2
0
(a)
(b)
(c)
Figure 6.7 (a) Sampling locations, (b) the visible–near-infrared spectra of the 20 
samples and (c) map of soil organic carbon content for the 0–5 cm layer.


---

Proximal soil sensing 113
Here we use a stepwise multiple linear regression (Equation 6.1) to model 
the 20 organic carbon estimates as a function of the covariates derived from the 
multisensor platform and the digital elevation map (Figure 6.6):
yˆ = b0 + b1x1 + b2x2 + b3x3 + … + bkxk, 
(6.1)
where yˆ is the soil organic carbon content being predicted at a pixel, the xs are the 
independent variables representing the proximally sensed covariates 1,2,3, …, k 
and the bs are the coefficients of the multiple linear regression with b0 being the 
constant. we used a combination of forward selection and backward elimination 
of the variables and selected a model that was parsimonious.
The selected variables for the multiple linear regression were elevation, total 
count, slope, potassium, plan curvature, inphase 0–50 cm and conductivity 
0–50 cm, which produced an overall R2 value of 0.46. The map of soil organic 
carbon content is shown in Figure 6.7c. It shows that there is more organic 
carbon present in the 0–5 cm layer at higher elevations where the soil is shallow 
and weathered, and where the land is used mainly for animal grazing on unim-
proved pastures. The average carbon content of the farm in the 0–5 cm layer was 
1.46 per cent.
Discussion and conclusions
This chapter provides a summary of the most relevant technologies that might be 
used for proximal soil sensing in precision agriculture. The fundamental scien-
tific principles of these sensors are not necessarily new, but recent developments 
have increased the range of potential applications. Some of the technologies have 
improved considerably, for example the development of vis–NIR array based 
detectors that increase instrument portability and ruggedness. Research has also 
refined our understanding of how we can best apply these sensors to measure 
soil properties. Our ability to extract useful information from the sensed data 
and to analyse them spatially and temporally has improved because of advances 
in mathematical, statistical and computational methods and also because soil 
scientists are now more quantitative.
The two case studies above illustrated how proximal soil sensors might be 
used to derive information on soil pH and organic carbon. The first case study 
uses a mobile platform equipped with ISEs to measure soil pH. The measure-
ments with this system are invasive and ex situ, the energy used is passive, the 
operation is mobile and the inference is direct (Figure 6.1). The estimates of 
soil organic carbon were derived using a combination of sensors. The sensors 
on the MMS are non-invasive, passive sensors that are used both to derive the 
sampling design and as covariates in the mapping. The vis–NIR spectroscopy 
was conducted in the laboratory and estimates of organic carbon were derived 
using a large Australian spectroscopic database. The vis–NIR sensor might be 
classified as invasive and ex situ, having an active energy source, operation was 
stationary and inference indirect.


---

114 Viscarra Rossel and Adamchuk
Proximal soil sensing provides soil scientists with an effective approach that 
can be used to learn more about the soil and so improve management in terms of 
economic benefits to the farmer and reduced environmental impacts from farming 
activities. Proximal soil sensors allow rapid and inexpensive collection of precise, 
quantitative data at fine (spatial and temporal) resolutions that can be used in more 
meaningful analyses to provide a better understanding of the soil and the spatio-
temporal variation of its properties. The efficiency with which PSS can obtain soil 
data makes it naturally suited to many situations that require large amounts of 
quantitative data at fine spatial and or temporal resolutions, for example digital soil 
mapping, soil monitoring, precision agriculture, the assessment of contaminated 
sites, measurements of subsurface hydrology, archaeology and so on. we need 
proximal soil sensing to devise sustainable solutions to some of the issues that 
we face today: food, water and energy security, climate change, land degradation 
and so on. we hope that this chapter and the literature that we cite raise aware-
ness about proximal soil sensing to further research and development as well as to 
encourage the use of proximal soil sensors in different applications.
References
Adamchuk, V. I., Morgan, M. T. and Ess, D. R. (1999) ‘An automated sampling 
system for measuring soil pH’, Transactions of ASAE, 42, 885–91.
Adamchuk, V. I., Hummel, J. w., Morgan, M. T. and Upadhyaya, S. K. (2004a) 
‘On-the-go soil sensors for precision agriculture’, Computers and Electronics in 
Agriculture, 44, 71–91.
Adamchuk, V. I., Morgan, M. T. and Lowenberg-DeBoer, J. M. (2004b) ‘A model 
for agro-economic analysis of soil pH mapping’, Precision Agriculture, 5, 109–27.
Adamchuk, V. I. and Lund, E. D. (2008) ‘On-the-go mapping soil pH using anti-
mony electrodes’, ASABE Paper 96–1087, St Joseph, MI: American Society of 
Agricultural and Biological Engineers.
Adamchuk, V. I., Lund, E., Sethuramasamyraja, B., Morgan, M. T. and Dobermann 
A. (2005) ‘Direct measurement of soil chemical properties on-the-go using ion 
selective electrodes’, Computers and Electronics in Agriculture, 48, 272–94.
Adamchuk, V. I., Lund, E. D., Reed, T. M. and Ferguson, R. B. (2007) ‘Evaluation 
of on-the-go technology for soil pH mapping’, Precision Agriculture, 8, 139–49.
Adamchuk, V. I., Hempleman, C. R. and Jahraus, D. G. (2009) ‘On-the-go capaci-
tance sensing of soil water content’, ASABE Paper MC09–201, St. Joseph, MI: 
American Society of Agricultural and Biological Engineers.
Adamchuk, V. I., Viscarra Rossel, R. A., Marx, D. B. and Samal, A. K. (2011a) 
‘Using targeted sampling to process multivariate soil sensing data’, Geoderma, 
163, 63–73.
Adamchuk, V. I., Jonjak, A. K., wortmann, C. S., Ferguson, R. B. and Shapiro, 
C. A. (2011b) ‘Case studies on the accuracy of soil pH and lime requirement 
maps’, in J. V. Stafford (ed.) Precision Agriculture 2011, Proceedings of the 8th 
European Conference on Precision Agriculture, Czech Centre for Science and 
Society, Prague, Czech Republic, pp. 289–301.
Andrade-Sanchez, P., Upadhyaya, S. K. and Jenkins, B. M. (2007) ‘Development, 
construction, and field evaluation of a soil compaction profile sensor’, Transactions 
ASABE, 50, 719–25.


---

Proximal soil sensing 115
Artigas, J., Beltran, A., Jimenez, C., Baldi, A., Mas, R., Dominguez, C. and 
Alonso, J. (2001) ‘Application of ion sensitive field-effect transistor based sensors 
to soil analysis’, Computers and Electronics in Agriculture, 31, 281–93.
Ben-Dor, E., Heller, D. and Chudnovsky, A. (2008) ‘A novel method of classifying 
soil profiles in the field using optical means’, Soil Science Society of America 
Journal, 72, 1113–22.
Bianchini, A. A. and Mallarino, A. P. (2002) ‘Soil-sampling alternatives and variable-
rate liming for a soybean–corn rotation’, Agronomy Journal, 94, 1355–66.
Birrell, S. J. and Hummel, J. w. (2001) ‘Real-time multi ISFET/FIA soil anal-
ysis system with automatic sample extraction’, Computers and Electronics in 
Agriculture, 32, 45–67.
Bongiovanni, R. and Lowenberg-DeBoer, J. (2000) ‘Economics of variable rate lime 
in Indiana’, Precision Agriculture, 2, 55–70.
Christy, C. D. (2008) ‘Real-time measurement of soil attributes using on-the-go 
near infrared reflectance spectroscopy’, Computers and Electronics in Agriculture, 
61, 10–19.
Corwin, D. L. and Lesch, S. M. (2003) ‘Application of soil electrical conductivity 
to precision agriculture: theory, principle and guidelines’, Agronomy Journal, 95, 
455–71.
Cremers, D. A., Ebinger, M. H., Breshears, D. D., Unkefer, P. J., Kammerdiener, 
S. A., Ferris, M. J., Catlett, K. M. and Brown, J. R. (2001) ‘Measuring total 
soil carbon with laser-induced breakdown spectroscopy (LIBS)’, Journal of 
Environmental Quality, 30, 2202–6.
Daniels, D. J., Gunton, D. J. and Scott, H. F. (1988) ‘Introduction to subsurface 
radar’, Radar Signal Processing: IEEE Proceedings F, 135, 278–320.
Dean, T. J., Bell, J. P. and Baty, A. T. P. (1987) ‘Soil moisture measurement by an 
improved capacitance technique: Part 1. Sensor design and performance’, Journal 
of Hydrology, 93, 67–78.
de Gruijter, J. J., McBratney, A. B. and Taylor, J. (2010) ‘Sampling for high resolu-
tion soil mapping’, in R. A. Viscarra Rossel, A. B. McBratney and B. Minasny 
(eds) Proximal Soil Sensing, New York: Springer-Verlag, pp. 3–14.
De Jong, E., Ballantyne, A. K., Cameron, D. R. and Read, D. w. L. (1979) 
‘Measurement of apparent electrical conductivity of soils by an electromagnetic 
induction probe to aid salinity surveys’, Soil Science Society of America Journal, 
43, 810–12.
Gianoncelli, A., Castaing, J., Ortega, L., Dooryhee, E., Salomon, J., walter, P., 
Hodeau, J. L. and Bordet, P. (2008) ‘A portable instrument for in situ determina-
tion of the chemical and phase compositions of cultural heritage objects’, X-Ray 
Spectrometry, 37, 418–23.
Harry, D. L., Koster, J. w., Bowling, J. C. and Rodriguez, A. B. (2005) ‘Multichannel 
analysis of surface waves generated during high-resolution seismic reflec-
tion profiling of a fluvial aquifer’, Journal of Environmental and Engineering 
Geophysics, 10, 123–33.
Hayhoe, H. N., Lapen, D. R. and McLaughlin, N. B. (2002) ‘Measurements of 
mouldboard plow draft: I. Spectrum analysis and filtering’, Precision Agriculture, 
3, 225–36.
Hemmat, A. and Adamchuk, V. I. (2008) ‘Sensor systems for measuring spatial vari-
ation in soil compaction’, Computers and Electronics in Agriculture, 63, 89–103.
Hilbk-Kortenbruck, A., Noll, R., wintjens, P., Falk, H. and Becker, C. (2001) 
‘Analysis of heavy metals in soils using laser-induced breakdown spectrometry 


---

116 Viscarra Rossel and Adamchuk
combined with laser induced fluorescence’, Spectrochimica Acta Part B: Atomic 
Spectroscopy, 56, 933–45.
Huisman, J. A., Hubbard, S. S., Redman, J. D. and Annan, A. P. (2003) ‘Measuring 
soil water content with ground penetrating radar: a review’, Vadose Zone Journal, 
2, 476–91.
Jordanovaa, N., Jordanovaa, D. and Tsachevab, T. (2008) ‘Application of magnetom-
etry for delineation of anthropogenic pollution in areas covered by various soil 
types’, Geoderma, 144, 557–71.
Kim, H. J., Hummel, J. w., Sudduth, K. A. and Birrell, S. J. (2007) ‘Evaluation of 
phosphate ion-selective membranes and cobalt-based electrodes for soil nutrient 
sensing’, Transactions ASABE, 50, 415–25.
Knight, R. (2001) ‘Ground penetrating radar for environmental applications’, 
Annual Review of Earth Planetary Science, 29, 229–55.
Lambot, S., Rhebergen, J., van den Bosch, I., Slob, E. C. and Vanclooster, M. 
(2004) ‘Measuring the soil water content profile of a sandy soil with an off-
ground monostatic ground penetrating radar’, Vadose Zone Journal, 3, 1063–71.
Liu, w., Gaultney, L. D. and Morgan, M. T. (1993) ‘Soil texture detection using 
acoustic methods’, ASAE Paper 93-1015, St. Joseph., MI: American Society of 
Agricultural Engineers.
Liu, w., Upadhyaya, S. K., Kataoka, T. and Shibusawa, S. (1996) ‘Development of 
a texture/soil compaction sensor’, in P. C. Robert, R. H. Rust and w. E. Larson 
(eds) Proceedings of the Third International Conference on Precision Agriculture, 
Minneapolis: University of Minnesota, Precision Agriculture Center, pp. 617–30.
Loreto, A. B. and Morgan, M. T. (1996) ‘Development of an automated system for 
field measurement of soil nitrate’, ASAE Paper 961087, St. Joseph, MI: American 
Society of Agricultural Engineers.
McNeill, J. D. (1980) Electromagnetic Terrain Conductivity Measurement at Low 
Induction Numbers, Technical Note TN-6, Mississauga, Ontario, Canada: 
Geonics Ltd. 
Mathe, V. and Leveque, F. (2003) ‘High-resolution magnetic survey for soil moni-
toring: Detection of drainage and soil tillage effects’, Earth and Planetary Science 
Letters, 212, 241–51.
Mosier-Boss, P. A., Lieberman, S. H. and Theriault, G. A. (2002) ‘Field demonstra-
tions of a direct push FO-LIBS metal sensor’, Environmental Science Technology, 
36, 3968–76.
Nabighian, M. N., Ander, M. E., Grauch, V. J. S., Hansen, R. O., LaFehr, T. R., 
Li, Y., Pearson, w. C., Peirce, J. w., Phillips, J. D. and Ruder, M. E. (2005) 
‘The historical development of the gravity method in exploration’, Geophysics, 70, 
63ND–89ND.
Noborio, K. (2001) ‘Measurement of soil water content and electrical conductivity by 
time domain reflectometry: a review’, Computers and Electronics in Agriculture, 
31, 213–37.
Paetzold, R. F., Matzkanin, G. A. and De Los Santos, A. (1985) ‘Surface soil-water 
content measurements using pulsed nuclear magnetic resonance techniques’, Soil 
Science Society of America Journal, 49, 537–40.
Reeves, J. B., McCarty, G. w. and Hively, w. D. (2010) ‘Mid- versus near-infrared spec-
troscopy for on-site analysis of soil’, in R. A. Viscarra Rossel, A. B. McBratney and 
B. Minasny (eds) Proximal Soil Sensing, New York: Springer-Verlag, pp. 133–42.
Rhoades, J. D. (1993) ‘Electrical conductivity methods for measuring and mapping 
soil salinity’, Advances in Agronomy, 49, 201–51.


---

Proximal soil sensing 117
Rogers, M. B., Cassidy, J. R. and Dragila, M. I. (2005) ‘Ground-based magnetic 
surveys as a new technique to locate subsurface drainage pipes: a case study’, 
Applied Engineering in Agriculture, 21, 421–6.
Samouëlian, A., Cousin, I., Tabbagh, A., Bruand, A. and Richard, G. (2005) ‘Electrical 
resistivity survey in soil science: a review’, Soil Tillage Research, 83, 173–93.
Sarrazin, P., Blake, D., Feldman, S., Chipera, S., Vaniman, D. and Bish, D. (2005) 
‘Field deployment of a portable X-ray diffraction/X-ray fluorescence instrument 
on Mars analog terrain’, Powder Diffraction, 20, 128–33.
Schwertmann, U. and Taylor, R. M. (1989) ‘Iron oxides’, in J. B. Dixon and S. B. 
weed (eds) Minerals in Soil Environments, 2nd edn, Madison, wI: Soil Science 
Society of America, pp. 379–438.
Stenberg, B., Viscarra Rossel, R. A., Mouazen, A. M. and wetterlind, J. (2010) 
‘Visible and near infrared spectroscopy in soil science’, Advances in Agronomy, 
107, 163–215.
Tekeste, M. z., Grift, T. E. and Raper, R. L. (2002) ‘Acoustic compaction layer detec-
tion’, ASAE Paper 02-1089, St. Joseph, MI: American Society of Agricultural 
Engineers.
Van Bergeijk, J., Goense, D. and Speelman, L. (2001) ‘Soil tillage resistance as tool 
to map soil type differences’, Journal of Agricultural Engineering Research, 79, 
371–87.
Viscarra Rossel, R. A. and McBratney, A. B. (1997) ‘Preliminary experiments 
towards the evaluation of a suitable soil sensor for continuous “on-the-go” field 
pH measurements’, in J. V. Stafford (ed.) Precision Agriculture ’97, Oxford: Bios 
Scientific Publishers, pp. 493–502.
Viscarra Rossel, R. A. and McBratney, A. B. (1998) ‘Laboratory evaluation of a prox-
imal sensing technique for simultaneous measurement of clay and water content’, 
Geoderma, 85, 19–39.
Viscarra Rossel, R. A. and walter, C. (2004) ‘Rapid, quantitative and spatial field 
measurements of soil pH using an ion sensitive field effect transistor’, Geoderma, 
119, 9–20.
Viscarra Rossel R. A. and webster, R. (2012) ‘Predicting soil properties from the 
Australian soil visible–near infrared spectroscopic database’, European Journal of 
Soil Science, 63, 848–60.
Viscarra Rossel, R. A., Gilbertsson, M., Thylén, L., Hansen, O., McVey, S. and 
McBratney, A. B. (2005) ‘Field measurements of soil pH and lime require-
ment using an on-the-go soil pH and lime requirement measurement system’, 
in J. V. Stafford (ed.) Precision Agriculture ’05, wageningen, The Netherlands: 
wageningen Academic Publishers, pp. 511–20.
Viscarra Rossel, R. A., Taylor, H. J. and McBratney, A. B. (2007) ‘Multivariate cali-
bration of hyperspectral g-ray energy spectra for proximal soil sensing’, European 
Journal of Soil Science, 58, 343–52.
Viscarra Rossel, R. A., Cattle, S., Ortega, A. and Fouad, Y. (2009) ‘In situ measure-
ments of soil colour, mineral composition and clay content by vis–NIR spectros-
copy’, Geoderma, 150, 253–66.
Viscarra Rossel R. A., Adamchuk, V. I., Sudduth, K. A., McKenzie, N. J., Lobsey, C. 
(2011) ‘Proximal soil sensing: updating the pedologist’s toolkit’, Advances in 
Agronomy, 113, 237–82.
waiser, T. H., Morgan, C. L. S., Brown, D. J. and Hallmark, C. T. (2007) ‘In situ 
characterization of soil clay content with visible near-infrared diffuse reflectance 
spectroscopy’, Soil Science Society of America Journal, 71, 389–96.


---

118 Viscarra Rossel and Adamchuk
webster, R. and Oliver, M. A. (2001) Geostatistics for Environmental Scientists, 
Chichester, UK: John wiley & Sons.
whalley, w. R. (1991) ‘The development and evaluation of a microwave soil moisture 
sensor for incorporation in a narrow tine’, Journal of Agricultural Engineering 
Research, 50, 25–32.
wielopolski, L., Hendrey, G., Johnsen, K. H., Mitra, S., Prior, S. A., Rogers, H. H. 
and Torbert, H. A. (2008) ‘Nondestructive system for analyzing carbon in the 
soil’, Soil Science Society of America Journal, 72, 1269–77.


---

7 Spatio-temporal analysis 
to improve agricultural 
management
Ana Horta and Thomas F. A. Bishop
Introduction
Site-specific crop management is concerned with adapting management to 
the variation of the crop-growing environment. For most applications and 
research (see Chapters 4 and 12, for example) the focus has been on the 
spatial variation of the crop-growing environment, for example different soil 
types may be present across a field. Each of these soil types may have different 
nutrient- and water-holding capacities, different yield expectations and there-
fore require different agronomic inputs. However, variation in time can be 
equally important for properties such as soil moisture, crop nutrient status 
and soil available nutrients. For example, the different soil types will, as a 
result of their different water-holding capacities, respond differently to rain-
fall or irrigation in terms of soil moisture and nutrient cycling, and ultimately 
yield (Lark et al., 1998). Therefore, not only is it important to understand 
the spatial variation within fields, it is equally important to understand the 
temporal variation to achieve more precise management of the crop-growing 
environment.
Chapter 10 presents an example of variable-rate irrigation (VRI) where 
amounts of irrigation were varied according to the soil water-holding capacity of 
different management zones. The timing of the irrigation was not varied, that 
is, irrigation occurred at the same time for all locations. However, with good 
space-time predictions of soil moisture, irrigation amounts could be applied in 
the amount and at the time needed to maintain soil water at a particular level 
suitable for plant growth. This would improve the efficiency in the use of irriga-
tion water.
Despite the potential use of space-time prediction, a problem with current 
remote and proximal sensors (Chapters 5 and 6) is that although they can 
record dense spatial data, recordings are not repeated often enough through 
time to provide intensive temporal data. This of course assumes that they actu-
ally measure a property of interest directly, for example crop nutrient status. 
In contrast, sometimes a few sensors (e.g. moisture sensors) are deployed in a 
field that measure at an intensive temporal resolution, but there is little spatial 
coverage (see Chapter 10). In the future it is expected that dense datasets in both 
space and time will be available, but complete spatial and temporal coverage 


---

120 Horta and Bishop
of the crop-growing environment is unlikely, and some form of modelling and 
prediction in space and time will be required to provide that cover. Space-time 
geostatistics, as an extension to spatial geostatistics (Chapter 4) through the 
incorporation of a temporal component, can be applied to fill in the gaps.
In this chapter, a soil moisture dataset is used to illustrate how to apply space-
time geostatistics to explain the joint variation in space and time of a property 
of interest. Using the space-time patterns of soil moisture as a basis for preci-
sion management is still a recent application in agriculture. This is particularly 
important for farmers who wish to adopt variable-rate irrigation.
Space-time modelling: a brief review
Here we define a space-time dataset as z(s,t), which is a set of n observations of 
the continuous attribute z that is characterized by a spatial coordinate s = (x,y) 
and a time coordinate t. The attribute z varies spatially for a time t when the 
measurements are made. These measurements are then repeated for other 
time points. The collection of all measurements is our space-time database. 
The attribute z(s,t) can be any property of interest such as soil water content 
(Heuvelink et al., 1996; Snepvangers et al., 2003), nutrient concentration 
(Marchant et al., 2012) or crop biomass (Heuvelink and van Egmond, 2010).
As in spatial geostatistics, we need a model to obtain a prediction of z(s,t) at 
a location (s0,t0) at which z was not observed. To define our model, z is assumed 
to be a realization of a spatio-temporal random function (RF) model, Z(s,t). In 
space-time geostatistics, Z(s,t) can be decomposed into a trend component m(s,t) 
and a residual component R(s,t) (Kyriakidis and Journel, 1999):
Z(s,t) = m(s,t) + R(s,t). 
(7.1)
The trend component models the underlying variation of the spatio-temporal 
process Z(s,t) or the part of Z(s,t) that can be explained using a physically 
based process model (one that can be explicitly stated as a known mathematical 
function) or described using available covariates, such as remotely (Chapter 5) or 
proximally (Chapter 6) sensed data. For most case studies, the easiest approach 
is to develop a regression-type model which relates the variable of interest (z) 
empirically to relevant covariates.
The residual component, R(s,t), represents the difference between the obser-
vations and the predictions from the trend model. If the residuals are correlated 
in space and or time, then neighbouring observations in space and or time can 
be used to improve the final predictions (Heuvelink and van Egmond, 2010). To 
assess space-time correlation, the residuals are usually considered to be a realiza-
tion of an intrinsically stationary random function, as explained in Chapter 4. 
This assumption implies that the space-time variogram depends solely on the 
separating lags between observations h in space and u in time. In Chapter 4 we 
saw that a spatial variogram model can be estimated by first making point esti-
mates of the variogram for different lag distances and then fitting an authorized 


---

Spatio-temporal analysis 121
variogram model to these estimates. Space-time point estimates of the vario-
gram can be estimated by:
γ (h,u) = 
[R(s,t) – R(s + h,t + u)]2
2 ȊN(h,u)
∑ i=1
N(h,u)
1
, 
(7.2)
where N(h,u) is the number of pairs of observations of z separated by lag (h,u) 
with h the separating distance between pairs of points in space and u the 
separation in time. One example of an authorized space-time variogram model 
is the sum-metric variogram model (Dimitrakopoulos and Luo, 1994), where 
γ(s,t) is the sum of spatial (γs), temporal (γt) and spatio-temporal variogram(γst) 
structures (Equation 7.3).
γ (s,t) = γs(h) + γt(u) + γst ቀ
ቁ
තh2 + (a ∙ u)2
. 
(7.3)
Each structure is itself an authorized variogram model expressed in terms of 
parameters such as the nugget variance, structural variance and range parameter 
as described in Chapter 4 and case study 1. The term γst represents the joint 
space-time structure for which a geometric anisotropy ratio α is computed to 
equate separation in space to separation in time. There are other space-time 
variogram models available in the literature as referred to in Kyriakidis and 
Journel (1999) and Cressie and wikle (2011) (and references therein). Once 
the space-time variogram is modelled, we can predict the residuals by ordinary 
kriging (see Chapter 4). Finally, we can use Equation (7.1) to obtain the final 
space-time predictions by adding our trend predictions to the kriged residuals.
Case study: space-time modelling of soil moisture
The case study chosen is the Tarrawarra Soil Moisture Dataset (western and 
Grayson, 1998). we first provide a description of the study site and then 
describe exploratory data analysis of the soil moisture data. A trend model is 
presented based on available covariates that are considered appropriate to explain 
soil moisture variation in space and in time. The space-time correlation of the 
residuals is modelled in order to improve the accuracy of predictions of soil 
moisture. Finally, the main patterns of soil moisture distribution are discussed 
based on the predicted maps for each time period.
Description of study site
The Tarrawarra catchment (southern Victoria, Australia; Figure 7.1) is an 
experimental site covering 10.8 ha that was monitored extensively for soil 
moisture variation between September 1995 and March 1997 (http://people.
eng.unimelb.edu.au/aww/tarrawarra/tarrawarra.html). A detailed description 
of the dataset is published in western and Grayson (1998). The Tarrawarra 


---

122 Horta and Bishop
catchment is representative of landscapes with relatively shallow soil, in which 
topography plays a significant role in routing water through the landscape, and 
of climates ranging from temperate to sub-humid (western et al., 1999). Land 
use consists of perennial improved pastures for dryland dairy-cattle grazing.
The Tarrawarra dataset consists of 13 time-domain reflectometry (TDR) soil 
moisture surveys. All surveying was carried out using GPS total stations (western 
and Grayson, 1998). Soil moisture surveys were performed using TDR probes 
inserted to a depth of 30 cm. The majority of the TDR surveys (11 out of 13 
dates) were performed on the same 10 × 20 m grid with the 20 m axis oriented 
perpendicular to the main drainage direction. In this study we do not consider 
the two remaining surveys, as the measurements were not made at the same 
locations, that is, they are not collocated in space. The spatial distribution of 
moisture values per survey date (t) is shown in Figure 7.2. A graphical summary 
of soil moisture values per sampling period is presented in Figure 7.3 in the form 
of boxplots. The central box of the boxplot represents the middle 50 per cent of 
observations and the horizontal line within each box is the median soil mois-
ture for each sampling period. Variation in soil moisture between sampling 
campaigns is clearly evident with larger moisture contents occurring from July 
to September and smaller values from November to March. Moisture was most 
variable in terms of the range (difference between maximum and minimum) 
in September of 1995 and 1996. The smallest individual moisture values were 
measured in February 1996 and in November 1996, whereas the largest were in 
September 1996.
Tarrawarra catchment
•
•
•
•
•
•
•
Figure 7.1 
Location of the Tarrawarra catchment (western and Grayson, 1998).


---

Spatio-temporal analysis 123
800
1000
1100
1200
1300
1050
1000
950
900
850
1050
1000
950
900
850
1050
1000
950
900
850
1050
1000
950
900
850
Soil moisture
t1-Sep 95
t2-Feb 96
t3-Mar 96
t4-Apr 96
t5-Apr 96
t6-Jul 96
t7-Sep 96
t8-Sep 96
t9-Oct 96
t10-Nov 96
t11-Nov 96
[0, 10]
[10,15]
[15, 20]
[20, 25]
[25, 30]
[30, 35]
[35, 40]
[40, 45]
[45, 50]
[50, 55]
[55, 60]
[60,65]
900
800
1000
1100
1200
1300
900
Figure 7.2 
Posting maps of soil moisture values from each survey.
Figure 7.3 
Boxplots of soil moisture measurements for each survey.
60
50
40
30
20
Sampling periods
Sep 95
Feb 96
Mar 96
Apr 96
Apr 96
Jul 96
Sep 96
Sep 96
Oct 96
Nov 96
Nov 96
Moisture (%)


---

124 Horta and Bishop
Modelling the trend
In this case study we used multiple linear regression to model the trend 
component of the space-time model (Equation 7.1). Our initial selection of a pool 
of potential covariates was based on availability and whether there was a physical 
basis for using them. For example, the spatial pattern of soil moisture variation 
has been correlated with topography (elevation and slope) and soil texture (Starr, 
2005). Topography controls the flow of water and its accumulation across the 
landscape, whereas texture accounts for the spatial variation in infiltration rates 
and water-holding capacities. Clearly rainfall is related to soil moisture, and as 
in the case of the Tarrawarra catchment previous studies (western et al., 1999) 
have found that average soil moisture levels are generally high during winter 
and low during summer, showing a possible association with rainfall, which is 
greater in winter.
A digital elevation model (DEM) on a 5-m grid was available for the Tarrawarra 
catchment and from this slope and topographic wetness index (TwI) were calcu-
lated. The TwI combines slope and upslope area to represent where water accu-
mulates in the landscape. For example, steep upper slopes with little upslope area 
will have small TwI values as water would not accumulate in these locations. On 
the other hand, flat regions at the base of slopes would have larger TwI values 
as the upslope area is large and the slope is small so water would accumulate in 
these locations. Moore et al. (1991) provide a classic review of digital terrain 
modelling. In addition to terrain attributes, a map of clay content was available 
for the study site. Therefore, the potential covariates to explain the spatial vari-
ability of soil moisture were elevation, slope, TwI and clay content (Figure 7.4). 
The DEM and slope maps reveal an area of low elevation and slope where water 
is expected to accumulate preferentially. This pattern is clearer in the TwI map 
where the highest values are represented. Clay content varies across the study 
area, reflecting a somewhat different pattern compared to those evident for the 
variation in elevation, slope and TwI.
Digital elevation model
Terrain wetness index
Metres
90
High: 14.87
Low:   5.17
TWI
High: 111.95
Low:    81.35
DEM (m)
Slope (%)
High: 9.75
Low:  0.10
Clay (%)
High: 37.1
Low: 19.7
Slope
Clay
N
Figure 7.4 
Spatially varying properties to be considered as covariates in the space-
time trend model.


---

Spatio-temporal analysis 125
A time-series of daily rainfall was the only potential covariate that was avail-
able for modelling the variation in soil moisture over time. Since soil moisture 
at any time depends on current and previous rainfall we need to transform the 
daily rainfall measurements to account for this. To account for this factor we 
applied an idea presented by wang et al. (2011) that used a discounted variable 
for stream flow to model suspended sediment concentrations. Similar to rainfall 
and soil moisture, the effect of stream flow on sediment concentration is not 
solely dependent on the current flow but also on the cumulative effect of prior 
(or antecedent) flow conditions. In this case a discounted variable means that a 
weighted average of rainfall from the present and past observations is calculated 
where the weight is decreased exponentially the further in the past the observa-
tion was made; in other words the current rainfall is allocated the largest weight. 
we considered different discount factors (df) of 0.5, 0.7, 0.9, 0.95, 0.99 and 
0.999. The df controls the rate per day at which the weighting decays with time 
in the past. For example, with a df of 0.5, the rainfall of two days ago gets a 
weighting of 0.52 = 0.25 when calculating the average rainfall. These range in 
interpretation from being equal to the long-term average of rainfall (df = 0.999) 
to being equal to the weighted average of rainfall of the past few days (df = 0.5). 
The values considered for rainfall and corresponding discounted rainfall vari-
ables are presented in Figure 7.5 for each sampling period (t1 to t11).
It should be noted that none of the covariates used vary in both space and 
time, they are either uniform in space and vary in time (rainfall) or uniform 
in time and vary in space (elevation). One example of a covariate that varies in 
space and time would be a time-series of remotely sensed images from which the 
greenness of the vegetation cover could be calculated as this relates to evapotran-
spiration, which is indirectly related to soil moisture.
The optimal combination of covariates in the multiple linear regression model 
used to represent the trend was determined by backward elimination. This 
10
8
6
4
2
0
1
2
3
4
5
6
7
8
9
10
11
Time intervals
rain
df50
df70
df90
df95
df999
Time covariates (mm)
Figure 7.5 
Temporally varying properties to be considered as covariates in the 
space-time trend model.


---

126 Horta and Bishop
involves fitting an initial model with all potential covariates and sequentially 
removing the least statistically significant covariate one at a time. This process 
ends when only statistically significant covariates are left, and this becomes the 
final model. In this case study the final model was found to include all temporal 
covariates (rainfall and the discounted rainfall) together with TwI and slope. 
The final model is given in Table 7.1. The total variance explained by the model 
(given by the R2 value) is equal to 60 per cent.
Figure 7.6 shows maps of soil moisture created using the space-time trend 
model. It is noticeable how the trend predictions reproduce the physical charac-
teristics given by the covariates such as the larger soil moisture values in the area 
of low elevation in the catchment (given by the larger TwI and smaller slopes). 
Also, changes in moisture between wet and dry periods are influenced by the 
rainfall in the period leading up to the sampling event.
Space-time modelling of the residuals
Figure 7.7 shows post plots of the residuals from the space-time trend model. 
They are useful for two reasons. First, they can be used to identify where and 
when the trend model predicts poorly, for example the worst predictions are for 
November 1996. Second, they can be used to improve the space-time model 
predictions by adding the kriged residuals to the trend model to obtain improved 
predictions of soil moisture. It should be noted that the magnitude of the resid-
uals [−3.5%, 3%] is quite small relative to the actual values of the soil moisture, 
which are typically 20 per cent to 40 per cent. This implies that the space-time 
trend model is a reasonable predictor of soil moisture.
The first step for space-time geostatistical modelling is to estimate the autocor-
relation among the residuals in space, time and in space-time. Figure 7.8 shows 
the experimental marginal spatial and temporal variograms (dots) with the fitted 
models (solid lines). The spatial variogram has a large nugget effect (intercept 
on the ordinate), which can be explained by the fact that it involves pooling 
Table 7.1 Statistics of multiple linear regression model 
Coefficients
Standard error
p-value
Intercept
22.2
1.03
< 0.001
Rain
 4.8
0.07
< 0.001
df50
27.0
0.45
< 0.001
df70
42.1
0.76
< 0.001
df90
42.0
1.13
< 0.001
df95
30.7
1.00
< 0.001
df999
 9.4
0.25
< 0.001
slope
 0.5
0.05
< 0.001
TwI
 1.6
0.08
< 0.001


---

Spatio-temporal analysis 127
800   1000   1200   1400
800   1000   1200   1400
1100
1000
900
800
1100
1000
900
800
1100
1000
900
800
1100
1000
900
800
Space-time trend
t1-Sep 95
t2-Feb 96
t3-Mar 96
t4-Apr 96
t5-Apr 96
t6-Jul 96
t7-Sep 96
t8-Sep 96
t9-Oct 96
t10-Nov 96
t11-Nov 96
[0,10]
[10,15]
[15,20]
[20,25]
[25,30]
[30,35]
[35,40]
[40,45]
[45,50]
[50,55]
[55,60]
[60,65]
Figure 7.6 
Maps of soil moisture based on the space-time trend model.
Figure 7.7 
Maps of residuals from the space-time trend model.
1050
1000
950
900
850
1050
1000
950
900
850
1050
1000
950
900
850
1050
1000
950
900
850
9001000 1200
800
9001000
1200
800
Residuals
t1-Sep 95
t2-Feb 96
t3-Mar 96
t4-Apr 96
t5-Apr 96
t6-Jul 96
t7-Sep 96
t8-Sep 96
t9-Oct 96
t11-Nov 96
t10-Nov 96
[–3.52,–3.086]
[–3.086,–2.652]
[–2.652,–2.218]
[–2.218,–1.784]
[–1.784,–1.35]
[–1.35,–0.916]
[–0.916,–0.4882]
[–0.482,–0.048]
[–0.048,0.386]
[0.386,0.82]
[0.82,1.254]
[1.254,1.688]
[1.688,2.122]
[2.122,2.556]
[2.556,2.99]


---

128 Horta and Bishop
locations at different time intervals that have very different residuals (Figure 7.7). 
On the other hand, the temporal variogram indicates a possible cyclic behaviour 
that could be explained by rainfall distribution throughout the year. The experi-
mental space-time variogram (Figure 7.9) was obtained using the code proposed 
by De Cesare et al. (2002) to fit the space-time variogram surface. The surface 
obtained is consistent with the point estimates of the marginal space and time 
variograms in Figure 7.8. In particular, there is reasonable temporal correlation 
up to a range of 45 days but little spatial correlation is evident.
Figure 7.8 
Spatial (a) and temporal (b) marginal variograms of the residuals.
Spatial variogram
Temporal variogram
γ (h)
γ (h)
1.1
0.8
0.6
0.4
0.2
h(m)
Residuals
Residuals
h (15 days)
Data
Model
c0 = 0.4, c1 = 0.1, a = 100m, Spherical model
(a)
c0 = 0.4, c1 = 0.6, a = 45 days, Spherical model
(b)
100.43
1.6
1.3
1.0
0.7
0.3
5.7
8.5
11.3
14.1
0
2.8
200.86
301.29
401.72
502.15
Data
Model


---

Spatio-temporal analysis 129
As mentioned above, a sum-metric model (Equation 7.3) was fitted to the 
experimental space-time variogram. This model was then used to predict the 
residuals for the entire study area by ordinary kriging (see Chapter 4). The 
predicted values shown in Figure 7.10 are small when compared with the trend 
predictions. The predictions given by the space-time trend model and the kriged 
residuals were summed together to produce the final maps of soil moisture 
(Figure 7.11). The patterns are very similar to those shown in maps based solely 
on the space-time trend predictions (Figure 7.6).
1.6
1.4
1.2
1.0
0.8
0.6
0.4
0.2
0
gamma
timelag
spacelag
Space-time variogram
Figure 7.9 
Model of space-time variogram of the residuals.
Figure 7.10 Maps of residuals produced using space-time geostatistics.
1100
1000
900
800
1100
1000
900
800
1100
1000
900
800
1100
1000
900
800
1000 1200 1400
800
1000 1200 1400
800
Space-time residuals
t1-Sep 95
t2-Feb 96
t3-Mar 96
t4-Apr 96
t5-Apr 96
t6-Jul 96
t7-Sep 96
t8-Sep 96
t9-Oct 96
t11-Nov 96
t10-Nov 96
[–3.52,–3.086]
[–3.086,–2.652]
[–2.652,–2.218]
[–2.218,–1.784]
[–1.784,–1.35]
[–1.35,–0.916]
[–0.916,–0.4882]
[–0.482,–0.048]
[–0.048,0.386]
[0.386,0.82]
[0.82,1.254]
[1.254,1.688]
[1.688,2.122]
[2.122,2.556]
[2.556,2.99]


---

130 Horta and Bishop
Discussion and conclusions
In this study we have developed a space-time model for predicting soil moisture. 
we found that a trend model using readily available covariates such as rainfall, 
elevation and associated terrain attributes explained 60 per cent of the variation 
in the observed data. Space-time kriging of the residuals was used to further 
improve the model predictions. Although space-time modelling and prediction 
is uncommon in research and applications of PA, it has great potential for the 
management of soil and crop properties that vary in time.
For example, the space-time predictions of soil moisture as presented here 
could be used to identify when (in time) and where (in space) irrigation water 
should be applied. Chapter 10 describes some of the technological limitations 
in precision irrigation application in terms of the distance over which irrigation 
rates can be varied. Aside from irrigation scheduling the analysis in this chapter 
could be used for management at coarser resolutions. For example, parts of a 
catchment that are continuously wet could have different varieties (or species) of 
pasture sown that are more suitable for waterlogged conditions.
One impediment to the adoption of more space-time modelling studies and 
its application is the lack of sensor technology to measure key soil and crop 
properties. Chapters 5 and 6 outline the latest developments. Clearly manual 
point sampling as used in this case study is not practical on a large scale, but 
in the near future sensor technology should enable the direct measurement 
of properties of interest to PA and the development of space-time models as 
Figure 7.11 Maps of soil moisture produced using sum of trend and geostatistical 
model.
1000 1200 1400
800
1000 1200 1400
800
1100
1000
900
800
1100
1000
900
800
1100
1000
900
800
1100
1000
900
800
Space-time soil moisture
t1-Sep 95
t2-Feb 96
t3-Mar 96
t4-Apr 96
t5-Apr 96
t6-Jul 96
t7-Sep 96
t8-Sep 96
t9-Oct 96
t10-Nov 96
t11-Nov 96
[0,10]
[10,15]
[15,20]
[20,25]
[25,30]
[30,35]
[35,40]
[40,45]
[45,50]
[50,55]
[55,60]
[60,65]


---

Spatio-temporal analysis 131
described in the Tarrawarra case study. In addition, improvements in sensor 
technology should provide a rich source of useful covariates for the develop-
ment of space-time trend models.
In summary, most research and applications of PA focus on how we vary 
management spatially according to the crop-growing environment. However, 
an often ignored question and perhaps the next step forward is when to 
perform a management action such as the fertilizer application or irrigation. 
Space-time modeling as described in this chapter can help answer this ques-
tion and enable the more precise management of our agricultural resources in 
both space and time.
Acknowledgements
we thank Professor Gerard Heuvelink for his assistance with fitting the metric 
covariance function to the experimental space-time variogram.
References
Cressie, N. and wikle, C. K. (2011) Statistics for Spatio-Temporal Data, Hoboken, 
NJ: John wiley & Sons.
De Cesare, L., Myers, D. E. and Posa, D. (2002) ‘FORTRAN programs for space-
time modeling’, Computer & Geosciences, 28, 205–12.
Dimitrakopoulos, R. and Luo, X. (1994) ‘Spatiotemporal modeling: covariances and 
ordinary kriging systems’, in R. Dimitrakopoulos (ed.) Geostatistics for the Next 
Century, Dordrecht: Kluwer Academic Publishing, pp. 88–93.
Heuvelink, G. B. M. and van Egmond, F. M. (2010) ‘Space-time geostatistics for 
precision agriculture: a case study of NDVI mapping for a Dutch potato field’, in 
M. A. Oliver (ed.) Geostatistical Applications for Precision Agriculture, Dordrecht: 
Springer, pp. 117–37.
Heuvelink, G. B M., Musters, P. and Pebesma, E. J. (1996) ‘Spatio-temporal 
kriging of soil water content’, in E. Y. Baafi and N. A. Schofield (eds) Geostatistics 
Wollongong ’98, Dordrecht: Kluwer Academic Publishing, pp. 1020–30.
Kyriakidis, P. C. and Journel, A. G. (1999) ‘Geostatistical space-time models: a 
review’, Mathematical Geology, 31, 651–84.
Lark, R. M., Catt, J. A. and Stafford, J. V. (1998) ‘Towards the explanation of 
within-field variability of yield of winter barley: soil series differences’, Journal of 
Agricultural Science, 131, 409–16.
Marchant, B. P., Crawford, D. M. and Robinson, N. J. (2012) ‘Spatial and temporal 
prediction of soil properties from legacy data’, in B. Minasny, A. B. McBratney 
and B. P. Malone (eds) Digital Soil Assessments and Beyond: Proceedings of 
the 5th Global Workshop on Digital Soil Mapping 2012, Sydney: CRC Press, 
pp. 239–44.
Moore, I. D., Grayson, R. B. and Ladson, A. R. (1991) ‘Digital terrain mode-
ling: a review of hydrological, geomorphological, and biological applications’. 
Hydrological Processes, 5, 3–30.
Snepvangers, J. J. J. C., Heuvelink, G. B. M. and Huisman, J. A. (2003) ‘Soil 
water content interpolation using spatio-temporal kriging with external drift’, 
Geoderma, 112, 253–71.


---

132 Horta and Bishop
Starr, G. C. (2005) ‘Assessing temporal stability and spatial variability of soil water 
patterns with implications for precision water management’, Agricultural Water 
Management, 72, 223–43.
wang, Y.-G., Kuhnert, P. and Henderson, B. (2011) ‘Load estimation with uncer-
tainties from opportunistic sampling data: a semiparametric approach’, Journal of 
Hydrology, 396, 148–57.
western, A. w. and Grayson, R. B. (1998) ‘The Tarrawarra data set: soil moisture 
patterns, soil characteristics and hydrological flux measurements’, Water Resources 
Research, 34, 2765–8.
western, A. w., Grayson, R. B. and Green, T. R. (1999) ‘The Tarrawarra project: 
high resolution spatial measurement, modelling and analysis of soil moisture and 
hydrological response’, Hydrological Processes, 13, 633–52.
