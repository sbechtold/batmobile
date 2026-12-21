# V77 · Scalloped rear fins

Build V73 and V76, then run `sh cad/study77/run.sh` from the project root using the same Blender, SciPy and ImageMagick setup. The script loads V73 for the base and V76 for comparison. See build/m77 for the Blender study, camera renders and contact sheets.

The bare body photo with the yellow container shows three receding tips under the crown. Follow the longest arch above the wheel, shorten the second, then pitch the lowest toward the taillight. The rear photo guides the inboard rise and turn down to the outer edge. The side drawing and OBJ are visual guides for the silhouette. No photo calibration or scan registration is implied.

In model.py, D measures depth down the blade in rib spacings. Stations 1, 2 and 3 follow parabolic side guides that blend into the bowed return across the back. The meeting point of the flanks is sample 120 on each cycle. The assembly mirrors across Y = 0.

The original shell stays in Basis. The active Scallop clearance shape key pulls back the trailing web in X so the original edge does not bridge the valleys. To see the baseline, hide V77 swept ribs and set the key to zero. The relief is a separate overlapping solid. Check local self-intersections, overlap, three exposed tips and their ordering with check.py. This is an exterior study. Fuse and verify wall thickness, tip durability and the inherited inner rear tire clearance before printing.
