# Chapter 9: Impact of Climate Change on Plant Pathogens, Disease and Food Security

*Source: AI & Data Sciences for PA, pages 193-215*

187
© The Author(s), under exclusive license to Springer Nature Switzerland AG 2026
S. Fiaz et al. (eds.), Artificial Intelligence and Data Sciences for Precision 
Agriculture, https://doi.org/10.1007/978-3-032-12770-9_9
Chapter 9
Impact of Climate Change on Plant 
Pathogens, Disease and Food Security
Rabbia Khalid, Umair Riaz, Muhammad Usama Khan, Muqarrab Ali, 
and  Tanveer-ul-Haq
Abstract  Climate change has a serious effect on plant health by modifying the 
relationship between crops and pathogens, compromising world food security. 
Rising temperature, shifts in precipitation and humidity, increase CO₂ levels, and 
extreme weather events enhance the rate of spread, survival, and virulence of plant 
pathogens. These changes promote the emergence and re-emergence of diseases, 
lower crop yields, and enhance post-harvest losses. Pathogens easily adapt to novel 
climates, host crops, and management practices, whereas host tolerance and resis-
tance mechanism and frequently compromised. Integrated plant health manage-
ment, predictive modeling, and sustainable farming practices are the keys to 
managing disease risks. In the absence of effective adaptation measures, climate-­
driven plant diseases will continue to pose threats to food production, especially in 
exposed areas.
Keywords  Climate change · Plant pathogens · Crop diseases · Food security · 
Resistance · Tolerance · Extreme weather · IPHM · Pathogen spread · Agricultural 
productivity
9.1  Introduction
About a billion individuals are as of  hungry meaning they need get to nourishment 
in spite of the reality that the multiplying of cereal and animals’ generation in the 
last-mentioned portion of the twentieth century ought to have delivered a worldwide 
nourishment supply adequate for everybody (Daszkiewicz, 2022). The FAO defini-
tion of nourishment security which was created from the world food conferences in 
1996 and 2002 places a solid accentuation on get to food not fair physical 
R. Khalid · U. Riaz (*) · M. U. Khan · M. Ali ·  Tanveer-ul-Haq 
Department of Soil & Environmental Sciences, MNS-University of Agriculture,  
Multan, Pakistan
e-mail: umair.riaz@mnsuam.edu.pk


---

188
nourishment generation but moreover ensured adequate wage to buy nourishment to 
meet the needs of country and urban people FAO definition states
Food security exists when all people at all times have access to sufficient, safe and nutri-
tious food to meet their dietary needs and food preferences for an active and healthy life.
Ironically, food producers—especially small holders—are frequently the ones most 
vulnerable to food insecurity! Less than 25% of Malawian farmers become self-­
sufficient in maize, even during prosperous years 2000–2001 (Parrish, 2024). Food 
can be acquired through production, trade or barter, or transfers like food assistance. 
Other essential components of food security include food safety and quality, as well 
as an adequate and stable supply (free from shortages).
For the rustic destitute, guaranteeing a not too bad wage habitually involves 
developing cash crops to offer in nearby, territorial, or worldwide markets in expan-
sion to staple crops for their claim utilize and for deal when there is an overabun-
dance. In expansion to empowering them to meet their essential needs, expanding 
their salary through generation, expansion, or esteem expansion will reduce their 
vulnerability to collect disappointments and deficiencies of staple crops. By giving 
them healthcare and instructive assets, the extra cash gotten from cash crops will as 
often as possible raise their standard of living (Hashmiu et al., 2022). Twenty to 
forty percent of losses in the worldwide food industry are caused by plant pests and 
diseases. Diseases and pests pose a serious risk to plant health, which can impact 
crop output, growth, and production costs. Through post-harvest losses, they also 
have an indirect impact on the nutritional value and quality of foods. The capacity 
of creepy crawly bugs and maladies to rapidly adjust to moving climatic conditions, 
host plants, and pesticides makes them a genuine risk to the strategies of bother 
administration utilized nowadays. Plant wellbeing is presently as often as possible 
seen as a single illness with a one-step remedy, but for a feasible, sound environ-
ment, it must be tended to in a more coordinates, all-encompassing way. Plant well-
being consolidates plant security with plant cleanliness, exchange, nourishment 
quality, biology, and yield-related components, nourishment amount, and biodiver-
sity. The objectives of plant health are being impeded by global trade and changing 
climate circumstances, endangering the global food security agenda. Growing 
healthy plants with the best monitoring and assessment system is the goal of the 
Integrated Plant Health Management (IPHM) method. The significance of plant 
wellbeing administration in making more specialized and focused on items with 
less reliance on chemical pesticides seem be incredibly upgraded by advancements 
in agrarian investigate, such as innovative headways, atomic science devices, bio-­
control operators, and nano-based sensors.
Changes in the cryosphere, hydrosphere, biosphere, and other climatic and inter-
related factors have continuously had an effect on the earth’s climate. It is com-
monly acknowledged that human activity is now having a greater impact on changes 
in the global climate (Ehlers et al., 2024). Global releases of radiatively active gases, 
such as CO2, have been rising rapidly meanwhile 1750. If this movement cannot be 
effectively stopped, it is expected to continue.
R. Khalid et al.


---

189
Industry has contributed to man-made increases in CO2 emissions, especially 
through the use of carbon-based fuels. The average world temperature has increased 
by 0.74 °C in previous century, while the atmospheric CO2 content has risen to 368 
parts per million in 2000 from 280 parts per million as in 1750 (NOAA, 2023). 
Under the A2 scenario, temperatures are expected to upsurge by 3.4 °C and CO2 
concentrations to reach 1250 ppm by 2095. This will be accompanied by amplified 
climate changeability and more extremist weather events (IPCC, 2023).
There is a great deal of regional and temporal variation underlying these patterns, 
with different parts of the world projecting different effects of climate variation. The 
results of models that consider geographic parameters like geology, arrive mass 
conveyance, sea streams and water masses, and well-known meteorological marvels 
like discuss streams give a few prove of this (Chakraborty & Newton, 2011). 
However, historical data reveals seasonal and regional variation that is not taken 
into account in model processes. This distinction has significant implications for 
practical processes like crop sowing, harvesting, or pest and pathogen contamina-
tion, and consequently all the activities that result from these effects.
Plant security specialists must collaborate with societal alter, recognizing its 
essential forms and impacting components, in arrange to comprehend the most 
successful ways to oversee plant illnesses to improve nourishment security in the 
setting of climate alter. In specific, there is a noteworthy portion to play in 
improving nourishment security. When combined with postharvest ruining and 
quality corruption, plant bothers and illnesses have the potential to deny human-
kind of up to 82% of the achievable abdicate in the case of cotton and over  
50% for other major crops. The region with limited resources will suffer with 
higher losses.
Between 2001 and 2003, the definite average losses for rice were 37.4%, of 
which 15.1% were due to bothers, 10.8% to diseases, and 1⋅4% to virulent. Weeds 
accounted for the residual 10⋅2% of losses. Plant sicknesses cause an estimated 
10–16% of the world’s harvest to be vanished each year. The economic cost of ill-
ness losses is $220 billion USD. Other postharvest losses range from 6% to 12%; 
they were hard to assess because they were especially severe in developing tropical 
nations with little infrastructure.
Plant diseases can cause widespread destruction and change the trajectory of 
political and social history, as demonstrated by the Bengal famine and the notorious 
Irish potato famine of the nineteenth century.
9.2  Climate Change Factors Influencing Plant Pathogens
In certain route systems, the impact of climate variation on plant pathogens and the 
illnesses they produce has remained studied. The impact of illnesses on crops is 
predicted to shift as a result of predicted environmental changes that alter host 
9  Impact of Climate Change on Plant Pathogens, Disease and Food Security


---

