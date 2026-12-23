# V167 • Continuous inlet section and recessed wing walls

Start at af7a4726a1d2206828256b71930b45eaa0edf183. Put V166-shell.stl and V160-chassis.stl in out/ with the hashes in results.txt. Geometry units are millimeters.

V166 showed an uneven return at the lower inlet and a varying slope on the inner wings. The white shell and the overhead drawing guide the proportions. The reference photographs provide no dimensioned inlet sections. Keep one printable shell and the existing panel seam.

Interpolate forward reach, inner and outer radius, and throat slope around the turbine axis. Sweep a rounded section joining the inner flare, rim and outside return. Project the old surface along rays from within the section. Blend into the throat over a longer distance below the turbine. Retain the upper seam and the bed contact area. Fit one mirrored bicubic surface in tilted longitudinal and vertical coordinates to both inner wings. Translate a small cluster of very thin triangles together on each side to avoid folding. The turbine and headlight tests include all triangles crossing the protected envelopes.

## Reproduction

Use Python with NumPy, SciPy, trimesh, manifold3d and VTK, Blender 4.3.2 and ImageMagick.

```sh
python tools167/build.py
python tools167/lamps.py
python tools167/walls.py
python tools167/profile.py
python tools167/check.py
blender -b --python-exit-code 1 -P tools167/model.py
bash tools167/preview.sh 166 167
```

Use the same cameras to compare V166 at left with V167 at right. The wall check samples X −102 to −96 and Z 7 to 13 with 0.2 spacing. RMS second differences measure local surface variation including intentional curvature. The reflected distance measures mesh agreement across Y=0. See results.txt for measurements, chassis tolerance of 0.0001 cubic mm and wheel envelopes with 0.5 mm padding. Check the intake overhang and inherited floor flags near X −55.7, Y 42 in layer preview. Physical printing and assembly are untested. Image and Blender hashes identify this run.
