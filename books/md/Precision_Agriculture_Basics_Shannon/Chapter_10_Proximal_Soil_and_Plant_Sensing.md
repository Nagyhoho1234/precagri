# Proximal Soil and Plant Sensing

*Source: Precision Agriculture Basics (Shannon), pages 121-142*

9
An Introduction to Proximal 
Sensing Systems
In terms of sensor deployment, conducting on-
the-go measurements while traveling across the 
landscape, represents the ultimate solution and 
produces a large amount of information that can 
be used to apply a precision treatment according to 
a predefi ned algorithm (real-time or online appli-
cation), or it can be recorded along with geographic 
coordinates (mapping) for future geo-spatial data 
processing (map-based or oﬄ  ine application). 
Naturally, on-the-go sensors can be moved across 
the fi eld using a tractor, all-terrain vehicle, pickup, 
planter, sprayer, or combine. These systems can 
record yields, crop and soil properties as well as 
fi eld elevation, when using high-accuracy global 
navigation satellite system (GNSS) receivers,
Although on-the-go soil sensors are designed 
to provide information pertaining to diff erent soil 
depths (layers), there is a family of instruments 
developed to provide detailed information at a spe-
cifi c fi eld location or for an entire soil profi le. These 
systems usually collect information at a predefi ned 
V. Adamchuk, McGill University, Bioresource Engineering Department, 21,111 Lakeshore Rd., Ste-Anne-de-Bellev-
ue, QC H9X 3V9; W. Ji, Swedish University of Agricultural Sciences, Department of Soil and Environment, Skara, 
Sweden; R. Viscarra Rossel, Commonwealth Scientifi c and Industrial Research Organisation (CSIRO), Bruce E Butler 
Laboratory, Clunies Ross St., Acton ACT 2601, Canberra - Australia, Canberra, ACT 2601, Australia; R. Gebbers, 
Leibniz-Institute for Agricultural Engineering and Bioeconomy (ATB), Department of Engineering for Crop Production, 
Max-Eyth-Allee 100, D-14469, Potsdam, Germany; N. Tremblay, Agriculture and Agri-Food Canada, 430 Gouin 
Blvd., Saint-Jean-sur-Richelieu, QC J3B 3E6. * Corresponding author (viacheslav.adamchuk@mcgill.ca). 
doi: 10.2134/precisionagbasics.2016.0093
Copyright © 2018. American Society of Agronomy, Crop Science Society of America, and Soil Science 
Society of America, 5585 Guilford Rd. Madison, WI 53711, USA. Precision Agriculture Basics. D.K. 
Shannon, D.E. Clay, and N.R. Kitchen (eds.).
Proximal Soil and 
Plant Sensing
Viacheslav Adamchuk,* Wenjun Ji, Raphael Viscarra Rossel, 
Robin Gebbers, and Nicolas Tremblay
chapter Purpose
Soil and plant sensing can be separated into remote sensing, which is discussed in Chapter 8, and proximal sens-
ing, where an instrument is placed within 2 m of the target (Viscarra Rossel et al., 2011). These sensors are used 
for a variety of purposes including quantifying spatial and temporal changes in plant and soil health (Gebbers 
and Adamchuk, 2010). As a result of rapid developments in electronics, a wide array instruments can be used to 
obtain rapid and reliable signals that can be used to create site-specifi c recommendations. To better characterize 
the way each of the sensors is used, this chapter focuses on the mobility, energy,  and how sensors work. This chap-
ter also refers to examples of commercial proximal sensing systems, as well as highlights new concepts currently 
being developed.
Published online May 9, 2019


---

120
location and then travel to the next point of inves-
tigation. Thus, the stop-and-go approach requires 
a sensor platform to remain stationary while the 
measurements are collected. Similar to the conven-
tional sampling approach, these sensor systems 
provide detailed information of specific field loca-
tions defined by the user and typically have lower 
mapping density as compared to on-the-go systems. 
A standard cone penetrometer (ASABE standard 
S313.3), is an example of an on-the-spot sensor 
used to obtain data representing the soil profile at 
a given location. A cone penetrometer measures 
the soil’s resistance to pushing a cone into the soil. 
When analyzed under specific physical conditions, 
these measurements provide information on soil 
compaction. Another example is the field-deploy-
able automated multi-sensor core sensing system 
that measures chemical and physical soil properties 
of sampled soil cores (Viscarra Rossel et al., 2017).
On-the-go and stop-and-go sensor systems 
provide measurements representing soil or plant 
status at a specific point in time. However, under-
standing the temporal dynamics of agricultural 
production systems require continuous monitoring 
of parameters that affect crop growth. Continu-
ous monitoring of a specific point can be achieved 
through stationary sensor systems that are linked 
together via a wireless network. As an example, soil 
water content sensor networks have been used to 
monitor soil water over the entire season. Based on 
this information, the irrigation scheduling can be 
optimized and rates adjusted (Pan et al., 2013).
Most proximal soil sensing systems conduct mea-
surements of specific soil or plant properties in situ, 
that is, where the sensor measures soil or crop prop-
erties in place. A good example is a soil moisture or 
temperature sensor that is buried in the soil. However, 
some sensors require placement of soil or plant mate-
rial in contact with the sensing element while moving 
to the next sampling location, or conduct measure-
ments at the edge of the field. These ex situ systems 
represent an intermediate step between in situ sensors 
and traditional off-site analytical procedures. Exam-
ples of such systems are soil core field scanners, and 
equipment for on-the-go mapping of soil pH using 
ion-selective electrodes (Adamchuk et al., 1999).
In addition to the mode of deployment, sen-
sor systems can measure the physical quantity as 
influenced by an ambient source of energy (e.g., 
sunlight, electrochemical potential, natural radio-
active decay), or by an active sensor that provides 
its own energy (e.g., electric power, radioactive 
material, pulling force, or emitted light). These two 
systems have different calibration requirements, 
as ambient conditions usually change over time.
Finally, an important characteristic of a proxi-
mal sensing system is the relationship between the 
actual measurement (e.g., voltage) and the soil or 
Fig. 9.1. Soil sensors that employ different parts of electromagnetic spectrum.


---

121
plant property of interest. From the viewpoint of 
production agriculture, decision-making processes 
involve data that can represent soil texture, organic 
matter content, bulk density, moisture, chemical 
and biological properties as well as various indica-
tors of crop status. Unfortunately, many proximal 
sensors do not measure these properties directly. 
For example, sensors can be used to quantify the 
ability of soil to conduct an electrical charge, reflect 
light, emit radiation, or withstand mechanical dis-
tortion. Inference of such measurements is defined 
by the relationship between the sensor signal and 
properties of interest. In many cases, these relation-
ships are specific to certain conditions and may 
change with location and/or time. Defining the most 
effective strategy to process and interpret proximal 
sensor data is needed to resolve specific agronomic 
questions, and the failure to establish appropriate 
procedure may cause data misuse, which could 
negatively affect local decisions. In many instances, 
the proper proximal sensing operation requires 
more than one sensor (employing the principle of 
sensor fusion) to differentiate two or more physical 
phenomena. For example, when assessing soil com-
paction, combination of a mechanical impedance 
sensor along with a moisture sensor might help 
explain differences between sites.
As shown in Fig. 9.1, different sensors rely on 
different parts of the electromagnetic spectrum. 
For example, proximal sensing systems can mea-
sure visible light, near-infrared and mid-infrared 
reflectance and/or absorbance, X-rays, gamma-rays, 
or radio waves. In addition, some sensor systems 
Fig. 9.2. Families of proximal soil sensing tools.
Video 9.1. What are the advantages of multiple sensor fusion?
http://bit.ly/multiple-sensor-fusion


---

122
simply rely on the mechanical interactions between 
a sensor component and the target, whereas others, 
like pH-electrodes, evaluate the activity of specific 
ions. Many sensor systems, such as sensors used 
to map apparent soil electrical conductivity treat 
soil as part of an electrical circuit. The following is 
a brief overview of some of the most popular sen-
sor concepts that have been used for proximal soil 
sensing and plant sensing.
Proximal Soil Sensing Systems
Hummel et al. (1996), Sudduth et al. (1997), Adam-
chuk et al. (2004, 2015), Shibusawa (2006), and 
Viscarra Rossel et al. (2011), provide overviews of 
proximal sensing systems that are used to map 
soil variability, which is often referred to as soil 
heterogeneity. Due to development of new sensor 
systems, the list of proposed technologies expands 
yearly. Although many proximal sensing systems 
have been geared toward use in archeology, min-
ing, ecology, and natural resource sciences, many 
of the measurement principles mentioned below 
have applications in precision agriculture.
Despite the variety of sensor systems, global 
navigation satellite system (GNSS) receivers, 
used to locate and navigate agricultural vehicles, 
represent the most popular sensor suitable for 
revealing information about field topography or 
relief. In fact, it is common practice to associate 
crop production heterogeneity with changes in 
field elevation, slope, aspect ratio, the topographic 
wetness index (TWI), and other elevation data 
derivatives. These data layers are used to assess 
the potential for water accumulation and run-
off (Wilson and Gallant, 2000). Although every 
GNSS receiver reports altitude along with the geo-
graphic latitude and longitude when mapping 
the field, only survey-grade Real-Time Kinematic 
(RTK) dual-frequency GNSS receivers are suitable 
to derive accurate relief information. Normally, 
vertical error is about 50 to 100% greater than 
horizontal error, so the GNSS equipment should 
have a horizontal error of less than 10 cm to pro-
vide useful field elevation data. Light Detection 
and Ranging (LiDAR) and other similar equip-
ment deployed from ground or aerial platforms is 
an alternative source for obtaining field elevation 
Fig. 9.3. Soil electrical resistivity and/or conductivity sensing.


---

123
data. The physical principles used to measure soil 
properties in field conditions can be separated into 
several categories including: i) electrical and elec-
tromagnetic sensors that include most geophysical 
tools, ii) optical and radiometric sensors that cover 
different parts of the electromagnetic spectrum, 
iii) sensors that rely on mechanical interactions 
between sensors and soil, and iv) electrochemical 
sensors that directly measure the activity of spe-
cific ions or molecules (Fig. 9.2).
Electrical Resistivity and/or 
Conductivity Sensing
Electrical and electromagnetic sensors use electric 
circuits to measure the capability of soil to con-
duct and/or accumulate an electrical charge (Fig. 
9.3). When using these sensors, the soil becomes 
part of an electromagnetic circuit and the chang-
ing local conditions immediately affect the signal 
recorded by a data logger. Direct measurement of 
soil electrical conductivity (also called electrolytic 
conductivity due to the dominance of the liquid 
phase) is part of standard laboratory tests and is 
used to estimate the level of soil salinity. However, 
the different measurement approaches produce 
different values (He et al., 2018; Dose et al., 2017). 
Mobile geophysical tools, however, determine 
the ability of soil media to conduct an electrical 
charge in its natural state. In physical terms, this 
means estimating media resistivity, measured in 
Ohm-meters (W·m), or its reciprocal, conductivity, 
measured in Siemens per meter (S/m). Electrical 
conductivity of complex soil media comprising 
solid, liquid and gas components measured in situ 
is called apparent (or bulk) and it is denoted in 
the literature as ECa. Figure 9.4 illustrates a series 
of color-coded ECa measurements on the top of a 
field elevation model.
Through resistivity, ECa can be estimated from 
either galvanic contact or capacitive coupling 
Fig. 9.4. Illustration of an ECa map with respect to field topography (Field 26 at Macdonald Farm, Ste-Anne-de-
Bellevue, Quebec, Canada, prepared by Hsin-Hui Huang).
Video 9.2. What is soil EC? 
http://bit.ly/what-is-soil-EC