190
vulnerability and impact pathogen development and survival rates. Depending on 
the pathosystem and geographic location, these climate change will have different 
effects. These modifications may have an impact on host specificity and plant infec-
tion processes in addition to the ideal conditions for infection (Gullino and oth-
ers, 2022).
Many viruses have been projected to move into new terrestrial zones when tem-
peratures rise, where they will encounter new potential hosts. Environmental condi-
tions can have a direct impact on a number of a pathogen’s biological characteristics. 
Temperature, relative humidity (RH), and, in the case of foliar infections, frequently 
leaf dampness, all have a significant influence on propagule production and sprout-
ing as well as pathogen development rates (Salazar-Hamm & Torres-Cruz, 2024). 
The temperature needed to cause infection varies greatly depending on the type of 
pathogen. Generally speaking, more destructive epidemics result from prolonged 
eras of environmental conditions (temperature, precipitation, and humidity) that are 
closely perfect for a pathogen’s development.
Temperature and relative moisture can have an influence on pathogen survival 
when there is no host present (e.g., overwintering and over-summering). As tropical 
species have a limited temperature expansion range and are therefore more vulner-
able to temperature alterations, the robust possessions of global warming are esti-
mated to be felt in the tropics, even still the predicted temperature rise there will be 
comparatively slight when compared to that projected for temperate climates. 
Moreover, numerous species are presently existed in quite near to their optimum 
temperature range. A greater range of temperatures may be tolerated by pathogens 
that have progressed at advanced latitudes (Singh et al., 2025).
The pathogens usually live in climates chiller than their physiological optima; so, 
heating is probable to increase their suitability and the risk of waves of the disorders 
with which they are connected (Yadav & Upadhyay, 2023).
With the intergovernmental Panel on Climate Change (IPCC), the influence of 
human greenhouse gas emissions on the global climate is important.In particular, 
the increase in the average temperature of the planet due to CO2 and methane (CH4) 
emissions from human activity had many effects, including: disruptions in Natural 
normal cycles, rising sea heights, and an increase in intense weather events (Kabir 
et  al., 2023). On the other side, desertification has prominent local and global 
effects. Research shows that around 10–20% of global greenhouse gas discharges 
contribute mainly to the atmosphere through CO2 emission(Arif, 2024). Indonesia 
and Brazil are the top participants, and deforestation is responsible for around 80 or 
70% of emissions. In addition to global warming due to CO2 emissions and bio-
physical changes, deforestation increases local average annual temperature by about 
1 °C, affecting precipitation patterns, particularly since the industrial era (Lawrence 
et al., 2022).
R. Khalid et al.


---

191
9.2.1  Temperature
In addition to life cycle, distribution and pathogenicity of plant diseases, tempera-
ture is an important environmental component that affects the growth, development 
and physiological processes of the system (Kumar & Mukhopadhyay, 2025). 
Furthermore, temperature has a significant impact on the pathogen infection pro-
cess, affecting the dynamics of host resistance, sporulation, inoculum distribution, 
latency period, speed, and length (Lahlali et al., 2024). Higher temperatures typi-
cally decrease host defensive mechanisms while facilitating the progress and spread 
of plant diseases, including bacteria and fungus (Devi et al., 2022). However, the 
optimal temperature range for Pathogens interactions may vary, and some patho-
gens may be susceptible to extremely elevated or cold temperatures (Porras 
et al., 2023).
Increased average global temperature due to climate variation has a major impact 
on plant disease (Priya et al., 2024).e.g., higher temperatures can lead to changes in 
agroclimatic zones, causing host plants to migrate and enabling the development of 
new disease complexes (Tiwari, 2024). Furthermore, warmer trends might make 
infections and their vectors—like insects and nematodes—more resilient and long-­
lived, allowing them to expand their geographic range and duration of activity 
(Yadav & Upadhyay, 2023).
Moreover, climate-driven changes in the phenology and physical condition of 
host plants can make either more susceptible or more resilient to pathogens (Kundlas 
& Kumawat, 2024). Increased temperatures have been shown to exacerbate a num-
ber of crop diseases, such as citrus canker (Xanthomonas spp.), rice blast 
(Magnaporthe grisea), potato late blight (P. infestans), and wheat rust (Puccinia tri-
ticina) (Charaya et al., 2021).
9.2.2  Precipitation
Rainfall is vital climatic factor that affects the plant illnesses by influencing water 
and nutritional supply, soil moistness, pH, pesticide escape, runoff, and the develop-
ment and spread of inoculum (Chen et al., 2023). Additionally, rainfall is important 
to estimating the period of leaf wetness, which significantly impacts the infection 
and sporulation of many leave pathogens (Beyer et al., 2022). However, depending 
on the precipitation’s timing, occurrence, concentration, and type, as well as how it 
interacts with many other meteorological variables like temperature and humidity, 
its impact on plant diseases might vary (Lim et al., 2023). The effect on plant dis-
ease changes depending on timing, frequency, intensity of precipitation, and inter-
action with other weather elements such as temperature and moisture (Feldman 
et al., 2024).
9  Impact of Climate Change on Plant Pathogens, Disease and Food Security


---

192
Changings in precipitation pattern resulting from climate variation have variety 
of impacts on plant diseases (Raza & Bebber, 2022). For instance, an increase in 
rainfall can result in a greater frequency and concentration of soil-borne and foliar 
diseases, such as root rot, damping-off, leaf spot, and blight (Lamichhane 2023). 
Moreover, Additional precipitation can intensify the likelihood of flooding, and can 
cause oxygen-less conditions which prefer to grow certain pathogens, like pitium 
spp. and Phytophthora spp. (Martínez-Arias et al., 2022). Beyond this, reduction in 
precipitation can decrease the prevalence and extent of such diseases like mold and 
mold (PM), but can also affect other pathogens like Fusarium spp. and Verticillium 
spp. (Maurya et al., 2022). Furthermore, reducing precipitation can increase reli-
ance on irrigation, which can promote the favorable state of certain diseases, such 
as bacterial wilt caused by Erwinia tracheiphila and root-knot nematode influenced 
by Meloidogyne spp. (Erayya et al., 2023).
9.2.3  Humidity
Moisture is also important climatic element that affects plant disease by concerns 
about essential processes such as evapotranspiration, evaporation, transpiration, 
host plant conductivity, plant pathogenic germination, infection, survival, etc. (Dixit 
and Kumari, 2023). Additionally, dew forms and deposits due to air humidity that 
gives free water to many microorganisms (Beysens, 2022). In general, excessive 
levels of air humidity reduce the efficacy of host fighting mechanisms and con-
trolled measurements, while simultaneously promoting the growth and extent of 
diseases of plants, especially those influenced by bacteria and fungi (Lim et al., 
2023). The effect of humidity on plant disease varies depending on the form and 
level of pathogen, host system, and weather elements such as temperature and pre-
cipitation (Dixit and Kumari, 2023).
Changes in atmospheric moisture levels are expected to have a major impact on 
plant diseases caused by climate change. For example, an increase in humidity can 
lead to more frequent and severe events of leaf and fruit diseases like charcoal thr 
(Collotrichum spp.), Schorf (Streptomyces Scabies), and grey shapes (Botrytis 
cinerea) (Maurya et al., 2022). Furthermore, higher moisture levels can rise the 
likelihood of post-harvest diseases like grey mold and soft rot (Pandanus conoides), 
resulting in substantial losses during storing and transport (Moradinezhad & 
Ranjbar, 2023).
Beyond this, lowering air moisture levels can decrease the occurrence and infec-
tion of diseases i.e.; rust and smut. However, it may also increase the vulnerability 
of host plants to other pathogens (Jeger, 2022). Furthermore, a decrease in moisture 
levels may affect the pollen and nectar quality and quantity which in turn could pos-
sibly affect the reproduction of the host plant due to poor pollination (Biella 
et al., 2022).
R. Khalid et al.


---

