# Chapter 11: Machine Learning Applications in Modern Agriculture: Advancing Precision Farming Through Intelligent Systems

*Source: AI & Data Sciences for PA, pages 237-259*

233
© The Author(s), under exclusive license to Springer Nature Switzerland AG 2026
S. Fiaz et al. (eds.), Artificial Intelligence and Data Sciences for Precision 
Agriculture, https://doi.org/10.1007/978-3-032-12770-9_11
Chapter 11
Machine Learning Applications in Modern 
Agriculture: Advancing Precision Farming 
Through Intelligent Systems
Kazi Rifat Ahmed and Suprove Chandra Sarkar
Abstract  Machine learning integrated into agriculture has really changed the con-
ventional mode of farming by promoting enhancement in the fields of productivity, 
accuracy, and sustainability. This chapter explores some of the applications of ML 
in contemporary agriculture, including important techniques such as supervised and 
unsupervised learning, deep learning, and ensemble methods. Specifically, it 
assesses five key areas: crop yield prediction, disease detection, soil analysis, 
weather forecasting, and weed identification. Some of the state-of-the-art ML archi-
tectures, like CNNs, RNNs, LSTM, SVM, and more advanced models such as 
YOLOv7 and SwinRDM, have succeeded in realizing striking improvements in 
automation and decision-making tasks in agriculture. Recent research within 
2020–2025 presents very impressive performance: the ML models’ accuracy in 
crop yield estimation is as high as 97.6% by ACNN-OBDLSTM, while disease 
detection can be done with as high as 99% accuracy using SVM and weed detection 
through YOLOv7. However, there are some crucial challenges that persist related to 
insufficient data, poor infrastructure, and the generalization performance of models, 
especially in small-scale farming. It searches for possible solutions through adap-
tive ML models, integrations of IoT, and scalable methods to make things more 
accessible. Addressing such challenges, ML has the potential to revolutionize agri-
culture across the world toward sustainable food production and judicious use of 
resources. The present study gives an in-depth analysis of the various ML-based 
innovations in agriculture and offers insight into current achievements and possible 
future directions to advance the precision of farming with smart systems.
Keywords  Machine learning · Agriculture · Deep learning · Crop yield prediction 
· Disease detection · Soil analysis · Weather forecasting · Artificial intelligence
K. R. Ahmed (*) · S. C. Sarkar 
Department of Software Engineering, Daffodil International University, Dhaka, Bangladesh
e-mail: rifat.swe@diu.edu.bd


---

234
11.1  Introduction
Agriculture is currently in the process of shifting from the old traditional model to 
one that encompasses an increasing spectrum of next-generation digital technolo-
gies and data-driven services. Explosions of big agricultural data arise through the 
application of remote sensing, IoT devices, and high-performance computing. Yet 
with this comes many opportunities, but large volumes of data bring a lot of chal-
lenges in their wake. The chapter provides an all-inclusive overview of how machine 
learning transforms complex data into actionable information that promotes sus-
tainability and productivity along the value chain of agricultural production.
11.1.1  Current Challenges in Agriculture
Most of the modern challenges of agriculture are seemingly against agriculture and 
make the chances slim to contribute to the future of food security and environmental 
stability. Agricultural productivity due to climate change has already changed 
remarkably: high temperatures, shifted rainfall, and other extreme events directly 
contributed to promoting yield reduction and heightened degradation in the soils 
(Benos et al., 2021). Water scarcity has also emerged as a challenge; unsuitable 
irrigation practices and reduced freshwater availability may lead to the sustainabil-
ity of farming. Additionally, traditional farming methods have resulted in uneven 
productivity with higher consumption of chemical fertilizers, which deteriorates the 
health of the soil and biodiversity (Jagtap et al., 2022). This is exacerbated by a 
shortage of labor since the global agricultural workforce keeps dwindling due to 
urbanization and aging, hence making it difficult to efficiently manage farms. For 
instance, (Pallathadka et al., 2023) note that the volume of agricultural data emanat-
ing from disparate sources such as satellite imaging and IoT-based sensors has 
grown exponentially over time, creating a knowledge gap in how useful insights for 
decision-making can be extracted. These are some of the challenges that are in dire 
need of innovative solutions that can help raise output, improve the viability of 
farming, and efficient resource use.
11.1.2  Role of Machine Learning in Addressing 
these Challenges
ML can be a very powerful technology for solving many of the problems facing 
contemporary agriculture. Analyzing large datasets of agriculture, ML models make 
predictions that improve crop management, soil health monitoring, and precision 
irrigation (Araújo et al., 2023). For instance, ML-based predictive analytics have 
K. R. Ahmed and S. C. Sarkar


---

235
contributed significantly to the detection of diseases at an early stage, hence allow-
ing farmers to take instant remedial measures that reduce crop loss (Attri et al., 
2024). ML algorithms have also enhanced irrigation planning using soil moisture 
content and weather forecasts, hence reducing water wastage to a great extent and 
thus managing water efficiently (Jhajharia & Mathur, 2022). The use of machine 
learning (ML) and advanced imaging methods, including hyperspectral and multi-
spectral imaging, has transformed remote sensing applications. It now allows for 
real-time confirmation of crop health and nutrient issues (Ang & Seng, 2021). Also, 
precision agriculture using ML automation has increased efficiency in the use of 
labor. This is through machines conducting weed control, pest detection, and har-
vesting of crops, therefore decreasing the need for human labor (Sharma et al., 
2020). Although machine learning (ML) has the potential to transform farming in a 
positive way, there are certain challenges in applying it. These are issues related to 
data quality, requirements for tailored models for agriculture, and computer resource 
constraints (Araújo et al., 2023). Nevertheless, continued advances in ML tech-
niques and greater availability of high-quality agricultural data should facilitate the 
acceleration of developing intelligent and sustainable agricultural systems.
11.1.3  Chapter Objectives
This chapter aims to provide a comprehensive overview of the applications of 
machine learning in modern agriculture, with a focus on advancing precision farm-
ing through intelligent systems. Specifically, the chapter will:
	1.	 Explain how machine learning can be used to improve precision agriculture 
methods to achieve higher crop yields and resource utilization.
	2.	 Assess the degree to which advanced machine learning techniques such as 
CNNs, RNNs, and SVMs are used for weed detection, soil content estimation, 
and crop disease detection.
	3.	 Evaluate several challenges associated with machine learning applications in the 
agricultural sector, including limited access to data, weak infrastructural devel-
opment, and model generalization issues.
	4.	 Provide several empirical case studies illustrating the influence of machine learn-
ing on decision-making, sustainability performance, and farm productivity.
	5.	 Examine possible methodologies for integrating machine learning with drones, 
the Internet of Things, and adaptive systems to enhance smallholder agriculture 
and adjust to climatic uncertainties.
By synthesizing insights from recent scholarly literature, this chapter seeks to 
enhance awareness of the potential benefits of ML in agriculture and contribute to 
the development of more systematic and impactful research in this domain.
11  Machine Learning Applications in Modern Agriculture: Advancing Precision…


---

