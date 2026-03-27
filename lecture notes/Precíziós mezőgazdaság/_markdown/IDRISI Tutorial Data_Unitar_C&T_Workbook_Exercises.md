# Exercises

> Source: `IDRISI Tutorial Data\Unitar\C&T\Workbook\Exercises.pdf`

---

<!-- Page 1 -->
EXERCISES 
 
In these exercises we will explore some of the ways in which environmental 
change can be analyzed. Explanations of the techniques that are used can be 
found in the review paper at the beginning of the workbook. Please keep in 
mind that many of these analytical techniques are experimental. In addition, 
it should be recognized that while there are certain tools that one uses in the 
analysis of change, there are no standard procedures for applying those tools. 
Each case represents a special problem that must be approached from a fresh 
perspective. As a result, some of the exercises in this workbook do not 
contain a series of steps that lead to tidy, definitive results. To understand 
and interpret the results of such powerful analytical tools is a major 
intellectual challenge in the application of GIS to resource issues. 
Nine different change analysis and time series techniques are outlined in the 
exercises that follow. The first six deal with pairs of images, including 
quantitative data such as a vegetation index, and qualitative data such as 
classified images. The last three examine comparisons between and among 
sets of images. These include change vector analysis, the simple technique of 
time profiling, and the more complex Principal Components Analysis. 
Different data sets and geographic scales will be used to illustrate these 
techniques. The datasets include NDVI (Normalized Difference Vegetation 
Index) data for Africa and the entire globe at a continental scale, as well as 
high resolution satellite imagery for areas of Mauritania and Morocco. 


<!-- Page 2 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             2 
PAIRWISE COMPARISONS: QUANTITATIVE 
DATA 
 
Exercise 1: SIMPLE DIFFERENCING 
The first exercise explores differences in the quantitative distribution of 
vegetation over the continent of Africa for the same month over two 
different years. The first image is a normalized difference vegetation index 
(NDVI) image derived from NOAA (United States National Oceanic and 
Atmospheric Administration) AVHRR (Advanced Very High Resolution 
Radiometer) satellite imagery for the month of December 1987 (called 
AFDEC87). The second is a corresponding image for December 1988 (called 
AFDEC88). Has any significant change in vegetation occurred between the 
two years? If so, what areas are affected? 
NDVI is a quantitative measure that correlates highly with the quantity of 
living vegetative matter in any region (see Justice, 1986). The index is 
derived quite simply using the red and near infrared wavelength bands of 
AVHRR (or any other source) data. In green vegetation, the presence of 
chlorophyll causes strong absorption of red wavelengths while leaf structure 
will tend to cause high reflectance of near infrared wavelengths. As a result, 
areas with a dense and vigorous vegetative canopy will tend to show a strong 
contrast in the reflectances in these two regions. The index is calculated as 
follows: 
 
NDVI = (Infrared - Red) / (Infrared + Red) 
 
This operation is available directly in the OVERLAY and VEGINDEX 
modules of IDRISI and can be duplicated on most systems using the simple 
math operators provided. In our case, however, these images were processed 
directly by NOAA and rescaled to a byte integer range (i.e., the images 
measure NDVI directly with a range of values between 0-255). 
a) 
First, under the File menu, choose Data Paths to check that the folder 
holding 
the 
data 
for 
this 
exercise 
(e.g., 
c:\UNITAR\C&T\DATA\AFRICA) is listed as either the main working 
folder or a resource folder. Also open the User Preferences dialog from 


<!-- Page 3 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             3 
the File menu and click on the Revert to Defaults button, then click 
OK. 
b) 
Next, display the AFDEC87 and AFDEC88 images.  
 
To display AFDEC87, under the Display menu, choose DISPLAY 
LAUNCHER. Choose to display a raster layer, then either click on the 
browse button at the right side of the file input box or double-click in 
the input box to bring up the pick list. Double-click on AFDEC87. 
Choose the palette named NDVI and click on the autoscale option. 
Press OK. 
 
AFDEC87 will then be displayed. A dialogue box called Composer will 
also appear on the screen. Composer allows you to interact with the 
displayed image -- we'll see more about this later. 
 
Follow the same procedure to bring up AFDEC88 with the same 
palette. Use your mouse to drag the new display window to the right 
such that you can see both images at the same time.  
In these images, low NDVI values are shown in brown colors while high 
NDVI values are shown in dark green. 
1. 
What are the main differences you can identify through visual 
comparison? 
c) 
We will now create a simple difference image to compare the two dates 
by subtracting the 87 image from the 88 image. There are several ways 
to accomplish this in Idrisi. We will use the Image Calculator. This 
facility allows us to use entire images as arguments in mathematical 
equations. Operations are performed between corresponding pixels of 
the input images to produce an output image. (Image Calculator 
actually makes calls to other modules such as OVERLAY, SCALAR 
and TRANSFORM. You will see these in the status bar as Image 
Calculator evaluates expressions.) 
 
Open Image Calculator from the Analysis/Mathematical Operators 
menu, or from its toolbar icon. Enter the output file name DIFF88-87 in 
the first input box. Click the cursor into the expression to process input 
box and click the Insert Image button, then choose the first image, 
AFDEC88 from the pick list. Click on the subtraction button, then use 
Insert Image to choose AFDEC87 (Figure 13). Choose the Process 
Expression button. When the calculation is completed, the output image 
will automatically be displayed. 


<!-- Page 4 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             4 
 
While the image is on the screen, you may press the Add Layer button 
in the Composer dialogue box, then enter the vector file name 
COUNTRY with the uniform white symbol file to overlay the country 
boundaries.  
 
The legend provides information about the correspondence between 
image colors and data values. We can also query the data values at 
particular points using cursor inquiry mode. To do so, click on the 
cursor inquiry icon on the tool bar (the one that looks like a question 
mark) then click anywhere in the image. The value at the cursor 
location is displayed. To turn cursor query off, click the icon again. Feel 
free to use this tool in any input or output images we work with. 
 
 
 
 
 
 
 
 
 
 
AFDEC88 
- 
AFDEC87 
 
=  
DIFF88-87 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
Figure 13 
 
2. 
The positive value areas on this image are those in which we have 
a stronger NDVI in 1988 than in 1987 while the negative value 
areas are those in which the NDVI is lower. For the sake of 
discussion, we will call these areas positive and negative change. 
What areas have strong positive change? What areas have strong 
negative change?  
d) 
You may find it helpful in the visual analysis to isolate the positive and 
negative change areas. To do this make sure DIFF88-87 is in focus (by 
clicking anywhere in it), click Layer Properties on Composer. The 
contrast/brightness settings allow you to interactively control the 
saturation points of the display. To highlight the negative change areas 
in the image, set the display maximum endpoint to 0. This causes all 
pixels that have the value 0 or higher to be displayed in the highest 
palette color -- green in this case. After examining the image, choose 
the Revert button, then set the display minimum to 0. This causes all 
the pixels with values less than or equal to 0 to be displayed with the 
lowest palette color -- black in this case. The actual data values have 
not been altered at all. Feel free at any point in these exercises to use 
the saturation values settings to further explore any image. 


<!-- Page 5 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             5 
What we have created here is a simple difference image. However, whenever 
we work with a difference image there is the problem of distinguishing true 
change from random variation. This is usually done through a process called 
thresholding and is explored in the next part of the exercise. 
 


<!-- Page 6 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             6 
Exercise 2: THRESHOLDING 
With thresholding we try to establish upper and lower limits to normal 
variation beyond which we consider true change to have occurred. To 
establish the threshold limits to normal variation, a histogram is usually 
required. 
a) 
To display a histogram of the difference image, choose HISTO, under 
the Display menu. Give DIFF88-87 as the input image, a class width of 
1, new min and max values of -120 and 120 and the graphic histogram 
option.   
1. 
What are the mean and standard deviation values? 
 
If you are unfamiliar with the concept of a standard deviation it would 
probably be wise to consult an introductory statistics text. Briefly, the 
standard deviation is a measure of the degree of variation in a data set that 
can be used whenever the histogram follows a normal distribution. A normal 
distribution has a bell-shaped curve with a single central peak and 
symmetrical tails that fall off in a convex fashion to either side.  
If the data truly are normal then the standard deviation (often abbreviated 
with the Greek letter sigma -- σ) measures the characteristic dispersion of 
values away from the mean and can be used to evaluate the probability that 
certain differences from the mean would be expected. For example, 
approximately 95% of all values would be expected to fall within plus or 
minus 2 σ from the mean while almost 99% would be expected to fall within 
plus or minus 3 σ. Data values that are more than 3 σ from the mean are very 
unusual (Figure 14). 
 
Mean
Normal
Unusually Low
Unusually High
Figure 14


<!-- Page 7 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             7 
The mean and standard deviation can thus be used to isolate unusual 
changes. However, in our case the distribution is only somewhat normal in 
character. Despite this, we will go ahead with this procedure.  
To create our thresholds we will take the mean and subtract three times the 
standard deviation to get the lower threshold. We will then add three times 
the standard deviation to the mean to get the upper threshold. This should 
isolate the most unusual values that we can call significant change.  
    Lower Threshold = Mean - 3 σ = -44.5650 
    Upper Threshold = Mean + 3 σ = 41.3256 
b) 
To create the thresholded image we will use RECLASS, from the 
Analysis/Database Query menu. The resulting image will have three 
classes -- class 1 covering all values less than -44.5650 (Mean - 3 σ), 
class 0 covering all values from -44.5650 to 41.3256, and class 2 
covering all values greater than 41.3256 (Mean + 3 σ).  
 
In the RECLASS dialogue box, enter DIFF88-87 as the input file and 
enter CHG88-87 as the output file (Figure 15). Then assign a new value 
of 1 to all values ranging from -75 to those just less than -44.5650. 
Assign a new value of 0 to all values ranging from -44.5650 to those 
just less than 41.3256. Finally, assign a new value of 2 to all values 
ranging from 41.3256 to those just less than 112. When finished, press 
OK to execute the reclassification. 
 
 
 
 
 
 
Criteria 
 
 
 
 
 
 
 
 
 
 
 
1 = <-3 σ 
 
 
 
 
 
DIFF88-87 
RECLASS 
0 = -3 σ to +3 σ  
=  
CHG88-87 
 
 
 
 
 
