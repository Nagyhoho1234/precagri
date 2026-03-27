# Development of decision rules for site-specific N fertilization by the application of data mining techniques

*Source: Precision Agriculture (Stafford & Werner), pages 712-717*

Development of decision rules for site-specific N fertilization by
the application of data mining techniques
G. Weigert1 and P. Wagner2
1TU Muenchen-Weihenstephan, 85350 Freising-Weihenstephan, Germany
2Martin-Luther-Universität Halle, Landwirtschaftliche Betriebslehre, 06099 Halle, Germany
georg.weigert@wzw.tum.de, wagner@landw.uni-halle.de
Abstract
An integrated system using site-specific data for the development of decision rules for variable rate
N Fertilization is proposed. In the paper, each step of this process which consists of data gathering,
data storing, data processing and data analysis is presented. The emphasis is placed on performing
data analysis by Data Mining Methods. Initial results are promising. A neural network trained with
single year data showed high accuracy in predicting yield. It also showed that the major part of
decision rules could be soil electrical conductivity, vegetation index and draft force.
Keywords: N fertilization, information system, data mining
Introduction
To realise the potential economic benefits of precision farming, there still remain some critical
tasks. There are well-developed technical solutions to collect spatial data about soil and plant
parameters, but the critical point is the use of the data for practical management decisions: the
dependencies of the potential spatial parameters on each other, and especially their influences on
yield, are widely unidentified. In contrast to the hypothesis-testing exact-trials (Weber, 2001), this
paper proposes the retrospective view where information about optimum N fertilization is
extracted from on-farm data. For this purpose, an integrative and mainly automated system is under
development to enable the efficient collection of site-specific data and to use this data for site-
specific management decisions.
The extraction of decision rules about variable rate N Fertilization is part of an interdisciplinary
precision farming research project at the TU Weihenstephan (Germany). This project is called
“Information System Site-Specific Crop Management Dürnast” (IKB). The designated methods
for this task are Data Mining Methods and, additionally, expert interviews.
Materials and methods
A key role for a Management Information System (MIS) (Linseisen, 2001) is to provide
recommendations for variable N Fertilization. The MIS was developed within the first stage of the
IKB project and forms the basis for collecting, storing and (pre-)processing spatial data for the
analysis of various management questions. The concept of an adapted MIS is represented by a
circular process (Figure 1), starting from collecting relevant site specific data, storing and
processing data, up to the analysis of the data, and finally to the implementation of decision rules.
Practical on-farm collection of spatial data can be efficiently accomplished. Efficiency is
improved by using (remote-)sensing instead of soil test information (Kilian and Malzer, 2001).
Therefore, spatial data is collected with an automatic process data acquisition system
(Auernhammer, 1999) installed on standard machinery. This technology automatically records,
first, spatial point data about parameters concerning the in-field operation itself (e.g. the actual rate
of applied N Fertilizer, seed rate and speed) and, second, parameters concerning plant vitality and
Precision Agriculture
711


---

