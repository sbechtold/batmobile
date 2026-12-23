# 26 · Slide switch and wiring

## V113 • Enclosed battery box

[Build and wiring](../tools113/README.md) · [Checks](../tools113/results.txt)

Print the V113 box, chassis and hatch together. The connected battery length is 51 mm including its plug, correcting V112's 57 mm assumption. Pocket 52 × 27 × 17.6 with one 4.8 mm wire slot. Box post Y ±18.90 and hatch insert Y ±17.85. Keep V109 shell, V112 switch location and existing drive. Static checks passed with 1.6 mm leads and a 7.11 mm box to motor gap. Verify print and lead fit physically.

## V112 • Battery and motor lead clearance

[Build and wiring](../tools112/README.md) · [Checks](../tools112/results.txt)

Print the V112 chassis, hatch and open-ended bucket. Battery moves from X −28.50 to −31.80 and switch and riser from −61 to −63.10. Snap-to-can gap increases from 3.26 to 6.56 mm. Keep V109 body and V106 drive unchanged. Static checks passed with modeled 1.6 mm leads. Verify real terminals, switch riser clearance and flexible service loop before powering.

## V98 • Sloped hood cavity and paired motor straps

Retain V96 riser on V97 chassis, 5.4 mm nominal tip height. Check actual leads under the new slopes. [Printing](../cad/cavity98/PRINT.md) · [Checks](../cad/cavity98/CLEARANCE.md) · [Evidence](../evidence/v98-cavity.txt)

## V97 • 5 mm ride height

Install one V96 riser on Z8.5 deck. Modeled slider tip Z5.4. Confirm actual actuator and fasteners. [Printing](../cad/ride97/PRINT.md) · [Clearances](../cad/ride97/CLEARANCE.md) · [Evidence](../evidence/v97-ride.txt)

## V96 switch retrofit for V95

Print one [2.4 mm riser](../cad/switch96/build.py) flat in PETG at 100%. Place between the V95 deck and switch, centered X −61 Y0, holes along Y. Use two M2 screws with under-head length equal to flange thickness plus 2.4 plus about 2.5 mm deck engagement. Verify no protrusion, both detents and access from below. Nominal actuator clearance 3.4 mm, flush floor still 3 mm. [Static fit checks](../evidence/v96-switch.txt) passed. Confirm actual switch and screw dimensions before use. This standalone addition supersedes the V95 switch height and screw-length instructions only.

## V95 rear drive

Transverse underside slider X −61, pilots Y ±7.5, slot 6.4 × 11.2. Confirm switch and lead routing. [Assembly](../cad/rwd95/PRINT.md) · [Checks](../cad/rwd95/CLEARANCE.md)

Earlier configurations follow for reference.

## Design and interfaces

Bottom access at X80 Y0. Switch plate about 20 × 6 with holes about 15 apart. Slider opening 11.2 × 6.4. Platform top Z6.5, pilots diameter 1.65 at X72.5 and 87.5. Direct-thread M2 into plastic, no inserts. Hardware tabs and actuator travel are provisional.

## Acceptance checks

Check both detents from below, road clearance and screw tip clearance. Keep the existing series switch circuit. Disconnect the battery while assembling. Route leads clear of rotating shafts, gear teeth and shell seam.

## CAD source

[rev7/build.py](../cad/rev7/build.py) · [Component index](README.md)