2 = >+3 σ 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
Figure 15 
c) 
The change image is automatically displayed using a qualitative palette 
in which value 0 (no significant change in our image) has the color 
black. If you find it difficult to distinguish the change areas on this 
black background, you may find it useful to make a special palette to 
use with images like this. Choose Symbol Workshop under the Display 
menu or from its tool bar icon. Choose File/New and select the Palette 
option. Enter the new file name CHANGE and press OK. Adjust the 


<!-- Page 8 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             8 
color mixes of Red, Green, and Blue for palette colors 0, 1 and 2 such 
that they will be meaningful to you when used to display change 
images. (You might consider light grey for no change (0), bright red for 
negative change (1) and bright green for positive change (2), for 
example.) Under File, choose the Save option and then exit Palette 
Workshop. 
 
To apply the new palette to the image, choose Layer Properties on 
Composer. Choose the palette file CHANGE, then press OK on Layer 
Properties. Do not autoscale the display since you want values in the 
image to correspond directly to the color numbers in the CHANGE 
palette. 
2. 
Where are the areas of "negative" and "positive" change on this 
image? (You may want to use Composer to add the layer 
COUNTRY.) Does your list of significant change areas differ 
from what you listed earlier in question 1? If so, describe this 
difference. 
 
You probably noticed that the mean value of the difference image is not 0. 
This suggests that there is an overall change between the two dates. One 
possibility is that, on average, December 1988 was simply not as wet (NDVI 
correlates very highly with rainfall) as December 1987. The other possibility 
is that the sensor on the satellite was not working identically during the two 
time periods. In fact, it is not only differences in the mean that we need to be 
concerned about, but also differences in variability. 
Differences in the mean and variation may be the result of such effects as 
sensor drift, atmospheric conditions or differences in illumination, in which 
case they will lead to non-comparability of data values. The next exercise 
will review a technique to try to compensate for these conditions. 
 


<!-- Page 9 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             9 
Exercise 3: IMAGE REGRESSION 
To correct for changes in the mean and variation, a technique known as 
image regression can be used. Regression is used to determine the 
relationship between variables. If you are unfamiliar with the technique, you 
should probably consult an introductory statistics text. In IDRISI, a module 
named REGRESS provides a simple linear regression facility for 
determining the relationship between the data either in two image or two 
values files. In this case we will look at the relationship between two images. 
With image regression we assume that the image at time two is a function of 
that at time one (i.e., that it is the way it is largely because of the way it was 
in the past). The time-one image is thus the independent variable and the 
time-two image is the dependent variable. REGRESS calculates the linear 
relationship between the two images and plots a graph of individual pixel 
values using the two dates as the X and Y axes. The regression equation can 
then be used with Image Calculator to create a predicted image for time two 
based on the data for time one. This predicted image is really the time one 
image, but adjusted for overall differences in the mean and for differences in 
variation about the mean. Thus we could equally refer to the predicted time-
two image as an adjusted time-one image.  
Once an adjusted time-one image has been created it is then subtracted from 
the actual time-two image to yield a difference image that can then be 
thresholded in the normal way. Let's try this with our data. 
a) 
First, we have a choice between computing the regression either 
between the full images or on samples taken from them. If we used the 
full images, we would use AFDEC87 as the independent variable and 
AFDEC88 as the dependent variable. However, as was discussed in the 
review paper, the presence of considerable spatial autocorrelation in 
geographic data usually dictates against the use of finely spaced data for 
regression because it produces a false indication of the true degrees of 
freedom in the data (a measure of the effective number of independent 
sample points). For our purposes we will use the regression only to 
estimate the regression coefficients that will be used to adjust for 
atmospheric and instrument calibration effects. Sample spacing will not 
bias these estimates -- only our consideration of their significance. The 
text in the review paper gives a more detailed procedure for cases 
where we are concerned about testing the significance of these 
coefficients.  


<!-- Page 10 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             10 
b) 
Now run REGRESS, from the Analysis/Change/Time Series menu. 
Indicate that you will be computing a regression between images and 
specify AFDEC87 as the independent variable and AFDEC88 as the 
dependent variable. We will not use a mask image.  
 
In the REGRESS display, the frequency of pixels is indicated in the 
scatterplot and the best-fit line is shown. The equation of that line is 
given at the top of the graphic screen and should be as follows: Y = -
11.822667 + 1.222612 X with a correlation coefficient (r) of 0.945929 
and a t statistic of 1337.11. 
 
The equation states that the value in December 1988 is equal to -11.822667 
plus 1.222612 times the value in December 1987 (Figure 16). The 
correlation coefficient (r) of 0.95 is squared to produce the coefficient of 
determination. This states that just over 89% of the variability in December 
1988 can be explained by the variability in 1987! The slope of the equation 
is 1.222612. You will notice that REGRESS also provides one with a t 
statistic to test whether this slope is significantly different from 1. In our 
case, the value of t is very high, suggesting (along with the value of the slope 
itself) that this can probably be considered to be a significant difference. 
However, it should be noted that a definitive statistical test does require that 
we have confidence in the stated degrees of freedom, and that an analysis of 
spatial autocorrelation along the lines suggested in the review paper would 
be required for a strongly defensible judgment. In our case, however, it 
would seem that there is a significant change in the variability (as evidenced 
by the slope) from one date to the next. Let's use this equation, then, to adjust 
the 1987 data. 
o
o
o
o
o
o
o
o
o
o o
o
o
o
o
o
o
o
o
o
o
o
o
o
o
o
o o
o
o
oo
o
Y (1988)
X (1987)
Trend line will strike Y axis here (-11.822667)
Slope of
+1.22 indicates
some gain
Figure 16
indicates some offset


<!-- Page 11 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             11 
c) 
First, close all the windows and displays open. Then use Image 
Calculator (from the Analysis/Mathematical Operators menu) to 
evaluate the following mathematical expression. Remember to use the 
Insert Image button to add existing images to the expression to process.  
  
ADJUST87 = ([AFDEC87] * 1.222612) - 11.822667  
d) 
You may wish to change the palette for the display of ADJUST87. To 
do so, choose Layer Properties, then invoke the palette pick list. Under 
the symbol files folder choose NDVI256. Click OK.  
e) 
Now that you have the adjusted 1987 image (or the predicted 1988, 
depending on how you wish to consider it), let's use it to create a new 
difference image. Use Image Calculator to create an image called 
DIFFADJ that is the difference of AFDEC88 and ADJUST87 (Figure 
17). 
 
 
 
 
 
 
AFDEC88 
- 
ADJUST87 
= 
DIFFADJ 
 
 
 
 
 
 
 
 
 
 
Figure 17 
 
f) 
Now display a histogram (from the Display menu) of DIFFADJ. Since 
this is a real number image, change the minimum and maximum to new 
values of -97 and 114 and choose a graphic output with a class width of 
1.0. 
1. 
How does this distribution differ from that of DIFF88-87? 
 
2. 
What are the mean and standard deviation values for this image? 
How does this compare to the previous difference image? 
 
g) 
Now use the same thresholding procedure as before (using RECLASS) 
to create an image called CHGADJ (Figure 18) that illustrates areas of 
significant change based on three standard deviations away from the 
mean.  


<!-- Page 12 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             12 
 
 
Criteria 
 
 
 
 
1 = <-3σ 
 
 
DIFFADJ 
RECLASS 
0 = -3σ to 3σ
= 
CHGADJ 
 
 
2 = >3σ 
 
 
 
 
 
 
 
Figure 18 
 
h) 
At this point, we would like to compare this image with the previous 
change image you created. Change the palette for the display of 
CHGADJ to be the CHANGE palette you created earlier. Then display 
CHG88-87, also with the CHANGE palette. Drag it so that you can see 
both images and compare them. You may wish to add the vector 
COUNTRY layer and also use the cursor inquiry mode to explore the 
image values. 
3. 
How does CHGADJ compare with CHG88-87? What are the 
major differences? 
 
Image regression is a very effective technique for getting around what are 
known as "offset and gain" effects between images. These effects are due to 
differences in the satellite sensor between the two dates. Offset refers to a 
shift in the mean while gain refers to a slope that is significantly different 
from 1, causing values that should be identical to be different.  
However, both differencing and regression differencing techniques consider 
differences of a given quantity to be equivalent no matter where they occur 
on the measurement scale. Sometimes this is not desired. The next 
technique, image ratioing, provides for a relative scaling of differences. 
We will use the images CHG88-87 and CHGADJ again later when 
examining qualitative data comparison techniques, so don't delete them. 
 


<!-- Page 13 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             13 
Exercise 4: IMAGE RATIOING 
In some instances a researcher may wish to give more emphasis to 
differences at the low end of the scale. This situation is similar to the 
difference between a pin dropping in a quiet room as compared to one 
dropping beside a running jet engine. Imagine, for example, that a researcher 
is more concerned about change in arid areas than in those areas with a 
strong vegetative cover. In such instances a relative scaling of differences is 
required, and may be achieved by image ratioing. Image ratioing can be 
accomplished in IDRISI using Image Calculator.  
In the result, areas where the data value is identical on both images will have 
a value of 1.0. Those where the value is higher at time two will have a value 
greater than 1.0. For instance, an area with two and a half times as large a 
value in time two as in time one would receive a value of 2.5. Those at time 
two with a lower value will receive values less than 1.0, thus, for example, 
areas with values half as large at time two as at time one would receive a 
value of 0.5. The resulting image often looks quite different from one 
produced by image differencing, with change areas at the low end of the 
original measurement scale given substantially greater emphasis. 
There are, however, a number of problems with the image ratioing 
technique. First, the presence of zeros in the images being compared presents 
a variety of problems. When the denominator is zero, the value cannot 
normally be evaluated because division by zero is undefined. One solution to 
division by zero is to add a small increment to each image. Be aware, 
however, that this does affect the scaling of the ratio. Another solution is 
simply to mask out from the final result all the cells that contained zeros in 
the denominator image. This is an option only if the system being used 
allows division by zero to be performed. 
IDRISI provides some mechanisms for allowing a division-by-zero operation 
to be completed. Zero divided by zero is evaluated as 1.0, or no change. A 
positive number divided by zero is evaluated as positive infinity, which is 
represented by a very large number (1 times 10 to the power of 18). 
Similarly, a negative number divided by zero is evaluated as negative 
infinity. Since IDRISI will allow division by zero to occur, the kind of 
postprocessing discussed above can be done. 
The second problem with image ratioing is that the resulting data scale is not 
linear. For example, while 1.0 indicates no change and 2.0 indicates twice as 
much in time two, 0.5 represents twice as much at time one -- a distance only 
half that when the sequence is reversed! To correct this problem we can use 


