# V106 • Reinforced axle bevel with V102 compound and two V105 seats

Four-part retrofit plate only. Source baseline d3ae019a617f3125fe9c63d78dbc4b113601e158. Open H2D-PETG-V106.3mf as a project in Bambu Studio. Confirm standard 0.4 mm H2D nozzles, textured PEI and regular Generic PETG. Slice locally. The 0.12 Fine preset is overridden to 0.10 mm including the first layer, four walls, Arachne and 100% fill. Normal manual support paint is confined to the underside of the existing 11T spur. No support on the axle gear or cups. Clean and inspect the teeth and journals before installation.

Fit the V106 14T gear hub toward the spring, keep the M2×3 locator and install both cups with pockets toward the spring. Use the existing V102 7T bevel. With the motor disengaged turn the compound ten turns for five axle turns both ways. Check backlash, cup friction and that neither axle stop binds. Inspect for tip-only contact with a marker. Stop if tight, skipping or shedding debris. Test wheels raised before short loaded runs. Do not stall the motor.

## Changes and evidence

The 14T ring uses more material under the teeth, a widened hub-side tooth section and quadratic blends into the roots. Blend setback 0.16 mm. Small-end root diameter 5.88 to 6.20 mm, at the maximum tip diameter 6.58 to 7.18 mm. Same nominal hub, locator, 4.30 mm across-flats socket, outer profile stations and ratio. The contact surfaces have changed. V102 compound and V105 cap file hashes match the prior plate.

See evidence.txt. The mesh counts are interference samples at running phase followed by deliberate phase offsets testing engagement. Offset tests with vertical error rephase the mesh. No forced load or material strength simulation. The static assembly includes the two seats, no spring. The motor pinion is an envelope and the locator overlaps the tapping pilot intentionally. Rotating ring envelope approximated by 180-sided frustums. Tests are nominal and cannot account for print error, preload or wear.

Paths are measured on the G-code of object 104. Count extrusion centerline crossings at half tooth height by angular sector for every 0.1 mm layer above the 4.8 mm hub. Two crossings can be opposite sides of one continuous perimeter. They do not establish two independent walls across the entire tip. Estimated radial bead reach uses the slicer width comments. CLI slice succeeded with an empty plate warning. Its analyzer flagged stock H2D start/end commands T1001, T65535 and T65279. Headless rendering lacked a display. Machine commands were unchanged. Distribute only the editable unsliced project.

## Rebuild

Use Python with numpy, VTK and manifold3d 4.0.0, Blender 4.3 and the extracted Bambu Studio 02.09.02.65 Linux AppImage. Work in a fresh directory containing these scripts, the original Batmobile-V98-assembly.blend, V102-compound-7T.stl, V102-axle-14T.stl (reference only), V105-spring-seat.stl and squashfs-root. Put the prior plate's test.gcode in ../h2d for comparison. Generate machine.json, process.json and filament.json per ../plate105/h2d/profiles.py. Run bash run.sh.
