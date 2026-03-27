# IrriCad Tutorial - 1.4.3 A SIMPLE ORCHARD DESIGN

> Source: `Gyakorlat\Irricad tutorial\IrriCad Tutorial - 1.4.3 A SIMPLE ORCHARD DESIGN.pptx`

---

## Slide 1

IrriCad Tutorial - 1.4.3A SIMPLE ORCHARD DESIGN

---

## Slide 2

Tasks covered in this tutorial

Drawing simple background information

Creating sprayline outlets

Drawing a block of connected spraylines (laterals)

Specifying lateral and outlet spacing

Using Circular Cursor as a placement aid

Connecting up multiple zone items

Saving a design

Specifying the maximum allowable velocity

Limiting number of pipe sizes selected by computer sizing

Tutorial videos: https://www.irricad.com/videos/

---

## Slide 3

A SIMPLE ORCHARD DESIGN

1. Double-click on the IRRICAD icon or select Start|All Programs|IRRICAD|IRRICAD Pro V16 to start IRRICAD. If IRRICAD is already running select File|New to start with a clean design.

2. Go to Settings|Irrigation - Design Specific and [Browse] for the Tutorial.mdb database. Highlight and select [Open].

3. Change the “Zone Pipes” line width to 2 and the “Mainline Pipes” line width to 3.

4. Go to the Units tab and click the [Metric] button to restore the default units for this tutorial. These settings can be retained for each design by clicking the [Save As Default] button.

5. Select the Misc tab and click the Medium “Design Size”. Change the “Base Database Symbol Size” to 3m. This determines the size of the symbols according to the size of the design. When you are finished click [OK].

---

## Slide 4

A SIMPLE ORCHARD DESIGN

ENTER BACKGROUND INFORMATION

Background information is information required to position the irrigation system. Examples include boundaries, roads, buildings, text and symbols. For this tutorial we will put in a 120 x 45m rectangle for the block boundary.

6. Select Draw|Rectangle|2 Point and move the cursor to the bottom left of the screen and click the left mouse button to start the rectangle. You will notice that the status bar will ask you to enter the corner point of the rectangle prior to you clicking the mouse and for you to enter the opposite corner after you have placed the first. Draw the cursor away from the first point and left-click to place the second point.

7. Now select Modify|Change and click on the border of the rectangle. Edit the “Width” to be 120 and the “Height” to be 45 as in Figure SM 2. Click [OK].

---

## Slide 5

A SIMPLE ORCHARD DESIGN

8. Select View|Zoom All.

Your design should look like Figure SM 3

---

## Slide 6

A SIMPLE ORCHARD DESIGN

PLACING THE BLOCK

9. Before placing any laterals select Settings|Irrigation – Design Specific. Check the “Create Wetted Radii” and “Create Sprayline Outlets” check boxes (under normal circumstances “Create Sprayline Outlets” should be unchecked as the number of outlets may be high and will consequently slow down redrawing of the design). Click [OK].

10. Now view the layer bar on the right-hand side of the screen or go to Settings|Layers and scroll down until you see SPRAYLINE_OUTLETS. Check the box to turn this layer on (this layer can also be turned on in View|Sprayline Outlets). Click [OK].

---

## Slide 7

A SIMPLE ORCHARD DESIGN

Drawing in each sprayline would be very tedious, we can however enter a block of connected spraylines (laterals) by selecting a polygon and ‘applying’ the required block properties to it.

11. To do this use the Modify|Select Object menu and click on the rectangle edge (it should change colour) and then select Zone|Spray Irrigation Block. Click [OK] on the message asking if you want to create block entities from the selected item.

12. A dialog for setting the lateral and block properties will now be displayed. As you are completing a newdesign we want IRRICAD to size the laterals so leave the pipe as “Computer Selected”. The laterals willbe placed at ground level so the “Depth” field can remain at 0.0.

13. In the same dialog, select the Microsprinkler 360 degrees and click on it to select it. Select the WHITE 360 as the nozzle in the “Nozzle” field, highlighting the required nozzle and left-clicking the mouse. Enter a pressure of 14m.

---

## Slide 8

A SIMPLE ORCHARD DESIGN

14. Selecting a riser (outlet connector) is optional but in this example we will use a Microsprinkler stake and tube 3/8” (10mm). In the same dialog, select the Microsprinkler stake and tube 3/8” (10mm) from the “Riser” dropdown list.

15. Enter the “Lateral Spacing” as 4m. Enter the “Outlet Spacing” as 3.5m.

16. Select the [Options] button and check “Determine Automatically” for the “Lateral Direction”, make sure that the option checked for “Reference Outlet” is “Determine Automatically”. Click [OK].

---

## Slide 9

A SIMPLE ORCHARD DESIGN

17. Set the outlet spacing type to “Rectangular” with an “Offset” of 0%. The dialog should look like Figure SM 4.

---

## Slide 10

A SIMPLE ORCHARD DESIGN

18. Now click on the Block tab, this tab contains options for automatically placing submains and control valves.