<!-- Page 14 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             14 
Image Calculator again to convert the ratio scale to a log ratio scale. The 
result will then be linear and symmetrical about zero. For example, ratios of 
0.5, 1 and 2 will produce log ratios of -0.69, 0 and +0.69. 
To explore image ratioing, we will use a different data set because we want 
to illustrate one of the pairwise comparison techniques using data at a larger 
scale. We have NDVI images from 1977 and 1979 derived from the Landsat 
MSS satellite sensor for an area of Mauritania along the Senegal River.  
The part of Mauritania in which we're interested is the Rosso area. This is 
located in the southwestern corner of Mauritania. Much of Mauritania's land 
area is marked by plateau and desert. This Saharan zone gradually merges 
south into the Sahel. Further south, along the Senegal River there is a narrow 
zone of agriculture. This area is flooded seasonally and produces crops of 
millet, maize and sorghum. Rainfall in this region of Mauritania in 1977 was 
123.3 mm and in 1979 was 325.9 mm. (The 47 year average is 264.4 mm.) 
The first two images we will work with are NDVI images named MAUR77 
and MAUR79. A normalized ratio was used, using the infrared and red 
bands from Landsat MSS (Multispectral Scanner) satellite imagery. (Your 
exercise data includes the original four bands of MSS imagery for both 
dates.) 
a) 
Change the data path to that containing the Mauritanian data (e.g., 
\UNITAR\C&T\Mauritania).  
b) 
Display each of the NDVI images with the NDVI palette, then use 
Layer Properties for each in turn to note the ranges of values. (Click on 
one image, then choose Layer Properties on Composer. Note the values 
and close the Layer Properties dialog. Then click on the other image 
and choose Layer Properties again.) 
The range of values includes negative numbers and this is worth noting. 
Negative NDVI values may show up in areas in which there is little or no 
vegetation. Non-vegetated areas do not display the specific spectral response 
of vegetation (absorption in the red band and reflectance in the infrared 
band) and their NDVI ratios decrease in magnitude. (Note that whenever the 
red reflectance value is higher than the infrared reflectance value, the NDVI 
will be negative.) Areas of snow, sand, bare soil and dead vegetation are 
examples of such areas. Given that the Mauritania image covers areas with 
shifting dunes, the appearance of negative values is not unusual. 
c) 
To proceed with image ratioing, we will use this information about 
NDVI values to assume that pixels in our image with negative or zero 
values have very little or no vegetation as measured by the satellite 


<!-- Page 15 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             15 
sensor. Therefore, we will assign all non-positive numbers a value of 
.01. This will alleviate the problems of division by zero as well as that 
of the interpretation of negative values. We believe that .01 represents 
such a low NDVI value (bare soil has been shown to have an NDVI 
value of .25), that it will have little effect on our attempt to identify 
areas of significant "negative" and "positive" change between the two 
dates. Essentially, .01 still represents the absence of vegetation. We will 
then ratio the images after the zero and non-positive values have been 
changed. 
d) 
Because RECLASS will not allow us to assign a non-integer new value 
(like the proposed .01), to create images that include only positive 
values, we will use a combination of RECLASS, SCALAR and 
OVERLAY (see Figure 19).  
 
Remembering that we want the lowest value in our image to be .01, we 
first want to reclassify MAUR77 (using RECLASS) so that all values 
just less than .01 are changed to 1. All other values should be 
reclassified to 0. Call this image TMP.  
 
Now use SCALAR or Image Calculator from the Analysis/Mathematics 
menu to multiply this image by .01. Call this image TMP2. The logic 
behind this will become apparent with the final step.  
 
Run OVERLAY and select the First covers Second option. The first 
image is TMP2 and the second image is MAUR77. Call the resulting 
image MAUR77P. Essentially, the .01 values in TMP2 cover up all the 
non-positive values in MAUR77. The positive values in MAUR77 are 
not covered by the zeros in TMP2, and so retain their values from 
MAUR77.  
 
We now have an image that consists entirely of positive NDVI values 
with a minimum value of .01.  


<!-- Page 16 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             16 
 
 
 
1 = <.01 
 
 
MAUR77 
RECLASS 
0 = >.01 
= 
TMP 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
TMP 
SCALAR   * 
0.01 
= 
TMP2 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
TMP2 
OVERLAY cover
MAUR77 
= 
MAUR77P 
 
 
 
 
 
 
 
 
 
 
Figure 19 
 
e) 
Repeat this series of steps for MAUR79 and call the result MAUR79P. 
f) 
Now we can begin the steps for the image ratioing technique. Choose 
OVERLAY and select the ratio option (First/Second) to divide 
MAUR79P by MAUR77P. Call the result IMGRATIO. As discussed 
above, the direct result of the ratioing operation is not linear nor is it 
symmetrical about zero. To correct this, use TRANSFORM, from the 
Analysis/Mathematical Operators menu, and select the natural 
logarithm (ln(x)) transformation to transform IMGRATIO into a new 
image called LOGRATIO (Figure 20). 
 
 
 
 
 


<!-- Page 17 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             17 
 
 
 
 
 
 
MAUR79P 
OVERLAY / 
MAUR77P 
= 
IMGRATIO 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
IMGRATIO 
TRANSFORM 
natural logarithm
= 
LOGRATIO 
 
 
 
 
 
 
 
 
 
 
Figure 20 
 
 
 
 
 
1. 
Use Layer Properties to look at the characteristics of LOGRATIO. 
What are the minimum and maximum values? Why do we have 
negative values? What do those negative values indicate about the 
change in vegetation between 1977 and 1979?  
 
g) 
Now display a histogram to examine the characteristics of LOGRATIO. 
Change the minimum for the display to -3.0 and the maximum to 4.5, 
and use a class width of 0.05 
2. 
Why does the histogram have a spike at 0? Does the histogram 
look reasonably symmetrical? From your examination of the 
histogram, within what range do most non-zero values occur? 
What are the mean and standard deviation?  
 
h) 
Be sure to copy down the mean and standard deviation when you have 
finished looking at the display. 
i) 
Now reclassify LOGRATIO to create an image as before with class 1 
for values less than 3 standard deviations below the mean, class 0 for 
those values between -3 and 3 standard deviations, and class 2 for those 
with values greater than 3 standard deviations above the mean. Call this 
new image CHGRATIO (Figure 21). Through Layer Properties change 
the palette to CHANGE. 


<!-- Page 18 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             18 
 
 
 
Criteria 
 
 
 
 
1 = <-3σ 
 
 
LOGRATIO 
RECLASS 
0 = -3σ to +3σ
= 
CHGRATIO 
 
 
2 = >+3σ 
 
 
 
 
 
 
 
Figure 21 
 
It would appear that very little significant change occurred between 1977 and 
1979. Use RECLASS again to create another image using thresholds based 
on 2 standard deviations away from the mean. Call this image CHGRAT2 
(Figure 22). Examine this result with the CHANGE palette. 
 
 
 
Criteria 
 
 
 
 
1 = <-2σ 
 
 
LOGRATIO 
RECLASS 
0 = -2σ to +2σ
= 
CHGRAT2 
 
 
2 = >+2σ 
 
 
 
 
 
 
 
Figure 22 
 
3. 
Describe the differences you see between the two thresholded 
images.  
 
When we use thresholds with 3 standard deviations, we can say that 99.73% 
of the values in the image are due to normal variation and 0.135% in each 
"tail" represents significant change (the pixels we see). When we use 
thresholds with 2 standard deviations, we can say that 95.45% of the values 
in the image are due to normal variation while 2.275% in each "tail" 
represents significant change.  
How do we decide what is a significant change in vegetation from one year 
to the next? From a statistical point of view this is difficult to answer with 
certainty. We would need to investigate other records from those years and 
perhaps ground-truth the area. 


<!-- Page 19 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             19 
This completes our exploration of pairwise comparison techniques for 
quantitative data. Try to summarize the differences between them, then think 
of how they might be used in your own work. 


<!-- Page 20 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             20 
PAIRWISE COMPARISONS: QUALITATIVE 
                                                                          DATA
 
Exercise 5: CROSSTABULATION 
The two change images you created to compare the threshold and the image 
regression techniques for Africa, CHG88-87 and CHGADJ, no longer 
contain quantitative data. Rather, they show areas of significant negative (1) 
and positive (2) change along with areas of no significant change (0). How 
can we compare these maps? 
Whenever we have qualitative categories on maps, the most common way to 
compare them is to overlay the two maps and tabulate the extent to which the 
various combinations of the two appear. This is called crosstabulation and is 
provided in IDRISI by means of the module named CROSSTAB. 
a) 
Change your data path back to that which holds the data and results 
from exercises 1-2 (e.g., UNITAR\C&T\Exer1). Run CROSSTAB, 
from the Analysis/Change/Time Series menu, and enter CHG88-87 and 
CHGADJ (Figure 23) as the input images. Choose both cross-
classification and tabulation as the output option, and give CROSS as 
the output image name.  
 
 
 
 
 
 
CHG88-87 
CROSSTAB 
CHGADJ 
= 
CROSS 
 
 
 
 
 
 
 
 
 
 
Figure 23 
 
b) 
The cross tabulation table will appear on the screen. It shows the 
categories of one image along the columns and the categories of the 
other along the rows. In this matrix cell entries show the total number 
of pixels falling into each combination. Those entries along the 
diagonal show areas of no change between the two dates. The off-
diagonal cells in the table illustrate differences between the two images. 


<!-- Page 21 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             21 
c) 
Leave the crosstabulation table open but move it to the side then bring 
the crossclassification image (CROSS) into focus by clicking on it. You 
will notice that each category has been given a caption indicating the 
various combinations of the original images they represent (in the same 
order as they were given in the CROSSTAB operation, and as they are 
indicated in the title). For example, the legend caption 3:  0 | 1 indicates 
that in the crosstabulated image, cells with the value 3 have the value 0 
in the first image named in the title (CHG88-87) and the value 1 in the 
second image named in the title (CHGADJ).  
 
