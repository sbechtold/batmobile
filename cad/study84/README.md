# V84 · Continuous spine arcs

Build V83 and its dependencies. Run `sh cad/study84/run.sh` with Blender 4.3.2, NumPy, SciPy and ImageMagick. Set REFS to the absolute directory of the original bare-shell photos to generate the optional comparison. Outputs go to build/m84.

The generator replays V82 and V83 on V73 to recover the original fold coordinate before the bevel and taper. Each integer fold level follows one parabola in the final XZ projection. Interpolate between successive curves and blend into the existing fender, inner return and cap. Keep V83 X and Y exactly, including the tip taper. The bevel is confined to the crown above the ridge.

The yellow traces join measured mesh edge crossings of each integer fold coordinate on the outer face. They cover the sampled lengths, including the root blends, and stop where samples end. Orthographic camera center is X 87, Z 39, with 69 mm horizontal span. Heights are compared against each design equation on both studies. The check also records maximum absolute errors. This measures the modeled ridge in profile, not full three-dimensional curvature or photographic accuracy. Highlights can still turn around the ends.

No changes to mechanical files. The open study still needs production closure, inner wheel fit review and a physical tip test.
