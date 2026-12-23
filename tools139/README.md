# V139 • Quarter panel and wheel opening

Replace only the V138 shell. The outer skin now follows one width spline along X. The angled vent face meets that surface with a small radius. A new surface extends the outer portion of each wheel well to the same contour, using a narrow rounded edge. The nominal opening radius at the outer extension is 16.565 mm horizontally and 16.785 mm vertically. These are design dimensions for the model.

The [VTK sections](sections.txt) show the outermost Y sampled every millimeter from X36 to X91 and every 0.1 mm in height. The 0.278 mm reversal behind the grille is gone. Width rises to a single maximum at X67 then decreases. Tests on the straight sides of the arch from Z3 to Z11 show zero measurable lateral section drift in X at all eight Y stations. The original reached 0.889 mm. These are mesh measurements. No physical print has been tested.

The [checks](results.txt) verify exact XZ reflection of the changed faces, the vent exclusion zone and the chassis and tire clearances. The fins and trunk are outside the patch. Inspect the bottom of the arches and the inherited underside intersection near (80.67, −23.92, 2.34) in layer preview.

## Rebuild

Start with out/V138-shell.stl from 011d11b4c515b8d43d347f5a700dfedffadc4dc0. Run python tools139/apply.py from the repository root for a byte-exact NumPy rebuild. For a design change use python tools139/body.py then python tools139/check.py with trimesh, scipy, manifold3d and out/V124-chassis.stl. The second step mirrors the revised surface, restores all other records and outputs patch parts. Update the output digest in apply.py after any revision.

Run python tools139/locks.py and python tools139/profile.py 138 then repeat profile.py with 139. Run blender -b -P tools139/model.py for the editable mesh and intersection test. Run bash tools139/preview.sh with Blender and ImageMagick for both comparison images.
