# Chapter 3: Pest and Disease Management Through Precision Approaches

*Source: AI & Data Sciences for PA, pages 46-65*

39
© The Author(s), under exclusive license to Springer Nature Switzerland AG 2026
S. Fiaz et al. (eds.), Artificial Intelligence and Data Sciences for Precision 
Agriculture, https://doi.org/10.1007/978-3-032-12770-9_3
Chapter 3
Pest and Disease Management Through 
Precision Approaches
Muzamil Abbas, Nadia Sarwar, Shan Hussain, Talha Nazi, Javeria Aftab, 
Sarmad Saif, Muhammad Jafir, and Jam Nazeer Ahmad
Abstract  In recent years, there has been an increasing interest in the application of 
precision agriculture techniques to improve crop health management, with AI, data 
science, and advanced sensor technologies playing a vital role in this transformative 
process. The traditional overreliance on broad-spectrum chemical pesticides is criti-
cally threatened by environmental degradation, pest resistance, and socio-economic 
inequities. The combination of remote sensing, IoT networks, machine learning, 
robotics and autonomous systems makes precision approaches possible for early 
detection, real-time monitoring and targeted interventions. Case studies illustrate 
successful pursuits in areas like reduced fungicide use in the vineyards of France 
and AI-driven management of fall armyworm outbreaks in Sub-Saharan Africa. 
Artificial Intelligence (AI) based DSS (Decision Support Systems) integrate and 
interpret diverse data streams to generate actionable insights for decision-making 
M. Abbas (*) · N. Sarwar · S. Hussain · M. Jafir 
Department of Ecology, School of Resources and Environmental Engineering, Anhui 
University Hefei, Hefei, Anhui, China
e-mail: abbas@stu.ahu.edu.cn; nadia@stu.ahu.edu.cn; shanhussain7212@gmail.com;  
m.jafir@uaf.edu.pk 
T. Nazi 
Centre for Agriculture and Bioscience International (CABI), Rawalpindi, Punjab, Pakistan
e-mail: talha23december@gmail.com 
J. Aftab 
Department of Plant Protection, Muhammad Nawaz Shareef University of Agriculture, 
Multan, Pakistan
e-mail: jaweryaaftab32@gmail.com 
S. Saif 
Department of Plant Protection, Faculty of Agricultural Sciences, Ghazi University,  
Dera Ghazi Khan, Punjab, Pakistan
e-mail: sarmadsaif2000@gmail.com 
J. N. Ahmad 
Department of Entomology, Faculty of Agriculture, University of Agriculture,  
Faisalabad, Punjab, Pakistan
e-mail: jam.ahmad@uaf.edu.pk


---

40
processes, and drones and ground robots allow infrastructure bound for site-specific 
treatments, supporting the reduced utilization of chemicals and lowering environ-
mental hazards. However, technical barriers remain—such as data interoperability, 
sensor reliability, and computational demands—as well as ethical issues and policy 
gaps. The chapter underlines the importance of interdisciplinary collaboration to 
address socio-economic disparities and facilitate scalable adoption. New technolo-
gies like quantum computing, CRISPR-based crop engineering, and edge comput-
ing provide better predictive analytics and operational efficiency. Precision 
agriculture would be a solution to mitigate climate-driven pest dynamics and ensure 
food security globally by integrating the best in class innovation while maintaining 
ecological and economic sustainability.
Keywords  Precision agriculture · Artificial intelligence · Pest and disease 
management · Remote sensing · Sustainable farming
3.1  Introduction
Management of insect pests and plant diseases is one of the biggest challenges cur-
rently facing modern agriculture, as the rise of invasive species, emergence of new 
pathogens and climate-driven changes to pest life histories are combining to exert 
dramatic effects on global crop yields, food security and the economy. Over the past 
few years, even the FAO 2023 assessments are out, highlighting the massive crop-
ping losses to farmers globally to these outbreaks of insects like fall armyworm, 
fungal infections like rust diseases and bacterial infestations which have shield 
magnitudes of millions of dollars economic losses (Meurisse et al., 2024; Overton 
et al., 2021). Conventional management strategies, which have been historically 
based on the heavy application of chemical pesticides and broad-spectrum fungi-
cides, face significant limitations today not only due to the development of resistant 
strains in pests and pathogens but also because of the collateral damage suffered by 
non-target species, soil health and the surrounding ecosystem (Tudi et al., 2021; 
Zhou et al., 2025). Further, in several parts of the world, excessive dependence on 
chemical controls has initiated a vicious cycle; with repeated applications giving 
rise to environmental imbalances, loss of biodiversity (Naz & Abbas, 2023) and 
even declining water quality in adjacent aquatic systems (Fig. 3.1). Additionally, the 
worldwide agricultural community has not only faced major economic damage, 
especially for smallholder farmers who do not have the means to pay for rising pes-
ticide prices and other chemical inputs, but has also experienced extreme shifts in 
climate patterns, which lend themselves to repeated pest pressure. These converging 
pressures highlight the urgent need for alternative management approaches that are 
both ecologically and economically sustainable. Traditional approaches, as relevant 
as they once may have been, have now become obsolete due to the dynamic nature 
of pest life cycles and drastic shifts in surrounding climatic conditions it has become 
a call for innovative practices (Shang et al., 2024).
M. Abbas et al.


---

41
Fig. 3.1  Research on chemical pollution remains largely disconnected from ecological literature. 
(Sylvester et al., 2023)
This chapter presents the numerous challenges: the pressing need to reduce crop 
losses and secure food surpluses for an increasingly populous world; and the longer-­
term need for environmental restoration through lower chemical inputs and reduced 
adverse ecological effects. So, as we look over the global landscape, it is clear that 
we need a change in paradigm—a shift from the reactive, one-size-fits-all response 
to a more granular, data-driven approach that makes use of state-of-the-art technolo-
gies to monitor, forecast, and counter pest and disease outbreaks with scalpel-like 
precision. Science plays a significant role in this respect; innovative findings and 
treatments have the potential to quell current waves of infection, but these must be 
developed in tandem and with consideration of already existing traditional knowl-
edge to ensure not just a response to states of emergency (Juma & Yee-Cheong, 
2005), but resilient strategies for the constantly changing nature of health emergen-
cies in the future (Rajapaksha et al., 2022). The complexity of pest ecosysems, 
along with the wide range of socio-economic and environmental factors that drive 
disease dynamics, warrants a multidisciplinary approach that brings together mul-
tiple disciplines (Donatelli et al., 2017; Larsen & Noack, 2021). Ultimately, such 
3  Pest and Disease Management Through Precision Approaches


---

