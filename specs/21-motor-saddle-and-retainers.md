# 21 · Motor saddle and retainers

## V98 • Sloped hood cavity and paired motor straps

Print two identical motor-screw-down-strap parts at X9.76 and X33.76, each with two M2×6. Omit both side clips. Closest shell gaps 0.61 and 0.75 mm. [Printing](../cad/cavity98/PRINT.md) · [Checks](../cad/cavity98/CLEARANCE.md) · [Evidence](../evidence/v98-cavity.txt)

## V97 • 5 mm ride height

Mount feet stay at Z22.625. Shortened supports retain the direct screw pilots. [Printing](../cad/ride97/PRINT.md) · [Clearances](../cad/ride97/CLEARANCE.md) · [Evidence](../evidence/v97-ride.txt)

## V95 rear drive

Bridge X9.76 and opposing retainers X33.76, direct pilots at Y −20 and 14. [Assembly](../cad/rwd95/PRINT.md) · [Checks](../cad/rwd95/CLEARANCE.md)

Earlier configurations follow for reference.

## Direct M2 chassis update

The [revised plate](../cad/direct-m2/build.py) uses eight blind 1.65 mm diameter pilots, 4.6 mm deep, at the existing motor and battery centers. Use M2×6 through 3 mm feet for 3 mm engagement. Check printed grip by hand. The body screw counterbores and shell inserts remain unchanged.

## V30 current design

Raise the legacy saddle and clips 3 above V14. Reuse both side clips and bridge. Verify strap screw engagement.

[Generation and validation](../cad/profile30/README.md)

## V28 history

Raise motor saddle and retainers 5.125 on solid feet. Seat Z22.625. Preserve X/Y mounting centers.

[Current CAD and tests](../cad/flush28/README.md)

## Earlier design and retained details

Use a pair of opposed side retainers at X −39 and one full strap at X −15. Mount centers Y −14 and 20, seat Z17.5. Saddle radius 12.3, strap width 8. V7 and cleanup passes extend 8 diameter columns down to the chassis. Insert pilots 3.2 by 3.25 with tip relief.

## Acceptance checks

Rotate the second side clip 180 degrees in plan. Check that both feet seat, can stays aligned and front clips clear the shell. Confirm direct M2 engagement before tightening.

## CAD source

[rev6/revise.py](../cad/rev6/revise.py) · [Component index](README.md)
