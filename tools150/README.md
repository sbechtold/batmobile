# V150 • Wider cowl vent dividers

V149 at 58a5f49aa3b78f9879beee8bac5ba9675431c7e1 defines the footprint. Each bank spans 19.744 mm from |Y| 1.628 to 21.372. Subtracting fifteen 0.55 mm dividers leaves 16 equal openings of 0.718375 mm each. Use the same normalized curves for both ends of each slot and retain the 0.94 mm depth. The new pitch is 1.268375 mm. Each opening widens by 0.054375 mm to keep the span fixed.

The builder uses the same pre-vent surface and boundary as the V149 builder. The checker verifies the V149 input hash and compares every retained triangle record directly with V149. Only the two mirrored vent patches change. See [lip measurements](lips.txt), [depth samples](sections.txt) and [checks and hashes](results.txt). Review the narrow dividers and inherited underside overlap near (80.67, −23.92, 2.34) in slicer preview. No physical print or toolpath test.

## Rebuild

Use the V149 environment with V148-shell.stl, V149-shell.stl and V124-chassis.stl in out/. Run from the project root.

```sh
python tools150/build.py
python tools150/check.py
python tools150/sections.py
python tools150/lips.py
blender -b -P tools150/model.py
bash tools150/preview.sh
```
