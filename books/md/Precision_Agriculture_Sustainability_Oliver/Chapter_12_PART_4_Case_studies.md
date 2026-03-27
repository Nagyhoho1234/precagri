# PART 4 Case studies

*Source: PA for Sustainability (Oliver & Bishop), pages 238-283*

Part 4
Case studies


---

This page intentionally left blank


---

CS1 Sampling and mapping in 
precision agriculture
Margaret A. Oliver
Introduction
In Chapter 1, I summarized the history and value of geostatistics in precision 
agriculture, and in Chapter 4 Marchant et al. considered the accuracy of geosta-
tistical predictions for precision management decisions. Sampling plays an impor-
tant role in the accuracy of such predictions, but this seldom receives sufficient 
attention. For precision farming surveys in the United Kingdom and many other 
countries, sampling is often at about one sample per hectare or even more sparse 
(Godwin and Miller, 2003) because of the costs involved in both obtaining and 
processing the samples. This approach to sampling, however, takes no account 
of either the spatial scale of variation or of how many sampling points might be 
needed for further analyses. As a result many of the maps created for precision 
agriculture are based on too few samples to provide accurate maps by interpola-
tion, and are not suitable for site-specific management. Geostatistics can provide 
information about the scale of variation through the variogram and provide 
predictions at unsampled places by kriging. 
If variograms of soil or crop properties are available from previous surveys for 
the area or another area with similar soil parent material or a similar crop, they can 
provide a guide to the spatial scale of variation. To ensure that the variogram (see 
below) can be estimated accurately the sampling interval should be between a third 
and a half the scale of variation; this kind of relation with the range is often used as a 
guide to sampling interval (see Kerry et al., 2010). Variograms computed from ancil-
lary data such as aerial photographs, remotely and proximally sensed images, yield 
maps and so on can also provide an indication of the approximate scale of spatial 
variation and guide sampling as described above. Variation over very short distances 
of a few metres can be smoothed by mixing together several small cores of soil or, 
for example, by taking several leaves from one or more plants over a given sample 
support to create a bulked or composite sample. In addition to issues of spatial scale in 
sampling there is the question of the number of samples to be taken. To compute an 
accurate variogram by the usual method of moments estimator (see below) requires 
at least 100 data (webster and Oliver, 1992). Kerry and Oliver (2007) showed that a 
variogram estimated by the more advanced method of residual maximum likelihood 
(REML) can provide more accurate predictions with fewer data than one estimated 
conventionally (this method is beyond the scope of this book). 


---

222 Oliver
Geostatistics
Theory
Geostatistics is underpinned by the notion that values distributed in space tend 
to be spatially correlated at places near to one another. This spatial correlation 
can be described by the variogram, which is the central tool of geostatistics. It 
summarizes the way that properties vary from place to place. The usual method 
of moments estimator (Matheron, 1965) for computing the empirical semi-
variances from data, z(x1), z(x2),… is: 
γ (h) = 
{z(xi) – z(xi + h)}2
1
2m(h)
ˆ
∑ 
m(h)
i=1
, 
(CS1.1)
where z(xi) and z(xi + h) are the actual values of the variable, Z, at places xi 
and xi + h and m(h) is the number of paired comparisons at lag h, where h is a 
vector in both direction and distance. The experimental or sample variogram is 
obtained by changing h. 
The experimental variogram must be fitted by a model to describe the spatial 
variation (see webster and Oliver, 2007). It is usual to fit several suitable models 
to determine which fits best in a least squares sense. The most commonly fitted 
models are the spherical and exponential ones. Figure CS1.1 shows an annotated 
spherical function with the model parameters indicated. The parameters from the 
best-fitting model can then be used for geostatistical interpolation or kriging. 
Kriging is an optimal method of prediction or estimation in geographical 
space; it is optimal in the sense of unbiasedness and minimum variance. In addi-
tion, kriging provides not only predictions but also estimates of the kriging 
Figure CS1.1 Spherical variogram function with axes and model parameters labelled.
Variance 
c 
c0 
Lag distance 
Nugget variance 
Sill variance 
Range, a 
Spatially 
dependent 
Spatially 
independent 


---

Case study 1 223
variances or errors at each prediction point. It is a method of local weighted 
moving averaging of the observed values of a random variable, Z, within a neigh-
bourhood, V. It can be done for point supports (punctual kriging) or block 
supports of various size (block kriging). In precision agriculture, kriged predic-
tions are often required over areas that are larger than the sample support of 
the data, therefore block kriging is more widely used. There are many types of 
kriging, but ordinary kriging is the method most widely used. If the variable, Z, 
has been measured at sampling points, xi, i = 1,… N, we use this information to 
estimate its value over the unknown block, B, by: 
Z (B) = 
λi z(xi)
ˆ
∑ 
n
i=1
, 
(CS1.2)
where n usually represents the data points within the local neighbourhood, V, 
and is much smaller than the total number in the sample, N, and λi are the 
weights. The weights are a function of the variogram and the location of the 
sampling points and target point. To ensure that the estimate is unbiased the 
weights are made to sum to one,
λi = 1
∑ 
n
i=1
. 
(CS1.3)
The estimation variance of Zˆ(B) is:
var[Z(B)] = E[{Z(B) –Z(B)}2] = 2
ˆ
ˆ
λiγ(xi,B) – 
∑ 
n
i=1
∑ 
n
i=1 ∑ 
n
j=1
λiλiγ(xi,xj) – γ(B,B), (CS1.4)
where is γ¯(xi,B) the average semi-variance between data point xi and the target 
block B, and γ¯(B,B) is the average semi-variance within B, the within-block 
variance. 
Equation (CS1.4) for a block leads to the following kriging equations:
∑ 
n
i=1
λiγ(xi,xj) + ψ(B) = γ(xj,B) for all j   
∑ 
n
i=1
λi = 1, 
 
(CS1.5) 
where the Lagrange multiplier, ψ(B), is introduced to achieve minimization. The 
weights, λi, are inserted into Equation (CS1.2) to give the prediction of Z at B. 
The block kriging (prediction or estimation) variance is then obtained as
∑ 
n
i=1
σ2(B) =
λiγ(xi,B) + ψ(B) – γ(B,B). 
(CS1.6) 


---

224 Oliver
The values of the property are usually estimated at the nodes of a fine grid for 
mapping, and the variation can then be displayed by isarithms or layer shading. 
The kriging variances or standard errors can be mapped similarly: they are a 
guide to the uncertainty of the estimates. 
Soil and crop properties can vary at markedly different spatial scales both 
within and between fields. Therefore, the scales of variation in the properties of 
most importance for site-specific management should be used to guide sampling 
to obtain spatially dependent data. Surveys on a square grid have been favoured 
in PA because they are efficient for sample collection in the field, prediction and 
mapping. For geostatistical analysis it is advisable to supplement grid sampling with 
some samples at a shorter interval than that of the grid to ensure that the variogram 
represents the variation adequately. The following example shows how the variation 
can be quantified to produce accurate maps and how such maps can be used.
Mapping for precise management
Farmers can use many types of data to aid more efficient management of their land, 
which in turn helps to improve environmental protection. The study site is a field 
on the Yattendon Estate in Berkshire, south-central England (Oliver and Carroll, 
2004). The field is 23 ha with a complex topography that comprises plateau areas 
in the north and east and a large dry valley in the centre and south of the field. The 
physiography is generally undulating, a characteristic of the chalk hills in England. 
Figure CS1.2 shows a map of elevation in this field. The soil, a Luvisol (IUSS, 
2006), has developed on the Reading Beds, which comprise sediments with a range 
of particle sizes that overlie the Upper Chalk (Cretaceous age). 
N
457.8
458.0
458.2
Kilometres
174.0
174.2
174.4
Kilometres
Above 103
99–103
95–99
91–95
87–91
Below 87
Figure CS1.2 Interpolated map of elevation (m) at the study site on the Yattendon 
Estate, Berkshire, England.


---

Case study 1 225
Before the survey, variograms were computed from previous records of yield 
to obtain an idea of the scale of the spatial variation within the field. Figure 
CS1.3b shows the experimental variogram (symbols) of yield for 1997 and the 
fitted nested or double spherical model, which were typical of the variograms for 
other years. The average range of variation of this variogram, taking the short- 
(28 m) and long-range (123 m) components into account, is about 75 m (Table 
 
0
50
100
150
0
20
40
60
80
Variance
458.2
457.8
458.0
174.0
174.2
174.4
Kilometres
0
50
100
150
0
50
100
150
Variance
1
a  
174.0
174.2
174.4
N
 
(e)
0
50
100
150
0.0
0.5
1.0
1.5
Variance
a2
(b)
(d)
(f)
(c)
(a)
N
N
174.0
174.2
174.4
Kilometres
Kilometres
Kilometres
Lag distance / m
Kilometres
Below
10
10 - 15
15 - 20
20 - 25
25 - 30
Abov e
30
Above 30
25–30
20-25
15–20
10–15
Below 10
Above 230
223–230
215-223
208–215
200–208
Below 200
Below
7.0
7.0 - 7.8
7.8 - 8.5
8.5 - 9.3
9.3 - 10.0
Abov e
10.0
Above 10.0
9.3–10.0
8.5–9.3
7.8–8.5
7.0–7.8
Below 7.0
174.0
174.2
174.4
Figure CS1.3 (a) Kriged map of yield, (b) experimental variogram (symbols) of yield 
and the fitted double spherical model (solid line), the nugget variance 
(c0 
), short-range (a1 
,) and long-range (a2 
,) compo-
nents of the model, (c) pixel map of red waveband from colour aerial 
photograph, (d) experimental variogram and fitted model of red wave-
band, (e) kriged map of soil’s apparent electrical conductivity, ECa 
and (f) experimental variogram and fitted model of ECa.


---

226 Oliver
CS1.2 gives the model parameters). The general pattern of variation in yield was 
similar for all years examined, but large- and small-yielding areas can reverse 
according to the weather conditions in some fields. 
A colour aerial photograph of the field for 1991 (stubble was present) (Aerofilms 
Ltd., www.aerofilms.com) was scanned and Figure CS1.3c shows a pixel map of 
the red waveband. Figure CS1.3d shows the experimental variogram computed 
from the digital numbers of the red waveband, which was modelled with a 
nested spherical function as for yield. Table CS1.2 gives the model parameters. 
Electro-magnetic induction (EMI) surveys are very popular in PA (see Chapters 
6 and 8). It measures the soil’s apparent electrical conductivity (ECa mS m−1), 
which appears to be related to several soil physical properties such as moisture 
content (Sheets and Hendrickx, 1995), particle size distribution (Dalgaad et 
al., 2001) and salinity (Triantifilis et al., 2000). The ECa was measured with an 
EM38 sensor in the vertical position, which provides a weighted depth reading 
to 1.5 m with a strong emphasis at the 0.3–0.5m depth (Dalgaad et al., 2001). 
To reduce the effect of the soil’s moisture status, measurements were made when 
the soil was close to field capacity. Observations were made along transects about 
15 m apart, resulting in over 3,000 values. Figure CS1.3e shows the variogram 
computed from these data and the fitted double spherical model; the parameters 
are given in Table CS1.2. The variogram ranges show some similarity to those of 
yield and the aerial photograph data. 
The map of yield in Figure CS1.3a shows considerable spatial variation with 
both small and larger features that reflect the two scales of variation present. 
The NE–Sw alignment in the variation is also evident in the aerial photograph 
for 1991, Figure CS1.3c. The variation in yield also shows some relation to that 
of elevation, Figures CS1.3a and CS1.2, respectively, where the dry valley has 
moderate to large yields and the plateau area has the largest yields. The small 
digital numbers in the aerial photographs also appear to relate to the lower-
yielding areas and to the smaller ECa values (Figure CS1.3e and f). The pattern 
of variation in ECa values shows a strong relation with yield in general. These 
results suggest that ancillary data such as yield, ECa and aerial photographs prob-
ably relate to patterns of variation in the soil. Therefore, if a relation is suspected 
information about spatial scale from such data can be used to indicate an appro-
priate sampling interval. In this study, those for yield were used as these were 
available first. 
The sampling interval selected, 30 m, was between a third and a half of the 
average range of the variogram for yield (see above). Sampling was on a square grid 
with additional samples along short transects at 15 m intervals from randomly 
selected grid nodes to identify any short-scale variation (Figure CS1.4a). At each 
sampling location 10 small cores of soil were taken from the topsoil (0–15 cm) 
in a 1 m2 area (the sample support) and mixed together to form a bulked sample. 
The soil samples were air-dried and sieved; the < 2 mm fractions were analysed 
in the laboratory for extractable phosphorus (P), potassium (K) and magnesium 
(Mg) using the standard methods of DEFRA (2010). Organic matter content 
(OM) was estimated by loss on ignition (LOI). The particle size distribution was 
determined by laser diffraction grain sizing. 


---

