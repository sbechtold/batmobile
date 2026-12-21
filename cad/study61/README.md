# V61 overhead fin alignment

Place the private V60 Blender study at build/m60/Batmobile-V60-study.blend. Use Blender 4.3.2 with bundled NumPy and ImageMagick convert. Run from the repository root.

```sh
sh cad/study61/run.sh
sh cad/study61/sheet.sh
grep '^CHECK' build/m61/log
```

The crest follows |Y| = 30.15 + 0.196(X − 45) mm. The rolled section shifts inward by 0.135 mm per mm below the crown. The root joins the fender before X = 45. The cap narrows after X = 105. Keep both ribs and print changes on hold.

Check both sides at 0.25 mm increments with transverse rays 0.45 and 1 mm below the local high point. Measure each edge against a parallel line through its median offset until the cap begins. Track the shallower chord midpoint against the shifted guide through X = 112.5. Sampling excludes the last fraction of a millimeter of the rounded end. Check the protected vertices, tire coverage, crown height and nonadjacent triangle intersections in the upper rear quarters. This is an exterior study only.

## Additional inspection angles

Run `sh cad/study61/angles.sh` with the saved V61 study in build/m61, Blender 4.3.2, ImageMagick convert and montage, and DejaVu Sans Bold. This renders three numbered sheets with twelve orthographic views using one material for surface inspection. The script leaves the input file and geometry unchanged.