42
integration, which leverages the power of artificial intelligence and data sciences, 
change pest management from a blunt instrument into a finely-tuned, precision tool. 
Getting to the bottom of these existential global challenges is where this chapter 
starts, outlining the failures associated with a conventional approach while transi-
tioning the discourse to how precision agriculture represents a more robust, sustain-
able and effective pathway to confront the global threat of pests and diseases.
3.1.1  The Role of Precision Agriculture in Modern 
Pest Management
With growing challenges posed by pests and diseases, precision agriculture is an 
innovative movement which involves using new age technologies along with old 
farming techniques to revolutionizes’ efficiency and sustainable farming. Precision 
pest management (PPM) is perhaps the best embodiment of the central tenet of 
precision agriculture, which aims to adjust interventions based on specific field con-
ditions such that inputs including pesticides and water are delivered in exact quan-
tity, at exact location and at exact timing (Natikar et al., 2020). This precision way 
provides the best crop protection while avoiding unnecessary contact with the atmo-
sphere and superfluous chemicals. Precision agriculture uses advances in artificial 
intelligence, machine learning and data analytics to enable farmers to monitor crop 
health in near real-time, analyze complex datasets from various sources and to make 
informed decisions that improve overall field management. The holistic strategy is 
centered around the fusion of high-resolution remote sensing data, advanced sensor 
networks, and predictive models that work in concert to provide an unmatched 
understanding of crop performance and pest dynamics (Yu et al., 2025). In practice, 
precision agriculture turns an array of data—from weather patterns and soil mois-
ture levels to the historical incidence of pests—into actionable information for field 
operations (Akhter & Sofi, 2022; Farooq et  al., 2019; Khanna & Kaur, 2019). 
Overall, the synergistic deployment of these technologies results in a dynamic deci-
sion support system (DSS) that identifies initial signs of stress of crops, predicts risk 
zones for potential outbreaks, and prescribes optimal site-specific control measures 
that minimize the impact before critical damage occurs. Additionally, this fusion of 
AI and data sciences with agronomic domain knowledge leads to a better compre-
hension of complex interactions in the agroecosystem. This combination improves 
the accuracy of predictions about pest behavior and disease spread while also mak-
ing the use of resources more efficient, matching the intervention strategies to the 
actual conditions found in the field rather than more general and broad-spectrum 
applications. This theme of battling pesticide resistance really underscores the sym-
biosis of precision ag and sustainable farming practices. Precision agriculture low-
ers selection pressure typically responsible for development of resistant pest 
populations through variable-rate applications and targeted interventions (Getahun 
et al., 2024). Moreover, these strategies also enhance environmental sustainability 
by minimizing chemical runoff and protecting beneficial species that are essential 
M. Abbas et al.


---

43
for natural pest control. Precise agriculture has such potential, which we have 
explore in a bit more depth in this chapter, but it is important to state that the appli-
cation of AI and data sciences, to use pest management as an example, is not just a 
predictive programmer technology update, it is a fundamental rethink of agricul-
tural processes. This rethinking has major consequences in terms of food security, 
environmental sustainability, and the long-term health of farming communities. The 
ability to manipulate data at scales never before imagined, augmented with sophis-
ticated computational models, is radically transforming the way agricultural prob-
lems are conceived and solved. Advances in sensor technology, satellite imagery 
and computational power continue to improve precision agriculture, creating oppor-
tunities for the development of better integrated, cost-effective and environmentally 
sustainable solutions to pest and disease management for the benefit of the environ-
ment and society.
3.2  Key Technologies Enabling Precision Pest and Disease 
Management—Remote Sensing, Imaging, 
and IoT Integration
Among those are some excellent and emerging technologies leading the way in 
modern precision pest management that have changed the way we monitor, control 
and manage our agricultural adversities (Fig. 3.2). With advancements in technol-
ogy, remote sensing and imaging have gone from rudimentary aerial photography to 
truly advanced tools such as multispectral and hyperspectral imaging methods that 
Fig. 3.2  Intelligent smart trap for monitoring and capturing the pests. (Ahmed et al., 2024)
3  Pest and Disease Management Through Precision Approaches


---

44
can sense minute changes in plant health that indicate disease or pest pressure well 
before observable symptoms are present. Nowadays we are assisted by satellites and 
unmanned aerial vehicles (UAVs) also known as drones, which provide high-­
resolution imagery enabling early interventions based on the spectral signatures of 
crops under stress enabling targeted release of either nutrients or chemical treat-
ments (Mohsan et al., 2023; Pajares, 2015). Through the analysis of the reflectance 
of light variations across multiple wavelengths, these systems are capable of identi-
fying areas of concern based on whether the vegetation is healthy or diseased. In 
parallel with these imaging advances, the rise of Internet of Things (IoT) sensor 
networks has further advanced collection of real-time data from the field. No longer 
only a soil-based temperature sensor, embedded sensors that can measure soil mois-
ture, ambient temperature, humidity and volatile organic compounds (VOCs) that 
plants release when under stress are critical in building a complete picture of field 
conditions.
Pheromones traps with the integration of IoT connectivity also prove to be an 
effective device to track all insect movements where populations of pests can be 
collected as real time data, followed by AI-based analysis that predict the trends of 
outbreaks (Kawakita & Sato, 2023; Velasco-Montero et  al., 2024). Collectively, 
these disparate technologies share a framework for precision agriculture in which 
remote sensing supplies the macro perspective (i.e., mapping fields, capturing large-­
scale phenomena) and IoT sensors deliver fine-grained, local data capturing the 
subtleties of microclimatic variation and soil characteristics. By synthesizing infor-
mation from these resources, complex models can be created that can predict with a 
high degree of accuracy how pests behave. The information continously collected 
by these systems also provides room for adaptive management strategies, allowing 
farmers to act quickly on new threats as they emerge. With large volumes of data 
streaming in from satellites, drones, and ground-based sensors to centralized plat-
forms, advanced analytical techniques (spanning from basic statistical methods to 
advanced machine learning algorithms) are available to interpret the data and iden-
tify signals or anomalies that may point towards undetected pests and diseases. The 
magic of this technology stack is about not being reactive anymore, moving toward 
a proactive management that is based upon predictive insights rather than historical 
observations alone. For example, a sudden change in the thermal signature of an 
area of a field, which is correlated with sensor readings of a sudden drop in soil 
moisture, may indicate early signs of a fungal outbreak, and targeted treatment can 
occur before the disease has a chance to spread. This degree of accuracy not only 
minimizes the use of indiscriminate pesticide sprays but also saves resources and 
safeguards non-target species. Also, the spatial and temporal resolution provided by 
these technologies resulted in the development of advanced mapping solutions that 
visualize pest risk areas near real-time. For agronomists and farmers, these maps act 
as important decision-support tools, revealing the areas of a field at risk and provid-
ing best practice guidance for the location of sensors, traps, and interventions 
(Gutiérrez et al., 2019; Rose et al., 2016). Consequently, the convergence of remote 
sensing, imaging and IoT sensor networks is transforming pest and disease manage-
ment into a data-rich profession that combines the strengths of observational 
M. Abbas et al.


---

