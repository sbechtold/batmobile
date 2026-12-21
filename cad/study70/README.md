# V70 · Upper fin ridge

Build [V69](../study69/README.md) first. From the project root run
`sh cad/study70/run.sh` with Blender 4.3.2, NumPy, SciPy, ImageMagick and DejaVu Sans Bold.
Input is build/m69/Batmobile-V69-study.blend. Outputs are in build/m70.

Trace the crown at 0.125 mm spacing. Use a straight rise of 0.31 mm per mm from X45 to X78.
A fifth-degree curve matches the slope and curvature there and meets the original crown at X100.
Blend the vertical correction out at the shoulder, lower walls and wheel arch. X and Y remain
fixed. Loop normals follow the deformation. No change to the trailing edge or central deck.

The two comparisons use identical cameras. The other views show V70 alone.
The rise check fits the sampled points to a straight line and reports the largest vertical
departure. Overlap checks cover nonadjacent triangles within selected parts of each mesh.
This is an exterior study with separate components. It does not establish printability or physical fit.
