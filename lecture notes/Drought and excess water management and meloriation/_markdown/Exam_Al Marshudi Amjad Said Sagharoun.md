# Al Marshudi Amjad Said Sagharoun

> Source: `Exam\Al Marshudi Amjad Said Sagharoun.xlsx`

---

## Sheet: Precipitation


| Task 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sort the years in ascending order of precipitation! Create class intervals per 15 mm, then create the frequency function! Make a bar chart where the x-axis is the class interval and the y-axis is the frequency! |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Years | Precipitation (mm) | Class intervals (10 mm) | Frequency |  |  |  |  |  | Frequency: Step 1 - The function is created in the first cell of the Frequency column. (The data array is the values of the Precipitation column; the group_array is the values of the Class interval column.)
Step 2 - Select the first (already solved) frequency cell along with the cells where you want to solve the equation, then press F2 (on some laptops, holding down the 'fn' key and then pressing F2) to start editing.
Step 3 - Finally, press Ctrl + Shift + Enter and the cells will be filled automatically.
 |  |  |  |  |  |  |  |
| 2000 | 475 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2001 | 665.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2002 | 530.4 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2003 | 489.9 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2004 | 565.0000000000001 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2005 | 553.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2006 | 615.8 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2007 | 499.4 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2008 | 589 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2009 | 516.5 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2010 | 652.1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2011 | 666.4 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2012 | 524.73 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2013 | 436.6 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2014 | 739.8 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2015 | 538.9 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2016 | 699 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2017 | 615.7 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2018 | 607.7 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| b) Copy the columns Class interval (15 mm) and Frequency. Perform the Cumulate by Class interval and Cumulate by 100% operations. Make a precipitation curve (point x-y diagram) as a function of the class interval (15 mm) and 100% cumulation. |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Class intervals (15 mm) | Frequency | Cumulate by Class interval | Cumulate by 100% |  |  |  |  |  | Before cumulating by class interval, sum the values in the Frequency column. The first cell in the Stack by class column is equal to the first value of Frequency divided by the summed value. Then the formula is constructed as follows: the next value of Frequency is divided by the summed Frequency (fixed with F4 or $ signs), and then the previous cell of the cumulation by class interval is added.
 |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  | For the 100% cumulation column, the equation is: =1 - cumulation by class interval next to it, i.e: 1-C2; 1-C3 etc.
 |  |  |  |  |  |  |  |

## Sheet: Evaporation


| Task 2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| a) Calculate the evaporation of the free water surface using the Meyer method! |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| ahol: | a = | constants |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | b = |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | E(t')= | saturation humidity (g/m3) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | e = | actual humidity (g/m3) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | w = | wind speed (m/s) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Feladat: | a = | 19 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | b = | 0.35 |  |  |  |  | t (°C) | -15 | -10 | -5 | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 35 |
|  | t= | 21 |  | E('t) = |  |  | E (g/m3) | 1.43 | 2.14 | 3.16 | 4.58 | 6.54 | 9.21 | 12.79 | 17.54 | 23.76 | 31.83 | 42.18 |
|  | e= | 9 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | w= | 2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | P= | ? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| b) Calculate the potential evapotranspiration using the Thorntwaite method! |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| ahol: | PET = | potential evapotranspiration mm |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | T = | monthly mean temperature °C |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | I = | annual heat index |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | i= | monthly heat index |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | α= | exponent |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Monthly heat temperature °C: |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | Month | T | i |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | I. | 0.3 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | II. | 6.1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | III. | 5.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | IV. | 11.3 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | V. | 14.9 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | VI. | 18.7 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | VII. | 21.3 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | VIII. | 20.1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | IX. | 17 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | X. | 11.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | XI. | 5.2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  | XII. | 1.9 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  | I = |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  | a = |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  | PET febr= |  | mm/day |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  | PETfebr= |  | mm/month |  |  |  |  |  |  |  |  |  |  |  |  |
| c) Calculate the potential evapotranspiration using the Antal method! |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | ahol: | PET = | potential evapotranspiration (mm) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | T = | monthly mean temperature °C |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | E = | saturation vapour pressure (hgmm) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | e = | actual vapour pressure (hgmm) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Apr | May | Jun | July | Aug | Sept | Oct |  |  |  |  |  |  |  |  |  |  |  |
| T | 11 | 14.8 | 18.7 | 21.5 | 21.1 | 17.4 | 11 | C° |  |  |  |  |  |  |  |  |  |  |
| E | 12.5 | 14.3 | 18 | 20.6 | 19.8 | 15.7 | 11 | hgmm |  |  |  |  |  |  |  |  |  |  |
| e | 7 | 10 | 10.9 | 11.6 | 13 | 9.2 | 8 | hgmm |  |  |  |  |  |  |  |  |  |  |
| E-e |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| PET (mm/day) |  |  |  |  |  |  |  | mm |  |  |  |  |  |  |  |  |  |  |
| PET (mm/month) |  |  |  |  |  |  |  | mm |  |  |  |  |  |  |  |  |  |  |

## Sheet: Infiltration


