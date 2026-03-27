# Chapter 10: Smart Farming- Trends, Innovation and Challenges

*Source: AI & Data Sciences for PA, pages 216-236*

211
© The Author(s), under exclusive license to Springer Nature Switzerland AG 2026
S. Fiaz et al. (eds.), Artificial Intelligence and Data Sciences for Precision 
Agriculture, https://doi.org/10.1007/978-3-032-12770-9_10
Chapter 10
Smart Farming- Trends, Innovation 
and Challenges
Dunna Devi Sri, Podupuganti Saikumar, Jwala Pranati, C. V. Sameer Kumar, 
and Ira Sharma
Abstract  The challenge to feed billions with limited resources has greatly shifted 
agriculture from being labour-intensive to technology and data driven mode. This 
forms the idea of smart farming which combines novel techniques such as Internet 
of Things (IoT), sensors, drones, robotics, block chain technology and big data ana-
lytics into agriculture. This smart farming involves recent trends including data 
driven farming using sensors and GPS based analytics, improving prediction effi-
ciencies for productivity using artificial intelligence (AI) and machine learning, 
automating machinery for minimising labour-dependence and post-harvest losses, 
blockchains to improve traceability in support to conventional farming. The real-­
time big data availability is offering better monitoring and mapping of soil health, 
weather parameters, crop cover, abiotic and biotic stresses, nutrient parameters and 
post-harvest losses, thus improving decision-making ability of farmers, researchers 
D. D. Sri 
International Crop Research Institute for the Semi-arid tropics (ICRISAT),  
Hyderabad, Telangana, India 
Odisha University of Agriculture and Technology, Bhubaneswar, Odisha, India 
P. Saikumar 
International Crop Research Institute for the Semi-arid tropics (ICRISAT),  
Hyderabad, Telangana, India 
School of agricultural sciences, Malla Reddy University, Hyderabad, Telangana, India 
J. Pranati 
International Crop Research Institute for the Semi-arid tropics (ICRISAT),  
Hyderabad, Telangana, India 
C. V. S. Kumar 
Professor Jayashankar Telangana Agricultural University (PJTAU),  
Hyderabad, Telangana, India 
I. Sharma (*) 
International Crop Research Institute for the Semi-arid tropics (ICRISAT),  
Hyderabad, Telangana, India 
Chaudhary Sarwan Kumar Himachal Pradesh Krishi Vishvavidyalaya,  
Palampur, Himachal Pradesh, India


---

212
and policy makers. Enabling these practices is set with various hurdles at every 
stakeholder’s end, but it drives towards resource-efficient farming to handle the cur-
rent climate change and food security.
Keywords  Smart farming · IoT · Sensors · AI · ML · Big data · Food security
10.1  Introduction
The whole evolution process over tens of thousands of years had resulted in people 
progressing from hunting and gathering to becoming cultivators. This has indeed 
established agriculture as one of the most important and oldest sectors in the global 
economy. Agriculture development is a key strategy for the eradication of extreme 
poverty and feeding the worldwide population which is expected to reach ten billion 
by 2050 (Lutz & Kc, 2010; O’Sullivan, 2023). Crop production needs to be boosted 
in the coming years, in order to satisfy the increasing global demand for food while 
effectively utilising the limited amount of arable land (Hunter et  al., 2017; 
Hemathilake & Gunathilake, 2022). However, studies have proven that climate 
change made it more difficult to achieve higher crop yields via, rising average tem-
peratures and an increased incidences of extreme weather events (Mohammadi 
et al., 2023; Fei et al., 2023). As a result, there is a need for innovative agricultural 
strategies like mechanization and data driven agriculture that can address these 
challenges while ensuring food security amidst its rising demand.
While data formed the cornerstone of present-day agriculture, artificial intelli-
gence (AI) turns to be a precise, easy and economical way of handling big data. AI 
is a set of technologies that allow computers to perform a wide range of advanced 
tasks, starting with the ability to see, understand, and translate spoken and written 
language, analyse data, make recommendations, and so much more. The concept of 
smart farming or data driven farming arising in this context is converging the inno-
vative tools of AI into conventional model of farming. It is a precision agriculture 
that integrates advanced technologies such as the internet of things (IoT), big data, 
remote sensing, and robotics into agriculture (Sharma & Shivandu, 2024). It involves 
real-time monitoring, automation, and decision-making to enhance agricultural pro-
duction and productivity. Farmers can make data-driven decisions, optimizing 
resources and minimising the impact of the environment.
Adopting smart farming has witnessed rapid growth under prevailing conditions 
that require adaptive and efficient farming techniques, reducing the cost through 
technological advancements. Many government policies and subsidies promote sus-
tainable and digital agriculture. The recent trends in global smart farming market 
are showing substantial growth. It is estimated to increase to 117.20 billion dollars 
by 2034, with a Compound Annual Growth Rate (CAGR) of 19.09% over the fore-
cast period (BIS research, 2025). The Asia-Pacific region, particularly India and 
China, is adopting smart farming rapidly driven by the expansion of agri-tech start-
ups and government initiatives (Galvez, 2022).
D. D. Sri et al.


---

213
Artificial Intelligence (AI) that includes machine learning, deep learning, and 
natural language processing has come up as a revolutionary technology, to execute 
intricate tasks conventionally dependent on human intelligence and is now playing 
a central role in promoting precision agriculture (Sharma et al., 2020; Gardezi et al., 
2024). Precision farming is a data-based application of AI that utilizes sensors, 
drones, GPS guiding systems, satellite pictures (to track crop health, soil status, 
weather conditions) and machine learning algorithms to study variability within the 
designated crop lands (Linaza et al., 2021). This method allows farmers to accu-
rately measure changes in soil compositions, crop health, moisture content, weather 
changes, soil water availability so that they can make decisions on the application of 
different inputs. It aims to increase global food production by efficient utilization of 
inputs like fertilizers, pesticides, and water through real-time data gathering and 
analysis, thus improving crop yield, resource efficiency, and environmental sustain-
ability while enhancing yields (Gawande et al., 2023). The integration of machine 
learning algorithms with intelligence vision technology has enabled machinery and 
drones to perform complex tasks such as planting, spraying, and harvesting with 
high precision (Shaikh et al., 2022). Nowadays, AI systems combined with machine 
learning have been employed to analyse large datasets from diverse sources (satel-
lite imagery and sensor data) to predict crop health, detect disease and pest out-
breaks, identify potential abiotic threats and estimate yield using image recognition 
and predictive modelling techniques (Yamaç et al., 2022; Hu et al., 2023). This 
chapter covers the recent advancements of AI with its wide range of applications, 
challenges and future prospects in precision agriculture.
10.2  Current Need for Shift to Tech and Data Driven 
Agriculture to Attain Food Insecurity
A sustainable agri-food system is central to food production to satisfy present needs 
with concerns regarding the environment, society, and economy balanced in agri-
culture. Data science within sustainable agriculture forms the vital solution in this 
concern. It has been proven that investment in data-driven agriculture enhances 
agricultural output and productivity while at the same time mitigating the effects of 
climate change and encourages efficient use of resources. Information on soil mois-
ture and nutrient levels will enable farmers for regulated resource use, thus reducing 
losses and increasing crop output. This analytical capability allows for early inter-
ventions, thereby minimizing crop losses and enhancing overall production and pro-
ductivity. Additionally, AI driven autonomous machines and robotic systems play a 
significant role in operations such as transplanting, harvesting, and weeding, which 
helps reduce labour costs and improve operational efficiency (Son et al., 2024a; 
Wakchaure et al., 2023). It creates the possibility of predictions for abiotic and 
biotic stresses, real-time analytics of cropping systems, track food products from 
farm to fork, improving traceability, transparency, and accountability. Smallholder 
10  Smart Farming- Trends, Innovation and Challenges


---

214
farmers are further empowered with information and innovation by predicting crop 
yield, optimising inputs, and producing healthier crops.
10.3  Core Components of Smart Farming Include
	1.	 IoT and Sensor Technologies: These technologies are designed to acquire a 
