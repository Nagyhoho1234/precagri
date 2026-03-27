# On-farm field experiments for precision agriculture

*Source: Precision Agriculture (Stafford & Werner), pages 732-739*

On-farm field experiments for precision agriculture
B.M. Whelan1, A.B. McBratney1 and A. Stein2
1Australian Centre for Precision Agriculture, McMillan Building A05, The University of Sydney,
NSW 2006, Australia
2Mathematical and Statistical Methods Group, Department of Plant Sciences, Wageningen
University, Wiskundegebouw, Dreijenlaan 4, 6703 HA Wageningen, The Netherlands
b.whelan@acss.usyd.edu.au
Abstract
Establishing simple, practical and meaningful on-farm field experiments is important for the future
of PA. The process, at present, requires some form of stratification into potential management
zones which partition soil and crop variation. The treatment levels, replication number and plot
location for each zone can then be determined based on the economic impact on production and
the spatial constraints of a minimum plot size and proximity to zone boundaries. A first tentative
attempt at such a design is presented. The objective function is divided into two parts. Firstly,
designs are selected that meet the economic criterion of x% penalty on expected profit. From those
candidate designs the position of the plots are optimised in a biometric sense. An example for a
70 ha field in Eastern Australia is presented and the need for repeating the experiments with the
same treatments in the same locations for a number of seasons is discussed.
Keywords: site-specific, experimentation, management zones, biometric optimisation.
Introduction
The philosophy of precision agriculture (PA) embodies an information-gathering and decision-
making process. If a farmer wishes to explore variable-rate treatment at the farm field scale, there
are two pathways that appear feasible at present. The simplest option is to gather spatial data for
the construction of a simple, spatial production budget for the input of interest. This mass-balance
process may be possible for many nutrients that are applied as fertilisers and exported in the crop
product, but it usually requires a number of agronomic assumptions. It is a much less suitable
process for dealing with soil physical (e.g. deep ripping) or chemical (lime and gypsum)
ameliorants where input/output is not a linear process. It may therefore be more effective to
measure a response to a number of applied treatments and thus structured field experimentation
becomes important.
Structured field experimentation is also necessary if knowledge of whole-field and within-field
input-response functions (e.g. fertiliser and seed rates) is desired for more detailed economic and
environmental optimisation of production. Variable-rate technology allows farmers to acquire this
knowledge themselves through the establishment of sophisticated field experiments in their own
fields. Yield-monitoring technology allows the measurement of response. However, the optimal
spatial design-rules for these ‘on-farm’ experiments are in their infancy. Where the object is to
produce a local moving-window response function, and the overall production from the
experimental field is not crucial, systematic designs such as a modified “draught board” or an “egg-
box” design (sometimes called a two-dimensional sine wave) have been used (Adams & Cook,
2000). These designs are highly invasive, in the sense that they may impact heavily on a farmer’s
production and therefore become very expensive. Perhaps more practical, less invasive, designs are
needed:- designs that can potentially be used in every field on every farm and which will be
essential for the full implementation of site-specific crop management.
Precision Agriculture
731


---

