# V143 • Rear quarter lower edge

Replace only the V142 shell. Continue the rounded bevel at the bottom of the V139 wheel opening forward into the corner beside the side louvers and rearward toward the lower lamp surround. The front section follows the wheel arch profile. The rear uses the same two exponential terms along a rising, narrowing spline. Both are fused into the shell. Changed vertices stay below 2.69 mm above the print base. The wheel openings, louvers, upper crease, fins, trunk and lamp cylinders remain unchanged.

The [section samples](sections.txt) compare the outer surface every 0.05 mm between X36.6 and 49.7 ahead of the wheel and X84 to 98 behind it. At Z0.5 the largest change in width between adjacent samples fell from 0.142 to 0.008 mm at the front and 0.082 to 0.022 mm at the rear. Samples stop before the final rise into the lamp area. The rear close-up in the comparison shows that transition.

[Results](results.txt) include symmetry, bounds, chassis fit, tire clearance and mesh checks. Inspect the bevel in the first layers and the existing underside intersection near (80.67, −23.92, 2.34) in the slicer. No physical print tested.

## Rebuild

Start at 0bb4849cfa7a62e1cc94a8214342b1ce7f4a3a87 with out/V142-shell.stl. Use python tools143/apply.py for a byte-exact NumPy rebuild. To change the design, run python tools143/body.py then python tools143/check.py with scipy, trimesh, manifold3d and out/V124-chassis.stl. The second command mirrors the revised patch and restores unrelated triangle records. Refresh the pinned output hash for future design changes.

Run python tools143/locks.py and python tools143/profile.py 142 then repeat profile.py with 143 using VTK. Use blender -b -P tools143/model.py for export and intersection checks and bash tools143/preview.sh for the Blender and ImageMagick comparison views.
