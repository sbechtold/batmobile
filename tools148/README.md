# V148 • Body surface below the canopy

Start with V147 at 9b455dba809f8d83995b8cf56ceac4203526ff8c. This shell-only revision replaces the two narrow strips between the canopy groove and the adjacent body surface. The mesh follows the groove and rolls into a locally fitted surface. At the rear turn a shorter smoothing distance preserves the rise toward the intake. The groove keeps its original path. Both new patches mirror across Y0. The windshield, oval windows, roof, intake, front vents, main hood, quarters, fins, trunk and inner cavity remain untouched.

[Sections](sections.txt) sample 133 cross sections at 0.25 mm intervals from X−9 to X24, starting 0.63 mm outside the seam. Each sample measures any rise after a lower point in the same outward sweep. The worst rise fell from 0.253 mm to zero at the measured resolution. These tests cover the body strip up to 3 mm outward from each start, stopping at Y26. They do not assess the recessed groove itself or printed surface texture.

[Checks](results.txt) record exact symmetry, unchanged source triangles, mesh integrity, cavity distance, chassis fit and wheel clearance. Blender still detects the original underside overlap at (80.67, −23.92, 2.34). Inspect this and the panel finish in layer preview. No physical test print.

## Rebuild

Put V147-shell.stl and V124-chassis.stl in out/. Use the V147 dependencies. Run python tools148/build.py then python tools148/check.py. The builder verifies the input hash, reconstructs the side strips from V147 and preserves all untouched STL records. Run python tools148/profile.py 147 and repeat for 148 to compare the body sections. Use blender -b -P tools148/model.py for export and intersection checks and bash tools148/preview.sh for the comparison and paired views.
