# V145 • Rear corner return

Discard the V144 surround. Rebuild directly on V143. The side wall of the exhaust recess previously wandered from Y31 to Y33.4 before the lamp face. Carry it along Y31.014 into a 1.83 mm nominal turn, roll the bottom into the lower edge, and taper the top into the lip above the exhaust. Fair the existing outer quarter locally, keeping the cylindrical lamp roots pinned. This is a visual interpretation of the junction. The V144 photos remain the reference for the general shape.

[Sections](sections.txt) show the straight run and progressive turn. At Y39.037 Z8.046 the surface between the lamps is at the original X104.741 rather than V144's X107.769. All changed vertices are between X97.36 and X104.742 and below Z18.38. The floor plate, outlets, lamp optics, deck, fins and forward quarter are retained.

[Checks](results.txt) cover exact reflected patches, fit, wheel clearance and mesh integrity. Inspect the underside near (80.67, −23.92, 2.34) for the existing Blender overlap and review support under the lamp cylinders. No physical test print.

## Rebuild

Start with out/V143-shell.stl from revision add19d4472d73285e761dd90e2519c222ed0023b. Use python tools145/apply.py with NumPy for the byte-exact shell. To revise the design run python tools145/body.py then python tools145/check.py with SciPy, trimesh, manifold3d and out/V124-chassis.stl. The second command mirrors the patch, restores untouched records, checks fit and regenerates the compressed delta. Refresh the pinned hash after design changes.

Run python tools145/profile.py with VTK to check depth and inner wall sections. Use blender -b -P tools145/model.py for Blender export and BVH checks. Run bash tools145/preview.sh with Blender, ImageMagick and out/V144-shell.stl for comparisons.