---

124
measurements (Allred et al., 2008). Typical galvanic 
contact-based measurements require a minimum 
of four electrodes (typically rolling discs): two that 
inject the current (current electrodes) and two that 
measure the resulting potential difference (poten-
tial electrodes). This is called the four-point method 
(Wheatstone bridge), which is more accurate in 
highly resistive media (like soil) as compared with 
a simple two-electrode ohmmeter. The distance 
between these electrodes and their relative posi-
tion defines the depth of the measurements. Part of 
the recorded signal is derived from different depths 
starting from the soil surface. The weight of ECa from 
any specific depth is different depending on the elec-
trode configuration. Schlumberger, Wenner, and 
dipole-dipole arrays are typical configurations of 
the electrodes for surface soil mapping (Allred et al., 
2008). The capacitive coupling resistivity technique 
introduces a current using capacitor emulating ele-
ments resembling a single conductor cable placed 
on the ground. Effectively, the conductor’s isolator 
works as a dielectric media, while the conductor and 
soil represent two “plates” of the capacitor. This type 
of instrument does not penetrate the soil.
Alternatively, electromagnetic induction instru-
ments offer another non-contact method for 
measuring soil ECa. An alternating current in the 
transmitter coil generates a primary electromagnetic 
field causing an eddy current within the soil matrix. 
The eddy current, in turn, generates a second-
ary electromagnetic field within the receiving coil. 
The relationship between currents in the primary 
and the secondary coils allows for the detection of 
the conducting characteristics of the soil. Similar to 
galvanic contact resistivity sensing, soil depth rep-
resented by each measurement depends on the 
relative location and orientation of the transmitting 
and receiving coils (inductors), their height above 
ground, and their operation frequency.
Regardless of the type of sensor, soil ECa can be 
a strong indicator of soil media composition. First, 
this is an excellent tool to delineate field areas con-
taining relatively high salinity levels. In many 
instances, soil ECa maps have been used to accu-
rately define soil series boundaries and indirectly 
predict the physical, as well as some chemical, soil 
attributes using site-specific relationships. The abil-
ity to simultaneously obtain measurements that 
represent different soil depths made it possible to 
estimate how these soil attributes vary with depth. 
Many precision agriculture enthusiasts have used 
ECa maps (usually integrated with other data lay-
ers) to define management zones and prescribe 
optimized treatments (Corwin and Lesch, 2001).
In addition to electrical resistivity and/or con-
ductivity, some electromagnetic induction-based 
sensors can be used to measure magnetic suscepti-
bility, which relates to the variability of the gradient 
of the Earth’s magnetic field near the surface. These 
magnetic susceptibility sensors are used to identify 
the locations of artificial objects and/or iron-con-
taining material buried within the soil profile.
Time Domain Reflectometry, Frequency 
Domain Reflectometry, and Capacitance
In addition to the soil’s ability to conduct an 
electrical charge, its dielectric constant (permittiv-
ity) is another important characteristic. Materials 
with high dielectric constant have the ability to 
hold their charge for a long period of time. Dielec-
tric constants for mica range from 3 to 6, whereas 
water has a value of 80. Therefore, measurements 
of soil dielectric constant, are useful for predicting 
soil moisture. The assessment of electrical con-
ductivity and dielectric permittivity is frequency 
dependent. At low frequencies (e.g., < 50 Hz) elec-
trical conductivity dominates the propagation of 
the electromagnetic waves.  At higher frequencies 
the dielectric permittivity becomes more relevant. 
Thus, time domain reflectometry (TDR), frequency 
domain reflectometry (FDR) and capacitance work 
at frequencies > 0.1 GHz to measure changes in 
the soil dielectric constant from which the water 
content is derived. Time domain reflectometry 
instruments work at very high frequencies (radar 
range, 0.5 to 1 GHz) and consist of a transmis-
sion line and a waveguide represented by two or 
Video 9.3. How does soil EC relate to soil properties?
http://bit.ly/soil-EC-soil-properties


---

125
three parallel metal rods that are inserted into the 
soil. Precisely timed electromagnetic pulses are 
propagated along the transmission line that is sur-
rounded by the soil. The measured propagation 
time is determined by the bulk dielectric constant 
of the soil surrounding the sensor.
Frequency Domain Reflectometry and capaci-
tance probes consist of two or more capacitors 
(rods, plates, or rings) that are inserted into the 
soil. When the formed capacitor is connected to 
an oscillator, changes in soil water can be detected 
by changes in the circuit’s operating frequency. In 
FDR, the oscillator frequency is controlled within 
a certain range to determine the resonant fre-
quency. In capacitance probes, a measure of the 
soil’s permittivity is determined by measuring 
the charge time of the capacitor placed in the soil. 
Although most sensors are used for stationary or 
stop-and-go measurements, Liu et al. (1996) and 
later Andrade-Sanchez et al. (2007) and Adamchuk 
et al. (2009) developed and evaluated a dielectric-
based moisture sensor under dynamic conditions 
by incorporating it into a nylon block attached to 
an instrumented tine.
Ground Penetrating Radar
Ground penetrating radar (GPR) uses the trans-
mission and reflection of very high and ultra-high 
frequency (30 MHz to 1.2 GHz) electromagnetic 
waves to measure variations in the soil properties 
as well as subsurface objects, and voids and cracks. 
This system operates by moving transmitter and 
receiver antennas across the soil surface. The pri-
mary control on the transmission and reflection 
of the electromagnetic energy is the dielectric 
constant. Because of the large contrast between 
the dielectric constants of water, air, and miner-
als, GPR can be used to measure variations in soil 
water content (e.g., Lambot et al., 2004). Ground 
penetrating measurements are also noninvasive, 
and the sensors can measure the soil water content 
of relatively large volumes of soil. The resolution 
of GPR images can be varied through the use of 
different antennae frequencies. Typically, higher 
frequencies increase resolution at the expense of 
depth of penetration. Daniels et al. (1988) describe 
the fundamental principles of GPR. Knight (2001) 
provides an overview of GPR in environmental 
applications and Huisman et al. (2003) provides a 
review of its use for soil water determinations.
Gamma-ray Spectrometry
Gamma-ray spectrometers are instruments that 
measure the distribution of the intensity of gamma 
radiation (frequencies between 1020–1024 Hz) versus 
the energy of each photon. Gamma radiation is very 
shortwave radiation (Fig. 9.1), and it is produced dur-
ing the radioactive decay of atomic nuclei. Most soil 
gamma-ray spectrometers use scintillators with either 
thallium-doped sodium iodide or thallium-doped 
cesium iodide crystals, although other materials are 
also available. When these compounds are hit by ion-
izing radiation, they fluoresce and a photomultiplier 
tube is used to measure the light from the crystal. 
The photomultiplier tube is attached to an electronic 
amplifier, which quantifies and digitizes the signal. 
Active gamma-ray sensors (that provide their own 
source of radiation) have been used to determine soil 
water content and bulk density. However, for radia-
tion safety and security reasons, passive gamma-ray 
sensors are gaining in popularity. Passive sensors 
measure the energy of photons emitted from the 
decay of naturally occurring radioactive isotopes. 
In particular, potassium (40K), uranium (238U and 
235U), and thorium (232Th) have long half-lives and 
are sufficiently abundant to produce gamma-rays of 
sufficient energy and intensity to be measured. Soil 
mineralogy, often associated with the composition of 
soil particles, and the effects of attenuating materials, 
such as water and density, control the gamma-ray 
signal. Soil parent material, the intensity of weather-
ing, and the geometry of near-surface soil layers are 
therefore important factors when it comes to inter-
preting gamma-ray spectrometry data. Although 
available for airborne platforms, small gamma-ray 
sensor systems have been attached to ground-based 
vehicles when mapping agricultural fields (Viscarra 
Rossel et al., 2007; Wong et al., 2009).
Video 9.4. How do farmers use soil EC?
http://bit.ly/farmers-soil-EC


---

126
Visible, Near-infrared, and Mid-infrared 
Spectrometry
When light reaches the soil or crop, radiation causes 
individual molecular bonds to vibrate, which means 
the soil, or crop, absorbs the light radiation. The 
amount of light absorbed depends on the constitu-
ents present in the soil or crop. Absorptions occurs 
when the specific energy quantum equals the dif-
ference between the two energy levels. Because the 
energy quantum is directly related to frequency, 
there are characteristic peaks and/or valleys at cer-
tain wavelengths, which can be used for analytical 
purposes. Fundamental molecular vibrations hap-
pen in the mid-infrared (MIR) region while their 
overtones and combinations are detected in the 
near-infrared (NIR) ranges. Hence, NIR spectra 
contain weaker, broader and overlapped absorp-
tion features when compared to MIR spectra.
There is widespread use of diffuse reflectance 
spectroscopy with visible (390 to 700 nm), NIR (700 
to 2500 nm) and MIR (2500 to 25,000 nm) ranges 
to measure soil properties because the technique 
is rapid, nondestructive, less labor-intensive, and 
cost-effective when compared to routine chem-
istry measurements. It enables simultaneous 
measurements of various soil physical and chemi-
cal properties such as soil color, organic matter 
and/or carbon, nitrogen, clay and sand content, 
iron oxides, pH and moisture content (Viscarra 
Rossel et al., 2006; Waiser et al., 2007; Christy, 
2008; Mouazen et al., 2009; Tekin et al., 2013; Ji et 
al., 2014; Ji et al., 2016). Multivariate calibrations for 
soil mineral and organic composition were found 
to be more robust with MIR spectra because it con-
tains more characteristic information.
Laboratory-based visible and NIR (vis-NIR) 
spectroscopic measurements have been recog-
nized as a promising approach to measure soil 
properties in dried and ground samples. This 
approach can reduce the costs and time required 
to conduct detailed soil analysis. On-the-go vis-
NIR sensors can be moved across the landscape. 
However, laboratory-based spectroscopic meth-
ods provide better accuracy than static in situ and 
on-the-go methods (Kuang et al., 2012). The loss 
of the prediction accuracy can be attributed to 
uncontrollable environmental conditions, such as 
the amount of water in the soil, ambient light, tem-
perature, and the condition of the soil surface. A 
balance between accuracy and spatial resolution 
has to be considered in the practical application. 
Also, it should be noted that despite robust pre-
diction of physical soil characteristics (Viscarra 
Rossel et al., 2016), the ability to use soil spectra for 
Fig. 9.5. Soil mechanical resistance mapping.


