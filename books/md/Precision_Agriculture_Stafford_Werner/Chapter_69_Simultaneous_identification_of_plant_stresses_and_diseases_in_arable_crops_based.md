# Simultaneous identification of plant stresses and diseases in arable crops based on a proximal sensing system and Self- Organising Neural Networks

*Source: Precision Agriculture (Stafford & Werner), pages 426-433*

Simultaneous identification of plant stresses and diseases in
arable crops based on a proximal sensing system and Self-
Organising Neural Networks
D. Moshou1, C. Bravo1, S. Wahlen1, J. West2, A. McCartney2, J. De Baerdemaeker1 and H. Ramon1
1Department of Agro-Engineering and Economics, Laboratory for Bio-Mechatronics and
Processing, Katholieke Universiteit Leuven, Kasteelpark Arenberg 30, 3001 Heverlee, Belgium
2Plant Pathogen Interactions Division, IACR - Rothamsted, Harpenden, Herts, AL5 2JQ, UK
dimitrios.moshou@agr.kuleuven.ac.be
Abstract
The objective of this research was to detect plant stress caused by disease infestation and to
discriminate this type of stress from nutrient deficiency stress in field conditions using spectral
reflectance information. Yellow Rust infected winter wheat plants were compared to nutrient
stressed and healthy plants. In-field hyperspectral reflectance images were taken with an imaging
spectrograph. A normalisation method based on reflectance and light intensity adjustments was
applied. For achieving a high performance stress identification, Self-Organising Maps were
introduced. Winter wheat infected with Yellow Rust was successfully recognised from nutrient
stressed and healthy plants. Overall performance using 5 wavebands was more than 99%.
Keywords: neural networks, self-organizing systems, plant stresses, plant diseases, data mining
Introduction
Pesticides are commonly sprayed uniformly over the field, whilst most disease infestations occur
in separate patches. Large ecological and financial benefits could be obtained if these patches could
be treated in a site-specific way, setting healthy areas aside from spray treatment. This can be done
by targeting pesticides only on those places in the field where they are needed. Similarly, fertilizer
applications could be adjusted to the site-specific nutritional need of the plant. Based on the
interference of spectral plant properties by such stresses, an optical device would allow disease
patches and nutrient demands to be identified and thus controlled.
Yellow rust (Puccinia striiformis f. sp. tritici) is an important disease of wheat and was chosen as
a model for study under the OPTIDIS project (EU project, QLK5-1999-01280). The pathogen is
wind-dispersed and can readily form disease patches, especially in the early stages of an
epidemic. Severe epidemics of Yellow rust can reduce yield by up to 7 t/ha.
The general response of reflectance spectra to different kinds of stresses have been investigated by
Carter and Knapp (2001) and Cibula and Carter (1992). Spectral reflectance characteristics of
leaves were shown to be highly correlated to their chemical composition. Lorenzen and Jensen
(1989), Polischuk et al (1997) and Sasaki et al (1998) succeeded in using spectral disease detection
on respectively barley, tomato and cucumber leaves. Masoni et al. (1996) pointed out the effect of
different mineral stresses on separate leaf spectral properties. In situ plant nitrogen status could be
estimated successfully by line-imaging spectrography (Dumont & De Baerdemaeker, 2001).
Reflectance data were normalized by division through reflectance at 775nm. Using 4 to 7 principal
components of the normalized reflectance dataset between 400 and 900nm, the authors could
predict the chlorophyll status with an error estimate around 10%. Pre-mapping of diseases and
stresses could also be achieved using air-borne systems. Spatial resolutions down to a few meters
are possible from satellites and to below 1 m from aircraft (Blakeman et al, 2000). Current
Precision Agriculture
425


---

