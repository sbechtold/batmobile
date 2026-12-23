# V164 • Intake side returns

Source main 1b81c168848da149adf9c087a75a787dd19ddd5b. Use the V163 shell and V160 chassis in out/ with the hashes listed in results.txt. Dimensions are in millimeters.

The oblique view showed a reversal midway down the V163 rim. Use the overhead drawing to guide the taper toward the center tip and the bare body photo for the roll from the arch into the lower surround. These are visual approximations. Blend a height-based spline into a width-based curve near the bottom so the lower point stays centered. Apply the same displacement field to both sides of Y=0, tapering to zero before the inner fender edge. Keep Z and the original connectivity. Maximum vertex movement by axis was 2.373, 0.765 and 0 mm.

The resulting solid passed the V160 fit check at 0.0001 cubic mm tolerance and all four wheel sweeps with 0.5 mm padding. The reflected surface discrepancy was below 0.008 mm. The station check uses vertices within 0.075 mm of each nominal position. Independent lamp and rotor comparisons include crossing triangles. The same three Blender overlap pairs persist at the bed near X −55.7, Y 42. Review that area and intake overhang in layer preview. Physical print and assembly remain untested.

## Rebuild and inspect

Run from the repository root with Python, NumPy, SciPy, trimesh, manifold3d, VTK, Blender 4.3.2 and ImageMagick.

```sh
python tools164/build.py
python tools164/check.py
python tools164/lamps.py
python tools164/profile.py
blender -b --python-exit-code 1 -P tools164/model.py
bash tools164/preview.sh 163 164
```

The comparison shows V163 at left and V164 at right with identical cameras. Blender file and render hashes identify the delivered run.
