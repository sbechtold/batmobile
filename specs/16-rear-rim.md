# 16 · Rear rim

## V30 current design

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
