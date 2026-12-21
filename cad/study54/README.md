# V54 rear fin arches

Use Blender 4.3.2 with bundled NumPy and ImageMagick with DejaVu Sans. Place the private V53 study and its four new*.png views under build/m53 and retain build/m50/ref.miff from study50. Keep photos, meshes and renders private.

From the repository root run

```sh
sh cad/study54/run.sh
sh cad/study54/sheet.sh
```

The study, matched camera renders and detail comparison are under build/m54. The photo guides the arc shape by eye. The Blender images are orthographic.

The deformation draws the inside of each rib toward the deck and recesses the spaces between ribs along the length of the vehicle. A diagonal mask above the rear fender restricts the edit to the fins. The upper crown is fixed at and above 49 mm. The lower rib footprint can change in plan. The script compares mesh coordinates against V53, checks affected triangles and repeats the V53 tire projection test. See [results](../../evidence/v54-arches.txt). Review only. Thickness, printability and fit remain unverified.