Case study 1 227
Results of soil spatial analysis
Table CS1.1 gives the summary statistics of the variables included in this case 
study. The skewness coefficients for the soil variables are within the limits usually 
used of ±1 to indicate near-normality, but those for yield and ECa are outside 
these limits. However, variograms of the transformed data were little different 
from those of the raw data and so the latter were used. Experimental variograms 
were computed from all the topsoil data in Table CS1.1 and models were fitted. 
Table CS1.2 shows that the spherical function was the best-fitting model to all 
the selected properties, except for the variograms of the sub-sampled data for K 
which were fitted by circular functions. Both functions describe variation that 
is patchy, that is, areas with larger and smaller values with an average extent 
given by the variogram range. Figures CS1.4 and CS1.5 show the experimental 
variograms (symbols) of the soil variables and their fitted models. The varia-
tion in P has been least-well resolved by the sampling and this can be seen by 
the large nugget variance, c0 (Figure CS1.5c), which mainly comprises variation 
that occurs over distances less than the sampling interval. Therefore, there is 
considerable variation in topsoil P over distances < 30 m. The variogram ranges 
for topsoil K, Mg and LOI and the long-range component of ECa are similar 
at about 130 m (Table CS1.2). Sand and clay contents have similar ranges to 
one another (Figure CS1.5g and i) and also to P of about 266 m. The short-
range component of ECa (Table CS1.2) is similar to those of yield and the red 
waveband, which seems to relate to the lines of management (distance between 
tramlines) and lower-yielding areas where there has been traffic over the field. 
The long-range component of the red waveband is similar to the ranges of K and 
Mg, and to the long-range component of ECa (Table CS1.2).
I use potassium to illustrate the effects of sample size and sampling intensity. 
As mentioned above, the recommended sample size to compute a reliable vari-
ogram by the usual method of moments estimator (Equation CS1.1) should be at 
least 100 (webster and Oliver, 1992), and the sample spacing should be capable 
of resolving the variation within the field to enable site-specific management. The 
Table CS1.1 Summary statistics of the soil properties, yield and ECa
No.
Mean
Minimum
Maximum
Standard 
deviation
Variance
Skewness
K (mg kg−1) 
 230
143.0
48.1
254.0
37.0
1360.0
 0.128
Mg (mg kg−1) 
 230
 67.3
12.8
136.0
22.9
 524.4
 0.290
P (mg kg−1) 
 230
 28.1
 5.20
 55.2
 8.79
  77.26
 0.088
LOI (g 100g−1) 
 230
  3.38
 1.88
  6.29
 0.914
   0.8354
 0.74
Sand (%) 
 230
 50.8
14.0
 83.0
14.4
 207.4
 0.02
Clay (%)
 230
 18.2
 6.00
 42.0
 6.58
  43.30
 0.58
Yield97 (t ha−1)
4698
  8.74
 1.51
 13.0
 1.43
   2.045
−1.80
ECa (mS m−1) 
3275
 21.1
 6.50
 82.5
 9.35
  87.42
 2.25


---

228 Oliver
variogram range of the full data, 127 m, suggested that the data could be sub-
sampled to give an interval of 60 m (Figure CS1.4e). There were also samples at 
shorter distances (15 m and 30 m) along the original short transects to obtain a 
good estimate of the variogram near to the origin. Figure CS1.4f shows the vario-
gram computed from this sub-sample; it was computed from 91 data, which is just 
less than the recommended number. The experimental variogram is quite similar 
to that computed on the full data, but it is more erratic at lags > 100 m, where the 
estimates become less reliable. However, the nugget variance, c0, is almost three 
times as large as for the variogram of the full data, indicating that the variation is 
less well resolved. The experimental variogram of these data further sub-sampled 
to 56 sites is very erratic (Figure CS1.4j) and it was more difficult to model. The 
nugget variance is larger than that for the first sub-sample; it indicates that less 
of the variation has been resolved, as would be expected from this smaller sample 
size with a larger interval between sites. The variogram based on 56 data is not a 
reliable indication of the structure of the variation in these data. 
Figure CS1.4c, g and k show the maps based on kriging with the above three 
variograms of topsoil K and the data. Figure CS1.4c, based on the full data, 
shows the detail in the variation, but as sampling becomes progressively sparse 
there is a considerable loss of detail. The map based on 91 data (Figure CS1.4g) 
Table CS1.2 Model parameters of functions fitted to the experimental variograms of 
the topsoil variables
Variable
Model type
Model parameters
c0
c
a(m)
K(230 sites – all data)
Spherical
158.5
1217.0
   127.8
K(91 sites)
Circular
363.0
1057.0
   140.9
K(56 sites)
Circular
456.0
  978.0
   151.2
Mg
Spherical
199.6
 291.0
   105.8
P
Spherical
 51.45
  30.81
   254.5
LOI
Spherical
  0
    0.7245
   168.7
Sand
Spherical
 28.88
  206.7
   257.5
Clay
Spherical
 11.80
   38.86
   286.7
Ancillary data
Variable
Yield 1997
Double 
spherical
  0.6493
c1  0.3309
c2  0.3500
a1  27.79
a2 122.9
Red waveband
1991
Double 
spherical
  6.85
c1 35.94
c2 78.50
a1  25.8
a2 127.5
ECa
Double 
spherical
 12.72
c1 14.87
c2 35.17
a1  43.11 
a2 126.6
Note
The model parameters are: c0 the nugget variance, c1 and c2 are the sills of the autocorrelated 
variance, and a1 and a2 the ranges of spatial dependence.


---

Case study 1 229
Figure CS1.4 Full sample (230 data) of field on the Yattendon Estate, Berkshire: (a) sampling scheme, (b) experimental variogram and fitted 
model, (c) kriged map and (d) map of kriging variances of potassium. First sub-sample (91 data): (e) Sampling scheme, (f) experi-
mental variogram and fitted model, (g) kriged map and (h) map of kriging variances of potassium. Second sub-sample (91 data): 
(i) Sampling scheme, (j) experimental variogram and fitted model, (k) kriged map and (l) map of kriging variances of potassium.
457.8
458.0
458.2
Kilometres
174.0
174.2
174.4
Kilometres
174.0
174.2
174.4
Kilometres
174.0
174.2
174.4
Kilometres
0
50
100
150
200
Lag distance / m
0
400
800
1200
1600
Variance
0
400
800
1200
1600
Variance
0
400
800
1200
1600
Variance
457.8
458.0
458.2
Kilometres
Below
125
125 - 275
275 - 425
425 - 575
575 - 725
Abov e
725
N
457.8
458.0
458.2
Kilometres
Below
125
125 - 275
275 - 425
425 - 575
575 - 725
Abov e
725
N
Below
125
125 - 275
275 - 425
425 - 575
575 - 725
Abov e
725
N
Below
70
70 - 93
93 - 115
115 - 138
138 - 160
Abov e
160
Below
70
70 - 93
93 - 115
115 - 138
138 - 160
Abov e
160
Below
70
70 - 93
93 - 115
115 - 138
138 - 160
Abov e
160
(a)  
(b) 
(c) 
(d) 
(e)  
(f) 
(g) 
(h) 
(i) 
(j) 
(k) 
(l) 
Above 725
575–725
425–575
275–425
125–275
Below 125
Above 160
138–160
115–138
93–115
70–93
Below 70
Above 160
138–160
115–138
93–115
70–93
Below 70
Above 160
138–160
115–138
93–115
70–93
Below 70
Above 725
575–725
425–575
275–425
125–275
Below 125
Above 725
575–725
425–575
275–425
125–275
Below 125


---

230 Oliver
would be reasonably acceptable for site-specific management, but that based on 
56 data (Figure CS1.4k) would not be reliable because the areas where K needs 
to be added in the Sw and NE of the field are no longer evident. These maps 
generally show that SSM would be beneficial in this field for K and would reduce 
the largest applications to only those areas where concentrations are < 115 mg l−1. 
The kriging variances reflect the intensity of sampling, Figure CS1.4d, h and l. 
Figure CS1.4d shows the lines of the transects clearly because the kriging vari-
ances are smallest here. As sampling becomes sparser the kriging variances 
increase and show how unreliable the predictions become over much of the field 
with only 56 data. 
The variogram model parameters were used with the data to produce kriged 
predictions for mapping. Figures CS1.4 and CS1.5 show kriged maps of the 
crop nutrients; those for K and Mg (Figures CS1.4c and CS1.5b, respectively) 
have similar patterns of variation. Both of these nutrients are in the very low 
and low range for crop management based on DEFRA’s guidelines (DEFRA, 
2010), index 1 and 2 for both K and Mg. Nevertheless, uniform applications 
would waste fertilizer as well as adding to the load of these elements in the 
environment. There are clearly defined areas where more K and Mg should be 
added than to the rest of the field. The variation in P (Figure CS1.5d) is some-
what different – in the western third of the field values are small (< index 2), 
whereas in the rest of the field (N and E) values are larger (> index 2). This map 
could be used to guide SSM of P so that P is added only to the western part 
of the field where it is < 26 mg l−1. This would reduce the overall amount of P 
applied compared with uniform application. The map of topsoil LOI (Figure 
CS1.5f) shows some similarity with the variation in K and Mg. Soil organic 
matter is important in precise management because where its content in the 
soil is greater, the more resistance and tolerance the crop has to pests and 
diseases. There are also more microflora and organic matter which help to 
balance nutrient levels (Altieri and Nicholls, 2003). Furthermore, where there 
is more organic matter and clay in the soil, pesticides can be applied more 
freely because they are held in the soil for longer and degrade (Price et al., 
2009). Figure CS1.5h and j shows the maps of clay and sand contents, respec-
tively. Patches of large and small values are quite extensive as was expressed 
by the variogram ranges. The patterns of variation in LOI, K and Mg are 
similar to those of clay even though there is more spatial variation present. 
The variation in sand content shows an inverse relation with these soil vari-
ables, and where sand content is large LOI is smaller because organic matter 
oxidizes faster on coarser-textured soil. The pattern of variation in particle size 
distribution corresponds closely with that for ECa, Figure CS1.3f, which shows 
the effect of soil texture on this measurement. For this field, the map of ECa 
would provide a good substitute for the maps of particle size content and K. 
It could also provide a basis for site-specific management – areas where values 
are large would need less K, less water and could take more pesticides (Price 
et al., 2009), herbicides and greater planting density. These types of action 
epitomize PA and site-specific management, and they are both economically 
and environmentally sound. 


---

Case study 1 231
Figure CS1.5 Experimental variograms, fitted models and kriged maps for topsoil 
soil properties of the field on the Yattendon Estate, Berkshire: 
(a, b)  magnesium, (c, d) phosphorus, (e, f) loss on ignition, 
(g, h) percentage clay content and (i, j) percentage sand content.
 
 
0
100
200
300
Lag distance / m
0
20
40
60
Variance
174.0
174.2
174.4
Kilometres
Below
10
10 - 15
15 - 20
20 - 25
25 - 30
Abov e
30
0
100
200
300
Lag distance / m
0
100
200
300
Variance
457.8
458.0
458.2
Kilometres
174.0
174.2
174.4
Kilometres
Below
35
35 - 43
43 - 50
50 - 58
58 - 65
Abov e
65
(g) 
(h) 
(i) 
(j) 
174.0
174.2
174.4
Kilometres
Below
45
45 - 55
55 - 65
65 - 75
75 - 85
Abov e
85
0
200
400
600
Variance
(a)  
(b) 
174.0
174.2
174.4
Kilometres
Below
20
20 - 23
23 - 26
26 - 29
29 - 32
Abov e
32
0
25
50
75
100
Variance
(c) 
(d) 
174.0
174.2
174.4
Kilometres
Below
2.0
2.0 - 2.6
2.6 - 3.3
3.3 - 3.9
3.9 - 4.5
Abov e
4.5
0.0
0.2
0.4
0.6
0.8
Variance
(e)  
(f) 
Above 85
75–85
65–75
55–65
45–55
Below 45
Above 32
29–32
26–29
23–26
29–23
Below 20
Above 65
58–65
50–58
43–50
35–43
Below 35
Above 30
25–30
20–25
15–20
10–15
Below 10
Above 4.5
3.9–4.5
3.3–3.9
2.6–3.3
2.0–2.6
Below 2.0


---

