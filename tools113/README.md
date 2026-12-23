# V113 • Enclosed battery box

Print V113-box, V113-chassis and V113-hatch as a set. The battery and attached plug together measure 51 × 26 × 17 mm. The rectangular pocket is 52 × 27 × 17.6 mm. Interior limits are X −54.25 to −2.25, Y ±13.50 and road Z8.5 to 26.1. No extra plug length is required. The installed two-screw hatch is the bottom of the enclosure. One 4.8 mm wide U slot is centered in the motor-facing end and runs 10.9 mm from the lower edge to its round crown. The enclosure is not watertight.

## Print and assemble

1. PETG, 0.4 nozzle, 0.16 layers, four walls as a starting point. Print the box open side up with the flat roof on the bed. Use local support under the projecting screw ears. Confirm the short bridge at the slot and clear the holes and wire edges. Print the chassis and hatch flat, underside down. Check the bridges above the hatch tabs. The two H2D projects in the full kit cover the unchanged shell and drivetrain parts only.
2. Disconnect power. Test the new hatch before heating inserts. Install two M2 inserts about 3 mm long in the chassis at X −27.24, Y ±17.85 from underneath, flush in the recesses. Same 3.26 mm pilots as before. Install the V96 riser at X −63.10. Dry-fit the front axle cap because lateral riser clearance is only 0.10 mm. Retain the V109 shell, six body screws and existing motor and drive.
3. With the battery removed, place the snap inside the box. Slip both insulated leads together through the open end of the small slot and lower the box onto the chassis. Keep the switch-to-motor wire outside. Tuck the long wires into opposite channels, leaving sufficient slack for a battery swap. Make sure the wires sit clear of all four seating surfaces. Use four M2×6 screws in the plastic posts at X −43.24 and −11.24, Y ±18.90. Hand tighten lightly. The box stays in place during changes.
4. Through the underside opening, connect the battery with terminals toward the motor. Test withdrawal with the car unpowered, gripping the snap directly. Fit the solid hatch with two M2×6 screws into brass, heads up to Ø4 × 2. Check both hatch orientations before tightening, as the ears are offset. The longer end faces the switch. To remove, take out both screws, support the battery and tilt the chassis. No pry hole passes through the lid.

## Validation

Full 51 × 26 × 17 connected envelope and vertical withdrawal checked. The internal division of the modeled pack into a 45 mm body and 6 mm snap is illustrative. The plug and pack have a combined length of 51. Nominal centered connected pack to motor can gap 9.01 mm, box to motor can 7.11 mm. No interference at the modeled wire positions or on four Ø8 driver paths with the shell removed. Assumes Ø1.6 wire and estimated tabs. Real wire flex, lead lengths, solder size, tolerances and slicing have not been tested. Do not cut leads to simulated lengths.

## Rebuild

Base 6bcf032591f4e98ac2e543da5e7ac11c624fca4f. Rebuild tools112 with earlier intermediates including the V111 assembly and component meshes. Use the same Python and Blender environment from repository root.

    python tools113/parts.py
    python tools113/wires.py
    python tools113/test.py
    blender -b out/V111.blend -P tools113/scene.py
    python tools113/package.py