soil property data by the use of special sensors. Examples of sensing systems in use are yield
monitoring, spectroscopic, soil conductivity and top soil draft force measurements (Durlesser,
1999; Liebler et al. 2001). The collected process data are stored in a database and can be used for
different management objectives such as a site-specific cost accounting system. The ‘data
warehouse’ is complemented with additional data such as climate data which is not obtained on a
site-specific basis.
Data (pre-)processing is done by geographic information systems (GIS). The following functions
of the MIS are useful to get consistent and valid data:
•
Data Preparation (including selecting, cleaning, and formatting data)
•
Spatial interpolation
•
Variable rastering, which enables variable grid sizes in tramline direction and partial working
width
•
Transformation of different point data into aggregated site data
The objective is to get datasets of sites with nearly homogeneous conditions, so that a dataset can
be seen as a case representing a plot of a virtual N Fertilization experiment.
Data analysis
Decision rules are developed with the predictive ability of data mining concepts. The technical
objective of data mining is to learn from specific examples. The basis for most of the data mining
techniques is the common Spreadsheet Data Format (Weiss and Indurkhya, 1998). For this format,
data has to be transformed so that each row represents one case and each column represents one
measured parameter, a so-called feature of the case. The task is to find the right features, which
determine a target variable. For this purpose, direct modelling (Pokrajac and Obradovic, 2001) is
proposed: the target variable is a simplified N cost-adjusted output function (G). It represents the
financial gain which consists of the output yield (Y) value (unit price pY) less the cost of the applied
amount of fertilizer (fN) times its unit price pN.
This function is assumed to be site- (and year-) specific as a result of a site- (and year-) specific
underlying yield function. Site-specific financial gains (G) are to be maximized by varying the only
controllable factor, N Fertilization.
G = pY * Y(x1,x2,...,z1,z2,...,fN) -pN * fN →max!
(1)
712
Precision Agriculture
Automated Aquisiton of 
Process Data 
Spatial Data
Data-Preparation and Data-
Processing 
• Application of Data Mining 
Techniques
• Extraction of Decison 
Rules
Data-Analysis
Additional 
Data
Automated Aquisiton of 
Process Data 
Spatial Data
Data-Preparation and Data-
Processing 
• Application of Data Mining 
Techniques
• Extraction of Decison 
Rules
Data-Analysis
Additional 
Data
Figure 1. Concept of a MIS for optimization of variable rate N Fertilization.


---

Therefore, the site-specific yield (Y) has to be analyzed. The outcome of this function is assumed
to be determined, first, by the variable input factor, i.e. the amount of applied N fertilizer (fN). If
the application of the N Fertilizer is split, then the N fertilization rate (fN) can be separated into
the sub-rates (fN1, fN2,...fNn). Furthermore, according to the assumption, the yield function is
dependent on site-specific features (x1,x2,...,xx), and finally, on additional factors (z1,z2,..,zz).
Spatial data is collected using the previously mentioned automatic process data acquisition system.
Promising sensing devices are yield monitoring and spectroscopic measurement. Useful data from
the operation itself could be draft force, date of sowing and seed rate.
Relevant additional data predominantly consists of climate data in order to take the year-specific
characteristics into account. Examples for additional features are monthly rainfall and monthly
temperature sum. Figure 2 shows an example for potentially direct modelling of data in the
spreadsheet standard format.
Data in this format can be used to estimate the yield function (and consequently the G-Function)
by nonlinear regression using e.g. neural networks.
Neural networks are an appropriate method of regression if there are complex functions with
nonlinear dependencies and significant interactions. The inputs for neural networks are the feature
values of a case. Using standard learning algorithms, a neural net is adapted to training cases. A
trained neural net is used to predict the site- (and year-) specific yield, Y. The performance of the
prediction is tested by the cross validation technique.
There is only a finite and small set of possible fertilization rates due to limited technical accuracy
and environmental constraints. Therefore, the following optimization of fN on an approximated Y-
function can be done efficiently by sequential search, i.e. a basic search algorithm.
Each sub-rate has to be optimized based on the information status up to the date of application.
Thus, the optimization of N rates for later applications benefits from the knowledge of more
features, for example of the previous N rate.
Due to the limited explanatory capabilities of neural nets, further Data Mining methods such as
Decision Tree or Association Rule mining techniques may be used to extract the decision rules
(Weiss and Indurkhya, 1998). These rules are presented to crop production experts to avoid
erroneous conclusions. Eventually, the learned or developed rules can be tested and analyzed again
by the use of the MIS in on-farm trials.
Precision Agriculture
713
Spatial-Data (x1,x2,..)
Variable Input-
Factor fN
21
45
35
...
723,1;..
730,5;..
725,3;..
...
x1
Vegetation 
Index  
(REIP*,nm)
x2
Draft-Force
(kN)
64,79,50
80,77,65
46,51,60
...
?
?
?
...
x3
Hist. Yield
(dt/ha)
x4
Sensor 4
(X)
60,70,60
80,40,90
90,60,80
...
53
71
64
...
Output (Y)
Y
Yield
(dt/ha)
fN
Fert.-Rates
(kg N/ha)
z1
Temp. May 
(°C)
15
15
15
...
Additional Features 
(z1,z2,..)
z2
Climate 2 
(Z)
?
?
?
...
0001
0002
0003
...
Features
Cases
* REIP: Red Edge 
Inflection Point
Spatial-Data (x1,x2,..)
Variable Input-
Factor fN
21
45
35
...
723,1;..
730,5;..
725,3;..
...
x1
Vegetation 
Index  
(REIP*,nm)
x2
Draft-Force
(kN)
64,79,50
80,77,65
46,51,60
...
?
?
?
...
x3
Hist. Yield
(dt/ha)
x4
Sensor 4
(X)
60,70,60
80,40,90
90,60,80
...
53
71
64
...
Output (Y)
Y
Yield
(dt/ha)
fN
Fert.-Rates
(kg N/ha)
z1
Temp. May 
(°C)
15
15
15
...
Additional Features 
(z1,z2,..)
z2
Climate 2 
(Z)
?
?
?
...
0001
0002
0003
...
Features
Cases
* REIP: Red Edge 
Inflection Point
Figure 2.An example of a standard spreadsheet model for the Development of N Fertilization
rules.


