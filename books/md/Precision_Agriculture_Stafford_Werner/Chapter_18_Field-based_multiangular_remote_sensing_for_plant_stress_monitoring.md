# Field-based multiangular remote sensing for plant stress monitoring

*Source: Precision Agriculture (Stafford & Werner), pages 110-115*

Field-based multiangular remote sensing for plant stress
monitoring
R. Casa1 and H.G. Jones2
1Dipartimento di Produzione Vegetale, Università della Tuscia, Via San Camillo de Lellis, 01100
Viterbo, Italy
2Plant Research Unit, Division of Environmental and Applied Biology University of Dundee at
SCRI, Invergowrie, Dundee DD2 5DA, UK
rcasa@unitus.it
Abstract
The goal of this research was the development of an inexpensive methodology for the retrieval of
leaf area index (LAI) from field-based multiangular remote sensing, as a basis for precision
agriculture applications. The approach was based on the exploitation of the angular variation of
image fractions, i.e. sunlit and shaded leaves and soil.
A colour-infra-red digital camera was used to acquire multiangular images on potato canopies that
were subject to contrasting irrigation and nitrogen fertilisation treatments. Multiangular image
fraction data were used for the inversion of a ray tracing canopy model. The inversion of the model,
performed using a look-up-table approach, allowed estimation of LAI with an absolute root mean
square error (RMSE) of 0.77.
Keywords: LAI, multiangular, remote sensing, potato.
Introduction
In most plant species stress factors, such as water and nitrogen shortage, lead to a reduction of leaf
area index (LAI). This influences the amount of radiation intercepted by the canopy (Allen & Scott,
1980; Jefferies & MacKerron, 1993). Several studies have revealed that this is the main way that
these stresses affect crop yield (Vos & Biemond, 1992; Millard & Marshall, 1986; Vos & van der
Putten, 1998). So, one of the most important objectives of successful crop management is to
maximise radiation interception by ensuring adequate LAI development (Wood et al., 2001).
A method that would allow accurate, rapid and inexpensive monitoring of LAI would permit a
more precise adjustment of crop management such as fertilisation and irrigation, aiming at optimal
LAI management (e.g. for wheat, Godwin et al., 2001)
Direct measurement of LAI is too labour intensive and time consuming to be practically feasible.
Indirect methods using instruments such as the Licor LAI-2000 or Delta-T Sunscan, offer a more
promising alternative. However, they are still not entirely suitable for fast routine application over
commercial fields, due to their limited spatial and temporal coverage, as well as their labour
requirement or their restriction to specific light conditions or canopy types (Welles & Cohen,
1996).
We have therefore evaluated alternative remote sensing methods for obtaining the distribution of
LAI over larger areas while causing minimum disturbance to the canopy. Broad waveband sensors
(e.g. vegetation indices NDVI, PVI, SAVI) or more recently narrow band sensors (e.g. red edge
wavelength) were often used to estimate LAI from remote sensing. The vegetation indices are used
to derive statistical relationships with LAI, but unfortunately they do not have general validity. In
addition, they are influenced by leaf and soil spectral properties, canopy geometry, illumination and
view zenith angles. Moreover, a saturation in the VI-LAI relationship can occur at LAI values
higher than 3 (Baret & Guyot, 1991).
Precision Agriculture
109


---

