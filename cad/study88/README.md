# V88 · Three spines per fin

Start with the V87 proof STL in build/m87 and the V86 study in build/m86 for camera and wheel references. From the repository root run `sh cad/study88/run.sh` with Python, SciPy, NumPy, VTK 9.3.1, Blender 4.3.2 and ImageMagick. Outputs go to build/m88.

Use implicit cotangent curvature flow on the lowest rib, its trailing tip and the web where it joins the fender. Apply the same spatial weights on both sides of the XZ plane. Keep all vertices above Z32.4 mm and outside the local mask fixed. The check compares protected vertices, then reopens the STL to test connectivity, directed edges, triangle area, local intersections and profile peak count. The rear profile is sampled every 0.2 mm in height and across each fin. A peak must have 0.65 mm prominence.

The comparison uses the exported meshes with matching lighting. Wheels in full views are for scale only. This is a body-only appearance proof in mm with the V87 underside and shallow pipe detail. No mounting seats or motor fit validation. Inspect supports at the lower tip before printing.
