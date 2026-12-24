# 12 · Front axle

## V175 • Narrow wheels for the V174 car

[Wheel kit](../tools175/Batmobile-V175-Wheels.zip) · [H2D full set](../tools175/V175-H2D-Wheels.3mf) · [Assembly and tests](../tools175/README.md)

Replace components 15–18 together for 2 mm more inboard clearance per wheel. Use 14 mm PETG rims and 14.72 mm TPU tires, 26 mm front and 30.25 mm rear. Existing V95 axles seat 10 mm into the 4.30 mm hex sockets with the same M2×6 screws. Outer faces, screw seats, chassis and V174 shell stay fixed. The V174 complete kit below contains the previous wider wheels.

Closed mesh and axle checks passed. Dual-material overlaps were below 0.001 mm³ per job. Sampled nominal inner gaps are about 2.88 mm front and 2.89 mm rear. These estimates assume seated wheels and rigid parts. Test screw retention, rotation and loaded drag physically.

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

## V95 rear drive

Passive B shaft length 76 without locator pocket. [Assembly](../cad/rwd95/PRINT.md) · [Checks](../cad/rwd95/CLEARANCE.md)

Earlier configurations follow for reference.

## Split bearing production update

76 long. Round 3.60 journals, 5.60 wide at ±13.2 from center. A 2.25 diameter blind seat 1.10 deep on the upper flat sits 3.84839 toward the hub from center. Fit gear before lowering into the saddles. [Print instructions](../print/split/PRINT.md) · [Rebuild](../cad/split/README.md)

Earlier designs follow for reference.

## Hex B history

76 long, 4.00 across flats, track 68, Z13. Two 9.75 outer spacers. Center before tightening the hub. [Assembly](../print/hex-b/PRINT.md) · [CAD and checks](../cad/hex-b/README.md)

---

**Previous configurations follow for reference.**

## V30 history

Retain the 82 shaft, track 68 and V23 socket series. Install at Z13, 2.125 below V28.

[Generation and validation](../cad/profile30/README.md)

## V28 history

Use an 82 shaft at 68 track with two 16 wide rear rims. Engagement 15 per side with 1 end recess. Select the V23 cross fit using the 16 mm socket and gear.

[Current CAD and tests](../cad/flush28/README.md)

## Acceptance checks

Verify the assembled fit using the earlier [instructions](../cad/flush28/PRINT.md).

## CAD source

[matched23/generate.py](../cad/matched23/generate.py) · [Component index](README.md)
