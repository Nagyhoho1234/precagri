# Correcting the effects of field of view and cloud in spectral measurements of crops in the field

*Source: Precision Agriculture (Stafford & Werner), pages 652-657*

Correcting the effects of field of view and cloud in spectral
measurements of crops in the field
Michael D. Steven
University of Nottingham, School of Geography, Nottingham NG7 2RD, UK
Michael.Steven@nottingham.ac.uk
Abstract
This study compared spectroradiometer measurements of field plots of winter-wheat made with
wide- and narrow-angle sensors and with the crop canopy shaded to simulate the effect of cloud
cover. Both wide-angle and shaded spectral data were significantly higher than narrow-angle
measurements in sunlight, but angle and shading had no significant effect on the ability to measure
canopy density. A model was developed to reconstruct the narrow-angle sunlit spectrum from wide-
angle or shaded data. Spectra reconstructed from shade were reasonably accurate, but
reconstructions from wide-angle data failed at low leaf area index. The ability to correct for shade
is essential to account for cloud cover variations, but angle effects are less critical and can be
accounted for by recalibration.
Keywords: spectral reflectance, field-of view, cloud shadow tractor-mounted sensors.
Introduction
The practice of precision agriculture requires the deployment of accurate and reliable crop
monitoring techniques to provide information on the spatial variations in key agronomic
parameters. Valuable data on the state of the crop canopy is offered by remote sensing. Steven and
Millar (1997) showed that spectral indices derived from SPOT satellite data were able to account
for about half of the variance in the yield of a variety of crops. However, while satellite data provide
useful strategic information on within-field variability for future planning, data acquisition may
not be sufficiently reliable for tactical monitoring, where information is used to guide management
operations on a specific crop. Tractor-mounted sensors are much less dependent on weather, but
any application of measurements made from tractors must take into account the particular problems
of this mode of measurement.
Spectral measurements made in the field depend not only on the characteristics of the surface being
measured, but also critically on the illumination conditions at the time and on the instrumental
configuration and procedures applied in the measurement. The reflected light from the canopy has
different characteristics at different viewing angles. At large incidence angles, the scene will appear
to be fully vegetated, even when leaf area index (LAI) is small, whereas the nadir (vertically
downward) view will show a greater proportion of soil. A sensor with a wide instantaneous field
of view (IFOV) therefore receives a larger proportion of its signal from the foliage. Conversely,
canopy reflectance is also affected by the directional characteristics of the source of illumination.
At low solar elevations, more light is intercepted by the foliage and less by the soil and when the
sun is obscured by cloud, the diffuse illumination has different geometric characteristics to those
of the direct beam. The differences caused by these effects depend both on the leaf area index (with
greatest sensitivity in the LAI range 1-3) and on the leaf angle distribution, being greater for
vertical leaves and less for horizontal leaves (Steven, 1998). The change caused by cloud will also
depend on solar elevation and on the spectral characteristics of the soil relative to those of the
vegetation. If tractor-mounted sensors are to be used during normal operations in the field, it will
Precision Agriculture
651


---

