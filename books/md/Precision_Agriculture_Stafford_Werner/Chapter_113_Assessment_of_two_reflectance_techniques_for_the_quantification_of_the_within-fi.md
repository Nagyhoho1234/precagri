# Assessment of two reflectance techniques for the quantification of the within-field spatial variability of soil organic carbon

*Source: Precision Agriculture (Stafford & Werner), pages 698-705*

Assessment of two reflectance techniques for the quantification
of the within-field spatial variability of soil organic carbon
R. Viscarra Rossel1, C. Walter2 and Y. Fouad3
1Australian Centre for Precision Agriculture, University of Sydney, NSW 2006, Australia
2INRA Laboratoire de Science du Sol, 65 rue de St Brieuc, 35042 Rennes, France
3Ecole Nationale Supérieure Agronomique, 65 rue de St Brieuc, 35042 Rennes, France
r.rossel@agec.usyd.edu.au
Abstract
The aim of this work was to compare predictions of soil organic carbon using two different
reflectance techniques: soil colour measurements derived from digital images and spectrometric
measurements made using a visible-range spectrometer. Digital images of samples of forty-three
different soils, collected from various locations across Brittany, France, were acquired in the
laboratory using a digital camera. Soil colour was represented using RGB and CIE tristimulus
values. Relationships between R, G, and B image-intensities, CIE L*a*b* and CIE L*u*v values
and SOC were derived for predictions of surface soil organic carbon (SOC) content. The visible
and part of the near infrared spectra (400 nm - 1100 nm) of these soils were also measured using
a spectrometer and partial least-squares regression (PLSR) implemented on the spectra for
predictions of SOC. Both colour and PLSR calibration models were used for site-specific
determinations of SOC in two agricultural fields in Brittany. Predictions of field SOC using simple
soil colour models were good and comparable or better than spectrometric PLSR predictions.
Keywords: soil colour, soil reflectance, proximal soil sensing, soil organic carbon
Introduction
Soil colour has long been used for soil identification and qualitative determinations of soil
characteristics (e.g. Webster and Butler, 1976). It is important in many soil classification systems,
e.g. soils with dark surface horizons are generally associated with high organic matter contents,
categorising them as fertile and suitable for plant growth (Schultze et al., 1993). The reason is that
various soil properties exhibit spectral response in the visible range of the electromagnetic
spectrum, between wavelengths 400 and 700 nm. Properties such as iron content, soil organic
carbon (SOC), and texture have been shown to have good correlations with measurements of soil
colour (e.g. Sanchez-Maranon et al., 1997; Lindbo et al., 1998). Soil colour can also be used to
indicate the occurrence of soil processes such as gleying (e.g. Blavet et al., 2000). Viscarra Rossel
and Walter (2002) developed quantitative relationships between soil colour, expressed using the
RGB and CIE colour systems, and SOC. The authors also compared these to qualitative
measurements of Munsell soil colour (Munsell, 1954).
The conceptual basis of this work was to explore quantitative relationships between soil colour and
SOC and explore the possibility of developing a proximal soil sensing system to quantify the spatial
variability of soil colour and SOC on-the-go. A system might be relatively easily and inexpensively
developed as an alternative and intermediate step to developments of more complex spectrometric
soil sensing systems to characterise within-field soil variability for precision agriculture. Thus, the
particular objectives of this work were to: (i.) develop relationships between quantitative soil colour
models (RGB and CIE) and SOC for the prediction of field SOC and (ii.) compare these
predictions to those made using PLSR and data acquired with a visible range spectrometer.
Precision Agriculture
697


---

