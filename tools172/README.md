# V172 outer rim

Start with the V171 STL in out/. Use the exact hashes in [results.txt](results.txt). V170 is the independent reference for the accepted sloping cut and turbine inlet. V160 supplies the chassis fit check.

The replacement follows the existing boundary at the outer edge of the accepted face. It uses a 0.10 mm land and a 0.46 mm quarter circle in each axial section. A cubic transition joins the round to a mirrored groove path. The underlying surface approaches the groove monotonically in radius. Across the groove the radial depth is 0.275 mm and the nominal width is 0.56 mm corrected for sweep. The rear strip meets the existing mesh along the original cut edges. No new parts or fasteners.

The setbacks below are estimated from the supplied views and the available width between the intake and wings. All dimensions are in mm along X from the local front land.

| Station | V171 | V172 |
|---|---:|---:|
| Crown | 2.35 | 4.65 |
| Left and right midpoints | 1.55 | 2.39 |
| Bottom | 2.15 | 3.78 |

The section test measures the exported STL at 1,024 azimuths. It checks the round and the radial progression between the roll and the groove. The triangle check verifies the entire V170 inlet and sloped face remain present in both V171 and V172. Inspect the lower seam and the three inherited Blender warnings on the bed near X = −55.7 and Y = 42 in the slicer. Physical print pending.

## Reproduce

From the repository root use Python with NumPy, SciPy, trimesh, manifold3d and VTK, plus Blender 4.3.2 and ImageMagick with DejaVu Sans.

```sh
set -e
python tools172/build.py
python tools172/check.py
python tools172/section.py
python tools172/lamps.py
blender -b --python-exit-code 1 -P tools172/model.py
bash tools172/preview.sh 171 172
```
