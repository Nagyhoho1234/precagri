# Image processing performance assessment using crop weed competition models

*Source: Precision Agriculture (Stafford & Werner), pages 488-493*

Image processing performance assessment using crop weed
competition models
Christine Onyango1, John Marchant1, Andrea Grundy2, Kath Phelps2 and Richard Reader2
1Silsoe Research Institute, Wrest Park, Silsoe BEDFORD UK MK45 4HS
2HRI Wellesbourne, Wellesbourne, Warwickshire, UK CV35 9EF
christine.onyango@bbsrc.ac.uk
Abstract
Colour, morphology and knowledge about planting patterns are combined to distinguish crop plants
from weeds. As the crop growth stage advances, the algorithm is forced to trade improved crop
recognition for reduced weed classification. Depending on the chosen method of weed removal,
misclassification may result in inadvertent damage to the crop or even complete removal of crop
plants and subsequent loss of yield. However incomplete removal of weeds might result in
competition and subsequent yield reduction. Plant competition models allow prediction of final
crop yield after weed or crop removal. These models also allow investigation of the impact on yield
of misclassification in the presence of both aggressive and benign weed types. The competition
model and the image analysis algorithm have been linked successfully to investigate a range of
misclassification scenarios.
Keywords: image analysis, crop/weed classification, competition models
Introduction
Vegetable growers in the UK use over 550 t of herbicide annually. As environmental pressures
increase and the number of chemical weed controls declines, there is greater emphasis on improved
targeting of chemical and sustainable alternatives. A key component in implementing this
strategy is the development of sensors capable of identifying targets. Since no appropriate sensor
technology will ever give totaldiscrimination between crop and weed, it is also important to know
how degradation in the performance of the sensor may affect crop yield. The paper describes an
image processing algorithm for separating crop from weed and the consequent impact of
misclassification as measured by a crop/weed competition model.
Several methods of automated weed detection have been proposed for both chemical and non-
chemical systems. One example is that of active shape models (ASM), whereby an ASM is
constructed for different weed species using a set of training images (Sogaard & Heisel, 2002).
Early work by Marchant et al (1998) used monochrome, near-infrared cameras to obtain high
contrast between vegetation and soil. As the technological capabilities of image capture equipment
improved, algorithms were developed which exploited other parts of the light spectrum. Manh et
al (2001) developed deformable templates for weed leaf segmentation. Hemming & Rath (2001)
used colour and plant morphology to identify weeds under controlled illumination. In the work
presented here, we describe a segmentation algorithm that combines a single colour parameter β,
with a model of the spatial distribution of crop plant pixels, in order to separate row crops from
weeds. The performance of the algorithm is governed by key parameters which when varied alter
the balance between crop plant and weed classification.
A competition model, Park et al (2001), is used to study the effect on yield of misclassification
by the image segmentation algorithm. The crop weed competition model simulates the light
interception of individual plants by calculating crown zone area and the within-crown leaf area
index from total plant dry weight. Analysis of plan view images of the crop allows the
Precision Agriculture
487


---

segmentation algorithm to estimate crown zone area, the competition model can then predict the
estimated effect of altering the segmentation algorithm parameters on crown zone area and
therefore yield.
Materials and methods
Plant material
A series of images were taken of six separate cabbage plots. The cabbage (cv. Stonehead) was
transplanted on 6 June 2002. On three of the plots, the natural weed flora was allowed to develop.
however, on the remaining three plots, the weed flora were kept to a single aggressive species, T.
inodorum by removing any newly emerged seedlings that were not of this species on a weekly
basis. The first six images were taken 14 days after transplanting (DAT), then every week up to and
including 18 July 2002. Canopy closure had been reached by the 25 July. Each week, the six images
were taken from exactly the same area of each plot. Figure 1 shows one of the plots with natural
weed flora at 35 DAT.
Competition models
The model Park et al., (2001), simulates the light interception of individual plants by calculating
zone area and the within-zone leaf area index from total plant dry weight. For a freely growing
plant, zone area is equal to the crown area. In the growth model, plants grow according to the solar
radiation received. The efficiency with which the effective leaf area intercepts light is reduced by
the aggregation of the foliage within the crown area. Leaf area index is related to the weight of the
plant through the allometric relationships for leaf area and crown area.
In the competition model, plants compete by contesting the ground space required to intercept light.
Canopy closure begins when the plants are sufficiently large for the total crown area to exceed the
ground area available to them. After closure begins, plants with higher leaf area indices (ratios of
leaf area to crown area) out-compete plants with lower leaf area indices. The former become a freely
growing unconstrained class while the latter become a constrained class. For the unconstrained class,
the zone area remains equal to the crown area. For the constrained class, the zone area of the plants
equals the remaining available ground area shared in proportion to their leaf area.
Attempts to remove weeds may lead to partial removal of crop and incomplete removal of weeds.
Losses in crop and weed biomass occur because of lost crown area. This loss of crown area can be
due either to the complete removal of whole plants and consequent reduction in density or to the
partial defoliation of plants and consequent reduction in mean weight of the remaining plants.
Row crop image segmentation algorithm
The segmentation algorithm combined colour with spatial information to separate crop plants from
weed and soil. Colour was represented in the conventional manner as a triplet of intensity values,
R, G and B, equal to the amount of light reflected from a surface in three bands in the visible
electromagnetic spectrum. Previous work has shown that the three intensity values R, G, and B can
be transformed into a single parameter β, in which the distribution of soil and vegetation pixels is
bimodal (Onyango and Marchant, 2001). As well as reducing the three dimensional colour data to
a single dimension, this transformation is robust to changes in the spectrum of the illuminant. The
parameter β is defined as the angular position of a pixel in a plane normal to the illumination vector
in the R, G, B co-ordinate space. For each pixel (i), the value of the conditional probabilities,
p(i=crop|β) and p(i=soil|β), is calculated by assuming that the bimodal distribution of β can be
modelled as a mixture of two Gaussians.
488
Precision Agriculture


