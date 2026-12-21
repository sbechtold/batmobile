# V66 · Rear fin roots

From the repository root, build [V65](../study65/README.md) to obtain
`build/m65/Batmobile-V65-study.blend`. Run `sh cad/study66/run.sh` with
Blender 4.3.2, NumPy and SciPy on its Python path, ImageMagick and DejaVu Sans Bold.
The Blender file, camera views, comparison sheets and log are written to build/m66.

Two local fields guide the existing positive-Y mesh, reflected across Y=0.
At the shoulder a lengthwise filter softens the ridge and fades off the established crown.
At the rear a wider blend absorbs the foot of the fin into the fender above the lights.
Distances use a 0.5 mm grid. Projection preserves vertex indices. The signed field
is a local approximation from closest normals on a visual model.

Compare the two rows of joins.jpg at identical scale and lighting. Section probes measure
inward travel along diagonal rays and crown curvature across a 2 mm chord. These samples
cannot certify curvature continuity. The overlap check excludes adjacent triangles and
covers only the upper rear sides. Tire checks use the study wheels. No production
shell, mating surfaces or mechanical release is generated here.
