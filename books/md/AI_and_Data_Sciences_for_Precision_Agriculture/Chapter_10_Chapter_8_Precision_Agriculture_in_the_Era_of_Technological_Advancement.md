# Chapter 8: Precision Agriculture in the Era of Technological Advancement

*Source: AI & Data Sciences for PA, pages 165-192*

159
© The Author(s), under exclusive license to Springer Nature Switzerland AG 2026
S. Fiaz et al. (eds.), Artificial Intelligence and Data Sciences for Precision 
Agriculture, https://doi.org/10.1007/978-3-032-12770-9_8
Chapter 8
Precision Agriculture in the Era 
of Technological Advancement
Vaibhav Pandit, Mutha Sravya, Ch. Ravali, Sajid Fiaz 
, Aqil Tariq, 
and Sumanta Chatterjee
Abstract  Precision agriculture (PA) has transformed contemporary farming by 
incorporating cutting-edge technologies to optimize crop yields, improve resource 
efficiency, and foster sustainability. With the rapid advancement of geospatial tools, 
artificial intelligence, the Internet of Things, and automation, precision agriculture 
enables site-specific management based on real-time data analysis. GIS and GPS 
facilitate precise field mapping, soil variability assessment, and targeted input appli-
cations, reducing costs and environmental impacts. Remote sensing, drones, and 
satellite imagery further improve crop monitoring, allowing early detection of stress 
factors such as nutrient deficiencies, pests, and diseases. The use of smart sensors 
and IoT devices allows for real-time monitoring of soil moisture, temperature, and 
weather conditions, facilitating more efficient irrigation and fertilization strategies. 
AI-driven predictive analytics assist in decision-making by analyzing vast agricul-
tural datasets, improving yield forecasting, and mitigating risks associated with cli-
mate variability. Autonomous machinery, including GPS-guided tractors and robotic 
harvesters, boosts efficiency and reduces labour needs. However, the broad adoption 
V. Pandit (*) · C. Ravali 
Department of Soil Science, School of Agriculture, Warangal, Telangana, India 
M. Sravya 
Department of Agronomy, School of Agriculture, SR University, Warangal, Telangana, India 
S. Fiaz 
Institute of Molecular Biology and Biotechnology, The University of Lahore,  
Lahore, Punjab, Pakistan 
School of Life Sciences, Henan Institute of Science and Technology, Henan, China 
A. Tariq 
Department of Wildlife, Fisheries and Aquaculture, Mississippi State University,  
Mississippi State, MS, USA 
S. Chatterjee 
Department of Environmental Science and Technology (ENST), 8127 Regents Drive, 
University of Maryland, College Park, MD, USA 
Department of Biological Sciences, Mississippi State University,  
MS 39762 Mississippi State, USA


---

160
of precision agriculture is hindered by challenges such as high upfront costs, com-
plex data management, and a demand for specialized technical skills. Future devel-
opments in machine learning, blockchain technology, and 5G connectivity are 
expected to further enhance precision farming by ensuring data security, real-time 
communication, and seamless automation.
The role of technological advancements in precision agriculture is crucial for 
enhancing productivity, promoting sustainability, and ensuring the future of global 
food security. By adopting innovative tools, farmers can optimize agricultural prac-
tices, reduce resource wastage, and ensure resilient food production systems.
Keywords  GIS · GPS · Precision agriculture · Remote sensing · Drone technology 
· IoT and crop management
8.1  Introduction
8.1.1  Definition and Concept of Precision Agriculture
Precision Agriculture (PA) is an emerging technique in farming that uses technol-
ogy to predict health trends in crops through data science and analysis (Anderson & 
Johnson, 2021). Utilization of IoT, real-time satellite images, and the foggy sensor 
system are AI-driven equipment (Zhang & Wang, 2021). Moreover, the analysis of 
facilities geographically is facilitated by implementing geospatial technology and 
IoT-based sensors to study and improve the variances in agricultural areas, ensure 
precision in certain fields of the industry, and impart the vital information required 
for the transformation (FAO, 2021). It is decentralized and enables decision support 
by monitoring crops, irrigation, pest control, and fertilization in real-time, thus 
reducing resource waste and increasing productivity (Bongiovanni & Lowenberg-­
DeBoer, 2020). At that time, a controlled environment will foster the use of techni-
cally advanced and ecological methods (European Commission, 2022). Furthermore, 
the abundance of practical and actionable data from telematics, Internet of Things, 
and largely remote devices only emphasizes the value of such precision farming 
systems (Menon et al., 2025). In case more data is used to provide information to 
UASs and get real-time data from the API when the farmer needs it, the software is 
improved accordingly (USDA, 2022).
8.1.2  Significance of Precision Agriculture 
in Contemporary Farming
In the implementation of reducing the expense of agriculture inputs, the promotion 
of more sustainable agriculture and achieving food security, precision agriculture  
is unavoidable (Khan et  al., 2024). When it comes to the demand in the global 
V. Pandit et al.


---

161
population that is increasing, hence the difficulties faced by farmers in meeting it, 
they can reduce the waste of resources, improve soil health, and take a step further 
by turning to the conservation-oriented methods that technology provides them 
(Kumar & Singh, 2023). In the wake of the disastrous implications of climate 
change, PA is the way that can make farmers use top land to maximum and produce 
a bumper crop as well as make the best use of the resources available (Bwambale 
et al., 2025). By wanting to eliminate the negative effects on the ecosystem, PA indi-
rectly aims at biocentric farming, which in the final instance simply means a reduc-
tion of the adverse effects on the natural world (Sankarasubramanian, 2025). In 
addition, it reduces the production cost and improves the economic sustainability of 
the farmers by increasing their return on investment (ROI), making PA another way 
of efficient farming (Mohanty et  al., 2025). Additionally, blockchain technology 
guarantees that the food item obtained can be traced back to where it came from and 
promotes the farmer’s trust by making the supply chain transparent (Zhou et al., 2025).
8.1.3  Objectives of the Review
An in-depth exploration of the most recent advancements in precision agriculture 
such as the core technology, its real-life applications, benefits, disadvantages, and 
new trends is the main purpose of this analysis (FAO, 2021). It explains the role of 
PA in traditional and modern farming environments and also provides a comprehen-
sive comparison of the two farming methods (Bongiovanni & Lowenberg-DeBoer, 
2020). The research includes an analysis of both the economics of PA, its impact on 
rural communities, and the ways of removing the obstacles to its implementation 
(European Commission, 2022). The input is complete even though it tells you how 
to be able to increase agricultural production and make it more transparent via the 
aid of state-of-the-art technology like blockchain-based traceability solutions and 
AI-driven decision support systems (Zhang & Wang, 2021).
8.1.4  Scope and Methodology
This study offers a thorough examination of precision agriculture by combining 
knowledge from case studies, scientific literature, and technology developments 
(USDA, 2022). To guarantee a comprehensive assessment, it draws from a variety 
of sources, such as government papers, industry reports, and peer-reviewed journals 
(Khan et al., 2024). Innovations in PA technologies, industry-wide uses, and new 
trends influencing farming’s future are all included in the study (Menon et  al., 
2025). Case studies of effective implementations in a range of agricultural contexts 
provide insightful information about the advantages and disadvantages of adopting 
PA (Sankarasubramanian, 2025). The study examines academic and industry litera-
ture and compares and contrasts precision farming and traditional agricultural meth-
ods, emphasizing the advantages and disadvantages of each (Mohanty et al., 2025).
8  Precision Agriculture in the Era of Technological Advancement