232 Oliver
Conclusions
This case study has shown the importance of determining the spatial scale of vari-
ation before sampling the soil, crop or other environmental features. Sampling is 
crucial for obtaining data that are suitable for mapping and precise management. 
Too few data and or too large a sampling interval can result in too little detail 
about the variation to undertake appropriate management. This is a waste of 
money, time and effort that could lead to poor and damaging management deci-
sions. Geostatistics with good sample data is an important tool for the modern 
farmer who wishes to optimize the use of inputs for both sound economic and 
environmental reasons. 
References
Altieri, M. A. and Nicholls, C. I. (2003) ‘Soil fertility management and insect pests: 
harmonizing soil and plant health in agroecosystems’, Soil & Tillage Research, 
72, 203–11
Dalgaad, M., Have, H. and Nehmdahl, H. (2001) ‘Soil clay mapping by measurement 
of electromagnetic conductivity’, in G. Grenier and S. Blackmore (eds) Proceedings 
of the Third European Conference on Precision Agriculture, Montpellier: Agro, 
vol. I, pp. 367–72.
DEFRA (2010) Fertiliser Manual RB209, 8th edn, Belfast: The Stationery Office.
Godwin, R. J. and Miller, P. C. H. (2003) ‘A review of the technologies for mapping 
within-field variability’, Biosystems Engineering, 84, 393–407.
IUSS working Group wRB (2006) World Reference Base for Soil Resources 2006, 
2nd edn, world Soil Resources Reports 103, Rome: FAO.
Kerry, R. and Oliver, M. A. (2007) ‘Sampling requirements for variograms of soil 
properties computed by the method of moments and residual maximum likeli-
hood’, Geoderma, 140, 383–96.
Kerry, R., Oliver, M. A. and Frogbrook, z. L. (2010) ‘Sampling in precision agricul-
ture’, in M. A. Oliver (ed.) Geostatistical Applications for Precision Agriculture, 
Dordrecht: Springer, pp. 1–34.
Matheron, G. (1965) Les variables régionalisées et leur estimation: une application 
de la théorie de fonctions aléatoires aux sciences de la nature, Paris: Masson et Cie. 
Oliver, M. A. and Carroll, z. L. (2004) Description of Spatial Variation in Soil to 
Optimize Cereal Management, Project Report 330, London: HGCA. 
Price, O. R., Oliver, M. A., walker, A. and wood, M. (2009) ‘Estimating the spatial 
scale of herbicide and soil interactions by nested sampling, hierarchical analysis 
of variance and residual maximum likelihood’, Environmental Pollution, 157, 
1689–96.
Sheets, K. R. and Hendrickx, J. M. H. (1995) ‘Non-invasive soil water content meas-
urement using electromagnetic induction’, Water Resources Research, 31, 2401–9. 
Triantifilis, J., Laslett, G. M. and McBratney, A. B. (2000) ‘Calibrating an electro-
magnetic induction instrument to measure salinity in soil under irrigated cotton’, 
Soil Science Society of America Journal, 64, 1008–17. 
webster, R. and Oliver, M. A. (1992) ‘Sample adequately to estimate variograms of 
soil properties’, Journal of Soil Science, 43, 177–92.
webster, R. and Oliver, M. A. (2007) Geostatistics for Environmental Scientists, 2nd 
edn, Chichester, UK: John wiley & Sons. 


---

CS2 Precision agriculture in 
sugarcane production
José P. Molin, Gustavo Portz and 
Lucas Rios do Amaral
Introduction
Sugarcane (Saccharum ssp.) is the main crop for the supply of sugar and ethanol 
production in tropical and subtropical areas. Annual sugar production in these 
areas has averaged almost 160 million tons over the last few years, which repre-
sents around 80 per cent of world production. Ethanol production in this area 
is approximately 85 billion litres, corresponding to 35 per cent of world produc-
tion. Brazil is the main producer of sugarcane as a raw material. It accounts 
for more than one third of world production, with 670 million tons of cane, 
followed by India with 285 million tons (FAO, 2011). In 2009, the global sugar-
cane production was 1,661 million tons in total (FAO, 2011).
According to the Ministry of Agriculture, Livestock and Food Supply of 
Brazil, sugarcane production increased by 55 per cent over the last five years. 
The 2010/11 harvest was processed at 434 sugarcane mills and distilleries. 
Approximately 46 per cent of sugarcane production is allocated to sugar produc-
tion and 54 per cent to ethanol, representing a production of 39 million tons 
of sugar and 27.7 billion litres of ethanol. Sugarcane is ranked third among 
Brazilian crops, with the largest cropping areas after soya bean and corn; it is 
grown on nearly 9 million hectares or 1 per cent of Brazilian territory.
The sugarcane industry has evolved to produce sugar and ethanol. More 
recently, with the increase in bioelectricity generation, the sector has been called 
Sucroenergético (from Portuguese, sucro = sugar; energetic = energy). Sugarcane is 
directly converted into energy that is available as sugar for consumption, ethanol 
for vehicles and bioelectricity for household and industrial use. Bioelectricity 
is produced from cane bagasse, the solid residue after sugar extraction, which 
is burned as fuel for boilers that generate electricity by moving turbines in the 
mills. The surplus bioenergy produced is sold to the national electrical grid.
Projections for growth in the sugarcane industry over the next few years are 
based on the economic value of each individual product-market segment. The 
sugar market, for instance, is well established in Brazil, with the lowest produc-
tion cost around the world. Ethanol, in turn, has emerged in the internal market 
owing to the increased number of flexible fuel vehicles. Ethanol consumption 
exceeds that of gasoline and the export possibilities for this product are prom-
ising. Finally, the electrical energy produced from sugarcane bagasse accounts 


---

234 Molin, Portz and Amaral
for 4.5 per cent of the Brazilian energy matrix and may grow with the exploita-
tion of sugarcane residue, such as the leaves that are currently left to decompose 
in the field.
A survey performed by the University of São Paulo (USP) shows that in 2008 
the sugarcane industry contributed US$28.1 billion to the gross domestic 
product (GDP) of Brazil, corresponding to nearly 2 per cent of the total, and 
generated tax revenues of US$9.86 billion. This sector also mobilizes a huge 
supply chain, as well as agricultural and industrial services. In 2008, the sugar-
cane industry was the third largest market for agricultural products in Brazil, 
representing 14 per cent of fertilizer sales (US$2.3 billion). In addition, it 
accounted for 9.5 per cent of agricultural pesticide sales.
Sugarcane farmers are responsible for approximately 22 per cent of cane 
production (nearly 139 million tons in the 2010/11 harvest), with the remaining 
provided by sugarcane mills (ORPLANA, 2011).
The sugarcane industry plays an important social role by creating jobs and 
generating income. In 2008, more than 1.2 million workers were involved in 
sugarcane and ethanol production in Brazil. Most workers have low levels of 
education, and if not employed in the sugarcane industry would have little 
chance of being included in the formal labour market. These workers, however, 
do not meet the technological requirements of the sector, which demands quali-
fied labour.
Responding to international criticism of ethanol production in Brazil in 
2009, the government launched the Agroecological Mapping of Sugarcane 
Cropping and the National Commitment for Improving working Conditions in 
the Sugarcane Industry. Attempts to restrict the area available for the develop-
ment of this sector by mapping it prohibited the use of the Amazon rainforest 
and Pantanal, the tropical wetland of more than 150,000 square kilometres in 
the west part of the country, and responded to doubts about the expansion of 
sugarcane crops in Amazonia. This commitment, in turn, was ratified by the 
government, the productive sector and the workers themselves, thereby guaran-
teeing that the growth of the sugarcane industry would be environmentally and 
socially sustainable (Dulci, 2008).
Sugarcane crop
Sugarcane is a large-sized grass (Poaceae) native to Southeast Asia. It has a large 
biomass production capacity because it uses the C4 photosynthetic pathway, 
characterized by a high internal concentration of CO2, a low respiration rate and 
the capacity for photosynthesizing at high temperatures (> 35°C), exhibiting 
a higher net photosynthetic rate than C3 plants such as wheat and soya bean 
(Pimental, 1998).
The plant must be exposed to stress conditions to promote maturation and 
increase sugar (sucrose) production. water stress caused by long dry periods 
favours sugar accumulation. Moreover, thermal stress, achieved at a temperature 
of 20°C, can increase sugar concentration, but if exposed to frost, the plant or its 
apical meristem may die. Sugarcane must therefore be grown only in areas with 


---

Case study 2 235
adequate water and temperature conditions. Thus, in addition to the illegality of 
commercial sugarcane cropping in the Amazon rainforest, the area is unsuitable 
for this activity because of the hot, wet climate throughout the year.
Sugarcane is a semi-perennial crop, that is, it is economically profitable for 
about five years after planting, allowing successive cuts and regrowth over the 
years, until replanting. A sugarcane crop is therefore less costly than annual 
crops. The annual production of an efficiently managed commercial sugarcane 
crop is currently around 80 Mg of stalks per hectare during an annual cycle, 
ranging from 140 Mg ha−1 in the first cut to 60 Mg ha−1 in the last cut, before 
replanting (Maule et al., 2001).
The crop is replanted when sugarcane production is lower than expected. The 
stubble is then removed and the soil is tilled to a depth of 0.40 m to alleviate 
compaction, and lime and fertilizers are added. Many sugar mills also incorpo-
rate industrial residues as a fertilizer source in the pre-planting phase. Legumes 
such as peanut and soya bean can also be planted before the new sugarcane 
crop because this rotation eliminates weeds and diseases and promotes biolog-
ical fixation of nitrogen for the initial growing period. Stalks with vegetative 
organs (buds) are used for planting. They are introduced into furrows spaced 
1.1 to 1.5 m apart, with 15–25 viable buds per metre, depending on plant variety 
(Galvani et al., 1997).
The first sugarcane harvest takes place from 12 to 18 months after planting, 
according to time of the year. Harvesting is either manual or by mechanized 
stalk-cutting. The crop can be burned to reduce leaf volume and facilitate 
harvesting, especially hand-harvesting. Producers are, however, increasingly 
adopting mechanized harvesting without burning to improve nutrient cycling, 
meet ecological standards and enhance labour quality in the sector. In fact, 
there are two major targets being managed by the community. One is for São 
Paulo State, where burning will be banned in 2017 and the other is the federal 
legislation that states the limit to 2031. Other states are discussing their own 
legislation. These changes do not pose a serious obstacle to the sector because 
mechanical harvesting is already less expensive than manual sugarcane cutting.
After annual harvesting, the crop is treated with herbicides and insecticides 
according to need. In addition, fertilizers are reapplied, especially nitrogen and 
potassium, which are widely exported by the crop.
Precision agriculture practices in Brazil
The sugarcane industry is increasingly seeking technologies that improve 
crop management, yield and product quality at lower costs and less environ-
mental impact, as shown by research conducted in the state of São Paulo, where 
67 per cent of Brazilian sugarcane is produced (Silva et al., 2011). This study also 
indicated that 96 per cent of sugarcane mills intend to extend the use of preci-
sion agriculture practices.
These practices are used at all stages of sugarcane cropping (Bramley, 2009). 
In Brazil, two techniques predominate: geo-referenced soil sampling with site-
specific management and the use of autopilots in tractors and harvesters. Soil 


---

236 Molin, Portz and Amaral
sampling on a grid has been applied at densities of one sample per 2 ha to 4 ha, 
with composite soil samples from 8 to 15 cores in a radius of about 3 m to 5 m. 
Data are interpolated to produce maps that indicate the specific levels of lime 
and fertilizers that must be applied to each site. This practice is carried out only 
when crops are renewed, and complete soil tillage and fertility correction are 
carried out.
The use of autopilots significantly improves parallel alignment of planting 
rows (Figure CS2.1). This device also facilitates the work of machine operators 
for other crop management procedures such as the regular and non-overlapping 
application of fertilizers and other inputs with sprayers and other devices. In 
addition, the autopilot allows the harvester to follow exactly the rows mapped 
when planting, where the sugarcane has to be cut. Many sugarcane mills also 
use geographical information systems (GIS) to plan and allocate crop rows. This 
facilitates harvesting operations, especially at night or in sugarcane fields flattened 
by strong winds. The autopilot, usually integrated into the hydraulic system of 
vehicles, is guided by a global navigation satellite system (GNSS) receiver with 
signal correction using real-time kinematic (RTK) technology.
Some sugarcane mills and farmers that use controlled traffic prohibit vehicles 
from driving over sugarcane rows designed only for cropping. Some vehicles 
have adjustable wheel spacing arranged such that wheels pass between but not 
over crop rows, which is facilitated by the use of autopilots (Figure CS2.2). 
Controlled traffic limits the wheels to the location where there is no crop, 
increasing soil compaction in that area but eliminating it on the crop row. On 
Figure CS2.1 Parallel alignment between planting rows performed with (right) or 
without (left) autopilot.
Source: F. Torres, Jacto S.A., with permission.


---

Case study 2 237
compacted soil, the poorer development of the root system results in a smaller 
soil volume being explored by roots and, consequently, less absorption of water 
and nutrients. Controlled traffic increases production and the productive life 
of the sugarcane crop, representing reduction in production costs. This prac-
tice is particularly beneficial during the harvesting period when machinery 
traffic is greater. Soil compaction is aggravated in sugarcane crops because most 
harvesters cut only one row at a time and are constantly followed in the field by 
sugarcane trailers.
Figure CS2.2 Mechanized crude sugarcane harvesting with tractors, sugarcane 
trailers and harvesters with wheel spacing arranged to pass between 
crop rows.
(a)
(b)


---

