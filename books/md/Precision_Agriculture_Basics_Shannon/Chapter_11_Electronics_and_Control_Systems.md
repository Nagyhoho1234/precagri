# Electronics and Control Systems

*Source: Precision Agriculture Basics (Shannon), pages 143-156*

10
Introduction
Electronics and control systems are becoming 
increasingly important in the agricultural equip-
ment industry, with signifi cant implications for 
precision farming. In the early 1970s, farm equip-
ment had virtually no electronic components other 
than starting, charging, and illumination circuits, 
much like in the automotive industry. Over the 
past few decades, the use of electronic components 
has gradually increased, fi rst in the automotive 
industry, but followed closely by the agricultural 
and construction equipment industries.
Electronics and control systems were initially too 
expensive to justify in the agricultural equipment 
sector due to low production numbers for most 
tractors and implements. Eventually, production 
costs decreased for electronic and control systems 
to a point they could be installed on agricultural 
equipment. In addition, environmental regulations 
required vehicles with greater than twenty-fi ve 
horsepower to have electronic engine controllers 
and diagnostic capabilities. In agriculture, these 
requirements led to tractors and combines that were 
more fuel effi  cient and could cover more acres in a 
given amount of time. The presence of the electron-
ics as a core technology in agricultural equipment 
simplifi ed implementing precision farming because 
the measurement and communications signals 
required for site-specifi c management were already 
in place on many modern tractors.
Control System Theory
If you’re studying precision farming, you may 
have come across the axiom, “You can’t manage 
what you don’t measure.” This statement applies to 
managing the entire farming operation, measuring 
water, nutrients, crop protection products, seeds, 
soil fertility, and yield to best manage fi elds. With 
electronics and control systems, the focus is on a 
small subset of the overall farming system (i.e., the 
rate control system on a fertilizer applicator) with 
the similar axiom, “You can’t control what you don’t 
measure.” Control systems depend on sensors to 
measure diff erent parts of a machine operation so 
that a computer can control its operation.
The Merriam-Webster dictionary defi nes a sensor 
as “a device that responds to a physical stimulus (as 
Agricultural & Biosystems Engineering, South Dakota State University, Brookings, SD. * Corresponding 
author (aaron.franzen@sdstate.edu).
doi:10.2134/precisionagbasics.2016.0099
Copyright © 2018. American Society of Agronomy, Crop Science Society of America, and Soil Science 
Society of America, 5585 Guilford Rd. Madison, WI 53711, USA. Precision Agriculture Basics. D.k. 
Shannon, D.E. Clay, and N.R. kitchen,  (eds.).
Electronics and 
Control Systems
Aaron Franzen*
Chapter Purpose
Electronics and control systems improvement has increased energy efﬁ ciency and provided op-
portunities for precision farming. The goal of this chapter is to introduce the reader to the basics of 
control systems, electronics, and their applications in precision farming. The ﬁ rst few sections will 
focus on the basics, while the remaining portions of the chapter explore some of the practical uses 
of electronics as an enabling technology for precision nutrient and pest management.
Published online May 9, 2019


---

142
heat, light, sound, pressure, magnetism, or a par-
ticular motion) and transmits a resulting impulse 
(as for measurement or operating a control)” (Mish 
et al., 1996). The sensor might be a load cell that 
measures the weight of dry material in a hopper or 
a speed sensor that measures the angular velocity 
of a shaft. Each of these sensors convert the mea-
sured phenomena to a signal that can be read by a 
computer. The signal might be an analog voltage, 
an electrical current, a periodic signal with vary-
ing frequency, a series of electrical voltage pulses, 
or even a digital signal that the computer knows 
how to decode.
In agricultural equipment, the computer that 
reads the sensor’s signal is commonly referred 
to as an electronic control unit, or ECU. ECUs are 
typically small, embedded microcontrollers that 
monitor sensor data, perform transformation on 
the raw sensor data, and then make decisions or 
share the information with other ECUs on the 
vehicle. Such sharing of transformed data between 
ECUs is very powerful and it allows for informa-
tion to be shared across vehicles. Each ECU sends 
control signals to the moving or state-changing 
device that it is controlling. The device under 
control is typically referred to as an actuator. 
Actuators include electrical motors, valves, linear 
actuators, pumps, meters, and many other devices 
that physically interact with the environment.
Open-Loop Control Systems
Open-Loop control systems do not measure the 
resulting output. An example of an open-loop con-
trol system would be a DC electric motor that can 
be supplied with a variable voltage level to con-
trol the speed. In such a system, a linear response 
between the motor speed and supplied voltage 
is generally expected. However, the speed of a 
DC motor also depends on the amount of torque 
applied to the motor shaft. If this motor were used 
to drive a metering device on a dry material hop-
per, the torque required to turn the meter should 
be greater when the hopper is full than when it is 
empty. This might result in the meter delivering 
5 kg s-1 with the hopper full and 8 kg s-1 when the 
hopper is almost empty, even with the same volt-
age level applied. 
Closed-Loop Control Systems
Closed-loop control systems, also known as 
feedback control systems, use sensors to either 
directly or indirectly monitor the device being 
controlled. A closed-loop control system using 
indirect measurement might adjust the rotation 
speed based on the amount of material in the hop-
per. Since the hopper level is measured, 5 kg s-1 
would be delivered when the hopper is full and 
when approaching empty. The indirect method 
requires that a calibration curve be adjusted for 
changes in the amount of fertilizer in the hopper. A 
more common closed-loop control system is direct 
measurement feedback. In the hopper metering 
example, the sensor would measure the speed of 
the meter and adjust the control signal to maintain 
the desired rotation rate without knowledge of the 
amount of material in the hopper. A system might 
be designed to incorporate both direct and indi-
rect measurement to improve metering accuracy.
Closed-loop control systems typically mea-
sure the resulting actuator status (position, speed, 
angle, etc.) and use a setpoint for the controlled 
parameter. The setpoint is the desired rate or posi-
tion, and can be determined by the operator or by 
an ECU based on the current location in a field. 
The difference between the setpoint and the actual 
output is known as the error. If the setpoint and 
the actual output are the same, the error is zero.
One common example of a closed-loop control 
system is cruise control in a car. When the driver 
reaches the desired speed and pushes the “set” 
button, this is an example of setting the setpoint. 
The cruise control ECU begins monitoring the 
speedometer sensor and controlling the accelera-
tor pedal. You may notice that when using cruise 
control on rolling or hilly roads the engine speed 
increases when going uphill. This is the ECU 
noticing that the speed is slower than the setpoint 
and adjusting the accelerator to speed up. Alter-
natively, after the car crests a hill, the setpoint is 
exceeded and the accelerator slows down. On 
steeper hills, the transmission might even down-
shift. This larger reaction to larger error in speed 
is known as proportional control.
There are many different types of closed-loop 
control schemes, including schemes known as 
Modern control, H+ control, H0 control, and 
Lyapunov Nonlinear control, among others. The 
aforementioned control schemes are well beyond 
to scope of this text, however. The most common 
control scheme used by an ECU in agricultural is 
known as PID Control, or Proportional–Integral–
Derivative (PID) control. A PID controller monitors 


