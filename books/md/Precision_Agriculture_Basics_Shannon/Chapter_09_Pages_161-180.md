# Pages 161-180

*Source: Precision Agriculture Basics (Shannon), pages 161-180*

159
reduced by developing an application map that 
accounts for these time delays.
Variable Rate Systems for Liquid 
Application
Flow-based System
A “flow-based” control system regulates the 
flow to vary the rate (Fig. 11.4). Flow-based sys-
tems are commonly used because it is easier to 
manage than pressure-based systems. To setup 
a flow-based system, the operator programs the 
flow meter and regulating valve calibration num-
bers (VCN) as instructed by the manufacturer. 
Once the controller is programmed, the operator 
rarely needs to alter the recommended VCNs. The 
flow meter calibration number establishes sys-
tem flow rate mapping, whereas the VCN defines 
the expected response of the control valve motor. 
The VCN should be carefully selected to imple-
ment optimal system response (Sharda et al., 
2015). Additional information on flow- and pres-
sure-based systems are available in Chapter 10 
(Franzen, 2018).
The rate controller for a liquid application sys-
tem needs to compute the flow rate in the amount 
of product per unit of time to issue the proper 
command signal. For each nozzle, the control-
ler calculates a desired flow based on the desired 
application rate, the speed, and the application 
width. Equation [11.1] shows the type of calcula-
tions needed to determine the nozzle flow rate.
To determine the total flow rate from the tank, 
multiply the per-nozzle flowrate value from Eq. 
[11.1] by the number of nozzles. This equation is 
useful when application rate is broken down into 
sections since it allows the flowrate to be calculated 
for individual nozzles or a group of nozzles.
Automatic Section Control Technology
Many variable-rate control systems employ 
automatic section control (ASC) technology. Auto-
matic section controls can turn a nozzle, section of 
a boom, or an entire boom either ON or OFF boom 
(Fig. 11.5), as the system moves through the field. 
In sprayers, the ASC uses boom section shut-off 
valves or nozzle solenoids, whereas in dry fertil-
izer spreaders proportional PWM valves are used, 
while planters use row-unit motors. The controller 
automatically disables control-section(s) in areas 
previously applied with crop input or in no-appli-
cation areas using coverage maps stored in the 
controller. Automatic section control can provide 
cost savings and improved environmental stew-
ardship due to reduction of overapplication and 
unwanted application in buffer strips or waterways. 
Although many section control units allow the 
operator to manually shutoff of individual sections, 
an ASC rate controller can more effectively control 
sections than any human operator. This allows for 
minimizing overlaps and missed areas while maxi-
mizing operator and machine productivity.
Automatic section control rate controllers 
track the location of each section with respect to 
field boundaries, keep-out zones, and previously 
applied areas as the machine moves through a 
field. The controller automatically manages the 
ON and OFF state of each section, while also man-
aging the flow rate for each section. The controller 
also stores the ON or OFF state and application 
rates for each point, that can be used to produce 
an As Applied map. The system application rate is 
managed through a closed loop feedback control 
scheme as described in Chapter 10 (Franzen, 2018).
Automatic Section Control on Sprayers
The flow of product to the boom is shut ON and 
OFF using a boom shut-off valve (Fig. 11.4 and 
11.5). These valves allow the operator to shut the 
sprayer ON and OFF when turning at the field 
boundaries. Most agricultural sprayers have 
booms split into what are termed “boom-sections” 
allowing for independent control. This setup per-
mits the operator to manually turn a portion of the 
boom OFF versus the entire boom using a switch 
box located in the operator’s station. Partial boom 
width can be required at times during field opera-
tion. Therefore, turning sections OFF can reduce 
overapplication of product. In the United States, 
two-way boom shut-off valves are popular on 
agricultural sprayers.
The control system commonly uses a global 
positioning system (GPS) receiver to provide 
speed measurements. The target system flow is 
a function of ground speed, width of spray, and 
the application rate (L ha-1 or gallons per acre) as 
defined by the operator. The control system uses 
flow
nozzle
gal
min
 DesiredRate gal
acre   Speed mile
hour   ApplicatorWidth ft   
1 hr
60 min
5280ft
mile
acre
43560ft2 	
	
	
 [11.1]


---

160
Fig. 11.5. Overview of the typical components and setup for a sprayer equipped with automatic section control.
feedback from the system flow meter to adjust flow 
rates. The two-way boom valve is simply an ON 
or OFF boom valve which either allows (on-state) 
or does not allow (off-state) product flow to the 
boom-section (Fig. 11.6). When the two-way boom 
valve is shut off, the product volume intended for 
that boom section is not delivered. A sprayer setup 
with  two-way boom shut-off valves uses flow 
feedback to adjust the flow rate to the number of 
boom valves that are turned ON. This system flow 
regulation, conserves target application rate (L 
ha-1) and is termed as flow compensation.
The benefits of section control are reductions in 
the amount of land where chemical are under- and 
overapplied. Underapplication of chemical may not 
be sufficient to effectively control pests (Hoehne 
and Brumett, 1982), which can result in yield loss 
or increased pest resistance. Overapplication of 
Fig. 11.4. A typical microprocessor based rate control system.


---

161
chemical, on the other hand, can inrease costs and 
produce environmental problems (Grisso et al., 
1989; Miller and Smith 1992). Automatic section 
control reduces these risks (Luck et al., 2010a). An 
additional benefit is reduction in frequency of load-
ing inputs into the machine since less material is 
wasted during spray application. The biggest bene-
fit of ASC is a 6.2 to 12% decrease in overapplication 
(Luck et al., 2010b).
Pulse Width Modulation Technology
A Pulse Width Modulation (PWM) system utilizes 
solenoid valves mounted at each individual nozzle 
to provide automatic proportional flow compensa-
tion based on the speed of the sprayer and desired 
application rate. The solenoid valve is an electromag-
net that opens and closes the nozzle flow using a 
plunger held in the closed position by a spring. Pulse 
width modulation is covered in Chapter 10 (Fran-
zen, 2018). Figure 11.6 shows the effect of the spray 
pattern at two different duty cycle settings. In prac-
tice, the cycles are generally fast enough to produce 
a relatively uniform spray pattern. Commercially 
available PWM systems from Capstan, Raven and 
Teejet operate on 10 Hz PWM frequency, which 
means they have ten ON-OFF cycles per second. 
This provides a 100 ms cycle time to operate the sole-
noids mounted on each nozzle. John Deere’s newly 
released PWM nozzle body operates at 30 cycles per 
second.
A 10 Hz PWM system at 40% duty cycle means that 
during each 100 ms cycle, the nozzle solenoid will be 
in the On-state for 40 ms and the Off-state for 60 ms. 
The same system at 80% duty cycle means the nozzle 
will be in the On-state for 80 ms (Fig. 11.6). Therefore, 
80% duty cycle would release twice the amount of 
product during 100 ms compared to 40% duty cycle.
The PWM system maintains the constant 
desired nozzle application pressure irrespective 
of the number of nozzles in the ON or OFF states 
(Mangus et al., 2016). This is a tremendous advan-
tage over flow based systems where pressure is 
effected during speed transitions and boom-sec-
tion actuations (Sharda et al., 2010; Sharda et al., 
2011; and Sharda et al., 2012). Liquid application 
at a target pressure maintains uniform nozzle-
to-nozzle overlap and droplet size. Nozzles are 
typically paired in groups of two, with only one 
member of the pair in the ON-state at any given 
moment. PWM nozzle technology allows for very 
fine grained as-applied maps, with application 
rates for each nozzle being recorded individually. 
Another important advantage of the PWM system 
is its ability to almost instantly turn OFF and ON. 
This is possible due to the small actuation response 
time of the valve at each nozzle. As a result, when 
the solenoid valve is energized, the nozzle applies 
product at the desired pressure. This eliminates or 
greatly reduces product drain when the valve is in 
the OFF state.
Fig. 11.6. Nozzle On-state time variation during 40% (left) and 80% (right) duty cycle with a 10 Hz (100 ms cycle) PWM system.


