# Pages 221-240

*Source: Hyperspectral & Multispectral Imaging for PA, pages 221-240*

Agronomy 2024, 14, 941
analysis model, which was introduced in the early 20th century. SVM was generated in the
1960s, which performs well in high-dimensional spaces and is especially suitable for the
case of a few samples. RF was developed in 1995, contains multiple decision trees, and has
good immunity to outliers. As one of the most outstanding models in machine learning in
the past decade, XGBoost is a signiﬁcant promotion of the gradient-boosting decision tree.
Next, we introduce them brieﬂy.
2.5.1. Logit-R
Logit-R is a generalized linear regression model. It ﬁrst estimates the probability of an
event occurring based on a given dataset of independent variables and then uses a step
function or sigmoid function to achieve the purpose of sample classiﬁcation. With this
simple and easy-to-operate idea, Logit-R has become one of the frequently employed
techniques for classiﬁcation in the ﬁeld of machine learning. It was originally used for
binary classiﬁcation tasks. Some meaningful extensions, such as multinomial Logit-R,
are used to handle multi-classiﬁcation tasks. Meanwhile, regularized versions, like L1 or
L2 regularization, help to prevent overﬁtting by penalizing large coefﬁcients. However,
Logit-R cannot solve linear inseparable problems and nonlinear problems since the essence
of this method is to classify by generating a straight line or a hyperplane.
2.5.2. SVM
SVM is a popular statistical theory-based learning method. The core idea is to ﬁnd
a segmentation hyperplane so that the points on both sides are as far away as possible
from the hyperplane, i.e., the maximum spacing hyperplane. Mapping data to higher
dimensional spaces using kernel functions makes the samples easier to separate in a new
space; in the meantime, it avoids the computation of nonlinear surface segmentation in
the original input space. A linearly separable binary classiﬁcation hyperplane can be
expressed as ω · x + b = 0 with a constraint of y(ω · x + b) ⩾1, whose optimal solution
can be obtained via the Lagrange function. Additionally, by introducing a regularization
parameter, it is easy to control the penalty for classiﬁcation errors. In the method of SVM,
the penalty coefﬁcient C is a critical parameter. The smaller values of C will allow some
sample classiﬁcation errors but will produce larger intervals. Conversely, the larger C
will strictly penalize classiﬁcation errors and may lead to more compact but complex
decision boundaries. SVM is an efﬁcient method for representing complex functional
dependencies in high-dimensional spaces [45–47]. SVM can be used to process the data
with nonlinear features; however, its classiﬁcation results mainly depend on the selection of
kernel functions. Therefore, parameter tuning is important when applying support vector
machine modeling for classiﬁcation.
2.5.3. RF
RF is a parallel ensemble learning algorithm through random sampling and selecting
features, which is based on bootstrap aggregation. It constructs multiple decision trees and
integrates them to improve the model performance and generalization ability. With these
advantages, it has a good ability to process high-dimensional and large-scale datasets with
good immunity to noisy data. In addition, overﬁtting will not occur even without the need
for complex parameter tuning in real data modeling.
2.5.4. XGBoost
XGBoost is a class of integrated algorithms based on gradient-boosted trees proposed
by Chen [48]. Gradient boosting is an integrated learning method that iteratively adds
multiple base learners (decision trees) by learning on the residuals of the previous round of
base learners, thereby reducing the prediction error and improving the overall performance.
With the base learner of classiﬁcation and regression tree (CART), XGBoost is a scalable
machine learning system that can be used to solve classiﬁcation and regression problems. It
predicts the output by using the K additivity function consisting of multiple weak classiﬁers:
214


---

Agronomy 2024, 14, 941
ˆy = ∑K
k=1 fk(xi), fk ∈F, where F is the ensemble space of CART. To learn the set of functions,
a regularization objective is typically included to minimize the objective function [49]:
L(φ) = ∑i τ( ˆyi, yi) + ∑k Ω( fk), where Ω( f ) = γT + 1
2λ|ω|2. By using gradient boosting
methods and iterative strategy, XGBoost adopts parallel and distributed computation.
Moreover, the XGBoost makes full use of hardware acceleration and multi-threaded
processing to accelerate the training process, which greatly improves computational ef-
ﬁciency; therefore, it can be used to solve large-scale problems. Moreover, XGBoost can
handle advanced, complex feature spaces and, through techniques such as weight ad-
justment and sampling strategies, can handle data that are highly unbalanced in class
distribution to make accurate predictions [48,50–54].
The XGBClassiﬁer function of the XGBoost module in the scikit-learn extension li-
brary has three types of arguments: regular parameters, model parameters, and learning
parameters. n_estimators and learning_rate are some of the most important parameters in
the model parameters and learning parameters, respectively. Among them, n_estimators is
the number of decision trees used in constructing the gradient boosting model. A larger
value of n_estimators means that the model has more decision trees and therefore higher
complexity and learning capacity. Increasing n_estimators can improve model performance,
especially when working with complex problems or large datasets. However, if n_estimators
is set to be too large, the model may overﬁt the training data, resulting in a decrease in
generalization performance on new data and an increase in training time. learning_rate
is the step size that controls how much each base learner (decision tree) learns about the
residuals during an iteration. A smaller value of learning_rate means that the model weights
are updated less at each iteration, so training will be slower. The value is a ﬂoating point
number between 0 and 1, with a default value of 0.3. A smaller learning_rate improves
the stability and generalization of the model and reduces the risk of overﬁtting. However,
training time may increase with a smaller learning_rate. Optimization techniques can be
used to ﬁnd the best combination of hyperparameters to obtain the best model performance.
2.6. Performance Evaluation
Accuracy indicates the proportion of samples correctly classiﬁed by the model for the
entire test dataset. The average accuracy (Acc) is the most widely employed performance
measure for classiﬁcation models. For the unbalanced classiﬁcation data, however, there is
a ﬂaw in this metric that cannot truly reﬂect the classiﬁcation level of the model. Naturally,
several metrics such as precision (Pre), recall (Rec), and F1 score are designed to supplement
the average accuracy rate. In this work, we focus on the 3-categorization rapeseed seed
color classiﬁcation task. The above-evaluating indicators are calculated separately for
each category. The category of interest is regarded as the positive class, and all others
are negative classes. Four kinds of predictions are deﬁned for a certain class on the test
set: (1) TP: refers to the number of samples in the positive class that the model accurately
predicts; (2) FN: refers to cases where the model misclassiﬁes a sample that is a positive
class as a negative class; (3) FP: refers to the number of positive classes is mistakenly
predicted as the negative class; and (4) TN: represents the number of samples in the
negative class that the model correctly predicts. The confusion matrix is shown in Figure 5.
Accordingly, Acc, Pre, Rec, and F1 are given by Equation (14). The K-fold cross-validation
is used to evaluate the performance of models. The calculation process is then repeated
100 times to mitigate the inﬂuence of randomness.
⎧
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎨
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎩
Acc =
TP + TN
TP + FN + FP + TN ,
Pre =
TP
TP + FP,
Rec =
TP
TP + FN ,
F1 =
2TP
TP + FP + FN .
(14)
215


---

Agronomy 2024, 14, 941
Figure 5. Confusion matrix of 3-categorization (left), where a11, a22, and a33 denote the correct
categorization for each class, respectively. Taking class 1 as an example of interest, TP, TN, FP, and FN
are shown on the (right) panel.
3. Results
According to the framework shown in Figure 2, each sample in the hyperspectral
dataset is transferred into a network (graph) structure by using the VG algorithm. For each
network, the ﬁve network attributes are extracted, whose basic statistics are shown in
Table 2. The numerical differences in different categories help to classify them. Following
this, we enter the experimental process of the classiﬁcation task. Three aspects of com-
parison experiments, namely, comparison among classiﬁers, comparison among features,
and impact of model parameters, are considered in this process. The results are reported in
each subsection.
Table 2. Statistical description of the global network attributes of the three categories samples.
Attribute
Categories
Mean
Std
Min
25%
50%
75%
Max
⟨CC⟩
coral
3.60 ×10−3
8.18 × 10−4
2.11 × 10−3
3.08 × 10−3
3.50 × 10−3
4.19 × 10−3
5.66 × 10−3
brown
3.78 × 10−3
6.11 × 10−4
2.58 × 10−3
3.30 × 10−3
3.86 × 10−3
4.17 × 10−3
5.21 × 10−3
dark brown
3.71 × 10−3
8.35 × 10−4
2.12 × 10−3
3.18 × 10−3
3.54 × 10−3
4.06 × 10−3
6.71 × 10−3
NEnt
coral
0.89
0.01
0.86
0.88
0.89
0.89
0.93
brown
0.9
0.01
0.88
0.9
0.9
0.91
0.92
dark brown
0.93
0.03
0.87
0.91
0.93
0.95
0.98
γ
coral
0.19
0.11
−0.03
0.1
0.19
0.27
0.46
brown
0.19
0.13
−0.16
0.14
0.19
0.27
0.45
dark brown
0.09
0.15
−0.36
0.02
0.12
0.19
0.38
E f f
coral
2.71 × 10−3
7.75 × 10−4
1.40 × 10−3
2.25 × 10−3
2.61 × 10−3
3.02 × 10−3
4.75 × 10−3
brown
3.54 × 10−3
6.54 × 10−4
2.49 × 10−3
3.18 × 10−3
3.47 × 10−3
3.83 × 10−3
5.44 × 10−3
dark brown
4.32 × 10−3
1.27 × 10−3
2.00 × 10−3
3.43 × 10−3
4.31 × 10−3
5.00 × 10−3
9.01 × 10−3
ρ
coral
0.16
0.04
0.09
0.13
0.15
0.18
0.27
brown
0.25
0.03
0.19
0.24
0.25
0.27
0.31
dark brown
0.36
0.10
0.14
0.28
0.37
0.44
0.55
3.1. Performance Comparison among Four Classiﬁers
With the different working principles, the performance of the classiﬁers is inﬂuenced
by the features as well as the datasets. To comprehensively examine the validity of the
proposed framework of the rapeseed color classiﬁcation, the four classiﬁers mentioned
in Section 2.5 are employed in our dataset. We input the fusion features composed of
the full-band reﬂectance and the ﬁve network attributes into the classiﬁer of RF, SVM,
Logit-R, and XGBoost, respectively. The K-fold cross-validation with K = 2∼10 is executed
on the four models. The model performance presented by Acc is shown in Figure 6.
The standard deviation of the Acc calculated from 10 repetitions is also shown on each bar.
Clearly, although there is different model performance obtained from the four considered
classiﬁers, the fact of the Acc with more than 0.9 shows our model is workable. The best
performance comes from the XGBoost model, with its highest Acc reaching at 0.9315 under
9-fold cross-validation. This is not surprising since this popular method can adjust weights
on imbalanced samples adaptively, which applies to our data exactly (in our dataset,
the numbers of the three color categories are 75, 20, and 187). By contrast, the performance
216


