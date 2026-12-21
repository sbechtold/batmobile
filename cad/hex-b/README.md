# Hex B rebuild

From the repository root with the pinned environment, run

```sh
python cad/flat29/wheels.py
python cad/hex-b/build.py
python cad/hex-b/check.py
python cad/hex-b/package.py
```

The V29 wheel parent and the archived V8 gear input supply the exteriors. Compare the local outputs with the checked-in [print parts](../../print/hex-b/PRINT.md). STEP timestamps and ZIP metadata can vary. Run the V36 packager after changing the checked-in parts. The historical shell pipeline uses the previous axle envelope, which bounds the 4.62 mm shaft across corners. The new checks cover the actual plate, fastener access, hub and spacer clearances. They do not model backlash or torque.
