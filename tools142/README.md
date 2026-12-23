# V142 • Single rear quarter crease

Shell only. V141 had a secondary fold just above the main line. V142 keeps the vertices of the main line and fits curved sections on either side with the slope changing progressively. A cubic upper profile and a quadratic lower profile meet at the existing edge. No vertex on the wheel mouth, vents, fin, deck or lamp assembly moves. The changed vertices span X51.13 to X87.85 on both sides.

[Section measurements](sections.txt) use 41 cuts from X62 through X82. At each cut, sample the shell every 0.5 mm in the diagonal Y minus Z coordinate from −3.5 to 0 above the line and 0 to 3.5 below it. Sum the changes in chord angle that turn back against the intended curve within each half. The average reversal on the upper side fell from 19.79° to 0.26° and the lower side from 3.15° to 0.02°. The main break is measured separately at 205 stations. Small mesh variations remain. These checks do not predict printed surface finish.

[Checks and hashes](results.txt) include the changed vertex bounds, edge exclusion, exact patch symmetry, chassis fit and padded wheel sweeps. Inspect the inherited underside intersection near (80.67, −23.92, 2.34) in layer preview. No physical print tested.

## Rebuild

Start at 3d6a7c9f193dfaa05a59250c9b8895741f03e7e5 with out/V141-shell.stl. Run python tools142/apply.py for a byte-exact NumPy rebuild. To edit, use python tools142/body.py then python tools142/check.py with scipy, trimesh, manifold3d and out/V124-chassis.stl. The checker mirrors the local patch and restores all unrelated V141 triangles. Refresh the pinned output digest in apply.py after a new design change.

Run python tools142/locks.py and python tools142/profile.py 141 then repeat profile.py with 142 using VTK. Run blender -b -P tools142/model.py for export and intersection checks. Use bash tools142/preview.sh for the Blender and ImageMagick comparisons.
