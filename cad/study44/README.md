# V44 exterior approval model

Rebuild study43 with the V36 wheel proxies as documented there. Run `sh cad/study44/run.sh "$OBJ"` from the project root with Blender 4.3, VTK, SciPy, NumPy and ImageMagick. Use the private Bat-Mobile_(1989).obj with SHA256 099be735ffa69aeb2b6c57bef4e6b0592ac9ee260c807cd03c6a37f2cb7f482b. Keep the source and derived geometry outside the public repo. Outputs under build/m44 include the editable study and renders.

The OBJ is the actual exterior donor. sections.py samples both surfaces along vertical rays in aligned coordinates and extracts the upper V43 cockpit triangles. The inner part remains at its V43 coordinates. The edge follows the OBJ via a tapered overlap. Local edge splits allow the donor canopy to recede under the new one. The nose loses 6 mm of overhang with a cubic ramp forward of X −87. OBJ tires are replaced by visual proxies with a 139 mm wheelbase and 26 / 30.25 mm diameters.

This is an overlapping mesh assembly. No Boolean union, wall offset, axle slots, screw bosses, chassis or drivetrain clearance are implied. Do not slice it. Production continues to use the current print guide and Hex B hardware. Inspect the cockpit perimeter, donor underside, front hub area and inside faces of arches before solid modeling.
