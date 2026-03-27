# a b c

*Source: Precision Agriculture (Stafford & Werner), pages 144-149*

These curves are only defined by three 2D-points, combined with Bernstein 2-order polynomial
coefficients (Figure 3). The coordinates of each point M(t) of a Bézier curve can be computed using
t ∈[0, 1] and 3 control points P1, P2 and P3 by:
M(t) 
= (1 - t)2 P1 + 2 t(1 - t) P2 + t2 P3
(1)
Notice that the tangent at M(t) can be recovered considering the two points:
M1(t) = (1 - t) P1 + t P2
(2)
M2(t) = (1 - t) P2 + t P3,
(3)
with:
M(t) 
= (1 - t) M1(t) + t M2(t)
(4)
Because such Bézier curves cannot fit every shape, we first have to split the extracted boundaries
into several segments showing a smooth curvature and a constant curvature sign. To do so, the
discrete contour is first smoothed using a Chen filter. Then the absolute angle value and its first
and second derivative are computed at each point. With this set of information, we search for
inflexion points and high curvature points, because 2nd degree Bézier curves can not correctly fit
this singularities. Constant curvature segments (straight lines and circular arcs) are also detected.
This information will define start and end points of curves (Figure 4-c).
Precision Agriculture
143
Figure 3. Bézier curve definition.
a 
b 
c 
Figure 4. Boundary extraction and identification. a: selected regions, b:boundary segments, 
c: Bézier curves (light grey: end-start point / dark grey: middle point).


---

A geometrical identification has been preferred to iterative mean square error minimisation
methods for processing time reasons. Two of the control points (P1 and P3) are on the curve (start
and end). To compute P2, we look for the point M on the curve which is the farthest from the
segment [P1 P3]. This point nearly corresponds to the parameter value t=0.5. The point P2 is then
computed by: P2 = 2*[D M], where D = 0.5*[P1 P3] (see illustration in Figure 5). A final
adjustment is made based on the resulting identification error observed on two significant points
(t=0.25 and t=0.75).
To assess the identification accuracy, the mean square error between the discrete boundary to
identify and its Bézier representation is calculated. Wrong identifications are rejected.
Bézier curve pairing
This step allows the determination of the boundary segments that are close enough to be gathered
in a unique Bézier curve. This is done to reduce the effect of contour detection artefacts, and to
recover continuous boundaries that have been disconnected by other small objects. Possible pairs
are selected with respect to their proximity, length and curvature. Mean square error of their
previous identification is also taken into account.
Start and end points of the combined curve are provided by the farthest points of the two initial
curves. The middle point is obtained by computing the intersection of the start and end points
tangents. As in the previous case, a final adjustment is made based on the observed error on some
significant points of the global curve. Finally, the percentage of coverage of the generated curve
by the initial ones is checked, as well as the mean square error between them (Figure 6).
144
Precision Agriculture
Figure 5. Bézier identification method.
 
 
 
 
Figure 6. Examples of Bézier curves pairing (Light grey: normal or initial curves / dark grey: paired
curve).
 


---

