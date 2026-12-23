# V171 cap seam placement

Use the exact V170 shell STL and V160 chassis from [results.txt](results.txt) in out/. The shell triangle order is required. The generator checks the source hash.

The rear edge of the cap in the side tracing locates the seam. Estimated rearward offsets from the front land are 2.35 mm at the crown, 1.55 mm at mid-height and 2.15 mm below. The path is mirrored about Y = 0. Nominal width is 0.56 mm corrected for local sweep on the unwrapped surface. Maximum radial depth is 0.275 mm.

Fill the existing groove to the axial position of its two edges. Subdivide only the triangles crossed by the rear groove on the connected outer surface. The inlet and sloping cut retain their original triangles. The reflection test measures the greatest distance from a reflected changed vertex to the opposite surface, including the existing underside.

The shell remains one piece. The three inherited Blender overlap warnings at bed level near X = −55.7 and Y = 42 lie outside both seam bands. Inspect these and joint visibility in the slicer. Physical print pending.

Run from the repository root using NumPy, SciPy, trimesh, manifold3d, VTK, Blender 4.3.2 and ImageMagick with DejaVu Sans.

```sh
set -e
python tools171/build.py
python tools171/check.py
python tools171/lamps.py
blender -b --python-exit-code 1 -P tools171/model.py
bash tools171/preview.sh 170 171
```
