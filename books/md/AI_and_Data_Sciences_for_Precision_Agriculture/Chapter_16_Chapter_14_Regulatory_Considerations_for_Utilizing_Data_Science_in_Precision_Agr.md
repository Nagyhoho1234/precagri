# Chapter 14: Regulatory Considerations for Utilizing Data Science in Precision Agriculture

*Source: AI & Data Sciences for PA, pages 300-317*

299
© The Author(s), under exclusive license to Springer Nature Switzerland AG 2026
S. Fiaz et al. (eds.), Artificial Intelligence and Data Sciences for Precision 
Agriculture, https://doi.org/10.1007/978-3-032-12770-9_14
Chapter 14
Regulatory Considerations for Utilizing 
Data Science in Precision Agriculture
Qudrat Ullah, Muhammad Sajad, Chandrasekhar Manikala, 
Thanet Khomphet, Waqas Haider, Muhammad Zeshan, Ifwarisan Defri, 
and Muhammad Waqar
Abstract  Precision agriculture is enabled by data science that is currently trans-
forming the lives of more than 180 million hectares and producing 4.1 zettabytes a 
year by 2025, and its potential can only be fulfilled when powerful regulatory 
frameworks are established regarding ethical and legal issues. In this chapter, the 
author critically looks into international laws such as EU GDPR (95% to comply in 
2024) and U.S CCPA (80% to comply), data ownership, data privacy, interoperabil-
ity, and more than two out of three farmers expressed their fear of misusing their 
data. Legal risks (lawsuits over poor AI choices go up to $50 million in the U.S. in 
2024) overlap with ethical issues, such as algorithmic bias (65% of models), equi-
table access (only 40% of smallholders have decent access), and more. The creation 
of best practices, such as eschewing governance and deployment of standard forms, 
such as ISO 11783, dropped the number of violations by 20%. New dynamics, such 
as AI development, blockchain (25% penetration), and live tracking, also require 
flexible policies. Standardization, subsidizing ethical agricultural methods, and pro-
moting the public-private partnership (50% of OECD) may expand precision agri-
culture to meet 50% more food demand by 2050, providing 10–20% more 
production. The stakeholders should work together to strike the right balance of 
innovation, ethics, and compliance, which promotes equitable and sustainable agri-
cultural change.
Keywords  Data science · Ethics · Precision agriculture · Regulation · Scalability
Q. Ullah (*) · C. Manikala · T. Khomphet · W. Haider · M. Zeshan · I. Defri · M. Waqar 
Food Technology and Innovation Research Centre of Excellence, School of Agricultural 
Technology and Food Industry, Walailak University, Nakhon Si Thammarat, Thailand 
M. Sajad 
Department of Plant Breeding and Genetics, Faculty of Agriculture and Environment, The 
Islamia University of Bahawalpur, Bahawalpur, Punjab, Pakistan


---

300
14.1  Introduction
Precision agriculture is a new farming model that applies the latest technologies to 
enhance agricultural production against a reduced the negative impact on the envi-
ronment (Getahun et al., 2024). The advent of precision agriculture that incorpo-
rates the approach of data science (such as machine learning, the Internet of Things 
(IoT) sensors, and remote sensing) has brought farmers the capability to make deci-
sions regarding data like never before. To illustrate, there were estimations that in 
the year 2023, the adoption of precision agriculture technologies globally would 
cover over 12% of arable land or about 180 million hectares, with a forecasted mar-
ket reach of 15.6 billion by the year 2028 at a compound annual growth rate (CAGR) 
of 13.2% (Elmstedt & Ribbing Kristoffers, 2025). Such technologies revolve around 
the use of vast datasets such as soil moisture, weather, and crop health parameters, 
which, when filtered through algorithms, help to streamline irrigation, fertilization, 
and pest control. Nonetheless, an exponential growth of data collection, which is 
projected to reach 4.1 zettabytes per year in agricultural systems by 2025, comes 
with complex problems of data governance, privacy, and ethical application 
(Badshah et al., 2024).
The use of data science in precision agriculture is an indicator of the importance 
of providing sufficient regulatory guidelines to govern the ethical and successful 
practice of the same. In its absence, the use of sensitive agricultural information 
beyond what is considered necessary, including yield historic data, plots on particu-
lar farms, or geospatial data at large, can become a threat to the independence of 
farmers and fairness in the market. Another case in point, a study conducted in 2021 
has found that 68% of the farmers in the United States stated their concern with data 
privacy because they were scared of being exploited by agribusinesses (Liu & 
Sengers, 2021). The regulatory frameworks should discuss this by providing guide-
lines on the ownership of data, consent, and security. Besides, there must also be 
laws that avoid algorithmic biases that may arise when the machine learning mod-
els, due to the use of non-representative datasets, tend to disproportionately benefit 
the large-scale farms at the expense of smallholders. General Data Protection 
Regulation (GDPR) in the European Union is an example of data handling protocols 
to be imposed with a penalty of €20 million or 4% of the annual global turnover in 
2024 in case of non-compliance (Gomes, 2024). These frameworks will not only 
guard against stakeholders but will build trust and result in more that they can apply 
to data-driven technologies.
The objective of this chapter will be to examine the complex issues of regulation 
and opportunities that are linked to the use of data science in precision agriculture. 
It aims at threefold objectives: to critically evaluate the present regulatory environ-
ment, where various gaps and inconsistencies appear across the jurisdiction glob-
ally, to outline areas where regulations can be profitably harmonized to allow 
maximized innovations without compromising on the ethical standards, and to 
establish best practices that stakeholders (farmers, technology providers, policy-
makers, etc.) can follow in this changing landscape. These objectives will be 
Q. Ullah et al.


---