---

143
the closed-loop error and makes changes to the 
signal sent to the actuator to achieve the desired 
setpoint. The general equation used by the ECU 
for PID control is
0
error
ControlSignal
error
error
t
P
I
D
d
K
K
dt K
dt
,
where KP is the Proportional Gain, KI is the Inte-
gral Gain, and KD is the Derivative Gain.
The PID control scheme can be implemented 
using the proportional, integral, and derivative 
terms in the equation above. Controllers using 
only some of the terms are often referred to as P, I, 
D, PI, PD, or ID controllers. The proportional gain 
term determines how much correction is applied 
to the signal based on the current error, while the 
integral gain term corrects for error over time as 
measured by the sum of past errors. The derivative 
term determines how much correction is applied 
based on temporal changes in the error. Deriva-
tive gain reduces the likelihood that the output 
will overshoot the setpoint. The proportional and 
derivative gains are illustrated in the GPS Auto 
Guidance systems section later in this chapter.
Rate Control with Fast Switching Pulse 
Width Modulation
Accurate rate control can be difficult to achieve 
for electronics designers, specifically if there is a 
limit to the cost of the control system. Many elec-
trical actuators have input–output curves that have 
a linear relationship between applied voltage level 
and output. However, control systems that apply 
a varying voltage to control speed are usually 
expensive, inefficient (a lot of the electrical power is 
converted to heat), or both. Due to these problems, 
most rate control is achieved in a different way: the 
maximum voltage level available is switched on 
and off very quickly. The switching can be so rapid 
that it appears seamless. This rapid switching is 
known as Pulse Width Modulation (PWM).
Pulse width modulation functionality is built 
into most microcontrollers, which are consid-
ered the “brains” of an electronic system. In most 
microcontrollers, PWM functionality is initialized 
using a counter with three important parameters: 
BOTTOM, TOP, and COMPARE. The timer counts 
in increments of one from BOTTOM to TOP. Each 
time the counter increments, the microcontroller 
checks to see if the counter value is greater than 
the COMPARE value. If the counter is less than 
COMPARE, the PWM signal is set to ON. If it is 
greater than COMPARE, the signal is set to off. 
The counter continues counting from TOP to 
BOTTOM over and over again, and the percent of 
time that output signal is ON versus OFF can be 
changed by changing the COMPARE value.
For an agronomist, technician, or farmer, it 
is more important to understand a few key con-
cepts about the PWM signal. The most important 
concepts are duty cycle, period, frequency, and 
resolution. The duty cycle is the percent of the time 
that the control signal is turned on in a single 
period. The period is the amount of time required 
for the counter to count from BOTTOM to TOP, 
which depends on the counter increment interval 
and the number of steps from BOTTOM to TOP. 
For example, a PWM signal where the counter 
increments 1,000,000 times per second, with BOT-
TOM = 0 and TOP = 255 (fairly common settings) 
has a period of :
T
256
1 000 000
0 256
steps
period
steps
s
ms period
,
,
.
 
The PWM frequency is the reciprocal of the PWM 
period. For the example given above, the fre-
quency is 3909 s-1( = 1/0.256 ms)
Finally, the PWM resolution is the number of 
duty cycles that can be expressed by the control-
ler. In the above example, the counter goes from 
zero to 255, giving 256 possible values. The resolu-
tion defines how much of the output change in the 
duty cycle is caused by changing the COMPARE 
value by one. So, the resolution in the example 
is 1/256 = 0.39%. Changing the COMPARE value 
from 100 to 101 results in a duty cycle change from 
39.22% to 39.61%. In Fig. 10.1 you can compare the 
counting process (top graph) with the PWM con-
trol signal (bottom graph) as the COMPARE value 
is updated. Figure 10.2 shows three different PWM 
signals with constant, but differing, duty cycle 
and frequency.
Numbers in Electronics and  
Control Systems
Data storage and computations in the embed-
ded ECU systems is slightly different than the 
way you would manually record data or perform 
calculations on a sheet of paper. The normal num-
bering system that you are most familiar with is 


---

