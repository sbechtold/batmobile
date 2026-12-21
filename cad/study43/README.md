# V43 exterior review only

Use the root build dependencies and V36 wheel files. From the repository root run

```sh
mkdir -p build/m43
cp build/m36/{rim,tire,front-tire}.stl build/m43/
sh cad/study43/run.sh .24 1
python cad/study43/measure.py
python cad/study43/inspect_nose.py
sh cad/study43/review.sh /path/to/489x1200-plan.png low.png sweep.png edge.png
```

Build study42 first to provide the baseline shell and high.png. Run both builds with the same sampling interval. The last command uses a private 489 by 1200 overhead photograph and three private walkaround frames ordered from side to front. Camera angles and the nominal 4.93 px/mm reference scale are approximate. Keep comparisons containing photos out of the repository.

Use a widening center section ending at parallel shoulders 38.5 mm apart by X −49.5. Check the transverse arc under the windshield and the three longitudinal lines running up the shoulders. The latter measure the largest change between two adjacent rise/run values in 0.25 mm steps over X −101 to −79. They do not measure the whole surface or error relative to a calibrated scan. Keep the V42 glass, rear body and drive datums.

Render the wheels and shell alone. Stock drive supports enter the new throat and the center plate recess has been locally closed to keep the intake floor intact. The existing chassis will not fit. The inspection script detects plate vertices within a conservative geometric envelope and checks mesh connectivity. It is not a full interference or print test. Motor, plate and support layout are deferred until exterior approval.

The lowered study ceiling prevents the equipment void from opening into the two channels. The local cap reduces headroom by up to 6 mm and needs review during mechanical design. The surface probe covers both channels between X −71 and −12 in quarter-millimeter increments. It cannot establish minimum wall thickness.
