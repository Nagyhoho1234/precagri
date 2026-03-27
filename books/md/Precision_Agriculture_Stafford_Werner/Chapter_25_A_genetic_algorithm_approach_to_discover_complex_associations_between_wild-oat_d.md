# A genetic algorithm approach to discover complex associations between wild-oat density and soil properties

*Source: Precision Agriculture (Stafford & Werner), pages 150-157*

A genetic algorithm approach to discover complex associations
between wild-oat density and soil properties
B. Diaz1, A. Ribeiro1, D. Ruiz2, J. Barroso2 and C. Fernandez-Quintanilla2
1IAI-CSIC, 28500 Arganda del Rey, Madrid, Spain
2CCMA-CSIC, Serrano 115 B, 28006 Madrid, Spain
Email: bdiaz@iai.csic.es
Abstract
Weed abundance varies spatially across a field in non-random spatial patterns. Since site
properties also vary across crop fields (i.e. spatially) they could be related to the heterogeneous
weed distribution. The proposed approach assumes a complex relationship among site properties
and weed density that can be modelled as a rule set. Then a learning process based on a Genetic
Algorithm (GA) discovers the rules; performing a search procedure based on the mechanics of
natural selection and natural genetics. GA searches the best rules that accurately explain weed
density in terms of soil properties.
Keywords: machine learning, soil properties, weed control, rule induction, genetic algorithms
Introduction
Weed infestations in crops are still a problem in agriculture. In crop fields, weeds tend to aggregate
in certain areas while the rest of the site remains weed-free (Cardina et al. 1996). This spatial
heterogeneity causes an inefficient use of agrochemical products that are applied homogeneously
over the whole field. It also results in differential yield reduction due to weed-crop competition in
areas where different density of weeds are more abundant (Cousens et al. 1987).
The persistence of high-density weed areas over time in fields suggests a non-random distribution
that probably depends on environmental irregularities in the field. Since soil characteristics, as well
as the properties of plant species, have a strong influence on the growth and reproduction of both
crop and weed, many scientists have focused their research on finding relationships among soil
factors and weed abundance. A consistent relationship between weed density and soil properties
would make it possible to use soil maps to define the most likely position of weed patches. This
information, once confirmed by actual weed sampling, could be used to construct “prescription”
maps for herbicide treatments. Such use of soil data may significantly reduce the cost of weed
mapping. Because environmental properties, such as edaphic factors, have spatial variability in
agricultural fields, most attempts have been addressed at searching for soil or site relationships
rather than simply at the spatial heterogeneity of the weed population. Usually, statistical methods
are used to define these relations. For example Canonical Correlation Analysis was used to
interpret associations among several plant species and site properties by covariance-based
coefficients (Dieleman et al. 2000) or via combination of semi-variograms and a geostatistical
interpolation method such as kriging. Semi-variance analysis models the variability based on
spatial dependence in a data set (Cardina et al. 1995).
Although some of these authors have observed such spatial dependencies for certain weeds, there
is not a unique or generic method to study associations among the site properties for all weed types.
In addition, these statistical approaches required extreme control of input data. For instance, in a
Canonical Correlation Analysis, the data should be analysed and modified until the variables are
completely independent. Statistical procedures present some other restrictions as they are based on
stationary data that assumes a normal distribution (Fortin et al. 2002). Sometimes, the
Precision Agriculture
149


---

