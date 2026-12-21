# V26 hood and rear contour

Run from the project root with the pinned environment, Blender 4.3.2, DejaVu Sans for the graph and ImageMagick for the sheet.

```sh
python tools/rebuild.py shell --check
python cad/detail26/check.py build
python cad/detail26/sections.py build
blender -b -t 6 --python-exit-code 1 --python cad/detail26/intersections.py -- build/v26-assembly.stl
blender -b -t 6 --python-exit-code 1 --python cad/detail26/render.py -- build
sh cad/detail26/sheet.sh build
```

Print build/Batmobile-V26-shell.stl at 100% mm, underside down. Review supports around the intake lips, fins, cockpit and turbine before printing. Try 0.12 mm layers for the vanes. Assembly-coordinate files are for testing.

The V25 generator runs again with --bare-hood to skip its center ornament and retain the side ducts, turbine and fender vents. profile.py rounds the hood across the car and carries the roof intake into the deck using a single longitudinal radius. The vent banks move with the deck. sections.py compares real STL sections at equal horizontal and vertical scale within each panel. The 193 mm radius is a styling choice inferred from the requested curve. The 0.10 mm criterion tests fidelity to that chosen arc, not accuracy to a full-size car.

The 0.30 mm fit grid uses the same hardware proxies as V25 including the earlier gear envelope. Check real hardware, wiring and support access separately. Local overlap checks and section tests do not establish a universal minimum wall thickness.
