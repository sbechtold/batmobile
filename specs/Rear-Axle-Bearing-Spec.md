# Batmobile rear axle • MR106ZZ sleeve prototype

**Design draft • December 25, 2026 • Resume Monday, December 28.** No production parts have changed. Start with two bearings, a caliper, a spare wide rear rim and the existing rear gear set. Measure the parts before choosing the shoulder diameter or printing a chassis.

![Proposed end screw and bearing seat](Rear-Axle-Retention.png)

## Preferred layout • slide-on sleeve caps and recessed bearing pockets

Use one removable sleeve and shoulder printed as a single sliding cap per side. Keep that rotating part separate from the stationary chassis bearing cap. Use the existing M2×6 wheel screw at each outside axle end as the retaining screw. This assumes an axial screw through the rim. No radial screw goes into the thin sleeve.

1. Slide the bicone gear and spring hardware onto the bare hex axle while both ends are open.
2. Slide each bearing over the short inboard end of its sleeve until the inner ring meets the shoulder. Slide the two sleeve assemblies onto the shaft from opposite ends.
3. Drop each outer ring into a recessed seat in the chassis. Use locating lips on both axial sides of the outer ring and a removable upper cap to prevent lift. Start from a nominal Ø10 × 3 pocket. Tune pocket diameter and width on a split test block. Relieve both faces around the rotating parts. The stationary seat must clear the shoulder, inner ring, sleeve and shields through full travel.
4. Fit the wheels and tighten the two outside screws into the axle ends. The screws retain the rims, the rims trap the sliding caps, and the opposed shoulders stop the axle from drifting. Keep a small amount of movement so tightening the screws cannot squeeze the bearings.

**Bench proof** — With both outside screws snug, push and pull the axle in both directions. Watch the outer rings stay seated while the shaft and inner rings turn together. Verify that neither sleeve can escape, that the shoulder clears the shield at each stop and that the screws stay seated after repeated reversals. If the wheel screws must be loosened for free rotation, correct the spacer lengths or pocket alignment.

## Monday bench sheet

Record actual dimensions in millimeters. Label the two bearings L and R and keep the same pair through testing.

| Check | Left | Right | Decision |
|---|---|---|---|
| Bearing OD and width | ____ | ____ | Expect 10 × 3. Use measured widths in the stack below. |
| Bore and sleeve slip fit | ____ | ____ | Expect 6. Check with a known shaft or printed gauges. Do not force the bearing. |
| Usable inner-ring face OD, bore chamfer and shield clearance | ____ | ____ | Identify the flat rotating land with magnification. A shoulder must touch only this land. |
| Wheel seating face from centerline | ____ | ____ | Nominal 31.00. Seat both wheels with the intended M2 screws. |
| Bearing outboard inner-ring face from centerline | ____ | ____ | Nominal 16.50 in the proposed fixture. Measure after seating caps. |
| Shoulder-to-wheel length | ____ | ____ | Start at 14.35. Recalculate from actual face positions. |
| Total axle end play, both screws snug | ____ | — | Target 0.30 overall. Accept 0.20–0.40 if the drive stays free. |

**First print** — Make short PETG sleeve coupons with a 4.30 across-flats hex bore and 5.90, 5.95 and 6.00 outside diameters. Use the intended H2D nozzle, material, orientation and compensation. Measure each at several angles. Choose the closest freely assembled fit that turns the inner ring without visible rocking or slip. If none works, adjust and retest. Check the hex fit separately on a 4.00 across-flats printed sample. Inspect sliced corners for gaps and test for splitting. Print a shoulder sample only after measuring the inner ring. Use a removable witness mark to check contact and spin by hand.

## Objective and locked interfaces

The car slows under body weight and ran worse with V175 narrow wheels. Bearing drag, shaft deflection, gear preload and tire contact remain possible causes. Compare under equal load before claiming a fix.

