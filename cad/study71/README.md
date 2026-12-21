# V71 · Trailing edge arc

Build [V70](../study70/README.md) first. Run `sh cad/study71/run.sh` from the project root with the V70 dependencies. The script reads build/m70/Batmobile-V70-study.blend and writes the study, comparisons and log to build/m71.

Apply a shallow forward bow on the rear edge using a piecewise quintic curve in side elevation. Its four stations specify X, slope and second derivative with respect to height. Fade the offset smoothly into the original root below Z28 and the tip above Z49. Only longitudinal position changes. Apply the inverse transpose of the local transform to shading normals.

Compare the two elevations at the same scale. Check the measured trailing edge, unchanged ridge samples, symmetry, local triangle overlaps and rear tire coverage. Separate exterior study components remain unqualified for printing.
