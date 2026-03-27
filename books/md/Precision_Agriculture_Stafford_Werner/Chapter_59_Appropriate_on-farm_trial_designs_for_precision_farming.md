# Appropriate on-farm trial designs for precision farming

*Source: Precision Agriculture (Stafford & Werner), pages 362-367*

Appropriate on-farm trial designs for precision farming
J. Lowenberg-DeBoer1, D. Lambert1 and R. Bongiovanni2
1Purdue University, Site-Specific Management Center, Department of Agricultural Economics,
Purdue University, West Lafayette, Indiana, USA
2Precision Agriculture Project, National Institute for Agricultural Technology (INTA), Manfredi,
Córdoba, Argentina
lowenbej@purdue.edu
Abstract
Most on-farm trials are based on classical experimental designs. Replication, blocking, and
randomization provide sensitive and unbiased estimates of effects and comparisons in the
presence of spatial correlation. The time and effort required by this methodology discourage
producers hoping to conduct on-farm trials. Precision farming technology has reduced the cost of
collecting on-farm data. Yield monitors and other sensors provide many observations per hectare
cheaply with little disruption of field operations. But yield monitor and other sensor data typically
violates classical assumptions because it is spatially correlated. The objectives of this paper are to
describe a method for testing alternative experimental designs for dealing with spatially correlated
data and to report on a preliminary test of this method. Using field trial data from Argentina, corn
yields were simulated at two levels of spatial autocorrelation under an alternative experimental
design with no treatment replications were compared to simulated yields under a design with five
blocks with the three N treatments randomly positioned within each block. The results of 100 runs
of this simulation show that both designs are quite conservative in their identification of spatial
variability of response and profitability of VRN.
Keywords: spatial econometrics, experimental design, profitability.
Introduction
In the early 20th century R.A. Fisher and others developed statistical methods that could reliably
answer agronomic questions given the technology available at the time. Random assignment of
treatments to plots and blocking were designed to deal with the spatial variation of soils and other
factors. Later these designs were adapted to mechanical harvest, computerized analysis and larger
plots. The cost per observation with this method was high. Farmers were often reluctant to
participate in on-farm trials because layout of the designs and collecting data interfered with
cropping operations.
Precision farming technology has changed this situation. Yield monitors and other sensors provide
many observations per hectare at relatively low costs and with little disruption of farming activities.
This technology has prompted a renewed interest by farmers in on-farm trials, but most trials still
use methods developed for early 20th century conditions. A serious problem in developing
experimental designs adapted to yield monitor use has been dealing with the spatial correlation of
observations. If spatial error processes are ignored, ordinary least squares (OLS) estimates remain
unbiased, but become inefficient. The objectives of this paper are to describe a method for testing
an alternative designs and to report on a preliminary test using this method.
Simulation is used for testing designs as the first step in identifying candidates that will
eventually be implemented in on-farm trials. Simulation provides an inexpensive way to test
designs in an environment where we know the “true” situation. As an example, we use data on soils
and crop response from Argentina (Bongiovanni and Lowenberg-DeBoer 2001) for the simulation.
The approach could be used with either variable fertilizer rate input questions, or classes of
Precision Agriculture
361


---

treatment (e.g. tillage, genetics, pesticides). We focus here on nitrogen rate because that was the
original objective of the work in Argentina.
Our alternative model derives from spatial econometrics (Anselin, 1988). Spatial dependence may
appear in regression analyses as either spatial lag or spatial error processes. We have found the
spatial error model appropriate for data from farm trials. The model is expressed as
y = Xβ + e with e = λW e + u 
(1)
where y is an n x 1 vector of observations on the dependent variable, X an n x k matrix of
explanatory variables, β is a k x 1 vector of parameters to be estimated, and e is an error term that
follows a spatial autoregressive (SAR) specification with autoregressive parameter λ. In spatial
autoregression, the vector of errors is expressed as a sum of a vector of innovation terms (u) and
a so-called spatially lagged error, λWe. The latter is essentially a weighted average of errors in the
neighbouring locations. The selection of neighbours is carried out through the n x n spatial
contiguity matrix W. In spatial terms, contiguity is defined as a function of the distance that
separates one grid from another when data are arranged in a lattice pattern. Grid cells belonging
to the same neighbourhood share the same weight, and the composite of neighbourhoods defines
the spatial weights matrix.
Materials and methods
We simulated yields in a field represented by 225 grid cells (Figure 1) under alternative
experimental designs. Each trial of the simulation used the same set of random innovation terms
(u) so that designs are compared with the same set of random processes (e.g. weeds, insects,
weather). Maximum likelihood SAR estimates from Bongiovanni and Lowenberg-DeBoer’s
(2001) study of maize response to nitrogen on the “Las Rosas” farm in the Córdoba Province,
Argentina, were used to simulate corn yields. The regression model from that study is:
Y = βo + β1N + β2N2 + δi + interaction terms + u, 
(2)
where: Y = corn yield (T/ha); N = kg ha-1 of nitrogen fertilizer; δi = a dummy variable specified
as 
indicating topographical variability (TOP1 = lowland, TOP2 = east slope, TOP3 = hilltop, TOP4
= west slope); u is an independent and identically distributed error term. Bongiovanni and
Lowenberg-DeBoer (2001) found that nitrogen response varied spatially and variable rate nitrogen
(VRN) was more profitable than a uniform rate decision with the Las Rosas data set, so the “true”
situation in this case is VRN profitability.
The simulation model can be adapted to a field of any size or shape, but for this initial test a 15 x
15 grid (Figure 1) was used to represent a field characterized by four topographic zones. The
portion of each zone in the simulated field corresponds to actual proportions covered by each
topographic zone at the Las Rosas site (TOP1 = 27%, TOP2 = 21%, TOP3 = 20%, and TOP4 =
32%). Two nitrogen treatments were considered: 75 kg ha-1 and 150 kg ha-1. A check strip of 0 kg
ha-1 was included as a control. Two experimental designs were considered. The first design was a
traditional randomized block design, with five blocks. Each of the three treatments occurring
within each block was randomly assigned. The second design had each of the three treatments each
assigned to a single large plot, with no replication in the traditional sense of the word, but with
multiple observations on the treatment within each plot. The single plot design is the type of
comparison preferred by many U.S. farmers because it is easiest to implement (Lowenberg-
DeBoer, 2002).
0
4
1
=

