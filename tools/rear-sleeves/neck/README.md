# Rear axle • Trial C • Unpowered fit check

Use one 3MF plate for the H2D. Each contains one replacement axle and two identical sleeves. The STL folder contains single parts as an alternative. These are meshes without slicer settings. Use the same PETG and fit compensation as the calibration print. Select the closest sliding fit with the printed hex installed.

| Calibration bumps | Diameter | Plate |
|---|---|---|
| 1 | 5.90 mm | Sleeve-C-5.90.3mf |
| 2 | 5.95 mm | Sleeve-C-5.95.3mf |
| 3 | 6.00 mm | Sleeve-C-6.00.3mf |

Keep the Trial A jig, caps, spring parts, bicone and hardware. Replace the axle and both sleeves together. Do not redrill the previous shaft. The old and new pilot centers are only 1.10 mm apart.

1. Print solid at 0.10–0.12 mm layers with the shaft on a flat and the long sleeve ends down. Support the shoulder if needed. Check the sliced walls around both openings. Remove stray material without rounding the flat bearing stop.
2. Confirm the actual M2×6 countersunk screws match the model. It assumes 6 mm overall including a 4.00 mm diameter, 90° head. The package label alone cannot confirm that geometry. No washer goes under this head.
3. Fit the bicone and spring hardware as in the original trial. Face the short ends of the sleeves toward the center through the bearings. Align each countersink with the flared end of its axle pilot. Leave the opposite sleeve hole open for the tip. The Ø1.65 mm through pilots are printed. Only clear blocked pilots to that size with the shaft removed and supported. A 2 mm through drill would remove the plastic needed to hold the threads.
4. Start both screws by hand and stop when seated. The top plane should sit 0.20–0.25 mm below the sleeve crown. The tip extends 0.25–0.30 mm past the opposite surface. Do not tighten further to chase clearance. Reject a split, raised edge, stripped pilot or loose sleeve.
5. Disconnect power. Check full rotation at both travel stops in the jig, then lower the shell gently and repeat with the car's weight on its wheels. Mark the head edges and tips with removable marker to detect contact. Check spring return and verify no rub or slipping. Stop if the shell catches or the axle binds. Keep the exterior intact.

## Geometry and limits

The bearing centers remain at ±14.45 mm. The Ø6.90 mm square thrust faces remain at ±16.10 mm. Shoulder spacing of 32.20 mm over a 31.90 mm bearing span leaves 0.30 mm total travel. Both screw centers are at ±18.30 mm. The collar skirt is removed. The countersink surface is 6.54–7.20 mm² versus 10.25 mm² in Trial B. The narrow seat and through hole may reduce strength.

The nominal head and tip sweep up to 3.4004 mm radius. At the shell throat 19.46 mm from center, the nearest screw center at full travel is 1.01 mm away along the axle. The swept radius there falls to 3.247 mm or less. Clipped V174 shell triangles give a conservative 0.093 mm radial margin on both sides during installation and rotation. This is a radial bound, not a measured air gap. Runout, dimensional errors and flex can consume it. Physical fit, loaded deflection, thread retention and print strength remain unverified.

Source da72193464965c0e84b2e1616d15a5377402ad08. From the directory containing Batmobile-V174-Complete.zip, prepare the sibling trial/data files with Trial A extract.py. Run neck/build.py with Python and redirect output to neck/checks.txt. Run Blender in background with neck/render.py, then Python with neck/draw.py and neck/package.py. The shell hash is checked before validation.
