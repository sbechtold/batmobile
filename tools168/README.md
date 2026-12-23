# V168 • Intake flare, seam and recessed wing joins

Start at 3523c20a7aa5452a16e89a2f6892a2d1fd86ccec with the V167 shell and V160 chassis in out/ as identified in results.txt. All dimensions are in millimeters.

The white shell guides the outline of the arch seam. The overhead drawing guides the taper, shoulder setback and gap to the fenders. These are visual estimates. Keep the shell one piece. Preserve the turbine, spokes, headlights, mounting interfaces, hood slots and exterior fender tops.

Replace the groove on a bicubic base in tilted coordinates and trace a symmetric arch with a normal width correction. Use one increasing longitudinal coordinate through the inlet and into the front face. Interpolate throat and mouth radii about the center axis. Blend the two sections to remove the raised lower ridge. Set the sides back more than the tip and open the two recessed wall transitions. Hold the turbine seat fixed. The first trial disturbed triangles crossing its boundary and was discarded.

## Rebuild

Use Python with NumPy, SciPy, trimesh, manifold3d and VTK, Blender 4.3.2 and ImageMagick.

```sh
python tools168/build.py
python tools168/check.py
python tools168/lamps.py
python tools168/bore.py
python tools168/profile.py
python tools168/walls.py
blender -b --python-exit-code 1 -P tools168/model.py
bash tools168/preview.sh 167 168
```

The comparison shows V167 at left and V168 at right. The bore check samples five radial sections per side from the horizontal toward the bottom in 0.25 mm longitudinal steps. Stop each trace before the rounded edge of the shorter opening so samples on both versions stay inside the cone. Count decreases in successive radial increments above 0.001 mm. V167 has nine per side and V168 has zero. Overall RMS second differences increased on the inlet and slightly on the wing patch as these curves steepened. Neither metric guarantees a perfect surface. Inspect both the front and overhead views.

See results.txt for the reflected distance, protected triangle comparisons, chassis tolerance of 0.0001 cubic mm and wheel sweeps with 0.5 mm padding. Review the intake overhang, recessed seam and inherited underside flags near X −55.7, Y 42 in layer preview. No physical test. Image and Blender hashes identify this run.
