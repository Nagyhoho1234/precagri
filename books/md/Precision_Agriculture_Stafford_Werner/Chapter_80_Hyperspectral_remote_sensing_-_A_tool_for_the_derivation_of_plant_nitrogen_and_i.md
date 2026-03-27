# Hyperspectral remote sensing - A tool for the derivation of plant nitrogen and its spatial variability within maize and wheat canopies

*Source: Precision Agriculture (Stafford & Werner), pages 494-499*

Hyperspectral remote sensing - A tool for the derivation of plant
nitrogen and its spatial variability within maize and wheat canopies
N. Oppelt and W. Mauser
Department for Earth and Environmental Sciences, Section Geography, Luisenstraße 37, 80333
Munich, Germany
n.oppelt@iggf.geo.uni-muenchen.de
Abstract
The Chlorophyll Absorption Integral CAI is presented as an approach to derive the nitrogen content
of maize and wheat canopies. Hyperspectral measurements using the Airborne Visible/near Infrared
Imaging Spectrometer AVIS as well as weekly ground measurements were conducted during the
vegetation periods of 1999 and 2000 to develop an empirical relationship between the hyperspectral
measurements and the nitrogen content of maize and wheat leaves. The CAI is not affected as much
by saturation as existing indices such as the NDVI or OSAVI and turned out to be a good indicator
for the nitrogen contents of the observed canopies.
Keywords: hyperspectral remote sensing, AVIS, chlorophyll, nitrogen, chlorophyll absorption
integral.
Introduction
Nitrogen is very important in plant nutrition because it is a key parameter for plant growth and
development. Therefore, knowledge about the nitrogen status of crops as well as its spatial
variability within a field provides valuable information for optimised field management. The use
of hyperspectral sensors enables the identification of individual biochemical compounds of a plant
or canopy as well as their quantitative analysis. Furthermore, two-dimensional measurement
enables the derivation of their spatial distribution.
Nitrogen itself does not reflect or absorb, but a significantly large amount of nitrogen is bound to
chlorophyll proteins in the plant leaves. Therefore, the nitrogen content can be derived indirectly
via the chlorophyll content, which has characteristic absorption features in the visible wavelength
region (400-700nm). A strong relationship between leaf chlorophyll and nitrogen content has been
observed for several plant species including maize and wheat (Costa, 1991, Ercoli et al., 1993,
Peltonen et al., 1995). The problem occurring with the derivation of nitrogen via the chlorophyll
is that the parameters decouple under high nitrogen fertilisation (Johnson & Billow, 1996, Oppelt,
2002). This is caused by the tendency of plants to “luxury consumption”, where nitrogen is stored
into reserve proteins or starch instead of being incorporated into chlorophyll molecules (Hopkins,
1995). Besides this physiological limitation, saturation of indices used in hyperspectral remote
sensing seems to be the major problem for the derivation of plant pigments (Filella & Penuelas,
1994, Blackburn, 1998).
In this paper the Chlorophyll Absorption Integral (CAI) is introduced as a new approach to derive
the nitrogen content of wheat and maize canopies and is compared to well-established indices such
as the NDVI (Normalised Difference Vegetation Index; Rouse, 1973) and OSAVI (Optimised Soil-
Adjusted Vegetation Index; Rondeaux et al., 1996).
Precision Agriculture
493


---

Materials and methods
The Airborne Visible / near Infrared imaging Spectrometer AVIS
The imaging spectrometer AVIS was designed and built to overcome the difficulties of the highly
cost-intensive use of existing airborne imaging spectrometers such as AVIRIS, ROSIS or HYMAP,
especially for multitemporal applications. AVIS was designed as a cost-effective tool for
environmental monitoring and enables the deployment of a hyperspectral sensor for practical,
scientific research and educational purposes.
AVIS is based on a direct-sight spectrograph coupled to a cooled, standard Black & White CCD
camera. The system can be installed in a chassis that fits onto a standard aircraft camera mount.
The signal received by the CCD is read out and sent via a frame grabber to a PC, where the data
are stored on the hard disc together with additional data from the Global Positioning System (GPS)
connected to the system. The GPS provides data including date, time, geographical position and
altitude. The radiometric, spectral and geometric properties of AVIS are summarised in Table 1.
Airborne measurements and preprocessing
During the measurement periods, 12 and 9 data sets were gathered between April and September
of 1999 and 2000 respectively using a Dornier Do-27 aircraft.
The AVIS data passed several preprocessing steps before they could be used for parameter
derivation. First the data had to be system corrected, including dark current and flat field correction
as well as wavelength calibration. Then the data were atmospherically corrected and reflection
calibrated using PULREF (Bach, 1995), which is based on the radiative transfer model Lowtran-
7 (Kneizys et al., 1988). Field spectrometer data of a concrete target (hangar of the German
aerospace center, which is located in the test area) were used for the external calibration of
reflectances. In addition, a field spectrometer (GER SIRIS) was used to validate the airborne
measurements. Finally, the data were geometrically corrected using the GPS data. The
preprocessing results are roughly geo-referenced image stripes providing reflectance spectra for
each pixel.
494
Precision Agriculture
Table 1.AVIS specifications.
Parameter
Description
Spectral range
550-1000nm
Spectral resolution
6nm
Spectral sampling / resampling
2nm / 6nm
Radiometric sampling
10 bit
Number of bands used
74
Signal to Noise Ratio
45dB (1999), 47dB (2000)
Spatial resolution
300 pixels per image line
Spatial sampling
390 pixels per image line
Field of View (FOV)
1.19rad
Instantaneous FOV (IFOV) across track
3.1mrad
IFOV along track
2.98mrad


