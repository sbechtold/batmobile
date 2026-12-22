# V102 • Matched bevel pair for V98

Replace both gears together. Keep the V98 assembly including the plate, mounts, motor pinion, 86 mm rear axle, snap cover, caps and locator. Never mix old and new gears.

## Print one of each

- V102-compound-7T.stl includes the original 11T motor spur. Small bevel down. Check bed flare and use a brim if necessary. Support under the large spur and inspect backing overhangs. Keep supports off the journals and tooth flanks.
- V102-axle-14T.stl replaces the old axle gear. Place the long round hub on the bed. Keep the hex socket and radial pilot clean.

For the H2D, start with dry PETG, 0.4 mm nozzle, 0.10 mm layers, variable line width, four walls, 100% infill, 100% scale. Try 20–25 mm/s outer walls with a calibrated filament profile. Examine the sliced teeth one layer at a time. Reject missing paths, fused gaps or weak first-layer teeth. Check the 3.76 mm journals turn freely in 4.10 seats. Do not enlarge the sockets or loosen the cap screws to force a fit.

## Bench test before a floor run

Disconnect power, remove the motor and clean all plastic debris. Inspect the snap hooks and seats. Check that the rear axle spins freely with the caps snug. Face the steep side of the 14T toward the small bevel, long hub toward negative Y. Align the side pilot with the shaft pocket. Fit the headless M2×3 below flush. The rear gear must turn with the shaft. Install the compound and latch both hooks before seating the two outer M2×6. Confirm no lift. Paint a small washable marker stripe across a few teeth and inspect contact. Stop for tip-only contact.

Turn the compound ten complete turns for five rear axle turns. Repeat in reverse under light finger drag and with the axle at both side stops. Reject any clicking, binding, skipping, shaft lift or wheel rubbing. Reinstall the motor and check pinion alignment and flange clearance. Use a brief reduced-power test with wheels raised, then short floor runs at reduced power. Use a compatible current-limited supply or motor controller if available. Keep fingers away while powered. Stop for shavings or heat. No motor voltage or stall current is assumed.

## Geometry checks and limitations

The compound bevel extends 0.60 mm toward the axle while its back stays fixed. Axial span rises from 2.65 to 3.25 mm. The 14T tooth profile reaches 0.05 mm farther toward the compound axis than V99. The 2:1 bevel ratio stays unchanged. Minimum compound root and crest widths are 0.852 and 0.773 mm. Axle gear minima are 0.664 and 0.618 mm. All four match or exceed V99 throughout the ruled sections. Wheel speed remains the same as V99 at fixed input speed. This does not limit startup torque. Check the thin ends of both tooth sets for continuous extrusion before printing. More span alone cannot predict strength.

## Clearance and engagement

The inward stop leaves 1.04 mm to the rotating hex corners, or 0.84 mm with an extra 0.20 mm displacement. The centered journal has 0.17 mm radial clearance. The backing clears the plate and cover by 0.212 mm at the closest sampled stop. The axle gear clears the plate by 1.125 mm. Both parts are single closed meshes. No unexpected static intersections were found. The motor pinion is modeled as an envelope and its actual tooth fit needs a bench check.

The exported pair cleared 1,440 centered positions and 25 axial combinations at 104 positions each. Seven further offset cases included rephased vertical displacements. At centered travel, taking up angular play in either direction gave first contact within the added segment in 27 of 104 samples per direction. This measures where contact begins. Loaded contact area, wear and floor performance remain untested.

## Rebuild

Use the V102 source on sbechtold/batmobile with the original V98 complete archive extracted into v98 at repository root. Run sh cad/drive102/run.sh with CadQuery, NumPy, manifold3d, VTK, Blender and ImageMagick. See evidence/v102-drive.txt for raw checks.
