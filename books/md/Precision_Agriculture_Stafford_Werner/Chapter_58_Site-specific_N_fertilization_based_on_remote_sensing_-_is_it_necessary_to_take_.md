# Site-specific N fertilization based on remote sensing - is it necessary to take yield variability into account?

*Source: Precision Agriculture (Stafford & Werner), pages 354-361*

Site-specific N fertilization based on remote sensing - is it
necessary to take yield variability into account?
A. Link and J. Jasper
Hydro Agri, Research Centre Hanninghof, Hanninghof 35, D-48249 Dülmen, Germany
axel.link@hydro.com
Abstract
Site-specific N fertilization is one of the main objectives in precision agriculture. Several
approaches are described to derive optimum N recommendations for every spot in the field.
Methods based on soil and yield data are used as well as methods of plant analysis, e. g. canopy
reflectance measurement.
The data of 31 N response trials with winter wheat were used to investigate the correlations
between optimum N rate on the one hand and yield data and spectral reflectance data on the other.
By running a simulation where the yield functions of the N response trials represent 31 equally
sized areas within a heterogeneous field, it was examined whether N recommendations based on
spectral reflectance could be improved by taking yield data into account. Within the simulation,
the suitability of three linear models - based on yield, canopy reflectance and a combination of yield
and canopy reflectance respectively - to predict optimum N fertilization was tested.
Variable N strategies solely based on yield variability have shown no superiority compared to
uniform application. Spectral canopy reflectance measurements allowed appropriate
recommendations for variable rate nitrogen application that could only slightly be improved by
taking yield data into account.
Keywords: nitrogen, variable rate application, yield, plant analysis, remote sensing
Introduction
Site-specific N fertilization is one of the main objectives in precision agriculture. Due to the
importance of nitrogen in plant nutrition, its influence on crop yield and quality and its mobility
in soils, it is expected that optimised variable N application within a field would improve the
economic and environmental outcome of production systems (Østergaard, 1997).
In many approaches to site-specific N application, the field is divided into management units based
on yield data (historical yield data and expected yield of the recent crop) and/or soil characteristics
(Peters et al., 1999; Mulla & Bhatti, 1997). Restrictions on the use of these methods are the time-
consuming and costly acquisition of soil data with high spatial resolution (Dampney & Goodlass,
1997) and the fact that temporal variability cannot be considered by working with permanent
management zones. Plant analysis allows estimation of the actual nutrition status of crops and can
therefore be used for decision support of optimum nitrogen management (Meynard et al., 1997;
Lemaire et al., 1997). If remote sensing techniques, e. g. canopy reflectance measurements, are
used this offers the opportunity of efficient data acquisition with high spatial and temporal
resolution (Baret & Fourty, 1997).
Yield information is not essential for decision support systems based on plant analysis.
Nevertheless, yield maps are seen as important background information for spatial N
recommendations (Haahr et al., 1999). This is due to the fact that the total nitrogen demand of a
crop is related to its yield. The investigation presented in this paper was conducted to test if N
recommendations based on remote sensing technologies that use methods of plant analysis can be
improved by taking yield information into account.
Precision Agriculture
353


---

Materials and methods
Experimental data
The investigation was based on 31 N response trials with winter wheat conducted at different
locations in Germany in 1999, 2000 and 2001. The experimental design included 6 different N
treatments with four replications in 1999 and 2000 and 7 different N rates with four replications
in 2001 respectively. N supply varied within a range from 0 to 380 kg N/ha. For each trial, a yield
response curve (2nd order polynomial, see Figure 1) was calculated.
The yield functions Yi(x) = ai + bix + cix2 were used to derive the following agronomic
characteristics: 
N rate for maximum yield (Nmax): maximum of the yield response curve (x-coordinate)
(1)
maximum yield (Ymax): maximum of the yield response curve (y-coordinate)
Ymaxi,a = Yi(Nmaxi,a)
(2)
economic N-optimum (Nopt): maximum of the yield response curve (x-coordinate) with
N price p (p = 0.045; i.e. 11 €/dt grain, 0.5 €/kg N) considered
(3)
optimum yield (Yopt): y-coordinate of the yield response curve at economic N-optimum
Yopti = Yi(Nopti)
(4)
354
Precision Agriculture
Y(x) = -0.00008x2 + 0.04392x + 4.7088
4
5
6
7
8
9
10
11
0
100
200
300
400
N application (kg ha-1)
yield (t ha  -1)
Figure 1.Yield response curve and yield function (example).
i
i
i
c
p
b
Nopt
2
−
−
=
 