---

Results
A neural network model developed from approximately 400 sites of a single year was tested. The
sites with the corresponding datasets were taken from a 9 ha field with heterogeneous soil
properties and different N fertilizer treatments. Figure 3 shows the preliminary results. In this
model, the applied features have a very different relative importance2 for the prediction of the target
value “yield”. Electrical conductivity (EM 38), draft force and the second fertilization rate (Fert.
Rate 2) with the corresponding vegetation index (t=2) seem to have a major influence on yield. In
contrast, the third fertilization rate and the corresponding vegetation index (t=3) are likely to have
a minor influence. A possible explanation could be a stronger impact of the third (i.e. last)
fertilization on the protein level of the crop than on its yield. As there was no variation in the input
data for the first fertilization rate (Fert. Rate 1), its low predictive capability is not surprising and
should rise with a higher variability in the input data. The analysis of the model helps to improve
on-farm data selection. In this example, on-farm data with an earlier N application are necessary
to recheck particular predictive capabilities. The overall estimated accuracy1 of predictions by this
set of features amounts to 92%. This shows that data collected by the set of sensing devices contain
valuable information about factors determining yield variability.
Discussion
As in every regression, the quality of the estimated function, and therefore the quality of decision
rules, depends on the input data and on the training data. Both the quantity and quality of the
training data determine the quality of the outcome. Especially to find out the climatic influence
and its various dependencies on other features, a large set of data is required (Drummond et al.,
2000). Naturally, high similarities of a case, if compared to the training data, result in better
prediction. For new situations, e.g. varietal specific needs, new training data is required in order
to get adequate decision rules. Remaining critical questions are the selection of adequate features
to estimate the yield function and the quality of the corresponding sensing devices.
Nevertheless, the use of the MIS in combination with Data Mining Methods enable highly efficient
on-farm research, particularly due to the growing number of databases and improved sensing
methods.
714
Precision Agriculture
x3
Draft-Force
x4
Hist. Yield
1998
x5
Hist. Yield
1996
Features
Relative Importance
of Inputs2
0.11
0.08
0.05
fN2
Fert.-Rate2
fN1
Fert.-Rate1
fN3
Fert.-Rate3
0.16
0.05
0.04
x1
Vegetation 
Index t = 2  
(REIP)
x2
Vegetation 
Index t = 3  
(REIP)
0.12
0.03
Software: Clementine 7.0, SPSS, default values
Estimated accuracy1 : 91.73%
Input Layer: 9 neurons
Hidden Layer 1: 3 neurons
Output Layer: 1 neuron
x3
EM 38
0.19
1) Estimated Accuracy: Differences between the predicted values and the 
actual values in the training data  
(0.5-(abs(Actual – Predicted)/(Range of Output Field))) * 100 %
2) Relative Importance: Results of the sensitivity analysis, varying between 
0 (a field that has no effect on the prediction) and 1 (a field that copletely 
determines the prediction)
x3
Draft-Force
x4
Hist. Yield
1998
x5
Hist. Yield
1996
Features
Relative Importance
of Inputs2
Features
Relative Importance
of Inputs2
0.11
0.08
0.05
fN2
Fert.-Rate2
fN1
Fert.-Rate1
fN3
Fert.-Rate3
0.16
0.05
0.04
fN2
Fert.-Rate2
fN1
Fert.-Rate1
fN3
Fert.-Rate3
0.16
0.05
0.04
x1
Vegetation 
Index t = 2  
(REIP)
x2
Vegetation 
Index t = 3  
(REIP)
0.12
0.03
x1
Vegetation 
Index t = 2  
(REIP)
x2
Vegetation 
Index t = 3  
(REIP)
0.12
0.03
Software: Clementine 7.0, SPSS, default values
Estimated accuracy1 : 91.73%
Input Layer: 9 neurons
Hidden Layer 1: 3 neurons
Output Layer: 1 neuron
x3
EM 38
0.19
x3
EM 38
0.19
1) Estimated Accuracy: Differences between the predicted values and the 
actual values in the training data  
(0.5-(abs(Actual – Predicted)/(Range of Output Field))) * 100 %
2) Relative Importance: Results of the sensitivity analysis, varying between 
0 (a field that has no effect on the prediction) and 1 (a field that copletely 
determines the prediction)
Figure 3.Analysis of a trained neural network for yield prediction.