Multiangular remote sensing, as compared to measurements from only one view angle, offers the
possibility of exploiting the directional information, which has been shown to be especially
influenced by the geometric properties of target vegetation (Goel, 1989).
The availability of multiangular radiation models has stimulated, in recent decades, a number of
attempts to infer crop canopy properties from remote sensing measurements by model inversion
(Goel, 1989; Jacquemoud et al., 1995; Weiss et al., 2000). However, in many circumstances, the
theoretical capability of a model inversion procedure to retrieve the correct parameter values has
not been matched by the practical applicability using measured data, in which large experimental
errors are usually included.
In the present work, an alternative approach for the retrieval of LAI from field based multiangular
data is proposed. It is based on the exploitation of the angular variation of the fractions of images
occupied by sunlit and shaded leaves and soil.
Materials and methods
In a field trial carried out at Viterbo (Italy) (lat. 42°25’12” N, long. 12°04’48” E, alt. 310 m) in
2001, a split-plot experimental design with 4 replicates was used to impose water and/or nitrogen
stress on a potato crop (cv Monalisa). The treatments in the main plots were zero vs. full irrigation
(4 times weekly, restoring the soil moisture deficit to field capacity at each irrigation) and the
treatments in the sub-plots were zero vs. full nitrogen fertilisation (150 kg N ha-1 as Urea at sowing
plus 50 kg N ha-1 just before flowering). Direct LAI was measured at flowering, using a Delta-T
area meter, after harvesting 6 plants per plot.
A colour-near infrared digital camera (ADC, Dycam Inc., Chatsthereworth, CA, USA) was used
to acquire canopy images during several days close to the LAI direct sampling date. The camera
was attached to a metal frame at a height of 2.6 m from the ground. Images were taken along the
sun principal plane using view zenith angles (VZA) ranging from -60° to +60° at 10° intervals, by
tilting the frame so that the camera was always pointing at roughly the same spot on the ground
(error ranging from ±12 cm at 0° VZA to ±25 cm at 60° VZA). The images were classified into
shaded and sunlit leaves and soil using supervised classification (minimum distance algorithm) in
ENVI (R.S.I. Boulder, CO., U.S.A.).
The classification results were used for the inversion of a simple ray tracing model (Casa, 2003)
developed for the purpose. The model was inverted using a look-up-table (LUT) approach (Weiss
et al. 2000). This involves storing model outputs into a table simulations using a range of canopy
parameter values. The inversion is then reduced to the search for the best fit between measurements
and model outputs included in the table and the retrieval of the corresponding set of parameter
values.
Results
Model results confirmed previous observations (e.g. Hall et al, 1995) that the variation of the
proportions of each image fraction components, i.e. sunlit and shaded leaves and soil, with VZA,
is related to both LAI and the leaf angle distribution, as shown in Figure 1 for LAI.
Supervised image classification was carried out on each image of the 73 multiangular data sets (for
a total of 949 images) acquired on the potato canopy during the two weeks following flowering. It
allowed the calculation of the variations of image components, i.e. sunlit and shaded leaves and
soil, with view zenith angle. Since each data set was acquired on a given plot at a particular time
of the day, in practice it was impossible to obtain replicate measurements because the sun zenith
angle (SZA) would have changed between one measurement and the other. In this first test of the
proposed methodology, the measurement effort was aimed at sampling the widest range of variation
in LAI, by taking as many data as possible on different plots in the same day, rather than being
110
Precision Agriculture


---

aimed at obtaining more replicates on each plot. However a direct comparison of image fraction
trends between treatments can only be made for data acquired at similar sun zenith angles.
The measured image fraction data had similar trends as those simulated by the model and revealed
large differences in the image fraction components between plots. This was due to the differences
in canopy structure, including differences in LAI and leaf angle distribution caused by the water
and nitrogen treatments. LAI was significantly (P<0.01) affected by the treatments, with the
destructive measurements (averaged over the 4 replicates) giving LAI values of 0.7±0.2 for the dry
unfertilised, 1.0±0.2 for the irrigated unfertilised, 1.5±0.2 for the dry fertilised and 2.9±0.5 for the
irrigated and fertilised treatments.
The inversion of the canopy ray tracing model, using the multiangular image fraction data obtained
from supervised classification, allowed us to estimate the LAI; these estimates are compared with
direct destructive sampling in Figure 2.
The absolute root mean square error (RMSE) between estimated and measured LAI was 0.77.
These results show that LAI was frequently overestimated by more than 20%, especially for values
between about 1 and 3. The standard deviation of the estimated LAI was very high on some
occasions.
Precision Agriculture
111
Figure 1. Sensitivity of multiangular image fractions to changes in LAI. Other parameter values
were: X=1 (spherical leaf angle distribution), sun zenith angle = 40°, leaf size parameter = 0.06,
FOV=6° and camera height= 200 (arbitrary model units).Negative view zenith angles correspond
to the back scattering direction (Casa 2003).


---

