# V140 • Rear quarter crease

Shell only. The crease follows a single spline above each rear wheel and turns down toward the rear lamps. The mesh is divided along that path to give the adjoining surfaces a shared edge. The angle eases toward the tail. The V139 wheel openings, six side vents, fins and trunk remain fixed.

The [sections](sections.txt) sample 205 transverse cuts from X42 through X93. They compare both versions along the new path in Y minus Z coordinates. The turn measures the angle between two chords spanning 0.65 mm in that coordinate on each side. This tests definition at the intended line, not the sharpest feature anywhere on the panel. The rear span from X85 through X93 retains at least 33 degrees of turn. The RMS second difference in height over the sampled line fell from 0.00714 to 0.00279 mm. These are mesh checks. Print finish is untested.

[Results](results.txt) include the changed surface bounds, exact XZ reflection, chassis fit and padded wheel sweeps. Inspect the inherited underside intersection near (80.67, −23.92, 2.34) in layer preview.

## Rebuild

Start at f453021a7d45fc3b53c37954a4ec80fe851a9f10 with out/V139-shell.stl. Run python tools140/apply.py for a byte-exact NumPy rebuild. For changes run python tools140/body.py then python tools140/check.py with trimesh, scipy, manifold3d and out/V124-chassis.stl. The checker mirrors the positive-Y edit, restores all other V139 triangle records and writes patch parts. Refresh the digest in apply.py after further design changes.

Run python tools140/locks.py for patch bounds. Run python tools140/profile.py 139 and repeat for 140 with VTK. Use blender -b -P tools140/model.py for export and intersection checks. Run bash tools140/preview.sh for Blender and ImageMagick comparisons.