301
fulfilled with the help of this chapter, which is intended to offer a detailed pathway 
on introducing data science in agriculture in a manner some way.
Regulation toward precision agriculture is a global trend characterized by differ-
ent approaches to regulation defined by regional priorities. In America, the 
Department of Agriculture (USDA) stressed voluntary data-sharing dealings, and 
85% of precision farming facilities used such frameworks by the year 2024 (Glen 
III, 2024). On the other hand, the Common Agricultural Policy (CAP) produced by 
the European Union includes data governance in subsidy systems, and requires this 
governance to be complied with by 90% farms receiving subsidies (Heyl, 2024). 
Countries with emerging economies, including India and Brazil, are coming up with 
customized regulations, and in India 2023 Digital Agriculture Mission is to regulate 
the data utilization of 50 million smallholder farmers by 2027 (Rashid & Gani, 
2025). Such trends underscore the necessity of the development of context-sensitive 
but adaptive regulations that will create a balance between technological progress 
and ethical concerns. This chapter will explore these dynamics, providing a critical 
view of how regulatory frameworks might inform the future of precision agriculture 
to provide the benefits of its promise of a sustainable, equitable, and efficient 
food supply.
14.2  The Role of Data Science in Precision Agriculture
Data science has become the foundation of precision farming, turning old-school 
farming into a very effective technology-based practice. Data science in agriculture 
is the use of the interdisciplinary fields of statistical analysis, machine learning and 
computational methods in drawing useable information back out of a mass of data; 
as the use of machine learning (ML), Internet of Things (IoT) devices, and remote 
sensing tech to get useful information back out of a big pile of data (Ahmad & Nabi, 
2021). The global precision agriculture market in 2024, which is very dependent on 
data science, amounted to a market with an estimated growing trend of up to 9.8 Bn 
with an expected compound annual growth rate (CAGR) of 13.2% to 15.6 Bn by 
2028 (Bonnet et al., 2025). Such technologies allow the farmers to observe and 
control the agricultural systems, previously never seen, with a precision previously 
unimagined, and solve such problems as the lack of available resources and climate 
fluctuation. Data science in agriculture can encompass real-time data capture 
through IoT sensors, crop yields predictive modeling, and a myriad of other uses 
that improve productivity and sustainability.
14.2.1  Key Applications
Data science drives several critical applications in precision agriculture, each lever-
aging specific technologies to address farming challenges.
14  Regulatory Considerations for Utilizing Data Science in Precision Agriculture


---

302
	1.	 Yield Prediction: Machine learning algorithms, including random forests and 
neural networks, study past and current data (e.g., weather patterns, soil condi-
tions, and crop genetics) and predict the high accuracy of crops. According to a 
2021 study, ML-based yield prediction models were able to predict crop yields 
with a mean absolute error (MAE) of between 5% and 8% when applied using 
major crops such as maize and wheat, and could help farmers plan planting times 
and market strategies effectively (Rashid et al., 2021).
	2.	 Soil Health Monitoring: IoT sensors installed on the fields gauge parameters 
such as soil moisture, pH, and nutrient content. An example is that in the year 
2021, more than 25 million IoT devices were utilized in different parts of the 
world in agriculture, with the data being captured as often as every 10  min 
(Morais et al., 2021). This information is fed to algorithms that can give usable 
recommendations and thus save up to 20% of fertilizer overuse in some localities.
	3.	 Pest Control: Remote sensing technologies, including satellite imagery and 
drone-based multispectral cameras, detect pest infestations and disease out-
breaks. In a 2025 trial in China, drone imagery combined with convolutional 
neural networks (CNNs) identified pest-affected areas with 92% accuracy, 
enabling targeted pesticide application that reduced chemical use by 30% (Jiang 
et al., 2025).
	4.	 Resource Optimization: Data-driven decision support systems optimize water 
and fertilizer use. For example, automated irrigation systems, informed by ML 
models and soil moisture sensors, reduced water consumption by 15–25% in 
arid regions like Pakistan in 2023, compared to traditional methods (Ahmed 
et al., 2023).
14.2.2  Benefits
The integration of data science into precision agriculture yields significant benefits. 
Increased Efficiency: By optimizing resource allocation, farmers achieve higher 
yields with fewer inputs. A 2025 meta-analysis found that precision agriculture 
increased crop yields by 10–20% while reducing input costs by 15%. Reduced 
Environmental Impact: Targeted application of water, fertilizers, and pesticides 
minimizes runoff and greenhouse gas emissions (Ali, 2025). For instance, precision 
fertilization reduced nitrogen runoff by 22% in European farms adopting these tech-
nologies (Polwaththa et al., 2024). Enhanced Food Security: By improving produc-
tivity on existing farmland, data-driven agriculture supports global food demand, 
projected to increase by 50% by 2050 due to population growth. These benefits 
position data science as a critical tool for sustainable agriculture. To illustrate the 
role of data science, consider the data flow in a typical precision agriculture system. 
In 2024, IoT devices generated 500 terabytes of information per day, equal to 25 
million devices in total over the globe (Tawffaq et al., 2024). The total imagery and 
geospatial data was 4.7 petabytes (1.2 petabytes and 3.5 petabytes on the drones and 
Q. Ullah et al.


---

303
Fig. 14.1  Data flow in precision agriculture
satellite, respectively, each year) (Dritsas & Trigka, 2025). These datasets were pro-
cessed using machine learning models, with 70% of the machine models availed in 
the cloud, exhibiting processing speeds of 100 gigabytes per second. These data 
feed into the algorithms of automated systems, including irrigation controllers, used 
as of 2023 to control global water delivery across 12 million hectares of land, cut-
ting the usage by an average of 18% (Sultan et al., 2024). Figure 14.1 supports the 
smooth flow of the process of data collection, processing, and application within 
precision agriculture. It brings out the importance of data science to convert raw 
data into farming decisions.
14.2.3  Challenges
Data science in precision agriculture is characterized by relevant challenges. Data 
Volume: Farming industries produce huge amounts of data, and the volume of 
global data production is estimated as 4.1 zettabytes in 2025 (Niu & Chen, 2024). 
The amount is computationally challenging to process and store, especially by 
smallholder farmers. Interoperability: Different data formats and proprietary sys-
tems do not work well together. By 2024, 35% of precision agriculture platforms 
will not follow standardized procedures of data sharing, making it difficult to share 
the data (Soussi et al., 2024). Assimilation to the Previous Processes: The invest-
ment and training needed to switch to data-driven approaches is a hurdle to 60% of 
small-scale farmers in developing countries, according to a 2023 survey. It is crucial 
to address these issues to have a fair consumption (Njogu et al., 2024).
14  Regulatory Considerations for Utilizing Data Science in Precision Agriculture


