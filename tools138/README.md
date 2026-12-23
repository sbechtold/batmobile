# V138 • Rear quarter louvers

Shell study based on V137 at ab7f84de3a8519aba784e4a1dd47eef2a57b44d1. In [Mecum exterior view 1](https://www.mecum.com/lots/1144589/1989-batmobile/) the six openings share a common outboard edge, with shorter center slots alongside the intake. V137 had five uneven depressions. The new slots have rolled edges, 2.87 mm pitch, 2.10 mm nominal mouth height, 0.77 mm face webs and a 2.46 mm blind depth. Dimensions and the closed backs are modeling choices. The photos establish proportions only.

Only the vent faces change. The largest Z of a changed vertex is 18.119 mm, below the first vertex changed in the V137 shoulder work. The reflected patch is identical across Y0. See [results](results.txt) for bounds, sampled backing along the cutting direction, mesh, chassis and wheel checks. Inspect the thin webs, overhangs and inherited underside intersection around (80.67, −23.92, 2.34) in layer preview. No physical test yet.

## Rebuild

Run python tools138/apply.py from the root with out/V137-shell.stl for a byte-exact NumPy rebuild. For an editable rebuild with trimesh and manifold3d, run python tools138/body.py then python tools138/check.py with the same input and out/V124-chassis.stl. The checker mirrors the new positive-Y patch and restores every other original triangle record. Refresh the pinned digest for any future changes.

Run python tools138/profile.py 138 for VTK sections, blender -b -P tools138/model.py for Blender export and intersection checks, then bash tools138/preview.sh for the Blender and ImageMagick comparisons.
