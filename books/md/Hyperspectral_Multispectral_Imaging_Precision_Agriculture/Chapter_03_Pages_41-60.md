# Pages 41-60

*Source: Hyperspectral & Multispectral Imaging for PA, pages 41-60*

Agronomy 2023, 13, 863
image must be cropped into small tiles to accelerate the training and classiﬁcation. As a
kind of data preprocessing, cropping can produce new data by cropping the central pixels
of an image. Considering the town-based images in this study, three cropping sizes of
128 × 128, 256 × 256, and 512 × 512 px images were obtained and compared (Figure 2).
It can be found that the 256 × 256 px images were the most suitable size as the training,
validation, and test data sets.
128 灤128
256 灤256
512 灤512
Figure 2. Comparison of three image cropping sizes of 128 × 128, 256 × 256, and 512 × 512 px.
(2)
Training and test datasets
Two folders were created to deposit training and test datasets, which were named train
and test. The original GF-1 images and datasets used in the experiment were also deposited
in both folders. For the training folder, the cropped images, two folders of original images
named “src” and labeled samples named “label” were placed in the folder. For the test
folder, the folder named “prediction” was also created. When producing the datasets, the
cropped images were in one-to-one correspondence with corresponding labels. Each image
dataset was named using the natural numbers with the format *.png. Similarly, the labeled
samples were also named in accordance with the same rules (Figure 3).
1.png
10.png
100.png
1000.png
1001.png
1.png
10.png
100.png
1000.png
1001.png
Original 
images
Labeled 
samples
Figure 3. Original images and corresponding labeled samples.
(3)
Data normalization
Normalization is an important procedure for optimizing neural networks, which can
effectively reduce the inﬂuence among different datasets and improve the interactive speed
34


---

Agronomy 2023, 13, 863
of training models [22]. In this study, the min–max normalization was adopted to perform
the data normalization, which can perform the linear transformations of original data [23].
The pixel values of an image in the range (0, 255) were normalized to (0, 1). The speciﬁc
formula is shown in Equation (1).
xnew =
x −xmin
xmax −xmin
(1)
where xnew is the normalized value; x is the old value, xmax is the maximum value of
original pixel; and xmin is the minimum value of original pixel.
(4)
Data augmentation
Insufﬁcient training datasets will cause several severe problems such as unbalanced
samples, over-ﬁtting, or poor generalization ability in neural networks [24]. It is highly
necessary to carry out the data augmentation because we manually produce the training
samples. In addition, they are random and irregular for the spatial distribution of soybean
planting areas. To fully train the U-Net model, various samples are required to be derived
from data augmentation. Speciﬁcally, the scale transformation, horizontal and vertical ﬂip,
rotation, etc., were used to obtain more training datasets.
2.5. U-Net Model
The U-Net model was ﬁrst proposed by Ronneberger et al. based on the fully convo-
lutional networks (FCN) [25]. More speciﬁcally, convolutional layers and pooling layers
are used to extract features and transposed convolutional layers are adopted to revert
image sizes. The model was originally applied to the sematic segmentation of medical
images. Afterward, it was widely used in crop detection and classiﬁcation [26–28], due to
the advantages of the encoder-decoder structure and skipping networks. Previous studies
have shown that U-Net model has strong feature extraction abilities and good segmentation
effects even if the sample size is small. As shown in Figure 4, the structure is composed
of contracting path (encoder) and expansive path (decoder). In the down-sampling pro-
cess, every two convolutional layers form a convolution block and there are in total ﬁve
convolution blocks. In each up-sampling process, the convolution feature maps to the two
convolution layers are reduced, whose number is from the encoding path. In the process
of feature extraction, the size of a remote sensing image will be reduced when passing
through a pooling layer every time. For the U-Net network structure, feature extraction
and up-sampling are contacted to form a U-shaped structure.
64 64
64
128 128
128
256 256
256
512
512
512
1024
64 灤64
32 灤32
32 灤32
64 灤64
16 灤16
16 灤16
8 灤8
128 灤128
conv 3 灤3
conv 1 灤1
max pool
copy and crop
up-conv
1
Input 
image 
tile
Output 
segmentation 
map
Figure 4. Structure diagram of the U-Net model used in this study.
35


---

Agronomy 2023, 13, 863
2.6. Evaluation Metrics
The confusion matrix-based Accuracy, Recall, Precision, F1-score (F1), Intersection over
Union (IoU) and Mean Intersection over Union (MIoU) were selected as the evaluation
metrics to assess accuracy (Table 3) [29,30]. Accuracy is generally used to evaluate the overall
accuracy of the model. Recall is used to evaluate the classiﬁcation effect of test set. F1 is
used to comprehensively evaluate the classiﬁcation performance. IoU is used to calculate
the coincidence degree between target and prediction areas. MIoU is the evaluation index
to assess the prediction results of a network. The closer its value approaches 1, the better
the segmentation effect of the network is.
Table 3. Evaluation metrics for assessing accuracy.
Metric
Formula
Variable Explanation
Accuracy
Accuracy =
TP+TN
TP+TN+FP+FN
TP (true positives) are the number of pixels correctly classiﬁed as soybean planting
areas; TN (true negatives) represent the number of background pixels that are
predicted as background pixels; FP (false positives) represent the number of pixels
that are background pixels but misclassiﬁed as soybean planting areas; and FN
(false negatives) are the number of pixels that are soybean planting areas but
misclassiﬁed as background pixels.
Recall
Recall =
TP
TP+FN
Precision
Precision =
TP
TP+FP
F1-score
F1 = 2 ∗Precision∗Recall
Precision+Recall
IoU
IoU =
Pii
∑k
j=0 pij+∑k
j=0 pji−Pii
k is the number of categories; Pii is the number of correctly identiﬁed pixels of
category i; pij is the number of pixels that are category i but predicted as the category
j; and pji is the number of pixels that are category j but predicted as the category i.
MIoU
MIoU = 1
k
k
∑
i=0
Pii
∑k
j=0 pij+∑k
j=0 pji−Pii
3. Results and Discussion
3.1. Model Training
The curves of loss and accuracy based on the U-Net model are shown in Figure 5. As
seen in Figure 5a, the loss value gradually decreases with continuous training. When the
training epochs are 20 and 40, there is a little ﬂuctuation but it maintains about 0.0004 when
the number of training epochs reaches 50. As shown in Figure 5b, the training accuracy
steadily increases with the progression of training. When the epoch reaches 40, the Accuracy
exceeds 99% and reaches 99.51% as the epoch increases to 60. The Accuracy ﬁnally reaches
99.69%, indicating that the model has high classiﬁcation accuracy and achieves a good
training performance. Sixty epochs can be a good choice, after comprehensively considering
the training accuracy and speed. In addition, during the training process, it is also important
to adjust the model parameters. The learning rate and batch size are the two crucial
parameters [31]. The learning rate greatly inﬂuences the minimum ﬁnal convergence of the
model. In this study, we used Adam to adjust it from the default value and its value was
ﬁnally set to 0.0001. Batch size affects the model’s performance, large values lead to a poor
generalization ability but small values affect the model’s convergence. It was ﬁnally set to
four through a debugging process. The epoch of 100 was used to train the model.
We also mapped the training results for epochs 1, 10, 20, 30, 40, 50, 60, 70, 80, 90,
and 100. It is found that the prediction result is extremely poor for one epoch. Some
samples have no corners and many areas are not predicted and some pixels are not soybean
areas, showing that the model is not well-trained at the beginning. With the increase in
epochs, the prediction result gradually shows a better performance. When it reaches 60,
the classiﬁcation has already shown a good result, in which the training result reaches a
high coincidence with the labeled samples.
36


---

