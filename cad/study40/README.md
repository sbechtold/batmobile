# V40 exterior review only

Use the root build dependencies and V36 wheel files. From the repository root run

```sh
mkdir -p build/m40
cp build/m36/{rim,tire,front-tire}.stl build/m40/
sh cad/study40/run.sh .24 1
python cad/study40/measure.py
python cad/study40/inspect_nose.py
sh cad/study40/review.sh /path/to/1920x1280-side-photo.png /path/to/front-frame.png
```

Build study39 first for the optional side overlay and regression test. The final command is optional. Keep the original reference and derived comparison private. The rendered side and quarter views need no photo. The hand trace uses wheel centers at image columns 457 and 1437, road row 1035 and a 139 mm wheelbase. Perspective and landmark estimates affect the comparison.

The supplied head-on view and the 10.6 and 15.6 second views of the [walkaround](https://vimeo.com/1082595565) informed the recessed rotor, the small difference between the crown and shoulders and the rounded transitions on either side. Six photo landmarks drive the front profile. These are approximate design targets. Retain the V39 overhang and extend the cylindrical crown toward the cabin. The revised throat tapers below the smaller, elevated 40-vane rotor. The vanes are styling features and may need a print-specific revision. The wheelbase stays at 139 mm. Length follows the shortened overhang.

Render the wheels and shell alone. Stock drive supports enter the new throat and the center plate recess has been locally closed to keep the intake floor intact. The existing chassis will not fit. The inspection script detects plate vertices within a conservative geometric envelope and checks mesh connectivity. It is not a full interference or print test. Motor, plate and support layout are deferred until exterior approval.

The lowered study ceiling prevents the equipment void from opening into the two channels. The local cap reduces headroom by up to 5 mm and needs review during mechanical design. The surface probe covers both channels between X −71 and −43 in quarter-millimeter increments. It cannot establish minimum wall thickness.
