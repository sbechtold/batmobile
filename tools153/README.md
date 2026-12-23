# V153 • Front wheel openings and rocker transition

Use V152 from 8fffc759c1127bcf3b6aea95b8f219a292f8aacf. Replace the shell only. Each rim follows one 0.45 mm nominal roll along the vertical legs and the half ellipse. The rear wall of the well returns to |Y| 25.07 mm instead of stepping out to 25.21 mm. A continuous diagonal joins the side skin and rocker behind the opening. Taper the bottom of each return into the print base. Preserve the axle cutout, vents, front shoulder, lights and hood.

[Sections](sections.txt) report the width from Z1 to Z10 every 0.25 mm at nine depths. The 30.724 mm opening and 25.61 mm crown height are unchanged. At Z8 the sampled back wall now varies by less than 0.008 mm. The measured reversal behind the arch at Z6.5 includes the rise of the rocker itself. At Z7, Z8 and Z9 the revised samples taper continuously.

[Checks](results.txt) verify bilateral reflection of the new faces, retained V152 binary records, watertightness, V124 chassis clearance, four padded tire sweeps and Blender intersections. The pre-existing underside overlap near (80.67, −23.92, 2.34) mm remains outside the edit. Review it and the wheel arch supports in layer preview. No physical test print.

## Rebuild

Use the V152 environment. Put V152-shell.stl and V124-chassis.stl in out/. The first stage writes an intermediate arch153.stl. The second stage trims the two lower returns, removes zero-area triangles from float conversion and exports the final shell.

```sh
python tools153/build.py
python tools153/feet.py
python tools153/check.py
python tools153/profile.py
blender -b -P tools153/model.py
bash tools153/preview.sh
```