236
11.2  Literature Review
The literature review draws to the limelight that ML has transformed agriculture 
from simple statistical models to complex techniques such as DL and reinforcement 
learning. Other than that, it has given an overview of the current status of machine 
learning applications and emphasized its application in pest control, farm monitor-
ing, etc.
11.2.1  Evolution of ML in Agriculture
In the last couple of decades, machine learning applications within agriculture have 
drastically changed from rule-based to data-driven decision-making. Typically, 
most decisions taken in agriculture require a great deal of human judgment and 
expertise in determining soil conditions, weather forecasting, and crop manage-
ment. Still, nowadays, and with the rising wave of digital technologies, ML is 
increasingly employed for the optimization of these agricultural processes 
(Arumugam et  al., 2022). Early implementations of ML in agriculture involved 
simple predictive modeling, where models were basically built using regression to 
estimate crop yields and soil properties (Bal and Kayaalp, 2021). Gradually, there 
has been the ability to use more complex models, involving deep learning and rein-
forcement learning for instance, on improved computing powers with increased 
availability of data for improved pest detection, automated irrigation, and precision 
farming (Bayer and Edwards, 2020).
In the twenty-first century, agricultural data has become increasingly avail-
able due to sensors, satellite imagery, and IoT devices; these enable the collec-
tion of data in real time, an important factor in training ML models for more 
accurate predictions and recommendations (Chelliah et al., 2024). Furthermore, 
recent cloud computing and edge AI development have enabled the deployment 
of ML models for farming scenarios in reality and even provided access to farm-
ers for predictive insights remotely (Cravero and Sepúlveda, 2021). More recent 
research has focused on the role AI-driven analytics can play toward better sus-
tainability with reduced resource wastage and hence mitigation of impacts 
related to climate change on agriculture. It would also be a development of ML 
integrated with robotics, blockchain, and geospatial analytics that would  
mark future transformative changes in agriculture for the years to come  
(Cravero et al., 2022).
K. R. Ahmed and S. C. Sarkar


---

237
11.2.2  Key ML Techniques Used in Agriculture
Variations in applying ML techniques within agriculture have emerged, designed 
for various intents, mainly ranging from enhancement of efficiency up to enhance-
ment of productivity. Prevalent and most applicable techniques are, first of all, those 
of supervised learning for crop classification, yield forecasting, and disease detec-
tion, as (Elbasi et al., 2023) explain. Algorithms concerning support vector machines, 
random forests, and deep neural networks also have been successfully applied in 
most of these tasks with high accuracies (Ferrag et al., 2021). Specifically, CNN has 
facilitated a revolution in the processing of agricultural images regarding the iden-
tification of plant diseases and soil conditions using remote sensing images (Habib 
et  al., 2022). Unsupervised learning techniques, including clustering algorithms 
such as k-means and hierarchical clustering, are frequently applied to segment agri-
cultural land based on soil composition, vegetation index, and climate patterns 
(Juwono et al., 2023). More importantly, reinforcement learning has found some 
acceptance in the optimization of irrigation systems and autonomous farming robots 
by learning from past experiences and improving decisions with each passing time 
(López Segura et al., 2025). Other frontier ML techniques adopted into agriculture 
include GANs, put to the synthesization of artificial agriculture images for model 
training where data is very inadequate (Singh & Gaurav, 2023). Hybrid systems that 
put together different machine learning techniques in one place also put on impres-
sive performances toward the betterment of analytics in agriculture. Such approaches 
include deep learning and integrations with traditional time series forecasting mod-
els, hence upgrading the accuracies of weather and crop yield forecast. Mahmood 
et al., (2022) say, “Integration with edge computing and ML allows real-time pro-
cessing of agri-data, hence reducing latency and improving decision-making by 
farmers. The continuous improvement would apply ML techniques to a larger 
degree to bring automation in agriculture for large efficiency enhancement in the 
sector.”
11.2.3  Current State of Implementation
Machine learning (ML) applications in the agriculture sector have experienced 
extensive adoption across many fields, and this has led to significant improvement 
in precision agriculture, disease and pest management, and supply chain optimiza-
tion. Precision agriculture, through which ML algorithms are applied in soil condi-
tion evaluation, monitoring of crop development, and optimization of input 
allocation, has been extensively applied across both developed and developing 
nations (Martinho et al., 2022). ML-based DSS helps in giving data-driven deci-
sions to farmers for improving the productivity of crops and lowering environmen-
tal footprints (Meshram et al., 2021). Among other areas, the identification of pests 
and diseases has also seen amazing progress with ML. Advanced image processing 
11  Machine Learning Applications in Modern Agriculture: Advancing Precision…


---

238
algorithms, usually dependent on deep learning models, have been developed to 
detect the early onset of plant diseases using imaging sensors mounted on either a 
smartphone or a drone (Peng and Karimi Sadaghiani, 2023). All such methods have 
reduced the application of chemical pesticides through targeted treatments, hence 
contributing to sustainable farming (Chen et  al., 2023). Besides this, machine 
learning-­based weather prediction models have greatly enhanced the resilience of 
climate variability due to better precipitation patterns, temperature fluctuation, and 
extreme event predictions. Apart from application in physical sciences, the works of 
(Rani et al., 2023), have applied machine learning to agricultural supply chains for 
improved logistics, price predictions, and market analysis. By using predictive ana-
lytics, agribusiness companies are capable of optimizing inventory management, 
minimizing post-harvest loss, and improving overall market efficiency. Apart from 
that, governments and agribusiness companies have begun to invest in ML-based 
platforms aimed at delivering real-time advisory services to farmers via mobile apps 
and AI-based chatbots (Yadav et al., 2020). Despite the current challenges related to 
data availability, model interpretability, and adoption hurdles, the outlook for the 
use of machine learning in agriculture is promising, as continued research is directed 
toward addressing these challenges and enhancing efficiency.
11.3  Methodology
Machine learning is reconstituting agriculture by promoting data-driven decision-­
making and improving efficiency. This section sheds light on some of the common 
algorithms and techniques used in agriculture and their use cases.
11.3.1  Common ML Algorithms Used in Agriculture
Machine learning algorithms have proven to be useful tools in contemporary agri-
culture. There are a number of such algorithms, and most of the algorithms used in 
agriculture explain some of the shortcomings and their uses in this field. The most 
important ones are presented below:
11.3.1.1  Decision Tree
Decision trees are applied mainly for classification and regression purposes in 
machine learning algorithms. The process is carried out by continuously partition-
ing the dataset into some smaller subsets depending on the values of the features of 
that subset, hence forming a treelike structure. Each node in the tree represents a 
decision characteristic, each branch represents the result of a decision, and each leaf 
node concurs with the predicted value (Bishnoi & Hooda, 2022). A decision tree can 
K. R. Ahmed and S. C. Sarkar


---

