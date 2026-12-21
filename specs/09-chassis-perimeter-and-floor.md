# 09 · Chassis perimeter and floor

## V33 current design

Keep the V30 plate, with a 0.28 mm radial allowance in the V33 pocket. Both lower surfaces share the 3 mm datum.

[Generation and checks](../cad/reset33/README.md)

## V30 history

The plate occupies Z3 through Z6.5. Keep nominal 0.25 lateral clearance, inset the joint beneath the shell, and lower only the front drive plinths by 2.125 from V28.

[Generation and validation](../cad/profile30/README.md)

## V29 history

Retain the V28 plate unchanged. The V29 shell surrounds the plate with the same 0.25 lateral allowance. Both undersides are coplanar.

[Generator and tests](../cad/flat29/README.md)

## V28 history

Separate 3.5 floor Z3 to 6.5. Recess around the plate with 0.25 lateral gap per edge. The shell carries a stepped seating ledge, locally relieved for equipment. The V14 upper features remain, with the front drive raised on plinths. The old external beveled floor is superseded.

[V28 CAD and tests](../cad/flush28/README.md)

## Acceptance checks

Verify the assembled fit using the earlier [instructions](../cad/flat29/PRINT.md).

## CAD source

[rev7/nose-v12/fix_nose.py](../cad/rev7/nose-v12/fix_nose.py) · [Component index](README.md)