---

Test area and ground measurements
The test area is located about 25km south-west of Munich in the Bavarian Alpine foothills,
Germany (48° 6’ N, 11° 17’ E). Four watershed protection areas are located within this area, in
which most of the farmers are under contract to the local office for water management. This enables
access to detailed field management data including information about crop rotation, cultivars, date
of sowing and harvest, the application of fertiliser, herbicides and fungicides and the quantity
applied.
Within this test area, three fields of silage maize (Zea mays L.) were chosen as test fields in both
1999 and 2000. In 1999 the cultivar “Narval” was investigated at two fields as well as one field
of a mixture of the varieties “Bristol” and “Korus”, while in 2000 the cultivar “Magister” was
monitored.
Three fields of winter wheat (Triticum aestivum L.) grown with the cultivar “Bussard” were
monitored intensely in 1999. In 2000 six winter wheat fields were investigated, consisting of three
fields each of the cultivars “Bussard” and “Capo”.
Weekly measurements of leaf chlorophyll and nitrogen content were carried out from April to
September 1999 and from April to August 2000. The chlorophyll analysis was performed on sun
leaves with a photometer using the method described by Porra et al. (1989). The nitrogen content
was analysed according to the CHN elemental analysis method. The pigment contents were derived
as content per area [g/m2].
Hyperspectral approaches
Chlorophyll Absorption Integral (CAI)
The CAI derives the chlorophyll content by measuring the area between a straight line connecting
two points of the red edge and the curve of the red edge itself. Therefore, it is an approach based
on a spectral envelope measurement. The end-points can be chosen interactively, but for this study
were set at 600nm and 735nm. Thus, the CAI is defined as shown in equation 1 (Oppelt & Mauser,
2001):
(1)
where
R735
= reflectance at 735nm [%],
R600
= reflectance at 600nm [%],
R(EQ) = envelope quotient.
The envelope quotient is calculated according to equation 2:
(2)
where
Rsi = reflectance of the vegetation spectrum at band i [%],
Rei = reflectance of the envelope at band i [%].
The end points were chosen in such a way that the chlorophyll absorption feature as well as the
reflectance level in the NIR could be monitored. Changes in the reflectance of the plants due to
their developmental stage, chlorophyll status or stress, which influence the absorption depth and
width as well as the position of the red edge, can be measured using this approach.
Precision Agriculture
495

