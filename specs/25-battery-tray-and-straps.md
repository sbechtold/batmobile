# 25 · Battery tray and straps

## V174 • Flat underside repair and M2 seat verification

[Build notes](../tools174/README.md) · [Checks and hashes](../tools174/results.txt)

Use V174 with the unchanged V160 chassis. Two mirrored Z0 patches were retriangulated within their existing boundaries. All non-bed triangle records match V173. Blender detected zero nonadjacent intersections. All six shell and two battery hatch insert pockets have Ø3.26 mm seats 3.45 mm deep with Ø2.39 mm tip relief to 5.68 mm total. Leave direct-thread pilots and clearance holes at their specified sizes. Chassis and padded wheel checks passed. Physical shell insert fit pending. Exterior changes require an explicit user request.

## V124 • Continuous battery hatch insert supports

[Chassis and print notes](../tools124/README.md) · [Checks](../tools124/results.txt)

Replace only the chassis. Keep the V123 hatch and V113 box. Filled four 7.5 mm gaps between insert bosses and posts and restored the Ø1.64 mm post pilots through the rail. Single solid, shell clearance at additions, wire routes, box, battery travel, hatch removal and fastener checks passed. Verify bridges, fit and screw grip on the print.

## V123 • Wider battery hatch tabs

[Print and build notes](../tools123/README.md) · [Checks](../tools123/results.txt)

Replace the chassis and hatch together. Keep the V113 battery box and V122 tires. The new tabs leave 2 mm beyond each M2 screw recess. Static clearance, battery withdrawal, tool access, wiring and mesh checks passed. Test printed bridges, insert fit and durability physically.

## V113 • Enclosed battery box

[Build and wiring](../tools113/README.md) · [Checks](../tools113/results.txt)

Print the V113 box, chassis and hatch together. The connected battery length is 51 mm including its plug, correcting V112's 57 mm assumption. Pocket 52 × 27 × 17.6 with one 4.8 mm wire slot. Box post Y ±18.90 and hatch insert Y ±17.85. Keep V109 shell, V112 switch location and existing drive. Static checks passed with 1.6 mm leads and a 7.11 mm box to motor gap. Verify print and lead fit physically.

## V112 • Battery and motor lead clearance

[Build and wiring](../tools112/README.md) · [Checks](../tools112/results.txt)

Print the V112 chassis, hatch and open-ended bucket. Battery moves from X −28.50 to −31.80 and switch and riser from −61 to −63.10. Snap-to-can gap increases from 3.26 to 6.56 mm. Keep V109 body and V106 drive unchanged. Static checks passed with modeled 1.6 mm leads. Verify real terminals, switch riser clearance and flexible service loop before powering.

## V111 • Exposed battery bucket ears

[Build and install](../tools111/README.md) · [Checks](../tools111/results.txt)

Reprint just the bucket. Four 3 mm tabs replace the 8 mm deep counterbores at the original M2×6 locations. Keep the V109 chassis and shell and V107 hatch. All four vertical tool paths passed with an 8 mm shaft with the battery removed and a 7.4 mm shaft with a centered pack. Support the ears during printing. Verify actual driver fit, wiring and strength on the bench.

## V110 • One-piece battery bucket

[Build and install](../tools110/README.md) · [Checks](../tools110/results.txt)

Replace both upper straps with one bucket on the same four posts. Each motor-side wire opening is 7.6 mm wide. Retain the four M2×6 fasteners, V109 chassis and shell, two-screw V107 hatch and V106 drive. Battery travel, hardware and static envelope checks passed. Verify physical wire routing, slicing and fit before power. Build after tools109.

## V107 • Underside battery access prototype

[Build, fit and service guide](../tools107/README.md) · [Digital checks](../tools107/results.txt)

Reprint shell, chassis and flush two-screw hatch together. Six shell screws replace four. New insert seats at X21 Y±21 and hatch inserts at X−27.24 Y±16.8. Battery center moves from −27.24 to −28.5. Existing ceiling straps remain fixed. Two cable channels and a local 56 mm cavity replace the 42.7 mm battery bay width. Same exterior, 5 mm chassis clearance and V106 drive. Modeled swap path passed with a 6 mm connector. Verify real leads, pack fit and strength on the bench before use. Run the tools107 build sequence separately from the V106 baseline.

## V98 • Sloped hood cavity and paired motor straps

Battery and both battery straps retained. Nearest strap clearance 0.75 mm. [Printing](../cad/cavity98/PRINT.md) · [Checks](../cad/cavity98/CLEARANCE.md) · [Evidence](../evidence/v98-cavity.txt)

## V97 • 5 mm ride height

Battery rests at Z8.5, strap seats Z17. [Printing](../cad/ride97/PRINT.md) · [Clearances](../cad/ride97/CLEARANCE.md) · [Evidence](../evidence/v97-ride.txt)

## V95 rear drive

Body 51 × 26 × 17 centered X −27.24. Strap centers −43.24 and −11.24. Verify terminals. [Assembly](../cad/rwd95/PRINT.md) · [Checks](../cad/rwd95/CLEARANCE.md)

Earlier configurations follow for reference.

## Direct M2 chassis update

The [revised plate](../cad/direct-m2/build.py) uses eight blind 1.65 mm diameter pilots, 4.6 mm deep, at the existing motor and battery centers. Use M2×6 through 3 mm feet for 3 mm engagement. Check printed grip by hand. The body screw counterbores and shell inserts remain unchanged.

## Design and interfaces

9 V battery measured 51 × 26 × 17. Two 8 wide bridge straps at X6 and 38 with feet at Y ±17.1 and Z15. Body side allowance 0.4 and top allowance 0.35. Four full-height 8 diameter mounting columns. V22 clearance model covers X −5 to 49, width 27, Z6.5 to 24.5.

## Acceptance checks

Check the snap connector and wire bend separately. Install both straps, confirm no movement and route wires clear of gears and screw seats. Verify direct screw grip without stripping the plastic.

## CAD source

[rev6/revise.py](../cad/rev6/revise.py) · [Component index](README.md)