| Task 3 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | Kt = Absorption or permeability of the soil |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Determine the water absorption and permeability of the soil based on the given parameters and draw the infiltration curve (x -> time (hour), y-> Kt (mm/hour) ! |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | S = Area occupied by the inner frame (cm2) - approx. 625 cm2 |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | T = Time between two readings (minutes) |
|  |  | S (The area occupied by the inner frame (cm2)): |  |  |  |  |  | 500 |  |  |  |  |  |  |  | Q = Amount of water infiltrated during T (cm3) |
|  |  | S (The area occupied by the inner frame (mm2)): |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | t (Water temperature (°C)) |  |  |  |  |  | 20 |  |  |  |  |  |  |  | K10 = Absorption or permeability of the soil at 10°C (mm/min) |
|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | t = Water temperature (°C) |
| Time (min) | Time (hour) | Time (day) | T (Time between two readings (hour)) | T (Time between two readings (day)) | Q (Amount of water infiltrated during T (cm3)) |  |  | Q (Amount of water infiltrated during T (mm3)) |  |  | Kt (mm/hour) | K10 (mm/hour) | Kt (cm/day) | K10 (cm/day) |  |  |
| 15 |  |  |  |  | 180 |  |  |  |  |  |  |  |  |  |  |  |
| 30 |  |  |  |  | 165 |  |  |  |  |  |  |  |  |  |  |  |
| 45 |  |  |  |  | 150 |  |  |  |  |  |  |  |  |  |  |  |
| 60 |  |  |  |  | 140 |  |  |  |  |  |  |  |  |  |  |  |
| 90 |  |  |  |  | 100 |  |  |  |  |  |  |  |  |  |  |  |
| 120 |  |  |  |  | 83 |  |  |  |  |  |  |  |  |  |  |  |
| 150 |  |  |  |  | 134 |  |  |  |  |  |  |  |  |  |  |  |
| 180 |  |  |  |  | 127 |  |  |  |  |  |  |  |  |  |  |  |
| 210 |  |  |  |  | 110 |  |  |  |  |  |  |  |  |  |  |  |
| 240 |  |  |  |  | 105 |  |  |  |  |  |  |  |  |  |  |  |
| 300 |  |  |  |  | 89 |  |  |  |  |  |  |  |  |  |  |  |
| 360 |  |  |  |  | 60 |  |  |  |  |  |  |  |  |  |  |  |
| 420 |  |  |  |  | 49 |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  | Mean |  |  |  |  |  |  |

## Sheet: Run-off


| Task 4 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Which areas have the highest levels of run-off? |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  | Q (m3/min) = α * i(T) (m/min) * A (m2) |  |  |  |  |  |  |  |  |  |  | Q = flow rate, the amount of water infiltrated in a given time (m3/min). |  |  |  |  |  |  |  |  |
|  |  | q (m3/min/ha) = Q (m3/min) / A (ha) |  |  |  |  |  |  |  |  |  |  | α = runoff coefficient, i.e. the ratio of runoff (L) to precipitation (C), which can range from 0 to 1. |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  | i(T) = intensity of precipitation (m/min). |  |  |  |  |  |  |  |  |
|  | Area 1 |  |  | Area 2 |  |  | Area 3 |  |  | Area 4 |  |  | A = the size of the reservoir area (ha). |  |  |  |  |  |  |  |  |
| i(T) | 0.6 | mm/min |  | 0.5 | mm/min |  | 0.4 | mm/min |  | 0.9 | mm/min |  |  |  |  |  |  |  |  |  |  |
| A1 | 5 | ha |  | 2 | ha |  | 10 | ha |  | 8 | ha |  | Since the water flow (Q) is given in m3/min, everything must be converted to m, m2 or minutes.  |  |  |  |  |  |  |  |  |
| A2 | 10 | ha |  | 17 | ha |  | 18 | ha |  | 3 | ha |  |  |  |  |  |  |  |  |  |  |
| A3 | 15 | ha |  | 20 | ha |  | 15 | ha |  | 10 | ha |  |  |  |  |  |  |  |  |  |  |
| A4 | 20 | ha |  |  | ha |  |  | ha |  | 2 | ha |  |  |  |  |  |  |  |  |  |  |
| α1 | 0.5 |  |  | 0.1 |  |  | 0.36 |  |  | 0.4 |  |  |  |  |  |  |  |  |  |  |  |
| α2 | 0.4 |  |  | 0.25 |  |  | 0.4 |  |  | 0.51 |  |  |  |  |  |  |  |  |  |  |  |
| α3 | 0.23 |  |  | 0.48 |  |  | 0.2 |  |  | 0.33 |  |  |  |  |  |  |  |  |  |  |  |
| α4 | 0.17 |  |  |  |  |  |  |  |  | 0.42 |  |  |  |  |  |  |  |  |  |  |  |
| Q |  | m3/min |  |  | m3/min |  |  | m3/min |  |  | m3/min |  |  |  |  |  |  |  |  |  |  |
| q |  | m3/min/ha |  |  | m3/min/ha |  |  | m3/min/ha |  |  | m3/min/ha |  |  |  |  |  |  |  |  |  |  |
| i(T) |  | mm/min |  |  | mm/min |  |  | mm/min |  |  | mm/min |  |  |  |  |  |  |  |  |  |  |
|  |  | m/min |  |  | m/min |  |  | m/min |  |  | m/min |  |  |  |  |  |  |  |  |  |  |
| A |  | ha |  |  | ha |  |  | ha |  |  | ha |  |  |  |  |  |  |  |  |  |  |
|  |  | m2 |  |  | m2 |  |  | m2 |  |  | m2 |  |  |  |  |  |  |  |  |  |  |
| α |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |