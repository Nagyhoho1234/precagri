# Model for land use decisions based on analysis of yield and soil property maps and remote sensing

*Source: Precision Agriculture (Stafford & Werner), pages 746-751*

Model for land use decisions based on analysis of yield and soil
property maps and remote sensing
M.T.F. Wong and G. Lyle
CSIRO Land and Water, Floreat, Western Australia, WA 6014, Australia
mike.wong@csiro.au
Abstract
About 50% of the Western Australia wheatbelt must be reassigned to perennial land use in order
to increase water use and arrest salinity. We used the Weight-of-Evidence model to identify areas
for perennial vegetation. The independent layers of evidence included gross margins, drainage
values, soil properties, remotely sensed biomass and proximally sensed gamma-ray emission and
soil electrical conductivity. Our case study at Three Springs showed that significant areas
consistently operate at a loss due to zones of infertile, sandy leaky soils. These areas show up
clearly in gamma ray and electrical conductivity maps. They are the most readily acceptable by
growers for reassigning land use.
Keywords: Dempster-Shafer, fuzzy sets, Weight-of-Evidence model, land-suitability, maps
Introduction
The recent history of yield mapping in Western Australia since 1996 reveals that wheat yield
typically varies spatially between 0.4 to 4.0 t/ha within fields of about 100 ha. Some areas within
the fields were consistently operating at a loss over the period of study. This variability occurs in
a farming system characterised by the replacement of perennial native vegetation with annual
winter crops. Inadequate water use by annual crops compared with the native vegetation is
responsible for rising saline ground water table. Water balance modelling suggests that about 50%
of the wheatbelt must be reassigned to an alternative perennial land use in order to have a useful
impact on water use and salinity (Pracillo et al., 2003). The scale of this land use change is massive
and is faced with apprehension from farmers fearful of possible loss of income and with
uncertainty about where to start. Our aim is to work with farmers, state agencies and other
stakeholders to access vast amounts of spatial information and to develop a sound and transparent
decision-making process for land use change that is economically and environmentally beneficial
and socially acceptable. It is anticipated that the decision support system will allow farmers to
determine land suitability for cropping and for alternative perennial vegetation and to determine
where to start the land use change to maximise these triple bottom lines.
Materials and methods
The case study was carried out with farmer Rex Heal on his 2000 ha property at Three Springs,
Western Australia. The long-term seasonal (April to November) rain on his farm is 400mm. The
field (H10) chosen for this work is about 70 ha and had a wheat-lupin-wheat rotation since 1998
when yield monitoring commenced. The year 2000 was the driest year (162 mm) and 1998 received
near to the long-term seasonal average rainfall for the region. Spatially variable yield was measured
on each occasion with a calibrated AgLeader yield monitor and was pre-processed to remove spikes
and converted to yield maps. Soil was sampled in the field, analysed and maps of potassium,
organic carbon content and nitrate release were made using ArcView. A remotely sensed
Normalized Difference Vegetation Index (NDVI) image for mid-August 2000 and a soil-type
Precision Agriculture
745


---

classification map were also available for the paddock. Proximal sensing was used to map soil
electrical conductivity and gamma-emission from 40K. The soil type map was used to estimate deep
drainage based on a pedotransfer function developed using the DSSAT model (Zhang and Wong,
2003).
We used the Dempster-Shafer Weight-of-Evidence model to determine land suitability for
cropping and perennial vegetation based on independent lines of spatial evidence (Caselton and
Luo, 1992). The Weight-of-Evidence model is a further development of the Bayesian probability
theory. It allows the use of all the evidence that we have to test the hypothesis of land suitability
for cropping or perennial vegetation. It allows for ignorance in the decision making process and
enables the use of expert knowledge where formal quantitative relationships between cause and
effect are not fully understood. Sound decision can be made based on best available knowledge
when we cannot afford to wait until we have a complete understanding of causal factors inducing
within paddock variability. The spatial layers of evidence used to assess suitability for cropping
included:
1. Financial performance measured by gross margin analysis for 1998 to 2000.
2. Environmental performance based on estimates of deep drainage and salinity risk.
3. Crop biomass measured by NDVI.
4. Soil exchangeable potassium as a measure of clay content and hence better water holding
properties, crop growth and inherent fertility in WA.
5. Gamma ray emission from potassium: a cheaper remote or proximal sensing technique for
measuring soil potassium.
6. Soil organic matter content: Another indicator of soil fertility.
7. Soil type maps: Some soil types for example, deep grey sands are inherently unproductive.
8. Soil electrical conductivity maps measured remotely by EM 38. This is correlated with crop
performance.
As the spatial pattern of yield variability varies from year to year and as there is no sharp distinction
between suitable and unsuitable cropping areas based on soil property maps and other spatial data,
the evidence layers were transformed to fuzzy sets. These fuzzy sets include expert knowledge and
hard data evidence to define the degree to which areas are suitable for cropping or perennial
vegetation. Although the concept of fuzzy sets is somewhat new in GIS, it is increasingly clear that
such sets are prevalent in land allocation decisions. Working with the farmer and with inputs from
colleagues, we decided for each line of evidence where our understanding lies about the
relationship between each of the lines of evidence and the hypothesis for cropping or perennial
vegetation. The Dempster-Shafer model overlays each of the basic probability assignments to
produce the map of degree of suitability for cropping
Results and discussion
Yield varied spatially and from year to year according to seasonal conditions, crop grown and the
match between the land capability and its use. In spite of these changes, consistently low and high
yielding areas occurred in the field (Figure 1). Gross margin maps derived from yield data showed
that the poor performing parts of the field were consistently operating at a loss each year
irrespective of the crop grown. This suggests that the farmer would benefit financially if these poor
performing areas were not cropped.
Management zone suitable for cropping based on yield and gross margins alone is shown in Figure
2 by targeting a third of the land for perennial vegetation. This figure was trimmed to remove areas
less than 2 ha, which are impractical to manage individually.
The question often asked is “can the poor areas be improved cost-effectively for cropping?” By
considering additional independent lines of evidence derived from different sources, we can
decrease the risk faced by the decision maker. Some of the poor performing areas may simply be
746
Precision Agriculture