To begin such an approach, the delineation of any potential management zones (or more correctly,
‘management classes’- which will be used for the rest of the paper) should be undertaken to stratify
the field. There have been a number of techniques used in the delineation of potential management
classes (Whelan & McBratney, 2003). Creating management classes is an effective method for
partitioning soil and crop variation, but potential management classes (however they are derived),
should display significant differences in yield for VRA to be economically worthwhile. The classes
must also be interrogated for the cause of the observed yield variability and the results carefully
considered before contemplating any within-field experimentation. What a farmer would be
looking for is a managerial significant difference in indigenous soil nutrients, soil restrictions or
crop growth/disease parameters. When the data suggests that response experimentation within the
classes is an option, a ‘strip’ or ‘fleck’ design is proposed here, whereby randomised block
experimentation is performed with spatial constraints and economic considerations.
Materials and methods
Management class delineation
Spatially-dense layers of information (crop yield, soil ECa and elevation) are used in creating the
potential management classes. All layers used in the ‘classing’process are predicted onto a single,
5-metre grid through local block kriging with local variograms using VESPER (Whelan et al.,
2001). With all attributes on a common grid, multivariate k-means clustering (Hartigan & Wong)
is employed to delineate the potential management classes. This is an iterative method that creates
disjoint zones by estimating cluster means which maximise the Euclidean distance between the
means and minimise the distances within the cluster groupings. The maximum number of potential
management classes is determined using the method described by Whelan and McBratney (2003).
Interogative soil sampling and analysis
Soil sampling is undertaken using a form of stratified random sampling with the potential
management classes as the strata. Constraints on the random allocation of sample points are
imposed to avoid strata boundaries. A minimum of three separate spatial locations, with segregated
samples from the top soil (0-0.3m) and subsoil (0.3 - 0.9m (max)) are targeted for each potential
class. Data on 0-0.3m are reported here.
Strip or fleck design for experimental fertiliser application
The treatment and plot-layout designs have dimensional and orientation constraints imposed by the
harvesting operations/equipment. Specifically:
•
Treatments must be laid out in the direction of sowing and harvesting.
•
Physical dimensions of each treatment plot should be at least three harvest widths wide to
ensure that at least one full harvest width can be achieved from each treatment without the
possibility of contamination from adjoining treatments. Therefore the minimum plot width will
be controlled by the minimum multiple of the application machinery width that will meet this
target.
•
The minimum length of each treatment plot shall be constrained by the operational mechanics
of the harvesters. With grain mixing within the harvester occuring along the direction of
operation, yield data gathered at the beginning and end of each treatment plot should be
regarded as contaminated by surrounding treatments (usually standard paddock treatment). The
plots should be a minimum of 80 m long, and a generic rule of thumb suggests 100 m would
732
Precision Agriculture


---

ensure most mechanical set-ups are covered. It is suggested that data from the first and last 20m
of each treatment plot be discarded from response analysis.
An economic constraint is also included, based on the desire to minimise any penalty to the farmer’s
expected profit by using potentially sub-optimal application rates over much of the field. Most of
the field can have an initial uniform treatment which the manager considers his best practice. Data
from the whole field treatment can be used in the analysis.
The proper objective function and design for these experiments has yet to be developed, but an
approach homologous with the use of spatial simulated annealing (Van Groenigen & Stein, 1998)
for spatial sampling, seems the most obvious one. A first tentative attempt at such a design is
presented here. The objective function is divided into two parts. First, designs are selected
(treatment levels x replications) that meet the economic criterion of x% penalty on expected profit.
The consensus in Australia is that x should be no larger than two and a half. From those candidate
designs, the position of the plots are optimised in some biometric sense. In this process D- or A-
optimisation may be utilised. Both methods provide a single number that summarises the quality
of a design using the variance-covariance matrix. D-optimisation aims to minimise the determinant,
while A-optimisation minimises the trace of the variance-covariance matrix. The two parts could
be placed in the single optimisation if an appropriate loss function could be developed :- this is
difficult and is not attempted here.
Results and discussion
Design results for a 70 ha field in Eastern Australia are presented. The field has three potential
management classes (Figure 2) distributed over 18 domains or parcels. Analysis of the soil physical
properties showed that the three classes succeed in partitioning soil textural properties along with
field capacity, permanent wilting point and therefore available soil moisture contents. The class
mean values for these properties (Table 1) show that higher yield is associated with a greater ability
to hold soil moisture. This correlation is often observed in the northern Australian wheatbelt.
Soil chemical properties are generally more temporally transient, however some inferences about
the success of class delineation can be made from the results in Table 1. Organic carbon increases
between classes as yield increases, bolstering the moisture holding capacity of the higher yielding
classes and offering the potential for increased mineralisation. The CEC, soil nitrate and potassium
increase with class yield and the higher yielding areas within the field remove significantly more
phosphorus than the lower yielding areas. The comparative P levels in class 1 suggest a build up
over time.
In terms of variable-rate application of inputs, the agronomic question to be answered is:- ‘do the
three management classes have different response functions for applied fertiliser and wheat
production?’ To answer this question for nitrogen, a ‘fleck’ field experiment was designed. The
Precision Agriculture
733
Table 1.Average soil physical and chemical properties for each class and the field average (0-30cm
soil depth).
Class
Yield 
FC 
PWP 
AWC 
Clay 
O.C.
CEC 
P 
K 
N03
Mg/ha
m3 m-3 m3 m-3 m3 m-3 %
%
cmol /kgmg /kg
mg/kg
mg/kg
A
4.2
0.19
0.13
0.06
26
0.80
13.8
45.9
0.8
3.7
B
4.7
0.27
0.19
0.08
40
0.87
26.9
29.2
0.9
4.2
C
5.2
0.30
0.21
0.09
44
0.99
28.3
27.1
1.1
4.4
Field
4.7
0.25
0.18
0.07
37
0.89
34.0
34.1
0.9
4.1


