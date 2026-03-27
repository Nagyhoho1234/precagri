# Methods to define confidence intervals for kriged values: application to precision viticulture data

*Source: Precision Agriculture (Stafford & Werner), pages 522-527*

Methods to define confidence intervals for kriged values:
application to precision viticulture data
J.-N. Paoli1, B. Tisseyre1, O. Strauss2 and J.-M. Roger3
1Agricultural Engineering University of Montpellier, France
2LIRMM Montpellier, France
3CEMAGREF Montpellier, France
paoli@ensam.inra.fr
Abstract
In Precision Viticulture, the increasing number of information sources calls for methods to combine
them and to generate information for professionals. Each data is located on its own geographical
support, and geostatistics are mostly used to produce estimates on a common grid. Estimated values
have to be associated with confidence intervals; using kriging variance to compute them is
generally considered to be efficient. This paper discusses this approach and presents two original
methods to compute confidence intervals without using kriging variance. These methods are based
on iterations of the kriging step, and take into account inaccuracy of variogram estimation or
measurement variance. They have been applied to yield data. Results have been compared to those
obtained with kriging variance.
Keywords: precision viticulture, geostatistics, confidence intervals, variogram cloud, bootstrap
Introduction
Professionals (such as farmers or consultants) who work in the field of agriculture and more
specifically of viticulture will have access to an increasing number of information sources (yield
maps, sugar rate maps, remote sensing images...). The precision and the resolution of these data
are variable, and the major problem is to combine them in order to define homogeneous zones
within fields or to compute data that could be used by professionals, such as “potentially qualitative
zones of vintage” (Bramley, 2001; Tisseyre et al, 2001).
Because data are usually neither similarly nor regularly distributed on the map, computation of
homogeneity criteria becomes intricate. To overcome this problem, geostatistics and kriging
methods are extensively used to transform irregularly to regularly distributed data. A common grid
is defined and data are interpolated to provide an estimated value on each node of the grid for each
considered source. It is, now, essential to characterize the quality of this new kriged map. Users
usually admit that kriging variance could be used to compute an estimate of the standard deviation
of the kriged data. This approach has to be discussed.
Kriging variance depends on the variogram and on the configuration of sampling design (Journel
and Huigbregts, 1978; Arnaud and Emery, 2000). With high-resolution data (such as yield data),
kriging variance is close to nugget effect, which can be observed in the variogram. However,
kriging variance does not take into account inaccuracy of variogram estimation, which could
widely influence the estimation process. Moreover, the choice of the function that is used to model
the variogram can bias the estimated value of the variance.
It is clear that the kriging procedure is based on the underlying hypothesis that measurement error
is uniformly distributed on the field. Although, a variogram computed on the half of a field can
be significantly different from the one computed on the other half. Usually, this difference is given
to be due to computation or sampling noise. With intensive data sets, block kriging could be applied
in order to eliminate this noise. But this difference can also be explained by local variations of
Precision Agriculture
521


---

measurement error. To discard this information can alter the sough after segmentation of the field
into different homogeneous regions. We aim to compute this information to give the accuracy of
the kriging procedure, according to local measurement variances.
This work presents two methods that take into account inaccuracy of variogram estimation and
variations of measurement error. These two methods are based on iterations of an ordinary kriging
procedure, and provide a variance for each estimated value on the grid. The values and variances
provided by our methods are compared to those one give by “ordinary kriging” method.
Materials and method
Experimental field
Our experimental vineyard is an area of Syrah variety trained in Royat cordon. Stocks are 8 years
old (density of 4000 stocks ha-1), and trained to a height of 1.7 m. This area of 1.2 ha is on the
“Clape limestone massif”. Grape yield are measured in 2001 using an on-line sensor mounted on
a grape-harvesting machine (Pellenc S.A.). The generated database includes 2400 yield values.
Figure 1 shows the yield variability measured by the grape-harvesting machine. In a first
experiment, we have divided the field in two parts (north and south). Figure 2 shows that there is
a significant difference between the variogram computed for the north field and the variogram
computed for the south field.
Test protocol
The database was divided into two sets. 600 points were randomly assigned to the training set while
the remaining 1800 points were used to build a test set. The random assignment process consists
in dividing each row into groups of four successive measurements and to randomly select the
training point. (Figure 3).
Training points are used to estimate yield data and standard deviation on each point of the test set.
The estimation is performed using three different processes : “ordinary kriging”-, “variogram
cloud”-, and “bootstrap” method.
522
Precision Agriculture
13
12
11
10
9
8
7
6
5
4
3
2
1
0
Figure 1. Grape yield map (t ha-1), first view of the yield with a simple interpolation method
(Inverse Distance weighting).


