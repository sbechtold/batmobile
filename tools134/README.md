# V134 • Rear quarter body lines

Change the shell only. The [Mecum exterior photos 2 and 3](https://www.mecum.com/lots/1144589/1989-batmobile/) show a short break above the vents and a second, longer arc above the wheel. This is a visual interpretation of the reflections. No measured scan is available. The short line fades into the forward haunch and the long line rolls back down below the fixed fin. The lines are changes of surface angle within the shell. There are no cut seams or separate trim pieces.

Starting with V133, split the triangles along the two curves and taper the displacement on either side. The nominal maximum displacement in the Y and Z directions on the long arc is 0.60 mm each. The short fold uses 0.319 mm laterally and 0.131 mm vertically. Keep the opening, grille slots, fins, trunk and tail fixed. Mirror the revised triangles across the XZ plane with reversed winding. Check the output against both the original and its own reflection.

## Reproduction

Use 0e7e144288179442df398aa11dad46b26ddad6c0 with out/V133-shell.stl. Run python tools134/apply.py at the repository root to restore the exact release with NumPy. To revise, run python tools134/body.py then python tools134/check.py with the V133 dependencies and out/V124-chassis.stl. The check performs the final mirror and writes the patch. Update the release digest in apply.py for design changes. Run python tools134/locks.py to check the edit limits, blender -b -P tools134/model.py for Blender export and the intersection test, then bash tools134/preview.sh for the comparison and opposite-side renders.

The existing print orientation and hardware carry forward. The V133 underside intersection near (80.67, −23.92, 2.34) remains. Inspect the slicer preview there and check how well the chosen layer height resolves the two folds. Physical fit and finish untested.
