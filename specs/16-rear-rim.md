# 16 · Rear rim

## V175 • Narrow wheels for the V174 car

[Wheel kit](../tools175/Batmobile-V175-Wheels.zip) · [H2D full set](../tools175/V175-H2D-Wheels.3mf) · [Assembly and tests](../tools175/README.md)

Replace components 15–18 together for 2 mm more inboard clearance per wheel. Use 14 mm PETG rims and 14.72 mm TPU tires, 26 mm front and 30.25 mm rear. Existing V95 axles seat 10 mm into the 4.30 mm hex sockets with the same M2×6 screws. Outer faces, screw seats, chassis and V174 shell stay fixed. The V174 complete kit below contains the previous wider wheels.

Closed mesh and axle checks passed. Dual-material overlaps were below 0.001 mm³ per job. Sampled nominal inner gaps are about 2.88 mm front and 2.89 mm rear. These estimates assume seated wheels and rigid parts. Test screw retention, rotation and loaded drag physically.

## H2D dual-material wheels · components 15–18

[Four-wheel 3MF](../h2d-wheels/H2D-Wheels.3mf) · [Aligned STL pair](../h2d-wheels/H2D-Aligned-STLs.zip) · [Print guide](../h2d-wheels/PRINT.md)

V118 PETG rims and V122 aligned TPU tires share a 40 mm center spacing. No geometry or axle changes. Two 26 mm fronts and two 30.25 mm rears.

## V122 • Plain rounded sidewalls

[Print and build notes](../tools122/README.md) · [Checks](../tools122/results.txt)

Replace only the tires on the V118 ten-spoke rims. No lettering or test ring. The crown projects 0.72 mm past the rim, for 16.72 mm overall width. Diameters remain 26 and 30.25 mm. V116 shell, V113 chassis and drivetrain unchanged. The wheel envelopes cleared the shell with 0.5 mm margin. Snap and aligned meshes passed checks. Slicing and physical fit remain unverified.

## V121 • Rounded sidewalls and larger lettering

[Print and build notes](../tools121/README.md) · [Checks](../tools121/results.txt)

Replace only the tires on the V118 ten-spoke rims. V116 shell, V113 chassis and drivetrain unchanged. Try the front sidewall test ring first. All glyphs passed the 0.42 mm geometric line check. The wheel envelopes cleared the shell with 0.5 mm margin. Slicer paths, printed detail, fit and grip still require testing.

## V120 • GOTHAM GT 89 tires

[Print and build notes](../tools120/README.md) · [Checks](../tools120/results.txt)

Replace the tires only. Keep V118 ten-spoke rims, V116 shell, V113 chassis, V95 axles, V102 compound and V106 rear gear. Use 26 mm fronts and 30.25 mm rears with lettering outward. Both bead options passed geometry checks. The shell cleared a 0.50 mm expanded wheel envelope on all four corners. Floor grip, slicing and fit need physical verification.

## Current build • V118 ten-spoke bowl restored

Use the [V118 rim and wheel layouts](../tools118/README.md) on all four wheels. The five-spoke V119 variant below is retired. Use the original V118 kits from ac33432e12007e64695b65e85d3a2376e39ddb37. Both archive manifests passed verification. All 19 other STLs match V119 byte for byte. The V116 shell, V113 chassis and drivetrain remain unchanged. [Nominal fit checks](../tools118/results.txt) passed. Physical fit still needs testing.

## V119 • Concave five-spoke rims

[Print and build notes](../tools119/README.md) · [Checks](../tools119/results.txt)

Replace four rims only. Keep the V116 shell, V113 chassis, V95 axles, V102 compound and V106 rear gear. Five broad spokes with 0.78 × 0.42 mm channels surround the raised boss. Triangular pockets have closed backs. Both tire sizes and aligned layouts passed nominal mesh checks. Hex B and M2 seats unchanged. Verify slicing and fit physically.

## V118 • Concave ten-spoke rims

[Print and build notes](../tools118/README.md) · [Checks](../tools118/results.txt)

Replace four rims only. Keep the V116 shell, V113 chassis, V95 axles, V102 compound and V106 rear gear. Ten spokes curve into a bowl 3.36 mm below the center boss. Both tire sizes and aligned layouts passed nominal mesh checks. Hex B and M2 seats unchanged. Verify slicing and fit physically.

## V117 • Domed ten-spoke rims

[Print and build notes](../tools117/README.md) · [Checks](../tools117/results.txt)

Replace four rims only. Keep the V116 shell, V113 chassis, V95 axles, V102 compound and V106 rear gear. Ten radial spokes follow a convex face over a continuous web. Relief is 1.45 mm. Both tire sizes and aligned layouts passed nominal mesh checks. Hex B and M2 seats unchanged. Verify slicing and fit physically.

## V115 • Straight shell posts and deep-dish wheels

[Print notes](../tools115/README.md) · [Checks and hashes](../tools115/results.txt)

Use the V115 shell and four common V115 rims with the V113 chassis, battery box and hatch. V114 remains a bearing study. The middle mounting posts extend to the roof. The rear taper reduces the local 32° projected area from 914 to 482 mm². Modeled body plastic rises about 0.9% before support. The new dish has seven curved slots, a raised center post and the same M2×6 recess, 1.70 mm screw web, hex socket and tire keys. Static mesh and fit checks passed. Confirm slicing, support extraction, screw retention and load capacity with real parts.

## H2D dual-material option

Keep the Hex B rim and its six keys. For simultaneous printing use the shared tire boundary without snap preload. Preserve the standard snap files for separate prints. [Print instructions](../print/h2d/PRINT.md) · [Build](../cad/h2d/README.md)

## Hex B production update

Use the same screw-retained wheels on both axles. Retain six keys and vents. 2.30 clearance through the 1.70 web, 4.30 across flats, 12 deep. Keep rear tires. [Assembly](../print/hex-b/PRINT.md) · [CAD and checks](../cad/hex-b/README.md)

---

**Previous configurations follow for reference.**

## V30 history

Same four V29 rims with 19.5 flange, 18.1 barrel, six keys and 16 width. Pair the rear with V29 tires at Y ±39, Z15.125.

[Generation and validation](../cad/profile30/README.md)

## V29 history

Four identical PETG rims with 19.50 flange OD, 18.10 barrel OD, width 16, six torque keys, seven vents and a V23 cross. Fit only the matching V29 TPU tire.

[Generator and tests](../cad/flat29/README.md)

## V28 history

Print four copies of the existing V23 rear rim, two per axle. Keep the 24.30 flange, 22.60 barrel, 16 width and common cross socket.

[V28 CAD and tests](../cad/flush28/README.md)

## Earlier design and retained details

Print two PETG rims. V23 uses matched23/generate.py to apply the common keyed socket. Flange OD 24.30, barrel OD 22.60, width 16. Preserve six keys and seven face vents. Slide each rim directly onto the shaft without separate stops. Flat inboard face on the bed.

## Acceptance checks

Verify the existing rear tire snaps over both lips and runs concentrically. Compare geometry beyond radius 3.05 to the saved rear STEP.

## CAD source

[custom-wheels/build_wheels.py](../cad/custom-wheels/build_wheels.py) · [Component index](README.md)
