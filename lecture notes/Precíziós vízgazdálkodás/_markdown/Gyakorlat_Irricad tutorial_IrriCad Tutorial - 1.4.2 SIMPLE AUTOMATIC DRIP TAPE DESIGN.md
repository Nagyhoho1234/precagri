# IrriCad Tutorial - 1.4.2 SIMPLE AUTOMATIC DRIP TAPE DESIGN

> Source: `Gyakorlat\Irricad tutorial\IrriCad Tutorial - 1.4.2 SIMPLE AUTOMATIC DRIP TAPE DESIGN.pptx`

---

## Slide 1

IrriCad Tutorial - 1.4.2 SIMPLE AUTOMATIC DRIP TAPE DESIGN

---

## Slide 2

Tasks covered in this tutorial

Drawing an automatic block of tapes

Setting a valve pressure

Automatic Labeling

Moving an item

Tutorial videos: https://www.irricad.com/videos/

---

## Slide 3

TAPES AN OVERVIEW

A drip tape is a thin walled pipe tube with emitters built into the wall of the pipe. Tapes are treated differently in IRRICAD because their hydraulic characteristics are different to a standard pipe with a sprinkler or dripper attached. Reasons for this are primarily because of the low operating pressures and the extent of flow variations down a tape run with varying lengths and input pressures. Some hard wall tubing products are also treated as tapes because of these reasons

---

## Slide 4

SIMPLE AUTOMATIC DRIP TAPE DESIGN

1. Double-click on the IRRICAD icon or select Start|All Programs|IRRICAD|IRRICAD Pro V16 to start IRRICAD. If IRRICAD is already running select File|New to start with a clean design.

2. Go to Settings|Irrigation - Design Specific and [Browse] for the Tutorial.mdb database. Highlight and select [Open].

3. Change the “Zone Pipes” line width to 2 and the “Mainline Pipes” line width to 3.

4. Go to the Units tab and click the [Metric] button to restore the default units for this tutorial. These settings can be retained for each design by clicking the [Save As Default] button.

5. Select the Misc tab and click the Medium “Design Size”. Change the “Base Database Symbol Size” to 3m. This determines the size of the symbols according to the size of the design. When you are finished click [OK].

---

## Slide 5

SIMPLE AUTOMATIC DRIP TAPE DESIGN

6. Select Draw|Rectangle|2 Point and place the first point on the screen by left-clicking. Move the cursor and click again to place the opposite corner of the rectangle (the second point).

7. Select Modify|Change, or if in Select|Object mode double-click, on the boundary of the rectangle. In the dialog change the “Width” to 60m and “Height” to 50m as in Figure AD1. Click [OK]. Select View|ZoomAll then View|Zoom Out.

---

## Slide 6

SIMPLE AUTOMATIC DRIP TAPE DESIGN

8. Using Modify|Select|Object, highlight the rectangle border by clicking on it and then select Zone|Tape Irrigation Block and click [Yes] on the message about converting the object.

9. Select the Drip tape from the dropdown list of tapes. Leave the “Depth” as 0, as the tapes will be at ground level. Leave the default “Inlet Pressure” as 10m and make sure “Regulated” is unchecked. ThisRegulated option would mean you have PRVs at the start of each tape, which we do not have in this case. Type in 2m for the “Lateral Spacing” and leave the “Number of Laterals” as 0. Make sure the “Determine Automatically” option for the “Lateral Direction” is selected

---

## Slide 7

SIMPLE AUTOMATIC DRIP TAPE DESIGN

10. Now click on the Block tab. Here we can choose to have our submain and valve drawn automatically if required. In the ”Submain” area of the dialog box set Centre as the “Position” but leave as “Computer Selected”. In the “Valve” area of the dialog box set the “Position” to End and specify the valve as the 1” (25mm) Electric Valve (Figure AD 2) and set the “Submain Stub” to 4m. Click [OK].

---

## Slide 8

SIMPLE AUTOMATIC DRIP TAPE DESIGN

11. Now we need to select the lateral direction. Because “Determine Automatically” was selected, we can just click on the boundary we wish to align the laterals with. The block will automatically fill with tapes 2m apart. Select View|Zoom All. Once this is completed the laterals are automatically drawn, with a submain through the centre of the block and with a central valve as in Figure AD 3.

12. Now select Mainline|Pipe. Leave the pipe as “Computer Selected” and the “Depth” as 0. Click [OK]. Connect the mainline pipe to the control valve with a left-click and draw upwards for approximately 10m. Left-click to place and then Right-Click|Restart.

---

## Slide 9

SIMPLE AUTOMATIC DRIP TAPE DESIGN

13. Select Mainline|Water Supply and place on the end of the mainline pipe with a left-click as in Figure AD 4. Leave the Water supply details as the defaults; simply click [OK]. Now select View|Zoom All.

---

## Slide 10

SIMPLE AUTOMATIC DRIP TAPE DESIGN

CHECKING CONNECTIONS

14. First, select Design|Check Outlet Connectivity. If everything is connected, proceed with Design. This tool is optional but is recommended for new users and for complex designs. Any unconnected items will be marked with a red cross in a circle. These can be removed by selecting Design|Clear ConnectivityMarks.