239
be used to classify data using both complete data and incomplete data (Wu et al., 
2009). Decision trees are among the favored algorithms in agriculture due to their 
ease of use and interpretability for both numerical and categorical data.
11.3.1.2  Support Vector Machine
In machine learning, SVM is a supervised concept with the most frequent applica-
tion in classification modeling. In a higher dimensional space, an SVM decides and 
discovers the hyperplane to divide data points corresponding to several classes. It 
ensures that there exists a maximum margin between the closest data points of 
classes, and hence it is very useful when classes are well separated. Vectorial 
Support Machine (Opara et al., 2024). Although designed to be used for pattern 
recognition, the escalation in the use of SVMs can be witnessed even in bioinfor-
matics, text classification, and computer vision (Hearst et al., 1998). With kernel 
functions, SVM can handle even a nonlinear relationship, and this is being enhanced 
to suit the most complicated of agricultural conditions.
11.3.1.3  Random Forest
Random Forest is an ML technique derived from several decision trees, then its 
results are pooled to offer better prediction and sustainability results with more 
certainty (Sun et al., 2024). It is further stated that RF develops trees with the use of 
random subsets of features and samples to be sure of tree diversity and used at train-
ing time. The final prediction is based on the maximum voting of trees for classifica-
tion technique among trees, and in the regression techniques, an average of their 
outputs is taken (Shams et al., 2024). This is very useful to agriculture due to its 
competencies in handling high-dimensional data, recording non-linear relation-
ships, and resisting overfitting.
11.3.1.4  K-Nearest Neighbors (KNN)
KNN is a helpful machine learning approach for classifying data points based on the 
majority of their peers in the feature space. It essentially works by computing the 
distance between the data of the specific target point in question and others in the 
dataset, discovering neighbors, and utilizing the labels of those neighbors to make 
predictions (Djafar & Fauzan, 2024). These may be thought of as a non-parametric 
approach termed locality-based learning with KNN since they do not define the 
underlying data distribution. KNN may be used for crop categorization where the 
soil-type prediction is presented, as well as disease diagnosis at farm levels, as 
stated in research by (Halder et al., 2024).
11  Machine Learning Applications in Modern Agriculture: Advancing Precision…


---

240
11.3.1.5  Neural Networks
Neural networks are computer systems that are controlled by artificial neurons and 
are designed after biological neural networks in terms of signal processing and 
transmission (Bland et al., 2020). They are good pattern recognizers and can be 
trained to learn from examples, making them handy for a larger range of applica-
tions that involve detecting and classifying patterns in enormous amounts of data 
(Bishop, 1994). The core designs include the feedforward, convolutional, and recur-
rent networks, which all have areas of ability (Saleem et al., 2021). Neural networks 
learnby employing backpropagation and gradient descent approaches, whereby the 
practices were implemented to keep in stall the situation of overfitting. The 
approaches are significantly utilized in computer vision, natural language process-
ing, and autonomic systems with considerable success (Saleem et al., 2021). Many 
benefits are therefore realized by training neural networks. Some benefits of it 
include rapid processing speed and flexibility to varied situations (Tripathi 
et al., 2023).
11.3.1.6  K-Means Clustering
K-means clustering is an unsupervised learning algorithm that separates data into 
k clusters by the similarity of features in that data (Zhang et al., 2025). In the 
­procedure, k centroids are initialized. For every data point, it is assigned to the 
closest centroid, and then iteratively updated until the centroids converge. It is cur-
rently one of the most used algorithms in agriculture for different applications, 
including soil classification, segmentation of land, and zonation of crops  
(Zhong & Lai, 2024).
11.3.1.7  Gradient Boosting Algorithms
Gradient boosting algorithms are advanced techniques in machine learning; they 
build models sequentially with each new model correcting the errors of the previous 
ones. Generally, two popular and efficient implementations of this algorithm, when 
applied to large-scale problems or datasets, are XGBoost and LightGBM (Reddy & 
Manimegalai, 2024). These models incorporate the reshaping of the combination of 
weak learners into a strong prediction model minimization of loss functions under 
an optimization process. Gradient boosting has been applied in predicting crop 
yield, pest detection, and disease diagnosis in agriculture (Veeragandham and 
Santhi, 2020).
K. R. Ahmed and S. C. Sarkar


---

241
11.3.2  Supervised Learning
Supervised learning is a machine learning approach in which the model is trained 
using labeled data. Input data are paired with known corresponding outputs, thereby 
allowing the model to learn the mapping or relationship between input and output. 
By this, the model, when exposed to new, unseen data, correctly predicts or decides.
11.3.2.1  Classsification
A classification is one of the types of supervised learning, that enables to assign 
certain inputs to previously predefined groups or categories. When the data is given 
with each input associated with a specific class, the model learns to identify the 
distinctive patterns as well as differences within classes. When making a prediction, 
the input is tracked and assigned to the most likely category by the algorithm (Duarte 
& Berton, 2023). Classification performs its responsibilities using algorithms 
including decision trees, support vector machines, and neural networks. For exam-
ple, the technique is used in agriculture to identify crop illnesses. A model is trained 
using scanned images of crops to determine whether a certain crop is healthy or 
unhealthy (Li et al., 2023). The technique improves agricultural management and 
makes choices more quickly.
11.3.2.2  Regression
Regression is a supervised learning technique focused on the forecasting of continu-
ous numerical values. It is that model which learns the relation between input fea-
tures and one target variable, computing the out-value for the new inputs 
(MacDonald, 2024). This process tries to determine existing trends or correlations 
in the data that could be valid and useful in making predictions. Regression esti-
mates input algorithm-output algorithm relationships with proper selection of linear 
regression, support vector regression, or artificial neural networks. One example is 
in farming, where regression can be applied to forecast the production of crops 
depending on the health of the soil, amount of rain, and temperature. These will 
assist the farmers in planning and resource allocation in a more effective manner as 
described by (Jisnu et al., 2024).
11.3.3  Unsupervised Learning
Unsupervised learning is the class of models fitted using unlabeled data wherein it 
tries to retrieve patterns, structures, or relationships that exist in the given informa-
tion. Such a placement of unsupervised learning makes it ideal for a dataset with 
established relationships that connect each other and extract hidden insights.
11  Machine Learning Applications in Modern Agriculture: Advancing Precision…


---

242
11.3.3.1  Clustering
Clustering is another class of unsupervised classification that is applied in partition-
ing data into groups of similar objects. The model analyzes incoming data by group-
ing it into comparable clusters and identifying certain underlying patterns. If 
someone wants to find organic groups in data without knowing the categories of the 
data beforehand, they may utilize clustering (Ren et al., 2024). K-means, hierarchi-
cal, and DBSCAN clustering are a few of the most often used clustering methods. 
For example, agriculture may cluster areas with the same type of soil based on input 
characteristics like pH, water, nutrients, etc. (Thakur et al., 2024). This will enable 
the practice of agriculture uniquely for each one of those sub-areas.
11.3.3.2  Dimensionality Reduction
It is an unsupervised learning method that reduces the number of features or vari-
ables lying in a dataset while retaining the salient structure of the object. It is essen-
tially the reduction of some very complex data space into a few lower-dimensional 
space representations considered important so that they are easily interpretable and 
viewable; in other words, some form of important feature selection, or data dimen-
sion reduction into low-dimensional space. It is widely conducted using PCA and 
t-SNE, as cited by (Liu et al., 2024). A dataset containing many multiple weather 
variables can be reduced into some small amount of components that still manage 
to capture the basic patterns. The reason is that, thus, it makes visualization and 
analysis of data effective.
11.3.4  Deep Learning Applications
Deep learning, as one of the strongest subfields of machine learning, works well in 
the analysis of huge, complex, real data in the agricultural environment. Artificial 
neural networks with many layers can extract sophisticated patterns, which contrib-
ute a lot to different applications.
11.3.4.1  Convolutional Neural Networks
CNNs are designed especially for grid-like topology data processing, like images. 
They use convolutional layers that apply filters to input data, extracting spatial hier-
archies of characteristics (El Sakka et al., 2025). For example, in agriculture, CNNs 
can allow the scanning of pictures taken by unmanned aerial vehicles or satellites to 
enable crop classification, disease detection, or weed identification. Thanks to such 
K. R. Ahmed and S. C. Sarkar