i
i
a
i
c
b
Nmax
2
,
−
=
 


---

At growth stage 31/32, canopy reflectance of the crop stand was measured with a multispectral
scanner (Lammel et al., 2001). The spectral index (S1, unit-less value) delivered by the sensor
depends on chlorophyll content and biomass of the crop and therefore reflects the actual N content
of the crop stand (Reusch, 1997). Spectral reflectance measurements were carried out on a
treatment of each trial that had received a uniform first N application rate similar to farm practice.
Simulation of within-field variability
Sub-sites within a heterogeneous field are characterized by specific yield functions (Peters et al.,
1999; Haahr et al., 1999). Assessment of site-specific fertilizer management strategies and of the
suitability of spatial information requires knowledge of the response curve of each sub-field in an
inhomogeneous field. This knowledge in most cases is not available. To collect the information is
time-consuming, labour-intensive, and results are likely to be specific to the field where the trials
have been conducted (Matthews & Blackmore, 1997). Dampney & Goodlass (1997) have shown
that within-field variation in soil and crop nitrogen dynamics is as great as between field variation.
Therefore the assessment was carried out using a simulated field based on the field trial data
described above. It was assumed that the field was split into 31 parts of equal size. The growth
conditions within the sub-fields were assumed to be uniform and were characterized by the 31
individual yield response curves (Figure 2).
The simulated field with known variability based on real data was used to investigate the suitability
of three linear regression models to predict optimum N fertilization. The input data tested in the
models were yield (Model 1), spectral index of canopy reflectance (Model 2) and a combination
of maximum yield and canopy reflection (Model 3) respectively. The models are described by the
following equations:
Model 1: Nopt = a + b * Ymax
(5)
Model 2: Nopt = a + b * S1
(6)
Model 3: Nopt = a + b * S1 + c * Ymax
(7)
Precision Agriculture
355
 
Figure 2. Scheme of the simulated field.


---

Results
N response trials
Table 1 shows the data describing the yield functions, the derived economic N-optimum and
optimum yield and the values of the sensor measurements for all 31 N response trials. The dataset
is characterized by great variation in N response, a prerequisite for the simulation of a
356
Precision Agriculture
Table1. Data used for model calculation (N-response on different sites).
Trial-No.
Yield at 0 N 
Ymax 
Nmax 
Yopt 
Nopt 
S1
(t ha-1)
(t ha-1)
(kg ha-1)
(t ha-1)
(kg ha-1)
1
5.592
11.003
270.4
10.935
240.0
20.46
2
3.330
10.468
359.7
10.376
319.0
19.15
3
5.067
9.779
290.6
9.689
250.3
21.02
4
2.144
5.810
276.9
5.704
229.8
21.92
5
2.183
8.327
343.9
8.229
300.6
20.84
6
4.314
9.102
281.0
9.019
243.9
20.88
7
4.872
11.417
293.9
11.350
264.2
21.00
8
4.737
8.525
217.8
8.461
189.7
20.96
9
5.347
11.964
276.6
11.906
250.6
22.93
10
6.088
12.425
313.5
12.347
278.6
21.75
11
3.147
10.286
319.9
10.213
287.6
21.39
12
5.934
11.239
261.3
11.174
232.3
22.34
13
4.376
10.045
218.8
10.002
199.8
22.28
14
7.027
10.487
185.8
10.436
163.4
22.45
15
5.664
10.173
243.5
10.106
213.9
23.22
16
3.311
10.761
353.3
10.676
315.6
21.32
17
7.523
11.523
207.1
11.469
182.9
22.61
18
5.330
10.697
270.9
10.628
240.1
21.86
19
5.204
8.992
285.9
8.883
237.4
21.91
20
5.112
10.452
250.7
10.392
224.2
20.77
21
5.971
10.108
260.9
10.025
223.9
23.28
22
6.720
10.204
239.4
10.121
202.4
22.04
23
8.746
9.694
192.5
9.496
104.5
24.06
24
7.386
9.882
223.1
9.781
178.2
22.56
25
8.644
10.691
193.9
10.598
152.6
24.07
26
5.478
11.337
244.7
11.285
221.7
22.57
27
6.981
9.097
146.4
9.045
123.6
23.07
28
6.750
11.076
260.9
10.996
225.5
23.38
29
3.582
10.461
307.9
10.391
276.9
21.78
30
3.217
9.068
261.4
9.008
235.2
21.36
31
7.034
10.458
183.5
10.408
161.4
23.18
Average
5.380
10.179
259.2
10.102
224.83
22.01
Minimum
2.144
5.810
146.4
5.704
104.5
19.15
Maximum
8.746
12.425
359.7
12.347
319.0
24.06