Now, with the image display still open, run Symbol Workshop. From 
the File menu choose New, create a palette file and enter the name 
CROSS. Now change to black the palette colors of any category in the 
image CROSS in which the original images had the same values (i.e., 
there was no change in category). Change the other colors to something 
bright and distinctly different from each other. Choose Save from the 
Symbol Workshop File menu, then exit from Symbol Workshop. Give 
the CROSS image focus then press Layer Properties on COMPOSER 
and choose the palette file CROSS. Press OK. In this display, those 
areas in black did not change between the two dates, while those in 
other colors did change. 
If the categories on the two original images have the same meaning (as they 
do in our case), the above operation is logical. As noted above, in the 
crosstabulation table, the diagonal cells running from the top-left to bottom-
right contain all cases where the original values were identical. These 
correspond to the areas you blacked out in the crossclassification image.  
1. 
Do the differences between CHG88-87 and CHGADJ that are 
illustrated by the crosstabulation output correspond with your 
earlier comments about the comparison between the threshold and 
image regression techniques (question 10 in the previous section)? 
List any new insights or modifications to your previous 
observations. 
 
Look again at the crosstabulation output. You will notice some additional 
statistics at the bottom of the table. The Chi Square and degrees of freedom 
(df) entries can be used to assess whether or not there is any significant 
association between the two images. For extra help, consult an introductory 
statistics text for this. Cramer's V is related to this and measures the strength 


<!-- Page 22 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             22 
of this relationship using a form of correlation coefficient. Cramer's V varies 
from 0 (no association) to 1 (perfect correlation).  
You may scroll down to see the proportional crosstabulation table. This 
represents the same information as the first matrix, but with each entry given 
as a proportion of the image rather than the number of pixels.  
At the bottom of the display, an Overall Kappa statistic is given. Whenever 
there is exactly the same number of categories on both maps, CROSSTAB 
reports the Kappa Index of Agreement (KIA, also known as KHAT). Kappa 
is also a measure of correlation but requires that the categories on the two 
maps really mean the exact same thing to be interpretable (as they do in our 
case). Kappa also accounts for chance agreement. As we can see, Kappa and 
V are both fairly similar, indicating a good association between the two 
statistics. However, there is still a considerable amount of disagreement, 
suggesting that the two techniques do not measure association in exactly the 
same way. 
 


<!-- Page 23 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             23 
Exercise 6: USING THE KAPPA INDEX OF AGREEMENT 
As described in the review paper, the Kappa Index of Agreement can be used 
not only to describe how two images as a whole agree with each other, but 
also how well each category agrees between two images. We will use the 
Mauritania data set to explore the use of Kappa. 
a) 
Two images have been produced from the Mauritania dataset using an 
unsupervised classification technique. Using images covering a larger 
area of the same site we worked with earlier, a false color composite 
image for each date was created using three bands of MSS imagery.1 
Then a cluster analysis technique was applied to each composite using 
the IDRISI module CLUSTER. Local knowledge of the area was then 
used to interpret and classify the resulting clusters. The final images 
produced are called SITE1MAP (the 1977 image) and SITE2MAP (the 
1979 image). Change your data path back to that containing the 
Mauritanian data (e.g., \UNITAR\C&T\Exer3), then display each of 
these images with a legend, and with the user-defined palette called 
SITEMAP. 
1. 
Note the land use categories, particularly vegetation, in each 
image. Can you detect visually any differences in the vegetation 
between the two dates? 
While the above display allows for a visual interpretation of change between 
the two dates, we are often interested in a less subjective measure of the 
difference between two images.  
b) 
Using our classified images, we will now examine qualitative change 
between 1977 and 1979 with the crosstabulation technique (as 
explained above). This will help us highlight areas where land uses 
remained unchanged and other areas where change took place. Run 
CROSSTAB and enter input image names SITE1MAP and 
SITE2MAP. Again, choose both cross-classification and tabulation as 
the output type. Enter CROSSCLS as the output file (Figure 24) and 
click on the option to print the Kappa Index of Agreement values per 
category. This will be explained in a moment.  
 
                                                           
1The original bands of imagery used to make the composites are included in your data set. They are SITE11, 
SITE21, etc. The first number indicates the date. Date one is 1977, while date two is 1979. The second number 
indicates the spectral band. For MSS imagery, band 1 is green, 2 is red, 3 and 4 are near infrared. Bands 1,2 and 3 
were used to construct the composites from which the images SITE1MAP and SITE2MAP were derived. 


<!-- Page 24 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             24 
 
 
 
 
 
SITE1MAP 
CROSSTAB 
SITE2MAP 
= 
CROSSCLS
 
 
 
 
 
 
 
 
 
 
Figure 24 
  
 
Examine the crosstabulation matrix. It shows the total number of pixels 
in each land-use category for the two images. If you have a printer 
attached, print the table. 
2. 
Why isn't the table a 7 x 7 matrix? 
 
The crosstabulation matrix and the CROSSCLS image will help us 
produce an image that highlights change. Look at the legend of the 
CROSSCLS image. For each value in the image, the combination of 
original values is shown as the category label. Open Metadata from the 
File menu and choose the image CROSSCLS. Click on the Legend tab. 
Now write down the legend code numbers for those categories where 
there is agreement between the two dates. For example, code 1 (value 1 
in the CROSSCLS image) is a combination of class 1 in SITE1MAP and 
class 1 in SITE2MAP. Code 9 represents areas that were class 2 in both 
input images. Your list might look something like the following: 
 
Legend Code 
(Value) 
Legend 
Caption 
Landcover 
Class 
1 
1|1 
1 
9 
2|2 
2 
17 
3|3 
3 
25 
4|4 
4 
33 
5|5 
5 
40 
6|6 
6 
 


<!-- Page 25 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             25 
 
We will re-examine the table later, so if you didn't already print it, 
minimize it or save it as a text file. 
c) 
Now we will create an attribute values file from the information in the 
list. Open EDIT, from the Data Entry menu. We will use this values file 
with ASSIGN to create a new image that distinguishes between change 
and no change in the land use categories. When the EDIT screen opens, 
in the left hand column, list the legend codes corresponding to land use 
categories that remained the same (i.e., the numbers from the left 
column in the list above). Then, in the right hand column, list the 
original landcover categories. For example, the 2|2 combination is 
found in legend category 9, so you would list "9 2" for that class. (Any 
categories that are not specifically listed in the values file you create 
will be assigned the new value zero when you run ASSIGN.) Under the 
Edit File menu, choose Save As. From the drop-down list of file types 
choose Attribute Values File and enter the file name CHANGE. Click 
Save, then choose integer as the data type, click OK, and exit from the 
editor. 
d) 
Run ASSIGN from the Analysis/Database Query menu. Enter 
CROSSCLS as the feature definition image, HIGHLITE as the output 
filename and CHANGE as the attribute values file (Figure 25). When 
the image displays, open Layer Properties and change the palette to be 
SITEMAP.  
 
 
 
CHANGE 
 
 
CROSSCLS
ASSIGN 
values 
= 
HIGHLITE 
 
 
file 
 
 
 
 
 
 
 
Figure 25 
 
3. 
Interpret this image. How are the areas of qualitative change 
displayed? 
 
e) 
Use Symbol Workshop to open the SITEMAP palette. Change color 0 
to be white instead of black, then use File/Save As to save this new 
palette with the name SITEMAPW. Close Symbol Workshop. In 
Composer, choose Layer Properties, then give the palette name 


<!-- Page 26 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             26 
SITEMAPW and press OK. Now the no-change areas are displayed as 
white rather than black. 
4. 
Does the color change make it appear that more pixels 
experienced change?  
 
It is a bit easier to discriminate between the change and no change areas 
when the change areas are represented by white. This is not surprising if you 
consider that maps and text are generally easier to read when printed on 
white backgrounds rather than black. 
f) 
Open Metadata from the File menu. Choose the SITE1MAP image then 
click on the Legend tab. We want to attach some legend information to 
the HIGHLITE image. To do this, choose HIGHLITE and click on the 
legends tab. Choose to copy the legend from SITE1MAP. (Copying the 
legend is logical because value 1 in SITE1MAP has the same meaning 
as value 1 in the HIGHLITE image – water.) From the Metadata File 
menu, choose Save, then close Metadata. 
g) 
Now we will return to the crosstabulation table. If you minimized it, 
bring it back up. If you saved it as a text file and closed it, open that 
text file in EDIT (in the Data Entry menu). If you did neither, run the 
CROSSTAB operation described in step e) above again. 
 
In this case we have an overall Kappa statistic calculated because the 
categories in the two images are the same. In addition to an overall 
Kappa statistic for the two images, IDRISI calculated a Kappa for each 
land use category because you chose the Per Category Kappa Index of 
Agreement option. These values can be used to examine, for example, 
the correlation between sparsely vegetated areas in 1977 and those in 
1979 or perhaps marshy areas in 1977 and 1979. Take a moment to re-
read the Review Paper section about Kappa, then answer the following: 
 
5. 
Given the value of the overall Kappa statistic for this study, how 
would you characterize the stability of landcover between 1977 
and 1979 in this area? How does this compare to the simple 
proportion agreement that can be calculated by dividing the 
number of no-change cells (sum of the diagonal in the 
crosstabulation matrix) by the total number of cells? 
 


<!-- Page 27 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             27 
6. 
The KIA printout provides an option to evaluate correlations using 
either image as the reference image. The correlation calculations 
are not identical. Why? Give an interpretation of one of the cases 
where they differ on your output. (Refer to the Review section for 
an example of interpreting the per-category Kappa statistic.) 


<!-- Page 28 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             28 
MULTIPLE COMPARISONS: QUANTITATIVE 
DATA 
Exercise 7: CHANGE VECTOR ANALYSIS 
Change Vector Analysis can be applied to either pairs of multiband data or 
whole time series of single band data. Thus it is a technique that bridges both 
pairwise and multiple comparisons. In this exercise, we will use the red and 
infrared bands from images of different dates to examine two components of 
change detection that are important in change vector analysis -- the 
magnitude of change and the direction of change. 
 This exercise uses two SPOT multispectral (XS) images for the Gharb Plain 
area of Morocco. The Gharb Plain is located in the northwestern corner of 
Morocco, and is crossed by the Sebou River. It is a coastal lowland with 
deep alluvial deposits and is suitable for intensive agriculture. During the 
winter of 1985-86, Morocco received good winter rains after seven years of 
drought. 
a) 
Change your data path to that which includes the data for this exercise 
(e.g., \UNITAR\C&T\Gharb). 
We have imagery for two dates in 1986 -- May 10 and June 13. Three bands 
of imagery are provided for each date, band 1 (green), 2 (red), and 3 
(infrared).  
b) 
Display the MAY3 and the JUNE3 (infrared) images using autoscaling 
and the Grey color palette.  
In the May image, many crops have not reached maturity and show up as 
dark grey. In contrast, the crops that have reached maturity show up as light 
grey (the leaf structure causes high reflectance of infrared energy). In the 
image JUNE3 (infrared) you will notice some distinctive changes. Many of 
the crops that were close to maturity are now mature, while many of the 
fields that had previously shown up as mature have now been harvested. 
 
