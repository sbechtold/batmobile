# V166 • Intake proportions and inner walls

Source main 89c5cb632229e6f0c157a80f32e3489b3501428a. Use the V165 shell and V160 chassis with the hashes in results.txt. All dimensions are in millimeters.

Read the white shell photograph as a broad, rounded lower return under a forward upper arch. Retain the taper in the overhead drawing. These photographic references constrain shape but do not determine absolute dimensions. Keep the original turbine, spokes, lamps, seam detail, outer fender creases, hood vents and mounting layout. Apply the same field on either side of the XZ plane.

Move the upper arch forward by up to 1.89 and bring the lower point back 1.36. Spread the lower arcs according to height, easing the width toward the center. Lower the inside of the bottom return to reduce its thickness. Keep original mesh connectivity. Derive the two smoothing fields from reflected solid occupancy sampled at 0.1 spacing. The 0.37 sigma field acts on the intake and the 0.78 field on the inner wall. The first prototype interfered with the chassis. The released patch stops ahead of the chassis boundary.

## Rebuild

Use Python, NumPy, SciPy, trimesh, manifold3d, VTK, Blender 4.3.2 and ImageMagick. Place both input STLs in out/.

```sh
python tools166/build.py
python tools166/check.py
python tools166/lamps.py
python tools166/profile.py
python tools166/walls.py
blender -b --python-exit-code 1 -P tools166/model.py
bash tools166/preview.sh 165 166
```

The comparison uses identical views of V165 on the left and V166 on the right. Wall measurements cover the inner surfaces from X −102 to −96 and Z 7 to 13. The RMS of second differences at 0.2 spacing fell about 52% on each side. This is a local measure of variation, including intended curvature. It cannot establish exact fidelity to the original vehicle.

See results.txt for triangle comparisons, the chassis test with tolerance 0.0001 cubic mm, padded wheel sweeps and reflected surface distances. Inspect the lower return, arch overhang and three inherited bed flags near X −55.7, Y 42 in layer preview. Physical print and assembly remain untested. Blender and image hashes identify this particular run.