19. Leave the “Submain” as “Computer Selected” and select Start from the “Position” dropdown box. Select the 3” (80mm) Electric Valve from the “Control Valve” dropdown and select Centre as the “Position”. Enter a “Valve Stub” of 1.5m. Click [OK].

---

## Slide 11

A SIMPLE ORCHARD DESIGN

20. Because we selected “Determine Automatically” for the “Lateral Direction” we simply need to select the left-hand boundary to indicate the row direction. The laterals are now automatically drawn, with a submain at the top of the block and a central valve with a 1.5m stub, as in Figure SM 6.

---

## Slide 12

A SIMPLE ORCHARD DESIGN

21. Now we are ready to enter the Mainline. Select Mainline|Pipe. Set the pipe as “Computer Selected”, the “Depth” as 0 and the “Line Width” as 3. Click [OK]. Connect the pipe to the control valve by clicking on it and then draw the mainline pipe out upwards for approximately 10m. Note that the status bar indicates the distance travelled since the last left-click via the    ‘d=’ field. Left-click to place the end of the pipe and then Right Click|Restart.

22. Select Mainline|Water Supply. Connect to the junction on the left end of the mainline pipe by placing the eater supply on top of the junction. Accept the default name of Supply No. 1. Do not enter any flow or pressure requirements (IRRICAD will assume that the water supply is unrestricted and will determine these requirements during design and analysis). Click [OK]. Your design should look like Figure SM 7.

---

## Slide 13

A SIMPLE ORCHARD DESIGN

22. Select Mainline|Water Supply.

---

## Slide 14

A SIMPLE ORCHARD DESIGN

23. Select File|Save and save the design as orchard design.des. This completes the entry of the hydraulic components of the design.

THE DESIGN PROCESSChecking Connections

24. First, select Design|Check Outlet Connectivity. If everything is connected, proceed with Design. This tool is optional but is recommended for new users and for complex designs. Any unconnected items will be marked with a red cross in a circle. These can be removed by selecting Design|Clear Connectivity Marks.

If any outlets or control valves are marked as unconnected, check that you cannot see a black junction where the outlet, control valve or water supply connects to the pipes (use View|Zoom Window and draw a window where you want to zoom in). If you see a black junction at either of these points, it is because the valve, water supply or outlet is not connected to the pipe. Select the valve, water supply or outlet (Modify|Select Object and click on the item) and move the item to the centre of the junction (Modify|Move and click on the item). The junction will disappear when the item is connected to a pipe. If you are still having trouble with the connection, check the “Default Snap Mode” in Settings|Snap is “Connect”. Another reason items might not connect is that you are trying to connect zone items on to mainline items or vice versa. Remember that only a control valve can       connect to both zone and mainline items.

---

## Slide 15

A SIMPLE ORCHARD DESIGN

Zone Design

25. Select Design|Design Parameters|Hydraulic Parameters and set the “Maximum Zone Pipe Velocity” to 1.5m/s. Click [OK].

---

## Slide 16

A SIMPLE ORCHARD DESIGN

26. Select Design|Zone Design|LP Design. This method of computer sizing takes into account the maximum allowable velocities (in Design|Design Parameters|Hydraulic Parameters) and the pressure requirements of the sprinklers. Select this option to have IRRICAD size the laterals and submain for the zone.

27. You will notice that 5 pipe sizes have been selected for the submain. In order to simplify installation we will limit the number of pipe sizes that can be selected for the submain. Select Design|Zone Design Configuration and enter 3 in the “Number of Submain Sizes” column. Click [OK] and re-run Design|Zone Design|LP Design.

---

## Slide 17

A SIMPLE ORCHARD DESIGN

28. It is advisable to check the data in the zone reports after zone design (Reports|Zone Design Reports). At this stage the Zone Design Summary report gives a good indication of the overall design performance of the zone, showing the allowable range and actual minimum and maximum outlet flows and pressures. Click on the [X] to close the report window.

Entering Management RequirementsThe primary purpose of management is to allow you to specify an operating sequence for the zone control valves. This operating sequence is then used to set up a series of flow conditions so that the mainline can be correctly sized and analysed.

---

## Slide 18

A SIMPLE ORCHARD DESIGN

29. Select Design|Assign All Zones to One System Flow. IRRICAD assigns Area no. 1 to operate on System Flow 1 as in Figure SM 8. The on and off times (one hour operating time), for the system flow, are automatically listed. Click [OK]. We are now ready to proceed with the design process.

---

## Slide 19

A SIMPLE ORCHARD DESIGN

30. Now have IRRICAD size the mainline, to do this select Design|Mainline Design|LP Design. IRRICAD will then size the mainline and calculate the water supply pressure necessary to ensure that the zone control valve receives the required pressure. You should have results similar to Figure SM 11.

---

## Slide 20

A SIMPLE ORCHARD DESIGN

DISPLAY REPORTS

31. You may wish to view some of the design reports. As described previously the Zone Design Summary Report (Reports|Zone Design Reports), detailed in Figure SM 12, shows a summary of the pressurevariation in the block.

---

## Slide 21

A SIMPLE ORCHARD DESIGN

