# Compound hooks and outer screws

The archived split plate in print/split is the parent. Use print/snap for production. Keep the split axle bearings, wide10 gears and direct M2 straps. See [test and installation](../../print/snap/SNAP.md).

Run from the repository root with CadQuery 2.7, VTK and Blender.

```
python cad/snap/build.py
python cad/snap/check.py
python cad/split/check.py
python cad/wide10/check.py
blender -b -t 4 --python-exit-code 1 -P cad/snap/view.py
blender -b -t 4 --python-exit-code 1 -P cad/split/view.py
python cad/split/package.py
```

Station centers X −62.85 and −52.15 flank the 11T spur. The two lower thrust faces allow ±0.25 mm nominal axial motion. The 3.60 mm wide caps seat at Z14.75. Each hook has 0.33 mm engagement and 0.23 mm vertical play. Outer M2×6 screws at Y −10.35 have 4 mm engagement in 5 mm deep pilots. Install before the motor.

The screw sweep bounds a 4 × 2 mm cylindrical head at radius 4.35 with a cylinder of radius hypot(6.35, 2). Floor relief radius 7.20 leaves 2.80 mm of deck at the center. Tests use nominal shaft centers and ±0.20 mm front axle travel. The motor checks cover the pinion, hub, flange with ±0.25 mm axial allowance, front face against the plate and full can against caps. They exclude latch stresses, hardware variation and runout. [Results](../../evidence/snap.txt)
