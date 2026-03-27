# Optimal path nutrient application using variable rate technology

*Source: Precision Agriculture (Stafford & Werner), pages 172-177*

Optimal path nutrient application using variable rate technology
C.R. Dillon1, S. Shearer2, J. Fulton2 and M. Kanakasabai1
1Department of Agricultural Economics, C.E. Barnhart Building, University of Kentucky,
Lexington KY 40546-0276, USA
2Biosystems and Agricultural Engineering, C.E. Barnhart Building, University of Kentucky,
Lexington, KY 40546-0276, USA
cdillon@uky.edu
Abstract
The error in nutrient application is increased in a variable rate environment when application rate
is altered. The path an operator takes to apply nutrient material to the field has an influence on this
application error, given it affects the rates of change in the desired application amount. In the light
of this, a classical traveling salesperson integer programming framework was used to determine
the optimal path for preplant fertilizer application. A simple illustrative example depicts that potash
application errors can be reduced from 14% of the required amount to 9% of the amount required
by actively considering the path of application. Results also suggest that some atypical concepts
such as skipping parts of the field requiring application might be beneficial under some
circumstances.
Keywords: variable rate, economics, mathematical programming
Introduction
Variable rate technology has been accompanied by unique opportunities and difficulties. One of
these difficulties is the error in actual versus desired amount of nutrient applied as an operator
traverses across a field. Notably, application error is a function of many factors including but not
limited to application machinery design and efficiency, nutrient particle density and homogeneity
and wind speed. Application error is also partially related to the response of application equipment
to the varying rate demands across the field. Research has shown that application error is a function
of both direction and amount of change in the prescribed amount of nutrient applied (Fulton et al.,
2001). The need to reflect this degree of accuracy in application decisions is the focus of this study.
Specifically, this error can influence the decision of the optimal path an operator takes across a
field.
An economic decision-making model is proposed to account for the error of changes in variable
rate application of dry preplant fertilizer. Optimal path mathematical programming models are
available in the form of the classical traveling salesperson (TSP) model in which the best route is
determined while still visiting all desired locations. This formulation lends itself to addressing a
minimization of application error in a variable rate technology precision fertilizer application
setting. Although widely researched in business, very few applications of this technique have been
made in agriculture. A contribution of this research is the innovative use of the technique for this
problem. The purpose of the proposed research is to provide insights regarding improved
profitability by active consideration of the path for nutrient application. Objectives were to: 1)
develop an economic optimization model that determines the optimal application path and 2)
provide an empirical application of this model.
The study has potential implications for enhancing the value of variable rate technology for dry
preplant fertilizer application. If supported by the appropriate underlying physical data, the
proposed economic optimization model will provide a decision-making framework suitable for
optimal path determination for other machinery operations as well. The development of automatic
Precision Agriculture
171


---

guidance creates a need for computerized generation of the path of operation. Even without
automatic guidance, the insights provided regarding optimal path of travel and potential value of
reduced application error, coupled with unique application of the traveling salesperson solution to
agricultural economics, should contribute to variable rate application research.
While research regarding variable application has been widespread (e.g., Thrikawala et al., 1999;
Babcock & Pautsch. 1998, Bongiovanni & Lowenberg-DeBoer, 1999; English et al., 1999), there
are few studies focusing upon error in variable rate application. One such is an engineering
evaluation of error in variable rate potash application (Fulton et al., 2001). The study found
considerable error between the actual and desired amounts of fertilizer applied under variable rate
application. Furthermore, the error was a direct result of the variable rate changes as the spreader
traversed the field. The application error, therefore, depends on the path and direction taken by the
spreader given that different paths of travel are accompanied by different application rate
changes.
There is a wide body of literature applying the TSP formulation to discrete choice problems using
linear programming outside of agriculture. Much of the literature followed the seminal article by
Dantzig et al. (1954) on the method to solve the TSP for 49 cities using linear programming. A
good survey of TSP literature is given by Bellmore & Nemhauser (1968). A complete historical
development can be found in Hoffman and Wolfe (1985). The present model would serve as one
of the few applications of the TSP formulation to production economics.
Materials and methods
Determining an optimal path of travel to apply nutrient to minimise error is well suited to the
classical traveling salesperson integer programming model. Specifically, the basic model
formulation is:
(1)
(2)
(3)
(4)
The integer programming model, in this case, incorporated square grid decision cell binary
variables (PATH) that reflect up to eight possible exit and entry points for a given location (column
c and row r of the grid depiction of the field). The model seeks to minimize the total error in
nutrient application and thereby determine an optimal path for variable rate fertilizer application.
Error in the model is defined as the absolute difference between actual amount applied and the
desired amount to apply. A predetermined matrix ERROR, weighted by land area, is used to depict
error in the model.
Constraints reflect a limitation to one possible entry and one possible exit from a given location.
Travel is determined from one grid (c and r) to another point (c’ and r’). Constraints therefore
reflect logical feasibility factors such as the fact that a given cell, once entered, must be exited.
Constraints that ensure that only one continuous path is undertaken are also included thereby
eliminating the sub-tour problem of classical TSP models.
The actual model demonstrates added complexity in that constraints are added to require parallel
passes to ensure proper coverage by disallowing crossing of application paths. However, the
172
Precision Agriculture
Min 
c
r
r
c
r
c
r
c
r
c
c
r
PATH
ERROR
'
,'
,
,
'
,'
,
,
'
'
  
 
 
 
Subject to:  
 
 
 