=
i
iδ
362
Precision Agriculture


---

The simulation was based on the model:
y* = Xβ + (I - ρW)-1u
(3)
where u is an n x 1 vector of error terms randomly drawn from a Gaussian distribution; W is an n
x n spatial contiguity matrix; X is an n x k matrix of explanatory variables; I is an identity matrix;
ρ is a correlation coefficient where | ρ | < 1; y* is an n x 1 vector of simulated yields; and β is a k
x 1 vector of coefficients from Bongiovanni and Lowenberg-DeBoer (2001). The mean squared
error from the same study was used to estimate the deviance around the randomly drawn error
terms. The spatial contiguity matrix W connected observations following the queen criterion
(Anselin, 1988). Each observation is flanked by eight neighbours, excluding corner and edge
observations. Two levels of spatial correlation were used to impart correlation between yield
observations (ρ = 0.5 and 0.9). Bongiovanni and Lowenberg-DeBoer (2001) estimated ρ at 0.86
for the Las Rosas data.
Following 100 Monte Carlo simulations of corn yields for both experimental designs at both levels
of ρ, OLS and SAR were estimated (1) to detect yield responses in each topographic zone, and (2)
to determine whether VRN application was profitable. Profitability was determined by a partial
budget analysis. Marginal analysis was used to optimize net returns from nitrogen (Beattie and
Taylor, 1985). Profit is maximized when the value of the increased yield from added N equals the
cost of applying an additional unit; or when the marginal value product equals the marginal factor
cost. Expected returns above fertilizer cost (E[π]) were estimated as follows:
(4)
where: Pc = price of corn ($6.85 q-1); i = topography zone (1=Low E, 2= Slope E, 3=Hilltop,
4=Slope W); N = N rate (profit max N* rate for VRN computations); PN = price of N fertilizer
($0.44 kg-1), plus interest for 6 months at 15% annual interest rate; ωi = % of landscape represented
by topography zone i. Returns from VRN applications were compared with a uniform N rate
schedule. A VRN application fee of $2 per hectare was used to estimate the profit maximizing
response and uniform yield response to N. The uniform rate of 36.8 kg ha-1 nitrogen (urea) is
currently the rate recommended by agronomists in the Córdoba Province (Castillo et al., 1998).
Precision Agriculture
363
0
75
150
150
0
75
0
75
150
75
150
0
TOP1
TOP2 TOP3
TOP4
0
150
75
75
150
0
TOP1
TOP2 TOP3
TOP4
Figure 1.Simulated field (15 x 15 grid cells) under two experimental designs.Nitrogen treatments
on are the upper axis, and topography zones are denoted on the right of each figure.
E[ʌ] =
[
]
(
)
N
P
N
N
P
N
i
i
oi
c
i
i
−
+
+

=
2
2
1
4
1
β
β
β
ω
  
 


---