238 Molin, Portz and Amaral
Sugarcane producers that use the autopilot technology have achieved larger 
crop yields and have mitigated a decline in production that occurs over time. In 
areas with controlled traffic under good conditions, the autopilot can prolong 
the productive life of crops from five to ten years, thereby allowing more 
cuts from the same crop (Braunack and McGarry, 2006). Another measure 
adopted by producers to avoid traffic-related damage is the use of low-pressure 
high-flotation tyres on tractors and trailers, and tracked rather than wheeled 
harvesters, thereby increasing soil surface contact and decreasing compaction 
(Raper et al., 1995).
The development of yield mapping for sugarcane crops is still limited to research 
tests. Producers rarely understand and use this monitoring tool to support site-
specific management, and those who do complain that yield maps are neither 
accurate nor robust. There is one yield monitor (Magalhães and Cerri, 2007) 
that measures the amount of material passing through the conveyor belt of the 
harvester before it is dumped into the trailer, thereby determining the weight of 
harvested stalks through load-cells installed in the harvester elevator. Alternative 
techniques to obtain yield maps from multispectral images, for instance, are still 
far from being established.
Based on the vast knowledge available for other crops, the study of the spatial 
variability of sugarcane yield might provide essential information for optimizing 
management. This includes precise determination of nutrient export capabili-
ties and the delimitation of management zones where inputs should be applied 
according to information on local production capacity to enhance sugarcane 
crop profitability. It represents an area for research that requires more attention 
as it may improve the crop management practices of today and lead to environ-
mental benefits in addition.
The by-products of the sugarcane industry have considerable nutritional 
value. The main by-products are vinasse, a residual liquid from distillation of 
raw sugarcane juice during ethanol production, filter cake, a residue from the 
filtration of sugarcane juice produced in the mills, and furnace ashes produced 
by bagasse or leaf burning as a heating source to the boilers. Many industrial 
plants transform filter cake and ashes into organic compounds that are applied to 
the crops. Vinasse can be sprayed directly on to the soil as a liquid fertilizer with 
a low concentration of nutrients. The distribution of these by-products has yet 
to be assessed by variable-rate technology, a promising approach for future use.
In general, the vinasse produced is applied after harvesting, providing K2O 
and part of the nitrogen needed for sugarcane growth with average concentra-
tions of 2 kg m−3 of K2O and 0.36 kg m−3 of N (Rossetto et al., 2010). The 
vinasse dose applied is determined by its potassium content, chemical features of 
the soil and environmental regulations regarding maximum allowable amounts. 
The proper application of vinasse provides a number of benefits for the phys-
ical, chemical and biological properties of soil. However, excess vinasse can 
delay plant maturation, decreasing sucrose levels and compromising sugarcane 
quality. In addition, continuous vinasse use can lead to excessive potassium in 
the soil and contaminated groundwater. Vinasse is usually applied to the crops 
by big irrigation sprinklers set on a cart or wound on to a self-propelled reel 


---

Case study 2 239
(Figure CS2.3) and powered by a motor-pump that drains vinasse from an open 
channel or a tank. with this system, the equipment can be moved and positioned 
precisely in the cropped area, much like a vehicle autopilot. It avoids overlapping 
or incomplete vinasse distribution. Because sprinkle displacement speed as well 
as vinasse flow can be controlled, application dosage can be regulated in addi-
tion, and there is the potential for variable-rate application, not explored as yet.
Filter cake is composed of 1.2 to 1.8 per cent phosphorus, with nearly half of 
that amount readily available. It also contains high levels of calcium (2.1 per cent 
dry matter) and considerable amounts of micronutrients. Filter cake composting, 
with the addition of gypsum, furnace ashes, straw and other materials (Figure 
CS2.4), improves nutrient concentration and reduces water content, making the 
product more suitable for long-distance transport.
Figure CS2.4 Area for composting preparation from filter cake added to gypsum, 
furnace ashes and other materials.
Figure CS2.3 Vinasse application to the crops by gun sprinklers wound on to a self-
propelled reel. Vinasse is drawn from a tank by a motor-pump.


---

240 Molin, Portz and Amaral
with regard to chemical fertilizer application at variable rates, nitrogen-based 
fertilizer is particularly important because an efficient method for estimating soil 
nitrogen content is still not available for tropical sugarcane cropping areas. As 
a rule, based on many field tests, the standard dosage for fixed nitrogen appli-
cation is 100 kg ha−1. Thus, there is a search for remote sensing methods that 
estimate the spatial variation of nitrogen demands. These may involve orbital 
imaging, aerial photography or dedicated sensors coupled to land vehicles. There 
is still a great demand for research and development in this area as it represents 
an opportunity for reducing cost and environmental damage.
The use of ground-based active optical sensors, which are light emitting 
sources that capture crop reflectance next to the crop canopy, has been studied 
for nitrogen application at variable rates in sugarcane crops (Figure CS2.5). 
Although sugarcane response to nitrogen application is known to be uneven, 
the use of optical sensors to control nitrogen application has produced satisfac-
tory results (Molin et al., 2010; Portz et al., 2012). This technology is likely to 
be adopted by producers because it can optimize the use of nitrogen fertilizer 
and has the capacity to assess nitrogen application throughout the crop cycle.
Figure CS2.5
Determination of nitrogen 
dose to be applied as indicated 
by active optical sensors.


---

Case study 2 241
Another method with a similar function is orbital remote sensing, which offers 
an interesting range of solutions for the sugarcane industry. Satellite imagery 
with different spatial and spectral resolutions can indicate nitrogen deficiency 
in the crops. However, the images are not available to producers early enough 
to allow interventions in the current crop year. The intensive growth stage of 
sugarcane and greatest demand for nitrogen coincide with the rainy season. At 
this time, orbital imagery acquisition becomes more difficult because the sky 
is frequently cloudy. An alternative procedure is the use of an image set from 
previous crop cycles to estimate crop biomass, define management zones and 
determine N doses to be applied in each zone based on the concepts of precision 
agriculture.
Sugarcane crops and their intrinsic characteristics offer a wide field for 
management studies, especially concerning the spatial variability of crops and 
the use of accurate techniques in precision agriculture, which are just beginning 
to be incorporated by sugarcane producers in Brazil.
References
Bramley, R. G. V. (2009) ‘Lessons from nearly 20 years of precision agriculture 
research, development, and adoption as a guide to its appropriate application’, 
Crop and Pasture Science, 60, 197–217.
Braunack, M. V. and McGarry, D. (2006) ‘Traffic control and tillage strategies for 
harvesting and planting of sugarcane (Saccharum officinarum) in Australia’, Soil 
and Tillage Research, 89, 86–102.
Dulci, L. S. (2008) ‘Compromisso Nacional: aperfeiçoar as condições de trabalha 
na cana-de-açúcar’ (National Compromise: improve labour conditions in sugar-
cane), General Secretariat of the Presidency, Brazil. Available online at <http://
www.secretariageral.gov.br> (accessed 20 December 2011).
FAO (2011) FAOSTAT, Statistics Division of the Food and Agriculture Organization. 
Available online at <http://faostat.fao.org/> (accessed 15 August 2011).
Galvani, E., Barbieri, V., Pereira, A. B. and Villa Nova, N. A. (1997) ‘Efeitos de 
diferentes espaçamentos entre sulcos na produtividade agrícola da cana-de-açúcar 
(Saccharum spp.)’ (Effects of different furrow spacing on sugarcane yield), Scientia 
Agrícola, 54, 1–2.
Magalhães, P. S. G. and Cerri, D. G. P. (2007) ‘Yield monitoring of sugar cane’, 
Biosystems Engineering, 96, 1–6.
Maule, R. F., Mazza, J. A. and Martha, G. B. (2001) ‘Produtividade agrícola de 
cultivares de cana-de-açúcar em diferentes solos e épocas de colheita’ (Yield of 
sugarcane cultivars on different soils and harvesting time), Scientia Agricola, 58, 
295–301.
Molin, J. P., Frasson, F. R., Amaral, L. R., Povh, F. P. and Salvi, J. V. (2010) 
‘Capacidade de um sensor ótico em quantificar a resposta da cana-de-açúcar 
a doses de nitrogênio’ (Capacity of an optical sensor in verifying the sugar-
cane response to nitrogen rates), Revista Brasileira de Engenharia Agrícola e 
Ambiental, 14, 1345–9.
ORPLANA (2011) Organização dos Plantadores de Cana da Região Centro-Sul 
do Brasil (Sugarcane producers organization of South-Central Brazil). Available 
online at <http://www.orplana.com.br> (accessed 15 August 2011).


---

242 Molin, Portz and Amaral
Pimentel, C. (1998) Metabolismo de carbono na agricultura tropical (Carbon metab-
olism in tropical agriculture), Seropédica, Brazil: Edur.
Portz, G., Molin, J. P. and Jasper, J. (2012) ‘Active crop sensor to detect variability 
of nitrogen supply and biomass on sugarcane fields’, Precision Agriculture, 13, 
33–44.
Raper, R. L., Baley, A. C., Burt, E. C., way, T. R. and Liberaty, P. (1995) ‘The effects 
of reduced inflation pressure on soil–tire interface stresses and soil strength’, 
Journal of Terramechanics, 32, 43–51
Rossetto, R., Dias, F. L. F., Vitti, A. C. and Tavares, S. (2010) ‘Potássio’ (Potash), in 
L. L. Dinardo-Miranda, A. C. M. Vasconcellos and M. G. A. Landell (eds) Cana-
de-açúcar (Sugarcane), São Paulo, Brazil: Agronomic Institute. 
Silva, C. B., de Moraes, M. A. F. D. and Molin, J. P. (2011) ‘Adoption and use of 
precision agriculture technologies in the sugarcane industry of São Paulo state, 
Brazil’, Precision Agriculture, 12, 67–81.


---

CS3 Precision rice farming for 
small-scale paddy fields in Asia
Byun-Woo Lee and Kyu-Jong Lee
Introduction
Paddy rice is a very intensive crop in terms of both material and labour inputs 
(Shibusawa et al., 1999). Most traditional farming systems over-apply inputs 
such as seed, fertilizer and agro-chemicals to reduce the risk of crop failure. In 
particular, conventional uniform fertilizer application, which does not account 
for within-field variation in nutrient supply from the soil and the nutrient 
requirements of the crop, may result in some zones having an excess of nutrients 
and other zones having a nutrient deficit. Such inefficient fertilizer application 
has both economic and environmental impacts (Koutroubas and Ntanos, 2003). 
Precision farming manages field variability by matching resource application 
and agronomic practices with crop requirements and soil properties in order to 
improve crop performance and quality. Precision farming in rice production has 
focused on applying fertilizer more efficiently.
In most Asian rice-growing countries, farm sizes are smaller than 1 ha and 
rice fields are scattered within these farms (Yagi, 2012). To date little attention 
has been paid to the spatial variability in rice yield because the fields are so small. 
However, spatial variation in soil nutrients and rice yield has been observed even 
within small fields (Dobermann et al., 1996). For example, in Figure CS3.1 we 
see substantial variation in rice yield and protein content within a field of less 
than 2/3 ha (Nguyen, 2005). This may be caused by variability in soil proper-
ties, nutrients, weeds or flood-irrigation.
Precision farming or site-specific management recognizes the spatial and 
temporal variability in crop production. The implementation of site-specific 
management requires (Batte and VanBuren, 1999): (1) the collection of data 
that measure the spatial and temporal variation of the farming system; (2) the 
analysis and interpretation of these data to support a range of management deci-
sions and (3) application of a management response that is varied appropriately 
in both space and time. Precision farming has been conducted primarily in 
developed countries and has focused on the management of large fields using 
sophisticated technologies such as crop sensors, global positioning systems and 
remote sensing. This is unsuitable for most Asian rice farms where fields and 
the entire landholding are typically small. Thus, sophisticated sensors must be 
replaced by other rapid and cost-effective approaches of acquiring and processing 


---

244 Lee and Lee
location-specific information within a field. For example, this case study describes 
a site-specific N management system where the crop growth is monitored by 
applying image analysis methods to digital photographs of the crop. Fertilizer 
inputs are then adapted according to the measured growth in order to optimize 
yield and quality. Digital photography is an inexpensive and non-destructive 
method of gathering data.
Site-specific recommendation of nitrogen fertilizer
The optimum timing and rate of N fertilizer applications depend on crop N 
demand, which in turn depends on N nutrition status of the crop at growth 
60
50
40
30
20
10
0
60
50
40
30
20
10
0
0
10
20
30
40
50
60
70
80
90
100
110
0
10
20
30
40
50
60
70
80
90
100
110
Northing [m]
Yield kg/ha
4608–5033
5033–5458
5458–5883
5883–6307
6307–6732
6732–7157
7157–7582
5.19–5.39
5.39–5.58
5.58–5.78
5.78–5.98
5.98–6.17
6.17–6.37
6.37–6.57
6.57–6.76
6.76–6.96
Protein (%)
Northing [m]
Easting [m]
Easting [m]
Figure CS3.1 Kriged map of spatial variation of rice yield and protein content in 
a small paddy field subjected to uniform N fertilizer top-dressing in 
Korea (Nguyen, 2005).


---

