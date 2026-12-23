# V147 • Cockpit

Use the V146 shell from 05b542aa1f870396b722930ccc107a51f16b005c. This shell study retains the original cavity and all hardware. The edited skin includes the vents directly ahead of the windshield, canopy, intake and small windows. The ring along the cut is triangulated back to the original edge. Everything outside that cut retains its original STL triangle records.

## Reference and design

[Mecum's restored exhibition car](https://www.mecum.com/lots/1144589/1989-batmobile/) is the project's photo reference. Exterior 1 shows the broad forward-facing intake above the split glass. Exterior 2 shows the tapered side glazing, back edge of the sliding canopy and oval inset on the fairing. The opposite inset is mirrored. The photographs establish proportions only. The paired curved vent rows follow the V43–46 cowl specification. The prints use solid recessed detail with no working mechanism or open passage into the electronics cavity.

The glass trim follows nested contours across both front corners. The outer reveal runs around the base of the canopy and over the roof behind the windows. The intake uses a swept recessed mouth with a closed back and a smooth transition to the original fairing. The two center vent cuts at Y8 are about 0.8 mm below the strip between them. The central roof retains the rising profile with less transverse curvature. No change to the fin roots, quarter panels, main hood, rear deck or chassis interfaces.

## Verification

[Mesh and clearance results](results.txt) include symmetry of the new core, preserved face count, vertex distances to the retained cavity, V124 chassis fit and four tire sweeps with 0.5 mm padding. The cavity sampling does not measure the thickness of the scoop lip or window trim. The perimeter follows the original V146 boundary, including its triangulation differences between sides.

[Roof and vent measurements](sections.txt) cover the central 28 mm of roof at five X positions. The layer view intersects a sampled height map with planes at 0.12 mm spacing. It shows layer geometry, not slicer paths. For a base-down print review the lip overhang and window borders in the slicer. Check the inherited underside overlap near (80.67, −23.92, 2.34). No physical print test.

## Rebuild

Place V146-shell.stl and V124-chassis.stl in out/. Run these from the repository root.

1. Run python tools147/build.py to generate the new shell. The hash guard verifies the input before rebuilding.
2. Run python tools147/check.py and python tools147/layers.py for integrity, fit and layer views.
3. Run blender -b -P tools147/model.py for the millimeter Blender file and overlap check. Use bash tools147/preview.sh for the comparison and both oblique views.

Tested with NumPy 2.3.5, trimesh 5.2.6, SciPy 1.17.0, Shapely 2.2.0, VTK 9.3.1, contourpy, manifold3d, matplotlib, Blender 4.3.2 and ImageMagick.