real time monitoring data, which helps in interpreting them to know about the 
different parameters such as soil moisture, soil health, water contents, pH levels, 
nutrient levels, temperature, crop quality, and crop production (Burton et al., 
2020). With this accurate and timely information, IoT and sensor technologies 
enable a better decision-making and management practices in agriculture.
	2.	 Drones and Satellites: These are the bases of transforming to modern agricul-
ture by providing high-resolution imagery, real-time monitoring, and data-driven 
insights to improve efficiency, productivity, and sustainability. It is used for crop 
monitoring, health assessment, aerial imaging for 3D mapping of soil, crop and 
topography, yield prediction, biotic stress forecasting, remote monitoring of 
large farmlands, soil analysis, weather predictions, optimize irrigation, fertiliza-
tion, and pesticide use are its prime utilities (Inoue, 2020; Hassan et al., 2022).
	3.	 Big Data Analytics: Involves the collection, processing and analysis of large 
datasets from various sources such as farmers and agribusinesses to improve 
farming practices and outcomes. It provides insights on climate and weather 
analysis, soil health, crop cycles, resource optimizations, livestock management, 
supply chain and market analysis, sustainable farming, and impact on environ-
ment (Rao, 2017).
	4.	 Automation and Robotics: It revolutionizes agriculture by increasing effi-
ciency, reducing labour dependency, and improving precision in various farming 
operations. These includes implements like robotic seeder, automated planters, 
robotic weeders, robotic sprayers, greenhouse automation, self-driving tractors, 
robotic harvesters, AI- powered crop monitoring, and automated sensor-based 
irrigation for increased efficiency (Onteddu et al., 2025).
	5.	 Blockchain technology: Increases the transparency, reduces fraud, improving 
supply chain management, and ensuring food safety. It allows for a tamper-­
proof, secure, and decentralized system of recording and monitoring agricultural 
transactions, thereby building trust among farmers, suppliers, distributors, and 
consumers. Ensures supply chain transparency and traceability, automated trans-
actions, food safety and quality control, fair pricing, farmer empowerment, and 
Agricultural financing (Oriekhoe et al., 2024) (Fig. 10.1).
D. D. Sri et al.


---

215
Fig. 10.1  Technological innovations in modern agriculture
10.4  Trends in Smart Farming
10.4.1  Smart Tools to Screen for Biotic Tolerance
Agricultural diseases and pests are causing substantial decline in world crop pro-
duction every year. The excessive utilisation of pesticides as well as fungicides to 
manage various diseases and pest infestation leads to some serious problems. Smart 
agriculture provides a promising solution by allowing farmers to use AI along with 
advanced information and communication technology to efficiently manage harm-
ful diseases and insect pests (Tables 10.1 and 10.2).
10.4.2  Smart Tools to Screen for Abiotic Tolerance
Traditional methods for phenotyping were effort intensive so with the advancement 
in technology in recent years led to the introduction of high throughput phenotyping 
(HTP) that unlocked new ways for non-destructive field-based phenotyping. Ground 
and aerial HTP platforms equipped with multiple sensors are collectively being 
utilised in agriculture to measure rapidly and accurately, multiple traits of plants at 
different growth stages. Unmanned aerial vehicles (UAVs) and ground robots 
equipped with multiple sensors can capture near real-time pictures of the entire 
experimental plot multiple times a day, or throughout the entire season of the crop 
from germination to maturity, resulting in massive amounts of data for analysis and 
storage (Singh et al., 2016) (Table 10.3).
10  Smart Farming- Trends, Innovation and Challenges


---

216
Table 10.1  Use of artificial intelligence in disease detection
Crop
Trait
Tool
References
Citrus
Scab, Melanose, 
Black spot, Citrus 
canker, Anthracnose
Optimal Weighted Segmentation Agorithm and 
feature extraction was utilised to detect as well as 
classify various citrus diseases.
Sharif et al. 
(2018)
Rice
Blast
Back Propagation Neural Network combined 
Principal Component Analysis was used to 
increase the accuracy for rice blast recognition as 
compared to previously trained AI models.
Xiao et al. 
(2018)
Rice
Bacterial blight, 
Sheath blight and 
blast
FCM-KM and Faster R-CNN fusion was utilised 
to for rapid identification of rice diseases with the 
help of rice disease images.
Zhou et al. 
(2019)
Rice
Blast
Highly sensitive EM285CL EMCCD camera, a 
stand-mounted ImSpector V10E imager was used 
to classify rice leaf blast severity at multiple 
growth stage by calculating spectral reflectance 
ratio (SRR) as well as selection of sensitive wave 
bands by successive projections algorithm (SPA) 
which was collectively utilised to train a Support 
Vector Machine (SVM) model.
Zhang et al. 
(2022)
Cotton
Verticillium Wilt
Comprehensive time-series UAV hyperspectral 
imaging (400–995 nm) was used to extract image 
data while various feature selection methods were 
also being applied to select sensitive spectral 
features for cotton wilt and a Support Vector 
Machine (SVM) model was trained for severe 
assessment of verticillium wilt.
Li et al. 
(2024)
Potato
Common scab, Pink 
rot, Black scurf, 
Black leg
A database of 5000 images and convolution 
neural network (CNN) was used to identify and 
classify 4 different diseases of potato and a 
healthy potato crop with an accuracy rate of 
100%.
Arshaghi 
et al. (2023)
Onions
Purple blotch
Convolution neural network (CNN) (InceptionV3) 
was utilised for image classification of purple 
blotch disease
Zaki et al. 
(2021)
Tomato Late blight, brown 
rot, gray leaf mold 
and leaf spot
Deep learning model TomatoDet was developed 
with the help of feature extraction module, 
Swin-DDETR, Meta-ACON and bidirectional 
weighted feature pyramid network was used to 
classify and identify 4 tomato diseases.
Wang and 
Liu (2024)
Maize
Anthracnose leaf 
blight, Eye Spot, 
Gibberella stalk rot, 
Northern corn leaf 
spot and Southern 
rust
A novel Deep CNN model named NPNet-19 is 
used to classify 6 different diseases of maize.
Nagaraju 
and Chawla 
(2023)
D. D. Sri et al.


---

217
Table 10.2  Use of artificial intelligence in pest detection
Crop
Trait
Tool
References
Rice
Stem 
borer
Image-based Convolutional neural network (CNN) was 
used as a detection system of stem borer.
Saufi (2024)
Soybean
Bean bug
(UGV) GoPro CAM was used to provide unmanned 
surveillance image produced by it was utilised by a deep 
learning technology (MRCNN, YOLOv3, Detectron2)-
based models for detection and forecasting of bean bug 
incidence.
Park et al. 
(2023)
Banana
Banana 
corn 
weevil
Retrained 3 different convolutional neural network (CNN) 
via transfer learning approach to accurately detect pest 
infestation in the crop.
Selvaraj 
et al. (2019)
Maize
Army 
worm
7000 images were used to construct a convolutional neural 
network (CNN) to detect armyworm infestation in maize 
crop.
Haq et al. 
(2023)
Sorghum Aphids
A collection of 1190 images was used to train 3 deep 
learning models of YOLOv5 family (YOLOv5n, 
YOLOv5s, and YOLOv5m) to quantify aphid density for 
effective management of pest infestation.
Grijalva 
et al. (2023)
10.4.3  Smart Tools for Developing Nutrient Rich Foods
Methodologies used for nutrient screening were soil analysis, plant tissue analysis 
or combined methods which are ultimately costly and time consuming. Nowadays, 
diagnosis of plant nutrient deficiency can be done using deep learning and related 
intelligent methods which can automatedly detect and classify nutrient deficiencies 
using computer vision and different AI models (Bera et al., 2024) (Tables 10.4).
10.4.4  Smart Tools in Mapping and Modelling
The intelligent mapping and modelling processes exploit AI, Geographic informa-
tion system (GIS), and big data for improved accuracy, automation, and predictabil-
ity analysis. They use remote sensing, digital twins, and machine learning for a 
better urban planning, environmental, and industrial scope. Cloud computing and 
real-time analytics make it even more convenient and scalable (Table 10.5).
10.4.5  Smart Tools for Weather Forecasting
Smart weather forecasting tools use AI, machine learning, and big data analytical 
tools to improve forecast accuracy. Such tools integrate satellite imagery, sensors 
from the IoT, and numerical weather prediction models to provide real-time updates 
and forecasts of imminent weather risks. Using big data, advanced algorithms 
10  Smart Farming- Trends, Innovation and Challenges


