# V163 • Front enclosure and inner shoulders

Baseline main 20b913b6b6fc93d57ecb488e5834f59cf5b17c88. Use this shell with the V160 chassis and existing hardware.

The overhead drawing guides the straight inner run, single turn toward the lamp, deeper upper arch and rounded lower point. The bare shell photograph guides depth and the oblique screenshot identifies the split highlight. The reference views have different perspective and proportions. This revision interprets the outlines at the existing scale and keeps the light and rotor positions.

Rebuild from the same V161 input as V162 to remove the prior shoulder surface. Compare against V162. The upright wall and the fender top now share one curve in a tilted cross section. The seam sits farther up the hood in the middle. Widen the cheeks and move both faces of the bottom return together, drawing the center back 1.92 mm with greater setback on either side. Mirror about Y0 and blend at fixed boundaries.

The independent lamp and turbine check compares oriented triangle sets, including faces crossing the selection envelopes. The broad bumper check also picks up four floor triangles below Z0.026. See results.txt for measurements. The reflected distance includes differing triangles at the fixed boundary. The sampled seam thickness is along the projection direction only. Chassis intersection tolerance is 0.0001 cubic mm. Tire sweeps include 0.5 mm clearance.

Blender flagged the same three face pairs near X −55.7, Y 42, Z0 as V162. Check these bed surfaces, the intake overhang and the seam in layer preview. Physical printing and assembly are untested.

## Reproduction

Place V161-shell.stl, V162-shell.stl and V160-chassis.stl in out/. Use Python with numpy, scipy, triangle, shapely, trimesh, vtk and manifold3d plus Blender 4.3.2 and ImageMagick.

```sh
python tools163/build.py
python tools163/check.py
python tools163/lamps.py
blender -b -t 6 --python-exit-code 1 -P tools163/model.py
bash tools163/preview.sh 162 163
```
Integrated atop ce2e2ebdc0eb3b4a68b783d146a9b3e5675a1da2. The aligned wheel package uses the checked 26 and 30.25 mm tire diameters with unchanged axles.
