# Identification of Soybean Planting Areas Combining Fused Gaofen-1 Image Data and U-Net Model

**Authors:** Sijia Zhang, Xuyang Ban, Tian Xiao, Linsheng Huang, Jinling Zhao, Wenjiang Huang and Dong Liang

**Affiliations:**
1. School of Internet, Anhui University, Hefei 230039, China
2. National Engineering Research Center for Analysis and Application of Agro-Ecological Big Data, Anhui University, Hefei 230601, China
3. Key Laboratory of Digital Earth Science, Aerospace Information Research Institute, Chinese Academy of Sciences, Beijing 100094, China

**Citation:** Zhang, S.; Ban, X.; Xiao, T.; Huang, L.; Zhao, J.; Huang, W.; Liang, D. Identification of Soybean Planting Areas Combining Fused Gaofen-1 Image Data and U-Net Model. *Agronomy* **2023**, *13*, 863. https://doi.org/10.3390/agronomy13030863

**Keywords:** remote sensing; data augmentation; parameter optimization; planting area extraction; deep learning

---

## Abstract

It is of great significance to accurately identify soybean planting areas for ensuring agricultural and industrial production. High-resolution satellite remotely sensed imagery has greatly facilitated the effective extraction of soybean planting areas but novel methods are required to further improve the identification accuracy. Two typical planting areas of Linhu Town and Baili Town in Northern Anhui Province, China, were selected to explore the accurate extraction method. The 10 m multispectral and 2 m panchromatic Gaofen-1 (GF-1) image data were first fused to produce training, test, and validation data sets after the min-max standardization and data augmentation. The deep learning U-Net model was then adopted to perform the accurate extraction of soybean planting areas. Two vital influencing factors on the accuracies of the U-Net model, including cropping size and training epoch, were compared and discussed. Specifically, three cropping sizes of 128 x 128, 256 x 256, and 512 x 512 px, and 20, 40, 60, 80, and 100 training epochs were compared to optimally determine the values of the two parameters. To verify the extraction effect of the U-Net model, comparison experiments were also conducted based on the SegNet and DeepLabv3+. The results show that U-Net achieves the highest Accuracy of 92.31% with a Mean Intersection over Union (mIoU) of 81.35%, which is higher than SegNet with an improvement of nearly 4% in Accuracy and 10% on mIoU. In addition, the mIoU has been also improved by 8.89% compared with DeepLabv3+. This study provides an effective and easily operated approach to accurately derive soybean planting areas from satellite images.

---

## 1. Introduction

Soybean (*Glycine max* (L.) Merr.) is one of the most important oil-bearing crops around the world. It is also one of China's major food crops, which can be used to provide valuable oil and protein constituents for both humans and livestock. The largest production areas are in China's three northeastern provinces [1]. To make a decision on the cultivation and trade of soybean, it is highly important to figure out the planting areas and spatial distribution. Traditional methods mainly rely on manual measurement and statistical sampling to achieve statistical data, which are time-consuming, susceptible to subjective judgment, labor-intensive, etc. The advancement of earth-observing techniques has greatly improved the monitoring and extraction of crop planting and growth information, especially at a large spatial scale. Remote sensing (RS) technology can provide spatial, spectral, and temporal information of soybean, with macroscopic and dynamic characteristics.

With the development of satellite RS technology, RS images have gradually become a main data source for extracting crop planting information. RS technology has been widely used with soybean crops including estimating the planting areas [2], yield estimation [3], growth monitoring [4], detection and classification of diseases and insect pests [5], etc. In most previous studies, single-source RS images have been adopted to extract soybean planting areas, mainly including the MODerate Resolution Imaging Spectroradiometer (MODIS) series of satellites of Gaofen, Landsat, and Sentinel.

In recent years, the rapid development of Unmanned Aerial Vehicles (UAV) has provided higher-resolution remote sensing imagery for soybean monitoring. In addition to commonly used machine learning algorithms, some Convolutional Neural Networks (CNN)-based methods have been also used in accurately extracting soybean planting areas.

