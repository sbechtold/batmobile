# V133 • Shoulder above the rear side vents

Replace the V132 shell only. The quarter now has a single spline surface over the grille, blended into the existing inboard wall and the fixed panel near the fin. Local mesh refinement rounds the upper return above the grille. The two sides use identical mirrored coordinates. The V132 wheel openings, vents, fins, trunk and tail stay fixed.

The [section data](sections.txt) sample heights every 0.5 mm and display every fourth point. All six sampled longitudinal traces rise throughout the test span. The RMS second difference measures how much the rise changes between successive intervals. It decreased on all six traces. These are checks on the mesh, not measurements of a print.

## Rebuild and inspect

Use ebad2774be09026e8fa63096644a633c7c52160e and out/V132-shell.stl. Run python tools133/apply.py from the repository root to reconstruct the exact shell with NumPy. For a design change use python tools133/body.py then python tools133/check.py with the V132 dependencies and out/V124-chassis.stl. Update the generated patch and the pinned output digest in apply.py after a design change. Run python tools133/locks.py to check the edit boundary. Run python tools133/profile.py 132 and repeat for 133 with VTK. Run blender -b -P tools133/model.py for the editable shell and the intersection test. Run bash tools133/preview.sh for comparison renders under rectangular studio lights.

Use the V132 print orientation. Inspect supports and the existing underside intersection at (80.67, −23.92, 2.34) in layer preview. No new intersection pairs found. Physical fit and finish untested.
