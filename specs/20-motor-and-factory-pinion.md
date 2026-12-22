# 20 · Motor and factory pinion

## V99 • Matched bevel repair trial

Following a stripped V98 small bevel, replace both gears together with 7T compound bevel and 14T axle gear. Retain the 11T motor spur, 86 mm axle, hex B, headless M2×3 locator and snap cover. Journals Ø3.76, radial gap 0.17. Ten input turns give five axle turns. Nominal gear sweeps, assembly and sampled mesh passed. Physical loaded tests pending. [Print and test](../cad/drive99/README.md) · [Checks](../evidence/v99-drive.txt)

## V98 • Sloped hood cavity and paired motor straps

Same motor axis. Minimum modeled can gap to shell 0.64 mm. Confirm terminals clear both full bridges. [Printing](../cad/cavity98/PRINT.md) · [Checks](../cad/cavity98/CLEARANCE.md) · [Evidence](../evidence/v98-cavity.txt)

## V97 • 5 mm ride height

Motor stays at road Z24.125, nominal bridge gap to shell 2.62. [Printing](../cad/ride97/PRINT.md) · [Clearances](../cad/ride97/CLEARANCE.md) · [Evidence](../evidence/v97-ride.txt)

## V95 rear drive

Motor points aft along +X at Y −3 Z24.125. Verify actual factory pinion. [Assembly](../cad/rwd95/PRINT.md) · [Checks](../cad/rwd95/CLEARANCE.md)

Earlier configurations follow for reference.

## Current compound mount

Fit the motor after both hooks engage. At nominal centers the pinion clears the caps by 0.55 mm and the flange by 0.60 mm. Check both with the motor secured. [Rebuild and checks](../cad/snap/README.md) · [Test first](../print/snap/SNAP.md)

## V30 datum

Use the original 24 × 33.5 can with attached pinion on axis Y3 Z22, 2.125 lower than V28.

[Generation and validation](../cad/profile30/README.md)

## V28 history

Lift the entire motor and original pinion by 5.125 to Y3 Z24.125. Keep X positions and the original flange.

[Current CAD and tests](../cad/flush28/README.md)

## Earlier design and retained details

Keep the installed 12-tooth spur pinion. Motor can diameter 24, length 33.5. Front face X −45, axis Y3 Z19. Pinion OD 14.5, width 6, near tooth face 9.5 from motor face, center X −57.5. Flange OD 14.25, first plastic at 2.5. Model assumes hub diameter 7 and flange thickness up to 2.

## Acceptance checks

Measure actual flange thickness, motor voltage rating and terminal clearance before powering. Rotate by hand to verify the flange clears the cover. A 9 V battery alone does not establish motor rating.

## CAD source

[rev5/build_drive.py](../cad/rev5/build_drive.py) · [Component index](README.md)