---

162
8.2  Evolution of Precision Agriculture
Precision agriculture has undergone a significant transformation over the years 
because technology has been boosting and data-driven decision-making tools have 
become more accessible. Initially, PA was manual data collection and some map-
ping methods. However, PA has been able to incorporate various machine learning 
models, real-time remote sensing, and AI-driven predictive analytics, which is a few 
of the applications of technology. The conventional to precision agriculture transi-
tion has provided opportunities for more efficient usage of resources, reduction of 
waste, and increased yield by Saveannans Sourcing Pvt. Ltd. This part presents 
some of the main developments that have marked the growth of PA such as early 
innovations, the shift from conventional farming to modern technology, and the 
influence of major technological advancements .
8.2.1  Early Developments
Yield monitoring and soil mapping techniques first appeared in the 1980s, and they 
became the basis for precision agriculture (Bongiovanni & Lowenberg-DeBoer, 
2020). A largest development of the 1990s was the GPS technology which was the 
basis on which farmers could on the one hand use site-specific management prac-
tices to improve the efficiency and utilization of resources to the best (FAO, 2021) 
(Fig. 8.1). The PA practices that were once only the soil sampling, crop scouting, 
and manual data entry, tools of the smart farm to ensure the decisions are closely 
aligned with agricultural productivity were carried out (European Commission, 
2022). Variable Rate Application (VRA), which became popular in the late 1990s, 
changed the PA scheme, allowing precise application of both pesticides and fertil-
izers (Khan et al., 2024). However, the huge cost of technology and the absence of 
appropriate digital infrastructure in rural areas made farmers reluctant to start with 
PA (Menon et  al., 2025). The constantly falling prices of IoT sensors and new 
AI-powered analytics methodologies have resulted in the increased use of PA tech-
nologies in various industries (Mohanty et al., 2025).
8.2.2  Shift from Conventional to Precision Farming
Traditional agricultural methods have been given a considerable impetus by the use 
of real-time data on crop conditions and soil characteristics to call for the imple-
mentation of specific practices that can significantly reduce waste and yield more 
(Zhang & Wang, 2021). The agriculture industry is now completely turning out to 
be more sophisticated by the integration of GIS mapping, UAV technology, and 
V. Pandit et al.


---

163
Fig. 8.1  Evolution of precision agriculture
IoT-­enabled devices (Fig. 8.1), which enable ongoing monitoring of crop health, 
soil fertility, and irrigation requirements (USDA, 2022). In addition, precision 
agriculture is being revolutionized and made capable of producing scientific 
insights by AI, for example, predictive development of crops, potential disease 
outbreaks, and estimation of productivity (Bwambale et al., 2025). Through allow-
ing farmers to implement timely changes in response to ongoing sensor feedback, 
automated decision-support systems have facilitated this transition considerably 
(Sankarasubramanian, 2025).
8.2.3  Major Technological Advancements
The technological advancements have progressed AgriTech through the years and 
have been aided by a few significant ones, namely:
•	 The use of drones and machine learning-based decision-support tools for increas-
ing the productivity of farm management (FAO, 2021).
•	 The development of machine learning algorithms for identifying the pest and 
disease outbreak in the early stages (Menon et al., 2025).
•	 The installation of smart irrigation systems with IoT-based sensors within agri-
culture fields (European Commission, 2022).
•	 By employing cloud computing technologies, the agricultural data can be effec-
tively processed and stored (Zhou et al., 2025).
8  Precision Agriculture in the Era of Technological Advancement


---

164
•	 The utilization of blockchain for agricultural supply chains in order to make 
them more transparency (Zhang & Wang, 2021).
•	 Enhancement of nanotechnology which results in better nutrient absorption and 
soil health (USDA, 2022).
•	 The combination of edge computing and 5G for real-time data processing in PA 
systems (Khan et al., 2024).
•	 The utilization of quantum computing technology in crop modeling and the 
genetic study has come under scrutiny (Mohanty et al., 2025).
•	 The 5G technology and edge computing that have the capability of increased 
data transfer are due to new technology (Bwambale et al., 2025).
8.3  Core Technologies in Precision Agriculture
Precision farming is a technologically optimized form of agriculture that increases 
resource efficiency of farming, decreases world hunger, and raises food quality. 
This chapter examines as its main focus the innovations that are pushing precision 
agriculture forward. In this chapter, we also cover remote sensing as one of the key 
technologies that go hand in hand with precision agriculture, examples of this are 
drones, IoT, AI, automation, and big data analysis (Fig. 8.2).
8.3.1  Remote Sensing and GIS Applications
Remote Sensing (RS) and Geographic Information Systems (GIS) are the two main 
components of Precision Agriculture (PA) that give real-time information to the 
farmers, and through it, help them to make proper decisions while being less to the 
environment (FAO, 2021). Agriculture is the biggest user of new technology and 
through satellite imagery (SI), drones and airborne sensors, the farmer can watch in 
real time, the condition of the soil, the health of the crop, and the environmental 
factors such as the weather (Zhang & Wang, 2021). The data that GIS processing 
systems collect can, for instance, be used to get field-specific maps which help to 
only use the interventions necessary for water and fertilizer maintenance and pre-
vent pollutant generation (European Commission, 2022). In the case of multi-scale 
remote sensing, both satellite and drone-based monitoring systems are used and 
then data are computationally transformed to inform nutrient management (USDA, 
2022). Another approach meanwhile is the aid of AI in image processing for the 
prompt detection of plant diseases and stress conditions (Menon et al., 2025).
V. Pandit et al.


---

