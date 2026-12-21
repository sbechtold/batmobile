# V62 mirrored exterior

Use Blender 4.3.2 with bundled NumPy and ImageMagick convert. Place the private V61 Blender study under build/m61 and run from the repository root.

```sh
sh cad/study62/run.sh
sh cad/study62/sheet.sh
grep '^CHECK' build/m62/log
```

X runs along the car. Y measures displacement across the car and Z is height. Keep the V61 orientation. Edit the positive Y side. Live Y-axis mirror modifiers bisect centered meshes at the XZ plane. The wheel and access panel pairs share data with their counterparts under a reflected parent. Inspect evaluated geometry with modifiers enabled. The study retains the original input on the discarded side for editing.

The generator smooths the fin base with weighted neighbor averaging, limits inward movement on convex surfaces, and broadens the lower trailing return. It protects the upper crest and the wheel opening. The checker compares reflected world coordinates including repeated vertices across the entire visible assembly. It also measures upper fin alignment, tire coverage and local triangle overlap. These checks do not certify printability, wall thickness or mechanical fit. No ribs or production changes.
