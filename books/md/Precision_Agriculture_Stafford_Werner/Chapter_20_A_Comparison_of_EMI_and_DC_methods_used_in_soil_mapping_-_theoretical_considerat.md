# A Comparison of EMI and DC methods used in soil mapping - theoretical considerations for Precision Agriculture

*Source: Precision Agriculture (Stafford & Werner), pages 122-129*

A Comparison of EMI and DC methods used in soil mapping -
theoretical considerations for Precision Agriculture
M. Dabas1 and A. Tabbagh2
1GEOCARTA, 16 rue du Sentier, 75002, Paris, France
2University Paris VI, UMR7619 Sisyphe, Boîte 105, 75252 Paris , France
dabas@geocarta.net
Abstract
Electrical methods, namely direct current or Galvanic (DC) and electromagnetic induction methods
(EMI) are powerful tools for non-invasive measurements of soils. These two classes of methods
measure the same physical parameter: electrical resistivity (ER) for DC methods or its inverse,
electrical conductivity (EC) for EMI methods. The aim of this paper is to show the main advantages
and drawbacks of these two methods from a theoretical point of view by numerical simulation using
three instruments available on the market (EM38-Geonics, Veris3100-Veris Technologies and ARP-
Geocarta). The influence of the height of instrument and the Low Induction Number hypothesis
for EMI instruments will be discussed. The depth sensitivity and the investigation depth will be
compared between EMI and DC instruments.
Keywords: electrical resistivity, electrical conductivity, EMI, DC methods, numerical simulation.
Introduction
Within the many physical parameters that can be measured by available geophysical instruments,
ER and EC play the most important role for the characterization of soils in agriculture: a strong
relationship is observed between agronomically important parameters (such as clay or available
water content, porosity and texture) and ER/EC (Sudduth et al., 2001). From a physical point of
view, ER and EC in soils display a wide dynamic range (one to twenty at least). Finally, several
easy-to-use instruments are available in the market.
Moreover, strong correlation is sometimes observed between yield and ER/EC for specific years.
Definition of management zones from the knowledge of yield maps, even with several years,
remains a challenge. It is now often stated that ER or EC mapping is the first step in PA. They serve
as a basis for a precise location of soil sampling and delimitation of homogeneous zones needed
in the definition of management zones. They bring a spatial accuracy which is compatible with the
need of precision agriculture machines.
Starting from one dimensional numerical simulation (1D) of the soil, the aim of this paper is to
test the responses of instruments available on the market (EM38, Veris3100 and ARP). First, the
response as a function of the height of the EM38 is tested. Secondly, the influence of the LIN
hypothesis in the interpretation of EM38 data for determination of true conductivities is tested.
Finally, a comparison is made between the depth sensitivity and the maximum depth of
investigation of the three instruments. The purpose of this paper is not to discuss the practical
limitations in the field in terms of electronics, easiness of operation, cost and/or usefulness for PA.
Principle of both methods
In electrical methods, an electrical current is injected in the soil by means of a pair of electrodes.
This current is either a DC current or a slow alternating current (several Hertz) to avoid polarization
effects and eddy currents. The current flow in the whole volume of the soil and sub-soil and its
Precision Agriculture
121


---