---

162
Pulse width modulation systems utilize the 
sprayer’s existing flow control and feedback com-
ponents to decrease or increase the application 
rate. The change in flow rate is required to main-
tain a target application pressure and to provide 
sufficient product in the plumbing system to com-
pliment the changing duty cycle. End users should 
consult equipment manufacturers and carefully 
program the flow control valves mounted on the 
pumps for product flow control response. A Uni-
versal Terminal or sprayer control display provides 
a user interface to load prescription maps, visu-
ally monitor spray coverage, receive signals from 
flow meters and send signals to the PWM system, 
implement required control commands to the flow 
control valve, and record as-applied data.
Bennur and Taylor (2010) determined the response 
times of commercially available rate controllers. 
They reported that the response time for a pulse 
width modulated system (PWM) of the fast close 
(FC) boom section valves with variable-rate orifice 
nozzles varies between 0.5 and 2.1 s. They further 
concluded that for each applicator, configuration 
response time should be established to achieve opti-
mum performance for VRA. Yang (2001) compared 
the static and dynamic performance of in-season 
side dressed application of two different liquid fertil-
izers and they reported that VRA system stabilized 
at the desired rate within 1 to 2 s and that the mean 
application rate errors for two fertilizers were 2.5 and 
5.2% in 1997 and 2.8 and 5.8% in 1998.
Variable Seeding Rate Systems
Variable-rate seeding systems are relatively 
new to the market, with most being introduced 
since 2005. Variable-rate seeding can be achieved 
with varying levels of granularity ranging from 
whole-planter variable rate to individual row 
unit control. Prior to the availability of hydraulic 
drives, most planter seed meters maintained seed 
spacing by a fixed drive that engaged the soil and 
turned at a speed relative to the ground speed of 
the planter. Seeding rates were changed from field 
to field or from crop to crop by either changing 
out the metering wheel to a plate with a different 
number of seeds per revolution, or by changing 
the tooth ratio between the chain drive sprockets. 
The mechanical drive system was good for fields 
with contours or terraces since each meter made 
contact with the ground independently and could 
adjust seeding rates during turns to maintain 
uniformity. The main drawback to a mechanical 
ground drive was the large number of moving 
parts.
With the introduction of hydraulic drive seed 
meters and later electric drive meters, it became 
possible to control the seeding rate independent 
of the ground speed. Maintaining the proper 
speed meter rotational speed at differing ground 
speeds required calculating a meter speed based 
on the measured ground speed. Equation [11.2] 
can be used to calculate the required seed meter 
rotational speed for a given seed population pre-
scription, ground speed, and seed meter plate. 
This equation was originally used by the control-
ler to maintain the proper meter speed. Today, 
the same equation is commonly used to calculate 
the appropriate meter speed for varying ground 
speeds and populations.
The earliest hydraulic drive planters used a single 
hydraulic motor to drive the entire planter. To reduce 
costs, newer systems have incorporated multiple 
hydraulic motors into the planter. Individual row shut-
off is available, though, utilizing a clutch system on 
each row unit that is able to disengage the drive shaft 
to reduce or eliminate planting overlap on an individ-
ual row basis. Most hydraulic systems are unsuited for 
planting contours or in terraced fields since the planter 
section powered by each hydraulic drive must oper-
ate at the same speed. Equation [11.2] can be solved for 
each row on a planter section to allow for turn speed 
compensation with individual row granularity. Many 
retrofit packages are commercially available to pro-
vide hydraulic planter section rate control, making it 
possible for older planters to variably plant seeds. A 
major drawback of hydraulic drives when compared 
to newer electric drives is the additional complexity of 
the system, with more “wear parts” and service/main-
tenance requirements.
The latest seed meter drive systems have migrated 
from hydraulic drives to electric motor-driven seed 
meters. Electric drives are generally less expensive 
than hydraulic drives. Electric drive planters typ-
ically rotate each seed meter or row unit with a 
speed revolution
min
Population Seeds
acre
Speed mile
hr
RowSpacing ft
SeedSlots
seeds
revolution
hour
60min
5280ft
mile
 	
	
	
[11.2]


---

163
dedicated electric motor, either a stepper motor or 
DC motor with gear reduction. An example elec-
tric drive seed meter is shown in Fig. 11.7. The seed 
plate in these systems is either mounted directly 
to the electronic motor shaft or it is driven using 
internal gear teeth around the perimeter of the 
seed plate that mesh with the electric motor. A row 
control module (RCM) maintains the desired seed 
plate speed to match the target seeding population 
using real-time ground speed for each individual 
row unit. Since each row has its own drive motor, it 
is possible to implement individual row control for 
each row unit without significant additional com-
plexity or tradeoff. Contour farming and point-row 
shutoff functionalities can potentially increase pro-
ductivity by reducing the amount of overplanted 
area (Velandia et al., 2013).
There are multiple variable-rate seeding options 
that are commercially available, with most falling 
into the categories of hydraulic drive or electronic 
drive. Hydraulic drives are operated at high rota-
tional speeds with speed reduction at each seed 
meter, whereas the electronic drives operate at 
much lower rotational speeds due to the “direct 
drive” nature of the mechanism. For example, the 
Precision Planting vSet meter (Precision Planting, 
Tremont, IL) is an electronically driven seed meter. 
An example of an electronic drive singulation seed 
metering system is Horsch’s Maestro planter which 
features a seed plate directly driven by an electric 
motor and planetary gearbox assembly (Horsch 
Maschinen GmbH, Schwandorf, Germany). Also 
on the market is John Deere’s ExactEmerge Row 
Unit which features an electronically driven singu-
lation seed meter as well as an electronically driven 
seed belt-brush delivery system, (Deere & Com-
pany, Moline, Illinois). In contrast to the gearmotor 
approach used by the previous manufacturers, 
Kinze Manufacturing’s singulation seed meters 
utilize stepper motors with no need for gear reduc-
tion and finer-grained control of rotational angle 
(Kinze Manufacturing, Williamsburg, Iowa). Other 
singulation seed meter planting systems are avail-
able from many leading equipment manufacturers.
Multi-hybrid and/or Cultivar Technology
In the multi-cultivar planter, two or more cul-
tivars can be planted in a single field at variable 
seeding rates. The cultivars are stored in separate 
holding boxes, from which they are metered by 
multiple electric motor metering units to a single 
seed tube or belt/brush conveyor (Fig. 11.8). During 
planting, the RCM receives feedback on ground 
speed, desired cultivar for the location, and target 
plant population. The RCM uses this information 
to control the cultivar and seeding rate. When 
switching from one hybrid or cultivar to another, 
the planter electronic control unit (ECU) synchro-
nizes the turning of one meter OFF and turning the 
other on. 
Variable Rate Systems for Dry 
Fertilizer Application
Dry fertilizer metering and rate control is critical for 
applying the appropriate rate. The product flow rate 
is controlled using a rotary encoder to monitor the 
conveyor belt or chain speed. The conveyor speed 
versus material flow should be carefully mapped 
for accurate product flow rate control. The encoder 
provides real-time conveyor speed feedback and 
the controller actuates a proportional PWM valve 
to increase or decrease the conveyor speed to apply 
the targeted application rate (Fig. 11.9). In pneumatic 
systems, the metered material enters a dedicated 
tube where a fanned airflow carries the product to 
respective nozzles. In the case of spinner spread-
ers, a flow divider apportions product, which drops 
on spinning discs for spatial distribution. It should 
be noted that product density is a critical param-
eter that is typically entered into the field computer. 
Fig. 11.7. An electric motor with planetary gearbox and 
RCM integrated for seed metering