---

127
accurate prediction of plant available soil nutrients 
remains questionable.
Sensing Mechanical Impedance
Another family of proximal soil sensors measures 
the mechanical interaction between the sensor 
and the soil (Fig. 9.5). Mechanical interactions can 
be assessed by two basic approaches. The first 
approach measures the amount of energy required 
to pull an implement through the soil. The sec-
ond approach measures the resistance of the soil 
to insertion of a probe (penetration resistance). 
Penetration resistance of soil is relatively easy to 
measure and is governed by several soil proper-
ties, including shear strength, compressibility, 
and friction between the soil and metal. Numer-
ous tip-based penetrometers have been developed 
including the standardized vertically operating 
cone penetrometer and other single and multiple-
tip horizontal and vertical soil impedance sensors. 
While the vertically operated sensor provides the 
conventional means for measuring soil strength, 
horizontally operated sensors have been used for 
continuous mobile sensing. Hemmat and Adam-
chuk (2008) reviewed different designs of soil 
mechanical impedance systems.
In addition to mechanical impedance, acoustic 
sensors have been developed. For example, Liu et 
al. (1993) tested an acoustic method for determin-
ing soil texture. A shank with a rough surface and 
hollow cavity was equipped with a microphone 
that recorded the sound produced as the shank 
moved through the soil. The frequency of the 
resulting sound was used to distinguish different 
soil types. In a system developed by Tekeste et al. 
(2002), sound waves were used to detect compac-
tion layers. A small microphone installed inside 
a horizontal cone attached to a tine was pulled 
through the soil. The amplitude of sound in 
selected frequencies was compared to the cone 
index obtained from different soil depths. 
When background noise was accounted for, the 
instrument successfully detected a hard pan.
Ion-selective Electrodes and Ion-selec-
tive Field Effect Transistors
Ion-selective potentiometric sensors (most pop-
ular electrochemical sensors) use a modified 
traditional laboratory method to determine 
chemical soil properties, such as pH, or nutri-
ent content. The measurements are conducted 
using either an ion-selective electrode (ISE) or an 
ion-selective field effect transistor (ISFET). These 
sensors detect the activity of specific ions (e.g., H+, 
NO3
-, K+, Na+, Ca2+, etc.) at the interface between 
sensitive membranes and the aquatic part of a soil 
solution or of a naturally moist sample. A common 
ISE system consists of a sensitive membrane and a 
reference electrode. The difference in the potential 
between the membrane and the reference is mea-
sured and converted to activity of specific ions. 
The design of a combination ion-selective elec-
trode allows both sensitive and reference parts to 
be assembled in one probe.
An ISFET integrates the ion-selectivity of ISE 
and field-effect transistor technologies. The cur-
rent between two semiconductor electrodes 
(source and drain) is controlled by a gate elec-
trode represented by an ion-selective membrane. 
As ions of interest affect the gate, their charge 
impacts the source-drain current, which provides 
an indication of ion activity. The main differences 
between an ISFET and an ISE are that an ISFET 
does not contain an internal solution and the ion-
selective membrane is affixed directly on the gate 
surface of the ISFET. The sensitive membrane in 
both ISE and ISFET is made of glass (H+, Na+), poly-
vinyl chloride (K+, NO3
-, Ca2+, Mg2+), or metal (H+).
The interface between an ISE or ISFET and a soil 
solution can involve a range of approaches. On one 
end of the range of possibilities is a complete sam-
ple preparation with a prescribed controlled ratio 
between soil particles and extracting solution. This 
method adds complexity to the measurement appa-
ratus and often requires a longer sampling time 
and analysis cycle (Viscarra Rossel et al., 2005). 
On the other extreme, the direct soil measurement 
Fig. 9.6. Crop canopy sensing.


---

128
(DSM) approach is relatively easy to implement 
(Adamchuk et al., 1999, 2005). The real-time chemi-
cal extraction of the ions mimics conventional soil 
analysis procedures. Direct soil measurements 
reveal specific ion content in a given soil state, and 
additional information about the soil is needed to 
use these measurements to predict the concentra-
tion of specific ions in the chemically extracted 
soil solution (typical laboratory approach). Because 
chemical processes in soil are frequently influenced 
by the physical composition of the soil, combining 
direct ion activity measurements with geophysi-
cal instruments (described earlier) can help predict 
conventional laboratory test values used to pre-
scribe various soil amendments.
Proximal Plant Sensing Systems
The grown crop is another indicator of soil character-
istics, which interact with agro-climatic conditions 
and management. Plant sensing is essential for early 
detection and alleviation of crop stress. Figure 9.6 
illustrates an example of an integrated crop canopy 
sensing system that utilizes crop canopy reflectance, 
ultrasonic and infrared thermal sensors.
Crop Canopy Reflectance and Fluorescence
Machado et al. (2000) proposed remote sensing of 
crop reflectance as a tool to collect growth measure-
ments during the growing season. Scharf and Lory 
(2002) used calibrated color positive and color infra-
red images to predict the side dress nitrogen needs 
of corn. Schröder et al. (2000) provided a summary 
of techniques used to estimate crop nutrient status. 
Canopy reflectance is driven by leaf reflectance and 
transmittance as well as the leaf area per unit area 
(leaf area index) and geometrical considerations 
(Major et al., 2001). As the canopy develops, reflec-
tance in the visible spectrum is reduced while NIR 
reflectance increases. Therefore, measurement of 
crop canopy reflectance in visible and near-infra-
red parts of the spectrum can be associated with a 
number of physiological plant properties. Standard 
reflectance panels are used to enable compar-
ing crop canopy reflectance measured at different 
points in time. To compensate for the differences in 
ambient light, passive crop canopy sensing can be 
used as a combination of two sensors, one of which 
accesses ambient light conditions in real time, or 
an active crop canopy sensing system that emits its 
own light at a specific modulation frequency.
Many indices have been developed to assess 
plant health (Scharf and Lory, 2002, Baret and 
Fourty, 1997; Daughtry et al., 2000; Gitelson and 
Merzlyak, 1996; Gitelson et al., 1996; Penuelas et al., 
1995; Ferguson et al., 2017). The spectral response 
to stress is related to chlorophyll status in the vis-
ible (390 to 700 nm), leaf structure in the NIR (700 
to 1400 nm), and water in the short-wave infrared 
(SWIR, 1400 to 2500 nm) parts of the spectrum. 
Reflectance readings in the red increase, while 
NIR readings decrease in stressed canopies (Wal-
burg et al., 1982). Therefore, a NIR to red ratio is 
generally more sensitive to N status than any sin-
gle wavelength measurement. Actually, numerous 
vegetation indexes have been proposed to assess 
either N status or crop biomass production (Major 
et al., 2001; Raun et al., 1998; Solie et al., 1996; Scharf 
and Lory, 2002). For example, the normalized dif-
ference vegetation index [NDVI = (red-NIR)/
(red+NIR)] is an index widely used for assessing 
plant health. Sembiring et al. (2000) showed that 
NDVI was highly correlated with total N uptake 
in winter wheat. Normalized difference vegeta-
tion index relates more to biomass than total N 
concentration in plant tissues. However, clouds, 
haze, and direction of sunlight can reduce the 
value of this information (Moran et al., 1997).
 Real-time technologies have been found to be 
more appropriate than map-based technologies for 
the indirect measure of plant nutrients. The YARA 
N-Sensor (Yara International ASA, Oslo, Norway; 
formerly Norskhydro) is an early commercial 
proximal crop sensor for online control of fertilizer 
spreaders. The original N-Sensor used two visi-
ble-NIR spectrometers to determine the red edge 
inflection point (REIP), which was derived from 
four different wavebands (Heege et al., 2008). To 
simplify spectral resolution requirement, the REIP 
Video 9.5. How do crop canopy sensors work?
http://bit.ly/crop-canopy-sensors


---