Case study 3 245
and development stages that are important for the formation of grain yield. It is 
recommended that N fertilizer is applied in several doses or ‘splits’ which corre-
spond to critical stages in rice development. Fertilizer can be applied at trans-
planting to assist crop recovery, at the tillering stage to increase tiller and panicle 
numbers, at panicle initiation stage (PIS) to increase the number of spikelets 
per panicle and at full flowering to increase the 1,000-grain weight and quality 
measures such as the ripening percentage (De Datta, 1981). In Korea, N ferti-
lizer is applied in three splits. The application at full-flowering stage is omitted as 
it increases the protein content of rice, which adversely affects its eating quality. 
Thus, top-dressing N fertilizer at panicle initiation stage is the last chance to 
fine-tune the rice growth for higher grain yield and quality.
The spatial variation in soil properties has been considered when prescribing 
the amount of N top-dressing in lowland rice crops (Miyama, 1988; Nguyen, 
2005). However, some authors have indicated that even some stable soil prop-
erties, such as soil organic matter, texture, bulk density and cation exchange 
capacity, vary considerably from season to season and from year to year (Mohanty 
et al., 2004; Dobermann, 1994; Cassman et al., 1996). Also, the weather and 
crop management techniques can vary unavoidably from year to year and these 
factors combine to affect crop growth. Therefore, crop growth and nutrition 
status are ideal indicators of both spatial and temporal variation in soil, climate 
and management techniques. If these factors are monitored at the PIS and if the 
likely response of the crop to additional fertilizer is known, then it is possible to 
determine optimal recommendations for top-dressing. Therefore, inexpensive 
real-time methods of measuring crop growth and nutrition status are required 
together with mathematical models of crop growth in response to the fertilizer.
Models for determining rate of N top-dressing
Nguyen (2006) developed a multivariate regression model (Table CS3.1) to 
predict grain yield and milled-rice protein content of rice at harvest in response to 
different top-dressing rates. The model was based upon experiments conducted 
over three years with 46 different N rates and timing of treatments, and four 
different cultivars.
The yield and quality varied according to shoot N content at panicle initia-
tion stage (PNup) and nitrogen uptake from panicle initiation stage to harvest 
(PHNup). The PHNup was determined from the N top-dressing rate at panicle 
initiation stage (Npi) and PNup.
Thus, if the N content at PIS is measured it is possible to use the model 
to determine the amount of N that should be applied to achieve a specified 
yield and quality. However, the model does not account for annual variation in 
weather or management technique which might alter the ideal N fertilizer rates 
(Lobell and Asner, 2004; Lory and Scharf, 2003). Therefore, Lee (2011) recali-
brated the model by using not only N nutrition status of the crop at PIS, but also 
climatic factors during the reproductive stage of rice development as predictor 
variables (Table CS3.2). The recalibration was based on 334 datasets comprising 
nine years of experimental data from 2001 to 2009.


---

246 Lee and Lee
Table CS3.1 Models to predict grain yield, milled-rice protein and N uptake from 
panicle initiation stage to harvest
Equations for yield, protein and PHNup prediction
R2
PHNup = 3.31 + 0.0692Npi + 0.678PNup − 0.105PNup2 
0.82
Yield 
= 754 + 825.7PNup − 29.6PNup2 + 563.1PHNup − 19.2PHNup2 0.87
Protein = 7.09 + 0.016PHNup2 − 0.347PNup + 0.029PNup2 
0.73
Notes
Yield: grain yield (kg ha−1); protein: milled-rice protein (%); PHNup: N uptake from PIS to 
harvest (gm−2); Npi: N applied at PIS (kg N ha−1); PNup: N content at PIS (g m−2); R2: coef-
ficient of determination.
Table CS3.2 Stepwise multiple regression models to predict shoot N accumula-
tion from PIS to harvest (PHNup), grain yield and milled-rice protein 
content
Model equation (n = 334)
R2
RMSEP REP (%)
PHNup = −30.12 + 0.057Npi + 0.78PNup − 
 
 0.10 PNup2 − 0.02Rd1 + 1.67T1
0.78
 1.15
20.84
Yield 
= −35594.0 + 553.2PNup − 13.5PNup2 + 
 
 399.7PHNup − 0.84PHNup2 + 32447.3T1 − 
 
 610.8T12 − 33188.7T2 + 699.8T22
0.83
40.33
 6.33
Protein = 273.71 + 0.013PNup2 + 0.18PHNup + 
 
 0.001Rd2 − 28.09T1 + 0.53T12 + 8.42T2 − 
 
 0.18T22
0.73
 0.55
 8.33
Notes
Yield, protein, Npi, PNup and PHNup as in Table CS3.1; Rd1 and Rd2: sum of solar radiation 
(MJ m−2) from 30 days before heading (DBH) to heading date and from heading to 40 days 
after heading (DAH), respectively; T1 and T2 (ºC): average temperature from 30DBH to 
heading date and from heading date to 40DAH, respectively; R2: coefficient of determination; 
RMSEP: root mean square error of prediction; REP: relative error of prediction.
Non-destructive monitoring of rice growth and nutrition status
Site-specific management systems require measurements of crop growth indicators 
and soil properties across the field to determine how fertilizer applications should 
vary. However, information about within-field variation is often limited because 
the measurement methods are time-consuming, laborious, destructive and 
expensive. Although many soil properties such as texture and horizon depths are 
relatively stable and therefore do not need to be measured regularly, others such 
as soil nutrient status are much more transient. Reliable measurements of soil 
nutrients from sampled soil cores are time-consuming and expensive. In recent 
years, various crop variables related to crop growth and biochemistry such as 
leaf-area index (LAI), plant N concentration, N uptake and chlorophyll content 


---

Case study 3 247
have been reliably predicted by remote sensing techniques (Diker and Bausch, 
2003). These techniques provide a fast and non-destructive characterization 
of crop status and its variation in space (Nguyen et al., 2008). Various remote 
sensing technologies are available. The spectral reflectance of a crop canopy is 
well correlated with crop growth and nutrition status (Haboudane et al., 2004; 
Inoue et al., 1998). Satellite measurements of spectral radiance have been used 
successfully to identify crop species and estimate crop area (MacDonald and 
Hall, 1980). However, these platforms have inherent limitations because of the 
high cost of images from aircraft, the infrequency of satellite overpasses and the 
need for atmospheric corrections and cloud screening of the data. These issues 
are particularly acute on Asian rice farms because of their small field sizes and 
the frequent presence of clouds in the monsoon rice-growing region.
Colour digital cameras are a much cheaper and more accessible alternative 
to remote sensing techniques. Image analysis of digital photographs has been 
proposed to evaluate the crop colour and nutrition status (Jia et al., 2007; Li et 
al., 2010), canopy cover (Laliberte et al., 2007; Li et al., 2010), growth char-
acteristics (Behrens and Diepenbrock, 2006; Reiko and Hiroyuki, 2010) and 
weed densities (Vrindts et al., 2002). The images can be acquired quickly and 
frequently to assess vegetation change over time and they can be easily archived 
(Pan et al., 2007). Lee (2011) developed a non-destructive method for moni-
toring crop growth and N nutrition status with colour digital camera image 
analysis. Digital images of rice canopies grown under various N treatments 
were taken from 2 m above the canopy at nadir position periodically before the 
heading stage. The images covered a rice field of 0.45 m × 0.6 m and included six 
hills of rice. Immediately after the acquisition of digital camera images the rice 
plants were sampled to measure leaf-area index, shoot dry weight and shoot N 
accumulation. Canopy cover and 10 colour indices were calculated from digital 
camera images using standard image-analysis software. Nine of these colour 
indices and canopy cover showed significant correlations with the measurements 
of growth and N nutrition. All of these measurements were most strongly corre-
lated with canopy cover. Stepwise multiple linear regression analysis was used 
to formulate models to estimate leaf-area index, shoot dry weight and shoot 
N accumulation from the parameters derived from the image analysis. Table 
CS3.3 illustrates that these models showed acceptable precision and accuracy, 
indicating that colour digital photographs can be used for characterizing the 
growth status of rice non-destructively.
Implementation of site-specific N recommendations
Lee (2011) integrated the image analysis of digital photographs with the math-
ematical models of rice development to form a system to recommend site-specific 
N treatments. The system was implemented in Visual Basic and consisted of the 
following stages (Figure CS3.2):
1 
Estimation of the nitrogen content at PIS (PNup) from image analysis of 
digital photographs from each plot.


---

248 Lee and Lee
2 
Calculation of the required N uptake between PIS and harvest (PHNup) 
for target milled-rice protein content of 6.8 per cent based on the estimated 
PNup in each plot.
3 
Calculation of the required N rates (Npi) for each plot that should be 
applied at PIS to achieve the PHNup values determined above. Each plot 
in the experiment was assumed to have a similar natural soil N supply of 
3.3 kg ha−1 from panicle initiation stage to harvest and N uptake recovery of 
69.2 per cent. These values were the averages of two years of experimental 
data (2003–4).
The system was used to achieve a target milled-rice protein content of 
6.8 per cent. The application of the prescribed N rate treatment calculated from 
the model equations of Table CS3.1 increased grain yield by 421 kg ha−1 in 
comparison to uniform N treatments of 42.3 kg N ha−1 and zero N treatments. 
The variation in milled-rice protein content among plots under site-specific 
Table CS3.3 Statistical parameters for evaluating the performance of models for leaf-
area index, shoot dry weight and shoot N accumulation using digital 
camera image analysis 
Crop variable
Calibration
Validation
R2
RMSEP
REP (%)
R2
RMSEP
REP (%)
LAI
0.89
 0.53
16.05
0.77
 0.60
25.33
Dw
0.83
63.54
29.98
0.76
63.03
28.59
Nup
0.85
 0.74
18.72
0.80
 0.74
19.21
Note
LAI, Dw and Nup: leaf-area index, shoot dry weight and shoot nitrogen uptake, respectively.
• Calculation of 
 
PHNup for 
target yield, 
protein content 
• Calculation of 
Npi for the 
required PHNup 
<INPUT> 
Target  
protein  
contents  
or Yield 
 
Shoot N contents (PNup)
 
Shoot dry weight 
 
Segmentation process 
 
Colour Indices Calculation
 
Nitrogen Recommendation Software
 
Rice canopy 
Image 
around 
PIS 
Recommended 
N amounts
For target yield
and protein
contents 
Nitrogen Rates 
Determination 
Image analysis 
Plant Status 
Evaluation 
Figure CS3.2 Flow diagram of software to recommend panicle N fertilizer rate for 
target yield and milled-rice protein content.


---

Case study 3 249
management was significantly reduced from 3.3 per cent and 4.6 per cent with 
zero N and a fixed rate, respectively, to 2.4 per cent. The average of milled-rice 
protein content under site-specific management was 6.78 per cent; very close to 
the target milled-rice protein content of 6.8 per cent. These results suggest that 
an inexpensive system for precision farming with rice can be implemented for 
small-scale rice farming in Asia without the expensive sophisticated technologies 
adopted in western large-scale precision agriculture.
References
Batte, M. T. and VanBuren, F. N. (1999) ‘Precision farming: factors influencing 
productivity’, paper presented at the Northern Ohio Crops Day meeting, wood 
County, Ohio, 21 January 1999.
Behrens, T. and Diepenbrock, w. (2006) ‘Using digital image analysis to describe 
canopies of winter oilseed rape (Brassica napus L.) during vegetative develop-
mental stages’, Journal of Agronomy and Crop Science, 192, 295–302.
Cassman, K. G., Dobermann, A., Sta Cruz, P. C., Gines, H. C., Samson, M. I., 
Descalsota, J. P., Alcantara, J. M., Dizon, M. A. and Olk, D. C. (1996) ‘Soil 
organic matter and the indigenous nitrogen supply of intensive irrigated rice 
systems in the tropics’, Plant and Soil, 182, 267–78.
De Datta, S. K. (1981) Principles and Practices of Rice Production, Singapore: John 
wiley & Sons, Ltd.
Diker, K. and Bausch, w. C. (2003) ‘Potential use of nitrogen reflectance index 
to estimate plant parameters and yield of maize’, Biosystems Engineering, 85, 
437–47.
Dobermann, A. (1994) ‘Factors causing field variation of direct-seeded flooded rice’, 
Geoderma, 62, 125–50.
Dobermann, A., Cassman, K. G., Sta Cruz, P. C., Adviento, M. A. A. and Pampolino, 
M. F. (1996) ‘Fertilizer inputs, nutrients balance and soil nutrient supplying 
power in intensive, irrigated rice systems: III. Phosphorus’, Nutrient Cycling in 
Agroecosystems, 46, 111–25.
Table CS3.4 Descriptive statistics of grain yield and milled-rice protein content 
in the prescribed N rate treatment (PRT) for the target milled-rice 
protein content of 6.8 per cent, fixed N rate treatment (FRT) and no N 
treatment at panicle-initiation stage of a rice cultivar
Treatment
Grain yield (kg ha−1)
Milled-rice protein content (%)
Mean
CV(%)
Min.
Max.
Mean
CV(%)
Min.
Max.
No N
5,572
106
4,868
6,615
6.46
3.3
6.02
6.73
FRT
6,563
 66