SPATIAL REGISTRATION 
The first section of this exercise introduces the important process of spatial 
registration for the purpose of change analysis. Whenever you are comparing 


<!-- Page 29 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             29 
two or more images that were collected at different times or from different 
sources, spatial registration is a crucial step in the process. Typically we look 
at changes over time by examining the differences in the values of 
corresponding cells in multiple images. This process only makes sense, 
however, if the corresponding pixels of each image actually describe the 
same location on the ground. In earlier exercises, the step of registering the 
images was already done for us. The two image sets for this exercise have 
not yet been registered. Since they were taken on separate dates and thus 
differ slightly in position and orientation, our first task in this exercise will 
be to register these images using a process known as rubber sheet 
resampling.  
To aid in the process of registration, we will create a new image for each 
date combining information from all three spectral bands. These images, 
called color composites, will allow us to more easily complete the 
registration task. 
c) 
Use COMPOSITE, found under the Display menu, with MAY1, MAY2 
and MAY3, assigned to the blue, green and red bands respectively to 
create a color composite called MAYCOMP. Choose the linear with 
saturation endpoints stretch type and the 24-bit composite with original 
values and stretched saturation points output type. Do not omit zeros 
and enter 3 as the percent to saturate. Do the same with your June 
images (JUNE1, etc.) to create JUNECOMP. 
This procedure produces what is known as a false color composite. When 
displayed, the green band is assigned to the blue component in the resulting 
image, the red band to the green component, and the infrared to the red 
component. The result is therefore not what we would see with our eyes.   
d) 
Arrange the two composite images so they are side-by-side. Note the 
differences between the two images, especially in the pink and red 
areas. 
e) 
At the beginning of this exercise you looked at the infrared bands for 
these two dates. You were given some hints about which colors 
indicated immature, mature and harvested crops. Take a moment to 
review that information, then compare the single infrared bands to the 
color composite images. 
1. 
In the color composite images, what colors seem to represent 
immature crops, mature crops, and harvested areas? 
 


<!-- Page 30 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             30 
We will now proceed with the registration. We will leave the June image as 
it is and will register the May image to it. In order to do this, we need to 
precisely (within a single cell if possible) identify several locations on both 
images for which we can record the geographic coordinates. Road 
intersections and other such easily visible features are often used. These 
locations are called control points and will be used to create a mapping 
function with which the entire May image will be resampled. The accurate 
collection of control point information often requires a fair amount of 
precision and time (and patience!). The remainder of our change analysis 
depends upon a good registration between the two images, so the extra time 
spent doing this step well is certainly worth the effort.  
(The spatial registration procedure is somewhat lengthy, but it is a 
procedure that you will undoubtedly need to undertake if you do change 
analysis with your own data. Because of this, we recommend that you take 
time to complete this section. However, if you do not wish to complete this 
part of the exercise, first read through the following steps, then use the 
RENAME option of the Idrisi File Explorer (under the File menu) to rename 
the correspondence (.cor) file called GHARBTMP, which was included in 
your data set, to have the new filename GHARB. Rejoin the exercise at step 
i. This correspondence file is printed at the end of this exercise.) 
f) 
You may wish to zoom in on corresponding areas of both images. To 
do so, use the Window and Restore Original Window icons on the tool 
bar, the navigation buttons on Composer, or the keyboard arrow and 
PgUp/PgDn keys. 
 
When you have identified a control point, move the cursor to that point 
and record the X,Y coordinates given at the bottom of the screen (NOT 
the row,column positions). Do this for the same point in both images. 
Find 10-12 control points that may be precisely located and are well 
distributed around the image. Record the X,Y coordinates for each 
point in both images. Make sure you record all the points from the May 
image in one column and those for the June image in another. 
g) 
When you have finished recording the coordinates of your control 
points, use EDIT to enter these into a correspondence file. This file will 
be used in the resampling process. The first line of the correspondence 
file should give the number of control points in the file. Each line after 
that should contain the x coordinate of the old image (May), the y 
coordinate of the old image, the x coordinate of the new image (June), 
and the y coordinate of the new image, in that order and separated by 
spaces. A sample correspondence file is printed at the end of this 


<!-- Page 31 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             31 
exercise. You may wish to check the format of your file against it. 
When you have finished entering the information into the 
correspondence file, choose the Save As option. Select Correspondence 
File as the file type and enter GHARB as the file name.  
h) 
We are now ready to undertake the resampling process. This will be 
accomplished with the IDRISI module RESAMPLE. We will be 
resampling the red and infrared images for May (MAY2 and MAY3) so 
that they will be properly registered to the corresponding June images 
and may be used in the next section of this exercise for Change Vector 
Analysis.   
 
Run RESAMPLE from the Reformat menu, with MAY2 to produce a 
new file called MAY2RES (Figure 28). Indicate that the 
correspondence file is GHARB. Choose the linear mapping function, 
bilinear resampling type and enter 0 as the background value.  
 
RESAMPLE uses the control point information in the correspondence 
file to establish a polynomial mapping function to relate positions in the 
input image to corresponding positions in the output image. In general, 
you should use the lowest order of polynomial that provides a 
reasonable solution since the effect of poor control point specification 
gets dramatically worse as the order of equation used increases.  
 
RESAMPLE works by moving through each output cell and 
determining its position within the input image to establish an 
appropriate output value. Since it is unlikely that the center of the 
output cell exactly corresponds with the position of the center of a cell 
in the input image, a new value is derived by one of two techniques. In 
a nearest neighbor interpolation, the value of the closest input cell to 
the position of the output cell is transferred. (This is the preferred 
method when working with qualitative data.) In the case of bilinear 
interpolation, a linear distance-weighted average of the four closest 
cells is used. This produces a smoother result and is often used with 
quantitative data, such as the images we are using. 
 
Click on the Output Reference Parameters button. Enter the reference 
system parameters to match the June images: 
 
Number of Columns =  512 
Number of Rows = 512 
Min. X Coordinate = 0 
Max. X Coordinate = 10240 


<!-- Page 32 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             32 
Min. Y Coordinate = 0 
Max. Y Coordinate = 10240 
Reference System = plane 
Reference Units = m 
Unit Distance = 1 
 
 
 
correspondence  
 
MAY2 
RESAMPLE 
 file 
= 
MAY2RES 
 
 
GHARB 
 
 
 
 
 
 
 
Figure 28 
 
 
 
 
 
 
Once the polynomial has been solved, a display is presented showing 
the total RMS error of the control point set, and the residual of each 
control point. This information helps you know how well the 
coordinates you gave in the correspondence file fit a mapping function 
with the order of polynomial equation you specified. You should strive 
to have an RMS less than half the size of a cell in the output image. In 
this case, an overall RMS less than 10 meters is acceptable. 
 
You may wish to omit control points with high residuals in order to 
lower the overall RMS error. RESAMPLE will recalculate the function 
based upon the remaining control points. You should try to keep as 
many points as possible and still attain the acceptable RMS. Also, 
ensure that the remaining points are well distributed in the image.  
 
Often if one control point has a residual that is very much higher than 
the others, it was badly located in one of the images, or a typing error 
occurred in the creation of the correspondence file. If this is the case, 
you may open the correspondence file in EDIT, make the necessary 
changes, save the file then choose Recalculate on the RESAMPLE 
dialog. The supplied correspondence file produces a total RMS of 
8.9689 with all points included. 
 
When you are satisfied with the control point set and the overall RMS, 
choose OK.  
 
When RESAMPLE finishes, it displays some tabular information and 
the resampled image. Close the tabular RESULTS window, then use 
Layer Properties on Composer to change the palette for the image to be 


<!-- Page 33 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             33 
GREY256 and click on the autoscaling option. Note the black areas on 
the left side and bottom of the image. This will be explained below. 
i) 
Use RESAMPLE in the same way for the May infrared image (MAY3) 
using exactly the same parameters to create MAY3RES. If you omitted 
certain control points when creating MAY2RES, exclude them this 
time as well. 
In order to fit the May images to the June images, a rubber sheet 
transformation was applied to the May images. In this case, the May images 
had to be rotated slightly in a clockwise direction and shifted slightly to the 
right to achieve registration with the June images. This can be confirmed by 
examining the original and resampled May images. Note the zero-value areas 
at the left and bottom of the resampled images. When the images were 
rotated to match the June orientation, some pixels had no corresponding data 
in the input image and were therefore filled with the background value, 0, 
that was given in the RESAMPLE dialog box. This is illustrated in Figure 
29.  
June image
orientation
May image orientation
Background
zeros needed to
fill in the grid
Figure 29
RESAMPLE
 
 
We now have areas in the May images that are filled with non-data values. 
We don’t want to identify change between these background areas in the 
May images and the corresponding data values in the June images. There are 
two ways we might approach this problem. At this point we could window 
out the common area from both the May and June image sets. This makes 
subsequent processing easier, but also require that we exclude some pixels 
for which we do have data values in both May and June (because a raster 
image must be rectangular). The other approach is to continue with the data 
as they are, but mask out the background areas whenever necessary. This has 
the advantage of keeping all relevant data values and only discarding the 
irregularly-shaped mask area. We will take the first approach. 


<!-- Page 34 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             34 
j) 
Window into one of the resampled May images and determine the 
corner row/column numbers for the largest rectangular area that can be 
extracted such that it contains no background values.  
k) 
Open WINDOW from the Reformat menu. Click the arrow to indicate 
that 4 files will be windowed. Then click in each grid line and enter 
MAY2RES, MAY3RES, JUNE2 and JUNE3. Enter the output prefix 
WIN and choose the option to add the prefix to the file name. Choose 
the option to specify window coordinates based on row/column 
positions and enter the following: 
Upper Left Column: 9 
Upper Left Row: 0 
Lower Right Column: 511 
Lower Right Row: 507 
 
Though it is time consuming and often tedious work, spatial registration is 
an extremely important step in change analyses of all types. Now that this 
has been accomplished, we are ready to proceed with the change vector 
analysis. 
 