Model hypothesis generation
Models are defined as a set of 2nd degree Bézier curves to represent the contours of the leaf shapes.
In the present study, models includes only two curves (oblong leaf). Tolerance values are associated
with control points to permit some adaptability according to the diversity of leaf shapes. Control
points variations are not independent. We consider for our model the following types of variation:
i) position, ii) orientation, iii) scale, iv) bending. The bending is managed through a virtual leaf vein
curve, with two degrees of freedom. We also define the list of all the angles between two
consecutive curves in the model with their associated tolerance interval.
Matching a unique boundary with a model curve leads to an infinite number of solutions (in terms
of scale and position). Thus, we used two close boundaries (linked or not) to start the model
matching process and generate primary model hypotheses. A hypothesis needs some checks to be
generated and considered as valuable. At first, to verify if a matching could be performed between
two initial curves (a and b) and an existing model, the angle α formed by a and b is compared with
possible angles in models. At this stage, position and orientation of the model are fixed. Then the
matching of a and b with the curves belonging to the model angle found is verified. This
verification is done by searching the best model scale and deformation, i.e. the ones which
minimise the associated mean square error between the initial curves and the model. This search
is made by applying alternatively stepwise variations on both parameters.
This step is repeated for every boundary pair candidates, leading to a set of primary generated
hypotheses.
Notice that to generate our hypotheses, we use close boundaries (a and b) that are not necessary
linked. Therefore, we can detect a leaf tip that does not appear in the image. So we are able to
generate a hypothesis for a leaf that is overlapped by another one.
After the hypothesis generation step, a reinforcement stage is carried out, in order to improve the
fitting of correct hypotheses. It operates by searching the possible correlation between an existing
model hypothesis and additional boundaries. These new boundaries are considered according to
their distance to the current model shape. As previously, iterative variations of scale and
deformation parameters are applied, in order to minimize the total square error for all the involved
boundaries. This reinforcement step allows hypotheses to be readjusted (scale, orientation,
bending). Different new hypotheses can also be generated from the same one, depending on the
additional contours considered. Notice that a boundary can be attached to several hypotheses.
Therefore, a score is attached to each boundary for further use. This score is inversely proportional
to the number of attached hypotheses.
This step is repeated until there is no more hypothesis modifications.
Voting process
The objective of this step is to select the best hypotheses from above. For this purpose, a score is
computed for each hypothesis, as the sum of the score of all attached boundaries (see above). Other
criteria can be added, such as the rate of perimeter covered by boundaries, the matching quality, etc.
A sorted list of hypotheses is then established using this score. Finally, the sorted list is scanned
starting from the best score: the current hypothesis is retained, and other hypotheses sharing the
same boundaries are removed from the list.
Materials
Colour images of weed scenes were collected from experimental plots at the Institut National de
la Recherche Agronomique (INRA), in Dijon (France). In this paper, only one weed species, green
foxtail (Setaria viridis) was studied, with a leaf stage of 4 or less. A digital camera with flash,
Precision Agriculture
145


---

associated with a scrim, has been used to limit light contrasts. The image resolution is about 125
µm/pixel. Tests have been made on 10 different images, i.e. about 50 plants. The algorithms have
been implemented in C++ language.
Results
The results presented in this paper do not include the reinforcement stage and the voting process,
which are still under development. For the 10 images tested, about 60% of the leaf tips have been
correctly associated to primary model hypotheses (see “Model matching initialisation”). Cases of
overlapped leaf detection have also been observed.
An example is given in Figures 8 and 9. Figure 8 shows the selected pairs of boundaries and Figure
9 the primary hypotheses associated to these pairs of boundaries, before the reinforcement stage.
The next reinforcement stage should improve hypotheses accuracy and give a better fitting.
Currently, some problems are linked to missing or misplaced boundaries due to the inaccuracy of
the contour extraction step. Thus, we still need more robust segmentation and extraction methods
to improve our result.
Discussion and perspective
We are currently working on the reinforcement stage and the voting process, as well as on the
reliability of the contour extraction (checking of the image gradient under each detected contour
and smoothing). This should allow us to build stronger hypotheses and test the robustness of the
method on various images. In addition, iterations of the complete method with less and less strict
parameters will be implemented, each step bringing new strong boundaries and then new
hypothesis reinforcements.
Finally, the best model hypotheses will be used to initialise deformable templates in an iterative
adjustment process, as described by Manh et al (2001). This last step will provide a conclusive
146
Precision Agriculture
Figure 8. Strong boundaries attached to a hypothesis.
 
 
 


---

confirmation of the hypotheses, and segmentation accuracy compliant with further pattern
recognition (e.g. species discrimination).
References
Fiorio, C. and Gustedt J., 1999. Two linear time Union-Find strategies for image processing, Theoretical
Computer Science 154(1996) 165-181.
Manh A.-G., Rabatel G., Assemat L. and Aldon M.-J., 2001. Weed leaf image segmentation by deformable
templates. Journal of Agricultural Engineering Research 80 (2) 139-146.
Woebbecke D., Meyer G., Von Bargen K. and Mortensen D., 1992. Plant species identification, size, and
enumeration using machine vision techniques on near-binary images, SPIE Optics in Agriculture and
Forestry 1836 208-219.
Zwiggelaar R., 1998. A review of spectral properties of plants and their potential use for crop/weed
discrimination in row-crops. Crop Protection 17 189-206.
Precision Agriculture
147
Figure 9. Model hypothesis representation.
 