193
9.3  Extreme Weather Events
In addition to changing plant pathogenicity and population dynamics and diversity 
of its vectors, extreme weather phenomena are quite environmentally compatible 
with plant diseases by causing physical damage, physiological stress and biochemi-
cal changes in host plants. Climate change causes storms, heat waves, cold snaps, 
and hail to occur more frequently with greater intensity (Faranda et al., 2022). The 
effectiveness of management methods is sometimes diminished by these severe 
weather patterns, which often make host plants more vulnerable to diseases (Gullino 
et al., 2022).
In order to spreading rust and aphid carriers, storms can physically harm host 
plants allowing pathogens like fire blight and crown gall to enter (Deitz et al., 2024). 
These severe weather patterns often make host plants more likely to have diseases, 
which possibly lowers the potency of control measures (Gullino et al., 2022). Heat 
waves and cold snaps can cause oxidative stress and heat in plants, which prevent 
respiration and photosynthesis and increases susceptibility to diseases (Rivero et al., 
2022). Storms can physically damage host plants, allow pathogens like fire blight 
and crown gall to enter, as well as disperse rust and aphid carriers (Deitz et al., 
2024). Climate change causes storms, heat waves, cold snaps, and hail to happen 
more repeatedly and with greater harshness (Faranda et al., 2022). The effectiveness 
of management methods is sometimes diminished by these severe weather patterns, 
which often make host plants more vulnerable to diseases (Gullino et al., 2022). 
Storms can physically damage host plants, allowing pathogens to enter, as well as 
disperse rust and aphid carriers (Deitz et al., 2024).
9.3.1  Solar Radiation and Wind
Beside temperature, a change in climate has affected other climatic factors that are 
crucial for plant ecosystems, like wind and solar radiation. For instance, Since the 
1990’s rise in global radiations has affected the photosynthesis in primary producers 
(Lahlali et al., 2024). Aquatic ecosystems depend on phytoplankton communities, 
which have changed as a result of this transition. These modifications lead to more 
intense algal blooms when paired with higher nutrient levels from increased rainfall 
and runoff, demonstrating the intricate relationships between elements of climate 
change and aquatic life (Costa et al., 2023). Additionally, solar radiation can affect 
the growth and dissemination of plant diseases by, influencing the ability of fungal 
spores to survive on plants. For instance, photosynthesis in primary producers dur-
ing the spring at Lake Taihu, China, has been impacted by the rise in global radia-
tion since the 1990s (Lahlali et  al., 2024). Aquatic ecosystems depend on 
phytoplankton communities, which have changed as a result of this transition. These 
modifications lead to more intense algal blooms when paired with higher nutrient 
levels from increased rainfall and runoff, demonstrating the intricate relationships 
9  Impact of Climate Change on Plant Pathogens, Disease and Food Security


---

194
Table 9.1  Overview of climate change factors and their impacts on plant pathogens, with 
associated quantitative data highlighting the severity and scope of these changes
Factor
Impact on pathogens
Key changes
Quantitative data
Rising 
Temperatures
Increased virulence and 
spread of heat-tolerant 
pathogens
Global temperature 
increase by 1.1 °C since 
the industrial era
20–30% increase in 
virulence (1–2 °C 
rise)
Precipitation 
Patterns
Waterborne pathogens 
thrive in wet; drought 
favors mildew/rust
More extreme wet and 
dry conditions
Doubling of 
waterborne pathogens 
in high-rainfall areas
Increased CO₂ 
Levels
Elevated spore 
production, especially for 
foliar pathogens
Atmospheric CO₂ risen 
from 280 to 420 ppm
15–30% increase in 
spore density
Extreme Weather 
Events
Enhanced soilborne 
pathogen prevalence; 
latent pathogen activation
Increased frequency of 
floods, droughts, and 
heatwaves
40% increase in 
Fusarium during 
floods
Changes in Soil 
Microbiomes
Pathogens gain 
competitive advantage 
over beneficial microbes
Warming and drought 
reduce microbial 
diversity
30–50% loss in 
beneficial microbes
between elements of climate change and aquatic life(Costa et al., 2023). Beyond 
temperature, climate change has affected other climatic elements that are important 
to plant ecosystems, like wind and solar radiation.
For example, it has been demonstrated that exposure to UV radiation suppresses 
gray mold on strawberries and, a severe beet leaf blight (Pethybridge et al., 2024). 
Spore-producing fungi on plant aerial parts, such leaves or flowers, are simply 
spread by air across long distances. PM and rust fungi that infect cereal are two 
examples (Krishna, 2024). Wind carries dry, light spores or propagules more readily 
than damp, heavy ones. Xanthomonas axonopodis pv. citri (citrus canker) is one 
pathogen that depends on wind dissemination of a dry inoculum (Bahadur & 
Srivastava, 2022). The infections can be re-established where the host plant is being 
absent seasonally due to the ability of pathogens to disseminate over long distance 
through wind. This may result in founder effects, in which epidemics are caused by 
unusual pathogen genotypes as describe in (Table 9.1).
9.4  Interaction Between Plant Hosts and Pathogens 
in a Changing Climate
Studies of atmospheric change carried out in open-topped chambers and Free Air 
Concentration Enrichment (FACE) systems have improved knowledge of how ele-
ments like increasing CO2 and O3 levels affect the emergence of plant disease out-
breaks. Using these systems, plant biologists have focused more on examining how 
different characteristics of climate variations affect the emergence of plant disease 
waves and the precise mechanisms that change the relationships between plant 
R. Khalid et al.


---

195
pathogens and their hosts in the field as a result of growing concerns about the pos-
sessions of global climate change.
The disease triangle is the three-way relationship between a virulent pathogen, a 
susceptible host plant and an optimum environment conducive to illness develop-
ment that leads to the expression of plant diseases. Environmental variations are 
connected to 44% of the emergence of new plant diseases and are known to worsen 
the symptoms of existing ones (Roussin-Léveillée et al., 2024). Thus, the alterations 
in climate-related environmental conditions have the potential to change the co-­
evolutionary relationships between plants and pathogens, as well as the occurrence 
and harshness of plant disease epidemics and disease pressures on crop and natural 
plant ecosystems (Paplauskas, 2024).
9.4.1  Resistance and Tolerance as Two Arms of Host Defense
“Any being, if it differs even slightly in any way that is profitable to itself, under the 
complex and sometimes varying conditions of life, will have a better chance of sur-
viving, and thus be naturally selected,” according to Darwin’s 1859 book On the 
Origin of Species. This is because there is a constantly recurrent struggle for sur-
vival because many more individuals of each species are born than can potentially 
survive. Infectious disease outcomes are significantly influenced by evolution, and 
critical to comprehend the evolutionary processes which allow viruses to elude 
immune responses, adapt to novel habitats, and acquire treatment resistance. The 
host can develop a range of defense mechanisms in response to a parasite invasion, 
which are commonly categorized as resistance and tolerance. Tolerance is the capa-
bility of anything to minimize the harm produced by parasitic infection without 
badly affecting their fitness, whereas resistance in theoretical evolutionary models 
is typically defined as the host’s capability to act against the disease-­causing agent 
and reduce their fitness (Buckingham & Ashby, 2022). The development of leaf 
trichomes in the perennial herb Arabidopsis lyrata, increased glucosinolate levels in 
Arabidopsis thaliana, or the synthesis of numerous secondary defense compounds 
like diterpenes and phenolics are just a few examples of how resistance traits mani-
fest in the world of plants (Nandi et al., 2022). In contrast, insects demonstrate 
resistance through a strong immune system that provides protection against para-
sites or physiological barriers like the stomach wall that inhibit parasite invasion 
(Zeng et al., 2022). In contrast, tolerance qualities in plants are characterized by 
their ability to adjust growth rates, allocation patterns, and rates of photosynthesis 
and nutrient absorption (El Amrani, 2023). Other instances include increased off-
spring production after infection, prolonged survival after infection, and root stor-
age for recovery after damage (Mageroy et al., 2023). Other tolerance features, 
including delayed leaf aging, specific leaf area, relative growth rate, and higher leaf 
addition rate, have also been seen in plants (Zhao et al., 2022). When exposed to 
intestinal parasites, insects like the bumblebee Bombus terrestris can also get 
9  Impact of Climate Change on Plant Pathogens, Disease and Food Security


---

196
tolerant (Blasco-Lavilla et al., 2024). Plant ecologists have clearly defined the dual-
component defensive approach, which includes both tolerance and resistance, to 
assess plant health in interactions with pathogens (Tanner et al., 2022). Although 
hosts can acquire both resistance and tolerance to lessen the negative effects of 
infection, it is important to distinguish between the two because of their different 
ecological and evolutionary implications (Ahmad et al., 2022).
For instance, tolerance does not work to decrease the risk of infection and para-
site reproduction within the host; resistance does. A negative feedback loop is cre-
ated when a resistance gene spreads throughout a host population, which lowers the 
prevalence of parasites and reduces the fitness benefit of having the resistance gene 
(Walsman et al., 2023). Polymorphisms may result from this negative frequency 
dependence, which prevents a resistant feature from being fixed within the host 
population (Hulse et al., 2023).
On the other hand, tolerance increases disease prevalence by reducing illness 
severity and extending the life of tolerant hosts. In contrast to resistance, a tolerance 
trait is positively selected for and will become fixed in a host population (Jeger, 
2023). Additionally, there is experimental evidence of the difference between the 
two defense systems. Resistance mechanisms, such immunological responses, can 
eliminate parasites and lower expenses related to parasite exposure, like blood loss. 
However, tolerance mechanisms, such tissue regeneration or resource compensa-
tion, enable the host to deal with increased parasite exposure rather than eradicate 
the parasite (Akintunde & Adegoke, 2023). As a result, tolerance and resistance can 
both significantly but differently influence how host-parasite interactions evolve. 
Researchers have worked hard in the last few decades to understand how these 
defense systems affect evolution. However, tolerance has gotten relatively less 
attention than resistance to plant diseases, which has been extensively documented 
in the literature.
9.5  Emergence of New and Re-emerging Plant Diseases
Plant diseases that have altered the route of human history are straightly linked to 
the history of plant pathology. Millions of people died and starved during the Irish 
potato famine, which was brought on by late blight. It also caused one of the largest 
human migrations in history. Other plant diseases have had a variety of effects on 
people’s quality of life. The introduction of fungicides, clean seeds, host resistance, 
and numerous other methods have reduced the impact of plant diseases; however, 
the introduction of rapid transportation technologies has increased global trade and 
human migration while also increasing the risk of anthropogenic plant pathogen 
invasions, which may be exacerbated by climate change. Other plant diseases have 
had a variety of effects on people’s quality of life (Khatri et al., 2024).
R. Khalid et al.


