# An economic optimization model for management zone configuration

*Source: Precision Agriculture (Stafford & Werner), pages 166-171*

An economic optimization model for management zone
configuration
Carl R. Dillon1, Tom Mueller2 and Scott Shearer3
1Department of Agricultural Economics, 403 C.E. Barnhart Building, University of Kentucky,
Lexington KY 40546-0276, USA
2Department of Agronomy, N-122Q Agricultural Science Building - North, University of Kentucky,
Lexington KY 40546-0091, USA
3Biosystems and Agricultural Engineering, 218 C.E. Barnhart Building, Lexington, KY 40546-
0276, USA
cdillon@uky.edu
Abstract
Optimal management zone configuration is a complex issue which is central to the successful
implementation of variable rate input application. An empirical example of variable rate seeding
for a Kentucky corn producer serves to illustrate a novel economic optimization formulated to
ascertain the economically optimal management zone configuration. The economic decision-
making model considers both profit maximization as well as risk management potential. Results
demonstrate that variable rate seeding can increase profits and reduce risk. The model successfully
identifies economically optimal management zones but becomes increasingly less likely to be
solved by the mathematical programming software used here as the field size increases.
Keywords: management zone, economics, mathematical programming, seeding, corn
Introduction
The decision of how to optimally configure management zones is a fundamental issue associated
with variable rate application within precision agriculture. Nonetheless, this critical decision
continues to present a daunting and complex problem that challenges researchers, extension
specialists, industry leaders and producers alike. Accuracy with respect to spatial information
regarding the economically optimal (i.e., profit maximizing) input level (e.g., fertilizer or seed) is
desirable. This accuracy requires detailed data on a fairly fine scale as appropriately manageable
in the production system. However, the fixed costs per zone or grid (e.g., soil sampling)
associated with this greater accuracy may not, at some point, justify the additional costs of this fine
scale of management. The decision of how to appropriately configure economically optimal
management zones therefore represents a great opportunity to assist producers in pursuing profit
maximization and risk management.
While the specific empirical application of this project is upon variable rate seeding for a Kentucky
corn producer, the methodological techniques developed will be suitable for a broader audience.
The study objectives were to: 1) present an economic model to define the optimal configuration
of production management zones based on complete data, 2) illustrate this model with an empirical
example and 3) conduct sensitivity analysis to ascertain how optimal management zones
change/respond to fluctuations in the economic decision-making environment.
Variable rate technology research has included analysis of such components as nitrogen
management (e.g., Thrikawala et al., 1998; Babcock & Pautsch, 1998), lime application (e.g.,
Bongiovanni & Lowenberg-DeBoer, 1999) and spatial break-even variability assessment (English
et al., 1999). Variable rate studies rely predominantly upon the use of an assumed level of grid
sampling, avoiding the issue of optimal grid size or management zone determination with few
Precision Agriculture
165


---

