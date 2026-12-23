# V173 hood and inner wing transitions

Use the V172 shell as the sole geometry input. The exact V170 shell verifies the accepted intake and V160 supplies the chassis. See [results.txt](results.txt) for hashes and measurements.

Hold the complete V172 rolled edge and recessed seam fixed by triangle index. Select the connected sheet behind the groove and taper the edit before the hood slots, outer fender crests, lower bumper and underside. Solve for both sides together using a cotangent biharmonic energy, displacement gradient penalty and positional constraints. Average matching reflected samples. The maximum measured change is 0.217 mm rounded up. Four previously folded slivers turned toward their neighbors. Blender reported no new nonadjacent intersections. Topology, vertex ordering within faces and triangle count are unchanged.

The inspection render uses a narrow highlight on actual STL facets. Each row shows one side in V172 and V173. The measurement script compares adjacent face normals across the same changed edges. It splits the region at Z = 26 mm to distinguish upper and lower transitions. RMS angular differences above this split decreased from about 1.30° to 0.28–0.29°. Below it the 99th percentile decreased from about 7.9–8.0° to under 4° on both sides. These angles include intentional curvature.

Inspect the three existing bed-level Blender flags near X = −55.7, Y = 42 in the slicer. Physical print and assembly tests pending.

## Rebuild

Place the three inputs in out/. Use NumPy, SciPy, trimesh, VTK, manifold3d, Blender 4.3.2, ImageMagick, DejaVu Sans and g++ with C++17 support.

```sh
set -e
OPENBLAS_NUM_THREADS=1 python tools173/build.py
python tools173/check.py
python tools173/lamps.py
python tools173/measure.py
blender -b --python-exit-code 1 -P tools173/model.py
bash tools173/preview.sh 172 173
bash tools173/light.sh
```