commercial satellite sensing is probably not suitable for early disease detection (even if the
wavelengths at which data are collected were suitable) because of limitations in spatial resolution.
At best, satellite images can be useful by highlighting relatively large areas of disease or other
stresses in a crop which can then be checked by the farmer. In addition, revisit time and variability
in cloud cover could mean that even this simple information may not be available when required.
Aircraft mounted systems do not have these constraints and could be used when required. However,
data acquisition equipment would likely have to be faster, more sophisticated and more expensive
than for terrestrial vehicle-mounted systems.
The design presented is oriented towards a real-time pest/nutrient management system. The
proposed system is based on trained neural networks that can provide identification of the type of
stress that is present using as input previously unseen spectra.
Materials and methods
Fields, plants and material
Optical measurements of healthy and diseased plant canopies were made on May 29th 2001 at the
IACR, Rothamsted, UK. Optical measurements made in the best 3 patches of Yellow Rust infected
plants were compared with measurements in 3 control plots and a large area that had not received
the main fertiliser application (applied elsewhere 5 days earlier at 150kg/ha of Nitrogen).
Disease establishment
Yellow rust patches were established in 6 plots of winter wheat, 10 x 9m in size and surrounded
by 3m wide guard rows. Cultivation followed local (UK) commercial practice (Table 1), and
fungicides were applied to control other, non-target, diseases when appropriate.
Pots (10cm diameter) containing 6 winter wheat plants (cv. Madrigal) at the second leaf stage (GS
12) and growing in potting compost, were dusted with uredospores of P. striiformis, mixed with
10 parts talcum powder. The plants were then covered with transparent plastic cloches to maintain
a high humidity and were kept at 10°C. The cloches were removed after two days and the plants
were transferred to a glasshouse (14-20°C). The procedure was repeated 7 days after the first
inoculation to ensure that all plants would be well infected. Chlorosis was visible 15 days after the
first inoculation (sporulation after about two weeks). One pot of infected plants was planted at the
centre of each of the six field-plots on 14 March 2001, approximately three weeks after the first
inoculation. Similar uninoculated plots were used as a control. By 29 May, the inoculated plots had
clearly visible patches (plants with over 5% disease severity) of yellow rust approximately 2 to 3
m in diameter.
426
Precision Agriculture
Table 1. Cultivation of the yellow rust experiment (2001 harvest).
Cultivar
Madrigal
Seed rate (No/m2)
350
Sowing date
6 Oct. 00
Row spacing (cm)
12.5
Previous crop
Lupins
Basal Fungicide against non-target fungi
‘Unix’ (cyprodinil)


---

Spectral equipment and data acquisition
A SPECIM V9 Spectrograph was mounted at spray boom height (approx. 1m), projecting a
spectrum between 460-900nm for every single area of 0.65mm wide from a line on the canopy onto
the camera. This created a spectral image, with spectral and spatial axes. The length of the
measured line was 0.5 m and its width was 4 mm. A 13 mm 1:1.5 C-mount objective was used.
An irradiation reference of 50% reflectance (Spectralon SRS 50-010, 1.25” diameter, constant 50%
reflectance over the 300-2500 nm band) was placed at a constant vertical distance of 70 cm from
the objective. Measurements were done under ambient conditions. After data acquisition, 400
images were loaded.
Leaf recognition and selection
Leaf recognition was possible using a NDVI threshold (Normalised Difference Vegetation Index)
on the high spatial resolution image. The Normalised Difference Vegetation Index (NDVI), was
shown to be a good parameter for leaf detection (Rouse et al., 1974). The NDVI was calculated
following equation 1:
(1)
here NIR is the near infrared reflectance in the 740 to 760 nm band, and R is the red reflectance in
the 620 to 640 nm band. During the measurements the soil was completely covered by the canopies.
Only leaf spectra were taken. Diseased and nutrient stressed canopies show lower NDVI values.
This can be partly explained by the lower chlorophyll activity in the stressed plants. This will
enhance red reflectance and thus decrease the NDVI. Secondly, bare soil red reflection (much
higher than leaf reflection) will be better transmitted through the stressed leaves, and thus interfere
with the spectral reflectance calculation. To minimise soil interference, it was decided to set up the
spectrograph 10° from nadir view with backwards solar illumination. Spectra were sorted through
a high-pass filter of NDVI=0.4, thus filtering out soil spectra. This way soil and plant spectra were
effectively separated.
Normalization
Reflectance was calculated by dividing the leaf spectra by the spectralon reflection spectrum. This
resulted in a high amount of noise, because of the canopy architecture roughness. This noise was
reduced by a specific normalization procedure following equation 2:
(2)
with Normplant representing the normalized spectrum, refrefl as the mean reflection of the
spectralon and plantrefl as the reflection of the canopy with NDVI greater that 0.4. Negative
correlations were found for the visible band, and positive correlations for NIR band. This
illumination dependency was then eliminated by linear regression of the Normplant(λ) with
refrefl(λ) (equation 3). The ultimate normalized spectrum NewNormplant can then be calculated
as the spectral specific slope of this regression (equation 4)
Precision Agriculture
427
NIR
R
NDVI
NIR
R
−
=
+
 
900
450
900
450
( )
( )
( )
50%*
*
( )
( )
refrefl
plantrefl
Normplant
refrefl
plantrefl
λ
λ
λ
λ
λ
λ
λ
=
=
=


 
 


---

