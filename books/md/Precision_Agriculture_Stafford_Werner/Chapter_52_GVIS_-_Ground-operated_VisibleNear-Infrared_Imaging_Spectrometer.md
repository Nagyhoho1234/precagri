# GVIS - Ground-operated Visible/Near-Infrared Imaging Spectrometer

*Source: Precision Agriculture (Stafford & Werner), pages 316-323*

GVIS - Ground-operated Visible/Near-Infrared Imaging
Spectrometer
P. Klotz1, H. Bach2 and W. Mauser1
1GTCO, Ground Truth Center Oberbayern, Geschw.-Scholl-Ring 3, 82110 Germering, Germany
2VISTA Geowissenschaftliche Fernerkundung GmbH, Gabelsbergerstr. 51, 80333 München,
Germany
p.klotz@gtco.de
Abstract
The condition of vegetation can be analyzed by using hyperspectral sensors. To cover large areas
and to obtain spatial coverage, it is necessary to use an imaging system. The ‘Ground-operated
Visible/Near-Infrared Imaging Spectrometer’ (GVIS) is designed to obtain vegetation parameters
and their spatial variability with high spatial and spectral resolution using a tractor as a vehicle. It
is therefore very flexible and cost-efficient to use. A fiber-optic system consisting of 16 aligned
lenses enables the perpendicular recording of hyperspectral reflectance of the surface under
observation. GVIS covers an area of 12 m in the across-driving direction with a spatial resolution
of 0.9 m and a spectral resolution of 8 nm in the range from 380 to 860 nm. A pilot project on
sugar-beet fields proved the functionality and the potential of the newly developed system for
precise monitoring of field variability. Analysis of the correlation between the hyperspectral
vegetation index CAI and crop yield showed a high correlation.
Keywords: remote sensing, imaging spectroscopy, chlorophyll absorption integral, yield
estimation, sugar beet
Introduction
The growing importance of precision farming and environmental monitoring requires new data
acquisition systems and techniques to obtain detailed information about the vegetation status. A
hyperspectral approach produces high-precision spectral reflectances to analyze the surface under
consideration. In contrast to common multi-spectral remote sensing systems like Landsat ETM,
SPOT or IKONOS, where spectral information is obtained in a few broad bands only, a
hyperspectral imaging spectrometer acquires continuous high-resolution reflectance spectra as
shown in Figure 1.
Precision Agriculture
315
 
 
Figure 1. Comparison between broadband and hyperspectral data.


---

The use of hyperspectral data provides the possibility of computing specific vegetation indices,
which rely on continuous spectral coverage and thus cannot be achieved by broadband data. For
discussion of the status of research see Oppelt, 2002.
Some projects exist already for hyperspectral remote sensing from airplanes or satellites (Bach et
al, 2003, Clevers, 1994). In contrast, the ‘Ground-operated Visible/Near-Infrared Imaging
Spectrometer’ (GVIS) is a ground-based system, which allows data acquisition at field sites by
using a tractor as a carrier platform. Besides the flexible and cost-efficient use of GVIS, another
advantage is the possibility to simultaneously record the reflectance of a reference panel, due to a
newly developed fiber-optic system. This method enables the derivation of vegetation reflectance
values without the need for atmospheric corrections and is therefore relatively independent of
atmospheric conditions. The collected data can be used as a basis for calibrating air- and space-
borne spectrometers, but the main purpose is the independent, fast and straightforward vegetation
analysis at field scale.
System set-up and specifications
Optical components
Air- or space-borne imaging spectrometers use one single lens to collect the incoming light. For
groundoperated sensors, the maximum distance between the surface and the sensor is limited to a
few meters and therefore a single lens could only observe a small area, depending on its field of
view (FOV). To cover a larger area, GVIS is equipped with special optical components. A custom
made fiber-optic system consisting of 16 aligned lenses enables the simultaneous perpendicular
recording of up to 12 m across the driving direction.
Each lens has a FOV of 25°. Working with a sensor height of 2 m results in a ground resolution of
about 0.9 m per lens. The fibers enter a spectrograph where the light is split up into its spectrum
and projected on the CCD of a camera. The system is designed to project the light of each fiber
on a separate area of the CCD so that the information is kept separated for each of the 16 fiber
sensors. The resulting image of one exposure is a hyperspectral line, consisting of 16 information
areas. Continuous measurements while driving the field produce a hyperspectral image of a 12 m
wide strip on the surface. To avoid shadowing effects, the driving direction is chosen in relation
to the sun, to admit direct sun light only from the back.
316
Precision Agriculture
Figure 2. Schematic design of the GVIS optical system.


---