The System Duty Report (Reports|Mainline Design Reports) shows the duty required at the water supply. The Mainline Summary Report is a summary of actual and required pressures at the zone control valve.Other tools that may be helpful, particularly in undulating blocks, are described below.

The hydraulic gradeline tool (Reports|Hydraulic Gradeline) allows you to click on a lateral or submain pipe and see a graphical display of the pressure along that section of pipe. For more information on this tool see the Release Notes (Help|Release Notes). Another useful tool, Reports|Show Pressure Zone Limits, shows visually the location of the emitters with the minimum and maximum pressure within a zone. If you have had trouble doing this design, please check the following: Size of the rectangle – select Modify|Change and click on the rectangle boundary to check the “Height” and “Width” are 120 x 45m. Note this tutorial could be repeated using the Zone|Tape Irrigation Block tool for Drip tape blocks.

---

## Slide 22

1.4.4 WORKING WITH MULTI-VALVE DESIGNS

Tasks covered in this tutorial:

 Using the Selection Filter

 Splitting blocks

 Automatically Connecting Valves

 Running more than one valve

 Managing multi-valves in Design

 Limiting the number of pipes selected

 Multiple valves running together

---

## Slide 23

1. Complete the above tutorial (A Simple Orchard Design) if you have not done so already. We wish to break this block up into more zones, as the flow of the entire block is too great for the water supply.

2. To automatically break the block into 3 even parts we can use the subdivide tool. Go to Modify|Selection Filter and set the “Type” to Area and check the “Filter” check box. Make sure that all the other fields in this dialog say [ALL]. Click [OK].

---

## Slide 24

The filter ensures that only Irrigation Area items can

be selected to make selecting the correct item easy.

3. Go to Modify|Select Object first and then click on

the cyan Area boundary and then select Tools|SubDivide

Block. In the “Slices” section, select “Number” and type

in 3. In the “Cuts” section, select “None”.

---

## Slide 25

4. Click [OK]. A dialog will appear and a preview of the subdivision specified will be shown in the design view. Click the [Accept/View Changes] button to accept the subdivision.

---

## Slide 26

IRRICAD will automatically subdivide the block and connect submains and control valves to each new subblock, thereby creating three new zones.

5. Now to go back to the Selection Filter and turn it off you can left-click on the red field at the bottom right of your status bar.

---

## Slide 27

6. Now select Tools|Connect Valves for IRRICAD to automatically connect mainline pipe to the new valves.

7. Now we will specify how the zones will be operated. As we want each zone to run by itself select Design|Assign Each Zone to a Unique System Flow. The dialog will automatically assign system flows to our zones. Note also that each zone has been given a new name based on the original block area name. Click [OK]

---

## Slide 28

8. Select Design|Zone Design|LP Design. Once again you will notice that multiple submain sizes have been selected.

9. Go to Design|Zone Design Configuration and change the “Number of Submain Sizes” to 3 for all zones, rerun Design|Zone Design|LP Design.

10. When you are happy with the zone design results and do not need to make any changes run Detailed Analysis. In order to run Zone Detailed Analysis first set the valve pressure via Design|Zone Design Configuration. In the “D/S Valve Pressure” column enter the pressure stated in the “Actual Valve Pressure” column.

11. Now run Zone Design|Detailed Analysis to finalise the zone design results. Check the Zone reports.

12. Run Design|Mainline Design|LP Design. View the System Duty report when complete (Reports|Mainline Design Reports|System Duty)

---

## Slide 29

1.4.4.1 VALVES RUNNING TOGETHER

Throughout the above tutorials we have usually specified that all valves operate independently regardless of the number of valves in the system. We will now look at different scenarios where more than one valve is operating at the same time.

13. Select Design|Assign Zones to System Flows. Increase the total “Number of System Flows” to 4. Click [OK] to refresh the screen and create a field for the new system flow. Leave the “Operating Times” as the default (the actual running time is unimportant in this case) and click [OK] again. Now you can visually select which zones will operate on which system flow. As Area no. 1-1 is already allocated to System Flow 1, Area no. 1-2 is already allocated to System Flow 2 and Area no. 1-3 is already allocated to System Flow 3, we simply need to add the 4th System Flow.

14. Now click on all three areas – 1-1, 1-2 and 1-3 one after the other with the mouse to highlight each area. Once again Right-click|Assign to Sys Flow and change the “System Flow Number” to 4. Uncheck the “Replace existing system flows in Zones” check box. In this way we have specified that we want to allow for these three zones operating independently AND also at the same time. Click [OK].

---

## Slide 31

The “System Flows” dialog box should now show all three individual flows and also the combined flow of all three zones in System Flow 4. In addition, the symbols for the zones will display the system flows that they are assigned to. For example Area no. 1-1 is assigned to system flows 1 and 4.

---

## Slide 32

15. Re-run Mainline Design|LP Design. Note that you do not need to re-run Zone Design or Analysis since nothing has changed in the zones. However, you will need to run LP Design for Mainline Design because the required pipe sizes may well change with the different flow regime.

16. Now open the System Duty report (Reports|Mainline Design Reports|System Duty).