---

197
9.5.1  Reasons for Emerging New Plant Pathogens
The emergence of new plant pathogens can be attributed to various factors, and it is 
important to understand the underlying causes in order to effectively manage and 
prevent their spread. Here are several reasons for the emergence of new plant 
pathogens:
9.5.2  Introduction of a New Pathogen Species or Type
To circumvent host defences, pathogens can develop and adapt, giving rise to new 
strains or species. This might happen because of genetic recombination or mutation 
events that give rise to new harmful traits. One instance of a new type entering a 
species is the emergence of the wheat stem rust pathogen race Ug99 in East Africa. 
Because it may get past the resistance present in popular wheat varieties, this dis-
ease poses a hazard to wheat production. Before Ug99 spreads by contaminated 
plant materials or other methods, urgent efforts are needed to build effective resis-
tance in U.S. cropping systems (Hussain, 2024).
9.5.3  Global Trade and Travel
Increased international trade and travel facilitate the movement of plant material, 
including infected plants and pathogens, across different regions. This can introduce 
new pathogens to susceptible plant populations, especially in areas where they have 
not previously been present (Caruso et al., 2022).
9.5.4  Environmental Changes
Environmental factors that can lead to novel ecological conditions that support the 
formation of plant diseases include climate change, changes in land use, and habitat 
fragmentation. Changes in seasonal timing, the transmission of diseases, the distri-
bution of host plants, and precipitation patterns can all be impacted by changes in 
temperature, 60 precipitation patterns, and host plant distribution(Yadav & 
Upadhyay, 2023). As a result, pathogens may be able to colonize new places, and 
diseases may start to spread to previously unaffected areas. Additionally, unfavour-
able climatic conditions may modify interactions between pathogenic organisms, 
plant-pathogen interactions, and plant-insect-pathogen interactions, changing the 
biology of microorganisms and causing them to become opportunistic 
pathogens(Ahsan et al., 2024).
9  Impact of Climate Change on Plant Pathogens, Disease and Food Security


---

198
9.5.5  Agricultural Practices
Intensive agricultural practices, such as monoculture cropping, excessive use of 
pesticides, the cultivation of genetically similar plant varieties, and a lack of crop 
rotation, can create conditions that promote the emergence and spread of plant 
pathogens (Richard et al., 2022). These practices can reduce the genetic diversity of 
plants, making them more vulnerable to pathogen attacks.
9.5.6  Resistance Breakdown
The selection of virulent strains that can bypass host defence mechanisms might 
result from the ongoing cultivation of plant varieties resistant to a particular disease. 
This could lead to the creation of new pathogenic strains that can severely harm 
previously resistant plants and expand the area of crops that are vulnerable. For 
example, when maize breeders chose to use a particular type of male sterile cyto-
plasm for varieties planted across the United States in the 1970s, southern corn leaf 
blight (SCLB) became a significant problem. It was shown that the plants were 
vulnerable to SCLB because of this cytoplasm (Zhang et al., 2022). Because the 
homogeneity of resistant plant types, place selection pressure on the pathogen to 
create genotypes that can overcome the resistance, it can also cause the onset of 
disease.
9.5.7  Hybridization of Existing Pathogen Species
Existing disease species may hybridize when they come into contact because of 
shifting geographic distributions, giving rise to new infections. This process can 
lead to the emergence of novel pathogens with genetic characteristics derived from 
multiple sources, potentially resulting in increased pathogenicity. Dutch elm 
­disease epidemics, for example, may have been influenced by hybridization  
events between different pathogen species as describe in (Table 9.2) (Copeland 
et al., 2023).
It is without a doubt that the genetic variation seen in populations of plant patho-
gens is due to the many types of mutation, recombination, and other sorts of genetic 
exchange that are thought to be the basis of the evolutionary processes for plant 
pathogens, particularly viruses. In this context, environmental variables are crucial 
for fostering the development of pathogens. However, resistant cultivars are the best 
way to address this problem, and farmers are adopting them because they are cost-­
effective and environmentally safe (Bhagat et al., 2024).
R. Khalid et al.


---

199
Table 9.2  Emergence of new and re-emerging plant diseases: causal agents, affected crops, and 
contributing factor
Disease 
name
New or 
re-emerging?
Causal agent
Affected 
crops
Impact
Possible causes 
of emergence/
re-emergence
Wheat 
Blast
New
Magnaporthe 
oryzae
Wheat
Yield loss, 
reduced grain 
quality
Climate change, 
international 
trade, genetic 
mutations
Fusarium 
Head Blight
Re-Emerging
Fusarium spp.
Wheat, 
Barley, 
Maize
Toxin 
production, food 
safety concerns
Warmer 
temperatures, 
monoculture 
practices
Xylella 
Fastidiosa
New
Xylella 
fastidiosa
Olive, 
Citrus, 
Grapevine
Severe wilting, 
economic losses
Global trade, 
insect vectors 
(e.g., spittlebugs)
Cassava 
Mosaic 
Disease
Re-Emerging
Geminiviruses
Cassava
Reduced yield, 
food security 
threats
Climate change, 
increased 
whitefly 
populations
Banana 
Fusarium 
Wilt (TR4)
Re-Emerging
Fusarium 
oxysporum 
TR4
Banana
Destruction of 
banana 
plantations
Resistant strains, 
soil persistence 
of pathogen
Tomato 
Brown 
Rugose 
Virus
New
Tobamovirus
Tomato, 
Pepper
Reduced fruit 
quality, 
economic 
impact
Global seed 
trade, lack of 
resistant varieties
Citrus 
Greening 
(HLB)
Re-Emerging
Candidatus 
Liberibacter
Citrus
Unmarketable 
fruit, tree 
decline
Insect vectors 
(psyllids), 
climate shifts
9.6  Impact on Agricultural Productivity and Food Security
To fulfill the world’s population’s anticipated need by 2050, global food supply 
needs to rise by 50%. It will be considerably more difficult to meet this challenging 
goal if climate change causes parts of the Himalayan glaciers to melt, which would 
impact water supplies and 25% of global cereal production in Asia. Although food 
production has doubled over the past 40 years due in part to pest and disease man-
agement, infections still account for 10–16% of the world’s harvest (Subedi 
et al., 2023).
9.6.1  Case Study: Fusarium Head Blight, Climate Change 
and the Wheat Value Chain
Diseases like wheat FHB have an influence on food safety and quality and plant 
diseases are a noteworthy barrier to the production and quality of essential food 
items they are especially concerning since they straightly affect the human health 
9  Impact of Climate Change on Plant Pathogens, Disease and Food Security


---