---

218
Table 10.3  Use of artificial intelligence in abiotic stress screening and detection
Crop
Trait
Methodology
References
Chinese 
cabbage
Heat, cold, 
salinity, and 
drought
Extreme gradient boosting (XGB), support vector 
machine (SVM), random forest (RF), adaptive 
boosting (ADB), bagging (BAG), and gradient 
boosting decision trees (GBDT) for predicting 
abiotic stress responsive genes
You et al. 
(2025)
Transgenic 
maize 
hybrids
Drought
DJI Mavic 3 M UAV (drone) with 2 sensors 
red–green–blue (RGB) and multispectral, 8 
machine learning models used for phenomic 
prediction for various vegetative traits and grain 
yield in cost effective and reliable manner.
Pereira et al. 
(2025)
Wheat
Salinity
Artificial neural network (ANN), multilayer 
perceptron model and multiple linear regression 
(MLR) models was used to predict 18 yield and 
yield attributing traits to identify salinity tolerant 
lines
Gholizadeh 
et al. (2025)
Peanut
Salt-alkali
Deep learning network (BO-MFFNet), Bayes 
optimization (BO) algorithm, Gaussian process 
regression model was used to identify salt-alkali 
tolerant peanut lines
Zhang et al. 
(2025)
Wild rocket
Water 
deficiency 
and salinity
Hyperspectral imaging, Artificial neural network 
(ANN), deep learning MATLAB toolbox was 
utilised to discriminate abiotic stresses (Water 
deficiency and salinity) and biotic stresses 
(Fusarium wilting and Rhizoctonia rotting) by 
imaging-based classification models
Navarro 
et al. (2022)
Poaceae 
family
Cold, 
drought, heat 
and salinity
Activation function, Gaussian Error Linear Unit 
with Sigmoid (SIELU) which was implemented in 
the development of a Deep Learning (DL) model 
for classification of unknown abiotic stress protein 
sequences
Ahmed et al. 
(2023)
Wheat
Heat
Junior PAM and generalized regression neural 
network (GRNN) model were utilised for screening 
of heat tolerant wheat genotypes
Kumar et al. 
(2024)
identify patterns with the sole aim of improving the quality of long-term forecasts 
and climate projections. Such technologies as AI-driven weather applications, 
together with automated weather stations, help several industries like agriculture, 
aviation, and emergency relief services make sound decisions (Table 10.6).
10.4.6  Smart Tools for Crop Modelling
Smart tools for crop modelling leverage AI, remote sensing, and big data in predic-
tion of growth, yield, and resilience. They optimize resource use, minimize climate 
risk, and foster precision agriculture for sustainable farming (Table 10.7).
D. D. Sri et al.


---

219
Table 10.4  Use of artificial intelligence in nutrient screening
Crop
Trait
Methodology
References
Tomato
Nitrogen, 
potassium and 
phosphorus
Convolutional neural network (CNN) 
and artificial hydrocarbon network 
(AHN) were used to estimate low 
nutrient content in tomato utilising an 
image of the tomato leaves
Ponce et al. 
(2021)
Citrus
Phosphorus, sulfur, 
potassium, zinc, 
magnesium, 
calcium, iron, 
manganese, copper 
and boron
Unmanned aerial vehicle (UAV) 
multispectral imagery coupled with 
gradient boosting regression tree was 
used to generate nutrient map
Costa et al. 
(2022)
Sugarbeet
Nitrogen, 
potassium and 
phosphorus
RBG imaging along with CNN 
architectures AlexNet, VGG, ResNet, 
DenseNet and SqueezeNet was used to 
diagnose nutrient deficiency
Yi et al. 
(2020)
Wheat
Nitrogen
Support Vector Regression (SVR), 
Random Forest (RF), k-nearest 
neighbours (kNN), Multilayer 
Perceptron (MLP) and Gradient 
Boosting Regression (GBR) and 
partial least square regression (PLSR) 
were utilised to extract nitrogen 
related data from Hyperspectral data. 
eXplainable Artifcial Intelligence 
(XAI) tool was also used to offer the 
local and global explanations of the 
model decisions
Singh et al. 
(2022)
Sugarcane, 
potatoes, tomatoes, 
cauliflowers, 
mustard, ragi, 
soybeans, bananas, 
oil seeds, onions, 
ginger, etc.
Nitrogen, 
potassium and 
phosphorus
Sensory system with different sensors 
(soil temperature sensor, soil moisture 
sensor, water level indicator, pH 
sensor, GPS sensor, colour sensor and 
Arduino UNO board) and multi-class 
support vector machine were utilised 
to develop IoTSNA-CR model to 
classify soil and provide proper 
dosage of NPK to the farmers
Senapaty 
et al. (2023)
Lettuce
Nitrogen, 
potassium and 
phosphorus
Integration of deep convolutional 
neural networks (DCNNs) and color 
imaging was used in diagnosis of the 
nutrient status of lettuce grown in 
aquaponics.
Taha et al. 
(2022)
Rice
Nitrogen, 
potassium and 
phosphorus
Deep Ensemble Convolutional Neural 
Network (DECNN) model was 
developed to diagnose nutrient 
deficiency
Talukder 
and Sarkar 
(2023)
(continued)
10  Smart Farming- Trends, Innovation and Challenges


---

220
Table 10.4  (continued)
Crop
Trait
Methodology
References
Peanut
Protein
Multivariate regression software 
(Unscrambler, v. 9.7, Camo, Oslo, 
Norway), partial least squares (PLS) 
coupled with Near-infrared 
spectroscopy (NIRS) was utilised to 
determine protein and amino acid 
content
Wang et al. 
(2013)
Sorghum
Starch
NIR spectroscopy was used for 
identification of sorghum germplasm 
with specific starch quality traits for 
future hybrid development for various 
end uses.
Peiris et al. 
(2021)
Cassava
Starch
Pocket-sized SCiO™ molecular 
sensor (SCiO) (740–1070 nm) was 
utilised to determine to estimate starch 
content in freshly ground cassava 
roots
Nkouaya 
Mbanjo 
et al. (2022)
Tartary Buckwheat
Starch
Near-infrared spectroscopy (NIRS) in 
combination with chemometrics
Zhu et al. 
(2024)
Maize
Crude protein, 
starch and oil 
content
Near Infrared Reflectance 
Spectroscopy (NIRS) and Partial least 
square regression (PLSR)
Jiang et al. 
(2007)
Wheat
Starch
Near Infrared Reflectance 
Spectroscopy (NIRS) and PLSR
Dowell 
et al. (2006)
Rice
Starch flavor 
compound
GC–MS and Badh2 genotyping in 
integration with NIRS data was 
applied to identify fragrant rice
Xie et al. 
(2024)
Peanut
Protein
NIRS in combination with RF-PLS 
was used for estimation of free amino 
acid and protein content
Haruna 
et al. (2022)
Barley
Bound Phenols and 
Anthocyanin
Regressions of modified partial least 
squares (MPLS) in integration with 
NIRS
Albanell 
et al. (2021)
Barley
Starch and amylose
Near Infrared Reflectance 
Spectroscopy (NIRS) and (PLSR)
Ping et al. 
(2013)
Pea
Protein
Near Infrared Reflectance 
Spectroscopy (NIRS) and (PLSR) 
aided in estimating protein 
concentration in different genotypes 
for further breeding purposes
Daba et al. 
(2022)
Brassica spp.
Protein and oil 
content
Near Infrared Reflectance 
Spectroscopy (NIRS) and (PLSR) was 
used for estimation of biochemical 
components in brassica species
Prem et al. 
(2016)
Soybean
Moisture, crude fat, 
and protein content
Near Infrared Reflectance 
Spectroscopy (NIRS) used for quality 
assessment
Zhu et al. 
(2018)
(continued)
D. D. Sri et al.


