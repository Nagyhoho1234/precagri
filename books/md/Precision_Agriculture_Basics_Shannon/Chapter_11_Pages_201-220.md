# Pages 201-220

*Source: Precision Agriculture Basics (Shannon), pages 201-220*

200
values while categorical variables contain a finite 
number of distinct groups, for example, treated vs. 
untreated. The type of response variable will help 
to choose the appropriate data analysis technique.
The second step is to check the data distribution. 
This can be done by calculating the skewness or 
symmetry of distribution and kurtosis values or 
measure whether data have heavy tales or light tails 
relative to normal distribution. Plotting histograms 
(using a spreadsheet) or box plots (using statistical 
software packages) of the variables of interest will 
indicate whether data are normally distributed 
with a symmetrical bell shaped curve. Most of the 
yield data does not fall perfectly within a normally 
distributed bell shaped curve. Data transformation 
or selecting other distributions should be consid-
ered if data are not normally distributed, which 
is common for data from fields with large spatial 
variability. Other distributions should be used for 
count data (nonnegative integers), categorical or 
binary data, maximum or minimum values, and 
for bounded data such as ratios and percentages.
When analyzing data, it is best to use an appropri-
ate statistical package such as SAS, R, or JMP. Please 
consult professionals for writing the appropriate 
codes and extracting relevant output statistics.
Two Treatment Comparisons
When analyzing experiments with two treat-
ments, the observed differences between two 
treatments should be compared with differences 
likely produced by random chance. This distribu-
tion is called the random noise distribution and 
shows what would happen if the null hypothesis 
was true. The p-values are used to provide the evi-
dence needed to reject or accept the null hypothesis.
The p-value, a number between 0 and 1, indicates 
the probability of a statistical difference between 
the treatments. If p-value is extremely small, then 
the difference was likely caused by the treatments. 
The probability of a significant difference decreases 
with increasing p-values.
The meaning of the p-value must be interpreted 
with reference to the sample size. A general clas-
sification of p-values in terms of the evidence of 
statistically discernible yield difference includes: 
> 0.10, no evidence of significant yield difference; 
0.05 to 0.10, some evidence of significant yield dif-
ference;< 0.05, strong evidence of significant yield 
difference.
With a given amount within-field variability, 
increasing the number of replication improves the 
ability to detect differences. A nonsignificant effect 
has two potential meanings: either there was no 
treatment effect or the effect was undetectable due to 
the relatively large variability or too few replications.
No Significance Difference Example (Fig. 13.8): 
A foliar fungicide trial with six replications com-
pared a fungicide (red) and with an untreated 
control (blue). The null hypothesis stated that the 
yields for both treatments were statistically simi-
lar, or that the yield difference between the two 
treatments equals zero. The average yield response 
from the fungicide was 3.1 bushels per acre. The 
percentage of samples with less than and more 
than 3.1 bushels per acre yield difference in the 
distribution of random noise indicates that the 
calculated p-value was 0.36. This means that it is 
Fig. 13.7. Example of detecting nonsignificant yield 
difference (a = 0.10) between two treatments using a 
randomization test. The p-value is the probability of a 
yield difference as extreme as the observed yield differ-
ence (i.e., plus or minus 3.1 bushels per acre) given that 
the null hypothesis is true. The randomization or distribu-
tion of random noise shows potential yield differences 
when the null hypothesis is true; yield differences are 
likely due to random chance.


---

201
unlikely that the two treatments were different. A 
p-value greater than 0.10 means that yield response 
was not statistically significant, so the null hypoth-
esis would not be rejected. 
Significant Difference Example (Fig. 13.7): For this 
on-farm trial, a foliar fungicide was compared with the 
untreated control. The null hypothesis was that yields 
for both treatments were similar. In this example, the 
observed yield response was 2.3 bushels per acre.
The percentage of samples with less than and 
more than 2.3 bushels per acre in the distribu-
tion of random noise is 10%, so the calculated 
p-value is 0.10. Although the yield difference was 
less than the 3.1 bushels per acre in Example 1. In 
this case, the null hypothesis was rejected because 
the difference between the two treatments was 
statistically significant.
Paired t test for Two-Treatment Trials
An alternative for the randomization test is a 
paired t test, which can be calculated in Microsoft 
Excel. Paired t tests are based on the same statisti-
cal logic as the randomization test above.
Multiple Treatment Comparisons
The randomization test or paired t test are more 
difficult to use when on-farm trials have more than 
two treatments. In this case, a multiple treatment 
comparison such as the least significant difference 
(LSD) test can be used. The LSD test is one of the 
most commonly used test statistics in agronomic 
studies. The basic idea is to generate a number 
that will indicate whether the treatment difference 
meets a threshold of significant difference or not. 
When displaying these differences, a value called a 
LSD can be provided, or two means will have dif-
ferent letters next to the value such as the letters 
“a”, “b”, “c” next to a data value. If the difference 
between the two means is greater than the LSD 
value, then the two means are statistically different.
A word of caution with the LSD test is that it 
should only be used when at least one pair of treat-
ments is significantly different. Otherwise, the test 
may claim significant yield differences when none 
are present. There are many tests like LSD; each can 
potentially produce different statistical inferences.
Multiple Treatment Comparison Example (Fig. 
13.9): Four rates of nitrogen- 100, 150, 200, and 250 
lb nitrogen per acre are compared in this on-farm 
trial. By calculating the LSD values at 10% signifi-
cance level (a = 0.10), yield differences among the 
three lowest nitrogen rates (all three of the 100, 150, 
and 200 lb nitrogen per acre have different letters 
such as “a”, “b”, and “c”) are statistically discern-
able while the yield difference between the two 
highest nitrogen rates (200 and 250 lb nitrogen per 
acre) are not statistically discernable.
If statistical analyses are conducted for individ-
ual trials, it is important to show not only p-values 
for the statistical tests but also the effect size (aver-
age yield differences, treatment means), confidence 
intervals for the means and within- and across-
treatment variability values.
Fig. 13.8. Example of detecting significant yield difference (a = 0.10) between two treatments using a randomization 
test. The p-value is the probability of a yield difference as extreme as the observed yield difference (i.e., plus or minus 
of 2.3 bushels per acre) given that the Null hypothesis is true. The randomization or distribution of random noise shows 
potential yield differences when the null hypothesis is true: yield differences are likely due to random chance.


---

202
Analysis of Multilocation Trials
While analyses are often focused on individ-
ual on-farm trials, a greater benefit is gained from 
analyses of data from multiple locations. Similar to 
individual trials, observations from multilocation 
trials can be analyzed using a randomized com-
plete block design (RCBD) or split-plot design. More 
information is available earlier in this chapter.
During the analysis of multilocation trials, it is 
necessary to define the population or area of infer-
ence and identify whether the factors tested should 
be treated as fixed or random effects. The fixed 
effects are those where the treatments are fixed (for 
example, rates of lime application, rate of chemi-
cals or type of tillage). Random effects are those 
where the treatments are not fixed. For example, 
random effects might include trial locations, years 
(especially in drier climates), multiple observations 
(called subsamples) from individual plants (plant 
leaves, stems, or roots), individual soil cores, or 
yield monitor observations.
Multilocation Analysis Example (Table 13.5): 
Multilocation on-farm trials where soybeans were 
planted in 30-incg rows were compared with soy-
beans planted in 15-inch rows. The last column of 
Table 13.5 shows the statistical inferences for testing 
the null hypothesis that yield difference between 
the two row spacings was zero.
A more useful analysis is to express field-level 
and across field-level mean yield responses as ran-
dom effects using normal distributions, each with 
its own mean and standard deviation or vari-
ance. The fifth, 10th, 50th (median), 80th, and 90th 
percentiles of these yield response distributions 
Fig. 13.9. Example using the least significant difference (LSD) test for identifying significant yield differences between 
treatments with four nitrogen rates and estimating economic optimal rate (EOR) of nitrogen fertilization and its confi-
dence interval for the quadratic response function (data provided by Indiana InField Advantage in 2013).
Treatment
Yield
lb N/acre
bu/acre
100
164
150
200
200
207
250
208
lsd 0.05
5.2


---

