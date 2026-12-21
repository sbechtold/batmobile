# V67 · Trailing edges and aft deck

Build [V66](../study66/README.md) first. Run `sh cad/study67/run.sh` from the repository root with Blender 4.3.2, NumPy, SciPy, ImageMagick and DejaVu Sans Bold. The input is build/m66/Batmobile-V66-study.blend. Outputs are in build/m67.

The side elevation uses measured sections of V66. A monotone cubic displacement table carries the trailing edge onto one rake while easing back to zero displacement at the point and the lower body. The lateral shift follows the existing plan flare. The other side is mirrored across Y=0.

Long triangles in the inner channels are subdivided locally before smoothing. A common oblique height grid spans the aft panels. A normalized Gaussian average excludes the louver field. The center stripe is fixed. A second grid views the inner fin walls and troughs diagonally so steep areas are visible to the filter. Vertex moves are bounded and local. Shading normals are refreshed within the transition.

The profile measurement excludes the end blends. The center heights are direct vertical samples. Local second differences are diagnostic and include tessellation noise. The intersection check is limited to nonadjacent triangles of the upper rear body sides. The study wheels and this surface model do not validate the production shell or physical fit.