---

221
Table 10.4  (continued)
Crop
Trait
Methodology
References
Foxtail millet
Protein, total 
carbohydrates and 
crude fat
Interval partial squares (iPLS) and the 
successive projections algorithm 
(SPA) coupled with multiple linear 
regression (MLR) along with Near 
Infrared Reflectance Spectroscopy 
(NIRS)
Chen et al. 
(2013)
10.4.7  Smart Tools for Post-harvest Processing
Artificial intelligence (AI) has revolutionized the post-harvest processing by 
enhancing efficiency, reducing losses, and improving product quality (Table 10.8).
10.4.8  Challenges of AI in Agriculture
While AI in agriculture is providing multiple benefits, there exists challenges in 
maintaining the precision, data quality, privacy which are regulated by various fac-
tors from on-field management, human interventions, weather parameters and 
favourable policy. These factors define the scale up of the data driven agriculture of 
which some important challenges are discussed below:
10.4.9  Data Privacy
Privacy is the right of seclusion. Privacy holds an important place for a number of 
reasons i.e., it allows a person to take their own independent decisions and actions 
that doesn’t need to abide certain social norms. But in this era of digital economy, 
technological advancement like internet of things and AI relies on the collection of 
every data it can acquire and storing in cloud spaces. This data being available in 
online platforms is vulnerable for losing its privacy and authenticity (Bartneck 
et al., 2021). Thus, data privacy forms a major challenge in expanding the utility of 
modern AI tools.
10.4.10  Lack of Quality Data and Data Availability
Another challenge in the utilization of AI in agriculture lack of availability of qual-
ity data (Jha et al., 2019). Pre-requisite of AI systems is high-quality large datasets 
to program algorithms efficiently. Collecting agricultural data over large geographic 
10  Smart Farming- Trends, Innovation and Challenges


---

222
Table 10.5  Use of artificial intelligence in mapping and modelling
Crop
Trait
Methodology- tool
References
Cereals
Mapping of 
crops
Deep learning approach architecture for cereal 
crop mapping using a pixel-based image analysis: 
CerealNet
Alami 
Machichi et al. 
(2022)
Tea
Mapping of 
crops
High precision mapping using multi source remote 
sensing data and advanced deep learning models 
like U-Net, SE-UNet, and Swin-UNet were 
constructed and trained for the semantic 
segmentation of tea plantations.
Zhou et al. 
(2024)
Eucalyptus Spatial 
volume of 
wood
Multilayer perceptron Artificial neural networks 
were modelled for the spatial estimation of wood 
volumes in eucalyptus they worked with an 
accuracy of 93.32%.
Arteaga et al. 
(2021)
Rapeseed
Mapping of 
crops
Used these four techniques Random forest, Long 
Short-Term Memory Fully Convolutional Network 
(LSTM-FCN), InceptionTime, and Multi-layer 
Perceptron (MLP)- Sentiel-1 to create algorithms 
for Rapeseed fields mapping.
Maleki et al. 
(2023)
Rapeseed
Mapping of 
crops
Combined Social media data on the RFP fields, 
Sentinel-2 imagery, and deep learning algorithm to 
identify and produce maps of yellow-flowering 
rapeseed fields. The social media data is regarded 
as the reference data that is utilized to generate the 
spatial distribution of the RFP and selecct 
temporal setninel-2 imagery
Liu et al. 
(2024)
Soybean
Mapping of 
crops
This was an approach for mapping soybean by 
combining object-based analysis with machine 
learning based classification using Temporal 
Sentinel-1 SAR (S-1) and Sentinel-2 optical (S-2) 
data. They showed an overall accuracy of 92.50%, 
91.08% and 90.10%
Kumari et al. 
(2022)
All
Water 
resource 
management
Precise agricultural water demand forecasting and 
management ws done more precisely using a novel 
deep learning framework which integrates remote 
sensing with the UNet-ConvLSTM (UCL) model 
that forms a nexus of spatial and temporal 
features.
Ye et al. 
(2024)
All
Water table 
depth
Forecasting of the water table depth using Long 
Short-Term Memory (LSTM) based model was 
developed in this study using 14 years of data that 
was separated into two datasets one is training, 
and the other one is validation set.
Zhang et al. 
(2018)
All
Disaster 
forecasting
AI and ML applications in natural disaster 
prediction using Scientometric method that uses 
web of science core collection served as primary 
data spanning of 20 years.
Kappi and 
Mallikarjuna 
(2024)
All
Disaster 
prediction
Full adoption of AI in Disaster Risk Management 
(DRM)
Baltazar et al. 
(2024)
D. D. Sri et al.


---

223
Table 10.6  Use of artificial intelligence in weather forecasting
Crop
Trait
Methodology- tool
References
All
Smart Weather 
management
They developed a platform that gives a forecast of 
univariate weather time series, performs an advanced 
analysis and visualization, uses ML that estimates 
important climatic parameters using XGBoost model- 
MongoDB NoSQL
Hachimi 
et al. (2023)
All
Smart weather 
management
They combined AI-based weather broadcasts with a ML 
smart agricultural management Recurrent Neural 
Network (RNN) to predict weather conditions and their 
sequential transformation.
Devi et al. 
(2024)
Maize Weather 
forecasting
Combined AI and IoT system that analyse, manage and 
schedule irrigation and fertigation. Sensors and Fuzzy 
Interference System (FIS) to predict rainfall rate.
Pierre et al. 
(2023)
Table 10.7  Use of artificial intelligence in crop modelling
Crop
Trait
Methodology- tool
References
Rice
Yield estimates
Combines remote sensing with AI for predicting 
yield estimates and crop management. Crop yield 
modelling thrrough assimilating satellite derived 
Leaf Area Index into a crop growth model using 
the AI Particle swarn optimization algorithm.
Son et al. 
(2024b)
Legumes Yield prediction
Using big datasets to predict yields accurately in 
the context of climate change by utilizing 
advanced ML techniques such as XGBoost
Na and Na 
(2024)
Maize
Evapotranspiration They used two models such as Support vector 
machine and Artificial neural network optimized 
by Genetic algorithm to predict the actual crop 
evapotranspiration in rainfed maize field under 
non-mulching and partial plastic film mulching.
Tang et al. 
(2018)
All
Genomic Selection In this they have used phenotype-based selection 
followed by predictive breeding using statistical 
models for quantitative traits. This led to an 
innovation Smart breeding scheme called 
Integrated Genomic-Enviromic Prediction(iGEP)
Xu et al. 
(2022)
Soybean
Genomic 
Prediction
They developed Soybean Deep Neural Genomic 
Prediction (SoyDNGP), a Convolutional Neural 
Network (CNN) that offers a significant trait 
predictions.
Feng et al. 
(2024)
areas and seasons is difficult and expensive. Soil conditions, weather, crop genetics, 
and management practices are some factors responsible for highly variable and 
inconsistent data as agricultural production involves a complex natural system 
(Matthews et al., 2002). Though precision agriculture techniques enable farmers to 
gather data in high resolution on various factors, but the data is still considered as 
inadequate (Khanal et al., 2020). Negligence in recording/linking some vital infor-
mation with the AI sensor (i.e., watering schedules, fertilizer applications, pest pres-
sure and weather conditions) can lead to low quality interpretations. The reduction 
10  Smart Farming- Trends, Innovation and Challenges


---