be essential to correct for these effects. The aim of this study was therefore to quantify the effects
of angle of view and cloud by direct empirical comparisons on winter wheat.
Materials and methods
Ten experimental plots of a nitrogen trial in winter wheat at Terrington St Clements, UK (52.8°N,
0.3°E) were selected for this study. The plots were fertilised at 5 different rates, from 0 to 320 kg
ha-1 in split applications on 5 April, 19 April and 9 May 2001, applied on top of an average of 54
kg ha-1 found available in the soil on30 March. This regime provided a wide range of canopy covers
on a single date.
The field study was conducted on 23 May 2001. Sky conditions were sunny with only occasional
thin patches of cirrus. Spectral measurements were made every 2 nm from 400 to 850 nm with a
Licor LI-1800 spectroradiometer. Measurements were generally made from a working height of
about 1.2 m at about 1 m from the edge of the plot, facing into the sun to avoid shading the target
area. To investigate the effects of field of view, an aperture restrictor device was constructed. The
IFOV of the spectroradiometer sensor head is hemispherical, but with the device fitted on top, the
uptake of light was restricted to a cone of half-angle approximately 23°. A calibrated PTFE panel
was used as the field reference for the narrow IFOV and used to determine absolute reflectance.
To investigate cloud effects, a shading device approximately 1.5 x 1.5m was made of white cotton
fabric supported on two poles. In operation, this was held vertically on the sunward side to shade
the measured patch of canopy. Although the spectral balance of the shade produced in this way is
not the same as for a true cloud, this factor is fully accounted for in the PTFE calibration procedure.
Four repeat sets of measurements were made at evenly spaced locations in each plot. Two reference
measurements were made for each set of four target measurements. Data collection took about 20
minutes per plot, with the whole sequence, including setting up and moving between the ten plots,
accomplished between 0959 to 1411 GMT.
Results and discussion
Leaf area index (LAI) in the plots varied from 0.6 to 3.0 and was used to estimate ground cover,
c%, as
c% = 100(1-e -0.7LAI)
(1)
where 0.7 is a leaf area projection coefficient typical of cereal crops (Monteith and Unsworth,
1990).
The Normalised Difference Vegetation Index (NDVI) was determined from values of spectral
reflectance ρ at 800nm (IR) and 680nm (red).To reduce noise, the reflectance values were averages
of 30nm about the nominal wavelength. The formula for NDVI is as follows:
(2)
NDVI is closely correlated with ground cover with all measurement configurations (figure 1).
Coefficients of determination r2 were 0.95 for the wide IFOV, 0.94 for the narrow IFOV in sunlight
and 0.92 shaded. The values converge at high cover density and the slope is shallower with the
wide-angle and the shaded measurements, but there is no loss in the ability of the index to predict
cover.
652
Precision Agriculture
(
)
(
)
red
IR
red
IR
NDVI
ρ
ρ
ρ
ρ
+
−
=
  
 
 
 
 


---

Measured spectra for a typical plot are shown in figure 2. Large and consistent differences in
spectral reflectance with measurement configuration are apparent, particularly in the near-infrared:
measurements made with a wide IFOV were up to 60% higher on average than those with a narrow
IFOV and measurements in shade were up to 40% higher than in bright sunlight. The high
frequency data fluctuations, particularly at the extremes of the wavelength range in the shaded
spectra, are due to instrumental noise, which becomes more important when light levels are
reduced by restricting the field of view or by shading.
To determine the relationship between these spectra, the effect of instrument IFOV and shading was
modelled in terms of what the instrument “sees” with each configuration. If we assume that the
surface consists of three components:
Leaf - with reflectance ρL, occupying a fraction fL of the scene
Soil - with reflectance ρS, occupying a fraction fS
Shade - areas (of leaf or soil) with reflectance 0, occupying a fraction f0
where fL + fs + f0 = 1
(3)
The signal V measured by the narrow IFOV sensor can then be expressed as
V = ρL  fL +  ρS  fS
(4)
where ρL and ρS are reflectances of leaf and soil respectively. It is assumed that to a first
approximation, these reflectances are independent of viewing angle. An increase of IFOV will
always increase fL relative to fS, because larger angles decrease the chance of light penetrating
through the canopy from the soil. With sufficient leaf area, the soil ceases to be visible at some
Precision Agriculture
653
0.00
0.20
0.40
0.60
0.80
1.00
1.20
0
20
40
60
80
100
120
Cover
NDVI
Wide IFOV
Narrow IFOV
Shaded
Figure 1.The effect of measurement configuration on NDVI as a function of crop cover (%):black
diamonds - wide IFOV; open squares - narrow IFOV; black triangles - shaded.


---

