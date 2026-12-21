# Extended compound bevel

Run from the root in the pinned CAD environment.

```sh
python cad/pinion/build.py
python cad/pinion/check.py
python cad/pinion/roll.py
python cad/split/check.py
python cad/split/package.py
```

The original compound STEP is the input. Coordinates retain the historical Z10 shaft center. Raise by 3 mm for the production assembly. The print STL is upright with the small bevel down. Reuse the 18T Hex B bi-cone. The 10T pinion spans 1.75 mm axially instead of 1.44236. Tip diameter at the large end increases from 7.20 to 7.40 mm. The taper is relieved at the narrow end and the flank angles vary along the tooth to clear the driven gear. Tooth count, shaft and motor spur remain unchanged.

The mesh check uses the output STL and actual bi-cone STL. The legacy upright STL is centered using its shaft end offset. Each 36 degree interval repeats the bevel geometry. Sample every half degree with the output following the 10/18 ratio, then offset the output by five degrees in both directions to check that the teeth would intercept relative motion. A blocked offset does not measure allowable torque or backlash. The test varies axle position along its axis only. Radial play, journal lift, combined tolerances and printed deflection require physical checks. See [results](../../evidence/pinion.txt).
