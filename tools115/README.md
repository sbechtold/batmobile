# V115 • Easier shell cleanup and deep-dish rims

## V115 print kits

Open `00 START HERE.txt` in either kit. The STL Kit has the print checklist, build guide and all 23 STLs grouped by assembly. Choose one wheel layout. The Full Kit adds H2D projects, renders, CAD and engineering records. No geometry changed. Run `python tools115/organize.py` after `python tools115/package.py` from the repository root. The organizer checks both archives against the original part hashes and unpacks the aligned wheels.

Based on GitHub main 732eba32d3604e201804e1d98402d58d1b18443a. V114 is a separate bearing study. Reprint only the shell and four rims when upgrading from V113. Keep the tires, motor, V102 and V106 gears, V105 cups, V113 chassis, box and hatch. The ground clearance remains 5 mm nominal. Retain six body screws and all existing insert locations.

## Shell

The middle insert columns at X21 now run straight up to the roof slope. The front and tail seats already sit in solid sections. The aft cavity now has a mostly 12 mm wide central ceiling above the rear axle and a single slope on either side. The axle ports remain open. There is no new hollowing within the wheel arches.

For the H2D 0.4 mm nozzle, open H2D-V115-Access.3mf as a project. Verify PETG, underside on the bed, 0.16 mm layers, three walls and 8% gyroid. Inspect the tree paths from the bed at both axle openings and the long roof, including the 12 mm central span. Check the turbine, fins and arches. Keep space to pull branches toward the bed. Don't disable all supports. Clear the six insert pockets before test fitting. The project contains settings and geometry only.

The shell solid grew from 239.63 to 243.51 cm³. An approximate layer model with 0.42 mm lines, three perimeters, four bottom and five top layers and 8% core estimates 84.16 to 84.95 cm³ of plastic before supports. A rear window from X46 to 83.5, |Y| below 26.5 and Z3.51 to 38 has 482 versus 914 mm² of projected downward triangles shallower than 32° from horizontal. Triangles are selected by centroid. This local 47% reduction does not predict total supports. A quarter-millimeter grid on one rear half found two traces with hidden gaps out of 15,688 versus 950 before. No actual slice or removal test has been made.

## Rim

Use one V115-rim-x4.stl four times or use the updated dual-material wheel files. The right wheel in the comparison is V115. The center post rises above a recessed dish. The seven angled slots follow the old STEP outlines scaled to 70% and shifted inward to clear the 14 peripheral rivet details. Slot floors follow the convex web at a 0.64 mm vertical offset. The dish floor is 4.62 mm below the lip. The central M2×6 screw bears on a flat 1.70 mm web above the 12 mm deep, 4.30 mm across-flats socket. The Ø4.4 × 2.3 pocket leaves 0.30 mm above a Ø4 × 2 head. The 2.30 through bore, 19.5 OD, six keys and 16 mm width remain nominally unchanged.

Print one rim first with the socket down and crown up. Use PETG with solid infill through the post and 0.10–0.12 mm top layers to resolve the curve. Check the socket bridge, seven slots, screw seat and driver access in preview. Confirm the screw sits below the ring without crushing it. Check fit, runout and cracking by hand before applying power. Strength and assembly fit require a bench test.

## Rebuild

From the V113 build workspace, keep the release inputs and installed mesh files. Use the original V113 complete ZIP as the packaging input. Run python tools115/shell.py and python tools115/rim.py, then check.py, access.py, wheels.py and project.py in the same folder from the repository root. Run estimate.py with out/V109-shell.stl and out/V115-shell.stl as arguments. Use Blender background mode for assembly.py with out/V113.blend, then render.py and rimview.py on empty scenes. Run bash tools115/compare.sh and python tools115/package.py. The complete kit contains the Blender assembly with the shell hidden for inspection. Enable it in the Outliner.

## Repository downloads

The shell is stored in four ordered XZ segments for GitHub transfer. From the repository root run the following to recover the exact print STL. The complete and slicer ZIPs already contain the assembled file.

    cat tools115/V115-shell.stl.xz.0[0-3] | xz -dc > V115-shell.stl
    sha256sum V115-shell.stl

Expected SHA-256 is c3b6e295f97240fc8b267219334df710711a93562028859627733953b0e991b5.