---

243
ability of CNNs, it can identify pixel patterns that thereby pave the way for the 
identification of different types of crops, disease or stress regions, and even weed 
mapping in a field. Such information could be absorbed even to optimize strategies 
of irrigation, fertilization, and pest control (Somkunwar et al., 2024).
11.3.4.2  Recurrent Neural Networks (RNNs) and Long Short-Term 
Memory Networks (LSTMs)
They are designed to learn about sequential data, such as time series. Unlike the 
traditional neural network that assumes independence between the inputs, in RNN 
a hidden state is maintained, representing information on the past inputs, therefore 
making RNNs capable of learning temporal dependencies (Devi et  al., 2024). 
LSTMs are a special kind of RNN that addresses the vanishing gradient problem, 
therefore permitting better long-range dependency learning (Salas-Martínez et al., 
2024). In agriculture, RNNs and LSTMs can be used in various time series data, 
including weather parameters, soil water levels, and stages of crop growth. This 
could be used to predict the next harvest, power irrigation calendars to be efficient 
in water use, and pre-empt the occurrence of plant diseases.
11.3.4.3  Generative Adversarial Networks (GANs)
It comprises two neural networks, which include a generator network and a dis-
criminator network, trained in a competitive environment. In this process, the gen-
erator learns how to generate synthetic data reflecting the real one, and the 
discriminator learns how to discriminate real from synthetic data. This usually 
results in both the models learning through such an adversarial process that both 
improve over time until the generator can output in a very realistic way (ur Rahman 
et al., 2024). In agriculture, GANs may be put to use in data augmentation; that is, 
creating synthetic pictures of crops under various conditions with the intention of 
enhancing the performance of other models that are more complex learners. They 
are also applied in image restoration and enhancement to boost quality while taking 
agricultural images under challenging conditions.
11.4  Applications and Case Studies
The applications of machine learning in agriculture are vast and range from yield 
prediction to precision farming. The following are examples and case studies that 
illustrate the transformative potential of ML in agriculture:
11  Machine Learning Applications in Modern Agriculture: Advancing Precision…


---

244
11.4.1  Crop Yield Prediction
This case study is on the application of ML in crop yield prediction, showing its 
potential and challenges. Rao et al. (2024) used ACNN-OBDLSTM for the predic-
tion of brinjal price trends, which resulted in 97.6% accuracy, but its reliability 
depends on data quality. Kuradusenge et al. (2023) noted that the Random Forest 
model, for both maize and Irish potato, is optimal in yield prediction, but it depends 
on accuracy based on historical weather data. Sarr and Sultan (2023) tested the per-
formance of Lasso, Neural Networks, SVM, and RF against peanut, maize, millet, 
and sorghum; nonlinear models fared best, with a special result for groundnuts, but 
it is still experimental and needs integration with early warning systems. These 
studies have shown the great potential of ML in agriculture, while they point out the 
definite need for high-quality data and further refinement towards practical applica-
tions. Table 11.1 shows a few lists of crop yield predictions using machine learning.
11.4.2  Disease Detection
Algorithms in ML have fantastically evolved with DL to bring out the detection of 
diseases in plants, trained on big datasets of images. The algorithms for MobileNet 
and CNN were applied for the classification of 22 individual types of leaf diseases 
Table 11.1  Few case studies of crop yield predictions using machine learning
Reference
ML/Model
Input 
parameter
Type of 
crops
Dataset size
Year 
of 
study Results
Rao et al. 
(2024)
ACNN-­
OBDLSTM
Type, pH, 
fertility, and 
water-holding 
capacity
Brinjal
39,814 total 
price 
observations
2023
Accuracy 97.60, 
Precision 96.60, 
Recall 95.60, 
Specificity 96.60, 
F1-score 97.60
Kuradusenge 
et al. (2023)
Random 
Forest, 
Decision 
Tree, 
Polynomial 
Regression, 
Support 
Vector 
Regression
Weather, 
rainfall, air 
quality
Maize 
and Irish 
potatoes
Meteo 
Rwanda, 
NISR, RAB, 
MINAGRI
2023
Random Forest 
Regressor with 
MAE = 418.699 
and 
RMSE = 510.817, 
random Forest 
Regressor with 
MAE = 96.196 and 
RMSE = 129.977
Sarr and 
Sultan 
(2023)
Lasso, NN, 
SVM, RF
Precipitation, 
temperature 
and VPD, 
Cld, Pet, Wet, 
VPD, and 
(SDr/SDf), 
PDr/PDf)
Peanut, 
maize, 
millet, 
sorghum
DAPSA, 
MODIS 
MODI3C1, 
CRU, 
CERES 
SYN1deg
2023
Lasso −0.57, NN 
−0.72, SVM 
−0.28, RF −0.6
K. R. Ahmed and S. C. Sarkar


---

245
Table 11.2  Few case studies of crop disease predictions using machine learning
Reference
ML/Model
Input 
parameter
Type of 
crops
Dataset 
size
Year 
of 
study
Results
Khalid and 
Karan (2024)
MobileNet, CNN 22 distinct 
classes of 
leaf images
Grape, 
Orange, 
Tomato
87,000 
images
2024
MobileNet 
96% 
accuracy
Kunduracıoğlu 
and Paçal 
(2024)
EfficientNet-b6, 
InceptionV4
11 distinct 
classes of 
images
Sugarcane
6748 
images
2024
Efficient-b6 
93.39% 
accuracy
Niaz et al. 
(2025)
DT, RF, SVM, 
and AdaBoost,
14 distinct 
classes of 
images
Wheat
Wheat 
disease 
dataset
2025
SVM 99% 
accuracy
of crops like grape, orange, and tomato, as mentioned in the study, with high accu-
racy of 96% by (Khalid & Karan, 2024). According to the study, interpretability 
increased remarkably with Grad-CAM, but real-time integration and IoT (Internet 
of Things)-based integration remain a challenge. In a similar study, (Kunduracıoğlu 
& Paçal, 2024) implemented EfficientNet-b6 and InceptionV4 for sugarcane dis-
ease classification with a 6748-image dataset, with EfficientNet-b6 attaining an 
accuracy of 93.39%. According to their work, model complexity doesn’t necessarily 
mean increased accuracy, and therefore, larger datasets and real-time testing become 
a must. In a different study, (Niaz et al., 2025) implemented decision tree (DT), 
random forest (RF), support vector machine (SVM), and AdaBoost algorithms for 
disease detection in wheat, with SVM outpacing current SOTA techniques, with an 
accuracy level of 99%. Despite that, dataset limitations still hinder reliable general-
ization. Table 11.2 shows the agricultural disease detection using machine learning.
11.4.3  Soil Analysis
Machine learning is good at analyzing soil properties and can help predict and clas-
sify soil moisture using different models. Singh and Gaurav (2023) used several 
methods, including GRNN, RBN, GPR, SVR, and Boosting, along with satellite 
data from Sentinel-1 and Sentinel-2. Their study showed that an ANN model with 
the structure 9-5-5-5-1 was the most accurate in estimating soil wetness, but it was 
also expensive to run. Grunwald et al. (2024) studied how to analyze soil using sen-
sors. They looked at factors like organic matter, sand, silt, clay, and minerals. The 
record from the one-centimeter dirt monitor gave a good result. In general, the study 
showed that a more broad DSC collection is important for high accuracy in making 
estimates. Kasaragod et al. (2024) applied the VGG-16, ResNet-16, and Swin trans-
formers in identifying soils with an accuracy of 67% according to USCS. These 
results are indeed very promising but a major lack of data on organic and gravelly 
soils is seriously harming the efficiency of the model. Table 11.3 shows the agricul-
tural soil analysis using machine learning.
11  Machine Learning Applications in Modern Agriculture: Advancing Precision…


