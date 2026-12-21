# Matched 5T and 9T bevels

Use the pinned environment from the repository root. The original compound STEP supplies the motor spur and shaft. The new gear pair has straight tapered teeth with broad crests. At the narrowest modeled sections the chord across a crest is 2 × 2.20 × sin(14°) on the pinion and 2 × 4.08 × sin(6.1°) on the ring. Their 5/9 speed ratio equals 10/18. No tooth load or lifetime rating is implied.

```sh
python cad/coarse/build.py
python cad/coarse/check.py
python cad/coarse/roll.py
python cad/split/check.py
blender -b -t 4 --python-exit-code 1 -P cad/coarse/view.py
blender -b -t 4 --python-exit-code 1 -P cad/split/view.py
python cad/split/package.py
```

With V36 shell inputs run `python cad/coarse/shell.py` and the V36 packager. [Results](../../evidence/coarse.txt) include the STL roll check at 0.5° steps across a 72° repeating pitch and five axle positions. Intersections at deliberate ±6° wheel offsets test whether the teeth intercept that much relative rotation. They do not measure backlash, simultaneous radial bearing play, elastic deflection or torque. The STEP compound keeps its original shaft Z10 datum. Install at Z13. Use STL for supplied print orientations.