Sensor specifications
GVIS uses a silicon based CCD. The resulting spectral range covers a range from 380 to 860 nm.
This range contains the complete visible as well as the near infrared region of the spectrum. It
includes the so-called ‘red edge’, an area of special interest to derive vegetation parameters. This
spectral region between 680 and 800 nm is characterized by a steep increase in the reflectance of
vegetation, caused by the chlorophyll content of the cells and the cell structure of the leaves. It can
be used to determine the condition of the plants (Bach, 1995; Oppelt, 2002).
GVIS divides the incoming light into 64 spectral bands with a spectral resolution of about 8 nm
and stores the data as 14 bit values (maximum digital number 16,384). Figure 3 shows a sample
of processed GVIS data.
Reference panel
The system provides the opportunity to use one or two optics to record the reflected light of a
reference panel. Knowing the reflectance behavior of the panel leads to a reference value for each
exposure, representing the amount of incoming light. It is therefore possible to compute the
reflectance of the vegetation by computing the ratio between the incoming light (reference value)
and the reflected light (measured vegetation value). This method assumes that there is no
atmospheric influence on the radiation between the reference panel and the surface under
observation. Therefore this procedure can only be used with ground-based sensors. In contrast to
air- or space borne spectrometers, where complex and generalizing atmospheric corrections have
to be applied to arrive at the reflectance values, this approach offers an easy and accurate solution.
During the field campaign in 2001, grey coated, matt-finished aluminium panels were used. The
reflectance of the calibration panels was determined by using a halogen lamp and BaSO4 as
reference standard in an optics lab of the Dept. of Earth and Environmental Sciences of LMU
Munich.
Precision Agriculture
317
Figure 3.GVIS sample data:sugar-beet reflectance spectrum,64 bands with a spectral resolution
of 8nm.


---

Additional components
DGPS
The reflectance data measured by GVIS are combined with additional information. Besides the
exact recording time, camera parameters and tractor driving speed, the system also registers
geographic coordinates for each exposure. For this purpose GVIS is equipped with a differential
global positioning system (DGPS). These data allow the exact localization of the measurements
and the integration of the results into a geographic information system (GIS). The DGPS works
with an accuracy of about 1 to 2 m.
Software
Prior to data acquisition the system settings are modified with the help of the controlling software
to match the actual conditions. The software includes features to check the real-time CCD status
and to display the current results. To prevent underexposure or saturation, the exposure time can
be adjusted according to the intensity of the reflected radiation. Also the sampling rate is set to
match the tractor driving speed.
Data processing
As with every sensor, GVIS requires post-processing of the recorded data to eliminate systematic
errors. Correction factors have been acquired to handle dark current noise, the ‘smile effect’ and
sensor irregularities.
The dark current shows a spatial distribution due to CCD-readout-behavior, but the variations are
below 0.1% of the value range, so that a fixed dark current correction value was applied.
The smile effect and a wavelength shift cause a slight wavelength displacement (below one band).
Procedures have been developed to quantify this errors and to develop adjustment values for each
CCD element.
Sensor irregularities are caused mainly by different fibre lengths and sensitivity differences within
the CCD. Registering all these effects is done by measuring radiation inside an integrating sphere.
The resulting signal to noise ratio (SNR) for GVIS after applying all corrections properly is
computed to be 68 dB (approx. 1:4800).
Vegetation indices
After post-processing, the data show the spectral signatures of the recorded targets (see Figure 3)
and can be used to analyze plant types, conditions and properties. A common method is the use of
spectral vegetation indices. Besides the widespread indices such as NDVI, which rely on
broadband sensors, the hyperspectral approach allows quantification of the strength of the
plant chlorophyll absorption through methods like spectral enveloping.
The Chlorophyll Absorption Integral (CAI) is based on this technique. The CAI derives the
chlorophyll content by measuring the area between a straight line connecting two opposite points
of chlorophyll absorption and the chlorophyll absorption itself (Oppelt & Mauser, 2001 a, b).
Figure 4 illustrates the principles of the CAI determination.
Further computed indices include the ‘red edge inflection point’ (REIP) by fitting an inverted
Gaussian model (Bonham-Carter, 1988) and the ‘optimised soil-adjusted vegetation index’
(OSAVI) (Rondeaux, 1996).
318
Precision Agriculture


---

