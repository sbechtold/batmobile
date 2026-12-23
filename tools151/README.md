# V151 • Front fenders and exposed side detail

Start from V150 at d4df8d7e655b3a2c2adbc162cb882c3783dd544f. Replace only the shell. I used side and oblique renders of the original body-shell STL, the supplied overhead photo and the V44 side specification for the layout. The original shell shows three angled openings, a single line above the wheel, two inset details and a pair of exposed runs with a ribbed center block. The [Mecum listing](https://www.mecum.com/lots/1144589/1989-batmobile/) loaded but the individual full-size gallery images were unavailable. Dimensions and small mechanical profiles are modeled estimates.

The shoulder uses a shared spline with a nominal 1.06 mm roll, fading into the existing wrap and side. Three parallel blind slots rise at 24 degrees from vertical. The existing inset stations now have defined rims. Two supported runs, sleeve joints, six horizontal ribs and a stepped circular fitting occupy the original mechanical recess. Keep the intake, hood, hood covers, canopy, rear quarters, trunk, fins, central nose and forward lamp faces from V150.

The front opening is centered at X −72.12 mm. Straight walls rise to Z 10.15 mm and meet a half ellipse with horizontal radius 15.362 mm and vertical radius 15.46 mm. The bore blends into the outer skin with a small rounded return. [Cross sections](sections.txt) report clear width at 0.25 mm intervals up the legs and peak height at nine depths. The existing axle cutout and chassis hardware remain in place.

[Checks](results.txt) include a triangle comparison, XZ reflection, chassis fit, padded tire volumes and Blender intersection checks. The visible revisions mirror exactly. Different triangulation is confined to a small underside sliver behind the front wheel below Z 0.031 mm. The original underside intersection near X 80.67, Y −23.92, Z 2.34 mm is outside this revision. Inspect that area, arch supports and narrow relief in layer preview before printing. Physical fit and print quality remain untested.

## Rebuild

Use the V150 Python and Blender environment with V150-shell.stl and V124-chassis.stl in out/. Run from the project root. Intermediate STL files in out/ are construction stages only.

```sh
python tools151/fill.py
python tools151/build.py
python tools151/finish.py
python tools151/polish.py
python tools151/check.py
python tools151/audit.py
blender -b -P tools151/model.py
bash tools151/preview.sh
```