165
Fig. 8.2  Technologies in precision agriculture
8.3.2  Internet of Things (IoT) and Smart Sensors
IoT-based sensors are constantly collecting and transmitting real-time information 
such as crop conditions, temperature and soil moisture, (Kumar & Singh, 2023). 
Such sensors are capable of carrying out tasks that include accurate nutrient man-
agement, automation of irrigation, and insect detection (Bwambale et al., 2025). 
Using mobile applications and cloud platforms, farmers can get this data and, there-
fore, can react immediately for rapid and reliable decision making (Zhou et al., 
2025). Moreover, m2m communication iniot networks enhances the automation 
and, thus, agricultural processes are done in a more streamlined way and higher rate 
of productivity is achieved (Bongiovanni & Lowenberg-DeBoer, 2020). Machine 
learning with Model Predictive Ctrl (MPC) technology systems are used among 
these, which in addition to the above, can also dynamically change the inputs on the 
basis of the present field conditions to further optimize the use of fertilizer and 
water (Sankarasubramanian, 2025).
8.3.3  Machine Learning and Artificial Intelligence
Machine learning algorithms supported by artificial intelligence systems allow to 
analyze a vast agricultural dataset to predict the trends in pest infestations, to diag-
nose diseases, and to estimate crop production. (Anderson & Johnson, 2021). 
Advanced technology, such as drones, are deployed in the fields to scan the status of 
crops, utilizing AI to diagnose issues and provide timely interventions (Zhang & 
Wang, 2021). Agriculture gains new technological advancements, such as precision 
AI spray systems, which protect the environment from excessive chemical use and 
8  Precision Agriculture in the Era of Technological Advancement


---

166
reduce costs (FAO, 2021). AI-powered tools such as crop yield forecasting and price 
prediction, which have over 90% accuracy, are emerging technologies (USDA, 2022).
8.3.4  Automation and Robotics
Robotics and autonomous machines are transforming PA by automating labor-­
intensive agricultural tasks like planting, weeding, and harvesting (Menon et al., 
2025). Drone-assisted crop surveillance, robotic weed eaters, and GPS-enabled 
tractors eliminate the need for human labor and at the same time increase produc-
tion and precision (Khan et  al., 2024). AI-assisted automated harvesters ensure 
operational efficiency, especially in large-scale farming operations (Bongiovanni & 
Lowenberg-DeBoer, 2020). AI-powered farm equipment, such as robotic weed eat-
ers and unmanned aerial vehicles (UAVs), minimizes manual labor dependency 
(European Commission, 2022). Advanced robotic systems integrated with com-
puter vision and deep learning enable precision-driven planting, weeding, and har-
vesting (Mohanty et al., 2025) with robot technology.
8.3.5  Big Data and Cloud Computing
Accurate and up-to-date monitoring, data pattern detection, and making data-driven 
decisions are made possible in PA by big data analytics (Zhou et al., 2025). Cloud 
computing platforms integrate data from sensors, UAVs, and agricultural equipment 
to provide real-time insights for farmers (FAO, 2021). These tools enhance effi-
ciency by optimizing input applications and predicting yield trends (Zhang & Wang, 
2021). Intelligent farming systems utilizing big data and cloud computing facilitate 
predictive analytics to secure sustainable farming methods and better resource utili-
zation (Sankarasubramanian, 2025). The use of cloud computing supports 
AI-powered farm technical systems that analyze data from various seasons and give 
personalized solutions for the farmers (Kumar & Singh, 2023).
8.4  Applications and Benefits of Precision Agriculture
Precision Agriculture (PA) enhances efficiency by integrating AI, IoT, and data ana-
lytics. It improves soil and crop health monitoring, enables Variable Rate Technology 
(VRT) for precise input application, optimizes water management (Fig.  8.3), 
enhances yield prediction, and promotes sustainability through resource conserva-
tion, reducing environmental impact and improving agricultural productivity.
V. Pandit et al.


---

167
Fig. 8.3  Tools and technologies in precision agriculture
8.4.1  Soil and Crop Health Monitoring
Precision Agriculture is one of the applications of artificial intelligence which 
makes use of the combination of machine learning algorithms, IoT sensors and very 
expensive and advanced imaging systems to constantly monitor soil and crops for 
their health (FAO, 2021). Numerous researches also demonstrate that nutrient defi-
ciencies can be properly and efficiently detected using hyperspectral imaging and 
multispectral imaging technologies, thus encouraging farmers to make timely inter-
ventions (Zhang & Wang, 2021). For instance, in the Central Valley of California, 
producers are using UAV-mounted sensors to check the health of crop thus enabling 
them to achieve the most by using the least amount of water (USDA, 2022). The 
multispectral UAV sensors have been employed in the vineyard management on a 
much larger scale with an increase in the effectiveness of irrigation and even the 
quality of grapes up to the greatest extent (European Commission, 2022).
8.4.2  Variable Rate Technology (VRT)
Variability Rate Technology (VRT) is a variable rate technology that farmers place 
in a specific area where they want to grow their crops. This technology is necessary 
for special site management of crops as it provides a way to computerize application 
of fertilizer, herbicides, and water that will apply them to the specific zones of the 
field (Kumar & Singh, 2023). There was a study conducted in the Midwest part of 
the United States. According to the study, the use of VRT resulted in a 30% savings 
in fertilizer (Bongiovanni & Lowenberg-DeBoer, 2020) and therefore led to an 
increase in profit of the farm. The provision of VRT tools with AI capabilities has 
8  Precision Agriculture in the Era of Technological Advancement


---

168
led to efficiency achieved by AI in real-time changes of soil inputs with respect to 
the current soil conditions (Menon et al., 2025). More so, a study conducted on 
AI-assisted VRT systems has revealed that these systems can enhance the effective-
ness of fertilizer advocated by 30% with no harm to the yield well-being.
8.4.3  Water Management Through Precision Irrigation
Artificial intelligence (AI)-based technologies, among the applications of smart 
agriculture are, the major drivers in the implementation of advanced technology in 
agriculture all over the world. Field-based IoT (Internet of Things) and artificial 
intelligence (AI) technologies are the new agriculture revolution that has taken over 
the farming industry (Zhou et al., 2025). The technology of irrigation in a precise 
manner that they will water the crops only when they need and how much they need 
is due to the use of AI which in result makes the maximum utilization of water 
(Zhou et al., 2025). Smart irrigation controllers that facilitate the efficient distribu-
tion of water are now being utilized. This is through IoT technology that is used 
which provides weather data and soil moisture sensors on a real-time basis (FAO, 
2021). However, the reason behind the introduction of precision irrigation system is 
the desire to not only increase the crop yield but rather to do that using the least 
amount of water possible, a technology that has achieved 40% efficiency in rice 
growing (FAO, 2021). Smart irrigation systems combined with AI-based forecasts 
have greatly increased total water-use efficiency by cutting down on wasteful use 
(USDA, 2022).
8.4.4  Yield Prediction and Crop Modeling
For a crop modelling system to predict and forecast yields with extreme precision, 
it uses machine learning and past data, as well as the weather and soil characteristics 
(Sankarasubramanian, 2025). The results of the study of wheat harvest, which was 
supported by the European Union, indicated that AI algorithms are capable of mak-
ing predictions for the yield of up to 90% and not less, which is a happy medium for 
the local farmers to be able to arrange the delivery and understand the market prices 
(Khan et al., 2024). The introduction of AI technology in predicting the grape crop 
yield helps in quick decision-making for the logistics or market due to the high 
accuracy in the estimation of the yield. Therefore, AI can drive the strategy of agri-
cultural supply chains (Zhang & Wang, 2021). In coordination with this, to achieve 
this it is necessary to take the condition of several other factors, such as weather 
patterns and phenomena occurring during the watering phase, into account.
V. Pandit et al.


