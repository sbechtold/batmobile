# V144 • Taillight surrounds

Replace only the V143 shell. In [Mecum’s 1989 Batmobile gallery](https://www.mecum.com/lots/1144589/1989-batmobile/), exterior views 5 and 3 show the stacked lamps sitting close to a common rounded corner. The inner edge turns down beside the recessed exhaust panel. The rear three-quarter view shows the outer shoulder flowing forward into the body. These are visual references. Radii and depths are estimated from the photos.

The spline loft carries the skin around the two lamp roots and fills the step beside the exhaust panel. The join is relaxed locally before reflection across XZ. At Y39.037 and Z8.046 the skin between the lamps now reaches X107.769, about 3.03 mm farther aft. The lamp barrels are less exposed. The optics, plate, exhausts, fins, deck and forward quarter are retained. All vertex changes are aft of X97.28, outside |Y|30.83 and below Z18.56 mm.

See [rear depth samples](sections.txt) and [checks](results.txt). The STL is watertight. Blender still reports the pre-existing underside intersection near (80.67, −23.92, 2.34), outside the edited region. Inspect that spot and the curved undersides of the new surrounds in the slicer before printing. No physical print test.

## Rebuild

Use out/V143-shell.stl from the previous revision add19d4472d73285e761dd90e2519c222ed0023b. Run python tools144/apply.py with NumPy for a byte-exact rebuild. For design changes, run python tools144/body.py then python tools144/check.py with SciPy, trimesh, manifold3d and out/V124-chassis.stl. The first command generates one side only. The second mirrors the patch, restores untouched records, checks fit and regenerates the compressed delta. Update the pinned output hash after a design change.

Run python tools144/profile.py with VTK to compare both sides on a 0.125 mm grid. Run blender -b -P tools144/model.py to create the Blender model and report BVH intersections. Use bash tools144/preview.sh for rear and oblique comparisons with Blender and ImageMagick.