129
was later replaced by a simple ratio index (760 to 
730 nm). The original system was passive; that is, to 
compensate for differences in brightness, one spec-
trometer measured the incident sunlight while the 
second spectrometer, pointing downward, mea-
sured sunlight reflected by crop canopy. To further 
compensate for different angles and directions of 
light, the canopy sensor integrated light collected 
by four optical detectors, pointing downward in 
an oblique view at four different directions. The 
second version of the N-Sensor (YARA N-Sensor 
ALS) is active and uses a xenon flashlight for arti-
ficial illumination. The N-Sensor is provided with 
algorithms for top-dressing cereals, side-dressing 
canola and desiccating potatoes.
Similarly, to the YARA N-Sensor, the GreenS-
eeker (Trimble, Inc., Sunnyvale, California, USA) 
is an integrated optical sensing and variable-rate 
application system that measures crop N sta-
tus and adjusts the fertilizer rate according to the 
crop’s requirements. The GreenSeeker calculates 
NDVI using red (650 ± 10 nm) and NIR (770 ± 15 
nm) light. Energy is emitted from two separate 
diode arrays in alternate bursts. Normalized dif-
ference vegetation index from GreenSeeker was 
useful in determining management zones in cot-
ton. Research on wheat in Oklahoma with the 
GreenSeeker showed that nitrogen use efficiency 
(NUE) improved by more than 15% (Raun et al., 
2002). Nitrogen use efficiency was estimated by 
subtracting N removed (grain yield times total 
N) in the grain in zero-N plots from that found 
in plots receiving added N, divided by the rate 
of N applied. Bowen et al. (2005) illustrated that 
GreenSeeker NDVI values could be used to vari-
ably apply N to malt barley and potatoes. Teal et al. 
(2006) showed that yield potential in corn could be 
accurately predicted by a model based on in-sea-
son GreenSeeker NDVI measurements. The Crop 
Circle (Holland Scientific, Inc., Lincoln, Nebraska, 
USA) is an active crop canopy sensor similar to 
GreenSeeker with a different optical and electron-
ics design, resulting in a number of vegetative 
indices. Current Crop Circle models incorporate 
three wavebands, with the ACS-430 providing 
data at 670, 730, and 780 nm. The wavebands are 
user-selectable from 420 to 800 nm in the ACS-470, 
allowing the instrument to be spectrally custom-
ized to a particular application. The ISARIA sensor 
by Fritzmeier (Fritzmeier Umwelttechnik GmbH 
& Co. KG, Großhelfendorf, Germany) is another 
active crop sensor which comprises four LEDs to 
derive the REIP. The ISARIA system is designed to 
merge online readings with ancillary maps.
Reflectance measurements from these sensors 
can be used to detect stress as a function of percent 
cover of green leaf biomass. Chlorophyll concentra-
tion is expected to change rather slowly in response 
to most environmental changes and its concentra-
tion is impacted by many factors including water 
and light intensity. For the most part, reflectance 
cannot distinguish between different stresses or 
immediate metabolic changes in plant canopies and 
the signatures may change as the plant ages (Valen-
tini et al., 1994). However, blue and red fluorescence 
contain complementary information on plant char-
acteristics and should be considered simultaneously. 
From their comparison, information on conditions 
unfavorable to plant growth can be derived that 
are impossible to assess from NDVI-type measure-
ments. Hence, changes in fluorescence are seen 
before chlorophyll concentration and LAI are modi-
fied (Cerovic et al., 1995; Moya et al., 1992).
Chlorophyll a is the only natural substance fluo-
rescing in the red region of the spectra. Chlorophyll 
fluorescence occurs when light is re-emitted by the 
chlorophyll molecules when it returns from the 
excited to the non-excited state. Fluorescence gener-
ally increases with plant stress. This characteristic 
is particularly useful in the study of vegetation. 
When a plant is excited by wavelengths above 400 
nm, only chlorophyll a will fluoresce. Red fluores-
cence is observed in the region 650 to 800 nm with 
chlorophyll a showing maximum fluorescence at 
690 and 735 nm. An inversely proportional rela-
tionship has been shown between chlorophyll 
fluorescence and photosynthetic activity, which 
can be applied to the study of stresses (Moya et al., 
Video 9.6. How do crop canopy sensors aid manage-
ment decisions? 
http://bit.ly/crop-canopy-sensors-management


---

130
1992). The ratio F685/F730 (or F690/F730) has been 
shown to correlate with chlorophyll a and nitro-
gen contents in wheat and corn (Bredemeier and 
Schmidhalter, 2003; Sticksel et al., 2001). When 
plants are excited by near-UV radiation (between 
220 and 400 nm), a second emission with compara-
ble intensity to red fluorescence is observed in the 
blue region of the spectra (around 440 nm). Blue 
fluorescence is often greater in amplitude than red 
fluorescence. Actually, with excitation at 337 nm, 
its integrated energy is 6 to 11 times the energy 
released by the chlorophyll a bands (Bongi et al., 
1994). This blue component is highly dependent on 
vegetation type and stress. Non-photosynthesizing 
parts of leaves are responsible for blue fluorescence. 
However, blue fluorescence increases when carbon 
metabolism decreases (Cerovic et al., 1993).
The origin of blue fluorescence involves polyphe-
nolic compounds in the epidermal layers which are 
related to plant stress factors (Cerovic et al., 1999). 
They are issued from secondary plant metabo-
lism and are involved in UV-protection. Changes 
in composition and accumulation of hydroxycin-
namic acid and flavonoid derivatives have been 
shown to occur in stressed plants. Detailed analy-
sis of blue fluorescence lifetime has mainly pointed 
to the following components as contributors: a) 
estherified or free ferulic acid (Morales et al., 1996) 
and/or p-coumaric acid; and b) NADPH, which is 
an electron carrier in the photosynthesis process.
The relative transmittance of leaf epiderm to UV 
or visible light constitutes an indirect estimation 
of leaf polyphenolics. With increasing N fertiliza-
tion, the average chlorophyll content of the wheat 
leaf increased, and the average polyphenolics con-
tent decreased (Cartelat et al., 2005). A chlorophyll 
to polyphenolics ratio at the canopy level has been 
proposed as an indicator of leaf N content with 
potential for application in precision agriculture. 
The Multiplex (Force A, Paris, France) is a 
hand-held optical fluorescence sensor for nonde-
structive measurement of various indicators of 
plant physiological status. The instrument gener-
ates fluorescence in the plant tissues using multiple 
excitation light sources (ultraviolet, blue, green and 
red) to measure various components of leaves, 
coniferous needles, crops, turf, fruits, vegetables, 
grains, etc. Multiplex can measure simultane-
ously and nondestructively various compounds, 
including anthocyanin content (epidermal vis-
ible absorbance by FER method), flavonol content 
(epidermal UV absorbance by FER method), chlo-
rophyll content, chlorophyll fluorescence emission 
ratio and UV-excited blue-green fluorescence that 
have been identified as indicative of plant physio-
logical status. Twenty Multiplex parameters can be 
acquired simultaneously through each measure-
ment. Polyphenolics (including anthocyanins and 
flavonols) in the epidermal layers, which are issued 
from secondary plant metabolism, are affected by 
stress. For instance, nitrogen deficiency induces a 
decrease in leaf chlorophyll and an increase in leaf 
phenolic content. Therefore, crop N status can also 
be assessed through the detection of leaf phenolic 
content.
The primary disadvantages of sensors that mea-
sure chlorophyll content are that they have limited 
sensitivity early in the growing season and it is 
difficult to discriminate the sources of growth 
limitations (water, nutrient, pests). Fluorescence 
options are less numerous and they need to be used 
in close proximity to the leaf material. However, 
they hold promise for unsurpassed early detection 
of growth limitations and for the discrimination of 
stresses origins.
Machine Vision
Machine vision deals with the application of cam-
eras in the automatic inspection of objects and the 
environment for process control and guidance in 
commercial operations. Among other sensing tech-
niques, it has been used for phenotyping, which is 
the description of observable properties or behav-
ior of biological individuals. The phenotype is the 
result of the expression of the genetic code (geno-
type) and the influence of environmental factors. 
In the past, plant breeding was primarily based on 
the plants performance in a range of conditions, for 
example, higher yields, improved drought resis-
tance, and enhanced nutrient efficiency. Since the 
accurate recording of the exterior characteristics of 
plants by the human workforce is expensive, time 
consuming, and error-prone, machine vision and 
other sensor systems are currently being devel-
oped to accelerate phenotyping and make it more 
objective (Busemeyer and Möller, 2013).
Machine vision based on common RGB (red, 
green, blue) or grayscale (monochromatic) cam-
eras provide a great opportunity for advanced 
crop characterization since these sensors are com-
paratively inexpensive; recent developments in 
software and hardware for image processing 


---

131
accelerates data processing. Cameras capturing 
the three additive primary colors red (R), green 
(G) and blue (B) are the most common cameras 
used for general photography, surveillance and 
machine vision (Robles-Kelly and Huynh, 2013). 
By using optical filters, cameras can be tuned to 
capture images at different optical ranges band 
widths. Cameras with more than 10 color channels 
are called hyperspectral imagers. Besides spec-
tral analysis, as discussed in the previous section, 
cameras can be used to detect shape, and texture 
features (Gonzalez et al., 2004). The pixels of a digi-
tal image contain information about its brightness 
and location. Li et al. (2010) estimated the nitrogen 
status of crops by calculating the canopy cover 
after segmenting RGB images into green leaves 
and soil background. Local variability within 
images, also called image texture, has been used to 
assess the plant canopy water status (Ushada et al. 
2007). Gebbers et al. (2013) explained how color and 
textural features derived from RGB images can be 
combined to discriminate N and water stress in 
winter wheat. Since today’s smartphones include 
good cameras and sufficient computing power, 
smartphone apps have been developed to make N 
fertilization recommendations for winter oilseed 
rape (YARA ImageIT) and corn (FieldScout Green-
Index+). The H-Sensor (Agricon, Jana, Germany) 
is a commercial sensor system for the identifica-
tion of several weed species in real-time based on 
shape analysis. Cameras can be used for the detec-
tion of insects in insect traps (López et al., 2012); 
a commercial solution is offered by the company, 
Trapview (Hruševje, Slovenia). Detection of ear 
infection in wheat by multispectral cameras was 
demonstrated by Dammer et al. (2011).
If two or more overlapping images from the 
same scene are available, 3D reconstruction is pos-
sible. Stereo vision is used in the CLAAS CAMPilot 
system (CLAAS, Bielefeld, Germany) to enable auto-
matic steering along swaths, crop rows, tramlines, 
and ridges. The same principle is used in the CLAAS 
AutoFill system, which controls the filling and the 
position of the overload wagon during harvest.
Extending the spectral range beyond RGB (400 
to 780 nm) is of interest because green plant reflec-
tion in the NIR is very strong and improves the 
discrimination of crop organs from the soil back-
ground. Normalized difference vegetation index, 
as described above, is calculated from red and NIR 
bands. Hyperspectral imaging (with more than 10 
wavebands) has been useful in the discrimination 
of very similar plants, for example in weed detection 
(Ustyuzhanin et al., 2016). However, the additional 
data layers create very large files, and storage and 
processing can become challenging. Due to the 
huge interest in unmanned aerial vehicles (UAV), 
more multi- and hyperspectral cameras are offered 
in a lower price range. While multispectral cameras 
are relatively inexpensive, hyperspectral cameras 
are more costly. Consequently, hyperspectral cam-
eras are mainly used in research. With respect to 
practical applications, researchers try to identify 
the most important wavebands and then design 
specialized, less-expensive sensor systems with 
only those wavebands.
Light Detection and Ranging and 
Time-of-flight cameras
As it was mentioned earlier, LiDAR is the acronym 
for Light Detection and Ranging. A LiDAR system 
is a distance sensor which includes a laser and an 
optical sensor. The laser emits a beam of near-mono-
chromatic, nonscattering (coherent) light with high 
energy density. If the light is reflected from a target, 
distance information is extracted by either the trian-
gulation or the time-of-flight (ToF) principle (Hosoi 
and Omasa, 2009). Triangulation-type sensors eval-
uate the spatial shift between the emitted laser beam 
and the reflected beam caused by diffuse reflection 
of the target by an optical array. The sensor, the 
emitted laser, and the reflected light form a triangle, 
which explains the name “triangulation principle” 
(Ehlert et al., 2008). Time-of-flight sensors analyze 
the time it takes to travel from the sensor to the tar-
get and return. The ToF methods are usually based 
on pulsed laser beams, whereas other, more sophis-
ticated methods are based on modulated beams. In 
some ToF sensors, the emitted and reflected beams 
use the same path. In these cases, the beams are 
coaxial. These ToF sensors have advantages over the 
triangulation type sensors because using the same 
path avoids trouble caused by obstacles. However, 
triangulation sensors are regarded as more precise 
when measuring over short distances. Some mod-
ern laser sensors are operating with small beam 
diameters (in the millimeter range), high measuring 
frequency, and high energy density to compensate 
for ambient light and improve the signal.
To capture a larger view of the environment, 
LiDAR systems are usually operated in a scanning 


---

