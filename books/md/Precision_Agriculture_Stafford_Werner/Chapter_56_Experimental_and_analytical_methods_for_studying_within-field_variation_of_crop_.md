# Experimental and analytical methods for studying within-field variation of crop responses to inputs

*Source: Precision Agriculture (Stafford & Werner), pages 342-347*

Experimental and analytical methods for studying within-field
variation of crop responses to inputs
R.M. Lark and H.C. Wheeler
Silsoe Research Institute, Wrest Park, Silsoe, Bedford, MK45 4HS, UK
murray.lark@bbsrc.ac.uk
Abstract
In this paper we propose and demonstrate an experimental and analytical method to determine local
response functions at within-field scale. It is seen in the case study that, in most of the
experimental crops, the null hypothesis of a uniform within-field nitrogen response function may
be rejected. The variability of the economic optimum nitrogen rate is quite substantial. The results
suggest that most of the benefits from applying locally optimal nitrogen rates arise from reducing
the amount of nitrogen applied in the least responsive parts of the field. Analysis of multitemporal
experiments shows that over most of the field the optimum nitrogen rate varies with seasonal
conditions. This indicates that we are unlikely to achieve much benefit from spatially variable
nitrogen management without the use of season-specific in-formation on the crop.
Keywords: nitrogen, response functions, experimental design.
Introduction
If the optimum rate of an input varies significantly at within-field scales then there may be
economic and environmental benefits from spatially varying the rate of application, and
environmental benefits may follow if the rate of application is more closely matched to crop
requirements. This is the precision agriculture concept. It has attracted a good deal of interest, but
still lacks systematic experimental validation across a range of conditions. The variation of crop
yields and soil conditions at within-field scales suggests, but does not logically entail, that optimum
rates of inputs vary spatially at these scales in a manageable way. Conventional management,
uniform at field scale, is a risk averse strategy for producers (McBratney and Whelan, 1999) and
sound experimental evidence is essential before it can be abandoned.
To obtain experimental evidence about the spatially variable response of crops to an input raises
the challenge of how to obtain estimates of the response function which are both sufficiently
localized and sufficiently precise. We outline a method for estimating local nitrogen response
functions using variable rate technology and yield mapping. The technology allows us to conduct
experiments at within-field scale, but the data analysis is not straightforward. The results of such
an experiment are presented, and the implications for precision agriculture are discussed.
Method
Nitrogen is applied variably to an experimental field in accordance with a treatment map so that
the applied rate is known at any location. The rate must vary at a sufficiently fine scale so that local
variation in the response of the crop can be detected. The treatment map may be based on an
underlying randomized block design, or a systematic design (Pringle et al, 1999).
Yield monitor data are used. The monitor yield, Y , at a particular location may be expressed as a
function of distance traveled by the combine from some arbitrary origin on its continuous path
about the field, x. It is assumed in naive treatment of yield monitoring data that Y(x) = y(x), the true
yield at this location. Lark et al. (1997) explain why this is wrong. In summary, the processes which
Precision Agriculture
341


---

take place within the combine mean that the transition time from cutter bar to sensor will vary
among individual grains. The effect is to smooth the yield variations on the ground in their
representation on the map. We can make progress if this smoothing effect is assumed to be a
convolution operation (Bracewell, 1986) with an impulse response function i(x). Then
Y (x) = (i * y)(x), 
(1)
where * denotes the convolution operation. It is unlikely that the combine harvester is a strictly
linear and shift-invariant system, as required for the convolution assumption, but Lark et al. (1997)
showed that this model gave a good description of the variation in yield monitor data over a typical
range of yield values in a cereal crop driving at more or less uniform speed under normal operating
conditions. Significant changes in speed or direction or local variations in relief might introduce
non-linearities into the behaviour of the system. Here we obtained the function i(x) from
measurements on a working combine harvester using methods described by Lark et al. (1997).
We know the applied rate of an input at any location in the field so we can express it as a function
of x, n(x). A linear relationship (more generally an affine relationship) between the input rate and
crop yield would be invariant under the convolution operation, and the parameters of this
relationship could be estimated from the monitor yield and the convolved input rates. This linearity
is implausible, but a biologically appropriate transformation of n(x) to a scale which can be linearly
related to the yield response could be conducted before the convolution. We used the exponential
response function, widely used for modelling the response of a crop to nitrogen (Bullen and
Lessels, 1957).
y = a + bRn, 
(2)
where n is the applied rate of nitrogen. Under this model the transformation of n to Rn will linearize
the relationship to yield. Note that a linear term in nitrogen, , is often added to Equation (2) for
cereals to allow the yield to be diminished when applied nitrogen is excessive (George, 1984). We
found no evidence in our experiments that it was necessary, but since it is a linear term it adds no
complication to the analytical method presented here. The problem is to identify an appropriate
value of R before the convolution is applied. In practice the value of R for plot trials (in models
with an additional linear term) is commonly fixed at 0.99 (George, 1984). We obtained a value of
R fixed for any one experimental crop by computing the convolution (Rn)’ ≡ (i*Rn) for values of
R in the range 0.900-0.999 and finding the value of R for which the correlation between (Rn)’(x)
and the monitor yield Y(x) over the field as a whole was strongest. This requires the assumption
that spatial variation in the nitrogen response can be adequately described by variation of the
parameters a and b, which may be estimated from the monitor yields and convolved transformed
input rates.
The procedure above will generate a spatially dense set of yield monitor data, Y(x), and
corresponding convolved transformed values of the experimentally controlled input (Rn)’(x). A local
response function is estimated for the vicinity of location k from the data within a local window on
yield and the convolved transformed input, using the m nearest neighbouring points to k. The
location k may be a node of a regular grid over the field. The parameters are fitted by a maximum
likelihood procedure in which the spatial correlation of the errors is modelled, the model
parameters being estimated along with those of the response function (Cook and Pocock, 1983).
Having estimated the parameters of a local response function, the local economic optimum rate of
the input may be determined. We may extend this procedure to model the responses of a crop in the
same field in two or more seasons. Two models may be fitted, one in which the local response curves
are parallel (so the local optimum rate is the same in all seasons) and one in which the optimum rate
is season-specific. The Akaike information criterion is computed to select between these models.
342
Precision Agriculture


