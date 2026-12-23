# V160 • Matched shell and chassis

Baseline main 70ae3f606fb4f70152b7ee9934cb7eac6cc21a68. Start from V159-shell.stl and V124-chassis.stl. This pair is for a fit print. Keep the battery hatch, four other body screws and running gear. The V124 chassis ears would foul the revised bottom returns. Do not mix the old and new shells and plates.

## Nose

Use the supplied bare body photograph as the shape guide. Dimensions are design choices at model scale. Close the previous chassis recesses and insert holes, then sweep a mirrored elliptical channel from below the bed edge into each hood shoulder. Blend the cut boundaries locally. The turbine, stays and headlight geometry stay fixed. At Z1 the sampled minimum forward reach changes from 95.88 to 89.63 mm. See sections.txt for revision, Z and forward reach at Y0 through 17 mm. The front view includes the original two headlight ends. The plan graphic cuts through both solids at Z1.05.

## Interface in mm

* Front axes move from (−95, ±23) to (−82.5, ±7.25), 10.38 ahead of the axle. Chassis front edge X −86.30. Pocket shoulder X −86.59.
* New posts Ø7.20 run from Z3.5 into the shell. Keep stepped Ø3.26 × 3.45 insert seats with Ø2.39 relief ending at Z9.18. Use existing M2 inserts and M2×6 screws.
* Plate thickness 3.5 with Ø2.30 through holes and Ø4.30 × 2.10 head counterbores underneath. Print underside down. Install front inserts from below. Check alignment and seat the screws gently before tightening.
* Inspect the sliced first layers, intake supports, long post attachment, screw access and axle rotation. The narrower mount spacing needs a physical flex test. No print or load test has been performed.

## Validation

See results.txt. Volume tolerance for static interference is 0.0001 cubic mm. Mirror error samples reflected changed vertices against the opposite surface. The Blender overlap test flagged three face pairs on unchanged bed geometry near X −55.7, Y 42, outside this edit. Inspect that area in layer preview. All changed triangles lie at X ≤ −77. Polygon order and Blender overlap reports can vary. No intersections were flagged in the revised nose.

## Rebuild

Use Python with numpy, scipy, trimesh, shapely, manifold3d, matplotlib, vtk, g++, Blender 4.3.2 and ImageMagick. Place the two baseline STLs in out/ and run from the project root. Use the hashes in results.txt to identify the shared inputs and delivered files. Binary exports and renders may vary.

```sh
python tools160/build.py
python tools160/fair.py
python tools160/finish.py
python tools160/check.py
python tools160/sections.py
python tools160/plan.py
blender -b -t 6 --python-exit-code 1 -P tools160/model.py
bash tools160/preview.sh 159 160
```