200
and animals health in addition to decreasing yield among the main food safety 
issues linked to a changing climatic conditions in europe are mycotoxin and pesti-
cide residues in food (Mathur et al., 2023). The influence of anticipated climate 
variation on fhb and its potential effects on the production processing and marketing 
stages of the wheat value chain are examined in this section wheat is the most sig-
nificant source of carbohydrates accounting for half of all dietary calories in places 
like North, Africa, Turkey and Central Asia and on an average one-fifth of worlds 
populations total caloric intake wheat is processed into a range of finished products 
to satisfy affluent consumers and grain quality is increasingly a determining ele-
ment in international grain trade. For example, the Prime Minister of Australia Pan 
bread, hearth bread, and white salted noodles are made with hard-grade wheat cul-
tivars; biscuits, cakes, and pastries are made with soft-­grade cultivars; and pasta and 
couscous are made with durum wheat.
More than 800,000 tons of soft-grade wheat are farmed in Scotland to produce 
alcohol (Dogbe & Revoredo-Giha, 2022).Less developed nations account for over 
half of the world’s wheat land, which is over 200 million hectares. These nations 
have seen consistent increases in productivity due to genetic advancements in yield 
potential, disease resistance, abiotic stress adaption, and improved agronomic meth-
ods. The balance between the growing demand from a growing human population 
and the desire for wheat-based foods due to rising living standards and the loss of 
agricultural land due to urbanization, water resource scarcity, climate variability, 
and discussions about genetically modified food crops will determine whether 
wheat productivity can be further increased. However, in order to meet the world-
wide concerns of food security, wheat yield needs to be raised. Research and devel-
opment attempts to produce more with less must include reclaiming achievable 
yield and quality through better control of plant diseases.FHB has resurfaced as a 
major worldwide disease in recent decades, resulting in decreased grain quality and 
yield loss, which cost the northern great plains and central USA an estimated $2.7 
billion between 1998 and 2000. The production of oestrogenic zearalenone and 
trichothecene mycotoxin in infected host tissue is harmful to both people and ani-
mals, even though fungal infections alone can also reduce grain quality. According 
to Yu and Pedroso (2023), trichomecenes have been linked to persistent and lethal 
toxicoses in both people and animals.
9.7  Economic Implications for Farmers and Communities
Increased Crop Losses  As temperatures rise and precipitation patterns change, 
the prevalence and intensity of plant diseases are expected to grow, leading to more 
significant crop losses. This reduction in crop yields directly affects the livelihoods 
of farmers. The World Bank has reported that climate change could result in a 10% 
decline in agricultural productivity globally by 2050 due to an increase in plant 
diseases, such as fungal infections and blight (World Bank, 2020)..
R. Khalid et al.


---

201
9.7.1  Rising Expenses for Disease Control
Rising Expenses for Disease Control: Farmers might have to allocate more funds 
towards chemical treatments, pest management, and seeds that are resistant to dis-
eases to safeguard their crops. These heightened costs for agricultural inputs can put 
a financial strain on farmers, particularly in areas where they already encounter dif-
ficulties like limited access to resources and credit. Research by the International 
Food Policy Research Institute (IFPRI) indicates that the economic impact of plant 
diseases, such as those affecting coffee in Latin America and wheat in Asia, could 
drive smallholder farmers further into poverty.
9.8  Heightened Vulnerability of Rural Areas
The economic repercussions of plant diseases go beyond individual farmers, impact-
ing entire communities. When crops are lost to diseases, rural areas experience 
higher unemployment, decreased income, and increased migration to cities. 
According to the FAO (Food and Agriculture Organization), these changes can 
weaken the resilience of rural communities, destabilize social structures, and ele-
vate poverty levels in regions already susceptible to economic instability (Woodhill 
et al., 2022).
9.9  Disruptions in Markets and Global Supply Chains
Climate-related plant diseases can also interfere with food supply chains, influenc-
ing international markets and food prices. For example, the spread of wheat blast in 
South America could not only diminish local crop yields but also have cascading 
effects on global wheat markets. The economic outcomes of such disruptions 
include greater volatility in food prices, with consumers in both developing and 
developed nations facing higher food costs (Ben Hassen & El Bilali, 2022).
Long-term Economic Risks  In addition to the immediate economic implications, 
there are long-term risks. Over time, persistent climate change impacts on agricul-
ture could push smallholder farmers out of business, leading to the consolidation of 
farmland under larger, wealthier agribusinesses. This shift could exacerbate rural 
inequality and reduce the number of farmers in the industry, leading to a loss of 
­traditional farming knowledge and cultural practices, further destabilizing rural 
economies.
9  Impact of Climate Change on Plant Pathogens, Disease and Food Security


---

202
9.10  Future Research Directions and Knowledge Gaps
Pathogen dynamics and evolution are not an exception to the general lack of knowl-
edge in all fields of study on plant diseases and climate change. Most of the limited 
experimental research on how temperature or atmospheric composition affects host-­
pathogen interactions has overlooked interactions at the canopy level, host-­pathogen 
adaptability, or host-pathogen evolution. Modeling studies have and will continue to 
provide insights into possible implications of climate change, mostly on the shifting 
geographic distribution of diseases, due to the paucity of data. Understanding the 
mechanisms underlying host-pathogen interactions, providing answers to particular 
queries, and testing hypotheses to improve agricultural adaptation to climate change 
all depend on experimental methods. Modeling studies provide an alternative view-
point in situations when extrapolating data from experimental investigations is chal-
lenging due to their capacity to manage a vast number of interacting host, pathogen, 
and environmental/climatic variables. The dynamics and development of plant 
pathogens are no exception to the necessity for a concerted and ongoing research 
effort employing both strategies to close the knowledge gap in all areas of plant 
pathology research coping with a changing climate.(Bhattacharjee et al., 2025).
9.11  Development of Predictive Models 
for Disease Outbreaks
The burgeoning field of data analytics has emerged as a pivotal force in the realm of 
public health, particularly in the context of predicting and mitigating disease 
outbreaks(Esmaeilzadeh & Aygün, 2025).
9.11.1  Models for Disease Outbreak Prediction
A wide range of models spanning statistical, machine learning, and epidemiological 
approaches are used to predict disease outbreaks. When it comes to the difficult 
challenge of forecasting and understanding the behavior of infectious illnesses, 
many model types provide unique benefits and capabilities. Time-series analysis is 
still a good way to anticipate disease outbreaks, especially when it comes to track-
ing and predicting how infectious illnesses will evolve over time. By identifying 
temporal patterns in previous data, this method makes it possible to model disease 
trends and forecast future outbreaks by drawing on historical data. Understanding 
the relationships between different conditions and the occurrence of disease out-
breaks requires the use of regression models.
These models provide important insights into the variables affecting the dynam-
ics of infectious diseases by identifying important variables and assessing their 
R. Khalid et al.


---

203
effects using regression analysis (Kraemer et al., 2025). A probabilistic framework 
for forecasting disease outbreaks is offered by Bayesian modeling, which repeat-
edly updates forecasts by fusing past knowledge with observed data. Because it 
enables the incorporation of new knowledge as it becomes available, this approach 
is especially helpful in circumstances where uncertainty is inherent.
In order to forecast disease outbreaks, supervised learning methods like Support 
Vector Machines, Random Forests, and Neural Networks have grown in signifi-
cance. By discovering patterns and connections in labeled datasets, these models are 
able to make precise predictions based on both historical and current data. By iden-
tifying the best hyperplanes to divide the data into distinct classes, support vector 
machines are excellent at classifying and forecasting disease outbreaks.
SVM is a useful technique for disease prediction because of its capacity to man-
age both linear and non-linear correlations (Baradaran, 2025). Several decision 
trees are used in Random Forests, an ensemble learning technique, to increase pre-
diction accuracy. Random Forests work effectively with complicated and noisy 
information by combining the outputs of different trees, which makes them ideal for 
forecasting disease outbreaks. Inspired by the structure of the human brain, neural 
networks show exceptional ability to identify intricate patterns in data (Adegoke 
et  al., 2024). Finding hidden patterns and correlations in data without specified 
labels is made easier with the help of unsupervised learning techniques like associa-
tion rule mining and clustering algorithms. These methods aid in the discovery of 
fresh ideas that conventional analysis could miss. By combining related data sets, 
clustering algorithms make it easier to spot unique patterns and trends. Subgroups 
within populations can be identified using methods like K-means clustering and 
hierarchical clustering, which can yield important data for focused intervention tac-
tics. Finding correlations and relationships between various variables in datasets is 
accomplished through association rule mining. This method provides information 
about co-occurring elements that could lead to the emergence of disease outbreaks 
by identifying recurring patterns (Leal Filho et al., 2025).
9.12  Conclusion
Climate change has emerged as a critical challenge for global agriculture, pro-
foundly impacting plant health, disease occurrence, and food security. The continu-
ous changes in temperature, precipitation patterns, humidity, and extreme weather 
events are not only shifting the geographic distribution and life cycles of plant 
pathogens but also increasing their virulence and adaptability. These alterations 
threaten crop yields, reduce harvest quality, and elevate post-harvest losses, espe-
cially in regions with limited resources and infrastructure. A significant outcome of 
climate change is the increased emergence and re-emergence of plant diseases. 
Pathogens are rapidly evolving, developing new strains that can bypass existing 
plant resistance mechanisms. The expansion of international trade, human mobility, 
and monoculture practices has further hastened the spread of these diseases across 
9  Impact of Climate Change on Plant Pathogens, Disease and Food Security


