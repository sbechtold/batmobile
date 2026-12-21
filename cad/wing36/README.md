# V36 · body from reference sections

Use the pinned Python environment in the root README, g++ with OpenMP, Blender 4.3.2, ImageMagick and Inkscape. From the root run `sh cad/wing36/rebuild.sh`. If the unchanged running gear has not been built it invokes the historical V30 build first. That dependency is for mechanical files only. To generate the body alone on a fresh checkout run

```sh
mkdir -p build/m36
g++ -O3 -ffast-math -fopenmp -shared -fPIC cad/wing36/body.cpp -o build/m36/body.so
python cad/wing36/build.py .24 1
```

Use 0 instead of 1 for the untrimmed styling study without the relief features. Both modes overwrite the local shell outputs. No earlier shell or vertices are loaded. The scene uses X front to rear and Z up with a 3 mm floor datum above the road. Only the print STL is translated down. The finished mesh uses a 0.24 mm sampling grid. Float hashes may vary by compiler or VTK version.

## Shape controls

- build.py defines the plan half width, shoulder heights, hood and canopy crowns and fin sweep. The mounting pocket uses the actual chassis polygon.
- body.cpp forms the mirrored exterior from smooth intersections of these sections, followed by wheel arches, open slots, an equipment tunnel and insert seats. Wells and shoulders carry solid material. The cavity is clearance driven. No constant thickness offset is assumed.
- details.inc creates the front rotor and lip, lamps, glazing, vents, side fittings and rear exhaust relief. The side ducts are blind openings without rotors. Small details depend on extrusion width.
- outlines.py compares the resulting shell STL with hand sampled points on the supplied side and overhead photographs. The [Mecum walkaround](https://vimeo.com/1082595565) informed the front barrel and canopy. The images have different perspectives. Overall length registers the two outlines. The violet trace also scales the side photo by the 139 mm wheelbase using estimated centers at pixels 457 and 1437. The photo has perspective so the two registrations disagree. The trace uses the highest point and widest half span in each 0.5 mm X bin, without tires.
- check.py checks mesh connectivity, open edges, seats and sampled drop clearance. It uses the existing nominal hardware and the earlier gear envelopes. It does not simulate print shrinkage or gear motion.

## V36 controls and limitations

The longitudinal hood crown is level at 36.95 mm above the road. The housing rounds across its width. The windshield begins at X −23.65 on center, wraps around the sides and covers the 36.8 mm motor bridge. The scaled reference line is about 34 mm high. The extra height accommodates the original motor clips and motor. The 30 degree side intakes are unchanged.

Run `python cad/wing36/profiles.py` to measure the maximum height range along the hood at Y = 2 mm from X −84 through −27. It also reports V35 if available. Both end blends and the engraved seam are outside this test. The separate check.py reports vertical material above the motor region. It does not certify global wall thickness.

The fin tips are connected by concave arcs. Each rib tapers in height and width toward its forward point. The web and trailing edge follow V35. Preview supports beneath tips and inspect for fragile edges. Run `sh cad/wing36/compare.sh` with both versions rendered to reproduce the optional side and rear comparison.