144
the BASE-10 numbering system. In BASE-10, each 
digit in a number has a multiplier that ranges from 
zero to nine. Depending on each digit’s position, 
or distance from the decimal point, the total value 
assigned is changed. The BASE-10 number 123.4 is 
equivalent to 1 × 102 + 2 × 101 + 3 × 100 + 4 × 10-1, or 
100 + 20 + 3 + 0.4. The name BASE-10 refers to ten 
being the base to the exponent for each digit, with 
the exponent changing depending on position 
relative to the decimal point. Computers, in gen-
eral, store their memory and make calculations 
in what is known as the BASE-2 numbering sys-
tem. Where BASE-10 has multipliers zero through 
nine, BASE-2 only has the possibility of multipli-
ers being zero or one. This is due to the fact that 
most computer memory systems only have two 
possible states to store numbers: on or off. The 
other main difference is that the base of the expo-
nent for each digit is two. An example of a BASE-2 
number representation might be 100110, which is 
equivalent to 1 × 25 + 0 × 24 +0 × 23 +1 × 22 +1 × 21 
+0 × 20 = 0 + 32 + 0 + 0 + 4 + 2 + 0 = 38 in BASE-10. 
The other common way to refer to BASE-10 and 
BASE-2 numbering systems are decimal numbers 
and binary numbers, respectively.
To convert from BASE-10 to BASE-2, recall that 
1000 in the BASE-2 numbering system is 8 in BASE-
10 (1000 = 1 × 23 = 8). Similarly, 111 in BASE-2 is 7 
(1 × 22 + 1 × 21 + 1 × 2° = 4 + 2 + 1 = 7) in BASE-10. If 
you are given a random decimal number, finding 
the binary equivalent requires finding the sum of 
the binary digits that equals the decimal number. 
As an example, decimal 100 would be equivalent 
to 0 × 27 + 1 × 26 + 1 × 25 + 0 × 24 + 0 × 23 + 1 × 22 + 0 × 
21 + 0 × 20 = 64 + 32 + 4. In general, it makes sense 
to start this conversion from the most significant 
digit. Since 27 = 128, which is greater than 100, and 
26 = 64, the most significant digit has to be 26. Since 
100– 64 = 36 and 25 = 32, we also need the 25 digit. 
We now need to account for the remainder (100– 
64– 32 = 4). Since 22 = 4, we know that we need the 
24 digit and none of the others. Thus, 100 decimal 
is equivalent to 01100100 in binary.
Another way to convert from decimal to binary 
is to divide the decimal number by two and save 
the remainder. You then continue to divide the 
result by two until the result reaches zero. With 
each step in division, the remainder is the binary 
digit moving from right to left in the BASE-2 num-
ber. When dividing by two, the remainder will 
always be either one or zero, which is the same 
Fig. 10.1. a) The counter and compare values for a PWM 
system with BOTTOM = 0 and TOP = 255, 1 ms counter 
rate, 0.256 s period, and 3.906 Hz frequency; b) the 
resulting PWM signal output. Note that this is synchro-
nized PWM update, since the COMPARE value is only 
effectively changed at the beginning of each period.
Fig. 10.2. Three PWM signals: a) 50% duty cycle, 1 Hz 
frequency, 1 s period, b) 20% Duty Cycle, 10 Hz fre-
quency, 100 ms period, and c) 90% Duty Cycle, 5 Hz 
frequency, and 200 ms period.


---

145
as the possible multipliers for binary numbers. 
Below is an example using the remainder princi-
ple to convert 800 decimal to its binary equivalent:
800 2 400
0
400 2 200
0
200 2 10
/
,Re
/
,Re
/
(Most Significant Digit)
0
0
100 2 50
0
50 2 25
0
25 2 12
1
12 2 6
0
6 2
,Re
/
,Re
/
,Re
/
,Re
/
,Re
/
3
0
3 2 1
1
1 2 0
1
,Re
/
,Re
/
,Re
(Least Significant Digit)
Therefore, 800 decimal=1100100000 binary
Computer scientists often use two other num-
bering systems: BASE-8 (octal) and BASE-16 
(hexadecimal). The multipliers for BASE-8 are zero 
through seven while the BASE-16 multipliers are 
zero through fifteen. As one would guess, based 
on the BASE-10 and BASE-2 examples above, the 
base of the exponents are eight and sixteen for 
BASE-8 and BASE-16 numbers, respectively.
Application Control Systems
Machinery used to apply fertilizer and crop 
protection products is usually designed to apply 
the material at a desired quantity per unit area. 
That “quantity” can either be in terms of mass 
or volume specified for each product. Regardless 
of the material, accurate application depends on 
agreement between the machine configuration, 
the electronics configuration and settings, and the 
capabilities of the control system to measure and 
control the application rate. Examples follow for 
more common application equipment in precision 
farming systems.
Liquid Application
Machinery designed to apply liquid materi-
als varies from towed sprayer implements to air 
blast sprayers for orchards. For each liquid appli-
cation system, achieving the desired application 
rate often depends on the pumps pressure versus 
flowrate curve, the concentration of active ingre-
dient in the carrier liquid, transport delays from 
changes in operating condition, nozzle selection, 
and total achievable flow rate. One commonality 
that all systems share is that the flowrate must be 
measured or calculated accurately to achieve the 
desired results.
In liquid chemical application systems, there 
are many goals, including the need: i) to apply 
the appropriate amount of active ingredients, ii) 
to apply an appropriate amount of carrier for ade-
quate coverage, and iii) to apply the appropriate 
droplet size for good canopy coverage. In sprayers 
or other liquid application systems that use noz-
zles, the application rate, droplet size, and spray 
pattern for a given nozzle vary with system pres-
sure. The application rate is determined by the 
concentration of active ingredient in the convey-
ance lines, the flow rate through the lines, and 
speed of vehicle travel through the field. Droplet 
size is determined by nozzle orifice size and the 
pressure drop across the nozzle. For a given noz-
zle orifice, one general equation for flowrate is:
Q
C A
P
o
o
60
2∆
ρ
where Q is the Flowrate, Co is the Orifice Coeffi-
cient, Ao is the Orifice Area,  ∆P is the Pressure 
drop, and r is the Liquid Density. In this equation, 
if the nozzle and liquid remain constant, the equa-
tion simplifies to:
P
K
Q
where K is the Nozzle-Density Coefficient.
This means that, for any selected nozzle and liq-
uid mixture, the flowrate depends on the pressure 
drop across the nozzle. Older machines control the 
flowrate based on the setting of a pressure relief 
valve that can be either electronic or manually 
controlled by turning a knob. This is a way of esti-
mating flowrate via a calibration equation rather 
than direct measurement, but it does allow for 
adequate control of the application rate. However, 
Video 10.1. How do control systems improve the appli-
cation of agricultural inputs? 
http://bit.ly/control-systems-application


