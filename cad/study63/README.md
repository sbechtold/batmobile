# V63 rear shoulder

Supply the private V62 Blender study in build/m62. Use Blender 4.3.2 with NumPy and SciPy 1.15.3 available to Blender, plus ImageMagick and DejaVu Sans Bold. Run from the repository root.

```sh
sh cad/study63/run.sh
sh cad/study63/sheet.sh
grep '^CHECK' build/m63/log
```

The user’s front three-quarter image guides the continuous shoulder from above the side vents across the wheel into the fin. The camera is an approximation. A quintic Bézier section carries the outer face of the fin down into a rolled fender. Its height follows one smooth longitudinal arch. The outer join is filtered by physical distance on a diagonal grid to avoid uneven smoothing over triangles of varying sizes. The V62 mirror is retained and no ribs are added.

The section check samples the positive Y surface from 38.5 through 46 mm at 0.25 mm intervals. It reports how far the surface rises again after reaching a low point on the way outboard. Seven longitudinal stations span X = 56 to 80 mm. This measures the trough over the wheel only. The other checks cover reflected vertex positions, sampled fin edges, tire cover and local triangle overlap. This is an exterior study with no production or print approval.