Agronomy 2023, 13, 863
Figure 5. Curves of (a) loss and (b) accuracy.
3.2. Inﬂuence of Cropping Size on Prediction Accuracy
In order to explore the optimal cropping size, three sizes of 128 × 128, 256 × 256, and
512 × 512 px were adopted to comparatively analyze its inﬂuence on accuracy. A total of
143 test images for the 128 × 128 px, 42 for the 256 × 256 px, and 12 for the 512 × 512 px
were cropped. Figures 6–8 compare the original images, labeled samples, and predicted
images for the three cropping sizes, respectively. In order to assure comparability, the
network parameters of the U-Net model were the same in the comparison experiments,
namely, the batch size was set to four and the epochs were set to 100. As shown in Table 4,
all the evaluation metrics are the highest for the cropping size of 256 × 256 px. There are
great differences in accuracy among the three cropping sizes, indicating that cropping sizes
have a nonnegligible inﬂuence on the U-Net model [32].
(1.png)
(2.png)
(52.png)
(118.png)
(1.png)
(2.png)
(52.png)
(118.png)
(1.png)
(2.png)
(52.png)
(118.png)
Original 
images
Labeled 
samples
Predicted 
images
Figure 6. The test results under the 128 × 128 px cropping size.
37


---

Agronomy 2023, 13, 863
(1.png)
(2.png)
(18.png)
(40.png)
(1.png)
(2.png)
(18.png)
(40.png)
(1.png)
(2.png)
(18.png)
(40.png)
Original 
images
Labeled
samples
Predicted 
images
Figure 7. The test results under the 256 × 256 px cropping size.
(1.png)
(4.png)
(8.png)
(12.png)
(1.png)
(4.png)
(8.png)
(12.png)
(1.png)
(4.png)
(8.png)
(12.png)
Original 
images
Labeled
samples
Predicted 
images
Figure 8. The test results under the 512 × 512 px cropping size.
Table 4. Comparisons of accuracy under different cropping sizes.
Cropping Size
Accuracy (%)
Recall (%)
Precision (%)
F1 (%)
IoU (%)
MIoU (%)
128 × 128
88.75
75.85
80.73
78.21
64.22
75.06
256 × 256
92.31
85.43
82.52
83.95
72.34
81.35
512 × 512
77.46
53.13
71.82
61.08
43.96
58.29
Figure 6 shows some test results under the 128 × 128 px cropping size. The overall
prediction effect is fairly good, however, the edges and corners in some images are not
accurately predicted. For the predicted image of 1.png, a large area is classiﬁed as soybean
planting areas but they are not really soybeans according to the labeled image. It can be
found that more pixels are misclassiﬁed as soybean planting areas. For the predicted image
38


---

Agronomy 2023, 13, 863
of 2.png, some small areas are identiﬁed as soybean planting areas, with an Accuracy of
88.75% and MIoU of 75.06%. As a whole, the integrity and completeness are worse for the
four images.
In comparison with Figure 6, the Accuracy reaches 92.31% under the 256 × 256 px
cropping size (Figure 7). The MIoU reaches 81.35% and the training accuracy of the model
reaches 99.69%. It is obvious that there are only subtle differences between predicted
images and labeled samples. The primary reason is that there are textural differences in
some corners, which causes the model not to achieve the ideal effect. More than 80% of
MIoU indicates that the overall performance achieves the desired results.
When the cropping size reaches 512 × 512 px, there are large misclassiﬁcation areas
(Figure 8), especially for the 12.png. More pixels are incorrectly predicted, resulting in an
Accuracy of less than 80%. The MIoU is only 58.29%, showing that the training effect is
not satisfactory.
3.3. Inﬂuence of Training Epochs on Prediction Accuracies
When training the datasets, the predicted map of each epoch was saved. It can be
found that with the increase in training epochs, the training effect becomes better. An
optimal model can be achieved when the accuracy reached its peak. As shown in Figure 9,
the test results are optimal when the training epoch is 60, and the predicted soybean
planting areas are closest to the labeled samples. When the training epoch is less than 60,
the test results show more or less misclassiﬁed pixels to a varying degree, especially for
the 24.png test image. A few background areas are misinterpreted as soybean planting
areas. This phenomenon shows that insufﬁcient training will lead to underﬁtting. When
the training epoch reaches 80 and 100, the misclassiﬁcation phenomena are slightly reduced
compared with the epoch of 60, however, more predicted pixels are produced. Combined
with Figure 5, when the training epoch reaches 60, the accuracy and loss reach the most
stable state. Excessive training does not increase the training effect and the epoch of 60 was
selected to train and test the model.
SQJ
SQJ
SQJ
SQJ
HSRFK
SQJ
SQJ
SQJ
SQJ
HSRFK
SQJ
SQJ
SQJ
SQJ
HSRFK
SQJ
SQJ
SQJ
SQJ
HSRFK
SQJ
SQJ
SQJ
SQJ
HSRFK
SQJ
SQJ
SQJ
SQJ
6DPSOHODEHOV
Figure 9. Visual comparison of extracted soybeans at different training epochs.
Figure 10 shows that the Accuracy, Recall, F1, IoU, and MIoU show a ﬁrst increase and
then a decrease in trend with the increase in training epochs. When the epochs reach 60, the
prediction accuracies are the highest with an MIoU of 81.36%, showing that the prediction
achieves good performance.
39


---

Agronomy 2023, 13, 863
 
Figure 10. Comparison of prediction accuracies at different training epochs.
3.4. Comparison of Prediction Accuracies among Different Models
SegNet [33] and DeepLabv3+ [34] deep learning network models were selected as the
comparative experiments to verify the U-Net model. The training epoch was set to 100, the
batch size was set to 4, and the cropping size was 256 × 256 px for the three models. Four
typical images of soybean planting areas were selected to compare the three models, and
their original images and corresponding labels are shown in Figure 11.
(1.png)
(15.png)
(23.png)
(40.png)
(1.png)
(15.png)
(23.png)
(40.png)
Original images
Sample labels
(a)
(b)
Figure 11. (a) Original sample images and (b) labeled samples.
As shown in Figure 12, the overall spatial distributions of soybean planting areas are
similar for the U-Net, SegNet, and DeepLabv3+ models but there are actually signiﬁcant
differences between them. It is obvious that the most similar test results to the labeled
samples are from the U-Net model. There are also some additional pixels that are mis-
classiﬁed soybean planting areas for U-Net and SegNet models but the extraction effect of
U-Net is better. More soybean planting areas are not fully identiﬁed for the SegNet model.
The relatively regular shaped soybean ﬁelds cannot be embodied. When analyzing the
predicted results from DeepLabv3+ model, it can be found that the boundaries of most
extracted areas are smoothed and do not show the angular shapes of soybean planting
40


---