Materials and methods
Soil sampling and laboratory analysis
Forty-three A-horizon soil samples (0 - 20 cm) from various locations across Brittany, France were
collected, oven-dried, ground and sieved to a size fraction < 2 mm. These samples constitute the
calibration data set. Soil was also sampled from two agricultural fields in Brittany: twenty-five
surface soil samples from a field in Quimper, and sixty-two surface samples from a four-hectare
field near Rennes. These constituted the ‘test’data sets. As for the calibration samples, these were
dried, ground and sieved. All the soils were analysed for SOC content using the combustion method
N.F. ISO 10694 (AFNOR, 1996). Approximately 20-cm3 portions of each sieved sample were
placed into 30-cm3 Petri dishes for reflectance measurements.
Digital image acquisition
Soil images were acquired using a Kodak DC290 digital camera with an external flash. The camera
was set to 720 by 480 pixel resolution and ‘best’ jpeg compression, which produced images that
were smaller than uncompressed tiff files but of similar quality. An enclosure painted matt white
on the inside was constructed to contain the camera and flash. The camera was set on a tripod 0.5
m high with the flash above it and facing upwards. The convex shape of the upper portion of the
enclosure was designed to provide even, diffuse flash lighting on the images. An aperture of f8 was
deemed best from tests using a Kodak white paper strip. Two images of each sample (from both
calibration and test sample sets) were taken, one dry and one moist. For the moist images, water
was sprayed with a fine mist onto the soil to achieve even moistening without ponding. The aim
was to enhance and standardise the colour of the soil samples. Image analysis involved the
extraction of pixel information using custom-designed software that calculates the distribution of
each of the R, G, and B channels for each image. The variables were normally distributed and the
mean values of each channel were used in the analyses.
The lightness (LI) component of each image was calculated using (R+G+B)/3. LI was then
subtracted from each of the R, G and B channels to produce the R*, G* and B* chromaticity
components of each image. The RGB data were also transformed into CIE XYZ values using a
three-by-three matrix transform (Billmeyer and Saltzman, 1981), where Y represents the luminance
component (similar to LI) and X and Z two additional components whose spectral composition
correspond to the colour matching characteristics of human vision (CIE, 1978). In XYZ, any colour
is represented as a set of positive values. The resulting X, Y, and Z tristimulus values were
standardised with tristimulus values of reference white (CIE, 1978). Transformation of XYZ to the
CIEL*a*b* and CIEL*u*v* cartesian coordinate systems were based on the recommendations by
CIE (1978). In these systems, L is the metric lightness function (similar to LI), which is common
to both systems, while a, b and u, v are the chromaticity coordinates where a and u are opponent
red-green scales (+a and +u being reds, -a and -u being greens), and b and v are opponent blue-
yellow scales.
The LI, R*G*B* and the CIE L*a*b* and u*v* colour coordinates of the calibration data were
modelled using relationships (see Results) to predict the SOC content of the ‘test’ fields using
colour data obtained from laboratory-acquired images.
Spectral data acquisition and analysis
Spectra of the moist samples were acquired using the FieldSpec® Pro visible and near infrared
spectrometer. The scanner ‘gun’was placed in an enclosure 0.1 m above the sample and two (white
light) halogen lamps illuminated the samples from 45º angles. The optics of the instrument were
698
Precision Agriculture


---

