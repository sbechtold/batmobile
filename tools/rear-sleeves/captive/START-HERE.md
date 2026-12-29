# Rear bearing conversion E • first physical trial

This is a four-part upgrade for the V174 car with the V175 narrow wheels. Leave the shell, front end, motor, V102 compound drive and its cover unchanged. Transfer the existing electronics, hatch and mounting hardware from the V160 chassis. Store the old drive parts together for rollback.

## Print once at 100%

The 3MF files are geometry-only plates. Select your H2D, nozzle and filament in Bambu Studio. The STL folder is an alternative. No bearings are printed.

| File | Parts | Starting settings |
|---|---|---|
| 01-Axle-and-caps.3mf | 1 Axle-14T, 1 Cap-Straight, 1 Cap-Offset | PETG, 0.10–0.12 mm, 4 walls, solid |
| 02-Chassis.3mf | 1 Chassis-E with both lower mounts | PETG, 0.16 mm, 4 walls, reinforce the screw and pocket regions locally |
| Optional-Seat-Test.stl | Optional short section of the two chassis seats | Same settings as chassis. Use with the first plate to check the fit before printing the large part. |

Keep the shaft horizontal for continuous strands along its length. **Enable supports under the shaft on both sides of the gear.** Only the gear reaches the bed. Check layer preview for supported hex ends, gear overhangs and journal undersides. Use a brim if needed. Print the caps on their supplied outside faces and chassis bottom down. Use local support where necessary. Remove residue from screw paths and bearing seats. Do not round the inboard stops or sand the journals undersize. Recheck bearing fit since horizontal journal finish may differ from the vertical coupon.

## Install with power disconnected

1. Use two purchased MR106ZZ bearings (6 × 10 × 3 mm), four M2×8 cap screws and two M2×6 wheel screws with the original head styles. Use the existing compound cover hardware. No spring, cups, separate bicone, old axle, sleeves, shaft locks, glue or radial screws.
2. Slide a bearing over each 4 mm hex end onto the Ø5.90 mm shaft, up to the flat shoulder. Stop if either bearing binds or rocks. Avoid applying force through the outer race. Verify each shoulder clears the shield and bears only on the inner ring. Check the actual metal ring widths before tightening.
3. See Assembly-E.png. Place both bearings in their lower cradles together. The long smooth hub points toward the straight cap. The tapered toothed end faces the offset cap. The shorter screw ear goes beside the compound gear. Seat the outer rings between the retaining lips. Fit matching caps and start the four M2×8 screws by hand in the printed pilots. Tighten evenly just until seated. Never draw a misplaced bearing into its pocket using the screws.
4. Check free rotation before meshing the drive. Neither outer ring should escape sideways or turn in its pocket. Shoulder spacing is 25.75 mm. Centered bearings give 0.15 mm total end play. The 3.10 mm pockets allow up to 0.25 mm overall in ideal geometry. Check manually at both limits. Reject drag, a walking bearing, cracked ears or excessive looseness.
5. For final assembly, engage the original compound gear and fit its cover. Rotate through several turns at both axial limits. Fit the wheels with their original end screws. Lower the unmodified shell vertically and repeat by hand under the car's weight. Confirm wheel clearance, smooth rolling and tooth engagement. Stop for rubbing, binding, slipping or gear skipping before running under power.

## Validation and scope

Closed single-solid meshes, pilot access, nominal bearing envelopes, roof and axle clearances, V175 tire envelope and 309 gear positions were checked in CAD. Checks.txt includes the results. These are geometric checks. Slicing, real bearing races and shields, PETG fit, printed strength, loaded gear contact and rolling resistance need bench verification.

Source ac0c8ac1f958b4d9e711a68480f9596666245f66. Keep the existing V174 shell. For rebuilding, use the Trial A extract.py inputs with its sibling bench and trial directories. Run captive/build.py from the directory holding Batmobile-V174-Complete.zip and save stdout to captive/result.txt. Run captive/draw.py and captive/package.py in sequence. Dependencies include Python, numpy, trimesh, manifold3d, scipy, networkx and matplotlib.
