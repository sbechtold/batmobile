# 18 · Rear tire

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

## H2D dual-material option

Keep the Hex B rim and its six keys. For simultaneous printing use the shared tire boundary without snap preload. Preserve the standard snap files for separate prints. [Print instructions](../print/h2d/PRINT.md) · [Build](../cad/h2d/README.md)

## V30 current design

Two V29 TPU tires, 30.25 OD by 16 wide, rear only. Both ends use the same rim.

[Generation and validation](../cad/profile30/README.md)

## V29 history

Four TPU tires, OD 30.25 and width 16. Radius difference from flange to tread 5.375. Barrel seat ID 17.90, six pockets and flexible end beads. Test one pair for snap force and retention before completing the set.

[Generator and tests](../cad/flat29/README.md)

## V28 history

Four copies of the original rear tire at OD 30.25 and width 16. Centers at Y ±34 in front and ±39 at rear.

[V28 CAD and tests](../cad/flush28/README.md)

## Earlier design and retained details

Two TPU tires, OD 30.25, width 16. Use the rear-specific key recesses and snap beads. Tire radius 15.125 sets rear axle height. The V23 hub change leaves the V22 tire unchanged.

## Acceptance checks

Check seating on both flanges, full rotation at Y ±39 and no sidewall rub during shell installation.

## CAD source

[custom-wheels/build_wheels.py](../cad/custom-wheels/build_wheels.py) · [Component index](README.md)