203
will then be calculated. Confidence intervals that 
include zero or negative values indicates that there 
is little evidence for a significant yield difference. 
For the same confidence level, that is,  90%, the nar-
rower the confidence interval, the more likely that 
the true value will fall inside the specific range. In 
general, a 90% confidence interval is narrower than 
80% interval.
Pooling Across Fields Example (Table 13.6)
The same trials comparing 15-inch vs. 30-inch 
soybean row spacing are analyzed by partially 
pooling or sharing information across trials. For 
trial A, there is an 80% chance that the true field-
level mean yield response of 15-inch row spacing 
vs. 30-inch row spacing will fall between 0.6 and 9.6 
bushels per acre and a 90% chance that it will fall 
between 0 and 11.1 bushels per acre. When pool-
ing information across trials, two of the six trials 
have 90% confidence intervals that do not include 
zero, suggesting some evidence of a discernable 
yield difference between treatments with 15-inch 
and 30-inch row spacing. However, the mean yield 
response of 1.6 bushels per acre for the “across-field 
level” is less meaningful since the 90% interval 
includes a negative value.
Summarizing Data
Use Metadata and Research Databases
To interpret field data, information about the 
data collected is needed. Metadata is information 
that describes how the data or experiments were 
conducted, details about calibration, extent and 
severity of the problem, details about what and 
when the treatments were applied, and who con-
ducted the soil and plant analyses.
Metadata helps to interpret the data. For exam-
ple, foliar disease levels, climatic conditions, plant 
growth stage, seeding and germination rates, 
estimated yields, and leaf area can help explain 
yield differences between fungicide treatments. 
Table 13.6. Percentiles of distributions of yield responses from six on-farm replicated strip trials with soybean row 
spacing treatments of 15-inch vs. 30-inch conducted in Iowa in 2014.‡
Trial designation
Adjusted 
standard 
deviation†
Adjusted yield response for different quantiles
fifth
10th
50th
90th
95th
Bushels per acre
Within-field level
Ay
3.0
0.0
0.6
3.5
9.6
11.1
B
1.0
0.1
0.4
1.7
3.1
3.4
C
2.4
-0.1
0.2
3.0
5.7
7.6
D
1.4
-2.3
-1.9
0.1
1.6
2.2
E
1.1
-0.2
0.1
1.5
3.0
3.3
F
1.7
-2.7
-2.0
0.2
2.1
2.7
Across-field level
2.9
-0.6
0
1.6
4.0
5.4
†These summaries were estimated using hierarchical analyses, where mean and standard deviations for the two dif-
ferent levels were modeled as common random distributions.
‡Trial A had hail damage during the summer that may have affected yield response.
Table 13.5. Summary of on-farm replicated strip trials comparing 15-inch and 30-inch soybean row spacing in Iowa in 2014.
Trial designation
Number of 
replications
Mean yield 
response
Standard 
deviation
Randomization test
bu acre-1
p-value†
Evidence of significant 
difference
A
26
9.3
4.0
0.0001
strong
B
3
1.9
1.2
0.24
no evidence
C
3
4.8
3.0
0.25
no evidence
D
3
-1.0
1.5
0.50
no evidence
E
4
1.6
1.3
0.25
no evidence
F
4
-1.1
2.1
1.0
no evidence
Pooled
–
2.6
2.0
–
–
† p-values from a randomization test; no-evidence of statistically significant yield difference if p-values > 0.10; some 
evidence, 0.01–0.10; strong evidence, p-value < 0.01.


---

204
Connecting the dots in this example could lead to 
developing a decision-making tool (e.g., excessive 
rainfall in July may lead to more disease which 
may lead to the increased yield difference between 
treatments) instead of simply providing unex-
plained yield observations.
Combining metadata with other layers of informa-
tion and variables related to each on-farm trial can 
lead to the development of research databases. There 
are many potential benefits of utilizing research data-
bases in statistical and economic analyses.
Economic Analysis
In addition to statistical analysis, it is important to 
consider the economic and practical significance of 
research findings. Economic considerations are impor-
tant because statistically significant yield increases do 
not necessarily mean higher profits. Thus, if the yield, 
grain price, and costs of inputs are known, break-even 
yield response, economic optimum rate, economic return, 
return on investment (ROI) values can be calculated.
In general, many inputs in crop production 
including application, seed treatments, fungicides, 
insecticides, micronutrients among others range in 
cost between $10 to $20 per acre (Table 13.7). Keep 
in mind that all costs need to be factored into the 
analysis. For example, with a cover crop seeded by 
an airplane, the cost of a fixed-wing aircraft appli-
cations might be $10 per acre and the cover crop 
seeds might cost $30 per acre. The total cost of 
seeding the cover crop would be $40 per acre.
The break-even yield response is a yield value needed 
in bushels per acre to equal the costs of the treatment.
Break-even yield response = cost of the input ($/
acre)/price of unit of yield ($/bu) 	
	
[1]
• For example, the breakeven yield response 
to cover the additional cost of $20 per acre in 
corn production is 20($/acre)/4 ($/bu) = 5 bush-
els per acre
• The farmer needs to grow at least 5 bushels 
per acre higher yield to justify the cost of the 
treatments ($20/acre).
The economic return (i.e., profit) can be esti-
mated using formula 2.
Economic Return ($/acre) = [Yield (bu/acre) x Grain 
Price ($/bu)]– Input Cost ($/acre)	
	
 [2]
Return-on-Investment (ROI) is percentage of mon-
etary gain in yield relative to the input cost per acre.
ROI = 100 ×Economic Return ($/acre)/Input Cost 
Per Acre ($/acre) 	
 	
	
	
[3]
ROI Example (Table 13.6):
• two soybean row spacing (15-inch vs. 30-inch)
• the adjusted across-field median yield re-
sponse of 1.6 bushels per acre
• the average ROI to the 15-inch row spacing was 44%
• Economic return = [(1.6 bu/acre×$9/bu)-$10/
acre = $4.40/acre
• The ROI is 100 × 4.40/10, considering a $9 per 
bushel soybean price and $10 per acre addition-
al cost to use a 30-inch planter to drive across 
a field twice to plant 15-inch rows. In this case, 
the ROI will be much lower if the farmer has to 
invest in a new 15-inch row planter.
It may be useful to estimate how to maxi-
mize the economic return per unit of area. To do 
so, the relationship between yield and input is 
often expressed as a production function or yield 
response curve. Calculating the maximum eco-
nomic return per acre is then done by estimating 
the slope of the production function and making 
Table 13.7. Estimated cost of inputs and their application for calculating the break-even yield response in on-farm research.
Input
Cost per acre†
Ground application
$10
Aerial application
$15
Insecticide
$10
Fungicide
$10–15
Micronutrient
$5–15
Seed treatment (insecticide plus fungicide)
$8–20
Herbicide
$8–20
Plant growth stimulators
$5–20
Variable-rate fertilizer or lime prescriptions
$5–20
Cover crop seeds
$15–30
†These are estimates. Actual values will vary from year to year and by location. Use values as accurate as possible 
when doing economic analyses.


---

205
the slope equal to the ratio of unit of input cost to 
unit of crop price. The steeper the slope, the greater 
yield response per unit of input. The optimal rate 
indicates a point on the response curve where mar-
ginal return is equal to the marginal cost.
Economic Optimal Rate Example (Fig. 13.9): For 
the on-farm trial with four nitrogen (N) rates from 
Indiana, the economic optimal rate was estimated 
as 197 lb N per acre, considering that 1 lb of N costs 
$0.50 and 1 bushel of corn has a value of $4. A 90% 
confidence interval indicates that the true eco-
nomic optimal rate (EOR) would fall between 188 
and 216 lb N per acre at least 90% of the time.
To help farmers make better management deci-
sions, data from multi-location on-farm trials can 
be used to extrapolate the observed yield responses 
for a broader area of interest. This type of analysis 
involves estimating risk, and it considers the whole 
distribution of potential yield responses under dif-
ferent soil conditions and weather scenarios.
Distribution of Yield Response Example 7 (Table 
13.7 and Fig. 13.10): The predicted yield response for 
increasing the soybean seeding rates from 130,000 
to 160,000 seeds/acre was based on 27 Iowa on-farm 
trials that were conducted in 2009. The findings 
showed that increasing the population could either 
decrease (loss 2 bushels per acre) or increase (gain 4 
bushels per acre) for fields planted before and after 
May 20. The probability curves showed that there 
was a 60% chance of positive economic return if 
soybean planted after May 20 and a 30% chance of 
positive economic return if planted before May 20.
Join an On-Farm Research Network
While data collected in individual on-farm rep-
licated trials can be valuable, organizing or joining 
an on-farm research network has many advan-
tages. The most prominent advantage is increasing 
the ability to better summarize data. As part of a 
research network, data collected from individual 
trials will be combined with other similar trials and 
data results made available. This may expand the 
types of questions that can be asked to increase the 
statistical power for detecting differences between 
treatments. If data are stored properly, they may be 
used later for even more complicated analyses.
For farmers and their advisers, localized infor-
mation is critical for making better decisions. As a 
research network, there will be more input on the 
appropriate products or practices to be tested to 
increase production.
There are other less obvious benefits to joining 
or forming a research network. First, a research 
network can attract potential sponsors to cover 
treatment costs. Participating in research networks 
may increase access to existing research that has 
been already collected in small-plot or greenhouse 
trials. While these data are not collected using 
farmers’ equipment, they may be more concise 
(less variable), complementing the on-farm data.
Finally, a research network provides a com-
munity for farmers and agronomists looking to 
improve the agronomic, environmental, and eco-
nomic performance on their farms. Being part of 
a network allows farmers and agriculture profes-
sionals not only to learn from their own trials, but 
also learn from others’ trial successes and failures.
Conclusions
This chapter discussed on-farm experiments 
conducted solely by farmers using modern pre-
cision agriculture equipment with the help of 
researchers and local agronomists. The success of 
Fig. 13.10. Field-level predictions of yield responses for 
unobserved or new situations. The cumulative probability 
functions were derived using yield differences estimated at 
100-feet grid patterns within each of 27 on-farm trial test-
ing two soybean seeding rates, about 130,000 vs. 160,000 
seeds per acre, with planting date before and after May 
20 across Iowa in 2009. The break-even yield response 
(0.9 bushels per acre) shown as the red dashed line which 
can be moved to the right if seed costs increase or soybean 
prices decrease. The line can be moved left if the seed costs 
decrease or soybean prices increase. The two probability 
curves do not intersect, indicating that the curve for later 
planting dominates the one with early planting and sug-
gesting a strong evidence of potential yield response with 
later, compared to earlier, soybean planting.


---

206
these on-farm trials depends largely on commu-
nication and a good working relationship among 
farmers, researchers and technical providers col-
laborating as one team.
The keys for success of on-farm trials are: i) form 
a research hypothesis and make sure it is simple and 
practical by comparing only a limited number of treat-
ments within a field; ii) follow the rules of designed 
experiments by replicating treatments, using ran-
domization or personal knowledge of within-field 
variability or within-field management history; iii) 
keep all other management practices the same, except 
those used in treatments; and iv) develop a protocol 
that clearly outlines each step to improve the chances 
of having a successful experiment.
On-farm research can provide many benefits, 
but at times can be daunting, inconvenient or 
difficult. Organizing or joining a network of farm-
ers and sharing on-farm research protocols can 
increase the chances of producing valuable data 
that can improve management decisions and lead 
to more sustainable farming. Finally, farmers par-
ticipating in local research networks increase their 
ability to adapt to the economic and environmental 
challenges of modern crop production.
Acknowledgments
Support for this document was provided by the 
Iowa Soybean Association, the Precision Farming Sys-
tems community of the American Society of Agronomy, 
International Society of Precision Agriculture, and the 
USDA-AFRI Higher Education Grant (2014-04572).
Study Questions
1. List two benefits of on-farm replicated 
strip trials as a research tool in agronomic 
studies, specifically for farmers, agrono-
mists, and researchers.
2. List key differences between on-farm trials 
conducted by farmers and small-plot con-
trolled field experiments done by univer-
sity researchers and graduate students.
3. What aspects of on-farm experiments re-
quire the most attention?
4. On-farm strip trials fall into the category of 
“learning by doing”. List the role of mod-
ern technologies, the internet and social 
media in on-farm research.
5. What new technologies may be helpful to con-
duct on-farm research in the near future? Why?
6. Why is a research hypothesis needed and what 
are the key elements of a research hypothesis?
7. Develop a short protocol for the following on-
farm trials testing (i) effect of animal manure 
on wheat yield in rainfed conditions, and (ii) 
effect of in-furrow insecticide applications 
on corn yield in irrigated conditions.
8. List key climate and environmental vari-
ables needed to interpret results from 
on-farm trials studying (i) foliar fungicide 
applications on soybean and (ii) variable-
rate planting on corn.
9. Describe the role of aerial imagery in clean-
ing yield data from on-farm trials.
10. What can go wrong right from onset of 
planning a good on-farm trial?
11. What are common considerations when 
using farmers’ equipment such as planters 
or sprayers to conduct on-farm research?
12. Describe how publicly available tools can 
be used to select on-farm research loca-
tions. Explain three factors to consider 
when selecting a research site.
13. Explain the difference between “signal” 
and “noise” when analyzing data.
14. Give examples of metadata for on-farm 
research. What is the role of metadata?
15. List advantages of joining an on-farm 
research network.
Additional Resources
Anderson, D. 1996. On-farm research guidebook. Uni-
versity of Illinois Extension, Urbana-Champaign, IL.
Brewer, J. 2011. What are soil map units, soil data 
mart, and web soil survey? Webinar for UMD 
Extension, USDA-NRCS, Washington, DC.  
Chapmen, K., P. Kyveryga, T. Morris, and T. Menke. 
2015. Farmer network design manual. 2015. Envi-
ronmental Defense Fund, Washington, DC. 
Clay, D.E., G. Hatfield, and S.A. Clay. 2017. An 
introduction to experimental design and models. 
In: D.E. Clay, S.A. Clay, and S.A. Bruggeman, edi-
tors, Practical mathematics for precision farming. 
ASA, CSSA, SSSA, Madison, WI.


