# V158 • Turbine enclosure

Use V157 from a0854172f78a8aa01d317e377c178a3246f2c384. Replace the shell only. The second supplied image shows a bare enclosure. It guides the lip, the short lower wall, the inset channels and the way the casing flows into the hood. Shape and depth are fitted to the existing model from this view. No scan or dimensioned drawing was supplied. The shell split across the bare body was treated as a fabrication seam and left out.

## Surface

Loft the outer rim around the existing intake center at Y0, Z17.9 mm. A sloped projection carries the surface down to the underside. Taper the lower wall into the channels on either side. Transition from the rounded upper shoulder to a more pronounced edge below it. Preserve the bellmouth inside the patch, the three stays, fan, spinner, headlight pods and the unrelated hood surface. The two channels are recessed surfaces backed by shell material. Keep the front mount axes at X −95, Y ±23 mm and use V124 without changes.

## Verification

[Sections](sections.txt) give the forward reach in mm (−X) at Y0 through Y17 in 1 mm increments, after the version and Z columns. [Fit samples](fit.txt) compare patch vertices to the V124 chassis and mount axes. The channel subset uses |Y| below 15 mm and Z from 0.5 through 6.5 mm. These distances are samples. [Checks](results.txt) include a full chassis intersection test, four tire sweeps with 0.5 mm padding, oriented triangle matching, mesh checks and the Blender intersection count. The pre-existing overlap on the rear underside near (80.67, −23.92, 2.34) mm remains. Check that area, first-layer contact and intake supports in layer preview. No physical print or assembly test.

## Rebuild

Use the V157 Python and Blender environment. Put V157-shell.stl and V124-chassis.stl in out/. In the comparison, the middle row approximates the supplied reference viewpoint.

```sh
python tools158/build.py
python tools158/check.py
python tools158/fit.py
python tools158/sections.py
blender -b -t 6 --python-exit-code 1 -P tools158/model.py
bash tools158/preview.sh 157 158
```