---

204
continents. As a result, new diseases like wheat blast and tomato brown rugose virus 
have become major threats, while older diseases such as Fusarium head blight and 
banana wilt have resurfaced with greater intensity. These pathogens not only reduce 
yields but often produce toxins that pose risks to human and livestock health, exac-
erbating food insecurity. Environmental stressors induced by climate change, such 
as rising temperatures and altered humidity, directly influence host-pathogen inter-
actions. High temperatures frequently increase the infection rates of many fungal 
and bacterial pathogens while simultaneously weakening plant defense mecha-
nisms. Changes in precipitation patterns affect soil and plant surface moisture lev-
els, creating favorable conditions for pathogens like Phytophthora, Pythium, and 
Fusarium. Humidity impacts dew formation and pathogen survival, while extreme 
weather events such as hail, storms, and droughts damage plant tissues, making 
them more susceptible to infection.
Furthermore, climate stress disrupts the ecological equilibrium of soil microbi-
omes. Conditions such as warming and drought often lead to a decrease in the diver-
sity of beneficial soil microorganisms, giving pathogenic organisms an upper hand. 
This disruption further weakens the natural resilience of agroecosystems, making 
crops more susceptible to disease outbreaks. The agricultural repercussions of 
climate-­induced plant diseases extend beyond biological and ecological aspects, 
having significant economic and social impacts as well. Farmers, particularly small-
holders, suffer the most from increased crop losses, higher disease management 
costs, and reduced market access due to declining quality. Rural communities expe-
rience falling incomes, rising food prices, and heightened vulnerability to poverty. 
Over time, these issues may lead to farmland consolidation under corporate control 
and the loss of traditional agricultural knowledge, threatening rural sustainability. 
To tackle these escalating challenges, integrated and forward-thinking strategies are 
crucial. Integrated Plant Health Management (IPHM) provides a sustainable solu-
tion by merging technological innovation, biological control, and minimal chemical 
input reliance. Advances in molecular biology, bioinformatics, remote sensing, and 
nano-biotechnology offer new possibilities for precise disease diagnosis and man-
agement. Predictive modeling using artificial intelligence and machine learning can 
deliver early warnings of disease outbreaks, enabling timely interventions. However, 
current research is limited, particularly concerning the evolutionary adaptation of 
pathogens in field conditions and the interactions between climate variables and 
plant-pathogen dynamics. There is an urgent need for interdisciplinary and collab-
orative research that bridges the gaps between plant pathology, climate science, 
agronomy, and socioeconomics. A deeper understanding of tolerance mechanisms 
in host plants and the development of climate-resilient crop varieties should be pri-
oritized in both research and policy agendas. In summary, addressing the growing 
threat of climate-induced plant diseases requires a comprehensive, systems-based 
approach. Informed policymaking, improved farmer capacity, investment in cre-
ative research, and adaptive plant health techniques will all be necessary to 
strengthen global food systems in the face of climate change. Only through coordi-
nated global efforts can agriculture become resilient enough to feed a growing pop-
ulation while preserving environmental sustainability.
R. Khalid et al.


---

205
References
Adegoke, B. O., Odugbose, T., & Adeyemi, C. (2024). Data analytics for predicting disease out-
breaks: A review of models and tools. International journal of life science research updates 
[online], 2(2), 1–9.
Ahmad, H. I., et al. (2022). Immune tolerance vs. immune resistance: The interaction between host 
and pathogens in infectious diseases. Frontiers in Veterinary Science, 9, 827407.
Ahsan, S. M., et al. (2024). Plant–Entomopathogenic fungi interaction: Recent progress and future 
prospects on endophytism-mediated growth promotion and biocontrol. Plants, 13(10), 1420.
Akintunde, J.  K., & Adegoke, A.  M. (2023). Ectoparasites host resistance and tolerance. In 
A. P. Mishra & M. Nigam (Eds.), Parasitic infections (1st ed., pp. 124–140). Wiley. https://doi.
org/10.1002/9781119878063.ch6
Arif, A. (2024). The role of greenhouse gases, aerosols, and deforestation in climate change: A 
multidisciplinary assessment of the interaction mechanisms between human activity and the 
environment. International Journal of Medical Informatics, 2(2), 01–14.
Bahadur, A., & Srivastava, J.  N. (2022). Integrated management of citrus canker disease 
(Xanthomonas axonopodis pv. citri). In Diseases of horticultural crops: Diagnosis and man-
agement (pp. 169–183). Apple Academic Press. Available at: https://api.taylorfrancis.com/con-
tent/chapters/edit/download?identifierName=doi&identifierValue=10.1201/9781003160397-­9
&type=chapterpdf. Accessed 23 April 2025
Baradaran, A.  H. (2025). Predictive maintenance of electric motors using supervised learning 
models: A comparative analysis. arXiv. https://doi.org/10.48550/arXiv.2504.03670
Ben Hassen, T., & El Bilali, H. (2022). Impacts of the Russia-Ukraine war on global food security: 
Towards more sustainable and resilient food systems? Foods, 11(15), 2301.
Beyer, M., Marozsak, B., Dam, D., Parisot, O., Pallez-Barthel, M., Hoffmann, L., 2022. Enhancing 
septoria leaf blotch forecasts in winter wheat II: model architecture and validation results. 
J. Plant Dis. Prot. 129, 45–51. https://doi.org/10.1007/s41348-021-00554-8
Beysens, D. (2022). Dew. Encyclopédie de l’Environnement [en ligne] [Preprint]. Available at: 
https://hal.science/hal-­03970777/. Accessed: 23 April 2025.
Bhagat, R., et al. (2024). The integrated farming system is an environmentally friendly and cost-­
effective approach to the sustainability of Agri-food systems in the modern era of the changing 
climate: A comprehensive review. Food and Energy Security, 13(1), e534.
Bhattacharjee, A., Chatterjee, D., & Sengupta, T. (2025). Biofilms and their increasing trend in 
AMR patterns in integrated farming. In Biofilm associated livestock diseases and their man-
agement (p. 393).
Biella, R., Hoffmann, R., Upadhyay, H. (2022). Climate, agriculture, and migration: exploring 
the vulnerability and outmigration nexus in the Indian Himalayan Region. Mt. Res. Dev. 
42, R9–R21.
Blasco-Lavilla, N., et al. (2024). Infection by Crithidia bombi increases relative abundance of 
Lactobacillus spp. in the gut of Bombus terrestris. Molecular Ecology, 33(17), e17478.
Buckingham, L. J., & Ashby, B. (2022). Coevolutionary theory of hosts and parasites. Journal of 
Evolutionary Biology, 35(2), 205–224.
Caruso, A. G., et al. (2022). Tomato brown rugose fruit virus: A pathogen that is changing the 
tomato production worldwide. Annals of Applied Biology, 181(3), 258–274. https://doi.
org/10.1111/aab.12788
Chakraborty, S., & Newton, A. C. (2011). Climate change, plant diseases and food security: An 
overview. Plant Pathology, 60(1), 2–14. https://doi.org/10.1111/j.1365-­3059.2010.02411.x
Charaya, M. U., Upadhyay, A., Bhati, H. P., Kumar, A. (2021). Plant disease forecasting: Past 
practices to emerging technologies. Plant Dis. Manag. Strateg. 1–30.
Chen, W., Modi, D., Picot, A. (2023). Soil and phytomicrobiome for plant disease suppression and 
management under climate change: A review. Plants 12, 2736.
Copeland, C. A., et al. (2023). A review of Dutch elm disease and new prospects for Ulmus ameri-
cana in the urban environment. Arboricultural Journal, 45(1), 3–29. https://doi.org/10.108
0/03071375.2022.2082177
9  Impact of Climate Change on Plant Pathogens, Disease and Food Security


---