---

207
Clay, J. 2017. A guide to making mathematics practi-
cal. In: D.E. Clay, S.E. Clay, and S.A. Bruggeman, 
editors. Practical mathematics for precision farm-
ing. ASA, CSSA, SSSA, Madison, WI.
Exner, R., and D. Thompson. 1998. The paired com-
parison: A good design for farmer-managed trials. 
Practical Farmers of Iowa, Ames, IA. 
Fausti, S., B.J. Erickson, D.E. Clay, and C.G. Carlson. 
2017. Deriving and using an equation to calculate 
economic optimum fertilizer and seeding rates. 
In: D.E. Clay, S.A. Clay, and S.A. Bruggeman, edi-
tors, Practical mathematics for precision farming. 
ASA, CSSA, SSSA, Madison, WI.
Fausti, S. and T. Wang. 2017. Cost of crop production. 
In: D.E. Clay, S.A. Clay, and S.A. Bruggeman, edi-
tors, Practical mathematics for precision farming. 
ASA, CSSA, SSSA, Madison, WI.
Fulton, J.P. and K. Port. 2018. Precision agriculture 
data management. In: D.K. Shannon, D.E. Clay, 
and N.R. Kitchen, Precision agriculture basics. 
ASA, CSSA, SSSA, Madison, WI.
Graham, C.J., D.E. Clay, and S.A. Bruggeman. 2017. 
Determining the economic optimum rate for 
second order polynomial plateau models. In: D.E. 
Clay, S.A. Clay, and S.A. Bruggeman, editors, 
Practical mathematics for precision farming. ASA, 
CSSA, SSSA, Madison, WI.
Kyveryga, P., T. Mueller, N. Paul, A. Arp, and P. Reeg. 
2015. Guide to on-farm replicated strip trials. The Iowa 
Soybean Association’s On-Farm Network, Ankeny, IA. 
Kansas State University On-Farm Research Collaborative 
project. 2017. On-farm research collaborative project: 
Non-biased, research-based, and grower-driven. 
Kansas State University Extension, Manhattan, KS. 
https://webapp.agron.ksu.edu/agr_social/eu_article.
throck?article_id=1293 (verified 9 Oct. 2017).
Nielsen, R.L. 2008. A practical guide to on-farm re-
search. Purdue University, Lafayette, IN. 
Ramsay, F. and D. Schafer. 2013. The statistical sleuth: 
A course in methods of data analysis. Third ed. 
Brooks Cole Publishing, Pacific Grove, CA.
Rempel, S. 2002. On farm research guide. The Garden 
Institute of Alberta, Edmonton, Alberta, Canada. 
Tangren, J.A. 2002. Field guide to experimental de-
signs, Washington State University, Pullman, WA. 
University of Nebraska-Lincoln Cropwatch. On-
farm Research. University of Nebraska-Lincoln, 
Lincoln, NE.  http://cropwatch.unl.edu/on-farm-
research (verified 2 Oct. 2017). 


---

14
nutrient Management
Nitrogen (N) and phosphorus (P) are two 
nutrient elements that are applied regularly to 
agricultural crops, as well as, commercial and res-
idential landscaping. Phosphorus and N are the 
primary nutrients that in excess can cause detri-
mental eff ects on the environment.
According to Food and Agriculture Organiza-
tion’s (FAO) projections, global fertilizer use is likely 
to rise above 221 million tons in 2018, 25% higher 
than recorded in 2008. World demand for total fer-
tilizer nutrients is estimated to grow at 1.8% per 
annum from 2014 to 2018. The demand for N, P, and 
K is forecasted to grow annually by 1.4, 2.2, and 2.6%, 
respectively, during this period (Food and Agricul-
ture Organization of the United Nations, 2015). In 
the United States, annual consumption of commer-
cial fertilizer is mainly driven by global demand for 
grain and fertilizer prices. For the past fi ve decades, 
an average of 21 million tons per year of fertilizer 
consumption was reported of which approximately 
60% (12.6 million tons) was N and 19% (4 million 
tons) was P (United States Department of Agri-
culture Economic Research Service, 2013). Due to 
environmental conditions that exist in nature, not 
all of the fertilizer applied to crops are immedi-
ately utilized or lost. For example, Clay et al. (1990) 
showed that following urea, a large percentage of 
the applied N was immobilized into the microbial 
pools, which reduced nitrate leaching losses. When 
previous N and P applications are considered, effi  -
ciencies increase (Clay et al., 1990; Johnston and 
Syers, 2009; Sebilo et al., 2013; Syers et al., 2008). The 
environmental fate of the nutrients not taken up 
by the crop can range from benefi cial (e.g., buildup 
of soil fertility and improvement in soil health), to 
benign (e.g., conversion of nitrogen to N2 gas), to 
harmful (release of soluble N and P to rivers and 
M.J.M. Abit, Visaya State University, Visca, Baybay City, Leyte 6521-A, Phillippines; D.B. Arnall, Oklahoma 
State University, Stillwater, OK 74078; S.B. Phillips, International Plant Nutrition Institute, Peachtree Corners, 
GA 30092-2844. *Corresponding author (joie.abit@gmail.com)
doi: 10.2134/precisionagbasics.2017.0035
Copyright © 2018. American Society of Agronomy, Crop Science Society of America, and Soil Science 
Society of America, 5585 Guilford Rd. Madison, WI 53711, USA. Precision Agriculture Basics. D.K. 
Shannon, D.E. Clay, and N.R. Kitchen (eds.).
Environmental 
Implications of Precision 
Agriculture
M. Joy M. Abit,* D. Brian Arnall, and Steve B. Phillips
chapter Purpose
Precision agriculture, or site-speciﬁ c management, and environmental quality protection are insep-
arably linked. However, the impacts of precision agriculture on environmental quality has been 
poorly documented, and most scientists believe that judiciously applying agricultural inputs only 
when and where needed will reduce the impacts on the environment. This chapter will discuss the 
potential impacts of precision farming on the ecosystem.
Published online May 9, 2019


---

210
lakes stimulating eutrophication, nitrate contami-
nation of drinking water, nitrous oxide emissions). 
Improvement in nutrient use efficiency, in general, 
will reduce the potential for losses that impact the 
environment. Direct quantification of the benefit 
to the environment, however, varies considerably 
among crops, soils, regions, and climates owing to 
these multiple possible fates.
Concerns about Excess N and P Fertilizers 
in the Environment
Agricultural pollution comes from inputs that 
are not utilized by the target crop. Fertilizer N can 
be lost due to gaseous plant emissions, soil nitrifi-
cation and denitrification, volatilization, surface 
runoff, and leaching. In addition, N fertilizer can be 
immobilized into microbial biomass and build soil 
organic matter. Phosphorus, being strongly sorbed 
to the soil matrix, is generally lost through soil ero-
sion and surface runoff, although P leaching can 
also occur where soil P sorption is low as in sandy 
soils and with repeated P fertilizer application.
Nitrogen in nitrate (NO3
-–N) form can cause 
health problems when it accumulates in groundwa-
ter used for drinking. Nitrate–N is not held tightly 
by soil particles, and thus vulnerable to movement 
with percolating water. Nitrate–N that moves below 
the root zones can enter the groundwater, poten-
tially causing health issues if consumed. Losses of 
N through soil erosion and runoff also contribute to 
presence of nitrate in groundwater.
Nitrogen and P that is transported from the 
production field to stream and rivers, can stimu-
late excessive algal growth and eutrophication in 
surface water, creating anoxic conditions when 
the algae die and decompose. These conditions 
can suffocate fish and other aquatic life, and that 
can further lead to decreased fishery production, 
altered migration patterns, and degradation of 
habitat (Committee on Environmental and Natu-
ral Resources, 2003; Chu et al., 2007). In addition, 
nutrient-induced algal bloom increases the abun-
dance and growth of toxic algae (blue-green) that 
can cause illness or death to humans and animals. 
Dense algal growth is also a nuisance to fishing, 
swimming, and other recreational uses of these 
waters. Moreover, excess N and P can travel long 
distances to coastal waters where massive hypoxia 
or “dead zones”, such as those in the Gulf of Mex-
ico and Chesapeake Bay have happened.
Nitrous oxide (N2O), a greenhouse gas, produced 
in soil are the result of microbial respiration (denitri-
fication/co-denitrification) and nitrification. Nitrous 
oxide is important because it is 310 times more effi-
cient at trapping heat than carbon dioxide, and 
because it can indirectly contribute to acid rain and 
ozone degradation (US EPA, 2016; Nilsson et al., 2017). 
The United States Environmental Protection Agency 
(USEPA) reported that in 2013, agricultural activities 
accounted for an estimated 74% of the N2O emissions 
in the United States and that nitrous oxide emissions 
in the U.S. increased by approximately 8% between 
1990 and 2013. 
Beneficial impacts of Site-Specific Nutrient 
Management to the Environment
Precision, or site-specific nutrient management 
(SSNM), involves better utilization of fertilizer 
inputs by following the 4Rs– applying the right 
nutrient source, at the right rate, at the right time, 
and in the right place (International Plant Nutrition 
Institute, 2012). For efficient and effective SSNM, 
use of soil and plant nutrient status sensing devices, 
remote sensing, geographic information systems, 
decision support systems, simulation models, and 
machines for variable application of nutrients play 
an important role. While, traditional practice of 
farmers is to apply the same fertilizer management 
over whole fields and even whole farms, SSNM 
recognizes the inherent spatial and temporal vari-
ability associated with most fields by incorporating 
as much information as possible and employing 
the appropriate tools and technologies to account 
for this variability (Chapter 2; Kitchen and Clay, 
2018). Matching supply with temporal and spatial 
plant demand and balancing N, P, and K fertilizer 
application can improve use efficiency of fertilizers, 
Video 14.1.  How can precision farming benefit the environment?
http://bit.ly/precision-ag-environment