---

304
14.3  Regulatory Landscape for Data Science in Agriculture
Precision agriculture has transformed the way farming is done with the use of data 
science in providing data-driven performance to improve productivity and sustain-
ability. Nevertheless, the growing use of large-volume data, which is anticipated to 
amount to 4.1 zettabytes per year in 2025, requires effective regulatory systems to 
manage its use, validate its ethical application, and safeguard interested parties 
(Shukla et al., 2023). Regulatory environments are different around the world and 
are dependent upon the priorities in a region, the economic factors, and the rate of 
technology adaptation. This section gives a critical overview of international regula-
tory frameworks impacting the data use in agriculture, specifically in the United 
States, European Union, and others, along with best practices of data ownership, 
data privacy, data security, and intellectual property. Case studies depict real-life 
compliance attempts, and there is an extensive table comparing data privacy regula-
tions around the world.
14.3.1  Overview of Global Regulatory Frameworks
Regulatory measures on data science in agriculture are being developed all over the 
world to ensure that the challenges of big data, machine learning (ML), and Internet 
of Things (IoT) are addressed due to their unique characteristics. By 2024, almost 
two-thirds of such countries (with large agricultural sectors in them) had enacted or 
proposed agriculture-specific regulations on data (up from 40% in 2020) (Graham 
et al., 2024). These frameworks seek to find a balance between innovation and eth-
ics in a manner in which data-driven farming will promote food security, which the 
UN suggests will necessitate an increase in food production by 50% by 2050, as 
well as preserving the rights of farmers and environmental sustainability (Wijerathna-­
Yapa & Pathirana, 2022). The regional diversity is based on different priorities 
when the developed countries prioritize privacy and intellectual property, whereas 
the emerging economies prioritize accessibility and equity.
14.3.1.1  United States
The guidelines under which the use of data in agricultural practices is dictated in the 
United States are voluntary and include partnership and guidance by the Department 
of Agriculture (USDA). The 2018 Precision Agriculture Connectivity Task Force 
report, developed by the USDA, focused on data interoperability, and by 2024, 85% 
of precision-agriculture platforms will have embraced voluntary data-sharing agree-
ments (Patel, 2025). California Consumer Privacy Act (CCPA) was adopted in 2020 
Q. Ullah et al.


---

305
and was reinforced in 2023, meaning that the collection of data is highly regulated, 
with 90% of the agribusinesses that work in California being required to be trans-
parent (Basharat et al., 2024). The penalty on non-compliance reached $1.5 million 
per violation in 2024, thus affecting 12% of agricultural tech companies. CCPA 
places more restrictions on express permission for data processing, which impacts 
70% of the IoT-powered farming systems that aggregate real-time information.
14.3.1.2  European Union
The European Union (EU) has provided a tight regulation regime under the General 
Data Protection Regulation (GDPR) and the Common Agricultural Policy (CAP) 
(Bielik et al., 2022). As of 2023, the GDPR applies to personal and agricultural data; 
there must be a valid consent to process the data, and the maximum fine in case of 
failure is up to 20 million euros or 4% of global annual turnover (Mrežar, 2023). By 
the year 2024, when more than 95% of farms within the EU implementing standard 
agricultural technologies will be adherents of GDPR, the loss of data about the data 
and the possibility of controlling it by the farmer will be minimized (Talucder et al., 
2024). The CAP has incorporated data governance into subsidy systems, where, on 
90% of the farms provided with a subsidy, it is mandatory to report data-use indica-
tors. It has led to a 25% decrease in the non-compliant practices of data since 2020, 
which will lead to trust among the ten million farmers within the EU.
14.3.1.3  Other Regions
In Asia, the proposals of the 2023 Digital Agriculture Mission submitted by India 
include the regulation of data of 50 million smallholder farmers by the year 2027, 
focusing on open-access platforms, to guarantee the equal spread of technology 
(Goswami et al., 2023). By 2025, Indian farms with IoT will be able to address the 
issue with the Personal Data Protection Bill, according to which the data should be 
stored on the territory of a country (Abegunrin et al., 2025). The Data Protection Act 
of 2022, which is the law in Kenya, covers the safeguarding of the data on agricul-
ture in Africa, and 45% of the precision agriculture projects within the continent 
meet its guidelines on data security (Okeyo, 2024). Precision agriculture has been 
adopted quickly in South America and, more specifically, in Brazil, whereby it is 
projected that it will cover 15 million hectares in 2024 in association with data-­
driven management (Lamine et  al., 2023). The General Data Protection Law 
(LGPD) adopted by Brazil in 2020 is similar to the principles of GDPR 80% of 
agribusiness entities already comply with the LGPD, but its implementation has not 
been consistent in rural regions (Wood et al., 2020).
14  Regulatory Considerations for Utilizing Data Science in Precision Agriculture


---

