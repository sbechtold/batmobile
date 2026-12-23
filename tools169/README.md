# V169 • Front and side cone tracings

Source main 105dd6c92aa1d355b7b0a548c2b649bc46d00918. Put V168-shell.stl and V160-chassis.stl in out/ with the hashes in results.txt. Units are millimeters.

The front tracing shows a wider shoulder, nearly circular throat and rounded lower return. The side tracing puts the joint at the front break and shows the bottom reaching toward the fender tips. Use the red line as the fender reference. Remove the rearward groove, carry the hood forward and cut the seam around the upper turn of the cone. Widen the shoulders on both sides. Keep the outer fender ridge, lamps, turbine and mounts.

The traced surround spans approximately 213 of 525 pixels across the front, or 40.6%. At rotor height the modeled shoulder span increases from 31.34 to 33.41 across an 83.09 nose, or 40.2%. The throat remains about 29.2% compared with the traced 26.7% to retain the turbine. These comparisons are estimates subject to perspective and stroke width. The lower reach advances 4.36 and ends about 1.86 behind the lamp surrounds. Use the two white body photos for qualitative checks. Both rendered versions use the same orthographic cameras.

## Rebuild

Use Python with NumPy, SciPy, trimesh, manifold3d and VTK, Blender 4.3.2 and ImageMagick.

```sh
python tools169/build.py
python tools169/check.py
python tools169/lamps.py
python tools169/outline.py
python tools169/profile.py
python tools169/bore.py
python tools169/walls.py
blender -b --python-exit-code 1 -P tools169/model.py
bash tools169/preview.sh 168 169
```

The turbine and lamp checks compare oriented triangle sets including crossing faces. The reflected surface error is below 0.017 mm. The bore RMS second difference declined, though four sampled second differences per side fall below −0.001 mm with a minimum of −0.00173. Inspect the flare in layer preview. The single solid passes the V160 chassis tolerance of 0.0001 cubic mm and all four wheel sweeps with 0.5 mm padding. The same three bed contact flags near X −55.7, Y 42 remain. Check those and the lower return before printing. Physical testing is outstanding. Blender and image hashes identify this run.
