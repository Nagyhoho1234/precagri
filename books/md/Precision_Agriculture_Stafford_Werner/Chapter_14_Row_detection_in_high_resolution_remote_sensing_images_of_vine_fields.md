# Row detection in high resolution remote sensing images of vine fields

*Source: Precision Agriculture (Stafford & Werner), pages 82-89*

Row detection in high resolution remote sensing images of vine
fields
W. Bobillet1, J.P. Da Costa1,2, C. Germain1,2, O. Lavialle1,2 and G. Grenier1,2
1Equipe Signal et Image, LAP, CNRS, Gdr ISIS, Université Bordeaux 1, France
2ENITA de Bordeaux, BP201, 33175 Gradignan cedex, France
jp-dacosta@enitab.fr, grenier@enitab.fr
Abstract
Row detection is a necessary first step for the analysis of high resolution remote sensing images
of vine fields. This paper presents an image processing algorithm for automatic row detection
which implements an active contour model. The model consists of a network of lines whose
purpose is to adjust to the vine rows. After a rough initialization, the convergence algorithm
proceeds step by step by minimizing an energy criterion. The energy is composed of two parts: an
internal energy reflecting the internal geometric constraints undergone by the network, and an
external energy which represents the effect of the image on the network. The algorithm proves to
perform properly: the rows are precisely detected.
This approach is the basis for future developments which consist in drawing a vigor map from
measures made along the rows.
Keywords: remote sensing, image processing, vine, active contour model.
Introduction
Variability of soils is the basis for the delineation of French Appellation d’Origine Contrôlée
production areas. Hence, wine growers are very receptive to the concept of precision agriculture;
most think that precision viticulture technologies could be useful for both better vineyard
management and wine quality improvement.
Unfortunately, the adoption of precision viticulture technologies is more limited by the lack of
appropriate tools than by the wait-and-see attitude of wine growers. For instance, yield maps are
not useful for this purpose because yields are deliberately limited by means of pruning. Soil map
design using electro or magneto-resistivity methods is inappropriate as well, since it can be done
only before vine planting.
In this context, remote sensing imagery could be a great help in better understanding in-field
variability and in applying precision viticulture management. However, due to the small size of vine
fields (in France, the mean size is around 0.3 ha), very high resolution images must be used in order
to obtain accurate zone delineation.
Vine field high resolution images show regularly spaced parallel rows with inter-rows consisting
of either soil or grass. This particular spatial arrangement of the vine rows requires specific
methods of image processing. This paper presents a new tool for the reliable detection of vine rows
in remote sensing. In the following, we briefly describe the acquisition methods and the images
used in our study, present the algorithms used for automatic vine row retrieval and discuss the
possible developments of this work.
Precision Agriculture
81


---

Acquisition methods and images
Our study was carried out on very high resolution remote sensed images (with pixel resolution less
than 0.3 m) taken from a plane. We used color and multi-spectral images of several vineyards of
the Bordeaux area, taken during the 2002 growing season (April to August).
The method described applies to various kinds of images (e.g. color, multi-spectral or hyper-
spectral images). Indeed, row detection can be carried out on grey scale images obtained from a
single spectral band (for example, the green spectral band) or resulting from the combination of
two or more spectral bands (for example, G-R/G+R).
Images with roads, trees or buildings and showing more than one parcel (Figure 1a) require a pre-
processing segmentation stage which is not addressed in this paper. The images for study have a
single row direction and are composed of vine rows only (Figure 1b).
The row detection algorithm
Most computer vision methods for detection of crop rows are implemented in real-time systems
for automatic guidance of agricultural implements (e.g. Keicher & Seufert, 2000; Hague & Tillet,
2001). Images are taken by on board cameras and show only a small number of rows. For
computational reasons, segmentation of crop/weed pixels is usually avoided. Some authors apply
the Hough transform to recover linear structures (Marchant 1996; Keicher & Seufert, 2000).
Usually, the very high resolution of the considered images and the small number of rows lead to
sufficiently accurate results. When even lower computation time is required, extended Kalman filter
based tracking algorithms (Hague & Tillet, 2001) or linear regression approaches (Søgaard &
Olsen, 2003) are also implemented.
Contrary to the real-time context, computational time is not a critical issue for precise localization
of vine rows. On the other hand, row position and row angle estimations have to be very precise,
due to the image size and to the length of the rows. The specific arrangement of vine stocks
suggests the use of the Hough transform. However, previous attempts, not reported in this paper,
have shown that the Hough transform is not adapted to localize vine rows: the large number of
linear structures and the presence of undesirable alignments make reliable row detection difficult.
In order to retrieve vine rows with high accuracy, we have chosen an algorithm based on active
contour models (i.e. snakes). Snakes have already been used successfully in the agricultural
context, for instance, for the segmentation of weed leaves (Manh et al, 2001). We propose here to
82
Precision Agriculture
 
(a)  
 
(b) 
Figure 1. a: typical remote sensing image. b: small region within image a.


---