exceptions (Thrikawala et al., 1999). Especially germane to this study is the seminal agronomic
and cursory economic evaluation on variable rate seeding on corn production in Kentucky
(Barnhisel et al., 1996). The authors found that variable rate seeding based on topsoil depth is
agronomically and economically warranted for the conditions examined in Kentucky. It should be
noted that variable rate seeding in other situations does not increase yield and, when coupled with
the additional costs associated with variable rate seeding, would decrease rather than increase
profits as demonstrated in Kansas (Taylor et al., 2000) and a study of the Midwestern United States
Corn Belt (Bullock et al., 1998). Lowenberg-DeBoer (1999) shows that the practice of variable rate
seeding in corn has profit potential for farmers only if they have some less productive land. Thus,
while variable rate seeding itself will not always be a profitable strategy, it serves as an empirical
example to illustrate the economic model developed and satisfy the study objectives. While some
economic research investigates grid sampling issues (e.g., Lenz, 1996; Rehm et al., 1996), there
is a void in the literature for sound economic models to address optimal grid size which is exceeded
only by the apparent lack of economic analysis in the determination of optimal management zone
configuration. However, mathematical programming techniques that can appropriately address
these issues are possible. One key operations research study involves optimal grouping (Gochet
et al., 1997) and may be altered in the formulation of a relevant economic optimization model.
Materials and methods
A mathematical programming model embodying the economic decision framework of a crop
producer using variable rate input application may be formulated as a combined mixed integer,
nonlinear programming model. The model includes typical land and labor constraints as well as
accounting balance equations for input purchases, corn grain sales, annual net returns and mean
(expected) net returns calculations not depicted explicitly below in the interest of space but similar
to those in Dillon et al. 2001. Notably, the land constraints are broken down by week for a more
accurate reflection of machinery scheduling and are limited by suitable field days. A suitable field
day is a day for which it is acceptable to perform field operations; a day with too much precipitation
or soil that is too wet leads to an unsuitable field day given a farmer’s desire to avoid field
operations and the damage that can occur under such conditions. The objective function of this
model will be to maximize risk adjusted net farm returns above selected relevant costs in a typical
expected value-variance framework. The non-standard constraints of the model are:
(1)
(2)
(3)
(4)
(5)
This nomenclature includes both decision variables and coefficients. Decision variables include:
PRODMZ,V,P,G,ST = production of corn in management zone MZ under variety V, population P at
location grid G on soil type ST; IZMZ,V,P = binary (0-no,1-yes) decision variable of whether or not
to include variety V and population P under management zone MZ and IONEMZ = binary (0-no,1-
166
Precision Agriculture

V
P
IZ MZ, V, P   1   ∀ MZ   
 
 
 
 
 
 

G
ST
PROD MZ, V, P, G, ST – M * IZ MS, V, P   0   ∀ MZ, V, P 
 
 

MZ
G
P
TOTAC SHAL PROD MZ, V, P, G, DEEP 
– 
MZ
G
P
TOTAC DEEP PROD MZ, V, P, G SHAL   0   ∀ V 
 
 

V
P
G
ST
CONT G’, G PROD MZ, V, P, G, ST  – M* IONE MZ   0   ∀ MZ, G’ 

V
P
G
ST
PROD MZ, V, P, G, ST  + M * IONE MZ  M + 
ST
ACRE G1, ST   ∀ MZ


---

yes) decision variable of whether or not to include grid in a zone needed for imposing appropriate
(spatial continuity) constraints. Coefficients include: ACREG,ST = land area available by grid G and
soil type ST with G1 being the largest grid and TOTAC being the sum of land area; and CONTG,G’
= a matrix indicating whether or not grid locations are beside each other (1 for the grid in question,
-1 if contiguous, 0 otherwise); M = a large number following the “Big M” modeling approach. This
mathematical programming procedure relies upon a number, depicted as “M”, which is
theoretically positive infinity but practically for computer algorithms is a very large number
dependent on the model data; ten times the land area is sufficient here.
These constraints reflect the management zone related portion of the model. Specifically this
includes: Eqs. (1 and 2) Limitation of only one production practice per management zone; Eq. (3)
Balance of field average production practices (non variable rate) across the field; Eq. (4)
Management zones must either have a contiguous member or Eq. (5) Management zones are
limited to only one grid if not contiguous to another grid.
Production response data were taken from Barnhisel et al. (1996) and include yield results for a
low (49,421 plants/ha) and high (64,247 plants/ha) population for shallow and deep soils using a
DeKalb and Pioneer variety for a Hardin county farm for the years of 1993-1995. Other relevant
data are from representative Tennessee no-till enterprise budgets (Gerloff & Maxey, 1998) or a prior
Shelby County economic model (Dillon et al., 2001). The risk aversion coefficient was estimated
using a procedure developed by McCarl and Bessler (1989) wherein a producer is said to maximize
the lower limit from a confidence interval of normally distributed net returns.
Results and discussion
The net returns results are shown in Table 1. The risk neutral solution demonstrated a field average
approach with one management zone being used. Expected net returns above variable costs were
$357.62/ha with a C.V. (Coefficient of Variation) of 33.13%. The selection of the low plant
population for both shallow and deep soils was anticipated given the greater yield performance of
this population level on both soil depths for the Pioneer variety. Under risk aversion (assuming a
60% significance level for the McCarl and Bessler, (1989) approach), the expected net returns
above variable costs decline slightly to 96.22% of optimal to a level of $344.10/ha. The risk of this
strategy is considerably lower than the 33.13% C.V. with a new C.V. of 18.74%. At this risk aversion
level, three distinct management zones are selected with shallow (deep) soils using the low (high)
plant population. The DeKalb variety is selected as a more stable yielding variety albeit with a
slight reduction in expected yield. Variable rate seeding under optimal management zones offered
the potential of production risk reduction.
Precision Agriculture
167
Table 1. Net returns and production practice results by risk attitude.
Net Returns
Production Practices
Mean 
CV 
Max 
Min 
Shallow Soil 
Deep Soil 
# of 
($/ha)
(%)
($/ha)
($/ha)
Pop
Pop
Zones
Risk Neutral
357.62
33.13
456.83
226.41
Low
Low
One
Risk Averse
344.10
18.74
385.54
269.71
Low
High
Three
Low plant population refers to 49,421 plants/ha and high plant population refers to 64,247
plants/ha. Shallow refers to < = 15.24 cm, Deep refers to > 15.24 cm regarding topsoil.


