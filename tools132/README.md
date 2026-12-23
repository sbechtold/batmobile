# V132 • Outer rear quarter

Start with V131 from c1429b7ebe61c62d686e9dc3f95a9284eb18a4cf. Replace the shell only. The visual target is [Mecum exterior 3](https://www.mecum.com/lots/1144589/1989-batmobile/), particularly the long rise above the grille and the continuous highlight over the wheel. The fitted curves are estimates from photos.

A diagonal spline controls the shoulder. A second profile carries the rise inboard at the front and blends into the existing body. Falloff keeps the edits below the fins and outside the deck. The lip uses 2.7% of V131's original flare to avoid collapsing thin triangles. At the crown the increase from |Y|44 to 48 is now 0.0484 mm, previously 1.772 mm. Both inner crown samples stay at Z28.2. The Y40 section at X36 rises from 23.12 to 27.27 mm. The outer Y45 section at X76 drops 0.33 mm on the body below the fin. See [sampled sections](sections.txt) for the actual STL heights. At Y35 the vertical rays farther aft hit the fins.

Run python tools132/apply.py with out/V131-shell.stl to rebuild the released mesh exactly using NumPy. To edit run python tools132/body.py and python tools132/check.py from the repo root using the V131 dependencies and out/V124-chassis.stl. Refresh the output digest in apply.py for design changes. Run python tools132/profile.py 131 and repeat for 132 with VTK. Use blender -b -P tools132/model.py for the editable mesh and collision report, then bash tools132/preview.sh for matched comparisons.

Keep the V131 print orientation. Inspect supports above the arch and the inherited underside intersection at (80.67, −23.92, 2.34) in layer preview. No additional intersection pairs found. Physical fit and finish untested.