224
Table 10.8  Use of artificial intelligence in post-harvest screening
Crop
Trait
Methodology
References
Proso millet
Seed 
classification
Near Infrared Reflectance Spectroscopy 
(NIRS) coupled with SVM (support vector 
machine), RF (Random Forest), kNN 
(k-Nearest Neighbors), linear discriminant 
analysis (LDA) was used for seed 
classification and detection
Ekramirad 
et al. (2024)
Pearl millet 
and Maize
Seed 
classification 
and quality 
testing
Deep learning-based system ‘Mixed Cropping 
Seed Classifier and Quality Tester 
(MCSCQT)’ aids in discrimination of healthy 
and diseased seeds
Kundu et al. 
(2021)
Finger millet
Safe storage 
duration
Artificial neural network and support vector 
regression models was used to establish safe 
storage guideline for a long-term preservation 
of seeds
Joshi and 
Rao (2024)
Wheat
Seed 
classification
Convolution Neural Network to develop an 
image-based seed classification system
Shedole et al. 
(2022)
Brassicaceae
Seed quality
Mobile X-ray diagnostic device PRDU-02 in 
integration with software “VideoTesT-­
Morphology 5.2 was utilised for assessment of 
sowing quality of seeds
Musaev et al. 
(2021)
Soybean
Seed storage
Artificial Neural Networks, decision tree 
algorithms REPTree and M5P, Random 
Forest, and Linear Regression was used to 
estimate the seed quality in association with 
input variables i.e., temperature and storage
da Silva 
André et al. 
(2022)
Soybean
Drying and seed 
storage
Dryer-silos with monitoring environmental 
and intergranular variables aided by Artificial 
Neural Network (ANN) to manage post-­
harvest losses as well as to enhance grain 
conversion rate
Lima et al. 
(2024)
in data quality is mostly due to variability in agricultural practices. For example, if 
farmers use different preventive measures for the same disease, it reduces the con-
sistency of data across farms. Shared common concepts is a pre-requisite to suc-
cessfully align and integrate multiple datasets, (Kumar et  al., 2021). Obtaining 
adequate and precise data from sensor is vital for programming modelling and pre-
diction (Zhang et al., 2021).
10.4.11  Policy and Social Aspects
Utilisation of AI in agriculture has some policy setbacks and might impact both 
farmers and agri-tech companies (Dhillon & Moncur, 2023). Lack of clarity in rules 
and regulations related to AI make agricultural stakeholders hesitant to accept AI 
technologies (privacy, security, and ethical concerns). This leads towards a decline 
D. D. Sri et al.


---

225
in technology adoption due to concerns in terms of responsible data handling 
(Mohammed & Tejay, 2017). Additionally, there is no standard certification and 
testing procedure yet in many agricultural AI-based tools.
Incorporation of AI in agriculture have substantial social hinderance (Cubric, 
2020). The acceptance of AI is a topic of concern in the field of agriculture as agri-
cultural workers and farmers have lack of trust and familiarity with this technology. 
These exists debate on AI tools leading to unemployment in various sub sectors of 
agriculture like farm labourers, food processing workers and equipment operators 
(Lassoued et al., 2021). Lack of digital literacy as well as its accessibility among the 
agricultural workers is also one of the major concerns in the emerging era of AI 
(Soma & Nuckchady, 2021).
10.4.12  Optimising the Use for Small-Farm Holders
One of the major setbacks for the adoption of AI by small farm holder in developing 
countries is the incurring costs of AI related software, hardware and infrastructure. 
Other than costs, lack of internet connectivity, availability of technology, and 
absence of technical support also limits access in remote areas. Nowadays, current 
AI applications depend on big data analytics and cloud computing which requires 
uninterrupted internet connectivity. Even though when infrastructure is made avail-
able to the farmers their lack of basic technological skill and inputs can be a major 
concern (Dhillon & Moncur, 2023). Since most of the agricultural AI is developed 
using data driven from large industrial farms, it risks excluding smaller farmers with 
fewer resources (Sparrow et al., 2021).
10.5  Conclusion and Future Prospects
The integration of AI in farming represents a revolutionary shift towards sustainable 
and data-driven agriculture. This chapter has discussed how intelligent farming 
technologies like AI, IoT, remote sensing, big data analytics, robotics, and block-
chain are transforming the agricultural sector. From precise nutrient management 
and pest surveillance to sophisticated crop modelling and weather forecasting, these 
technologies improve efficiency, minimize resource reliance, and provide real-time 
information essential for decision making. Although there is enormous potential, a 
number of issues such as data privacy, unavailability of quality data, insufficient 
infrastructure, and policy considerations are major barriers to its adoption. 
Additionally, small farm holders of developing regions have limitations in accessing 
and using AI technologies. The smart farming future rests in providing easy access 
to AI technologies by developing low-cost, user-friendly, and locally compatible 
solutions. Interdisciplinary collaborations among crop researchers, engineers, data 
scientists, policymakers, and farmers are needed to ensure ethical AI deployment. 
10  Smart Farming- Trends, Innovation and Challenges


---

226
The development of inclusive datasets increased digital literacy, and modified gov-
ernment incentives can even further close current gaps. As climate change intensi-
fies and food security being a larger issue, the acceptance of AI-based agriculture is 
not only a technological progression but also a strategic necessity to create a resil-
ient, equitable, and efficient agri-food system.
References
Ahmed, B., Haque, M. A., Iquebal, M. A., Jaiswal, S., Angadi, U. B., Kumar, D., & Rai, A. (2023). 
DeepAProt: Deep learning based abiotic stress protein sequence classification and identifica-
tion tool in cereals. Frontiers in Plant Science, 13, 1008756.
Alami Machichi, M., El Mansouri, L., Imani, Y., Bourja, O., Hadria, R., Lahlou, O., Benmansour, 
S., Zennayi, Y., & Bourzeix, F. (2022). CerealNet: A hybrid deep learning architecture for 
cereal crop mapping using sentinel-2 time-series. Informatics, 9(4), 96. MDPI.
Albanell, E., Martínez, M., De Marchi, M., & Manuelian, C. L. (2021). Prediction of bioactive 
compounds in barley by near-infrared reflectance spectroscopy (NIRS). Journal of Food 
Composition and Analysis, 97, 103763.
Arshaghi, A., Ashourian, M., & Ghabeli, L. (2023). Potato diseases detection and classification 
using deep learning methods. Multimedia Tools and Applications, 82(4), 5725–5742.
Arteaga, A. J. M., Thiersch, M. F. B. M., Valente, R. O. A., Bernardi, L. K., Vasconcelos, S. L., & 
Thiersch, C. R. (2021). Volumetric spatiality of wood in forests with artificial neural networks 
based on satellite imagery. Trends in Horticulture, 4(1), 29–37.
Baltazar, R., Florencio, B., Vicente, A., & Belizario, P. (2024). The role of artificial intelligence in 
disaster prediction, mitigation, and response in The Philippines: Challenges and opportunities. 
International Journal of Artificial Intelligence, 11(1), 37–51.
Bartneck, C., Lütge, C., Wagner, A., Welsh, S., Bartneck, C., Lütge, C., Wagner, A., & Welsh, 
S. (2021). Privacy issues of AI. In An introduction to ethics in robotics and AI (pp. 61–70).
Bera, A., Bhattacharjee, D., & Krejcar, O. (2024). PND-Net: Plant nutrition deficiency and disease 
classification using graph convolutional network. Scientific Reports, 14(1), 15537.
Burton, L., Jayachandran, K., & Bhansali, S. (2020). The “Real-Time” revolution for in situ soil 
nutrient sensing. Journal of the Electrochemical Society, 167(3), 037569.
Chen, J., Ren, X., Zhang, Q., Diao, X., & Shen, Q. (2013). Determination of protein, total carbohy-
drates and crude fat contents of foxtail millet using effective wavelengths in NIR spectroscopy. 
Journal of Cereal Science, 58(2), 241–247.
Costa, L., Kunwar, S., Ampatzidis, Y., & Albrecht, U. (2022). Determining leaf nutrient concentra-
tions in citrus trees using UAV imagery and machine learning. Precision Agriculture, 23, 1–22.
Cubric, M. (2020). Drivers, barriers and social considerations for AI adoption in business and 
management: A tertiary study. Technology in Society, 62, 101257.
da Silva André, G., Coradi, P. C., Teodoro, L. P. R., & Teodoro, P. E. (2022). Predicting the qual-
ity of soybean seeds stored in different environments and packaging using machine learning. 
Scientific Reports, 12(1), 8793.
Daba, S. D., Honigs, D., McGee, R. J., & Kiszonas, A. M. (2022). Prediction of protein concen-
tration in pea (Pisum sativum L.) using near-infrared spectroscopy (NIRS) systems. Foods, 
11(22), 3701.
Devi, T., Deepa, N., Gayathri, N., & Rakesh Kumar, S. (2024). AI-based weather forecasting 
system for smart agriculture system using a recurrent neural networks (RNN) algorithm. 
Sustainable Management of Electronic Waste, 97–112.
Dhillon, R., & Moncur, Q. (2023). Small-scale farming: A review of challenges and potential 
opportunities offered by technological advancements. Sustainability, 15(21), 15478.
D. D. Sri et al.