---

146
these older systems do not allow for accurately 
maintaining the flow, concentration, and droplet 
size goals simultaneously if flowrates are varied, 
because both the flowrate and the droplet size 
depend on pressure at the nozzle.
Servo Valve
The early liquid application systems that were 
designed for variable-rate application utilized a 
flow meter sensor to directly measure flowrate 
and a radar or wheel sensor to measure ground 
speed. This control system allows for variably con-
trolling the flowrate based on both the measured 
groundspeed and liquid flowrate. The flowrate 
through the system was controlled using a servo 
valve rather than a pressure relief valve. A servo 
valve has a variable position valve spool to par-
tially open or close the valve to achieve variable 
flow control. When the valve is fully open, there 
is much less resistance to flow through the valve 
than when it is partially open. Figure 10.3 shows 
an illustration of the pressure versus flow curves 
for a centrifugal pump and the plumbing system. 
The actual flowrate achieved by the sprayer is the 
point on the graph where the pump curve inter-
sects the system curve. Changes to the servo valve 
setting change the system curve (the 
red dashed curves), resulting in a dif-
ferent achieved flowrate. The main 
drawback to a machine with a servo 
valve, flow meter, and speed sensor 
is that the pressure in the system var-
ies with the servo valve setting and is 
not controlled. It should be noted that 
changing the pressure will change 
the droplet size. 
Next Generation of Sprayers 
and Retrofit Kits
The next generation of sprayers 
and retrofit kits for variable-rate liq-
uid application use a variable-speed 
fixed-displacement chemical injec-
tion pump and mixing baffles to mix 
pure active ingredient with a car-
rier liquid inside the plumbing of 
the sprayer. These systems also use 
a ground speed sensor, but com-
bine it with a pressure bypass valve 
to maintain constant pressure. A 
fixed-displacement pump, unlike a 
centrifugal pump, has a known or calibrated rela-
tionship between pump speed (in RPM or cycles 
per minute) and flow rate. The controller varies the 
chemical injection pump speed based on desired 
application rate and groundspeed to achieve 
variable-rate application of the active chemical. 
The flowrate of the carrier liquid is constant, pro-
viding constant carrier flowrate, pressure, and 
droplet size. The major drawback of this is that the 
concentration of the active ingredient is varied, 
which can result in chemical concentrations that 
are not within the chemical’s labeled use ranges. 
Additionally, on a long spray boom, any change 
in active chemical application rate requires all of 
the pipes between the mixing baffles and the noz-
zles to be pumped out before the new rate of active 
chemical application is realized. Nozzles farther 
away from the mixer contain more volume of tub-
ing than those at the center of the boom, resulting 
in longer application rate transition times for the 
boom ends when compared to the boom center. 
The effects of this transition time, or transient, is 
often referred to as the Christmas tree effect since 
the resulting spray pattern in the field is often vis-
ible in a triangle pattern as the machine moves 
Fig. 10.3. The flowrate of a centrifugal pump depends on both the pump 
curve and the system curve. Changes to the system configuration change 
the system curve, which could fall between the two red dashed lines. When 
a servo valve is adjusted to control flowrate, it also effects the pressure at 
the nozzles and can negatively impact droplet size. The red hatched area 
represents the possible system curves depending on servo valve setting.


---

