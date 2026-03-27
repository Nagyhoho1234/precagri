# Mapping the spatial distribution of mineral fertilizer applications with digital image processing

*Source: Precision Agriculture (Stafford & Werner), pages 286-291*

Mapping the spatial distribution of mineral fertilizer applications
with digital image processing
O. Hensel
Hohenheim University (495), Garbenstrasse 9, D - 70599 Stuttgart, Germany
hensel@ats.uni-hohenheim.de
Abstract
Thus far, spread pattern checks in mineral fertilizer applications require the labour intensive use
of collection bins. Counting fertilizer granules by digital image processing, however, would allow
work quality during fertilizing to be checked continuously and without time shift, and would enable
collection of data for mapping of fertilizer distribution as actually applied. As part of the
development of a novel method, trials are therefore being carried out under laboratory conditions
to evaluate the effects of the fertilizer granule properties and the conditions on the detection rate.
The possible range of application of such a system is shown, whereupon the use of this technique
in practice is discussed.
Keywords: granular broadcast spreader, spread pattern, digital image processing, mapping
Introduction
From both agronomic and economic points of view, it is of major importance to reach a high
spreading accuracy of mineral fertilizer in the field. Machinery manufacturers offer high precision
flow indicators and balancing devices for their fertilizer broadcasters that provide farmers with
exact information about quantities leaving the machine but do not provide information about its
proper distribution over the application area (Weiser, 2002). All machinery manufacturers, test
stations and the farmer himself must exclusively rely on the traditional collection bin method with
subsequent re-weighing (ASAE Standard, 1999). Due to high labour intensity and the time shift,
however, this technique does not allow for an immediate reaction to deviations even though
influencing factors such as the weather, soil conditions, and fluctuating fertilizer properties can
significantly influence the spread pattern. Therefore, an automated examination- and evaluation
method based on the principle of digital image processing will be presented and discussed as a new
methodological approach. Its possible application will be examined using grain cultivation as an
example. In addition to the function of retrospective work quality control, such a system may also
be used to give a governing signal to the machine and therefore establish a closed-loop control.
Furthermore in connection with a GPS-system the method will allow an easy collection of data for
mapping of fertilizer distribution as actually applied.
Using an image processing system, pictures of a field surface can be analysed, and objects lying
on the surface, such as mineral fertilizer granules, can be distinguished from soil and plant particles
using different specific properties of the objects. Possible differentiation characteristics are the
granule colour, the size, and the shape of the object. Reliable identification is influenced by
environmental conditions such as soil characteristics, light conditions, and plant cover. Therefore,
the influencing variables “granule properties” (size, shape, colour) and “environmental conditions”
(soil characteristics, light conditions, plant cover) will be studied, and the achievable accuracy of
such a system will be estimated.
Precision Agriculture
285


---