---

Agronomy 2024, 14, 941
of the SVM classiﬁer is the worst. One of the reasons is just the impact of imbalanced
samples in our dataset.
2
3
4
5
6
7
8
9
10
0.84
0.86
0.88
0.9
0.92
0.94
0.96
Average Accuracy
RF
SVC
Logistic
XGBoost
Figure 6. Comparison of the average Acc among four classiﬁers of RF, SVM, Logit-R, and XGBoost
concerning K-fold cross-validation. The error bar represents the standard deviation calculated from
10 repetitions.
3.2. Performance Comparison among Features
In this subsection, we focus on the comparison of the model performance among
different types of hyperspectral features. Besides the network attributes and full-band
reﬂectance, we also investigate the model result from the fusion feature of nine color indices,
as listed in Table 1, which is the full-band reﬂectance. Therefore, we have six types of
features, namely, spectral reﬂectance, color index, network attributes, the fusion feature of
color index and reﬂectance, the fusion feature of network attributes and reﬂectance, and the
fusion feature of color index and network attributes. We perform the same experimental
process on them. At this time, only the XGBoost classiﬁer is employed for this purpose
due to its best performance. The result is presented in Figure 7. As expected, the fusion
feature displays better model performance than the full-band reﬂectance with every K-fold
cross-validation. Although the only network attributes produce unsatisfactory results, they
help to upgrade the model performance via the feature fusion with the spectral reﬂectance,
demonstrating that the network feature is an important supplement for the original spectral
reﬂectance. We will discuss this detail in Section 4. After fusing the two types of features,
the Acc is improved obviously under all folds of cross-validation, with the highest upgrade
rate being 1.33%.
2
3
4
5
6
7
8
9
10
0.82
0.84
0.86
0.88
0.9
0.92
0.94
0.96
Average Accuracy
Bands reflectance
Color index
Network attributes
Color+reflectance
Network+reflectance
Color+network
Figure 7. Comparison of the average Acc between six types of features with K-fold cross-validation
by using XGBoost. The error bar represents the standard deviation calculated from 10 repetitions.
217


---

Agronomy 2024, 14, 941
3.3. Performance of Parameter Tuning
As is well as known, hyper-parameter selection is critical in machine learning, which
affects the model performance greatly. In this subsection, we try to achieve optimal model
performance by parameter tuning. Generally, grid search is a universal method for ex-
ploring model hyper-parameters; however, it has huge time complexity. To efﬁciently
address the hyperparameter tuning, the sparrow algorithm [55] was proposed, which is a
metaheuristic bio-inspired optimization algorithm inspired by the foraging and evasion
behaviors of sparrows. In the sparrow algorithm, individuals are divided into two cate-
gories: producers and foragers. Producers behave like resource seekers, actively searching
for potential solutions in the solution space, akin to foraging. Foragers are responsible for
collecting these solutions through interactions with producers, similar to how sparrows ob-
tain food from their peers. The sparrow algorithm utilizes random optimization techniques
to perform global and local searches in the solution space for model parameter optimiza-
tion. In what follows, we apply the sparrow algorithm to ﬁnd the optimal parameter in
the XGBoost model. The two optimal parameters of n_estimators and learning_rate of the
XGBoost model are autonomously searched, as listed in Table 3 for K-fold cross-validation
(K = 2∼10), which is expected to bring better model performance. Figure 8 illustrates the
results obtained from the fusion feature of network and bands before and after parameter
tuning under 2∼10-fold cross-validation. It is seen that the Acc has improved slightly under
all folds cross-validation after tuning with the maximum upgrade rate of 1%, as shown
in the insert plot. Quantitatively, the average classiﬁcation result under ﬁve-fold cross-
validation is listed in Table 4, where the three evaluative indicators deﬁned by Equation (14)
are shown on the left side and the confusion matrix is shown on the right side.
Table 3.
Optimal parameters of the XGBoost model for each fold of K-fold Cross-validation
(K = 2 to 10) Using the Sparrow Algorithm.
K
2
3
4
5
6
7
8
9
10
n_estimators
1500
1500
10
1500
620
77
1500
1500
1443
learning_rate
0.3
0.3
0.3
0.3
0.3
0.01
0.3
0.3
0.3
ﬁtness value
0.397
0.159
0.162
0.144
0.106
0.102
0.095
0.063
0.073
2
3
4
5
6
7
8
9
10
0.91
0.92
0.93
0.94
0.95
0.96
before
after
2
4
6
8
10
K
0
0.2
0.4
0.6
0.8
1
Updata rate (%)
Figure 8. Comparison of the average Acc calculated from the fusion feature of network and spectral
reﬂectance before and after parameter tuning.
218


---