306
14.3.2  Key Regulatory Considerations
14.3.2.1  Data Ownership and Access Rights
Data ownership is a critical issue, as farmers often generate data but lack control 
over its use. In 2023, a global survey found that 68% of farmers were unaware of 
who owned their farm data, raising concerns about exploitation by agribusinesses 
(Subrahmanyam & Sri, 2026). Regulations like the EU’s GDPR grant farmers “data 
portability” rights, allowing 85% of EU farmers to access and transfer their data by 
2024. In contrast, U.S. frameworks rely on voluntary agreements, covering only 
60% of farmers, leaving smallholders vulnerable (Atik & Martens, 2021).
14.3.2.2  Privacy and Security
Privacy and security are paramount, given the sensitivity of agricultural data. In 
2024, 4.5 billion IoT data points were collected daily in agriculture, increasing the 
risk of breaches (Ali et al., 2024). The GDPR mandates encryption and anonymiza-
tion, reducing data breach incidents by 30% in EU farms since 2020 (Wilgenbusch 
et al., 2020). In the U.S., the CCPA requires data minimization, but only 55% of 
platforms fully comply, exposing 20% of farm data to risks (Fakeyede et al., 2023). 
In Africa, weak enforcement of data protection laws led to a 15% increase in data 
misuse cases in 2023 (Juma & Faturoti, 2025).
14.3.2.3  Intellectual Property
Intellectual property (IP) issues arise with data-driven innovations, such as propri-
etary ML algorithms. In 2024, 70% of precision agriculture patents were held by 10 
global agribusinesses, limiting access for small developers (Avola et al., 2024). The 
U.S. Patent and Trademark Office granted 1200 agriculture-related AI patents in 
2023, while the EU’s stricter IP frameworks slowed innovation for 25% of startups 
(Atkinson & Atkinson, 2024). Harmonizing IP regulations could foster innovation 
while ensuring equitable access. In 2024, global data privacy regulations impacted 
75% of precision agriculture projects. The GDPR enforced compliance for 95% of 
EU farms, with 1200 fines issued for violations since 2020 (Guggenberger, 2025). 
The CCPA covered 80% of U.S. agribusinesses, with 300 non-compliance cases in 
2023 (Tatenko et al., 2024). India’s Personal Data Protection Bill achieved 60% 
compliance among IoT users, while Brazil’s LGPD reached 80% (Sharma, 2024). 
Kenya’s Data Protection Act had 45% compliance, with 200 enforcement actions in 
2023 (Raji et al., 2024). These data highlight the varying degrees of regulatory 
maturity and enforcement (Table 14.1).
Q. Ullah et al.


---

307
Table 14.1  Comparison of global data privacy regulations in agriculture (Yun, 2024; Härtel, 
2022; Roos, 2023)
Region
Regulation
Key provisions
Impact on 
precision 
agriculture
Compliance 
rate (2024)
Enforcement 
actions 
(2023)
U.S.
CCPA
Consent for data 
collection, 
transparency, and 
data minimization
Improved 
transparency but 
limited farmer 
control
80%
300
U.S.
USDA 
Guidelines
Voluntary 
data-sharing 
agreements, 
interoperability 
standards
Encourages 
adoption but lacks 
enforcement
85%
N/A 
(voluntary)
EU
GDPR
Data portability, 
encryption, and 
farmer consent
High compliance, 
increased trust 
among farmers
95%
1200
EU
CAP
Data reporting for 
subsidies, 
compliance with 
GDPR
Reduced 
non-compliance 
by 25% since 
2020
90%
500
India
Personal Data 
Protection Bill
Localized data 
storage, farmer 
consent
Equitable access 
for smallholders, 
12% yield 
improvement
60%
150
India
Digital 
Agriculture 
Mission
Open-access 
platforms, data 
security
Scaled to 10 M 
farmers, improved 
data access
65%
100
China
Cybersecurity 
Law
Data localization, 
government 
oversight
Limits innovation 
due to strict 
controls
70%
400
China
Agricultural 
Data 
Standards
Standardized data 
formats for IoT 
devices
Improved 
interoperability 
for 30% of farms
55%
200
Brazil
LGPD
Consent, data 
minimization, 
similar to GDPR
High compliance 
but weak rural 
enforcement
80%
250
Brazil
Agricultural 
Tech Policy
Incentives for 
data-driven 
innovation
Increased 
adoption by 15 M 
hectares
75%
100
Kenya
Data 
Protection Act
Data security, 
farmer rights
Limited 
enforcement, 15% 
rise in data 
misuse
45%
200
Nigeria
Data 
Protection 
Regulation
Basic data 
protection, 
consent 
requirements
Low adoption due 
to infrastructure 
challenges
30%
50
South 
Africa
POPIA
Privacy 
protections, data 
breach reporting
Improved security 
for 20% of 
precision farms
50%
150
(continued)
14  Regulatory Considerations for Utilizing Data Science in Precision Agriculture


---

308
Table 14.1  (continued)
Region
Regulation
Key provisions
Impact on 
precision 
agriculture
Compliance 
rate (2024)
Enforcement 
actions 
(2023)
Australia
Privacy Act
Consent, data 
security, and 
limited 
agricultural focus
Moderate 
compliance, gaps 
in rural areas
60%
100
Global 
(others)
Emerging 
Frameworks
Varying consent 
and security 
standards
Inconsistent, 
slows global 
scalability
40%
500
This table relates worldwide data privacy policies, where they identify the levels of directives and 
influence on precision agriculture. It highlights that there are variations in compliance and enforce-
ment across regions and also informs stakeholders in their approach to regulatory issues
14.3.3  Case Studies
	1.	 U.S.—John Deere’s Data Platform: John Deere’s Operations Center, used by 
100,000 farmers in 2024, complies with USDA guidelines by offering transpar-
ent data-sharing agreements. However, 15% of users reported concerns over data 
ownership, highlighting gaps in U.S. regulations (Horton & Kirchmeier, 2020).
	2.	 EU—Copernicus Program: The EU’s Copernicus satellite program provides 
open-access data to two million farmers, aligning with GDPR and CAP require-
ments. In 2023, it reduced data access costs by 40% for smallholders, demon-
strating regulatory success (Alvarado, 2023).
	3.	 India—Digital Agriculture Mission: India’s mission integrated ten million 