132
mode by rotating or swiveling the beam. Based on 
the laser-derived distance, the angular orientation 
of the laser beam and the position of the laser (in 
3D coordinates), the location of the reflection point 
can be calculated. LiDAR systems can obtain sev-
eral thousand readings per second and create huge 
“point clouds”. To derive the shape (surface) of an 
object, post processing is required to establish a 
“link” between the neighboring points. Thanks to 
powerful lasers, LiDAR systems can operate over 
longer distances. Using long wavelengths (e.g., 1014 
nm) and short pulses makes these systems eye-safe.
Laser-based distance measurements for describ-
ing crop morphology have been found useful in 
several studies. Ehlert et al. (2008) and Gebbers et 
al. (2011) found them suitable for quantifying crop 
biomass and leaf areas. These sensors have been 
extensively tested in vineyards and tree crops to 
estimate shape and leaf area as an input for spray-
ing and other measures (Sanz-Cortiella et al., 2011).
Compared to camera-based stereo vision, laser 
based methods are less sensitive to ambient light 
conditions. The disadvantage with laser-based 
techniques is that post processing is needed to 
build a topology. Time-of-flight cameras can over-
come this problem. They are typically made of 
several LEDs and a matrix of distance sensors. This 
way they create distance images with one shot. 
However, to make ToF cameras affordable, the 
energy of the LEDs and size of the detector matrix 
is limited. Thus, ToF cameras have a low resolu-
tion and the measurable distances are restricted 
to a maximum of about seven meters. A review of 
3D imaging systems for agricultural applications is 
given by Vázquez-Arellano et al. (2016).
Thermal Sensors
Thermal sensors for measuring absolute tempera-
ture or relative temperature (differences) are among 
the oldest sensor systems used in agriculture. Ther-
mometers located in weather stations are used for 
weather forecasting. They also provide input to mod-
els predicting plant growth and fungal infections. 
Electronic thermometers based on thermocouples 
are relatively inexpensive. Thermocouples can be 
attached to leaves to monitor heat stress, and they 
are often integrated into sensor systems to compen-
sate for temperature effects (e.g., in electrical sensor 
systems for measuring water content such as TDR 
and FDR). While thermometers have to be in direct 
contact with the object of interest, infrared (IR) 
thermometers can be used for stand-off measure-
ments. An IR thermometer analyses the thermal 
radiation emitted from an object. The instrument 
includes a lens to focus the radiation onto a detector, 
which is sensitive in a range of about 0.7 to 14 µm.
Heat pulse sensor systems are used to estimate 
the sap flow in stems of fruit trees (James et al., 
2002). The heat pulse velocity method uses a pulsed 
source of heat and two thermometers attached to 
the stem. The thermometers are placed below and 
above the heat source. After applying a pulse, the 
heated water inside the xylem moves upward or 
downward and passes one of the thermometers. 
Thermal cameras cover a spectral range of about 
8 to 14 µm. In research, they are used for assess-
ing water stress in crops (Zia et al., 2011). Regular 
application of thermal imaging for proximal sens-
ing under practical outdoor conditions seems to be 
limited since crop temperature can change quickly 
due to wind and clouds.
Mechanical Sensors
Mechanical sensor systems must be in direct con-
tact with the plant to measure mechanical changes 
within the sensor caused by plants. Dendrometers 
are used for measuring the change of tree diam-
eters (Fernández et al., 2001). While the long-term 
change of the diameter over months and years indi-
cates tree growth, short-term changes within a day 
can indicate stem water content. Dendrometers have 
been used for many years but a mechanical sen-
sor for measuring water content was only recently 
released. The Yara Water-Sensor (Yara International 
ASA, Oslo, Norway) was designed for real-time 
measurements of changes in leaf turgor (Zimmer-
mann et al., 2013). This system is attached to the leaf 
by two stamps equipped with magnets. One stamp 
contains a pressure transducer, and it can remain on 
the leaf for several months.
A mechanical system for continuous mapping of 
biomass in small-grain cereals was released by Claas 
Company (Bielefeld, Germany) in 2003. The so called 
CROP-Meter is based on a pendulum mounted in 
front of the tractor (Ehlert and Dammer, 2006). When 
traveling through a field, the pendulum, which is 
hanging in the stand, is inclined. The measured incli-
nation angle correlates with plant biomass and leaf 
area. The CROP-Meter was used for real-time control 
of nitrogen and fungicide applications.


---

133
Acoustic Sensors
Bats, dolphins and other animals use acoustic echo-
location for navigation and detection of prey. In 
acoustic sensor systems, the reflection of sound is cap-
tured by microphones to determine the distance and 
the direction of a reflector. Similarly to laser-based 
sensors, this principle can be used for crop canopy 
characterization (Shibayama et al., 1985, Llorens et al., 
2011). Llorens et al. (2011) compared ultrasonic and 
LiDAR sensors for canopy characterization in vine-
yards. They reported that crop volume and leaf area 
index were estimated with both sensors with similar 
precision (r2 = 0.5). Compared to LiDAR, the ultra-
sonic sensor neglects finer details but data handling 
is much easier (Llorens et al., 2011). An ultrasonic sen-
sor for precision agriculture called “P3-Sensor US” 
was commercialized by Agricon (Jana, Germany) in 
2014. The system employs an ultrasonic sensor array. 
The on-line morphological characterization, like crop 
height and leaf area, derived from the echoes may be 
used for a site-specific application of fertilizers and 
plant protection chemicals.
Emerging Techniques in Soil and 
Plant Sensing
Laser light backscattering image analysis evalu-
ates the spatial distribution of scattered laser light 
after passing through tissue. These transflective 
images provide information about fruit quality (Ji 
and Zude, 2007) and fungal infection (Lorente et 
al., 2015). Transflective images reflect and transmit 
light and they can be observed over a wide range 
of luminance levels. As discussed previously, chlo-
rophyll fluorescence is a valuable indicator of crop 
vigor. Current commercial chlorophyll fluorescence 
sensor systems use their own light source to induce 
fluorescence. However, it is also possible to detect flu-
orescence induced by sunlight. This approach relies 
on the Fraunhofer Line Discriminator (McFarlane 
et al., 1980) which is calculated from the absorption 
feature of atmospheric oxygen at 762 nm. However, 
high-resolution spectrometers with spectral resolu-
tions of 0.5 nm, or better, are required.
Laser induced breakdown spectroscopy (LIBS) 
is used to assess elemental composition of a sample 
by analyzing optical spectra of a plasma, created by 
a high energy laser impulse. Under laboratory con-
ditions, LIBS was used to detect relevant elements 
like K, P, Mg and Ca in plants and soils (Pouzar et 
al., 2009). However, the sample has to be dried since 
water strongly affects quantification. This currently 
limits the applicability of LIBS in practice.
Similar to LIBS, x-ray fluorescence (XRF) spec-
troscopy is used to determine the elemental 
composition. For XRF spectroscopy, secondary 
X-ray emission spectra are generated by exciting 
the sample with broad-band high energy x-rays 
(gamma rays). If an incoming x-ray hits an electron 
of an inner orbital of an atom, the electron can be 
shifted to a higher orbital. The open position on the 
lower orbital will immediately be filled by another 
electron from a higher orbital. When falling from 
the higher orbital, the electron emits energy in form 
of secondary x-rays. This energy is characteristic for 
the element and the orbitals involved are sensed by 
a silicon drift detector. Portable XRF spectrometers 
are commercially available that can be used for in 
situ analysis of soils and crops. If applied directly 
to fresh leaves, adjustment for leaf thickness and 
water content is required. Compared to LIBS, XRF 
measurements take more time and the detection 
is limited to elements with atomic numbers higher 
than 12 (magnesium). However, XRF instruments 
are currently better suited for practical applications 
(Melquiades and Appoloni, 2004).
Raman spectroscopy is able to discriminate 
many complex molecules, including primary and 
secondary plant metabolites, like proteins, lipids, 
carbohydrates, flavonoids,  and alkaloids, (Schulz 
and Baranska, 2007) as well as phosphate and other 
molecules in soils. However, this kind of analysis 
is only possible after careful sample preparation, 
since fresh plant biomass and soils contain sub-
stances that create a “fluorescence background” 
which often masks other spectral features. Cur-
rently, 
shifted 
excitation 
Raman 
difference 
spectroscopy systems are under development and 
should have the ability to overcome these limita-
tions (Maiwald et al., 2016).
Capillary electrophoresis is based on the sepa-
ration of dissolved ions in an electric field applied 
to a liquid soil extract filled in a capillary. The ions 
are discriminated due to their travel time within 
the capillary. The ions are detected and quantified 
while passing the capacitor electrodes attached 
to the outer wall of the capillary. The electrolyte 
solution for separating the ions must be selected 
carefully. Other relevant tuning parameters of the 
instrument’s setup include the length of the cap-
illary and the voltage applied to the electrolyte 
solution, which generates the electrophoretic of 


---

134
the ions. Capillary electrophoresis is a common 
method in the lab. However, portable systems are 
relatively recent development (Smolka et al., 2016). 
The METOS NPK, a very small and cost-efficient 
microfluidic chip CE system, was recently released 
by Pessl Instruments GmbH (Weiz, Austria).
Nuclear magnetic resonance (NMR) spectros-
copy is based on the magnetic resonance between 
the nucleus of an atom and an external magnetic 
field. It identifies, and in many cases quantifies, the 
chemical forms of the target nuclei (Kizewski et al., 
2011). Recently, a mobile NMR spectrometer was 
developed for analyzing nitrogen phosphorus, and 
potassium content of animal slurry on a manure 
applicator (Sørensen et al., 2015). These results 
indicate that it may be feasible to integrate NMR 
instruments into a mobile soil sensing system.
Gas sensors have gained some interest for detect-
ing acetylene, which is emitted by plants under 
unfavorable conditions such as drought or fungal 
infections. While acetylene is an unspecific stress 
indicator, it is known that plants and infecting fungi 
emit a number of other molecules. To assess biologi-
cal activity in soils it is relatively straight forward to 
analyze the CO2 emission. Adamchuk et al. (2017) 
report experiments with a mobile system they have 
designed based on a nondispersive infrared (NDIR) 
CO2 sensor. NDIR sensors can detect simpler gaseos 
molecules like H2O, CO2, SO2 and NO2. However, at 
low concentrations, NDIR sensors suffer from cross-
sensitivity of these gases. To assess more complex 
molecules electronic noses are used (Wilson and Bai-
etto, 2009). Unfortunately, these sensors are not very 
specific and tend to drift over time (Eifler et al., 2011). 
In the search for more specific and stable detectors 
of gaseous emissions from plants and soils, novel 
approaches based on antibodies and aptamers are 
considered. Aptamers are short DNA or RNA mol-
ecules which bind specifically to a target molecule, 
similar to antibodies.
Sensor Calibration
An ideal soil sensor responds to the variability of a 
single soil or plant attribute, and the sensor reading is 
not dependent on ambient conditions, time, location 
or operator. Unfortunately, every sensor responds 
to multiple factors, and separating these factors is 
not trivial. In the case of proximal soil sensing, an 
acceptable correlation between the sensor output 
and a particular soil property is often site specific. 
Therefore, traditional soil sampling in specific field 
locations has been used to obtain sensor calibration 
data (Adamchuk et al., 2011a). Similarly, sensors esti-
mating N status of crops have to be calibrated for a 
particular, crop, variety, and growth stage and inter-
ference by drought stress or fungal infection can 
lead to grossly wrong results. If spectral sensors or 
multiple sensors are used, multivariate calibration 
methods are necessary to define a functional rela-
tionship between soil or plant attributes. The models 
can then be used to predict the ‘unknown’ attributes 
of new samples from their measured sensor data 
only (Adamchuk et al., 2011b). The most widely used 
multivariate calibration methods are linear regres-
sions, such as stepwise multiple linear regression 
(SMLR), principle component regression (PCR) and 
partial least square regression (PLSR). For example, 
Viscarra Rossel and Adamchuk (2013) used SMLR to 
build a model between soil organic carbon and inde-
pendent variables from a multisensory platform, 
including a gamma-radiometer, an ECa sensor, a vis-
NIR spectrometer and a real-time kinematic global 
positioning system. Ji et al. (2015) used PLSR to fuse 
data measured using a gamma-radiometer, an elec-
tromagnetic induction ECa sensor, and a commercial 
ruggedized platform including a vis-NIR optical 
sensor, a galvanic contact soil ECa sensor, and a pen-
etrometer, along with topographic information to 
predict 12 soil properties. They found that for many 
soil properties the predictions based on data fusion 
were better than those based on an individual sen-
sor. There are also machine learning algorithms, 
such as artificial neural networks (ANN), multivari-
ate adaptive regression splines (MARS), regression 
trees (RT), support vector machine (SVM) and ran-
dom forest (RF), which can handle nonlinear data. 
Mitchel (2012) provides an overview of sensor data 
fusion process. 
Summary
Proximal sensing technologies employ a variety of 
measurement principles to quantify soil and plant 
attributes. With continuously improving quality 
and affordability of sensing systems, these technol-
ogies have become an important part of precision 
agriculture services. While only a few types of sens-
ing systems have been widely adopted, all sensing 
methods described in this chapter have been used 
for applied research. For a number of reasons, cer-
tain sensing principles may not be adoptable in 
production agriculture, but could become reliable 
assistants for environmental assessment and other 