---

field was laid out with controlled-traffic tramlines 9.14 metres apart and the sowing and
harvesting equipment travel on these tramlines. The sowing equipment treats a width of three
tramlines, whereas the combine harvester travels down each tramline. Treatment plots in this field
were therefore designed to be 100 m long running along the tramlines, by 27.42 m wide. The usual
N application rate is 100 kg N/ha.
To proceed, a number of assumptions are made:
(i)
The farmer, through trial and error, has discovered the optimal average rate for the field,
(ii)
The average response is quadratic with a maximum at 100 kg N/ha
(iii)
The response is one half the maximum at zero applied nitrogen.
(iv)
The maximum rate to be applied is 150 kg N/ha.
(v)
The field has an expected average response function with its maximum at the long-term
average for the field, 4.7 Mg wheat /ha.
This provides an expected response function, and along with fixed costs, the cost of N fertiliser
and the sale price of wheat, we can evaluate the percentage profit decrease (x) arising from various
designs (Figure 1). These designs all use 3 management classes and l nitrogen levels equally spaced
between (and including) 0 and 150 kg N /ha and r replicates. For this field, the ‘best’ design that
falls under the x<2.5% criterion is that with 5 levels of N (l) and two replicates (r). No three
replicate designs meet the criterion. For this design, it is worth noting that x = 2.34%, the
experiment takes up 8.22 ha of the 70 ha, and costs around A$20/ha in expected lost production
per annum.
Figure 2 shows the randomised layout for the five N level and two replicate experiment. It is not
completely random because the plots are spatially constrained to fit onto tramlines and must not
cross class boundaries. It is worth noting here that the rest of the field will receive 100kg N/ha and
there are around 225 ‘plot equivalents’ (areas the same size as the ‘treatment’ plots) that receive
100 kg N/ha.
734
Precision Agriculture
2
3
4
5
6
4.5
5.0
5.5
6.0
6.5
4.0
3.5
3.0
2.5
2.0
2
3
4
5
6
l
Figure 1. The expected percentage loss in profit (2.0-6.5% - the dashed lines) for growing wheat
for a number of simple randomised designs within 3 potential management classes. Design
parameters are: l = levels of nitrogen (equally spaced and including 0 and 150 kg N/ha) and r =
replicates.


---

In Figure 3, the thirty ‘treatment’plots have been spatially optimised, in the D-optimal sense, using
the variogram of residuals from the expected management class mean yields (A 4.2 Mg/ha, B 4.7
Mg/ha, C 5.2 Mg/ha) under a uniform 100kg N/ha treatment. The class means and residual
variogram are derived from a prior yield map. The residual variogram is γ(h) = C0 + C (1- e -h/a),
with C0 = 0.12 Mg/ha2, C = 0.61 Mg/ha2, and a = 330 m. The spatial optimisation is achieved by
simulated annealing, and in this example, the result is shown for 50 000 iterations. Note that the
plots show spatial inhibition due to the range of the variogram and similar results were obtained
for different experimental designs.
The final design is presented as an economically, agronomically and biometrically optimal design.
In reality, the design is only partially optimal because we have not allowed for the optimal choice
of N levels or for the fact that 100 kg N/ha is applied over 92% of the field - so further enhancement
will be beneficial. However, this is a start on design that could be recommended to farmers to
implement for two to several years. Establishment for a number of seasons appears essential
(especially in Australia) where soil moisture is often the yield limiting factor, and in such seasons
this has been shown to produce reasonably flat nitrogen response curves (Cupitt & Whelan 2001)
in a field with a history of good, uniform nitrogen management. Therefore, in Australia the
experiment might ideally be undertaken for an El Nino - La Nina cycle (a repeating cycle of wet
through to very dry seasons). Of course, the data from each consecutive year may be used to
annually update the optimal rate for the 225 plot equivalent areas (in the three management classes)
while keeping the treatment plot application rates constant over time.
It is also possible that classically strong quadratic relationship within zones may only be seen in
fields beginning the season in a depleted state. A number of seasons with low nutrient treatment
plots in the same location will achieve this state. Then, with these new experimental designs and
existing technology, agricultural science may be able to help farmers remove the nutrient buffer
that has been established in the name of risk management and operate the nutrient system closer
to the optimum for production and the environment.
Precision Agriculture
735
Figure 2.Simple random design with 5 levels of nitrogen and 2 replicates and three management
classes. Note the rest of the field receives 100kg N/ha.


