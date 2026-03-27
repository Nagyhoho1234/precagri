# Investigations on the use of airborne remote sensing for variable rate treatments of fungicides, growth regulators and N-fertilisation

*Source: Precision Agriculture (Stafford & Werner), pages 242-247*

Investigations on the use of airborne remote sensing for variable
rate treatments of fungicides, growth regulators and N-fertilisation
G.J. Grenzdörffer
Institute for Geodesy and Geoinformatics, Rostock University, J.-v.-Liebig Weg.6, 18059 Rostock,
Germany
goerres.grenzdoerffer@auf.uni-rostock.de
Abstract
Airborne remote sensing with a digital imaging system is well suited to determine the current
canopy situation. The vegetation index VARI provides information which is highly correlated to
the biomass and other parameters. This information may be incorporated into variable rate
treatments (VRT) of fungicides, growth regulators and N-fertilizers by an offline approach. In the
transformation of the remotely sensed data into an application map for a sprayer, certain technical
limitations have to be considered. Resampling the data onto a coarser grid reduces the variability
and thus the potential savings under certain circumstances. Two examples will be given. The
economics reveal the necessary savings to cover the additional costs of the approach.
Keywords: remote sensing, VRT, economic return
Introduction
Remotely sensed data may be used for variable rate treatments in two different ways: as a static base
information of soil properties or yield potential (= site (potential) map) and as dynamic
information of the canopy development, the soil water dynamics or the quality of recent crop
management decisions (= status map).
Remote sensing data for “dynamic” applications, e.g. fungicides, growth regulators or N-
fertilisation, contributes to provide current crop status information, e.g. biomass or nitrogen
content, which is of great importance for several treatments. Airborne or satellite remote sensing
is able to deliver current and large-scale crop status information. Due to the importance of the turn
around time (the time between image acquisition and delivery) and flexible image acquisition,
digital airborne sensors are the best option (Tyler et al, 2000).
To fulfil the special requirements of precision agriculture, a digital remote sensing system has been
developed by the author. The system is temporarily installed for a photo flight in a Cessna 172 with
a small ground viewing hole. The core of the image acquisition system is a high-resolution digital
colour camera. At an altitude of 2500 m - 3000 m, a ground resolution of 0.5 - 0.75 m is obtained.
With fully digital data flow and image processing procedures, it is possible to pre-process and
geocode the images within a few days. The transformation of remote sensing information for site-
specific treatments or for a combined utilization in a GIS requires exact and quick geocoding of
the imagery. For this reason, a GPS-attitude heading reference system (AHRS) was developed and
an automatic aerotriangulation without ground control points is applied to generate orthorectified
images (Grenzdörffer, 2002).
Materials and methods
With respect to crop development, information delivered by remote sensing imagery may be
quickly outdated. For applications such as fungicide treatments, relevant derivatives must therefore
be extensively automated and generated objectively. For these reasons, digital image analysis
Precision Agriculture
241


---

procedures such as the Visible Atmospherically Resistant Index (VARI) were tested successfully
for winter wheat and winter barley over two vegetation periods (2001/2002). This index relies only
on the spectral bands in the visible spectrum and is highly correlated to the vegetation fraction (=
crop density, biomass).
(1)
Stark et al. (2000) applied the index to field spectroscopic measurements of winter wheat and corn
in the USA. The index has not previously been applied with airborne remotely sensed data. On
aerial images, the VARI is rather sensitive toward colour deviations. The most typical colour
deviations are caused by atmospheric haze, which increases data values especially in the blue
channel due to Rayleigh scattering. This has to be taken into account during the radiometric
preprocessing procedures, in which a colour balancing of the three RGB-channels is undertaken.
Another specific issue with high-resolution airborne data are tramlines, which may cause over
illumination on to the neighbouring pixels and colour artefacts especially in the springtime. The
tramline effect becomes less problematical during the vegetation period, because the crops in the
centre and the border of the tramline cover more and more of the tramline. To reduce the tramline
effect and extreme values, two different approaches were tested. For the spring images, a filter was
designed to eliminate the tramlines. The filter utilizes the fact that the red reflection of bare soil
is generally larger than the reflection of the green light whereas, for vegetation, it is the other way
around. Prior to the calculation of the vegetation index, the spatial resolution of the image data is
degraded to 5 m to reduce the micro heterogeneity of the canopy response and to reduce the amount
of data for further VRT-maps. Late spring imagery with minimal tramline effects has been directly
resampled to 5 m ground resolution. Finally, early spring images reveal that the VARI is also
sensitive to illumination differences caused by a low sun angle.
The test fields of 16 - 180 ha were located at the Kassow farm in northeast Germany, a pilot farm
within the joint research project preagro. The fields have a large natural variability with respect
to soils and relief. The field surveys generally took place a few days after a flight. The individual
survey points were selected from the aerial images. During field surveys, several parameters were
determined to describe the canopy, such as the fresh biomass, the canopy height, the vegetation
fraction.
Figure 1 demonstrates that the VARI has a strong linear relationship with biomass throughout the
vegetation period. However, after canopy closure, the steepness of the regression line decreases.
The VARI has been tested successfully for winter wheat (data not shown here) as well as winter
barley. Due to the radiometric pre-processing of the image data after a flight with a spectrally
uncalibrated sensor, individual correlation between the vegetation index and the biomass have to
be determined for each flight.
The strategy of varying the amount of fungicides or growth regulators according to crop density
is based on four assumptions:
•
The amount of fungicide deposition should be equal on all plants.
•
The micro climatic conditions in areas with high crop densities favour fungal infections, (e.g.
mildew) and vice versa.
•
The economic risk of the application of insufficient fungicides is larger in areas with a high
crop density (= high yield) than in areas with low crop densities.
•
The ecological impact of the chemicals should be minimized.
Several studies have demonstrated that these assumptions are correct, e.g. Bjerre et al., 1999, but
attention has to be paid to the local situation and the general circumstances of the specific year.
Based upon the remote sensing data, the application map was generated in three steps:
242
Precision Agriculture
blue
red
green
red
green
VARI
−
+
−
=
  
 