r
c
PATH
c
r
c
r
c
r
,
,1
'
'
,'
,
,
'
∀
=

   
 
 
 
 
'
,'
,1
'
,'
,
,
r
c
PATH
c
r
c
r
c
r
∀
=

 
 
 
 
 
=
'
,'
,
,
r
c
r
c
PATH
0 or 1   
 
 
 
 


---

constraints above are also relaxed slightly by permitting a second entry and exit from a given point
while accounting for the additional error. The above formulation provides a prototype for future
models, which could potentially include such factors as application cost, time of application,
turning time, and yield differentials to the objective of minimizing cost of error.
Data regarding the level of accuracy in nutrient application level dependent upon previous
application rate was needed in ascertaining an optimal entry and exit point for each location.
Unpublished data underlying the study by Fulton et al. (2001) was used to run regression analyses
to estimate this application error. Fulton et al. (2001) found a sigmoid response of nutrient amount
applied across distance as application rate increased but a linear response as application rate
decreased. Therefore, two regression equations have to be estimated to predict absolute application
error as a function of prior rate of application and the current desired rate of application; one
equation for increasing rate changes and another for decreasing rate changes. Unlike Fulton et al.
(2001), the focus was upon error as a function of rate change rather than altering distance.
Consequently, a linear form was assumed for both the increasing and decreasing rate of application
amounts. The general form of the regression equation form was:
ApplicationError = β0 + β1(DesiredAmount) + β2(PriorRate)
(5)
The estimated values of the beta coefficients for the case of increasing rate changes were:
ApplicationError = -27.84 + 0.384*(DesiredAmount) + 0.084*(PriorRate)
(6)
R2 = 0.23
The estimated values of the beta coefficients for case of decreasing rate changes are:
ApplicationError = 101.50 + 0.234*(DesiredAmount) - 0.583*(PriorRate)
(7)
R2 = 0.25
Consequently, the application error depends on the path of travel given it is a function of prior rate.
Regression results were not especially good indicating that further research is needed in
developing this underlying data. Nonetheless, they were not unreasonable and were deemed
acceptable for demonstrating the economic model.
A nutrient prescription map was also required. Two small sections of a potash prescription map for
a Shelby County producer in Kentucky for corn were used as examples. The average grid was 0.38
ha for the first field section totaling 3.30 ha and 0.40 ha for the second field section totaling 3.64
ha. This would actually require four passes with a spinner spreader truck for complete coverage
but the initial analysis herein assumed application errors calculated on a midpoint of grid to mid
point of grid basis. Further modeling could disaggregate these grids into subgrids or cells to
properly account for swath width of the spinner spreader truck used to apply potash. A visual
representation of the two simple 3 X 3 grid subsections of the field along with potash requirements
and land areas is presented in Figure 1. An operator could drive from cell 1 to cell 2 and so on
around the field consecutively representing a path denoted as 123654789. Alternatively an operator
could apply nutrient material following a path of 147852369, depicting going down the field on
the left, going up the middle and back down on the right. A multitude of possible paths therefore
exist including horizontal movement, vertical movement, diagonal movement, skipping cells and
traversing portions of the field more than once. The optimal path that minimizes the application
error by correctly considering changes in the desired application rate therefore assumes importance
Precision Agriculture
173