---

The algorithm progresses as follows:
1
Evaluation of the probability density functions conditioned on β for each pixel (i) - p(i=soil|β)
and p(i=crop|β);
2
Scaling and storage of p(i=soil|β) and p(i=crop|β) as images Ps and Pv;
3
Location of the planting grid points by fitting horizontal and vertical lines to the centroids of
large bright regions in the image Pv;
4
Noise suppression in Pv with morphological closing operator of size cl;
5
Calculation of probability conditioned on position, x,y - p(i=crop|x,y);
6
Calculation of the joint probability p(i=crop|β,x,y);
7
Scaling and storage of p(i=crop|β,x,y) as an image Pc and morphological opening, with a square
structuring element of size roi, on object boundaries in the image Pc.
The planting grid pattern was used to calculate the conditional probability p(i=crop|x,y). In order
to establish the position of the grid, the central portion of each crop plant was located by processing
Pv, with a large morphological erosion filter. The output of the filter consisted of the bright central
portions of the crop plants. Horizontal and vertical lines were fitted to the centroids of the eroded
plants and the intersections of these lines form the grid points. As the crop growth stage advanced,
a modified approach was taken to locating the grid points. Instead of locating the centroids of the
crop plants, the centroids of the soil regions between the plants was found. The grid, formed by the
gaps, was used to partition the plant canopy and the partitioned plant areas are then used to find
the crop planting grid pattern. The uncertainty associated with the position of crop plant pixels
relative to the grid points was modelled as a bivariate Gaussian function in which the probability
of finding a crop plant pixel p(i=crop|x,y) was dependent on the position of the grid point and the
standard deviation Φgsd of the spatial distribution.
Weeds are classified as vegetation pixels that are not crop plant pixels. In order to refine the
location of the crop plant boundaries, the difference in size and texture of crop plant and weed was
used. A narrow area of interest around the boundary of bright regions was processed with a square
morphological opening operator of size roi. Morphological opening suppresses regions that are
narrow with respect to the size of the opening filter.
The final crop plant classification stage involved thresholding the output of the opening filter. The
threshold was determined from the spatial probability distribution as the value of the distribution
at 2Φgsd from the mean. For a Gaussian distribution, approximately 95% of the population should
lie within 2 standard deviations of the mean.
The algorithm sensitivity to changes in the two key parameters, Φgsd and roi, has been assessed
for the following range of parameter values, Φgsd = 40, 50, 60 and 70 and roi = 5, 7 and 13. In
addition, the trials were grouped according to weed type (T. Inodorum or natural weed flora). The
output of the algorithm for each combination of parameters has been compared with ground truth
and the number of correctly classified crop (cp) and weed (wp) pixels was recorded in a factorial
experiment on 30 images.
Results and discussion
On average over the 5 weeks, the segmentation algorithm classified 77% of crop pixels and 86%
of weed pixels correctly. The classification performance deteriorated with time; 87% of crop pixels
and 99% of weed pixels were correctly classified in week 1 and by week 6 the results had dropped
to 58% and 63% respectively. Algorithm performance deteriorated as the crop canopy grew and
the number of crop/weed interfaces increased.
Figure 2 shows the classification result obtained with Φgsd = 50 and roi = 7, for the image in Figure
1. Grey represents areas that have been correctly classified as crop or weed, black represents areas
of vegetation that have been incorrectly classified.
Precision Agriculture
489


