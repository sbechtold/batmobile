# V112 • Battery and motor wiring

Reprint V112-chassis, V112-hatch and V112-bucket together. Reuse the V109 shell, V96 switch riser, switch, motor, battery, two motor straps, wheel hardware and V106 running gear. No circuit changes. Dimensions in mm. The ZIP includes a Blender assembly with the shell hidden and four views. Wire, snap and terminal meshes in the scene are illustrative only.

## Geometry

The battery moves 3.30 toward the front to X −31.80. The longer hatch retains the two original screw locations. The same switch and riser move 2.10 forward to X −63.10. The motor body still begins at X6.26. The bucket stops at X −4.20, leaving 10.46 to the can. With a 51 × 26 × 17 body and a 6 × 20 × 14 snap ending at X −0.30 the nominal gap is 6.56, previously 3.26. Two shoulder stops engage the corners beside the snap. Their inner spacing is 21.6. Allow for 0.45 travel in either direction. A longer snap or solder protrusion takes away from the gap. Modeled terminal tips extend 1.56 toward the battery, leaving 5.00 axially to the centered snap.

## Assembly and physical checks

1. Disconnect power. Print the chassis and hatch flat in PETG, underside down. Start with 0.16 layers and four walls. Check the short bridges over the hatch ears and cable fingers. Set two M2 inserts about 3 long flush in the chassis hatch seats at X −27.24, Y ±16.8 from below. Test Ø3.26 pockets with your hardware before heating. Use the two existing M2×6 hatch screws.
2. Fit the switch at the new slot with the original riser. Dry-fit the front axle cap before tightening. The riser edge is only 0.10 from the front bearing mount on each side. Clear strings and check the slider and axle turn freely. Do not force the riser against the mount.
3. Print the bucket flat roof down, open side up. Use local supports under the exposed ears. Keep holes clear. Install the front tongue toward the switch and the wide opening toward the motor. Use the same four M2×6 screws at X −43.24 and −11.24, Y ±17.10. Snug by hand into the existing style of plastic pilots. Use a straight driver with the battery and shell removed.
4. Follow Views/V112-route.png for routing. Lay the insulated red and yellow leads in opposite channels below the fingers. Leave the snap free at the motor end. Fold the black lead in a relaxed loop clear of the motor strap. Do not tension the solder joints. Wire colors show an example based on the photo. Preserve your actual electrical connections and adjust slack to suit. Do not cut wire to the simulated lengths.
5. Insert the pack from below with terminals aft. Check the snap fits between the stops, the motor lugs clear and the hatch seats flat. Try a full unpowered swap with the shell off. Lower the pack by hand and release the snap by its body. Check again with the shell seated before tightening its six screws. Stop for binding, pinched insulation or strained leads.

## Validation and rebuild

Nominal seated envelopes, rigid removal path and vertical driver paths checked. Assumes 1.6 OD insulation with estimated lug locations. The model does not simulate flexing, strain relief, real solder blobs or the actual snap during extraction. No slice, print or powered test. See Checks/V112.txt. Unchanged components use the earlier print guides. H2D projects cover only the shell and gear plate.

Source 831f34d63c4f73c7a2f2f9478ca8994fb882f90d. Rebuild tools111 from the repository root retaining out/*.mesh, out/V111.blend and the prior STL inputs. Use the same Python environment with SciPy and Blender 4.3.

    python tools112/parts.py
    python tools112/wires.py
    python tools112/test.py
    blender -b out/V111.blend -P tools112/scene.py
    python tools112/package.py