---

164
BeltSpeed
ft
min
TargetRate lb
acre
Speed mile
hr
Width ft
BulkDensity lb
ft
CoverageArea ft
5280ft
mil
2
2
e
acre
43560ft
hr
60min
2
 	 	
[11.3]
Fig. 11.8. An example multi-hybrid planter row unit.
Fig. 11.9. Metering control mechanism with encoder (within red circle) and proportional PWM (within yellow circle) 
valve (left) and apron chain (within blue circle) for metering product (right) for a pneumatic spreader.
Although density was once considered uniform, the 
density should be carefully measured for each load 
and updated in the controller. Pneumatic spread-
ers have two  identical systems for left and right 
boom sections, which can be independently actu-
ated and controlled for dry product application. For 
spinner spreaders, independent control of left and 
right sides is not usually available. Equation [11.3] is 
typically used by the rate controller to calculate and 
update the conveyor speed for dry material applica-
tion. Note that the equation relies on target rate and 
ground speed, which could change due to operator 
action or prescription variability.
Variable-rate Irrigation
Variable-rate irrigation (VRI) is a technology 
that provides the opportunity to vary the irrigation 
rate. Additional information on the agronomics of 
irrigation scheduling is available in Clay and Troo-
ien (2017). The primary goal behind these systems 
is to increase water use efficiency (Iwue) by avoid-
ing over- or underwatering of the crop throughout 
the growing season. Different VRI options exist, 
typically based on manufacturer, but systems are 
generally grouped into two categories: sector or 
zone control.
Sector control offers the capability for the pivot 
to change speed as it rotates during irrigation appli-
cation, and is often referred to as speed control. 
Different systems may operate with different incre-
ments of control zones ranging from 1 to 10 degrees 
of pivot rotation over the entire range of pivot rotation 
(90° for corner systems, up to 360° for center pivot sys-
tem). The result is a center pivot field with pie-shaped 
slices, indicating different watering zones (Fig. 11.10).
Zone control VRI systems provide the addi-
tional capacity to vary the irrigation depths across 
the pivot lateral by controlling output from the 
sprinklers themselves. Zone VRI systems are gen-
erally subdivided into two categories in which 
sprinklers can be controlled in banks of multiple 
sprinklers (Fig. 11.11) or by an individual sprinkler 


---

165
(Fig. 11.12), allowing for more precise water man-
agement. In general, flow from the sprinklers is 
controlled via pulse-width modulated (PWM) sole-
noid valves. Pulsing the valves on and off at a set 
frequency and duty cycle (DC) allows for propor-
tional control of water. Some manufacturers offer 
a combination of speed and zone control to affect 
application rates. Successful implementation of a 
VRI system requires a prescription map. and site-
specific information. Technological advancements 
in hardware, software, and communication sys-
tems provide the tools to successfully manage and 
apply prescriptions to irrigated fields. However, a 
major limitation lies in the assessment of geospa-
tial datasets and development of prescription maps 
to address the numerous factors that affect yield 
variability and plant available water. Substan-
tial research currently is focused on developing 
dynamic prescription maps for VRI applications 
using real-time sensing of changes in the plant and 
soil water status.
Future Technology Developments for 
Variable-rate Application
Technology advances have improved the precision 
and accuracy and size and operational speed of 
VRA equipment. Other work continues to automate 
or augment the work of a human operator with 
swarms of smaller machines. Much of the focus 
has been on real-time visualization of machine 
performance, real-time feedback to the operator 
for making real-time adjustments, improved sens-
ing, feedback and control, and intelligent control 
systems for varying field and operating scenarios. 
Future technologies are needed to assess in real-
time changes in soil health, soil moisture, plant 
health, and environmental concerns. Another 
aspect is the development of high resolution spa-
tial and temporal assessment of plant limiting 
factors. Newer sensing, application, and control 
systems are required both for aerial and ground 
platforms to intelligently apply crop inputs based 
on plant needs. As we move toward very high 
spatial and temporal data collection, automatic 
integration of data with data analytics systems are 
also required. Producers may benefit from locally-
based prediction models where managers can 
assess the potential benefits from different man-
agement strategies. Future agriculture would also 
need small unmanned aerial and ground systems 
which can automatically scout, and collect data 
on plant and soil sheath. Overall, there is need for 
total integration of information sources, analytics 
and application technologies so producers can uti-
lize technologies to maximize yields with optimal 
Fig. 11.10. Example of potential sector (or speed) con-
trol irrigation application depth control areas (differing 
shades of blue) at 10 degree increments.
Fig. 11.11. Example of potential zone pivot irrigation 
application depth control areas (differing shades of 
blue) at 10 degree increments with banks or sections of 
sprinkler controlled along the pivot lateral.
Video 11.2. Variable rate aerial application. 
http://bit.ly/variable-rate-aerial


---

