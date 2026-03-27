# Development of a commercial vision guided inter-row hoe: achievements, problems and future directions

*Source: Precision Agriculture (Stafford & Werner), pages 672-677*

Development of a commercial vision guided inter-row hoe:
achievements, problems and future directions
Nick Tillett1, Tony Hague1, Philip Garford2 and Peter Watts3
1Silsoe Research Institute, Wrest Park, Silsoe, Beds, MK45 1HS, UK
2Garford Farm Machinery, Hards Road, Deeping St James, Peterbough, PE6 8RR, UK
3Robydome, Woodall Business Park, Sudbury, Suffolk, CO10 6WH, UK
nick.tillett@bbsrc.ac.uk
Abstract
This paper describes computer vision research for inter-row hoe guidance and subsequent
commercial developments. The system developed at Silsoe Research Institute (SRI), UK uses a
digital band pass filter to extract underlying structure from scenes that includes several crop rows.
A Kalman filter is used to fuse vision observations with implement motion information, providing
a robust estimate of lateral offset and heading. Field evaluation gave standard deviations in lateral
error of between 9 and 12mm at speeds of up to 10 km h-1.
In 2001, Garford Farm Machinery, Robydome Electronics and SRI developed a commercial
version that has been successfully used in sugar beet, cereals, carrots, parsnips, onions, leeks,
brasicas, field beans and pumpkins.
Keywords: vision guidance, inter-row cultivation, automatic control.
Introduction
Research in computer vision for the guidance of agricultural equipment along crop rows has been
in progress for at least 17 years (e.g. Reid and Searcy, 1986). Camera and computer hardware has
become increasingly robust and affordable in recent years leading to much research interest. Our
early work (Tillett et al, 1998) was based on an experimental autonomous vehicle which used a
Hough transform technique to identify and target individual (brassica) plants. Åstrand and Baeveldt
(2002) used a similar approach in locating crop rows for a mobile robot for mechanical weed
control. Olsen (1995) identified the practical difficulty of automatically setting a grey level
threshold to segment between plant material and background as required by most techniques
including the above Hough transform based methods. He developed two techniques that avoided
the need for such a threshold. These were based on a vertical summation of grey scale pixels and
exploited prior knowledge of crop row spacing. Both methods extract information from several
crop rows, an inherently more robust approach than those that view only a single row. Workers who
have developed systems to follow single crop rows suggest that performance can be improved by
use of multiple cameras, each following a single row (Slaughter et al, 1997; Anon, 2001). However,
the cost and complexity of fitting multiple cameras is not commercially attractive.
Subsequently, our work hasexploited the periodic pattern due to multiple crop rows within a single
image without the need to set thresholds. A method is presented by which this may be implemented
in real time. Inter-row cultivation was chosen as the exemplar as it is an existing agricultural
practice in which vision guidance could be implemented without the need for significant changes
to conventional agronomic systems. This might not be the case with other applications such as
agrochemical spot spraying, for example. Our intention was to prove the technology in this
application as a means of gaining acceptance for the technology in a wider range of applications
over the longer term.
Precision Agriculture
671


---