interpretation of results, for example numerical indices of correlation and significance, do not
allow the clear determination of whether the analysed variables are related or not. Furthermore the
statistical methods are based on measures of central tendency and spread (i.e. average or
variance) and, as a consequence, the results obtained are affected notably by noise in the input data.
Consequently, obtaining a precise analytical model for weed dynamics is a very complex, probably
an unattainable task. A solution could be to find an approximate model such as a set of rules that
explain input data in the same way as does an expert farmer.
The objective of this study was to assess how an artificial intelligence approach -a rule induction
method- could be used to identify complex associations among site properties and the abundance
of weeds within agricultural fields. The proposed approach has been tested using a rule set that
explains the abundance of winter wild oat (Avena sterilis L.) in relation to eight soil properties.
Materials and methods
Description and pre-processing of data
Data were obtained from a quadrangular grid sampling carried out in barley fields in two different
locations in South-East Madrid (Spain). Field size ranged from 0.5 ha to 1.6 ha. At each grid point,
soil samples and wild oat abundance data were gathered.
Wild oat density counts were obtained on a 0.1m2 square quadrat, either as seedlings emerged early
in the life-cycle or as seeds produced at the end of the life-cycle (“seed rain”). On both sides of
the quadrats, soil samples of approximately 2 kg were extracted from the upper 15 cm of soil. Soil
properties analysed for each sampled point were pH, extractable Nitrogen (N) and Phosphorus (P),
Potassium (K), Organic Matter (OM), and sand, silt and clay percentages. Data from the 536
sampled points were stored in a relational database where records combined soil properties and
weed density at each sample point.
Descriptive statistical analysis of the data showed that although soil properties did not have the
same range of values in the fields studied, all of them had spatial variations of weed density. To
reduce the effect of factors such as the field history and landscape characteristics in the weed
evolution in each field, the data were homogenised by a linear scaling technique making them
comparable. Using this device, all input data values were in the range 0-1. As a result, data are
analysed under a relative perspective, in other words, in terms of relative higher or lower weed
density. Accordingly, data from each field were normalised and scaled to be in a 0-1 range. After
scaling, the variable values were categorised into high, middle or low classes based on specific
intervals as shown in Table 2. The reasoning with symbolic data has an immediate advantage
inasmuch as the patterns obtained will be expressed by linguistic terms and, consequently, they will
150
Precision Agriculture
Table 1. Site properties and wild oat abundance data collected on five fields.
Field
Size (ha)
Topography
Grid spacing (m)
n
Wild Oat data
Sampling date
A
0.5
Flat
10x10
50
Seedlings
Feb 01
B
1.6
Flat
12x6
38
Seed rain
Jul 00
C
0.9
Hilly
10x10
96
Seed rain
Jul 00
D
1.2
Hilly
10x10
124
Seedlings
Feb 01
E
1.6
Flat
12x6
228
Seed rain
Jul 01


---

be directly interpretable and comprehensible. In addition, the use of this categorisation technique
allows a better handling of data uncertainty. The categorisation thresholds, except in weed density,
were established for building regular intervals of values. For most soil variables, there are three
regular intervals, except for pH that only has two intervals due to its small domain size. In the case
of the “Wild Oat density” variable, the value 0.2 was selected as threshold because it determines
a similar percentage (i.e. 50% of data) of affected points by weeds for every field. Therefore, the
data have been divided in to two classes, a high-density class and a low-density class, using the
quantity of wild oat observed at each point. The high-density class contains 271 (50.6%) points,
registers with a weed density greater than 0.2. Consequently, the other 265 observations (49.4%)
belong to the low-density class. Although relative values of wild oat abundance cannot be used
directly for ‘prescription’ treatment purposes, because they are discrete, they may allow
identification of zones of the field that would be conducive to infestation by this weed species. This
information could be very useful for defining “management zones”.
The supervised learning process
A supervised learning process was applied to the data. It involved deducing concept descriptions
from a set of positive and negative examples of a target concept. Examples were represented as
points in a n-dimensional feature space, in this case n is 8, representing the soil parameters.
A search process conducted by a Genetic Algorithm1 (Goldberg, 1989) (GA) was performed to find
the set of IF-THEN rules that best explained high or low weed density in terms of the categories
of the soil properties. Genetic algorithms (GAs) are search and optimisation techniques based on
a formalisation of natural genetic processes. The basic idea underlying the genetic process is to start
with a population of randomly generated solutions that define the first generation. Every solution
is represented by a coded string, namely chromosomes. Each chromosome is evaluated with respect
to its ability to solve the target problem through a fitness function. Next, a new set of candidate
solutions is generated, combining previous solutions by a set of operators, selection, crossover and
mutation (Holland, 1975). This search process goes on until a stop condition over the fitness value
is achieved. In our context, a chromosome or candidate solution will be a set of rules that try to
explain or cover the training data (high-density class and low-density class) and accordingly the
fitness has to evaluate the classification accuracy of a set of rules.
Precision Agriculture
151
Table 2. Intervals and labels for the variables.
Variables
Normalised ranges
Linguistic labels
pH
[0, 0.5)
low
(0, 0.5-1]
high
N,K,OM,P
[0, 0.333]
low
Sand,Clay,
(0.333, 0.666)
middle
Silt
[0.666, 1]
high
Wild Oat density
[0, 0.200]
low
(0.200, 1]
high
1 This work uses AGLearner, a Genetic Algorithm software environment developed in the Industrial
Automation Institute (IAI) for experimentation with Genetic Algorithms and related techniques.


