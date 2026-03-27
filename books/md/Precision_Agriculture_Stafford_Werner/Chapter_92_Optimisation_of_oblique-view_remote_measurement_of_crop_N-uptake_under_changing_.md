# Optimisation of oblique-view remote measurement of crop N-uptake under changing irradiance conditions

*Source: Precision Agriculture (Stafford & Werner), pages 574-579*

Optimisation of oblique-view remote measurement of crop 
N-uptake under changing irradiance conditions
S. Reusch
Hydro Agri, Research Centre Hanninghof, Hanninghof 35, D-48249 Dülmen, Germany
stefan.reusch@hydro.com
Abstract
A method was developed to optimise ground-based oblique-view remote measurement of N-uptake
under changing irradiance conditions. The method consists of two elements: a special viewing
geometry and an optimised vegetation index, both chosen in order to minimise disturbing
irradiance effects. Regarding the viewing geometry, it is shown that multiple simultaneous
measurements into two or more directions can largely reduce errors induced by changing solar and
view azimuth angles. Vegetation indices were then calculated and ranked according to both their
capability to predict N-uptake and their insensitivity towards changes in daily irradiance. Results
show that ratio vegetation indices with appropriately chosen wavelengths are much better
predictors of crop N-uptake than more commonly used indices such as the Infrared-to-Red-Ratio,
the NDVI or the Red-Edge-Inflection Point.
Keywords: remote sensing, nitrogen, oblique-view, vegetation index, wheat.
Introduction
Several spectral indices have been successfully related to crop biomass (Plummer, 1988; Todd et
al., 1998), chlorophyll production and nitrogen uptake (Jensen and Lorenzen, 1990; Fernández et
al.,1994; Gilabert et al., 1996; Takebe et al., 1990). In particular, indices that provide information
on site-specific N-uptake are regarded to be essential for variable fertilizer application. However,
most of these data have been acquired at nadir view and under optimum irradiance conditions, i.
e. around solar noon and/or with clear skies. This may be appropriate for aerial and satellite
imaging, however difficulties will be encountered when routine ground-based measurements are
considered. In such cases an oblique viewing geometry is much more practical because it avoids
the need for long booms to place the spectral sensor out of the shade of the vehicle.
To reliably measure N-uptake from an oblique view throughout a day with changing irradiance, two
steps were taken: first, a special viewing geometry was designed to suppress solar azimuth effects
on the reflectance spectrum and second, the spectral index was optimised to be as insensitive as
possible to remaining solar zenith and cloudiness effects while being as sensitive as possible to N-
uptake.
Non-nadir viewing geometry
Typically, at an oblique view strong effects of the relative azimuth angle between the solar and the
viewing direction are observed (Kimes, 1983; Shibayama and Wiegand, 1985). These effects can
be visualized and quantified using the PROSPECT (Jacquemoud and Baret, 1990) and SAIL
(Verhoef, 1984) leaf and canopy reflectance models (Figure 1 open squares). However, simulations
with the canopy reflectance model also show that these effects can be drastically reduced if the
oblique measurements are made in two or more azimuth directions symmetrically and
simultaneously. Figure 1 (open triangles) shows that with measurements made in four directions
(and an azimuth angle of 90° between each two) solar azimuth effects can almost be removed.
Precision Agriculture
573


---

Optimisation of the spectral index
Although the azimuth effects were successfully removed using the multiple direction viewing
geometry, the reflectance spectra were still affected by the solar zenith angle due to the non-
Lambertian reflectance of the canopy. To quantify this effect, two sets of reflectance spectra were
acquired. The first dataset (referred to as “signal”) contained reflectance data from canopies with
different N-uptake. The second dataset (referred to as “noise”) contained data that were acquired
continuously under changing irradiance conditions on the same spot of an average canopy across
the whole growing period. Spectral indices were calculated from the reflectance spectra and these
were linearly related to N-uptake using the “signal” dataset. The same spectral index was calculated
from the “noise” dataset and transformed into N-uptake using the linear regression previously
derived. The performance of each spectral index was characterised using the average daily standard
deviation of the predicted N-uptake calculated from the “noise” dataset. The lower this standard
deviation, the less sensitive the spectral index is to irradiance changes and the more suitable it
becomes for remote N-uptake measurement.
The “Signal” dataset
In the year 2001, two varieties of winter wheat (cv. Drifter and Batis) were grown at five seed
densities (60, 90, 120, 240 and 360 seeds/m2) and four rates of N application (soil mineral N only,
110, 180 and 300 kg/ha available N). The experiment was replicated four times. This experimental
layout was applied to two different fields close to Dülmen, Germany.
Spectral measurements from 450 nm to 900 nm were taken in 10 nm steps during tillering and stem
elongation using two diode-array spectrometers. One spectrometer was measuring the crop from
an oblique view angle of 60°. Irradiance conditions were simultaneously measured by a second
spectrometer attached to a cosine-corrected diffuser. On each plot, measurements were taken from
four directions and the data were averaged in order to minimise solar azimuth effects (see above).
During spectral measurements, crop samples were collected and analysed for aboveground N-
uptake.
574
Precision Agriculture
0
90
180
270
360
solar azimuth (with respect to the viewing direction)
16
18
20
22
24
26
28
30
32
IR/R ratio
single
double (180°)
quad (90°)
THETA_S = 60°
THETA_O = 60°
CHL = 60 µg/cm²
LAI = 3
view zenith
angle = 60°
number of simultaneous
measured directions an
angle between each of 
them
Figure 1. Effect of solar azimuth on IR/R ratio from measurement made in multiple directions.
The data was simulated using PROSPECT/SAIL reflectance model.