147
through the field. The Christmas tree effect at a 
straight line transition from one rate to another is 
shown in Fig. 10.4. 
Some new sprayer retrofit systems combine the 
flow meter, servo valve, and speed meter for a car-
rier flow controller with the chemical injection 
pump for concentration control. In these systems, 
the control systems for the carrier rate and the 
chemical injection rate work together to maintain 
a constant concentration of active ingredient, no 
matter the application rate. In a combined servo 
valve and chemical injection system, the controller 
uses the measured carrier flowrate, groundspeed, 
and desired flowrate to control both carrier flow 
and concentration, assisting in providing ade-
quate coverage without risk of different nozzles 
applying different active chemical rates across 
the boom. The major drawback of this combined 
system is that different flowrates result in vary-
ing nozzle pressure and droplet sizes. To alleviate 
this problem, the vehicle ground speed needs to 
be matched to the desired application rate.
Sprayer Boom
Many liquid application systems divide the 
sprayer boom into multiple sections that can be 
turned on and off independently, known as boom 
section control. For example, a ninety-foot spray 
boom might be divided into six sections, each fif-
teen feet long. In manual operation, a section 
controller in the cab can be used by the operator to 
turn individual sections on and off as the machine 
moves through a field. If a variable-rate prescrip-
tion is used, the controller can automatically turn 
boom sections on or off based on its location in the 
field. The prescription map can also include keep-
out zones around water features or field edges to 
avoid unintended application in those areas. Each 
boom section is controlled by its own solenoid 
valve, which is either fully on or fully off. Machines 
with chemical injection pumps or servo-valve flow 
control require coordination with the control sys-
tem in order for section control to be successful. 
Both the main carrier pump and the chemical injec-
tion pump controllers must be aware of how many 
sections are currently applying product and adjust 
their flow rates accordingly. Systems that use pres-
sure relief valves maintain a constant pressure and 
can implement boom section control without addi-
tional controller coordination.
The most advanced, and typically most expen-
sive, liquid application systems combine boom 
section control with individual nozzle control to 
achieve very fine-grained control of the applica-
tion rate. Individual nozzle controller schemes 
typically group nozzles in pairs, with only one 
of the nozzle pairs turned on at any given time. 
Each nozzle has its own small solenoid valve that 
is turned on, or opened, for short pulses of time. 
The application rate is dependent on the length of 
the pulse. This pulsing of valves is another exam-
ple of pulse width modulation (PWM), and it is 
an approach to provide variable rate control. The 
only difference between individual nozzle PWM 
and the PWM section, discussed earlier, is that the 
nozzle is controlled with a signal that has a much 
slower frequency than the PWM signals used to 
control a motor or hydraulic valve. This means that 
the nozzle valve is allowed to completely open for 
each PWM cycle.
Individual nozzle control liquid application 
generally improves application uniformity and 
controllability. Because the nozzles are controlled 
in pairs, with only one or the other turned on at 
any one time, the system can maintain a constant 
pressure across the boom at a range of application 
rates. Pulse width modulation–controlled nozzles 
also allow for turn compensation along the boom. 
As the vehicle turns, the nozzles on the outside 
of the turn dispense more liquid than those on 
the inside. The individual nozzle control systems 
reduce the overlap caused by multiple, overlap-
ping passes and improve coverage along field 
boundaries and keep-out zones when compared 
to boom section control.
Liquid application control systems that don’t 
use spray nozzles are simpler because there is 
no need to maintain constant nozzle pressure for 
droplet size and flow regulation. Controllers for 
starter fertilizer pumps and other non-nozzle–
based systems can use the same servo-valve, flow 
meter, and ground speed sensor combination to 
control flow rates.
Dry Product Application
Dry material application is typically achieved 
by either a box spinner–spreader or a pneumatic 
spray boom approach. In both cases, the material 
is loaded into a box with a conveyor belt or chain 
on the floor. The conveyor moves the material out 
of the box, and the rate can be adjusted by varying 


---

148
the conveyer speed. With dry material, there is no 
concern for active ingredient concentration ver-
sus the carrier as the carrier is simply air. There 
is, however, a need to know the material compo-
sition, to achieve desired rates. For example, if the 
fertilizer being applied is labeled as 20% nitro-
gen and the goal is to apply 50 pounds per acre, 
the prescription for raw material application rate 
would need to be 250 lb acre-1 = 50 lb acre-1/0.2 lb 
acre-1 of raw material.
With box spreader style machines, the con-
veyor drops the dry material onto spinning disks 
that accelerate the material to cover a larger swath 
width than the spreader box itself. The spread pat-
tern for any material will depend on the speed of 
the spinning disks, the density of the dry parti-
cles, and the particle size, while the application 
rate depends on the speed of the conveyor belt. 
Control systems for variable-rate control of box 
spreaders typically include speed sensors for the 
spinning disks and conveyor belt, servo valves 
to control the speed of the disks and conveyor, a 
ground speed sensor, and load cells to measure 
the weight of the material in the box. Spinning 
disk spreaders do not allow for high resolution 
spatial control granularity.
Dry box spreaders are available on the market 
with multiple nested boxes with their own con-
veyor belts to apply more than one product in a 
single field pass. If multiple products that are 
applied at variable rates are desired, a separate set 
of speed sensors, servo valves, and load cells will 
be needed for the conveyor motor in each prod-
uct box. It is also important to recognize that even 
though each of the products is accelerated by the 
same spinning disks, differences in density or par-
ticle size will result in different spread patterns.
Pneumatic dry material applicators use the 
same type of conveyor box as the spinning disk 
spreader to control the application rate, but use fast 
moving air to accelerate the product through long 
spray booms, similar to liquid application spray-
ers. Rather than spinning disks, the material falls 
into a mixing manifold for each boom section, the 
mixed product is then blown across the boom. A 
control system for variable-rate pneumatic appli-
cation control requires the same conveyor speed 
sensor, servo valve controller, ground speed sen-
sor, and load cells, and operates in much the same 
way as the box spreader control system. Pneumatic 
applicators can provide more granular spatial con-
trol than box spreaders if the air and/or product 
mixing manifolds are gated for each boom section, 
but this is not a common practice.
Boom Height Control
In rolling or hilly fields, both liquid and 
pneumatic dry application can be improved by 
controlling the height of the booms, either to pre-
vent damage to the boom or to improve coverage 
by maintaining a steady height above the crop 
canopy or soil surface. Most boom height control 
is achieved by using a hydraulic cylinder to lift 
and lower the ends of the boom, and an ultrasonic 
sensor to measure the distance to the canopy. 
Ultrasonic sensors combine a speaker and micro-
phone into a single device. The speaker sends a 
signal that has a higher frequency than the human 
ear can hear. The microphone converts the time 
between the speaker emitting and the microphone 
receiving the reflected signal to distance based on 
the known speed of sound to determine the boom 
height. The result is that boom heights that are rap-
idly adjusted to maintain the proper distance from 
Video 10.3. How does automated boom height control work?
http://bit.ly/automated-boom-height
Video 10.2. Why is sprayer boom height control important?
http://bit.ly/sprayer-boom-height


---