Agronomy 2023, 13, 863
areas. In general, the Accuracy of the U-Net model reaches 92% and is improved by 4%
than the SegNet model. The MIoU reaches 81.35%, 71.31%, and 72.46%, respectively, for
the U-Net, SegNet, and DeepLabv3+, which is, respectively, improved by 10% and 9% for
U-Net compared with SegNet and DeepLabv3+.
(1.png)
(15.png)
(23.png)
(40.png)
(1.png)
(15.png)
(23.png)
(40.png)
U-Net
SegNet
(a)
(b)
(1.png)
(15.png)
(23.png)
(40.png)
Deeplabv3+
+
(c)
Figure 12. Comparison of identiﬁed soybean planting areas using the three models: (a) U-Net,
(b) SegNet, (c) DeepLabv3+.
4. Conclusions
It is necessary to detect images with good resolution in an advanced phase of the
vegetative cycle. The 2-meter-resolution fused GF-1 imagery and blooming and podding
stages are selected to accurately identify soybean planting areas. In addition, considering
the parameter optimization of the U-Net model, different cropping sizes, training epochs,
and comparative models are adopted to explore the inﬂuence of the U-Net model on the
identiﬁcation accuracy. The best U-Net model is obtained by comparing three cropping
sizes of 128 × 128, 256 × 256, and 512 × 512 px and 20, 40, 60, 80, and 100 training epochs.
The comparative analysis shows that the extraction effect is optimal when the cropping
size is 256 × 256 px, with an Accuracy of 92.31% and MIoU of 81.35%. Afterward, the
training epoch was set to 100 and every 20 epochs were extracted as comparisons. When
the number of training epochs reaches 60, the prediction result is optimal. After comparing
the SegNet and DeepLabv3+ models, the extraction effect of the U-Net model proved to
be the best. The cropping images were used to compare the extraction results rather than
a complete administrative division. When the separate identiﬁed images were merged
into an administrative division, there were some problems to be solved, such as seams
and boundaries among different soybean ﬁelds. This study can provide a methodological
reference for extracting planting areas of soybean or other crops. In a future study, sub-
meter remote sensing imagery can be used to further validate our model. In addition,
improved U-Net models by adding an attention mechanism, residual module, multi-scale
features, etc., can be adopted to further improve the identiﬁcation accuracy of soybean
planting areas.
Author Contributions: J.Z. and D.L. conceived and designed the experiments; S.Z. and T.X. per-
formed the experiments; S.Z., X.B. and L.H. analyzed the data; J.Z., W.H. and D.L. wrote and
proofread the paper. All authors have read and agreed to the published version of the manuscript.
Funding: This research was funded by the National Key Research and Development Program of
China (2019YFE0115200), the Natural Science Foundation of Anhui Province (2008085MF184), Science
and Technology Major Project of Anhui Province (202003a06020016), and the Excellent Scientiﬁc
Research and Innovation Team (2022AH010005).
41


---

Agronomy 2023, 13, 863
Data Availability Statement: Not applicable.
Conﬂicts of Interest: The authors declare no conﬂict of interest.
References
1.
Liu, X.; Jin, J.; Wang, G.; Herbert, S.J. Soybean yield physiology and development of high-yielding practices in Northeast China.
Field Crop. Res. 2008, 105, 157–171. [CrossRef]
2.
da Silva Junior, C.A.; Leonel-Junior, A.H.S.; Rossi, F.S.; Correia Filho, W.L.F.; de Barros Santiago, D.; de Oliveira-Júnior, J.F.;
Teodoro, P.E.; Lima, M.; Capristo-Silva, G.F. Mapping soybean planting area in midwest Brazil with remotely sensed images and
phenology-based algorithm using the Google Earth Engine platform. Comput. Electron. Agr. 2020, 169, 105194. [CrossRef]
3.
Monteiro, L.A.; Ramos, R.M.; Battisti, R.; Soares, J.R.; Oliveira, J.C.; Figueiredo, G.K.; Lamparelli, R.A.C.; Nendel, C.; Lana, M.A.
Potential use of data-driven models to estimate and predict soybean yields at national scale in Brazil. Int. J. Plant Prod. 2022, 16,
691–703. [CrossRef]
4.
Diao, C. Remote sensing phenological monitoring framework to characterize corn and soybean physiological growing stages.
Remote Sens. Environ. 2020, 248, 111960. [CrossRef]
5.
Santos, L.B.; Bastos, L.M.; de Oliveira, M.F.; Soares, P.L.M.; Ciampitti, I.A.; da Silva, R.P. Identifying nematode damage on soybean
through remote sensing and machine learning techniques. Agronomy 2022, 12, 2404. [CrossRef]
6.
Chang, J.; Hansen, M.C.; Pittman, K.; Carroll, M.; DiMiceli, C. Corn and soybean mapping in the United States using MODIS
time-series data sets. Agron. J. 2007, 99, 1654–1664. [CrossRef]
7.
Huang, J.; Hou, Y.; Su, W.; Liu, J.; Zhu, D. Mapping corn and soybean cropped area with GF-1 WFV data. Trans. Chin. Soc. Agric.
Eng. 2017, 33, 164–170.
8.
Zhong, L.; Gong, P.; Biging, G.S. Efﬁcient corn and soybean mapping with temporal extendability: A multi-year experiment using
Landsat imagery. Remote Sens. Environ. 2014, 140, 1–13. [CrossRef]
9.
Zhu, M.; She, B.; Huang, L.; Zhang, D.; Xu, H.; Yang, X. Identiﬁcation of soybean based on Sentinel-1/2 SAR and MSI imagery
under a complex planting structure. Ecol. Inform. 2022, 72, 101825. [CrossRef]
10.
Ran ¯delovi´c, P.; Ðor ¯devi´c, V.; Mili´c, S.; Baleševi´c-Tubi´c, S.; Petrovi´c, K.; Miladinovi´c, J.; Ðuki´c, V. Prediction of soybean plant
density using a machine learning model and vegetation indices extracted from RGB images taken with a UAV. Agronomy 2020,
10, 1108. [CrossRef]
11.
Habibi, L.N.; Watanabe, T.; Matsui, T.; Tanaka, T.S. Machine learning techniques to predict soybean plant density using UAV and
satellite-based remote sensing. Remote Sens. 2021, 13, 2548. [CrossRef]
12.
Yang, Q.; She, B.; Huang, L.; Yang, Y.; Zhang, G.; Zhang, M.; Hong, Q.; Zhang, D. Extraction of soybean planting area based on
feature fusion technology of multi-source low altitude unmanned aerial vehicle images. Ecol. Inform. 2022, 70, 101715. [CrossRef]
13.
Zhao, J.; Wang, J.; Qian, H.; Zhan, Y.; Lei, Y. Extraction of winter-wheat planting areas using a combination of U-Net and CBAM.
Agronomy 2022, 12, 2965. [CrossRef]
14.
Shen, Y.; Li, Q.; Du, X.; Wang, H.; Zhang, Y. Indicative features for identifying corn and soybean using remote sensing imagery at
middle and later growth season. Natl. Remote Sens. Bull. 2022, 26, 1410–1422.
15.
Paludo, A.; Becker, W.R.; Richetti, J.; Silva, L.C.D.A.; Johann, J.A. Mapping summer soybean and corn with remote sensing on
Google Earth Engine cloud computing in Parana state–Brazil. Int. J. Digital Earth 2020, 13, 1624–1636. [CrossRef]
16.
Xu, J.; Zhu, Y.; Zhong, R.; Lin, Z.; Xu, J.; Jiang, H.; Huang, J.; Li, H.; Lin, T. DeepCropMapping: A multi-temporal deep learning
approach with improved spatial generalizability for dynamic corn and soybean mapping. Remote Sens. Environ. 2020, 247, 111946.
[CrossRef]
17.
Seo, B.; Lee, J.; Lee, K.D.; Hong, S.; Kang, S. Improving remotely-sensed crop monitoring by NDVI-based crop phenology
estimators for corn and soybeans in Iowa and Illinois, USA. Field Crop. Res. 2019, 238, 113–128. [CrossRef]
18.
Solórzano, J.V.; Mas, J.F.; Gao, Y.; Gallardo-Cruz, J.A. Land use land cover classiﬁcation with U-net: Advantages of combining
sentinel-1 and sentinel-2 imagery. Remote Sens. 2021, 13, 3600. [CrossRef]
19.
Yao, Y.; Liang, S.; Fisher, J.B.; Zhang, Y.; Cheng, J.; Chen, J.; Jia, K.; Zhang, X.; Bei, X.; Shang, K.; et al. A novel NIR–red spectral
domain evapotranspiration model from the Chinese GF-1 satellite: Application to the Huailai agricultural region of China. IEEE
Trans. Geosci. Remote Sens. 2020, 59, 4105–4119. [CrossRef]
20.
Sun, W.; Tian, Y.; Mu, X.; Zhai, J.; Gao, P.; Zhao, G. Loess landslide inventory map based on GF-1 satellite imagery. Remote Sens.
2017, 9, 314. [CrossRef]
21.
Li, J.; Chen, X.; Tian, L.; Huang, J.; Feng, L. Improved capabilities of the Chinese high-resolution remote sensing satellite GF-1 for
monitoring suspended particulate matter (SPM) in inland waters: Radiometric and spatial considerations. ISPRS J. Photogramm.
Remote Sens. 2015, 106, 145–156. [CrossRef]
22.
Sola, J.; Sevilla, J. Importance of input data normalization for the application of neural networks to complex industrial problems.
IEEE Trans. Nucl. Sci. 1997, 44, 1464–1468. [CrossRef]
23.
Saranya, C.; Manikandan, G. A study on normalization techniques for privacy preserving data mining. Int. J. Eng. Technol. 2013,
5, 2701–2704.
24.
Wambugu, N.; Chen, Y.; Xiao, Z.; Tan, K.; Wei, M.; Liu, X.; Li, J. Hyperspectral image classiﬁcation on insufﬁcient-sample and
feature learning using deep neural networks: A review. Int. J. Appl. Earth Observ. Geoinform. 2021, 105, 102603. [CrossRef]
42


