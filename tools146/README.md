# V146 • Outside shoulder line

Use the V145 shell at f9bee88fef586af9f6c0d92ac7eb2760c9d829ec. Follow the outside edge above the louvers to the existing fin root. Fit only the rounded transition between the sharper sections at either end. No edit to the fin, main body faces, vent panel, wheel arch, deck or V145 rear corners.

## Geometry and checks

The edge follows a spline in transverse planes tilted 45 degrees in YZ. Split triangles along seven paths in the existing bevel, sample the original surface, tighten the center and taper the adjustment to zero. The original vertices move only along the diagonal in each section. The largest sampled shift along that diagonal is 0.321 mm. New and removed vertices lie within X23.29–44.78, |Y|28.96–32.57 and Z30.61–37.94 mm. Both patches reflect exactly across Y0. [Mesh and fit checks](results.txt) include the count of original triangle records preserved byte for byte.

[Sections](sections.txt) sample 23 stations 1 mm apart. Width is the projected distance between slopes +0.28 and −0.28 across the rounded edge after Gaussian filtering. A dash indicates one threshold falls outside the sample. Offsets and heights use diagonal coordinates scaled by 1/sqrt(2). At X37 width drops from 1.867 to 0.523 mm. This is a comparison of meshes, not a tool radius or guaranteed print dimension. Check the line in slicer preview and inspect the pre-existing underside overlap at (80.67, −23.92, 2.34). No physical print test.

## Rebuild

Run python tools146/apply.py with out/V145-shell.stl and NumPy to regenerate the verified STL. For design changes use Python with NumPy, SciPy, trimesh, VTK and manifold3d. Run python tools146/body.py followed by python tools146/check.py with out/V124-chassis.stl present. The second command reflects the positive side, restores every untouched record, checks fit and writes the patch. Update the pinned hash after any design change.

Run python tools146/locks.py and python tools146/profile146.py to verify the edit and sample the bevel. Use blender -b -P tools146/model.py for export and intersection checks. Use bash tools146/preview.sh with Blender and ImageMagick for comparison views.