Experimental equipment development
Mechanical configuration
In order to make best use of research resources and to make commercial technology transfer easier,
we based our systems on two commercially built steerage hoes provided by Garford Farm
Machinery. A schematic is shown in Figure 1. Both consisted of two frames. The front frame was
connected to the tractor via the 3-point linkage with check chains tight. Two flanged wheels that
also served to resist lateral forces controlled height. The rear frame was linked to the front allowing
+/- 150 mm of sideways movement controlled by hydraulic cylinders. One hoe was configured for
220 mm wide cereal rows and the other for sugar beet at 500 mm row spacing. A video camera was
mounted on the moving frame inclined down at approximately 40o to the vertical such that it
viewed four beet or five cereal rows to one side of the tractor.
Image Analysis and row tracking
The computer platform used in the experimental work was a 200 MHz Pentium PC that grabbed
images and ran the row tracking software at 25 Hz. The images were passed through a digital band
pass filter that exploits the periodic amplitude variation of horizontal scan lines due to the parallel
crop rows. Given the geometry, a filter is derived which allows the frequency of the crop rows to
be extracted whilst attenuating the lower frequency effects of shadows and spurious higher
frequency features such as weeds. The derivation of that filter f (x), which can be considered as a
template for matching crop rows, is given by Hague and Tillett (2001) as:
(1)
672
Precision Agriculture
 
 
Figure 1. Schematic of the experimental hoes.
)]
sin(
)
[cos(
127
)
(
x
x
x
x
f
b
c
b
ω
ω
ω
=
 


---

where
ωc is the angular frequency corresponding to the nominal row spacing (radians/pixel)
ωb = 0.15 ωc a tolerance band to allow for some inaccuracy in row spacing
x is the horizontal distance across the image (pixels)
The observations of row location from the band pass filter were then passed to an extended Kalman
filter (EKF), a recursive least squares estimator (Bar-Shalom and Fortmann, 1988). The Kalman
filter estimates three states. The first two, camera lateral offset and heading angle with respect to
the crop rows, are the states necessary for dynamic tracking. A third state, the camera steady state
angular misalignment, is also estimated so as to avoid the need for very accurate mechanical
alignment. The Kalman filter operates in a predict/correct cycle. The prediction step is based on
a process model that incorporates knowledge of the kinematic constraints of the system. It also uses
odometrically measured forward distance and position transducer measured side shift
displacement. The correction step uses an observation model based on a pin hole camera
representation of the optics and the predicted step to calculate expected row position in image co-
ordinates. That expected position is compared to the observed value to determine an error term.
Provided that error does not exceed a validation gate, it is used to update the state estimate using
the standard first order EKF equations. These revised states are then used in the calculation of the
next prediction step and so the cycle continues. The simple on/off hydraulic control system uses
the latest estimate of lateral offset to determine side shift movement. For a more detailed
mathematical explanation, the reader is referred to Tillett and Hague (1999).
The recursive nature of the Kalman filter ensures that previous information is fully utilised in
successive estimates, making the system robust to short periods (approximately 4m) in which
vision observations are poor or non-existent (Tillett et al, 2002. As the location of crop rows in the
image can be predicted from prior information, the search time for image features is reduced, the
correct set of rows can be identified consistently and spurious vision observations identified and
rejected. Due to the stochastic nature of the Kalman Filter, a measure of confidence is available
to the operator.
Performance evaluation
The overall agronomic performance of both cereal and sugar beet vision guided hoes has been
evaluated jointly with ADAS, UK (Blair, A.M. et al, in press; Wiltshire, J.J.J et al, in press). The
broad conclusion of this work was that vision guided inter-row cultivation allows farmers to reduce
their herbicide use whilst maintaining crop yield and acceptable levels of weed control. In this
paper, we will present only the engineering performance with respect to lateral precision.
To record hoe offset, one set of blades was removed and replaced with a nozzle dispensing a dye
that stained the soil. Performance was assessed by measuring lateral position of the soil trace
relative to the crop rows.
Evaluation under typical field conditions gave standard deviations in lateral error of between 9 and
12mm at speeds of up to 10km h-1. On this basis, one would not expect peak error to exceed 30
mm (Figure 2). This exceeds the performance of most manual guidance systems (Home et al,
2002).
Commercial developments
In 2001, Garford Farm Machinery in conjunction with Robydome Electronics and SRI developed
a commercial guidance system which has been marketed under the name RoboCrop. These
developments have been based on the original concept, with special attention to mechanical
robustness and cost. For example, PC hardware has been used and the single board computer uses
flash memory. Attention has also been paid to the user interface based on a high quality colour LCD
Precision Agriculture
673


---

display. This provides a live video image, system performance status and a simple menu driven set
up procedure. Sales of the vision guidance system had reached 16 by the end of 2002. Whilst the
original research was conducted on sugar beet and cereals (220 mm row spacing), the equipment
is used commercially for sugar beet, cereals, carrots, parsnips, onions, leeks, brasicas, field beans
and pumpkins. Some customers practise organic production but most are conventional growers
wishing to reduce herbicide inputs. Principle motivations are pressure from their customers
(multiple retailers), a shortage of effective herbicides and an opportunity to reduce chemical costs.
Users cite the advantages of vision guidance over traditional manual guidance as increased
precision, higher speed and reduced driver workload.
Farmer reaction to vision guidance has been good (Williams, 2001; Williams, 2002). One customer
is also using a guided toolbar, purchased primarily for inter-row cultivation, to apply other inputs
as precise bands along the row.
674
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
10
-4
-3
-2
-1
0
1
2
3
4
Lateral Error (cm)
No of Measurements
Figure 2.A typical distribution of lateral errors obtained in the spring of 2000 at a forward speed
of 6 km h-1.
Figure 3. Commercial 12 row sugar beet hoe using RoboCrop guidance.


---

Future developments
Up to now hoeing has been limited to one drill/transplanter width due to the difficulty of matching
bouts with sufficient accuracy. Automatic guidance has the potential to break that barrier, as it
would be possible to track multiple bouts from a single tractor using one camera per bout. Our
current work is exploring ways in which the information from multiple bouts can be best combined
to provide very high work rate systems. Reliability, automatic error recovery and ergonomic user
information are particular challenges in such a complex system. We will also be looking to apply
the same techniques to precision band spraying.
In many of the more widely spaced crops (e.g. greater that a 250 mm row spacing), the ability of
the equipment to accurately locate crop rows could be exploited to detect weeds on the basis that
any plant between rows is, by definition, a weed. This could form the basis of a robust method of
mapping weeds that avoids the challenging issues of distinguishing between species of plants on
the basis of colour or morphology. However, combined approaches may be possible as technology
develops.
Conclusions
•
A bandpass filter applied to scenes containing multiple crop rows provides a very robust sensor.
•
Kalman filter tracking improves both the accuracy and reliability of guidance especially under
conditions where crop rows are very indistinct.
•
Experimental trials and commercial experience have shown overall performance to be reliable
and to exceed that achieved by manual systems.
•
The technology is already contributing to sustainable agriculture systems through reduced
inputs.
Acknowledgements
We would like to thank the UK Department for Environment, Food and Rural Affairs and the
British Beet Research Organisation for funding this work and our colleagues who have contributed
to making it a success.
References
Anon. 2001. Camera-controlled hoeing. Profi International, Nov 2001.
Åstrand, B. and Baerveldt, A-J. 2002. An agricultural mobile robot with vision-based perception for
mechanical weed control. Autonomous Robots 13 21-35.
Bar-Shalom, Y., Fortmann, T. 1988. Tracking and Data Association. Academic Press, New York.
Blair, A.M., Jones, P.A., Ingle, R.H., Tillett, N.D. and Hague, T. In press. The integration of herbicides with
mechanical weeding for weed control in winter wheat. Journal of Agricultural Science.
Hague, T. and Tillett, N. D. 2001. A bandpass filter approach to crop row location and tracking. Mechatronics
11 (1) 1-12.
Home, M., Tillett, N. D., Hague, T. and Godwin, R.J. 2002. An experimental study of lateral positional accuracy
achieved during inter-row cultivation. 5th European Weed Research Society Workshop on Physical Weed
Control, Pisa, Italy, 11-13th March.
Olsen, H.J. 1995. Determination of row position in small-grain crops by analysis of video images. Computers
and Electronics in Agriculture 12 147-162.
Reid, J.F., and Searcy, S.W. 1986. Detecting crop rows using the Hough transform. American Society of
Agricultural Engineers, St Joseph, MI, USA, Paper No 86-3042.
Precision Agriculture
675


---

Slaughter, D.C., Chen, P. and Curley, D.G. 1997. Computer vision guidance for precision cultivation. American
Society of Agricultural Engineers, St Joseph, MI, USA, Paper No 97-1079.
Tillett, N.D., Hague, T. and Marchant, J.A. 1998. A robotic system for plant scale husbandry. Journal of
Agricultural Engineering Research, 69 169-178.
Tillett, N.D. and Hague, T. 1999. Computer vision based hoe guidance - an initial trial. Journal of Agricultural
Engineering Research 74 225-236.
Tillett, N.D. Hague, T. and Miles, S.J. 2002. Inter-Row vision guidance for mechanical weed control in sugar
beet. Computers and Electronics in Agriculture 33 163-177.
Williams, M. 2001. Make way for RoboCrop. The Grower, 9th August.
Williams, M. 2002. Auto-hoe is right on track. Crops, 7th September.
Wiltshire, J.J.J., Tillett, N.D. and Hague, T. In press. Evaluation of an automatic vision guided hoe for weed
control in sugar beet. Weed Research.
676
Precision Agriculture