206
Costa, D., et al. (2023). Impact of climate change on catchment nutrient dynamics: Insights from 
around the world. Environmental Reviews, 31(1), 4–25. https://doi.org/10.1139/er-­2021-­0109
Daszkiewicz, T. (2022). Food production in the context of global developmental challenges. 
Agriculture 12, 832.
Deehan, M., Renta, I., Yaary, S., Fillingham, J., Sarkar, S., Matlock, G., Newcomb, L., Bayler, E., 
Ghirardelli, J., Grasso, M. (2024). 2023 NOAA Science Report.
Deitz, K., Smith, M., & Eickwort, J. (2024). Field guide to diseases on Florida trees. eBookIt. 
com. Available at: https://books.google.com/books?hl=en&lr=&id=9Eo7EQAAQBAJ&oi=fn
d&pg=PT2&dq=For+instance,+storms+can+inflict+physical+wounds+on+host+plants,+serv
ing+as+entry+points+for+pathogens+like+fire+blight+and+crown+gall+&ots=Vl7dxEYPA8
&sig=lue-­eUEbpcSNq7Gbz00TDOXZKpI. Accessed: 23 April 2025
Devi, P.I., Manjula, M., Bhavani, R.V.  (2022). Agrochemicals, Environment, and Human 
Health. Annu. Rev. Environ. Resour. 47, 399–421. https://doi.org/10.1146/annurev-environ- 
120920-111015
Dixit, R., Kumari, M. (2023). Microbial metabolites in plant disease management, in: Microbial 
Biomolecules. Elsevier, pp. 159–179.
Dogbe, W., & Revoredo-Giha, C. (2022). Current and potential market opportunities for hemp-
seed and fibre in Scotland.
Ehlers, J., Hartke, T. R., Janotta, N., Mawan, A., Nazarreta, R., Desriana, R., Hidayat, P., Buchori, 
D., Scheu, S., Pollierer, M. M., Drescher, J. (2024). Trophic Change and Community Decline 
in Acrobat Ants After Rainforest Conversion to Cash Crops. Ecol. Evol. 14, e70694. https://
doi.org/10.1002/ece3.70694
El Amrani, B. (2023). Exploring the importance of root architecture plasticity in plant adap-
tation to environmental constraints. Plant Species Biology, 38(5), 234–244. https://doi.
org/10.1111/1442-­1984.12410
Erayya, Sarkhel, S., Managanvi, K., Kumar, S., Alipatra, A. (2023). Emerging Diseases of Vegetables 
Due to Changing Climate, in: Solankey, S.S., Kumari, M. (Eds.), Advances in Research on 
Vegetable Production Under a Changing Climate Vol. 2, Advances in Olericulture. Springer 
International Publishing, Cham, pp. 323–340. https://doi.org/10.1007/978-3-031-20840-9_15
Esmaeilzadeh, S., & Aygün, M. (2025). Hemşirelik Eğitiminde Kaçış Odalarının Rolü: Yenilikçi 
Öğrenme Ortamları ve Uygulama Becerilerinin Geliştirilmesi. In Sağlık Bilimlerinde Yükselen 
Trend: Oyunlaştırma (p. 1).
Faranda, D., Bourdin, S., Ginesta, M., Krouma, M., Messori, G., Noyelle, R., Pons, F., Yiou, 
P. (2022). A climate-change attribution retrospective of some impactful weather extremes of 
2021. Weather Clim. Dyn. Discuss. 2022, 1–37.
Feldman, A. F., et al. (2024). Plant responses to changing rainfall frequency and intensity. Nature 
Reviews Earth & Environment, 5(4), 276–294.
Gullino, M.L., Albajes, R., Al-Jboory, I., Angelotti, F., Chakraborty, S., Garrett, K.A., Hurley, B.P., 
Juroszek, P., Lopian, R., Makkouk, K. (2022). Climate change and pathways used by pests as 
challenges to plant health in agriculture and forestry. Sustainability 14, 12421.
Hashmiu, I., Agbenyega, O., & Dawoe, E. (2022). Cash crops and food security: Evidence from 
smallholder cocoa and cashew farmers in Ghana. Agriculture & Food Security, 11(1), 12. 
https://doi.org/10.1186/s40066-­022-­00355-­8
Hulse, S. V., et al. (2023). Specific resistance prevents the evolution of general resistance and 
facilitates disease emergence. Journal of Evolutionary Biology, 36(5), 753–763.
Hussain, S. (2024). Advancing plant health management: Challenges, strategies, and implications 
for global agriculture. International Journal of Agriculture and Sustainable Development, 
6(2), 73–89.
Jeger, M.J. (2022). The impact of climate change on disease in wild plant populations and com-
munities. Plant Pathol. 71, 111–130. https://doi.org/10.1111/ppa.13434
Jeger, M. J. (2023). Tolerance of plant virus disease: Its genetic, physiological, and epidemiologi-
cal significance. Food and Energy Security, 12(6), e440.
R. Khalid et al.


---

207
Khatri, P., et al. (2024). Understanding the intertwined nature of rising multiple risks in mod-
ern agriculture and food system. Environment, Development and Sustainability, 26(9), 
24107–24150.
Kabir, M., Habiba, U.E., Khan, W., Shah, A., Rahim, S., De los Rios-Escalante, P.R., Farooqi, 
Z.-U.-R., Ali, L., Shafiq, M. (2023). Climate change due to increasing concentration of carbon 
dioxide and its impacts on environment in 21st century; a mini review. J. King Saud Univ.-Sci. 
35, 102693.
Kraemer, M. U., et al. (2025). Artificial intelligence for modelling infectious disease epidemics. 
Nature, 638(8051), 623–635.
Krishna, K.  R. (2024). Microbiology of the agricultural sky. CRC Press. Available at: https://
books.google.com/books?hl=en&lr=&id=6RIaEQAAQBAJ&oi=fnd&pg=PA1946&dq=Fun
gi+that+produce+spores+on+aerial+parts+of+plants+such+as+leaves+or+flowers+can+be+
easily+dispersed+by+wind+over+a+wide+range+of+distances.+Examples+include+PM+a
nd+rust+fungi+that+infect+cereal&ots=Sg7Extkgmt&sig=4yi4ZjPiQJI0SqOQO6VqbAWq
WBU. Accessed: 23 April 2025
Kumar, D., & Mukhopadhyay, R. (2025). Climate change and plant pathogens: Understanding 
dynamics, risks and mitigation strategies. Plant Pathology, 74(1), 59–68. https://doi.
org/10.1111/ppa.14033
Kundlas, K., Kumawat, S. (2024). The impact of climate change on plant diseases. Compr. Insights 
Environ. Sci. 293.
Lahlali, R., et al. (2024). Effects of climate change on plant pathogens and host-pathogen interac-
tions. Crop and Environment, 3(3), 159–170. https://doi.org/10.1016/j.crope.2024.05.003
Lamichhane, S. (2023). Default Risk and Transition Dynamics with Carbon Shocks. International 
Monetary Fund.
Lawrence, D., Coe, M., Walker, W., Verchot, L., Vandecar, K. (2022). The unseen effects of defor-
estation: biophysical effects on climate. Front. For. Glob. Change 5, 756115.
Leal Filho, W., et al. (2025). The role of climatic changes in the emergence and re-emergence of 
infectious diseases: Bibliometric analysis and literature-supported studies on zoonoses. One 
Health Outlook, 7(1), 12. https://doi.org/10.1186/s42522-­024-­00127-­3
Lee, H., Calvin, K., Dasgupta, D., Krinner, G., Mukherji, A., Thorne, P., Trisos, C., Romero, J., 
Aldunce, P., Barret, K. (2023). IPCC, 2023: Climate change 2023: Synthesis report, summary 
for policymakers. Contribution of working groups i, II and III to the sixth assessment report 
of the intergovernmental panel on climate change [core writing team, h. Lee and j. Romero 
(eds.)]. IPCC, geneva, Switzerland.
Lim, J. A., Yaacob, J. S., Mohd Rasli, S. R. A., Eyahmalay, J. E., El Enshasy, H. A., Zakaria, 
M. R. S. (2023). Mitigating the repercussions of climate change on diseases affecting important 
crop commodities in Southeast Asia, for food security and environmental sustainability—A 
review. Front. Sustain. Food Syst. 6, 1030540.
Mageroy, M. H., et al. (2023). Conifer defences against pathogens and pests — Mechanisms, 
breeding, and management. Current Forestry Reports, 9(6), 429–443. https://doi.org/10.1007/
s40725-­023-­00201-­5
Martínez‐Arias, C., Witzell, J., Solla, A., Martin, J.A., Rodríguez‐Calcerrada, J. (2022). Beneficial 
and pathogenic plant‐microbe interactions during flooding stress. Plant Cell Environ. 45, 
2875–2897. https://doi.org/10.1111/pce.14403
Mathur, M., et al. (2023). Climate change’s impact on mycotoxin production in food and feed. 
In Mycotoxins in food and feed (pp.  361–428). CRC Press. Available at: https://www.
taylorfrancis.com/chapters/edit/10.1201/9781003242208-­14/climate-­change-­impact-­
mycotoxin-­production-­food-­feed-­monika-­mathur-­raveena-­kargwal-­raman-­selvakumar-­
dipendra-­kumar-­mahato-­madhu-­kamle-­pradeep-­kumar. Accessed: 24 April 2025
Maurya, M.K., Yadav, V.K., Singh, S.P., Jatoth, R., Singh, H.K., Singh, D. (2022). Impact of cli-
mate change on diseases of crops and their management—A review. J Agric Sci Technol B 
12, 1–15.
9  Impact of Climate Change on Plant Pathogens, Disease and Food Security


