# V175 wheels for the V174 Batmobile

Replace all four rims and tires together. Keep both V95 axles, all four M2×6 wheel screws, the V160 chassis, drivetrain and approved V174 shell. No spacers. The main V174 kit still contains the wider wheels. Use just one method below at 100% scale.

## H2D dual material

Open V175-H2D-Wheels.3mf as a single assembly for two 26 mm fronts and two 30.25 mm rears. The single-wheel files are alternatives for testing one front or rear. Select your H2D and calibrated nozzle and filament profiles. Assign Rims-PETG and Tires-TPU to their respective materials. Keep the parts aligned with sockets on the bed and spokes up. Preview by filament. Only TPU continues above 14 mm. These files contain geometry and need slicing.

## Separate snap-on parts

Print four PETG rims, two front TPU tires and two rear TPU tires from the three STLs. Print flat side down. Seat both beads and align all six keys. The loose tires use 0.10 mm radial preload and are unsuitable for simultaneous printing.

## Assembly and fit

Install rounded faces out. The 14 mm rims have a 4.30 mm across-flats socket 10 mm deep for the existing 4 mm hex. The shaft extends 2 mm further out of the socket on the inboard side. The screw seat, 1.70 mm web, 2.30 mm head recess and outer face positions stay fixed. The tire width is 14.72 mm including the 0.72 mm crown. Wheel centers shift outward 1 mm per side. The outer track envelope stays fixed.

Test one wheel on each axle before repeating. Confirm the screw clamps the wheel, the head sits below the face and the tire is secure. Check wobble, side travel, free rotation and a loaded roll with the shell mounted and battery disconnected. Check for contact before powering. Narrowing increases inner side clearance only. It cannot correct bearing friction or tread contact above the wheel.

## Reproduction

Use the V174 release ZIP from https://github.com/sbechtold/batmobile/releases/tag/v174 and run python tools175/build.py Batmobile-V174-Complete.zip in a clean directory. Source main at 19968ed37ab30472f077230894653054c74e2899. Only wheel geometry is generated. Digital checks cover closed volumes, axle fit, material overlap and approximate shell gaps. Slicing, strength, rolling drag and printed fit require bench tests.
