# V51 rear wing and wheel arch study

Use Blender 4.3.2 with bundled NumPy and ImageMagick with DejaVu Sans. Keep the private source and derived meshes local. Place Batmobile-V47-study.blend in build/m47 and Batmobile-V50-study.blend in build/m50 with its raking, profile, quarter and stern PNGs. From the repository root run

```sh
sh cad/study51/run.sh
sh cad/study51/sheet.sh /path/to/overhead.jpg
```

The sheet uses the supplied 489 × 1200 overhead image with the rear at the top. Outputs in build/m51 include the Blender study, log and comparison sheets. The photo scale is approximate. The crest guide was estimated visually, without camera calibration.

Restore the OBJ-derived V47 outer shoulder, then move the crest laterally and taper the lower ribs inward. The crest measurement takes the midpoint of the span within 0.55 mm of the highest point at each station on the positive Y side. See [sample measurements](../../evidence/v51-sweep.txt). The script checks wheel lip coordinates against V47 and the other mesh objects and forward coordinates against V50. The rear corners still appear square in the rear view. This is an exterior review only. Wall thickness, mechanical fit and printability remain unverified.