---

Precision Agriculture
747
 
Figure 1. Grain yield (t/ha) at Rex Heal’s field H10 to show consistency and temporal variability
in yield in 1998-2000. Dark areas were the poorest performing.
 
 
Figure 2. Management zones derived from gross margins for 1998-2000. Dark areas have a
greater degree of unsuitability for cropping ranked between 0 (unsuitable) and 1 (suitable for
cropping).


---

suffering from a simple chemical limitation such as local soil acidification or nutrient deficiency
that can easily be ameliorated by cost effective treatments. Other zones such as areas of infertile
deep grey sands would be uneconomic to improve. Such areas would be best reassigned to
alternative use in perennial vegetation. Figure 3 shows the map of suitability for cropping based
on the layers of evidence already listed above.
The map of land suitability for cropping based on these lines of evidence is similar to that derived
from yield maps alone (Figure 2). This suggests that the low yielding areas were fundamentally
infertile and that it would not be practical to ameliorate these areas in a cost effective manner. The
areas identified as being of low suitability for cropping also had the highest drainage values and
therefore posed the greatest salinity threat to the environment. The spatial patterns of the land
suitability map were similar to maps of proximally sensed gamma radiometry from 40K and soil
electrical conductivity, which offer an inexpensive way of mapping the poor performing areas
(Figure 4).
Conclusion
The weight of evidence suggests that land use change could be achieved with beneficial effect on
both profits and the environment because the low yielding areas were also the most leaky due to
occurrences of low fertility coarse sandy soils that drained water readily. Those findings should
lessen the apprehension of farmers to adopt land use change more readily. The poor areas can be
748
Precision Agriculture
 
Figure 4. Soil electrical conductivity (EM38) and gamma ray emission from 40K.
                                 
 
Figure 3. Land use zones based on weight of evidence for suitability for cropping.Areas more
suitable for cropping have ranks closer to 1.


---

identified by gamma-radiometry due to lack of emission of 40K from clay minerals and by mapping
soil electrical conductivity using EM38. Further work is required in this case study to implement
the suggested land use change and to measure impact on profits, deep drainage and the
environment.
In this case study, the different lines of evidence for good and poor performing areas were coherent
and the potential cropping zones are identified with little ambiguity. A companion paper, reports
work on another farm where the balance of evidence is more complex since some of the lowest
yield were recorded where good to high yields were expected based on independent evidence.
Acknowledgement
We are grateful to the GRDC for co-funding this work as part of project CSO 205 and Mike Wong’s
participation at the 4th ECPA. We thank Rex Heal for his assistance on on-farm experiments and
for discussing this work.
References
Caselton, W. F and Luo, W. 1992. Decision making with imprecise probabilities: Dempster-Shafer theory and
application. Water Resources Research 28 3071-3083
Pracilio G., Asseng S., Cook S.E., Hodgson G., Wong M.T.F., Adams M.L. and Hatton T.J. 2003. Estimating
spatially variable deep drainage across a central eastern wheatbelt catchment, Western Australia.
Australian Journal of Agricultural Research, In press.
Zhang, H. and Wong M. T. F. 2003. Farm-scale nutrient balance for typical wheatbelt farms in Western
Australia. Agriculture Ecosystems and Environment, In press.
Precision Agriculture
749