---

246
Table 11.3  Few case studies of soil analysis using machine learning
Reference
ML/Model
Input 
parameter
Type 
of 
crops
Dataset size
Year 
of 
study
Results
Singh and 
Gaurav 
(2023)
GRNN, RBN, 
Exact RBN, GPR, 
SVR, RF, 
Boosting EL, 
RNN, BDT, and 
AutoML
Soil
None
Sentinel-1, 
Sentinel-2
2023
ANN achieved 
highest results
Grunwald 
et al. 
(2024)
Mean of sensor 
data, distribution 
of sensor data, 
1 cm sensor data
Soil, Organic 
Matter, Sand, 
Silt, Clay, 
Boron, 
Calcium, 
Copper, Zinc, 
pH
None
KG-18-19, 
SSR-35-1, 
ST-15
2024
1 cm of sensor 
data got better 
results
Kasaragod 
et al. 
(2024)
VGG-16, 
ResNet-16, and 
Swin transformers
Soil, Sand, Slit, 
Clay
None
USCS soil 
texture
2024
Swin 
transformers 
67% for six 
USCS
11.4.4  Weather Forecasting
Applications of machine learning models in weather forecasting have been widely 
adopted, promising more accurate forecasts through the analysis of historical cli-
mate data. Gong et al. (2024) have also developed regional and temporal CNN-­
LSTM features with input from temperature, state, country, and city over North 
America and Europe between the years 1983 and 2020, thus showing its feasible 
application in agriculture, energy management, and urban planning; and through a 
0.901 MAE of relatively narrow performance is indicative of great application, such 
systems hardly function in various climates. Chen et  al. (2023) presented the 
SwinRDM model, which outperformed the traditional IFS models with a great 
result of 0.25 regarding RMSE. However, challenges remain even for such highly 
accurate models to handle high-resolution data transfers. Table 11.4 shows agricul-
tural weather forecasting using machine learning.
11.4.5  Weed Detection
Weed detection using ML-based automation plays an important role in increasing 
agricultural productivity by reducing both manual labor and herbicides. Narayana 
and Ramana (2023) proposed the use of YOLOv7 in identifying weeds on tomato, 
cotton, black nightshade, and velvet crops, using a dataset of 308 images that 
K. R. Ahmed and S. C. Sarkar


---

247
Table 11.4  Few case studies of weather forecasting using machine learning
Reference
ML/Model Input parameter
Type 
of 
crops
Dataset size
Year 
of 
study
Results
Gong et al. 
(2024)
CNN-­
LSTM
Region, Country, 
State, City, Month, 
Day, Year, and Avg 
Temperature
None
North America & 
Europe, data from 
1983 to 2020 
(approximately 
2,905,887 entries)
2024
MAE 
0.901 
results
Chen et al. 
(2023)
SwinRDM Region, Country, 
State, City, Month, 
Day, Year
None
ERA5 dataset
2024
RMSE 
got 0.25
Table 11.5  Few case studies of weed detection using machine learning
Reference
ML/Model
Input 
parameter
Type of crops
Dataset size
Year 
of 
study
Results
Narayana 
and 
Ramana 
(2023)
YOLOv7
Leaf image
Tomato, 
Cotton, Black 
Nightshade, 
Velvet
308 images of 
leafs
2023
Accuracy 
99.6%
Zhang et al. 
(2023)
ResNet50, 
VGG19, 
VGG16
Soybean, 
grass weed, 
broadleaf 
weed
Leaf
918 image taken 
from Jilin 
agricultural 
University in 
Changchun
2023
Accuracy 
99.16%
Ong et al. 
(2023)
CNN, RF
Weed
Chinese 
cabbage leaf
Chinese cabbage 
at Zen Xin 
Organic Park
2023
CNN 
92.41% 
accuracy
achieved an accuracy of 99.6%. Results have also shown that as weeds increase, the 
cost of cultivation also rises to such a level that yield is drastically reduced. Zhang 
et al. (2023) employed ResNet50, VGG16, and VGG19 as models for weed image 
identification in soybeans; of these, Faster R-CNN was more accurate than SSD and 
YOLOv4, with an accuracy of 99.16%. However, these models also require a high-­
quality image dataset to get the best detection. Ong et al. (2023) performed a com-
parative analysis using CNN and RF classifiers on weed detection in Chinese 
cabbage leaves. The CNN outperformed the RF classifiers, achieving 92.41% accu-
racy in the classification of weed images. The study recommended further valida-
tion of these models across a range of crops and varying environmental conditions 
for their improved robustness. Table 11.5 shows the agricultural weed detection 
using machine learning.
11  Machine Learning Applications in Modern Agriculture: Advancing Precision…


---

248
11.5  Results & Discussion
This section highlights the main findings from the applications and case studies, 
accompanied by a thorough analysis of the data and insights obtained.
11.5.1  Current Implementation Results
Machine learning in modern times has changed the face of agriculture by facilitat-
ing decision-making based on data, increasing productivity, and decreasing most 
risks arising due to climate variability and the management of resources. Therefore, 
a number of applications have been manifested in ML pertaining to crop yield pre-
diction, disease detection, soil analysis, weather forecasting, and weed detection. 
This section discusses the efficacy of these implementations based on empirical 
evidence.
11.5.1.1  Evaluation of ML Models in Agricultural Applications
A comparison analysis done for machine learning in crop yield prediction presents 
Bayes Net with Random Forest, giving the most accurate model, along with a higher 
percentage value for accuracy; whereas ACNN-OBDLSTM gives minimum MAE 
value to minimize prediction error. Conversely, the usefulness of the model is 
reflected through higher values that the Random Forest with Decision Tree is show-
ing, not as strong compared to those discussed above regarding MAE and RMSE 
values. These results portend that the proper choice of machine learning models will 
be of high instrumentality in bringing reliability and accuracy to crop yield foresight 
as a means of contributing toward better agricultural planning and decision-making. 
Figure 11.1 shows the performance of ML models in crop yield prediction.
In the comparative analysis of machine learning models applied for disease 
detection in agriculture, MobileNet resulted in an accuracy of slightly over 90%, 
closely tagged by AdaBoost with its accuracy of about 90%, while EfficientNet-b6 
trailed slightly below 90%. This evaluation underlines the selection of a proper 
machine learning model that will remarkably improve the accuracy and efficiency 
in the detection of diseases in agricultural settings toward higher crop health and 
management. Figure  11.2 shows the results for disease detection in agriculture 
using different ML models.
The comparison analysis of the two machine learning models for weather fore-
casting indicates that the SwinRDM model performs better compared to the CNN-­
LSTM model. The SwinRDM model has a much lower RMSE of about 0.25, hence 
giving a more accurate and effective prediction of the weather outlook. On the other 
hand, the CNN-LSTM model has a higher MAE of about 0.85, reflecting less accu-
racy in its forecast. This comparison emphasizes the need to carefully choose 
K. R. Ahmed and S. C. Sarkar