Discussion
Evaluation of commercial instruments for LAI estimation (Licor LAI-2000, Delta-T Sunscan,
Decagon AccuPar) reveal that all systems provide estimates mostly within (20% of the direct LAI.
The absolute RMSE between direct and indirect measurements are at best 0.52 for the Accupar and
between 0.56 and 0.74 for the LAI-2000 (Wilhelm et al., 2000).
From the results presented here, the accuracy of the method based on field remote sensing
multiangular data is of the same order. However LAI was overestimated especially for values
around 2, providing a non linear relationship between estimated and measured LAI. The
overestimation might be due to the fact that in the model it was assumed that the leaves were
randomly distributed. Real canopies, with clumped leaves, show comparatively more shadowing
in the forward scattering direction (Chen et al., 2003). In addition, the non linear relationship
observed in Figure 2, might suggest that when LAI exceeds a given value, the sensitivity of the
estimation decreases (saturation), perhaps because of the decreased model sensitivity at larger LAI
(Figure 1).
It should be noted that experimental error present in the direct LAI measurements may have
contributed significantly to the error, since estimated values were obtained from measurements
over a period of time (15 days) while the direct LAI was only for one date.
From additional tests (not presented here) it appeared that the time of the day (sun zenith angle)
did not affect estimation accuracy (Casa, 2003).
The present technique requires sunny weather conditions. However measurements are fairly rapid:
a set of 13 images at VZA ranging from -60° to +60° at 10° intervals took usually about 1 minute.
This allows the use of the technique during short sunny spells.
112
Precision Agriculture
Figure 2. Comparison between LAI estimated from inversion of the canopy ray tracing model
using multiangular image fraction data and destructive direct measurements. Each point is the
average of all the model inversion estimates available for the plot with their standard deviation.


---

Conclusions
A field- based remote sensing method for LAI estimation, based on the classification of
multiangular images and inversion of a canopy ray tracing model, was presented and evaluated. The
results of the preliminary tests presented here seem promising, bearing in mind the uncertainties
that arise from the direct measurement of leaf area used as a basis. Indeed the accuracy was of a
similar order to other indirect methods, which, however, rely on the insertion of a probe below the
canopy and are more labour intensive.
It is believed that the large experimental error included in the measurements and the use of an
overly simplified geometrical description of the canopy in the model, might have been largely
responsible for the inaccuracy of the estimates. Further work is required before this technique can
become operational for crop management purposes. The aspects still requiring further improvement
include: camera resolution and performance, including storage capability; view angle pointing
accuracy (ideally an automated system should be developed); automation of image processing
steps; canopy model realism. In addition a full evaluation of the agronomic strategies of crop LAI
management should be carried out, including the determination of the required LAI estimation
accuracy. Due to the difficulties of obtaining fast routine and inexpensive LAI measurements, this
aspect has not been thoroughly investigated in the past. It is believed that rapid canopy structure
monitoring has great potential for example for water and nitrogen fertilisation management.
References
Allen, E.J., Scott, R.K., 1980. An analysis of growth of the potato crop. Journal of Agricultural Science 94 583-
606.
Baret, F., Guyot, G., 1991. Potentials and limits of vegetation indices for LAI and APAR assessment. Remote
Sensing of Environment 35 161-173.
Casa, R., 2003. Multiangular remote sensing of crop canopy structure for plant stress monitoring. Ph.D. Thesis,
University of Dundee, UK, 314 pp.
Chen, J.M., Liu, J., Leblanc, S.G., Lacaze, R., Roujean, J.L., 2003. Multi-angular optical remote sensing for
assessing vegetation structure and carbon absorption. Remote Sensing of Environment 84 516-525
Godwin, R. J., Earl, R., Taylor, J. C., Wood, G. A., Bradley, R. I., Welsh, J. P., Richards, T., Blackmore, B. S.,
Carver, M., Knight, S. M., 2001. Precision farming of cereal crops: a five-year experiment to develop
management guidelines, Home Grown Cereals Authority project report No. 267, Caledonia House, 223
Pentonville Road, London, N1 9HY, UK.
Goel, N., 1989. Inversion of canopy reflectance models for estimation of biophysical parameters from
reflectance data. In: Asrar, G. (Ed.), Theory and Application of Optical Remote Sensing, John Wiley &
Sons, 205-251.
Hall, F.G., Shimabukuro, Y.E. and Huemmrich, K.F., 1995. Remote sensing of forest biophysical structure
using mixture decomposition and geometric reflectance models. Ecological Applications, 5 993-1013.
Jacquemoud, S., Baret, F., Andrieu, B., Danson, F.M., Jaggard, K.W., 1995. Extraction of vegetation
biophysical parameters by inversion of the PROSPECT + SAIL models on sugar beet canopy reflectance
data. Application to TM and AVIRIS Sensors. Remote Sensing of Environment, 52 163-172.
Jefferies, R. A,. MacKerron, D. K. L., 1993. Responses of potato genotypes to drought. 2. Leaf-area index,
growth and yield. Annals of Applied Biology 122 105-112.
Millard, P., Marshall B., 1986. Growth, nitrogen uptake and partitioning within the potato (Solanum
tuberosum L.) crop, in relation to nitrogen application. Journal of Agricultural Science 107 421-429.
Vos, J., Biemond, H. 1992. Effects of nitrogen on the development and growth of the potato plant. 1. Leaf
appearance, expansion, life span of leaves and stem branching. Annals of Botany 70 27-35.
Vos, J., Van der Putten, P. E. L., 1998. Effect of nitrogen supply on leaf growth, leaf nitrogen economy and
photosynthetic capacity in potato. Field Crops Research 59 63-72.
Precision Agriculture
113


---

Weiss, M. , Baret, F., Myneni, R. B., Pragnère, A., Knyazikhin, Y., 2000. Investigation of a model inversion
technique to estimate canopy biophysical variables from spectral and directional reflectance data.
Agronomie 20 3-22.
Welles, J.M.C., Cohen, S., 1996. Canopy structure measurement by gap fraction analysis using commercial
instrumentation. Journal of Experimental Botany 47 1335-1342.
Wilhelm, W. W., Ruwe, K., Schlemmer, M. R., 2000. Comparison of three leaf area index meters in a corn
canopy. Crop Science 40 1179-1183
Wood, G. A., Taylor, J. C., Godwin, R. J., Welsh, J. P., 2001. Site-specific management of canopy size for
optimising yield potential by remote sensing. In: Proceedings of the 3rd European Conference on Precision
Agriculture, eds. Grenier G & Blackmore S. agro Montpellier, France, Vol. 2, pp. 881-886.
114
Precision Agriculture
