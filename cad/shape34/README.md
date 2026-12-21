# V34 · body from reference sections

Use the pinned Python environment in the root README, g++ with OpenMP, Blender 4.3.2, ImageMagick and Inkscape. From the root run `sh cad/shape34/rebuild.sh`. If the unchanged running gear has not been built it invokes the historical V30 build first. That dependency is for mechanical files only. To generate the body alone on a fresh checkout run

```sh
mkdir -p build/m34
g++ -O3 -ffast-math -fopenmp -shared -fPIC cad/shape34/body.cpp -o build/m34/body.so
python cad/shape34/build.py .24 1
```

Use 0 instead of 1 for the untrimmed styling study without the relief features. Both modes overwrite the local shell outputs. No earlier shell or vertices are loaded. The scene uses X front to rear and Z up with a 3 mm floor datum above the road. Only the print STL is translated down. The finished mesh uses a 0.24 mm sampling grid. Float hashes may vary by compiler or VTK version.

## Shape controls

- build.py defines the plan half width, shoulder heights, hood and canopy crowns and fin sweep. The mounting pocket uses the actual chassis polygon.
- body.cpp forms the mirrored exterior from smooth intersections of these sections, followed by wheel arches, open slots, an equipment tunnel and insert seats. Wells and shoulders carry solid material. The cavity is clearance driven. No constant thickness offset is assumed.
- details.inc creates the front rotor and lip, lamps, glazing, vents, side fittings and rear exhaust relief. The side ducts are blind openings without rotors. Small details depend on extrusion width.
- outlines.py compares the resulting shell STL with hand sampled points on the supplied side and overhead photographs. The [Mecum walkaround](https://vimeo.com/1082595565) informed the front barrel and canopy. The images have different perspectives. Overall length registers the two outlines. The trace uses the highest point and widest half span in each 0.5 mm X bin, without tires.
- check.py checks mesh connectivity, open edges, seats and sampled drop clearance. It uses the existing nominal hardware and the earlier gear envelopes. It does not simulate print shrinkage or gear motion.

## Remaining differences

The measured hood sits about 4–5 mm higher than the side reference near the motor bridge. The wider front shoulders keep the 68 mm track and 16 mm tires. The rearmost corners, fin scallops and canopy opening are approximations. Treat this as a review build. Verify wall thickness in the slicer, especially near the motor and scoop, and check insert calibration before a long print.

## V34 controls

The crown rises 0.064 mm per mm between mouth and windshield. The transverse arch and circular throat transition are separate controls. The unchanged rear motor bridge reaches 36.8 mm above the road. To compare the crown profile at Y = 2 mm run `python cad/shape34/profiles.py` with the assembly meshes present. The report measures maximum vertical deviation from the line through the first and last samples, X −92 to −24 mm. The central seam is excluded.

Both inlet axes point 0.53 radians forward of transverse. This is an estimate from the overhead silhouette. The annular lip and recessed throat share an axis and terminate before the equipment cavity. Each fin has a structural web and four cambered ribs with increasing width toward the trailing edge. Use removable support under the tips. Run `sh cad/shape34/compare.sh` with both V33 and V34 views available to recreate the optional crop comparison.