45
technology with predictive analytics. This synergy is an instrument to enable resil-
ient agricultural systems that are more capable of facing the uncertainties of a 
changing climate and the evolving threats of pest resistance. Utilizing these tech-
nologies, modern agriculture can not just diagnose and detect problems even faster 
but also take precise, targeted action, doing as little environmental impact as possi-
ble while maximizing crop.
3.2.1  Machine Learning and Predictive Analytics
Leveraging strong data collection provided by remote sensing and IoT sensor net-
works, machine learning and predictive analytics applications take precision pest 
and disease management to the next level. Over the years, and especially with the 
emerging of advanced algorithms, particularly in the supervised learning domain, 
the great potential of harnessing this technology for diagnosis of crop diseases 
through image analysis became more apparent for researchers and practitioners 
alike (Verdhan, 2020; Alzubaidi et al., 2021; Sarker, 2021). For instance, CNNs 
were found to be successful in large dataset image classification including the Plant 
Village dataset to identify and diagnose plant diseases based on fine visual cues 
which might be imperceptible to the human eye. Because these deep learning mod-
els can identify complex patterns in leaf textures, colors, and lesions or their distri-
bution, they can provide a very accurate and rapid diagnosis. Machine learning is 
not only useful for image classification, but also plays an important role in detecting 
anomalies in crop health through the use of unsupervised clustering approaches. 
These approaches can identify distracting characteristics associated with deviations 
from normal growth patterns without needing pre-labeled data, allowing for early 
identification of stress factors that may not yet be visible. Time-series forecasting 
models, such as Long Short-Term Memory (LSTM) networks, when combined with 
predictive analytics, can be employed to effectively model the temporal dynamics 
of pest populations and disease spread. These models forecast risks of outbreaks 
with astonishing precision by crunching this historical information against real-time 
inputs from sensor networks and satellite imagery. This additional forecasting abil-
ity is key to strategically deploying timely interventions for farmers, by providing 
them with a heads-up about a potential pest invasion and allowing them to plan and 
targeted applications of biopesticides or other control measures pre-emptively 
before an outbreak occurs (Fig.  3.3). Additionally, combining machine learning 
with predictive analytics creates an iterative process that improves prediction accu-
racy over time as new information is introduced (Guru Prasad Selvarajan, 2019; 
Sghir et al., 2022). As these models adapt to changing field conditions, they get 
better and better at recognizing the earliest signs of stress, allowing a shift from 
reactive to anticipatory pest control. The knowledge generated by these analytical 
tools is not just theoretical; it translates directly to on-field decision support systems 
that suggest farmers what data-led interventions to make.
3  Pest and Disease Management Through Precision Approaches


---

46
Fig. 3.3  An intelligent monitoring system diseases and insect pests. (Li et al., 2022)
For example, the same way a model can predict a higher-than-normal probability 
of locust swarms in certain regions based on changing weather patterns and past 
infestation data, local agricultural authorities can issue early warning or coordinate 
with farmers to take preventative action. The combination effect of data collection 
activities and analytical modeling opportunities is further accelerated in the era of 
cloud computing and “super-computing” data processing platforms that enable the 
fast collection and processing of a huge variety of data (Rahmani et al., 2021). The 
ability to extract and process multi-dimensional datasets—ranging from hyperspec-
tral images to minute-by-minute sensor readings—now requires significant compu-
tational power that, due to recent technological advancements, are within reach to 
deploy these sophisticated models in resource-limited settings. On-site data analysis 
is now a reality through the arrival of edge computing which can minimize decision 
response times and enable nearly immediate tactics to counter potential threats. It is 
both the advancement of these technologies and the collaborative efforts of com-
puter scientists, agronomists, and data engineers, that continue to iterate upon them 
and broaden their use cases through all crops and climates (Attri et  al., 2024). 
Overall, those collaborations are crucial for ensuring the robustness and generaliz-
ability of the algorithms, as new pest species and disease vectors continue to arise. 
Indeed, the modern world of agriculture maybe malleable and this combination of 
machine learning with predictive analytics is improving the accuracy of pest and 
diseases management AND also changing the paradigm of whole agriculture deci-
sion-making (Padhiary et al., 2024a). These tools and technologies are generating 
an era of intelligent and predictive farming by converting big data into smart actions 
that is decreasing the use of chemicals for farming and helping in raising sustainable 
practices in agriculture all over the world (Mourtzinis et al., 2021).
M. Abbas et al.


---

47
3.3  AI-Driven Decision Support Systems (DSS)—Real-Time 
Monitoring and Alerts
Some of the most transformational axes for the implementation of AI in agricultural 
systems relate to AI-based decision support systems (DSS) that integrate a cocoon 
of heterogeneous data streams in real-time to monitor, detect, and send alerts of 
pathogen outbreaks (Abade et al., 2021; Attri et al., 2024). The heart of these sys-
tems is the assimilation of weather data, previous patterns of outbreaks, and near-­
field sensor data, all harmonized through complex algorithms which can accurately 
predict the risk level. These decision-support system (DSS) platforms provide 
(Onwujekwe & Weistroffer, 2025), in almost real-time, a constant view of field 
health as it relates to the environmental parameters and conditions of the crops 
(Soori et  al., 2024), which can then help the producer respond quickly to new 
threats. One example of such a system is IBM’s Watson Decision Platform, which 
has been installed in vineyards to anticipate which diseases occur based on the rela-
tionship between some climatic factors and the behavior of pathogens. In such 
implementations, data from different sources are integrated into a central platform 
where the analysis is performed using AI algorithms to discover patterns and pro-
vide actionable insight to farmers through user friendly dashboards and mobile 
applications. This degree of connectivity and immediacy is revolutionary on the pest 
management front, enabling the early detection of deviations in data streams that 
can suggest the potential for disease outbreaks and pest infestations to begin. For 
example, a drop in ambient temperature of rapid magnitude together with an 
increase in relative humidity and abnormal behaviour of soil moisture can generate 
an alarm and trigger proactive measures like fungicides application or adaptation of 
the irrigation calendar. These systems are capable of sending alerts in real-time, 
which is critical for interventions in speedy moving pest populations, where lost 
time means the difference between localised and widespread outbreaks. Moreover, 
the DSS’s real-time nature is bolstered by machine learning algorithms which itera-
tively hone their predictive accuracy upon the intake of newer data points (Mourtzinis 
et al., 2021), thereby increasing alert precision and dependability over time. This is 
an ongoing process as the system continues to learn, building and adapting to the 
unique conditions present on an individual farm, and accommodating regional vari-
ations in things such as climate, soil type and crop management practices. Beyond 
real-time monitoring, these decision support systems provide detailed risk maps and 
forecasts of the potential incidences that support more timely planning of field oper-
ations. GIS technology combined with real-time data creates pest risk zones for the 
whole farm, allowing farmers to focus resources better and prioritize areas on the 
farm to target with pest management intervention (Singh et al., 2023). While this 
kind of detailed monitoring and forecasting can enable better crop protection, it can 
also further decrease unnecessary pesticide treatments and lead to more environ-
mentally sustainable methods of doing so. Also, DSS framework is including such 
features in which farmers can also report their observations and feedback， or even 
make inquiries to the uncertainty of the predictions which in term enables deep 
3  Pest and Disease Management Through Precision Approaches