CHANGE VECTOR EXTRACTION 
We are now ready to explore the change vector techniques that 1) measure 
the magnitude of change and 2) the direction of that change. We will relate 
the latter to the type of change that occurred, i.e. growth or harvesting. 
Because some agricultural fields have experienced growth while others have 
undergone harvest between these two dates, this data set provides a good 
illustration of different types of change that occurred in one location.   
To measure the magnitude of change between the two dates, we must use an 
approach that accommodates the multiband imagery we have available. 
Taking the red and infrared bands for each date, we can imagine that each 
pixel has a "location" in each of the two bands (see Figure 6 in the Review 
Paper). The difference between the pixels can then be expressed as the 
Euclidean distance between them in space. The formula is: 
 
  
(
)
(
)
2
1
2
2
1
2
RED
RED
INFRARED
INFRARED
D
−
+
−
=
 
 


<!-- Page 35 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             35 
With our images, the distance formula becomes: 
 
(
)
(
)
2
2
2
2
3
3
RES
WINMAY
WINJUNE
RES
WINMAY
WINJUNE
D
−
+
−
=
  
 
This distance formula could easily be evaluated using Image Calculator. 
However, the module DECOMP can be used to calculate both the distance 
and the direction images, so we will use it.  
l) 
First calculate the simple difference images that will be the X and Y 
component images submitted to DECOMP. Call the Band 3 difference 
image DIF3 and the Band 2 difference image DIF2. (Figure 30) 
 
 
 
 
 
 
WINJUNE3 
OVERLAY - 
WINMAY3RES
= 
DIF3 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
WINJUNE2 
OVERLAY - 
WINMAY2RES
= 
DIF2 
 
 
 
 
 
 
 
 
 
 
Figure 30 
 
 
 
 
 
m) Before running DECOMP, we must first convert the DIF images to real 
data format. Run CONVERT from the Reformat Menu. Give DIF3 as 
the input file, DIF3 as the output file, and choose to create a Real 
Binary file. Click OK when asked whether to overwrite the file. Do the 
same with DIF2.  
n) 
Run DECOMP from the Analysis/Distance Operators menu. Choose 
the option to compose X and Y component images into a force pair. 
Enter DIF3 as the input X component image and DIF2 as the input Y 
component image. Give DISTANCE as the output magnitude file name 


<!-- Page 36 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             36 
and DIRECT as the output direction file name (Figure 31). When 
DECOMP finishes, display DISTANCE with the Idrisi palette. 
 
 
 
 
 
 
 
 
 
 
DISTANCE 
DIF3 
DECOMP 
DIF2 
= 
 
 
 
 
 
 
DIRECT 
 
 
 
 
 
 
 
 
 
 
Figure 31 
 
 
 
 
 
2. 
Where are the areas where the magnitude of change is relatively 
high? Where are the areas of change were the magnitude of 
change is relatively low? 
 
Now we can focus on examining the direction or type of change that has 
occurred: where crops have been harvested and where crops have reached 
maturity. For each cell, DECOMP has calculated the direction from the 
location of the May pixel to the location of the corresponding June pixel. 
These values are measured as azimuths in degrees clockwise from the 
positive Y-axis. This is most easily visualized by thinking of plotting each 
May pixel in a grid system where the X-axis represents the Infrared band and 
the Y-axis represents the red band. The location of the May pixel is the 
origin. Then the June location is plotted. The angle formed between the 
positive Y-axis and a line connecting the May and June locations is the 
change angle recorded by DECOMP (Figure 32).  
 


<!-- Page 37 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             37 
 
o) 
Display DIRECT with the Idrisi palette. 
3. 
What ranges of angles are most common in the image? (Note: you 
may want to run HISTO twice, once with the graphic option and 
once with the numeric option. You may find it useful to set the 
min-max values for the histogram to 0 and 360 and the class width 
to 1.) 
 
4. 
What percent of the change angles are found in each 90-degree 
quadrant (upper right, lower right, lower left, upper left)? (Hint: 
use RECLASS to divide the direction image into 90-degree 
quadrants then use HISTO with the numeric option with the 
reclassified image.) 
 
INTERPRETING the RESULTS 
Now we are ready to explore the ways this final image can be interpreted. 
Angles in the lower right quadrant would seem to indicate areas that have 
experienced growth between the two dates (see Figure 7 in the review 
section). This would generally indicate that values in the infrared increased 
and values in the red decreased between May and June. The increase in 
infrared may be due to a fuller canopy cover, while the decrease in red 
indicates that more red light is being absorbed for photosynthesis.  
We intended to identify areas of harvest as well as growth in this study area. 
We would expect harvested areas to have a marked increase in red 
reflectance, since the cut vegetation would no longer be absorbing red light 
for photosynthesis. We would also expect an increase in infrared reflectance 
Figure 32
May
June
Infrared
May
June
0
90
180
270
Red
60o


<!-- Page 38 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             38 
since more of the underlying soil would be exposed. Therefore, we would 
expect harvested areas to have change angles in the upper right quadrant.  
The majority of change angles, however, fall in the lower left quadrant, 
where there was a decrease in infrared as well as a decrease in red 
reflectance. The interpretation of this change direction is difficult. The effect 
of soil moisture on reflectance values for vegetation and soil has not been 
addressed in the analysis so far, yet may provide an explanation for the 
absence of change angles in the upper right quadrant and the prevalence of 
those in the lower left.  
Since the reflectance properties of soil are different from those of vegetation, 
when the vegetation canopy is not very full, the reflectance recorded by the 
sensor is mixed. Dry soil has high reflectance in both the red and infrared, 
while wet soil absorbs both the red and infrared wavelengths, resulting in 
low reflectance values. Harvested areas would allow more of the soil 
signature to reflect, so it is possible that the lower left quadrant areas really 
are harvested, but high soil moisture is depressing both the red and infrared 
reflectance. Ground truth data would be necessary to verify this hypothesis, 
however.  
We logically would expect that there are areas where no significant change 
occurred between the two dates. The question becomes once again one of 
thresholding. 
5. 
In this case, if we wanted to establish threshold values in order to 
differentiate significant from non-significant change, would we 
work with the distance image, the direction image, or both? Does 
a change angle of zero indicate no change? 
 
p) 
Display a histogram of DISTANCE, giving new min and max values of 
0 and 100 and specifying a class width of 1.  
Recall that in earlier exercises, we used the mean plus or minus three 
standard deviations to define our upper and lower threshold values. We 
assumed that values falling outside those thresholds represented significant 
change. In this case, however, that approach does not make sense, since the 
lower part of the distribution is the smallest magnitude of change. For this 
exercise, it is only the upper tail of the distribution that represents the largest, 
and perhaps the most significant, changes. 
q) 
Choose a threshold value beyond which you believe significant change 
has occurred. (Note that you would normally have ground truth 


<!-- Page 39 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             39 
information available to help you in setting the threshold value.) Make 
an image of change/no change areas using this threshold value with 
RECLASS and the DISTANCE image. Give the change areas the value 
1, and no change areas the value 0. Use this resulting image to find 
which change angles are most represented by the larger change 
distances. Use OVERLAY to multiply the change/no change image by 
your DIRECT image.  
6. 
Do the largest change distances correspond to a narrow range of 
change directions, or are they fairly equally distributed among all 
the change directions present?  
 
As you can see, there are a number of factors that may affect our 
interpretation and conclusions with respect to the change vector analysis 
technique. The development of this exercise has been a part of continuing 
research in vegetative change detection. The importance of ground truth 
information in change analysis must be stressed. By knowing with certainty 
the amount and type of change that has occurred in a few places, we are 
better able to interpret the changes we see in the images we create for the 
entire study area. 


<!-- Page 40 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             40 
Correspondence File for Gharb Plain Images 
 
The following is a copy of a correspondence file that we have found to 
produce a reasonable result for resampling the May images so that they 
match the geometric characteristics of the June images. The file is included 
in the data set and is called GHARBTMP.COR. A linear polynomial 
mapping is suggested and for the resampling technique, we suggest bilinear. 
     
   12 
 
 
 
3945
9190
4130
9233
9960
7345
10117
7320
9670
9140
9860
9124
4016
4024
4175
4065
4160
2280
4300
2320
6973
2567
7105
2575
9270
3635
9408
3631
8925
1690
9053
1690
7803
4280
7940
4283
9100
5130
9260
5133
7760
7690
7940
7687
5630
7840
5800
7873
 


<!-- Page 41 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             41 
Exercise 8: TIME PROFILING 
A time series is a collection of images for the same area but for different 
dates. A time series file can be used to designate a sequence of images that 
should be profiled. With time profiling we can create a profile over time of 
how data values change at a particular site. The site can be a single pixel, or 
a group of pixels forming a larger polygon, or even several polygons. In this 
manner we can monitor up to 15 sites simultaneously.  
In this exercise we are going to monitor the average NDVI over the 12 
months of 1986 for 5 regions that we select ourselves. We will use monthly 
global NDVI data.2 The NDVI images were originally created using AVHRR 
imagery. They are named NDVI0186, NDVI0286, and so forth to 
NDVI1286.  
Our first task is to select the 5 regions we wish to analyze. We will 
accomplish this by using the IDRISI on-screen digitizing feature in the 
display system. 
a) 
Change the data paths to access the data for this exercise (e.g., 
\UNITAR\C&T\Global NDVI). Then display one of the images with 
the NDVI palette. Take a moment to decide on five areas you would 
like to profile. You may want to examine one in the Sahara Desert, 
another in the Amazon Rainforest, and so forth, to get a good variety. 
Press the Digitize icon (a circle with a cross in it) while the image is 
displayed to invoke the on-screen digitizing function. Enter PROSITES 
as the name of the vector file to create. Indicate that you will be 
digitizing polygons. Accept the default value 1 as the identifier for the 
first feature and press OK.  
 
You will be digitizing a polygon around the area of interest. To digitize, 
move the cursor to each point in the outline of the polygon and press 
the left mouse button to digitize. The feature will be drawn on the 
screen as it is digitized. To complete the polygon, press the right mouse 
button to automatically close the polygon. If you made a mistake and 
don't want to keep the polygon, press the Delete Digitized Feature icon 
(the X) to highlight the polygon, then press the Delete keyboard key. To 
continue, press the Digitize icon again. Indicate that you would like to 
add features to the current file. Give a new ID (2) if you are ready to 
digitize the second polygon, or the same ID (1) if you made a mistake 
and are starting over. Continue with this sequence until you have 
                                                           
