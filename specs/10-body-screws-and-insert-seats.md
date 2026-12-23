# 10 · Body screws and insert seats

## V174 • Flat underside repair and M2 seat verification

[Build notes](../tools174/README.md) · [Checks and hashes](../tools174/results.txt)

Use V174 with the unchanged V160 chassis. Two mirrored Z0 patches were retriangulated within their existing boundaries. All non-bed triangle records match V173. Blender detected zero nonadjacent intersections. All six shell and two battery hatch insert pockets have Ø3.26 mm seats 3.45 mm deep with Ø2.39 mm tip relief to 5.68 mm total. Leave direct-thread pilots and clearance holes at their specified sizes. Chassis and padded wheel checks passed. Physical shell insert fit pending. Exterior changes require an explicit user request.

## V115 • Straight shell posts and deep-dish wheels

[Print notes](../tools115/README.md) · [Checks and hashes](../tools115/results.txt)

Use the V115 shell and four common V115 rims with the V113 chassis, battery box and hatch. V114 remains a bearing study. The middle mounting posts extend to the roof. The rear taper reduces the local 32° projected area from 914 to 482 mm². Modeled body plastic rises about 0.9% before support. The new dish has seven curved slots, a raised center post and the same M2×6 recess, 1.70 mm screw web, hex socket and tire keys. Static mesh and fit checks passed. Confirm slicing, support extraction, screw retention and load capacity with real parts.

## V109 • Wider removable floor

[Build and print guide](../tools109/README.md) · [Checks](../tools109/results.txt)

Reprint the V109 shell and chassis as a pair. Central floor extends to 67.31 mm from 50 mm at the battery shoulder to improve support access. Keep the V107 hatch, six insert positions and running gear. Both wheel wells unchanged from V108. Static fit and mesh checks passed. Slice, check support access and dry-fit before installing inserts. Run the tools109 sequence after tools108.

## V108 • Lightweight shell trial

[H2D setup and build instructions](../tools108/README.md) · [Checks](../tools108/results.txt)

Reprint only the shell. Sloped underside cuts reduce solid volume from 282.81 to 242.62 cm³. V107 chassis, hatch and six insert seats retained. Closed single mesh, mirror and static fit checks passed. Estimated model filament reduction of 4.6% at three walls and 12% infill, or 11.7% with V108 at 8% instead. Slice, inspect supports and test physical strength before use. The complete build is generated with tools108/package.py after the V107 build.

## V107 • Underside battery access prototype

[Build, fit and service guide](../tools107/README.md) · [Digital checks](../tools107/results.txt)

Reprint shell, chassis and flush two-screw hatch together. Six shell screws replace four. New insert seats at X21 Y±21 and hatch inserts at X−27.24 Y±16.8. Battery center moves from −27.24 to −28.5. Existing ceiling straps remain fixed. Two cable channels and a local 56 mm cavity replace the 42.7 mm battery bay width. Same exterior, 5 mm chassis clearance and V106 drive. Modeled swap path passed with a 6 mm connector. Verify real leads, pack fit and strength on the bench before use. Run the tools107 build sequence separately from the V106 baseline.

## V98 • Sloped hood cavity and paired motor straps

All four V97 shell inserts and body seats remain at the same positions. [Printing](../cad/cavity98/PRINT.md) · [Checks](../cad/cavity98/CLEARANCE.md) · [Evidence](../evidence/v98-cavity.txt)

## V97 • 5 mm ride height

All four seats Z8.5. Screw heads Z5.1 and tip relief 1.08. [Printing](../cad/ride97/PRINT.md) · [Clearances](../cad/ride97/CLEARANCE.md) · [Evidence](../evidence/v97-ride.txt)

## V95 rear drive

Four M2×6 at X −95 and 91, Y ±23. Ø3.26 × 3.45 shell pilots, Ø2.39 relief to depth 5.68. [Assembly](../cad/rwd95/PRINT.md) · [Checks](../cad/rwd95/CLEARANCE.md)

Earlier configurations follow for reference.

## V33 current design

Keep M2×6 screw positions at X −95 and 91, Y ±23. The V30 plate retains 2.3 mm clearance and 4.3 × 2.1 counterbores. Mesh target for insert pilots is 3.26 mm diameter by 3.45 mm with a 2.39 mm relief beyond. Confirm actual insert fit.

[Generation and checks](../cad/reset33/README.md)

## V30 history

Retain four M2×6 seats at X −95 and 91, Y ±23. Nominal 3.2 insert pilots, 2.3 clearance, 4.3 × 2.1 recess. Check the printed holes against actual inserts.

[Generation and validation](../cad/profile30/README.md)

## V28 history

Use unchanged X/Y centers and M2×6 counterbores. All seats Z6.5. The 4.6 projection leaves 0.75 tip clearance. Check the actual insert before installation.

[Current CAD and tests](../cad/flush28/README.md)

## Earlier design and retained details

Four M2×6 screws run upward from the chassis into shell inserts at X −95 and +91, each at Y ±23. Head 4 × 2, recess diameter 4.3 depth 2.1, through hole 2.3. Nominal shell boss OD 7.6, pilot 3.2 deep 3.25, tip clearance 2.3 diameter to 5.35 depth. Assumes 3 long inserts.

## Acceptance checks

Nominal floor remaining under head seat is 1.4, leaving 4.6 screw projection before any seating gap. Confirm actual insert spec, thread engagement and screw tip relief. Check heads sit flush and the shell lifts off after removal.

## CAD source

[rev4/voxel_shell.py](../cad/rev4/voxel_shell.py) · [Component index](README.md)