---

48
learning can be used for making more accurate predictions (Sharada et al., 2025). 
Such a collaborative approach helps the system to be responsive to local conditions, 
living and adapting to new and emerging challenges. Consequently, AI-powered 
DSS in agriculture are revolutionizing pest management (Alzubaidi et al., 2021; 
Mourtzinis et al., 2021; Onwujekwe & Weistroffer, 2025), making it more proactive 
and rational, which both minimizes crop losses and preserves natural resources. 
This technology has significant real-world implications, enabling farmers to make 
informed choices that not only optimize economic sustainability but also foster 
environmental sustainability, making it a crucial component of a more resilient and 
sustainable agricultural ecosystem.
3.3.1  Precision Application Technologies
Aside from real-time monitoring and alerting systems, another important aspect of 
AI-based decision support systems in the management of pests and diseases are 
precision applications technologies. The application of treatment—chemical, bio-
logical (Jafir et al., 2025) or mechanical—is conducted in close contact with the 
targeted organism in an extremely precise manner, ensuring that besides reducing 
waste, environmental load is minimized. At the heart of this strategy is designing 
sprayers with taxonomic rates that are fitted via real-time analytical data driven 
through the adoption of machine learning AI algorithms (Ahmad & Sohel, 2025; 
Mourtzinis et al., 2021). These sprayers are designed with sensors and GPS systems 
that can change the dosage of pesticides or biocontrol agents in real-time, depend-
ing on the needs of specific micro-zones that are detected in the field. As an exam-
ple, if a DSS alerts the variable-rate sprayer that a specific part of a vineyard is at 
increased risk of being infected by fungi because of localized variations in humidity 
and temperature, the machine can apply the appropriate dosage of fungicide in that 
specific location, rather than applying the same concentration to the entire field 
(Natikar et al., 2020; Tsihrintzis et al., 2024). This lower dose not only reduces the 
overall chemical burden, but also lowers the chance each pest has of developing 
resistance to the pesticide, as fewer pests repeatedly exposed to sub-lethal doses. 
Variable-rate sprayers are not the only new technology available for precision appli-
cation, however robotics have also quickly become a key technology in precision 
application. From autonomous robots like those produced by ecoRobotix, which 
can handle their way through crop rows with incredible precision, detecting weeds 
and pest hot spots with on-board imaging systems and querying classes and then 
intervening (Hoque & Padhiary, 2024). These all-terrain robots are designed to 
work continuously in different environmental settings, making them a scalable solu-
tion for larger agricultural operations as well as smallholder farms. These applica-
tions have not only made pest control more precise but, when combined with 
AI-based decision support, they ensure that the decision to intervene is made with 
the most recent data at hand. Robotic systems, for example, can be programmed to 
cross-reference real-time imagery with historical data saved in cloud databases to 
M. Abbas et al.


---

49
track patterns in pest movement and anticipate areas that are likely to see an out-
break. Being able to predict when an outbreak occur is invaluable in minimizing the 
time delay between pathogen detection and pathogen control, which can be the 
deciding factor when controlling rapidly spreading pathogens or invasive pests 
(Cristalli et  al., 2017; Gherardi & Brugali, 2014; Tsitsimpelis et  al., 2019). 
Additionally, precision application technologies are an important aspect of sustain-
ability, as they help to restrict the unnecessary use of chemicals that can kill benefi-
cial organisms and degrade soil (Mourtzinis et  al., 2021). The tailoring of 
interventions to the exact needs of different regions of a field allows for optimal 
crop health and yield while additionally contributing to conservation efforts. The 
convergence of these technologies within an integrated DSS framework empowers 
farmers with a robust set of tools to enable real-time, data-driven decision-making. 
Gains in this area also pay off through reduced pest (and cyanobacterial) feeding 
(Kawakita & Sato, 2023), but instead through optimization leading to reduced input 
usage, thereby lowering cost, environmental footprint, and potentially increasing 
the relative resilience of the agroecosystem over the long term. The robust combina-
tion of analytics with robotics the greatest movement ahead in precision application 
technologies ushering in additional groundbreaking technologies to sustainable 
agriculture. This is a continuously developing research area that can also provide 
advanced technologies that can deal with a variety of crop systems and variable 
environmental 
conditions, 
facilitating 
pest 
and 
disease 
management 
internationally.
3.4  Robotics and Autonomous Systems—Drones 
for Surveillance and Intervention
The increasing sophistication of drone technology has significantly impacted the 
approach to monitoring and managing pest and disease outbreaks in contemporary 
agriculture, with unmanned aerial vehicles (UAVs) becoming essential resources 
for monitoring and intervention. Today’s drones, equipped with high-resolution 
cameras, multispectral sensors, and thermal imaging capabilities, can assess large 
tracts of farmland from the sky in a matter of hours, providing an unprecedented 
level of detail that required labor-intensive surveying on foot only a decade ago. 
These aerial platforms can acquire massive amounts of data in a surprisingly short 
period, enabling early detection of stress signals in fields—canopies that might indi-
cate pest infestations or disease outbreaks. For example, swarm drone technology is 
used in some places, like the cotton fields in India, where it has been used to detect 
where pest populations like Spodoptera frugiperda have started to aggregate. Rapid 
mapping of these pests’ hotspots is paramount not only to raise more awareness but 
also because it gives farmers the ability to act before preventable damage is done. 
These algorithms evaluate different spectral signatures and thermal patterns to iden-
tify anomalies that could be associated with pest activity or disease stress. Having 
3  Pest and Disease Management Through Precision Approaches


---

50
identified these areas, the data is synthesized into larger decision support systems 
that produce specific intervention recommendations, with response ranging from 
localized pesticide applications to deployment of biocontrol agents. In addition to 
surveillance, drones are being used in increasingly direct intervention roles. Some 
of the newer models can also haul payloads of biopesticides or other treatment 
agents that they can drop directly with pinpoint accuracy over affected stretches. 
Drones are also able to help in quick-pest management through targeted treatment 
as per dispersed data and targeted treatment exemplifying the benefits drones would 
bring in terms of gathering data quickly and reducing time and resource for pest 
outbreak. The ability to operate in difficult terrain and access the inaccessible helps, 
as well, so you are prepared for anything that happens. However, the true potential 
of drones lies not only in the individual high-resolution images they provide, but in 
an economically viable system where aerial data can be instantaneously queried 
against ground-based IoT sensors for a much more complete and dynamic view of 
crop health and covering larger geographical areas. Drone technology is constantly 
evolving, and it is expected that improvements in battery life, sensor resolution, and 
data-processing capabilities further enhance their utility in precision agriculture. 
These developments increase the operational range of the drones while making agri-
cultural lands relations more frequent and with better resolution, this improve the 
pest’s and diseases’ models predictive. This gives a clear and economic answer to 
extract more information for pest and disease surveillance, which is changing the 
agricultural practices at a much faster rate. From this perspective, their capability to 
provide fast, accurate and actionable information has made them a key pillar of 
modern precision agriculture, enabling farmers to take preventive and timely actions 
and thus protecting crop yields and fostering sustainable agriculture in a wide range 
of agroecosystems.
3.4.1  Ground Robots for Precision Field Management
The precision management of pests and diseases at a targeted level in complex field 
situations is best complemented through aerial capabilities of drones, while ground-­
based robotics provides another essential element. With farms getting larger and 
more sophisticated, farmers are now deploying self-driving tractors and dedicated 
robotic systems that can navigate this complex plant landscape and guarantee that 
their input is accurate and minimizes waste (Rossiter, 2020; Thangamani et al., 
2024). Stereoscopic cameras, LiDAR systems, and real-time processing units allow 
the machines to accurately read the field and identify weed infestations, pest 
hotspots, and visual disease symptoms (Lee et al., 2010). From small ones, like the 
Tertill—a solar-powered, autonomous weeder first developed for small farms, now 
showing how robotics can become a real part of a farm operation—one of the more 
interesting and perhaps urgent examples of developments in the agricultural space. 
Such robots can walk through crop rows, assess the health of individual plants, and 
take immediate rectifying action, like the precise spraying of herbicides or 
M. Abbas et al.