---

208
Moradinezhad, F., Ranjbar, A. (2023). Advances in postharvest diseases management of fruits and 
vegetables: A review. Horticulturae 9, 1099.
Nandi, D., et al. (2022). Role of trichomes in plant defence-A crop specific review. Crop Research, 
57(5and6), 460–475.
Organization, W.H., Fund, U.N.C. (2020). Levels and trends in child malnutrition: key findings of 
the 2020 edition. UNICEF/WHO/World Bank Group joint child malnutrition estimates. World 
Health Organization.
Paplauskas, S. (2024). Predicting epidemic size and disease evolution in response to environ-
mental change. Available at: https://www.storre.stir.ac.uk/handle/1893/36402. Accessed: 23 
April 2025.
Parrish, R.  C. (2024). Investigations into relationships between climate, crop production and 
migration in Malawi (PhD Thesis). Brunel University London. Available at: https://bura.bru-
nel.ac.uk/handle/2438/29662. Accessed: 25 April 2025.
Pauw, K., Thurlow, J. (2022). from country-level analyses. 2YEARS 22.
Pethybridge, S. J., et al. (2024). Nighttime applications of germicidal UV light to suppress cer-
cospora leaf spot in table beet. Plant Disease, 108(8), 2518–2529. https://doi.org/10.1094/
PDIS-­12-­23-­2715-­RE
Porras, R., Miguel-Rojas, C., Lorite, I. J., Perez-de-Luque, A., Sillero, J. C. (2023). Characteriza­
tion of durum wheat resistance against leaf rust under climate change conditions of increasing 
temperature and [CO2]. Sci. Rep. 13, 22001.
Priya, R. S., et al. (2024). Effects of climate change on plant diseases. In K. A. Abd-Elsalam 
& S.  M. Abdel-Momen (Eds.), Plant quarantine challenges under climate change anxiety 
(pp. 183–225). Springer. https://doi.org/10.1007/978-­3-­031-­56011-­8_7
Raza, M. M., & Bebber, D. P. (2022). Climate change and plant pathogens. Current Opinion in 
Microbiology, 70, 102233.
Richard, B., Qi, A., & Fitt, B. D. L. (2022). Control of crop diseases through Integrated Crop 
Management to deliver climate-smart farming systems for low- and high-input crop produc-
tion. Plant Pathology, 71(1), 187–206. https://doi.org/10.1111/ppa.13493
Rivero, R.M., Mittler, R., Blumwald, E., Zandalinas, S.I. (2022). Developing climate‐resilient 
crops: improving plant tolerance to stress combination. Plant J. 109, 373–389. ­https://doi.
org/10.1111/tpj.15483
Roussin-Léveillée, C. et al. (2024).The plant disease triangle facing climate change: a molecu-
lar perspective. Trends in Plant Science [Preprint]. Available at: https://www.cell.com/trends/
plant-­science/abstract/S1360-­1385(24)00060-­8. Accessed: 23 April 2025.
Salazar-Hamm, P., & Torres-Cruz, T. J. (2024). The impact of climate change on human fungal 
pathogen distribution and disease incidence. Current Clinical Microbiology Reports, 11(3), 
140–152. https://doi.org/10.1007/s40588-­024-­00224-­x
Singh, C., et  al. (2025). Molecular basis of the evolution of pathogens under chang-
ing climate conditions. In Climate change and biotic factors (pp.  143–180). 
Apple 
Academic 
Press. 
Available 
at: 
https://www.taylorfrancis.com/chapters/
edit/10.1201/9781003568704-­6/molecular-­basis-­evolution-­pathogens-­changing-­
climate-­conditions-­chander-­singh-­supriya-­pandey-­umara-­rahmani-­manisha-­chaudhary-­
aman-­chauhan-­anshuman-­semwal-­sumit-­rai-­ramkumar-­varsha-­mishra-­vishal-­dinkar- 
ashish-­kumar-­singh. Accessed: 23 April 2025
Singh, P. (2023). Trade-offs between host defense mechanisms: Impacts on evolutionary and 
coevolutionary dynamics of host-parasite interactions (phd). University of Sheffield. Available 
at: https://etheses.whiterose.ac.uk/id/eprint/33140/. Accessed: 26 January 2025.
Singh, S.  K., et  al. (2023). Wheat. In Trajectory of 75 years of Indian agriculture after 
independence 
(pp. 
137–162). 
Springer. 
Available 
at: 
https://link.springer.com/
chapter/10.1007/978-­981-­19-­7997-­2_7. Accessed: 24 April 2025
Subedi, B., Poudel, A., & Aryal, S. (2023). The impact of climate change on insect pest biology 
and ecology: Implications for pest management strategies, crop production, and food security. 
Journal of Agriculture and Food Research, 14, 100733.
R. Khalid et al.


---

209
Tanner, F., et al. (2022). Sensor-based phenotyping of above-ground plant-pathogen interactions. 
Plant Methods, 18(1), 35. https://doi.org/10.1186/s13007-­022-­00853-­7
Tiwari, I. (2024). Climate change and its impact on plant diseases and pests in India. Available 
at: https://www.researchgate.net/profile/Ishan-­Tiwari-­7/publication/381963126_CLIMATE_
CHANGE_AND_ITS_IMPACT_ON_PLANT_DISEASES_AND_PESTS_IN_INDIA/
links/668642830a25e27fbc2420f1/CLIMATE-­CHANGE-­AND-­ITS-­IMPACT-­ON-­PLANT-­
DISEASES-­AND-­PESTS-­IN-­INDIA.pdf. Accessed: 23 April 2025.
Walsman, J. C., et al. (2023). “Resistance is futile”: Weaker selection for resistance by abundant 
parasites increases prevalence and depresses host density. The American Naturalist, 201(6), 
864–879.
Woodhill, J., et al. (2022). Food systems and rural wellbeing: Challenges and opportunities. Food 
Security, 14(5), 1099–1121. https://doi.org/10.1007/s12571-­021-­01217-­0
Yadav, N., & Upadhyay, R. K. (2023). Global effect of climate change on seasonal cycles, vec-
tor population and rising challenges of communicable diseases: Aa review. Journal of 
Atmospheric Science Research, 6(1) Available at: https://www.researchgate.net/profile/
Ravi-­Upadhyay/publication/367167860_Global_Effect_of_Climate_Change_on_Seasonal_
Cycles_Vector_Population_and_Rising_Challenges_of_Communi-­cable_Diseases_A/
links/63c524666fe15d6a57238845/Global-­Effect-­of-­Climate-­Change-­on-­Seasonal-­Cycles-­
Vector-­Population-­and-­Rising-­Challenges-­of-­Communi-­cable-­Diseases-­A.pdf. Accessed: 23 
April 2025.
Yu, J., & Pedroso, I. R. (2023). Mycotoxins in cereal-based products and their impacts on the 
health of humans, livestock animals and pets. Toxins, 15(8), 480.
Zeng, T., et al. (2022). The intestinal immune defense system in insects. International Journal of 
Molecular Sciences, 23(23), 15132.
Zhang, J., et al. (2022). Ascorbate peroxidase 1 confers resistance to southern corn leaf blight 
in maize. Journal of Integrative Plant Biology, 64(6), 1196–1211. https://doi.org/10.1111/
jipb.13254
Zhao, W., et al. (2022). Research progress on the relationship between leaf senescence and qual-
ity, yield and stress resistance in horticultural plants. Frontiers in Plant Science, 13, 1044500.
9  Impact of Climate Change on Plant Pathogens, Disease and Food Security
