# Introduction

> Source: `IDRISI Tutorial Data\Unitar\C&T\Workbook\Introduction.pdf`

---

<!-- Page 1 -->
UNITAR/GRID
Explorations
in
Geographic
Information
Systems
Technology
Vol 1
Change
and
Time
Series
Analysis


<!-- Page 2 -->
 
 
United Nations Institute for Training and Research 
Explorations in Geographic Information Systems Technology 
 
Volume 1 
 
 
 
CHANGE and TIME SERIES ANALYSIS 
Second Edition 
 
 
 
J. Ronald Eastman, Jean E. McKendry, and Michele A. Fulk 
 
Clark Labs for Cartographic Technology and Geographic Analysis 
Clark University, Worcester, MA 01610 USA 
 
 
 
Revision, May 1995 
Compatible for use with Idrisi for Windows 
 
Revision, February 2000 
Compatible for use with Idrisi32 
 
© 1991, 1994, 1995, 2000 UNITAR 
Palais des Nations 
CH-1211 Geneva 10, Switzerland 


<!-- Page 3 -->
 
Change and Time Series Analysis                                                                                                                                         ii 
Revision Notes 
Notes to the Second Edition 
This volume, originally printed in 1991, was revised and re-printed in 1994. The exercises and data 
were originally prepared for use with Version 3.x of IDRISI. This revision incorporates changes to the 
text and data to facilitate its use with Version 4.x of IDRISI. An expanded discussion of the use of the 
Kappa Index of Agreement statistic and information about new research results since 1991 in the area 
of Principal Components Analysis were added to the Review section. Some of the exercises were 
substantially re-written, both to accommodate new software capabilities and to better explain the 
methods being illustrated. Answers to the questions in the exercises were also added as an appendix at 
the end of the workbook. 
The authors would like to express their sincere thanks to Dr. David Rossiter and Mr. Antonio Jimenez, 
both of Cornell University, for their thorough review and comments on the revised text. 
Michele Fulk, Revision Editor 
August 1994  
Revision Notes, May, 1995 
This volume was revised in May, 1995 to be compatible for use with the IDRISI for Windows GIS 
software. The content of the volume is exactly the same as that of the previous version, except that 
specific references to IDRISI in the review paper were modified to reflect changes in IDRISI for 
Windows where appropriate, and instructions for operating the GIS in the exercises are given for 
IDRISI for Windows rather than IDRISI for DOS. The continuous display of time series exercise was 
also removed. No other changes have been made in this revision. 
Michele Fulk, Revision Editor 
May 1995 
Revision Notes, February 2000 
This volume was revised in February, 2000 to be compatible for use with the IDRISI32 GIS software 
and for distribution in electronic format. The content of the volume is exactly the same as that of the 
previous version, except that specific references to IDRISI in the review paper were modified to reflect 
changes in IDRISI32 where appropriate, and instructions for operating the GIS in the exercises are 
given for IDRISI32. The editor would like to thank Jessica Cook for her invaluable assistance.  
Michele Fulk, Revision Editor 
February 2000 


<!-- Page 4 -->
 
Change and Time Series Analysis                                                                                                                                         iii 
INTRODUCTION 
 
The droughts of the 1980's in the African Sahel and the widespread destruction of rainforest vegetation 
in South and Central America have provided dramatic illustrations of the fact that we live in a constantly 
changing world. Whether natural or human-induced, environmental change can have profound effects. 
With ever-increasing populations and the consequent need to extend agriculture into increasingly 
marginal environments, even fairly minor changes can have profound consequences. 
Fortunately, at a time when we have become increasingly vulnerable to environmental change we also 
have access to new technologies that offer promising avenues for the monitoring of change -- 
Geographic Information Systems (GIS) and Remote Sensing. With Remote Sensing and satellite 
platforms we have an unprecedented ability to collect synoptic environmental data on a continuing and 
regular basis. Indeed, we are now seeing the development of substantial time series data sets on 
variables such as vegetation and rainfall (Kineman et al, 1990; Justice, 1986). With GIS we have the 
technology to process these data sets, in digital form, to provide rapid and consistent measurements of 
change and environmental trends. The scale-free registration procedures and broad analytical techniques 
of GIS offer a range of approaches, and may be used, for example, to analyze the relationship between 
change and agricultural productivity or the projected effects of current trends at some later date. 
Despite this promise, however, change and time series analysis techniques are not well developed. 
Perhaps the most extensive work has been undertaken in the field of Remote Sensing (see Singh, 1989 
for an excellent review). Most of these have focused on the problem of identifying change in 
uninterpreted imagery. However, in almost all cases the procedures are general to any form of 
quantitative spatial imagery. Thus they may equally be applied to the broader range of data that are 
encountered in GIS. 
This volume represents an attempt to summarize the current status of change and time series analysis 
techniques, the range of problems encountered and to suggest some new avenues of analytical inquiry. 
Change is not a simple phenomenon to detect. While differences from one time to another are readily 
measured, the more substantial issue is that of isolating true change from normal environmental variability 
and artifacts of the measurement process. Additionally, the effective and efficient measurement of trends 
or significant departures from typical profiles in time series data sets can provide a considerable 
challenge to the environmental manager. Indeed, experience has shown that there are no standard 
techniques that are always appropriate for change and time series analysis. Rather, it is important to 
develop a suite of techniques that can be used to approach this inescapably analytical process. 
Although most of these techniques also apply to vector Geographic Information Systems, the discussion 
here will focus on raster techniques. The reason lies with the importance of remotely sensed images. 
Remote sensing offers one of the most inexpensive technologies for long-term environmental monitoring. 
We are now beginning to see the archiving of extensive time series data sets at regional, continental and 
global scales. These offer an unusual glimpse into the dynamic character of the world around us. 


<!-- Page 5 -->
 
Change and Time Series Analysis                                                                                                                                         iv 
The workbook is divided into two primary sections. In the first, a review of change and time series 
analysis techniques is presented. In the second, a set of exercises is presented to allow each of these 
techniques to be explored. They were developed using the IDRISI geographic analysis system and 
make reference to specific IDRISI operations. However, many of the capabilities provided by IDRISI 
also can be found in other systems. Every effort has been made to explain the fundamental logic of the 
analyses for those using other systems, particularly where specific IDRISI operations may not be found 
in other systems. 
The exercises are accompanied by data sets in IDRISI format on CD. See the Using This Workbook 
section for installation instructions.  
This workbook has been designed to accommodate flexible training and educational needs. You may 
wish to read the overview first and then try the exercises. Or, you may want to begin with the exercises 
and refer to the paper when you have questions. Either way we would appreciate your comments. If 
you have comments concerning the approach used to introduce these topics, or suggestions for new 
techniques that should be included, please contact the Clark Labs. In particular, we are especially 
interested in example applications (including digital datasets) that can be used to demonstrate the 
concepts covered. 
It should be noted that this volume was submitted for peer review. The authors would like to thank the 
following individuals for their kind offer of time and thoughtful comments: 
 
Claude Collet, Universite de Fribourg, Switzerland 
John Geddes, University of Waterloo, Canada 
Hubert George, Centre de Suivi Ecologique, Senegal 
Stephen Gold, United Nations Institute for Training and Research, Switzerland 
Michael Goodchild, National Center for Geographic Information and Analysis, University of 
California, Santa Barbara, USA 
Galen Hart, United States Department of Agriculture, USA 
Heinrich Hasenack, Institut fur Geographie, Westfalische Wilhelms-Universitat Munster, Germany 
Timothy Kittel, Colorado State University, USA 
Nancy Obermeyer, Indiana State University, USA 
Tristan Palmer, Rutledge Press, United Kingdom 
Joseph Piwowar, University of Waterloo, Canada 
Ashbindu Singh, United Nations Environment Programme, Global Resource Information 
Database, Kenya 


<!-- Page 6 -->
 
Change and Time Series Analysis                                                                                                                                         v 
Benhaz Zand, United Nations Environment Programme, Global Resource Information Database, 
Switzerland 
 
The authors would like to extend a very special thanks to the many people involved in the IDRISI 
Project at Clark University who contributed substantially to the testing, editing and publication of this 
volume. In particular, thanks are extended to: 
 
Lee Thomson, who undertook the initial editing and page design and coordinated the peer review 
process, 
Anne Gibson, who designed the series covers and consulted on the page layout, 
Diane Denner and Michele Fulk, who did extensive testing on the exercises, and 
Wendy Blizard Eldredge, who helped with the final edit. 
 
Finally, the authors would like to thank the professional staff of the UNITAR European Office and 
UNEP/GRID at the Nairobi and Geneva nodes. Their assistance was particularly valued -- particularly 
Nassrine Azimi, UNITAR Environmental Programs Officer, for her encouragement and assistance in the 
development of this series. 
 
Ron Eastman, Jean McKendry 
Worcester, November 1991  
