# V156 • Lower front fender brim

Shell study based on V155 at 6a72ccc432ee836ea2b07f4c465af65061049f89. The V155 lower edge had a round cross section under the lamp and a higher shoulder on the side. The transition caused the line to disappear around the corner.

## Geometry

Sweep a continuous shoulder around the front corner using radial sections about X −93, Y 23 mm. Separate cubic curves control the shoulder and the return above it. Keep the underside rounded. Blend to the original geometry near the intake, along the base, below the light and into the side. Reflect across Y=0. All edited faces lie between Z0.102 and Z4.922 mm. Keep the lamp openings, intake, side vents, flat print surface, hood and wheel arches.

## Checks

[Sections](sections.txt) measure where the brim projects farthest at 68 angular stations. The height spread falls from 1.25 mm to 0.175 mm with a vertical sample pitch of 0.025 mm. [Results](results.txt) cover mirror symmetry, retained faces, mesh integrity, V124 fit and wheel sweeps with 0.5 mm padding. The sole Blender intersection on the rear underside near (80.67, −23.92, 2.34) mm predates this revision. Check it in layer preview before printing. No physical test.

## Rebuild

Use the V155 environment. Place V155-shell.stl and V124-chassis.stl in out/. The comparison uses identical cameras for both versions, with the opposite side on the bottom row.

```sh
python tools156/build.py
python tools156/check.py
python tools156/sections.py
blender -b -t 6 --python-exit-code 1 -P tools156/model.py
bash tools156/preview.sh 155 156
```