---

169
8.4.5  Environmental Sustainability and Resource Conservation
Agriculture, which is both sustainable and accurate, is supported by precise cultiva-
tion techniques (Menon et al., 2025). AI-enhanced precision spraying has led to a 
reduction in pesticide usage and consequently, the environmental contamination has 
been minimized, while at the same time maintaining sufficient crop yields (FAO, 
2021), as the results of studies on conservation agriculture in South America indi-
cate. Furthermore, blockchain-based traceability systems, through authenticating 
and supporting sustainable farming methods, do not solely maintain the integrity of 
the markets as well as consumer trust but also improve transparency. Blockchain 
technology use, which together with honesty in producing labels and abided are the 
only ways to be serious in organic farming and in the guarantee of other ethical 
farming practices (Zhou et al., 2025).
8.5  Challenges and Limitations
Precision Agriculture (PA) not only provides benefits and opportunities for the agri-
cultural industry, it also faces several hurdles that are the likely cause of its slow 
expansion. They encompass the absence of specialized skills, the element of cyber-
security, the connectivity matters in the low cost of such devices and the hard-to-­
reach people in the rural area of developing countries, High cost of systems, absence 
of knowledge, cybersecurity hazards, network problems and lack of interest in 
developing countries are major issues that concern the global spread of precision 
agriculture.
8.5.1  High Initial Investment Costs
One of the main barriers to precision agriculture’s widespread adoption is the high 
initial investment needed (Bongiovanni & Lowenberg-DeBoer, 2020). Many small-­
scale farmers cannot afford the high cost of advanced equipment like drones, 
Internet of Things sensors, and data analytics platforms (FAO, 2021). Adoption is 
hampered by this cost, especially in areas with limited resources (Zhang & Wang, 
2021). Government subsidies, public-private partnerships, and financial aid initia-
tives tailored to small and medium-sized farms (USDA, 2022) are examples of 
potential remedies. Despite the fact that UAV-based precision agriculture has proven 
to be economical in industries such as rice and vineyard farming, the high setup 
costs still prevent wider use (European Commission, 2022).
8  Precision Agriculture in the Era of Technological Advancement


---

170
8.5.2  Requirement for Technical Expertise and Digital Literacy
A required amount of technical expertise distinct from the layman one is necessary 
in order to use precision agriculture technologies exactly. For farmers, to understand 
a certain sensor ration, the data analytics, and GIS mapping, they need a certain 
specific training (Kumar & Singh, 2023), (Menon et al., 2025). Low computer lit-
eracy in rural areas, especially in older people, remains a significant blockage 
towards the widespread use of these technologies (Bwambale et al., 2025). Extension 
services, online courses, as well as extensive training programs (Zhou et al., 2025), 
are all among the solutions that can help alleviate this problem. Also, it is being 
looked into whether AI-powered advising systems can provide real-time guidance 
(Sankarasubramanian, 2025) which has the potential to lessen the learning curve of 
precision agricultural instruments.
8.5.3  Data Privacy and Cybersecurity Risks
Data security and privacy have always been the most acute issues because the smart 
agriculture sector is heavily using cloud computing and IoT connectivity 
(Bongiovanni & Lowenberg-DeBoer, 2020). The unauthorized data access, cyber 
threats, as well as a potential abuse of private agricultural data, are the type of large 
risks that are associated with poor data protection (FAO, 2021). Smart integration 
technologies require secure cybersecurity frameworks through blockchain-enabled 
data encryption and equally relevant strict regulatory guidelines (Zhang & Wang, 
2021) to be in place which will result in cutting of these difficulties. Blockchain 
technology is getting more research as a solution to the problem of transparency and 
security so that management of the system of farms is prevented from getting 
attacked by hackers (USDA, 2022).
8.5.4  Connectivity and Infrastructure Constraints
Inadequate digital infrastructure, especially in rural regions, is a significant barrier 
to the adoption of precision farming (Kumar & Singh, 2023). Real-time data collec-
tion and analysis are hampered by inadequate internet connectivity and limited 
access to cloud computing (European Commission, 2022). Investments in 5G net-
work deployment, edge computing integration, and broadband expansion are cru-
cial to overcoming these obstacles (Menon et  al., 2025). Precision agricultural 
technology adoption will be greatly aided by improving rural connectivity through 
cutting-edge digital infrastructure (Bwambale et al., 2025).
V. Pandit et al.


---

171
8.5.5  Barriers to Adoption in Developing Countries
Problems because of poverty, transportation not having good infrastructure, not 
enough money, and the resistance to technology were due to the developing coun-
tries (FAO, 2021). The lack of equipment such as high-quality sensors and IoT 
devices for precision farming (Zhou et al., 2025) is a widening digital divide. The 
reverse process, taking into account local agricultural technology production of 
parts and programs, and creating farmer organizations, are all methods that can 
encourage increased technological acceptance (Sankarasubramanian, 2025). A 
cheaper option is mobile precision farming apps, and this is a means of giving small 
farmers by offering them real-time data analytics without spending huge money on 
equipment (Khan et al., 2024).
8.5.6  Case Studies on Challenges and Limitations of Precision 
Agriculture Adoption
8.5.6.1  Case Study: Challenges of Precision Agriculture Technology 
Adoption in Tumkur District, India
8.5.6.1.1  Background
Precision Agriculture (PA) comes up as a new approach from the traditional level of 
farming, but at the same time its practice is quite high in some Andhra Pradesh 
regions and very low in other regions. This case study addresses the Tumkur District, 
Karnataka, India, where pa practices are hampered most by smallholder farmers.
8.5.6.1.2  Methodology
One of the approaches was the conducting of a survey among the 203 farmers that 
belonged to various landholding classes and were either educated or not. The farm-
ers were given introductory sessions followed by the display of PA videos and dis-
cussion sessions where the information was collected through structured 
questionnaires.
8.5.6.1.3  Findings
Among the main difficulties (Table 8.1) there have been:
•	 Small Landholdings: The area of 67% or, in other words, two-thirds of the 
whole farmers made it clear that they believed agriculture technology was incom-
patible with small-sized farms.
8  Precision Agriculture in the Era of Technological Advancement


---