---

The entire dataset consisted of 432 measurements, taken at two growth stages (GS 31 and GS 39),
from two varieties, two locations, five seed densities and four different N rates. The relationship
between Infrared-to-Red-ratio and N-uptake is shown in Figure 2.
The “Noise” dataset
A diode-array spectrometer was attached to a four-armed light fibre. The open ends of the fibre
were pointed to four directions with 90° angles between each and at 60° from nadir. As before, a
second spectrometer was fitted to a cosine-corrected diffuser to simultaneously correct for changes
in irradiance.
This device was fixed at a height of approximately three meters above a commercial wheat field.
It collected reflectance spectra continuously every two minutes from April 19th to June 1st, 2002.
The crop was in GS 30 at the beginning and in GS 39 at the end of the measurement period.
Excluding data measured at solar elevations below 25°, a total of 11,959 reflectance spectra (450-
900 nm in 10 nm steps) were collected in 44 days, with different irradiance conditions.
Definition of “index performance”
The “performance” of a spectral index is described by two parameters:
1. the linear coefficient of determination (r2) between the index and the N-uptake, derived from
the “signal” dataset. A high r2 value is regarded as a prerequisite for a certain index to
accurately predict the N-uptake.
2. The average daily standard deviation (SD) of the predicted N-uptake in the “noise” dataset. A
low SD value would indicate that the index is insensitive to changing irradiance conditions.
Optimisation results
Two-wavelength ratio vegetation indices
Two-wavelength ratio vegetation indices R(λ2)/R(λ1) are the simplest and most widely used spectral
indices. The measured reflectance data was scanned for index performance by comparing all
Precision Agriculture
575
0
50
100
150
200
250
N-uptake /(kg/ha)
0
10
20
30
40
Infrared-to-Red ratio
GS 31
GS 39
Y = 0.145 * X + 7.61, r² = 0.575
Figure 2.Relationship between N-uptake and Infrared-to-Red ratio (R800/R680) derived from the
“signal” dataset.


---

possible wavelength combinations (λ1, λ2) from 450 nm to 900 nm in 10 nm steps. Figure 3 shows
the resulting coefficient of determination of all ratio indices and the N-uptake.
The highest r2 values occur if one wavelength is taken from the red-edge domain (700-750 nm)
and the other from the near infrared (> 750 nm).
Figure 4 displays the average daily standard deviation of N-uptake prediction for all ratio vegetation
indices. Indices with r2 ≤0.7 (see figure 4) were excluded because they are regarded to be less
576
Precision Agriculture
500
600
700
800
900
Wavelength 1 /nm
500
600
700
800
900
Wavelength 2 /nm
0.0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
0.8
r²
 
Figure 3.Matrix of the coefficient of determination (r2) between a ratio vegetation index and the
N-uptake.
500
600
700
800
900
Wavelength 1 /nm
500
600
700
800
900
Wavelength 2 /nm
4.0
4.5
5.0
5.5
6.0
6.5
7.0
7.5
8.0
8.5
9.0
SD/
(kg N/ha)
 
Figure 4.Average daily standard deviation of N-uptake calculated from ratio vegetation indices.
Only indices with r2 > 0.7 are included.


---