---

Sensitivity experiments which eliminated the Pioneer variety demonstrated that results are variety
dependent and that profit maximization would dictate variable rate seeding under appropriate
circumstances. Sensitivity to the yield results was examined by incorporating biophysical
simulation results from Dillon et al. (2001) for Shelby county corn production under alternative
sowing, maturity length of variety and plant population for shallow and deep soils. Results
indicated that the use of management zones is dependent upon both the sampling cost of
establishing an additional zone and the comparison of marginal revenue from increased yield to
marginal costs of additional inputs as expected. Results are therefore also sensitive to corn price.
Furthermore, there is a complex interaction between non-variable production practices (variety and
sowing date) and variable production practices (seeding rate). The relative portions and location
of soil available is also influential.
The initial solution of the model was hampered by its complexity of including mixed integer (MIP)
and nonlinear elements. Further exploration of mechanisms and alternative formulations and
procedures to assist the solution of larger MIPs is warranted. Nonetheless, this formulation did
work successfully and the potential of this economic model for precision agriculture is substantial.
Conclusion
Actual comparison of alternative decision rules for management zone configuration is possible
from the economic model presented herein. Empirical results indicate that variable rate seeding of
corn may reduce production risk and may be profit maximizing depending on underlying
conditions. Interactions with other production practices such as variety are critical in the use of
variable rate seeding as well as the optimal management zone delineation. Results are sensitive to
the underlying production function, economic environment (e.g., cost of sampling to establish a
new management zone, output price) and the soil resource available with regard to proportions and
spatial proximity.
The mixed integer, nonlinear model does face some difficulties in being solved by the software
used by the investigators. The large model size and number of management zones seem especially
relevant to this concern. Further improvement regarding alternatives to assist in the solution of
these models is needed; the formulation does display the potential for substantial contribution in
optimal management zone configuration nonetheless.
While topsoil depth for variable rate seeding is the empirical application given in this study, the
economic optimization model is appropriate for other variable rate application management zone
configurations. The economic model formulated in this study requires that the underlying yield
response is known by location. Consequently, the approach is probably most useful for economic
evaluation of comparing alternative management zone delineation techniques and ranking them to
provide insights as to the most promising options. As an example, the model might help determine
that method A (e.g., electrical conductivity or prior yield maps) outranks method B as 80% of
optimal rather than 55% optimal for delineating zones on a given input (e.g. potash or seed). Method
A would seemingly be a superior method of management zone configuration method in this case.
Acknowledgements
The authors wish to thank Mike Ellis, a Shelby County producer and precision agriculture user for
continued sharing of data and insights.  This material is based upon work supported by the
Cooperative State Research, Education and Extension Service, U.S. Department of Agriculture,
under Agreement No. 2001-34408-11. Any opinions, findings, conclusions, or recommendations
expressed this publication are those of the authors and do not necessarily reflect the view of the
U. S. Department of Agriculture. The authors also wish to thank Jean-Marc Gandonou for editorial
assistance as well as two anonymous reviewers and the editor for helpful recommendations.
168
Precision Agriculture


---