---

51
biocontrol agents (Alsadik et al., 2024), thereby reducing overall chemical use and 
environmental impact. How Ground-based robotics outshine conventional machines 
(Fig. 3.4).
For example, they can work 24/7  in a variety of environmental conditions, 
enabling continuous monitoring and intervention so that pest and disease manage-
ment practices can be implemented quickly. And since these robots are made to 
complement aerial systems, they can verify ground-level data gathered by drones, 
resulting in a multilayered rig for precision agriculture. The level of correctness of 
field work is significantly increased due to the integration of ground robotics with 
real-time data feeds from sensor networks and aerial imaging stages (Milella et al., 
2019). Each of these robots gathers detailed information concerning soil conditions, 
plant health and microclimatic variations which is transmitted to central analytics 
platforms where machine learning types of algorithms further optimize intervention 
strategies. This synergy not only optimizes resource use and reduces the need for 
indiscriminant chemical application but also enhances the resilience of the agroeco-
system by conserving beneficial organisms and maintaining soil health. Additionally, 
ground robots designs are often focused on modularity and adaptability, which 
enables them to be configured to work with a variety of crops, and in ways that can 
be used in different field conditions. This flexibility is especially advantageous in 
heterogeneous agricultural systems, where variation in soil type, moisture content, 
and crop species require adaptable and responsive management approaches. And 
Fig. 3.4  Automated Agricultural Robotics System Workflow. (Gonzalez-de-Santos et al., 2020)
3  Pest and Disease Management Through Precision Approaches


---

52
the economic considerations of deploying ground robotics are nontrivial as well. 
Though the upfront cost can be substantial, the long-term savings—that stem from 
the reduced need for chemicals, decreased labor and better crop yield—can be sub-
stantial. Importantly, as these technologies enter more mainstream adoption, econo-
mies of scale and sustained innovation should drive further reductions in costs, thus 
bringing precision robotics within reach of a much wider segment of farming opera-
tions, including smallholder farms in developing areas (Duckett et  al., 2018; 
Padhiary et al., 2024b). In short, the contribution of ground-based robotics to preci-
sion systematic disease and pest management systems is both necessary and signifi-
cant at this juncture of modern agriculture. Autonomous systems are revolutionizing 
the way ground management is carried out by empowering farmers to perform inter-
ventions at a highly targeted, effective, and environmentally friendly level. With 
further research and development taking Robo to its new heights, a rise in the role 
of Robo in agriculture is expected, making it a pillar of future farming.
3.5  Challenges and Limitations
Although the integration of artificial intelligence, remote sensing, and robotics into 
pest and disease management holds great promise, a number of technical obstacles 
remain that are preventing widespread adoption and optimal performance of these 
advanced systems. One of the most fundamental technical barriers is the quality and 
consistency of data that these kinds of systems rely on (Samadzadegan et al., 2025). 
The performance of remote sensing, for instance, relies heavily on the resolution 
and calibration of imaging sensors. Multispectral and hyperspectral images can be 
influenced by changes in the environment, atmospheric interference due to tempera-
ture, season and humidity, as well as sensor variations (Wang et al., 2024). All these 
factors make it difficult to establish standard baselines to detect small variations (in 
the plant health), and this affects the reliability of early disease detection systems. 
Still, like any IOT sensor network while offering quality real time data its plagued 
with Sensor drift, data loss, and communication lag (Paheding et al., 2024). Data 
discrepancies arising during measurements due to the calibration differences 
between sensors deployed in a large and heterogeneous field can reduce the accu-
racy of predictive models (Attri et al., 2024). These challenges are compounded by 
the sheer volume and heterogeneity of the data that must be collected—from satel-
lite imagery to soil moisture levels and microclimatic parameters—which requires 
robust data integration platforms and advanced analytics to process and derive 
insights as they are needed. Another important technical issue is machine learning 
models interpretability. Although deep learning algorithms like Convolutional 
Neural Networks (CNNs) make impressive diagnosticians of plant diseases based 
on image representations, they are frequently criticized as “black box” models 
because it is not clear how the diagnostic decision is made from the learned repre-
sentations (Baek, 2025; Saini & Agarwal, 2024). This lack of transparency may 
hinder farmers and agronomists when validating and adopting these technologies, 
M. Abbas et al.


---

53
especially when dealing with high-risk recommendations. Additionally, the conver-
gence of predictive analytics with real-time data streams requires high-­performance 
computing infrastructure that is not necessarily available in rural or resource-poor 
settings. This, along with the computational cost of deploying increasingly sophis-
ticated models on a 24/7 basis, can drain their real-world potential. This is not a 
trivial task because even if cloud computing and edge computing technologies 
mature to solve these issues, providing a smooth and high-speed connection is still 
a relevant problem especially in remote agricultural areas. This is confounded by 
the fact that pest species and pathogens evolve rapidly. Trained on historical data, 
models might become outdated rapidly by shifts in pest behaviors or environmental 
conditions, demanding frequent retraining and adaptation of algorithms. The fluid 
nature of these agricultural ecosystems means that the technical solutions must be 
both robust and adaptable; a need that stretches the capabilities of current technol-
ogy. In addition, integrating multiple data sources and systems into a single decision 
support platform is a significant technical challenge in and of itself. Standard proto-
cols and interoperable hardware and software solutions are still undergoing devel-
opment and widespread adoption to ensure seamless communication between 
disparate systems (from remote sensing satellites to ground-based IoT) across the 
sector (Iqbal et al., 2025). In conclusion, harnessing the significant potential of pre-
cision pest and disease management technologies involve overcoming these techni-
cal barriers to translate laboratory and pilot-scale successes into field deployments 
at scale. In summary, enabling these new technologies to contribute to their full 
potential in agricultural systems rely on addressing questions concerning sensor 
calibration, data interoperability, model interpretability, and computational infra-
structure. It is only through addressing these challenges that AI-based, precisive 
pest management systems prepared for the future of agriculture and usher in a new 
era of sustainable data-driven farming practices.
3.6  Future Directions
With the growing trend of precision in agriculture, breakthrough technologies like 
quantum computing and CRISPR-based technologies can vastly change the face of 
pest & disease management worldwide (Archana et al., 2024). Quantum computing 
is yet another rapidly evolving field, which has shown promise in processing and 
analyzing large and complex datasets in record time, and thus represents a funda-
mental shift in large-scale agro-data exploration systems. Quantum algorithms have 
the potential to simulate the complex interactions between different pest species, 
environmental conditions, and crop responses in real-time, allowing for more accu-
rate and dynamic predictive models (Cengiz & Sama, 2025). Also, their modelling 
capabilities would enable even subtler trend and early-warning signal identification 
beyond the current thresholds—allowing for even more proactive, tailored interven-
tions. At the same time, advances in biotechnology, especially using CRISPR gene-­
editing tools, are creating new possibilities for pest-resistant crops (Ali et al., 2024). 
3  Pest and Disease Management Through Precision Approaches


