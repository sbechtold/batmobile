# V82 · Continuous fin folds

Build the V73 smooth shell and V81 comparison model, then run `sh cad/study82/run.sh` from the repository root with Blender 4.3.2, NumPy, SciPy and ImageMagick. Pass the absolute directory of the private bare-shell photographs in REFS to include the reference sheet. Generated work goes in build/m82. V81 is only used by the comparison cameras.

V81 retained the edge of the added rib mesh at the inner roots. Here the upper lip and three descending ribs use the existing V73 blade vertices. The same depth coordinate drives the concave trailing edge and the two sides of the fold. The outer face follows the crown farther forward, the inner face turns over toward the deck. Each successive root starts 4.85 mm farther aft. The coordinate transform carries split normals and leaves the mirror active. There is no rib Boolean or added geometry.

The rear photograph shows the arches and their fading ends. The oblique photograph shows the relative lengths and small points. Compare with the profile as perspective foreshortens the near edge. These are visual targets. Camera calibration and original vehicle dimensions are unknown.

Check four increasing peaks in the side projection, exact reflection, unchanged vertices outside the mask, nonmanifold edge count, sampled deformation sign, local triangle intersections and local tire contact. The region test excludes the inner wheel return below the fins. The inherited open mesh, dark deck patch, earlier wheel fit issue and physical tip durability remain production work. This study changes no mechanical files.
