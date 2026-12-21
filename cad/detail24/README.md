# V24 shell

Run from the repository root with the pinned Python dependencies and Blender 4.3.2. ImageMagick is optional for the contact sheet.

```sh
python tools/rebuild.py shell --check
python cad/detail24/check.py build
blender -b -t 4 --python-exit-code 1 --python cad/detail24/intersections.py -- build/v24-assembly.stl
blender -b -t 6 --python-exit-code 1 --python cad/detail24/render.py -- build
sh cad/detail24/sheet.sh build
```

The current print is build/Batmobile-V24-shell.stl. Keep assembly-space files for checks only. Use the original open-side-down orientation and inspect supports. Use narrow layers to preserve relief. Front and rear tire envelopes, axle openings, body mount neighborhoods and chassis drop path are compared on a 0.30 mm grid. The V8 gear exterior is shared with V23. The strip test measures total vertical material in each column, not minimum normal wall thickness. The overlap check samples triangles in the three edited regions. It is not a global self-intersection proof. A closed mesh can still include an unintended molded passage.

Change bridge.py for the tapered web and sculpt.py for the side and deck details. Keep the angular features outside the smooth body pass. Both scripts operate on generated meshes. To iterate manually run bridge.py in Blender with the same flags as render.py, then run python cad/detail24/sculpt.py build. A saved V22 assembly must already be present in build.