172
Table 8.1  Challenges of PA 
adoption in Tumkur
Challenge
Percentage of farmers affected
Small landholdings
67%
Lack of technical knowledge
55%
Financial constraints
60%
Lack of digital literacy
45%
•	 Lack of Technical Knowledge: Each of 55% of the farmers among the whole 
surveyed lot kept repeating the fact that the breakthrough of the PA tools, e.g. 
GIS, and IoT-based sensors, to operate were highly the reason they lacked the 
expertise.
•	 Financial Constraints: As many as 60% of farmers identified the lack of money, 
that is, the high costs factor as the most serious barrier to speed up the process of 
environmental change.
•	 Low Digital Literacy: Only 45% of the farmers not having any computer skills 
before are here to celebrate, the majority are still planning to go digital.
8.5.6.1.4  Recommendations
•	 Implement subsidized technology leasing programs.
•	 Conduct PA training sessions in local languages.
•	 Develop government-backed credit schemes for PA adoption.
8.5.6.2  Case Study: High Costs and Technical Barriers 
in Indian Agriculture
8.5.6.2.1  Background
The financial feasibility of PA adoption remains a critical concern for Indian farm-
ers. This study assesses the impact of investment costs versus benefits.
8.5.6.2.2  Methodology
Data was collected from agricultural cooperatives, input suppliers, and technology 
providers. The study analyzed the cost distribution of PA tools and their adop-
tion rates.
8.5.6.2.3  Findings
•	 Equipment Costs (Fig. 8.4.):
	– Yield monitors: INR 1.5–2 lakhs per unit.
V. Pandit et al.


---

173
Fig. 8.4  Cost distribution of PA technologies
	– Drone-based monitoring: INR 3–5 lakhs per farm.
	– IoT-enabled sensors: INR 5000–20,000 per hectare.
•	 Infrastructure Gaps:
	– Only 45% of rural India had stable internet connectivity.
	– Awareness about PA technologies was low (38%).
8.5.6.2.4  Recommendations
•	 Provide PA technology subsidies for smallholder farmers.
•	 Develop AI-driven advisory apps to reduce dependence on expensive 
consultants.
8.5.6.3  Case Study: Digitalization of Agriculture and Connectivity 
Barriers in India
8.5.6.3.1  Background
The application of new technologies in the digitalized agriculture sector, such as AI, 
IoT, blockchain is still in the early stage of development in India. The use of digita-
lization makes the farming experience easier and improves its performance, includ-
ing the use of digital tools that involve AI, IoT, and blockchain in Indian agriculture 
(Table  8.2). The main problem here is that communication issues are the main 
impediment to the wide-scale use of the technologies.
8  Precision Agriculture in the Era of Technological Advancement


---

174
Table 8.2  Digital adoption barriers
Barrier
Percentage of farmers affected
Lack of internet access
60%
Low awareness of digital tools
50%
High cost of AI-driven PA solutions
70%
8.5.6.3.2  Methodology
The rural infrastructure used in the pilot digital PA test was primarily provided by 
the national government. Questionnaires were administered to farmers and agritech 
companies.
8.5.6.3.3  Findings
•	 Internet Accessibility: Most of the farmers in the region—60% of them—did 
not have the necessary mobile coverage to get more reliable internet.
•	 Cloud Computing Adoption: At 15%, there is a really low number of agricul-
tural enterprises that have adopted cloud-based technologies.
•	 Digital Awareness: There were only 20% of farmers who had the necessary 
knowledge of technologies, as such farm management software. AI was the 
cause for the cost above what 70% of the smallholders could afford technology 
for being wireless
8.5.6.3.4  Recommendations
•	 Expand 5G connectivity in rural areas.
•	 Introduce low-cost cloud-based PA software.
8.5.6.4  Case Study: Drone Technology for Sustainable Agriculture
8.5.6.4.1  Background
Drone technology in agriculture is developing, especially in pest control, crop mon-
itoring, and irrigation management (Fig. 8.5). Nevertheless, adoption remains lim-
ited due to financial and technical constraints.
8.5.6.4.2  Methodology
The study compared the costs and benefits of drone farmers versus the traditional 
ones that relied on traditional methods.
V. Pandit et al.


---

175
Fig. 8.5  ROI on drone adoption
8.5.6.4.3  Findings
Financial Constraints
•	 Drone costs: INR 5–10 lakhs per unit.
•	 98% of smallholder farmers could not afford drones without subsidies.
Technical Barriers
•	 Lack of training programs for drone operation.
•	 Certain regulations do not allow the use of drones in some areas.
8.5.6.4.4  Recommendations
•	 Provide government-subsidized drone leasing models.
•	 Conduct regional training programs for farmers on drone operation.
8.5.6.5  Case Study: Cybersecurity and Data Privacy Risks 
in Precision Agriculture
8.5.6.5.1  Background
while India is on the way through digitalization, the still existing cybersecurity and 
privacy issues continues to be a huge problem (Table 8.3).
8  Precision Agriculture in the Era of Technological Advancement


---

176
Table 8.3  Cybersecurity 
risks in digital agriculture
Risk factor
Potential impact
Lack of encryption
Unauthorized data access
Weak regulations
Misuse of farmer data
Limited farmer control
Data privacy violations
8.5.6.5.2  Methodology
The two-wheeler industry’s data was obtained from technology companies, govern-
ment reports, and farmer cooperatives.
8.5.6.5.3  Findings
Data Security Concerns
•	 30% of farm management platforms had hazard free security.
•	 The result could be unauthorized acquisition of data and its’ misuse by 
corporations.
Policy Gaps
•	 There is none of the kinds of security infrastructure for cybersecurity practices.
•	 There was no involvement of famers in dealing with the data that was generated 
for Precision Agriculture.
8.5.6.5.4  Recommendations
•	 Implement blockchain-based encryption frameworks.
•	 Establish data ownership laws to protect farmers’ information.
8.5.6.6  Conclusion
The case studies point out the key barriers in PA implementation that include:
•	 High capital requirements that limit the access of smallholders.
•	 Technical expert gap which is due to slow learning.
•	 Infrastructure constraints like connectivity and cloud computing are first with the 
most issues.
•	 Cybersecurity and data privacy threats with non-compliance to the law are the 
most common issues.
•	 The concern is the lack of government measures for financial aid and training.
V. Pandit et al.


---

177
8.5.6.7  Policy Recommendations
	1.	 Extend financial support to include such things as subsidies, tax breaks, and leas-
ing models.
	2.	 Strengthen the digital infrastructure of rural areas for IoT and AI adoption.
	3.	 Establish education programs on PA technology to involve the farmer.
	4.	 Introduce more secure cybersecurity policies to farm data management and 
utilization.
Precision Agriculture has the potential of totally transforming the way agriculture 
is done, but dealing with these problems is of utmost importance in the sectors of 
sustainable and inclusive growth in the sector.
8.6  Future Trends and Innovations in Precision Agriculture
The rapid advancements in technology are transforming the agricultural sector, 
making precision agriculture (PA) a crucial component of modern farming. 
Emerging technologies such as artificial intelligence (AI), the Internet of Things 
(IoT), quantum computing, blockchain, and gene editing are revolutionizing the 
way agricultural practices are conducted. These innovations enhance productivity, 
reduce resource wastage, and contribute to sustainable farming. This section 
explores key technological advancements and their potential impact on the future of 
precision agriculture.
8.6.1  Advancements in Artificial Intelligence 
for Precision Agriculture
Artificial Intelligence is playing a key role in precision agriculture by automated 
approaches, optimization of resource allocation, and data-driven predictions (Shah 
& Patel, 2021). Real-time insights are generated with the help of AI-backed prod-
ucts, which process big amounts of data gathered from drones, satellites, and farm 
sensors (Zhang et al., 2020). AI and machine learning are becoming a more sus­
tainable choice than conventional agriculture since they are implemented in pest 
diagnosis, crop health evaluation, and yield forecasting (Kamilaris & Prenafeta-
Boldú, 2018).
8  Precision Agriculture in the Era of Technological Advancement