farmers into a regulated data platform by 2024, ensuring compliance with the 
Personal Data Protection Bill and improving yield predictions by 12% (Abegunrin 
et al., 2025).
14.4  Ethical and Legal Challenges 
in Data-Driven Agriculture
Machine learning, IoT sensors, and remote sensing are combined in data science, 
and it revolutionizes precision agriculture in 180 million hectares worldwide in 
2024; yet, data science presents ethical and legal issues that pose a threat to sustain-
ability and equity (Ali et al., 2025). Ethical issues are algorithmic bias changing to 
favor large-scale farms; 65% of 200 analyzed models do so in 2023; yields on 
African small plots are over-or under-predicted by 12–18% by those models, bene-
fiting the billion or so smallholder farmers, further disadvantaging 500 million 
farms (SITIENEI, 2024). Fair access to these tools has not been achieved, with only 
30% of low-income country smallholders accessing these tools against 85% in 
high-income countries due to the cost of the technology ($500/hectare IoT, $2000/
year ML platforms) as well as low connectivity to 45% of rural South Asia and 
Q. Ullah et al.


---

309
Fig. 14.2  Ethical decision-making framework for data science in agriculture
Africa (Coggins et al., 2022). General data abuse (sharing without the owner’s per-
mission) impacts trust, with 68% of the U.S. farmers fearing the sale of their data, 
and the agricultural data breaches are predicted to increase by 20% by 2024 glob-
ally. On the legal front, 1/10 platforms have been sued due to ML-based defect 
decisions, thereby resulting in the loss of 50 million U.S. crops, and cross-border 
data communications (where 25% of agricultural data is involved) is marred with 
GDPR nuances, with over 1.2 billion in fines in 2023 (Härtel, 2022). There is a vital 
need to balance between innovation and regulation; frameworks such as USDA 
guidelines, currently used by 85% of U.S. platforms, and public-private partner-
ships (50% of the projects) are adaptive and establish accountability. Compulsory 
stakeholder consultations, which are observed in most of the OECD countries, 
increased farmer confidence by 40% proportion, and informed an ethical decision-­
making framework (Frelih-Larsen et al., 2023). The decision tree shows the method-
ical process of ethical use of data in precision agriculture. It takes the stakeholders 
through data collection, consultation, and compliance to enable responsible innova-
tion (Fig. 14.2).
14.5  Best Practices for Regulatory Compliance 
in Data-Driven Agriculture
The uncontrolled growth of data-driven precision agriculture, which will occupy 
180 million hectares worldwide in 2024 and create 4.1 zettabytes of data per year in 
2025, requires effective regulatory frameworks to support ethical policies and data 
14  Regulatory Considerations for Utilizing Data Science in Precision Agriculture


---

310
use and guarantee the trustworthiness of farmers. Adherence to such regulations as 
GDPR and CCPA is paramount since in 2023, there were €1.2 billion of fines levied 
under GDPR, and in 2024, those were penalties under CCPA of $450 million (Munir 
et al., 2024). This should be done through compliance-by-design applied by 75% of 
the platforms, serving to reduce infringements by 20% since 2020, and through 
explicit tools that guarantee 25% less data gathering than was fundamental by 
GDPR. Strong data governance systems, which are deployed in 65% of the projects, 
reduce abuse of data by 18%, and 85% of EU farmers could enjoy the portability of 
data by 2024. The need for transparency is essential; 80% of platforms in the United 
States employ plain-language contracts, improving the comprehension of farmers 
by 35%, and real-time dashboards have provided a 40% increase in trust (Bist, 
2025). ISOBUS and other common standards, used on 45% of IoT devices, increase 
ease of interconnection, saving a hundred dollars per hectare (Olliver et al., 2023). 
The technology providers assist in compliance, where 70% of them use automated 
tools, and 55% provide cloud-based solutions, ensuring 95% GDPR compliance 
and 80% CCPA compliance. 40% of the providers enter into partnerships with regu-
lators to cut down regulatory gaps by 15% which leads to adaptive policies to sus-
tain innovation. Automated tools, used by 60% of platforms, reduced compliance 
costs by 25%, while training programs reached one million farmers globally, 
enhancing adoption by 15% (Table 14.2).
14.5.1  Collaboration for Adaptive Policies
Collaboration among regulators, farmers, and tech developers is vital for adaptive 
policies. In 2024, 50% of OECD countries established public-private partnerships 
to develop flexible regulations, improving compliance rates by 20% (Ning et al., 
2023; Schreiner, 2024). Farmer input, incorporated in 65% of policy frameworks, 
ensures regulations reflect practical needs, with 80% of farmers reporting higher 
satisfaction in collaborative regions. Hackathons and workshops that included 
10,000 stakeholders worldwide in 2023 created innovative ways of compliance, 
including data tracking based on blockchain that was adopted in 25% of the plat-
forms (Idowu, 2025). Such partnerships inspire scalable, fair policies, which help 
deliver a 50% rise in food output required by 2050.
14.6  Future Directions and Policy Recommendations
Precision agriculture offers a unique opportunity to achieve these highly positive 
outcomes, with the fast-growing field controlling 180 million hectares of land in 
2024 and producing 4.1 zettabytes of data in 2025 that require responsive rules to 
promote ethical conduct, fair access, and the capacity to embrace scaling to support 
a 50% increase in global food production by 2050. 70% of platforms applying AI 
Q. Ullah et al.


---

