# V65 gradual fin rounding

Place the private V64 study in build/m64. Use Blender 4.3.2 with NumPy and SciPy 1.15.3, ImageMagick convert and DejaVu Sans Bold.

```sh
sh cad/study65/run.sh
sh cad/study65/sheet.sh
grep '^CHECK' build/m65/log
```

The master fin broadens at the flat shoulder. Its section becomes progressively rounder along the V64 guide. The broadening fades to zero by X = 85 mm. The leading blend protects the preceding shoulder repair. Mirror across Y = 0.

Widths are chords 0.45 mm below the local high point at 5 mm intervals from X = 45 to 85 mm. Check the guide midpoint separately because the width now tapers. The script compares tip and wheel region vertices with V64, tests symmetry and local intersections, and samples tire coverage. The seven diagonal sections track the leading indentation. This is an exterior study without physical or print approval.