166
inputs and minimal impact on environment for 
sustainable agricultural production.
Summary
Since 1990, precision variable-rate equipment 
has become more accurate and easier to operate. In 
spite of these advances, there is a long way to travel 
before the systems become automatic. This chapter 
provided a discussion of current system, as well as 
topics that are being researched. 
Acknowledgments
This chapter was developed with partial funding 
support from the USDA-AFRI Higher Education grant 
(2014-04572) and support from the Kansas State Univer-
sity, and South Dakota State University.
Study Questions
1. What are the questions are “best” suited 
for real-time sensing and application?
2. What type of questions are “best” suited 
for mapped-based applications?
3. Why does water, either too much or too little 
influence yield or the application of VRA?
4. How does flow-based and pressure-based 
control systems differ?
5. Explain how variable cultivar seeding 
is accomplished.
References
Biermacher, J. F.M. Epplin, B.W. Brorsen, J.B. Solie, 
and W.R. Raun. 2009. Economics feasibility of 
site-specific optical sensing for managing ni-
trogen fertilizer for growing wheat. Pre. Agri. 
10:213–230.
Bennur, P.J. and R.K. Taylor. 2010. Evaluating the re-
sponse time of a rate controller used with sensor-
based, variable application system. Applied. 
Engin. Ag. 26:1069–1075.
Bronson, T.F., T.T. Chua, J.D. Booker, J.W. Keeling, 
and R.J. Lascano. 2003. In-season nitrogen sen-
sors in irrigated cotton: II Leaf N and biomass. 
Soil Sci. Soc. Am. J. 67:1439–1448. doi:10.2136/ss-
saj2003.1439
Carrara, M., A. Comparetti, P. Febo, and S. Orlando. 
2004. Spatially variable herbicide application on 
Durum wheat in Sicily. Biosystems Eng. 87:387–
392. doi:10.1016/j.biosystemseng.2004.01.004
Chang, J., S.A. Clay, and D.E. Clay. 2004. Detecting 
weed free and weed infested areas of a soybean 
(Glycine max) field using NIR reflectance data. 
Weed Sci. 52:642–648. doi:10.1614/WS-03-074R1
Clay, D.E., and T.P. Trooien. 2017. Chapter 8: Under-
standing soil water and yield variability in preci-
sion farming. In: D.E. Clay, S.A. Clay, and S.A. 
Bruggeman, editors, Practical mathematics for pre-
cision farming. ASA, CSSA, SSSA, Madison, WI. 
Clay, D.E., T.P. Kharel, C. Reese, D. Beck, C.G. Carl-
son, S.A. Clay, and G. Reicks. 2012. Winter wheat 
crop reflectance and N sufficiency index values 
are influenced by N and water stress. Agron. J. 
104:1612–1617. doi:10.2134/agronj2012.0216
Clay, D.E., N.R. Kitchen, E. Byamukama, and S. Brugge-
man. 2017a. Calculations supporting management 
zones. In: D.E. Clay, S.A. Clay, and S.A. Bruggeman, 
Practical mathematics for precision farming. ASA, 
CSSA, SSSA, Madison, WI. 
Clay, D.E., C. Robinson, and T.M. DeSutter. 2017b. 
Understanding soil testing for precision farming. 
Fig. 11.12. Example of potential zone pivot irrigation 
application depth control areas (differing shades of 
blue) at 10 degree increments with individual sprinkler 
control along the pivot lateral.
Video 11.3. How is variable-rate fertilizer management 
going to change? http://bit.ly/fertilizer-management


---

167
In: D.E. Clay, S.A. Clay, and S. Bruggeman, editors, 
Practical mathematics for precision agriculture. 
ASA, CSSA, SSSA, Madison WI. 
Clay, S.A., B.W. French, and F.M. Mathew. 2018. Pest 
measurement and management. In: K. Shannon, 
D.E. Clay, and N.R. Kitchen, editors, Precision 
farming basics. ASA, CSSA, SSSA, Madison, WI. 
Drissi, R., J.P. Goutouly, D. Forget, and J.P. Gaudi-
llere. 2009. Nondestructive measurement of 
grapevine leaf area by ground normalized dif-
ference vegetation index. Agron. J. 101:226–231. 
doi:10.2134/agronj2007.0167
Ferguson, R., and D. Rundquist. 2018. Remote sensing 
for site-specific crop management. In: K. Shannon, 
D.E. Clay, and N. Kitchen, editors, Precision agri-
culture basics. ASA, CSSA, SSSA, Madison, WI.
Ferguson, R.B., J.D. Luck, and R. Steven. 2017. De-
veloping prescriptive soil nutrient maps. In: D.E. 
Clay, S.A. Clay, and S.A. Bruggeman, editors, 
Practical mathematics for precision farming. ASA, 
CSSA, SSSA, Madison, WI. doi:10.2134/practi-
calmath2016.0109
Franzen, D. 2018. Soil variability measurement and 
management. In: D.K. Shannon, D.E. Clay, and N.R. 
Kitchen, editors, Precision farming basics. ASA, 
CSSA, SSSA, Madison, WI. 
Fulton, J., R. Taylor, and A. Franzen. 2018. Yield moni-
tors and mapping. In: D.K. Shannon, D.E. Clay, 
and N.R. Kitchen, editors, Precision agriculture 
basics. ASA, CSSA, SSSA, Madison, WI. 
Griffin, T.W., J.M. Shockley, and T.B. Mark. 2018. Eco-
nomics of precision agriculture. In: D.K. Shannon, 
D.E. Clay, and N. Kitchen, editors, Precision agri-
culture basics, ASA, CSSA, SSSA, Madison, WI. 
Grisso, R.D., E.C. Dickey, and L.D. Schulze. 1989. The 
cost of misapplication of herbicides. Appl. Eng. 
Agric. 5:344–347. doi:10.13031/2013.26525
Haggar, R.J., C.J. Stent, and S. Isaac. 1983. A proto-
type hand-held patch sprayer for killing weeds, 
activated by spectral differences in crop weed 
canopies. J. Agri. Eng. Res. 28:349–358.
Hansen, S., S.A. Clay, D.E. Clay, C.G. Carlson, G. 
Reicks, J. Jarachi, and D. Horvath. 2013. Land-
scape features impacts on soil available water, 
corn biomass, and gene expression during the 
late vegetative growth stage. Plant Genome 6:1–9. 
doi:10.3835/plantgenome2012.11.0029
Hoehne, J.A., and J. Brumett. 1982. Agricultural 
chemical application: A survey of producers in 
Northeast Missouri. ASABE Paper No. MC-82-
135. ASAE, St. Joseph, MI. 
Kim, K., D.E. Clay, C.G. Carlson, S.A. Clay, and 
T. Trooien. 2008. Do synergistic relationships 
between nitrogen and water influence the abil-
ity of corn to use nitrogen derived from fertil-
izer and soil? Agron. J. 100:551–556. doi:10.2134/
agronj2007.0064
Kitchen, N.R., and S.A. Clay. 2018. Understanding 
and identifying variability. In: K. Shannon, D.E. 
Clay, and N.R. Kitchen, editors, Precision agricul-
ture basics. ASA, CSSA, SSSA, Madison, WI. 
Kitchen, N.R., K.A. Sudduth, D.B. Myers, R.E. 
Massey, E.J. Sadler, R.N. Lerch, J.W. Hummel, 
and H.L. Palm. 2005. Development of a conserva-
tion-oriented precision agriculture system: Crop 
production assessment and plan implementation. 
J. Soil Water Conserv. 60:421–430. 
Kitchen, N.R., K.A. Sudduth, S.T. Drummond, P.C. 
Scharf, H.L. Palm, D.F. Roberts, and E.D. Vories. 
2010. Ground-based canopy reflectance sens-
ing for variable-rate nitrogen corn fertilization. 
Agron. J. 102:71–84. doi:10.2134/agronj2009.0114
Luck, J.D., S.K. Pitla, S.A. Shearer, T.G. Mueller, 
C.R. Dillon, J.P. Fulton, and S.F. Higgins. 2010a. 
Potential for pesticide and nutrient savings via 
map-based automatic boom section control of 
spray nozzles. Comput. Electron. Agric. 70:19–26. 
doi:10.1016/j.compag.2009.08.003
Luck, J.D., Zandonadi, R.S., Luck, B.D., and Shearer, 
S.A. 2010b. Reducing pesticide overapplication with 
map-based automatic boom section control on agri-
cultural sprayers. Trans. ASAE 53(3):685–690.
Mangus, D., A. Sharda, A. Engelhardt, D. Flippo, R. 
Strasser, and J. D. Luck. 2016. Analyzing nozzle 
spray fan pattern on an agricultural sprayer using 
pulse width modulated technology to generate 
an on-ground coverage map. Trans. Of ASABE. 
60(2):315-325.
Miller, M.S., and D.B. Smith. 1992. A review of appli-
cation error for sprayers. Trans. ASAE 35:787–791. 
doi:10.13031/2013.28663
Mishra, U., D.E. Clay, T. Trooien, K. Dalsted, 
D.D. Malo, and C.G. Carlson. 2008. Assess-
ing the value of using a remote sensing based 
evaportranspiration map in site-specific 
management. J. Plant Nutr. 31:1188–1202. 
doi:10.1080/01904160802134491
Mullen, R.W., K.W. Freeman, W.R. Raun, G.V. Johnson, 
M.L. Stone, and J.B. Sobie. 2003. Identifying an in-
season response index and the potential to increase 
wheat yields with nitrogen Agron. J. 95:347–351.