---

Agronomy 2023, 13, 863
25.
Ronneberger, O.; Fischer, P.; Brox, T. U-net: Convolutional networks for biomedical image segmentation. In International Conference
on Medical Image Computing and Computer-Assisted Intervention; Springer: Cham, Switzerland, 2015; pp. 234–241.
26.
Freudenberg, M.; Nölke, N.; Agostini, A.; Urban, K.; Wörgötter, F.; Kleinn, C. Large scale palm tree detection in high resolution
satellite images using U-Net. Remote Sens. 2019, 11, 312. [CrossRef]
27.
Liu, G.; Bai, L.; Zhao, M.; Zang, H.; Zheng, G. Segmentation of wheat farmland with improved U-Net on drone images. J. Appl.
Remote Sens. 2022, 16, 034511. [CrossRef]
28.
Zhang, S.; Zhang, C. Modiﬁed U-Net for plant diseased leaf image segmentation. Comput. Electron. Agric. 2023, 204, 107511.
[CrossRef]
29.
Liu, X.; Liu, X.; Wang, Z.; Huang, G.; Shu, R. Classiﬁcation of laser footprint based on random forest in mountainous area using
GLAS full-waveform features. IEEE J. Sel. Topics Appl. Earth Observ. Remote Sens. 2022, 15, 2284–2297. [CrossRef]
30.
Behera, S.K.; Rath, A.K.; Sethy, P.K. Fruits yield estimation using Faster R-CNN with MIoU. Multimed. Tools Appl. 2021, 80,
19043–19056. [CrossRef]
31.
Lee, S.; He, C.; Avestimehr, S. Achieving small-batch accuracy with large-batch scalability via Hessian-aware learning rate
adjustment. Neural Netw. 2023, 158, 1–14. [CrossRef]
32.
Dong, X.; Lei, Y.; Wang, T.; Thomas, M.; Tang, L.; Curran, W.J.; Liu, T.; Yang, X. Automatic multiorgan segmentation in thorax CT
images using U-net-GAN. Med. Phys. 2019, 46, 2157–2168. [CrossRef]
33.
Badrinarayanan, V.; Kendall, A.; Cipolla, R. Segnet: A deep convolutional encoder-decoder architecture for image segmentation.
IEEE Trans. Pattern Anal. Mach. Intell. 2017, 39, 2481–2495. [CrossRef]
34.
Chen, L.C.; Zhu, Y.; Papandreou, G.; Schroff, F.; Adam, H. Encoder-decoder with atrous separable convolution for semantic image
segmentation. In Proceedings of the European Conference on Computer Vision (ECCV), Munich, Germany, 8–14 September 2018;
pp. 801–818.
Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
43


---

Citation: Wu, Q.; Zhang, Y.; Xie, M.;
Zhao, Z.; Yang, L.; Liu, J.; Hou, D.
Estimation of Fv/Fm in Spring
Wheat Using UAV-Based
Multispectral and RGB Imagery with
Multiple Machine Learning Methods.
Agronomy 2023, 13, 1003. https://
doi.org/10.3390/agronomy13041003
Academic Editors: Jinling Zhao and
Chuanjian Wang
Received: 20 February 2023
Revised: 25 March 2023
Accepted: 28 March 2023
Published: 29 March 2023
Copyright:
© 2023 by the authors.
Licensee MDPI, Basel, Switzerland.
This article is an open access article
distributed
under
the
terms
and
conditions of the Creative Commons
Attribution (CC BY) license (https://
creativecommons.org/licenses/by/
4.0/).
agronomy
Article
Estimation of Fv/Fm in Spring Wheat Using UAV-Based
Multispectral and RGB Imagery with Multiple Machine
Learning Methods
Qiang Wu 1, Yongping Zhang 1,*, Min Xie 1,*, Zhiwei Zhao 1, Lei Yang 2, Jie Liu 3 and Dingyi Hou 4
1
College of Agronomy, Inner Mongolia Agricultural University, Huhhot 010019, China
2
Bayannaoer Academy of Agricultural and Animal Sciences, Bayannaoer 015000, China
3
School of Biological Science and Technology, Baotou Teachers’ College, Baotou 014031, China
4
Chifeng Forest and Grassland Protection and Development Center, Chifeng 024005, China
*
Correspondence: imauzyp@imau.edu.cn (Y.Z.); xiemin@imau.edu.cn (M.X.)
Abstract: The maximum quantum efﬁciency of photosystem II (Fv/Fm) is a widely used indicator of
photosynthetic health in plants. Remote sensing of Fv/Fm using MS (multispectral) and RGB imagery
has the potential to enable high-throughput screening of plant health in agricultural and ecological
applications. This study aimed to estimate Fv/Fm in spring wheat at an experimental base in
Hanghou County, Inner Mongolia, from 2020 to 2021. RGB and MS images were obtained at the wheat
ﬂowering stage using a Da-Jiang Phantom 4 multispectral drone. A total of 51 vegetation indices
were constructed, and the measured Fv/Fm of wheat on the ground was obtained simultaneously
using a Handy PEA plant efﬁciency analyzer. The performance of 26 machine learning algorithms
for estimating Fv/Fm using RGB and multispectral imagery was compared. The ﬁndings revealed
that a majority of the multispectral vegetation indices and approximately half of the RGB vegetation
indices demonstrated a strong correlation with Fv/Fm, as evidenced by an absolute correlation
coefﬁcient greater than 0.75. The Gradient Boosting Regressor (GBR) was the optimal estimation
model for RGB, with the important features being RGBVI and ExR. The Huber model was the optimal
estimation model for MS, with the important feature being MSAVI2. The Automatic Relevance
Determination (ARD) was the optimal estimation model for the combination (RGB + MS), with the
important features being SIPI, ExR, and VEG. The highest accuracy was achieved using the ARD
model for estimating Fv/Fm with RGB + MS vegetation indices on the test sets (Test set MAE = 0.019,
MSE = 0.001, RMSE = 0.024, R2 = 0.925, RMSLE = 0.014, MAPE = 0.026). The combined analysis
suggests that extracting vegetation indices (SIPI, ExR, and VEG) from RGB and MS remote images
by UAV as input variables of the model and using the ARD model can signiﬁcantly improve the
accuracy of Fv/Fm estimation at ﬂowering stage. This approach provides new technical support for
rapid and accurate monitoring of Fv/Fm in spring wheat in the Hetao Irrigation District.
Keywords: Fv/Fm; UAV; remote sensing; wheat; machine learning
1. Introduction
Spring wheat is an important crop in northern China, with a wide planting range and
high yields. The Hetao Irrigation District is one of the major production areas for spring
wheat in China, and it plays a signiﬁcant role in ensuring food security [1]. Chlorophyll
ﬂuorescence has proven to be a useful indicator of photosynthetic system health and is
widely employed in assessing photosynthesis [2]. Fv/Fm, a commonly used chlorophyll
ﬂuorescence parameter, represents the ratio of variable ﬂuorescence (Fv) to maximum ﬂuo-
rescence (Fm) of chlorophyll. Fv represents the ﬂuorescence emitted by open PSII reaction
centers, whereas Fm represents the maximum ﬂuorescence emitted by fully open PSII
reaction centers under saturating light conditions. Fv/Fm reﬂects the efﬁciency of energy
transfer within the PSII antenna and the proportion of open PSII reaction centers [3,4]. The
Agronomy 2023, 13, 1003. https://doi.org/10.3390/agronomy13041003
https://www.mdpi.com/journal/agronomy
44


