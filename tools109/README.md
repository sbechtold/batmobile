# V109 • Wider removable chassis

Print the V109 shell and V109 chassis together as a matched set. Keep the V107 hatch, six M2×6 body screws with heat-set inserts, two hatch screws, motor bridges, wiring channels and V106 drive. Use the same 5 mm nominal ride height. Dry-fit the chassis before heating inserts. Remove elephant foot from the joint if needed and check the shell drops on without force.

The floor extensions take the place of the inward lips near the battery and rear of the motor. They reach 67.31 mm across at the widest battery section, previously 50 mm, with a 0.28 mm nominal perimeter allowance. A short land remains alongside the air intakes and at each central screw boss. All changes are between X −50.9 and 45.9, within 3.52 mm of the underside. Both wheel wells, the nose, fins and roof are carried forward without extra hollowing. The shell loses about 2.99 cm³ and the chassis gains about 2.97 cm³. The purpose is easier access. Total plastic use depends on slicing.

## Print review

Use the V109 shell STL or the shell-only H2D-V109-Light.3mf with the H2D 0.4 mm nozzle. Start with PETG, flat underside down, 0.16 mm layers, 3 walls, 8% gyroid, 5 top and 4 bottom layers. The chassis prints as a separate part, flat underside down. Keep the chassis structural settings from the prior build. Check the short bridges over the hatch ears.

Automatic tree supports from the bed are enabled in the shell project, 32 degree threshold, 0.24 mm top gap, XY separation 0.4 mm and two interface layers. The wheel wells retain the V108 arch geometry. No extra pockets were added there. Preview inside each arch before printing. Avoid branches trapped behind the axle slots. Do not blindly block support under an arch or the turbine. Check that branches can exit downward and that the six insert seats stay clear. This project has not been sliced or physically tested. Support-free arches are not guaranteed.

## Build and validation

Base 18af127385f5152e9c4d3007697d39c5effae63c. Rebuild tools108 as described in that folder from the repository root, then run with Shapely 2 and the same Python and Blender environments.

    python tools109/open.py
    python tools109/check.py
    python tools109/views.py
    python tools109/project.py
    blender -b out/V108.blend -P tools109/scene.py
    python tools109/package.py

The check log lists changed vertex limits, intersections and horizontal rail samples. Sampled widths are not a global thickness certificate. The Blender inspection file hides the shell by default. See ACCESS.md for switch and battery service, PRINT.md for hardware, DRIVE.md and SPRING.md for the drive.