set to 10º and 10 spectra were collected and averaged for every sample. Reflectance spectra were
recorded in the wavelength range from 350 to 1100 nm at 1.5 nm intervals. The reflectance data
(R) were converted to optical density units (-log(1/R)) for the analysis. A partial least squares
regression algorithm for a single y-variable (PLSR1) was used to model the spectra of the
calibration data set. The optimal number of factors to retain in the model was resolved using cross-
validation. The model with the lowest root mean squared error (RMSE) was selected. Thus the
spectra acquired from the soil samples of the ‘test’ fields were used to predict SOC using the
derived PLSR1 calibration model. Details of this algorithm may be found in Martens and Næs
(1989) and an example of its implementation in Viscarra Rossel et al. (2001).
Assessment of techniques
Predictions of SOC for each ‘test’field were validated against chemical analyses and their quality
was evaluated using statistics that relate the accuracy of predictions (RMSE) to their bias (mean
error (ME)) and precision (standard deviation of the error (SDE)).
Results and discussion
The soil samples that comprise the calibration set were representative of the range of soils that
occur in Brittany and were derived from a wide range of parent materials. The range in pH, clay
content and SOC content was wide and their perceived and quantified colour measurements
verified this variation (Table 1).
Modelling soil colour for predictions of soil organic carbon
Wet soil images appear darker than dry soil images and measurements are less scattered and thus
more precise (Figure 1c). Both LI and L (which corresponds to Munsell value) were smallest for
the wet soil with higher levels of SOC (Figure 1). This darkening is thought to be due to the effect
of saturated organic matter and to variations in composition and quantity of black humic acid
(Schulze et al., 1993). Although in a less pronounced manner, soil wetting appeared to also change
the chromaticity of the soil and improve the precision of measurements in both RGB and CIE
systems (Figure 1).
Precision Agriculture
699
Table 1.Distribution of SOC for the calibration and test sample sets and model predictions.Units
are in dag/kg.
Site
Mean
St. Dev.
Median
Range
• Chemical data
Brittany (n = 43)
2.36
1.52
2.20
0.1 - 8.46
Quimper (n=25)
2.77
0.67
2.59
1.94 - 3.97
Barre Thomas (n=62)
1.16
0.24
1.08
0.82 - 1.79
• Colour model predictions
Quimper 
3.02
0.60
2.76
2.18 - 4.12
Barre Thomas 
1.46
0.18
1.43
1.15 - 1.86
• Spectral PLSR1 predictions
Quimper 
2.87
0.78
2.89
1.5 - 4.05
Barre Thomas 
0.75
0.21
0.76
0.18 - 1.22


---

Both dry and moist colour measurements showed similar trends in their relationship to SOC (Figure
1). Unlike the R* and B* variables, G* had a poor relationship to SOC (not shown). The b and v
coordinates representing opposing yellow/blue scales of the CIEL*a*b* and CIEL*u*v* notations
respectively, show better response to SOC than the red/green a and u coordinates (Viscarra Rossel
and Walter, 2002). Either reciprocal or logarithmic transforms of the colour variables were fitted
to the SOC calibration data (Table 2).
The reciprocal transform of L appeared to produce the most accurate predictions of SOC in both
test fields (Table 2), together with the 1/R* and log b models for the Quimper (Figure 2a) and Barre
Thomas (Figure 2c) fields, respectively.
However, the RMSE of prediction of the 1/L model in the Barre Thomas field is somewhat
misleading (Figure 2b). Topographically, the lowest portion of this field was situated in the
northeastern corner, where an ‘old’hydromorphic (or redoximorphic) soil is present. This soil had
a bleached greyish-brown appearance and was visually different from the light reddish-brown soil
of the remaining field. It reflected more light and had the higher levels of OC, that is, it was as light
as soil with lower levels of OC. Thus, contrary to the given soil colour versus OC relationships
(Figures 1), the hydromorphic soil had higher LI/L values as well as higher OC contents. Accurate
predictions of SOC at these sites were not possible and although the RMSE appears to be good
(Table 2), it is somewhat misleading (Figure 2b). The most accurate predictions of SOC in this field
were obtained from the log b model, with a RMSE of 0.34 dag/kg (Table 2, Figure 2c). The ME
700
Precision Agriculture
0
1
2
3
4
5
6
7
8
9
0
10
20
30
40
b
b (moist)
b (dry)
(a.) 
(b.) 
(c.)
0
1
2
3
4
5
6
7
8
9
0
20
40
60
80
L
L (moist)
L (dry)
0
1
2
3
4
5
6
7
8
9
0
10
20
30
40
50
 R* 
