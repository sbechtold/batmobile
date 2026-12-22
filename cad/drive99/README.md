# V99 • Matched repair pair for V98

The photo shows stripped teeth on the small bevel after a powered floor run with PETG and a 0.4 mm nozzle. This trial addresses tooth width, backing and journal clearance. The photo cannot establish the cause. Use the existing 86 mm rear axle, motor pinion, snap cover, V97 plate, bearing caps, wheel set and shell. Remove BOTH old gears. Never mix revisions.

## Print one of each

- V99-compound-7T.stl includes the original 11T motor spur. Small bevel down. Check bed flare and use a brim if necessary. Support under the large spur and inspect backing overhangs. Keep supports off the journals and tooth flanks.
- V99-axle-14T.stl replaces the 18T. Place the long round hub on the bed. Keep the hex socket and radial pilot clean.

For the H2D, start with dry PETG, 0.4 mm nozzle, 0.10 mm layers, variable line width, four walls, 100% infill, 100% scale. Try 20–25 mm/s outer walls with a calibrated filament profile. Examine the sliced teeth one layer at a time. Reject missing paths, fused gaps or weak first-layer teeth. Check the 3.76 mm journals turn freely in 4.10 seats. Do not enlarge the sockets or loosen the cap screws to force a fit.

## Bench test before a floor run

Disconnect power, remove the motor and clean all plastic debris. Inspect the snap hooks and seats. Check that the rear axle spins freely with the caps snug. Face the steep side of the 14T toward the small bevel, long hub toward negative Y. Align the side pilot with the shaft pocket. Fit the headless M2×3 below flush. The rear gear must turn with the shaft. Install the compound and latch both hooks before seating the two outer M2×6. Confirm no lift. Paint a small washable marker stripe across a few teeth and inspect contact. Stop for tip-only contact.

Turn the compound ten complete turns for five rear axle turns. Repeat in reverse under light finger drag and with the axle at both side stops. Reject any clicking, binding, skipping, shaft lift or wheel rubbing. Reinstall the motor and check pinion alignment and flange clearance. Use a brief reduced-power test with wheels raised, then short floor runs at reduced power. Use a compatible current-limited supply or motor controller if available. Keep fingers away while powered. Stop for shavings or heat. No motor voltage or stall current is assumed.

## Geometry checks and limitations

The axial tooth span increases from 1.45 to 2.65 mm. The narrowest modeled root chord increases from 0.451 to 0.847 mm. Tooth chord is a geometric measurement, not a strength rating. Journal radial gap decreases from 0.25 to 0.17 mm. The bevel stage is now 2:1 versus 1.8:1. At equal motor speed the axle runs 10% slower. Theoretical output torque rises 11% at equal input torque, ignoring losses. This does not limit startup torque.

Check evidence/v99-drive.txt. The sampled tests include axial motion, selected combined offsets, and rephased vertical offsets. Phase probes show geometric engagement only. They do not establish strength, continuous loaded contact, tooth life, actual backlash or the cause of failure. The motor pinion is an envelope. Hand testing is essential.

Rebuild from GitHub base bfa15aef48fdf540d2ca8fa61192cf23010140a4 plus cad/drive99 in a clean checkout. Extract the original V98 complete ZIP to v98 at repository root. Use CadQuery, NumPy, manifold3d, VTK, Blender and ImageMagick. Run sh cad/drive99/run.sh. This is a two-part retrofit. All other V98 production parts stay unchanged.
