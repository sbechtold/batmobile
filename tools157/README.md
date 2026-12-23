# V157 • Lower bumper bevel and inner return

Shell only. Start at 13fa34400199e2b9bf1a71d97a9661f5bb88d2cb with V156-shell.stl and V124-chassis.stl in out/. Use the V156 environment.

## Shape

Sweep one rounded bevel from the existing wheel-side roll across the lower front edge. The sweep follows the V156 footprint using sections around X −106, Y 23 mm. Correct the section width for the angle between the sampling rays and the surface normal. Taper into the wheel-side bevel, then round off the other end against the inside face beside the turbine. Keep the intake gap open. Retain the V156 upper brim outside this inner turn. The bed plane stays at Z0. The perimeter changes locally, so inspect first-layer contact and support settings when slicing.

The working coordinates combine height and radius to cover the vertical face and underside. Triangulate in plan with a radial offset for height. Reserve a narrow strip for connecting the fine surface grid to long original edges on the underside and inner wall. Reflect across the XZ plane.

## Verification

The [section report](sections.txt) records radii in mm and the root mean square of heading changes at 0.25 degree sample spacing on five near-bed contours. This is a comparison of mesh smoothness, not a print tolerance. The [checks](results.txt) include the geometry bounds, mirror comparison, connected volume, chassis and tire clearances, Blender intersection check and hashes. The rear underside overlap near (80.67, −23.92, 2.34) mm predates V157. Review that area in layer preview. No test print.

## Rebuild

```sh
python tools157/build.py
python tools157/check.py
python tools157/sections.py
blender -b -t 6 --python-exit-code 1 -P tools157/model.py
bash tools157/preview.sh 156 157
```