---

211
thus lowering the potential for environmental 
impacts. Based on a three-year on-farm research 
in five Asian countries, Dobermann et al. (2002) 
reported that increased nutrient uptake and N use 
efficiency (NUE) in rice were related to site-specific, 
multi-element balanced nutrition. These results 
demonstrated that SSNM reduced nutrient losses 
to the environment. Balanced nutrition (supply of 
plant nutrients equals the removal of nutrients from 
the field via the harvested crop) and adequate soil 
fertility are important factors that affect crop yield 
and NUE (Stewart et al., 2005; Snyder and Bruul-
sema, 2007). Optimizing these factors helps ensure 
that fertilizers are used as efficiently and effectively 
as possible.
Precision farming, through efficiently matching 
fertilizer application with actual soil nutrient needs, 
has been shown to increase nutrient use efficiency 
and reduce nutrient loss (Scharf et al., 2011; Raun 
et al., 2002; Hong et al., 2007). In a study compar-
ing producer-determined N application rates and 
sensor-based N application, Scharf et al. (2011) dem-
onstrated a simultaneous increase in corn yield, and 
approximately a 8% reduction in N fertilizer use. In 
another study, NUE was improved by more than 
15% when in-season N fertilization of wheat was 
based on optical sensing when compared with a 
uniform N rate (Raun et al., 2002). Hong et al. (2007) 
showed that total use of N fertilizer in a two-year 
cropping cycle was less using site-specific variable-
rate N management as compared to conventional 
nutrient management. Lower fertilization rates and 
greater NUE are expected to lead to environmen-
tal benefits because decreasing N fertilizer should 
reduce nitrate leaching and N2O emissions (Roberts 
et al., 2010). In a separate study, Hong et al. (2006) 
reported that following SSNM reduced the nitrate 
concentration in groundwater by 2.3 ppm. In Lin-
coln County, Missouri, sensor-based variable-rate 
N management reduced total N fertilizer use by 
11% without decreasing corn grain yields. This 
study also reduced soil N2O emissions by 10%, NH3 
volatilization by 23%, and NO3
-–N leaching by 
16%, which in turn reduced life cycle nonrenewable 
energy consumption, global warming potential, 
acidification potential, and eutrophication potential 
by 7, 10, 22, and 16%, respectively (Li et al., 2016).
Spatial-based information has enabled growers 
to delineate management zones and apply inputs 
only to desired locations at the rates needed, result-
ing in reduced amounts of excess fertilizer left on 
the fields (Chapter 6; Franzen, 2018). A manage-
ment zone is a subregion of a field that expresses 
a relatively homogenous combination of yield-
limiting factors for which a single rate of a specific 
crop input is appropriate (Doerge, 1999). Saleem 
et al. (2014) reported that variable-rate fertilizer 
rates applied to management zones reduced the 
total amount of fertilizer applied by 40%, when 
compared with a standard uniform rate, and sig-
nificantly decreased total P, dissolved reactive P, 
particulate P, and inorganic N losses in surface 
runoff and they concluded that variable-rate fer-
tilization, based on slope variation could increase 
nutrient uptake efficiency, reduce production cost, 
improve crop productivity, and reduce surface run-
off nutrient losses. Similar results were observed by 
Gowda and Mulla (2005) in long-term variable-rate 
fertilizer application research on cornfield edges. 
Using the ADAPT (Agricultural Drainage and Pes-
ticide Transport) model, P losses were 3.6 and 11% 
less with the variable-rate fertilizer application 
than the uniform application strategy, in the flat 
and steep portions of the field, respectively. These 
results indicate that the variable-rate application 
strategy should reduce off-site P transport. A study 
conducted in Iowa showed that although variable-
rate fertilization did not increase yield, it did reduce 
the total amount of P applied (Bermudez and Mal-
larino, 2007). Their results suggest that precision 
P management showed reduce P loss from fields 
compared with the standard uniform rate.
Optimizing nutrient inputs results in multiple 
ecosystem benefits including enhanced aquatic 
bio-diversity, healthier fish stocks, aquacul-
ture improvement, fewer algal blooms, reduced 
biochemical oxygen demand, and maintains eco-
system balance (Scientific and Technical Advisory 
Panel, 2011).
Pest Management
Worldwide, it is estimated that approximately 
1.8 billion people engage in agriculture and most 
use pesticides to protect the food and commercial 
products that they produce (Alavanja, 2009). Pes-
ticides are chemicals that are applied to control 
a variety of agricultural pests that damage crops 
and reduce farm productivity. Over 0.45 million 
metric tons (0.496 tons) of pesticides are used in 
the United States each year and approximately 26 
million metric tons (28.7 million tons) are used 
worldwide (Grube et al., 2011). Of the pesticide 


---