References
Babcock B.A. and G.R. Pautsch. 1998. Moving from uniform to variable fertilizer rates on Iowa corn: Effects
on rates and returns. Journal of Agricultural and Resource Economics 23(2) 385-400.
Barnhisel, R.I., M.J. Bitzer, J.H. Grove and S.A. Shearer. 1996. Agronomic benefits of varying corn seed
populations: A Central Kentucky study.  In: Precision Agriculture: Proceedings of the 3rd International
Conference on Precision Agriculture, edited by P.C. Robert, R.H. Rust and W.E. Larson, ASA/CSSA/SSA,
Madison, WI , USA, pp. 957-965
Bongiovanni, R. and J. Lowenberg-DeBoer. 1999. Economics of variable rate lime in Indiana. In: Precision
Agriculture: Proceedings of the 4th International Conference on Precision Agriculture Part B, edited by
P.C. Robert, R.H. Rust and W.E. Larson, ASA/CSSA/SSA, Madison, WI , USA, pp. 1653-65.
Bullock, D.G., D.S. Bullock, E.D. Nafziger, T.A. Doerge, S.R. Paskiewicz, P.R. Carter and T.A. Peterson. 1998.
Does variable rate seeding of corn pay? Agronomy Journal 90 830-836.
Dillon, C.R., T. Mueller and S. Shearer. 2001. An assessment of the profitability and risk management potential
of variable rate seeding and planting date. Paper presented at the Southern Agricultural Economics
Association meeting, Fort Worth, TX, USA. Abstract in Journal of Agriculture and Applied Economics
33(3) 622.
English, B.C., R.K. Roberts and S.B. Mahajanashetti. 1999. Spatial break-even variability for variable rate
technology adoption. In: Precision Agriculture: Proceedings of the 4th International Conference on
Precision Agriculture Part B, edited by P.C. Robert, R.H. Rust and W.E. Larson, ASA/CSSA/SSA,
Madison, WI , USA, pp. 1633-42.
Gerloff, D.C. and L. Maxey. 1998. Field Crop Budgets for 1998. Tennessee Agricultural Extension Service.
AE and RD#30.
Gochet, W., A. Stam, V. Srinivasan and S. Chen. 1997. Multigroup discriminant analysis using linear
programming. Operations Research 45(2) 213-224.
Lenz, D. 1996. Calculating profitability of grid soil sampling and variable rate fertilizing for sugar beets. In:
Precision Agriculture: Proceedings of the 3rd International Conference on Precision Agriculture, edited
by P.C. Robert, R.H. Rust and W.E. Larson, ASA/CSSA/SSA, Madison, WI , USA, pp. 945-47.
Lowenberg-DeBoer, J. 1999. Economics of variable rate planting for corn. In: Precision Agriculture:
Proceedings of the 4th International Conference on Precision Agriculture Part B, edited by P.C. Robert,
R.H. Rust and W.E. Larson, ASA/CSSA/SSA, Madison, WI , USA, pp. 1643-52.
McCarl, B.A. and D. Bessler. 1989. Estimating an upper bound on the Pratt risk aversion coefficient when the
utility function is unknown. Australian Journal of Agricultural Economics 33 56-63.
Rehm, G.W., J.A. Lamb, J.G. Davis and G.L. Malzer. 1996. P And K grid sampling: What does it yield us?
In: Precision Agriculture: Proceedings of the 3rd International Conference on Precision Agriculture, edited
by P.C. Robert, R.H. Rust and W.E. Larson, ASA/CSSA/SSA, Madison, WI , USA, pp. 949-56.
Taylor, R.K., M.D. Schrock, N. Zhang and S. Staggenborg. 2000. Using a GIS to evaluate the potential of
variable rate corn seeding. Paper #00AETC105 presented at the American Society of Agricultural
Engineers meeting, Kansas City, MO, USA.
Thrikawala, S., A. Weersink and G. Kachanoski. 1998. Management unit size and efficiency gains from
nitrogen fertilizer application. Agricultural Systems 56(4) 513-531
Thrikawala, S., A. Weersink, G. Kachanoski and G. Fox. 1999. Economic feasibility of variable-rate technology
for nitrogen on corn. American Journal of Agricultural Economics 81(4) 914-927.
Precision Agriculture
169