---

135
natural resource management practices. Similarly, 
emerging sensing techniques that have not been 
discussed in this chapter, or have been mentioned 
only briefly, may become popular proximal soil 
and/or plant sensing solutions for precision agri-
culture in the future. Please refer to Chapters 6, 8, 
and 11 to learn about site-specific management of 
agricultural inputs using geospatial data obtained 
by means of different proximal sensing systems.
Acknowledgments
Support for this document was provided by the 
USDA-AFRI Higher Education Grant (2014-04572).
Study Questions
1. What is the difference between proximal 
and remote sensing?
2. Which sensor systems are called “on-the-go”?
3. What measurement methods can be used to 
map apparent soil electrical conductivity?
4. Which soil properties can be successfully 
predicted using vis–NIR spectroscopy?
5. What plant attributes can be detected using 
LiDAR and ultrasonic measurements?
6. What sensing principle is frequently used 
to detect differences in N stress in crops?
7. Why is proximal sensing system calibra-
tion important?
References
Adamchuk, V.I., B. Allred, J. Doolittle, K. Grote, and 
R.A. Viscarra Rossel. 2015. Tools for proximal soil 
sensing. In: C. Ditzler and L. West, editors, Soil 
survey manual. In: USDA, editors, USDA Hand-
book 18. USDA Natural Resources Conservation 
Service, Washington, D.C. 
Adamchuk, V.I., C.R. Hempleman, and D.G. Jahraus. 
2009. On-the-go capacitance sensing of soil water 
content. Paper No. MC09-201. ASABE. St. Joseph, MI. 
Adamchuk, V.I., J.W. Hummel, M.T. Morgan, and 
S.K. Upadhyaya. 2004. On-the-go soil sensors for 
precision agriculture. Comput. Electron. Agric. 
44(1):71–91. doi:10.1016/j.compag.2004.03.002
Adamchuk, V.I., E. Lund, B. Sethuramasamyraja, M.T. 
Morgan, A. Dobermann, and D.B. Marx. 2005. 
Direct measurement of soil chemical properties 
on-the-go using ion-selective electrodes. Comput. 
Electron. Agric. 48(3):272–294. doi:10.1016/j.com-
pag.2005.05.001
Adamchuk, V.I., M.T. Morgan, and D.R. Ess. 1999. An 
automated sampling system for measuring soil pH. 
Trans. ASAE 42:885–892. doi:10.13031/2013.13268
Adamchuk, V.I., R.A. Viscarra Rossel, D.B. Marx, and 
A.K. Samal. 2011a. Using targeted sampling to 
process multivariate soil sensing data. Geoderma 
163(1-2):63–73. doi:10.1016/j.geoderma.2011.04.004
Adamchuk, V.I., R.A. Viscarra Rossel, K.A. Sudduth, 
and P. Schulze Lammers. 2011b. Sensor fusion for 
precision agriculture. In: C. Thomas, editor, Sen-
sor fusion–Foundation and applications. InTech, 
Rijeka, Croatia. p. 27-40.
Adamchuk, V., F. Reumont, J. Kaur, J. Whalen, and N. 
Adamchuk-Chala. 2017. Proximal sensing of soil 
biological activity fro precision agriculture. In: J. 
Taylor, editor, Advances in animal biosciences, 
Proceedings of the 11th European Conference on 
Precision Agriculture, 8:406-411. 
Allred, B.J., D. Groom, M.R. Ehsani, and J.J. Daniels. 
2008. Resistivity methods. In: B.J. Allred, J.J. 
Daniels, and M.R. Ehsani, editors, Handbook of 
agricultural geophysics. CRC Press, Taylor and 
Francis, Boca Raton, FL. p. 85–108. 
Andrade-Sánchez, P., S.K. Upadhyaya, and 
B.M. Jenkins. 2007. Development, construc-
tion, and field evaluation of a soil compac-
tion profile sensor. Trans. ASABE 50:719–725. 
doi:10.13031/2013.23126
Baret, F., and T. Fourty. 1997. Radiometric estimates 
of nitrogen status of leaves and canopies. In: G. 
Lemaire, editor, Diagnosis of the nitrogen status 
in crops. Springer-Verlag, Berlin, Germany. p. 
201–227. doi:10.1007/978-3-642-60684-7_12
Bongi, G., A. Palliotti, P. Rocchi, I. Moya, and Y. Goulas. 
1994. Spectral characteristics and a possible topologi-
cal assignment of blue green fluorescence excited by 
UV laser on leaves of unrelated species. Remote Sens. 
Environ. 47:55–64. doi:10.1016/0034-4257(94)90128-7
Bowen, T.R., B.G. Hopkins, J.W. Ellsworth, A.G. Cook, 
and S.A. Funk. 2005. In-season variable rate N in 
potato and barley production using optical sens-
ing instrumentation, In: Proceedings of Western 
Nutrient Management Conference, Nutrient Man-
agement and Water Quality (WERA-103) Com-
mittee, Salt Lake City, Utah 6:141–148. 
Bredemeier, C., and U. Schmidhalter. 2003. Non-con-
tacting chlorophyll fluorescence sensing for site-
specific nitrogen fertilization in wheat and maize. 
In: Proceedings of the 4th European Conference on 
Precision Agriculture, 103-108. Wageningen Aca-


---

136
demic Publishers, Wageningen, The Netherlands. 
Busemeyer, L.D.M., and K. Möller. 2013. BreedVision- A 
multi-sensor platform for non-destructive field-
based phenotyping in plant breeding. Sensors (Basel 
Switzerland) 13:2830–2847. doi:10.3390/s130302830
Cartelat, A., Z.G. Cerovic, Y. Goulas, S. Meyer, C. 
Lelarge, J.L. Prioul, A. Barbottin, M.H. Jeuffroy, 
P. Gate, G. Agati, and I. Moya. 2005. Optically as-
sessed contents of leaf polyphenolics and chloro-
phyll as indicators of nitrogen deficiency in wheat 
(Triticum aestivum L.). Field Crops Res. 91:35–49. 
doi:10.1016/j.fcr.2004.05.002
Cerovic, Z.G., M. Bergher, Y. Goulas, S. Tosti, and I. 
Moya. 1993. Simultaneous measurement of changes 
in red and blue fluorescence in illuminated isolated 
chloroplasts and leaf pieces: The contribution of 
NADPH to the blue fluorescence signal. Photo-
synth. Res. 36:193–204. doi:10.1007/BF00033038
Cerovic, Z., G.Y. Goulas, L. Camenen, G. Guyot, J.M. 
Briantais, F. Morales, and I. Moya. 1995. Scaling fluo-
rescence signals from the chloroplast to the canopy 
level. In: G. Guyot, editor, Photosynthesis and remote 
sensing. EARSeL, Montpellier, France. p. 21-27. 
Cerovic, Z.G., G. Samson, F. Morales, N. Tremblay, and 
I. Moya. 1999. Ultraviolet-induced fluorescence 
for plant monitoring: Present state and prospects. 
Agronomie 19:543–578. doi:10.1051/agro:19990701
Christy, C.D. 2008. Real-time measurement of soil at-
tributes using on-the-go near infrared reflectance 
spectroscopy. Comput. Electron. Agric. 61:10–19. 
doi:10.1016/j.compag.2007.02.010
Corwin, D.L., and S.M. Lesch. 2001. Application of 
soil electrical conductivity to precision agricul-
ture: Theory, principles, and guidelines. Agron. J. 
95:455–471. doi:10.2134/agronj2003.0455
Dammer, K.H., B. Möller, and B. Rodemann. 2011. 
Detection of head blight (Fusarium ssp.) in win-
ter wheat by color and multispectral image 
analyses. Crop Prot. 30:420–428. doi:10.1016/j.
cropro.2010.12.015
Daniels, D.J., D.J. Gunton, and H.F. Scott. 1988. Intro-
duction to subsurface radar. IEEE Proceedings 
F- Radar. Signal Process. 135:278–320. 
Daughtry, C.S.T., M.S. Walthall, E. Kim, E. Brown 
de Colstoun, and J.E. Mcmurtrey. 2000. Estimat-
ing corn leaf chlorophyll concentration from leaf 
and canopy reflectance. Remote Sens. Environ. 
74:229–239. doi:10.1016/S0034-4257(00)00113-9
Dose, H.L., Y. He, R.K. Owens, D. Hopkins, B. 
Deutsch, J. Lee, D.E. Clay, C. Reese, D.D. Malo, 
and T.M. DeSutter. 2017. Predicting electrical 
conductivity of the saturation extract from a 1:1 
solution to water ration. Comm. Soil Sci Plant 
Anal. 48:2148–2154.
Ehlert, D., and K.H. Dammer. 2006. Widescale testing 
of the Crop-meter for site-specific farming. Precis. 
Agric. 7:101–115. doi:10.1007/s11119-006-9003-z
Ehlert, D., H.J. Horn, and R. Adamek. 2008. Mea-
suring crop biomass density by laser triangu-
lation. Comput. Electron. Agric. 61:117–125. 
doi:10.1016/j.compag.2007.09.013
Eifler, J., E. Martinelli, and M. Santonico. 2011. Differ-
ential detection of potentially hazardous fusarium 
species in wheat grains by an electronic nose. PLoS 
One 6(6):e21026. doi:10.1371/journal.pone.0021026
Ferguson, R.B., J.D. Luck, and R. Stevens. 2017. De-
veloping prescriptive soil nutrient maps. In: D.E. 
Clay, S.A. Clay, and S.A. Bruggeman, editors, 
Practical mathematics for precision farming. ASA, 
CSSA, SSSA, Madison, WI.
Fernández, J.E., M.J. Palomoa, and A. Díaz-Espejo. 
2001. Heat-pulse measurements of sap flow in 
olives for automating irrigation: Tests, root flow 
and diagnostics of water stress. Agric. Water Man-
age. 51:99–123. doi:10.1016/S0378-3774(01)00119-6
Gebbers, R., and V. Adamchuk. 2010. Precision agri-
culture and food security. Science 327:828–831. 
doi:10.1126/science.1183899
Gebbers, R., D. Ehlert, and R. Adamek. 2011. Rapid 
mapping of the leaf area index in agricultural crops. 
Agron. J. 103:1532–1541. doi:10.2134/agronj2011.0201
Gebbers, R., H. Tavakoli, and R. Herbst. 2013. Crop 
sensor readings in winter wheat as affected by 
nitrogen and water supply. In: J. Stafford, editor, 
Precision agriculture ’13, Proceedings of the 9th 
European Conference on Precision Agriculture, 
Lleida, Spain. Wageningen Academic Publishers, 
Wageningen, The Netherlands. p. 79-86
Gitelson, A.A., and M.N. Merzlyak. 1996. Signature 
analysis of leaf reflectance spectra: Algorithm 
development for remote sensing of chlorophyll. 
J. Plant Physiol. 148:494–500. doi:10.1016/S0176-
1617(96)80284-7
Gitelson, A.A., M.N. Merzlyak, and H.K. Lichtenthal-
er. 1996. Detection of red edge position and chlo-
rophyll content by reflectance measurements near 
700 nm. J. Plant Physiol. 148:501–508. doi:10.1016/
S0176-1617(96)80285-9
Gonzalez, R.C., R.E. Woods, and S.L. Eddins. 2004. 
Digital image processing using MATLAB. Pren-