---

1. Generation of a conceptual map: The geocoded imagery is either classified or separated into
a few classes based on a vegetation index. The minimum mapping unit is 0.3 - 1 ha.
2. Field survey: Based upon the conceptual map, the field is surveyed to assess crop density, crop
vigour, diseases etc. in typical areas; additionally any special features may also be investigated.
3. Application map: The application map is generated from the previous information. The relative
amount of agrochemical is then determined. The precise amount and the specific brand is
determined by conventional means by expert knowledge and/or decision support models and
based upon the situation at the time of spraying.
Potential savings of fertilizers and agrochemicals are strongly related to the sprayer technology
available. The more precisely the technology is able to react to the differences in the field, the
higher the savings. For VRT with a sprayer, the ability to adjust to a large range of flow rates and
to control different parts of the boom individually and the system response to flow rate changes
have direct impacts on the size of the minimum treatment unit and the number of classes. In order
to maintain a constant spray distribution pattern over the crop, conventional sprayers with
additional GPS-compatible controllers are only able to vary the flow rate by ± 20% of the optimum.
Newer, more expensive sprayers are able to vary the flow rate over a much higher range with a
simultaneous control of three or more nozzles, e.g. Harder (2001).
The minimum treatment area along the tramline is determined by the ability of the system to
respond to flow rate changes. The minimum treatment area across the tramline is determined by
the possibility of individual control of different parts of the boom or individual nozzles. My own
investigations with a conventional 18 m RAU sprayer at the Farm in Kassow showed a slow and
delayed increase or decrease of the liquid flow rate at the application rate set point, which calls for
a minimum number of treatment steps.
Results
To examine the impact of the grid cell size of the application map, three scenarios were developed:
1) a 5 x 5 m grid for individual control of certain sections of the sprayer boom. 2) a 18 x 18 m grid
for uniform treatment of the whole boom and, 3) a 36 x 36 m grid for an extra large sprayer. The
resampling was done with a nearest neighbour approach. In order to minimize flow rate changes
Precision Agriculture
243
R2 = 0.80
R2 = 0.77
R2 = 0.81
R2 = 0.86
-0.2
0
0.2
0.4
0.6
0.8
1
1.2
1.4
0
1000
2000
3000
4000
5000
6000
Biomass [g]
VARI
VARI 14.02.02
VARI 02.04.02
VARI 22.04.02
VARI 21.05.02
Figure 1.Vegetation index VARI vs. biomass, winter barley fields 109 and 110 in 2002.


---

for the sprayer, a 3 x 3 low pass filter was applied for each scenario. Four different treatment classes
were chosen (bare soil, low, medium and high biomass). See Figure 2 and Table 1 for the example
of field no. 111-2.
The smoothing process generally decreases the variability, thus differences are levelled out to the
average value and the number of patches decreases also. The overall savings remain nearly
constant, because the average remains the same. The effect of a site specific treatment however
decreases.
For the field 111-2, the average savings for a conventional sprayer with the possibility to vary
within ± 20 % is between 7 - 12 %, a site specific sprayer with the ability to vary within ± 50 %
would be able to save up to 30 % compared to the constant approach. For the field 110, the savings
would only be between 4 - 5 % for the conventional sprayer and 6 - 10 % with a site-specific
sprayer.
Discussion
The additional costs for a VRT-treatment with this off-line approach includes the aerial survey, the
calculation of the vegetation index, the field survey and the computation of the final application
map. In scenario 1, all additional costs for this approach are taken into account and the application
map is calculated by a commercial service provider. In scenario 2, the field survey is considered
to be a necessary step to obtain appropriate information about the current situation of the crop, so
244
Precision Agriculture
 
 
 