If any outlets or control valves are marked as unconnected , check that you cannot see a black junction where the outlet, control valve or water supply connects to the pipes (use View|Zoom Window and draw a window where you want to zoom in). If you see a black junction at either of these points, it is because the valve, water supply or outlet is not connected to the pipe. Select the valve, water supply or outlet (Modify|Select Object and click on the item) and move the item to the centre of the junction (Modify|Move and click on the item). The junction will disappear when the item is connected to a pipe. If you are still having trouble with the connection, check the “Default Snap Mode” in Settings|Snap is “Connect”. Another reason items might not connect is that you are trying to connect zone items on to mainline items or vice versa. Remember a control valve is required between zone and mainline items.

---

## Slide 11

SIMPLE AUTOMATIC DRIP TAPE DESIGN

ZONE DESIGN

15. Select Design|Design Parameters|Hydraulic Parameters and enter the “Maximum Zone Pipe Velocity” as 1.5m/s. Click [OK].

16. The first step is to size the submain pipes. Select Design|Zone Design|LP Design. It is always useful to view some reports before continuing. Look at the Reports|Zone Design Reports|Zone Design Summary, this report gives a good indication of what is happening in the zones. It should look something similar to Figure AD 5.

The present maximum dripper pressure is 10.75m and the minimum is 9.43m. The actual pressure variation in the zone is calculated from the difference between the actual maximum and minimum outlet pressures relative to the actual maximum outlet pressure and is 12.27%. This pressure variation includes the submain friction loss as well as the loss in the tapes. Close the report window by clicking the [X]

---

## Slide 12

SIMPLE AUTOMATIC DRIP TAPE DESIGN

When this block is installed the control valve is going to be pressure-reducing and the downstream pressure will be set to 10.5m

---

## Slide 13

SIMPLE AUTOMATIC DRIP TAPE DESIGN

17. To specify this go to Design|Zone Design Configuration and enter 10.50 in the “D/S Valve Pressure” column for Area no. 1. Click [OK] and run Design|Zone|Detailed Analysis.

---

## Slide 14

SIMPLE AUTOMATIC DRIP TAPE DESIGN

18. Open the Reports|Zone Design Reports|Zone Design Summary and notice that the valve pressure has been set to 10.5 and the resultant pressures throughout the zone have been recalculated from that. See Figure AD 7. Note that this step also ‘finalises’ the zone design.

---

## Slide 15

SIMPLE AUTOMATIC DRIP TAPE DESIGN

ENTERING MANAGEMENT REQUIREMENTS

19. Now we wish to assign the zones to system flows. Select Design|Assign All Zones to One System Flow as we only have one Zone (control valve or block). You will notice that “Area no. 1” will operate on System Flow 1 as indicated Figure AD 8. Click [OK].

---

## Slide 16

SIMPLE AUTOMATIC DRIP TAPE DESIGN

MAINLINE DESIGN

20. Now we wish to size the mainline, select Design|Mainline Design|LP Design.

21. Look at the Reports|Mainline Design Reports|System Duty Report to see the required demand on the water supply. This is the pressure and flow that is required downstream of the headworks to operate the system you have designed.

22. Save the design as automatic dripline.dez

AUTOMATIC LABELLING

23. Now select Settings|Labels to open the labelling settings. In this dialog you can select which types of items you want labelled by checking the appropriate check boxes. Check the “Irri. Blocks” option and then click the [Text] button.

We can add other key words into the text boxes so that the automatic label can say as much as we want. The text box is loaded with the default of the area name. We want to add the area size, the name of the tape, the number of rows and the flow with the correct units. To do this, we need to use the appropriate keywords

---

## Slide 17

SIMPLE AUTOMATIC DRIP TAPE DESIGN

#NAME# The name of the Block/Area.

#DESC# The Tape description

#AREA# #AREAUNIT# The area of block including units.

#NUMROW# The number of rows (remember to add a space and then the word ‘Rows’ after the key word).

#ACTFLOW# #FLOWUNIT# The actual flow, as calculated during the design process, including the units.

#VALVEPRESS# #PRESSUNIT# The valve pressure and pressure unit

#SHIFT# Station or System Flow number

---

## Slide 18

SIMPLE AUTOMATIC DRIP TAPE DESIGN

24. Add the text and keywords as seen in Figure AD 9. Click [OK] on the text box.

25. Now we can set the [Background] options. We can specify a fill behind the label in a colour of our choice and a border. Select a colour for the fill and a colour and line thickness for the border. Click [OK].

26. Leave the “Layer” set to [DEFAULT] – this means that the labels will automatically be placed on the IRRICAD Layer.

---

## Slide 19

SIMPLE AUTOMATIC DRIP TAPE DESIGN

27. The next option determines where the label will be placed. It can be BELOW the object (in this case below the Block), ABOVE, INLINE, to the LEFT or to the RIGHT. Select INLINE. Click [OK].

---

## Slide 20

SIMPLE AUTOMATIC DRIP TAPE DESIGN

28. Now select Modify|Select All and then Tools|Create Labels. The label will be placed in the centre of the Block.

If you wish to change the style of existing labels, go to Settings|Labels and make the changes required. For example, select the [Text] button for “Irri. Blocks” and change “Justify” to “Left” instead of “Center”. Click[OK] on both dialogs and then select Tools|Update Labels. All existing labels on the design will be updated to reflect the changes made in the settings. Note: if the fill behind the label does not appear large enough for the label, zoom in and the select Tools|Update Labels.