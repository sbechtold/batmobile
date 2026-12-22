# V108 • Lightweight shell trial

Only the body changes from V107. Keep the chassis, hatch, all six M2 body screws, inserts and the running gear. Use either V108-shell.stl in mm or H2D-V108-Light.3mf. Do not print both. The H2D drive project is for gears and spring seats only.

## PETG setup

Open the shell project as a project on the H2D with the 0.4 mm nozzle. Verify the plate type and filament assignment. Use the supplied flat underside orientation, 0.16 mm layers, 0.20 first layer, three wall loops, five top and four bottom layers, and 8% gyroid. The local slope varies along the shell. The cavity is open below, with sloped shoulders under the battery bay, cockpit and rear deck. The side intake recesses retain their existing thin spots. Avoid reducing wall count at the insert seats.

The starting support settings use automatic trees from the plate, 32 degree threshold, 0.24 mm top gap, 0.4 mm XY separation and two top interface layers. Slice and check the turbine, wheel arch crowns, fins, intake, cavity roof and the six insert pilots. Ensure each support can be reached and removed from below. If the roof is unsupported or branches hook around a post, adjust support painting before printing. Check the first solid layers above sparse infill. Increase infill if there are long unsupported skin spans. Let the part cool, remove support branches in short sections from the opening and clean the insert holes. Check screw grip and shell flex before driving.

## Scope of checks

Digital mesh and assembly checks only. No Bambu Studio slice, print, strength test or physical support removal test. No certified minimum wall thickness. The model-only estimate integrates 0.16 mm sections with 0.42 mm perimeter bands, four bottom and five top layers, and nominal infill density. It ignores support, purge, speed, line overlap, bridge settings and variable line width. Compare both files in the same slicer to measure actual savings.

V107 at three walls and 12% fill estimates 96.60 cm³ of model extrusion. V108 at 12% estimates 92.14 cm³, or 4.6% less. V108 at 8% estimates 85.30 cm³, or 11.7% less than the V107 12% baseline. At 8% for both the estimate is 3.2% less. Solid CAD volume falls from 282.81 to 242.62 cm³.

## Reproduction

Source V107 at 87b1cddf82dc09fd455d12fd0d2078a1fc5395e4. Rebuild V107 per tools107/README.md in the repository. Use the same environment with Matplotlib. From the repository root run the following.

    python tools108/light.py
    python tools108/verify.py
    python tools108/measure.py out/V107-shell.stl out/V108-shell.stl
    python tools108/views.py
    python tools108/project.py
    blender -b out/V107.blend -P tools108/assembly.py
    python tools108/package.py