---

227
Dowell, F. E., Maghirang, E. B., Xie, F. E. N. G., Lookhart, G. L., Pierce, R. O., Seabourn, B. W., 
Bean, S. R., Wilson, J. D., & Chung, O. K. (2006). Predicting wheat quality characteristics and 
functionality using near-infrared spectroscopy. Cereal Chemistry, 83(5), 529–536.
Ekramirad, N., Doyle, L., Loeb, J., Santra, D., & Adedeji, A. A. (2024). Hyperspectral imaging and 
machine learning as a nondestructive method for proso millet seed detection and classification. 
Foods, 13(9), 1330.
Fei, C., Jägermeyr, J., McCarl, B., Contreras, E.  M., Mutter, C., Phillips, M., Ruane, A.  C., 
Sarofim, M. C., Schultz, P., & Vargo, A. (2023). Future climate change impacts on US agricul-
tural yields, production, and market. Anthropocene, 42, 100386.
Feng, W., Gao, P., & Wang, X. (2024). AI breeder: Genomic predictions for crop breeding. New 
Crops, 1, 100010.
Galvez, E. (2022). Scaling up inclusive innovations in agrifood chains in Asia and the Pacific. 
Food & Agriculture Org.
Gardezi, M., Joshi, B., Rizzo, D. M., Ryan, M., Prutzer, E., Brugler, S., & Dadkhah, A. (2024). 
Artificial intelligence in farming: Challenges and opportunities for building trust. Agronomy 
Journal, 116(3), 1217–1228.
Gawande, V., Saikanth, D. R. K., Sumithra, B. S., Aravind, S. A., Swamy, G. N., Chowdhury, M., 
& Singh, B. V. (2023). Potential of precision farming technologies for eco-friendly agriculture. 
International Journal of Plant & Soil Science, 35(19), 101–112.
Gholizadeh, A., Mehravi, S., Hanifei, M., & Akbarpour, O. (2025). Evaluation of salinity tolerance 
in wheat: A novel approach using artificial neural networks and rank sum-integrate selection 
index methods. Acta Physiologiae Plantarum, 47(1), 1–18.
Grijalva, I., Spiesman, B. J., & McCornack, B. (2023). Computer vision model for sorghum aphid 
detection using deep learning. Journal of Agriculture and Food Research, 13, 100652.
Hachimi, C. E., Belaqziz, S., Khabba, S., Sebbar, B., Dhiba, D., & Chehbouni, A. (2023). Smart 
weather data management based on artificial intelligence and big data analytics for precision 
agriculture. Agriculture, 13(1), 95.
Haq, S. I. U., Raza, A., Lan, Y., & Wang, S. (2023). Identification of pest attack on corn crops using 
machine learning techniques. Engineering Proceedings, 56(1), 183.
Haruna, S. A., Li, H., Wei, W., Geng, W., Adade, S. Y. S. S., Zareef, M., Ivane, N. M. A., & 
Chen, Q. (2022). Intelligent evaluation of free amino acid and crude protein content in raw 
peanut seed kernels using NIR spectroscopy paired with multivariable calibration. Analytical 
Methods, 14(31), 2989–2999.
Hassan, M., Malhotra, K., & Firdaus, M. (2022). Application of artificial intelligence in IoT secu-
rity for crop yield prediction. ResearchBerg Review of Science and Technology, 2(1), 136–157.
Hemathilake, D. M. K. S., & Gunathilake, D. M. C. C. (2022). Agricultural productivity and food 
supply to meet increased demands. In Future foods (pp. 539–553). Academic.
Hu, T., Zhang, X., Bohrer, G., Liu, Y., Zhou, Y., Martin, J., Li, Y., & Zhao, K. (2023). Crop yield 
prediction via explainable AI and interpretable machine learning: Dangers of black box models 
for evaluating climate change impacts on crop yield. Agricultural and Forest Meteorology, 
336, 109458.
Hunter, M. C., Smith, R. G., Schipanski, M. E., Atwood, L. W., & Mortensen, D. A. (2017). 
Agriculture in 2050: Recalibrating targets for sustainable intensification. Bioscience, 67(4), 
386–391.
Inoue, Y. (2020). Satellite-and drone-based remote sensing of crops and soils for smart farming–a 
review. Soil Science and Plant Nutrition, 66(6), 798–810.
Jha, K., Doshi, A., Patel, P., & Shah, M. (2019). A comprehensive review on automation in agricul-
ture using artificial intelligence. Artificial Intelligence in Agriculture, 2, 1–12.
Jiang, H. Y., Zhu, Y. J., Wei, L. M., Dai, J. R., Song, T. M., Yan, Y. L., & Chen, S. J. (2007). 
Analysis of protein, starch and oil content of single intact kernels by near infrared reflectance 
spectroscopy (NIRS) in maize (Zea mays L.). Plant Breeding, 126(5), 492–497.
10  Smart Farming- Trends, Innovation and Challenges


---