angle towards the horizon. Therefore, we can suppose that the wide IFOV measurement can be
approximated as a weighted average of the value measured at nadir by a narrow IFOV instrument
and a signal dominated entirely by foliage, i.e. ρL. For the wide IFOV cosine head measurement,
the value measured then becomes:
V’ =
Ω(ρL  fL + ρS  fS ) + (1-Ω)βρl
=
ΩV + (1-Ω)βρl
(5)
Where Ωis a coefficient (≤1) that accounts for the relative weights of the nadir and the large angle
component. The value of ρL was estimated at each wavelength by fitting the measured reflectance
values as a function of percentage ground cover (c%). By trial and error it was found that
extrapolating to a cover of 100% with an exponential function from the wide-angle measurements
yielded an estimate of ρL that performed best in subsequent analysis. The coefficient β (also ≤1)
is applied to ρL to account for the fact that the view towards the horizon contains a component of
shade, so that the signal from this region is less than would be obtained purely from foliage. β also
accounts for any systematic error in the value of ρL. Equation 5 can then be expressed as:
V’/ ρL  = ΩV / ρl + (1-Ω)β
(6)
This formulation separates the wavelength dependence in V, V’ and ρL from the angular
dependence which is incorporated in the coefficients Ωand β. Similar geometrical arguments can
be applied to derive a linear relationship between the shaded and sunlit measurements, but with
different coefficients.
Normalising the measurements to the value of ρL generated a result approximating to a straight line
as predicted by equation 5. Residual spectral dependence was still apparent with the field of view
analysis, but was very low for shading. The coefficients determined from the slopes and intercepts
of V’/ ρL against V/ρL were then used to reconstruct spectra as measured in the standard
configuration (narrow IFOV, sunlit) from measurements made under non-standard conditions (wide
654
Precision Agriculture
0
0.1
0.2
0.3
0.4
0.5
400
450
500
550
600
650
700
750
800
850
900
Wavelength nm
Reflectance
Wide IFOV
Shaded
narrow IFOV
from wide
from shaded
Figure 2. Spectral measurements for plot 5 (LAI = 3.0). The labels “from ...” indicate a
reconstruction of the measured “narrow IFOV” spectrum from wide angle or shaded data.


---

IFOV in sun, or narrow IFOV in shade). Reconstructed spectra based on this approach are shown
for selected plots in figures 2 and 3.
Although the reconstructed spectra approach the values measured under standard conditions, the
errors of spectral reconstruction were quite large. In general, the results show that the standard
conditions could be reproduced reasonably well from the shaded measurements, but there were
larger errors when attempting to convert from wide IFOV to narrow IFOV. In relative terms
((reconstructed - standard)/standard), the root mean squared error for estimating from wide IFOV
was about 15-25%, while estimation errors from shade were 10-15%. However, reconstruction
from wide IFOV sometimes generated not just inaccurate, but unrealistic spectra when LAI was
low (figure 3).
Conclusion
The results of this analysis indicate that reconstruction of standard sunlit spectra from
measurements made in shade is possible and that reasonable accuracy can be achieved. This ability
is essential in the context of using tractor-mounted sensors for precision farming, because the crop
must be measured in a range of weather conditions. However, reconstruction of standard, narrow
IFOV measurements from wide-angle measurements is more problematic and has not been
established with sufficient precision for application. This limitation is less critical to the
establishment of sensing techniques in precision farming: it affects the ability to apply the findings
of previous studies directly; but as figure 1 demonstrates, both wide and narrow IFOV
measurements exhibit similar relationships with key canopy parameters. Functional relationships
established in previous studies with narrow IFOV instruments can therefore be expected to apply
with wide IFOV, but the forms and coefficients of these relationships will have to be recalibrated
by experiment.
Precision Agriculture
655
0
0.1
0.2
0.3
0.4
0.5
400
450
500
550
600
650
700
750
800
850
900
Wavelength nm
Reflectance
Wide IFOV
Shaded
from wide
narrow IFOV
from 
shaded
Figure 3. Original data and reconstructions for plot 10 (LAI = 1.0) - details as figure 2.


---

Acknowledgements
I thank John Carpanini for help with the fieldwork and Jeremy Wiltshire and Alan Gay for the use
of the LI-1800 spectroradiometer and for supplying leaf area and other ancillary data. The work
was supported by a grant from MAFF and HGCA under the SAPPIO Link scheme.
References
Monteith, J.L. and M.H. Unsworth, 1990. Principles of Environmental Physics. 2nd edition, Edward Arnold,
London.
Steven, M.D. 1998 The sensitivity of the OSAVI vegetation index to Observational Parameters. Remote
Sensing of Environment 63 49-60
Steven, M.D. and C. Millar, 1997. Satellite monitoring for precision farm decision support, In: Proceedings
of the 1st European Conference on Precision Agriculture, Ed. J.V. Stafford, , Bios Scientific Publishers,
Oxford, UK pp 697-704.
656
Precision Agriculture