Our highlights for this study are: (1) Fusing the 8-meter multispectral and 2-meter panchromatic GF-1 satellite images to assist in the production of high-quality training samples. (2) Using the intelligible and certified U-Net model to identify soybean planting areas. (3) Comparing and discussing the two crucial parameters, image cropping size and training epoch, which greatly affect the accuracy of the U-Net model to find out the optimal values.

---

## 2. Materials and Methods

### 2.1. Study Area

The study area was located in Guoyang County, spanning from 33 deg 27' to 33 deg 47' N and 115 deg 53' to 116 deg 33' E, Bozhou City, Northern Anhui Province, China (Figure 1). The soybean planting area reached 71,086.67 ha in 2022. Linhu Town and Baoli Town were selected as the study areas, which are important soybean planting areas in Guoyang County. The two towns have flat terrain and four distinct seasons, with an annual rainfall of about 800 mm. A warm-temperate semi-humid monsoon climate and sufficient sunlight are beneficial to the growth of crops such as soybean, wheat, maize, etc.

[Figure 1: Geographic locations of Biaoli Town and Linhu Town, Guoyang County, Bozhou City, Anhui Province, China.]

### 2.2. Growth Stages of Soybean

Growth stages of soybeans are divided into vegetative growth stages and reproductive growth stages. There are distinctive spectral and spatial characteristics for soybeans at different stages. In this study area, soybeans are generally sown in mid-to-late June and harvested in late September or early October (Table 1).

**Table 1.** Primary soybean growth stages in the study area.

| Month | June | July | August | September | October |
|---|---|---|---|---|---|
| Phenological stage | Sowing/Seedling emergence | Side branch | Blooming/Podding | Podding/Maturity | Maturity |

### 2.3. Data Sources and Preprocessing

The GF-1 optical satellite was launched on 26 April 2013, which is the first satellite of the China High-resolution Earth Observation System (CHEOS). According to Table 1 and the optimal temporal selection for identifying soybeans [15], GF-1 satellite images (Table 2) with 2-meter multispectral and 8-meter panchromatic spectral bands were acquired on 18 August 2019 at blooming and podding stages of soybean. The NNDiffuse Pan Sharpening algorithm was used to generate a 2-meter resolution fused image in ENVI 5.3 software.

**Table 2.** Technical parameters of payloads for GF-1 satellite.

| Band Number | Band Name | Spectral Range (um) | Spatial Resolution (m) | Revisit Cycle | Swath (km) |
|---|---|---|---|---|---|
| P | Panchromatic | 0.45-0.90 | 2 | | |
| B1 | Blue | 0.45-0.52 | | 4 days | 60 (Two cameras) |
| B2 | Green | 0.52-0.59 | 8 | | |
| B3 | Red | 0.63-0.69 | | | |
| B4 | NIR | 0.77-0.89 | | | |

### 2.4. Dataset Production

**(1) Image cropping:** The image must be cropped into small tiles to accelerate the training and classification. Three cropping sizes of 128 x 128, 256 x 256, and 512 x 512 px images were obtained and compared.

**(2) Training and test datasets:** Two folders were created to deposit training and test datasets. The cropped images were in one-to-one correspondence with corresponding labels.

[Figure 3: Original images and corresponding labeled samples.]

**(3) Data normalization:** The min-max normalization was adopted: x_new = (x - x_min) / (x_max - x_min)

**(4) Data augmentation:** Scale transformation, horizontal and vertical flip, rotation, etc., were used to obtain more training datasets.

### 2.5. U-Net Model

The U-Net model was first proposed by Ronneberger et al. based on the fully convolutional networks (FCN) [25]. The structure is composed of contracting path (encoder) and expansive path (decoder). In the down-sampling process, every two convolutional layers form a convolution block and there are in total five convolution blocks. For the U-Net network structure, feature extraction and up-sampling are contacted to form a U-shaped structure.

[Figure 4: Structure diagram of the U-Net model used in this study.]