---

Although there are many ways to represent problems in GAs, the most used and traditional
representation for a chromosome is the binary string, which in this case must represent a set of
rules. Also in the current application, three linguistic labels are defined for each physical variable
{low, medium and high}, except for the pH and Wild_Oat variables, which have only two linguistic
labels {low, high}. On the other hand, the definition of a uniform structure facilitates both
codification and decodification of a chromosome. Keeping in mind previous aspects, two bits were
used to code each label, so the selected codification is as follows: (low, 01), (medium, 10), (high,
11) and, for pH and Wild_Oat variables, (low, 10) and (high, 11). The configuration 00 for the
three-label variables, and 01 and 00 for the two-label ones were used to represent the absence of
rule antecedents or consequent rules, respectively. Using this representation, the antecedents, which
are the soil parameters, and the consequent, which represents the weed density, of each rule is
internally represented by a binary string, such as:
PH
OM
N
P
K
Sand
Silt
Clay
Wild_Oat
-
-
-
Medium
High
Low
-
-
High
00
00
00
10
11
01
00
00
11
Specifically, the above binary-string characterises the following writing rule:
IF P is Medium AND K is High AND Sand is Low THEN Wild_Oat is High
Other important and complex questions of the Genetic Algorithm techniques is to define a good
fitness function. In our case, the selected fitness function must evaluate the quality of the rule set
codified in the chromosome (their accuracy in describing the training sets). It is defined as follows:
(1)
Where LT, LF, HT and HF are the number of low true, low false, high true and high false
respectively (see Figure 1). The low and high trues are well-classified examples (i.e. LT and HT),
while low and high false are errors (i.e. LF and HF). Fitness, therefore, represents the number of
well-classified examples with respect to the total number of data. When the fitness value is
maximum (i.e. 1.00) then all the data are well classified, since the sum of LT, LF,, HT and HF
represents the total number of examples.
152
Precision Agriculture
F
T
F
T
T
T
H
H
L
L
H
L
fitness
+
+
+
+
=
  
  
Figure 1. Parameters of fitness function.


---

Results and discussion
In order to test the proposed approach, 90% of the input data were chosen randomly to form the
training set of examples over which the search process of the best rule set was run. The remaining
set (10%) was used in the validation process that was performed to know the predictive ability of
the best set of rules obtained by the GA.
Taking into account that a binary string of fixed length internally represents a chromosome, each
resulting rule set was restricted to contain each variable only once in the first experiment. After
applying the GA, the following set of two rules was found:
R1:
IF (OM=medium OR OM=High) AND (P=low OR P=medium) AND (clay=medium OR
clay=high) THEN Wild_Oat = high
R2:
IF silt = middle AND sand = low THEN Wild_Oat = high
This rule set represents a maximal fitness value of 0.772 that corresponds to approximately 70%
of good estimates of high weed density. In other words, samples that have a medium or high content
of OM, medium or low content of P and a medium or high value of clay have a high density of weed.
Also, if the silt content is middle and the sand value is low then the Wild Oats density is high, else
the samples will have a low content of this weed in the tested barley crop fields. Moreover, the first
rule (R1) explained 10% of the input samples while adding the second rule (R2), about 60% of
samples were explained. The fact that both rules explain different amounts of input data suggests
that a better solution that explains more examples will be achieved with a higher number of rules
and allow rules to be more complex (i.e. that they can contain each variable more than once).
The later evaluation stage of results obtained was done by two different procedures. The first
procedure used the rule set discovered to classify the previously reserved 10% of data, randomly
selected. This first validation procedure showed that this rule set was able to predict correctly 73%
of high weed density samples. But, at the same time, this rule set also estimated 13% of low-density
samples as high density. This means a 13% error of the rule prediction ability. In the second
validation, the rule set was verified in an independent way for each field. The result of this
procedure is displayed in Figure 2 where two maps for each field are shown with real and estimated
weed density values at each point. Summarising, field (a) has 50 samples and the estimation fails
in 12 points (24%), in field (b) 14 estimation fails from 38 sample points (36%), in field (c) 33
faults are computed from 96 samples (34%), in field (d) the number of faults was 49 of 124 points
(39.5%), and finally 50 mistakes of 228 sample points (21.9%) in field (e). Consequently the
results show a similar behaviour over the different fields.
To improve results, the .proposed method should be extended to allow a limitless number of rules.
In that case, a fitness function that incorporates a new term to evaluate the number of antecedents
in each rule to reward the shorter rules will be required. We will employ, as many algorithms, the
Occam’s Razor2 (Mitchell, 1997) bias to prefer the simplest hypothesis that fits the data.
Conclusion
This paper presents a generic methodology that has been applied to describe weed density in terms
of soil factors. The proposed approach consists of three stages.
1) The data from different fields are pre-processed by normalising and scaling in the 0-1 range.
Precision Agriculture
153
2 Occam’s razor, suggesting that the simplest hypothesis is the best.


