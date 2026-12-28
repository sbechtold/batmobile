# MR106ZZ rear axle • Trial A

**Bench prototype, December 28, 2026.** For the existing V174 car, original wide rear wheels, PETG axle and two MR106ZZ bearings. Keep your existing car intact until the trial passes. The 3MF files contain models. Select your H2D and filament settings, slice and inspect the toolpaths. No physical test or slicer verification has been completed.

## 1 • Choose a sleeve and check your screws

Print 01 Fit first in PETG, 100% scale, 0.12 mm layers, 0.4 mm nozzle, solid, no supports. Keep track by the bumps on each base. Allow the parts to cool.

| Bumps | Tall journal | Matching trial plate | Short countersink opening |
|---|---|---|---|
| 1 | 5.90 mm | Rear-Trial-5.90.3mf | 3.8 mm |
| 2 | 5.95 mm | Rear-Trial-5.95.3mf | 4.2 mm |
| 3 | 6.00 mm | Rear-Trial-6.00.3mf | 4.6 mm |

Slide each bearing on from the free end. Check again with the 4 mm test bar inserted. Pick the closest sliding fit that turns the inner ring without rocking, splitting, binding or forcing it. Confirm the same size works on both bearings. The dot count on the screw gauge is independent of the journal choice.

Check all three M2×6 countersunk screws. The seats assume a 90° cone, 4.00 mm head diameter and 6.00 mm overall length including the head. Measure actual hardware. Support the short coupons off the table and rest the screws in the openings without tightening. If the 4.2 mm seat will not sit flush, the screw rocks, the hardware exceeds the modeled envelope, or none of the journals works, stop and revise the design. Do not drive a long screw into the old hub, drill through the shaft or grind the shell.

## 2 • Print one bench plate

Choose one 02 H2D plate. Alternatively use the 02 individual STLs for exactly these quantities. Do not print both routes.

| Part | Quantity | How to identify it |
|---|---:|---|
| Rear test jig | 1 | Short section of the revised chassis |
| Rear axle | 1 | 86 mm long with three radial pilot holes |
| Bicone | 1 | 14-tooth gear with a raised screw seat |
| Stepped sleeve | 2 | Both the same size, 4.30 mm hex socket |
| SpringCap | 1 | Wider cap with symmetrical ears |
| DriveCap | 1 | Offset ear by the compound gear |

Use PETG at 100% in the supplied orientations. Use 0.10–0.12 mm layers, at least three walls and solid small parts. Keep the axle flat, the bicone long hub down and the sleeves upright. Review narrow walls around each bore and countersink. Use localized removable support where needed under the sleeve steps, cap ears and gear overhangs. Keep the bores and gear teeth clean. A small external brim can help the sleeves. Avoid automatic scaling and avoid fusing touching objects. Clear burrs without enlarging the seats.

**Reuse** the V102 compound, snap cover, two V105 cups and original spring, two V118 16 mm wide rims and V122 rear tires. Folder 04 is only for missing parts. Use PETG except for the snap-on TPU tires. Original wheel hardware and all front parts remain unchanged.

**Hardware** — Two MR106ZZ 6 × 10 × 3 mm bearings, three M2×6 countersunk screws for the axle, four original M2×8 bearing cap screws, two original M2×6 cover screws, two original M2×6 wheel screws and the existing compression spring (nominal 6 mm OD, 0.5 mm wire, 7 mm free). No additional collars. Keep the original cap and wheel head styles.

## 3 • Assemble on the jig with power disconnected

1. Identify the axle end closest to the off-center gear pilot. This is the spring side. Keep the three radial pilot holes facing up. Fit the gear first with the long hub toward the spring and the teeth facing the compound. Align the countersink with the center pilot. Use one new M2×6 screw. Start by hand and stop if resistance rises before seating, plastic bulges or the screw bottoms. The seat is deeper than the old locator.
2. From the spring side slide on a cup, the spring and the second cup, with the pockets facing one another. The outer cup bears against the stationary spring-side mount. Check that it can move without catching a sleeve tip or shield.
3. Slide each bearing over the short end of its sleeve up to the shoulder. The shoulder must touch only the rotating inner ring. Check with a witness mark. Stop if the shield rubs. Slide the two assemblies onto the shaft, bearings toward the center. Line up the two remaining radial pilots, seat the other two new screws individually and verify both collars stay put. Each countersink has an open side for head clearance. Inspect for cracking, rocking, slip and head overhang during rotation. The cross holes determine the travel. Never loosen the screws to set play.
4. Lower the assembly into the jig with the spring on the symmetrical side. Seat the outer rings fully against the inboard stops. The pockets are open outboard to clear the revolving heads. The sleeves limit outward movement. Do not run if an outer ring walks or rocks. Install the matching caps with two original M2×8 screws each. Tighten evenly until seated. Verify both rings remain square.
5. Check 0.30 mm total stop-to-stop movement with a dial indicator, with and without wheels. Release to check spring return. The reference spring space is 5.55–5.85 mm. Check for coil bind, cup scoring, bearing drag and sleeve drift. Both ends should move freely through the full stroke. Stop for any drag or unexpected play.
6. Fit the compound, small bevel facing the axle, and clip the cover into place before fastening its two outer screws. Turn the compound ten times each way at each end of the stroke. Expect five axle turns without skipping, binding or lifting. Secure the jig above the bench so wheels can turn freely when fitted. Use only the original wheel screws at the axle ends.

## 4 • Hold the full chassis until the jig passes

Folder 03 contains a provisional chassis. Print one only after checking the dimensions, screw seating, retention and gear motion. PETG, underside flat, 0.16 mm layers, three or more walls, solid local regions around pilots. Transfer the original chassis components and the tested rear assembly. Keep the original V174 shell unchanged. Test with power disconnected, first with the shell off, then lower it vertically and check a full turn by hand at both stops before securing all six body screws. Stop for any witness mark or rubbing. Compare free rolling under equal load before powering. Printed strength, heat, long-term retention and vehicle speed are unverified.

## Geometry limits

The old 3.6 mm journals are replaced by continuous 4 mm hex. Sleeve pilots are 17.20 mm either side of center. Gear pilot is 3.55 mm toward the spring. Bearing centers are 14.45 mm either side, with 10.12 mm pockets. Inboard contact faces and sleeve shoulders set the nominal stroke. The partial seat and open-sided countersink need physical proof before use.

Reference checks used the approved shell and V174 assembly. The smallest radial margin in the conservative rotating screw envelope is 0.088 mm. A 6 mm neck clears by 0.317 mm installed and 0.294 mm during vertical insertion. Real print variation can consume these gaps. The gear test sampled one tooth period at three positions. Screw threads, elasticity and assembly tooling were not simulated. See Checks.txt for measurements. This trial does not replace the V174 production release.