---

Analysis of variance of the logit transforms of the variates cp and wp revealed the following
relationships. The two main effects Φgsd and roi were statistically significant for cp, F(3,308) =
203.71, F(2,308) = 24.61, p<.001. The main effect roi was significant for wp, F(2,308) = 30.63,
p<.001. In addition, the 2 way interaction, weed type and Φgsd , was significant for wp, F(3,308) =
6.5, p<.001.
Figure 3 is an example of the type of information that the competition model can provide. Prior to
weed removal at 35 DAT, T. Inodorum grew and out competed cabbage. At 35 DAT, 35% of crop
and 95% of weed were removed. Crop damage resulted in growth reduction and there was some
reduction due to competition from the weed. However, the considerable reduction in the amount
of weed allowed the crop to recover. The model could also be used to investigate a variety of
scenarios, such as the impact of weeding on more than one occasion, time of weeding and the
presence of more benign weed types.
The maximum crop yield was obtained by balancing the two opposing sources of growth reduction.
The pattern of potential yields is shown in a contour plot (Figure 4)produced by running the T.
inodorum model for a grid of classification values, αc the proportion of crop pixels classified as
weed and αw the proportion of weed pixels classified as weed. Superimposed on the contours is
the yield curve for the values of αc and αw obtained by processing images taken 35 DAT with a
range of segmentation algorithm parameters.
490
Precision Agriculture
Figure 1. Cabbage and natural weed flora.
Figure 2. Segmentation image; grey regions show correctly classified vegetation.


---

The yield curve illustrates the important principle that optimum yield may not necessarily be
obtained by maximising weed removal or minimising crop damage. Maximising weed removal
would result in a yield of 200 g m-2 because of the extensive crop damage and minimising crop
damage would give sub-optimal yield because of the increased competition.
Conclusions
1. Image segmentation algorithms can be linked to plant competition models to gain objective
insight into the impact of sensor performance.
2. The competition model predicts maximum yield for Cabbage in the presence of T. Inodorum
when the segmentation algorithm correctly classifies approximately 90% of crop pixels and
approximately 85% of weed pixels.
Precision Agriculture
491
-40
0
40
80
120
160
200
0
20
40
60
80
Days from transplanting (DAT)
Dry Weight g m
-2
Cabbage
T. Inodorum
Figure 3. Growth curve with 35% crop and 95% weed removal at 35 DAT.
Probability of classifying crop as weed (αc)
0.0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
Probability of classifying weed as weed (α
w
)
0.6
0.7
0.8
0.9
1.0
200
200
200
225
225
225
250
250
250
275
275
275
300
300
300
325
325
325
350
350
350
375
375
400
Figure 4. Cabbage yield contours (g m-2) and segmentation algorithm yield curve.


---

3. Averaged over 30 images and 12 trials, the crop plant pixel classification rate was 77% and the
weed pixel classification rate was 86%. The highest classification rates were obtained at the
beginning of the trial.
4. Φgsd and roi had statistically significant effects on crop and weed pixel classification. Weed
type, (T. inodorum or natural weed flora) also had a statistically significant effect on weed
classification.
Acknowledgement
This work was funded by the Biological and Biotechnology Sciences Research Council
References
Hemming, J. & Rath, T. 2001. Computer-vision-based weed -identification under field conditions using
controlled lighting. Journal of Agricultural Engineering Research 78 233-243.
Manh, A. G., Rabatel, G. Assemat, L., Aldon, M. J. 2001. Weed leaf image segmentation by deformable
templates. Journal of Agricultural Engineering Research 80139-146.
Marchant, J. A., Tillett, R. D. & Brivot, R. 1998 Real time segmentation of plants and weeds. Real Time
Imaging 4 243-253.
Onyango, C. M. & Marchant, J. A. 2001 Physics based colour image segmentation for scenes containing
vegetation and soil. Journal of Image and Vision Computing 19 523-538.
Park, S. E., Benjamin, L. R., Aikman, D. P. & Watkinson, A. R. 2001. Predicting the Growth Interactions
between Plants in Mixed Species Stands using a Simple Mechanistic Model. Annals of Botany 87 523-
536.
Sogaard, S. T. & Heisel, T. 2002. Machine vision identification of weed species based on active shape models.
In: Proceedings of 12th European Weed Research Society Symposium, Papendal, Arnhem, The
Netherlands, pp. 264-265.
492
Precision Agriculture
