# V74 · Arched fin ribs

Build [V73](../study73/README.md) first. Run `sh cad/study74/run.sh` from the repository root with the V73 dependencies. Find the Blender study and six views in build/m74.

Three swept triangular ribs per side span both faces of the fin and taper to outboard tips. The upper crown is left exposed. A fourth mirrored mesh fills the valleys near the trailing edge. Edit the rib stations in model.py. Each row controls the start and end X, initial and peak elevation parameters and inner and outer span. Units are mm.

Checks cover mirrored vertex positions, closed oriented surfaces, self-intersections, shell contacts, separation between ribs, overlap with the shared fillet, rear tire avoidance for new geometry and exact comparison of the underlying shell with V73.

The study deliberately uses overlapping separate solids. Fuse and validate wall and tip thicknesses before printing. The V73 inner tire interference remains unresolved.
