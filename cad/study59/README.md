# V59 shark fin study

The bare V57 geometry supplies the integrated root. V58 supplies the comparison renders. The leading edge climbs from the rear quarter and rolls into a single swept tip. A concave return replaces the chopped end. The rear view retains outward flare. Ribs remain deferred.

Use Blender 4.3.2 with bundled NumPy, ImageMagick convert and DejaVu Sans Bold. From the repository root, supply the private V57 study in build/m57, the four V58 new*.png views in build/m58, the rear reference crop in build/m50/ref.miff and the original 1920 × 1080 side photo.

```sh
sh cad/study59/run.sh
sh cad/study59/sheet.sh /path/to/side.png
grep '^CHECK' build/m59/log
```

Outputs go to build/m59. Review the side outline, rear flare and overhead sweep before detailing. Photos are visual guides with perspective. The checks cover sampled tire coverage, fixed vertices and nonadjacent triangle overlaps in the fin region. This exterior study has no print or fit approval.