149
the target. The boom leveling controller should be 
calibrated for the machine that it is installed on.
Anhydrous Ammonia Application
Although anhydrous ammonia has been a 
widely used nitrogen fertilizer source, variable-
rate application is more difficult to implement due 
to the “dual-phase” nature of ammonia. Unlike 
water, anhydrous ammonia in the tank and 
plumbing lines exists in both liquid and vapor 
phases. Liquid flow meters are inaccurate due to 
the presence of the vapor, while gas flow mea-
surement devices don’t work due to the liquid 
portion. Without the ability to accurately measure 
the flowrate, it is difficult to accurately control the 
rates. Remember, you can’t control it if you can’t 
measure it.
For variable-rate anhydrous ammonia applica-
tion, the product must be cooled sufficiently so 
that it no longer contains vapor. The amount of 
cooling required depends on the temperature of 
the ammonia and the pressure in the tank. Once 
cooled, ammonia flow rate can be measured using 
a liquid flow meter.
The final issue that complicates variable-rate 
anhydrous application is that ammonia is not typ-
ically pumped, but rather forced out of the tank 
and through the applicator knives into the soil by 
the pressure in the tank itself. While ammonia 
pumps do exist, the caustic and corrosive nature 
of ammonia means they are not often used for fer-
tilizer application. Additionally, the pumps only 
work well for liquid ammonia, and would require 
the temperature to be held below the freezing 
point of ammonia, or -28 °F.
Manure Application
Manure is often applied to agricultural fields 
as a symbiotic byproduct of livestock production. 
However, unlike liquid and solid fertilizers, the 
amount of nitrogen, phosphorus, potassium, and 
other nutrients contained within the manure is 
highly variable. With such variability, manure is 
not applied in a variable-rate manner as often as 
liquids and granular materials. However, it is pos-
sible to target application to problem areas in the 
field. Retrofit electronic kits are available to con-
vert manure spreaders to allow for variable rate, 
working mostly in the same manner as the dry 
applicator systems discussed previously.
ISOBUS and/or CAN Communication
ISOBUS, formally known as ISO 11783, is the 
common term referring to the international stan-
dard for “tractors and machinery for agriculture 
and forestry- Serial control and communica-
tions data network” (ISO, 2007). Building on top 
of a previous standards (SAE j1939, IEC 61162) 
ISOBUS defines the system for tractors and imple-
ments to communicate with one another, as well 
Fig. 10.4. a) A sprayer with optical canopy sensors wired in a Bus topology; b) an older, traditional serial communi-
cation sprayer wired in a Star topology. In the star configuration, all ECUs that need to communicate with eachother 
require a direct connection. With the bus configuration, all communication is shared on the same wires, greatly sim-
plifying the wiring harnesses and enabling easier data collection.


---

150
as standards for machine diagnostics. ISOBUS 
defines the physical communication layer (i.e., 
wiring, connectors, signal levels) using the tech-
nology developed by Bosch called Controller Area 
Network, or CAN, version 2.0B. It also standard-
izes the address numbers for electronic control 
units (ECU) in the system, the priority for differ-
ent messages, and the data formatting for sharing 
data between the tractor and/or implement mobile 
system and a personal computer (Oksanen et al., 
2005).
The ISOBUS standard divides the communi-
cation network into two separate, but connected, 
busses. A bus topology in computer networking 
is a shared set of wires that multiple different 
ECUs can communicate through, whereas a star 
topology is a system where each ECU on the net-
work requires individual connections to the other 
ECUs. As shown in Fig. 10.4, the standards com-
mittee’s decision to use a bus rather than star 
topology simplified the wiring, since all data com-
munication is on the same bus connection. The 
two separate busses in ISOBUS are the Tractor Bus 
and the Implement Bus. The Tractor Bus includes 
the ECUs for the engine, transmission, steering, 
PTO, hitch, and auxiliary hydraulic valves. The 
Implement Bus includes the ECUs for the imple-
ment, the Universal Terminal (UT), task controller, 
GPS and/or GNSS receiver, file system, and auxil-
iary inputs like joysticks or other electronic user 
interfaces. The Implement Bus and Tractor Bus are 
connected by a special ECU known as the Tractor 
ECU (TECU) in a bridge configuration. The bridge 
configuration means that the TECU listens to all 
communication on both the Tractor and Imple-
ment busses, selectively deciding which messages 
should be relayed from tractor bus to implement 
bus, or vice versa.
The ISOBUS standard includes defined mes-
sages for sending information concerning engine 
and ground speeds, transmission status, fuel econ-
omy, hitch and valve statuses, and GPS locations. 
The standard also defines messages for one ECU to 
send requests to other ECUs for such data. Many 
messages have a required frequency with which 
they should be sent, with critical information like 
speed and location typically being sent more fre-
quently (~10 times per second). Other data might 
be sent only once per second or when the vehicle 
has traveled a certain distance. The standard also 
has three bit priority field for each message, with 
higher priority messages being sent first.
Each message on ISOBUS includes a 29-bit 
identifier number and up to eight bytes (64 bits) 
of data. The identifier includes the sending ECU’s 
address, the destination ECU address, and a num-
ber called the Parameter Group Number (PGN) that 
indicates what is included in the data field of that 
message. There are also reserved ECU addresses 
that indicate that a message is intended to be 
broadcast, or sent to all other ECUs. Typically, the 
ECUs only listen to messages that are related to 
its own functionality. For example, to achieve the 
proper flowrate for each point in a field, a sprayer 
controller on the implement bus needs to know 
the ground speed and prescribed application rate.
It can ignore messages relating to the tractor’s 
lighting configuration. This can be accomplished 
by using a filter on the message identifier to only 
react to the important messages.
The Universal Terminal is an ECU with both a 
screen and user interface that allows the operator 
to interact with the implement, change settings, 
create tasks in the field, and collect data from the 
system (as an applied map, etc.). When an imple-
ment is connected to the bus, the ECU that controls 
the implement (after claiming an address) has to 
send all of the information needed to interface 
with the implement and be presented to the oper-
ator on the UT. This set of information includes 
button functions, graphics, and all of the different 
screen views, and is known as the implement data 
pool. Most UTs will store the implement data pool 
so that this large data transfer only needs to occur 
once per tractor or implement connection. The task 
controller and file system have separate addresses 
in the ISOBUS system, but are typically housed 
in the same enclosure as the UT. ISOBUS Univer-
sal Terminal allows a single display to be used to 
control many implements rather than needing a 
separate control box in the cab for each implement.
ISOBUS equipment is tested and certified 
for standard compliance at meetings known as 
Plugfests, where engineers from different manu-
facturers test their new ECUs for compatibility. 
These events are important because compatibility 
can improve the reliability of a product.
Telemetry
Telemetry is the collection of data from a mov-
ing vehicle. This information is generally collected 