spatial distribution is a function of the spatial distribution of the electrical resistivities. As the soil
is rarely uniform, geophysicists use the term apparent electrical resistivity, the resistivity of a
uniform ground giving the same measure. The voltage resulting from this spatial distribution is
measured at the ground surface by two or more electrodes. The ratio of the voltage to the current,
multiplied by a constant (the geometrical factor which takes into account the 4 electrode array
configuration) is the apparent electrical resistivity (ρa). Because subsurface materials have
generally different resistivities, measurements at the surface of the soil can characterize the vertical
and horizontal distribution of underlying structures. Would the soil be perfectly homogeneous and
very deep, the apparent resistivity would be the true resistivity of the soil.
To a given distribution of structures corresponds a unique apparent resistivity. But the opposite is
false: to a given set of data (apparent resistivity or conductivity, or any other geophysical parameter)
can correspond many different structures. This is referred to as non-uniqueness of the inverse
problem. This fact makes any geophysical data set difficult to interpret. Consequently some
additional data (auger boring, trench, etc.) are often needed to characterize the origin of the
anomalies.
In EMI methods, eddy currents are induced in the soil by means of a low frequency magnetic field
(Hp) originating from an oscillating current in a coil above the soil (Faraday law). The spatial
distribution of these currents is a function of the electrical conductivity (σ) of the soil. The
conductivity is the reciprocal of the electrical resistivity. These currents could be measured by
electrodes on the ground surface but, for most of EMI methods, a second coil (Rx) measures the
secondary magnetic field (Hs) generated by the eddy currents. The measure is expressed by the
ratio of the primary field (Hp) to the secondary field (Hs). It is a function of the different
conductivities in the sub-soil but also of other factors like: orientation and distance between the
two coils, operating frequency and magnetic susceptibility. Under a specific hypothesis, namely
Low Induction Number (LIN), a linear expression can be found between apparent conductivities
(σa) and the ratio of the quadrature out of phase value (Hs / Hp)q. In this case, the measurement can
be translated directly to an apparent conductivity and these instruments are often called
conductivity meters.
Influence of instrument height in EMI mapping, consequence on calibration
The geometry of the coils (respective orientation and distance between the coils) is the parameter
that is usually changed when one wants to change the volume of the soil investigated. It is also
quoted sometimes that a change in frequency can have the same effect. This is not true for the
frequency used for the EM38 and the conductivities encountered (Mc Neill, 1996). Considering
the geometry of the instruments available on the market, we discuss only the HCP and VCP
configurations for different heights of the coils above ground surface. The term HCP (Horizontal
Coplanar) stands for coils which are horizontal and coplanar (the magnetic dipoles are vertical) and
VCP (Vertical Coplanar) for vertical coils (horizontal dipoles). This terminology, opposite to the
one used by Geonics Ltd. (McNeill, 1980), is now the standard one adopted in the geophysics
community (Nabighian, 1991).
We performed numerical simulation with a 1D code (analytical resolution of Maxwell equations)
written by A. Tabbagh (Guérin et al., 1996). The frequency was fixed to 14600Hz (operating
frequency of the EM38) and the distance between coils to 1m. We have computed the response of
the EM38 (Hs /Hp) when increasing the vertical distance z between the soil and the instrument from
0 to 2 meters. In a first step, we have considered a homogeneous soil with a resistivity of 60 Ωm
(17milliSiemens per meter). The response was normalized to the response at z=0.
Well known facts already pointed out by McNeill (1980) are observed: the decrease of the response
is quicker in VCP mode than in HCP mode. For example, a decrease of 50% of the signal is attained
for a height of 0.37cm in VCP mode and for 0.82m in HCP mode. Secondly, the theoretical laws
122
Precision Agriculture


---

both for VCP and HCP modes (functions Rv and Rh from McNeill p. 15, see also Nabighian p. 126)
are in perfect agreement (the two plain curves on Figure 1) with the data computed with our
software.
Some remarks concerning the operation of the EM38 can be highlighted at this point. The point
z=0 is theoretical, since the minimum height that can be obtained with the horizontal coil
configuration is approximately 10cm. This means that using abruptly the Figure1 for calculating
the relative contribution of the different layers in the ground is not correct. Secondly, it is generally
accepted that the calibration of the EM38 (or any EM instrument) can be done by raising the
instrument to a height equal to twice the coil spacing and using the fact that the ratio of HCP to
VCP response is equal to 2.
From Table 1, we can see that this true with an accuracy of -0.14%. If the instrument is calibrated
at a different height (which is very often the case because it is not easy to handle the EM38 at a
height of 2m...), the ‘error’ becomes more important (16% at 0.5m , 4% at 1m, 1% at 1.5m).
Moreover, this factor of 2 is true only for a homogeneous soil: for example, another simulation
(Table 2) was conducted with a layered soil (top layer of 0,2m at 30Ωm , intermediate layer of 5
Ωm thickness 0,5m and deep layer of 150Ωm ).
Precision Agriculture
123
 
