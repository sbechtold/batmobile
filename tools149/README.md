# V149 • Windshield base vents

Start with V148 from 9333f76d7c5d6d4152d6f1c55072c246e9d60382. The supplied overhead view shows two curved banks of short fore-and-aft slots. I counted 19 per side and estimated their proportions from the photo. The banks follow the existing windshield corners. The center strip remains solid. Reconstruct the cowl crown under the previous paired grooves and cut closed recesses at 1.06 mm pitch, 0.664 mm nominal opening width and 0.94 mm vertical depth. Opening lengths grow from 3.67 to 4.84 mm toward each outside corner. The existing cabin, main hood, quarter panels, fins, trunk and inner faces remain fixed.

[Sections](sections.txt) measure the exported mesh at each positive Y slot center and at 18 intervening strips, using the reconstructed crown as the reference. The other bank is an exact XZ reflection. [Checks](results.txt) include the retained V148 records, mesh integrity, sampled cavity clearance, V124 fit and four wheel sweeps. Blender still reports the V148 underside overlap near (80.67, −23.92, 2.34) mm. Check this spot and the 0.396 mm lands between vents in slicer preview. Physical print pending.

## Rebuild

Place V148-shell.stl and V124-chassis.stl in out/. Use the V148 environment. Run from the project root.

```sh
python tools149/build.py
python tools149/check.py
python tools149/sections.py
blender -b -P tools149/model.py
bash tools149/preview.sh
```
