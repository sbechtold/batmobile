# V152 • Fender line above the headlights

Start with V151 from bd6b29eefea5f6460b4eebfe067545fe4c4dcfd8. Two narrow strips of the outer fenders carry the edge into the headlight wrap. A spline traces the rise and width. The round section tightens gradually from 1.06 to 0.79 mm nominal radius toward the tip and blends into the original surface along the perimeter. Both strips share the same mirrored geometry. Retain the V151 hood, front face, lamp recesses, vents, wheel wells and all other panels, including remaining facets beyond the edge.

[Sections](sections.txt) measure crest height along the bisector of each section at 76 stations from X −110.5 to −103 mm. The RMS second difference fell from 0.006184 to 0.000267 mm at 0.10 mm spacing. These values describe changes in slope on the sampled mesh. Print quality remains untested.

[Checks](results.txt) verify unchanged triangles, exact reflection, watertightness, chassis fit, wheel clearance and file hashes. Blender detects only the existing rear underside overlap at (80.67, −23.92, 2.34) mm. Review the transition and that overlap in layer preview.

## Rebuild

Use the V151 environment with V151-shell.stl and V124-chassis.stl in out/. Run from the project root.

```sh
python tools152/build.py
python tools152/check.py
python tools152/profile.py
blender -b -P tools152/model.py
bash tools152/preview.sh
```
