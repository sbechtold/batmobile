# V110 • One-piece battery bucket

Only print V110-battery-bucket.stl if you have V109. Remove both upper battery straps and reuse their four M2×6 screws in the existing plastic posts. The six body screws and the two brass-insert hatch screws are separate and unchanged.

## Print and install

1. Print once in PETG at 100% in mm. Keep the supplied orientation with the flat roof on the bed and open side up. Start with a 0.4 mm nozzle, 0.16 mm layers, four walls and five solid top and bottom layers. Preview the short annular bridges over the recessed screw heads. Clear any strands inside the screw seats and smooth the wire edges.
2. Disconnect power and remove the shell. Fit the empty bucket with the flat roof up and the U slots toward the motor. Lower the slots over the insulated leads. They open downward so you can route one lead on each side without threading the snap through a hole. The slots are 7.6 wide with rounded crowns. Route the switch leads along the existing channels. Leave the snap accessible through the underside and enough slack for a swap without pulling on the wires. Verify the leads clear the motor, posts and the hatch.
3. The four seats are at X −43.24 and −11.24, Y ±17.1. Use a straight driver that fits the 4.8 diameter recesses, screw heads no larger than 4 × 2 and snug by hand. Do not install additional inserts. The posts take the same thread engagement as before.
4. Test the battery through the bottom opening, terminals toward the motor. The nominal 51 × 26 × 17 body has 0.55 per side inside the bucket and 0.6 above. Check the actual snap, wire bend and slack. Close the two-screw hatch without forcing it. Do a complete unpowered swap before reinstalling the shell. Keep the bucket installed during future changes.

## Verification and reproduction

One closed solid. No positive interference in the modeled assembly or vertical battery travel with a 6 × 20 × 14 snap. Wires and terminals are not modeled. Physical routing, strength, sliced bridges and print tolerances remain untested. See Views for the installed and print orientations. The shell and drivetrain H2D projects do not include this bucket.

Source V109 at 6449e9c2d41c25c57fed374a23428517bce0caba. Rebuild tools109 from repository root with the earlier stages including tools107/scene.py. Keep the assembly meshes in out. Run these commands in the same environment.

    python tools110/bucket.py
    python tools110/test.py
    blender -b out/V109.blend -P tools110/scene.py
    python tools110/package.py
