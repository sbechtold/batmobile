# V123 battery hatch and chassis

Replace the hatch and chassis together. Keep the V113 battery box and the two M2×6 hatch screws. The replacement chassis needs two M2 heat-set inserts in the same positions as before. Use fresh inserts if the originals stay in the old chassis. Dry-fit the cover first.

Each mirrored tab is now 10.4 mm wide at the hole, with a 2 mm end radius and a 1.8 mm root radius. The minimum outer edge beyond the 4.30 mm screw recess increases from 0.15 to 2.00 mm. The side margin increases from 1.45 to 3.05 mm. The matching recess has 0.30 mm nominal clearance around the tabs. The 3.50 mm hatch retains 1.40 mm beneath the screw head.

Print the hatch flat in PETG with the recessed screw heads facing the bed. Use four or five walls and solid infill around the tabs. Inspect the bridges over the wider pockets and the wire channel floor in the chassis preview. Clear any sag before fitting the cover. Seat the screws lightly. Use the longer end toward the switch. The comparison picture shows the original tab on the left and the new one on the right.

Static fit checks passed for the connected battery, removal path, wires, screws, driver access and nominal insert pilots. The 5 mm road clearance is unchanged. Verify the actual insert fit, printed bridges, fatigue resistance and wire flexibility on the build.

Extract with xz -dk or rebuild using the V122 workspace at acbb20ebfe73ab348d9937d998c9b4472ed4916f with V113 components and mechanical mesh inputs, V116 shell, V122 Blender assembly and both V122 kits. From the project root run python tools123/parts123.py, python tools123/test.py, python tools123/crop.py, blender -b out122/V122.blend -P tools123/render.py and python tools123/package.py.
