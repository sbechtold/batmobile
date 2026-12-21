# V29 • Flat skirt and high-sidewall tires

From a clean checkout use the [V28 prerequisites](../flush28/README.md) and run `sh cad/flat29/rebuild.sh` at the project root. This regenerates the parents before building build/m29/Batmobile-V29-complete.zip. The [print list](PRINT.md) covers assembly.

frame.py reuses the V28 plate, ledge, fastener and axle tools and replaces only the skirt outline. Its bottom at Z3 is inset 1.15 mm along the long edges, with a 5.45 mm rise. The outer wings of the nose and rear corners extend to the bed. The cavity, wheel paths and inlet relief remain open. shell.py and finish.py apply the frame to the same upper body as V28. Use print coordinates for slicing and assembly coordinates for checks.

wheels.py builds matching 19.50 mm flange and 18.10 mm barrel rims, with the V23 cross socket. It reuses the tread and key tools with a smaller bead seat. Tire barrel preload is 0.10 mm radial and continues into the taper. The measured 2.03 cubic mm of contact outside the barrel comes from those blends. Key intersections are tested separately. Measure snap force, grip and loaded clearance in the real materials before printing all four pairs.

check.py measures bed area from coplanar STL triangles and tests the unchanged hardware envelopes on a 0.25 mm grid. The area measurement is geometric. It does not predict adhesion or eliminate the need for supports. Check slicer paths and support removal. The shell is a mesh. STEP is supplied for the plate, shafts, wheel and tire.