---

Agronomy 2023, 13, 1003
Fv/Fm parameter is critical in understanding the physiological status of plants and is a
measure of a plant’s capacity to convert light energy into chemical energy, which can offer
insights into the health and productivity of crops [5]. In the case of spring wheat, Fv/Fm
can be utilized to monitor crop growth and identify potential stress factors, such as water
and nutrient deﬁciencies, that may adversely impact crop yield [6]. Traditionally, Fv/Fm
has been estimated using portable instruments such as pulse amplitude modulated (PAM)
ﬂuorometers, which necessitate darkening the leaf with a leaf clamp for 15–20 min before
measurement. PAM measurements can be laborious and time-consuming, particularly
when large areas require monitoring. To overcome these limitations, researchers have
explored the use of remote sensing technology.
Remote sensing is a powerful tool for monitoring plant growth. Remote sensing ap-
proaches retrieve chlorophyll ﬂuorescence, which is excited by the absorption of sunlight,
using spectral reﬂectance. Since the ﬂuorescence emission spectrum is superimposed on
leaf or canopy reﬂectance that can be obtained by handheld, ground-mounted, aerial, or
space-borne sensors, remote sensing technique opens a new way for upscaling chloro-
phyll ﬂuorescence from leaf to landscape levels. Fv/Fm has been estimated in many
studies. Zhao et al. [7] collected spectral data and Fv/Fm values from potato leaves using
a hyperspectral imaging system and a closed chlorophyll ﬂuorescence imaging system,
decomposed the spectral data by continuous wavelet transform (CWT), and developed
an estimation model using partial least squares. Yi et al. [8] used hyperspectral and PAM
ﬂuorescence data along with correlation and regression analyses to develop Fv/Fm es-
timation models for aspen and cherry leaves. Jia et al. [9] calculated vegetation index
using hyperspectral data to estimate Fv/Fm for wheat through linear regression. With
these Fv/Fm estimation studies, the time-consuming issue of traditional ﬂuorescence deter-
mination methods were addressed, but ground-based hyperspectral data collection was
not only expensive but also incapable of estimating Fv/Fm at high spatial and temporal
resolution. Unmanned aerial vehicle (UAVs) equipped with RGB sensors and multispectral
sensors may solve the problem at low cost [10]. Most research on estimating Fv/Fm has pri-
marily relied on ground-based hyperspectral measurements, with few studies employing
unmanned aerial vehicles equipped with multispectral and visible sensors. This study ﬁlls
a critical gap in the literature by demonstrating the feasibility of using UAV-based remote
sensing to estimate Fv/Fm, offering new opportunities for efﬁcient and high-throughput
monitoring of plant health and productivity.
Machine learning techniques have revolutionized the ﬁeld of data analysis by iden-
tifying complex patterns and trends that are often challenging to detect using traditional
methods. In recent years, the application of machine learning methods to analyze data ac-
quired by UAVs has gained signiﬁcant traction [11–15]. However, the majority of previous
studies have focused on using a limited number of machine learning methods (one to four)
to estimate the desired parameters, with few investigations comparing the performance
of more than twenty different techniques. Given the subtle variation of Fv/Fm and the
limited spectral resolution of multispectral and RGB sensors compared to hyperspectral, it
is crucial to employ multiple machine learning methods to achieve higher accuracy. This
approach allows for the exploitation of the complementarity of various algorithms and
enables robust and comprehensive estimation of Fv/Fm from remote sensing data. In this
study, the goal is to estimate Fv/Fm in spring wheat using UAV-acquired RGB and MS
remote sensing data by multiple machine learning methods to improve accuracy, which is
important for rapid and accurate detection of wheat stress and timely adjustment of ﬁeld
management measures.
2. Materials and Methods
2.1. Study Site and Experimental Design
During the wheat ﬂowering stage, both RGB and MS remote sensing images were
obtained, resulting in the calculation of 51 vegetation indices (comprising 25 RGB and
26 multispectral). Following this, critical spectral features were extracted, while multi-
45


---

Agronomy 2023, 13, 1003
collinearity was eliminated, and feature selection was conducted to estimate the Fv/Fm
values. An array of 26 machine learning techniques were utilized, with their respective
performances assessed based on accuracy, stability, and interpretability. In conclusion, a
high-precision UAV remote sensing monitoring model for the Fv/Fm of spring wheat in
the Hetao Irrigation District was developed, thus providing a robust scientiﬁc foundation
and theoretical underpinning for local agricultural advancement.
The study was conducted from 2020 to 2021 at the experimental ﬁeld of the Bayannur
Institute of Agriculture and Animal Husbandry Science, located in the Inner Mongolia
Autonomous Region at 40◦04′ N, 10◦03′ E and an altitude of 1038 m above sea level
(Figure 1). The soil type at the experimental site was loam, and the baseline fertility
information is presented in Table 1. A split-plot design was utilized, with nitrogen (N)
fertilizer application methods serving as the main plot and cultivar as the subplot. The
main plot, which included ﬁve levels (CK, N1, N2, N3, and N4), featured various N
application methods. N1 (0.8/0.2), N2 (0.7/0.3), N3 (0.5/0.5), and N4 (0.3/0.7) had the
same N application rate of 180 kg/ha but differed in seeding fertilizer rates and follow-up
fertilizer rates, while CK had no fertilizer applied. The subplot comprised three cultivars of
spring wheat: “Baimai 13”, “Nongmai 730”, and “Nongmai 482”. The experiment included
a total of 15 treatments with three replications, resulting in 45 experimental plots, each
measuring 12 m2. The plots were arranged in randomized groups. The sowing rate was
set at 300 kg/ha. Phosphorus fertilizer was applied as a basal fertilizer during sowing,
and no potassium fertilizer was applied during the entire reproductive phase. Three ﬂood
irrigations were performed at the tillering, heading, and grain ﬁlling stages, each with a
volume of 900 m3/ha.
 
Figure 1. Geographical location of the experimental site.
46


---

