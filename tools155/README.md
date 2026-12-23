# V155 • Headlight corners

Shell revision from 98e35475e4728eaf938f5b36398cbc881f9881fc. The S341 front quarter view and the replica front photo show the tops of the pods turning into the sides without the extra step in V154. Use the earlier V153 surface as the guide. The supplied screenshot also shows faceting along the inside turn.

## Repair

Keep the V154 intake, stays, rotor, hood, slots, lower outer corner correction and all mechanical interfaces. Use the original V153 triangles at the tight inner return and along the bottom of the light pods. Reconstruct the skin across the old lamp openings from the top and bottom edges. Filter small irregularities on the side while excluding the open channel beside the intake. Run 35 offset curves around each lamp to form the rounded recess. The lens face sits 0.68 mm behind the reconstructed skin. Reflect the entire repair across Y=0.

## Checks

The attached results compare oriented triangles with V154, check bounds and mirror symmetry, check for one closed volume, test the V124 chassis and run four tire sweeps with 0.5 mm clearance. Section samples compare the front surface with V153 at Y30 through Y35 every 0.05 mm at seven heights. The Blender check includes the existing rear underside overlap near (80.67, −23.92, 2.34) mm. Review this location in the slicer. No physical print test.

## Rebuild

Use the V154 environment and put the V153 and V154 shell STLs plus V124-chassis.stl in out/. The comparison reads left to right from V153 through V155. The upper row shows the outside. The lower row looks across the intake toward the headlight.

```sh
python tools155/build.py
python tools155/check.py
python tools155/sections.py
blender -b -t 6 --python-exit-code 1 -P tools155/model.py
bash tools155/preview.sh 153 154 155
```