suitable for N-uptake determination. The lower the value in the graph, the less sensitive the index
is against irradiance changes.
Comparison of spectral vegetation indices
Table 1 summarises the comparative data for some vegetation indices. For comparison, the standard
NDVI and the Red-Edge Inflection Point (calculated after Guyot et al., 1988) are also shown. It
can be seen that the Infrared-to-Red ratio is not a very good basis for remote N-uptake
measurement. The coefficient of determination r2 is relatively low and the prediction is strongly
affected by changes in irradiance (high SD value). Other simple ratio indices show much higher
r2 values and/or much lower standard deviations. For example, the standard Infrared-to-Green ratio
vegetation index performs better in this respect. The ratio index R830/R740 is regarded as a good
candidate with a high r2 value and approximately 1/3 of the irradiance sensitivity compared to the
Infrared-to-Red ratio. Figure 5 shows the explicit relationship between this index and the N-uptake.
Precision Agriculture
577
Table 1. Performance parameters for some spectral indices. High coefficients of determination
(r2) and low irradiance-induced standard deviations (SD) indicate a good index performance.
Index
Description
r2
SD/(kg N/ha)
R800/R680
standard IR/R ratio
0.575
12.6
R800/R550
standard IR/G ratio
0.754
7.53
R860/R740
optimum r2 (from figure 3)
0.850
5.67
R740/R830
optimum SD (from figure 4)
0.827
4.20
R830/R740
“compromise” example
0.845
4.28
(R800-R680)/(R800+R680)
standard NDVI
0.400
1.991
((R780+R670)/2-R700)/(R740-R700)
Red-edge-inflection point
0.776
5.97
1Meaningless because of curvilinear relationship and low r2
0
50
100
150
200
250
N-uptake /(kg/ha)
1.1
1.2
1.3
1.4
1.5
1.6
R830/R740
GS 31
GS 39
Y = 0.00207 * X + 1.16, r² = 0.845
 
Figure 5. Relationship between an optimised ratio vegetation index and N-uptake.


---

The low r2 value of the NDVI is mainly due to strong saturation effects at medium and high N-
uptakes (data not shown), which makes it unsuitable for N-uptake estimation at these conditions.
The Red-Edge Inflection Point performs better than standard ratios, but worse than optimised two-
wavelength indices.
Conclusion
It was shown that an appropriate choice of a spectral vegetation index is essential for good
predictions of a wheat crops aboveground N-uptake. “Standard” vegetation indices like the
Infrared-to-Red ratio or the Infrared-to-Green ratio can be used, but are not optimal with respect
to prediction quality and robustness against irradiance effects. Other simple two-band ratio
vegetation indices can predict the N-uptake more accurately and are more insensitive to changes
in irradiance.
In principle the discussed optimisation procedure is not restricted to two-band reflectance ratios.
Any spectral index could be ranked for its prediction quality and robustness to changing
irradiance conditions. However, the optimisation process will be much more complex in that case
as an unlimited number of wavelength combinations may be considered.
References
Fernández, S., Vidal, D., Simón, E. and Solé-Sugranes, L. 1994. Radiometric characteristics of triticum
aestivum cv. Astral under water and nitrogen stress. International Journal of Remote Sensing, 15(9): 1867-
1884.
Gilabert, M. A., Gandía, S. and Meliá, J. 1996. Analyses of Spectral-Biophysical Relationships for a corn
canopy. Remote Sensing of Environment, 55:11-20.
Guyot, G., Baret, F. and Major, D. J. 1988. High spectral resolution: Determination of spectral shifts between
the red and the near infrared. International Archives of Photogrammetry and Remote Sensing, 11:750-760.
Jacquemoud, S. and Baret, F. 1990. PROSPECT: A model of leaf optical properties spectra. Remote Sensing
of Environment, 34:75-91.
Jensen, A. and Lorenzen, B. 1990. Radiometric estimation of biomass and nitrogen content of barley grown
at different nitrogen levels. International Journal of Remote Sensing, 11(10): 1809-1820.
Kimes, D. S. 1983. Dynamics of directional reflectance factor distributions for vegetation canopies. Applied
Optics, 22:1364-1372.
Plummer, S. E. 1998. Exploring the relationships between leaf nitrogen content, biomass and the near-
infrared/red reflectance ratio. International Journal of Remote Sensing, 9(1): 177-183.
Shibayama, M. and Wiegand, C. L. 1985. View azimuth and zenith, and solar angle effects of wheat canopy
reflectance. Remote Sensing of Environment, 18:91-103.
Takebe, M., Yoneyama, T., Inada, K. and Murakami, T. 1990. Spectral reflectance ratio of rice canopy for
estimating crop nitrogen status. Plant and Soil, 122(2):295-297.
Todd, S. W., Hoffer, R. M. and Milchunas, D. G. 1998. Biomass estimation on grazed and ungrazed rangelands
using spectral indices. International Journal of Remote Sensing, 19(3):427-438.
Verhoef, W. 1984. Light scattering by leaf layers with application to canopy reflectance modelling: The SAIL
model. Remote Sensing of Environment, 16:125-141.
578
Precision Agriculture