---

heterogeneous field. Optimum N rates were between 104.5 kg N/ha and 319.0 kg N/ha. Compared
to the fertilizer amount, the variability of maximum yields was relatively small (most of the values
were in a range between 8 t/ha and 11.5 t/ha).
General relationships
The results of the N response trials showed that the optimum N rate was not related to the yield
obtained (Figure 3). Higher yielding fields or areas within a field did not necessarily require higher
N fertilizer rates.
There was a relationship between the spectral index S1 and optimum N rate. The higher the spectral
index was, i.e. the higher the actual N content of the crop stand, the lower was the N fertilizer
amount needed to reach the economic optimum yield (Figure 4).
Precision Agriculture
357
y = 4,2452x + 183,6
R2 = 0,0102
50
100
150
200
250
300
350
5
6
7
8
9
10
11
12
13
maximum yield (t ha-1)
economic N-optimum (kg ha   
-1) . 
Figure 3. Relationship between economic optimum N rate and maximum yield (Ymax).
p
y
(
g
)
y = -32,63x + 943,06
R2 = 0,49
50
100
150
200
250
300
350
18
19
20
21
22
23
24
25
Spectral index S1
economic N-optimum (kg ha   
-1).
Figure 4. Relationship between optimum N rate and spectral index.


---

Model application
The ability of the three models to give N recommendations that match with the economic optimum
is shown in Figure 5. Using Model 1 that is solely based on yield information the derived N
recommendation did not show a significant relationship to the economic N-optimum. Compared
with this, the relationship between recommendations based on plant analysis (Model 2) and N
optimum was characterized by a r2 value of 0.49 and was highly significant (significance level 
α = 0.1 %). Using yield information in addition to plant analysis resulted in a slight increase of
the coefficient of determination (r2 = 0.54).
Discussion
The yield functions derived from the trial data used in this investigation showed a distinct response
to N fertilization that also can be found within heterogeneous fields (Dampney & Goodlass, 1997).
Therefore, model calculations based on this dataset are suitable to assess methods for site-specific
nitrogen management.
The results confirm that there is no general relationship between yield and optimum N fertilizer
amount. Although the final yields of the sub-sites were used as input data for the model calculations
- a data quality that is not achievable when making real decisions - the results showed that N
recommendations solely based on yield information in most cases will miss optimum N rates. This
is due to the fact that yields are affected by many factors and that variables that may explain yield
variability are different between years and across fields (Mallarino et al., 1999).
Hoskinson et al. (1999) conclude that for reliable and accurate site-specific crop nutrient
recommendations tools are needed that consider spatial variability as well as temporal variability
of crop nutrient requirements. Estimation of the crop nutrient status by methods of plant analysis
within the growing season and with high spatial resolution is an opportunity to meet this
requirement. The investigation presented in this paper shows a highly significant relationship
between spectral measurements of canopy reflectance and optimum N fertilizer rates. As
demonstrated by the model calculations this allows improved site-specific N application. Using
yield information as supplementary input data in general will not lead to further optimisation.
358
Precision Agriculture
0,02
0,49
0,54
0
0,1
0,2
0,3
0,4
0,5
0,6
0,7
Model 1
(n.s.)
Model 2
***
Model 3
***
r² to economic N-optimum
Figure 5. Coefficients of determination of Nopt prediction based on the three models.


---