---

168
Raun, W.R., J.B. Solie, G.V. Johnson, M.L. Stone, R.W. 
Mullen, K.W. Freeman, W.E. Thomason, and E.V. 
Lukina. 2002. Improving nitrogen use efficiency 
in cereal grain production with optical sensing 
and variable rate application. Agron. J. 94:815–
820. doi:10.2134/agronj2002.8150
Reese, C., D. Long, D. Clay, S. Clay, and D. Beck.  
2010. Nitrogen and water stress impact hard red 
spring wheat.  J. Terrestrial Observations Vol. 2: 
Iss. 1, Article 7.  http://docs.lib.purdue.edu/jto/
vol2/iss1/art7 (verified 23 Jan. 2017).
Scharf, P.C., N.R. Kitchen, K.A. Sudduth, J.G. Davis, 
V.C. Hubbard, and J.A. Lory. 2005. Field-scale 
variability in economically-optimal N fertilizer 
rate for corn. Agron. J. 97:452–461. doi:10.2134/
agronj2005.0452
Sexton, O., D. Praire, and B. Anderson. 2016. Evalua-
tion of multi-line seeding for corn and soybeans 
in southeast South Dakota. Southeast Farm 2016 
Annual report. South Dakota State University, 
Brookings, SD. 
Shanahan, J.F., N.R. Kitchen, W. Raun, and J.S. 
Schepers. 2008. Responsive in-season nitrogen 
management for cereals. Comput. Electron. Agric. 
61:51–62. doi:10.1016/j.compag.2007.06.006
Sharda, A., J.P. Fulton, and T.P. McDonald. 2015. 
Impact of response characteristics of an agri-
cultural sprayer control system on nozzle flow 
stabilization under simulated field scenarios. 
Computer and Electronics in Agriculture. Special 
edition: Precision agriculture 112(2015): 139-148. 
doi:10.1016/j.compag.2014.11.001.
Sharda, A., J.D. Luck, J.P. Fulton, T.P. McDonald, and 
S.A. Shearer. 2012. Field application uniformity 
and accuracy of two rate control systems with 
automatic section capabilities on agricultural 
sprayers. Precis. Agric. 14:307–322. doi:10.1007/
s11119-012-9296-z
Sharda, A., J.P. Fulton, T.P. McDonald, and C.J. 
Brodbeck. 2011. Real-time nozzle flow uniformity 
when using automatic section control on agricul-
tural sprayers. Comput. Electron. Agric. 79:169–
179. doi:10.1016/j.compag.2011.09.006
Sharda, A., J.P. Fulton, T.P. McDonald, W.C. Zech, 
M.J. Darr, and C.J. Brodbeck. 2010. Real-time 
pressure and flow dynamics due to boom-
section and individual nozzle control on agri-
cultural sprayers. Trans. ASABE 53:1363–1371. 
doi:10.13031/2013.34891
Velandia, M., M. Buschermohle, J.A. Larson, N.M. 
Thompson, and B.M. Jernigan. 2013. The econom-
ics of automatic section control technology for 
planters: A case study of middle and west Tennes-
see farms. Computers and Electronics in Agricul-
ture 95:1–10. doi:10.1016/j.compag.2013.03.006
Yang, C. 2001. A variable rate applicator for control-
ling rates of two liquid fertilizers. Appl. Eng. 
Agric. 17:409–417. doi:10.13031/2013.6203


---

12
Type of Data Collected
Digital precision farming information when 
combined with personal knowledge and on-farm 
testing can be used to explore and assess the like-
lihood of successfully implementing a precision 
agriculture treatment. However, meeting this goal 
requires that the data be collected and archived 
for future reference. Georeferenced data or infor-
mation that have a known location can be readily 
converted in (Fig. 12.1). These types of data include 
but are not limited to:
• Soil survey (SSURGO),
• Crop yield,
• Elevation, terrain features, topography,
• Soil electrical conductivity (EC), organic mat-
ter, and moisture,
• Soil nitrate, pH, P, K, S, Mg, and other micro-
nutrients,
• Imagery collected by satellites, airplanes or 
unmanned aerial vehicles,
• As-applied and as-planted maps,
• Machine information that includes fuel use, 
engine load, and rpm, and
• Field scouting for pests and diseases.
These spatial data layers along with others, per-
mit precision agriculture experts to create a fi eld 
level database that can be used to understand 
productivity, nutrients, soil, pests, and profi t vari-
ability. Data can be either qualitative or quantitative 
records. For example, quantitative data might be 
yield, whereas qualitative data might include a dis-
ease assessment. As data is measured, collected 
and analyzed it becomes useful information from 
which decisions can be made and implemented. 
Data can be visualized and/or utilized using pre-
cision agriculture data management tools. The 
following is a list of tools that will ensure accurate 
data collection and enhance decision making. Fac-
tors that should be monitored to ensure accurate 
data include: 
J. Fulton, 212 Agricultural Engineering, 590 Woody Hayes Dr., The Ohio State University, Columbus, OH 
43210, K. Port, Department of Food, Biological, and Environmental Engineering, The Ohio State Univer-
sity, Columbius, OH *Corresponding author (fulton.20@osu.edu).
doi: 10.2134/precisionagbasics.2016.0095
Copyright © 2018. American Society of Agronomy, Crop Science Society of America, and Soil Science 
Society of America, 5585 Guilford Rd. Madison, WI 53711, USA. Precision Agriculture Basics. D.K. 
Shannon, D.E. Clay, and N.R. Kitchen, (eds.). 
Precision Agriculture 
Data Management
John P. Fulton* and Kaylee Port
Chapter Purpose
The adoption of Precision Agriculture technologies has enabled growers, agronomists and trusted 
advisors to collect georeferenced data and ﬁ eld notes. A grower’s ability to locate their exact loca-
tion within a ﬁ eld allows them to create maps that can be used for a multitude of purposes in-
cluding selecting varieties, fertilizers, and pest control strategies. The purpose of this chapter is to 
provide an overview of precision farming data management.
Published online May 9, 2019


---