---

The comparison of the accuracy of those three methods is done in two steps :
•
The first test consists in comparing the estimation of the yield with the real data of the test base.
This comparison uses the computation of Root Mean Squared Errors (RMSE) for each method.
•
The second test, aimed at verifying that the estimated variance was correlated to the error
between estimated values and real values. To perform this test, the test set is divided into several
groups with homogeneous predicted variance. Then, we compute RMSE for each group and
compare it to the predicted variance.
Variogram cloud method
This method aims to take into account the inaccuracy of the variogram estimation.
The variogram cloud (Figure 4a) is a scatter plot of the individual semi variance value for each pair
of points against lag distance, and shows the spread of values at different lags. For each lag, we
compute upper and lower quartiles of this cloud to obtain an upper and lower variogram. We use a
parametric function (1) to model each variogram. (C0-0.25,C1-0.25) are the parameters of the function
for the lower quartile and (C0-0.75,C1-0.75) are the parameters for the upper quartile (figure 4b).
(exponential model)
(1)
Any variogram modeled by the function (1) can be provided by randomly selecting the values of
C0 and C1 with
Precision Agriculture
523
Variogram estimated over 
the north of the field 
0 
60
10 
lag (m) 
semi variance  
Variogram estimated over 
the south of the field 
Figure 2. Local experimental variograms.
Test set 
Database (nth row) 
Training set 
Group of  
4 measurements 
Drawn  
point 
Figure 3. Division of the database into a test set and a training set.
0
1
)
1(
)
(
C
e
C
d
f
r
d
+
−
=
−
 
75
.0
,0
0
25
.0
,0
C
C
C
≤
≤
, 
75
.0
,1
1
25
.0
,1
C
C
C
≤
≤
 (and 
0
1
C
C ≥
), 
26
=
r
(fixed) 


---

We have generated 100 different values of C0 and C1. We then used each function for estimating
the kriged values of the test set.
Bootstrap method
This method aims to give the accuracy of the kriging procedure, according to local measurement
variances.
In (Whelan et al, 2001), the authors propose to compute a local variogram on the neighborhood
of each estimated point. Nugget effects given by each local variogram should estimate
measurement variance. However, the model given by such a method is too complex and requires
specific software such as VESPER (Whelan et al, 2001).
If a single model is considered as representative enough of all the parts of the field, a method to
test the estimation process could be useful. “Bootstrap” method provides such kind of test
(Lecoutre and Tassi, 1987). This method is based on iterated random sub-sampling. All sub samples
are roughly similar, and differences between them is attributed to measurement variance.
One hundred different sub-samples were drawn using the Bootstrap method (figure 2). Then, the
kriging procedure was repeated using:
•
the sub-samples
•
the variogram computed from the points of the training set and used for ordinary kriging.
Results and discussion
The RMSE computed from all the points are similar for all the tested methods (ordinary kriging
method, variogram cloud method, bootstrap method). So, our methods do not influence the overall
accuracy of the kriging procedure.
Figure 5 shows for each method the relation between standard deviations and RMSE. On figure
5a, each graph point describes a group of estimated values characterized by homogeneous kriging
standard deviations and heterogeneous squared errors. The result is a poor correlation between
kriging standard deviation and RMSE. In our study case, standard deviations obtained by the
variogram cloud method (Figure 5b) and by the bootstrap method (Figure 5c) are better correlated
with RMSE.
The best correlation is given by the Bootstrap method. Figure 5c shows a linear relation between
a standard deviation value and the RMSE computed from all the points characterized by this value.
Moreover, maps of means and standard deviations (figure 6) are spatially consistent. The mean map
is smoother than the yield map, but different yield zones are correctly defined.
524
Precision Agriculture
Upper quartile  
of the variogram cloud
Lower quartile  
of the variogram cloud
Generated function 
r
C1
C0
b)
0 
95
15
35 
0 
a)
95
lag (m) 
lag (m) 
semi variance  
semi variance  
Figure 4. a) variogram cloud, b) Modeling step: Generation of several variograms, according to
the variogram cloud.


