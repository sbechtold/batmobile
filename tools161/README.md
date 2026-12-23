# V161 • Hood

Baseline main b017713aeecec1033e76609bec1d2e365660c076. Use the V161 shell and keep the V160 chassis, insert locations and hardware.

## Reference and scope

The supplied overhead view guides the center bead, four swept slots, long D-shaped cover seams, transverse banks and inset catches. The bare-body photograph guides the way the hood rolls down to the upper intake. Dimensions are model choices in mm. Each bank has six relief louvers with 2.24 pitch. The paired front slots have nominal 1.18 width and 0.91 vertical depth. The cover reveal has a 0.86 wide profile with a 0.52 recess. These are blind details. The existing 16-slot cowl banks are outside the three patches.

The center patch follows the original hood boundary with longitudinal and transverse spline sections. The two cover patches include the old seam returns. The outer fender contours, wheel arches, headlamps, intake opening, spokes, rotor, cockpit and underbody are retained. The same profiles are evaluated at both signs of Y. Edge vertices are shared with the original V160 mesh.

## Checks and print review

See results.txt for recorded measurements and hashes. The direct record check compares the untouched faces byte for byte. The oriented face count also includes triangles reconstructed identically inside the patches. The reflected distance is a vertex-to-surface measurement. Sampled vertical distances beneath the blind features are local measurements only. Chassis interference tolerance is 0.0001 cubic mm. Tires are checked with 0.5 clearance.

The same three Blender overlap flags as V160 occur in the unchanged bed surface around X −55.7, Y 42. Review those layers, the louvers and the recessed lines in the slicer. No new intersections were flagged in the hood. No physical print or toolpath test.

## Rebuild

Place the V160 shell and chassis STLs in out/. Run from the project root with Python, numpy, scipy, shapely, triangle, trimesh, vtk, manifold3d, Blender 4.3.2 and ImageMagick.

```sh
python tools161/build.py
python tools161/verify.py
python tools161/check.py
blender -b -t 6 --python-exit-code 1 -P tools161/model.py
bash tools161/preview.sh 160 161
```