---

151
in real-time using radio or cell phone frequencies. 
Telemetry could include the tracking of semi-
trucks in the shipping industry, tracking location 
and orientation during UAV flights, or tracking the 
operation of the tractor and implement during an 
operation in the field.
Wireless or cellular telemetry can allow a farm-
ing operation, dealership, or agricultural retailer 
to monitor the operation and status of their 
machinery fleet, including operator efficiency and 
maintenance or performance needs. For example, 
a large operation with many machines might have 
the capacity to identify more or less productive 
operators. Using this information, the managers 
could make decisions that would increase produc-
tivity and efficiency. Collection of telemetry data 
has become easier with the implementation of the 
ISOBUS standard, since most of the information is 
available as messages on the bus. Telemetry services 
are available from multiple parties including trac-
tor manufacturers and data management services. 
Wireless Applications in Agriculture
Wireless sensor networks have been explored 
for agricultural operations for over a decade, with 
varying levels of success. These networks place 
small, low-power, wireless microcontrollers that 
are interfaced with sensors at specific locations, to 
monitor changes in soil moisture, temperature, pH, 
humidity, or other factors. The sensor measure-
ments can be sent via wireless radio to an internet 
connected gateway for upload to a server, stored 
in the device and transferred via radio during a 
periodic visit to the field, or even sent via multiple 
“hops” from one sensor node to another for collec-
tion at a central datalogger.
A major hurdle for using wireless sensor net-
works in agriculture is that many radio frequencies 
are absorbed by water. During the growing sea-
son, a great portion of a plant is made up of water. 
This can reduce the distance that information can 
be transmitted if sensors are placed within the 
crop canopy.
GPS-aided Guidance
Global Positing System–aided guidance, often 
referred to as lightbar guidance, is a visual aid for 
the machine operator to reduce overlap of product 
application or ensure straight rows during plant-
ing. The operator defines a line that they would 
like to follow in the system, usually by pressing 
a button to indicate the two ends of the line. This 
Fig. 10.5. Lightbar assisted guidance display. The LED indicators and map both suggest that that the vehicle is to the 
right of the desired path. The operator should correct the course by turning the steering wheel to the left.


---

152
type of line is referred to as an A–B line, where 
point A is the first point selected and point B is the 
second. The lightbar has a series of LEDs or light 
bulbs in a horizontal line, as seen in Fig. 10.5. When 
the vehicle is directly on the desired AB line, the 
middle LED would be lit as a visual indicator of the 
position error. As the vehicle moves further away 
from the line, the LED indicator strip will light 
up other indicators farther away from the center, 
with the vehicle’s distance from the desired line 
proportional to how many indicators are lit. Light-
bar guidance can save money by ensuring that the 
driver maintains the proper swath spacing, reduc-
ing fuel consumption and application overlap.
GPS Auto Guidance Systems
By making perfectly aligned and spaced swaths 
in the field, GPS Auto Guidance systems minimize 
fuel consumption and application overlap. In the 
auto-guidance case, rather than just indicating to 
the driver that the vehicle is out of position, the 
system physically controls the steering to correct 
the course. This can be done with a mechanical 
connection to the steering wheel, or with a hydrau-
lic valve that can adjust the steering angle directly.
Important parameters for auto-guidance sys-
tems include the look-ahead distance and one or 
two PID gain factors from the PID section of the 
chapter. The look-ahead distance is the point in 
front of the tractor that is used to calculate how 
the controller should steer the vehicle. The typical 
gain factors used in auto guidance control sys-
tems are the proportional gain and derivative gain, 
which might be called “line acquisition aggres-
siveness” and “offline sensitivity”, respectively, in 
a commercial product. Proportional gain deter-
mines how the controller will respond to being off 
of the line by a distance, or position error, while 
derivative gain determines how the controller will 
respond to being out of alignment with the AB 
line, or angular error. Larger gain values result in 
quicker steering response, but might also result in 
an unstable system.
Implement Steering
When very small amounts of position error are 
allowable from one pass to another, such as in strip 
till and planting operations, it is possible to improve 
pass-to-pass repeatability by steering both the trac-
tor and the implement. For implement steering, a 
second RTK GPS receiver is mounted on the imple-
ment itself. This receiver monitors the location of 
the implement and uses either a linkage on the 
hitch or a steering coulter making contact with the 
soil to push the implement from side-to-side. Auto-
guidance steering in combination with implement 
steering independent of the tractor can reduce mis-
aligned passes to very small levels, potentially to 
the centimeter range.
Equipment Control
Other control systems in modern precision agricul-
ture include control of planter downforce and seed 
metering systems. Both of these technologies are 
relatively new, and have the potential to improve 
planting performance when properly implemented.
Planter Downforce
The force applied to a fixed mount planter’s 
row opening and closing units can vary with soil 
moisture, soil type, topography, and plant residue. 
Uniform down force is desirable to ensure the best 
seed to soil contact and improve germination uni-
formity. Down force control systems use load cells 
to measure the force on individual row units, adjust-
ing the hydraulic or pneumatic pressure applied to 
each row unit to achieve desired depth and force.
Precision Seed Placement
Proper seed spacing is an important factor in 
maximizing the potential of every seed. Skips, or 
seeds that should have been placed but were not, 
reduce the yield potential for that area of the field 
to zero. Doubles, or seeds placed too close together, 
create a situation where two plants will compete 
for nutrients and water, reducing the yield poten-
tial of both seeds considerably. Monitoring for 
skips and doubles can be an important part of 
Video 10.4. How does GPS auto-guidance create value 
for a farmer?  http://bit.ly/GPS-auto-guidance