Agronomy 2024, 14, 941
Table 4. The average classiﬁcation result under ﬁve-fold cross-validation. The left one shows the
results of precision, recall, and F1-score. The right one shows the corresponding confusion matrix.
Pre
Rec
F1-Score
Support
0
1
2
0
0.92
0.95
0.93
75
0
71
2
2
1
0.75
0.70
0.67
20
1
2
12
6
2
0.96
0.97
0.96
187
2
4
2
181
Acc
0.94
282
3.4. Misclassiﬁcation Sample Analysis
In this subsection, we focus on the misclassiﬁed samples, which may help us better
understand the rapeseed classiﬁcation mechanism. According to the confusion matrix
shown on the right side of Table 4, we record the 18 misclassiﬁed samples in Table 5, where
‘Center label’ refers to the class label that has the shortest average Euclidean distance
between the misclassiﬁed sample under consideration and the classes in the training set,
and ‘Closest label’ refers to the class label of the nearest neighbor (denoted as Closest ID, see
the second column on the right of the table) of the misclassiﬁed sample being considered.
Three situations can be concluded: namely, the sample is misclassiﬁed to the class with the
center label (Case I), the sample is misclassiﬁed to the class with the closest label (Case II),
and the other case (case III).
Table 5. The three situations of the 18 misclassiﬁed samples.
Misclassiﬁed ID
True Label
Pred Label
Center Label
Closest ID
Closest Label
Case I
30
0
1
1
37
2
41
0
1
1
121
2
66
0
2
2
136
2
73
0
2
2
81
2
71
1
2
2
77
1
77
1
2
2
179
2
153
1
2
2
168
2
121
2
1
1
41
0
122
2
1
1
109
2
Case II
84
1
2
1
124
2
93
1
2
1
77
2
98
1
2
1
102
2
37
2
0
1
30
0
54
2
0
2
47
0
131
2
0
1
94
0
134
2
0
2
55
0
Case III
86
1
0
1
99
1
100
1
0
1
36
1
For case I, there are nine misclassiﬁed samples (#66, #73, . . . , #121), whose predicted
label is the class with the center label, suggesting that they are closer to these classes. We
show the samples with index #73 and #77 as an example in Figure 9a. Both of them are
closest to class 2 from the spectral reﬂectance curve; thus they were misclassiﬁed to class 2.
For case II, there are seven misclassiﬁed samples (#84, #93, . . . , #134), whose predicted label
is the class with the closest label according to their nearest neighbor’s label. The sample with
index #84 is exactly this case, as shown in Figure 9b, whose nearest neighbor is #124 with
label 2; hence, it was misclassiﬁed to class 2. In both ﬁgures, Dis means Euclidean distance.
Now, let us pay attention to samples #100 and #86, which do not belong to the above two
cases. They are misclassiﬁed to Class 0; however, the closest sample to them is not in Class
0. This forces us to search for new potential evidence. According to the decision-making
process of the XGBoost model, which makes bifurcation decisions based on the importance
of features, say, the distribution of the reﬂectance may affect the classiﬁcation. To this end,
219


---

Agronomy 2024, 14, 941
Jensen −Shannon divergence (denoted as DJ−S) is employed for our consideration, which
is always used to appraise the difference between two distributions. Figure 9c and 9d
illustrate the probability density function (PDF) of the reﬂectance of the samples #100 and
#86, respectively. We calculate the DJ−S between one of them and the average reﬂectance
distribution of training samples for each class, as also shown in the legend of the ﬁgures.
For sample #100, the value of DJ−S between its PDF and the PDF of the averaged reﬂectance
of class 0 is the smallest, indicating that the sample #100 may be classiﬁed as class 0. For the
sample #86, although the class with the smallest DJ−S still comes from its true label class
(Class 1), its nearest neighbor (in the sense of minimum divergence) is the training sample
#35, which belongs to Class 0. Therefore, sample #86 may be misclassiﬁed to Class 0.
400
500
600
700
800
900
1000
Bands (nm)
0
0.2
0.4
0.6
0.8
1
1.2
1.4
Reflectance
a
400
500
600
700
800
900
1000
Bands (nm)
0
0.2
0.4
0.6
0.8
1
1.2
1.4
Reflectance
b
-0.5
0
0.5
1
1.5
2
Reflectance
0
0.5
1
1.5
2
2.5
PDF of reflectance
c
-0.5
0
0.5
1
1.5
2
Reflectance
0
0.5
1
1.5
2
2.5
PDF of reflectance
d
Figure 9. Three cases of misclassiﬁcation. (a) is an example of misclassiﬁed samples #73 and #77,
which belongs to case I; (b) is an example of a misclassiﬁed sample #84, which belongs to case II;
(c) and (d) are examples of misclassiﬁed samples #100 and #86, respectively, which belong to
the case III. Dis in upper panels means Euclidean distance, and DJ−S in bottom panels indicates
Jensen −Shannon divergence.
4. Discussions
Hyperspectral technology, as a crucial near-earth remote sensing technique, boasts
advantages such as non-destructiveness and efﬁciency, making it suitable for various
crop growth monitoring tasks. Utilizing hyperspectral sensors enables the acquisition of
spectral images and data across hundreds of bands. Different objects or surface materials
exhibit distinct spectral reﬂectance in different bands, forming a unique spectral ﬁngerprint.
Leveraging spectral ﬁngerprints allows for the effective differentiation of species types
or prediction of surface properties and chemical compositions [13,56–58]. The complex
network is a powerful tool used to understand the topological and dynamic characteristics
of complex systems [34,38,41,59]. By applying complex network analysis methods, we
can delve into the structural characteristics of spectral ﬁngerprints and unearth special
information embedded within them.
In this work, a visibility graph algorithm was adopted to extract global network fea-
tures of spectral reﬂectance, revealing non-linear structural relationships within spectral
ﬁngerprints. Through integrating original spectral reﬂectance with the network features
220


---

Agronomy 2024, 14, 941
and employing a machine learning classiﬁcation model for rapeseed seed coat color identi-
ﬁcation, we observed a signiﬁcant performance improvement compared to methods using
only original reﬂectance. We also put the fusion features consisting of the original re-
ﬂectance and spectral color index in the same model. The result shows that the recognition
accuracy is not better than using only the original spectral reﬂectance, which indicates that
the spectral color index cannot form a benign complementarity for the original spectral
reﬂectance, while the network features can do so [60]. One potential reason may lie in
the design of VG algorithms, i.e., the VG can capture the difference in the reﬂectance
among every band associated with their order, which compensates for the differential
information in variable bands of the original spectral reﬂectance. In addition, the fast-
weighted VG algorithm enhances this difference numerically and improves the efﬁciency
of network construction.
Machine learning, which has played an important role in the growth diagnosis of
modern smart agriculture, helps train intelligent models for our rapeseed color classiﬁcation.
As a popular machine learning technology, XGBoost, renowned for its gradient boosting
framework, weighted learning strategies, and parallel processing, typically outperforms
traditional machine learning methods in terms of both performance and computational
efﬁciency [48,50]. In this work, the XGBoost model is also conﬁrmed to bring the best
performance to the rapeseed color classiﬁcation task.
Since this work involves two key issues in machine learning (feature extraction and
model parameter selection), we will now discuss the sensitivity of these two issues to
the results. On the one hand, the parameter tuning, as mentioned above, is critical to
the machine learning model. In Section 3.3, we utilize the sparrow algorithm to ﬁnd
the optimal parameter combination of the XGBoost model for K-fold cross-validation
(K = 2 to 10). The optimal parameter combinations of {n_estimators, learning_rate} are quite
different from those obtained by the sparrow algorithm as listed in Table 3. Here, we
reconsider the parameter selection for the XGBoost model. At this time, we use a global
search strategy to search for the optimal parameters of n_estimators and learning_rate under
ﬁve-fold cross-validation. The n_estimators and learning_rate are set from 5 to 1630 and
from 0.005 to 0.4, respectively, with equidistant 26 and 25 values. The Acc concerning the
two parameters is shown in Figure 10. It is explained that the sparrow algorithm is a fast
optimization method that may fall into local optima. As seen from Figure 10, there are
ﬁve sets of parameter combinations (see the red triangles) that enable the Acc to reach its
maximum value of 0.9397; interestingly, the corresponding optimal learning_rate is at a very
small level, i.e., 0.005∼0.01, indicating that the trained model is relatively complex. By
contrast, the optimal n_estimators lacks an obvious pattern (the ﬁve optimal selections are
70, 265, 720,785, and 1110), suggesting that the contribution of n_estimators to the model is
not as signiﬁcant as that of learning_rate
On the other hand, to investigate the performance of the ﬁve network attributes, a sen-
sitive analysis is conducted for them. We employ the concept of information gain [61] to
measure the importance of features. In practice, for every feature, calculate the information
gain (denoted by Gain), deﬁned by
Gain = H(D) −
V
∑
v=1
NDv
ND
H(Dv),
(15)
where Gain is the information gain of each feature, referring to the feature importance, ND
and NDV denote the number of samples in the dataset and feature subset, and H(D) is the
Shannon entropy, deﬁned as
H(D) = −
c
∑
i=1
pilogpi,
where pi is the ratio of the class i in the dataset D produced by dividing the dataset
D into different subsets, and then we summarize these information gains. In general,
the greater the Gain, the greater the contribution of the studied feature to classiﬁcation,
221


---

Agronomy 2024, 14, 941
and the higher the importance of the feature. We use this notion to calculate the importance
of the ﬁve network attributes, which are illustrated in Figure 11a according to the model
performance based on the fusion feature of the full-band reﬂectance and the network
features. It illustrates that the most important network attribute is the graph density ρ,
whose importance is higher than other attributes signiﬁcantly. In addition, we calculate the
Acc of the model under the fusion feature of full-band reﬂectance and the different number
of the optimal network attributes (according to the importance sort shown in Figure 11a),
as shown in Figure 11b. The result is obtained under a ﬁve-fold cross-validation. It shows
that there are no signiﬁcant differences between the ﬁve Acc, say, when we use only one
network attribute (i.e., the graph density ρ), the Acc reaches 0.9325, which is slightly lower
than 0.9397 in the case that we use all the ﬁve network attributes. The result is calculated
under the optimal parameter combination discussed above. In this regard, the graph
density is the only key feature, which can be suggested to execute the rapeseed coat color
classiﬁcation task.
1500
0.9
0.04
0.91
1200
0.035
0.92
Average Accuracy
0.03
0.93
900
n_estimators
learning_rate
0.025
0.94
600
0.020.015
300
0.01
5
0.005
0.9
0.905
0.91
0.915
0.92
0.925
0.93
0.935
0.94
Figure 10. Parameter sensitivity analysis of XGBoost model. The best Acc is 0.9397; there are ﬁve
corresponding optimal parameter combinations of {n_estimators, learning_rate}, as presented by the
red triangle.
 NEnt
  Ef f
 CC 
0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
0.8
0.9
Feature importance
a
1
2
3
4
5
Number of network attribute
0.9
0.91
0.92
0.93
0.94
0.95
0.96
0.97
0.98
Average Accuracy
b
Figure 11. Network feature sensitivity analysis. (a) is the importance rate of the ﬁve network
attributes, which is according to the model performance based on the fusion feature of the full-band
reﬂectance and the network features. (b) is the Acc under the fusion feature of full-band reﬂectance
and the different number of optimal network attributes with ﬁve-fold cross-validation.
Misclassiﬁcation sample analysis is necessary for the classiﬁcation task, especially
when using machine learning models. By carefully analyzing the misclassiﬁcation samples
based on the confusion matrix, we can conclude there are three cases of misclassiﬁcation.
The mainstream cases are that the samples are misclassiﬁed to the class with the center
label and the closest label, both in the sense of minimum Euclidean distance. The other two
samples are exceptions, which are misclassiﬁed to the class with their closest class in the
sense of minimum divergence.
222


---

Agronomy 2024, 14, 941
One limitation of this study is the restricted sample size and color range analyzed.
The experimental data are derived from two Brassica napus varieties grown in a single
ﬁeld trial season (2020–2021) in the Changsha City region. Due to the relatively small
sample size, only 14 main colors representing each color family from the W3C system were
selected as baseline color values. It is important to note that our integration of hyperspectral
technology and machine vision for rapeseed seed coat color identiﬁcation represents an
initial effort in this ﬁeld. This study contributes to a better understanding of the relationship
between hyperspectral signals and image color information of crops, which are two critical
technologies in smart agriculture. Furthermore, this work offers innovative insights into
hyperspectral data mining from the perspective of complex networks, providing a necessary
complement to the original reﬂectance data.
5. Conclusions
Machine vision technology has been widely applied in the growth monitoring and
diagnosis of agricultural informatization, serving as a crucial auxiliary tool in traditional
agriculture. Over the past decade, hyperspectral technology, as a novel information tech-
nology, has found extensive applications in both military and civilian sectors. In this work,
we have proposed a framework that combines machine vision and hyperspectral technol-
ogy with machine learning methods to achieve intelligent seed classiﬁcation tasks. This
approach provides a non-destructive and highly effective alternative to traditional labor-
intensive and laboratory techniques for identifying the color of rapeseed seeds. With the
utilization of inherent rich spectral and image data from rapeseed samples, this technology
holds signiﬁcant potential in the ﬁeld of agriculture.
The proposed framework establishes a bridge between machine vision and hyper-
spectral technology. Speciﬁcally, our focus is on the color classiﬁcation task of rapeseed
seeds. Initially, three color categories are calibrated using visual perception and the vector
angle distance method: 75 samples for coral color, 20 samples for brown, and 187 samples
for dark brown. Subsequently, the weighted VG algorithm is used to map each of the
hyperspectral samples into a network. Five network attributes are extracted and fused
with the full-band spectral reﬂectance, which is input into the XGBoost model to achieve
rapeseed color recognition. The experimental results show that the best Acc of the fused
feature reaches 0.932 (under 8-fold cross-validation), which is higher than the results from
the original full-band reﬂectance (Acc = 0.922) and other combination features signiﬁcantly.
The average classiﬁcation recognition rate can be up to 0.943 through tuning parameters by
the sparrow algorithm.
Theoretically, hyperspectral technology covers a wide range of bands, including visible
light and near-infrared, with the advantages of high resolution and spectral integration,
offering the potential for higher accuracy. However, due to the high time and cost associ-
ated with acquiring various sample data, the experimental sample data in this study are
relatively limited. When the sample size is sufﬁcient and relatively balanced, theoretically,
a more accurate identiﬁcation of a greater range of colors can be achieved by selecting more
calibrated colors. Hyperspectral analysis is a key technology and method for achieving
high-throughput analysis of crops [1,58,62–65].
This study proposes a novel framework that employs hyperspectral reﬂectance data
and computer vision techniques to classify the color of rapeseed coats. By establishing a
correlation between spectral characteristics and visual color perception, we introduce an
intelligent model that offers a remarkably efﬁcient alternative to conventional empirical
and laboratory-based methods for determining the color of rapeseed seeds. Leveraging
the inherent spectral and image information contained within rapeseed samples, this
technology holds promising applications across various domains within the agricultural
sector. The use of hyperspectral technology for identifying rapeseed seed coat colors
has become part of research efforts, including identifying rapeseed varieties and quality,
predicting rapeseed yield, and analyzing oil content. We aim to extend this research to
address other agricultural challenges. One key objective is to establish a connection between
223


---

Agronomy 2024, 14, 941
rapeseed of different colors and their genetic information, enabling the classiﬁcation of
rapeseed quality based on color. This approach would provide support for traditional
laboratories in identifying rapeseed quality through biological and chemical methods,
complementing their existing techniques. Ultimately, the researchers plan to leverage the
established connection between rapeseed color and genetic information to grade rapeseed
quality. This grading system would assist breeding scientists in cultivating high-quality
rapeseed varieties, contributing to the development of superior rapeseed cultivars.
Supplementary Materials: The following supporting information can be downloaded at https:
//www.mdpi.com/article/10.3390/agronomy14050941/s1, Table S1: The hyperspectral reﬂectance
and the corresponding RGB data.
Author Contributions: C.Z.:
data curation,
formal analysis,
investigation,
validation,
writing—original draft, and writing—review and editing; X.Z.: conceptualization, project administra-
tion; F.W.: conceptualization, funding acquisition, methodology, and writing—review and editing;
J.W.: software, validation, and writing—review and editing; Y.-G.W.: software, funding acquisition,
and writing—review and editing. All authors have read and agreed to the published version of
the manuscript.
Funding: This research was supported partially by the Key Research Project of the Department of
Education of Hunan Province (CN) (Grant No. 22A0135), the “Chunhui” Program Collaborative
Scientiﬁc Research Project (202202004), the Research Project of the Department of Education of Hunan
Province (CN) (Grant No. KN2022026), the Research Project of Educational Science Planning in Hunan
Province (CN) (Grant No. 19JYKX007), and the Australian Research Council project (DP160104292).
Data Availability Statement:
The data used in this work are openly available in the
Supplementary Material.
Acknowledgments: The authors wish to thank the anonymous reviewers and the handling editor for
their constructive comments and suggestions, which led to a great improvement in the presentation
of this work.
Conﬂicts of Interest: The authors declare that they have no competing interests.
References
1.
Łopaty´nska, A.; Wolko, J.; Bocianowski, J.; Cyplik, A.; Gacek, K. Statistical Multivariate Methods for the Selection of High-Yielding
Rapeseed Lines with Varied Seed Coat Color. Agriculture 2023, 13, 992. [CrossRef]
2.
Rahman, M.; McVetty, P. A review of Brassica seed color. Can. J. Plant Sci. 2011, 91, 437–446. [CrossRef]
3.
Chen, B.; Heneen, W. Inheritance of seed colour in Brassica campestris L. and breeding for yellow-seeded B. napus L. Euphytica
1992, 59, 157–163. [CrossRef]
4.
Rahman, M. Production of yellow-seeded Brassica napus through interspeciﬁc crosses. Plant Breed. 2001, 120, 463–472. [CrossRef]
5.
Michalski, K. Seed color assessment in rapeseed seeds using Color and Near Infrared Reﬂectance Spectrometers. Ro´sl. Oleist
2009, 30, 119–132.
6.
Van Deynze, A.; Pauls, K. Seed colour assessment in Brassica napus using a Near Infrared Reﬂectance spectrometer adapted for
visible light measurements. Euphytica 1994, 76, 45–51. [CrossRef]
7.
Velasco, L.; Fernández-Martínez, J.M.; De Haro, A. An efﬁcient method for screening seed colour in Ethiopian mustard using
visible reﬂectance spectroscopy and multivariate analysis. Euphytica 1996, 90, 359–363. [CrossRef]
8.
Ta´nska, M.; Ambrosewicz-Walacik, M.; Jankowski, K.; Rotkiewicz, D. Possibility use of digital image analysis for the estimation
of the rapeseed maturity stage. Int. J. Food Prop. 2017, 20, S2379–S2394. [CrossRef]
9.
Ta´nska, M.; Rotkiewicz, D.; Kozirok, W.; Konopka, I. Measurement of the geometrical features and surface color of rapeseeds
using digital image analysis. Food Res. Int. 2005, 38, 741–750. [CrossRef]
10.
Lu, Y.; Liu, X.; Liu, S.; Yue, Y.; Guan, C.; Liu, Z. A simple and rapid procedure for identiﬁcation of seed coat colour at the early
developmental stage of Brassica juncea and Brassica napus seeds. Plant Breed. 2012, 131, 176–179. [CrossRef]
11.
Pande, C.B.; Moharir, K.N. Application of hyperspectral remote sensing role in precision farming and sustainable agriculture
under climate change: A review. In Climate Change Impacts on Natural Resources, Ecosystems and Agricultural Systems; Springer:
Berlin/Heidelberg, Germany, 2023; pp. 503–520.
12.
Moharram, M.A.; Sundaram, D.M. Land Use and Land Cover Classiﬁcation with Hyperspectral Data: A comprehensive review
of methods, challenges and future directions. Neurocomputing 2023, 536, 90–113. [CrossRef]
13.
Liu, F.; Wang, F.; Wang, X.; Liao, G.; Zhang, Z.; Yang, Y.; Jiao, Y. Rapeseed variety recognition based on hyperspectral feature
fusion. Agronomy 2022, 12, 2350. [CrossRef]
224


---

Agronomy 2024, 14, 941
14.
Rybacki, P.; Niemann, J.; Bahcevandziev, K.; Durczak, K. Convolutional neural network model for variety classiﬁcation and seed
quality assessment of winter rapeseed. Sensors 2023, 23, 2486. [CrossRef] [PubMed]
15.
Field, C.; Gamon, J.; Peñuelas, J. Remote Sensing of Terrestrial Photosynthesis. In Ecophysiology of Photosynthesis; Springer:
Berlin/Heidelberg, Germany, 1995; pp. 511–527.
16.
Gitelson, A.A.; Merzlyak, M.N.; Chivkunova, O.B. Optical properties and nondestructive estimation of anthocyanin content in
plant leaves. Photochem. Photobiol. 2001, 74, 38–45. [CrossRef]
17.
Gitelson, A.A.; Zur, Y.; Chivkunova, O.B.; Merzlyak, M.N. Assessing carotenoid content in plant leaves with reﬂectance
spectroscopy. Photochem. Photobiol. 2002, 75, 272–281. [CrossRef] [PubMed]
18.
Wang, J.; Xian, X.; Xu, X.; Qu, C.; Lu, K.; Li, J.; Liu, L. Genome-wide association mapping of seed coat color in Brassica napus. J.
Agric. Food Chem. 2017, 65, 5229–5237. [CrossRef] [PubMed]
19.
Gamon, J.; Surfus, J. Assessing leaf pigment content and activity with a reﬂectometer. New Phytol. 1999, 143, 105–117. [CrossRef]
20.
Kim, M.S.; Daughtry, C.; Chappelle, E.; McMurtrey, J.; Walthall, C. The use of high spectral resolution bands for estimating ab-
sorbed photosynthetically active radiation (A par). In Proceedings of the 6th International Symposium on Physical Measurements
and Signatures in Remote Sensing, CNES, Val d’Isère, France, 17–21 January 1994.
21.
Gamon, J.; Penuelas, J.; Field, C. A narrow-waveband spectral index that tracks diurnal changes in photosynthetic efﬁciency.
Remote Sens. Environ. 1992, 41, 35–44. [CrossRef]
22.
Gamon, J.; Serrano, L.; Surfus, J. The photochemical reﬂectance index: An optical indicator of photosynthetic radiation use
efﬁciency across species, functional types, and nutrient levels. Oecologia 1997, 112, 492–501. [CrossRef]
23.
Daughtry, C.S.; Walthall, C.; Kim, M.; De Colstoun, E.B.; McMurtrey Iii, J. Estimating corn leaf chlorophyll concentration from
leaf and canopy reﬂectance. Remote Sens. Environ. 2000, 74, 229–239. [CrossRef]
24.
Matoušková, E.; Kováˇrová, K.; Cihla, M.; Hodaˇc, J. Monitoring biological degradation of historical stone using hyperspectral
imaging. Eur. J. Remote Sens. 2023, 2220565. [CrossRef]
25.
Deng, Y.J.; Yang, M.L.; Li, H.C.; Long, C.F.; Fang, K.; Du, Q. Feature Dimensionality Reduction with L 2, p-Norm-Based Robust
Embedding Regression for Classiﬁcation of Hyperspectral Images. IEEE Trans. Geosci. Remote Sens. 2024, 62, 5509314. [CrossRef]
26.
Zhao, Y.; Kwon, K.C.; Piao, Y.l.; Jeon, S.H.; Kim, N. Depth-layer weighted prediction method for a full-color polygon-based
holographic system with real objects. Opt. Lett. 2017, 42, 2599–2602. [CrossRef] [PubMed]
27.
Sa˘glam, A.; Baykan, N.A. A new color distance measure formulated from the cooperation of the Euclidean and the vector angular
differences for lidar point cloud segmentation. Int. J. Eng. Geosci. 2021, 6, 117–124. [CrossRef]
28.
Long, X.; Sun, J. Image segmentation based on the minimum spanning tree with a novel weight.
Optik 2020, 221, 165308.
[CrossRef]
29.
Yang, Z.; Wang, Y.; Yang, Z. Vector-angular distance color difference formula in RGB color space. Comput. Eng. Appl. 2010,
46, 154–156.
30.
Liu, F. Identiﬁcation of Rapeseed Variety and Modeling of Fatty Acid Content Using Hyperspectral Features Fusion. Ph.D. Thesis,
Hunan Agricultural University, Changsha, China, 2021.
31.
Lacasa, L.; Luque, B.; Ballesteros, F.; Luque, J.; Nuno, J.C. From time series to complex networks: The visibility graph. Proc. Natl.
Acad. Sci. USA 2008, 105, 4972–4975. [CrossRef]
32.
Ahmadlou, M.; Adeli, H. Visibility graph similarity: A new measure of generalized synchronization in coupled dynamic systems.
Phys. D Nonlinear Phenom. 2012, 241, 326–332. [CrossRef]
33.
Lacasa, L.; Luque, B.; Luque, J.; Nuno, J.C. The visibility graph: A new method for estimating the Hurst exponent of fractional
Brownian motion. Europhys. Lett. 2009, 86, 30001. [CrossRef]
34.
Zhang, R.; Ashuri, B.; Shyr, Y.; Deng, Y. Forecasting construction cost index based on visibility graph: A network approach. Phys.
A Stat. Mech. Appl. 2018, 493, 239–252. [CrossRef]
35.
Silva, V.F.; Silva, M.E.; Ribeiro, P.; Silva, F. Time series analysis via network science: Concepts and algorithms. Wiley Interdiscip.
Rev. Data Min. Knowl. Discov. 2021, 11, e1404. [CrossRef]
36.
Wen, T.; Chen, H.; Cheong, K.H. Visibility graph for time series prediction and image classiﬁcation: A review. Nonlinear Dyn.
2022, 110, 2979–2999. [CrossRef] [PubMed]
37.
Lan, X.; Mo, H.; Chen, S.; Liu, Q.; Deng, Y. Fast transformation from time series to visibility graphs. Chaos Interdiscip. J. Nonlinear
Sci. 2015, 25, 083105. [CrossRef] [PubMed]
38.
Silva, T.C.; Zhao, L. Machine Learning in Complex Networks; Springer: Berlin/Heidelberg, Germany, 2016.
39.
Tian, M.; Feng, J.; Rivard, B.; Zhao, C. A method to compute the n-dimensional solid spectral angle between vectors and its use
for band selection in hyperspectral data. Int. J. Appl. Earth Obs. Geoinf. 2016, 50, 141–149. [CrossRef]
40.
Leung, C.; Chau, H. Weighted assortative and disassortative networks model. Phys. A Stat. Mech. Appl. 2007, 378, 591–602.
[CrossRef]
41.
Almog, A.; Shmueli, E. Structural entropy: Monitoring correlation-based networks over time with application to ﬁnancial
markets. Sci. Rep. 2019, 9, 10832. [CrossRef]
42.
Girvan, M.; Newman, M.E. Community structure in social and biological networks. Proc. Natl. Acad. Sci. USA 2002, 99, 7821–7826.
[CrossRef]
43.
Zhang, Z.; Wang, F.; Shen, L.; Xie, Q. Multiscale time-lagged correlation networks for detecting air pollution interaction. Phys. A
Stat. Mech. Appl. 2022, 602, 127627. [CrossRef]
225


---

Agronomy 2024, 14, 941
44.
Cai, M.; Du, H.; Feldman, M.W. A new network structure entropy based on maximum ﬂow. Acta Phys. Sin. 2014, 63, 102–112.
45.
Kok, Z.H.; Shariff, A.R.M.; Alfatni, M.S.M.; Khairunniza-Bejo, S. Support vector machine in precision agriculture: A review.
Comput. Electron. Agric. 2021, 191, 106546. [CrossRef]
46.
Vapnik, V. The Nature of Statistical Learning Theory; Springer Science & Business Media: Berlin/Heidelberg, Germany, 1999.
47.
Nasien, D.; Yuhaniz, S.S.; Haron, H. Statistical learning theory and support vector machines. In Proceedings of the 2010 Second
International Conference on Computer Research and Development, Kuala Lumpur, Malaysia, 7–10 May 2010; pp. 760–764.
48.
Chen, T.; Guestrin, C. Xgboost: A scalable tree boosting system.
In Proceedings of the 22nd ACM SIGKDD International
Conference on Knowledge Discovery and Data Mining, San Francisco, CA, USA, 13–17 August 2016; pp. 785–794.
49.
Chung, C.C.; Su, E.C.Y.; Chen, J.H.; Chen, Y.T.; Kuo, C.Y. XGBoost-based simple three-item model accurately predicts outcomes
of acute ischemic stroke. Diagnostics 2023, 13, 842. [CrossRef] [PubMed]
50.
Gertz, M.; Große-Butenuth, K.; Junge, W.; Maassen-Francke, B.; Renner, C.; Sparenberg, H.; Krieter, J. Using the XGBoost
algorithm to classify neck and leg activity sensor data using on-farm health recordings for locomotor-associated diseases. Comput.
Electron. Agric. 2020, 173, 105404. [CrossRef]
51.
Lundberg, S.M.; Erion, G.; Chen, H.; De Grave, A.; Prutkin, J.M.; Nair, B.; Katz, R.; Himmelfarb, J.; Bansal, N.; Lee, S.I. From local
explanations to global understanding with explainable AI for trees. Nat. Mach. Intell. 2020, 2, 56–67. [CrossRef]
52.
Obsie, E.Y.; Qu, H.C.; Drummond, F. Wild blueberry yield prediction using a combination of computer simulation and machine
learning algorithms. Comput. Electron. Agric. 2020, 178, 105778. [CrossRef]
53.
Gomes, W.P.C.; Gonçalves, L.; da Silva, C.B.; Melchert, W.R. Application of multispectral imaging combined with machine
learning models to discriminate special and traditional green coffee. Comput. Electron. Agric. 2022, 198, 107097. [CrossRef]
54.
Babajide Mustapha, I.; Saeed, F. Bioactive molecule prediction using extreme gradient boosting. Molecules 2016, 21, 983. [CrossRef]
[PubMed]
55.
Xue, J.; Shen, B. A novel swarm intelligence optimization approach: Sparrow search algorithm. Syst. Sci. Control. Eng. 2020,
8, 22–34. [CrossRef]
56.
Jiang, S.; Wang, F.; Shen, L.; Liao, G. Local detrended ﬂuctuation analysis for spectral red-edge parameters extraction. Nonlinear
Dyn. 2018, 93, 995–1008. [CrossRef]
57.
Jiang, S.; Wang, F.; Shen, L.; Liao, G.; Wang, L. Extracting sensitive spectrum bands of rapeseed using multiscale multifractal
detrended ﬂuctuation analysis. J. Appl. Phys. 2017, 121, 104702. [CrossRef]
58.
Liu, F.; Wang, F.; Liao, G.; Lu, X.; Yang, J. Prediction of oleic acid content of rapeseed using hyperspectral technique. Appl. Sci.
2021, 11, 5726. [CrossRef]
59.
Holme, P.; Park, S.M.; Kim, B.J.; Edling, C.R. Korean university life in a network perspective: Dynamics of a large afﬁliation
network. Phys. A Stat. Mech. Appl. 2007, 373, 821–830. [CrossRef]
60.
Saire, J.C.; Zhao, L. Complex Network-Based Data Classiﬁcation Using Minimum Spanning Tree Metric and Optimization. In
Proceedings of the 2023 International Joint Conference on Neural Networks (IJCNN), Gold Coast, Australia, 18–23 June 2023;
pp. 1–7.
61.
Chen, J.; Luo, D.L.; Mu, F.X. An improved ID3 decision tree algorithm. In Proceedings of the 2009 4th International Conference
on Computer Science & Education, Nanning, China, 25–28 July 2009; pp. 127–130.
62.
Kumari, P.; Gangwar, H.; Kumar, V.; Jaiswal, V.; Gahlaut, V. Crop Phenomics and High-Throughput Phenotyping. In Digital
Agriculture: A Solution for Sustainable Food and Nutritional Security; Springer: Berlin/Heidelberg, Germany, 2024; pp. 391–423.
63.
Rehman, T.U.; Ma, D.; Wang, L.; Zhang, L.; Jin, J. Predictive spectral analysis using an end-to-end deep model from hyperspectral
images for high-throughput plant phenotyping. Comput. Electron. Agric. 2020, 177, 105713. [CrossRef]
64.
Bohorquez, J.C.S.; Reyes, J.M.R.; Alama, W.I.; Alama, C.C. New Hyperspectral Index for Determining the State of Fermentation
in the Non-Destructive Analysis for Organic Cocoa Violet. IEEE Lat. Am. Trans. 2018, 16, 2435–2440. [CrossRef]
65.
Dutta, A.; Tyagi, R.; Chattopadhyay, A.; Chatterjee, D.; Sarkar, A.; Lall, B.; Sharma, S. Early detection of wilt in Cajanus cajan
using satellite hyperspectral images: Development and validation of disease-speciﬁc spectral index with integrated methodology.
Comput. Electron. Agric. 2024, 219, 108784. [CrossRef]
Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
226


---

Citation: Su, X.; Nian, Y.; Yue, H.;
Zhu, Y.; Li, J.; Wang, W.; Sheng, Y.;
Ma, Q.; Liu, J.; Wang, W.; et al.
Improving Wheat Leaf Nitrogen
Concentration (LNC) Estimation
across Multiple Growth Stages Using
Feature Combination Indices (FCIs)
from UAV Multispectral Imagery.
Agronomy 2024, 14, 1052. https://
doi.org/10.3390/agronomy14051052
Academic Editor: Alberto
San Bautista
Received: 28 March 2024
Revised: 2 May 2024
Accepted: 13 May 2024
Published: 15 May 2024
Copyright:
© 2024 by the authors.
Licensee MDPI, Basel, Switzerland.
This article is an open access article
distributed
under
the
terms
and
conditions of the Creative Commons
Attribution (CC BY) license (https://
creativecommons.org/licenses/by/
4.0/).
agronomy
Article
Improving Wheat Leaf Nitrogen Concentration (LNC)
Estimation across Multiple Growth Stages Using Feature
Combination Indices (FCIs) from UAV Multispectral Imagery
Xiangxiang Su 1, Ying Nian 1, Hu Yue 1, Yongji Zhu 1, Jun Li 1, Weiqiang Wang 1, Yali Sheng 1, Qiang Ma 1,
Jikai Liu 1,2, Wenhui Wang 3 and Xinwei Li 1,2,4,*
1
College of Resource and Environment, Anhui Science and Technology University, Fengyang 233100, China;
suxxahstu@163.com (X.S.); nianying1010@163.com (Y.N.); yuehahstu@163.com (H.Y.);
yongjizhu_21@163.com (Y.Z.); lijahstu@163.com (J.L.); w000910@163.com (W.W.);
shengyali333@163.com (Y.S.); maq@ahstu.edu.cn (Q.M.); liujk@ahstu.edu.cn (J.L.)
2
Anhui Engineering Research Center of Smart Crop Planting and Processing Technology,
Fengyang 233100, China
3
College of Life Sciences, Langfang Normal University, Langfang 065000, China; 1172139@lfnu.edu.cn
4
Anhui Province Agricultural Waste Fertilizer Utilization and Cultivated Land Quality Improvement
Engineering Research Center, Anhui Science and Technology University, Fengyang 233100, China
*
Correspondence: lixw@ahstu.edu.cn
Abstract: Leaf nitrogen concentration (LNC) is a primary indicator of crop nitrogen status, closely
related to the growth and development dynamics of crops. Accurate and efﬁcient monitoring of
LNC is signiﬁcant for precision ﬁeld crop management and enhancing crop productivity. However,
the biochemical properties and canopy structure of wheat change across different growth stages,
leading to variations in spectral responses that signiﬁcantly impact the estimation of wheat LNC.
This study aims to investigate the construction of feature combination indices (FCIs) sensitive to LNC
across multiple wheat growth stages, using remote sensing data to develop an LNC estimation model
that is suitable for multiple growth stages. The research employs UAV multispectral remote sensing
technology to acquire canopy imagery of wheat during the early (Jointing stage and Booting stage)
and late (Early ﬁlling and Late ﬁlling stages) in 2021 and 2022, extracting spectral band reﬂectance
and texture metrics. Initially, twelve sensitive spectral feature combination indices (SFCIs) were
constructed using spectral band information. Subsequently, sensitive texture feature combination
indices (TFCIs) were created using texture metrics as an alternative to spectral bands. Machine
learning algorithms, including partial least squares regression (PLSR), random forest regression (RFR),
support vector regression (SVR), and Gaussian process regression (GPR), were used to integrate
spectral and texture information, enhancing the estimation performance of wheat LNC across growth
stages. Results show that the combination of Red, Red edge, and Near-infrared bands, along with
texture metrics such as Mean, Correlation, Contrast, and Dissimilarity, has signiﬁcant potential
for LNC estimation. The constructed SFCIs and TFCIs both enhanced the responsiveness to LNC
across multiple growth stages. Additionally, a sensitive index, the Modiﬁed Vegetation Index (MVI),
demonstrated signiﬁcant improvement over NDVI, correcting the over-saturation concerns of NDVI
in time-series analysis and displaying outstanding potential for LNC estimation. Spectral information
outperforms texture information in estimation capability, and their integration, particularly with
SVR, achieves the highest precision (coefﬁcient of determination (R2) = 0.786, root mean square
error (RMSE) = 0.589%, and relative prediction deviation (RPD) = 2.162). In conclusion, the sensitive
FCIs developed in this study improve LNC estimation performance across multiple growth stages,
enabling precise monitoring of wheat LNC. This research provides insights and technical support for the
construction of sensitive indices and the precise management of nitrogen nutrition status in field crops.
Keywords: leaf nitrogen concentration (LNC); wheat; UAV; multiple growth stages; feature combination
indices (FCIs)
Agronomy 2024, 14, 1052. https://doi.org/10.3390/agronomy14051052
https://www.mdpi.com/journal/agronomy
227


---

Agronomy 2024, 14, 1052
1. Introduction
Wheat, one of the world’s most important cereal crops, signiﬁcantly impacts global
grain markets. Its production levels directly affect the dynamics of food security, which are
crucial for human populations to survive and grow [1,2]. Leaf nitrogen concentration (LNC)
is a vital parameter for assessing the nitrogen nutritional status of crops, serving as a critical
indicator for nitrogen fertilization management in wheat during the early growth stages [3].
LNC directly affects grain quality development and yield in later growth stages [4,5].
Consequently, the rapid, precise, and dynamic acquisition of LNC information is essential
to making informed nitrogen fertilization decisions and enhancing crop production.
Traditional methods for measuring LNC in crops often rely on destructive ﬁeld
sampling and chemical analysis in the laboratory. These procedures are not only time-
consuming and labor-intensive but also expensive [6], and they present certain safety
risks, making them unsuitable for general use. Remote sensing technology has emerged
as an effective tool for monitoring crop growth conditions in precision agriculture due
to its accuracy and speed [7], providing critical technical support for the efﬁcient and
non-destructive acquisition of LNC information [8]. Nowadays, crop development is moni-
tored using a variety of remote sensing platforms, such as satellites [9], unmanned aerial
vehicles (UAVs) [8], and ground-based hyperspectral sensors [10]. Satellite platforms can
undertake large-scale LNC monitoring [11,12], but their low revisit frequency and spatial–
temporal resolution restrict real-time high-precision monitoring. Although ground-based
hyperspectral platforms may collect high-precision remote sensing data [13], their limited
sampling points and high costs make them unsuitable for large area applications. UAVs
are commonly used for crop LNC monitoring due to their ﬂexibility, convenience, and low
cost compared to satellite or ground-based hyperspectral systems [6,14].
A range of sensors, including RGB [15], multispectral [16], hyperspectral [17], and
LiDAR [18], can be mounted on UAV platforms to collect data from ﬁeld remote sensing.
While hyperspectral sensors and LiDAR are expensive and unsuitable for practical ﬁeld-
scale applications, RGB sensors cannot capture the Red edge and Near-infrared bands,
which are sensitive to vegetation features [19]. With their superior performance and low
cost, multispectral sensors may acquire high-spatial–temporal-resolution images across
multiple crop growth stages, which makes them more suitable for rapid, non-destructive
crop growth monitoring [7].
Vegetation indices (VIs) derived from UAV remote sensing spectral band data are
closely related to agronomic parameters and are commonly used for crop growth moni-
toring [20] and yield estimation [16]. Crop canopy structure and biochemical properties
change according to growth stage [13], with particularly signiﬁcant variations between
vegetative and reproductive development stages [21]. The heterogeneity of canopies across
growth stages can lead to variations in spectral responses, affecting the accuracy of LNC
estimates using VIs. Compared to the early growth stage, increased canopy cover in the
later stage might cause spectral saturation effects [22], reducing the sensitivity of VIs to
crop biochemical properties. These factors indicate that there are still limitations in using
existing VIs for precise monitoring of LNC across multiple growth stages of crops.
High-resolution images acquired by UAV multispectral sensors capture the spectral
characteristics of wheat canopies and the texture features that reﬂect crop structure changes.
These texture features can reﬂect variations in wheat leaf color across various varieties and
fertilizer treatments and respond to changes in canopy structure during different growth
stages [23]. Texture metrics and crop biochemistry are closely related, but developing trust-
worthy crop information prediction models based only on texture metrics is difﬁcult due to
the absence of a formulaic method to enhance their response to vegetation physiology [24].
Prior studies often used texture metrics in models to complement VIs and improve model
performance [25].
Although combining texture metrics with VIs improved the estimation accuracy of
crop LNC [14], most studies have relied on pre-existing texture metrics and VIs constructed
from speciﬁc spectral bands and combination formulas [26], ignoring the potential of fea-
228


---

Agronomy 2024, 14, 1052
ture combination applications. VIs such as Normalized Difference Vegetation Index (NDVI)
and Ratio Vegetation Index (RVI), which are constructed using simple formulas, offer
advantages like reducing the impact of background noise and effectively mitigating the
interference from solar zenith angle, thereby enhancing their responsiveness to vegetation
features [27,28]. However, the current ﬁxed pairing of bands and formulas in the VI design
limits the application potential of feature combinations in crop growth monitoring [19,29].
This study aims to improve the estimation capability of LNC across growth stages and meet
the demands of modern agricultural production by further investigating the feasibility of
constructing feature combination indices (FCIs) sensitive to LNC across multiple growth
stages using remote sensing data. It will allow for the full exploration of feature combi-
nations and their respective beneﬁts. By leveraging spectral band information, the study
developed spectral feature combination indices (SFCIs) sensitive to LNC across various
growth stages. In addition, using the same methodology, the study has created texture
feature combination indices (TFCIs).
The potential of SFCIs in the ﬁeld of precision agriculture is gradually being revealed
by scholars. Inoue et al. [29] constructed a series of spectral indices based on simple for-
mulas of NDVI and RVI, and found that the spectral index composed of the ﬁrst-order
derivatives at 740 nm and 522 nm (RSI: D740, D522) is the most accurate and stable indi-
cator for monitoring canopy nitrogen content. Yao et al. [19] utilized spectral information
combined with simple formulas of NDVI and RVI to create a series of novel spectral indices
that achieves precise monitoring of leaf nitrogen accumulation in winter wheat. TFCIs are
also being progressively developed for crop growth monitoring. Fan et al. [21] demon-
strated that the use of feature combination formulas integrated with texture information
can signiﬁcantly enhance the estimation accuracy of plant nitrogen content in potatoes.
Yuan et al. [19,30] constructed four texture indices based on hyperspectral texture infor-
mation to accurately estimate the leaf area index of rice. However, previous studies have
rarely constructed both SFCIs and TFCIs or systematically compared them with traditional
variables (VIs and texture metrics) in terms of estimation potential.
Based on the previously mentioned data, this study constructed 12 FCIs to reduce the
impact of canopy heterogeneity caused by variations in growth stages. It used spectral
bands and texture metrics from high-resolution UAV multispectral imagery at the Jointing,
Booting, Early ﬁlling, and Late ﬁlling stages. The objectives of this study are as follows:
(1) to thoroughly consider all possible combinations of the 12 developed FCIs (SFCIs, TFCIs)
based on UAV multispectral data (ﬁve spectral bands, 40 texture metrics) and to assess the
feasibility; (2) to compare the capabilities of the newly developed FCIs with traditional
variables (VIs, Tm) in estimating wheat LNC across multiple growth stages; and (3) to
evaluate the potential of using FCIs to enhance the accuracy of LNC estimation across
multiple growth stages and to investigate the feasibility of integrating multi-characteristic
features for wheat LNC estimation.
2. Materials and Methods
2.1. Experimental Area and Experimental Design
A two-year ﬁeld trial of winter wheat was conducted in Chuzhou City, Anhui Province
(32◦48′52′′ N, 117◦46′7′′ E). The experimental site is located in the middle and lower reaches
of the Yangtze River, characterized by a humid climate with distinct seasons, typical of
a subtropical monsoon climate. The average elevation is 31 m, with an annual average
temperature of 15.4 ◦C, an annual average precipitation of 1000–1100 mm, approximately
144 days of rainfall per year, and a frost-free period of about 240 days throughout the year.
The winter wheat ﬁeld trial primarily considered two variables: different nitrogen
application rates and different varieties, with three replicates for each, as detailed in Table 1.
In Exp. 1, there were a total of 36 sampling plots, each with an area of 16 m2 (2 m × 8 m),
and the wheat was planted with a row spacing of 0.3 m. Exp. 2 consisted of 36 sampling
plots, each with an area of 10 m2 (2 m × 5 m), and the wheat was planted using manual strip
sowing with the same row spacing of 0.3 m (Figure 1). Both Exp. 1 and Exp. 2 employed the
229


---

Agronomy 2024, 14, 1052
same sowing techniques and fertilization levels, with phosphorus and potassium fertilizers
applied as basal fertilizers before sowing (P = 90 kg/ha, K = 135 kg/ha), followed by
topdressing at the jointing stage with a 6:4 ratio of basal to topdressing nitrogen fertilizers,
in accordance with local agricultural practices. The ﬁeld trial was conducted following
the local farmers’ ﬁeld management practices, and no pest or weed infestations occurred
during the trial period.
Table 1. Detailed information regarding the winter wheat ﬁeld trial and sampling times.
Growing Season
Variety
N Treatments (kg/ha)
Sampling Stage
Exp. 1
2021
V1: Huaimai 44
V2: Yannong 999
V3: Ningmai 13
N0 (0)
N1 (100)
N2 (200)
N3 (300)
Jointing (J, 14 March)
Booting (B, 8 April)
Early ﬁlling (EF, 9 May)
Late ﬁlling (LF, 24 May)
Exp. 1
2022
V1: Huaimai 44
V2: Yannong 999
V3: Ningmai 13
N0 (0)
N1 (100)
N2 (200)
N3 (300)
Jointing (J, 16 March)
Booting (B, 10 April)
Early ﬁlling (EF, 5 May)
Late ﬁlling (LF, 21 May)
Figure 1. Study location and ﬁeld experimental layout.
2.2. LNC Measurements
In the ﬁeld, destructive sampling was conducted on each plot, with random samples of
winter wheat representing the average growth within the area taken and placed into sealed
bags for immediate transport to the laboratory. The wheat plants were then subjected to
stem and leaf separation, and the leaves were dried in an oven at 105 ◦C for 0.5 h, followed
by constant temperature drying at 75 ◦C for over 48 h until a stable weight was achieved.
The dried leaves were ground into a powder form. Then, 2 to 4 mg of the sample was
weighed and analyzed using the Euro Vector EA3000 automatic elemental analyzer to
determine the nitrogen concentration (%) of the wheat leaf tissue.
2.3. UAV Image Collection and Preprocessing
During the Jointing (J), Booting (B), Early ﬁlling (EF), and Late ﬁlling (LF) stages of
winter wheat, multispectral canopy imagery data were acquired using a Phantom 4 Mul-
tispectral RTK (DJI Technology Co., Shenzhen, China) unmanned aerial vehicle (UAV)
(Figure 2a). The UAV is equipped with ﬁve monochrome high-resolution sensors for mul-
230


---

Agronomy 2024, 14, 1052
tispectral imaging, each with a resolution of 2.08 million effective pixels. It also features
individual ﬁlters for Blue (450 ± 16 nm), Green (560 ± 16 nm), Red (650 ± 16 nm), Red
edge (730 ± 16 nm), and Near-infrared (840 ± 26 nm) bands, with spectral bandwidths of
20 nm, 20 nm, 10 nm, 10 nm, and 40 nm, respectively. The UAV is equipped with an RTK
positioning system that offers a vertical accuracy of ±1.5 cm and a horizontal accuracy of
±1 cm, enabling the acquisition of high-precision spectral and texture information from
the wheat canopy. Data collection was conducted between 11:00 and 13:00 on clear days
with stable solar radiation intensity and no wind or clouds. The UAV ﬂight routes for the
two-year winter wheat ﬁeld trial were autonomously deﬁned using DJI GS PRO software
(https://www.dji.com/cn/ground-station-pro/), with the UAV’s autopilot system exe-
cuting the predeﬁned ﬂight plans. The ﬂight had a forward and side overlap of 90% and
85%, respectively, with a ﬂight speed of 2 m/s and an altitude of 30 m. The images were
captured in TIFF format and stored on an SD card.
Figure 2. UAV (a), plates that correct 5%, 10%, 20%, and 40% reﬂectivity of calibrate differences (b).
The multispectral (MS) data were preprocessed using PIX4Dmapper software
(version 4.4.12, Pix4D SA, Prilly, Switzerland) to obtain high-resolution wheat MS im-
agery. This process included image calibration, generation of high-density point clouds,
mesh creation, and texture generation. Four radiance calibration panels with reﬂectance
values of 5%, 10%, 20%, and 40% (each 0.5 m × 0.5 m in size) were placed within the
UAV data collection area (Figure 2b). The empirical line method (ELM) was employed to
radiometrically calibrate the ﬁve bands of the MS imagery [31], converting digital numbers
into reﬂectance values.
2.4. Vegetation Index Calculation
Vegetation indices (VIs) are obtained by calculations or combinations of characteristic
bands, providing robust vegetation information factors and enhancing, to a certain extent,
the expressive ability of remote sensing data [19]. Building upon previous research, this
study initially selected ten commonly used VIs that are associated with estimating chloro-
phyll and nitrogen content to analyze their correlation with wheat LNC across multiple
growth stages and to establish estimation models (Table 2).
231


---

Agronomy 2024, 14, 1052
Table 2. Vegetation indices used in this paper.
Name
Abbreviations
Formulation
References
Normalized Difference Vegetation Index
NDVI
(NIR −R)/(NIR + R)
[27]
Coloration Index
CI
(R −B)/R
[32]
Normalized Pigment Chlorophyll ratio Index
NPCI
(R −B)/(R + B)
[33]
Green Chlorophyll Vegetation Index
GCVI
NIR/G −1
[34]
Greenness Index
GI
G/R
[35]
Triangular Vegetation Index
TVI
0.5 × (120 × (RE −G) −200 × (R −G))
[36]
Plant Senescence Reﬂectance Index
PSRI
(R −G)/RE
[37]
Blue Red pigment Index
BRI
B/R
[38]
MERIS Terrestrial Chlorophyll Index
MTCI
(NIR −RE)/(RE −R)
[39]
Normalized Difference Red-Edge Index
NDREI
(RE −G)/(RE + G)
[40]
2.5. Texture Metrics Extraction
Texture is a visual feature that reﬂects the spatial arrangement of an image indepen-
dent of its brightness, capturing information about changes in crop canopy structure by
calculating the gray-level spatial correlation properties between two pixels [41]. This study
employs the widely used Gray Level Co-occurrence Matrix (GLCM) method to extract
texture information from winter wheat. GLCM requires user-deﬁned parameters such as
window size and orientation. To enhance the generalizability of the subsequent indices
and to facilitate comparative analysis with traditional methods, the study adopts the most
commonly used parameters for extracting texture metrics (Tm), speciﬁcally a window size
of 3 pixels × 3 pixels, an extraction direction of 45◦, and grayscale quantization levels set to
64 as default parameters. Detailed information is provided in Table 3.
Table 3. Texture metrics extracted based on the GLCM method.
Numbering
Abbreviation
Tm
Formulation
Description
1
Mea
Mean
N−1
∑
i=0
N−1
∑
j=0
i × p(i, j)
The mean value in the texture
2
Var
Variance
∑
i ∑
j
(i −u)2p(i, j)
The size of the texture change
3
Hom
Homogeneity
∑
i ∑
j
1
1+(i−j)2 p(i, j)
The homogeneity of grey level
in the texture
4
Con
Contrast
Ng−1
∑
n=0
n2

 Ng
∑
i=1
Ng
∑
j=1
p(i, j)

|i−j|=n
The clarity in the texture
Same as contrast
5
Dis
Dissimilarity
Ng−1
∑
n=1
n
⎧
⎨
⎩
Ng
∑
i=1
Ng
∑
j=1
p(i, j)
⎫
⎬
⎭
|i−j|=n
The similarity of the pixels in
the texture
6
Ent
Entropy
−∑
i ∑
j
p(i, j) log(p(i, j))
The diversity of the pixels in
the texture
7
Sem
Second moment
∑
i ∑
j
{p(i, j)}2
The uniformity of greyscale in
the texture
8
Cor
Correlation
∑i ∑j(i,j)p(i,j)−μiμj
σiσj
The consistency in the texture
Note: The parameters ui, uj, σi, and σj represent the average and standard deviation of the row and column
sums of the GLCM, i and j represent the row and column indices, respectively, while p denotes a matrix. p(i, j)
signiﬁes the ratio of the value at the corresponding row and column in the matrix to the sum of all values within
the matrix.
232


---

Agronomy 2024, 14, 1052
2.6. Feature Combination Index Construction
To fully explore and exploit the potential of feature combination applications, this
study has selected 12 different constructed formulas based on previous research to attempt
the construction of FCIs that remain sensitive to LNC across multiple growth stages. These
include 6 dual-index formulas and 6 triple-index formulas, with the detailed information
of these formulas provided in Table 4.
Table 4. Formulation and basis used for constructing feature combination indices (FCIs) in this study.
Type
Abbreviation
Formulation
References
Spectral feature combination indices (SFCIs)
Texture feature combination indices (TFCIs)
SFCID 1
TFCID 1
(λ1 −λ2)/(λ1 + λ2)
[27]
SFCID 2
TFCID 2
λ1 −λ2
[42]
SFCID 3
TFCID 3
λ1/λ2
[28]
SFCID 4
TFCID 4
(λ1 × λ1 −λ2)/(λ1 × λ1 + λ2)
[43]
SFCID 5
TFCID 5
(λ1 −λ2)/λ1
[32]
SFCID 6
TFCID 6
1.5 × (λ1 −λ2)/(λ1 + λ2 + 0.5)
[44]
SFCIT 1
TFCIT 1
(λ1 −λ2)/(λ2 + λ3)
[45]
SFCIT 2
TFCIT 2
λ1/(λ2 + λ3)
[46]
SFCIT 3
TFCIT 3
λ1/(λ2 × λ3)
[47]
SFCIT 4
TFCIT 4
(λ1 × λ2)/λ3
[45]
SFCIT 5
TFCIT 5
(λ1 + λ2)/λ3
[45]
SFCIT 6
TFCIT 6
(λ1 −λ2)/(λ2 −λ3)
[39]
Note: SFCID is a SFCI composed of two spectral bands, while SFCIT is a SFCI constructed from three spectral
bands. Similarly, TFCID is a TFCI composed of two texture metrics, and TFCIT is a TFCI constructed from three
texture metrics.
In the SFCIs constructed based on spectral band information, λ1, λ2, and λ3 represent
the reﬂectance of the respective spectral bands. In the TFCIs constructed based on texture
information, λ1, λ2, and λ3 represent the texture metrics (Tm) extracted using the GLCM
method. For subsequent comparative analysis, this study categorizes spectral information
into two groups: VIs (Table 2) and SFCIs (Table 4), and texture information into two groups:
Tm (Table 3) and TFCIs (Table 4).
2.7. Model Construction and Accuracy Assessment
To develop a model for estimating LNC across multiple growth stages of wheat, this
study tested four representative machine learning algorithms: partial least squares re-
gression (PLSR), random forest regression (RFR), support vector regression (SVR), and
Gaussian process regression (GPR). PLSR is a linear regression model that combines the
strengths of principal component analysis, canonical correlation analysis, and linear regres-
sion analysis. It projects the predictive variables and observed variables into a new space,
aiming to ﬁnd the multidimensional direction that explains the maximum variance in the
predictive variable space, extracting the maximum information reﬂecting data variability.
PLSR is adept at addressing multicollinearity among independent variables and reducing
233
