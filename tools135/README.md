# V135 • Rear quarter return

Replace the shell only. Use one continuous fold. It runs up the outer edge behind the vent slots, bends above the front leg of the wheel opening and arcs back toward the lamps. The return leans 0.055 mm rearward per millimeter of height. The maximum lateral offset is 0.59 mm. The tail surface is locally relaxed and subdivided before the fold is added. Its falloff ends ahead of the lamp hardware. The XZ mirror includes triangle connectivity as well as coordinates.

## Reproduction

Start at 154eb04ba13b409db28dba0982a622ae8d1b126a. Run python tools135/apply.py with out/V134-shell.stl to restore V135 exactly using NumPy. To edit the profile, use the same uncreased V133 mesh as the V134 generator. This replaces the two V134 folds together. Run python tools135/body.py then python tools135/check.py with out/V133-shell.stl, out/V134-shell.stl, out/V124-chassis.stl and the V134 dependencies. The check mirrors the changed triangles, preserves all unchanged V134 records and generates the patch. Update the digest in apply.py for design changes.

Run python tools135/locks.py to inspect the protected regions, blender -b -P tools135/model.py for Blender export and the intersection test, then bash tools135/preview.sh for comparison and opposite-side renders. Use the V134 print orientation. Inspect the lower edge and the inherited underside intersection near (80.67, −23.92, 2.34) in layer preview. Physical fit and finish untested.
