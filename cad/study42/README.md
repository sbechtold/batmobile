# V42 exterior review only

Use the root build dependencies and V36 wheel files. From the repository root run

```sh
mkdir -p build/m42
cp build/m36/{rim,tire,front-tire}.stl build/m42/
sh cad/study42/run.sh .24 1
python cad/study42/measure.py
python cad/study42/inspect_nose.py
sh cad/study42/review.sh /path/to/489x1200-plan.png
```

Build study41 first to provide the baseline shell and high.png. Run both builds with the same sampling interval. The last command uses a private 489 by 1200 overhead photograph. Keep comparisons containing photos out of the repository.

The two boundaries spread from Y ±13.55 at X −77 to Y ±19.35, then run parallel from X −31.5. The center arc opens across the wider section. Join the wings along a 7.4 mm transition on each side. Fade into the unchanged windshield region. Compare matching cameras and check the center-to-wing height samples in the inspection report. This study retains the V41 turbine, nose length, wheel proxies and aft features.

Render the wheels and shell alone. Stock drive supports enter the new throat and the center plate recess has been locally closed to keep the intake floor intact. The existing chassis will not fit. The inspection script detects plate vertices within a conservative geometric envelope and checks mesh connectivity. It is not a full interference or print test. Motor, plate and support layout are deferred until exterior approval.

The lowered study ceiling prevents the equipment void from opening into the two channels. The local cap reduces headroom by up to 6 mm and needs review during mechanical design. The surface probe covers both channels between X −71 and −12 in quarter-millimeter increments. It cannot establish minimum wall thickness.