---

Case study
The method outlined above was applied in trials on three fields over two successive seasons
(1999/2000 and 2000/2001) at Silsoe Research Institute, U.K. Due to constraints of space we
cannot present all the results here. Instead we present for illustrative purposes the single-season
analysis for one of these fields (Field 1) in the second season and the two-season analysis on a
second field (Field 2). We refer in places to the results obtained in all six crops (three fields, two
seasons). The same basic experimental design was followed in all seasons. The field was divided
into plots (15m × 12m) which were grouped locally into blocks of five. Five nitrogen rates
(including zero) were then allocated at random among the plots within each block.
The parameters of the overall response function for each field were fitted by weighted least squares
using a covariance structure estimated from the residuals of an initial ordinary least squares fit. At
the prices of wheat and costs of fertilizer in the UK in 2001 the economic optimum rate for Field
1 in the second season, according to this response function, was 150 kg ha-1 .
The key question which this experiment is designed to address is whether the nitrogen response
function is spatially uniform. Local response functions were estimated at the nodes of a grid across
the field using the nearest 90 data (on average within 34 m). This neighbourhood was defined to
allow local response functions to be estimated with reasonable precision. The null hypothesis is that
the variation seen in these local response functions simply arises from random error about the
overall response function. This overall response function, and the model of the covariance structure
of its error referred to above, was used to simulate a set of yields under the null hypothesis. The
same local fitting procedure applied to the real data was then used to estimate local parameters of
the response function at the same grid points. The variability of the shape parameter, b, over all grid
nodes for the simulated data was then described by its standard deviation. This procedure was
repeated many times to generate a bootstrap estimate of the distribution of the standard deviation
of the b parameter under the null hypothesis. The standard deviation of the local b parameters
estimated from the real data was then compared with this distribution. Out of the six crops studied
in this project the null hypothesis of a uniform underlying response function was rejected in five
cases (with p << 0.05). Figure 1 shows the bootstrapped distribution of the standard deviation of
b for Field 1 in season 2, under the null hypothesis, and the observed value.
Precision Agriculture
343
0 
5 
10 
15 
20 
25 
Frequency
    0.3
    0.4
    0.5
    0.6
    0.7
Sb
Figure 1.Bootstrapped estimate of the distribution of the standard deviation of the b parameter
(Field 1, season 2) under a null hypothesis of uniform nitrogen response (histogram). The 
indicates the standard deviation of the experimental values of b.


---