(3)
(4)
with a and b spectral specific regression coefficients. The regression coefficients were calculated
using only spectral data from the healthy control group.
Waveband selection and discrimination
In order to build an optical device that can recognise both nutritional and disease stress, it is
important to drastically reduce the number of wavebands used. This was done by reducing the
dataset to 21 variables which were the averaged reflection of 20nm wide wavebands. These were
normalized as described above and put through a stepwise variable selection procedure. In this way
the most discriminating combination of wavebands were used.
Neural Networks
The Self-Organizing Map (Kohonen, 1995) is a neural network (NN) that maps signals (x) from
a high-dimensional space to a one- or two-dimensional discrete lattice of neuron units (s). Each
neuron stores a weight (ws). The map preserves topological relationships between inputs in a way
that neighbouring inputs in the input space are mapped to neighbouring neurons in the map space.
The learning algorithm for the input weights is based on the original algorithm of Kohonen and is
formulated in equation (5).
(5)
Where ε and h are the learning rate and the Gaussian neighbourhood kernel respectively.
A way of using the SOM to find correlations between the data is to label the neurons of the SOM
using a different set than the training set and finding the best-matching-units (BMUs) for every
example in the testing set or labelling set.
Results and discussion
Winter wheat infected with Yellow Rust was successfully recognised from nutrient stressed and
control plants. Spectra were taken at 6 random plots around the field. The nutrient stressed plants
were lacking one week of fertilisation, meanwhile flag leaves of the infected plants were not
infected by Yellow Rust and the underlying leaf showed 5% area infestation. The high spectral
variability, caused by canopy architecture and different illumination levels, could be drastically
reduced using light intensity normalization. Discrimination results were enhanced by the use of a
spatial averaging window as wide as one plant. Using 5 wavebands of 20nm wide, it was possible
to achieve more than 99% correct recognition of each of the stress conditions and the healthy plants
(Table 2). Three wavebands were found to discriminate very well the normalised data when a
spatial averaging window of 300 pixels was applied. These were the 725, 680 and 475nm +/- 10
nm wavebands. Two additional wavebands were added, since they are needed for leaf recognition
using the NDVI estimation: 750 and 630nm +/- 10nm. A SOM with 28x17 neurons has been used
to classify the different waveband combinations shown in Table 1 as healthy, diseased and nitrogen
stressed. The vectors that have been stored as codebooks represent the median vectors for this
neuronal unit. The way these codebooks vary shows their topological relationship and in effect the
relationship between the different components of each codebook. The trained SOM with
codebooks presented for each unit is shown in Figure 1. The relation between the different
428
Precision Agriculture
( )
( )*
( )
( )
Normplant
a
refrefl
b
λ
λ
λ
λ
=
+
 
 
( )
( )
( )
( )
Normplant
b
NewNormplant
refrefl
λ
λ
λ
λ
−
=
  
)
w
(x
ǻw
(in)
s
(in)
s
−
= İh
 


---

components can be inferred from the shape of each codebook. The labelled SOM in Figure 2 shows
the different classified samples from the testing dataset. The labels of the different units
correspond to a majority voting procedure, which gives the label according to the class attribute
of the proportion of the hits. The best classification result when using three wavebands were
obtained with the 725, 750 and 680 nm +/- 10 nm combination. Detailed results that were obtained
using different waveband combinations are shown in Table 2. The inclusion of the band centred at
725nm affects the recognition performance dramatically since the nitrogen stress recognition
increased from 75% to 100%. Further, the disease detection (among healthy and nitrogen stressed
plants) increased from 84% to 97.4%. Additional to these increases in performance, one can
observe that the healthy plants recognition increased from 89% to 96%. Overall performance using
5 wavebands was more than 99%.
Precision Agriculture
429
 
 
Figure 1. Relation between selected wavebands on the SOM grid.The wavebands are ordered
according to discriminating power: 725, 750 and 680 +/-10 nm.


---

430
Precision Agriculture
Figure 2.Labelled SOM units associated with spectral patterns indicating disease,nutrient stress
and healthy canopies.The SOM has been labelled by using classified samples from the testing
dataset.The labels of the different units correspond to a voting procedure which gives the label
according to the class attribute of the proportion of the hits.D=diseased,N=Nitrogen stressed,
H= healthy control canopy.
 
 
 
H 
725nm 
630nm 
475nm 
750nm  
680nm 
H 
725 
630 
475 
750  
680 
H 
725 
630 
475 
750  
680 
H 
725 
630 
475 
750  
680 
H 
725 
630 
475 
750  
680 
N 
725 
630 
475 
750 
680 
N 
725 
630 
475 
750 
680 
N 
725 
630 
475 
750 
680 
N 
725 
630 
475 
750  
680 
N 
725 
630 
475 
750  
680 
D 
725 
630 
475 
750  
680 
D 
725 
630 
475 
750  
680 
D 
725 
630 
475 
750  
680 
D 
725 
630 
475 
750  
680 
D 
725 
630 
475 
750  
680 
Real H 
99.39 
 
98.1 
 
96.9 
 
94.36 
 
89.18 
 
0 
 
0 
 
0 
 
0.3 
 
3.96 
 
0.61 
 
1.91 
 
3.81 
 
5.34 
 
6.86 
Real N 
0 
 
 
0 
 
 
0 
 
 
0.9 
 
 
18.55 
 
 
100 
 
 
100 
 
 
00 
 
 
99.09 
 
 
75.79 
 
 
0 
 
 
0 
 
 
0 
 
 
0 
 
 
5.66 
Real D 
0.08 
 
1.68 
 
2.6 
 
8.94 
 
14.14 
 
0 
 
0 
 
0 
 
0 
 
1.83 
 
99.92 
 
98.32 
 
97.4 
 
91.05 
 
84.02 
Table 2. Different waveband combination classification results for simultaneous Nitrogen stress
(N), disease (D) and healthy (H) detection from field measurements on winter wheat canopies.
Results obtained using a Self-Organising Map.The percentages correspond to spectral images
being classified correctly when using a certain combination of wavebands.The bold figures show
the best result obtained when using three wavelengths and more specifically the 725, 750 and
680 nm +/- 10 nm wavebands.The crossed out figures in the first row indicate that the waveband
centred on this wavelength has not been used for the classification.


---

Conclusions
Field-based systems using reflectance sensors offer a method of disease and nitrogen stress
detection with enhanced spatial resolutions compared to aircraft- or satellite-systems. The design
presented is oriented towards a real-time pest/nutrient management system.
The proposed system does not require a built in spectral reference library but only the parameters
of the trained neural networks that can provide identification of the type of stress that is present
using, as input, previously unseen spectra.
Nutrient stressed canopies show very clear spectral differences with control and diseased
canopies. Diseased canopies however show high spectral variations, causing the necessity of spatial
averaging. This method offers the opportunity of building a robust decision algorithm for on-line
disease detection and spraying recommendation.
Acknowledgements
This work was performed as part of the OPTIDIS project (QLK5-CT1999-01280), which was
funded by the EC under the Quality of Life Programme - Framework V.
References
Blakeman RH, Bryson RJ, Dampney P. 2000. Assessing crop condition in real time using high resolution
satellite imagery. Remote sensing in agriculture. Aspects of Applied Biology 60 163-71.
Carter, G. A., and A. K. Knapp. 2001. Leaf optical properties in higher plants: linking spectral characteristics
to stress and chlorophyll concentration. American Journal of Botany 88(4) 677-684
Cibula, W. G. and G. A. Carter. 1992. Identification of a far-red reflectance response to ectomycorrhizae in
slash pine. International Journal of Remote Sensing 13 925-932
Dumont, K., and J. De Baerdemaeker. 2001. In field wheat nitrogen assessment using hyperspectral imaging
techniques. In: Proceedings of the 3rd European Conference on Precision Agriculture, G. Grenier and S.
Blackmore, eds., Agro Montpellier, France, p. 905-910
Kohonen, T., 1995. Self-Organizing Maps. Springer-Verlag, Berlin
Lorenzen, B., and A. Jensen. 1989. Changes in spectral properties induced in Barley by cereal Powdery
Mildew. Remote Sensing Environment 27 201-209
Masoni, A., Laura, E., and M. Mariotti. 1996. Spectral properties of leaves deficient in iron, sulphur,
magnesium and manganese. Agronomy Journal 88(6) 937-943
Polischuk, V. P., Shadchina, T. M., Kompanetz, T. I., Budzanivskaya I. G., and A.A., Sozinov. 1997. Changes
in reflectance spectrum characteristic of Nicotiana debneyi plant under the influence of viral infection.
Archives of Phytopathology and Plant Protection 31(1) 115-119
Rouse, J. W. Jr., Haas, R. H., Deering, D. W., Schell, J. A., and J.C. Harlan. 1974. Monitoring the Vernal
Advancement and Retrogradation (Green Wave Effect) of Natural Vegetation. NASA/GSFC Type III Final
Report, Greenbelt, MD., 371
Sasaki, Y., Okamoto, T., Imou, K., and T. Torii. 1998. Automatic diagnosis of plant disease-Spectral reflectance
of healthy and diseased leaves, Proceedings of 3rd IFAC/CIGR Workshop on Artificial Intelligence in
Agriculture, Makuhari, Chiba, 158-163
Precision Agriculture
431