Materials and methods
All pictures were taken by a digital reflex camera positioned vertically above the soil surface at a
height of 0.5 m (resolution: 2260 x 1680 pixels, resulting in a single granule displayed between
300 - 600 pixels, storage as TIFF file) and evaluated with the image processing program OPTIMAS
6.5, which represents the standard software in biological research work. Due to the choice of
appropriate filter functions and threshold value settings, the computer program allows objects to
be distinguished with regard to their colour, shape, and size depending on values pre-selected by
the user. Figure 1 shows a raw and a processed image of a barley covered soil, identified granules
are circled.
In preliminary studies (Polinski, 2002), a suitable picture recording technique had to be developed,
and the influence of different light sources (daylight, different sources of artificial light at 3,200
K to 5,600 K, as well as flashlight) had to be examined. A recording mode with a flashlight directed
to the front (guide number 40, automatic exposure, colour temperature 5,600 K) provided a
particularly favourable initial position for later evaluation and was retained in all later trials. In
order to assess the influence of the factors “fertilizer properties” and “environmental conditions”,
trials were set up under laboratory conditions. Flat trays having a size of 0.25 m2 were filled with
defined soil (16% clay, 31% silt, 53% sand), and 30 granules of each different kind of fertilizer
were spread within the viewfinder field of the camera (660 cm2). This corresponds to a fertilizer
application of ca. 400 kg/ha, which often occurs in practice. The chosen kinds of fertilizer were
widely used standard fertilizers, which differed in colour and shape: in addition to calcium
ammonium nitrate (CAN), the NPK universal fertilizer “Blaukorn”, which features a different
colour, along with CAN coloured blue and red for trial purposes were used because particular
suitability for detection through image processing can be expected with these kinds of fertilizer.
In addition, a potassium sulphate fertilizer characterized by its edged granule shape was examined
in the group of fertilizers gained through mining. As part of parameter variation, pictures taken on
bare, fine-crumbed soil (mean aggregate size: 10 mm) were extended to comprise the factors
“different soil moisture” (1 and 15 % weight), “percentage of clods” (Mean size: 50 mm), “plant
cover” (barley and wheat at the 1- , 3- leaf stage as well as tillering), and “mulch cover” (chopped
straw, degree of coverage: 60%). As a measure of the accuracy of the system, a “detection rate”
was defined as the number of detected fertilizer granules in relation to the total number of objects
actually present.
286
Precision Agriculture
Figure 1. Raw (left) and processed (right) image of granules spread on barley covered soil.


---

Results
Under soil conditions equivalent to those on freshly cultivated fields such as during summer grain
seeding, all fertilizer granules were able to be detected by the image processing system
independent of their colour or shape, which corresponded to a detection rate of 100%. This result
was achieved at both low and high soil moisture, which led to a darker overall colour of the soil
surface. Under these conditions, all fertilizer granules were visible to the human eye and were also
able to be evaluated by the image processing system.
In other recording situations, such as those encountered on covered soils, some of the granules may
be totally or at least partially covered. As a result, the detection rate deteriorates drastically: Under
extreme, cloddy soil conditions, which of course do not occur in practice in such a pronounced
form, observations showed that up to 50% of the granules spread were totally or partially covered
by clods and could not even be detected by the human eye. Of the visible granules, the image
processing system was able to identify 58 % of the CAN, 86 % of the “Blaukorn” type and 93 %
of the potassium sulphate fertilizer. The blue colour-marked granules of CAN showed an
identification level of 88 % and the fertilizer granules which had been coloured red were identified
by 100 %. Similar results were also obtained in the trials with a mulch cover. Here, only 2/3 of the
granules spread could still be detected by the human eye and were not covered by straw. The still
visible, coloured fertilizer granules as “Blaukorn”, CAN blue and CAN red were completely
identified by the image processing system. The granules without colour marking, however, could
not be identified at all.
On soil with crops (barley and wheat), an increasing number of granules were darkened by plant
parts depending on the growth stage, which made evaluation more difficult. Nevertheless, a large
number of the fertilizer granules were able to be identified. While on fields covered by barley and
wheat plants at the one-leaf stage, all granules were visible to the eye and also nearly completely
(100 % at CAN, “Blaukorn”, potassium sulphate and CAN red, 97 % at CAN blue) detected by
the image processing system, only around 90% of the granules were still visible at the three-leaf
stage. Those, however, were able to be identified at 100 % on barley and wheat covered soil (CAN,
potassium sulphate and CAN red) respectively 96 % of CAN blue. Granules of “Blaukorn” were
identified at a rate of 90 % on barley and 100 % on wheat covered soil. At the tillering stage, only
2/3 of the granules were visible to the human eye. Of these on barley and wheat covered soil 100%
of CAN red granules were identified respectively 86 % and 96 % (barley / wheat) of “Blaukorn”,
65 % and 100 % of CAN, 64 % and 95 % of potassium sulphate and 45 % and 71 % of CAN blue.
Discussion
It has been shown that in principle a digital image processing system enables spread fertilizer
granules to be detected automatically and their number to be used as a regulating variable. On
cultivated soils ready for seeding, the use of this system does not cause any problems. The image
processing system is able to detect all granules. Only when coverage increases, in particular due
to growing vegetation, does the error rate grow, which limits the possible application range of the
system, in particular with regard to the fertilizing of growing crops. The choice of a suitable colour
threshold value alone is the decisive factor for the fertilizer granules to be identified. It has been
found that it is unnecessary to consider the additional potential distinction characteristics “size”
and “shape” since the result cannot be improved by this. This may be rooted in the cause that their
parameters do not fit to the deposited values in case of partially covered granules.
As with visibility to the human eye, the decisive criterion for identifiability is that a fertilizer
granule is at least partially optically visible and not completely covered. For the reliable
identification of partially covered granules, a large colour contrast between the fertilizer granules
and the soil is necessary. Given these considerations, it proves advantageous that for marketing
Precision Agriculture
287