---

Results and discussion
The optimal path and error results are shown in Table 1. For field portion A, the optimal path is to
traverse the cells in the order of 142356987, resulting in a total absolute error of about 77 kg or
23.19 kg/ha which translates to 8.88% of the required amount prescribed. Investigation of
alternative paths demonstrates the superiority of the optimal path. Even a slight change of path
(142536987) creates almost 30% more application error (129.86% of optimal). The optimal path
also compares favorably to more traditional left and right or down and up paths that lead to 65%
and 48% more absolute error, respectively. Diagonal paths displayed slightly less unfavorable
results with 31% and 40% greater absolute application error. It should be noted that these are
sizable error differences related to even traditional, but simple, back and forth paths indicating the
possibility that the model described might be used to provide general guidelines for paths to reduce
error based on, for example, number of rate increases versus rate decreases. A doubling of the
estimated error function coefficients of equations 6 and 7 was examined in a sensitivity analysis.
Interestingly, the best solution under this scenario required skipping part of the field (cell number
3 with a prescribed application rate of 77 kg/ha). This is a direct result of creating even more error
on other parts of the field as a result of alterations in rate change as the spinner spreader truck
travels. Furthermore, a doubling of error did not double the optimal total application error (190%
of optimal) given the path was altered in response to the different estimated error.
The second field example (Field B) demonstrated the uniqueness of the optimal path to the
underlying prescription map. This example displayed a greater total absolute error of 103 kg and
error per land area of 28.24 kg/ha but less relative error as a percent of required prescription at
7.22%. While alternative paths still resulted in greater error of up to 22%, results did not differ as
substantially as in the first field highlighting the observation in precision agriculture that
variability of the field influences results. A doubling of error estimates again resulted in an optimal
path calling for skipping part of the field (cell 9 with a prescribed rate of 77 kg/ha). Overall, the
results from both of these examples highlight a need to reconsider the traditional mentality of
nutrient application in light of variable rate technology. While this is intended as a simple example
to illustrate the potential of the optimization model and requires improved data, there is evidence
to support the need to consider application error in nutrient management decisions. The path of
application also should be considered in the light of application error.
174
Precision Agriculture
Field A 
 
Field B 
1 
0 kg/ha 
0.41 ha 
2 
129 kg/ha 
0.41 ha 
3 
77 kg/ha 
0.27 ha 
 
1 
0 kg/ha 
0.31 ha 
2 
147 kg/ha 
0.34 ha 
3 
106 kg/ha 
0.48 ha 
4 
101 kg/ha 
0.41 ha 
5 
128 kg/ha 
0.40 ha 
6 
0 kg/ha 
0.39 ha 
 
4 
89 kg/ha 
0.41 ha 
5 
129 kg/ha 
0.41 ha 
6 
112 kg/ha 
0.56 ha 
7 
89 kg/ha 
0.40 ha 
8 
80 kg/ha 
0.30 ha 
9 
111 kg/ha 
0.33 ha 
 
7 
136 kg/ha 
0.49 ha 
8 
134 kg/ha 
0.38 ha 
9 
77 kg/ha 
0.27 ha 
Figure 1.Visual representation of the example fields depicting cell number, potash requirement
and area.


---