---

54
These solutions are engineered with the help of AI and data analytics to create crops 
that have better natural resistance and expose less of a risk of developing resistance 
to chemical pesticides. Modern agriculture is deeply nuanced and requires knowl-
edge of multiple fields—such as these converging informatics and biotechnology 
domains—in order to understand the impact of development in one field on the oth-
ers. In addition, edge-based agriculture paired with real-time data processing also 
has the potential to drastically reduce the time between sensing an event and acting 
on it through the reduction of latency, ensuring relevant data is captured almost 
instantaneously. This is especially important in situations where pest population 
numbers can grow exponentially, requiring urgent action to avert widespread crop 
loss. Apart from these technological innovations, development of sensor and sensor 
technologies is expected to render devices with higher sensitivity, longer battery 
life. By ensuring more accurate data and also increasing the life span of the sensor 
networks themselves, this translates into reduced costs but in the considerably high 
value-added area of providing the data streams on which precision agriculture 
depends. The advancement of integrated platforms combining data from remote 
sensing, IoT devices, machine learning models, and biotechnological solutions cru-
cial in achieving fully automated closed-loop pest and disease management systems 
in the coming decade. They also have the potential for active monitoring, prediction, 
and execution of interventions to be managed through a single digital ecosystem. 
These systems result in a future where farmers gain from decision support tools that 
provide site-specific information down to the field-level, allowing for the imple-
mentation of management practices that are applied only as necessary to drive 
resource-efficient practices that lead to improved resilience and/or crop perfor-
mance. Whereas on one hand the technological prospects are undeniably exciting, it 
is crucial to recognize that, the successful deployment of these emerging technolo-
gies involve, overcoming multiple hurdles regarding scalability, cost and integration 
with existing agricultural practices. There also needs to be work done on ground 
level collaboration between research institutions, technology developers, policy-
makers, and farming communities to make sure these innovations are technically 
possible while being economically viable and socially acceptable. As a high-­impact 
priority in agtech, cross-sector collaboration and co-innovation help speed the pace 
of innovation for next-generation tools in pest and diseases management that drive 
us towards greater sustainability and food security.
3.7  Conclusion
Through precision approaches, the combination of artificial intelligence (AI), data 
science and advanced sensor technologies is transforming pest and disease manage-
ment in agriculture. Through early detection, tailored interventions, and less chemi-
cal use, these advances improve sustainability, crop health, and yields. Such gains 
have been documented, for example, as a reduction in fungicide applied to French 
vineyards and as an effective response to fall armyworm outbreaks in Sub-Saharan 
M. Abbas et al.


---

55
Africa. With the help of autonomous drones, IoT networks, and AI-driven decision-­
making systems, agriculture has transformed from a reactive to a real-time, data-led 
strategy, allowing for proactive, site-specific treatments. With the advent of emerg-
ing technologies such as robotics, 5G, blockchain, quantum computing, CRISPR 
and edge computing, opportunities for improving predictive analytics and opera-
tional efficiencies will continue to grow. However, the path forward is marked by 
technical obstructions marked by technical obstructions, socio-economic diversity, 
data privacy issues, and loopholes in policy, calls for collaborative engagements 
between researchers, technology experts and policy makers. Future advancements 
should be guided by both technical advancements and ethical and human elements 
without compromising sustainability, ensuring scalable and inclusive solutions that 
oversee a sovereign and eco-friendly global food system.
References
Abade, A., Ferreira, P. A., & de Barros Vidal, F. (2021). Plant diseases recognition on images using 
convolutional neural networks: A systematic review. Computers and Electronics in Agriculture, 
185, 106125. Available at: https://doi.org/10.1016/j.compag.2021.106125
Ahmad, U., & Sohel, F. (2025). Evaluating decision support systems for precision irrigation and 
water use efficiency. Digital Engineering, 4, 100038. Available at: https://doi.org/10.1016/j.
dte.2025.100038
Ahmed, S., et al. (2024). IoT based intelligent pest management system for precision agriculture. 
Scientific Reports, 14(1), 31917. Available at: https://doi.org/10.1038/s41598-­024-­83012-­3
Akhter, R., & Sofi, S. A. (2022). Precision agriculture using IoT data analytics and machine learn-
ing. Journal of King Saud University – Computer and Information Sciences, 34(8, Part B), 
5602–5618. Available at: https://doi.org/10.1016/j.jksuci.2021.05.013
Ali, F., et  al. (2024). Climate change impact on plant pathogen emergence: Artificial intelli-
gence (AI) approach. In K. A. Abd-Elsalam & S. M. Abdel-Momen (Eds.), Plant quaran-
tine ­challenges under climate change anxiety (pp. 281–303). Springer Nature Switzerland. 
Available at: https://doi.org/10.1007/978-­3-­031-­56011-­8_9
Alsadik, B., et al. (2024). Remote sensing technologies using UAVs for pest and disease monitor-
ing: A review centered on date palm trees. Remote Sensing, 16(23), 4371. Available at: https://
doi.org/10.3390/rs16234371
Alzubaidi, L., et  al. (2021). Review of deep learning: Concepts, CNN architectures, chal-
lenges, applications, future directions. Journal of Big Data, 8(1), 53. Available at: https://doi.
org/10.1186/s40537-­021-­00444-­8
Archana, T. S., et al. (2024). Plant pathogen detection: exploring modern techniques and future 
directions. Indian Phytopathology, 77(3), 573–585. Available at: https://doi.org/10.1007/
s42360-­024-­00762-­w
Attri, I., Awasthi, L. K., & Sharma, T. P. (2024). Machine learning in agriculture: A review of crop 
management applications. Multimedia Tools and Applications, 83(5), 12875–12915. Available 
at: https://doi.org/10.1007/s11042-­023-­16105-­2
Baek, E.-T. (2025). Attention score-based multi-vision transformer technique for plant disease 
classification. Sensors (Basel), 25(1), 270. Available at: https://doi.org/10.3390/s25010270
Cengiz, A., & Sama, A. (2025). Artificial Intelligence techniques for quantum-enhanced nanosen-
sor development in precision agriculture and real-time crop monitoring. Journal of Quantum 
Nano-Green Environmental Systems (QNGES), 1(3079–6210), 1–13.
3  Pest and Disease Management Through Precision Approaches


