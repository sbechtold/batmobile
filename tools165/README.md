# V165 • Wraparound intake cap

Source main 3425ebdbe73aeb829ea2ccba8b98b7b140e0c694. Place the V164 shell and V160 chassis in out/ using the hashes in results.txt. Units are millimeters.

The white shell photograph shows the panel boundary arching above the inlet and turning down at its shoulders. The overhead reference constrains the lower outline. Interpret the cap as one continuous panel in relief on the shell. No separate fasteners or removable part. The dimensions are inferred from images.

Use mirrored radial sections about the turbine axis. Define a shallow upper face and a steeper forward face with a short rounded intersection. Retain the V164 seam path, recess the joint and raise its cap side. Fade both corrections down the shoulders while protecting the inner bore and lower point. Reuse the original connectivity.

Across 3.35 mm of center crown, sampled height drops about 0.17 mm compared with 1.20 mm on V164. The plan stations sample maximum reach within 0.075 mm laterally. Height samples use vertices within 0.035 mm of center and 0.11 mm of each longitudinal station. The lamp and turbine comparison includes triangles crossing their protected boundaries.

## Rebuild and inspect

Use Python with NumPy, SciPy, trimesh, manifold3d, VTK, Blender 4.3.2 and ImageMagick.

```sh
python tools165/build.py
python tools165/check.py
python tools165/lamps.py
python tools165/profile.py
blender -b --python-exit-code 1 -P tools165/model.py
bash tools165/preview.sh 164 165
```

See results.txt for the chassis check (0.0001 cubic mm tolerance), wheel sweeps with 0.5 mm padding and reflected vertex distances. Compare left V164 and right V165 under the same cameras. Check the cap overhang, seam and three inherited bed contact flags near X −55.7, Y 42 in the slicer. No physical test. Render and Blender hashes identify the delivered run.
