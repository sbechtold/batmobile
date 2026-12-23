# V136 • Vent corner

Replace the shell only. The front three-quarter view in [Mecum exterior 1](https://www.mecum.com/lots/1144589/1989-batmobile/) shows the fender and vent lip meeting just above the outer end of the top slot. The point is estimated from the photograph. The transition width in the crease calculation drops from 6.2 to 1.65 mm. These are blending parameters, not radii measured on the car. The vertical return moves toward the grille and the material above the slots rolls down to meet it. Preserve the V135 wheel opening, fins, trunk, tail and lamp area.

## Rebuild

Start at d2d7b23d4684adc14413c4545042c6fd58a2db61 with out/V135-shell.stl. Run python tools136/apply.py at the repository root for an exact NumPy rebuild. For design changes place out/V133-shell.stl, out/V135-shell.stl and out/V124-chassis.stl in the working directory and use the V135 dependencies. Run python tools136/body.py then python tools136/check.py. The generator constructs a candidate surface on the same uncreased input as V135. The check takes only the positive Y delta against V135 and mirrors its triangles across Y0, retaining all other V135 records. Update the release hash in apply.py if the design changes.

Run python tools136/locks.py for edit bounds and blender -b -P tools136/model.py for the editable shell and intersection report. Run bash tools136/preview.sh for the matched comparison and both side views. The V135 orientation and hardware carry forward. Check the point above the grille and the inherited underside intersection near (80.67, −23.92, 2.34) in the slicer. Physical fit and finish untested.