5,595
6,953
6.72
4.6
6.23
7.10
PRT
6,984
114
5,607
8,113
6.78
2.4
6.58
6.98
Notes
FRT: 36 kg N ha−1; PRT: 42.3 kg N ha−1 on average, ranging from 15.8 to 62.7 kg ha−1 depend-
ing on plant N nutrition status at panicle initiation stage; CV: coefficient of variation.


---

250 Lee and Lee
Haboudane, D., Miller, J. R., Pattey, E., zarco-Tejada, P. J. and Strachan, B. (2004) 
‘Hyperspectral vegetation indices and novel algorithms for predicting green LAI 
of crop canopies: modeling and validation in the context of precision agriculture’, 
Remote Sensing of the Environment, 90, 337–52.
Inoue, Y., Moran, M. S. and Horie, T. (1998) ‘Analysis of spectral measurements in 
paddy field for predicting rice growth and yield based on a simple crop simulation 
model’, Plant Production Science, 1, 269–79.
Jia, L., Chen, X. and zhang, F. (2007) ‘Optimum nitrogen fertilization of winter 
wheat based on color digital camera image’, Communications in Soil Science and 
Plant Analysis, 38, 1385–94.
Koutroubas, S. and Ntanos, D. (2003) ‘Genotypic differences for grain yield and 
nitrogen utilization in Indica and Japonica rice under Mediterranean conditions’, 
Field Crops Research, 83, 251–60.
Laliberte, A. S., Rango, A., Herrick, J. E., Fredrickson, L. E. and Burkett, L. (2007) 
‘An object-based image analysis approach for determining fractional cover of 
senescent and green vegetation with digital plot photography’, Journal of Arid 
Environments, 69, 1–14.
Lee, K. J. (2011) Diagnosis of Rice Growth Status and Recommendation of Panicle 
Nitrogen Topdressing Rate using Digital Camera Image Analysis, PhD thesis, 
Seoul National University, Seoul, Korea.
Li, Y., Chen, D., walker, C. N. and Angus, J. F. (2010) ‘Estimating the nitrogen 
status of crops using a digital camera’, Field Crops Research, 118, 221–7.
Lobell, D. B. and Asner, G. P. (2004) ‘Cropland distributions from temporal 
unmixing of MODIS data’, Remote Sensing of the Environment, 93, 412–22.
Lory, J. A. and Scharf, P. C. (2003) ‘Yield goal versus delta yield for predicting ferti-
lizer nitrogen need in corn’, Agronomy Journal, 95, 994–9.
MacDonald, R. B. and Hall, F. G. (1980) ‘Global crop forecasting’, Science, 208, 
670–9.
Miyama, M. (1998) ‘A new method for standardization of fertilizer application 
for rice plant based on optimum nitrogen content’, Special Bulletin the Chiba 
Prefectual Agriculture Research Center, 15, 1–92.
Mohanty, M., Painuli, D. K. and Mandal, K. G. (2004) ‘Effect of puddling intensity 
on temporal variation in soil physical conditions and yield of rice (Oryza sativa L.) 
in a Vertisol of central India’, Soil Tillage Research, 76, 83–94.
Nguyen, H. T. (2006) Development of a Non-destructive Method for Assessing 
N-nutrition Status of Rice Plant and Prescribing N-fertilizer Rate at Panicle 
Initiation Stage for the Target Yield and Protein Content of Rice, PhD thesis, 
Seoul National University, Seoul, Korea.
Nguyen, T. A. (2005) Spatial Yield Variability and Site-Specific Nitrogen Prescription 
for the Improved Yield and Grain Quality of Rice, PhD thesis, Seoul National 
University, Seoul, Korea.
Nguyen, T. H., Lee, K. J. and Lee, B. w. (2008) ‘Recommendation of nitrogen 
topdressing rates at panicle initiation stage of rice using canopy reflectance’, 
Journal of Crop Science and Biotechnology, 11, 141–50.
Pan, G., Li, F. and Sun, G. (2007) ‘Digital camera based measurement of crop cover 
for wheat yield prediction’, Proceedings of IEEE International Geoscience and 
Remote Sensing Symposium, IGARSS, Barcelona, Spain, pp. 797–800.
Reiko, I. and Hiroyuki, O. (2010) ‘Use of digital cameras for phonological observa-
tions’, Ecological Informatics, 5, 339–47.


---

Case study 3 251
Shibusawa, S., Sasao, A. and Sakai, K. (1999) ‘Local variability of nitrate nitrogen 
in a small field’, in J. V. Stafford (ed.) Precision Agriculture ’99, Sheffield, UK: 
Sheffield Academic Press, pp. 377–86.
Vrindts, E., de Baerdemaeker, J. and Ramon, H. (2002) ‘weed detection using 
canopy reflection’, Precision Agriculture, 3, 63–80.
Yagi, H. (2012) ‘Farm size and distance to field in selected rice field areas with 
integration of plot and farm data’, Proceedings of the International Association 
of Agricultural Economists(IAAE) Triennial Conference, Foz do Iguacu, Brazil, 
18–24 August 2012.


---

CS4 Farmer perceptions of precision 
agriculture for fertilizer 
management of cotton
Roland K. Roberts, James A. Larson, 
Burton C. English and J. Colby Torbett
Introduction
Cotton is an important crop in the USA with many opportunities for farmers to 
use precision agriculture (PA) methods profitably. The area farmed, crop value, 
cost of production and cost of fertilizer all lead one to expect that PA can be used 
effectively. In 2007 cotton producers, located primarily in the south and western 
USA (Figure CS4.1) (NASS, 2009), farmed 3.4% of the 129 million ha planted 
in principal crops. This made cotton the fifth largest crop by land area, following 
maize (27.6%), soya beans (24.7%), hay (18.7%) and wheat (17.0%) (NASS, 2011). 
Some counties in Texas had more than 50% of their cropland in cotton, while 
Alabama, Arkansas, Arizona, Georgia, Louisiana, North Carolina, Texas and 
Tennessee had counties with between 25% and 50% of their cropland in cotton 
(Figure CS4.2) (NASS, 2009). The average value of cotton production was 
US$1779 ha−1, higher than for maize (US$1576 ha−1), soya beans (US$1110 ha−1) 
and wheat (US$531 ha−1) (ERS, 2010, 2011). Higher value comes at greater 
cost; the average variable cost of producing cotton was US$1143 ha−1, compared 
with US$638 ha−1 for maize, US$265 ha−1 for wheat and US$327 ha−1 for soya 
beans. Of these crops, cotton had the second largest average fertilizer cost of 
US$182 ha−1, following maize (US$248 ha−1), but greater than for soya beans 
(US$44 ha−1) and wheat (US$102 ha−1) (ERS, 2011). The high value and cost of 
cotton production, especially fertilizer cost, provide ample incentive for cotton 
farmers to adopt PA for fertility management (Larson et al., 2005).
Although cotton is a perennial shrub adapted to survive in warm semi-arid 
environments, it is grown as an annual crop in the USA. Under the right growing 
conditions, cotton will first develop a root, stem and branch structure. Only 
after the plant has this basic structure will it begin to reproduce bolls that are 
harvested for cotton lint when mature. Limited stress management is required to 
encourage reproductive rather than vegetative growth. One management chal-
lenge is to maintain a vegetative–reproductive balance throughout the growing 
season that will optimize both lint yield and quality (Larson, 1992). Soil fertility 
management is important for maintaining this balance, given cotton’s sensitivity 
to over application of fertilizer (especially nitrogen, N), which can lead to excess 
vegetative growth, affecting the value of harvested lint through reduced yield 
and quality (Cothren and Oosterhuis, 2009).


---

Case study 4 253
Cotton harvested hectares (2007)
Data not disclosed
None
1–10,000
10,001–25,000
25,001–50,000
50,001–100,000
100,000+
Cotton/total cropland ratio (2007)
0.00
0.01–0.10
0.11–0.25
0.26–0.50
0.51–0.67
Figure CS4.1 Hectares of cotton harvested by county in 2007.
Figure CS4.2 Ratio of land in cotton to all cropland by county in 2007.


---

254 Roberts, Larson, English and Torbett
Cotton is a high-value, high-cost crop. Swinton and Lowenberg-DeBoer 
(1998) found that high-value crops, such as sugar beet, give the highest return 
with the adoption of PA. However, the adoption of PA for cotton occurred 
later than for grain or oil seed crops. The entry-level PA technology for grains 
and oil seeds was yield monitoring (Lowenberg-DeBoer, 1999). Yield moni-
toring first became commercially available in the USA in 1992 (Mangold, 
1997; Ag Leader Technology, 2004) and by 2000 had been adopted by 
29.6 per cent and 25.4 per cent of Midwestern maize and soya bean farmers, 
respectively (Daberkow et al., 2002). In contrast, accurate yield monitors 
were not commercially available for cotton until 2000, so adoption of PA by 
cotton farmers lagged behind that of grain and oil seed farmers (wolak et al., 
1999; Durrence et al., 1999; Roades et al., 2000). In their 2001 survey of 
cotton farmers in six states, Roberts et al. (2002) found that only 2.0 per cent 
and 0.7 per cent of respondents had adopted cotton yield monitors with and 
without GPS, respectively. In comparison, 11.5 per cent of respondents were 
using grid-based soil sampling to learn about the within-field variation of soil 
nutrient supplies and a further 8.8 per cent were conducting soil sampling 
within management zones. Hence, the entry-level PA technology for cotton 
farmers was geo-referenced soil sampling.
Yield monitoring for grains and oil seed crops and geo-referenced soil sampling 
for cotton were entry-level technologies because they were the first site-specific 
information technologies to become widely available. Such technologies provide 
information about variability in soil characteristics and crop yields within a field, 
and this information can be used to prescribe variable-rate input applications 
across the field. Uniform-rate fertilizer applications can lead to over-application 
in the portions of a field with relatively small fertilizer demands and under-
application in areas with large demands. Variable-rate applications are intended 
to ensure each location receives the optimal amount of fertilizer that is required 
to maximize profits or to minimize waste and environmental impacts. Thus, 
compared with uniform-rate application methods practised in conventional 
farming, variable-rate application can prevent over-application in some portions 
of the field and under-application in others, potentially increasing field-average 
yield and or reducing field-average fertilizer application.
Although variable-rate fertilizer applications are intended to improve the 
efficiency of fertilizers compared with uniform-rate applications, the actual 
improvements in fertilizer efficiency achieved by farmers are difficult to 
quantify. The profit-maximizing farmer requires that the benefits exceed the 
costs associated with the three stages of variable-rate fertilizer management: 
(1) site-specific information gathering; (2) site-specific information analysis 
and input prescription mapping and (3) variable-rate application of fertilizers 
according to these maps. In a single field it might be possible to conduct field 
experiments to model the optimal variable-rate fertilizer applications and the 
associated benefits and costs, although as we see in Chapter 11 of this book 
there are many challenges associated with such experiments. In any case, it is 
not cost-effective for farmers to conduct such experiments in every field where 
cotton is grown. Therefore they must select their variable fertilizer application 


---

Case study 4 255
rates based on advice from soil-testing laboratories or Extension Services. 
This advice might be formulated from a number of experiments conducted 
across the region or state, but given the regional-scale variation in soil and 
growing conditions it is difficult to know how accurately the recommended 
fertilizer rates compare with the profit-maximizing fertilizer prescriptions for 
a particular field. The benefits of PA are likely to vary from field to field. 
In some fields uniform-rate applications will maximize profits but in others, 
where the growing conditions are more variable, the fertilizer applications 
must reflect these variations. Thus, given these potential prescription errors 
and differences in within-field variability across fields, farms and regions of 
the US cotton belt, it is not entirely clear whether farmers are benefitting 
from the adoption of variable-rate technology.
In January and February of 2001, the University of Tennessee and five other 
Land Grant Universities in the USA contracted with Cotton Incorporated 
to survey cotton farmers in six southern states (Alabama, Florida, Georgia, 
Mississippi, North Carolina and Tennessee) about their use of PA technologies 
(Roberts et al., 2002). In 2000, 35.9 per cent of US cotton lint was produced in 
these six states (NASS, 2003). The survey results indicated that 23.0 per cent of 
respondents had used at least one PA technology. The PA adoption in these states 
grew to 45.8 per cent in 2005 (Cochran et al., 2006) and 53.6 per cent in 2009 
(Mooney et al., 2010). Recognizing the difficulties in measuring improvements 
in efficiency from using PA compared with conventional farming methods, the 
2001 Cotton Incorporated survey asked the farmers about the benefits they 
perceived. In particular, cotton precision farmers (farmers reporting the use of 
PA) were asked to rate from 1 (not important) to 5 (very important) the decision-
making value of the PA technologies they had used in reducing (1) N use and 
(2) phosphorus and potassium (P&K) use (Roberts et al., 2002). In comparison 
with uniform-rate application, efficient input use could mean increasing ferti-
lizer application to increase yield on high yield-response portions of a field and 
substantially reducing fertilizer application without appreciably reducing yield 
on low yield-response portions of the field. The field-average result might be to 
reduce fertilizer application compared with uniform-rate application. If a cotton 
farmer indicates that PA contributes to reducing fertilizer use in cotton produc-
tion, the farmer is likely to apply less fertilizer to produce the crop. Thus, cotton 
precision farmers’ ratings of the importance of the decision-making value of PA 
technologies in reducing fertilizer use can be used to represent their perceptions 
about improved N and P&K efficiency from using PA relative to conventional 
farming methods. If the farmers’ perceptions truly reflect the benefits of PA, 
then such surveys can be used to quantify, relatively cheaply, these benefits across 
a range of locations and growing conditions. The remainder of this chapter 
summarizes Torbett et al.’s (2007, 2008) statistical analyses of the survey results 
and discusses the conclusions that can be drawn regarding the improved effi-
ciency of N and P&K applications from the use of PA technologies for fertilizer 
management.


