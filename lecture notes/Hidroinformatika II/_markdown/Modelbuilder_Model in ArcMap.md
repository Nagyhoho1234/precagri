# Model in ArcMap

> Source: `Modelbuilder\Model in ArcMap.pptx`

---

## Slide 1

Modelling in ArcMap

ModelBuilder - linear

---

## Slide 2

Exercise

Please, create a map showing areas unsuitable for installation of wind farms/turbines within the so-called investigation areahelyeket.

There are some requirements which must be taken into account during planing installation.Wind farm should be placed:

not closer than 500m from settlements (villages.shp),

not closer than 500m from high voltage power supply lines (power_supply_lines.shp),

not closer than 500m from low voltage power supply lines (power_supply_lines.shp),

on no natural reservation (nature_reserve.shp).

---

## Slide 3

Goal

Since regulation of the local/state government may change over time...

the model parameters of the map should be dynamically and easily variable manually…

resulting a modern tool by which reaction for new challenages can be done efficiently and fast.

---

## Slide 4

Goal

Since regulation of the local/state government may change over time...

the model parameters of the map should be dynamically and easily variable manually…

resulting a modern tool by which reaction for new challenages can be done efficiently and fast.

---

## Slide 5

STEPS

1. Open ArcCatalog from which please open the following files: villages.shp, power_supply_line.shp and Nature_reserv.shp  (Drag&Drop).

2. File - Save as… model_builder.mxd

3. Open

ToolBox and

ModelBuilder!

---

## Slide 6

4.

In ToolBox we can add a new ToolBox (our own) Right Click=RC in ArcToolbox/Add ToolBox.

Choose NewToolBox icon (create it),

Then add it to the ArcToolBox list.

Within that, please, add your Model: RC/New/Model.

---

## Slide 7

4.

In ToolBox we can add a new ToolBox (our own) Right Click=RC in ArcToolbox/Add ToolBox.

Choose NewToolBox icon (create it),

Then add it to the ArcToolBox list.

Within that, please, add your Model: RC/New/Model.

---

## Slide 8

The created model can be edited with the RC / Edit command, which opens an edit window.

In the editor window you can create a so-called flowchart, which are actually the elements and processings of the model.

The geoprocessing tools required for the model can be dragged from the ToolBox window (Drag & Drop) or from the Search window.

Each operation has at least one input and one output. Inputs can be inserted from Table of Contents=ToC (Drag&Drop).

An input can be a shape file/raster file from the ToC or even the output of another operation.

Inputs and operations can be connected with the Add connection command (control keypad).

---

## Slide 9

Exercise

Please, create a map showing areas unsuitable for installation of wind farms/turbines within the so-called investigation areahelyeket.

There are some requirements which must be taken into account during planing installation.Wind farm should be placed:

not closer than 500m from settlements (villages.shp),

not closer than 500m from high voltage power supply lines (power_supply_lines.shp),

not closer than 500m from low voltage power supply lines (power_supply_lines.shp),

on no natural reservation (nature_reserve.shp).

---

## Slide 10

5.

D&D

the listed shapes into the model area from ToC

2 Select tools from ToolBox (Analyst Tools – Extract)

(one is for low voltage criterion, one is for high voltage criterion)

---

## Slide 11

6.

Use the connect icon to specify input datasets quickly.(Add Connection).

7.

With double click on the geoprocessing (yellow rectangle) its window opens where settings can be carried out.

---

## Slide 12

SQL exp.: "Typ" = 'high-voltage power line’

SQL exp.: "Typ" = 'low-voltage power line'

---

## Slide 13

8.

As next step, D&D the Buffer command three times from ArcToolbox / Analysis Tools / Proximity (recommended to place these next to the output of the two Select operations and village.shp).

Then connect to these (Auto Layout is recommended).

---

## Slide 14

9.

Areas, which are unsuitable for wind turbine installation, created after running, and are as separate outputs, which need to be „combined”/”merged”.

This can be carried out by using Union command: ArcToolbox/Analysis Tools/Overlay – Union.

D&Đ these layers to the Union rectangle, choose Auto Layout and name the result as ‚unsuitable areas’.

---

## Slide 17

A LESS MESSY MAP WOULD BE REQUIRED !!!

---

## Slide 18

10.

Thus, in order to get a uniformed polygon shape unsuitable_union.shp from a polygon sized as the investigation area (bounding_box.shp).

D&Đ bounding_box.shp into the model.

Chose Clip from ArcToolBox/Analysis Tools/Extract.

---

## Slide 19

11.

The output of the Clip operation is renamed to "inappropriate_area.shp".

At this point, unsuitable area is marked and mapped, but there is no parameter set up possibity in the model yet. We have not achieved our goals yet.

Not to mention the temporary files generated during the operations, it would be advisable to delete them automatically.

---

## Slide 20

12.

The Delete operation from ArcToolbox / Data Management Tools / General is used to automatically delete temporary files.

There is 6 temporary files, one for each partial result, therefore 6 Delete operation are needed.

---

## Slide 21

13.

It is necessary to specify the deletion time in the settings of the Delete operation, it is advisable to set this if the "inappropriate_area.shp" file is created.

This can be done for the Delete operation under the menu item RC / Properties / Preconditions, where the "unsuitable_area.shp" should be checked.

These settings must be made for each Delete operation. The precondition is indicated by a dotted line that joins the Delete operation.

---

## Slide 22

In the next step, we add a variable to the Buffer operation, which can be done with the RC / Make Variable / From Parameter / Distance command.

The command displays a variable related to the Buffer operation.

Add a variable to each Buffer operation. Let's rename them one by one.

14.

---

## Slide 23

15.

We need to set the variables as parameters: RC on the variable and set “Model Parameter”.

Also set the output of the Clip operation as a parameter. The parameter status is indicated by the letter "P" in the upper right corner of the variable.

---

## Slide 24

16.

Ssssaaaaavveee the model!

---

## Slide 25

17.

RC onto the model and Open it.

In the dialog box the parameters and units of measure can be set, and the name and location of the target map can also be changed.

---

## Slide 26

18.

If you want to see/modify the model itself: RC / Edit…

---

## Slide 27

19.

D&D the topo raster,

then set the transparency of unsuitable_area.shp: RC / Porperties… / Display - Transparent

---

## Slide 28

Congrats!