Figure 2 shows the local optimum nitrogen rates obtained from the local estimates of b for Field
1 in the second season. These assume costs of fertilizer and prices of wheat which applied in
England in the 2000/2001 cropping season. Note that the optimum rate varies from less than 50
kg ha-1 to over 200 kg ha-1 . Variation on this scale could be of considerable practical significance.
It is possible to explore the implications of variable and uniform management, using the local
nitrogen response functions. In Field 1 in season 2, for example, the economic benefit of variable
rather than (optimum) uniform application was only about €4.5 ha-1 , but this was with a reduction
of nearly 30 kg ha-1 in applied nitrogen. Over all the experimental fields economic benefits were
up to €14 ha-1 with a reduction of 40 kg ha-1 in applied nitrogen, but larger benefits (up to 
€43 ha-1) were obtained relative to advisory N rates. Benefits in all fields over both seasons came
primarily from reducing the rate of nitrogen applied on the less responsive parts of the field
(relative to the overall optimum). Benefits from increasing the nitrogen rate, relative to the overall
optimum, where the crop is most responsive were relatively small.
In Figure 3 are shown the results of fitting joint response models for the experimental results of
both seasons’ experiments on Field 2. Although some common features can be seen, there are
differences between the maps of optimum rates for the two seasons as indicated by the model which
allows a season-specific shape parameter b. This more complex model is favoured across some
65% of the field according to the Akaike information criterion. The implication of this is that, in
general, the optimum rate of the input at any location can be strongly influenced by seasonal
conditions. This finding, repeated at the other fields, is of some practical significance since it
implies that season-specific information on crop development will be essential for the spatially
variable management of nitrogen fertilizer within fields.
Conclusions
This paper is essentially methodological. Its concern primarily is to present a solution to the
difficult problem of quantifying the spatial variability of response to inputs at within field scales.
The key conclusions are as follows. First, it is possible to demonstrate significant spatial
variability in the nitrogen response of cereals at within-field scales. Second, the potential
344
Precision Agriculture
kg/ha
   0  - 0
   0  - 50
   50  - 100
   100  - 150
   150  - 225
0 m
50 m
100 m
Figure 2. Optimum local rates of nitrogen across Field 1 in season 2.


---

economic benefits of variable application per se do not appear to be very large, although there are
reductions in nitrogen use which may be environmentally advantageous. It should be noted that
these experimental results were for two atypical seasons (larger total rainfall and smaller potential
evapotranspiration than average) so caution should be exercised when considering the wider
economic implications, these really require further investigation, and the method presented here
would facilitate this. It may be of more general significance that, in all fields, most gains from
spatially variable application of N relative to uniform application of the field optimum, came from
reducing nitrogen rates on the less responsive parts of the field rather than from increasing rates
where the crop was more responsive. This could be because the less responsive areas were subject
to some limiting factor that prevents the crop from using additional applied nitrogen (e.g. poor soil
drainage). It is also likely that this variation reflects in part the inherent variation in nitrogen supply
from soil sources. There are benefits from reducing nitrogen application rates in those parts of the
field where the soil is able to supply a large proportion of the crop’s requirement. Third, it is clear
that seasonal variations in the nitrogen response are considerable. Uncertainty about seasonal
conditions may prove to be the major limitation on the development of precision agriculture. It is
important to identify useful sources of season-specific information (such as remotely sensed
measurements of the developing crop canopy) which might be combined with information on
stable variable factors.
Precision Agriculture
345
 
kg/ha
   0  to  0
   0  to  50
   50  to  100
   100  to  150
   150  to  250
0 m
50 m
100 m
Figure 3.Optimum local rates of nitrogen across Field 2 according to (top) a model with season-
specific shape parameters (2000 harvest left, 2001 harvest right) or (bottom left) a common
shape parameter for both seasons.The map at the bottom right shows where the first model
(grey) or the second (black) was preferred by the Akaike Information Criterion.


---

Acknowledgements
This research was funded by the Biotechnology and Biological Sciences Research Council
AgriFood committee, grant reference 204/11563. Dr Elizabeth Stockdale of Rothamsted
Experimental Station gave advice on the nitrogen rates used in the trials. We are grateful to to
Robert Hale, Steve Watson, Andy Lane and David Baker for their assistance in the field.
References
Bracewell, R.N. 1986. The Fourier transform and its applications. 2nd Edition. McGraw-Hill, New York.
Bullen, E.R. and Lessels, W.J. 1957. The effect of nitrogen on cereal yields. Journal of Agricultural Science
49 319-328.
Cook, D.G. and Pocock, S.J. 1983, Multiple regression in geographical mortality studies with allowance for
spatially correlated errors. Biometrics 39 361-371.
George, B.J. 1984. Design and interpretation of nitrogen response experiments. In: The nitrogen requirement
of cereals, HMSO, London. pp 133-149
Lark, R.M., Bolam, H.C. and Stafford, J.V. 1997. Limits to the spatial resolution of yield mapping systems for
combinable crops. Journal of Agricultural Engineering Research 66 183-193.
McBratney, A.B. and Whelan, B.M. 1999. The null hypothesis of precision agriculture. In: Stafford, J.V. (ed)
Precision Agriculture ‘99, Proceedings of the 2nd European Conference on Precision Agriculture, Odense,
Denmark Sheffield Academic Press, Sheffield, England. pp 947-958.
Pringle, M.J., McBratney, A.B. and Cook, S.E. 1999. Some methods of assessing yield response to a varied
input. In: Stafford, J.V. (ed). Precision Agriculture ‘99, Proceedings of the 2nd European Conference on
Precision Agriculture, Odense, Denmark Sheffield Academic Press, Sheffield, England. pp 309-318.
346
Precision Agriculture