Conclusion
It is important to consider error sources in variable rate application. The path of travel taken to
apply material is one such source; a model which solves for the optimal path can therefore be used
to reduce this error as related to the influence of nutrient application rate change. A successful
formulation using a traveling salesperson framework was illustrated with two simple examples.
Results indicated that active consideration of the path can substantially reduce the amount of
application error given the difference in changes of desired application rates. Even a seemingly
simple decision such as whether to go up and down a field or left and right has the potential of
greatly impacting the application error. Further research is needed to improve the underlying data
used by the model as well as to consider objective functions reflecting overall economic cost of
application as opposed to minimizing absolute application error.
Acknowledgements
The authors wish to thank Mike Ellis, a Shelby County producer and precision agriculture user for
continued sharing of data and insights. This material is based upon work supported by the
Cooperative State Research, Education and Extension Service, U.S. Department of Agriculture,
under Agreement No. 2002-34408-12767. Any opinions, findings, conclusions, or
recommendations expressed in this publication are those of the authors and do not necessarily
reflect the view of the U. S. Department of Agriculture. The authors also wish to thank two
anonymous reviewers and the editor for helpful recommendations.
Precision Agriculture
175
Table 1. Optimal and experimental path and potash application error results.
Field
Error
Path
Skipped
Potash Application Error Results
Percent of 
Level
Cells
Optimal 
Total 
Per Area 
Percent of 
Error
(kg)
(kg/ha)
Required
A
Base
142356987
None
76.60
23.19
8.88
100.00
A
Base
142536987
None
99.47
30.11
11.53
129.86
A
Base
123654789
None
124.44
37.67
14.43
162.45
A
Base
147852369
None
113.01
34.21
13.10
147.53
A
Base
142357896
None
100.46
30.41
11.65
131.15
A
Base
124753689
None
107.64
32.59
12.48
140.52
A
Double
14269587
3
145.87
44.16
16.91
190.44
B
Base
145236987
None
102.85
28.24
7.22
100.00
B
Base
123698745
None
122.19
33.55
8.58
118.81
B
Base
123654789
None
124.17
34.09
8.72
120.73
B
Base
147852369
None
119.92
32.93
8.42
116.60
B
Base
142357896
None
111.80
30.69
7.85
108.70
B
Base
124753689
None
125.90
34.57
8.84
122.41
B
Double
14523687
9
202.30
55.54
14.21
196.69


---

References
Applegate, D., R.E. Bixby, V. Chvatal, and W. Cook. 1988. On the solution of traveling salesman problems.
Documenta Mathematica - Extra Volume. ICM III 645-658.
Babcock B.A. and G.R. Pautsch. 1998. Moving from uniform to variable fertilizer rates on Iowa corn: Effects
on rates and returns. Journal of Agricultural and Resource Economics 23(2) 385-400.
Bellmore, M.,and G. Nemhauser. 1968. The traveling salesman problem, a survey. Journal of Operations
Research 16 538.
Bland, R.E., and D. F. Shallcross. 1987. Large Traveling Salesman Problem Arising from Experiments in X-
ray Crystallography: A Preliminary Report on Computation. Technical Report No. 730, School of OR/IE,
Cornell University, Ithaca, New York.
Bongiovanni, R. and J. Lowenberg-DeBoer. 1999. Economics of variable rate lime in Indiana. In: Precision
Agriculture: Proceedings of the 4th International Conference on Precision Agriculture Part B, edited by
P.C. Robert, R.H. Rust and W.E. Larson, ASA/CSSA/SSA, Madison, WI , USA, pp. 1653-65.
Dantzig, G.B., D.R. Fulkerson and S.M. Johnson. 1954. Solution of a large-scale traveling salesman problem.
Operations Research 2 393-410.
English, B.C., R.K. Roberts and S.B. Mahajanashetti. 1999. Spatial break-even variability for variable rate
technology adoption. In: Precision Agriculture: Proceedings of the 4th International Conference on
Precision Agriculture Part B, edited by P.C. Robert, R.H. Rust and W.E. Larson, ASA/CSSA/SSA,
Madison, WI , USA, pp. 1633-42.
Fulton, J.P., S.A. Shearer, G. Chabra and S.F. Higgins. 2001. Performance assessment and model development
of a variable-rate, spinner-disc fertilizer applicator. Transactions of American Society for Agricultural
Engineers. 44(5) 1071-1081.
Hoffman, A.J., and P. Wolfe.1985. History. In: The Traveling Salesman Problem, Lawler, Lenstra, Rinooy Kan
and Shmoys, eds., Wiley, pp. 1-16.
Ratliff, H.D., and A.S. Rosenthal. 1981. Order-Picking in a Rectangular Warehouse: A Solvable Case for the
Traveling Salesman Problem. PDRC Report Series No. 81-10. Georgia Institute of Technology, Atlanta,
Georgia.
Thrikawala, S., A. Weersink, G. Kachanoski and G. Fox. 1999. Economic feasibility of variable-rate technology
for nitrogen on corn. American Journal of Agricultural Economics 81(4) 914-927.
176
Precision Agriculture