---

The standard deviation map highlights transition zones and homogeneous areas. The variogram
cloud method seems to be less efficient. This method should be tested on “medium resolution” data
(100-200 points/ha), which may generate very inaccurate variograms. But applying the method on
this type of data may require improvements of the modeling step (choice of the percentiles, of the
parametric functions...).
Precision Agriculture
525
1.2
0 
3.5 
3.2
2 
RMSE  (T.ha-1) 
R2=0.25
standard deviation (T.ha-1)
a)
0
3.5 
RMSE (t.ha-1) 
R2=0.70
standard deviation (t.ha-1)
b)
3.5
RMSE (t.ha-1) 
0
1.2
R2=0.99 
standard deviation (t.ha-1) 
c)
Figure 5.Correlation between RMSE and standard deviations estimated by:a)the ordinary kriging
method, b) the variogram cloud method, c) the Bootstrap method.
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
Mean (t.ha-1) 
Standard deviation (t.ha-1) 
13
12
11
10
9
8
7
6
5
4
3
2
1
0
1.2
1.1
1.0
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
Figure 6. Method 2 -Yield mean and standard deviation Maps (interpolated).


---

Conclusion
In order to combine heterogeneous data (such as Precision Viticulture data), geostatistics can be
used to estimate each data onto a common grid. But the accuracy of this estimation has to be
evaluated and the use of kriging variance is not efficient on high-resolution data. To solve this
problem, two original methods, based on iterations of the kriging step, have been developed. The
first uses different variograms estimated from the variogram cloud. The second is based on a
bootstrap approach. Results of iterations are used to compute means and standard deviations for
each estimated point. Results were compared to those given by the classical kriging procedure on
precision viticulture data sets.
Based on our data, these two methods show promising results. The first one should be developed
to be applied to medium resolution data. The second one could be used to treat high-resolution data
before combining them. Our future work is dedicated to the use of those estimated values to provide
a segmentation of the field into homogeneous regions. Our methods will allow definition of a
region growing segmentation process that could use estimation of uncertainty.
References
Arnaud, M.,Emery, X., 2000, Estimation et interpolation spatiale, méthodes déterministes et méthodes
géostatistiques, (Spatial estimation and interpolation, deterministic and geostatistic methods) Hermes
Science Publications eds, Paris, France, 221 p
Bramley, R.G.V., 2001, A protocol for winegrape yield maps. In: Proceedings of 3rd European Conference on
Precision Agriculture, eds. S. Blackmore, G. Grenier, Agro Montpellier France, Vol. 2, pp. 767-173.
Tisseyre B., Mazzoni, C., Ardoin, N., Clipet, C., 2001, Yield and harvest quality measurement in precision
viticulture - application for a selective vintage. In: Proceedings of 3rd European Conference on Precision
Agriculture, eds. S. Blackmore, G. Grenier, Agro Montpellier , France, Vol. 1, pp. 133-138.
Journel, A.G., Huijbregts, C.J., 1978, Mining Gesotatistics, Academic Press eds., London, UK, 601 p
Lecoutre, J.P., Tassi, P., 1987, Statistique Non Paramétrique et Robustesse, (Non parametric statistic and
robustness) Economica eds., Paris., France, 455 p.
Whelan, B.M., Mc bratney, A.B., Minasny, B., 2001. VESPER - Spatial prediction software for precision
agriculture. In: Proceedings of 3rd European Conference on Precision Agriculture, eds. S. Blackmore, G.
Grenier, Agro Montpellier , France, Vol. 1, pp. 139-145.
526
Precision Agriculture