0
1
2
3
Z/s
0
0.2
0.4
0.6
0.8
1
(Hs/Hp)  / (Hs/Hp)max
 EM38- mode VCP (vertical coils)
Equation Y =  a *pow( (4*X*X+1),0.5)-2*X
a = 0.9968164552
Residual sum of squares = 0.000136501
Coef of determination, R-squared = 0.999852
EM38- mode HCP (horizontal coils)
Equation Y =  a / (pow( (4*X*X+b),0.5))
a = 0.949868092
b = 0.8935422405
Residual sum of squares = 0.000588864
Coef of determination, R-squared = 0.99939
Figure 1. Height response expressed as (Hs /Hp)q for the EM38 in HCP or VCP mode.
Table 1. Height response of an EM38 in HCP and VCP mode for a 3 layer soil.
z
Normalized HCP
Normalized VCP
Calibration error (%) if VCP=2*HCP
0.00
1.000
1.000
100.0
0.10
0.966
0.786
62.9
0.20
0.887
0.624
40.6
0.50
0.607
0.338
11.3
1.00
0.321
0.184
14.5
2.00
0.127
0.059
-7.5


---

The graphics that can be derived from this simulation are different from the one in Figure 1. The
theoretical laws could not be used anymore (not shown here). Moreover the calibration error is now
higher and reaches 7% at 2m. Our rule of thumb is no more valid. This is in opposition to what is
stated by Geonics (McNeill, 1980).
For PA applications, this means that absolute calibrations are very difficult. Only relative
measurements can be made. This means also that the association of different sub-maps over
different plots can be difficult to assemble due to shifts in the absolute values. This superposes with
the time variability of EC if the surveys of the different plots are not done simultaneously.
Influence of the LIN hypothesis in EMI mapping
The output of an EM38 is in terms of conductivity (milliSiemens per meter). Behind this fact, there
are several approximations: the theoretical LIN (Low Induction Number) hypothesis, a correct
electronic separation between in-phase (IP) and quadrature (Q) components, a zeroing of the Q
component and no direct coupling between the RX and TX coils. It is not the purpose of this paper
to discuss the last three points, but it should be noted that this means some very careful tests are
needed before any measurements in the field and often recalibration is required to take into account
the different drifts in the electronics. It can be shown that, using the LIN approximation the
quadrature component output of Slingram instruments is linearly related to the conductivity of the
soil:
(1)
where s: intercoil spacing, j2=-1, ω : 2πf, f frequency, µ magnetic permeability and conductivity
σ . This first order approximation considers that (γ s)2 is very small (small distance between coils,
low operating frequency) and that the elevation of the apparatus is zero. Equation (1) is an
approximation. It is possible to compute the theoretical response without this approximation using
the full Maxwell equations:
We see that for soils in agriculture, which are often conductive, the error of calibration can reach
10%, specially in VCP mode. We do not precisely know how the EM38 is calibrated.
124
Precision Agriculture
(Hs/Hp)q  § (γ s)2 / 4  with γ2 = j ω µ σ  
 
 
Table 2. Estimation of the error in conductivity due to the LIN hypothesis.
Resistivity Conductivity True HCP True VCP
HCP (ppm) VCP (ppm)
Error 
Error
(Ohm.m)
(Siemens)
(ppm)
(ppm)
measured
measured
HCP (%) VCP (%)
by EM38
by EM38
1000
0.001
33
33
33
33
0.6
1.2
100
0.01
325
319
332
332
2.0
4.0
50
0.02
645
628
663
663
2.8
5.7
10
0.1
3120
2930
3316
3316
6.3
13.2
5
0.2
6084
5564
6632
6632
9.0
19.2


