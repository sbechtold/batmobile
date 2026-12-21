# V25 exterior

Run from the repo root with the pinned dependencies and Blender 4.3.2. The last step uses ImageMagick.

```sh
python tools/rebuild.py shell --check
python cad/detail25/check.py build
blender -b -t 6 --python-exit-code 1 --python cad/detail25/intersections.py -- build/v25-assembly.stl
blender -b -t 6 --python-exit-code 1 --python cad/detail25/render.py -- build
sh cad/detail25/sheet.sh build
```

Print only Batmobile-V25-shell.stl at 100% in mm, underside down. Inspect the slicer at 0.12 mm layers for missing blade paths and removable supports around the intake mouths. The 24 front blades are fixed relief with nominal 0.62 mm width. The side ducts and roof scoop have closed backs. Dark paint on those backs can deepen the shadows.

The shell job starts from the V24 assembly. rotor.py unites a polar relief with the backing in Blender. refine.py reshapes the side ducts and canopy, follows the upper hood surface for the vents and spine, then fairs the lip and roof corners locally. All changes are interpretations of the supplied photos at print scale.

The 0.30 mm grid compares the unchanged mounts and fin strips to V22, and checks modeled hardware envelopes including the earlier bi-cone exterior. The triangle test covers selected regions. Neither check certifies minimum wall thickness everywhere or physical fit. Verify support removal, the actual switch and wiring, and installed hardware before running the motor.
