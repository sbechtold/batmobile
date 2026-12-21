# V60 straight fin flare

Use Blender 4.3.2 with bundled NumPy, ImageMagick convert and DejaVu Sans Bold. Supply the private V59 study and new*.png views in build/m59, rear reference crop in build/m50/ref.miff and original side photo.

```sh
sh cad/study60/run.sh
sh cad/study60/sheet.sh /path/to/side.png
grep '^CHECK' build/m60/log
```

Outputs go to build/m60. Transverse rays estimate the midplane and thickness of the V59 fins. Only lateral coordinates move. The panel slopes are design choices. The shoulder blend and rolled perimeter remain rounded. The check compares the central upper panel on each side at X 82–100 and Z 42–50 mm in 2 mm steps against the same plane for both versions. It also checks fixed regions, side coordinates, tire cover and nonadjacent triangle intersections near the fins. This study is for visual approval only.