228
Joshi, J., & Rao, P. S. (2024). Predictive modeling of allowable storage time of finger millet grains 
using artificial neural network and support vector regression approaches. Journal of Food 
Engineering, 383, 112224.
Kappi, M., & Mallikarjuna, B. (2024). Artificial intelligence and machine learning for disaster 
prediction: A scientometric analysis of highly cited papers. Natural Hazards, 1–21.
Khanal, S., Kc, K., Fulton, J. P., Shearer, S., & Ozkan, E. (2020). Remote sensing in agriculture—
Accomplishments, limitations, and opportunities. Remote Sensing, 12(22), 3783.
Kumar, A., Fatima, S., Azim, I., Negi, A., Bhadola, S., Jha, P., & Hairat, S. (2024). Screening and 
identification of heat tolerance in Indian wheat genotypes using generalized regression neural 
network (GRNN) model. Journal of Applied Biology & Biotechnology, 12.
Kumar, G., Basri, S., Imam, A. A., Khowaja, S. A., Capretz, L. F., & Balogun, A. O. (2021). Data 
harmonization for heterogeneous datasets: A systematic literature review. Applied Sciences, 
11(17), 8275.
Kumari, M., Pandey, V., Choudhary, K.  K., & Murthy, C.  S. (2022). Object-based machine 
learning approach for soybean mapping using temporal sentinel-1/sentinel-2 data. Geocarto 
International, 37(23), 6848–6866.
Kundu, N., Rani, G., & Dhaka, V. S. (2021, August). Seeds classification and quality testing using 
deep learning and YOLO v5. In Proceedings of the international conference on data science, 
machine learning and artificial intelligence (pp. 153–160).
Lassoued, R., Macall, D. M., Smyth, S. J., Phillips, P. W. B., & Hesseln, H. (2021). Expert insights 
on the impacts of, and potential for, agricultural big data. Sustainability, 13, 2521.
Li, W., Guo, Y., Yang, W., Huang, L., Zhang, J., Peng, J., & Lan, Y. (2024). Severity assessment of 
cotton canopy verticillium wilt by machine learning based on feature selection and optimiza-
tion algorithm using UAV hyperspectral data. Remote Sensing, 16(24), 4637.
Lima, R. E., Coradi, P. C., Rodrigues, D. M., Teodoro, P. E., Teodoro, L. P. R., & de Oliveira, 
D. P. (2024). Monitoring and predicting the quality of soybeans for different drying and stor-
age technologies on a real scale using sensors and Machine Learning models. Journal of Stored 
Products Research, 108, 102386.
Linaza, M. T., Posada, J., Bund, J., Eisert, P., Quartulli, M., Döllner, J., Pagani, A., G. Olaizola, I., 
Barriguinha, A., Moysiadis, T., & Lucat, L. (2021). Data-driven artificial intelligence applica-
tions for sustainable precision agriculture. Agronomy, 11(6), 1227.
Liu, Z., Su, Y., Xiao, X., Qin, Y., Li, J., & Liu, L. (2024). Identification and mapping of yellow-­
flowering rapeseed fields by combining social media data, sentinel-2 imagery, deep learning 
algorithm, and google earth engine. International Journal of Applied Earth Observation and 
Geoinformation, 132, 104047.
Lutz, W., & Kc, S. (2010). Dimensions of global population projections: What do we know about 
future population trends and structures? Philosophical Transactions of the Royal Society B: 
Biological Sciences, 365(1554), 2779–2791.
Maleki, S., Baghdadi, N., Dantas, C. F., Najem, S., Bazzi, H., Reluy, N. P., Ienco, D., & Zribi, 
M. (2023). Artificial intelligence algorithms for rapeseed fields mapping using sentinel-1 time 
series: Temporal transfer scenario and ground sampling constraints. IEEE Journal of Selected 
Topics in Applied Earth Observations and Remote Sensing., 16, 8884–8899.
Matthews, R., Stephens, W., Hess, T., Middleton, T., & Graves, A. (2002). Applications of crop/soil 
simulation models in tropical agricultural systems. Elsevier.
Mohammadi, S., Rydgren, K., Bakkestuen, V., & Gillespie, M. A. (2023). Impacts of recent cli-
mate change on crop yield can depend on local conditions in climatically diverse regions of 
Norway. Scientific Reports, 13(1), 3633.
Mohammed, Z. A., & Tejay, G. P. (2017). Examining privacy concerns and ecommerce adoption in 
developing countries: The impact of culture in shaping individuals' perceptions toward technol-
ogy. Computers & Security, 67, 254–265.
Musaev, F., Priyatkin, N., Potrakhov, N., Beletskiy, S., & Chesnokov, Y. (2021). Assessment of 
Brassicaceae seeds quality by X-ray analysis. Horticulturae, 8(1), 29.
D. D. Sri et al.


---

229
Na, M. H., & Na, I. S. (2024). AI-powered predictive modelling of legume crop yields in a chang-
ing climate. Legume Research, 47(8), 1390–1395.
Nagaraju, M., & Chawla, P. (2023). Maize crop disease detection using NPNet-19 convolutional 
neural network. Neural Computing and Applications, 35(4), 3075–3099.
Navarro, A., Nicastro, N., Costa, C., Pentangelo, A., Cardarelli, M., Ortenzi, L., Pallottino, F., 
Cardi, T., & Pane, C. (2022). Sorting biotic and abiotic stresses on wild rocket by leaf-image 
hyperspectral data mining with an artificial intelligence model. Plant Methods, 18(1), 45.
Nkouaya Mbanjo, E.  G., Hershberger, J., Peteti, P., Agbona, A., Ikpan, A., Ogunpaimo, K., 
Kayondo, S. I., Abioye, R. S., Nafiu, K., Alamu, E. O., & Adesokan, M. (2022). Predicting 
starch content in cassava fresh roots using near-infrared spectroscopy. Frontiers in Plant 
Science, 13, 990250.
O’Sullivan, J. N. (2023). Demographic delusions: World population growth is exceeding most 
projections and jeopardising scenarios for sustainable futures. WORLD, 4(3), 545–568.
Onteddu, A. R., Kundavaram, R. R., Kamisetty, A., Gummadi, J. C. S., & Manikyala, A. (2025). 
Enhancing agricultural efficiency with robotics and AI-powered autonomous farming systems. 
Malaysian Journal of Medical and Biological Research, 12(1), 7–22.
Oriekhoe, O. I., Ilugbusi, B. S., & Adisa, O. (2024). Ensuring global food safety: Integrating block-
chain technology into food supply chains. Engineering Science & Technology Journal, 5(3), 
811–820.
Park, Y. H., Choi, S. H., Kwon, Y. J., Kwon, S. W., Kang, Y. J., & Jun, T. H. (2023). Detection of 
soybean insect pest and a forecasting platform using deep learning with unmanned ground 
vehicles. Agronomy, 13(2), 477.
Peiris, K. H., Wu, X., Bean, S. R., Perez-Fajardo, M., Hayes, C., Yerka, M. K., Jagadish, S. K., 
Ostmeyer, T., Aramouni, F. M., Tesso, T., & Perumal, R. (2021). Near infrared spectroscopic 
evaluation of starch properties of diverse sorghum populations. PRO, 9(11), 1942.
Pereira, H. D., Nonato, J. V. A., Duarte, R. C. R. M., Gerhardt, I. R., Dante, R. A., Arruda, P., & 
Yassitepe, J. E. D. C. T. (2025). Temporal field phenomics of transgenic maize events subjected 
to drought stress: Cross-validation scenarios and machine learning models. The Plant Phenome 
Journal, 8(1), e70015.
Pierre, N., Viviane, I. I., Lambert, U., Shadrack, I., Erneste, B., Schadrack, N., Alexis, N., Francois, 
K., & Theogene, H. (2023). AI based real-time weather condition prediction with optimized 
agricultural resources. European Journal of Technology, 7(2), 36–49.
Ping, H., Wang, J., & Ren, G. (2013). Prediction of the total starch and amylose content in barley 
using near-infrared reflectance spectroscopy. Intelligent Automation & Soft Computing, 19(3), 
231–237.
Ponce, H., Cevallos, C., Espinosa, R., & Gutiérrez, S. (2021). Estimation of low nutrients in 
tomato crops through the analysis of leaf images using machine learning. Journal of Artificial 
Intelligence and Technology, 1(2), 131–137.
Prem, D., Gupta, K., Sarkar, G., & Agnihotri, A. (2016). Determination of oil, protein and mois-
ture content in whole seeds of three oleiferous Brassica species using near-infrared reflectance 
spectroscopy. Journal of Oilseed Brassica, 1(2), 88–98.
Rao, N. H. (2017). Big data and climate smart agriculture-review of current status and implications 
for agricultural research and innovation in India. Proceedings of the Indian National Science 
Academy. Forthcoming.
Saufi, A. (2024). White rice stem borer pest detection system using image-based convolution neu-
ral network. Procedia Computer Science, 245, 518–527.
Selvaraj, M.  G., Vergara, A., Ruiz, H., Safari, N., Elayabalan, S., Ocimati, W., & Blomme, 
G. (2019). AI-powered banana diseases and pest detection. Plant Methods, 15, 1–11.
Senapaty, M. K., Ray, A., & Padhy, N. (2023). IoT-enabled soil nutrient analysis and crop recom-
mendation model for precision agriculture. Computers, 12(3), 61.
Shaikh, T. A., Rasool, T., & Lone, F. R. (2022). Towards leveraging the role of machine learn-
ing and artificial intelligence in precision agriculture and smart farming. Computers and 
Electronics in Agriculture, 198, 107119.
10  Smart Farming- Trends, Innovation and Challenges


---