OC dag/kg
R (dry)
R (moist)
Figure 1. Soil organic carbon as a function of soil colour variables: (a.) R*, (b.) CIE b and (c.) CIE
L. n = 43.
Table 2.Derived colour models used to predict SOC in each of the test fields and their respective
prediction accuracy.
Colour model (n=43)
‘Quimper’ (n=25)  
‘Barre Thomas’ (n=62) 
RMSE dag/kg
RMSE dag/kg
y = -0.883 + 68.65(1/L)
0.38
0.35
y = -0.4814 + 44.434(1/R*)
0.36
0.50
y = -0.7201 + -44.59(1/B*)
0.49
0.38
y = 7.589 - 2.451log(a)
0.37
0.99
y = 12.386 + -3.775log(b)
0.68
0.34
y = 9.707 + -2.708log(u)
0.62
0.53
y = 9.934+3.074 log(v)
0.72
0.42


---

and SDE of predictions were 0.30 dag/kg and 0.18 dag/kg, respectively. The predictions may be
compared to the chemical data in Table 1. In Figure 2c, the triangular grey points emphasise the
SOC predictions for the hydromorphic soil. The most accurate predictions of SOC in the Quimper
field were obtained from the 1/R* model, with an RMSE of 0.36 dag/kg (Table 2, Figure 2a). The
ME and SDE of predictions were 0.25 dag/kg and 0.27 dag/kg, respectively. The predictions may
be compared to the chemical data in Table 1.
Spectral analysis and PLSR1 predictions
The reflectance spectra of the forty-three calibration soils replicated the differences in soil type and
the wide-ranging values of their soil properties (Figure 3a). Data in the range between 400nm and
1000 nm were used in the analysis.
From the cross validation and resulting RMSE values, five bilinear factors were selected for
predictions of SOC (Figure 3b). The accuracy of SOC predictions for Barre Thomas was 0.54
dag/kg, and the ME and SDE were -0.42 dag/kg and 0.34 dag/kg, respectively. Moments of the
predicted SOC distribution are given in Table 1. The RMSE of prediction for the Quimper field
was 0.36dag/kg, while the ME and SDE were 0.1 dag/kg and 0.35 dag/kg respectively. Predictions
were comparable to those from the 1/R colour model, the latter being slightly more biased but also
more precise.
Conclusion
The LI/L parameters showed good response to SOC. However, for bleached soils that are
periodically saturated, the chromaticity parameters showed better response. Quantitative soil colour
Precision Agriculture
701
 
1.4 
1.9 
2.4 
2.9 
3.4 
3.9 
1.4 
1.9 
2.4 
2.9 
3.4
3.9
OC dag/kg 
OC dag/kg (PLS NF=5) 
 d 
(d.)   
RMSE     
0.36 
1.4 
1.9 
2.4 
2.9 
3.4 
3.9 
1.4 
1.9 
2.4 
2.9 
3.4 
3.9 
OC dag/kg 
OC dag/kg (1/R*) 
(a.) 
RMSE     
0.36   
0.1
0.5
0.9
1.3
1.7
0.1
0.5
0.9
1.3
1.7 
OC dag/kg
OCdag/kg (PLS NF=5)  
d
(e.)   
RMSE   
0.54 
0.1
0.5
0.9
1.3
1.7
0.1
0.5
0.9 
1.3 
1.7 
OC dag/kg 
OC dag/kg (ln b)  
v
(c.)
RMSE     
0.34 
0.1 
0.5 
0.9 
1.3 
1.7 
0.1
0.5
0.9
1.3
1.7
OC dag/kg
OC dag/kg (1/L)  
v 
(b.)
RMSE   
0.35 
Figure 2. Predicted versus observed soil OC in the Quimper test field using: (a.) the reciprocal
R* model,(d.) the five factor PLSR1 model;and in the Barre Thomas field using:(b.) the reciprocal
of L (c.) the log b model and (e.) the five factor PLSR1 model.


---

