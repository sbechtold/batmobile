# Batmobile V106 • Complete print kit

Start with DRIVE.md and the optional test section. See PRINT.md for hardware, chassis, power and final assembly. All dimensions are millimeters. Check your own tolerances before powering the car.

## Print list

Each STL contains one part. The quantity below is the total for one car. Parts marked * are already included on the H2D-PETG-V106.3mf plate. Print that plate once or print the marked parts separately.

| STL file | Quantity | Role |
|---|---:|---|
| Batmobile-V98-shell.stl | 1 | V91 exterior with revised cavity |
| chassis-bed.stl | 1 | V97, 5 mm nominal ground clearance |
| Batmobile-V96-switch-riser.stl | 1 | Switch spacer |
| battery-screw-down-strap.stl | 2 | Battery |
| motor-screw-down-strap.stl | 2 | Full motor bridges |
| front-axle-76-x1.stl | 1 | Front shaft |
| rear-axle-86-x1.stl | 1 | Driven shaft |
| bearing-cap-x4.stl | 4 | Two per axle |
| compound-cover-x1.stl | 1 | Snap cover |
| V102-compound-7T.stl | 1* | 11T spur and 7T bevel |
| V106-axle-14T.stl | 1* | Reinforced rear gear |
| V105-spring-seat.stl | 2* | Two identical keyed cups |
| rim-x4.stl | 4 | Rigid PETG |
| front-tire.stl | 2 | 26 mm TPU |
| rear-tire.stl | 2 | 30.25 mm TPU |
| rear-drive-test.stl | Optional 1 | Separate test fixture |

For co-printed wheels use Wheel-options/PRINT.md instead of the last three wheel entries. Use the aligned files for that method. Do not double print the wheels. Retaining screws replace separate collars.

## Files and verification

The release ZIP contains ready-to-slice STL files and an assembled Blender inspection model. In a repository checkout run python3 tools106/package.py from the root to expand the compressed shell and join the Blender segments in the ZIP. CAD contains mechanical STEP files, OpenSCAD for the cups and a Python generator for the V106 gear (NumPy and manifold3d). The inspection model shows both seats. Supply the physical spring separately. The motor pinion is an envelope. Inspect clearance with real hardware.

Source baseline sbechtold/batmobile at d7fd9a863847767d4e4d2df661e7ac3eed4c50eb. Checks/V106.txt records digital tests. SHA256SUMS.txt covers the delivered files. Physical fit, durability and the loaded drivetrain remain unverified.