Agronomy 2023, 13, 1003
Table 1. Soil base fertility information of the experimental site.
Year
Organic Matter
(g/kg)
Alkaline-N
(mg/kg)
Available-P
(mg/kg)
Available-K
(mg/kg)
PH
2020
14.31
59.63
21.32
117.71
7.62
2021
13.94
56.27
20.83
110.47
7.59
2.2. UAV Multispectral Data Acquisition and Processing
Remote images were obtained during the ﬂowering stage of the wheat plant (12 June
2020; 15 June 2021) using a DJI Phantom 4 multispectral drone (Da-Jiang Innovations,
Shenzhen, China). The drone (P4M, Figure 2) features 6 CMOS, including 1 color sensor
(ISO: 200–800) for visible (RGB) imaging and 5 monochrome sensors (Table 2) for multi-
spectral (MS) imaging. The images were acquired on clear and windless days, with a ﬁxed
and consistent takeoff location. The D-RTK 2 (Da-Jiang Innovations, Shenzhen, China)
high-precision GNSS mobile station was utilized to assist in the positioning of the UAV and
enhance its positioning accuracy. Prior to takeoff, the UAV was manually placed directly
above three reﬂectivity gray plates of 20%, 40%, and 60%, and reﬂectivity plate photos were
taken. The ﬂight path was automatically planned by DJI GS Pro (Da-Jiang Innovations,
Shenzhen, China) after calculating the current solar azimuth, with a ﬂight altitude of 30 m,
the ground sampling distance was 1.59 cm/pixel, a heading overlap of 85%, and a collateral
overlap of 80%. Following the ﬂight, DJI Terra (Da-Jiang Innovations, Shenzhen, China)
was used to perform radiometric correction for multispectral images, followed by image
stitching to generate a single-band reﬂectivity orthophoto. RGB images were stitched to
produce color ortho images without a radiation correction step.
Figure 2. A photo for Phantom 4 multispectral.
Table 2. Spectral parameters of multispectral sensors.
Band
Center Wavelength/nm
Bandwidth/nm
Blue (B)
450
16
Green (G)
560
16
Red (R)
650
16
Red Edge (RE)
730
16
Infrared (NIR)
840
26
2.3. Construction and Selection of Spectral Indices
The digital number values for each RGB band and the reﬂectance of each MS band in
each treatment plot were extracted using the zonal statistics function of ENVI. Subsequently,
two types of vegetation indices (VIs) were computed, as presented in Tables 3 and 4.
47


---

Agronomy 2023, 13, 1003
Table 3. Vegetation indices based on RGB digital number value and calculation method.
Index Name
Calculation Formula
References
Red (R), Green (G), Blue (B)
Raw digital number value of each band
/
Normalized Red
r = R/(R + G + B)
/
Normalized Green
g = G/(R + G + B)
/
Normalized Blue
b = B/(R + G + B)
/
Green Red Ratio Index
GRRI = G/R
/
Green Blue Ratio Index
GBRI = G/B
/
Red Blue Ratio Index
RBRI = R/B
/
Excess Red Vegetation Index
ExR = 1.4 × r −g
[16]
Excess Green Vegetation Index
ExG = 2 × g −r −b
[16]
Excess Blue Vegetation Index
ExB = 1.4 × b −g
[16]
Excess Green Minus Excess Red Index
ExGR = ExG −ExR
[16]
Woebbecke Index
WI = (G −B)/(G + R)
[17]
Normalized Difference Index
NDI = (r −g)/(r + g + 0.01)
[17]
Color Intensity
INT = (R + B + G)/3
[18]
Green Leaf Index 1
GLI1 = (2 × G −R −B)/(2 × G + R + B)
[19]
Green Leaf Index 2
GLI2 = (2 × G −R + B)/(2 × G + R + B)
[19]
Vegetative Index
VEG = G/

R(2/3) × b(1/3)
[20]
Combination
COM = 0.25 × ExG + 0.3 × ExGR + 0.33 × CIVE + 0.12 × VEG
[21]
Color Index of Vegetation
CIVE = 0.441 × r −0.811 × g + 0.3856 × b + 18.79
[22]
Normalized Green–Red Vegetation Index
NGRVI = (G −R)/(G + R)
[23]
Kawashima Index
IKAW = (R −B)/(R + B)
[24]
Visible-band difference vegetation Index
VDVI = (2 × g −r −b)/(2 × g + r + b)
[25]
Visible Atmospherically Resistance Index
VARI = (g −r)/(g + r −b)
[26]
Principal Component Analysis Index
IPCA = 0.994×|R −B|+0.961×|G −B|+0.914×|G −R|
[27]
Modiﬁed Green Red Vegetation Index
MGRVI =

G2 −R2
/

G2 + R2
[28]
Red Green Blue Vegetation Index
RGBVI =

G2 −B × R

/

G2 + B × R

