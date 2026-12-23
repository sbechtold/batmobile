# V141 • Quarter curvature

Shell study only. V140 displaced the quarter on both sides of the crease and left a raised strip leading into the tail. V141 uses V139 as the panel reference and retains V140's longitudinal crease layout. The upper and lower surfaces follow separate cubic sections that share an edge. The change tapers to zero before the lamp housing. The rear wheel openings, louvers, fins and trunk stay fixed.

[Section samples](sections.txt) compare the two shells to V139 every 0.5 mm from X42 through X93.5 at offsets of ±1, ±2 and ±3 in Y minus Z. RMS lateral deviation fell from 0.206 to 0.047 mm above the crease, 0.189 to 0.063 mm below it and 0.201 to 0.031 mm near the tail. These samples exclude the ridge itself. The separate angle check measures the turn between chords at offsets of ±0.65 across the line at 205 stations. The crease peak is 0.48 mm lower. The reported design error uses V141 as the target for both models.

[Results](results.txt) cover patch bounds, reflection, chassis fit, tire clearance and mesh checks. Inspect the existing underside intersection near (80.67, −23.92, 2.34) in the slicer. Physical finish and fit remain untested.

## Rebuild

Start at b8dad69b844976ed042aaf2a37acd7faf60b91c2. Run python tools141/apply.py with out/V140-shell.stl for the exact NumPy rebuild. For edits, supply out/V139-shell.stl as the geometry reference, out/V140-shell.stl as the patch base and out/V124-chassis.stl for fit. Run python tools141/body.py and then python tools141/check.py with trimesh, scipy and manifold3d. The latter mirrors the revised patch and restores all other base triangles. Refresh the pinned output hash after a design change.

Run python tools141/locks.py, python tools141/profile.py 140, python tools141/profile.py 141 and python tools141/deviation.py with VTK. Run blender -b -P tools141/model.py and bash tools141/preview.sh for the Blender mesh, intersection checks and ImageMagick comparisons.