---

Depth sensitivity in DC and EMI mapping
In order to calculate the contribution of structures in the soil for different geophysical instruments,
it is useful to compute the effect of a very thin layer present at different depths, z. The software
used for DC modelling is SELQCQ and was designed by Jeanne Tabbagh. For EM, SH1DBF was
used. The effect of a horizontal layer of thickness 0.1m was computed for depths from 0 to 2 m.
For the EM38, the coil was considered to be at a height of 0.1m above ground. A contrast between
resistivities of 4 was chosen both for a resistive layer (60 Ωm in a medium of 15 Ωm) and for a
conductive layer (15 Ωm in a medium of 60 Ωm).
Different points can be noticed: the maximum contribution for HCP configuration is for a depth
approximately equal to 0.3 the coil spacing (0.3m for the EM38). This contribution tends to zero
for a depth equal to 0, but one should notice that this depth would be possible only if the coil of
the system could be placed at the ground surface. Consequently, the fact often quoted that there is
no contribution of the uppermost layers in the HCP configuration is not true. In VCP configuration,
there is a steady decrease of the contribution. We can notice that there is still a significant
contribution (>10%) even at a depth of 2 m. For depth greater than 0.4 the coil spacing, the HCP
configuration is more sensitive than the VCP configuration. It “senses” deeper. Last, we can see
that the response is higher for a conductive layer than for a resistive layer even with the same
resistivity contrast: EMI methods are very sensitive to conductive structures and far more less
sensitive to resistive structures. For this contrast, the ratio is around 4 times. For a contrast of 12,
we have found a ratio of 10 times! Similar computations were performed for the DC systems (Veris
and ARP).
For the Veris, the geometrical configuration is the one of a Wenner array (Telford, 1990) with
a=0.203m for the “Veris shallow” configuration and a=0.6096m for “Veris deep” configuration.
For the ARP system, the 8 electrodes are not in line and form a 2D pattern (Panissod et al., 1997).
In a first step, the effect of a conductive layer was computed.
In a second step, the effect of a resistive layer was computed (not shown here). Some conclusions
can be drawn from these curves: The depth sensitivity of the ARP- Channel1 is equivalent to the
Veris Deep system. The Veris shallow has the most important sensitivity to the superficial layers.
Precision Agriculture
125
0
0.4
0.8
1.2
1.6
2
Z/s
0
20
40
60
Normalized response
VCP mode
Resistive case
VCP mode
Conductive case
HCP mode
Conductive case
HCP mode
Resistive case
 
Figure 2. Response of a thin layer versus depth for EM38 (HCP, VCP mode, resistive and
conductive contrast of 4).


---

For a resistant layer, the EM38-VCP is equivalent to the ARP-Channel1 and the EM38-HCP to
ARP-Channel2. This is not valid for a conductive layer where the EMI instrument is more sensitive
to deeper layers. The ARP-Channel3 has the most uniform response versus depth.
Investigation depth in DC and EMI mapping
The definition of investigation depth in geophysics is problematical. Lots of definitions exists. One
of the most common is simply defined as the depth to where the effect of a layer is under the
threshold of “noise” for the particular instrument used. A threshold of 10% is generally used. Of
course, the investigation depth is a function of the electrical contrast.
Table 3 was obtained by a numerical simulation of the decrease of apparent resistivities with a
substratum for different depths and different electrical contrasts. We can see that the depth of
investigation is not a linear function of the electrical contrast for both EMI and DC instruments.
126
Precision Agriculture
 
0%
20%
40%
60%
80%
100%
Normalized response (%)
-2.4
-2
-1.6
-1.2
-0.8
-0.4
0
Z (Depth)
EM38-VCP
EM38-HCP
ARP-Channel1
ARP-Channel2
ARP-Channel3
Veris-deep
Veris-shallow
EM38 - Geonics
VERIS - Veris Technology
ARP - GEOCARTA
 
