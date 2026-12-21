# Split bearing rebuild

Use the root pinned CAD environment. Run from the repository root.

```sh
python cad/split/build.py
python cad/snap/build.py
python cad/snap/check.py
blender -b -t 4 --python-exit-code 1 -P cad/snap/view.py
python cad/split/check.py
blender -b -t 4 --python-exit-code 1 -P cad/split/view.py
python cad/split/package.py
```

The input files in print/direct-m2 and print/hex-b are preserved as parents. Use the [snap plate and one-piece cover](../snap/README.md), both new shafts and four matching caps together. Keep the Hex B rims and use the [10T and 18T pair](../wide10/README.md) together. The test seat is a cropped front mount.

With the V36 print shell in build/m36 run `python cad/split/shell.py` to sample the vertical shell drop over the four mounts on a 0.10 mm grid. Then run `python cad/wing36/package.py` with the other V36 assets. These checks cover nominal CAD geometry. Physical verification of the journals, gear alignment, screw fit and loaded rolling remains open.
