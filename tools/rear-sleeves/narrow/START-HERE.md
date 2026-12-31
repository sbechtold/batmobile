# Rear I • narrow V175 wheels only

Print one copy of the plate, or two Sleeve-I STLs and one Hex-I STL. This trial uses H's assembly order with the E chassis, F caps, two MR106ZZ bearings, the original V106 bicone, V102 compound and original spring. Do not use the wider V174 rims. Measure the rim itself if unsure. The V175 rim is 14 mm wide, tire 14.72 mm. The earlier 16 mm rim would overlap the new sleeve.

## Print and fit

Use the H settings at 100% scale. PETG, solid, four walls and 0.10–0.12 mm layers. Keep sleeves vertical with sockets down, and bar flat with pocket up. Inspect the short bridges in slice preview and clear any first-layer flare. Confirm the sockets slide on the hex and both bearings slide on from the wheel ends.

With power disconnected, put the original headless M2×3 locator through the V106 hub into the shallow pocket. The shorter end of the 34.20 mm bar faces the straight cap. Pocket center is 13.577 mm from that end. Set the screw lightly below the hub surface. The tapped gear holds the screw. Do not drill the bar. Put one V105 cup against the long hub with its opening facing the spring. The other end of the spring bears directly on the sleeve. Use no second cup. Leave both sleeve sockets free to slide. Reuse the original M2×6 wheel screws.

## Check the changes separately

1. Fit the I sleeves with the H bar if available. The round barrels end 0.15 mm before the seated rims instead of 2.40 mm. Check that the rims seat without rocking. Turn the wheels by hand with the shell installed and the car resting on its wheels. Watch the bearing housings, hex joints and rims to isolate any remaining play. The longer barrel reinforces only the exposed wheel hex.
2. Test the I bar. The locator moved 0.050 mm toward the compound gear. Gear position under spring bias is nominally +0.475 mm with the locator centered. Travel is 0.30 mm with the bearings seated outward, 0.20 centered. Check that pressing the gear toward the spring and releasing it returns the gear smoothly. With the motor disengaged, hand-turn the compound in both directions for ten turns and check for tight spots, skipping or lifting. If it binds, return to the H bar. If it skips, check for motion of the compound under its cover and mark the teeth to inspect contact. Do not power a binding drive.

## Limits

The extreme simulated tooth gap is only 0.019 mm with the locator at its forward limit. Print variation could exceed the change. A larger +0.10 mm increment produced tooth interference at the forward limit. No physical load, strength or slicing check has been performed.

Source 9ab605842b757be9e7ed0447927cf72be9a1d0d8. Prepare the E inputs including V174 ZIP and trial/data. Run narrow/build.py with stdout redirected to narrow/checks.txt, then narrow/package.py.
