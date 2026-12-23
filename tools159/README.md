# V159 intake shell study

Based on main 2a678414e4fb40f78ad3c38e95680f1950f3ad2e. Reuse the same V157 blank as V158 to replace the enclosure without stacking two rims. Compare directly against V158. The supplied bare shell photo guides the shape. Dimensions are model choices in mm.

The lower intake now rolls down to the bed in one profile. See sections.txt for front reach by height. The center section no longer has a second peak near Z3. Subdivide and smooth the inner fender junctions and hood shoulders locally. Keep the turbine, stays, lamps, hood slots, insert areas and chassis seats fixed.

The changed triangles include edge vertices shared with unchanged regions. The nearest vertex restricted to the changed records can be 0.9994 mm away on reflection because the two triangulations differ. The maximum distance from those reflected V159 vertices to the full surface is 0.0101 mm rounded up. See results.txt and fit.txt. Chassis distances there are samples. Solid intersection tests passed for the V124 chassis and four padded tire envelopes.

Blender detected one inherited rear underside intersection near (80.67, −23.92, 2.34), remote from this edit. Review that area, intake overhang supports and bed contact in the slicer. Physical printing and assembly remain untested.

## Rebuild

From the repository root with the prior STL inputs in out/ and the V124 fit inputs used by check.py. Use Python with numpy, scipy, trimesh, vtk, shapely, triangle and manifold3d, plus g++, Blender 4.3.2 and ImageMagick. See results.txt for inputs and output hashes. Render and Blender file hashes may vary.

```sh
python tools159/build.py
python tools159/fair.py
python tools159/check.py
python tools159/fit.py
python tools159/sections.py
blender -b -t 6 --python-exit-code 1 -P tools159/model.py
bash tools159/preview.sh 158 159
```
