# V131 • Rear quarter panels

Replace the V130 shell only. Reference the [Mecum exterior views](https://www.mecum.com/lots/1144589/1989-batmobile/) for the rise above the side grille and the rear arch. These are visual proportions. There is no measured scan of this area.

Both wheel wells have vertical legs running up to Z11.4, a half ellipse with radii 16.58 and 16.8 mm centered at X66.875, and an outward roll from |Y|44.35. The axle access stays open. A local spline lifts the shoulder ahead of the arch and a rounded blend reduces its crease. The falloff below the fin reduces the small crown on the body side. The upper web, spines, deck, vents and rear panel stay on V130. No whole-shell smoothing. Both new patches share mirrored triangles across Y0 with reversed winding.

## Rebuild

Start from 6a597eb4cc2dd54dfcf2ebb69e16307e1419b7d1 with out/V130-shell.stl. From the repository root run python tools131/apply.py for the exact STL using NumPy. For design changes run python tools131/body.py then python tools131/check.py with out/V124-chassis.stl and the V130 dependencies. Update the pinned output digest in apply.py after any design change. Run blender -b -P tools131/model.py to export the editable mesh and check for intersections. Run bash tools131/preview.sh for matched comparison views.

## Print checks

Keep the existing orientation and hardware. Check the arch ceiling supports, the thin lip at the opening and the inherited underside intersection near (80.67, −23.92, 2.34) in layer preview. The clearance test pads each wheel by 0.5 mm radially and on each end. Physical wheel rotation, support removal and finish remain untested.
