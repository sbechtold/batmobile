# H • Short sliding hex for V106

Use one 3MF plate **or** two copies of Sleeve-H.stl and one Hex-H.stl. This is a three-piece trial for the E chassis and F caps with V175 wheels. Keep both MR106ZZ bearings, both wheel screws and the V102 compound. Replace the integrated axle.

## Print

Use the calibrated PETG settings, 100% scale, 0.10–0.12 mm layers, four walls and solid infill. The 3MF contains meshes only. Leave the axle flat with the screw pocket up and the sleeves upright with their 5.50 mm deep sockets on the bed. Check the short socket roof bridges in preview. Keep support material out of the bores. Remove first-layer flare at both sockets and clear the screw pocket without deepening it. Confirm both ends of the 4.00 mm hex slide freely inside each 4.20 mm socket. Do not glue the bar into either end.

## Assembly

1. Disconnect power. Slide each bearing on from the wheel end to the flat shoulder. Use the straight cap on the spring side. Check that each inner ring turns without shield contact.
2. Use the original V106 14T and its **headless M2×3 locator**. The gear threads hold the screw. The Ø2.25 × 1.10 mm pocket in the axle receives the tip. Do not drill through it or use the M2×6 wheel screw here. Face the long hub toward the short end of the hex. Center the locator 13.53 mm from that end. Seat it lightly below the hub surface.
3. Slide **one** V105 cup onto the short end against the gear. Point its opening toward the spring. Fit the original nominal Ø6 OD × 0.50 wire × 7 mm free spring. Its other end rests directly on the short nose of the straight-side sleeve. Omit the second cup because its rim hits the E bearing housing.
4. Engage both sleeves, compressing the spring gently. Lower the two bearings into the chassis, mesh the gears and seat the caps evenly. Retain the original M2×6 screws at the wheels. See Assembly-H.png.
5. With the motor disengaged and sleeves seated outward, press the gear toward the spring and release. Check that the bar slides and returns without moving the wheels, the spring stays centered, and there is no coil bind. Measure the bar stroke relative to the sleeves. Turn the compound ten full turns in each direction for five axle turns. Check gear contact, binding, wheel rub and slipping under light resistance before power. Stop if the bar sticks, wheels walk, the screw protrudes or teeth skip.

## Fit limits

The 34.20 mm bar travels 0.30 mm with the bearing outer rings against the outer retaining lips. The 3.10 mm pockets on 3 mm bearings permit 0.20 mm centered or 0.10 mm with both rings at the inner limits. The spring biases the assembly outward. This is a conditional design target, not guaranteed physical travel. Minimum engagement is 5.20 mm. The nominal engaged tooth position is +0.425 mm relative to V106 with the locator centered and rings outward. The original locator clearance can add play.

The spring envelope gives 5.677–5.977 mm installed length with rings outward. A centered Ø5.00 mm spring bore clears the cross-corners of the bar by 0.19 mm radially. Confirm actual spring dimensions, strength, sliding friction and loaded behavior on the print. The gear sweep includes the extremes of the nominal locator play. The fixed chassis, caps, shell and bearing stations are unchanged.

Source 388cc8aef42101ea9c15645861b5af5e39408d1d. Use the E trial data, F generator and V174 release ZIP. Run floating/draw.py, floating/build.py redirecting stdout to floating/final.txt, then floating/package.py. See Checks.txt for modeled results.
