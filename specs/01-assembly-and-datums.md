# 01 · Assembly and datums

## V98 • Sloped hood cavity and paired motor straps

Retain V97 datums, wheel sizes and ride height. Two identical full bridges. [Printing](../cad/cavity98/PRINT.md) · [Checks](../cad/cavity98/CLEARANCE.md) · [Evidence](../evidence/v98-cavity.txt)

## V97 • 5 mm ride height

Road Z5 underside, wheelbase 139. Axles remain at Z13 and Z15.125. [Printing](../cad/ride97/PRINT.md) · [Clearances](../cad/ride97/CLEARANCE.md) · [Evidence](../evidence/v97-ride.txt)

## V96 switch retrofit for V95

Print one [2.4 mm riser](../cad/switch96/build.py) flat in PETG at 100%. Place between the V95 deck and switch, centered X −61 Y0, holes along Y. Use two M2 screws with under-head length equal to flange thickness plus 2.4 plus about 2.5 mm deck engagement. Verify no protrusion, both detents and access from below. Nominal actuator clearance 3.4 mm, flush floor still 3 mm. [Static fit checks](../evidence/v96-switch.txt) passed. Confirm actual switch and screw dimensions before use. This standalone addition supersedes the V95 switch height and screw-length instructions only.

## V95 rear drive

Rear drive. Front −72.12 at Z13, rear 66.88 at Z15.125, underside Z3. [Assembly](../cad/rwd95/PRINT.md) · [Checks](../cad/rwd95/CLEARANCE.md)

Earlier configurations follow for reference.

## V39 exterior study

Review envelope only. Overall length about 226 mm including the fin tips. Wheelbase 139 mm. Stock drive supports interfere with the new throat. Defer chassis and drivetrain until approval.

## V37 exterior study

Retain V36 production parts. The study omits motor and bridge recesses. Do not use as a replacement shell.

## V36 current design

Fit the V36 body over the unchanged V30 plate and staggered tires. Preserve the four mounting seats and 139 mm wheelbase.

[Generation and checks](../cad/wing36/README.md)

## V35 history

Use the V35 shell on the original V30 chassis and existing staggered wheels.

[Generation and checks](../cad/wing35/README.md)

## V34 history

Use the V34 shell with unchanged V30 chassis, running gear and attachment datums.

[Generation and checks](../cad/shape34/README.md)

## V33 history

Build the independent V33 body. Retain V30 running gear, 139 mm wheelbase and 3 mm road clearance.

[Generation and checks](../cad/reset33/README.md)

## V32 history

Use V32 over the unchanged flush V30 chassis. Keep 139 mm wheelbase and 26 / 30.25 mm tires.

[Generation and checks](../cad/fair32/README.md)

## V31 history

V31 shell on the V30 front-drive hardware. Approximate extents 234.4 × 96.0 × 51.6. Retain wheelbase and track.

[Geometry and checks](../cad/form31/README.md)

## V30 history

Keep 139 wheelbase, X −72.12 and +66.88, tracks 68 and 78. Axle centers Z13 and Z15.125. Match 26 front and 30.25 rear tire ODs. Both undersides remain at Z3.

[Generation and validation](../cad/profile30/README.md)

## V29 history

Keep the V28 tracks, road clearance and axle heights. V29 shell and V28 plate contact the same Z3 plane. All four V29 wheel assemblies are 30.25 OD by 16 wide.

[Generator and tests](../cad/flat29/README.md)

## V28 history

Road Z0. Both axle centers Z15.125 at X −72.12 and 66.88. Wheelbase 139, front track 68 and rear track 78. Both underside faces Z3, ledge Z6.5. X points rearward.

[V28 CAD and tests](../cad/flush28/README.md)

## Acceptance checks

Verify the assembled fit using the earlier [instructions](../cad/flat29/PRINT.md).

## CAD source

[rev4/mechanical.py](../cad/rev4/mechanical.py) · [Component index](README.md)