Field experiment
The GVIS concept was tested during a field experiment on sugar beet monitoring in western
Germany on August 15th, 2001. Covering 1 ha within 30 minutes, the system recorded about 1 GB
of hyperspectral data. GVIS was able to monitor the variability within the fields with a spatial
resolution of below 1x1 m and a radiometric resolution of 14 bit.
The processed data were transformed into different vegetation indices and compared with ground
truth measurements. Special plant treatments were applied to some areas in the GVIS test field, to
analyze the specific reflectance behavior of the plants. Four trials with equal conditions were used
to simulate leaf loss due to hail or plant diseases. Therefore the leaf area was reduced by cutting
40% or 70% of the leaves at different times within the vegetation period. The reflectance spectra
(mean value of 6 x 2m2 per trial) and the computed vegetation indices for all leaf reduction trials
and one control trial are shown in Figure 5.
The leaf reduction of 70% in July resulted in higher reflectance values in the visible region due to
the higher amount of ground reflectance. The other spectra were very similar in this wavelength
range, but showed significant differences in the near infrared.
Precision Agriculture
319
 
Figure 4. Principles of CAI measurements (Oppelt, 2002).
 
Figure 5. left: Spatial illustration of GVIS measurements of the sugar beet test sites. right:
Reflectance spectra and computed vegetation indices.Acquisition date: 15.8.2001.


---

Yield data from the test sites within the sugar beet field showed a high correlation with the CAI
values derived from GVIS measurements (R2=0.89). The results of the corresponding regression
between yield and CAI measurements is shown in Figure 6. The linear relation between yield,
which was measured 6 weeks after the CAI measurements and the high degree of determination
is clearly visible. The potential of the CAI is additionally emphasized by the significant lower
correlation results with yield of the OSAVI (R2 = 0.47) and the REIP (R2 = 0.57).
Further evaluation approaches are shown in the work of Oppelt (2002) and Oppelt and Mauser
(2001a, b), where a correlation of CAI values with the plant chlorophyll and nitrogen content was
analyzed.
Conclusion
GVIS is a high precision hyperspectral imaging sensor, designed for ground-based measurements
at field scale. The system advantages are in particular the flexible and cost efficient use of a tractor
as carrier platform, the perpendicular and therefore very precise measurements of reflectance and
the simultaneous recording of reference data. First field application proved the potential of the
concept of high resolution spatial and spectral measurements and the use of hyperspectral
vegetation indices such as the CAI. Yield estimations based on the CAI show promising results,
but further measurements are required to prove the reliability and applicability of these results.
Acknowledgements
This project was funded by the ‘High Tech Offensive Zukunft Bayern’.
We gratefully acknowledge ground truth and sugar beet treatment provided by Strube-Dieck-mann
GmbH, Nienstädt.
References
Bach, H. 1995. Die Bestimmung hydrologischer und landwirtschaftlicher Oberflächenparameter aus
hyperspektralen Fernerkundungsdaten. (Determination of hydrological and agricultural surface parameter
using hyperspectral remote sensing data) Münchener Geographische Abhandlungen, Reihe B, Band 21
Bach, H., Mauser, W., Schneider, K. 2003. The use of radiative transfer models for remote sensing data
assimilation. In: Proceedings of the 4th European Conference on Precision Agriculture, ed. J V Stafford,
Wageningen Academic Publishers, The Netherlands.
320
Precision Agriculture
Figure 6. Correlation between CAI measured on trials on 15.08.2001 and yield data collected
at the end of the growing season on 27.09.2001.


---

Bonham-Carter, G.F. 1988. Numerical procedures and computer program for fitting an inverted gaussian
model to vegetation reflectance data. Computers & Geosciences 14 (3) 339-356
Clevers, J. 1994. Imaging spectrometry in agriculture II - plant vitality and yield indicator, Imaging
spectrometry as a tool for environmental observations, Hill, J. & Megier, J (Eds.), ECSC, EEC,EAEC,
Brüssel und Luxemburg, pp. 193-220
Oppelt, N. 2002. Monitoring of plant chlorophyll and nitrogen status using the airborne imaging spectrometer
AVIS. 
Ph.D. Thesis 
Faculty 
for 
Geosciences 
LMU, 
München, 
www.geographie.uni-
muenchen.de/Internetseiten/Mitarbeiter/Lehrpersonal/
Oppelt/dissertation.pdf
Oppelt, N.; Mauser, W. 2001a. The chlorophyll content of maize (Zea Mays) derived with the airborne imaging
spectrometer AVIS. In: Proceedings of 8th international symposium “Physical measurements & signatures
in remote sensing”, 8-12 January, Aussois, France, pp.407-412
Oppelt, N.; Mauser, W. 2001b. Derivation of the chlorophyll content of maize. International workshop on
spectroscopy application in precision farming, 16-18 January, Freising, Germany, pp.52-56.
Rondeaux, G., Steven, M., Baret, F. 1996. Optimization of soil adjusted vegetation indices.Remote Sensing
of Environment 55 95-107
Precision Agriculture
321