170
• Metering of inputs,
• Placement of inputs,
• Timing of inputs (influenced by environ-
ment),
• Field-level decisions,
Accurate information can be used for many pur-
poses including:
• Nutrient management planning and field 
execution,
• Field documentation and/or verification,
• Record keeping,
• End-of season analyses,
• Benchmarking,
• Sustainability and environmental verification.
As precision agriculture techniques are fur-
ther developed, it is easy to understand how data 
will become a commodity of its own within the 
agricultural industry. For example, Google Earth 
demonstrates how spatial data has grown to 
become a commodity similar to the likes of oil, 
gold, corn, and wheat. In addition, data can be 
used for purposes that it was never intended.
Google was founded on September 4, 1998 in 
Menlo Park, CA, as an American technology com-
pany specializing in Internet-related services and 
products. A portion of Google's profits are derived 
from advertisements placed near the list of search 
results. Additional technologies include online 
search functions, cloud computing, and proprietary 
software. Google’s mission is to organize the world’s 
information and make it universally accessible and 
useful to the masses. By offering two data services, 
Gmail and Google Search, in addition to the use 
of advertisements, Google earned a net revenue in 
2014 of $14.4 billion U.S. dollars. Multiple branding 
reports have placed Google in the top three most 
valuable brands in the world.
Historical Perspective of Precision 
Agriculture Data
Data is nothing new to agriculture. Handwrit-
ten notes or records represent data used by growers 
to evaluate their farm operation. However, the early 
1990s represents the time stamp when computers and 
geographic information systems (GIS) in combination 
with global positioning system (GPS) that are used to 
create maps of soil nutrients, yields, and management 
zones (Fig. 12.2). This integration of the agronomy and 
data sciences was called precision agriculture. At the 
same time, soil survey information was digitized and 
remote sensing information became widely available 
through Google Earth. Growers were able to collect 
not only field based information but also site-specific 
or georeferenced data while controlling the appli-
cation of inputs across fields. Fast forward to today, 
information technology has evolved to where wire-
less connectivity and cloud technology provide an 
improved means of communicating with people and 
machines located in farm fields. Data can be collected, 
stored, and analyzed, making it a valuable resource. 
The following provides a chronological outline of 
how precision agriculture has evolved with emphasis 
on data collection and use.
Fig. 12.1. Examples of field maps collected and used by producers to manage either at the field level or site-specific level.


---

171
Highlights of Data Use in 
Precision Agriculture
From the 1990s through 2010, the US agriculture 
industry primarily focused on using soil maps, yields 
maps, soil EC and possibly elevation maps to drive 
site-specifi c management. Grid or zone precision 
sampling provided a means to evaluate fertility and 
pH variability to establish prescription maps for vari-
able-rate technology utilization. Many growers found 
benefi t in grid and zone sampling by identifying 
areas within a fi eld that required more or less intense 
management, regardless of soil type. From the data 
gathered during grid sampling, management zones 
were created to bett er place and improve manage-
ment (Clay et al., 2017a). Management zone maps were 
used to create prescription or "Rx" maps (Fig 12.3).
Additionally, 2010 marked an increase in devel-
opment of  automation technologies of large farm 
equipment. As equipment size increased, there also 
was an increased need to properly control these mas-
sive pieces of machinery (Chapter 10, Franzen, 2018). 
The use of GPS to guide fi eld operations, combined 
with technology like autosteering has made maneu-
vering large equipment easier and more precise. 
Farmers have rapidly adopted auto steer technology 
because it reduces stress (Chapter 15, Griffi  n et al., 
2018). As equipment sizes increased (Fig. 12.4), the 
amount of work needed to turn and precisely align 
the equipment became more diffi  cult. Autosteer was 
made available through the use of embedded data 
systems to enable drivers to monitor the effi  ciency 
of the equipment and scout the fi eld for problem 
areas (for example, seeding and fertilizer rates). The 
driver’s responsibility was to intervene when it was 
time to turn at the end of a row. Consequently, this 
new technology also provides the ability to collect a 
vast amount of data from sensors embedded in the 
equipment. Today, a planter equipped with precision 
Fig. 12.3. Illustration of a prescription (Rx) map out-
lining management zones with three different amounts 
applied to each zone.
Fig. 12.2. Timeline of for the evolution of precision agriculture to digital agriculture.


---

172
agriculture technology can monitor individual 
row-units while accurately collecting data such as 
population, singulation, downforce applied, ride 
quality and much more. While this data can be used 
by the operator to verify planter performance in real-
time, this as-planted data also provides information 
that can be used within analyses for agronomic and 
economic response.
In 2012, tractors and harvesters were sold as 
internet connected, and third-party technologies 
were used to provide the push and pull of data to 
and from farm machinery. Between machine con-
nectivity and the use of consumer devices (smart 
phones, iPads, tablets, etc.), the evolution of “Deci-
sion Agriculture” or “Digital Agriculture” became 
a reality. In addition, companies were created that 
Fig. 12.4. Illustration of a John Deere DB120 (120-ft) planter equipment with precision agriculture technology to allow it to 
maintain maximum performance regardless of terrain and other field variability it might encounter (Courtesy of John Deere).
Fig. 12.5. Illustration of the connected farm where machinery, devices, implements, dealer, the field, people and 
other components are connected to the internet (Courtesy of AGCO).


---