---

Conclusions
The generated neural network model can be used to predict the optimum site specific N treatment
in future on-farm trials in order to evaluate its performance under different conditions.
Simultaneously, hereby collected data can be used to improve the robustness of the model. In order
to gain further insights into spatial relationships, spatial data mining methods have to be
implemented in the ongoing project.
Acknowledgements
This project is funded by the „Deutsche Forschungsgemeinschaft - DFG”
References
Auernhammer, H. 1999. Precision farming for site-specific fertilization. In: Zeitschrift für Agrarinformatik,
Münster-Hiltrup, H3, pp. 58-66.
Drummond, S.T., Sudduth, K.A., and Joshi, A., 2000. Predictive ability of neural networks for site-specific
yield estimation, Paper presented at 2nd International Geospatial Information in Agriculture and Forestry
Conference, Lake Buena Vista, Florida, 2000, http://www.fse.missouri.edu/mpac/pubs/drummond.pdf,
viewed 13.01.2003.
Durlesser, H, 1999. Bestimmung der variation bodenphysikalischer parameter in raum und zeit mit
eletromagnetischen induktionsverfahren (Determination of the spatial and temporal variation of soil
physical parameters using a electromagnetic induction method), Shaker Verlag, Aachen, Germany.
Kilian, B., Malzer, G. 2001. The value for variable rate nitrogen applications: a comparison of soil test,
topographical, and remote sensing information, Selected Paper American Agricultural Economics
Association 
Annual 
Meeting, 
Chicago, 
IL, 
2001 
http://agecon.lib.umn.edu/cgi-
bin/pdf_view.pl?paperid=2722, viewed: 13.01.2003.
Liebler, J., Sticksel, E., and Maidl, F.-X. 2001. Field spectroscopic measurements to characterise nitrogen status
and dry matter production of winter wheat. In: Proceeding of the 3rd European Conference on Precision
Agriculture , eds. G Grenier and S Blackmore, agro Montpellier, France, pp. 935-938.
Linseisen, H. 2001. Development of a precision farming system. In: Proceeding of the 3rd European
Conference on Precision Agriculture, eds. G Grenier and S Blackmore, agro Montpellier, France, pp. 689-
694
Pokrajac D., and Obradovic Z. 2001. Neural network-based software for fertilizer optimization in precision
farming. In: Proceedings International Joint Conference on Neural Networks, Vol. 3, pp. 2110-2115
Weber, E. 2001. Der landwirt als exaktversuchsansteller dank gps und biometriesoftware - utopie oder chance
für das precision farming? (The farmer as an operator of exact trials due to gps and biometric software -
utopia or chance for precision farming) In: DLG Arbeitsunterlagen Pflanzenproduktion, DLG Verlag,
Germany, pp. 33-37
Weiss, S. M., and Indurkhya, N. 1998. Predictive data mining: a practical guide, Morgan Kaufmann Publishers,
Inc. San Francisco, California
Precision Agriculture
715
