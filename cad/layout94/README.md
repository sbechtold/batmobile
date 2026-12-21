# V94 · Rear-drive feasibility

From 63ee2cbf7396689117a0a6e02517b3d8d2274f9b, use the V91 shell and V92 parts in build. From the project root with the V92 environment run

```sh
python cad/layout94/test.py
blender -b -t 5 --python-exit-code 1 -P cad/layout94/view.py
sh cad/layout94/sheet.sh
```

Compare the two layouts over the same plate outline. Nose at left. Rotate the V92 motor, retainers and gearing 180 degrees about Z at X −2.62, Y 0 and lift 2.125 mm to align the drive with the existing rear axle. Rotate the battery and straps without lifting them. Center the transverse bottom switch envelope at X −61. Maintain the wheel stations, caps and screw datums. This diagram omits chassis features that require redesign.

The 0.10 mm XY ray scan measures vertical distance to the top exterior only. Allow 2 mm nominal wall plus 0.5 mm running clearance. No cavity subtraction. The rear shaft needs a blind screw-tip seat at Y −3.84839 for the relocated gear. The current shaft is shown as a placeholder. Rework the chassis, wells for moving gears, mounts, wiring and switch opening before testing rotation, motor direction, access, wall thickness and drop-in fit. With equal motor rpm and gearing the nominal travel ratio is 30.25/26, with inverse tractive force ratio for equal axle torque. No production changes.