173
focused on agricultural digital tools, data service 
platforms, and Big Data management. Variable-
rate seeding and fertilizer matured to a level that 
for many growers it became standard. The use of 
farm data to drive input management and other 
farm decisions grew. As technology advanced, 
connecting various aspects of the farming opera-
tion became easier (Fig. 12.5). Smartphones became 
standard for communication and checking mar-
kets and weather conditions. The ability to collect 
critical digital real-time information from multiple 
parts of the farm is providing insights into tech-
niques for improving their decision process.
Another key aspect that evolved around the 
early 2010’s was focus on environmental stew-
ardship and sustainability. These initiatives were 
driven by the general public’s desire to reduce the 
impact of agriculture on the environment. The 
impacts of agriculture on the environment were 
seen as eutrophication of local lakes as well as 
the Great Lakes (Fig. 12.6) and the ocean became 
more evident. In the future, it is likely that grow-
ers will be asked to reduce their fertilizer inputs 
and document the impacts of their practices on the 
environment. Data collected on-farm and more 
directly by precision agriculture technologies can 
be used to verify activities.
Data Types
Various forms of data can be collected with pre-
cision agriculture technologies and through other 
methods. These data can then be collected, managed, 
and ultimately used to provide useful insights and 
support on-farm decision making. Data classifica-
tions can include Agronomic, Machine, Production 
and Remote Sensed Imagery. These data, then can 
be used to analyze productivity, farm economics, 
nutrient needs, and much more. 
Agronomic Data
Agronomic data represents information that 
was compiled from individual field operations or 
about soil and crop conditions at the field or sub-
field level. Agronomy based digital information 
includes yield, as-applied maps, soil nutrients, 
scouting reports, as-planted maps (Fig. 12.7), stand 
uniformity and population maps. A common fea-
ture of these data sets are latitude, longitude, and 
the measured value. These digital data sets are 
augmented with information collected from man-
agement zones. This information may be collected 
from a prescribed area with known borders, for 
example, soil mapping unit and the associated 
attribute information, hybrid or variety place-
ment, plant populations, pesticide application, 
fertility applications and scouting information. 
Each of these information layers has a unique use. 
For example, yield data can be used to select seed-
ing and fertilizer rates.
A key information layer used by most precision 
agriculture data services is the field boundary. In 
many situations, spatial data is linked back to the 
field boundary. However, different types of field 
boundaries may exist. For example, most farmers 
and agronomists used what is called the opera-
tional boundary, which represents the tilled or 
managed area of a field. The operational bound-
ary is commonly collected using an ATV equipped 
with differential GPS (DGPS) or drawn using a 
mapping program (Chapter 3, Stombaugh, 2018; 
Chapter 4, Brase, 2018; Chapter 5, Fulton et al., 
Fig. 12.6. Satellite image of 2011 Lake Erie Algae 
bloom that impacted over half of the lake shore (Cour-
tesy of NOAA).
Fig. 12.7. Illustrates planting downforce levels across 
a field. Note how soil characteristics during planting is 
representing in this type of as-planted data.


---

174
2018). Operational boundaries are commonly used 
to determine exact acres for management deci-
sions and they are produced by clipping soil and 
imagery data layers. Other boundaries may be 
associated with the legal land descriptions (legal 
parcels), the USDA Common Land Units (CLUs), 
crop zones, and management zones (Clay et al., 
2017b). The legal parcel represents the legal bound-
ary and it is used for tax purposes and sales or 
purchases. Typically, the legal boundary is larger 
than the operational boundary. CLUs are man-
aged by the USDA and they indicate the smallest 
land unit that is owned and possibly enrolled in 
a NRCS or FSA program. The following are def-
initions for the various boundaries that may be 
managed for various facets of a farm.
• Operational– actual tilled or managed area in 
which inputs are purchased and cropping or live-
stock practices implemented.
• Legal– area or parcel of land defined that is 
owned. Typically used for real estate transactions 
and tax purposes. Could differ significantly from 
an operational boundary due to tree and fence lines 
and the inclusion of woods or areas not farmed.
• Common Land Unit (commonly referred to 
as CLU)- is the smallest unit of land that has a 
permanent, contiguous boundary, a common 
land cover and land management, a common 
owner and a common farmer in agricultural 
land associated with USDA farm programs 
(source USDA). CLU boundaries are delin-
eated from relatively permanent features such 
as fence lines, roads and/or grassed waterways. 
They have attributes geospatially linked in 
a database format and also information in a 
tabular format, which is not geospatially refer-
enced, but it can be queried for each producer.
• Crop Zones– sub-field areas where different 
crops are managed yet the field itself maintains 
a unique name and operational boundary. 
Again, these boundaries could be managed 
differently for the purposes of each cropped 
area of the field.
• Management Zones– sub-field areas where 
inputs, practices, or other farm decisions are 
managed independently. These are common-
ly used of seeding, nutrients, and fungicides 
within crops. These differ from crop zones 
in that inputs and practices are managed to 
zones within a crop, thereby requiring differ-
ent boundaries to define and manage.
Machine Data
Machine data represents information collected 
from agricultural machinery such as tractors, 
harvesters, sprayers, fertilizer applicators and 
implements. With electronics and embedded tech-
nology on agricultural machinery, a portion of 
the data communicated between different compo-
nents on the machine can be collected, mapped, 
and utilized for precision agriculture. Machine 
data may include information concerning the loca-
tion of the equipment (autosteer, GPS path files, 
bearing, etc.), the variable application and seeding 
rates, FUEL USAGE, ENGINE SPEED, ENGINE 
LOAD, ground speed. Most of this data can be col-
lected by monitoring the Controller Area Network 
(CAN) messages on a machine.
Production Data
Production data includes all other data includ-
ing farm data, notes, weather data, application 
dates, and planting dates. This information can 
be used to support and supplement other forms of 
digital agriculture. Today, production data could 
be documented electronically through digital tools 
and APPs. Electronic documentation eliminates 
hand written note that could be lost. The ability to 
leverage today’s consumer devices improves effi-
ciency and they are produced by clipping soil and 
Fig. 12.8. Illustration of machine data being collected 
during planting corn and displayed using mobile APP 
using telemetry technology. This data can be collected 
and used as an effective tool to evaluate operating 
costs and capacity—FUEL USAGE, UPTIME vs. DOWN-
TIME, ENGINE LOAD.


---

175
imagery data layers. Now, most agriculture com-
panies provide services that collect data from farm 
machines and pair it with other data sets, such as 
weather, productivity potential, planting notes, 
spraying records, harvest information and other 
notes or information collected during the years.
Remote Sensed Imagery
With the recent surge in small unmanned aer-
ial systems (sUAS) remotely sensed imagery has 
become relatively easy to collect. Remote sensing 
is being used in numerous fields of study includ-
ing agriculture, geography (hydrology, glaciology, 
geology), and also has military, intelligence, com-
mercial and planning applications. With the ability 
to mount small cameras with various lenses, aerial 
sensor technologies can detect and classify objects 
with the use of propagated signals.
Remote sensed can be collected from band 
widths that are visible to the human eye (blue, 
green, red), and not visible to the human eye 
(Chapter 8, Ferguson and Rundquist, 2018; Chap-
ter 9, Adamchuk et al., 2018). The blue, green, and 
red bands can be combined to produce a com-
posite color image. These images can be used to 
view soil patterns, drainage patterns, subsurface 
tile locations and more. However, relying on vis-
ible (aerial) imagery alone limits growers to what 
they can see with the naked eye. Obtaining data 
that cannot be seen by the human eye can lead to 
a new perspective and can provide insights into 
seeding and fertilizer rates. For example, bare soil 
images provide information about soil moisture 
and soil organic matter content, which in turn is 
related to soil health. 
Multiple remote sensing wave bands can be com-
bined to compute indices providing assessment of 
plant health. A commonly used indices for this pur-
pose is the normalized difference vegetation index 
(NDVI, Fig. 12.8). Normalized Difference Vegetation 
Index values range from 0 to 1, where 0 typically rep-
resents bare soil and values closer to 1 indicate dense 
green vegetation. Normalized Difference Vegetation 
Index, along with other vegetative indices, can pro-
vide diagnostic information about crops. Each pixel 
is given a specific numerical value, and these values 
are used to map crop health by providing greater 
pinpointed assessments in the field. A positive fea-
ture of NDVI imagery is the ability to differentiate 
between natural and man-made variability.
Additionally, remote sensed imagery affords 
the ability to:
• Identify natural and man-made variability,
•Identify areas negatively impacted by compaction,
•Identify old homesteads that could impact 
soil nutrient levels,
• Identify poorly drained areas that may 
require tile drainage,
• Discover man-made variability caused by 
equipment and other field operations (Fig. 
12.8 and 12.9),
• Improve scouting,
• Smart Scouting, remote sensed imagery al-
lows for growers to “see” what is happening 
in the field beyond the naked eye,
• Directly aid in the collection of data seen in 
on-farm research results and helps to prop-
erly evaluate treatment effects,
• Identify fertilizer and pesticide 
requirements,
• Manage nitrogen in corn (imagery can show 
where too little or too much nitrogen has been 
placed and help diagnose application issues),
• Make fungicide decisions in corn where 
some areas of the field are showing significant 
heat sources that may indicate a disease infes-
tation,
• Assess the success of field and remediation 
treatment,
• Make better track and tire decisions for 
machines and implements after evaluating 
effects of compaction,
• Evaluate live stand counts (helps to 
visualize or quantify the density of a stand),
• Collect information needed for crop marketing,
• Use as a proxy for yield estimates,
• Use as a proxy for biomass and carbon footprint.


