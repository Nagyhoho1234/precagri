# Weed leaf recognition in complex natural scenes by model-guided edge pairing

*Source: Precision Agriculture (Stafford & Werner), pages 142-143*

Weed leaf recognition in complex natural scenes by model-
guided edge pairing
Benoit De Mezzo1, Gilles Rabatel1 and Christophe Fiorio2
1Cemagref, TEMO, 361, rue J.F. Breton - BP 5095 - 34033 Montpellier Cedex 1, France
2LIRMM, 161, rue Ada - 34392 Montpellier Cedex 5, France
Benoit.demezzo@cemagref.fr
Abstract
New weeding strategies for pesticide reduction rely on the spatial distribution and characterisation
of weed populations. For this purpose, weed identification can be done by machine vision applied
in the field. Due to the scene complexity, a priori knowledge on the searched shape is valuable to
enhance the image segmentation process. We propose here an approach based on a primary analysis
of object boundary pieces in the image. This analysis relies on shape modelling, and leads to the
generation of hypotheses about actual leaves in the scene. Initial results are presented, and further
developments are proposed.
Keywords: Leaf recognition, Bézier curve, deformable template, shape models.
Introduction
In order to improve weeding strategies for pesticide reduction, the characterisation of weed
populations (spatial distribution, species, growth stage, etc.) is of primary importance. Therefore,
many research studies have focused on weed population characterisation by machine vision
(Woebbecke et al, 1992 ; Zwiggelaar, 1998). However, difficulties remain due to outdoor scene
complexity and biological variability of plants. Introducing a priori knowledge on the searched
shape can enhance the image segmentation process. In Manh et al (2001), a method was developed
that searched for leaf tips and then tried to adapt deformable templates to isolate weed leaves.
Templates were fitted to leaves in the image using evolution forces based on image colour data.
This method has shown its ability to recover partially occluded leaves. However, some problems
occurred in template fitting when the initial position was very far from the desired one: the
template initialisation on leaf tips did not use all the available information, such as object
boundaries.
We propose a shape-guided approach based on a primary analysis of object boundary pieces in the
image. Its objective is to generate primary hypotheses about the leaves present in the scene, in order
to initialise flexible templates more efficiently. The analysis is helped by a priori knowledge
introduced as shape models. Several models can be defined to match various species.
The general process is illustrated in Figure 1.
i ) As a first step, reliable discrete pieces of contours (or ‘strong boundaries’) are extracted by low-
level image analysis. Then, these boundaries are encoded, using Bézier curve identification, in
order to facilitate further analysis.
ii) Next, a matching process is applied to these strong boundaries, which looks for model
hypothesis assignments. It includes a reinforcement stage, which searches the possible
correlation with other strong boundaries and previously built hypotheses, as well as a final
voting process to select the best hypotheses.
iii) Finally, remaining hypotheses are used to initialise deformable templates, as described by Manh
et al (2001). This last step will provide a conclusive confirmation of the hypotheses and of the
segmentation accuracy.
Precision Agriculture
141


---

This paper describes the first developments of this method applied to the particular case of mono-
cotyledon leaves (oblong and symmetric). It covers the first step described above and a part of the
second one.
Methodology
Image segmentation and strong boundaries extraction
A segmentation method based on the Union-Find algorithm developed by Fiorio et al (1999), is
used to extract boundary information. An example of Union-find processing is illustrated in Figure
2. It results in a set of homogeneous colour regions.
Then a selection of plant regions based on colour statistics (RGB average and covariance of the
plant class) is performed. This method gives a more reliable segmentation than a classification at
the pixel level. It also directly outputs region boundary information. Only pieces of boundary that
correspond to frontiers between adjacent plant and non-plant regions and have a minimal length
are retained, and stored individually (Figure 4-b).
Bézier identification
After this extraction step, a Bézier identification method is applied to the selected contours (the
Bézier representation is also used for shape models).
Bézier curves of 2nd degree were used because they have convenient geometrical and mathematical
properties and can be adapted to the searched shapes. These curves allow simplifications when
matching them each other, compared with straight lines and arc coding.
142
Precision Agriculture
Figure 1. Recognition sequence.
 
Figure 2. Segmentation example with Union-Find / Scanline method (left: initial picture / right:
segmented picture).