Results and discussion
A Lagrange multiplier test for spatial error (Anselin, 1988) was made for levels of ρ as a check
on whether the simulation effectively introduced spatial correlation between observations with
larger values of ρ. If the LM statistic is large, the null hypothesis of the LM test is rejected and OLS
estimates are inefficient and may compromise inference based on parameters values. When the LM
test is significant, use of the SAR regression technique is warranted. The LM test scores (average
of 100 simulations) for the single plot experiments were 9.64 and 92.10 for ρ = 0.5 and 0.9,
respectively. For the experiment with replications, the LM scores were 22.84 and 254.62 for ρ =
0.5 and 0.9, respectively (χ2 critical value = 3.84 at the 5% level.) The LM test shows that spatial
correlation was detected more effectively in designs using blocking.
One hundred runs of the simulated experiment suggest that neither experimental design is
particularly successful in identifying spatially variable response to nitrogen (Table 1). This table
shows the percent of runs with at least one nitrogen by topographical zone interaction significant
at the 5% level. Only OLS at ρ = 0.5 correctly identified significant spatial variation in more than
50% of the runs. In these simulations, the single plot design was often as successful at identifying
spatial variability of response as the traditional randomised block design.
The net returns calculations show that the traditional design usually results in a more reliable
decision than the single plot design, in the sense that the range and standard deviation of returns
is smaller (Table 2). In most cases the smallest standard deviation occurs with SAR on data from
the design with replication. The sole exception to that pattern is VRN returns with ρ = 0.9 and SAR
analysis.
Further research
Future steps in this research include: (1) Automating SAR estimates so that more runs can be made
with each design. The unexpectedly small success rate (large Type II error rate) in correctly
identifying spatial variation of N response may in part be due to too few simulation runs; (2)
Simulating non-statistical practices of identifying the best yielding option in either (a) side-by-side
plots or (b) field-length strips. Farmers typically make these comparisons for categorical choices
(e.g. hybrids and varieties, pesticides). Does statistical analysis, with or without taking into account
spatial effects, substantially increase the success in identifying the “true” situation?; (3) Simulating
additional blocking possibilities: this preliminary run looked at only a single plot and five blocks.
Perhaps most of the advantage of blocking in reliability of results can be achieved with two or three
blocks; (4) On-farm trials with designs that show promise in simulation studies. These trials would
seek to identify implementation problems with these designs.
364
Precision Agriculture
Table 1. Percent of estimates with significant topography by nitrogen interaction.
Estimation method
ρ
Single plot
Blocks with repetition
OLS
0.5
51%
14%
OLS
0.9
48%
8%
SAR
0.5
42%
35%
SAR
0.9
25%
36%


---

Conclusions
We have presented an approach to testing various designs for trials on farms that may be better
adapted to use with combine yield monitors than classical designs developed originally for small
plot research. Using field trial data from Argentina, we simulated corn yields at two levels of spatial
autocorrelation under an experimental design with no treatment replications and compared results
with yields simulated under a design with five blocks with the three N treatments randomly
positioned within each block. The results of 100 runs of this simulation show that both designs are
quite conservative in their identification of spatial variation of response and profitability of VRN.
The single plot design was often as successful at identifying VRN profitability as the traditional
randomised block approach, but replications led to more reliable decisions in the sense that the
standard deviation and range of returns for VRN are smaller when repetitions were included in the
design.
References
Anselin, L. 1988. Spatial econometrics: methods and models. Kluwer Academic Publishers: London.
Beattie, B.R. and Taylor, C.R. 1985. The Economics of Production. John Wiley & Sons.
Bongiovanni, R., and Lowenberg-DeBoer, J. 2001. Precision Agriculture: Economics of Nitrogen Management
in Corn Using Site-Specific Crop Response Estimates from a Spatial Regression Model. Selected Paper:
American Agricultural Economists Association Annual Meeting, Chicago, Illinois, August 5-8, 2001.
http://agecon.lib.umn.edu/cgi-bin/view.pl
Precision Agriculture
365
Table 2. Expected net return1 ($ ha-1) to nitrogen descriptive statistics.
ρ =
0.5
0.9
OLS
SAR
OLS
SAR
SP*
BD**
SP
BD
SP
BD
SP
BD
Uniform
Percent2
62%
86%
71%
70%
71%
94%
87%
73%
Mean
5.07
7.81
5.65
7.86
-5.13
7.41
4.04
8.08
Min
-15.55
-3.17
-12.87
-1.01
-100.14
-9.63
-24.47
-1.03
Max
25.35
19.26
23.43
18.80
91.96
26.51
34.37
17.91
STD
7.55
4.72
7.13
4.37
32.90
7.06
13.87
4.13
VRN
Percent3
38%
14%
29%
30%
29%
6%
13%
27%
Mean
18.53
16.52
15.57
21.19
50.91
23.96
24.39
16.64
Min
1.35
8.08
1.65
5.78
-0.45
10.45
6.92
6.05
Max
70.82
41.26
54.95
127.03
214.47
42.64
55.35
47.09
STD
15.38
8.71
12.26
25.44
46.53
14.24
17.03
8.70
1Expected return with either VRN or uniform, minus return at N=0. *Single plot; **Block design
2Percent of runs in which spatial interaction was not significant or if significant VRN was not
profitable
3Percent of times model estimated significant interaction terms for topographic areas and VRN
was more profitable than uniform rate.


---

Castillo, C., Espósito, G., Gesumaría, J., Tellería, G. and Balboa, R. 1998. Respuesta a la fertilización del
cultivo de maíz en siembra directa en Río Cuarto. (Recommendations for fertilization of no-till corn in
Rio Cuarto.) Univ. Nac. Río Cuarto-CREA. AgroMercado Magazine, 1998, 5 p.
Lowenberg-DeBoer, J. 2002. On-Farm Trials: Blocks vs. Strips. Site Specific Management Center Newsletter
(June), Purdue University, http://mollisol.agry.purdue.edu/SSMC.
366
Precision Agriculture