### 2.6. Evaluation Metrics

The confusion matrix-based Accuracy, Recall, Precision, F1-score (F1), Intersection over Union (IoU) and Mean Intersection over Union (MIoU) were selected as the evaluation metrics to assess accuracy.

---

## 3. Results and Discussion

### 3.1. Model Training

The curves of loss and accuracy based on the U-Net model are shown in Figure 5. The loss value gradually decreases with continuous training. The Accuracy finally reaches 99.69%, indicating that the model has high classification accuracy and achieves a good training performance. Sixty epochs can be a good choice, after comprehensively considering the training accuracy and speed.

[Figure 5: Curves of (a) loss and (b) accuracy.]

### 3.2. Influence of Cropping Size on Prediction Accuracy

Three sizes of 128 x 128, 256 x 256, and 512 x 512 px were adopted to comparatively analyze its influence on accuracy. As shown in Table 4, all the evaluation metrics are the highest for the cropping size of 256 x 256 px. There are great differences in accuracy among the three cropping sizes, indicating that cropping sizes have a nonnegligible influence on the U-Net model.

**Table 4.** Comparisons of accuracy under different cropping sizes.

| Cropping Size | Accuracy (%) | Recall (%) | Precision (%) | F1 (%) | IoU (%) | MIoU (%) |
|---|---|---|---|---|---|---|
| 128 x 128 | 88.75 | 75.85 | 80.73 | 78.21 | 64.22 | 75.06 |
| 256 x 256 | 92.31 | 85.43 | 82.52 | 83.95 | 72.34 | 81.35 |
| 512 x 512 | 77.46 | 53.13 | 71.82 | 61.08 | 43.96 | 58.29 |

[Figure 6-8: Test results under different cropping sizes.]

### 3.3. Influence of Training Epochs on Prediction Accuracies

When training the datasets, the predicted map of each epoch was saved. The test results are optimal when the training epoch is 60, and the predicted soybean planting areas are closest to the labeled samples. When the training epoch reaches 60, the accuracy and loss reach the most stable state. The epoch of 60 was selected to train and test the model.

[Figure 9: Visual comparison of extracted soybeans at different training epochs.]

[Figure 10: Comparison of prediction accuracies at different training epochs.]

### 3.4. Comparison of Prediction Accuracies among Different Models

SegNet [33] and DeepLabv3+ [34] deep learning network models were selected as the comparative experiments to verify the U-Net model. The training epoch was set to 100, the batch size was set to 4, and the cropping size was 256 x 256 px for the three models. In general, the Accuracy of the U-Net model reaches 92% and is improved by 4% than the SegNet model. The MIoU reaches 81.35%, 71.31%, and 72.46%, respectively, for the U-Net, SegNet, and DeepLabv3+, which is, respectively, improved by 10% and 9% for U-Net compared with SegNet and DeepLabv3+.

[Figure 11: (a) Original sample images and (b) labeled samples.]

[Figure 12: Comparison of identified soybean planting areas using the three models: (a) U-Net, (b) SegNet, (c) DeepLabv3+.]

---

## 4. Conclusions

It is necessary to detect images with good resolution in an advanced phase of the vegetative cycle. The 2-meter-resolution fused GF-1 imagery and blooming and podding stages are selected to accurately identify soybean planting areas. In addition, considering the parameter optimization of the U-Net model, different cropping sizes, training epochs, and comparative models are adopted to explore the influence of the U-Net model on the identification accuracy. The best U-Net model is obtained by comparing three cropping sizes of 128 x 128, 256 x 256, and 512 x 512 px and 20, 40, 60, 80, and 100 training epochs. The comparative analysis shows that the extraction effect is optimal when the cropping size is 256 x 256 px, with an Accuracy of 92.31% and MIoU of 81.35%. When the number of training epochs reaches 60, the prediction result is optimal. After comparing the SegNet and DeepLabv3+ models, the extraction effect of the U-Net model proved to be the best.

---

## References

1-34. [References omitted for brevity - see original publication for full reference list]
