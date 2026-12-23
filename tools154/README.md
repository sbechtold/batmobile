# V154 • Front fascia and intake

Shell study based on V153 at 79d979cf5143ebb903fdacf7790875be80ec2a13. Keep the current chassis and mechanical parts. Use millimeters.

## Sources and choices

Use the supplied S341 walkaround frame at 00:21 and the front view of the black replica on gravel for the rolled lip, lower taper, open channels and narrow lamps above the lower return. Check the S341 front quarter photo at 00:41 for the curve into the side. Those times refer to screenshot filenames. The photos show two upper braces. The requested inverted Y takes priority here, with one upper brace and two lower braces 120 degrees apart. Dimensions are scaled design choices. Private images stay outside the repository.

## Geometry

Reconstruct the intake with 600 angular samples and a swept axial profile. Join the existing throat behind the lip and fade into the original boundary. Rebuild the lamp surround and lens as one continuous skin per side with a recessed border up to 1.16 mm deep. Round the lower return beneath the existing three side slots. Reflect both front pods across Y=0. The three rounded stays are about 1.04 mm wide at the narrowest station. They land on the collar and outer ring and extend into the casing. The union splits faces at the attachment points. No reshaping of the blade faces or spinner, no change to the hood panels, wheel openings or rear body.

## Validation

See [results](results.txt) for the mesh comparison, mirrored surface samples, connected volume, chassis clearance, four tire sweeps with 0.5 mm padding and Blender BVH checks. Different triangulations at the spoke intersections produce different vertex spacing. The reflected vertex to opposite surface distance measures geometric agreement. The existing underside overlap near (80.67, −23.92, 2.34) mm is outside this edit. Check supports inside the intake and preview the recesses and underside in the slicer. No physical print has been tested.

## Rebuild

Use the V153 Python environment with triangle installed, Blender 4.3.2 and ImageMagick. Put V153-shell.stl and V124-chassis.stl in out/. The intermediate front154.stl precedes the spoke union. Restore unchanged triangle order, then ease new contact vertices by at most 0.0018 mm to avoid near-collinear intersections at the spoke joints. Lock donor vertices and limit orientation changes to the five folded slivers with original area below 0.0000001 square mm. The comparison shows V153 on the left.

```sh
python tools154/build.py
python tools154/stays.py
python tools154/order.py
python tools154/fillet.py
python tools154/check.py
python tools154/detail.py
blender -b -t 8 -P tools154/model.py
bash tools154/preview.sh
```