---

137
tice Hall, Upper Saddle River, NJ. 
He, Y., T.M. DeSutter, J. Norland, A. Chatterjee, F. 
Casey, and D.E. Clay. 2018. Prediction of soil 
sodicity and the development of soil management 
zones in low-relief sodic soils. Precision agricul-
ture (In Press).
Heege, H.J., S. Reusch, and E. Thiessen. 2008. Pros-
pects and results for optical systems for site-spe-
cific on-the-go control of nitrogen-top-dressing in 
Germany. Precis. Agric. 9:115–131. doi:10.1007/
s11119-008-9055-3
Hosoi, F., and K. Omasa. 2009. Estimating vertical 
plant area density profile and growth parameters 
of a wheat canopy at different growth stages 
using three-dimensional portable lidar imaging. 
ISPRS J. Photogramm. Remote Sens. 64:151–158. 
doi:10.1016/j.isprsjprs.2008.09.003
Hemmat, A., and V.I. Adamchuk. 2008. Sensor sys-
tems for measuring soil compaction: Review and 
analysis. Comput. Electron. Agric. 63:89–103. 
doi:10.1016/j.compag.2008.03.001
Huisman, J.A., S.S. Hubbard, J.D. Redman, and A.P. 
Annan. 2003. Measuring soil water content with 
ground penetrating radar: A review. Vadose Zone 
J. 2:476–491. doi:10.2136/vzj2003.4760
Hummel, J.W., L.D. Gaultney, and K.A. Sudduth. 
1996. Soil property sensing for site-specific crop 
management. Comput. Electron. Agric. 14:121–
136. doi:10.1016/0168-1699(95)00043-7
James, S.A., M.J. Clearwater, and F.C. Meinzer. 2002. 
Heat dissipation sensors of variable length for 
the measurement of sap flow in trees with deep 
sapwood. Tree Physiol. 22:277–283. doi:10.1093/
treephys/22.4.277
Ji. B., and M. Zude. 2007. Predicting soluble solid 
content and firmness in apple fruit by means of 
laser light backscattering image analysis. Journal 
of Food Engineering 82:58-67.
Ji, W., V. Adamchuk, A. Biswas, N. Dhawale, B. Su-
darsan, Y. Zhang, R. Viscarra Rossel, and Z. Shi. 
2016. Assessment of soil properties in situ using 
a prototype portable MIR spectrometer in two 
agricultural fields. Biosystems Eng. 152:14–27. 
doi:10.1016/j.biosystemseng.2016.06.005
Ji, W., V. Adamchuk, A. Biswas, and A. Mat Su. 2015. 
Simultaneous measurement of multiple soil prop-
erties through proximal sensors fusion. In: Pro-
ceedings of the 4th Global Workshop on Proximal 
Soil Sensing, Hangzhou University, Hangzhou, 
China. 12–15 May 2015. 
Ji, W., Z. Shi, J. Huang, and S. Li. 2014. In situ measurement 
of some soil properties in paddy soil using visible and 
near-infrared spectroscopy. PLoS One 9:1–11. 
Kizewski, F., Y.T. Liu, and A. Morris. 2011. Spectro-
scopic approaches for phosphorus speciation in 
soils and other environmental systems. J. Environ. 
Qual. 40:751–766. doi:10.2134/jeq2010.0169
Knight, R. 2001. Ground penetrating radar for environ-
mental applications. Annu. Rev. Earth Planet. Sci. 
29:229–255. doi:10.1146/annurev.earth.29.1.229
Kuang, B., H.S. Mahmood, and M.Z. Quraishi. 2012. 
Sensing soil properties in the laboratory, in situ, 
and on-line: A review. Adv. Agron. 114:155–223. 
doi:10.1016/B978-0-12-394275-3.00003-1
Lambot, S., J. Rhebergen, I. van den Bosch, E.C. Slob, 
and M. Vanclooster. 2004. Measuring the soil water 
content profile of a sandy soil with an off-ground 
monostatic ground penetrating radar. Vadose Zone 
J. 3:1063–1071. doi:10.2136/vzj2004.1063
Li, Y., D. Chen, C.N. Walker, and J.F. Angus. 2010. 
Estimating the nitrogen status of crops using a 
digital camera. Field Crops Res. 118:221–227. 
doi:10.1016/j.fcr.2010.05.011
Liu, W., L.D. Gaultney, and M.T. Morgan. 1993. Soil 
texture detection using acoustic methods. ASAE 
Paper No. 93-1015. ASAE, St. Joseph, MI. 
Liu, W., S.K. Upadhyaya, T. Kataoka, and S. Shibusa-
wa. 1996. Development of a texture/soil compac-
tion sensor. In: P.C. Robert, R.H. Rust, and E.W. 
Larson, editors, Proceedings of the 3rd Interna-
tional Conference on Precision Agriculture, 23-26 
June 2016. Minneapolis, MN. ASA, CSSA, SSSA, 
Madison, WI. p. 617-630.
Llorens, J., E. Gil, J. Llop, and A. Escolar. 2011. Ultrasonic 
and LIDAR sensors for electronic canopy character-
ization in vineyards: Advances to improve pesticide 
application methods. Sensors (Basel Switzerland) 
11:2177–2194. doi:10.3390/s110202177
López, O., M.M. Rach, and H. Migallon. 2012. Moni-
toring pest insect traps by means of low-power 
image sensor technologies. Sensors (Basel Swit-
zerland) 12:15801–15819. doi:10.3390/s121115801
Lorente, D., M. Zude, and C. Idler. 2015. Laser-light 
backscattering imaging for early decay detection 
in citrus fruit using both a statistical and a physi-
cal model. J. Food Eng. 154:76–85. doi:10.1016/j.
jfoodeng.2015.01.004
Machado, S., E.D. Bynum, T.L. Archer, R.J. Lascano, 
L.T. Wilson, J. Bordovsky, E. Segarra, K. Bronson, 
D.M. Nesmith, and W. Xu. 2000. Spatial and tem-


---

138
poral variability of corn grain yield: Site-specific 
relationships of biotic and abiotic factors. Precis. 
Agric. 2:359–376. doi:10.1023/A:1012352032031
Maiwald, M., A. Müller, and B. Sumpf. 2016. A portable 
shifted excitation Raman difference spectroscopy 
system: Device and field demonstration. J. Raman 
Spectrosc. 47:1180–1184. doi:10.1002/jrs.4953
Major, D.J., R. Baumeister, A. Touré, and S. Zhao. 2001. 
Methods of measuring and characterizing the ef-
fects of stresses on leaf and canopy signatures. In: J. 
Schepers and T. VanToai, editors, Digital imaging 
and spectral techniques: Applications to precision 
agriculture and crop physiology. American Society 
of Agronomy, Minneapolis, MN. p. 81-93. 
Melquiades, F.L., and C.R. Appoloni. 2004. Ap-
plication of XRF and field portable XRF 
for environmental analysis. J. Radioanal. 
Nucl. Chem. 262:533–541. doi:10.1023/
B:JRNC.0000046792.52385.b2
McFarlane, J.C., R.D. Watson, and A.F. Theisen. 
1980. Plant stress detection by remote measure-
ment of fluorescence. Appl. Opt. 19:3287–3289. 
doi:10.1364/AO.19.003287
Mitchel, H.B. 2012. Data fusion: Concepts and 
ideas, 2nd ed. Springer, Berlin, Germany. 
doi:10.1007/978-3-642-27222-6
Morales, F., Z.G. Cerovic, and I. Moya. 1996. Time-re-
solved blue-green fluorescence of sugar beet (Beta 
vulgaris l.) leaves. Spectroscopic evidence for the 
presence of ferulic acid as the main fluorophore of 
the epidermis. Biochim. Biophys. Acta 1273:251–
262. doi:10.1016/0005-2728(95)00153-0
Moran, M.S., Y. Inoue, and E.M. Barnes. 1997. Opportuni-
ties and limitations for image-based remote sensing 
in precision crop management. Remote Sens. Envi-
ron. 61:319–346. doi:10.1016/S0034-4257(97)00045-X
Mouazen, A.M., M.R. Maleki, and L. Cockx. 2009. Opti-
mum three-point link set up for optimal quality of soil 
spectra collected during on-line measurement. Soil 
Tillage Res. 103:144–152. doi:10.1016/j.still.2008.10.006
Moya, I., G. Guyot, and Y. Goulas. 1992. Remotely 
sensed blue and red fluorescence emission for 
monitoring vegetation. ISPRS J. Photogramm. 
Remote Sens. 47:205–231. doi:10.1016/0924-
2716(92)90033-6
Pan, L., V.I. Adamchuk, D.L. Martin, M.A. Schroeder, 
and R.B. Ferguson. 2013. Analysis of soil water 
availability by integrating spatial and temporal 
sensor-based data. Precis. Agric. 14:414–433. 
doi:10.1007/s11119-013-9305-x
Penuelas, J., F. Baret, and I. Filella. 1995. Semi-empirical 
indices to assess carotenoids chlorophyll a ratio from 
leaf spectral reflectance. Photosynthetica 31:221–230. 
Pouzar, M., T. Černohorský, and M. Průšová. 2009. 
LIBS analysis of crop plants. J. Anal. At. Spectrom. 
24:953–958. doi:10.1039/b903593a
Raun, W.R., G.V. Johnson, H. Sembiring, E.V. 
Lukina, J.M. LaRuffa, W.E. Thomason, S.B. 
Phillips, J.B. Solie, M.L. Stone, and R.W. Whit-
ney. 1998. Indirect measures of plant nutrients. 
Commun. Soil Sci. Plant Anal. 29:1571–1581. 
doi:10.1080/00103629809370050
Raun, W.R. J.B. Solie, G.V. Johnson, M.L. Stone, R.W. 
Mullen, K.W. Freeman, W.E. Thomason, and E.V. 
Lukina. 2002. Improving nitrogen use efficiency in 
cereal grain production with optical sensing and 
variable rate application. Agron. J. 94:815–840.
Robles-Kelly, A., and C.P. Huynh. 2013. Imaging 
spectroscopy for scene analysis. Springer, Lon-
don. doi:10.1007/978-1-4471-4652-0
Sanz-Cortiella, R., J. Llorens, and A. Escolà. 2011. Inno-
vative LIDAR 3D dynamic measurement system to 
estímate fruit-tree leaf area. Sensors (Basel Switzer-
land) 11:5769–5791. doi:10.3390/s110605769
Scharf, P.C., and J.A. Lory. 2002. Calibrating corn 
color from aerial photographs to predict sidedress 
nitrogen need. Agron. J. 94:397–404. doi:10.2134/
agronj2002.3970
Schröder, J.J., J.J. Neeteson, O. Oenema, and P.C. 
Struik. 2000. Does the crop or the soil indicate 
how to save nitrogen in maize production? 
Reviewing the state of the art. Field Crops Res. 
66:151–164. doi:10.1016/S0378-4290(00)00072-1
Schulz, H., and M. Baranska. 2007. Identification and 
quantification of valuable plant substances by IR 
and Raman spectroscopy. Vib. Spectrosc. 43:13–
25. doi:10.1016/j.vibspec.2006.06.001
Sembiring, H., H.L. Lees, W.R. Raun, G.V. Johnson, 
J.B. Solie, M.L. Stone, M.J. DeLeon, E.V. Lukina, 
D.A. Cossey, J.M. LaRuffa, C.W. Woolfolk, 
S.B. Phillips, and W.E. Thomason. 2000. Effect 
of growth stage and variety on spectral radi-
ance in winter wheat. J. Plant Nutr. 23:141–149. 
doi:10.1080/01904160009382003
Shibayama, M., T. Akiyama, and K. Munatkata. 1985. 
A portable field ultrasonic sensor for crop canopy 
characterization. Remote Sens. Environ. 18:269–
279. doi:10.1016/0034-4257(85)90062-8
Shibusawa, S. 2006. Soil sensors for precision agricul-
ture. In: A. Srinivasan, editor, Handbook of preci-