---

178
8.6.2  IoT Innovations and Smart Farming
The introduction of the Internet of Things (IoT) into the fields has greatly changed 
the process of farm real-time monitoring, with the help of smart sensors that moni-
tor the temperature, the nutrient levels, and the soil moisture (Dlodlo & Kalezhi, 
2015). Data is delivered to cloud-based platforms by these Internet of Things-­
triggered sensors which in turn provide farmers with the newly discovered and use-
ful information that reduces input costs and increases water efficiency (Verdouw 
et al., 2016). The target of the upcoming IoT advancements is creating fully self-­
sufficient sensor networks. They can self-calibrate and adapt to environmental 
changes, thus smart farming techniques will become more efficient (Jayaraman 
et al., 2016).
8.6.3  Quantum Computing in Agricultural Optimization
The technique of modeling and optimization in agriculture, with the help of quan-
tum computing can be a breakthrough (Cao et al., 2021). Quantum algorithms could 
be the qualified tool to predict the climate change, to study the genetics of crops, and 
to allocate the resources by gauging intricate datasets (Orús et al., 2019). The on-­
going study is investigating quantum-enabled AI solutions to precision farming in 
real-time as these are still in the inception phase. The algorithms are intended to 
have significant positive effects on the decision-making process in fields like genetic 
crop engineering and climate prediction.
8.6.4  Blockchain for Secure Agricultural Transactions
Precision Agriculture (PA) is aimed at farming efficiently with fewer resources and 
less harmful impacts on the environment, and it is a solution that comes out of 
indicative resources. Despite numerous benefits, one of the most serious challenges 
is the widespread adoption of the technology due to high costs and a lack of techni-
cal expertise. The challenges include high costs, lack of technical expertise, cyber-
security risks, connectivity issues, and barriers in developing countries. The 
obstacles to consider for the sustainable growth of PA technologies are the high 
costs of production, the shortage of skilled workers and the cybersecurity risks. The 
growth of the internet to include agricultural goods and services as trading plat-
forms is twenty-first century technology, created by a secure and distributed ledger 
that employs cryptographic security to escape fraud and other dishonest practices 
and thereby to compete reliably. It does this by the use of blockchain technology 
that uses something called public ledger technology which not only holds farmers, 
processors, and retailers accountable for the production of their produce but also 
V. Pandit et al.


---

179
tracks the entire production chain up to the final consumer (Tian, 2016). The block-
chain technology also can connect to the PA system and keep the information from 
being accessed by unintended people. Apart from the above technologies, other 
emerging technologies, the use of nanotechnology in particular can be instrumental 
in the delivery of nutrients.
8.6.5  Synthetic Biology and Gene Editing 
in Precision Farming
Indeed, scientists are progressively relying on synthetic biology to engineer climate-­
resilient and nutritious crop varieties capable of increasing diversification in crop 
fields and are actually promoting food security. Crop variants defense to infectious 
diseases and pests is made possible through the usage of advanced technologies like 
CRISPR technology. These developments are also potential means of allaying food 
insecurity and reducing the dependence on chemical fertilizers (Jaganathan 
et al., 2018).
8.6.6  Emerging Research Areas in Precision Agriculture
To create weather-resilient crops, it is still necessary to combine new techniques 
such as gene edition with already existing ones such as blockchain and nanotechnol-
ogy. One of the new areas that technology touches on is being passed to AI and 
robotics sector where autonomous farms are a reality and hence will need little help 
from man (Shamshiri et al., 2018). In addition, the development of edge computing 
is making the latency of PA applications shorter and helping with the decision-­
making through data (Anagnostopoulos et al., 2020).
8.7  Policy and Economic Implications
Precision agriculture is the implementation of innovative policies and economic 
strategies, which has taken a step towards increasing production sustainability. To 
facilitate the spread of precision agriculture, governments should be engaged in 
nurturing policies and reservations through types of financial incentives, research, 
and technology development (Fig. 8.6). The main focus on the economics during 
the decision-making stage is if the initial investment in precision agriculture tech-
nology is high. However, long-term benefits such as increased efficiency, higher 
yields, and reduced resource wastage make PA a profitable investment. Policies 
must also address issues like data privacy, farmer education, and fair access to tech-
nological resources to ensure equitable benefits across different agricultural sectors.
8  Precision Agriculture in the Era of Technological Advancement


---

180
Fig. 8.6  Policy and economic implications in PA
8.7.1  Government Initiatives for Precision 
Agriculture Adoption
Precision agriculture (PA) became popular worldwide via the support from the gov-
ernment. Many countries operate programs that support precision agriculture suc-
cessfully, for instance, with the help of precision agriculture, modern agricultural 
methods are now being used (Gebbers & Adamchuk, 2010). Europe has the so-­
called Common Agricultural Policy (CAP), which has implemented a variety of 
financial incentives and grants to inspire and the require technological innovation in 
agriculture among member states (European Commission, 2021). On the other 
hand, in the United States, the Precision Agriculture Initiative called for by the 
U.S. Department of Agriculture provides a budget-based resource for agricultural 
research and technology integration.
V. Pandit et al.


---

181
8.7.2  Financial Incentives and Subsidy Programs
One of the methods utilized to scale down the technological gaps in agriculture is 
the use of tax breaks and subsidies, and that’s why many countries are now taxing 
and subsidizing farmers who adopt precision agriculture (Lowenberg-DeBoer & 
Erickson, 2019). The Pradhan Mantri Krishi Sinchayee Yojana (PMKSY) of India 
lays out a funding scheme for small farmers to purchase precision water manage-
ment systems and get free technical support (Government of India, 2020). On the 
other hand, China has initiated the provision of funds for developers of smart 
machinery used for crops and aerial systems for monitoring boundaries, which in 
turn leads to a more rapid PA deployment schedule. The community-scale interven-
tion in India (PMKSY) and the Common Agricultural Policy of the European Union 
are some obvious examples of how farmers benefit from subsidies in precision 
agriculture.
8.7.3  Economic Viability of Precision Agriculture
It is found in the logic of efficiency, but one might spend a huge capital asset of the 
farm to make the project successful. When it comes to different areas and species, 
the effect of the return on investment (ROI) varies, but the main positives are reduced 
expenses, gained production yield, and diminishing environmental impact fees 
(Schimmelpfennig, 2016). According to reports from agricultural companies, evi-
dence suggests that precision irrigation and VRT, by customizing irrigation prod-
ucts, can increase farmers’ profitability of tomatoes by 20% or much more (Basso 
& Antle, 2020). Adoption of precision agriculture is also a means to achieving a 
return on investment in the aspect of the cash flow, and the profitability of high-­
value crops for the period of 3–5 years is particularly noticed.
8.7.4  Policy Recommendations for Global PA Implementation
To promote the widespread adoption of precision agriculture, policymakers should:
•	 Develop financial assistance programs tailored to support small-scale farmers in 
acquiring PA technologies.
•	 Foster public-private partnerships to drive research and innovation in precision 
farming.
•	 Establish regulatory standards for data collection, security, and usage in PA 
systems.
•	 Expand digital infrastructure in rural areas to facilitate IoT-enabled smart farm-
ing solutions.
•	 Strengthen educational initiatives to enhance farmers’ technical knowledge and 
PA literacy (Fig. 8.6).
8  Precision Agriculture in the Era of Technological Advancement