Conclusion
Decisions on site specific N application rates that are solely based on yield information cannot
succeed. Measurements of the N uptake of the crop based on canopy reflectance are applicable to
the calculation of optimum N rates for site-specific fertilization. Additional use of yield
information improved the prediction only to a small extent. Considering that in the model
calculations the final yield was known this seems not to be important for practical use.
References
Baret, F. and Fourty, Th. 1997. Radiometric estimates of nitrogen status of leaves and canopies. In: Diagnosis
of the nitrogen status in crops, ed. G. Lemaire, Springer-Verlag, Berlin Heidelberg, pp. 201-227.
Dampney, P. M. R. and Goodlass, G. 1997. Quantifying the variability of soil and plant nitrogen dynamics
within arable fields growing combinable crops. In: Precision Agriculture ‘97: Proceedings of the 1st
European Conference on Precision Agriculture, ed. J. V. Stafford, BIOS Scientific Publishers Ltd, Oxford,
UK, pp. 219-226.
Haahr, V., Jørgensen, R. N., Jensen, A. and Overgaard, J. 1999. A method for optimal site-specific nitrogen
fertilisation. In: Precision Agriculture ‘99: Proceedings of the 2nd European Conference on Precision
Agriculture, ed. J. V. Stafford, Sheffield Academic Press Ltd, Sheffield, UK, pp. 709-718.
Hoskinson, R. L., Hess, J. R. and Alessi, R. S. 1999. Temporal changes in the spatial variability of soil nutrients.
In: Precision Agriculture ‘99: Proceedings of the 2nd European Conference on Precision Agriculture, ed.
J. V. Stafford, Sheffield Academic Press Ltd, Sheffield, UK, pp. 61-70.
Lammel, J., Wollring, J. and Reusch, S. 2001. Tractor based remote sensing for variable nitrogen fertilizer
application. In: Plant nutrition - Food security and sustainability of agro-ecosystems, eds.W.J. Horst et al.,
Kluwer Academic Publishers, Dordrecht, Netherlands, pp. 694-695.
Lemaire, G., Plénet, D. and Grindlay, D. 1997. Leaf N content as an indicator of crop N nutrition status. In:
Diagnosis of the nitrogen status in crops, ed.G. Lemaire, Springer-Verlag, Berlin Heidelberg, pp. 189-199.
Mallarino, A. P., Oyarzabal, E. S. and Hinz, P. N. 1999. Interpreting within-field relationships between crop
yields and soil and plant variables using factor analysis. Precision Agriculture 1 15-22.
Matthews, R. and Blackmore, S. 1997. Using crop simulation models to determine optimum management
practices in precision agriculture. In: Precision Agriculture ‘97: Proceedings of the 1st European
Conference on Precision Agriculture, ed. J. V. Stafford, BIOS Scientific Publishers Ltd, Oxford, UK, pp.
413-420.
Meynard, J. M., Aubry, C., Justes, E. and Le Bail, M. 1997. Nitrogen Diagnosis and decision support. In:
Diagnosis of the nitrogen status in crops, ed. G. Lemaire, Springer-Verlag, Berlin Heidelberg, pp. 147-
161.
Mulla, D. J. and Bhatti, A. U. 1997. An evaluation of indicator properties affecting spatial patterns in N and
P requirements for winter wheat yield. In: Precision Agriculture ‘97: Proceedings of the 1st European
Conference on Precision Agriculture, ed. J. V. Stafford, BIOS Scientific Publishers Ltd, Oxford, UK, pp.
145-153.
Østergaard, H. S. 1997. Agronomic consequences of variable fertilization. In: Precision Agriculture ‘97:
Proceedings of the 1st European Conference on Precision Agriculture, ed. J. V. Stafford, BIOS Scientific
Publishers Ltd, Oxford, UK, pp. 315-320.
Peters, M. W., James, I. T., Earl, R. and Godwin, R. J. 1999. Nitrogen management strategies for precision
farming. In: Precision Agriculture ‘99: Proceedings of the 2nd European Conference on Precision
Agriculture, ed. J. V. Stafford, Sheffield Academic Press Ltd, Sheffield, UK, pp. 719-727.
Reusch, S. 1997. Entwicklung eines reflexionsoptischen Sensors zur Erfassung der Stickstoffversorgung
landwirtschaftlicher Kulturpflanzen. (Development of an optical sensor for detection of the nitrogen status
of agricultural crops). Forschungsbericht Agrartechnik, 303 156.
Precision Agriculture
359
