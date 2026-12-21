# V90 · Mirrored exterior proof

Run `sh cad/study90/run.sh` from the repository root. Use the V89 proof from build/m89 and V86 camera and wheel study from build/m86. Source baseline is 15aa676278b11c7879578f5adba29e0a2b6449df. Requires Blender 4.3.2, Python 3.12 with NumPy, SciPy, VTK 9.3.1 and manifold3d 4.0.0, and ImageMagick. Outputs land in build/m90. Dimensions in mm.

1. scan.py samples the exterior at 0.2 mm intervals. base.py fairs old relief and fills the depression ahead of the rear arch. It relaxes the compressed deck triangles before cutting.
2. model.py subtracts swept blind recesses and replaces the intake fan and rear hardware with intersecting solids. It trims the positive Y half, removes the cap and mirrors the triangles with reversed winding at Y = 0. Simplification can change tessellation beyond the edited features.
3. check.py reloads the STL and checks signed volume, connectivity, area, directional edge pairs and mirrored triangles. intersections.py tests nonadjacent facets and casts a polar grid of rays along +X from the front through the fan footprint. This is a sampled gap check.
4. view.sh and render.py use matching views on both exported meshes. sheet.sh assembles the comparison and two full views with display wheels.

Exterior study only. The inherited generic underside lacks production seats and verified drivetrain clearance. Check thin ribs, unsupported surfaces, minimum walls and actual sliced toolpaths before printing. No physical fit test.
