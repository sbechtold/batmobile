# V75 · Crown-following ribs

Build V73 for geometry and V74 for the comparison PNG. Run `sh cad/study75/run.sh` from the repository root with the same Blender, SciPy, NumPy and ImageMagick dependencies. See build/m75 for the study and views.

Sample the top ridge from X60 to X111.5 every 0.125 mm. Use its fitted height as the longitudinal guide. Sweep one closed surface around the fin with three narrow triangular crests and rounded valleys. The crest stations are 6.1, 13.1 and 20.1 mm down in the local profile before the shared height warp. Shorten the lower sweeps and wrap the crests around the rear with a crosswise arch. Mirror across XZ. These are visual choices inferred from the supplied views.

The underlying V73 shell stays separate and unmodified. Check closure, orientation, self-intersections, mirrored positions, shell contact, rear tire avoidance of the new surface and identity of the shell vertices, loop indices and corner normals. The overlapping bodies need fusion and print checks. Resolve inherited inner rear tire interference before printing.