---

The analysis of these experiments is not discussed here. Exploratory approaches have been
presented (Pringle et al., 1999; Lark & Wheeler, 2003) but simple analytical approaches may
suffice for the present. It is worth noting that the observations of yield are at a much finer resolution
than the plot scale - so there is the opportunity for a more detailed spatial analysis - however global
maximum likelihood will be difficult with the large number of yield observations. Local methods
are perhaps preferable in any case because they preserve the spatial detail inherent in these data
sets.
Conclusions
Site-specific experimentation is feasible using existing equipment or variable-rate application
(VRA) implements. It is important to examine each site through some form of preliminary
variability data (i.e. yield maps, remote imagery, soil sensing systems or farmer intuition) and then
to ensure that the paddock is stratified before designing the experiment. The design of experiments
should be relatively simple, but must incorporate spatial constraints for treatment plot location and
size. It should also include a consideration of risk profile in determining the actual treatment rates.
These design rules will allow experiments to be established on any farm or field where the amount
and spatial distribution of production variation warrant exploration for improved management.
References
Adams, M.L. and Cook, S.E., 2000. On-farm experimentation: application of different analytical techniques
for interpretation. In: Proceedings of the 5th International Conference on Precision Agriculture, eds. P.C.
Robert, R.H. Rust, & W.E. Larson, SSSA/CSSA/ASA, Madison, Wisconsin, USA. 17p. (CD-ROM)
736
Precision Agriculture
Figure 3. Spatially optimised design with 5 levels of nitrogen and 2 replicates and three
management classes. Optimised after 50 000 simulated annealing iterations.


---

Cupitt, J. and Whelan, B.M. 2001. Determining potential within-field crop management zones. In: ECPA 2001,
Proceedings of the 3rd European Conference on Precision Agriculture, eds. G. Grenier and S. Blackmore,
agro-Montpellier, France. pp 7-12.
Hartigan, J.A. and Wong, M.A. 1979. Algorithm AS136: a k-means clustering algorithm. Applied Statistics
28 100-108.
Lark, M. and Wheeler, H.C. 2003. Experimental and analytical methods for studying within-field variation
of crop responses to inputs In: Proceedings of the 4th European Conference on Precision Agriculture, ed.
J V Stafford, Wageningen Academic Publishers, The Netherlands.
Pringle, M.J., McBratney, A.B., Cook, S.E., 1999. Some methods of assessing yield response to a varied input.
In: Precision Agriculture ‘99, Proceedings of the 2nd European Conference on Precision Agriculture, ed.
J.V. Stafford, Sheffield Academic Press, Sheffield, UK. pp 309-318.
Van Groenigen, J.W. and Stein, A., 1998. Spatial simulated annealing for constrained optimisation of spatial
sampling schemes. Journal of Environmental Quality 27 1078-1086.
Whelan, B.M., and McBratney, A.B. 2003 Definition and interpretation of potential management zones in
Australia. In: Proceedings of the 11th Conference of the Australian Agronomy Society, Victoria,
Australia. 11p. (CD-ROM).
Whelan, B.M., McBratney, A.B. and Minasny, B. 2001 Vesper 1.3 - Spatial Prediction Software for Precision
Agriculture. In: ECPA 2001, Proceedings of the 3rd European Conference on Precision Agriculture, eds.
G. Grenier and S. Blackmore, agro-Montpellier, France. pp 139-144.
Precision Agriculture
737