---

139
sion agriculture: Principles and applications, CRC 
Press, New York. 
Smolka, M., D. Puchberger-Enengl, and M. Bipoun. 
2016. A mobile lab-on-a-chip device for on-site 
soil nutrient analysis. Precis. Agric. 1:1–17. 
Sørensen, M.K., O. Jensen, and O.N. Bakharev. 2015. 
NPK NMR sensor: Online monitoring of ni-
trogen, phosphorus, and potassium in animal 
slurry. Anal. Chem. 87:6446–6450. doi:10.1021/acs.
analchem.5b01924
Solie, J.B., W.R. Raun, R.W. Whitney, M.L. Stone, 
and J.D. Ringer. 1996. Optical sensor based 
field element size and sensing strategy for ni-
trogen application. Trans. ASAE 39:1983–1992. 
doi:10.13031/2013.27700
Sticksel, E., F.X. Maidl, J. Schaechtl, G. Huber, and 
J. Schulz. 2001. Laser-induced chlorophyll fluo-
rescence- a tool for online detecting nitrogen 
status in crop stands. In: Proceedings of the Third 
European Conference on Precision Agriculture, 
Agro Montpellier and Ecole Nationale Supéri-
eure Agronomique de Montpellier, Montpellier, 
France. p. 959-964
Sudduth, K.A., J.W. Hummel, and S.J. Birrell. 1997. 
Sensors for site-specific management. In: F.T. 
Pierce and E.J. Sadler, editors, The state of site-
specific management for agriculture. ASA-CSSA-
SSSA, Madison, WI. p. 183-210. 
Teal, R.K., B. Tubana, K. Girma, K.W. Freeman, D.B. 
Arnall, O. Walsh, and W.R. Raun. 2006. In-season 
prediction of corn grain yield potential using 
normalized difference vegetation index. Agron. J. 
98:1488–1494. doi:10.2134/agronj2006.0103
Tekeste, M.Z., T.E. Grift, and R.L. Raper. 2002. Acous-
tic compaction layer detection. ASAE Paper No. 
02-1089. American Society of Agricultural Engi-
neers, St. Joseph, MI. 
Tekin, Y., B. Kuang, and A.M. Mouazen. 2013. Poten-
tial of on-line visible and near infrared spectros-
copy for measurement of pH for deriving variable 
rate lime recommendations. Sensors (Basel Swit-
zerland) 13:10177–10190. doi:10.3390/s130810177
Ushada, M., H. Murase, and H. Fukuda. 2007. Non-
destructive sensing and its inverse model for 
canopy parameters using texture analysis and ar-
tificial neural network. Comput. Electron. Agric. 
57:149–165. doi:10.1016/j.compag.2007.03.005
Ustyuzhanin, A., K. Dammer, and A. Giebel. 2016. Dis-
crimination of common ragweed (Ambrosia artemisi-
ifolia) and mugwort (Artemisia vulgaris) based on bag 
of visual words model. Weed Technol. 2016:1–12. 
Valentini, R., G. Cecchi, P. Mazzinghi, G. Scarascia-
Mugnozza, G. Agati, M. Bazzani, P. De Angelis, 
F. Fusi, G. Matteucci, and V. Raimondi. 1994. 
Remote sensing of chlorophyll a fluorescence of 
vegetation canopies: Physiological significance 
of fluorescence signal in response to environ-
mental stresses. Remote Sens. Environ. 47:29–35. 
doi:10.1016/0034-4257(94)90124-4
Vázquez-Arellano, M., H.W. Griepentrog, and D. 
Reiser. 2016. 3D imaging systems for agricultural 
applications– A review. Sensors (Basel Switzer-
land) 16:618. doi:10.3390/s16050618
Viscarra Rossel, R.A., and V.I. Adamchuk. 2013. Proxi-
mal soil sensing. In: M.A. Oliver, T.F.A. Bishop, 
and B.P. Marchant, editors, Precision agriculture 
for sustainability and environmental protection.. 
Routledge, Abingdon, UK. p. 99-118. 
Viscarra Rossel, R.A., V.I. Adamchuk, K.A. Sudduth, N.J. 
McKenzie, and C. Lobsey. 2011. Proximal soil sens-
ing: An effective approach for soil measurements in 
space and time, Chapter 5. Adv. Agron. 113:237–283. 
Viscarra Rossel, R.A., T. Behrens, E. Ben-Dor, D.J. 
Brown, J.A.M. Demattê, K.D. Shepherd, Z. Shi, B. 
Stenberg, A. Stevens, V. Adamchuk, H. Aïchi, B.G. 
Barthès, H.M. Bartholomeus, A.D. Bayer, M. Ber-
noux, K. Böttcher, L. Brodský, C.W. Du, A. Chap-
pell, Y. Fouads, V. Genot, C. Gomez, S. Grunwald, 
A. Gubler, C. Guerrero, C.B. Hedley, M. Knadel, 
H.J.M. Morrás, M. Nocita, L. Ramirez-Lopez, P. 
Roudier, E.M. Rufasto Campos, P. Sanborn, V.M. 
Sellitto, K.A. Sudduth, B.G. Rawlins, C. Walter, 
L.A. Winowiecki, S.Y. Hong, and W. Ji. 2016. A 
global spectral library to characterize the world’s 
soil. Earth Sci. Rev. 155:198–230. doi:10.1016/j.
earscirev.2016.01.012
Viscarra Rossel, R.A., M. Gilbertsson, L. Thylen, O. 
Hansen, S. McVey, and A.B. McBratney. 2005. Field 
measurements of soil pH and lime requirement 
using an on-the-go soil pH and lime requirement 
measurement system. In: J.V. Stafford, editor, 
Precision agriculture ’05. Wageninen Academic 
Publishers, Wageninen, The Netherlands.
Viscarra Rossel, R.A., H.J. Taylor, and A.B. McBratney. 
2007. Multivariate calibration of hyperspectral 
g-ray energy spectra for proximal soil sensing. 
Eur. J. Soil Sci. 58:343–353. doi:10.1111/j.1365-
2389.2006.00859.x
Viscarra Rossel, R.A., C. Lobsey, C. Sharman, P. Flick, 
G. McLachlan. 2017. Novel proximal sensing for 
monitoring soil organic C stocks and condition. 
Environmental Science & Technology 51:5630-
5641 doi:10.1021/acs.est7b00889


---

140
Viscarra Rossel, R.A., D.J.J. Walvoort, and A.B. McBrat-
ney. 2006. Visible, near infrared, mid infrared or com-
bined diffuse reflectance spectroscopy for simultane-
ous assessment of various soil properties. Geoderma 
131:59–75. doi:10.1016/j.geoderma.2005.03.007 
Waiser, T.H., C.L.S. Morgan, and D.J. Brown. 2007. In: situ 
characterization of soil clay content with visible near-
infrared diffuse reflectance spectroscopy. Soil Sci. 
Soc. Am. J. 71:389–396. doi:10.2136/sssaj2006.0211
Walburg, G., M.E. Bauer, C.S.T. Daughtry, and T.L. 
Housley. 1982. Effects of nitrogen nutrition on the 
growth, yield, and reflectance characteristics of 
corn canopies. Agron. J. 74:677–683. doi:10.2134/
agronj1982.00021962007400040020x
Wilson, A.D., and M. Baietto. 2009. Applications and 
advances in electronic-nose technologies. Sensors 
(Basel Switzerland) 9:5099–5148. 
Wilson, J.P., and J.C. Gallant. 2000. Terrain analysis. Prin-
ciples and applications. John Wiley & Sons, New York. 
Wong, M.T.F., Y. Oliver, and M.J. Robertson. 2009. 
Gamma-radiometric assessment of soil depth 
across a landscape not measurable using electro-
magnetic surveys. Soil Sci. Soc. Am. J. 73:1261–
1267. doi:10.2136/sssaj2007.0429
Zia, S., K. Spher, and D. Wenyong. 2011. Monitoring 
physiological responses to water stress in two 
maize varieties by infrared thermography. Int. J. 
Agric. Biol. Eng. 3:7–15. 
Zimmermann, U., R. Bitter, and P.E.R. Marchiori. 
2013. A non-invasive plant-based probe for con-
tinuous monitoring of water stress in real time: A 
new tool for irrigation scheduling and deeper in-
sight into drought and salinity stress physiology. 
Theor. Exp. Plant Physiol. 25:2–11. doi:10.1590/
S2197-00252013000100002
