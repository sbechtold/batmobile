# V46 hood and cowl study

Run `sh cad/study46/run.sh /path/to/Batmobile-V45-study.blend` from the repository root. Use Blender 4.3 with NumPy and ImageMagick. The V45 study can be rebuilt via cad/study45. Keep the model and derived renders private.

The new exterior panel spans the old join in curved coordinates U = X − 0.015 Y². It samples the upper surfaces every 0.125 mm, compensates for the vent slots before smoothing, then restores the relief. Underlying objects are moved locally below the new panel. The perimeter tapers back to the original geometry. This is a visual overlap, not a printable union.

The before and after ray samples use the highest intersection of the exterior meshes. The section table lists Z in mm. Peak slope step is the maximum absolute difference between consecutive rise/run values at 0.125 mm spacing on U −36 to −25, measured at seven offsets. This checks the old join ahead of the slots. It does not prove exact continuity over the whole car. Span is maximum minus minimum height in mm on each path.