---

249
Fig. 11.1  Comparative performance of machine learning models in crop yield prediction
Fig. 11.2  Comparison of accuracy (%) for disease detection in agriculture using different 
ML models
appropriate machine learning models with a view to increasing the precision and 
reliability of weather forecasts in support of agricultural planning and decision-­
making. Figure 11.3 shows the model comparison for weather forecasting.
In our study on weed detection using machine learning, we evaluated the perfor-
mance of three different models: YOLOv7, ResNet50, and a Convolutional Neural 
Network. The results are shown in the bar chart, where it can be seen that YOLOv7 
has the highest accuracy at about 95%, followed closely by ResNet50, which has an 
accuracy of about 92%. The CNN model is also doing quite well but with a lower 
11  Machine Learning Applications in Modern Agriculture: Advancing Precision…


---

250
Fig. 11.3  Comparison of CNN-LSTM and SwinRDM models in weather forecasting using MAE 
and RMSE metrics
Fig. 11.4  Accuracy (%) of different machine learning models used for weed detection
accuracy of about 85%. The obtained results showed that YOLOv7 and ResNet50 
detected weeds very well, and thus these could be highly feasible for precision agri-
culture. The capabilities of these two models in performing classification with high 
accuracies will no doubt promote the operation of weed management for more pro-
ductive and sustainable agriculture. Figure 11.4 shows the accuracy of different 
models for weed detection.
K. R. Ahmed and S. C. Sarkar


---

251
11.5.1.2  Real-World Impact on Farming Efficiency and Productivity
With the integration of ML into agriculture, gains have been registered regarding 
improved productivity and better utilization of resources, thereby leading to sustain-
ability. Automation of plant disease detection reduced the application of chemical 
pesticides, hence restoring health and yield of crops. Smart irrigation with ML-based 
analysis of soil moisture helped save water resources, especially in arid areas. Real-­
time weather forecasting thus allowed for proper decisions on plantation and har-
vesting schedules with minimum losses due to bad climatic conditions.
11.5.2  Challenges and Limitations
Despite the promising progress, various challenges impede the widespread applica-
tion of machine learning in agriculture. The major reasons include a limited number 
of relevant quality and labeled data sets that are available for agriculture. Most 
modern machine learning approaches require a vast amount of training data in order 
to increase their accuracy, whereas the collection of data is still a great challenge in 
the absence of sufficient digital infrastructure at rural farming places. Application 
Issues in Rural Areas: Most of the machine learning-based agricultural solutions 
require complex computational infrastructure along with internet facilities, which 
often are not available in rural areas. Still, applications of cloud-based machine 
learning solutions can alleviate this issue to some great extent. However, issues such 
as cost and accessibility remain great concerns. While machine learning models 
present significant benefits, the costs associated with their implementation in agri-
culture can be overwhelming for small-scale farmers. The number of sensors, 
drones, and computing infrastructure keeps the cost high in accessing this technol-
ogy; hence, the need for government support and subsidies is felt to improve 
machine learning adoption. Most machine learning models lack generalization 
power across a wide range of agricultural scenarios. Climate, soil types, and crop 
varieties remain other factors against which models have to be retrained continu-
ously, adding to computational costs and operational complexities.
11.6  Conclusion
It has evolved into a very powerful tool in modern agriculture and has been capable 
of addressing very pressing challenges to productivity, efficient resource manage-
ment, and sustainability for crop yield prediction, disease detection, soil quality 
analysis, and weather forecasting. The integration of deep learning and hybrid ML 
models has considerably improved the predictive accuracy and decision-making 
capabilities that have enhanced agricultural efficiency. Those are, however, for the 
11  Machine Learning Applications in Modern Agriculture: Advancing Precision…


---

252
future, with the research required in the lines of data collection and labeling to 
develop standardized high-quality datasets, integrating ML with sensor technology, 
autonomous vehicles, and drones to perform real-time monitoring and automation, 
development of adaptive ML models for climate variability and extreme weather, 
especially for small-scale agricultural conditions. While such is the promise of ML, 
there are, however, a number of pragmatic steps required, such as policy support, 
government initiatives for the encouragement of investments in AI-driven agricul-
tural research, training programs, and educational initiatives for farmers with 
ML-based tools, as well as formulation of sustainable and ethical AI development. 
Meeting these challenges and grasping the potential of ML would bring the agricul-
ture industry closer to 
its future vision: efficient, sustainable, and 
technology-driven.
References
Ang, K. L. M., & Seng, J. K. P. (2021). Big data and machine learning with hyperspectral informa-
tion in agriculture. IEEE Access, 9, 36699–36718.
Araújo, S. O., Peres, R. S., Ramalho, J. C., Lidon, F., & Barata, J. (2023). Machine learning 
applications in agriculture: Current trends, challenges, and future perspectives. Agronomy, 
13(12), 2976.
Arumugam, K., Swathi, Y., Sanchez, D.  T., Mustafa, M., Phoemchalard, C., Phasinam, K., & 
Okoronkwo, E. (2022). Towards applicability of machine learning techniques in agriculture 
and energy sector. Materials Today: Proceedings, 51, 2260–2263.
Attri, I., Awasthi, L. K., & Sharma, T. P. (2024). Machine learning in agriculture: A review of crop 
management applications. Multimedia Tools and Applications, 83(5), 12875–12915.
Bal, F., & Kayaalp, F. (2021). Review of machine learning and deep learning models in agriculture. 
International Advanced Researches and Engineering Journal, 5(2), 309–323.
Bayer, P. E., & Edwards, D. (2020). Machine learning in agriculture: From silos to marketplaces. 
Plant Biotechnology Journal, 19(4), 648–650.
Benos, L., Tagarakis, A. C., Dolias, G., Berruto, R., Kateris, D., & Bochtis, D. (2021). Machine 
learning in agriculture: A comprehensive updated review. Sensors (Basel), 21(11), 3758.
Bishnoi, S., & Hooda, B. K. (2022). Decision tree algorithms and their applicability in agriculture 
for classification. Journal of Experimental Agriculture International, 44(7), 20–27.
Bishop, C. M. (1994). Neural networks and their applications. Review of Scientific Instruments, 
65(6), 1803–1832.
Bland, C., Tonello, L., Biganzoli, E., Snowdon, D., Antuono, P., & Lanza, M. (2020). Advances in 
artificial neural networks. (p. 119).
Chelliah, B. J., Latchoumi, T. P., & Senthilselvi, A. (2024). Analysis of demand forecasting of 
agriculture using machine learning algorithm. Environment, Development and Sustainability, 
26(1), 1731–1747.
Chen, L., Du, F., Hu, Y., Wang, Z., & Wang, F. (2023, June). Swinrdm: Integrate swinrnn with dif-
fusion model towards high-resolution and high-quality weather forecasting. In Proceedings of 
the AAAI conference on artificial intelligence (Vol. 37, No. 1) (pp. 322–330).
Cravero, A., & Sepúlveda, S. (2021). Use and adaptations of machine learning in big data—
Applications in real cases in agriculture. Electronics, 10(5), 552.
Cravero, A., Pardo, S., Sepúlveda, S., & Muñoz, L. (2022). Challenges to use machine learning in 
agricultural big data: A systematic literature review. Agronomy, 12(3), 748.
K. R. Ahmed and S. C. Sarkar