---

2) The pre-processed data are categorised: a) low, medium and high classes for site properties; b)
low and high classes for pH and weed density values. The classes of the weed density are the
variables to be predicted with respect to the others variables.
3) A learning process is conducted, where a Genetic Algorithm (GA) searches the set of rules that
best predict the two-weed density classes. The validity of the rule set produced by the GA is
measured as the percentage of input data that are correctly allocated. The rule set discovered
explained, with two rules, about 70% of the input data.
It is important to emphasise that the methodology described could obtain other complex
relationships if other data were available.
Acknowledgements
The authors wish to thank the Spanish Science and Technology Commission for funding this
research through research Projects AGF1999-1125-C03-03 and AGL2002-04468-C03-01, and the
Ministry of Science and Culture through a pre-doctoral grant. Authors thank Professor Jose
Antonio Malpica Velasco and Dr. Maria C. Garcia-Alegre for their valuable comments.
References
Cardina, J., Johnson G. A. and McCoy, E.L. 1995. Analysis of spatial distribution of common lambsquarters
in no-till soybean. Weed Science 43 258-269.
Cardina, J., Johnson G. A. and Sparrow, D.H. 1996. The nature and consequence of weed spatial distribution.
Symposium: Importance of weed biology to weed management. Weed Science 45 364-373.
Cousens, R., Brain, P., O’Donovan, J.T. and OSullivan, P.A. 1987 The use of biologically realistic equations
to describe the effect of weed density and relative time of emergence on crop yield. Weed Science 35 720-
725.
Dieleman, J.A., Mortensen, D.A., Buhler, D.D. , Cambardella, C.A. and Moorman, T.B.. 2000. Identifying
associations among site properties and weed species abundance I. Multivariate analysis. Weed Science 48
567-575 .
154
Precision Agriculture
 
 
 
 
     real       (a) estimated         real          (b)     estimated                 real        (c)    estimated 
     
  ´ 
 
                    real  (d) estimated                 real       (e)     estimated           
Figure 2. Maps of real and estimated high (+) and low (×) weed density of the tested fields: (a)
50 samples, (b) 38 samples, (c) 96 samples, (d) 124 samples, and (e) 228 samples.


---

Fortin, M. J., Dale, M. R.T. and J. Hoef. 2002. Spatial analysis in ecology. In: Encycopedia of Envirometrics,
4, eds. Abdel H. El-Shaarawi and Walter W. Piegorsch,. John Wiley & Sons, Ltd, Chichester, UK. pp. 2051-
2058.
Goldberg, D. E. 1989. Genetic Algorithms in Search, Optimization, and Machine Learning. Addison Wesley
Professional publishers, pp. 432.
Holland, J. 1975. Adaptation in Natural and Artificial Systems. University of Michigan Press, USA.
Mitchell, T. 1997. Machine Learning. McGraw-Hill Companies, Inc., USA
Precision Agriculture
155