2 This data set was adapted from the NOAA-EPA Global Ecosystems Database Project. 1992. Global Ecosystems 
Database Version 1.0. User’s Guide, Documentation, Reprints, and Digital Data on CD-ROM. USDOC/NOAA 
National Geophysical Data Center, Boulder, Colorado, USA. 


<!-- Page 42 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             42 
digitized five polygons with identifiers 1 to 5. Choose the Save 
Digitized Data to a Disk File icon (an arrow pointing to the right then 
down) to save the polygons to the file PROSITES.   
 
Write down the general geographic location and identifier of each of 
your polygons to aid in the interpretation of the profiles that you will 
create later. 
 
There is one more step that we need to complete before we can create 
the time series profile. The areas that you digitized are stored in a 
vector file. To profile over time, a raster image of the sites is required. 
To create this, we will use the POLYRAS operation. 
b) 
First, use INITIAL, from the Data Entry menu, and indicate that you 
wish to copy spatial parameters from another image. Give PROSITES 
as the output file name (you can have a vector file and an image file 
with the same name, since they have different extensions) and any one 
of the monthly NDVI images as the image from which to copy. The 
output data type should be byte, the file type binary, and the initial 
value zero.   
c) 
Next, the initialized image must be updated with the polygons in the 
vector 
file 
you 
created. 
Run 
POLYRAS, 
from 
the 
Reformat/Raster/Vector Conversion menu to rasterize the polygons. 
The vector polygon file is called PROSITES and the image file to be 
updated is also called PROSITES. Display the PROSITES image with a 
Qualitative palette. You should see the 5 polygons you digitized now 
displayed in a raster format.  
d) 
The next step is to create a time series file to indicate which images 
should be analyzed and in which order. To create this, run the 
Collection Editor from the File menu. Choose File/New and choose the 
Time Series file option. Give the file the name NDVI86. Now select the 
images that should be in the time series and insert them in order. The 
list should include NDVI0186, NDVI0286, etc. Save the file and exit 
the collection editor. 
e) 
We are now ready to run PROFILE, from the Analysis/Database Query 
menu. Indicate that you wish a profile over time, choose the mean 
summary type, enter PROSITES as the image defining the sample 
spots, and NDVI86 as the time series file to be used. Press OK. 
PROFILE will then calculate and, when finished, display the profiles. 
The site number is displayed at either end of its profile line. The Y axis 
is the average NDVI value and the X axis shows the input images. 


<!-- Page 43 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             43 
1. 
Given that NDVI is closely correlated with rains, describe the rain 
regime over the 12 months of 1986 for each region that you 
selected. (Because these images are scaled NDVI data rather than 
actual rainfall data, these profiles should be interpreted 
cautiously.) 
 
f) 
Close the profile display. 
 
 


<!-- Page 44 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             44 
Exercise 9: PRINCIPAL COMPONENTS ANALYSIS 
The technique we will look at in this exercise is the most analytical of all the 
multiple comparisons we'll use in this workbook. It should also be 
recognized that it is more experimental as well. This technique has not 
received much previous research, but does appear to be quite promising in 
the abstraction of change from a sequence of images. 
Principal Components Analysis is closely related to Factor Analysis and is 
used extensively in remote sensing as a data compression technique. With 
Principal Components, a set of original image bands are used to create a new 
set of "components" such that these new components contain all of the 
original information but each is uncorrelated with all of the others. This is 
not the case with the original images where significant correlation often 
exists. The components are ordered by how much variation they explain in 
the original images. It is often the case that the first few components describe 
almost all the information in a much larger set of original bands -- hence the 
data compression. 
In our application we will use this technique for a very different purpose. 
First, we will use a variant on the normal technique by using standardized 
variables. In remote sensing, unstandardized variables are more often used. 
With standardized variables we will calculate the components based on the 
correlation matrix between bands rather than the usual variance/covariance 
matrix (thus giving equal weight to all images3). Second, we will be using a 
set of bands that actually display exactly the same thing except that they 
differ in time. As a result, the inter-image correlations will be extremely 
high. 
To explore this technique, we will use a 36-image time series of monthly 
NDVI images for Africa covering the 1986-1988 period. These images are 
called JAN86, FEB86, and so on up to DEC88, and have values ranging 
from 0 - 255.4 The ocean values have been masked (forced to zero). We will 
use Principal Components Analysis to see what we can learn about this time 
series. 
a) 
Set the data path to that which includes the data for this exercise (e.g., 
\UNITAR\C&T\AFRICA). 
                                                           
3This has exactly the same effect as running unstandardized PCA on bands that have first been converted to 
standard scores (by subtracting the mean and dividing by the standard deviation). 
4These images are from the same data set as the December images you used in some of the earlier exercises 
(AFDEC87 and AFDEC88), but have been contracted by a factor of two in order to decrease the volume of data 
for distribution. 


<!-- Page 45 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             45 
b) 
The first step is to prepare a time series file for the 36-month Africa 
NDVI data set as you did above for the 12-month global set. This file 
has already been created for you and is called AF86-88.  
c) 
Run the module TSA (short for Time Series Analysis) from the 
Analysis/Change/Time Series menu. TSA performs a standardized 
Principal Components Analysis, with a time series file as input.5 Enter 
AF86-88 as the name of the time series file.  
 
You must also enter how many components you wish to extract. It is 
possible to produce as many components as there are original images, 
in this case 36. However, it is normally only the first few components 
that may be interpreted in a meaningful way, and especially if disk 
space is limited, you may wish to extract fewer. For this exercise, 
choose to create 8 components.   
 
You must indicate the loadings option you prefer. We will use graphs 
of the loadings to help us interpret the component images. If you 
choose the DIF option, you must make the graphs in a separate 
spreadsheet program. While this takes some time, it also gives you 
control over the "look" of the graphs, the ability to combine more than 
one component loading pattern in the same graph, etc. Choosing the 
Write IDRISI Profile Files option allows you to view the graphs 
immediately with the IDRISI module PROFILE. While this doesn't 
allow you to manipulate the graphs, it is a quick way to produce and 
view the graphs entirely within IDRISI. Choose the Profile Files option 
for this exercise. 
 
Accept the default of storing the results as integer component images. 
Standardized principal components are usually written as floating point 
real numbers, but to save disk space (and accept some loss of 
precision), it is common to write the components as integer images. 
The results are stored as rounded integers after multiplication by 100. 
 
Finally, enter AF for the output prefix for the component images. Click 
OK. 
 
The components will then be calculated and written. Be patient, this 
will take some time.  
d) 
The first thing we will look at is the graph of the percent variance 
explained by each component. This has been stored in a profile file 
                                                           
5Unstandardized Principal Components Analysis is available through the module PCA. Standardized is also 
available in the PCA module for up to 12 input images. The TSA module can process a time series of up to 256 
images. 


<!-- Page 46 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             46 
called AFEIGEN. Use PROFILE, from the Analysis/Change/Time 
Series menu with the option to Redisplay Profile. Choose AFEIGEN as 
the profile to be displayed and press OK. The graph shows the percent 
variance of the original 36-image set that is explained by each new 
component. Even though you chose to write only 8 component images, 
the eigenvalues for all 36 components were calculated and are shown.  
As you can see from the graph, the percent variance explained drops very 
rapidly as we go to higher-numbered components.  
e) 
To examine the actual values, open the profile in EDIT. Open EDIT 
from the Data Entry menu and choose the file AFEIGEN.IPF. The 
component numbers begin on the fifth line in the left column and the 
percent variance explained by that component is shown in the right 
column. Component 1 explains 91.69 percent of the variance (with 
rounding), component 2 5.05 percent, component 3 0.96 percent and so 
on. By the time we reach component 8, only 0.11 percent of the original 
variance is explained by that component.  
It may seem that these later components explain such small amounts of the 
original variance that they are not worth examining. However, subtle but 
important patterns are often hidden by larger patterns, and the only way to 
uncover them is by removing those larger patterns. You can think of this as 
being analogous to peeling off layers of an onion. With each successive 
component, we peel off patterns that explain less and less of the total 
variance in the original data set. We can continue to peel off layers until the 
patterns are no longer useful or meaningful to us.  
f) 
Now display the first component image, AFCMP1, using the User-
defined palette CMP, autoscaling and a legend.  
Note that the first component looks very much like the original images. This 
component image explains most of the variance of the original data set. It 
thus contains the typical or characteristic vegetation pattern regardless of the 
season. It also suggests that the majority of the variation between images is 
that which occurs spatially -- not an unreasonable conclusion. The image is 
telling us what we already know -- that NDVI tends to be high in the forested 
areas of Africa and low in the desert areas. 
g) 
Now use PROFILE to examine the component loadings for the first 
component image. Choose to redisplay a profile, and enter AFPR1 as 
the file name. You will see the loadings of each of the original 36 
images on component 1. The loadings tell us how well the original 
images correlate with the component image. Note the scale of the Y 


<!-- Page 47 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             47 
axis. In this case, while there is some variation, all the input images 
correlate extremely well with component 1 (greater than 0.92, where 
1.0 is perfect correlation). 
h) 
Next display the second component image, AFCMP2, again with the 
User-defined palette CMP, autoscaling and a legend. Because the ocean 
areas were masked out of the original 36 images, the ocean value in this 
and all subsequent component images represents areas of no change, 
and thus serves to divide the positive change areas and the negative 
change areas. Keep this in mind when looking at the component 
images. The ocean value may not always be the middle color in the 
legend. With the CMP palette, dark brown-red colors indicate areas of 
high negative change, while dark green colors indicate areas of high 
positive change. 
i) 
Now use PROFILE to look at the loadings for this component. The 
values file is called AFPR2. Note that the scale on the Y axis is 
considerably different than it was for component 1. Here correlations 
range from -0.28 to 0.36. Recall from AFEIGEN that this component 
explains 5.05 percent of the variance of the 36-image set. 
1.  
How many peaks occur per year? In which months do the peaks 
occur? (Note that the tick marks along the X axis correspond to 
the individual input images in the order they were listed in the 
time series file.)  
 
2. 
Remember that the components are perfectly uncorrelated with 
each other. If the first component describes the "most typical" 
pattern, what would be perfectly uncorrelated with the typical? 
 