---

182
8.8  Conclusion and Recommendations
8.8.1  Summary of Key Findings
By employing such technology as machine learning, big data, the Internet of Things 
(IoT) and artificial intelligence (AI) to upgrade sustainability and resource effi-
ciency, precision agriculture (PA) has completely altered the landscape of modern 
farming (Wolfert et  al., 2017). The consolidated advancement of the automated 
farming, real-time monitoring, and predictive analytics technologies has made it 
possible to lessen input waste (Table 8.4), raise crop yields, and reduce the failures 
of predictive farming (Gebbers & Adamchuk, 2010). Moreover, the world’s leading 
agriculture companies have made strides to completely transform the agricultural 
sector while preserving the environment and providing food security (FAO, 2021). 
However, the existence of strong legislative framework coupled with infrastructural 
development are preconditions for agriculture to move into the broad adoption stage 
(Zhang et al., 2020).
8.8.2  Future Research Directions
The agriculture sector could be benefited from the development of cost-effective PA 
systems for smallholder farmers, access to digital infrastructure in rural areas, and 
the utilization of AI-powered apps that predict disease and pest onset. Among other 
things, in view of the environmental changes, research on gene editing to develop 
plants thereby turning them into weather resistant crops should also be prioritized. 
Traceability with the aid of blockchain technology and quantum computing for 
farming data analysis are two more important research areas in the world of agricul-
ture is still in the phase of seeking advancements. Towards that end, AI-based dis-
ease prediction models and low-cost agriculture technologies will be the main 
priorities (Shamshiri et al., 2018).
8.8.3  Policy Recommendations
The collection of funds through financial contingencies may prevent the burden 
from being borne primarily at the onset and make the product market faster (World 
Bank, 2020). One of the key factors of these financial incentives is the small-scale 
farmers participatory approach that the government should take in implementing 
these incentives so that these farmers are able to leverage the appropriate suitable 
technologies (Lowenberg-DeBoer & Erickson, 2019). One of the main impedi-
ments in the development of agricultural sector is inadequate digital infrastructure 
and broadband connectivity in rural areas (European Commission, 2021). Therefore, 
V. Pandit et al.


---

183
Table 8.4  Key findings from referenced studies
Study
Key data & findings
Technologies/
methods used
Impact
Anderson and Johnson 
(2021)
AI-powered predictive 
models improved yield 
forecasting by 92% 
accuracy in trials on wheat 
and corn farming
AI, Machine 
Learning, 
Predictive 
Models
Enhanced farm 
planning, reduced 
losses due to weather 
uncertainties
Bongiovanni and 
Lowenberg-DeBoer 
(2020)
Adoption of variable rate 
technology (VRT) led to a 
30% reduction in 
fertilizer use and 25% 
increase in efficiency
VRT, IoT 
sensors, GIS
Improved ROI, 
reduced environmental 
impact
Bwambale et al. (2025)
Model predictive control 
(MPC) irrigation systems 
reduced water consumption 
by 35% while maintaining 
yield levels in rice farms
AI, IoT-based 
MPC systems
Efficient water use, 
reduced costs in 
water-scarce regions
European Commission 
(2022)
EU’s common agricultural 
policy (CAP) provided €15 
billion in funding for PA 
technology adoption 
between 2019 and 2022
Policy review, 
financial models
Increased PA 
adoption, especially in 
precision irrigation 
and automated 
machinery
FAO (2021)
Digital agriculture helped 
improve global food 
security by enhancing 
farm productivity by 
20%
AI, IoT, Robotics Reduced food 
wastage, optimized 
resource use
Khan et al. (2024)
AI-powered crop 
monitoring showed 90% 
accuracy in detecting 
early-stage crop diseases
AI, Computer 
Vision
Early detection 
reduced disease-­
related yield losses by 
40%
Kumar and Singh 
(2023)
IoT-driven irrigation 
reduced water usage in 
Indian rice farms by 40% 
while maintaining or 
increasing yields
IoT sensors, 
Cloud 
Computing
Significant savings on 
water resources
Menon et al. (2025)
UAV-based multispectral 
imaging identified crop 
stress with an 85% success 
rate, allowing early 
intervention
Drone imaging, 
GIS mapping
Increased precision in 
pesticide and fertilizer 
application
Mohanty et al. (2025)
AI-powered robotic 
weeders reduced herbicide 
use by 50% while 
maintaining weed control 
efficiency
YOLOv5-based 
machine learning
Cost savings, reduced 
environmental 
pollution
(continued)
8  Precision Agriculture in the Era of Technological Advancement


---

184
Table 8.4  (continued)
Study
Key data & findings
Technologies/
methods used
Impact
Sankarasubramanian 
(2025)
AI-based predictive models 
improved farm productivity 
by 30%, optimizing 
fertilizer and irrigation use
AI-based 
optimization
Higher crop yield, 
reduced costs
USDA (2022)
PA adoption in the US 
increased by 35% in large 
farms from 2018 to 2022, 
largely due to government 
initiatives
Policy analysis
Growth in PA 
technology usage, 
reduced costs
Vullaganti et al. (2025)
AI-driven soil nutrient 
analysis increased fertilizer 
efficiency by 25%, 
reducing over-application
AI, IoT-based 
soil analysis
Improved soil health, 
better resource 
efficiency
Zhang and Wang 
(2021)
Blockchain improved food 
traceability, reducing fraud 
in the supply chain by 60%
Blockchain, 
Smart Contracts
Increased consumer 
trust, enhanced supply 
chain security
Zhou et al. (2025)
Remote sensing-based 
nitrogen monitoring 
reduced fertilizer wastage 
by 22%, optimizing crop 
nutrition
Satellite imagery, 
AI models
Improved nitrogen 
efficiency, better yield
the rural are as needs to be connected to the internet as rural areas must also be con-
nected the data that will be transmitted between machines (Fig. 8.6) (Zhang et al., 
2020). By the way, the platforms that will be used in the sector have to be easily 
upgraded in the case of the future (FAO, 2021). As well as the several companies of 
every EU country can be connected to the internet and use the different digital 
exchange platforms because the EU is a developed institution (European 
Commission, 2021). Moreover, the Standardized regulatory frameworks should be 
brought to the agri. There are multiple ways in which data is collected at the farm 
level (Lowenberg-DeBoer & Erickson, 2019) and, moreover, the variety of farms is 
very broad. These kinds of machines have to be technologically advanced such as 
using some of the Internet of things technologies which enable them to automati-
cally collect the data or instruction from the farmer. Regulatory authorities should 
eliminate the various tax uses and emissions (World Bank, 2020). The Term 
E-Government, in Other Words, Means the transformation of governments and the 
provision of valuable services to those citizens enabling good governance (United 
Nations, 2020). Furthermore, the ethical aspect of AI (artificial intelligence) in agri-
culture can be identified as a major factor that may encourage new farmers to adopt 
precision agriculture (Shamshiri et al., 2018). In the same approach, the govern-
ments want to encourage international cooperation in the agriculture sector. 
Therefore, they want to provide the means of transferring knowledge and exchange 
in the future with different countries through research and technology so that every-
one can be a part of the development of agriculture One of the other major aspects 
of the adoption.
V. Pandit et al.


