# V41 exterior review only

Use the root build dependencies and V36 wheel files. From the repository root run

```sh
mkdir -p build/m41
cp build/m36/{rim,tire,front-tire}.stl build/m41/
sh cad/study41/run.sh .24 1
python cad/study41/measure.py
python cad/study41/inspect_nose.py
sh cad/study41/review.sh /path/to/1920x1280-side-photo.png /path/to/front-frame.png /path/to/489x1200-plan.png
```

Build study40 first for the optional side overlay and regression test. The final command is optional. Keep the original reference and derived comparison private. The rendered side and quarter views need no photo. The hand trace uses wheel centers at image columns 457 and 1437, road row 1035 and a 139 mm wheelbase. Perspective and landmark estimates affect the comparison.

The supplied overhead photo sets the hood and windshield relationship. The supplied [walkaround](https://vimeo.com/1082595565) frame sets the front view. Compare the cone, low wings, oblique cut, planar rotor and spinner in the same mesh. Camera matching is approximate. The radial vanes are nominally 0.38 mm wide before sampling at 0.24 mm. Inspect small features at print resolution before manufacturing. See specs 02–05 for the dimensions.

Render the wheels and shell alone. Stock drive supports enter the new throat and the center plate recess has been locally closed to keep the intake floor intact. The existing chassis will not fit. The inspection script detects plate vertices within a conservative geometric envelope and checks mesh connectivity. It is not a full interference or print test. Motor, plate and support layout are deferred until exterior approval.

The lowered study ceiling prevents the equipment void from opening into the two channels. The local cap reduces headroom by up to 6 mm and needs review during mechanical design. The surface probe covers both channels between X −71 and −12 in quarter-millimeter increments. It cannot establish minimum wall thickness.
