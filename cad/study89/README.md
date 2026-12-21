# V89 · Exterior detail pass

Start with build/m88/Batmobile-V88-exterior-proof.stl at commit 2cfc32a240560e0654368931bc45c317f3bc2366 and the V86 study for camera and wheel references. Run `sh cad/study89/run.sh` from the repository root with Blender 4.3.2, Python, NumPy, SciPy, VTK 9.3.1 and ImageMagick. Output is in build/m89.

model.py locally subdivides the existing triangles with shared edge midpoints. It engraves the flush doors, six slots per side, central hood seam, glass borders, scoop and louvers, and adds relief to the turbine, pipe bands, rear lamp rings and exhaust rim. fair.py reduces relief around intersecting facets before write.py exports the body. The shape of each inset is an interpretation of the reference at model scale. No global smoothing.

The export is checked for connectedness, directed edge pairing, positive volume, degenerate triangles and nonadjacent triangle intersections. verify.py compares original vertex positions in the fin, wheel opening and floor regions. The same camera and lighting are used on both reopened STL files. Wheels in the full render are for context.

This is a cosmetic print proof in mm. The V88 generic underside remains. The chassis seats and motor clearance have not been integrated. Inspect fine grooves, overhangs and support contact in the slicer. No physical test or minimum wall certification.