---

56
Cristalli, C., et  al. (2017). Cognitive robot referencing system for high accuracy manufactur-
ing task. Procedia Manufacturing, 11, 405–412. Available at: https://doi.org/10.1016/j.
promfg.2017.07.125
Donatelli, M., et al. (2017). Modelling the impacts of pests and diseases on agricultural systems. 
Agricultural Systems, 155, 213–224. Available at: https://doi.org/10.1016/j.agsy.2017.01.019
Duckett, T., et al. (2018). Agricultural robotics: The future of robotic agriculture. arXiv. Available 
at: https://doi.org/10.48550/arXiv.1806.06762
Farooq, M. S., et al. (2019). A survey on the role of IoT in agriculture for the implementation 
of smart farming. IEEE Access, 7, 156237–156271. Available at: https://doi.org/10.1109/
ACCESS.2019.2949703
Getahun, S., Kefale, H., & Gelaye, Y. (2024). Application of precision agriculture technologies 
for sustainable crop production and environmental sustainability: A systematic review. The 
Scientific World Journal, 2024(1), 2126734. Available at: https://doi.org/10.1155/2024/2126734
Gherardi, L., & Brugali, D. (2014). Modeling and reusing robotic software architectures: The 
HyperFlex toolchain. Available at: https://doi.org/10.1109/ICRA.2014.6907806
Gonzalez-de-Santos, P., et al. (2020). Field robots for intelligent farms—Inhering features from 
industry. Agronomy, 10(11), 1638. Available at: https://doi.org/10.3390/agronomy10111638
Guru Prasad Selvarajan. (2019). Integrating machine learning algorithms with OLAP systems 
for enhanced predictive analytics. World Journal of Advanced Research and Reviews, 3(3), 
062–071. Available at: https://doi.org/10.30574/wjarr.2019.3.3.0064
Gutiérrez, F., et al. (2019). A review of visualisations in agricultural decision support systems: An 
HCI perspective. Computers and Electronics in Agriculture, 163, 104844. Available at: https://
doi.org/10.1016/j.compag.2019.05.053
Hoque, A., & Padhiary, M. (2024). Automation and AI in precision agriculture: Innovations 
for enhanced crop management and sustainability. Asian Journal of Research in Computer 
Science, 17, 95–109. Available at: https://doi.org/10.9734/ajrcos/2024/v17i10512
Iqbal, A., et al. (2025). IoT and M2M applications in satellite networks. In M. A. Jamshed & 
A. Nauman (Eds.), Integrated Terrestrial and Non-Terrestrial Networks (pp. 17–45). Springer 
Nature Switzerland. Available at: https://doi.org/10.1007/978-­3-­031-­63705-­6_2
Jafir, M., Ahmad, J.N., Tanwir, S. et al. (2025). Unveiling the synergistic potential of nucleopoly-
hedroviruses and insecticides against Helicoverpa armigera Hübner (Lepidoptera; Noctuidae). 
J Plant Dis Prot 132, 169. https://doi.org/10.1007/s41348-­025-­01164-­4
Juma, C., & Yee-Cheong, L. (2005). Reinventing global health: The role of science, technology, 
and innovation. The Lancet, 365(9464), 1105–1107. Available at: https://doi.org/10.1016/
S0140-­6736(05)71147-­8
Kawakita, S., & Sato, T. (2023). Towards automatic monitoring of insect pests using IoT camera-­
equipped pheromone traps: A case study for Spodoptera litura (Lepidoptera: Noctuidae). 
Applied Entomology and Zoology, 58(3), 265–272. Available at: https://doi.org/10.1007/
s13355-­023-­00830-­z
Khanna, A., & Kaur, S. (2019). Evolution of Internet of Things (IoT) and its significant impact 
in the field of precision agriculture. Computers and Electronics in Agriculture, 157, 218–231. 
Available at: https://doi.org/10.1016/j.compag.2018.12.039
Larsen, A. E., & Noack, F. (2021). Impact of local and landscape complexity on the stability 
of field-level pest control. Nature Sustainability, 4(2), 120–128. Available at: https://doi.
org/10.1038/s41893-­020-­00637-­8
Lee, W.  S., et  al. (2010). Sensing technologies for precision specialty crop production. 
Computers and Electronics in Agriculture, 74(1), 2–33. Available at: https://doi.org/10.1016/j.
compag.20https://doi.org/10.08.005
Li, S., et al. (2022). An intelligent monitoring system of diseases and pests on rice canopy. Frontiers 
in Plant Science, 13, 972286. Available at: https://doi.org/10.3389/fpls.2022.972286
Meurisse, N., et al. (2024). Global change and New Zealand biosecurity. Report. AgResearch. 
Available at: https://doi.org/10.57935/AGR.26493178.v1
M. Abbas et al.


---