implement an active contour network which aims at fitting a line to each vine row through a global
convergence process.
Definition of an active contour model or snake
A snake is a geometric object whose features (orientation, position, shape...) can evolve over time.
The model presented by (Kass et al, 1988) consisted of a continuous curve whose length and shape
were variable. Rigid models composed of predefined shapes are more suited to our application.
Only their orientation and position can change.
The aim of a snake is to move within an image towards a stable state, while respecting a given set
of constraints. The stable state corresponds to the minimum of a pre-defined energy:
(1)
The internal energy, Eint, reflects the internal constraints that the snake undergoes. The external
energy, Eext, models the effect of the environment, i.e. the image, on the snake and enables its
attraction towards the desired state. Parameter µ∈[0,1] is a weighting parameter. Eint and Eext
formulations depend on the application.
The evolution of the snake is an iterative process. At each step, the snake features are updated by
an algorithm that guarantees the convergence to a stable final state. The snake stops moving when
the minimum of the energy is reached.
The choice of the model
In spite of their apparent regularity, vine field images may show some particularities which make
the row detection process difficult. Rough measurements of average row spacing and orientation
are not sufficient for a fine detection. Indeed, row spacing and orientation are only approximately
constant over the field. For instance, perspective distortion effects can explain a gradual variation
of row orientation across the image. The topography and the geometry of the field may also lead
vine growers to change row orientation deliberately in order to limit erosion or simply to save
space.
Our model is designed according to both ideal row properties and the particularities that may occur.
Rows can be considered as roughly parallel segments. Figure 1b shows that rows can be
interrupted (absence of a vine stock) or irregular (thick foliage). The most appropriate model is a
network of quasi-parallel segments.
The snake is composed of N+1 segments, the number of segments being the number of rows. Each
segment, denoted Si, goes from one side of the image to another and is completely defined by the
two parameters θι and Pi = (xi , yi) as showed in Figure 2a.
Precision Agriculture
83
ext
E
E
E
)
1(
int
µ
µ
−
+
=
 
(a) 
(b) 
Figure 2. a: pivot Pi and orientation . b: parameters of the segment network.


---

Each segment center Pi is the pivot around which the segment will rotate. During the evolution of
the snake, the positions of the pivots Pi move and the orientation of the segments change until the
energy of the snake reaches a minimum.
Note that vine rows are assumed to be linear: this may sometimes be wrong. For instance in Figure
1a, the right most rows are slightly bent. We will assume that deviation within a row does not
exceed the spacing between rows. In critical cases where rows are obviously non linear, another
model should be chosen.
Initialization of the snake
Initialization of the snake is an essential step. Indeed, convergence to an acceptable state depends
on good initialization. The segments have to be placed as close to the underlying vine rows as
possible. This supposes that we have good approximations of row orientation and spacing.
Row orientation and spacing are roughly constant within an image. Hence, the image power
spectrum density, which is the representation of the image energy in the spatial frequency domain,
should clearly show this regularity.
Figures 3a and 3b show a vine field image and its power spectrum. Apart from the light central spot,
the power spectrum shows two symmetric blobs with maximum energy around the center (#1) and
their harmonics (#2). The average orientation and spacing are given by the position of the first blob
pair (#1). The angular position of the pair corresponds to the global orientation of the image,
whereas the radial distance from the center is the inverse of the average spacing between vine rows.
Positioning the pivots
Before starting the iterative process, the rough orientation and spacing measured on the power
spectrum are used to position the segments. The pivots Pi are placed on the diagonal of the image
that intersects all the vine rows. Hereafter, the method consists in finding all the minima of the
luminance along the diagonal. These minima correspond to the intersections of the rows and the
diagonal. The main difficulty comes from the presence of holes in the foliage that can lead to the
absence of intersection with the diagonal. The algorithm for pivot positioning overcomes this
problem by using the rough spacing measurement done on the power spectrum (Bobillet, 2002).
Convergence of the snake
The iterative convergence algorithm is based on the minimization of the energy, E. It can be
summarized by the following steepest descent equation Vn+1=Vn– Γ.∇
→
E.
84
Precision Agriculture
 
 
(a) 
 
(b) 
 
1 
(c) 
2 
Figure 3.a:vine field image.b:power spectrum density of the vine field image.c:segment network
superimposed on the vine field image.


---

Vn= (θn , xn , yn)T is the vector of the snake parameters at step n. ∇
→
E is the gradient of E. The gain
matrix Γ controls the speed of convergence of the algorithm. The analytical calculation of the
gradient enables the formulation of intervals of convergence for the coefficients of Γ. Mathematical
derivations are provided in (Bobillet, 2002).
External and internal energy formulation
The external energy Eext models the attraction of the segments by the vine rows. It must be minimal
when the segments are as close as possible to the rows. The rows being characterized by a weak
luminance, this energy can be expressed as:
,
(2)
where s is a curvilinear coordinate along Si and Li is the length of Si.
Eext is the integral of the luminance along all the segments. σ is the grey level standard deviation
over the image. The coefficient 1/σ normalizes this energy by taking into account the image
contrast. Coefficients 1/Li allow us to assign the same weight to all the segments independently of
their lengths.
The internal energy Eint enables the control of the shape specificity of the snake. This shape is
adapted to the properties of the vine field which is composed of quasi-parallel rows with quasi-
regular spacing. Eint is composed of two parts Ex and Eθ. The role of Ex is to maintain the spacing
between segments as regular as possible. If xi denotes the coordinate of the intersection of the ith
segment and the diagonal, Ex is defined as:
(3)
The regularity of segment spacing is maximal when the energy is minimal, i.e. when all the ∆xi are
the same, as shown in figure 2b.
The energy Eθ takes into account the orientation differences between successive segments. It aims
at maintaining a constant angle between segments and then contributes to the regular increase (or
decrease) of the row orientation across the field:
(4)
Note that this formulation takes perspective distortions into account. Moreover, when no
perspective distortion occurs (i.e. no regular variation of row orientation) ∆θm is expected to be
zero. In this case, the use of Eθ leads to minimize all the orientation differences ∆θi and makes the
segments parallel, which is the expected behavior.
Finally, introducing the weighting coefficient α ∈ [0,1], Eint can be expressed as:
(5)
Precision Agriculture
85
( )
 
=
=
N
i
S
i
ext
i
ds
s
I
L
E
0
1
1
σ
(
)

−
=
∆
∆
−
∆
−
=
1
0
2
2
1
1
N
i
m
m
i
x
x
x
x
N
E
, where 
i
i
i
x
x
x
−
=
∆
+1
 and 
0
1
x
x
x
n
N
m
−
=
∆
. 
(
)

−
=
∆
−
∆
=
1
0
2
N
i
m
i
E
θ
θ
θ
, with 
0
1
1
and
mod
θ
θ
θ
π
θ
θ
θ
−
=
∆
−
=
∆
+
n
m
i
i
i
N
. 
θ
α
α
E
E
E
x
)
1(
int
−
+
=
. 


---

Results
The choice of the parameters α, µ and particularly of the matrix Γ is crucial since an inappropriate
set of coefficients can lead to snake instability. Using a set of coefficients within the bounds
proposed in (Bobillet, 2002), we exercised the algorithm on a wide set of images at various
resolutions. An example is provided in Figure 3. The algorithm appears to converge quickly. The
resulting network is very close to the vine rows and overcomes the influence of the holes in the
foliage. Indeed, experiments have been successful, except when initialization was deliberately not
properly chosen.
Discussion and prospects
To achieve the characterization of vine field images, the algorithm presented in this paper has to
be completed with both pre-processing and post-processing steps.
Original images can be composed of more than one parcel and the presence of roads, buildings or
trees is frequent. As a first step, the image must be split into different regions. Each region would
then correspond to a unique vine field.
The presence of grass between rows, meant to control vine water supply, may involve difficulties,
since foliage and grass have similar spectral responses.
Finally, the chosen active contour model does not take into account distortions or row deviation.
In order to deal with such complex situations, the contour model should be replaced by a spline
(Lavialle & al. 2001) or a broken line. Such an improvement would not change the overall detection
process.
Conclusions
The row detection algorithm is the basis for further developments in the definition of a vigor index.
This index, computed along the rows, may be used to draw a vigor map which would be a powerful
tool to split the field into differentiated management zones. Such maps could even be compared
to in-field measurements taken on soil or vine (e.g. yield, electro-resistivity, etc.).
Acknowledgements
We are grateful to the vine growers Château Palmer, Château Grand Baril, Château Luchey-Halde,
for their help and for providing field plots, and to the Laboratoire d’Ecophysiologie de la Vigne,
ENITA-INRA, especially to Olivier Schemmel, for ground measurements and image acquisitions.
This project is funded by the Centre Interprofessionnel des Vins de Bordeaux and the Conseil
Regional d’Aquitaine.
References
Bobillet W. 2002. Application of the active contour model to the detection of vine rows on high resolution
remote sensing images. Engineering school thesis, ENSEIRB, Bordeaux, France.
Hague T., Tillet N.D. 2001. A bandpass filter-based approach to crop row location and tracking. Mechatronics,
11 1-12.
Kass M., Witkin A., Terzopoulos D. 1988. Snakes: Active Contour Models. International Journal of Computer
Vision, n°4 321-331
Keicher R., Seufert H. 2000. Automatic guidance for agricultural vehicles in Europe. Computers and
Electronics in Agriculture, 25 169-194.
86
Precision Agriculture


---

Lavialle O., Molines X., Angella F., Baylou P. 2001. Active Contours Network to Straighten Distorted Text
Lines. In: proceedings of the IEEE International Conference on Image Processing 2001, 1 748-751.
Manh A.-G., Rabatel G., Assemat L., Aldon M.-J. 2001. Weed leaf image segmentation by deformable
templates. Journal of Agricultural Engineering Research, 80 (2) 139-146.
Marchant J.A. 1996. Tracking of row structure in three crops using image analysis. Computer and Electronics
in Agriculture, 15 161-179.
Søgaard H.T., Olsen H.J. 2003. Determination of crop rows by image analysis without segmentation.
Computers and Electronics in Agriculture, 38 141-158.
Precision Agriculture
87