---

256 Roberts, Larson, English and Torbett
Perceptions of improved fertilizer efficiency
Data
The analysis described in this chapter is based on data from the 2001 Cotton 
Incorporated survey (Roberts et al., 2002). Information from later surveys 
(Cochran et al., 2006; Mooney et al., 2010) was not used because similar follow-
up questions were not asked. Nevertheless, the 2001 data continue to provide 
insight into cotton precision farmers’ perceptions about how PA improves N 
and P&K efficiency since geo-referenced soil sampling and variable-rate fertilizer 
application have remained the prevalent PA technologies used in cotton produc-
tion (Roberts et al., 2002; Cochran et al., 2006; Mooney et al., 2010).
Torbett et al. (2007, 2008) reported average importance ratings of 3.7 for 
improving both N and P&K efficiency, and 63 per cent of precision farmers 
responded to both questions with ratings of 4 or 5. Several farmers did not 
answer all the relevant questions for evaluating perceptions of improved fertilizer 
efficiency from using PA. In the final analysis, 135 observations with complete 
information were used to evaluate precision farmers’ perceptions of improved N 
efficiency and 144 observations were used to evaluate perceived improvements 
in P&K efficiency.
Methods
The decision to adopt PA depends on the perceptions of the farmer about 
whether additional profit can be earned from using PA compared with conven-
tional farming methods. Increased fertilizer efficiency could contribute to the 
additional profit, and the potential to increase efficiency will depend upon the 
particular characteristics of the farmer and farm in question. Torbett et al. (2007, 
2008) proposed a number of farm and farmer characteristics which might influ-
ence the farmers’ perception of PA. They used regression analyses to test the 
hypotheses that each factor influenced the farmers’ perception. The dependent 
variable in these analyses was a categorical variable, namely the score assigned by 
the farmer which could take an integer value between 1 and 5. Therefore, the 
significance of the relationships was established using ordered logit regression 
methods which relate this categorical variable to an unobserved continuous vari-
able that can have non-integer values (Torbett et al., 2007, 2008). The survey 
asked a substantial number of questions about each farmer and farm. These 
answers can be treated as independent variables that might influence the farmers’ 
perception of fertilizer management efficiency. we summarize the hypotheses 
considered by Torbett et al. (2007, 2008) below.
Hypotheses about site-specific information sources
Cotton precision farmers’ perceptions of improved fertilizer efficiency can be 
affected by the site-specific information technologies they used to make fertility 
management decisions. These technologies are designed to help farmers prescribe 


---

Case study 4 257
variable-rate applications within a field. The information technologies hypothe-
sized to affect perceptions of improved efficiency are yield monitoring with and 
without GPS, satellite imagery and or aerial photography, mapping of topography, 
slope, soil depth, etc. (henceforth, mapping), management-zone soil sampling, grid 
soil sampling, on-the-go sensing, plant tissue testing and soil survey maps. Each of 
these technologies is expected to have a positive effect on precision farmers’ percep-
tions of improved N and P&K efficiency; however, some site-specific information 
technologies are expected to have greater influence on perceptions than others. For 
example, precision farmers using geo-referenced soil sampling are likely to perceive 
greater improvements in P&K efficiency than those using yield monitoring, because 
geo-referenced soil sampling provides more direct and easily interpretable informa-
tion about site-specific crop fertilizer needs than yield monitoring.
Hypotheses about farm characteristics
The farm characteristics that might affect a cotton precision farmer’s percep-
tions of improved N and P&K efficiency from using PA include farm size, land 
tenure and land quality. Farmers with more planted area (farm size) may have 
greater opportunity to observe spatial variation in soil N and P&K, and are more 
likely to benefit from greater efficiency through the use of PA. The ratio of area 
owned to total area farmed (land tenure) is expected to have a negative influence 
on perceptions of improved efficiency. There are limited incentives to determine 
the site-specific characteristics of rented land relative to owned land, especially 
if rental agreements are renewed annually. Also, farmers in the USA typically 
expand operations through land rental to avoid the fixed cost of land ownership; 
therefore, the farmer might have farmed the rented land for a relatively short time 
and have relatively little knowledge of its variation. Thus, site-specific knowledge 
of rented land may be less than site-specific knowledge of owned land, leading 
to greater perceived improvements in N and P&K efficiency from using PA on 
rented than owned land. Torbett et al. (2007, 2008) suggested that average yield 
(land quality) may be positively associated with yield variability within fields. 
Therefore greater land quality may indicate greater perceived opportunity to 
address this variability through variable-rate fertilizer management.
Hypotheses about farmer characteristics
The farmer characteristics that might affect perceptions of efficiency include 
educational attainment, age and computer use. The use of PA requires consider-
able analytical ability; thus, precision farmers who have attended college may 
perceive greater improvements in N and P&K efficiency if their educational 
attainment allows them to recognize and receive the benefits of PA better than 
less-educated precision farmers. Older, more experienced precision farmers may 
be better able to recognize improvements in the efficiency of N and P&K ferti-
lization than their younger counterparts. Farmers who use computers for farm 
management might perceive greater benefits of PA technologies because they 
are more likely to be comfortable with PA computer-based systems and because 


---

258 Roberts, Larson, English and Torbett
they are more likely to keep accurate records that track improvements in N and 
P&K efficiency.
Hypotheses about general perceptions of precision agriculture
The survey asked each farmer about their perceptions of the current profitability 
of PA and its future importance. Positive answers to these questions are likely 
to indicate that the farmer has a generally favourable attitude to PA and is more 
likely to be positive about the potential for improved fertilizer efficiency.
Hypotheses about farm location
The geographic location of a farm can influence perceptions of improved effi-
ciency because of differences in soil types, climate, prevalence of PA adoption 
and other factors specific to the farm’s location (Larkin et al., 2005; Roberts et 
al., 2004). For example, Georgia cotton farmers may perceive greater improve-
ments in N efficiency from PA relative to Tennessee farmers because of the poorer 
quality soil (NRCS, 2001) and greater average rainfall (Troeh and Thompson, 
2005) in the major cotton-producing areas of Georgia (typically sandy soil) rela-
tive to Tennessee (upland silt loams). Both soils are susceptible to the leaching 
of N, but less so for the silt loam soil of western Tennessee (NRCS, 2001). with 
greater rainfall and more leachable soils, N deficiencies within cotton fields might 
be more variable and pronounced in Georgia and hence the perceived poten-
tial for precision fertilizer management might be greater. Similarly, perceptions 
of Mississippi and Tennessee precision farmers may differ because of the more 
variable soil (NRCS, 2001) and greater average rainfall (Troeh and Thompson, 
2005) in the major cotton-producing areas of Mississippi (Southern Mississippi 
Valley alluvial soil with greater textural variation) than in Tennessee (NRCS, 
2001). Alternatively, differences in farmer perceptions for P&K among states 
may be muted because of greater difficulty in identifying P&K deficiencies and 
variability in comparison to N (Phillips, 2009; Stevens et al., 2002).
Results
The results for precision farmers’ perceptions about improvements in N and 
P&K efficiency from using PA are summarized below. Further details can be 
obtained from Torbett et al. (2007, 2008).
Perceived improvements in N efficiency
According to the ordered logit regression models, four site-specific information 
technologies significantly increased the perception of improved efficiency in N 
use by PA methods. These were yield monitoring without GPS, management-
zone soil sampling, grid soil sampling and on-the-go sensing. Unexpectedly, 
mapping had a significant negative relationship with the perceived importance 
of PA for improving the efficiency of N.


---

Case study 4 259
Precision farmers who rented a larger portion of the land they farmed perceived 
PA technologies as more important in improving N efficiency than those who 
owned more of the land they farmed. Consistent with the hypothesis above, 
this finding suggests that cotton precision farmers found PA technologies more 
useful for improving knowledge about the spatial N requirements of rented land 
than owned land. In addition, older precision farmers might have recognized the 
benefits of PA in improving N efficiency better than younger precision farmers.
Cotton precision farmers in Georgia and Mississippi were more likely to 
have positive perceptions of improved N efficiency from using PA than those in 
Tennessee. Precision farmers in the other states had perceptions similar to those 
in Tennessee.
Perceived improvements in P&K efficiency in contrast to N efficiency
Four site-specific information technologies were significant in explaining percep-
tions of PA in improving the efficiency of P&K in cotton production. The impli-
cations for mapping, management-zone soil sampling and grid soil sampling are 
similar to those for improving N efficiency. In the case of P&K, however, the use 
of a yield monitor without GPS did not affect perceptions, perhaps because P&K 
deficiencies are not so readily apparent through visual inspection as N deficien-
cies. Thus, yield monitoring without GPS and visual inspection throughout the 
crop season might provide farmers with better spatial knowledge of N deficien-
cies than of P&K deficiencies.
In contrast to the results for N efficiency, remote sensing (aerial and satel-
lite imagery) was a significant factor affecting precision farmers’ perceptions 
of P&K efficiency from using PA. Unexpectedly, precision farmers had a nega-
tive perception of this technology’s importance in improving P&K efficiency. 
Nevertheless, the results for both N and P&K suggest that using high-altitude 
remote sensing to obtain site-specific field information did not increase precision 
farmers’ perceptions of improved N or P&K efficiency. This finding may stem 
from remote sensing of cropped area in the USA being on the decline at the time 
of the survey in 2001 (Griffin et al., 2004). Since that time, high-altitude remote 
sensing has become more popular among US cotton farmers (e.g. InTime, Inc., 
2007; Brown and wesch, 2006).
Many cotton precision farmers in the southeastern USA perform soil testing 
for P and K but not for N. Soil testing for N is usually unreliable because of 
extreme temporal and spatial variation in the N content of southeastern 
USA soil through volatilization, denitrification and leaching (NRCS, 2001). 
Nevertheless, perceptions of the value of management-zone soil sampling and 
grid soil sampling were significant for both N and P&K. The results suggest that 
farmers who used geo-referenced soil sampling to detect within-field variation 
in soil P&K may also have become more aware of, or sensitive to, the variation 
in N requirements.
On-the-go sensing affected precision farmers’ perceptions of PA for improving 
N efficiency but not for improving P&K efficiency. This result was expected 
because on-the-go sensing technology typically measures N deficiencies through 


---

260 Roberts, Larson, English and Torbett
technologies such as GreenSeeker® (Trimble Navigation Limited, 2010). while 
not significant at the 5 per cent level, precision farmers who used on-the-go 
sensing perceived improvements in P&K fertilizer use efficiency at the 10 per cent 
level, suggesting that they may have become more aware of, or sensitive to, the 
variation in P&K when using this N-related technology in their fields.
The perceptions of cotton precision farmers in Georgia and Mississippi were 
different from those in Tennessee for N, but not for P&K. Differences for N 
between Georgia or Mississippi and Tennessee may have resulted from poorer 
quality and more variable soil and greater average rainfall relative to Tennessee, 
providing Georgia or Mississippi cotton precision farmers greater opportunity 
to perceive PA as more useful in improving N efficiency. The lack of significant 
differences in perceptions among states for P&K efficiency might result from the 
greater difficulty in identifying P&K deficiencies and variability relative to N, 
and the greater immobility of P&K in the soils relative to N (Comerford, 2005).
Discussion and conclusions
Substantial variation exists in the benefits and costs of PA. One source of 
variation enters through prescription errors in input recommendations from 
consultants, soil-testing laboratories and government agencies, and another 
comes from differences in within-field variability across fields, farms and regions. 
Consequently, many previous studies on the economic and environmental 
consequences of PA have been either hypothetical in nature (e.g. Batte and 
Ehsani, 2006; Roberts et al., 2006; Mooney et al., 2009; Shockley et al., 2012) 
or experimental cases (e.g. Lambert and Lowenberg-DeBoer, 2000; Swinton 
and Lowenberg-DeBoer, 1998) often conducted at agricultural research facilities 
under better than average farming conditions. One way to obtain broader 
estimates of the economic and environmental consequences of PA has been to 
ask farmers through surveys about their experiences with PA (e.g. Larkin et al., 
2005). These types of surveys are inherently subjective, relying heavily on farmer 
perceptions. Nevertheless, if perceptions are correlated with reality, evaluation 
of farmer perceptions through survey data can provide relevant information 
about the broader economic and environmental consequences of widespread PA 
implementation. Farmer perceptions about PA under a wider range of climatic, 
soil and management conditions than those found at agricultural research 
facilities can help farmers in evaluating the utility of PA technologies. Their 
perceptions may also be useful to agribusinesses in developing PA technologies 
and to policymakers and government agencies interested in encouraging 
production practices that reduce the environmental impact of farming.
we have presented the results of two studies using data from a survey 
conducted in 2001 to evaluate the perceptions of US cotton farmers regarding 
the effects of PA on fertilizer efficiency. Similar follow-up questions were not 
asked in subsequent PA surveys of cotton producers. The usefulness of the data 
from the 2001 survey for improving knowledge about the economic and envi-
ronmental consequences of practising PA suggests we might benefit from more 
current information by including similar questions in future surveys.