57
Milella, A., Reina, G., & Nielsen, M. (2019). A multi-sensor robotic platform for ground mapping 
and estimation beyond the visible spectrum. Precision Agriculture, 20(2), 423–444. Available 
at: https://doi.org/10.1007/s11119-­018-­9605-­2
Mohsan, S. A. H., et al. (2023). Unmanned aerial vehicles (UAVs): Practical aspects, applica-
tions, open challenges, security issues, and future trends. Intelligent Service Robotics, 16(1), 
109–137. Available at: https://doi.org/10.1007/s11370-­022-­00452-­4
Mourtzinis, S., et al. (2021). Advancing agricultural research using machine learning algorithms. 
Scientific Reports, 11(1), 17879. Available at: https://doi.org/10.1038/s41598-­021-­97380-­7
Naz, S., & Abbas, M. (2023). Diversity, richness, and associated predators of arthropod pests on 
canola crop (Brassica napus L.).
Natikar, P. K., Balikai, R., & Challa, A. (2020). Pest management strategies in precision farming. 
Available at: https://doi.org/10.13140/RG.2.2.27009.48484
Onwujekwe, G., & Weistroffer, H. R. (2025). Intelligent decision support systems: An analysis 
of the literature and a framework for development. Information Systems Frontiers [Preprint]. 
Available at: https://doi.org/10.1007/s10796-­024-­10571-­1
Overton, K., et al. (2021). Global crop impacts, yield losses and action thresholds for fall army-
worm (Spodoptera frugiperda): A review. Crop Protection, 145, 105641. Available at: https://
doi.org/10.1016/j.cropro.2021.105641
Padhiary, M., et  al. (2024a). Enhancing precision agriculture: A comprehensive review of 
machine learning and AI vision applications in all-terrain vehicle for farm automation. Smart 
Agricultural Technology, 8, 100483. Available at: https://doi.org/10.1016/j.atech.2024.100483
Padhiary, M., Kumar, R., & Sethi, L. N. (2024b). Navigating the future of agriculture: A compre-
hensive review of automatic all-terrain vehicles in precision farming. Journal of the Institution 
of Engineers (India): Series A, 105(3), 767–782. Available at: https://doi.org/10.1007/
s40030-­024-­00816-­2
Paheding, S., et al. (2024). Advancing horizons in remote sensing: A comprehensive survey of deep 
learning models and applications in image classification and beyond. Neural Computing and 
Applications, 36(27), 16727–16767. Available at: https://doi.org/10.1007/s00521-­024-­10165-­7
Pajares, G. (2015). Overview and current status of remote sensing applications based on unmanned 
aerial vehicles (UAVs). Photogrammetric Engineering & Remote Sensing, 81(4), 281–329. 
Available at: https://doi.org/10.14358/PERS.81.4.281
Rahmani, A. M., et al. (2021). Artificial intelligence approaches and mechanisms for big data 
analytics: A systematic study. PeerJ Computer Science, 7, e488. Available at: https://doi.
org/10.7717/peerj-­cs.488
Rajapaksha, R.  M. N.  U., et  al. (2022). Success and challenges of health systems resilience-­
enhancing strategies for managing Public Health Emergencies of International Concerns 
(PHEIC): A systematic review protocol. BMJ Open, 12(11), e067829. Available at: https://doi.
org/10.1136/bmjopen-­2022-­067829
Rose, D.  C., et  al. (2016). Decision support tools for agriculture: Towards effective design 
and delivery. Agricultural Systems, 149, 165–174. Available at: https://doi.org/10.1016/j.
agsy.2016.09.009
Rossiter, A. (2020). The impact of robotics and autonomous systems (RAS) across the conflict 
spectrum. Small Wars & Insurgencies, 31(4), 691–700. Available at: https://doi.org/10.108
0/09592318.2020.1743481
Saini, K., & Agarwal, P. (2024). Aloe Vera disease prediction using machine learning techniques. 
In 2024 5th International Conference on Smart Electronics and Communication (ICOSEC) 
(pp. 1117–1122). Available at: https://doi.org/10.1109/ICOSEC61587.2024.10722720
Samadzadegan, F., Toosi, A., & Dadrass Javan, F. (2025). A critical review on multi-sensor 
and multi-platform remote sensing data fusion approaches: current status and prospects. 
International Journal of Remote Sensing, 46(3), 1327–1402. Available at: https://doi.org/1
0.1080/01431161.2024.2429784
Sarker, I. H. (2021). Machine learning: Algorithms, real-world applications and research directions. 
SN Computer Science, 2(3), 160. Available at: https://doi.org/10.1007/s42979-­021-­00592-­x
3  Pest and Disease Management Through Precision Approaches


---

58
Sghir, N., Adadi, A., & Lahmer, M. (2022). Recent advances in predictive learning analytics: 
A decade systematic review (2012–2022). Education and Information Technologies, 28(7), 
8299–8333. Available at: https://doi.org/10.1007/s10639-­022-­11536-­0
Shang, H., et al. (2024). Environmentally friendly and effective alternative approaches to pest 
management: Recent advances and challenges. Agronomy, 14(8), 1807. Available at: https://
doi.org/10.3390/agronomy14081807
Sharada, K., et al. (2025). GeoAgriGuard: AI-driven pest and disease management with remote 
sensing for global food security. Remote Sensing in Earth Systems Sciences [Preprint]. 
Available at: https://doi.org/10.1007/s41976-­025-­00192-­w
Singh, M., Vermaa, A., & Kumar, V. (2023). Chapter 3 - Geospatial technologies for the man-
agement of pest and disease in crops. In Q. Zaman (Ed.), Precision Agriculture (pp. 37–54). 
Academic. Available at: https://doi.org/10.1016/B978-­0-­443-­18953-­1.00002-­7
Soori, M., et al. (2024). AI-based decision support systems in Industry 4.0, a review. Journal of 
Economy and Technology [Preprint]. Available at: https://doi.org/10.1016/j.ject.2024.08.005
Sylvester, F., et al. (2023). Better integration of chemical pollution research will further our under-
standing of biodiversity loss. Nature Ecology & Evolution, 7(10), 1552–1555. Available at: 
https://doi.org/10.1038/s41559-­023-­02117-­6
Thangamani, R., Suguna, R. K., & Kamalam, G. K. (2024). Drones and autonomous robotics 
incorporating computational intelligence. In Computational intelligent techniques in mecha-
tronics (pp. 243–296). Wiley. Available at: https://doi.org/10.1002/9781394175437.ch8
Tsihrintzis, G. A., et al. (2024). Introduction to advances in artificial intelligence-empowered deci-
sion support systems. In G. A. Tsihrintzis et al. (Eds.), Advances in artificial intelligence-­
empowered decision support systems: Papers in honour of Professor John Psarras (pp. 1–11). 
Springer Nature Switzerland. Available at: https://doi.org/10.1007/978-­3-­031-­62316-­5_1
Tsitsimpelis, I., et al. (2019). A review of ground-based robotic systems for the characterization 
of nuclear environments. Progress in Nuclear Energy, 111, 109–124. Available at: https://doi.
org/10.1016/j.pnucene.2018.https://doi.org/10.023
Tudi, M., et al. (2021). Agriculture development, pesticide application and its impact on the envi-
ronment. International Journal of Environmental Research and Public Health, 18(3), 1112. 
Available at: https://doi.org/10.3390/ijerph18031112
Velasco-Montero, D., et al. (2024). Reliable and efficient integration of AI into camera traps for 
smart wildlife monitoring based on continual learning. Ecological Informatics, 83, 102815. 
Available at: https://doi.org/10.1016/j.ecoinf.2024.102815
Verdhan, V. (2020). Advanced algorithms for supervised learning. In V. Verdhan (Ed.), Supervised 
learning with python: Concepts and practical implementation using python (pp. 191–289). 
Apress. Available at: https://doi.org/10.1007/978-­1-­4842-­6156-­9_4
Wang, Y., et al. (2024). Advancements, limitations and challenges in hyperspectral imaging for 
comprehensive assessment of wheat quality: An up-to-date review. Food Chemistry: X, 21, 
101235. Available at: https://doi.org/10.1016/j.fochx.2024.101235
Yu, H., Shen, Y. G., Muhammad, J., Abbas, M., Cheng, Y., & Wan, X. (2025). Habitat Response 
Variability: Modeling Predictions Display the Expansion–Contraction Scenario of Two 
Chinese Endangered Cheirotonus Beetles Under Climate Change. Ecology and Evolution, 
15(10), e72156.
Zhou, W., Li, M., & Achal, V. (2025). A comprehensive review on environmental and human health 
impacts of chemical pesticide usage. Emerging Contaminants, 11(1), 100410. Available at: 
https://doi.org/10.1016/j.emcon.2024.100410
M. Abbas et al.
