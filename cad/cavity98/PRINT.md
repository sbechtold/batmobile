# V98 • Rear drive with the V91 exterior

First article, millimeters. Read DRIVE.md first. Use the rear-drive-test section before committing to the shell. See the three JPGs for orientation. The Blender file is an inspection assembly in road coordinates. Use the individual print files for slicing.

## Parts and hardware

- One V98 shell, one V97 chassis-bed and one V96 switch riser. Print underside down. Drop each part to the bed individually. The chassis print file starts at Z0. In the assembly it sits at Z5. Use 100% scale, 0.16 mm layers, 3–4 perimeters and start with 12–15% infill for the shell. Check supports under the cavity roof, turbine, bridges and fins in preview. Keep supports accessible for removal from below. Clear all debris from seats, arches and sockets. Check the 226.53 × 96.93 × 52.42 shell envelope on the plate.
- One each V95 front and rear shaft, four split caps, one V95 compound, one wide10 bi-cone and one snap cover. See DRIVE.md. No collars or extra spacers.
- Two battery screw-down straps, two copies of motor-screw-down-strap.stl. Omit both side clips. PETG, supplied orientation with the flat 8 mm extrusion face on the bed. Keep bores clear. Four M2×6 per battery and motor set thread into plastic.
- Four M2×6 wheel screws, two M2×6 cover screws, four M2×6 body screws (18 M2×6 total). Eight M2×8 for bearings. Use heads up to Ø4 × 2. One M2×3 headless locator. Four M2 heat-set inserts about 3 long for shell only. Confirm your insert's recommended pilot against Ø3.26 × 3.45 on scrap before heating. Screw relief Ø2.39 to 5.68 from seat.
- Existing motor with factory pinion, matching supply (modeled 9 V battery body 51 × 26 × 17), connector, insulated wire and slide switch with two additional M2 screws. Choose length for actual switch flange plus the 2.4 riser plus about 2.5 engagement, no protrusion. Confirm electrical ratings and polarity before use.
- Choose ONE wheel method. H2D/PRINT.md covers the aligned PETG/TPU job. Alternatively print four B rims socket down, decorative face up, and two each loose 26 front and 30.25 rear TPU tires flat. All 16 wide, rim OD 19.5. Align six keys, work the bead evenly over the lip and check both beads. Loose tires include 0.10 radial preload. Never co-print those loose STLs. Test B hex fit before printing four.

## Assembly

1. Trial-fit the empty chassis. The underside and shell base should be flush, 5 above road, with 0.28 perimeter allowance. Install inserts flush at X −95 and 91, Y ±23. Check the Ø4.3 × 2.1 recesses and Ø2.3 clearance holes. Body screws project 4.6 into seats, leaving 1.08 nominal tip space. Remove shell for assembly.
2. Print the riser flat in PETG at 100%. Set it between switch and chassis with holes along Y. Install the switch across the car at X −61 with actuator down. Slot 6.4 along X by 11.2 across, pilots at Y ±7.5. Check both detents, body clearance to front shaft and ground gap. The slider model assumes 5.4 mm road clearance. Measure the actual switch before mounting.
3. Install passive front and driven rear shafts, gears and wheels per DRIVE.md. Front X −72.12 Z13, rear X 66.88 Z15.125. Wheelbase 139. Confirm free movement under light load.
4. Seat the 24 × 33.5 motor with pinion aft on Y −3 Z24.125. Fit identical full bridges at X9.76 and X33.76. Use two M2×6 screws per bridge. Check the aft bridge clears the shell before tightening the body screws. Snug the fasteners alternately by hand. Check pinion and flange movement before connecting power.
5. Battery lies flat centered X −27.24 between stops. Fit the two straps at X −43.24 and −11.24. Verify the actual battery including snap, tabs and wire bend space. Leave the battery disconnected while wiring the switch in series. Keep leads away from gear teeth, axles, body seats and shell seam. Switch fasteners, terminals, inserts and wiring are not modeled solids.
6. With power disconnected lower shell vertically, check no wires pinch, then tighten four underside screws evenly. Spin wheels by hand and check under load. If clear, support the car wheels off the bench for a brief direction check. Disconnect before correcting polarity for a reversible DC motor. Stop for rubbing, excess drag or heat.

See CLEARANCE.md for the limits of the digital checks. No physical print has been tested.

## Upgrading from V97

Reuse the chassis, V96 riser, wheels, axles, gears, bearing caps, snap cover, hardware and battery straps. Reuse the full motor strap and print one more identical copy. Install four compatible inserts in the new shell. Leave the two previous motor clips off. Check the real switch tip, pinion, battery connector, wires and wheel rotation with no power before operation.

In the slicer, inspect the long battery ceiling, short center bridge behind the turbine and openings around the axle. The new shoulder slopes are 45°. Use the preview to check support access from the underside. The measured reduction in shallow surfaces applies to the front pocket only. Keep any support needed on the external turbine, fins and the wider battery compartment.