---

Case study 4 261
Notwithstanding the passage of time since the 2001 survey, the results 
presented in this case study provide several useful insights that address concerns 
about the negative environmental effects from excessive applications of fertilizer. 
First, results suggest that farmers who used PA perceived improvements in N 
and P&K fertilizer efficiency. If these perceptions correspond with reality, the 
increased efficiency would allow more of the N, P and K fertilizers to be harvested 
with the crop, with less remaining in the soil to run off into surrounding water 
bodies and leach into the groundwater. Second, greater perceptions of improved 
fertilizer efficiency may encourage cotton precision farmers who use yield moni-
tors, geo-referenced soil sampling or on-the-go sensing to continue using these 
technologies to increase fertilizer efficiency relative to conventional farming 
methods. Third, if perceptions are close to reality, cotton precision farmers can 
achieve the greatest increase in fertilizer efficiency from the site-specific manage-
ment of rented land, providing greater environmental benefits for society than 
if site-specific management of rented land were neglected. The results suggest 
that Extension personnel and others interested in reducing the negative envi-
ronmental impacts of excessive use of crop fertilizers might want to develop 
programmes to stabilize rental agreements and promote PA on rented land 
where the greatest perceived benefit from improved efficiency can be achieved.
Acknowledgements
The authors thank Cotton Incorporated and the Agricultural Experiment Stations 
of the Land Grant Universities involved in the 2001 Cotton Incorporated survey 
– Auburn University, University of Florida, University of Georgia, Mississippi 
State University, North Carolina State University, and University of Tennessee 
– for funding this research.
References
Ag Leader Technology (2004) ‘Product history’, Ag Leader Technology, Ames, IA, 
USA. Available online at <www.agleader.com/about> (accessed 1 September 2011).
Batte, M. T. and Ehsani, M. R. (2006) ‘The economics of precision guidance 
with auto-boom control for agricultural sprayers’, Computers and Electronics in 
Agriculture, 53, 28–44.
Brown, T. and wesch, R. (2006) ‘Opti-grow aerial imagery’, in D. Richter (ed.) 
Proceedings of the Beltwide Cotton Conferences, 2006, Memphis, TN: National 
Cotton Council of America, pp. 2293–4.
Cochran, R. L., Roberts, R. K., English, B. C., Larson, J. A., Goodman, w. R., 
Larkin, S. R., Marra, M. C., Martin, S. w., Paxton, K. w., Shurley, w. D. and 
Reeves, J. M. (2006) ‘Precision farming by cotton producers in eleven states: 
results from the 2005 southern precision farming survey’, Research Report 01-06, 
Department of Agricultural and Resource Economics, University of Tennessee, 
Knoxville, TN, USA.
Comerford, N. B. (2005) ‘Soil factors affecting nutrient bioavailability’, in 
H.  BassiriRad (ed.), Nutrient Acquisition by Plants: An Ecological Perspective, 
New York: Springer, pp. 1–11.


---

262 Roberts, Larson, English and Torbett
Cothren, J. S. and Oosterhuis, D. M. (2009) ‘Plant growth regulators in cotton’, in 
J. M. Stewart, D. M. Oosterhuis, J. J. Heitholt and J. R. Mauney (eds), Physiology 
of Cotton, New York: Springer, pp. 289–303.
Daberkow, S. G., Fernandez-Cornejo, J. and Padgitt, M. (2002) ‘Precision agri-
culture technology diffusion: Current status and future prospects’, in P. C. 
Robert, R. H. Rust and w. E. Larson (eds) Proceedings of the Sixth International 
Conference on Precision Agriculture and Other Precision Resources Management, 
Minneapolis, MN, 14–17 July, Madison, wI: American Society of Agronomy, 
Crop Science Society of America and Soil Science Society of America (unpagi-
nated CD-ROM).
Durrence, J. S., Thomas, D. L., Perry, C. D. and Vellidis, G. (1999) ‘Preliminary 
evaluation of commercial yield monitors: the 1998 season in south Georgia’, in C. 
P. Dugger and D. A. Richter (eds) Proceedings of the Beltwide Cotton Conferences, 
1999, Memphis, TN: National Cotton Council America, pp. 366–72.
Economic Research Service (ERS) (2010) ‘Commodity cost and returns: methods’, 
US Department of Agriculture, 3 May. Available online at <www.ers.usda.gov/
data/costsandreturns/methods.htm> (accessed 2 June 2011).
Economic Research Service (ERS) (2011) ‘Commodity cost and returns: data’, 
US Department of Agriculture, 25 May. Available online at <www.ers.usda.gov/
Data/CostsAndReturns/testpick.htm#recent> (accessed 2 June 2011).
Griffin, T. w., Lowenberg-DeBoer, J., Lambert, D. M., Peone, J., Payne, T. and 
Daberkow, S. G. (2004) ‘Adoption, profitability, and making better use of preci-
sion farming data’, Staff Paper 04-06, Department of Agricultural Economics, 
Purdue University, west Lafayette, IN.
InTime, Inc. (2007) ‘History of the company’. Available online at <www.gointime.
com/about_history.jsp> (accessed 12 February 2007).
Lambert, D. M. and Lowenberg-DeBoer, J. (2000) ‘Precision agriculture profit-
ability review’, Site Specific Management Center, School of Agriculture, Purdue 
University, west Lafayette, IN, 15 September. Available online at <http://agricul-
ture.purdue.edu/SSMC/Frames/newsoilsX.pdf> (accessed 17 July 2012).
Larkin, S. L., Perruso, L., Marra, M. C., Roberts, R. K., English, B. C., Larson, J. A., 
Cochran, R. L. and Martin, S. w. (2005) ‘Factors affecting perceived improve-
ments in environmental quality from precision farming’, Journal of Agricultural 
and Applied Economics, 37, 577–88.
Larson, J. A. (1992) An Economic Analysis of the Sequential Decision Problem for 
Irrigated Cotton Production in Southwest Oklahoma, unpublished PhD disserta-
tion, Oklahoma State University.
Larson, J. A., Roberts, R. K., English, B. C., Cochran, R. L. and wilson, B. S. 
(2005) ‘A computer decision aid for the cotton yield monitor investment deci-
sion’, Computers and Electronics in Agriculture, 48, 216–34.
Lowenberg-DeBoer, J. (1999) ‘Risk management potential of precision farming 
technologies’, Journal of Agricultural and Applied Economics, 31, 275–83.
Mangold, G. (1997) ‘How many monitors?’, Ag Innovator News, 5.3, 2.
Mooney, D. F., Larson, J. A., Roberts, R. K. and English, B. C. (2009) ‘Evaluating 
investments in variable rate technology for agricultural sprayers in cotton produc-
tion’, Journal of the American Society of Farm Managers and Rural Appraisers, 
31, 177–88.
Mooney, D. F., Roberts, R. K., English, B. C., Lambert, D. M., Larson, J. A., 
Velandia, M., Larkin, S. L., Marra, M. C., Martin, S. w., Mishra, A., Paxton, 
K. w., Rejesus, R., Segarra, E., wang, C. and Reeves, J. M. (2010) ‘Precision 


---

Case study 4 263
farming by cotton producers in twelve southern states: results from the 2009 
summary’, Research Series, 10–02, Department of Agricultural and Resource 
Economics, The University of Tennessee, Knoxville, TN, USA.
National Agricultural Statistics Service (NASS) (2003) ‘Crop production 2002 
summary’, US Department of Agriculture, January. Available online at <http://
usda.mannlib.cornell.edu/usda/nass/CropProdSu//2000s/2003/CropProd 
Su-01-10-2003.pdf> (accessed 2 June 2011).
National Agricultural Statistics Service (NASS) (2009) 2007 Census of Agriculture, 
washington DC: US Department of Agriculture.
National Agricultural Statistics Service (NASS) (2010) ‘Acreage’, US Department of 
Agriculture, June 30. Available online at <http://usda.mannlib.cornell.edu/usda/
current/Acre/Acre–06–30–2011.pdf> (accessed 2 June 2011).
National Agricultural Statistics Service (NASS) (2011) ‘Crop production 2010 
summary’, US Department of Agriculture, January. Available online at 
<http://usda.mannlib.cornell.edu/usda/nass/CropProdSu//2010s/2011/
CropProdSu–01–12–2011_revision.pdf> (accessed August 2013).
National Resources Conservation Service (NRCS) (2001) 1997 National Resources 
Inventory (Revised December 2000), washington, DC: US Department of 
Agriculture (CD-ROM).
Phillips, S. (2009) ‘Nutrient deficiencies in cotton’, International Plant Nutrition 
Institute, Presentation at the Louisiana Agricultural Technology and Management 
Conference, Alexandria, LA, February. Available online at <http://www.laca1.
org/Presentations/2009/Cotton%20Deficiency%20Symptoms.pdf> (accessed 17 
May 2012). 
Roades, J. P., Beck, A. D. and Searcy, S. w. (2000) ‘Cotton yield mapping: Texas 
experiences in 1999’, in C. P. Dugger and D. A. Richter (eds) Proceedings of the 
Beltwide Cotton Conferences, 2000, Memphis, TN: National Cotton Council of 
America, pp. 404–7.
Roberts, R. K., English, B. C., Larson, J. A., Cochran, R. L., Goodman, w. R., 
Larkin, S. L., Marra, M. C., Martin, S. w., Shurley, w. D. and Reeves, J. M. 
(2002) ‘Precision farming by cotton producers in six southern states: results from 
the 2001 southern precision farming survey’, Research Report 0302, Department 
of Agricultural Economics, University of Tennessee, Knoxville, TN.
Roberts, R. K., English, B. C., Larson, J. A., Cochran, R. L., Goodman, w. R., 
Larkin, S. L., Marra, M. C., Martin, S. w., Shurley, w. D. and Reeves, J. M. (2004) 
‘Adoption of site-specific information and variable rate technologies in cotton preci-
sion farming’, Journal of Agricultural and Applied Economics, 36, 143–58.
Roberts, R. K., English, B. C. and Larson, J. A. (2006) ‘The variable-rate input 
application decision for multiple inputs with interactions’, Journal of Agricultural 
and Resource Economics, 31, 391–413.
Shockley, J., Dillon, C. R., Stombaugh, T. and Shearer, S. (2012) ‘whole-farm 
analysis of automatic section control for agricultural machinery’, Precision 
Agriculture, 13, 411–20.
Stevens, G., Motavalli, P., Scharf, P., Nathan, M. and Dunn, D. (2002) ‘Crop 
nutrient deficiencies and toxicities’, University of Missouri-Columbia Extension, 
College of Agriculture Food and Natural Resource Plant Protection Programs 
IPM1016. Available online at <http://ipm.missouri.edu/ipm_pubs/ipm1016.
pdf> (accessed 23 May 2013).
Swinton, S. M. and Lowenberg-DeBoer, J. (1998) ‘Evaluating the profitability of 
site-specific farming’, Journal of Production Agriculture, 11, 439–46.


---

264 Roberts, Larson, English and Torbett
Torbett, J. C., Roberts, R. K., Larson, J. A. and English, B. C. (2007) ‘Perceived 
importance of precision farming technologies in improving phosphorus and 
potassium efficiency in cotton production’, Precision Agriculture, 8, 127–37.
Torbett, J. C., Roberts, R. K., Larson, J. A. and English, B. C. (2008) ‘Perceived 
improvements in nitrogen fertilizer efficiency from cotton precision farming’, 
Computers and Electronics in Agriculture, 64, 140–8.
Trimble Navigation Limited (2010) ‘Nitrogen/defoliant/plant growth regulator: 
GreenSeeker RT200’. Available online at <http://www.greenseeker.com/green-
seeker-RT200.html> (accessed 1 September 2011).
Troeh, F. M. and Thompson, L. M. (2005) Soils and Soil Fertility, 6th edn, Ames, 
IA: Blackwell Publishing.
wolak, F. J., Khalilian, A., Dodd, R. B., Han, Y. J., Keshkin, M., Lippert, R. M. and 
Hair, w. (1999) ‘Cotton yield monitor evaluation, South Carolina: year 2’, in C. 
P. Dugger and D. A. Richter (eds) Proceedings of the Beltwide Cotton Conferences, 
1999, Memphis, TN: National Cotton Council America, pp. 361–4.