The second component is the first change component. Since the components 
are ordered in terms of the variance explained, it thus explains the greatest 
degree of difference between the images as a group. Interestingly, the 
loadings indicate a winter/summer pattern. It would appear, then, that the 
greatest difference from the typical pattern shown in component 1 is that 
produced by the seasons summer and winter. Remember, this is the most 
important pattern remaining after we have removed the geographic pattern of 
NDVI described by component 1. 


<!-- Page 48 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             48 
The input images with high positive correlations in the loadings are those 
that experience a positive change in NDVI in the high value areas of the 
component 2 image (dark green if you are using the CMP palette), and a 
negative change in NDVI in the low value areas (dark red-brown using the 
CMP palette). Those input images with strong negative correlations 
experience the opposite. This tells us that the band across the Sahel 
experiences a seasonal increase in NDVI in August/September and a 
seasonal decrease in January/February/March. The Southern Africa region 
experiences the opposite, increasing NDVI in January/February/March and 
decreasing in August/September. 
j) 
To confirm this interpretation, display any one of the September 
images. Notice how the image has a pattern of active vegetation across 
the Sahel, corresponding to the pattern shown in the component 2 
image. Next display a February image. Here the active vegetation zone 
is in the Southern Africa region.   
k) 
Now analyze the third component by displaying the component image, 
AFCMP3, with the CMP palette and its profile, AFPR3, with 
PROFILE. Recall from AFEIGEN that this component explains 0.96 
percent of the variance. 
4.  
What pattern do you see in the loadings for this component? What 
is your interpretation of the pattern shown? 
 
l) 
Using the methods outlined above, examine each of the remaining 
components and try to develop an explanation for each component 
pattern. This may be difficult, particularly if you are not familiar with 
the climatic regimes of Africa. Do your best, then compare your 
interpretations with those given below.6  
 Component 3, like component 2, shows an annual cycle, but this time it 
indicates areas that undergo strong changes in the late spring7 and autumn 
periods. The component 3 image shows quite prominent positive and 
negative anomalies south and north of the central equatorial forest region. 
These areas experience maximum vegetation peaks in the late fall and late 
spring respectively, as a result of the coincidence of the sun's latitudinal 
position and the rainy season.   
                                                           
6The interpretation of the components given here is adapted from Eastman and Fulk, 1993. The data set used in 
this exercise is a contracted version of the data used in that study. The results are quite similar. 
7Because the study area spans the equator, seasonal terms (winter, summer, etc.) for the northern hemisphere have 
been arbitrarily adopted for this discussion. 


<!-- Page 49 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             49 
In addition, the image shows a quite intriguing positive anomaly across the 
Sahel and into the Ethiopian highlands. The pattern in the Ethiopian 
highlands is easily explained -- the area normally experiences wet and dry 
periods at these times. However, the interpretation of the pattern in the Sahel 
is not so obvious. The late autumn (the time at which the positive anomaly is 
strongest) is normally a time of significant decrease in biomass, yet the 
image for component 3 indicates that the vegetation index is abnormally high 
for this time of year. This is also the time of the Harmattan winds -- a 
prevailing wind pattern out of the Sahara that leads to significant amounts of 
dust in the Sahel. Although further data would be needed to confirm this, the 
evidence in the data suggests that atmospheric dust may be leading to a 
greater NDVI measurement than anticipated. (The greater scattering of the 
shorter red wavelengths compared to the infrared wavelengths would 
produce a larger NDVI measurement than expected.) 
 The component 4 loadings graph shows a pronounced and consistent semi-
annual sequence. The component image shows that this component 
illustrates the regions subject to a double precipitation maximum (two rainy 
seasons per year) due to the double-crossing of the Inter-Tropical 
Convergence Zone. It is the positive areas of the component image (green 
with the CMP palette) that experience the double rainy seasons. 
 Components 5 and 6 are particularly interesting. The graph of loadings for 
component 5 shows a progressive upward trend over the three-year period. 
The image of component 5 indicates a high positive anomaly in desert areas 
such as the Sahara and Kalahari, and the lakes of East Africa. Clearly this is 
illogical since it suggests that desert and water areas are increasing in NDVI 
over time. As indicated in Tateishi and Kajiwara (1992) the NOAA-9 
satellite experienced a progressive delay in the time of equatorial crossing 
(from 14:20 in December 1984 to 16:10 in November 1988), leading to 
successively shallower solar angles and hence longer atmospheric paths. 
Tateishi and Kajiwara (1992) state that the effect of this is to diminish 
through scattering the shorter red wavelength reflectances more than the 
longer infrared wavelength reflectances. As a result, the NDVI would appear 
to increase in these areas. Component 5 has thus detected a known and 
significant false trend in the NDVI data.8 
 In addition to the systematic trend in component 5, the loadings also show a 
somewhat irregular semi-annual cycle such as that found in component 4. 
The loading pattern appears to be a composite of the cycles associated with 
                                                           
8It is interesting to note the drop at the end of the sequence back to approximately the zero correlation level. The 
majority of the November 1988 data and all of the December 1988 data were actually derived from NOAA-11, not 
NOAA-9. 


<!-- Page 50 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             50 
an annual cycle in the Sahara and the semi-annual cycle associated with the 
double precipitation maximum of the lakes of equatorial Africa.  
Component 6 would also appear to relate to this sensor effect. As indicated 
by Tateishi (personal communication, 1992) the progressive drift in the 
NDVI output has the effect of decreasing the range of NDVI in forested 
regions. This is illustrated by the decreasing amplitude of the cyclic pattern 
of loadings on component 6. The semi-annual cycle is typical of that 
associated with the double precipitation maximum of equatorial forest areas 
(such as we saw in component 4), and the amplitude is clearly decreasing. 
Similarly, the component image shows a strong negative anomaly in heavily 
forested regions of the continent.  
 The analysis so far shows that after the general geographical and major 
seasonal effects, the next major agent of variability in the NDVI data over 
the three-year period was system-related variability in the output of the 
AVHRR-derived index itself. It should be noted that once a change 
component has been created, the effects of that component are then held 
constant as subsequent components are calculated (Johnston, 1980, 139-
141). To the extent that components 5 and 6 are able to describe these sensor 
system effects, later components will be free of their influence. 
 Components 7 and 8 are also of considerable interest. Both would appear to 
relate to El-Niño/Southern Oscillation (ENSO) events spanning the 1986-88 
period. Late 1986 and 1987 experienced a pronounced ENSO warm phase, 
followed in 1988 by a sharp transition to an ENSO cold phase (WMO, 
1989). ENSO warm phases are typically associated with drought in Southern 
Africa and enhanced precipitation in equatorial East Africa (WMO, 1984, 
1987, 1989). The Southern Africa ENSO pattern may be seen in the images 
of components 7 and 8 in the negative value areas (red-brown using the CMP 
palette). Similarly, the loading charts for these components show positive 
correlations with 1987 and negative correlations with 1986 and 1988.  
It would appear that the two components show the spatial progression of the 
drought. For example, in component 7, with a peak correlation in early 1987, 
the area most strongly affected in Southern Africa is Botswana. However, in 
Component 8, with a peak correlation in late 1987, the area most strongly 
affected has moved towards the east coast. As noted in WMO (1989) the 
pattern for equatorial East Africa did not show a typical ENSO pattern 
during this particular ENSO episode. We see this in the more typical moist 
pattern for East Africa in component 7 giving way to a drier pattern in 
component 8. 


<!-- Page 51 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             51 
 It would appear from the above illustration that the ability of Standardized 
Principal Components to uncover significant change events over long time 
series is very strong. The ENSO-related precipitation patterns represent the 
most significant anomalies to take place over Africa during the 1986-88 
period. Not surprisingly, these were lower in magnitude than the effects 
attributable to seasonal changes. This technique allowed us to essentially 
remove those larger change events in order to uncover subtle patterns of 
interest.   
It is also interesting that the procedure picked up significant anomalies in the 
output of the sensor system itself, and that these were also seen to be of 
greater magnitude than the ENSO events. However, it should be noted that 
components are effectively area weighted. The sensor drift effect is in fact 
quite small but affects broad areas of the image (particularly the Sahara). The 
ENSO effects occupy substantially less area but have a dramatic effect on 
natural ecosystems. 
This analysis was stopped with the eighth component. It is worth noting, 
however, that no clear guidelines exist for when to stop an analysis. In 
general, component images for high-numbered components show patterns 
that become more and more broken up and are less easily interpreted. Spatial 
autocorrelation (the tendency of neighboring cells to have similar values) 
tends to decrease steadily through the later components. (The IDRISI module 
AUTOCORR may be used to calculate autocorrelation.) 
In PCA, the strength of a component (as reflected both in the eigenvalue and 
in the range of loadings on that component) will be determined by both the 
magnitude of the variability it explains and the area over which that 
variability occurs. Thus change elements in time series analysis will be area 
weighted. Small magnitude changes may come out in early components if 
they affect large areas. Conversely, large effects may come out in later 
components if they occupy only a small portion of the area analyzed. Thus it 
would not be unreasonable to examine minor components (such as those 
beyond component 8 in this analysis) if very localized effects were of 
interest. It should be noted, however, that limiting the study area to the area 
of interest may simplify the interpretation of the analysis. So, for example, if 
you are interested only in the West Africa region, you should not use input 
images covering the entire continent. 
m) While you chose to write only 8 component images, values files of the 
loadings for all 36 components were produced automatically. Use 
PROFILE to examine some of the loadings patterns for the higher-
numbered components. Note the low correlations and the more sporadic 


<!-- Page 52 -->
CHANGE AND TIME SERIES ANALYSIS                                                                                             52 
nature of the graphs, usually with one or two images correlating more 
strongly than the rest.  
n) 
To allow you to examine some of the higher component images without 
having to extract them yourself, two high-numbered component images 
have been included in your data set. These are called COMP26 and 
COMP36 and correspond to components 26 and 36. Display these 
images. Note how much more broken up the patterns are in these 
component images than they were in the earlier components. In later 
components, very localized events and random noise are all that 
remains after so many of the larger patterns have been removed. 
Standardized Principal Components Analysis would thus appear to be a 
strong tool for the analysis of anomalies and trends in long time series data. 
It is clearly very effective in isolating periodic seasonal effects. However, it 
is equally effective in isolating trends in value and variability and isolated 
anomalous events. Given our general lack of techniques for the abstraction 
of significant change events in long time series image data, the technique 
should prove to be a major tool in the areas of remote sensing and GIS. 
 