---

153
analyzing a planting operation and making adjust-
ments to the equipment.
Advances made in the recent years in seed 
metering, placement, and measurement have been 
large. New metering units are capable of full sin-
gulation of soybean seeds, which was previously 
unattainable. Seed meters with multihybrid and 
variable-rate seeding capabilities are also now 
available to further improve planting capabilities. 
Variable-rate seeding uses information such as 
location and speed. 
Some of the best practices for variable-rate 
and multihybrid seeding are still being deter-
mined on the agronomic end. For example, there 
are approaches that place more expensive (hope-
fully higher-yielding) varieties in the best areas 
and a less expensive but adequate variety in other 
areas. Other approaches focus on planting dis-
ease- or pest-resistant varieties in zones that are 
at higher risk, with the rest of the field planted 
with a more generic hybrid. Since the technol-
ogy is so new, some of the on-farm research topics 
mentioned in Chapter 13 (Kyveryga et al., 2017) of 
this book will be important to learn how to best 
use these technologies.
Summary
In every control system, the first requirement in 
achieving controllability is that you must be able 
to measure what you want to control, from liquid 
application to seed placement and everything in 
between. ISOBUS has improved the ability of farm-
ers to choose mixed-manufacturer operations, and 
also greatly simplified the tasks of farm data collec-
tion from machinery operations.
Problems
1. What types of electrical signals would you 
expect to as the output of a sensor?
2. In open-loop control, why can we not be 
certain that the speed or rate of an actua-
tor is at its desired value?
3. In a closed-loop control system, what is the 
setpoint? How is it related to the error?
4. Thought experiment: Open-loop control 
using feedback is never guaranteed to 
exactly meet the setpoint if only propor-
tional gain is applied to the error. Which 
gain, integral or derivative, would need 
to be added to the system to ensure the 
setpoint is reached?
5. What are the benefits and drawbacks of 
liquid sprayer system with a servo valve 
to control flow rate?
6. Why is it possible to control flowrate on a 
conventional nozzle based liquid applica-
tion system only by changing the pres-
sure relief valve?
7. Why is manure less likely to be applied in 
a variable-rate manner when compared 
to granular or liquid based fertilizers?
8. List at least three reasons why it is difficult 
to apply anhydrous ammonia fertilizer in 
a variable-rate manner.
9. If you had a PWM controller that incre-
mented its counter 16 million times per 
second, what would the maximum PWM 
resolution be if you wanted the frequency 
to be 20 kHz? What would the BOTTOM 
and TOP counter values need to be set at?
10. How are lightbar guidance and auto-steer 
guidance similar? What is the major dif-
ference? How could the two technologies 
improve efficiency in a tillage operation?
11. What are two major benefits of ISOBUS 
using a bus network topology instead of 
a star topology? (at least two)
12. How does implement steering improve 
the potential accuracy of product and 
seed placement?
13. How can improved seed placement and 
seed meter monitoring improve yields?
14. What is the Universal Terminal in an ISO-
BUS system?
15. What are the advantages of filtering mes-
sages in an ISOBUS system?
Acknowledgments
Support for this document was provided by South 
Dakota State University, Precision Farming Systems 
community in the American Society of Agronomy, 
International Society of Precision Agriculture, and the 
USDA-AFRI Higher Education Grant (2014-04572). The 
use of trade names is for the convenience of the reader 
and does not imply endorsement by the author.


---

154
REFERENCES AND ADDITIONAL READINGS
Ag Leader Technologies. 2017. The complete pack-
age – Ag Leader Technology. Ag Leader.  www.
agleader.com (verified 1 Jan. 2017). 
Close, C.M., and D.K. Frederick. 2001. Modeling and 
analysis of dynamic systems. John Wiley & Sons, 
New York. 
Goodwin, G.C., S.F. Graebe, and M.E. Salgado. 2001. Con-
trol systems design. Prentice Hall, Upper Saddle, NJ. 
ISO. 2007. ISO 11783. Tractors and machinery for 
agriculture and forestry- Serial control and com-
munications data network. Part 10: Task control-
ler and management information system data 
interchange: 100. American National Standards 
Institute, Washington D.C. 
Kyveryga, P., T.A. Mueller, and D.S. Mueller. 2017. 
On-farm replicated strip trials. In: D.K. Shannon, 
D.E. Clay, and N.R. Kitchen, editors, Precision ag-
riculture basics. ASA, CSSA, SSSA, Madison, WI. 
Mish, F.C., J.M. Morse, and E.W. Gillman, editors. 1996. 
Merriam-Webster’s collegiate dictionary. 10th ed. 
Merriam-Webster Incorperated, Springfield, MA. 
Oksanen, T., M. Öhman, M. Miettinen, and A. Visala. 
2005. ISO 11783–Standard and its Implementa-
tion. IFAC Proc. Vol. 38(1): 69–74 
Precision Planting. 2017. Precision Planting Delta-
force. Precision Planting, Tremont, IL. http://
www.precisionplanting.com/#products/delta-
force/ (verified 5 Jan. 2017). 
Raven Industries, Applied Technology Division. 2017. 
Raven Precision. Available at www.ravenpreci-
sion.com (verified 1 Jan. 2017). 
