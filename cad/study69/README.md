# V69 · Inner fin and deck continuity

Build [V68](../study68/README.md) first. From the repository root run
`sh cad/study69/run.sh` with Blender 4.3.2, NumPy, SciPy, ImageMagick and DejaVu Sans Bold.
Input is build/m68/Batmobile-V68-study.blend. Outputs are in build/m69.

A shared cubic surface spans the inside fin and both neighboring deck panels.
Its second coordinate is Y + Z + 0.36 X − 51.55 in millimeters. Displacements
follow diagonal lines of constant X and constant second coordinate.
The central spine, vent insert, trailing edge, crown, wheel opening and
the hidden leading lip of the trunk are protected. Interior normals blend
toward the same surface tangents on all three pieces. The other side uses
the existing XZ mirror.

The two longitudinal tests measure RMS second differences of Y at 0.5 mm
spacing in X. The lower strip uses X 54 to 94.5 and the upper strip uses
X 70 to 95.5. The diagnostic captures curvature changes and tessellation noise.
It is not a surface tolerance or a guarantee of continuity. The overlap checks
test nonadjacent triangles within each sampled mesh. This multi-part study
does not replace production geometry or validate a physical print.