1) 5 m 
2) 18 m 
3) 36 m 
 
1) 5 m smoothed 
2) 18 m smoothed 
3) 36 m smoothed 
200 
0
200 m
Figure 2. Impact of the grid cell size and smoothing for the VRT-map generation.


---

that these costs can be neglected. Furthermore, it is assumed that the farm has a GIS and is capable
of calculating the application maps at lower cost than the service provider. For the VRT of
fungicides, no significant yield increases are reported in the literature, e.g. Bjerre et al, 1999. This
is different for the variable application of N-fertilizers, e.g. Schmerler and Basten 1999. In scenario
3, a positive yield response of 2 % is assumed.
Assuming that there is no positive yield response to the variable fungicide treatment, then the return
on the additional costs has to be generated from the savings of the applied growth regulator or
fungicide (scenario 1, 2). Using the values from Table 1, Figure 3 reveals the necessary savings of
fertilizers, fungicides etc. for a positive economic return. From that, it is obvious that only high
priced fungicides and/or high potential savings justify the additional costs of a VRT. Assuming the
positive yield response of scenario 3 with a positive balance, the VRT-application is justified in any
case.
Precision Agriculture
245
Table 1.Additional costs for VRT-treatments with the offline imaging approach.
Scenario1
Scenario 2
Scenario 3
Costs (€ ha-1)
Costs (€ ha-1)
Costs (€ ha-1)
Aerial survey
-1.501
-1.501
-1.501
Field survey
-0.622
–
-0.622
Application map
-1.503
-1.00
-1.503
Positive yield effect4
–
–
+16
Sum
-3.62
-2.50
+ 12.38
1min. 500 ha,
240 ha.h-1, cost of labour 25 .h-1,
3price of commercial service provider (e.g. www.agricon.de),
42% of yield (8.0 t winter wheat, 100 /t)
0
10
20
30
40
50
60
70
80
5
10
20
30
40
50
Savings of fertilizer, fungicide  [%]
Cost of fertiliser, fungicide [€/ha]
Scenario 1
Scenario 2
Figure 3.The marginal costs of VRT-treatments with the off-line imaging approach.


---

Conclusions
The vegetation index VARI is well suited to determine the biomass by digital colour airborne
imagery. From that, an offline approach has been developed for VRT that requires the current crop
density/biomass as input. The results of the examples presented revealed that the site-specific
approach generally resulted in lower inputs. The savings in agrochemicals were between 6 - 30 %
for the unlimited treatment option and 4 - 12 % for the limited variability option depending upon
the size of the minimum treatment area.
Acknowledgements
The research is partially funded by the R&D project pre agro, funded by the BMB+F, contract no.
0339740.
References
Bjerre, K.D. 1999. Disease maps and site specific fungicide application in winter wheat. In: Stafford, J.V. (ed.):
Precision Agriculture ‘99, Proceedings of the 2nd European Conference on Precision Agriculture, Sheffield
Academic Publishers, Sheffield, UK, pp. 495 - 504
Grenzdörffer, G. 2002. Konzeption, Entwicklung und Erprobung eines digitalen integrierten
flugzeuggetragenen Fernerkundungssystems für Precision Farming (PFIFF), Deutsche Geodätische
Kommission, Reihe C: VOL. 552: 142 p. (PhD-Thesis)
Harder, H. (Ed.) 2001. Precision Farming im Pflanzenschutz. KTBL Schriften 402, 42 p.
Schmerler, J. and Basten, M. 1999. Cost/Benefit analysis of introducing site-specific management on
commercial farm. In: Grenier and Blackmore, Eds.: Proceedings of the 3rd European Conference on
Precision Agriculture.- Agro, Montpellier, France, Vol. 2: pp. 959-968.
Stark, R., Gitelson, A., Grits, U., Rundquist, D. and Kaufman, Y. 2000. New technique for remote estimation
of vegetation fraction: principles, algorithms and validation, Aspects of Applied Biology 60 241 - 246.
Taylor J.C., Wood G.A., Welsh J.P., Knight S., 2000. Exploring management strategies for precision farming
of cereals assisted by remote sensing, Aspects of Applied Biology 60 53-60.
246
Precision Agriculture
