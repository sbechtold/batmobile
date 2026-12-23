# V162 • Cone seam and inner shoulder bevel

Baseline main d6683cdd665af41433bc3f0f1b6447f4c60741cc. Use the V162 shell with the V160 chassis. No hardware change.

The supplied bare-shell photo shows a distinct upper cone junction beneath the swept slots. The oblique slicer image identifies the widening of the shoulder highlight as it passes the intake. Work in a projection facing the nose and hood so the edge can be followed continuously toward the lights. Use a common 0.86 mm radius circular fillet in transverse sections with tangent straight extensions. Vary the wall angle along the existing fender and ease back into the original surface above each lamp. Reduce the broad crown and recess a curved seam along the top of the cone. The nominal seam profile is 0.72 mm wide with a 0.33 mm cut plus a shallow shoulder taper. Dimensions are model choices from the photographs.

The selected surface is a single connected patch. Preserve its original boundary and copy every unselected STL record verbatim. Preserve the turbine, spokes, headlights, lower channels, outside fender profiles, hood vents, cover panels, cockpit and mounts. The mirrored profile follows the existing boundary on both sides.

## Verification

See results.txt for the record count, input and output hashes, reflected vertex distances, thickness sampling, full chassis fit and four padded tire sweeps. The seam thickness samples follow the projection direction and are local checks. Use the 0.0001 cubic mm intersection tolerance for assembly. The three unchanged Blender overlap flags at X −55.7, Y 42, Z 0 are outside the patch. Inspect the seam and bed contact in layer preview before printing. No physical print test.

## Rebuild

Place V161-shell.stl and V160-chassis.stl in out/. Use Python with numpy, scipy, triangle, shapely, trimesh, vtk and manifold3d plus Blender 4.3.2 and ImageMagick.

```sh
python tools162/build.py
python tools162/check.py
blender -b -t 6 --python-exit-code 1 -P tools162/model.py
bash tools162/preview.sh 161 162
```