311
Table 14.2  Checklist for regulatory compliance in precision agriculture (Härtel, 2022; Tyagi & 
Tiwari, 2025; Ferdinand et al., 2021; Stephenson et al., 2021)
Compliance 
area
Best practice
Tools/resources
Examples
Adoption 
rate 
(2024)
Impact 
(2023–2024)
Data privacy
Obtain explicit 
farmer consent
Consent 
management 
systems
GDPR-­
compliant 
opt-in forms
95% 
(EU), 
80% 
(U.S.)
40% trust 
increase
Data privacy
Use plain-­
language data 
agreements
Transparency 
dashboards
John Deere’s 
Operations 
Center
80% 
(U.S.)
35% improved 
understanding
Data privacy
Conduct regular 
privacy audits
Audit software 
(e.g., OneTrust)
Bayer’s 
compliance 
audits
70%
20% violation 
reduction
Security
Implement 
encryption for 
IoT data
AES-256 
encryption 
protocols
Secure IoT 
sensors in 
Brazil
90%
20% breach 
reduction
Security
Regular 
vulnerability 
assessments
Penetration 
testing tools
Syngenta’s 
security 
reviews
65%
22% risk 
reduction
Security
Use 
anonymization 
for sensitive 
data
Data 
anonymization 
software
EU farm data 
platforms
85% 
(EU)
15% misuse 
reduction
Interoperability Adopt ISO 
11783 
(ISOBUS) 
standards
Open-source 
platforms (e.g., 
AgGateway)
Interoperable 
tractors in the 
U.S.
45%
$100/ha cost 
savings
Interoperability Support 
open-access 
data formats
API integration 
tools
India’s digital 
agriculture 
Mission
30%
15% efficiency 
increase
Interoperability Provide 
interoperability 
training
Online courses, 
workshops
African 
farmer 
training 
programs
40%
10% adoption 
increase
Reporting
Automate 
compliance 
reporting
Reporting 
dashboards 
(e.g., Power BI)
EU CAP 
reporting 
systems
90% 
(EU)
30% 
transparency 
increase
Reporting
Maintain data 
usage logs
Blockchain-­
based tracking
Australia’s 
data logs
55%
25% 
compliance 
cost reduction
Reporting
Engage 
stakeholders in 
reporting design
Collaborative 
workshops
USDA’s 
farmer 
consultation 
sessions
65%
20% 
satisfaction 
increase
This table provides a comprehensive checklist for regulatory compliance in precision agriculture, 
detailing best practices and tools. It highlights measurable impacts, guiding stakeholders toward 
ethical and efficient data use
14  Regulatory Considerations for Utilizing Data Science in Precision Agriculture


---

312
minimise yield prediction errors to 5–8% of crops such as maize, and blockchain, 
by 25% of platforms, increases data transparency and cuts in the amount of unau-
thorised data sharing by 18% and a rise in trust among farmers by 35%. 40% of 
platforms in the EU using real-time monitoring are GDPR-compliant, which also 
lowers the number of violations by 25%. Nevertheless, there are still loopholes: 
standardized formats are not enforced in 35% of platforms, raising costs by 1.2 bil-
lion dollars, and poor compliance in Africa contributes to a 15% growth in the num-
ber of data breaches. One of the proposed solutions is the global interoperability 
standards, regional enforcement task forces, and clear frameworks of liability where 
60% of OECD nations plan to pilot these solutions in 2024. The policy propositions 
include standard harmonization to reduce costs of integration by 20%, the ethical 
use of data should be incentivized by offering EU subsidies of 500 million euros, 
and the analysis of the existing relationships between the state and the business) to 
scale the use of public-private partnerships, which decreased the regulatory gaps by 
15%. The adaptive laws would increase the yields by 10–20% on 12 million hect-
ares, bridge the digital gap in 60% of small landowners, and improve food security 
for 9.7 billion people before 2030.
14.7  Conclusion
Precision agriculture using data science on 180 million hectares and producing 4.1 
zettabytes of data through to 2025 will require effective regulatory frameworks to 
govern data ownership, privacy, security, and intellectual property protection by 
companies that risk paying three billion Euros in GDPR fines in 2023 without com-
pliance. These factors guarantee a healthy usage, secure the farmers, 68% of whom 
are afraid of being misused by their data traffic, and build trust, which is observed 
when 95% of the farms in the EU comply with the GDPR in 2024. It is imperative 
to balance between innovation, ethics, and compliance so that innovations do not 
become strangled, with 25% of EU AI startups delayed in 2023 by overregulation 
and a 15% increase in data breaches in Africa caused by underregulation. Through 
public-private partnerships, stakeholders such as farmers, agribusinesses, and regu-
lators need to work together and develop policies that are adaptive and harmonized 
at the policy level to reduce the regulatory gaps by 15% in OECD countries in 2024. 
These policies can scale precision agriculture to meet 50% increased food demand 
by 2050, enhancing yields by 10–20% and saving $1.2 billion through interopera-
bility. The transformative potential of data science in agriculture—improving effi-
ciency, sustainability, and food security—hinges on sound regulations that empower 
equitable innovation and stakeholder trust.
Q. Ullah et al.


---