---

253
Devi, T., Deepa, N., Gayathri, N., & Rakesh Kumar, S. (2024). AI-based weather forecasting 
system for smart agriculture system using a recurrent neural networks (RNN) algorithm. In 
Sustainable management of electronic waste (pp. 97–112). Wiley.
Djafar, N. M., & Fauzan, A. (2024). Implementation of K-nearest neighbor using the oversam-
pling technique on mixed data for the classification of household welfare status. Statistics in 
Transition new series, 25(1), 109–124.
Duarte, J. M., & Berton, L. (2023). A review of semi-supervised learning for text classification. 
Artificial Intelligence Review, 56(9), 9401–9469.
El Sakka, M., Ivanovici, M., Chaari, L., & Mothe, J. (2025). A review of CNN applications in 
smart agriculture using multimodal data. Sensors (Basel), 25(2), 472.
Elbasi, E., Zaki, C., Topcu, A. E., Abdelbaki, W., Zreikat, A. I., Cina, E., Shdefat, A., & Saker, 
L. (2023). Crop prediction model using machine learning algorithms. Applied Sciences, 
13(16), 9288.
Ferrag, M. A., Shu, L., Friha, O., & Yang, X. (2021). Cyber security intrusion detection for agricul-
ture 4.0: Machine learning-based solutions, datasets, and future directions. IEEE/CAA Journal 
of Automatica Sinica, 9(3), 407–436.
Gong, Y., Zhang, Y., Wang, F., & Lee, C. H. (2024). Deep learning for weather forecasting: A cnn-­
lstm hybrid model for predicting historical temperature data. arXiv preprint arXiv:2410.14963.
Grunwald, S., Murad, M. O. F., Farrington, S., Wallace, W., & Rooney, D. (2024). Multi-sensor 
soil probe and machine learning modeling for predicting soil properties. Sensors, 24(21), 6855.
Habib, M.  T., Raza, D.  M., Islam, M.  M., Victor, D.  B., & Arif, M.  A. I. (2022). February. 
Applications of computer vision and machine learning in agriculture: A state-of-the-art 
glimpse. In 2022 international conference on innovative trends in information technology 
(ICITIIT) (pp. 1–5). IEEE.
Halder, R. K., Uddin, M. N., Uddin, M. A., Aryal, S., & Khraisat, A. (2024). Enhancing K-nearest 
neighbor algorithm: A comprehensive review and performance analysis of modifications. 
Journal of Big Data, 11(1), 113.
Hearst, M. A., Dumais, S. T., Osuna, E., Platt, J., & Scholkopf, B. (1998). Support vector machines. 
IEEE Intelligent Systems and Their Applications, 13(4), 18–28.
Jagtap, S.  T., Phasinam, K., Kassanuk, T., Jha, S.  S., Ghosh, T., & Thakar, C.  M. (2022). 
Towards application of various machine learning techniques in agriculture. Materials Today: 
Proceedings, 51, 793–797.
Jhajharia, K., & Mathur, P. (2022). A comprehensive review on machine learning in agriculture 
domain. IAES International Journal of Artificial Intelligence (IJ-AI), 11(2), 753.
Jisnu, S., Dharaneesh, J. D., Krishneth, A., & Lokesh, S. (2024, May). Enhancing agricultural 
decision-making: A supervised machine learning approach. In 2024 4th international confer-
ence on pervasive computing and social networking (ICPCSN) (pp. 446–453). IEEE.
Juwono, F. H., Wong, W. K., Verma, S., Shekhawat, N., Lease, B. A., & Apriono, C. (2023). 
Machine learning for weed–plant discrimination in agriculture 5.0: An in-depth review. 
Artificial Intelligence In Agriculture, 10, 13–25.
Kasaragod, A. K., Thomas, J., Oommen, T., Williams, R., Paheding, S., Angulo, A. R., Ewing, J., 
Cole, M., & Jayakumar, P. (2024). Predicting USCS soil texture classes utilizing soil spectra 
and deep learning. Journal of Soils and Sediments, 24(11), 3594–3609.
Khalid, M.  M., & Karan, O. (2024). Deep learning for plant disease detection. International 
Journal of Mathematics, Statistics, and Computer Science, 2, 75–84.
Kunduracıoğlu, İ., & Paçal, İ. (2024). Deep learning-based disease detection in sugarcane leaves: 
Evaluating EfficientNet models. Journal of Operations Intelligence, 2(1), 321–235.
Kuradusenge, M., Hitimana, E., Hanyurwimfura, D., Rukundo, P., Mtonga, K., Mukasine, A., 
Uwitonze, C., Ngabonziza, J., & Uwamahoro, A. (2023). Crop yield prediction using machine 
learning models: Case of Irish potato and maize. Agriculture, 13(1), 225.
Li, J., Chen, D., Qi, X., Li, Z., Huang, Y., Morris, D., & Tan, X. (2023). Label-efficient learning in 
agriculture: A comprehensive review. Computers and Electronics in Agriculture, 215, 108412.
11  Machine Learning Applications in Modern Agriculture: Advancing Precision…


---