- Use the [V174 kit](https://github.com/sbechtold/batmobile/releases/tag/v174) with V160 chassis as the reference. Restore V118 wide 16 mm rims and V122 30.25 mm rear tires, 16.72 mm overall width. Keep the approved shell, wheel openings, wheel locations, ground clearance, motor position, front axle and gear ratio unchanged.
- Prototype components 11 and 13 on the rear only. Use two uxcell MR106ZZ double-shielded bearings, two mirrored printed sleeves and one continuous printed PETG hex axle. Retain the V106 14T bicone gear, V102 compound, V105 spring seats, spring and wheel hardware. No steel shaft or separate shaft collars planned.
- Keep the 86 mm axle, 4.00 hex across flats, 12 mm nominal engagement per rim, Ø1.65 × 5.5 pilot in each end and two recessed M2×6 wheel screws. Replace both Ø3.6 journal necks with uninterrupted hex. Keep the locator pocket at Y = −3.848 for the M2×3 headless screw. Verify actual screw engagement and rim seating without bottoming.
- Rear axis X = 66.88, Z = 10.125 above shell underside, or Z = 15.125 in the road-based assembly. Y = 0 is the vehicle centerline. All stations below use absolute Y on either side unless signed.

## Retention geometry

The hex transmits torque. The wheel screws seat the rims against the shaft ends. Each rim traps its sleeve from the outside. Each integral shoulder limits inward movement against the outboard face of the rotating inner ring. Together the two sides limit axle travel. The bearing caps capture the stationary outer rings. Leave the shields clear and avoid bearing preload.

| Feature | Proposed nominal position or size |
|---|---|
| Bearing centers | Y = ±15.00, each spanning 13.50–16.50 |
| Sleeve inboard tip | 13.00, projecting 0.50 beyond the bearing toward the center |
| Sleeve barrel | Ø6 nominal through the bearing and shell. Hex bore 4.30 across flats as a trial. |
| Shoulder contact face | 16.65 with the axle centered and sleeve seated against the wheel |
| Shoulder diameter and thickness | Open until measured. Allow for chamfer, runout, shield and cap clearance. |
| Sleeve outboard end | 31.00 at the rim contact face |
| Revised sleeve length | 18.00 overall, including 14.35 from shoulder face to rim |

**Correction to the earlier illustration.** The 17.60 sleeve ended at 30.60 and left 0.40 to each rim. The revised 18.00 starting length closes that gap. The shoulder-to-rim length controls travel. A loose sleeve can float within the available clearance. Do not assume a 0.15 gap on each side under spring load.

For each side, subtract the outboard bearing face station and half the desired total travel from the rim station. Nominally, 31.00 − 16.50 − 0.15 = 14.35. Check both sides together. The distance between the rim faces minus the span across the bearing outermost inner-ring faces minus both shoulder-to-rim lengths gives total end play. Increasing both sleeve contact lengths by 0.05 reduces total play by 0.10. Tune the printed lengths with the wheel screws fully seated.

At Ø6 with a 4.30 hex opening, minimum theoretical corner wall is about 0.52 mm. A loose hex sleeve may add little bending stiffness. Check runout, relative slip, wall integrity and loaded deflection. Reject the sleeve if it cracks, rubs the shield, walks, or binds. If the inner ring has insufficient usable land, pause and revise retention before continuing.

## What fits today

Reference [main at 165bd81](https://github.com/sbechtold/batmobile/tree/165bd81ceb8678e326b764c3c6fff7f0c2ccde50). Checked both sides of the V174 shell STL and the V174 Blender assembly at the original rear axis. The checks use radial envelopes against clipped mesh triangles, with ±0.20 axle movement allowed for the sleeves. Results are nominal clearances in mm.

| Check | Both sides | Interpretation |
|---|---:|---|
| Ø6 sleeve over stations 12.80–31.20 | 0.317 | Minimum radial shell gap |
| Vertical shell installation over sleeve | 0.294 | Allow for print error, eccentricity and surface roughness |
| Ø10 bearing at 13.50–16.50 | 4.308 | Shell clears the bearing |
| Ø8 shoulder envelope at 16.45–17.90 | 3.915 | Shell clearance only. Ø8 is a test envelope, not the specified shoulder OD. |
| Existing V160 saddle and cap | −3.00 | Redesign both halves for the bearing |
| Existing cap screws | −1.90 | Move both screw paths at each rear mount |

The shell clears the proposed envelopes. The existing chassis cannot accept this assembly. These checks do not certify the new cap, driver access, spring support, shoulder contact or loaded rotation. Preserve the shell. If clearances fail, change internal components and repeat the checks.

## Build and test sequence

1. Record a baseline using the wide wheels. With power disconnected, compare rolling drag under the same load with the shell installed and with equivalent weight on the bare chassis. Check tire witness marks. Disengage the motor for free-rotation tests.
2. After coupon tests, adapt the V174 rear-drive jig for split bearing seats and relocated screws. Capture the outer rings without distorting them. Provide a recess for the shoulder and verify screw heads, tools, compound gear, cover and chassis floor clear through the entire travel. Preserve the negative-Y spring seat reaction face near −12.40. Check that the sleeve tip cannot foul the spring cup.
3. Install the V106 gear on the bare axle first, long hub toward negative Y and steep face toward the compound. Seat the locator below the hub surface. Install the V105 seats and spring on the negative-Y side with pockets facing each other. Preserve the original 5.50–5.90 spring working space across travel and check for coil bind.
4. From the inboard tip of each sleeve, slide the bearing up to its shoulder. Slide the two assemblies onto the hex from opposite ends, bearings toward the center. Seat them in the split mounts. Snug caps evenly. Fit both rims with the existing screws. Verify that the wheels seat independently of the bearing stack.
5. With power disconnected, measure total travel against a fixed reference. Turn the compound ten revolutions each way at both limits. Expect five axle revolutions, no hard spots, gear lift, skipping or shield drag. Recheck with motor fitted. Verify the spring can bias the axle without binding.
6. Only after the jig passes, build the revised chassis and rerun full interference and shell installation checks. Bolt down all six shell mounts. Repeat the loaded roll and compare timed runs on the same surface with the same battery, wheels and weight. Inspect the sleeves and check end play again after running.

**Release gate** — Record measured fits, selected coupon, retention dimensions, rolling results and any rubbing before promoting the design. Keep the approved body untouched. Publish replacement parts only after the physical checks pass.

## Reproduce the reference checks

Place the unchanged Batmobile-V174-Complete.zip, its extracted Full car assembly.blend and the repository script tools/rear-sleeves/check_rear_sleeves.py in the same working directory. Run with Blender 4.3.2.

```sh
blender -b "Full car assembly.blend" --python-exit-code 1 -P check_rear_sleeves.py
```

The script checks the shell hash and both sides against the measurements above. It intentionally reports the old mount collisions. A separate check of the revised mounts will be needed after design.