230
Sharif, M., Khan, M. A., Iqbal, Z., Azam, M. F., Lali, M. I. U., & Javed, M. Y. (2018). Detection 
and classification of citrus diseases in agriculture based on optimized weighted segmentation 
and feature selection. Computers and Electronics in Agriculture, 150, 220–234.
Sharma, A., Jain, A., Gupta, P., & Chowdary, V. (2020). Machine learning applications for preci-
sion agriculture: A comprehensive review. IEEE Access, 9, 4843–4873.
Sharma, K., & Shivandu, S. K. (2024). Integrating artificial intelligence and internet of things (IoT) 
for enhanced crop monitoring and management in precision agriculture. Sensors International, 
5, 100292.
Shedole, S., Sowmya, B. J., & Arthi, V. P. N. (2022). A convolution neural network-based wheat 
grain classification system. Journal of Scientific Research, 66(2).
Singh, A., Ganapathysubramanian, B., Singh, A. K., & Sarkar, S. (2016). Machine learning for 
high-throughput stress phenotyping in plants. Trends in Plant Science, 21(2), 110–124.
Singh, H., Roy, A., Setia, R. K., & Pateriya, B. (2022). Estimation of nitrogen content in wheat 
from proximal hyperspectral data using machine learning and explainable artificial intelligence 
(XAI) approach. Modeling Earth Systems and Environment, 8(2), 2505–2511.
Soma, T., & Nuckchady, B. (2021). Communicating the benefits and risks of digital agriculture 
technologies: Perspectives on the future of digital agricultural education and training. Frontiers 
in Communication, 6, 762201.
Son, N., Chen, C. R., & Syu, C. H. (2024a). Towards artificial intelligence applications in precision 
and sustainable agriculture. Agronomy, 14(2), 239.
Son, N. T., Chen, C. F., Cheng, Y. S., Chen, C. R., Syu, C. H., Zhang, Y. T., Chen, S. L., & Chen, 
S. H. (2024b). Combining satellite data and artificial intelligence with a crop growth model 
to enhance rice yield estimation and crop management practices. Applied Geomatics, 16(3), 
639–654.
Sparrow, R., Howard, M., & Degeling, C. (2021). Managing the risks of artificial intelligence in 
agriculture. NJAS: Impact in Agricultural and Life Sciences, 93(1), 172–196.
Taha, M. F., Abdalla, A., ElMasry, G., Gouda, M., Zhou, L., Zhao, N., Liang, N., Niu, Z., Hassanein, 
A., Al-Rejaie, S., & He, Y. (2022). Using deep convolutional neural network for image-based 
diagnosis of nutrient deficiencies in plants grown in aquaponics. Chemosensors, 10(2), 45.
Talukder, M. S. H., & Sarkar, A. K. (2023). Nutrients deficiency diagnosis of rice crop by weighted 
average ensemble learning. Smart Agricultural Technology, 4, 100155.
Tang, D., Feng, Y., Gong, D., Hao, W., & Cui, N. (2018). Evaluation of artificial intelligence mod-
els for actual crop evapotranspiration modeling in mulched and non-mulched maize croplands. 
Computers and Electronics in Agriculture, 152, 375–384.
Wakchaure, M., Patle, B. K., & Mahindrakar, A. K. (2023). Application of AI techniques and 
robotics in agriculture: A review. Artificial Intelligence in the Life Sciences, 3, 100057.
Wang, L., Wang, Q., Liu, H., Liu, L., & Du, Y. (2013). Determining the contents of protein and 
amino acids in peanuts using near-infrared reflectance spectroscopy. Journal of the Science of 
Food and Agriculture, 93(1), 118–124.
Wang, X., & Liu, J. (2024). An efficient deep learning model for tomato disease detection. Plant 
Methods, 20(1), 61.
Xiao, M., Ma, Y., Feng, Z., Deng, Z., Hou, S., Shu, L., & Lu, Z. (2018). Rice blast recogni-
tion based on principal component analysis and neural network. Computers and Electronics in 
Agriculture, 154, 482–490.
Xie, L. H., Shao, G. N., Sheng, Z. H., Hu, S. K., Wei, X. J., Jiao, G. A., Tang, S. Q., & Hu, 
P. S. (2024). Rapid identification of fragrant rice using starch flavor compound via NIR spec-
troscopy coupled with GC–MS and Badh2 genotyping. International Journal of Biological 
Macromolecules, 281, 136547.
Xu, Y., Zhang, X., Li, H., Zheng, H., Zhang, J., Olsen, M. S., Varshney, R. K., Prasanna, B. M., 
& Qian, Q. (2022). Smart breeding driven by big data, artificial intelligence, and integrated 
genomic-enviromic prediction. Molecular Plant, 15(11), 1664–1695.
Ye, Z., Yin, S., Cao, Y., & Wang, Y. (2024). AI-driven optimization of agricultural water manage-
ment for enhanced sustainability. Scientific Reports, 14(1), 25721.
D. D. Sri et al.


---

231
Yamaç, S.S., Negiş, H., Şeker, C., Memon, A.M., Kurtuluş, B., Todorovic, M. and Alomair, G., 
(2022). Saturated hydraulic conductivity estimation using artificial intelligence techniques: a 
case study for calcareous alluvial soils in a semi-arid region. Water, 14(23), p.3875.
Yi, J., Krusenbaum, L., Unger, P., Hüging, H., Seidel, S. J., Schaaf, G., & Gall, J. (2020). Deep 
learning for non-invasive diagnosis of nutrient deficiencies in sugar beet using RGB images. 
Sensors (Basel), 20(20), 5893.
You, X., Shu, Y., Ni, X., Lv, H., Luo, J., Tao, J., Bai, G., & Feng, S. (2025). MLAS: Machine 
learning-based approach for predicting abiotic stress-responsive genes in Chinese cabbage. 
Horticulturae, 11(1), 44.
Zaki, S. N., Ahmed, M., Ahsan, M., Zai, S., Anjum, M. R., & Din, N. U. (2021). Image-based 
onion disease (purple blotch) detection using deep convolutional neural network. Image (IN), 
12(5), 448–458.
Zhang, F., Zhao, L., Guo, T., Wang, Z., Lou, P., & Li, J. (2025). Rapid identification of saline–
alkali stress-tolerant peanut varieties based on multimodal data. Agronomy, 15(1), 197.
Zhang, G., Xu, T., & Tian, Y. (2022). Hyperspectral imaging-based classification of rice leaf blast 
severity over multiple growth stages. Plant Methods, 18(1), 123.
Zhang, J., Zhu, Y., Zhang, X., Ye, M., & Yang, J. (2018). Developing a Long Short-Term Memory 
(LSTM) based model for predicting water table depth in agricultural areas. Journal of 
Hydrology, 561, 918–929.
Zhang, Q., Lu, J., & Jin, Y. (2021). Artificial intelligence in recommender systems. Complex & 
Intelligent Systems, 7(1), 439–457.
Zhou, G., Zhang, W., Chen, A., He, M., & Ma, X. (2019). Rapid detection of rice disease based on 
FCM-KM and faster R-CNN fusion. IEEE Access, 7, 143190–143206.
Zhou, Y., Yang, L., Yuan, L., Li, X., Mao, Y., Dong, J., Lin, Z., & Zhou, X. (2024). High-precision 
tea plantation mapping with multi-source remote sensing and deep learning. Agronomy, 
14(12), 2986.
Zhu, L., Liu, F., Du, Q., Shi, T., Deng, J., Li, H., Cai, F., Meng, Z., Chen, Q., Zhang, J., & Huang, 
J. (2024). Variation analysis of starch properties in Tartary buckwheat and construction of near-­
infrared models for rapid non-destructive detection. Plants, 13(15), 2155.
Zhu, Z., Chen, S., Wu, X., Xing, C., & Yuan, J. (2018). Determination of soybean routine quality 
parameters using near-infrared spectroscopy. Food Science & Nutrition, 6(4), 1109–1118.
10  Smart Farming- Trends, Innovation and Challenges
