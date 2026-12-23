# V170 intake surround

Use the V169 shell and V160 chassis listed in [results.txt](results.txt) as inputs. The shell remains a single piece. The cap joint is a recessed detail with no new fasteners.

The generator cuts out the band between two closed loops and retains all other facets. It samples 1,024 sections around the longitudinal axis at Y = 0, Z = 17.9 mm. A mirrored spline determines the rim and its reach. Each section runs from the existing turbine seat through a quadratic inlet, a tangent transition and a sloped face to the seam. The groove measures 0.56 mm radially and 0.275 mm axially. Its outer edge returns to the original body. The new strips share the original cut edges.

## Measurements in mm

Radial thickness measured from the inlet surface to the next crossing at fixed X increased at all seven stations on each side. These samples do not bound the minimum wall thickness.

| Station from crown | X | V169 | V170 |
|---|---:|---:|---:|
| 0° | −93 | 1.752 | 2.387 |
| 90° | −96.5 | 3.184 | 3.574 |
| 179° | −108 | 5.084 | 5.514 |

Five inner surface traces per side at 0.25 mm spacing showed no curvature reversal in the sampled intervals. RMS second differences fell from about 0.0056 to 0.00096 mm. This metric includes designed curvature. The separate inner wing traces were unchanged. The headlamp and rotor triangle checks compare oriented coordinates directly. See results for mesh, fit, wheel clearance and XZ reflection measurements.

Blender reports three inherited nonadjacent triangle pairs at bed level near X = −55.7, Y = 42, outside the edit. Inspect those locations, seam visibility and lower intake overhangs in the slicer. No physical print or assembly test yet.

## Rebuild

From the repository root, put both STL inputs in out/. Use Python with NumPy, SciPy, trimesh, manifold3d and VTK, plus Blender 4.3.2 and ImageMagick with DejaVu Sans.

```sh
set -e
python tools170/build.py
for test in check lamps seam gauge bore profile walls outline; do
  python tools170/$test.py
done
blender -b --python-exit-code 1 -P tools170/model.py
bash tools170/preview.sh 169 170
```