measurements using either R* and b chromacity values showed good response for SOC. Predictions
of field SOC using simple colour models were good (RMSE 0.36 and 0.34 dag/kg). In fact they
were comparable and better than the more complex spectrometric measurements (and PLS
regression) (RMSE 0.54 and 0.36 dag/kg). Using an appropriate calibration model, accurate
predictions of field SOC using digital soil images are possible. The digital technique provides a
quick, cheap and easy way to collect useful, quantitative soil data for determinations of SOC. Such
measurements may also be useful as inexpensive ancillary data to improve within-field predictions
of soil organic carbon, e.g. cokriging a sparsely sampled, laboratory analysed SOC data set as the
primary variable and correlated proximally sensed soil colour as the secondary variables. An on-
the-go soil colour sensing system may be an alternative and intermediate step to current research
and development of spectrometric soil sensing systems.
Acknowledgements
Dennis Walvoort is kindly acknowledged for his input in the work.
References
AFNOR. 1996 - Qualité des sols. Recueil de normes françaises.
Billmeyer, F.W. and Saltzman, M. 1981. Principles of Colour Technology, 2nd Edition, Wiley, New York.
Blavet, D., Mathe, E., Leprun, J.C., 2000. Relations between soil colour and waterlogging duration in a
representative hillside of the West African granito-gneissic bedrock. Catena 39 (3) 187-210.
CIE, 1978. Commmission Internationale de l’Eclairage. Recommendations on Uniform Colour Spaces, Colour
Difference Equations and Psychometric Color Terms. Supplement No. 2 to publication CIE No. 15 (E-
1.3.1) 1971,/(TC-1.3) 1978, Bureau Central de la CIE, Paris.
Lindbo, D.L., Rabenhorst, M.C. and Rhoton, F.E. 1998. Soil Colour, Organic Carbon, and Hydromorphy
Relationships in Sandy Epipedons. In: Quantifying Soil Hydromorphology. SSSA Special Publication No.
54. Soil Science Society of America, Madison, WI, USA. pp. 95-105.
Martens H., Næs, T. 1989. Multivariate Calibration. John Wiley and Sons, Chichester, p. 419.
Munsell, 1954. Munsell Soil Color Charts. Munsell Color Company Inc., Baltimore 2, Maryfield, USA.
Sanchez-Marañon, M., Delgado, G., Delgado, R., Perez, M.M. and Melgosa, M. 1997. Spectroradiometric and
Visual Color Measurements of Disturbed and Undisturbed Soil Samples. Soil Science 160 (4) 291-303.
702
Precision Agriculture
0.00
0.10
0.20
0.30
0.40
350
450
550
650
750
850
950
1050
λ nm
R
B
G
R
NIR
0.00
0.10
0.20
0.30
0.40
350
450
550
650
750
850
950
1050
λ nm
R
B
G
R
NIR
0.3
0.35
0.4
0.45
0.5
0.55
0
1
2
3
4
5
6
7
8
9
10
Number of bilenear factors
RMSE
(a.) 
(b.) 
Figure 3.(a.)Reflectance spectra of 43 different soils from Brittany,France,(b.) RMSE of prediction
as a function of the number of factors retained in the PLSR1 model.


---

Schulze, D.G., Nagel, J.L., Van Scoyoc, G.E., Henderson, T.L., Baumgardner, M.F. and Stott, D.E. 1993.
Significance of Organic Matter in Determining Soil Colours. In: Soil Colour. SSSA Special Publication
No. 31. Soil Science Society of America, Madison, WI, USA. pp. 71-90.
Viscarra Rossel R., Walvoort D.J.J., McBratney A.B., Janik L.J., 2001 - Proximal Sensing of soil pH and lime
requirement by mid infrared diffuse reflectance spectroscopy. In: G. Grenier and S. Blackmore (eds),
ECPA 2001, Proceedings of the 3rd European Conference on Precision Agriculture, Vol. 1, Agro
Montpellier, France pp. 497-508.
Viscarra Rossel, R.A., Walter, C. 2002. Towards quantitative assessment of field soil organic carbon using
proximally sensed digital imagery. Symposium No. 48, paper No. 1523. 17th World Congress of Soil
Science, Queen Sirikit National Convention Centre 14-21 August 2002, Bangkok, Thailand.
Webster, R. and Butler, B.E. 1976. Soil Classification and survey studies at Ginninderra. Australian Journal
of Soil Research 14 1-24.
Precision Agriculture
703