[28]
Table 4. Vegetation indices based on MS sing-band reﬂectance and calculation method.
Index Name
Calculation Formula
References
Difference vegetation index
DVI = Rnir −Rred
[29]
Enhanced Vegetation Index
EVI = 2.5 × (Rnir −Rred)/(Rnir + 6 × Rred −7.5 × Rblue + 1)
[29]
Leaf chlorophyll index
LCI = (R nir −Rrededge

/(Rnir + Rred)
[29]
Green Normalized
Difference Vegetation
GNDVI =

Rnir −Rgreen

/

Rnir + Rgreen

[30]
Ratio Between NIR and
Green Bands
VI(nir/green) = Rnir /Rgreen
[31]
Ratio Between NIR and
Red Bands
VI(nir/red) = Rnir /Rred
[32]
Ratio Between NIR and Red
Edge Bands
VI(nir/rededge) = Rnir /Rrededge
[33]
Napierian Logarithm of The
Red Edge
lnRE = 100 × (lnnir −lnred)
[34]
Modiﬁed Soil-Adjusted
Vegetation Index 1
MSAVI1 = (1 + L)

Rnir−Rred
Rnir+Rred+L

(L = 0.1)
[35]
Modiﬁed Soil-Adjusted
Vegetation Index 2
MSAVI2 = Rnir + 0.5 −

(2 × Rnir + 1)2 −8 × (Rnir −Rred)/2
[35]
Optimized Soil-Adjusted
Vegetation Index
OSAVI = (1 + 0.16) ×
(Rnir−Rred)
(Rnir+Rred+0.16)
[36]
Modiﬁed Triangular Vegetation
Index 2
MTVI2 =
1.5×[1.2×(Rnir −Rgreen )−2.5×(Rred −Rgreen )]

(2×Rnir+1)2−(6×Rnir−5×√Rred )−0.5
[37]
Normalized Difference Red
Edge Index
NDRE = (Rnir −Rrededge )
(Rnir +Rrededge )
[38]
Normalized Difference
Vegetation Index
NDVI = (Rnir −Rred )
(Rnir +Rred )
[39]
48


---

Agronomy 2023, 13, 1003
Table 4. Cont.
Index Name
Calculation Formula
References
Modiﬁed Simple Radio
MSR = (Rnir −Rred −1)/
√Rnir + Rred + 1

[40]
Soil-Adjusted Vegetation Index
SAVI =
(Rnir−Rred)
(Rnir+Rred+0.5) × (1 + 0.5)
[41]
Simpliﬁed Canopy Chlorophyll
Content Index
SCCCI = NDRE
NDVI
[42]
Modiﬁed Chlorophyll
Absorption Reﬂectance Index
MCARI =

Rrededge −Rred −0.2 ×

Rrededge −Rgreen

×
 Rrededge
Rred

[43]
Structure-Insensitive
Pigment Index
SIPI = (Rnir −Rblue )
(Rnir+Rred)
[44]
Transformed Chlorophyll
Absorption Reﬂectance Index
TCARI = 3 ×

Rrededge −Rred

−0.2 ×

Rrededge −Rgreen

×
 Rrededge
Rred

[45]
Normalized Difference Index
NDI = (Rnir −Rrededge )
(Rnir +Rred )
[46]
Red-Edge Chlorophyll Index 1
Cl1 =
Rnir
Rrededge −1
[47]
Red-Edge Chlorophyll Index 2
Cl2 = Rrededge
Rgreen
−1
[48]
Modiﬁed Chlorophyll
Absorption Reﬂectance Index 2
MCARI2 = 1.5 × (2.5×(Rnir −Rrededge )−1.3×(Rnir −Rgreen))
(2×(Rnir+1)2−(6×Rnir−5×(Rred)2)−0.5)
[49]
TCARI/OSAVI
TCARI
OSAVI
[49]
MCARI/OSAVI
MCARI
OSAVI
[49]
2.4. Fluorescence Data Acquisition and Processing
The collection of ﬂuorescence data was synchronized with the UAV ﬂight, and the
ﬂuorescence information of wheat canopy leaves was obtained using the Handy PEA plant
efﬁciency analyzer (Hansatech Instruments Ltd., Norfolk, UK). In each plot, 20 leaves were
randomly collected, and the average value was adopted as a representative value of the
plant. Prior to collection, the target leaves were subjected to a dark treatment for 20 min
using the leaf clips that were provided with the instrument.
2.5. Construction of Regression Model
In this study, 26 machine learning regression models (listed in Table 5) were devel-
oped using PyCaret to estimate Fv/Fm. PyCaret is a user-friendly, open source, low-code
machine learning library in Python that enables users to easily prepare data, train and eval-
uate machine learning models, and deploy models to production. PyCaret offers various
features for data preparation, feature engineering, model training and evaluation, model
interpretation, and model deployment. Additionally, it includes built-in visualizations and
interactive plots that help users to interpret model results.
Table 5. Machine learning models.
Model
Abbreviation
References
AdaBoost Regressor
ADA
[50]
Automatic Relevance Determination
ARD
[51]
Bayesian Ridge
BR
[52]
CatBoost Regressor
CatBoost
[53]
Decision Tree Regressor
DT
[54]
Dummy Regressor
Dummy
[55]
Elastic Net
EN
[56]
Extra Trees Regressor
ET
[57]
Extreme Gradient Boosting
EGB
[58]
Gradient Boosting Regressor
GBR
[59]
Huber Regressor
Huber
[60]
K Neighbors Regressor
KNN
[61]
Kernel Ridge
KR
[62]
Lasso Least Angle Regression
LLAR
[63]
Lasso Regression
Lasso
[64]
49


---

Agronomy 2023, 13, 1003
Table 5. Cont.
Model
Abbreviation
References
Least Angle Regression
LAR
[63]
Light Gradient Boosting Machine
LGBM
[65]
Linear Regression
LR
[66]
Multilayer Perceptron Regressor
MLP
[67]
Orthogonal Matching Pursuit
OMP
[68]
Passive Aggressive Regressor
PAR
[69]
Random Forest Regressor
RF
[70]
Random Sample Consensus
RANSC
[71]
Ridge Regression
Ridge
[72]
Support Vector Machine Regression
SVM
[73]
TheilSen Regressor
TR
[74]
To prepare the data, a normalization technique was applied to transform the data
into a ﬁxed range between 0 and 1, thereby ensuring that all features were on the same
scale. Multicollinearity, which refers to high correlation between multiple features, was
addressed by removing highly correlated features to ensure data stability.
Feature selection was performed to select key features and reduce noise, thereby
enhancing the accuracy and efﬁciency of the algorithm. Once all the models were built,
the model with the highest accuracy was selected based on the accuracy ranking, and
hyperparameter optimization was conducted to further improve model accuracy. This
study used the feature selection scheme of the embedding method, implemented by calling
the SelectFromModel API in sklearn, relying on the algorithmic model of random forests.
2.6. Segmentation of Dataset and Accuracy Evaluation
The 90 samples were randomly partitioned into a training set and a test set in a
0.7/0.3 ratio; a K-fold cross-validation (K = 5) was employed to train and optimize the
model. Seven indicators were utilized to assess the accuracy of the model in the test set:
MAE (Mean Absolute Error) is a measure of the average magnitude of the errors in a
set of predictions, without considering their direction. It measures the average absolute
difference between the actual and predicted values. A smaller MAE indicates a more
accurate prediction;
MSE (Mean Squared Error) is a measure of the average magnitude of the errors in a
set of predictions, considering both the magnitude and direction of the errors. It measures
the average of the squared differences between the actual and predicted values. A smaller
MSE indicates a more accurate prediction;
R2 (Coefﬁcient of Determination) is a statistical measure that represents the proportion
of the variance in the dependent variable that is predictable from the independent variables.
In regression analysis, R2 is used to evaluate the goodness of ﬁt of the model. Generally, it
ranges from 0 to 1, with a higher value indicating a better ﬁt. An R2 of 1 indicates that the
model perfectly predicts the target variable, while an R2 of 0 indicates that the model does
not explain any variance in the target variable;
RMSE (Root Mean Squared Error) is the square root of MSE. It is a measure of the
average magnitude of the errors in a set of predictions, considering both the magnitude
and direction of the errors. A smaller RMSE indicates a more accurate prediction;
RMSLE (Root Mean Squared Logarithmic Error) is similar to RMSE, but instead of
taking the difference between the actual and predicted values, it takes the logarithmic
difference. It is used in cases where the target variable has a skewed distribution;
MAPE (Mean Absolute Percentage Error) is a measure of the average error as a
percentage of the actual values. It measures the average percentage difference between the
actual and predicted values. A lower MAPE indicates a more accurate prediction;
TT (Total Time) is deﬁned as the amount of time spent on building the machine
learning model. The value of TT represents the computational cost of constructing the
50


---

Agronomy 2023, 13, 1003
model, including the time spent on training and validating the model. A smaller value of
TT indicates that the model has a lower computational cost and can be built more efﬁciently.
This can be beneﬁcial in scenarios where the model needs to be constructed in a timely
manner, or when computational resources are limited. A lower TT value also indicates that
the model may be more scalable and can be trained on larger datasets without excessive
computational cost.
MAE = 1
n
n
∑
i=1
|yi −ˆy|
(1)
MSE = ∑n
i=1 (yi −ˆyi)2
n
(2)
RMSE =

∑n
i=1 (yi −ˆyi)2
n
(3)
R2 = 1 −∑n
i=1 (yi −ˆyi)2
∑n
i=1

yi −
−yi
2
(4)
RMSLE =

1
n ∑
i=1
(log(yi + 1) −log( ˆyi + 1))2
(5)
MAPE = 100%
n
n
∑
i=1

ˆyi −yi
yi

(6)
where n is the number of samples, yi is the observed value,
−yi is the mean of the observed
value, and ˆyi is the predicted value.
3. Results
3.1. Basic Statistical Information of the Fv/Fm Dataset
As shown in Table 6, the basic statistics of the measured Fv/Fm, indicating a range
of values with a minimum of 0.550, a maximum of 0.848, a mean of 0.773, a standard
deviation of 0.081, and a coefﬁcient of variation (CV%) of 10.4. These statistics suggest that
the Fv/Fm measurements demonstrate moderate variability within the total dataset. Both
the training and test sets were derived from the total dataset and displayed similar ranges
of Fv/Fm values. Speciﬁcally, the training set showed a minimum of 0.551, a maximum of
0.846, a mean of 0.775, a standard deviation of 0.077, and a CV% of 9.900, while the test
set demonstrated a minimum of 0.550, a maximum of 0.848, a mean of 0.768, a standard
deviation of 0.090, and a CV% of 11.700. The distributions of Fv/Fm values in the training
and test sets were comparable, with a slightly higher mean and lower CV for the training
set than the test set. These ﬁndings indicate that the training and test sets are representative
of the total dataset and can be utilized for model development and validation.
Table 6. Basic statistics of the measured Fv/Fm.
Dataset
Minimum
Maximum
Mean
STDEV
CV (%)
Total Dataset
0.550
0.848
0.773
0.081
10.4
Training set
0.551
0.846
0.775
0.077
9.900
Test set
0.550
0.848
0.768
0.090
11.700
3.2. Correlation Analysis of Fv/Fm with Multispectral and RGB Vegetation Indices
The correlation coefﬁcients between Fv/Fm values and MS, RGB vegetation indices
are shown in Table 7. The highest correlation coefﬁcients of multispectral vegetation indices
were NDVI, followed by SIPI, EVI, and MSAVI2. The highest correlation coefﬁcients of
RGB vegetation indices were RGBVI, followed by VDVI, GLI, and CIVE. Most of the multi-
51


---

Agronomy 2023, 13, 1003
spectral vegetation indices and half of RGB vegetation indices showed good correlation
with Fv/Fm. Overall, the correlation between the multispectral vegetation indices and
Fv/Fm was higher than that of the RGB vegetation indices.
Table 7. Correlation coefﬁcients between MS, RGB vegetation indices, and Fv/Fm.
Multispectral
Correlation
RGB
Correlation
Vegetation Indices
Coefﬁcient
Vegetation Indices
Coefﬁcient
DVI
0.857
b
−0.679
EVI
0.869
g
0.827
NDVI
0.899
r
0.283
GNDVI
0.888
GRRI
0.309
NDRE
0.850
GBRI
0.737
LCI
0.797
RBRI
0.502
OSAVI
0.892
INT
−0.816
VI(NIR/G)
0.784
GRVI
0.319
VI(NIR/R)
0.724
NDI
−0.324
VI(NIR/RE)
0.807
WI
0.769
lnRE
0.86
IKAW
0.501
MSAVI1
0.895
GLI
0.832
MSAVI2
0.896
GLI2
−0.126
MTVI2
0.863
VARI
−0.55
MSR
0.849
ExR
−0.435
SAVI
0.88
ExG
0.827
SCCCI
0.756
ExB
−0.743
MCARI
−0.793
ExGR
0.829
MCARI2
0.754
VEG
0.767
TCARI
−0.71
IPCA
−0.821
NDI
0.865
CIVE
−0.831
CL1
0.807
COM
0.827
CL2
0.835
RGBVI
0.843
SIPI
0.898
MGRVI
0.324
TCARI/OSAVI
−0.784
VDVI
0.832
MCARI/OSAVI
−0.893
3.3. Important Features Selected after Data Pre-Processing
The process of feature selection was conducted to identify the most crucial variables
that signiﬁcantly inﬂuence the estimation of the chlorophyll ﬂuorescence parameter Fv/Fm
in spring wheat using UAV remote sensing. Table 8 illustrates the signiﬁcant features that
were selected after the application of data pre-processing techniques, including the visible
light vegetation indices (RGB), multispectral vegetation indices (MS), and a combination of
both (RGB + MS). The pre-processing methodology involved eliminating feature collinearity
and implementing tree-based feature selection methods. The table highlights that RGBVI
and ExR were the vital features for the RGB dataset, MSAVI2 was the only critical feature
for the MS dataset, and SIPI, ExR, and VEG were the essential features for the RGB +
MS dataset.
Table 8. Important features selected after data pre-processing.
VIs Type
Important Features
RGB
RGBVI, ExR
MS
MSAVI2
RGB + MS
SIPI, ExR, VEG
3.4. Model Based on RGB VIs Development and Evaluation
Table 9 presented the results of the performance evaluation of 26 machine learning
models for estimating vegetation indices using RGB vegetation indices. The models were
ranked according to their R2 accuracy scores, with the top performing model listed ﬁrst.
52


---

Agronomy 2023, 13, 1003
Evaluation metrics such as mean absolute error (MAE), mean squared error (MSE), root
mean squared error (RMSE), relative mean squared logarithmic error (RMLSE), mean
absolute percentage error (MAPE), and computation time (TT) were used to assess model
performance. The gradient boosting regression (GBR) model achieved the highest accuracy
with an R2 score of 0.800, followed closely by the random forest (RF) model with an R2
score of 0.795. Most of the other models performed relatively poorly, with R2 scores ranging
from 0.789 to −116.050. Notably, the worst performing models, including lasso, elastic net,
least angle regression (LLAR), dummy, support vector machine (SVM), and kernel ridge
regression (KR), had negative R2 scores. In addition to the R2 scores, the evaluation metrics
indicated that the best performing models also had the lowest MAE, MSE, RMSE, RMLSE,
and MAPE scores, demonstrating the models’ ability to make accurate predictions with
low error rates. However, there was considerable variation in computation time among
the models, with some taking signiﬁcantly longer than others. In conclusion, the results
suggest that GBR models are the most accurate and efﬁcient for estimating Fv/Fm using
RGB vegetation indices.
Table 9. Accuracy assessment of different estimation models based on RGB vegetation indices.
Model
MAE
MSE
RMSE
R2
RMLSE
MAPE
TT (s)
GBR
0.023
0.001
0.033
0.800
0.019
0.032
0.010
RF
0.024
0.001
0.033
0.795
0.019
0.032
0.058
XGB
0.026
0.001
0.034
0.789
0.020
0.036
0.106
Catboost
0.024
0.001
0.034
0.785
0.020
0.033
0.192
ET
0.024
0.001
0.034
0.782
0.020
0.033
0.048
KNN
0.026
0.001
0.035
0.771
0.020
0.035
0.008
ADA
0.028
0.001
0.035
0.767
0.021
0.038
0.018
Huber
0.030
0.002
0.039
0.711
0.022
0.040
0.006
Ridge
0.031
0.002
0.039
0.707
0.023
0.041
0.006
LR
0.030
0.002
0.039
0.707
0.023
0.040
0.006
LAR
0.030
0.002
0.039
0.707
0.023
0.040
0.006
BR
0.030
0.002
0.039
0.707
0.023
0.041
0.006
OMP
0.031
0.002
0.039
0.707
0.022
0.041
0.004
ARD
0.031
0.002
0.039
0.707
0.022
0.041
0.006
DT
0.031
0.002
0.040
0.688
0.023
0.042
0.004
TR
0.036
0.003
0.049
0.572
0.029
0.051
0.178
PAR
0.042
0.003
0.050
0.528
0.029
0.056
0.006
LGBM
0.049
0.004
0.063
0.283
0.036
0.067
0.018
RANSC
0.043
0.005
0.065
0.195
0.037
0.062
0.008
MLP
0.055
0.005
0.067
0.158
0.038
0.072
0.014
lasso
0.058
0.006
0.076
−0.059
0.045
0.082
0.006
EN
0.058
0.006
0.076
−0.059
0.045
0.082
0.006
LLAR
0.058
0.006
0.076
−0.059
0.045
0.082
0.008
Dummy
0.058
0.006
0.076
−0.059
0.045
0.082
0.004
SVM
0.072
0.006
0.077
−0.104
0.044
0.093
0.006
KR
0.792
0.632
0.795
−116.050
0.523
1.030
0.006
3.5. Model Based on MS VIs Development and Evaluation
Table 10 presented an accuracy assessment of 26 machine learning models for estimat-
ing vegetation indices using multi-spectral data. The top seven models with the highest
R2 scores, ranging from 0.860 to 0.849, were Huber, LR, Ridge, LAR, OMP, BR, ARD, and
TR. These models had the lowest MAE, MSE, RMSE, and RMLSE values among all the
models, indicating that they produced the most accurate estimates of vegetation indices.
The computation time for these models ranged from 0.004 to 0.316 s, with the LR model
having the longest computation time. The next group of models, with R2 scores ranging
from 0.794 to 0.684, included KNN, RF, CatBoost, ADA, GBR, ET, and PAR. These models
had higher MAE, MSE, RMSE, and RMLSE values than the top models, indicating that they
produced less accurate estimates of vegetation indices. The computation time for these
53
