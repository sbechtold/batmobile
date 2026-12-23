# V111 • Exposed battery bucket ears

For a V109 or V110 car print just V111-battery-bucket.stl. The four 3 mm ears use the existing M2×6 screws and posts. The head sits on an open tab with a curved cutout in the wall above it. The two insert-mounted hatch screws are separate. No changes to the chassis, shell or other hardware.

## Print

Use millimeters at 100%, flat roof against the bed, open side up. For PETG and a 0.4 mm nozzle start with four walls, 0.16 mm layers and five top and bottom layers. The exposed ears project into free space in this orientation. Use local support from the build plate under all four ears and preview the first layer of each tab. Keep support out of the Ø2.32 holes. Inspect the roots for poor layer bonding. Smooth any sharp edges at the wire openings.

## Fit

1. Disconnect power. Remove the body and battery. Remove both legacy straps or the V110 bucket. Keep the four screws.
2. Fit the bucket roof up with both 7.6 mm U slots toward the motor. Lower it over the insulated wires. Keep loose leads out of the exposed screw paths. Route the long leads along the existing channels with enough slack to withdraw the snap through the bottom hatch.
3. Use M2×6 screws with heads up to Ø4 × 2 at X −43.24 and −11.24, Y ±17.1. Thread into the existing plastic posts. Start all four before snugging evenly by hand. The seats remain at Z20 above the road, giving 3 mm of nominal thread engagement. Use a straight driver that fits your screw heads. Avoid over-tightening.
4. Trial-fit the 51 × 26 × 17 pack through the hatch with terminals toward the motor. Check connector space and lead slack. Confirm the pack can come out again without removing the bucket. Secure the hatch with the existing two screws and attach the body after checking for pinches.

## Access checks

Shell off, motor and both bridges installed. At every screw, a Ø7.4 cylindrical shaft above the head clears a centered battery by 0.40 mm radially. Remove the battery for installation. A Ø8 shaft then clears the bucket by 0.446 mm radially. A Ø12 holder was checked starting 8 mm above the screw head. Keep larger shoulders above the bucket and clear of other hardware. The test uses vertical cylinders, nominal hardware and no real wiring. No tool angle, printing tolerances, torque or physical testing are included. See Views for installed, overhead and print views. Existing drive and shell projects do not include the bucket.

## Rebuild

Source e91879eb401c0b5496e839ab9dabd511364b3e25. Follow tools110 to recreate its full package and the earlier V109 inspection assembly with component meshes under out. From the repository root run the following in the same environment with Shapely 2.

    python tools111/bucket.py
    python tools111/test.py
    blender -b out/V109.blend -P tools111/scene.py
    python tools111/package.py