---

185
References
Anagnostopoulos, I., Zaslavsky, A., Medvedev, A., & Khoruzhnikov, S. (2020). Edge computing 
for precision agriculture: A review. Computers and Electronics in Agriculture, 165, 104943.
Anderson, M., & Johnson, R. (2021). The role of AI in modern agriculture: Case studies and future 
prospects. Springer.
Basso, B., & Antle, J. (2020). Digital agriculture to design sustainable agricultural systems. Nature 
Sustainability, 3(4), 254–256.
Bongiovanni, R., & Lowenberg-DeBoer, J. (2020). Precision agriculture: A comprehensive review 
of technological advances and economic implications. Journal of Precision Agriculture, 
25(3), 45–62.
Bwambale, E., et al. (2025). A review of model predictive control in precision agriculture. Smart 
Agricultural Technology, 10.
Cao, Y., Zhao, Y., Li, X., & Xu, J. (2021). Quantum computing and its applications in agriculture. 
Quantum Information Processing, 20(3), 88–102.
Dlodlo, N., & Kalezhi, J. (2015). The Internet of Things in agriculture for sustainable rural devel-
opment. In International conference on emerging trends in networks and computer communi-
cations (pp. 13–18).
European Commission. (2021). The common agricultural policy at a glance.
European Commission. (2022). Common agricultural policy and its role in promoting precision 
farming. EU Agricultural Policy Reports.
FAO. (2021). Digital agriculture: The future of farming. Food and Agriculture Organization of the 
United Nations.
Gebbers, R., & Adamchuk, V.  I. (2010). Precision agriculture and food security. Science, 
327(5967), 828–831.
Government of India. (2020). Pradhan Mantri Krishi Sinchayee Yojana (PMKSY).
Jaganathan, D., Ramasamy, K., Sellamuthu, G., Jayabalan, S., & Venkataraman, G. (2018). 
CRISPR for crop improvement: An update review. Frontiers in Plant Science, 9, 985.
Jayaraman, P. P., Yavari, A., Georgakopoulos, D., Morshed, A., & Zaslavsky, A. (2016). Internet 
of things platform for smart farming: Experiences and lessons learned. Sensors (Basel), 
16(11), 1884.
Kamilaris, A., & Prenafeta-Boldú, F. X. (2018). Deep learning in agriculture: A survey. Computers 
and Electronics in Agriculture, 147, 70–90.
Khan, A. T., Jensen, S. M., & Khan, A. R. (2024). Advancing precision agriculture. In Artificial 
intelligence in agriculture. New India Publishing Agency.
Kumar, S., & Singh, P. (2023). IoT and smart farming: Revolutionizing agriculture through data-­
driven approaches. Journal of Agricultural Technology, 12(4), 120–134.
Lowenberg-DeBoer, J., & Erickson, B. (2019). Setting the record straight on precision agriculture 
adoption. Agricultural Systems, 173, 10–12.
Menon, B. K., et al. (2025). Critical regions identification using drones. Results in Engineering, 
25(7), 104081.
Mohanty, T., et al. (2025). Smart robotic system guided with YOLOv5-based machine learning. 
Computers and Electronics in Agriculture, 231, 110032.
Orús, R., Mugel, S., & Lizaso, E. (2019). Quantum computing for finance: Overview and pros-
pects. Reviews in Physics, 4, 100028.
Sankarasubramanian, P. (2025). Enhancing precision in agriculture: A smart predictive model for 
IoT-based optimization. Smart Agricultural Technology, 10, 100749.
Schimmelpfennig, D. (2016). Farm profits and adoption of precision agriculture (Economic 
Research Service Report). USDA.
Shah, D., & Patel, P. (2021). Artificial intelligence in agriculture: A comprehensive survey. 
Artificial Intelligence Review, 54(4), 2455–2490.
Shamshiri, R. R., Weltzien, C., Hameed, I. A., Yule, I. J., & Grift, T. E. (2018). Research and devel-
opment in agricultural robotics: A perspective. Field Robotics, 35(1), 138–156.
8  Precision Agriculture in the Era of Technological Advancement


---

186
Tian, F. (2016). An Agri-food supply chain traceability system for China based on RFID & 
Blockchain Technology. In 13th international conference on service systems and service man-
agement (pp. 1–6).
United Nations. (2020). E-government survey 2020: Digital government in the decade of action 
for sustainable development. UN.
United States Department of Agriculture (USDA). (2022). Precision agriculture initiative and 
adoption trends. USDA Reports.
Verdouw, C. N., Beulens, A. J. M., Trienekens, J. H., & Wolfert, S. (2016). IoT in Agrifood supply 
chains: A review of uses and potentials. Computers in Industry, 89, 121–132.
Vullaganti, N., et  al. (2025). Precision agriculture technologies for soil nutrient management. 
Artificial Intelligence in Agriculture, 15, 147–161.
Wolfert, S., Ge, L., Verdouw, C., & Bogaardt, M. J. (2017). Big data in smart farming – A review. 
Agricultural Systems, 153, 69–80.
World Bank. (2020). Financing sustainable agriculture: The role of public and private sector 
investment. World Bank.
Zhang, Y., & Wang, L. (2021). Blockchain applications in agriculture: Ensuring transparency and 
efficiency in supply chains. Computers and Electronics in Agriculture, 187, 106279.
Zhang, M., Yang, L., Wang, X., & Li, H. (2020). Digital agriculture and rural informatization: 
Present status and future directions. Journal of Rural Studies, 75, 102–110.
Zhou, Y., et  al. (2025). Integrating remote sensing for nitrogen management. Computers and 
Electronics in Agriculture, 230, 109829.
V. Pandit et al.