---

reasons the fertilizer industry is increasingly putting more colour-marked fertilizers on the market
in addition to traditionally coloured standard fertilizers, such as “Blaukorn” (DSM Agro, 2002).
If colour-neutral fertilizers are used, the most intensive contrast possible must be striven for during
recording, or picture recording techniques such as UV-light or thermal-image, which yield high
contrast pictures, are conceivable.
It has been shown that the optical covering of the fertilizer granules lying on the soil, which is
mainly caused by the growing vegetation, is the limiting factor for this technique. Therefore the
detection rate can be plotted as a function of the percentage of the soil surface covered by plant
leaves while the degree of the leaf-covered and not visible ground can be defined as a “leaf index”
(Figure 2).
Based on a required minimum detection rate of 95% as tolerated system accuracy, for example, the
technique can be employed up to a soil-covering leaf index of approximately 5%. For later practical
application, it is particularly interesting to establish to what state of vegetation this degree of
coverage corresponds because this also allows the range of application of this system over the
course of the seasons to be determined. The “BBCH scale” (Biologische Bundesanstalt, 1997)
describes the developmental stages of a plant population.
The percentage of leaves which cover the soil at a certain stage of vegetation is dependent upon
numerous factors, in particular the number of plants per area.
288
Precision Agriculture
Figure 2. Connection between covering leaf index and detection rate.
 
Figure 3. BBCH-scale and potential operating range of the system.


---

If one assumes European conditions characterized by seed rates of around 300 grains/m2 and
supposes observations of typical field situations, a soil-covering leaf index of 5 % is reached at a
BBCH stage of approximately 17 (Figure 3).
Conclusions
The approach described could be used during the first spring fertilizing in summer grain, and in
winter grain cultivation. Lower seed rates or other spring cultures, such as sugar beet, would open
up other fields of application. Here, further research is required. In addition to using the system
to give a control signal for a self-regulating system, the methodology may give the opportunity to
establish a mapping device for precision farming applications by collection of data of actually
spread fertilizer distribution
References
ASAE Standards 1999. 46th.ed.: S341.2 - Procedure for measuring distribution uniformity and calibrating
granular broadcast spreaders. St.Joseph, MI, USA.
Biologische Bundesanstalt für Land- und Forstwirtschaft (Federal Biological Research Centre for Agriculture
and Foresty) 1997. Entwicklungsstadien von Pflanzen (Growth stages of plants) - BBCH Monograph.
Blackwell Wissenschaftsverlag, Berlin, Germany.
DSM Agro GmbH 2002. Data sheet “Nutramon” and “Dynamon-S”, Düsseldorf, Germany.
Polinski, S. 2002. Identifikation von ausgebrachten Mineraldünger-Körnern mittels digitaler Bildverarbeitung
(Identification of spread granular fertilizer using digital image processing). Diplomarbeit, Hohenheim
University, Stuttgart, Germany.
Weiser, Th. 2002. Vollautomatische, sensorgestützte Düngerdosierung eines Zweischeibendüngerstreuers
(Fertilizer application rate control of a twin disc spreader). In: Proceedings of the 60th International
Conference Agricultural Engineering VDI, Halle, Germany, pp. 337-343.
Precision Agriculture
289