---

176
Data Analysis
Multi-year Analysis
Multi-year analysis is common for those providing 
precision agriculture services to farmers. This process 
combines the data, such as yield maps from multi-
ple years into a single layer to delineate management 
zones. This information reduction process can lead to 
a better understanding of yield stability and variabil-
ity across entire fields. Historical yield information, 
soil EC, or other data layers may be utilized to help 
establish management zones within a field that aid in 
the placement of specific varieties or variable seeding 
rates. Data layering is to identify patterns (e.g., spa-
tial and/or temporal) that could be used to implement 
precision management. As yield data is collected from 
year to year, the results can be compiled across years 
to assess the impact of a specific treatment within a 
management zone (Fig. 12.10). By utilizing multi-year 
analyses, growers can determine whether site-specific 
management is profitable to implement.
During multiyear analysis, most data is standard-
ized to remove the temporal effect of variability. 
Standard yield data can be defined as the ratio of 
the actual yield to the field average where values of 
1 represent average yield and those above or below 
indicated below and above average, respectively. 
Data can also be standardized by dividing each 
individual value by the field's highest value. Using 
this approach produces values that range from 0 to 
1 (100%). Regardless of the normalization technique 
employed, the idea is to generate higher relative val-
ues for above-average yields and lower values for 
below-average yields. These relative yield layers are 
uniform gridded, using the exact same grid size 
and location for individual years. The final step is to 
merge the multi-years by combining all relative yield 
values from the same grid location (cell) and calcu-
lating an average relative yield value and coefficient 
of variation (CV).
Figure 12.10 illustrates combining six years of 
yield data into a single layer can simplify the deci-
sion process. The individual yield measurements are 
standardized then merged to identify areas that have 
an average but are unstable yields (yellow), high sta-
ble yields (green) and low stable yields (red). Figure 
12.11 presents a similar but slightly different mul-
tiyear analysis for  five years of soybean yield for a 
field. In this example, one data layer shows low, aver-
age and high yield areas (Fig. 12.11a) while the other 
indicates the yield stability or variability (Fig. 12.11b). 
Fig. 12.10. An NDVI image illustrating patterns within a corn 
field along with a plugged center pivot irrigation sprinkler.
Fig. 12.11. Multi-year yield maps of hybrid planting 
within a field are combined to create a yield stabil-
ity map. The results of this analysis can help determine 
where site-specific management could be an opportu-
nity as well as what variability is found within the field.
Fig. 12.9. An example NDVI image of a closed canopy 
corn field mid growing season.


---

177
These analyses can be used to developing manage-
ment zones and prescriptive recommendations. A 
multiyear yield history of a field is essential to avoid 
drawing conclusions that are affected by the weather 
or other unpredictable factors that may occur within 
individual growing seasons.
Analysis of Agronomic and  
Machine Data
Today, both agronomic and machine data are read-
ily available and can be efficiently analyzed together. 
This results in more available parameters which help 
to explore relationships, as well as yield or profit fac-
tors. By combining the agronomic and machine data, 
it may be possible to improve the selections of hybrids. 
Capturing machine data today through wireless tech-
nology makes this type of analysis much easier. The 
following example (Fig. 12.12), provides results where 
both agronomic (e.g., yield) and machine data were 
included in the final summary.
Strip and split-planter studies have been used 
since the early days of precision agriculture. Typi-
cally, yield is the primary response variable used 
to assess the results of these field scale studies. For 
this example (Fig. 12.13), a replicated split-planter 
experiment was conducted comparing two soy-
bean varieties by the farmer. The results indicated 
a 5.3 bu acre-1 yield difference between the two 
varieties. The corresponding results would have 
been that Variety A outperformed B. If the results 
stopped at this point, this may or may not have been 
the most profitable decision. Adding machine data 
to the analysis brings a different perspective. The 
machine data showed that the maintenance costs 
were higher for A than B. These results were attrib-
uted to Variety A having a green stem and higher 
moisture content at harvest than variety B. There-
fore, while variety A generated the higher yield, it 
may have produced a lower profit.
Fig. 12.12. Example results from multi-year soybean 
analysis illustrating high, average and low yield areas (a) 
and variation of yield or yield stability (b) over time. Both 
are an important early step in evaluating the develop-
ment of management zones through this type of analysis.
Fig. 12.13. Example of how agronomic and machine data can be merged to provide a deeper analyses of two 
soybean varieties. While the agronomic data, in this case yield, indicates a 5 bu acre-1 benefit, the machine data 
quantifies energy and field capacity differences during harvest permitting and more detailed costs and profit analy-
sis required to make a decision.


---

178
Data Interpretation and Correlation
Data interpretation can mean different things to 
different people, but most simply it means the 
explanation of something. Each day, we are pre-
sented with information that must be analyzed 
and explained. This process may show itself at the 
grocery store when comparing costs per ounce 
between two products. For precision agricul-
ture, interpretation has involved viewing yield, 
as-planted or as-applied maps. Visualization has 
been the base means for interpreting field vari-
ability and results. While data has been analyzed 
using AgGIS or Farm Management information 
Software (FMIS) packages, many farmers view 
and interpret maps that are presented by in-cab 
displays, through APPs, or printed from a FMIS 
(Fig. 12.14). So, interpretation has primarily been 
subjective.
In precision agriculture, geostatistics are used to 
identify trends, evaluate spatial relationships, and 
predict values at locations where information was 
not collected. This analysis approach is available 
in many Farm Management information Software 
(FMIS) packages. These software packages may 
also determine the relationship between the dif-
ferent layers. The strength of the relationship is 
reported as a correlation coefficient that can range 
from -1 to +1. The closer to either -1 or +1 the stronger 
the relationship. Correlation is often confused for 
causation. Just because there appears to be a linear 
relationship between two datasets does not neces-
sarily explain that one data set is a direct cause of 
outcomes in the other. It is important to understand 
that the two concepts are not the same.
An example of how farmers interpret informa-
tion and make decisions is with as-planted data. 
Farmers use as-planted data as a mean of veri-
fication of a planting operation. Data pulled in 
from planting equipment can be converted into 
maps that can be easily visualized and reviewed. 
For example, the maps may show information on 
where, what, the planter row-unit downforce, and 
rate that a cultivar was planted.
As digital agriculture becomes more and more 
widespread, growers are bombarded with increas-
ingly massive amounts of data. This data must 
be managed and processed in a way that is both 
easy for the grower and accurate for proper deci-
sion making. The collection and management of 
accurate data is key to creating as-planted maps, 
as well as other maps that can be used by growers 
to make informed decisions.
Data Mining
Data mining is the process by which information 
is extracted from data and output in an under-
standable format for analysis purposes. Analytical 
processes find patterns within large datasets that 
can be used to extract information and develop 
Fig. 12.14. A grower and an agronomist using a mobile 
app to “smart scout”.
Fig. 12.15. Ohio State PLOTS, an on-farm research app.
Video 12.1. How does a farmer use as-planted data? 
http://bit.ly/as-planted-data