254
Liu, G., Zhong, K., Li, H., Chen, T., & Wang, Y. (2024). A state of art review on time series 
forecasting with machine learning for environmental parameters in agricultural greenhouses. 
Information Processing in Agriculture, 11(2), 143–162.
López Segura, M. V., Aguilar Lasserre, A. A., Fernández Lámbert, G., Posada Gómez, R., & 
Villanueva Vásquez, D. (2025). XGBoost sequential system for the prediction of Persian lemon 
crop yield. Crop Science, 65(1), e21148.
MacDonald, J. A. (2024). Classification and regression using supervised machine learning meth-
ods. In A world scientific encyclopedia of business storytelling set 2: Methodologies and big 
data analysis of business storytelling volume 4: Business storytelling, science and statistics 
(pp. 27–41). World Scientific.
Mahmood, A., Tiwari, A. K., Singh, S. K., & Udmale, S. S. (2022). Contemporary machine learn-
ing applications in agriculture: Quo Vadis? Concurrency and Computation: Practice and 
Experience, 34(15), e6940.
Martinho, V. J. P. D., Cunha, C. A. D. S., Pato, M. L., Costa, P. J. L., Sánchez-Carreira, M. C., 
Georgantzís, N., Rodrigues, R. N., & Coronado, F. (2022). Machine learning and food security: 
Insights for agricultural spatial planning in the context of agriculture 4.0. Applied Sciences, 
12(22), 11828.
Meshram, V., Patil, K., Meshram, V., Hanchate, D., & Ramkteke, S. D. (2021). Machine learning in 
agriculture domain: A state-of-art survey. Artificial Intelligence in the Life Sciences, 1, 100010.
Narayana, C. L., & Ramana, K. V. (2023). An efficient real-time weed detection technique using 
YOLOv7. International Journal of Advanced Computer Science and Applications, 14(2).
Niaz, A. A., Ashraf, R., Mahmood, T., Faisal, C. N., & Abid, M. M. (2025). An efficient smart 
phone application for wheat crop diseases detection using advanced machine learning. PLoS 
One, 20(1), e0312768.
Ong, P., Teo, K. S., & Sia, C. K. (2023). UAV-based weed detection in Chinese cabbage using deep 
learning. Smart Agricultural Technology, 4, 100181.
Opara, I. K., Opara, U. L., Okolie, J. A., & Fawole, O. A. (2024). Machine learning application 
in horticulture and prospects for predicting fresh produce losses and waste: A review. Plants, 
13(9), 1200.
Pallathadka, H., Mustafa, M., Sanchez, D. T., Sajja, G. S., Gour, S., & Naved, M. (2023). Impact of 
machine learning on management, healthcare and agriculture. Materials Today: Proceedings, 
80, 2803–2806.
Peng, W., & Karimi Sadaghiani, O. (2023). A review on the applications of machine learning and 
deep learning in agriculture section for the production of crop biomass raw materials. Energy 
Sources, Part A: Recovery, Utilization, and Environmental Effects, 45(3), 9178–9201.
Rani, S., Mishra, A. K., Kataria, A., Mallik, S., & Qin, H. (2023). Machine learning-based optimal 
crop selection system in smart agriculture. Scientific Reports, 13(1), 15997.
Rao, M. V., Sreeraman, Y., Mantena, S. V., Gundu, V., Roja, D., & Vatambeti, R. (2024). Brinjal 
crop yield prediction using shuffled shepherd optimization algorithm based ACNN-OBDLSTM 
model in smart agriculture. Journal of Integrated Science and Technology, 12(1), 710–710.
Reddy, N., & Manimegalai, T. (2024, May). Predicting the crop yield in agriculture using gradient 
boosting algorithm in comparison of naive bayes algorithm. In AIP conference proceedings 
(Vol. 2853, No. 1). AIP Publishing.
Ren, Y., Pu, J., Yang, Z., Xu, J., Li, G., Pu, X., Philip, S. Y., & He, L. (2024). Deep cluster-
ing: A comprehensive survey. IEEE Transactions on Neural Networks and Learning Systems, 
36, 5858.
Salas-Martínez, F., Márquez-Grajales, A., Valdés-Rodríguez, O. A., Palacios-Wassenaar, O. M., & 
Pérez-Castro, N. (2024). Prediction of agricultural drought behavior using the long short-term 
memory network (LSTM) in the central area of the Gulf of Mexico. Theoretical and Applied 
Climatology, 155(8), 7887–7907.
Saleem, M. H., Potgieter, J., & Arif, K. M. (2021). Automation in agriculture by machine and 
deep learning techniques: A review of recent developments. Precision Agriculture, 22(6), 
2053–2091.
K. R. Ahmed and S. C. Sarkar


---

255
Sarr, A. B., & Sultan, B. (2023). Predicting crop yields in Senegal using machine learning meth-
ods. International Journal of Climatology, 43(4), 1817–1838.
Shams, M. Y., Gamel, S. A., & Talaat, F. M. (2024). Enhancing crop recommendation systems with 
explainable artificial intelligence: A study on agricultural decision-making. Neural Computing 
and Applications, 36(11), 5695–5714.
Sharma, R., Kamble, S. S., Gunasekaran, A., Kumar, V., & Kumar, A. (2020). A systematic litera-
ture review on machine learning applications for sustainable agriculture supply chain perfor-
mance. Computers & Operations Research, 119, 104926.
Singh, A., & Gaurav, K. (2023). Deep learning and data fusion to estimate surface soil moisture 
from multi-sensor satellite images. Scientific Reports, 13(1), 2251.
Somkunwar, R., Gupta, A. K., Anand, A., Gawali, G., Hiralkar, A., & Shinde, D. (2024, April). 
CNN-based soil image analysis for enhanced crop prediction in smart agriculture. In 2024 MIT 
art, design and technology school of computing international conference (MITADTSoCiCon) 
(pp. 1–5). IEEE.
Sun, Z., Wang, G., Li, P., Wang, H., Zhang, M., & Liang, X. (2024). An improved random forest 
based on the classification accuracy and correlation measurement of decision trees. Expert 
Systems with Applications, 237, 121549.
Thakur, R., Bhanarkar, P., & Thakur, U. P. (2024). Unsupervised/supervised algorithms for mul-
timedia data in smart agriculture. In Supervised and Unsupervised Data Engineering for 
Multimedia Data (pp. 111–132). Wiley.
Tripathi, P., Kumar, N., Rai, M., Shukla, P. K., & Verma, K. N. (2023). Applications of machine 
learning in agriculture. In Smart Village infrastructure and sustainable rural communities 
(pp. 99–118). IGI Global.
ur Rahman, Z., Asaari, M. S. M., Ibrahim, H., Abidin, I. S. Z., & Ishak, M. K. (2024). Generative 
adversarial networks (GANs) for image augmentation in farming: A review. IEEE Access., 12, 
179912–179943.
Veeragandham, S., & Santhi, H. (2020). A review on the role of machine learning in agriculture. 
Scalable Computing: Practice and Experience, 21(4), 583–589.
Wu, J., Olesnikova, A., Song, C. H., & Lee, W. D. (2009, January). The development and applica-
tion of decision tree for agriculture data. In 2009 second international symposium on intelligent 
information technology and security informatics (pp. 16–20). IEEE.
Yadav, N., Alfayeed, S. M., & Wadhawan, A. (2020). Machine learning in agriculture: Techniques 
and applications. International Journal of Engineering Applied Sciences and Technology, 5(7), 
118–122.
Zhang, X., Cui, J., Liu, H., Han, Y., Ai, H., Dong, C., Zhang, J., & Chu, Y. (2023). Weed identi-
fication in soybean seedling stage based on optimized faster R-CNN algorithm. Agriculture, 
13(1), 175.
Zhang, Z., Chen, X., Wang, C., Wang, R., Song, W., & Nie, F. (2025). Structured multi-view 
k-means clustering. Pattern Recognition, 160, 111113.
Zhong, J., & Lai, Q. (2024, May). Smart agriculture system based on internet of things using 
kernel K-means with support vector machine. In 2024 second international conference on data 
science and information system (ICDSIS) (pp. 1–4). IEEE.
11  Machine Learning Applications in Modern Agriculture: Advancing Precision…
