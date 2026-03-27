# Soil maps

> Source: `Szabó Andrea_talajtérképhez\Soil maps.pptx`

---

## Slide 1

Soil maps

Budayné Bódi Erika

Szabó Andrea

---

## Slide 2

Open ArcGis Pro and log in with the following user:

---

## Slide 3

Click on Map to create a new project

---

## Slide 4

Name: soil_maps

Location: Your folder

---

## Slide 5

Map  Basemap  Imagery Hybrid

---

## Slide 6

Zoom to find Nyírbátor in Hungary

---

## Slide 7

Open the Catalog  Folders  Right Click  Add folder connection  Add your folder

---

## Slide 8

Drag and drop the StudySiteArea  IrrigationZone  IrrigationZone.shp

---

## Slide 9

Drag and drop Soil  kesz  soil_30_AMR.shp

---

## Slide 10

Double click on the IrrigationZone (on the Contents) and you have to change the colour

---

## Slide 11

Right click on soil_30_AMR.shp  Open Attribute Table

---

## Slide 12

Select the Por (Porosity) column

---

## Slide 13

Analysis  Geostatistical Wizard

---

## Slide 14

Choose the Kriging (then next, next…and finish)

---

## Slide 15

We get the Kriging map

---

## Slide 16

Then we use just the linear_valos.shp and change the colour

---

## Slide 17

Kriging map to Raster map : Right click on the Kriging  Export Layer  To Raster

---

## Slide 18

Input geostatistical layer: Kriging

Output surface file: Prediction

---

## Slide 19

Analysis  Tools  Search the Clip raster

---

## Slide 20

Input raster: The raster map

Output Extent: linear_valos

And click the Use input features for clipping geometry

---

## Slide 21

Only the cut map is selected in Contents

---

## Slide 22

Insert  New Layout  A4

---

## Slide 23

Insert  Map frame

---

## Slide 24

Righ click on the Map Frame  Activate

---

## Slide 25

Layout  Close activation

---

## Slide 26

Insert  North arrow

---

## Slide 27

Insert  Scale bar

---

## Slide 28

Insert  Legend

---

## Slide 29

We will change them as you like

---

## Slide 30

Right click on the Raster map  Symbology

---

## Slide 31

Method: Equal interval

Classes: 6

---

## Slide 32

Share  Export Layout  File type: JPEG, Name: Browse your folder and the name of the Soil map

Use the Clip to graphics extent