212
classes, herbicides and insecticides are the most 
widely used in United States agriculture for the 
past 50 yr (Fernandez-Cornejo et al., 2014).
Despite the numerous benefits of using pesti-
cides, their use can have negative consequences. 
Many pesticides are capable of harming life other 
than the targeted pest species. Although some 
pesticides are selective in their mode of action, 
their range of selectivity is only limited to the test 
animals and/or plants.
As soon as a pesticide is applied, the chemical 
may be taken up by the intended target pest, be 
bound to the soil, be degraded, be volatilized, or be 
transported with percolating water to the ground-
water (Harrison, 1990). In some cases, movements 
of applied pesticides may involve transportation 
to over long distances. Pesticides applied to the 
environment have been shown to have long term 
residual effects. Organochlorine insecticides, for 
example, have been shown to be persistent in the 
environment, which can result in contimination 
of  groundwater, surface water, food products, air, 
and soil (Loganathan and Kannan, 1994; Riget et 
al., 2004). Triazine herbicides can persist in the soil 
for several years, leaving the soil bare, free of plant 
cover, and susceptible to erosion (Weed Science 
Society of America, 2014).
Although integrated pest management is an 
important approach in reducing pesticide loading 
in the environment, assessing and improving the 
health of the ecosystem can be furthered by using 
advanced diagnostic tools that would enable a 
more targeted and efficient pesticide application. 
Precision agriculture provides an enabling set of 
technologies to help reduce potential environ-
mental problems from pest management. These 
technologies include automatic guidance and 
map-based automatic boom section control on 
agricultural sprayers that can reduce over appli-
cation of pesticide by turning off application 
equipment sections when the boom passes over 
previously covered areas or passing over areas out-
side cropped regions of the field such as grassed 
waterways and buffer strips (Luck, 2013; Luck et 
al., 2010; Chapter 11, Sharda et al., 2018). The use 
of spray nozzle technology with advanced com-
puter-designed check valve and pulse modulation 
system is being incorporated with precision agri-
culture to increase flow rate accuracy and reduce 
off target movement of pesticides (Tian, 2002; Zhu 
et al., 2010; Franzen, 2018).
Weed Management
Herbicides are chemicals used to control weeds 
and unwanted vegetation. The most frequent 
application of herbicides occurs in agricultural 
fields, where they are applied preemergence 
or postemergence of weeds. Atrazine is a pre-
emergence while glyphosate is a postemergence 
herbicide. Different herbicides have different 
sorption and degradation rates. For example, 
glyphosate is strongly attached to soil particles 
while 2,4-D is very weakly sorbed to the soil par-
ticles. Precision or site-specific weed management 
matches site-specific conditions (i.e., weed densi-
ties and soil properties) with proper herbicide and 
application rate to reduce the risk of creating weed 
resistance and improving environmental quality.
Benefits of site-specific weed management are 
reduced herbicide use and better matching of chemi-
cals to the problem. It is well documented that weeds 
are distributed in a patchy manner in agricultural 
fields  and that different patches may contain dif-
ferent plant species (Clay et al., 2006; Hamouz et al., 
2006; Gerhards et al., 2011). If postemergence herbi-
cides are only applied to growing weeds, patchiness 
provides an opportunity to reduce the total amount 
applied. Site-specific weed management utilizes sat-
ellite and aerial images to distinguish weeds and 
crops for selective treatment instead of using a whole 
field broadcast postemergence herbicide applica-
tion. By controlling weeds site-specifically, herbicide 
reductions could be reduced up to 100% (Table 
1 (Bethel et al., 2003; Fridgen et al., 2003; Gerhards 
et al., 2002; Goudy et al., 2001; Hamouz et al., 2013; 
Lewis et al., 2002; Peters, 2003). Aside from selective 
treatment, precision weed management also utilizes 
microdose system sprayer equipped with a sensing 
Video 
14.2. 
Are 
precision 
agriculture 
and 
sustainability compatible?  
http://bit.ly/precision-ag-sustainability


---

213
assembly (Giles et al., 2004; Lee et al., 1999; Søgaard 
and Lund, 2007) that enables herbicides to be applied 
very precisely and accurately at ultra-low doses 
to the weed plant only. Thus, rather than spraying 
the entire field, only intrarow areas are selected. In 
recent years, there has been an increasing interest in 
the use of autonomous robotic weed control systems 
for interrow hoeing to reduce herbicide input (Fen-
nimore et al., 2016; Kunz et al., 2015; Pérez-Ruíz et al., 
2014; Sabanci and Aydin, 2017; Slaughter et al., 2008). 
These systems utilize optical sensors, GPS, and real-
time kinematic technologies to define the position of 
crop rows and weeds and using automatic steering 
technologies to eliminate weeds mechanically.
As a result of a significant reduction in herbi-
cide use, positive ecological effects of site-specific 
weed control are expected. Investigations of water 
resources have documented the widespread 
occurrence of herbicides in streams, reservoirs, 
groundwater, and precipitation (Bergin and Nor-
dmark, 2012; Carter, 2000; Pittman and Bernt, 2003; 
Scribner et al. 2005; 2007). At some sites, concentration 
of herbicides in the ground and surface water sup-
plies have exceeded federal health levels (Marks and 
Ward, 1993; Phillips et al., 2000) especially in areas 
with sandy soils with low cation exchange capacity. 
The threat of ground and surface water contamina-
tion, problems with carryover, and drift could be 
decreased by site-specific weed management (Tim-
mermann and Kühbauch, 2003). Moreover, reduced 
herbicide use have been suggested as means of slow-
ing the development of herbicide resistance in weeds 
(Beckie and Kirkland, 2003).
Another environmental benefit of site-specific 
weed control could be realized when information on 
soil variability is used for decision making. Herbicide 
leaching, rate of adsorption, and efficacy are influ-
enced by clay and organic matter content (Al Gaadi 
and Ayers, 1999; Boesten, 2000; Đurović et al., 2009; 
Tielen, 2010). The amount of herbicide lost to leach-
ing is affected by soil texture, herbicide adsorption to 
soil colloids, and water movement through the soil. 
Herbicides such as the salt forms of 2,4-D have low 
tendency to be adsorbed by soil colloids and read-
ily leach in fine and or silt loam soils. In contrast, 
the dinitroaniline (e.g., trifluralin, pendimethalin, 
oryzalin) herbicides and most other preemergence 
herbicides are readily adsorbed to the soil colloids 
and resist leaching. As a general rule, herbicides 
leach more in sandy soils that are low in organic mat-
ter than in soils with high clay and/or organic matter 
content. Therefore, it would be sensible not to apply 
preemergence herbicides at field sections with high 
organic matter and clay content. Also, soils with high 
clay and/or organic matter content have a higher 
capacity to bind herbicides, making them less avail-
able for uptake by plant roots. As with all pesticides, 
you must follow labeled rates. However, if a range 
of rates is allowed, slightly higher rates should be 
applied to fine-textured soil and slightly lower rates 
should be applied to coarse-textured soils.
Insect Management
Site-specific insect management is not as 
well-research as precision soil fertility or weed 
management. Nonetheless, site-specific insecticide 
application has demonstrated success in reducing 
total insecticide applications in numerous fields. 
Studies by Dupont et al. (2000), Fridgen et al. (2003) 
and Sudbrink et al. (2002) showed that site-specific 
application can reduce total insecticide use by 20 
to 44% compared to uniform applications without 
a yield loss.
While this reduction in amount of pesticide applied 
in the field lessens the deleterious effect on ground-
water and surface water, this is also known to benefit 
natural enemies that are less impacted by the pesticide. 
Midgarden et al. (1997) observed greater densities of 
predatory and parasitic insects in site-specific treated 
fields compared to uniform field-wide application. 
Uniform applications of insecticides across an entire 
field drastically simplified arthropod communities 
and depleted many beneficial species (Johnson and 
Tabashnik, 1999). Modifying pesticidal inputs based 
Table 14.1. Herbicide savings between blanket spraying (1) and site-specific herbicide application (based on herbi-
cide application threshold, plants m-2). Source: Adapted from Hamouz et al. 2013. 
Herbicide active ingredient
Number of treated plots
Herbicide savings (%)
1
2
3
4
1
2
3
4
Pinoxaden
Metsulfuron-methyl + tribenuron-methyl
Fluroxypyr
Clopyralid
128
128
128
128
63
108
18
35
31
50
3
26
12
20
0
28
0
0
0
0
50.78
15.63
85.94
72.66
75.78
60.93
97.66
79.69
90.63
84.38
100
78.13


---

214
on their respective action thresholds, create commu-
nities that contain insect predators and parasitoids 
(Coll, 2004). Another beneficial effect of site-specific 
insecticide application is creation of spatial refuges 
of susceptible pests unexposed to the toxins and con-
serve natural enemies that slow the rate of selection 
of resistant pest populations, resulting in reduction in 
the appearance of resistant pest populations (Midgar-
den et al., 1997, Fleischer et al., 1999).
Water Management
Irrigation is an important player in agriculture pro-
duction. Irrigated lands produce approximately 
40% of the world’s total food on 17% of its cropped 
lands (Fereres and Connor, 2004). In the United 
States, irrigated agriculture is a major consumer of 
freshwater, accounting for 80% of the nation’s con-
sumptive water use. Irrigation systems draw water 
from rivers, lakes, or streams, and distributes it 
over an area to overcome water stress. Direct con-
sequences of water movement and distribution are 
reduced downstream river discharge, increased 
evaporation in the irrigated areas, increased 
groundwater recharge (deep drainage or deep 
percolation), and increased water table level and 
drainage flow (International Commission on Irri-
gation and Drainage, 2017). Other effects include 
waterlogging and soil salinization.
Variable-rate irrigation (VRI) is precision agri-
culture applied to irrigation. It is the site-specific 
management of water so that individual parts of a 
field receive the amount appropriate for specific 
soil and crop conditions at that location. Variable-
rate irrigation also include site-specific applications 
of water-soluble agrochemicals including fertilizers 
(fertigation) (Clay and Trooien, 2017).
The major benefit from VRI system is the reduc-
tion of the total irrigation water volume used to grow 
field crops. Variable-rate irrigation enables farm-
ers not to irrigate ditches, waterways, wetlands and 
other nonfarmed areas within the field. Producers 
can also save water as a result of precise applica-
tion rates in low-lying areas, flooded sections, or in 
soils with high water-holding capacity. Through the 
use of electromagnetic and electrical sensors, topog-
raphy information, and soil property data, farmers 
now have the capacity to precisely map fields and 
create irrigation management zones to customize 
water application (Fig. 1). The ability to electroni-
cally and wirelessly change irrigation scheduling 
based on soil water status and crop requirement and 
the variable-rate modification of sprinkler irrigation 
systems has helped conserve water. Field implemen-
tation of VRI systems has shown irrigation water 
reductions of 8 to 20% (Sadler et al., 2005). Decreasing 
Fig. 14.1. Soil apparent electrical conductivity map (a) and soil available water holding capacity (AWC) map. Irriga-
tion management zones are overlaid onto the AWC map. Source: Adapted from Hedley et al. 2010a.


---

215
irrigation rates may also reduce runoff and the leach-
ing of nutrients and herbicides (Table 2).
Depending on field variability, VRI may offer sig-
nificant reductions in water withdrawals, while still 
maintaining a well-watered crop. This allows for more 
efficient use of water and may reduce the possibility 
of temporary well failures during droughts. Having 
the equipment and access to water makes irrigated 
croplands less vulnerable to weather- and temperature-
related risks compared to their dryland counterparts.
Reducing water use can also reduce energy 
requirements, resulting in reductions of combustion-
related emissions. Energy-related CO2 emissions can 
be reduced as a result of the lower required pump-
ing volume. In irrigated dairy pasture, corn and 
potato fields, energy savings of 23 to 67 CO2-eq ha-1 yr-1 
(Table 2) has been observed for VRI fields (Hedley 
et al., 2010b). Reductions in irrigation application and 
energy use depend largely on the spatial variability 
within the fields under consideration.
Other Ecological Benefits of  
Precision Agriculture
More precise farming allows the farm and the 
environment to benefit from improved soil structure 
through reduced compaction resulting in improved 
water holding capacity. With GPS (global position-
ing systems) auto-steer for all equipment used in the 
field, the same wheel tracks are used year after year. 
Over time, this improves soil quality and health 
(United States Department of Agriculture Natural 
Resources Conservation Service, 2007).
Variable-rate technology can also be used to 
adjust seeding rate and implement precision con-
servation that may include variable tillage or 
cover crops. Seeding rate may need to be higher 
or lower depending on the soil’s ability to support 
the target plant population, potentially increasing 
ground cover and erosion protection.
Summary
Ensuring stable crop yields and quality while 
protecting the environment is a challenge facing 
the farming community today. Precision agricul-
ture provides a promising approach that could 
simultaneously address these pressing issues. 
There are many resource concerns that can be 
addressed with precision agriculture. They 
include: nutrient and pesticide application effects 
on surface or groundwater quality; pesticide 
effects on non-target species, nutrient cycling, and 
pesticide resistance; over-application of agricul-
tural chemicals due to operator error or inaccurate 
row marking equipment; heavy equipment and 
traffic effects on compaction, infiltration, and run-
off; and under- or over-application of irrigation 
water based on the general needs of a field, rather 
than zone-specific requirements. Rates and levels 
of environmental benefits by precision agriculture, 
however, depend on factors relating to growers 
access to information, risk tolerance, and the avail-
ability of technological advice and financing.
Table 14.2. Irrigation water, runoff, and energy savings, improved irrigation water use efficiency (IWUE) and reduced 
leaching from variable-rate irrigation. Source: Adapted from Hedley et al. 2010b.
Land use
Irrigation 
water saved
Drainage and/or Runoff 
saved during period of 
irrigation
Energy saved
Improved 
IWUE
Reduced N 
leaching
%
%
kg CO2 eq per ha 
per year
kg per mm 
per ha
kg per ha
Pasture
Pasture
Maize grain
Maize grain
Potatoes
8
9
21
12
15
19
55
40
22
29
23
40
67
38
30
2
1
5
2
4
–
3
0
–
2.5
Video 14.3. What is precision conservation?
http://bit.ly/what-is-precision-conservation


---

216
Guide Questions
1. Nitrogen and P are essential in increasing 
yield in agricultural crops. However, when 
found in excessive amounts could have 
undesirable effects in the environment. 
What are the environmental impacts of 
excess N and P in the environment?
2. Application of fertilizers at the right 
amount, right place and timing is a better 
way to judiciously use them. How can 
a farmer best use site-specific nutrient 
management in his cropping production 
system to lessen N and P losses?
3. Weeds typically occur in patches rather 
than uniformly across a fields. Site-spe-
cific weed management uses satellite and 
aerial images to distinguish weeds and 
crops for selective treatment thereby re-
ducing amount of herbicide use. What are 
the direct and indirect impacts of reduced 
herbicide footprint in the environment?
4. Soil applied herbicides remain an impor-
tant part of weed control programs in 
agricultural crops. Regardless of when 
and how an herbicide is applied to the 
soil, the effectiveness of soil-applied 
herbicides is influenced by the physical 
and chemical properties of the soil. How 
can knowledge on soil properties best be 
used in site-specific weed management 
to benefit the environment?
5. Uniform insecticide application increases 
the risks of arthropod community sim-
plification. How does this affect the pest 
and/or natural enemy’s dynamics in the 
field? How will this impact insect com-
munity structure and biodiversity?
6. Variable-rate irrigation reduces the total 
volume of irrigation water used to grow 
crops. What information and/or data is 
used in variable-rate irrigation technology?
References
Al Gaadi, K.A., and P.D. Ayers. 1999. Integrating GIS 
and GPS into a spatially variable-rate herbicide 
application system. Appl. Eng. Agric. 15:255–262. 
doi:10.13031/2013.5773
Alavanja, M.C.R. 2009. Pesticide use and exposure exten-
sive worldwide. Rev. Environ. Health 24:303–309. 
Beckie, H.J., and K.J. Kirkland. 2003. Implication of reduced 
herbicide rates on resistance enrichment in wild oat (Av-
ena fatua). Weed Technol. 17:138–148. doi:10.1614/0890-
037X(2003)017[0138:IORHRO]2.0.CO;2
Bethel, M., T. Gress, S. White, J. Johnson, B. Roberts, 
N. Gat, G. Scriven, G. Hagglund, M. Paggi, and N. 
Groensberg. 2003. Image-based, variable-rate plant 
growth regulator application in cotton at Sheelay 
Farms in California. Proceedings of the 2003 Belt-
wide Cotton Conference, Nashville, TN, 6-10 Jan. 
2003. National Cotton Council, Memphis, TN. 
Bergin, R., and C. Nordmark. 2012. Study GW 09: 
Ground water protection list monitoring for meto-
lachlor and alachlor. Environmental Monitoring 
Branch, California Department of Pesticide Regu-
lation. Sacramento, CA. http://www.cdpr.ca.gov/
docs/emon/pubs/ehapreps/report_gw09b.pdf. 
Bermudez, M., and A.P. Mallarino. 2007. Impacts 
of variable-rate phosphorus fertilization based 
on dense grid sampling on soil-test phosphorus 
and grain yield of corn and soybean. Agron. J. 
99:822–832. doi:10.2134/agronj2006.0172
Boesten, J.J.T.I. 2000. From laboratory to field: Uses 
and limitations of pesticide behavior models 
for the soil/plant system. Weed Res. 40:123–138. 
doi:10.1046/j.1365-3180.2000.00158.x
Carter, A. 2000. How pesticides get into water– and 
proposed reduction measures. Pestic. Outlook 
11:149–156. doi:10.1039/b006243j
Chu, Z., X. Jin, N. Iwami, and Y. Inamori. 2007. The 
effect of temperature on growth characteristics 
and competitions of Microcystis aeruginosa and 
Oscillatoria mougeotii in a shallow, eutrophic 
lake simulator system. Hydrobiologia 581:217–
233. doi:10.1007/s10750-006-0506-4
Clay, D.E., G.L. Malzer, and J.L. Anderson. 1990. Till-
Video 14.4. How does precision farming improve conservation? 
http://bit.ly/precision-ag-improve-conservation


---

217
age and dicyandiamide influence of nitrogen fer-
tilization immobilization, remineralization, and 
utilization by corn. Biol. Fertil. Soils 9:220–225. 
doi:10.1007/BF00336229
Clay, D.E., and T.P. Trooien. 2017. Understanding 
soil water and yield variability in precision farm-
ing. In: D.E. Clay, S.A. Clay, and S.A. Brugge-
man, editors, Practical mathematics for precision 
farming. ASA, CSA, SSSA, Madison, WI.
Clay, S.A., B. Kreutner, D.E. Clay, C. Reese, J. Kleinjan, 
and F. Forcella. 2006. Spatial distribution, temporal 
stability, and yield loss estimates for annual grasses 
and common ragweed (Ambrosia artemisiifolia) 
in a corn/soybean production field over nine years. 
Weed Sci. 54:380–390. doi:10.1614/WS-05-090R1.1
Coll, M. 2004. Precision agriculture approaches in 
support of ecological engineering for pest manage-
ment. In: G.M. Gurr, S.D. Wratten, and M.A. Altieri, 
editors, Ecological engineering for pest manage-
ment: Advances in habitat manipulation for arthro-
pods. CSIRO Publishing, Australia. p. 133–142. 
Committee on Environmental and Natural Resourc-
es. 2003. An assessment of coastal hypoxia and 
eutrophication in U.S. waters. National Oceanic 
and Atmospheric Administration. http://ocean-
service.noaa.gov/outreach/pdfs/coastalhypoxia.
pdf (verified 28 Sept. 2017). 
Dobermann, A., C. Witt, and D. Dawe. 2002. Performance 
of site-specific nutrient management in intensive rice 
cropping systems of Asia. Better Crops 16:25–30. 
Doerge, T.A. 1999. Management zone concepts. 
Site-specific management guidelines: SSMG-2. 
Johnston, IA. 
Dupont, J.K., J.L. Willers, R. Campanella, M.R. Seal, and 
K.B. Hood. 2000. Spatially variable insecticide applica-
tions through remote sensing. Proceedings of the 2000 
Beltwide Cotton Conference, San Antonio, TX, 4-8 Jan. 
2000. National Cotton Council, Memphis, TN. 
Đurović, R., J. Gajić-umiljendić, and T. Đordević. 
2009. Effects of organic matter and clay content 
in soil on pesticide adsorption processes. Pestic. 
Fitomed. 24:51–57. doi:10.2298/PIF0901051D
Fennimore, S.A., D.C. Slaughter, M.C. Siemens, R.G. 
Leon, and M.N. Saber. 2016. Technology for auto-
mation of weed control in specialty crops. Weed 
Technol. 30:823–837. doi:10.1614/WT-D-16-00070.1
Fereres, E., and D.J. Connor. 2004. Sustainable water 
management in agriculture. In: E. Cabrera and R. 
Cobacho, editors, Challenges of the new water poli-
cies for the XXI century. Lisse, The Netherlands. 
CRC Press, Leiden, The Netherlands. p. 157–170. 
Fernandez-Cornejo, J., R. Nehring, C. Osteen, S. 
Wechsler, A. Martin, and A. Vialou. 2014. Pesticide 
use in U.S. agriculture: 21 selected crops, 1960-
2008. Economic Information Bulletin No. 124. US-
DA-ERS. Washington, D.C. https://www.ers.usda.
gov/webdocs/publications/eib124/46734_eib124.
pdf?v=41830 (verified 28 Sept. 2017). 
Fleischer, S.J., P.E. Blom, and R. Weisz. 1999. Sam-
pling in precision IPM: When the objective is a 
map. Phytopathology 89:1112–1118. doi:10.1094/
PHYTO.1999.89.11.1112
Food and Agriculture Organization of the United Na-
tions. 2015. World fertilizer trends and outlook 
to 2018. Food and Agriculture Organization of 
the United Nations, Rome, Italy. http://www.fao.
org/3/a-i4324e.pdf 
Franzen, A. 2018. Electronics and control systems. In: 
D.K. Shannon, D.E. Clay, and N.R. Kitchen, editors, 
Precision agriculture basics. ASA, CSSA, SSSA, 
Madison, WI.
Franzen, D.W. 2018. Soil variability measurement and 
management. Chapter 6. In: D.K. Shannon, D.E. 
Clay, and N.R. Kitchen, editors, Precision agricul-
ture basics. ASA, CSSA, SSSA, Madison, WI.
Fridgen, J.J., M.D. Lewis, D.B. Reynolds, and K.B. 
Hood. 2003. Use of remotely sensed imagery for 
variable-rate application of cotton defoliants, 
spp. Proceedings of the 2003 Beltwide Cotton 
Conference, Nashville, TN, 6-10 Jan. 2003. Na-
tional Cotton Council, Memphis. TN. 
Gerhards, R., C. Gutjahr, M. Weis, M. Keller, M. 
Sökefeld, J. Möhring, and H.P. Peipho. 2011. 
Using precision farming technology to quantify 
yield effects attributed to weed competition 
and herbicide application. Weed Res. 52:6–15. 
doi:10.1111/j.1365-3180.2011.00893.x
Gerhards, R., M. Sökefeld, A. Nabout, R.D. Therburg, 
and W. Kühbauch. 2002. Online weed control 
using digital image analysis. J. Plant Dis. Prot. 
18(Special Issue):421–427. 
Giles, D.K., D. Downey, D.C. Slaughter, J.C. Brevis-
Acuna, and W.T. Lanini. 2004. Herbicide micro-
dosing for weed control in field-grown process-
ing tomatoes. Appl. Eng. Agric. 20:735–743. 
doi:10.13031/2013.17721
Goudy, H. J., K. A. Bennett, R. B. Brown, and F. J. 
Tardiff. 2001. Evaluation of site-specific weed 
management using a direct injection sprayer. 
Weed Sci. 49:359-366.
Gowda, P.H., and D.J. Mulla. 2005. Environmental 
benefits of precision farming– A modeling case 


---

218
study. ASAE Paper No. 051042. American Society 
of Agricultural Engineers, St. Joseph, MI. 
Grube, A., D. Donaldson, T. Kiely, and L. Wu. 2011. 
Pesticide industry sales and usage: 2006 and 
2007 market estimates. Environmental Protection 
Agency, Washington, D.C. https://www.epa.gov/
sites/production/files/2015-10/documents/mar-
ket_estimates2007.pdf (verified 26 Feb. 2018).
Hamouz, P., K. Nováková, J. Soukup, and L. Tyšer. 
2006. Evaluation of sampling and interpolation 
methods used for weed mapping. J. Plant Dis. 
Prot. 20(Special Issue):205–215. 
Hamouz, P., K. Hamouzova, J. Holec, and L. Tyser. 
2013. Impact of site-specific weed management 
on herbicide savings and winter wheat yield. 
Plant Soil Environ. 59:101–107. 
Harrison, S.A. 1990. The fate of pesticides in the envi-
ronment. Agrichemical Fact Sheet No.8. Pesticide 
Education Program. Penn State Cooperative 
Extension. University Park, PA. 
Hedley, C.B., S. Bradbury, J. Ekanayake, I.J. Yule, and 
S. Carrick. 2010a. Spatial irrigation scheduling for 
variable-rate irrigation. Proceedings of the NZ 
Grasslands Association. 72:92–102. 
Hedley, C., I. Yule, and S. Badbury. 2010b. Analysis 
of potential benefits of precision irrigation for 
variable soils at five pastoral and arable produc-
tion sites in New Zealand. [DVD]. 19th World 
Congress of Soil Science, Soil Solutions for a 
Changing World, Brisbane, Australia, 1–6 August 
2010. International Union of Soil Sciences, Öster-
reich, Austria. 
Hong, N., J.G. White, R. Weisz, C.R. Crozier, M.L. 
Gumpertz, and D.K. Cassel. 2006. Remote sens-
ing-informed variable-rate nitrogen management 
of wheat and corn: Agronomic and groundwa-
ter outcomes. Agron. J. 98:327–338. doi:10.2134/
agronj2005.0154
Hong, N., P.C. Scharf, J.G. Davis, N.R. Kitchen, and 
K.A. Sudduth. 2007. Economically optimal nitro-
gen rate reduces soil residual nitrate. J. Environ. 
Qual. 36:354–362. doi:10.2134/jeq2006.0173
International Plant Nutrition Institute. 2012. 4R Plant 
nutrition: A manual for improving the manage-
ment of plant nutrition– metric version. Interna-
tional Plant Nutrition Institute. Targeted New 
Service, Washington, DC. 
International Commission on Irrigation and Drain-
age. 2017. Environmental impacts of irrigation. 
http://www.icid.org/res_irri_envimp.html (veri-
fied 29 Nov. 2017). 
Johnson, M.W., and B.E. Tabashnik. 1999. Enhanced 
biological control through pesticide selectivity. In: 
T.S. Bellows and T.W. Fisher, editors, Handbook 
of biological control: Principles and applications 
of biological control. American Press, San Diego. 
p. 297–317. doi:10.1016/B978-012257305-7/50060-6
Johnston, A.E., and J.K. Syers. 2009. A new approach 
to assessing phosphorus use efficiency in agricul-
ture. Better Crops with Plant Food 93:14–16. 
Kitchen, N.R. and S.A. Clay. 2018. Understanding 
and identifying variability. In: D.K. Shannon, 
D.E. Clay, and N.R. Kitchen, Precision agricul-
ture basics. ASA, CSSA, SSSA, Madison, WI.
Kunz, C., J.F. Weber, and R. Gerhards. 2015. Benefits 
of precision farming technologies for mechanical 
weed control in soybean and sugar beet– Com-
parison of precision hoeing with conventional 
mechanical weed control. Agron. J. 5:130–142. 
doi:10.3390/agronomy5020130
Lee, W.S., D.C. Slaughter, and D.K. Giles. 1999. Ro-
botic weed control system for tomatoes. Precis. 
Agric. 1:95–113. doi:10.1023/A:1009977903204
Lewis, D., M. Seal, K. DiCrispino, and K. Hood. 2002. 
Spatially variable plant growth regulator (SVP-
GR) applications based on remotely sensed im-
agery. Proceedings of the 2002 Beltwide Cotton 
Conference, Atlanta, GA, 7-11 Jan. 2002. National 
Cotton Council, Memphis, TN. [CD-ROM]
Li, A., B.D. Duval, R. Anex, P. Scharf, J.M. Ashtekar, 
P.R. Owens, and C. Ellis. 2016. A case study of 
environmental benefits of sensor-based nitrogen 
application in corn. J. Environ. Qual. doi:10.2134/
jeq2015.07.0404
Loganathan, B.G., and K. Kannan. 1994. Global 
organochlorine contamination trends: An over-
view. Ambio 23:187–191. 
Luck, J. 2013. Agricultural sprayer automatic section 
control (ASC) systems. UNL Extension publica-
tion: EC718. University of Nebraska, Lincoln, NE. 
Luck, J.D., R.S. Zandonadi, B.D. Luck, and S.A. 
Shearer. 2010. Reducing pesticide over-appli-
cation with map-based automatic boom section 
control on agricultural sprayers. Trans. ASABE 
53:685–690. doi:10.13031/2013.30060
Marks, R.S., and J.R. Ward. 1993. Nutrient and 
pesticide threats to water quality. p. 293-299. In: 
P.C. Robert, R.H. Rust, and W.E. Larson, editors, 
Proceedings of Soil Specific Crop Management 
Workshop, Minneapolis, MN, 14-16 Apr. 1992. 
ASA, CSSA, SSSA, Madison, WI. 


---

219
Midgarden, D., S.J. Fleischer, R. Weisz, and Z. 
Smilowitz. 1997. Site-specific integrated pest man-
agement impact on development of esfenvalerate 
resistance in Colorado potato beetle (Coleoptera: 
Chrysomelidae) and on densities of natural en-
emies. J. Econ. Entomol. 90:855–867. doi:10.1093/
jee/90.4.855
Nilsson, L., P.O. Persson, L. Ryden, S. Darozhka, and 
A. Zaliauskiene. 2007. Cleaner production: Tech-
nologies and tools for resource efficient produc-
tion. The Baltic Univ. Press, Uppsala, Sweden. 
Peters, D.A. 2003. Evaluation of weed control and eco-
nomic benefit of a light-activated sprayer in cotton. 
Ph. D. diss., Texas Tech University, Lubbock, TX. 
Pérez-Ruíz, M., D.C. Slaughter, F.A. Fathallah, C.J. 
Gliever, and B.J. Miller. 2014. Corobotic intra-row 
weed control system. Biosystems Eng. 126:45–55. 
doi:10.1016/j.biosystemseng.2014.07.009
Phillips, P.J., D.A. Eckhardt, and L. Rosenmann. 2000. 
Pesticides and their metabolites in three small public 
eater-supply reservoir systems, western New York, 
1998-99. United State Geological Survey, Reston, 
VA. https://ny.water.usgs.gov/pubs/wri/wri994278/
WRIR99-4278.pdf (verified 28 Sept. 2017). 
Pittman, J., and M. Berndt. 2003. Occurrence of herbicide 
degradation compounds in streams and ground wa-
ter in agricultural areas of southern Georgia. Proceed-
ings of the 2003 Georgia Water Resource Conference, 
23-24 Apr. 2003. University of Georgia, Athens, GA. 
Raun, W.R., J.B. Solie, G.V. Johnson, M.L. Stone, R.W. 
Mullen, K.W. Freeman, W.E. Thomason, and E.V. 
Lukina. 2002. Improving nitrogen use efficiency 
in cereal grain production with optical sensing 
and variable-rate application. Agron. J. 94:815–
820. doi:10.2134/agronj2002.8150
Riget, F., R. Dietz, K. Vorkamp, P. Johansen, and 
D. Muir. 2004. Levels and spatial and temporal 
trends of contaminants in Greenland biota: An 
updated review. Sci. Total Environ. 331:29–52. 
doi:10.1016/j.scitotenv.2004.03.022
Roberts, D.F., N.R. Kitchen, P.C. Scharf, and K.A. Sud-
duth. 2010. Will variable-rate nitrogen fertiliza-
tion using corn canopy reflectance sensing deliver 
environmental benefits? Agron. J. 102:85–95. 
doi:10.2134/agronj2009.0115
Sabanci, K. and C. Aydin. 2017. Smart robotic weed 
control system for sugarbeet. J. Agr. Sci. Tech. 
19:73-83. 
Sadler, E.J., R.G. Evans, K.C. Stone, and C.R. Camp. 
2005. Opportunities for conservation with preci-
sion irrigation. J. Soil Water Conserv. 60:371–379. 
Saleem, S.R., Q.U. Zaman, A.W. Schumann, A. Mada-
ni, Y.K. Chang, and A.A. Farooque. 2014. Impact 
of variable-rate fertilization on nutrients losses 
in surface runoff for wild blueberry fields. Appl. 
Eng. Agric. 30:179–185. 
Scharf, P.C., D.K. Shannon, H.L. Palm, K.A. Sudduth, 
S.T. Drummond, N.R. Kitchen, L.J. Mueller, V.C. 
Hubbard, and L.F. Oliveira. 2011. Sensor-based 
nitrogen applications out-performed producer-
chosen rates for corn in on-farm demonstra-
tions. Agron. J. 103:1683–1691. doi:10.2134/
agronj2011.0164
Scribner, E.A., W.A. Battaglin, R.J. Gilliom, and M.T. 
Meyer. 2007. Concentrations of glyphosate, its 
degradation product, aminomethylphosphonic 
acid, and glufosinate in ground- and surface-
water, rainfall, and soil samples collected in the 
United States, 2001-06. U.S. Geological Survey, 
Reston, VA. https://pubs.usgs.gov/sir/2007/5122/
pdf/SIR2007-5122.pdf (verified 28 Sept. 2017). 
Scribner, E.A., E.M. Thurman, D.A. Goolsby, M.T. 
Meyer, W.A. Battaglin, and D.W. Kolpin. 2005. 
Summary of significant results from studies of tri-
azine herbicides and their degradation products 
in surface water, ground water, and precipitation 
in the Midwestern United States during the 1990s. 
U.S. Geological Survey, Reston, VA. https://pubs.
usgs.gov/sir/2005/5094/pdf/SIR20055094.pdf (veri-
fied 28 Sept. 2017). 
Sebilo, M., B. Mayer, B. Nicolardot, G. Pinay, and A. 
Mariotti. 2013. Long-term fate of nitrate fertilizer 
in agricultural soils. Proc. Natl. Acad. Sci. USA 
110(45):18185–18189. doi:10.1073/pnas.1305372110
Sharda, A., A. Franzen, D.E. Clay, and J. Luck. 2018. 
Precision variable equipment. In: D.K. Shannon, 
D.E. Clay, and N.R. Kitchen, editors, Precision ag-
riculture basics. ASA, CSSA, SSSA, Madison, WI.
Slaughter, D.C., D.K. Giles, S.A. Fennimore, and R.F. 
Smith. 2008. Multispectral machine vision identi-
fication of lettuce and weed seedlings for auto-
mated weed control. Weed Technol. 22:378–384. 
doi:10.1614/WT-07-104.1
Snyder, C.S., and T.W. Bruulsema. 2007. Nutrient use 
efficiency and effectiveness in North America: Indi-
ces of agronomic and environmental benefit. Inter-
national Plant Nutrition Institute. Norcross, GA. 
http://www.ipni.net/ipniweb/portal.nsf/0/d58a3c
2deca9d7378525731e006066d5/$FILE/Revised%20
NUE%20update.pdf (verified 28 Sept. 2017).  
Søgaard, H.T., and I. Lund. 2007. Application ac-
curacy of a machine vision-controlled robotic 
micro-dosing system. Biosystems Eng. 96:315–322. 