313
References
Abegunrin, G., Jadhav, A., Jauhar, A., & Nagpal, A. (2025). India: Agriculture data country profile. 
Gates Open Research, 9, 8.
Ahmad, L., & Nabi, F. (2021). Agriculture 5.0: Artificial intelligence, IoT and machine learning. 
CRC Press.
Ahmed, Z., Gui, D., Murtaza, G., Yunfei, L., & Ali, S. (2023). An overview of smart irrigation 
management for improving water productivity under climate change in drylands. Agronomy, 
13, 2113.
Ali, A. M. (2025). Environmental pollution and climate change implications of agricultural fertil-
izer use. In Agricultural nutrient pollution and climate change: Challenges and opportunities. 
Springer.
Ali, G., Mijwil, M. M., Buruga, B. A., Abotaleb, M., & Adamopoulos, I. (2024). A survey on artifi-
cial intelligence in cybersecurity for smart agriculture: State-of-the-art, cyber threats, artificial 
intelligence applications, and ethical concerns. Mesopotamian Journal of Computer Science, 
2024, 53–103.
Ali, G., Mijwil, M. M., Adamopoulos, I., & Ayad, J. (2025). Leveraging the internet of things, 
remote sensing, and artificial intelligence for sustainable forest management. Babylonian 
Journal of Internet of Things, 2025, 1–65.
Alvarado, S. C. (2023). The regulation of the ‘Open Data’ Policy and its elements: The legal per-
spective of the EU Copernicus Programme. In Space law in a networked world. Brill Nijhoff.
Atik, C., & Martens, B. (2021). Competition problems and governance of non-personal agricul-
tural machine data: Comparing voluntary initiatives in the US and EU. Journal of Intellectual 
Property, Information Technology and Electronic Commerce Law, 12, 370.
Atkinson, R.  D., & Atkinson, R. (2024). China is rapidly becoming a leading innovator in 
advanced industries. Information Technology and Innovation Foundation.
Avola, G., Distefano, M., Torrisi, A., & Riggi, E. (2024). Precision agriculture and patented inno-
vation: State of the art and current trends. World Patent Information, 76, 102262.
Badshah, A., Daud, A., Alharbey, R., Banjar, A., Bukhari, A., & Alshemaimri, B. (2024). Big data 
applications: Overview, challenges and future. Artificial Intelligence Review, 57, 290.
Basharat, A., Bewong, M., Krivokapic-Skoko, B., Ip, R. H., Lewis, C., Al-Saggaf, Y., & Islam, 
M. Z. (2024). The role of data governance in addressing potential risks associated with agri-
cultural data exchanges: A systematic literature review. Available at SSRN 4863615.
Bielik, P., Turčeková, N., Adamičková, I., Belinská, S., & Bajusová, Z. (2022). Will changes in 
the common agricultural policy bring a respectful approach to environment in EU countries? 
Visegrad Journal on Bioeconomy and Sustainable Development, 11, 21–25.
Bist, Y. (2025). Data privacy, ethics, and the role of Al in. In Demystifying emotion AI, robotics AI, 
and sentiment analysis in customer relationship management (p. 283). IGI Global Scientific 
Publishing.
Bonnet, P., Ciani, A., Molnar, J., & Nardo, M. (2025). EU’s strengths and weaknesses in the global 
semiconductor sector.
Coggins, S., Mccampbell, M., Sharma, A., Sharma, R., Haefele, S. M., Karki, E., Hetherington, 
J., Smith, J., & Brown, B. (2022). How have smallholder farmers used digital extension tools? 
Developer and user voices from Sub-Saharan Africa, South Asia and Southeast Asia. Global 
Food Security, 32, 100577.
Dritsas, E., & Trigka, M. (2025). Remote sensing and geospatial analysis in the big data era: A 
survey. Remote Sensing, 17, 550.
Elmstedt, K., & Ribbing Kristoffers, C. (2025). Who let the dogs out? Unleashing the South 
Korean Veterinary Market.
Fakeyede, O. G., Okeleke, P. A., Hassan, A., Iwuanyanwu, U., Adaramodu, O. R., & Oyewole, 
O.  O. (2023). Navigating data privacy through IT audits: GDPR, CCPA, and beyond. 
International Journal of Research in Engineering and Science, 11, 45–58.
14  Regulatory Considerations for Utilizing Data Science in Precision Agriculture


---

314
Ferdinand, T., Illick-Frank, E., Postema, L., Stephenson, J., Rose, A., Petrovic, D., Migisha, C., 
Fara, K., Zebiak, S., & Siantonas, T. (2021). A blueprint for digital climate-informed advisory 
services: Building the resilience of 300 million small-scale producers by 2030 (Working Paper, 
20, 116623). World Resources Institute.
Frelih-Larsen, A., Chivers, C.-A., Herb, I., Mills, J., & Reed, M. (2023). The role of public consul-
tations in decision-making on future agricultural pesticide use: Insights from European Union’s 
farm to fork strategy public consultation. Journal of Environmental Policy & Planning, 25, 
476–492.
Getahun, S., Kefale, H., & Gelaye, Y. (2024). Application of precision agriculture technologies 
for sustainable crop production and environmental sustainability: A systematic review. The 
Scientific World Journal, 2024, 2126734.
Glen Iii, C. M. (2024). Advancing agricultural biosecurity: Education and spatial solutions for 
small-scale farm resilience. Purdue University Graduate School.
Gomes, S. M. P. J. (2024). EU personal data protection standards beyond its Borders. In An analy-
sis of the European external governance through GDPR on data protection Laws in the ASEAN 
region. ISCTE-Instituto Universitario de Lisboa (Portugal).
Goswami, R., Dutta, S., Misra, S., Dasgupta, S., Chakraborty, S., Mallick, K., Sinha, A., Singh, 
V. K., Oberthür, T., & Cook, S. (2023). Whither digital agriculture in India? Crop and Pasture 
Science, 74, 586–596.
Graham, S., Pratley, J., Randall, D., Gill, L., & Mccormick, J. (2024). An evaluation of sec-
ondary agricultural education subject offerings and enrolments in Australia. Australian and 
International Journal of Rural Education, 1–23.
Guggenberger, N. (2025). Consent as Friction. Boston College Law Review, 66, 353–421.
Härtel, I. (2022). Agricultural law 4.0: Digital revolution in agriculture. In Handbook industry 4.0: 
Law, technology, society. Springer.
Heyl, K. (2024). Reform of the common agricultural policy of the European Union: Assessing 
subsidies for sustainability transitions and phosphorus management. Dissertation, Erfurt, 
Universität Erfurt, 2023.
Horton, T. J., & Kirchmeier, D. (2020). John Deere’s attempted monopolization of equipment 
repair, and the digital agricultural data market-who will stand up for American farmers? CPI 
Antitrust Chronicle.
Idowu, F. O. (2025). Beyond the classroom: Leveraging digital entrepreneurship education for 
youth empowerment in Nigeria and Africa. Available at SSRN 5200664.
Jiang, C., Miao, K., Hu, Z., Gu, F., & Yi, K. (2025). Image recognition technology in smart agri-
culture: A review of current applications challenges and future prospects. Processes, 13, 1402.
Juma, I., & Faturoti, B. (2025). Enforcing data privacy in Kenya and Nigeria: Towards an African 
approach to regulatory practice. International Review of Law, Computers & Technology, 1–26.
Lamine, S., Srivastava, P. K., Kayad, A., Arriola, F. M., & Pandey, P. C. (2023). Remote sensing in 
precision agriculture: Transforming scientific advancement into innovation. Elsevier.
Liu, J., & Sengers, P. (2021). Legibility and the legacy of racialized dispossession in digital agri-
culture. Proceedings of the ACM on Human-Computer Interaction, 5, 1–21.
Morais, R., Mendes, J., Silva, R., Silva, N., Sousa, J. J., & Peres, E. (2021). A versatile, low-power 
and low-cost IoT device for field data gathering in precision agriculture practices. Agriculture, 
11, 619.
MreŽar, F. (2023). Analysis of fines under GDPR. University of Zagreb. Faculty of Law. Information 
Technology Law and Informatics.
Munir, S., Kollnig, K., Shuba, A. & Shafiq, Z. 2024. Google’s chrome antitrust paradox. arXiv 
preprint arXiv:2406.11856.
Ning, L., Abbasi, K. R., Hussain, K., Alvarado, R., & Ramzan, M. (2023). Analyzing the role of 
green innovation and public-private partnerships in achieving sustainable development goals: 
A novel policy framework. Environmental Science and Pollution Research, 1–17.
Niu, H., & Chen, Y. (2024). Smart big data in digital agriculture applications. Springer.
Q. Ullah et al.