=
735
600
)
(
R
R
EQ
R
CAI
 
i
i
e
R
Rs
EQ
R
=
)
(
 


---

Hyperspectral NDVI (hNDVI)
The NDVI was first proposed for multispectral broadband Landsat data and is probably still the
most well-known and common index for multispectral remote sensing. In this paper a hyperspectral
NDVI was used which is defined as follows:
(3)
where
R827 = AVIS reflectance at 827nm [%],
R668 = AVIS reflectance at 668nm [%].
The selected bands represent the reflectance plateau in the NIR (827nm) and the maximum
chlorophyll absorption (668nm) in the red spectral region respectively.
Optimised Soil Adjusted Vegetation Index (OSAVI)
OSAVI is a further development of the NDVI, but with an additional soil adjustment constant:
(4)
where
R800 = reflectance at 800nm,
R670 = reflectance at 670nm.
This index is easy to use in the context of operational observations of agricultural landscapes. Its
determination requires no knowledge of soil properties, and moreover it offered the best results for
the majority of agricultural crops investigated by Rondeaux et al. (1996).
Results
Maize (Zea mays L.)
The results for the maize canopies, which are presented in Figure 1, show high correlations for all
cultivars except for the mixture of varieties. The poor correlation for the mixture of varieties is
caused by difficulties during ground sampling, where the cultivars could not be distinguished
accurately. This led to sample sizes with different weightings of Bristol and Korus plants for the
ground and airborne measurements. But the relatively small number of data pairs for this canopy
does not have a great influence on the results for the total maize sample size.
The different nitrogen levels of the cultivars led to different results for the hyperspectral
approaches, which are due to their specific saturation limits. Oppelt (2002) found this limit to be
about 4 g/m2 nitrogen using the hNDVI and OSAVI, while the CAI can be used up to nitrogen
contents of 8 g/m2. All three approaches exhibit equally high correlations for the cultivar Magister,
which has the lowest level of nitrogen (Figure 1). When investigating the Narval variety with leaf
nitrogen contents up to 8 g/m2 the correlations of hNDVI and OSAVI are poorer compared to those
of the CAI. This can also be observed when all varieties are analysed together.
Wheat
The derivation of the nitrogen content of wheat leaves is greatly affected by their high nitrogen level
(see Figure 2) leading to poorer correlations compared to those of the maize canopies. In addition,
the differentiation between the cultivars seems to be more important than with maize. While the
496
Precision Agriculture
(
)
(
)
668
827
668
827
R
R
R
R
hNDVI
+
−
=
 
)
16
.0
(
)
(
)
16
.0
1(
670
800
670
800
+
+
−
⋅
+
=
R
R
R
R
OSAVI
 


---

results for the total sample size are poor regardless of approach, the CAI shows the highest
correlations for each cultivar explaining 67% and 74% of the variances for Capo and Bussard
respectively. The results further can be improved when only nitrogen contents below 8 g/m2 are
used for analysis (Bussard: r2=0.86; Capo: r2=0.75). Figure 3 shows that the measured and
calculated nitrogen contents of three sampling points in a Bussard canopy are highly congruent
until the saturation limit is reached.
Precision Agriculture
497
 
 
N 
r 
r² 
p 
y 
x 
All 
CAI 
77 
0.9468 
0.8965 
<0.01 
0.2582 
0.0775 
 
hNDVI 
77 
0.9147 
0.8367 
<0.01 
0.2808 
0.0954 
 
OSAVI 
77 
0.9043 
0.8178 
<0.01 
0.3263 
0.1104 
Narval 
CAI 
29 
0.9177 
0.8421 
<0.01 
0.3075 
0.0514 
 
hNDVI 
29 
0.8418 
0.7087 
<0.01 
0.5153 
0.0514 
 
OSAVI 
29 
0.8425 
0.7099 
<0.01 
0.6458 
0.0512 
Bristol/Korus 
CAI 
17 
0.5629 
0.3169 
<0.05 
0.4290 
0.0468 
 
hNDVI 
17 
0.5503 
0.3029 
<0.05 
0.6669 
0.0268 
 
OSAVI 
17 
0.5233 
0.2738 
<0.05 
0.7554 
0.0336 
Magister 
CAI 
31 
0.9794 
0.9592 
<0.01 
0.2327 
0.0846 
 
hNDVI 
31 
0.9787 
0.9578 
<0.01 
0.1717 
0.1303 
 
 
OSAVI 
31 
0.9794 
0.9592 
<0.01 
0.1828 
0.1572 
Figure1. Range of nitrogen measured in maize leaves (left) and linear correlations between the leaf
nitrogen [g/m2] and hyperspectral approaches (right) (N=number of samples, r=coefficient of
correlation, r2=coefficient of determination, p=significance level, y=dependent y-axis,
x=dependent x-axis).
 
 
N 
r 
r² 
p 
y 
x 
All 
CAI 
127 
0.8153 
0.6647 
<0.01 
-1.7213 
12.0839 
 
hNDVI 
127 
0.7365 
0.5425 
<0.01 
-2.3498 
11.0787 
 
OSAVI 
127 
0.7364 
0.5423 
<0.01 
-1.8470 
9.0833 
Bussard 
CAI 
84 
0.8578 
0.7359 
<0.01 
-2.0967 
13.2456 
 
hNDVI 
84 
0.7685 
0.5906 
<0.01 
-3.6336 
13.0859 
 
OSAVI 
84 
0.7807 
0.6096 
<0.01 
-3.3654 
11.1027 
Capo 
CAI 
43 
0.8156 
0.6651 
<0.01 
-0.3212 
8.9744 
 
hNDVI 
43 
0.7851 
0.6164 
<0.01 
0.0219 
7.3909 
 
 
OSAVI 
43 
0.7779 
0.6051 
<0.01 
0.4101 
5.9799 
Figure 2. Range of nitrogen measured in wheat leaves (left) and linear correlations between the leaf
nitrogen [g/m2] and hyperspectral approaches (right).
0
2
4
6
8
10
12
14
1. Mai. 15. Mai. 29. Mai. 12. Jun. 26. Jun. 10. Jul. 24. Jul.
N [g/m²]
measured P1
calculated P1
 
0
2
4
6
8
10
12
14
1. Mai. 15. Mai. 29. Mai. 12. Jun. 26. Jun. 10. Jul. 24. Jul.
N [g/m²]
measured P2
calculated P2
0
2
4
6
8
10
12
14
1. Mai. 15. Mai. 29. Mai. 12. Jun. 26. Jun. 10. Jul. 24. Jul.
N [g/m²]
measured P3
calculated P3
Figure 3. Comparison between measured and calculated nitrogen with root mean square error
as observed for a Bussard canopy in 2000.The equation using the CAI is given in Figure 2.


---

Conclusions
The use of the integral measurement CAI turned out not to be affected as much by saturation as
established ratios of distinct wavelengths such as hNDVI or OSAVI. The saturation limit of the CAI
can be rated at about 8 g/m2 leaf nitrogen, while the hNDVI as well as the OSAVI are useful up to
nitrogen contents of 4 g/m2. The maize canopies are not affected as much by saturation as the wheat
canopies, which is due to their different nitrogen levels: the maize leaves contain up to 8 g/m2
nitrogen per square meter while up to 12 g/m2 are incorporated into wheat leaves. The variances
in the nitrogen levels are higher for wheat canopies than for maize, therefore regarding wheat the
varieties must be analysed separately.
Acknowledgements
The authors would like to thank the German research association (DFG) for partly sponsoring the
development of AVIS and the ground truth campaigns within the group project “Coupling of
Hydrological and Biological Processes on Landscape Level”. Thanks are also due to the
Agricultural Office Weilheim for their support of the ground campaigns.
References
Bach, H. 1995. Die Bestimmung hydrologischer und landwirtschaftlicher Oberflächen-parameter aus
hyperspektralen Fernerkundungsdaten (Derivation of hydrological and agricultural surface parameters
using hyperspectral remote sensing). Münchener Geographische Abhandlungen, Reihe B 21, 175 pp.
Blackburn, A.G. 1998. Quantifying Chlorophylls and Carotenoids at Leaf and Canopy Scales: An Evaluation
of Some Hyperspectral Approaches. Remote Sensing of Environment 66 273-285.
Costa, C. 1991. Nitrogen Rates and Chlorophyll Content in Maize Leaves. Photosynthetica 25(3) 447-450
Ercoli, L., Mariotti, M., Masoni, A., Massantini, F. 1993. Relationship between Nitrogen and Chlorophyll
Content and Spectral Properties in Maize Leaves. European Journal of Agronomy 2(2) 113-117.
Filella, I., Penuelas, J. 1994. The Red Edge Position and Shape as Indicators of Plant Chlorophyll Content,
Biomass and Hydric Status. International Journal of Remote Sensing 15(7) 1459-1470.
Hopkins, W. G. 1995. Introduction to plant physiology. John Wiley & Sons: New York, 464 pp.
Johnson, L.F. & Billow, C.R. 1996. Spectrometric estimation of total nitrogen concentration in Douglas-fir
foliage. Remote Sensing of Environment 17 489-500.
Kneizys, F.X., Anderson, G.P., Shettle, E.P., Gallery, W.O., Abreu, L.W. , Selby, J.E. Chetwynd, J.H., Clough,
S.A. 1988. User Guide for Lowtran-7. Environmental Research Papers 1010, Air Force Geophysical
Laboratory, Hanscon AFB Massachusetts.
Oppelt, N. & Mauser, W. 2001. The chlorophyll content of maize derived with the Airborne Imaging
Spectrometer AVIS. In: Proceedings of the 8th International Symposium Physical Measurements &
Signatures in Remote Sensing, 8-12 January, Aussois, France 407-412.
Oppelt, N. 2002. Monitoring of plant chlorophyll and nitrogen status using the airborne imaging spectrometer AVIS. Disser-
tation, Ludwig-Maximilians-Universität. http://edoc.ub.uni-muenchen.de/archive/00000354/01/Oppelt_Natascha.pdf .
Peltonen, J., Virtanen, A., Haggren, E. 1995. Using a Chlorophyll Meter to Optimize Nitrogen Fertilizer
Application for Intensely-Managed Small-Grain Cereals. Journal of Agronomy & Crops 74 309-318.
Porra, R.J., Thompson, W.A., Kriedman, P.E. 1989. Determination of Accurate Extinction Coefficients and
Simultaneous Equations for Assaying Chlorophyll a and b Extracted with Four Different Solvents:
Verification of the Concentration of Chlorophyll Standards by Atomic Absorption Spectroscopy.
Biochemical Biophysical Acta 975 384-394.
Rondeaux, G., Steven, M., Baret, F. 1996. Optimisation of Soil-Adjusted Vegetation Indices. Remote Sensing
of Environment 55 95-107.
Rouse, J.W. 1973. Monitoring the Vernal Advancement and Retrogradation of Natural Vegetation.
NASA/GSFCT Type II Report, Greenbelt, MD, USA.
498
Precision Agriculture