---

220
doi:10.1016/j.biosystemseng.2006.11.009
Scientific and Technical Advisory Panel. 2011. Hy-
poxia and nutrient reduction in the coastal zone: 
Advice for prevention, remediation and research. 
STAP advisory document. STAP, Washington, 
DC. http://inweh.unu.edu/wp-content/up-
loads/2013/05/Hypoxia-and-Nutrient-Reduction-
in-the-Coastal-Zone.pdf (Verified 28 Sept. 2017). 
Stewart, W.M., D.W. Dibb, A.E. Johnston, and T.J. 
Smyth. 2005. The contribution of commercial 
fertilizer nutrients to food production. Agron. J. 
97:1–6. doi:10.2134/agronj2005.0001
Sudbrink, D.L., F.A. Harris, J.T. Robbins, and P.J. 
English. 2002. Site-specific management in Mis-
sissippi Delta cotton: Experimental field studies 
and on-farm application. [CD]. Proceedings of the 
2003 Beltwide Cotton Conference, Atlanta, 8-12 
Jan. 2002. National Cotton Council, Memphis. TN. 
Syers, J.K., A.E. Johnston, and D. Curtin. 2008. Efficien-
cy of soil and fertilizer phosphorus use. Fertilizer 
and Plant Nutrition Bulletin 18. FAO, Rome, Italy. 
Tian, L. 2002. Sensor-based precision chemical appli-
cation. In: F.S. Zazueta and J. Xin, editors, Pro-
ceedings of the World Congress of Computers in 
Agriculture and Natural Resources, Iguacu Falls, 
Brazil, 13-15 Mar. 2002. ASAE Publication Num-
ber 701P0301. ASAE, St. Joseph, MI. p. 279-289.
Tielen, J. 2010. The influence of organic matter on the 
efficacy of soil-applied herbicides: Options for 
the use of low dosages. MSc. thesis, Wageningen 
University. Wageningen, the Netherlands. 
Timmermann, C.R.G., and W. Kühbauch. 2003. The 
economic impact of site-specific weed control. Pre-
cis. Agric. 4:249–260. doi:10.1023/A:1024988022674
United States Environmental Protection Agency. 2016. 
Overview of greenhouse gases: Nitrous oxide 
emissions. United States Environmental Protection 
Agency, Washington, D.C. http://www3.epa.gov/cli-
matechange/ghgemissions/gases/n2o.html (verified 
28 Sept. 2017). 
United States Department of Agriculture Economic Research 
Service. 2013. Data set: U.S. fertilizer use and price. 
United States Department of Agriculture Economic 
Research Service. https://www.ers.usda.gov/data-prod-
ucts/fertilizer-use-and-price.aspx (28 Sept. 2017). 
United States Department of Agriculture Natural 
Resources Conservation Service. 2007. Preci-
sion agriculture: NRCS support for emerging 
technologies. Agronomy Technical Note No.1. 
United States Department of Agriculture Natural 
Resources Conservation Service. http://www.
nrcs.usda.gov/Internet/FSE_DOCUMENTS/stel-
prdb1043474.pdf (verified 28 Sept. 2017). 
Weed Science Society of America. 2014. Herbicide 
handbook of the WSSA. 10th ed. Weed Science 
Society of America, Champaign, IL. 
Zhu, H., Y. Lan, W. Wu, W.C. Hoffman, Y. Huang, X. 
Xue, J. Liang, and B. Fritz. 2010. Development of 
a PWM precision spraying controller for un-
manned aerial vehicles. J. Bionics Eng. 7:276–283. 
doi:10.1016/S1672-6529(10)60251-X