---

315
Njogu, J. W., Karuku, G., Busienei, J., & Gathiaka, J. K. (2024). Assessing determinants of scal-
ing up pathways for adopted CSA climate smart agricultural practices: Evidence from climate 
smart villages in nyando basin, Kenya. Cogent Food & Agriculture, 10, 2316362.
Okeyo, N. O. (2024). Legal prospects for achieving epistemic data justice for rural women in 
Tanzania and Kenya. Journal of Intellectual Property and Information Technology Law 
(JIPIT), 4, 205–253.
Olliver, A., Schlingmann, N., & Van Der Vlugt, P. (2023). ISOBUS Technologies–The Standard 
for Smart Agriculture. In Encyclopedia of Smart Agriculture Technologies. Springer.
Patel, U. (2025). The influence of the internet-of-things on Agri-food supply chain management 
efficiency in the United States. National University.
Polwaththa, K., Amarasinghe, A. Y., & Nandasena, G. (2024). A review of innovative fertilization 
strategies in precision agriculture. Open Access Research Journal of Science and Technology, 
12, 49–57.
Raji, M., Wilder, D., Ugwuoke, V., & Bashir, M. (2024). An assessment of the enforcement mecha-
nisms in African data protection laws. African Journal on Privacy & Data Protection, 1, 40.
Rashid, M., & Gani, G. (2025). Reimagining the future of sustainable agriculture in South Asia: 
Integrating ecological resilience, technological innovation, and inclusive policy reform for 
transformative agri-systems. In Precision agriculture and climate-resilient farming: Artificial 
Intelligence, IoT, and blockchain for sustainable agriculture (p. 118). Apress.
Rashid, M., Bari, B. S., Yusup, Y., Kamaruddin, M. A., & Khan, N. (2021). A comprehensive 
review of crop yield prediction using machine learning approaches with special emphasis on 
palm oil yield prediction. IEEE Access, 9, 63406–63439.
Roos, A. (2023). Data protection principles under the GDPR and the POPI act: A comparison. 
THRHR, 86(1).
Schreiner, L. (2024). International public-private strategies in sustainable investment and finance. 
Université Panthéon-Sorbonne-Paris I; Rheinisch-westfälische technische ….
Sharma, A. K. (2024). Comparative analysis of data protection Laws and.
Shukla, S., Bisht, K., Tiwari, K., & Bashir, S. (2023). Data economy in the digital age. Springer.
Sitienei, M. C. (2024). Machine learning in agriculture with application in maize (Zea mays) yield 
prediction modeling in Uasin Gishu County, Kenya. University of Eldoret.
Soussi, A., Zero, E., Sacile, R., Trinchero, D., & Fossa, M. (2024). Smart sensors and smart data 
for precision agriculture: A review. Sensors, 24, 2647.
Stephenson, J., Chellew, T., Köckritz, L. V., Rose, A., & Dinesh, D. 2021. Digital agriculture to 
enable adaptation: A supplement to the UNFCCC NAP technical guidelines.
Subrahmanyam, S., & Sri, G. S. (2026). Challenges and opportunities for tech entrepreneurs in 
agriculture. In Precision and intelligence in agriculture: Advanced technologies for sustain-
able farming (pp. 1–28). IGI Global Scientific Publishing.
Sultan, M., Imran, M., Ahmad, F., & Grichar, W. J. (2024). Irrigation systems and applications. 
BoD–Books on Demand.
Talucder, M. S. A., Ruba, U. B., Prova, S. J., & Robi, M. A. S. (2024). Moringa-based homestead 
to achieve sustainable development goals: A case study from Jaintiapur of Sylhet, Bangladesh. 
Heliyon, 10.
Tatenko, M., Nazarova, K., Nezhyva, M., & Hordopolov, V. (2024). Accounting and audit of agri-
culture enterprises in the USA. Economics Ecology Socium, 8, 78–88.
Tawffaq, M. R., Jasim, M. A., Mejbel, B. G., Issa, S. S., Alamro, L., Shulha, V. & Aram, E. IoT 
security in a connected world: Analyzing threats, vulnerabilities, and mitigation strategies. 
2024 36th conference of open innovations association (FRUCT), 2024. IEEE, 626–638.
Tyagi, A. K., & Tiwari, S. (2025). Blockchain and digital twin applications in smart agriculture. 
CRC Press.
Wijerathna-Yapa, A., & Pathirana, R. (2022). Sustainable agro-food systems for addressing cli-
mate change and food security. Agriculture, 12, 1554.
14  Regulatory Considerations for Utilizing Data Science in Precision Agriculture


---

316
Wilgenbusch, J., Lynch, B., Hospodarsky, N. & Pardey, P. 2020. Dealing with data privacy and 
security to support agricultural R&D: Technical practices and operating procedures for respon-
sible agroinformatics data management.
Wood, S., Stacie, H., Mcfadden, M., Akhiljeet, K., Sarongrat, W., Schoentgen, A., Grant, F., & 
Laura, W. (2020). Digital sovereignty: The overlap and conflict between states, enterprises and 
citizens. Plum Consulting, 20, 29.
Yun, A. R. (2024). Stakeholder perceptions of California’s data privacy regulation. University of 
California.
Q. Ullah et al.
