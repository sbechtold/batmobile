# V137 • Shoulder and vent lip

Replace the V136 shell only. V136 displaced a band above the side grille downwards and introduced a hollow across the shoulder. V137 removes that displacement. The new surface joins the vent face to a continuous crown with a small rounded intersection. The V136 turn into the lower panel remains. Both patches are mirrored across Y0, including their triangle winding reversal. Vent slots, wheel openings, tail, fins and deck are unchanged.

## Checks

[Section samples](sections.txt) measure the largest vertical gap below a straight line joining each section's endpoints. Across the shoulder at X31 through X38 from Y36 to Y42.5, the largest gap fell from 1.4672 to 0.1032 mm. Along the shoulder, all nine traces rise at every 0.25 mm sample with no measured gap below their chords. These are local mesh checks. Physical surface finish depends on printing and is untested.

## Rebuild

Start at a4bc720ad7c058cf1dece7edc5b596d146116f17. Run python tools137/apply.py with out/V136-shell.stl for the exact NumPy rebuild. To edit, keep the V136 generator inputs including out/V133-shell.stl and out/V124-chassis.stl. Run python tools137/body.py then python tools137/check.py. The second step takes the candidate's positive-Y change from V136 and mirrors that local patch, restoring every other V136 triangle. Refresh the pinned digest in apply.py for future design changes.

Run python tools137/locks.py to verify the edit bounds. Use python tools137/profile.py 136 and repeat for 137 with VTK. Run blender -b -P tools137/model.py for export and intersection checks. Use bash tools137/preview.sh for the comparison and mirrored angles. Check the vent edge and inherited underside intersection near (80.67, −23.92, 2.34) in layer preview. No new mesh intersections found.