Figure 3. Comparison of depth sensitivity for a conductive layer.
Table 3. Investigation depth (m) for a resistive or conductive medium.
Resistive 
Resistive 
Resistive 
Conductive Conductive Conductive 
Contrast 2
Contrast 4
Contrast12 Contrast2
Contrast4
Contrast12
EM38-HCP
1.7
2.4
3.0
2.2
4.5
9.0
EM38-VCP
1.2
1.7
2.0
1.7
3.5
7.0
Veris shallow
0.2
0.3
0.4
0.2
0.3
0.4
Veris deep
0.3
0.4
0.5
0.2
0.3
0.4
ARP-Channel1
0.6
0.9
1.0
0.6
0.8
0.9
ARP-Channel2
1.1
1.7
1.7
1.1
1.4
1.6
ARP-Channel3
2.0
2.6
3.0
1.9
2.4
2.8


---

In the case of a resistive substratum, the ARP system has the maximum depth of investigation
compared to the other systems, but in the case of very high contrasts, the EM38 begins to be
equivalent. The figures for the EM38 (0.75 and 1.5m) given by Geonics are not in agreement with
these simulations. In the case of a conductive medium, it can be seen that the investigation depth
for DC instruments are not very different in both cases. On the contrary, the EM38 proves to be
far more sensitive to conductive targets than to resistant targets. This was already discussed in the
previous sections.
Conclusions
We have demonstrated several possible errors in the absolute calibration of EMI instruments:
influence of the height of the sensors especially in VCP mode, the influence of the layering of the
soil and a small error of measurement when using the LIN approximation. In the field with the
EM38, we have also found practical problems like important thermal drifts and time drifts of the
electronics, a too small (low) signal for high resistivities and a delay in the time response of the
instrument which becomes a problem when towing the instrument too quickly (1 m/s). These
problems make the fusion of different surveys problematic.
Moreover, a depth of investigation of several meters and which is a function of the conductivity
contrast may be a problem when using such instruments, especially in the presence of deep
conductive targets. The advantages of using EMI methods were found to be the ease of making
measurements and cost-effective instruments available on the market.
For DC instruments, there is no problem of calibration (directly at factory with known resistors).
The depth of investigation, especially for the ARP system can cover precisely the desired depth
corresponding to what is looked for by the pedologist.
The drawbacks of using ER methods were found to be labour intensive measurement and problems
when high contact resistances are encountered (dry soils or frozen zone). From this comparison
we found to be in favour of the DC methods.
References
Guérin, R., Méhéni, Y., Rakotondrasoa, G. and Tabbagh, A. 1996. Interpretation of slingram conductivity
mapping in near surface geophysics: using a single parameter fitting with 1D model. Geophysical
Prospecting 44 233-249.
McNeill, J. D., 1980. Electromagnetic terrain conductivity measurements at Low Induction Numbers, Geonics
Technical Note TN-6.
Mc Neill, J. D., 1996. Why doesn’t Geonics limited build a multi-frequency EM31 or EM38, Geonics,
Technical Note N°30, 5 pp.
Nabighian, M. N. 1991. Electromagnetic methods in applied geophysics, volume2, Applications, edited by
Society of Exploration Geophysicists, Tulsa, Oklahoma, 520pp.
Panissod, C., Dabas, M., Jolivet, A.and Tabbagh, A. 1997. A novel mobile multipole system (MUCEP) for
shallow (0-3m) geoelectrical investigation: the ‘Vol-de-canards’ array. Geophysical prospecting 45 983-
1002.
Sudduth, K.A., S.T. Drummond, and N.R. Kitchen. 2001. Accuracy issues in electromagnetic induction sensing
of soil electrical conductivity for precision agriculture. Computers and Electronics in Agriculture 31 239-
264
Telford, W. M.,Geldart, L. P., and Sheriff R. E. 1990. Applied Geophysics, 2nd ed., Cambridge University Press,
770pp.
Precision Agriculture
127
