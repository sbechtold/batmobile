# Wide-tip 10T and 18T pair

Use the pinned environment from the repository root. The original compound STEP supplies the motor-side spur and shaft. The original assembly STEP Z10 datum is retained. Install at Z13. Print the upright STL files.

```sh
python cad/wide10/build.py
python cad/wide10/check.py
python cad/wide10/roll.py
python cad/wide10/compare.py
python cad/snap/build.py
python cad/snap/check.py
blender -b -t 4 --python-exit-code 1 -P cad/snap/view.py
python cad/split/check.py
blender -b -t 4 --python-exit-code 1 -P cad/wide10/view.py
blender -b -t 4 --python-exit-code 1 -P cad/split/view.py
python cad/split/package.py
```

With the V36 shell in build/m36, run `python cad/wide10/shell.py` and the V36 packager. [Validation](../../evidence/wide10.txt) covers five axial positions, 72 half-degree samples per 36° tooth period, and deliberate ±4° output offsets to check that the flanks intercept relative motion. The [dual-hook cover and plate](../snap/README.md) are checked against full swept cones.

The contact comparison holds the input at one-degree increments and searches for first mesh intersection in one output direction, from the nominal synchronized phase. It assumes monotonic contact in that short interval. This is a geometric proxy only. Actual backlash, vibration, radial journal play, material deflection, wear and torque require printed tests. The V50 study is outside the production clearance check.
