# V107 battery access • prototype

Reprint V107-chassis, V107-hatch and V107-shell. Keep the V106 running gear, straps, switch riser, tires and 5 mm nominal chassis clearance. The new shell and chassis are a matched pair. Do not drill the old shell. All dimensions in mm.

## Test the chassis and hatch before printing the shell

1. Print chassis and hatch flat, underside down in PETG. Start at 0.16 layer height and four walls. Preview the short bridges over the two hatch ears and the staggered cable fingers. Keep supports out of insert holes. Clear strings and verify that the hatch drops in flush. The small round access hole goes toward the front switch.
2. Add two M2 heat-set inserts about 3 long in the chassis from below at X −27.24, Y ±16.8, flush with the roof of each ear recess. Test Ø3.26 pilots on scrap with your inserts. Fit two M2×6 screws with heads no larger than Ø4 × 2. Use light hand torque. Check the other six fasteners separately. The new middle body holes are at X21, Y ±21.
3. Install the existing two battery straps once, with the battery removed. They form the ceiling. Test with power off and the motor disconnected. Insert a flat 9 V battery from below with terminals toward the motor. The 57.90 × 27.14 opening was checked with a 51 × 26 × 17 battery centered at X −28.5 and a 6 × 20 × 14 snap centered at X0, Z17 above the road. This leaves 0.45 at each end and 0.57 on each side of the battery. Measure your actual connected pack. A rigid projecting wire exit may need more room. Never force the hatch, bend a terminal or crush insulation.
4. Route one long lead down each side alongside the battery. Lay the flexible insulation under successive opposing fingers before securing straps. Each straight channel has about 3.2 width and 4.4 height below the fingers, X −47 to 2. Carry the switch ends inward before the front axle. Keep the snap leads flexible at the motor end. Leave enough loose wire to lower the battery past the floor and disconnect it by the snap body. Check that slack folds beside the pack and clears the motor, posts, hatch and shell seam. Stop if the leads pull taut or the pack rattles. Use a thin nonconductive foam shim only if needed and there is room. Test a full swap before fitting the shell.
5. With power off seat all six body screws. For subsequent swaps, support the car upside down, remove only the two hatch screws and lift the cover through its small hole with a blunt plastic tool. Support the battery and release its connector by hand. Never pry near the terminals with metal. Check wire clearance before closing.

## Digital checks and limits

The widened pocket spans X −51 to 43 at its lower level, with a sloping return to the original roof region. Width reaches 56 between local obstructions, previously 42.7 at battery and 48 at motor. Local bosses narrow the cavity at the new mounts. The net volume reduction of 14.07 cm³ is geometric. Actual filament savings depend on slicer settings.

See Checks for measurements. Screw cylinders entering plastic pilots are intended thread engagement. Real inserts, cable bends, spring, switch hardware and solder are unmodeled. The Blender file hides the shell for inspection. New screw cylinders are illustrative. These files have not been sliced or physically tested. Verify bridge quality, chassis stiffness, insert seating, free wheel rotation, and real connector clearance. Existing drive checks are inherited.

## Rebuild from the repository

Use the V106 release inputs at e49293ebdc73b40ca46fe56a7e0993ede1b9c81d. Run from repository root with Python 3.12, numpy, scipy, trimesh, networkx, rtree, manifold3d 4 and Blender 4.3. Use a fresh out directory.

    python3 tools106/package.py
    unzip -p Batmobile-V106-Complete.zip '*/CAD/Batmobile-V106-assembly.blend' > Batmobile-V106-assembly.blend
    python3 tools107/build.py > log
    blender -b Batmobile-V106-assembly.blend -P tools107/scene.py
    python3 tools107/check.py > tests
    python3 tools107/surface.py > surf
    python3 tools107/package.py
